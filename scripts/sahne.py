#!/usr/bin/env python3
"""ayse-design büyük sahneler: anıt, manzara, ipek, raket, saha, bulut, kedi.
assets/web/sahneler.svg dosyasını üretir.

Kullanım:  python scripts/sahne.py && python scripts/dokuman.py   (ikincisi sahneleri dokümana gömer)
Renkler yalnız lacivert ile beyaz arası. s-monument ve s-cat yazı rengini (currentColor) kullanır, diğerleri sabit renklidir.
"""
import math
import random
import re

from cizim import KOK, bez, cos, cz, daire, nokta, p, parilti, pi, rad, s, serit, sin, yildiz, yumusak

L1, L2, L3, L4, L5, L6, N1, N2, N3 = '#c9cfff', '#8792ff', '#6a78ff', '#5a68ff', '#3b4bff', '#2f3fd6', '#000080', '#000060', '#000050'


def kemer(cx, alt, w, h):
    r = w / 2
    return f'M{s(cx - r)} {s(alt)}V{s(alt - h + r)}A{s(r)} {s(r)} 0 0 1 {s(cx + r)} {s(alt - h + r)}V{s(alt)}Z'


def tarama(x0, x1, y0, y1, ara=2.6, tohum=1):
    """Dikey ince çizgilerle dolu duvar. Üç kalınlık: gravür gibi titreşir."""
    random.seed(tohum)
    k = {.7: '', 1.1: '', 1.6: ''}
    x = x0 + ara / 2
    while x < x1:
        k[random.choice(list(k))] += f'M{s(x)} {s(y0 + random.random() * 2)}V{s(y1)}'
        x += ara
    return k


def kubbe(cx, y0, y1, R, n=27, sivri=.5):
    """Boylam çizgileriyle kubbe: kenara doğru sıklaşır, hacim öyle görünür."""
    k = {.7: '', 1.1: '', 1.6: ''}
    for i in range(n):
        a = -88 + 176 * i / (n - 1)
        P = []
        for j in range(17):
            t = j / 16
            w = R * math.sqrt(max(0, 1 - (1 - t) ** 2)) ** (2 * sivri)
            P.append((cx + w * sin(rad(a)), y0 + (y1 - y0) * t))
        g = 1.6 if a > 30 else .7 if -45 < a < 5 else 1.1
        k[g] += 'M' + 'L'.join(f'{s(x)} {s(y)}' for x, y in P)
    return k


def birlestir(*K):
    o = {}
    for k in K:
        for g, d in k.items():
            o[g] = o.get(g, '') + d
    return o


