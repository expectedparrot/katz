# Review Workflow

## Research conversations

Run `katz guide` and `katz next` in the paper workspace. Use `katz workspace list`
from the collection to find a paper. A bare workspace name creates a separate
Git repository in `papers/NAME/`. Explicit paths with a parent are used as given.
New ledgers live in `katz/`. Existing `.katz/` ledgers stay in place. Use
`katz paper status` for the actual version directory.

For an `ask` or `discuss` action, run its read-only context command, then
speak with the researcher. Avoid repeating questions they already answered.
Do not run a loop of context commands. For a `do` action, check the mutation,
network and approval flags. A plan or preference never authorizes payment.

- Start with `katz session brief`. Read the canonical manuscript beyond the
  opening excerpt. Explain the main claim, how the evidence supports it and
  a specific uncertainty. Offer two questions grounded in the paper. Ask what
  would be useful. Explaining an estimator or following one idea can be enough.
- Record the answer with `katz session set`. Use `--mode discuss` for conversation,
  `review` for a review with checkpoints, `auto` for delegated review, `pause`
  to stop, or `report` for an explicitly requested referee report. Keep private
  preferences out of external prompts. Only update `katz session profile` when
  the researcher wants defaults shared with other papers.
- Use `katz session explore QUESTION` to start an inquiry. Add `--parent ID`
  for a follow-up or `--issue ID` to link a finding. Save evidence and conclusions
  with `katz session update ID --note TEXT --state done`. Use `parked` or `active`
  to set a question aside or revisit it. A note never changes an issue verdict.
- Offer `katz session survey --topic QUESTION` when priorities are complex.
  Repeat `--topic` for manuscript-specific choices. Ask the researcher the
  returned questions and record their answers using `katz session answer ID
  --input answers.json`. Never simulate their answers.
- For a review, translate priorities into checks. Show the reasoning, which
  sections each check covers, and the tradeoff between model count and cost.
  Record the selected names using repeated `--spotter` and `--model` options.
  Free-text focus guides the conversation. Explicit selections drive packaging.
  Inspect Jobs and estimated cost, run `ep check`, and obtain approval before
  any paid execution. Audit every result against the originating Jobs.
- After ingestion, summarize related drafts and surprises. Let the researcher
  choose which to investigate with `katz session set --investigate ID` (repeat
  or use `all`). Leave other drafts intact. Offer further exploration, an
  agreed deliverable, or a pause. Only finalize a report when requested.

The steps below describe an optional full review.

---

## Phase 0: Initialization

**Goal:** Set up `katz/` in the git repo where the paper lives.

```bash
katz init
```

**Artifacts created:** `katz/versions/`

**What can go wrong:**
- Not in a git repo → `katz requires an existing git repository`
- Already initialized → safe to re-run (idempotent)

---

## Phase 1: Registration

**Goal:** Register the canonical markdown manuscript and build the sentence index.

If the source is PDF or LaTeX, first run `katz paper prepare SOURCE --output
paper/manuscript.md`, inspect the converted tables, figures, title, abstract,
and citations, then commit that Markdown before registration.

```bash
katz paper register \
  --canonical paper/manuscript.md \
  --source-format markdown \
  --source-uri https://arxiv.org/abs/2401.00000
```

The manuscript should be in **ventilated prose** (one sentence per line). This is
how issue locations stay precise: each byte range maps to a readable sentence.

**Artifacts created:**
- `katz/versions/{commit}/version.json`
- `katz/versions/{commit}/paper/manuscript.md`
- `katz/versions/{commit}/paper_map.jsonl` (header + sentence records)
- `katz/ACTIVE_VERSION` (set to current git HEAD)

**Check:** `katz paper status` → `"valid": true`, `"sections": 0`

---

## Phase 2: Chunking

**Goal:** Add section boundaries to the paper map so spotters can run per-section.

**Quick path (auto-detect headings):**
```bash
katz paper auto-chunk
katz paper sections           # verify
katz paper section introduction    # spot-check one
```

**Manual path (for papers with non-standard structure):**
```bash
katz paper find "1. Introduction"   # locate the byte offset
katz paper add-sections --sections '[
  {"id": "introduction", "title": "Introduction", "byte_start": 0, "byte_end": 4200},
  {"id": "data", "title": "Data", "byte_start": 4200, "byte_end": 9100}
]'
```

**Artifacts created:** Section records appended to `paper_map.jsonl`

**Check:** `katz paper status` → `"sections"` > 0

---

## Phase 3: Spotter Configuration

**Goal:** Enable the review criteria relevant to this specific paper.

