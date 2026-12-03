#!/usr/bin/env python3
"""Test the due-date rule in scripts/za-due.py.

Usage: test-za-due.py

Builds synthetic statute files and a watchlist in a temporary directory and
runs za-due.py --root on them with a fixed --as-of date. Checks that an item is
due on the earlier of its scheduled date (next_review / next_check) and its
age limit (last_confirmed + volatility window / last_checked + 90 days), so a
far-future scheduled date cannot hide staleness; that --strict exits 1 only
when something is overdue; and that a bad date exits 1 with a FAIL message.
Free: no CLI and no network.

Exits 0 if every scenario gives the expected result, 1 otherwise.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

SCRIPT = Path(__file__).resolve().parent / "za-due.py"
AS_OF = "2026-12-03"


def statute(last_confirmed, volatility="annual", next_review=None):
    data = {"statute": "Test Act", "authority": "Test", "last_confirmed": last_confirmed,
            "volatility": volatility, "source_url": "https://example.org/act", "sections": {}}
    if next_review:
        data["next_review"] = next_review
        data["review_trigger"] = "scheduled event"
    return data


def item(last_checked, next_check=None):
    data = {"item": "Test Bill", "type": "bill", "status": "pending",
            "source_url": "https://example.org/bill", "last_checked": last_checked}
    if next_check:
        data["next_check"] = next_check
        data["check_trigger"] = "scheduled event"
    return data


# (scenario, statute or None, watchlist item or None, flags, expected due, expected group, expected exit)
SCENARIOS = [
    ("statute: no next_review, due on window", statute("2026-01-01"), None, [],
     "2027-01-02", "due_soon", 0),
    ("statute: next_review before window wins", statute("2026-11-01", next_review="2026-12-10"), None, [],
     "2026-12-10", "due_soon", 0),
    ("statute: far-future next_review cannot hide staleness", statute("2020-01-01", next_review="2099-01-01"),
     None, [], "2021-01-01", "overdue", 0),
    ("statute: stale under --strict fails", statute("2020-01-01", next_review="2099-01-01"), None, ["--strict"],
     "2021-01-01", "overdue", 1),
    ("watchlist: no next_check, due on last_checked + 90", None, item("2026-10-01"), [],
     "2026-12-30", "due_soon", 0),
    ("watchlist: next_check before 90 days wins", None, item("2026-11-01", next_check="2026-12-14"), [],
     "2026-12-14", "due_soon", 0),
    ("watchlist: far-future next_check cannot hide staleness", None, item("2020-01-01", next_check="2099-01-01"),
     ["--strict"], "2020-03-31", "overdue", 1),
    ("nothing overdue under --strict passes", statute("2026-11-01", next_review="2027-03-01"),
     item("2026-12-01", next_check="2027-01-29"), ["--strict"], None, None, 0),
    ("bad next_check date fails", None, item("2026-12-01", next_check="2027-02-30"), [], None, None, 1),
]


def build(root: Path, stat, witem) -> None:
    sdir = root / "jurisdictions" / "za" / "statutes"
    sdir.mkdir(parents=True)
    if stat:
        (sdir / "test.yaml").write_text(yaml.safe_dump(stat))
    items = [witem] if witem else []
    (root / "jurisdictions" / "za" / "watchlist.yaml").write_text(yaml.safe_dump({"items": items}))


def run(name, stat, witem, flags, due, group, code) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        build(root, stat, witem)
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(root), "--as-of", AS_OF, "--json", *flags],
            capture_output=True, text=True)
    errors = []
    if proc.returncode != code:
        errors.append(f"exit {proc.returncode}, expected {code} ({proc.stderr.strip()})")
    if due is None:
        if code == 1 and not flags and "FAIL" not in proc.stderr:
            errors.append(f"expected a FAIL message on stderr, got {proc.stderr.strip()!r}")
        return errors
    out = json.loads(proc.stdout)
    found = out[group]
    if len(found) != 1 or found[0]["due"] != due:
        errors.append(f"expected one {group} entry due {due}, got {found}")
    return errors


def main() -> int:
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    failed = 0
    for scenario in SCENARIOS:
        errors = run(*scenario)
        if errors:
            failed += 1
            print(f"FAIL: {scenario[0]}: " + "; ".join(errors))
        else:
            print(f"ok: {scenario[0]}")
    print(f"{len(SCENARIOS) - failed}/{len(SCENARIOS)} scenarios passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
