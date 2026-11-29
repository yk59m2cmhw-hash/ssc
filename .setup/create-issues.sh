#!/usr/bin/env bash
# Usage: REPO=yk59m2cmhw-hash/ssc ./create-issues.sh
set -e
for n in 1 2 3 4; do gh label create agent-$n --repo "$REPO" --force; done
while IFS=$'\t' read -r label title body; do
  gh issue create --repo "$REPO" --label "$label" --title "$title" --body "$body"
done < "$(dirname "$0")/issues.tsv"
