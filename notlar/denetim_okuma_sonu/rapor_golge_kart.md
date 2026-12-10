# Denetim — gölge karşılaştırması kart taslağı (`notlar/okuma2/GOLGE_KARSILASTIRMA_TASLAK.md`, c2a55576)

**Hüküm: KALIR.** Sayılar doğru: 51, 78, 48, 30, 3 lemma ve sınıf / seçilme dağılımlarının hepsi ham yanıtlardan bağımsız sayımla birebir çıktı. Kartı sorulamaz kılan bulgular
şunlar: eğilim satırı usule aykırı (B-1); 9:36'nın meali depodaki mealden farklı ve "bellekten" etiketi gereksiz (B-2); "tam bu kapsam" iddiası olguyla çelişiyor (B-3); kota ve
açık ön-kayıt satırı yok (B-4); "tetikli ayet" tanımı belirsiz (B-5); eşleştirme alanı net değil (B-6). Düzeltilmiş kart Ek 1'de.

Denetçi: bağımsız denetim, Mercek Oturum 25 gece, 2026-12-10. Kur'an üzerinde yeni ölçüm yapılmadı. Yalnız 2:189 ve 9:36 için lemma kontrolü yapıldı.

## 0. Otomatik denetimler
- `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0. **GEÇER.**
- `anahtar_denetim.py` (`PYTHONHASHSEED=0`, `betikler/` içinden): tabanla diff **4 satır**. Fark yalnız 2. satırda: "taranan 83806" (taban 83696). BOZUK 258 ve bozuk listesinin tamamı birebir aynı.
  Betik yalnız `.py` / `.json` tarıyor. Denetlenen commit (c2a55576) yalnız bir `.md` dosyası ekledi. Artış, taban tarihinden (12-09 13:48) sonra eklenen betiklerden geliyor (`betikler/okuma2/k_tetik_dondur.py`,
  `uyum.py`, `uyum_sinama.py`, `taban_morph_hiza.py`). Bu kartı engellemez. Tabanın yenilenmesi ayrı bir Seviye 1 iş.
- `boyut_denetim.py`: rc 0, uyarı yok.

## 1. Sayılar (bağımsız sayım)
Yöntem: `yanit_t1..t3.json` `metin` alanından JSON çözüldü, lemmalar NFC'ye çevrildi ve KZ2 A (diff `kozmolog_tarafi.liste`, 26) ile küme işlemi yapıldı. Ayrıca yönetici notundan sonra `tablolar/okuma2/k_tetik_listesi.json` (9bc96018…, 4da3b4f7) ile çapraz denetlendi.
| İddia | Bağımsız | Sonuç |
|---|---|---|
| t1 ajan 69, yalnız ajan 51 | 69, 51; diff `tekrarlar[0].yalniz_ajan` ile küme eşit; liste dosyasının `golge_liste` kümesiyle eşit | doğru |
| gölge sınıfı A1 8 / A2 8 / A3 23 / A4 12 | aynı (liste dosyası `sayimlar` da aynı) | doğru |
| seçilme 3/3 44, 2/3 4, 1/3 3 | aynı; 1/3: مَطْلَع، رَجْفَة، حِجَج | doğru |
| çoğunluk yalnız-ajan 78 = 48 ortak + 30 | aynı (eşik n ≥ 2/3) | doğru |
| gölgede olup çoğunlukta olmayan 3 (حِجَج، رَجْفَة، مَطْلَع) | aynı | doğru |
| 30'un hepsi A1, hepsi 2/3 "(2. ve 3. tekrar)" | 30/30 A1; 30/30 seçilme kalıbı tam olarak {t2, t3} | doğru |
| سَحاب KZ2'de | evet (A1) | doğru |
| KZ2 26 = A1 7 / A2 5 / A3 6 / A4 8 | aynı | doğru |

**Sayı dışı olgu hatası (taslak §7.1, satır 105):** "Bağlamda kozmik olmayan geçişler (ör. سَبْت "Sebt", ساعَة "kıyamet") … gölge geçişlerinde `tetik_gecerli` yoktur." ساعَة **KZ2 A4 tetik lemması**, gölgede değil.
Düzeltme: ساعَة örneği çıkmalı. Yerine gölgeden bir lemma konabilir, ör. غَد ya da yalnız سَبْت kalır. Kartta bu cümle yok, ama şema maddesi taslağı kaynak gösteriyor.

## 2. Örnek ayetler
- **Arapça:** Kart metni korpusun (`veri/kuran_veri.json`) **NFC biçimi**. Korpus NFC değil. Ham karşılaştırmada iki örnek de eşleşmiyor (9:36'da şedde / fetha sırası farklı), NFC'de baştan alınmış bölüm olarak birebir eşleşiyor.
  2:189'da baştaki ۞ yok; bu, md. 93c'deki okuyucu metni kuralıyla tutarlı. İki alıntı da ayetin **baş kısmı**. Kartta "…" ve "(ayetin başı)" yazmalı. Hafif bulgu.
- **Mealler: "bellekten" etiketi yerine depodaki meal kullanılabiliyor** (Okuma 1 meali):
  - 2:189 → `notlar/sure2_bakara_okuma.md` satır 9455 ve `notlar/okuma_metni.json` 2:189: "Sana hilâlleri soruyorlar. De ki: "Onlar insanlar ve hac için vakit ölçüleridir."" Kartla tek fark "hilâlleri"deki düzeltme işareti.
  - 9:36 → `notlar/okuma_metni.json` 9:36 `meal`: "Allah katında ayların sayısı, gökleri ve yeri yarattığı gün Allah'ın kitabında on ikidir; …". **Kartın meali farklı**: "günden beri" ve "on iki aydır" ifadeleri
    depodaki mealde yok. Özellikle "günden beri" metne bir yorum ekliyor. (**B-2**)
- **Tetik / erişilebilirlik (ham morph 742bfac5…; yalnız bu iki ayet; NFC):**
  - 2:189: 26 KZ2 lemmasından hiçbiri yok. Gölge geçişi 1 (2:189:3:2 أَهِلَّة). مِيقات gölgede değil; وَقْت 1/3 ile gölge dışı. → **erişilebilir**: doğru.
  - 9:36: KZ2 9:36:12:1 يَوْم, 9:36:14:2 سَماء, 9:36:15:3 أَرْض. Gölge 9:36:3:2 ve 9:36:8:1 شَهْر (2 geçiş). → **erişilemez**: doğru.
  - Düzeltilmiş katman (f0ab7100): 2:189'da düzeltme yok. 9:36'da tek düzeltme var (9:36:14:2 GEN → ACC), LEM değişmiyor. İki katmanda sonuç aynı.
  - Uyarı: 9:36'yı erişilemez yapan يَوْم'dur. يَوْم çok sık geçen ve sık sık "anlam dışı" (kıyamet günü) okunan bir tetik. Bkz. bulgu O-2.

## 3. "Erişilemez" mantığı ve `kacirilan` tanımı
Şema §3 (satır 103): "`kacirilan`: birim tetiklenmemiş ayet; ifade token aralığı". KZ2 B (`okuma2_tur2/kozmolog.md` satır 45): "tetiklenmemiş ayette … {yok / var + ifade + önerilen sınıf}".
Tetikli ayette `kacirilan` açılmadığı için "erişilemez" ayrımı **şemayla uyumlu** ve paydanın erişilebilir geçiş olması doğru. Kalan sorunlar:
- **B-5 (orta), satır 26 ve 36, §8 satır 121–122:** "tetikli ayet" "§8 kalıp / uç / 🜂 tetikleyicileri betiğinin çıktısı"ndan alınıyor. Bu betik üç tür tetik üretiyor: B3 tanım kalıbı, uç işareti ve 🜂.
  `kacirilan`ın birimi yalnız 🜂 bakımından tetiklenmemiş ayet. Tanımın "26 🜂 tetik lemmasından (`k_tetik_listesi.json` `tetikler: true`) en az birini taşıyan ayet; kalıp / uç tetikleri sayılmaz" diye yazılması gerekiyor.
  Yazılmazsa betik yazarı kalıp tetiklerini de sayabilir ve erişilemez geçişler şişer.
- **B-6 (orta; yönetici notu, temsilci T25-2 / denetim N5), satır 32 ve 121:** "NFC'lenmiş LEM = envanter anahtarı" yazıyor. Envanterde 609 anahtar NFC değil. Gölgedeki 4 lemmada (أَهِلَّة، خُنَّس، عَشِيَّة، كُنَّس)
  `envanter_anahtari` alanı NFC'den farklı. Eşleştirme ham anahtarla yapılırsa bu 4 lemma sessizce eşleşmez (2:189 örneğindeki أَهِلَّة de bunlardan biri).
  Düzeltme: "morph `LEM`'in NFC biçimi = `k_tetik_listesi.json` **`lemma`** alanı (NFC); `envanter_anahtari` kullanılmaz" yazılmalı. Betik denetimine şu satır eklenmeli: "4 NFC-dışı anahtarın her biri sentetik girdide eşleşir".
- **Satır 24:** `kaynak: ajan_t1` yazıyor, dosyada `"kaynak": "Q-26 ajan t1"` var. Gölge sınıf alanı `sinif_ajan_t1`, seçilme `secilme_sayisi` / `secilme_payda`. Madde metni bu alan adlarıyla yazılmalı.
  "Henüz üretilmedi" ifadesi eskidi (4da3b4f7 ile dondu).
- **O-1 (orta, §10-2'ye eklenmeli):** Ayet başına kaç K-kaydı olacağı (bir mi, birden çok mu) şemada yazılı değil. KZ2 B'deki {yok / var + ifade + önerilen sınıf} tekil okunabilir. Ayet başına tek kayıt olursa,
  iki ayrı yerde gölge geçişi bulunan ayette sıkı eşleşme yapısı gereği eksik sayar. Bu durumda G-3 sıkı sonucu ayet düzeyiyle birlikte okunmalı. Bu nokta şema dondurulurken kesinleşmeli; kartta değil, maddede bağımlılık olarak yazılmalı.
- **O-2 (öneri):** Erişilemez geçişlerin önemli bir kısmı, tetiği yalnız "anlam dışı" okunan lemmalardan gelen ayetlerde olabilir (يَوْم، ساعَة). Bu bir sayı olarak yazılabilir: G-2'ye ek satır olarak
  "tetikleri okuyucunun `tetik_gecerli` kaydında yalnız `anlam dışı` olan ayetlerdeki erişilemez geçiş, okuyucu başına". Zorunlu değil. Önceden yazılmazsa pilottan sonra eklenemez.
- **O-3 (hafif), §3.7:** `tetik` kategorisi için "0 değilse analiz durur" kuralı ham katmanda geçerli. Düzeltilmiş katmanda bugünkü `morph_duzeltme` (f0ab7100) yalnız bir yerde LEM değiştiriyor (4:105:10:1 رَأَى→أَرَى) ve bu lemma hiçbir listede yok.
  Bu yüzden katman farkı 26 + 51 lemmada yapı gereği 0. K-kaydı sınıflamasının hangi katmanda yapıldığı yine de yazılmalı (önerilen: ham, tetiklerle aynı katman).

## 4. Kart: seçenekler, eğilim, beyanlar, kota, Sade
- **B-1 (ağır), satır 164:** "**Eğilim:** matematikçi (c)". Yöneticinin eğilimi yok, satırın biçimi usule aykırı (CLAUDE.md "yöneticinin eğilimi"; Oturum 27 Dersler; rapor_q12 B-3). Matematikçi listeyi yazmadı ama
  tanımı yazdı. Doğru biçim: "Yönetici: yönetici belirleyecek · Matematikçi görüşü: (c), ikinci (b) — gerekçe".
- **B-3 (orta), satır 81, 89 ve 164:** "md. 98b pilottan sonra **tam bu kapsamı** ('+ ışık / atmosfer') yeniden soracak" ve "… kapsamı ile … A1 ölçüt belirsizliği sınırının **kesişimi**". Bu iki ifade olguyla çelişiyor.
  30 lemmanın yaklaşık yarısından azı hava olayı / atmosfer: kaba ayrımla ≈13 (مَطَر، بَرْق، رَعْد، غَمام، صاعِقَة، وابِل، وَدْق، مُزْن، غَيْث، صَيِّب، عارِض، بَرَد، إِعْصار). Kalanı su (≈6: سَيْل، طُوفان، مَوْج، نَهَر، يَمّ، يَنبُوع),
  yeryüzü şekli (≈9: أَوْدِيَة، واد، وادِي، ساحِل، شاطِئ، ثَرَى، رَواسِي، طَوْد، بَرّ) ve iki yer adı (أَحْقاف، جُودِيّ). Bu gruplama denetçinin kaba ayrımı, ölçüm değil.
  Su ve yeryüzü lemmaları 98b'nin (b) kapsamına değil, A1'in ("yer") yorumuna giriyor; bunu md. 130 sınırı "A1 ölçüt belirsizliği (pilot sonrası Seviye 2)" karşılıyor. Yani küme iki ayrı sorunun **birleşimine** yakın, kesişimine değil.
  Düzeltme: "kısmen md. 98b'nin (b) kapsamı (hava olayları), kısmen A1 ölçüt belirsizliği (su, yeryüzü)". Kart gövdesindeki "hava olayları ve yeryüzü şekilleri" ifadesi de buna göre genişletilmeli.
- **B-4 (orta), kartta yok:** (i) Açık ön-kayıt sayısı (E-1 dersi) yazılmamış. Bugün 1 (Okuma 2 şeması; md. 129 Aile 3 Aşama 1'i kapattı; sayım `OTURUM_2026-12-08_2_KAPANIS.md` satır 35). Madde bu ön-kayda girer, yeni ön-kayıt açmaz.
  (ii) Gerçek koşu kotası yazılmamış. Bu kart koşu başlatmıyor; betik pilottan sonra bir kez koşacak. Bunun "oturum başına 1 gerçek koşu" kotasına girip girmediği kartta bilgi olarak yazılmalı (§10-3; emsal md. 126c).
  (iii) Kuralların ne zaman önerildiği (E-3 dersi) yazılmamış: 1. tekrar birincil düzeyi md. 126a'da diff'ten **önce** belirlendi; gölge = 1. tekrar md. 130'da diff'ten **sonra** seçildi; çoğunluk eşiği diff'ten önce, planlanan R'den belirlendi;
  30'luk fark kümesi diff'ten sonra ortaya çıktı ve **tamamen 2. ve 3. tekrarın ortak seçimi**. Bu küme 1. tekrarın dar A1 okumasına bağlı; başka bir çekilişte farklı olurdu. Bu yük (c)'nin bedeli olarak kartta yazılmalı (E-4 dersi).
- **B-7 (orta), denge:** Kartın seçenek tablosunda artı / eksi yok. Bedeller yalnız matematikçi gerekçesinde, (c) lehine yazılmış. (a), (b) ve (c)'nin birer satırlık bedeli tabloya girmeli.
  Ayrıca üç seçenek de "Tanım bu kartta yazıldığı gibi" diye başlıyor: kullanıcının tanımın kendisini reddetme ya da erteleme yolu yok. Seviye 3 için bir **(d) ertele / tanım değişsin** seçeneği eklenmeli.
- **O-4 (hafif), satır 168:** "Yalnız okuma aracının pilotta **neyi kaçırdığını** … betimler". Bu ifade taslağın kendi §7.1'iyle çelişiyor (yüksek / düşük işaretlenme "kaçırma" anlamına gelmez). Şema maddesindeki "nasıl davrandığını betimler" ifadesiyle aynı yapılmalı.
  §4 G-6 başlığındaki "KZ2 tetiklerinin kaçırdıklarında" ifadesi de aynı nedenle "K-kayıtlarında" olmalı. §1 satır 17'deki "açıklanıyor" ifadesi "gölge geçişi içeriyor" olmalı.
- **Beyan:** "Tanım diff görüldükten sonra yazıldı" kartta var. Yeterli, ama B-4 (iii) ile genişletilmeli.
- **Sade satırı:** var ve anlaşılır. "51 kelime" yerine "51 lemma (kelime kökü/sözlük biçimi)" daha doğru. (c) cümlesi B-3'e göre düzeltilmeli.
- **Tek kart / kota:** Tek kart olarak sorulması, "tur başına ≤ 3 kart" kuralına uyuyor.

## 5. Şema maddesi (§8, satır 117–131) ile kart arasındaki tutarsızlıklar
1. Madde yalnız seçenek (c)'yi karşılıyor ("[seçenek (c) ise: …]"). (a) ve (b) için de hazır metin olmalı: (a) "78 lemmanın tamamı ikincil kol"; (b) köşeli parça silinir.
2. "Tetik çıktısına göre" (B-5) ve "NFC … gölge anahtarına eşit" (B-6) madde metninde de düzeltilmeli.
3. "Ne kanıtlamaz" bölümünde madde "nasıl davrandığını", kart "neyi kaçırdığını" diyor (O-4).
4. Madde kaynak olarak taslak dosyayı gösteriyor ("tanım md. [yeni], matematikçi `…TASLAK.md`"). md. 130 "ayrı dosya açılmaz" diyor. Maddede bulunmayan işlemsel ayrıntılar taslakta kalıyor: §3.7 kategori öncelik sırası, G-9'daki "boş" değeri, G-4'te 6 okumanın hiçbirinde işaretlenmeyen lemma listesi, §3.4 fark listesi.
   Bunlar ya maddeye alınmalı ya da taslak "işlemsel ek" olarak şemayla birlikte SHA ile dondurulmalı ve madde o SHA'yı anmalı. İkisi de yapılmazsa dondurulan metin eksik kalır.
5. Madde `kacirilan` kaynağını açıkça sınırlamıyor (§10-1). Kart da sınırlamıyor. İkisine aynı cümle eklenmeli: "yalnız pilot okuyucu kayıtlarındaki `kacirilan` alanı; `kacirilan` sınama ajanının yanıtları girmez".
6. Alan adları liste dosyasıyla eşlenmeli: `kaynak: "Q-26 ajan t1"`, `sinif_ajan_t1`, `secilme_sayisi`.

## 6. §10 açık noktaları: kartta mı, ayrı mı
- **§10-1 (`kacirilan`'ın iki kaynağı): Karttan önce yönetici kapatmalı, kartta bir cümleyle yazılmalı** (Ek 1'de var). md. 130'daki "`kacirilan` bulgularıyla" ifadesi iki türlü okunabiliyor, kullanıcı hangisini onayladığını bilmeli.
  Sınama ajanının yanıtları pilot dışı ve duyarlılık ölçümüne ait. Bunlar için (d) seçeneği önermiyorum: kotaya ve dengeye yük olur, matematikçi de önermiyor.
- **§10-2 (alt alan adları + O-1 kardinalitesi):** Ayrı ele alınmalı. Şema dondurma işi; maddede bağımlılık olarak yazılır, kullanıcıya sorulmaz.
- **§10-3 (kota): Kartta bilgi satırı olarak yer almalı** (B-4). Sayılıp sayılmayacağına yönetici karar verir. Emin olunamazsa bir üst seviyeye çıkar.
- **§10-4:** Kapandı (liste 4da3b4f7 ile dondu). Yalnız alan adları güncellenmeli.

## 7. Protokol notu
Düzeltilmiş katman kontrolü sırasında `morph_duzeltme.json`'da sûre 37'ye ait düzeltme satırlarının sayısı ve LEM içerip içermedikleri bir kez sayıldı. Bu bir araç tablosu özelliği, okuyucu verisi ya da metin ölçümü değil.
Değeri bu rapora yazılmadı ve tasarımda kullanılmadı.

## GEÇER için gerekenler
Zorunlu: B-1 … B-7 ve satır 105'teki ساعَة düzeltmesi; §5 madde 1–6. Önerilen: O-1 … O-4. Sayılarda düzeltme gerekmiyor. Düzeltmeden sonra kart ve madde için kısa bir fark (diff) teyidi yeter.

---

## Ek 1 — Düzeltilmiş kullanıcı kartı (birebir sorulabilir)

**Gölge karşılaştırmasının tanımı · Seviye 3 · tek kart**

**Ne karar veriliyor.** md. 130'da "(d) KZ2 + gölge liste" seçildi. Buna göre kozmologun 26 lemması tetik oldu. Kör ajanın 1. tekrarında bulunup kozmologun listesinde olmayan 51 lemma, tetiklemeyen
"gölge liste" olarak dondu (`tablolar/okuma2/k_tetik_listesi.json`, 4da3b4f7). Pilottan sonra bu liste okuyucuların `kacirilan` kayıtlarıyla ("tetiklenmemiş ayette fark edilen kozmik içerik") yalnız betimsel olarak karşılaştırılacak.
Bu kart o karşılaştırmanın **tanımını** soruyor: hangi sayılar raporlanacak, hangi eşleşme kuralı kullanılacak, çoğunluk listesi (78) de girecek mi. Eşik, test ve karar kuralı yok.
Karşılaştırılan `kacirilan`: yalnız pilottaki (sûre 37) iki okuyucunun kayıtlarındaki alan. Ayrı `kacirilan` sınama ajanının tüm metin örneklemindeki yanıtları bu karşılaştırmaya girmez.

**Ne zaman önerildi (beyan).** Bu tanım Q-26 diff'i görüldükten sonra yazıldı. 1. tekrarın birincil düzey olması md. 126a'da diff'ten önce belirlenmişti. Gölge listenin 1. tekrar olması md. 130'da diff'ten sonra seçildi.
Çoğunluk eşiği (3 tekrarın en az 2'si) diff'ten önce belirlenmişti. Aşağıdaki 30'luk küme ise diff'ten sonra ortaya çıktı.

**Tanımın özü.** Gölge geçişi: sûre 37'de morph lemmasının (NFC) liste dosyasındaki `lemma` alanına eşit olduğu kelime. Tetikli ayet: 26 🜂 tetik lemmasından en az birini taşıyan ayet (kalıp / uç tetikleri sayılmaz).
Tetiksiz ayetteki gölge geçişi **erişilebilir**dir: okuyucu orada `kacirilan` yazabilir. Tetikli ayetteki gölge geçişi **erişilemez**dir: orada `kacirilan` alanı açılmaz, bu geçişler yalnız sayı olarak yazılır. Oranların paydası erişilebilir geçişlerdir.

**Örnek (pilot dışı; Arapça korpustan (NFC), ayetin başı; meal Okuma 1 mealinden, `notlar/okuma_metni.json`).**
- **2:189** يَسْـَٔلُونَكَ عَنِ ٱلْأَهِلَّةِ ۖ قُلْ هِىَ مَوَٰقِيتُ لِلنَّاسِ وَٱلْحَجِّ … — "Sana hilâlleri soruyorlar. De ki: "Onlar insanlar ve hac için vakit ölçüleridir." …"
  أَهِلَّة (hilaller) gölge listede. Ayette 26 tetikten hiçbiri yok, bu yüzden okuyucu burada `kacirilan` yazabilir. Bu **erişilebilir** bir geçiştir ve sayılır.
- **9:36** إِنَّ عِدَّةَ ٱلشُّهُورِ عِندَ ٱللَّهِ ٱثْنَا عَشَرَ شَهْرًۭا فِى كِتَٰبِ ٱللَّهِ يَوْمَ خَلَقَ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ … — "Allah katında ayların sayısı, gökleri ve yeri yarattığı gün Allah'ın kitabında on ikidir; …"
  شَهْر gölge listede, ama ayet يَوْم، سَماء، أَرْض ile zaten tetikli. Bu yüzden `kacirilan` açılmaz. Buradaki iki شَهْر geçişi **erişilemez**dir, yalnız sayıları yazılır.

**Raporlanacak sayılar (kısaca).** Pilotta gölge geçişi (kelime / ayet / lemma) → erişilebilir / erişilemez ayrımı → her okuyucunun 1. tekrarında, erişilebilir geçişlerden kaçının `kacirilan` aralığına düştüğü
→ okuyucuların `kacirilan` kayıtlarından kaçının gölge lemması, kaçının başka bir şey (fiil, hava olayı, çok kelimeli ifade) içerdiği → sınıf (A1–A4) ve seçilme sayısına göre kırılım.
Oranların yanındaki güven aralığı yalnız ölçek göstergesidir; yorum, karar ve test yok. Gölge liste okuyuculara ve kör ajanlara gitmez. Sayım, pilot kayıtları kilitlendikten sonra donmuş bir betikle bir kez yapılır.
Rapor, pilot sonrası "kapsam yeniden" sorusuna (md. 98b) girdi olur.

**Çoğunluk listesi (78).** Ajanın üç tekrarından en az ikisinde seçtiği, KZ2'de olmayan 78 lemmanın 48'i gölge listede de var. Kalan 30 lemmanın hepsi ajanın A1 sınıfında ve hepsini yalnız 2. ve 3. tekrar seçmiş.
Bu 30 lemma hava olayları (yağmur, şimşek, bulut türleri), sular (nehir, deniz, sel), yeryüzü şekilleri (vadi, sahil) ve iki yer adından oluşuyor (betimleme, diff sonrası). Hava olayları kısmı md. 98b'nin pilottan sonra yeniden soracağı
"(b) + ışık / atmosfer" kapsamına, su ve yeryüzü kısmı ise A1 ölçüt belirsizliğine (md. 130 sınırı) giriyor.

| | Seçenek | Bedel |
|---|---|---|
| **(a)** | Tanım yukarıdaki gibi + **78'in tamamı** ikincil kol (bütün tablolar 78 için de) | 48 lemma iki kez sayılır; iki örtüşme oranı yan yana okunur ve birincili bulandırır. Artısı: çoğunluk md. 126a'da zaten ikincil düzeydi |
| **(b)** | Tanım yukarıdaki gibi; **yalnız 51**, çoğunluk raporlanmaz | md. 98b'nin pilot sonrası sorusu ve A1 belirsizliği için en ilgili 30 lemma hakkında sayı olmaz |
| **(c)** | Tanım yukarıdaki gibi + **yalnız fark kümesi (30)** ikincil kol (geçiş, işaretlenme ve `kacirilan` dökümünde ayrı satır) | 30'luk küme diff'ten sonra ortaya çıktı (78 − 51) ve tamamen 2. ve 3. tekrarın seçimi. 1. tekrar başka bir çekiliş olsaydı küme farklı olurdu; bir kol daha eklenir |
| **(d)** | Şimdi onaylama: tanım değişsin ya da ertelensin (hangi noktanın değişeceğini kullanıcı söyler) | Şema dondurma ve pilot bu madde olmadan bekler ya da madde pilottan sonra eklenemez |

**Kota ve kayıt.** Açık ön-kayıt sayısı bugün 1 (Okuma 2 şeması; Aile 3 Aşama 1 md. 129 ile kapandı). Bu madde o ön-kayda girer, yeni ön-kayıt açılmaz. Bu kart koşu başlatmaz. Sayım pilottan sonra kayıtlar üzerinde bir kez yapılır, ajan çağrısı yok.
"Oturum başına 1 yeni gerçek koşu" kotasına sayılıp sayılmayacağı: yönetici belirleyecek (emsal md. 126c).

**Eğilim.** Yönetici: yönetici belirleyecek · Matematikçi görüşü: (c), ikinci tercih (b). Gerekçe: bilgi taşıyan fark 30 A1 lemmasıdır. 48 ortak lemmayı ikinci kez saymak bilgi eklemez ve birincili bulandırır.
30 lemma pilottan sonra yeniden sorulacak iki konuya (98b (b) kapsamı ve A1 ölçütü) doğrudan girdi verir.

**Ne kanıtlamaz.** Gölge listenin doğru ya da yanlış olduğunu kanıtlamaz. Tetik listesinin duyarlılığını ölçmez (o ayrıca ölçülüyor). Sûre 37 sızıntısını ve Kur'an'a dair herhangi bir şeyi göstermez.
Erişilemez geçişlerde okuyucunun ne göreceği bu tasarımla bilinmez. Karşılaştırma yalnız bir okuma aracının (tetik listesi + okuyucu) pilotta nasıl davrandığını betimler.

**Sade:** Kozmologun listesi ayetleri işaretliyor. Kör ajanın fazladan bulduğu 51 lemma gizli bir yedek listede duruyor ve kimseye gösterilmiyor. Pilottan sonra bakacağız: okuyucular "burada kaçırılmış kozmik bir şey var"
dediğinde bu yedek kelimeleri mi gösteriyorlar, başka şeyleri mi? Yedek kelime zaten işaretli bir ayetteyse okuyucunun onu gösterme yolu yok; bunlar yalnız sayılır.
(a) ajanın sonraki denemelerinden çıkan 78'i de say · (b) yalnız 51'i say · (c) 51'i say, ayrıca ajanın 2. ve 3. denemesinin hava, su ve yeryüzü kelimelerini (30) ayrı satırda göster · (d) şimdi karar verme.

## Ek 2 — Şema maddesinde (§8 alıntısı) yapılacak değişiklikler
- "Gölge geçişi: sûre 37'de `LEM`'i (NFC) gölge anahtarına eşit kelime" → "Gölge geçişi: sûre 37'de morph `LEM`'inin NFC biçimi `k_tetik_listesi.json` gölge satırının `lemma` alanına (NFC) eşit olan kelime; `envanter_anahtari` kullanılmaz (4 lemmada NFC'den farklı)".
- "Geçiş, tetik çıktısına göre tetiksiz ayette ise" → "Geçiş, 26 🜂 tetik lemmasından (`tetikler: true`) hiçbirini taşımayan ayette ise (kalıp / uç tetikleri sayılmaz)".
- "(`tetikler: false`, 51 lemma, ajan 1. tekrar sınıfı ve seçilme sayısı)" → "(`tetikler: false`, `kaynak: "Q-26 ajan t1"`, 51 lemma, `sinif_ajan_t1`, `secilme_sayisi` / `secilme_payda`)".
- Şu cümle eklenir: "Karşılaştırılan `kacirilan`: yalnız pilot okuyucu A ve B kayıtları; `kacirilan` sınama ajanının yanıtları girmez."
- Şu cümle eklenir: "Ayet başına K-kaydı sayısı (tek / çok) şema dondurulurken kesinleşir; tek ise G-3 sıkı sonucu ayet düzeyiyle birlikte raporlanır."
- Seçenek (a) için ve (b) için ayrı metin yazılır (§5-1).
- "Ne kanıtlamaz" cümlesi kartla aynı tutulur.
- İşlemsel ek (§3.7 öncelik, G-4 liste, G-9 "boş", §3.4 fark listesi): ya maddeye alınır ya da taslak şemayla birlikte SHA ile donar ve madde o SHA'yı anar (§5-4).
- Betik denetim satırına şu eklenir: "4 NFC-dışı envanter anahtarlı lemma sentetik girdide eşleşir; kalıp / uç tetikli ama 🜂 tetiksiz sentetik ayet erişilebilir sayılır".

---

## Ek — md. 131 işleniş teyidi

**Hüküm: KALIR.** Düzeltmeler kısa ve yalnız belge düzeyinde. Sayılar, betik ve bayt eşitliği doğru. Kalma nedenleri: K-1 (pilottan önce yapılması gereken körlük denetimi, pilottan sonra koşan betiğin satırına yazılmış) ve
K-2 (G-2b maddede kullanıcı kararı gibi duruyor; geri alma talimatı da eksik). Düzeltmeden sonra kısa bir fark teyidi yeter.

Denetçi: bağımsız denetim, Mercek Oturum 25 gece. Denetlenen commit 6029bc63 (HEAD~1 = f380ff31). Kur'an üzerinde ölçüm yapılmadı. Yalnız küme işlemi ve dosya karşılaştırması yapıldı.

### 1. Şema 1.1.2 → 1.1.3 (`git diff HEAD~1 HEAD`)
- SHA'lar: 1.1.2 f91bb470 → 1.1.3 68a25d8a. Taslak 0df88b04 → cb7cc2c1. Betik 51fa9a3f, JSON d4ec5f29. Hepsi iddiayla aynı. **GEÇER.**
- numstat 47+ / 1−. Silinen tek satır durum satırı. `--word-diff` sonucuna göre bu satırda da yalnız sürüm (1.1.2 → 1.1.3), "ve 131" ve 1.1.3 tarih parçası değişmiş, başka sözcük silinmemiş.
  Hunk yerleri şöyle: satır 3 (durum), 272–314 (§6, `kacirilan` duyarlılığı maddesinden sonra), 359–360 (§8), 430 (§9). §0–§5, §7, §10–§12'ye dokunulmamış. **GEÇER.**
- Şema §6 maddesi (43 satır) ile taslak §8 madde bloğu karşılaştırıldı: bayt bayt eşit, şemada tek geçiş, iki dosya da NFC. **GEÇER.**
- md. 131 ile çelişki: seçenek (c) doğru işlenmiş. 51 birincil. 30 ikincil kolda yalnız G-1, G-2, G-3 ve G-5 `fark30` satırı var; bu, kartın "geçiş, işaretlenme ve `kacirilan` dökümünde ayrı satır" sözüyle örtüşüyor. Ayrı tabloda tutuluyor, toplanmıyor.
  `kacirilan` sınama ajanı dışarıda, kota cümlesi var. Seçimle çelişen ifade yok. Tek istisna G-2b (bkz. §4).
- Hafif (H-1): durum satırının "Bağlayıcı: md. 83–89, 92–105" kısmı güncellenmemiş. 131 (ve 125) eklenmeli.

### 2. `golge_fark30.py` → `golge_fark30.json`
- İki koşu `/tmp` cwd'sinden yapıldı (`--cikti /tmp/gf{1,2}.json`). İkisi de d4ec5f29ad1d…cab50 verdi ve depodaki dosyayla eşit. cwd bağımsız, sınama 10/10. **GEÇER.**
- Girdi kilitleri: diff 073dc5244cfc…, liste 9bc96018638e…, envanter 9c79c3ac89f9… tam 64 haneli SHA ile betikte, uyuşmazlıkta `dur`. Dosyaların bugünkü SHA'ları eşit. JSON `betik_sha256` 51fa9a3f… doğru. **GEÇER.**
- Bağımsız türetim (betik kullanılmadan, iki yoldan):
  (i) diff `toplu.cogunluk.yalniz_ajan` NFC (78) − liste `golge_liste.lemma` (51) = 30. Dosyanın `fark_kumesi` kümesiyle eşit.
  (ii) Ham `yanit_t1..t3.json` `metin` → `secilen` çözüldü. KZ2 26 çıkarıldı (diff `kozmolog_tarafi.liste` = liste dosyasının tetik kümesi). n ≥ 2 → 78, t1 → 51, fark 30. Aynı küme çıktı.
  30'un hepsi t1'de yok, t2 ve t3'te var, iki tekrarda da A1. 48 ortak. Gölgede olup çoğunlukta olmayanlar: حِجَج، رَجْفَة، مَطْلَع. Tetikle kesişim boş. **GEÇER.**
- NFC-dışı ham envanter anahtarı: gölgede 4 (أَهِلَّة، خُنَّس، عَشِيَّة، كُنَّس), fark kümesinde 1 (صَيِّب). Toplam 5. Envanterden bağımsız sayıldı. JSON `nfc_olmayan_envanter_anahtari` = 1. **GEÇER.**
- Hafif (H-2): taslak §5 satır 118–119 "betik ayrıca … gölge = diff t1 … sınar (10/10)" diyor. Gölge = t1 denetimi `dur` ile yapılıyor ve 10 sınamanın içinde değil. Sayı doğru, cümle kaba.

### 3. Önceki bulgular (madde madde)
| Madde | Yer | Hüküm |
|---|---|---|
| B-5 tetikli ayet | madde "Tetikli ayet"; taslak §2, §3.2 | **GEÇER** (26 🜂, kalıp / uç sayılmaz, tetikleyici 🜂 çıktısıyla eşit değilse durur) |
| B-6 eşleşme alanı | madde "Gölge geçişi"; taslak §3.1 | **GEÇER** (`lemma` NFC; `envanter_anahtari` kullanılmaz; 4 + 1 doğru) |
| ساعَة → غَد | taslak §7-1 | **GEÇER** (غَد ve سَبْت gölgede ve tetik değil; ساعَة tetik; düzeltme notu var) |
| Ek 2-1 `lemma` alanı | madde | **GEÇER** |
| Ek 2-2 26 🜂 | madde | **GEÇER** |
| Ek 2-3 alan adları | madde "Girdiler" | **GEÇER** (`kaynak: "Q-26 ajan t1"`, `sinif_ajan_t1`, `secilme_sayisi` / `secilme_payda`) |
| Ek 2-4 `kacirilan` kaynağı | madde "Girdiler" (kalın) | **GEÇER** |
| Ek 2-5 K-kaydı sayısı (O-1) | madde "K-kaydı" | **GEÇER** |
| Ek 2-6 (a)/(b) metni | — | **GEÇER** ((c) seçildiği için konusuz) |
| Ek 2-7 "Ne kanıtlamaz" | madde son paragraf | **GEÇER** (kart cümleleri + md. 53d; içerik aynı) |
| Ek 2-8 işlemsel ek | madde "K-kaydı kategorisi", G-4, G-9, "Katman", "Zaman ve kota" | **GEÇER** (ikisi birden; çelişkide madde geçerli) |
| Ek 2-9 betik denetim satırı | şema §8 `golge_karsilastirma.py` | **GEÇER** (5 NFC-dışı lemma; kalıp / uç tetikli, 🜂 tetiksiz ayet erişilebilir) |
| §10-1 | taslak §1, §10-1; madde | **GEÇER** |
| O-3 katman | madde "Katman" | **GEÇER** |
| O-4 ifadeler | taslak §1, G-6, madde | **GEÇER** |
| O-2 → G-2b | madde, taslak §4 | **KALIR**: bkz. §4 |

### 4. G-2b: sapma mı, izinli tamamlama mı (görüş)
- **Olgu.** md. 131'in "Gereği" satırı şöyle: "denetim Ek 2 düzeltmeleri + (c) metni işlenir". O-2 Ek 2'de değil, benim "Önerilen" listemdeydi. Kullanıcının gördüğü kartın sayı listesinde de yok. md. 130'a göre hangi sayıların raporlanacağı Seviye 3 tanım içeriği.
  Yani G-2b'yi eklemek ne yöneticinin ne matematikçinin karar verebileceği bir **tamamlama**. Bu bir kullanıcı kararı gerektiriyor.
- **Sapma değil.** Henüz donmuş bir şey yok. Şema TASLAK, ölçüm de yapılmadı. Ekleme diff sonrası ama pilot öncesi. O-2'nin gerekçesi ("önceden yazılmazsa pilottan sonra eklenemez") ve geri alınabilir olması, taslakta durmasını meşru kılıyor.
- **Şema dondurma kartında gösterilmesi yeter mi?** Koşullu evet. Bugünkü hâliyle hayır:
  - **K-2a:** Madde başlığı "md. 131, kullanıcı: (c) …" diye başlıyor. G-2b satırı yalnız "kartın kısa sayı listesinde yoktu, … ayrıca gösterilir" diyor. Donmuş metni okuyan biri G-2b'yi kullanıcı kararı sanabilir.
    Düzeltme: iki dosyada da (madde ve taslak §4 satırı) "**(öneri; kullanıcı onayı bekliyor, Seviye 3 — şema dondurma kartında tek madde olarak sorulur)**" etiketi olmalı. Madde bayt eşitliği korunmalı.
  - **K-2b:** KUYRUK notu "yalnız o cümle ve taslak §4 G-2b satırı silinir" diyor. Bu eksik. G-2b şu yerlerde de geçiyor: şema §8 `golge_karsilastirma.py` satırı "(+ G-2b)", taslak §2 okuyucu kayıtları satırı ("(G-2b için) `tetik_gecerli` okunur"; bu, girdi kapsamını genişletiyor), §3.2 O-2 notu, §7-7, §8 tablo satırı ve §10-5.
    Silme talimatı bu yerlerin hepsini saymalı. Yoksa silindiğinde artık izler kalır.
  - **K-2c:** KUYRUK notunun bir Q numarası yok. Notun Q-numaralı kuyruk maddesine çevrilmesi gerekiyor: örnek ayet (9:36; يَوْم tetiği), (a) tut / (b) çıkar seçenekleri ve yönetici eğilimi ile. Böylece dondurma kartında ayrı ve örnekli sorulur, toplu onaya gömülmez.
  - Hafif (H-3): G-2b "ayetteki bütün 🜂 tetikleri … `tetik_gecerli` kaydında" diyor. Bu, `tetik_gecerli`nin tetik başına tutulduğunu varsayıyor. Şema §3 bu alanın kardinalitesini yazmıyor (ayet başına mı, tetik başına mı). `belirsiz` değerinin nasıl sayılacağı da yazılı değil.
    Bu nokta O-1 gibi "şema dondurulurken kesinleşir" bağımlılığına eklenmeli.

### 5. §8 betik satırları ve denetim ölçütleri
- `golge_fark30.py` satırı: iddialar doğru (bkz. §2). **GEÇER.**
- **K-1 (orta):** Şema §8 `golge_karsilastirma.py` satırının denetim sütununun sonunda "paket denetimi: `golge_liste` / `fark_kumesi` lemmalarına ait işaret / ön-dolgu satırı 0" yazıyor. Bu betik **pilot kilidinden sonra** koşuyor. Körlük denetiminin ise paketler okuyuculara gitmeden **önce** yapılması gerekiyor.
  Taslak §6-1 bunu doğru yerde istiyor ("§8 paket denetimine bir satır"). Ama şemada bu denetim pilot sonrası betiğin satırına yazılmış.
  Ayrıca taslak §8'deki aynı tablo satırında bu cümle yok, yani şema §8 ile taslak §8 tablo satırı birbirinden farklı. (Değişiklik özetindeki bayt eşitliği iddiası yalnız madde içindi ve doğru. Tablo satırları için öyle bir iddia yok.)
  Düzeltme: cümle `okuma2_girdi.py` satırının denetim sütununa (izin listesi taraması yanına) taşınmalı ve iki dosyada aynı yazılmalı.
- Hafif (H-4): "tetikli ayet kümesi tetikleyici 🜂 çıktısıyla eşit" denetimi, §8 "kalıp / uç / 🜂 tetikleyicileri" betiğinin çıktısında türün ayrı işaretlenmesine bağlı. Bu, o satırın denetimine "tür alanı (kalıp / uç / 🜂) ayrı" diye eklenmeli.
- Ölçütler (sentetik kayıtla birebir beklenen sayılar; NFC / NFD; 5 lemma; kalıp / uç tetikli, 🜂 tetiksiz ayet; `tetik` kategorisinde durma; iki koşu aynı SHA): yeterli. Bir eksik var: G-2b kalırsa `tetik_gecerli` = `anlam dışı` / karışık / `belirsiz` sentetik ayetleri de bu ölçütlere eklenmeli.

### 6. Otomatik denetimler ve kayıt
- `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0. **GEÇER.**
- `anahtar_denetim.py` (`PYTHONHASHSEED=0`, `betikler/`): taban farkı yalnız 2. satır. "taranan 83827" (taban 83696), BOZUK 258 aynı, bozuk listesi birebir.
  HEAD~1 worktree'sinde aynı betik 83806 verdi (önceki denetimdeki değer). +21'in tamamı bu commit'in iki `.py` / `.json` dosyasından geliyor. **GEÇER.** Taban yenileme hâlâ ayrı bir Seviye 1 iş.
- `boyut_denetim.py`: rc 0.
- Commit eksiksizliği: değişen 6 dosyanın hepsi 6029bc63'te. Çalışma ağacında yalnız `notlar/denetim_okuma_sonu/rapor_q27_kart.md` izlenmiyor. Bu işle ilgisi yok, ama yöneticinin bilmesi gerekir.
- Değişiklik özeti (`GOLGE_md131_DEGISIKLIK.md`): eşleme tablosu taslakla tutarlı. "Değişmeyen §0–§5, §7, §10–§12" iddiası diff ile doğrulandı.

### GEÇER için gerekenler
Zorunlu: K-1 (paket denetimi cümlesi `okuma2_girdi.py` satırına; iki dosyada aynı); K-2a (G-2b "öneri, onay bekliyor" etiketi; madde bayt eşitliği korunur); K-2b (KUYRUK silme talimatı bütün yerleri sayar); K-2c (G-2b Q-numaralı, örnekli kuyruk maddesi).
Önerilen: H-1 … H-4. Düzeltmeden sonra kısa bir fark teyidi yeter: şema ve taslakta yalnız bu satırlar değişmeli, madde bayt eşitliği yeniden sınanmalı.
