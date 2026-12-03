import json, os, sys
SRC, OUT = sys.argv[1], sys.argv[2]
KEEP = [3, 4, 6, 8]  # car, motorcycle, bus, truck
YOLO = {c: i for i, c in enumerate(KEEP)}
stats = {}
for s in ['train2017', 'val2017']:
    d = json.load(open(f'{SRC}/instances_{s}.json'))
    anns = [a for a in d['annotations'] if a['category_id'] in KEEP]
    ids = {a['image_id'] for a in anns}
    imgs = [i for i in d['images'] if i['id'] in ids]
    cats = [c for c in d['categories'] if c['id'] in KEEP]
    os.makedirs(f'{OUT}/annotations', exist_ok=True)
    json.dump({'info': d['info'], 'licenses': d['licenses'], 'images': imgs, 'annotations': anns, 'categories': cats},
              open(f'{OUT}/annotations/instances_{s}.json', 'w'))
    os.makedirs(f'{OUT}/labels/{s}', exist_ok=True)
    byimg = {}
    for a in anns: byimg.setdefault(a['image_id'], []).append(a)
    for im in imgs:
        W, H = im['width'], im['height']
        lines = []
        for a in byimg[im['id']]:
            if a.get('iscrowd'): continue
            x, y, w, h = a['bbox']
            if w <= 0 or h <= 0: continue
            lines.append(f"{YOLO[a['category_id']]} {(x+w/2)/W:.6f} {(y+h/2)/H:.6f} {w/W:.6f} {h/H:.6f}")
        open(f"{OUT}/labels/{s}/{im['file_name'][:-4]}.txt", 'w').write('\n'.join(lines) + ('\n' if lines else ''))
    with open(f'{OUT}/../_{s}.list', 'w') as f:
        for im in imgs: f.write(im['file_name'] + '\n')
    per = {c['name']: [0, set()] for c in cats}
    name = {c['id']: c['name'] for c in cats}
    for a in anns: per[name[a['category_id']]][0] += 1; per[name[a['category_id']]][1].add(a['image_id'])
    stats[s] = {'images': len(imgs), 'annotations': len(anns), 'per_class': {k: {'instances': v[0], 'images': len(v[1])} for k, v in per.items()}}
json.dump(stats, open('{OUT}/../_stats.json', 'w'), indent=1)
print(json.dumps(stats, indent=1))
