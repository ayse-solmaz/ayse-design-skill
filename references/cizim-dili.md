# Çizim dili

Süs, boş ekran çizimi, poster veya sahne gerektiğinde oku. Önce hazır sete bak; uygun parça varsa yeni çizim yapma.

## Hazır setler

| Dosya | İçinde | Nasıl kullanılır |
|---|---|---|
| `assets/web/cizimler.svg` | 47 çizim (`i-…`), 24 duygu yüzü (`e-…`), 18 cam ikon (`g-…`), kuş ve karakter (`b-…`), 6 portre (`a-…`), 2 piksel yazı (`y-…`) | Dosyayı sayfaya göm, sonra `<svg class="riso"><use href="#i-star"/></svg>` |
| `assets/web/sahneler.svg` | 14 büyük sahne (`s-…`) | Aynı şekilde; zemin veya kapak olarak |
| `assets/web/dither.js` | `ayseDither` (kare nokta), `ayseHalftone` (yuvarlak nokta) | Fotoğrafı veya canvas çizimini tek renk baskıya çevirir |
| `assets/web/baskilar.css` | Üç boyutlu nokta baskılar `--baski-usta` `--baski-el` `--baski-goz` `--baski-yapi`, büyük ikon `--klasor-3b`, desen `--bulut-desen` | `background-image: var(--baski-usta)`; baskı beyazdır, zemini saydam, yalnız lacivert veya mavi üstünde |
| `assets/web/yazi.js` | `ayseYazi` (yedi yazı efekti), `ayseSprey` (püskürtme yıldız) | `ayseYazi(canvas, 'gerçek', { etki: 'sprey' })`; `aria-label` olarak gerçek yazıyı ver |
| `scripts/elyazisi.py` | Her kelimeyi tek çizgi, birleşik el yazısı svg yapar | `python scripts/elyazisi.py sakin --tarz ince --kuyruk alt`. Tarzlar: orta, dolgun, ince, hizli. Yalnız logo |
| `scripts/karekod.py` | Okunan karekod svg'si | `python scripts/karekod.py "adres"`; açık zemin, lacivert kare |

Dosyayı `<img>` ile çağırma, gömülü olmalı: renk `currentColor` ve `--kagit` ile sayfadan gelir, koyu modda kendiliğinden beyaza döner. Yalnız kullanacağın sembolleri al; tüm sahne dosyası 400 KB. Flutter ve React Native SVG filtrelerini tam çizmeyebilir; kumlu çizimi orada PNG olarak kullan ve gerçek ekranda bak.

| Ne lazım | Semboller |
|---|---|
| Boş ekran, başarı | `i-star` `i-moon` `i-comet` `i-ripple` `i-arch` `i-rainbow` `i-tulip` |
| Yıldız başlı figürler | `i-walker` `i-dancer` `i-balloon` `i-pair` (ipli çift), aralarına `i-garland` |
| Parıltı ve küçük süs | `i-spark` `i-spark-o` `i-sparks` `i-duo` `i-long` `i-star8` `i-cross` `i-hash` `i-rays` |
| Uzay ve logo işareti | `i-orbit` `i-atom` `i-globe` `i-rings` `i-moons` `i-pinwheel` `i-comet2` `i-swoosh` `i-compass` `i-halo` `i-spiral` |
| Köşe ve başlık altı | `i-corner`, `i-sky-a` … `i-sky-d`, `i-sky-line`, piksel kıvrım `i-pixel` |
| Karo ve desen | `i-tile-moon` `i-tile-water` `i-tile-burst` `i-tile-star` (yan yana dizilince sürer), `i-checker`; kıvrım deseni `fill="url(#ayse-blob)"`, hazır tonları `ayse-blob-mavi` `ayse-blob-acik` `ayse-blob-lavanta` |
| Sahne | `s-monument` ışıklı anıt, `s-hills` gece manzarası, `s-silk` ipek, `s-racket` ve `s-islands` saha, `s-cat` kedi ve karalamalar, `s-clouds` bulut penceresi, `s-wind` rüzgârlı gök ve kapı, `s-dissolve` piksel erime, `s-meadow` çayır ve gök, `s-flower` flu çiçek, `s-reader` kitap okuyan yıldız, `s-course` kuşbakışı saha, `s-rabbit` flu ve net tavşan |
| Duygu | `e-mutlu` `e-neseli` `e-memnun` `e-sefkatli` `e-uzgun` `e-gergin` `e-kizgin` `e-saskin` `e-uykuda` … tam liste katalog 30 |
| Cam ikon | `g-folder` `g-cloud` `g-cal` `g-lock` `g-wallet` `g-check` `g-map` `g-social` `g-watch` `g-switch` `g-case` `g-keys` `g-tag` `g-calc` `g-face` `g-film` `g-cards` `g-merge`. Renk: `--gb` arka şekil, `--gf` cam, `--gi` işaret |
| Büyüyen kuş | `b-nest` `b-chick` `b-bird` `b-sleep` (mola) `b-string` (olmadı) |
| Flu karakter | `b-buddy` `b-buddy-sad` `b-buddy-glad`. Renk: `--gb` gövde, `--gl` göz kapağı |
| Kişi | `a-1` … `a-6`, yuvarlak portre |