def cizgi(K, renk):
    return ''.join(f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="{g}"/>' for g, d in K.items())


# ---------------------------------------------------------------- 69 ışıklı anıt
def anit():
    duvar = birlestir(
        tarama(122, 278, 214, 408, 2.5, 1), tarama(38, 122, 262, 408, 2.7, 2), tarama(278, 362, 262, 408, 2.7, 3),
        tarama(140, 260, 180, 214, 2.4, 4), tarama(189, 211, 60, 84, 2.4, 5), tarama(26, 40, 236, 408, 2.4, 6), tarama(360, 374, 236, 408, 2.4, 7),
        kubbe(200, 84, 180, 63, 35), kubbe(200, 47, 60, 12, 9), kubbe(80, 226, 262, 27, 17), kubbe(320, 226, 262, 27, 17), kubbe(33, 222, 236, 8, 7), kubbe(367, 222, 236, 8, 7))
    y = ''
    for x0, x1, yy in ((116, 284, 214), (116, 284, 220), (134, 266, 180), (134, 266, 185), (32, 122, 262), (278, 368, 262), (32, 122, 268), (278, 368, 268), (32, 122, 326), (278, 368, 326), (184, 216, 84), (24, 42, 236), (358, 376, 236)):
        y += f'M{x0} {yy}H{x1}'
    ic = kemer(200, 412, 76, 146)
    ic += ''.join(kemer(x, 412, 25, 70) for x in (61, 98, 302, 339)) + ''.join(kemer(x, 318, 17, 36) for x in (61, 98, 302, 339)) + ''.join(kemer(x, 212, 8, 24) for x in range(152, 250, 16)) + kemer(200, 82, 9, 17)
    cerceve = ''.join(kemer(200, 412, 76 + q, 146 + q / 2) for q in (8, 15, 24)) + ''.join(kemer(x, 412, 33, 74) for x in (61, 98, 302, 339))
    mast = cz('M200 47V30M80 226V214M320 226V214M33 222V212M367 222V212', 1.4)
    return f'<g mask="url(#sm-anit)">{cizgi(duvar, "url(#sg-anit)")}<path d="{y}" fill="none" stroke="url(#sg-anit)" stroke-width="1.8"/>' \
        f'<path d="{cerceve}" fill="none" stroke="url(#sg-anit)" stroke-width="1.5"/><path d="{ic}" fill="url(#sg-ic)"/></g>' \
        f'<g filter="url(#sf-isik)" mask="url(#sm-anit2)"><path d="{ic}" fill="#fff"/></g>' + mast + p(yildiz(200, 22, 10, 4.2)) + ''.join(p(parilti(x, y, 5, 3.4)) for x, y in ((80, 209), (320, 209)))


# ---------------------------------------------------------------- 70 manzara
def bulut_seridi(x, y, w, h):
    return serit(bez((x, y), (x + w * .3, y - h), (x + w * .6, y + h * .6), (x + w, y - h * .2), n=16), [0, h * .9, h * 1.3, h * .6, 0])


def manzara():
    d = f'<rect width="400" height="520" fill="url(#sg-gok)"/>{p(daire(270, 118, 84), fill="#fff", fill_opacity=.2)}{p(daire(240, 96, 13) + daire(300, 150, 19) + daire(292, 84, 8) + daire(236, 146, 7), fill="#fff", fill_opacity=.16)}'
    d += p('M212 250L262 158L284 184L316 92L352 168L370 150L420 262V360H200Z', fill=L4)
    d += p('M316 92L352 168L338 214L322 186L306 232L296 178Z M262 158L284 184L276 214L262 196L246 230L240 200Z', fill='#fff', fill_opacity=.82)
    d += p('M316 92L322 186L306 232L302 360H352L338 214L352 168Z', fill=L6, fill_opacity=.35)
    d += p(bulut_seridi(-30, 206, 250, 26) + bulut_seridi(150, 262, 290, 24) + bulut_seridi(-20, 288, 210, 18), fill='#fff', fill_opacity=.78)
    d += p('M-10 330C50 290 110 292 170 318C230 342 300 296 410 306V530H-10Z', fill=L2)
    d += p('M-10 372C70 334 130 360 200 366C270 372 330 336 410 348V530H-10Z', fill=L4)
    d += p('M-10 424C60 384 150 404 220 416C290 426 350 392 410 398V530H-10Z', fill=L6)
    d += p('M-10 476C80 438 180 462 250 468C310 472 360 452 410 450V530H-10Z', fill=N1)
    yol = serit(bez((206, 530), (150, 480), (270, 440), (214, 400), (190, 384), (232, 374), (226, 362), n=12), [58, 34, 20, 10, 6])
    d += p(yol, fill=L1, fill_opacity=.75)
    random.seed(8)
    ot = ''.join(serit(bez((x, y), (x + 1, y - 6), (x + q, y - 11), (x + q * 2, y - 15), n=5), [2.4, 1.6, 0]) for x, y, q in ((random.uniform(0, 400), random.uniform(486, 520), random.uniform(-4, 4)) for _ in range(46)))
    d += p(ot, fill=L3)
    d += p(''.join(parilti(x, y, r, r * .7) for x, y, r in ((374, 60, 7), (386, 150, 4), (222, 28, 4.5))), fill='#fff')
    return d


# ---------------------------------------------------------------- 73 ipek
def karis(a, b, t):
    return '#' + ''.join(f'{round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t):02x}' for i in (1, 3, 5))


def ipek():
    """Yan yana akan kumaş kıvrımları. Her kıvrım ince şeritlere bölünür: ışık ve gölge kıvrımı izler."""
    def kenar(i):
        o = i * 62 - 252
        return bez((o, -20), (o + 120 + 14 * sin(i), 50), (o + 26 + 18 * cos(i * 1.7), 120), (o + 128, 178), (o + 214 + 10 * sin(i * 2), 228), (o + 176, 268), (o + 250, 330), n=7)
    W = '#ffffff'
    ton = [(L4, L1, W, L1), (L2, L1, W, L1), (L4, L1, W, L2), (L3, L1, W, L1), (L6, L2, L1, L2), (L2, L1, W, L1), (N3, N1, L5, N1), (L3, L1, W, L1), (L2, L1, W, L2), (L6, L3, L2, L3), (L3, L1, W, L1)]
    dur, d = (0, .3, .62, 1), f'<rect width="420" height="300" fill="{L1}"/>'
    for i, r in enumerate(ton):
        P, Q = kenar(i), kenar(i + 1)
        for k in range(13):
            u, v, q = k / 13, min(1, (k + 1.5) / 13), (k + .5) / 13
            j = 0 if q < dur[1] else 1 if q < dur[2] else 2
            f = (q - dur[j]) / (dur[j + 1] - dur[j])
            ara = lambda w: [(a[0] * (1 - w) + b[0] * w, a[1]) for a, b in zip(P, Q)]
            A, C = ara(u), ara(v)
            d += f'<path d="{yol(A)}L{yol(C[::-1])[1:]}Z" fill="{karis(r[j], r[j + 1], f * f * (3 - 2 * f))}"/>'
    return d


def yol(P):
    d = f'M{s(P[0][0])} {s(P[0][1])}'
    for i in range(1, len(P) - 1):
        d += f'Q{s(P[i][0])} {s(P[i][1])} {s((P[i][0] + P[i + 1][0]) / 2)} {s((P[i][1] + P[i + 1][1]) / 2)}'
    return d + f'L{s(P[-1][0])} {s(P[-1][1])}'


# ---------------------------------------------------------------- 75 raket ve saha
def saha_cizgi():
    """300×150 birimlik kort çizgileri; dönüşümle eğilir."""
    return 'M0 0H300V150H0ZM0 20H300M0 130H300M75 20V130M225 20V130M75 75H225M0 75H7M300 75H293'


def noktalar(tohum, n, x0, x1, y0, y1, adim=22):
    random.seed(tohum)
    xs = [x0 + i * adim for i in range(int((x1 - x0) / adim) + 1)]
    return p(''.join(daire(random.choice(xs), random.uniform(y0, y1), random.choice([1.3, 1.9, 2.6])) for _ in range(n)), fill='#fff', fill_opacity=.9)


def top(x, y, r):
    return p(daire(x + r * .9, y + r * .75, r), fill=N3, fill_opacity=.55, filter='url(#sf-golge)') + p(daire(x, y, r), fill='url(#sg-top)') \
        + p(f'M{s(x - r * .35)} {s(y - r * .93)}Q{s(x + r * .5)} {s(y)} {s(x - r * .35)} {s(y + r * .93)}M{s(x + r * .55)} {s(y - r * .82)}Q{s(x + r * .1)} {s(y - r * .1)} {s(x + r * .98)} {s(y + r * .2)}', fill='none', stroke=L4, stroke_width=1.6)


def oyuncu(x, y, k, ters=False):
    """Yıldız başlı küçük oyuncu, gölgesi sağa düşer."""
    g = serit([(0, -13), (0, -2)], [8, 6]) + serit([(-1, -3), (-4, 4), (-7, 11)], [4, 3.4, 2]) + serit([(1, -3), (4, 4), (6, 11)], [4, 3.4, 2]) + serit([(2, -11), (8, -8), (13, -13)], [3.4, 2.8, 2]) + serit([(-2, -11), (-7, -6), (-9, -1)], [3.4, 2.8, 2])
    r = cz('M13 -13L17 -17', 1.4) + '<ellipse cx="20.500" cy="-21" rx="4.6" ry="5.800" transform="rotate(42 20.500 -21)" fill="none" stroke="#fff" stroke-width="1.300"/>'
    return f'<g transform="translate({x} {y}) scale({-k if ters else k} {k})" color="#fff"><ellipse cx="9" cy="12" rx="13" ry="3.400" fill="{N3}" fill-opacity=".5"/>{p(g, fill="#fff")}{r}{p(yildiz(0, -20, 8, 3.5), fill="#fff")}</g>'


def raket():
    kort = f'<g transform="translate(248 26) rotate(56) scale(.92)"><path d="{saha_cizgi()}" fill="none" stroke="#fff" stroke-width="2.200" stroke-opacity=".92"/></g>'
    kafa = 'cx="245" cy="162" rx="112" ry="150" transform="rotate(38 245 162)"'
    file_ = p('M168 122L300 196V212L168 138Z', fill='url(#s-file)') + cz('M168 122L300 196', 2.6).replace('currentColor', '#fff') + cz('M168 118V142M300 192V216', 2.4).replace('currentColor', N3)
    sap = serit([(128, 312), (104, 342), (76, 378), (40, 424)], [24, 30, 34, 38])
    kol = serit(bez((114, 216), (108, 250), (118, 288), (124, 322), n=8), [10, 11, 14]) + serit(bez((224, 302), (190, 304), (154, 312), (122, 328), n=8), [10, 11, 14])
    golge = f'<g filter="url(#sf-golge)" opacity=".55" transform="translate(-26 34)"><ellipse {kafa} fill="none" stroke="{N3}" stroke-width="20"/><path d="{sap}{kol}" fill="{N3}"/></g>'
    return f'<rect width="400" height="400" fill="url(#sg-zemin)"/>{golge}<ellipse {kafa} fill="url(#sg-kort)"/><g clip-path="url(#sc-raket)">{kort}</g>{file_}' \
        f'<ellipse {kafa} fill="none" stroke="{N3}" stroke-width="17"/><ellipse {kafa} fill="none" stroke="{L4}" stroke-width="2" stroke-opacity=".8"/>{p(kol, fill=N3)}{p(sap, fill=N3)}' \
        + cz('M103 323L125 340M97 331L119 348', 3).replace('currentColor', L1) + ''.join(cz(f'M{84 - i * 13} {348 + i * 17}l24 18', 1.6, stroke_opacity='.5').replace('currentColor', L3) for i in range(5)) \
        + oyuncu(200, 196, 1.15) + oyuncu(312, 98, .92, True) + oyuncu(258, 262, 1.2, True) + top(196, 336, 17) + noktalar(5, 74, 236, 398, 8, 392, 18) + cz('M0 372H400', .8, stroke_dasharray='3 4', stroke_opacity='.5').replace('currentColor', '#fff')


def ada(no, P, don, kx, ky, k):
    d = yumusak(P)
    yan = ''.join(f'<path d="{d}" transform="translate(0 {i * 3})" fill="{N2 if i > 5 else "#0a0f96"}"/>' for i in range(16, 0, -1))
    return f'<g>{yan}<path d="{d}" fill="url(#sg-ada)"/><path d="{d}" fill="none" stroke="{L2}" stroke-opacity=".45" stroke-width="1.200"/></g><clipPath id="sc-ada{no}"><path d="{d}"/></clipPath><g clip-path="url(#sc-ada{no})"><g transform="translate({kx} {ky}) matrix({s(k * .92)} {s(k * -.34)} {s(k * .5)} {s(k * .62)} 0 0) rotate({don})"><path d="{saha_cizgi()}" fill="none" stroke="#fff" stroke-width="2.200" stroke-opacity=".85"/></g></g>'


def adalar():
    A = ada(1, [(-60, -40), (150, -40), (196, 10), (176, 78), (150, 128), (70, 146), (-60, 118)], 0, -72, 66, .74)
    B = ada(2, [(250, 86), (330, 56), (470, 60), (470, 250), (340, 262), (270, 232), (226, 182), (206, 126)], 0, 246, 188, .72)
    C = ada(3, [(-60, 222), (70, 206), (172, 236), (226, 296), (206, 372), (150, 440), (-60, 440)], 0, -66, 352, .82)
    return f'<rect width="400" height="400" fill="{N3}"/><rect width="400" height="400" fill="url(#s-dikey)"/>{A}{B}{C}' + oyuncu(96, 40, 1.1) + oyuncu(52, 98, 1.15, True) + oyuncu(318, 100, 1.1, True) + oyuncu(342, 204, 1.2) + oyuncu(60, 268, 1.2) + oyuncu(116, 336, 1.25, True) \
        + top(208, 78, 13) + noktalar(9, 88, 130, 392, 4, 396, 20) + cz('M0 158H400M0 372H400', .8, stroke_dasharray='3 4', stroke_opacity='.45').replace('currentColor', '#fff')


# ---------------------------------------------------------------- 77 kedi ve çevresi
def kedi():
    g = serit(bez((352, 116), (320, 96), (262, 150), (214, 206), n=18), [66, 86, 78, 64])
    g += serit(bez((352, 112), (396, 150), (346, 210), (372, 288), n=16), [58, 58, 28, 18]) + serit([(366, 286), (380, 292), (396, 292)], [17, 15, 9])
    g += serit(bez((330, 130), (352, 190), (308, 226), (326, 288), n=16), [50, 46, 25, 17]) + serit([(321, 286), (334, 292), (350, 292)], [16, 14, 9])
    g += serit(bez((228, 196), (206, 240), (168, 274), (112, 284), n=16), [54, 34, 21, 15]) + serit([(118, 283), (104, 286), (90, 287)], [15, 15, 9])
    g += serit(bez((244, 204), (232, 256), (196, 286), (146, 296), n=16), [46, 32, 20, 15]) + serit([(152, 295), (138, 298), (124, 299)], [15, 15, 9])
    g += serit(bez((356, 124), (424, 100), (420, 50), (392, 30), (370, 14), (378, -8), (402, 2), n=14), [30, 22, 20, 18, 13])
    g += daire(350, 111, 39) + daire(402, 1.5, 6.4) + daire(236, 206, 30)
    bas = '<ellipse cx="176" cy="178" rx="50" ry="42"/>' + p('M132 160C128 136 132 118 138 112C150 118 164 130 170 142ZM186 140C196 128 212 118 224 116C228 126 226 146 220 164Z')
    yuz = p('M148 178Q158 166 170 180Q158 189 148 178ZM184 180Q196 166 206 178Q196 189 184 180Z', fill='var(--kagit,#fff)') + '<ellipse cx="160" cy="178.500" rx="2.600" ry="6"/><ellipse cx="195" cy="178.500" rx="2.600" ry="6"/>'
    yuz += '<g fill="none" stroke="var(--kagit,#fff)" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"><path d="M173 193H181L177 197ZM177 197V201M177 201Q171 207 166 202M177 201Q183 207 188 202"/></g>' + cz('M124 190L100 185M126 198L102 201M228 190L252 185M226 198L250 201', 1.8)
    yuz += p('M143 130L149 146L160 140ZM214 132L209 148L198 142Z', fill='var(--kagit,#fff)', fill_opacity=.35) + p(parilti(177, 152, 9, 6), fill='var(--kagit,#fff)')
    return p(g) + bas + yuz


def karalama():
    """Kedinin çevresi: ev, çit, güneş, dallar, yumak, mama, çiçek. İnce kalem, aynı kalınlık."""
    ev = 'M52 98V50M132 98V50M40 54L92 14L144 54L136 60L92 27L48 60ZM52 98H132M78 98V80A14 14 0 0 1 106 80V98M92 44C89 38 81 41 84 48L92 55L100 48C103 41 95 38 92 44Z'
    cit = ''.join(f'M{x} 98V74L{x + 5} 68L{x + 10} 74V98Z' for x in (2, 15, 28, 146, 159, 172, 185)) + 'M0 82H42M144 82H197'
    gunes = 'M232 40a13 13 0 1 0 26 0a13 13 0 1 0-26 0' + ''.join(f'M{s(245 + 19 * cos(rad(i * 45)))} {s(40 + 19 * sin(rad(i * 45)))}L{s(245 + 27 * cos(rad(i * 45)))} {s(40 + 27 * sin(rad(i * 45)))}' for i in range(8))
    def dal(x, y, k, b):
        P = bez((x, y), (x + 4 * b, y - 16 * k), (x + 2 * b, y - 34 * k), (x + 12 * b, y - 52 * k), n=8)
        d = 'M' + 'L'.join(f'{s(a)} {s(c)}' for a, c in P)
        for i in (3, 5, 7):
            a, c = P[i]
            for q in (-1, 1):
                d += f'M{s(a)} {s(c)}Q{s(a + q * 11 * k)} {s(c - 2 * k)} {s(a + q * 14 * k)} {s(c - 13 * k)}Q{s(a + q * 3 * k)} {s(c - 12 * k)} {s(a)} {s(c)}'
        return d
    yumak = 'M28 206a20 20 0 1 0 40 0a20 20 0 1 0-40 0M31 196Q48 186 66 200M29 206Q48 194 68 210M34 220Q42 198 62 192M44 226Q48 206 66 200M66 216C82 226 70 240 86 242C98 243 96 232 106 234'
    kule = 'M10 150H58M14 150V144H54V150M30 144V116H38V144M8 116H48V110H8ZM30 110V126'
    mama = 'M22 286L28 266H72L78 286ZM28 266Q50 256 72 266M44 277h12M46 274v6M54 274v6'
    cicek = lambda x, y, r: ''.join(f'M{s(x)} {s(y)}Q{s(x + r * 1.5 * cos(rad(a - 26)))} {s(y + r * 1.5 * sin(rad(a - 26)))} {s(x + r * 1.25 * cos(rad(a)))} {s(y + r * 1.25 * sin(rad(a)))}Q{s(x + r * 1.5 * cos(rad(a + 26)))} {s(y + r * 1.5 * sin(rad(a + 26)))} {s(x)} {s(y)}' for a in range(0, 360, 60))
    cz_ = cz(ev + cit + gunes + dal(20, 62, .8, -1) + dal(180, 62, .8, 1) + yumak + mama + cicek(300, 38, 11) + cicek(454, 214, 13) + 'M454 230Q450 262 446 296M446 270Q432 262 430 248Q444 252 446 270', 1.9)
    pati = lambda x, y, k: daire(x, y, 4.6 * k) + ''.join(daire(x + 7.4 * k * cos(rad(a)), y + 7.4 * k * sin(rad(a)), 1.9 * k) for a in (-145, -108, -72, -35))
    return cz_ + p(pati(96, 146, 1) + pati(118, 128, .9) + pati(76, 166, .8)) + ''.join(cz(parilti(x, y, r, r * .7), 1.7) for x, y, r in ((334, 40, 10), (10, 246, 9), (416, 292, 8))) + p(yildiz(22, 126, 8, 3.6, don=10) + yildiz(290, 292, 7, 3.2, don=-12))


# ---------------------------------------------------------------- 78 bulut
def bulutlar():
    random.seed(21)
    K = []
    def kume(x, y, w, h, n):
        """Altı düz, üstü kabarık küme: tepeye yaklaştıkça puflar küçülür."""
        for _ in range(n):
            a, q = random.uniform(0, 180), random.random() ** .6
            K.append((x + w / 2 * q * cos(rad(a)), y - h * q * sin(rad(a)), h * random.uniform(.17, .3) * (1.35 - .6 * q)))
    kume(110, 560, 560, 230, 70)
    kume(420, 580, 420, 130, 34)
    kume(1000, 560, 560, 260, 74)
    kume(720, 584, 420, 120, 34)
    kume(60, 150, 330, 90, 30)
    kume(1060, 170, 330, 104, 32)
    for a in range(0, 360, 6):
        q = random.uniform(.98, 1.22)
        K.append((550 + 176 * q * cos(rad(a)), 262 + 124 * q * sin(rad(a)), random.uniform(30, 58)))
    K.sort(key=lambda k: k[1] + k[2] * .5)
    pufler = ''.join(f'<circle cx="{s(x)}" cy="{s(y)}" r="{s(r)}"/>' for x, y, r in K)
    ic = yumusak([(550 + 132 * cos(rad(a)) * (1 + .1 * sin(rad(a * 5))), 262 + 84 * sin(rad(a)) * (1 + .12 * cos(rad(a * 7)))) for a in range(0, 360, 9)])
    goz = ''.join(f'<g><ellipse cx="{x}" cy="252" rx="25" ry="31" fill="#fff"/><circle cx="{x + 5}" cy="256" r="13" fill="{N1}"/><circle cx="{x + 9}" cy="250" r="4.200" fill="#fff"/></g>' for x in (514, 586))
    parmak = ''.join(f'<rect x="{x}" y="{y}" width="19" height="40" rx="9.500" fill="#fff" stroke="{L4}" stroke-width="2"/>' for x, y in ((474, 318), (494, 324), (514, 330), (572, 326), (592, 318), (612, 308)))
    ism = p(''.join(parilti(x, y, r, r * .66) for x, y, r in ((470, 226, 7), (640, 222, 6), (626, 300, 5), (550, 200, 6))), fill=L1)
    return f'<rect width="1100" height="560" fill="url(#sg-bgok)"/><g filter="url(#sf-bulut)" fill="url(#sg-puf)">{pufler}</g>' \
        f'{p(ic, fill="url(#sg-gece)", stroke="#fff", stroke_width=15, stroke_linejoin="round", paint_order="stroke")}{ism}{goz}{parmak}'


# ---------------------------------------------------------------- 83 rüzgârlı gök ve kapı
def agac(x, y, k, t):
    random.seed(t)
    return yumusak([(x + k * (74 + 12 * random.uniform(-1, 1)) * cos(rad(a)), y + k * (44 + 9 * random.uniform(-1, 1)) * sin(rad(a))) for a in range(0, 360, 24)]) + ''.join(daire(x + k * random.uniform(-66, 66), y + k * random.uniform(-38, 14), k * random.uniform(20, 32)) for _ in range(9))


def kapi():
    """Üç kemerli kapı, tepesinde yıldız. 0,0 orta alt."""
    K = birlestir(tarama(-150, 150, -196, 0, 3, 11), tarama(-138, 138, -236, -204, 3, 12), tarama(-60, 60, -262, -240, 3, 13))
    zemin = 'M-150 0V-196H-162V-206H-138V-236H-146V-244H-60V-262H-68V-270H68V-262H60V-244H146V-236H138V-206H162V-196H150V0Z'
    yat = 'M-162 -196H162M-162 -206H162M-146 -236H146M-146 -244H146M-68 -262H68M-68 -270H68M-150 -112H-52M52 -112H150'
    kemerler = kemer(0, 0, 84, 158) + kemer(-101, 0, 46, 96) + kemer(101, 0, 46, 96)
    cer = ''.join(kemer(0, 0, 84 + q, 158 + q / 2) for q in (8, 16)) + ''.join(kemer(x, 0, 54, 100) for x in (-101, 101))
    mad = ''.join(daire(x, -150, 15) + daire(x, -150, 9) for x in (-101, 101)) + ''.join(kemer(x, -210, 8, 20) for x in range(-126, 127, 18))
    return f'<path d="{zemin}" fill="#eef0ff"/>{cizgi(K, "url(#sg-kapi)")}<path d="{yat}{cer}{mad}" fill="none" stroke="{N1}" stroke-width="1.700"/><path d="{kemerler}" fill="url(#sg-kapi2)"/>' \
        + p(daire(0, -272, 7) + 'M-2.500 -268V-310H2.500V-268Z' + yildiz(0, -314, 29, 12.4), fill='#fff') + ''.join(p(yildiz(x, -258, 14, 6, don=d) , fill='#fff') for x, d in ((-118, -10), (118, 10)))


def ruzgar():
    d = '<rect width="1100" height="620" fill="url(#sg-rgok)"/>'
    B = [((-40, 90), (260, 210), (420, 220), (560, 214), [6, 34, 18, 0], .2), ((-40, 170), (220, 300), (430, 270), (600, 262), [4, 40, 20, 0], .16), ((-40, 330), (180, 400), (360, 330), (520, 330), [10, 44, 16, 0], .14),
         ((1140, 60), (900, 190), (720, 190), (590, 210), [8, 38, 18, 0], .2), ((1140, 200), (930, 300), (760, 260), (600, 280), [6, 44, 20, 0], .15), ((1140, 330), (900, 420), (740, 340), (610, 350), [8, 40, 14, 0], .13), ((300, -20), (420, 90), (640, 110), (820, -20), [4, 26, 22, 4], .13)]
    for a, b, c, e, w, o in B:
        d += p(serit(bez(a, b, c, e, n=22), w), fill='#fff', fill_opacity=o)
    d += p(''.join(parilti(x, y, r, r * .66) for x, y, r in ((190, 60, 9), (930, 120, 10), (330, 130, 5), (780, 60, 6), (88, 250, 6), (1010, 260, 6))), fill='#fff')
    d += p(agac(60, 488, 1.5, 1) + agac(214, 508, 1.15, 2) + agac(1040, 488, 1.5, 3) + agac(884, 508, 1.15, 4), fill=L1)
    d += p(agac(140, 548, 1.2, 5) + agac(330, 556, .9, 6) + agac(960, 548, 1.2, 7) + agac(770, 556, .9, 8), fill=L2)
    d += f'<g transform="translate(550 604) scale(.86)">{kapi()}</g>'
    d += p(agac(30, 600, 1.3, 9) + agac(236, 610, 1, 10) + agac(1070, 600, 1.3, 11) + agac(864, 610, 1, 12), fill=L6)
    return d + '<rect y="430" width="1100" height="190" fill="url(#sg-alt)"/>'


def erime():
    """Piksel erime: üstte dolu, aşağı indikçe seyrelen kareler. 40×14 kare, yan yana döşenir."""
    random.seed(12)
    d = ''
    for y in range(14):
        o, x = (1 - y / 14) ** 1.35, 0
        dolu = [y == 0 or random.random() < o for _ in range(40)]
        while x < 40:
            if dolu[x]:
                a = x
                while x < 40 and dolu[x]:
                    x += 1
                d += f'M{a * 10} {y * 10}h{(x - a) * 10}v10h{-(x - a) * 10}z'
            else:
                x += 1
    return p(d, shape_rendering='crispEdges')


# ---------------------------------------------------------------- 104, 105 çayır
def tepe_yolu(y0, dalga, W=1100, H=700, adim=22):
    f = lambda x: y0 + sum(a * sin(x * w + q) for a, w, q in dalga)
    return f, 'M0 ' + str(H) + ''.join(f'L{x} {s(f(x))}' for x in range(0, W + adim, adim)) + f'V{H}Z'


def ot(f, y1, n, boy, tohum, W=1100):
    """Tepenin üstünü kısa otlarla kaplar. Uzakta sık ve küçük, yakında seyrek ve uzun: derinlik böyle görünür."""
    random.seed(tohum)
    K = ['', '', '']
    for i in range(n):
        t = random.random() ** .8
        x = random.random() * W
        y = f(x) + (y1 - f(x)) * t
        h = boy * (.35 + t) * (.7 + random.random() * .6)
        K[i % 3] += f'M{x:.0f} {y:.0f}q{(random.random() - .5) * h * .3:.1f} {-h * .6:.1f} {(random.random() - .4) * h * .8:.1f} {-h:.1f}'
    return K


def cayir():
    u, uy = tepe_yolu(392, ((34, .0052, 2.1), (12, .013, .4)))
    o, oy = tepe_yolu(440, ((52, .0061, 4.1), (14, .015, 1.7)))
    y_, yy = tepe_yolu(540, ((40, .0049, .7), (10, .017, 2.9)))
    bul = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#fff" fill-opacity="{q}"/>' for x, y, a, b, q in ((210, 130, 190, 20, .34), (330, 112, 120, 15, .3), (820, 210, 230, 17, .32), (930, 192, 130, 14, .3), (560, 300, 300, 14, .3)))
    k = '<rect width="1100" height="700" fill="url(#sg-cgok)"/><g filter="url(#sf-golge)">' + bul + '</g>'
    for yol, dolgu, kk, w, renk in ((uy, 'url(#sg-c1)', ot(u, 520, 520, 6, 1), .9, (L2, L1, L5)), (oy, 'url(#sg-c2)', ot(o, 640, 1100, 11, 2), 1.2, (L4, L2, N1)), (yy, 'url(#sg-c3)', ot(y_, 716, 1300, 26, 3), 1.7, (L5, L3, N2))):
        k += f'<path d="{yol}" fill="{dolgu}"/>' + ''.join(f'<path d="{d}" fill="none" stroke="{r}" stroke-width="{w}" stroke-linecap="round" stroke-opacity=".8"/>' for d, r in zip(kk, renk))
    return k


# ---------------------------------------------------------------- 103 flu çiçek
def cicek():
    k = f'<rect width="400" height="480" fill="url(#sg-cic)"/><g filter="url(#sf-yaprak)">'
    yaprak = [((200, 330), (150, 260), (60, 230), (-30, 40), '#fff', 70, .9), ((196, 320), (150, 210), (90, 120), (70, -40), L1, 62, .95), ((200, 316), (185, 200), (170, 90), (190, -50), '#fff', 58, .9), ((204, 318), (240, 200), (300, 110), (300, -40), L1, 66, .9),
              ((206, 326), (270, 250), (370, 190), (430, 50), '#fff', 54, .85), ((198, 326), (120, 290), (50, 300), (-30, 250), L2, 46, .8), ((206, 328), (290, 300), (360, 310), (430, 260), L2, 44, .7)]
    for a, b, c, d, r, w, q in yaprak:
        k += p(serit(bez(a, b, c, d, n=16), [8, w, w * .8]), fill=r, fill_opacity=q)
    for a, b, c, d, w in (((200, 334), (172, 230), (120, 130), (120, -30), 13), ((202, 330), (215, 210), (240, 110), (246, -30), 15), ((200, 336), (140, 270), (40, 200), (-20, 130), 10), ((204, 334), (270, 270), (350, 220), (420, 150), 11)):
        k += p(serit(bez(a, b, c, d, n=16), [4, w, w * 1.6]), fill=L6, fill_opacity=.72)
    k += p(serit(bez((200, 270), (190, 340), (206, 400), (200, 500)), [30, 44, 26]), fill=N3) + p(serit(bez((222, 330), (232, 380), (234, 430), (238, 500)), [6, 26, 40]), fill=L3)
    return k + '</g><rect width="400" height="480" fill="url(#sg-cic2)"/>'


# ---------------------------------------------------------------- 129 flu tavşan, içinde uyuyan net tavşan
def tavsan():
    k = '<rect width="400" height="560" fill="url(#sg-tgok)"/>'
    # büyük tavşan: önce koyu hale, sonra açık gövde; ikisi de flu
    govde = 'M96 372C58 300 84 214 160 198C226 184 262 214 276 246C318 238 366 262 372 318C378 372 340 416 290 414C262 440 216 446 178 440C140 436 112 408 96 372Z'
    kulak = 'M286 262C254 214 204 148 196 104C240 112 304 168 326 226C332 246 322 262 306 266Z'
    kulak2 = 'M300 268C254 250 190 238 142 240C166 270 238 304 300 306Z'
    k += f'<g filter="url(#sf-tav1)">{p(govde, fill=L3)}{p(kulak, fill=L3)}<circle cx="82" cy="212" r="28" fill="{L1}"/><ellipse cx="196" cy="456" rx="88" ry="20" fill="{L3}"/><ellipse cx="58" cy="468" rx="66" ry="28" fill="{L3}"/><circle cx="136" cy="482" r="15" fill="{L1}"/></g>'
    k += f'<g filter="url(#sf-tav2)">{p(govde, fill="url(#sg-tav)")}{p(kulak, fill="url(#sg-kulak)")}{p(kulak2, fill="url(#sg-kulak2)")}<ellipse cx="318" cy="340" rx="42" ry="52" fill="#fff" fill-opacity=".34"/></g>'
    k += '<g filter="url(#sf-tav3)"><ellipse cx="322" cy="318" rx="12" ry="6" fill="#fff" fill-opacity=".9"/></g>'
    # küçük tavşan: net, yumuşak gölgeli
    k += '<g transform="translate(180 268) scale(1.12)">'
    k += p('M40 44C36 20 40 -2 52 -10C62 2 60 28 52 46Z', fill='url(#sg-kt)') + p('M46 -2C44 12 45 26 47 38C52 26 54 10 51 -2Z', fill=L1, fill_opacity=.55)
    k += p('M30 46C16 30 4 22 -4 20C-4 34 10 48 26 54Z', fill='url(#sg-kt)') + p('M4 26C8 36 16 44 25 49C22 40 14 31 4 26Z', fill=L1, fill_opacity=.55)
    k += p('M44 58C70 62 84 88 78 114C72 136 40 142 18 136C6 132 6 120 16 116C12 98 18 74 44 58Z', fill='url(#sg-kt)')
    k += '<circle cx="78" cy="122" r="8.500" fill="#fff"/>'
    k += p('M18 62C18 46 32 38 46 42C60 46 64 62 56 74C48 86 28 86 20 76C16 72 17 67 18 62Z', fill='url(#sg-kt2)')
    k += p('M22 100C12 100 2 106 0 114C8 118 22 116 32 110C40 106 38 98 30 98Z', fill='url(#sg-kt2)') + p('M34 96C40 104 34 112 24 114', fill='none', stroke=L1, stroke_width=1.6, stroke_linecap='round', stroke_opacity=.8)
    k += p('M27 64C30 68 35 68 38 65', fill='none', stroke=N3, stroke_width=2.2, stroke_linecap='round') + f'<ellipse cx="25" cy="73" rx="4.500" ry="2.800" fill="{L1}" fill-opacity=".6"/>'
    k += '</g>'
    for x, y, r, a in ((150, 292, 34, .7), (356, 176, 44, .95)):
        k += p(f'M{x} {y - r}C{x + r * .08:.1f} {y - r * .2:.1f} {x + r * .2:.1f} {y - r * .08:.1f} {x + r} {y}C{x + r * .2:.1f} {y + r * .08:.1f} {x + r * .08:.1f} {y + r * .2:.1f} {x} {y + r}C{x - r * .08:.1f} {y + r * .2:.1f} {x - r * .2:.1f} {y + r * .08:.1f} {x - r} {y}C{x - r * .2:.1f} {y - r * .08:.1f} {x - r * .08:.1f} {y - r * .2:.1f} {x} {y - r}Z', fill='#fff', fill_opacity=a)
    return k


# ---------------------------------------------------------------- 101 yağmurlu pencerede okuyan
def okuyan():
    random.seed(9)
    k = '<rect width="400" height="340" fill="url(#sg-oda)"/><rect x="118" y="-10" width="290" height="232" fill="url(#sg-cam2)"/>'
    k += '<g filter="url(#sf-golge)">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{q}"/>' for x, y, r, c, q in ((168, 60, 20, '#fff', .5), (232, 34, 13, L1, .7), (340, 70, 26, L1, .5), (372, 150, 18, '#fff', .45), (150, 140, 14, L2, .8), (300, 26, 10, '#fff', .6))) + '</g>'
    k += p('M118 74H400M254 -10V222', stroke=N3, stroke_width=5, fill='none')
    # damlalar
    d1 = ''.join(daire(120 + random.random() * 280, random.random() * 218, .7 + random.random() * 1.9) for _ in range(150))
    iz = ''.join(f'M{s(x)} {s(y)}q{s(random.random() * 3 - 1.5)} {s(h / 2)} 0 {s(h)}' for x, y, h in ((124 + random.random() * 270, random.random() * 150, 18 + random.random() * 46) for _ in range(26)))
    k += p(d1, fill='#fff', fill_opacity=.55) + p(iz, fill='none', stroke='#fff', stroke_opacity=.4, stroke_width=1.3, stroke_linecap='round')
    # raf ve kitaplar
    k += f'<rect x="0" y="-4" width="112" height="250" fill="{N3}"/>'
    for y in (52, 116, 180):
        x = 5
        while x < 98:
            w, h = random.choice((6, 8, 10, 13)), random.randint(34, 50)
            k += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="1" fill="{random.choice((L6, L5, L4, L2, N1, L1, L6))}"/>' + f'<path d="M{x + 1.5} {y - h + 7}h{w - 3}" stroke="#fff" stroke-opacity=".5"/>'
            x += w + random.choice((1, 1, 2, 5))
        k += f'<rect x="0" y="{y}" width="112" height="5" fill="{L6}"/>'
    # lamba ışığı
    k += f'<path d="M318 128L252 300H420V150Z" fill="{L1}" fill-opacity=".2" filter="url(#sf-golge)"/>' + p('M322 278V178Q322 134 352 130', fill='none', stroke=N2, stroke_width=6, stroke_linecap='round') + p('M302 279Q302 270 322 270T342 279Z', fill=N2) + p('M336 116L382 126L366 160L316 146Z', fill=L3) + p('M318 146L366 160L362 165L317 151Z', fill='#fff')
    # figür
    k += p('M128 300C124 236 146 206 190 202C238 200 262 234 262 300Z', fill='url(#sg-kazak)') + p('M170 214C176 224 206 226 214 212', fill='none', stroke=L1, stroke_width=5, stroke_linecap='round') \
        + f'<path d="M184 216V166H202V216Z" fill="{L1}"/>' + p(yildiz(193, 150, 56, 25, don=-7), fill='url(#sg-bas)', stroke='#fff', stroke_opacity=.75, stroke_width=1.6, stroke_linejoin='round') \
        + p('M171 160Q177 166 183 160M199 159Q205 165 211 159', fill='none', stroke=N2, stroke_width=3, stroke_linecap='round') + p('M187 172Q192 176 197 171', fill='none', stroke=N2, stroke_width=2.4, stroke_linecap='round')
    # masa, kitap, kollar
    k += f'<path d="M-10 278H410V350H-10Z" fill="{N2}"/><path d="M-10 278H410V285H-10Z" fill="{L4}"/>'
    k += p('M193 262C170 246 132 246 108 256L98 306C130 296 168 298 193 312C218 298 262 296 292 306L280 256C256 246 216 246 193 262Z', fill='#fff') + p('M193 262V312M193 262C170 246 132 246 108 256L98 306C130 296 168 298 193 312Z', fill=L1, fill_opacity=.55) \
        + p(''.join(f'M{116 - i * 2} {s(264 + i * 9)}Q150 {s(256 + i * 9)} 182 {s(268 + i * 9)}' for i in range(4)) + ''.join(f'M204 {s(268 + i * 9)}Q238 {s(256 + i * 9)} {272 + i * 2} {s(264 + i * 9)}' for i in range(4)), fill='none', stroke=L3, stroke_width=1.6, stroke_linecap='round')
    k += p(serit(bez((140, 246), (112, 270), (104, 286), (118, 296)), [30, 24, 15]) + serit(bez((250, 246), (278, 268), (288, 284), (274, 296)), [30, 24, 15]), fill=L6) + p(daire(119, 295, 9) + daire(273, 295, 9), fill=L1)
    k += ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="11" rx="2" fill="{c}"/><path d="M{x + 5} {y + 7.5}h{w - 12}" stroke="#fff" stroke-opacity=".6"/>' for x, y, w, c in ((10, 267, 74, L5), (16, 256, 62, L1), (8, 245, 70, L6))) + f'<path d="M334 262h32v22a10 10 0 0 1-10 10h-12a10 10 0 0 1-10-10Z" fill="#fff"/><path d="M366 268h5a6 6 0 0 1 0 13h-5" fill="none" stroke="#fff" stroke-width="3.500"/>'
    return k + p('M344 252q-4-6 0-11t0-11M355 252q-4-6 0-11t0-11', fill='none', stroke='#fff', stroke_opacity=.7, stroke_width=2, stroke_linecap='round')


