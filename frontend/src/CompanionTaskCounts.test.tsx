import { act, cleanup, fireEvent, render, screen, waitFor, within } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { CompanionDock } from './CompanionDock';
import type { CompanionTask } from './companionApi';
import type { User } from './api';

vi.mock('./companionRuntime', () => ({ loadCompanionRuntime: vi.fn().mockRejectedValue(new Error('Isolated renderer outage')) }));
const user: User = { id: 'count-owner', email: 'counts@example.invalid', organisation_id: 'count-tenant', role: 'regulatory' };
const secondUser: User = { ...user, id: 'second-count-owner', organisation_id: 'second-count-tenant' };
const json = (value: unknown, status = 200) => new Response(JSON.stringify(value), { status });
const task = (id: string, status: string, owner = user): CompanionTask => ({
  id, kind: 'companion_task', title: `Isolated ${id}`, status, version: 3,
  created_by: owner.id, created_at: '2026-01-01T00:00:00Z', updated_at: '2026-01-01T00:00:00Z',
  data: { owner_actor_id: owner.id, conversation_id: 'isolated-count-conversation', source_message_id: 'isolated-source-message',
    description: 'An isolated test task.', due_at: null, completed_at: null, created_from_action_id: 'isolated-action' },
});

function install(initial: CompanionTask[], reads: Array<() => Response | Promise<Response>> = []) {
  let saved = initial;
  const fetcher = vi.fn(async (url: string, init: RequestInit = {}) => {
    if (url === '/api/v1/companion/tasks') return reads.length ? reads.shift()!() : json({ items: saved });
    if (url.startsWith('/api/v1/companion/tasks/') && init.method === 'PUT') {
      const id = url.split('/').at(-1);
      const body = JSON.parse(init.body as string);
      const current = saved.find(item => item.id === id)!;
      if (body.expected_version !== current.version) return json({ detail: 'Version changed' }, 409);
      const updated = { ...current, status: body.state, version: current.version + 1 };
      saved = saved.map(item => item.id === id ? updated : item);
      return json(updated);
    }
    if (url === '/api/v1/companion/catalog') return json({ workspaces: [], action_kinds: [], model_status: { state: 'Not Installed', message: 'No model in this isolated test.' } });
    return json({ items: [] });
  });
  vi.stubGlobal('fetch', fetcher);
  return fetcher;
}

function props(owner = user) {
  return { token: `isolated-token-${owner.id}`, user: owner, workspace: 'operations', workspaceLabel: 'Operations', revision: 0,
    changed: vi.fn(), open: true, onOpenChange: vi.fn(), openWorkflow: vi.fn() };
}

beforeEach(() => { sessionStorage.clear(); localStorage.clear(); });
afterEach(() => { cleanup(); vi.unstubAllGlobals(); sessionStorage.clear(); localStorage.clear(); });

