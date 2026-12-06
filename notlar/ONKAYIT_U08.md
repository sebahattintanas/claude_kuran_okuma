# Ön-kayıt — T2 U08 ailesi: fâsıla sınıfı dizisi (adaylar 7, 114, 427, 466, 509, 1018, 1042)

## §0 Durum

**Durum:** TASLAK, sürüm 1 (2026-12-06 gece). DONDURULMADI. Ölçüm yapılmadı; betik yazılmadı. Sürüm 0'ın 23 açık noktası
md. 66i–p ile kapandı (§11). Sıra (md. 66, son bent): sürüm 1 → bağımsız denetçi → betik (yapay kip) → dondurma (Seviye 3) →
tek koşu (Seviye 3). §12'deki yeni açıklar dondurmadan önce kapanmalıdır.
**Etiket:** T2 aday havuzu toplu testi (md. 56b); her aday global paydaya (1040) zaten sayılıdır, bu ön-kayıt paydayı değiştirmez.
**Ana testler (md. 66i):** 7, 114, 509, 1018, 1042 — beş ana p. **427 ve 466:** ana testsiz, yalnız betimleme; raporda "koşulmadı";
doğrulama yeri kontrol korpusu (md. 53d).
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 27(13), 27(14) · 28g · 29e(2) · 29(f) · 56a–h · 57(1)–(3) · 65 · 66a, b, d–p.
md. 66c bu metnin yazarı tarafından içerik olarak KULLANILMADI (bkz. §6.0 ve aşağıdaki körlük notu).
**Girdi belgeleri (yalnız belge; veri açılmadı):** `tablolar/t2_tur/kume/U.json` (U08) · `tablolar/t2_triyaj.json` (7, 114, 427, 466,
509, 1018 uyum taslakları) · `tablolar/t2_t3_ekleri.json` (1042) · `bulgular/aday_bulgular.json` (yedi adayın keşif kayıtları; ayrıca 413) ·
`betikler/defter.py` (yalnız `kafiye()` tanımı ve çağrı yeri, satır 51–60, 79–81, 100).
**Öncelik kuralı:** Karar defteri, triyaj taslağından ve aday kaydından önce gelir. Taslakla karar çeliştiğinde karar uygulanır;
fark ilgili bölümde "taslaktan fark" diye yazılır. Sürüm 0'daki [AÇIK-n] işaretleri ilgili karar maddesiyle değiştirildi; sürüm 1'de
bulunan yeni açıklar [YENİ-n] ile işaretlidir (§12).

**Körlük notu (taslak yazarı, 2026-12-06).** Taslak yazarı (matematikçi ajanı) KARARLAR md. 65–66'yı tek bir satır aralığı
komutuyla ekrana basarken md. 66(c) bendini de istemeden görüntüledi (talimat bu bendi okumamaktı). Bu bendin içeriği bu metnin
hiçbir tanımında, eşiğinde ya da §11 eğiliminde kullanılmadı; 509 bölümündeki her tanım md. 66b, d, g, h ve uyum taslağından aynen
aktarıldı. Olay md. 66i'den sonraki notta kayıtlı; dondurmadan önce denetçi 509 bölümünü md. 66 ile satır satır karşılaştırır.
509'un körlük notu (md. 66c) yönetici tarafından §6.0'a eklenecek. Sürüm 1 hazırlanırken md. 66(c) yeniden okunmadı; öteki altı adayın
istatistikleri yazar tarafından hesaplanmadı; hiçbir veri dosyası açılmadı.

---

## §1 Ortak tanımlar (yedi adayın hepsinde geçerli; adaya özel fark ilgili bölümde)

### 1.1 Fâsıla sınıfı (md. 57(1), md. 65, md. 66j-16, 66k, 66l)
- **Ham sınıf** = `betikler/defter.py` `kafiye(w)`; `w` = ayetin `ar_saf` metnindeki son Arapça harfli kelime (satır 79–81).
  `kafiye()`: önce U+064B–U+0652, U+0670, U+06DD, U+06D6–U+06ED silinir; sonra -ين / -ون ya da son harf ن / م → **N**; ة / ه → **H**;
  ا / ى → **A**; ر → **R**; öteki her son harf kendi adıyla ayrı sınıf. Kaynak `kafiye()`'dir; U.json'daki "kuran_veri.json fasila_tipi"
  kaynağı yanlıştır (o alan vakıf türü; md. 57(1) düzeltmesi).
- **Ana kol sınıfı (md. 65):** `kafiye()` + U+0653 (medde "ٓ") silme. Üretim (md. 66j-16): `betikler/u08_sinif.py` →
  `tablolar/u08_sinif.json` (`kafiye()` aynen + U+0653 silme); tablo ve betik test betiğiyle birlikte dondurulur. `defter.py`,
  `ciktilar/defter.json` ve okuma kayıtları DEĞİŞMEZ.
