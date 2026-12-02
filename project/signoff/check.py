#!/usr/bin/env python3
"""Check sign-off YAML and render a sheet.

Usage: check.py OUT.md FILE.yaml...
Checks every `current` text occurs exactly once in its file (or at the stated
line) and every source quote occurs in its saved source. Exits 1 on any failure.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SRC = Path(__file__).resolve().parent / ".sources"  # saved source text, not committed


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[‐-―−]", "-", s)
    return re.sub(r"\s+", " ", s).strip()


def main():
    out, files = sys.argv[1], sys.argv[2:]
    bad, body, counts, index = [], [], {}, []
    for f in files:
        for it in yaml.safe_load(Path(f).read_text()):
            i = it["id"]
            counts[it["verdict"]] = counts.get(it["verdict"], 0) + 1
            if it["verdict"] in ("confirmed", "partly") and not it.get("sources"):
                bad.append(f"{i}: no source")
            for e in it.get("edits") or []:
                p = ROOT / e["path"]
                if not p.exists():
                    bad.append(f"{i}: no file {e['path']}")
                    continue
                n = p.read_text().count(e["current"].rstrip("\n"))
                if n != 1:
                    bad.append(f"{i}: current text found {n}x in {e['path']}:{e.get('line')}")
            for s in it.get("sources") or []:
                sp = SRC / (s.get("file") or "-")
                if not sp.is_file():
                    bad.append(f"{i}: source not saved: {s.get('title')}")
                elif norm(s["quote"]) not in norm(sp.read_text(errors="replace")):
                    bad.append(f"{i}: quote not in {sp.name}: {norm(s['quote'])[:70]}")
            q = "yes" if it.get("question") else ""
            index.append(f"| {i} | {it['title']} | {it['verdict']} | {it.get('confidence', '')} | {q} |")
            body.append(render(it))
    head = "# Sign-off sheet\n\nTick one box per item. Nothing is applied until you decide.\n\n"
    head += "| ID | Item | Finding | Confidence | Question for you |\n|---|---|---|---|---|\n" + "\n".join(index) + "\n\n---\n\n"
    Path(out).write_text(head + "\n".join(body))
    print(counts)
    print("\n".join(bad) or "all quotes and current texts check out")
    sys.exit(1 if bad else 0)


def render(it):
    r = [f"## {it['id']} — {it['title']}\n", f"**Finding:** {it['verdict']} · **Confidence:** {it.get('confidence', '')}\n", f"**Rule:** {str(it['law']).strip()}\n"]
    for s in it.get("sources") or []:
        q = "\n".join("> " + x for x in str(s["quote"]).strip().splitlines())
        r.append(f"**Source:** [{s['title']}]({s['url']}) {s.get('locator', '')}\n\n{q}\n\n*Current because:* {s.get('currency', '')}\n")
    for e in it.get("edits") or []:
        r.append(f"`{e['path']}:{e.get('line')}`\n")
        d = ["- " + x for x in e["current"].rstrip("\n").splitlines()] + ["+ " + x for x in e["proposed"].rstrip("\n").splitlines()]
        r.append("````diff\n" + "\n".join(d) + "\n````\n")
    if it.get("knock_on"):
        k = it["knock_on"]
        r.append("**Also affects:** " + ("; ".join(map(str, k)) if isinstance(k, list) else str(k)) + "\n")
    if it.get("second_opinion"):
        r.append(f"**Second opinions:** {str(it['second_opinion']).strip()}\n")
    if it.get("fable"):
        r.append(f"**Fable:** {str(it['fable']).strip()}\n")
    if it.get("question"):
        r.append(f"**Question for you:** {it['question']}\n")
    r.append("- [ ] Approve  - [ ] Approve with changes  - [ ] Reject\n\nNotes:\n\n---\n")
    return "\n".join(r)


if __name__ == "__main__":
    main()
