"""Researcher decisions and branching questions, independent of issue verdicts."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any
from uuid import uuid4

from .errors import KatzError
from .issues import _load_issue, _resolve_issue_id
from .storage import now_utc, read_json, write_event_json

MODES = ("discuss", "review", "auto", "pause", "report")
STATES = ("active", "parked", "done")


def events(directory: Path) -> list[dict]:
    return [read_json(path) for path in sorted(directory.glob("*.json"))]


def append(directory: Path, kind: str, **fields: Any) -> dict:
    event = {"schema_version": 1, "timestamp": now_utc(), "kind": kind, **fields}
    write_event_json(directory, event)
    return event


def session_dir(dest: Path) -> Path:
    return dest / "session" / "events"


def session_state(dest: Path) -> dict:
    history = events(session_dir(dest))
    brief = {}
    questions = {}
    surveys = {}
    for row in history:
        if row["kind"] == "decision":
            brief.update(row["changes"])
            if row.get("survey_id") in surveys:
                surveys[row["survey_id"]]["answered"] = True
        elif row["kind"] == "survey":
            surveys[row["id"]] = {"id": row["id"], "path": row["path"], "answered": False}
        elif row["kind"] == "exploration":
            question = questions.setdefault(row["id"], {"id": row["id"], "notes": []})
            question.update(row["changes"])
            if row.get("note"):
                question["notes"].append(row["note"])
            # Most recently resumed question takes priority.
            questions[row["id"]] = questions.pop(row["id"])
    return {"brief": brief, "explorations": list(reversed(questions.values())),
            "surveys": list(surveys.values()), "event_count": len(history)}


def clean_fields(**fields: Any) -> dict:
    result = {}
    for key, value in fields.items():
        if value is None or value == []:
            continue
        if isinstance(value, list):
            value = list(dict.fromkeys(v.strip() for v in value))
            if "" in value:
                raise KatzError(f"Empty value for {key}", "validation_error")
        if isinstance(value, str):
            value = value.strip()
            if not value:
                raise KatzError(f"Empty value for {key}", "validation_error")
        result[key] = value
    return result


def decide(dest: Path, changes: dict, **source: Any) -> dict:
    if not changes:
        raise KatzError("Specify a decision to record", "validation_error")
    if changes.get("mode", "discuss") not in MODES:
        raise KatzError("Unknown session mode", "validation_error", {"modes": MODES})
    if any(not re.fullmatch(r"[A-Za-z0-9_-]+", name) for name in changes.get("spotters", [])):
        raise KatzError("Invalid spotter name", "validation_error")
    if "models" in changes:
        changes.setdefault("model_count", len(changes["models"]))
        if changes["model_count"] != len(changes["models"]):
            raise KatzError("Model count and distinct names disagree", "validation_error")
    elif "model_count" in changes:
        changes["models"] = []
    if "investigate" in changes and changes["investigate"] != ["all"]:
        ids = [_resolve_issue_id(dest, key) for key in changes["investigate"]]
        changes["investigate"] = list(dict.fromkeys(ids))
    previous = session_state(dest)["brief"]
    # A changed selection gets fresh artifacts, even if an earlier pilot is waiting for approval.
    scope = ("models", "model_count", "section", "spotters")
    if any(k in changes and previous.get(k) != changes[k] for k in scope):
        changes["plan"] = "review-" + uuid4().hex[:12]
        (dest / "session" / changes["plan"]).mkdir(parents=True)
    append(session_dir(dest), "decision", changes=changes, **source)
    return session_state(dest)["brief"]


def explore(dest: Path, *, question: str | None = None, parent: str | None = None,
            issue: str | None = None, key: str | None = None,
            state: str | None = None, note: str | None = None) -> dict:
    questions = {item["id"]: item for item in session_state(dest)["explorations"]}
    if state and state not in STATES:
        raise KatzError("Unknown exploration state", "validation_error", {"states": STATES})
    if key is None:
        if not question or not question.strip():
            raise KatzError("Supply a research question", "validation_error")
        if parent is not None and parent not in questions:
            raise KatzError("Unknown parent exploration", "not_found")
        key = uuid4().hex[:12]
        changes = {"question": question.strip(), "parent": parent, "state": "active",
                   "issue": _resolve_issue_id(dest, issue) if issue else None}
    else:
        if key not in questions:
            raise KatzError("Unknown exploration", "not_found")
        changes = clean_fields(state=state)
        if not changes and not (note and note.strip()):
            raise KatzError("Supply a note or change of state", "validation_error")
    append(session_dir(dest), "exploration", id=key, changes=changes, note=note)
    return session_state(dest)["explorations"][0]


def briefing(dest: Path, pmap, canonical: Path) -> dict:
    state = session_state(dest)
    issues = [_load_issue(p.parent) for p in sorted((dest / "issues").glob("*/issue.json"))]
    return {
        "commit": dest.name, "ledger": str(dest.parent.parent), "canonical": str(canonical),
        "opening": canonical.read_text(encoding="utf-8")[:2200] if canonical.is_file() else None,
        "sections": [{"id": s["id"], "title": s.get("title")} for s in pmap.sections],
        "issues": [{k: i.get(k) for k in ("id", "title", "state")} for i in issues],
        **state,
    }


def profile_dir(ledger: Path) -> Path:
    """Siblings in a papers/ collection share explicit preferences only."""
    collection = ledger.parent.parent
    return (collection if collection.name == "papers" else ledger) / "researcher" / "preferences"


def profile(ledger: Path) -> dict:
    values = {}
    for event in events(profile_dir(ledger)):
        values.update(event["changes"])
    return {k: v for k, v in values.items() if v is not None}


def preference_survey(dest: Path, sections: list[dict], topics: list[str]) -> dict:
    """Save a local Survey and bind the question choices to this version."""
    from edsl import Survey, QuestionFreeText, QuestionCheckBox, QuestionMultipleChoice
    from .edsl_bridge import _save_and_verify_ep
    from .storage import sha256_file

    options = list(dict.fromkeys(topics + [s.get("title") or s["id"] for s in sections]))
    options = [label for label in options if label.strip()]
    if len(options) < 2:
        options.extend(["Central claim", "Supporting evidence"])
    options = list(dict.fromkeys(options))
    questions = [
        QuestionFreeText(question_name="goal", question_text="What would you like to learn or produce?"),
        QuestionCheckBox(question_name="focus", question_text="Which questions or parts of this paper deserve attention?",
                         question_options=options, min_selections=1, use_code=False),
        QuestionFreeText(question_name="avoid", question_text="What should we leave aside?"),
        QuestionMultipleChoice(question_name="mode", question_text=(
            "Discuss the paper, review with checkpoints, or delegate the review? Paid work still needs approval."),
            question_options=["discuss", "review", "auto"], use_code=False),
        QuestionMultipleChoice(question_name="model_count", question_text="How many independent models would you prefer?",
                               question_options=["Decide later", "1", "2", "3", "4", "5"], use_code=False),
        QuestionFreeText(question_name="deliverable", question_text="What output, if any, would be useful?"),
    ]
    folder = dest / "session" / "surveys"
    folder.mkdir(parents=True, exist_ok=True)
    survey_id = uuid4().hex[:12]
    path = folder / f"preferences-{survey_id}.ep"
    _save_and_verify_ep(Survey(questions), path)
    return append(session_dir(dest), "survey", id=survey_id, path=str(path), sha256=sha256_file(path),
                  questions=[{"name": q.question_name, "text": q.question_text,
                              "options": getattr(q, "question_options", None)} for q in questions])


def answer_survey(dest: Path, survey_id: str, answers: dict) -> dict:
    from .storage import sha256_file

    survey = next((e for e in events(session_dir(dest))
                   if e["kind"] == "survey" and e["id"] == survey_id), None)
    if not survey:
        raise KatzError("Survey not found for this version", "not_found")
    path = dest / "session" / "surveys" / f"preferences-{survey_id}.ep"
    if not path.is_file() or sha256_file(path) != survey["sha256"]:
        raise KatzError("Preference survey is missing or changed", "checksum_mismatch")
    if set(answers) != {q["name"] for q in survey["questions"]}:
        raise KatzError("Supply one answer for each survey question", "validation_error")
    for question in survey["questions"]:
        name, options = question["name"], question["options"]
        values = answers[name] if name == "focus" else [answers[name]]
        if (not isinstance(values, list) or not values
                or any(not isinstance(v, str) or (options and v not in options) for v in values)
                or len(set(values)) != len(values)):
            raise KatzError("Invalid survey answer", "validation_error", {"question": name})
    if not answers["goal"].strip():
        raise KatzError("Specify a goal", "validation_error")
    changes = dict(answers)
    count = changes["model_count"]
    changes["model_count"] = None if count == "Decide later" else int(count)
    return decide(dest, changes, survey_id=survey_id, answers=answers)


def conversation_step(session: dict, issues: list[dict], spotters: list[str],
                      run: dict | None) -> tuple[str, str, str] | None:
    """Return a discussion prompt, or defer to the existing artifact workflow."""
    brief = session["brief"]
    mode = brief.get("mode")
    if mode == "pause":
        return "discuss", "paused", "Leave this session paused until the researcher chooses a new direction."
    if mode == "report":
        return None
    active = next((q for q in session["explorations"] if q["state"] == "active"), None)
    if active:
        return "discuss", "explore_question", (
            f"Continue question {active['id']}: {active['question']} Check the evidence and prior notes. "
            "Discuss what you learned and save a note, a follow-up, or a change of state.")
    if not brief and session["surveys"] and not session["surveys"][-1]["answered"]:
        return "ask", "answer_survey", (
            "Offer the saved preference survey. Read its questions with katz session brief --history. "
            "Use katz session answer for the researcher's answers, or katz session set to continue informally.")
    if not brief and (run or issues or spotters):
        # Explicit low-level commands and pre-session workspaces can still run unattended.
        return None
    if not brief:
        return "ask", "introduce_paper", (
            "Read the manuscript and the researcher profile. Explain the main claim, approach, and one "
            "uncertainty in plain language. Offer two paper-specific questions and ask what would help "
            "most, including an explanation, an exploration, or a review. Record the reply with katz session set.")
    if mode in (None, "discuss"):
        return "discuss", "discuss_paper", (
            "Address the researcher's goal using specific passages. Offer a follow-up question, "
            "a scoped review, or a pause. Save decisions with katz session set and questions with katz session explore.")
    drafts = {i["id"] for i in issues if i["state"] == "draft"}
    if drafts:
        selected = brief.get("investigate", [])
        if selected == ["all"] or any(i in drafts for i in selected) or (mode == "auto" and not selected):
            return None
        return "discuss", "choose_findings", (
            "Check katz issue clusters. Summarize the most consequential draft concerns, uncertainties, "
            "and surprises. Ask which to pursue or park. Record choices with katz session set --investigate ID "
            "(repeat or use all), or start an exploration. Leave unselected drafts intact.")
    if issues or (run and run.get("status") == "ingested"):
        if mode == "review":
            return "ask", "choose_output", (
                "Explain the findings and limits of coverage. Ask whether to explore further, produce the "
                "requested deliverable, write a report (--mode report), or stop here (--mode pause).")
        return None
    if run and (run.get("status") in {"invalid", "packaged"} or
                (run.get("status") == "audited" and run.get("kind") != "spotter_pilot")):
        return None
    if mode == "review" and not brief.get("spotters") and not spotters:
        return "ask", "choose_checks", (
            "Propose checks and sections based on the goal, focus, and exclusions. Explain the tradeoffs "
            "and ask which checks to use. Record them with katz session set --spotter NAME (repeatable) "
            "and optionally --section ID. Holistic checks see the whole paper.")
    if not brief.get("models"):
        count = brief.get("model_count", session["profile"].get("model_count"))
        preference = f"The preference is {count} model(s). " if count else "Ask how many independent models would help. "
        return "ask", "choose_models", (
            preference + "Agree on model names and record each with katz session set --model NAME. "
            "Selecting models never authorizes a paid run.")
    return None
