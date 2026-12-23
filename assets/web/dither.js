/* 24 Dither: bir görseli iki renkli nokta baskıya çevirir (8x8 Bayer, 1 bit).
   ayseDither(kaynak, tuval, { cell: 3, fg: '#ffffff', bg: '#000080' })
   kaynak: yüklenmiş <img>, <canvas> veya <video>. tuval: CSS ile boyutlanmış <canvas>. */
function ayseDither(src, out, o = {}) {
  const cell = o.cell || 3, hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const F = hex(o.fg || '#ffffff'), K = hex(o.bg || '#000080');
  const W = Math.max(1, Math.round(out.clientWidth / cell)), H = Math.max(1, Math.round(out.clientHeight / cell));
  out.width = W; out.height = H;
  const c = out.getContext('2d', { willReadFrequently: true });
  const sw = src.naturalWidth || src.videoWidth || src.width, sh = src.naturalHeight || src.videoHeight || src.height;
  const s = Math.max(W / sw, H / sh);
  c.drawImage(src, (W - sw * s) / 2, (H - sh * s) / 2, sw * s, sh * s);
  const d = c.getImageData(0, 0, W, H), p = d.data;
  const B = [0,32,8,40,2,34,10,42,48,16,56,24,50,18,58,26,12,44,4,36,14,46,6,38,60,28,52,20,62,30,54,22,3,35,11,43,1,33,9,41,51,19,59,27,49,17,57,25,15,47,7,39,13,45,5,37,63,31,55,23,61,29,53,21];
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = (y * W + x) * 4, l = (p[i] * .299 + p[i + 1] * .587 + p[i + 2] * .114) / 255;
    const C = l > (B[(y & 7) * 8 + (x & 7)] + .5) / 64 ? F : K;
    p[i] = C[0]; p[i + 1] = C[1]; p[i + 2] = C[2]; p[i + 3] = 255;
  }
  c.putImageData(d, 0, 0);
}

/* 31 Gravür: görseli dalgalı çizgilere çevirir; koyu yerde çizgi kalınlaşır (pul ve banknot baskısı gibi).
   ayseEngrave(kaynak, tuval, { gap: 6, color: '#000080', bg: '#ffffff', wave: 3 }) */
function ayseEngrave(src, out, o = {}) {
  const r = Math.min(2, window.devicePixelRatio || 1), W = Math.round(out.clientWidth * r), H = Math.round(out.clientHeight * r);
  const gap = (o.gap || 6) * r, wave = (o.wave ?? 3) * r;
  const t = document.createElement('canvas'); t.width = W; t.height = H;
  const tc = t.getContext('2d', { willReadFrequently: true });
  const sw = src.naturalWidth || src.videoWidth || src.width, sh = src.naturalHeight || src.videoHeight || src.height, s = Math.max(W / sw, H / sh);
  tc.drawImage(src, (W - sw * s) / 2, (H - sh * s) / 2, sw * s, sh * s);
  const p = tc.getImageData(0, 0, W, H).data, lum = (x, y) => { x = Math.max(0, Math.min(W - 1, x | 0)); y = Math.max(0, Math.min(H - 1, y | 0)); const i = (y * W + x) * 4; return (p[i] * .299 + p[i + 1] * .587 + p[i + 2] * .114) / 255; };
  out.width = W; out.height = H; const c = out.getContext('2d');
  c.fillStyle = o.bg || '#ffffff'; c.fillRect(0, 0, W, H); c.fillStyle = o.color || '#000080';
  for (let y0 = gap / 2; y0 < H + gap; y0 += gap) {
    const top = [], bot = [];
    for (let x = 0; x <= W; x += 2 * r) {
      const y = y0 + Math.sin(x / (38 * r) + y0 / (55 * r)) * wave, th = (1 - lum(x, y)) * gap * .92;
      top.push([x, y - th / 2]); bot.push([x, y + th / 2]);
    }
    c.beginPath(); top.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); bot.reverse().forEach(([x, y]) => c.lineTo(x, y)); c.fill();
  }
}

