# katz — paper review ledger

katz is a version-aware ledger for paper review artifacts. It stores manuscripts, issues, investigations, and spotters keyed to git commits.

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

## Agent entry point

```bash
katz agent bootstrap   # read-only repository and prerequisite discovery
katz agent next        # one highest-priority action
katz capabilities      # contracts, schemas, integrations, and safety
katz issue next        # one complete investigation packet
katz ingest PATH       # read-only artifact detection and ingestion preview
```

Actions are command arrays annotated with mutation, network, and user-approval
requirements. Codex and Claude Code instruction templates are available through
`katz agent instructions`.

## Typical workflow

1. **Register the paper**: Convert PDF to markdown, register with katz
2. **Chunk the paper**: Add section boundaries for the manuscript
3. **Configure spotters**: Read the paper, decide what to look for, enable appropriate spotters
4. **Find issues**: Run spotters across the manuscript (parallelized via EDSL or sequentially)
5. **Investigate issues**: Verify each flagged issue against the full manuscript and code (expect ~5–10% confirmation rate)
6. **(Optional) Report**: Generate an HTML review report and/or file a GitHub issue

## Key concepts

- **Spotter catalog** (`katz/spotters/`): Available review criteria, shared across versions. Initialize with `katz spotter init-catalog`.
- **Enabled spotters** (per-version): Subset of the catalog selected for this review. Enable with `katz spotter enable <name>`.
- **Spotter scopes**: `section` spotters run on one section at a time (parallelizable). `holistic` spotters need the full manuscript.
- **Issues** use a directory-per-issue layout with append-only `status/` and `investigations/` subdirectories. State is never overwritten.
- **Issue states**: draft, open, confirmed, rejected, resolved, wontfix.

## Available skills

Run `katz guide skills` to list all available skills with descriptions.
Run `katz guide skill <name>` to read a specific skill's full instructions.
Run `katz guide script <skill-name>/<path>` to read a script file.

## Quick command reference

```
katz paper status                     # check registration
katz paper section <id>               # get section details
katz paper find <text>                # locate text by byte offset
katz paper review-jobs --output one-shot-review.jobs.ep  # attach the whole paper and figures
katz review add referee-report.md                        # preserve a human review
katz review jobs <review-id> --output journal-review.jobs.ep
katz spotter init-catalog             # populate spotter catalog
katz spotter catalog                  # list available spotters
katz spotter enable <name>            # enable for this review
katz spotter list                     # list enabled spotters
katz issue write --title ... --byte-start ... --byte-end ... --body ...
katz issue update --id <id> --state confirmed --reason "..."
katz issue investigate --id <id> --verdict confirmed --notes "..."
katz issue list [--state ...] [--section ...] [--spotter ...]
katz issue show <id>                  # full record with history
```
