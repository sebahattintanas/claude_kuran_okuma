# Koşu sonrası bağımsız denetim — U08 tek koşu (md. 69)

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-07 · **Depo:** `79d2ee2` (git pull sonrası)

**Denetlenenler (SHA-256):**

| Dosya | SHA-256 |
|---|---|
| `ciktilar/u08_kosu.json` | 597401c7… ✔ |
| `ciktilar/u08_kosu.txt` | 61eccc8a… |
| `ciktilar/u08_kosu_log.txt` | b1772e56… (çıkış 0) |
| `tablolar/elenenler_u08.json` | b51212e0… |

Bağımsız yeniden hesaplar denetçinin kendi kodu ile `/tmp` altında yapıldı; depoda bu rapor dışında dosya yazılmadı.

## HÜKÜM: GEÇER

Koşu donmuş zincirle yapıldı. Ön-kayıtta istenen her şey çıktıda var. Hüküm dili doğru. Seçilmiş değerlerin hepsi bağımsız olarak yeniden üretildi.
Raporun yazımına dair üç yorum önerisi aşağıda (bölüm 5). Bunlar koşul değil, ama özellikle iki duyarlılık / betimleme kolunun global eşiği
geçmesi raporda dikkatle yazılmalı.

## 1. Donmuş zincir

- `git diff 975d08f..HEAD` yalnız koşu çıktılarını ve KARARLAR md. 69'u değiştiriyor. Donmuş dosyalarda fark yok: `u08_parmak.json`, ön-kayıt,
  iki betik, `u08_sinif.json`, `kuran_veri.json`, `defter.py`, beş T2 girdisi.
- `u08_parmak.json`'daki 11 SHA şu anki dosyalarla aynı.
- `kosu.json` → `parmak_izleri`: parmak 2b9af587, betik 3916f4c8, ön-kayıt af660133, `u08_sinif.json` 435cddba, `u08_sinif.py` c075c379. Hepsi md. 68 ile aynı.
- `donmus_parmak` alanı parmak dosyasının içeriğiyle birebir aynı.
- Ortam: numpy 2.5.3, Python 3.13.18, `PYTHONHASHSEED=0`, `CHUNK = 30.000`, B = 420.000, eşik 4,8077e-05.
- Tohum: 1601 tekil demet (assert geçti). Demetlerin listesi kaydedilmemiş, yalnız sayısı var. Şema donmuş betikte olduğu için tekrar edilebilir; küçük not.

## 2. Çıktının eksiksizliği (ön-kayıt "Raporlanacaklar")

| Aday | İstenen | Durum |
|---|---|---|
| 7 | ρ, p (tek + iki yönlü), etki, GA (bootstrap + Fisher-z), kollar 1/3/4/5, sûre tablosu (P, E, D, n), keşif sûrelerinin sırası (66z-5), dışlananlar | ✔ |
| 114 | korpus p, ortalama mid-p, null yüzdelikleri, etki / GA, uygun sûre, değişkenliği olmayan sûre (C15), sûre tablosu (değer, null ort., mid-p, tek p), kollar 1–4, betimleme 6/7, sûre 8 tek başına | ✔ |
| 509 | aynı + Σz / NPC-Fisher (kol 0 turları), runs (kol 0'da gözlenen; kol 2'de mid-p + 66h, 66w), sûre 24 tek başına (kol 1), "kırılgan olamaz" notu | ✔ |
| 1018 | G, null ort. / sd, etki, GA, p, kollar 1–4, betimleme 6/7, sûre 35 tek başına, N2'nin H0 cümlesi (`notlar.1018_H0`) | ✔ |
| 1042 | 114 gibi + kollar 6/7/8, uzunluk eşli tablo (66z-4), sûre 2 tek başına (kol 1, maskeli) | ✔ |
| 427 / 466 | "koşulmadı"; sûre tablosu (H log2, sınıf, baskın pay, n_s), regresyon, artık sırası; 20 / 21 / 23 ayrıca; p yok | ✔ |
| Ortak | §1.8 bağımlılık notu, ana null'un sabitledikleri (114 / 509 / 1042), elenenler (20 mukattaa ayeti + 32 aday/kol dışlama listesi) | ✔ |