# ---------------------------------------------------------------- 99, 100 kuşbakışı parkur
YOL_ = ((62, 214), (112, 190), (138, 262), (196, 262), (252, 262), (262, 214), (330, 232))
KUM_YERI = ((118, 300, 22, 11), (214, 214, 20, 9), (48, 288, 13, 17), (232, 312, 15, 8), (120, 506, 30, 14))


def cim_yolu():
    return serit(bez(*YOL_, n=18), [92, 78, 58, 66, 78]) + daire(64, 212, 46)


def parkur():
    random.seed(21)
    k = f'<rect width="320" height="600" fill="{N1}"/>'
    # açıklıklar
    for d, r in (('M-20 -20H150C160 60 90 96 20 92L-20 110Z', L6), ('M-20 430C60 380 150 400 200 450C250 500 330 470 340 440V620H-20Z', L6), ('M230 330C270 300 330 300 340 330V400C290 410 230 390 230 330Z', L6)):
        k += p(d, fill=r)
    k += p(serit(bez(*YOL_, n=18), [120, 104, 86, 92, 104]) + daire(64, 212, 60), fill=L6) + p(cim_yolu(), fill='url(#sg-cim)')
    k += '<g clip-path="url(#sc-cim)">' + p(''.join(f'M{x} 120L{x - 40} 330h11L{x + 11} 120Z' for x in range(20, 400, 22)), fill='#fff', fill_opacity=.13) + '</g>'
    kum = lambda cx, cy, rx, ry, t: tuylu_yumusak(cx, cy, rx, ry, t)
    k += p(''.join(kum(*q, i + 1) for i, q in enumerate(KUM_YERI)), fill='#fff', fill_opacity=.88) + p(''.join(kum(x + 1, y + 1, a * .66, b * .58, i + 6) for i, (x, y, a, b) in enumerate(KUM_YERI)), fill=L1)
    k += p(kum(262, 428, 52, 22, 9), fill=L2) + p(kum(262, 426, 42, 16, 9), fill=L1, fill_opacity=.7) + p('M236 424h20M262 432h22M244 416h12', fill='none', stroke='#fff', stroke_width=1.6, stroke_linecap='round')
    # ağaçlar: orman, seyrek ağaç
    orta = [q for q in bez(*YOL_, n=18)]
    uzak = lambda x, y: min(math.hypot(x - a, y - b) for a, b in orta)
    A = []
    for _ in range(1500):
        x, y = random.random() * 330 - 5, random.random() * 610 - 5
        u = uzak(x, y)
        acik = (y < 90 and x < 140) or (y > 440) or (x > 226 and 310 < y < 460)
        if u < 64 or math.hypot(x - 262, (y - 428) * 1.9) < 66 or any(math.hypot(x - a, (y - b) * c / d) < c + 9 for a, b, c, d in KUM_YERI) or (acik and random.random() > .07) or any(math.hypot(x - a, y - b) < 7 for a, b, _ in A):
            continue
        A.append((x, y, 4.6 + random.random() * 4.4))
    A.sort(key=lambda q: q[1])
    k += p(''.join(daire(x + 2.4, y + 3, r) for x, y, r in A), fill=N3, fill_opacity=.75)
    for i, c in enumerate((N2, '#0a14a0', L6)):
        k += p(''.join(daire(x, y, r) for j, (x, y, r) in enumerate(A) if j % 3 == i), fill=c)
    k += p(''.join(daire(x - r * .3, y - r * .35, r * .42) for x, y, r in A), fill=L4, fill_opacity=.75)
    P = [(x, y) for x, y in bez(*YOL_, n=30)]
    L, R = [], []
    for i, (x, y) in enumerate(P):
        a = rad(math.degrees(math.atan2(P[min(i + 1, len(P) - 1)][1] - P[max(i - 1, 0)][1], P[min(i + 1, len(P) - 1)][0] - P[max(i - 1, 0)][0])))
        w = 58 - 13 * sin(pi * i / (len(P) - 1))
        L.append((x - sin(a) * w, y + cos(a) * w)); R.append((x + sin(a) * w, y - cos(a) * w))
    x0, y0 = P[0]
    a0 = math.atan2(L[0][1] - y0, L[0][0] - x0)
    kap = [(x0 + 58 * cos(a0 + pi * i / 14), y0 + 58 * sin(a0 + pi * i / 14)) for i in range(1, 14)]
    k += p('M' + 'L'.join(f'{s(x)} {s(y)}' for x, y in L[:6:-1] + kap[2:] + R), fill='none', stroke='#fff', stroke_width=4.5, stroke_dasharray='1.6 3.6', stroke_linejoin='round')
    return k + p('M' + 'L'.join(f'{s(x)} {s(y)}' for x, y in P), fill='none', stroke='#fff', stroke_width=1.8, stroke_dasharray='1 5', stroke_linecap='round')


