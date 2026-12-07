# Aile 3 — Aşama 0 raporu: taban dönüşüm tablosu (taslak) + T14 güç analizi (yalnız sentetik)

Kriptolog, 2026-12-07. Dayanak: md. 71c (Aşama 0 şimdi), md. 71d (rasm-2 ana + iskelet duyarlılık), md. 53d, md. 58b, md. 58c.
**Bu belge bulgu değildir.** Hiçbir gerçek korpus testi koşulmadı; dönüşüm tablosu DONDURULMADI (Seviye 3, kullanıcı).

## §0 Özet

1. **Dönüşüm tablosu yazıldı** (`tablolar/aile3_donusum_taslak.json`, modül `betikler/aile3_taban.py`). `ar_saf`'taki 70 karakter tipinin
   70'i tabloda; **tablo dışı tip = 0**. Rasm-2 çıktısı 28 tip (md. 71d). Unicode NFC önce uygulansa da rasm-2 çıktısı 6236 ayetin hiçbirinde
   değişmiyor (karakter karakter eşleme normalleştirmeden bağımsız). Rasm-2'de boşalan ama harf içeren token yok.
2. **77.430 / 77.429 farkının yeri bulundu:** 37:130 إِلْ يَاسِينَ — `ar_saf`'ta iki token (إِلْ · يَاسِينَ), `morph.txt`'te tek kelime
   (37:130:3, LEM إِلْياس, içinde boşluk var). Başka fark yok. Harf akışı etkilenmez; yalnız sözcük birimi.
3. **T14 güç analizi** iki yapay dil (D1 sözcük düzeyi Zipf + Markov + konu; D2 harf düzeyi 2. derece Markov) × 4 gizleme şeması × 6 oran ×
   5 istatistik, gerçek boyda (322.581 harf, 77.430 sözcük). İki null: **kâhin** (temiz yapay metinler; eşleşik kontrol korpusunun ideal hâli → güç üst sınırı)
   ve **öz-vekil** (gözlenen metnin kendi Markov-2 vekilleri; Aşama 1'de gerçekten kurulabilecek null).
4. **Ana sonuçlar (sentetik):**
   - **%0,1 oranında hiçbir test dağınık gömmeyi yakalamıyor**; yalnız T15 yerel blokları (S1, S3) yakalıyor.
   - **T4h (harf koşullu entropi) öz-vekil null ile GEÇERSİZ:** gömme yokken yanlış alarm 0,72 (D1) / 1,00 (D2). Eklenti tahmincisinin vekil
     yeniden-kestirim yanlılığı. Kâhin null'da güçlü (%1'den itibaren), ama kâhin null gerçekte yalnız kontrol korpusuyla (md. 53d) kurulabilir.
   - **T3 (Kasiski / periyot)** öz-vekil null'da kalibre (yanlış alarm 0,05 / 0,07). Periyodik blok şifreyi (S1) %5'te kısmen (0,53 / 1,00), %10'da tam;
     eşit aralıklı gömmeyi (S2) yalnız atlama ≤ 25 iken (%5: 0,25 / 0,68; %10: 1,00) yakalıyor. **Atlama > 25 (oran < %4) yapı gereği kör.**
   - **T15 (kayan pencere)** öz-vekil null'da D1'de kalibre (0,03), D2'de hafif liberal (0,12 ± 0,05). Yerel blokları %0,1–%10'da yakalıyor;
     dağınık gömmeye (S2) ve sözcük ikamesine (S4) kör; blok metnin yarısını kaplayınca (S3 %25) gücü 0'a düşüyor.
   - **Sözcük ikamesi (S4; sıklık koruyan, en "steganografik" şema)** yalnız kâhin null'lı T4s'de (%1–%5'ten itibaren), T4h'de yalnız D2'de (%5'ten itibaren 1,00; D1'de %25'te 0,54) ve T7'de (D1'de %10–25) görünüyor;
     Aşama 1'de kurulabilecek hiçbir null ile sınanamaz → kontrol korpusuna (Aşama 3) bağlı.
5. **Kullanıcıya iki karar kartı (§4):** tablo dondurma + iskelet konum kuralı alt sorusu (Seviye 3), Aşama 1 test seçimi (Seviye 3).

## §1 Dönüşüm tablosu (taslak) ve açık seçimler

**Kaynak ve birim.** `veri/kuran_veri.json` → `ar_saf` (besmele yok; 1:1 Fâtiha besmelesi ayettir, kalır; 27:30 ayet içi besmele kalır).
Normalleştirme yok, karakter karakter eşleme. Token = U+0020 ile bölünmüş dizgi; rasm-2 dönüşümünden sonra boş kalan token atılır
(harfsiz token kuralı: vakıf işaretleri, ۞, ۩, BOM). Ana harf akışı = kalan tokenların rasm-2 harflerinin boşluksuz birleşimi (28 sembol);
sözcük / ayet / sûre sınırları ayrı dizinde tutulur, testler sûre sınırında keser. Toplam: 77.430 rasm token, 322.581 rasm-2 harf (iki boy sabiti; sıklık değil).

