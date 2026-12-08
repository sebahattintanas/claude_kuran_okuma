# Denetim — Aile 3 Aşama 1 ön-kayıt sürüm 2 (133cf7d3) + md. 106 / md. 107 — rapor 2

Denetçi, Mercek Oturum 22, 2026-12-08. Girdi: `notlar/KARARLAR_okuma_sonu.md` md. 106 (5d704c3d), md. 107 (2c90e9c0; denetim sürerken eklendi),
`notlar/ONKAYIT_aile3_asama1.md` (133cf7d3; SHA256 939b4222…), `betikler/aile3_t3.py` sürüm 2 (SHA256 b8abe319…; ön-kayıt §3.1 ile aynı),
`ciktilar/aile3/t3_v2_duman_iki_D2_rho0.json` (0bb5ff91…). Önceki raporlar `rapor_aile3_asama1_0.md`, `_1.md`.

## Hüküm: **KALIR** (zorunlu Z-1…Z-5)

Kartların durumu: **Kart 10** Z-4 işlenince ve aşağıdaki denetçi satırı eklenince gidebilir. **Kart 11** Z-1 ve Z-2 düzeltilmeden **gidemez**
(kullanıcıya yanlış bir güç iddiası ve koşulsuz bir boyut cümlesi gider). **Kart 5** md. 107 ile zaten karara bağlandı (aşağıda §6).
Z-3 (betik) kartları bekletmez; kapı koşusundan önce zorunludur. Z-5 Seviye 1 kayıt işidir.

## 1. Otomatik denetimler
| Denetim | Sonuç |
|---|---|
| `cd tablolar && python ../betikler/turkce_denetim.py` | 0 karşılıksız kök; okunan ayette tabloda olmayan kök 0 |
| `anahtar_denetim.py` (`betikler/`, `PYTHONHASHSEED=0`) ↔ `ciktilar/anahtar_denetim_raporu_tohum0.txt` | **diff = 1 satır**: `taranan anahtar/sabit: 83648` (taban 83629; +19). BOZUK 258 = 258, bozuk liste aynı. Kaynak 133cf7d3: worktree koşularında 04841c2e ve 5d704c3d → 83629, 133cf7d3 → 83648 (bu commit Arapça içeren yalnız `aile3_t3.py` / çıktı / ön-kayıt dosyalarını değiştirdi). → Z-5 |
| `boyut_denetim.py` | rc 0, uyarı yok |

## 2. md. 106 işlenişi (madde 1)
- Üç kullanıcı sözü KARARLAR'da ve ön-kayıtta harfi harfine aynı (bayt karşılaştırması): "(c) İkinci karşılaştırma", "(c) Her aşama ayrı aile", "(b) md. 78 cümlesi aynen".
- Seçilmeyenler "seçilmedi (md. 106x)" diye tutulmuş: 106a "D_MIN = 21" ve "md. 78 tanımı aynen (tek null)" (günlük Bölüm 1; §1, §5.1); 106b "α harcama", "payda = program" (§2, §7.1);
  106c "kanıta uygun cümle", "cümle yok, yalnız tablo" (§8.4). Doğru.
- **md. 78 güç cümlesi:** KARARLAR md. 78 satırları birleştirilip ön-kayıt §8.4 alıntısıyla bayt karşılaştırıldı → **birebir aynı**.
- **Çelişki notu (§8.4):** KARARLAR 106c'deki D-1 kanıtı doğru taşınmış; sayılar `ciktilar/aile3/t14_guc.json` (öz-vekil, T3, R = 40, B = 19) ile yeniden okundu:
  S1 %5 D1 0,525 / D2 1,00 · S2 %5 D1 0,25 / D2 0,675 · S1 %10 ve S2 %10 1,00 / 1,00 · S1 %1 0,025 / 0,025 · S2 %1 0,05 / 0,10 · S3 0,00–0,15 → §8.5 tablosuyla hepsi eşit.
  Ek maddeler (3) "bitişik" ve (4) "tek null kanıtı; kesişim gücü ≤ küçük olanın gücü" doğru ve KARARLAR'la çelişmez. Not cümlenin hemen altında; §8.3 / §8.5 yanında. Doğru.
