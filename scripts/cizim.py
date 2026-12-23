#!/usr/bin/env python3
"""ayse-design çizim seti. assets/web/cizimler.svg dosyasını üretir ve aynı seti assets/katalog.html içine gömer.

Kullanım:  python scripts/cizim.py
Yeni çizim: aşağıdaki yardımcılarla ekle (egri, serit, yildiz, parilti, halka), SEMBOL sözlüğüne yaz, yeniden çalıştır.
Kurallar ve nedenleri: references/cizim-dili.md
"""
import math
import random
import re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
cos, sin, rad, pi = math.cos, math.sin, math.radians, math.pi


# ---------------------------------------------------------------- yardımcılar
def s(v):
    t = f'{v:.1f}'.rstrip('0').rstrip('.')
    return '0' if t in ('-0', '') else t


def egri(x, y, yon, boy, k0, k1, n=26):
    """Yönü ve kıvrımı yavaş değişen çizgi. Başladığı yere hep teğettir, bu yüzden daldan kopuk durmaz.
    yon: derece (0 sağ, 90 aşağı). k0→k1: birim başına dönüş (derece). k1 büyükse ucu sarmal olur."""
    P, th, ds = [(x, y)], rad(yon), boy / n
    for i in range(n):
        th += rad(k0 + (k1 - k0) * (i + .5) / n) * ds
        x += cos(th) * ds
        y += sin(th) * ds
        P.append((x, y))
    return P


def yon_at(P, i):
    a, b = P[max(i - 1, 0)], P[min(i + 1, len(P) - 1)]
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def oturt(P, x0, y0, x1, y1, don=0):
    """Çizgiyi döndürüp verilen kutuya, oranını bozmadan yerleştirir. Böylece ucu çerçeveden taşmaz."""
    a = rad(don)
    P = [(x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)) for x, y in P]
    ax, bx, ay, by = min(q[0] for q in P), max(q[0] for q in P), min(q[1] for q in P), max(q[1] for q in P)
    k = min((x1 - x0) / (bx - ax or 1), (y1 - y0) / (by - ay or 1))
    ox, oy = (x0 + x1 - k * (ax + bx)) / 2, (y0 + y1 - k * (ay + by)) / 2
    return [(x * k + ox, y * k + oy) for x, y in P]


def bez(*C, n=10):
    """Ardışık kübik eğriler: (uç, kol, kol, uç, kol, kol, uç...)."""
    P = [C[0]]
    for i in range(0, len(C) - 1, 3):
        a, b, c, d = C[i:i + 4]
        for j in range(1, n + 1):
            t = j / n
            u = 1 - t
            P.append(tuple(u**3 * a[q] + 3 * u * u * t * b[q] + 3 * u * t * t * c[q] + t**3 * d[q] for q in (0, 1)))
    return P


def _en(W, t):
    if callable(W):
        return W(t)
    q = t * (len(W) - 1)
    i = min(int(q), len(W) - 2)
    f = q - i
    f = f * f * (3 - 2 * f)
    return W[i] * (1 - f) + W[i + 1] * f


def yumusak(P):
    """Kapalı çokgeni yumuşak yola çevirir. Yön hep aynı: üst üste binen parçalar delik açmaz."""
    if sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P))) < 0:
        P = P[::-1]
    m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    q = m(P[-1], P[0])
    d = f'M{s(q[0])} {s(q[1])}'
    for i in range(len(P)):
        e = m(P[i], P[(i + 1) % len(P)])
        d += f'Q{s(P[i][0])} {s(P[i][1])} {s(e[0])} {s(e[1])}'
    return d + 'Z'


def serit(P, W):
    """Orta çizgiyi kalınlığı değişen şeride çevirir. W: genişlik listesi, ör. [0, 5, 0] iki ucu sivri."""
    L, R = [], []
    for i, (x, y) in enumerate(P):
        a = rad(yon_at(P, i))
        w = _en(W, i / (len(P) - 1)) / 2
        L.append((x - sin(a) * w, y + cos(a) * w))
        R.append((x + sin(a) * w, y - cos(a) * w))
    return yumusak(L + R[::-1])


def yildiz(cx, cy, R, r=None, n=5, don=0):
    r = r or R * .42
    P = [(cx + (R if i % 2 == 0 else r) * sin(rad(don) + i * pi / n), cy - (R if i % 2 == 0 else r) * cos(rad(don) + i * pi / n)) for i in range(2 * n)]
    return 'M' + 'L'.join(f'{s(x)} {s(y)}' for x, y in P) + 'Z'


def parilti(cx, cy, dik, yan=None, bel=.1):
    """Dört köşeli iğne parıltı: kolları içe kıvrık, ucu sivri. dik > yan olursa uzun parıltı."""
    yan = yan or dik
    b = min(dik, yan) * bel
    U = [(0, -dik), (yan, 0), (0, dik), (-yan, 0)]
    B = [(b, -b), (b, b), (-b, b), (-b, -b)]
    d = f'M{s(cx)} {s(cy - dik)}'
    for i in range(4):
        x, y = U[(i + 1) % 4]
        d += f'Q{s(cx + B[i][0])} {s(cy + B[i][1])} {s(cx + x)} {s(cy + y)}'
    return d + 'Z'