**Eşlemeler (70 tipin hepsi; ayrıntı ve tip başına gerekçe JSON'da):**

| Grup | Tipler | Rasm-2 | Gerekçe |
|---|---|---|---|
| 28 temel harf | ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن ه و ي | kendine | — |
| Hemze / elif birleştirme | أ إ ٱ (آ ar_saf'ta yok, sağlamlık için tabloda) | ا | hemze ve vasl imla katmanı; iskelet elif |
| | ؤ → و · ئ → ي · ى → ي · ة → ه | | kürsü harfi / erken rasmda aynı biçim |
| Hemze | ء (U+0621) | at | erken rasmda yazılmaz |
| Harf kategorisinde rasm dışı | ـ tatvil · ۥ küçük vav · ۦ küçük ye | at | yer tutucu; sıla / okunuş işareti, rasmda yazılmaz |
| Harekeler | ً ٌ ٍ َ ُ ِ ّ ْ | at | imla katmanı |
| Okunuş işaretleri | ٓ medde · ٔ üst hemze (yalnız ـ ve ٰ ardında) · ٰ hançerî elif · ۟ ۠ sıfırlar · ۢ ۭ iklâb mimleri · ۨ küçük nun · ۣ alt sin · ۪ ۫ ۬ imâle / işmâm / teshîl | at | rasm dışı; ۟ ۠'de harf yazılıdır ve KALIR, yalnız işaret atılır |
| Vakıf işaretleri | ۖ ۗ ۘ ۙ ۚ ۛ ۜ | at | durak talimatı (ۜ ayrıca ص üstü sin okunuşu) |
| Bölüm / secde | ۞ ۩ | at | harfsiz token |
| Kodlama | U+FEFF BOM (1:1) | at | md. 71d |
| Boşluk | U+0020 | sınır | sözcük birimini böler, harf akışına girmez |

**§3.1 önerisiyle fark:** birleştirme kuralı **aynı** (أ إ آ ٱ → ا, ؤ → و, ئ ى → ي, ة → ه, ء düşer). Eklenenler yalnız açıklık: (i) birleşen üst hemze U+0654
(envanterde Mn'ler arasında sayılmıştı) atılır, ء düşer kuralıyla tutarlı; (ii) آ `ar_saf`'ta hazır karakter olarak yok (ا + U+0653), tablo yine de kapsar;
(iii) ۟ ۠ işaretli harflerin harfi kalır.

**İskelet (noktasız rasm) — duyarlılık kolu (md. 71d).** Rasm-2 harfinden sınıfa: A (ا) · B (ب ت ث) · G (ج ح خ) · D (د ذ) · R (ر ز) · S (س ش) ·
C (ص ض) · T (ط ظ) · E (ع غ) · F (ف) · K (ك) · L (ل) · M (م) · H (ه) · W (و). Konuma bağlı üç harf:

- **Seçenek 1, konumlu (18 sınıf):** ن ve ي sözcük sonunda N / Y, değilse B (diş); ق sözcük sonunda Q, değilse F. "Sözcük sonu" = rasm-2 tokenının son harfi
  (ب ailesi çift bağlanır; sonraki harf varsa daima bağlanır, son biçimi yalnız sözcük sonunda alır). Paleografide yerleşik "arkigrafem" yaklaşımı; erken
  yazmalarda son ن / ي / ق biçimleri ayırt edilir.
- **Seçenek 2, tek sınıf (15 sınıf):** konum gözetilmez; ن ي → B, ق → F. Daha kaba, daha az bilgi; konum kuralına bağımlılık yok.
- Kriptolog eğilimi: **konumlu tek kol** (iki iskelet alt kolu çatal sayısını artırır, kazancı belirsiz). Karar kartı K-A3-2.

**metin_tarihci'ye gidecek açık noktalar (dondurmadan önce önerilir):** (a) ـٔ (tatvil + üst hemze; ör. يَسْـَٔلُونَ) kuralı "at" — rasmda kürsü dişi yazılı
kabul edilirse ي (iskelette B) olmalı; Hafs Medine mushafı ile erken yazmalar farklı olabilir. (b) ortada ى (ör. ٱلتَّوْرَىٰةَ) → ي; iskelette konumlu
kuralla B. (c) 37:130 sözcük birimi (aşağıda). (d) ۦ'nin rasmda yazılmadığı varsayımı (ör. إِبْرَٰهِۦمَ, 2. sûredeki yazım).

**Sözcük birimi (37:130).** Rasm akışında mushaf yazımı (iki token, 77.430) ana; lemma / morph tabanlı ölçülerde (T7) morph kelimesi (77.429). Fark tek
konum; ön-kayıtta yazılır.

**Eksiksizlik denetimi** (`--envanter`, çıktı `ciktilar/aile3/taban_envanter.json`): ar_saf tip 70 · tablo dışı **0** (kod noktası listesi boş) ·
tabloda olup ar_saf'ta olmayan 1 (U+0622) · rasm-2 çıktı tipi 28 · NFC ile farklı ayet 0 · harf içerip rasm-2'de boşalan token yok ·
morph farkı tek yer 37:130 (4 token / 3 kelime). SHA256: `veri/kuran_veri.json` ve `veri/morph.txt` JSON'da kayıtlı.

## §2 T14 tasarımı ve sonuç tablosu

**Sentetik dil kaynağı (körlük):** iki üreteç, parametreleri elle sabit, **Kur'an'dan eğitilmedi** (Kur'an üzerinde Markov modeli kurulmadı).
28 harfli yapay alfabe (0..27) + boşluk. Kur'an'dan alınan yalnız iki boy sabiti: 322.581 harf, 77.430 sözcük. Üreteçlerin tek bir parametresi
bu iki sabitin oranına ayarlıdır: ortalama sözcük boyu ≈ 4,17 harf (= 322.581 / 77.430; aşağıdaki "4,17" bu Kur'an kaynaklı orandır).
- **D1** — 20.000 tiplik Zipf–Mandelbrot sözlük (s 1,05, q 2,7); tip uzunluğu 1 + Poisson(λ), sık tipler kısa, λ token başına ortalama 4,17 harfe ayarlı;
  tip harfleri 1. derece harf Markov'undan; sözcük dizisi β = 0,30 olasılıkla önceki sözcüğün 8 ardılından, yoksa konuya göre ağırlıklı Zipf;
  20 konu × 300 tip × 20 ağırlık, konu değişimi 1/400 (anahtar sözcük kümelenmesi var).
- **D2** — 29 sembollü 2. derece harf Markov'u (satırlar 0,5·Dirichlet(0,25) + 0,5·harf tabanı); boşluk olasılığı sözcük boyu ≈ 4,17'ye ayarlı;
  sözdizimi ve konu yapısı yok.

**Gizleme şemaları** (ρ = gizli kanalın denetlediği harf / sözcük oranı; ızgara 0 · 0,1 % · 1 % · 5 % · 10 % · 25 %):
S1 periyot-7 Vigenère bitişik blok (ρN harf) · S2 eşit aralıklı harf gömme, atlama d = 1/ρ (ELS tipi; 1000, 100, 20, 10, 4) · S3 yerel yoğun
(2ρN harflik blokta harflerin yarısı) · S4 sözcük ikamesi (sözcüklerin ρ oranı metnin rastgele başka tokenıyla; tekil sıklıklar korunur).
Yük düzgün rastgele (şifrelenmiş mesaj). **Dil-eşli yük denenmedi → tablodaki güçler üst sınırdır.**

**İstatistikler:** T4h harf h3 = H(X_t | X_{t-1}, X_{t-2}) · T4s sözcük sırası bilgisi D = I(W_{t-1}; W_t) − karıştırılmış ortalaması (D_s'nin eklenti
karşılığı) · T3 c_d (d = 1..100), P = 2..25 için kat gecikmelerin yerel tabana (±3) fazlası, S = max_P |z_P| · T15 2000 harflik pencere (adım 1000),
metnin kendi bigram modeline göre çapraz entropi, dayanıklı z, S = max |z| (look-elsewhere null'un kendi maksimumuyla) · T7 64 eşit parça, n ≥ 20,
Î = Σ (n_w/N)(E[H|n_w] − H_w).

**Null'lar ve tekrar:** kâhin — dil başına 1000 temiz metin (eşik), 200 bağımsız temiz metin üstüne gömme (güç; ρ = 0 hücresi yanlış alarm);
eşik α = 0,05 ve Bonferroni α_B = 0,01 (beş istatistik tek aile; tutucu). MC hatası en çok √(0,25/200) = 0,035 (JSON'da hücre başına).
Öz-vekil — 40 gözlenen metin × B = 19 Markov-2 vekil (gözlenen metnin 29 sembollü akışından kestirilir), simetrik standardizasyonla sıra testi,
p = 1/20 = α; Bonferroni bu B ile ulaşılamaz. MC hatası en çok 0,08. Tohum kökü 20261207, `default_rng([20261207, rol, dil, şema, oran])`, PYTHONHASHSEED=0.

**Çatal kaydı (dürüst):** kâhin bloğu önce 300 / 100 tekrarla koşuldu; eşiğin MC hatasını düşürmek için 1000 / 200'e çıkarıldı (aynı tohum kökü;
istatistik tanımları değişmedi). İlk koşu `t14_guc.json` içinde `ilk_kosu_R300_R100` anahtarında; sonuçlar nitelik olarak aynı. Betikte tek hata
düzeltmesi (sözcük özeti dizisi taşması, D2'nin uzun sözcüklerinde) ilk tam koşudan önce yapıldı.

### §2.1 Kâhin null — güç tablosu (yalnız sentetik)

Hücre biçimi: `D1 α 0,05 (D1 α_B 0,01) · D2 α 0,05 (D2 α_B 0,01)`. ρ = 0 sütunu yanlış alarm oranıdır (beklenen ≈ 0,05 / 0,01; 200 tekrarda MC hatası ≈ 0,015).
Kaynak: `ciktilar/aile3/t14_guc.json` → `diller.<D>.kahin.hucreler`.

**T4h** — güç α = 0,05 (Bonferroni α = 0,01), hücre: D1 · D2

| şema | ρ = 0 (yanlış alarm) | 0,1 % | 1 % | 5 % | 10 % | 25 % |
|---|---|---|---|---|---|---|
| S1_VIG_blok | 0,06 (0,01) · 0,08 (0,01) | 0,05 (0,00) · 0,12 (0,06) | 0,95 (0,89) · 1,00 (0,99) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) |
| S2_ELS_aralik | 0,06 (0,01) · 0,08 (0,01) | 0,12 (0,03) · 0,23 (0,07) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) |
| S3_yerel_yogun | 0,06 (0,01) · 0,08 (0,01) | 0,07 (0,01) · 0,17 (0,06) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) |
| S4_sozcuk_ikame | 0,06 (0,01) · 0,08 (0,01) | 0,06 (0,01) · 0,08 (0,01) | 0,05 (0,01) · 0,24 (0,08) | 0,07 (0,01) · 1,00 (1,00) | 0,17 (0,05) · 1,00 (1,00) | 0,54 (0,30) · 1,00 (1,00) |

**T4s** — güç α = 0,05 (Bonferroni α = 0,01), hücre: D1 · D2

| şema | ρ = 0 (yanlış alarm) | 0,1 % | 1 % | 5 % | 10 % | 25 % |
|---|---|---|---|---|---|---|
| S1_VIG_blok | 0,08 (0,02) · 0,07 (0,03) | 0,06 (0,03) · 0,10 (0,03) | 0,06 (0,02) · 0,06 (0,02) | 0,15 (0,05) · 0,05 (0,01) | 0,23 (0,06) · 0,09 (0,01) | 0,24 (0,04) · 0,41 (0,16) |
| S2_ELS_aralik | 0,08 (0,02) · 0,07 (0,03) | 0,14 (0,05) · 0,08 (0,02) | 1,00 (1,00) · 0,14 (0,05) | 1,00 (1,00) · 0,74 (0,51) | 1,00 (1,00) · 1,00 (0,99) | 1,00 (1,00) · 1,00 (1,00) |
| S3_yerel_yogun | 0,08 (0,02) · 0,07 (0,03) | 0,06 (0,02) · 0,07 (0,01) | 0,08 (0,01) · 0,09 (0,03) | 0,30 (0,10) · 0,20 (0,03) | 1,00 (1,00) · 0,54 (0,24) | 1,00 (1,00) · 1,00 (1,00) |
| S4_sozcuk_ikame | 0,08 (0,02) · 0,07 (0,03) | 0,06 (0,03) · 0,06 (0,03) | 0,60 (0,31) · 0,10 (0,03) | 1,00 (1,00) · 0,42 (0,16) | 1,00 (1,00) · 0,91 (0,74) | 1,00 (1,00) · 1,00 (1,00) |

**T3** — güç α = 0,05 (Bonferroni α = 0,01), hücre: D1 · D2

| şema | ρ = 0 (yanlış alarm) | 0,1 % | 1 % | 5 % | 10 % | 25 % |
|---|---|---|---|---|---|---|
| S1_VIG_blok | 0,07 (0,02) · 0,07 (0,01) | 0,08 (0,02) · 0,07 (0,01) | 0,07 (0,03) · 0,10 (0,03) | 0,86 (0,75) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) |
| S2_ELS_aralik | 0,07 (0,02) · 0,07 (0,01) | 0,07 (0,02) · 0,07 (0,01) | 0,06 (0,03) · 0,06 (0,02) | 0,34 (0,18) · 0,85 (0,68) | 1,00 (0,99) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) |
| S3_yerel_yogun | 0,07 (0,02) · 0,07 (0,01) | 0,08 (0,02) · 0,07 (0,01) | 0,07 (0,01) · 0,07 (0,01) | 0,04 (0,01) · 0,04 (0,01) | 0,05 (0,02) · 0,04 (0,01) | 0,17 (0,07) · 0,04 (0,00) |
| S4_sozcuk_ikame | 0,07 (0,02) · 0,07 (0,01) | 0,07 (0,01) · 0,07 (0,01) | 0,04 (0,01) · 0,04 (0,01) | 0,05 (0,02) · 0,04 (0,00) | 0,06 (0,01) · 0,06 (0,02) | 0,06 (0,02) · 0,03 (0,01) |

**T15** — güç α = 0,05 (Bonferroni α = 0,01), hücre: D1 · D2

| şema | ρ = 0 (yanlış alarm) | 0,1 % | 1 % | 5 % | 10 % | 25 % |
|---|---|---|---|---|---|---|
| S1_VIG_blok | 0,07 (0,02) · 0,03 (0,00) | 0,99 (0,98) · 0,87 (0,77) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) |
| S2_ELS_aralik | 0,07 (0,02) · 0,03 (0,00) | 0,06 (0,03) · 0,03 (0,00) | 0,07 (0,03) · 0,01 (0,01) | 0,06 (0,01) · 0,03 (0,01) | 0,06 (0,01) · 0,04 (0,01) | 0,05 (0,01) · 0,07 (0,01) |
| S3_yerel_yogun | 0,07 (0,02) · 0,03 (0,00) | 1,00 (1,00) · 0,95 (0,91) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) | 0,00 (0,00) · 0,00 (0,00) |
| S4_sozcuk_ikame | 0,07 (0,02) · 0,03 (0,00) | 0,06 (0,01) · 0,03 (0,00) | 0,07 (0,03) · 0,01 (0,01) | 0,04 (0,01) · 0,01 (0,01) | 0,06 (0,01) · 0,05 (0,01) | 0,03 (0,01) · 0,04 (0,03) |

