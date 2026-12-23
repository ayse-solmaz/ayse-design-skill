"""assets/dokuman.html ve references/renk-yazi-tarz.md dosyalarını üretir: renk, yazı, tarz, şekil, şablon, katalog, renk atlası.
Şablonların kodu assets/sablonlar.html, katalog parçalarının kodu assets/parcalar.html içindedir; değiştirince bunu çalıştır.
   python scripts/dokuman.py
   python scripts/dokuman.py --tek dosya.html
       tek dosyalık sürüm; stil ve betikler içine gömülür. Dokümana referans görseli konmaz, yalnız renkleri durur."""
import argparse
import colorsys
import html
import json
import re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
A = KOK / 'assets'

# ad, renkler, kareler, ne işe yarar, dile uygun mu, kodlar görselde yazıyor mu
PALET = [
    ('lacivert mürekkep', '#121489 #59579f #9892b9 #c0b9cb #f5ebe1', '68–73, 76–79', 'damga çizim, davetiye, boş ekran', 1, 0),
    ('kobalt baskı', '#0001bb #2828b4 #6c6db9 #cacddc #e0e2be', '45, 46, 148, 165', 'nokta baskı, kapak, açılış sayfası', 1, 0),
    ('elektrik mavi', '#0605ef #3738cd #6566c9 #9798dd #f3f4f4', '11, 146, 151, 155, 157, 168', 'poster, ızgaralı sayfa, etkinlik', 1, 0),
    ('indigo ızgara', '#12133d #3a3db8 #7b7fe0 #c9cbf2 #f2f2fa', '12', 'grafik, ton basamağı, açık mod', 1, 1),
    ('gece yarım ton', '#0b0e1a #1e2a5a #3b6be0 #8fd3ff #e6f7ff', '14', 'gece ekranı, uyku, müzik', 1, 1),
    ('gece parıltısı', '#08090c #0f1218 #1f3fff #47c6ff #d9fbff', '15', 'koyu zeminde tek canlı mavi', 1, 1),
    ('lavanta geçiş', '#00003d #0600af #0033ff #977dff #ffccf2', '115', 'geçiş, kapak, yükleme ekranı', 1, 1),
    ('dört mavi', '#1747bb #276ce4 #0589fd #d0c5f4 #ece6da', '181', 'marka paneli, etiket, kart serisi', 1, 1),
    ('lavanta ve kömür', '#2e2b26 #5d6a9a #809aee #bacbf2 #f5ede1', '188', 'marka kılavuzu, desen', 1, 0),
    ('gökyüzü', '#025ec5 #186cc5 #3a83c9 #9bc5e8 #feffff', '17, 44, 58, 137, 170', 'hava, gezi, yaz afişi', 1, 0),
    ('buz ve cam', '#4a8ef5 #66a2f6 #9bc2f3 #c4d7f1 #f7f8fa', '28, 62, 166', 'cam kart, sağlık, su', 1, 0),
    ('derin su', '#040730 #07154d #134490 #2f6dd7 #599ae0', '107, 110', 'koyu fotoğraf üstü, sakin mod', 1, 0),
    ('sığ su', '#1946a4 #549cd5 #a1b8ff #b4ccfa #d3edfc', '173, 175', 'flu zemin, meditasyon', 1, 0),
    ('eski gravür', '#214f99 #3e63a1 #6a83af #94a2bd #ddd4cb', '80, 126', 'altbilgi, pul, gezi yazısı', 1, 0),
    ('gri ve tek mavi', '#032ef6 #636363 #c5c5c5 #eaeaea #ffffff', '16, 32, 129–133', 'sade menü, ayarlar', 1, 0),
    ('kubbe ve ateş', '#2855c7 #7696ea #aabcf0 #edeef9 #db744c', '2, 3', 'tek anıt, tek sıcak ışık', 0, 0),
    ('mercan ve kobalt', '#0259dd #84affb #ffe1d7 #ff6648', '196', 'canlı marka, ambalaj', 0, 1),
    ('mavi ve limon', '#0f3cc1 #8ba2f0 #6facda #ffff8b #f2e592', '43, 194', 'çocuk, yaz, eğlence', 0, 1),
    ('turkuaz geçiş', '#488dcc #82cdec #8aece8 #aee5f0 #f1fcfc', '13, 190', 'ferah flu zemin', 0, 0),
    ('yaz geçişi', '#73a9ad #90c8ac #c4dfaa #f5f0bb', '171, 193', 'doğa, yavaş yaşam', 0, 1),
    ('bahar pembesi', '#f35d82 #fb91a4 #f9d5dc #fefefe #cceada', '117, 192, 195, 197', 'kutlama, bahar kampanyası', 0, 0),
    ('kort yeşili', '#082d1b #165136 #3b975e #57ad67 #f7f8fa', '6, 7, 23, 29', 'spor, doğa fotoğrafı', 0, 0),
    ('gün batımı', '#334c92 #d3979d #e9886b #e9782a #e1a431', '81, 21, 109', 'grenli geçiş, albüm kapağı', 0, 0),
    ('mor alacakaranlık', '#3c3750 #645770 #8c7290 #b4a1b4 #ece8ee', '108, 104, 116', 'rüya, uyku, masal', 0, 0),
    ('isviçre kırmızısı', '#020202 #fb4007 #d2c4b0 #f5efe4', '56, 140, 142', 'tipografik poster', 0, 0),
    ('pastel sis', '#c5c5ca #cde6f9 #d8d0f8 #feccd6 #f8f6fa', '182–185', 'yapay zekâ ekranı, asistan', 0, 0),
    ('siyah mürekkep', '#07050a #5d5b5c #888685 #b0afad #fcfbfa', '83–96, 98, 101', 'bizde siyahın yerine lacivert gelir', 0, 0),
]
GECIS = [
    ('gece inişi', 'linear-gradient(180deg, #0033ff, #0600af 55%, #00003d)'),
    ('lavanta', 'linear-gradient(180deg, #c9cfff, #977dff 40%, #0033ff)'),
    ('buz', 'linear-gradient(160deg, #f4f4ff, #c9cfff 45%, #8792ff)'),
    ('lacivert ışık', 'radial-gradient(60% 70% at 78% 16%, #ffffff, #aeb8ff 34%, transparent 78%), radial-gradient(70% 80% at 20% 60%, #3b4bff, transparent 78%), #000080'),
    ('alttan ışık', 'radial-gradient(90% 70% at 50% 108%, #ffffff, #8792ff 34%, transparent 76%), linear-gradient(#000050, #000080)'),
    ('ufuk', 'linear-gradient(180deg, #000060 0 30%, #2f3fd6 58%, #aeb8ff 78%, #f4f4ff)'),
]
CIFT = [('#ffffff', '#000080', 'ana ekran'), ('#000080', '#ffffff', 'dolu düğme, koyu mod'), ('#000080', '#e9e9f6', 'açık mod'), ('#000080', '#c9cfff', 'etiket, seçili gün'), ('#ffffff', '#2f3fd6', 'kapak, afiş'), ('#ffffff', '#3b4bff', 'büyük yazı, kapak')]

