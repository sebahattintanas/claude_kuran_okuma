# Kriptolog kartı — Aile 3 Aşama 1 T3 kapı-2 sonucuna yanıt (matematikçi kartı `matematikci_kapi_sonuc.md`)

Kriptolog, 2026-12-10, Mercek Oturum 25 (kripto hattı). Girdi: `ciktilar/aile3/t3_kapi_onkayit.json` (kapı-2 `46f666cf…`, kök 94, R0 = 500, B = 99), matematikçi kartı,
`notlar/ONKAYIT_aile3_asama1.md` sürüm 4.3.1 §5.1, §6.1–6.4, §8.2 (DONMADI), KARARLAR md. 71e, 106–124, kendi kartım `kriptolog_kapi_2.md`.
**Kur'an verisi açılmadı** (`veri/` ve `metin_taban` çağrılmadı); gerçek koşu, yeni sentetik koşu, yeni tohum yok. Bu kart için çatal 0: tek yaptığım çıktı JSON'unun
`tekrarlar` alanlarından sayıları yeniden saymak. Kapı dosyası, ön-kayıt, defter ve okuma kayıtları değişmedi. Commit / push yok (yönetici yapar).
Bölüm 1 ölçüm onayı + görüş; bölüm 2–3 keşif ve öneri (bulgu değil); bölüm 4 yalnız bağlam paragrafı (kart değil). Örnek ayet: ön-kayıttaki uyum örneği 33:35;
Arapça ve meal yönetici tarafından `metin_taban.metin(33, 35, "ana")` ve `okuma_metni.json`'dan eklenmeli (ben Kur'an verisini açmadım).

```
KART kriptolog-kapı-sonuç   (Aile 3 Aşama 1, kapı-2 yanıt turu)
Fikir          : Kapı, "şifresiz düz metin" modelinin (iki null) kısa gecikmelerde Arapça türü uyumlu dilleri taklit edemediğini gösterdi;
                 bu T3'e değil, düz metin vekili kullanan bütün harf akışı testlerine (ELS dahil) ait bir yöntem sınırıdır.
Alan / kavram  : kriptanaliz — "rastgele anahtar" yerine "rastgele düz metin" kontrolü; Kasiski / Friedman sütun eşleşmesi; McKay vd. (1999) ELS dersi
İşlemsel tanım : t3_kapi_onkayit.json kosullar.*.tekrarlar (r_M, r_S, P_M, P_S, kesisim); başka alan yok
Kontrol        : bölüm 1 (yeniden sayım); bölüm 3'teki her null önerisi kendi sentetik dil kontrolüyle
Null model     : bölüm 3 (N1–N4)
Etiket         : sayılar ölçüm (kapı çıktısı); bölüm 2–3 çıkarımları "aranırken bulundu" değil, "kapı sonucu görüldükten sonra yazıldı" (çatal 1, matematikçinin sayımıyla aynı)
Ne kanıtlamaz  : Kur'an'da sözcükler arası uyumun büyüklüğünü, T3'ün Kur'an'da ne vereceğini, Arapçanın D3b'ye ne kadar benzediğini (hiçbiri ölçülmedi)
Maliyet        : bu kart hazır çıktıdan; önerilerin maliyeti bölüm 3'te
Yanıtlar       : (matematikçi, denetçi — sonraki tur)
```

---

## 1. Sayılar, seçenekler, eğilim

### 1.1 Sayıları onaylıyorum (bağımsız yeniden sayım)
`kosullar.*.tekrarlar` alanlarından kendi sayımım (her koşulda 500 tekrar, B = 99):

