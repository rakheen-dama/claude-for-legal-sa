#!/usr/bin/env python3
"""Check that practitioner-approved text from the sign-off sheets is still in the repo.

Usage: check-signoff-integrity.py [--root DIR] [--list-failures]
For every item in project/signoff/*.yaml whose decision starts with "approved",
and every edit in it, the text the edit added must be present (whitespace
normalised) in the file at `path`. The added text is `proposed` minus its
`current` anchor when `current` is contained in `proposed` (the pieces before
and after the anchor are each checked); otherwise the whole `proposed`.

Exceptions are listed in project/signoff/superseded.yaml as
{id, path, superseded_by, reason}. Does not need project/signoff/.sources.

Exits 0 if every approved text is present or explained, 1 otherwise.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def added_pieces(current, proposed):
    current, proposed = current or "", proposed or ""
    if current.strip() and norm(current) in norm(proposed):
        pre, _, post = norm(proposed).partition(norm(current))
        return [p.strip() for p in (pre, post) if p.strip()]
    return [norm(proposed)] if norm(proposed) else []


def run(root):
    signoff = root / "project" / "signoff"
    sup_file = signoff / "superseded.yaml"
    superseded = yaml.safe_load(sup_file.read_text()) if sup_file.exists() else []
    explained = {(s["id"], s["path"]) for s in superseded or []}
    cache, failures, checked, skipped = {}, [], 0, 0
    for sheet in sorted(signoff.glob("*.yaml")):
        if sheet.name == "superseded.yaml":
            continue
        items = yaml.safe_load(sheet.read_text())
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict) or not str(item.get("decision", "")).startswith("approved"):
                continue
            for edit in item.get("edits") or []:
                path = edit["path"]
                if path not in cache:
                    f = root / path
                    cache[path] = norm(f.read_text()) if f.is_file() else None
                for piece in added_pieces(edit.get("current"), edit.get("proposed")):
                    checked += 1
                    if cache[path] is not None and piece in cache[path]:
                        continue
                    if (item["id"], path) in explained:
                        skipped += 1
                        continue
                    failures.append((item["id"], sheet.name, path, piece[:80],
                                     "file missing" if cache[path] is None else "text missing"))
    return checked, skipped, failures


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(REPO_ROOT), help="repo root (default: this script's repo)")
    args = ap.parse_args()
    checked, skipped, failures = run(Path(args.root))
    for iid, sheet, path, text, why in failures:
        print(f"FAIL {iid} [{sheet}] {path} ({why}): {text!r}")
    print(f"checked={checked} explained={skipped} failed={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
