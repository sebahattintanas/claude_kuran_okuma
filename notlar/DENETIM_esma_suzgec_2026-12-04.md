# Bağımsız denetim — esmâ ön-kaydı hazırlık adımları (HEAD 9e7de13, 2026-12-04)

Denetçi: bağımsız ajan, salt-okur; çalışma `/tmp/denetim` kopyasında. Genel hüküm: **kritik bulgu yok**; sayılar aynen
yeniden üretildi; "süzgeç eşiği geçemedi → ana tanım `e_el`" hükmü sınanan her senaryoda değişmiyor. Üç ORTA bulgu.

| no | ciddiyet | bulgu |
|---|---|---|
| 1 | TEMİZ | §8.4'teki iki SHA, d128e2c, 4980723 ve HEAD'de aynı; dondurmadan sonra değişiklik yok. |
| 2 | TEMİZ | Süzgeç yalnız morph.txt ve esma_listesi.json okur; el kararı okumaz; Arapça lemma sabiti yok (dört kök). |
| 3 | ORTA (görüş) | Süzgeç §4.2'yi hem genişletir (Rab çapa; 3. tekil ve inne'ye bitişik 1./2. şahıs zamiri gönderge denetimsiz; belirli bağımsız ad, ayet başı muzâf, belirli muzâfun ileyh, nekre çift ad) hem daraltır (her çoğul; harf-i cerli her ad; lafız GEN iken bedel; 'kefâ bihî'; dûn / ğayr yalnız bitişikse; dişil). Yanlış pozitif örnekleri: 12:55, 27:39, 20:71, 12:43, 12:30, 17:68, 10:31. |
| 4 | TEMİZ | n=810; 303/46/31/430; κ 0,8052; duyarlılık 0,8682; kesinlik 0,9072; mühür 461/509; geniş 2277/2325 — bağımsız hesapla aynı. |
| 5 | TEMİZ | Token kümesi, son-üç tanımı (6236 ayette kayıtla fark 0), dar payda, hüküm mantığı doğru. Düşük notlar: satır 22'de ölü ifade; geliştirme mühür uyumu iki betikte 792/823 ↔ 793/827 (eksik kararlı ayetler farklı ele alınmış; kabul ölçüsü değil). |
| 6a | ORTA | 804 el kararının 345'i mekanik kuralla (`karar.py`), 459'u elle. Alt küme: mekanik κ 0,852, duyarlılık 0,888 · elle (ek 55 hariç, n=404) κ 0,777, duyarlılık 0,865, kesinlik 0,914. Mekanik-ilâhî 134 kararın hepsi metne karşı okundu, yanlış bulunmadı. |
| 6b | ORTA (doğrulanamadı) | "Önce / sonra" iddiaları commit sırasıyla tutarlı, ama zaman aralıkları (dondurma → sonuç 71 sn) bağımsız kanıt değil; beyana dayanıyor. |
| 6c | TEMİZ | 749 karar süzgeçten önce commit'li (88ef883) ve sonradan değişmedi; ilk çağrının assert'te durması eski dosyayla yeniden üretildi; geliştirme → doğrulama κ düşüşü sızıntı olmadığıyla uyumlu. |
| 6d | TEMİZ | 55 token süzgeç lehine değil: yalnız ek55 uyum 0,855 (2/3/5/45); ek55 hariç κ 0,815, duyarlılık 0,875, kesinlik 0,921, mühür 0,904; ek55 = süzgeç çıktısı varsayımında κ 0,826, duyarlılık 0,878. Duyarlılık her senaryoda < 0,90. |
| 7 | TEMİZ | 55 + 6 + rastgele 40 + 77 uyuşmazlık metne karşı okundu; açık yanlış yok. Tartışmalı: 25:59:17 (35:14:18 emsaliyle tutarsız — en güçlü itiraz), 12:76:33, 13:7:15, 10:25:5; 23:14:21 / 21:89:11 ilke notu. Eksik 6 karar doğru. |
| 8 | TEMİZ | 6236 ayet, 2203 token, ilâhî 1063, değil 1140, kararsız 0; KARAR = kayıt; çift anahtar yok. Notlar: depo kökünde bayat esma_kayit.json; kayıttaki muhur / cift / ton alanları e_oto temelli (1336 mühürlü ayetin 700'ünde e_el'e göre mühür yok). |
| 9 | TEMİZ | H1-H4 koşulmamış; §1-§7 ve §9 b58c430'dan beri değişmemiş. Not: edim ek ön-kaydı aynı korpusta celâl tonuyla test koşmuştu (H2'nin ton değişkeni görülmüş oldu). Belge başlığında hâlâ "Durum: TASLAK". |
| 10 | BULUNDU | 794 = 810 − 16 (D2'li hayy 12 + hâd 4): D2 uygulanmadan 70 lemmayla sayım. |

Doğrulanamayanlar: süzgecin yalnız geliştirme kümesiyle yazıldığı; 55 kararın süzgeç çıktısına bakılmadan verildiği; payda
kararının koşudan önce verildiği; 345 mekanik kararın insan gözünden geçip geçmediği; 804 kararın tamamı tek tek okunmadı.

## Denetim 2 — 211 mekanik 'degil' kararı (kullanıcı kararı md. 20a)

Bağımsız ajan 211 / 211 kaydı ayet metniyle okudu: **yanlış 0 · tartışmalı 1** (10:25:5 'dâru's-selâm' — 6:127 emsaliyle 'degil' kalır).

| kural | n | doğru | yanlış | tartışmalı |
|---|---|---|---|---|
| çoğul insan göndergeli | 82 | 82 | 0 | 0 |
| 'fi'l-âxira' emsali | 61 | 61 | 0 | 0 |
| esmâ adı esmâ dışı göndergeyle | 53 | 52 | 0 | 1 |
| olumsuz nekre ehad | 15 | 15 | 0 | 0 |

- Mekanik çoğul kuralı yalnız üç lemmayı yakalıyor (mü'min 66, evliyâ 14, ensâr 2); azamet çoğulu ya da üstünlük tamlaması yok. 804'teki 128 çoğul / ikil tokenin hepsi çoğul ilkesine (md. 20c) uygun: elle 'ilahi' 5 (15:23:6, 21:51:9, 21:81:14, 21:89:11, 23:14:21, 28:58:17 arasından morfolojide çoğul olanlar), elle 'degil' 41, oto 'degil' 82.
- Değer doğru, kural etiketi yanıltıcı (toplu eşitlemede düzeltilecek): 10:10:8 ve 17:7:11 ('âhir' = son; âhiret değil), 12:4:8 (sayı bileşeni), 19:14:1 ve 19:32:1 (insan sıfatı 'berr'), 16:21:3 (gönderge putlar).
- **Kapsam sınırı (dondurulmuş liste):** Allah'ı niteleyen bazı çoğul kalıpların lemması 72'lik esmâ setinde yok, bu yüzden sayıma hiç girmiyor: erhamu / hayru'r-râhimîn (12:64, 12:92, 21:83, 23:109, 23:118), hayru / ahkemu'l-hâkimîn (10:109, 11:45, 12:80), hayru'r-râzikîn (22:58, 23:72), le-kâdirûn (23:18, 23:95), hâfizûn (15:9, 21:82), hâsibîn (21:47), fâilîn (21:79, 21:104), münzilîn (23:29), müntekimûn (32:22). Liste SHA ile dondurulduğu için eklenmez; kayıt olarak durur.
- Yan gözlem: depo kökündeki `esma_kayit.json` bayat (2969 ayet); geçerli olan `tablolar/esma_kayit.json`. JSON'daki lemma dizeleri 35 kayıtta morph.txt ile bayt düzeyinde farklı (Unicode sırası) — birleştirme anahtar (k) üzerinden yapılır, lemma dizesiyle değil.

## Denetim 3 — aday 435 kapı betiği, KOŞUDAN ÖNCE (HEAD 8dd51e1)

Hüküm: **KOŞULABİLİR**. Denetçi gerçek 35 kavramla hiçbir p / null / medyan hesaplamadı (yalnız sayım); sınamalar yapay kümelerle.

- TEMİZ: SHA'lar §8.11 ile aynı; 35 ad aynen çözülüyor, geçiş sayıları eski dosyayla birebir; medyan tanımı, dilim ataması, havuz, iki örnekleme dalı, p yönleri, eşik, kapı ve bant mantığı, tohumlama doğru; eski `anlamlilik_konum_esli` mantığıyla yapay girdide eşdeğer.
- Yapay yanlış pozitif oranı (200 sahte küme, p ≤ 0,05): 0,010 – 0,050 → nominal düzeyi aşmıyor, tutucu. Yapay güç: lafza yapışık küme 'yakın', uzak küme 'uzak', p tabanda.
- DÜŞÜK: çıktı cwd'ye yazılıyor (elle `ciktilar/`a taşındı); `null_medyan` ve `yon` alanları np.median kullanıyor (yalnız betimleyici); ayrık medyanda iki yönlü p tutucu; 10.000 permle en küçük p ≈ 0,0002, anlamlılık için ilgili kuyrukta en çok 6 null medyanı; lafız tokenları (2699, mesafe 0) havuzda; köksüz 27.161 kelime havuz dışı; null bağımsız çekim varsayar — kümelenmiş kavramlarda p iyimser olabilir (ölçülmedi); akış sûre sınırı tanımıyor (tanımda yazılı).

## Denetim 4 — sıra kararı (HEAD 2135bce; 2026-12-05; salt-okur)

Soru: "Şimdi H1-H4 betikleri; 435 ekleri ve tanrısal 1P turu sonraya" önerisi uygun mu? Hüküm: **ŞU DEĞİŞİKLİKLE UYGUN.**

1. **Kayıtsız iki sıra sapması:** `ONKAYIT_435_ek.md` §6 "1P turu → 435 (birincil + Ek A/B/C) → H1-H4" der. (i) Birincil test 1P turu ve ekler olmadan koşuldu; (ii) öneri H1-H4'ü eklerin önüne alıyor. Olgu §8.11-8.12'de yazılı ama sapma olarak değil; 435_ek §8 boş. Ek C'nin birincil için "nakarat sınırlılar hariç" kolu da eksik.
2. **Belirleyici olan dondurma sırası:** bütün betikler ve açık tanımlar tek commit'te dondurulursa koşu sırası sonucu etkilemez. 1P turu elle olduğu için hassas: kapalı protokol + sonuçları bilmeyen ayrı ajan.
3. **H1-H4 için tanımsız noktalar:** nakarat3 tekilleştirme kuralı; mora bandı sınırları; konum üçte-birliği kesimi; H2 tablosu (2×2 mi 3×2 mi, karma ton, sıfır hücre, yön, null kapsamı; "listede 2 isim" notu bayat — celâl 14); mühürün e_el'den yeniden hesabı; H3 istatistiğinin paydası ve yönü; ayet bandı için kavram tokeni çözücüsü; H4 (ağırlık, profil bileşenleri, karıştırılan etiketler, uzaklık, tohum); H1-H4 için tohum / p formülü / yön; Allâhümme'nin `a` bayrağına girip girmediği; güncel duyarlılık kolları; KARARLAR md. 5-8'de söz verilen alt sınıf ek ön-kaydı (yok); O2 (Yûsuf'ta 'rabb' = efendi) ve K4 (kontrol korpusu) bekliyor; belge başlığı hâlâ "TASLAK".
4. **Global payda belli değil:** toplu testin bileşimi ve sayım kuralı hiçbir yerde yok; H-e1'in ve kapının girip girmediği karara bağlanmamış. Şimdi koşulursa sonuç yalnız "yerel α = 0,0125; nihai hüküm bekliyor" diye raporlanır.
5. **H3'te yapısal örtüşme:** çeper bandı = Rab kavramı = `r` bayrağı (975 token), H3 null'ı mühürü "aynı a/r durumu içinde" karıştırdığı için çeper bağımsız bilgi taşımaz. Merkez bandı = hüküm kavramı ⊃ 'hakîm' lemması (97 / 186), tipik mühür kapanışı; orta bantta ilim ⊃ ''alîm' (163 / 778), hidâyet ⊃ 'hâd'. Mühür bayrağını üreten token ayetin bandını da üretiyor → H3 totoloji riski taşır, tek başına yorumlanamaz. Öneri: yazıldığı gibi koş; koşudan önce örtüşme notu, doğrulayıcı olmayan ek kollar (esmâ / mühür tokenleri bant hesabından çıkarılarak; Rab çıkarılarak; 'abd çıkarılarak) ve yorum kuralı ilan edilsin.
6. **Denetçinin önerdiği sıra:** sapma kayıtları → kullanıcı kararları (madde 3-5) → 1P protokolü → bütün betikler tek commit'te dondurma + ön okuma → koşu: önce Ek A (K0) + Ek C, sonra H1-H4 → yerel raporlama → 1P turu → Ek B K1-K3 → toplu testte nihai hüküm.
7. Not: "≈2277 ayet" (1P eki taşıyan ayet) sayısı denetçinin kaba sayımıyla 1628; teyit edilecek.

## Denetim 5 — nakarat envanteri ve tekilleştirme önerisi (HEAD 85ee3a0; 2026-12-05; yalnız sayım ve okuma)

Hüküm: envanterin esmâ sonucu sağlam — **gerçek ayet nakaratında ilâhî esmâ yalnız Şuarâ'da** (26:9 … 191; 8 ayet, 16 token, 'azîz + rahîm). Betikte temsil hatası bulundu ve düzeltildi.

