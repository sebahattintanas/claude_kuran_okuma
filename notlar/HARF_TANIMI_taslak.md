# `harf` tanımı — ayrıntı kuralı taslağı (md. 89c)

metin_tarihci, 2026-12-08. Dayanak: KARARLAR md. 83, 83a, 86, 89 (özellikle 89b ve 89c); `notlar/URETIM_BETIKLERI_rapor.md` §2, §4, §5.1, §8 K-U2;
`betikler/uretim/harf_uret.py` (eski kural); `betikler/metin_taban.py` (girdi `tum_ayetler("ana")`, duyarlılık `"disli"`); donmuş `tablolar/aile3_donusum.json` (md. 79);
`notlar/AILE3_metin_tarihci_denetimi.md` (Medine künyesi ve ed-Dânî / Ebû Dâvûd atıfları, oradaki "doğrulanmadı" etiketleriyle).
Durum: **TASLAK, yorum + öneri katmanı.** Karar kullanıcınındır (tanım, Seviye 3). `veri/`, `tablolar/`, donmuş dosyalar değiştirilmedi; commit yok.
Etiket: ölçüm altyapısı; Kur'an metni hakkında bulgu değil.

**Kararın kendisi (md. 89c, kullanıcı: "(b) Yalnız gerçek harfler").** `harf` yalnız gerçek harfleri sayar: U+0621–063A, U+0641–064A, U+0671. Durak / sıla
işaretleri (U+06D6–06ED) ve tatvîl (U+0640) dışarıda. Eski tanım `harf_ham` adıyla kalır. Bu not yalnız kararın bıraktığı sınır vakalarını yazar.

**Körlük beyanı.** Bu not için koşulan betikler (oturum scratch dizini, depoya girmedi) yalnız şunları bastı: (1) metinde geçen kod noktası **tip kümesi** ve her tipin
mushaf sırasıyla ilk 1–2 adresi; (2) sınır vakası kod noktalarının **bağlam tipi kümeleri** (önceki / sonraki kod noktası), her bağlam tipi için ilk 1–2 adres ve sözcük;
(3) bir eşitlik denetimi (EVET / HAYIR, §3). Sıklık, ortalama, dağılım, n-gram basılmadı. Sınır durum: bir ara adımda kod noktası başına **bağlam tipi sayısı** göründü
(`uniq -c`); bu metin sıklığı değil, tip sayısıdır ve bu notta kullanılmadı. Not içindeki sözcük düzeyi harf sayıları (ör. "أُو۟لَٰٓئِكَ: 5 / 4") tanım örneğidir, ölçüm değildir.

## 1. Envanter: ana kol metninde geçen kod noktaları

