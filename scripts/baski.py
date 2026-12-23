"""Üç boyutlu nokta baskı görselleri ve klasör. Çalıştır: python scripts/baski.py  (numpy ve Pillow ister)

Şekiller uzaklık fonksiyonuyla (sdf) kurulur, ışıklandırılır, sonra 1 bit noktaya çevrilir.
Çıktı: assets/web/baskilar.css, her görsel bir CSS değişkeni (--baski-…). Elle düzenleme.
"""
import base64
import io
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

KOK = Path(__file__).resolve().parent.parent
F = np.float32
ISIK = np.array([-.52, .62, .59], F)
ISIK /= np.linalg.norm(ISIK)


# ---------- şekiller ----------
def V(*a):
    return np.array(a, F)


def kure(P, c, r):
    return np.sqrt(((P - V(*c)) ** 2).sum(1)) - r


def elips(P, c, r):
    q = (P - V(*c)) / V(*r)
    k0 = np.sqrt((q ** 2).sum(1)) + 1e-6
    k1 = np.sqrt(((q / V(*r)) ** 2).sum(1)) + 1e-6
    return k0 * (k0 - 1) / k1


def kapsul(P, a, b, ra, rb=None):
    """İki ucu farklı kalınlıkta kapsül."""
    a, b = V(*a), V(*b)
    rb = ra if rb is None else rb
    ba = b - a
    t = np.clip(((P - a) @ ba) / (ba @ ba), 0, 1)
    return np.sqrt(((P - a - t[:, None] * ba) ** 2).sum(1)) - (ra + (rb - ra) * t)


def birles(a, b, k):
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * k * .25


def cikar(a, b, k):
    return -birles(-a, b, k)


def don(P, eksen, derece, c=(0, 0, 0)):
    a = np.radians(derece)
    s, k = np.sin(a), np.cos(a)
    i, j = {'x': (1, 2), 'y': (2, 0), 'z': (0, 1)}[eksen]
    Q = P - V(*c)
    R = Q.copy()
    R[:, i] = k * Q[:, i] + s * Q[:, j]
    R[:, j] = -s * Q[:, i] + k * Q[:, j]
    return R


def cokgen(x, y, N):
    """2 boyutlu çokgene işaretli uzaklık."""
    d = np.full(x.shape, 1e9, F)
    s = np.ones(x.shape, F)
    n = len(N)
    for i in range(n):
        ax, ay = N[i]
        bx, by = N[i - 1]
        ex, ey = bx - ax, by - ay
        wx, wy = x - ax, y - ay
        t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey), 0, 1)
        d = np.minimum(d, (wx - ex * t) ** 2 + (wy - ey * t) ** 2)
        c1, c2, c3 = y >= ay, y < by, ex * wy > ey * wx
        s = np.where((c1 & c2 & c3) | (~c1 & ~c2 & ~c3), -s, s)
    return s * np.sqrt(d)


def icer(N, r):
    """Çokgeni r kadar içeri çeker (saat yönünün tersine sıralı köşeler)."""
    N = np.array(N, float)
    e = np.roll(N, -1, 0) - N
    e /= np.linalg.norm(e, axis=1, keepdims=True)
    n = np.stack([-e[:, 1], e[:, 0]], 1)
    o = np.roll(n, 1, 0)
    return N + (n + o) * (r / (1 + (n * o).sum(1)))[:, None]


def levha(P, N, kalin, r):
    """Köşeleri r yarıçaplı, kenarı yumuşak levha."""
    d2 = cokgen(P[:, 0], P[:, 1], icer(N, r))
    dz = np.abs(P[:, 2]) - kalin
    k = min(kalin, r) * .9
    a, b = d2 - r + k, dz + k
    return np.minimum(np.maximum(a, b), 0) + np.sqrt(np.maximum(a, 0) ** 2 + np.maximum(b, 0) ** 2) - k


