# Çizim dili

Süs, boş ekran çizimi, poster veya sahne gerektiğinde oku. Önce hazır sete bak; uygun parça varsa yeni çizim yapma.

## Hazır setler

| Dosya | İçinde | Nasıl kullanılır |
|---|---|---|
| `assets/web/cizimler.svg` | 46 küçük çizim (`i-…`) | Dosyayı sayfaya göm, sonra `<svg class="riso"><use href="#i-star"/></svg>` |
| `assets/web/sahneler.svg` | 9 büyük sahne (`s-…`) | Aynı şekilde; zemin veya kapak olarak |
| `assets/web/dither.js` | `ayseDither` (kare nokta), `ayseHalftone` (yuvarlak nokta) | Fotoğrafı veya canvas çizimini tek renk baskıya çevirir |

Dosyayı `<img>` ile çağırma, gömülü olmalı: renk `currentColor` ve `--kagit` ile sayfadan gelir, koyu modda kendiliğinden beyaza döner. Yalnız kullanacağın sembolleri al; tüm sahne dosyası 218 KB. Flutter ve React Native SVG filtrelerini tam çizmeyebilir; kumlu çizimi orada PNG olarak kullan ve gerçek ekranda bak.

| Ne lazım | Semboller |
|---|---|
| Boş ekran, başarı | `i-star` `i-moon` `i-comet` `i-ripple` `i-arch` `i-rainbow` `i-tulip` |
| Yıldız başlı figürler | `i-walker` `i-dancer` `i-balloon` `i-pair` (ipli çift), aralarına `i-garland` |
| Parıltı ve küçük süs | `i-spark` `i-spark-o` `i-sparks` `i-duo` `i-long` `i-star8` `i-cross` `i-hash` `i-rays` |
| Uzay ve logo işareti | `i-orbit` `i-atom` `i-globe` `i-rings` `i-moons` `i-pinwheel` `i-comet2` `i-swoosh` `i-compass` `i-halo` `i-spiral` |
| Köşe ve başlık altı | `i-corner`, `i-sky-a` … `i-sky-d`, `i-sky-line` |
| Karo ve desen | `i-tile-moon` `i-tile-water` `i-tile-burst` `i-tile-star` (yan yana dizilince sürer), `i-checker` |
| Sahne | `s-monument` ışıklı anıt, `s-hills` gece manzarası, `s-silk` ipek, `s-racket` ve `s-islands` saha, `s-cat` kedi ve karalamalar, `s-clouds` bulut penceresi, `s-wind` rüzgârlı gök ve kapı, `s-dissolve` piksel erime |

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
- **Yazının altı sakin olsun.** Nokta baskı veya kumaş üstüne başlık gelecekse o bölgeyi düz renge doğru erit; telefonda figürü başlığın altına indir.

Yeni çizimi `scripts/cizim.py` (küçük) veya `scripts/sahne.py` (sahne) içine ekle ve çalıştır; ikisi de svg dosyasını yazar ve kataloğa gömer. Üretilen svg'yi elle düzenleme. Sonra çizime **en az 300 piksel boyda** bak: küçükken gizlenen kopukluk orada görünür.