**T7** — güç α = 0,05 (Bonferroni α = 0,01), hücre: D1 · D2

| şema | ρ = 0 (yanlış alarm) | 0,1 % | 1 % | 5 % | 10 % | 25 % |
|---|---|---|---|---|---|---|
| S1_VIG_blok | 0,04 (0,01) · 0,06 (0,00) | 0,04 (0,01) · 0,05 (0,00) | 0,05 (0,03) · 0,10 (0,01) | 1,00 (1,00) · 0,99 (0,94) | 1,00 (1,00) · 1,00 (1,00) | 1,00 (1,00) · 1,00 (1,00) |
| S2_ELS_aralik | 0,04 (0,01) · 0,06 (0,00) | 0,04 (0,01) · 0,05 (0,00) | 0,08 (0,02) · 0,05 (0,00) | 0,87 (0,65) · 0,06 (0,01) | 1,00 (1,00) · 0,04 (0,01) | 1,00 (1,00) · 0,04 (0,01) |
| S3_yerel_yogun | 0,04 (0,01) · 0,06 (0,00) | 0,04 (0,01) · 0,05 (0,00) | 0,20 (0,07) · 0,08 (0,01) | 1,00 (1,00) · 0,84 (0,55) | 1,00 (1,00) · 1,00 (0,99) | 1,00 (1,00) · 1,00 (1,00) |
| S4_sozcuk_ikame | 0,04 (0,01) · 0,06 (0,00) | 0,04 (0,01) · 0,05 (0,00) | 0,04 (0,01) · 0,06 (0,00) | 0,20 (0,05) · 0,05 (0,00) | 0,59 (0,34) · 0,04 (0,01) | 1,00 (1,00) · 0,04 (0,01) |


