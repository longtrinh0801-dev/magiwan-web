import json, numpy as np
from PIL import Image
L = json.load(open('labels.json')); out = {}
for k in L:
    im = Image.open(f'out_{k}.png').convert('RGB'); W, H = im.size
    a = np.asarray(im).astype(int); bg = a[5, 5]
    m = (np.abs(a - bg).sum(2) > 18)
    ys, xs = np.where(m); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    pad = 0.06; cw = (x1 - x0) * (1 + 2 * pad); ch = (y1 - y0) * (1 + 2 * pad)
    R = 1376 / 768
    if cw / ch < R: cw = ch * R
    else: ch = cw / R
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    bx0, by0 = cx - cw / 2, cy - ch / 2
    c = im.crop((int(bx0), int(by0), int(bx0 + cw), int(by0 + ch))).resize((1376, 768), Image.LANCZOS)
    c.save(f'final_{k}.png')
    out[k] = {n: [round(((px / 100 * W) - bx0) / cw * 100, 1), round(((py / 100 * H) - by0) / ch * 100, 1)] for n, (px, py) in L[k].items()}
json.dump(out, open('labels_final.json', 'w'), indent=1); print(out)