def daire(cx, cy, r):
    return f'M{s(cx - r)} {s(cy)}a{s(r)} {s(r)} 0 1 1 {s(2 * r)} 0a{s(r)} {s(r)} 0 1 1 {s(-2 * r)} 0Z'


def elips_n(cx, cy, rx, ry, don, a):
    x, y, d = rx * cos(rad(a)), ry * sin(rad(a)), rad(don)
    return cx + x * cos(d) - y * sin(d), cy + x * sin(d) + y * cos(d)


def halka(cx, cy, rx, ry, don=0, ince=1, kalin=6, yer=90):
    """Yörünge halkası: bir yanı ince, karşısı kalın. yer: kalın yanın açısı."""
    P = [elips_n(cx, cy, rx, ry, don, a) for a in range(0, 361, 9)]
    return serit(P, lambda t: ince + (kalin - ince) * (.5 + .5 * cos(rad(t * 360 - yer))) ** 2)


def hilal(cx, cy, R, r, dx, dy):
    """İki dairenin farkı: uçları sivri hilal. (dx, dy) iç dairenin kayması, hilalin ağzı o yöne bakar."""
    d = math.hypot(dx, dy)
    a = (R * R - r * r + d * d) / (2 * d)
    h = math.sqrt(R * R - a * a)
    ux, uy = dx / d, dy / d
    A = (cx + a * ux - h * uy, cy + a * uy + h * ux)
    B = (cx + a * ux + h * uy, cy + a * uy - h * ux)
    return f'M{s(A[0])} {s(A[1])}A{s(R)} {s(R)} 0 1 1 {s(B[0])} {s(B[1])}A{s(r)} {s(r)} 0 1 0 {s(A[0])} {s(A[1])}Z'


def p(d, **k):
    return f'<path d="{d}"' + ''.join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()) + '/>'


def cz(d, w=1.6, **k):
    return p(d, fill='none', stroke='currentColor', stroke_width=w, stroke_linecap='round', stroke_linejoin='round', **k)


def nokta(cx, cy, r):
    return f'<circle cx="{s(cx)}" cy="{s(cy)}" r="{s(r)}"/>'


def cember(cx, cy, r, w=1.4):
    return f'<circle cx="{s(cx)}" cy="{s(cy)}" r="{s(r)}" fill="none" stroke="currentColor" stroke-width="{w}"/>'


KUM = 'url(#ink-asagi)'    # üstte yoğun, altta seyrek
KUM_Y = 'url(#ink-yana)'   # solda yoğun, sağda seyrek
KUM_O = 'url(#ink-orta)'   # her yerde orta


# ---------------------------------------------------------------- 28 damga çizimler
def govde(*uzuv):
    return p(''.join(serit(bez(*c), w) for c, w in uzuv), fill=KUM)


def yuruyen():
    return govde(
        (((60, 38), (60, 58), (58, 74), (60, 98)), [8, 25, 23, 21, 16]),
        (((57, 82), (54, 104), (52, 116), (43, 127), (37, 134), (33, 139), (30, 146)), [8, 16, 13, 9, 7, 6]),
        (((29, 143), (33, 149), (38, 151), (46, 151)), [6, 6, 2]),
        (((63, 82), (69, 106), (74, 122), (77, 147)), [8, 16, 13, 9, 7]),
        (((76, 146), (80, 150), (87, 151), (96, 149)), [7, 6, 2]),
        (((58, 53), (42, 58), (33, 76), (35, 98)), [8, 12, 9, 7, 2]),
        (((62, 53), (80, 58), (92, 72), (102, 83)), [8, 12, 9, 7, 2]),
    ) + p(yildiz(60, 27, 25, 10.5, don=6))


def dansci():
    return govde(
        (((67, 36), (64, 58), (55, 74), (58, 98)), [9, 25, 21, 19, 14]),
        (((58, 84), (46, 104), (30, 102), (22, 118), (18, 126), (14, 134), (6, 141)), [8, 17, 14, 11, 8, 2]),
        (((58, 86), (72, 100), (88, 106), (96, 124), (100, 133), (107, 140), (118, 141)), [8, 17, 14, 11, 7, 2]),
        (((64, 56), (46, 54), (28, 42), (21, 18)), [8, 13, 10, 7, 2]),
        (((66, 57), (86, 66), (104, 60), (114, 40)), [8, 13, 10, 7, 2]),
    ) + p(yildiz(69, 28, 25, 10.8, don=10)) + p(parilti(20, 5, 9, 6)) + nokta(34, 14, 1.8) + nokta(106, 24, 1.6)


