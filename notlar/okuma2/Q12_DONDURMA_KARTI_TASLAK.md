# Q-12 dondurma kartı — TASLAK (kozmolog, Mercek Oturum 27, 2026-12-10)

**Seviye 3** (dondurma; md. 98b: "dondurma ayrıca Seviye 3"). Karar kullanıcınındır; bu kart yalnız öneri ve eğilim içerir. Seçenek metnini yönetici son hâline getirir (Q26 taslağı §6).
**Bağlayıcı maddeler:** md. 98b (kapsam: kullanıcı "(a) A1–A4 ad lemmaları"; fiiller yalnız eşlikçi; seçilmeyen (b) "+ ışık ve atmosfer"; pilottan sonra `kacirilan` verisiyle yeni ön-kayıtla yeniden sorulur), md. 98c (37'yi görmemiş ajan, diff raporlanır), md. 126a (R = 3, birincil 1. tekrar), md. 126b (karşı taraf KZ2 A, SHA 0b568c85…1ebf), md. 127a (ölçüt paketteki hâli), md. 84b (tanım Kur'an'a dayalı; dış kuram birincil olmaz).
**Girdiler (salt okundu):** `ciktilar/kor/q26/diff.json` (073dc524…365a), `yanit_t1.json` (e2db8140…bb98), `yanit_t2.json` (bb456d1d…aae9), `yanit_t3.json` (d84d03db…43bc), `talimat.md` (f8c477a3…e43e), `paket/paket.json` (961f1e45…43b7), `notlar/ekip_masasi/okuma2_tur2/kozmolog.md` satır 8–11 (0b568c85…1ebf).
**Usul notu:** Sayılar yalnız diff'ten alındı. Kur'an üzerinde sayım ya da test yapılmadı. Örnek ayetler yalnız lemma dizgesinin o ayette geçtiği `veri/morph.txt` ile doğrulanarak seçildi (sıklık alınmadı). Sûre 37'den örnek kullanılmadı, 37'ye bakılmadı. Mealler **(bellekten)**, çalışma mealidir; Diyanet kolu ile karşılaştırılmadı.

Ajana giden ölçüt (paket, md. 127a), aynen:
> Ölçüt: fiziksel evrenin bir öğesini, bir zaman birimini ya da bir gök/yer olayını adlandıran ad lemması. Sınıflar: A1 — gök/yer · A2 — gök cismi · A3 — gece/gündüz · A4 — zaman birimi. Seçim kök düzeyinde değil, lemma düzeyindedir.

---

## 1. Diff özeti

| Düzey | Ajan | KZ2 A | Ortak | Sınıf farkı (ortak içinde) | Beraberlik | Yalnız ajan | Yalnız kozmolog |
|---|---|---|---|---|---|---|---|
| **Birincil: 1. tekrar** (md. 126a) | 69 | 26 | 18 | 1 (فَلَك: ajan A1, KZ2 A2) | 0 | 51 | 8 |
| İkincil: çoğunluk (≥ 2/3) | 100 | 26 | 22 | 0 | 0 | 78 | 4 |
| İkincil: kesişim (3/3) | 62 | 26 | 18 | 0 | 0 | 44 | 8 |
| Ek bilgi: birleşim (≥ 1/3) | 112 | 26 | 23 | 0 | 0 | 89 | 3 |

- 2. tekrar: ortak 22, yalnız ajan 75, yalnız kozmolog 4. 3. tekrar: ortak 23, yalnız ajan 85, yalnız kozmolog 3. Üç tekrarda da `paket_disi_dizge`, `gecersiz_sinif`, `yinelenen` boş; NFC çevirme 0; `baglam_beyani` "yok".
- **Tekrarlar arası en büyük kayma A1'dedir.** 1. tekrar A1'i dar okudu: yalnız gök ve yerin kendisi, ufuk, doğu-batı, yer sarsıntısı. بَحْر ve جَبَل için not: "fiziksel öğe; sınıfa uymuyor". Bu yüzden yeryüzü şekli ve hava olayı grubundan (G6, G7) hiçbir lemma almadı. 2. ve 3. tekrar A1'i geniş okudu ve bu iki gruptan 30 lemma aldı. A2, A3, A4 kararları üç tekrarda büyük ölçüde aynı (§3 tablosu). Q26 taslağı §5'te önceden yazılan asimetri ("gök/yer olayı" atmosferi kapsıyor okunabilir; KZ2 A atmosferi dışlarken A1'e سَحاب، رِيح almış) diff'te görünür hâle geldi. Bu bir **ölçüt belirsizliği** bulgusudur, metin bulgusu değildir.

## 2. Yalnız kozmolog lemmaları (1. tekrarda 8)

Çoğunlukta ortak olanlar: بَحْر، جَبَل، رِيح، سَحاب (2. ve 3. tekrar seçti). Üç düzeyde de yalnız kozmolog kalanlar: أَبَدًا، أَجَل، ماء (0/3). حِين ise 1/3 (yalnız 3. tekrar).

| Lemma | KZ2 sınıfı | Ajan seçimi | Ajanın notu (`sinirda`) | Olası neden | Örnek ayet |
|---|---|---|---|---|---|
| بَحْر | A1 | 0/1/1 (2/3) | T1: "fiziksel öğe; sınıfa uymuyor" | A1 "gök/yer" T1'de bütün olarak gök ve yer diye okundu | 52:6 وَٱلْبَحْرِ ٱلْمَسْجُورِ "Kaynatılmış (doldurulmuş) denize andolsun." (bellekten) |
| جَبَل | A1 | 0/1/1 (2/3) | T1: aynı not | Aynı | 78:7 وَٱلْجِبَالَ أَوْتَادًۭا "Dağları da kazıklar (kılmadık mı?)" (bellekten) |
| رِيح | A1 | 0/1/1 (2/3) | T1'de not yok (sessiz dışlama) | T1 atmosferi A1'e almadı | 30:48 ٱللَّهُ ٱلَّذِى يُرْسِلُ ٱلرِّيَٰحَ فَتُثِيرُ سَحَابًۭا فَيَبْسُطُهُۥ فِى ٱلسَّمَآءِ … "Rüzgârları gönderen Allah'tır; onlar bulutu kaldırır, O da onu gökte yayar…" (bellekten) |
| سَحاب | A1 | 0/1/1 (2/3) | T1: "hava öğesi" | Aynı | 2:164 … وَٱلسَّحَابِ ٱلْمُسَخَّرِ بَيْنَ ٱلسَّمَآءِ وَٱلْأَرْضِ … "…gökle yer arasında buyruğa bağlanmış bulutta…" (bellekten) |
| ماء | A1 | 0/0/0 | T2: "madde; gök/yer değil"; T3: "madde, öğe sayılabilir" | Ajan suyu madde saydı, A1 "gök/yer" sınıfına koymadı. Ölçüt cümlesindeki "fiziksel evrenin bir öğesi" ifadesi suyu kapsar; sınıf adı kapsamıyor. | 21:30 … وَجَعَلْنَا مِنَ ٱلْمَآءِ كُلَّ شَىْءٍ حَىٍّ … "…her canlı şeyi sudan kıldık…" (bellekten) |
| أَجَل | A4 | 0/0/0 | T1: "vade, birim değil"; T2: "süre sonu; birim değil"; T3: "belirli süre, ecel" | "Zaman birimi" sınıf adını ajan ölçü birimi (gün, ay, yıl) diye okudu. KZ2 A4'ü "zaman ölçeği" geniş anlamında kurmuştu. | 13:2 … وَسَخَّرَ ٱلشَّمْسَ وَٱلْقَمَرَ ۖ كُلٌّۭ يَجْرِى لِأَجَلٍۢ مُّسَمًّۭى … "…güneşi ve ayı buyruğa bağladı; her biri belirlenmiş bir süreye kadar akar…" (bellekten) |
| أَبَدًا | A4 | 0/0/0 | T1: "zarf"; T3: "zarf, birim değil" | Hem birim değil hem zarf kullanımı | 4:57 … خَٰلِدِينَ فِيهَآ أَبَدًۭا … "…orada ebedî kalacaklar…" (bellekten) |
| حِين | A4 | 0/0/1 (1/3) | T1: "belirsiz zaman, birim değil"; T2: "genel zaman; birim değil"; T3 seçti: "belirsiz zaman" | Aynı | 76:1 هَلْ أَتَىٰ عَلَى ٱلْإِنسَٰنِ حِينٌۭ مِّنَ ٱلدَّهْرِ … "İnsanın üzerinden, uzun zamandan bir süre geçmedi mi…" (bellekten) |

Kozmolog notu: Bu sekiz lemmanın ikisi ölçüt metnine dayanıyor. Biri A1'in dar ya da geniş okunması, öbürü "zaman birimi"nin ölçü birimi ya da zaman ölçeği diye okunması. İkisi de kör ajanın değil, **ölçüt metninin** belirsizliğidir. Ajan دَهْر'i üç tekrarda da seçti ama "birim değil, belirsiz süre" notunu düştü. Bu, A4'te tutarsızlık olduğunu gösteriyor. Bu kart KZ2 A'dan lemma çıkarmayı önermez; çıkarma ayrı bir karar olur (§5 not).

## 3. Yalnız ajan lemmaları — gruplar

Gruplama kozmologundur (okurken yapılan sınıflama, ölçüm değil). Tam liste ve tekrar başına sınıflar Ek A'da. Sayılar: birleşim 89 / çoğunluk 78 / birincil 51.

| Grup | Lemma (birleşim) | Çoğunluk | 1. tekrar | Temsilî örnek | Ölçüte uyum (kozmolog değerlendirmesi) |
|---|---|---|---|---|---|
| **G1 gün vakitleri (A3)** | 24 | 24 | 24 | 17:78 أَقِمِ ٱلصَّلَوٰةَ لِدُلُوكِ ٱلشَّمْسِ إِلَىٰ غَسَقِ ٱلَّيْلِ وَقُرْءَانَ ٱلْفَجْرِ … "Güneşin kaymasından gecenin kararmasına kadar namazı kıl; sabah okumasını da…" (bellekten) | **Açıkça uyar.** A3 "gece/gündüz" sınıfının parçalarını adlandırırlar. KZ2 A aynı türden فَجْر، صُبْح، شَفَق'ı almış, ضُحًى، عَشِيّ، سَحَر'ı almamıştı. Bu bir ilke farkı değil, KZ2'nin eksiğidir. طُلُوع، غُرُوب، دُلُوك، إِشْراق aynı zamanda "gök olayı"dır. Çok anlamlılar (عَصْر ikindi/çağ, بَيات gece baskını, غاسِق gece/ay) KZ2 kuralına göre listeden değil, `tetik_gecerli` ile ayıklanır. |
| **G2a takvim birimi (A4)** | 4 | 2 | 3 | 9:36 إِنَّ عِدَّةَ ٱلشُّهُورِ عِندَ ٱللَّهِ ٱثْنَا عَشَرَ شَهْرًۭا فِى كِتَٰبِ ٱللَّهِ يَوْمَ خَلَقَ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ … "Allah katında ayların sayısı, gökleri ve yeri yarattığı gün Allah'ın yazısında on iki aydır…" (bellekten) | **Açıkça uyar, en güçlü grup.** شَهْر ve عام zaman biriminin örnek durumudur (29:14 أَلْفَ سَنَةٍ إِلَّا خَمْسِينَ عَامًۭا). KZ2 A4'te bulunmamaları açık bir kozmolog hatasıdır. حِجَج (28:27 ثَمَٰنِىَ حِجَجٍۢ) ve حَوْل (2:240 إِلَى ٱلْحَوْلِ) da birimdir; ikisi de 1/3'te kaldı. |
| G2b mevsim (A4) | 2 | 2 | 2 | 106:2 إِۦلَٰفِهِمْ رِحْلَةَ ٱلشِّتَآءِ وَٱلصَّيْفِ "Kış ve yaz yolculuğuna alışkanlıkları." (bellekten) | **Sınırda.** Mevsim gök döngüsüne bağlı bir zaman dilimidir, ama ölçü birimi değildir. Ajan da "birim mi" diye not düştü. |
| G2c özel gün / ay adı (A4) | 3 | 3 | 3 | 7:163 … إِذْ يَعْدُونَ فِى ٱلسَّبْتِ … "…Sebt (cumartesi) gününde sınırı aşıyorlardı…" (bellekten) | **Zayıf.** جُمُعَة، سَبْت، رَمَضان kurumsal ya da ibadet adlarıdır. Zaman birimi olarak yalnız dolaylı uyarlar. |
| G2d belirsiz / göreli süre (A4) | 4 | 3 | 3 | 78:23 لَّٰبِثِينَ فِيهَآ أَحْقَابًۭا "Orada çağlar boyu kalacaklar." (bellekten) | **KZ2 ile aynı belirsizlik.** حُقُب، أَحْقاب, KZ2'deki دَهْر، حِين'in akrabasıdır. غَد (31:34) göreli bir zaman sözcüğüdür, وَقْت (15:38) geneldir. KZ2 دَهْر/حِين'i tutuyorsa bunları dışlamak tutarlılık sorunudur; birim okumasıyla ise hepsi dışarıda kalır. |
| **G3 gök cismi (A2)** | 8 | 8 | 8 | 53:49 وَأَنَّهُۥ هُوَ رَبُّ ٱلشِّعْرَىٰ "Şi'râ'nın Rabbi O'dur." (bellekten); 2:189 يَسْـَٔلُونَكَ عَنِ ٱلْأَهِلَّةِ ۖ قُلْ هِىَ مَوَٰقِيتُ لِلنَّاسِ وَٱلْحَجِّ … "Sana hilalleri soruyorlar; de ki: onlar insanlar ve hac için vakit ölçüleridir…" (bellekten) | **Açıkça uyar.** شِعْرَى، أَهِلَّة، شِهاب، شُهُب adlandırılmış gök cisimleridir. بُرُوج (85:1 وَٱلسَّمَآءِ ذَاتِ ٱلْبُرُوجِ) KZ2'de çok anlamlılık gerekçesiyle dışarıda kalmıştı. Ama KZ2'nin kendi kuralı "çok anlamlılık `tetik_gecerli` ile ayıklanır, liste değişmez" der ve يَوْم bu kuralla tutulmuştur. Yani بُرُوج'un dışlanması KZ2'nin iç tutarsızlığıdır. طارِق، خُنَّس، كُنَّس sıfat kökenlidir (86:1, 81:15); bağlam yıldızı gösterir, sınırda sayılır. |
| **G4 gök, ufuk, doğu-batı (A1)** | 5 | 4 | 5 | 55:17 رَبُّ ٱلْمَشْرِقَيْنِ وَرَبُّ ٱلْمَغْرِبَيْنِ "İki doğunun Rabbi, iki batının Rabbi." (bellekten); 16:79 … فِى جَوِّ ٱلسَّمَآءِ … "…göğün boşluğunda…" (bellekten) | **Uyar.** مَشْرِق/مَغْرِب güneşin doğuş ve batış yerleridir, gök/yer sınırını adlandırırlar. أُفُق (81:23) ve جَوّ da gök öğesidir. مَطْلَع (97:5 حَتَّىٰ مَطْلَعِ ٱلْفَجْرِ) 1/3'te kaldı. T1 bu lemmaya "güneşin doğduğu yer" notunu düşmüştü; oysa 18:90'daki مَطْلِعَ ٱلشَّمْسِ başka bir lemma dizgesidir (مَطْلِع, G1, 2/3). Ajan iki dizgeyi bağlamsız ayırt edemedi. |
| **G5 yer olayı (A1)** | 3 | 2 | 3 | 99:1 إِذَا زُلْزِلَتِ ٱلْأَرْضُ زِلْزَالَهَا "Yer o sarsıntısıyla sarsıldığında." (bellekten) | **Ölçüt cümlesine açıkça uyar** ("gök/yer olayı"). Sınıf adına (A1 gök/yer) dolaylı uyar. رَجْفَة (7:78) çoğunlukla azap anlatısında geçer, 1/3'te kaldı. |
| G6a yeryüzü şekli, su kütlesi (A1) | 16 | 13 | 0 | 13:3 وَهُوَ ٱلَّذِى مَدَّ ٱلْأَرْضَ وَجَعَلَ فِيهَا رَوَٰسِىَ وَأَنْهَٰرًۭا … "Yeri yayan, onda sabit dağlar ve ırmaklar kılan O'dur…" (bellekten) | **Belirsiz, A1 okumasına bağlı.** KZ2 بَحْر، جَبَل'i aldığına göre رَواسِي (dağ), يَمّ (deniz), بَرّ (kara) aynı türdendir. Öte yandan KZ2 نَهَر'i açıkça dışlamıştı ("A1'e alınmaz"). 1. tekrar bu grubun hiçbirini almadı. يَمّ çoğunlukla Mûsâ anlatısında geçer (20:39). |
| G6b yer özel adı (A1) | 3 | 2 | 0 | 11:44 … وَٱسْتَوَتْ عَلَى ٱلْجُودِىِّ … "…(gemi) Cûdî üzerine oturdu…" (bellekten) | **Uymaz.** جُودِيّ، طُور، أَحْقاف özel yer adlarıdır, fiziksel evren sınıfı değildir. |
| G7 hava olayı, yağış, sel (A1) | 17 | 15 | 0 | 24:43 … فَتَرَى ٱلْوَدْقَ يَخْرُجُ مِنْ خِلَٰلِهِۦ وَيُنَزِّلُ مِنَ ٱلسَّمَآءِ مِن جِبَالٍۢ فِيهَا مِنۢ بَرَدٍۢ … "…yağmurun onun arasından çıktığını görürsün; gökten, içinde dolu bulunan dağlardan indirir…" (bellekten); 25:40 مَطَرَ ٱلسَّوْءِ "kötülük yağmuru" (azap) | **Ölçüt cümlesine uyar, md. 98b kararına uymaz.** Kullanıcı 98b'de "(b) + ışık ve atmosfer"i seçmedi; bu grup tam olarak o seçilmeyen kapsamdır. Ölçüt cümlesindeki "gök/yer olayı" ifadesi grubu içeri alıyor; ajanın 2. ve 3. tekrarda grubu seçmesi buradan geliyor. md. 98b'ye göre bu genişleme pilottan sonra `kacirilan` verisiyle, yeni ön-kayıtla sorulacaktır. |

## 4. Sınıf farkı ve beraberlik
- **فَلَك** (21:33 وَهُوَ ٱلَّذِى خَلَقَ ٱلَّيْلَ وَٱلنَّهَارَ وَٱلشَّمْسَ وَٱلْقَمَرَ ۖ كُلٌّۭ فِى فَلَكٍۢ يَسْبَحُونَ "Geceyi, gündüzü, güneşi ve ayı yaratan O'dur; her biri bir yörüngede yüzer." (bellekten)). 1. tekrar A1 verdi ("yörünge; gök öğesi"), 2. ve 3. tekrar A2 verdi ama "yörünge; cisim değil" notunu düştü. KZ2'de A2. Çoğunluk A2 ile KZ2 örtüşüyor. **Öneri: A2 kalır.** Gerekçe: KZ2 A2 sınıfını "gök cismi ve onun yolu" diye kurmuştu. Not: sınıf K1'i besler (K1 yalnız sınıf, kuralla; şema taslağı). Bu yüzden fark tetik kümesini değiştirmez ama K1 değerini değiştirir. Sınıf ölçütüne "A2 gök cismi ve yörüngesi" diye açıklama eklemek ölçüt değişikliğidir (Seviye 2), bu kartın konusu değildir.
- **Beraberlik:** Birincil, çoğunluk ve kesişim düzeyinde 0. Yalnız ajan tarafında tek sınıf bölünmesi آناء'dadır (A4/A3/A4, çoğunluk A4); yalnız (b) ya da (c) seçilirse önem kazanır. Eklenirse önerim A3 (3:113 ءَانَآءَ ٱلَّيْلِ "gece saatleri"), çünkü G1'in parçasıdır. Bu, ajan çoğunluğundan sapmadır ve öyle kaydedilmelidir.

## 5. Seçenekler

| | Tanım | Lemma | md. 98b | md. 84b | Sade: |
|---|---|---|---|---|---|
| **(a)** | KZ2 A (26) aynen donar. Diff (`diff.json` + SHA) dondurma kaydına eklenir. Kaçanlar pilotta `kacirilan` ile ölçülür; pilottan sonra liste yeni ön-kayıtla yeniden sorulur. | 26 | Tam uyumlu (98b'nin yazılı yolu) | Uyumlu (dış kuram yok) | Kozmologun listesi olduğu gibi donar; ajanın bulduğu eksikler not edilir, pilottan sonra bakılır. |
| **(b)** | KZ2 A ∪ **1. tekrar** (birincil, md. 126a) donar. Ajanın 1. tekrardaki sınıfı alınır; ortakta KZ2 sınıfı (فَلَك A2). | 26 + 51 = **77** | Kısmen. 1. tekrar atmosfer ve yeryüzü grubunu içermez, 98b'nin dışladığı (b)'ye girmez. Ama 98b'nin "genişleme pilottan sonra" yolunu öne çeker. | Uyumlu | Kozmologun listesi ile kör ajanın ilk listesi birleşir: 77 sözcük. |
| (b′) | KZ2 A ∪ **çoğunluk** (≥ 2/3) donar | 26 + 78 = **104** | **Uyumsuz.** G7 (15 hava olayı lemması) 98b'de seçilmeyen "(b) + atmosfer" kapsamıdır; G6b özel adları da içerir. | Uyumlu | Üç denemenin en az ikisinde seçilen her şey eklenir: 104 sözcük, hava olayları dahil. |
| **(c)** | KZ2 A + ölçüte açıkça uyan gruplar, **çoğunluk (≥ 2/3) ile sınırlı:** G1 (24), G2a'nın çoğunluktakileri (شَهْر، عام: 2), G3 (8), G4'ün çoğunluktakileri (4), G5'in çoğunluktakileri (زَلْزَلَة، زِلْزال: 2). Dışarıda: G2b–d, G6, G7, 1/3'te kalanlar. Liste aşağıda. | 26 + 40 = **66** | Uyumlu kapsam (A1–A4, atmosfer yok), ama 98b'nin "pilottan sonra" sırasını öne çeker | Uyumlu | Ajanın bulduklarından yalnız açıkça gün vakti, takvim birimi, gök cismi, ufuk ve deprem olanlar eklenir: 66 sözcük. |
| **(d)** | (a) gibi KZ2 A (26) **tetik olarak** donar. Ayrıca ajanın 1. tekrar yalnız ajan listesi (51; çoğunluk 78 ikincil) **tetiklemeyen gölge liste** olarak aynı kayıtta donar. Pilot bittikten sonra betik, gölge listenin pilotta eşleştiği ayetleri `kacirilan` kör rolünün bulduklarıyla karşılaştırır ve sayıları raporlar (α yok, eşik yok). `kacirilan` rolü gölge listeyi görmez. | 26 (tetik) + 51 gölge | Uyumlu: tetik değişmez, 98b'nin pilot sonrası sorusuna önceden tanımlı bir girdi hazırlanır | Uyumlu | Kozmologun listesi donar; ajanın fazladan bulduğu sözcükler okumayı tetiklemez, pilottan sonra "gerçekten kaçırılmış mı" diye sayılır. |

(c) eklenen 40 lemma (sınıf: ajan çoğunluğu; آناء için §4 önerisi A3):
- A1 (6): أُفُق، جَوّ، مَشْرِق، مَغْرِب، زَلْزَلَة، زِلْزال
- A2 (8): أَهِلَّة، بُرُوج، خُنَّس، شُهُب، شِعْرَى، شِهاب، طارِق، كُنَّس
- A3 (24): آناء، أَصِيل، إِبْكار، إِشْراق، إِصْباح، بَيات، بُكْرَة، دُلُوك، سَحَر، صَباح، ضُحًى، طُلُوع، ظَهِيرَة، عَشِيَّة، عَشِيّ، عَصْر، عِشاء، غاسِق، غَداة، غَسَق، غُدُوّ، غُرُوب، فَلَق، مَطْلِع
- A4 (2): شَهْر، عام

**Not (hiçbir seçenekte yok):** KZ2 A'dan lemma çıkarma. ماء، أَجَل، أَبَدًا ajan tarafından 0/3 seçildi. Çıkarma ayrı bir karardır; bu kart önermez. md. 98b'ye göre bu soru pilottan sonra `tetik_gecerli` oranlarıyla birlikte sorulabilir.

## 6. Eğilim ve gerekçe

**Eğilim: (d). İkinci tercih (a).** (c) yapı geçerliliği bakımından en iyi listedir, ama ölçüm açısından önermiyorum.

1. **(b), (b′) ve (c) listeyi kör yeniden kurmanın çıktısıyla değiştirir.** md. 98c'nin amacı listeyi kurmak değil, KZ2 A'yı bağımsız bir kurucuyla **denetlemekti** ("diff raporlanır"). Diff listeye taşınırsa üç sonuç doğar:
   - **Denetim tüketilir.** Donmuş liste artık kısmen ajan ürünü olur. Onu denetleyecek bağımsız bir kurucu kalmaz; yeni bir kör koşu gerekir (kota).
   - **`kacirilan` ölçüsünün anlamı değişir.** (a)'da `kacirilan`, md. 98b'nin öngördüğü gibi KZ2 A'nın pilottaki eksiklerini ölçer. (b)/(c)'de ise "bir kozmolog listesi artı bir model koşusunun seçilmiş parçası" adlı karma bir listenin eksiklerini ölçer. Pilottan sonraki genişleme sorusunun (98b) karşılaştırma tabanı da bulanıklaşır.
   - **Sonucu gördükten sonra seçim yapılmış olur (en çok (c) için).** (c)'deki grup sınırlarını ben diff'i gördükten sonra çizdim. Çoğunluk eşiğiyle mekanikleştirdim, ama hangi grubun "açıkça uyduğu" yargısı bana ait ve sonradandır. Bu bir Kur'an ölçüm sonucu değildir (henüz okuma yok), dolayısıyla klasik anlamda HARKing değildir. Yine de liste kurucusunun, denetimin sonucuna bakarak listesini düzeltmesidir ve öyle etiketlenmelidir.
   - (b′) ayrıca md. 98b'de seçilmeyen atmosfer kapsamını içeri alır. Bu bir **sapma** olur (Seviye 3, ayrı karar).
2. **(a)'nın bedelini açıkça yazıyorum.** KZ2 A'da ölçütün kendisine göre açık eksikler var: شَهْر، عام (zaman biriminin örnek durumu), ضُحًى، عَشِيّ، سَحَر (gece/gündüz parçaları), مَشْرِق/مَغْرِب, شِعْرَى، أَهِلَّة. Ayrıca بُرُوج'un dışlanması KZ2'nin kendi çok anlamlılık kuralıyla çelişir. Bunlar kör ajanın bulduğu, benim hatam olan eksiklerdir. (a) bunları bilerek pilotta bırakır.
3. **(d) neden?** (d), (a)'nın temizliğini korur: tetik değişmez, 98b'nin yazılı yolu izlenir. Diff'i de boşa harcamaz, onu pilottan **önce** dondurulmuş bir öngörüye çevirir: "KZ2 A'nın pilottaki eksikleri gölge listede yoğunlaşır". Pilottan sonra 98b'nin genişleme sorusu, gölge liste ile `kacirilan` karşılaştırmasıyla birlikte, sonuçtan önce tanımlanmış bir girdiyle sorulur. Bedeli şudur: gölge karşılaştırma bir analiz tanımıdır ve pilot ön-kaydına girer. Bu yüzden ayrı Seviye 3 maddesi olabilir; açık ön-kayıt kotasına (en fazla 2) ayrıca sayılıp sayılmayacağına yönetici bakmalı. Gölge liste tetiklemediği için okuyucuya gitmez; körlük etkilenmez.
4. **A1 belirsizliği hangi seçenek seçilirse seçilsin açık kalır.** Ajanın tekrarları A1'i iki ayrı biçimde okudu (§1). Bu, 98b'nin pilot sonrası sorusunda ölçüt metninin de (Seviye 2) yeniden ele alınması gerektiğini gösteriyor. Bugün değiştirilmemeli: md. 127a ölçütü dondurdu.

## 7. Dondurma kaydının içeriği (öneri)

- **Liste JSON'u (öneri yolu):** `tablolar/okuma2/k_tetik_listesi.json`. Betik üretir, elle yazılmaz (KZ2: "donan sürümü betik üretir"). Önerilen üretici `betikler/okuma2/k_tetik_dondur.py`: KZ2 A dizgelerini `tablolar/kok_envanteri.json` anahtarlarından NFC ile alır; envanterde olmayan dizge varsa durur (rc ≠ 0); tek Python adımında yazar ve SHA'yı kaydeder. Bu betik ve yol yönetici / matematikçi onayına bağlıdır; bu kart dosya yazmaz.
- **Alanlar:** `surum`, `karar` (md. no + kullanıcının sözü), `secenek` (a/b/c/d), `lemmalar` [{`lemma`, `sinif`, `kaynak`: "KZ2" | "ajan_t1" | "ajan_cogunluk"}], `eslikci_fiiller` (KZ2 listesi; tetiklemez), `golge_liste` (yalnız (d): yalnız ajan lemmaları + seçilme sayısı; `tetikler: false`), `bilinen_sinirlar` (A1 belirsizliği; فَلَك sınıf notu; ماء/أَجَل/أَبَدًا 0/3; 99 köksüz ad lemması Ö-7).
- **Girdi SHA'ları (bugün ölçüldü, 2026-12-10):**
  - `veri/morph.txt` 742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f
  - `tablolar/morph_duzeltme.json` f0ab71003bf76d2a8d7d359f1a433d2e257c87819714c832664c824ae459c7b8
  - `tablolar/kok_envanteri.json` 9c79c3ac89f9588667589b56d1d5d7fca3fccf7e0c958f91d138ad20cb9c2126
  - `notlar/ekip_masasi/okuma2_tur2/kozmolog.md` 0b568c85aa19b0aa03e6afcdd4b4ba0c4b4a3468f602ac60112d4d348b1a1ebf
  - `ciktilar/kor/q26/diff.json` 073dc5244cfcd20cfb8a7d344b133e2af0a01acad93402a6d67b6e736d5c365a
  - `ciktilar/kor/q26/paket/paket.json` 961f1e452bad2c7cee2f0ddc3f2aae0c843f72c987d493f9ec8f8a7ef0ad43b7 · `talimat.md` f8c477a3697024d674c4ca784441e6e109a9c36759c47a48231168c70217e43e
  - Yanıtlar: t1 e2db8140…bb98, t2 bb456d1d…aae9, t3 d84d03db…43bc (tam değerler `diff.json`'da)
- **Sıra:** kullanıcı kararı (md. yeni) → betik → denetçi (diff ile "yalnız liste dosyası eklendi") → temsilci değil kullanıcı onayı (Seviye 3) → commit. Ardından Q-27 (md. 98c).
- `betikler/aralik_kozmolog.py` (Okuma 1 tetik betiği, d9a5a035…f2ff) değişmez. Okuma 2 listesi ayrı dosyadır.

---

## Ek A — Yalnız ajan lemmalarının tam listesi (birleşim 89)

Sütunlar: lemma · grup · ajan sınıfı T1/T2/T3 ("—" = seçmedi) · seçilme sayısı · 1. tekrarda var mı · (c) önerisinde var mı.

| Lemma | Grup | Sınıf T1/T2/T3 | n | 1. tekrar | (c) |
|---|---|---|---|---|---|
| آناء | G1 | A4/A3/A4 | 3 | evet | evet |
| أَصِيل | G1 | A3/A3/A3 | 3 | evet | evet |
| إِبْكار | G1 | A3/A3/A3 | 3 | evet | evet |
| إِشْراق | G1 | A3/A3/A3 | 3 | evet | evet |
| إِصْباح | G1 | A3/A3/A3 | 3 | evet | evet |
| بَيات | G1 | A3/A3/A3 | 3 | evet | evet |
| بُكْرَة | G1 | A3/A3/A3 | 3 | evet | evet |
| دُلُوك | G1 | A3/A3/A3 | 3 | evet | evet |
| سَحَر | G1 | A3/A3/A3 | 3 | evet | evet |
| صَباح | G1 | A3/A3/A3 | 3 | evet | evet |
| ضُحًى | G1 | A3/A3/A3 | 3 | evet | evet |
| طُلُوع | G1 | A3/A3/A3 | 3 | evet | evet |
| ظَهِيرَة | G1 | A3/A3/A3 | 3 | evet | evet |
| عَشِيَّة | G1 | A3/A3/A3 | 3 | evet | evet |
| عَشِيّ | G1 | A3/A3/A3 | 3 | evet | evet |
| عَصْر | G1 | A3/A3/A3 | 3 | evet | evet |
| عِشاء | G1 | A3/A3/A3 | 3 | evet | evet |
| غاسِق | G1 | A3/—/A3 | 2 | evet | evet |
| غَداة | G1 | A3/A3/A3 | 3 | evet | evet |
| غَسَق | G1 | A3/A3/A3 | 3 | evet | evet |
| غُدُوّ | G1 | A3/A3/A3 | 3 | evet | evet |
| غُرُوب | G1 | A3/A3/A3 | 3 | evet | evet |
| فَلَق | G1 | A3/A3/A3 | 3 | evet | evet |
| مَطْلِع | G1 | A3/—/A3 | 2 | evet | evet |
| شَهْر | G2a | A4/A4/A4 | 3 | evet | evet |
| عام | G2a | A4/A4/A4 | 3 | evet | evet |
| حِجَج | G2a | A4/—/— | 1 | evet |  |
| حَوْل | G2a | —/—/A4 | 1 |  |  |
| شِتاء | G2b | A4/A4/A4 | 3 | evet |  |
| صَيْف | G2b | A4/A4/A4 | 3 | evet |  |
| جُمُعَة | G2c | A4/A4/A4 | 3 | evet |  |
| سَبْت | G2c | A4/A4/A4 | 3 | evet |  |
| رَمَضان | G2c | A4/A4/A4 | 3 | evet |  |
| حُقُب | G2d | A4/A4/A4 | 3 | evet |  |
| أَحْقاب | G2d | A4/A4/A4 | 3 | evet |  |
| غَد | G2d | A4/A4/A4 | 3 | evet |  |
| وَقْت | G2d | —/—/A4 | 1 |  |  |
| أَهِلَّة | G3 | A2/A2/A2 | 3 | evet | evet |
| بُرُوج | G3 | A2/A2/A2 | 3 | evet | evet |
| خُنَّس | G3 | A2/—/A2 | 2 | evet | evet |
| شُهُب | G3 | A2/A2/A2 | 3 | evet | evet |
| شِعْرَى | G3 | A2/A2/A2 | 3 | evet | evet |
| شِهاب | G3 | A2/A2/A2 | 3 | evet | evet |
| طارِق | G3 | A2/A2/A2 | 3 | evet | evet |
| كُنَّس | G3 | A2/—/A2 | 2 | evet | evet |
| أُفُق | G4 | A1/A1/A1 | 3 | evet | evet |
| جَوّ | G4 | A1/A1/A1 | 3 | evet | evet |
| مَشْرِق | G4 | A1/A1/A1 | 3 | evet | evet |
| مَغْرِب | G4 | A1/A1/A1 | 3 | evet | evet |
| مَطْلَع | G4 | A1/—/— | 1 | evet |  |
| زَلْزَلَة | G5 | A1/A1/A1 | 3 | evet | evet |
| زِلْزال | G5 | A1/A1/A1 | 3 | evet | evet |
| رَجْفَة | G5 | A1/—/— | 1 | evet |  |
| أَوْدِيَة | G6a | —/A1/A1 | 2 |  |  |
| واد | G6a | —/A1/A1 | 2 |  |  |
| وادِي | G6a | —/A1/A1 | 2 |  |  |
| بَرّ | G6a | —/A1/A1 | 2 |  |  |
| ثَرَى | G6a | —/A1/A1 | 2 |  |  |
| رَواسِي | G6a | —/A1/A1 | 2 |  |  |
| ساحِل | G6a | —/A1/A1 | 2 |  |  |
| شاطِئ | G6a | —/A1/A1 | 2 |  |  |
| طَوْد | G6a | —/A1/A1 | 2 |  |  |
| رَبْوَة | G6a | —/—/A1 | 1 |  |  |
| سُهُول | G6a | —/—/A1 | 1 |  |  |
| يابِسَة | G6a | —/A1/— | 1 |  |  |
| يَمّ | G6a | —/A1/A1 | 2 |  |  |
| يَنبُوع | G6a | —/A1/A1 | 2 |  |  |
| نَهَر | G6a | —/A1/A1 | 2 |  |  |
| مَوْج | G6a | —/A1/A1 | 2 |  |  |
| أَحْقاف | G6b | —/A1/A1 | 2 |  |  |
| جُودِيّ | G6b | —/A1/A1 | 2 |  |  |
| طُور | G6b | —/—/A1 | 1 |  |  |
| إِعْصار | G7 | —/A1/A1 | 2 |  |  |
| بَرَد | G7 | —/A1/A1 | 2 |  |  |
| بَرْق | G7 | —/A1/A1 | 2 |  |  |
| رَعْد | G7 | —/A1/A1 | 2 |  |  |
| صاعِقَة | G7 | —/A1/A1 | 2 |  |  |
| صَيِّب | G7 | —/A1/A1 | 2 |  |  |
| عارِض | G7 | —/A1/A1 | 2 |  |  |
| غَمام | G7 | —/A1/A1 | 2 |  |  |
| غَيْث | G7 | —/A1/A1 | 2 |  |  |
| مَطَر | G7 | —/A1/A1 | 2 |  |  |
| مُزْن | G7 | —/A1/A1 | 2 |  |  |
| وابِل | G7 | —/A1/A1 | 2 |  |  |
| وَدْق | G7 | —/A1/A1 | 2 |  |  |
| سَيْل | G7 | —/A1/A1 | 2 |  |  |
| حاصِب | G7 | —/—/A1 | 1 |  |  |
| مُعْصِرَة | G7 | —/—/A1 | 1 |  |  |
| طُوفان | G7 | —/A1/A1 | 2 |  |  |

Grup kodları: G1 gün vakitleri · G2a takvim birimi · G2b mevsim · G2c özel gün/ay adı · G2d belirsiz/göreli süre · G3 gök cismi · G4 gök, ufuk, doğu-batı · G5 yer olayı · G6a yeryüzü şekli, su kütlesi · G6b yer özel adı · G7 hava olayı, yağış, sel.
