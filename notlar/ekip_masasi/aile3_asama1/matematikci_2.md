# Matematikçi kartı 2 — Aile 3 Aşama 1 ön-kayıt sürüm 1 kısa incelemesi

Matematikçi, 2026-12-08, Mercek Oturum 22. İncelenen: `notlar/ONKAYIT_aile3_asama1.md` sürüm 1 (b6bafff9; günlük, §5.1, §6, §7.2, §8.1–8.4, §15, §17),
`betikler/aile3_t3.py` sürüm 1 (fonksiyon listesi), kendi `matematikci_1.md` kartım ve `matematikci_1_sentetik/mt_sentetik.py` (D3 / D3b parametreleri).
**Kur'an verisi üzerinde hiçbir hesap yapılmadı. Hiçbir sentetik T3 koşusu da yapılmadı** (özellikle D3c koşulmadı; kapıdan önce D3c sonucu görülürse Ek B.4'ün amacı bozulur).
Bu karttaki sayılar yalnız binom / normal dağılım aritmetiği ve ön-kayıtta yazılı parametrelerden çıkan beklenen sözcük boylarıdır. Bulgu değildir; öneridir. Karar kullanıcınındır.

## Özet
1. **Fark (ii), %95 → %99: kabul.** 7 koşulda yalnız şansla en az bir düşme %95 ile ≈ %30, %99 ile ≈ %7 (hesap aşağıda). Ama **bir düzeltme gerekli (N1):**
   (a) seçeneğinde B = 99'da ulaşılabilen gerçek boyut 0,025 değil **0,02**'dir (r ≤ 1). Sınır 0,02'den hesaplanmalı: **≤ 18** (belgedeki ≤ 21 değil).
2. **Fark (i), D3c: kabul. Ek B.4 şartımı karşılıyor**, beklenen yönde daha zorlayıcı (sözcük daha uzun, uyum daha sık). Üç uygulama belirsizliği yazılmalı (N2). Bilinen sınır: kalıp envanteri aynı, yalnız ağırlıklar farklı.
3. **AÇIK-9: eğilim (b)**, bir koşulla: K1 (iskelet) etiketi tetikleyecekse null'unun kalibrasyonu kapıda gösterilmeli (N4).
4. **AÇIK-7 kartı bulgumu doğru yansıtıyor.** Tek düzeltme: "Sade" cümledeki "çok sık aralıklı gizlemeler" ifadesi yanlış. Bedel bütün P ≤ 20'ye yayılır (N3).
5. **§17'de benim görüşüm olarak yazılanlar doğru** (seçenek harfleri sürüm 1'de yeniden adlandırılmış, eşleme doğru). İki küçük not ve Kart 3, 5, 9 için görüşüm N5'te.

---

## N1 — Ölçüt (i): %99 ve ulaşılabilen boyut

**%95 → %99 gerekçesinin hesabı (R0 = 500).**

| α (ayrık sınır) | %95 sınır · şansla aşma | %99 sınır · şansla aşma | %99'da gerçek boyut 2α iken geçme |
|---|---|---|---|
| 0,025 | ≤ 18 · 0,050 | ≤ 21 · 0,0086 | 0,24 |
| 0,05 | ≤ 33 · 0,045 | ≤ 37 · 0,0077 | 0,027 |
| 0,00556 | ≤ 6 · 0,023 | ≤ 7 · 0,0076 | 0,80 |

- 7 koşul, ölçüt (i) tek başına: %95 ile 1 − 0,95⁷ = 0,302; %99 ile 1 − 0,99⁷ = 0,068. Belgedeki ≈ %30 → ≈ %6 doğru (ayrık sınırlarla gerçek değerler biraz daha küçük).
- Kapı düşerse bedel yalnız zaman ve kullanıcıya dönüştür (yanlış hüküm değildir). Asıl duyarlı ölçüt (ii) olduğu için %99'un güç kaybı kabul edilebilir. **Kabul ediyorum.**

**Düzeltme gerekli — ulaşılabilen boyut.** p = (r + 1)/(B + 1) ayrıktır. Null altında P(p ≤ α_T3) = (r_maks + 1)/(B + 1), yani α_T3'ün kendisi değildir:
- (a) q = 40, B = 99 → r ≤ 1 → gerçek boyut **0,02** (§8.1 bunu zaten söylüyor: "p ≤ 0,02 < 0,025").
- (b) q = 180, B = 999 → r ≤ 4 → gerçek boyut **0,005**.
- (c) q = 20, B = 99 → r ≤ 4 → gerçek boyut 0,05.

