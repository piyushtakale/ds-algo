#!/usr/bin/env bash
# Compile each Solution.java in its own folder (default package, one public top-level class per file).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
count=0
fail=0
for dir in */; do
  [[ "$dir" == "_support/" ]] && continue
  file="${dir}Solution.java"
  [[ -f "$file" ]] || continue
  if javac "$file" 2>/dev/null; then
    count=$((count + 1))
  else
    echo "FAILED: $file" >&2
    javac "$file" >&2 || true
    fail=$((fail + 1))
  fi
done
echo "Compiled $count solutions."
if ((fail > 0)); then
  exit 1
fi