// ayseMosaic: görseli büyük piksellere böler, 5 lacivert tona indirir (en açık ton saydam: altındaki kareli zemin görünür).
// o.invert: koyu zeminde açık yerler beyaz olur. o.stripes: her piksel dikey çizgilerle basılır.
function ayseMosaic(src, out, o = {}) {
  const r = Math.min(2, window.devicePixelRatio || 1), W = Math.round(out.clientWidth * r), H = Math.round(out.clientHeight * r), cell = (o.cell || 10) * r;
  const cw = Math.ceil(W / cell), ch = Math.ceil(H / cell), t = document.createElement('canvas'); t.width = cw; t.height = ch;
  const tc = t.getContext('2d', { willReadFrequently: true }), sw = src.naturalWidth || src.width, sh = src.naturalHeight || src.height, s = Math.max(cw / sw, ch / sh);
  tc.drawImage(src, (cw - sw * s) / 2, (ch - sh * s) / 2, sw * s, sh * s);
  const p = tc.getImageData(0, 0, cw, ch).data, tones = o.tones || (o.invert ? [null, '#2f3fd6', '#5a68ff', '#8792ff', '#ffffff'] : [null, '#c9cfff', '#8792ff', '#3b4bff', '#000080']);
  out.width = W; out.height = H; const c = out.getContext('2d'); c.clearRect(0, 0, W, H);
  for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) {
    const i = (y * cw + x) * 4; let l = (p[i] * .299 + p[i + 1] * .587 + p[i + 2] * .114) / 255; if (!o.invert) l = 1 - l;
    const k = Math.min(4, Math.floor(l * 5)), col = tones[k]; if (!col) continue; c.fillStyle = col;
    if (o.stripes) { const n = 3; for (let j = 0; j < n; j++) c.fillRect(x * cell + j * cell / n, y * cell, cell / n * (.3 + k * .14), cell); }
    else c.fillRect(x * cell, y * cell, cell + .5, cell + .5);
  }
}
if (typeof window !== 'undefined') window.ayseMosaic = ayseMosaic;

/* 80 Nokta baskı: görseli eğik ızgarada büyüyüp küçülen noktalara çevirir (gazete ve afiş baskısı gibi).
   ayseHalftone(kaynak, tuval, { cell: 6, angle: 15, color: '#000080', bg: null, square: false }) */
function ayseHalftone(src, out, o = {}) {
  const r = Math.min(2, window.devicePixelRatio || 1), W = Math.round(out.clientWidth * r), H = Math.round(out.clientHeight * r), n = (o.cell || 6) * r, a = (o.angle ?? 15) * Math.PI / 180;
  const t = document.createElement('canvas'); t.width = W; t.height = H;
  const tc = t.getContext('2d', { willReadFrequently: true }), sw = src.naturalWidth || src.videoWidth || src.width, sh = src.naturalHeight || src.videoHeight || src.height, s = Math.max(W / sw, H / sh);
  tc.drawImage(src, (W - sw * s) / 2, (H - sh * s) / 2, sw * s, sh * s);
  const p = tc.getImageData(0, 0, W, H).data, L = Math.hypot(W, H) / 2, ca = Math.cos(a), sa = Math.sin(a);
  out.width = W; out.height = H; const c = out.getContext('2d');
  if (o.bg) { c.fillStyle = o.bg; c.fillRect(0, 0, W, H); }
  c.fillStyle = o.color || '#000080'; c.beginPath();
  for (let v = -L; v < L; v += n) for (let u = -L; u < L; u += n) {
    const x = W / 2 + u * ca - v * sa, y = H / 2 + u * sa + v * ca; if (x < -n || y < -n || x > W + n || y > H + n) continue;
    const i = (Math.max(0, Math.min(H - 1, y | 0)) * W + Math.max(0, Math.min(W - 1, x | 0))) * 4, k = 1 - (p[i] * .299 + p[i + 1] * .587 + p[i + 2] * .114) / 255;
    const q = n * .72 * Math.sqrt(k); if (q < .25 * r) continue;
    if (o.square) c.rect(x - q * .8, y - q * .8, q * 1.6, q * 1.6); else { c.moveTo(x + q, y); c.arc(x, y, q, 0, 7); }
  }
  c.fill();
}
