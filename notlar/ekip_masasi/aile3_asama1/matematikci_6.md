# Matematikçi kartı 6 — Aile 3 Aşama 1, Tur 4: Kart 12, Kart 8, Kart 9 (V paketi) ve md. 111 uyarı metinleri

Mercek Oturum 22, 2026-12-08. Okunan: `notlar/ONKAYIT_aile3_asama1.md` sürüm 3.4 (git 8b9951b4; §5.1, §8, §9.2, §10, §17 Tur 4), kartlarım 4 (S2.3, S4-4) ve 5 (S1.2, S1.5),
KARARLAR md. 106–111. **Etiket:** tasarım incelemesi; aritmetik yalnız normal / binom yaklaşımıyla (`scipy.stats`, `/tmp`'de, tohum gerektirmez). Kur'an verisi okunmadı;
sentetik, kapı, güç ya da T3 koşusu yok; kapı tohumu (kök 94) harcanmadı. KARARLAR'a ve ön-kayda yazılmadı. Bu kart görüştür; karar kullanıcınındır.

## S1 — Kart 12 (AÇIK-12, ölçüt (iii) eşiği)

### 1.1 Aritmetiğin denetimi
Model (kart 4 S2.3 ile aynı): S = max_P |z_P| (§5.1, iki yönlü), 24 bağımsız N(0, 1) z; yanlılık = tek periyotta ortalama kayması μ (birim: z).
| Denetlenen | Kartta | Benim hesabım | Hüküm |
|---|---|---|---|
| %5 eşiği c | 3,08 | 3,071 (1 − 0,95^(1/24), iki yönlü); kart 4'te 3,07 | yuvarlama; artışlar değişmez |
| μ = 0,179 → artış | ≈ +0,0004 | +0,0003 | doğru |
| μ = 0,5 → boyut | 0,049 → 0,052 (+0,003) | c = 3,08 ile 0,0485 → 0,0514; c = 3,071 ile 0,050 → 0,053 (+0,003) | **doğru** |
| μ = 0,8 → boyut | ≈ 0,058 (+0,009) | 0,0574 (c = 3,08) / 0,059 (c = 3,071), +0,009 | **doğru** |
| (c): (i) yakalama, gerçek oran 0,065 / 0,07 / 0,085 | %18 / %32 / %79 | P(Bin(500; p) > 37) = 0,181 / 0,323 / 0,786 | **doğru** |
| (c): %95 yakalama noktası | ≈ 0,095 | 0,095'te 0,940; %95'e **≈ 0,096**'da (0,0965'te 0,952) | küçük düzeltme: "≈ 0,096" |
| (i) %99 sınırı | P(X > 37) = 0,0077 | 0,0077 | doğru |
| şansla düşme 8 / 9 koşul | %8,7 / %9,7 | 0,0869 / 0,0972 | doğru |

(c)'nin sonuç raporu cümlesi buna göre "yanlış alarm ≈ 0,095'e kadar" yerine "≈ 0,096'ya kadar (%95 yakalama)" olmalı; fark kararı etkilemez.

