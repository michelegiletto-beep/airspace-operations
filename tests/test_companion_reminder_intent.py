"""Reminder request regressions using isolated software data, never a local model."""
import json

import pytest
from sqlalchemy import select

from airspace.assistant import _intent
from airspace.storage import records
from airspace.worker import run_once


OBSERVED_REQUEST = (
    "Prepare a reminder to review the installed runtime dependency report "
    "before the next software release."
)


class PreviewOnlyReplyService:
    """Select server-admitted references without generating text or actions."""

    def generate(self, view, budget, cancelled):
        return json.dumps({
            "guidance_id": "review_task_preview" if view["actions"] else "review_context",
            "fact_ids": [],
            "next_step_ids": [view["next_steps"][0]["id"]],
            "action_ids": [action["id"] for action in view["actions"]],
        }), {"mode": "isolated_test_fixture", "generative_model_used": False,
             "hosted_provider": False}


@pytest.mark.parametrize("message", [
    OBSERVED_REQUEST,
    "Create a reminder to inspect the installed dependency report.",
    "Add a reminder to inspect the installed dependency report.",
    "Save a reminder to inspect the installed dependency report.",
    "Set a reminder to inspect the installed dependency report.",
    "Set up a reminder to inspect the installed dependency report.",
    "Please prepare a reminder to inspect the installed dependency report.",
    "Could you please create a reminder to inspect the installed dependency report?",
    "Help me add a reminder to inspect the installed dependency report.",
    "I would like you to save a reminder to inspect the installed dependency report.",
    "PREPARE A REMINDER TO INSPECT THE INSTALLED DEPENDENCY REPORT.",
    "Set my personal reminder to inspect the installed dependency report.",
    "Save this reminder about the installed dependency report.",
    "Add a reminder for the next software release.",
    "Set a reminder.",
    "Create a reminder to review the documentation example.",
    "Prepare a reminder to review the report without approving an operation.",
    "Prepare a reminder to never save a task without confirmation.",
    "Prepare a reminder saying 'create a case and start a workflow'.",
    "Create a reminder that I should prepare a case.",
    "Set a reminder to email an authority before the next release.",
    "Create a reminder to prepare a draft case and start a source review workflow.",
])
def test_direct_reminder_requests_propose_only_a_personal_task(message):
    assert _intent(message) == {"task_draft"}


@pytest.mark.parametrize("message", [
    "How do I prepare a reminder to inspect the dependency report?",
    "What happens when I create a reminder?",
    "Can you explain how to set a reminder?",
    "Tell me about creating a reminder.",
    "Do reminders save automatically?",
    "Do not prepare a reminder to inspect the dependency report.",
    "Please do not create a reminder to inspect the dependency report.",
    "Could you please not add a reminder to inspect the dependency report?",
    "Don't save a reminder to inspect the dependency report.",
    '"Prepare a reminder to inspect the dependency report."',
    "'Create a reminder to inspect the dependency report.'",
    "`Set a reminder to inspect the dependency report.`",
    "> Add a reminder to inspect the dependency report.",
    "Source text: Prepare a reminder to inspect the dependency report.",
    "The report says: create a reminder to inspect dependencies.",
    "Explain this command: set a reminder to inspect the dependency report.",
    "Summarise the text 'Save a reminder to inspect the dependency report.'",
    "The reminder needs review before release.",
    "Prepare a runtime dependency report before release.",
    "Create a reminder service for the application.",
    "Create a reminder workflow for source review.",
    "Prepare a reminder template.",
    "Prepare a reminder example.",
    "Prepare a reminder to inspect the report, but do not save it.",
    "Prepare a reminder to inspect the report without creating a task.",
    "Create a reminder to inspect the report, but never add a personal task.",
    "Prepare a reminder to inspect the report, but do not save any task.",
    "Prepare a reminder to inspect the report, but do not actually save it.",
    "Prepare a reminder to inspect the report, not a task.",
    "Prepare a reminder to inspect the report. Do not save it.",
    "Prepare a reminder to inspect the report.\nDo not save it.",
    "Prepare a reminder to inspect the report; don't create one.",
    "Create a reminder to inspect the report as a documentation example.",
    "Set a reminder to inspect the report for a usage sample.",
    "Create a reminder to start a source review workflow as an example.",
])
def test_informational_negated_quoted_and_unrelated_text_does_not_propose_a_task(message):
    assert "task_draft" not in _intent(message)


