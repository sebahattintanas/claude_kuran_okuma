# Denetim — Aile 3 Aşama 1 ön-kayıt taslağı sürüm 1 (kriptolog, b6bafff9)

**Denetçi**, Mercek Oturum 22 görevi, 2026-12-08. Denetlenen: `notlar/ONKAYIT_aile3_asama1.md` (sürüm 1, DONDURULMADI), `betikler/aile3_t3.py` sürüm 1
(0f9ae678…), `ciktilar/aile3/t3_v1_*.json` (4 dosya). Bağlam: önceki raporum `rapor_aile3_asama1_0.md` (D-1…D-13), matematikçi kartı 1 (M1–M10, Ek A–C),
KARARLAR md. 28g, 58b, 71c, 71e, 72i, 72q, 77a, 78, 83a. Denetim sırasında origin/main ilerledi (md. 92, matematikçi kartı 2, OTURUM_NO). `ONKAYIT_aile3_asama1.md` ve
`aile3_t3.py` b6bafff9'dan bu yana **değişmedi** (`git diff --stat`). Matematikçi kartı 2'yi okumadım. Yalnız commit başlığını gördüm, o da Y-4 hesabımdan sonraydı.

## SONUÇ: **KALIR** (küçük; hepsi belge metni, kod değil)

D-1…D-13'ün hepsi uygulanmış ve kanıtla doğrulandı. Betik, öz-sınama, yeniden üretim (bayt eşit), Kur'an kipinin kapalılığı ve örnek Arapça metinlerin ham bayt eşitliği temiz.
Kalma nedeni kullanıcıya gidecek kart metinlerinde üç düzeltme (Y-1 … Y-3) ve kapı ölçütünde iki sayı (Y-4). Hiçbiri tasarımı değiştirmiyor.
Hepsi diff ile doğrulanabilir belge düzeltmesi. **Kartların gidişi için §6'ya bakın.**

---

## 1. Otomatik denetimler

| Denetim | Sonuç |
|---|---|
| `cd tablolar && python ../betikler/turkce_denetim.py` | karşılıksız kök **0** ✓ |
| `PYTHONHASHSEED=0 anahtar_denetim.py` ↔ `anahtar_denetim_raporu_tohum0.txt` | diff ≠ 0. Neden önceki raporla aynı: taban 70 → 221 BOZUK, Q-34 kullanıcı kararı bekliyor. Aday taban `…_aday_0a6f88c.txt` ile tek fark taranan sayı (83.361 → 83.542, yeni dosyalar); **BOZUK 221, liste aynı**. Bu commit yeni BOZUK eklemiyor ✓ |
| `boyut_denetim.py` | çıkış 0 ✓ |

## 2. D-1 … D-13 uygulanmış mı (madde madde)

