# Katz setup for coding agents

Install one small skill, `katz-harness`, for your agent. It uses the active
Katz CLI to find version-matched instructions for each task. Specialist
skills and their scripts stay with the Python package.

## If the agent is already open

1. Run `katz skills show katz-harness`. If successful, read
   `data.files[0].content` and proceed with the user's request.
2. If missing, try `"${XDG_DATA_HOME:-$HOME/.local/share}/katz/harness-venv/bin/katz" skills show katz-harness`.
   If that works, use its bin directory first on PATH for each shell call.
3. If setup is needed, choose the host below. Replace `codex` in this example
   with its selector. Omit `--launch` inside an existing session.

```bash
curl -fsSL https://raw.githubusercontent.com/expectedparrot/katz/main/harnesses/install.sh | bash -s -- codex --setup user
export PATH="${XDG_DATA_HOME:-$HOME/.local/share}/katz/harness-venv/bin:$PATH"
katz version
katz skills show katz-harness
```

Read the returned instructions immediately. If the user supplied a paper or
question, continue with it. Otherwise ask which paper to read or offer
existing workspaces. Newly installed skills may require a fresh session for
automatic discovery. The CLI works in the current conversation.

## Terminal setup

1. Choose your agent in the table. If its executable is missing, follow
   the agent link to install it and sign in as needed.
2. Use Bash on macOS, Linux or WSL with curl, Git and either uv or Python
   3.11–3.13 with venv and pip. You can inspect [install.sh](install.sh)
   before running it.
3. Copy the [Katz command for your agent](../README.md#install-katz-for-your-coding-agent).
   Choose `--setup user` for setup only or `--launch` to also open your agent
   in the current directory. Both install Katz, its pinned EDSL dependency
   and the entry skill. You can add another agent by repeating this step.

| Install agent | Selector | Executable | User skills |
| --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/quickstart) | `claude-code` | `claude` | `~/.claude/skills` |
| [Codex](https://developers.openai.com/codex/cli/) | `codex` | `codex` | `~/.agents/skills` |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/set-up/install-copilot-cli) | `copilot` | `copilot` | `~/.agents/skills` |
| [Cursor](https://cursor.com/cli) | `cursor` | `cursor-agent` | `~/.cursor/skills` |
| [OpenCode](https://opencode.ai/docs/) | `opencode` | `opencode` | `~/.config/opencode/skills` |
| [Pi](https://pi.dev/) | `pi` | `pi` | `~/.pi/agent/skills` |
| [Google Antigravity CLI](https://antigravity.google/docs/cli/getting-started) | `antigravity` | `agy` | `~/.gemini/config/skills` |
| [Vercel fx](https://fx.sh/) | `fx` | `fx` | `~/.fx/skills` |
| [Meta Muse Code](https://dev.meta.ai/products/muse-code) | `muse` | `muse` | `~/.agents/skills` |
| [Mistral Vibe](https://github.com/mistralai/mistral-vibe) | `vibe` | `vibe` | `~/.agents/skills` |
| [Amp](https://ampcode.com/docs/cli) | `amp` | `amp` | `~/.agents/skills` |
| [Kiro CLI](https://kiro.dev/cli/) | `kiro` | `kiro-cli` | `~/.kiro/skills` |
| [Cline](https://github.com/cline/cline) | `cline` | `cline` | `~/.cline/skills` |

If your [Cursor CLI](https://cursor.com/cli) uses `agent` and has no
`cursor-agent` command, choose `--setup user` and run `agent` yourself.
If `--launch` already printed `Katz ready`, you can skip reinstalling Katz.

With `--launch` and a terminal attached, Claude Code and Codex receive
a starter prompt. For other agents, ask “Use Katz to help me understand
this paper.” If the host lacks automatic skill discovery, paste the
prompt from the README. In a noninteractive shell the installer prints
the next command. It never starts a review, signs in or selects a model.

## Verify the installation

After a user install, look for `Katz ready`. The installer checks that the
skill loads. To check the same installation from a new terminal, run

```bash
export PATH="${XDG_DATA_HOME:-$HOME/.local/share}/katz/harness-venv/bin:$PATH"
katz version
katz skills show katz-harness
ep --help
```

The export applies to this shell. It also helps if `katz` was missing or
pointed to an older installation. In your agent, ask it to run
`katz skills show katz-harness` and follow the instructions. If the skill
doesn't appear automatically, start a fresh session.

For PDF extraction install `paper2md` with `uv tool install paper2md`.
LaTeX preparation uses Pandoc.

## Scopes

- `--setup user` is the default. It maintains an isolated environment
  at `$XDG_DATA_HOME/katz/harness-venv`, normally
  `~/.local/share/katz/harness-venv`. It adds launchers for `katz` and
  `ep` in `~/.local/bin` when those names are free.
- `--setup project` installs in `.katz-venv/` and writes the skill under the
  current project. Projects use the same relative paths as the table except
  OpenCode uses `.opencode/skills`, Pi uses `.pi/skills`, and Antigravity uses
  `.agents/skills`. Keep the environment and machine-specific skill out of
  shared commits.
- `--setup router` uses a working `katz` on PATH and installs only a portable
  user skill. This is useful for developers who manage their own environment.

Run the same installer again to update. User and project installs include
the managed bin path in the skill. They leave existing shell commands in place.
If a skill was edited or belongs to another installation, move it aside before
retrying. Katz does not edit existing AGENTS.md or CLAUDE.md files.

## Try this checkout before release

The remote commands follow GitHub main. To try unpublished changes from the
Katz repository root, run one of the following. Omit `--launch` for setup only.

```bash
KATZ_REQUIREMENT="$PWD" bash harnesses/install.sh claude-code --setup user --launch
KATZ_REQUIREMENT="$PWD" bash harnesses/install.sh codex --setup user --launch
```

To use a different project as the working directory, save the absolute Katz
checkout path first, change directories, then supply that path as
`KATZ_REQUIREMENT` and invoke its `harnesses/install.sh`.

## Other agents and manual setup

Any agent with a shell can use these commands from an existing installation.

```bash
katz skills show katz-harness
katz skills list
katz skills search "explain a paper" --snippets
katz skills show research-session --reference SKILL.md
katz guide
katz next
```

`katz skills install --target DIRECTORY` copies the entry skill into a
host's skills directory. Use `--link` to link the installed bundle, or
`--bind` to include the current Python environment’s bin path in the copy.
For agents reading project instruction files, `katz agent instructions --write`
creates missing AGENTS.md and CLAUDE.md files.

## Researcher input

Use the host’s question controls or ordinary conversation. For more involved
preferences, run `katz session survey` and collect the actual answers as
described in [research-session](../src/katz/skills/research-session/SKILL.md).
Katz setup does not add MCP servers or survey adapters. If an EDSL adapter
is already available, follow its [host-specific setup and protocol](https://github.com/expectedparrot/edsl/blob/main/harnesses/README.md).
Cloud authentication belongs to EDSL. Inspect Jobs and cost, run `ep check`
and obtain approval before paid work.
