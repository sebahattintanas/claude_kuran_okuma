# Kriptolog — Okuma 2 şeması, tur 3 (2026-12-08)

Öneridir, bulgu değildir. İstatistik hesaplanmadı; Okuma 1 kayıtlarına bakılmadı; sûre 37 kullanılmadı. Metin `metin_taban.metin()` (md. 83).

## 1. Sorulara yanıt
**Dilbilimci: tanım grafı için rastgele anahtar.** İki önerinin ikisi de tek başına yetmez:
- *Lemma etiketlerini karıştırmak* grafın biçimini değiştirmez, yalnız adları değiştirir. Bu yüzden "X merkezde" iddiası için zayıf kalır. Merkezliği büyük ölçüde sıklık belirler; uzak kenarlar konkordansla "bütün geçişler" olarak geldiği için bu etki daha da güçlenir.
- Önerim dört kontrol kolu. (i) **Sıklık / DP eşleşik merkezler:** aday lemmanın merkezliği, aynı sıklık ve yayılım bandındaki lemmalarla karşılaştırılır (md. 71l havuz usulü). (ii) **Tetik kaydırma:** kalıp tetikleri aynı sûre içinde, aynı POS koşuluyla rastgele konumlara taşınır. Bu, grafın ne kadarının tetik mekaniğinden geldiğini gösterir. (iii) **Derece korumalı yeniden bağlama** yalnız graf düzeyindeki iddialar (modülerlik, göbek yapısı) için kullanılır. (iv) **Birlikte-geçiş tabanı:** aynı ayette birlikte geçiş grafı. Tanım grafının merkezleri bununla aynıysa tanım katmanı bilgi katmıyordur. Bu kol en sert sınavdır.
- Ek: `bulus: hafiza` kenarları birincil graftan çıkar. Merkez tanımı `merkez_katalogu.json`'a önceden girer (M-7 "tanım grafı merkezi": tanım önce, kimlik sonra).

**Korpus dilbilimci: işaret sözcük listesine mi (K), sözdizimine mi (E) bağlı?** Kalıplar işlev sözcükleri ve sözdizimsel çerçevelerdir (يَسْتَوِى، بَلْ، لَٰكِنْ، مِنَ…إِلَى، أَمَّا…وَأَمَّا). Klasik Arapçada geneldirler ama morph etiketine bağlıdırlar, yani `yontem_sinif` = E. Tıbâk ve mukâbelede kural yalnız çerçeveyi (و ile bağlı paralel öğe, aynı vezin) tetiklemeli; zıtlık sözlüğü kullanılmamalı. Zıtlık yargısı okuyucunundur. Çıkan kutup listesi `icerik_sinif` = K'dır.

**Matematikçi: uç türü kümesi kapalı mı; kip kapı alanı mı?** Kapalı olabilir: {karsit, derece, gecis, ara} + üç eksik değer. `diğer` yalnız pilotta açık kalır, pilottan sonra eklenen tür sapma sayılır. `kip` çok etiketlidir (MASI-α) ve kapı alanı değildir. Ama `kip ∋ yemin` ve K-SORU, yeni bir koşullu alanı açar: `cevap_araligi` (token aralığı | `hazf`).

**Dilbilimciye (tur 2 sorum, öneri):** 39:9 هَلْ يَسْتَوِى ٱلَّذِينَ يَعْلَمُونَ وَٱلَّذِينَ لَا يَعْلَمُونَ "Bilenlerle bilmeyenler bir olur mu?" ayetinde aynı lemmanın olumsuzu bir uçtur. Kutup kimliği sıla fiilinin lemmasıdır: {عَلِمَ, عَلِمَ + `olumsuz`}. Kavram kaydında `islev: karsit` ve `uc_id` yazılır.

## 2. §7 sınır çözümleri
- **Karşıtlık tek yerde: katılıyorum, bir düzeltmeyle.** Taslaktaki "dilbilimcinin karşıt kenarları uç katmanına girdi olur" cümlesi dilbilimcinin B6 maddesini taşıyor (uç kaydı sûre sonunda kenarlardan çıkar). Bu, Q-10 (a) ile çelişir. Önerim:
  - Uç kaydı ayet anında yazılır.
  - `kavram_bag.jsonl`'da `karsit` türü kenar olmaz.
  - Token işlevi `karsit` ancak geçerli bir `uc_id` ile birlikte yazılır; doğrulayıcı bunu iki yönde de denetler.
