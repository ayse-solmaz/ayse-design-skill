"""Tek çizgi, birleşik el yazısı logo. Küçük harf, Türkçe harfler dahil.

    python scripts/elyazisi.py sakin                      # orta
    python scripts/elyazisi.py sakin --tarz ince --kuyruk # ince, eğik, sonda kuyruk
Tarzlar: orta, dolgun, ince, hizli. Çıktı: currentColor kullanan <svg>.

Harf bir nokta listesidir; kelimenin bütün noktalarından tek bir yumuşak eğri geçer, birleşim bu yüzden doğaldır.
K: keskin dönüş (kalem durup geri döner). L: kalem kalkar. Taban y=0, küçük harf boyu 1, uzun harf 2.
"""
import argparse
import math

K, L = 'K', 'L'
# ad: (noktalar, genişlik, giriş türü, çıkış yüksek mi, ek çizgiler). giriş: 'd' düz, 'o' yuvarlak karna değerek
KARIN = [(.77, .74), (.64, .94), (.43, 1.0), (.21, .85), (.10, .50), (.18, .15), (.40, .0), (.62, .13), (.76, .46), (.81, .96), K]   # a, d, g, q
ILMEK = [(.36, .84), (.55, 1.40), (.60, 1.82), (.46, 2.04), (.30, 1.84), (.23, 1.36)]          # b, f, h, k, l
KUYRUK = [(.75, .10), (.69, -.54), (.55, -.90), (.37, -1.0), (.21, -.84), (.27, -.54), (.60, -.14), (1.08, .20)]   # g, y
KEMER = [(.42, .50), (.55, .88), (.71, .99), (.85, .85), (.88, .50)]                             # n, h, m
H = {
    'a': ([*KARIN, (.79, .34), (.93, .02), (1.16, .20)], 1.16, 'o'),
    'b': ([*ILMEK, (.19, .50), (.27, .12), (.48, .0), (.70, .14), (.80, .46), (.72, .84), (.55, .98), (.60, .76), (.84, .76), (1.08, .92)], 1.08, 'd', 1),
    'c': ([(.74, .74), (.63, .93), (.44, 1.0), (.22, .86), (.11, .52), (.20, .14), (.47, .0), (.88, .22)], .88, 'o'),
    'd': ([*KARIN[:-2], (.86, 2.0), K, (.79, .34), (.93, .02), (1.16, .20)], 1.16, 'o'),
    'e': ([(.34, .34), (.56, .56), (.62, .82), (.45, 1.0), (.23, .87), (.12, .52), (.22, .14), (.48, .0), (.86, .20)], .86, 'd'),
    'f': ([*ILMEK, (.21, .30), (.17, -.62), (.21, -.90), (.32, -1.0), (.43, -.84), (.42, -.44), (.36, -.04), (.58, .02), (.86, .22)], .86, 'd'),
    'g': ([*KARIN, *KUYRUK], 1.08, 'o'),
    'h': ([*ILMEK, (.18, .0), K, (.25, .52), (.38, .88), (.54, .99), (.69, .85), (.72, .50), (.76, .16), (.91, .02), (1.14, .20)], 1.14, 'd'),
    'i': ([(.24, .96), K, (.22, .32), (.38, .02), (.62, .20)], .62, 'd', 0, 'nokta', .30),
    'ı': ([(.24, .96), K, (.22, .32), (.38, .02), (.62, .20)], .62, 'd'),
    'j': ([(.30, .96), K, (.26, .10), (.16, -.74), (-.08, -1.0), (-.26, -.74), (.06, -.24), (.62, .20)], .62, 'd', 0, 'nokta', .36),
    'k': ([*ILMEK, (.18, .0), K, (.25, .52), (.42, .92), (.60, .98), (.68, .78), (.52, .56), (.30, .50), K, (.58, .30), (.80, .02), (1.06, .20)], 1.06, 'd'),
    'l': ([*ILMEK, (.19, .50), (.25, .12), (.43, .0), (.76, .20)], .76, 'd'),
    'm': ([(.12, .62), (.25, .95), (.36, .86), (.38, .50), (.36, .0), K, (.42, .52), (.54, .89), (.68, .98), (.80, .84), (.82, .50), (.80, .0), K, (.86, .52), (.98, .89), (1.13, .99), (1.26, .85), (1.28, .50), (1.32, .16), (1.47, .02), (1.70, .20)], 1.70, 'd'),
    'n': ([(.12, .62), (.25, .95), (.36, .86), (.38, .50), (.36, .0), K, *KEMER, (.92, .16), (1.06, .02), (1.30, .20)], 1.30, 'd'),
    'o': ([(.50, 1.0), (.24, .88), (.11, .52), (.22, .12), (.48, .0), (.74, .13), (.87, .50), (.76, .86), (.56, .99), (.62, .76), (.86, .74), (1.10, .90)], 1.10, 'o', 1),
    'p': ([(.26, .98), K, (.22, -.95), K, (.27, .42), (.38, .84), (.56, 1.0), (.77, .86), (.86, .50), (.76, .13), (.56, .0), (.32, .14), L, (.58, .0), (.82, .02), (1.10, .20)], 1.10, 'd'),
    'q': ([*KARIN, (.77, -.62), (.88, -.96), (1.06, -.90), (1.04, -.46), (.84, -.08), (1.14, .20)], 1.14, 'o'),
    'r': ([(.12, .56), (.22, 1.06), (.36, .86), (.60, .90), K, (.56, .36), (.72, .02), (.98, .20)], .98, 'd'),
    's': ([(.44, 1.06), K, (.48, .74), (.72, .36), (.50, .0), (.18, .08), L, (.46, .0), (.72, .0), (.98, .20)], .98, 'd'),
    't': ([(.34, 1.62), K, (.28, .36), (.46, .02), (.74, .20)], .74, 'd', 0, 'cizgi', .32),
    'u': ([(.24, .96), K, (.19, .42), (.25, .10), (.44, .0), (.65, .14), (.77, .48), (.81, .96), K, (.79, .34), (.93, .02), (1.16, .20)], 1.16, 'd'),
    'v': ([(.14, .66), (.28, .96), (.36, .50), (.52, .0), (.78, .60), (.80, 1.0), (.88, .78), (1.12, .90)], 1.12, 'd', 1),
    'w': ([(.24, .96), K, (.19, .42), (.25, .10), (.43, .0), (.62, .14), (.73, .48), (.77, .96), K, (.74, .42), (.80, .10), (.97, .0), (1.16, .16), (1.27, .56), (1.24, .98), (1.32, .78), (1.56, .90)], 1.56, 'd', 1),
    'x': ([(.14, .80), (.32, .92), (.48, .44), (.66, .02), (.94, .20)], .94, 'd', 0, 'carpi', .42),
    'y': ([(.24, .96), K, (.19, .42), (.25, .10), (.44, .0), (.65, .14), (.77, .48), (.81, .96), K, *KUYRUK], 1.08, 'd'),
    'z': ([(.16, .84), (.40, 1.0), (.68, .92), K, (.14, .06), K, (.40, .10), (.66, .0), (.96, .20)], .96, 'd'),
}
for yeni, eski, ek, x in (('ö', 'o', 'iki', .5), ('ü', 'u', 'iki', .54), ('ç', 'c', 'kanca', .46), ('ş', 's', 'kanca', .44), ('ğ', 'g', 'yay', .48)):
    h = H[eski]
    H[yeni] = (h[0], h[1], h[2], h[3] if len(h) > 3 else 0, ek, x)

