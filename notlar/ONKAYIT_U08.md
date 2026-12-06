# Ön-kayıt — T2 U08 ailesi: fâsıla sınıfı dizisi (adaylar 7, 114, 427, 466, 509, 1018, 1042)

## §0 Durum

**Durum:** TASLAK, sürüm 0 (2026-12-06 gece). DONDURULMADI. Ölçüm yapılmadı; betik yazılmadı. Sıra (md. 66, son bent):
bu metin → bağımsız denetçi → §11 açık noktalarının kullanıcı kararları → dondurma (Seviye 3) → tek koşu (Seviye 3).
**Etiket:** T2 aday havuzu toplu testi (md. 56b); her aday global paydaya (1040) zaten sayılıdır, bu ön-kayıt paydayı değiştirmez.
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 27(13) · 29(2) [= 29e(2)] · 29(f) · 56a–h · 57(1)–(3) · 65 · 66a, b, d, e, f, g, h.
md. 66c bu taslağın yazarı tarafından içerik olarak KULLANILMADI (bkz. §6.0 ve aşağıdaki körlük notu).
**Girdi belgeleri (yalnız belge; veri açılmadı):** `tablolar/t2_tur/kume/U.json` (U08) · `tablolar/t2_triyaj.json` (7, 114, 427, 466,
509, 1018 uyum taslakları) · `tablolar/t2_t3_ekleri.json` (1042) · `bulgular/aday_bulgular.json` (yedi adayın keşif kayıtları; ayrıca 413) ·
`betikler/defter.py` (yalnız `kafiye()` tanımı ve çağrı yeri, satır 51–60, 79–81, 100).
**Öncelik kuralı:** Karar defteri, triyaj taslağından ve aday kaydından önce gelir. Taslakla karar çeliştiğinde karar uygulanır;
fark ilgili bölümde "taslaktan fark" diye yazılır. Kararda tanımı olmayan her nokta §11'e soru olarak gider; bu metinde
§11'e bağlanan yerler **[AÇIK-n]** ile işaretlidir ve o hâliyle dondurulamaz.

**Körlük notu (taslak yazarı, 2026-12-06).** Taslak yazarı (matematikçi ajanı) KARARLAR md. 65–66'yı tek bir satır aralığı
komutuyla ekrana basarken md. 66(c) bendini de istemeden görüntüledi (talimat bu bendi okumamaktı). Bu bendin içeriği bu taslağın
hiçbir tanımında, eşiğinde ya da §11 eğiliminde kullanılmadı; 509 bölümündeki her tanım md. 66b, d, g, h ve uyum taslağından aynen
aktarıldı. Olay yöneticiye bildirildi; 509'un körlük notu (md. 66c) yönetici tarafından §6.0'a eklenecek. Öteki altı adayın
istatistikleri yazar tarafından hesaplanmadı; hiçbir veri dosyası açılmadı.

---

## §1 Ortak tanımlar (yedi adayın hepsinde geçerli; adaya özel fark ilgili bölümde)

### 1.1 Fâsıla sınıfı (md. 57(1), md. 65)
- **Ham sınıf** = `betikler/defter.py` `kafiye(w)`; `w` = ayetin `ar_saf` metnindeki son Arapça harfli kelime (satır 79–81).
  `kafiye()`: önce U+064B–U+0652, U+0670, U+06DD, U+06D6–U+06ED silinir; sonra -ين / -ون ya da son harf ن / م → **N**; ة / ه → **H**;
  ا / ى → **A**; ر → **R**; öteki her son harf kendi adıyla ayrı sınıf. Kaynak `kafiye()`'dir; U.json'daki "kuran_veri.json fasila_tipi"
  kaynağı yanlıştır (o alan vakıf türü; md. 57(1) düzeltmesi).
- **Ana kol sınıfı (md. 65):** `kafiye()` + U+0653 (medde "ٓ") silme. Yeni alan / yeni tablo olarak üretilir; `defter.py`,
  `ciktilar/defter.json` ve okuma kayıtları DEĞİŞMEZ. Tablo adı ve betik adı: **[AÇIK-16]**.
- **Mukattaa dışlaması (md. 65):** şu 19 ayet ana kolda dışlanır (kapalı liste): 2:1, 3:1, 7:1, 19:1, 26:1, 28:1, 29:1, 30:1, 31:1,
  32:1, 36:1, 40:1, 41:1, 42:1, 43:1, 44:1, 45:1, 46:1, 42:2. Dışlama noktasında dizi bitişik kabul edilir (md. 66h; 509 için
  açık, öteki adaylara genişletilmesi **[AÇIK-15]**). Listede olmayan tek-ayetlik mukattaa 20:1 (طه) için **[AÇIK-1]**.
- **Duyarlılık kolu "ham":** md. 57(1) tanımı — `kafiye()` aynen (U+0653 silinmez, "ٓ" kendi sınıfıdır). Bu kolda mukattaa
  ayetlerinin içeride olduğu okuması **[AÇIK-2]**.
- **Duyarlılık kolu "ن/م ayrı":** ana kol sınıfı + N sınıfı ikiye bölünür: son harf ن (‑ين / ‑ون dahil) ve م.
- P0 'harf' (besmele) borcu `kafiye()`'yi etkilemez (md. 65; son kelimeye bakar).
- Ana kol sınıf tablosu üretildikten sonra, sınıf dağılımına bakmadan yalnız son-kelime son-karakter envanteri denetçiye
  verilir (silinmeyen başka işaret kalıp kalmadığı): **[AÇIK-17]**.

### 1.2 Dizi biçimi
- Birim: sûre içi ayet dizisi `c_1 … c_n` (mushaf ayet sırası; ana kolda mukattaa çıkarılmış, bitişik). `n` = dizideki ayet sayısı.
- **Koşu** = aynı sınıftan ayetlerin maksimal bitişik dizisi. **Baskın sınıf** = dizide en çok ayet taşıyan sınıf (eşitlik
  **[AÇIK-12]**).
- Hangi sûrelerin her adayda "uygun" sayıldığı adaya özel alt sınırlarla belirlenir (md. 65 son bent); alt sınır her kolda o kolun
  sınıf tanımıyla ve o kolun dizisiyle yeniden uygulanır (md. 66h ilkesi; 509 dışı adaylara genişletme **[AÇIK-15]**).

### 1.3 Keşif sûresi ilkesi (md. 66a; 66d, 66e, 66f'de uygulandı)
Hipotezi doğuran gözlemlerin bulunduğu sûre ana kolda dışarıda; aynı test sûre içeride bir duyarlılık kolu olarak koşulur; ikisi
ayrı raporlanır. Gerekçe cümlesi (ön-kayda aynen): "hipotezi doğuran gözlemler". Uygulanan: 7 (2, 69, 70, 74), 509 (24), 114 (8),
1018 (35). Uygulanmadı / tanımsız: 427 ve 466 **[AÇIK-5]**, 1042 **[AÇIK-9]**.

