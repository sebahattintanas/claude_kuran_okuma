# Matematikçi kartı 5 — Aile 3 Aşama 1 sürüm 3.2: K6'nın iki tarafı, K5 parça kuralı, kollar ve kesişim–birleşim, Kart 4 / 6 / 7 satırları

Matematikçi, 2026-12-08, Mercek Oturum 22. İncelenen: `notlar/ONKAYIT_aile3_asama1.md` sürüm 3.2 (ef2e4c12; günlük, §6.1–6.4, §8.2 "K6 kol kapısı", §9.1–9.2, §17 Kart 4 / 6 / 7),
KARARLAR md. 106–109, kendi kartlarım 1, 3, 4.
**Kur'an verisi okunmadı; hiçbir sentetik, kapı ya da T3 koşusu yapılmadı.** Aşağıdakiler tanım incelemesi ve aritmetiktir. Bulgu değildir; öneridir. Karar kullanıcınındır.
(Küçük kayıt düzeltmesi: "ayet içi kısa ayetlerde vekili gözlenene yapıştırır" itirazı kart 1'de değil, **kart 3 S3**'te (Kart 10 gerekçesi 2) yazıldı.)

## Özet
1. **K6 sözcük tarafı istatistiksel olarak geçerli (kesin koşullu permütasyon testi), ama gücü yapısal olarak çok düşük — kart 3 itirazım burada eskisinden güçlü geçerli.**
   Ayet içinde komşu sınıf çiftleri korunup son token sabitlenince sınıf dizisi çoğu ayette **tektir**; vekil gözlenenden yalnız aynı sınıftaki tokenların yer değiştirmesiyle ayrılır.
   Kısa ayetli sûrelerde (kafiyenin en güçlü olduğu yer) vekil ≈ gözlenen → bu sûreler K6'da fiilen sınanmaz. K6 "geçmedi" hemen her durumda beklenir; tablonun tek olumlu satırı fiilen ulaşılamaz.
   "1–2 tokenlık ayetlerde vekil = gözlenen" cümlesi bedeli küçük gösteriyor (S1.2).
2. **K6 Markov tarafı:** "son 2 harf sabit" tanımı boşluk sembolü, ayet başındaki durum ve gövde–son ekleme noktası bakımından eksik; üç cümlelik tanım önerisi S1.4'te.
3. **Öneri (Kart 6 seçeneği olarak, kriptoloğa):** K6'yı "**ayet son sözcükleri çıkarılmış**" kol olarak yeniden tanımlamak (K6′; K5 / K7 gibi, ana iki karşılaştırma aynen, yeni null yok,
   D3v kol kapısı gerekmez). Kafiye harfleri veriden çıkar, kalan bileşen sınanır. Alternatif: sûre ölçeğinde "ayet sonları yerinde + komşu sınıf" null'u Besag–Clifford ile kesin
   (S1.5). Eğilimim K6′.
4. **K5 parça kuralı doğru**, iki eksik tanımla: kesimdeki Markov modeli neyden kestirilir; 3 harften kısa kesim ne olur (S2).
5. **Kesişim–birleşim gerekçesi tek olumlu satır (satır 1) için hâlâ geçerli** (`kat_P` ret bölgesini yalnız daraltır). İki sınır: (a) satır 2–7'deki "… denetiminde ayırt edildi"
   parçaları tek tek α düzeyinde, kollar arası toplamda değil (en kötü 3α); (b) kol P*'ı ana P*'a bağlı olmadığı için satır 1'in "bileşen" sözcüğü farklı kollarda farklı periyotları
   kapsayabilir (S3).
6. Kart 6 / 4 / 7 için tek cümlelik satırlar S4'te.

---

## S1 — K6: iki taraf

