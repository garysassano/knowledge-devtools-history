#!/usr/bin/env python3
"""Check relative links, heading anchors and the date order of selection tables."""

import itertools
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"(?ms)^ *```.*?^ *```")
DATED_ROW = re.compile(r"(?m)^\| \[(\d{4}(?:-\d\d){0,2})\]")


def slug(heading):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def main():
    pages = {
        path: FENCE.sub("", path.read_text(encoding="utf-8"))
        for path in sorted(ROOT.rglob("*.md"))
    }
    anchors = {
        path: {slug(h) for h in re.findall(r"(?m)^#+ (.*)$", text)}
        for path, text in pages.items()
    }
    problems = []
    for path, text in pages.items():
        name = path.relative_to(ROOT)
        for link in re.findall(r"\]\((?!https?:|mailto:)([^)\s]+)\)", text):
            file, _, anchor = link.partition("#")
            target = (path.parent / file).resolve() if file else path
            if not target.exists():
                problems.append(f"{name}: missing file {link}")
            elif anchor and target in anchors and anchor not in anchors[target]:
                problems.append(f"{name}: missing heading {link}")
        if path.name == "README.md" and path.parent != ROOT:
            for table in re.split(r"(?m)^## ", text):
                for earlier, later in itertools.pairwise(DATED_ROW.findall(table)):
                    size = min(len(earlier), len(later))
                    if earlier[:size] > later[:size]:
                        problems.append(f"{name}: {later} is listed after {earlier}")
    print("\n".join(problems) or f"{len(pages)} pages checked, no problems")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