## Çizerken

Kullanıcı üç kez aynı şeyi işaretledi: parçaları birbirine değmeyen, yanlış yerde duran, kaba çizim. Aşağıdakiler onu önler.

- **Birleşim noktasını hesapla, gözle tahmin etme.** Dal, eğrinin üstündeki noktadan ve o noktanın yönünde başlar (`egri`, `oturt`). Elle yazılmış koordinat yakından bakınca hep kopuk durur.
- **Parıltı bir yere bağlıdır.** Dalın ayrıldığı eklemde veya çizginin ucunda durur; eğrinin ortasına rastgele konmaz.
- **Yörünge noktası çizginin tam üstündedir.** Noktayı elipsin denkleminden al.
- **Kol ve bacak incelerek biter** ve gövdenin içinden başlar. Aynı kalınlıkta çubuk kol kaba görünür. Baş boyna biner, havada durmaz.
- **Kum seyrelerek biter.** Üst taraf dolu, ayaklar seyrek. Soluklaştırmak için `opacity` en az .78 olsun; altında kum taneleri kaybolur ve ayaklar kesilmiş görünür.
- **Çizgi kalınlaşıp incelir** (`serit`). Eşit kalınlıkta uzun kıvrım mürekkep değil tel gibi durur.
- **Gölge ve derinlik ton farkıyla yapılır:** `#000050`, `#000080`, `#3b4bff`, `#8792ff`, `#c9cfff`, beyaz. Siyah yok. Krem kâğıt `#F3F1EA` yalnız damga çizimlerin altında.
- **`.riso` ve `.shapes` içindeki `<svg>` etiketine `viewBox` yazma.** Sembolün kendi `viewBox`'ı var; ikincisi çizimi kaydırıp keser. Oranı `aspect-ratio` ile ver.
- **Nokta baskıyı 1x veya 2x göster**, `image-rendering: pixelated` ile. Ara ölçüde noktalar bozulur ve kareli dalga çıkar. Telefonda küçültme, kırp.
- **Yazının altı sakin olsun.** Nokta baskı veya kumaş üstüne başlık gelecekse o bölgeyi düz renge doğru erit; telefonda figürü başlığın altına indir.
- **SVG filtresinde ve maskesinde yüzde yazma.** Gömülü svg 0×0 olduğu için yüzde sıfıra iner: harita oluşmaz, görüntü kayar ve kenarda dikiş kalır. Ölçüyü px ver (`cam-kir` örnek).
- **Çizim kutusunu `display: none` yapma.** İçindeki maske ve filtre de kapanır; karakter kaybolur veya keskinleşir. `width="0" height="0"` ile gizle.
- **Yarı saydam iki parça üst üste binince bant oluşur.** Bacak gibi eklenen parçayı gövdenin söndüğü oranda koyulaştır ki toplam ton sabit kalsın (`g-bacak`).

Yeni çizimi `scripts/cizim.py` (küçük) veya `scripts/sahne.py` (sahne) içine ekle ve çalıştır; ikisi de svg dosyasını yazar. Ardından `scripts/dokuman.py` çalıştır, dokümana gömülür. Nokta baskı figür, `scripts/baski.py` içinde üç boyutlu şekil olarak kurulur (numpy ve Pillow ister, yarım dakika sürer); önce `python scripts/baski.py dene <ad> dene.png` ile tek resme bak. Üretilen svg'yi elle düzenleme. Sonra çizime **en az 300 piksel boyda** bak: küçükken gizlenen kopukluk orada görünür.
