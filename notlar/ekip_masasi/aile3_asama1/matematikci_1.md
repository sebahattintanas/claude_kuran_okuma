# Matematikçi kartı 1 — Aile 3 Aşama 1 ön-kayıt sürüm 0 incelemesi (T3, öz-vekil Markov-2)

Matematikçi, 2026-12-08, Mercek Oturum 22. İncelenen: `notlar/ONKAYIT_aile3_asama1.md` sürüm 0 (385429a5), `betikler/aile3_t3.py` (4f570b2f…),
`betikler/aile3_t14_guc.py`, `notlar/AILE3_ASAMA0_rapor.md`, KARARLAR md. 58b, 71c–e, 77–79, 83, 86, 90. Denetçi raporu `rapor_aile3_asama1_0.md` (7f47bebd)
kart yazılırken okundu; çakışan yerlerde atıf verdim (D-n).
**Kur'an verisi üzerinde hiçbir hesap yapılmadı.** Bütün sayılar sentetiktir (Ek A). Bu kart bulgu değildir; ön-kayıt tasarımı üzerine öneridir. Karar kullanıcınındır.

## Özet (önem sırasıyla)

1. **KRİTİK — M1:** Markov-2 öz-vekil null'u, kök-kalıp (şablon) biçimbilimli sentetik bir dilde **geçersiz**: şifre yokken yanlış alarm
   11/30 = 0,37 (D3) ve 30/30 = 1,00 (D3b, sıfat uyumlu). Uyumsuzluk d = 3…12 gecikmelerinde. Arapça şablon biçimbilimli bir dildir; ön-kayıt bu
   hâliyle donarsa T3'ün "geçti" sonucu büyük olasılıkla şifreyi ya da fâsılayı değil **biçimbilimi** ölçer ve K5–K7 bunu ayıramaz.
   Önerilen onarım: A_P'yi yalnız **d ≥ D_MIN** gecikmelerinden kurmak (D_MIN = 21). Sentetikte kalibrasyonu geri getiriyor (0/30 – 2/30), güç büyük ölçüde korunuyor.
2. **M2:** Sûreler arası heterojenlik (AÇIK-6, denetçi D-11) mekanizması küçük d'de bir **basamak** üretir; yerel taban çoğunu siler. Güçlü heterojenlikte
   zayıf liberallik işareti var (2/30; ortalama sıra −2,0 SE). D_MIN aynı basamağı da dışarıda bırakır.
3. **M7:** Kalibrasyon kapısı (§8.2) küçük α'da dişsiz: α/m = 0,0056, R = 200'de gerçek boyutu **iki katı** olan test kapıdan %81 olasılıkla geçer.
   Kapı p dağılımının bütününe (sıra düzgünlüğü) ve D3 / D3b / heterojen dillere genişletilmeli.
4. **M5 (AÇIK-2):** (b) seçeneğinde programın aile düzeyi yanlış alarmı ≤ 0,20'ye (bağımsızlıkta ≈ 0,185) çıkar. Eğilim **(c) α harcama**: aile düzeyi ≤ 0,05 ve md. 71c / 71e ile tutarlı.
5. **M8 (AÇIK-4):** K5–K7 paydaya girmez, ama yalnız şu koşulla: tek olumlu yorum cümlesi (yorum tablosu 1. satır) kesişim–birleşim testi olarak okunur. Tablo eksik ve satırları çakışıyor.

---

## Bulgular

### M1 — KRİTİK: Markov-2 öz-vekil null'u şablon biçimbilimini taşımaz → yanlış alarm (soru 2, 7)

**Sorun.** H0, gözlenen akışın kendi 2. derece Markov vekillerinden ayırt edilemediğini söylüyor (§1). Vekil, iki harften uzun bağımlılıkları taşımaz.
Arapçada sözcük içi yapı şablonludur: kök harfleri kalıbın sabit harfleriyle (ا و ي م ت …) ve ön ekle / son ekle (ال، و، ون، ين، ة) belli uzaklıklarda dizilir.
Sıfat–isim uyumunda aynı önek ve sonek bitişik iki sözcükte tekrarlanır. Bu düzen, c_d'de d ≈ 3…12 arasında **düzgün olmayan** bir profil üretir.
Yerel taban ±3 bu profili silemez. Profil küçük P'lerin (2–12) katlarına ve büyük P'lerin ilk katına düşer.
Aşama 0'ın iki sentetik dili bu yapıyı içermez: D2 zaten Markov-2'dir. D1'de sözcük içi harfler 1. derece Markov'dur ve şablon yoktur.
Kalibrasyon kanıtı (D1 0,05, D2 0,075; R = 40) bu riski sınamaz.