**Eksik yok.** 1018 için "değişkenliği olmayan sûre sayısı" alanı yok, ama C15 bunu yalnız 114, 509 ve 1042 için istiyor.

## 3. Hüküm dili (§1.6, md. 66p, md. 67d)

Beş ana kolun p'si eşiğin (0,0000481) çok üstünde. Hepsi "desteklenmedi" olarak yazılmış; doğru.

| Aday | p (kol 0) |
|---|---|
| 7 | 0,2516 |
| 114 | 0,6680 |
| 509 | 0,1889 |
| 1018 | 0,9355 |
| 1042 | 0,4056 |

- "Kırılgan" yalnız ana kol geçtiğinde anlamlıdır. Hiçbiri geçmediği için `hukum()` kırılgan denetimine girmiyor; doğru.
- md. 28g'nin ikinci cümlesi U08'de uygulanmaz (md. 66u C2, §1.6): bir kolun geçmesi ana sonucu "kırılgan"a ya da "desteklendi"ye çevirmez.
- 427 ve 466 "koşulmadı (md. 66i)"; doğru.

Global eşiği geçen iki kol var. Hükmü değiştirmezler, ama raporda yazılmaları gerekir (bölüm 5):
- 1018 kol 2 (bağımsız permütasyon; duyarlılık): G = 20, null ort. 9,41, p = 1/420.001.
- 509 kol 2 (bağımsız permütasyon; betimleme): en uzun koşu ve runs, ikisi de p = 1/420.001.

## 4. Bağımsız yeniden hesap

Denetçi kendi kodunu yazdı: `u08_sinif.json`'dan diziler kuruldu, mukattaa çıkarıldı, ana sınıf kullanıldı; betiğin fonksiyonları kullanılmadı.
Tek istisna: çift koruyan çekimler için betiğin `ae_karistir`'i başka bir tohumla çağrıldı.

| Değer | Denetçi | Koşu |
|---|---|---|
| 7 ρ (kol 0, 110 sûre) | −0,0640688282 | −0,0640688282 (birebir) |
| 7 P_s, E_s, D_s (kesin kesir; 110 sûre) | en büyük fark 0 | — |
| 7 p (kendi etiket permütasyonum, B = 200.000) | 0,2533 | 0,2516 (fark ≈ 1,7 se) |
| 1018 G (kendi N2 uygulamam, k = 0; 104 uygun sûre) | 20 | 20 |
| 509 gözlenen en uzun koşu (57 sûre) | uyuşmazlık 0 | — |
| 114 gözlenen değer (28 sûre) | uyuşmazlık 0 | — |
| 1042 gözlenen pencere sayısı (38 sûre) | uyuşmazlık 0 | — |
| Uygun sûre sayıları 114 / 509 / 1042 | 28 / 57 / 38 | aynı |
| Sûre başına mid-p, kol 2 (kendi bağımsız permütasyonum, B = 4.000; 12 sûre) | — | hepsi ±0,01 içinde (ör. 509 s.5: 0,109 / 0,111; 1042 s.3: 0,220 / 0,228) |
| Sûre başına mid-p, kol 0 (çift koruyan, farklı tohum, B = 3.000; 12 sûre) | — | hepsi ±0,012 içinde (ör. 114 s.13: 0,021 / 0,018; 509 s.6: 0,454 / 0,445) |

Sonuç: koşu çıktısı bağımsız hesapla tutarlı.

## 5. Yorum notları — öneri cümleleri (rapor / anlatı için)

**Ortak çerçeve (md. 53d).** Bütün sonuçlar Kur'an içidir. Burada "desteklenmedi", "bu korpusta, bu null'a karşı, global eşikte destek bulunmadı"
demektir; "örüntü yok" demek değildir. Kur'an'a özgülük ya da özgü olmama iddiası kontrol korpusu aşamasından önce kurulamaz.
Öneri cümlesi: *"U08'in beş ana testi global eşikte (0,05/1040) desteklenmedi. Sonuçlar Kur'an içi null modellerine göredir; Kur'an'a özgülük
hakkında bir şey söylemez (md. 53d)."*