- **Kozmik `uc`: kısmen katılıyorum.** Kozmoloğun alanı bir çift değil, tek ayetin konum sınıfıdır (başlangıç / son / üst / alt …). Bu değerler metnin işaretinden değil, dışarıdan verilmiş bir sınıflamadan gelir. Aynı adı taşırsa md. 84b'deki "uç" kavramıyla karışır. Önerim: alanın adı `kozmik_kutup` olsun; çift varsa `uc_id` ile bağlansın. Örnek, 3:190: وَٱخْتِلَٰفِ ٱلَّيْلِ وَٱلنَّهَارِ. Tıbâk onaylanırsa uç kaydı {لَيْل, نَهَار} oluşur; kozmoloğun `cift` (gece/gündüz) alanı da bu `uc_id`'yi gösterir.

## 3. Matematikçinin H1 > H2 > H3 önerisi: uyumlu
Uç birimi sırasız lemma çiftidir. Hizalama düzeyleri:
- **H1:** aynı ayet + aynı çift + kutup token aralıkları kesişiyor.
- **H2:** aynı çift, pencere içinde başka tokenlar.
- **H3:** kök düzeyinde çift.

Sınır farkı (kutup aralığı Jaccard) ayrı raporlanır. Kat 1 adayları kuralla üretildiği için iki okuyucuya ortaktır ve kapalı bir evren oluşturur. Bu yüzden onay / ret için κ (PABAK) kullanılır. Dice / F1 yalnız `el_ek` uçları için gerekir. Çok sözcüklü kutupta (sıla) baş lemma sıla fiilidir. Örnek 92:5 / 92:8: فَأَمَّا مَنْ أَعْطَىٰ … وَأَمَّا مَنۢ بَخِلَ → {أَعْطَى, بَخِلَ}, `iki_grup`.

## 4. Taslağa somut düzeltmeler
1. §1: "`kenarlar.jsonl` (tanım bağlantıları, uç çiftleri)" → "`kavram_bag.jsonl` (tanım) + `uc.jsonl` (uç kaydı; şemaları ayrı)". Ayrıca `dis_notlar` / `dis_not` adı tekleştirilsin.
2. §3 Kavram satırına eklenecek: "`islev: karsit` ⇒ `uc_id` zorunlu".
3. §3 Mercek satırı: "`uc`" → "`kozmik_kutup` (+ isteğe bağlı `uc_id`)".
4. §3 Uç satırına eklenecek: "tıbâk / mukâbele ön-dolgusu yalnız sözdizimsel çerçevedir, zıtlık sözlüğü yoktur. `pencere` ayet anında {ayet, ±3}; `pasaj` değerini blok sonunda betik yazar." Pasaj sınırı ayet anında henüz donmamıştır; böylece döngüsellik kapanır.
5. §3 Anlatı satırına eklenecek: "`cevap_araligi` (kapı: yemin, K-SORU)". `konusan: Allah` K sınıfıdır, kontrol parçasında "uygulanamaz" yazılır (korpus D5).
6. §5'e eklenecek: "anlatı ön-dolguları gösterilmez; uç Kat 1 işaretleri ve 🜂 tetikleri gösterilir (açık kural, md. 85e)". Şu an iki ilke çelişkili okunabiliyor.
7. §4'e eklenecek: uç hizalaması (madde 3) ve uç kaydında `kaynagi_tanidi`.
8. Yeni §6a: `merkez_katalogu.json` şemayla birlikte donar (M-1…M-7). Her merkezin kontrol kolu (sıklık eşleşik) önceden yazılır.

## 5. Kuyruk
- **Q-2:** seçenekler değişmez. (a)'nın metnine eklenecek: "kalıplar sözdizimsel (yöntem E); zıtlık sözlüğü yok; kutuplar K".
- **Q-10:** çakışma açıkça yazılmalı. (a) ayet anında (kriptolog, taslak §7) · (b) sûre sonunda, karşıt kenarlardan (dilbilimci B6) · (c) okuma sonu. Eğilimim (a): sûre sonunda yazmak pencere bağlamını kaybettirir ve tefsir belleğini artırır.
- **Q-11:** (a) kalır. ±N okumadan önce sabitlenmeli; önerim N = 3 (uç penceresiyle aynı), pilot verisine bakılmadan. Bu değer matematikçinin onayına bağlıdır.