- **H1 (düzeltildi):** `kel()` lemmasız bölütte biçim yerine POS etiketini kullanıyor, zamirleri ve mukattaayı tek etikete çökertiyordu. Düzeltilmiş sayılar: tam tekrar **28 öbek / 123 ayet / 95 ikinci-ve-sonraki geçiş** (önce 30 / 129 / 99); yakın tekrar 37 / 96; kapanış kalıbı 70 / 260 (esmâlı 26 / 80). Sahte öbekler: 42:1-2, 21:75/86, 37:119, 37:122.
- **H2:** "en uzun kapanışa atama" öbekleri parçalıyor (öbek sayısı şişik, ayet sayısı doğru). **H3:** ayet başı ve / fe tam tekrarı bozuyor (37:27/50, 37:174/178, 94:5/6 kaçıyor). **H4:** 0,75 eşiği kısa ayette çalışmıyor, kırılgan (0,80 → 53 ayet; 0,60 → 223).
- **Mühür formülleri:** 636 mühürlü ayet, 103 formül (ilâhî lemma dizisi). Aynı sûrede en az iki kez geçen formül: **306 ayet** (envanterin "83 / 80" sayısı eşik ürünü bir alt sınırdır). En sık: gafûr+rahîm 70 ayet / 30 sûre · alîm 55 / 27 · azîz+hakîm 46 / 26 · kadîr 38 / 25 · semî+alîm 32 / 17 · rahmân 32 / 10 · alîm+hakîm 27 / 12.
- **Kaçanlar:** tek kelimesi değişen nakaratlar 92 ayet (Şuarâ 26:139, 158; Kamer 54:18; Sâffât 'selâmun alâ …' 37:79, 109, 120, 130) — ilâhî esmâ 1 (114:2). Ayet başı kalıpları 75 öbek / 316 ayet (esmâ kalıpta değil). **Sûreler arası tam ayet tekrarı 76 öbek / 178 ayet** — ön-kaydın ve nakarat3'ün 'sûre içi' tanımı bunları hiç görmüyor; ilâhî esmâ taşıyan 3 öbek / 7 ayet (39:1 = 45:2 = 46:2; 3:89 = 24:5; 59:1 = 61:1). Mukattaa sûre içinde yinelenmiyor.
- **Rahmân nakaratı mühürü değil Rab sayımını şişiriyor:** sûredeki 35 Rab'lı ayetin 31'i nakarat. 56:74/96 'azîm' ve 55:27/78 'zü'l-celâl' set dışı.
- **nakarat3 alanı:** yalnız sûre içi; tür 'tam' (kalıp ayetin tamamı, 146 ayet) ve 'ic' (4041 kayıt). 'ic' içeren her tekilleştirme okuması mühürü siler (1480 ayet / 268 mühürlü … 143 / 44).
- **Seçenekler** (üçünde esmâ etkisi özdeş: çıkan mühürlü 7, hepsi Şuarâ; Rahmân 30 ayet):
  S1 nakarat3 tür = 'tam' ve kalıbın sûredeki ilk geçişi değil → 103 ayet (ana oturumun sayımı 99; fark 'ilk geçiş' ayrıntısı, betikte sabitlenecek) — denetçinin tercihi: ön-kaydın andığı dondurulmuş alana dayanır, nakarat2 kolunun birebir karşılığı var.
  S2 kelime dizisi birebir aynı ayetler → 95 ayet. S3 = S2 + en az 3 geçiş → 80 ayet.
