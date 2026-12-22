---
name: ayse-design
description: "ayse-design, Ayşe'nin tasarım dili: lacivert #000080, kalın Poppins, tamamı küçük harf, flu ve kumlu ışıklı zemin, buzlu cam. Hazır token ve bileşenleriyle her teknolojide aynı görünümü verir (HTML/CSS, React, Next.js, Tailwind, Flutter, React Native). Ekran görüntüsüyle ilerleyen süreci ve beğeni kaydını da yönetir. Use this skill whenever the user asks to design, build, style, restyle or review any app screen, UI, dashboard, component, prototype or theme, even if they don't mention a style: 'haydi tasarla', 'tasarla', 'tasarımını yap', 'arayüz yap', 'ekran tasarla', 'bunu güzelleştir', 'benim tasarımımla yap', 'kendi tarzım', 'design this app', 'make the UI', or sends a UI screenshot saying 'bunu sevdim', 'bunu ekle', 'şöyle olsun', 'katalogdan 3'. Load it before choosing any color, font, radius or layout. For visual values it takes precedence over landing-page-design, figma-designer and better-ui. Skip it only when the project is a client's or course's own brand."
---

# ayse-design

Teknoloji projeden projeye değişir, görünüm değişmez. Bu yüzden değerler tek bir dosyada, `tokens.json` içinde durur ve her teknolojinin tema dosyası ondan üretilir. Yeni bir projede renk, font veya boşluk seçme; hazır dosyayı kopyala ve ekranı kur.

Kaynak: Ayşe'nin eski sohbetlerinde her projede tekrar istediği kurallar. Ayrıntısı `references/begeniler.md` içinde. **Projeye yeni bir `design.md` yazma veya isteme**; bu skill onun yerini tutar.

## Projeye başlarken

1. Projenin teknolojisini bul. Projede zaten bir marka veya tema varsa ve kullanıcı bu tarzı istemediyse sor, üstüne yazma.
2. Aşağıdaki dosyaları projenin tema klasörüne **kopyala**. Değerleri elle yeniden yazma, çünkü sürümler zamanla birbirinden ayrılır.

| Teknoloji | Kopyalanacak dosyalar (`assets/` içinde) |
|---|---|
| HTML, CSS veya herhangi bir web çerçevesi | `web/tokens.css`, `web/components.css`, `web/gorseller.css` |
| React / Next.js + Tailwind v4 | `web/` klasörünün tamamı |
| Flutter | `flutter/ayse_tokens.dart`, `flutter/ayse_theme.dart` |
| React Native / Expo | `react-native/tokens.ts`, `react-native/ayse.tsx` |
| Başka bir teknoloji | `tokens.json` dosyasını o dilin temasına çevir |

3. [references/begeniler.md](references/begeniler.md) dosyasını oku. Kullanıcının daha önce sevdiği ve istemediği şeyler orada; aynı şeyi ona ikinci kez söyletme.
4. Kurulum ayrıntısı, bileşen listesi ve ekran kalıpları için [references/kurulum-ve-bilesenler.md](references/kurulum-ve-bilesenler.md) dosyasını oku.
5. Ekranı kur, sonra en alttaki kontrol listesini gerçek ekran görüntüsü üzerinde uygula.

## Kullanıcı nasıl çalışıyor

Figma kullanmıyor. Kodla yaptırıyor, sonuca bakıyor, ekran görüntüsü atıyor, sevdiği özelliği ekletiyor. Bu yüzden:

- **"Haydi tasarla" yeterli bir istektir.** Tarzı belli ve bu dosyada. Renk, font veya stil sorma, farklı yönler sunma, onay bekleme. Projeyi oku, hangi ekranların gerektiğini kendin çıkar ve en önemli ekrandan başlayarak bu dille kur.
- **Yalnız ne yapılacağı hiç anlaşılmıyorsa** (boş klasör, konu yok) tek soru sor: "Ne uygulaması?"
- **Bitmiş göster.** Ekranı çalıştır, görüntüsünü al, listeyle kontrol et, düzelt, sonra göster.
- **Ekran görüntüsü gelince** [references/ekran-goruntusu-akisi.md](references/ekran-goruntusu-akisi.md) dosyasını oku ve uygula.
- **Sevdiğini kaydet.** "Bunu sevdim", "hep böyle olsun" dediğinde `begeniler.md` dosyasına yaz. Skill böylece her projede biraz daha ona benzer.

## Hazır görseller

Yeni bir görsel uydurmadan önce kataloğa bak: `assets/katalog.html` (kod ve örnek), `assets/web/gorseller.css` (stil). Uygun olanı kendin seç; kullanıcı numarasıyla veya adıyla da isteyebilir.

1 Hafta şeridi · 2 Alışkanlık ızgarası · 3 İlerleme halkası · 4 Gel-git eğrisi · 5 Ritim çubukları · 6 Zaman akışı · 7 İkili kart ızgarası · 8 Adım çizgisi · 9 Sohbet · 10 Flu kapak · 11 Buzlu cam · 12 Yağmurlu cam

10, 11 ve 12 en sevdiği blurlu görünümlerdir. Her uygulamanın en az bir ana ekranında birini kullan: özet için 10, fotoğraf varsa 11, karşılama veya boş ekran için 12. Aynı ekrana ikisini koyma.

Bir ekrana içeriğin gerektirdiği kadarını koy, çoğunlukla bir veya iki tane. Flutter ve React Native'de aynı ölçü ve token'larla yeniden kur; katalogdaki HTML ölçü kaynağıdır.

## Bu tarzı tanınır yapan beş şey