Belgedeki sınırlar nominal α'dan hesaplanmış. (a)'da bunun etkisi büyük:

| (a), R0 = 500 | Sınır | Doğru kalibre testte şansla aşma | Boyutu iki katı (0,04) olan test geçer |
|---|---|---|---|
| Belgedeki (Bin(500; 0,025), %99) | ≤ 21 | 0,0006 | **0,645** |
| Önerim (Bin(500; 0,02), %99) | **≤ 18** | 0,0066 | 0,378 |

(b)'de sınır değişmez: Bin(500; 0,005) %99 = 7, belgedekiyle aynı (şansla aşma 0,004). (c)'de 0,05 = gerçek boyut, ≤ 37 doğru.
**Öneri:** §8.2 (i) şöyle yazılsın: "p ≤ α_T3 sayımı ≤ binom(R0, α*) %99 üst sayımı; α* = (r_maks + 1)/(B_kapı + 1) ulaşılabilen boyut: (a) 0,02 → ≤ 18 · (b) 0,005 → ≤ 7 · (c) 0,05 → ≤ 37."
Ölçütü sıkılaştırır, gevşetmez. Sonuç görülmeden yapılan bir sürüm farkıdır, sapma değildir.

**Ölçüt (ii) ve toplam oranı (küçük düzeltme).** B = 99'da null altında ortalama p = (B + 2)/(2(B + 1)) = **0,505**, 0,5 değil; SS 0,2887.
Eşik 0,468, −2,87 SE'ye denk gelir. Koşul başına şansla düşme **≈ %0,2**, belgedeki ≈ %0,6 değil. Eşiği değiştirmeyi önermiyorum (0,468 kalsın). Yalnız cümle düzeltilsin.
Ölçüt (iii): P başına 4 SE (iki yönlü 6,3·10⁻⁵) × 24 P ≈ %0,15 / koşul (birleşim sınırı).
Üç ölçüt birlikte, doğru kalibre bir testte koşul başına ≈ %1,0 (sınır 18 ile). **7 koşulda ≈ %7, 8 koşulda ≈ %8.** Belgedeki "≈ %10 (kabaca)" tutucu bir üst değer; "≈ %7" yazılabilir.

## N2 — D3c ve Ek B.4 şartı

Ek B.4 şartım şuydu: "D3 / D3b'den bağımsız yeni tohumlarla ve en az bir yeni şablon dili varyantıyla (ör. farklı kalıp / önek dağılımı)". D3c bunu karşılıyor:
- **Sonuç görülmeden yazıldı.** Depoda D3c koşusu yok (`betikler/`, `ciktilar/` araması). Ben de koşmadım.
- **Kalıp / önek / sonek dağılımları farklı.** Toplamlar 1,00 (denetledim). Ters kalıp ağırlıkları: `A12A3` 0,25, `12A3` 0,12, `T12Y3` 0,10, `1A2Y3` 0,08, … `123` 0,05.
- **Yön doğru (zorlayıcı).** Yazılı parametrelerden beklenen içerik sözcüğü boyu: D3 5,51 harf (kalıp 3,93 + önek 0,89 + sonek 0,69), D3c **6,34** harf (4,41 + 1,06 + 0,87).
  Ayrıca uyum olasılığı 0,35 yerine 0,5, işlev sözcüğü oranı 0,30 yerine 0,25. Biçimbilim izinin erimi D3c'de daha uzun olmalı.
  Yani D3c, D_MIN = 21'i D3 / D3b'den **daha zor** sınar. D_MIN bu dile uydurulmuş olamaz.