# görünüş, en yakın ücretsiz font, css, kareler, ne işe yarar
FONT = [
    ('geometrik, kalın', 'Poppins', "font:700 1em 'Poppins'", '17, 30, 34', 'arayüzün tamamı, senin fontun'),
    ('sıkı grotesk', 'Inter Tight', "font:700 1em 'Inter Tight';letter-spacing:-.05em", '47, 134, 149, 163', 'kısa cümle, afiş, manifesto'),
    ('geniş ve ağır', 'Archivo', "font:800 .82em 'Archivo';font-stretch:125%", '64, 95, 155', 'marka adı, y2k başlık'),
    ('dar ve dev', 'Anton', "font:400 1.04em 'Anton'", '139, 140, 172', 'kampanya, etkinlik adı'),
    ('yüksek kontrast serif', 'Bodoni Moda', "font:700 1em 'Bodoni Moda'", '121, 124, 169', 'film afişi, dergi kapağı'),
    ('eğik serif', 'Playfair Display', "font:italic 600 1em 'Playfair Display'", '138–140, 148, 171', 'grotesk başlığın yanındaki ikinci satır'),
    ('ince serif', 'Instrument Serif', "font:400 1.16em 'Instrument Serif'", '82, 146', 'zarif başlık, sergi'),
    ('süslü, dolgun serif', 'Abril Fatface', "font:400 1em 'Abril Fatface'", '162, 181', 'renk kartı, ambalaj'),
    ('piksel', 'Pixelify Sans', "font:600 1.04em 'Pixelify Sans'", '136, 148, 164, 194', 'oyun, 404, tek kelime'),
    ('köşeli, teknik', 'Tektur', "font:600 1em 'Tektur'", '11, 155, 165', 'geliştirici ürünü, etkinlik'),
    ('daktilo', 'JetBrains Mono', "font:500 .92em 'JetBrains Mono'", '12–15, 48, 61', 'küçük bilgi, hex kodu, saat'),
    ('ince göksel', 'Poiret One', "font:400 1.1em 'Poiret One'", '115, 119', 'gece, astroloji, davetiye'),
    ('kaligrafi', 'Pinyon Script', "font:400 1.22em 'Pinyon Script'", '122, 157, 159, 187', 'başlıkta tek harf veya tek kelime'),
    ('bağlı logo yazısı', 'Pacifico', "font:400 .94em 'Pacifico'", '53, 54, 56, 57', 'yalnız logo; bizde elyazisi.py yazar'),
    ('elle yazılmış', 'Patrick Hand', "font:400 1.12em 'Patrick Hand'", '9, 74', 'duvar takvimi, not'),
]
ESLES = [
    ("font:700 1em/1 'Inter Tight';letter-spacing:-.05em", 'yeni sezon', "font:italic 600 1em/1 'Playfair Display'", 'başlıyor', 'kalın grotesk + eğik serif', '139, 140'),
    ("font:600 1.04em/1 'Pixelify Sans'", 'dijital', "font:italic 600 1em/1 'Playfair Display'", 'estetik', 'piksel + eğik serif', '148'),
    ("font:800 .8em/1 'Archivo';font-stretch:125%", 'atölye 04', "font:500 .42em/1.4 'JetBrains Mono'", 'cumartesi, 14.00 / moda', 'geniş + daktilo', '12, 64'),
    ("font:500 1em/1 'Inter Tight';letter-spacing:-.04em", 'şimdi ve', "font:400 1.3em/1 'Pinyon Script'", 'sonra', 'grotesk + kaligrafi', '157, 159'),
]

