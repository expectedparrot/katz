---
name: review-paper
description: Bootstrap a full paper review using katz
allowed-tools: Read, Bash, Glob, Grep
user-invocable: true
---

# Review Paper

Orchestrates a full paper review using katz. Start here.

## Usage

```
/review-paper
```

## Research conversations

Follow `katz next` in the selected paper workspace. For `ask` and `discuss`,
read the context command, talk to the researcher and save their decision.
A context command alone cannot advance a conversation. Check the approval,
network and mutation flags for `do` actions.

Use `katz session brief` to resume. Explain the paper and offer specific
questions before proposing checks. Save goals with `katz session set` and
follow-ups with `katz session explore`. Use `katz session profile` only for
preferences the researcher wants shared across papers. Discuss consequential
drafts before investigation. Respect pauses and only produce requested outputs.

See `katz docs show workflow` for survey answers, review modes and examples.
Read the active version directory from `katz paper status` for legacy ledgers.

## Optional full review

Begin with the read-only agent contract:

```bash
katz agent bootstrap
katz agent next
```

Follow the returned command arrays only after checking their mutation, network,
and approval flags. Call `katz agent next` again after each completed action.
Run `katz capabilities` when feature or schema discovery is needed. The
step-by-step procedure below explains the judgment behind that state machine.

Run `katz guide overview` for additional background.

Follow the remaining steps only within the agreed review scope. At each step, **check prerequisites before proceeding** — if a step is already done, skip it.

### 1. Register the paper

Check: `katz paper status` — if `"valid": true`, skip to step 2.

Otherwise: `katz guide skill register-paper` — convert the PDF to markdown and register it.

### 2. Chunk into sections

Check: `katz paper status` — if `"sections"` > 0, skip to step 3.

Quick path: `katz paper auto-chunk` — automatically detects markdown headings and creates sections. Verify with `katz paper status` and spot-check a few sections with `katz paper section <id>`.

Manual path: `katz guide skill chunk-paper` — for more control over section boundaries.

### 3. Configure spotters

Check: `katz spotter list` — if spotters are already enabled, skip to step 4.

Follow: `katz guide skill configure-spotters` — read the paper, enable relevant spotters from the catalog, and add custom ones for paper-specific concerns.

### 4. Evaluate the paper

Check: `katz eval list` — if criteria are already enabled, proceed. Otherwise:

```bash
katz eval init-catalog
```

Then enable the criteria you want (or enable all):

```bash
# Enable specific ones
katz eval enable abstract_conveys_findings
katz eval enable design_matches_claims
# ... etc
```

Follow: `katz guide skill eval-paper` — read the paper and write narrative responses for each criterion.

### 5. Run the agreed checks

Use the exact pilot command returned by `katz next`. Preserve the ModelList,
register the plan, inspect Jobs, check the estimate and run `ep check`.
Only use an external `ep run` after approval for this scope and cost.
Audit pilot Results with `katz results audit RESULTS --jobs JOBS` before a
large run. Repeat the checks for the full review. Keep separate run paths.
Audit every Results file against its exact Jobs. Preview `katz ingest RESULTS`
and inspect the returned contract before applying. Preserve incomplete runs,
retries and merge provenance. Never count missing responses as negatives.

For a whole-paper assessment including figures, use `katz paper review-jobs`
and inspect attached files before seeking approval. Ground actionable
comments against exact manuscript passages before recording draft issues.

### Optional: ingest a human journal review

When a referee report, editor letter, or revise-and-resubmit review already
exists, preserve the original before parsing it:

```bash
katz review add reviews/reviewer-2.md \
  --reviewer "Reviewer 2" \
  --venue "Journal name" \
  --round R1
katz review jobs <review-id> --output journal-review.jobs.ep
# Inspect the attached private material and obtain permission before external execution.
katz review ingest journal-review-results.ep
```

The parsing job receives both the preserved review and canonical manuscript.
It is instructed to preserve the human reviewer’s meaning, exclude praise and
editorial logistics, and return exact quotations for actionable comments.
Ingestion checks the commit, review ID, and manuscript quotation, skips
ungrounded candidates, and files the rest as draft issues carrying the exact
reviewer comment and source-review provenance. Inspect every parsed draft
before confirming it. Avoid committing confidential reviewer identities or
editor-only material to a repository that may become public.

### 6. Merge duplicate issues

The EDSL sweep often produces many near-duplicates (e.g., 5 issues about the same claim from different models). Inspect `katz issue clusters` and discuss priorities first. For confirmed duplicates within the agreed scope, use the merge command.

```bash
katz issue merge --ids <id1>,<id2>,<id3> --title "Concise merged title"
```

This creates a single parent issue and marks the children as wontfix. Read through `katz issue list --state draft` and merge issues that point to the same underlying concern.

### 7. Investigate issues

Follow: `katz guide skill investigate-issues` — review selected drafts against the manuscript and repository. Leave other drafts intact.

Use `katz issue next` to retrieve one deterministic investigation packet with
the full issue, numbered manuscript context, source-review metadata, frozen
spotter procedure, allowed verdicts, and exact follow-up command shape.

For each issue, read the manuscript context, determine a verdict (confirmed/rejected/uncertain), and record it with `katz issue investigate` and `katz issue update`.

### 8. Write and finalize the referee report

Follow: `katz guide skill referee-report` — synthesize the investigated issues into a narrative referee report.

Only proceed if requested. Run `katz validate` first. Write the report at `writeup/report.md`, then use
`katz report finalize --report writeup/report.md` for source validation. Run
the exact `--apply` command it returns to compile the standalone narrative HTML
and issue explorer together. Do not compile or check these artifacts through a
separate package.

At each step, read the skill instructions and follow them. Use `katz guide script <path>` to inspect any scripts before running them.

## Sharing

Only publish on explicit authorization. For approved GitHub issue creation
load `katz skills show create-github-issues`. Keep confidential reviews,
credentials and unpublished manuscripts private.