**Kanıt (sentetik; Ek A; B = 99, R = 30, ana tasarım: havuzlu c_d, tek havuzlu Markov-2, sentetik log-düzgün parça boyları).**
D3: 13 kalıp, 8 önek, 10 sonek, 3000 kök ve %30 işlev sözcüğünden oluşan yapay "kök-kalıp" dili. Parametreleri elle seçtim; Kur'an'dan eğitilmedi.
D3b: D3'e ek olarak, içerik sözcüğünden sonra 0,35 olasılıkla aynı önekli ve sonekli ikinci bir sözcük gelir (sıfat uyumu).

| Dil (şifre yok, ρ = 0) | p ≤ 0,05 oranı (%95 CP aralığı) | Ortalama sıra (beklenen 49,5; SE 5,3) | c_d uyumsuzluğu (gözlenen − vekil ort., vekil SS cinsinden) |
|---|---|---|---|
| D2 (taban) | 0/30 (0 – 0,12) | 49,0 | d = 1…25'te hepsi \|·\| < 0,4 |
| D3 | **11/30 = 0,37** (0,20 – 0,56) | **18,5** (−5,9 SE) | d = 3…10: −4,9 · −8,1 · −3,9 · +6,2 · +6,6 · +1,7 · −3,7 · −2,2; d ≥ 13'te \|·\| < 0,5 |
| D3b | **30/30 = 1,00** (0,88 – 1) | **0,0** | d = 5…10: +14 · +37 · +25 · +13 · −3,8 · −6,1; d = 12–13: +1,2 · +0,9 |

Ortalama z_P (D3): P = 6: +2,1 · P = 7: +1,7 · P = 5: −1,4 · P = 9: −1,6 (SE 0,18). Uyumsuzluğun tek kaynağı biçimbilimdir; şifre yoktur.

**Onarım önerisi: gecikme alt sınırı D_MIN.** A_P yalnız d ≥ D_MIN olan katlardan kurulur, yerel taban da yalnız e ≥ D_MIN komşulardan alınır.
Gerekçe: şifre izi (Vigenère'de P'nin katlarında eşleşme fazlası, eşit aralıklı gömmede eksiği) **bütün katlarda aynıdır**. Küçük d'leri atmak bu izden yalnız
birkaç terim kaybettirir. Biçimbilim izi ise birkaç sözcük boyunda söner. Aynı R = 30 tekrarda, aynı vekillerle:

| Dil, ρ = 0 | d ≥ 1 (sürüm 0) | D_MIN = 12 | D_MIN = 21 |
|---|---|---|---|
| D2 | 0/30 · sıra 49,0 | 0/30 · 49,1 | 2/30 · 49,1 |
| D3 | 11/30 · 18,5 | 2/30 · 51,0 | 1/30 · 52,1 |
| D3b | 30/30 · 0,0 | 2/30 · 51,7 | 0/30 · 50,1 |

| Güç (α = 0,05, B = 99, R = 30) | d ≥ 1 | D_MIN = 12 | D_MIN = 21 |
|---|---|---|---|
| D1, S1 Vigenère (P = 7), ρ = %5 | 0,60 | 0,77 | 0,70 |
| D3, S1, ρ = %5 | 1,00 (geçersiz: yanlış alarm 0,37) | 1,00 | 1,00 |
| D2, S2 eşit aralık (atlama 20), ρ = %5 | 0,97 | 0,97 | 0,93 |
| D1, S2 (atlama 20), ρ = %5 | 0,37 | 0,37 | 0,23 |

D_MIN = 21'de S2 kaybının nedeni şu: atlama 20'nin ilk katı (d = 20) dışarıda kalıyor. Bu kayıp yalnız P < D_MIN ve katı az olan şemalarda olur.
Güç farkları R = 30'da SE ≈ 0,08–0,09 içindedir.