| No | Durum | Kanıt |
|---|---|---|
| D-1 | ✓ | §8.4 cümlesi: "≥ %10 (≈ 32 bin harf) … aynı periyotlu blok(lar)", "atlaması ≤ 10", "%5 ve atlama 11–25 bilgisiz". 0,1 × 322.604 = 32.260 ✓. §8.5 satırları (S1 %10 1,00/1,00; %5 0,525; S2 atlama 20 D1 0,25 / D2 0,675) `t14_guc.json` ile aynı. Kaynak: md. 78 taslağı **KARARLAR satır 1530 ile harfi harfine aynı** (Kart 3). Çelişki ayrı Seviye 3 kartta (AÇIK-8) söyleniyor ✓ |
| D-2 | ✓ | TUR3 §2.8 kuralı §2'de tırnakla, §10.1'de işlemsel okumasıyla yazılı. §7.2'de "payda ilk koşudan önce donar, §10.1 Aşama 2'yi betimlemeye çevirse bile küçülmez" var. Not Ö-5. |
| D-3 | ✓ (bir etiket tutarsızlığı, Y-3) | §2 ve Kart 2'de kayıt sözleri tırnakla verilmiş. md. 71c (satır 1346) ve md. 71e (satır 1354) ile aynı. 58b alıntısı (satır 1041) aynı. "58b'nin lafzına en yakın" gerekçesi açıkça geri çekilmiş. |
| D-4 | ✓ | V-3 paketten çıkmış; AÇIK-9 Seviye 3 tek kart (Kart 5). Not Y-2. |
| D-5 | ✓ | AÇIK-5'te "yalnız iskelet" yok. §3.2 K2 satırında "koşulur (md. 83a gereği)" yazılı. md. 83a sözü ("eski dişli biçim duyarlılık kolu") satır 1573–1574 ile aynı. |
| D-6 | ✓ | §7.2, §8.1 ve §8.3'te B_güç tek anlamlı: (a)/(c) 99, (b) 999; "tutucu kestirim" ifadesi var. (a)'da B = 99 → r ≤ 1 → p ≤ 0,02 ✓ |
| D-7 | ✓ | Belgedeki bütün ayet örnekleri (2:1, 2:3, 19:1, 33:35, 37:1–3, 55:13, 77:15, 108:1–3; satır 286–289, 463, 483, 524, 536) `metin_taban.metin(s, a, "ana")` çıktısının **ham bayt alt dizgisi**; NFC'ye düşen yok. Mealler `okuma_metni.json` `meal` ile aynı (9/9). |
| D-8 | ✓ | §8.1'de köken etiketi var. md. 78 satır 1528 "aranırken bulundu" ile aynı. |
| D-9 | ✓ (küçük eksik Ö-4) | §11.1 madde 8–11 eklenmiş; §9.1 "okurken fark edildi" etiketi; AÇIK-6 / Kart 7'de "örnek yok" gerekçesi; kart iki eksene inmiş. |
| D-10 | ✓ | `sure_sn` yalnız `<ad>.gunluk.json`'da. Bağımsız yeniden üretim §4'te: iki dosya **bayt eşit**. |
| D-11 | ✓ | §6.1 "bilinen sınır 2"; §8.2'de heterojen kol γ 0,15 / 0,3; Kart 7 (b)'nin artısı yazılı. |
| D-12 | ✓ | Belgede 0,07 kalıntısı yok (grep; tek eşleşme D3c sonek ağırlığı 0,07). B-3: 322.581 + 25 − 2 = 322.604 ✓. B-4: `S2_ELS_atlama` var (§3). B-6 tek tablo (§7.2). Kip adı `"iskelet"` (satır 98). |
| D-13 | ✓ | AÇIK-1/2 tek Seviye 3 kart. Birim "sabit öneri"; dışarıda bırakılan birimler ve gerekçeleri kartta yazılı. |

Değişiklik günlüğünün M1–M10 satırları da tek tek karşılaştırıldı. M3 (3)'ün uygulanmaması gerekçeli ve dürüst. M6'daki Clopper–Pearson değerleri yeniden hesaplandı: 170/200 → 0,8021; 169/200 → 0,7966 ✓.

## 3. Yeni içerik