**(b)'nin ilkesinde bir eksik (aritmetik):** "tek periyotta yanlış alarmı ≈ 0,005'ten az kaydıran ortak sapma kapıyı düşürmesin" ilkesi **tek periyot** üzerinden kurulmuş; oysa
öngörülen kalıntı birden çok periyoda yayılır (kart 4 S2.3 tablosu: f = %10'da 0,179'u aşan 4 P; `kat_P` P = 6'nın katlarını da birleştirir). Dört periyotta 0,5'lik kayma boyutu
≈ 0,062'ye (+0,012), dört periyotta 0,8'lik kayma ≈ 0,086'ya (+0,036) çıkarır. Yani 0,5 eşiği, ilkenin söylediği "+0,005'ten az" güvencesini **vermez**; ilke sayıyla tutarsızdır.
Ayrıca öngörülen kayma (D3b |m_6| ≈ 0,55; D3c ve 8. koşulda ≈ 0,8–1,25) 0,5'in üstündedir → (b) ile de kapı büyük olasılıkla D3c / 8. koşulda (iii)'te düşer (kartın sınır (1)'i
doğru). Kısacası (b) hem öngörü bilinirken seçildi ("aranırken bulundu" etiketi doğru), hem ilkesini garanti etmiyor, hem de öngörüye göre sorunu çözmüyor.

### 1.2 Üç seçeneğe görüş
- **(a) 0,179 aynen.** Sonuç görülmeden kondu; ölçütün anlamı "ölçülebilen her ortak sapma"dır ve tasarımda istenen tutuculuktur. Bedeli: kapı büyük olasılıkla düşer (D3b, D3c,
  8. koşul; öngörü, ölçülmedi), ≈ 20–21 saatlik koşu sonunda kullanıcıya dönülür. Düşüş boşa değildir: V-8 betimlemesi kesişim yanlış alarm oranını %95 aralığıyla ve yanlılığın
  periyot profilini verir; sonraki adım (sapma / yeniden açma, §14) bilgiyle seçilir.
- **(b) 0,5.** Önermiyorum (1.1).
- **(c) (iii) yalnız betimleme.** Dürüst ikinci seçenek, ama bedeli büyük: kapı kararı yalnız (i) + (ii)'ye kalır; (ii) max ile gevşektir (denetçi rapor 2 §4), (i) 500 denemeyle
  0,065'lik kesişim yanlış alarmını yalnız %18 olasılıkla yakalar. Öngörülen bölge (≈ 0,06–0,085) tam da (i)'nin kör olduğu aralıktır → (c)'de kapı "geçti" sonucunun bu
  bölgede bilgi değeri düşüktür.
- **K6 kol kapısına not (md. 111 sonrası):** §8.2 ve Kart 9'daki "K6 kol kapısı şansla düşme ≈ %1,1" yalnız doğru kalibre durumdaki şans payıdır, beklenen düşme olasılığı
  değildir. D3v D3c dilinden kurulur; Markov-2 tarafının sentetik uyumlu dillerde yanlı olduğu biliniyor (md. 106a gerekçesi), sözcük tarafının kalıntısı ise ayet içi
  karıştırmada daha az yer değişikliği olduğu için ham c_d'de küçülür ama vekil yayılımı da küçüldüğünden z biriminde büyüyebilir. Yön ve büyüklük için öngörüm yok
  (ölçülmedi). (a) seçilirse K6 kol kapısının (iii)'te düşmesi (→ Tablo C) olasıdır; kullanıcıya bu da söylenmeli.

### 1.3 S4-4 hâlâ geçerli mi?
**Evet.** md. 109 (komşu sınıf) kartımın öngördüğü koşulun ta kendisidir (kart 4 S2.3 komşu sınıf kipi için yazıldı); md. 109 yeni bilgi getirmedi, öngörüyü kesinleştirdi.
md. 111 yalnız aynı ölçütü bir koşula (D3v) daha taşıdı. Gevşetmeye karşı gerekçem değişmedi: eşik sonuç görülmeden kondu; şimdi gevşetmek kapı öncesi olduğu için sapma
sayılmaz ama öngörüye ayarlanmış bir eşiktir. Kart 12 kapıdan önce sorulduğu için usul açısından temizdir; (a) ile (c) arasındaki seçim meşru bir tasarım seçimidir, (b) değildir.

**Eğilim: (a).** (c) ikinci; (b) hayır.
**Satır:** "(a): 0,179 sonuç görülmeden kondu; (b)'nin 0,5'i öngörü bilinirken seçildi, çok periyotlu kaymada '+0,005'ten az' güvencesini vermez ve öngörüye göre kapıyı yine
düşürür; (c) kesişim yanlış alarmının ≈ 0,096'ya kadar kapıda görünmemesine razı olmaktır — kapı düşerse bu bir bulgudur, V-8 ile ne kadar olduğu görülür."

## S2 — Kart 8 (AÇIK-5, ham kol)

**Eksik bir nokta (aritmetik):** ham kol "tohum kol 4" ile koşulur, yani vekilleri ana koldan bağımsızdır. Ana ile ham akış ≈ %0,008 farklıdır; iki sonucun farkına baskın olan
**Monte Carlo gürültüsüdür**, 27 harf değil. B = 999'da p'nin standart hatası p ≈ 0,05 civarında ≈ 0,0069'dur. Gerçek p bir null'da 0,052 ise bağımsız tohumla p̂ ≤ 0,05 olasılığı
≈ %37, 0,055 ise ≈ %23, 0,06 ise ≈ %8 (Bin(999; p) ≤ 49). Sonuç: **(b)'de "kırılgan" etiketi, ana kol sınırın hemen altında kaldığında büyük ölçüde tohum şansıyla tetiklenir**;
etiket metin duyarlılığını değil, tohum duyarlılığını ölçer. (Aynı gürültü K1 / K2 için de vardır, ama orada akışlar gerçekten farklıdır.)
**(c) seçilirse tasarım notu (öneri, Seviye 2–3, yönetici götürür):** ham kol ana kolun tohumlarını kullanmalı (ortak rastgele sayılar: `[20261208, 31 | 32, kol_ana, s]`); o zaman
etkilenmeyen 91 sûrede sözcük vekilleri birebir aynı, Markov vekilleri neredeyse aynı olur (model 27 harf yüzünden çok az değişir) ve fark yalnız 27 harften gelir. Bu, tohum
benzersizliği assert'iyle (§9.2 ortak kural 6) çatışır; istisna açıkça yazılmalıdır.

**Eğilim: (a) koşulmaz;** koşulacaksa (c) ve ortak tohumla. Kart 1 / 2'deki satırım ("iskelet + dişli") (a) ile tutarlı.
**Satır:** "(a): ham akış ana akıştan %0,008 farklı; bağımsız tohumla koşulduğunda sınırdaki bir 'kırılgan' etiketi metinden değil tohum şansından (%8–37) gelir — koşulacaksa
(c), ana kolun tohumlarıyla."

## S3 — Kart 9 (V paketi)

**V-1 (8 koşul + K6 kol kapısı):** Ölçüt sayıları (≤ 37 / 500, P = 0,0077; 0,468; %8,7; %9,7) yeniden hesaplandı, doğru. 8 koşul md. 107 ve md. 109 ile tutarlı.
**D3v kısa ayet rejimi (§8.2 (2)):** kart 5 S1.5'teki eksikliği (tek log-normal, medyan 60, kısa ayet yok) karşılıyor: kısa rejim medyan 25 harf ≈ 4–5 token / ayet → S1.2'deki
"vekil ≈ gözlenen" bölgesi kapıda temsil edilir. Çekiliş sırası (rejim → boylar → sonek → ekleme), parça bileşenli alt 5 ve token sonuna kaydırma / < 8 harf artık kuralı tek
anlamlı; numpy `lognormal(ln medyan, log-SS)` parametrelemesi doğru (alttaki normalin ortalaması ln medyan). Küçük notlar (karar değil): (1) sonek, zaten WN / YN ile biten bir
tokena da eklenir (WNWN); sentetikte zararsız, kodda bilerek bırakıldığı yazılsın; (2) sonek ayet son tokenının sınıfını (ال_var, ن) yapar — ayet sonu sabit olduğundan
K6 sözcük tarafında etkisizdir, ana kapıda D3v yok. (3) D3v boyutu sınar, gücü değil (kart 5 S1.2; §8.2'de yazılı, doğru). (4) Tohum çakışması yok: alt 5 yalnız k = 9'da.
Denetçinin henüz görmediği sürüm 3.4 eklemeleri (token sonuna kaydırma, artık, ilk token sabit) bana göre doğru, ama denetçi Z-4 kapanışı ayrıca gerekir.
**V-6:** doğru (kart 4 S4-3). K6 kol kapısında ilk token sabit + son token ayet sonu kuralıyla sabit tutarlı. Kur'an kipinde `kenar_sabit` yok — sûre tokenları bütün olduğundan
gerekmez; asimetri 2 token / parça, etkisi ihmal edilebilir.
**V-7:** doğru. K6 kol kapısında sözcük tarafının koşulamaması (bütün vekillerde havuzlu A_P'nin gözlenenle aynı olması) ancak metnin **bütün** parçalarında hiçbir sınıf içi
yer değişikliği olmazsa olur; uzun rejimli parça olduğu sürece pratikte beklenmez (öngörü, ölçülmedi). > 5 / 500 kuralı bunu zaten yakalar.
**V-8:** kendi önerim; (a)'da da (c)'de de tutarlı yazılmış. **İsteğe bağlı ek (betimleme, karar kuralını değiştirmez; kapıdan önce eklenmeli, sonra eklenmez):** düşen koşulda
m_P profilinden normal yaklaşımla **örtük tek null boyutu** (S1.1'deki hesap, 24 P'nin hepsiyle) da yazılsın; (i)'nin ölçtüğü kesişim oranının yanında bağımsız bir okuma verir.
Yönetici uygun görürse V-8'e bir cümle olarak eklenir; yoksa V-8 olduğu gibi yeterlidir.

**Eğilim: (a) toplu onay, Kart 12'den sonra;** D3v için denetçinin Z-4 kapanışı (sürüm 3.4 eklemeleri) dondurma ön şartı olarak kalır.
**Satır:** "(a), Kart 12'den sonra: V-1'in sayıları ve 8 koşul + D3v kol kapısı doğru, D3v kısa ayet rejimi kart 5'teki eksiği kapatıyor; V-6 / V-7 doğru; K6 kol kapısının
'≈ %1,1'i yalnız şans payıdır, beklenen düşme olasılığı değildir."

## S4 — md. 111 (K6 güç ≈ 0) uyarı metinleri §9.2 / §10'da bulgumu doğru taşıyor mu?

**Büyük ölçüde evet.** §9.2'nin dört maddelik güç uyarısı, K6 tanımındaki güç paragrafı ve ek cümle 3 kart 5 S1.2'nin özünü taşır: ayet içi sınıf dizisi çoğu ayette tek →
vekil ≈ gözlenen; kısa ayetli kafiyeli sûreler fiilen sınanmaz; satır 1'e ulaşmak çok zor; "ayırt edilemedi" açıklama kanıtı değil; D3v gücü göstermez. Tablo A–D'de ek cümle 3
yalnız K6'nın geçmediği satırlarda var (A: 4 satır, B: 2, C / D: yok) — kurala uygun. Denetim adı "ayet içi yapı korumalı kafiye" ve koşul ifadesi "ayet içi yapı ve ayet sonları
korunan vekillere karşı" kart 5'teki "fâsıla" yerine "ayet içi yapı" düzeltmemi taşıyor.
**Düzeltme önerileri (belge düzeyi, sonucu etkilemez):**
1. §10: "matematikçinin aritmetik gerekçesi (kart 5 S1.2) ≈ 0'dır" → gerekçe değil güç ≈ 0'dır: "K6'nın gücü, matematikçinin gerekçesine göre (kart 5 S1.2; dönüşüm teoremine
   dayalı öngörü, ölçülmedi) ≈ 0'dır." §9.2'deki "(aritmetik, Kur'an'da ölçülmedi)" etiketi de "öngörü (dönüşüm teoremi + aritmetik), ölçülmedi" olmalı: teorem kesin,
   "çoğu ayette tek" yargısı sınıf dağılımına bağlı bir öngörüdür.
2. Kart 5 S1.2'nin bir parçası metinde yok: **K6 kafiyeyi vekile taşıyarak değil, kafiyeli sûreleri testten fiilen düşürerek "açıklar"**. Bunun sonucu, K6'nın **"geçti"si de**
   yalnız uzun ayetli sûrelerin katkısıyla kurulur ve sûreler arası rejim farkıyla karışır. §9.2 K6 tanımında "sonucu sûreler arası rejim farkıyla karışır" yazıyor, ama yorum
   cümlelerinde (Tablo A / B'nin K6 "geçti" satırları) yok. Test geçerlidir (sözcük tarafı kesin), bu yüzden cümle değişikliği zorunlu değil; yalnız §10'daki K6 güç uyarısı
   paragrafına "K6 'ayırt edildi' ise bu, ağırlıkla uzun ayetli sûrelerden gelir" cümlesinin eklenmesini öneririm (Seviye 2; md. 111'in tablolarını değiştirmez).
3. S1.2'deki K6 kol kapısı notu (≈ %1,1 yalnız şans payı) §8.2'ye bir yarım cümle olarak girmeli.

## Özet satırlar
- **Kart 12:** (a) — 0,179 sonuç görülmeden kondu; (b)'nin 0,5'i öngörü bilinirken seçildi, çok periyotlu kaymada "+0,005'ten az" güvencesini vermez ve öngörüye göre kapıyı yine düşürür; (c) kesişim yanlış alarmının ≈ 0,096'ya kadar görünmemesine razı olmaktır.
- **Kart 8:** (a) — ham akış %0,008 farklı; bağımsız tohumla sınırdaki "kırılgan" etiketi metinden değil tohum şansından (%8–37) gelir; koşulacaksa (c), ana kolun tohumlarıyla.
- **Kart 9:** (a), Kart 12'den sonra — V-1 sayıları ve 8 koşul + D3v doğru, D3v kısa ayet rejimi kart 5'teki eksiği kapatıyor; K6 kol kapısının "≈ %1,1"i yalnız şans payıdır.
