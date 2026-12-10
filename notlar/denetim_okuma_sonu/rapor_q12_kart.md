# Denetim — Q-12 dondurma kartı taslağı (Mercek Oturum 27, 2026-12-10)

Denetlenen: `notlar/okuma2/Q12_DONDURMA_KARTI_TASLAK.md` (kozmolog; commit edilmemiş, 209 satır).
Dayanaklar: KARARLAR md. 84b, 98b, 98c, 126, 127; `ciktilar/kor/q26/diff.json`; `yanit_t1..t3.json`; `talimat.md`; `paket/paket.json`;
KZ2 `notlar/ekip_masasi/okuma2_tur2/kozmolog.md` (satır 8–19); `notlar/okuma2/Q26_KOSU_TASLAK.md` §5–§6; `notlar/KUYRUK_okuma2.md` Q-26; `rapor_q26_kosu.md` Ö-5.

## Karar: **KALIR** (kullanıcıya bu hâliyle gitmez)

Sayılar tam doğru. Örnek ayetler doğru. Kalma nedeni ise şu: kartın gerekçe bölümü iki kararı (md. 98b, 98c) yanlış okuyor. Ayrıca eğilim kendi listesini savunan kozmologdan geliyor; Q26 §6 kartta yöneticinin eğilimini istiyor.

## Otomatik denetimler
- `turkce_denetim.py` (tablolar/ içinden): karşılıksız kök 0; eksik kök 0 (6236 ayet).
- `anahtar_denetim.py` (`PYTHONHASHSEED=0`): taban dosyasıyla tek fark "taranan anahtar/sabit" satırı (83780 / 83696). BOZUK 258 = 258. Bu sayı `rapor_q26_kosu.md`'deki değerle aynı. Bilinen sayım kayması, kart kaynaklı değil.
- `boyut_denetim.py`: rc 0.
- Kartta yazılı 10 SHA'nın hepsini yeniden ölçtüm (morph, morph_duzeltme, envanter, KZ2, diff, paket, talimat, t1–t3). Hepsi eşleşti.
- `git status`: yalnız iki izlenmeyen dosya var (`rapor_q26_kosu.md`, kart). Takipli dosyalarda değişiklik yok.

## 1. Sayılar: hepsi doğru (bağımsız hesap)
Hesabı `diff.json`'a bakmadan, yanıt metinlerini (`yanit_t*.json` → `metin`) yeniden ayrıştırarak yaptım:
- T1 69/18/51/8, sınıf farkı yalnız فَلَك. T2 97/22/75/4. T3 108/23/85/3.
- Çoğunluk 100/22/78/4. Kesişim 62/18/44/8. Birleşim 112/23/89/3.
- (b) |KZ2 ∪ T1| = 77. (b′) |KZ2 ∪ çoğunluk| = 104. (c) 40 lemma, hepsinin n ≥ 2 olduğu doğrulandı; dağılım A1 6 / A2 8 / A3 24 / A4 2 → 66. (d) 26 + 51.
- Ek A (89 satır): eksik ya da fazla lemma yok. T1/T2/T3 sınıf sütunu, n ve "1. tekrar" sütunu 89 satırın hepsinde yanıtlarla aynı (0 fark).
- §3 grup sayıları (birleşim / çoğunluk / 1. tekrar) Ek A'dan yeniden toplandı ve hepsi tuttu. Toplamlar 89 / 78 / 51.
- §1'deki "2. ve 3. tekrar bu iki gruptan 30 lemma aldı" ifadesi ikisinin birlikte seçtiği lemmaları sayıyor (n = 2), sayı doğru. Birleşimde ise 36 lemma var. Kısa kartta "ikisi birden 30" diye yazılmalı.