**Seçenek ve eğilim (yeni açık nokta önerisi; AÇIK-7, Seviye 2 ön-kayıt tanımı; T3'ün md. 78'de onaylanan tanımını değiştirdiği için şüphede Seviye 3):**
- (a) **D_MIN = 21.** Gerekçe yalnız yapısal: 5 × 4,17 (ortalama sözcük boyu, Aşama 0'da bilinen iki boy sabitinin oranı) ≈ 21. Yani yaklaşık beş sözcük.
  Gerçek Arapçada uyum, idâfe ve i'râb sonları D3b'den daha uzun erimli olabilir; D3b'de uyumsuzluk d = 12–13'te hâlâ ≈ 1 SS. Bu yüzden 12 yerine 21.
- (b) D_MIN = 12. Sentetikte güç kaybı yok, ama pay dar: D3b'de d = 12 hâlâ +1,2 SS ve bu değer D3 profilinden seçildi (çatal kaydı, Ek B).
- (c) d ≥ 1 kalır, ikinci bir null eklenir: sûre içi **sözcük karıştırma** vekili. Bu vekil sözcük içi yapıyı tam korur, harf dizinindeki periyodu bozar.
  Karar iki null'un ikisinde de p ≤ α olmasıdır (kesişim–birleşim testi, düzeltme gerekmez). Bu seçenek sentetikte sınanmadı; sözcükler arası komşuluk ve konu yapısı
  için kendi kalibrasyonu gerekir.

**Eğilimim (a).** Hangi seçenek seçilirse seçilsin, §8.2 kalibrasyon kapısına D3 ve D3b türü (kök-kalıp, uyum) sentetik diller eklenmeli (M7).
Aşama 0 güç tablosu yeni istatistiğe taşınamaz; §8.3 yeniden ölçümü D_MIN'li tanımla yapılmalı.

### M2 — Sûreler arası heterojenlik ve tek model (soru 2; AÇIK-6; denetçi D-11)

**Mekanizma (hesap).** Gözlenen akış, sûre başına farklı zincirlerin bir karışımıdır. Tek havuzlu modelin vekili ise ortalama zincirdir.
c_1 ve c_2'yi havuzlu üçlü sayımları (kabaca) eşler. Büyük d'de fark, sûreler arası harf sıklığı varyansına yakınsar: V_b = Σ_s w_s Σ_i (p_si − p̄_i)² > 0.
Fark d ≤ 2'de ≈ 0, karışım süresinden sonra ≈ V_b'dir. Yani **küçük d'de bir basamak**, ötesinde sabit bir düzey vardır.
Sabit düzeyi yerel taban siler. Basamak ise P = 2–5'in ilk katlarına yanlılık sokar. Etkinin büyüklüğü V_b / SS(A_P) ile ölçeklenir.

**Kanıt (sentetik).** D2 + parça başına harf sıklığı eğimi (γ = 0,3; harf başına göreli SS ≈ %30, güçlü heterojenlik), tek havuzlu Markov-2, B = 99, R = 30:
c_d uyumsuzluğu d = 1: 0,0 · d = 2: +3,6 · d ≥ 3: ≈ +8 SS (basamak tahmin edildiği gibi çıktı).
p ≤ 0,05: 2/30 (0,008 – 0,22). Ortalama sıra 38,9 (beklenen 49,5; −2,0 SE). Ortalama z_P'lerin hepsi \|·\| ≤ 0,6 (SE 0,18).
Okuma: yerel taban basamağın çoğunu siliyor. Hafif liberallik işareti var ama R = 30 ile kesin değil.

**Seçenekler.**
- (b) sûre başına model: kısa sûrelerde vekil gözleneni kopyalar. Şifre izi bu kopyalarda da yeniden üretilebilir, test körleşir. Kriptoloğun gerekçesine katılıyorum.
- Ara yol: boy tabakalı model (3 boy grubu, grup başına ≥ 100 bin harf). Yalnız gerekirse önerilir.

**Eğilim:** AÇIK-6 (a) tek model + D_MIN (M1). D_MIN basamağı da dışarıda bırakır. Kalibrasyon kapısına heterojen sentetik kol eklenir (γ ∈ {0,15; 0,3}).
§6'ya "bilinen sınır" cümlesi yazılır (D-11).

### M3 — T3 istatistiği, havuzlama ve kısa sûrelerin ağırlığı (soru 1)

1. **Ağırlık.** Havuzlu c_d'de sûre s'nin ağırlığı (n_s − d) / Σ(n_s − d), yani boyla orantılıdır. §4 tablosundaki yapısal oranlara göre:
   en uzun 7 sûre çiftlerin ≈ %33'ünü, en uzun 20 sûre ≈ %58'ini taşır. < 2000 harflik sûrelerin payı ≈ %14,5, < 200 harflik olanlarınki ≈ %0,5.
   Sonuç: yalnız kısa sûrelere yerleşmiş bir şema, havuzda en çok kendi harf payı kadar ρ üretir. Güç cümlesindeki ρ **bütün havuzun** oranıdır, sûre içi oran değildir.
2. **Güç cümlesinde tutarsızlık (D-1'e ek).** "%5 bitişik blok" = ≈ 16.100 harf. Bu, sûre içinde bitişik kalmak için yalnız en uzun birkaç sûreye sığar.
   Sentetikte blok parça sınırlarını aşar (kesimde birkaç çift kaybolur). Bu yüzden §8.4 / §8.5 "sûre içinde bitişik" yerine şunu demeli:
   "toplamı ≥ ≈ 16 bin harf olan, **aynı periyotlu** blok(lar)". Havuzlu c_d anahtardan ve evreden bağımsızdır: farklı sûrelerde farklı anahtarlar sorun değildir,
   ama farklı periyotlar sinyali seyreltir.
3. **d'ye bağlı bileşim kayması.** Ağırlıklar d ile değişir. Sûreler arası düzey farkı c_d'ye doğrusal bir eğim katar. Bu eğim yaklaşık
   (κ̄_ağırlıklı − κ̄_düz) · M / (N − M·d) ≈ 10⁻⁶ / gecikmedir (M = 104, N = 322.604, düzey farkı ~0,005 varsayımıyla).
   Bu, SS(c_d) ≈ 4·10⁻⁴'ün ≈ %1'i kadardır, ihmal edilebilir. İstenirse kesin onarım: sûre başına yalnız t ≤ n_s − DMAX başlangıçları kullanılır,
   böylece bileşim bütün d'lerde aynı olur (çiftlerin ≈ %3'ü kaybolur). Zorunlu değil.
4. **Eşik ≥ 101.** Havuzlamada tanımlılık için eşik gerekmez: her sûre d < n_s için katkı verir. ≥ 101 ile "hepsi" arasındaki fark harflerin ≈ %0,2'si, etkisi yok.
   Eğilim: ≥ 101 kalsın (zaten yazılı). Ama gerekçe "tanımlılık" değil "sadelik" olarak yazılsın.
5. **z ölçeklemesi.** Simetrik standartlaştırma (gözlenen + B vekil) sıra testinin değiştirilebilirliğini korur. P başına ölçekleme, katı az olan büyük P'lerin
   daha büyük varyansını dengeler. max\|z\|'nin null dağılımı vekillerden geldiği için P'ler arası korelasyon sorun değildir.
   **İki yönlü \|z\| gerekli:** S2'de yük harfleri katlarda eşleşmeyi 1/28'e düşürür (doğal Σp² daha büyük), yani A_P negatif çıkar. S1'de A_P pozitif çıkar.
6. **Kesinlik notu.** Vekiller gözlenenden kestirilmiş modelden üretilir (parametrik bootstrap). Gözlenen ile vekil tam değiştirilebilir değildir, test yalnız
   asimptotik olarak kesindir. Kalibrasyon bu yüzden ampirik ölçülmek zorunda (M7). §6'ya bir cümle olarak eklenmeli.

### M4 — p = (r+1)/(B+1), B ve Bonferroni (soru 3)

- p tanımı geçerli (Phipson–Smyth türü; sıfır p yok). Eşitliğin gözlenen aleyhine sayılması doğru. tol = 1e-9 makul.
- §7.2 tablosunu satır satır doğruladım: B ≥ 20m − 1 ve "r ≤" sütunları doğru (m = 1: r ≤ 49; m = 2: r ≤ 24; m = 9: r ≤ 4; m = 20 / B = 3999: r ≤ 9;
  m = 46 / B = 9999: r ≤ 9; m = 68: r ≤ 6). Öz-sınama örnekleri (m = 8) de doğru.
- **Kesir kuralı.** "20 · m · (r+1) ≤ B + 1" yalnız α = 1/20 ve eşit Bonferroni payı için yazılmış. AÇIK-2 (c) seçilirse kural genel biçimde yazılmalı:
  (r+1) · q ≤ (B+1), burada α_T3 = 1/q (0,025 için q = 40). Betikte `karar(r, B, m=2)` aynı sonucu verir, ama belgede "m = 2" test sayısı gibi okunur.
  "α ağırlığı" diye adlandırılmalı.
- B = 999, m ≤ 2 için yeter. Sonlu B'nin güç kaybı α = 0,025'te B = 999 ile ihmal edilebilir.
  §8.3'te B = 99 ile ölçülen güç **alt sınırdır** (α = 0,025'te r ≤ 1 gerekir, kayıp belirgin). D-6'daki cümle böyle yazılmalı.

