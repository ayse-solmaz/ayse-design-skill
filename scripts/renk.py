"""Bir görselden 5 ana rengi çıkarır (alan ve canlılığa göre). numpy, opencv-python ve Pillow ister.
   python scripts/renk.py görsel.png [başka.jpg …]      hex kodlarını yazar
   python scripts/renk.py --ekle 211 görsel.png         assets/renkler.json'a o numarayla ekler (sonra scripts/dokuman.py)"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

J = Path(__file__).resolve().parent.parent / 'assets' / 'renkler.json'


def cikar(yol):
    im = Image.open(yol).convert('RGBA')
    im = Image.alpha_composite(Image.new('RGBA', im.size, 'white'), im).convert('RGB')
    im.thumbnail((220, 220), Image.BOX)
    L = cv2.cvtColor((np.asarray(im, np.float32).reshape(-1, 1, 3) / 255), cv2.COLOR_RGB2LAB).reshape(-1, 3)
    cv2.setRNGSeed(3)
    _, e, c = cv2.kmeans(L, min(14, len(L)), None, (3, 40, .2), 4, cv2.KMEANS_PP_CENTERS)
    a = np.bincount(e.ravel(), minlength=len(c)) / len(L)
    B = []  # birbirine yakın tonlar tek renk sayılır
    for i in np.argsort(-a):
        for b in B:
            if np.linalg.norm(b[0] - c[i]) < 11:
                b[0] = (b[0] * b[1] + c[i] * a[i]) / (b[1] + a[i]); b[1] += a[i]
                break
        else:
            B.append([c[i].copy(), a[i]])
    puan = lambda b: b[1] ** .55 * (1 + np.hypot(b[0][1], b[0][2]) / 38) * (1 if b[1] > .006 else .2)
    S = [max(B, key=lambda b: b[1])]
    while len(S) < min(5, len(B)):
        S.append(max((b for b in B if not any(b is s for s in S)), key=lambda b: puan(b) * min(1, min(np.linalg.norm(b[0] - s[0]) for s in S) / 30)))
    S.sort(key=lambda b: -b[1])
    R = cv2.cvtColor(np.array([b[0] for b in S], np.float32).reshape(-1, 1, 3), cv2.COLOR_LAB2RGB).reshape(-1, 3)
    return ['#%02x%02x%02x' % tuple(int(v) for v in np.clip(np.round(r * 255), 0, 255)) for r in R]


if __name__ == '__main__':
    p = sys.argv[1:]
    if p[:1] == ['--ekle'] and len(p) == 3:
        d = json.loads(J.read_text('utf-8')); d[p[1]] = cikar(p[2])
        J.write_text('{\n' + ',\n'.join(f'"{k}": {json.dumps(d[k])}' for k in sorted(d, key=int)) + '\n}\n', 'utf-8'); print(p[1], *d[p[1]])
    elif p:
        for y in p:
            print(Path(y).name, *cikar(y))
    else:
        print(__doc__)