**Okuma (sentetik):**
- Yanlış alarm α = 0,05'te 0,03–0,08 (beklenen 0,05 ± 0,03); kâhin eşikleri kalibre.
- **Hangi test neyi yakalıyor:** S1 periyodik blok → T15 (%0,1'den), T4h (%1), T3 ve T7 (%5). S2 eşit aralık → T4h (%1), T4s (%1–5), T3 (%5–10, yalnız
  atlama ≤ 25), T7 yalnız D1'de; **T15 kör**. S3 yerel yoğun → T15 (%0,1–10; %25'te 0), T4h (%1), T7 (%5); **T3 kör**. S4 sözcük ikamesi → T4s (D1 %1'de 0,60,
  %5'te 1,00; D2 %10'da 0,91), T4h yalnız D2'de, T7 yalnız D1'de (%10–25); **T3 ve T15 kör**.
- D2'de T7 S1 / S3'ü yakalıyor çünkü yerel blok yeni "sözcük" tiplerini tek bölgeye yığıyor (konu yapısı değil, yapay kümelenme). T7'nin olumlu sonucu
  "konu yapısı" diye okunmamalı; yerel bozulmayla ayırt edilemez.

### §2.2 Öz-vekil null — Aşama 1'de gerçekten kurulabilecek null

Hücre biçimi: `D1 · D2`, yalnız α = 0,05 (p = 1/20). Kaynak: `diller.<D>.ozvekil.hucreler`.

