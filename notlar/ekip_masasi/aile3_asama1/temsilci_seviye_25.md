# Temsilci — kriptoloğun dört açık sorusunun seviyelendirilmesi (Mercek Oturum 25, 2026-12-09)

Temsilci (`.claude/agents/temsilci.md`; CLAUDE.md "Onay seviyeleri", md. 58c). **Bu belge karar değildir.** Seviye ve kart taslağıdır; Seviye 2–3 işler kullanıcıya gider.
Temsilci uzmanların yerine öneri üretmez: aşağıdaki seçenekler kartı biçimlendirmek içindir, kriptolog / matematikçi kart gitmeden önce düzeltebilir.
Kur'an verisi üzerinde ölçüm yapılmadı; kapı / güç koşusu başlatılmadı. Commit / push yapılmadı.

**Okunan:** kapanış `notlar/OTURUM_2026-12-09_KAPANIS.md` (Bekleyen 1–2) · ön-kayıt `notlar/ONKAYIT_aile3_asama1.md` sürüm 4.2 (günlük Bölüm 3 U-1…U-8; §3.3; §6.2; §8.1;
§8.3; §8.5; §9.2 K6 (v); §13 madde 1a / 2b; §17 ön şartlar) · KARARLAR md. 106–119 · `betikler/aile3_t3_kapi.py` (kapı-1, SHA256 `68e5f4e5…3c650`, yeniden hesaplandı, eşit) ·
`kriptolog_surum4_betik_plani.md`.

**Durum:** denetçinin kapı dosyası denetimi sürüyor (GEÇER yok). U-4 ve U-6'yı matematikçi ve denetçi henüz görmedi (ön-kayıt günlüğü Bölüm 3 başlığı).

---

## 0. Özet tablo

| Soru | Seviye | Kapı dosyasını değiştirir mi? | Kart |
|---|---|---|---|
| (i) U-4 (K6 Markov çekiliş düzeni) ve U-6 (güçte parça boyu ağırlığı, D3 tek akış) | **2** | (a) seçilirse hayır; (c) seçilirse evet | Kart 18 (toplu) |
| (iii) S3 / S4 doğrulama satırları V-1 hükmüne girsin mi | **2** | (a) hayır (bugünkü kod); (b) / (c) evet (`guc_birlestir_fn` / `GUC_HUCRELER`) | Kart 18 (toplu) |
| (iv) `aile3_t3.py` sürüm 4 çekirdeği kapı dosyasından içe aktarsın mı | **2** | **(a) seçilirse EVET** (aşağıda §4: kanca sorunu); (b) hayır; (c) evet | Kart 19 |
| (ii) Kur'an kipinde ilk ayet başlangıç harflerinden kısaysa | **2** | (iv)'e bağlı: içe aktarma seçilirse kural kapı dosyasındaki `k6_markov_vekil`'e yazılmalı → evet | Kart 20 |

**Seviye 1 olan yok.** Dördü de ön-kayıt tanımı ya da dondurulacak betiğin tanımıdır (md. 58c Seviye 2: "ön-kayıt tanım kararları"); hiçbiri md. 58c'nin Seviye 1 listesinde
(kayıt, SHA, salt okur denetim, diff ile doğrulanmış belge düzeltmesi, sonucu etkilemeyen araç onarımı, ekip masası turu) değil. Ayrıca dördünde de "denetçi GEÇER" şartı bugün yok.
Seviye 3'e çıkaran bir şey görülmedi: ön-kayıt donmadı (sapma değil), gerçek koşu / dondurma / iptal yok. (iii) md. 113'te kullanıcının onayladığı V-1'in **kapsam** yorumudur;
md. 113 Seviye 2 toplu onaydı → Seviye 2.

**Kota:** kullanıcıya tur başına ≤ 3 kart → dört soru üç karta sığdırıldı (Kart 18 toplu: U-4 + U-6 + S3/S4). Kart numaraları taslaktır (son kart 17, md. 119); yönetici sabitler.

