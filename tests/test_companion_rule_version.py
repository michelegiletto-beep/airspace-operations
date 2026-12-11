"""Policy provenance and upgrade regressions with isolated data and no model."""
from copy import deepcopy

import pytest
from sqlalchemy import select, update

from airspace import assistant
from airspace.storage import jobs, records
from airspace.worker import run_once
from test_companion import TestOnlyReplyService, begin, finish


LEGACY_POLICY = "companion/1.3"
CURRENT_POLICY = "companion/1.4"
REMINDER = "Prepare a reminder to review the installed runtime dependency report before the next software release."


def test_new_catalog_request_and_reply_identify_the_reminder_policy(environment):
    assert assistant.COMPANION_VERSION == CURRENT_POLICY
    store, client, author, auth, base, pending = begin(environment, REMINDER)
    assert pending["user_message"]["data"]["rule_version"] == CURRENT_POLICY
    policy = assistant.catalog()
    assert policy["version"] == policy["reply_policy"]["version"] == CURRENT_POLICY
    _, detail = finish(store, client, auth, base)
    assert {row["data"]["rule_version"] for row in detail["messages"]} == {CURRENT_POLICY}
    assert detail["action_previews"][0]["data"]["kind"] == "task_draft"
    assert detail["action_previews"][0]["status"] == "Awaiting Confirmation"
    assert detail["tasks"] == []


@pytest.mark.parametrize(("workspace", "message"), [
    ("administration", "Remember to inspect the actual source register."),
    ("incidents", "How do I inspect an incident?"),
])
@pytest.mark.parametrize("captured_policy", [LEGACY_POLICY, None])
def test_old_or_unversioned_queued_jobs_fail_before_any_reply_or_reservation(
        environment, monkeypatch, workspace, message, captured_policy):
    service = TestOnlyReplyService()
    with monkeypatch.context() as legacy:
        legacy.setattr(assistant, "COMPANION_VERSION", LEGACY_POLICY)
        store, client, author, auth, base, pending = begin(
            environment, message, workspace=workspace, service=service)
    if captured_policy is None:
        with store.engine.begin() as conn:
            data = deepcopy(pending["user_message"]["data"])
            data.pop("rule_version")
            conn.execute(update(records).where(records.c.id == pending["user_message"]["id"]).values(data=data))
    assert run_once(store)["state"] == "Failed"
    detail = client.get(base, headers=auth).json()
    assert service.views == []
    assert detail["action_previews"] == [] and detail["tasks"] == []
    assert len(detail["messages"]) == 1
    message_row = detail["messages"][0]
    assert message_row["status"] == "Failed"
    assert message_row["data"].get("rule_version") == captured_policy
    assert message_row["data"]["generation_budget"]["reservations"] == []
    assert detail["conversation"]["data"]["active_message_id"] is None
    assert detail["active_job"] is None
    assert store.verify_audit(author["organisation_id"])["valid"]


def test_legacy_preview_remains_readable_and_rejectable_but_cannot_be_confirmed(environment, monkeypatch):
    with monkeypatch.context() as legacy:
        legacy.setattr(assistant, "COMPANION_VERSION", LEGACY_POLICY)
        store, client, author, auth, base, pending = begin(environment, "Remember to inspect the source register.")
        _, historical = finish(store, client, auth, base)
    action = historical["action_previews"][0]
    before = client.get(base, headers=auth).json()
    assert before["messages"] == historical["messages"]
    assert before["action_previews"] == historical["action_previews"]
    body = {"expected_version": before["conversation"]["version"], "expected_action_version": action["version"]}
    confirmed = client.post(base + "/actions/" + action["id"] + "/confirm", headers=auth, json=body)
    assert confirmed.status_code == 409, confirmed.text
    assert "policy changed" in confirmed.json()["detail"]
    after = client.get(base, headers=auth).json()
    assert after == before
    assert client.get("/api/v1/companion/tasks", headers=auth).json()["items"] == []
    rejected = client.post(base + "/actions/" + action["id"] + "/reject", headers=auth, json=body)
    assert rejected.status_code == 200 and rejected.json()["action"]["status"] == "Rejected"
    assert client.get(base, headers=auth).json()["tasks"] == []
    assert store.verify_audit(author["organisation_id"])["valid"]


def test_completed_legacy_history_tasks_and_reply_recovery_survive_policy_upgrade(environment, monkeypatch):
    service = TestOnlyReplyService()
    with monkeypatch.context() as legacy:
        legacy.setattr(assistant, "COMPANION_VERSION", LEGACY_POLICY)
        store, client, author, auth, base, pending = begin(
            environment, "Remember to inspect the source register.", service=service)
        _, detail = finish(store, client, auth, base)
        action = detail["action_previews"][0]
        saved = client.post(base + "/actions/" + action["id"] + "/confirm", headers=auth, json={
            "expected_version": detail["conversation"]["version"], "expected_action_version": action["version"]})
        assert saved.status_code == 200, saved.text
        before = client.get(base, headers=auth).json()
    assert {row["data"]["rule_version"] for row in before["messages"]} == {LEGACY_POLICY}
    assert client.get(base, headers=auth).json() == before
    assert client.get("/api/v1/companion/tasks", headers=auth).json()["items"] == before["tasks"]
    with store.engine.begin() as conn:
        conn.execute(update(jobs).where(jobs.c.id == pending["job"]["id"]).values(state="Queued", lease_until=None))
    assert run_once(store)["state"] == "Completed"
    assert len(service.views) == 1
    assert client.get(base, headers=auth).json() == before
    with store.engine.connect() as conn:
        assert len(conn.execute(select(records.c.id).where(records.c.kind == "companion_task")).all()) == 1
    assert store.verify_audit(author["organisation_id"])["valid"]
