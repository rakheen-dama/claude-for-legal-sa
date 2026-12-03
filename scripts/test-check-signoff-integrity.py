#!/usr/bin/env python3
"""Test the approved-text integrity check (scripts/check-signoff-integrity.py).

Usage: test-check-signoff-integrity.py

Builds a synthetic repo (one sheet, one target file, optional superseded.yaml)
in a temporary directory and runs the check with --root on it. Covers the
order rule: an approved piece whose text also occurs elsewhere in the file must
still be found between its neighbouring pieces, so deleting it at its approved
place fails even though a copy survives elsewhere. Free: no CLI and no network.

Exits 0 if every scenario gives the expected result, 1 otherwise.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

SCRIPT = Path(__file__).resolve().parent / "check-signoff-integrity.py"

ANCHOR = "## Section anchor heading for the test"
ADDED = (
    "First added line that is long enough to stand alone.\n"
    "ref: \"Duplicated reference line, GN 1 GG 2\"\n"
    "Last added line that is also long enough to stand alone.\n"
)
DUP = "ref: \"Duplicated reference line, GN 1 GG 2\"\n"
OTHER = "Unrelated opening paragraph of the test file.\n" + DUP


def item(iid, current, proposed, decision="approved 2026-12-03 (practitioner); applied"):
    return {"id": iid, "title": "t", "verdict": "confirmed", "decision": decision,
            "edits": [{"path": "doc.md", "current": current, "proposed": proposed}]}


def run_case(file_text, items, superseded=None):
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        signoff = root / "project" / "signoff"
        signoff.mkdir(parents=True)
        (signoff / "sheet.yaml").write_text(yaml.safe_dump(items, sort_keys=False))
        if superseded is not None:
            (signoff / "superseded.yaml").write_text(yaml.safe_dump(superseded, sort_keys=False))
        (root / "doc.md").write_text(file_text)
        r = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root)],
                           capture_output=True, text=True)
        return r.returncode, r.stdout


def main():
    added_item = item("A1", ANCHOR, ANCHOR + "\n" + ADDED)
    cases = [
        ("approved text intact", OTHER + ANCHOR + "\n" + ADDED, [added_item], None, 0),
        ("approved text missing", OTHER + ANCHOR + "\n", [added_item], None, 1),
        ("duplicated piece deleted at its place, copy survives elsewhere",
         OTHER + ANCHOR + "\n" + ADDED.replace(DUP, ""), [added_item], None, 1),
        ("duplicated piece moved out of its place",
         OTHER + ANCHOR + "\n" + ADDED.replace(DUP, "") + DUP,
         [added_item], None, 1),
        ("two identical approved lines, one deleted",
         ANCHOR + "\nA line long enough to be its own piece here.\n" + DUP,
         [item("A2", ANCHOR, ANCHOR + "\nA line long enough to be its own piece here.\n" + DUP + DUP)], None, 1),
        ("later approved item rewrote a middle line (superseded entry)",
         OTHER + ANCHOR + "\n" + ADDED.replace(DUP, "ref: \"Replacement reference line, GN 9 GG 9\"\n"),
         [added_item, item("A3", DUP.strip(), "ref: \"Replacement reference line, GN 9 GG 9\"")],
         [{"id": "A1", "path": "doc.md", "missing": "ref: \"Duplicated reference line",
           "superseded_by": "A3", "reason": "A3 replaced the reference."}], 0),
        ("superseded piece with a copy after the edit does not displace its neighbours",
         ANCHOR + "\n" + ADDED.replace(DUP, "ref: \"Replacement reference line, GN 9 GG 9\"\n") + "## Later\n" + DUP,
         [added_item, item("A3", DUP.strip(), "ref: \"Replacement reference line, GN 9 GG 9\"")],
         [{"id": "A1", "path": "doc.md", "missing": "ref: \"Duplicated reference line",
           "superseded_by": "A3", "reason": "A3 replaced the reference."}], 0),
        ("piece deleted while its text survives inside the previous line",
         ANCHOR + "\nSee the duplicated reference line GN 1 GG 2 and the notice.\n",
         [item("A4", ANCHOR, ANCHOR + "\nSee the duplicated reference line GN 1 GG 2 and the notice.\n"
                             "the duplicated reference line GN 1 GG 2\n")], None, 1),
    ]
    failed = 0
    for name, text, items, sup, want in cases:
        code, out = run_case(text, items, sup)
        status = "ok" if code == want else "FAIL"
        if code != want:
            failed += 1
        print(f"{status}: {name} (exit {code}, want {want})")
        if code != want:
            print("  " + out.strip().replace("\n", "\n  "))
    print(f"{len(cases) - failed}/{len(cases)} scenarios pass")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
