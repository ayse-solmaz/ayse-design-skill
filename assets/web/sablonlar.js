/* ayse-design şablonlarının çalışan kısmı. Kütüphane istemez.
   ayseTakvim(kök, [{ tarih: '2026-12-23', saat: '09.30', ad: 'diş randevusu', yer: 'kadıköy' }], bugun?)
   ayseTost({ yazi, tur: 'tamam' | 'hata' | 'bekle', eylem: { ad, yap }, sure }) → kapatan fonksiyon
   ayseBildirim(kök, sayi => …)  filtre, okundu yapma, okunmamış sayısı */
function ayseTakvim(kok, olaylar = [], bugun = new Date()) {
  const iki = n => String(n).padStart(2, '0'), ad = d => `${d.getFullYear()}-${iki(d.getMonth() + 1)}-${iki(d.getDate())}`;
  const kac = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const B = ad(bugun), gunu = t => olaylar.filter(o => o.tarih === t).sort((a, b) => a.saat.localeCompare(b.saat));
  let ay = new Date(bugun.getFullYear(), bugun.getMonth(), 1), secili = B;
  const baslik = kok.querySelector('[data-ay]'), izg = kok.querySelector('[data-izgara]'), gunAd = kok.querySelector('[data-gun]'), liste = kok.querySelector('[data-liste]');
  const ciz = () => {
    baslik.textContent = ay.toLocaleDateString('tr-TR', { month: 'long', year: 'numeric' }).toLocaleLowerCase('tr');
    const bos = (ay.getDay() + 6) % 7, son = new Date(ay.getFullYear(), ay.getMonth() + 1, 0).getDate(), n = Math.ceil((bos + son) / 7) * 7; let h = '';
    for (let i = 0; i < n; i++) {
      const d = new Date(ay.getFullYear(), ay.getMonth(), i - bos + 1), t = ad(d), o = gunu(t);
      h += `<button type="button" data-t="${t}" class="${d.getMonth() === ay.getMonth() ? '' : 'dis'}" aria-pressed="${t === secili}"${t === B ? ' aria-current="date"' : ''} aria-label="${d.toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', weekday: 'long' }).toLocaleLowerCase('tr')}${o.length ? `, ${o.length} etkinlik` : ''}">${d.getDate()}<i aria-hidden="true">${'<u></u>'.repeat(Math.min(3, o.length))}</i>${o.slice(0, 2).map(e => `<em aria-hidden="true">${kac(e.ad)}</em>`).join('')}</button>`;
    }
    izg.innerHTML = h;
    const [y, a, g] = secili.split('-').map(Number), o = gunu(secili);
    gunAd.textContent = new Date(y, a - 1, g).toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', weekday: 'long' }).toLocaleLowerCase('tr');
    liste.innerHTML = o.length ? o.map(e => `<li><time>${kac(e.saat)}</time><b>${kac(e.ad)}</b>${e.yer ? `<span>${kac(e.yer)}</span>` : ''}</li>`).join('') : '<li class="bos">bu gün boş. istersen bir şey ekle, istersen dinlen.</li>';
  };
  kok.addEventListener('click', e => {
    const g = e.target.closest('[data-git]'), t = e.target.closest('[data-t]');
    if (g) { const n = +g.dataset.git; if (n) ay = new Date(ay.getFullYear(), ay.getMonth() + n, 1); else { ay = new Date(bugun.getFullYear(), bugun.getMonth(), 1); secili = B; } ciz(); }
    if (t) { secili = t.dataset.t; const [y, a] = secili.split('-').map(Number); ay = new Date(y, a - 1, 1); ciz(); izg.querySelector(`[data-t="${secili}"]`).focus({ preventScroll: true }); }
  });
  ciz();
}

function ayseTost({ yazi, tur = 'tamam', eylem, sure = 4500, kutu } = {}) {
  kutu = kutu || document.querySelector('[data-tostlar]') || document.body.appendChild(Object.assign(document.createElement('div'), { className: 'tostlar' }));
  kutu.setAttribute('role', 'region'); kutu.setAttribute('aria-label', 'bildirimler');
  while (kutu.children.length > 2) kutu.firstChild.remove();
  const t = document.createElement('div'), yol = { tamam: 'M5 12.5l4.5 4.5L19 7.5', hata: 'M12 7v6M12 16.8v.1M12 3a9 9 0 100 18 9 9 0 000-18' }[tur];
  t.className = 'tost ' + tur; t.setAttribute('role', tur === 'hata' ? 'alert' : 'status');
  t.innerHTML = (yol ? `<svg class="ik" viewBox="0 0 24 24" aria-hidden="true"><path d="${yol}"/></svg>` : '<b class="don" aria-hidden="true"><i></i><i></i><i></i></b>') + '<span></span>';
  t.querySelector('span').textContent = yazi;
  const kapat = () => { t.classList.add('gidiyor'); setTimeout(() => t.remove(), 180); };
  if (eylem) { const b = Object.assign(document.createElement('button'), { type: 'button', className: 'btn btn-ghost btn-sm', textContent: eylem.ad }); b.onclick = () => { kapat(); eylem.yap && eylem.yap(); }; t.append(b); }
  kutu.append(t);
  /* Hata ve süren iş kendiliğinden kapanmaz; üstüne gelince süre durur. */
  if (sure && tur === 'tamam') { let z = setTimeout(kapat, sure); t.onpointerenter = () => clearTimeout(z); t.onpointerleave = () => z = setTimeout(kapat, 1500); }
  return kapat;
}

function ayseBildirim(kok, degisti = () => {}) {
  const hepsi = [...kok.querySelectorAll('[data-bildirim]')], temiz = kok.querySelector('[data-temiz]'); let suz = 'hepsi';
  const yenile = () => {
    hepsi.forEach(b => b.hidden = suz === 'yeni' && !b.classList.contains('yeni'));
    kok.querySelectorAll('[data-kume]').forEach(k => k.hidden = ![...k.querySelectorAll('[data-bildirim]')].some(b => !b.hidden));
    if (temiz) temiz.hidden = hepsi.some(b => !b.hidden);
    degisti(kok.querySelectorAll('.yeni').length);
  };
  kok.addEventListener('click', e => {
    const s = e.target.closest('[data-suz]'), b = e.target.closest('[data-bildirim]');
    if (s) { suz = s.dataset.suz; kok.querySelectorAll('[data-suz]').forEach(x => x.setAttribute('aria-pressed', x === s)); }
    if (e.target.closest('[data-okundu]')) hepsi.forEach(x => x.classList.remove('yeni'));
    if (b) b.classList.remove('yeni');
    yenile();
  });
  yenile();
}