Girdi `metin_taban.tum_ayetler("ana")` (md. 83 + 83a + 86). Dişli kolda tip kümesi aynı (ayrışma yalnız 12:39 / 12:41'de, tip eklemiyor).
Metinde **olmayan** ama tabloda bulunan iki tip: U+0622 آ ve U+06E7 ۧ (yalnız sağlamlık satırı). Açık tenvin kod noktaları (U+08F0–08F2) metinde **yok**;
tenvin türleri tenvin + ۭ / ۢ dizisiyle kodlanmış (§2, Kart B (vii)).
"md. 89c" sütunu: **H** = kararın taban kümesinde (sayılır), **D** = kararla dışarıda, **S** = karar açık bırakmış / bu notta kurala bağlanan sınır vakası.

| Kod noktası | Tip | Kategori | md. 89c | Örnek adres (ilk) | Not |
|---|---|---|---|---|---|
| U+0020 | boşluk | Zs | D | 1:1, 1:2 | sözcük sınırı |
| U+FEFF | BOM | Cf | D | 1:1 (yalnız) | kodlama artığı (md. 71d) |
| U+0621 ء | kürsüsüz hemze (satır üstü) | Lo | H → **S** (Kart C) | 2:4, 2:6 | rasm-2'de düşer |
| U+0623 أ, U+0625 إ, U+0624 ؤ, U+0626 ئ | kürsülü hemze | Lo | H → **S** (Kart C) | أ 1:7 · إ 1:5 · ؤ 2:3 · ئ 2:5 | |
| U+0627–063A, U+0641–0648, U+064A | temel harfler (ا ب … و ي) | Lo | H | 1:1, 1:2 (çoğu) | |
| U+0629 ة | tâ merbûta | Lo | H | 2:3, 2:4 | rasm-2'de ه'ye birleşir, sayı aynı |
| U+0649 ى | noktasız yâ (sonda ve ortada) | Lo | H | 2:2, 2:5 | ortada: فَسَوَّىٰهُنَّ 2:29 |
| U+0671 ٱ | vasl elifi | Lo | H (Kart A (v) teyit) | 1:1, 1:2 | sözcük başı ve içi (بِٱلْغَيْبِ 2:3) |
| U+0640 ـ | tatvîl | Lm | D | 2:31, 2:33 | ana kolda yalnız ـٔ taşıyıcısı (U+0640 ardından her yerde U+0654; 2:71 ٱلْـَٰٔنَ dahil: ـ ٔ َ ٰ) |
| U+064B–0652 | hareke, tenvin, şedde, sükûn | Mn | D (tenvin: Kart B (vii)) | 1:1, 2:2 | |
| U+0653 ٓ | medd | Mn | **S** (Kart B (vi)) | 1:7, 2:1 | elif / vâv / yâ, ٰ, ۥ ۦ üstünde ve mukattaa harflerinde |
| U+0654 ٔ | birleşen üst hemze | Mn | **S** (Kart C) | 2:31, 2:33 | yalnız iki bağlam: ـٔ ve ٰٔ (فَٱدَّٰرَْٰٔتُمْ 2:72) |
| U+0670 ٰ | hançerî elif | Mn | **S** (Kart B (iii)) | 1:1, 1:2 | harf üstünde; ىٰ (2:5), وٰ (2:3), ـٔ ardında (2:71) |
| U+06D6–06DB | vakıf işaretleri ۖ ۗ ۘ ۙ ۚ ۛ | Mn | D | ۖ 2:5 · ۗ 2:13 · ۘ 2:26 · ۙ 2:25 · ۚ 2:19 · ۛ 2:2 | |
| U+06DC ۜ | küçük üst sîn | Mn | D / **S** (Kart B (iv)) | 2:245, 7:69 (ص üstü) · 18:1, 36:52 (tek başına token: sekte) | iki işlev |
| U+06DE ۞, U+06E9 ۩ | hizb / secde işareti | So | D | ۞ 2:26 · ۩ 7:206 | harfsiz token |
| U+06DF ۟ | yuvarlak sıfır (okunmaz) | Mn | **S** (Kart A (ii)) | 2:5, 2:6 | ا، و، ى، ي üstünde |
| U+06E0 ۠ | dik dikdörtgen sıfır | Mn | **S** (Kart A (ii)) | 2:258, 3:81 | yalnız أَنَا۠ |
| U+06E2 ۢ | küçük üst mîm (iklâb) | Mn | D / **S** (Kart B (iv), (vii)) | 2:10, 2:17 | ن ve tenvin ardında |
| U+06E3 ۣ | küçük alt sîn | Mn | D / **S** (Kart B (iv)) | 52:37 (yalnız) | ٱلْمُصَۣيْطِرُونَ |
| U+06E5 ۥ, U+06E6 ۦ | küçük vâv / yâ | **Lm** | **S** (Kart B (iv)) | ۥ 2:17 · ۦ 2:22 | sıla ve asli harf; Mn değil, Lm |
| U+06E8 ۨ | küçük üst nûn | Mn | **S** (Kart B (iv)) | 21:88 (yalnız) | نُۨجِى |
| U+06EA ۪, U+06EB ۫, U+06EC ۬ | imâle / işmâm / teshîl | Mn | D | 11:41 · 12:11 · 41:44 (her biri yalnız) | okunuş işareti |
| U+06ED ۭ | küçük alt mîm | Mn | D / **S** (Kart B (vii)) | 2:2, 2:5 | **yalnız tenvin ardında** (bkz. §4.2) |

## 2. Sınır vakaları: üç kart

Her kartta temel soru aynıdır: `harf` **yazı (rasm) ölçüsü** mü, **telaffuz ölçüsü** mü? Rasm ölçüsü mushafta Osmânî iskelet olarak yazılmış harfi sayar
(Medine künyesi: hecâ ed-Dânî ve Ebû Dâvûd'a göre; küçük harfler "Osmânî yazıda bırakılmış harfleri" gösterir — künye ifadesi **doğrulanmadı**, bkz. AILE3 denetimi §1).
Telaffuz ölçüsü Hafs okuyuşunda seslendirilen harfi sayar. Telaffuz bağlama göre değişir (vasl / vakf, ibtidâ), bu yüzden bir telaffuz sayımı ya vasl okuyuşunu
sabit almalı ya da tam bir okunuş modeli kurmalıdır. Projede okunuşa dayalı aile zaten var (ritim_kod, mora, med_yuku_waqf).
Kartlar birbirinden bağımsız sorulabilir. Ama üçünde de (a) seçilirse `harf` donmuş rasm-2 harf sayısına **birebir** eşit olur (§3, EVET).
Meal satırları metin tarihçinin çalışma karşılığıdır, onaylı meal değildir. 106:1–2 `calisma_meali.json`'dan (taslak).

Seçimden bağımsız, sabit kurallar (karta konmadı; itiraz edilirse karta çıkar):
- Vakıf işaretleri ۖ ۗ ۘ ۙ ۚ ۛ, sekte ۜ (tek başına token), ۞, ۩, ۪ ۫ ۬, U+FEFF, tatvîl: 0 (md. 89c).
- Hareke, şedde, sükûn: 0. Şeddeli harf 1 sayılır (yazıda tek harf; telaffuzda iki ses olsa da, harf sayımı için şedde açılmaz).
- Mukattaa harfleri (الٓمٓ 2:1, كٓهيعٓصٓ 19:1): yazılı harf sayısı (الٓمٓ = 3). Harf adlarıyla okunuşları (elif lâm mîm) harf sayımına girmez; ٓ 0.
- ص üstünde / altında sîn (وَيَبْصُۜطُ 2:245, بَصْۜطَةًۭ 7:69, ٱلْمُصَۣيْطِرُونَ 52:37) ve iklâb mîmi (مِنۢ 2:27): **yer değiştirme**, ekleme değil.
  Harf sayısı iki ölçüde de değişmez. Harfin kimliği (ebced, bits) yazılı harftir: ص (90), ن (50).

### Kart A — Yazılıp okunmayan harfler: ۟ / ۠ işaretli harfler, (v) ٱ
**Vakalar.** (ii) ۟ (U+06DF) işaretli harfler: ا (كَفَرُوا۟ 2:6 elif-i fârika; مِا۟ئَةَ 2:259; لَأَا۟ذْبَحَنَّهُۥٓ 27:21; لِشَا۟ىْءٍ 18:23),
و (أُو۟لَٰٓئِكَ 2:5; سَأُو۟رِيكُمْ 7:145), ى / ي (نَّبَإِى۟ 6:34; أَفَإِي۟ن 3:144; بِأَيْي۟دٍۢ 51:47). ۠ (U+06E0) yalnız أَنَا۠ (2:258, 3:81): vaslda okunmaz, vakfta okunur.
(v) ٱ: vaslda okunmaz, ibtidâda hemzeyle okunur; md. 89c kümesinde zaten var, burada yalnız teyit edilir.
Örnek 2:5: أُو۟لَٰٓئِكَ عَلَىٰ هُدًۭى مِّن رَّبِّهِمْ ۖ وَأُو۟لَٰٓئِكَ هُمُ ٱلْمُفْلِحُونَ
"İşte onlar Rablerinden gelen bir hidayet üzeredir; kurtuluşa erenler de onlardır."
Sözcük örneği: أُو۟لَٰٓئِكَ — yazılı harfler أ و ل ئ ك.
- **(a) Rasm ölçüsü:** ۟ / ۠ işaretli harf **1** sayılır, işaret 0. ٱ 1. → أُو۟لَٰٓئِكَ = 5.
- **(b) Telaffuz ölçüsü (vasl):** ۟ işaretli harf **0**; ۠ işaretli elif 0 (vasl esas); ٱ sözcük içinde 0, ayet başında 1. → أُو۟لَٰٓئِكَ = 4 (hançerî elif Kart B'ye bağlı).
- **(c) İki kol:** (a) ana tanım; (b) "okunan harf" duyarlılık kolu.

**Eğilim: (a).** ۟'nın anlamı Medine künyesinde "yazılı ama okunmayan harf"tir: harf yazıda vardır. ebced (ebced_uret) bu harflere zaten değer veriyor.
(b) ٱ için md. 89c'nin açık sözüyle (U+0671 kümede) çelişir, vasl / ibtidâ ayrımı da bağlam kuralı ister.
**Sade: bu seçim neyi değiştirir?** "كَفَرُوا۟ sözcüğünün sonundaki okunmayan elif bir harf mi?" (a)'da evet: sayı mushafta yazılı olanı izler. (b)'de hayır: sayı
okunuşu izler. `bits` / `sesli` / `fHz` bu elifleri (a)'da sesli harf (0) olarak taşır, (b)'de taşımaz.

### Kart B — Okunup yazılmayan harfler: (iii) hançerî elif, (iv) küçük harfler, (vi) medd, (vii) tenvin
**Vakalar.**
- (iii) ٰ (U+0670) hançerî elif: harf üstünde (ٱلرَّحْمَٰنِ 1:1); ى üstünde (عَلَىٰ 2:5); و üstünde (ٱلصَّلَوٰةَ 2:3); ـٔ ardında (ٱلْـَٰٔنَ 2:71: ـ ٔ َ ٰ). Unicode adı "LETTER" ama kategorisi Mn.
- (iv) ۥ / ۦ (U+06E5 / 06E6, kategori Lm) iki işlevle geçiyor. **Sıla** (zamir uzatması): لَهُۥ 21:88, بِهِۦ 2:22; vaslda okunur, vakfta okunmaz.
  **Asli harf, rasmda yazılmamış:** دَاوُۥدَ 4:163, إِبْرَٰهِۦمَ 2:124 (yalnız Bakara), ٱلنَّبِيِّۦنَ 2:61, إِۦلَٰفِهِمْ 106:2, يَلْوُۥنَ 3:78, ٱلْمَوْءُۥدَةُ 81:8, يُحْىِۦ 2:258.
  ۨ (U+06E8) küçük nûn: yalnız نُۨجِى 21:88 (rasm نجى, okunuş نُنْجِي). U+06E7 ۧ metinde yok. ۜ ۣ ۢ ise yer değiştirme (yukarıdaki sabit kural).
- (vi) ٓ (U+0653) medd: uzatma işareti; harf değil, süre (mora). İki ölçüde de 0 öneriliyor.
- (vii) Tenvin: ً ٌ ٍ yalın (izhâr: سَوَآءٌ عَلَيْهِمْ 2:6); + ۭ (idğâm / ihfâ, mütetâbi' tenvin: غِشَٰوَةٌۭ وَلَهُمْ 2:7, هُدًۭى 2:2); + ۢ (iklâb: أَلِيمٌۢ بِمَا 2:10).
  Tenvinin nûnu yazılmaz, okunur. Fethatân ardındaki ıvaz elifi (أَرْبَابًا 3:80) yazılıdır, vaslda okunmaz.
Örnek 106:1–2: لِإِيلَٰفِ قُرَيْشٍ ‎· إِۦلَٰفِهِمْ رِحْلَةَ ٱلشِّتَآءِ وَٱلصَّيْفِ
"Kureyş'in ülfeti için, kış ve yaz yolculuğundaki ülfetleri için,"
Aynı sözcük iki ayette aynı okunur, ama 106:1'de yâ yazılı (إيلٰف), 106:2'de yazılmamış (إۦلٰف).
- **(a) Rasm ölçüsü:** ٰ, ۥ, ۦ, ۨ, ٓ, tenvin ve tenvin işaretleri **0**; ıvaz elifi 1. → إِيلَٰف = 4, إِۦلَٰف = 3.
- **(b) Telaffuz ölçüsü (vasl):** ٰ 1 (ٰ bir ى / و üstündeyse o harf düşer, toplam 1 kalır); ۥ ۦ ۨ 1 (sıla dahil, vasl esas); ٓ 0; tenvin 1 (nûn), ıvaz elifi 0.
  → إِيلَٰف = 5, إِۦلَٰف = 5.
- **(c) Ara kol:** rasm tabanı + yalnız **asli** küçük harfler (ۥ ۦ ۨ, sıla değil) ve ٰ 1. Asli / sıla ayrımı için ayrı bir sınıflama tablosu gerekir (morph ya da elle), bu da yeni bir girdi demektir.

**Eğilim: (a).** (b) tek başına tutarlı bir telaffuz sayımı vermiyor: aynı anda ۟'lı harfler (Kart A), ıvaz elifi, vasl elifi ve vakf da düzenlenmeli. Bu, ritim ailesinin zaten
yaptığı işi ikinci kez ve daha kaba yapmak olur. ebced bu işaretlere zaten 0 veriyor. 106:1–2 örneği ölçünün neyi ölçtüğünü açık gösteriyor: (a) mushafın yazısını ölçer.
**Sade: bu seçim neyi değiştirir?** "ٱلرَّحْمَٰنِ'deki küçük elif bir harf mi?" (a)'da hayır, çünkü mushafta yazılı değil, üstte işaret olarak duruyor. (b)'de evet, çünkü okunuyor.
Hançerî elif metinde çok yaygın olduğu için bu kart harf sayılarını üç kartın en çoğunu etkileyen kartıdır (yön yalnız tanımdan çıkıyor; sayım yapılmadı).

### Kart C — Hemze: (i) ء, ـٔ, ٰٔ ve kürsülü hemze (أ إ ؤ ئ)
**Vakalar.** Medine dabtı kürsüsüz hemzeyi iki biçimde yazar. Önceki harf bağlanmıyorsa satıra ء olarak yazılır (ءَادَمَ 2:31, سَوَآءٌ 2:6, ٱلْقُرْءَانُ 2:185).
Bağlanıyorsa tatvîl üstünde ـٔ olarak yazılır (أَنۢبِـُٔونِى 2:31, يَسْـَٔلُونَكَ 8:1). Bir yerde hançerî elif üstünde: فَٱدَّٰرَْٰٔتُمْ 2:72.
İkisi de rasmda harf değildir: Osmânî rasm hemzeyi ya kürsüsüyle yazar ya hiç yazmaz (ed-Dânî, *el-Mukni'*, hemze bâbı; Ebû Dâvûd aynı yönde; bâb / sayfa **doğrulanmadı**, AILE3 denetimi §2).
Kürsülü hemzede (أ إ ؤ ئ) yazılı olan kürsüdür (ا و ي); hemze işareti kürsüyle tek kod noktasıdır.
**Sorun:** md. 89c kümesi harfiyen uygulanırsa ء 1 sayılır, ama ـٔ **0** sayılır (U+0640 dışarıda, U+0654 kümede değil). Aynı tür hemze, yalnız önceki harfin bağlanıp
bağlanmamasına göre farklı sayılır: ءَادَمَ'de hemze sayılır, أَنۢبِـُٔونِى'de sayılmaz. Bu, kuralın kodlamaya bağlı bir açığıdır ve bu yüzden karara bağlanmalıdır.
Örnek 2:31: وَعَلَّمَ ءَادَمَ ٱلْأَسْمَآءَ كُلَّهَا ثُمَّ عَرَضَهُمْ عَلَى ٱلْمَلَٰٓئِكَةِ فَقَالَ أَنۢبِـُٔونِى بِأَسْمَآءِ هَٰٓؤُلَآءِ إِن كُنتُمْ صَٰدِقِينَ
"Ve Âdem'e isimlerin hepsini öğretti; sonra onları meleklere gösterip 'Doğru söylüyorsanız bana bunların isimlerini bildirin' dedi."
- **(a) Rasm ölçüsü:** kürsülü hemze 1 (kürsü); ء, ـٔ, ٰٔ **0**. → ءَادَمَ = 3, أَنۢبِـُٔونِى = 6, ٱلْأَسْمَآءَ = 6.
- **(b) Fonem ölçüsü:** her hemze 1: ء 1, ـٔ 1 (U+0654 ـ ardında), ٰٔ 1, kürsülü 1 (kürsü ayrıca sayılmaz). → ءَادَمَ = 4, أَنۢبِـُٔونِى = 7, ٱلْأَسْمَآءَ = 7.
- **(c) md. 89c kümesi harfiyen:** ء 1, ـٔ 0, ٰٔ 0, kürsülü 1. → ءَادَمَ = 4, أَنۢبِـُٔونِى = 6. Önerilmez: aynı hemze bağlama göre farklı sayılıyor.

**Eğilim: (a)**, Kart A ve B'de (a) seçildiyse. O zaman üç kart birlikte saf bir rasm sayımı verir ve rasm-2 ile birebir eşleşir (§3). ebced zaten ء'ya 0, kürsülü hemzeye
kürsünün değerini veriyor (ؤ 6, ئ 10), yani aynı ilkeyi izliyor. Kart B'de (b) seçilirse burada da (b) tutarlı olur.
**Sade: bu seçim neyi değiştirir?** "Âdem (ءَادَمَ) kaç harf?" (a)'da 3: mushafın iskeletinde elif, dâl, mîm vardır; baştaki hemze sonradan eklenmiş bir okunuş işaretidir.
(b)'de 4: hemze bir ses olarak sayılır. (c)'de de 4, ama "yes'elûneke" (يَسْـَٔلُونَكَ) içindeki aynı hemze sayılmaz. Hemze kökleri (ör. سأل, قرأ) içeren sözcüklerin harf sayıları bu karta bağlıdır.

## 3. Eski rasm-2 (Aile 3, donmuş `aile3_donusum.json`) ile ilişki

Denetim (scratch betiği, yalnız EVET / HAYIR): her ayet için, ana ve dişli kolda, "U+0622–063A ∪ U+0641–064A ∪ U+0671" sayısı, yani Kart A (a) + Kart B (a) + Kart C (a),
`len("".join(aile3_taban.rasm2_tokenlar(metin)))` değerine **eşit: EVET (ana), EVET (dişli)**. md. 89c kümesi harfiyen (U+0621 dahil) aynı denetimde **HAYIR**; ilk farklar 2:4, 2:6.
Fark yalnız satır üstü ء'dan geliyor. Rasm-2 birleştirmeleri (أ إ ٱ → ا, ة → ه, ى → ي) harf **sayısını** değiştirmez, yalnız harf **kimliğini** değiştirir.
37:130'un iki token olması da sayıyı etkilemez. Eşitlik yalnız sayı içindir. `bits` ve `ebced` yazılı harfin kimliğine bakar (ة 400, ه 5); bu kimliği rasm-2 değil, metindeki harf verir.
**Öneri:** üç kartta da (a) seçilirse ayrı bir "yazılı harf" tanımı kurulmasın. `harf` := rasm-2 harf sayısı olarak tanımlansın ve md. 83 ana kol metni üzerinde donmuş `aile3_taban.rasm2_tokenlar`
ile hesaplansın (donmuş tablo yalnız okunur, değişmez; md. 79). Ayrıca üretim betiği kod noktası kümesiyle bağımsız ikinci bir hesap yapsın ve iki sayının ayet ayet eşit
olduğunu (EVET / HAYIR) denetlesin. Böylece Aile 3 ile harf ailesi aynı metin tanımına bağlanır: bir harfin "yazılı" olup olmadığı tek bir donmuş tabloda karara bağlanmış olur,
iki tanımın ileride sessizce ayrışması önlenir. Kartlardan biri (b) ya da (c) seçilirse `harf` artık rasm ölçüsü değildir. O zaman alan adı bunu söylemeli (ör. `harf_okunan`),
rasm-2 harf sayısı da ana kol olarak yanında tutulmalı. Aksi hâlde "harf" adı iki farklı ölçüyü taşır.
`harf_ham` (eski kural, `harf_sayilan_kodnoktalari.json`'daki 21 kod noktasıyla) bu ilişkinin dışındadır; yalnız Okuma 1 ve kardeş proje karşılaştırması için kalır.

## 4. Yan gözlemler ("aranırken bulundu"; veri / araç hakkında)
1. **Alt sınıflar Lm.** ۥ ۦ (U+06E5 / 06E6) ve ـ (U+0640) Unicode'da Lm (harf değiştirici), öteki işaretler Mn. "Kategori L* olan her şey harftir" gibi bir kısa yol
   bu üçünü harf sayar. Üretim betiği kümeyi açık kod noktası listesiyle tanımlamalı, kategoriye dayanmamalı.
2. **ۭ (U+06ED) gerekçesi.** Donmuş `aile3_donusum.json` gerekçesi U+06ED için "küçük alt mim: iklâb" diyor. Bu metinde ۭ **yalnız tenvin ardında** geçiyor ve
   idğâm / ihfâ tenvinini (mütetâbi' tenvin) gösteriyor (2:7 غِشَٰوَةٌۭ وَلَهُمْ: vâv'a idğâm). İklâb işareti ise ۢ (U+06E2). Kodlama açıklaması Tanzil belgesine karşı
   **doğrulanmadı** (bağlamdan çıkarım). Tablonun çıktısı değişmez (iki işaret de "at"). Donmuş dosyaya dokunulmaz; düzeltme gerekirse ayrı belge düzeltmesi olarak önerilir (Seviye 1 adayı).
3. **U+FEFF 1:1'de ana kolda duruyor.** Harf sayımına girmez (her seçenekte), ama kod noktası sayan başka bir ölçü yazılırsa ayrıca dışlanmalı.

## 5. Sonraki adım (yönetici için)
Üç kart kullanıcıya gider (kota: 3). Kararlar gelince üretim betiği (K-U1 katmanı, md. 89b) yazılır; ön-kayıt değil, tanım uygulamasıdır. Denetçi denetimi gerekir.
Etkilenen alanlar: harf, bits, sesli, fHz, p0110, ebced, mod19, harf_top, satir_*, fHz_ort. Kart C (a) ebced / mod19'u değiştirmez (ء zaten 0). Kart A (b) ebced'i değiştirir.
