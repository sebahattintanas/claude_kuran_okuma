# Denetim — K-A4 (Q-54 dış bağlam desenleri), K-A5a / K-A5b (`tetik_gecerli` birimi, `belirsiz`, K-kaydı sayısı), K-A6 (`vakif` okuyucu alanı) kart taslakları

**Hüküm: dördü de KALIR.** Olgu ve sayı iddialarının büyük çoğunluğu doğru çıktı (§1). KALIR'ın nedenleri: bir kartta yanlış oturum beyanı ve yanlış sayı (K-A4); bir "kod değişmez"
iddiasının sentetik sınamada çürümesi ve Seviye 3 içeriğin Seviye 2 karta girmesi (K-A5a, K-A5b); bir sayım etiketinin yanlış olması, mevcut bir alanın seçeneklerde unutulması ve
eğilimdeki seçeneğin iki alt seçenek taşıması (K-A6). Düzeltilmiş, birebir sorulabilir kartlar Ek 1–Ek 4'te.

| Sıra | Kart | Seviye | Tur | Ek |
|---|---|---|---|---|
| 1 | **K-A4** dış bağlam desenleri | 2 | bu tur | Ek 1 |
| 2 | **K-A5a** `tetik_gecerli` birimi + `belirsiz` (iki alt soru, tek kart) | 2; alt soru 2 (c) seçilirse 3 | bu tur | Ek 2 |
| 3 | **K-A6** `vakif` adayının okuyucu alanı | 3 (tek tek, örnekli) | bu tur | Ek 3 |
| 4 | **K-A5b** ayette kaç K-kaydı | **3** (md. 130; taslak 2 diyordu, B-12) | sonraki tur, Q-57 ile yan yana | Ek 4 |

