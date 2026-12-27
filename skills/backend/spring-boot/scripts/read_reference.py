"""Show a guide's section index or read selected sections with the guide's introduction."""

import argparse
from pathlib import Path
import re
import sys

GUIDES = Path(__file__).resolve().parent.parent / "references"


def sections(text):
    lines = text.splitlines(keepends=True)
    headings = []
    fence = None
    for i, line in enumerate(lines):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = None
            continue
        opening = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening[1]
            continue
        heading = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if heading:
            anchor = re.sub(r"[^\w -]", "", heading[2].lower()).replace(" ", "-")
            headings.append((i, len(heading[1]), anchor))
    if fence:
        raise ValueError("Unclosed Markdown code block")
    spans = {}
    for i, (start, depth, anchor) in enumerate(headings):
        if anchor in spans:
            raise ValueError(f"Ambiguous heading: {anchor}")
        end = next((n for n, level, _ in headings[i + 1:] if level <= depth), len(lines))
        spans[anchor] = (start, end)
    return spans


def select(text, anchors):
    spans = sections(text)
    lines = text.splitlines(keepends=True)
    if not anchors:
        return "".join(f"{key}  {lines[start].strip()}\n" for key, (start, _) in spans.items())
    missing = set(anchors) - spans.keys()
    if missing:
        raise ValueError("Unknown section: " + ", ".join(sorted(missing)))
    intro = next((start for start, _ in spans.values() if start > 0), 0)
    selected = set(range(intro))
    for key in anchors:
        selected.update(range(*spans[key]))
    return "".join(lines[i] for i in sorted(selected))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("guide", choices=sorted(p.stem for p in GUIDES.glob("*.md")))
    parser.add_argument("sections", nargs="*")
    args = parser.parse_args()
    try:
        text = (GUIDES / (args.guide + ".md")).read_text(encoding="utf-8")
        sys.stdout.write(select(text, args.sections))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
