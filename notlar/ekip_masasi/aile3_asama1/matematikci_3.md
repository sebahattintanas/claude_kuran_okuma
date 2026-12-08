# Matematikçi kartı 3 — Aile 3 Aşama 1 ön-kayıt sürüm 2: ikinci null, kesişim, §8.2 kapı, Kart 10 / 11 / 5

Matematikçi, 2026-12-08, Mercek Oturum 22. İncelenen: `notlar/ONKAYIT_aile3_asama1.md` sürüm 2 (133cf7d3; günlük, §6.1–6.4, §7, §8.2, §9.1, §17 Tur 2),
`betikler/aile3_t3.py` sürüm 2 (`sozcuk_vekil`, `karar_kesisim`, `S_simetrik`, `p_sira`), KARARLAR md. 106, md. 107, kendi kartlarım 1–2 ve
`matematikci_1_sentetik/` (`mt_sentetik.py` D3 / D3b üreteçleri; `d3.json`, `d3b.json` — **M1'de zaten görülmüş** çıktılar, yeniden koşulmadı).
**Kur'an verisi üzerinde hiçbir hesap yapılmadı. Hiçbir sentetik T3 koşusu yapılmadı** (kapı sonucu kapıdan önce görülmesin diye). Bu karttaki sayılar yalnız
aritmetik (binom, normal, sayım) ve M1 çıktılarının yeniden okunmasıdır. Bulgu değildir; öneridir. Karar kullanıcınındır.

## Özet
1. **Sözcük null'u H0_S altında kesin permütasyon testidir** (gerekçe S1). Kesişim–birleşim kuralı ve §8.2 sayıları **doğru**; tek küçük aritmetik düzeltme: şansla düşme 7 koşulda ≈ %7,6 (8: %8,7; 9: %9,7).
2. **M1'in D3 yarısını çözer, D3b yarısını çözmez.** D3'te sözcükler bağımsız üretildiği için H0_S (neredeyse) tam doğrudur → kesişim D3'te kalibre olur (beklenti, ölçülmedi).
   D3b'de ise sorun sözcüklerin **arasındadır**; iki null da taşımaz. M1 verisi büyüklüğü şimdiden gösteriyor: uyum d = 5–8'de gözlenen c_d'yi vekil ortalamasının **+11…+31 SS**
   üstüne çıkarıyor. **Kriptoloğun öngörüsü doğru, hatta zayıf söylenmiş: kapı D3b'de ve D3c'de (uyum 0,5) büyük olasılıkla düşer** — AÇIK-10 ve AÇIK-11'in hiçbir seçeneği bunu
   değiştirmez. md. 107 ile eklenen 8. koşul (D3c iskelet izdüşümü) aynı uyumu taşıdığı için o da düşer.
3. Bu, kapı koşulmadan önce kullanıcıya söylenmeli (S4-1). Önerim: Kart 10'a "**komşu sınıf korumalı karıştırma**" seçeneği (sözcükler arası uyumu vekile taşıyan kesin bir permütasyon) girsin.
4. Kart 10: **sûre içi serbest**, Kart 11: **iki p + aynı ya da katı periyot** (zayıf eğilim; kart cümlesinde bir yanlış var: 14 ile 21'i kaçırır). Kart 5 md. 107 ile kapandı.
5. 0,042 ve 0,174 aritmetiği doğru; ama "bağımsız düzgün" varsayımıyla; iki P* aynı gözlenenden geldiği için gerçek koruma oranı değildir.

---

## S1 — İkinci null'un istatistiksel geçerliliği

**1.1 H0_S altında kesinlik: evet.** H0_S = "her sûrede token sırasının dağılımı sûre içi permütasyonlar altında değişmez". Vekil b = π_b(x), π_b sûre başına bağımsız
düzgün permütasyon (grup: sûre permütasyon gruplarının çarpımı). Standart rastgeleleştirme sonucu: x =ᵈ σ₀x (σ₀ düzgün, bağımsız) yazılınca
(x, π₁x, …, π_Bx) =ᵈ (σ₀x, π₁σ₀⁻¹·σ₀x, …), ve π_bσ₀⁻¹ σ₀x'ten bağımsız, i.i.d. düzgündür → B + 1 öğe yörünge üzerinde koşullu i.i.d. → **değiştirilebilir**.
Simetrik standartlaştırma (ortalama ve ss B + 1 öğenin simetrik fonksiyonu) değiştirilebilirliği korur; S_b'ler değiştirilebilir; eşitlik gözlenen aleyhine
(tol ile) → P(p_S ≤ k/(B + 1)) ≤ k/(B + 1) her sonlu B'de. Aynı tokenların tekrarı (yörünge çok katlılığı) ve harfsiz tokenlar geçerliliği bozmaz.
Bir yan sonuç ölçüt (iii) için yararlı: her tekrarda Σ_b z_b = 0 ve Σ_b z_b² = B (ddof 1) → H0_S altında E[z_0,P] = 0 **tam**, Var = B/(B + 1); m_P'nin SE'si
√(0,99/500) = 0,0445, eşik 0,179 = 4,0 SE (yuvarlama içinde doğru).

**1.2 Ama H0_S doğal dil için yanlıştır** ve kesişimin boyut güvencesi (≤ α_T3) yalnız **H0_M ya da H0_S'den biri doğruysa** geçerlidir. Arapça metin için ikisi de
büyük olasılıkla yanlıştır: H0_M'yi biçimbilim bozar (M1), H0_S'yi sözcükler arası bağımlılık bozar (aşağıda). §6.4 bunu söylüyor; §10'daki sonuç cümlelerine de
"boyut güvencesi iki null'dan birinin doğruluğuna bağlıdır; Kur'an için ikisi de varsayımdır, kanıt yalnız sentetik kapıdır" yarım cümlesi eklenmeli.

**1.3 D3'te (M1'in biçimbilim yarısı): çözülür.** `mt_sentetik.D3.kelime` her sözcüğü bağımsız çeker (işlev sözcüğü 0,30, kök-kalıp-önek-sonek bağımsız) → D3'te token dizisi
i.i.d., H0_S doğrudur → p_S geçerli → kesişimin oranı ≤ P(p_S ≤ 0,05) ≤ 0,05. Markov'un D3'teki 0,37'lik yanılgısı kesişime yalnız "p_S de küçükken" girer;
beklenen kesişim oranı 0,05 × P(p_M ≤ 0,05 | p_S ≤ 0,05) ≈ 0,02–0,05. Ölçüt (i) (≤ 37/500) ve (iii) ("yalnız iki p" biçiminde bile: Markov yanlı, sözcük yansız) geçmeli.
Sözcük içi harf sırasının ikinci null'da korunması tam olarak istenen şeydir: biçimbilim izi gözlenende ve vekilde aynıdır, birbirini götürür. **Beklenti: D3'te kesişim kalibre.**
Tek pürüz (S4-3): sentetik parçaların son tokenı harf konumundan kesildiği için yarımdır; değiştirilebilirliği parça başına bir token kadar bozar.

**1.4 D3b'de (sözcükler arası uyum): çözülmez, iki null birlikte yanılır.** Mekanizma (`D3b.kelime`): içerik sözcüğünden sonra 0,35 olasılıkla izleyen sözcük aynı soneki ve
(varsa) `AL` önekini alır. Eşleşen harf çiftleri **sözcük boyu kadar** gecikmede oluşur (sonek–sonek: d = izleyen sözcüğün boyu; AL–AL: d = öncekinin boyu − önek ofseti).
İçerik sözcüğü boyu ortalama 5,51 harf (0,89 önek + 3,93 kalıp + 0,69 sonek), yayılım ≈ 1,3–1,5 → fazlalık d ≈ 4–9'da bir tümsek.
- Kaba aritmetik: harf başına ≈ 0,21 token × ≈ 0,20 izleyici oranı × ≈ 1,25 fazla eşleşme ≈ 0,05 fazla eşleşme; tepe gecikmenin payı ≈ 0,28 → tepe Δc_d ≈ 0,015.
  c_d ≈ 0,08 ve ≈ 3,2·10⁵ çiftle örnekleme ss'si ≈ 5·10⁻⁴ → **≈ 30 SS**.
- M1 verisi (yeni koşu değil, `d3.json` / `d3b.json` `ayrinti[].dc`, birim vekil ss'si, R = 30 ortalaması) aynı şeyi söylüyor:

  | d | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
  |---|---|---|---|---|---|---|---|---|
  | D3 (Markov'a göre, SS) | −4,9 | −8,1 | −3,9 | +6,2 | +6,6 | +1,7 | −3,7 | −2,2 |
  | D3b (Markov'a göre, SS) | −5,3 | −7,5 | +14,4 | +37,3 | +25,2 | +13,1 | −3,8 | −6,1 |
  | **fark = uyum payı** | −0,5 | +0,6 | **+18,2** | **+31,1** | **+18,6** | **+11,5** | −0,2 | −3,9 |

  D3 satırı biçimbilim (sözcük içi) izidir; sözcük null'u bunu taşır. Fark satırı sözcükler arası uyumdur; sözcük null'u bunu **taşımaz** (karıştırma komşuluğu yok eder),
  Markov-2 de taşımaz. Ortalama z_P'de de görünüyor: P = 6, D3 +2,1 → D3b +7,6.
- Yerel taban (±3) düzgün tümseğin ancak yarısını siler (σ ≈ 1,7'lik bir tümsekte tepe − komşu ortalaması ≈ tepenin %48'i). A_6, A_7 için z ≫ 3 kalır; S = max_P |z_P|.
  **Beklenti: D3b'de sözcük null'u da neredeyse her tekrarda reddeder → kesişim oranı ≈ Markov'unki ≈ 1,0 → kapı (i) düşer.** D3c'de uyum olasılığı 0,5 (daha güçlü) → aynı.
  md. 107'nin 8. koşulu D3c'nin izdüşümüdür (ا ve ل iskelet sınıflarında da ayrı kalır, sonekler kısmen) → büyük olasılıkla o da düşer. AÇIK-10'daki "ayet son sözcüğü yerinde"
  ayet sonu sözcüğünü sabitler, komşuluğu değil; D3v (D3c tabanlı) aynı nedenle düşer.
- **Kesişimin biçimi (AÇIK-11) kurtarmaz:** uyum tümseği iki null'a **aynı yerde** görünür (d ≈ 6) → P*_M ve P*_S ikisi de 6 ya da 7 civarında, büyük olasılıkla eşit ya da katı.
  Ek şart iki *farklı* kaynağı ayırır; iki null'un *ortak* kör noktasını ayırmaz.

**1.5 Bunun Kur'an için anlamı (yorum değil, tasarım uyarısı).** Rasm-2'de uyum işaretleri yazılıdır: ال ve ـين / ـون / ـات / ـة sonları. md. 106a'nın örneği 33:35
(إِنَّ ٱلْمُسْلِمِينَ وَٱلْمُسْلِمَٰتِ وَٱلْمُؤْمِنِينَ …) tam bu türdendir: biçimbilim (sözcük içi) ikinci null'da taşınır, ama **komşu sözcüklerin aynı ال ve aynı sonla
dizilmesi taşınmaz.** §6.3 "Taşır: … 33:35 türü biçimbilim" cümlesi bu yüzden yarım doğrudur; 33:35'in liste / paralel dizim yanı (§9.1 madde 3) iki null'un dışında kalır.
Kapı bu durumu D3b ile doğru yakalıyor — kapı işini yapıyor; sorun kapının düşeceğinin şimdiden aritmetikle görülebilmesidir.

## S2 — Kesişim kuralı ve §8.2 sayıları

| Öğe | Belgede | Kontrol | Sonuç |
|---|---|---|---|
| Kesişim boyutu ≤ α_T3, α bölünmez | §6.4 | IUT: H0_X doğruysa P(ret) ≤ P(p_X ≤ α) ≤ α; bağımsızlık gerekmez | doğru (koşul 1.2'deki) |
| Kesir kuralı her null'da, q = 20 | §6.4, §7 | B = 999 → r ≤ 49; B = 99 → r ≤ 4, α* = 5/100 | doğru |
| (i) ≤ 37 / 500 | §8.2 | Bin(500; 0,05): P(X > 37) = 0,00766; P(X > 36) = 0,0124 → %99 sınırı 37 | doğru; kesişim boyutu < 0,05 ise daha da tutucu |
| (ii) ≥ 0,468 | §8.2 | 0,5 − 2,5·(1/√12)/√500 = 0,4677; geçerli null'da E[p] = 0,505, ss ≤ 0,289 → şansla düşme P(Z > 2,86) = 0,0021 | doğru. Not: iki null da geçerliyse E[max] ≈ 0,67; ölçüt yalnız **ikisi birden** liberalken yakalar (zayıf ama tek yönlü olarak doğru) |
| (iii) \|m_P\| ≤ 0,179 | §8.2 | 4/√500 = 0,1789; S1.1'e göre SE 0,0445 → 4,02 SE; tek null'da 24 P'de şansla aşma 24·2·Φ(−4) = 0,0015 | doğru. Bir null gerçekten yanlıysa (D3'te Markov) düşme olasılığı = öteki null'un şansla aşması ≈ %0,15 |
| Şansla düşme, koşul başına | ≈ %1,1 | 0,77 + 0,21 + 0,15 = %1,13 | doğru |
| 7 / 8 / 9 koşulda | ≈ %7,5 / 8,5 / 9,5 | 1 − 0,9887^k = **%7,6 / %8,7 / %9,7** (bağımsızlıkla; birleşim sınırı %7,9 / 9,0 / 10,2) | küçük düzeltme; md. 107 ile koşul sayısı en az **8** → V-1 cümlesindeki "7 koşulda ≤ ≈ %7,5" de **"8 koşulda ≈ %8,7"** olmalı |

Betik: `karar_kesisim` iki null'da ayrı `karar(r, B, q)` ve `kat_P` için `a % b == 0 or b % a == 0` — tanımla uyumlu. `sozcuk_vekil` token kimliğini
`cumsum(~harf)` ile kuruyor; ardışık / baştaki / sondaki boşluk boş token üretir, düzgün permütasyonda zararsız (S1.1). Sorun görmedim.

## S3 — Kart 10, 11, 5 ve kartlara girecek cümleler

**Kart 10 (AÇIK-10) — eğilim: sûre içi serbest**, şu gerekçeyle: (1) tam sûre grubunda kesin permütasyon testi, kapı ayetsiz dillerle kurulur (ayetlendirme çatalı yok,
koşul sayısı 8'de kalır); (2) "ayet içi" kısa ayetlerde vekili gözlenene yapıştırır ve uyum sorununu da çözmez; (3) "ayet son sözcüğü yerinde" fâsılayı null'a taşır ama fâsıla
Markov null'unda da yoktur, yani fâsıla zaten iki null'un **ortak** kör noktasıdır — onu ayırmak K6'nın işidir. **Ama** üç seçeneğin hiçbiri S1.4'teki uyum sorununu çözmez;
kart gitmeden S4-1 ele alınmalı.
> **Matematikçi:** "Sûre içi serbest — kesin permütasyon testi, en az varsayımlı kapı; ancak üç seçenek de sözcükler arası uyumu (33:35'teki ال … ـات dizilişi) sahte metne taşımadığı için kapının D3b / D3c'de düşmesi elimdeki sentetik veriden şimdiden öngörülüyor (d = 6'da ≈ +31 SS); kart, bu açığı kapatan bir seçenekle birlikte gitmeli."

**Kart 11 (AÇIK-11) — eğilim: iki p + aynı ya da katı periyot (zayıf).** Ek şart boyutu yalnız küçültür; gerçek tek periyotlu şifrede iki null aynı gözlenen fazlalığa bakar,
P*_M = P*_S çoğu kez kendiliğinden tutar → güç kaybı küçük. Koruduğu durum: Markov'un en büyük sapması biçimbilimden (küçük P), sözcük null'unun en büyüğü başka bir
kaynaktan (ör. fâsıla, büyük P) geldiğinde. Korumadığı durum: iki null'un ortak kör noktası (uyum, fâsıla, nakarat) — orada P*'lar zaten aynı yere düşer.
**Kart metninde düzeltme:** "(c) kaçırmaz" yanlış. "Katı" ilişkisi geçişli değildir: P₀ = 7'de 14 ve 21 birbirinin katı değildir; P₀ = 12'de 8 ile 12, 3 ile 4 gibi.
Doğru cümle: "(c) çoğunu yakalar; aynı periyodun iki ayrı katı (ör. 14 ve 21) en belirgin çıkarsa kaçırır." (Ortak bölen ≥ 2 kuralı bunu kapatırdı ama rastgele eşleşmesi 0,45'e çıkar; önermiyorum.)
**0,042 / 0,174:** 1/24 = 0,0417 ve 100/576 = 0,1736 — sayım doğru (P = 2..25, sıralı çiftler, kendisi dahil). **Ama** "bağımsız, düzgün iki P" varsayımıyla; H0 altında
P*_M ve P*_S aynı gözlenen c_d'den hesaplanır, güçlü bağımlıdır ve düzgün değildir (P ile 2P'nin z'leri ortak terim taşır). Kartta "rastgele" yerine
"birbirinden bağımsız iki rastgele periyot için; aynı metinden çıkan iki periyot için bu oran daha yüksektir" denmeli; 0,174 bir yanlış alarm koruma oranı olarak okunmamalı.
> **Matematikçi:** "İki p + aynı ya da katı periyot (zayıf eğilim): yanlış alarmı yalnız azaltır ve güç kaybı küçük, ama iki karşılaştırmanın ortak kör noktalarını (uyum, kafiye) ayırmaz; kart cümlesi düzeltilmeli — 14 ile 21 gibi iki katı kaçırır, 0,042 / 0,174 bağımsız periyotlar içindir."

**Kart 5 (AÇIK-9)** md. 107 ile kapandı ("(b) md. 28g aynen"). Benim şartım (K1 null'u kapıda D3c iskelet izdüşümüyle sınansın) md. 107'de kapıya 8. koşul olarak girdi.
Etiket oranı: K2 ana koldan 2 ayette ayrıldığı için katkısı ≈ 0; K1'in kesişim oranı ≤ 0,05 → null altında "kırılgan" ≤ ≈ 0,05 (kesişimde muhtemelen altında);
kartın "≈ 0,05–0,06" kestirimi biraz yüksek ama zararsız. Uyarı: 8. koşul S1.4 nedeniyle büyük olasılıkla düşer; düşerse md. 107'nin etiketi kalibrasyonu gösterilmemiş bir
kola bağlanır — bu da S4-1 ile birlikte kullanıcıya gitmeli.
> **Matematikçi (kayıt için, md. 107 sonrası):** "md. 28g aynen, kapının 8. koşuluyla; ancak 8. koşul D3c'nin uyumunu taşıdığı için S4-1 çözülmeden büyük olasılıkla düşer."

## S4 — Gözden kaçanlar

**S4-1 (önemli; Seviye 3'e gider): kapının D3b / D3c / k = 8 / D3v'de düşmesi tasarımdan öngörülüyor.** Kapıyı 10–15 saat koşup bunu doğrulamak izinli ama israf;
ve düştükten sonra yapılacak her tasarım değişikliği "kapı sonucu görüldükten sonra" olur (§14 sapma). **Şimdi**, kapıdan önce düzeltmek temizdir. Yönetici için seçenekler:
- (a) **Komşu sınıf korumalı sözcük karıştırma** (önerim; Kart 10'a "ayet içi" yerine): her token'a harflerinden, önceden donmuş, morfolojisiz bir sınıf atanır — ör.
  (başta ال var mı [tek harflik و/ف/ب/ل önekinden sonra da], son harf) ≈ 2 × 29 sınıf. Sûre içinde **komşu sınıf çiftlerinin sayıları korunarak** sınıf dizisi düzgün rastgele
  karıştırılır (Euler yolu ile çift-korumalı karıştırma; Kandel ve ark. 1996 / Jiang ve ark. 2008 "uShuffle" algoritması), sonra her sınıfın tokenları kendi içinde düzgün
  permüte edilir. H0: "komşu sınıf çiftleri verildiğinde token sırası değiştirilebilir" altında **yine kesin** permütasyon testi (S1.1 aynı akıl yürütme). Uyumun ال–ال ve
  son harf–son harf komşuluğunu vekile taşır; Vigenère / ELS evresini yine bozar (şifre gücü büyük ölçüde kalır; ölçülmedi). Sınırı: iki harflik soneklerin ilk harfi ve
  WAL/BAL ofseti sınıfta tam yok → D3b'yi tam kapatmayabilir; kapı karar verir. Maliyet: betikte ≈ 1 fonksiyon + öz-sınama.
- (b) Kapıyı olduğu gibi koşmak; düşünce kullanıcıya dönmek (md. 106a'nın öngördüğü yol; bedeli zaman ve sonradan gelen değişikliğin sapma olması).
- (c) md. 106a'yı yeniden açmak (D_MIN; Seviye 3, kullanıcı reddetmişti). Uyum tümseği d ≤ 10'dadır; D_MIN = 21 bunu yapı gereği keser. Önermiyorum, ama seçenek kümesinde
  dürüstçe durmalı.
- Önermediğim: D3b / D3c'yi kapıdan çıkarmak — Arapçada yazılı uyum vardır; çıkarmak kapıyı Arapçanın bilinen bir özelliğine karşı körleştirir.

**S4-2: ikinci null küçük P'de gücü düşürür (§8.3 ve §8.5'e).** Sözcük içi harf çiftleri gözlenende ve her vekilde **aynıdır**; d = kP sözcük içinde kalıyorsa şifrenin o
çiftlerdeki izi gözlenen ile vekilde birlikte bulunur ve birbirini götürür. Sinyal yalnız sözcükler arası çiftlerden gelir. Ortalama token ≈ 4–5 harf iken d = 2'de çiftlerin
kabaca yarısı, d = 4'te ≈ %15'i sözcük içidir → P = 2–4'te güç kaybı beklenir (§8.3 ölçecek; Aşama 0 tek null güçleri buraya taşınmaz, §8.5 notu zaten söylüyor).
§8.5 tablosuna bir satır: "Sözcük içi konuma bağlı şema (her sözcükte aynı yere gömme) → **hayır** (ikinci null bunu taşır)".

**S4-3: sentetik kapıda yarım son token.** `d3_metinler` parçayı harf konumundan keser → son token bir sözcüğün başıdır (önek ağırlıklı, kısa). Karıştırmada ortaya taşınır,
gözlenende sondadır → H0_S parça başına bir token kadar bozulur. Etki küçük (≈ 100 parça × birkaç harf / ≈ 3·10⁵ çift) ama ölçüt (iii) 500 tekrarlık ortalamaya bakar;
tümüyle küçük olduğundan emin değilim. Kapıdan önce tek cümleyle sabitlensin: "sentetik parçanın yarım ilk / son tokenı yerinde sabit kalır, öteki tokenlar karıştırılır"
(kesinliği geri getirir; Kur'an'da sûre tokenları bütün olduğundan etkisiz).

**S4-4: §10 sonuç cümlesine koşul.** S1.2'deki yarım cümle ("boyut güvencesi iki null'dan birinin doğruluğuna bağlı; Kur'an için ikisi de varsayım; kanıt sentetik kapıdır")
§10 "Geçerse" cümlesinin yanına girmeli; aksi hâlde "iki karşılaştırmada da ayırt edildi" cümlesi okuyucuya kesin bir boyut güvencesi gibi gelir.

**S4-5: şansla düşme sayısı** S2 tablosundaki gibi %7,6 / %8,7 / %9,7; md. 107 ile koşul sayısı en az 8.

## Kayıt
- Etiket: tasarım incelemesi; M1 çıktılarının yeniden okunması **"aranırken bulundu"** değil, M1'de zaten raporlanmış sayıların ayrıştırmasıdır (D3b − D3). Yeni koşu yok, tohum harcanmadı.
- Kart sayısı: S4-1 yeni bir Seviye 3 sorusudur (Kart 10'un seçenek kümesini değiştirir); kota yöneticinin.
