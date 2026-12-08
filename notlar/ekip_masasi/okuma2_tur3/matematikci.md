# Okuma 2 şeması, tur 3 — matematikçi (2026-12-08)

Öneridir, karar değil. Okunanlar: taslak 0.1, `KUYRUK_okuma2.md`, tur 2'nin altı kartı. Kur'an üzerinde sayım/istatistik yok; ilk okuma kayıtları açılmadı; örnekler 37 dışından.

## 1. Sorulara yanıt
**Dilbilimci.** (i) `anlam_no` açılışı bir çataldır: sonradan kavram düzeyinde kurulacak her test, ayrımın nerede açıldığına duyarlı olur. Kapatma: birincil analiz birimi **lemma** (anlam_no birleştirilmiş); anlam_no yalnız ikincil kol. Açılış kuralı donar: her anlam için ≥ 2 tanık ayet, en az biri ayet içi işaretli (B3 kalıbı ya da i'râb farkı); karar sûre sonunda, gerekçe + SHA zinciriyle. Açılan anlam sayısı betikle raporlanır. Çok anlamlı lemmalarda anlam_no uyumu koşullu κ ile ölçülür. (ii) Kenar uyumu: **Dice/F1** birincil (Jaccard bunun tekdüze dönüşümü, ek bilgi vermez). Eşleşme: kaynak aralığı kesişir + baş lemma aynı + hedef lemma aynı + hedef adres aynı (±0). Eşleşen kenarlarda `kalip`, `islev`, `mesafe` için koşullu κ. **Uzak** bağlantılarda konkordans evreni kapatır (lemmanın bütün geçişleri listelenir); orada nominal α/κ kurulabilir. `bulus=hafiza` kenarları ayrı tabloda.
**Kriptolog.** (i) Uç uyum birimi: çift; ayrıntı §3. Kutup sınırı farkı eşleşmeyi bozmaz (baş lemma yeter); sınır uyumu ikincil olarak token-örtüşme oranıyla raporlanır. (ii) Çok değerli `kip`: Krippendorff α, **MASI** uzaklığı. Söz birimi sınırları okuyucular arasında farklı olacağı için kip **tokenlara izdüşürülür** (her token, içinde bulunduğu söz biriminin kip kümesini alır), α token düzeyinde hesaplanır, bootstrap ayet kümeli. Sınır uyumu ayrıca: sınır F1 (±0 ve ±1 token). (iii) M-1/M-2: yöntem olarak havuz kurulabilir, ama ben ikisini de baştan **betimleme** öneririm. M-1 lafız sıklık dağılımının en uç noktasında, md. 71l'deki DP eşleşik eşi yok. M-2 el kodlu `rab_gonderge` alanına dayanıyor, havuzdaki kontrol lemmalarının eşdeğer el alanı yok; ölçü asimetrik kalır.
**Kozmolog — `kacirilan` duyarlılığı.** Karışık kör örneklem: tetiksiz ayetlerden n₀ + tetikli ayetlerden n₁, karıştırılmış. Denetçi tetik listesini görmeden "fiziksel evren öğesi / zaman birimi var mı" sorusunu donmuş sınıf ölçütüne göre yanıtlar. Tetikli koldaki isabet denetçinin kendi duyarlılığını (d) verir; tetiksiz koldaki oran p̂ kaçırılanı verir. Tetik duyarlılığı = T / (T + N₀·p̂/d), kümeli bootstrap ile GA. Boyut: n₀ = 300 (sıfır bulunursa %95 üst sınır ≈ %1), n₁ = 100. Tohum `[2026, 12, 8, 3, 2]`, sûre uzunluğu tabakalı. Bu bir ölçüm, test değil.
**Korpus dilbilimci.** Uyum yalnız `kodkitabi_surum`, hizalama betiği SHA'sı ve girdi paketi SHA'sı iki okuyucuda da aynıysa hesaplanır. Uzunluk tabakası gerekli: birimin token sayısı üçlülerine göre ayrı uyum, özellikle kontrol parçasında.

## 2. Gizli altın küme: hata yakalama duyarlılığı
- **Küme:** tarama çerçevesi bir doğal deney: `kesin` = pozitif, `dogru` = negatif, `tartismali` = dışarıda (ayrı tablo). Böylece hem **duyarlılık** hem **yanlış alarm oranı** ölçülür.
- **İsabet tanımı (donar):** katı: okuyucunun `irab_islev`'i donmuş işlev→hâl tablosuyla hâle çevrilir ve hâl = altın. Gevşek: `morph_suphe ∈ {hâl}`. `irab_islev` her tokenda zorunlu olmadığı için gevşek tanım birincil, katı tanım ikincil. Çerçeve tokenları okuyucuya **işaretlenmez** (işaretlemek sızıntı olur); çerçeve dışı `hâl` itirazlarının oranı da raporlanır.
- **Kestirim:** okuyucu A için tüm metin, okuyucu B için kendi örneklemi. Wilson GA + sûre kümeli bootstrap (B = 10.000). Pilotta pozitif sayısı < 30 ise "kestirilemedi". Okuma bitmeden hesap yok.
- **Altın kümenin denetimi:** 15/15'lik mevcut örneklemin iki yönlü %95 alt sınırı 0,78'dir; yetmez. Öneri: başka bir dilbilimci ajan, ilk taramayı görmeden 60 `kesin` + 60 `dogru` vakayı kör tahlil eder; vakalar R1–R6 / ELLE kurallarına göre tabakalıdır, tohum `[2026, 12, 8, 3, 1]`. Ölçüt: 0 hata, yani kesinlik alt sınırı ≈ 0,95. Hata çıkarsa altın küme düzeltilir ve duyarlılık iki altınla raporlanır.
- **Sızıntı:** `IRAB_TARAMA_*.md`, `irab_tarama_oneri.json`, `irab_tarama.py` yasak listesine girer.
- **Bağlı kural:** son veride okuyucunun i'râbı ile `morph_duzeltme` çelişirse ikisi de yazılır, sayımlar (b) katmanıyla yapılır.

## 3. Tek uç uyum ölçüsü: Uç-F1(H1)
Kanonik kayıt: u = (ayet, işaret türü, {L_a, L_b} + olumsuz bayrakları, ilişki, yön). Kutup lemmaları kapalı envanterden alınır.
- **H1:** aynı işaret tokenı ve aynı sırasız lemma çifti. **H2:** aynı pencere ve aynı çift, farklı işaret. **H3:** aynı kök çifti. Ayet içinde Macar eşlemesi.
- **Birincil:** Uç-F1 = 2·|H1| / (|A| + |B|).
- **Ayrıştırma:** (a) Kat 1 tetiklerinde onay/ret κ (evren kapalı; yaygınlık uçtaysa PABAK); (b) `el_ek` Dice; (c) H1 eşleşmelerinde `iliski` ve `yon` için koşullu κ; (d) Kat 3 birleştirmelerinde B-cubed F.
- Hizalama betiği sentetik veriyle sınanır ve pilottan önce donar.

## 4. Pilot başarı eşikleri (son liste)
Genel: (1) doldurma ≥ %98; (2) `belirsiz_*` ≤ %15 (%25'in üstü yeniden tanım); (3) uyum bantları (< 30 birim: bant yok); (4) hizalanamayan ≤ %5; (5) sızıntı 0; (6) kuyruk ≤ 1 kart ve ≤ 10 paket maddesi / 100 ayet; (7) süre.
Alana göre:
- **Dil:** `meal_hiza` kapsamı %100; doğrulayıcı reddi 0.
- **Kavram:** K-DİĞER ≤ %10. Denetçi örnekleminde `anma` → başka işlev düzeltmesi ≤ %10. `hafiza` oranı raporlanır.
- **Anlatı:** söz sınırı F1 (±1) ≥ 0,80.
- **Uç:** kör çift kolu pilotta zorunlu; rastgele çiftlere "karşıt" deme ≤ %10.
- **Kozmik:** `tetik_gecerli` bandı; `benzemeyen_yanlar` ≥ 2 %100; yasak ifade 0.
- **Metin:** manifest doğrulama %100; `kaynagi_tanidi` dolu %100; tanıma oranı yalnız raporlanır.
- **Soyağacı:** zorunlu meta %100; üreticisiz alan 0.
- **Kullanıcı:** anlaşılırlık ortancası ≥ 2/3.

## 5. Taslağa düzeltmeler
- §3 Kavram: "`anlam_no`" → "+ birincil analiz lemma düzeyinde; açılış kuralı (≥ 2 tanık, biri ayet içi işaretli) donar".
- §4 sonuna: "Uç: Uç-F1(H1) birincil (§3 tur 3). Kip: MASI-α token izdüşümüyle. Uyum ancak aynı kod kitabı, hizalama ve girdi SHA'sıyla hesaplanır."
- §4 "pilotta 18 blok" → "18 blok; küme sayısı az olduğundan BCa ve yalnız betimleme".
- §6 "7 başarı eşiği (kartta)" → tur 3 §4'teki liste açıkça yazılır.
- §6 kozmolog notu → "İlk okumada 37'yi okuyan hiçbir uzman pilotta okuyucu ya da hakem olmaz".
- §7 Morph → tur 3 §2 tasarımı; tarama dosyaları sızıntı listesine.
- §8'e: `kacirilan` karışık örneklem betiği, altın küme denetim betiği, kör çift betiği.

## 6. Kuyruk itirazları
- **Q-7 (a):** 20 ayetle kullanıcı–okuyucu uyumu kestirilemez; pilotun amacı anlaşılırlıktır. Bunu yazalım. Kullanıcının hangi alanları kodlayacağı belirtilmezse 5 dk eşiği tutmaz. Öneri: anlatı + uç + meal yargısı. Kullanıcı ajan çıktısını görmeden okur.
- **Q-8 (a):** seyrek alanlar (uç, kozmik) için tabakalar betik çıktısından okumadan önce kurulmalı. Aşırı örneklenen tabakalar uyumda ağırlıklandırılır; ağırlık kuralı ön-kayda girer. "700–840" bir güç varsayımıdır, kesin değil.
- **Q-2 (a):** kör çift kolu "sonradan" değil, pilottan itibaren.
- **Q-11 (a):** N okumadan önce sayı olarak yazılsın (öneri ±3).
- **Q-3, Q-1, Q-9:** (a) bu turun eklemeleriyle.
- Ötekilerde ölçüm itirazım yok.

## Özet
- `anlam_no` bir çataldır: birincil birim lemma, açılış kuralı donar.
- Kenar ve uç uyumu Dice/F1 ile ölçülür; kapalı evrenlerde (konkordans, Kat 1 tetikleri) κ/α kullanılır.
- Tek uç ölçüsü: Uç-F1(H1), dört alt bileşenle.
- Kip için MASI-α, token izdüşümüyle; M-1/M-2 baştan betimleme.
- Altın küme hem duyarlılığı hem yanlış alarm oranını verir. Altının kendisi 60 + 60 kör vakayla denetlenir; 15/15'in alt sınırı 0,78.
- Kozmik duyarlılık: karışık kör örneklem, denetçi duyarlılığıyla düzeltilir.
- Q-7 / Q-8: kabul, kullanıcı alan seti ve tabaka ağırlıkları belirtilerek.