def tutan():
    ip = egri(98, 53, -62, 38, 1.4, -1.6, 14)
    ux, uy = ip[-1]
    return govde(
        (((55, 56), (54, 79), (46, 92), (45, 116)), [9, 24, 20, 18, 13]),
        (((46, 100), (38, 118), (26, 124), (22, 141), (20, 148), (15, 153), (7, 155)), [8, 15, 12, 10, 7, 2]),
        (((46, 100), (52, 120), (44, 132), (50, 147), (53, 153), (58, 156), (66, 155)), [8, 15, 12, 10, 7, 2]),
        (((52, 77), (34, 80), (24, 94), (10, 98)), [8, 12, 9, 6, 2]),
        (((53, 78), (72, 80), (86, 70), (99, 52)), [8, 12, 10, 7, 4]),
    ) + p(yildiz(56, 50, 23, 9.8, don=8)) + cz('M' + 'L'.join(f'{s(x)} {s(y)}' for x, y in ip), 1.5) \
        + p(yildiz(ux + 3, uy - 13, 17, 7, don=12)) + nokta(84, 26, 1.7) + nokta(76, 14, 1.2)


def ikili():
    """Aralarında yıldızlı ip tutan iki figür."""
    ip = bez((74, 62), (100, 88), (150, 88), (176, 62), n=24)
    a = govde(
        (((42, 34), (42, 58), (40, 74), (41, 96)), [9, 24, 21, 19, 13]),
        (((40, 80), (32, 104), (24, 118), (10, 136)), [8, 15, 11, 8, 2]),
        (((41, 80), (54, 104), (50, 120), (60, 142)), [8, 15, 11, 8, 2]),
        (((40, 55), (24, 58), (16, 74), (3, 76)), [8, 11, 9, 6, 2]),
        (((43, 56), (58, 50), (68, 54), (77, 64)), [8, 11, 9, 6, 3]),
    ) + p(yildiz(42, 28, 23, 10.2, don=-6))
    b = govde(
        (((208, 34), (208, 58), (210, 74), (209, 96)), [9, 24, 21, 19, 13]),
        (((210, 80), (218, 104), (226, 118), (240, 136)), [8, 15, 11, 8, 2]),
        (((209, 80), (196, 104), (200, 120), (190, 142)), [8, 15, 11, 8, 2]),
        (((210, 55), (226, 58), (234, 74), (247, 76)), [8, 11, 9, 6, 2]),
        (((207, 56), (192, 50), (182, 54), (173, 64)), [8, 11, 9, 6, 3]),
    ) + p(yildiz(208, 28, 23, 10.2, don=6))
    y = ''.join(p(yildiz(ip[i][0], ip[i][1] + 5, R, don=d), **({} if k % 2 else {'fill': KUM_O})) for k, (i, R, d) in enumerate([(5, 8, -14), (12, 11, 6), (19, 8, 16)]))
    return a + b + cz('M' + 'L'.join(f'{s(x)} {s(y_)}' for x, y_ in ip), 1.5) + y


def galaksi():
    random.seed(4)
    d = ''
    for k in range(5):
        P = []
        for i in range(27):
            t = i / 26
            r, a = 9 + 35 * t ** .9, rad(k * 72 + 235 * t)
            P.append((50 + r * cos(a), 50 + r * sin(a)))
        d += serit(P, [1, 4.6, 5.4, 4, .8])
    n = ''.join(nokta(50 + R * cos(a), 50 + R * sin(a), random.choice([.7, 1, 1.4])) for a, R in ((rad(i * 13.8 + random.uniform(-4, 4)), random.uniform(47, 52)) for i in range(26)))
    return p(d, fill=KUM_O) + n + p(yildiz(50, 50, 7.5, 3.2, don=8))


def kuyruklu():
    """Tek gövde: kuyruk yıldızın içinden başlar, ucu incelir ve seyrelir."""
    k = serit(bez((34, 52), (80, 46), (130, 42), (194, 20), n=18), [30, 20, 12, 6, 0])
    c = serit(bez((40, 66), (80, 66), (112, 62), (150, 52), n=14), [0, 4, 2.4, 0])
    return p(k, fill=KUM_Y) + p(c, fill=KUM_Y) + p(yildiz(36, 52, 32, 13.4, don=15)) + p(parilti(172, 62, 8, 6)) + nokta(156, 72, 1.8)


def pusula():
    """Sekiz köşeli yıldız: her kolun bir yanı dolu, bir yanı kumlu."""
    R = [48 if i % 4 == 0 else (28 if i % 2 == 0 else 11.5) for i in range(16)]
    P = [(50 + R[i] * cos(rad(i * 22.5 - 90)), 50 + R[i] * sin(rad(i * 22.5 - 90))) for i in range(16)]
    T = lambda a, b: f'M50 50L{s(a[0])} {s(a[1])}L{s(b[0])} {s(b[1])}Z'
    dolu = ''.join(T(P[i], P[(i + 1) % 16]) for i in range(0, 16, 2))
    kum = ''.join(T(P[i - 1], P[i]) for i in range(0, 16, 2))
    return p(kum, fill=KUM_O) + p(dolu)


def hale():
    return p(yildiz(50, 51, 27, 11.4)) + ''.join(nokta(50 + 44 * cos(rad(i * 20)), 50 + 44 * sin(rad(i * 20)), 2.3 if i % 2 else 1.3) for i in range(18))


def ay_yildiz():
    return p('M66 10A42 42 0 1 0 90 72A35 35 0 1 1 66 10Z', fill='url(#ink-ay)') + p(yildiz(74, 42, 15, 6.2, don=10)) + nokta(92, 26, 1.8) + nokta(60, 62, 1.6)