**Bilinen sınır (yazılsın):** 13 kalıbın biçimleri aynı, değişen yalnız ağırlıklar. Önek / sonek envanteri de aynı (D3c'de `BAL` yok). Bağımsızlık "dağılım" düzeyinde, "yapı" düzeyinde değil.
Ek B.4'ün lafzını karşılıyor. Yeni bir kalıp envanteri (ör. 4 harfli kökler) daha güçlü bir sınama olurdu, ama kapıya 8. koşul eklemeyi **zorunlu görmüyorum**.

**Uygulama belirsizlikleri (sürüm 2'de betiğe geçmeden yazılmalı; yoksa uygulayıcı serbestliği çatal olur):**
1. **Dil örneği tohumu.** `mt_sentetik.d3_metinler` dil örneğini (kök harf olasılıkları `kp`, kök tablosu, 40 işlev sözcüğü) sabit `rng(3, 0)` ile kurar, yani kök 777'den.
   Kapıda D3, D3b ve D3c'nin **dil örneği de** kök 94'ten kurulmalı. Örnek: `default_rng([20261208, 94, dil, 0])`. Yalnız metin tohumunu değiştirmek, D3 / D3b'de aynı kök tablosunu yeniden kullanır.
2. **"Kök sayısı 2000":** kök tablosu ve Zipf ağırlığı (`(i + 2,7)⁻¹`) 2000 üzerinden kurulur. Öteki her şey (`kp` kuralı, işlev sözcükleri, `fw[0]`) D3 koduyla aynıdır.
3. **Uyum:** D3b kodu aynen (izleyen sözcük yalnız `AL` önekini ve aynı soneki alır; yeni kök, yeni kalıp), olasılık 0,5.

## N3 — AÇIK-7 kartı (Kart 1)

Sayılar kartımla birebir aynı: D3 2/30 · 1/30, D3b 2/30 · 0/30; D1 Vigenère %5 0,60 → 0,77 / 0,70; D1 atlama 20 0,37 → 0,37 / 0,23. Seçenekler, çatal notu (aynen) ve "Matematikçi: (a)" doğru.
Kart, 12'nin "en çok uydurulmuş değer" olduğunu söylüyor; bunun kriptoloğun gerekçesi olarak yazılması doğru. Benim kartımda ikisi de (12 ve 21) profil görüldükten sonra seçildi; çatal notu bunu zaten söylüyor.

**Düzeltilmesi gereken: Sade cümle.** "Bedeli: çok sık aralıklı gizlemeleri yakalama gücü biraz düşer" yanlış.
- D_MIN = 21 ile her P ≤ 20, ≤ 100'deki katlarının ≈ %20'sini kaybeder. P = 2: 50 → 40; P = 10: 10 → 8; P = 20: 5 → 4. P = 21–25 hiç kaybetmez.
- Kaybın ölçeği P'ye neredeyse bağlı değil. Ortalamanın gürültüsü ≈ √(1/0,8) kat artar, z_P ≈ %10 düşer. Bunun karşılığında biçimbilim gürültüsü de kalkar (S1'de güç arttı).
- Kayıp yalnız **sınırda kalan** hücrelerde görünür (düşük oran, az kat; sentetikte atlama 20, %5: 0,37 → 0,23).

Önerdiğim sade metin: "Bedeli: zaten zor yakalanan küçük gizlemelerde yakalama gücü biraz düşebilir (bir sentetik denemede 0,37'den 0,23'e)."

İki küçük not:
- (i) Örnek 33:35 aynı zamanda §9.1 madde 3'ün (liste) ve K7'nin örneği. Kart 6 ile karışmaması için Kart 1'e bir yarım cümle eklensin: "aynı ayet K7'de liste örneği olarak da geçer".
- (ii) §6.1 "D_MIN > 3 basamağı dışarıda bırakır": tam koşul D_MIN ≥ 3'tür (basamak d = 2 → 3 arasında). Seçeneklerin ikisi de (12 ve 21) bunu sağlar, etkisi yok.

## N4 — AÇIK-9 (kırılgan) eğilimi: (b), koşullu

- **Null altında etiket oranı.** "Desteklenmedi — kırılgan" olasılığı ≤ P(K1 p ≤ α_T3) + P(K2 geçer, ana geçmez). K2 ana akıştan yalnız 2 ayette ayrılır. Ana geçmezken K2'nin geçmesi pratikte yalnız eşiğin çok yakınında olur.
  Bu durumda etiket doğru bilgi verir ("sınırda"). Toplam ≈ α_T3'ün biraz üstü (≈ 0,02–0,03). Etiket hüküm değildir, paydaya girmez. Bu oran bir "uyarı" için kabul edilebilir.
- **K1'in bilgi değeri gerçek.** Noktasız iskelet, mushafın tarihî yazım düzeyidir. Bu düzeyde bir periyodik yapı ayrı bir hipotez sınıfıdır. Ana kol "yok" derken K1'in "var" demesi sessizce betimlemede kalmamalı.
  Bu, kriptoloğun gerekçesiyle aynı. (a) bu bilgiyi kaydın dışına iter.
- **Koşul:** K1 null'u (19 sembol, Markov-2) kapıda hiç sınanmadı. Tetikleyici olacaksa kalibrasyonu gösterilmeli. Öneri: kapıya bir koşul, **D3c'nin iskelet izdüşümü** eklenir.
  İzdüşüm, sentetik harf indislerine projenin 28 → 18 sınıf eşlemesinin yapısal tablosu uygulanarak yapılır; Kur'an metni okunmaz. Maliyet ≈ 1 saat. Toplamda 8 koşul olur, şansla düşme ≈ %8 (N1).
  Bu koşul kurulmazsa eğilimim **(a)** olur. Kalibrasyonu bilinmeyen bir null'a etiket bağlanmamalı.
- (c) pratikte (b) ile aynıdır (K2 ≈ ana). Ayrı bir seçenek olarak değeri düşük.

## N5 — §17'de görüşüm olarak yazılanlar

| Kart | Belgede | Doğru mu | Not |
|---|---|---|---|
| 1 AÇIK-7 | Matematikçi: (a) | doğru | N3 sade cümle |
| 2 AÇIK-1/2 | (a), ikinci tercih (b) (M5) | doğru (sürüm 1 harfleriyle: benim (c) α harcamam = yeni (a); benim (a) payda 9 = yeni (b)) | Bölüşüm kuralındaki "8 test" T4'ün Aşama 3'te tek mi çift mi (T4h / T4s) sayılacağına bağlı. Şimdi yazılmalı: çift ise 9 test → 0,025 / 9 ≈ 0,00278. Bu bilgi AÇIK-3 kararından bağımsız; T4 testi her durumda Aşama 3'te var. |
| 3 AÇIK-8 | "aynı yönde; M3.2" | doğru (kart, kartımdan sonra açıldı) | **Görüşüm: (a).** Aşama 0 tablosuyla çelişen cümle kayıtta kalmamalı. Köşeli yerler §8.3'ten §8.1 kuralıyla dolar. |
| 4 AÇIK-3 | (b) | doğru | — |
| 5 AÇIK-9 | "görüş yazmadı" | doğru (o zaman yoktu) | **Görüşüm: (b), N4 koşuluyla; koşul yoksa (a).** |
| 6 AÇIK-4 | (a) koşullarıyla | doğru | Koşullarım §9.2'ye eksiksiz işlenmiş (8 durumlu tablo, K5 kesme, K6 kapısı D3v, aileye girmeme). |
| 7 AÇIK-6 | (a) (M2, M9) | doğru | — |
| 8 AÇIK-5 | (a) (iskelet + dişli) | doğru | — |
| 9 V paketi | "farkları henüz görmedi" | artık güncellenmeli | **Görüşüm: iki fark kabul; ölçüt (i) sınırı ulaşılabilen boyuttan (N1: (a)'da ≤ 18), D3c uygulama notları (N2), ölçüt (ii) oranı ≈ %0,2 ve toplam ≈ %7 cümlesi.** Bu düzeltmelerle toplu onaya katılıyorum. |

Kart 9'a bir ek: kapı (i)–(iii) **seçilen D_MIN ile** koşulur. AÇIK-7'de (c) (ikinci null) seçilirse kapı tasarımı yeniden yazılmalıdır, çünkü iki null'un kesişim kuralı ayrıca kalibre edilir. Bu cümle §8.2'ye eklensin.

## M3.3'ün uygulanmaması
Kabul. Kendi kestirimim SS(c_d)'nin ≈ %1'iydi ve "zorunlu değil" demiştim. T14 birebirliğini korumak makul bir gerekçe. Kapının (iii) ölçütü (P başına yönlü yanlılık), gerçek dışı bir eğilimi zaten yakalardı.

## Körlük beyanı
Kur'an verisi okunmadı; Kur'an üzerinde hiçbir sıklık, otokorelasyon, Markov modeli ya da p hesaplanmadı. Hiçbir sentetik T3 / vekil koşusu yapılmadı.
Yapılan hesaplar: binom üst sayımları ve aşma / geçme olasılıkları (scipy); ayrık p'nin null ortalaması; ön-kayıttaki D3 / D3c parametrelerinden beklenen sözcük boyu; P başına kat sayımları.