- 106b bedeli: 1 − 0,95⁴ = 0,1855 → "≈ 0,185", "≤ 0,20" doğru. md. 71c / 71e değişikliği §2 ve §10.1'de tırnaklı sözlerle yazılı.
- **Eksik (→ Z-4):** md. 106a yönetici notu "sözcük karıştırma vekilinin tanımı (**karıştırma birimi**, sûre içi, tohum) yeni açık nokta olarak gelir" diyor. Ön-kayıt yalnız kapsamı
  (AÇIK-10) açık nokta yaptı; birim (rasm-2 token) §6.3'te sabit, "kartta seçenek değil". Tohum V-5'te (Kart 9) toplu onaya gidiyor — yeterli. Birim hiçbir kartta kullanıcının itiraz
  edebileceği biçimde görünmüyor (Kart 10'da yalnız "üç seçenekte ortak").

## 3. İkinci null kodu (madde 2)
Bütün koşular `/tmp` altındaki bir sarmalayıcıyla, `sys.addaudithook` ile `veri/` altına her `open`'ı **engelleyerek** yapıldı. Hiçbir koşuda engel tetiklenmedi; açılan depo dosyaları
yalnız `aile3_t3.py`, `aile3_t14_guc.py` (+ .pyc) ve yazılan geçici çıktılar. `--kuran` durdu; `--null iki` `--kesisim`'siz ve `--kesisim yok` durdu; `--dmin 26` durdu;
`PYTHONHASHSEED` yokken durdu. Betik `metin_taban` / `aile3_taban` içe aktarmıyor (grep).
- **Öz-sınama:** bütün alanlar doğru (sürüm 1.1 alanları + 11 `s2_*` alanı; kesişim örnekleri beklenenle aynı).
- **Bağımsız kaba kuvvet sınaması (benim):** 3000 rastgele girdi (boy 1–59, BOS oranı 0–0,7; baştaki / sondaki / ardışık BOS ve boş tokenlar dahil) × 4 vekil: vekil = aynı tohumlu
  `permutation(m)` sırasıyla token listesinin birleştirilmesi → **0 uyumsuzluk**. Token içi sıra (2 ve 3 harfli tokenlar, 5000 vekil) her vekilde korunuyor. Düzgünlük: tokenlar [0],[1],[],[2]
  için 60 000 vekilde 6 sıralamanın sıklıkları 9871–10106 (boş token'ın permütasyona girmesi harfli tokenların göreli sırasını düzgün bırakıyor; §6.3 iddiası doğru). Tümü BOS parça →
  (B, 0) boyutlu boş vekil, hata yok. Tek token'lı parça → vekil = gözlenen (öz-sınamayla aynı).
- **Tohum:** sentetik sözcük vekili `[20261208, 95, dil, şema+1, ρ·1000+1, i+1 (, atlama), j+1]` — §6.2 ile aynı; Markov 93 ile çakışmaz. Kur'an kipi tohumu bkz. Ö-3.
- **`karar_kesisim`:** her null'da `q·(r+1) ≤ B+1`; `ayni_P` eşitlik, `kat_P` a % b == 0 or b % a == 0 (eşitlik dahil). Ek şartlar yalnız daraltır → boyut ≤ α_T3 korunur. Doğru.
- **Kesir kuralı:** (r+1)·20 ≤ B+1 → B = 999'da r ≤ 49, B = 99'da r ≤ 4 (yeniden hesaplandı). Doğru.
- **Bayt eşit yeniden üretim (benim koşularım, geçici adlarla, `cmp`, sonra silindi):**
  | Komut | Hedef | Sonuç |
  |---|---|---|
  | `--null markov --dmin 1 --dil D2 --sema S1_VIG_blok --oran 0.1 --R 20 --B 19` | `t3_v1_tekrar_D2_S1_10.json` (a07e33cf…; b6bafff9) | **bayt eşit** |
  | aynı, `--dmin`'siz (varsayılan 1) | aynı | **bayt eşit** |
  | `--null markov --dmin 21 --sema S2_ELS_atlama --oran 0.05 --atlama 20 --R 2 --B 9` | `t3_v1_duman_atlama20.json` (403ea22a…) | **bayt eşit**; stderr'de (B+1) < q uyarısı |
  | `--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9` | `t3_v2_duman_iki_D2_rho0.json` (0bb5ff91…) | **bayt eşit** |
- **Hata (→ Z-3): §7.3 "koşulamadı" kuralı betikte yok ve NaN sessizce "red"e döner.** `S_simetrik` ss_P = 0'da NaN üretir; `p_sira`'da `max(1.0, nan)` = 1.0 ve
  `S[1:] >= nan` hep yanlış → r = 0 → p = 1/(B+1) → `karar` **True**. Gösterim (sentetik, boşluksuz 3 parça, sözcük null'u, B = 19): `S0 = nan, r = 0, p = 0,05, karar True`.
  Sözcük null'u bu durumu Markov null'undan daha olası kılar (tek token'lı ya da az token'lı parçada bütün vekiller gözlenene eşit). Gerçek Kur'an parçalarında (≥ 101 harf, çok token)
  olasılığı çok düşük, ama hata yönü "desteklendi"dir ve kapıda NaN bir red sayılır.
- Not: Markov ve sözcük kolları "aynı gözlenen c_d" kullanıyor (`A0` tek kez hesaplanıyor) — doğru.

## 4. §8.2 kapı sayıları (madde 3) — yeniden hesap (scipy 1.18 / aritmetik)
| İddia | Yeniden hesap | Durum |
|---|---|---|
| Bin(500; 0,05) %99 üst sayımı 37 | `binom.ppf(0.99)` = 37; P(X ≤ 37) = 0,99234 | doğru |
| P(X > 37) = 0,0077 | 0,007661 | doğru |
| 0,468 = 0,5 − 2,5·0,289/√500 | 0,46773 | doğru |
| E[p] = (B+2)/(2(B+1)) = 0,505 (B = 99); (ii) ≈ %0,2 | P(ort < 0,468) = 0,0021 (kesikli düzgün sd 0,2887) | doğru |
| 0,179 = 4/√500 | 0,17889 | doğru |
| (iii) ≲ %0,15 | 24 · 2Φ(−4) = 0,00152 (tek null yanlı, öteki geçerli varsayımıyla) | doğru |
| koşul başına ≤ ≈ %1,1 | 0,00766 + 0,00208 + 0,00152 = 0,01126 | doğru |
| 7 koşulda ≤ ≈ %7,5; 8'de ≈ %8,5; 9'da ≈ %9,5 | bağımsızlıkla 0,0762 / 0,0866 / 0,0969; toplamla 0,079 / 0,090 / 0,101 | hafif **eksik yuvarlama** → Ö-2 |
| 0,042 / 0,174 (Kart 11, §6.4) | 24/576 = 0,04167; 100/576 = 0,17361 | doğru (bağımsız düzgün varsayımıyla → Ö-5) |
| ulaşılabilir boyut α* = 5/100 | doğru | doğru |

Zayıf nokta (kayda, değişiklik istemiyor): ölçüt (ii) p_∩ = max ile çok gevşektir; iki null birlikte liberal olsa bile max'ın ortalaması 0,468'in üstünde kalabilir. Kesişimin liberalliğini fiilen
ölçen ölçüt (i)'dir. Kapı raporunda (ii) "tek null'dan zayıf" diye okunmalı.

## 5. Kartlar 10, 11, 5 (madde 4)
**Arapça bayt eşitliği** (`metin_taban.metin(s, a, "ana")`, yalnız 2:3, 33:35, 91:1–3 açıldı): Tur 2 bölümündeki 6 Arapça parçanın hepsi `metin()` çıktısının alt dizgisi;
91:1, 91:2, 91:3 tam eşit; 33:35 ilk dört token; 2:3 son token. Ham bayt (NFC yapılmamış; 91:1 / 91:3 / 33:35 NFC'de değişir) — D-7 kuralına uygun.
**Mealler** `notlar/okuma_metni.json` `meal` alanıyla eşit (91:1–3, 2:3; 33:35 kısaltılmış). Kaynak kartta yazılı.

| Kart | Seviye | (a)/(b)/(c) | Eğilim | Sade | Bulgular |
|---|---|---|---|---|---|
| 10 AÇIK-10 | 3 (doğru: null tanımı) | var, adlı | "sûre içi serbest", gerekçeli | var | (b) "'Sûre içi' lafzının daraltıcı yorumu", (c) "Lafza ek kısıt", (a) "md. 106a kartındaki lafız" → md. 106a lafzına göre **doğru etiketli**. Birim seçenek dışı → Z-4. "(b) … test körleşir" ölçülmedi → Ö-7. Matematikçi / denetçi satırı boş (aşağıda denetçi satırı). |
| 11 AÇIK-11 | 3 (doğru: md. 106a karar kuralına ek şart) | var | "iki p + aynı ya da katı P*" | var | **Z-1:** "(b) bunu kaçırabilir, (c) kaçırmaz" yanlış: kendi örneğindeki 14 ile 21 birbirinin katı değil, `kat_P(14, 21)` = False → (c) de kaçırabilir. **Z-2:** "Yanlış alarm üç seçenekte de ≤ 0,05" koşulsuz yazılmış; sınır yalnız iki karşılaştırmadan **en az biri** doğru sahte metin üretiyorsa geçerli (§6.4). Kartın kendi senaryosu tam olarak ikisinin birlikte yanılmasıdır; o durumda sınır yok, yalnız kapı sınar. 0,042 / 0,174 doğru, ama "bağımsız ve düzgün dağılan iki periyot" varsayımı kartta yok → Ö-5. "Güçte küçük kayıp" ölçülmedi → Ö-7. 33:35 meali Arapçadan uzun ("mü'min kadınlar" gösterilen dört tokende yok) → Ö-6. |
| 5 AÇIK-9 | 3 (doğru) | var | "md. 28g aynen" | var | md. 72i "(c) Hiçbiri", md. 72q "(b) Hayır, md. 28g aynen" ve "(a) İkisi de kalsın", md. 28g alıntısı KARARLAR'la **bayt eşit**. 2:3 "BBFFWN" md. 77a kaydıyla aynı. Etiket oranı ≈ 0,05–0,06 "kriptolog kestirimi, ölçülmedi" etiketli. Küçük kusur: Sade "noktasız yazımla yapılan kontrol ölçümü" yalnız K1'i anlatıyor, (b) K2 dişliyi de kapsıyor (geriye dönük not; karar verildi). |

**Önerilen denetçi satırları (yönetici kartlara ekler):**
- Kart 10 — "Denetçi: tercih yok. Şart: birim (rasm-2 token) kartta sabit öneri olarak açıkça yazılsın ve itiraz yolu gösterilsin (md. 106a notu). (b) ve (c) kapıyı ayetli dillere
  genişletir (maliyet ve yeni kapı koşulu)."
- Kart 11 — "Denetçi: tercih yok. (c) de katlar arasında kaçırabilir (14 / 21). Üç seçenekte de ≤ 0,05 sınırı, iki karşılaştırmadan biri doğruysa geçerlidir; ikisi birlikte yanılırsa
  koruma kapıdır."

## 6. md. 107 (denetim sürerken)
Kart 5, sürüm 2 denetimi bitmeden soruldu ve md. 107'ye yazıldı (2c90e9c0). Bu durum ön-kayıt §17'deki gitme şartını aşıyor; kayıtta açıkça yazılı ve kullanıcı sözüyle ("Devam edelim")
gerekçelendirilmiş. Karar kullanıcınındır; usul ihlali olarak değil, **kayıtlı bir istisna** olarak not edilir. Geriye dönük denetim: Kart 5 metni kullanıcıyı yanıltacak bir hata
içermiyor (alıntılar aynen, seviye doğru, eğilim ve matematikçi şartı yazılı). md. 107 kullanıcı sözü "(b) md. 28g aynen" kayıtta. Ön-kayıt henüz md. 107'yi işlemedi (§15, §17,
§8.2 "8. koşul … seçilirse") — sürüm 3'ün işi; bu raporda eksik sayılmadı.

## 7. Körlük ve Kur'an üzerinde yapılanlar (madde 5)
- Ön-kayıt §11.3 sürüm 2 maddeleri (14–16) yapılan işle tutarlı; §11.1 madde 13 ikinci null'un yalnız öz-sınama ve R = 1 duman koşusunda çalıştığını doğru beyan ediyor. Körlük etiketi
  "T3 için korunmuş" bu sürümle değişmez.
- **Öz-beyan çelişkisi (→ Ö-1):** §16.2 "yalnız özet satırı ekrana geldi …, ayrıntı p'ler açılmadı" diyor; betik her tekrarda `print(i, o, …)` ile ayrıntıyı (p_M 0,4, p_S 0,9)
  varsayılan olarak ekrana basıyor (benim koşumda göründü). Yalnız sentetik; körlüğe etkisi yok; ama beyan, çıktının süzüldüğünü göstermeden doğrulanamaz.
- **Bu denetimde Kur'an üzerinde yapılanlar:** `metin_taban.metin()` ile 2:3, 33:35, 91:1, 91:2, 91:3 metni (bayt eşitliği için); `okuma_metni.json`'dan aynı ayetlerin meali.
  `anahtar_denetim.py`, `turkce_denetim.py`, `boyut_denetim.py` (proje denetimleri). Hiçbir sıklık, otokorelasyon, periyot, entropi ya da p hesaplanmadı. Sentetik: öz-sınama,
  dört yeniden üretim koşusu, kaba kuvvet / NaN sınamaları. Sentetik ayrıntı p'lerini (D2, ρ = 0, B = 9) gördüm; Kur'an'a bilgi taşımaz.

## 8. Bulgular

**Zorunlu**
- **Z-1** `notlar/ONKAYIT_aile3_asama1.md` satır 721 (Kart 11): "(c) kaçırmaz" yanlış. Düzeltme: "(c) aynı periyodun katları arasındaki oynamanın bir kısmını yakalar (7 / 14, 7 / 21),
  ama iki kat birbirinin katı değilse (14 / 21) o da kaçırır."
- **Z-2** aynı satır: "Yanlış alarm üç seçenekte de ≤ 0,05" → "İki karşılaştırmadan en az biri doğru sahte metin üretiyorsa yanlış alarm üç seçenekte de ≤ 0,05; ikisi birlikte yanılırsa
  bu sınır yoktur, kapı (Kart 9) bunu yapay dillerde sınar." (§6.4 ile aynı koşul.)
- **Z-3** `betikler/aile3_t3.py` satır 104–113 (`S_simetrik`, `p_sira`) ve `karar_kesisim`: §7.3'teki "ss_P = 0 → koşulamadı" kuralı yok; NaN r = 0'a, karar True'ya döner.
  Düzeltme (sürüm 3, kapı koşusundan önce): `Am.std(0, ddof=1)` içinde 0 ya da sonuçta sonlu olmayan değer varsa istisna / "koşulamadı" dönüşü; kapıda bu tekrarlar ayrıca sayılır,
  red sayılmaz. Öz-sınamaya NaN durumu eklenir (benim gösterimim: boşluksuz 3 parça, sözcük null'u). Tek null (markov) yolunun bayt eşitliği korunmalı (NaN yokken davranış aynı).
- **Z-4** satır 697 (Kart 10) ve §6.3 satır 275–277: md. 106a notu birimi açık nokta sayıyor. Kart 10'a "Birim (sabit öneri; itiraz ederseniz ayrı kart): rasm-2 token. Seçenek dışı
  bırakılan: morfoloji segmenti (önek / sonek ayrı birim; gerekçe §6.3)" satırı eklensin (md. 106b'deki "sabit öneri, itiraz yok" emsali).
- **Z-5** Anahtar denetimi tabanı: `taranan` 83629 → 83648 (+19; 133cf7d3), BOZUK 258 aynı. Taban yenilensin (Seviye 1, temsilci) ya da sayım farkı gerekçesiyle kayda geçsin;
  bu yapılmadan "diff = 0" şartı tutmuyor.

**Önerilen**
- **Ö-1** §16.2 satır 670: "ayrıntı p'ler açılmadı" ya kaldırılsın ya da "betik ayrıntıyı ekrana basar; ekran çıktısı süzüldü / okunmadı (öz-beyan)" diye yazılsın.
- **Ö-2** §8.2 satır 396–397 ve Kart 9 satır 800: "≈ %7,5 / %8,5 / %9,5" → "≈ %7,6 / %8,7 / %9,7" (bağımsızlıkla; toplamla %7,9 / %9,0 / %10,1).
- **Ö-3** Tohum son bileşeni: `t3_test` parça indisini `j + 1` (eşiği geçen parçalar arasındaki sıra) kullanıyor; §6.2 / §6.3 Kur'an kipi için `s = sûre no 1..114` yazıyor.
  Sürüm 3'te Kur'an kipi sûre numarasını geçirsin ya da metin "parça sırası" diye düzeltilsin; `TohumKaydi` tekillik denetimi bunu kapsasın.
- **Ö-4** §6.3 satır 282: "md. 71d gereği ana akışta harfsiz token yoktur (atılır); kural sağlamlık içindir" cümlesi eklensin.
- **Ö-5** Kart 11 satır 722: "bağımsız ve 2–25'te düzgün dağılan iki periyot için" eklensin; null altında P* düzgün değildir (§6.1 basamağı küçük P'ye çeker), gerçek çakışma oranı farklı olabilir.
- **Ö-6** Kart 11 satır 714: Arapça dört token, meal altı öğe; ya Arapçaya وَٱلْمُؤْمِنَٰتِ eklensin (metin() alt dizgisi olarak) ya da meal "mü'min erkekler …" diye kısaltılsın.
- **Ö-7** Kart 10 (b) "test körleşir" ve Kart 11 "güçte küçük kayıp" → "(öngörü, ölçülmedi)".

## 9. Ekip masası için zayıf nokta (kart önerisi; yazmadım)
Kesişim–birleşim boyut sınırı "iki H0'dan biri doğru" varsayımına dayanır. Ön-kayıt §6.3 öngörüsü (sözcükler arası düzen ikisini birlikte yanıltır) tam bu varsayımın çöktüğü yerdir;
kapı yalnız D3b'de bunu sınar ve D3b'nin uyum mekanizması tek bir sözcük-çifti kuralıdır. Kapı geçse bile Arapçadaki tamlama / kalıp ifade bağımlılığının kesişimi liberal yapıp
yapmadığı bilinmez; bu, §10 "Sınırlar" (iii) ve (v) ile yazılı ama Kart 11'de kullanıcıya söylenmiyor (Z-2 bunu kapatır).