def su_halkasi():
    """Suya değen yıldız: halkaların önü kalın, arkası ince."""
    h = ''.join(p(halka(50, 76, rx, rx * .27, 0, .5, w, 90), fill=KUM_O if i else 'currentColor') for i, (rx, w) in enumerate([(17, 3.2), (31, 3), (46, 2.6)]))
    return h + p(yildiz(50, 38, 31, 13)) + nokta(20, 40, 1.8) + nokta(80, 24, 2) + nokta(86, 44, 1.3)


def kemer_gece():
    """Kemer içinde gece: gök dolu, tepeler kumlu, yol ve ay boş bırakılmış."""
    gok = 'M14 58V46A36 36 0 0 1 86 46V63C72 56 62 64 48 58C36 53 26 52 14 58Z'
    ay = 'M56 22A13 13 0 1 0 67 39A11 11 0 1 1 56 22Z'
    tepe = 'M14 62C26 56 36 57 48 62C62 68 72 60 86 67V92Q86 96 82 96H64C50 88 74 82 60 75C54 72 50 74 48 78C46 84 30 84 40 96H18Q14 96 14 92Z'
    return p(gok + ay + yildiz(33, 34, 5.5) + parilti(73, 30, 5, 3.6), fill_rule='evenodd') + p(tepe, fill=KUM)


def bulut(x, y, o=1):
    return ''.join(daire(x + a * o, y + b * o, r * o) for a, b, r in ((0, 0, 9), (11, -4, 10.5), (22, 0, 8.5), (11, 4, 7)))


def gokkusagi():
    def yay(R, w):
        P = [(60 + R * cos(rad(a)), 66 + R * sin(rad(a))) for a in range(180, 361, 9)]
        return serit(P, [w, w])
    return p(yay(45, 7)) + p(yay(35, 6), fill=KUM_O) + p(yay(26, 5)) + p(bulut(8, 70) + bulut(82, 70), fill=KUM) + p(yildiz(60, 58, 9, 3.8, don=8))


def lale():
    sap = serit(bez((42, 96), (42, 76), (36, 58), (32, 38)), [3, 2.6, 2]) + serit(bez((58, 96), (58, 80), (66, 66), (70, 52)), [3, 2.6, 2])
    yap = serit(bez((41, 92), (28, 84), (20, 72), (18, 54)), [1, 11, 8, 0]) + serit(bez((44, 92), (52, 84), (54, 72), (51, 60)), [1, 7, 5, 0]) + serit(bez((60, 92), (74, 88), (84, 80), (88, 66)), [1, 10, 7, 0])
    return p(sap) + p(yap, fill=KUM) + p(yildiz(31, 26, 19, 8, don=-8)) + p(yildiz(71, 42, 16, 6.8, don=10), fill=KUM_O)


def dizi():
    ip = bez((4, 30), (40, 60), (60, 6), (100, 30), (140, 54), (160, 4), (212, 26), n=16)
    y = ''.join(p(yildiz(ip[i][0], ip[i][1], R, don=d), **({'fill': KUM_O} if k % 2 else {})) for k, (i, R, d) in enumerate([(5, 12, -10), (12, 9, 14), (20, 14, 4), (27, 9, -16)]))
    uc = egri(212, 26, yon_at(ip, len(ip) - 1), 34, 2, 26, 20)
    return cz('M' + 'L'.join(f'{s(a)} {s(b)}' for a, b in ip + uc[1:]), 1.6) + y


# ---------------------------------------------------------------- 33 parıltı şekilleri
def yuvarlak_yildiz(cx, cy, R, don=0, kose=.16):
    k = R * kose
    return f'<path d="{yildiz(cx, cy, R - k, (R - k) * .5, don=don)}" stroke="currentColor" stroke-width="{s(2 * k)}" stroke-linejoin="round"/>'


def yorunge():
    """Halka yıldızın arkasından geçip önünden döner; gezegenler tam halkanın üstünde."""
    q = (50, 50, 47, 13, -20)
    on = [elips_n(*q, a) for a in range(6, 175, 6)]
    yol = 'M' + 'L'.join(f'{s(x)} {s(y)}' for x, y in on)
    arka = [elips_n(*q, a) for a in range(174, 367, 6)]
    maske = f'<mask id="m-yor"><rect width="100" height="100" fill="#fff"/><path d="{yol}" fill="none" stroke="#000" stroke-width="9.5"/></mask>'
    maske2 = f'<mask id="m-yor2"><rect width="100" height="100" fill="#fff"/><path d="{yildiz(50, 50, 30, 14)}" stroke="#000" stroke-width="8" stroke-linejoin="round"/></mask>'
    g1, g2 = elips_n(*q, 200), elips_n(*q, 342)
    return maske + maske2 + f'<g mask="url(#m-yor2)">{p(serit(arka, [3, 1.4, 1.2, 1.4, 3]))}</g><g mask="url(#m-yor)">{yuvarlak_yildiz(50, 50, 32)}</g>' \
        + p(serit(on, [3, 5, 3])) + nokta(*g1, 4) + nokta(*g2, 3)


