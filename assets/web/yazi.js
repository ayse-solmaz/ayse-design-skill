/* ayse-design yazı efektleri. Kelimeyi canvas'a çizer, piksel piksel bozar. Filtre kullanmaz, her tarayıcıda aynıdır.
   ayseYazi(tuval, 'gerçek', { etki: 'egik' })
     egik   bir yanı net, öbür yanı flu          akis   akıp dağılan, lifli kenar
     kayma  blok blok kaymış, uzamış harfler     yonlu  her harf başka yöne erir
     sprey  kenarı püskürtme kumlu               nokta  nokta baskı (hucre: nokta aralığı)
     kaynas harfler birbirine sıvı gibi bağlanır (logo)
   Ortak seçenekler: boy (px), aci (derece), aralik (em), satir (satır aralığı), kalin (font kalınlığı), tohum (sayı), siddet (0–2), dagil (spreyde kenarın püskürmesi, 0–2), yon (0 sol, 1 sağ, 2 alt),
   dar (yatay sıkıştırma, 1 normal), et (harfi kalınlaştırma, em), hiza ('sol'), kay (satırları aşağı kaydırma, em), pay (doldurduğu oran).
   Birden çok satır için '\n'. Renk canvas'ın CSS color'ı; tema veya ölçü değişince kendisi yeniden çizer.
   ayseSprey(tuval, [{ x, y, r, don, renk, flu, sekil: 'yildiz' | 'leke' }]) püskürtme yıldız deseni (x, y, r 0–1 arası).
   Canvas ekran okuyucuya görünmez: yanına veya aria-label'a gerçek yazıyı koy. */
