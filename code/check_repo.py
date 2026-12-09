#!/usr/bin/env python3
"""Doc and consistency checks for awesome-dsh-trading. Run from the repo root.

    python code/check_repo.py

Exits non-zero and prints every problem found. Stdlib only, so CI needs no deps.
Guards against the failure modes that actually happened during the DSH port:
  * a mechanical find/replace wiping table bodies
  * Claude-edition links and wording creeping back in
  * index tables drifting out of sync with the files on disk
"""
from __future__ import annotations

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Wording/links from the Claude Code edition that must not reappear anywhere.
FORBIDDEN = [
    ("claude.ai", "link to the Claude web app"),
    ("Learn it with Claude", "Claude-edition section heading"),
    ("Open in Claude Code", "Claude-edition badge"),
    ("DSH 版：直接在 DSH 会话中粘贴", "placeholder note left by the port"),
    ("quants.md/commands/", "Claude Code slash-command catalogue link"),
    ("quants.md/hooks/", "Claude Code hook catalogue link"),
    ("claude/README.md", "link to the old claude/ section"),
    ("claude/workflows.md", "link to the old claude/ section"),
]

# Same, but only outside dsh/ (that folder documents the Claude Code mapping on purpose).
FORBIDDEN_OUTSIDE_DSH = [
    ("Claude Code", "Claude-edition tool name"),
    ("Ask Claude", "Claude-edition call to action"),
]

# Attribution and provenance may name the upstream edition.
ATTRIBUTION_HINTS = ("awesome-claude-trading", "RitOnchain", "Claude Quant Playbook")

SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules", "results", "data"}


def md_files():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn.endswith(".md"):
                out.append(os.path.join(dirpath, fn))
    return sorted(out)


def rel(path):
    return os.path.relpath(path, ROOT).replace("\\", "/")


def check_links(files, problems):
    link_re = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
    for path in files:
        text = open(path, encoding="utf-8").read()
        for m in link_re.finditer(text):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#")[0]
            if not target:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
            if not os.path.exists(resolved):
                problems.append(f"{rel(path)}: broken link -> {m.group(1)}")


def check_forbidden(files, problems):
    for path in files:
        text = open(path, encoding="utf-8").read()
        for needle, why in FORBIDDEN:
            if needle in text:
                problems.append(f"{rel(path)}: contains {needle!r} ({why})")
        if not rel(path).startswith("dsh/"):
            for i, line in enumerate(text.split("\n"), 1):
                if any(h in line for h in ATTRIBUTION_HINTS):
                    continue
                for needle, why in FORBIDDEN_OUTSIDE_DSH:
                    if needle in line:
                        problems.append(f"{rel(path)}:{i}: contains {needle!r} ({why})")


def check_tables(files, problems):
    for path in files:
        lines = open(path, encoding="utf-8").read().split("\n")
        for i, line in enumerate(lines):
            if not line.strip().startswith("|"):
                continue
            if i + 1 >= len(lines) or not re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
                continue
            body = lines[i + 2].strip() if i + 2 < len(lines) else ""
            if not body.startswith("|"):
                problems.append(f"{rel(path)}:{i + 1}: table header with no body rows")


def check_index(files, problems):
    """strategies/README.md must list exactly the strategy pages that exist."""
    index = os.path.join(ROOT, "strategies", "README.md")
    if not os.path.exists(index):
        return
    listed = set()
    for m in re.finditer(r"\[[^\]]*\]\(([a-z-]+/[a-z0-9-]+\.md)\)", open(index, encoding="utf-8").read()):
        listed.add(os.path.normpath(os.path.join("strategies", m.group(1))))
    pages = set()
    for path in files:
        r = rel(path)
        parts = r.split("/")
        if len(parts) == 3 and parts[0] == "strategies" and parts[2] != "README.md":
            pages.add(os.path.normpath(r))
    for missing in sorted(pages - listed):
        problems.append(f"strategies/README.md: page not listed -> {missing}")
    for extra in sorted(listed - pages):
        problems.append(f"strategies/README.md: lists a missing page -> {extra}")


def check_scripts(files, problems):
    """Every runnable backtest must be documented in code/README.md."""
    readme = os.path.join(ROOT, "code", "README.md")
    if not os.path.exists(readme):
        return
    text = open(readme, encoding="utf-8").read()
    for fn in sorted(os.listdir(os.path.join(ROOT, "code", "strategies"))):
        if fn.endswith(".py") and f"strategies/{fn}" not in text:
            problems.append(f"code/README.md: script not documented -> code/strategies/{fn}")


def main():
    files = md_files()
    problems = []
    check_links(files, problems)
    check_forbidden(files, problems)
    check_tables(files, problems)
    check_index(files, problems)
    check_scripts(files, problems)
    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print("  -", p)
        return 1
    print(f"ok: {len(files)} markdown files, links, tables, index and scripts consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