### M5 — AÇIK-2: payda / α seçeneklerinin aile düzeyi yanlış alarmı (soru 4)

| Seçenek | T3 eşiği | Aile 3 programının aile düzeyi yanlış alarmı (Bonferroni / birleşim sınırı) | md. 58b / 71c / 71e ile tutarlılık |
|---|---|---|---|
| (a) payda 9 | 0,0056 | ≤ 0,05 | 71c / 71e ile tutarlı. Ama 9 mu 10 mu belirsiz (T4h / T4s), ve TUR3 §2.8 kuralı Aşama 2'yi betimlemeye çevirebilir (D-2). Erken tanım spekülatif. |
| (b) her aşama ayrı aile | 0,05 | Aşama 1, Aşama 2, ELS, Aşama 3 = 4 aile → ≤ 4 × 0,05 = **0,20** (bağımsızlıkta 1 − 0,95⁴ ≈ **0,185**) | 71c ("Ayrı aile: Aile 3") ve 71e ("Aile 3 içinde") sözlerini değiştirir (D-3). 58b'nin "sonra gelen kart" hükmü planlı testlere değil yeni kartlara bakar. |
| (c) α harcama 0,025 + 0,025 | 0,025 | ≤ 0,05 (ağırlıklı Bonferroni) | Tek aile, tek α. Payda sayısını şimdi bilmeyi gerektirmez. |

