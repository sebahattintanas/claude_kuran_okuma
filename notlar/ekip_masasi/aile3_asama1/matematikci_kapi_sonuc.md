# Matematikçi kartı — Aile 3 Aşama 1 T3 kalibrasyon kapısının sonucu (okuma ve seçenek taslağı)

Matematikçi, 2026-12-10, Mercek Oturum 25 (kripto hattı). Girdi: `ciktilar/aile3/t3_kapi_onkayit.json` (commit eb28448a; kapı-2 `46f666cf…`, kök 94, R0 = 500, B = 99,
Windows AMD64), `notlar/ONKAYIT_aile3_asama1.md` sürüm 4.3.1 (DONMADI) §6.3, §6.4, §8.2, §10, §10.1, §14, §16.2, §17; KARARLAR md. 106–124; kartlarım 1, 3, 4, 6.
**Kur'an verisi açılmadı. Yeni koşu, yeni sentetik deneme yapılmadı** (bu kart için çatal 0; tasarım seçimi için hiçbir şey denenmedi). Bütün sayılar çıktı JSON'unun
`kosullar.*.tekrarlar` / `betimleme` / `iii` / `V8` alanlarından; JSON'daki özet alanlarıyla (kesişim sayısı, Σ(r_∩ + 1), geçti / düştü) yeniden hesap **birebir aynı**.
Çıktının geçerliliği (SHA, sürdürme, `.gunluk.json`'un 0 birimlik sürdürmeyle üzerine yazılması) denetçinin işidir; bu kart onu varsayar.
Bölüm 1–2 ölçümdür; bölüm 3 karşılaştırma; bölüm 4 öneridir (karar kullanıcınındır, Seviye 3).

## Özet
- **Ana kapı düştü (3 / 8 koşul), K6 kol kapısı düştü.** D3b **(i) ve (ii)**'de düştü: kesişim yanlış alarmı **106 / 500 = 0,212** (CP %95 [0,177; 0,250]; Bin(500; 0,05)
  altında P(X ≥ 106) ≈ 1,7·10⁻³⁶, 9 koşulla Bonferroni ≈ 1,5·10⁻³⁵). D3c, 8. koşul ve D3v **yalnız (ii)**'de düştü: yanlış alarm 0,036 / 0,040 / 0,032 (eşiğin altında), ama
  p_∩ ortalaması 0,221 / 0,230 / 0,440 (eşik 0,468; iki null'dan biri geçerli olsaydı ≥ 0,505).
- **Mekanizma (ölçüm):** sözcükler arası uyum taşıyan dört sentetik dilde **iki null da geçersiz**: Markov-2 500 / 500 tekrarda reddeder (örtük boyut ≈ 1,0), komşu sınıf
  sözcük null'u tek başına 0,37 / 0,33 / 0,28 / 0,08 oranında reddeder. Kesişimin güvencesi ("biri geçerliyse ≤ 0,05") bu dillerde **boştur**; D3c / 8 / D3v'de (i)'yi tutan
  tek şey `kat_P` şartının rastlantısal uyuşmazlığıdır (Markov P* = 7 ya da 2, sözcük P* = 6 ya da 4). D3b'de iki null'un en belirgin periyodu aynı yere (P = 6) düşer →
  101 / 106 yanlış alarm (6, 6) çiftidir.
- **Öngörümle karşılaştırma:** yön doğru, büyüklük yanlış. D3b'de (i)'nin geçeceğini ve yanlış alarmın ≈ 0,057–0,067 olacağını öngörmüştüm; ölçülen 0,212 (alt sınır bile
  öngörü aralığımın ≈ 2,6 katı). (ii)'nin "neredeyse hiç düşmeyeceğini" yazmıştım; dört koşulda düştü ve (i)'nin göremediği bozukluğu yakalayan ölçüt o oldu. Beklenenden kötü.
- **Eğilim:** (b) hayır. (c) kayıt olarak hemen; devam isteniyorsa (a) yalnız md. 106a'nın ekip eğilimi olan **D_MIN = 21** biçiminde, yeni ön-kayıt sürümüyle ve
  sonuç görülmeden yazılmış **yeni bir kapı dili** ile. Ayrıntı ve usul bedeli bölüm 4'te.

---

## 1. Koşul koşul sonuç (ölçüm)

Ölçütler (§8.2, md. 112b): (i) kesişim kararı sayımı ≤ 37 / 500 · (ii) B1: 5 · Σ(r_∩ + 1) ≥ 234 · n (n = 500 → Σ ≥ 23 400; p_∩ ortalaması ≥ 0,468) · V-7 koşulamayan ≤ 5 ·
(iii) yalnız raporlanır. Koşulamayan tekrar **bütün koşullarda 0** (V-7 hepsinde geçti).

### 1.1 Ana tablo
| k | Koşul | Kesişim YA x / 500 (oran; CP %95) | (i) | Σ(r_∩+1) · p_∩ ort. (%95 GA) | (ii) | Sonuç | (iii) |
|---|---|---|---|---|---|---|---|
| 1 | D1 | 20 (0,040; 0,025–0,061) | ✓ | 24 130 · 0,483 (0,458–0,507) | ✓ | geçti | aşıldı |
| 2 | D2 | 17 (0,034; 0,020–0,054) | ✓ | 27 110 · 0,542 (0,517–0,567) | ✓ | geçti | — |
| 3 | D3 | 16 (0,032; 0,018–0,051) | ✓ | 25 485 · 0,510 (0,485–0,535) | ✓ | geçti | — |
| 4 | **D3b** | **106 (0,212; 0,177–0,250)** | **✗** | **8 419 · 0,168 (0,152–0,184)** | **✗** | **düştü** | aşıldı |
| 5 | **D3c** | 18 (0,036; 0,021–0,056) | ✓ | **11 030 · 0,221 (0,201–0,240)** | **✗** | **düştü** | aşıldı |
| 6 | het γ 0,15 | 14 (0,028; 0,015–0,047) | ✓ | 27 822 · 0,556 (0,531–0,582) | ✓ | geçti | aşıldı (yalnız P = 3) |
| 7 | het γ 0,3 | 22 (0,044; 0,028–0,066) | ✓ | 27 404 · 0,548 (0,523–0,574) | ✓ | geçti | aşıldı (yalnız P = 3) |
| 8 | **D3c iskelet izd.** | 20 (0,040; 0,025–0,061) | ✓ | **11 518 · 0,230 (0,211–0,250)** | **✗** | **düştü** | aşıldı |
| 9 | **D3v (K6 kol kapısı)** | 16 (0,032; 0,018–0,051) | ✓ | **22 008 · 0,440 (0,415–0,465)** | **✗** | **düştü** | aşıldı |
CP = iki yönlü Clopper–Pearson (V-8 (a) tanımı; JSON'daki V-8 aralıklarıyla aynı). p_∩ GA = normal yaklaşım, ortalama ± 1,96 SE (betimleme; kapı kararı tam sayı ölçütüyle).
(ii)'deki açığın büyüklüğü (0,505 tabanına göre, SE biriminde): D3b −41, D3c −29, k8 −28, D3v −5,1; geçen koşullar −1,8 (D1) … +4,0. **Düşüşlerin hiçbiri şans payı
sınırında değil** (şansla ana kapı düşmesi en çok ≈ %7,5, §8.2).

### 1.2 Hangi null nerede aştı (tek null sayımları — betimleme, kapı kararı değil)
| k | Koşul | Markov p ≤ 0,05 (oran; CP) | Sözcük p ≤ 0,05 (oran; CP) | İkisi birden | ikisi + `kat_P` (= kesişim) | P*_M ~ P*_S katlı (ikisi birden olanlarda) | V-8 (c) örtük boyut M / S |
|---|---|---|---|---|---|---|---|
| 1 | D1 | 48 (0,096; 0,072–0,125) | 37 (0,074; 0,053–0,101) | 22 | 20 | 0,91 | 0,091 / 0,079 |
| 2 | D2 | 32 (0,064) | 28 (0,056) | 19 | 17 | 0,89 | — |
| 3 | D3 | **144 (0,288; 0,249–0,330)** | 32 (0,064; 0,044–0,089) | 21 | 16 | 0,76 | — |
| 4 | D3b | **500 (1,0)** | **186 (0,372; 0,330–0,416)** | 186 | 106 | 0,57 | 1,000 / 0,375 |
| 5 | D3c | **500 (1,0)** | **166 (0,332; 0,291–0,375)** | 166 | 18 | 0,11 | 1,000 / 0,314 |
| 6 | het 0,15 | 29 (0,058) | 23 (0,046) | 14 | 14 | 1,00 | 0,051 / 0,051 |
| 7 | het 0,3 | 43 (0,086; 0,063–0,114) | 32 (0,064) | 23 | 22 | 0,96 | 0,057 / 0,051 |
| 8 | D3c iskelet | **500 (1,0)** | **141 (0,282; 0,243–0,324)** | 141 | 20 | 0,14 | 1,000 / 0,276 |
| 9 | D3v | **500 (1,0)** | **42 (0,084; 0,061–0,112)** | 42 | 16 | 0,38 | 1,000 / 0,090 |
Okuma (ölçüm): (1) **Markov-2 bütün D3 ailesinde geçersiz** (D3'te tek başına 0,29, uyumlu dört dilde 1,0) — md. 106a'nın gerekçesi aynen doğrulandı. (2) **Sözcük null'u
uyumsuz dillerde kalibre** (D2, D3, het: 0,046–0,064; D3'te m_P^S'nin hepsi |·| < 0,18), **uyumlu dillerde liberal** (0,08–0,37). D1'de sözcük null'u hafif liberal görünür
(0,074; alt sınır 0,053) ama kesişim 0,040'ta kalır. (3) V-8 (c)'nin normal yaklaşımla bulduğu örtük boyutlar ampirik tek null oranlarıyla tutarlı (ör. D3b 0,375 ↔ 0,372;
D3v 0,090 ↔ 0,084) — yaklaşım bu koşullarda iş görüyor. (4) Uyumlu dillerde Markov her tekrarda reddettiği için **kesişim kararı = sözcük null'u + `kat_P` süzgeci**.

### 1.3 Sözcük null'unun yanlılığı nereden geliyor (V-8 (b); betimleme, p yok)
Sözcük null'unun m_P^S profili ile M1 uyum profili Δz_P (D3b − D3; önceden SHA'sı yazılmış vektör) arasındaki işaretli Pearson: **D3b 0,83 · D3c 0,79 · k8 0,78 · D3v 0,90**;
uyumsuz koşullarda −0,11 … +0,03. En büyük m_P^S: D3b P = 6 **+2,29**, P = 4 −1,93; D3c P = 6 +2,13; k8 P = 6 +2,03; D3v P = 6 +1,16. Yani kalan yanlılık M1'in uyum
tümseğinin biçimini taşıyor: komşu sınıf karıştırma uyumun bir kısmını vekile taşıyor, bir kısmını taşımıyor (nedeni ayrıca bölüm 3'te).

### 1.4 Düşen koşullarda yanlış alarmların periyot dağılımı (kesişim kararı "desteklendi" olan tekrarlar)
| k | Yanlış alarm (P*_M, P*_S) çiftleri | Bütün tekrarlarda P*_M modu | P*_S modu |
|---|---|---|---|
| 4 D3b (106) | **(6, 6) 101** · (7, 7) 2 · (9, 9) 2 · (6, 18) 1 | 6 (471 / 500) | 6 (225), 4 (143) |
| 5 D3c (18) | (7, 7) 10 · (2, 4) 2 · (2, 6) 2 · (4, 4) 1 · (7, 21) 1 · (10, 5) 1 · (10, 10) 1 | **7** (471) | **6** (205), 4 (70) |
| 8 D3c iskelet (20) | (7, 7) 7 · (3, 6) 5 · (5, 5) 2 · (2, 2/6/14/24) 4 · (10, 5) 1 · (10, 10) 1 | **7** (450) | **6** (189), 4 (64) |
| 9 D3v (16) | **(2, 6) 6 · (2, 4) 4** · (2, 8/10/16) 3 · (3, 3) 1 · (7, 7) 1 · (7, 21) 1 | 2 (281), 7 (207) | 6 (92) |
Okuma: D3b'de yanlış alarm tek bir ortak kör noktadan (P = 6) gelir — `kat_P`'nin ayırmadığı türden (§6.4'te önceden yazılı sınır). D3c / k8'de Markov'un en belirgin
periyodu 7'ye kayar, sözcük null'ununki 6'da kalır → `kat_P` çoğu çifti eler; (i) bu yüzden geçer. D3v'de yanlış alarmların 13 / 16'sı P*_M = 2'den gelir: `kat_P`'de 2 bütün çift
periyotlarla ilişkilidir (§8.2 yapısal not). **Kesişimin (i)'deki başarısı bu üç koşulda tasarımdan değil, iki null'un yanlılığının farklı periyotlara düşmesinden gelir;** bir
başka dilde (ya da Arapçada) aynı yere düşmeyeceğinin güvencesi yok — D3b bunun düştüğü örnek.

### 1.5 Parça / uzunluk ilişkisi
Çıktı her tekrar için yalnız **parça sayısı** ve **toplam harf**ı tutar; parça başına boy ya da parça başına istatistik yoktur → parça içi uzunluk ilişkisi (sentetikte "sûre"
boyu) **bu çıktıdan ölçülemez**. Tekrar düzeyinde (nokta-çift serili r, Mann–Whitney; betimleme, 9 koşul × 2 ölçü düzeltmesiz):
D3b parça r = 0,033 (MW p = 0,52), D3c 0,014 (0,86), k8 −0,003 (0,96), D3v −0,077 (0,067). Düşen koşullarda yanlış alarm parça sayısıyla ilişkili görünmüyor.
Geçen D2'de r = 0,139 (MW p = 0,003; 18 karşılaştırmada Bonferroni ≈ 0,05) — okurken fark edildi, yorum yok. Toplam harf tekrarlar arasında ±%0,3 oynar (sentetik N sabit),
ilişki için bilgi taşımaz. Spearman(parça, r_S) bütün koşullarda |ρ| ≤ 0,07.

## 2. K6 kol kapısı (k = 9, D3v) neden düştü
- **Düşüren ölçüt yalnız (ii):** Σ(r_∩ + 1) = **22 008 < 23 400** (5 · 22 008 = 110 040 < 117 000); p_∩ ortalaması **0,440** (%95 GA 0,415–0,465 — üst sınır bile eşiğin, 0,468,
  altında; 0,505 tabanından −5,1 SE). Açık: 1 392 sıra birimi (tekrar başına ≈ 2,8).
- (i) geçti: 16 / 500 = 0,032 (0,018–0,051). V-7 geçti (koşulamayan 0).
- Neden: Markov köprüsü D3v'de 500 / 500 reddeder (P*_M 2 ya da 7); p_∩ = p_S olur. Ayet içi komşu sınıf + ayet son tokenı yerinde null'u tek başına 42 / 500 = **0,084**
  (0,061–0,112) reddeder, ortalama p_S 0,440 → hafif ama açık liberal. Sözcük m_P^S profili uyum profiliyle 0,90 korelasyonlu, en büyük +1,16 (P = 6).
- Öngörüyle: §8.2'de "Markov-2 yanlılığı kesişim yanlış alarmını yükseltirse K6 kol kapısının **(i)'de** düşmesi olasıdır" yazılmıştı. Düşüş (ii)'den geldi, (i)'den değil.
- Sonuç kuralı (§9.2): K6 düşer → Tablo C / D (K5 + K7). Ana kapı düştüğü için bu şimdilik yalnız kayıttır.

## 3. Öngörülerle karşılaştırma (benim ve kriptoloğun)
| Öngörü (kaynak) | Ölçülen | Değerlendirme |
|---|---|---|
| D3b'de (i) geçer, kesişim YA ≈ 0,057–0,067; \|m_6^S\| ≈ 0,55 (kart 4 S2.3, f ≈ %10–15) | (i) düştü, YA 0,212 (0,177–0,250); m_6^S = +2,29 | **Yanlış, beklenenden çok kötü** (≈ 4 kat kalıntı) |
| D3c ve 8. koşulda (i) sınırda (≈ 0,065–0,085), (iii) aşılır (kart 4) | (i) 0,036 / 0,040 geçti; (ii) düştü; (iii) aşıldı | (iii) doğru; (i) daha iyi çıktı ama **yanlış nedenle** (P* kayması, 1.4) |
| "Kalıntı iki null'da da P = 6'dadır" (kart 4 S2.3) | D3b'de doğru; D3c / k8'de Markov P* = 7 | Kısmen yanlış |
| (ii) "tek null'dakinden zayıf", şansla ≲ %0,21 düşer (§8.2, kart 7) | 4 koşulda büyük farkla düştü | **Yanlış:** (ii), iki null'un birlikte geçersizliğini (i)'den iyi yakaladı |
| K6 kol kapısı Markov yanlılığıyla (i)'de düşebilir (kart 6 S1.2) | (ii)'de düştü | Yön doğru, ölçüt yanlış |
| "(b) uyumun ≈ %85–90'ını taşır; kapı D3b / D3c / 8'de büyük olasılıkla yine düşer" (kart 3–4; md. 109 kayıt uyarısı; kriptolog Kart 10) | 3 koşulda düştü | Düşüş doğru öngörüldü; büyüklük küçük tahmin edildi |
| Kart 12 satırım: "(c) … YA ≈ 0,096'ya kadar görünmeyebilir; kapı düşerse bu bir bulgudur" | YA 0,212, kör bölgenin çok üstünde | Kapı görünür biçimde düştü; md. 112b seçimi sonucu değiştirmedi |
| Kriptolog (sürüm 1 günlüğü, §6.3): "kapıda D3b'de iki null'un birlikte yanılması mümkündür" | Oldu | Doğru |
| md. 106a gerekçesi: Markov tek başına D3 / D3b'de yanılır | 0,288 / 1,0 | Doğru |

**Kalıntıyı neden küçük kestirdim (aday nedenler; ölçülmedi):** (1) kart 4'te ss_S / ss_M ≈ 1 varsaymış ve "ss_S küçükse kalıntı daha büyük görünür" diye uyarmıştım —
komşu sınıf vekilleri gözlenene ve birbirine daha çok benzediği için z birimi şişmiş olabilir; (2) sınıfın sözcük boyuna körlüğü (kart 4 S2.2) f'ye eklenmemişti;
(3) f ≈ %10 aritmetiği yalnız ikinci harf kaybını sayıyordu. Hangisinin baskın olduğunu çıktı söylemez (z bileşenleri ve vekil ss'leri kaydedilmedi). Ders: **kapı öncesi
aritmetik kestirimim tek bir varsayıma (ss oranı) asılıydı ve bu varsayım sınanmadan "(i) geçer" dedim; öngörü cümlelerinin yanına varsayım duyarlılığı yazılmalıydı.**
(iii)'ün (0,179) bütün düşen koşullarda aşıldığını ve iki geçen koşulda (het) yalnız P = 3'te sınırda aşıldığını da not ediyorum: (iii) kapı ölçütü olsaydı (md. 112b (a))
kapı 6 / 8 koşulda düşerdi (D1, het 0,15, het 0,3 dahil; yalnız D2 ve D3 geçerdi); D1'de |m| ≈ 0,8 iken YA 0,040 → (iii) tek başına yanlış alarmı iyi kestirmiyor (betimleme).

## 4. Kullanıcıya gidecek seçenekler — taslak (Seviye 3; kriptoloğun girdisi; karar kullanıcınındır)

Ortak usul zemini: tasarım **donmadı**; Kur'an verisine T3 adına dokunulmadı → körlük korunuyor, Aşama 1 ailesinin α'sı harcanmadı. §8.2: kapı düşünce tasarım donmaz,
kullanıcıya dönülür; **aynı tasarımı yeni tohumla yeniden koşmak yasak** (çatal). Kapı sonucu görüldükten sonra karıştırma kipi, kesişim biçimi, koşul kümesi, ölçütler,
D_MIN değişirse **sapma** (§14) ve ilgili md. 106a / 108 / 109 / 112b'nin **yeniden açılması** (Seviye 3). Çatal sayımı: bu kapı koşusu, tasarım seçimine geri besleme
yapabilecek **ilk** tam sentetik sonuçtur; §16.2'ye "çatal 1: kapı-2 sonucu görüldü" diye girmeli ve bundan sonraki her tasarım değişikliğinin yanında bu yazılmalı.

**Kriptoloğa ve yöneticiye örnek notu:** CLAUDE.md kart biçimi örnek ayet (Arapça + meal) ister. Bu kartta Kur'an metni açılmadı; uyum mekanizmasının ön-kayıttaki örneği
33:35'tir (§6.3: "komşu sözcüklerin aynı ال ve aynı sonla dizilmesi"). Arapça metin ve meal kart yazılırken `metin_taban.metin(33, 35, "ana")` ve `okuma_metni.json`'dan
alınmalı (ben yazmadım).

### (a) Tasarımı onarmak (yeni ön-kayıt sürümü, yeni kapı)
Ölçümün söylediği: sorun **sözcükler arası uyumun küçük gecikmelerde (d ≈ 4–8) iki null'a birlikte sızması**. Üç onarım yolu, sıra eğilimime göre:
- **(a1) D_MIN = 21 (md. 106a'nın (a) seçeneği; ekip eğilimiydi):** A_P yalnız d ≥ 21 gecikmelerinden; iki null ve `kat_P` korunabilir (md. 106a'da kullanıcının seçtiği ikinci
  karşılaştırma kalır, D_MIN eklenir) ya da yalnız Markov. Önceki kanıt (M1, kök 777, R = 30, tek null Markov; **"aranırken bulundu"** — 21 değeri D3 profili görüldükten sonra
  seçildi): D3b 0 / 30, D3 1 / 30, D2 2 / 30; güç kaybı D1 S2 (atlama 20) 0,37 → 0,23, öteki hücrelerde SE içinde. Bu kapının V-8 (b) profili de tümseğin d = 5–8 kökenli
  olduğunu destekliyor (betimleme). **Riskler:** R = 30'un CP üst sınırı ≈ 0,12 — kalibrasyonu göstermez; D3b'de d = 12–13'te hâlâ ≈ +1 SS vardı; D3c'nin daha uzun
  sözcükleri ve Arapçada idâfe / i'râb zincirleri daha uzun erimli olabilir. Bu kapının çıktısı d'ye göre ayrışmış veri tutmadığı için D_MIN = 21'in bu dillerde tuttuğunu
  **buradan söyleyemem**.
- (a2) Daha ince sınıf (kart 4 S4-3'teki (b′): + sondan ikinci harf; ya da + boy bandı). Kart 4'te (b′) için bile |m_6| ≈ 0,19 kestirmiştim; ölçülen kalıntı ≈ 4 kat olduğuna
  göre büyük olasılıkla yetmez (öngörü, ölçülmedi — ve bu kartın öngörü sicili bölüm 3'te). Sınıf büyüdükçe kısa parçalarda vekil gözlenene yapışır, güç düşer. Eğilimim değil.
- (a3) Üçüncü null olarak sözcük düzeyi Markov-1 (token zinciri) vekili: uyumu tam taşır, ama parametriktir (kesinliği yok) ve Kur'an'ın seyrek sözcük dağarcığında (çok sayıda
  tek geçen sözcük) vekil gözlenenin neredeyse kopyası olur → güç ≈ 0 beklenir (öngörü, ölçülmedi). Eğilimim değil.
**Usul bedeli (a):** md. 106a (ve (a2)'de md. 109) yeniden açılır — Seviye 3, tek tek; §14 sapma kaydı ("kapı-2 sonucu görüldükten sonra"); ön-kayıt **sürüm 5** (DONMADI
kalır); betik kapı-3 + denetçi denetimi; **yeni kapı koşusu** (9 koşul ≈ 70 500 birim-sn kestirimi, sürüm 4.2 dumanı; tek çekirdekte ≈ 20 saat) — oturum kotası (≤ 1 yeni
gerçek koşu) yöneticinin sayımına göre ayrı oturuma düşebilir; açık ön-kayıt sayısı değişmez (Aşama 1 zaten açık). **Şartlarım:** (1) yeni kapı **yeni kök** (94 değil) ile;
(2) kapıya sonuç görülmeden tanımı yazılmış **en az bir yeni uyum dili** girer (ör. uyumun bir ya da iki sözcük atlayarak sürdüğü, idâfe benzeri uzun erimli bir varyant)
— aksi hâlde onarım bu 500 tekrara ve bu dört dile ayarlanmış olur; (3) mevcut 9 koşul aynen kalır, hiçbiri çıkarılmaz; (4) §8.3 güç ölçümü yeni istatistikle yapılır
(D_MIN'in gücü Aşama 0 / M1'den taşınmaz).

### (b) T3'ü geçen koşulların dil sınıfına daraltmak
Geçen sınıf: D1, D2, D3, het 0,15 / 0,3 — **komşu sözcükler arasında yazılı uyum olmayan** diller. Kaybedilen: D3b, D3c, iskelet izdüşümü (K1'in kalibrasyonu, md. 107'nin
"kırılgan" etiketi buna bağlı) ve K6.
- **Arapça hangi sınıfa yakın:** ölçmedik ve bu kartta ölçmedim. Dilbilgisinden (ölçüm değil) bildiğimiz: Arapçada belirlilik (ال) ve sayı / cinsiyet uyumu (ـون / ـين / ـات / ـة)
  sıfat–isim dizilerinde yazıya geçer; D3b / D3c'nin uyum mekanizması tam bu yapının taklididir (önek / sonek listeleri Arapçadan modellendi). Yani mekanizma bakımından
  Arapça **düşen** sınıfın içindedir; **büyüklüğü** (rasm-2 harf akışında komşu sözcük uyumunun sıklığı D3b'nin 0,35'ine ya da D3c'nin 0,5'ine göre ne kadar) bilinmiyor ve
  Kur'an verisine bakmadan bilinemez (bakmak ayrı bir Seviye 3 karar ve körlük sorusu olur).
- Sonuç: daraltılmış T3'te Kur'an'da "desteklendi" çıkarsa sözcükler arası uyumdan ayrılamaz (§10 sınır (iii) zaten bunu söylüyor, ama artık kalibrasyonla da desteklenmez);
  okunabilir tek sonuç "desteklenmedi" olur. Sonucu önceden yalnız bir yönde yorumlanabilen bir test.
- **Usul bedeli:** koşul kümesini kapı sonucundan sonra daraltmak §8.2 son paragrafına göre sapmadır ve düşen koşulları çıkararak kapıyı "geçirmek" demektir — çatalın en açık
  biçimi. md. 107 (8. koşul her zaman) ve md. 111 (K6 kol kapısı) da yeniden açılır. Yeni koşu gerekmez (tek "ucuz" yanı).
- **Eğilimim değil; önermiyorum.**

### (c) Aşama 1'i "alet bu sınıfta kalibre edilemedi" null'u olarak kaydedip kapatmak
- Kayıt cümlesi taslağı (ölçüm, Kur'an hakkında değil): "T3 (rasm-2, D_MIN = 1, Markov-2 ∩ komşu sınıf sözcük karıştırma, `kat_P`, q = 20) sözcükler arası yazılı uyum
  taşıyan sentetik dillerde kalibre edilemedi: D3b'de kesişim yanlış alarmı 0,212 (CP %95 0,177–0,250; hedef ≤ 0,05), D3c / iskelet izdüşümü / D3v'de p_∩ ortalaması
  0,221 / 0,230 / 0,440 (eşik 0,468); iki null da bu dillerde geçersiz. Kur'an verisi T3 için okunmadı; hüküm yok."
- Bu bir **yöntem bulgusudur**: Aşama 3'teki (T4, T5 …) aynı null ailesini (Markov-2, sözcük karıştırma) kullanacak testler için doğrudan uyarıdır; o ailelerin ön-kayıtları
  aynı uyumlu dilleri kapılarına almalı.
- **Usul bedeli:** iptal / kapatma Seviye 3. §10.1'in TUR3 §2.8 kuralı yalnız "desteklendi / desteklenmedi"yi tanımlar; "kalibre edilemedi" için Aşama 2'nin ne olacağı
  **yazılı değil** → ayrı Seviye 3 soru: Aşama 2 yalnız betimleme mi (doğal okuma: profil ayrışması kurulamadı), yoksa Aşama 2 de bekler mi. md. 106b gereği ELS ve Aşama 3
  aileleri etkilenmez. α harcanmadığı için ileride (a1) türü bir sürümle yeniden açmak çoklu test değildir; ama kapatma kaydına "kapı-2 sonucu görüldü (çatal 1)" yazılır ve
  yeniden açan sürüm bunu taşır. Yeni koşu yok, kota yükü yok.

### Eğilimim
**(c) şimdi; devam isteniyorsa (a1) ayrı ve yeni bir ön-kayıt sürümüyle.** Gerekçe: kapı işini yaptı — tasarımın en çok güvendiği güvence ("iki null'dan biri doğruysa ≤ 0,05")
Arapçanın taşıdığı bilinen bir yapıda iki null'un birlikte çökmesiyle boşaldı; (ii) bunu dört koşulda gösterdi, (i) bir koşulda. Bu sonucu kayda "kalibre edilemedi" diye
geçirmek, ardından onarımı ayrı bir karar olarak tartmak, çatalı en görünür tutan yoldur. (a1) ekibin md. 106a'daki ilk önerisiydi, bu kapıdan türetilmedi; yine de 21 değeri
"aranırken bulundu"dur ve yeni dil + yeni kökle sınanmadan güvenilmemeli. (a2) / (a3) önermiyorum. (b) önermiyorum: Arapça mekanizma bakımından düşen sınıftadır ve daraltma
kapıyı düşen koşulları atarak geçirir.

**Öngörü (ölçülmedi; sicilim bölüm 3'te — ağırlığı buna göre):** (a1) iki null + D_MIN = 21 ile D3b / D3c'de (ii)'nin geçmesi muhtemel, ama uzun erimli yeni uyum dilinde
yine düşebilir; kestirimime bu kez güven aralığı veremiyorum.