| k | Koşul | Kesişim YA | Σ(max(r_M, r_S) + 1) · p_∩ ort. | Markov p ≤ 0,05 | Sözcük p ≤ 0,05 | p_M ort. | p_S ort. |
|---|---|---|---|---|---|---|---|
| 1 | D1 | 20 | 24 130 · 0,483 | 48 | 37 | 0,411 | 0,420 |
| 2 | D2 | 17 | 27 110 · 0,542 | 32 | 28 | 0,492 | 0,480 |
| 3 | D3 | 16 | 25 485 · 0,510 | 144 | 32 | 0,221 | 0,494 |
| 4 | D3b | **106** | **8 419 · 0,168** | 500 | 186 | **0,010** | 0,168 |
| 5 | D3c | 18 | **11 030 · 0,221** | 500 | 166 | **0,010** | 0,221 |
| 6 | het 0,15 | 14 | 27 822 · 0,556 | 29 | 23 | 0,494 | 0,507 |
| 7 | het 0,3 | 22 | 27 404 · 0,548 | 43 | 32 | 0,462 | 0,508 |
| 8 | D3c iskelet | 20 | **11 518 · 0,230** | 500 | 141 | **0,010** | 0,230 |
| 9 | D3v | 16 | **22 008 · 0,440** | 500 | 42 | **0,010** | 0,440 |

Matematikçinin 1.1 ve 1.2 tablolarıyla **birebir aynı**. Sözcük null'unun reddettiği tekrarlarda P*_S modu D3b 6 (101), D3c 6 (91), k8 6 (79), D3v 6 (16) — 1.4 ile tutarlı.
Matematikçinin kartında açıkça yazmayan bir ayrıntı: uyumlu dört dilde **p_M ortalaması tam 0,010**, yani 2 000 tekrarın hepsinde r_M = 0 — gözlenen S her seferinde 99 Markov
vekilinin hepsinin üstünde. Markov null'u bu dillerde "sınırda liberal" değil, **tamamen bilgisiz**: kesişim kararını orada fiilen sözcük null'u + `kat_P` verir.
Ayrıca D1'de Markov tek başına 0,096 (CP 0,072–0,125): en basit dilde bile hafif liberal (betimleme; kesişim 0,040'ta kaldı).

### 1.2 Seçenekler ve eğilimim
- **(b) hayır.** Matematikçiyle aynı gerekçe: düşen sınıf mekanizma bakımından Arapçanın sınıfı; daraltma kapıyı düşen koşulları atarak geçirir.
- **(c) evet, şimdi.** Kapı tasarlandığı işi yaptı; kayıt cümlesine katılıyorum. Bir ek istiyorum: kayıtta "D3c / k8'de (i)'nin geçmesi kalibrasyon değil, iki null'un P*'larının
  rastlantıyla farklı periyotlara (7 ve 6) düşmesidir" cümlesi açıkça yer alsın. `kat_P` bir kalibrasyon aracı değildir; Arapçada iki P* aynı yere düşerse D3b tablosu tekrarlanır.
- **(a1) şartlı evet, ayrı sürümle.** Matematikçinin dört şartına (yeni kök, önceden yazılmış yeni uzun erimli uyum dili, 9 koşul korunur, güç yeni istatistikle) üç şart ekliyorum:
  (5) **tek null kapısı:** her uyumlu dilde iki null'dan en az birinin **tek başına** kalibre olduğu ayrıca gösterilmeli (tek null YA ≤ 37 / 500 ve p ort ≥ 0,468). Kesişimin
  güvencesi "biri geçerliyse"dir; bu kapı o "biri"nin hiç olmadığını gösterdi. Yeni kapı bunu varsaymasın, ölçsün.
  (6) yeni uzun erimli dilin **erimi önceden bir sayıyla** yazılsın (ör. uyum 1–2 sözcük atlayarak; harf cinsinden d ≈ 10–25) ve D_MIN'in bu erime göre konumu kapıdan önce
  söylensin; aksi hâlde D_MIN = 21 seçimi bir kez daha veriye bakılarak ayarlanmış olur.
  (7) yeni kapı d'ye göre ayrışmış özet (gözlenen c_d − vekil ortalaması, d = 1..100, koşul başına ortalama) kaydetsin — bu kapı tutmadığı için D_MIN = 21'in neden tuttuğu ya da tutmadığı okunamıyor.
- (a2), (a3): matematikçiye katılıyorum, önermiyorum (gerekçe bölüm 3'te; N1 (a2)'den farklıdır).
- **Eğilimim: (c) şimdi; devam istenirse (a1) yukarıdaki 7 şartla.** Uzun vadede en güçlü null N4'tür (karşılaştırmalı T3, kontrol korpusu; bölüm 3) — bu (a1)'in yerine değil,
  Aşama 3 için ayrı bir öneri.

