# Renk, yazı ve tarz rehberi

Bu dosyayı `scripts/dokuman.py` üretir, elle düzenleme. Görsel hali: `assets/dokuman.html`. Kaynak: Ayşe'nin gönderdiği numaralı kareler.

Varsayılan her zaman ayse-design'dır: lacivert, Poppins, küçük harf. Aşağıdakiler, kullanıcı "2. paletle yap", "göksel çizgi tarzında olsun", "3 numaralı kareye benzesin" dediğinde veya poster, kapak, marka gibi arayüz dışı işte kullanılır. Arayüzün içinde renk ve font değiştirme.

## Paletler

Renkler koyudan açığa. "Renkli" olanları yalnız kullanıcı adıyla isterse kullan. Her karenin kendi beş rengi `assets/renkler.json` içinde (numara → hex).

| # | Ad | Renkler | Ne için | Kareler | |
|---|---|---|---|---|---|
| 1 | lacivert mürekkep | `#121489` `#59579f` `#9892b9` `#c0b9cb` `#f5ebe1` | damga çizim, davetiye, boş ekran | 68–73, 76–79 | dile uygun |
| 2 | kobalt baskı | `#0001bb` `#2828b4` `#6c6db9` `#cacddc` `#e0e2be` | nokta baskı, kapak, açılış sayfası | 45, 46, 148, 165 | dile uygun |
| 3 | elektrik mavi | `#0605ef` `#3738cd` `#6566c9` `#9798dd` `#f3f4f4` | poster, ızgaralı sayfa, etkinlik | 11, 146, 151, 155, 157, 168 | dile uygun |
| 4 | indigo ızgara | `#12133d` `#3a3db8` `#7b7fe0` `#c9cbf2` `#f2f2fa` | grafik, ton basamağı, açık mod | 12 | dile uygun |
| 5 | gece yarım ton | `#0b0e1a` `#1e2a5a` `#3b6be0` `#8fd3ff` `#e6f7ff` | gece ekranı, uyku, müzik | 14 | dile uygun |
| 6 | gece parıltısı | `#08090c` `#0f1218` `#1f3fff` `#47c6ff` `#d9fbff` | koyu zeminde tek canlı mavi | 15 | dile uygun |
| 7 | lavanta geçiş | `#00003d` `#0600af` `#0033ff` `#977dff` `#ffccf2` | geçiş, kapak, yükleme ekranı | 115 | dile uygun |
| 8 | dört mavi | `#1747bb` `#276ce4` `#0589fd` `#d0c5f4` `#ece6da` | marka paneli, etiket, kart serisi | 181 | dile uygun |
| 9 | lavanta ve kömür | `#2e2b26` `#5d6a9a` `#809aee` `#bacbf2` `#f5ede1` | marka kılavuzu, desen | 188 | dile uygun |
| 10 | gökyüzü | `#025ec5` `#186cc5` `#3a83c9` `#9bc5e8` `#feffff` | hava, gezi, yaz afişi | 17, 44, 58, 137, 170 | dile uygun |
| 11 | buz ve cam | `#4a8ef5` `#66a2f6` `#9bc2f3` `#c4d7f1` `#f7f8fa` | cam kart, sağlık, su | 28, 62, 166 | dile uygun |
| 12 | derin su | `#040730` `#07154d` `#134490` `#2f6dd7` `#599ae0` | koyu fotoğraf üstü, sakin mod | 107, 110 | dile uygun |
| 13 | sığ su | `#1946a4` `#549cd5` `#a1b8ff` `#b4ccfa` `#d3edfc` | flu zemin, meditasyon | 173, 175 | dile uygun |
| 14 | eski gravür | `#214f99` `#3e63a1` `#6a83af` `#94a2bd` `#ddd4cb` | altbilgi, pul, gezi yazısı | 80, 126 | dile uygun |
| 15 | gri ve tek mavi | `#032ef6` `#636363` `#c5c5c5` `#eaeaea` `#ffffff` | sade menü, ayarlar | 16, 32, 129–133 | dile uygun |
| 16 | kubbe ve ateş | `#2855c7` `#7696ea` `#aabcf0` `#edeef9` `#db744c` | tek anıt, tek sıcak ışık | 2, 3 | renkli |
| 17 | mercan ve kobalt | `#0259dd` `#84affb` `#ffe1d7` `#ff6648` | canlı marka, ambalaj | 196 | renkli |
| 18 | mavi ve limon | `#0f3cc1` `#8ba2f0` `#6facda` `#ffff8b` `#f2e592` | çocuk, yaz, eğlence | 43, 194 | renkli |
| 19 | turkuaz geçiş | `#488dcc` `#82cdec` `#8aece8` `#aee5f0` `#f1fcfc` | ferah flu zemin | 13, 190 | renkli |
| 20 | yaz geçişi | `#73a9ad` `#90c8ac` `#c4dfaa` `#f5f0bb` | doğa, yavaş yaşam | 171, 193 | renkli |
| 21 | bahar pembesi | `#f35d82` `#fb91a4` `#f9d5dc` `#fefefe` `#cceada` | kutlama, bahar kampanyası | 117, 192, 195, 197 | renkli |
| 22 | kort yeşili | `#082d1b` `#165136` `#3b975e` `#57ad67` `#f7f8fa` | spor, doğa fotoğrafı | 6, 7, 23, 29 | renkli |
| 23 | gün batımı | `#334c92` `#d3979d` `#e9886b` `#e9782a` `#e1a431` | grenli geçiş, albüm kapağı | 81, 21, 109 | renkli |
| 24 | mor alacakaranlık | `#3c3750` `#645770` `#8c7290` `#b4a1b4` `#ece8ee` | rüya, uyku, masal | 108, 104, 116 | renkli |
| 25 | isviçre kırmızısı | `#020202` `#fb4007` `#d2c4b0` `#f5efe4` | tipografik poster | 56, 140, 142 | renkli |
| 26 | pastel sis | `#c5c5ca` `#cde6f9` `#d8d0f8` `#feccd6` `#f8f6fa` | yapay zekâ ekranı, asistan | 182–185 | renkli |
| 27 | siyah mürekkep | `#07050a` `#5d5b5c` `#888685` `#b0afad` `#fcfbfa` | bizde siyahın yerine lacivert gelir | 83–96, 98, 101 | renkli |