# ---------- ışın ----------
def ciz(sdf, W, H, olcek, merkez, **k):
    """Dik izdüşüm, bant bant ve paralel. sdf adı bu dosyada bir fonksiyon: P -> (uzaklık, malzeme no)."""
    xs = (np.arange(W) + .5 - W / 2) / olcek + merkez[0]
    ys = -(np.arange(H) + .5 - H / 2) / olcek + merkez[1]
    bant = np.array_split(np.arange(H), max(1, H // 10))
    with ProcessPoolExecutor() as ex:
        S = list(ex.map(_bant, [(sdf, xs, ys[b], int(b[0]) * W, k) for b in bant]))
    return dict(W=W, H=H, **{a: np.concatenate([s[a] for s in S]) for a in S[0]})


def _bant(a):
    sdf, xs, ys, kay, k = a
    return _isin(globals()[sdf], xs, ys, kay, **k)


def _isin(sdf, xs, ys, kay, zust=4, zalt=-4, adim=110, golge=.75, guven=.8, isik=ISIK, yumusak=9):
    W, H = len(xs), len(ys)
    X, Y = np.meshgrid(xs, ys)
    P = np.stack([X.ravel(), Y.ravel(), np.full(W * H, zust)], 1).astype(F)
    canli = np.arange(W * H)
    vurdu = np.zeros(W * H, bool)
    for _ in range(adim):
        d = sdf(P[canli])[0]
        P[canli, 2] -= d * guven
        on = d < .0022
        vurdu[canli[on]] = True
        canli = canli[~on & (P[canli, 2] > zalt)]
        if not len(canli):
            break
    i = np.flatnonzero(vurdu)
    if not len(i):
        b = np.zeros((0, 3), F)
        return dict(i=i, Q=b, n=b, mal=i, g=b[:, 0], ao=b[:, 0])
    Q = P[i]
    e = .004
    n = np.zeros_like(Q)
    for k in V(1, -1, -1), V(-1, -1, 1), V(-1, 1, -1), V(1, 1, 1):
        n += k * sdf(Q + k * e)[0][:, None]
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    mal = sdf(Q)[1]
    # yumuşak gölge
    g = np.ones(len(Q), F)
    t = np.full(len(Q), .05, F)
    for _ in range(26):
        d = sdf(Q + n * .015 + isik * t[:, None])[0]
        g = np.minimum(g, np.clip(yumusak * d / t, 0, 1))
        t += np.clip(d, .03, .3)
    g = g * g * (3 - 2 * g)
    ao = np.zeros(len(Q), F)
    for j, h in enumerate((.05, .13, .26, .45)):
        ao += (h - sdf(Q + n * h)[0]) * .62 ** j
    ao = np.clip(1 - 1.35 * ao, 0, 1)
    return dict(i=i + kay, Q=Q, n=n, mal=mal, g=1 - golge * (1 - g), ao=ao)


def ton(s, albedo, taban=.16, dolgu=.2, guc=1.0, zemin=0.0):
    """Gri resim: ana ışık, dolgu ışığı, kenar koyulaşması."""
    n = s['n']
    lam = np.clip(n @ ISIK, 0, 1)
    dol = np.clip(n @ (V(.7, .1, .7) / np.linalg.norm([.7, .1, .7])), 0, 1)
    v = (taban + dolgu * dol) * s['ao'] + (1.08 * lam * s['g']) * (.45 + .55 * s['ao'])
    v = np.clip(v * albedo * guc, 0, 1)
    im = np.full(s['W'] * s['H'], zemin, F)
    im[s['i']] = v
    return im.reshape(s['H'], s['W'])


# ---------- nokta ----------
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32


def bayer(g, k=2):
    """Düzenli nokta. k: noktanın piksel boyu."""
    H, W = g.shape
    h, w = H // k, W // k
    m = g[:h * k, :w * k].reshape(h, k, w, k).mean((1, 3))
    e = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]
    return np.kron(m > e, np.ones((k, k), bool))


def dagit(g, k=1, tohum=4):
    """Hata dağıtma: serbest, gravüre yakın nokta."""
    H, W = g.shape
    h, w = H // k, W // k
    m = g[:h * k, :w * k].reshape(h, k, w, k).mean((1, 3)).astype(float)
    r = np.random.default_rng(tohum).random((h, w)) * .16 - .08
    o = np.zeros((h, w), bool)
    for y in range(h):
        yon = range(w) if y % 2 == 0 else range(w - 1, -1, -1)
        a = 1 if y % 2 == 0 else -1
        for x in yon:
            v = m[y, x]
            b = v > .5 + r[y, x]
            o[y, x] = b
            e = v - b
            if 0 <= x + a < w:
                m[y, x + a] += e * 7 / 16
            if y + 1 < h:
                if 0 <= x - a < w:
                    m[y + 1, x - a] += e * 3 / 16
                m[y + 1, x] += e * 5 / 16
                if 0 <= x + a < w:
                    m[y + 1, x + a] += e / 16
    return np.kron(o, np.ones((k, k), bool))


def png(o, renk=(255, 255, 255)):
    im = Image.fromarray(o.astype(np.uint8), 'P')
    im.putpalette([0, 0, 0, *renk])
    b = io.BytesIO()
    im.save(b, 'PNG', optimize=True, transparency=0, bits=1)
    return b.getvalue()


# ---------- 1. ahtapot kolunu onaran yıldız başlı ----------
def ara(N, n=14):
    """Noktalardan geçen yumuşak eğri (Catmull-Rom). Satır: x, y, z, yarıçap."""
    N = np.array(N, float)
    G = np.vstack([2 * N[0] - N[1], N, 2 * N[-1] - N[-2]])
    C = []
    for i in range(1, len(G) - 2):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        a, b, c, e = G[i - 1:i + 3]
        C.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t ** 2 + (3 * b - a - 3 * c + e) * t ** 3))
    return np.vstack([*C, G[-2]])