### 1.4 Null ailesi (md. 57(3))
- **Sûre içi** (114, 509, 1042): ana null **çift koruyan karıştırma** (Altschul–Erickson; sınıf sayıları + birinci derece
  geçiş sayıları korunur). Duyarlılık: bağımsız permütasyon (sınıf sayıları korunur). Bilinen özellik (md. 66g'de 509 için yazıldı,
  burada aileye genelleştirilir): çift koruyan karıştırma ilk ve son sembolü, bitişik aynı-sınıf çift sayısını ve koşu sayısını
  sabit tutar; bu nicelikler ana null altında test edilemez.
- **1018:** ana null **döngüsel kaydırma** (kaydırma miktarı 0 … n−1 arasında düzgün); duyarlılık çift koruyan karıştırma
  (son sembol sabit kaldığı için bu kolun anlamı **[AÇIK-11]**).
- **Sûreler arası** (7, 427, 466): **sûre etiketi permütasyonu**, korpus düzeyi istatistik. Tek sûre artıkları (427: 20, 21, 23;
  466: 23) ÖNCEDEN "betimleme; global eşiğe ulaşılamaz (en küçük p ≈ 1/114)" olarak raporlanır (md. 57(3)).
  427 ve 466'nın korpus istatistiği tanımsız **[AÇIK-3]**, **[AÇIK-6]**.

### 1.5 Permütasyon sayısı, tohum, ortam
- Her test × kol için **420.000** çekim (md. 57(3); md. 27(13) kuralı: ulaşılabilir en küçük p = 1/420.001 ≈ 0,00000238 ≤ eşik/20
  = 0,00000240).
- p = (#{null istatistiği hipotez yönünde gözlenene eşit ya da daha uç} + 1) / (420.000 + 1) (md. 29(f)); eşitlik 1e-9 göreli
  toleransla. İki yönlü p (gerektiğinde) = min(1, 2·min(p_alt, p_üst)) (md. 29(f)).
- Tohum: 509 için `numpy.random.default_rng([509, sûre_no, kol])` (md. 66h). Öteki altı aday ve sûreler arası testler için şema
  tanımsız; öneri `default_rng([aday_no, sûre_no, kol])`, sûreler arası `sûre_no = 0`; kol numaralandırma tablosu **[AÇIK-14]**.
- `PYTHONHASHSEED=0` (md. 66h). Ortak null'lu birleştirmede r. tur = her sûrenin r. çekimi (md. 66h).

### 1.6 Eşik ve payda
- Global payda **1040**, eşik **0,05 / 1040 = 0,0000481** (md. 29e(2); md. 56b). Yedi aday paydada zaten sayılıdır; paydaya ek
  yapılmaz, payda küçültülmez.
- **Her aday paydaya tek p ile girer**: yalnız o adayın ANA KOLunun tek korpus p'si (md. 66h; aileye genelleştirme). İki istatistikli
  ya da sûre başına p üreten adaylarda tek p'ye indirme kuralı adaya özel bölümde; tanımsız olanlar **[AÇIK-4]**, **[AÇIK-7]**,
  **[AÇIK-8]**, **[AÇIK-10]**.
- Hüküm dili (md. 29c'nin T2'ye uygulanışı **[AÇIK-18]**): global eşiği geçen ana kol → "desteklendi"; geçmeyen → "desteklenmedi".
  "Anlamlı" kelimesi tek başına kullanılmaz; her ana sonuçta etki büyüklüğü + güven aralığı + p birlikte verilir (tanım **[AÇIK-13]**).

### 1.7 Betimleme / duyarlılık / ana ayrımı
- **Ana kol:** paydaya giren tek p.
- **Duyarlılık kolu:** aynı test, tek etken değiştirilerek (md. 27(14c): kollar tek etkenlidir, çaprazlanmaz). Hükmü değiştirmez;
  "kırılgan" etiketinin (md. 27(14b), 28g) U08'de uygulanıp uygulanmayacağı **[AÇIK-18]**.
- **Betimleme:** payda dışı, hüküm taşımaz; p verilebilir ama "betimleme" etiketiyle. md. 66h 509'da sûre-başı p'leri, kolları ve
  keşif sûresini açıkça betimleme sayar; md. 66e (114 pencere kolları) ve 66f (1018 k ≥ 5, azınlık) de betimlemedir.
- Analiz dışı bırakılan her ayet / sûre etiketiyle `tablolar/elenenler.json`'a (ya da U08'e özgü ayrı dosyaya) yazılır, silinmez
  (md. 27 genel kural).

### 1.8 Aile içi bağımlılık uyarısı (koşudan önce yazılır)
7, 427 ve 466 aynı korpus niceliğinin (sûre uzunluğu ↔ sınıf çeşitliliği / saflık ilişkisi) farklı yüzleridir; 7 negatif ilişki
(uzun → daha az saf), 466 "uzun tek-sınıflı sûre beklenenden fazla" (uzun → daha saf yönünde fazla), 427 iki yönlü bekler. Bu üç p
bağımsız kanıt sayılmaz; 7 ile 466'nın yönleri ters olabilir (**[AÇIK-6]**). Benzer şekilde 114, 509 ve 1042 aynı sûre içi dizileri
kullanır. Raporda yazılır.

---

## §2 Aday 7 — fâsıla-menteşesi saflığı sûre uzunluğuyla ters orantılı

- **Söyleniş (dar):** Sûre içi karıştırma beklentisine göre düzeltilmiş ardışık sınıf paylaşımı (saflık fazlası) sûre uzunluğu
  arttıkça azalır.
- **Keşif:** `aday_bulgular.json` no 7: 69 51/52, 70 38/44, 74 54/56 (5 blok), 2 246/286 tek sınıf — blok yapısı yok.
- **Birim ve kapsam:** sûre. Ana kol **110 sûre** (2, 69, 70, 74 dışarıda; md. 66a, gerekçe "hipotezi doğuran gözlemler").
- **Ölçü (md. 57(2)–(3)):** her sûre için
  - gözlenen saflık `P_s = #{i : c_i = c_{i+1}} / (n − 1)`;
  - sûre içi permütasyon beklentisi `E_s` [tam formül **[AÇIK-19]**; önerilen: sınıf sayıları sabit, düzgün permütasyon altında
    kesin beklenti `E_s = Σ_c n_c (n_c − 1) / (n (n − 1))`];
  - `D_s = P_s − E_s`.
  - İstatistik: `ρ = Spearman(D_s, n_s)`; eşitliklerde ortalama sıra. `n_s` = mukattaa çıkarılmış dizideki ayet sayısı **[AÇIK-15]**.
