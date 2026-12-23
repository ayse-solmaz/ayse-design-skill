"""Karekod svg'si. Çalıştır: python scripts/karekod.py "metin veya adres"   (en çok 106 bayt, sürüm 1-5, düzeltme L)

Kütüphane istemez. Çıktı currentColor kullanan <svg>; zemini açık, kareler lacivert olsun, çevresinde 4 birim boşluk hazır.
"""
import sys

BOY = {1: (19, 7), 2: (34, 10), 3: (55, 15), 4: (80, 20), 5: (108, 26)}
US, LOG = [1] * 512, [0] * 256
for i in range(1, 512):
    US[i] = US[i - 1] << 1 ^ (0x11D if US[i - 1] & 128 else 0)
for i in range(255):
    LOG[US[i]] = i


def carp(a, b):
    return US[LOG[a] + LOG[b]] if a and b else 0


def duzeltme(D, n):
    g = [1]
    for i in range(n):
        g = [(g[j] if j < len(g) else 0) ^ (carp(g[j - 1], US[i]) if j else 0) for j in range(len(g) + 1)]
    r = list(D) + [0] * n
    for i in range(len(D)):
        for j in range(1, n + 1):
            r[i + j] ^= carp(g[j], r[i])
    return r[-n:]


MASKE = [lambda r, c: (r + c) % 2, lambda r, c: r % 2, lambda r, c: c % 3, lambda r, c: (r + c) % 3, lambda r, c: (r // 2 + c // 3) % 2,
         lambda r, c: r * c % 2 + r * c % 3, lambda r, c: (r * c % 2 + r * c % 3) % 2, lambda r, c: ((r + c) % 2 + r * c % 3) % 2]


def ceza(M):
    n, p = len(M), 0
    for S in (M, list(map(list, zip(*M)))):
        for s in S:
            k = 1
            for i in range(1, n + 1):
                if i < n and s[i] == s[i - 1]:
                    k += 1
                else:
                    p += k - 2 if k >= 5 else 0
                    k = 1
            t = ''.join(map(str, s))
            p += 40 * (t.count('00001011101') + t.count('10111010000'))
    p += 3 * sum(M[r][c] == M[r + 1][c] == M[r][c + 1] == M[r + 1][c + 1] for r in range(n - 1) for c in range(n - 1))
    return p + 10 * int(abs(sum(map(sum, M)) * 20 / n / n - 10))


def karekod(metin):
    b = metin.encode()
    v = next((v for v, (d, _) in BOY.items() if len(b) + 2 <= d), None)
    if not v:
        sys.exit('Metin uzun: en çok 106 bayt.')
    d, e = BOY[v]
    bit = '0100' + f'{len(b):08b}' + ''.join(f'{x:08b}' for x in b)
    bit = (bit + '0000')[:d * 8]
    bit += '0' * (-len(bit) % 8)
    D = [int(bit[i:i + 8], 2) for i in range(0, len(bit), 8)]
    D += [(0xEC, 0x11)[i % 2] for i in range(d - len(D))]
    bit = ''.join(f'{x:08b}' for x in D + duzeltme(D, e))
    n = 17 + 4 * v
    T = [[None] * n for _ in range(n)]
    for r0, c0 in ((0, 0), (0, n - 7), (n - 7, 0)):
        for r in range(-1, 8):
            for c in range(-1, 8):
                if 0 <= r0 + r < n and 0 <= c0 + c < n:
                    T[r0 + r][c0 + c] = int(0 <= r <= 6 and 0 <= c <= 6 and max(abs(r - 3), abs(c - 3)) != 2)
    if v > 1:
        for r in range(-2, 3):
            for c in range(-2, 3):
                T[n - 7 + r][n - 7 + c] = int(max(abs(r), abs(c)) != 1)
    for i in range(8, n - 8):
        T[6][i] = T[i][6] = 1 - i % 2
    T[n - 8][8] = 1
    ayri = [(8, i) for i in (0, 1, 2, 3, 4, 5, 7, 8)] + [(i, 8) for i in (7, 5, 4, 3, 2, 1, 0)]
    diger = [(n - 1 - i, 8) for i in range(7)] + [(8, n - 8 + i) for i in range(8)]
    bos = {(r, c) for r in range(n) for c in range(n) if T[r][c] is None} - set(ayri) - set(diger)
    yol, c, yukari = [], n - 1, True
    while c > 0:
        c -= c == 6
        for r in (range(n - 1, -1, -1) if yukari else range(n)):
            yol += [(r, x) for x in (c, c - 1) if (r, x) in bos]
        c, yukari = c - 2, not yukari
    en = None
    for m, f in enumerate(MASKE):
        M = [[x or 0 for x in s] for s in T]
        for i, (r, c) in enumerate(yol):
            M[r][c] = (int(bit[i]) if i < len(bit) else 0) ^ (f(r, c) == 0)
        k = q = (0b01 << 3 | m) << 10
        for i in range(14, 9, -1):
            q ^= 0x537 << i - 10 if q >> i & 1 else 0
        k = (k | q) ^ 0x5412
        for Y in (ayri, diger):
            for i, (r, c) in enumerate(Y):
                M[r][c] = k >> 14 - i & 1
        if en is None or ceza(M) < en[0]:
            en = ceza(M), M
    return en[1]


def svg(metin):
    M = karekod(metin)
    n = len(M)
    d = ''
    for r, s in enumerate(M):
        c = 0
        while c < n:
            if s[c]:
                k = c
                while k < n and s[k]:
                    k += 1
                d += f'M{c + 4} {r + 4}h{k - c}v1h-{k - c}z'
                c = k
            c += 1
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n + 8} {n + 8}" shape-rendering="crispEdges" role="img" aria-label="karekod: {metin}"><path fill="currentColor" d="{d}"/></svg>'


if __name__ == '__main__':
    print(svg(sys.argv[1]))
