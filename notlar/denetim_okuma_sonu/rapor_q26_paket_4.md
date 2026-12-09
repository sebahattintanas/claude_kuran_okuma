# Denetim 4 — Q-26 kör ajan paketi, üçüncü düzeltme (2026-12-09)

Önceki: `rapor_q26_paket.md` (Z-1, Z-2), `_2` (Z-3, Z-4), `_3` (Z-5). Denetlenen SHA'lar: paket.json `961f1e45…43b7` (değişmedi), talimat `f8c477a3…e43e`,
manifest `db2e7f6b…b74c`, `q26_paket.py` `f3450ce4…e7d5`, taslak `2b6ad333…e380`; `q26_diff.py` `3c8b022e…`, `q26_diff_sinama.py` `b8a66269…` değişmedi. Ağ / API yok.

## Hüküm: **GEÇER**

Engelleyici bulgu yok. Aşağıdaki öneriler commit'i engellemez.

## Doğrulananlar

1. **Z-5 kapandı.** `lemmalar` = yalnız kozmoloğun 26 lemması → yakalandı ("eksik 3133"); 26 + 4 → yakalandı ("eksik 3129"); yeni: tek lemma çıkarılmış (3158) →
   yakalandı ("eksik 1"); aynı küme ters sırada → yakalandı (alfabetik değil).
2. **Ö-12 kapandı.** Sıfır genişlik boşluk (`Saf​fat`, `Mer​cek`), Kiril `Ѕaffat` / `mеrcek` → izinli küme dışı karakter; harf aralıklı `S a f f a t` →
   bitişik tarama. Önceki türler de yakalanıyor: yinelenen anahtar (iki biçim), `sûresi`, `sûrenin`, `Ṣāffāt`. Yeni: `S4ffat` (rakam), "Lens project / cosmic trigger
   list" (Ö-10 deseni) yakalandı.
3. **Talimat gözle okundu (Ö-13 sonrası).** "Kurallar"ın ilk maddesi artık tek cümle: "Yalnız bu ölçüte ve bu listeye dayan." Çıkarılan "Yalnız `sinif_olcutu`
   metnine dayan" anlamı yeni cümlede korunuyor; referans liste ima eden cümle kalktı. Anlam kaybı yok. Talimatın geri kalanı (görev, kurallar, JSON biçimi,
   `baglam_beyani`) önceki sürümle aynı; sûre, adres, sayı, proje / rol adı, sıklık, kök, örnek lemma yok. Ölçüt değişmedi (KZ2 A satır 7 + md. 98b ile uyumlu).
4. **Yeniden üretim.** `PYTHONHASHSEED=0`, scratchpad'e iki kez: paket.json, talimat.md, manifest.json depodakilerle ve birbiriyle bayt eşit; paket dizininde yalnız `paket.json`.
5. **Gövde SHA'sı (ağsız, sahte urlopen).** `e70518d9ec1b9d2d11eb286ffdfa7a9c89d3bdf71a2d565fe334feaa66fce4f1` = manifest = taslak; `talimat_sha256` `f8c477a3…`,
   `paket` `961f1e45…`. Taslakta eski talimat / gövde SHA'sı (b40de589, 34f6a97f) kalmamış.
6. **anahtar_denetim.** BOZUK 258 = taban; diff yalnız "taranan anahtar/sabit" satırı (83708 / 83696).
7. **Betik sınamaları.** `--denetim` TEMİZ; `--denetim-sinama` 49/49; `q26_diff_sinama.py` 16/16.
8. **Değişmeyenler.** `kor_api.py`, `veri/` diff'i boş; yalnız izlenmeyen yeni yollar.

## Öneriler (engelleyici değil)

- **Ö-14 — Desenle kapanmayan atlatmalar (bilinen sınır).** `Saff@t` (simge araya girmiş), dış bağlantı (`https://gist.github.com/…`), sûre adının Türkçe anlamı
  ("saf saf dizilenler"), ölçütte Latin çevriyazılı lemmalar (`samaa, jabal, shams…`) → TEMİZ. Hepsi kasıtlı müdahale gerektirir; paket betikle üretilip SHA ile
  kilitli ve taslak §… "ölçüt ya da talimat her değiştiğinde denetçi gözle okur" şartını koşu onayının ön şartı yapıyor (satır 126). İsteğe bağlı ucuz ek: talimat ve
  ölçütte `http|www\.|://` → ihlal. Kalanlar desenle değil gözle okumayla kapanır; bu sınır taslakta zaten yazılı.