### 1.3 Kendi sicilim (dürüst)
"İki null D3b'de birlikte yanılabilir" öngörüm (sürüm 1 günlüğü, §6.3) yön olarak doğru çıktı. Ama md. 109'da (b) komşu sınıf kipini ben de önerdim ve uyumun "≈ %85–90'ını
taşır" kestirimini savundum; ölçülen kalıntı (m_6^S = +2,29, YA 0,212) bu kestirimin büyük ölçüde iyimser olduğunu gösteriyor. Ayrıca md. 108'de `kat_P`'yi ben önerdim; kartta
"ortak kör noktayı ayırmaz" dedim, ama D3c'deki "kurtarma"nın tamamen rastlantısal olacağını öngörmedim. Bu kartın öngörüleri de bu sicille okunmalı.

---

## 2. Rastgele-anahtar gözüyle: iki null'un birlikte yanılması ne demek

### 2.1 T3 için
Kriptanalizde Kasiski / Friedman testi "düz metin şifresizken eşleşme oranı nedir" sorusuna **bilinen bir dilin istatistiğiyle** yanıt verir; anahtar periyodu, düz metnin kendi
düzenini aşan bir fazla olarak okunur. Bizim iki null bu "bilinen dil istatistiği"nin yerine geçen iki **düz metin üreticisi**dir. Kapı şunu gösterdi: uyum taşıyan dillerde
ikisi de d ≈ 4–8'deki (bir–iki sözcük boyu) eşleşme fazlasını üretemiyor. Kriptolog açısından bunun anlamı:
1. **Kısa periyotlar ile dilin kendi yapısı aynı gecikme bandında yaşar.** P = 2..10 için A_P'nin ilk katları tam bu banttadır. Düz metin modeli bu bandı taşımadıkça T3'ün
   "desteklendi" sonucu "şifre izi" ile "modelin taşımadığı dil yapısı"nı ayıramaz. Bu bir eşik ya da B meselesi değil, **ayırt edilebilirlik** meselesidir.
2. **Sonuç yalnız bir yönde okunabilir hâle gelir:** null liberal olduğunda "desteklenmedi" hâlâ bilgilidir (güç ölçüldüyse), "desteklendi" bilgisizdir. Matematikçinin (b) için
   söylediği bu, aslında bütün kısa gecikmeli harf testleri için geçerlidir.
3. **Kurtarıcı "faz" fikri işe yaramaz** (bu kart yazılırken düşündüğüm, çatal olarak sayıyorum): Friedman sütun IC'si (metni P sütuna bölüp her sütunun IC'si) faz kilitli bir
   şifreyi daha iyi görür, ama beklenen değeri Σ_k c_{kP}'ye bağlıdır; kısa katlarda aynı tümseği taşır. Faz kilidinin dil yapısından tek gerçek farkı **uzak gecikmelerdedir**
   (dil uyumu birkaç sözcükte söner, sabit fazlı bir şema bütün katlarda sürer). Bu, (a1)'in mantığını destekler; DMAX'ı 100'ün ötesine taşımak ayrı bir tasarım çatalı olur
   (yalnız kayıt; önermiyorum, çünkü kapı sonucu görüldükten sonra akla geldi ve ayet başına faz yenileyen şemalarda gücü düşürür).