1. **Lacivert `#000080` baskın.** Varsayılan ekran lacivert zemin ve beyaz yazıdır. Açık mod da soluk lacivert zemin ve lacivert yazı kullanır, düz beyaz değildir. İkinci bir vurgu rengi yok; mor, turuncu ve camgöbeği yok.
2. **Poppins, kalın.** Başlık, düğme, sayı ve kart adı 700; etiket 600; açıklama 500. Başka font yok.
3. **Hepsi küçük harf.** Başlık, düğme, menü, gövde. Kod, e-posta ve kullanıcının girdiği metin olduğu gibi kalır.
4. **Flu ışık ve buzlu cam.** Zeminde lacivert ile beyaz arası bulanık ışık ve hafif kumlu doku (`ambient`). Üstünde arkasını flu gösteren cam kart, ince kenar, 20 köşe. Cam düz rengin üstünde görünmez; arkasında mutlaka ışık veya görsel olsun. Kartın üstüne parlama ekleme, cam içine cam koyma.
5. **Az yazı, bol boşluk.** iOS uygulaması gibi temiz. Ekranda tek ana iş ve tek dolu düğme.

## Kurallar

**Renk.** Yalnız token adlarını kullan, ekrana ham renk kodu yazma. Ana düğme lacivert zeminde beyaz, açık zeminde laciverttir. Kırmızı, sarı ve yeşil yalnız durum bildirir; yanında yazı veya ikon olur.

**Yazı.** `display`, `title`, `section`, `card`, `body`, `small`, `button`, `label` dışında boy yok. En küçük yazı 12. İtalik ve büyük harf yok. Türkçe sayfada `lang="tr"` yaz. "AI" gibi kısaltmaları doğrudan "ai" yaz, yoksa "aı" olur. Flutter ve React Native'de metni elle küçük harfle yaz.

**Yoğunluk.** Bir kart en çok üç bilgi ve bir eylem taşır. Uzun içeriği sekmeye veya açılır bölüme böl. Listede son 3 ile 5 öğe görünsün, kalanı "tümünü gör" arkasında. Sayfanın ne işe yaradığını anlatan kutu koyma; ekran kendini anlatmalı.

**Boşluk ve köşe.** Boşluk: 4, 8, 12, 16, 24, 32, 48, 64. Kart içi 16, kartlar arası 12, bölümler arası 24. Köşe: düğme, alan ve seçenek 12, kart 20, gezinme 24, alt sayfa 28.

**Cam ne zaman kullanılmaz.** Uzun tablo, uzun metin ve kod alanı `solid` yüzey ister; yoğun metnin arkasında bulanıklık okumayı zorlaştırır. Cam içine cam koyma, içerideki gruplamayı boşluk ve `line` ile yap. Uzun kaydırmalı listelerde her satıra ayrı bulanıklık verme, listeyi tek cam kartın içine al; telefonda kaydırma takılır.

**İkon.** Tek aile, aynı kalınlıkta çizgi ikon: Ionicons outline. Yeni ekranda gezinme ve düğmeye emoji koyma. Kullanıcının projesinde var olan emojileri silme, geri istiyor.

**Hareket.** İçerik ekrana gelirken hafifçe yükselir (`enter`, 300 ms), sayfalar arası yumuşak geçiş olur. Uzun web sayfasında akıcı kaydırma için Lenis, sahne için GSAP kullanılabilir. Uygulama ekranında kütüphane ekleme. "Hareketi azalt" ayarına uy.

**Dil.** Sakin, kısa, suçlamayan. Yarım kalan iş için "Başarısız" yerine "Olmadı", "Seri bozuldu" yerine "Yarın devam". Hata mesajı ne olduğunu ve ne yapılacağını söyler. Düğme yapacağı işi söyler: "Niyet ekle", "Projeyi aç". Gerçek içerik yaz, uydurma istatistik veya yorum koyma.

**Ulaşılabilirlik.** Dokunma alanı en az 44. Odak halkası görünür. Her bileşenin üstüne gelme, basılı, odak, pasif, yükleniyor, boş ve hata hali düşünülür.

## Diğer skill'lerle birlikte

Renk, font, köşe, boşluk ve ikon için bu dosya geçerlidir. `landing-page-design` sayfa sırası ve metin için, `animate` hareketin uygulanması için kullanılabilir; onların font ve renk kuralları (Geist, düz gri zemin, gradyan başlık, etiket ve slogan bölümü) burada uygulanmaz.

## Tarzı değiştirmek

Kullanıcı "mavi biraz koyulaşsın", "köşeler daha yuvarlak olsun" gibi bir şey isterse `tokens.json` dosyasını düzenle ve çalıştır:

```
python scripts/build_tokens.py
```

Betik kontrastı denetler ve sorun varsa dosya üretmez. Üretilen dosyaları elle düzenleme. Yalnız tek bir projeye özel istek ise skill'e değil o projeye yaz ve bunu söyle.

## Bitirmeden önce

- [ ] Lacivert baskın, Poppins kalın, her şey küçük harf
- [ ] Blur ilk bakışta fark ediliyor: zeminde flu ışık var, camın arkası seçiliyor
- [ ] Ekranda tek dolu düğme var
- [ ] Koda ham renk, ölçek dışı yazı boyu veya boşluk yazılmadı
- [ ] Açık ve koyu modda ekran görüntüsüne bakıldı
- [ ] 390 genişlikte yatay taşma yok, sabit gezinme içeriği örtmüyor
- [ ] Boş, yükleniyor ve hata halleri var
- [ ] Türkçe karakterler doğru, "aı" gibi bozuk harf yok
- [ ] Gereksiz açıklama, uzun liste ve uzun kart kalmadı