| test | şema | ρ = 0 (yanlış alarm) | 1 % | 5 % | 10 % |
|---|---|---|---|---|---|
| T4h | S1_VIG_blok | 0,72 · 1,00 | 0,62 · 1,00 | 0,30 · 1,00 | 0,40 · 1,00 |
| T4h | S2_ELS_aralik | 0,72 · 1,00 | 0,25 · 1,00 | 0,00 · 1,00 | 1,00 · 1,00 |
| T4h | S3_yerel_yogun | 0,72 · 1,00 | 0,45 · 1,00 | 0,00 · 1,00 | 0,00 · 1,00 |
| T3 | S1_VIG_blok | 0,05 · 0,07 | 0,03 · 0,03 | 0,53 · 1,00 | 1,00 · 1,00 |
| T3 | S2_ELS_aralik | 0,05 · 0,07 | 0,05 · 0,10 | 0,25 · 0,68 | 1,00 · 1,00 |
| T3 | S3_yerel_yogun | 0,05 · 0,07 | 0,00 · 0,05 | 0,05 · 0,05 | 0,15 · 0,00 |
| T15 | S1_VIG_blok | 0,03 · 0,12 | 1,00 · 1,00 | 1,00 · 1,00 | 1,00 · 1,00 |
| T15 | S2_ELS_aralik | 0,03 · 0,12 | 0,03 · 0,12 | 0,12 · 0,00 | 0,03 · 0,07 |
| T15 | S3_yerel_yogun | 0,03 · 0,12 | 1,00 · 1,00 | 1,00 · 1,00 | 1,00 · 1,00 |

**Okuma (sentetik):**
- **T4h öz-vekil null'da geçersiz:** gömme yokken yanlış alarm 0,72 / 1,00. Gözlenen metin ile kendi Markov-2 vekili arasındaki eklenti-entropi farkı
  yanlılıktan geliyor (vekil, kestirilmiş modelden üretilir; seyrek 3-gramlar). Bu sütundaki "güç" değerleri anlamsız. Aşama 1'de T4 bu null ile test
  olarak koşulamaz; ya betimleme ya da dış referans (kontrol korpusu, md. 53d) gerekir.
- **T3 kalibre** (0,05 / 0,07) ve gücü kâhin null'a yakın: S1 %5'te 0,53 / 1,00, %10'da 1,00; S2 %5'te 0,25 / 0,68, %10'da 1,00; S3'e kör.
- **T15 D1'de kalibre (0,03), D2'de 0,12** (MC hatası 0,05; sınırda liberal). Yerel blokları %1'den yakalıyor; S2'ye kör. Aşama 2 ön-kaydından önce
  daha çok tekrarla yeniden kalibrasyon gerekir.

### §2.3 "Bu testin null sonucu bilgisizdir" bölgeleri

Ölçüt (önceden değil, bu raporda konuldu; etiket "aranırken bulundu"): kâhin null'da α = 0,05 gücü iki dilden en az birinde < 0,80.
Öz-vekil null'da durum daha kötüdür (T4h tamamen; T15 D2'de belirsiz).

