#!/usr/bin/env python3
"""Validate that the ZA overlay ships inside each plugin and resolves from the plugin root.

Usage: validate-za-delivery.py
For each of the nine ZA plugins, checks that:
  - <plugin>/jurisdictions/za/statutes and <plugin>/jurisdictions/za/<plugin> are
    relative symlinks to the repo-root overlay directories (and nothing else is linked in);
  - the cold-start-interview SKILL.md resolves every overlay path from
    ${CLAUDE_PLUGIN_ROOT} and tells the writer to keep the overlay block;
  - the ZA practice-profile template carries the overlay block verbatim.

Exits 0 if everything passes, 1 if any check fails.
"""
import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ZA = REPO_ROOT / "jurisdictions" / "za"

PLUGINS = [
    "commercial-legal",
    "corporate-legal",
    "employment-legal",
    "ip-legal",
    "legal-clinic",
    "litigation-legal",
    "privacy-legal",
    "product-legal",
    "regulatory-legal",
]

OVERLAY_BLOCK = """JURISDICTION OVERLAY: When jurisdiction = ZA, after loading this configuration, read the router at
jurisdictions/za/<plugin>/router.md and load the topic overlays and statute files listed for
the active skill.

OVERLAY LOCATION: Paths starting with jurisdictions/za/ are relative to the installed plugin's root
directory (the directory that contains .claude-plugin/plugin.json, two levels above the active
skill's base directory). They are not relative to this file or to the working directory.

IF THE ROUTER CANNOT BE READ: STOP before substantive work and say: "The South African overlay could
not be loaded, so I can't apply South African law reliably. Reinstall or update this plugin." Do NOT
fall back to US defaults. If the router loads but does not list the active skill, say that this skill
has no South African overlay and tag every legal statement in the output [no ZA overlay - verify].

OVERLAY STATUS - DRAFT, UNDER VERIFICATION: A November 2026 audit found errors in the overlay,
including deadlines and forums. Tag every statement of law taken from the overlay
[ZA overlay draft - verify], and confirm every deadline, forum, threshold and section reference
against the official text before anyone relies on it."""

ROOT_VAR = "${CLAUDE_PLUGIN_ROOT}/"


def check_links(plugin: str, errors: list[str]) -> None:
    base = REPO_ROOT / plugin / "jurisdictions" / "za"
    expected = {"statutes", plugin}
    for name in sorted(expected):
        link = base / name
        target = ZA / name
        if not link.is_symlink():
            errors.append(f"{link.relative_to(REPO_ROOT)} is not a symlink")
            continue
        raw = os.readlink(link)
        if os.path.isabs(raw):
            errors.append(f"{link.relative_to(REPO_ROOT)} must be a relative link, got {raw}")
        if link.resolve() != target.resolve():
            errors.append(f"{link.relative_to(REPO_ROOT)} resolves to {link.resolve()}, expected {target}")
    if base.is_dir():
        extra = sorted(p.name for p in base.iterdir() if p.name not in expected)
        for name in extra:
            errors.append(f"{plugin}/jurisdictions/za/{name} must not be linked in (only {sorted(expected)})")


COPY_SENTENCE = (
    "Copy the template's JURISDICTION OVERLAY, OVERLAY LOCATION, "
    "IF THE ROUTER CANNOT BE READ and OVERLAY STATUS paragraphs"
)


def check_skill(plugin: str, errors: list[str]) -> None:
    path = REPO_ROOT / plugin / "skills" / "cold-start-interview" / "SKILL.md"
    rel = path.relative_to(REPO_ROOT)
    if not path.is_file():
        errors.append(f"{rel} not found")
        return
    text = path.read_text()
    needle = f"{ROOT_VAR}jurisdictions/za/{plugin}/practice-profile-template.md"
    if needle not in text:
        errors.append(f"{rel} missing literal {needle}")
    if "/../../../jurisdictions" in text:
        errors.append(f"{rel} still contains /../../../jurisdictions")
    if COPY_SENTENCE not in text:
        errors.append(f"{rel} missing the instruction to copy the overlay paragraphs: {COPY_SENTENCE!r}")
    # Occurrences inside the overlay block text (quoted) are allowed unprefixed.
    scan = text.replace(OVERLAY_BLOCK.replace("<plugin>", plugin), "")
    for lineno, line in enumerate(scan.splitlines(), 1):
        for m in re.finditer(r"jurisdictions/za/", line):
            if line[: m.start()].endswith(ROOT_VAR):
                continue
            errors.append(f"{rel}: unprefixed jurisdictions/za/ reference: {line.strip()[:120]}")
            break


def check_template(plugin: str, errors: list[str]) -> None:
    path = ZA / plugin / "practice-profile-template.md"
    rel = path.relative_to(REPO_ROOT)
    if not path.is_file():
        errors.append(f"{rel} not found")
        return
    if OVERLAY_BLOCK.replace("<plugin>", plugin) not in path.read_text():
        errors.append(f"{rel} does not contain the overlay block verbatim")


def main() -> int:
    rc = 0
    for plugin in PLUGINS:
        errors: list[str] = []
        check_links(plugin, errors)
        check_skill(plugin, errors)
        check_template(plugin, errors)
        if errors:
            rc = 1
            print(f"FAIL: [{plugin}] delivery errors", file=sys.stderr)
            for e in errors:
                print(f"  [{plugin}] {e}", file=sys.stderr)
        else:
            print(f"OK: [{plugin}] overlay links, skill paths and template block correct")
    return rc


if __name__ == "__main__":
    sys.exit(main())