def tuylu_yumusak(cx, cy, rx, ry, tohum):
    r = random.Random(tohum)
    return yumusak([(cx + rx * (.8 + r.random() * .4) * cos(i * pi / 5), cy + ry * (.8 + r.random() * .4) * sin(i * pi / 5)) for i in range(10)])


def g(id_, *S, tur='0 0 0 1', birim=''):
    x1, y1, x2, y2 = tur.split()
    b = f' gradientUnits="userSpaceOnUse"' if birim else ''
    return f'<linearGradient id="{id_}"{b} x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">' + ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a != 1 else '') + '/>' for o, c, a in S) + '</linearGradient>'


CC = 'currentColor'
TANIM = ''.join([
    g('sg-anit', (0, CC, 1), (.55, CC, .92), (.8, L4, 1), (1, L2, 1), tur='0 20 0 412', birim=1),
    g('sg-ic', (0, N2, .96), (.55, N1, .9), (.78, L5, .95), (1, L1, 1), tur='0 266 0 410', birim=1),
    g('sg-solma', (0, '#fff', 1), (.62, '#fff', 1), (1, '#000', 1), tur='0 20 0 412', birim=1),
    g('sg-isikm', (0, '#000', 1), (.35, '#000', 1), (.8, '#fff', 1), (1, '#fff', .9), tur='0 260 0 412', birim=1),
    '<mask id="sm-anit" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="420"><rect width="400" height="420" fill="url(#sg-solma)"/></mask>',
    '<mask id="sm-anit2" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="430"><rect width="400" height="430" fill="url(#sg-isikm)"/></mask>',
    '<filter id="sf-isik" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter>',
    '<filter id="sf-golge" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="8"/></filter>',
    '<filter id="sf-bulut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="4" seed="4"/><feDisplacementMap in="SourceGraphic" scale="30" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="1.1"/></filter>',
    g('sg-gok', (0, L6, 1), (.42, L3, 1), (.7, L1, 1)), g('sg-bgok', (0, L6, 1), (.6, L4, 1), (1, L2, 1)), g('sg-rgok', (0, L6, 1), (.55, L4, 1), (1, L2, 1)),
    g('sg-gece', (0, N3, 1), (1, N1, 1)), g('sg-zemin', (0, L5, 1), (.5, L6, 1), (1, N1, 1), tur='0 0 1 1'), g('sg-kort', (0, L2, 1), (1, L5, 1), tur='1 0 0 1'), g('sg-ada', (0, L3, 1), (1, L6, 1), tur='1 0 0 1'),
    g('sg-kapi', (0, L4, 1), (1, N1, 1), tur='0 -270 0 0', birim=1), g('sg-kapi2', (0, N3, 1), (.6, N1, 1), (1, L4, 1), tur='0 -158 0 0', birim=1), g('sg-alt', (0, N2, 0), (1, N2, .92)),
    f'<radialGradient id="sg-top" cx=".35" cy=".3"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="{L1}"/></radialGradient>',
    f'<radialGradient id="sg-puf" cx=".5" cy=".5" fx=".4" fy=".26"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#fff"/><stop offset=".78" stop-color="#e2e6ff"/><stop offset=".93" stop-color="{L1}"/><stop offset="1" stop-color="{L1}" stop-opacity="0"/></radialGradient>',
    '<pattern id="s-file" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="skewY(29)"><path d="M0 0H5M0 0V5" stroke="#fff" stroke-opacity=".7" stroke-width=".9"/></pattern>',
    f'<pattern id="s-dikey" width="4" height="8" patternUnits="userSpaceOnUse"><path d="M1 0V8" stroke="{L6}" stroke-opacity=".28" stroke-width="1"/></pattern>',
    g('sg-cgok', (0, L6, 1), (.3, L4, 1), (.58, L1, 1)), g('sg-c1', (0, L1, 1), (.3, L3, 1), (1, L6, 1)), g('sg-c2', (0, L3, 1), (.35, L6, 1), (1, N1, 1)), g('sg-c3', (0, L6, 1), (.4, N1, 1), (1, N3, 1)),
    g('sg-cic', (0, L6, 1), (.5, L4, 1), (1, L1, 1), tur='0 0 .3 1'), g('sg-cic2', (0, L6, .3), (.4, L6, 0), (1, L1, .1)),
    g('sg-tgok', (0, N1, 1), (1, L6, 1)), g('sg-kt', (0, '#fff', 1), (.55, '#fff', 1), (1, L2, 1), tur='.2 0 .8 1'), g('sg-kt2', (0, '#fff', 1), (.6, '#fff', 1), (1, L2, 1)),
    f'<radialGradient id="sg-tav" cx=".56" cy=".6" r=".56"><stop offset="0" stop-color="#fff"/><stop offset=".42" stop-color="{L2}"/><stop offset=".78" stop-color="{L1}"/><stop offset="1" stop-color="{L3}"/></radialGradient>',
    g('sg-kulak', (0, L3, 1), (1, L2, 1), tur='.1 0 .9 1'), g('sg-kulak2', (0, L3, 1), (.6, L1, 1), (1, L2, 1), tur='0 0 1 .3'),
    *(f'<filter id="sf-tav{i}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{r}"/></filter>' for i, r in ((1, 17), (2, 9), (3, 3))),
    '<filter id="sf-yaprak" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="8 11"/></filter>',
    g('sg-oda', (0, N1, 1), (1, N3, 1)), g('sg-cam2', (0, N1, 1), (.6, L6, 1), (1, L3, 1)), g('sg-kazak', (0, L3, 1), (1, L6, 1)), g('sg-bas', (0, '#fff', 1), (1, L1, 1)), g('sg-cim', (0, L2, 1), (1, L4, 1), tur='0 0 1 1'),
    f'<clipPath id="sc-cim"><path d="{cim_yolu()}"/></clipPath>',
    '<clipPath id="sc-raket"><ellipse cx="245" cy="162" rx="112" ry="150" transform="rotate(38 245 162)"/></clipPath>',
])

