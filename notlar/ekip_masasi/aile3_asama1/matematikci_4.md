# Matematikçi kartı 4 — Aile 3 Aşama 1 sürüm 3: Kart 10 (b) komşu sınıf korumalı karıştırma

Matematikçi, 2026-12-08, Mercek Oturum 22. İncelenen: `notlar/ONKAYIT_aile3_asama1.md` sürüm 3 (a0109cc6; günlük Bölüm 3, §6.3 (b), §8.2, §17 Kart 10 / 11),
`betikler/aile3_t3.py` sürüm 3 (`token_sinifi`, `komsu_sinif_sirasi`, `token_permutasyonu`, `sozcuk_vekil`), kendi kartım 3 ve `matematikci_1_sentetik/`
(`mt_sentetik.py` D3 / D3b üreteçleri; `d3.json`, `d3b.json` — **M1'de zaten görülmüş** çıktılar, yeniden koşulmadı).
**Kur'an verisi üzerinde hiçbir hesap yapılmadı. Hiçbir T3 koşusu, hiçbir kapı dili üretimi yapılmadı** (kapı sonucu kapıdan önce görülmesin diye).
Tek yeni hesap: karıştırma fonksiyonunun düzgünlük sınaması, 9 tokenlık elle kurulmuş bir dizide (Arapça metin değil, kapı dili değil, T3 yok; S1.3).
Öteki sayılar aritmetik ve M1 çıktılarının yeniden okunmasıdır. Bulgu değildir; öneridir. Karar kullanıcınındır.

## Özet
1. **Tanım ve algoritma önerimle uyumlu; kesinlik gerekçesi doğru.** Tek ifade düzeltmesi: "yörünge" yerine "T(x)'in düzey kümesi" (S1.2). Betik doğru (S1.1);
   bağımsız düzgünlük sınaması geçti (144 diziliş, geçersiz 0, ki-kare p = 0,19).
2. **(b) D3b uyumunun aritmetikle ≈ %85–90'ını taşır, tamamını taşımaz.** ال–ال (وال / بال dahil) ve son harf–son harf eşleşmeleri tam taşınır; iki harflik soneklerin
   **ilk harfi** (ـون / ـين'deki و / ي) yarı yarıya kaybolur; sınıf sözcük boyuna kördür. Kartın sınır cümlesi kısmen yanlış: **وال / بال sınıftadır**; kayma (bir harflik
   ofset) token'la birlikte taşınır, kayıp değildir.
3. **Kalan pay küçük ama kapının ölçüt (iii)'ü çok duyarlı.** M1'in uyum profilinden (en büyük |Δz| = 5,54, P = 6): kalan pay f ≈ %10 → sözcük null'unda |m_6| ≈ 0,55 > 0,179.
   (iii) f ≳ %3,3'te düşer. Yanlış alarm etkisi ise küçük: kesişim oranı ≈ 0,057 (f = %10), 0,067 (f = %15) → (i) (≤ 37 / 500 = 0,074) büyük olasılıkla geçer.
   **Öngörü (ölçülmedi): (b) ile D3b'de (i) geçer, (iii) büyük olasılıkla düşer; D3c ve 8. koşulda (iii) düşer, (i) sınırda.** (a)'ya göre çok daha iyi (orada (i) de ≈ 1,0 ile düşer).
4. Kart 10'daki matematikçi satırım (kart 3) güncel değil; yeni satır S3'te. Kart 11 satırım doğru kalıyor.
5. Kapı için öneriler (S4): kart (b)'nin beklenen kapı sonucunu ölçüt ölçüt söylesin; (iii) düşerse bunun yanlış alarm büyüklüğü (i)'nin oranı ve %95 aralığıyla birlikte
   raporlansın; isteğe bağlı bir (b′) sınıfı (sondan ikinci harf ا / و / ي / öteki) Seviye 3 seçenek olarak yazılabilir ama eğilimim değil.

---

## S1 — Tanım, algoritma, kesinlik

**1.1 Önerimle uyum.** Sınıf = (ال_var [tek harflik و / ف / ب / ل önekinden sonra da], son harf), harfsiz token ayrı → en çok 57: kart 3 S4-1 (a)'daki tanımın aynısı.
Algoritma (Wilson ile son çıkış ağacı → öteki kenarlar düzgün sıra, ağaç kenarı en sona → ilk sınıftan Euler yürüyüşü → sınıf içi düzgün token permütasyonu) Altschul–Erickson /
Kandel ve ark. / uShuffle k = 2 yönteminin doğru uygulamasıdır. Betikte kontrol ettiklerim:
- Wilson döngüsü: `sec[u]` her ziyarette üzerine yazılıyor → son çıkış (döngüsü silinmiş yol) doğru. Her adımda çıkış kenarı **örnekleri** arasından düzgün seçim → her ağacın
  olasılığı Π_u 1/çıkış_derecesi(u), ağaçtan bağımsız → etiketli ağaçlar arasında düzgün. Düğümlerin işlenme sırası (artan kod) düzgünlüğü etkilemez.
- Son sınıf `cik`'te yoksa (yalnız sonda görünüyorsa) kök olarak `agac`'ta başlar; her çıkışlı düğümden son sınıfa yol vardır (Euler yolunun varlığı) → yürüyüş biter.
- Son sınıfın bütün çıkış kenarları serbest sıralanır, ötekilerde ağaç kenarı en sonda → BEST eşlemesinin yol (devre değil) biçimi doğru.
- Sınıf içi `havuz` permütasyonu ve atama doğru; çekiliş sırası (Wilson → kenar sıraları → sınıf içi) sabit.
- `kenar_sabit` ile iç dizinin ilk / son sınıfı korunduğu için kenar–iç çiftleri de korunur (§6.3'teki cümle doğru).

**1.2 H0_S(b) altında kesinlik: doğru; bir ifade düzeltmesi.** Komşu çift sayımlarını koruyan dizilişler bir grubun yörüngesi değildir; kart 3 S1.1'deki grup argümanı burada harfiyen
uygulanmaz. Doğru argüman: T(x) = (token çok-kümesi, ilk sınıf, komşu sınıf çift sayımları) ve Ω(x) = {y : T(y) = T(x)}. Her y ∈ Ω(x) için Ω(y) = Ω(x). H0_S(b): x, Ω(x) üzerinde
koşullu düzgün. Algoritma vekilleri Ω(x) üzerinde (S1.1 + BEST + Wilson) i.i.d. düzgün çeker → (x, v₁, …, v_B) Ω'ya koşullu i.i.d. → değiştirilebilir → simetrik standartlaştırma
ve gözlenen aleyhine eşitlikle P(p_S ≤ k/(B + 1)) ≤ k/(B + 1), sonlu B'de. Tekrarlı tokenlar sorun değil (her ayrık token dizisine aynı sayıda etiketli atama düşer).
§6.3 "Kesinlik" maddesindeki "gözlenenin **yörüngesinde** düzgündür" → "gözlenenin **T düzey kümesi Ω(x) üzerinde** düzgündür" olmalı; sonuç değişmez. (Seviye 1 belge düzeltmesi.)

**1.3 Bağımsız düzgünlük sınaması (yeni; algoritma doğrulaması, T3 değil).** Betiğin öz-sınamasındaki ki-kare p = 0,0156 düzgün bir algoritmada %1,6'lık bir olaydır; kaygı
verici değil ama tek sınamaya dayanmasın diye başka bir dizide ve başka tohumla tekrarladım. 9 token (sentetik indisler; sınıflar [69, 69, 6, 70, 5, 68, 6, 69, 6]: ال'li,
وال'li, ال'siz, ilk ≠ son sınıf), tohum `default_rng([20261208, 4, 99])`, N = 40 000: geçerli diziliş (kaba kuvvetle) 144, görülen 144, geçersiz 0, ki-kare p = 0,190.
Betik `/tmp/mt4/duzgun.py` (depoya konmadı; isterseniz `matematikci_4_sentetik/` altına alınır). **Sonuç: düzgün.**

## S2 — (b) D3b / D3c uyumunun ne kadarını taşır

**2.1 Mekanizma (mt_sentetik.D3b.kelime).** Önder içerik sözcüğünden sonra 0,35 olasılıkla izleyen: önderde "AL" geçiyorsa (AL, WAL, BAL) önek `AL`, değilse önek yok; sonek
önderinkiyle aynı; yeni kök, yeni kalıp. Fazla eşleşen harf çiftleri:
| Kaynak | Olay başına beklenen çift (D3b) | Gecikme | (b) taşır mı |
|---|---|---|---|
| ال–ال (A–A, L–L) | 2 × P(önderde AL) = 2 × 0,32 = **0,64** | boy(önder) − ofset (0 ya da 1) | **evet**: ال_var sınıfta; وال / بال da ال_var = 1; ofset token'ın içindedir, token'la taşınır |
| son harf–son harf | Σ P(sonek ≠ "") = **0,45** | boy(izleyen) | **evet**: son harf sınıfta |
| sondan ikinci harf (WN, YN, HM, NA, WA) | 0,07 + 0,07 + 0,05 + 0,03 + 0,02 = **0,24** | boy(izleyen) | **kısmen**: aynı sınıftaki rastgele token'ın aynı ikinci harfi taşıma olasılığı kadar |
| toplam | **≈ 1,33** (kart 3'teki "≈ 1,25" ile tutarlı) | | |

Sondan ikinci harfin korunan payı (sınıf içi paylarla; "" sonekli ve kökü o harfle biten tokenlar sınıfı sulandırır): N sınıfında WN ≈ 0,44, YN ≈ 0,44; M sınıfında HM ≈ 0,7;
A sınıfında NA ≈ 0,3, WA ≈ 0,2 → korunan ≈ 0,07·0,44 + 0,07·0,44 + 0,05·0,7 + 0,03·0,3 + 0,02·0,2 ≈ **0,11**; kaybolan ≈ **0,13 / 1,33 ≈ %10**.
D3c (uyum 0,5; ONEK AL 0,30 + WAL 0,08; SONEK'te iki harflikler 0,32): toplam ≈ 0,76 + 0,55 + 0,32 = 1,63; korunan ikinci harf ≈ 0,15 → kaybolan ≈ 0,17 / 1,63 ≈ **%10**, ama
uyum olasılığı 0,5 / 0,35 ≈ 1,4 kat → mutlak kalıntı D3b'ninkinin ≈ 1,4–1,6 katı.

**2.2 İkinci kayıp: sınıf boya kördür.** Eşleşmelerin gecikmesi önderin / izleyenin boyudur; (b) sınıf çiftinin sayısını korur ama çiftin yerine aynı sınıftan **rastgele boyda** bir
token koyar. Belirgin örnek: D3'ün en sık işlev sözcüğü `fw[0] = A L L H` (≈ tokenların %5–6'sı) (ال, H) sınıfındadır ve o sınıfın içerik tokenlarından (≈ %2–3) sayıca fazladır →
(ال, H) uyum çiftleri vekilde çoğunlukla 4 harflik ALLH'larla doldurulur → fazlalığın bir kısmı d ≈ 6'dan d ≈ 4'e kayar. Olayların ≈ %3'ünü ilgilendirir (0,32 × 0,10); f'ye
eklenmedi, f'yi biraz büyütür. **Kur'an için tasarım notu (hesap yok):** rasm-2'de ة → ه ise (ال, ه) sınıfı en sık token olan الله ile ال'li ة sonlu adları bir arada tutar; aynı
boy körlüğü orada da vardır.

**2.3 Kalıntının kapıya etkisi (aritmetik; M1 profili).** M1'den uyum profili Δz_P = ort z_P(D3b) − ort z_P(D3) (Markov vekil birimi, R = 30, her biri SE ≈ 0,26):
P = 6: **+5,54**, 9: −2,90, 7: +2,71, 10: −2,55, 4: −1,73, 3: +1,09; öteki |Δz| < 0,7. Kaybolan payın aynı gecikme profilini taşıdığını varsayarak (sondan ikinci harf
eşleşmesi son harfinkiyle aynı gecikmede) sözcük null'unda (b) ile beklenen m_P ≈ f · Δz_P · (ss_M / ss_S). ss oranı bilinmiyor (≈ 1 aldım; (b) vekili gözlenene daha çok
benzediği için ss_S daha küçükse kalıntı daha büyük görünür). 24 bağımsız z yaklaşımıyla, eşik c = 3,07 (max |z|, %5):
| f | en büyük \|m_P\| | (iii) eşiğini (0,179) aşan P sayısı | sözcük null'u red oranı (≈ kesişim oranı, Markov D3b'de hep reddettiği için) |
|---|---|---|---|
| %3 | 0,17 | 0 | 0,051 |
| %5 | 0,28 | 1 | 0,052 |
| %10 | 0,55 | 4 | 0,057 |
| %15 | 0,83 | 5 | 0,067 |
| %20 | 1,11 | 6 | 0,085 |
**Okuma:** (iii) kalıntının ≈ %3,3'ünü yakalar (0,179 / 5,54); (i) ancak f ≳ %17'de düşer. f ≈ %10–15 → **D3b'de (i) geçer, (iii) düşer**; D3c ve 8. koşulda kalıntı ≈ 1,5 kat →
(i) ≈ 0,065–0,085 (sınırda), (iii) düşer. AÇIK-11'in biçimi değiştirmez: kalıntı iki null'da da P = 6'dadır. Bu sayılar öngörüdür, ölçülmedi; birim varsayımı (ss oranı) ve
bağımsız-z yaklaşımı kaba.

**2.4 Kartın sınır cümlesi.** "iki harflik soneklerin ilk harfi ve وال / بال kayması sınıfta yok" → ilk yarısı doğru, ikinci yarısı yanlış. وال / بال ال_var = 1'dir; bir harflik
ofset token'ın içinde taşınır. Doğru cümle: "Sınırı: iki harflik soneklerin ilk harfi (ـون / ـين'deki و / ي) sınıfta yok ve sınıf sözcük boyuna kör → D3b'nin uyumunun
≈ %85–90'ını taşır (aritmetik, ölçülmedi); kapının en duyarlı ölçütü kalan payı büyük olasılıkla yine yakalar."
8. koşulda (iskelet) ek: B / F iskelet sınıfları ب / ف'den başka harfleri de kapsadığı için ال_var biraz geniş sayılır (bilinen genişleme, §6.3); etkisi küçük.

