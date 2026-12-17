"""End-to-end researcher conversations without remote execution."""
import json
import subprocess
from pathlib import Path

import pytest
from typer.testing import CliRunner

from katz.cli import app

runner = CliRunner()


def cli(*args, error=None):
    result = runner.invoke(app, list(map(str, args)))
    assert result.exit_code == (1 if error else 0), (result.stdout, result.exception)
    payload = json.loads(result.stdout)
    if error:
        assert payload["errors"][0]["code"] == error
    return payload["data"]


@pytest.fixture
def paper(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    source = tmp_path / "original.md"
    source.write_text("# Study\nA claim.\n## Methods\nA method.\n## Results\nSome evidence.\n")
    created = cli("workspace", "new", "rollout", "--from", source)
    workspace = tmp_path / "papers" / "rollout"
    assert Path(created["workspace"]) == workspace.resolve()
    assert not created["jobs_ready"]
    monkeypatch.chdir(workspace)
    return workspace


def test_separate_papers_share_only_explicit_profile(paper, monkeypatch):
    assert (paper / ".git").is_dir()
    assert not (paper / ".katz").exists()
    assert cli("next")["action"]["id"] == "introduce_paper"
    cli("session", "profile", "--expertise", "Econometrics", "--model-count", 2)
    cli("session", "set", "--goal", "Understand measurement", "--focus", "attrition")
    cli("session", "explore", "Does the sample change?")
    monkeypatch.chdir(paper.parent.parent)
    cli("workspace", "new", "other", "--from", "original.md")
    assert [w["name"] for w in cli("workspace", "list")] == ["other", "rollout"]
    assert cli("next")["action"]["id"] == "choose_workspace"
    monkeypatch.chdir(paper.parent / "other")
    brief = cli("session", "brief")
    assert brief["profile"]["expertise"] == "Econometrics"
    assert brief["brief"] == {} and not brief["explorations"]
    assert cli("next")["action"]["kind"] == "ask"
    assert subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip() == str(Path.cwd())
    monkeypatch.chdir(paper)
    assert cli("session", "brief")["brief"]["focus"] == ["attrition"]


def test_exploration_history_branch_pause_and_resume(paper):
    cli("session", "set", "--goal", "Explain the design", "--mode", "discuss")
    parent = cli("session", "explore", "Is selection plausible?")["id"]
    child = cli("session", "explore", "Who left?", "--parent", parent)["id"]
    assert child in cli("next")["action"]["purpose"]
    cli("session", "update", child, "--note", "See table 2", "--state", "parked")
    assert parent in cli("next")["action"]["purpose"]
    cli("session", "set", "--mode", "pause")
    assert cli("next")["action"]["id"] == "paused"
    cli("session", "set", "--mode", "discuss")
    cli("session", "update", parent, "--state", "done")
    cli("session", "update", child, "--state", "active")
    resume = cli("session", "brief", "--history")
    assert resume["brief"]["goal"] == "Explain the design"
    assert resume["explorations"][0]["notes"] == ["See table 2"]
    assert resume["explorations"][0]["parent"] == parent
    assert len(resume["history"]) == 8
    cli("session", "explore", "Bad", "--parent", "unknown", error="not_found")
    assert cli("issue", "list") == []


def test_native_survey_bound_to_decisions(paper):
    from edsl import Survey
    survey = cli("session", "survey", "--topic", "Does attrition bias effects?")
    assert cli("next")["action"]["id"] == "answer_survey"
    saved = Survey.git.load(survey["path"])
    assert "Methods" in saved.get("focus").question_options
    assert "Does attrition bias effects?" in saved.get("focus").question_options
    path = paper / "answers.json"
    answers = {"goal": "Understand the effect", "focus": ["Methods"], "avoid": "Style",
               "model_count": "2", "mode": "review", "deliverable": "A memo"}
    path.write_text(json.dumps({**answers, "focus": ["unknown"]}))
    cli("session", "answer", survey["id"], "--input", path, error="validation_error")
    assert not cli("session", "brief")["brief"]
    path.write_text(json.dumps(answers))
    result = cli("session", "answer", survey["id"], "--input", path)
    assert result["model_count"] == 2
    assert cli("session", "brief", "--history")["history"][-1]["answers"] == answers
    assert cli("next")["action"]["id"] == "choose_checks"


def test_guided_pilot_and_investigation(paper):
    from edsl import Jobs, ModelList
    cli("session", "set", "--goal", "Assess causality", "--mode", "review",
        "--spotter", "causal_language", "--section", "results", "--model-count", 1)
    assert cli("next")["action"]["id"] == "choose_models"
    cli("session", "set", "--model", "test")
    for expected in ("init_spotter_catalog", "enable_selected_spotter", "build_pilot_jobs", "build_spotter_models",
                     "register_execution_plan"):
        action = cli("next")["action"]
        assert action["id"] == expected, action
        assert action["command"][0] == "katz"
        cli(*action["command"][1:])
    action = cli("next")["action"]
    assert action["id"] == "run_jobs" and action["requires_user_approval"]
    jobs = Jobs.git.load(action["command"][2])
    assert len(jobs.scenarios) == 1 and jobs.scenarios[0]["section_id"] == "results"
    assert len(ModelList.git.load(action["command"][4])) == 1
    # Changing the scope must not redirect approval to the previous package.
    cli("session", "set", "--section", "methods")
    revised = cli("next")["action"]
    assert revised["id"] == "build_pilot_jobs"
    assert revised["command"][-1] != action["command"][2]
    assert Path(action["command"][2]).is_file()
    ids = [cli("issue", "write", "--title", title, "--body", "Check.", "--byte-start", 0, "--byte-end", 5)["id"]
           for title in ("First", "Second")]
    assert cli("next")["action"]["id"] == "choose_findings"
    cli("session", "set", "--investigate", ids[1][:12])
    packet = cli(*cli("next")["action"]["command"][1:])
    assert packet["issue"]["id"] == ids[1]
    cli("issue", "investigate", "--id", ids[1], "--verdict", "uncertain")
    assert cli("next")["action"]["id"] == "choose_findings"
    assert cli("issue", "show", ids[0])["state"] == "draft"
    cli("session", "set", "--mode", "report")
    assert cli("next")["action"]["id"] == "write_referee_report"


def test_legacy_in_place_and_ambiguity(paper):
    (paper / "katz").rename(paper / ".katz")
    assert cli("paper", "status")["valid"]
    assert cli("init")["path"] == str(paper / ".katz")
    assert not (paper / "katz").exists()
    (paper / "katz/versions").mkdir(parents=True)
    cli("next", error="ambiguous_ledger")


def test_unstructured_text_does_not_block_discussion(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "notes.md").write_text("An interesting claim without a heading.\n")
    cli("workspace", "new", "notes", "--from", "notes.md")
    monkeypatch.chdir(tmp_path / "papers" / "notes")
    assert cli("next")["action"]["id"] == "introduce_paper"
    cli("session", "set", "--mode", "discuss", "--goal", "Explain the claim")
    assert cli("next")["action"]["id"] == "discuss_paper"
    cli("session", "set", "--mode", "auto", "--model", "test")
    assert cli("next")["action"]["id"] == "discuss_sections"


def test_standalone_entry_offers_a_workspace_before_git_init(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    action = cli("next")["action"]
    assert action["id"] == "choose_source" and action["kind"] == "ask"
    assert not action["mutates_state"]
    assert not list(tmp_path.iterdir())
