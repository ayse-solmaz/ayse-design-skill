# ayse-design-skill

![Tasarım dokümanının kapağı](assets/onizleme/kapak.webp)

Benim tasarım dilim, Claude Code skill'i olarak. Teknoloji projeden projeye değişir, görünüm değişmez: lacivert `#000080`, kalın Poppins, tamamı küçük harf, flu ışıklı zemin ve buzlu cam.

Web, React, Next.js, Tailwind, Flutter ve React Native için hazır tema dosyaları içerir. Bu yüzden yeni projede renk, font ya da `design.md` ile uğraşmak gerekmez.

| Web sitesi şablonu | Takvim şablonu |
|---|---|
| ![Web sitesi şablonu](assets/onizleme/web-sitesi.webp) | ![Takvim şablonu](assets/onizleme/takvim.webp) |

![Katalogdan flu kapak, buzlu cam ve yağmurlu cam](assets/onizleme/katalog.webp)

## Kurulum

Klasörün adı `ayse-design` olmalı, skill bu adla çağrılır.

Windows (PowerShell):

```powershell
git clone https://github.com/ayse-solmaz/ayse-design-skill.git "$HOME\.claude\skills\ayse-design"
```

Mac ve Linux:

```bash
git clone https://github.com/ayse-solmaz/ayse-design-skill.git ~/.claude/skills/ayse-design
```

Depo gizliyse önce `gh auth login` ile giriş yap. Kurduktan sonra yeni bir Claude Code oturumu aç.

## Kullanım

Herhangi bir projede yazman yeterli:

| Ne istiyorsun | Ne yazarsın |
|---|---|
| Ekranı tasarlasın | `haydi tasarla` |
| Hazır şablondan başlasın | `takvim şablonunu kullan` |
| Katalogdan parça koysun | `katalogdan 87` |
| Bir tarzda yapsın | `göksel çizgi tarzında` |
| Başka palet kullansın | `kobalt baskı paletiyle yap` |
| Sevdiğini hatırlasın | ekran görüntüsü at, `bunu sevdim` yaz |

Elle açmak için `/ayse-design`.

## Tasarım dokümanı

Her şey tek sayfada: [assets/dokuman.html](assets/dokuman.html). GitHub bu dosyayı kod olarak gösterir; bilgisayarına indirdikten sonra tarayıcıda aç.

```powershell
start "$HOME\.claude\skills\ayse-design\assets\dokuman.html"
```

- 27 renk paleti ve 190 paletlik renk atlası
- 15 yazı tarzı ve eşleştirmeler
- 30 tasarım tarzı
- 10 şablon: web sitesi, takvim, bildirim, giriş, ana ekran, sohbet, ayarlar, boş ve hata halleri, panel, duyuru
- 129 numaralı katalog parçası

## Güncelleme

Başka bilgisayarda son hali almak için:

```powershell
git -C "$HOME\.claude\skills\ayse-design" pull
```

Değişiklik yaptıktan sonra göndermek için:

```powershell
git -C "$HOME\.claude\skills\ayse-design" add -A
git -C "$HOME\.claude\skills\ayse-design" commit -m "ne değişti"
git -C "$HOME\.claude\skills\ayse-design" push
```

## İçindekiler

| Dosya | Ne işe yarar |
|---|---|
| `SKILL.md` | Kurallar ve çalışma biçimi; ajan önce bunu okur |
| `tokens.json` | Bütün renk, yazı, boşluk ve köşe değerleri |
| `references/begeniler.md` | Sevdiklerim ve istemediklerim |
| `references/` | Kurulum, katalog seçimi, renk ve tarz rehberi, çizim kuralları, ekran görüntüsü akışı |
| `assets/dokuman.html` | Bakılacak doküman |
| `assets/sablonlar.html`, `assets/parcalar.html` | Şablonların ve katalog parçalarının kodu |
| `assets/web/`, `assets/flutter/`, `assets/react-native/` | Projeye kopyalanan tema dosyaları |
| `scripts/` | Aşağıdaki üretici betikler |

## Değiştirmek

Üretilen dosyaları elle düzenleme; kaynağı değiştir, betiği çalıştır. Python 3 ister.

| Betik | Ne yapar |
|---|---|
| `build_tokens.py` | `tokens.json` dosyasından temaları üretir, kontrastı denetler |
| `dokuman.py` | Dokümanı ve renk, yazı, tarz rehberini üretir. `--tek dosya.html` tek dosyalık sürüm çıkarır |
| `cizim.py`, `sahne.py` | Çizim setini ve büyük sahneleri üretir; ardından `dokuman.py` çalıştır |
| `baski.py` | Nokta baskı figürleri üretir (numpy ve Pillow ister) |
| `elyazisi.py`, `karekod.py` | Kelimeyi el yazısı logoya, metni karekoda çevirir |
| `renk.py` | Bir görselin beş ana rengini çıkarır (numpy ve Pillow ister) |
