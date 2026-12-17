#!/usr/bin/env bash
# Install Katz for a coding agent without changing the user's research files.
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: bash harnesses/install.sh HOST [--setup user|project|router] [--launch]
Hosts: codex, claude-code, copilot, cursor, opencode, pi, antigravity, fx, muse, vibe, amp, kiro, cline
user     Install Katz and ep in a shared environment and add the user skill (default).
project  Install Katz and ep in .katz-venv and add the project skill.
router   Install just the user skill using the katz already on PATH.
--launch Open the installed agent in this directory when a terminal is attached.
Override the GitHub main source with KATZ_REQUIREMENT, e.g. a checkout path.
USAGE
}

host=${1:-}
case "$host" in
  -h|--help|help) usage; exit 0 ;;
  "") usage >&2; exit 2 ;;
esac
shift
scope=user
launch=false
while (( $# )); do
  case "$1" in
    --setup)
      case "${2:-}" in
        user|project|router) scope=$2; shift ;;
        *) usage >&2; exit 2 ;;
      esac ;;
    --launch) launch=true ;;
    *) usage >&2; exit 2 ;;
  esac
  shift
done

project=""
agent=$host
case "$host" in
  codex|copilot|amp|muse|vibe) skills=.agents/skills ;;
  claude|claude-code) agent=claude; skills=.claude/skills ;;
  cursor) agent=cursor-agent; skills=.cursor/skills ;;
  kiro) agent=kiro-cli; skills=.kiro/skills ;;
  cline) skills=.cline/skills ;;
  opencode) skills=.config/opencode/skills; project=.opencode/skills ;;
  pi) skills=.pi/agent/skills; project=.pi/skills ;;
  antigravity) agent=agy; skills=.gemini/config/skills; project=.agents/skills ;;
  fx) skills=.fx/skills ;;
  *) printf 'Unknown host: %s\n' "$host" >&2; usage >&2; exit 2 ;;
esac
target="$HOME/$skills"
if [[ "$scope" == project ]]; then
  target="$PWD/${project:-$skills}"
  env_dir="$PWD/.katz-venv"
else
  env_dir="${XDG_DATA_HOME:-$HOME/.local/share}/katz/harness-venv"
fi

if [[ "$scope" == router ]]; then
  cli=$(command -v katz) || { echo 'Katz is missing. Use --setup user.' >&2; exit 1; }
  "$cli" skills install --target "$target"
else
  unset PYTHONHOME PYTHONPATH
  requirement=${KATZ_REQUIREMENT:-'katz @ git+https://github.com/expectedparrot/katz.git@main'}
  if [[ ! -x "$env_dir/bin/python" ]]; then
    if command -v uv >/dev/null 2>&1; then
      uv venv --python 3.12 "$env_dir"
    else
      python3 -m venv "$env_dir"
    fi
  fi
  export VIRTUAL_ENV="$env_dir"
  export PATH="$env_dir/bin:$PATH"
  if command -v uv >/dev/null 2>&1; then
    uv pip install --python "$env_dir/bin/python" --upgrade "$requirement"
  else
    "$env_dir/bin/python" -m pip install --upgrade "$requirement"
  fi
  cli="$env_dir/bin/katz"
  "$env_dir/bin/ep" --help >/dev/null
  "$cli" skills install --target "$target" --bind
  if [[ "$scope" == user ]]; then
    mkdir -p "$HOME/.local/bin"
    for name in katz ep; do
      bin="$HOME/.local/bin/$name"
      if [[ ! -e "$bin" && ! -L "$bin" ]]; then
        ln -s "$env_dir/bin/$name" "$bin"
      elif [[ ! "$bin" -ef "$env_dir/bin/$name" ]]; then
        printf 'Keeping existing %s. Katz uses %s instead.\n' "$bin" "$env_dir/bin/$name"
      fi
    done
  fi
  printf 'For this shell: export PATH=%q:"$PATH"\n' "$env_dir/bin"
fi
"$cli" skills show katz-harness --reference SKILL.md >/dev/null
printf 'Katz ready. In an open agent, ask it to run: %q skills show katz-harness\n' "$cli"
if [[ "$launch" == true ]]; then
  if ! command -v "$agent" >/dev/null 2>&1; then
    printf 'Katz is installed. Install %s to launch this agent.\n' "$agent" >&2
    exit 1
  fi
  if (: </dev/tty) 2>/dev/null; then
    case "$agent" in
      claude|codex)
        exec "$agent" 'Run `katz skills show katz-harness` and follow it. Help me start or resume a paper discussion. Ask before starting a model review.' </dev/tty ;;
      *) exec "$agent" </dev/tty ;;
    esac
  fi
  printf 'No terminal attached. Start %s from the shell above.\n' "$agent"
fi
