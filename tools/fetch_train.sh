#!/usr/bin/env bash
# Fetch train2017 image shards from the train-part* branches into images/train2017/
# Usage (run in the repo root, after cloning main):  bash tools/fetch_train.sh [1 2 3 4]
set -euo pipefail
parts=("${@:-1 2 3 4}")
for p in ${parts[@]}; do
  b="train-part$p"
  echo "Fetching $b ..."
  git fetch --depth 1 origin "$b:refs/remotes/origin/$b"
  git archive "origin/$b" images/train2017 | tar -x
done
echo "Done: $(ls images/train2017 | wc -l) train images"