**1018 kol 2 ile 509 kol 2 (en önemli yazım noktası).** Bağımsız permütasyon kolları blok sürekliliğini de "rastgele" sayar. md. 66w okuma
notunun öngördüğü gibi, fâsılanın bilinen blok yapısı bu kollarda uç sonuç verir. Bu yeni bilgi değildir; ana null'ların neden çift koruyan
karıştırma ya da döngüsel kaydırma seçildiğinin kanıtıdır.

Öneri cümlesi: *"1018'in bağımsız permütasyon kolu (duyarlılık) ve 509'un bağımsız permütasyon kolu (betimleme) global eşiği geçti. Bu kollar
ayetlerin bitişik blok yapısını null'da bozduğu için, sonuç fâsıla bloklarının sürekliliğini yeniden ölçer. Blok yapısı korunduğunda (ana
null'lar) etki görülmüyor. md. 66p ve md. 66u C2 gereği hüküm 'desteklenmedi'dir."*

Ek gözlem: 1042 kol 2'de iki yönlü p 0,004'tür, yönü ters ("her ayet farklı" pencere beklenenden az). Aynı blok etkisidir.

**7 (tutucu test).** Yapay kipte ret oranı 0,005–0,013 çıkmıştı (§2 yorum notu: yapısal etkiler). Bu korpusta ρ = −0,064, p = 0,25.
Kol 5'te (n_s ≥ 10) ρ = −0,224, p = 0,017. Bu yerel düzeydedir; global eşikten çok uzak ve tek başına hüküm vermez.
Öneri cümlesi: *"Aday 7'nin testi yapay sınamada tutucuydu; null sonuç güç eksikliğinden de doğmuş olabilir. Kısa sûreler çıkarıldığında
(kol 5) yön korunuyor ama global eşiğe ulaşılmıyor. Ayrıntılı soru kontrol korpusuna kalır."*

**509 (dar hipotez).** md. 66g'nin dar hipotezi sınandı: kuşak sayısı ve geçişler sabitken tek kuşakta yoğunlaşma. 57 uygun sûrenin 26'sı ana
null altında değişkenliği olmayan sûredir (mid-p = 0,5); güç seyreldi. Sûre 24 tek başına (kol 1): en uzun koşu 5, mid-p 0,75; uç değil.
md. 66b'nin "10 → 5 + 4" düzeltmesinden sonra keşif gözlemi kendi sûresinde bile öne çıkmıyor.
Öneri cümlesi: *"509'un sınanan hipotezi kayıttaki iddiadan dardır (md. 66g). Ana null altında sûrelerin yarıya yakını değişkenlik
taşımadığından test gücü sınırlıydı. 'Bitişik toplanma' yalnız bağımsız permütasyon kolunda ve blok sürekliliğiyle açıklanabilir biçimde
görüldü."*

**1018 (N2).** md. 66y gereği null döngüsel değiştirilebilirliktir; döngüsel kaydırmanın yapay sınamada görülen yanlılığı (md. 66x) giderildi.
Gözlenen G = 20, null ort. 23,0: beklenenden az bile. Sûre 35 tek başına: gösterge 1, p_tek 0,11. Keşif gözlemi kendi sûresinde bile tek başına uç değil.
Öneri cümlesi: *"Sûre sonunda yeni sınıfa blok geçişi, döngüsel kaydırma null'una göre beklenenden sık değil (G = 20, beklenen ≈ 23).
H0 döngüsel değiştirilebilirliktir (md. 66y)."*

**427 / 466 betimlemesi (araç açığının etkisi).** Ana sınıfla sûre 20'de iki sınıf kalıyor. Keşif kaydında dört sınıf vardı (A 120 · ٓ 13 · H 1 · N 1).
Fark, md. 65'teki medde düzeltmesinin ve md. 66k'nin 20:1'i dışlamasının doğrudan sonucudur. Raporda bu yazılmalı: bilinen bir araç açığı
keşifteki "dört sınıf" gözlemini üretmişti. 21 ve 23 artık sırasında en altta (1. ve 2.); p yok, md. 66i gereği yalnız betimleme.

**Keşif sûreleri.** 114'te sûre 8 tek başına uç: değer 19, null ort. 2,8, mid-p 0,020. Ancak korpus genelinde etki yok (p 0,67).
Öneri: *"hipotezi doğuran gözlem kendi sûresinde yerel düzeyde tekrar ediyor ama başka sûrelere genellenmiyor."*
