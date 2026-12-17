#!/usr/bin/env python3
"""Launch an interactive Claude Code session with full katz knowledge.

Usage:
    autokatz              # interactive review session
    autokatz --status     # just print paper status and exit
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path


SKILLS_DIR = Path(__file__).parent / "skills"
OVERVIEW_PATH = Path(__file__).parent / "OVERVIEW.md"
INITIAL_USER_PROMPT = (
    "Start this autokatz session now. Give me the concise welcome message and "
    "overview described in your First Response instructions, including current "
    "katz state and the next likely step. Do not start any long-running work."
)


def load_overview():
    if OVERVIEW_PATH.exists():
        return OVERVIEW_PATH.read_text(encoding="utf-8")
    return ""


def load_all_skills():
    """Load all SKILL.md files into a single document."""
    skills = []
    if not SKILLS_DIR.is_dir():
        return ""
    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        skill_file = skill_dir / "SKILL.md"
        if skill_file.exists():
            content = skill_file.read_text(encoding="utf-8")
            skills.append(f"## Skill: {skill_dir.name}\n\n{content}")
    return "\n\n---\n\n".join(skills)


def get_paper_status():
    """Get current katz paper status, or None if not initialized."""
    try:
        result = subprocess.run(
            ["katz", "paper", "status"],
            capture_output=True, text=True, check=True,
        )
        payload = json.loads(result.stdout)
        return payload["data"] if payload.get("status") in {"ok", "warning"} else None
    except (subprocess.CalledProcessError, json.JSONDecodeError, FileNotFoundError):
        return None


def get_katz_state():
    """Get a summary of the current katz state."""
    lines = []

    status = get_paper_status()
    if status:
        lines.append(f"Paper: {status.get('source_root', 'unknown')} @ {status['commit'][:8]}")
        lines.append(f"Sections: {status.get('sections', 0)}, Sentences: {status.get('sentences', 0)}")
        lines.append(f"Valid: {status.get('valid', False)}")

        # Count issues by state
        try:
            result = subprocess.run(
                ["katz", "issue", "list"], capture_output=True, text=True, check=True
            )
            issues = json.loads(result.stdout)["data"]
            from collections import Counter
            states = Counter(i.get("state") for i in issues)
            if issues:
                state_parts = [f"{s}: {n}" for s, n in sorted(states.items())]
                lines.append(f"Issues: {len(issues)} total ({', '.join(state_parts)})")
        except Exception:
            pass

        # Count evals
        try:
            result = subprocess.run(
                ["katz", "eval", "results"], capture_output=True, text=True, check=True
            )
            evals = json.loads(result.stdout)["data"]
            if evals:
                lines.append(f"Evaluations: {len(evals)} completed")
        except Exception:
            pass

        # Count enabled spotters
        try:
            result = subprocess.run(
                ["katz", "spotter", "list"], capture_output=True, text=True, check=True
            )
            spotters = json.loads(result.stdout)["data"]
            if spotters:
                lines.append(f"Spotters: {len(spotters)} enabled")
        except Exception:
            pass
    else:
        lines.append("No katz project initialized in this directory.")
        lines.append("Run `katz next` to select or start a paper workspace.")

    return "\n".join(lines)


def build_system_prompt():
    """Build the full system prompt for the Claude Code session."""
    overview = load_overview()
    router = (SKILLS_DIR / "katz-harness" / "SKILL.md").read_text(encoding="utf-8")
    state = get_katz_state()

    prompt = f"""# katz — Paper Review Assistant

You are assisting with an academic paper review using katz, a version-aware
ledger for paper review artifacts. You have full knowledge of katz's capabilities
and all available skills.

## Current State

{state}

## First Response

Run `katz guide` and `katz next`. For a collection, offer the available papers.
For a registered paper, use `katz session brief` to resume its goals and open
questions. Follow the action kind. For a new discussion, read the manuscript,
explain its main argument and evidence, and offer paper-specific directions.
Wait for the researcher's response before configuring or expanding a review.
Respect pauses and never start long-running work in the opening message.

## How katz Works

{overview}

## Agent guide

{router}

Load specialist guidance only as needed with `katz skills search` and
`katz skills show`. Never launch a nested agent.
"""
    return prompt


def build_claude_command(prompt_path):
    """Build the Claude Code command for an interactive autokatz session."""
    return [
        "claude",
        "--append-system-prompt-file",
        str(prompt_path),
        INITIAL_USER_PROMPT,
    ]


def main():
    parser = argparse.ArgumentParser(
        description="Launch an interactive Claude Code session with full katz knowledge",
    )
    parser.add_argument("--status", action="store_true",
                        help="Print paper status and exit")
    parser.add_argument("--print-prompt", action="store_true",
                        help="Print the system prompt and exit (for debugging)")
    args = parser.parse_args()

    if args.status:
        print(get_katz_state())
        return

    prompt = build_system_prompt()

    if args.print_prompt:
        print(prompt)
        return

    # Write prompt to a temp file to avoid shell escaping issues
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".md", prefix="autokatz_prompt_", delete=False
    ) as f:
        f.write(prompt)
        prompt_path = f.name

    try:
        # Launch claude with the katz system prompt appended
        cmd = build_claude_command(prompt_path)
        os.execvp("claude", cmd)
    except FileNotFoundError:
        print("Error: 'claude' command not found. Install Claude Code first:", file=sys.stderr)
        print("  https://claude.ai/claude-code", file=sys.stderr)
        sys.exit(1)
    finally:
        # Clean up temp file (only reached if execvp fails)
        try:
            os.unlink(prompt_path)
        except OSError:
            pass


if __name__ == "__main__":
    main()
