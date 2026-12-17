"""Offline smoke tests for agent setup and the public skill interface."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shlex
import subprocess
import sys

import pytest
from typer.testing import CliRunner

from katz.cli import app
from katz.skill_catalog import skill_names

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "harnesses/install.sh"


def skills(*args, error=None):
    result = CliRunner().invoke(app, ["skills", *map(str, args)])
    assert result.exit_code == (1 if error else 0), (result.stdout, result.exception)
    payload = json.loads(result.stdout)
    if error:
        assert payload["errors"][0]["code"] == error
    return payload["data"]


def test_search_show_and_references(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert {s["name"] for s in skills("list")["skills"]} == set(skill_names())
    router = skills("show", "katz-harness")
    assert router["files"][0]["path"] == "SKILL.md"
    assert "katz next" in router["files"][0]["content"]
    result = skills("search", "survey preferences", "--snippets")["results"][0]
    assert result["name"] == "research-session"
    assert "session survey" in skills(*shlex.split(result["show_command"])[2:])["files"][0]["content"]
    assert "snippet" in result
    assert "def main" in skills("show", "referee-report", "--reference",
                                "scripts/gather_review_data.py")["files"][0]["content"]
    skills("show", "referee-report", "--reference", "../SKILL.md", error="not_found")
    skills("show", "../katz-harness", error="not_found")
    assert not list(tmp_path.iterdir())


def test_install_replay_and_conflicts(tmp_path):
    target = tmp_path / "agent skills"
    args = ("install", "--target", target, "--bind")
    assert skills(*args)["status"] == "installed"
    dest = target / "katz-harness" / "SKILL.md"
    assert "export PATH=" in dest.read_text()
    assert skills(*args)["status"] == "unchanged"
    dest.write_text("My own skill")
    skills(*args, error="skill_conflict")
    assert dest.read_text() == "My own skill"
    linked = tmp_path / "linked"
    assert skills("install", "--target", linked, "--link")["status"] == "linked"
    assert skills("install", "--target", linked, "--link")["status"] == "unchanged"
    skills("install", "--target", linked, error="skill_conflict")


def executable(path, body):
    path.write_text("#!/bin/bash\nset -eu\n" + body + "\n")
    path.chmod(0o755)


@pytest.fixture
def setup_env(tmp_path):
    home = tmp_path / "test home"
    tools = tmp_path / "bin"
    home.mkdir()
    tools.mkdir()
    env = dict(os.environ, HOME=str(home), PATH=str(tools) + os.pathsep + os.environ["PATH"],
               XDG_DATA_HOME=str(home / "data"), PYTHONPATH=str(ROOT / "src"))
    executable(tools / "katz", f'exec {shlex.quote(sys.executable)} -m katz.cli "$@"')
    return home, tools, env


@pytest.mark.parametrize("host,folder", [
    ("codex", ".agents/skills"), ("claude-code", ".claude/skills"),
    ("cursor", ".cursor/skills"), ("copilot", ".agents/skills"),
    ("opencode", ".config/opencode/skills"), ("pi", ".pi/agent/skills"),
    ("amp", ".agents/skills"), ("vibe", ".agents/skills"), ("muse", ".agents/skills"),
    ("fx", ".fx/skills"), ("antigravity", ".gemini/config/skills"),
    ("kiro", ".kiro/skills"), ("cline", ".cline/skills"),
])
def test_existing_cli_setup(tmp_path, setup_env, host, folder):
    home, _, env = setup_env
    subprocess.run(["bash", INSTALL, host, "--setup", "router"], cwd=tmp_path, env=env,
                   capture_output=True, check=True)
    text = (home / folder / "katz-harness/SKILL.md").read_text()
    assert "name: katz-harness" in text and "katz skills search" in text
    assert not (tmp_path / "katz").exists()


@pytest.mark.parametrize("host,scope", [("codex", "user"), ("claude-code", "project")])
def test_managed_setup_uses_matching_cli_without_launch(tmp_path, setup_env, host, scope):
    home, tools, env = setup_env
    # Stub only dependency acquisition. Execute the package CLI for actual skill installation.
    managed = home / "data/katz/harness-venv" if scope == "user" else tmp_path / ".katz-venv"
    binary = managed / "bin"
    binary.mkdir(parents=True)
    (binary / "python").symlink_to(sys.executable)
    executable(binary / "katz", f'export PYTHONPATH={shlex.quote(str(ROOT / "src"))}\nexec {shlex.quote(sys.executable)} -m katz.cli "$@"')
    executable(binary / "ep", 'test "$1" = --help')
    executable(tools / "uv", 'test "$1" = pip && test "$2" = install\nprintf "%s\\n" "$@" > "$HOME/install-args"')
    executable(tools / "katz", "exit 99")
    executable(tools / "codex", 'touch "$HOME/launched"')
    executable(tools / "claude", 'touch "$HOME/launched"')
    user_bin = home / ".local/bin"
    user_bin.mkdir(parents=True)
    (user_bin / "katz").write_text("existing")
    env["KATZ_REQUIREMENT"] = str(ROOT)
    subprocess.run(["bash", INSTALL, host, "--setup", scope], env=env, cwd=tmp_path, check=True)
    assert (home / "install-args").read_text().splitlines()[-1] == str(ROOT)
    target = home / ".agents/skills" if scope == "user" else tmp_path / ".claude/skills"
    assert (target / "katz-harness/SKILL.md").is_file()
    assert (user_bin / "katz").read_text() == "existing"
    assert not (home / "launched").exists()


def test_readme_and_setup_selectors_agree():
    import re

    readme = (ROOT / "README.md").read_text()
    guide = (ROOT / "harnesses/README.md").read_text()
    tutorial = (ROOT / "docs/index.html").read_text()
    agents = re.findall(r"^\| \[([^\]]+)\]\((https://\S+)\) \| `([\w-]+)` \| `([\w-]+)` \| `~/",
                        guide, re.MULTILINE)
    assert len({host for _, _, host, _ in agents}) == 13
    installer = "https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh"
    for name, url, host, binary in agents:
        section = readme.split(f"<strong>{name}</strong></summary>")[1].split("</details>")[0]
        assert f"[Install {name}]({url})" in section
        for mode in ("--setup user", "--launch"):
            assert f"curl -fsSL {installer} | bash -s -- {host} {mode}" in section.splitlines()
        assert f'<option value="{host}" data-url="{url}" data-bin="{binary}">{name}</option>' in tutorial
    assert skills("search", "explain a paper")["results"][0]["name"] == "research-session"
