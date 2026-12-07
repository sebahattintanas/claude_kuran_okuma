# Denetim (kısa, odaklı) — `notlar/ONKAYIT_K3_H1k2.md` SÜRÜM 2: hitap sayıları, §6.1 tanısı, AÇIK-S2-1, M1/M2 kör örneklemi

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-07 · **Depo:** `c3e2b5d` (git pull: güncel) · Ölçüt: KARARLAR md. 71l, 71m, 72b, 72g, 72m.
**Yöntem:** Bağımsız sayım betiği `/tmp/den/s2/bagimsiz.py`. Depo modüllerini (`k3_hitap.py`, `k3_havuz_kural.py`, `k3_havuz.py`) içe aktarmaz: O / M1 / M2 kuralı,
sözcük sınıfı, esmâ eşlemesi, DP, v ve adım bandı md. 72b / 71l metninden yeniden yazıldı. Girdi yalnız `veri/morph.txt` ve dışlama tabloları.
**Yasaklar:** K-3 ölçüsü, H1 istatistiği ve gerçek kip yok. `h1_kontrol.json` açılmadı; depoya yazılmadı.

## HÜKÜM: GEÇER — AÇIK-S2-1 bu sayılarla kullanıcıya götürülebilir

Yazarın bildirdiği bütün sayılar bağımsız sayımla birebir tuttu. M1 ve M2'de örneklemde ve tam taramada yanlış pozitif yok. İki ek not var (aşağıda N1, N2); kullanıcıya
sunuşta söylenmeleri önerilir, soru metnini değiştirmezler.

## 1. Hitap kelime sayıları — HEPSİ TUTTU

| | Yazar | Bağımsız |
|---|---|---|
| Toplam | 632 kelime / 459 ayet | 632 / 459 |
| O (okuyucu kuralı) | 515 / 363; uret.py ile fark 0 | 515 / 363; küme json `O` ile eşit |
| M1 | 20 / 10 | 20 / 10 (küme eşit) |
| M2 | 97 / 89 (aday 105 − yâ'lı 6 − i'râb 2) | aday 105; yâ'lı kümesi 5:72, 5:117, 6:15, 19:47, 19:48, 72:20 (md. 72b ile birebir); 97 / 89 |
| Hitap–Rab ortak kelime | 99 | 99 |

O, M1 ve M2 ikişerli ayrık. Birleşim json'daki `kelimeler` ile küme olarak eşit.

## 2. §6.1 tanısı — HEPSİ TUTTU

| Tanım | Ham: K / tavan altı / K = 59 için en küçük DP tavanı (0,01 adım) | Tekil |
|---|---|---|
| O | 61 (k 13, ×5,55) / 62 / 0,10 | 62 / 63 |
| O + M1 | **59 (k 14, ×6,68) / 59** / 0,10 | 59 / 59 |
| O + M2 | ulaşılamaz / 50 / 0,12 | ulaşılamaz / 50 |
| O + M1 + M2 (md. 72b) | **ulaşılamaz / 46** / **0,13** | ulaşılamaz / **48** |

Kurucu lemma dışlaması (md. 72g; أَيّ, بُنَىّ) ham sonucu değiştirmiyor (46 / 46). Tekilde O ve O + M1 tavanında birer lemma fark ediyor (63 → 64, 59 → 60; أَيّ).
Ana evren ham olduğu için (md. 72a) hüküm etkilenmez.

## 3. AÇIK-S2-1 seçenek sayıları (ham) — HEPSİ TUTTU

| Seçenek | Yazar | Bağımsız |
|---|---|---|
| (a) yalnız hitapta DP tavanı 0,13 | k 14, K 61, v-2kat %36,1, \|ΔDP\| 0,069 | k 14 (×6,68), K 61 (tavan altı 62), %36,1, 0,069 |
| (b) O + M1 | K 59, %39, 0,054 | K 59 (tavan altı tam 59), %39,0, 0,054 |
| (c) 2 ölçü, hedef 39 | k 11, K 40, %55, 0,039 | k 11 (×3,91), K 40, %55,0, 0,039 (tekil kol: K 41) |
| (d) betimleme | — | — |

Kalite ölçütü (md. 72m: %33 ve 0,10) üç seçenekte de tutuyor.
**(c) aritmetiği:** en küçük p 1/41 = 0,02439 ≤ 0,025 olduğu için r = 0 geçer. r = 1 için p = 2/41 = 0,0488 > 0,025, yani geçmez. r = 1'in geçmesi K ≥ 40·2 − 1 = 79 ister.
"Yalnız r = 0 geçer" doğru.