## S3 — Kart 10 ve Kart 11'deki satırlarım

**Kart 10, kart 3 satırı (aynen):** "Sûre içi serbest — kesin permütasyon testi, en az varsayımlı kapı; ancak üç seçenek de sözcükler arası uyumu (33:35'teki ال … ـات dizilişi)
sahte metne taşımadığı için kapının D3b / D3c'de düşmesi elimdeki sentetik veriden şimdiden öngörülüyor (d = 6'da ≈ +31 SS); kart, bu açığı kapatan bir seçenekle birlikte gitmeli."
→ **Artık güncel değil**: eğilimi "sûre içi serbest" diyor, "üç seçenek" sürüm 2'nin üç seçeneğidir ve istenen seçenek artık kartta (b). Kriptoloğun köşeli notu bunu açıklıyor ama
kullanıcıya iki çelişik matematikçi satırı gitmemeli. **Yerine (önerilen tek cümle):**
> **Matematikçi (kart 4):** "Sûre içi, komşu sınıf korumalı: kesin permütasyon testi ve sözcükler arası yazılı uyumun aritmetikle ≈ %85–90'ını sahte metne taşır, yani serbest karıştırmadan açıkça iyi; ama kalan pay (iki harflik soneklerin ilk harfi, sınıfın sözcük boyuna kör olması) kapının en duyarlı ölçütünü D3b / D3c'de büyük olasılıkla yine aşar — bu durumda yanlış alarm oranı 0,05 yerine ≈ 0,06–0,07 olur (öngörü, ölçülmedi)."