# ad, önizleme, nasıl anlaşılır, nerede kullanılır, kareler, katalog
S = lambda i, ek='': f'<svg class="{ek}" aria-hidden="true"><use href="#{i}"/></svg>'
TARZ = [
    ('buzlu cam', '<div class="tz t-cam"><i></i><i></i><i></i><div class="frost"><p class="t-label">bugün</p><b>28°</b></div></div>', 'arkası flu görünür, kenarı ince ve parlak', 'kart, menü, widget', '19, 20, 23, 24, 28–30', '11, 17, 101'),
    ('flu ışık', '<div class="tz t-aura"><i></i><i></i></div>', 'kenarı olmayan renk lekeleri, üstünde ince kum', 'kapak, zemin, karşılama', '21, 49, 63, 65, 109, 186', '10, 16, 63, 97'),
    ('yarım ton', '<div class="tz halftone night" style="--h1:24% 88%;--h2:86% 40%"></div>', 'ışık, büyüyüp küçülen noktalara döner', 'poster, müzik, gece', '14, 42, 99, 100', '13, 115'),
    ('dither', '<div class="tz"><canvas data-ciz="dither" data-simge="s-clouds"></canvas></div>', 'iki renk, düzenli kare noktalar', 'kapak görseli, teknik ürün', '12, 13, 45, 46, 149, 178', '24, 79, 119'),
    ('piksel', '<div class="tz t-acik"><canvas data-ciz="piksel"></canvas></div>', 'basamaklı kenar, kopan kareler', 'geçiş, oyun, 404', '136, 146, 160, 164, 165', '44, 95, 126'),
    ('çizgi tarama', '<div class="tz t-acik"><canvas data-ciz="tara" data-simge="s-cat"></canvas></div>', 'görsel yatay çizgilerden oluşur, gölgede kalınlaşır', 'maskot, açılış sayfası', '136, 146', '31'),
    ('gravür', '<div class="tz t-acik"><canvas data-ciz="gravur"></canvas></div>', 'pul ve banknot gibi ince dalgalı çizgi', 'altbilgi, rozet, gezi', '17, 80, 126', '31, 41, 69'),
    ('damga baskı', f'<div class="tz t-damga">{S("i-balloon", "riso")}{S("i-spiral", "riso")}{S("i-dancer", "riso")}{S("i-comet2", "riso")}</div>', 'tek mürekkep, boşluklu doku, düz siluet', 'boş ekran, başarı, ayraç', '68–73, 76–79', '28, 88, 96'),
    ('göksel çizgi', f'<div class="tz t-gok">{S("i-sky-line")}{S("i-sky-a")}{S("i-sky-c")}{S("i-sky-b")}</div>', 'kalınlaşıp incelen kıvrım, ucunda iğne parıltı', 'başlık altı, bölüm arası', '75, 90–93, 97, 119', '35, 87'),
    ('y2k şekil', f'<div class="tz t-y2k">{"".join(S(i) for i in ("i-globe", "i-star8", "i-swoosh", "i-checker", "i-orbit", "i-pinwheel", "i-hash", "i-comet2"))}</div>', 'küre, yıldız, dama, halka; tek renk', 'rozet, süs, poster', '94–96, 111', '33, 68'),
    ('yumuşak kabartma', '<div class="tz t-kab"><span></span><b><i></i></b><em><i></i></em></div>', 'aynı renkten yüzey, biri çıkık biri gömülü', 'saat, çalar, tek panel', '32, 35, 38, 39', '27, 112, 113'),
    ('bento', '<div class="tz t-bento"><i><b>7</b></i><i></i><i></i><i></i></div>', 'farklı boyda kutular tek ızgarada', 'özellikler, özet ekranı', '8, 30, 36, 188', '59, 76'),
    ('sade panel', '<div class="tz t-acik t-sade"><span><i></i><i></i><i></i></span></div>', 'çok boşluk, gri tonlar, tek koyu parça', 'menü, ayar, onboarding', '18, 37, 129–133', '40, 81'),
    ('pastel asistan', '<div class="tz t-pastel"><p>bugün <mark>7 saat</mark> uyudun, <mark>iki mola</mark> verdin.</p></div>', 'soluk ışık, kelimenin içinde renkli hap', 'yapay zekâ özeti, sohbet', '51, 182–185', '50, 51'),
    ('isviçre düzeni', '<div class="tz t-acik t-isv"><b>8</b><p>az öge,<br>net sıra</p><span>cuma<br>19.00</span><i></i></div>', 'görünen ızgara, dev rakam, sola yaslı yazı', 'afiş, takvim, program', '40, 142, 163', '25, 46, 77'),
    ('tipografik poster', '<div class="tz t-tip"><p><span>yavaş</span><span>başla,</span><span>güzel</span><span>bitir.</span></p></div>', 'görsel yok, cümle basamak basamak iner', 'manifesto, kapak, bekleme', '47, 137, 157, 160, 170', '23, 42, 90'),
    ('bozulan yazı', '<div class="tz"><canvas data-yazi="kayma" data-soz="gerçek" role="img" aria-label="gerçek"></canvas></div>', 'kelimenin kendisi kayar, erir, püskürür', 'logo denemesi, albüm, afiş', '41, 42, 48, 49', '114, 120, 121'),
    ('eğilen ızgara', '<div class="tz t-acik"><svg data-ciz="izgara" viewBox="0 0 400 300" aria-hidden="true"></svg></div>', 'düz kareler bir noktada şişer veya çöker', 'sergi, teknik etkinlik', '111, 168', '94'),
    ('ince şema', '<div class="tz t-acik t-sema"><svg data-ciz="sema" viewBox="0 0 400 300" aria-hidden="true"></svg></div>', 'halka, ışın ve ince çizgiyle bağlanan etiketler', 'veri afişi, süreç anlatımı', '38, 122, 162, 175, 179', '38, 49'),
    ('akışkan desen', '<div class="tz t-acik"><svg aria-hidden="true"><rect width="100%" height="100%" fill="url(#ayse-blob-mavi)"/></svg></div>', 'köşesiz, birbirine akan lekeler', 'paket, boş ekran zemini', '144, 188, 196', '45, 128'),
    ('kâğıt kolaj', '<div class="tz t-kolaj"><i class="k1"></i><i class="k2"></i><i class="k3"></i>' + S('i-star8') + '<p>kes, yapıştır</p></div>', 'yırtık kenar, bant, kesilmiş baskı parçası', 'hakkında sayfası, seçki', '127, 143, 145', '119'),
    ('maksimalizm', '<div class="tz t-maks"><i class="m1"></i><i class="m2"></i><i class="m3"></i><i class="m4"></i><i class="m5"></i><i class="m6"></i>' + S('i-rays') + '<p>daha çok</p></div>', 'boş yer yok, her parça ayrı desen', 'tek seferlik afiş', '141, 151, 153', '75, 88'),
    ('acid grafik', '<div class="tz"><canvas data-ciz="acid"></canvas></div>', 'sıvı gibi bükülen eş çizgiler', 'müzik, gece etkinliği', '123, 139', '34, 94'),
    ('ısı haritası', '<div class="tz"><canvas data-ciz="isi" data-simge="i-dancer"></canvas></div>', 'siluetin içi kat kat ışık, kenarı flu', 'spor, müzik kapağı', '102, 123', '67'),
    ('retro gelecek', '<div class="tz"><svg data-ciz="retro" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"></svg></div>', 'kubbe, ray, halkalı gezegen; düz geometrik', 'lansman, bilim, gezi', '140', '46, 69'),
    ('frutiger aero', f'<div class="tz t-aero"><svg viewBox="0 0 1100 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><use href="#s-meadow"/></svg><i></i><i></i><i></i><p>temiz hava</p></div>', 'gök, çimen, saydam kabarcık, iyimser hava', 'hava, sağlık, açılış', '17, 44, 138, 172', '78, 83, 117'),
    ('üç boyutlu nesne', '<div class="tz t-3b"><i></i></div>', 'mat, köşesi yumuşak tek nesne', 'dosya, boş klasör, yükleme', '16, 51, 61', '122'),
    ('sıvı metal', '<div class="tz t-krom"><svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="dk-a" x2="1" y2=".25"><stop stop-color="#000060"/><stop offset=".14" stop-color="#c9cfff"/><stop offset=".24" stop-color="#2f3fd6"/><stop offset=".38" stop-color="#fff"/><stop offset=".5" stop-color="#000080"/><stop offset=".62" stop-color="#8792ff"/><stop offset=".74" stop-color="#fff"/><stop offset=".86" stop-color="#2f3fd6"/><stop offset="1" stop-color="#000060"/></linearGradient><filter id="dk-d" x="0" y="0" width="100%" height="100%"><feTurbulence type="turbulence" baseFrequency=".008 .014" numOctaves="2" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="110" xChannelSelector="R" yChannelSelector="G"/></filter></defs><rect x="-60" y="-60" width="520" height="420" fill="url(#dk-a)" filter="url(#dk-d)"/></svg><span>seç</span></div>', 'yansıması kıvrılan parlak yüzey', 'ekranda tek özel düğme', '25, 102, 128, 150', '43, 102'),
    ('el yazısı logo', '<div class="tz t-acik t-logo">{{LOGO}}</div>', 'tek kalem çizgisi, harfler birleşik', 'yalnız logo ve imza', '53–57', '123, 124'),
    ('karakter', f'<div class="tz t-kar"><svg viewBox="0 -4 142 190" aria-hidden="true"><use href="#b-buddy"/></svg><div>{S("e-mutlu")}{S("e-dusunceli")}{S("e-uykuda")}</div></div>', 'iki göz, az çizgi, tek duygu', 'karşılama, mola, boş ekran', '22, 37, 58, 61', '26, 30, 98, 111'),
]
SEVMEDI = 'kalem taraması ve siyah mürekkep çizim (84–88). görsellerde var, dilinde yok.'

