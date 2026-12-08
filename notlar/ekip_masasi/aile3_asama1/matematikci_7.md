# Matematikçi kartı 7 — Aile 3 Aşama 1: sürüm 3.5 incelemesi (dondurma ön şartı 2)

Mercek Oturum 22 / 24, 2026-12-08. Okunan: `notlar/ONKAYIT_aile3_asama1.md` **sürüm 3.5** (`git show HEAD:…` → `/tmp/onkayit_35.md`; dosya 3c4b944e = e6cf17ff, diff boş;
çalışma kopyasındaki sürüm 4 taslağına dokunulmadı), KARARLAR md. 112 ve md. 113, denetçi rapor 7, kartlarım 1–6.
**Etiket:** tasarım incelemesi. Aritmetik `scipy.stats` ile (binom, normal, beta; `/tmp`). Bir **sentetik** sınama: Z-6 tanımının bağımsız küçük uygulaması (`/tmp/m7/d3v_sinir.py`;
rastgele token boyları, Kur'an verisi yok, kapı tohumu harcanmadı — yalnız alt 5 biçimli tohum dizilişi ile 20 000 yapay parça). M1 sentetik çıktıları (`d3.json`, `d3b.json`) okundu
(yeni koşu yok). Kur'an verisi okunmadı; kapı, güç, T3 koşusu yok. KARARLAR'a ve ön-kayda yazılmadı. Görüştür; karar kullanıcınındır.

**Dondurmayı engelleyen bulgu: YOK.** Ön şart 2 bu kartla matematikçi tarafında kapanır. Aşağıdaki bağlayıcı maddeler md. 113'ü değiştirmez; onaylanan V paketinin sürüm 4'te
**tek tanımla** yazılması gereken uygulama ayrıntılarıdır ve kapı koşusundan önce yazılmalıdır (dondurma zaten sürüm 4 + kapıdan sonradır).

## S7-1 — Z-6 tek tanımı (§8.2 D3v (2)(b)) — doğru, tek anlamlı, uygulanabilir

- Tanımı adım adım okudum: L önceki kaydırılmış sınırdan; L ≥ R → parça sonu; değilse L'inci harfi içeren token'ın sonu; artık 1–7 harf katılır; R = 0 → boy çekilişi durur → (c).
  Her çekilişte R ≥ 8 (başta ≥ 101; artık kuralı R'yi 1–7'de bırakmaz) ve L ≥ 8 → L < R iken L'inci harf vardır; L = R sınırında iki dal aynı sonucu verir (süreksizlik yok).
- **Sentetik sınama (bağımsız uygulama, denetçinin `/tmp/den7` kodundan ayrı):** 20 000 rastgele parça (token boyu 1–11, parça ≥ 101 harf), rejim + lognormal çekilişleri alt 5
  biçimli tohumla: **0 ihlal** — her ayet boş değil, en kısa ayet 8 harf, son sınır parça sonunda, **boy çekilişi sayısı = ayet sayısı** (fazla çekiliş yok). Denetçinin elle
  örnekleriyle aynı yapı.
- **Öneri 1 (Ö-22 ile aynı yön):** "parça ≥ 101 harf" → "parça ≥ 101 harf (boşluksuz, sonek eklenmeden önce)". Tanımın tek anlamlılığını etkilemez.
- **Öneri 2:** "ayet sınırları token indisiyle tutulur; (d)'deki sonek ekleme sınırları kaydırmaz, K6 null'larının ayet boyu n_v sonek eklenmiş boydur" cümlesi (zaten (3)'te
  Markov modeli için söyleniyor; ayet boyu için de bir yarım cümle).
- **Betik tuzağı (bağlayıcı, sürüm 4 betiği; S7-4 B5'e bağlı):** lognormal çekilişleri **skaler, tek tek** yapılmalı (`rng.lognormal(math.log(medyan), lss)`); `size=k` ile
  toplu çekip kesmek akışı ileri sarar ve (c) / (d) çekilişlerini değiştirir — tanım "R = 0 olunca boy çekilişi durur" der. Öz-sınamaya "çekiliş sayısı = ayet sayısı" assert'i.

## S7-2 — md. 112'nin işlenişi ve şansla düşme aritmetiği — doğrulandı

**Yeniden hesap (aritmetik; "doğru kalibre" = kesişim boyutu tam 0,05 ve p_∩ tek bir düzgün p gibi — en kötü durum):**
| Büyüklük | Belge | Benim hesabım | Not |
|---|---|---|---|
| (i) P(Bin(500; 0,05) > 37) | ≤ %0,77 | 0,00766 | ✓ |
| (ii) P(ort p_∩ < 0,468) | ≲ %0,21 | 0,00208 (normal, eşik 0,468, μ = 0,505, σ = 0,2887); 0,0019 (kesikli düzgün, 200 000 benzetim) | ✓ (≲) |
| koşul başına (i) ∪ (ii) | ≈ %0,97 | 0,0096–0,0097 | ✓ |
| 8 koşul (bağımsız tohumlar) | ≈ %7,5 (birleşim %7,8) | %7,4–7,5 (birleşim %7,7–7,8) | ✓ |
| 9 koşul (K6 kol kapısıyla) | ≈ %8,4 | %8,3–8,4 | ✓ |
| %95 yakalama noktası | ≈ 0,096 | 0,0962 (0,096'da 0,948) | ✓ |
| 0,065 / 0,07 / 0,085 yakalama | %18 / %32 / %79 | 0,181 / 0,323 / 0,786 | ✓ |
| V-1: 170 / 200 ve 169 / 200 CP alt sınırı | 0,802 / 0,797 | 0,8021 / 0,7966 | ✓ |

- Bu yüzdeler **üst sınırdır**: iki null da geçerliyse kesişim boyutu 0,05'in çok altındadır ve p_∩ = max ortalaması 0,505'in üstündedir ((ii) neredeyse hiç düşmez). Belge bunu
  (i) için yazıyor ("boyut 0,05'in altındaysa daha az"). **Öneri 3:** sürüm 4'te "≈ %7,5" → "en çok ≈ %7,5" (aynı sayı, doğru kip).
- §8.2 karar ölçütleri ((i) + (ii) + V-7; (iii) yalnız raporlanır; ana kapıda ve K6 kol kapısında aynı), §0, §6.3, §13, §15, V-1 tutarlı. **Öneri 4 (= denetçi Ö-20):** §6.3'teki
  "(iii) büyük olasılıkla düşer" / "(iii) düşer" → "aşılır" (md. 112b'den sonra (iii) düşürmez).
- **§10 (vii) cümlesi** md. 112b'deki metinle aynı (denetçi karakter karakter doğruladı) ve matematiksel olarak doğru: gerçek kesişim yanlış alarmı 0,096'nın altındaysa (i)'nin
  onu yakalama olasılığı %95'in altındadır. Cümle koşul başınadır ve sentetik koşullar içindir; bu bağlam (v) maddesinde zaten var. Değişiklik önermiyorum.

## S7-3 — Kart 9 son metni ↔ md. 113 — tutarlı

- md. 113'ün onay listesi (V-1 güç eşiği + kapı, V-2, V-4, V-5, V-6, V-7, V-8; D3v ayet sınırı tek tanımı; karar (i) + (ii) + V-7) Kart 9'un V-1…V-8'iyle birebir; süre
  (≈ 18 + 2,5–3 = ≈ 20–21 saat), "yeni tohumla yeniden koşma yok", K6 uyarısı "(öngörü, ölçülmedi)" iki metinde aynı.
- **Öneri 5:** md. 113 "yalnız şansla en az bir koşulun düşmesi ≈ %8,4" diyor; bu 8 ana koşul + K6 kol kapısıdır. **Tasarımı durduran** ana kapı düşmesi yalnız ≈ %7,5'tir; K6 kol kapısının
  düşmesi yalnız K6'yı düşürür. Sürüm 4 metni iki sayıyı birlikte yazmalı (Kart 9 zaten öyle; md. 113'ün sıkıştırması yanlış değil, eksik).
- **Öneri 6:** Kart 9'da "V-9 → Kart 12" satırı var ama V-3 satırı yok; md. 113'ün "V-1…V-8" ifadesi V-3'ü içerir gibi okunur. Sürüm 4'te "V-3 → AÇIK-9 / Kart 5 (md. 107)" satırı.
- **Öneri 7 (= denetçi Ö-21):** Kart 9'daki "Sürüm 3.5'i denetçi ve matematikçi henüz görmedi" notu eskidi (rapor 7 ve bu kart).
- **Usul notu (kayıt):** md. 113'teki "matematikçi (a)" kart 6'daki (sürüm 3.4) görüşümdür; Kart 9 bu inceleme yazılmadan soruldu (bağlayıcı ön şart yalnız Z-6 idi, Ö-21). Sürüm 3.5
  incelemesinden sonra görüşüm değişmedi: **(a)**. Bu kartta md. 113'ün onayladığı hiçbir şeyle çelişen bulgu yok.

## S7-4 — Sürüm 4 betiği için istatistiksel tuzaklar (B1–B7 bağlayıcı: sürüm 4'te tek tanımla yazılmalı, kapı koşusundan önce)

- **B1 — Ölçüt (ii) eşiği tek sayı, tam sayı aritmetiği.** Belge "≥ 0,468 (0,5 − 2,5 · 0,289 / √500)" diyor; formülün değeri **0,46769**, yazılı değer **0,468**. B = 99'da p_∩ = (r_∩ + 1)/100,
  r_∩ = max(r_M, r_S) (B_M = B_S olduğu için), ortalama Σ(r_∩ + 1)/(100 n) → iki eşik Σ ∈ [23 385, 23 399] (n = 500) penceresinde farklı karar verir. Öneri: **yazılı 0,468** (kullanıcı
  md. 113'te bu sayıyı onayladı) ve V-2 gibi tam sayı: **5 · Σ(r_∩ + 1) ≥ 234 · n**; n = koşulabilen tekrar sayısı, **eşik n'e göre yeniden hesaplanmaz**. Kayan nokta karşılaştırması yok.
- **B2 — (iii) eşiği ve m_P'nin z'si.** 0,179 yazılı; 4/√500 = 0,17889. Öneri: **yazılı 0,179**, n < 500'de de değişmez. m_P^X = **§5.1 simetrik standartlaştırmalı** z_P^X'in
  koşulabilen tekrar ortalaması (gözlenen + B vekil, ddof 1); başka z kullanılmaz.
- **B3 — Δz_P'nin kaynağı tek anlamlı değil.** `d3.json` / `d3b.json`'da üç z profili var: üst düzey `z_ort_P2..25` (D_MIN = 1, T14 `t3_A`) ve `dmin.dmin12.z_ort`, `dmin.dmin21.z_ort`.
  Bağlayıcı: **üst düzey `z_ort_P2..25`** (D_MIN = 1 tasarımıyla uyumlu olan). Bilinmesi gerekenler: (1) M1'in z'si **yalnız vekillerle** standartlaştırılmıştır (`zv`, gözlenen
  hariç), kapının m_P'si simetriktir → ölçek ve büyük değerlerde sıkışma farkı; Pearson ölçekten bağımsızdır, sıkışmadan değil — betimleme notu olarak yazılmalı. (2) Değerler 2 ondalığa
  yuvarlı, kök 777, Markov tek null, R = 30 (her profilin SE'si 0,183 → Δz'nin ≈ 0,26); bilgi P = 2–10'da yoğun (Δz_6 ≈ +5,5). (3) Korelasyon **işaretli, Pearson, 24 P'nin
  hepsi**; P'ler bağımsız değil (P ile 2P ortak c_d taşır) → **korelasyona p değeri verilmez**. Dosya SHA'ları: `d3.json` 625e5d589aa91545ce13bc7e3522c6f99250a8930927acd5ece238be56458ebc,
  `d3b.json` 4a3b2ce925c7ffad5668a181c282c0d270130286fbd4117ddb6e74db81b16830 (Δz vektörünün SHA'sı sürüm 4'te bunlardan).
- **B4 — Clopper–Pearson iki yerde, iki ayrı anlamda.** V-1: **tek yönlü %95 alt sınır** = `beta.ppf(0,05; x, n − x + 1)`, n = 200 (koşulamayan güç tekrarı başarı sayılmaz,
  payda 200 kalır — (i) ile aynı mantık; yazılmalı). V-8: **iki yönlü %95 aralık** = `beta.ppf(0,025; x, n − x + 1)`, `beta.ppf(0,975; x + 1, n − x)` (x = 0 / x = n uçları 0 / 1),
  payda **500** ((i)'nin paydası). `scipy.stats.binomtest(...).proportion_ci(0.95)` iki yönlüdür; V-1'de kullanılırsa sınır yanlış çıkar (tek yönlü için `alternative="greater"`).
- **B5 — Tohum tekilliği.** (1) Gerçek kipte assert, **tam demet** üzerinden: (null 31/32, kol, s[, k]); kapıda (94, k, alt, i, [j]); güçte (94, k, 11–15, …). (2) Bütün bileşenler
  **Python int**, 1 ≤ bileşen < 2³²: numpy `SeedSequence` float'ı reddeder (TypeError) ve 2³²'yi iki sözcüğe böler — `[1, 2**32]` ile `[1, 0, 1]` **aynı akışı** verir (numpy 2.5.3'te
  denendi); sondaki 0 yok sayılır (`[5, 0]` ≡ `[5]`, denendi). ρ·1000 + 1 `round` ile tam sayıya (bugünkü ρ'larda kayan nokta sorun çıkarmıyor, denendi; kural yine de yazılmalı).
  (3) "250'lik partiler" kuralı (B = 999 → 250, 250, 250, 249) akış sırasını belirler; sürüm 4 bunu kodda sabitler, vektörleştirme değişikliği akışı değiştirir (SHA ile donar).
- **B6 — Kesimli kollarda (K5, K7) havuzlama.** (1) c_d = Σ_k eşleşme_k(d) / Σ_k (n_k − d)⁺ **tam sayı toplamlarıyla**; kesim başına c_d'lerin ortalaması alınmaz (kısa kesimlere
  aşırı ağırlık verir). (2) Markov modelinin üçlüleri yalnız kesim içinden; çıkarılan ayetin iki yanını birleştiren üçlü sayılmaz. (3) Gözlenen ve vekil paydaları **birebir eşit**
  assert'i (her d için). (4) Herhangi bir d'de Σ(n_k − d)⁺ = 0 → koşulamadı (104 sûrede beklenmez; assert). (5) n_k < 3 vekil = gözlenen; tek tokenlık kesim sözcük tarafında sabit;
  Kur'an kipinde `kenar_sabit` yok. (6) Boş kesim numara almaz (Ö-8); k sayımı çıkarma işleminden **sonra**, harfi olan kesimler üzerinden.
- **B7 — "Örtük tek null boyutu" (V-8 eki) formülü.** 1 − Π_P [Φ(c − m_P) − Φ(−c − m_P)], c = **3,0708** (= Φ⁻¹(1 − (1 − 0,95^{1/24})/2); belgede 3,071), P = 2..25,
  m_P koşulabilen tekrar ortalaması. Varsayım (yazılmalı): z_P ~ N(m_P, 1) ve P'ler arası bağımsızlık — ikisi de yaklaşıktır (simetrik z'nin varyansı B/(B + 1); P / 2P bağımlı);
  çıktı yalnız betimlemedir, (i)'nin ölçtüğü oranın yerine geçmez.

**Öneri 8 (ölçülmedi):** sürüm 4 öz-sınamasına B1'in tam sayı biçimi ile kayan nokta biçiminin sınır penceresinde (Σ = 23 384 / 23 385 / 23 400) karşılaştırması ve B5'in tohum
demetlerinin tekillik assert'i için yapay bir çakışma denemesi eklenmeli.

## Özet
| No | Tür | Konu |
|---|---|---|
| S7-1 | doğrulandı (+ betik tuzağı bağlayıcı, B5'e bağlı) | Z-6 tek anlamlı; sentetik 20 000 parçada 0 ihlal |
| S7-2 | doğrulandı; öneri 3, 4 | %0,77 / %0,21 / %0,97 / %7,5 / %8,4 / 0,096 tutuyor (üst sınır olarak) |
| S7-3 | tutarlı; öneri 5, 6, 7 | Kart 9 ↔ md. 113 çelişkisiz |
| S7-4 | **bağlayıcı B1–B7** (sürüm 4, kapıdan önce) | (ii) eşiği, (iii) eşiği / z, Δz kaynağı, iki CP, tohum, kesimli havuzlama, örtük boyut formülü |

Dondurmayı engelleyen: **yok**. Öngörü içeren cümle bu kartta yok; bütün sayılar aritmetik ya da sentetik.

Sade: "Sürüm 3.5'i matematik açısından yeniden hesapladım: deneme sınavının şansla takılma oranları (koşul başına yaklaşık yüzde 1, ana sınavda en çok yaklaşık yüzde 7,5) ve kafiye
denetimi için yazılan yeni ayet bölme kuralı doğru; onayladığınız kurallarla çelişen bir şey yok. Programı yazacak sürüm 4 için, aynı kuralın iki türlü kodlanmasına yol açabilecek
yedi küçük ayrıntının tek anlamla yazılması gerekiyor; hiçbiri dondurmayı durdurmuyor."