def kuyruk2():
    k = serit(bez((29, 69), (42, 44), (62, 24), (99, 14), n=16), [22, 21, 13, 6, 0])
    return p(k) + yuvarlak_yildiz(29, 69, 28, 33)


def kivrimlar():
    return p(serit(bez((3, 66), (24, 34), (62, 22), (97, 30), n=16), [0, 9, 8, 0])) + p(serit(bez((16, 82), (38, 58), (66, 50), (88, 54), n=16), [0, 6, 5, 0]))


def cift_hilal():
    return p(hilal(47, 50, 45, 40, 9, -7)) + p(hilal(52, 48, 29, 25.5, 8, -6)) + p(parilti(66, 42, 15, 10)) + nokta(82, 66, 2)


def dalga_halka():
    return ''.join(p(halka(50, 72 - (3.4 + i * 4.8), 8 + i * 9.6, 3.4 + i * 4.8, 0, 1.5, 1.5)) for i in range(5)) + p(parilti(50, 16, 13, 9))


def kure():
    h = halka(50, 50, 46, 24, 0, 3.4, 3.4)
    d = ''.join(p(halka(50, 50, rx, 24, 0, 2, 2)) for rx in (30, 13))
    return p(h) + d + cz('M4 50H96M50 26V74', 2)


def dama():
    d = ''
    for r in range(4):
        for c in range(6):
            if (r + c) % 2 == 0:
                x, y = 24 + c * 12 - r * 6, 24 + r * 13
                d += f'M{s(x)} {s(y)}h12l-6 13h-12Z'
    return p(d)


def isinlar():
    d = ''
    for i in range(12):
        a, r = rad(i * 30), 46 if i % 2 == 0 else 36
        d += serit([(50 + q * cos(a), 50 + q * sin(a)) for q in (20, (20 + r) / 2, r)], [0, 4.4 if i % 2 == 0 else 3, 0])
    return p(d) + nokta(50, 50, 5)


def firildak():
    d = ''
    for i in range(8):
        P = [(50 + r * cos(rad(i * 45 + r * 1.5)), 50 + r * sin(rad(i * 45 + r * 1.5))) for r in range(10, 47, 4)]
        d += serit(P, [3, 11, 0])
    return p(d) + p(daire(50, 50, 12))


def atom():
    return ''.join(p(halka(50, 50, 45, 15, a, 1.2, 3.6, 60)) for a in (0, 60, 120)) + p(yildiz(50, 50, 9.5, 4.2))


def nisan():
    return p(parilti(50, 50, 30, 30, .12)) + cz('M50 2V98M2 50H98', 1.5) + cember(50, 50, 21, 1.8)


def diyez():
    c = ''.join(p(parilti(x, y, 17, 17, .12)) for x, y in ((36, 36), (64, 36), (36, 64), (64, 64)))
    return c + cz('M36 6V94M64 6V94M6 36H94M6 64H94', 1.3)


def cift_parilti():
    return p(parilti(38, 56, 42, 25)) + p(parilti(68, 42, 38, 23), fill='none', stroke='currentColor', stroke_width=1.8, stroke_linejoin='round')


# ---------------------------------------------------------------- 35 köşe süsü (tükenmez kalem)
def kalem(P, W):
    return p(serit(P, W))


def rozet(x, y, r):
    """Üst üste daireler: dolu göbek, etrafında kalemle dönülmüş çizgiler."""
    P = [(x + (r * .42 + r * .58 * t) * cos(rad(1000 * t)), y + (r * .42 + r * .58 * t) * sin(rad(1000 * t))) for t in (i / 70 for i in range(71))]
    return p(daire(x, y, r * .34)) + kalem(P, [1.6, 2.4, 1.2, 2.2, .8])


def kose_susu():
    """200×200, sağ üst köşeye oturur. Her dal ana gövdeye teğet çıkar; parıltılar eklem yerlerinde."""
    ana = egri(204, 12, 174, 196, -.16, -.5, 60)
    o = kalem(ana[:59], [3, 6, 2.6, 6.5, 3, 5, 3.6])
    x, y = ana[56]
    o += kalem(egri(x, y, yon_at(ana, 56), 126, 1.2, 10.5, 60), [3.4, 5.6, 2.4, 3.4, 1.2, .8])
    for i, boy, k0, k1, w in ((9, 104, -.6, -10.5, [3, 5.4, 2.2, 3, .8]), (22, 92, .8, 12, [3, 5, 2.2, 2.8, .8]), (37, 100, -.8, -11, [3, 5.4, 2.2, 3, .8]), (47, 60, 2.6, 17, [3, 3.8, 1.8, .8])):
        x, y = ana[i]
        o += kalem(egri(x, y, yon_at(ana, i), boy, k0, k1, 56), w)
    x, y = ana[30]
    o += p(parilti(x, y, 32, 17, .15))
    o += rozet(184, 96, 11) + p(yildiz(152, 110, 13, 6.2, don=10), fill='none', stroke='currentColor', stroke_width=2.4, stroke_linejoin='round') \
        + p(yildiz(176, 130, 8, 3.9, don=-12), fill='none', stroke='currentColor', stroke_width=2, stroke_linejoin='round')
    return o + nokta(132, 134, 2.2) + nokta(141, 144, 1.5) + nokta(158, 146, 1.8) + p(parilti(192, 60, 9, 6))