## 2. Örnek ayetler
- 44 (lemma, ayet) çiftini `veri/morph.txt` LEM alanıyla (NFC) karşılaştırdım; 44'ünde de lemma geçiyor. Bunlara §3'teki satır içi örnekler (29:14, 28:27, 2:240, 31:34, 15:38, 85:1, 86:1, 81:15, 81:23, 97:5, 18:90, 7:78, 20:39) ile 3:113 ve 21:33 dahil.
- 29 alıntının Arapça metnini morph tokenlarından kurduğum ayet metniyle karşılaştırdım. Hepsi tutuyor; görülen üç fark (13:2, 2:189, 21:33) yalnız vakıf işaretinden (ۖ) kaynaklanıyor.
- Sûre 37'den örnek yok; "37:" yalnız satır 6'daki usul notunda geçiyor.
- **Etiketsiz iki meal var:** satır 58'de 25:40 "kötülük yağmuru" (azap) ve satır 62'de 3:113 "gece saatleri". İkisine de "(bellekten)" eklenmeli.

## 3. Bulgular (dosya, satır, sorun, düzeltme)

**B-1 (ağır), satır 86–88: md. 98c yanlış okunuyor.** Kart "md. 98c'nin amacı listeyi kurmak değil, KZ2 A'yı bağımsız bir kurucuyla denetlemekti" diyor. md. 98c'nin başlığı ise "tetik listesinin 37'yi görmemiş ajanla **yeniden kurulması**". Kullanıcının sözü "(a) Bağımsız ajan kurar"; reddedilen seçenek "(b) kozmolog beyanı yeter". Ayrıca KUYRUK Q-26'daki gerekçe (Q-25, Q-19 (d), DNy Y-5) 37 sızıntısına karşı korumadır. 98c, diff'in listeye nasıl yansıyacağını söylemiyor. (a)/(d) lehine kurulan "denetim tüketilir" argümanı bu okumaya dayanıyor.
Düzeltme: Cümle "98c diff'in listeye nasıl yansıyacağını söylemez; kozmologun okuması şu…" diye etiketlenmeli. Ayrıca 98c'nin asıl sorusu kartta açıkça yer almalı: yalnız kozmologda kalan 8 lemma 37'den sızma olabilir mi? Bu soruya kartta yanıt yok. Kozmolog 37'ye bakamaz; o hâlde bu soruyu kim, ne zaman yanıtlayacak?

**B-2 (ağır), satır 68–71 (md. 98b sütunu): (b) ve (c) için uyum yanlış yazılmış.** md. 98b, pilottan sonra yeniden sorulacak olanın seçilmeyen (b) kapsamı ("+ ışık ve atmosfer") olduğunu söylüyor. A1–A4 içindeki ad lemmalarının eklenmesini ertelemiyor. (b) G6 ve G7'yi içermediği için kullanıcının seçtiği kapsamın, yani "(a) A1–A4 ad lemmaları"nın tam içinde kalıyor. Dolayısıyla "Kısmen" ve "pilottan sonra yolunu öne çeker" yazımları yanlış. Aynısı (c) için de geçerli. (a) satırında da yanlışlık var: "pilottan sonra liste yeniden sorulur" yerine "pilottan sonra (b) kapsamı (ışık / atmosfer) yeniden sorulur" yazılmalı.
Düzeltme: (b) ve (c) "uyumlu (kapsam içi)" diye işaretlenmeli. (b′) "uyumsuz" kalmalı, çünkü G7 KZ2 satır 19'da adıyla dışarıda bırakılan atmosfer grubu. (b′) için bir not eklenmeli: md. 127a'da kullanıcı atmosferi dışlayan ölçüt cümlesini (Q-43 (b)) seçmedi. Bu, (b′)'yü haklı çıkarmaz ama ajanın neden G7'yi seçtiğini açıklar.

**B-3 (ağır), satır 82–93: eğilim kimden geliyor.** Q26 §6, kartta "yöneticinin eğilimi" ister ve "seçenek metnini yönetici yazar" der. KUYRUK Q-26'daki eğilim ise "KZ3 §4: kozmoloğun kendi listesini onaylamaması ilkesi"ne dayanıyor. Kart, kendi listesinin denetimini okuyan kozmologun, kendi listesinin donmasını ((d), ikinci tercih (a)) önermesi oluyor. Kozmolog kendi eksiklerini açıkça yazmış (satır 91); bu iyi. Yine de bu bir çıkar çatışması.
Düzeltme: §6, "kozmolog görüşü" diye etiketlenip ayrı tutulmalı. Kullanıcıya giden kartta eğilim yöneticinin olmalı (gerekirse matematikçi görüşüyle).