**Kart 11, kart 3 satırı (aynen):** "İki p + aynı ya da katı periyot (zayıf eğilim): yanlış alarmı yalnız azaltır ve güç kaybı küçük, ama iki karşılaştırmanın ortak kör noktalarını
(uyum, kafiye) ayırmaz; kart cümlesi düzeltilmeli — 14 ile 21 gibi iki katı kaçırır, 0,042 / 0,174 bağımsız periyotlar içindir."
→ **Doğru kalıyor.** "Kart cümlesi düzeltilmeli" kısmı sürüm 3'te yapıldı (kriptolog notu bunu söylüyor). (b) seçilirse de geçerli: uyum kalıntısı iki null'da aynı P'dedir (P = 6).
Değiştirmek gerekmez; istenirse sonuna "(düzeltmeler sürüm 3'te yapıldı)" eklenebilir.

**Kart 5 kayıt satırı (md. 107 sonrası):** "… 8. koşul D3c'nin uyumunu taşıdığı için S4-1 çözülmeden büyük olasılıkla düşer." → (b) seçilirse "büyük olasılıkla (iii) ölçütünde
düşer, (i)'de sınırda" olur. Kayıt satırı tarihi bir satır olduğundan değiştirilmesin; yöneticinin Kart 10 sonrası notuna girsin.

