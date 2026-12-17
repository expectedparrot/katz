"""Task-specific skill discovery for coding agents."""
from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer

from ..errors import KatzError, emit_json, fail
from ..skill_catalog import describe, install_router, search, show, skill_names

skills_app = typer.Typer(help="Start with katz skills show katz-harness. Load task guidance on demand.")


@skills_app.command("list")
def skills_list() -> None:
    """List the skills bundled with this Katz installation."""
    emit_json({"skills": [describe(name) for name in skill_names()]})


@skills_app.command("search")
def skills_search(query: str, snippets: bool = typer.Option(False, "--snippets")) -> None:
    """Find a task and its exact show command."""
    try:
        emit_json({"query": query, "results": search(query, snippets)})
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)


@skills_app.command("show")
def skills_show(name: str, reference: Optional[str] = typer.Option(None, "--reference")) -> None:
    """Read SKILL.md or a listed reference such as scripts/gather_review_data.py."""
    try:
        emit_json(show(name, reference))
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)


@skills_app.command("install")
def skills_install(
    target: Path = typer.Option(..., "--target", help="The host's skills directory."),
    link: bool = typer.Option(False, "--link", help="Link the router directly to this installation."),
    bind: bool = typer.Option(False, "--bind", help="Include this environment's executable path in the instructions."),
) -> None:
    """Install only katz-harness. Keep specialist skills with the matching CLI."""
    try:
        emit_json(install_router(target, link=link, bind=bind))
    except KatzError as exc:
        fail(exc.message, exc.code, exc.details)
    except OSError as exc:
        fail(str(exc), "skill_install_error", {"target": str(target)})
