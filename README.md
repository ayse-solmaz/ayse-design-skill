# ayse-design

Ayşe'nin tasarım dili, Claude Code skill'i olarak: lacivert `#000080`, kalın Poppins, tamamı küçük harf, flu ışıklı zemin ve buzlu cam. Web, Tailwind, Flutter ve React Native için hazır tema dosyaları içerir.

## Kurulum

```
git clone https://github.com/ayse-solmaz/ayse-design.git ~/.claude/skills/ayse-design
```

Sonra bir projede "haydi tasarla" demek yeterli. Elle açmak için `/ayse-design`.

## İçindekiler

- `SKILL.md`: kurallar ve çalışma biçimi
- `tokens.json`: bütün renk, yazı, boşluk ve köşe değerleri
- `scripts/build_tokens.py`: `tokens.json`'dan tema dosyalarını üretir ve kontrastı denetler
- `scripts/cizim.py`, `scripts/sahne.py`: çizim setini ve büyük sahneleri üretir, kataloğa gömer
- `assets/`: web, Flutter ve React Native tema dosyaları, `katalog.html` görsel kataloğu
- `references/`: kurulum, katalog seçimi, çizim kuralları, ekran görüntüsü akışı ve beğeniler
