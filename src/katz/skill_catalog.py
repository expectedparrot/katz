"""Discover skills from this build and install the small harness entry point."""
from __future__ import annotations

import hashlib
import re
import shlex
import sys
from pathlib import Path

import yaml

from .assets import SKILLS_DIR
from .errors import KatzError
from .storage import atomic_write

ROUTER = "katz-harness"


def skill_names() -> list[str]:
    return sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md") if p.is_file())


def skill_files(name: str) -> dict[str, Path]:
    if name not in skill_names():
        raise KatzError("Unknown Katz skill", "not_found", {"name": name, "available": skill_names()})
    root = SKILLS_DIR / name
    files = {"SKILL.md": root / "SKILL.md"}
    for folder in ("scripts", "references"):
        for path in sorted((root / folder).rglob("*")):
            if (path.is_file() and path.suffix in {".py", ".md", ".json"}
                    and path.resolve().is_relative_to(root.resolve())):
                files[path.relative_to(root).as_posix()] = path
    return files


def describe(name: str) -> dict:
    files = skill_files(name)
    text = files["SKILL.md"].read_text(encoding="utf-8")
    header = yaml.safe_load(text.split("---", 2)[1]) if text.startswith("---\n") else {}
    return {"name": name, "description": header.get("description", ""),
            "scripts": [p.name for p in files.values() if p.parent.name == "scripts"],
            "show_command": f"katz skills show {name} --reference SKILL.md"}


def show(name: str, reference: str | None) -> dict:
    files = skill_files(name)
    if reference is not None and reference not in files:
        raise KatzError("Unknown skill reference", "not_found", {"available": list(files)})
    return {**describe(name), "references": list(files), "files": [
        {"path": key, "content": path.read_text(encoding="utf-8")}
        for key, path in files.items() if key == (reference or "SKILL.md")
    ]}


def search(query: str, snippets: bool) -> list[dict]:
    terms = set(re.findall(r"\w+", query.casefold()))
    if not terms:
        raise KatzError("Specify a task or skill name", "validation_error")
    terms = terms - {"a", "an", "the", "my", "to", "and", "for"} or terms

    def score(text: str) -> int:
        return sum(term in text.casefold() for term in terms)

    matches = []
    for name in skill_names():
        entry = describe(name)
        lines = (SKILLS_DIR / name / "SKILL.md").read_text(encoding="utf-8").splitlines()
        index, line = max(enumerate(lines, 1), key=lambda item: score(item[1]))
        rank = 3 * score(name) + 4 * score(entry["description"]) + score(line)
        if query.strip().casefold() in entry["description"].casefold():
            rank += 4
        if name == query.strip().casefold():
            rank += 10
        if not rank:
            continue
        if snippets:
            entry["snippet"] = {"path": "SKILL.md", "line": index, "text": line[:300]}
        matches.append((rank, entry))
    return [entry for _, entry in sorted(matches, key=lambda item: (-item[0], item[1]["name"]))]


def install_router(target: Path, *, link: bool, bind: bool) -> dict:
    """Never replace a foreign link, user edits or an unmanaged directory."""
    if link and bind:
        raise KatzError("Choose either --link or --bind", "validation_error")
    source = SKILLS_DIR / ROUTER
    dest = target.expanduser().absolute() / ROUTER
    conflict = KatzError("Existing skill differs. Move it aside or choose another target.",
                         "skill_conflict", {"path": str(dest)})
    result = {"name": ROUTER, "path": str(dest), "status": "unchanged"}
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.is_symlink():
        if link and dest.resolve() == source.resolve():
            return result
        raise conflict
    if link:
        if dest.exists():
            raise conflict
        dest.symlink_to(source.resolve(), target_is_directory=True)
        return {**result, "status": "linked"}

    text = (source / "SKILL.md").read_text(encoding="utf-8")
    if bind:
        binary_dir = shlex.quote(str(Path(sys.executable).parent))
        text = text.replace("# Katz for coding agents", (
            "# Katz for coding agents\n\n"
            "For each shell invocation use this installation of Katz and ep. "
            "Prepend the following to the command in the same shell.\n\n"
            f'```bash\nexport PATH={binary_dir}:"$PATH"\n```'
        ), 1)
    body = text.encode("utf-8")
    marker = b"\n<!-- katz-harness sha256="
    content = body + marker + hashlib.sha256(body).hexdigest().encode() + b" -->\n"
    path = dest / "SKILL.md"
    if dest.exists():
        if not dest.is_dir() or path.is_symlink() or not path.is_file():
            raise conflict
        current = path.read_bytes()
        if current == content:
            return result
        original, sep, checksum = current.rpartition(marker)
        if not sep or checksum != hashlib.sha256(original).hexdigest().encode() + b" -->\n":
            raise conflict
        status = "updated"
    else:
        dest.mkdir()
        status = "installed"
    atomic_write(path, content, exclusive=status == "installed")
    return {**result, "status": status}