def kol_egri():
    """Sağdan girip halka olan, ucu ele doğru incelen kol."""
    C = ara([(3.3, -.95, .1, .66), (2.55, -1.35, .15, .64), (1.75, -1.98, .15, .62), (.8, -2.42, .15, .60), (-.25, -2.42, .12, .57), (-1.15, -1.95, .08, .53), (-1.58, -1.1, .02, .48),
             (-1.42, -.2, -.05, .42), (-.8, .36, -.12, .35), (0, .46, -.12, .285), (.68, .2, .0, .22), (1.08, -.28, .22, .165), (1.12, -.78, .38, .115), (.86, -1.08, .42, .075), (.58, -1.02, .42, .05)])
    return C[:, :3].astype(F), C[:, 3].astype(F)


KOL, KOL_R = kol_egri()


def kol_uzak(P):
    d = np.full(len(P), 1e9, F)
    for i in range(0, len(KOL) - 1, 2):
        j = min(i + 2, len(KOL) - 1)
        d = np.minimum(d, kapsul(P, KOL[i], KOL[j], KOL_R[i], KOL_R[j]))
    return d


def vantuzlar():
    T = np.gradient(KOL, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True)
    L = []
    yol = np.r_[0, np.cumsum(np.linalg.norm(np.diff(KOL, axis=0), axis=1))]
    s = .1
    while s < yol[-1] - .15:
        i = int(np.searchsorted(yol, s))
        r = KOL_R[i]
        dis = np.cross(T[i], V(0, 0, 1))
        dis /= np.linalg.norm(dis)
        # dışa bakan yan
        if (KOL[i][:2] - V(-.2, -.98)) @ dis[:2] < 0:
            dis = -dis
        for a in (12, 52):
            yon = dis * np.cos(np.radians(a)) + V(0, 0, 1) * np.sin(np.radians(a))
            L.append((KOL[i] + yon * r * .97, yon.astype(F), r * .25))
        s += r * .56
    return L


VAN = vantuzlar()


def yildiz_kati(P, c, R, kalin, donme=0):
    x, y = P[:, 0] - c[0], P[:, 1] - c[1]
    a = np.radians(donme)
    x, y = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)
    N = []
    for i in range(10):
        q = np.pi / 2 + i * np.pi / 5
        r = R if i % 2 == 0 else R * .5
        N.append((r * np.cos(q), r * np.sin(q)))
    d2 = cokgen(x, y, N) - R * .1
    # ortası şişkin yastık gibi
    z = np.abs(P[:, 2] - c[2]) - kalin * np.sqrt(np.clip(-d2 / (R * .5), 0.02, 1))
    return np.maximum(d2, z) * .6


def onaran(P):
    k = kol_uzak(P)
    for c, yon, r in VAN:
        q = P - c
        yakin = (q ** 2).sum(1) < (r * 2.6) ** 2
        if not yakin.any():
            continue
        q = q[yakin]
        h = q @ yon
        e = np.sqrt(np.maximum((q ** 2).sum(1) - h * h, 0))
        halka = np.sqrt((e - r) ** 2 + (h - r * .2) ** 2) - r * .36
        k[yakin] = birles(k[yakin], halka, r * .35)
    x, y = P[:, 0], P[:, 1]
    # cüppe: öne eğilmiş gövde, aşağı inen kıvrımlar
    g = elips(P, (1.02, .05, -1.35), (1.02, 2.0, .62))
    g = birles(g, elips(P, (.74, 1.38, -1.12), (.72, .72, .55)), .5)
    g = birles(g, elips(P, (1.12, -2.1, -1.5), (1.25, 1.5, .6)), .6)
    kiv = np.sin((x * 1.0 + .34 * y) * 9.5 + 1.6 * np.sin(y * 1.25)) + .5 * np.sin((x * .9 - .28 * y) * 17)
    g = g + .034 * kiv * np.clip((1.9 - y) / 1.2, 0, 1)
    # yaka
    yk = np.sqrt((np.sqrt(((P[:, 0] - .36) / 1.1) ** 2 + ((P[:, 2] + .72) / .9) ** 2) - .3) ** 2 + (P[:, 1] - 1.7 + .35 * (P[:, 0] - .36)) ** 2) - .1
    g = birles(g, yk, .16)
    # kollar: biri kalemle, öbürü kolu tutar
    a = birles(kapsul(P, (.42, 1.25, -.72), (-.36, .92, .1), .3, .22), kapsul(P, (-.36, .92, .1), (-.72, .78, .42), .22, .25), .12) + .02 * np.sin((x - y) * 22)
    b = birles(kapsul(P, (1.36, 1.0, -.72), (1.72, .12, -.12), .34, .27), kapsul(P, (1.72, .12, -.12), (1.36, -.22, .28), .27, .25), .14) + .02 * np.sin((x + y) * 20)
    kol2 = np.minimum(a, b)
    # eller
    el = kure(P, (-.9, .74, .52), .15)
    el = birles(el, kapsul(P, (-.92, .78, .56), (-1.08, .68, .66), .06, .05), .06)
    el = birles(el, kapsul(P, (-.86, .68, .6), (-1.04, .58, .68), .055, .045), .06)
    el2 = birles(kure(P, (1.2, -.3, .42), .17), kapsul(P, (1.16, -.34, .5), (.94, -.5, .48), .075, .055), .08)
    el2 = birles(el2, kapsul(P, (1.2, -.42, .46), (1.02, -.64, .42), .07, .05), .08)
    el2 = birles(el2, kapsul(P, (1.1, -.22, .5), (.9, -.36, .54), .07, .05), .08)
    # baş: yıldız, boyun yakaya girer
    B = don(P, 'y', 24, (.2, 2.16, -.25))
    B = don(B, 'z', 14)
    bas = yildiz_kati(B, (0, 0, 0), .52, .26)
    boyun = kapsul(P, (.24, 1.95, -.38), (.4, 1.6, -.7), .13, .16)
    bas = birles(bas, boyun, .1)
    kalem = kapsul(P, (-1.42, 1.06, .8), (-1.02, .5, .62), .036, .022)
    D = np.stack([k, g, el, el2, bas, kalem, kol2])
    return D.min(0), D.argmin(0)