# ---------------------------------------------------------------- 69 göksel çizgi (ince kalem)
def yildizcik(x, y, r):
    return cz(''.join(f'M{s(x - r * cos(rad(a)))} {s(y - r * sin(rad(a)))}L{s(x + r * cos(rad(a)))} {s(y + r * sin(rad(a)))}' for a in (0, 45, 90, 135)), .9)


def bos_parilti(x, y, dik, yan):
    return p(parilti(x, y, dik, yan, .13), fill='none', stroke='currentColor', stroke_width=1, stroke_linejoin='round')


def gok_a():
    P = oturt(egri(0, 0, 0, 150, 1.4, -2.6, 44), 16, 20, 92, 88, 24)
    x, y = P[-1]
    return kalem(P, [0, 2.8, .8, 2.8, 0]) + p(parilti(*P[0], 17, 9)) + p(parilti(x, y, 20, 11)) + bos_parilti(x + 9, y - 6, 15, 8) \
        + cember(28, 60, 2.6, 1) + nokta(28, 69, 1.4) + nokta(28, 75, 1) + yildizcik(80, 20, 4) + nokta(66, 26, 1.3)


def gok_b():
    P = oturt(egri(0, 0, 0, 190, .5, 4.6, 56), 14, 27, 92, 96, -100)
    Q = [P[i] for i in range(6, 40)]
    m = P[24]
    return kalem(P, [0, 3, 1, 2.6, .8, 0]) + kalem([(x + 3.4, y + 4) for x, y in Q], [0, .9, .9, 0]) + p(parilti(*m, 25, 13)) + bos_parilti(m[0] + 11, m[1] + 6, 13, 7) \
        + p(parilti(*P[0], 9, 6)) + cember(96, 88, 2.2, 1) + nokta(97, 78, 1.2) + yildizcik(18, 22, 3.6)


def gok_c():
    P = egri(82, 10, 150, 120, -3.4, 4.6, 46)
    x, y = P[-1]
    return kalem(P, [0, 2.4, 3, .8, 2, 0]) + p(parilti(82, 10, 11, 7)) + bos_parilti(38, 36, 12, 7) + p(parilti(66, 84, 19, 10)) \
        + bos_parilti(76, 90, 14, 7) + cember(24, 68, 3, 1) + nokta(24, 78, 1.4) + nokta(24, 84, 1) + yildizcik(86, 48, 4)


def gok_d():
    """Hilal: iki ince yay, ucunda asılı parıltı."""
    return p('M62 10A41 41 0 1 0 90 70A36 36 0 1 1 62 10Z', fill='none', stroke='currentColor', stroke_width=1.2, stroke_linejoin='round') \
        + kalem(bez((44, 16), (20, 28), (14, 60), (34, 82), n=20), [0, 2.4, 0]) + cz('M62 10V28', .9) + p(parilti(62, 44, 17, 9)) \
        + bos_parilti(86, 30, 9, 6) + nokta(62, 68, 1.4) + nokta(62, 74, 1) + cember(92, 48, 2, 1)


def gok_serit():
    """Başlık altına veya bölüm arasına giden uzun kavis, 330×76."""
    ham = egri(0, 0, 0, 300, .72, -.72, 60)
    a = -math.degrees(math.atan2(ham[-1][1], ham[-1][0]))
    P = oturt(ham, 14, 16, 312, 62, a)
    Q = [(x + 2, y + 7) for x, y in P[8:46]]
    m = P[31]
    return kalem(P, [0, 2.6, .9, 3, .8, 2.4, 0]) + kalem(Q, [0, .9, .9, 0]) + p(parilti(*m, 24, 13)) + bos_parilti(m[0] + 14, m[1] - 6, 13, 7) \
        + p(parilti(*P[0], 11, 7)) + p(parilti(*P[-1], 13, 8)) + cember(212, 22, 2.4, 1) + nokta(222, 24, 1.2) + nokta(92, 62, 1.4) + nokta(100, 65, 1) + yildizcik(252, 20, 4) + yildizcik(56, 60, 3.2)


# ---------------------------------------------------------------- 70 damga karolar (100×100)
def karo_ay():
    gok = 'M0 0H100V52C80 40 62 62 40 54C24 48 12 50 0 58Z'
    ay = 'M58 12A16 16 0 1 0 72 34A13.5 13.5 0 1 1 58 12Z'
    y = ''.join(daire(a, b, r) for a, b, r in ((14, 16, 1.3), (24, 34, 1), (86, 14, 1.5), (82, 38, 1), (30, 10, 1)))
    t1 = 'M0 63C12 55 24 53 40 59C62 67 80 46 100 57V72C82 64 66 82 44 76C26 71 12 72 0 78Z'
    t2 = 'M0 83C12 77 26 76 44 81C66 87 82 70 100 77V100H0Z'
    return p(gok + ay + parilti(20, 24, 7, 5) + y, fill_rule='evenodd') + p(t1, fill=KUM) + p(t2)