# ad, içinde ne var, (kod adı, genişlik), tür
SABLON = [
    ('web sitesi', 'menü, kapak, özellik, adım, fiyat, sorular, kapanış, altbilgi.', [('web-sitesi', 'engenis')], 'w'),
    ('takvim', 'ay ve gündem, hafta planı, ana ekran widget\'ı. oklar ve günler çalışır.', [('takvim-ay', ''), ('takvim-hafta', ''), ('takvim-widget', '')], ''),
    ('bildirim', 'kilit ekranı, bildirim merkezi, kısa bildirim, hap, şerit, izin, rozet.', [('bildirim-kilit', 'en5'), ('bildirim-merkezi', 'en7'), ('bildirim-kisa', 'en6'), ('bildirim-hap', 'en6'), ('bildirim-izin', 'en6'), ('bildirim-rozet', 'en6')], ''),
    ('giriş', 'e-posta, şifre, bağlantıyla giriş.', [('giris', 'en5')], ''),
    ('ana ekran', 'selam, sıradaki iş, bugünün listesi, alt menü.', [('ana-ekran', 'en5')], ''),
    ('sohbet', 'asistanla yazışma, cevap kartı, öneri.', [('sohbet', 'en5')], ''),
    ('ayarlar', 'profil, anahtarlar, hesap.', [('ayarlar', 'en5')], ''),
    ('boş, yükleniyor, hata', 'her ekranın üç hali.', [('durumlar', 'en7')], ''),
    ('panel', 'yan ray, büyük sayı, haftalık grafik, liste.', [('panel', '')], ''),
    ('duyuru', 'üç afiş düzeni: ışık, ızgara, manzara.', [('duyuru', '')], ''),
]
AD = {'web-sitesi': 'web sitesi', 'takvim-ay': 'ay ve gündem', 'takvim-hafta': 'hafta planı', 'takvim-widget': 'widget', 'bildirim-kilit': 'kilit ekranı', 'bildirim-merkezi': 'bildirim merkezi', 'bildirim-kisa': 'kısa bildirim', 'bildirim-hap': 'hap ve şerit', 'bildirim-izin': 'izin isteme', 'bildirim-rozet': 'rozet ve ayar', 'giris': 'giriş', 'ana-ekran': 'ana ekran'}
BILDIRIM = [('başlık', 'ne oldu, en çok 30 harf: "diş randevusu bir saat sonra"'), ('açıklama', 'işe yarayan tek ayrıntı: "yola 14.20\'de çıkman yeter"'), ('eylem', 'en çok iki düğme, biri dolu'), ('sıklık', 'günde üç; gece 22 ile 08 arası sessiz')]