def ahtapot(W=250, H=350):
    s = ciz('onaran', W, H, 56.5, (0, 0), zust=2.4, zalt=-2.6, adim=120, guven=.7)
    alb = np.array([.80, .34, 1.0, 1.0, .98, 1.2, .56], F)[s['mal']]
    # kolun derisi: ışıkta kaybolmayan küçük benekler
    r = np.random.default_rng(2).random(len(alb))
    alb = np.where((s['mal'] == 0) & (r > .8), alb * .72, alb)
    return ton(s, alb, .12, .16)


# ---------- 2. işaretli el ve düşen kumaş ----------
def parmak(P, taban, yon, boylar, r, kivrim=.12):
    """Üç boğumlu parmak; her boğum biraz öne kıvrılır."""
    d = None
    a = np.array(taban, float)
    y = np.array(yon, float)
    y /= np.linalg.norm(y)
    for j, b in enumerate(boylar):
        c = a + y * b
        k = kapsul(P, a, c, r * (1 - .08 * j), r * (.92 - .08 * j))
        d = k if d is None else birles(d, k, r * .12)
        a = c
        y = y + np.array([0, 0, kivrim])
        y /= np.linalg.norm(y)
    return d


def el_yerel(P):
    """Avuç izleyiciye bakar, parmaklar -x yönünde, başparmak yukarıda."""
    avuc = elips(P, (-.02, 0, 0), (.62, .50, .20))
    avuc = birles(avuc, elips(P, (.22, .24, .08), (.36, .24, .17)), .14)      # başparmak yastığı
    avuc = birles(avuc, elips(P, (.18, -.26, .06), (.40, .20, .16)), .12)     # serçe tarafı
    avuc = birles(avuc, elips(P, (-.42, -.02, .06), (.15, .42, .12)), .1)     # parmak dipleri
    F4 = [((-.50, .33, .02), (-1, .16, .05), (.36, .27, .20), .115), ((-.55, .11, .03), (-1, .04, .04), (.42, .31, .22), .12),
          ((-.53, -.12, .02), (-1, -.09, .05), (.39, .29, .21), .113), ((-.45, -.33, .0), (-1, -.24, .08), (.29, .21, .17), .098)]
    d = avuc
    for t, y, b, r in F4:
        d = birles(d, parmak(P, t, y, b, r), .055)
    d = birles(d, parmak(P, (.12, .38, .08), (-.62, .74, .12), (.34, .30, .22), .135, .06), .12)
    # avuç çizgileri
    for a, b in (((-.34, .2, .24), (.18, -.02, .24)), ((-.38, -.1, .23), (.1, -.24, .24)), ((-.2, .32, .2), (.3, -.1, .26))):
        d = cikar(d, kapsul(P, a, b, .022), .05)
    d = birles(d, kapsul(P, (.42, .0, -.02), (1.3, .04, -.06), .27, .30), .22)  # bilek
    return d


