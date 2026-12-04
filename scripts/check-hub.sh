#!/usr/bin/env bash
# Kiểm hub: số ADR không trùng và liên tục; link tương đối trong markdown trỏ tới file có thật.
set -euo pipefail
cd "$(dirname "$0")/.."
fail=0

# 1. ADR đánh số NNNN-*.md, không trùng, liên tục từ 0001
prev=0
for f in $(ls adr | grep -E '^[0-9]{4}-.*\.md$' | sort); do
  n=$((10#${f:0:4}))
  if [ "$n" -ne $((prev + 1)) ]; then
    echo "ADR numbering: expected $((prev + 1)), got $n ($f)"; fail=1
  fi
  prev=$n
done

# 2. link tương đối [text](path) phải tồn tại
while IFS= read -r md; do
  dir=$(dirname "$md")
  { grep -oE '\]\(([^)#]+)(#[^)]*)?\)' "$md" || true; } | sed -E 's/^\]\(([^)#]+).*/\1/' | while IFS= read -r link; do
    case "$link" in http*|mailto:*) continue ;; esac
    [ -e "$dir/$link" ] || { echo "Broken link in $md: $link"; echo x > /tmp/hubfail; }
  done
done < <(git ls-files '*.md')
[ -e /tmp/hubfail ] && { rm -f /tmp/hubfail; fail=1; }

[ "$fail" -eq 0 ] && echo "hub ok"
exit "$fail"