## S4 — Kapı (§8.2) için öneriler

**S4-1 (önemli, kartla birlikte): kart, (b)'nin beklenen kapı sonucunu ölçüt ölçüt söylesin.** Şimdiki metin "(b) de kapıda düşerse size dönülür" diyor; kullanıcı (b)'yi "açığı kapatan"
seçenek diye okuyabilir. Aritmetiğin söylediği: (a) → (i) ve (iii) düşer (kesişim oranı ≈ 1); (b) → (i) büyük olasılıkla geçer, (iii) büyük olasılıkla düşer. Yani (b) ile de kapının
düşmesi olası, ama **düşüş biçimi farklı**: yanlış alarm ≈ 0,06–0,07 düzeyinde bir kayma, ≈ 1,0 değil. Bu fark kullanıcının kararı için önemli.

**S4-2 (kapı raporu; karar kuralını değiştirmez, betimleme):** (iii) düştüğünde kapı raporu aynı koşulun (i) kesişim oranını Clopper–Pearson %95 aralığıyla ve sözcük null'unun
m_P profilinin M1 uyum profiliyle (Δz_P, yukarıda; önceden yazılmış vektör) korelasyonunu yazsın. Böylece "(iii) düştü" kullanıcıya "kalibrasyon bozuk" değil, "yanlılık şu P'de,
şu büyüklükte; yanlış alarm şu aralıkta" diye gider. Ölçütler ve eşikler değişmez; bu bir rapor satırıdır (Seviye 2, V paketine eklenebilir).

