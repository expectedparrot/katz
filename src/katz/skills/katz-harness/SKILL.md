---
name: katz-harness
description: Use Katz to read, explain, explore or review a research paper, prepare a referee report, check manuscript claims against code and figures, or resume a paper discussion. Use for Katz workspaces, researcher preferences and anchored review findings.
---

# Katz for coding agents

Work with the researcher in this conversation. Use the installed `katz` CLI to
remember decisions and evidence. Do not launch another coding agent.

Run `katz guide` and `katz next` in the working directory. Read the JSON
`status`, `data`, `warnings` and `errors`. If a command is missing, check
`katz version` and the executable path. Use the same installation for the
whole session. No login or model call is needed to discuss a paper.

## Start or resume

- If the request names a file, use it. For a standalone manuscript use
  `katz workspace new NAME --from SOURCE` and enter the returned workspace
  under `papers/`. For an existing paper repository follow `katz next`.
  Confirm ambiguous choices. Check converted text, figures and tables.
- To resume, use `katz workspace list` at the collection and enter the
  chosen workspace. Read `katz session brief` in a registered paper.
  Respect saved priorities, exclusions and pauses. Start with the user's
  current question. When no paper or task is specified, ask what to read.
- Read the canonical manuscript beyond the excerpt. Explain the central
  claim and its evidence in the researcher's terms. Offer two specific
  questions the paper raises. Ask what would help most before proposing
  a review. Use the host's question controls when available or ask in chat.
  Wait for the answer. Avoid asking again about choices already made.
- For each `ask` or `discuss` action, use the read-only command for context
  and address its purpose in the conversation. Save decisions with
  `katz session set`. For `do`, check the mutation, network and approval
  flags. Rerun `katz next` after each material stage. A discussion can end
  with an explanation or an open question.

## Look up just the relevant skill

Run `katz skills search "task" --snippets` and follow the matching
`show_command`. Use `katz skills show NAME --reference SKILL.md` for known
tasks. Use CLI help for flags. Older slash commands in examples name skills
you can look up this way.

| Task | Skill |
| --- | --- |
| Explain, explore, elicit preferences or resume | `research-session` |
| Prepare source and map sections | `register-paper`, `chunk-paper` |
| Choose checks or plan a review | `configure-spotters`, `review-paper` |
| Check analysis code, figures or a claim | `review-repo`, `review-figures`, `investigate-issues` |
| Suggest revisions or write an agreed report | `suggest-fixes`, `referee-report` |

## Keep the researcher in control

Agree on scope, checks, model count and names. Use a pilot before a large
run. Katz packages native EDSL Jobs. Only an explicit external `ep run`
executes them. Inspect Jobs and estimated cost, run `ep check`, and obtain
approval before paid execution. Keep authentication in EDSL. Never expose
keys. Never upload a manuscript, share a survey or publish without authority.

Preserve plans, Jobs, ModelLists, Results and retries. Audit against the
originating Jobs. Missing or malformed answers are incomplete. Summarize
draft clusters and ask which to pursue unless delegated. Verify the exact
manuscript and repository evidence before deciding a verdict. Run
`katz validate` before finalizing a requested report.