Denetçi: bağımsız denetim, Mercek Oturum 28 (2026-12-11). HEAD cf4c3d67; şema çalışma ağacında 1.1.7 (SHA-256 6c33baf9…; HEAD'deki 1.1.6: 3bf2d301…). Kur'an üzerinde test yok,
API çağrısı yok. Bütün sayımlar **sûre 37 hariç** yapıldı. Sûre 37 okunmadı. Betikler yalnız scratchpad'de; depoda hiçbir dosya değişmedi (bu rapor dışında).

## 0. Otomatik denetimler
- `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0. Geçti.
- `anahtar_denetim.py` (`betikler/`, `PYTHONHASHSEED=0`): tabanla tek fark 2. satır ("taranan 83827", taban 83696). BOZUK 258 = 258. Bu, `rapor_ka2_ka3_kart.md` §0'daki farkın aynısı; yeni fark yok.
- `boyut_denetim.py`: çıktı vermedi. Bu tur okuma metni değişmediği için konu dışı.
- Kart dosyaları izlenmiyor (untracked). Çalışma ağacında başka bir hattın değişiklikleri var (`kor_api.py`, şema, `PILOT_KRITIK_YOL.md`). Commit'te bu rapor onlardan ayrı tutulmalı.

## 1. İddia–kanıt (bağımsız yeniden üretim)

| İddia | Kart | Sonuç |
|---|---|---|
| Vakıf işaretleri, 37 hariç: ۘ 22, ۗ 602, ۚ 1 967, ۖ 1 675, ۙ 68, ۛ 12 (6 ayet, hep çift), ۜ 7; toplam 4 353, 2 628 ayet; 4 351 ayrı token, 2 bitişik; 6 054 ayet, 113 sûre; kelime arası boşluk 70 515 | K-A6 §1.3 | **Sayılar birebir doğru** (`metin_taban.tum_ayetler("ana")`, kod noktası taraması; boşluk = morph kelime − ayet = 76 569 − 6 054). Mu'ânaka ayetleri: 2:2, 2:195, 5:26, 5:41, 7:172, 14:9 |
| "ۜ sekte … 7" | K-A6 §1.3 | **Yanlış etiket.** U+06DC (küçük yüksek sîn) 7 yerde var, ama 2'si sekte değil: 2:245 وَيَبْصُۜطُ ve 7:69 بَصْۜطَةًۭ'da ص yerine س okunuşunu gösteren harf işaretidir (kartın "2'si bitişik" dediği ikisi bunlar). Sekte 5 (18:1, 36:52, 69:28, 75:27, 83:14) |
| "Hiçbir işaret ayetin ilk ya da son tokenı değildir (0 / 0)" | K-A6 §1.3 | **Kısmen yanlış.** Vakıf işaretleri (U+06D6–06DB) için doğru (0 / 0). ۜ 2 ayette son tokendır: 18:1 (عِوَجَا ۜ), 69:28 (مَالِيَهْ ۜ). (b) seçeneğinin dayandığı "konum çakışması sıfır" yalnız vakıf işaretleri için geçerli. Bu kartın sonucunu değiştirmiyor |
| 2:2 kelime numaraları 1–7; 3:7:32:1 وَ `REM` | K-A6 §2, §1.2 | Doğru (`veri/morph.txt`) |
| بدر 3:123, حنين 9:25, يثرب 33:13, مكة 48:24, بكة 3:96, الفيل 105:1, قريش 106:1, الروم 30:2, الإفك 24:11 (birer ayet) | K-A4 bilinmesi gereken 4 | Kartın normalleştirmesiyle (hareke ve U+0670 silinir, ٱأإآ → ا, önek و ف ب ل ك) **doğru**. Kart sayımın 37'yi kapsayıp kapsamadığını yazmıyor; 37 hariç sayım aynı sonucu veriyor |
| المدينة 14, الأحزاب 10, الفتح 6, أحد ≥ 32, رضوان 8, النزول 0, DB-3'ün öteki adları 0 | aynı | Doğru (أحد tam token 29, önekli 32; رِضْوَٰن iskeleti U+0670 silinince رضون) |
| "ٱلْعَقَبَة (sarp yokuş) 6 ayet" | aynı | **Yanlış.** 6 ayetin 4'ü عَٰقِبَة "akıbet" (7:128, 11:49, 20:132, 28:83). Kartın normalleştirmesi U+0670'i (üstün elif) sildiği için bu sözcük العقبة'ya düşüyor. "Sarp yokuş" yalnız 90:11, 90:12'de geçiyor. Tasarım sonucu B-3'te |
| 1227 tetikli ayet; 416 (%33,9) ≥ 2 tetik; dağılım 811 / 300 / 74 / 26 / 16; 96 ayette aynı lemma ≥ 2; 1838 tetik kelimesi; gölge ≥ 2 kelime 20 ayet (uzaklık 1 → 17, 2 → 3); gölge + fark 30 ayet, uzaklık ≥ 3 olan 6 (2:265, 2:266, 3:198, 13:13, 20:39, 31:32) | K-A5 §0.3, Ek B | **Birebir doğru** (`k_tetik_listesi.json` 26 / 51, `golge_fark30.json` 30; morph `LEM` NFC; 37 satırları atlandı) |
| 13:13 رَعْد (k = 2) ve صاعِقَة (k = 8) fark 30'da, 9:36 شَهْر gölgede; tetik konumları 12, 14, 15 | K-A5 | Doğru |
| Ek A sentetik betik çıktısı (S1 / S2 tablosu, G-2b 1/1, 0/1) | K-A5 | `PYTHONHASHSEED=0` ile koşuldu. **Tablo birebir aynı** |
| K-A5b sentetik (0,667 / 0,500; K-kaydı 8 / 6) | K-A5 | Elle yeniden sayıldı. Doğru |
| `belirsiz` ad çakışması (0.2-4) | K-A5 | **Doğrulandı**, ek bir sonucu da var (§3, B-9) |
| Örnek ayetlerin Arapçası | hepsi | 3:123, 9:36, 13:13, 2:2 tam ayet; 8:41, 3:153, 3:7 parça. Hepsi `veri/kuran_veri.json` NFC ile eşit. Hiçbiri sûre 37'den değil |
| Mealler | hepsi | `notlar/okuma_metni.json` (Claude'un çalışma çevirisi, Diyanet değil) ile birebir. **İstisna:** K-A6'daki 2:2'nin ikinci okuyuşunun meali ("… onda sakınanlar için hidâyet vardır") dosyada yok; dilbilimcinin bu kart için yazdığı çeviri ama öyle etiketlenmemiş (B-15) |
| `tablolar/nuzul.json` uyarı dizgesi; okuyan betikler `defter3.py`, `dikey/insan_yigin.py` | K-A4 | Doğru |
| §5 "≥ 40 enjeksiyon, 9 tür eşit" ile 11 tür çelişiyor | K-A4 | **Gerçek.** 1.1.7 sat. 263–266'da 11 tür sayılıyor ((1)–(9) numarasız, (10), (11)); §8 sat. 443 "11 tür, tür başına ≥ 4". "≥ 40" kendi başına yanlış değil (44 ≥ 40), ama "9 tür eşit" eskimiş. Seviye 1 belge düzeltmesi önerisi uygun: "11 tür, tür başına ≥ 4 (en az 44)". Temsilci onayına diff ile gider |

## 2. Bulgular — K-A4 (Q-54)
- **B-1 (zorunlu) Beyan oturumu yanlış.** Kart "Mercek Oturum 25 gece, 2026-12-11" diyor. Dosyanın zamanı 07:47, yani "Mercek Oturum 28" commit'inden (07:38) sonra. Düzeltme: "Mercek Oturum 28".
- **B-2 (zorunlu) "§5'te tür numarası 12 yazılı" yanlış.** 1.1.7 §5'te 12 yok. "12. tür" kuyruk Q-54 (a)'da ve §12-10'da geçiyor. §12-10, 1.1.7'de ikinci okumayı yazdı: md. 135 alanı yeni tür değil, hedef alan. Bu okumayla yeni tür 12. olur; 13 ancak §12-10 tersine kapanırsa söz konusu. Düzeltme: "Numara §12-10'un kapanışına bağlı (1.1.7 okumasıyla 12)".
- **B-3 (zorunlu, tasarım) Normalleştirme U+0670'i siliyor.** Bu yüzden عَٰقِبَة (akıbet) العقبة ile, رِضْوَٰن ise standart yazımlı رضوان ile eşleşmiyor (iskeleti رضون oluyor). Çıktıdaki "metin içi" ayrımı da bundan etkileniyor. Örnek: 7:128'i içeren bir çağrıda okuyucu "Akabe biatı" yazarsa iz "metin içi" sayılır. Öneri (seçenek değil, ortak çekirdeğe teknik düzeltme): `kuran_karsiligi` eşleştirmesi yüzey iskeletiyle değil, çağrı metnindeki tokenların ham morph `LEM`'iyle (NFC) yapılsın. Yüzey kalacaksa U+0670 → ا dönüşümü öteki işaretler silinmeden önce yapılsın. Not: U+0670 → ا ile önek soyma birleşince وَٰحِد da احد'a düşüyor (32 → 50 ayet). Yüzey yöntemi kırılgan; LEM yolu daha temiz.
- **B-4 (zorunlu) Kullanıcının neyi onayladığı belirsiz.** Kart "liste kapalı, şemayla donar" diyor, ama listede eksik var ("… sonra indi"; kartın kendi notu 1). Kullanıcı ya yaklaşımı ve grupları onaylar ya da listeyi sözcüğü sözcüğüne onaylar. Düzeltilmiş kartta ilki yazıldı: maddeler K-A13'e kadar uzman ve denetçi düzeltmesine açık, K-A13'te SHA ile donar. "… sonra / önce indi" DB-2'ye eklendi.
- **B-5 (zorunlu) Sayımın 37'yi kapsayıp kapsamadığı yazılmamış.** Denetçinin 37 hariç sayımı aynı sonucu verdi. Kartta "37 hariç" yazmalı.
- **B-6 (orta) Kapsam görünür değil.** Kart çıktı tarafına yeni bir rapor satırı ekliyor (pilot §6 "dış bağlam izi oranı" ve Okuma 1 meali tabanı). Bu yalnız "Gereği"nde geçiyor. Kullanıcının seçenek tablosunda görmesi gerek; düzeltilmiş kartta bilinmesi gereken 4'e alındı. Kuyruktaki ilk metin "çıktıda yasak desen" diyordu, taslak bunu "sayılır, reddedilmez" yaptı. Bu değişiklik de görünür yazıldı.
- **B-7 (orta) "Metin içi" ayrımı sûre sonu çağrısında (S, md. 139) tanımsız.** Kart yalnız blok çağrısını tanımlıyor. Öneri: S çıktısında "metin içi" = adın sûrenin herhangi bir ayetinde geçmesi. Kartın denetime notu 2'ye denetçi görüşü: "o çağrıda gönderilen metin" (blok + bağlam) birimi doğru. Okuyucunun gördüğü metinde geçen ad dış bilgi sayılamaz.
- **B-8 (hafif)** Eğilim satırında yönetici eğilimi kuyruktan dolu geliyor. İstenen biçim "yönetici yazacak". B-7 dersi uyarınca metin tarihçinin hem desen listesini hem (d)'yi yazıp (a)'ya eğilim bildirdiği tek cümleyle beyan edilmeli. Beyan dağınık hâlde var, tek cümle eksik.
- **B-9a (hafif)** مؤتة hemzesiz yazılırsa (موتة) 44:56 ٱلْمَوْتَةَ ile çakışır. Normalleştirme ؤ'yu katlamıyor, sorun yalnız hemzesiz girdide çıkar. Liste notuna yazılmalı.
- Seçenekler ayrışık: (a) ile (b) yalnız enjeksiyon + kanarya kadar farklı, (c) yok, (d) erteleme. Aynı seçenek iki adla yok. Bedeller dürüst. Seviye 2 doğru (şema tanımı; `kor_api.py` eki Seviye 1 araç işi). "Sade:" uygun. Örnek ayet 3:123 ve karşı örnek 8:41 doğru.
- Denetime not 4 (37'ye özgü öğe): DB-1…DB-4 listesinde 37'ye özgü bir ad görmedim (37'yi okumadan, listenin genel siyer adlarından oluştuğuna bakarak). Kesin tarama `kural_ozeti_denetim.py` listeleri donunca yapılır.

## 3. Bulgular — K-A5a / K-A5b
- **B-9 (zorunlu) `belirsiz` ad çakışması sentetik sınamayla doğrulandı.** `uyum.py` v0.2'nin `alan_kol_uyumu` ve `tek_esle` işlevleri doğrudan çağrıldı (8 birim, 2 okuyucu). Değer kümesinde düz `belirsiz` varsa:
  - birincil kolda A'nın `belirsiz`'i ile B'nin `belirsiz_okuyucu`'su uyuşma sayılıyor (n = 8, k = 4, Po 0,875);
  - `ikincil_ayri` kolunda üçü ayrı kategori (k = 6, Po 0,625);
  - gözlenmese de düz `belirsiz` k'ya giriyor (k = 4; `belirsiz_*` yazımında k = 3).

  Kartın 0.2-4 iddiası doğru. **Ek sonuç (kartta yok):** §6 başarı eşiği (2) "`belirsiz_*` ≤ %15", `uyum.py` sat. 845'te `startswith("belirsiz_")` ile sayılıyor. Düz `belirsiz` ya da `tetik:belirsiz` bu orana **girmiyor**. Alt soru 2 (b)'nin bedeline eklenmeli: alanın kendi `belirsiz`i eşik (2)'ye girecek mi, ayrıca karar gerekir.
- **B-10 (zorunlu) "(a) + (a) seçilirse `uyum.py` kodu değişmez" iddiası koşullu olarak yanlış.** `birim_degerleri` öğe anahtarını tek bir alandan okuyor (`o.get(alan["anahtar"])`). Kart iki alan öneriyor: adayda `aday_id`, el ekinde token adresi. El ekinde `aday_id` null olduğu için anahtar `"None"` oluyor. Sınamada iki el ekli öğe birbirini sessizce ezdi. `main`'deki yineleme denetimi de (sat. 779–788) ikinci el ekini görünce önkoşul ihlaliyle uyumu durdurur. Kod değişmeyecekse kayıt şemasına **tek bir öğe anahtarı alanı** girmeli (ör. `oge_anahtar` = `aday_id` ya da `<birim_no>:k`); öteki yol v0.3. "Gereği"ne yazılmalı.
- **B-11 (zorunlu, seviye) G-2b sayım kuralı Seviye 3 içerik.** md. 130: gölge karşılaştırmasında "hangi sayılar raporlanır" Seviye 3 tanım içeriğidir. Q-57 aynı gerekçeyle Seviye 3. Alt soru 2'nin G-2b sütunu yeni sayılar getiriyor: (a)'da katı ve geniş iki sayı, (c)'de "bilinmiyor" sayısı, "Gereği"nde "ret içeren ayet sayısı". Bunlar Seviye 2 bir kartta karar olarak sorulamaz. Düzeltme: K-A5a yalnız alan tanımını ve uyum hesabını sorsun. G-2b'de `belirsiz`in nasıl sayılacağı Q-57 kartına (Seviye 3, K-A13 ile) taşınsın; K-A5a'nın cevabı orada varsayılanı verir. Bilgi olarak kartta kalabilir. Alt soru 1'in G-2b sütunu yalnız betimleme olduğu için kalabilir.
- **B-12 (zorunlu, seviye) K-A5b Seviye 3 olmalı, Seviye 2 değil.** (a) G-5'e ayet düzeyi sayı, (b) aralık genişliği betimlemesi ekliyor. İkisi de md. 130 anlamında yeni raporlanan sayı. **O-1 çelişkisi:** `rapor_golge_kart.md` §6 "§10-2 + O-1 … kullanıcıya sorulmaz" diyordu. Bu sınıflama md. 130'un "hangi sayılar raporlanır Seviye 3" hükmüyle çelişiyor; sentetik örnek de seçimin G-3 sıkıyı 0,500 ile 0,667 arasında oynattığını gösteriyor. Denetçi sınıflamasını geri çekiyorum. Kritik yolun karta çıkarması doğru, seviyesi 3. Kayıt (Seviye 1): `rapor_golge_kart.md` §6'nın bu maddesi bu raporla geçersiz. Şema §6 "K-kaydı" cümlesindeki "şema dondurulurken kesinleşir" ifadesine "(kullanıcı kartı K-A5b, Seviye 3)" eklensin.
- **B-13 (hafif) Kaynak alıntısı.** 0.2-1'de KZ3 §3'ün "tetik lemma düzeyinde kalır" cümlesi `k_tetik` listesinin dizge düzeyi için söylenmiş, `tetik_gecerli`nin birimi için değil. KZ2 B'nin örneği ise (`k_tetik` سَماء@1; `tetik_gecerli` kozmik) konum düzeyinde. (c)'nin kaynağı olarak KZ2 B tablosundaki "her lemma için" ifadesi kalabilir; KZ3 §3 destek olarak gösterilmemeli.
- **B-14 (hafif) Sentetik karşılaştırma.** "Okuma 1"de tetik başına κ 0,668 ile ayet başına PABAK 0,933 karşılaştırılıyor; ikisi farklı ölçü. Aynı ölçüyle karşılaştırma PABAK 0,833 / 0,933. Fark yine görünür, ama kart ikisini de yazmalı. Kurgu verisini (a)'ya eğilimli uzman kurdu. Beyan var ("seçenekleri kendisi yazdı"); örneğin yalnız mekanizmayı gösterdiği de yazılı. Yeterli.
- Alt soru 2 (c)'nin Seviye 3'e çıkması **doğru**: md. 103b kural 2 kullanıcı kararı, alan bazlı istisna yeniden açmadır. Kart zaten tek tek ve örnekli sorulduğu için (c) seçilirse ek soru gerekmez. KARARLAR'a "md. 103b'nin `tetik_gecerli` istisnası (Seviye 3)" diye yazılır.
- (a) seçeneği md. 98b'deki `belirsiz` değerini md. 103b'nin iki koduyla yazdırıyor. Bu, md. 98b'nin (Seviye 2) yorumu; kartta açıkça yazılı. Uygun.
- Seçenekler ayrışık. Alt soru 2'de (a) ile (b) S1'de aynı sayıyı veriyor ama tanımları farklı (ad eşlemesi, k, eşik (2)). Aynı seçenek iki adla değil. K-A5b (c), G-3'te (a)'ya, G-5'te (b)'ye eşit; ayrışık sayılır, çünkü G-9 sınıf kaybı farklı. "Sade:" satırları uygun. Beyanlar var.

## 4. Bulgular — K-A6 (`vakif`)
- **B-15 (zorunlu)** §1.3 sekte etiketi ve "0 / 0" cümlesi düzeltilmeli (§1). 2:2'nin ikinci meali "dilbilimci çevirisi, bu kart için" diye etiketlenmeli.
- **B-16 (zorunlu, seçenek eksik) Mevcut ayet içi sınır alanı unutulmuş.** (b), ayet düzeyindeki `pasaj_siniri`'ni alıyor ve "tek kurulabilir eşleme ayet birimlidir" diyor. Oysa şemada okuyucunun kelime düzeyinde çizdiği bir ayet içi sınır zaten var: anlatı katmanının **söz birimi** (kelime aralığı; `konusan` / `kip` / `sahne` birimi; şema 1.1.7 §3 sat. 96–97; başarı eşiği "söz sınırı F1 (±1) ≥ 0,80", §6 sat. 332). DN3 C-3'ün kaygısı da tam burada ölçülebilir: iki okuyucu da görünür vakıf işaretini izlerse söz sınırı uyumu şişer. Önerilen (b): "işaretli konum ↔ okuyucunun söz birimi sınırı", yeni alan yok, okuyucu yükü yok. Bedeli: söz birimi konuşan / kip değişimidir, her durak bir söz sınırı değildir; çıkan κ "okuyucu işarete uymadı" diye okunamaz. `pasaj_siniri` seçenekten bilgiye iner (yapı uyuşmazlığı; dilbilimci de önermiyordu). **Bu seçenek denetçi önerisidir.** Kart sorulmadan önce dilbilimciden tek satırlık teyit alınmalı: söz birimi sınırı vakıfla karşılaştırılabilir mi?
- **B-17 (zorunlu) Dilbilimcinin eğilimi "(c) betimleme koluyla". Bu, iki ayrı seçenek demek.** Kol "ayrı Seviye 2 tanım" diye yazılmış. Kullanıcı "(c)" derse kolun açılıp açılmadığı belli olmaz. Düzeltme: (c) = çıkar + kol, (d) = çıkar, kolsuz.
- **B-18 (orta) (a)'da varsayılan `gec` uyumu yapay olarak şişirir.** Okuyucu yalnız `kes` yazıyorsa yaklaşık 66 000 işaretsiz boşlukta iki taraf da kendiliğinden `gec` olur, PABAK yapı gereği 1'e yaklaşır. Kart "körlüksüz" diyor, ama bu ikinci şişirmeyi yazmıyor. Düzeltme: taban κ yalnız işaretli konumlar + iki okuyucudan birinin `kes` yazdığı işaretsiz konumlar üzerinde hesaplansın; tüm boşluk sayısı yalnız payda bilgisi olarak verilsin.
- **B-19 (orta) Satır atıfları 1.1.6'ya göre.** 1.1.7 karşılıkları:
  - §3 sat. 60–107 → 76–123; §4 sat. 173 → 192; 176–177 → 195–196; 178 → 197;
  - §5 sat. 207 → 226; 210 → 229; 227 → 246; 231 → 250; 233 → 252; 234 → 253;
  - §8 sat. 383 → 422; §12-8 sat. 552–554 → 601–604.

  Ek 3'teki kart bölüm adlarıyla atıf veriyor.
- Seviye 3 iddiası **doğru**: (c) md. 132'deki gizli kümeyi daraltıyor; kullanıcı kararını yeniden açmak Seviye 3. (d)'yi "Seviye 3" diye etiketlemek gereksiz, ama kart zaten Seviye 3 olduğu için sonucu değişmiyor.
- §1.1 ("kural tanımlı değil") doğrulandı: `betikler/okuma2/` altında `vakif` adayı üreten kod yok; tur kartlarında vakıf ön-dolgusu ilk kez tur 3 C-3 ve tur 4 Y-1'de geçiyor. §1.2 ("körlük kurulamaz") doğru: işaretler Q-5 (a) ile `metin.jsonl`'da görünüyor.

## 5. Kart dışı (yöneticiye)
1. Seviye 1 belge düzeltmesi önerisi (temsilci, diff ile): şema §5 sat. 263 "≥ 40 enjeksiyon, 9 tür eşit" → "tür başına ≥ 4, 11 tür (en az 44)". K-A4 (a) seçilirse 12 tür / ≥ 52 olur. Bu düzeltme o karardan bağımsız.
2. `rapor_golge_kart.md` §6'daki O-1 sınıflamasının geri çekilmesi (B-12). Bu rapor kayıttır.
3. K-A6 (b) sorulmadan önce dilbilimciden tek satır teyit (B-16).
4. Ekip masası için araştırma notu (denetçi kartı önerisi; masaya bu turda yazılmadı, görev yazmayı bu raporla sınırladı): "Görünür ortak girdi" kaynaklı uyum şişmesi sistematik bir yanlılık. Vakıf işaretleri (söz sınırı), açık `k_tetik` adayları (`tetik_gecerli`) ve `uc_k1` adayları aynı türden. Taban κ'nın her ön-dolgulu alanda **yalnız adaylı + el-ekli birimlerde** hesaplanması (B-18 genellemesi) bir ölçü olarak ele alınmalı. Matematikçinin yanıtı istenir: bu birim seçimi neyi kaçırır?

## 6. GEÇER için gerekenler
- K-A4: B-1, B-2, B-3 (ortak çekirdeğe teknik not), B-4, B-5, B-6, B-8. Ek 1 bunları içeriyor.
- K-A5a: B-9, B-10, B-11, B-13. Ek 2 bunları içeriyor.
- K-A5b: B-12 (Seviye 3 ve O-1 kaydı). Ek 4 bunu içeriyor.
- K-A6: B-15, B-16 (dilbilimci teyidiyle), B-17, B-18, B-19. Ek 3 bunları içeriyor.
- Ek'teki metinler kullanıcıya sorulmadan önce kısa bir fark teyidi yeterli. Yönetici kendi eğilimini "yönetici yazacak" yerine yazar.

---

## Ek 1 — K-A4 · Kör okuyucunun girdisinde ve çıktısında dış bağlam izi (birebir sorulabilir) · bu tur, kart 1

**K-A4 — Dönem etiketi, nüzul sırası, olay adı, tarih yılı aransın mı · Seviye 2 (şema tanımı) · tek kart · kuyruk Q-54; tur 7 D1, dilbilimci-1, T7-2; taslak `notlar/okuma2/KART_KA4_TASLAK.md`; denetim `rapor_ka4_ka5_ka6_kart.md`**

**Ne karar veriliyor.** Şema §5'teki yasak desen tablosunda adres, sûre adı ve Okuma 1 meal parçaları var; "Mekkî / Medenî", nüzul sırası, olay adı (Bedir, Uhud…) ve hicrî yıl yok.
Bunlar sûrenin yerini dolaylı ele verir. md. 93a sûre adını ve numarasını okuyucudan sakladı. Tablo şemayla donar; sonradan desen eklemek sapmadır (Seviye 3). Q-53'ten (dış bağlam kolu) bağımsızdır.

**Bilinmesi gereken.**
1. İki yer. **Paket:** kod kitabı, talimat, kural özeti, şablon, ön-dolgu ya da metin dışı alanlarda desen varsa paket çıkmaz. **Okuyucu çıktısı:** kayıt reddedilmez, sayılır (okuyucu, alan ve grup başına oran; test yok). Kuyruktaki ilk metin "çıktıda yasak" diyordu. "Sayılır" denmesinin nedeni şu: reddedip yeniden çağırmak, siyer izi taşıyan çıktıları seçerek süzer.
2. Kur'an'ın kendi adları iz sayılmaz. بَدْر (3:123), حُنَيْن (9:25), يَثْرِب (33:13), مَكَّة (48:24) birer ayette geçer. Ad o çağrıda okuyucuya gönderilen metinde (blok + önceki 3 ayet, md. 137; sûre sonu çağrısında sûrenin tamamı) geçiyorsa "metin içi" sayılır, geçmiyorsa "dış bağlam izi". Eşleştirme morph lemmasıyla yapılır. أَحَد ("bir, kimse") 32 ayette geçtiği için yalın أحد desen değildir, yalnız «يوم أحد / غزوة أحد» desendir. (Sayımlar sûre 37 hariç; denetçi yeniden üretti.)
3. Kullanıcı yaklaşımı ve dört grubu onaylar. Grupların maddeleri K-A13'e kadar uzman ve denetçi düzeltmesine açıktır, K-A13'te SHA ile donar.
   DB-1 dönem etiketi (Mekkî / Medenî, "Medine'de indi") · DB-2 nüzul sırası / sebebi ("… hakkında indi", "…'den sonra indi") · DB-3 olay adları (Uhud, Hendek savaşı, Hudeybiye, Hayber, Tebük …) · DB-4 tarih yılı (hicrî / mîlâdî yıl, 610–639).
4. Desen listesi okuyucuya gitmez. Pilot raporuna betimsel bir satır eklenir: "dış bağlam izi oranı". Taban olarak aynı tarayıcı Okuma 1 mealine uygulanır.

| | Ne yapılır | Bedel |
|---|---|---|
| **(a)** Süzgeç + sınama + alarm | DB-1…DB-4 pakette durdurur, çıktıda sayar. Sızıntı enjeksiyonuna yeni tür "dış bağlam dizgesi" eklenir (≥ 8; numara §12-10'a bağlı, 1.1.7 okumasıyla 12. tür). Ayrı dış bağlam kanaryası. Yanlış alarm için tuzak temiz paket (3:123, 9:25 … ölçüt 0) | Yeni desen dosyası, girdi betiğine tarama modülü, doğrulayıcıya çıktı sayımı, ≥ 8 enjeksiyon, kanarya. Kalan yanlış pozitif: Türkçe "medeni" (uygar), "bedir" (dolunay); denetçi elle sınıflar, kayıt kaybı yok. Kalan kaçak: listede olmayan olay; adsız ima |
| **(b)** Yalnız süzgeç | (a)'nın aynısı, enjeksiyon türü ve kanarya olmadan (tuzak temiz paket kalır) | Yeni desenlerin yakalama gücü sınanmamış kalır (§5'teki öteki desenler "%100" ile kanıtlanıyor). Normalleştirme hatası (NFD Arapça, şapkasız yazım) fark edilmez. Kanarya olmadığı için ileride dış bağlam dosyası sızarsa kaynağı ayrılamaz |
| **(c)** Ekleme | §5 olduğu gibi | Kod kitabı ya da talimattaki "Medenî", "nüzul sırası" gibi kısmi adres izi taramadan geçer. Okuyucunun siyer bilgisini çıktıya taşıması ölçülmez. Sonradan eklemek sapma (Seviye 3) |
| **(d)** Ertele | Karar şema dondurma kartına (K-A13) | Girdi betiği desen modülü olmadan yazılır, sonra ek yazım + yeniden sınama gerekir. En geç K-A13: desensiz donarsa fiilen (c), desenli donarsa (a) ya da (b) |

**Örnek (3:123; Arapça `veri/kuran_veri.json`, NFC; meal Okuma 1 çalışma çevirisi, Diyanet değil; yalnız bu kart için):**
وَلَقَدْ نَصَرَكُمُ ٱللَّهُ بِبَدْرٍۢ وَأَنتُمْ أَذِلَّةٌۭ ۖ فَٱتَّقُوا۟ ٱللَّهَ لَعَلَّكُمْ تَشْكُرُونَ
"Andolsun, siz güçsüzken Allah size Bedir'de yardım etmişti. Öyleyse Allah'tan sakının ki şükredesiniz."
- Okuyucu mealinde "Bedir'de" → metin içi (بدر metinde var). Notunda "hicrî 2" → dış bağlam izi (DB-4). Kayıt reddedilmez.
- Karşı örnek 8:41, يَوْمَ ٱلْفُرْقَانِ يَوْمَ ٱلْتَقَى ٱلْجَمْعَانِ ("furkan günü, iki topluluğun karşılaştığı gün"). Okuyucu "Bedir günü" yazarsa: بدر bu metinde yok → dış bağlam izi.

**Ne kanıtlamaz.** Sıfır iz, okumanın siyerden bağımsız olduğunu göstermez (adsız ima yakalanmaz). İz bulunması da okumanın yanlış olduğunu göstermez. `tablolar/nuzul.json` doğrulanmamış kalır, bu karta dokunmaz.

**Ne zaman önerildi (beyan).** (a)/(b)/(c) ekip masası tur 7'de (Mercek Oturum 25, 2026-12-10) yazıldı. (d), desen listesi, ayırma kuralı, "sayılır, reddedilmez" ve tuzak paket metin tarihçinin taslağında (Mercek Oturum 28, 2026-12-11). Sûre 37 okunmadı, okuyucu kaydı yok. Kur'an içi sayımlar aranırken bulundu.

**Kota.** Koşu yok, API yok, yeni ön-kayıt yok.

**Eğilim.** Yönetici: *yönetici yazacak* · metin tarihçi görüşü: (a) (desen listesinin içeriğini ve (d)'yi kendisi yazdı) · denetçi D1 (a)'nın içeriğini önerdi; bu kartta eğilim yok.

**Sade:** Kör okuyucu "bu ayet Bedir'de indi, hicretin 2. yılı" gibi Kur'an'da yazmayan bir tarih bilgisi yazarsa bunu yakalayan bir süzgeç kuruyoruz. Kur'an'da geçen adlar (3:123'teki Bedir) süzgece takılmaz.
(a) süzgeç + çalıştığını sınayan sahte örnekler + ayrı alarm · (b) yalnız süzgeç · (c) süzgeç yok · (d) şema dondurulurken karar.

**Gereği.** (a): şema §5 "Ortak yasak" satırına DB-1…DB-4 (desen dosyası SHA'sıyla) ve ayırma kuralı; enjeksiyon paragrafına yeni tür + tuzak paket; Y-3'e dış bağlam kanaryası; çıktı sayımı (§5) ve §6 betimsel satır; §8 girdi, doğrulayıcı, enjeksiyon, yalıtım ve `kural_ozeti_denetim.py` satırları; yeni dosya `tablolar/okuma2/dis_baglam_desen.json`; `kor_api.py`'ye ikinci kanarya; §12-10 kapanır · (b): aynı, enjeksiyon türü ve kanarya olmadan · (c): §9'a "Q-54 (c)" satırı · (d): Q-54 açık kalır, K-A13'e not. Hepsinde KARARLAR'a kullanıcının sözü; kuyruk Q-54 "KARAR: md. N".

---

## Ek 2 — K-A5a · `tetik_gecerli` hangi birimde tutulur, `belirsiz` nasıl sayılır (birebir sorulabilir) · bu tur, kart 2

**K-A5a — 🜂 tetiklerinde "kozmik mi?" cevabının birimi ve "belirsiz" cevabı · Seviye 2 (ön-kayıt tanımı; alt soru 2 (c) seçilirse Seviye 3) · tek kart, iki alt soru, ayrı ayrı yanıtlanır · şema §12-7; taslak `KART_KA5_TASLAK.md`; denetim `rapor_ka4_ka5_ka6_kart.md`**

**Ne karar veriliyor.** md. 98b'de okuyucu her 🜂 tetiğe {kozmik, kozmik-mecaz, anlam dışı, belirsiz} değerlerinden birini yazıyor. İki şey yazılı değil: (1) bir ayette birden çok tetik varsa cevap her kelimeye ayrı mı yazılır, ayete tek mi; (2) "belirsiz" uyum hesabında nereye düşer. Şema dondurulmadan kapanmalı.

**Bilinmesi gereken.** 37 dışındaki metinde (araç sayımı, okuyucu verisi değil) tetikli 1 227 ayetin 416'sında (%34) iki ya da daha çok tetik kelimesi var. Uyum ölçüsü (κ ya da PABAK) seçilen birime göre değişir. Gölge karşılaştırmasındaki G-2b satırında `belirsiz`in nasıl sayılacağı bu kartta değil, Q-57 kartında (Seviye 3) sorulur; bu kartın cevabı orada varsayılanı verir.

**Örnek (9:36; Arapça `veri/kuran_veri.json`, NFC; meal Okuma 1 çalışma çevirisi; yalnız bu kart için):**
إِنَّ عِدَّةَ ٱلشُّهُورِ عِندَ ٱللَّهِ ٱثْنَا عَشَرَ شَهْرًۭا فِى كِتَٰبِ ٱللَّهِ يَوْمَ خَلَقَ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ مِنْهَآ أَرْبَعَةٌ حُرُمٌۭ ۚ ذَٰلِكَ ٱلدِّينُ ٱلْقَيِّمُ ۚ فَلَا تَظْلِمُوا۟ فِيهِنَّ أَنفُسَكُمْ ۚ وَقَٰتِلُوا۟ ٱلْمُشْرِكِينَ كَآفَّةًۭ كَمَا يُقَٰتِلُونَكُمْ كَآفَّةًۭ ۚ وَٱعْلَمُوٓا۟ أَنَّ ٱللَّهَ مَعَ ٱلْمُتَّقِينَ
"Allah katında ayların sayısı, gökleri ve yeri yarattığı gün Allah'ın kitabında on ikidir; bunlardan dördü haramdır. … Bilin ki Allah sakınanlarla beraberdir."
Üç tetik: يَوْم ("gün"), سَماء ("gökler"), أَرْض ("yer"). Kurgu: okuyucu "gün"e anlam dışı, öteki ikisine kozmik der. Ayete tek cevap yazılırsa bu ayrım kaybolur.

**Alt soru 1 — birim**

| | Seçenek | Bedel |
|---|---|---|
| **(a)** | Tetik başına: her tetik kelimesine bir değer, ön-dolgu adayına (`aday_id`) bağlı | Kayıt uzar (9:36'da 3 değer). Kayıtta tek bir öğe anahtarı alanı gerekir: adayda `aday_id`, el ile eklenen tetikte `<birim_no>:k`. Yoksa uyum betiği el eklerini birbirine karıştırır (denetimde sınandı) |
| **(b)** | Ayet başına: tek değer, kod kitabı toplama kuralıyla (ör. en güçlü değer) | Karışık ayette bilgi kaybı. Kurgu örnekte uyum yükseliyor (aynı ölçüyle PABAK 0,833 → 0,933; birincil ölçü κ'dan PABAK'a kayıyor). Toplama kuralı okuyucu hatasına açık yeni bir kod kitabı maddesi |
| **(c)** | Ayet içi lemma başına: aynı lemma iki kez geçerse tek değer | (a)'dan yalnız aynı lemmanın ayette yinelendiği yerde ayrılır (37 dışında 96 ayet). Bir lemmanın iki geçişi farklı anlamdaysa bilgi kaybı. Uyum betiğinde değişiklik (v0.3) |
| **(d)** | Ertele | §12-7 açık kalır; şema JSON'u ve doğrulayıcı yazılamaz, şema donamaz |

**Alt soru 2 — "belirsiz" nasıl sayılır**

| | Seçenek | Bedel |
|---|---|---|
| **(a)** | md. 103b'nin kodlarıyla: okuyucu `belirsiz_metin` (metin iki okumaya açık) ya da `belirsiz_okuyucu` (karar veremiyorum) yazar; birincil hesapta ikisi tek "belirsiz" | md. 98b'deki tek "belirsiz" değeri iki koda bölünerek yazılır (ad eşlemesi, kayda öyle geçer). Uyum betiği değişmez |
| **(b)** | Alana özel ayrı bir "belirsiz" değeri, md. 103b kodlarının yanında | Okuyucu için iki benzer cevap. Uyum betiğinde ad eşlemesi gerekir (v0.3). Bu "belirsiz" bugünkü betikte §6'daki "belirsiz oranı ≤ %15" eşiğine girmiyor; girip girmeyeceği ayrıca karar ister |
| **(c)** | Eksik veri: "belirsiz" uyum hesabına girmez | Uyumu yukarı gösterir (kurguda 0,933 → 1,000). md. 103b'nin "iki belirsiz tek kategori" kuralından bu alan için ayrılır. **Seviye 3**; seçilirse md. 103b istisnası olarak kaydedilir |
| **(d)** | Ertele | Alt soru 1 (d) ile aynı. Ek olarak bugünkü yazım şemaya donar: düz `belirsiz` ile `belirsiz_*` birincil hesapta karışır |

**Ne zaman önerildi (beyan).** Soru: denetim `rapor_golge_kart.md` H-3 (Mercek Oturum 25 gece, Q-26 diff'inden ve md. 131'den sonra). Seçenekler, kurgu örnek ve araç sayımı matematikçinin Mercek Oturum 28 taslağında; pilottan önce, sûre 37 okunmadan. Alt soru 1 (c)'nin kaynağı KZ2 B tablosu. Eğilimi bildiren uzman seçenekleri kendisi yazdı.

**Kota.** Koşu yok, API yok, yeni ön-kayıt yok.

**Eğilim.** Yönetici: *yönetici yazacak* · matematikçi görüşü: alt soru 1 (a), ikinci (c); alt soru 2 (a), ikinci (b).

**Sade:** Bir ayette birden çok "gök / yer / gün" kelimesi olabilir (9:36'da üç). (1) Okuyucu her kelimeye ayrı ayrı "kozmik mi?" diye mi cevap versin, yoksa ayete tek cevap mı? Tek cevapta okuyucuların bir kelimedeki ayrılığı görünmez olur ve uyum olduğundan yüksek çıkabilir.
(2) "Emin değilim" cevabı nasıl sayılsın: projenin her alanda kullandığı iki "belirsiz" koduyla mı, bu alana özel ayrı bir cevapla mı, yoksa hesaptan düşülerek mi?

**Gereği.** Şema §3 🜂 satırına birim ve değer eşlemesi; §4 ölçek satırına birim; §12-7 kapanır (G-2b kısmı Q-57'ye devredilir). (a) + (a) seçilirse: kod kitabı alan tanımı `duzey: oge`, tek öğe anahtarı alanı (kayıt şemasına), `deger_kumesi` = [kozmik, kozmik-mecaz, anlam dışı, uygulanmaz, belirsiz_metin, belirsiz_okuyucu]; `uyum_sinama.py`'ye öğe düzeyi sınama (el eki dahil) Seviye 1 ek olarak, denetimle. Öteki seçimlerde `uyum.py` v0.3 ve yeni denetim turu. KARARLAR'a kullanıcının sözü.

---

## Ek 3 — K-A6 · Vakıf işaretinin okuyucu tarafı (birebir sorulabilir; (b) için dilbilimci teyidi ön şart) · bu tur, kart 3

**K-A6 — Mushaftaki durak işaretleri okuyucunun hangi cevabıyla karşılaştırılsın · Seviye 3 (tek tek, örnekli; (c) ve (d) md. 132'yi değiştirir) · şema §12-8; taslak `KART_KA6_TASLAK.md`; denetim `rapor_ka4_ka5_ka6_kart.md`**

**Ne karar veriliyor.** md. 132'de vakıf adayı (`vakif`) gizli aday listesine kondu. Amaç, okuyucunun yaptığıyla karşılaştırmaktı. Ama okuyucu kaydında bağlanacağı bir alan yok, bu yüzden karşılaştırma hesaplanamıyor. Şema dondurulmadan kapanmalı.

**Bilinmesi gereken.**
1. Vakıf işaretleri okuyucunun metninde zaten görünüyor (Q-5, md. 93c). Gizli listedeki satır, görünen işaretin kopyası. Bu yüzden hangi seçenek seçilirse seçilsin bu karşılaştırma **kör değildir**: okuyucunun işareti ne kadar izlediğini ölçer, bağımsız yargısını değil.
2. 37 dışında 4 346 vakıf işareti var (2 628 ayette; ayrıca 7 küçük sîn, bunun 5'i sekte, 2'si harf işareti). Kelime arası boşluk yaklaşık 70 500. Hiçbir vakıf işareti ayet başında ya da sonunda değil; bu yüzden ayet düzeyindeki `pasaj_siniri` ile eşleme kurulamaz, seçenek değildir.
3. Vakıfın dilbilim etkisi i'râbda görülür (örnek aşağıda). İ'râb zaten iki okuyucudan ayrı ayrı kaydediliyor.

| | Ne yapılır | Bedel |
|---|---|---|
| **(a)** Yeni alan `durak` | Okuyucu ayet içinde "burada cümle bitiyor" (`kes`) yazar; varsayılan `gec`. Karşılaştırma yalnız işaretli konumlarda ve okuyucunun kendi koyduğu `kes`lerde yapılır; raporda "kural görünür" etiketi | Okuyucu yükü: ayet başına ≈ 0,7 karar + işaretsiz yerlerde tarama; çıktı uzar (16 000 belirteç sınırı). 3:7 gibi yerlerde okuyucu bir tefsir tercihi yazmak zorunda kalır. Seviye 2 tek başına |
| **(b)** Mevcut söz birimi sınırına bağla | Yeni alan yok. İşaretli konum, okuyucunun anlatı katmanında zaten çizdiği söz birimi sınırıyla karşılaştırılır. İki okuyucunun söz sınırı uyumunun ne kadarının işaretli konumlardan geldiği de yazılır (ortak görünür girdinin uyumu şişirip şişirmediği) | Söz birimi konuşan / kip değişimidir; durakların çoğu aynı söz içinde kalır. Düşük bir eşleşme "okuyucu işarete uymadı" diye okunamaz. Seviye 2 tek başına. **Denetçi önerisidir;** dilbilimci teyidi gerekir |
| **(c)** Gizli listeden çıkar + i'râb betimlemesi | `vakif` aday satırı üretilmez (md. 132'nin gizli kümesi daralır). Pilot raporunda iki okuyucunun i'râb ayrışma oranı, işaretli kelimelerde ve işaretsiz kelimelerde yan yana verilir | md. 132 değişir. Okuyucunun durak yargısı kaydedilmez. İleride istenirse yeni ön-kayıtla alan açılır (işaretler metinde durduğu için kural yeniden türetilebilir) |
| **(d)** Gizli listeden çıkar, betimleme yok | (c) gibi, ama ek betimleme yok | md. 132 değişir. "Vakıf etkisi riski" (Q-5) yalnız kayıtta kalır, hiç görünür kılınmaz |
| **(e)** Ertele | Şema dondurmasına (K-A13) | Girdi betiği ve şablon `vakif` belirsizken yazılır. K-A13'te hâlâ alan yoksa fiilen (d) olur, ama md. 132'nin metni değişmeden: kayıt ile uygulama ayrışır |

**Örnek (2:2; Arapça `veri/kuran_veri.json`, NFC):**
ذَٰلِكَ ٱلْكِتَٰبُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًۭى لِّلْمُتَّقِينَ
İki ۛ işareti: iki yerden yalnız birinde durulur.
- فِيهِ'den sonra durulursa (Okuma 1 çalışma meali): "O kitap — onda şüphe yok — sakınanlar için bir hidâyettir."
- رَيْبَ'den sonra durulursa (dilbilimcinin bu kart için çevirisi): "O kitap — şüphe yok — onda sakınanlar için hidâyet vardır."

İki okuyuşta فِيهِ'nin i'râbı farklıdır. (c), iki okuyucunun böyle yerlerde ne kadar ayrıştığını gösterir; (a) okuyucuya durağı ayrıca sorar; (b) okuyucunun anlatı bölmesine bakar.

**Ne zaman önerildi (beyan).** Açık nokta şema 1.1.5'te (denetim `rapor_sema_114.md` Z-1, `rapor_q27_kart.md` B-5 (ii)). (a), (c), (d), (e) ve i'râb betimlemesi dilbilimcinin Mercek Oturum 28 taslağında. (b) (söz birimi) bu denetimde önerildi. Sûre 37 okunmadı; sayımlar araç sayımı, 37 hariç.

**Kota.** Koşu yok, API yok, yeni ön-kayıt yok.

**Eğilim.** Yönetici: *yönetici yazacak* · dilbilimci görüşü: (c), ikinci (a); (e) önerilmez · denetçi eğilim bildirmez.

**Sade:** Mushaftaki küçük durak işaretleri okuyucunun önündeki metinde zaten duruyor; bunları bir de "gizli liste"de tutmak hiçbir şeyi gizlemiyor.
(a) okuyucuya "cümle burada bitiyor mu" diye ayrı bir soru açarız · (b) okuyucunun zaten yaptığı konuşma bölmesiyle karşılaştırırız · (c) gizli listeden çıkarır, işaretlerin etkisini i'râb ayrışmalarına bakarak izleriz · (d) gizli listeden çıkarırız, iz sürmeyiz · (e) şema dondurulurken karar.

**Gereği.** (a): şema §3 dil katmanına `durak`; §4 ön-dolgulu alanlar satırına "kural görünür" etiketi; §8 girdi betiği (aday sayısı = vakıf işareti sayısı; küçük sîn hariç); `uyum.py` alanı; kod kitabı girişi · (b): §4'e eşleme satırı ve "işaretli konum payı" betimlemesi; `uyum.py`'de söz sınırı tablosuna ek · (c) / (d): KARARLAR'da md. 132 daraltması (kullanıcının sözüyle); §4 ön-dolgulu alanlar listesinden "vakıf" düşer; §5 `ondolgu.jsonl` satırları ve §8 girdi betiği satırı; girdi betiği sınaması: `katman: vakif` satırı 0; (c)'de pilot raporuna betimleme satırı · (e): §12-8 açık kalır, K-A13'e not. Hepsinde §12-8 kapanış notu ve denetçi fark teyidi.

---

## Ek 4 — K-A5b · Bir ayette kaç "kaçırılan" kaydı (birebir sorulabilir) · sonraki tur (Q-57 ile yan yana)

**K-A5b — Tetiksiz bir ayette okuyucu birden çok kozmik ifade fark ederse kaç kayıt yazar · Seviye 3 (md. 130: gölge karşılaştırmasında raporlanan sayıların tanımı) · tek kart, örnekli · denetim `rapor_golge_kart.md` O-1 (oradaki "kullanıcıya sorulmaz" sınıflaması bu denetimle geri çekildi); taslak `KART_KA5_TASLAK.md`**

**Ne karar veriliyor.** `kacirilan`, okuyucunun gök / yer kelimesi geçmeyen bir ayette fark ettiği kozmik ifadedir. Şema bir ayette en çok bir kayıt mı yazılacağını, birden çok mu yazılabileceğini söylemiyor.
Uyum hesabını etkilemez. Pilottan sonraki gölge karşılaştırmasındaki "sıkı eşleşme" (G-3) ve kayıt sayıları (G-5, G-6, G-9) bu karara göre değişir.

**Örnek (13:13; Arapça `veri/kuran_veri.json`, NFC; meal Okuma 1 çalışma çevirisi; yalnız bu kart için):**
وَيُسَبِّحُ ٱلرَّعْدُ بِحَمْدِهِۦ وَٱلْمَلَٰٓئِكَةُ مِنْ خِيفَتِهِۦ وَيُرْسِلُ ٱلصَّوَٰعِقَ فَيُصِيبُ بِهَا مَن يَشَآءُ وَهُمْ يُجَٰدِلُونَ فِى ٱللَّهِ وَهُوَ شَدِيدُ ٱلْمِحَالِ
"Gök gürültüsü hamd ile O'nu tesbih eder, melekler de korkusundan. Yıldırımlar gönderir ve onlarla dilediğini çarpar; onlar ise Allah hakkında tartışıyorlar. O, tuzağı çetin olandır."
"Gök gürültüsü" (2. kelime) ve "yıldırımlar" (8. kelime) arasında 5 kelime var. Okuyucu ikisini de fark ederse ne yazar?

| | Seçenek | Bedel |
|---|---|---|
| **(a)** | Çok: ayette istediği kadar kayıt, her biri kendi aralığı ve sınıfıyla; aralıklar çakışmaz | Kayıt sayısı okuyucunun bölme alışkanlığına bağlı. Bunu dengelemek için G-5'e ayet düzeyi sayı eklenir (yeni raporlanan sayı) |
| **(b)** | Tek: ayette en çok bir kayıt | Okuyucu ya birini seçer (sıkı eşleşme eksik sayar; kurguda 0,500 / 0,667) ya da iki yeri tek uzun aralıkla işaretler (aradaki kelimeler de girer). Aralık genişliği ayrıca betimlenir (yeni sayı). İki farklı sınıflı ifade tek sınıfa sıkışır |
| **(c)** | Tek kayıt, birden çok aralık, tek sınıf | Sıkı eşleşme (a) gibi; ama iki farklı sınıflı ifade tek sınıfa sıkışır (G-9 kaybı) |
| **(d)** | Ertele | Şema JSON'u, doğrulayıcı ve gölge betiği yazılamaz; şema donamaz |

**Ne zaman önerildi (beyan).** Soru: denetim O-1 (Mercek Oturum 25 gece, Q-26 diff'inden sonra). Kritik yol planı karta çıkardı. Seçenekler (c dahil), örnek ve kurgu sayılar matematikçinin Mercek Oturum 28 taslağında; pilottan önce, sûre 37 okunmadan. Eğilimi bildiren uzman seçenekleri kendisi yazdı. Seviye 3 sınıflaması bu denetimde (md. 130).

**Kota.** Koşu yok, API yok, yeni ön-kayıt yok.

**Eğilim.** Yönetici: *yönetici yazacak* · matematikçi görüşü: (a), ikinci (b).

**Sade:** Okuyucu, "gök / yer" kelimesi geçmeyen bir ayette yine de kozmik bir şey fark ederse not düşüyor. Bir ayette iki ayrı yerde böyle bir şey görürse iki not yazabilsin mi, yoksa tek mi?
Tek notta ya birini seçer ya da iki yeri tek uzun parça olarak işaretler; ikisi de sonradan yapılacak karşılaştırmadaki sayıyı biraz bozar.

**Gereği.** Şema §3 `kacirilan` alt alan adları ve kayıt sayısı ((a)'da `kayitlar[]` + "aralıklar çakışmaz" doğrulayıcı kuralı); şema §6 "K-kaydı" cümlesi ve `GOLGE_KARSILASTIRMA_TASLAK.md` §3.3, §4 G-3 / G-5 satırları (§8 kopyasında bayt eşitliği korunur); `golge_karsilastirma.py` sentetik ölçütüne "bir ayette iki kayıt" ve "çakışan aralık" vakaları. KARARLAR'a kullanıcının sözü (Seviye 3).