- **Null:** sûre etiketi permütasyonu — `n_s` değerleri sûreler arasında karıştırılır, `D_s` sabit (md. 57(3)).
- **Yön:** tek yönlü, ρ < 0 (md. 57(3) / taslak). p = (#{ρ* ≤ ρ} + 1) / (420.001).
- **Ana kol:** 110 sûre, ana sınıf (§1.1).
- **Duyarlılık kolları (tek etkenli):** (D1) 114 sûre (md. 66a(c)); (D2) ham `kafiye()`; (D3) ن/م ayrı; (D4) yalnız n ≥ 10 sûre
  (md. 65 son bent; okuma **[AÇIK-20]**).
- **Betimleme:** her sûrenin `P_s`, `E_s`, `D_s`, `n_s` tablosu; 69, 70, 74, 2'nin sıradaki yeri.
- **Dışlananlar:** 2, 69, 70, 74 (ana kol); 19 mukattaa ayeti.
- **Alt sınır:** ana kolda md. 65 genel kısa sûre eşiği yok; D4'te n ≥ 10.
- **Taslaktan fark:** triyaj taslağındaki "fasila_tipi" → `kafiye()` sınıfı (md. 57(2) notu); "blok içi baskın sınıf payı"
  seçeneği düşer (md. 57(2): ardışık paylaşım oranı).
- **Bilinen sınır (raporda):** tek sınıflı sûrede `P_s = E_s = 1`, `D_s = 0`; uzun tek sınıflı sûreler ölçüde "fazlasız" görünür.
- **Raporlanacaklar:** ρ, p (tek yönlü; iki yönlü yanında), etki büyüklüğü ve GA (**[AÇIK-13]**), kol sonuçları, sûre tablosu,
  dışlanan sayısı.

## §3 Aday 114 — çeşitli pencerenin ardından uzun homojen koşu

- **Söyleniş:** Yüksek çeşitlilikli 6-ayetlik pencereyi (≥ 5 farklı sınıf) izleyen ilk homojen koşu, sûre içi null'a göre beklenenden uzundur.
- **Keşif:** 8:47–52 ط ب N ق د ب (kayıt "altı farklı" diyor; 5 farklı sınıf — md. 66e), ardından 8:53–60 N × 8.
- **Birim ve kapsam:** sûre içi dizi; ana kol sûre 8 dışarıda (md. 66e(a) ↔ 66a ilkesi).
- **Ölçü (md. 66e):** pencere 6 ayet, eşik ≥ 5 sınıf (gözlemden alındığı gibi sabit); istatistik = ardından gelen ilk homojen
  koşunun uzunluğu (ayet). Açık tanımlar: "ardından gelen ilk homojen koşu" (pencere bitiminden sonraki ilk ayetle başlayan maksimal
  koşu mu, uzunluğu ≥ 2 olan ilk koşu mu), sûrede birden çok uygun pencere varsa sûre değeri (en büyük mü, ilk mi, ortalama mı),
  hiç uygun pencere yoksa sûre değeri — **[AÇIK-7]**.
- **Null:** ana çift koruyan karıştırma, duyarlılık bağımsız permütasyon (md. 57(3)).
- **Yön:** tek yönlü, uzun (md. 66e(a)).
- **Sûreler arası birleştirme → tek p:** tanımsız **[AÇIK-8]**.
- **Ana kol:** ana sınıf; sûre 8 dışarıda; uygun sûreler: n ≥ 7 (md. 65) [≥ 5 sınıf koşulu **[AÇIK-7]**].
- **Duyarlılık kolları:** (D1) sûre 8 içeride; (D2) bağımsız permütasyon; (D3) ham `kafiye()`; (D4) ن/م ayrı.
- **Betimleme (md. 66e(b); Bonferroni ailesine girmez):** pencere 5 ayet / ≥ 4 sınıf ve 7 ayet / ≥ 6 sınıf. Sûre 8'in kendi değeri ve
  sûre-içi p'si "hipotezi doğuran gözlem" etiketiyle.
- **Dışlananlar:** sûre 8 (ana); 19 mukattaa ayeti.
- **Alt sınır:** n ≥ 7 (md. 65).
- **Taslaktan fark:** uyum taslağındaki "en yüksek çeşitlilikli pencere" yerine md. 66e'nin sabit eşiği (≥ 5 sınıf) geçerlidir; 7 ile
  birleştirme önerisi (66e(c)) reddedildi.
- **Körlük:** 114 için değer hesaplanmadı (md. 66e).
- **Raporlanacaklar:** korpus p, etki büyüklüğü / GA, uygun sûre sayısı, sûre başına değer ve null beklentisi, kollar.

## §4 Aday 427 — uzunluk koşullu fâsıla sınıfı çeşitliliği (entropi)

- **Söyleniş (kayıt):** Sûre uzunluğu koşullu kafiye sınıfı çeşitliliğinin dağılımında uzun sıfır-entropili sûreler (21, 23) ve
  dört sınıflı 20 nerede durur; ikincil: sıfır-entropili uzun sûrelerin ortak özelliği (Mekkî/Medenî).
- **Keşif:** no 427 — 21: 112/112 N (ن 106 · م 6); kayıt korpustaki tek sınıflı 20+ ayetlik on sûrenin tam listesini taşıyor; 20: dört
  sınıf. Kayıt notu: "Bu bir ÖLÇÜM, aranarak bulunmadı … ama korpus karşılaştırması arandı." Kayıt "413 ile BİRLİKTE test edilecek"
  diyor (**[AÇIK-4]**).
- **Ölçü (md. 57(2)):** sûre başına sınıf entropisi `H_s = −Σ p_c log p_c` (taban **[AÇIK-3]**); uzunluğa regresyon artığı
  (regresyon biçimi — n mi log n mi, doğrusal mı — **[AÇIK-3]**).
- **Korpus düzeyi istatistik (paydaya giren tek p):** TANIMSIZ — md. 57(3) "sûre etiketi permütasyonu, korpus düzeyi istatistik"
  diyor; istatistiğin ne olduğu yazılı değil **[AÇIK-3]**.
- **Null:** sûre etiketi permütasyonu (md. 57(3)). Taslaktaki "sûre içi ayet bootstrap" düşer.
- **Yön:** taslakta iki yönlü; kararda yazılı değil **[AÇIK-3]**.
- **Ana kol / keşif sûreleri:** md. 66a ilkesi uygulanmadı **[AÇIK-5]**.
- **Duyarlılık kolları:** (D1) ham `kafiye()`; (D2) ن/م ayrı; (D3) n ≥ 10 (md. 65; okuma **[AÇIK-20]**); (D4) keşif sûreleri
  içeride/dışarıda (hangisi ana ise öteki) **[AÇIK-5]**.
- **Betimleme (md. 57(3)):** 20, 21, 23'ün artıkları ve etiket permütasyonu altındaki sıraları, "global eşiğe ulaşılamaz (en küçük
  p ≈ 1/114)". İkincil Mekkî/Medenî ölçüsü: `tablolar/nuzul.json` gerektirir **[AÇIK-21]**.
