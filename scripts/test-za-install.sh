#!/usr/bin/env bash
# Install the ZA plugins (each jurisdictions/za/*/router.md) from this checkout into a throwaway Claude config
# dir and assert the overlay is present and self-contained in the cache.
# Usage: bash scripts/test-za-install.sh [marketplace-source]
# The optional argument is a path or git URL (default: this repo).
# Exits 0 if all pass (or claude CLI is missing: SKIP), 1 if any fail.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$SCRIPT_DIR")"
SOURCE="${1:-$ROOT}"

if ! command -v claude >/dev/null 2>&1; then
    echo "SKIP: claude CLI not found, install test NOT run"
    exit 0
fi

PLUGINS=()
for r in "$ROOT"/jurisdictions/za/*/router.md; do
    [ -f "$r" ] && PLUGINS+=("$(basename "$(dirname "$r")")")
done
if [ "${#PLUGINS[@]}" -eq 0 ]; then
    echo "FAIL: no jurisdictions/za/*/router.md found"
    exit 1
fi
MARKET=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['name'])" "$ROOT/.claude-plugin/marketplace.json")

TMP="$(mktemp -d "${TMPDIR:-/tmp}/za-install.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
export CLAUDE_CONFIG_DIR="$TMP"

FAILS=()
fail() { FAILS+=("$1"); }

if ! claude plugin marketplace add "$SOURCE" >"$TMP/market.log" 2>&1; then
    cat "$TMP/market.log"
    echo "FAIL: could not add marketplace $SOURCE"
    exit 1
fi

for p in "${PLUGINS[@]}"; do
    if ! claude plugin install "$p@$MARKET" >"$TMP/install-$p.log" 2>&1; then
        cat "$TMP/install-$p.log"
        fail "$p: install failed"
    fi
done

for p in "${PLUGINS[@]}"; do
    dir=$(find "$TMP/plugins/cache" -mindepth 3 -maxdepth 3 -type d -path "*/$p/*" 2>/dev/null | head -1)
    if [ -z "$dir" ] || [ ! -f "$dir/.claude-plugin/plugin.json" ]; then
        fail "$p: cached plugin directory not found"
        continue
    fi
    za="$dir/jurisdictions/za"
    for f in "$za/$p/router.md" "$za/$p/practice-profile-template.md"; do
        [ -f "$f" ] && [ -r "$f" ] && [ ! -L "$f" ] || fail "$p: not a real readable file: ${f#$dir/}"
    done
    n_topics=$(find -L "$za/$p/topics" -type f -name '*.md' 2>/dev/null | wc -l | tr -d ' ')
    [ "$n_topics" -gt 0 ] || fail "$p: topics/ is empty or missing"
    src_n=$(find "$ROOT/jurisdictions/za/statutes" -maxdepth 1 -name '*.yaml' | wc -l | tr -d ' ')
    got_n=$(find "$za/statutes" -maxdepth 1 -type f -name '*.yaml' 2>/dev/null | wc -l | tr -d ' ')
    [ "$got_n" = "$src_n" ] || fail "$p: statutes has $got_n yaml files, source has $src_n"

    # No symlink in the cached jurisdictions tree may point outside the plugin.
    if [ -d "$dir/jurisdictions" ]; then
        realdir=$(cd "$dir" && pwd -P)
        while IFS= read -r l; do
            tgt=$(python3 -c "import os,sys; print(os.path.realpath(sys.argv[1]))" "$l")
            case "$tgt" in "$realdir"/*) ;; *) fail "$p: symlink escapes plugin: ${l#$dir/} -> $tgt" ;; esac
        done < <(find "$dir/jurisdictions" -type l)
    fi

    if find "$dir" -name evals -type d | grep -q .; then
        fail "$p: evals directory present in cache"
    fi

    # Every topic and statute named in the cached router resolves in the cache.
    refs=""
    [ -f "$za/$p/router.md" ] && refs=$(python3 -I - "$za/$p/router.md" <<'PY' 2>&1
import re, sys, yaml
m = re.search(r"```yaml\s*\n(.*?)```", open(sys.argv[1]).read(), re.DOTALL)
r = yaml.safe_load(m.group(1)) if m else {}
for skill, refs in (r or {}).items():
    for t in refs.get("topics", []):
        print(f"topics/{t}.md")
    for s in refs.get("statutes", []):
        print(f"../statutes/{s}.yaml")
PY
)
    if [ -z "$refs" ]; then
        fail "$p: could not read router references"
    else
        while IFS= read -r ref; do
            [ -f "$za/$p/$ref" ] || fail "$p: router reference does not resolve: $ref"
        done <<< "$refs"
    fi
done

echo "Installed ${#PLUGINS[@]} plugins from $SOURCE as @$MARKET"
if [ "${#FAILS[@]}" -gt 0 ]; then
    for f in "${FAILS[@]}"; do echo "  FAIL: $f"; done
    echo "${#FAILS[@]} assertion(s) failed"
    exit 1
fi
echo "OK: overlay present and self-contained in all ${#PLUGINS[@]} installed plugins"