Yorum: "gizli mesaj programı" yüksek riskli bir iddia alanı. Program düzeyinde yaklaşık beşte bir yanlış alarm olasılığı (b) kabul edilemez.
**Eğilimim (c)**, şu iki koşulla:
- (i) Kalan 0,025'in **toplamı şimdi donar**.
- (ii) Bölüşümü T3 sonucuna bağlı olamaz. Birleşim sınırının kesin kalması için bölüşüm kuralı şimdi yazılır. Önerim: kalan 0,025 sonraki planlı testlere eşit bölünür
  (8 test → 0,003125). Bir sonraki ön-kayıt bunu yalnız küçültebilir. TUR3 §2.8 kuralı Aşama 2'yi betimlemeye çevirirse kullanılmayan α geri dönmez (geçerli, tutucu).
Bu, D-2'deki sayım sorununu da ortadan kaldırır. (a)'yı ikinci tercih görürüm.

### M6 — Güç eşiği (§8.1) (soru 5)

- 0,80'in kökeni sonradan konmuş bir değerdir (D-8). Ama §8.3 ölçümünden önce donduğu için §8.3'e göre "önceden" sayılır. Kabul edilebilir, etiketle.
- **Nokta kuralı ile alt sınır kuralı.** R = 200'de nokta ≥ 0,80 kuralı: gerçek güç 0,75 ise "dışlar" deme olasılığı 0,06, 0,78 ise 0,28.
  "Null sonuç bunu dışlar" güçlü bir cümledir. Önerim: tek yönlü %95 Clopper–Pearson alt sınırı ≥ 0,80, yani R = 200'de ≥ 170/200 başarı.
  Aşama 0'da 1,00 olan hücrelerde bu kural hiçbir şey değiştirmez. Yalnız sınır hücrelerini "bilgisiz"e iter.
- Tutarsızlık: §8.1 "R ≥ 100 (MC ≤ 0,04)" diyor, §8.3 "R = 200" diyor. Tek değer yazılmalı: R = 200.
- Güç yeniden ölçümü M1 kararından **sonra**, son istatistikle (D_MIN dahil) yapılmalı.