TARZ = {
    'orta': dict(kalem=.21, egim=.10, en=1.0),
    'dolgun': dict(kalem=.33, egim=.04, en=1.26),
    'ince': dict(kalem=.085, egim=.42, en=.94),
    'hizli': dict(kalem=.17, egim=.52, en=1.08),
}


def zincir(kelime, giris=True):
    """Kelimeyi parçalara çevirir: her parça bir kalem hareketi."""
    x, yuksek = 0.0, False
    parca, ekler = [[(-.42, .04), (-.16, .02), (0, .16)] if giris else [(0, .16)]], []
    if giris == 'uzun':
        parca = [[(-1.75, .52), (-1.40, .92), (-.92, .84), (-.46, .30), (-.14, .02), (0, .16)]]
    if H[kelime[0]][2] == 'o' and giris != 'uzun':
        parca = [[(-.34, .10), (-.10, .24)]] if giris else [[]]
    for k in kelime:
        if k == ' ':
            x += .5
            parca.append([])
            continue
        if k == '.':
            ekler.append(('son', x + .34))
            x += .5
            continue
        h = H[k]
        N, en, tur = h[0], h[1], h[2]
        if tur == 'o':
            # önceki harfin çıkışı karnın soluna değer, kalem kalkar, karın baştan çizilir
            if parca[-1]:
                parca[-1].append((x + (.17 if yuksek else .10), .84 if yuksek else .46))
            parca.append([])
        for i, n in enumerate(N):
            if n == K:
                parca[-1].append(K)
            elif n == L:
                parca.append([])
            else:
                if yuksek and tur == 'd' and i == 0 and n[1] < .7:
                    continue   # yüksekten gelen çizgi aşağı inmeden bağlanır
                parca[-1].append((x + n[0], n[1]))
        if len(h) > 4:
            ekler.append((h[4], x + h[5]))
        x += en
        yuksek = bool(len(h) > 3 and h[3])
    return [p for p in parca if p], ekler, x


def bezier(P, kapali=False):
    """Merkezcil Catmull-Rom'dan kübik eğriye; aşırı savrulma yapmaz."""
    if len(P) == 2:
        return [(P[0], P[0], P[1], P[1])]
    G = [(2 * P[0][0] - P[1][0], 2 * P[0][1] - P[1][1]), *P, (2 * P[-1][0] - P[-2][0], 2 * P[-1][1] - P[-2][1])]
    S = []
    for i in range(1, len(G) - 2):
        a, b, c, d = G[i - 1:i + 3]
        t = [max(1e-4, math.dist(u, v)) ** .5 for u, v in ((a, b), (b, c), (c, d))]
        m1 = [(c[j] - b[j]) + t[1] * ((b[j] - a[j]) / t[0] - (c[j] - a[j]) / (t[0] + t[1])) for j in (0, 1)]
        m2 = [(c[j] - b[j]) + t[1] * ((d[j] - c[j]) / t[2] - (d[j] - b[j]) / (t[1] + t[2])) for j in (0, 1)]
        S.append((b, (b[0] + m1[0] / 3, b[1] + m1[1] / 3), (c[0] - m2[0] / 3, c[1] - m2[1] / 3), c))
    return S


