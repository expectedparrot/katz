"""Agent-facing session memory and optional researcher surveys."""
from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer

from ..errors import KatzError, emit_json, fail
from ..session import (
    answer_survey, append, briefing, clean_fields, decide, events, explore, preference_survey,
    profile, profile_dir, session_dir,
)
from ..storage import ensure_initialized, latest_review_run, ledger_lock, load_version, read_json

session_app = typer.Typer(help="Resume a paper discussion and record researcher decisions.")


@session_app.command("brief")
def session_brief(history: bool = typer.Option(False, "--history", help="Include the full decision and exploration history.")) -> None:
    """Read the opening, sections, preferences, issues and open questions."""
    try:
        _, dest, _, pmap, canonical = load_version(None)
        data = briefing(dest, pmap, canonical)
        data["profile"] = profile(dest.parent.parent)
        last_run = latest_review_run(dest)
        if last_run:
            data["last_run"] = {k: last_run.get(k) for k in ("kind", "status", "scenario_count", "jobs_path", "results_path")}
            audit = last_run.get("audit") or {}
            data["last_run"]["coverage"] = {k: audit.get(k) for k in ("complete", "expected_answers", "valid_answers")}
        if history:
            data["history"] = events(session_dir(dest))
        emit_json(data)
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)


@session_app.command("profile")
def session_profile(
    expertise: Optional[str] = None,
    focus: list[str] = typer.Option(None, "--focus"),
    style: Optional[str] = typer.Option(None, help="Preferred explanation and review style."),
    model_count: Optional[int] = typer.Option(None, min=1),
    reset: bool = typer.Option(False, "--reset", help="Clear current defaults, retaining previous decisions."),
) -> None:
    """Show or update reusable preferences. Shared across sibling workspaces in papers/."""
    try:
        ledger = ensure_initialized()
        path = profile_dir(ledger)
        changes = clean_fields(expertise=expertise, focus=focus, style=style, model_count=model_count)
        if changes or reset:
            with ledger_lock(path):
                if reset:
                    changes = {**dict.fromkeys(profile(ledger)), **changes}
                append(path, "profile", changes=changes)
        emit_json({"path": str(path), "profile": profile(ledger)})
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)


@session_app.command("set")
def session_set(
    goal: Optional[str] = None,
    focus: list[str] = typer.Option(None, "--focus", help="Repeat to replace this paper's priorities."),
    avoid: Optional[str] = None,
    mode: Optional[str] = typer.Option(None, help="discuss, review with checkpoints, auto, pause, or report."),
    model_count: Optional[int] = typer.Option(None, min=1, help="Desired count. This never approves spending."),
    models: list[str] = typer.Option(None, "--model", help="Repeat for specific model names."),
    spotters: list[str] = typer.Option(None, "--spotter", help="Repeat to select checks for the review."),
    section: Optional[str] = typer.Option(None, help="Limit section checks to this ID. Use all to reset."),
    investigate: list[str] = typer.Option(None, "--investigate", help="Repeat for specific draft IDs, or use all."),
    deliverable: Optional[str] = None,
    note: Optional[str] = typer.Option(None, help="Record context or why the plan changed."),
) -> None:
    """Append a decision for the active version. Omitted fields keep their values."""
    try:
        _, dest, _, pmap, _ = load_version(None)
        changes = clean_fields(goal=goal, focus=focus, avoid=avoid, mode=mode,
                               model_count=model_count, models=models, spotters=spotters,
                               section=section, investigate=investigate, deliverable=deliverable, note=note)
        if section and section != "all" and section not in {s["id"] for s in pmap.sections}:
            raise KatzError("Unknown section", "not_found")
        with ledger_lock(dest.parent.parent):
            emit_json(decide(dest, changes))
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)


@session_app.command("explore")
def session_explore(
    question: str, parent: Optional[str] = None, issue: Optional[str] = None,
) -> None:
    """Start a question or branch from another exploration, optionally linking an issue."""
    try:
        _, dest, *_ = load_version(None)
        with ledger_lock(dest.parent.parent):
            emit_json(explore(dest, question=question, parent=parent, issue=issue))
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)


@session_app.command("update")
def session_update(
    key: str, note: Optional[str] = None,
    state: Optional[str] = typer.Option(None, help="active, parked, or done"),
) -> None:
    """Record evidence or a conclusion, park a question, or resume it."""
    try:
        _, dest, *_ = load_version(None)
        with ledger_lock(dest.parent.parent):
            emit_json(explore(dest, key=key, state=state, note=note))
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)


@session_app.command("survey")
def session_survey(topics: list[str] = typer.Option(None, "--topic", help="Repeat for manuscript-specific questions.")) -> None:
    """Create and verify a local EDSL preference Survey using this paper's sections."""
    try:
        _, dest, _, pmap, _ = load_version(None)
        emit_json(preference_survey(dest, pmap.sections, topics or []))
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)
    except Exception as exc:
        fail(str(exc), "edsl_error")


@session_app.command("answer")
def session_answer(survey_id: str, answers: Path = typer.Option(..., "--input", exists=True, dir_okay=False)) -> None:
    """Record the researcher's JSON answers by question name, using option labels."""
    try:
        _, dest, *_ = load_version(None)
        with ledger_lock(dest.parent.parent):
            emit_json(answer_survey(dest, survey_id, read_json(answers)))
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)