- **İlk geçişi tutma yanlılığı:** tutulan 28 ilk geçiş baş / orta / son = 14 / 10 / 4; çıkan 95 ayet 9 / 44 / 42. Öneri: temsilci kuralı önceden yazılsın; "son geçiş tutulur" duyarlılık notu.
- Doğrulanamayan: geri çekilen 'son üç içerik lemması' kuralı denetçide 215 / 122, ana oturumda 206 / 116.

## Denetim 6 — H1-H4 tanım önerileri, kullanıcı kararından ÖNCE (HEAD 844ff8e; 2026-12-05; yalnız okuma ve tek değişkenli sayım)

Genel hüküm: 15 önerinin hiçbiri ön-kaydı gizlice değiştirmiyor; 7'si olduğu gibi uygun (2, 3, 4, 5, 7, 9, 12), 8'i değişiklikle uygun (6, 8, 10, 11, 13, 14, 15, 16). Hipotez testi ve H1-H4'e yakın çapraz tablo üretilmedi.

- **2 mora bandı** UYGUN: sınırlar sayı olarak yazılsın (≤27, 28-47, 48-67, 68-99, ≥100); bant boyutları 1248 / 1321 / 1196 / 1240 / 1231; üst bant 100-707.
- **3 konum dilimi** UYGUN: en kısa sûre 3 ayet; 15 tabaka (mora × konum) tekil veride 375-453 ayet, boş / tek üyeli tabaka yok.
- **4 mühür** UYGUN: e_el'den 636 mühürlü (tekil 629); ton cemâl 187, denge 274, celâl 122, karma 47, belirsiz 6; celâl mühürlerinin %38'i tonunu yalnız 'azîz'den alan azîz + hakîm. "Son üç içerik lemması = varsa en çok son üç içerik tokeni" yazılsın (1916 ayette üçten az; 27 mühürlü).
- **5 Allâhümme** UYGUN: 5 token; yalnız 4 ayetin sınıfını etkiler.
- **6 H2 tablosu** DEĞİŞİKLİKLE: koşulsuz celâl + denge birleştirmesi "Not'un yorumu" diye yazılsın; 40 karmanın 15'i yalnız celâl + denge bileşimli (2×2'de karışık değil) — girip girmediği, +0,5 düzeltme, ton_kismi ve güç kuralı önceden yazılsın. Marjinal (tekil): cemâl 187, celâl + denge 396; sınıf A 1618, R 629, AR 193, E 134, 0 3563.
- **7 H2 null** UYGUN: iki ton grubunu birden taşıyan en çok 44 sûre; etkin N raporlansın.
- **8 H3 istatistiği** DEĞİŞİKLİKLE: bantlı ayet 1876 (tekil 1826): merkez 154, orta 1016, çeper 656; bantsız %70. Mühür yalnız bantlı ayetler arasında mı karıştırılacak; 'a/r durumu' = (a, r) dört birleşimi; 2-5 ayetlik tabakalar. 154 merkez ayetin 83'ü bandını yalnız 'hakîm' sayesinde alıyor.
- **9 kavram tokeni** UYGUN: Rab kavramlı ayetler = r bayraklı ayetler (866 / 866); ilâhî esmâ olan kavram tokeni 259 (hüküm 91 / 186, ilim 167 / 778).
- **10 H3 örtüşme kolları** DEĞİŞİKLİKLE: "kaybolma" sayısal tanımlansın; kol 1'de merkez 154 → 72 (güç kaybı), kol 2'de çeper kalmıyor.
- **11 H4 profil** DEĞİŞİKLİKLE: formül log((k+1)/(n−k+1)) ve paydalar yazılsın (ton payı mühürlüler içinde, bant payı bantlılar içinde; z-puanı; sıfır varyanslı sütun atılır). 12 bileşen gerçekte iki üç eksene iner; 39 sûrede mühür, 9 sûrede bantlı ayet yok; ağırlık yalnız 5 sûreyi etkiler.
- **12 H4 null** UYGUN; yorum notu: H4, H1'den bağımsız kanıt değildir.
- **13 tohum / p / yön** DEĞİŞİKLİKLE: her test ve kol için ayrı akış; global eşik çözünürlüğün altına düşerse permütasyon artışı şimdi ilan edilsin (payda > 50 ise H4, > 500 ise H1-H3 eşiği geçemez).
- **14 duyarlılık kolları** DEĞİŞİKLİKLE: §4.3'teki 'belirsiz → denge' kolu eksik; "yön" = etki işareti; "kırılgan"ı hangi kolların tetiklediği yazılsın.
- **15 alt sınıf kolu** DEĞİŞİKLİKLE: şu an koşulamaz — alt sınıf etiketi kayıtta yapılı alan değil (açık etiket yalnız 11 token; yorumdan sayım: inne + kâne ≈ 52, temyiz 23, vecede 4; 29 ayrımsız). Kapalı token listesi dondurulmalı.
- **16 global payda** DEĞİŞİKLİKLE: ucu açık. Envanter: 22 ön-kayıt dosyası; koşulmamış doğrulayıcı yalnız H1-H4; aday havuzu 1042 kayıt (373 açık). Öneri: taban liste H1-H4 + H-e1 = 5; toplu testte koşulan her aday testi paydaya 1 ekler; payda yerel sonuçlardan sonra küçültülemez.
- **Listede olmayanlar:** H1 formülü (R = yalnız R sınıfı; payda tekil ayet; Σ n_s (p_s − p̄)² / Σ n_s); H3 null kapsamı; etki büyüklüğü ve %95 aralık tanımları; H4 yazılım ayrıntısı; bayat alanlar (esma_kayit `bant` / `muhur` / `ton`, `_profil_*`) okunmamalı; 1:1 işareti; **körlük notu** (ton marjinali ve formül sayıları tanım kararlarından önce görüldü); **zayıf null** — H1 ve H4 null'ı ayetleri sûreler arası değiştirilebilir sayar; kontrol korpusu (K4) olmadan olumlu sonuç yalnız "Rab kullanımı sûreden sûreye değişiyor" demektir.