def yollar(kelime, tarz='orta', kuyruk=False, giris=True):
    """Dönüş: (ana yol, ek yol, nokta listesi, kalem, kutu). Ölçü: küçük harf boyu 100."""
    t = TARZ[tarz]
    P, ekler, en = zincir(kelime, giris)
    if kuyruk:
        sx, sy = P[-1][-1]
        if kuyruk == 'alt':
            P[-1] += [(sx + .30, .34), (sx + .34, -.10), (sx - en * .35, -.62), (sx - en * .80, -.52)]
        else:
            P[-1] += [(sx + .40, sy + .16), (sx + 1.05, sy - .02)]
    M = 100
    u = lambda p: ((p[0] * t['en'] + p[1] * t['egim']) * M, -p[1] * M)
    f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    yaz = lambda p: f'{f(p[0])} {f(p[1])}'
    d, B = '', []
    for p in P:
        dilim, sira = [[]], []
        for n in p:
            if n == K:
                sira.append(dilim[-1])
                dilim.append([dilim[-1][-1]])
            else:
                dilim[-1].append(n)
        sira.append(dilim[-1])
        ilk = True
        for q in sira:
            if len(q) < 2:
                continue
            for a, b, c, e in bezier([u(n) for n in q]):
                if ilk:
                    d += 'M' + yaz(a)
                    ilk = False
                d += f'C{yaz(b)} {yaz(c)} {yaz(e)}'
                B += [((1 - s) ** 3 * a[0] + 3 * s * (1 - s) ** 2 * b[0] + 3 * s * s * (1 - s) * c[0] + s ** 3 * e[0],
                       (1 - s) ** 3 * a[1] + 3 * s * (1 - s) ** 2 * b[1] + 3 * s * s * (1 - s) * c[1] + s ** 3 * e[1]) for s in (0, .25, .5, .75, 1)]
    ek, nok = '', []
    for tur, x in ekler:
        if tur == 'son':
            nok.append(u((x, .03)))
        elif tur in ('nokta', 'iki'):
            for q in ((x,) if tur == 'nokta' else (x - .20 - t['kalem'] * .3, x + .20 + t['kalem'] * .3)):
                nok.append(u((q, 1.42 + t['kalem'] * .35)))
        else:
            q = {'cizgi': [(x - .40, 1.02), (x, 1.10), (x + .40, 1.06)], 'carpi': [(x + .30, .98), (x, .50), (x - .32, .02)],
                 'kanca': [(x, -.02), (x + .12, -.26), (x - .02, -.42), (x - .18, -.36)], 'yay': [(x - .24, 1.52), (x, 1.36), (x + .26, 1.52)]}[tur]
            for i, (a, b, c, e) in enumerate(bezier([u(n) for n in q])):
                ek += ('M' + yaz(a) if i == 0 else '') + f'C{yaz(b)} {yaz(c)} {yaz(e)}'
            B += [u(n) for n in q]
    B += nok
    r = t['kalem'] * M * .72 + 2
    x0, x1 = min(b[0] for b in B) - r, max(b[0] for b in B) + r
    y0, y1 = min(b[1] for b in B) - r, max(b[1] for b in B) + r
    return d, ek, nok, t['kalem'] * M, (x0, y0, x1 - x0, y1 - y0)


def ic(kelime, tarz='orta', kuyruk=False, giris=True):
    d, ek, nok, w, k = yollar(kelime, tarz, kuyruk, giris)
    n = ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{w * .62:.1f}" fill="currentColor" stroke="none"/>' for a, b in nok)
    ek = f'<path d="{ek}"/>' if ek else ''
    return f'<g fill="none" stroke="currentColor" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/>{ek}{n}</g>', ' '.join(f'{v:.0f}' for v in k)


def svg(kelime, **k):
    g, v = ic(kelime, **k)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{v}" role="img" aria-label="{kelime}">{g}</svg>'


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('kelime')
    a.add_argument('--tarz', choices=TARZ, default='orta')
    a.add_argument('--kuyruk', nargs='?', const='yan', default=False, choices=['yan', 'alt'])
    a.add_argument('--giris', choices=['kisa', 'uzun', 'yok'], default='kisa', help='baştaki çizgi')
    o = a.parse_args()
    print(svg(o.kelime.replace('I', 'ı').replace('İ', 'i').lower(), tarz=o.tarz, kuyruk=o.kuyruk, giris={'kisa': True, 'uzun': 'uzun', 'yok': False}[o.giris]))