### 2.2 Aile 3'ün bütünü ve başka yollar (etkilenme sırası, öngörü; hiçbiri ölçülmedi)
| Yol | Null (kayıtlı ya da planlı) | Bu kapının etkisi |
|---|---|---|
| **ELS (md. 71e; ayrı aile, md. 106b)** | harf karıştırma + Markov yüzey metni | **Doğrudan.** Atlama s'de bir ELS eşleşmesi s, 2s, … gecikmelerindeki harf birlikteliklerine bağlıdır. Harf karıştırma Markov-2'den de zayıftır (sözcük içi yapıyı da yok eder). Hedef sözcük sık biçim harflerinden (ا ل م ن و ي ت) oluşuyorsa ve atlama küçükse (≲ 25), uyum ve şablon tümseği eşleşme sayısını null'un üstüne itebilir → **iki null da liberal olabilir**. ELS ön-kaydı açılırsa D3b / D3c / k8 / D3v aynı kapıya girmeli; daha güçlü öneri bölüm 3 N3 (sahte anahtar null'u). |
| T4 koşullu entropi + karıştırma farkı (Aşama 3) | Markov sahte, karıştırma | Doğrudan: Markov-2'ye karşı koşullu entropi farkı uyumlu dillerde kesin "anlamlı" çıkar (D3b'de r_M = 0 / 500'ün entropi karşılığı). Ön-kaydı aynı kapıyı almalı (matematikçinin (c) uyarısı). |
| T15 kayan pencere yerel anomali | Markov sahte | Doğrudan; ayrıca pencere taraması uyumun yerel yoğunlaştığı yerleri (liste ayetleri, 33:35 türü) "anomali" diye işaretler. |
| T7 konumsal anahtar sözcük / kümelenme | sözcük karıştırma, Poisson | Dolaylı: sözcük karıştırma kümelenmeyi her doğal dilde reddeder (bilinen); bu kapı yeni bir şey eklemez, ama "karıştırma null'u = doğal dil" varsayımının tekrar yanlış olduğunu hatırlatır. |
| T5 sıkıştırma / NCD | karıştırma | Dolaylı; kontrol korpusuyla karşılaştırmalı kurulduğu sürece etkilenmez. |
| T2 Friedman IC, T1 harf frekansı | sûre permütasyonu, kontrol korpusu | Etkilenmez (düz metin üreticisi kullanmaz). |
| K-3 merkez-agnostik motor, U08, Aile 2 | eşleşik havuz, fâsıla null'ları | Etkilenmez: bunlar metni sabit tutup **merkezi / etiketi** değiştirir (aşağıda bu ayrımın önemi). |

**Genel ders (kriptolog):** iki tür kontrol var. (i) **Sahte metin:** anahtar sabit, metin bir üreticiyle yeniden yazılır — üretici dilin bütün ilgili yapısını taşımalı; Arapça için
harf düzeyinde bunu sağlayamadığımızı bu kapı gösterdi. (ii) **Sahte anahtar:** metin sabit, anahtar (aranan sözcük, merkez, periyot şeması) eşleşik tuzak anahtarlarla değiştirilir
— dil yapısı her iki tarafta aynı olduğu için kendiliğinden kontrol edilir. K-3 ve md. 71i (eşleşik havuz) (ii) türüdür ve bu kapıdan etkilenmez. WRR (1994) ELS çalışmasının null'u da
(ii) türüydü (ad–tarih eşleştirmelerinin permütasyonu); McKay, Bar-Natan, Bar-Hillel ve Kalai (1999, *Statistical Science*) çürütmeyi null'u değil, **listenin ve sayma kuralının
esnekliğini** göstererek yaptı. Yani (ii) dil sorununu çözer ama çatal sorununu çözmez; ön-kayıt ve tam sayım şartı aynen kalır.

---

## 3. Daha güçlü null önerileri (keşif; hiçbiri bulgu değil, hiçbiri denenmedi)

Her öneri için "hangi sentetik dilde kalibre olur" sütunu **öngörü**dür; sicilim §1.3'te. Kapı sonucu görüldükten sonra yazıldıkları için hepsi çatal sayımına girer (çatal 1'in alt dalları).

### N1 — k'lı komşu sınıf karıştırma (uShuffle k = 3) + inceltilmiş sınıf
- **Tanım:** md. 109 kipinin genellemesi: sûre içinde komşu sınıf **üçlülerinin** sayıları korunur (sınıf ikilileri üzerinde de Bruijn çizgesi, Wilson + Euler; Jiang vd. 2008 k-let
  karıştırma), sonra sınıf içi permütasyon. Sınıf: (ال_var, son iki harf, boy bandı ≤ 3 / 4–5 / ≥ 6). Kesin permütasyon testi olarak kalır.