- **Dışlananlar:** 19 mukattaa ayeti; ötekiler **[AÇIK-5]**.
- **Alt sınır:** md. 65: duyarlılıkta n ≥ 10.
- **Taslaktan fark:** veri kaynağı `kafiye()`; null md. 57(3); 413 birlikteliği kararla çözülmedi.
- **Raporlanacaklar:** korpus istatistiği ve p (yön kararıyla), etki / GA, sûre tablosu (H_s, n_s, artık), betimleme artıkları.

## §5 Aday 466 — uzun sûrenin tek sınıfta kalması uzunluğa göre beklenenden sık mı

- **Söyleniş (kayıt):** Mü'minûn 118/118 N; uzun tek sınıflı sûreler şansa göre ne kadar seyrek (uzunluk kontrollü)?
- **Keşif:** no 466 — 23 118/118 N (ن 114 · م 4); 50+ ayetli tek sınıflı sûrelerin tam listesi (23, 21, 18, 27, 54, 68). Etiket
  "ARANARAK BULUNDU".
- **Ölçü (md. 57(2)):** "sınıf sayısı / baskın pay" — iki ölçü; ana olan tek ölçü ve tek-sınıflılık göstergesi **[AÇIK-6]**.
- **Korpus düzeyi istatistik:** TANIMSIZ **[AÇIK-6]**.
- **Null:** md. 57(3): sûre etiketi permütasyonu. Triyaj uyum taslağı "korpus dağılımından Markov (geçiş olasılıklı) çekim, uzunluk
  sabit" diyordu; karar defteri öncelikli olduğundan taslağın Markov null'u DÜŞER. Ancak iki null farklı soruları sınar **[AÇIK-6]**.