**N1 — Payı en dar seçenekler (kullanıcıya söylenmeli).** (b)'de K tavan altında tam 59: tek bir NaN (K_eff 58) testi yapısal olarak düşürür ve hücre "koşulamadı" olur (md. T14).
(c)'de K 40, eşik K ≥ 39: payı 1 NaN. (a)'da pay 2 (61 → 59). Bu fark seçenekler arasında görünür olmalı. (b)'nin metninde "bir lemma eksilirse test düşer" yazıyor; (c)'de yazmıyor.
**N2 — (a) kalibre edilmedi.** Metinde yazılı; doğru. Eşli kalibrasyon yalnız DP ≤ 0,10 ve DP şartsız uçlarını sınadı. 0,13 bu ikisinin arasında; DP'siz uç üst uçta liberal çıktığı için (eşikte 0,062)
yön "hafif liberal" olabilir. Bu, kestirim olarak eklenebilir.

## 4. M1 / M2 kör örneklemi ve tam tarama

**Çerçeve ve çekiliş:** json `M1`, `M2`, `M2_disi` listeleri. M1'in 10 ayeti / 20 kelimesinin hepsi alındı. M2'den `default_rng([20261207, 72, 4])` ile yerine koymadan 30 kelime çekildi.
Bunlara ek olarak dışlanan 8 kelime (T17'nin 2'si + yâ'lı 6) incelendi. Her kelime ±5–7 kelimelik Arapça bağlamda, kuralın kararı bilinmeden değil ama kuralın gerekçesine bakılmadan,
nidâ mı (münâdâ / harfsiz nidâ) diye tek tek işaretlendi.

| Küme | n | Nidâ (doğru pozitif) | İsabet | %95 Wilson alt sınır |
|---|---|---|---|---|
| M1 (أَيُّهَا + münâdâ) | 10 ayet / 20 kelime | 20 | 20/20 | 0,84 |
| M2 örneklem | 30 | 30 | 30/30 | 0,89 |
| M2 dışı (T17 2 + yâ'lı 6) | 8 | 0 (8'i de nidâ değil) | 8/8 doğru dışlama | 0,68 |

**M2 tam tarama (örneklem iddiası tam sayımla sınandı):** 97 kelimenin 18'i ayet başında, 45'i قال türevinden sonra geliyor; bunlar kalıp gereği nidâ. Kalan 34'ünün hepsi önceki ve sonraki
kelimeyle okundu: 10'u fiilden sonra (2:286 ٱكْتَسَبَتْ / أَخْطَأْنَا, 3:193, 7:89, 7:126, 10:85, 14:44, 40:7, 41:29, 59:10), 24'ü başka bağlamda (ör. 60:5 وَٱغْفِرْ لَنَا رَبَّنَآ إِنَّكَ,
20:84 إِلَيْكَ رَبِّ لِتَرْضَىٰ, 5:114 ٱللَّهُمَّ رَبَّنَآ). Hepsi duâ hitabı; **yanlış pozitif 0/97**.

**T16 gerekçesi tutuyor.** M1'in 10 münâdâsı (ٱلنَّاسُ, ٱلصِّدِّيقُ, ٱلْعِيرُ, ٱلْمُرْسَلُونَ ×2, ٱلْمُؤْمِنُونَ, ٱلْمُجْرِمُونَ, ٱلْجَٰهِلُونَ, ٱلثَّقَلَانِ, ٱلضَّآلُّونَ) O kuralının أَيّ sonrası
kelimesiyle aynı işlevde. 56:51'de sıfat (ٱلْمُكَذِّبُونَ) doğru olarak dışarıda kalıyor.

**T17 gerekçesi tutuyor.**
- 25:21 أَوْ نَرَىٰ رَبَّنَا: Rab, نرى'nın mef'ûlü. 35:34 إِنَّ رَبَّنَا لَغَفُورٌ: ism-i inne. İkisi de nidâ değil.
- "Önceki kelime fiil" kuralı mekanik uygulansaydı yukarıdaki 10 fiil-sonrası nidâyı da (2:286 dahil) yanlışlıkla dışlardı. Elle sabit liste bu yüzden gerekli.
- Yâ'lı 6 kelime (5:72, 5:117 bedel; 6:15, 19:47, 19:48, 72:20 mef'ûl) doğru dışarıda.

**Kapsam (geri çağırma) notu — bulgu değil, karar sınırı.** Örneklemde kural dışı kalan bir münâdâ görüldü: 12:46 يُوسُفُ أَيُّهَا ٱلصِّدِّيقُ'de يُوسُفُ harfsiz münâdâdır. M1 yalnız أَيُّهَا'yı
ve sonrasını alıyor; يُوسُفُ PN ve aktör. Bu, md. 72b'nin "el kalıntısı ana tanıma girmez" sınırının türünden bir örnek; el kalıntısı listesine (betimleme notu) eklenmesi önerilir.
Kesinlik ölçüldü; geri çağırma bu örneklemle ölçülemez.

## Özet
- Sayılar: 1, 2 ve 3'teki bütün sayılar tuttu; tutmayan yok.
- İsabet: M1 20/20, M2 örneklem 30/30, M2 tam tarama 97/97, dışlamalar 8/8.
- AÇIK-S2-1 bu sayılarla götürülebilir. Sunuşta N1 (seçeneklerin K payı: (b) 0, (c) 1, (a) 2 NaN) ve N2 (0,13 kalibre edilmedi; yön muhtemelen hafif liberal) söylenmeli.
