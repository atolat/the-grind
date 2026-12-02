#!/usr/bin/env python3
"""Build the Algorithms section of the site from algorithms/.

Source of truth is the code tree:

    algorithms/<topic>/[<pattern>/]<problem>.py     your solution (any language)
    algorithms/<topic>/[<pattern>/]<problem>.md     optional notes for that problem
    algorithms/<topic>/[<pattern>/]README.md        optional intro for the topic/pattern

Notes files may start with a metadata block (all optional):

    ---
    leetcode: https://leetcode.com/problems/search-in-rotated-sorted-array/
    difficulty: Medium
    solved: 2026-12-01
    status: solved | revisit | stuck
    ---

Writes docs/algorithms/<topic>.md, docs/algorithms/index.md and the Algorithms block of
mkdocs.yml (between the BEGIN/END markers). Run from the repo root:  python3 tools/algo_site.py
"""
from __future__ import annotations

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "algorithms"
OUT = ROOT / "docs" / "algorithms"
MKDOCS = ROOT / "mkdocs.yml"
SITE = "https://atolat.github.io/the-grind/algorithms"
TRACKER = "https://docs.google.com/spreadsheets/d/1kfwqkKBKsxXx6uWNVsuavkLJKEvRrSl8ZcTCSYPERZE/edit?usp=sharing"
CODE_EXT = {".py": "python", ".java": "java", ".go": "go", ".cpp": "cpp", ".c": "c", ".js": "javascript", ".ts": "typescript", ".sql": "sql"}

# Topic order and display names (folders not listed are appended alphabetically).
TOPICS = {
    "strings-arrays": "Arrays & Strings",
    "linked-lists": "Linked Lists",
    "stacks-queues": "Stacks & Queues",
    "searching": "Searching",
    "sorting": "Sorting",
    "recursion": "Recursion & Backtracking",
    "trees": "Trees",
    "graphs": "Graphs",
    "greedy": "Greedy & Heaps",
    "dp": "Dynamic Programming",
    "ds": "Data Structure Design",
    "multithreading": "Concurrency",
    "ood": "Object-Oriented Design",
    "ad-hoc": "Ad Hoc",
    "stanford-algorithms": "Stanford Algorithms",
}
SMALL = {"and", "or", "of", "in", "to", "a", "the", "ii", "iii", "bst", "bfs", "dfs", "ll", "kv", "lru", "lfu"}


def title(name: str) -> str:
    words = re.split(r"[-_ ]+", Path(name).stem)
    out = []
    for i, w in enumerate(words):
        lw = w.lower()
        if lw in {"ii", "iii", "iv", "bst", "bfs", "dfs", "ll", "lru", "lfu", "2d", "0", "1"}:
            out.append(lw.upper())
        elif i and lw in SMALL:
            out.append(lw)
        else:
            out.append(w[:1].upper() + w[1:])
    return " ".join(out)


def read_notes(path: Path) -> tuple[dict, str]:
    if not path.exists():
        return {}, ""
    text = path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip()
        text = text[m.end():]
    return meta, text.strip()


def is_readme(p: Path) -> bool:
    return p.name.lower() == "readme.md"


def problems_in(folder: Path) -> list[dict]:
    items = []
    stems = sorted({p.stem for p in folder.iterdir()
                    if p.is_file() and (p.suffix in CODE_EXT or (p.suffix == ".md" and not is_readme(p)))})
    for stem in stems:
        codes = [p for p in sorted(folder.glob(stem + ".*")) if p.suffix in CODE_EXT]
        meta, notes = read_notes(folder / (stem + ".md"))
        notes_path = folder / (stem + ".md")
        items.append({"stem": stem, "codes": codes, "meta": meta, "notes": notes,
                      "notes_path": notes_path if notes_path.exists() else None})
    return items


def slug(text: str) -> str:
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.lower())).strip("-")


LINKS: dict[str, str] = {}   # repo path of a solution/notes file -> its URL on the site
_used_ids: set[str] = set()   # anchors already used on the page being built


def anchor_for(stem: str, pattern_anchor: str) -> str:
    """Stable per-problem anchor: the problem slug, or pattern-slug when it repeats on the page."""
    a = slug(stem)
    if a in _used_ids:
        a = f"{pattern_anchor}-{a}" if pattern_anchor else a
    n, base = 2, a
    while a in _used_ids:
        a, n = f"{base}-{n}", n + 1
    _used_ids.add(a)
    return a