(() => {
  const kis = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, yum = (a, b, v) => { v = kis((v - a) / (b - a)); return v * v * (3 - 2 * v); };
  const rast = (x, y, t) => { let h = Math.imul(x | 0, 374761393) ^ Math.imul(y | 0, 668265263) ^ Math.imul(t | 0, 2147483647 ^ 0x5bd1e995); h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
  const gur = (x, y, t) => { const i = Math.floor(x), j = Math.floor(y), u = yum(0, 1, x - i), v = yum(0, 1, y - j), a = rast(i, j, t), b = rast(i + 1, j, t), c = rast(i, j + 1, t), d = rast(i + 1, j + 1, t); return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; };

  function flu(A, W, H, r) {
    r = Math.round(r); if (r < 1) return A;
    let a = A, b = new Float32Array(A.length); const k = 1 / (2 * r + 1);
    for (let t = 0; t < 3; t++) {
      for (let y = 0; y < H; y++) { let s = 0, o = y * W; for (let x = 0; x < r && x < W; x++) s += a[o + x]; for (let x = 0; x < W; x++) { if (x + r < W) s += a[o + x + r]; b[o + x] = s * k; if (x - r >= 0) s -= a[o + x - r]; } }
      const c = new Float32Array(A.length);
      for (let x = 0; x < W; x++) { let s = 0; for (let y = 0; y < r && y < H; y++) s += b[y * W + x]; for (let y = 0; y < H; y++) { if (y + r < H) s += b[(y + r) * W + x]; c[y * W + x] = s * k; if (y - r >= 0) s -= b[(y - r) * W + x]; } }
      a = c;
    }
    return a;
  }
  const kat = (A, W, H, R) => R.map(r => flu(A, W, H, r));
  const al = (K, m, i) => { m = kis(m, 0, K.length - 1.001); const n = m | 0; return K[n][i] + (K[n + 1][i] - K[n][i]) * (m - n); };
  const orn = (A, W, H, x, y) => { if (x < 0 || y < 0 || x >= W - 1 || y >= H - 1) return 0; const i = x | 0, j = y | 0, u = x - i, v = y - j, o = j * W + i; return (A[o] * (1 - u) + A[o + 1] * u) * (1 - v) + (A[o + W] * (1 - u) + A[o + W + 1] * u) * v; };

  /* metni harf harf yerleştirir; dönüş: çizim fonksiyonu ve harf kutuları */
  function diz(c, metin, W, H, o, q) {
    const S = metin.split('\n'), ara = o.aralik ?? -.045, sat = o.satir ?? .86, font = b => `${o.kalin ?? 700} ${b}px ${o.font ?? 'Poppins, sans-serif'}`;
    const en = (s, b) => { c.font = font(b); return c.measureText(s).width + ara * b * Math.max(0, [...s].length - 1); };
    const a = Math.min(Math.PI / 2, Math.abs((o.aci ?? 0) * Math.PI / 180)), dar = o.dar ?? 1, yer = W * (o.pay ?? .88);
    let b = (o.boy ?? H / q * .62 / (1 + (S.length - 1) * sat)) * q;
    const g = Math.max(...S.map(s => en(s, 100))) / 100 * dar, h = 1 + (S.length - 1) * sat;
    b = Math.min(b, yer / (g * Math.cos(a) + h * .8 * Math.sin(a)), H * (o.pay ?? .88) / (g * Math.sin(a) + h * .8 * Math.cos(a)));
    c.font = font(b); const N = [], ust = -(S.length - 1) * sat * b / 2 + b * (.27 + (o.kay ?? 0));
    S.forEach((s, j) => { const w = en(s, b); let x = o.hiza === 'sol' ? -g / dar * b / 2 : -w / 2; const L = [...s]; L.forEach((h, i) => { const x0 = x + c.measureText(L.slice(0, i).join('')).width + i * ara * b; N.push({ h, x: x0, y: ust + j * sat * b, w: c.measureText(h).width }); }); });
    const M = (n) => { c.setTransform(1, 0, 0, 1, W / 2, H / 2); c.rotate((o.aci ?? 0) * Math.PI / 180); c.scale(dar, 1); c.font = font(b); c.textBaseline = 'alphabetic'; if (o.et) { c.lineWidth = o.et * b; c.lineJoin = 'round'; c.strokeStyle = '#fff'; } for (const l of n) { c.fillText(l.h, l.x, l.y); if (o.et) c.strokeText(l.h, l.x, l.y); } c.setTransform(1, 0, 0, 1, 0, 0); };
    return { N, b, M };
  }
  const oku = (c, W, H, f) => { c.clearRect(0, 0, W, H); c.fillStyle = '#fff'; f(); const d = c.getImageData(0, 0, W, H).data, A = new Float32Array(W * H); for (let i = 0; i < A.length; i++) A[i] = d[i * 4 + 3] / 255; return A; };

  const ETKI = {
    egik(A, W, H, b, o, s) {
      const K = kat(A, W, H, [0, .014 * b, .034 * b, .062 * b, .1 * b]), R = new Float32Array(A.length), [x0, x1] = sinir(A, W, H);
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const u = (x - x0) / (x1 - x0), v = (y - H / 2) / b, m = yum(.44, -.05, u + v * -.12) * 4 + yum(.72, 1.08, u - v * .22) * 2.1; R[y * W + x] = al(K, m * s, y * W + x); }
      return R;
    },
    akis(A, W, H, b, o, s) {
      const R = new Float32Array(A.length), t = o.tohum ?? 3, B = flu(A, W, H, .012 * b), [x0, x1] = sinir(A, W, H);
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const u = (x - x0) / (x1 - x0), v = (y - H / 2) / b, g = kis(yum(.42, .0, u + v * .25) + yum(.52, .95, u - v * .55) + .10) * s;
        let px = x, py = y;
        for (let k = 0; k < 7; k++) { const n = gur(px / b * 2.3 + 7, py / b * 2.3, t) * 6.4 + .6, d = b * .030 * g; px += Math.cos(n) * d; py += Math.sin(n) * d; }
        const n = gur(px / b * 2.3 + 7, py / b * 2.3, t) * 6.4 + .6, c = Math.cos(n), e = Math.sin(n), al_ = (px * c + py * e) / b, di = (-px * e + py * c) / b;
        const lif = gur(al_ * 5, di * 44, t + 5) * .62 + gur(al_ * 11, di * 90, t + 8) * .38, a = orn(B, W, H, px + c * (lif - .5) * b * .30 * g, py + e * (lif - .5) * b * .30 * g);
        R[y * W + x] = kis((a - .5 - (lif - .5) * .55 * g) * 5 + .5);
      }
      return R;
    },
    kayma(A, W, H, b, o, s) {
      const t = o.tohum ?? 4, X = new Float32Array(W * H), sut = [], [x0, x1] = sinir(A, W, H);
      for (let x = 0, i = 0; x < W; i++) { const w = b * (.13 + .34 * rast(i, 1, t)); sut.push([x, x + w, rast(i, 2, t)]); x += w; }
      const sat = []; for (let y = H / 2 - b * 1.6, i = 0; y < H / 2 + b * 1.6; i++) { const h = b * (.10 + .24 * rast(i, 3, t)); sat.push([y, y + h]); y += h; }
      for (let y = 0; y < H; y++) { let r = sat.findIndex(q => y >= q[0] && y < q[1]); if (r < 0) r = 0;
        for (let x = 0, c = 0; x < W; x++) { while (c < sut.length - 1 && x >= sut[c][1]) c++;
          const u = kis((x - x0) / (x1 - x0)), g = (.55 + .75 * yum(.3, .95, u)) * s, [a, z] = sut[c], or = (a + z) / 2, k = rast(c, r, t + 1), l = rast(c, r, t + 2);
          const cek = k > .42 ? .06 : 1, dx = (l - .5) * b * .20 * g * (k > .25 ? 1 : 0), dy = (rast(c, 9, t) - .5) * b * .16 * g;
          X[y * W + x] = orn(A, W, H, or + (x - or) * (1 - (1 - cek) * kis(g)) + dx, y + dy); } }
      const F = flu(X, W, H, .009 * b); return F.map(v => kis((v - .5) * 5 + .5));
    },
    sprey(A, W, H, b, o, s) {
      const K = kat(A, W, H, [.006 * b, .020 * b, .05 * b, .10 * b, .19 * b]), R = new Float32Array(A.length), t = o.tohum ?? 2, g = Math.max(1, Math.round((o.tane ?? 1) * (o._q ?? 1))), y0 = o.yon ?? 1;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const u = x / W, v = y / H, yer = y0 === 1 ? yum(.55, 1, u + (gur(u * 3, v * 3, t) - .5) * .5) : y0 === 2 ? yum(.6, 1, v + (gur(u * 3, v * 3, t) - .5) * .4) : yum(.45, 0, u + (gur(u * 3, v * 3, t) - .5) * .5);
        const a = al(K, (.45 + gur(u * 5, v * 4, t + 3) * .9) * s + yer * 3.1 * (o.dagil ?? s), y * W + x), n = rast(x / g, y / g, t + 9);
        R[y * W + x] = a < .012 ? 0 : kis((a * 1.14 - .05 - n) * 3 + .5);
      }
      return R;
    },
    nokta(A, W, H, b, o, s) {
      const K = kat(A, W, H, [0, .02 * b, .05 * b, .09 * b]), R = new Float32Array(A.length), h = Math.max(3, (o.hucre ?? 5) * (o._q ?? 1)), t = o.tohum ?? 1;
      for (let j = 0; j * h < H; j++) for (let i = 0; i * h < W; i++) {
        const cx = (i + .5) * h, cy = (j + .5) * h, u = cx / W, v = cy / H, m = (.55 + 2.2 * yum(.42, .9, gur(u * 2.6 + 3, v * 2.6, t))) * s, a = al(K, m, Math.min(H - 1, cy | 0) * W + Math.min(W - 1, cx | 0)); if (a < .03) continue;
        const r = h * .76 * Math.sqrt(a);
        for (let y = Math.max(0, cy - h * .5 | 0); y < Math.min(H, cy + h * .5); y++) for (let x = Math.max(0, cx - h * .5 | 0); x < Math.min(W, cx + h * .5); x++) { const c = kis(r - Math.hypot(x + .5 - cx, y + .5 - cy) + .5); if (c > R[y * W + x]) R[y * W + x] = c; }
      }
      return R;
    },
    kaynas(A, W, H, b, o, s) { const r = .036 * b * s, F = flu(A, W, H, r), k = r * 3; return A.map((a, i) => Math.max(a, kis((F[i] - .42) * k + .5))); }
  };
  function sinir(A, W, H) { let a = W, b = 0; for (let y = 0; y < H; y += 2) for (let x = 0; x < W; x += 2) if (A[y * W + x] > .5) { if (x < a) a = x; if (x > b) b = x; } return [a, Math.max(b, a + 1)]; }

  function yonlu(c, W, H, D, o, s) {
    const Y = o.yonler ?? [[-.75, -.5], [.55, .75], [-.35, .85], [.8, -.45], [-.2, -.95], [.7, .6]], R = new Float32Array(W * H), b = D.b;
    D.N.forEach((l, n) => {
      const A = oku(c, W, H, () => D.M([l])), K = kat(A, W, H, [0, .016 * b, .04 * b, .072 * b, .11 * b]), [dx, dy] = Y[n % Y.length], cx = W / 2 + l.x + l.w / 2, cy = H / 2 + l.y - b * .34;
      const x0 = Math.max(0, cx - 1.3 * b | 0), x1 = Math.min(W, cx + 1.3 * b), y0 = Math.max(0, cy - 1.3 * b | 0), y1 = Math.min(H, cy + 1.4 * b);
      for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) {
        const p = ((x - cx) * dx + (y - cy) * dy) / b, ters = ((x - cx) * -dy * .9 + (y - cy) * dx * .5) / b, m = yum(-.06, .52, p) * 4 + yum(.22, .5, ters) * 1.6, i = kis(y - dy * yum(0, .7, p) * b * .26 | 0, 0, H - 1) * W + kis(x - dx * yum(0, .7, p) * b * .26 | 0, 0, W - 1);
        const a = al(K, m * s, i), q = y * W + x; R[q] = 1 - (1 - R[q]) * (1 - a);
      }
    });
    return R;
  }

  const kayit = new Map();
  let gozcu;
  function yenile(e) { const f = kayit.get(e); if (f && e.clientWidth) f(); }
  function kaydet(e, f) {
    kayit.set(e, f); e._en = e.clientWidth;
    if (!gozcu) {
      gozcu = new ResizeObserver(L => L.forEach(l => { const e = l.target; if (e._en !== e.clientWidth) { e._en = e.clientWidth; yenile(e); } }));
      new MutationObserver(() => kayit.forEach((_, e) => yenile(e))).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    }
    gozcu.observe(e); if (e.clientWidth) f();
  }
  const rgb = r => { const c = document.createElement('canvas').getContext('2d', { willReadFrequently: true }); c.fillStyle = r; c.fillRect(0, 0, 1, 1); return c.getImageData(0, 0, 1, 1).data; };

  window.ayseYazi = (e, metin, o = {}) => {
    const ciz = () => {
      const q = Math.min(2, Math.max(1, window.devicePixelRatio || 1)), W = e.width = Math.round(e.clientWidth * q), H = e.height = Math.round(e.clientHeight * q); if (!W || !H) return;
      const t = document.createElement('canvas'); t.width = W; t.height = H; const c = t.getContext('2d', { willReadFrequently: true }), s = o.siddet ?? 1, D = diz(c, metin, W, H, o, q), P = { ...o, _q: q };
      const R = o.etki === 'yonlu' ? yonlu(c, W, H, D, P, s) : (ETKI[o.etki] ?? (A => A))(oku(c, W, H, () => D.M(D.N)), W, H, D.b, P, s);
      const [r, g, b] = rgb(getComputedStyle(e).color), x = e.getContext('2d'), I = x.createImageData(W, H); for (let i = 0; i < R.length; i++) { I.data[i * 4] = r; I.data[i * 4 + 1] = g; I.data[i * 4 + 2] = b; I.data[i * 4 + 3] = R[i] * 255; } x.putImageData(I, 0, 0);
    };
    const bas = () => kaydet(e, ciz); document.fonts?.load ? document.fonts.load(`${o.kalin ?? 700} 40px ${o.font ?? 'Poppins'}`, metin).then(bas, bas) : bas();
  };

  window.ayseSprey = (e, katman, o = {}) => {
    const ciz = () => {
      const W = e.width = e.clientWidth, H = e.height = e.clientHeight; if (!W || !H) return; const t = document.createElement('canvas'); t.width = W; t.height = H; const c = t.getContext('2d', { willReadFrequently: true });
      const x = e.getContext('2d'), I = x.createImageData(W, H), z = rgb(o.zemin ?? '#000080'), P = new Float32Array(W * H * 3), b = Math.min(W, H * .62); for (let i = 0; i < W * H; i++) { P[i * 3] = z[0]; P[i * 3 + 1] = z[1]; P[i * 3 + 2] = z[2]; }
      katman.forEach((k, n) => {
        const r = k.r * b, A = oku(c, W, H, () => {
          c.setTransform(1, 0, 0, 1, k.x * W, k.y * H); c.rotate((k.don ?? 0) * Math.PI / 180); c.beginPath();
          if (k.sekil === 'leke') { c.moveTo(-r, .1 * r); c.bezierCurveTo(-.7 * r, -.8 * r, .5 * r, -.9 * r, r, -.1 * r); c.bezierCurveTo(.6 * r, -.35 * r, -.1 * r, -.2 * r, -.2 * r, .45 * r); c.bezierCurveTo(-.4 * r, .7 * r, -.9 * r, .6 * r, -r, .1 * r); }
          else for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * Math.PI * .4, d = a + Math.PI * .2, u = 1 + .16 * (rast(i, n, 7) - .5), X = Math.cos(a) * r * u, Y = Math.sin(a) * r * u, J = Math.cos(d) * r * .34, L = Math.sin(d) * r * .34, a2 = a + Math.PI * .4, u2 = 1 + .16 * (rast((i + 1) % 5, n, 7) - .5); if (!i) c.moveTo(X, Y); c.quadraticCurveTo(X * .42 + J * .3, Y * .42 + L * .3, J, L); c.quadraticCurveTo(Math.cos(a2) * r * u2 * .42 + J * .3, Math.sin(a2) * r * u2 * .42 + L * .3, Math.cos(a2) * r * u2, Math.sin(a2) * r * u2); }
          c.fill(); c.setTransform(1, 0, 0, 1, 0, 0);
        });
        const f = (k.flu ?? .5) * b, K = kat(A, W, H, [f * .014, f * .035, f * .075, f * .13]), [R, G, B] = rgb(k.renk), yr = rast(n, 1, 3) * 6.28, ca = Math.cos(yr), sa = Math.sin(yr);
        for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x, p = ((x - k.x * W) * ca + (y - k.y * H) * sa) / r; let a = al(K, 1 + p * 2, i); if (a < .004) continue; a = kis(a + (rast(x, y, n + 20) - .5) * 1.7 * Math.sqrt(a * (1 - kis(a))) * .9) * (k.guc ?? 1); P[i * 3] += (R - P[i * 3]) * a; P[i * 3 + 1] += (G - P[i * 3 + 1]) * a; P[i * 3 + 2] += (B - P[i * 3 + 2]) * a; }
      });
      for (let i = 0; i < W * H; i++) { const n = (rast(i % W, i / W | 0, 99) - .5) * 26; I.data[i * 4] = P[i * 3] + n * .55; I.data[i * 4 + 1] = P[i * 3 + 1] + n * .55; I.data[i * 4 + 2] = P[i * 3 + 2] + n * .55; I.data[i * 4 + 3] = 255; } x.putImageData(I, 0, 0);
    };
    kaydet(e, ciz);
  };
})();