def el_kumas(P):
    Q = don(P, 'z', 24, (-.55, .1, 0))
    Q = don(Q, 'x', -8)
    e = el_yerel(Q)
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    # koldan inen kumaş: üstte kola sarılı, altta düz kıvrımlar
    kol = kapsul(P, (.62, .62, -.08), (2.6, 1.62, -.25), .40, .66)
    q = (x * .75 - y * 1.0)
    kol = kol + .045 * np.sin(q * 11 + 1.4 * np.sin(x * 3)) + .02 * np.sin(q * 23)
    yan = np.abs(x - 1.32) - .72 + .10 * np.clip(-(y + .2), 0, 2)
    ust = y - (.62 + .5 * (x - .62))
    ince = np.abs(z + .12 + .15 * np.sin(x * 10.5 + 1.1 * np.sin(y * 1.5) + .6) + .06 * np.sin(x * 23 + y * 1.2)) - .10
    kum = np.maximum(np.maximum(yan, ust), ince) * .55
    g = birles(kol * .8, kum, .22)
    # manşet kenarı
    D = np.stack([e, g])
    return D.min(0), D.argmin(0)


def isaret(x, y, R):
    """Avuçtaki işaret: altı kollu düğüm. İçeride negatif."""
    d = np.hypot(x, y) - R * .16
    for i in range(6):
        a = np.pi / 2 + i * np.pi / 3
        c, s = np.cos(a), np.sin(a)
        t = np.clip(x * c + y * s, 0, R * .8)
        d = np.minimum(d, np.hypot(x - t * c, y - t * s) - R * .055)
        d = np.minimum(d, np.hypot(x - R * .8 * c, y - R * .8 * s) - R * .2)
    return d


def el(W=330, H=250, olcek=74, merkez=(.02, -.12)):
    s = ciz('el_kumas', W, H, olcek, merkez, zust=2, zalt=-1.6, adim=110, guven=.7)
    alb = np.array([.74, .72], F)[s['mal']]
    Q = don(don(s['Q'], 'z', 24, (-.55, .1, 0)), 'x', -8)
    im = ton(s, np.where((s['mal'] == 0) & (isaret(Q[:, 0] + .02, Q[:, 1], .27) < 0) & (s['n'][:, 2] > 0), 0, alb), .10, .16)
    return np.clip(im * 1.12, 0, 1) ** 1.25


# ---------- 3. taş yüzün gözleri ----------
def yuz(P):
    """Kapakları inik iki göz. Simetrik, o yüzden |x| ile kurulur."""
    p = P.copy()
    p[:, 0] = np.abs(p[:, 0])
    x, y = p[:, 0], p[:, 1]
    f = elips(p, (0, -.35, -1.25), (1.95, 2.7, 1.5))
    f = cikar(f, elips(p, (.74, .02, .34), (.46, .30, .30)), .26)
    f = birles(f, kapsul(p, (.22, .36, .20), (.72, .52, .16), .12, .13), .22)     # kaş kemeri
    f = birles(f, kapsul(p, (.72, .52, .16), (1.34, .30, -.18), .13, .10), .22)
    f = birles(f, kapsul(p, (0, .42, .12), (0, -.95, .48), .13, .20), .20)        # burun
    f = birles(f, elips(p, (.98, -.62, -.08), (.52, .30, .34)), .3)               # elmacık
    top = kure(p, (.74, .0, -.14), .36)
    e = (x - .74) / .42
    kenar = -.115 + .06 * e + .05 * e * e
    kapak = np.maximum(kure(p, (.74, .01, -.14), .392), kenar - y)
    kapak = np.maximum(kapak, -kapsul(p, (.36, .13, .1), (1.12, .13, .1), .001))
    alt = np.maximum(kure(p, (.74, -.01, -.14), .385), y - (-.215 + .05 * e * e))
    f = birles(f, kapak, .035)
    f = birles(f, alt, .05)
    # üst kapağın kıvrımı
    f = cikar(f, np.sqrt((np.hypot(x - .74, (y + .10) * 1.05) - .41) ** 2 + (p[:, 2] - .10) ** 2) + np.clip(.10 - y, 0, 1) - .018, .05)
    D = np.stack([f * .8, top])
    return D.min(0), D.argmin(0)


def gozler(W=170, H=64):
    s = ciz('yuz', W, H, 56, (0, .02), zust=1.4, zalt=-1.6, adim=110, guven=.75)
    x, y = np.abs(s['Q'][:, 0]) - .74, s['Q'][:, 1]
    iris = (s['mal'] == 1) & (np.hypot(x, y + .06) < .15)
    return ton(s, np.where(iris, .12, np.where(s['mal'] == 1, .8, .78)), .07, .16, zemin=.05) ** 1.12