### M7 — Kalibrasyon kapısı (§8.2) ve §8.3 planı (soru 5)

**Sorun 1 — kapı dişsiz.** "Yanlış alarm ≤ α/m + 2·MC hatası" kuralı. Betikteki MC hatası gözlenen orandan hesaplanıyor; bu kapıyı kendiliğinden gevşetir.
Null'daki SE ile ve tek yönlü binom üst %95 sayımıyla:

| R | α | Geçme sınırı (sayım) | Gerçek boyut 1,6α iken geçme olasılığı | Gerçek boyut 2α iken |
|---|---|---|---|---|
| 200 | 0,05 | ≤ 15 | 0,46 | 0,14 |
| 200 | 0,025 | ≤ 9 | 0,72 | 0,45 |
| 200 | 0,0056 | ≤ 3 | 0,89 | **0,81** |

Kuyruk sayımı küçük α'da iki kat şişmiş bir testi bile ayırt edemez.

**Sorun 2 — yanlış diller.** D1 ve D2, M1'deki riski taşımıyor.

**Öneri (önceden yazılır, V-1'in yerine):**
- Kapı dilleri: D1, D2, **D3, D3b** (kök-kalıp, uyum) ve **heterojen D2** (γ = 0,15 ve 0,3). Hepsi sentetik, Kur'an'dan eğitilmez.
- Her dilde R0 = 500 null tekrar, B = 99. Sıra testi B'den bağımsız düzgün olduğu için B = 99 yeter.
- Üç ölçüt, üçü de tutmalı:
  - (i) p ≤ α_T3 sayımı ≤ binom üst %95 (null SE ile).
  - (ii) **p dağılımının düzgünlüğü:** ortalama p ≥ 0,5 − 2,5 · 0,289 / √R0 (R0 = 500'de ≥ 0,468). Bu ölçüt küçük α'daki kuyruktan çok daha duyarlıdır.
    Bu karttaki D3 (ortalama sıra 18,5 / 99) açıkça düşer, heterojen kol (38,9 / 99) R0 = 500'de sınanır.
  - (iii) P başına ortalama z_P'nin \|·\| ≤ 4 / √R0 olması (yönlü yanlılık denetimi).
- Bir dilde düşerse tasarım donmaz, kullanıcıya dönülür (md. 72m emsali, zaten yazılı).
- Kapı yalnız sentetik dillere karşı kalibrasyon gösterir; Arapçaya karşı değil. Bu sınır §10'a yazılmalı.

**§8.3 süresi.** B = 999 × R = 200 ≈ 3 saat / hücre. ≈ 20 hücre ile 60 saat: makul değil. Ölçtüğüm hızla B = 99:
D2'de ≈ 6 sn / tekrar, D3'te ≈ 8 sn. Kapı 5 dil × 500 tekrar ≈ 5 saat. Güç: 3 dil (D1, D2, D3) × {S1, S2} × 4 oran × R = 200 ≈ 24 hücre × 25 dk ≈ 10 saat.
2 çekirdekte toplam ≈ 8 saat; arka plan koşusu olarak makul. Güç B = 99 ile alt sınır olarak raporlanır (M4).
S2'de "atlama 20 ve 50 ayrı" kolu betikte yok (B-4). Atlama orandan bağımsız bir parametre olarak eklenmeli.

### M8 — AÇIK-4 kolları K5–K7 ve çoklu test ailesi (soru 6)

- Kollar hükmü değiştirmiyorsa paydaya girmez. Ama yorum tablosunun 1. satırı ("nakarat ve fâsıla ile açıklanamayan periyodik bileşen") **olumlu bir iddiadır**.
  Bu iddia ana + K5 + K6 (+ K7) testlerinin **hepsi** p ≤ α iken kurulur. Bu bir kesişim–birleşim testidir ve α düzeyinde düzeltmesiz geçerlidir.
  Bu gerekçe ön-kayda yazılırsa kollar aileye girmeden kalabilir. **Eğilim: aileye girmez**, gerekçe yazılı.
- "Geçmedi" satırları reddetmeme demektir. "Uyumlu" kelimesi yerine "… çıkarılınca bileşen ayırt edilemedi" denmeli. Kolların gücü ana kolunkinden düşüktür
  (K5 veri atar, K6 null'u daraltır), bu yüzden "geçmedi" sonucu açıklama kanıtı değildir.
- **Tablo eksik ve çakışıyor:** K7 sütunu yok. (geçti, geçmedi, geçmedi) durumu hem 2. hem 4. satıra uyuyor. 2³ = 8 durumun tam tablosu yazılmalı, her durum tek bir cümleye gitmeli.
- **K5'te birleştirme sorunu:** nakarat ayeti çıkarılınca komşu ayetleri birleştirmek, sûre sınırında kaçınılan yapay birleşme noktasını yeniden üretir.
  Çıkarılan ayetin yeri **parça sınırı** sayılmalı (sûre kesme ilkesiyle aynı).
- **K6 yeni bir null'dur** (ayet boyu ve son 2 harf sabit, gövde Markov-2). Kalibrasyonu ölçülmedi. Ayetli sentetik dilde (ayet boyu + kafiye) M7 kapısından geçmeli.
  Yoksa 1. satırdaki iddia geçersiz bir null'a dayanır.
- Bütün kollar aynı D_MIN ile kurulur.
- M1'in sonucu: K5–K7 biçimbilimi ayırmaz. D_MIN seçilmezse ana kol biçimbilim yüzünden geçebilir, K5 / K6 da geçer. Bu durumda tablo
  "açıklanamayan periyodik bileşen" der ve **yanlış yorum** üretir. Bu yüzden M1, AÇIK-4'ten önce karara bağlanmalı.

### M9 — Markov derecesi (soru 2)

- Ölçmedim. Yapısal gerekçem şu: 3. derece c_3'ü (kabaca) eşler, ama D3b'deki uyumsuzluk d = 12'ye uzanıyor. Hiçbir makul derece bunu taşımaz.
  Derece yükseldikçe vekil metni kopyalamaya başlar (29⁴ hücre / ≈ 400 bin sembol), güç düşer.
- Markov-2 + D_MIN, yüksek dereceden daha ucuz ve daha temiz bir çözüm. **Eğilim: AÇIK-6 (a), Markov-2 kalır;** (c) Markov-3 seçilmesin.

### M10 — Belgede düzeltilmesi gereken küçük yerler (soru 7)

1. §6.1 (i) ve §16.2: "kalibre olan tek derece" iddiası R = 40, B = 19 tekrara dayanıyor; 0,075'in %95 aralığı ≈ 0,016 – 0,20. "Uyumlu (kesin değil)" denmeli.
2. §7.1 kesir kuralının α ağırlığı genellemesi (M4).
3. §9.4 "sûre çıkarılınca S'deki değişim": yeniden standartlaştırmanın (aynı vekillerle mi, yeni vekillerle mi) tanımı yazılmalı.
4. §6: parametrik bootstrap notu (M3.6). §4: ≥ 101 gerekçesi (M3.4).
5. AÇIK-6 üç ekseni (derece, havuz, B) tek kartta topluyor (D-9'a katılıyorum). B, AÇIK-2'den türetilmeli, ayrı soru olmamalı.
6. AÇIK-1 ve AÇIK-2 birleşsin (D-13'e katılıyorum).

## Açık noktalara eğilimlerim

| Açık nokta | Eğilim | Kısa gerekçe |
|---|---|---|
| AÇIK-1 birim | **(a) havuzlu tek test**, ≥ 101; sûre başına değerler betimleme | (b)'de her sûrede güç düşük, m = 46 olur. (c) kesme kararına aykırı. Havuz anahtar ve evreden bağımsız (M3). |
| AÇIK-2 payda / α | **(c) α harcama** (0,025; kalan 0,025 şimdi donar, bölüşüm kuralı şimdi yazılır); ikinci tercih (a) | (b) programda yanlış alarmı ≤ 0,20'ye çıkarır ve 71c / 71e ile çelişir (M5). |
| AÇIK-3 T4 | **(b) hiç hesaplanmasın** | Betimleme değeri Aşama 3 körlüğünü bozar, test değeri yok. Kriptoloğa katılıyorum. |
| AÇIK-4 kollar | **(a)**, şu koşullarla: tam 8 durumlu tablo, K5 kesme kuralı, K6 kalibrasyonu, kollar aileye girmez (kesişim–birleşim gerekçesi) | M8 |
| AÇIK-5 duyarlılık | **(a)** iskelet + dişli (dişli md. 83a gereği; D-5) | — |
| AÇIK-6 null | **(a)** Markov-2, tek model; **D_MIN ile birlikte**. B, AÇIK-2'den: (c) seçilirse B = 999. | M1, M2, M9 |
| **Yeni AÇIK-7** (önerim) | **D_MIN = 21** | M1. Seviye 2 tanım, şüphede Seviye 3. |
| V-1 | M7'deki genişletilmiş kapı ile değiştirilsin | M6, M7 |
| V-2 | onay | — |
| V-4 | sentetik boylar kalsın | Bu kartta da sentetik boylar kullanıldı. Etki ağırlıklarla sınırlı (M3). |

## Ek A — Sentetik denemeler (yalnız sentetik; Kur'an verisi okunmadı)

Betikler: `notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik/mt_sentetik.py` (null kalibrasyonu: d2, d3, d3b, het0.3) ve `mt_guc.py` (güç).
Çıktılar aynı dizinde (`*.json`, özet `ozet.json`). İki betik de `betikler/aile3_t3.py`'nin fonksiyonlarını (Parcalar, c_havuzlu, markov2, vekil_parca, p_sira)
ve `aile3_t14_guc.py`'nin üreteçlerini (D1, D2, gom, kes) içe aktarır. `veri/` altında hiçbir dosya açılmaz.
Tohum kökü `[20261208, 777, …]`, `PYTHONHASHSEED=0`, B = 99, R = 30.
Parça boyları `sentetik_boylar` (log-düzgün, 114 → eşik 101 sonrası 82–84 parça); her koşulda tek boy vektörü kullanıldı.
Betikler `/tmp/mt/` altında koşuldu. Depodaki kopyalarla tek fark çıktı yoludur (diff ile denetlendi).
`het0.3` koşusu D_MIN eklenmeden önceki sürümle yapıldı (aynı test fonksiyonu, D_MIN alanları yok).
D3 / D3b parametreleri benim elle seçimimdir; Arapçanın ölçülmüş bir modeli değildir. Nitel sonuç (Markov-2 şablon yapısını taşımaz) parametreye bağlı değildir,
büyüklük ise bağlıdır.

## Ek B — Çatal kaydı (dürüst)

1. D3 duman denemesi (R = 1, B = 9): c_d uyumsuzluğunu d = 3–10'da gördüm. **D_MIN fikri ve 12 / 21 değerleri bu profili gördükten sonra seçildi** ("aranırken bulundu").
   21'in gerekçesi (5 × 4,17) sonradan yazıldı. D3b, 12'nin yeterli olup olmadığını sınamak için sonradan kuruldu.
2. İlk D3 R = 30 koşusu 1 tekrardan sonra durduruldu ve D_MIN varyantlarını kaydedecek biçimde yeniden başlatıldı (aynı tohumlar). Ölçülen sonuçlar değişmedi.
3. Güç koşuları (4 hücre) D_MIN önerisinden sonra, yalnız güç kaybını görmek için koşuldu. Seçilen başka hücre yok.
4. Bu yüzden D_MIN'in değeri ön-kayda **önceden yazılmış bir sabit** olarak girmeli. §8.3 kapısı D3 / D3b'den **bağımsız yeni tohumlarla** ve en az bir yeni
   şablon dili varyantıyla (ör. farklı kalıp / önek dağılımı) yeniden ölçülmeli. Böylece D_MIN'in bu karttaki dillere uydurulmuş olmadığı sınanır.

## Ek C — Körlük beyanı (matematikçi)

Kur'an verisi okunmadı. Kur'an üzerinde hiçbir sıklık, otokorelasyon, Markov modeli ya da p hesaplanmadı. Kullanılan Kur'an kaynaklı bilgi yalnız şunlardır:
ön-kayıttaki yapısal sayılar (§4 eşik tablosu; toplam 322.604 harf; ortalama sözcük boyu 4,17) ve sentetik üreteçlerdeki iki boy sabiti.
Okunan belgeler: ön-kayıt, betikler, Aşama 0 raporu, KARARLAR maddeleri, denetçi raporu.