**B-4 (orta), satır 72 ve 92: (d) yeni bir analiz tanımıdır ama işareti eksik.** "Gölge liste – `kacirilan` karşılaştırması" pilot ön-kaydına yeni bir ölçüm ekliyor. Kart bunu yalnız §6 madde 3'te, "Seviye 3 maddesi **olabilir**; kotaya … yönetici bakmalı" diye çekingen biçimde söylüyor. (d) satırında hiç yok. Seviyeden emin olunamayan iş bir üst seviyeye çıkar; dolayısıyla Seviye 3.
Ayrıca:
- (i) Tanım eksik. Hangi sayılar raporlanacak? "Çoğunluk 78 ikincil" ne işe yarayacak? Bunlar açık çatallar.
- (ii) "Dondurulmuş öngörü" ifadesi fazla iddialı. Ölçü ve eşik olmadığı için ("α yok, eşik yok") bu yanlışlanabilir bir öngörü değil, betimsel bir karşılaştırma.
- (iii) (d) de diff görüldükten sonra tasarlandı. (c) için yazılan "sonradan" etiketi (d)'ye de yazılmalı.
Düzeltme: (d) satırına "yeni analiz tanımı, ön-kayıt kotasına girer (en çok 2 açık), Seviye 3, tasarımı matematikçi yapar, diff görüldükten sonra önerildi" yazılmalı. Yönetici açık ön-kayıt sayısını karta yazmalı.

**B-5 (orta), satır 36 ve 61: KZ2'de yazmayan nitelemeler KZ2'ye atfediliyor.**
- "KZ2 A4'ü 'zaman ölçeği' geniş anlamında kurmuştu": KZ2 satır 11'de "A4 zaman birimi" yazıyor; "ölçek" sözcüğü yok.
- "KZ2 A2 sınıfını 'gök cismi ve onun yolu' diye kurmuştu": KZ2 satır 9'da "A2 gök cismi" yazıyor; "yol" yok.
Bunlar kozmologun bugünkü sonradan açıklaması. Düzeltme: "kozmologun bugünkü açıklaması; KZ2'de yazılı değil" etiketi eklenmeli. فَلَك için önerilen "A2 kalır" bu yüzden KZ2'nin metnine değil, kozmologun beyanına dayanıyor.

**B-6 (hafif), satır 61: فَلَك notlarının hangi tekrara ait olduğu yanlış.** Kart, "yörünge; cisim değil" notunu T2 ve T3'e veriyor. Yanıtlardaki gerçek durum:
- T1: `secilen` alanında "yörünge; gök öğesi" (A1), `sinirda` alanında "yörünge; cisim değil".
- T2: `sinirda` "yörünge; cisim değil".
- T3: `sinirda` "yörünge, A1/A2".
Düzeltme: Notlar tekrar ve alan adıyla birlikte yazılmalı.

**B-7 (orta), satır 71: (c)'nin iki sonradan seçimi satırda görünmüyor.** "Grup sınırları diff görüldükten sonra çizildi" uyarısı yalnız satır 89'da (§6) var; (c) satırında yok. Ayrıca (c), birincil düzey (1. tekrar) yerine ikincil düzeyi (çoğunluk) kullanıyor. Bu da bir seçim: aynı gruplar 1. tekrarla alınsa حِجَج، مَطْلَع، رَجْفَة eklenir ve sayı 43 olur. آناء'nın sınıfı da ajan çoğunluğundan sapıyor (A4 → A3); bu sapma yazılmış, iyi.
Düzeltme: (c) satırına şu eklenmeli: "gruplar ve 'açıkça uyar' yargısı diff görüldükten sonra kozmologca çizildi; eşik ikincil düzey (çoğunluk); آناء sapması".