def problem_block(p: dict, topic: str = "", pattern_anchor: str = "") -> str:
    meta = p["meta"]
    aid = anchor_for(p["stem"], pattern_anchor)
    for f in p["codes"] + [p.get("notes_path")]:
        if f:
            LINKS[f.relative_to(ROOT).as_posix()] = f"{SITE}/{topic}/#{aid}"
    status = meta.get("status", "")
    kind = {"stuck": "failure", "revisit": "warning"}.get(status, "example")
    head = title(p["stem"])
    bits = [b for b in (meta.get("difficulty"), meta.get("solved") and f"solved {meta['solved']}",
                        status and status != "solved" and status) if b]
    label = head + (f" · {' · '.join(bits)}" if bits else "")
    lines = [f'<a id="{aid}"></a>', "", f'??? {kind} "{label}"']
    if meta.get("leetcode"):
        lines.append(f"    [Problem on LeetCode]({meta['leetcode']})\n")
    if p["notes"]:
        lines += ["    " + ln if ln else "" for ln in p["notes"].splitlines()]
        lines.append("")
    for code in p["codes"]:
        rel = code.relative_to(ROOT).as_posix()
        if len(p["codes"]) > 1:
            lines.append(f"    **{CODE_EXT[code.suffix].title()}**\n")
        lines += [f"    ```{CODE_EXT[code.suffix]}", f'    --8<-- "{rel}"', "    ```", ""]
    return "\n".join(lines)


def section(folder: Path, depth: int, topic: str = "", prefix: str = "") -> tuple[str, int]:
    parts, count = [], 0
    readme = next((p for p in folder.iterdir() if p.is_file() and is_readme(p)), None)
    if readme:
        parts.append(re.sub(r"^#+ .*\n", "", readme.read_text(encoding="utf-8"), count=1).strip() + "\n")
    probs = problems_in(folder)
    count += len(probs)
    parts += [problem_block(p, topic, prefix) for p in probs]
    for sub in sorted(d for d in folder.iterdir() if d.is_dir() and not d.name.startswith(".")):
        sub_anchor = "-".join(x for x in (prefix, slug(sub.name)) if x)
        _used_ids.add(sub_anchor)
        body, n = section(sub, depth + 1, topic, sub_anchor)
        if n:
            parts.append(f"{'#' * (depth + 1)} {title(sub.name)} ({n}) {{#{sub_anchor}}}\n\n{body}")
            count += n
    return "\n".join(parts), count


def main() -> None:
    import sys
    if len(sys.argv) == 3 and sys.argv[1] == "--url":
        build(write=False)
        want = Path(sys.argv[2]).resolve().relative_to(ROOT).as_posix() if Path(sys.argv[2]).exists() else sys.argv[2]
        url = LINKS.get(want)
        print(url or f"no page entry for {want}")
        sys.exit(0 if url else 1)
    build(write=True)


def build(write: bool = True) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    if write:
        for old in OUT.glob("*.md"):
            old.unlink()
    folders = [d for d in SRC.iterdir() if d.is_dir() and not d.name.startswith(".")]
    order = [d for k in TOPICS for d in folders if d.name == k] + sorted(
        (d for d in folders if d.name not in TOPICS), key=lambda d: d.name)

    nav, rows, total, recent = [], [], 0, []
    for d in order:
        name = TOPICS.get(d.name, title(d.name))
        _used_ids.clear()
        body, n = section(d, 1, d.name)
        if not n:
            continue
        total += n
        if write:
            (OUT / f"{d.name}.md").write_text(
            f"<!-- Generated by tools/algo_site.py from algorithms/{d.name}/. Edit notes there, not here. -->\n"
            f"# {name}\n\n{n} problems.\n\n{body}\n", encoding="utf-8")
        nav.append(f'      - "{name}": algorithms/{d.name}.md')
        rows.append(f"| [{name}]({d.name}.md) | {n} |")
        for notes in d.rglob("*.md"):
            if not is_readme(notes):
                meta, _ = read_notes(notes)
                if meta.get("solved"):
                    recent.append((meta["solved"], title(notes.stem), d.name, meta.get("status", "solved")))

    if not write:
        return
    recent.sort(reverse=True)
    recent_md = "\n".join(f"| {s} | [{t}]({topic}.md) | {st} |" for s, t, topic, st in recent[:15])
    (OUT / "index.md").write_text(
        "<!-- Generated by tools/algo_site.py. -->\n# Algorithms\n\n"
        f"{total} problems, organized by pattern. Progress tracker: [Interview Prep sheet]({TRACKER}).\n\n"
        "| Topic | Problems |\n|---|---|\n" + "\n".join(rows) + "\n"
        + (f"\n## Recent\n\n| Solved | Problem | Status |\n|---|---|---|\n{recent_md}\n" if recent else ""),
        encoding="utf-8")

    block = ["  # BEGIN algorithms (generated by tools/algo_site.py)", "  - Algorithms:",
             "      - Overview: algorithms/index.md", *nav, "  # END algorithms"]
    text = MKDOCS.read_text(encoding="utf-8")
    pattern = re.compile(r"  # BEGIN algorithms.*?  # END algorithms", re.S)
    if pattern.search(text):
        text = pattern.sub(lambda _: "\n".join(block), text)
    else:
        text = text.replace("  - Playground: playground.md", "\n".join(block) + "\n  - Playground: playground.md")
    MKDOCS.write_text(text, encoding="utf-8")
    print(f"{total} problems across {len(rows)} topics")


if __name__ == "__main__":
    main()
