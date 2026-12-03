#!/usr/bin/env python3
"""List ZA statute files and watchlist items that are due for review.

Usage: za-due.py [--as-of YYYY-MM-DD] [--strict] [--json] [--root DIR]

A statute file is due on the earlier of its `next_review` (if set) and
`last_confirmed` plus its volatility window (the same windows
validate-za-statutes.py uses for staleness). A watchlist item is due on the
earlier of its `next_check` (if set) and `last_checked` plus 90 days. A
far-future scheduled date therefore cannot hide staleness. The trigger shown
is the one that sets the due date.

Output is grouped OVERDUE (due before the as-of date), DUE WITHIN 30 DAYS
(as-of date through as-of + 30 days) and an OK count (everything later).
Each line: due date, file or item, trigger text, source_url.

Flags:
  --as-of DATE   Treat DATE as today (default: today).
  --strict       Exit 1 if anything is overdue (default: always exit 0).
  --json         Emit machine-readable JSON instead of text.

Exits 0 normally; 1 under --strict when something is overdue, or on bad input.
"""
import argparse
import importlib.util
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent

WATCHLIST_WINDOW_DAYS = 90
SOON_DAYS = 30


def _load_statute_windows() -> tuple[dict, int]:
    """Reuse the staleness windows from validate-za-statutes.py (single source of truth)."""
    path = REPO_ROOT / "scripts" / "validate-za-statutes.py"
    spec = importlib.util.spec_from_file_location("validate_za_statutes", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.STALENESS_WINDOWS, mod.DEFAULT_STALENESS_WINDOW


def _parse_date(val, what: str) -> date:
    try:
        return date.fromisoformat(val)
    except (TypeError, ValueError):
        raise ValueError(f"{what}: not a YYYY-MM-DD date: {val!r}")


def _earliest(scheduled, scheduled_trigger: str, age_due: date, age_trigger: str) -> tuple[date, str]:
    """Due date and trigger: the scheduled date if set and not later than the age limit."""
    if scheduled is not None and scheduled <= age_due:
        return scheduled, scheduled_trigger
    return age_due, age_trigger


def statute_entries(root: Path) -> list[dict]:
    windows, default_window = _load_statute_windows()
    entries = []
    for path in sorted((root / "jurisdictions" / "za" / "statutes").glob("*.yaml")):
        data = yaml.safe_load(path.read_text())
        rel = str(path.relative_to(root))
        confirmed = _parse_date(data.get("last_confirmed"), f"{rel} last_confirmed")
        window = windows.get(data.get("volatility"), default_window)
        scheduled = _parse_date(data["next_review"], f"{rel} next_review") if data.get("next_review") else None
        due, trigger = _earliest(
            scheduled, data.get("review_trigger", ""), confirmed + timedelta(days=window),
            f"last_confirmed {data['last_confirmed']} + {window}-day window ({data.get('volatility', 'stable')})")
        entries.append({
            "kind": "statute", "name": rel, "due": due,
            "trigger": trigger, "source_url": data.get("source_url", ""),
        })
    return entries


def watchlist_entries(root: Path) -> list[dict]:
    data = yaml.safe_load((root / "jurisdictions" / "za" / "watchlist.yaml").read_text())
    entries = []
    for idx, item in enumerate(data["items"]):
        name = item["item"]
        checked = _parse_date(item.get("last_checked"), f"watchlist items[{idx}] last_checked")
        scheduled = _parse_date(item["next_check"], f"watchlist items[{idx}] next_check") if item.get("next_check") else None
        due, trigger = _earliest(
            scheduled, item.get("check_trigger", ""), checked + timedelta(days=WATCHLIST_WINDOW_DAYS),
            f"last_checked {item['last_checked']} + {WATCHLIST_WINDOW_DAYS} days")
        entries.append({
            "kind": "watchlist", "name": name, "due": due,
            "trigger": trigger, "source_url": item.get("source_url", ""),
        })
    return entries


def classify(entries: list[dict], as_of: date) -> dict:
    soon_limit = as_of + timedelta(days=SOON_DAYS)
    groups = {"overdue": [], "due_soon": [], "ok": []}
    for e in sorted(entries, key=lambda e: (e["due"], e["kind"], e["name"])):
        if e["due"] < as_of:
            groups["overdue"].append(e)
        elif e["due"] <= soon_limit:
            groups["due_soon"].append(e)
        else:
            groups["ok"].append(e)
    return groups


def _line(e: dict) -> str:
    return f"  {e['due'].isoformat()}  [{e['kind']}] {e['name']}\n      trigger: {e['trigger']}\n      source:  {e['source_url']}"


def main() -> int:
    ap = argparse.ArgumentParser(description="List ZA statute files and watchlist items that are due for review.")
    ap.add_argument("--as-of", metavar="YYYY-MM-DD", help="treat this date as today (default: today)")
    ap.add_argument("--strict", action="store_true", help="exit 1 if anything is overdue")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of text")
    ap.add_argument("--root", default=str(REPO_ROOT), help="repo root (default: this script's repo)")
    args = ap.parse_args()

    try:
        as_of = date.fromisoformat(args.as_of) if args.as_of else date.today()
    except ValueError:
        print(f"FAIL: --as-of must be YYYY-MM-DD, got: {args.as_of!r}", file=sys.stderr)
        return 1

    try:
        root = Path(args.root)
        entries = statute_entries(root) + watchlist_entries(root)
    except (ValueError, OSError, yaml.YAMLError, KeyError) as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 1

    groups = classify(entries, as_of)

    if args.json:
        out = {"as_of": as_of.isoformat()}
        for key, lst in groups.items():
            out[key] = [{**e, "due": e["due"].isoformat()} for e in lst] if key != "ok" else len(lst)
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print(f"ZA review status as of {as_of.isoformat()}")
        print(f"\nOVERDUE ({len(groups['overdue'])})")
        for e in groups["overdue"]:
            print(_line(e))
        print(f"\nDUE WITHIN {SOON_DAYS} DAYS ({len(groups['due_soon'])})")
        for e in groups["due_soon"]:
            print(_line(e))
        print(f"\nOK ({len(groups['ok'])}): due after {(as_of + timedelta(days=SOON_DAYS)).isoformat()}")

    if args.strict and groups["overdue"]:
        print(f"FAIL: {len(groups['overdue'])} item(s) overdue (--strict)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
