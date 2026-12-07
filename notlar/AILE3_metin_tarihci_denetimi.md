# Aile 3 dönüşüm tablosu — metin_tarihci denetimi (md. 77)

metin_tarihci, 2026-12-07. Konu: `tablolar/aile3_donusum_taslak.json` (taslak 1) için md. 77'de istenen dört açık nokta.
Dayanak: md. 71d (rasm-2 ana, iskelet duyarlılık), md. 77, md. 77a (konumlu 18 sınıf), md. 78, md. 53d; kriptolog tur 3 §3.1 madde 9.
**Bu belge bulgu değildir; betimleyici altyapı denetimidir.** Taslak dosyası ve `betikler/aile3_*` değiştirilmedi.

## §0 Özet hüküm

| # | Nokta | Hüküm | Değişiklik |
|---|---|---|---|
| 1 | ـٔ (tatvîl + üst hemze; يَسْـَٔلُونَ) | **Taslak doğru** (atılır; rasm-2'de harf yok; iskelette diş yok) | Yalnız gerekçe metni |
| 2 | Sözcük ortasında ى (ٱلتَّوْرَىٰةَ) | **Taslak doğru** (ى → ي; md. 77a ile ortada B, sonda Y) | Yalnız gerekçe metni; 12:39 baskı notu |
| 3 | 37:130 إِلْ يَاسِينَ | **Taslak doğru** (rasm biriminde 2 token; morph tabanlı ölçülerde 1 kelime) | `sozcuk_birimi_notu` genişletilir |
| 4 | ۦ ۥ ٰ (küçük ye, küçük vav, hançerî elif) | **Taslak doğru** (dabt işaretleri; rasmda yok, atılır) | Gerekçe metni; isteğe bağlı U+06E7 sağlamlık satırı |

Hiçbir nokta rasm-2 ya da iskelet **çıktısını** değiştirmeyi gerektirmiyor. Taslak 2 önerisi yalnız gerekçe / not metinleri ve bir sağlamlık satırıdır
(§5). Kullanıcı kararı: dondurma (Seviye 3) — tek kart, ـٔ için alternatif açıkça gösterilerek (§6).

## §1 Metin tabanı (dört noktanın ortak zemini)

- `veri/kuran_veri.json` meta: `kaynak: "alquran.cloud quran-uthmani"`, `tarih: 2026-05-11`. alquran.cloud'un `quran-uthmani` sürümü Tanzil Uthmani
  metninin türevidir (Tanzil sürüm numarası verilmemiş — **doğrulanmadı**). Rivayet: **Hafs 'an Âsım**. Ayet sayısı 6236 = Kûfe sayımı (Medine mushafının sayımı).
- Tanzil Uthmani metni **Medine mushafını (Kral Fehd Mushaf Basım Kompleksi, KFGQPC, Hafs)** Unicode ile kodlar. Medine mushafının künye notu
  ("التعريف بهذا المصحف"): hecâ (yazım) "الشيخين أبي عمرو الداني وأبي داود سليمان بن نجاح" kitaplarına göre, ihtilafta çoğunlukla Ebû Dâvûd tercih edilerek;
  dabt (işaretleme) et-Tenesî'nin *et-Tırâz fî şerhi Dabti'l-Harrâz*'ına göre, Endülüs / Mağrib işaretleri yerine Halîl b. Ahmed (Doğu) işaretleriyle.
  (İçerik genel olarak biliniyor; **künye metninin harfiyen ifadesi bu oturumda birinci elden açılmadı — doğrulanmadı**.)
- Bu yüzden `ar_saf` iki katman taşır: **rasm** (Osmânî iskelet: harfler) + **dabt** (hareke, hemze, küçük harfler, sıfırlar, vakıf). Aile 3 rasm-2 / iskelet
  dönüşümünün doğru olup olmadığı şu soruya iner: "bu kod noktası Medine mushafında rasmın mı, dabtın mı parçası?"
- Medine künyesinin dabt maddelerinden biri (bellekten, ifade **doğrulanmadı**): "تدل الحروف الصغيرة على أعيان الحروف المتروكة في خط المصاحف العثمانية
  مع وجوب النطق بها" — **küçük harfler, Osmânî mushaf yazısında bırakılmış (yazılmamış) ama okunması gereken harflerin kendisini gösterir**; örnekleri
  arasında ذَٰلِكَ (hançerî elif), دَاوُۥدَ (küçük vav), إِنَّ وَلِۦِّىَ ٱللَّهُ (küçük ye). Aynı künye: yuvarlak sıfır ۟ = yazılı ama okunmayan harf;
  dikdörtgen sıfır ۠ = vaslda okunmayan elif (ör. أَنَا۠); elif üstü sad başı = vasl hemzesi (Unicode'da ٱ).

## §2 Nokta 1 — ـٔ (tatvîl + üstte hemze)

**(i) Gerçek yazım.** يَسْأَلُونَ'deki hemze **sâkin bir harften sonra gelen harekeli orta hemzedir**. Osmânî rasmın hemze kuralı (ed-Dânî, *el-Mukni'*,
hemze bâbı; Ebû Dâvûd, *Muhtasaru't-Tebyîn li-Hicâi't-Tenzîl* aynı yönde): hemze, Hicaz'ın hemzeyi hafifletme (تخفيف الهمز) okunuşuna göre yazılır; sâkinden sonra
gelen harekeli hemze, hafifletmede harekesi önceki harfe aktarılıp düştüğü için **kürsüsüz (لا صورة لها) yazılır**: rasm **يسلون**, **مسولا**, **الافده**, **شيا**.
(Kural içeriği yerleşik; bâb adı ve sayfa **doğrulanmadı**.) Medine dabtı bu kürsüsüz hemzeyi, önceki harf bağlanmıyorsa satıra (ء: ٱلْقُرْءَان),
bağlanıyorsa iki harfi birleştiren **uzatma çizgisinin (مَطّة / kâşide) üstüne** koyar. Tanzil'in kodlaması bunu iki ayrı biçimle ayırır:
**ئ = rasmda diş (kürsü) var; ـٔ = rasmda kürsü yok, yalnız bağlantı çizgisi.**

**Veriyle iç tutarlılık (konum düzeyinde denetlendi, sayım yok):**
- ـٔ'nün önündeki harf tiplerinin hepsi iki yana bağlanan harfler (ب ت ج س ش ط ف ك ل م ن ه ي); hiçbir token ـٔ ile bitmiyor. Yani tatvîl her yerde gerçek bir
  bağlantı çizgisi; "kürsü yeri" değil.
- `ar_saf` aynı kökte rasm farkını bu iki kodla birebir izliyor: **سَيِّئَةً** (tekil; rasm سيئة, iki diş → ئ) / **سَيِّـَٔاتِكُمْ** (çoğul; rasm سياتكم, tek diş → ـٔ);
  **خَاطِئَةٍ** (96:16; ئ) / **خَطَـًٔا** (4:92; ـٔ). Bu, ed-Dânî'nin bildirdiği rasm ayrımının ta kendisi.
- Örnekler (ar_saf → taslak rasm-2): يَسْـَٔلُونَ → يسلون · شَيْـًٔا (2:48) → شيا · خَطِيٓـَٔتُهُۥ (2:81) → خطيته · ٱلصَّٰبِـِٔينَ (2:62) → الصبين ·
  ٱلْـَٰٔنَ (2:71) → الن · لْـَٔيْكَةِ (26:176) → ليكه · لِيَسُۥٓـُٔوا۟ (17:7) → ليسوا · ٱلَّٰٓـِٔى (33:4) → الي. Hepsi bilinen Osmânî rasmla aynı.
- ـٔ'ye ي verilseydi: ٱلصَّٰبِـِٔينَ → الصبيين (iki diş), خَطِيٓـَٔتُهُۥ → خطييته — Medine mushafında olmayan biçimler; rasm-2'nin "iskelet + birleşik hemze"
  tanımından **imlâya** (modern yazıma) kayma olur.

**Bilinen başka gelenek (kol adayı, önerilmez):** Hint-Pakistan (Indo-Pak) Hafs baskıları bu sözcüklerin çoğunu dişli yazar (يَسْئَلُوْنَ). Bu, aynı rivayetin
**başka bir baskı imlâsıdır**, Osmânî rasmın başka bir rivayeti değil. Görsel not: Medine basımında kâşide üstü hemzenin hat olarak küçük bir "nebre" (çıkıntı)
gibi görünüp görünmediği **doğrulanmadı** (basılı sayfa açılmadı); bu, rasm hükmünü değiştirmez — ed-Dânî / Ebû Dâvûd rasmında harf yok.

**(ii) Taslakla uyum:** ـ → at, ٔ → at, sonuç: kürsü yok. **Uyumlu.** İskelette diş (B) **eklenmez**. Ancak U+0640 gerekçesi ("kürsü yer tutucusu")
yanıltıcı; düzeltilmeli (§5).

**(iii) Öneri:** (a) taslak aynen: ـٔ atılır, harf yok, iskelette diş yok · (b) ـٔ → ي (Indo-Pak imlâsı; rasm-2 tanımından sapma) · (c) (a) ana + (b) duyarlılık kolu
(çatal +1; md. 58b paydasına dokunur). **Eğilim (a).** Gerekçe: veri kaynağı Medine rasmıdır, ـٔ / ئ ayrımı rasm ayrımını birebir taşır; (b) rasm-2 değil imlâ olur.
Seviye: alfabe (Seviye 3) — ama değişiklik önerilmediği için ayrı kart değil, dondurma kartının (K-MT-1) alt bilgisi.

## §3 Nokta 2 — Sözcük ortasında ى

**(i) Gerçek yazım.** Medine mushafı **bütün sonda gelen yâ'ları noktasız** basar (فِى, ٱلَّذِى); Tanzil bunları U+0649 ى ile kodlar. Sözcük ortasında ى ise
Osmânî rasmda **yâ' ile yazılmış, elif okunan** harftir (yâ'dan dönme ya da imâleli elif; ed-Dânî, *el-Mukni'*, "ما رسم بالياء" bâbı — ad **doğrulanmadı**):
ٱلتَّوْرَىٰةَ (rasm التورىه, bütün mushaflarda yâ' ile), تُقَىٰةً (3:28), هُدَىٰهُمْ, فَسَوَّىٰهُنَّ, ٱشْتَرَىٰهُ, وَمِيكَىٰلَ (2:98), بِأَيَّىٰمِ (14:5).
Medine baskısında bu yer **noktasız bir diş + hançerî elif**tir. Yani rasmda **bir diş vardır**.

`ar_saf`'ta orta ى'den sonra gelen harf tipleri: ء ة ح ك ل م ن ه (konum, sayı değil). ء sonrası durum (شَىْءٍ): ء düşünce ى token sonuna gelir → konumlu kuralla **Y**;
Medine baskısında da شىء'deki yâ' son biçimdedir (ء satırda ayrı). Tutarlı.

**(ii) Taslakla uyum:** ى → ي (rasm-2) doğru. md. 77a konumlu iskelet: tokenın son harfi değilse **B (diş)**, son harfiyse **Y**. ٱلتَّوْرَىٰةَ → التوريه →
iskelet A L B W R **B** H. **Uyumlu.**

**Baskı notu (doğrulanmadı):** 12:39 ve 12:41 `ar_saf`'ta يَٰصَىٰحِبَىِ (ص'den sonra noktasız diş + hançerî elif). Medine (KFGQPC) basımında bu sözcüğün dişli
mi (يصىحبى) dişsiz mi (يصحبى) yazıldığını bu oturumda birinci elden göremedim. Fark yalnız iskelette bir B'dir; dönüşüm tablosunu değil, **metin tabanını**
ilgilendirir → "bilinen sınırlar" listesine yazılır, KFGQPC metniyle karşılaştırma ayrı bir iş (dış kaynak; §6 K-MT-2).

**(iii) Öneri:** (a) taslak aynen (ى → ي; konumlu kuralla orta B, son Y) · (b) orta ى ayrı sembol (29. tip; md. 71d'nin 28 tipinden sapma) · (c) orta ى atılır
(rasmda dişi yok sayar — yanlış). **Eğilim (a).** Kart gerekmez; yalnız gerekçe metni (§5).

## §4 Nokta 3 — 37:130 إِلْ يَاسِينَ

**(i) Kıraat ve yazım.**
- **Kıraat farkı:** Nâfi', İbn Âmir ve Ya'kûb **آلِ يَاسِينَ** ("Yâsîn'in âli"; elif üstü hemze + med, lâm kesreli, Yâsîn'den ayrı); diğerleri — Hafs dahil —
  **إِلْيَاسِينَ** ("İlyâsîn", İlyâs'ın bir söylenişi; hemze kesreli, lâm sâkin, tek ad). Kaynak: İbnü'l-Cezerî, *en-Neşr fi'l-Kırââti'l-Aşr*, Sâffât fersu;
  ed-Dânî, *et-Teysîr*. (Okuyanların adları bellekten; **Ebû Ca'fer'in hangi tarafta olduğu doğrulanmadı.**)
- **Rasm:** Osmânî mushaflarda **ال ياسين ayrı (maktû') yazılır**; bu ayrı yazım iki okunuşu birden taşır (آل + ياسين / إل + ياسين). Tefsir ve kıraat literatüründe
  aktarılır (ör. et-Taberî ve İbn Âşûr, *et-Tahrîr ve't-Tenvîr*, 37:130 şerhi); **birinci el pasaj bu oturumda açılmadı — doğrulanmadı.** Medine basımı iki görsel
  parça basar; `ar_saf`'taki boşluk bunu izler.
- **morph.txt:** 37:130:3 tek kelime `إِلْ يَاسِينَ`, `PN|LEM:إِلْياس` — Hafs okunuşunun **dilbilgisel birimi** (tek özel ad). Quranic Arabic Corpus soyundan gelen
  bölütleme; çelişki değil, farklı birim tanımı.

**(ii) Taslakla uyum:** Taslak rasm akışında 2 token (77.430), morph / lemma ölçülerinde 1 kelime (77.429) diyor. **Uyumlu.** Ek denetim (konum, sayım yok):
konumlu iskelette bu sözcükte hiçbir harf değişmez — ال'nin son harfi ل (konuma bağlı sınıf değil, L); ياسين'in ي'si iki durumda da diş (tek kelime sayılsa da ل'ye
bağlanırdı) → B; son ن her iki durumda N. Yani yalnız **sözcük sayısı ve sözcük uzunluğu dağılımı** etkilenir; harf akışı ve iskelet akışı aynıdır.

**(iii) Öneri:** (a) rasm / Aile 3 sözcük birimi = mushaf yazım birimi (2 token), morph ölçüleri 1 kelime; ön-kayıtta tek satırla yazılır · (b) her yerde 1 kelime
(morph'a uy; rasm akışında boşluk silinir) · (c) iki kol. **Eğilim (a)** — Aile 3 yüzey (rasm) programıdır; mushafın kendi yazım birimi ve iki kıraati birden
taşıyan biçim budur. Kart gerekmez (taslakta zaten böyle); `sozcuk_birimi_notu`na kıraat ve rasm bilgisi eklenir (§5).

## §4b Nokta 4 — ۦ küçük ye, ۥ küçük vav, ٰ hançerî elif (ve ۨ küçük nun)

**(i) Gerçek yazım.** §1'deki Medine künye maddesine göre küçük harfler **Osmânî yazıda bulunmayan, sonradan dabt olarak eklenen** harflerdir. İki işlevleri var:
1. **Rasmda yazılmamış asli harf:** ٱلنَّبِيِّۦنَ (rasm النبين), إِبْرَٰهِۦمَ (yalnız Bakara sûresinde; rasm ابرهم — ed-Dânî'nin Şam mushafı rivayeti, Medine mushafı
   Bakara'nın bütün geçişlerinde bunu izler; diğer sûrelerde إِبْرَٰهِيمَ ve ar_saf'ta 3:33 tam ي ile), وَلِۦِّىَ (7:196; rasm ولى), يُحْۦِىَ (46:33; rasm يحى),
   إِۦلَٰفِهِمْ (106:2; rasm الفهم), ٱلْأُمِّيِّۦنَ, ٱلْحَوَارِيِّۦنَ; دَاوُۥدَ (rasm داود), يَلْوُۥنَ, ٱلْغَاوُۥنَ, وُۥرِىَ (7:20; rasm ورى); hançerî elif ذَٰلِكَ (rasm ذلك),
   مَٰلِكِ (rasm ملك); ۨ نُۨجِى (21:88; rasm نجى, tek nûn).
2. **Sıla (zamir hâ'sının uzatılması):** بِهِۦ, لَهُۥ — rasmda hiç yoktur; tamamen okunuş işaretidir.
Her iki işlevde de **rasmda harf yoktur.** (Kural Medine künyesinde ve ed-Dânî / Ebû Dâvûd'da yerleşik; Bakara'daki إبرهم için ed-Dânî'nin bâbı **doğrulanmadı**.)

Veri tutarlılığı (konum, sayım yok): ۦ'nin önündeki harf tipleri إ ح ل ن ه ى ي; ۥ'nin önündekiler ء س ه و — hepsi yukarıdaki iki işlevin beklenen yerleri.
Aynı harfin rasmda yazılı ama okunmayan hâli ayrı işaretle (۟, ۠) kodlanıyor ve taslakta **harf kalıyor** (ör. بِأَيْي۟دٍ 51:47 → بأييد; أُو۟لَٰٓئِكَ → اولىك → اوليك).
Kodlama, "yazılı" ile "yazılmamış" ayrımını tutarlı taşıyor.

**Unicode notu:** U+06E5 ARABIC SMALL WAW, U+06E6 ARABIC SMALL YEH, U+0670 ARABIC LETTER SUPERSCRIPT ALEF Unicode'da harf kategorisinde (Lm / Mn) durur; bu
yalnız çizim davranışıdır, rasm statüsü değildir (Unicode Standard, Arabic bölümü; UTR #53 işaret sıralaması). KFGQPC kodlaması Bakara'daki إبرهم için kâşide
üstünde **U+06E7 SMALL HIGH YEH** (ـۧ) kullanır, alquran.cloud ise U+06E6 kullanıyor (iki kaynağın bu ayrıntısı **doğrulanmadı**); `ar_saf`'ta U+06E7 yok
(envanter: tablo dışı 0), ama başka bir dijital baskıyla karşılaştırmada çıkabilir.

**(ii) Taslakla uyum:** ۦ ۥ ٰ ۨ → at. **Uyumlu**, rasm-2 ve iskelet için doğru. U+06E5 gerekçesi ("zamir sıla uzatması işareti") eksik: asli harf eksikliğini de
gösterir (داود, الغاون) — düzeltilmeli.

**(iii) Öneri:** (a) taslak aynen (atılır) · (b) küçük harfleri tam harf say (okunuş / imlâ tabanı olur; rasm-2 değil — md. 71d'ye aykırı) · (c) (a) ana + (b) kol.
**Eğilim (a).** Kart gerekmez.

## §5 Taslak 2 için önerilen değişiklikler (uygulama: kriptolog)

Hiçbiri rasm-2 / iskelet çıktısını değiştirmez. Kriptolog uygulamadan sonra `--envanter`'i yeniden koşup **rasm-2 akışının taslak 1 ile bayt bayt aynı olduğunu
diff / SHA ile** göstermeli (CLAUDE.md teknik ders: "yalnız X alanı değişti" iddiası diff ile).

1. `U+0640` gerekçe: "tatvîl: kürsüsüz hemzenin (ـٔ) bağlantı çizgisi (Medine dabtı, مَطّة); rasmda harf yok. Kürsülü hemze ayrı kodlanır (ئ ؤ أ).
   Rasm örneği: يَسْـَٔلُونَ → يسلون; سَيِّئَةً (ئ, iki diş) / سَيِّـَٔاتِ (ـٔ, tek diş). Kaynak: ed-Dânî el-Mukni' hemze bâbı; Ebû Dâvûd."
2. `U+0654` gerekçe: sonuna "ـ ardında: kürsüsüz hemze (rasmda yok); ٰ ardında: hançerî elif üstü hemze (rasmda yok)" eklenir.
3. `U+0649` gerekçe: "ى: Medine mushafında bütün noktasız yâ' (sonda فى; ortada elif okunan rasm yâ'sı ٱلتَّوْرَىٰةَ, هُدَىٰهُمْ). Rasmda yâ' dişi → ي;
   iskelette md. 77a konumlu kuralla (orta B, son Y)."
4. `U+06E5` gerekçe: "küçük vav: rasmda yazılmamış vav — sıla (لَهُۥ) ya da asli harf (دَاوُۥدَ → داود, ٱلْغَاوُۥنَ → الغاون); Medine künyesi: küçük harfler
   Osmânî yazıda bırakılmış harfleri gösterir."
5. `U+06E6` gerekçe: aynı biçimde; örnekler: بِهِۦ (sıla), ٱلنَّبِيِّۦنَ → النبين, إِبْرَٰهِۦمَ (yalnız Bakara) → ابرهم, إِۦلَٰفِهِمْ → الفهم.
6. `U+0670` gerekçe: "hançerî elif: rasmda yazılmamış elif (Medine künyesi küçük harfler maddesi)" — mevcut metin yeterli, kaynak eklenir.
7. `sozcuk_birimi_notu`: "37:130 إِلْ يَاسِينَ: Hafs إِلْيَاسِينَ (tek ad, İlyâsîn); Nâfi', İbn Âmir, Ya'kûb آلِ يَاسِينَ. Osmânî rasmda ال ياسين ayrı yazılır
   (iki okunuşu birden taşır). Aile 3 rasm birimi 2 token (77.430); morph / lemma ölçüleri 1 kelime (77.429). Konumlu iskelet her iki birimde aynı."
8. Yeni alan `kaynak_notu`: "ar_saf = alquran.cloud quran-uthmani (Tanzil Uthmani türevi; sürüm doğrulanmadı) — Hafs 'an Âsım, Medine (KFGQPC) mushafı rasm +
   dabt; Kûfe sayımı 6236. Rasm-2 = bu baskının Osmânî rasmı; başka baskı (Indo-Pak, 1924 Kahire) ve diğer kıraatlerin rasm farkları kapsam dışı (bkz. bilinen sınırlar)."
9. **İsteğe bağlı sağlamlık satırı** `U+06E7` (ARABIC SMALL HIGH YEH) → at, gerekçe "küçük üst ye: rasmda yazılmamış ye (KFGQPC kodlaması); ar_saf'ta YOK".
   U+0622 satırıyla aynı mantık; çıktıyı etkilemez.
10. Yeni alan `bilinen_sinirlar` (dondurulan tabloya değil metin tabanına ait; ön-kayda da girer):
    - Bölgesel mushaflar arası rasm farkları (ed-Dânî, *el-Mukni'*, emsar mushafları ihtilafı bâbı; birkaç düzine yer, çoğu tek harf ya da tek kelime, ör. 2:132
      وَوَصَّىٰ / وَأَوْصَىٰ, 3:133 وَسَارِعُوٓا۟ / سَارِعُوا, 9:100 تَحْتَهَا / مِن تَحْتِهَا, 57:24 هُوَ ٱلْغَنِىُّ / ٱلْغَنِىُّ). ar_saf yalnız Hafs'ın mushaf yazımını taşır;
      sayı ve liste **doğrulanmadı** — Aile 3 için ihmal edilebilir büyüklük, ama "kıraat-bağımsız" denemez.
    - Dijital baskı farkı adayı: 12:39 / 12:41 يَٰصَىٰحِبَىِ dişi (doğrulanmadı).
    - Indo-Pak baskılarında ـٔ yerine dişli hemze (imlâ farkı; kapsam dışı).

## §6 Kullanıcıya gidecek karar kartları (2)

**K-MT-1 (Seviye 3) — Aile 3 dönüşüm tablosunu taslak 2 olarak dondurma.**
Soru: metin_tarihci dört açık noktanın dördünde de taslağın eşlemesini Medine mushafı (Hafs) rasmıyla uyumlu buldu; yalnız gerekçe metinleri ve not alanları
değişecek (§5). Tablo bu hâliyle dondurulsun mu?
Örnek: 2:189 يَسْـَٔلُونَكَ "sana soruyorlar" → rasm-2 يسلونك, iskelet B S L W B K (hemzenin kürsüsü yok; Medine mushafı ve ed-Dânî'ye göre rasm يسلونك).
Karşılaştırma: 2:81 سَيِّئَةً "kötülük" → rasm-2 سييه (ئ → ي; rasmda kürsü dişi var → iskelette B).
- (a) Taslak 2 (eşlemeler aynı, gerekçeler §5'e göre) dondurulsun; ـٔ atılır, ۦ ۥ ٰ atılır, orta ى → ي (iskelette B), 37:130 rasmda 2 token.
- (b) Dondurulsun ama ـٔ için ikinci kol (ـٔ → ي, Indo-Pak / imlâ yazımı) eklensin (çatal +1, md. 58b paydası).
- (c) Dondurma, K-MT-2'deki KFGQPC karşılaştırması bitene kadar beklesin.
**Eğilim (a).** Eşleme Medine rasmının kendisi; (b) rasm değil imlâ ekler; (c) tablo ile metin tabanını karıştırır — baskı farkları tabloyu değil metni etkiler ve
"bilinen sınırlar"a yazılmıştır.

**K-MT-2 (Seviye 3, dış kaynak) — `ar_saf`'ın KFGQPC Hafs metniyle karşılaştırılması (ayrı iş; dondurmayı beklemez).**
Soru: `ar_saf`'ın kaynağı alquran.cloud (Tanzil türevi); sürüm numarası ve KFGQPC'nin kendi Unicode metninden farkları belgelenmemiş. Örnek: 12:39 يَٰصَىٰحِبَىِ
ٱلسِّجْنِ "ey zindan arkadaşlarım" — ص'den sonra diş var mı yok mu, bu oturumda doğrulanamadı.
- (a) KFGQPC Hafs Unicode metni (ve Tanzil'in sürümlü Uthmani metni) yeni bir dizine indirilsin; yalnız **rasm-2 dizgi eşitliği** ayet ayet karşılaştırılsın,
  farklı ayetlerin listesi (konum + iki biçim) raporlansın — hiçbir sıklık / istatistik yok; `veri/` değişmez.
- (b) Karşılaştırma yalnız Aile 3 Aşama 1 ön-kaydına "bilinen sınır" olarak yazılsın, indirme yapılmasın.
- (c) Ertele (kontrol korpusu, md. 53d, aşamasında birlikte).
**Eğilim (a)** — metin tabanı belgesi bu rolün ilk açık işi; körlüğü bozmayan, yalnız eşitlik denetimi. Aşama 1 koşusundan **önce** yapılırsa olası
farklar ön-kayda girer.

## §7 Kaynaklar

Birinci el bu oturumda açılanlar: yalnız depo dosyaları (`veri/kuran_veri.json` meta ve `ar_saf`, `veri/morph.txt` 37:130 satırları, taslak tablo,
AILE3_ASAMA0_rapor, KARARLAR md. 71d / 77 / 77a / 78, kriptolog tur 3 §3.1). Aşağıdaki dış kaynaklar **bellekten** anılmıştır; içerik yerleşik ama ifade / bâb /
sayfa **doğrulanmadı**:
- ed-Dânî, Ebû Amr Osman b. Saîd (ö. 444/1053), *el-Mukni' fî ma'rifeti mersûmi mesâhifi ehli'l-emsâr* — hemze bâbı (kürsüsüz hemze), yâ' ile yazılan elifler,
  emsar mushafları ihtilafı, Şam mushafında Bakara'daki إبرهم.
- ed-Dânî, *et-Teysîr fi'l-Kırââti's-Seb'* — 37:130 kıraat farkı.
- Ebû Dâvûd Süleymân b. Necâh (ö. 496/1103), *Muhtasaru't-Tebyîn li-Hicâi't-Tenzîl* — Medine mushafının ihtilafta tercih ettiği rasm kaynağı.
- et-Tenesî, *et-Tırâz fî şerhi Dabti'l-Harrâz* — Medine dabtının kaynağı.
- İbnü'l-Cezerî, *en-Neşr fi'l-Kırââti'l-Aşr* — Sâffât fersu (37:130).
- Medine Mushafı (Mecmau'l-Melik Fehd li-Tıbââti'l-Mushafi'ş-Şerîf), sondaki "التعريف بهذا المصحف" künyesi — rasm / dabt kaynakları, küçük harfler, sıfırlar, Kûfe sayımı.
- İbn Âşûr, *et-Tahrîr ve't-Tenvîr* ve et-Taberî, *Câmi'u'l-Beyân* — 37:130 ayrı yazım.
- Tanzil Projesi Uthmani metni ve belgeleri (tanzil.net) — ـٔ / ئ kodlama ayrımı (Tanzil belgesindeki ifade doğrulanmadı; ayrım veride iç tutarlılıkla gösterildi).
- The Unicode Standard, Arabic bölümü; Unicode Technical Report #53 (Arabic Mark Rendering) — kod noktası adları ve işaret sıralaması.

## §8 Körlük beyanı

Kur'an verisi üzerinde **yalnız** şunlar yapıldı (betikler `/tmp/mt/` altında, depoya yazılmadı):
1. ـٔ (U+0640 + U+0654): önceki ve sonraki harf **tip kümeleri** (sayısız), ilk birkaç örnek token; ٔ ya da ٰ taşımayan tatvîl var mı (yok).
   **Yapısal sayı: ـٔ geçen kelime sayısı = 493.**
2. Sözcük ortası ى: ardından gelen ilk harf tip kümesi, örnekler. **Yapısal sayı: orta ى geçen kelime sayısı = 559.**
3. ۦ ve ۥ: önceki harf tip kümeleri, sözcük içi örnekler. **Yapısal sayılar: sözcük içinde (ardından harf gelen) ۦ geçen kelime 39; ۥ geçen kelime 29.**
4. Satır üstü ء'nin iki bağlanan harf arasındaki biçim tipleri (yalnız لءا çıktı; sayısız).
5. Tek tek basılan ayet metinleri: 37:130, 26:176, 38:13, 15:78, 50:14, 51:47, 33:4, 12:39, 92:1, 14:5, 2:124, 3:33, 17:7, 10:15; kürsülü / kürsüsüz hemze örnek
   tokenları (سيئة / سيات, مسـٔول, خاطئة / خطـٔا kalıpları, her biri ≤ 3 örnek).
6. `morph.txt` 37:130'un üç satırı.
Hiçbir harf / tip / n-gram sıklığı, entropi, IC, otokorelasyon, sıkıştırma ya da p değeri hesaplanmadı ve yazdırılmadı; rasm-2 ya da iskelet dönüşümü Kur'an'a
toplu uygulanmadı (yalnız birkaç örnek kelime elle dönüştürüldü). Yukarıdaki dört sayı Aile 3 Aşama 1 ön-kaydının körlük bölümüne yazılmalıdır.
