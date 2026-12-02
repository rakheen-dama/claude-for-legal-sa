#!/usr/bin/env python3
"""Validate that the ZA overlay ships inside each plugin and resolves from the plugin root.

Usage: validate-za-delivery.py
For each ZA plugin (each jurisdictions/za/<plugin>/router.md), checks that:
  - <plugin>/jurisdictions/za/statutes and <plugin>/jurisdictions/za/<plugin> are
    relative symlinks to the repo-root overlay directories (and nothing else is linked in);
  - the cold-start-interview SKILL.md resolves every overlay path from
    ${CLAUDE_PLUGIN_ROOT} and tells the writer to keep the overlay block, in quick setup too;
  - the ZA practice-profile template carries the overlay block verbatim;
  - plugin.json has a higher version than the merge base with origin/main (or main) when
    the plugin, its overlay or the shared statutes changed. Prints SKIP if there is no base.

Exits 0 if everything passes, 1 if any check fails.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ZA = REPO_ROOT / "jurisdictions" / "za"

PLUGINS = sorted(p.parent.name for p in ZA.glob("*/router.md"))

OVERLAY_BLOCK = """JURISDICTION OVERLAY: When jurisdiction = ZA, after loading this configuration, read the router at
jurisdictions/za/<plugin>/router.md and load the topic overlays and statute files listed for
the active skill. If the active skill runs another skill, use that skill's router entry for its part.

OVERLAY LOCATION: Paths starting with jurisdictions/za/ are relative to the installed plugin's root
directory (the directory that contains .claude-plugin/plugin.json, two levels above the active
skill's base directory). If no skill is active (a plugin agent or an ad-hoc question), the root is this
plugin's installPath in ~/.claude/plugins/installed_plugins.json. These paths are not relative to this
file or to the working directory.

IF THE ROUTER CANNOT BE READ: STOP before substantive work and say: "The South African overlay could
not be loaded, so I can't apply South African law reliably. Reinstall or update this plugin." Do NOT
fall back to US defaults. If the router loads but does not list the active skill or agent, say that it
has no South African overlay and tag every legal statement in the output [no ZA overlay - verify]. For
an ad-hoc question, load the topics that fit the question.

OVERLAY STATUS - DRAFT, UNDER VERIFICATION: A November 2026 audit found errors in the overlay,
including deadlines and forums. Tag every statement of law taken from the overlay
[ZA overlay draft - verify], and confirm every deadline, forum, threshold, rate and section reference
against the official text, for the relevant date, before anyone relies on it. Markers inside the overlay
such as "[Gazette - confirmed]" (with any dash) and last_confirmed dates are not proof of verification.
Statute files keep superseded values as closed entries (effective_until set) for questions about
earlier dates. Apply only the entry whose effective_from and effective_until cover the date that
matters (today, unless the facts turn on an earlier date). A closed entry is history, not a competing
or uncertain current rule."""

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
    "IF THE ROUTER CANNOT BE READ and OVERLAY STATUS paragraphs "
    "into the written profile unchanged."
)

QUICK_START_SENTENCE = (
    "If the primary jurisdiction is South Africa, use the ZA template and copy "
    "its overlay paragraphs whether this is a quick or full setup."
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
    copies = text.count(COPY_SENTENCE)
    if copies != 1:
        errors.append(f"{rel} must contain the copy instruction exactly once, found {copies}: {COPY_SENTENCE!r}")
    quick = [ln for ln in text.splitlines() if ln.startswith("**Quick start path:**")]
    if not any(QUICK_START_SENTENCE in ln for ln in quick):
        errors.append(f"{rel} Quick start path missing: {QUICK_START_SENTENCE!r}")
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


def git(*args: str) -> str | None:
    """Run git in the repo. Returns stdout, or None if the command fails."""
    try:
        r = subprocess.run(["git", *args], cwd=REPO_ROOT, capture_output=True, text=True)
    except FileNotFoundError:
        return None
    return r.stdout if r.returncode == 0 else None


def version_base() -> str | None:
    """Commit to compare versions against: the merge base with origin/main, else main."""
    for ref in ("origin/main", "main"):
        base = git("merge-base", "HEAD", ref)
        if base:
            return base.strip()
    return None


def parse_version(manifest: str) -> tuple[int, ...]:
    return tuple(int(n) for n in json.loads(manifest)["version"].split("."))


def check_version(plugin: str, base: str, errors: list[str]) -> None:
    """Installs only update when the version changes, so shipped changes need a bump."""
    paths = [f"{plugin}/", f"jurisdictions/za/{plugin}/", "jurisdictions/za/statutes/"]
    changed = git("diff", "--name-only", base, "--", *paths)
    untracked = git("ls-files", "--others", "--exclude-standard", "--", *paths)
    if changed is None or untracked is None:
        errors.append(f"could not compare the working tree with {base[:7]}")
        return
    if not (changed or untracked):
        return
    manifest = f"{plugin}/.claude-plugin/plugin.json"
    old_text = git("show", f"{base}:{manifest}")
    if old_text is None:
        return  # new plugin, nothing installed to update
    try:
        old = parse_version(old_text)
        new = parse_version((REPO_ROOT / manifest).read_text())
    except (OSError, KeyError, ValueError, AttributeError) as e:
        errors.append(f"{manifest}: cannot read a numeric version: {e}")
        return
    if new <= old:
        errors.append(
            f"{manifest}: shipped files changed since {base[:7]} but version "
            f"{'.'.join(map(str, new))} is not greater than {'.'.join(map(str, old))}"
        )


def main() -> int:
    if not PLUGINS:
        print("FAIL: no jurisdictions/za/*/router.md found", file=sys.stderr)
        return 1
    rc = 0
    base = version_base()
    if base is None:
        print("SKIP: version check")
    for plugin in PLUGINS:
        errors: list[str] = []
        check_links(plugin, errors)
        check_skill(plugin, errors)
        check_template(plugin, errors)
        if base is not None:
            check_version(plugin, base, errors)
        if errors:
            rc = 1
            print(f"FAIL: [{plugin}] delivery errors", file=sys.stderr)
            for e in errors:
                print(f"  [{plugin}] {e}", file=sys.stderr)
        else:
            print(f"OK: [{plugin}] overlay links, skill paths, template block and version correct")
    return rc


if __name__ == "__main__":
    sys.exit(main())