def kontrast(a, b):
    def p(h):
        v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
        return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
    x, y = sorted((p(a), p(b)), reverse=True)
    return (x + .05) / (y + .05)


def ustune(h):
    if kontrast('#000080', h) >= 4.5:
        return '#000080'
    return '#fff' if kontrast('#ffffff', h) >= 4.5 else '#000030'


def aile(renkler):
    """Karenin baskın renk ailesi: en canlı ve en çok yer kaplayan renge göre."""
    puan = {}
    for i, h in enumerate(renkler):
        r, g, b = (int(h[k:k + 2], 16) / 255 for k in (1, 3, 5))
        t, l, s = colorsys.rgb_to_hls(r, g, b)
        c = s * (1 - abs(2 * l - 1))
        if c < .1:
            continue
        t *= 360
        ad = 'mavi' if 185 <= t < 248 else 'mor, pembe' if 248 <= t < 348 else 'yeşil' if 70 <= t < 185 else 'sıcak'
        puan[ad] = puan.get(ad, 0) + c * (1.4 if i == 0 else 1)
    return max(puan, key=puan.get) if puan else 'gri'


def simgeler(sayfa, hepsi=False):
    """Sayfada <use href="#x">, url(#x) veya data-simge="x" ile çağrılan çizimleri, bağlı desen ve süzgeçleriyle sayfaya koyar.
    hepsi: katalogda çizimler betikten de seçildiği için iki seti bütünüyle koyar."""
    kaynak = '\n'.join((A / 'web' / f).read_text('utf-8') for f in ('cizimler.svg', 'sahneler.svg'))
    parca = {}
    for m in re.finditer(r'<(symbol|linearGradient|radialGradient|pattern|filter|mask|clipPath|marker) id="([^"]+)"(?:[^>]*/>|.*?</\1>)', kaynak, re.S):
        parca.setdefault(m[2], m[0])
    if hepsi:
        return re.sub(r'<!--simge-->.*?<!--/simge-->', lambda _: '<!--simge-->' + re.sub(r'<!--.*?-->', '', kaynak, flags=re.S).strip() + '<!--/simge-->', sayfa, flags=re.S)
    ara = lambda s: [a or b or c for a, b, c in re.findall(r'href="#([\w-]+)"|url\(#([\w-]+)\)|data-simge="([\w-]+)"', s)]
    bos = re.sub(r'<!--simge-->.*?<!--/simge-->', '<!--simge--><!--/simge-->', sayfa, flags=re.S)
    sira, bak = [], ['ayse-riso'] + ara(bos)
    while bak:
        x = bak.pop(0)
        if x not in parca:  # başka bir parçanın içinde tanımlı olabilir
            x = next((k for k, v in parca.items() if f'id="{x}"' in v), x)
        if x in parca and x not in sira:
            sira.append(x)
            bak += ara(parca[x])
    svg = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>\n' + '\n'.join(parca[x] for x in sira) + '\n</defs></svg>'
    return bos.replace('<!--simge--><!--/simge-->', '<!--simge-->' + svg + '<!--/simge-->')