Geçişler:

- **gece inişi**: `linear-gradient(180deg, #0033ff, #0600af 55%, #00003d)`
- **lavanta**: `linear-gradient(180deg, #c9cfff, #977dff 40%, #0033ff)`
- **buz**: `linear-gradient(160deg, #f4f4ff, #c9cfff 45%, #8792ff)`
- **lacivert ışık**: `radial-gradient(60% 70% at 78% 16%, #ffffff, #aeb8ff 34%, transparent 78%), radial-gradient(70% 80% at 20% 60%, #3b4bff, transparent 78%), #000080`
- **alttan ışık**: `radial-gradient(90% 70% at 50% 108%, #ffffff, #8792ff 34%, transparent 76%), linear-gradient(#000050, #000080)`
- **ufuk**: `linear-gradient(180deg, #000060 0 30%, #2f3fd6 58%, #aeb8ff 78%, #f4f4ff)`

## Yazı tipleri

Arayüzde yalnız Poppins. Diğerleri yalnız poster, kapak veya logo denemesinde ve kullanıcı isterse; hepsi Google Fonts'ta ücretsiz ve Türkçe harfleri tam. Görseldeki fontun kendisi değil, en yakın karşılığıdır.

| Görünüş | Font | Ne için | Kareler |
|---|---|---|---|
| geometrik, kalın | Poppins | arayüzün tamamı, senin fontun | 17, 30, 34 |
| sıkı grotesk | Inter Tight | kısa cümle, afiş, manifesto | 47, 134, 149, 163 |
| geniş ve ağır | Archivo | marka adı, y2k başlık | 64, 95, 155 |
| dar ve dev | Anton | kampanya, etkinlik adı | 139, 140, 172 |
| yüksek kontrast serif | Bodoni Moda | film afişi, dergi kapağı | 121, 124, 169 |
| eğik serif | Playfair Display | grotesk başlığın yanındaki ikinci satır | 138–140, 148, 171 |
| ince serif | Instrument Serif | zarif başlık, sergi | 82, 146 |
| süslü, dolgun serif | Abril Fatface | renk kartı, ambalaj | 162, 181 |
| piksel | Pixelify Sans | oyun, 404, tek kelime | 136, 148, 164, 194 |
| köşeli, teknik | Tektur | geliştirici ürünü, etkinlik | 11, 155, 165 |
| daktilo | JetBrains Mono | küçük bilgi, hex kodu, saat | 12–15, 48, 61 |
| ince göksel | Poiret One | gece, astroloji, davetiye | 115, 119 |
| kaligrafi | Pinyon Script | başlıkta tek harf veya tek kelime | 122, 157, 159, 187 |
| bağlı logo yazısı | Pacifico | yalnız logo; bizde elyazisi.py yazar | 53, 54, 56, 57 |
| elle yazılmış | Patrick Hand | duvar takvimi, not | 9, 74 |