SAHNE = {
    's-monument': ('0 0 400 420', anit), 's-hills': ('0 0 400 520', manzara), 's-silk': ('0 0 400 260', ipek), 's-racket': ('0 0 400 400', raket), 's-islands': ('0 0 400 400', adalar),
    's-cat': ('0 -14 480 320', lambda: karalama() + kedi()), 's-clouds': ('0 0 1100 560', bulutlar), 's-wind': ('0 0 1100 620', ruzgar), 's-dissolve': ('0 0 400 140', erime),
    's-meadow': ('0 0 1100 700', cayir), 's-flower': ('0 0 400 480', cicek), 's-reader': ('0 0 400 340', okuyan), 's-course': ('0 0 320 600', parkur), 's-rabbit': ('0 0 400 560', tavsan),
}
KES = ' preserveAspectRatio="xMidYMid slice"'
KAPLA = {'s-hills', 's-silk', 's-racket', 's-islands', 's-clouds', 's-meadow', 's-flower', 's-reader', 's-course', 's-rabbit'}


def main():
    ic = TANIM + '\n' + '\n'.join(f'<symbol id="{k}" viewBox="{v}"{KES if k in KAPLA else KES.replace("YMid", "YMax") if k == "s-wind" else ""}>{f()}</symbol>' for k, (v, f) in SAHNE.items())
    svg = f'<svg data-set="sahneler" xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true"><defs>\n{ic}\n</defs></svg>'
    yol = KOK / 'assets/web/sahneler.svg'
    yol.write_text('<!-- ayse-design büyük sahneler. scripts/sahne.py üretir; elle düzenleme. Sayfaya bir kez göm, sonra <svg><use href="#s-hills"/></svg> -->\n' + svg + '\n', 'utf-8', newline='\n')
    print(f'{len(SAHNE)} sahne yazıldı, {yol.stat().st_size // 1024} KB')


if __name__ == '__main__':
    main()