**B-8 (orta): Ö-5 karta yansımamış.** `rapor_q26_kosu.md` Ö-5, ajanın notlarında Kur'an'a özgü anlam bilgisi bulunduğunun (ساعَة, سَبْت, طُور) `kaynagi_tanidi` emsaliyle anılmasını istemişti. Kartta yok. Ayrıca kör ajan ile kozmolog aynı model (claude-opus-5-5). Bu iki durum, "bağımsız kurucu" iddiasını her iki yönde de sınırlıyor: ortak sonuçlar ortak model önbilgisinden gelebilir.
Düzeltme: Dondurma kaydında `bilinen_sinirlar` alanına ve karta birer satır eklenmeli.

**B-9 (hafif), satır 80: md. 98b'ye dayanmayan bir atıf.** "md. 98b'ye göre bu soru [çıkarma] pilottan sonra `tetik_gecerli` oranlarıyla sorulabilir." md. 98b çıkarmadan söz etmiyor. Düzeltme: "öneri" diye etiketlenmeli.

**B-10 (hafif): Q26 §6'daki şart yalnız kısmen karşılanmış.** §6, her "yalnız" lemma için örnek ayet istiyor. Yalnız kozmolog tarafındaki 8 lemmanın hepsinin örneği var. Yalnız ajan tarafındaki 89 lemma için ise yalnız grup temsilcileri var. Kullanıcı kartı için bu kabul edilebilir, ama sapma açıkça yazılmalı.

## 4. Kullanıcıya gidecek kısa kart (öneri; yönetici yazar)
- **Çıkarılmalı:** §2, §3, Ek A, §7 ve uzun gerekçe (ek dosyaya taşınır, yol + SHA verilir); fizik dışı yorum cümleleri; kozmologun eğilim paragrafı (ayrı "kozmolog görüşü" bağlantısı olarak kalabilir).
- **Kalmalı / eklenmeli:**
  1. Tek satırlık diff: birincil 69 / 26 / ortak 18 / yalnız ajan 51 / yalnız kozmolog 8 / sınıf farkı 1 (فَلَك). A1'in iki farklı okunduğu tek cümleyle (ölçüt belirsizliği).
  2. Örnek ayet çifti, her iki yönü de göstermek için:
     - yalnız ajan: 9:36 إِنَّ عِدَّةَ ٱلشُّهُورِ عِندَ ٱللَّهِ ٱثْنَا عَشَرَ شَهْرًۭا "Allah katında ayların sayısı on iki aydır" (bellekten);
     - yalnız kozmolog: 13:2 كُلٌّۭ يَجْرِى لِأَجَلٍۢ مُّسَمًّۭى "her biri belirlenmiş bir süreye kadar akar" (bellekten).
     Yalnız 9:36'yı vermek (b)/(c) lehine yanlı olur.
  3. Seçenekler (a) 26 · (b) 77 · (b′) 104 · (c) 66 · (d) 26 + gölge 51, her birine birer Sade satırı. md. 98b uyumu B-2'ye göre düzeltilmiş olmalı. (c) satırında "diff görüldükten sonra" uyarısı, (d) satırında "yeni analiz, ön-kayıt kotası, Seviye 3" uyarısı bulunmalı.
  4. Yöneticinin eğilimi ve tek cümlelik gerekçe; kozmolog görüşü ayrı satırda.
  5. Bilinen sınırlar: A1 belirsizliği; aynı model / Kur'an önbilgisi (Ö-5); 37 sızıntı sorusunun açık kaldığı (B-1).
- Kota: (d) seçilirse yeni bir açık ön-kayıt eklenir. Kartta mevcut açık ön-kayıt sayısı yazılmalı.

## GEÇER için gerekenler
Zorunlu: B-1 … B-5, B-7, B-8 ve etiketsiz iki meal. Önerilen: B-6, B-9, B-10. Bunlar düzeltildikten sonra kısa kart ile kozmolog taslağı arasındaki fark (diff) yeniden denetlenir. Sayılarda düzeltme gerekmiyor.

---

## Ek: kısa kart yeniden denetimi (`notlar/okuma2/Q12_KART_kullanici.md`, yönetici)

### Karar: **KALIR** (yalnız metin düzeltmesi gerekiyor; sayılar doğru)

