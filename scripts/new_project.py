#!/usr/bin/env python3
"""Scaffold a creative project folder from the templates in this repo.

Usage:
    python3 scripts/new_project.py "Spring Launch" [--dest DIR] [--date YYYY-MM-DD]
"""
import argparse
import datetime
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TEMPLATES = REPO / "templates"
SUBFOLDERS = ["brief", "work-in-progress", "review", "final", "archive"]


def slugify(name):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("name", help="project name")
    p.add_argument("--dest", default=".", help="parent directory (default: current)")
    p.add_argument("--date", default=datetime.date.today().isoformat(),
                   help="date stamp (default: today)")
    args = p.parse_args(argv)

    slug = slugify(args.name)
    if not slug:
        print("error: project name needs letters or digits", file=sys.stderr)
        return 2
    if not TEMPLATES.is_dir():
        print(f"error: templates not found at {TEMPLATES}", file=sys.stderr)
        return 2

    root = Path(args.dest) / f"{args.date}_{slug}"
    if root.exists():
        print(f"error: {root} already exists", file=sys.stderr)
        return 1

    for sub in SUBFOLDERS:
        (root / sub).mkdir(parents=True)

    for tpl in sorted(TEMPLATES.glob("*.md")):
        text = tpl.read_text(encoding="utf-8")
        text = text.replace("**Project:** \n", f"**Project:** {args.name}\n", 1)
        (root / "brief" / tpl.name).write_text(text, encoding="utf-8")

    (root / "README.md").write_text(
        f"# {args.name}\n\nCreated {args.date}.\n\n"
        "- `brief/` templates to fill in\n- `work-in-progress/` working files\n"
        "- `review/` versions out for review\n- `final/` approved deliverables\n"
        "- `archive/` closed-out working files\n",
        encoding="utf-8")

    print(f"Created {root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