**Sıra uyarısı (bağlayıcı kural md. 119 / §13 madde 2b'den çıkan; temsilci yorumu değil):** dört kartın bazı seçenekleri kapı dosyasını değiştirir. Kapı koşusundan **sonra**
kapı dosyası değişirse kapı koşusu geçersiz olur (yeniden koşmak Seviye 3). Bu yüzden üç kartın hepsi **kapı koşusundan önce** yanıtlanmalı; kapı dosyasını değiştiren bir seçenek
seçilirse dosya kapı-2 olur ve denetçi o farkı yeniden denetler. Önerilen akış (yönetici sıralar): denetçinin kapı raporu (U-4 / U-6'yı kapsıyor, Bekleyen 1) → Kart 18–20 →
gerekirse kapı-2 + dar denetim → kapı koşusu.

---

## 1. (i) U-4 ve U-6 — Seviye 2

**Kısa özet.**
- **U-4** (§9.2 K6 (v) uygulama tanımı): K6 Markov tarafında bir sûrenin B vekili tek tohum akışından çekilir. Ön-kayıt metni "vekil vekil, her vekilde ayetler mushaf sırasıyla"
  diyor. Kod bunu **parti içi vektörleştirilmiş** düzenle yapıyor: 250'lik partide bütün (vekil, ayet) satırları birlikte harf harf ilerler, her adımda etkin satırlar için tek
  `random(·)` çekilir; satır sırası vekil-büyük. Kriptolog: ayetler koşullu bağımsız olduğu için **dağılım lafzi sıralı çekilişle aynı, akış farklı** (sayılar başka çıkar,
  istatistiksel olarak eşdeğer). §6.2 (3) parti kuralı ("vektörleştirme değişikliği akışı değiştirir ve betik SHA'sıyla donar") zaten bu tür seçimin SHA ile donacağını söylüyor.
  Kapıda K6 kol kapısını (koşul 9), Kur'an'da K6 kolunu etkiler.
- **U-6** (§8.3 uygulama tanımı): güç ölçümünde (1) D3 metni tekrar başına **tek akış** olarak üretilip parçalara kesilir (kapıda D3 parça başına üretiliyor — U-3);
  (2) 114 parça boyu ağırlığı (alt 12) tekrar başına **bir kez** çekilir ve her hücrede gömülmüş metnin harf sayısına **ölçeklenir** (S4 uzunluğu değiştirir; aynı tohumu hücre başına
  yeniden kullanmamak için, B5 tekillik); (3) dil başına 14 hücre (12 + S3 / S4 doğrulama satırı).

**Seviye 2 gerekçesi:** ikisi de ön-kayda yazılmış uygulama tanımıdır ve sayısal sonucu (akışı / güç hücrelerini) belirler → "ön-kayıt tanım kararı". "Sonucu etkilemeyen araç onarımı"
sayılamaz: dağılım aynı olsa da gerçekleşen sayılar değişir. Ayrıca matematikçi ve denetçi görmedi → Seviye 1 şartları (denetçi GEÇER) zaten yok.

**Kapı dosyası:** bugünkü kod U-4 / U-6'yı yazıldığı gibi uygular. (a) seçilirse **değişmez**; (c) (lafzi sıralı çekiliş) seçilirse `k6_markov_vekil` değişir → kapı-2 → yeniden denetim.

## 2. (iii) S3 / S4 doğrulama satırları ve V-1 hükmü — Seviye 2

**Kısa özet.** §8.3 sürüm 0'dan beri "S3, S4 yalnız ρ = 0,10'da doğrulama satırı" diyor (git fb35a106, e6cf17ff, 96544099'da aynı satır). Sürüm 4.2 (U-6) buna "§8.1 hükmü
bunlara da yazılır, 'doğrulama satırı' işaretiyle" ekledi; kod (`guc_birlestir_fn`) S3 / S4 satırlarına da `V1_hukum` ("dışlar" / "bilgisiz") yazıyor ve `dogrulama_satiri: true`
işaretini koyuyor. §8.5 tablosu bugün S3 ve S4 için "**hayır**" (null sonuç bunları dışlamaz) diyor; §13 madde 3'e göre §8.5 güç ölçümünden sonra §8.1 kuralıyla doldurulur.
Yani V-1 hükmü S3 / S4'e yazılırsa ve ≥ 0,80 çıkarsa §8.5'teki "hayır" satırı "evet"e dönebilir.

**Seviye 2 gerekçesi:** V-1 md. 113'te kullanıcı tarafından (Seviye 2, toplu) onaylandı; S3 / S4'ün V-1'e girip girmemesi bu onaylı kuralın kapsamını belirler → ön-kayıt tanımı.
Ön-kayıt donmadığı için sapma (Seviye 3) değil.

**Kapı dosyası:** (a) değişmez (bugünkü kod). (b) `guc_birlestir_fn` değişir; (c) `GUC_HUCRELER` değişir → ikisinde de kapı-2 + yeniden denetim (güç kodu kapı dosyasında olduğu için,
md. 119 gereği kapı koşusundan önce).

## 3. Kart 18 taslağı (toplu; Seviye 2) — U-4, U-6, S3 / S4

> **Kart 18 — Kapı dosyasının üç uygulama tanımı (Seviye 2; toplu onay olabilir).**
> Kapı dosyası yazılırken kriptolog üç ayrıntıyı ön-kayda ekledi. Üçü de sonuç görülmeden yazıldı; denetçinin kapı raporu [rapor adı — yönetici doldurur] bunları gördü / görmedi.
> 1. **U-4 — K6 karşılaştırma metinlerinin çekiliş sırası.** Metin "her karşılaştırma metni sırayla, içinde ayetler sırayla" diyor; kod bütün karşılaştırma metinlerini partide birlikte,
>    harf harf ilerletiyor. Dağılım aynı, rastgele sayıların sırası farklı (kodla birlikte donar).
>    *Örnek (sentetik):* 99 karşılaştırma metni × 3 ayet. Lafzi sıra: 1. metnin 1. ayetinin bütün harfleri, sonra 2. ayeti … Kod: 297 satırın hepsinin 1. harfi, sonra 2. harfi …
> 2. **U-6 — güç ölçümünde metin ve parça boyları.** D3 dili güçte tek uzun metin olarak üretilip parçalara kesilir; parça boyu oranları tekrar başına bir kez çekilir ve her denemede
>    metnin uzunluğuna ölçeklenir.
> 3. **S3 / S4 — doğrulama satırları.** Yerel yoğun bozulma (S3) ve sözcük ikamesi (S4) ρ = 0,10'da ölçülür. Bunlara da "dışlar / bilgisiz" hükmü (V-1: güç alt sınırı ≥ 0,80)
>    yazılsın mı? Bugün §8.5 bu ikisi için "dışlamaz" diyor.
>
> (a) **Üçü yazıldığı gibi onaylansın** (U-4 vektörleştirilmiş sıra; U-6 tek akış + ölçekleme; S3 / S4'e V-1 hükmü "doğrulama satırı" işaretiyle yazılır) — kapı dosyası değişmez.
> (b) **Madde madde sorulsun**: her biri için ayrıca seçenek gelir (aşağıda) — kapı koşusu yanıtlara kadar bekler.
> (c) **Denetçi ve matematikçi U-4 / U-6'yı gördükten sonra sorulsun** — kapı koşusu bekler.
>
> Kriptoloğun eğilimi: (a) (üçünü yazan; sürüm 4.2 metni ve kod buna göre). Yöneticinin eğilimi: [yönetici doldurur]. Denetçi: [kapı raporundan].
>
> Sade: Bilgisayarın rastgele sayıları hangi sırayla çektiği, deneme metinlerinin nasıl kesildiği ve iki "kontrol satırına" da not verilip verilmeyeceği — sonucu değil, ölçüm düzenini belirleyen üç ayrıntı.

**(b) seçilirse madde madde seçenekler (taslak):**
- U-4: (a) vektörleştirilmiş sıra (kod aynen) · (b) lafzi sıralı çekiliş (kod değişir, kapı-2; hız farkı ölçülmedi) · (c) matematikçi görüşünden sonra.
  Sade: Aynı zarları farklı sırayla atmak — sonuçların dağılımı aynı, tek tek sayılar farklı.
- U-6: (a) tek akış + bir kez çekilen boylar, ölçekli (kod aynen) · (b) D3 güçte de kapıdaki gibi parça başına üretilir (kod değişir, kapı-2) · (c) matematikçi görüşünden sonra.
  Sade: Deneme metnini bir kerede yazıp parçalamak mı, parça parça yazmak mı.
- S3 / S4: (a) V-1 hükmü yazılır, "doğrulama satırı" işaretli; ≥ 0,80 çıkarsa §8.5 satırı "evet" olabilir (kod aynen) · (b) yalnız güç ve alt sınır yazılır, hüküm yazılmaz;
  §8.5'te "hayır" sabit kalır (kod değişir, kapı-2) · (c) S3 / S4 güç ölçümünden çıkarılır, 12 hücre (kod değişir, kapı-2; güç süresi kısalır, ölçülmedi).
  Kriptolog eğilimi (a) (U-6 metni). Sade: İki kontrol satırına da "bu gizleme biçimini dışlar / dışlamaz" notu verilsin mi, yoksa yalnız sayıları mı yazılsın.

---

## 4. (iv) `aile3_t3.py` sürüm 4 çekirdeği kapı dosyasından içe aktarsın mı — Seviye 2

**Kısa özet.** §3.3 ve kapı dosyası başlığı: "Öneri (kriptolog; karar değil): Kur'an kipi çekirdeği kapı dosyasından içe aktarır → kapının sınadığı kod Kur'an'da koşan kodla bayt aynı
olur; o zaman kapı dosyası Kur'an koşusunun da bağımlılığıdır ve değişmez." Seçilmezse Kur'an kipi kendi kopyasını taşır ve öz-sınamayla bayt eşitliği gösterir (kapının sürüm 3.2'ye
yaptığı gibi).

**Temsilcinin doğruladığı engel (gözlem, öneri değil):** kapı dosyası körlük kancasını **modül düzeyinde** kuruyor (`sys.addaudithook(_kanca)`, satır 113). Audit kancası
süreçten kaldırılamaz. Deneme (`/tmp`'den, Kur'an dosyası açılmadan): `import aile3_t3_kapi` sonrası `open("notlar/YAPILACAKLAR.md")` → `PermissionError: KÖRLÜK …`.
Yani `aile3_t3.py` kapı dosyasını **olduğu gibi** içe aktarırsa aynı süreçte `veri/` ve `tablolar/` dosyalarını açamaz, Kur'an kipi çalışmaz. (a) seçilirse kapı dosyasında
küçük bir değişiklik gerekir (ör. kancanın yalnız kapı / güç / öz-sınama kiplerinde kurulması) → **kapı-2 + yeniden denetim, kapı koşusundan önce**. Modül globallerini dışarıdan
yamayarak kancayı aşmak ise körlüğü Kur'an sürecinde delmek olur (denetçiye bırakılır). Bu engel §3.3'te yazılı değil; denetçiye ve kriptoloğa iletilmeli.
(Deneme `betikler/__pycache__/` üretti; silindi.)

**Seviye 2 gerekçesi:** ön-kayıt §3.3'te "öneri, karar değil" olarak duruyor; dondurulacak iki dosyanın ilişkisini ve parmak izinin kapsamını (§13 madde 6) belirler. md. 119'da dosya
bölme "yönetici teknik kararı" sayılmıştı; içe aktarma da teknik görünebilir, ama (1) md. 58c Seviye 1 listesinde yok, (2) kapı dosyasını değiştirmeyi gerektiriyor, (3) denetçi
GEÇER yok → şüphede bir üst seviye: **Seviye 2.**

**Kapı dosyası:** (a) **evet** (kanca) · (b) hayır · (c) evet.

> **Kart 19 — Kur'an kipi kapının sınadığı kodu mu kullansın? (Seviye 2)**
> Kapı dosyası T3'ün çekirdeğini (karşılaştırma metni üretimi, sayım, karar) içinde taşıyor. Kur'an'da koşacak dosya (`aile3_t3.py` sürüm 4) henüz yazılmadı.
> *Örnek:* yok (kod düzeni). Bilgi: kapı dosyası bugün yüklendiği anda "Kur'an dosyası açılamaz" kilidini bütün süreçte kuruyor; olduğu gibi içe aktarılamaz.
>
> (a) **Kur'an kipi çekirdeği kapı dosyasından alır** — sınanan kod ile koşan kod tek ve aynı; kapı dosyasında kilidin yalnız kapı kiplerinde kurulması için küçük değişiklik gerekir (kapı-2, yeniden denetim, kapı koşusundan önce); kapı dosyası gerçek koşunun da parmak izine girer.
> (b) **Kur'an kipi kendi kopyasını taşır** — kapı dosyası değişmez; kopyanın kapıdakiyle aynı çıktıyı verdiği öz-sınamayla bayt düzeyinde gösterilir (kapının sürüm 3.2'ye yaptığı gibi).
> (c) **Çekirdek üçüncü bir dosyaya ayrılır, ikisi de oradan alır** — tek kaynak; kapı dosyası değişir (kapı-2), bir dosya daha parmak izine girer.
>
> Kriptoloğun eğilimi: (a) (§3.3). Yöneticinin eğilimi: [yönetici doldurur]. Not: (a)'daki kilit değişikliği kriptoloğun önerisinde yazılı değildi; temsilci denemesiyle görüldü.
>
> Sade: Kapıda sınanan motor ile Kur'an'da çalışacak motor aynı parça mı olsun, yoksa aynı olduğu kanıtlanmış ikiz mi.

---

## 5. (ii) Kur'an kipinde ilk ayet başlangıç harflerinden kısaysa — Seviye 2

**Kısa özet.** §9.2 K6 Markov tarafı iki kural koyuyor: (ii) sûrenin ilk ayeti gözlenen **ilk iki sembolden** başlar; (i) her ayetin **son iki harfi sabittir**. İlk ayetin harf sayısı
n_v için gövde n_v − 2 harftir. İlk iki sembol ikisi de harfse ve n_v − 2 < 2 ise iki kural çakışır. n_v ≤ 2 ayet zaten bütünüyle sabittir; bu yüzden çakışma **yalnız ilk ayeti tam
3 harf olan ve ilk sözcüğü en az 2 harf olan** sûrelerde doğar (aritmetik; kod satır 735–738). Kapıda olmaz (D3v'de her ayet ≥ 8 harf); kapı kodu bu durumda `NotImplementedError`
ile durur. Ön-kayıt: "Kur'an kipinde kural ayrıca yazılır (sonuç görülmeden)." Henüz kriptolog önerisi yok.

**Gözlem (aritmetik, öneri değil):** n_v = 3 iken ilk iki harf (kural ii) ve son iki harf (kural i) birlikte ayetin üç harfinin hepsini gözlenene bağlar. Yani iki kuralı da bozmadan
mümkün tek sonuç "bu ayet karşılaştırma metninde gözlenenle aynı kalır"dır; öteki seçenekler kurallardan birini o ayet için gevşetir.

**Seviye 2 gerekçesi:** K6 tanımındaki bir boşluğun doldurulması → ön-kayıt tanım kararı. Ön-kayıt donmadı → sapma değil.

**Kapı dosyası:** (iv)'e bağlı. (iv)(a) ya da (c) seçilirse K6 Markov kodu kapı dosyasından gelir → kural kapı dosyasındaki `k6_markov_vekil`'e yazılmalı → **kapı-2**; bu yüzden (ii)
kapı koşusundan **önce** yanıtlanmalı (kapı çıktısı değişmez — D3v'de durum doğmaz — ama SHA değişir ve md. 119 gereği sonradan değişiklik kapıyı geçersiz kılar).
(iv)(b) seçilirse kural yalnız `aile3_t3.py`'nin kopyasına yazılır, kapı dosyası değişmez.

> **Kart 20 — K6'da sûrenin ilk ayeti çok kısaysa (Seviye 2).**
> K6 kolunda karşılaştırma metni üretilirken her ayetin son iki harfi sabit tutulur ve sûre gerçek metnin ilk iki harfiyle başlar. İlk ayeti yalnız üç harf olan bir sûrede bu iki
> kural ayetin bütün harflerini sabitler; kuralın bu durumu yazılı değil.
> *Örnek:* 2:1 **الٓمٓ** — "Elif, Lâm, Mîm." (ilk iki harf ا ل, son iki harf ل م: üç harfin hepsi sabit). [Yönetici: rasm-2 harf sayısını ve etkilenen sûreleri kriptoloğa
> doğrulatsın — temsilci Kur'an verisini okumadı; aynı türden olası örnekler 26:1 / 28:1 طسٓمٓ.]
>
> (a) **Bu ayet karşılaştırma metninde gözlenen hâliyle kalır** (iki harften kısa ayetlerin kuralı üç harfe genişler; iki yazılı kural da bozulmaz).
> (b) **İlk ayet ikinci ayetle birlikte tek parça gibi üretilir** (başlangıç kuralı korunur, ilk ayetin son iki harf sabitliği o sûrede düşer).
> (c) **Kriptolog ve matematikçi kural önerisini yazdıktan sonra sorulsun** (kapı koşusundan önce).
>
> Kriptoloğun eğilimi: henüz yazılmadı (ön-kayıt yalnız "Kur'an kipinde ayrıca yazılır" diyor). Yöneticinin eğilimi: [yönetici doldurur].
>
> Sade: Yalnız üç harften oluşan açılış ayetlerinde (ör. Elif-Lâm-Mîm) karşılaştırma metni bu ayeti değiştiremez; bunu açıkça "değişmez" diye mi yazalım, yoksa kuralı o ayet için mi gevşetelim.

---

## 6. Seviye 1 kayıt taslağı (koşullu)

Dört sorunun hiçbiri Seviye 1 değildir; temsilci onaylamaz. Seviye 1 kapsamında yalnız **"üç kartın 'bekliyor' olarak kayda alınması"** (md. 58c: "bir kartı 'bekliyor' olarak kayda
alma") kalır. Taslak metin:

`temsilci onayı (md. 58c yetkisiyle) — Aile 3 Aşama 1 Kart 18 (U-4 + U-6 + S3/S4, toplu), Kart 19 (çekirdeğin içe aktarılması), Kart 20 (K6 ilk ayet istisnası) "bekliyor" olarak kayda alındı; seviye 2; kapı koşusundan önce sorulacak — öneren: kriptolog (kapanış 2026-12-09 Bekleyen 2), denetçi: GEÇER — **KOŞULLU**`

**Şartların durumu:** (1) uzman önerisi — VAR (kriptoloğun dört sorusu, kapanış notu). (2) denetçi GEÇER — **YOK** (kapı dosyası denetimi sürüyor; kartların metni denetçiden
geçmedi) → **koşullu**: denetçi kapı raporunda bu kartların gidebileceğini yazarsa geçerli olur. (3) itiraz — bilinen itiraz yok; matematikçi U-4 / U-6'yı görmedi.
Bu kayıt yalnız "bekliyor" işaretidir; hiçbir seçeneği onaylamaz.

## 7. Yöneticiye notlar
- Kapı dosyasını değiştirebilecek seçenekler: Kart 18 (b) / (c) alt seçenekleri, Kart 19 (a) / (c), Kart 20 (a) / (b) [(iv)(a) ya da (c) ile]. Kriptoloğun eğilimleri birlikte
  seçilirse (Kart 18 (a), Kart 19 (a)) kapı dosyası **yine değişir** (kanca) ve Kart 20'nin kuralı da aynı değişikliğe girmelidir → tek seferde kapı-2.
- Kanca bulgusu (§4) denetçinin süren kapı denetimine iletilmeli; "körlük kancası izin listesi" zaten denetim kapsamında (kapanış Bekleyen 1).
- İŞ B (anahtar denetimi tabanı) ayrı kayıtta: `notlar/temsilci_onaylari.md` T25-1.