def karo_su():
    d = ''
    for i in range(6):
        y = 30 + i * 13
        P = bez((-6, y), (18, y - 12), (30, y + 10), (52, y), (74, y - 10), (86, y + 8), (106, y - 3), n=10)
        d += serit(P, [5 + i * .7, 9.5 - i * .4, 5, 9, 5 + i * .6])
    return f'<g clip-path="url(#c-karo)">{p("M0 0H100V18C84 26 70 12 50 20C32 27 18 12 0 20Z" + parilti(74, 9.5, 6.5, 5), fill_rule="evenodd")}{p(d, fill=KUM)}</g>'


def karo_fisek():
    d = 'M0 0H100V100H0Z'
    for i in range(16):
        a = rad(i * 22.5 + 6)
        r0, r1 = 12, (44 if i % 2 == 0 else 32)
        d += serit([(50 + q * cos(a + (q - r0) * .006), 48 + q * sin(a + (q - r0) * .006)) for q in (r0, r0 + (r1 - r0) * .5, r1)], [.6, 3.6, .8])
        d += daire(50 + (r1 + 5) * cos(a + .2), 48 + (r1 + 5) * sin(a + .2), 1.5 if i % 2 else 2)
    return p(d + yildiz(50, 48, 8.5, 3.6), fill_rule='evenodd', fill='url(#ink-gok)')


def karo_yildiz():
    """Uçları birbirine değen sekiz kollu yıldızlar; yan yana dizilince desen kesintisiz sürer."""
    def y8(cx, cy, R1, R2, r):
        P = [(cx + q * sin(rad(i * 22.5)), cy - q * cos(rad(i * 22.5))) for i, q in ((i, R1 if i % 4 == 0 else R2 if i % 2 == 0 else r) for i in range(16))]
        return 'M' + 'L'.join(f'{s(x)} {s(y)}' for x, y in P) + 'Z'
    b = ''.join(y8(x, y, 50, 27, 10) for x, y in ((50, 50), (0, 0), (100, 0), (0, 100), (100, 100)))
    k2 = ''.join(yildiz(x, y, 6.5, 2.6, 8) for x, y in ((25, 25), (75, 25), (25, 75), (75, 75)))
    return f'<g clip-path="url(#c-karo)">{p(b)}{p(k2, fill=KUM_O)}</g>'


SEMBOL = {
    # ad: (viewBox, içerik)
    'i-star': ('0 0 100 100', p(yildiz(50, 53, 50, 20.5))),
    'i-spark': ('0 0 100 100', '<path d="M50 0C54 38 62 46 100 50C62 54 54 62 50 100C46 62 38 54 0 50C38 46 46 38 50 0Z"/>'),
    'i-moon': ('0 0 100 100', ay_yildiz()),
    'i-comet': ('0 0 200 100', kuyruklu()),
    'i-spiral': ('0 0 100 100', galaksi()),
    'i-compass': ('0 0 100 100', pusula()),
    'i-halo': ('0 0 100 100', hale()),
    'i-ripple': ('0 0 100 100', su_halkasi()),
    'i-arch': ('8 6 84 94', kemer_gece()),
    'i-rainbow': ('-4 14 128 74', gokkusagi()),
    'i-tulip': ('6 4 92 96', lale()),
    'i-garland': ('0 0 236 60', dizi()),
    'i-walker': ('0 0 120 156', yuruyen()),
    'i-dancer': ('0 -4 120 156', dansci()),
    'i-balloon': ('0 -14 136 174', tutan()),
    'i-pair': ('0 0 250 146', ikili()),
    'i-sparks': ('0 0 100 100', '<use href="#i-spark" x="4" y="24" width="68" height="68"/><use href="#i-spark" x="62" y="6" width="30" height="30"/><use href="#i-spark" x="72" y="66" width="18" height="18"/>'),
    'i-spark-o': ('-4 -4 108 108', '<use href="#i-spark" width="100" height="100" fill="none" stroke="currentColor" stroke-width="4"/>'),
    'i-star8': ('0 0 100 100', p(yildiz(50, 50, 48, 10.6, 8))),
    'i-long': ('0 0 100 100', p(parilti(50, 50, 50, 28, .16))),
    'i-duo': ('0 0 100 100', cift_parilti()),
    'i-cross': ('0 0 100 100', nisan()),
    'i-hash': ('0 0 100 100', diyez()),
    'i-rays': ('0 0 100 100', isinlar()),
    'i-pinwheel': ('0 0 100 100', firildak()),
    'i-orbit': ('0 0 100 100', yorunge()),
    'i-atom': ('0 0 100 100', atom()),
    'i-globe': ('0 0 100 100', kure()),
    'i-rings': ('0 0 100 100', dalga_halka()),
    'i-moons': ('0 0 100 100', cift_hilal()),
    'i-swoosh': ('0 0 100 100', kivrimlar()),
    'i-comet2': ('0 0 100 100', kuyruk2()),
    'i-soft-star': ('0 0 100 100', yuvarlak_yildiz(50, 53, 46)),
    'i-soft-star-o': ('0 0 100 100', p(yildiz(50, 53, 44, 22.5), fill='none', stroke='currentColor', stroke_width=5.5, stroke_linejoin='round')),
    'i-checker': ('0 0 100 100', dama()),
    'i-corner': ('0 0 200 200', kose_susu()),
    'i-sky-a': ('0 0 110 110', gok_a()),
    'i-sky-b': ('0 0 110 110', gok_b()),
    'i-sky-c': ('0 0 110 110', gok_c()),
    'i-sky-d': ('0 0 110 100', gok_d()),
    'i-sky-line': ('0 0 330 76', gok_serit()),
    'i-tile-moon': ('0 0 100 100', karo_ay()),
    'i-tile-water': ('0 0 100 100', karo_su()),
    'i-tile-burst': ('0 0 100 100', karo_fisek()),
    'i-tile-star': ('0 0 100 100', karo_yildiz()),
}