- **(a2)'den farkı:** (a2) yalnız sınıfı inceltir; kalıntının bir bölümü ikinci sözcüğe uzanan uyumdan gelebilir (D3b'de d = 12–13'te +1 SS). N1 hem sınıfı hem erimi büyütür.
- **Kalibrasyon öngörüsü:** D3b / D3c / k8 / D3v'de tek null olarak **kalibre olma olasılığı orta** (uyum mekanizması sınıfa tamamen girerse); bir sözcük atlayan yeni uzun erimli dilde
  k = 3 ile muhtemelen evet, iki atlayanda hayır. **Asıl risk güç:** sınıf × üçlü kısıtı Ω(x)'i küçültür, kısa sûrelerde vekil gözlenenin kopyasına yaklaşır (K6'nın sorunu).
  Önce **karışma ölçüsü** (token başına ortalama yer değiştirme, hiç yer değiştirmeyen token oranı) sentetikte raporlanmalı.
- **Maliyet:** yeni fonksiyon + düzgünlük öz-sınaması (kaba kuvvet, md. 109'daki 432 diziliş sınamasının k = 3 sürümü); koşu ≈ 1,5–2 × (b) → kapı ≈ 30–35 saat. Orta.

### N2 — ayet / blok karıştırma (kendi-kendine blok yeniden örnekleme)
- **Tanım:** sûre içinde **ayetlerin sırası** düzgün permüte edilir (ayet içi her şey yerinde; kesin permütasyon testi). Sentetik dillerde ayet sınırı yalnız D3v'de var; öbürlerinde
  önceden sabit boyda (ör. 12 token) blok, dairesel blok bootstrap (kesin değil).
- **Kalibrasyon öngörüsü:** erimi blok boyundan kısa **her** uyum biçiminde kalibre (D3b, D3c, k8, D3v, uzun erimli dil — erim < blok olduğu sürece). Bu bakımdan en sağlam null.
- **Bedel:** blok içindeki şifre eşleşmeleri de korunur → güç yalnız bloklar arası çiftlerden gelir; d gecikmesinde bloklar arası çift oranı ≈ d / L_blok. Uzun ayetli sûrelerde
  P ≤ 10 için güç ≈ 0 beklenir. **Karar null'u olarak önermiyorum**; kalibrasyonu güvenilir bir **tanı kolu** (betimleme) olarak öneririm: üç null'un ayrışması "fazla nerede
  yaşıyor (ayet içi / ayetler arası)" sorusunu yanıtlar. Ayet sınırı Kur'an'da kayıtlı yapıdır; körlük için ayet boyları zaten §11'de görülmüş sayılır mı — denetçiye sorulmalı.
- **Maliyet:** düşük (permütasyon + sentetik blok tanımı); koşu ≈ sözcük null'u (serbest) kadar.

### N3 — sahte anahtar null'u (ELS ve "Kur'an içinden anahtar" için; T3'e uymaz)
- **Tanım:** metin sabit; aranan sözcük listesi, **aynı metinden** harf sayısı, harf bileşimi sıklığı (ör. listedeki her sözcüğün harflerinin metin sıklıkları çarpımı ±%10) ve
  uzunluğu eşleşik tuzak sözcüklerle (K ≥ 99) değiştirilir; istatistik gerçek liste için ve her tuzak liste için aynı kuralla sayılır; p = (r + 1)/(K + 1). Havuz kuralı md. 71i
  (kriptolog eşleştirmesi) mantığıyla, harf düzeyine uyarlanmış.
- **Kalibrasyon öngörüsü:** sentetik dillerin **hepsinde** kalibre (dil yapısı gerçek ve tuzak listeye aynı etki eder), yeter ki eşleştirme ölçütü hedef sözcüğün eşleşme sayısını
  belirleyen özellikleri (uzunluk, harf sıklığı, iç harf ikilileri) taşısın. Sentetikte sınanabilir: D3b'ye ELS gömmeden tuzak listeyle yanlış alarm, gömerek güç.
- **Ne kanıtlamaz:** listenin kendisinin "anlamlı" seçildiğini (WRR / McKay dersi; liste dış kaynaktan ve önceden, md. 71e).
- **Maliyet:** ELS sayacı + havuz kurucu; yeni betik, orta. Yalnız ELS ön-kaydı açılırsa (Seviye 2 / 3 ayrı karar).

### N4 — karşılaştırmalı T3: "rastgele düz metin" yerine "gerçek düz metin" (kontrol korpusu; md. 53d)
- **Tanım:** aynı T3 istatistiği (aynı rasm-2 hattı) Kur'an'da ve önceden seçilmiş Arapça kontrol metinlerinde (korpus dilbilimcinin tasarımı); soru "Kur'an'ın A_P profili kontrol
  metinlerinin dağılımından ayrışıyor mu" olur. Kriptanalizdeki en eski kontrol budur: düz metin istatistiğini modelden değil, **aynı dilde yazılmış şifresiz metinlerden** almak.
- **Kalibrasyon öngörüsü:** sentetikte "aynı dil, farklı metinler" kurgusuyla (D3b'den 20 bağımsız metin, birine şifre gömülü) kalibre olur; gerçek kalibrasyon kontrol
  korpusunun türdeşliğine bağlıdır (tür / dönem / kafiye farkı yeni karıştırıcıdır — nesir mi, şiir mi, seci mi; metin tarihçi ve korpus dilbilimci).
- **Bedel:** soru değişir ("şifre var mı" → "Arapça metinlerden farklı mı"); Aşama 1'in Kur'an içi çerçevesinden çıkar, Aşama 3'e aittir. "Desteklendi" yine şifre demek değildir
  (seci ve fâsıla Kur'an'ı kontrol metinlerinden ayırabilir).
- **Maliyet:** yüksek ve uzun vadeli (kontrol korpusu aşaması). Kısa vadede eylem yok; (c) kaydına "T3 için asıl kalibrasyon yolu kontrol korpusudur" notu olarak önerilir.

**Sözcük düzeyi üretici (görev maddesi):** sınıf düzeyi Markov-2 (sınıf geçişleri modelden, sınıf içinde token sûrenin torbasından) N1'in parametrik ikizidir; kesin değildir ve N1'den
fazla bir şey taşımaz → N1 yeğlenir. Token düzeyi n-gram (matematikçinin (a3)'ü): tek geçen sözcük oranı yüksek bir dağarcıkta vekil gözlenenin kopyası olur, güç ≈ 0 — katılıyorum, önermiyorum.

**Önceliğim:** (1) (c) kaydına `kat_P` notu ve N4 notu (maliyet yok). (2) (a1) seçilirse yeni kapıya **N2'yi tanı kolu** olarak ekle (ucuz; hangi fazlanın ayet içinde
yaşadığını gösterir). (3) N1 yalnız (a1) yeni kapıda tek null şartını (5) karşılayamazsa. (4) N3 ELS ön-kaydı açılırsa zorunlu bileşen.

---

## 4. Bağlam: "kriptolog Kur'an içinden anahtar deneyebilir mi" ve bu kapı (kart değil)

Hurûf-u mukattaa, besmele ya da esmâ anahtar olarak denendiğinde iki null yolu vardır: sahte metin (anahtar sabit, metin karıştırılır / Markov'la yeniden yazılır) ve sahte anahtar
(metin sabit, anahtar eşleşik tuzaklarla değiştirilir). Bu kapı birinci yolun Arapça harf akışında kısa erimde güvenilmez olduğunu gösterdi; anahtar harf düzeyinde ve kısa
aralıklarla çalışıyorsa (mukattaa harflerini belli atlamalarla ya da sûre başından sayarak aramak gibi) sahte metin null'u büyük olasılıkla liberal olur ve "anahtar işe yarıyor"
yanılgısı üretir. Bu yüzden böyle bir fikir ancak **sahte anahtar null'uyla** (N3 mantığı) kurulabilir. Ek bir zorluk var: anahtar metnin içinden seçildiği için metnin
yapısını zaten taşır. Örneğin mukattaa harflerinin metin sıklığı rastgele harf kümelerininkiyle aynı değildir (bu sıklıkları burada açmadım). Tuzak anahtarlar bu sıklığa göre
eşleştirilmezse kontrol baştan bozuk olur. Aday anahtar sayısı da büyüktür (14 mukattaa biçimi, 99 isim, besmelenin sözcükleri ve bunların sayma kuralları). Fikir kart olursa
bütün adaylar ve sayma kuralları sonuç görülmeden tek bir payda içinde sayılmalı. Yoksa McKay vd.'nin gösterdiği esneklik sorunu doğrudan bizde yaşanır. "19" türü sayısal
çakışma araması md. 71e gereği bu fikirle açılmaz.