| Test | Null sonucunun bilgisiz olduğu şema × oran (kâhin; öz-vekilde en az bu kadar) |
|---|---|
| T4h | bütün şemalarda %0,1; S4 bütün oranlar (D1). **Öz-vekil null'da bütün hücreler (geçersiz).** |
| T4s | S1 bütün oranlar; S2 ≤ %5; S3 ≤ %10; S4 ≤ %5. Öz-vekil null tanımlı değil (karıştırma null'u D > 0'ı her dilde verir). |
| T3 | S1 ≤ %1; S2 ≤ %5 (ve atlama > 25 olan her eşit aralık şeması, oran ne olursa olsun); S3 ve S4 bütün oranlar. |
| T15 | S2 ve S4 bütün oranlar; S3 %25 (blok metnin yarısı). |
| T7 | S1 ve S3 ≤ %1; S2 ve S4 bütün oranlar (D2'de; konu yapısı olmayan dilde). |
| hepsi | **%0,1 dağınık gömme (S2, S4) hiçbir testte görünmüyor.** Dil-eşli yük, ELS ile uzun atlama, sözcük seçimi steganografisi bu programla dışlanamaz. |

**Ne kanıtlamaz (sentetik sonuçların sınırı):** (i) gerçek metinde fâsıla / kafiye, nakarat (55. sûre), mukattaa ve uzun listeler Markov vekillerinde olmayan
doğal periyodiklik ve yerel sapma üretir → T3 / T15'in gerçek metindeki olumlu sonucu şifre kanıtı değildir (beklenen anomaliler listesi ön-kayda girer);
(ii) sentetik dillerin parametreleri benim seçimimdir; gerçek dilin yerel yapısı daha zengin olduğundan güçler gerçek metinde daha düşük olabilir;
(iii) sûre sınırı (114 parça) sentetikte yok — T3 sûre içi kesildiğinde etkin uzunluk kısalır; (iv) "Kur'an içi" bile değil: bu tablo yalnız yöntemin gücüdür.

## §3 Körlük beyanı (tam liste)

**Kur'an verisi üzerinde yapılanlar (yalnız `betikler/aile3_taban.py --envanter` ve dört tek seferlik komut):**
1. `ar_saf` karakter tipi listesi: 70 tip, kod noktası + Unicode adı + kategori (sayım YOK). `envanter.json`'daki 39 L / 27 M / 4 diğer ile uyumlu.
2. NFC denetimi: `ar_saf` NFC değil (evet / hayır); NFC uygulanınca rasm-2 çıktısı değişen ayet sayısı = 0.
3. U+0654'ün öncesinde gelen karakter tipleri kümesi: {tatvil, hançerî elif} (yalnız tip adı).
4. Ayet başına token sayısı ile morph kelime sayısının eşitliği denetlendi; ekrana yalnız eşit olmayan ayet basıldı (37:130; 4 / 3). Ayet başına sayılar yazılmadı.
5. `morph.txt`'te 37:130'un 3 satırı okundu (kelime metni ve etiketi).
6. İki boy sabiti: rasm-2 toplam token 77.430, toplam harf 322.581. Rasm-2 çıktı tip sayısı 28 (var / yok).
7. Harf içerip rasm-2'de boşalan token yeri: yok.
8. SHA256 (`kuran_veri.json`, `morph.txt`).

**Yapılmayanlar:** hiçbir tip / harf / n-gram sıklığı, entropi, koşullu entropi, IC, otokorelasyon, Kasiski, sıkıştırma oranı, Zipf / Heaps eğimi,
pencere istatistiği, anahtar sözcük bilgisi, p değeri Kur'an verisi üzerinde hesaplanmadı ve yazılmadı. İskelet dönüşümü Kur'an'a hiç uygulanmadı
(`kuran_akis()` çağrılmadı). Sentetik üreteçler Kur'an verisini okumaz ve ondan eğitilmez (`aile3_t14_guc.py` `veri/` altındaki hiçbir dosyayı açmaz).
**Ayar beyanı (denetim C2):** üreteçlerin tek bir parametresi (ortalama sözcük boyu ≈ 4,17 harf = 322.581 / 77.430) iki boy sabitinin oranına ayarlandı —
D1'de tip uzunluğu λ'sı, D2'de boşluk olasılığı. Başka hiçbir Kur'an özelliği kullanılmadı.
Önceki körlük kaybı (tur 3 §3.3: `ar_saf` tek-harf sıklıkları) bu turda genişlemedi; T1 için "körlük kısmen bozuk" notu aynen geçerli (md. 71h).

## §4 Kullanıcıya gidecek kararlar (2 kart; denetim rapor_aile3_asama0 §7 ve yönetici talimatıyla yeniden düzenlendi)

**K-A3-1 (Seviye 3) — Dönüşüm tablosunun dondurulması (iskelet konum kuralı dahil; md. 71d alfabe kararı Seviye 3).**
Örnek: 2:1 الٓمٓ → rasm-2 الم (medde atılır); 2:2 ذَٰلِكَ → ذلك (hançerî elif atılır, iskelet DLK); 1:4 مَٰلِكِ → ملك.
- **Ana soru — dondurma:** (a) Taslak aynen donsun · (b) önce `metin_tarihci` §1'deki dört açık noktayı (ـٔ kürsüsü, ortada ى, 37:130, ۦ) denetlesin,
  gerekirse taslak 2, sonra dondurma sorusu · (c) Aşama 1 ön-kaydı yazılana kadar beklesin. **Eğilim (b):** md. 71d tabloyu "sonuçlara bakılmadan"
  dondurmayı istiyor; henüz hiçbir sonuç yok, denetim ucuz, dondurmadan sonra değişiklik "sapma" olur.
- **Alt soru — iskelet konum kuralı (dondurulacak tablonun parçası; Seviye 3).** Örnek: 1:1 ٱلرَّحِيمِ → الرحيم → konumlu ALRGBM / tek ALRGBM (fark yok);
  2:3 يُنفِقُونَ → konumlu BBFFWN, tek BBFFWB (son ن).
  (a) konumlu (18 sınıf) tek iskelet kolu · (b) tek sınıf (15) tek iskelet kolu · (c) ikisi de kol (çatal +1; Aile 3 paydasına dokunur, md. 58b).
  **Eğilim (a)** — paleografik olarak yerleşik arkigrafem tanımı; ikinci alt kol çatal ekler, kazancı belirsiz.

**K-A3-2 (Seviye 3) — Aşama 1 ön-kaydına hangi testler girecek (md. 71c'de onaylı §2.8 programını değiştirir; usul / sapma).**
§2.8 Aşama 1 = T4 + T3 diyordu.
(a) Aşama 1 test = yalnız T3 (öz-vekil null'da kalibre); T4h / T4s betimleme, T4 test olarak Aşama 3'e (kontrol korpusu) · (b) §2.8 aynen (T4 + T3 test) —
T4h'nin öz-vekil null'u geçersiz olduğu için T4 hükmü yorumlanamaz · (c) Aşama 1 = T3 + T15 test (T15 Aşama 2'den öne çekilir; önce D2'deki 0,12 yanlış
alarm daha çok tekrarla yeniden ölçülür), T4 betimleme. **Eğilim (a).**
**Bu kartın gerekçesi hakkında açık uyarı:** gerekçe sentetik güç tablosuna ve §2.3'teki **0,80 güç eşiğine dayanır; bu eşik sonuçlar görüldükten SONRA
konuldu** ("aranırken bulundu"). T4h'nin öz-vekil null'da geçersizliği de öngörülmemişti, hızlı denemede görüldü (§5 çatallanma kaydı). Ön-kayda girecek
güç cümlesi, eşik ön-kayıtta yeniden ve önceden tanımlanarak yazılmalı (denetim N5). Taslak cümle: "T3'ün null sonucu yalnız şunları dışlar:
≥ %5 bitişik periyodik çok-alfabeli blok (periyot ≤ 25) ve atlama ≤ 25 olan ≥ %10 eşit aralıklı gömme (sentetik güç; dil-eşli yük denenmedi)."

Not: tablo dondurulmadan (K-A3-1) Aşama 1 ön-kaydı açılmaz; açık ön-kayıt kotası (≤ 2) şu an K-3 kapandığı için uygundur — yönetici denetlemeli.

## §5 Etiketler

- Dönüşüm tablosu, eksiksizlik denetimi, 37:130 yeri: **betimleyici altyapı** (test değil).
- T14 güç tablosu: **sentetik; "aranırken bulundu"** — şemalar, oranlar ve istatistikler bu oturumda benim tarafımdan seçildi; çatallar: 2 dil, 4 şema,
  6 oran, 5 istatistik, 2 null, tekrar sayısının 300/100 → 1000/200 yükseltilmesi, §2.3'teki 0,80 eşiği (sonuçlardan sonra konuldu).
- T4h'nin öz-vekil null'daki geçersizliği: **aranırken bulundu** (öngörülmemişti; hızlı denemede görüldü).
- **Gizli çatallanma kaydı (denetim C5; hatırladığım kadarıyla, oturum komut geçmişine dayanarak):**
  - Tam koşulardan önce 3 deneme yapıldı: (1) bileşen duman denemesi (`python3 -c` ile D1 / D2 üretimi ve istatistikler; D2'de sözcük özeti dizisi taşması
    hatası çıktı, düzeltildi — sonuç değeri görülmeden önce); (2) `--hizli --dil D2` (kâhin bloğu, 40 null / 20 tekrar); (3) `--hizli --dil D2 --oz-vekil`
    (6 gözlenen metin × 19 vekil). D1 için `--hizli` koşulmadı.
  - Öz-vekil tasarımı (test alt kümesi T4h / T3 / T15, ρ ızgarası {0; 0,01; 0,05; 0,10}, şemalar S1–S3 — S4 dışarıda, Robs = 40, B = 19) betiğin ilk
    yazımında, **hiçbir hızlı sonuçtan önce** kondu; hızlı denemelerden sonra öz-vekil tasarımında değişen öğe **yok**. Kâhin tasarımında da şema, oran,
    istatistik tanımı değişmedi.
  - Sonuçlar görüldükten sonra değişen tek şey: kâhin tekrar sayısı 300/100 → 1000/200 (§2 "Çatal kaydı") ve §2.3'teki 0,80 eşiği. Hızlı denemede
    T4h öz-vekil yanlış alarmı (6 metinde 6/6) görüldü; tasarım buna göre değiştirilmedi, tam koşu aynen yapıldı.
  - Hızlı denemelerin bir yan etkisi: `--hizli` kipi `t14_guc_D2_dil.json`'u yeniden yazmıştı (deterministik içerik; tam koşu aynı içeriği yazdı). Betikte
    bu yol `if not HIZLI:` altına alındı (denetim C4; sonucu etkilemez).
- **Denetim notları (rapor_aile3_asama0):**
  - N1: `aile3_t14_guc.py` öz-vekil bloğundaki yorum yanlıştı ("kâhin güç tabanının ilk Robs metniyle aynı"); tohum kökü aynı, metinler aynı değil
    (`uret` vektörel üretir). Yorum satırı düzeltildi; raporda bu iddia kullanılmamıştı.
  - N2: öz-vekil vekilleri 40 gözlenen metnin en kısasının boyuna kırpılıyor. D1'de gözlenen metinler vekillerden uzun; D1'deki T4h yanlış alarmının (0,72)
    bir kısmı bu boy farkından gelebilir (D2'de boylar eşit, 1,00 bununla açıklanamaz; orada eklenti yanlılığı açıklaması yeterli). Öz-vekil null Aşama 1'de
    kullanılacaksa **vekil boyu gözlenen metnin (sûrenin) boyuna eşitlenmeli**.
- Kriptolog önerileri bulgu değildir; kararlar kullanıcınındır.

## Dosyalar

`betikler/aile3_taban.py` · `tablolar/aile3_donusum_taslak.json` · `ciktilar/aile3/taban_envanter.json` · `betikler/aile3_t14_guc.py` ·
`ciktilar/aile3/t14_guc.json` (birleşik) + parçalar `t14_guc_{D1,D2}_{dil,kahin,ozvekil}.json` · bu rapor.
Yeniden üretim: `PYTHONHASHSEED=0 python3 betikler/aile3_taban.py --tablo-yaz --envanter`;
`PYTHONHASHSEED=0 python3 betikler/aile3_t14_guc.py --dil D1` (ve D2; `--oz-vekil` ile öz-vekil bloğu); birleştirme `--birlestir [--ilk <ilk koşu dizini>]`.
Süre: kâhin ≈ 4 dk / dil, öz-vekil ≈ 6 dk / dil (2 çekirdek). Ortam: Python 3.13.18, numpy 2.5.3, scipy 1.18.1.

## §6 Taslak 2 (md. 77, 77a; metin_tarihci denetimi `notlar/AILE3_metin_tarihci_denetimi.md` §5 öneri 1–10)

**Değişiklik listesi** (`betikler/aile3_taban.py`, `tablolar/aile3_donusum_taslak.json`; aynı dosya adları):
- Gerekçe metinleri: U+0640 (öneri 1; ek olarak hançerî elif taşıyıcısı ـٰ), U+0654 (2), U+0649 (3), U+06E5 (4), U+06E6 (5), U+0670 (6). Eşleme (hedef / sınıf) değişmedi.
- Yeni sağlamlık satırı U+06E7 küçük üst ye → at (öneri 9; `ar_saf`'ta yok, çıktıyı etkilemez). Tablo 71 → 72 giriş.
- `sozcuk_birimi_notu` kıraat ve rasm bilgisiyle genişletildi (7); yeni alanlar `kaynak_notu` (8), `bilinen_sinirlar` + `bilinen_sinirlar_notu` (10).
- Yeni alanlar `surum: 2`, `kararlar: [md. 71d, md. 77, md. 77a]`, `surum_notu`; `durum` "TASLAK 2 — DONDURULMADI".
- md. 77a: iskelet kipi **konumlu 18 sınıf sabit**. Tek sınıf (15) seçeneği betikten çıkarıldı (`iskelet_token(r2)` artık kip almaz; `kuran_akis` kipleri
  `rasm2 | iskelet`); tabloda `secilmeyen: "tek sınıf … seçilmedi (md. 77a)"`. Çatal yok. `iskelet.sabit` ve `iskelet.konuma_bagli` taslak 1 ile aynı.
- Alan düzeyi denetim (taslak 1 ↔ 2 JSON): eklenen giriş yalnız U+06E7, silinen yok; hedef / sınıf farkı 0; gerekçesi değişen 6 giriş (yukarıdaki).

**SHA256:**

| Dosya | Taslak 1 (commit 6002766) | Taslak 2 |
|---|---|---|
| `betikler/aile3_taban.py` | f7294279ccb53e9e2e97f980f93d8a071b6dd19fcaca592cd0c8ef37b3d495c1 | 1ab258a59a7a458fefac4950add6ffecce1c37c009776bdd4299b9286c8d861d |
| `tablolar/aile3_donusum_taslak.json` | af38fa1770fb186f8a59a1f12cacd01043a2ba78a50ca629c28ebaa996fa3e70 | 2853580ddc97265037e76a5f43fa11ccad75429503810e118faaddb52c3ff683 |
| `ciktilar/aile3/taban_envanter.json` | 1461ab8ac48c725064485e85d9e489954e842d264aebef9a75b95c903beff678 | cb74783c9a205b1e82254a8562c774570ae818ac3c4ffb2c0d86a765beb15292 |

`taban_envanter.json` farkı (json.tool diff): yalnız `tablodaki_ama_ar_safta_olmayan` listesine "U+06E7" eklendi. Tablo dışı tip **0** (değişmedi).

**Bayt eşitliği kanıtı.** Taslak 1 `git show 6002766:…` ile geçici dizine alındı; iki sürüm 6236 ayete toplu uygulandı. Akış biçimi ayet başına
`"<sûre>:<ayet>\t" + tokenlar (boşlukla) + "\n"`; yalnız SHA256 ve eşitlik basıldı, hiçbir sıklık / uzunluk dağılımı hesaplanmadı:

| Akış | Taslak 1 | Taslak 2 | Eşit |
|---|---|---|---|
| rasm-2 | 3821491dcb9ccdedca03e900662cd900daefccb83e9a0964712f8fb34314a2a2 | 3821491dcb9ccdedca03e900662cd900daefccb83e9a0964712f8fb34314a2a2 | **evet** |
| konumlu iskelet | 9bc5c619067377a265e52945e8b01a51acd9fa257348bc941f75a4e4e00f1aed | 9bc5c619067377a265e52945e8b01a51acd9fa257348bc941f75a4e4e00f1aed | **evet** |

Körlük: bu kanıt adımı rasm-2 ve iskelet dönüşümünü Kur'an'a toplu olarak **ilk kez** uyguladı (taslak 1'de `kuran_akis()` çağrılmamıştı); çıktılar
yalnız karma (hash) fonksiyonuna girdi, ekrana / dosyaya metin, sayı ya da dağılım yazılmadı. Betik depoya yazılmadı (`/tmp/a3v1/esitlik.py`).

**Aşama 1 körlük notu (metin_tarihci denetimi §8'den; Aşama 1 ön-kaydının körlük bölümüne aynen girer):** denetim sırasında dört yapısal sayı görüldü —
ـٔ geçen kelime **493**; sözcük ortasında ى geçen kelime **559**; sözcük içinde (ardından harf gelen) ۦ geçen kelime **39**; ۥ geçen kelime **29**.
Bunlar tip / kelime sayımıdır (test istatistiği değil), ama harf düzeyi profilin bir parçasıdır; T3 için doğrudan bilgi taşımazlar, T1 / T2 / T4 için
"körlük kısmen bozuk" notunu genişletirler.
