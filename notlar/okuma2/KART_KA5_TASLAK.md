# K-A5 — `tetik_gecerli` birimi, `belirsiz` sayımı, K-kaydı sayısı · KART TASLAĞI (matematikçi)

Mercek Oturum 28 (2026-12-11) · hazırlayan: matematikçi · durum: **taslak, karar değil**; kullanıcıya gitmeden önce denetçiden geçer.
Dayanak: şema taslağı `notlar/ONKAYIT_okuma2_sema_taslak.md` (1.1.6; başka bir ajan şu an 1.1.7'ye işliyor, bu taslak satır numarası değil bölüm adı verir) §3 🜂 Mercek, §4 (ölçek
tablosu, md. 128a, md. 133, md. 134 S8, md. 103b), §6 gölge karşılaştırması (md. 131, G-2b / Q-57), §12-7; `notlar/KUYRUK_okuma2.md` Q-57; `notlar/okuma2/GOLGE_KARSILASTIRMA_TASLAK.md`
sürüm 2.2 (§3.3, §3.5, §4 G-2b, G-3, G-5, G-6); denetim `notlar/denetim_okuma_sonu/rapor_golge_kart.md` O-1, O-2, "Ek — md. 131 işleniş teyidi" H-3; `tablolar/okuma2/k_tetik_listesi.json`
(26 tetik, 51 gölge); `tablolar/okuma2/golge_fark30.json`; `betikler/okuma2/uyum.py` v0.2 (`birim_degerleri`, `alan_kol_uyumu`, `tek_esle`); KARARLAR md. 98b, 103b, 128a, 132, 133, 134, 135;
`notlar/ekip_masasi/okuma2_tur2/kozmolog.md` (KZ2 B), `okuma2_tur3/kozmolog.md` (KZ3 §1, §3); `notlar/okuma2/PILOT_KRITIK_YOL.md` K-A5.
Kur'an üzerinde okuma, test ya da API çağrısı yok. Sûre 37'ye bakılmadı. Sayısal örnekler kurgudur. §0.3'teki sayılar 37 dışındaki metinde **araç sayımıdır** (morph + donmuş listeler):
okuyucu verisi değildir, test değildir.

---

## 0. Kart düzeni önerisi ve ortak bilgi

### 0.1 Kaç kart
Üç alt soru var: (i) `tetik_gecerli` hangi birimde tutulur, (ii) `belirsiz` nasıl sayılır, (iii) bir ayette kaç K-kaydı (`kacirilan` kaydı) olabilir. md. 85h "tanım farkları tek tek" diyor.
Önerim **iki kart**:
- **K-A5a = (i) + (ii)**, tek kartta **iki ayrı alt soru**. Her alt soru kendi (a)/(b)/(c)/(d) seçeneğiyle ayrı yanıtlanır, birleşik seçenek yoktur. Gerekçe: ikisi de aynı alanla
  (`tetik_gecerli`) ilgilidir. Aynı örnek ayet ve aynı sentetik tablo kullanılır. İkisi aynı iki yeri değiştirir: G-2b sayımı ve PABAK. Birinin yanıtı ötekinin seçeneklerini
  değiştirmez, bu yüzden birleşik seçenek gerekmez. Ama ayrı kartlarda aynı örneğin iki kez anlatılması gerekirdi. Emsal: P-A2 (md. 140), tek kart, alt maddeler ayrı.
- **K-A5b = (iii)**, ayrı kart. Başka bir alanı (`kacirilan`) ve başka tüketicileri (G-3, G-5, G-6, G-9) etkiler, `uyum.py`'ye dokunmaz. (i)–(ii)'nin hiçbir seçeneği ona bağlı değil.
- **Kota:** K-A4 ve K-A6 ile birlikte bu tur 4 kart olur, sınır 3. Yönetici iki yol arasında seçebilir. (1) K-A5a bu tura, K-A5b sonraki tura girer. Önerim bu, çünkü G-2b'yi taşıyan Q-57
  K-A5a'ya bağlı. (2) İkisi P-A2 emsaliyle tek kart sayılır, üç alt soru ayrı yanıtlanır. Seçim yöneticinin.

### 0.2 Bilinmesi gereken (iki kartta ortak)
1. **Değer kümesi kullanıcı kararıdır, birim değildir.** md. 98b (Q-12 (a)): `tetik_gecerli` {kozmik, kozmik-mecaz, anlam dışı, belirsiz}. Şema §3 değerleri verir ama alanın tetik
   başına mı ayet başına mı tutulduğunu yazmaz (§12-7). Kaynaklar şöyle der. KZ2 B tablosu: "`tetik_gecerli` — **her lemma için**: kozmik / kozmik değil / belirsiz". KZ3 §3: "tetik lemma
   düzeyinde kalır". Şema §3: `k_tetik` lemma düzeyi; K2 yönü "A4 tokenının göndergesi"; `anlam_no` tutarlılık raporu "anlam dışı" ↔ fiziksel olmayan `anlam_no`. Son ikisi token düzeyinde tanımlı.
2. **Ön-dolgu (md. 132).** `k_tetik` adayları `ondolgu.jsonl`'da açıktır. Her aday bir `aday_id` taşır. Okuyucu `aday_yanit[]` ({aday_id, karar ∈ onay / ret / belirsiz}) yazar. Yani okuyucu
   her tetik geçişine zaten ayrı bir yanıt veriyor. `aday_yanit.karar` ile `tetik_gecerli` iki ayrı sorudur: "bu kelime gerçekten bu lemma mı" ve "kozmik mi". Kod kitabı ikisini ayırmalı
   (aşağıda, Gereği).