**S4-3 (isteğe bağlı Seviye 3 seçenek; eğilimim değil): (b′) sınıfı = (ال_var, son harf, sondan ikinci harf ∈ {ا، و، ي، öteki}).** Arapçanın yazılı çoğul / ikil sonları (ـون، ـين،
ـات، ـان، ـوا) bu üç harfle ayrılır; ≤ 2 · 28 · 4 + 1 = 225 sınıf. Aritmetik: D3b'de kaybolan pay ≈ %10'dan ≈ %3,4'e iner (HM ve NA'nın ikinci harfi "öteki"de kalır) →
|m_6| ≈ 0,19, (iii) eşiğinin tam üstünde; yani (b′) de (iii)'ü **güvenle** geçirmez. Sakıncaları: (1) üç harfin seçimi kapı dillerinin sonek listesini bilerek yapılmış olur
(o listeler Arapçadan modellendi, ama bu yine de kapıya göre ayar riskidir; denetçi görmeli); (2) sınıf sayısı artınca kısa sûrelerde vekil gözlenene yapışır, güç düşer (ölçülmedi);
(3) boy körlüğü kalır. Bu yüzden önermiyorum; kartta "seçenek değil, istenirse ayrı kart" satırı olarak durabilir.

**S4-4 (dürüstlük notu, karar değil):** (iii) eşiği (4 / √500 = 0,179 SS) yanlış alarm oranını ancak ≈ 0,001 kaydıran yanlılıkları da yakalar (tablo: f = %3 → 0,051). Bu, ölçütün
tasarımda istenen tutuculuğudur ve sonuç görülmeden konmuştur; düşmesi öngörülüyor diye gevşetilmesini **önermiyorum**. Kullanıcıya yalnız şu bilgi gitmeli: sözcük düzeyinde
bir karıştırma doğal dilin sözcükler arası düzenini tam taşıyamadığı sürece (iii)'ü uyumlu dillerde geçmek zordur; kapı bunu ölçecek.

**S4-5:** §6.3 "yörünge" → "T düzey kümesi Ω(x)" (S1.2) ve kart sınır cümlesi (S2.4) — ikisi de sonucu etkilemeyen belge düzeltmeleri.

## Kayıt
- Etiket: tasarım incelemesi. M1 çıktılarının (`d3.json`, `d3b.json`) yeniden okunması; yeni T3 koşusu yok, kapı dili üretilmedi, kapı tohumu (kök 94) harcanmadı.
- Tek yeni koşu: S1.3 düzgünlük sınaması (9 token, tohum `[20261208, 4, 99]`, `PYTHONHASHSEED=0`, `python3 -I`); T3 ile ilgisi yok.
- Kart kotası yöneticinin; S4-1 Kart 10'un metnine, S4-2 V paketine, S4-3 isteğe bağlı ayrı karta gider.
