# Ekran görüntüsü akışı

Kullanıcı görüntü attığında önce hangisi olduğunu anla. Mesajından belli değilse görüntüye bak: bizim yaptığımız ekran mı, başka bir uygulama mı?

## A. Başka bir uygulamanın görüntüsü ("bunu sevdim", "böyle bir şey olsun")

1. Görüntüde sevilen şeyi tek cümleyle adlandır: "Günlerin üstte şerit olması." Kullanıcı bir yeri işaret ettiyse yalnız onu al.
2. Katalogda karşılığı var mı bak. Varsa onu kullan.
3. Yoksa **fikri** al, görünümü Ayşe'nin diline çevir. Yerleşim, oran ve davranış gelir; renk, font, köşe ve ikon bizim token'lardan olur. Başka uygulamanın logosunu, çizimini veya metnini kopyalama.
4. Ekrana ekle, görüntüsünü al, göster. Neyi alıp neyi çevirdiğini bir cümleyle söyle.

Görüntü Ayşe'nin diline ters düşüyorsa (örneğin pastel turuncu kartlar) yine fikri uygula. Kullanıcı rengi de istediğini söylerse o projede uygula ve kalıcı olsun mu diye sor.

## B. Bizim yaptığımız ekranın görüntüsü ("şurası olmamış", "bunu değiştir")

1. Sorunu görüntüde bul ve yalnız onu düzelt. Beğendiği yerleri yeniden tasarlama.
2. Sorun bir bileşenden geliyorsa aynı bileşenin göründüğü öbür ekranları da düzelt.
3. Aynı genişlik ve modda yeni görüntü alıp karşılaştır.

## C. Birden çok görüntü

Ortak olanı ara, çünkü tekrar eden şey gerçek tercihtir. Bulduklarını kısa liste halinde söyle, sonra tek ekranda birleştir. Hepsini aynı ekrana doldurma.

## Beğeniyi kaydetmek

| Kullanıcı ne dedi | Ne yap |
|---|---|
| "Sevdim", "hep böyle olsun", "bunu da ekle, güzelmiş" | `begeniler.md` içinde Yeni öğrenilenler'e bir satır |
| "İstemiyorum", "bir daha yapma" | Sevmedikleri'ne bir satır |
| "Tamam", "olur" | Kaydetme, bu yalnız onay |
| Yalnız bu projeye özel istek | Projede bırak |

- Satır kısa ve uygulanabilir olsun: `2026-12-21 · Günler üstte yatay şerit, seçili gün dolu`.
- Özel bilgi, müşteri adı veya görüntüdeki kişisel veriyi yazma.
- Yeni satır eskisiyle çelişirse eskisini değiştir.
- Kaydettiğini yanıtta bir cümleyle söyle.
- Aynı görsel ikinci bir projede de istenirse kataloğa yeni numara olarak ekle: stil `assets/web/gorseller.css`, örnek `assets/parcalar.html` (sona, `<section class="stack" id="131">` biçiminde), ad `SKILL.md` listesi. Sonra `python scripts/dokuman.py` çalıştır; numara şeridi kendiliğinden güncellenir. Var olan numaraları değiştirme, kullanıcı onları ezberliyor.
- Renk, boşluk veya köşe tercihi genelse `tokens.json` dosyasını değiştir ve `build_tokens.py` çalıştır.
