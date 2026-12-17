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

Use the [one-line command for your host](../README.md#start-in-your-coding-agent)
or inspect [install.sh](install.sh) before running it. Use Bash on macOS,
Linux or WSL with Git and either uv or Python 3.11–3.13 with venv and pip.
The installer sets up Katz and its pinned EDSL dependency. Install the
coding agent separately. PDF extraction needs `paper2md`, for example
`uv tool install paper2md`. LaTeX preparation uses Pandoc.

| Agent | Selector | Executable | User skills |
| --- | --- | --- | --- |
| Claude Code | `claude-code` | `claude` | `~/.claude/skills` |
| Codex | `codex` | `codex` | `~/.agents/skills` |
| GitHub Copilot CLI | `copilot` | `copilot` | `~/.agents/skills` |
| Cursor | `cursor` | `cursor-agent` | `~/.cursor/skills` |
| OpenCode | `opencode` | `opencode` | `~/.config/opencode/skills` |
| Pi | `pi` | `pi` | `~/.pi/agent/skills` |
| Google Antigravity CLI | `antigravity` | `agy` | `~/.gemini/config/skills` |
| Vercel fx | `fx` | `fx` | `~/.fx/skills` |
| Meta Muse Code | `muse` | `muse` | `~/.agents/skills` |
| Mistral Vibe | `vibe` | `vibe` | `~/.agents/skills` |
| Amp | `amp` | `amp` | `~/.agents/skills` |
| Kiro CLI | `kiro` | `kiro-cli` | `~/.kiro/skills` |
| Cline | `cline` | `cline` | `~/.cline/skills` |

With `--launch` and a terminal attached, Claude Code and Codex receive
a starter prompt. For other agents, ask “Use Katz to help me understand
this paper.” If the host lacks automatic skill discovery, paste the
prompt from the README. In a noninteractive shell the installer prints
the next command. It never starts a review, signs in or selects a model.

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
