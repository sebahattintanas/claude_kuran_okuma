# Dilbilimci kart K7-2 — K7 listesi dondurmaya hazır (denetim bekliyor)

**Tarih:** 2026-12-08 · **Dayanak:** KARARLAR md. 111, md. 116 ("(b) Orta — 67 ayet"), md. 117 ("(b) Geniş okuma — 68 ayet"); denetim `rapor_aile3_k7_1.md` Z-1…Z-3, Ö-1, Ö-3, Ö-4
**Durum:** dondurmaya hazır — denetim bekliyor (DONDURULMADI). Z-4 (ön-kayıtta dosya / alan / SHA) kriptoloğun işi; bu kartta yapılmadı.
**Körlük:** yalnız morfoloji / i'râb. Harf istatistiği yok; `aile3_t3.py` çalıştırılmadı, `ciktilar/aile3/` okunmadı.

## Ne değişti (K7-1'e göre)
- **Z-1:** Arapça lemma sabitleri artık morph token'larından NFC kopya (و 1:5:3:1, ف 2:18:4:1, أَو 2:19:1:1, ثُمّ 2:28:7:1, أَم 2:6:7:1, kasem و 4:65:2:1).
  Hepsi morph lemma kümesinde tam eşleşir ve beklenen etiketle geçer (assert). ثُمّ artık bağlaç sayılıyor; listeye etkisi yok.
- **md. 117:** zamir ekli harf-i cer (bir P segmenti + yalnız PRON|SUFF ekleri: عَلَيْهَا، لَهُمْ، بِهِ) bağımlı kelime sayılır.
  Betik içi assert: dar okuma 67 ayet, geniş okuma 68, fark yalnız 9:60. Dış denetim: dar okuma taslak-1 `liste`siyle (fc097bb3…) aynı 67 kimlik.
  Ortak 67 kaydın bütün alanları taslakla bayt bayt aynı.
- **Z-2:** `_meta.olcut` yalnız (b) + md. 117 metni. Metin öğe tanımını, bağlaç (yalnız CONJ; REM / CIRC / SUP / RSLT / CAUS / COM önekli و / ف atlanır), bağımlı kelime (her GEN isim; eksiz ya da zamir ekli harf-i cer), öncelik, bağlaçsız sıfat dizisi, kesme ve karar (en uzun dizi ≥ 4 → ayetin tamamı) kurallarını tek tek yazar.
- **Z-3:** çıktı `tablolar/aile3_k7_liste.json`, sürüm `k7-1.0`, `secim: b + md. 117 geniş okuma (kullanıcı)`, kullanıcının sözü, dayanak, betik ve dört girdi SHA'sı,
  `liste_kimlik_ozeti` (sıralı kimliklerin `'\n'` ile birleşiminin SHA256'sı), `tur_notu` ("bilgi, ölçüt değil"), 15 bilinen sınır vakası.
  (a) / (c) dosyada yok: `secilmeyen_secenekler` "seçilmedi, md. 116 — kol okumaz" diyor. Kolun okuyacağı alan: `liste[*].ayet`.
- **Ö-3:** KOK `__file__`'dan türetiliyor (argüman verilirse argüman). **Ö-4:** her üst katman düzeltmesi için token var, `etiket` / `bicim` morph ile eşit ve `cikar` bulundu assert'i (281/281).
- Bilgi: eşik duyarlılığı (b) N ≥ 3: 179 → 182 (geniş okumanın etkisi); N ≥ 4: 68, N ≥ 5: 31, N ≥ 6: 16, N ≥ 8: 9.

## Eklenen ayet — 9:60
إِنَّمَا ٱلصَّدَقَٰتُ لِلْفُقَرَآءِ وَٱلْمَسَٰكِينِ وَٱلْعَٰمِلِينَ عَلَيْهَا وَٱلْمُؤَلَّفَةِ قُلُوبُهُمْ وَفِى ٱلرِّقَابِ وَٱلْغَٰرِمِينَ وَفِى سَبِيلِ ٱللَّهِ وَٱبْنِ ٱلسَّبِيلِ …
— "Sadakalar ancak fakirlere, yoksullara, onu toplayan görevlilere, kalpleri ısındırılacaklara, … içindir." (çalışma meali, `notlar/okuma_metni.json`; Diyanet değil)
Dizi: ٱلْفُقَرَآءِ, ٱلْمَسَٰكِينِ, ٱلْعَٰمِلِينَ, [عَلَيْهَا bağımlı], ٱلْمُؤَلَّفَةِ = 4 öğe GEN; قُلُوبُهُمْ (NOM) keser. Gerçek sayım 8 sınıf, yani öğe sayısı alt sınır.
`tur` etiketi "nitelik dizisi" (bilgi alanı; zekât sınıfları).

## SHA256
- `betikler/aile3_k7_liste.py`: ad6296dd3742b2dbceb43850d8227742d0c07286a4e006844a5daea746318f16
- `tablolar/aile3_k7_liste.json`: cbb0623070159dd688bc9ef3787fabb3c69f4b89cefe7e65b4b77aa4a8551143. Üç koşu bayt eşit: depo kökü, cwd `/tmp`, `PYTHONHASHSEED=7`.
- `liste_kimlik_ozeti`: 52b0cfbc543a6b7a5fad4b7b62fc75092a62248c07ac290260227ac084a3a976
- Taslak `tablolar/aile3_k7_liste_TASLAK.json` (fc097bb3…) yerinde bırakıldı. Silinip silinmeyeceğine yönetici karar verir.

## Yöneticiye
- Ön-kayıt §9.2 K7 ve parmak izi tablosu hâlâ eski betik / taslak SHA'larını gösteriyor. Z-4 ile birlikte kriptolog günceller.
- Denetçinin yeniden sınaması: yalnız Z-1…Z-3, md. 117 farkı ve yeni SHA'lar.