@pytest.mark.parametrize(("message", "expected"), [
    ("Prepare a draft case for an intended operation.", {"case_draft"}),
    ("Create an authorisation case.", {"case_draft"}),
    ("Prepare a source review workflow.", {"workflow_draft"}),
    ("Start a scheduling proposal workflow.", {"workflow_draft"}),
])
def test_case_and_workflow_requests_keep_their_existing_action_kind(message, expected):
    assert _intent(message) == expected


def test_observed_reminder_reaches_a_typed_preview_without_saving_a_task(environment):
    store, client, author, reviewer, other, headers = environment
    store._companion_services = PreviewOnlyReplyService()
    auth = headers(author["email"])
    conversation = client.post("/api/v1/companion/conversations", headers=auth,
                               json={"workspace": "administration"}).json()
    path = "/api/v1/companion/conversations/" + conversation["id"]
    response = client.post(path + "/messages", headers=auth,
                           json={"message": OBSERVED_REQUEST,
                                 "expected_version": conversation["version"]})
    assert response.status_code == 202, response.text
    assert run_once(store)["state"] == "Completed"
    detail = client.get(path, headers=auth).json()
    assert len(detail["action_previews"]) == 1
    action = detail["action_previews"][0]
    assert action["data"]["kind"] == "task_draft"
    assert action["status"] == "Awaiting Confirmation"
    assert action["data"]["requires_confirmation"] is True
    assert action["data"]["preview"]["description"] == OBSERVED_REQUEST
    assert detail["tasks"] == []
    assert client.get("/api/v1/companion/tasks", headers=auth).json()["items"] == []
    with store.engine.connect() as conn:
        assert conn.execute(select(records.c.id).where(
            records.c.kind.in_(["companion_task", "case", "agent_workflow"]))).first() is None
    for actor in (reviewer, other):
        assert client.get(path, headers=headers(actor["email"])).status_code == 404
    assert store.verify_audit(author["organisation_id"])["valid"]


def test_reminder_in_selected_source_text_does_not_become_a_requested_action(environment):
    store, client, author, _, _, headers = environment
    store._companion_services = PreviewOnlyReplyService()
    auth = headers(author["email"])
    source = client.post("/api/v1/records/case", headers=auth, json={
        "title": OBSERVED_REQUEST, "data": {"conops": OBSERVED_REQUEST}}).json()
    conversation = client.post("/api/v1/companion/conversations", headers=auth, json={
        "workspace": "authorisations", "context_record_ids": [source["id"]]}).json()
    path = "/api/v1/companion/conversations/" + conversation["id"]
    response = client.post(path + "/messages", headers=auth, json={
        "message": "Explain the selected record.", "expected_version": conversation["version"]})
    assert response.status_code == 202, response.text
    assert run_once(store)["state"] == "Completed"
    detail = client.get(path, headers=auth).json()
    assert detail["action_previews"] == []
    assert detail["tasks"] == []
    unchanged = client.get("/api/v1/records/case/" + source["id"], headers=auth).json()
    assert unchanged["version"] == source["version"]
    assert unchanged["data"] == source["data"]


@pytest.mark.parametrize("message", [
    "How do I prepare a reminder to review the installed runtime dependency report?",
    "Please do not prepare a reminder to review the installed runtime dependency report.",
    '"Prepare a reminder to review the installed runtime dependency report."',
    "Create a reminder to inspect the report as a documentation example.",
    "Prepare a reminder to inspect the report, but do not save it.",
])
def test_nonrequests_finish_without_any_action_preview_or_saved_task(environment, message):
    store, client, author, _, _, headers = environment
    store._companion_services = PreviewOnlyReplyService()
    auth = headers(author["email"])
    conversation = client.post("/api/v1/companion/conversations", headers=auth,
                               json={"workspace": "administration"}).json()
    path = "/api/v1/companion/conversations/" + conversation["id"]
    response = client.post(path + "/messages", headers=auth, json={
        "message": message, "expected_version": conversation["version"]})
    assert response.status_code == 202, response.text
    assert run_once(store)["state"] == "Completed"
    detail = client.get(path, headers=auth).json()
    assert detail["action_previews"] == []
    assert detail["tasks"] == []
    with store.engine.connect() as conn:
        assert conn.execute(select(records.c.id).where(
            records.c.kind.in_(["companion_action", "companion_task", "case", "agent_workflow"]))).first() is None