```bash
katz spotter init-catalog           # populate from built-in catalog
katz spotter catalog                # see what's available
katz spotter catalog-show overclaiming   # read a spotter before enabling
katz spotter enable overclaiming
katz spotter enable logical_gaps
katz spotter enable causal_language
# ...add paper-specific custom spotters if needed
katz spotter add --name "sutva_violations" \
  --scope section \
  --description "Look for SUTVA violations in the experimental design..."
```

**Built-in spotters (from `katz spotter init-catalog`):**
- `overclaiming` — conclusions stronger than evidence
- `logical_gaps` — argument skips a step
- `internal_contradictions` — inconsistencies between sections
- `unclear_writing` — ambiguous or hard-to-parse prose
- `methodology_concerns` — research design problems
- `causal_language` — causal claims without causal evidence
- `identification_threats` — selection, SUTVA, compliance issues
- `statistical_errors` — misuse of p-values, multiple testing, power
- `results_interpretation` — misreading of results
- `literature_positioning` — missing relevant prior work
- `narrative_consistency` — story across sections doesn't cohere (holistic)
- `introduction_flow` — introduction structure problems (holistic)

**Artifacts created:** `katz/versions/{commit}/spotters/*.md`

**Check:** `katz spotter list` → list of enabled spotters with scopes

---

## Phase 4: Issue Finding (EDSL Jobs)

**Goal:** Sweep the manuscript for issues using parallel LLM calls.

Katz builds a portable EDSL object; EDSL owns execution. Prove structured
output compatibility with a small pilot before the full sweep:

```bash
katz spotter jobs --pilot 5 --output pilot.jobs.ep
ep run pilot.jobs.ep --model <model-name> --output pilot-results.ep
katz results audit pilot-results.ep --jobs pilot.jobs.ep
katz spotter jobs --output jobs.ep
ep inspect jobs.ep
ep jobs cost jobs.ep
ep run jobs.ep --model <model-name> --output results.ep
katz results audit results.ep --jobs jobs.ep
katz spotter ingest results.ep --jobs jobs.ep
```

Section spotters produce one scenario per section and holistic spotters produce one
full-manuscript scenario. Katz embeds version and anchor provenance in every scenario.
Ingestion verifies that provenance and exact quotations before filing draft issues.

**After the sweep:**
```bash
katz issue list --state draft      # see what was filed
```

**Expected volume:** 150–300 draft issues for a typical paper with 8 spotters.

**Artifacts created:** `katz/versions/{commit}/issues/*/`

---

## Phase 5: Issue Investigation

**Goal:** Separate signal from noise. Confirm genuine issues, reject false positives.

The false-positive rate is high (~90%). Systematic investigation is the bottleneck.

**Workflow for each issue:**

```bash
katz issue show <id-prefix>
```

Read:
- `title` and `body` — what the spotter flagged
- `location.resolved_text` — the exact manuscript text
- `location.section` — which section it's in

Then decide:
- **Confirmed:** genuine issue worth flagging to authors
- **Rejected:** false positive (PDF artifact, addressed elsewhere, not real)
- **Uncertain:** needs more context; leave as open for now

```bash
katz issue investigate --id <id> \
  --verdict confirmed \
  --notes "Table 3 says N=1200 but section 2 says N=1180 — inconsistency."
katz issue update --id <id> --state confirmed
```

**Merging near-duplicates before investigating:**
```bash
katz issue merge --ids <id1>,<id2>,<id3> \
  --title "Overclaiming in abstract: causal language for correlational results"
```

**Artifacts created:** `status/*.json` and `investigations/*.json` in each issue dir

---

## Phase 6: Evaluation (Optional)

**Goal:** Structured quality assessment using rubric-style criteria.

```bash
katz eval init-catalog
katz eval enable design_matches_claims
katz eval enable findings_clearly_presented
katz eval enable limitations_acknowledged

katz eval respond --name design_matches_claims \
  --text "The IV strategy is credible. Exclusion restriction is well-argued." \
  --grade A-
  
katz eval results                   # see all responses
```

Eval responses appear in the HTML report alongside issue cards.

---

## Phase 7: Reporting

**Goal:** Synthesize findings into a structured output.

Write the narrative report to `writeup/report.md`, then preview its final
artifact package:

```bash
katz report finalize \
  --report writeup/report.md \
  --html writeup/report.html \
  --explorer writeup/artifacts/paper_explorer.html
```

Fix any source diagnostics, then run the exact hash-locked `--apply` command
returned in `next_actions`. Katz compiles both standalone HTML files without an
external renderer and marks incomplete evidence prominently.

**Confirm issue list for summary:**
```bash
katz issue list --state confirmed
```

**Filter by section or spotter:**
```bash
katz issue list --state confirmed --section results
katz issue list --state confirmed --spotter overclaiming
```