# ---------- 4. kubbeli yapı şeridi ----------
def yapi(W=340, H=64):
    n = 4
    from PIL import ImageDraw, ImageFilter
    X, Y = np.meshgrid(np.linspace(0, 1, W * n), np.linspace(0, 1, H * n))
    gok = .60 + .24 * np.sin(X * 2 * np.pi + 1 + 1.4 * Y) * (1 - Y) + .16 * np.sin(X * 4 * np.pi + Y * 5) * Y   # yana kesintisiz
    im = Image.fromarray((np.clip(gok, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    u = lambda *a: [round(v * n) for v in a]
    # yapının gövdesi: soldan ışık alan silindir
    def silindir(x0, x1, y0, y1, a=.10, b=.42):
        for i in range(round(x0 * n), round(x1 * n)):
            t = (i / n - x0) / (x1 - x0)
            d.line([i, round(y0 * n), i, round(y1 * n)], fill=round(255 * (a + (b - a) * np.exp(-((t - .26) / .26) ** 2))))
    silindir(58, 156, 26, 64)
    # kubbe
    cx, r = 107, 41
    for i in range(round((cx - r) * n), round((cx + r) * n)):
        t = (i / n - cx) / r
        y = 26 - 21 * np.sqrt(max(0, 1 - t * t))
        d.line([i, round(y * n), i, 26 * n], fill=round(255 * (.12 + .42 * np.exp(-((t + .42) / .42) ** 2))))
    for t in np.linspace(-.8, .8, 7):
        P = [((cx + r * t * np.cos(a)) * n, (26 - 21 * np.sin(a)) * n) for a in np.linspace(0, np.pi / 2, 24)]
        d.line(P, fill=20, width=3)
    d.rectangle(u(103, 1, 111, 6), fill=70)
    d.polygon(u(102, 2, 107, -3, 112, 2), fill=40)
    d.rectangle(u(55, 25, 159, 28), fill=205)
    d.rectangle(u(55, 28, 159, 29), fill=10)
    # kemerli pencereler
    for i in range(9):
        x = 63.5 + i * 10.4
        d.pieslice(u(x, 34, x + 5, 39), 180, 360, fill=228 if i % 3 else 10)
        d.rectangle(u(x, 36.5, x + 5, 50), fill=228 if i % 3 else 10)
        d.rectangle(u(x + 1.4, 37, x + 3.6, 50), fill=20)
    d.rectangle(u(55, 54, 159, 55), fill=190)
    # servi ağaçları
    r_ = np.random.default_rng(5)
    for cx, w, h in ((222, 9, 58), (243, 7, 42), (28, 7, 46), (292, 8, 50)):
        for i in range(round(h * n)):
            t = i / (h * n)
            e = w * min(1, (t / .16) ** .5) * (1 - t) ** .55 + r_.normal(0, .45)
            y = (64 - i / n) * n
            d.line([(cx - e) * n, y, (cx + e) * n, y], fill=16)
            if i % 7 == 0 and .06 < t < .92:
                x = cx - e * (.35 + .4 * r_.random())
                d.line([x * n, y, (x + e * .32) * n, y - 5], fill=120, width=3)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)).resize((W, H), Image.BOX)).astype(F) / 255


# ---------- 5. açık klasör (renkli, saydam zeminli) ----------
def sekmeli(w, h, sek):
    """Üstte solda sekmesi olan levha konturu."""
    return [(-w, 0), (w, 0), (w, h), (-w + sek + .16, h), (-w + sek, h + .19), (-w, h + .19)]


def klasor(P):
    Q = don(don(don(P, 'z', -11), 'x', 24), 'y', 33)
    w = 1.12
    arka = levha(don(Q, 'x', -13), sekmeli(w, 1.62, .78), .05, .09)
    on = levha(don(Q, 'x', 29), [(-w, 0), (w, 0), (w, 1.36), (-w, 1.36)], .05, .12)
    sirt = kapsul(Q, (-w + .08, .035, .02), (w - .08, .035, .02), .085)
    dis = birles(np.minimum(arka, on), sirt, .10)
    q = don(Q, 'x', 9) - V(0, .09, .02)
    ara_ = levha(q, sekmeli(w - .10, 1.24, .72), .034, .09)
    k = [levha(don(Q, 'x', a) - V(dx, .12, -.02), [(-w + .15, 0), (w - .15, 0), (w - .15, h), (-w + .15, h)], .010, .05) for a, dx, h in ((-8.5, .02, 1.40), (-4.5, -.01, 1.37), (-.5, .03, 1.34))]
    D = np.stack([dis, ara_, *k])
    return D.min(0) * .9, D.argmin(0)