### 1.1 Sözcük tarafı: tanım doğru, kesinlik doğru
- **Daraltma iddiası doğru.** Ayet içi (ilk sınıf, komşu sınıf çift sayımları, token çok-kümesi) korunur, son token yerinde → ayetin son sınıfı ve sonraki ayetin ilk sınıfı korunur
  → ayet sınırındaki çift de korunur → sûrenin bütün komşu sınıf çift sayımları, ilk sınıfı ve token çok-kümesi korunur. Ω_K6(x) ⊂ Ω(x) (kart 4 S1.2'deki düzey kümesi). ✓
- **Kesinlik:** Ω_K6(x) ayetlerin düzey kümelerinin çarpımıdır; ayetler bağımsız, her biri kendi kümesinde düzgün çekilir (§6.3 algoritması, son token kenar-sabit kuralıyla) → vekil
  Ω_K6(x) üzerinde düzgün → H0_S6 ("ayet içinde, son token sabit, komşu sınıf çiftleri sabit dizilişler eşit olası") altında p_S6 sonlu B'de geçerli. Boyut sorunu yok.
- Gözlenen aleyhine eşitlik kuralı vekil = gözlenen durumunu doğru yönde işler (bütün vekiller eşitse r = B, p = 1; tutucu).

### 1.2 Sözcük tarafı: güç — "vekil gözlenene yapışır mı" → evet, sanılandan çok
- **Dönüşüm teoremi (Ukkonen 1992; Pevzner 1995):** başı ve sonu sabit, komşu çift (2-gram) sayımları aynı iki dizi birbirinden yalnız **a…b…a…b** biçimli iç içe
  geçişlerdeki iki ara parçanın yer değiştirmesiyle elde edilir (a = b ise aynı sınıfın en az üç geçişi). Bu desen yoksa **sınıf dizisi tektir**.
- Sonuç: ayet içi sınıf dizisi ancak bir sınıf ayette üç kez geçiyorsa ya da iki sınıf iç içe ikişer kez geçiyorsa değişebilir. ≈ 57 sınıflı, çarpık dağılımlı bir alfabede
  m ≈ 5–10 tokenlık iç dizide bu seyrektir (aritmetik; olasılık sınıf dağılımına bağlı, ölçülmedi). Geriye kalan serbestlik: **aynı sınıftaki farklı tokenların yer değiştirmesi**
  (ör. iki (ال_yok, ن) tokenı). Bu, aynı sınıftan iki farklı token olan ayetlerde vekili değiştirir; olmayanlarda vekil = gözlenen.
- **Kısa ayetli sûreler:** ayet başına 3–6 token → iç dizi 2–5 token → büyük çoğunlukla vekil = gözlenen (öngörü, ölçülmedi). Bunlar tam da fâsıla / kafiyenin en düzenli olduğu
  sûrelerdir (§9.1 madde 1; 37, 55, 77, 78–114 türü). Bu sûrelerin c_d katkısı gözlenende ve vekilde aynıdır → orada ne kafiye ne şifre ne başka bir kaynak ayırt edilebilir.
  K6 kafiyeyi "vekile taşıyarak" değil, **kafiyeli sûreleri testten fiilen düşürerek** "açıklar".
- **Yorum karışıklığı:** K6 sözcük null'u fâsılayı değil, **fâsıla + ayet sınırları + ayet içi komşu sınıf dizisinin neredeyse tamamını** korur. "Fâsıla korunan vekillere karşı
  ayırt edilemedi" cümlesi (satır 3, 5, 7) bu yüzden yanlış yönlendirir; doğrusu "ayet içi yapı korunan vekillere karşı" olurdu. Ayrıca K6'nın geçtiği tek bölge uzun ayetli
  sûrelerdir → K6 sonucu sûreler arası rejim farkıyla (denetçi rapor 0) karışır.
- **Kesişimde:** Markov tarafı (S1.4) gövdeyi serbest ürettiği için gücünü korur; sözcük tarafı darboğazdır. `kat_P` kesişimi en zayıf karşılaştırma kadar güçlüdür → K6 "geçti"
  çok olası değildir (öngörü, ölçülmedi). Sonuç: 8 durumlu tablonun satır 1'i K6 ile fiilen ulaşılamaz; K6'nın "geçmedi"si bilgi taşımaz (bu §9.2'de zaten yazılı, ama burada
  "düşük güç" değil "neredeyse sıfır güç" söz konusu).
- **D3v kol kapısı bunu göstermez:** D3v'nin ayet boyu medyanı 60 harf (≈ 9–10 token) ve tek log-normal; kısa ayet rejimi yoktur. Kapı boyutu sınar (sözcük tarafı zaten kesin);
  güç bilgisi vermez (§8.3 güç kollar için yapılmaz).

### 1.3 "Ayet içi" itirazım burada geçerli mi
Evet, kart 3'tekinden güçlü: orada itiraz serbest ayet içi karıştırma içindi (kısa ayetlerde yapışma); komşu sınıf kısıtı eklenince yapışma kısa ayetlerden orta boy ayetlere
yayılır (S1.2). Kriptoloğun gerekçesi (sûre ölçeğinde ayet sonu sabit + komşu sınıf "düzgün örneklenemez") doğrudan örnekleme için doğrudur, ama kesin bir test için tek yol değildir (S1.5).

### 1.4 Markov tarafı: "son 2 harf sabit" tanımı (K6 olduğu gibi kalırsa)
Şimdiki cümle ("her ayetin harf boyu ve son 2 harfi gözlenenden sabit, gövde Markov-2") üç noktada tek anlamlı değil. Önerilen tanım:
1. **Sembol düzeyi:** "son 2 harf" = ayetin harf dizisinin (boşluklar atılmış) son iki harfi. Gövde 29 sembolde (boşluk dahil) üretilir; ayetin harf sayısı n_v − 2'ye ulaşınca durulur,
   sabit iki harf eklenir. n_v ≤ 2 olan ayet (ör. tek başına mukattaa ayetleri) bütünüyle sabittir.
2. **Ayet başı durumu:** sûrenin ilk ayeti ana kol gibi gözlenen ilk iki sembolden başlar; sonraki her ayet, önceki ayetin **sabit** sonundan ve ayet arası boşluktan oluşan
   durumla (son harf, boşluk) başlar. Böylece ayetler arası zincir kopmaz ve sabit sonlar modele doğal durum olarak girer.
3. **Ekleme noktası:** serbest gövdenin ardına sabit iki harfi düz eklemek, her ayet sonunda modelin üretmeyeceği üçlüler bırakır (ayet sonlarında, yani kafiyeyle aynı
   yarı düzenli konumlarda). Önerim **Markov köprüsü**: gövde, son iki harfe ulaşma koşuluyla üretilir (geri özyineleme, 29² = 841 durum, ayet başına O(n_v · 841 · 29); ucuz).
   Düz ekleme seçilirse bu açıkça yazılmalı; tek başına periyot üretmesi beklenmez, ama kafiye konumunda vekili gözlenenden sistematik ayırır (öngörü, ölçülmedi).
4. **Model:** üçlü sayımları ana kolunkiyle aynı (AÇIK-6'da seçilen model); kesinlik ana kol gibi yaklaşıktır (parametrik bootstrap).

### 1.5 Seçenekler (kriptoloğa; Kart 6 metni onun işidir)
- **K6′ — ayet son sözcükleri çıkarılmış (eğilimim).** Her ayetin son rasm-2 tokenı akıştan çıkarılır; **çıkarılan yer parça sınırı sayılmaz**, ayet içi kalan tokenlar
  sonraki ayetin ilk tokenıyla birleşik akışta kalır (sınır sayılsaydı parçalar ayet boyuna iner ve S1.2'deki yapışma geri gelir). Ana iki karşılaştırma aynen (md. 108 / 109,
  kesimsiz sûre parçaları). Yeni null yok → **D3v kol kapısı gerekmez**, K5 / K7 ile aynı statü; Markov tarafındaki S1.4 sorunları ortadan kalkar; tablo cümlesi
  "ayet son sözcükleri (kafiye) çıkarılınca" olur ve K5 / K7 ile aynı mantıkta okunur. Bedel: tokenların ≈ %8'i (6236 / ≈ 77 bin; aritmetik) atılır; çok sözcüklü kapanış
  kalıpları (ör. "… عَلِيمٌ حَكِيمٌ") yalnız son sözcüğünden kırpılır; ayet sınırında yapay komşuluk oluşur (tek başına aynı harf tekrarı üretmez; öngörü, ölçülmedi).
- **K6-BC — sûre içi komşu sınıf + bütün ayet son tokenları yerinde, Besag–Clifford (1989) paralel MCMC ile.** Hamle: sabit konumlara dokunmayan a…b…a…b parça değişimi
  (S1.2'deki dönüşüm). Besag–Clifford paralel şeması zincir indirgenemez olmasa da **kesin** p verir (H0 altında gözlenen, iletişim sınıfına koşullu düzgündür); karışma yalnız
  gücü etkiler. Tokenlar ayetler arasında yer değiştirebildiği için kısa ayetli sûrelerde yapışma azalır. Bedel: yeni kod + MCMC adım sayısı ayarı (önceden) + D3v kol kapısı. Ağır.
- **K6 olduğu gibi:** geçerli ama S1.2 bedeliyle; seçilirse kart "kafiyeli sûrelerde K6 fiilen sınamaz, 'geçmedi' bilgi taşımaz, satır 1'e ulaşmak çok zor" cümlesini taşımalı,
  tablo cümleleri "ayet içi yapı korunan vekillere karşı" diye düzeltilmeli, D3v'ye kısa ayet rejimi (ör. ikinci log-normal, medyan ≈ 25 harf) eklenmeli.
- Kapsam dışı not (okurken fark edildi; 37:1–3'te de görülür): **ayet başı tekrarları** (و / ف + ال yemin dizileri) ayrı bir doğal kaynaktır; ne K6 ne K6′ ayırır.
  §9.1'e madde olarak eklenebilir (Seviye 1 belge eki; kol önermiyorum).

## S2 — K5 parça kuralı
- **Doğru:** çıkarılan ayetin yeri parça sınırı (kart 1 M8 önerim); Markov üçlüleri ve komşu sınıf karıştırma kesim içinde; sûre eşiği sûre düzeyinde, kesim eşiği yok. T3'ün
  havuzlu c_d paydası Σ(n_k − d)⁺ kesim kesim alındığında gözlenen ve vekil için aynıdır; kısa kesimler yalnız küçük d'lere katkı verir, yanlılık getirmez.
- **Güç notu:** nakaratı sık sûrelerde (55, 77) kesimler çoğunlukla tek ayettir → S1.2'deki yapışma orada da olur (vekil ≈ gözlenen). K5 için bu kabul edilebilir: o sûrelerin
  kalan kısmı K5'in sorusunun (nakarat dışında bileşen kalıyor mu) küçük bir parçasıdır; yanlılık değil, seyrelmedir.
- **Eksik 1 — Markov modelinin kaynağı:** kesim kolunda üçlü sayımları (a) ana kolun modeli mi, (b) kolun kendi akışının kesim içi üçlüleri mi? Parametrik bootstrap mantığıyla
  **(b)** tutarlıdır (model gözlenenden kestirilir); fark küçük. Tek cümleyle yazılmalı (K5 ve K7 için; K6′ seçilirse onun için de).
- **Eksik 2 — çok kısa kesim:** < 3 harflik kesimde Markov başlangıç durumu kesimin tamamıdır; "vekil = gözlenen, katkı yalnız d < n_k" diye açıkça yazılmalı. Sözcük tarafında
  1 tokenlık kesim zaten sabittir. (Eşik koymak gerekmez.)
- Kesim sınırları token sınırına denk gelir (ayet sınırı token sınırıdır); `kenar_sabit` Kur'an kipinde kullanılmaz — doğru.

## S3 — Kollar `kat_P` ile ve aileye girmeden: kesişim–birleşim gerekçesi
- **Satır 1 için geçerli.** Satır 1 = ana ∧ K5 ∧ K6 ∧ K7, her biri iki null ∧ `kat_P`. H0 = bileşenlerin H0'larının birleşimi; herhangi biri doğruysa ret olasılığı o
  bileşeninkiyle sınırlı (≤ α_T3). `kat_P` her bileşende ret bölgesini daraltır → sınır korunur. Düzeltme gerekmez, kollar aileye girmez. Koşul (§6.4'teki gibi): her kolda iki
  null'dan en az birinin kendi H0'ı doğru olmalı; K6 sözcük tarafı kesin, K5 / K7 ana null'larla aynı statüde.
- **Sınır (a) — satır 2–7:** bu satırlardaki "… denetiminde ayırt edildi" parçaları ana ∧ ilgili kol kesişimidir; her biri tek başına α düzeyinde, ama birden çok kolun H0'ı aynı
  anda doğruysa (bileşen birden çok doğal kaynağın karışımıysa) en az bir yanlış "ayırt edildi" olasılığı ≤ 3α'dır. Öneri (Seviye 1 belge eki): satır 2–7'nin ortak ek
  cümlesine "kol sonuçları tek tek bildirilir, kollar arası çokluk düzeltmesi yoktur" eklensin. Satır 1 bundan etkilenmez.
- **Sınır (b) — P* bağı:** "kol geçti" kolun kendi P*'larına bakar, ana P*'la ilişki şart değil (sürüm 3.2). O zaman satır 1, ana kolda P* = 6, bir kolda P* = 11 iken de yazılabilir;
  "bileşen" tek bir bileşeni ima eder. Öneri (Seviye 2, ön-kayıt tanımı; zayıf): satır 1 için ek şart "her kolun P*_M'si ana kolun P*_M'siyle aynı ya da katı" — ret bölgesini
  yalnız daraltır, kesişim–birleşim geçerli kalır. Şart istenmezse satır 1'e "kolların en belirgin periyotları yan yana verilmiştir; aynı olmaları şart değildir" eklensin.

## S4 — Kart satırları

**Kart 6 — eğilim: (a) üç kol, K6'nın yeniden tanımı şartıyla (K6′ tercihim; olmazsa K6-BC).**
> **Matematikçi (kart 5):** "Üç kol, bir şartla: K6'nın sözcük tarafı yazıldığı hâliyle geçerli bir kesin test ama ayet içinde komşu sınıf korununca sahte metin çoğu ayette gözlenenin aynısı olur — en çok da kafiyenin güçlü olduğu kısa ayetli sûrelerde — bu yüzden K6 hemen her durumda 'geçmedi' der ve olumlu satıra fiilen ulaşılamaz; K6'yı K5 / K7 gibi 'ayet son sözcükleri çıkarılmış' kol olarak (ana iki karşılaştırmayla, ayrı deneme sınavı gerekmeden) kurmayı öneriyorum."

**Kart 4 — eğilim: (b) hiç hesaplanmaz (değişmedi).**
> **Matematikçi (kart 5, md. 109 sonrası):** "Hiç hesaplanmasın: md. 106b Aşama 3'ü ayrı aile yaptı, T4 iki karşılaştırmalı (komşu sınıf + `kat_P`) düzende hiç kalibre edilmedi; Aşama 1'de görülecek değer yorumlanamaz ve tek etkisi Aşama 3'ün körlüğünü bozmak olur."

**Kart 7 — eğilim: (a) tek model (değişmedi).**
> **Matematikçi (kart 5, md. 109 sonrası):** "Tek model: Markov-2'nin sûreler arası heterojenlikten gelen küçük periyot yanlılığı md. 108 gereği karara ancak sözcük karşılaştırması aynı ya da katı periyotta da yanlıysa geçer, sözcük karşılaştırması sûre başına harf sıklığını birebir taşıdığı için bu beklenmez; yine de `kat_P`'de P = 2 on iki periyotla ilişkili olduğundan son sözü kapının iki heterojen koşulu verir ve düşerse model değişikliği sapma olarak sorulur."

## Kayıt
- Etiket: tasarım incelemesi; aritmetik ve tanım okuması. Kur'an verisi okunmadı; sentetik, kapı, güç ya da T3 koşusu yok; kapı tohumu (kök 94) harcanmadı.
- Kaynaklar: Ukkonen 1992 (q-gram dönüşümleri), Pevzner 1995 (2-gram eşdeğer dizilerin dönüşüm teoremi), Besag ve Clifford 1989 (MCMC ile kesin Monte Carlo testleri).
- S1.4, S2 eksikleri ve S3(a) belge düzeyinde; S1.5 seçenekleri ve S3(b) Kart 6 / ön-kayıt tanımına gider (Seviye 2). KARARLAR'a ve ön-kayda yazılmadı.