Eşleşmeler: kalın grotesk + eğik serif (kare 139, 140); piksel + eğik serif (kare 148); geniş + daktilo (kare 12, 64); grotesk + kaligrafi (kare 157, 159). Bir işte en çok iki font.

## Tasarım tarzları

Tarzın çizim biçimini al, rengini lacivert tut.

| # | Tarz | Nasıl anlaşılır | Nerede | Kareler | Katalog |
|---|---|---|---|---|---|
| 1 | buzlu cam | arkası flu görünür, kenarı ince ve parlak | kart, menü, widget | 19, 20, 23, 24, 28–30 | 11, 17, 101 |
| 2 | flu ışık | kenarı olmayan renk lekeleri, üstünde ince kum | kapak, zemin, karşılama | 21, 49, 63, 65, 109, 186 | 10, 16, 63, 97 |
| 3 | yarım ton | ışık, büyüyüp küçülen noktalara döner | poster, müzik, gece | 14, 42, 99, 100 | 13, 115 |
| 4 | dither | iki renk, düzenli kare noktalar | kapak görseli, teknik ürün | 12, 13, 45, 46, 149, 178 | 24, 79, 119 |
| 5 | piksel | basamaklı kenar, kopan kareler | geçiş, oyun, 404 | 136, 146, 160, 164, 165 | 44, 95, 126 |
| 6 | çizgi tarama | görsel yatay çizgilerden oluşur, gölgede kalınlaşır | maskot, açılış sayfası | 136, 146 | 31 |
| 7 | gravür | pul ve banknot gibi ince dalgalı çizgi | altbilgi, rozet, gezi | 17, 80, 126 | 31, 41, 69 |
| 8 | damga baskı | tek mürekkep, boşluklu doku, düz siluet | boş ekran, başarı, ayraç | 68–73, 76–79 | 28, 88, 96 |
| 9 | göksel çizgi | kalınlaşıp incelen kıvrım, ucunda iğne parıltı | başlık altı, bölüm arası | 75, 90–93, 97, 119 | 35, 87 |
| 10 | y2k şekil | küre, yıldız, dama, halka; tek renk | rozet, süs, poster | 94–96, 111 | 33, 68 |
| 11 | yumuşak kabartma | aynı renkten yüzey, biri çıkık biri gömülü | saat, çalar, tek panel | 32, 35, 38, 39 | 27, 112, 113 |
| 12 | bento | farklı boyda kutular tek ızgarada | özellikler, özet ekranı | 8, 30, 36, 188 | 59, 76 |
| 13 | sade panel | çok boşluk, gri tonlar, tek koyu parça | menü, ayar, onboarding | 18, 37, 129–133 | 40, 81 |
| 14 | pastel asistan | soluk ışık, kelimenin içinde renkli hap | yapay zekâ özeti, sohbet | 51, 182–185 | 50, 51 |
| 15 | isviçre düzeni | görünen ızgara, dev rakam, sola yaslı yazı | afiş, takvim, program | 40, 142, 163 | 25, 46, 77 |
| 16 | tipografik poster | görsel yok, cümle basamak basamak iner | manifesto, kapak, bekleme | 47, 137, 157, 160, 170 | 23, 42, 90 |
| 17 | bozulan yazı | kelimenin kendisi kayar, erir, püskürür | logo denemesi, albüm, afiş | 41, 42, 48, 49 | 114, 120, 121 |
| 18 | eğilen ızgara | düz kareler bir noktada şişer veya çöker | sergi, teknik etkinlik | 111, 168 | 94 |
| 19 | ince şema | halka, ışın ve ince çizgiyle bağlanan etiketler | veri afişi, süreç anlatımı | 38, 122, 162, 175, 179 | 38, 49 |
| 20 | akışkan desen | köşesiz, birbirine akan lekeler | paket, boş ekran zemini | 144, 188, 196 | 45, 128 |
| 21 | kâğıt kolaj | yırtık kenar, bant, kesilmiş baskı parçası | hakkında sayfası, seçki | 127, 143, 145 | 119 |
| 22 | maksimalizm | boş yer yok, her parça ayrı desen | tek seferlik afiş | 141, 151, 153 | 75, 88 |
| 23 | acid grafik | sıvı gibi bükülen eş çizgiler | müzik, gece etkinliği | 123, 139 | 34, 94 |
| 24 | ısı haritası | siluetin içi kat kat ışık, kenarı flu | spor, müzik kapağı | 102, 123 | 67 |
| 25 | retro gelecek | kubbe, ray, halkalı gezegen; düz geometrik | lansman, bilim, gezi | 140 | 46, 69 |
| 26 | frutiger aero | gök, çimen, saydam kabarcık, iyimser hava | hava, sağlık, açılış | 17, 44, 138, 172 | 78, 83, 117 |
| 27 | üç boyutlu nesne | mat, köşesi yumuşak tek nesne | dosya, boş klasör, yükleme | 16, 51, 61 | 122 |
| 28 | sıvı metal | yansıması kıvrılan parlak yüzey | ekranda tek özel düğme | 25, 102, 128, 150 | 43, 102 |
| 29 | el yazısı logo | tek kalem çizgisi, harfler birleşik | yalnız logo ve imza | 53–57 | 123, 124 |
| 30 | karakter | iki göz, az çizgi, tek duygu | karşılama, mola, boş ekran | 22, 37, 58, 61 | 26, 30, 98, 111 |