## Denetim 7 — H1-H4 hazırlık zincirinin tamamı (3d9b4bd → 9e888d4; 2026-12-05; bağımsız okuma, yalnız sayım / SHA / diff)

Genel hüküm: **betikler yazılmadan önce düzeltilmesi gerekenler var.** Dondurma ihlali ya da koşulmuş H1-H4 testi yok.

- TEMİZ: bütün SHA'lar (§8.4, §8.11, §9) geçerli; §1-§7 b58c430 ile bayt düzeyinde aynı; kayıttaki sayıların hepsi yeniden üretildi (6236 / 2203 / 1063 / 1140 / 636 / ton marjinali / nakarat 32-131-99-7 ve 28-123-95-7 / 103 formül / bant boyutları / 1034 aday); payda 1039 ve 420.000 aritmetiği doğru (gereken ≥ 415.599; global eşik için sayım ≤ 19); calisma ↔ depo dosyaları aynı.
- **ORTA (4):** md. 26-27'nin 15 kararı henüz ön-kayıtta değil (yalnız karar defterinde).
- **KRİTİK, betik dondurması için (5):** tanım boşlukları sürüyor — H1 formülü; H2 sıfır hücre düzeltmesi, `ton_kismi` mühürlerin yeri, belirsiz → denge kolunda azîz + hakîm'in durumu; H3 istatistik paydaları, 'a/r durumu' = dört birleşim, tek üyeli tabakalar, örtüşme kollarının listesi ve "kaybolursa" sonuç cümlesi; etki büyüklüğü ve %95 aralık; H4 yazılım ve bağ kuralı; 1:1 işareti; kol başına permütasyon; e_oto / e_suzgec kollarında sınıf ve mührün yeniden hesabı.
- **ORTA-yüksek (6) H3 körlüğü:** H3'ün yönü ve kabaca büyüklüğü yayımlanmış sayılardan çıkarılabiliyor ("154 merkez ayetin 83'ü hakîm", "154 → 72", azîz + hakîm 46 ve alîm + hakîm 27 formülü, Rab = r 866 / 866); (8), (9c), (10) kararları bu bilgiyle verildi. Önerilen not: "H3'ün gözlenen yönü tanım kararlarından önce biliniyordu; H3 doğrulayıcı değil, tanımsal örtüşmenin ölçümüdür."
- **ORTA (7-8) H1 / H4 / H2 körlüğü:** `esma_kayit.json` içindeki 89 sûrelik `_profil_N` kayıtları (sûre başına sınıf sayımı ve mühür tonu) okuma boyunca depodaydı; ton ve sınıf marjinalleri, "44 sûre" bilgisi yayımlandı; H2 güç eşiği (10 sûre) 44 bilinerek seçildi. Betikler `_profil_*`, `bant`, `muhur`, `ton`, `cift` alanlarını okumamalı (assert).
- **ORTA (9):** md. 26 (6) yorum değil SAPMA: §5 Not'u koşullu, karar koşulsuz; §4.3 karmayı üç ton düzeyinde tanımlar, 15 celâl + denge karmasının girmesi tanımı birleşik düzeyde yeniden yazar (karma 40 = celâl+denge 15, celâl+cemâl 14, cemâl+denge 11). 15 karma hariç sonuç ek kol olarak raporlanmalı.
- **ORTA (10):** H2 güç kuralı ön-kayıtta olmayan bir çıkış kapısı ("test edilemedi"); kural kalsa da test koşulup sayılarıyla raporlanmalı, "desteklenmedi"nin yerine geçmemeli.
- **ORTA (11):** "yön değiştirme = yalnız işaret değişimi" §6'nın en gevşek okuması; tek yönlü p ve md. 26 (6) ile birlikte hipotez lehine hafif eğilim. Ters yönde: payda 1039, belirsiz → denge ve e_suzgec'in tetikleyici olması, nakarat çıkarma. Sistematik tek yönlü örüntü YOK, karışık. Kolda anlamlılık kaybı sonuç cümlesinde zorunlu tutulmalı.
- DÜŞÜK (13): "numaralı her aday 1 sayılır" havuzun `kural` metninde yazmıyor; 2026-08-20 `_sayim_notu` uygulamasından çıkarım (tutarlı ve tutucu). 1034'e kapalı, araç hatası, onarım kayıtları ve aday 435 / 996 / 997 dahil; numarasız 8 kayıt değil.
- DÜŞÜK (15): §8.14-1'deki "14 / 10 / 4" benimsenen kuralın sayısı değil; doğrusu nakarat3 temsilci 15 / 11 / 6, çıkan 11 / 42 / 46.
- DÜŞÜK (16-17): ELENENLER.md'de paydalar karışık (tam / tekil), `suzgec` bütün korpusta 141 / 2203, `tartismali` 5'in yalnız 3'ü kullanıcı kararı; eksikler: 112 besmele, köksüz 27.161 kelime, kapının D = 10 / 40 kolları, 'ic' türü nakarat (4041 kayıt), ayet başı ve kapanış kalıpları, e_el 'degil' 1140 token, içerik kelimesiz 183 ayet, r bayrağı dışı lemmalar ve O2, 2:1-20'nin 6 kararı, edim mekanik kolu, paydaya girmeyenler; `ton_disi_token` = 15 token / 14 ayet.
- DÜŞÜK (18-21): karar defterinde bayat satırlar; TAM_OKUMA_SONU_LISTESI ("749 … bekliyor", "1056 kayıt") ve README ("3934 ayet, 1393 el kararı") bayat; kökte bayat esma_kayit.json (2886 ayet; Denetim 2'nin "2969"u yanlış); Denetim 5'in sûreler arası 178 sayısı bu denetimde 166; Denetim 6 mühür × mora ve sûre başına mühür gibi sayımlar üretmiş ("yalnız tek değişkenli" beyanını aşıyor) ve `/tmp/denetim6` altında ayet düzeyinde mühür / bant ara dosyaları bırakmış — betiklerce okunmamalı.
- **Kullanıcıya yeniden sorulacaklar:** md. 27 (13) "E"; md. 25 S1'de 99 ↔ 103 inceltmesi; "tekrar bakalım"ın anlamı; md. 26 (6)'nın sapma olduğu; md. 27 (7) ve (14a)'nın niteliği; yeni tanım boşlukları. Seçenek metinleri §8.14'e kararla birlikte yazılmalı.

## Denetim 8 — §8.14 ↔ karar defteri, satır satır (HEAD 6510cd8; 2026-12-05)

Hüküm: **§8.14 betik yazımına HAZIR DEĞİL.** Aktarım hatası yok (33 karar öğesi sayı ve formülleriyle AYNI; H2 OR yönü doğru; nakarat 103 / 99 / 111 ve json tutarlı). Engeller:

- **KRİTİK (E1 / F1) H2 istatistiği:** md. 28e okuması kullanıcıya gösterilmeden kesin karar gibi yazıldı. İstatistik her durumda cemâl ↔ (celâl + denge) karşıtlığından hesaplandığı için "hücre < 5 ise birleştir" notu yalnız basılan tabloyu etkiler; kullanıcının md. 28d'de geri getirdiği koşul istatistik düzeyinde boşa düşer — koşulsuz birleştirme arka kapıdan geri gelmiştir (md. 26 (6)'dan tek fark 15 karmanın dışarıda olması). Not'u anlamlı kılan öteki okuma: OR celâl ↔ cemâl; denge yalnız hücre < 5 ise celâle katılır. "Değiştirme, mevcut kalsın" yanıtının okunması düşük-orta güvenilirlikte.
- **ORTA (F2) belirsiz → denge kolunun düzeyi:** §4.3'ün öznesi mühürdür (yalnız 6 belirsiz mühür dengeye girer; 'azîz + hakîm' celâl kalır); 8.14-11 lemma düzeyi okudu (hakîm → denge; 46 ayet tablodan çıkar). Kullanıcı kararı yok; kol 'kırılgan' tetikleyicisi.
- **ORTA (S6):** §8.13 "nihai hüküm global paydayı bekliyor, 'desteklendi' denmez" ↔ 8.14-12 "nihai hüküm yalnız global eşiğe göre" — payda sabitlendiğine göre hüküm verilecek mi, belirsiz.
- **ORTA (S1):** H3'ün doğrulayıcı sayılmaması §5 / §6'dan SAPMA (tutucu yönde) diye işaretlenmeli; α / 4 ve payda değişmiyor notuyla.
- **Kalan boşluklar (ORTA):** p kuyruğu ifadesi (sayım = #{null ≥ gözlenen}); kol × test matrisi ve etkisiz kolların koşulmaması (sahte 'kırılgan' riski); 'etkinin işareti' H1 / H4 için (gözlenen − null ortalaması); +0,5 hangi hücrelere (2×2'nin dört hücresi); H3 kollarında bantlı küme ve null'ın yeniden kurulması; H4 ek kolunda sıra (önce çıkar, sonra karıştır); alt sınıf kolunun kural metni; p̄ ağırlıklı ortalama.
- **DÜŞÜK-ORTA (F3):** 8.14-4'teki içerik kelimesi tanımı betikteki kümeyi eksik aktarmış (COND, INTG yok; korpusta köklü 92 bölüt) — 636 sayısı yedi etiketli kümeyle (PRON, DEM, REL, T, LOC, COND, INTG) üretildi; birim bölüt.
- **Bayat sayılar (103 kuralından sonra):** tekil 0 sınıfı 3563 → 3559; bantsız 4311 → büyük olasılıkla 4307; 8.14-1 gövdesinde "→ 1a" işareti yok; `nakarat_katmani.py` modül docstring'i ve ELENENLER `nakarat_tekrar` atfı eski kurala işaret ediyor; 8.14-1a'da sûre dağılımı kısmi (öteki 13 sûrede 16 ayet), öbek / ayet sayısı (47 / 165; nakarat2 38 / 146) ve son geçiş kolunun mühürlü sayısı (9) yazılmamış.
- DÜŞÜK: E3 etkin örneklem tanımı ("tek ton grubu YA DA tek sınıf" etkisiz); E4 H1 zayıf null atfı; E5 "'desteklendi' kurulmaz; paydadaki yeri değişmez" cümleleri; E6 payda kararının ilk "ayıklama" yanıtı izde yok; 8.14-16'daki "üçü de hipotez lehine çalışıyordu" ifadesi denetim 7'nin "hafif eğilim; karışık" hükmünden güçlü; sûreler arası tekrar 178 ↔ 166 uzlaştırılmadı.

## Denetim 9 — §8.14-17 ve alt sınıf listesi (HEAD 099bbce; 2026-12-05)

Hüküm: §8.14 betik yazımına **HAZIR DEĞİL** (aktarım hatası yok; iki kullanıcı kararı ve yazım tamamlamaları eksik). **Alt sınıf listesi dondurulabilir:** 90 token metne karşı okundu, yanlış 0, kaçan 0 (kök kefâ / vecede / kâne fiili geçen ayetlerdeki 184 liste dışı ilâhî token da okundu).

- Doğrulananlar: 0,05 / 5; 1040; 0,0000481; H2a / H2b OR yönü; n = 0 → 0; tekil 6133 ve sınıf marjinali (0 = 3559); mühürlü 636 / 629 / 27 (yedi etiketli bölüt tanımıyla); nakarat 47 / 165 / 103, 38 / 146 / 99, 111, "öteki 13 sûrede 16"; alt sınıf 23 / 4 / 63, Nisâ 46 · İsrâ 12 · Ahzâb 12.
- **Kullanıcı kararı gerektirenler:** K1 H2'nin hipotez düzeyi hükmü (H2a ve H2b'nin ikisi de mi, biri mi, yalnız test başına mı); K2 §5 Notu'nun tetik kapsamı (hangi veride bakılır; ana analiz / kol uyumsuzluğunda ne olur); K3 H2a / H2b null'ının kapsamı (yalnız o tablonun iki ton grubu mu, üç ton birlikte mi — ana oturum birincisini kullanıcıya göstermeden yazdı); K4 H4 ağırlığının "yalnız siluet ortalamasında, w = min(1, n/5); kümeleme ağırlıksız" okuması ve "mühürsüz / bantsız sûrede bileşen = 0" doldurması.
- **Yazım düzeltmeleri:** tohum dizisinde test ve kol numaraları; çıktı dosyası adları ve `elenenler.json` şeması; `dikey_oku.py` ve kavram dosyalarının SHA'sı, mora'nın kaynağı, bant boyutu assert'i; `e_suzgec` kolunun kaynağı (`esma_suzgec.karar()`); alt sınıf kolunda "sınıf, mühür, ton yeniden türetilir; bant değişmez"; (m) metninin betiğe göre düzeltilmesi (pencere 6 kelime; her harf-i cer; ACC taşıyan her edat; kökü kâne olan her fiil biçimi — 20:35:4 'kunte'; esmâ zinciri atlaması üç sınıfta da; sıra temyiz → vecede → inne + kâne); "gereken ≥ 416.000" → perm + 1 ≥ 416.000; "yerine geçer" listesine -6, -9, -13, -16 ve §8.13; §6'dan sapmanın adıyla işaretlenmesi; 8.14-7'deki "Reddedilen: iki ayrı oran" ve 8.14-10'daki "dört test" kalıntıları; md. 29e / 29j cümleleri; son geçiş kolunun mühürlü sayısı (9); H4 kütüphane adı ve tek üyeli küme silueti; 1:1 dipnot metni; ELENENLER (payda notundaki 3563 / 4311, geri alınan 6 → 9, tablo dışına düşen üç satır); `YAPILACAKLAR.md`'deki 0,0125; (o)'daki "eşiği sıkılaştıran" ifadesi (H2 ailesi için 0,02 — K1'e bağlı).
- Bilgi: 25:31:10 'hâdiyen' lemması 72'lik sette yok (D2 yalnız 'hâd'ı bağlıyor); hiçbir tanımda esmâ sayılmıyor — `set_disi_esma`.

## Denetim 10 — §8.14-18 ve §8.14'ün bütünü (HEAD 605dc16; 2026-12-05)

Hüküm: **ŞU DÜZELTMELERLE HAZIR.** H1-H4 betiğinin yazımına geçilebilir; KRİTİK engel yok. §8.13'ün istediği tek commit'lik dondurma (H1-H4 + Ek A + Ek C) bugünkü metinle yapılamaz: Ek A / Ek C betik yazmaya yetecek kadar tanımlı değil.

- (a)-(d) kararları md. 30 ile aynı. Yanlış atıf: "tek üyeli kümenin silueti 0 sayılır" md. 30 K4'te yok, "kullanıcı kararları" başlığı altında duruyor. Eksik: H2a ve H2b FARKLI düzeyde geçerse (biri global, öteki yalnız yerel) H2'nin hükmü tanımsız.
- Doğrulananlar: (g)'deki altı SHA başlangıcı gerçek dosyalarla ve depo kopyalarıyla aynı; bant boyutları; tohum numaralarında çakışma / eksik yok; alt sınıf listesi yeniden üretildi (23 / 4 / 63; pencere 5 / 6 / 7 / 10'da da 23); son geçiş 111 / 9 mühürlü; 636 / 629.
- KISMEN: dört kaynağın SHA'sı yok (`esma_el.py`, `nakarat_katmani.json`, `aday435_kapi.json`, `esma_alt_sinif.json`); md. 29j cümlesi ("iki ölçüt beş testte") ön-kayıtta yok — hükümsüz H3'e 'kırılgan' uygulanır mı belirsiz; çıktı şeması eksik alanlar; ELENENLER'de `h2_etkisiz_sure` ve `alt_sinif` atıfları bayat.
- **ORTA — 'özdeş' saptaması:** test başına girdi tanımı yok. Beş sınıf etiketi karşılaştırılırsa e_oto / e_suzgec / alt sınıf kollarında E / 0 değiştiği için H1 "farklı" çıkar ve sahte 'kırılgan' üretebilir. Gereken girdiler — H1: ayet kümesi, R göstergesi, tabaka; H2: karıştırma havuzu (ayet, ton, A / R, sûre); H3: bantlı küme, mühür, bant, 20 tabaka; H4: dört etiket.
- **ORTA-DÜŞÜK:** 17h'deki beklenen liste K3'le bayatladı — 'belirsiz → denge' kolu üç ton birlikte karıştırıldığı için H2a'nın null havuzunu da değiştirir (doğrusu H2a, H2b, H4).
- DÜŞÜK: H2 karıştırma havuzu açık yazılmalı (saf tonlu VE A / R sınıfı mühürlü ayetler; karıştırmada denge alan ayet H2a'da tablo dışı, hücre toplamı permütasyona göre değişir); H1 null'ının tekil veride olduğu; H3 tabakasında 'lafız var' = `a` bayrağı (Allâhümme "yok" tarafında); birleşik oran durumunda etkin örneklem tanımı.
- **ORTA (yazım):** "geçerli değerler özeti" tam değil; 8.14-7, -10, -11, -12'nin gövdesinde "→ 17 / 18" işareti yok — tek başına okuyan yanlış betik yazar. Öneri: tek parça birleşik tanım, betikle aynı commit'te.
- **Ek A / Ek C'nin tanımsız noktaları:** kavram kümesi (35 mi, 5 mi; D kolları); Ek A null'ında yönlü sûre içi mesafede lafzı olmayan kelimeler; mühür dışlamasının kapsamı ve mühür tanımı; Ek C'de nakarat3 türü ('tam' 146 kayıt mı, 'ic' dahil 4041 kayıt mı) ve "kalıbın içinde"nin düzeyi; nakarat sınırlıların nasıl düştüğü; ikincil testlerin Bonferroni ailesi; tohum indeksleri.

## Denetim 11 — körlük ihlali (§8.14-20) ve `esma_h14.py` ↔ TANIM (HEAD 428a37e; 2026-12-05)

Denetçi gerçek etiketlerle hiçbir test koşmadı; yalnız `--yapay` kipi ve kendi yapay dizileri.

**Bölüm I — ihlal.** Hüküm: ihlal gerçek ama sınırlı. H2'nin gözlenen etkisi görüldü; hükmü belirleyecek sûre içi null görülmedi; tanımlar ihlalden önce yazılmıştı (commit ve dosya damgaları destekliyor; ilk kip hiçbir commit'te yok, doğrulanamaz). Düzeltilmiş yapay kip bütün etiket-etiket ve etiket-sûre ilişkilerini yok ediyor (sınandı); H1 ve H4 sızmadı. "Beşli birlikte karışınca gözlenen = gerçek" iddiası doğru ve TAM eşit. Kayıtta eksik kalanlar (şimdi §8.14-20a'da): o koşudaki p'ler ve null ortalamaları; §5 Notu sonucunun görüldüğü; JSON'ların okunup okunmadığı; 15:49:18 import'u; görülen değerlerin ton hatalı sürümden geldiği.
- **H2 statüsü için değerlendirme:** A (doğrulayıcı + not) tek başına yetersiz; B (hükümsüz) fazla sert (H3'ün aksine tanımlar ihlalden önce yazıldı, null görülmedi). **Tercih C:** H2a / H2b mevcut hüküm kuralıyla hüküm alır, her geçtiği yerde "körlük kısmen bozuk: gözlenen etki koşudan önce görüldü (§8.14-20)" damgasıyla; koşullar — (1) betik + TANIM koşudan önce SHA ile dondurulup push edilir; (2) dondurma öncesi H2'ye dokunan tek değişiklik bulgu 1 düzeltmesidir, denetçinin reçetesiyle; (3) H2 kodu dondurmadan sonra bağımsız denetçice onaylanır ya da yeniden yazılıp yapay veride karşılaştırılır; (4) koşullardan biri bozulursa ya da H2 ile ilgili başka bir şey değişirse H2 hükümsüz olur.
- Koşudan önce önlemler: körlük damgası betik çıktısına gömülsün; çıktı `_meta`'sına betik ve TANIM SHA'sı; koşu tek komutla, ekran çıktısı dosyaya; çökme olursa ham çıktı saklanır ve denetçiye bildirilmeden hiçbir şey değiştirilmez; `--yapay` kipine kalıcı koruma; GitHub push zamanları kayda.

**Bölüm II — betik.** Hüküm: **ŞU DÜZELTMELERLE dondurulabilir.**
- **KRİTİK (1):** ton tablosu D2 eşlemesinden geçmiyor (`esma_ton.json` anahtarları ile korpus lemmaları iki lemmada farklı yazımda: hayy, hâd) → 3 mühürün tonu yanlış; ton sayımı 186 / 274 / 122 / 47 / 6 (+1 eksik) çıkar; KOS assert'i (187 …) çöker. Reçete: `_TON` anahtarlarını `esma_suzgec`'teki kuralla SET'e bağla (`nfc(k) in SET` ise o, değilse `isk` eşitliğiyle tek aday), `assert set(_TON) == z.SET`, ton assert'ine "eksik = 0". Kopyada denendi: 187 / 274 / 122 / 47 / 6, mühür 636 / 629.
- ORTA (2): H2 "tablo dışı sayılar" çıktıda yok. ORTA (3): körlük notu çıktıya girmiyor.
- DÜŞÜK (4-9): "okunmaz" assert'i yok (fiilen uyuluyor); üç SHA 8 hane; betik ve TANIM SHA'sı çıktıda yok; çıktı yerleri (`ciktilar/`, `tablolar/`) ve 'kırılgan'ın dosyası; `_meta.tohum` şeması, ölü `rng0`, atılan bileşenin adı; sonuçlar yalnız en sonda yazılıyor (çökme protokolü); `tabakali_perm`'de kuramsal yuvarlama (≈ 1e-28). Parti boyları permütasyon akışının parçasıdır; dondurmadan sonra dokunulmaz.
- AYNI çıkanlar: 13 SHA; veri, mora sınırları, konum, bayraklar (Allâhümme a'ya girmiyor), sınıf, içerik bölütü, mühür, ton kuralı (bulgu 1 dışında), bant ve kol 11-13; p formülü, tohumlar, eşikler, hüküm kuralları; `tabakali_perm` / `uygula` (tabaka içi korunum, sızma yok, düzgünlük ki-kare ile); H1, H2 (üç OR formülü), H3, H4 (siluet sklearn ile 1e-16 farkla aynı); kollar, 'özdeş', 'kırılgan'.
- KOS'ta ilk kez çalışacak yollar sınandı (kopyada zorlanarak): assert bloğu (düzeltmeyle geçer), `elenenler()`, birleşik H2, 'kırılgan' dalları.
- Süre tahmini (2 çekirdek): toplam ≈ 20-25 dk; bellek < 1 GB.

## Denetim 12 — dondurma adayı ve H2'nin bağımsız yeniden yazımı (HEAD 8db50a3; 2026-12-05)

Hüküm: **DONDURULABİLİR.** KRİTİK ya da ORTA bulgu yok. Denetçi gerçek etiketlerle hiçbir test istatistiği üretmedi (zorlanmış KOS denemesinde `elenenler()` yan ürünü üç betimleyici sayım ekrana geldi: 700, 183, bantsız 4284).
- Fark denetimi: dayanağı olmayan değişiklik yok; H2 hesabına ton eşlemesi dışında dokunulmamış; 690 ortak sayısal çıktı yaprağı yapay kipte birebir aynı.
- Denetim 11 bulguları: 1, 2, 3, 5, 6, 7, 8 KAPANDI; 4 ("okunmaz" assert'i yalnız yorum), 9 (ara JSON H4'ten sonra), yapay koruma KISMEN; 10 bilerek AÇIK.
- Bağımsız H2 (`betikler/denetim/h2_bagimsiz.py`): deterministik büyüklükler birebir; aynı permütasyon indeksleriyle birebir; bağımsız akışlarla dağılımca aynı (21 karşılaştırma, |z| ≤ 2,0); tam sayımla uyum; kenar durumları aynı. Tek görünür fark (ham KS p ≈ 0) 1 ulp'lik `np.log` ↔ `math.log` farkından; 1e-9 toleransla kaybolur.
- TANIM'daki yazım kusurları ön-kayıt §8.14-22'de kayıtlı; dosyalara dokunulmadı.

## Denetim 13 — koşu sonrası (HEAD 88f8ff0; 2026-12-05)

Hüküm: **koşu GEÇERLİ; sonuç kaydı şu düzeltmelerle geçerli** (KRİTİK yok; ORTA iki — ikisi de §8.15'e eklenecek cümle; sayı ve hüküm değişmez). Ayrıntı ön-kayıt §8.15a.
- Bütünlük TEMİZ: betik / tanım SHA'ları, `_meta`, 13 girdi SHA'sı, çıktıların bayt eşitliği; tek koşu (17:16:31 → 17:39:07 +03); ikinci gerçek koşu izi yok.
- Yeniden üretim TEMİZ: bağımsız tam koşu 155 + 628 sayısal yaprağı birebir üretti; H1-H4 ayrıca denetçinin kendi koduyla doğrulandı.
- ORTA (C1): H2b iki kolda yerel eşiğin altında (e_oto 0,0035; belirsiz → denge 0,0098) — "her iki testte de geçmiyor" yalnız ana analiz için doğru. ORTA (D1): H3'ün zorunlu körlük cümlesi §8.15'te eksikti.
- DÜŞÜK: H2b ana p = 0,0102 sınırda (MC aralığı 0,0099 – 0,0105); H3 iki yönlü p ve özdeş kollar yazılmamıştı; "ibarettir" → "açıklanır"; H2'de "gösterilemedi" tonu (48 sûrede karıştırma etkisiz); ELENENLER.md'de doldurulabilecek satırlar; bayat kayıtlar (README, TAM_OKUMA_SONU_LISTESI T1, ön-kayıt başlığı).
- H1 betimleyici ayrıştırma (ön-kayıtlı değil): etki yaygın; 10 sûre çıkınca 1,69 (p = 0,0001); Mekkî / Medenî sabitlenince 1,57; Rahmân ya da kısa sûrelerden gelmiyor.

## Denetim 14 — H1 sonrası keşif adımı (2026-12-05)
- Hüküm: DÜZELTME GEREKİR; kritik yok. Dondurma bozulmamış; commit 1272e48 yalnız üç dosyaya dokunuyor; aday defteri ve payda (1040) değişmemiş; kontrol sorusu koşulmamış.
- Yeniden üretim TEMİZ: yedi göstergenin ayet sayısı, payı, gözlenen değeri ve 27 sûre sayısı birebir; R satırı ana koşudaki H1 ile özdeş.
- ORTA: (1) keşif betiği ve meta kaydedilmemiş; (2) "R'yi ayırmıyor" vargısının gerekçesi oran sıralamasına dayanıyordu (E'nin %42'si iki sûre); (3) göstergelerin bağımlılığı yazılmamıştı — '0' ile A sûre payları r = −0,94; (4) H1 hükmüyle ilişki açık değildi.
- KÜÇÜK: "uzun Medenî sûreler", "kısmen tanımsaldı", "görece düzgün" ifadeleri; p gösterimi; md. 36 sınır cümlesi; bayat kayıtlar (README, YAPILACAKLAR, ön-kayıt §9).
- Hepsi `notlar/KESIF_h1_sonrasi.md` §4 ve ilgili dosyalara ek olarak işlendi. Kontrol testi koşulursa "körlük kısmen bozuk" etiketi taşır.