def klasor_resim(W=620, H=600):
    n = 2
    I = np.array([-.30, .80, .52], F)
    I /= np.linalg.norm(I)
    s = ciz('klasor', W * n, H * n, 196 * n, (.02, .70), zust=2.4, zalt=-2.6, adim=130, golge=.8, isik=I, yumusak=7)
    N = s['n']
    lam = np.clip(N @ I, 0, 1) * s['g']
    kagit = s['mal'] >= 2
    fres = np.clip(1 - N[:, 2], 0, 1)
    # kenar ışığı: üstten ve sağdan bakan ince kenarlar
    ust = np.clip(N @ (V(-.15, .95, .25) / np.linalg.norm([-.15, .95, .25])), 0, 1) ** 5
    sag = np.clip(N @ (V(.93, .1, .36) / np.linalg.norm([.93, .1, .36])), 0, 1) ** 4
    al = np.clip((s['Q'][:, 1] + .3) / 2.0, 0, 1)
    c = lambda *a: np.array(a, F) / 255
    k = lambda v: v[:, None]
    koyu, orta, ac = c(0, 0, 78), c(34, 42, 214), c(150, 162, 255)
    t = np.clip(.16 + .50 * lam + .34 * al, 0, 1) * (.42 + .58 * s['ao'])
    R = koyu + (orta - koyu) * k(np.clip(t * 1.25, 0, 1))
    R = R + (ac - R) * k(np.clip(.95 * ust * (.4 + .6 * s['ao']) + .70 * sag * s['ao'] + .34 * fres ** 2.2, 0, 1))
    kt = np.clip(.30 + .55 * lam + .42 * al - .12, 0, 1) * (.35 + .65 * s['ao'])
    Kg = c(48, 60, 214) + (c(244, 244, 255) - c(48, 60, 214)) * k(np.clip(kt * 1.18, 0, 1))
    R = np.where(k(kagit), Kg, R)
    r = np.random.default_rng(1)
    R = np.clip(R + k(r.normal(0, .012, len(R))), 0, 1)
    im = np.zeros((s['H'] * s['W'], 4), F)
    im[s['i'], :3] = R
    im[s['i'], 3] = 1
    im = im.reshape(H * n, W * n, 4)
    m = im.reshape(H, n, W, n, 4).mean((1, 3))
    m[..., :3] /= np.maximum(m[..., 3:], 1e-3)
    return Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8), 'RGBA')


# ---------- 6. kabarcık bulut deseni ----------
def bulut_desen(W=520, H=760):
    """Kenarı ışıklı, içi mavi, şişkin bulutlar ve kıvrılan ince akıntılar. Yanlara ve alta kesintisiz döşenir."""
    n = 2
    X, Y = np.meshgrid((np.arange(W * n) + .5) / n, (np.arange(H * n) + .5) / n)
    c = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], F)
    ust, alt = c('000080'), c('2432c4')
    t = (.5 - .5 * np.cos(2 * np.pi * Y / H))[..., None]
    im = ust + (alt - ust) * t
    im += (.5 + .5 * np.sin(2 * np.pi * (X / W + Y / H)))[..., None] * 14
    mavi, lav, bey = c('2f3fd6'), c('8792ff'), c('ffffff')

    def pencere(x0, y0, x1, y1):
        f = lambda v, u: int(np.clip(v * n, 0, u * n))
        return slice(f(y0 - 2, H), f(y1 + 3, H)), slice(f(x0 - 2, W), f(x1 + 3, W))

    def topu(cx, cy, r, doyum):
        """Tek kabarcık: kenarda ince parlak hat, içeride soldan alttan süt beyazı."""
        for ox in (-W, 0, W):
            for oy in (-H, 0, H):
                if cx + ox + r < -2 or cx + ox - r > W + 2 or cy + oy + r < -2 or cy + oy - r > H + 2:
                    continue
                w = pencere(cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r)
                x, y = X[w] - cx - ox, Y[w] - cy - oy
                d = np.hypot(x, y) / r
                m = np.clip((1 - d) * r, 0, 1)
                if not m.any():
                    continue
                yk = np.clip((r * .62 - y) / (r * 1.1), 0, 1)                   # üst taraf 1, alt taraf 0
                kenar = np.clip(1 - (1 - d) * r / 2.6, 0, 1) ** 1.4
                orta = np.clip(1.42 - np.hypot(x / r + .08, y / r - .26) * 1.22, 0, 1) ** 1.25 * (.45 + .55 * doyum)
                k = mavi + (lav - mavi) * np.clip(.30 + .9 * orta + .35 * np.clip(d, 0, 1) ** 6, 0, 1)[..., None]
                k = k + (bey - k) * np.clip(orta * 1.05 + .22 * np.clip(d, 0, 1) ** 7 * yk + .92 * kenar * yk, 0, 1)[..., None]
                a = (m * yk ** .7)[..., None]                                   # altta buluta karışır
                im[w] = im[w] * (1 - a) + k * a

    def akinti(N, kal):
        """Bulutun altında kıvrılan ince cam şerit."""
        C = ara([(x, y, 0, kal * w) for x, y, w in N], 18)
        for ox in (-W, 0, W):
            for oy in (-H, 0, H):
                w = pencere(C[:, 0].min() + ox - 14, C[:, 1].min() + oy - 14, C[:, 0].max() + ox + 14, C[:, 1].max() + oy + 14)
                Xw, Yw = X[w], Y[w]
                if not Xw.size:
                    continue
                d = np.full(Xw.shape, 1e9)
                for a, b in zip(C[:-1:2], C[2::2]):
                    ex, ey = b[0] - a[0], (b[1] - a[1])
                    wx, wy = Xw - a[0] - ox, Yw - a[1] - oy
                    s = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey + 1e-6), 0, 1)
                    d = np.minimum(d, np.hypot(wx - ex * s, wy - ey * s) - (a[3] + (b[3] - a[3]) * s))
                m = np.clip(.5 - d, 0, 1)
                if not m.any():
                    continue
                kenar = np.clip(1 + d / 2.2, 0, 1) ** 1.4
                x0, x1 = C[:, 0].min() + ox, C[:, 0].max() + ox
                g = np.clip((Xw - x0) / (x1 - x0), 0, 1)
                k = mavi + (lav - mavi) * (.4 + .6 * g)[..., None]
                k = k + (bey - k) * np.clip(.62 * np.exp(-((g - .55) / .24) ** 2) + .85 * kenar, 0, 1)[..., None]
                a_ = (m * (.55 + .45 * np.clip(g * 3, 0, 1)))[..., None]
                im[w] = im[w] * (1 - a_) + k * a_

    r_ = np.random.default_rng(12)

    def bulut_(cx, cy, s, yon):
        L = [(-1.30, .02, .40), (1.22, .10, .36), (-.86, -.30, .50), (.92, -.22, .46), (-.22, -.62, .62), (.44, -.50, .54), (-1.02, .22, .44), (.74, .14, .52), (-.44, -.02, .60), (.24, .04, .62), (-.66, .36, .40), (.02, .38, .46), (.62, .42, .36)]
        for x, y, r in L:
            q = 1 + .22 * (r_.random() - .5)
            topu(cx + yon * x * s, cy + (y + .10 * (r_.random() - .5)) * s * .92, r * s * q, .62 + .38 * r_.random())
    B = [(120, 110, 78), (410, 250, 104), (90, 430, 92), (380, 600, 84)]
    for i, (x, y, s) in enumerate(B):
        bulut_(x, y, s, 1 if i % 2 else -1)
    for x, y, s in B:
        akinti([(x - 1.55 * s, y + .74 * s, .2), (x - .7 * s, y + .66 * s, 1), (x + .3 * s, y + .74 * s, 1.1), (x + .95 * s, y + .60 * s, .9), (x + .55 * s, y + .46 * s, .7), (x + 1.2 * s, y + .38 * s, .75), (x + 1.75 * s, y + .44 * s, .25)], s * .075)
        akinti([(x - .8 * s, y + 1.02 * s, .15), (x - .1 * s, y + .96 * s, .8), (x + .6 * s, y + 1.0 * s, .8), (x + 1.1 * s, y + .92 * s, 1.3)], s * .06)
    m = im.reshape(H, n, W, n, 3).mean((1, 3))
    return Image.fromarray(np.clip(m, 0, 255).astype(np.uint8))


