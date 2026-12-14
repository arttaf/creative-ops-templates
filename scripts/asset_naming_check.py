#!/usr/bin/env python3
"""Check filenames in a folder against docs/naming-convention.md.

Usage:
    python3 scripts/asset_naming_check.py FOLDER [--recursive]

Exit code 0 if all files pass, 1 if any fail.
"""
import argparse
import re
import sys
from pathlib import Path

TYPES = ["banner", "logo", "icon", "social", "deck", "doc", "video", "audio",
         "photo", "illustration", "layout", "other"]
STATUSES = ["draft", "review", "approved", "final"]

PATTERN = re.compile(
    r"^[a-z0-9]+"                          # project
    r"_(?:" + "|".join(TYPES) + r")"       # asset type
    r"_[a-z0-9]+(?:-[a-z0-9]+)*"           # description
    r"_v\d{2}"                             # version
    r"(?:_(?:" + "|".join(STATUSES) + r"))?"  # optional status
    r"\.[a-z0-9]+$"                        # extension
)


def explain(name):
    reasons = []
    if name != name.lower():
        reasons.append("contains capitals")
    if " " in name:
        reasons.append("contains spaces")
    if not re.search(r"_v\d{2}(?:_|\.)", name):
        reasons.append("missing two-digit version like _v01")
    parts = name.split("_")
    if len(parts) < 4:
        reasons.append("expected project_type_description_vNN")
    elif parts[1] not in TYPES:
        reasons.append(f"unknown asset type '{parts[1]}'")
    if not reasons:
        reasons.append("does not match pattern")
    return reasons


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("folder")
    p.add_argument("--recursive", action="store_true")
    args = p.parse_args(argv)

    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"error: {folder} is not a folder", file=sys.stderr)
        return 2

    files = folder.rglob("*") if args.recursive else folder.glob("*")
    files = sorted(f for f in files if f.is_file() and not f.name.startswith("."))
    bad = 0
    for f in files:
        if PATTERN.match(f.name):
            print(f"PASS  {f.name}")
        else:
            bad += 1
            print(f"FAIL  {f.name}  ({'; '.join(explain(f.name))})")
    print(f"\n{len(files) - bad} passed, {bad} failed, {len(files)} checked")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