### Doğrulananlar
- Diff tablosu (satır 14–16): 69/26/18/51/8, 100/26/22/78/4, 62/26/18/44/8. Bağımsız hesapla aynı.
- 1. tekrardaki yalnız ajan dökümü (satır 18): G1 24 + G3 8 + G4 5 + G2a 3 + G5 3 + G2b 2 + G2c 3 + G2d 3 = 51, Ek A'dan yeniden sayıldı. Örnekler doğru: takvim birimleri شَهْر، عام، حِجَج; özel gün adları سَبْت، جُمُعَة، رَمَضان.
- "30 lemma": G6/G7 grubunda 2. ve 3. tekrarın ikisinin birden seçtiği lemma sayısı doğru (birleşimde 36).
- (b) 77, (b′) 104 (G7'nin çoğunluk değeri 15), (c) 66. "(c) 1. tekrarla 69" toplam liste sayısıdır: 26 + 43, eklenen 43 = G1 24, G2a 3, G3 8, G4 5, G5 3. Doğru; açıklık için hücreye "26 + 43 = 69" yazılmalı.
- Yalnız kozmolog satırı (satır 19): 4 lemma 2/3 seçildi, حِين 1/3, ماء، أَجَل، أَبَدًا 0/3. Doğru.
- md. 98b ve 98c okuması (satır 7–8) bu kez doğru: md. 98c'nin diff'in listeye yansıması konusunda sustuğu yazılmış.
- (b′) sapma, (c) sonradan çizilen sınırlar ve ikincil düzey, (d) yeni analiz tanımı (Seviye 3) ve sonradan tasarım etiketlenmiş. فَلَك beyanı kozmoloğun bugünkü beyanı olarak etiketlenmiş. Ö-5 sınır 3'te yer almış.
- Mealler: satır 20'de "meal bellekten" iki örneği de kapsıyor. Örnek ayetler daha önce morph ile doğrulanmıştı. Arapça + meal, (a)…(d), Sade satırı ve eğilim kartta var.

### Bulgular
**E-1 (ağır, olgu hatası), satır 31: "açık ön-kayıtlar: Okuma 2 şema taslağı, U08 = 2, kota dolu".** Kayıtla çelişiyor:
- `OTURUM_2026-12-08_2_KAPANIS.md` satır 35: "Açık ön-kayıt kotası: Okuma 2 şeması + Aile 3 Aşama 1 = 2 (dolu)". Bu sayımda U08 yok.
- md. 129 (KARARLAR satır 2034): Aile 3 Aşama 1 kapandı, "açık ön-kayıt sayısı bir azalır".
- Kayda göre bugünkü sayı 1 (Okuma 2 şeması). U08'in durumu (`ONKAYIT_U08.md`: "DONDURMAYA HAZIR … DONDURULMADI") kotaya hiç sayılmamış.

Bu sayı (d)'nin sonucunu değiştiriyor ("ayrı dosya açılamaz"). Düzeltme: Ya sayı 1 yazılır, ya U08'in açık sayıldığı bir kayıtla (md. numarası) gösterilir. Gösterilirse 12-08 sayımının hatalı olduğu da ayrıca kayda geçer.

**E-2 (orta), satır 37 ve 42: "ajan listesinden eklenen hiçbir lemma 37 kaynaklı sızıntı taşıyamaz".**
- Fazla güçlü bir iddia ve kartın kendi 3. sınırıyla çelişiyor. Ajan 37'yi bu projede görmedi; ama aynı model ailesinden ve Kur'an'ı (37 dahil) önceden tanıyor (Ö-5).
- Doğru cümle şu olur: "proje içi maruziyetten (Okuma 1'de 37'nin okunması) gelen sızıntıyı taşımaz; model önbilgisi kapatılamaz".
- "ماء، أَجَل، أَبَدًا، حِين genel sözcüklerdir" bir yorumdur ve sızıntı yok izlenimi veriyor. Ya silinmeli ya "yorum, ölçülmedi" diye etiketlenmeli.
- "4'ünü ajanın çoğunluğu seçti" ikincil düzeydir; birincil düzeyde 8'in hepsi yalnız kozmolog tarafında kalıyor. Bu da yazılmalı.

**E-3 (orta), satır 28 ve 42: (b) için "diff görüldükten sonra hiçbir seçim yapmadan".** Fazla iddialı:
- md. 126a, 1. tekrarı diff raporu için birincil düzey olarak belirledi, listeyi kurmak için değil. "1. tekrarı listeye taşı" kuralı diff görüldükten sonra öneriliyor.
- (b)'nin md. 98b'ye uyması da 1. tekrarın A1'i dar okumasına bağlı ve bu diff'te görüldü. 2. ya da 3. tekrar birincil olsaydı (b) sapma olurdu (G7).
- Düzeltme: "birincil düzey önceden belirlenmişti; listeye taşıma kuralı diff'ten sonra önerildi; md. 98b uyumu 1. tekrarın dar A1 okumasına bağlı" yazılmalı. Bunu (b) satırına da eklemek gerekir.

**E-4 (orta), denge, satır 28 ve 43:** (a), (c) ve (d)'nin bedelleri tablo ya da eğilim içinde yazılmış. (b)'nin yöntem bedeli ise yalnız kozmolog satırında var:
- `kacirilan` artık karma bir listeyi ölçer;
- sonradan yapılacak bir denetim için bağımsız kurucu kalmaz;
- 1. tekrar, tekrarlar arasında en uç A1 okumasını yapan tek bir çekiliştir.

Eğilim (b) olduğu için bu bedel (b)'nin "Not" hücresine taşınmalı. Taşınırsa eğilim kartı yanlı kılmaz.

**E-5 (hafif), satır 22: "ajan üç tekrarda da 'zaman birimi değil' diye almadı".** T3'ün notu "belirli süre, ecel" (`sinirda`); "birim değil" notu yalnız T1 ve T2'de var. Düzeltme: "üç tekrarda da almadı; T1 ve T2 notu 'birim değil'".

**E-6 (hafif), satır 42: "md. 98c listenin bağımsız ajan tarafından *kurulmasını* seçti".** Doğru. Ama satır 8'deki "98c listeye yansımayı söylemez" ile birlikte okunmalı. Gerekçe "98c'nin ruhuna en yakın" diye yumuşatılmalı, "98c gerektirir" izlenimi vermemeli.

### GEÇER için gerekenler
E-1 … E-4 zorunlu, E-5 ve E-6 önerilir. Sayılarda düzeltme gerekmiyor. Düzeltmeden sonra kısa bir fark (diff) teyidi yeter.

**Ek 2 (kısa fark teyidi, E-1…E-6 sonrası): KALIR (tek satır).** E-1 (açık ön-kayıt 1, kaynak gösterildi), E-2, E-3, E-4 ve E-6 doğru işlenmiş; eğilim (a), ikinci tercih (b), kozmolog görüşü ayrı satırda; denge sorunu yok. **Kalan:** E-5 yalnız satır 19'da düzeltilmiş; satır 22'de hâlâ "ajan üç tekrarda da 'zaman birimi değil' diye almadı" yazıyor (T3 notu "belirli süre, ecel"). Düzeltme: "ajan üç tekrarda da almadı (T1–T2 notu 'birim değil')". Hafif öneri: satır 42'deki "md. 98b'nin öngördüğü … genişleme" ifadesi, 98b'nin pilot sonrasında yeniden soracağı şeyin "(b) ışık / atmosfer kapsamı" olduğunu açıkça yazsın; satır 3'e "E-1…E-6" eklensin. Satır 22 diff ile teyit edilince GEÇER.

**Ek 3 (son teyit): GEÇER.** Satır 22 önerilen metinle düzeltilmiş; kartta "zaman birimi değil" ifadesi artık yok (0 eşleşme). Satır 3'e E-1…E-6 eklenmiş. Satır 42, md. 98b'nin pilottan sonra yeniden soracağı şeyi "(b) ışık / atmosfer" kapsamı olarak açıkça yazıyor. Açık bulgu kalmadı. Kart `notlar/okuma2/Q12_KART_kullanici.md` henüz izlenmiyor; commit'e girmesi gerekiyor.
