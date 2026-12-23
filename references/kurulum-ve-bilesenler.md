# Kurulum ve bileşenler

İçindekiler: Web · Tailwind · Flutter · React Native · Bileşenler · Ekran kalıpları

## Web

```html
<html lang="tr">
<head>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700&display=swap">
  <link rel="stylesheet" href="tokens.css">
  <link rel="stylesheet" href="components.css">
  <link rel="stylesheet" href="gorseller.css">
  <!-- yalnız 117, 118, 119 veya 122 kullanılıyorsa: <link rel="stylesheet" href="baskilar.css"> -->
</head>
<body>
  <div class="ambient" aria-hidden="true"><i></i></div>
  <main class="screen stack">…</main>
</body>
```

Varsayılan lacivert mod. Açık mod için `<html data-theme="light">`. Sağ üste geçiş düğmesi koy ve seçimi `localStorage` içinde sakla.

Harfler CSS ile küçülür. `lang="tr"` sayfada "AI" gibi İngilizce kısaltmalar "aı" olur; metni doğrudan küçük harfle yaz veya o parçaya `lang="en"` ver. Kod, e-posta ve kullanıcının yazdığı metin olduğu gibi kalır (`keep-case`).

Next.js'te fontları `next/font/google` ile yükleyebilirsin. O zaman `--font-sans` değişkenini `tokens.css`'ten sonra, üretilen font değişkenine eşitle.

## Tailwind v4

```css
@import "tailwindcss";
@import "./tokens.css";
@import "./tailwind-theme.css";
@import "./components.css" layer(components);
@import "./gorseller.css" layer(components);
```

Sınıflar: `bg-glass`, `text-text-2`, `text-action-text`, `border-edge`, `rounded-card`, `text-title`, `font-sans`. Boşlukta Tailwind'in kendi ölçeği yeter: `p-4` = 16, `gap-3` = 12. Tailwind v3 projesinde `tokens.css` değişkenlerini `tailwind.config` içindeki `theme.extend` altına bağla.

## Flutter

İki dosyayı `lib/theme/` altına koy. Poppins (500, 600, 700) dosyalarını `pubspec.yaml` içinde `Poppins` aile adıyla tanımla; tanımlanmazsa Flutter sessizce varsayılan fonta düşer.

```dart
MaterialApp(
  theme: ayseTheme(Brightness.light),
  darkTheme: ayseTheme(Brightness.dark),
  themeMode: ThemeMode.dark, // varsayılan lacivert
  home: Scaffold(body: AyseBackground(child: SafeArea(child: ...))),
);
```

Renk: `context.ayse.actionText`. Kart: `Glass(child: ...)`. Etiket: `AyseLabel('bugün')`. Ana düğme `FilledButton`, ikincil `OutlinedButton`.

## React Native / Expo

`expo-blur` ve `@expo-google-fonts/poppins` kur; fontları `useFonts` ile yükle. Adlar `tokens.type` içinde hazır (`Poppins_700Bold` gibi). `AyseBackground`, `Glass`, `T` ve `Button` bileşenleri `ayse.tsx` içinde.

Android'de küreler gerçek bulanıklık almaz, saydamlıkla yumuşatılır. Kumlu doku yalnız web ve Flutter'da hazır gelir; React Native'de küçük bir doku görselini `AyseBackground` içine `ImageBackground` ile döşe.

## Bileşenler (web sınıfları)

| İhtiyaç | Kullan |
|---|---|
| Ekranın üst kısmı | `<header class="head">` içinde `row` (etiketler), `t-title`, `t-body` |
| Kart | `glass card` |
| Tıklanan kart veya satır | `<a class="glass card row">`, sağda `action-text` renkli ok |
| Ana / ikincil / hafif / silme düğmesi | `btn btn-primary`, `btn btn-secondary`, `btn btn-ghost`, `btn btn-danger` |
| Kısa seçenekler | `picks` içinde `pick`, seçiliye `aria-pressed="true"` |
| Form alanı | `<label class="field">Ad <input></label>` |
| Durum | `badge`, `badge-ok`, `badge-warn`, `badge-danger`, `dot` |
| Bilgi veya hata kutusu | `notice`, `notice-danger` |
| Kart içi liste | `rows` |
| Boş hal | `empty`: ne olmadığı, tek cümle, tek eylem |
| Yükleniyor | `skeleton`, gerçek içeriğin ölçüsünde |
| Pencere | `<dialog class="sheet">` |
| Gezinme | `glass nav`, en çok 5 öğe, seçiliye `aria-current="page"` |

## Şablonlar

`assets/sablonlar.html` içindeki 10 şablon `web/sablonlar.css` ister; takvim ve bildirim `web/sablonlar.js` ile çalışır. Şablon pencereye değil kendi kutusuna göre yerleşir, bu yüzden kök `.sb` sınıfını koru. `.sb-tel` yalnız telefonu göstermek içindir; gerçek uygulamada `<main class="sb">` yaz.

- `ayseTakvim(kök, olaylar, bugün)`: olay `{tarih: '2026-12-23', saat: '10.30', ad, yer}`
- `ayseTost({yazi, tur: 'tamam|hata|bekle', eylem: {ad, yap}, kutu})`: kısa bildirim. Hata kendiliğinden kapanmaz; `bekle` kapatma işlevi döndürür
- `ayseBildirim(kök, değişince)`: süzgeç, okundu ve boş hali

Şablonu değiştirince `python scripts/dokuman.py` çalıştır; doküman ve gömülü simgeler yenilenir.

## Ekran kalıpları

**Üst kısım.** Küçük etiket satırı (solda tarih veya bağlam, sağda durum), kısa başlık, tek cümle açıklama.

**Günlük ekran.** Üst kısım, tek seçimlik kart, bölüm etiketi, iş kartları, en sonda ana eylem.

**Panel (geniş ekran).** Solda cam gezinme. Önce karar verdiren bilgi geniş kartta, yanında dar yardımcı sütun. Sayıları dört eşit kutuya dizmek yerine en önemlisini büyüt, kalanları `rows` ile listele.

**Detay.** Üst kısım, sonuç kartı, sonra kanıt veya ayrıntı. Uzun metin ve tablo `solid` yüzeyde.
