# COCO 2017 Road Vehicles Subset

A subset of [COCO 2017](https://cocodataset.org/) detection data containing only **vehicles that drive on roads**:
`car`, `motorcycle`, `bus`, `truck`.

Only images that contain at least one of these classes are included, and annotations are filtered to these classes only
(annotations for other classes, e.g. person, are removed).

## Counts

| Split | Images | Instances | car | motorcycle | bus | truck |
|---|---:|---:|---:|---:|---:|---:|
| train2017 | 18,175 | 68,634 | 43,867 (12,251 img) | 8,725 (3,502 img) | 6,069 (3,952 img) | 9,973 (6,127 img) |
| val2017 | 796 | 3,003 | 1,932 (535 img) | 371 (159 img) | 285 (189 img) | 415 (250 img) |

Total size is about 3.2 GB (images are the original COCO JPEGs, unmodified).

## Branches (each under 1 GB)

To keep every branch under 1 GB, the train images are split across separate branches with independent history:

| Branch | Contents | Size |
|---|---|---:|
| `main` | README, `data.yaml`, val2017 images, tools | ~0.14 GB |
| `labels` | COCO JSON annotations (`annotations/`) + YOLO labels (`labels/`), train + val, plus `data.yaml` | ~0.05 GB |
| `train-part1` | `images/train2017/` images 1–4,600 | ~0.83 GB |
| `train-part2` | `images/train2017/` images 4,601–9,200 | ~0.83 GB |
| `train-part3` | `images/train2017/` images 9,201–13,800 | ~0.83 GB |
| `train-part4` | `images/train2017/` images 13,801–18,175 | ~0.78 GB |

Shards are split by sorted file name. Get everything:

```bash
git clone --single-branch -b main https://github.com/p0ch1n/coco-road-vehicles
cd coco-road-vehicles
bash tools/fetch_labels.sh         # annotations/ + labels/
bash tools/fetch_train.sh          # all 4 parts -> images/train2017/
bash tools/fetch_train.sh 1 2      # or only some parts
```

`images/train2017/`, `annotations/` and `labels/` are git-ignored on `main`, so fetched files do not show up as changes.
Labels only: `git clone --depth 1 -b labels https://github.com/p0ch1n/coco-road-vehicles coco-labels`.
Or clone a single shard on its own: `git clone --depth 1 -b train-part1 https://github.com/p0ch1n/coco-road-vehicles part1`.

## Layout

```
images/val2017/*.jpg         # on main
images/train2017/*.jpg       # on train-part1..4 branches
annotations/instances_train2017.json   # COCO format, filtered (labels branch)
annotations/instances_val2017.json
labels/train2017/*.txt       labels/val2017/*.txt   # YOLO format (labels branch)
data.yaml                    # Ultralytics YOLO config
tools/build_subset.py        # script that produced annotations + labels
tools/fetch_train.sh         # pulls train image shards into images/train2017/
tools/fetch_labels.sh        # pulls annotations/ + labels/ from the labels branch
```

### COCO JSON
Same schema as the official `instances_*.json`. Original COCO category ids are kept:
`3 car`, `4 motorcycle`, `6 bus`, `8 truck`. `iscrowd` annotations are kept as in the original.

### YOLO labels
One `.txt` per image, `class cx cy w h` normalized to [0,1]. Class ids:
`0 car`, `1 motorcycle`, `2 bus`, `3 truck`. Crowd (`iscrowd=1`) boxes are omitted from YOLO labels.

```bash
yolo detect train data=data.yaml model=yolo11n.pt
```

## Not included
- `bicycle` (COCO id 2) is not included. To add it, add `2` to `KEEP` in `tools/build_subset.py` and re-run it on the official annotations (then download the extra images).
- `train` (rail) and `airplane`/`boat` are not road vehicles and are excluded.

## Rebuild
```bash
# official annotations: http://images.cocodataset.org/annotations/annotations_trainval2017.zip
python tools/build_subset.py <path/to/annotations_dir> <output_dir>
```

## License
- Annotations: © COCO Consortium, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode). This subset is a filtered version of the original annotations.
- Images: from Flickr; use must comply with the [Flickr Terms of Use](https://www.flickr.com/creativecommons/). Each image's original license is listed in the `licenses` / `images[].license` fields of the annotation JSON. COCO does not own the copyright of the images.

Citation:
> Lin et al., "Microsoft COCO: Common Objects in Context", ECCV 2014.
