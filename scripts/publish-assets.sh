#!/usr/bin/env bash
# Each generator owns a different set of filenames. Preserve the other generator's files.
set -euo pipefail
mkdir -p publish
if git ls-remote --exit-code --heads origin output > /dev/null; then
  git fetch --depth=1 origin output
  git archive FETCH_HEAD | tar -x -C publish
fi
cp dist/*.svg publish/