- **Mukattaa dışlaması (md. 66k; md. 65'ten kapsam düzeltmesi, §10.2):** şu **20 ayet** her kolda dışlanır (kapalı liste): 2:1, 3:1, 7:1,
  19:1, 20:1, 26:1, 28:1, 29:1, 30:1, 31:1, 32:1, 36:1, 40:1, 41:1, 42:1, 43:1, 44:1, 45:1, 46:1, 42:2. Ölçüt ayet türüdür (besmele hariç
  yalnız mukattaa harflerinden oluşan ayet), sınıf değil. Dışlama noktasında dizi bitişik kabul edilir (md. 66h; aileye genişletme md. 66j-15).
- **Duyarlılık kolu 3 "ham" (md. 66l):** tek etken — U+0653 silinmez ("ٓ" kendi sınıfıdır); mukattaa (20 ayet) yine dışarıda. Kol 3 yalnız
  medde açığının etkisini ölçer.
- **Duyarlılık kolu 4 "ن/م ayrı" (md. 57(1)):** ana kol sınıfı + N sınıfı ikiye bölünür: son harf ن (‑ين / ‑ون dahil) ve م.
- P0 'harf' (besmele) borcu `kafiye()`'yi etkilemez (md. 65; son kelimeye bakar).
- **Karakter envanteri (md. 66j-17):** dondurmadan önce denetçi yalnız son karakter envanterini (karakter → ayet sayısı; sûre / sınıf
  dağılımı yok) okur; silinmeyen başka işaret (ör. U+0640, U+0654–U+065F) çıkarsa yeni karar.

### 1.2 Dizi biçimi (md. 66j-12, 66j-15)
- Birim: sûre içi ayet dizisi `c_1 … c_n` (mushaf ayet sırası; mukattaa çıkarılmış, bitişik). `n_s` = mukattaa çıkarılmış dizideki ayet
  sayısı (md. 66j-15; yedi adayın hepsinde).
- **Koşu** = aynı sınıftan ayetlerin maksimal bitişik dizisi. **Baskın sınıf** = dizide en çok ayet taşıyan sınıf; eşit en büyük sınıfların
  hepsi baskın sayılır, baskın-dışı = kalanlar (md. 66j-12).
- Adaya özel alt sınırlar her kolda o kolun sınıf tanımıyla ve o kolun dizisiyle yeniden uygulanır (md. 66h; aileye genişletme md. 66j-15).

### 1.3 Keşif sûresi ilkesi (md. 66a; 66d, 66e, 66f, 66o'da uygulandı)
Hipotezi doğuran gözlemlerin bulunduğu sûre ana kolda dışarıda; aynı test sûre içeride bir duyarlılık kolu (kol 1) olarak koşulur; ikisi
ayrı raporlanır. Gerekçe cümlesi (ön-kayda aynen): "hipotezi doğuran gözlemler". Uygulanan: 7 (2, 69, 70, 74), 509 (24; md. 66h gereği
bu kol betimlemedir), 114 (8), 1018 (35), 1042 (2; md. 66o). 427 ve 466'da ana test yok (md. 66i).

### 1.4 Null ailesi (md. 57(3), 66j-11, 66j-23)
- **Sûre içi** (114, 509, 1042): ana null **çift koruyan karıştırma** (Altschul–Erickson; sınıf sayıları + birinci derece geçiş sayıları
  korunur). Duyarlılık (kol 2): bağımsız permütasyon (sınıf sayıları korunur). Çift koruyan karıştırma ilk ve son sembolü, bitişik
  aynı-sınıf çift sayısını ve koşu sayısını sabit tutar; her adayın raporunda ana null'un sabitlediği istatistikler tek cümleyle yazılır;
  denetçi ana istatistiğin ana null altında değişken olduğunu yapay veride (gerçek veri açılmadan) sınar (md. 66j-23).
- **1018:** ana null **döngüsel kaydırma** (kaydırma 0 … n−1 düzgün, 420.000 çekim); baş–son yapay komşuluğu raporda sınır olarak yazılır.
  Duyarlılık (kol 2) çift koruyan karıştırma; bu kol son sembolü sabit tutar, kol aynen kalır, özellik raporda yazılır (md. 66j-11).
- **Sûreler arası** (7): **sûre etiketi permütasyonu** (md. 57(3)). 427 ve 466 için ana null kullanılmaz (md. 66i).

### 1.5 Permütasyon sayısı, tohum, ortam (md. 57(3), 27(13), 29(f), 66h, 66j-14)
- Her test × kol için **420.000** çekim (ulaşılabilir en küçük p = 1/420.001 ≈ 0,00000238 ≤ eşik/20 = 0,00000240).
- p = (#{null istatistiği hipotez yönünde gözlenene eşit ya da daha uç} + 1) / (420.000 + 1) (md. 29(f)); eşitlik 1e-9 göreli toleransla.
  İki yönlü p (raporda yanında) = min(1, 2·min(p_alt, p_üst)).
- Tohum (md. 66j-14): `numpy.random.default_rng([aday, sûre, kol])`; sûreler arası testte sûre = 0. Kol numaraları: **0 ana · 1 keşif sûresi
  içeride · 2 null duyarlılığı · 3 ham `kafiye()` · 4 ن/م ayrı · 5 n ≥ 10 · 6+ betimleme**. Bootstrap GA'ları ayrı akış `[aday, 9000+kol]`.
  509: md. 66h biçimi (`default_rng([509, sûre_no, kol])`) aynı kol numaralarıyla. 6+ betimleme kollarının numara ataması [YENİ-5].
- `PYTHONHASHSEED=0` (md. 66h). Ortak null'lu birleştirmede r. tur = her sûrenin r. çekimi (md. 66h).

### 1.6 Eşik, payda, hüküm dili (md. 29e(2), 56b, 66h, 66i, 66p)
- Global payda **1040**, eşik **0,05 / 1040 = 0,0000481**. Yedi aday paydada zaten sayılıdır; paydaya ek yapılmaz, payda küçültülmez.
- **Her ana aday paydaya tek p ile girer**: yalnız o adayın ana kolunun (kol 0) tek korpus p'si. U08'in payda katkısı **5 p** (7, 114, 509,
  1018, 1042). 427 ve 466 paydada sayılı kalır, "koşulmadı" diye raporlanır (md. 56b, 66i).
- **Hüküm dili (md. 66p):** ana kol global eşiği geçerse "desteklendi", geçmezse "desteklenmedi". Ana kol eşiği geçip bir **duyarlılık**
  kolunda etki işareti değişir ya da eşik kaybolursa "kırılgan" (md. 27(14), 28g). Yalnız her adayın "duyarlılık" diye sayılan kolları
  tetikler; "betimleme" kolları tetiklemez (509'da md. 66h gereği bütün kollar betimlemedir).
- **Etki ve GA (md. 66j-13):** etki = (gözlenen − null ortalaması) / null sd ve ham fark; %95 GA sûreler üzerinden 2.000 bootstrap (yüzdelik);
  7'de ayrıca Fisher-z GA. GA betimlemedir, payda dışı. "Anlamlı" kelimesi tek başına kullanılmaz.

### 1.7 Betimleme / duyarlılık / ana ayrımı
- **Ana kol (kol 0):** paydaya giren tek p.
- **Duyarlılık kolu:** aynı test, tek etken değiştirilerek (md. 27(14c): kollar tek etkenlidir, çaprazlanmaz). "Kırılgan" etiketini
  tetikleyebilir (md. 66p).
- **Betimleme:** payda dışı, hüküm ve kırılgan tetiklemez; p verilebilir ama "betimleme" etiketiyle.
- Analiz dışı bırakılan her ayet / sûre etiketiyle `tablolar/elenenler.json`'a (ya da U08'e özgü ayrı dosyaya) yazılır, silinmez
  (md. 27 genel kural). Dosya seçimi [YENİ-6].

### 1.8 Aile içi bağımlılık uyarısı (koşudan önce yazılır)
7, 427 ve 466 aynı korpus niceliğinin (sûre uzunluğu ↔ sınıf çeşitliliği / saflık) farklı yüzleridir; 466'nın taslak yönü 7'ninkine terstir
(md. 66i gerekçesi). 427 ve 466 yalnız betimleme olduğundan bu üçlüden yalnız 7 hüküm alır; betimlemeler 7'nin sonucunun bağımsız teyidi
ya da çürütmesi sayılmaz. 114, 509 ve 1042 aynı sûre içi dizileri kullanır; p'leri bağımsız kanıt sayılmaz. Raporda yazılır.

---

## §2 Aday 7 — fâsıla-menteşesi saflığı sûre uzunluğuyla ters orantılı (ANA TEST)

- **Söyleniş (dar):** Sûre içi karıştırma beklentisine göre düzeltilmiş ardışık sınıf paylaşımı (saflık fazlası) sûre uzunluğu arttıkça azalır.
- **Keşif:** `aday_bulgular.json` no 7: 69 51/52, 70 38/44, 74 54/56 (5 blok), 2 246/286 tek sınıf — blok yapısı yok.
- **Birim ve kapsam:** sûre. Ana kol **110 sûre** (2, 69, 70, 74 dışarıda; md. 66a, gerekçe "hipotezi doğuran gözlemler").
- **Ölçü (md. 57(2)–(3), 66j-19):** her sûre için
  - gözlenen saflık `P_s = #{i : c_i = c_{i+1}} / (n_s − 1)`;
  - sûre içi permütasyon beklentisi (kesin) `E_s = Σ_c n_c (n_c − 1) / (n_s (n_s − 1))`;
  - `D_s = P_s − E_s`.
  - İstatistik: `ρ = Spearman(D_s, n_s)`; eşitliklerde ortalama sıra. `n_s` md. 66j-15.
- **Null:** sûre etiketi permütasyonu — `n_s` değerleri sûreler arasında karıştırılır, `D_s` sabit (md. 57(3)).
- **Yön:** tek yönlü, ρ < 0. p = (#{ρ* ≤ ρ} + 1) / 420.001.
- **Ana kol (0):** 110 sûre, ana sınıf (§1.1); alt sınır yok (md. 66j-20).
- **Duyarlılık kolları (tek etkenli; kırılganı tetikler):** kol 1 = 114 sûre (md. 66a(c)); kol 3 = ham `kafiye()` (66l); kol 4 = ن/م ayrı;
  kol 5 = yalnız n_s ≥ 10 sûre (md. 65, 66j-20). Sûreler arası testte kol 2 (null duyarlılığı) tanımlı değil.
- **Betimleme:** her sûrenin `P_s`, `E_s`, `D_s`, `n_s` tablosu; 69, 70, 74, 2'nin sıradaki yeri.
- **Dışlananlar:** 2, 69, 70, 74 (ana kol); 20 mukattaa ayeti.
- **Taslaktan fark:** triyaj taslağındaki "fasila_tipi" → `kafiye()` sınıfı (md. 57(2) notu); "blok içi baskın sınıf payı" seçeneği düşer.
- **Bilinen sınır (raporda):** tek sınıflı sûrede `P_s = E_s = 1`, `D_s = 0`; uzun tek sınıflı sûreler ölçüde "fazlasız" görünür.
- **Raporlanacaklar:** ρ, p (tek yönlü; iki yönlü yanında), etki ve GA (bootstrap + Fisher-z; md. 66j-13), kol sonuçları, hüküm (66p),
  sûre tablosu, dışlanan sayısı.

## §3 Aday 114 — çeşitli pencerenin ardından uzun homojen koşu (ANA TEST)

- **Söyleniş:** Yüksek çeşitlilikli 6-ayetlik pencereyi (≥ 5 farklı sınıf) hemen izleyen homojen koşu, sûre içi null'a göre beklenenden uzundur.
- **Keşif:** 8:47–52 ط ب N ق د ب (kayıt "altı farklı" diyor; 5 farklı sınıf — md. 66e), ardından 8:53–60 N × 8.
- **Birim ve kapsam:** sûre içi dizi; ana kol sûre 8 dışarıda (md. 66e(a) ↔ 66a ilkesi).
- **Ölçü (md. 66e, 66j-7):** pencere 6 ayet, eşik ≥ 5 sınıf (sabit). Sûre değeri = pencereyi hemen izleyen maksimal koşunun uzunluğu
  (pencerenin son ayetinden sonraki ilk ayetle başlayan koşu); sûrede birden çok uygun pencere varsa bu uzunlukların en büyüğü; uygun
  pencere yoksa ya da pencere sûre sonunda bitiyorsa 0.
- **Uygun sûreler (md. 65, 66j-7):** n_s ≥ 7 ve ≥ 5 sınıf (kol başına yeniden sayılır).
- **Null:** ana çift koruyan karıştırma; kol 2 bağımsız permütasyon (md. 57(3)).
- **Yön:** tek yönlü, uzun.
- **Sûreler arası birleştirme → tek p (md. 66n):** md. 66h yöntemi — sûre başına mid-p = P(T* > t) + 0,5·P(T* = t) o sûrenin 420.000
  çekimine karşı (gözlenen dahil); değişkenliği olmayan sûre 0,5; korpus istatistiği = eşit ağırlıklı mid-p ortalaması; ortak null
  (r. tur = her sûrenin r. çekimi); korpus p = ortalamanın küçük ucu: (#{r : ort. mid-p*(r) ≤ gözlenen} + 1) / 420.001. (Turların mid-p'sinin
  hesaplanışı 509 için md. 66j-22'de yazılı; 114'e uygulanışı [YENİ-1].)
- **Ana kol (0):** ana sınıf; sûre 8 dışarıda.
- **Duyarlılık kolları (kırılganı tetikler):** kol 1 = sûre 8 içeride; kol 2 = bağımsız permütasyon; kol 3 = ham `kafiye()`; kol 4 = ن/م ayrı.
- **Betimleme (md. 66e(b); Bonferroni ailesine girmez):** pencere 5 ayet / ≥ 4 sınıf ve 7 ayet / ≥ 6 sınıf (bu kollarda uygun sûre alt sınırı
  [YENİ-2]). Sûre 8'in kendi değeri ve sûre-içi p'si "hipotezi doğuran gözlem" etiketiyle; sûre başına mid-p tablosu.
- **Dışlananlar:** sûre 8 (ana); 20 mukattaa ayeti; uygun olmayan sûreler (kol başına sayıyla).
- **Ana null'un sabitledikleri (md. 66j-23):** koşu sayısı ve ardışık aynı-sınıf çift sayısı; pencereyi izleyen koşunun uzunluğu değişkendir.
- **Taslaktan fark:** uyum taslağındaki "en yüksek çeşitlilikli pencere" yerine md. 66e'nin sabit eşiği; 7 ile birleştirme önerisi (66e(c)) reddedildi.
- **Körlük:** 114 için değer hesaplanmadı (md. 66e).
- **Raporlanacaklar:** korpus p, ortalama mid-p, etki / GA (66j-13), uygun sûre sayısı, sûre başına değer ve null beklentisi, kollar, hüküm.

## §4 Aday 427 — uzunluk koşullu fâsıla sınıfı çeşitliliği: YALNIZ BETİMLEME (md. 66i)

- **Statü:** ana test yok; paydaya p girmez; raporda "koşulmadı (md. 66i); doğrulama yeri kontrol korpusu (md. 53d)". Payda 1040 değişmez.
- **Gerekçe (md. 66i):** keşif kaydı korpus taramasının tam listesini taşıyor (tek sınıflı 20+ ayetlik on sûre); keşif sûrelerini çıkarmak
  körlüğü geri getirmez; md. 57(3)'ün sûre etiketi permütasyonu "çeşitlilik uzunluktan bağımsız" null'unu sınar (zayıf null).
- **Keşif:** no 427 — 21: 112/112 N (ن 106 · م 6); 20: dört sınıf. Kayıt notu: "Bu bir ÖLÇÜM, aranarak bulunmadı … ama korpus
  karşılaştırması arandı."
- **Düşenler (md. 66i):** ikincil Mekkî/Medenî ölçüsü (`tablolar/nuzul.json` gerekmez); 427 ↔ 413 "birlikte tek test" önerisi (413 triyajdaki
  Y sınıfında kalır).
- **Betimleme içeriği:** md. 57(3)'te önceden yazılan "tek sûre artıkları (20, 21, 23) — betimleme; global eşiğe ulaşılamaz (en küçük
  p ≈ 1/114)". Artığın dayandığı entropi tabanı, regresyon biçimi ve betimlemede etiket permütasyonu p'si verilip verilmeyeceği kararlarda
  tanımlı değil [YENİ-3].
- **Dışlananlar:** 20 mukattaa ayeti (20:1 dahil — sûre 20'nin dizisi 66k ile değişir).

## §5 Aday 466 — uzun sûrenin tek sınıfta kalması: YALNIZ BETİMLEME (md. 66i)

- **Statü:** ana test yok; paydaya p girmez; raporda "koşulmadı (md. 66i); doğrulama yeri kontrol korpusu (md. 53d)". Payda 1040 değişmez.
- **Gerekçe (md. 66i):** keşif kaydı 50+ ayetli tek sınıflı altı sûrenin tam listesini taşıyor ("ARANARAK BULUNDU"); sûre etiketi permütasyonu
  zayıf null; 466'nın yönü 7'ninkine ters. Triyaj taslağındaki Markov null'u da kullanılmaz (66i seçenek (c) seçilmedi).
- **Keşif:** no 466 — 23 118/118 N (ن 114 · م 4).
- **Betimleme içeriği:** md. 57(3)'te önceden yazılan "sûre 23 tek sûre artığı — betimleme; global eşiğe ulaşılamaz (en küçük p ≈ 1/114)";
  md. 57(2)'nin ölçüleri (sınıf sayısı, baskın pay) sûre tablosu olarak. Betimlemenin kesin biçimi kararlarda tanımlı değil [YENİ-3].
  Not: ن/م ayrı kolunda (kol 4) 21 ve 23 tek sınıflı olmaktan çıkar (keşif kayıtlarındaki ن/م dağılımı).
- **Dışlananlar:** 20 mukattaa ayeti.

## §6 Aday 509 — baskın-dışı ayetlerin tek kuşakta yoğunlaşması (ANA TEST)

### 6.0 § Körlük notu (md. 66c) — yönetici

**Körlük ihlali (2026-12-06 21:48, yönetici).** md. 66d sorusuna hazırlık betiğinde ≥3 sınıflı sûre sayısıyla (md. 65 tanımı,
19 mukattaa hariç: 59) birlikte her sûrenin baskın-dışı en uzun koşusu (509 istatistiğinin ham değeri) hesaplandı; ilk 12'si
görüldü: 38 → 33 · 40 → 33 · 69 → 20 · 11 → 17 · 75 → 15 · 81 → 15 · 74 → 14 · 77 → 14 · 13 → 12 · 31 → 12 · 70 → 12 · 3 → 11.
Null ya da p hesaplanmadı. Kullanıcıya bildirildi. Bu sayılardan sonra alınan 509 kararları (66d, g, h, j-12, j-22) gerekçesini
ilkelerden aldı (66d: md. 66a ilkesi; 66g, h: matematikçi kartı, 66c okunmadan yazıldı). Matematikçi bu ön-kaydı yazarken 66c'yi
istemeden gördü (§0); 509 bölümü kararlardan aynen aktarıldı, denetçi md. 66 ile satır satır karşılaştırır. Öteki adayların
(7, 114, 427, 466, 1018, 1042) hiçbir istatistiği hesaplanmadı.

### 6.1 Tanım
- **Söyleniş (dar; md. 66g(a)):** "Kuşak sayısı ve sınıf geçişleri sabitken baskın-dışı ayetler tek kuşakta yoğunlaşır (en uzun koşu
  beklenenden uzun)." Hipotez kayıttaki iddiadan dardır; "bitişik toplanma" ve runs yalnız betimleme (ana null altında sabit).
- **Keşif:** sûre 24 sınıfları (`kafiye()`; md. 66b): 24:36 ل · 37 R · 38–39 ب · 40 R · 41 N (`z2.kafiye_kirik` işaretli) · 42–45 R · 46 N.
  md. 66b(a): kırık işareti yok sayılır (döngüsellik); kayıttaki "10 ayetlik kuşak" bu tanımla **5 + 4**'e iner, en uzun koşu 5.
  Ön-kayda aynen yazılır.
- **Birim ve kapsam:** ≥ 3 sınıflı sûreler (md. 65; her kolda kolun kendi sınıf tanımıyla yeniden sayılır — md. 66h). Ana kol sûre 24
  dışarıda (md. 66d(a)); "≥ 3 sınıflı sûre" kümesi ana kolda sûre 24 çıkarıldıktan sonraki kümedir. Mukattaa 20 ayet (66k).
- **Ölçü:** sûre içinde baskın sınıf(lar) dışındaki ayetlerin oluşturduğu en uzun bitişik koşu (ayet; baskın-dışı ayetler kendi aralarında
  sınıf ayrımı yapılmadan). Eşit en büyük sınıfların hepsi baskın (md. 66j-12).
- **Null (md. 57(3), 66g(a)):** ana çift koruyan karıştırma.
- **Yön:** tek yönlü, uzun.
- **Sûre başına (md. 66h, 66j-22):** mid-p = P(T* > t) + 0,5·P(T* = t), o sûrenin 420.000 çekiminin tamamına karşı (gözlenen dahil);
  değişkenliği olmayan sûre 0,5.
- **Birleştirme → tek p (md. 66h(c), 66j-22):** sûreler eşit ağırlık; korpus istatistiği = sûre başına mid-p'lerin ortalaması; ortak null
  420.000 tur, r. tur = her sûrenin r. çekimi; korpus p = ortalamanın küçük ucu: (#{r : ort. mid-p*(r) ≤ gözlenen} + 1) / 420.001.
- **Tohum:** `default_rng([509, sûre_no, kol])`; `PYTHONHASHSEED=0`; mukattaa çıkarılan yerde dizi bitişik (md. 66h).
- **Paydaya giren:** yalnız ana kolun tek korpus p'si (md. 66h).
- **Betimleme (payda dışı; md. 66h; kırılganı tetiklemez — md. 66p):** sûre başına mid-p, Σz ve NPC-Fisher birleştirmeleri, runs
  (baskın-dışı kuşak sayısı), bağımsız permütasyon kolu (2), sûre 24 içeride kolu (1; md. 66d'de "59 sûre" diye anılır — sayı kol başına
  yeniden sayılır, bkz. [YENİ-4]), ham `kafiye()` kolu (3), ن/م ayrı kolu (4), sûre 24 tek başına ("hipotezi doğuran gözlem").
- **Ana null'un sabitledikleri (md. 66g, 66j-23):** baskın-dışı kuşak sayısı (runs), baskın-dışı bitişik çift sayısı, ilk / son sembol.
- **Dışlananlar:** sûre 24 (ana); 20 mukattaa ayeti; < 3 sınıflı sûreler (kol başına).
- **Raporlanacaklar:** korpus p, ortalama mid-p ve null dağılımındaki yeri, etki / GA (66j-13), uygun sûre sayısı (kol başına), hüküm
  (66p; kırılgan uygulanmaz), betimleme tablosu.

## §7 Aday 1018 — sûre sonunda yeni sınıfa blok geçişi (ANA TEST)

- **Söyleniş:** Sûrenin son bloğu, sûrenin önceki kısmında hiç geçmemiş bir sınıfa kesintisiz geçişle biter; bu, sûre içi null'a göre
  beklenenden sık görülür.
- **Keşif:** 35:39–45 yedi ayet kesintisiz ا; 35:1–38'de ا yok.
- **Birim ve kapsam:** sûre. Ana kol sûre 35 dışarıda (md. 66f).
- **Ölçü (md. 66f(a), 66m):** son blok = sûre sonundaki maksimal koşu, uzunluğu L; önceki kısım = ilk n_s − L ayet; gösterge = 1 eğer L ≥ 3
  ve koşunun sınıfı önceki kısımda hiç yoksa; aksi hâlde 0. Uygunluk sabit: n_s ≥ 6 (her çekimde aynı küme). md. 66f(a)'daki "önceki
  kısım ≥ k" koşulunun gösterge içinde kalıp kalmadığı ve tek sınıflı sûrenin göstergesi [YENİ-7].
- **Null (md. 57(3), 66j-11):** ana döngüsel kaydırma (0 … n_s−1 düzgün; 420.000 çekim); baş–son yapay komşuluğu raporda sınır.
  Kol 2 çift koruyan karıştırma (son sembol sabit; kol aynen; raporda yazılır).
- **Yön:** tek yönlü, fazla.
- **Sûreler arası birleştirme → tek p (md. 66n):** korpus istatistiği = geçişli sûre sayısı G = Σ gösterge; ortak null (r. tur = her sûrenin
  r. çekimi); p = (#{r : G*(r) ≥ G} + 1) / 420.001.
- **Ana kol (0):** ana sınıf; sûre 35 dışarıda; uygun sûreler n_s ≥ 6.
- **Duyarlılık kolları (kırılganı tetikler):** kol 1 = sûre 35 içeride; kol 2 = çift koruyan karıştırma; kol 3 = ham `kafiye()`; kol 4 = ن/م ayrı.
- **Betimleme (md. 66f(a)):** L ≥ 5; "azınlık" (< %10) tanımı. Sûre 35 tek başına "hipotezi doğuran gözlem". Gözlenen / beklenen G.
- **Dışlananlar:** sûre 35 (ana); 20 mukattaa ayeti; n_s < 6 sûreler.
- **Körlük:** 1018 için değer hesaplanmadı (md. 66f).
- **Raporlanacaklar:** korpus p, gözlenen G ve null ortalaması, etki / GA (66j-13), kollar, hüküm (66p), betimleme.

## §8 Aday 1042 — kısa pencerede çok sınıf (ANA TEST)

- **Söyleniş:** k = 4 kayan pencerede (blok sınırından bağımsız, her başlangıç ayeti) dört ayetin dördü de farklı sınıftan olan (m ≥ 4)
  pencere oranı, sûre içi null'a göre fazladır.
- **Keşif:** 2:196–203 ب, ب, N, N, ق, R, ب, N; 2:200–203 dört ayette dört sınıf. Etiket: "okurken fark edildi, aranarak bulunmadı";
  "tek pencere — genelleme yok".
- **Birim ve kapsam (md. 66n, 66o):** her sûre; uygun sûre n_s ≥ 4 ve ≥ 4 sınıf (kol başına). Ana kolda sûre 2 tümüyle dışarıda (md. 66o).
- **Ölçü (md. 66n):** sûre değeri = m ≥ 4 olan pencere sayısı / sûredeki pencere sayısı (n_s − 3).
- **Null:** ana çift koruyan karıştırma (md. 57(3)); kol 2 bağımsız permütasyon.
- **Yön:** tek yönlü, fazla.
- **Sûreler arası birleştirme → tek p (md. 66n):** md. 66h yöntemi (sûre başına mid-p, eşit ağırlıklı ortalama, ortak null, ortalamanın
  küçük ucu; §3'teki biçim). [YENİ-1]
- **Ana kol (0):** ana sınıf; sûre 2 dışarıda.
- **Duyarlılık kolları (kırılganı tetikler):** kol 1 = sûre 2 içeride, ama 2:196–203'ten en az birini içeren pencereler sayılmaz (md. 66o;
  karıştırma ve maskenin uygulanışı [YENİ-8]); kol 2 = bağımsız permütasyon; kol 3 = ham `kafiye()`; kol 4 = ن/م ayrı.
- **Betimleme (md. 66n, 66o):** en uzun "her ayet farklı sınıf" koşusu (tanımı [YENİ-9]); k = 3 ve k = 5, eşik m = k (bu kollarda uygun sûre
  alt sınırı [YENİ-2]); kayıttaki "uzunluk eşli sûrelerle karşılaştırma" (biçimi [YENİ-9]); sûre başına oran ve mid-p tablosu.
- **Ana null'un sabitledikleri (md. 66j-23):** ardışık aynı-sınıf çift sayısı (k = 2 pencere çeşitliliği tamamen sabit, k = 3 kısmen);
  k = 4 pencere oranı değişkendir.
- **Dışlananlar:** sûre 2 (ana); kol 1'de 2:196–203'ü içeren pencereler; 20 mukattaa ayeti; uygun olmayan sûreler (kol başına sayıyla).
- **Raporlanacaklar:** korpus p, ortalama mid-p, etki / GA (66j-13), uygun sûre sayısı, sûre başına oran ve null beklentisi, kollar, hüküm,
  betimleme.

---

## §9 Girdi dosyaları ve parmak izleri

Koşudan önce, dondurma ile birlikte yazılır. md. 56h'deki T2 girdileri (değişmediği koşu öncesi `sha256sum` ile doğrulanır):
`tablolar/t2_tur/kume/U.json` 340f3681… · `tablolar/t2_triyaj.json` 46fc99eb… · `tablolar/t2_t3_ekleri.json` a430a686… ·
`bulgular/aday_bulgular.json` b8ef10d3… · `tablolar/t2_tur/kaynak/m_adaylar.json` 80d8c8f5… (tam değerler md. 56h).

Yer tutucular (koşu öncesi doldurulacak):
- `veri/kuran_veri.json` — SHA: ___
- `betikler/defter.py` — SHA: ___ (yalnız `kafiye()` kullanılır; dosya değişmez)
- `betikler/u08_sinif.py` — SHA: ___ (md. 66j-16)
- `tablolar/u08_sinif.json` — SHA: ___ (md. 66j-16)
- U08 test betiği — SHA: ___
- Bu ön-kayıt metni (dondurulan sürüm) — SHA: ___

(`tablolar/nuzul.json` md. 66i ile gereksiz.)

## §10 Sapma ve kapsam kaydı

**10.1 md. 65 ↔ md. 57(1) (2026-12-06 gece; kullanıcı "c").** md. 57(1) ana sınıf tanımını "`kafiye()` aynen" olarak koymuştu. md. 65 ile
ana kol sınıfı `kafiye()` + U+0653 silme olarak değişti ve mukattaa ayetleri ana kolda dışlandı; ham `kafiye()` duyarlılık koluna indi.
Gerekçe: `defter.py` `kafiye()` U+0653'ü silmiyor; `defter.json` `fs` alanında "ٓ" sınıfı 76 ayet (19 mukattaa + 57 gerçek ayet sonu: 55 → A,
2 → H), A kafiyeli kısa Mekkî sûrelerde yoğun (ör. 80:1 وَتَوَلَّىٰٓ "ٓ" sınıfı, A olmalı). Bilinen araç açığının ana kolda kanıt olmaması
amaçlandı. Sapma, hiçbir U08 istatistiği hesaplanmadan kaydedildi (md. 66c'deki 509 istisnası hariç; bkz. §6.0).

**10.2 md. 66k ↔ md. 65 — mukattaa listesi 19 → 20 ayet (2026-12-06 gece; kullanıcı "b").** md. 65'in 19'luk listesi yalnız "ٓ" sınıfına
düşen mukattaa ayetleriydi; 20:1 (طه) medde taşımadığı için H sınıfında kalıp listeye girmemişti. Karar: ölçüt ayet türüdür (besmele hariç
yalnız mukattaa harflerinden oluşan ayet), sınıf değil; 20:1 eklendi. md. 65 metninden kapsam düzeltmesidir. Teyit (yönetici, yalnız metin;
sınıf / sayı hesaplanmadı): bu tanıma uyan ayetler tam olarak 20'dir; 13:1, 27:1, 38:1, 50:1, 68:1 gibi mukattaa ile açılan öteki ayetler
devam eden metin taşır. Etki: sûre 20'nin dizisi bir ayet kısalır (427 betimlemesi ve sûre 20'nin bütün ana testlerdeki girdisi). Ham kol
(kol 3) dahil her kolda 20 ayet dışarıda (md. 66l).

**10.3 md. 66i — 427 ve 466 ana testten çıktı (2026-12-06 gece; kullanıcı "a").** md. 57(2)–(3) ile ana test olarak planlanan 427 ve 466
yalnız betimleme oldu; raporda "koşulmadı"; payda 1040 değişmez. 427'nin ikincil Mekkî/Medenî ölçüsü ve 427 ↔ 413 birlikte test önerisi
düştü. Gerekçe §4, §5. Hiçbir U08 istatistiği hesaplanmadan kararlandı.

**10.4 md. 66m — md. 66f(a)'ya ek (1018 "son blok").** "Son k ayet" okumasıyla keşfin kendisi başarısız olduğu için son blok = sûre
sonundaki maksimal koşu (L ≥ 3), uygunluk sabit n_s ≥ 6 olarak tanımlandı. Tanım açıklamasıdır; değer hesaplanmadan kararlandı.

**10.5 Triyaj taslaklarından farklar (sapma değil; karar defterinin önceliği).** 7: "fasila_tipi" → `kafiye()` sınıfı; 466: Markov null ve
ana test düştü (66i); 427: bootstrap null ve ana test düştü (66i); 509: hipotez darlaştı (md. 66g), kırık işareti yok sayılır (md. 66b);
114: "en yüksek çeşitlilik penceresi" → sabit eşik (md. 66e); 1018: döngüsel kaydırma ana null (md. 57(3)). Aile tanımı (U.json) değişmedi;
1042 eki md. 56g.

**10.6** (Dondurmadan sonra doğacak her değişiklik buraya gerekçesiyle eklenir; yukarıdaki metin değiştirilmez.)

---

## §11 Sürüm 0 açık noktaları — KAPANDI (md. 66i–p)

| # | Konu (sürüm 0) | Karar | Özü |
|---|---|---|---|
| 1 | 20:1 (طه) mukattaa | md. 66k ("b") | 20:1 dışlanır; liste 20 ayet; sapma kaydı §10.2 |
| 2 | Ham kolda mukattaa | md. 66l ("b") | tek etken: U+0653 silinmez, mukattaa dışarıda (kol 3) |
| 3 | 427 korpus istatistiği | md. 66i ("a") | 427 ana testsiz, yalnız betimleme |
| 4 | 427 ↔ 413 birlikte test | md. 66i | düştü; 413 Y sınıfında kalır |
| 5 | 427 / 466 keşif sûreleri | md. 66i | ana test yok; doğrulama kontrol korpusunda |
| 6 | 466 ölçü / null / 7 ile yön | md. 66i | 466 ana testsiz, yalnız betimleme |
| 7 | 114 pencere ve koşu | md. 66j-7 | hemen izleyen maksimal koşu; en büyük; yoksa 0; n ≥ 7 ve ≥ 5 sınıf |
| 8 | 114 / 1018 / 1042 birleştirme; 1042 istatistiği | md. 66n ("c") | 114, 1042 md. 66h; 1018 geçişli sûre sayısı; 1042 ana = m ≥ 4 oranı, n ≥ 4 ve ≥ 4 sınıf |
| 9 | 1042 Bakara dışlaması; k = 3 / 5 | md. 66o ("a") | sûre 2 ana kolda dışarıda; kol 1'de içeride, 2:196–203 pencereleri sayılmaz; k = 3 / 5 betimleme, m = k |
| 10 | 1018 son blok ve uygunluk | md. 66m ("a") | maksimal son koşu L ≥ 3; uygunluk n ≥ 6 |
| 11 | 1018 null teknik | md. 66j-11 | yapay komşuluk raporda; 420.000 çekim; kol 2 aynen |
| 12 | Baskın sınıf eşitliği | md. 66j-12 | eşit en büyüklerin hepsi baskın |
| 13 | Etki ve GA | md. 66j-13 | (gözlenen − null ort.) / null sd + ham fark; 2.000 bootstrap %95; 7'de Fisher-z |
| 14 | Tohum ve kol numaraları | md. 66j-14 | `default_rng([aday, sûre, kol])`; kol 0–5, 6+ betimleme; bootstrap `[aday, 9000+kol]` |
| 15 | 66h ilkelerinin aileye genişletilmesi; n_s | md. 66j-15 | evet; n_s = mukattaa çıkarılmış ayet sayısı |
| 16 | Sınıf tablosu | md. 66j-16 | `betikler/u08_sinif.py` → `tablolar/u08_sinif.json` |
| 17 | Karakter envanteri | md. 66j-17 | denetçi yalnız son karakter envanterini okur |
| 18 | Hüküm dili ve kırılgan | md. 66p ("a") | global eşik; duyarlılık kolları kırılganı tetikler, betimlemeler tetiklemez |
| 19 | 7 beklenen saflık | md. 66j-19 | E kesin; istatistik P − E |
| 20 | n ≥ 10 okuması | md. 66j-20 | ana kolda alt sınır yok; kol 5 |
| 21 | 427 Mekkî/Medenî | md. 66i | düştü |
| 22 | 509 NPC teknik | md. 66j-22 | 420.000 çekimin tamamına karşı (gözlenen dahil); ortalamanın küçük ucu |
| 23 | Ana null'un sabitledikleri | md. 66j-23 | raporda tek cümle; denetçi yapay veride sınar |

---

## §12 Sürüm 1'de bulunan yeni açıklar (dondurmadan önce karar gerekir)

Biçim: soru · seçenekler · yazarın eğilimi · gerekçe.

1. **[YENİ-1] md. 66j-22'nin (r. tur mid-p'si gözlenen dahil 420.000 çekime karşı) 114 ve 1042'ye uygulanışı.** md. 66n 114 ve 1042'ye
   "md. 66h yöntemi"ni veriyor; 66j-22 ise teknik ayrıntıyı yalnız 509 için yazıyor. (a) aynen 114 ve 1042'ye de uygulanır · (b) ayrı karar.
   **Eğilim (a):** 66n'nin "md. 66h yöntemi" ifadesi aynı hesaplamayı gerektirir; yalnız teyit.

2. **[YENİ-2] Betimleme kollarında uygun sûre alt sınırı.** 114'ün 5 / ≥ 4 ve 7 / ≥ 6 pencere kolları ile 1042'nin k = 3 ve k = 5 kollarında
   alt sınır yazılı değil. (a) ana kolun kuralının pencereye uyarlanması: 114'te n ≥ pencere + 1 ve ≥ eşik sınıf; 1042'de n ≥ k ve ≥ k sınıf ·
   (b) ana kolun uygun sûre kümesi aynen. **Eğilim (a):** (b)'de k = 5'te < 5 sınıflı sûreler sabit 0,5 verir (66n'nin "≥ 4 sınıf"
   gerekçesinin aynısı); betimleme olduğu için hüküm etkilenmez.

3. **[YENİ-3] 427 ve 466 betimlemesinin kesin biçimi.** md. 57(3) "tek sûre artıkları betimleme" diyor; 66i ana testi kaldırdı. Artık için
   entropi tabanı ve regresyon biçimi (H_s ~ n_s mi log n_s mi) ve etiket permütasyonu altındaki sıra / p'nin verilip verilmeyeceği tanımsız.
   (a) yalnız sûre tablosu (H_s, sınıf sayısı, baskın pay, n_s) ve sıralı liste; regresyon ve p yok · (b) (a) + log2 entropinin log n_s'ye
   doğrusal regresyon artığı ve 20, 21, 23'ün artık sırası (p yok) · (c) md. 57(3)'teki gibi p ≈ 1/114 çözünürlüklü etiket permütasyonu
   sıraları da. **Eğilim (b):** md. 57(3)'ün "artık" sözünü karşılar; p vermek ana test görüntüsü yaratır ve zayıf null'a dayanır (66i
   gerekçesi).

4. **[YENİ-4] 509 kol 1'in adı "59 sûre".** md. 66d'deki "59 sûre" sayısı md. 65 tanımıyla (19 mukattaa) sayılmıştı; 66k ile mukattaa 20 oldu
   ve sayı kol başına yeniden sayılır (66h). (a) kolun adı "sûre 24 içeride" olur, sayı koşuda yeniden sayılıp raporlanır · (b) "59 sûre"
   adı korunur. **Eğilim (a):** sayı tanımdan doğar, kol adı ona bağlanmamalı. (Yazar 66c'yi kullanmadan, yalnız 66d'deki sayıya bakarak yazdı.)

5. **[YENİ-5] 6+ betimleme kollarının numara ataması.** 66j-14 "6+ betimleme" diyor; hangi betimlemenin hangi numarayı aldığı yazılı değil
   (114: iki pencere kolu; 1018: L ≥ 5, azınlık; 1042: k = 3, k = 5, koşu, uzunluk eşli; 509: Σz, NPC-Fisher, runs…). (a) aday başına
   bu metindeki sırayla 6, 7, 8 …; analitik betimlemeler (çekim gerektirmeyenler) numara almaz · (b) aile genelinde tek tablo. **Eğilim (a).**

6. **[YENİ-6] Elenenler dosyası.** (a) `tablolar/elenenler.json`'a U08 etiketiyle eklenir · (b) ayrı `tablolar/elenenler_u08.json`
   (`elenenler_h1_kontrol.json` emsali). **Eğilim (b):** dondurulmuş `elenenler.json` değişmez; emsal var.

7. **[YENİ-7] 1018 göstergesinde "önceki kısım ≥ k" ve tek sınıflı sûre.** md. 66f(a) "yalnız önceki kısmı ≥ k ayet olan sûreler" diyordu;
   66m uygunluğu sabit n_s ≥ 6 yaptı ama göstergede n_s − L ≥ 3 koşulunu yeniden yazmadı. Tek sınıflı sûrede L = n_s, önceki kısım boştur
   ve "sınıf önceki kısımda hiç yok" doğru olur → gösterge her çekimde 1 (p'yi etkilemez ama G'yi şişirir). (a) gösterge koşuluna
   n_s − L ≥ 3 eklenir (66f(a)'nın devamı); tek sınıflı sûre ve L > n_s − 3 olan çekim 0 · (b) 66m aynen (önceki kısım boş olabilir).
   **Eğilim (a):** 66f(a)'nın açık koşulu 66m ile kaldırılmadı; (b) "yeni sınıfa geçiş" kavramını boş önceki kısım için anlamsız kılar.

8. **[YENİ-8] 1042 kol 1'de maske ile karıştırmanın ilişkisi.** 66o: "sûre 2 içeride ama 2:196–203'ü içeren pencereler sayılmaz".
   (a) karıştırma bütün sûre 2 dizisiyle; sayımda konum maskesi (2:196–203 konumlarına denk gelen pencereler her çekimde sayılmaz) ·
   (b) sekiz ayet karıştırmaya da girmez (iki parça ayrı dizi). **Eğilim (a):** çift koruyan karıştırma tek dizi ister; (b) 66o(c)'de
   reddedilen "diziden çıkarma"ya yaklaşır.

9. **[YENİ-9] 1042 betimlemelerinin tanımı.** (i) "en uzun 'her ayet farklı sınıf' koşusu": (a) ardışık m = 4 pencerelerinin en uzun
   zinciri (ayet cinsinden: zincirdeki pencere sayısı + 3) · (b) içinde hiçbir sınıfın tekrarlanmadığı en uzun bitişik ayet dizisi;
   **eğilim (b)** (kayıttaki söyleyişe daha yakın, k'dan bağımsız). (ii) "uzunluk eşli sûrelerle karşılaştırma": (a) her sûrenin oranının
   n_s'si en yakın ± 2 sûrenin oran ortalamasıyla farkı, tablo olarak, p yok · (b) yapılmaz. **Eğilim (a)**, p'siz; betimleme olduğu için
   dar tutulur.
