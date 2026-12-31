#!/usr/bin/env python3
"""Automated pre-push quality check for the Kremer ICS Knowledge repository.

Run from the repository root:

    python3 scripts/check_quality.py

Exits 0 when every check passes, 1 otherwise. Checks:

- index.json parses; entry IDs and paths are unique; every path exists.
- Entry count in index.json matches the count stated in README.md.
- Every entry carries Area, Scope, Confidence, Last reviewed and Reviewer
  metadata and a Sources/References section.
- No Hebrew text in any Markdown, JSON, YAML or Python file (English only).
- No broken internal (relative) links in Markdown files.
- Leakage warning terms (employer/internal names) do not appear.

This check is a floor, not a substitute for factual review against primary
sources. See MAINTENANCE.md.
"""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

HEBREW = re.compile(r"[\u0590-\u05ff]")
# Leakage warning terms: employer/internal names that must never be published.
# Word-boundary matching avoids false positives inside ordinary words.
LEAK_TERMS = [re.compile(r"\bICL\b")]
REQUIRED_METADATA = ["Area", "Scope", "Confidence", "Last reviewed", "Reviewer"]
SOURCES_HEADING = re.compile(r"^##\s+(Sources|References)\b", re.MULTILINE)
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
TEXT_SUFFIXES = {".md", ".json", ".yml", ".yaml", ".py", ".txt"}

errors = []


def fail(message):
    errors.append(message)


def text_files():
    for path in sorted(ROOT.rglob("*")):
        if ".git" in path.parts:
            continue
        if path.is_file() and path.suffix in TEXT_SUFFIXES:
            yield path


def check_language_and_leakage():
    for path in text_files():
        if path.resolve() == Path(__file__).resolve():
            continue  # this script names the terms it searches for
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(ROOT)
        if HEBREW.search(text):
            fail(f"{rel}: contains Hebrew text (repository is English only)")
        for term in LEAK_TERMS:
            if term.search(text):
                fail(f"{rel}: contains leakage warning term {term.pattern!r}")


def check_internal_links():
    checked = 0
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for target in MD_LINK.findall(text):
            target = target.strip().split()[0].strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target_path = unquote(target.split("#")[0])
            if not target_path:
                continue
            checked += 1
            resolved = (path.parent / target_path).resolve()
            if not resolved.exists():
                fail(f"{path.relative_to(ROOT)}: broken internal link -> {target}")
    return checked


def check_index_and_entries():
    index_path = ROOT / "index.json"
    try:
        index = json.loads(index_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(f"index.json: cannot parse ({exc})")
        return 0
    entries = index.get("entries", [])

    ids = [e.get("id") for e in entries]
    paths = [e.get("path") for e in entries]
    for label, values in (("id", ids), ("path", paths)):
        seen, dupes = set(), set()
        for value in values:
            if value in seen:
                dupes.add(value)
            seen.add(value)
        for dupe in sorted(d for d in dupes if d):
            fail(f"index.json: duplicate entry {label}: {dupe}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8", errors="replace")
    match = re.search(r"Current status:\*\*\s*(\d+)\s+entries", readme)
    if not match:
        fail("README.md: entry count statement not found")
    elif int(match.group(1)) != len(entries):
        fail(
            f"README.md states {match.group(1)} entries but index.json "
            f"lists {len(entries)}"
        )

    for entry in entries:
        rel = entry.get("path", "")
        path = ROOT / rel
        if not path.is_file():
            fail(f"index.json: entry path does not exist: {rel}")
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for field in REQUIRED_METADATA:
            if f"**{field}:**" not in text:
                fail(f"{rel}: missing metadata field {field}")
        if not SOURCES_HEADING.search(text):
            fail(f"{rel}: missing Sources/References section")
    return len(entries)


def main():
    entries = check_index_and_entries()
    links = check_internal_links()
    check_language_and_leakage()
    if errors:
        print(f"QUALITY CHECK FAILED ({len(errors)} problem(s)):")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(
        f"QUALITY CHECK PASSED: {entries} entries, {links} internal links, "
        "metadata complete, English only, no leakage warning terms."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