def sablonlar():
    s = (A / 'sablonlar.html').read_text('utf-8')
    return {m[1]: m[2].strip() for m in re.finditer(r'<!-- şablon:([\w-]+) -->(.*?)<!-- /şablon -->', s, re.S)}


def parcalar():
    """assets/parcalar.html: stil, parçalar, betikler ve numara → ad. Betikler yalnız katalog bölümünde çalışacak hale gelir."""
    s = (A / 'parcalar.html').read_text('utf-8')
    stil, govde, js = re.search(r'(<style>.*?</style>)\s*<!--parçalar-->(.*?)<!--/parçalar-->\s*(.*)', s, re.S).groups()
    js = '<script>const KAT = document.getElementById("katalog");</script>\n' + js.strip().replace('document.querySelector', 'KAT.querySelector').replace('r=document)', 'r=KAT)')
    ad = dict(re.findall(r'<h2 class="t-section">(\d+)\. ([^<]*)</h2>', govde))
    return stil, '<div class="sira">' + govde.strip() + '</div>', js, ad


def sayfa():
    e = html.escape
    kart = lambda p: f'<article class="pal" data-hex="{p[1]}"><div class="bar">' + ''.join(f'<button type="button" data-kopya="{h}" style="background:{h};color:{ustune(h)}"><span>{h[1:]}</span></button>' for h in p[1].split()) + f'</div><h4>{PALET.index(p) + 1}. {p[0]}</h4><p>{p[3]}</p><p class="t-label">kare {p[2]}{" · kodu görselde yazıyor" if p[5] else ""}</p></article>'
    tok = json.loads((KOK / 'tokens.json').read_text('utf-8'))
    yaz = [('display', 'günün tek sayfada'), ('title', 'bu hafta'), ('section', 'sıradaki görüşme'), ('card', 'rapor taslağı'), ('body', 'yazdıkların telefonda durur, bağlantı gelince eşitlenir.'), ('small', 'kadıköy, 2. kat'), ('button', 'niyet ekle'), ('label', '23 aralık çarşamba')]
    r = (A / 'web' / 'tokens.css').read_text('utf-8')
    olcu = lambda k: re.search(rf'--type-{k}: (\d+) ([\d.]+)rem/([\d.]+)', r)
    satir = lambda k: (lambda m: f'{m[1]} · {float(m[2]) * 16:g} / {float(m[2]) * float(m[3]) * 16:.0f}')(olcu(k))
    sab, H = sablonlar(), []
    for n, (ad, ne, parca, tur) in enumerate(SABLON, 1):
        ust = f'<header><div><h3>{n}. {ad}</h3><p>{e(ne)}</p></div>' + ('<div class="picks" role="group" aria-label="genişlik"><button class="pick" type="button" data-en="tam" aria-pressed="true">masaüstü</button><button class="pick" type="button" data-en="tel" aria-pressed="false">telefon</button></div>' if tur == 'w' else '') + '</header>'
        ic = ''.join(f'<figure class="{c}" data-sab="{k}"><div class="canli">{sab[k]}</div><figcaption><span>{AD.get(k, k)}</span><button class="btn btn-ghost btn-sm" type="button" data-kod="{k}">kodu kopyala</button></figcaption></figure>' for k, c in parca)
        ek = '<dl class="kural glass">' + ''.join(f'<div><dt>{a}</dt><dd>{e(b)}</dd></div>' for a, b in BILDIRIM) + '</dl>' if ad == 'bildirim' else ''
        H.append((ad, ust, ic + ek))
    grup = lambda ns: ''.join(f'<section class="sablon" id="sablon-{H.index(x) + 1}">{x[1]}<div class="yer">{x[2]}</div></section>' for x in ns)
    tekli = lambda x: f'<section class="sablon" id="sablon-{H.index(x) + 1}">{x[1]}{x[2]}</section>'
    sablon = grup(H[:3]) + f'<div class="yan3">{"".join(tekli(x) for x in H[3:6])}</div><div class="yan2">{tekli(H[6])}{tekli(H[7])}</div>' + grup(H[8:])
    renk = json.loads((A / 'renkler.json').read_text('utf-8'))
    atlas = [[int(k), v, aile(v)] for k, v in renk.items()]
    p_stil, p_html, p_js, p_ad = parcalar()
    numara = lambda t: ''.join(f'<a href="#{n}" title="{p_ad[n]}">{n}</a>' for n in t.split(', '))
    s = (KOK / 'scripts' / 'dokuman_sayfa.html').read_text('utf-8')
    yer = {
        'TOKEN': ''.join(f'<button type="button" class="tkn" data-kopya="{h}" style="background:{h};color:{ustune(h)}"><b>{a}</b><span>{h}</span></button>' for a, h in (('lacivert', '#000080'), ('gece', '#000060'), ('dip', '#000050'), ('mavi', '#2f3fd6'), ('canlı', '#3b4bff'), ('lavanta', '#8792ff'), ('buz', '#c9cfff'), ('açık zemin', '#e9e9f6'), ('beyaz', '#ffffff'))),
        'CIFT': ''.join(f'<li style="background:{z};color:{y}"><b>{ad}</b><span>{y} / {z}</span><em>{kontrast(y, z):.1f}</em></li>' for y, z, ad in CIFT),
        'PALET': ''.join(kart(p) for p in PALET if p[4]), 'RENKLI': ''.join(kart(p) for p in PALET if not p[4]),
        'GECIS': ''.join(f'<button type="button" class="gec" data-kopya="background: {g};" style="background:{g}"><span>{a}</span></button>' for a, g in GECIS),
        'OLCEK': ''.join(f'<li><span class="t-label">{k}<br>{satir(k)}</span><p class="keep-case" style="font:var(--type-{k});letter-spacing:var(--track-{k})">{y}</p></li>' for k, y in yaz),
        'FONT': ''.join(f'<li><div class="orn keep-case" style="{c}" data-orn>gökyüzü ışığı</div><h4>{a}</h4><p>{n}</p><p class="t-label">en yakını <b class="keep-case">{f}</b> · kare {k}</p></li>' for a, f, c, k, n in FONT),
        'ESLES': ''.join(f'<li><div class="cift keep-case"><span style="{a}">{x}</span><span style="{b}">{y}</span></div><h4>{n}</h4><p class="t-label">kare {k}</p></li>' for a, x, b, y, n, k in ESLES),
        'TARZ': ''.join(f'<article id="tarz-{i}">{o}<h4>{i}. {a}</h4><p>{b}</p><dl><div><dt>nerede</dt><dd>{n}</dd></div><div><dt>kare</dt><dd>{k}</dd></div></dl><p class="kno">katalog {numara(t)}</p></article>' for i, (a, o, b, n, k, t) in enumerate(TARZ, 1)),
        'LOGO': re.search(r'class="elogo"><div>(<svg.*?</svg>)', p_html, re.S)[1],
        'PARCA': p_html, 'PARCASTIL': p_stil, 'PARCAJS': p_js, 'PARCASAYI': str(len(p_ad)),
        'NUMARA': ''.join(f'<a href="#{n}" title="{ad}">{n}</a>' for n, ad in p_ad.items()),
        'SEVMEDI': SEVMEDI, 'SABLON': sablon,
        'TARZSAYI': str(len(TARZ)), 'PALETSAYI': str(len(PALET)), 'KARESAYI': str(len(atlas)), 'SABLONSAYI': str(len(SABLON)),
        'ATLAS': json.dumps(atlas, ensure_ascii=False, separators=(',', ':')),
        'SPACE': ''.join(f'<li><i style="width:{v}px"></i>{v}</li>' for v in tok['space'].values()),
    }
    for _ in range(2):
        s = re.sub(r'\{\{([A-Z]+)\}\}', lambda m: yer[m[1]], s)
    return simgeler(s, True)