- **Yön:** tek yönlü, "uzun tek sınıflı sûre beklenenden fazla" (taslak; kararda yön ayrıca yazılı değil, md. 57(3) yalnız null'u verir).
- **Ana kol / keşif sûresi:** md. 66a ilkesi uygulanmadı (23; taslak A'da 21 de) **[AÇIK-5]**.
- **Duyarlılık kolları:** (D1) ham `kafiye()`; (D2) ن/م ayrı (bu kolda 21 ve 23 tek sınıflı olmaktan çıkar — keşifteki ن/م dağılımı);
  (D3) n ≥ 10 [**AÇIK-20**]; (D4) keşif sûresi kolu [**AÇIK-5**].
- **Betimleme:** sûre 23'ün etiket permütasyonu altındaki yeri, "global eşiğe ulaşılamaz (en küçük p ≈ 1/114)" (md. 57(3)).
- **Dışlananlar:** 19 mukattaa ayeti; ötekiler **[AÇIK-5]**.
- **Raporlanacaklar:** korpus istatistiği ve p, etki / GA, sûre tablosu (sınıf sayısı, baskın pay, n_s), betimleme.

## §6 Aday 509 — baskın-dışı ayetlerin tek kuşakta yoğunlaşması

### 6.0 § Körlük notu (md. 66c) — yönetici ekleyecek

_(boş — yönetici ekleyecek)_

### 6.1 Tanım
- **Söyleniş (dar; md. 66g(a)):** "Kuşak sayısı ve sınıf geçişleri sabitken baskın-dışı ayetler tek kuşakta yoğunlaşır (en uzun koşu
  beklenenden uzun)." Hipotez kayıttaki iddiadan dardır; "bitişik toplanma" ve runs yalnız betimleme (ana null altında sabit).
- **Keşif:** sûre 24 sınıfları (`kafiye()`; md. 66b): 24:36 ل · 37 R · 38–39 ب · 40 R · 41 N (`z2.kafiye_kirik` işaretli) · 42–45 R · 46 N.
  md. 66b(a): kırık işareti yok sayılır (döngüsellik); kayıttaki "10 ayetlik kuşak" bu tanımla **5 + 4**'e iner, en uzun koşu 5.
  Ön-kayda aynen yazılır.
- **Birim ve kapsam:** ≥ 3 sınıflı sûreler (md. 65; her kolda kolun kendi sınıf tanımıyla yeniden sayılır — md. 66h). Ana kol sûre 24
  dışarıda (md. 66d(a)); "≥ 3 sınıflı sûre" kümesi ana kolda sûre 24 çıkarıldıktan sonraki kümedir.
- **Ölçü:** sûre içinde baskın sınıf dışındaki ayetlerin oluşturduğu en uzun bitişik koşu (ayet; baskın-dışı ayetler kendi aralarında
  sınıf ayrımı yapılmadan). Baskın sınıf eşitliği **[AÇIK-12]**.
- **Null (md. 57(3), 66g(a)):** ana çift koruyan karıştırma.
- **Yön:** tek yönlü, uzun.
- **Sûre başına:** mid-p = P(T* > t) + 0,5·P(T* = t), o sûrenin 420.000 çekimi üzerinden; değişkenliği olmayan sûre 0,5 (md. 66h).
- **Birleştirme → tek p (md. 66h(c)):** sûreler eşit ağırlık; korpus istatistiği = sûre başına mid-p'lerin ortalaması (küçük = hipotez
  yönü); ortak null 420.000 tur, r. tur = her sûrenin r. çekimi; korpus p = (#{r : ortalama mid-p*(r) ≤ gözlenen} + 1) / 420.001.
  Teknik ayrıntı (her turun mid-p'sinin aynı 420.000'lik null'a karşı, kendisi dahil, hesaplanması) **[AÇIK-22]**.
- **Tohum:** `default_rng([509, sûre_no, kol])`; `PYTHONHASHSEED=0`; mukattaa çıkarılan yerde dizi bitişik (md. 66h).
- **Paydaya giren:** yalnız ana kolun tek korpus p'si (md. 66h).
- **Betimleme (payda dışı; md. 66h):** sûre başına mid-p, Σz ve NPC-Fisher birleştirmeleri, runs (baskın-dışı kuşak sayısı), bağımsız
  permütasyon kolu, 59 sûre kolu (24 içeride), ham `kafiye()` kolu, ن/م ayrı kolu, sûre 24 tek başına ("hipotezi doğuran gözlem").
  Not: 509'da md. 66h bu kolları "duyarlılık" değil "betimleme" sayar.
- **Dışlananlar:** sûre 24 (ana); 19 mukattaa ayeti; < 3 sınıflı sûreler (kol başına).
- **Alt sınır:** ≥ 3 sınıf (md. 65).
- **Raporlanacaklar:** korpus p, ortalama mid-p ve null dağılımındaki yeri, etki / GA (**[AÇIK-13]**), uygun sûre sayısı (kol başına),
  betimleme tablosu.

## §7 Aday 1018 — sûre sonunda yeni sınıfa blok geçişi

- **Söyleniş:** Sûrenin son bloğu, sûrenin önceki kısmında hiç geçmemiş bir sınıfa kesintisiz geçişle biter; bu, sûre içi null'a göre
  beklenenden sık görülür.
- **Keşif:** 35:39–45 yedi ayet kesintisiz ا; 35:1–38'de ا yok.
- **Birim ve kapsam:** sûre. Ana kol sûre 35 dışarıda (md. 66f).
- **Ölçü (md. 66f(a)):** k ≥ 3; "yeni" = önceki kısımda hiç geçmemiş; yalnız önceki kısmı ≥ k ayet olan sûreler. "Son blok"un
  tanımı (son k ayet mi, son maksimal koşu mu) ve uygunluğun null çekimlerinde nasıl belirlendiği **[AÇIK-10]**.
- **Null:** ana döngüsel kaydırma; duyarlılık çift koruyan karıştırma (md. 57(3)). Mukattaa çıkarılmış dizide kaydırma ve
  kaydırmanın yarattığı son→ilk yapay komşuluk **[AÇIK-11]**.
- **Yön:** tek yönlü, fazla.
- **Sûreler arası birleştirme → tek p:** taslak istatistiği "geçiş bulunan sûre sayısı"dır; md. 66h yöntemi mi, sayım mı **[AÇIK-8]**.
- **Duyarlılık kolları:** (D1) sûre 35 içeride; (D2) çift koruyan karıştırma; (D3) ham `kafiye()`; (D4) ن/م ayrı.
- **Betimleme (md. 66f(a)):** k ≥ 5; "azınlık" (< %10) tanımı. Sûre 35 tek başına "hipotezi doğuran gözlem".
- **Dışlananlar:** sûre 35 (ana); 19 mukattaa ayeti; önceki kısmı < k olan sûreler.
- **Alt sınır:** md. 65'te 1018 için ayrı alt sınır yok; md. 66f(a)'daki "önceki kısım ≥ k" fiilen n ≥ 2k = 6 gerektirir **[AÇIK-10]**.
- **Körlük:** 1018 için değer hesaplanmadı (md. 66f).
- **Raporlanacaklar:** korpus p, gözlenen / beklenen geçişli sûre sayısı, etki / GA, kollar, betimleme.

## §8 Aday 1042 — kısa pencerede çok sınıf

- **Söyleniş (kayıt):** Pencere içi sınıf çeşitliliği ayet sırasından bağımsız değildir (k = 4 kayan pencerede m ≥ 4 olan pencere
  oranı sûre içi null'a göre fazladır).
- **Keşif:** 2:196–203 ب, ب, N, N, ق, R, ب, N; 2:200–203 dört ayette dört sınıf. Etiket: "okurken fark edildi, aranarak bulunmadı";
  "tek pencere — genelleme yok".
- **Birim ve kapsam:** her sûre (kayıt: "her sûrede … her başlangıç ayeti"). 2:196–203 motive eden örnek, dışlanır (md. 56g). Dışlamanın
  biçimi (o ayetleri içeren pencereler mi sayılmaz, ayetler mi çıkarılır, md. 66a ilkesiyle sûre 2 mi dışarıda) **[AÇIK-9]**.
- **Ölçü (kayıt):** k = 4 kayan pencere (blok sınırından bağımsız); m = pencere içi sınıf sayısı. Kayıtta iki istatistik var:
  (i) m ≥ 4 pencere oranı, (ii) en uzun "her ayet farklı sınıf" koşusu. Paydaya tek p **[AÇIK-8]**.
- **Null:** ana çift koruyan karıştırma (md. 57(3)); duyarlılık bağımsız permütasyon. Kayıttaki "sûre uzunluğu eşli sûrelerle
  karşılaştırma" kararlarda yok **[AÇIK-8]**.
- **Yön:** tek yönlü, fazla (kayıttaki "çok sınıf" yönü; kararda ayrıca yazılı değil).
- **Sûreler arası birleştirme:** **[AÇIK-8]**.
- **Duyarlılık kolları:** (D1) bağımsız permütasyon; (D2) ham `kafiye()`; (D3) ن/م ayrı; (D4) 2:196–203 dahil (**[AÇIK-9]**).
- **Betimleme:** k = 3 ve k = 5 (kayıt; md. 66e'de "1042 ön-kaydındaki k = 3 / 5 emsali" diye betimleme olarak anılıyor — kararla
  sabitlenmesi ve k = 3, 5'te eşiğin m = k mi olduğu **[AÇIK-9]**).
- **Dışlananlar:** 2:196–203 (biçimi **[AÇIK-9]**); 19 mukattaa ayeti.
- **Alt sınır:** n ≥ 4 (md. 65); < 4 sınıflı sûrelerin durumu **[AÇIK-8]**.
- **Raporlanacaklar:** korpus p, etki / GA, uygun sûre sayısı, sûre başına oran ve null beklentisi, betimleme.

---

## §9 Girdi dosyaları ve parmak izleri

Koşudan önce, dondurma ile birlikte yazılır. md. 56h'deki T2 girdileri (değişmediği koşu öncesi `sha256sum` ile doğrulanır):
`tablolar/t2_tur/kume/U.json` 340f3681… · `tablolar/t2_triyaj.json` 46fc99eb… · `tablolar/t2_t3_ekleri.json` a430a686… ·
`bulgular/aday_bulgular.json` b8ef10d3… · `tablolar/t2_tur/kaynak/m_adaylar.json` 80d8c8f5… (tam değerler md. 56h).

Yer tutucular (koşu öncesi doldurulacak):
- `veri/kuran_veri.json` — SHA: ___
- `betikler/defter.py` — SHA: ___ (yalnız `kafiye()` kullanılır; dosya değişmez)
- `ciktilar/defter.json` — SHA: ___ (kullanılırsa)
- Ana kol sınıf tablosu (ad **[AÇIK-16]**) — SHA: ___
- U08 test betiği — SHA: ___
- `tablolar/nuzul.json` — SHA: ___ (yalnız 427 ikincili koşulursa; **[AÇIK-21]**)
- Bu ön-kayıt metni (dondurulan sürüm) — SHA: ___

## §10 Sapma kaydı

**10.1 md. 65 ↔ md. 57(1) (2026-12-06 gece; kullanıcı "c").** md. 57(1) ana sınıf tanımını "`kafiye()` aynen" olarak koymuştu. md. 65 ile
ana kol sınıfı `kafiye()` + U+0653 silme olarak değişti ve 19 mukattaa ayeti ana kolda dışlandı; ham `kafiye()` duyarlılık koluna indi.
Gerekçe: `defter.py` `kafiye()` U+0653'ü silmiyor; `defter.json` `fs` alanında "ٓ" sınıfı 76 ayet (19 mukattaa + 57 gerçek ayet sonu: 55 → A,
2 → H), A kafiyeli kısa Mekkî sûrelerde yoğun (ör. 80:1 وَتَوَلَّىٰٓ "ٓ" sınıfı, A olmalı). Bilinen araç açığının ana kolda kanıt olmaması
amaçlandı. Sapma, hiçbir U08 istatistiği hesaplanmadan kaydedildi (md. 66c'deki 509 istisnası hariç; bkz. §6.0).

**10.2 Triyaj taslaklarından farklar (sapma değil; karar defterinin önceliği).** 7: "fasila_tipi" → `kafiye()` sınıfı; 466: Markov null →
sûre etiketi permütasyonu; 427: bootstrap null → sûre etiketi permütasyonu; 509: hipotez darlaştı (md. 66g), kırık işareti yok sayılır
(md. 66b); 114: "en yüksek çeşitlilik penceresi" → sabit eşik (md. 66e). Aile tanımı (U.json) değişmedi; 1042 eki md. 56g.

**10.3** (Dondurmadan sonra doğacak her değişiklik buraya gerekçesiyle eklenir; yukarıdaki metin değiştirilmez.)

---

## §11 AÇIK NOKTALAR (dondurmadan önce karar gerekir)

Biçim: soru · seçenekler · taslak yazarının eğilimi · gerekçe.

1. **20:1 (طه) mukattaa listesinde yok.** md. 65'in 19'luk listesi yalnız "ٓ" sınıfına düşen mukattaa ayetlerini içeriyor; tek-ayetlik
   mukattaa 20:1 sınıfı H olduğu için listeye girmemiş (aday 413 kaydı: "H 1 (20:1, mukattaa)"). Sûre 20, 427'nin artık sûrelerinden.
   (a) liste md. 65'teki gibi kapalı, 20:1 içeride · (b) 20:1 de dışlanır (20 ayet) · (c) (a) ana, (b) duyarlılık. **Eğilim (b):** dışlama
   gerekçesi "mukattaa fâsıla değildir"dir, sınıf değil; (b) md. 65'in ruhuna uygun ama metninden sapma, kayda geçer.

2. **Ham `kafiye()` kolunda mukattaa içeride mi?** md. 65 "ham `kafiye()` (md. 57(1) tanımı)" diyor; md. 57(1)'de mukattaa dışlaması yok.
   (a) ham kol = U+0653 silinmez VE mukattaa içeride (md. 57(1) tam) · (b) U+0653 silinmez, mukattaa yine dışarıda (tek etken).
   **Eğilim (b):** md. 27(14c) kollar tek etkenli olmalı; (a) iki etkeni birden değiştirir. Ama md. 65 "md. 57(1) tanımı" dediği için karar gerekir.

3. **427'nin korpus düzeyi istatistiği, regresyonu ve yönü.** md. 57(3) sûre etiketi permütasyonu diyor, istatistiği vermiyor; kayıttaki
   soru ("21, 23, 20 nerede duruyor") tek sûre artığı ve md. 57(3) bunu betimleme sayıyor. Seçenekler: (a) Spearman ρ(H_s, n_s), iki yönlü ·
   (b) regresyon eğimi (H_s ~ log n_s), iki yönlü · (c) uzun sûrelerde (n ≥ L) sıfır entropili sûre sayısı, tek yönlü · (d) 427 ana testsiz,
   yalnız betimleme ("koşulmadı" + betimleme). **Eğilim (d), değilse (a).** Gerekçe: (i) etiket permütasyonu null'u "entropi uzunluktan
   bağımsız"dır; örneklem büyüdükçe görülen sınıf sayısı zaten artacağı için bu null neredeyse kesin reddedilir ve kaydın sorusuna cevap
   vermez (zayıf null); (ii) (c)'nin L eşiği keşiften türer; (iii) keşif kaydı korpustaki tek sınıflı 20+ ayetlik sûrelerin TAM listesini
   taşıyor (bkz. 5) — korpus istatistiğinin girdisi büyük ölçüde görülmüş. Entropi tabanı (log2 önerisi) ve regresyon biçimi de sabitlenmeli.

4. **427 ↔ 413 "birlikte tek test".** 413 U08 üyesi değil; triyajda Y sınıfı (el etiketiyle sınanabilir; "anlatı dönüm noktası" etiketi
   gerekir). (a) 427 tek başına; 413 Y olarak kalır, raporda "kayıttaki birlikte test önerisi uygulanmadı" yazılır · (b) 413 U08'e eklenir
   (aile tanımı değişir → sapma; Y→M yeniden sınıflama, el etiketi turu) · (c) 427 de 413 ile birlikte T2 dışına (koşulmadı).
   **Eğilim (a):** 413'ün ölçüsü fâsıla dizisi değil, el etiketli olay konumu; aynı test sayılamaz; payda değişmez.

5. **427 ve 466'da keşif sûreleri (md. 66a ilkesi).** 427: 21 (ve karşılaştırılan 20, 23); 466: 23 (taslak A'da 21 de). md. 57(3) yalnız
   tek sûre artıklarını "betimleme" diye sabitliyor; ana kolda bu sûreler içeride mi, belirsiz. (a) md. 66a: ana kolda 427'de 20, 21, 23;
   466'da 21, 23 dışarıda; duyarlılık içeride · (b) içeride, yalnız betimleme notu · (c) 427 ve 466 ana testsiz (yalnız betimleme).
   **Eğilim (c), değilse (a).** Gerekçe: her iki kayıt da korpus taramasının tam listesini taşıyor (427: tek sınıflı 20+ ayetlik on sûre;
   466: 50+ ayetlik altı sûre; 466 "ARANARAK BULUNDU"). Sûreler arası korpus istatistiği tam da bu listelerden beslenir; birkaç keşif
   sûresini çıkarmak körlüğü geri getirmez. Onay testinin doğal yeri kontrol korpusudur (md. 53d). (a) seçilirse dışlama listesi tartışmalı
   olur (yalnız adı geçen sûreler mi, listedeki hepsi mi).

6. **466'nın ölçüsü, korpus istatistiği ve null'u; 7 ile yön çatışması.** md. 57(2) "sınıf sayısı / baskın pay" (iki ölçü) diyor; md. 57(3)
   sûre etiketi permütasyonu diyor; taslak "uzunluk sabit, Markov çekim" diyordu. Etiket permütasyonu "baskın pay uzunluktan bağımsız"
   null'unu sınar; kaydın sorusu ise "bu uzunlukta bir sûrenin tek sınıfta kalması şansa göre ne kadar seyrek" — bu, uzunluk ve sûre içi
   bağımlılık koşullu bir üretici model (Markov) ister. Ayrıca tek yönlü "uzun → daha saf, beklenenden fazla" yönü 7'nin "uzun → daha az saf"
   yönüne terstir; aynı etiket permütasyonu altında ikisi aynı ilişkinin iki kuyruğudur. Seçenekler: (a) md. 57(3) aynen: istatistik
   Spearman(baskın pay, n), tek yönlü pozitif · (b) md. 57(3)'ten sapma: Markov (birinci derece, korpus geçiş matrisi) çekimiyle uzunluk eşli
   null; istatistik Σ_s 1[tek sınıflı]·n_s · (c) 466 ana testsiz, yalnız betimleme (bkz. 5). **Eğilim (c);** (b) seçilirse Markov
   matrisinin hangi korpustan (keşif sûreleri dahil mi) kestirildiği de sabitlenmeli. Hangi seçenek olursa olsun raporda 7 ile bağımlılık yazılır.

7. **114'ün pencere ve koşu tanımları.** (i) "ardından gelen ilk homojen koşu": (a) pencerenin son ayetinden sonraki ilk ayetle başlayan
   maksimal koşu · (b) pencereden sonraki ilk ≥ 2 ayetlik koşu; **eğilim (a)** (keşifte 8:53 pencereden hemen sonra başlıyor; (b) ek eşik
   getirir). (ii) Sûrede birden çok uygun pencere: (a) her uygun pencerenin ardındaki koşuların en büyüğü · (b) ilk uygun pencere ·
   (c) ortalama; **eğilim (a)** (keşifteki "kilitlenme" en uzun koşuya bakıyor; ama çakışan pencereler aynı koşuyu birden çok sayabilir — en
   büyük almak bunu çözer). (iii) Uygun pencere yoksa ya da pencere sûre sonunda bitiyorsa sûre değeri 0. (iv) Uygun sûreler: n ≥ 7 VE
   ≥ 5 sınıf (kol başına yeniden sayılır; < 5 sınıflı sûrede pencere hiç oluşamaz, sûre null'da sabit kalır); **eğilim: evet**, 509'un
   "≥ 3 sınıf" emsali.

8. **Sûreler arası birleştirme ve paydaya tek p: 114, 1018, 1042.** md. 66h yöntemi yalnız 509 için karara bağlandı. Seçenekler:
   (a) üçünde de md. 66h (ortak null + sûre başına mid-p ortalaması, eşit ağırlık) · (b) sûre değerlerinin toplamı (Σ koşu uzunluğu /
   Σ gösterge / Σ oran) ortak null altında · (c) karışık: 114 ve 1042 (a), 1018 (b) "geçişli sûre sayısı" (taslağın kendi istatistiği).
   **Eğilim (c).** Gerekçe: 1018'in göstergesi ikili; çoğu sûrede null olasılığı 0 olacağından (tek sınıflı sûre vb.) mid-p'ler 0,5'e
   yığılır ve ortalama seyrelir; sayım hem kaydın hem taslağın istatistiğidir. 114 ve 1042'de aile tutarlılığı için 66h.
   **1042'nin iki istatistiği:** (a) ana = m ≥ 4 pencere oranı, en uzun "her ayet farklı" koşusu betimleme · (b) ana = koşu ·
   (c) ikisi min-p / NPC ile tek p. **Eğilim (a):** kayıtta birinci sıradaki istatistik; koşu, oranın uç bir özeti ve ana null altında
   daha kaba. **1042 uygun sûreler:** n ≥ 4 (md. 65) yanında ≥ 4 sınıf (kol başına) — **eğilim evet** (aksi hâlde m ≥ 4 imkânsız, sûre
   sabit 0,5 verir). **Kayıttaki "uzunluk eşli sûrelerle karşılaştırma":** **eğilim:** düşer ya da yalnız betimleme (kararlarda yok).

9. **1042'de 2:196–203 dışlamasının biçimi ve keşif sûresi; k = 3 / 5.** (a) sûre 2 tümüyle ana kol dışında (md. 66a ilkesi, 66d/e/f ile
   tutarlı), D4 = sûre 2 içeride, o sekiz ayeti içeren pencereler sayılmaz · (b) md. 56g'nin dar okuması: sûre 2 ana kolda içeride, yalnız
   2:196–203'ü içeren pencereler sayılmaz (karıştırma tüm diziyle, sayım konum maskesiyle) · (c) sekiz ayet diziden çıkarılır, 2:195 ile
   2:204 bitişik. **Eğilim (a):** ailedeki öteki dört adayla aynı ilke; (c) yapay komşuluk yaratır. **k = 3 / 5:** betimleme (md. 66e'deki
   emsal atfı); eşik m = k (her ayet farklı) — **eğilim evet**, k = 4'teki "m ≥ 4" ile özdeş kural.

10. **1018'in "son blok" tanımı ve uygunluk.** md. 66f(a) "k ≥ 3, yeni = önceki kısımda hiç geçmemiş, önceki kısım ≥ k" diyor. "Son k ayet"
    okunursa keşifin kendisi başarısız olur (35'te son 3 ayetin öncesinde 35:39–42 yine ا). Seçenekler: (a) son blok = sûre sonundaki
    maksimal koşu, uzunluğu L ≥ 3; önceki kısım = ilk n − L ayet, n − L ≥ 3; gösterge = koşunun sınıfı önceki kısımda yok ·
    (b) son tam k ayet. **Eğilim (a).** Uygunluk: null çekimlerinde L değiştiği için uygunluk çekim başına değil SABİT tanımlanmalı:
    uygun sûre = n ≥ 6 (= 2k), gösterge koşulu sağlanmazsa 0. **Eğilim: evet.**

11. **1018 null'larının teknik noktaları.** (i) Döngüsel kaydırma son ayetle ilk ayeti yapay komşu yapar (kaydırılmış dizide sûre başı ile
    sonu birleşir); mukattaa çıkarılmış dizide bu komşuluk ilk gerçek ayetledir. **Eğilim:** kabul edilir, raporda sınır olarak yazılır.
    (ii) Kaydırma 0 … n−1 düzgün (gözlenen dahil); sûre başına yalnız n farklı değer var; 420.000 rastgele çekim mi, kesin sayım mı —
    **eğilim:** aile tutarlılığı için 420.000 çekim (r. tur ortaklığı korunur). (iii) Duyarlılık null'u çift koruyan karıştırma son sembolü
    sabit tutar; sûre sonunun sınıfı her çekimde gözlenenle aynıdır, test fiilen "bu sınıfın önceki kısımda görülmemesi"ne iner.
    (a) kol aynen kalır, bu özellik raporda yazılır · (b) duyarlılık null'u bağımsız permütasyona çevrilir (md. 57(3)'ten sapma).
    **Eğilim (a).**

12. **Baskın sınıfta eşitlik (509; 466'nın baskın payı).** (a) sınıf sırası sabit kuralla (ör. sınıf adı alfabetik) tek baskın seçilir ·
    (b) eşit en büyük sınıfların hepsi "baskın" sayılır, baskın-dışı = kalanlar · (c) eşitlikli sûre o kolda dışlanır. **Eğilim (b):**
    keyfi seçim yok; çift koruyan karıştırma sınıf sayılarını koruduğu için eşitlik her çekimde aynıdır (sûre içi tutarlı).

13. **Etki büyüklüğü ve güven aralığı (her aday).** Matematikçi kuralı "etki + GA + düzeltilmiş p birlikte" istiyor; U08 kararlarında tanım yok.
    Öneri: sûre içi adaylarda etki = (gözlenen korpus istatistiği − null ortalaması) / null standart sapması ve ham fark; GA = sûreler
    üzerinden bootstrap (2.000 yeniden örnekleme, ayrı tohum) yüzdelik %95; 7 için ρ'nun Fisher-z GA'sı yanında bootstrap. **Eğilim:** bu öneri;
    GA payda dışı, betimleme.

14. **Tohum şeması ve kol numaraları (509 dışı).** Öneri: `default_rng([aday_no, sûre_no, kol_no])`; sûreler arası testlerde sûre_no = 0;
    kol_no tablosu ön-kayda yazılır (0 ana, 1 keşif sûresi içeride, 2 null duyarlılığı, 3 ham, 4 ن/م ayrı, 5 n ≥ 10, 6+ betimleme);
    bootstrap GA'ları için ayrı akış `[aday_no, 9000+kol_no]`. **Eğilim:** bu öneri; 509'da md. 66h'deki biçim aynen ve aynı kol numaraları.

15. **md. 66h'nin "bitişik dizi" ve "kol başına yeniden sayım" ilkelerinin aileye genişletilmesi; n_s tanımı.** (a) 66h'nin iki ilkesi yedi
    adayın hepsine uygulanır; 7, 427, 466'da `n_s` = mukattaa çıkarılmış dizinin ayet sayısı · (b) yalnız 509. **Eğilim (a):** aile tek veri
    katmanını kullanır; aksi hâlde aynı sûre iki adayda farklı uzunlukta olur.

16. **Ana kol sınıf tablosunun adı ve üretimi.** md. 65 "yeni alan / yeni tablo" diyor. Öneri: `betikler/u08_sinif.py` → `tablolar/u08_sinif.json`
    (her ayet için: son kelime, ham sınıf, ana sınıf, ن/م ayrı sınıf, mukattaa bayrağı); betik `defter.py`'den `kafiye()`'yi aynen alır,
    yalnız U+0653 silmesini ekler. **Eğilim:** bu öneri; tablo test betiğiyle aynı commit'te dondurulur.

17. **Silinmeyen başka işaret denetimi.** `kafiye()` U+0640 (tatvil), U+0654–U+065F aralığını silmiyor; md. 65 yalnız U+0653'ü ele aldı.
    (a) dondurmadan önce denetçi, sınıf dağılımına bakmadan yalnız son karakter envanterini (karakter → ayet sayısı, sûre bilgisi yok) okur;
    bulunursa yeni karar · (b) md. 65 yeterli sayılır. **Eğilim (a):** md. 65'teki açık bu yolla bulundu (80:1); envanter körlüğü bozmaz.

18. **T2'de hüküm dili ve "kırılgan".** md. 29c H1–H4 için yazıldı (yerel + global eşik). T2'de yerel eşik yok. (a) yalnız global eşik:
    "desteklendi / desteklenmedi"; duyarlılık kollarında etki işaretinin değişmesi ya da global eşiğin kaybı "kırılgan" (md. 27(14), 28g)
    etiketi verir · (b) kırılgan etiketi yok, kollar yalnız raporlanır. **Eğilim (a)**, kırılganı tetikleyen kollar her adayın §'inde
    "duyarlılık" diye sayılanlarla sınırlı; "betimleme"ler tetiklemez (509'da md. 66h gereği kırılganı tetikleyen kol yok).

19. **7'nin "beklenen saflık" formülü.** md. 57(3) "sûre içi permütasyon beklentisi" diyor. (a) kesin analitik beklenti
    `E_s = Σ_c n_c(n_c−1) / (n(n−1))` (sınıf sayıları sabit düzgün permütasyon) · (b) 420.000 çekimle Monte Carlo ortalaması · (c) çift
    koruyan karıştırma beklentisi (anlamsız: o null altında ardışık paylaşım sabittir). **Eğilim (a):** kesin, tohumsuz, (b) ile aynı niceliği
    gürültüsüz verir. Ek soru: istatistik "fark" (P − E) mı, oran (P/E) ya da standartlaştırılmış (P − E)/sd mi — md. 57(3) "fark" diyor;
    **eğilim: fark.**

20. **"7 / 427 / 466 duyarlılıkta n ≥ 10" okuması.** (a) ana kolda alt sınır yok; ayrı bir duyarlılık kolu n ≥ 10 sûrelerle · (b) duyarlılık
    kollarının hepsinde n ≥ 10 uygulanır. **Eğilim (a)** (md. 65 "genel kısa sûre eşiği yok" ile uyumlu; kollar tek etkenli).

21. **427 ikincil Mekkî/Medenî ölçüsü.** `tablolar/nuzul.json` gerektirir; doğrulaması bekliyor (`OTURUM_2026-12-06_4_KAPANIS.md`).
    (a) ikincil ölçü bu ön-kayıttan çıkar, "koşulmadı (nuzul doğrulanmadı)" · (b) nuzul.json doğrulanınca ek olarak betimleme ·
    (c) bekle. **Eğilim (a):** paydaya girmeyen, keşif listesinden türeyen (sıfır entropili uzun sûreler zaten biliniyor) bir ölçü; doğrulanmamış
    tabloya bağlanmamalı. "Uzun" eşiği de tanımsız.

22. **509 NPC teknik ayrıntısı.** r. turun sûre başına mid-p'si: (a) o sûrenin 420.000 çekiminin tamamına karşı (kendisi dahil) ·
    (b) kendisi hariç. **Eğilim (a)** (Pesarin NPC standart uygulaması; fark ≤ 1/420.000). Korpus p'sinde kuyruk: ortalama mid-p'nin
    küçük ucu (hipotez yönü). Teyit gerekir çünkü md. 66h yalnız "mid-p ortalaması" diyor.

23. **Ana null'un bazı istatistikleri sabitlemesi (aile geneli).** Çift koruyan karıştırma ardışık aynı-sınıf sayısını sabit tutar; 114'te
    pencereyi izleyen koşu, 1042'de k = 4 pencereler çeşitlenir ama k = 2 tamamen sabittir (k = 3 kısmen). Bu U08 için bir karar değil, bilinen
    sınır; **eğilim:** her adayın raporunda md. 66g'deki gibi tek cümleyle yazılır. Denetçi, ana istatistiğin ana null altında değişken olduğunu
    yapay veride (gerçek veri açılmadan) betik denemesiyle doğrular.
