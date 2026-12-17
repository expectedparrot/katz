# Katz

Read a research paper with your coding agent. Ask it to explain an equation,
trace a claim to the analysis code, or plan a referee review. Katz remembers
your questions, decisions and evidence so you can pick up in another session.

## Install Katz for your coding agent

Choose your agent below. Each section links to the agent’s own installer
and gives you three ways to start. **Pick one**.

- **Install only** to add Katz to future sessions.
- **Install and launch** from the folder where you keep papers.
- **Already chatting?** Paste the prompt to stay in that conversation.

The [Katz installer](harnesses/install.sh) sets up the Katz and EDSL CLIs
and the `katz-harness` skill. Install the agent itself separately. Use Bash
on macOS, Linux or WSL with curl, Git and either uv or Python 3.11–3.13
with venv and pip. No Katz checkout is needed.

<details open>
<summary><strong>Claude Code</strong></summary>

[Install Claude Code](https://code.claude.com/docs/en/quickstart) if the `claude` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- claude-code --setup user
```

**Install Katz and launch Claude Code**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- claude-code --launch
```

**Already chatting?** Paste into Claude Code

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Claude Code with `claude-code --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Codex</strong></summary>

[Install Codex](https://developers.openai.com/codex/cli/) if the `codex` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- codex --setup user
```

**Install Katz and launch Codex**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- codex --launch
```

**Already chatting?** Paste into Codex

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Codex with `codex --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>GitHub Copilot CLI</strong></summary>

[Install GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/set-up/install-copilot-cli) if the `copilot` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- copilot --setup user
```

**Install Katz and launch GitHub Copilot CLI**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- copilot --launch
```

**Already chatting?** Paste into GitHub Copilot CLI

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for GitHub Copilot CLI with `copilot --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Cursor</strong></summary>

[Install Cursor](https://cursor.com/cli) if needed. Katz looks for
`cursor-agent` when launching. If your installation provides only `agent`,
use **Install Katz only** and then run `agent` in your papers folder.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- cursor --setup user
```

**Install Katz and launch Cursor**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- cursor --launch
```

**Already chatting?** Paste into Cursor

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Cursor with `cursor --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>OpenCode</strong></summary>

[Install OpenCode](https://opencode.ai/docs/) if the `opencode` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- opencode --setup user
```

**Install Katz and launch OpenCode**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- opencode --launch
```

**Already chatting?** Paste into OpenCode

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for OpenCode with `opencode --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Pi</strong></summary>

[Install Pi](https://pi.dev/) if the `pi` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- pi --setup user
```

**Install Katz and launch Pi**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- pi --launch
```

**Already chatting?** Paste into Pi

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Pi with `pi --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Google Antigravity CLI</strong></summary>

[Install Google Antigravity CLI](https://antigravity.google/docs/cli/getting-started) if the `agy` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- antigravity --setup user
```

**Install Katz and launch Google Antigravity CLI**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- antigravity --launch
```

**Already chatting?** Paste into Google Antigravity CLI

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Google Antigravity CLI with `antigravity --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Vercel fx</strong></summary>

[Install Vercel fx](https://fx.sh/) if the `fx` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- fx --setup user
```

**Install Katz and launch Vercel fx**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- fx --launch
```

**Already chatting?** Paste into Vercel fx

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Vercel fx with `fx --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Meta Muse Code</strong></summary>

[Install Meta Muse Code](https://dev.meta.ai/products/muse-code) if the `muse` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- muse --setup user
```

**Install Katz and launch Meta Muse Code**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- muse --launch
```

**Already chatting?** Paste into Meta Muse Code

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Meta Muse Code with `muse --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Mistral Vibe</strong></summary>

[Install Mistral Vibe](https://github.com/mistralai/mistral-vibe) if the `vibe` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- vibe --setup user
```

**Install Katz and launch Mistral Vibe**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- vibe --launch
```

**Already chatting?** Paste into Mistral Vibe

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Mistral Vibe with `vibe --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Amp</strong></summary>

[Install Amp](https://ampcode.com/docs/cli) if the `amp` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- amp --setup user
```

**Install Katz and launch Amp**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- amp --launch
```

**Already chatting?** Paste into Amp

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Amp with `amp --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Kiro CLI</strong></summary>

[Install Kiro CLI](https://kiro.dev/cli/) if the `kiro-cli` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- kiro --setup user
```

**Install Katz and launch Kiro CLI**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- kiro --launch
```

**Already chatting?** Paste into Kiro CLI

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Kiro CLI with `kiro --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

<details>
<summary><strong>Cline</strong></summary>

[Install Cline](https://github.com/cline/cline) if the `cline` command is missing.

**Install Katz only**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- cline --setup user
```

**Install Katz and launch Cline**

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- cline --launch
```

**Already chatting?** Paste into Cline

```text
Run `katz skills show katz-harness` and follow its guidance.
If Katz or the skill is missing, use
https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/README.md
to set up Katz for Cline with `cline --setup user`.
Stay in this conversation. Help me start or resume a paper discussion.
```

</details>

## Start in your coding agent

After terminal setup, look for `Katz ready`. Start a fresh agent session
if necessary and ask it to run `katz skills show katz-harness` and follow
the instructions. If it cannot find Katz, use the
[verification steps](harnesses/README.md#verify-the-installation).

[Setup options and local checkout instructions](harnesses/README.md) ·
[Agent guide](src/katz/skills/katz-harness/SKILL.md)

Try a request like this one.

> Read draft.pdf. Explain how the authors identify the effect, then walk
> me through Table 3. I’m worried about attrition. Let's discuss that
> before deciding whether to run any additional checks.

Katz can work locally without an Expected Parrot login. Model reviews use
a separate EDSL execution step with explicit approval. Setup leaves the
paper and any existing agent instructions alone.

## Start a conversation about a paper

Give your coding agent a paper and a question. For example, “Explain how
the authors identify the effect. I’m worried about attrition. Let’s talk
through that before deciding whether to run a review.”

```bash
uv tool install paper2md      # Once, for PDFs
katz workspace new rollout --from paper.pdf
cd papers/rollout
katz next
```

Each paper gets a standalone Git repository. Its original source, prepared
Markdown and visible review ledger live in `source/`, `paper/` and `katz/`.
Inspect extracted tables, equations and figures against the PDF. Markdown
and LaTeX inputs work too. From the collection, run `katz workspace list`.
In an existing paper repository, use `katz init` and `katz paper register`.
Katz continues using old `.katz/` ledgers in place.

The coding agent reads the paper and offers directions. Katz remembers
decisions and open questions across sessions. An explanation or a research
question can be the entire task.

```bash
katz session set --mode discuss --goal "Understand identification" \
  --focus "Attrition" --avoid "Copyediting"
katz session explore "Who leaves the sample after treatment?"
katz session brief
```

Switch to `--mode review` to choose checks, sections and models together.
Use `--mode auto` to delegate the review, `--mode pause` to stop or
`--mode report` to request a referee report. For complex preferences,
`katz session survey` creates a local EDSL survey from section titles and
optional topics. The [conversation guide](src/katz/docs_content/workflow.md)
describes the handoffs and [CLI reference](src/katz/docs_content/cli-reference.md)
shows how to record answers.

Paper decisions and explorations stay with each manuscript version. Only
preferences explicitly saved with `katz session profile` are shared across
sibling papers, under `papers/researcher/preferences/`. For repositories
outside a `papers/` collection, that profile stays in the paper’s ledger.
Keep these records private.

For the previous automatic setup, add `--package` to `workspace new --from`
or supply `--model NAME` to package both Jobs and a ModelList. A bare name
now goes under `papers/`. To specify another location, use an absolute path
or a path with a parent directory. Model execution stays external.

## What Katz tracks

Katz is a command-line tool that stores manuscript-review state in a
repository-local ledger. It registers a canonical manuscript at a Git commit,
maps its sections and source ranges, records model and human findings as issues
anchored to those ranges, tracks investigation and resolution history, and
generates reports from the stored issue state.

Katz can:

- register Markdown manuscripts and prepared PDF or LaTeX sources against Git
  versions;
- run issue spotters across sections in a map-reduce review or apply holistic
  checks to the complete manuscript;
- ingest existing referee reports and review results from other sources;
- cluster overlapping findings and guide investigation against manuscript and
  repository context;
- record decisions, suggested fixes, evaluations, and revision history; and
- generate navigable review reports from the issue ledger.

Run `katz guide` for the workflow and `katz next` in the project directory for the next step. The [workflow guide](src/katz/docs_content/workflow.md) is also available before installation.

Katz also provides a lightweight pre-delivery review for an already-authored
research report. It does not initialize the manuscript ledger or chunk the
report. Instead it detects the analysis type, selects relevant report
spotters, attaches `report.md` and its local images to one model-free Jobs
package, and normalizes reviews from an externally selected ModelList:

```bash
katz report review-plan --report writeup/report.md
ep models create --model <frontier-a> --model <frontier-b> --model <frontier-c> --output report-review.models.ep
katz report review-jobs --report writeup/report.md --models report-review.models.ep --output report-review.jobs.ep
ep inspect report-review.jobs.ep
ep jobs cost report-review.jobs.ep
# approve the exact cost
ep run report-review.jobs.ep --output report-review.results.ep
katz report review-ingest --results report-review.results.ep --jobs report-review.jobs.ep --report writeup/report.md --output analysis/report-review.json
```

Use `--analysis-type` to override detection and repeat `--image` for local
images not referenced by Markdown. This one-shot quality gate is distinct from
Katz's evidence-linked academic referee workflow.

![An economist parrot reviewing a manuscript beside mathematical notation and books](docs/katz-economist-parrot.png)

<!-- id: katz/katz -->

The [complete worked tutorial](https://expectedparrot.github.io/katz/) follows
a public JOSS paper from registration through model review, human triage,
investigation, and reporting.

## Install and verify

If you used the [agent installer](#install-katz-for-your-coding-agent),
you already have both CLIs. For a standalone CLI installation with Python
3.11 or newer, run the following commands.

```bash
python -m pip install --user --upgrade uv
uv tool install --python 3.11 --upgrade --force \
  --with-executables-from edsl \
  "katz @ git+https://github.com/expectedparrot/katz.git@main"
katz version
katz capabilities
ep --help
```

For development:

```bash
python -m pip install -e '.[test]'
pytest -q
```

For cloud work only, EDSL owns Expected Parrot authentication. Keep `.env` and `.edsl/profiles/`
private:

```bash
ep auth login
ep profiles current
ep check
```

## Five-minute start

From the Git repository containing the manuscript:

```bash
katz guide
katz next
```

Katz will identify the manuscript, preserve the exact version being reviewed,
divide it into reviewable sections, and help choose the checks to apply. Each
recommended action says whether it changes files, uses the network, or requires
approval.

Katz returns JSON by default for coding agents. To inspect the same state as a
formatted terminal summary, place `--human` before the command:

```bash
katz --human next
```

When the review reaches a step that may contact a model provider, the coding
agent will show the proposed scope and cost and ask for approval. After the
review runs, Katz checks whether every requested check completed, records
supported findings as drafts, and guides their investigation and reporting.
The reader does not need to manage the intermediate execution files.

The CLI guide and `next` response are authoritative for workflow state. Use
`katz COMMAND --help` for exact arguments and defaults.

## Central caveat

A locatable quotation identifies where a finding came from; it does not prove
that the finding is correct. Model findings and parsed human comments remain
candidates until they are investigated in manuscript and repository context.
Missing or failed review checks are not negative findings, so an incomplete
review cannot support a claim that no issues were found.

## Learn more

- [Worked methodological tutorial](https://expectedparrot.github.io/katz/)
- [Repository operating contract](AGENTS.md)
- Run `katz guide` for the lifecycle.
- Run `katz docs list` for packaged documentation topics.
- Run `katz --help` or `katz COMMAND --help` for CLI details.
- [MIT License](LICENSE)

## Evidence and compatibility

Katz pins its tested EDSL revision. Execution plans preserve expected model
configurations before inference; missing model coverage cannot produce a complete
audit. Read `katz docs show reliability` for audit v2 migration, exact retries and
merges, paired-section checks, and verifier proposals. Model execution remains an
explicit external `ep run`.