def rehber():
    c = ['# Renk, yazı ve tarz rehberi', '', 'Bu dosyayı `scripts/dokuman.py` üretir, elle düzenleme. Görsel hali: `assets/dokuman.html`. Kaynak: Ayşe\'nin gönderdiği numaralı kareler.', '',
         'Varsayılan her zaman ayse-design\'dır: lacivert, Poppins, küçük harf. Aşağıdakiler, kullanıcı "2. paletle yap", "göksel çizgi tarzında olsun", "3 numaralı kareye benzesin" dediğinde veya poster, kapak, marka gibi arayüz dışı işte kullanılır. Arayüzün içinde renk ve font değiştirme.', '',
         '## Paletler', '', 'Renkler koyudan açığa. "Renkli" olanları yalnız kullanıcı adıyla isterse kullan. Her karenin kendi beş rengi `assets/renkler.json` içinde (numara → hex).', '', '| # | Ad | Renkler | Ne için | Kareler | |', '|---|---|---|---|---|---|']
    c += [f'| {i} | {p[0]} | {" ".join(f"`{h}`" for h in p[1].split())} | {p[3]} | {p[2]} | {"dile uygun" if p[4] else "renkli"} |' for i, p in enumerate(PALET, 1)]
    c += ['', 'Geçişler:', ''] + [f'- **{a}**: `{g}`' for a, g in GECIS]
    c += ['', '## Yazı tipleri', '', 'Arayüzde yalnız Poppins. Diğerleri yalnız poster, kapak veya logo denemesinde ve kullanıcı isterse; hepsi Google Fonts\'ta ücretsiz ve Türkçe harfleri tam. Görseldeki fontun kendisi değil, en yakın karşılığıdır.', '', '| Görünüş | Font | Ne için | Kareler |', '|---|---|---|---|']
    c += [f'| {a} | {f} | {n} | {k} |' for a, f, _, k, n in FONT]
    c += ['', 'Eşleşmeler: ' + '; '.join(f'{n} (kare {k})' for _, _, _, _, n, k in ESLES) + '. Bir işte en çok iki font.', '',
          '## Tasarım tarzları', '', 'Tarzın çizim biçimini al, rengini lacivert tut.', '', '| # | Tarz | Nasıl anlaşılır | Nerede | Kareler | Katalog |', '|---|---|---|---|---|---|']
    c += [f'| {i} | {a} | {b} | {n} | {k} | {t} |' for i, (a, _, b, n, k, t) in enumerate(TARZ, 1)]
    c += ['', 'Sevmediği: ' + SEVMEDI, '', '## Şablonlar', '', 'Kod: `assets/sablonlar.html` (her şablon `<!-- şablon:ad -->` ile başlar), stil `assets/web/sablonlar.css`, davranış `assets/web/sablonlar.js`. Şablon kendi kutusunun genişliğine göre yerleşir. İçindeki örnek metni projenin gerçek içeriğiyle değiştir.', '', '| # | Şablon | İçinde | Kod adı |', '|---|---|---|---|']
    c += [f'| {i} | {a} | {n} | {", ".join(f"`{k}`" for k, _ in p)} |' for i, (a, n, p, _) in enumerate(SABLON, 1)]
    c += ['', 'Bildirim metni:', ''] + [f'- **{a}**: {b}' for a, b in BILDIRIM]
    return '\n'.join(c) + '\n'


def tek(s):
    s = re.sub(r'<link rel="stylesheet" href="(web/[^"]+)">', lambda x: '<style>' + (A / x[1]).read_text('utf-8') + '</style>', s)
    return re.sub(r'<script src="(web/[^"]+)"></script>', lambda x: '<script>' + (A / x[1]).read_text('utf-8') + '</script>', s)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--tek')
    o = ap.parse_args()
    p = A / 'sablonlar.html'; p.write_text(simgeler(p.read_text('utf-8')), 'utf-8')
    if o.tek:
        Path(o.tek).write_text(tek(sayfa()), 'utf-8')
    else:
        (A / 'dokuman.html').write_text(sayfa(), 'utf-8'); (KOK / 'references' / 'renk-yazi-tarz.md').write_text(rehber(), 'utf-8')
