#!/usr/bin/env python3
"""Check that practitioner-approved text from the sign-off sheets is still in the repo.

Usage: check-signoff-integrity.py [--root DIR] [--list-failures]
For every item in project/signoff/*.yaml whose decision starts with "approved",
and every edit in it, the text the edit added must be present (whitespace
normalised) in the file at `path`. The added text is `proposed` minus its
`current` anchor when `current` is contained in `proposed` (the pieces before
and after the anchor are each checked); otherwise the whole `proposed`.

Pieces: a multi-line added text is split by line (blank and pure-punctuation
lines are skipped); a piece under 25 characters is extended with the next
(or, at the end, previous) line so the match is meaningful. An edit with an
empty `proposed` is a deletion: its `current` text must be ABSENT.

Review metadata: for YAML paths (.yaml/.yml), lines whose key is one of
last_checked, last_confirmed, next_check, next_review, check_trigger or
review_trigger are dropped from `current` and `proposed` before the split, so
a routine refresh that moves those dates does not fail the check. An edit that
changed only such lines checks nothing.

Item ids must be unique across all sheets; a duplicate id fails.

Order: the added pieces of one edit must be found in the file in their
approved order, each after the end of the previous one (or after its start,
when the two share lines because a short line was extended). So a piece whose
text also occurs elsewhere in the file is pinned between its neighbours:
deleting or moving it at its approved place fails even though a copy survives
elsewhere. A piece out of place is treated like a missing one (a
superseded.yaml entry can explain it); an exempted piece is checked only
between its neighbours and does not move the search.

Limitation: the first and last piece of an edit are pinned on one side only,
and an edit with a single piece not at all; such a piece can still be deleted
at its approved place unnoticed if a copy of it survives on its open side.

Exceptions are listed in project/signoff/superseded.yaml as
{id, path, missing, superseded_by, reason}. `missing` is the leading text
(30-40 characters, whitespace-normalised) of the one piece exempted; only
pieces starting with it are exempt. `superseded_by` is another approved item
id, or "same-approval" (then `recorded_in: decision|question` and a `quote`
found in that field of the item itself are required). Entries are validated:
id/superseded_by must be approved items, path must be one of the item's
edits, and an exemption whose text is present again, or that matches no
piece, is a failure (remove stale entries). Does not need project/signoff/.sources.

Exits 0 if every approved text is present or explained, 1 otherwise.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent


MIN_LEN = 25
SAME_APPROVAL = "same-approval"
REVIEW_KEYS = ("last_checked", "last_confirmed", "next_check", "next_review", "check_trigger", "review_trigger")
_REVIEW_KEY_RE = re.compile(r"^(\s*(?:-\s+)?)(?:" + "|".join(REVIEW_KEYS) + r")\s*:(.*)$")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


class Piece(str):
    """A piece of approved text; `joined` is True when it shares lines with the previous piece."""
    joined = False


def split_lines(text):
    """Non-blank normalised lines; each alphanumeric line becomes a piece.

    A line shorter than MIN_LEN is extended with the preceding line(s) (or, at the
    start of the text, the following ones) so the match is meaningful. Pure
    punctuation lines (YAML/table rules) are never pieces of their own. A piece
    that shares lines with the previous one (through that extension) is marked
    `joined`.
    """
    lines = [norm(l) for l in text.splitlines() if l.strip()]
    pieces, prev_hi = [], -1
    for i, line in enumerate(lines):
        if not re.search(r"\w", line):
            continue
        buf, lo, hi = line, i, i
        while len(buf) < MIN_LEN and (lo > 0 or hi + 1 < len(lines)):
            if lo > 0:
                lo -= 1
                buf = lines[lo] + " " + buf
            else:
                hi += 1
                buf += " " + lines[hi]
        piece = Piece(buf)
        piece.joined = lo <= prev_hi
        pieces.append(piece)
        prev_hi = hi
    return pieces


def place(text, pieces, is_exempt):
    """Where each added piece is found at its approved place, or None.

    Pieces that are not exempt are placed in order: a piece is searched for
    from the start of the previous placed piece when it shares lines with it,
    otherwise from that piece's end. An exempt piece does not move the cursor;
    it counts as placed only if found between its placed neighbours.
    """
    at, start, end = [None] * len(pieces), 0, 0
    for i, piece in enumerate(pieces):
        if is_exempt(piece):
            continue
        prev_placed = i > 0 and at[i - 1] is not None
        j = text.find(piece, start if (prev_placed and getattr(piece, "joined", False)) else end)
        if j >= 0:
            at[i], start, end = j, j, j + len(piece)
    for i, piece in enumerate(pieces):
        if not is_exempt(piece):
            continue
        lo = max([at[k] for k in range(i) if at[k] is not None], default=0)
        hi = min([at[k] + len(pieces[k]) for k in range(i + 1, len(pieces)) if at[k] is not None], default=len(text))
        j = text.find(piece, lo)
        at[i] = j if 0 <= j and j + len(piece) <= hi else None
    return at


def drop_review_lines(text):
    """Drop YAML lines whose key is a review-metadata key (and a block scalar's body)."""
    out, block_indent = [], None
    for line in (text or "").splitlines(keepends=True):
        if block_indent is not None:
            if not line.strip() or len(line) - len(line.lstrip()) > block_indent:
                continue
            block_indent = None
        m = _REVIEW_KEY_RE.match(line)
        if m:
            if m.group(2).strip()[:1] in (">", "|"):
                block_indent = len(m.group(1))
            continue
        out.append(line)
    return "".join(out)


def added_pieces(current, proposed, yaml_path=False):
    """Pieces that must be present. Returns (kind, [pieces]); kind is "added" or "deleted"."""
    current, proposed = current or "", proposed or ""
    if yaml_path:
        if not proposed.strip():
            current = drop_review_lines(current)
        else:
            current, proposed = drop_review_lines(current), drop_review_lines(proposed)
            if not proposed.strip():
                return "added", []  # the edit changed review metadata only
    if not proposed.strip():
        return "deleted", [norm(current)] if norm(current) else []
    if current.strip() and norm(current) in norm(proposed):
        # text around the anchor; the anchor itself is not "added"
        pre, post = proposed.split(current.strip(), 1) if current.strip() in proposed else (None, None)
        if pre is None:
            pre, _, post = norm(proposed).partition(norm(current))
        pieces = split_lines(pre) + split_lines(post)
    else:
        pieces = split_lines(proposed)
    if not pieces:
        pieces = [norm(proposed)]
    return "added", pieces


def load_items(signoff):
    """Items by id, and (id, sheet, first sheet) for every repeated id."""
    items, duplicates = {}, []
    for sheet in sorted(signoff.glob("*.yaml")):
        if sheet.name == "superseded.yaml":
            continue
        data = yaml.safe_load(sheet.read_text())
        if not isinstance(data, list):
            continue
        for item in data:
            if isinstance(item, dict) and "id" in item:
                if item["id"] in items:
                    duplicates.append((item["id"], sheet.name, items[item["id"]][0]))
                    continue
                items[item["id"]] = (sheet.name, item)
    return items, duplicates


def approved(item):
    return str(item.get("decision", "")).startswith("approved")


def run(root):
    signoff = root / "project" / "signoff"
    sup_file = signoff / "superseded.yaml"
    superseded = (yaml.safe_load(sup_file.read_text()) if sup_file.exists() else None) or []
    items, duplicates = load_items(signoff)
    problems = []  # (id, sheet, path, text, why)
    for iid, sheet, first in duplicates:
        problems.append((iid, sheet, "-", "", f"duplicate item id (first in {first}); ids must be unique across sheets"))

    exempt = {}  # (id, path, missing) -> fired count
    for s in superseded:
        sid, spath, by, missing = s.get("id"), s.get("path"), s.get("superseded_by"), norm(s.get("missing") or "")
        sheet = items[sid][0] if sid in items else "superseded.yaml"
        bad = None
        if not (sid and spath and by and missing and s.get("reason")):
            bad = "entry needs id, path, superseded_by, missing, reason"
        elif sid not in items or not approved(items[sid][1]):
            bad = "id is not an approved item"
        elif spath not in [e.get("path") for e in items[sid][1].get("edits") or []]:
            bad = "path is not one of the item's edits"
        elif by == SAME_APPROVAL:
            field, quote = s.get("recorded_in"), norm(s.get("quote") or "")
            if field not in ("decision", "question") or not quote or quote not in norm(str(items[sid][1].get(field, ""))):
                bad = "same-approval needs recorded_in (decision|question) and a quote found in that field of the item"
        elif by not in items or not approved(items[by][1]):
            bad = f"superseded_by {by} is not an approved item"
        elif by == sid:
            bad = "superseded_by must be another item (or same-approval)"
        if bad:
            problems.append((sid, sheet, spath, missing[:80], "invalid exemption: " + bad))
        else:
            exempt[(sid, spath, missing)] = 0

    cache, checked, explained = {}, 0, 0
    for iid, (sheet, item) in items.items():
        if not approved(item):
            continue
        for edit in item.get("edits") or []:
            path = edit["path"]
            if path not in cache:
                f = root / path
                cache[path] = norm(f.read_text()) if f.is_file() else None
            kind, pieces = added_pieces(edit.get("current"), edit.get("proposed"),
                                        yaml_path=path.endswith((".yaml", ".yml")))
            text = cache[path]

            def keys_for(piece):
                return [k for k in exempt if k[0] == iid and k[1] == path and piece.startswith(k[2])]

            if text is not None and kind == "added":
                found = [a is not None for a in place(text, pieces, lambda p: bool(keys_for(p)))]
            else:
                found = [text is not None and piece not in text for piece in pieces]
            for piece, ok in zip(pieces, found):
                checked += 1
                keys = keys_for(piece)
                if ok:
                    for k in keys:
                        problems.append((iid, sheet, path, piece[:80], "stale exemption: text is present again; remove it"))
                        exempt.pop(k, None)
                    continue
                if keys:
                    exempt[keys[0]] += 1
                    explained += 1
                    continue
                why = ("file missing" if text is None else "deleted text still present" if kind == "deleted"
                       else "text not at its approved place (found only elsewhere in the file)" if piece in text
                       else "text missing")
                problems.append((iid, sheet, path, piece[:80], why))
    for (sid, spath, missing), n in exempt.items():
        if n == 0:
            problems.append((sid, items[sid][0], spath, missing[:80], "exemption matches no missing piece of that item and path"))
    return checked, explained, problems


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
