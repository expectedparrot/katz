# Katz manuscript-review instructions

Start with `katz skills show katz-harness` and read `data.files[0].content`.
Look up specialist guidance with `katz skills search "task" --snippets`.
Use Katz as the version-aware source of truth for manuscript review.

1. Run `katz guide`, then `katz next`. Rerun `katz next` after every material
   stage and follow the returned recommendation.
2. Confirm the canonical manuscript before registration when more than one
   candidate exists. Prepare PDF or LaTeX sources as Markdown first. For LaTeX,
   verify expanded input/include dependencies and the structural table/media
   audit. Text dependencies must stay inside the repository; sibling-directory
   graphics are permitted but recorded as external assets. Never pass
   `--allow-lossy` for missing media without user approval.
3. Let EDSL own authentication. Use `ep auth login`, inspect redacted local
   state with `ep profiles current`, and run `ep check` before remote work.
   Never print or copy API-key values into prompts or Katz records.
4. Use the five-scenario pilot returned by `katz next` before a large
   run. Inspect Jobs, ask before selecting a paid model, and preserve both
   `.jobs.ep` and Results `.ep` artifacts.
5. Run `katz results audit RESULTS --jobs JOBS` before interpreting a run.
   A valid `found=false` is evidence that a scenario completed; null, malformed,
   missing, duplicate, or exceptional responses are not negative findings.
6. Preview unknown artifacts with `katz ingest PATH`; use `--apply` only after
   checking the detected contract.
7. Treat model findings and parsed human comments as drafts. Use
   `katz issue next` to investigate exact manuscript context before confirming
   or rejecting anything.
8. Check `katz issue clusters` before investigating repetitive candidates.
9. Do not guess manuscript anchors. Preserve repository-only review comments
   for repository investigation.
10. Ask before selecting a paid model, publishing a report, or creating external
   GitHub issues unless the user already authorized that action.
11. Keep review state under `katz/` and use stable run paths. Preserve the
    canonical manuscript, resolved configuration, prompts, manifests, Jobs,
    ModelLists, every Results and retry object, registrations, diagnostics,
    issue history, and reports. Never silently repair, replace, renumber, or
    delete registered evidence.
12. Never publish `.env`, `.edsl/profiles/`, confidential reviews, licensed
    microdata, unpublished original work, or provider responses that cannot be
    redistributed.
13. Run `katz validate` before generating the final report. Never describe a
    zero-issue result as complete unless its audit shows 100% valid coverage.

All Katz commands return one JSON envelope. Use the returned command arrays,
stable error codes, mutation flags, and approval flags rather than scraping
human prose.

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
