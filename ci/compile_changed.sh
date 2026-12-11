#!/usr/bin/env bash
set -u
mkdir -p /tmp/compiled
if [ "${GITHUB_EVENT_NAME:-}" = workflow_dispatch ]; then decks=$(find assets/topics -name main.tex | head -20 | xargs -n1 dirname);
else decks=$(git diff --name-only HEAD~1 HEAD -- 'assets/topics/**/*.tex' | sed -E 's#(assets/topics/[^/]+/[^/]+)/.*#\1#' | sort -u); fi
echo "decks: $decks"; fail=0
for d in $decks; do
  texdir="$d/tex"; [ -d "$texdir" ] || texdir="$d"
  for main in main.tex main-selfstudy.tex; do
    [ -f "$texdir/$main" ] || continue
    (cd "$texdir" && TEXINPUTS="$GITHUB_WORKSPACE/assets/tex-config//:$TEXINPUTS" latexmk -pdf -interaction=nonstopmode "$main" >/tmp/compiled/log.txt 2>&1) || { echo "FAIL $d $main"; tail -30 /tmp/compiled/log.txt; fail=1; }
    cp "$texdir"/*.pdf /tmp/compiled/ 2>/dev/null || true
  done
done
exit $fail
