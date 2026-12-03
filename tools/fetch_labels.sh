#!/usr/bin/env bash
# Fetch COCO JSON annotations + YOLO labels from the `labels` branch into annotations/ and labels/
# Usage (run in the repo root, after cloning main):  bash tools/fetch_labels.sh
set -euo pipefail
git fetch --depth 1 origin "labels:refs/remotes/origin/labels"
git archive origin/labels annotations labels | tar -x
echo "Done: $(ls labels/train2017 | wc -l) train + $(ls labels/val2017 | wc -l) val YOLO label files"
