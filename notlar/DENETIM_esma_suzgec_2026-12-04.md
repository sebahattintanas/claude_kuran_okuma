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