GRAD = '''<filter id="ayse-riso" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="1.3" numOctaves="2" seed="7"/><feComponentTransfer result="n"><feFuncA type="linear" slope="3.2" intercept="-1.1"/></feComponentTransfer><feComposite in="SourceAlpha" in2="n" operator="arithmetic" k2="1.2" k3="-.8"/><feComponentTransfer result="m"><feFuncA type="discrete" tableValues="0 1"/></feComponentTransfer><feComponentTransfer in="SourceGraphic" result="dolu"><feFuncA type="linear" slope="30"/></feComponentTransfer><feComposite in="dolu" in2="m" operator="in"/></filter>
<linearGradient id="ayse-tail"><stop offset="0" stop-color="currentColor"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></linearGradient>
<linearGradient id="ink-asagi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="currentColor" stop-opacity=".92"/><stop offset="1" stop-color="currentColor" stop-opacity=".56"/></linearGradient>
<linearGradient id="ink-yana"><stop offset="0" stop-color="currentColor"/><stop offset=".35" stop-color="currentColor" stop-opacity=".78"/><stop offset="1" stop-color="currentColor" stop-opacity=".5"/></linearGradient>
<linearGradient id="ink-orta"><stop offset="0" stop-color="currentColor" stop-opacity=".68"/><stop offset="1" stop-color="currentColor" stop-opacity=".68"/></linearGradient>
<linearGradient id="ink-ay" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="currentColor"/><stop offset="1" stop-color="currentColor" stop-opacity=".58"/></linearGradient>
<radialGradient id="ink-gok"><stop offset=".2" stop-color="currentColor" stop-opacity=".62"/><stop offset=".9" stop-color="currentColor"/></radialGradient>
<clipPath id="c-karo"><rect width="100" height="100"/></clipPath>
<filter id="ayse-su" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".008 .11" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="22" xChannelSelector="R" yChannelSelector="A"/></filter>
<clipPath id="cf-klasor" clipPathUnits="objectBoundingBox"><path d="M0 .14Q0 0 .055 0H.34C.42 0 .43 .17 .51 .17H.945Q1 .17 1 .31V.86Q1 1 .945 1H.055Q0 1 0 .86Z"/></clipPath><clipPath id="cf-klasor2" clipPathUnits="objectBoundingBox"><path d="M.004 .15Q-.004 0 .055 0H.36C.43 0 .45 .17 .52 .17H.95Q1.004 .17 .994 .31L.955 .87Q.945 1 .89 1H.11Q.055 1 .045 .87Z"/></clipPath><clipPath id="cf-klasor3" clipPathUnits="objectBoundingBox"><path d="M.004 .32Q-.004 .17 .055 .17H.46C.53 .17 .55 0 .62 0H.95Q1.004 0 .994 .15L.955 .87Q.945 1 .89 1H.11Q.055 1 .045 .87Z"/></clipPath>'''


def main():
    yol, kat = KOK / 'assets/web/cizimler.svg', KOK / 'assets/katalog.html'
    eski = yol.read_text('utf-8')
    # Desen ve kalp gibi hesapla üretilmeyen parçalar olduğu gibi kalır.
    kalan = [m for m in re.findall(r'<(?:pattern|symbol) id="[^"]+".*?</(?:pattern|symbol)>', eski, re.S) if re.search(r'id="([^"]+)"', m)[1] not in SEMBOL]
    govde_ = GRAD + '\n' + '\n'.join(kalan) + '\n' + '\n'.join(f'<symbol id="{k}" viewBox="{v}">{c}</symbol>' for k, (v, c) in SEMBOL.items())
    yol.write_text('<!-- ayse-design çizim seti. scripts/cizim.py üretir; elle düzenleme. Bu SVG\'yi sayfaya bir kez göm, sonra:\n'
                   '     kumlu damga: <svg class="riso"><use href="#i-walker"/></svg>   keskin: <svg viewBox="0 0 100 100"><use href="#i-spark"/></svg> -->\n'
                   f'<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true"><defs>\n{govde_}\n</defs></svg>\n', 'utf-8', newline='\n')
    h = kat.read_text('utf-8')
    a = h.index('<svg width="0" height="0"', h.index('id="28"'))
    b = h.index('</defs></svg>', a)
    kat.write_text(h[:a] + '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>\n' + govde_ + '\n' + h[b:], 'utf-8', newline='\n')
    print(f'{len(SEMBOL)} çizim yazıldı, {yol.stat().st_size // 1024} KB')


if __name__ == '__main__':
    main()