3. **Uyum ölçüsü.** Şema §4: "`tetik_gecerli` PABAK". md. 128a: seyrek alanda PABAK birincil; çok kategoride seyrek = en büyük pay > 0,90. md. 133: iki okuyuculu nominal alanda sıra
   alan tanımı > seyrekse PABAK > κ. md. 134 S8: PABAK'ın k'sı = değer kümesinin **eksik kod olmayan** değerleri ∪ gözlenen; üç eksik kod yalnız gözlenirse sayılır. Bant: n < 30 ise `bant_yok`.
   Bu yüzden birimin seçimi üç şeyi birlikte değiştirir: n (bant verilir mi), en büyük pay (PABAK mı κ mı birincil), k (PABAK değeri).
4. **`belirsiz` ad çakışması (olgu, `uyum.py` v0.2 `tek_esle`).** md. 103b her alana üç eksik kod getirir. Birincil kolda `belirsiz_metin` ve `belirsiz_okuyucu` tek kategori olur ve betik bu
   kategoriye **`belirsiz`** adını verir. md. 98b'deki alan değeri de `belirsiz`. Değer kümesinde `belirsiz` düz değer olarak kalırsa şu olur: birincil kolda üç ayrı yazım
   (`belirsiz`, `belirsiz_metin`, `belirsiz_okuyucu`) tek kategoriye düşer; `ikincil_ayri` kolunda üç ayrı kategori olur; S8'de düz `belirsiz` her zaman k'ya girer. Bugünkü yazım bu
   yüzden kendi içinde tutarsız. Alt soru (ii) bunu da çözer.
5. **G-2b (Q-57 açık, Seviye 3).** Şema §6 ve taslak §4: "ayetteki **bütün** 🜂 tetikleri o okuyucunun 1. tekrar `tetik_gecerli` kaydında `anlam dışı` olan ayetlerdeki erişilemez gölge geçişi".
   Bu tanım tetik başına kaydı varsayar (denetim H-3). Bu kart G-2b'nin tutulup tutulmayacağını sormaz, o Q-57'nin işidir. Yalnız G-2b tutulursa nasıl sayılacağını tanımlar.
   Q-57 (b) seçilirse alt soru (ii)'nin G-2b kısmı konusuz kalır, PABAK kısmı kalır. Sıra önerisi: K-A5a, Q-57'den önce sorulur. Q-57'nin (a) seçeneği "§12-7 dondurmadan önce kapanmalı" der.

### 0.3 Araç sayımı (37 dışı; bu kart yazılırken; okuyucu verisi değil)
Ham morph `LEM` NFC = liste `lemma` (gölge tanımıyla aynı eşleşme). Sûre 37'nin satırları sayıma girmedi.
- 26 tetikten en az birini taşıyan ayet: 1227. Bunların **416'sında (%33,9) ≥ 2 tetik kelimesi** var (dağılım: 1 → 811, 2 → 300, 3 → 74, 4 → 26, 5+ → 16). 96 ayette aynı tetik lemması ≥ 2 kez geçiyor.
  Ortalama tetik kelimesi tetikli ayet başına 1838 / 1227 ≈ 1,50.
- Tetiksiz ayetlerde gölge lemması ≥ 2 ayrı kelimede: 20 ayet. Hepsinde ilk ve son gölge kelimesi arası en çok 2 kelime. Gölge + fark 30 birlikte: 30 ayet. 6'sında uzaklık ≥ 3
  (2:265, 2:266, 3:198, 13:13, 20:39, 31:32; hepsi fark 30 lemmasıyla).
- Bu sayılar pilotta ne olacağını söylemez. Yalnız seçeneklerin kaç ayette fark yaratabileceğinin ölçeğini verir.

---

## K-A5a — `tetik_gecerli` hangi birimde tutulur ve `belirsiz` nasıl sayılır · Seviye 2 (ön-kayıt tanımı) · tek kart, iki alt soru, örnekli

**Ne karar veriliyor.** md. 98b okuyucunun her 🜂 tetiğe {kozmik, kozmik-mecaz, anlam dışı, belirsiz} değerlerinden birini yazacağını söyledi. İki şey yazılı değil:
(1) bu değer bir ayette **her tetik kelimesi için ayrı ayrı mı**, yoksa **ayet için tek** mi yazılır; (2) `belirsiz` uyum hesabında ve (G-2b kalırsa) gölge sayımında nereye düşer.
Şema dondurulmadan önce kapanmalı (§12-7). Kapanmazsa şema JSON'u, kod kitabı ve doğrulayıcı yazılamaz.