### 3.1 AÇIK-7 (D_MIN) kartı — Kart 1
- **Seviye 3 doğru.** Değişiklik, md. 78'de kullanıcının onayladığı T3 tanımını değiştiriyor.
- **Çatal notu.** Alıntı matematikçi Ek B **madde 1** ile harfi harfine aynı ✓. Ama "Ek B, aynen" deniyor ve madde 2 (ilk D3 R = 30 koşusu durduruldu, yeniden başlatıldı) ile madde 3 (güç hücreleri D_MIN önerisinden sonra koşuldu) dışarıda kalmış. İkisi de çatal bilgisidir → Y-1.
- **Sayılar** matematikçi tablosuyla aynı ✓: D3 11/30 → 2/30 · 1/30; D3b 30/30 → 2/30 · 0/30; D1 S1 0,60 → 0,77 / 0,70; D1 S2 0,37 → 0,37 / 0,23.
  Eksik bir denge bilgisi var: D2'de yanlış alarm D_MIN = 21'de 0/30'dan 2/30'a çıkıyor (R = 30'da gürültü içinde). Kart yalnız iyileşen hücreleri veriyor → Y-1.
- **Eksik seçenek (asıl bulgu).** Kullanıcının md. 78'de onayladığı tanım (d ≥ 1, tek null) "kartta seçenek olmayan" diye dışarıda bırakılmış.
  Oysa aynı turdaki Kart 3 (AÇIK-8), md. 78 metnini değiştirirken "(b) aynen kalır" seçeneğini kanıtla çeliştiği hâlde gösteriyor. Kullanıcı kararını değiştiren bir Seviye 3 kartta
  "olduğu gibi kalsın" seçeneği görünür olmalı. Kart onu kendi bedeliyle ("kapıda D3 / D3b büyük olasılıkla düşer, size dönülür") sunabilir → Y-1.
- **D3c güvencesi** Ek B.4'ün lafzını karşılıyor. Kök 94 yeni; parametreler yazılı; olasılık toplamları önekte 1,00, sonekte 1,00 ✓; sonekler `mt_sentetik` sembolleriyle uyumlu.
  Bağımsızlık sınırlı: D3c aynı üreteçten ve aynı 13 kalıptan geliyor; yalnız ağırlıklar ve parametreler değişiyor. D3c'nin "sonuç görülmeden" yazıldığı öz-beyan, ama depoda D3c kodu ya da çıktısı yok (`git grep`) → Ö-6.
- **Denetçi görüşü (Kart 1'e yazılabilir).** (a) ile (b) arasında tercih bildirmiyorum. Şartlarım:
  - Sürüm 0 tanımı görünür bir seçenek olmalı (Y-1).
  - D_MIN değeri kapıdan önce sabit olarak donmalı. Kapıdan sonra değişirse bu bir sapmadır (§14'te zaten yazılı ✓).
  - Kapı bağlayıcıdır (§8.2: düşerse kullanıcıya dönülür; yeni tohum yasak ✓).

### 3.2 M7'den iki fark (§8.2)
- **(1) D3c eklenmesi:** gerekçe tutarlı (matematikçinin kendi Ek B.4 şartı).
- **(2) %99 binom üst sınırı:** çoklu koşul gerekçesi aritmetik olarak doğru: 1 − 0,95⁷ = 0,302 ve 1 − 0,99⁷ = 0,068 ("≈ %6"; kesikli binomda gerçek değer ≤ %5,8).
  Eşikler doğru: α = 0,025 → ≤ 21; α = 0,00556 → ≤ 7; α = 0,05 → ≤ 37. "Gerçek boyut 2α iken geçme 0,24" de doğru (0,241).
  "(i) zaten dişsiz, asıl ölçüt (ii)" itirafı tutarlı. **İki sayı hatası** → Y-4:
  - (a) **Ölçüt (i) nominal α ile kurulmuş, ulaşılabilir boyutla değil.** B_güç = 99 ve q = 40'ta karar r ≤ 1, yani gerçek boyut 2/100 = 0,02. Doğru karşılaştırma binom(500; 0,02) %99 → **≤ 18**, 21 değil.
    21 ile %25 liberal bir test de kapıdan geçer. Aynı düzeltme (b) için de geçerli: B = 999'da q = 180 → r ≤ 4 → boyut 0,005.
  - (b) **Ölçüt (ii)'de "her koşulda şansla düşme ≈ %0,6" yanlış.** B = 99'da p = (r+1)/100 olduğundan null altında E[p] = 0,505, 0,5 değil. Doğru kalibre bir testte düşme olasılığı ≈ **%0,2**.
    Eşik tutucu yönde kayıyor, zararı yok, ama sayı düzeltilmeli. Daha temiz biçim: eşik = (B+2)/(2(B+1)) − 2,5·SS/√R0.
- Ölçüt (iii): 4/√500 = 0,179 ✓. "Üç ölçüt birlikte ≈ %10 (kabaca)" tutarlı.
- Kart 9'daki "matematikçi bu farkları henüz görmedi" notu dürüst ✓.

### 3.3 `S2_ELS_atlama` (tanım ↔ kod)
- Kod (`gom_atlama`) §8.3 tanımıyla uyumlu: k = round(ρN) (en az 1), pencere (k−1)·a + 1, başlangıç düzgün rastgele, ρ·a > 1 hatası.
  Bağımsız sınama: −1 ile doldurulmuş 20.000'lik dizide k = **400**, aralık kümesi **{50}** ✓. Tohumda şema no 5 (`len(SEMALAR) + 1`) ve atlama ayrı bileşen ✓.
- Ö-1: öz-sınama "tam 50" iddiasını yalnız "≤ 400 ve 50'nin katı" olarak sınıyor. Sıfır dolgusu, 0 ile değiştirilen konumları görmüyor. İddia doğru (ben sınadım), sınama zayıf.
- Ö-3: §8.3'teki a = 20 × ρ 0,05 ve a = 50 × ρ 0,02 hücrelerinde ρ·a = 1, yani pencere bütün metin. a = 20 × 0,05 hücresi Aşama 0 `S2_ELS_aralik` ρ = 0,05 ile aynı dağılımdadır ve bağımsız bir doğrulama gibi okunmamalı.
  Yeni bilgi yalnız ρ·a < 1 hücrelerinde (a = 20 × 0,01, a = 50 × 0,01).

### 3.4 `t3_A_dmin` ve `--dmin` zorunluluğu
- `t3_A_dmin(c, 1)` ≡ T14 `t3_A` (öz-sınama fark 0,0). Matematikçinin `mt_sentetik.t3_A_dmin`'i ile bağımsız karşılaştırma: 300 rastgele c × D_MIN {1, 2, 5, 12, 21, 25, 40}, en büyük fark **0** ✓.
- `--dmin` olmadan `--sentetik` duruyor ✓ (koşuldu). Betikte varsayılan yok; `D_MIN = None` sabiti Kur'an kipine bırakılmış ✓.
- Ö-2: değer denetimi yok. `--dmin 0` sessizce 1 gibi çalışıyor (`max(1, dmin)`); ≥ 100 ValueError veriyor. Kur'an kipinde 1 ≤ D_MIN ≤ 25 assert'i önerilir.
  (§5.1'deki "D_MIN ≤ 25 olduğu sürece tanımlı" ifadesi doğru ve tutucu; gerçek sınır 99.)

### 3.5 `karar(r, B, q)`
- q·(r+1) ≤ B+1. §7.2'nin bütün satırları doğru: q 40 / B 999 → r ≤ 24; B 99 → r ≤ 1; q 180 / B 999 → r ≤ 4; q 20 / B 999 → r ≤ 49; B 99 → r ≤ 4. Öz-sınama örnekleri doğru.
- Ö-2: (B+1) < q iken red yapısal olarak imkânsız. `t3_v1_duman_atlama20` (B = 9, q = 20) böyle bir koşu: "0/2 red" sonucu şanstan değil tanımdan geliyor. §16.2'de "bilgi taşımaz" denmiş; nedeni de yazılmalı. Betikte uyarı önerilir.

## 4. Kur'an kipi, `veri/`, öz-sınama, yeniden üretim

- `--kuran`: **koşuldu**, veri okunmadan "DURDU: Kur'an kipi kapalı (… D_MIN seçilmedi …)". `kuran_parcalari()` NotImplementedError veriyor ✓.
- Audit hook ile (`--oz-sinama`, `--kuran`, `--dmin`'siz `--sentetik`): `veri/` altında açılan dosya **yok**. Açılanlar yalnız `aile3_t3.py`, `aile3_t14_guc.py` ve onun .pyc'si.
  `open(` yalnız çıktı yazımında ✓.
- `PYTHONHASHSEED=0 python3 -B betikler/aile3_t3.py --oz-sinama`: bütün alanlar doğru (c_havuzlu ≡ otokor, t3_A farkı 0, dmin1 farkı 0, D_MIN 12 / 21 tanımlı, atlama denetimi doğru, B 19 karar ≡ T14, sınır aşan çift farkı 0, 8 karar örneği doğru).
- **Yeniden üretim** (betik kopyası `/tmp` altında, çıktı depo dışında; aynı komutlar):
  - `--sentetik --dmin 1 --dil D2 --sema S1_VIG_blok --oran 0.10 --R 20 --B 19` → SHA **a07e33cf…** = kayıtlı `t3_v1_tekrar_D2_S1_10.json`, `cmp` **bayt eşit** ✓.
    Sürüm 0 dosyası (83837775…) ile ayrıntılar (S0, r, p, P*, parça, harf, B) 20/20 aynı ✓.
  - `--dmin 21 --sema S2_ELS_atlama --atlama 20 --oran 0.05 --R 2 --B 9` → SHA **403ea22a…** = kayıtlı, bayt eşit ✓.
  - `.gunluk.json` dosyaları farklı (71 / 8 sn) ve SHA'ya girmiyor. D-10 amacına ulaştı.

## 5. Kart metinleri (§17)

| Kart | Seviye | (a)/(b)/(c) | Eğilim | Sade | Örnek / gerekçe | Bulgu |
|---|---|---|---|---|---|---|
| 1 AÇIK-7 | 3 ✓ | var; status quo **yok** | ✓ | ✓ | 33:35 ham bayt ✓, meal ✓ | **Y-1** |
| 2 AÇIK-1/2 | 3 ✓ | ✓ | ✓ | ✓ | 108:1–3 ham bayt ✓, meal ✓; "10 kısa sûre, %0,2" ✓ | **Y-3** |
| 3 AÇIK-8 | 3 ✓ | ✓ | ✓ | ✓ | örnek yok, gerekçeli ✓; md. 78 alıntısı aynı ✓ | — |
| 4 AÇIK-3 | 3 ✓ | ✓ | ✓ | ✓ | örnek yok, gerekçeli ✓ | — |
| 5 AÇIK-9 | 3 ✓ | ✓ | ✓ | ✓ | 2:3 ham bayt ✓; "BBFFWN" md. 77a (satır 1523) ✓ | **Y-2** |
| 6 AÇIK-4 | 2 ✓ | ✓ | ✓ | ✓ | 55:13, 37:1–2 ham bayt ✓ | — |
| 7 AÇIK-6 | 2 ✓ | ✓ | ✓ | ✓ | örnek yok, gerekçeli ✓ | — |
| 8 AÇIK-5 | 2 ✓ | yalnız (a)/(b) (ikili soru; (c) D-5 ile kalktı) | ✓ | ✓ | örnek yok, gerekçeli ✓ | — |
| 9 V paketi | 2 toplu ✓ | toplu | ✓ | ✓ | örnek yok ✓ | Y-4 (V-1 içeriği) |

- **Kota:** 3 tur × 3 kart ✓. Kart 9'daki "ek bilgi sorusu" karar kartı değil, kotaya girmiyor (kabul).
- **Bağımlılık sırası** (Kart 1, Kart 6 ve 7'den önce) ✓.
- **Kart 5 kullanıcı sözü eksik (Y-2):** md. 72q'da kullanıcının iki sözü var: önce **"(b) Hayır, md. 28g aynen"**, sonra çelişki notu üzerine **"(a) İkisi de kalsın"** (KARARLAR satır 1437–1442).
  Kart yalnız ikincisini aktarıyor ve (a) seçeneğini "K-3 emsali" diye adlandırıyor. Oysa kullanıcının ilk sözü (b)'nin lafzına ("md. 28g aynen") daha yakın. Emsal iki yönlü; iki söz de tırnakla verilmeli.
- **Kart 2 etiket tutarsızlığı (Y-3):**
  - Günlük D-3 "Eğilim **(b)**'den α harcamaya döndü" diyor (sürüm 0 etiketi); Kart 2 "Sürüm 0'da **(c)** idi" diyor (sürüm 1 etiketi). Aynı seçenek iki ayrı harfle anılıyor.
  - "Matematikçi: (a), ikinci tercih (b)" yeni etiketlerle doğru, ama matematikçi kartında aynı seçenekler **(c)** ve **(a)**.
  - Kullanıcı iki belgeyi yan yana okursa karışır. Seçenekleri harfle değil adıyla anın ("sürüm 0'daki 'her aşama ayrı aile'"; "matematikçi kartında (c) α harcama").
- KARARLAR atıfları (28g satır 188–191, 58b, 71c, 71e, 72i, 72q, 77a, 78, 83a) içerik olarak doğru. "Kayıt sözleri" ifadesi doğru seçilmiş: md. 71e'deki "Aile 3 içinde" kullanıcının değil kaydın sözü.

## 6. Körlük beyanı (§11)

Güncel ✓. Sürüm 1 maddeleri 7–10 eklenmiş; D-9'daki dört eksik yazılı. Küçük eksik → Ö-4:
- `ritim_kod` yalnız `kuran_veri.json`'da değil, `turetilmis_md83.json` `_meta.alanlar_ayet` listesinde de var.
- Aynı listede `ebced` ve `mod19` alan adları var. Kriptolog anahtar yapısını okuduysa bu adları da görmüştür. T3'e bilgi taşımaz, ama "görülen alan adları" listesi eksiksiz olmalı.

Bu denetimde yalnız alan **adlarını** okudum, değer okumadım.

## 7. Düzeltme listesi

**Zorunlu (belge metni; diff ile doğrulanabilir):**
1. **Y-1 (§17 Kart 1, satır 466–477):**
   - Sürüm 0 / md. 78 tanımı (d ≥ 1, tek null) görünür bir seçenek olsun (ör. (d) "aynen kalır", bedeliyle). Kart 3'teki (b) ile aynı usul.
   - Çatal notuna Ek B madde 2 ve 3 eklensin ya da "Ek B madde 1, aynen; madde 2–3 §11.1 / §16'da" diye kaynak gösterilsin.
   - Sayı satırına "D2 yanlış alarm 0/30 → 2/30 (D_MIN 21; R = 30 gürültüsü içinde)" eklensin.
   - Denetçi satırı §3.1'deki görüşle değişsin.
2. **Y-2 (§17 Kart 5, satır 525–527):** md. 72q'daki iki kullanıcı sözü de tırnakla verilsin ("(b) Hayır, md. 28g aynen" ve "(a) İkisi de kalsın"). (a) seçeneğinin adı "md. 72i + 72q (a) uygulaması" olsun.
3. **Y-3 (günlük satır 13, Kart 2 satır 492):** Seçenekler sürüm 0 ve matematikçi kartı etiketleriyle değil adlarıyla anılsın.
4. **Y-4 (§8.2 satır 235 ve 240; Kart 9 V-1):**
   - (i)'nin eşiği ulaşılabilir boyuttan hesaplansın: (a) B_güç 99 → binom(500; 0,02) %99 = **≤ 18**; (b) B 999 → binom(500; 0,005); (c) değişmez (0,05 ulaşılabilir) ≤ 37.
   - (ii)'deki "≈ %0,6" ≈ %0,2 olsun; ya da eşik E[p] = (B+2)/(2(B+1)) ile yazılsın.

**Önerilen (sürüm 2'de):**
5. **Ö-1:** öz-sınamada atlama denetimini −1 dolgusu ile kesinleştirin: sayı = k ve aralık = a.
6. **Ö-2:** `--dmin` için 1 ≤ D_MIN ≤ 25 assert'i; (B+1) < q iken uyarı; §16.2 atlama20 satırına "B = 9, q = 20: red tanım gereği imkânsız".
7. **Ö-3:** §8.3'teki ρ·a = 1 hücrelerinin `S2_ELS_aralik` ile eşdeğer olduğu yazılsın ya da bu hücreler ρ·a < 1 hücreleriyle değiştirilsin.
8. **Ö-4:** §11.1 madde 8'e `turetilmis_md83` `ritim_kod`, `ebced` ve `mod19` alan adları eklensin.
9. **Ö-5:** §10.1'deki işlemsel okuma ("profil … ayrılmıyor" ⇔ ana hüküm "desteklenmedi"; "doğal dil sahte metinleri" ⇔ öz-vekil Markov-2) "kriptolog yorumu" diye etiketlensin. TUR3 kuralının lafzı yalnız tırnak içindeki kısımdır.
10. **Ö-6:** §8.2'ye sınır cümlesi: D3c, D3 ile aynı üreteç ve aynı 13 kalıp ailesindendir. Bağımsızlığı ağırlık ve parametre düzeyindedir.

## 8. Kartlar kullanıcıya gidebilir mi

- **Tur 1 (Kart 1–3):** Y-1 ve Y-3 düzeltilince gidebilir. Kart 3 zaten temiz. Düzeltme yalnız metin. Yeni bir denetim turu gerekmez: yönetici diff'i bu listeyle karşılaştırır,
  temsilci Seviye 1 olarak kaydeder (md. 58c "diff ile doğrulanmış belge düzeltmesi"). Y-1 düzelmeden Kart 1 **gitmemeli**, çünkü Seviye 3 kartta kullanıcının kendi onayladığı tanım seçenek olarak görünmüyor.
- **Tur 2 (Kart 4–6):** Y-2 düzeltilmeden Kart 5 gitmemeli. Kart 4 ve 6 temiz.
- **Tur 3 (Kart 7–9):** Y-4 düzeltilmeden Kart 9 (V-1) gitmemeli. Kart 7 ve 8 temiz.
- Önerilenler (Ö-1 … Ö-6) kartları bekletmez.

## 9. Ekip masası notu (yazılmadı; yöneticiye)

- **Gizli çatallanma:** Sürüm 1'in denemeleri (§16.2) tek commit'te. "Betik değişiklikleri denemelerden önce yazıldı" ve "D3c sonuç görülmeden" iddiaları öz-beyan.
  Depoda D3c kodu ya da çıktısı yok, iddiayla tutarlı. Kapı koşusu D3c'yi ilk kez çalıştıracak. Kapı öncesi D3c tanımının SHA'sı bu belgede (b6bafff9) donmuş sayılmalı.
- **Bu ölçü neyi kaçırır:** D_MIN, biçimbilim izini kısa gecikmelerde kesiyor. Ama gerçek Arapçada uzun erimli yapılar (idâfe zinciri, i'râb sonu uyumu, fâsıla döngüsü 20–60 harf) D_MIN = 21'in ötesine taşabilir.
  Kapının sentetik dilleri bunu ancak tasarlandığı kadar sınar. "Kapıdan geçti" sonucu, "Arapçanın uzun erimli yapısı T3'ü yanıltmaz" demek değildir. §8.2'deki sınır cümlesi bunu kapsıyor; sonuç raporunda vurgulanmalı.

## 10. Bu denetimde Kur'an üzerinde yapılanlar

- 12 örnek ayetin `metin_taban.metin()` çıktısıyla bayt karşılaştırması ve 9 mealin `okuma_metni.json` ile karşılaştırması.
- `turetilmis_md83.json` alan **adları** (`_meta.alanlar_ayet`); değer okunmadı.
- KARARLAR maddelerinin metni.

Hiçbir harf sıklığı, otokorelasyon, periyot, entropi, Markov modeli ya da p değeri hesaplanmadı veya görülmedi. Bütün koşular sentetik.