# ---------- yazım ----------
def veri(b, tur):
    return f'url("data:image/{tur};base64,{base64.b64encode(b).decode()}")'


def webp(im, kalite):
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=kalite, method=6)
    return b.getvalue()


def main():
    P = {
        'baski-usta': (png(bayer(ahtapot(), 1)), 'png'),
        'baski-el': (png(dagit(el())), 'png'),
        'baski-goz': (png(dagit(gozler(), tohum=6)), 'png'),
        'baski-yapi': (png(dagit(yapi(), tohum=7)), 'png'),
        'klasor-3b': (webp(klasor_resim(), 84), 'webp'),
        'bulut-desen': (webp(bulut_desen(), 78), 'webp'),
    }
    yol = KOK / 'assets/web/baskilar.css'
    govde = '\n'.join(f'  --{k}: {veri(*v)};' for k, v in P.items())
    yol.write_text('/* ayse-design nokta baskı görselleri, üç boyutlu klasör, bulut deseni. scripts/baski.py üretir; elle düzenleme.\n'
                   '   Baskılar beyaz nokta, zemini saydam: lacivert veya mavi zeminde background-image: var(--baski-usta). Ölçüyü 1x veya 2x ver,\n'
                   '   image-rendering: pixelated; ara ölçüde noktalar bozulur. */\n:root {\n' + govde + '\n}\n', 'utf-8', newline='\n')
    for k, v in P.items():
        print(k, len(v[0]) // 1024, 'KB')


if __name__ == '__main__':
    ne = sys.argv[1] if len(sys.argv) > 1 else 'hepsi'
    if ne == 'dene':
        im = globals()[sys.argv[2]]()
        if isinstance(im, Image.Image):
            im.save(sys.argv[3])
            sys.exit()
        im = np.where({'ahtapot': bayer}.get(sys.argv[2], dagit)(im, 1), 1., 0.) if len(sys.argv) > 4 else np.clip(im, 0, 1)
        Image.fromarray((im * 255).astype(np.uint8)).resize((im.shape[1] * 3, im.shape[0] * 3), 0).save(sys.argv[3])
    else:
        main()