Sevmediği: kalem taraması ve siyah mürekkep çizim (84–88). görsellerde var, dilinde yok.

## Şablonlar

Kod: `assets/sablonlar.html` (her şablon `<!-- şablon:ad -->` ile başlar), stil `assets/web/sablonlar.css`, davranış `assets/web/sablonlar.js`. Şablon kendi kutusunun genişliğine göre yerleşir. İçindeki örnek metni projenin gerçek içeriğiyle değiştir.

| # | Şablon | İçinde | Kod adı |
|---|---|---|---|
| 1 | web sitesi | menü, kapak, özellik, adım, fiyat, sorular, kapanış, altbilgi. | `web-sitesi` |
| 2 | takvim | ay ve gündem, hafta planı, ana ekran widget'ı. oklar ve günler çalışır. | `takvim-ay`, `takvim-hafta`, `takvim-widget` |
| 3 | bildirim | kilit ekranı, bildirim merkezi, kısa bildirim, hap, şerit, izin, rozet. | `bildirim-kilit`, `bildirim-merkezi`, `bildirim-kisa`, `bildirim-hap`, `bildirim-izin`, `bildirim-rozet` |
| 4 | giriş | e-posta, şifre, bağlantıyla giriş. | `giris` |
| 5 | ana ekran | selam, sıradaki iş, bugünün listesi, alt menü. | `ana-ekran` |
| 6 | sohbet | asistanla yazışma, cevap kartı, öneri. | `sohbet` |
| 7 | ayarlar | profil, anahtarlar, hesap. | `ayarlar` |
| 8 | boş, yükleniyor, hata | her ekranın üç hali. | `durumlar` |
| 9 | panel | yan ray, büyük sayı, haftalık grafik, liste. | `panel` |
| 10 | duyuru | üç afiş düzeni: ışık, ızgara, manzara. | `duyuru` |

Bildirim metni:

- **başlık**: ne oldu, en çok 30 harf: "diş randevusu bir saat sonra"
- **açıklama**: işe yarayan tek ayrıntı: "yola 14.20'de çıkman yeter"
- **eylem**: en çok iki düğme, biri dolu
- **sıklık**: günde üç; gece 22 ile 08 arası sessiz