describe('saved task count meaning', () => {
  it('distinguishes one unfinished task from two saved tasks without hiding the completed task', async () => {
    const fetcher = install([task('open-review', 'Open'), task('completed-review', 'Completed')]);
    const view = render(<CompanionDock {...props()}/>);
    fireEvent.click(await screen.findByRole('tab', { name: 'Tasks (1 unfinished)' }));
    expect(await screen.findByRole('heading', { name: 'Isolated open-review' })).toBeTruthy();
    expect(screen.getByRole('heading', { name: 'Isolated completed-review' })).toBeTruthy();
    expect(view.container.querySelectorAll('.companion-task-list article')).toHaveLength(2);
    expect(screen.getByText('2 saved tasks. Open and In Progress tasks are unfinished.')).toBeTruthy();
    expect(within(screen.getByRole('button', { name: 'Close Indigo assistant' })).getByText('1 unfinished task')).toBeTruthy();
    expect(fetcher.mock.calls.every(([, init]) => !init?.method || init.method === 'GET')).toBe(true);
  });

  it('counts Open and In Progress while preserving all four saved states and versioned controls', async () => {
    const fetcher = install([task('open', 'Open'), task('progress', 'In Progress'), task('completed', 'Completed'), task('cancelled', 'Cancelled')]);
    render(<CompanionDock {...props()}/>);
    fireEvent.click(await screen.findByRole('tab', { name: 'Tasks (2 unfinished)' }));
    for (const [id, status] of [['open', 'Open'], ['progress', 'In Progress'], ['completed', 'Completed'], ['cancelled', 'Cancelled']]) {
      expect((screen.getByLabelText(`Task state for Isolated ${id}`) as HTMLSelectElement).value).toBe(status);
    }
    expect(screen.getByText('4 saved tasks. Open and In Progress tasks are unfinished.')).toBeTruthy();
    expect(within(screen.getByRole('button', { name: 'Close Indigo assistant' })).getByText('2 unfinished tasks')).toBeTruthy();
    fireEvent.change(screen.getByLabelText('Task state for Isolated progress'), { target: { value: 'Completed' } });
    await screen.findByRole('tab', { name: 'Tasks (1 unfinished)' });
    const update = fetcher.mock.calls.find(([, init]) => init?.method === 'PUT')!;
    expect(JSON.parse(update[1]!.body as string)).toEqual({ expected_version: 3, state: 'Completed' });
    expect(screen.getAllByRole('button', { name: 'Open conversation' })).toHaveLength(4);
  });

  it('keeps finished tasks visible when the successful unfinished count is zero', async () => {
    install([task('completed', 'Completed'), task('cancelled', 'Cancelled')]);
    render(<CompanionDock {...props()}/>);
    fireEvent.click(await screen.findByRole('tab', { name: 'Tasks (0 unfinished)' }));
    expect(screen.getAllByRole('button', { name: 'Open conversation' })).toHaveLength(2);
    expect(screen.queryByRole('heading', { name: 'No saved tasks' })).toBeNull();
    expect(within(screen.getByRole('button', { name: 'Close Indigo assistant' })).getByText('No unfinished tasks')).toBeTruthy();
  });

  it('shows a real zero and the existing empty guidance after a successful empty read', async () => {
    install([]); render(<CompanionDock {...props()}/>);
    fireEvent.click(await screen.findByRole('tab', { name: 'Tasks (0 unfinished)' }));
    expect(screen.getByRole('heading', { name: 'No saved tasks' })).toBeTruthy();
    expect(within(screen.getByRole('button', { name: 'Close Indigo assistant' })).getByText('No saved tasks')).toBeTruthy();
  });

  it('does not present a stale or zero count during reload, failure and retry', async () => {
    let resolveReload!: (response: Response) => void;
    const pending = new Promise<Response>(resolve => { resolveReload = resolve; });
    const initial = [task('open', 'Open'), task('completed', 'Completed')];
    const fetcher = install(initial, [() => json({ items: initial }), () => pending, () => json({ items: [task('completed', 'Completed')] })]);
    render(<CompanionDock {...props()}/>);
    fireEvent.click(await screen.findByRole('tab', { name: 'Tasks (1 unfinished)' }));
    fireEvent.click(screen.getByRole('button', { name: 'Reload saved tasks' }));
    expect(screen.getByRole('tab', { name: 'Tasks' })).toBeTruthy();
    expect(within(screen.getByRole('button', { name: 'Close Indigo assistant' })).getByText('Loading saved tasks…')).toBeTruthy();
    await act(async () => { resolveReload(json({ detail: 'Isolated read outage' }, 503)); await pending; });
    await screen.findByRole('heading', { name: 'Saved tasks unavailable' });
    expect(screen.getByRole('tab', { name: 'Tasks' })).toBeTruthy();
    expect(within(screen.getByRole('button', { name: 'Close Indigo assistant' })).getByText('Saved tasks unavailable')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Retry saved tasks' }));
    await screen.findByRole('tab', { name: 'Tasks (0 unfinished)' });
    expect(screen.getByRole('heading', { name: 'Isolated completed' })).toBeTruthy();
    expect(fetcher.mock.calls.every(([, init]) => !init?.method || init.method === 'GET')).toBe(true);
  });

  it.each([null, { items: null }, { items: [task('private-wrong-owner', 'Open', secondUser)] }])('keeps malformed or wrong-owner task counts unknown: %j', async value => {
    install([], [() => json(value)]); render(<CompanionDock {...props()}/>);
    fireEvent.click(screen.getByRole('tab', { name: 'Tasks' }));
    await screen.findByRole('heading', { name: 'Saved tasks unavailable' });
    expect(screen.getByRole('tab', { name: 'Tasks' })).toBeTruthy();
    expect(screen.queryByRole('tab', { name: /Tasks \(\d/ })).toBeNull();
    expect(screen.queryByText('Isolated private-wrong-owner')).toBeNull();
  });

  it('clears the previous actor count and ignores its late read until the new actor has a valid response', async () => {
    let resolveOld!: (response: Response) => void;
    let resolveNew!: (response: Response) => void;
    const oldPending = new Promise<Response>(resolve => { resolveOld = resolve; });
    const newPending = new Promise<Response>(resolve => { resolveNew = resolve; });
    const initial = [task('owner-a-open', 'Open'), task('owner-a-completed', 'Completed')];
    install(initial, [() => json({ items: initial }), () => oldPending, () => newPending]);
    const view = render(<CompanionDock {...props()}/>);
    fireEvent.click(await screen.findByRole('tab', { name: 'Tasks (1 unfinished)' }));
    fireEvent.click(screen.getByRole('button', { name: 'Reload saved tasks' }));
    view.rerender(<CompanionDock {...props(secondUser)}/>);
    fireEvent.click(screen.getByRole('tab', { name: 'Tasks' }));
    expect(screen.queryByRole('heading', { name: 'Isolated owner-a-open' })).toBeNull();
    await act(async () => { resolveOld(json({ items: initial })); await oldPending; });
    expect(screen.getByRole('tab', { name: 'Tasks' })).toBeTruthy();
    await act(async () => { resolveNew(json({ items: [] })); await newPending; });
    await waitFor(() => expect(screen.getByRole('tab', { name: 'Tasks (0 unfinished)' })).toBeTruthy());
    expect(screen.queryByText('Isolated owner-a-open')).toBeNull();
  });
});