**Örnek (9:36; Arapça `veri/kuran_veri.json`, NFC'lenerek; meal Okuma 1'den, `notlar/okuma_metni.json` (Claude'un çalışma çevirisi); yalnız bu kart içindir, okuyucu paketine ve kod kitabına
girmez, çünkü ayette gölge lemması شَهْر var, §12-9 ölçütü):**
إِنَّ عِدَّةَ ٱلشُّهُورِ عِندَ ٱللَّهِ ٱثْنَا عَشَرَ شَهْرًۭا فِى كِتَٰبِ ٱللَّهِ يَوْمَ خَلَقَ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ مِنْهَآ أَرْبَعَةٌ حُرُمٌۭ ۚ ذَٰلِكَ ٱلدِّينُ ٱلْقَيِّمُ ۚ فَلَا تَظْلِمُوا۟ فِيهِنَّ أَنفُسَكُمْ ۚ وَقَٰتِلُوا۟ ٱلْمُشْرِكِينَ كَآفَّةًۭ كَمَا يُقَٰتِلُونَكُمْ كَآفَّةًۭ ۚ وَٱعْلَمُوٓا۟ أَنَّ ٱللَّهَ مَعَ ٱلْمُتَّقِينَ
"Allah katında ayların sayısı, gökleri ve yeri yarattığı gün Allah'ın kitabında on ikidir; bunlardan dördü haramdır. Dosdoğru din budur; o aylarda kendinize zulmetmeyin. Müşriklerle topyekûn savaşın, onların sizinle topyekûn savaştığı gibi. Bilin ki Allah sakınanlarla beraberdir."
Ayette üç 🜂 tetik kelimesi var: يَوْم (9:36:12), سَماء (9:36:14), أَرْض (9:36:15). Gölge lemması شَهْر iki kez geçiyor (9:36:3, 9:36:8). Bunlar erişilemez geçiş.
Kurgu: bir okuyucu يَوْم'a "anlam dışı", سَماء ile أَرْض'a "kozmik" derse:
- **tetik başına:** üç değer yazılır: anlam dışı / kozmik / kozmik. G-2b bu ayeti saymaz (tetiklerin hepsi anlam dışı değil).
- **ayet başına:** tek değer yazılır. Okuyucu "kozmik" yazarsa يَوْم hakkındaki yargı kaydın hiçbir yerinde kalmaz. "Anlam dışı" yazarsa G-2b ayeti sayar, oysa iki tetik kozmik okunmuştu.
  Ayet başına seçilirse kod kitabı bir toplama kuralı yazmak zorundadır (örnek: "en az bir tetik kozmikse ayet kozmik").
Bu kurgudaki yargılar matematikçinin değildir. Hangi tetiğin hangi değeri alacağını okuyucu belirler.

### Alt soru 1 — birim

| | Seçenek | `uyum.py`'de birim | PABAK / κ | G-2b (Q-57 (a) ise) | Kodlama yükü | Bedel |
|---|---|---|---|---|---|---|
| **(a)** | **Tetik başına**: her tetik kelimesi (her `k_tetik` adayı) için bir değer. Değer, `aday_yanit` ile aynı `aday_id`'ye bağlanır | `duzey: oge`, `liste` = tetik öğeleri, `anahtar` = `aday_id`. Okuyucunun el ile eklediği tetikte (`el_ek`) anahtar token adresi `<birim_no>:k` (md. 135). Küme = ayetin bloğu (BCa blok kümeli, md. 134 S3; aynı ayetteki tetiklerin bağımlılığını küme bootstrap'ı taşır) | n = tetik kelimesi sayısı (37 dışı araç sayımında tetikli ayetin ≈ 1,5 katı). Karşılaştırma ince: aynı ayette bir tetikte ayrılık bir uyumsuzluk sayılır | Şemadaki tanım olduğu gibi uygulanır: "ayetteki bütün tetikler anlam dışı" | Okuyucu ayette tetik sayısı kadar değer yazar (9:36'da 3) | Kayıt uzar. Tek bir tekrarlı lemma (ör. aynı ayette iki سَماء) iki ayrı birim sayılır ve uyumu iki kez etkiler. `anlam_no` tutarlılık raporu ve K2 (A4 tokenı) ile aynı birimde olur, ek eşleme gerekmez |
| **(b)** | **Ayet başına**: ayet için tek değer. Kod kitabı toplama kuralı yazar (örnek: kozmik > kozmik-mecaz > belirsiz > anlam dışı, ayetteki en güçlü değer) | `duzey: birim` (bugünkü sentetik sınama `uyum_sinama.py` böyle; kod değişmez) | n = tetikli ayet sayısı (daha küçük; pilotta < 30 kalırsa bant yok). Toplama kuralı karışık ayetteki ayrılığı gizler, en büyük pay büyür. Alan seyrek olur ve birincil PABAK'a kayar (aşağıdaki örnek) | "Ayet değeri = anlam dışı" ile sayılır. Yukarıdaki toplama kuralıyla şemadaki tanıma eşittir. Başka kuralla eşit değildir | Ayet başına bir değer; okuyucu toplama kuralını uygular | Karışık ayette bilgi kaybı (9:36). `anlam_no` raporu ve K2 ile birim uyuşmaz. "Anlam dışı" ↔ `anlam_no` raporu karışık ayette tanımsız. Toplama kuralı yeni bir kod kitabı maddesidir ve okuyucu hatasına açıktır |
| **(c)** | **Ayet içi lemma başına** (KZ2 B'nin sözü: "her lemma için"). Aynı lemma ayette iki kez geçerse tek değer | `duzey: oge`, `anahtar` = lemma (ayet içinde) | (a) ile (b) arasında. (a)'dan yalnız aynı lemmanın ayette yinelendiği yerde ayrılır (37 dışı araç sayımında 96 ayet) | (a) ile aynı | (a)'dan biraz az | `aday_id` ile bire bir eşleşmez (bir lemma, birden çok aday). Aynı lemmanın iki geçişi farklı okunabiliyorsa (biri gök, biri yağmur; KZ3 §3 6:6 tipi) bilgi kaybolur |
| **(d)** | Ertele | — | — | — | — | §12-7 açık kalır. Şema JSON'u, doğrulayıcı ve `golge_karsilastirma.py` yazılamaz; şema donamaz (K-A13 bekler) |

### Alt soru 2 — `belirsiz` nasıl sayılır

| | Seçenek | PABAK / κ'da | G-2b'de (Q-57 (a) ise) | Kodlama ve araç yükü | Bedel |
|---|---|---|---|---|---|
| **(a)** | **md. 103b'nin kodlarıyla aynı şey.** Alanın `belirsiz`i, md. 103b'nin birincil koldaki birleşik "belirsiz"idir. Okuyucu `belirsiz_metin` (metin iki okumaya açık) ya da `belirsiz_okuyucu` (karar veremiyorum) yazar. Değer kümesi: kozmik, kozmik-mecaz, anlam dışı + üç eksik kod | Birincil kolda tek kategori "belirsiz". md. 98b'deki ad bu kolda aynen görünür. S8: k'ya **yalnız gözlenirse** girer. İkincil kollar md. 103b'deki gibidir (ayrı / `belirsiz_okuyucu` eksik). Üçü de raporlanır | **İki sayı** (iki yönlü raporlama; emsal şema §3 `kaynagi_tanidi` `emin_degil`): *katı* = bütün tetikler anlam dışı; *geniş* = bütün tetikler anlam dışı ya da belirsiz. Fark = belirsiz yüzünden sınırda kalan geçiş | `uyum.py` kodu değişmez. Kod kitabında `deger_kumesi` böyle yazılır; `uyum_sinama.py`'ye bir öğe düzeyi `tetik_gecerli` sınaması eklenir | Kayıtta md. 98b'nin dört adlı listesi yerine üç ad + iki belirsiz kodu görünür. Bu ad eşlemesidir, değer kümesi değişikliği değildir (kayda öyle yazılır). G-2b iki sayı olur |
| **(b)** | **Alanın kendi 4. değeri**, md. 103b kodlarından ayrı. Ayrı tutulması için kayıtta ya da betikte ad ayrımı gerekir (ör. betik eşlemesinde `tetik:belirsiz`) | k her zaman 4 (+ gözlenen eksik kodlar). Okuyucu `belirsiz_*` kodlarını da yazabilir: iki ayrı "belirsiz" türü yan yana durur | **Tek sayı, katı**: belirsiz anlam dışı sayılmaz | `uyum.py`'de alan bazlı ad eşlemesi gerekir (v0.3; denetim + sınama turu). Kod kitabı iki "belirsiz"in farkını tanımlar | Okuyucu için iki benzer seçenek (alanın `belirsiz`i ve md. 103b kodları). Ad eşlemesi yapılmazsa 0.2-4'teki tutarsızlık sürer |
| **(c)** | **Eksik veri**: `belirsiz` uyuma girmez. Bir okuyucu belirsiz derse birim asimetrik eksik olur; ikisi de derse birim sayılmaz | n küçülür. Ayrılıkların bir kısmı hesaptan düşer, PABAK yükselir (örnekte ayet başına 0,933 → 1,000) | Belirsiz içeren ayet ayrı bir "bilinmiyor" sayısıyla yazılır | `uyum.py`'de alan bazlı "belirsiz → eksik" kuralı (v0.3) | **md. 103b kural 2'den ayrılır** ("birincil κ / α'da iki belirsiz tek kategori"). Bu bir usul değişikliğidir: seçilirse kart **Seviye 3**'e çıkar ve md. 103b'nin bu alanda istisnası olarak kaydedilir. Uyumu yukarı yanlı gösterir |
| **(d)** | Ertele | — | — | — | (i)'deki (d) ile aynı. Ek olarak 0.2-4'teki ad çakışması şemaya donar |

### Sentetik örnek (kurgu veri; sûre 37 yok; API yok; `PYTHONHASHSEED=0`, rastgelelik yok; betik Ek A)
Kurgu: 20 tetikli ayet, 32 tetik kelimesi, iki okuyucu (A, B).
- 12 ayet tek tetikli; ikisi de "kozmik".
- 4 ayet 9:36 kalıbında: üç tetik, biri "anlam dışı", ikisi "kozmik". İki okuyucu aynı. Her birinde 2 erişilemez gölge geçişi.
- 2 ayette (V1, V2) bir tetikte ayrılık: A "anlam dışı", B "kozmik". Öteki tetik ikisinde de "kozmik". V1'de 1 erişilemez geçiş var.
- 1 ayette (W1) "kozmik-mecaz" / "kozmik" ayrılığı.
- 1 ayette (Z1) iki tetik. A ikisine de "anlam dışı" der. B birine "anlam dışı", ötekine "belirsiz" der (S1 senaryosu). 1 erişilemez geçiş. S2 senaryosunda B de ikisine "anlam dışı" der.
Ayet başına kolda okuyucunun ayete toplama kuralıyla (en güçlü değer) yazdığı varsayıldı.

| Senaryo | Birim | `belirsiz` | n | uyuşan | Po | en büyük pay | seyrek? | k | PABAK | κ | md. 133'e göre birincil |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | tetik başına | (a) md. 103b kodu | 32 | 28 | 0,875 | 0,766 | hayır | 4 | 0,833 | **0,668** | **κ** |
| S1 | tetik başına | (b) ayrı 4. değer | 32 | 28 | 0,875 | 0,766 | hayır | 4 | 0,833 | 0,668 | κ |
| S1 | tetik başına | (c) eksik veri | 31 | 28 | 0,903 | 0,790 | hayır | 3 | 0,855 | 0,716 | κ |
| S1 | ayet başına | (a) | 20 | 19 | 0,950 | 0,950 | **evet** | 4 | **0,933** | 0,487 | **PABAK** |
| S1 | ayet başına | (b) | 20 | 19 | 0,950 | 0,950 | evet | 4 | 0,933 | 0,487 | PABAK |
| S1 | ayet başına | (c) | 19 | 19 | 1,000 | 1,000 | evet | 3 | **1,000** | tanımsız | PABAK |
| S2 | tetik başına | (a) | 32 | 29 | 0,906 | 0,766 | hayır | **3** | **0,859** | 0,746 | κ |
| S2 | tetik başına | (b) | 32 | 29 | 0,906 | 0,766 | hayır | **4** | **0,875** | 0,746 | κ |

G-2b (erişilemez toplam 10 geçiş): S1'de A katı 1 / geniş 1; **B katı 0 / geniş 1** (Z1'deki tek "belirsiz" B'nin sayısını 0 ile 1 arasında değiştirir). S2'de A ve B 1 / 1.

**Okuma.**
1. Aynı kurgu verisi, iki birimde: tetik başına κ 0,668 (birincil; n ≥ 30 olduğu için bant verilir, nokta < 0,67 → `guvenilmez`). Ayet başına PABAK 0,933 (birincil; n = 20 < 30 → bant yok).
   Ayet başına birim V1, V2 ve W1'deki üç ayrılığı toplama kuralıyla siler. Alanı seyrek yapar ve birincil ölçüyü κ'dan PABAK'a çevirir.
2. `belirsiz` gözlenmezse (S2) (a) ile (b) yalnız k'da ayrılır (3 / 4). PABAK 0,859 / 0,875 olur. Gözlenirse (S1) ikisi aynı sayıyı verir. (c) ise belirsiz birimi atar ve uyumu yükseltir.
3. G-2b'de tek bir "belirsiz" bir okuyucunun sayısını değiştirebilir. (a)'nın iki yönlü raporu bu oynaklığı görünür kılar.
Sayılar kurgudur. Pilotta hangi seçeneğin hangi değeri vereceğini göstermez, yalnız seçeneklerin sayıyı **nasıl** farklılaştırdığını gösterir.

**Ne zaman önerildi (beyan).** Soru: denetim `rapor_golge_kart.md` "Ek — md. 131 işleniş teyidi" H-3 (Mercek Oturum 25 gece; Q-26 diff'inden sonra, md. 131'den sonra). Şema 1.1.4'te
§12-7'ye alındı. Bu kartı, seçenekleri, sentetik örneği ve §0.3 araç sayımını matematikçi Mercek Oturum 28'de (2026-12-11) yazdı. Bu, Q-26 diff'inden (md. 126–127) **sonra**, pilottan
**önce**. Sûre 37 okunmadı; hiçbir okuyucu kaydı yok. Alt soru 1 (c)'nin kaynağı KZ2 B. Alt soru 2'deki iki yönlü G-2b sayısı bu taslakta önerildi (emsal şema §3 `emin_degil`).
Eğilimi bildiren uzman seçenekleri kendisi yazdı.

**Kota ve kayıt.** Koşu yok, API çağrısı yok. Açık ön-kayıt 1 (Okuma 2 şeması); yeni ön-kayıt açılmaz. Seviye 2. Alt soru 2'de (c) seçilirse kart Seviye 3'e çıkar.

**Eğilim.** Yönetici: yönetici belirleyecek · matematikçi görüşü: **alt soru 1 (a) tetik başına**, ikinci tercih (c); **alt soru 2 (a) md. 103b kodu + iki yönlü G-2b**, ikinci tercih (b).
Gerekçe: (a) ile kayıt, `aday_yanit`, K2, `anlam_no` raporu ve G-2b tanımı aynı birimde olur. Karışık ayetteki ayrılık silinmez. Örnekte ayet başına birimin uyumu yukarı gösterdiği görülüyor.
Alt soru 2 (a), md. 103b'yi bu alanda da aynen uygular, ad çakışmasını kod değişikliği olmadan çözer ve md. 98b'nin `belirsiz` adını birincil kolda korur.

**Sade:** Bir ayette birden çok "gök / yer / gün" kelimesi olabilir (9:36'da üç). (1) Okuyucu her kelimeye ayrı ayrı "kozmik mi?" diye mi cevap versin, yoksa ayete tek cevap mı? Tek cevapta
okuyucuların bir kelimedeki ayrılığı görünmez olur ve uyum olduğundan yüksek çıkabilir. (2) "Emin değilim" cevabı nasıl sayılsın: projenin her alanda kullandığı iki "belirsiz" koduyla mı,
bu alana özel ayrı bir cevap olarak mı, yoksa hesaptan düşülerek mi?

**Gereği (seçime göre).**
- Şema §3 🜂 satırı: `tetik_gecerli`'nin birimi ((a): "her `k_tetik` adayı için bir değer, `aday_id`'ye bağlı; `el_ek` tetikte token adresi"). Değer eşlemesi ((a): "`belirsiz` = md. 103b
  birincil kolundaki birleşik belirsiz; okuyucu `belirsiz_metin` / `belirsiz_okuyucu` yazar"). `aday_yanit.karar: ret` olan adayda `tetik_gecerli` kuralla `uygulanmaz` (yapısal eksik,
  md. 103b kural 1). Bu son cümle yönetici / dilbilimci önerisi olarak kod kitabı kartında teyit edilir.
- Şema §4 ölçek satırı: "`tetik_gecerli` PABAK" yanına birim ("tetik başına, blok kümeli"). md. 133 sırası değişmez.
- Şema §6 G-2b paragrafı (Q-57 (a) ise): "katı ve geniş iki sayı"; `aday_yanit: ret` olan tetik G-2b'de anlam dışı sayılmaz, ret içeren ayet sayısı ayrıca yazılır (öneri). §12-7 "kapandı (md. N)".
- `GOLGE_KARSILASTIRMA_TASLAK.md` §2 (okuyucu kayıtları satırı), §4 G-2b satırı, §8 madde kopyası (bayt eşitliği korunur). Sentetik ölçüte "karışık / tümü anlam dışı / anlam dışı + belirsiz /
  ret içeren ayet" girer (denetim §5 "G-2b kalırsa" eksiği).
- `uyum.py`: (a)+(a) seçilirse kod değişmez. Kod kitabı alan tanımı `duzey: oge`, `anahtar: aday_id`, `deger_kumesi` = [kozmik, kozmik-mecaz, anlam dışı, uygulanmaz, belirsiz_metin,
  belirsiz_okuyucu] olur. `uyum_sinama.py`'ye öğe düzeyi `tetik_gecerli` sınaması (yukarıdaki S1 / S2 kurgusuyla beklenen k ve PABAK) eklenir: Seviye 1 betik eki, denetimle.
  Alt soru 1 (c) ya da alt soru 2 (b) / (c) seçilirse v0.3 gerekir (alan bazlı anahtar ya da ad eşlemesi). Yeni denetim turu gerekir.
- `golge_karsilastirma.py` (yazılmadı): G-2b'yi öğe düzeyinde okur. Eksik `tetik_gecerli` (okuyucu bir tetiği boş bıraktıysa) ayeti G-2b dışında bırakır ve sayısını G-10'a yazar.

---

## K-A5b — Bir ayette kaç K-kaydı (`kacirilan` kaydı) olabilir · Seviye 2 (ön-kayıt tanımı) · tek kart, örnekli

**Ne karar veriliyor.** `kacirilan`, okuyucunun **tetiksiz** bir ayette fark ettiği kozmik ifadedir (KZ2 B: {yok / var + ifade + önerilen sınıf}). Şema bir ayette en çok bir kayıt mı
yazılacağını, birden çok mu yazılabileceğini söylemez (denetim O-1). Bu, uyum hesabını etkilemez (`kacirilan`'da α yok, şema §4). Gölge karşılaştırmasının sıkı eşleşmesini (G-3) ve
kayıt sayılarını (G-5, G-6, G-9) etkiler. `kacirilan` duyarlılık sınaması ayet düzeyindedir ve etkilenmez.

**Örnek (13:13; Arapça `veri/kuran_veri.json`, NFC'lenerek; meal Okuma 1'den, `notlar/okuma_metni.json`; yalnız bu kart içindir, okuyucu paketine ve kod kitabına girmez, çünkü ayette fark 30
lemmaları var):**
وَيُسَبِّحُ ٱلرَّعْدُ بِحَمْدِهِۦ وَٱلْمَلَٰٓئِكَةُ مِنْ خِيفَتِهِۦ وَيُرْسِلُ ٱلصَّوَٰعِقَ فَيُصِيبُ بِهَا مَن يَشَآءُ وَهُمْ يُجَٰدِلُونَ فِى ٱللَّهِ وَهُوَ شَدِيدُ ٱلْمِحَالِ
"Gök gürültüsü hamd ile O'nu tesbih eder, melekler de korkusundan. Yıldırımlar gönderir ve onlarla dilediğini çarpar; onlar ise Allah hakkında tartışıyorlar. O, tuzağı çetin olandır."
Ayette 26 tetikten hiçbiri yok, yani ayet tetiksizdir. Fark 30 kümesinden iki lemma iki ayrı yerde geçer: رَعْد (13:13:2) ve صاعِقَة (13:13:8). Aralarında 5 kelime var (13:13:3–7). Bu, md. 131 ikincil
kolu için bir örnektir. 37 dışı araç sayımında birincil gölge 51'de böyle uzak bir çift yoktur (§0.3).
Kurgu: bir okuyucu iki ifadeyi de fark ederse:
- **çok kayıt:** iki kayıt yazar, [2] ve [7–8]. Sıkı eşleşme 2 / 2.
- **tek kayıt, dar aralık:** birini seçer, [2]. Sıkı 1 / 2, gevşek 2 / 2, ayet düzeyi 1 / 1.
- **tek kayıt, geniş aralık:** [2–8]. Sıkı 2 / 2, ama aralık aradaki 5 kelimeyi de (melekler, korku …) kapsar. Geniş aralık sıkı eşleşmeyi gevşeğe yaklaştırır.

| | Seçenek | Kayıt biçimi | G-3 (sıkı / gevşek) | G-5 / G-6 / G-9 | Kodlama yükü | Bedel |
|---|---|---|---|---|---|---|
| **(a)** | **Çok**: ayette sıfır ya da daha fazla K-kaydı; her biri ayrı aralık + önerilen sınıf | `kacirilan: {durum: yok}` ya da `{durum: var, kayitlar: [{ifade, sinif}, …]}`. Doğrulayıcı: aynı ayette aralıklar çakışmaz | Sıkı eşleşme yapı gereği eksik saymaz | G-5 kayıt sayısı okuyucunun bölme alışkanlığına bağlıdır (bir ifadeyi bir ya da iki kayıt yazmak). Bu yüzden kayıt düzeyi sayının yanında ayet düzeyi sayı da verilir (G-6'da zaten var, G-5'e eklenir) | Liste; doğrulayıcıya çakışma kuralı | Kayıt sayısı oynaklığı. Okuyucu aynı ifadeyi iki parçaya bölebilir |
| **(b)** | **Tek**: ayette en çok bir K-kaydı (bir aralık + bir sınıf) | `kacirilan: {durum: yok}` ya da `{durum: var, ifade, sinif}` | İki ayrı yerdeki geçişte sıkı eşleşme ya eksik sayar (dar aralık) ya da gevşer (geniş aralık). Taslak §3.3'teki kural geçerli olur: G-3 sıkı, ayet düzeyiyle birlikte raporlanır. Ayrıca aralık genişliği (kelime) betimlenir | G-5 = K-kaydı olan ayet sayısı. G-9'da iki geçişin tek sınıfı olur | En az | Yukarıdaki iki bedel; iki farklı sınıflı ifade (ör. bir A1 bir A3) tek sınıfa sıkışır |
| **(c)** | **Tek kayıt, çok aralık**: ayette bir kayıt, içinde bir ya da daha çok aralık, tek önerilen sınıf | `{durum: var, ifade: [aralık, …], sinif}` | Sıkı (a) gibi | G-5 (b) gibi; G-9'da sınıf tek | (a)'ya yakın | Farklı sınıflı iki ifade tek sınıfa sıkışır. Sınıf karşılaştırması (G-9) kayıp verir |
| **(d)** | Ertele | — | — | — | — | Şema JSON'u, doğrulayıcı ve `golge_karsilastirma.py` yazılamaz; şema donamaz |

**Sentetik örnek (kurgu; 10 tetiksiz ayet, 12 erişilebilir gölge geçişi; okuyucu A t1).** 8 ayette tek geçiş var, A 4'ünü işaretler. 2 ayette iki uzak geçiş var, A ikisinde de iki ifadeyi fark eder.
- (a) çok: sıkı 4 + 4 = 8 / 12 = 0,667; gevşek 8 / 12; K-kaydı 8, K-kaydı olan ayet 6.
- (b) tek, dar aralık: sıkı 4 + 2 = 6 / 12 = 0,500; gevşek 8 / 12; K-kaydı 6 = ayet 6.
- (b) tek, geniş aralık: sıkı 8 / 12 = 0,667; ama iki kaydın aralık genişliği ortalaması > 5 kelime.
- (c): sıkı 8 / 12; K-kaydı 6.
Tek seçenekte, aynı okuyucu davranışı aralığı nasıl çizdiğine göre 0,500 ya da 0,667 verir. Çok seçenekte bu ayrım okuyucunun aralık çizimine bağlı değildir.

**Ne zaman önerildi (beyan).** Soru: denetim `rapor_golge_kart.md` O-1 (Mercek Oturum 25 gece; Q-26 diff'inden sonra, md. 131 kartı sırasında). Şemada "şema dondurma işi, kullanıcıya
sorulmaz" diye yazılmıştı (denetim §6). Kritik yol planı (K-A5) onu Seviye 2 karta aldı. Bu kartı, (c) seçeneğini, örneği ve sentetik sayıları matematikçi Mercek Oturum 28'de yazdı:
Q-26 diff'inden sonra, pilottan önce. Sûre 37 okunmadı. Eğilimi bildiren uzman seçenekleri kendisi yazdı.

**Kota ve kayıt.** Koşu yok. Açık ön-kayıt 1; yeni ön-kayıt açılmaz. Seviye 2. Not: denetim §6 bu noktayı "kullanıcıya sorulmaz" diye sınıflamıştı. Kritik yol planı onu karta çıkardı.
Seviyeden emin olunamayan iş bir üst seviyeye çıkar (CLAUDE.md), bu yüzden kart Seviye 2'de soruluyor.

**Eğilim.** Yönetici: yönetici belirleyecek · matematikçi görüşü: **(a) çok**, ikinci tercih (b) (taslak §3.3'teki ayet düzeyi kuralı ve aralık genişliği betimlemesiyle).
Gerekçe: sıkı eşleşmenin anlamı okuyucunun aralık çizme tarzından bağımsız kalır. Farklı sınıflı iki ifade ayrı sınıf taşır. Kayıt sayısı oynaklığı ayet düzeyi sayıyla dengelenir.

**Sade:** Okuyucu, "gök / yer" kelimesi geçmeyen bir ayette yine de kozmik bir şey fark ederse not düşüyor. Bir ayette iki ayrı yerde böyle bir şey görürse iki not yazabilsin mi, yoksa tek mi?
Tek notta ya birini seçer ya da iki yeri tek uzun parça olarak işaretler. İkisi de gölge karşılaştırmasındaki sayıyı biraz bozar.

**Gereği (seçime göre).**
- Şema §3 🜂 `kacirilan` tanımı: alt alan adları (`durum`, `ifade`, `sinif`; taslak §3.3'te geçici) ve kardinalite. (a)'da `kayitlar[]`, doğrulayıcıya "aynı ayette aralıklar çakışmaz" kuralı.
- Şema §6 "K-kaydı" cümlesi ("tek ise G-3 sıkı sonucu ayet düzeyiyle birlikte raporlanır"): (a) / (c)'de bu yan cümle kalkar ya da "kayıt ve ayet düzeyi" olur; (b)'de kalır ve aralık genişliği
  betimlemesi eklenir. Taslak §3.3 "Kardinalite (O-1)" paragrafı ve §4 G-3 / G-5 satırları aynı değişikliği alır (§8 madde kopyasında bayt eşitliği korunur).
- `uyum.py`: değişiklik yok (`kacirilan` α yok). `golge_karsilastirma.py` (yazılmadı): sentetik ölçüte "bir ayette iki K-kaydı, biri geçişi içeren, biri içermeyen" ve "çakışan aralık
  (doğrulayıcı reddi)" vakaları eklenir.

---

## Ek A — sentetik örnek betiği (K-A5a; birebir yeniden üretilebilir)
`PYTHONHASHSEED=0 python3 <dosya>`; rastgelelik yok; κ ve PABAK elle (md. 134 S8 k tanımıyla). `uyum.py` çağrılmadı; bootstrap ve bant yok. "Okuma" maddesindeki bant notu yalnız n eşiği ve
nokta değerinden çıkarıldı. Bu betik `uyum.py`'nin yerine geçmez; `uyum_sinama.py`'ye eklenecek sınamanın beklenen değerlerini verir.

```python
# K-A5 sentetik örnek (kurgu veri; sûre 37 yok; API yok; rastgelelik yok). PYTHONHASHSEED=0
import collections
K,M,D,B="kozmik","kozmik-mecaz","anlam dışı","belirsiz"
def kur(son):
    AY=[]
    AY += [(f"T{i}",[(K,K)],0) for i in range(1,13)]                 # 12 ayet, tek tetik, ikisi de kozmik
    AY += [(f"U{i}",[(D,D),(K,K),(K,K)],2) for i in range(1,5)]      # 4 ayet, 9:36 kurgusu, 2 erişilemez gölge geçişi
    AY += [("V1",[(D,K),(K,K)],1),("V2",[(D,K),(K,K)],0)]           # 2 ayet: bir tetikte ayrılık
    AY += [("W1",[(M,K),(K,K)],0)]                                  # 1 ayet: mecaz / kozmik ayrılığı
    AY += [("Z1",son,1)]                                            # 1 ayet: bütün tetikler anlam dışı (ya da belirsiz)
    return AY
SIRA={K:3,M:2,B:1,D:0}  # ayet başına kurgu toplama kuralı: ayetteki en güçlü değer
def ayet_deg(vs): return max(vs,key=lambda v:SIRA[v])
def olc(pairs,kats):
    n=len(pairs); po=sum(a==b for a,b in pairs)/n; k=len(kats)
    c=collections.Counter([a for a,_ in pairs]+[b for _,b in pairs]); pmax=max(c.values())/(2*n)
    pa=collections.Counter(a for a,_ in pairs); pb=collections.Counter(b for _,b in pairs)
    pe=sum(pa[x]/n*pb[x]/n for x in kats); kap=(po-pe)/(1-pe) if pe<1 else None
    pabak=(k*po-1)/(k-1); seyrek=pmax>0.90
    return f"n={n} uyusan={sum(a==b for a,b in pairs)} Po={po:.3f} en_buyuk_pay={pmax:.3f} seyrek={'evet' if seyrek else 'hayır'} k={k} PABAK={pabak:.3f} kappa={'tanımsız' if kap is None else format(kap,'.3f')} birincil={'PABAK' if seyrek else 'kappa'}"
for sad,son in [("S1 (B okuyucusu Z1'de bir tetiğe belirsiz der)",[(D,D),(D,B)]),("S2 (kimse belirsiz yazmaz)",[(D,D),(D,D)])]:
    AY=kur(son); print("==",sad)
    tok=[p for _,ps,_ in AY for p in ps]
    ayt=[(ayet_deg([a for a,_ in ps]),ayet_deg([b for _,b in ps])) for _,ps,_ in AY]
    g=lambda pairs:{v for p in pairs for v in p}
    for ad,pairs in [("tetik başına",tok),("ayet başına",ayt)]:
        print(" ",ad)
        print("    (ii-a) md.103b kodu :",olc(pairs,{K,M,D}|g(pairs)))
        print("    (ii-b) ayrı 4. değer:",olc(pairs,{K,M,D,B}|g(pairs)))
        pc=[p for p in pairs if B not in p]
        print("    (ii-c) eksik veri   :",olc(pc,{K,M,D}|g(pc)),"| düşen birim",len(pairs)-len(pc))
    for oi,on in [(0,"A"),(1,"B")]:
        kati=sum(gg for _,ps,gg in AY if all(p[oi]==D for p in ps))
        genis=sum(gg for _,ps,gg in AY if all(p[oi] in (D,B) for p in ps))
        print(f"  G-2b okuyucu {on}: katı={kati} geniş={genis} / erişilemez toplam={sum(gg for *_,gg in AY)}")
```

## Ek B — denetçiye notlar
1. §0.3 araç sayımının betiği bu taslağa eklenmedi (tek satırlık morph taraması; sûre 37 satırları `s == '37'` ile atlandı). Denetçi bağımsız yeniden sayabilir; beklenen: 1227 / 416 / 96 / 1838;
   gölge 20 ayet (uzaklık 1 → 17, 2 → 3); gölge + fark 30 ayet, uzaklık ≥ 3 olan 6.
2. 0.2-4'teki ad çakışması `uyum.py` v0.2 `tek_esle` okunarak yazıldı; sentetik koşu yapılmadı. Denetçi bunu bir `uyum_sinama.py` vakasıyla teyit edebilir.
3. K-A5b sentetik sayıları elle hesaplandı (betik yok); denetçi yeniden sayabilir.
4. Bu taslak şema dosyasını değiştirmedi. Şema 1.1.7'ye işlenirken bölüm adları korunursa "Gereği" atıfları geçerli kalır.
