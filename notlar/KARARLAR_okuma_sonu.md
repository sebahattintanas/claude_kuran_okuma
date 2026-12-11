# Okuma sonu kararları (kayıt defteri)

`notlar/TAM_OKUMA_SONU_LISTESI.md`'deki K maddeleri için kullanıcı kararları, alındıkları sırayla.
Kararlar burada yazılır; kayıt dosyalarına (esma_el.py, yama dosyaları) **toplu eşitleme evresinde** işlenir —
o zamana kadar kayıtlar değişmez.

## 2026-12-04 — K1 esmâ kural adları (1. tur)

| No | Konu | Karar | İşlenecek yer |
|---|---|---|---|
| 1 | 3:27 'el-hayy' (10. ve 16. kelime; 'el-meyyit'in karşıtı), 2:214 'inne nasra'llâhi qarîb' (30. kelime), 6:127 'dâru's-selâm' (3. kelime) | **'degil' onaylandı** — gönderge Allah değil; kural 'esmâ adı esmâ dışı göndergeyle → degil' | esma_el.py'de dört satırın 'onaya açık' notu 'onaylı' olur; değer değişmez |
| 2 | Zamirin göndergesi lafız olan haber cümlelerinin kural adı | **Tek ad: 'lafzın haberi'** | esma_el.py'de 'zamirin haberi' notlu 40 satır (sûre 6: 16, sûre 2: 9, sûre 3: 9, sûre 36: 2, sûre 7 / 34 / 35 / 67: 1'er) 'lafzın haberi'ne eşitlenir; gönderge notu parantezde kalır; protokolün kapalı listesinden 'zamirin haberi → ilahi' satırı çıkar |
| 3 | 've kâna'llâhu X', 'inna'llâhe kâne X', 'kefâ bi'llâhi X', 'vecede'llâhe X' (80 satır) | **Tek tek bakılacak** — açık | — |
| 4 | 3:126 'lafzın sıfatı', 3:150 'lafzın haberi', 3:173 ''ni'me'nin övüleni' | **Açık.** Kullanıcı notu (aynen): "Aslında bu esmanın varlık ile buluştuğu nokta." — okuma gözlemi (yorum katmanı); sınıflamaya nasıl yansıyacağı sorulacak | — |

## 2026-12-04 — K1 esmâ kural adları (2. tur; madde 3'ün açılımı)

| No | Yapı | Satır | Karar | İşlenecek yer |
|---|---|---|---|---|
| 5 | 've kâna'llâhu X' (lafız 'kâne'nin ismi, esmâ haberi) | 34 | **İlahi — onaylandı**; kural adı ''ve kâna'llâhu X' lafzın haberi → ilahi' kapalı listeye girer | esma_el.py notları 'onaylı'; protokol kapalı listesi |
| 6 | 'inna'llâhe kâne X' ('inne' haberi olan 'kâne' cümlesinde esmâ) | 33 | **İlahi, ayrı sınıf** — değer 'ilahi' kalır; 'kâne' aracılı olanlar testte ayrı izlenir | esma_el.py notları; alt sınıf etiketi |
| 7 | 'kefâ bi'llâhi X' (esmâ temyiz) | 9 | **İlahi, ayrı sınıf** — temyiz konumu haber konumundan ayrı izlenir | esma_el.py notları; alt sınıf etiketi |
| 8 | 'vecede'llâhe X' (esmâ 'bulmak' fiilinin ikinci nesnesi) | 4 | **İlahi, ayrı sınıf** — kulun bulmasına bağlı niteleme ayrı izlenir | esma_el.py notları; alt sınıf etiketi |

Uygulama notları (karar değil, işleme sırasında gözetilecek):
- Alt sınıflar esmâ ön-kaydının (`notlar/ONKAYIT_esma_katmanlari.md`, donduruldu) H1-H4 tanımlarını
  değiştirmez; testlerden **önce** yazılacak bir ek ön-kayıtla duyarlılık kolu olarak tanımlanır.
- Madde 5 ve 6'nın ikisi de 'kâne' aracılı; ek ön-kayıtta 'kâne' bayrağı her iki yapı için de
  türetilebilir (madde 5 kararı gereği ana sınıfta kalır).
- Sûre 4 dışındaki eş yapılar (sûre 33, 46, 48, 71, 76, 110 emsalleri) aynı alt sınıf etiketini alır;
  tam liste geriye dönük e_el geçişinde çıkarılır.

## 2026-12-04 — Madde 4'e kullanıcı açıklaması (okuma gözlemi; yorum katmanı)

Kullanıcı (aynen): "Bu esnaların gerçekleşmesi varlığın edimine bağlı yani insan ile buluşması."
(bağlam: 3:126, 3:150, 3:173 ve 'ayrı sınıf' kararı verilen yapılar)

Durum: **gözlem — sayım yapılmadı, test edilmedi.** Ölçülebilir hâle gelmesi için ölçütün sayımdan ÖNCE
ön-kayıtla yazılması gerekir (aday olarak kayıt; yanlı örneklem kuralı — motive eden ayetler testten dışlanır).
Madde 4'ün üç ayeti değer olarak 'ilahi' kalır; sınıf etiketi ön-kayıt yazılınca belirlenir.

## 2026-12-04 — Edim sınıfı ölçütü

| No | Konu | Karar | İşlenecek yer |
|---|---|---|---|
| 9 | Esmânın insan edimine bağlanması — üç işaret (şart cevabı, iliştirme, algı / söz nesnesi) | Kullanıcı (aynen): "Ölçüt bu şekilde kalsın ama ayrı sınıflansın" — ölçüt kabul; işaretler ayrı sınıf olarak kaydedilir | `notlar/ONKAYIT_esma_edim.md` (TASLAK; dondurma onayı bekliyor) |
| 10 | Edim sınıfının sınanma tasarımı | **B — keşif + doğrulama**: keşif kararlı kümede (sûre 2–8, 33–114), dondurma, doğrulama sûre 1 ve 9–32'de (749 kelimenin el kararı dondurmadan sonra) | `notlar/ONKAYIT_esma_edim.md` §6; `betikler/esma_edim.py` |
| 11 | Fail tanımı | Kullanıcı (aynen): "Aslında insan değil varlık ama orada da bence bir ayrım olabilir." — 'Allah dışı varlık' tanımı kalır; insan / öteki varlık ayrımı alt soru olarak açık | `notlar/ONKAYIT_esma_edim.md` §8.0 |
| 12 | Edim sınıfı ön-kaydının dondurulması | **Onaylandı** ("Evet"): dört işaret (Ş dar, İ, A, G); tek doğrulayıcı soru H-e1 (celâl tonu), ayet düzeyinde, uzunluk bandı içinde permütasyon, yalnız sûre 1 ve 9–32'de | `notlar/ONKAYIT_esma_edim.md` §5, §9 |
| 13 | 12:76 ''alîm' ('ve fevqa kulli zî 'ilmin 'alîm') ve 25:59 'xabîr' ('fe's'el bihî xabîrâ') | **'degil' kalsın** (ikisi de) | `yamalar/esma_dogrulama/elle_01_14.txt`, `elle_23_32.txt` |
| 14 | Edim sınıfı: κ = 0,65 sonrası yol | **"2" — bağımsız el etiketlemesi**: hipotezi bilmeyen ayrı ajan 342 tokenı kavramsal tanımla etiketler; test el etiketiyle yeniden (aynı veride; yeniden kullanım notuyla) | `notlar/ONKAYIT_esma_edim_el.md` |

15. **Esmâ ön-kaydı hazırlığı (2026-12-04) — "Onaylı".** İki sapma `ONKAYIT_esma_katmanlari.md` §8.2 ve §8.3'e
    yazıldı: (a) el turu süzgeçten önce yapıldı — süzgeç yalnız geliştirme kümesiyle yazılır, doğrulama dosyası
    kod dondurulana kadar açılmaz, 2:1-20'nin 6 kararı geliştirmeden çıkarılır; (b) doğrulama kümesi 794 değil
    755 token, fark açıklanamadı. Sıra: sapma kaydı → süzgeç + dondurma → 749 kararın işlenmesi + tek
    doğrulama koşusu → 435 kapısı → H1-H4 betikleri.

16. **Süzgeç dondurma ve mühür paydası (2026-12-04) — "1 tamam · 2 dar paydayı esas almak".** `esma_suzgec.py`
    donduruldu (SHA ön-kayıt §8.4); mühür uyumunda dar payda esas (§8.5). Sıradaki: tek doğrulama koşusu.

17. **Süzgeç doğrulaması (2026-12-04, tek koşu).** Doğrulama kümesi 810 token (755 sayımı yanlıştı; 55 eksik el
    kararı tamamlandı — ön-kayıt §8.6). κ 0,805 · duyarlılık 0,868 (eşik 0,90 — KALDI) · kesinlik 0,907 · mühür
    uyumu 0,906. Hüküm: **ana tanım `e_el`**; `e_suzgec` yalnız duyarlılık kolu (§8.7).

18. **`e_el` tamamlandı (2026-12-04).** 804 geriye dönük karar işlendi; okuma döneminden eksik kalan 6 karar
    (4:17:19-20, 4:39:15, 4:109:18, 8:40:8, 8:40:10) emsalle girildi — kullanıcı gözden geçirmesine açık.
    Kayıt: 6236 ayet, 2203 token, ilâhî 1063, değil 1140 (ön-kayıt §8.8). Kullanıcı talimatı: bundan sonraki
    işlemlerde bağımsız denetçi eşlik eder.

19. **Denetim 1 (2026-12-04).** Bağımsız denetçi raporu `notlar/DENETIM_esma_suzgec_2026-12-04.md`; ön-kayıt §8.9.
    Kritik bulgu yok. Açık kalan kullanıcı kararları: (a) 345 mekanik el kararının gözden geçirilmesi;
    (b) 25:59:17 ↔ 35:14:18 emsal tutarlılığı; (c) azamet / sınıf çoğulu ilkesinin yazılması.

20. **Denetim 1 sonrası kullanıcı kararları (2026-12-04).** (a) 345 mekanik el kararından 'degil' çıkan 211'i
    bağımsız denetçi okur ("denetçi okusun"). (b) 25:59:17 'xabîr' → 'degil' kalır, **tartışmalı** notuyla
    (35:14:18 emsaliyle gerilim kayıtlı; "tartışmalı bırak"). (c) **Çoğul ilkesi:** Allah'ı niteleyen tamlamadaki
    çoğul esmâ tokeni ('ahsenu'l-xâliqîn', 'xayru'l-vârisîn', azamet çoğulu) **ilahi** sayılır ("ilahi sayılsın");
    insan topluluğunu gösteren çoğul 'degil' kalır.

21. **Denetçi işaretlerine ayrı etiket (2026-12-04) — "Denetçinin dediklerine ayrı etiket atalım".**
    `tablolar/esma_denetim_etiket.json` (`betikler/esma_denetim_etiket.py`): liste_disi_ilahi_cogul 19 (denetçinin
    okuduğu, lemması 72'lik sette olmayan ilâhî çoğullar) · liste_disi_cogul_aday 34 (aynı 9 lemmanın öteki çoğul
    tokenları; gönderge okunmadı) · cogul_ilkesi_ilahi (e_el'de ilâhî sayılan çoğullar) · tartismali 5 ·
    kural_etiketi_yaniltici 6. Etiketler e_el değerini değiştirmez, H1-H4'e girmez.

22. **Aday 435 kapı testinin tanımı (2026-12-04) — "Onaylı".** 35 ad `bulgu_allah_gradyan.json`'dan aynen; konum-eşli
    null D = 20 (duyarlılık 10, 40); 10.000 perm; iki yönlü p; Bonferroni 0,05 / 35. Ön-kayıt §8.11. Denetçi betiği
    koşudan önce okur.

23. **Aday 435 kapı testi koşuldu (2026-12-04, tek koşu; denetçi ön onayı "KOŞULABİLİR").** 5 / 35 kavram anlamlı:
    hüküm (merkez), ilim, hidâyet, 'abd kökü (orta), Rab (çeper). **Kapı AÇIK**; H3 test edilebilir. Ön-kayıt §8.12.

24. **Denetçi sırası (2026-12-05) — "Denetçi sırasıyla ilerleyelim".** Sıra sapmaları `ONKAYIT_435_ek.md` §8.1 ve
    `ONKAYIT_esma_katmanlari.md` §8.13'e yazıldı. Sıra: tanım kararları → 1P protokolü → betikler tek commit'te
    dondurma + ön okuma → Ek A (K0) + Ek C → H1-H4 (yerel rapor) → 1P turu → Ek B → toplu test.

25. **Nakarat ayrı kategori (2026-12-05) — "nakaratlar ayrı bir kategori" · "Önce denetçinin dediğini yapalım".**
    Denetim 5 seçenek S1: ayet nakaratı = `nakarat3` türü 'tam'; hiçbir ayet silinmez, bayrak + öbek kimliği
    (`tablolar/nakarat_katmani.json`); ana analizde öbek tek birim, temsilci ilk tam ayet (99 ayet çıkar, 7'si
    mühürlü); duyarlılık: tekrarlar dahil, nakarat2, son geçiş temsilci. Mühür formülleri nakarat sayılmaz
    (`tablolar/muhur_formulleri.json`: 103 formül, 636 ayet). Ön-kayıt §8.14-1. Kalan 15 tanım kararı açık.

26. **H1-H4 tanım kararları, tur 1 (2026-12-05; denetim 6 sonrası).** Ön-kayda §8.14'e toplu yazılacak.
    - (6) H2 tablosu: celâl + denge KOŞULSUZ birleşir (2×2; ön-kayıttaki Not'un yorumu); iki ismi de celâl / denge
      tarafında olan 15 karma mühür tabloya girer, cemâl içeren 25 karma dışarıda kalır — "Celâl+denge tarafına".
    - (8) H3 null: mühür etiketi yalnız BANTLI ayetler arasında karıştırılır — "Yalnız bantlı ayetler".
    - (10) H3 örtüşme kolunda 'kaybolma' = kolda tek yönlü p > 0,05 YA DA farkın işaret değiştirmesi; n ve etki
      büyüklüğü raporlanır — "p > 0,05 ya da işaret değişimi".
    - Yedi 'uygun' madde (2, 3, 4, 5, 7, 9, 12): kullanıcı "Tek tek bakalım" dedi; sırayla karara bağlanacak.
    - (2) Mora bandı: BEŞ bant, sınırlar ≤27, 28-47, 48-67, 68-99, ≥100; H1, H3, H4'te aynı; üst bandın genişliği
      (100-707) raporda sınır olarak yazılır — "1".
    - (3) Konum dilimi: sûre içi MUSHAF numarasıyla ceil(3i/n) → baş / orta / son; tekilleştirmeden etkilenmez — "1".

27. **Mühür (madde 4a, 4b) ve ELENENLER kuralı (2026-12-05) — "A ve b diyelim, ama tüm elediklerimiz ayrı bir
    etiketle çalışma sonunda kalsın ve tekrar bakalım".**
    - (4a) Mühür el kararlarından (e_el) sıfırdan hesaplanır; kayıttaki lemma temelli alan kullanılmaz.
    - (4b) Ton yalnız mühür penceresindeki ilâhî tokenlardan alınır.
    - (4c) kısa ayetler (üçten az içerik kelimesi; 27 mühürlü ayet) — KARAR BEKLİYOR.
    - **Genel kural:** analiz dışı bırakılan her şey etiketiyle kayıtta kalır, silinmez; `notlar/ELENENLER.md`
      (betikler dondurulurken `tablolar/elenenler.json`). Çalışma sonunda liste yeniden okunur.
    - (4c) Mühür penceresi = VARSA EN ÇOK son üç içerik kelimesi; üçten az içerik kelimesi olan 27 mühürlü ayet
      mühürlü sayılır, elenen yok — "Birinciyle ilerleyelim".
    - (5) Allâhümme lafız SAYILMAZ (a bayrağına girmez); 5 token `allahumme` etiketiyle ayrıca raporlanır; etkilenen
      dört ayet: 3:26 (E), 5:114 (R), 8:32 (0), 39:46 (E) — "1".
    - (7) H2 null ve yön: yalnız tabloya giren ayetler sûre içinde karıştırılır; hipotez yönünde TEK yönlü p ana
      sonuç, iki yönlü p yanında; etkin örneklem (karıştırmanın bir şey değiştirebildiği sûre / ayet) raporlanır;
      güç kuralı: dört hücreden biri < 5 ya da etkin örneklem < 10 sûre ise "test edilemedi (güç yetersiz)" — "1".
    - (9) H3 kavram tokeni: (a) çözücü = kapı testindeki kavram katmanı; (b) çoğunluk = en çok token alan bant,
      eşitlikte merkeze yakın olan; (c) esmâ tokenleri ana analizde kavram tokeni SAYILIR (yazıldığı gibi); döngüsellik
      md. 26 (10) ek koluyla ölçülür; sonuç cümlesinde "154 merkez ayetin 83'ü bandını yalnız 'hakîm'den alıyor"
      olgusu yer alır — "A ve b tamam; C esmâ tokenleri kavram olarak da sayılır".
    - (12) H4 null: ayetin dört etiketi (sınıf, mühür, ton, bant) BİRLİKTE, H1 tabakaları içinde sûreler arasında
      karıştırılır. Koşudan önce yazılan iki yorum notu: "H4, H1'den bağımsız kanıt değildir; siluet sürekli bir
      yelpazede de yükselir" ve "kontrol korpusu olmadan H1 ve H4'ün olumlu sonucu yalnız sûreler arası
      değişkenlik olarak okunur" — "Evet".
    - (11) H4 profil ve kümeleme: 12 bileşen (5 sınıf payı, mühürlü payı, 3 ton payı, 3 bant payı); paydalar —
      sınıf ve mühürlü: sûrenin bütün ayetleri; ton: mühürlü ayetler; bant: bantlı ayetler; dönüşüm
      log((k+1)/(n−k+1)); bileşen bazında z-puanı; sıfır varyanslı bileşen atılır; Öklid + Ward; k = 2…6; siluet
      ortalamasında 5 ayetten kısa sûre ağırlığı = ayet sayısı / 5. EK duyarlılık kolu: 10 ayet ve altındaki 19 sûre
      kümeleme dışında (`kisa_sure_h4` etiketi). Sınırlar raporda: 12 bileşen iki üç eksene iner; 39 sûrede mühür,
      9 sûrede bantlı ayet yok — "2".
    - (13) Tohum 20261205, her test × kol için ayrı akış; p = (sayım + 1) / (perm + 1); dört test de hipotez yönünde
      tek yönlü. Permütasyon: H1-H3 için 100.000, H4 için 10.000 (ön-kayıttaki 10.000 / 1.000'den ARTIŞ yönünde
      sapma; gerekçe: global eşiğin çözünürlüğü); global payda 500'ü aşarsa permütasyon, eşiğin en az 20'de birine
      inecek kadar artırılıp yeniden koşulur (kural şimdiden yazılı). Kullanıcı yanıtı "E" — önerilen 3. seçeneğe
      "Evet" olarak okundu; yanlışsa düzeltilir.
    - (14) Duyarlılık kolları: (a) "yön değiştirme" = etki işaretinin değişmesi; p'nin eşiği geçip geçmemesi ayrıca
      "anlamlılık kolda korunmadı" diye raporlanır; (b) "kırılgan" hükmünü YALNIZ ön-kayıtlı kollar tetikler:
      tekrarlar dahil, nakarat2, e_oto, belirsiz → denge (§4.3), ve ana tanımın yerine geçen e_suzgec; sonradan
      eklenen kollar (son geçiş temsilci, alt sınıflar, H3 örtüşme kolları, kısa sûreler) yalnız raporlanır;
      (c) kollar tek etkenlidir, çaprazlanmaz. e_oto kolunun büyük oynatması (mühür 636 → 1336) raporda belirtilir —
      "Onaylı; b için 1".
    - (15) Alt sınıf kolu: inne + kâne, temyiz ('kefâ bi-rabbike / bihî' dahil), vecede alt sınıfları TEK duyarlılık
      kolunda 'degil' sayılır; kapalı token listesi mekanik kuralla çıkarılır, betiklerle aynı commit'te dondurulur,
      denetçi metne karşı okur — "1".
    - (16) Global payda ŞİMDİ SABİTLENİR (tek sayı olarak, H1-H4 koşulmadan önce): aday havuzundaki açık kayıtlardan
      toplu testte sınanacak doğrulayıcı testler ayıklanır — "3". Ayıklama ayrı bir iştir; denetçi eşlik eder.
    - (16, sonuç) **Global payda = 1039** — "A". Aday havuzunun kendi kuralı (`bulgular/aday_bulgular.json` 'kural' ve
      2026-08-20 '_sayim_notu.bonferroni_paydasi' uygulaması: numaralı her aday 1 sayılır): 1034 numaralı aday
      (numara 1-1042, tekil) + H1-H4 + H-e1. Global eşik 0,05 / 1039 = 0,0000481. Payda H1-H4 koşulmadan önce
      sabitlendi; küçültülemez. İleride ayıklama yapılırsa yalnız "ek, daha gevşek okuma" olarak raporlanır.
      Kapı testi, süzgeç doğrulaması ve 435 ekleri paydaya girmez.
    - (13, güncelleme) Artırma kuralı gereği permütasyon sayısı dört testte de **420.000** (ulaşılabilir en küçük p
      ≈ 0,0000024 ≤ eşiğin 20'de biri). Sonuç iki eşikle raporlanır: yerel 0,0125 ve global 0,0000481.

28. **Denetim 7 sonrası teyitler (2026-12-05).** Denetçi dört yanıtın kayda belirsiz geçtiğini bildirdi; yeniden soruldu.
    - (a) md. 27 (13) "E" yanıtı → teyit: **"Doğru, 420.000 kalsın"**.
    - (b) md. 25 nakarat kuralı → **"103: denetçinin okuması"**: 'tam' kalıbı sûrede daha önce herhangi bir türde
      geçmiş ayet tekrardır. md. 25'teki "temsilci ilk tam ayet / 99 ayet" GEÇERSİZ; ön-kayıt §8.14-1a. Nakarat2 kolu 99,
      son geçiş kolu 111 ayet çıkarır.
    - (c) md. 27 elenenler kuralı → **"Sonunda yeniden okuruz"**: liste kayıtta kalır, çalışma bitince birlikte gözden
      geçirilir; yeni analiz ayrı karar gerektirir.
    - (d) md. 26 (6) H2 tablosu → **"Ön-kayıttaki gibi olsun"**: md. 26 (6) GERİ ALINDI. Önce ton (cemâl, denge, celâl) ×
      sınıf (A, R) tablosu kurulur; yalnız bir hücre 5'in altındaysa celâl ile denge birleştirilir; BÜTÜN karmalar (40)
      dışarıda. Sapma yok. Açık kalan: 3×2 tabloda "log-odds oranı"nın tanımı (ön-kayıt tek bir oran der) — sorulacak.
    - Denetim 7'nin öteki bulguları (körlük notları, md. 27 (7) ve (14a)'nın niteliği, kalan tanım boşlukları, ELENENLER
      eksikleri, bayat ifadeler) sırayla ele alınacak.
    - (e) H2 istatistiği (3×2 tabloda tek log-odds oranı tanımsız) → kullanıcı: **"Değiştirme, mevcut kalsın, devam
      edelim"**. OKUMA (ana oturum): ön-kayıt değiştirilmez; istatistik ön-kayıtta yazıldığı gibi TEK log-odds oranıdır
      ve hipotez cümlesindeki karşıtlıktan hesaplanır — cemâl ↔ (celâl ve denge), A ↔ R; tablo 3×2 olarak kurulup
      raporlanır; "hücre < 5 ise birleştir" notu raporlanan tabloya uygulanır; 40 karma dışarıda. İki ayrı oran ya da
      ki-kare (sapma olurdu) SEÇİLMEDİ. Yanıt kısa olduğu için bu okuma §8.14 yazılırken kullanıcıya gösterilecek.
    - (f) H2 güç kuralı (md. 27 (7)'deki "hücre < 5 ya da etkin örneklem < 10 sûre → test edilemedi") **KALDIRILDI** —
      "1". H2 her durumda koşulur, p ve etki büyüklüğüyle raporlanır; küçük hücre için yalnız ön-kayıttaki birleştirme
      uygulanır; etkin örneklem bilgi olarak verilir. md. 27 (7)'nin geri kalanı (yalnız tabloya girenler sûre içinde
      karıştırılır; tek yönlü ana sonuç, iki yönlü yanında) geçerli.
    - (g) "Kırılgan" tanımı SIKI okumaya çevrildi — "1": md. 27 (14a) GEÇERSİZ. Ana analizde yerel eşiği (0,0125) geçen
      bir sonuç, ön-kayıtlı kollardan (tekrarlar dahil, nakarat2, e_oto, belirsiz → denge, e_suzgec) birinde eşiği
      geçemiyorsa ya da etkinin işareti dönüyorsa 'kırılgan' etiketi alır; ana analizde geçemeyip bir kolda geçen
      sonuç da aynı etiketi alır. md. 27 (14b, c) geçerli.
    - (h) H1 formülü — "Evet": R payı = YALNIZ R sınıfı (AR ayrı); payda = sûrenin ana analizdeki (tekilleştirilmiş)
      ayet sayısı; istatistik = ayet sayısıyla AĞIRLIKLI sûreler arası varyans, Σ n_s (p_s − p̄)² / Σ n_s. Sonuç
      cümlesinde zayıf null notu yer alır (md. 27 (12)).
    - (i) H2 ayrıntıları — "1": log-odds oranında HER hücreye 0,5 eklenir, her zaman (gerçek tablo ve her permütasyon).
      Bilgi (ön-kayıt §4.3'te zaten tanımlı, karar değil): `ton_kismi` mühürler gerçek tonlarıyla tabloya girer
      ('azîz + hakîm' = celâl; 46 ayet) ve sayıları raporlanır; 'belirsiz → denge' kolunda 'azîz + hakîm' celâl + denge
      karmasına dönüşür ve tablodan çıkar — raporda açıkça yazılır.
    - (j) H3 ayrıntıları — "A, b, d onaylı; C 1": (a) merkez payı = merkez bantlı ayet / bantlı ayet, mühürlü ve
      mühürsüz için ayrı; istatistik farktır. (b) 'a/r durumu' = (lafız var / yok) × (Rab var / yok), dört birleşim;
      5 mora bandıyla 20 tabaka. (c) küçük tabakalar BİRLEŞTİRİLMEZ; karıştırmanın etkisiz kaldığı ayet sayısı
      raporlanır. (d) doğrulayıcı olmayan üç örtüşme kolu: ilâhî esmâ tokenleri çıkarılarak; Rab çıkarılarak; 'abd kökü
      çıkarılarak; 'kaybolma' = birinci kolda p > 0,05 ya da işaret değişimi (md. 26 (10)).
      (e) H3'ün statüsü (doğrulayıcı mı, tanımsal örtüşme ölçümü mü) — YANIT VERİLMEDİ, yeniden sorulacak.
    - (k) **H3'ün statüsü — "1": H3 koşulur ama DOĞRULAYICI KANIT SAYILMAZ.** Test yazıldığı gibi koşulur, p ve etki
      büyüklüğü raporlanır, global paydadaki yeri değişmez; sonuç "körlük bozuk: H3'ün gözlenen yönü tanım
      kararlarından önce biliniyordu" notuyla verilir ve 'desteklendi' hükmü kurulmaz; H3 tanımsal örtüşmenin
      ölçümü olarak raporlanır. Asıl bilgi birinci örtüşme kolundandır (ilâhî esmâ tokenleri çıkarılınca etki kalıyor
      mu); kalırsa yeni bir ön-kayıtla sınanacak ADAY olur (denetim 7, bulgu 6).
    - (l) Beş teknik nokta — "Evet": (1) etki büyüklüğü: H1 gözlenen varyans / null ortalaması; H2 log-odds oranı; H3
      merkez payı farkı; H4 gözlenen siluet − null ortalaması; aralık = null dağılımının %2,5-%97,5'i. (2) H4: standart
      kütüphane (sürümü raporda); en iyi k eşitse küçük olan; her permütasyonda yeniden standartlaştırma ve k seçimi.
      (3) duyarlılık kollarında 20.000 permütasyon (yalnız yerel eşikle karşılaştırılır); ana analiz 420.000. (4) e_oto
      ve e_suzgec kollarında sınıf, mühür ve ton o kolun tanımından yeniden türetilir. (5) 1:1 analizde kalır, raporda
      dipnotla işaretlenir; öteki 112 besmele sayılmaz (ELENENLER). Üç körlük notu ön-kayda yazılır.
    - Düzeltme (denetim 7, bulgu 13): md. 27 (16)'daki "aday havuzunun kendi kuralı" ifadesi yanlıştır; "numaralı her
      aday 1 sayılır" havuzun `kural` METNİNDE yazmaz, 2026-08-20 `_sayim_notu` UYGULAMASINDAN ana oturumun çıkarımıdır.
      Karar (payda 1039) değişmez.

29. **Denetim 8 sonrası kararlar (2026-12-05).** Denetim 8: §8.14 betik yazımına hazır değil; md. 28e okuması kullanıcıya
    gösterilmeden kesin karar gibi yazılmıştı. Yeniden soruldu.
    - (a) **H2 istatistiği → "İki ayrı oran"**: celâl ↔ cemâl ve denge ↔ cemâl, her biri A ↔ R sınıfıyla ayrı log-odds
      oranı. md. 28e'deki okuma ve §8.14-7'deki "tek oran, cemâl ↔ (celâl + denge)" GEÇERSİZ. Bu ön-kayıttan SAPMADIR
      (§5 H2 tek istatistik sayar): test sayısı 4'ten 5'e çıkar; yerel eşik, global payda ve §5'teki "hücre < 5 ise
      birleştir" notunun uygulanışı buna göre yeniden yazılmalı — kullanıcıya gösterilecek, onaysız yazılmaz.
    - (b) **'Belirsiz → denge' kolu → "Mühür düzeyi"**: yalnız tümüyle belirsiz tonlu mühürler (6) denge sayılır;
      'azîz + hakîm' celâl kalır. md. 28i ve §8.14-11'deki lemma düzeyi okuma GEÇERSİZ.
    - (c) **Nihai hüküm → "Evet, hüküm verilir"**: payda sabit olduğundan global eşiği geçen sonuç 'desteklendi';
      yalnız yerel eşiği geçen 'yerel düzeyde; global eşiği geçemedi'; hiçbirini geçemeyen 'desteklenmedi'; H3 her
      durumda hükümsüz. §8.13'teki "nihai hüküm bekliyor; 'desteklendi' denmez" ifadesi bununla değişir.
    - (d) Sekiz teknik ayrıntı ve H3 statüsünün sapma işareti → **"Tek tek bakalım"**; sırayla sorulacak.
    - (e) "İki ayrı oran" kararının sonuçları — **"Evet"**: H2a = celâl ↔ cemâl, H2b = denge ↔ cemâl (her biri A ↔ R,
      2×2, dört hücreye +0,5, ln(OR), tek yönlü ana / iki yönlü yanında, ton sûre içinde karıştırılır). (1) Doğrulayıcı
      test sayısı 5 (H1, H2a, H2b, H3, H4); **yerel eşik 0,05 / 5 = 0,01** (0,0125 GEÇERSİZ). (2) **Global payda 1040**
      (1034 + H1 + H2a + H2b + H3 + H4 + H-e1); global eşik 0,05 / 1040 = 0,0000481; 420.000 permütasyon yeterli
      (gereken ≥ 416.000). (3) §5 Notu: iki tablodan birinde bir hücre < 5 ise celâl ile denge birleştirilir ve H2 tek
      oranla (celâl + denge ↔ cemâl) koşulur; eşikler yine 5 teste göre kalır. (4) H2a ve H2b aynı cemâl grubunu
      kullanır, bağımsız değildir; ikisi birlikte anlamlı çıksa da "iki ayrı kanıt" sayılmaz — raporda yazılır.
      'Kırılgan' ve duyarlılık kolları H2a ve H2b için ayrı uygulanır. Körlük notuna eklenir: H2 tanımı ton marjinali
      görüldükten sonra dört kez değişti (md. 26 (6) → 28d → 28e → 29a).
    - (f) Teknik 1 — p kuyruğu — "Evet": p = (#{null ≥ gözlenen} + 1) / (permütasyon + 1); beş test de 'büyük' yönünde
      (H1 varyans; H2a / H2b ln(OR) > 0; H3 merkez payı farkı > 0; H4 siluet); eşitlik karşılaştırması 1e-9 göreli
      toleransla; H2a, H2b ve H3 için iki yönlü p = min(1, 2·min) ayrıca raporlanır.
    - (g) Teknik 2 — +0,5: H2a ve H2b'nin dört hücresine (md. 29e ile kapandı; ayrı karar yok).
    - (h) Teknik 3 — H1'de p̄ = ayet sayısıyla ağırlıklı ortalama (toplam R ayeti / toplam ayet; permütasyonda sabit) — "1".
    - (i) Teknik 4 — kol × test — "1": bir kol bir testin girdi verisini değiştirmiyorsa o test için KOŞULMAZ, raporda
      "ana analizle özdeş" yazılır; özdeşlik betikte veri karşılaştırılarak saptanır. Beklenen: tekrarlar dahil ve son
      geçiş → beş test; nakarat2 → H1, H4; e_oto, e_suzgec, alt sınıf → H2a, H2b, H3, H4; belirsiz → denge (mühür
      düzeyi) → H2b, H4; H3 örtüşme kolları → H3; kısa sûreler → H4. e_oto / e_suzgec kollarında bant değişmez.
    - (j) Teknik 5 — "1": H1 ve H4'te 'etkinin işareti' = (gözlenen − null ortalaması) farkının işareti; 'kırılgan'ın
      iki ölçütü (eşik ve işaret) beş testte de uygulanır.
    - (k) Teknik 6 — "1": H3 örtüşme kollarında her şey o kolun tanımıyla BAŞTAN kurulur — çıkarılan tokenlar yok
      sayılarak bant yeniden hesaplanır; kavram tokeni kalmayan ayet o kolda bantsızdır ve analize girmez; mühür yalnız
      o kolun bantlı ayetleri arasında, aynı 20 tabakayla karıştırılır; her kolda bantlı / merkez ayet sayısı, etki ve p
      raporlanır. Kol 1'de çıkarılan = hem beş kavramdan birine ait hem `e_el` 'ilahi' tokenlar; kol 2'de çeper bandı
      kalmaz (soru merkez ↔ orta'ya iner, raporda yazılır).
    - (l) Teknik 7 — "1": H4 kısa sûre kolunda ÖNCE 19 sûre çıkarılır, SONRA etiketler kalan ayetler arasında karıştırılır.
    - (m) Teknik 8 — "1": içerik kelimesi = BÖLÜT; isim türü (N; ADJ / PN dahil) ve (kökü var ya da PN) ve şu YEDİ
      etiketten hiçbiri değil: PRON, DEM, REL, T, LOC, COND, INTG. §8.14-4'teki beş etiketli metin yazım hatasıydı;
      636 ve bütün mühür sayıları yedi etiketli tanımla üretildi, değişmez.
    - (n) Alt sınıf kolunun mekanik kuralı ve 90 tokenlik liste (temyiz 23, vecede 4, inne + kâne 63;
      `betikler/esma_alt_sinif.py`, `tablolar/esma_alt_sinif.json`) dondurulmaya uygun — "Evet". Liste betiklerle aynı
      commit'te dondurulur; denetçi 90 tokeni metne karşı okur.
    - (o) H3 statüsü ön-kayıttan SAPMA (tutucu yönde) olarak işaretlenir; H3 hüküm almasa da test sayısındaki (5) ve
      global paydadaki (1040) yeri korunur — "Evet".

30. **Denetim 9 sonrası kararlar (2026-12-05).** Denetim 9: alt sınıf listesi dondurulabilir (90 token metne karşı
    okundu; yanlış 0, kaçan 0); §8.14 için dört karar eksikti.
    - (K1) **H2'nin hükmü → "İkisi de geçerse"**: 'H2 desteklendi' yalnız H2a VE H2b'nin ikisi de eşiği geçerse kurulur;
      yalnız biri geçerse "kısmen: yalnız celâl (ya da denge) kolu" yazılır. H2a ve H2b ayrıca tek tek raporlanır.
    - (K2) **§5 Notu → "Ana analiz belirler"**: hücre sayısına yalnız ANA analizin gözlenen tablosunda (tekil veri,
      0,5 eklenmeden) bakılır; H2a ya da H2b'nin bir hücresi < 5 ise ana analiz ve BÜTÜN kollar birleşik tek oranla
      (celâl + denge ↔ cemâl) koşulur; değilse hepsi H2a / H2b ile. Bir kolda hücre < 5 olursa kol aynı biçimde
      koşulur, "küçük hücre" notu düşülür.
    - (K3) **H2 null'ı → "Üç ton birlikte"**: tabloya giren bütün mühürlerin tonu (cemâl, denge, celâl) sûre içinde
      birlikte karıştırılır; H2a ve H2b AYNI karıştırmadan hesaplanır. §8.14-17a'daki "o tabloya giren ayetler
      arasında" okuması GEÇERSİZ (ana oturum kullanıcıya göstermeden yazmıştı).
    - (K4) **H4 ağırlığı → "Onaylı"**: ağırlık yalnız siluet ortalamasında (w = min(1, ayet sayısı / 5)); kümeleme
      ağırlıksız; mühürü ya da bantlı ayeti olmayan sûrede o bileşenler dönüşümde 0 olur.
    - Yazım tamamlamaları (karar değil) ön-kayıt §8.14-18'e yazılır.

31. **Denetim 10 sonrası kararlar (2026-12-05).** Denetim 10: "şu düzeltmelerle hazır".
    - (a) **H2'nin hükmü → "Zayıf olanın düzeyi"**: ikisi de global eşiği geçerse 'desteklendi'; ikisi de en az yerel
      eşiği geçerse 'yerel düzeyde'; yalnız biri en az yerel geçerse 'kısmen'; hiçbiri geçmezse 'desteklenmedi'.
    - (b) **H4 tek üyeli küme → "Evet, sıfır"**: tek sûreden oluşan kümede sûrenin siluet değeri 0 (§8.14-18d'de
      kullanıcı onayı olmadan yazılmıştı; şimdi onaylandı).
    - (c) **Aday 435 ekleri → "Ekler sonraya; önce H1-H4"**: Ek A ve Ek C'nin tanımsız noktaları ayrı bir turda
      karara bağlanır; H1-H4 betikleri şimdi yazılıp dondurulur. md. 24'teki "önce Ek A + Ek C, sonra H1-H4"
      sırasından SAPMA; `ONKAYIT_435_ek.md` §8.2.
    - Yazım: tek parça birleşik tanım `notlar/TANIM_esma_h14.md` (yeni karar içermez); ön-kayıt §8.14-19.

32. **KÖRLÜK İHLALİ kaydı (2026-12-05; ana oturumun hatası; kullanıcıya bildirildi).** `esma_h14.py`'nin ilk yapay
    deneme kipi etiket beşlisini birlikte karıştırdığı için H2a, H2b ve H3'ün gerçek GÖZLENEN değerleri göründü
    (ln(OR) ≈ 1,49 ve 1,02; merkez payı farkı ≈ 0,204); gerçek null'a ait p değerleri görülmedi. Bütün tanımlar bu
    olaydan önce yazılmıştı (TANIM, commit 400333b); sonrasında tanım değişmedi. Yapay kip düzeltildi. Ön-kayıt
    §8.14-20. Bundan sonra H2 ile ilgili hiçbir tanım değiştirilemez.

33. **Denetim 11 sonrası kararlar (2026-12-05).** Denetim 11: ihlal gerçek ama sınırlı; betik "şu düzeltmelerle
    dondurulabilir"; denetçinin H2 için önerisi koşullu hükümdü.
    - (a) **H2'nin statüsü → "Hükümsüz (H3 gibi)"**: H2a ve H2b koşulur ve raporlanır; 'desteklendi' hükmü kurulmaz;
      test sayısındaki (5) ve global paydadaki (1040) yerleri korunur; 'kırılgan' etiketi almazlar. Doğrulayıcı hüküm
      alan testler yalnız **H1 ve H4**. md. 30 K1 ve md. 31a'daki H2 hüküm kuralı yalnız betimleme düzeyi olarak
      raporlanır. (Kullanıcı, denetçinin önerdiği koşullu hüküm yerine daha temkinli olanı seçti.)
    - (b) **Ton eşlemesi düzeltmesi → "Evet, denetçinin reçetesiyle"**: ton tablosunun anahtarları esmâ listesiyle aynı
      kuralla korpus lemmalarına bağlanır (hayy, hâd); ton assert'i 187 / 274 / 122 / 47 / 6, eksik 0.
    - (c) **H2 kodu → "Bağımsız yeniden yazım"**: denetçi H2'yi TANIM'dan, ana oturumun kodunu kullanmadan yeniden yazar;
      iki sürüm yapay veride aynı sonucu veriyorsa onaylanır.

34. **Dondurma (2026-12-05).** Bağımsız denetim 12: "DONDURULABİLİR"; H2'nin bağımsız yeniden yazımı ana betikle
    yapay veride her noktada uyuştu. `betikler/esma_h14.py` (f94a41aa…) ve `notlar/TANIM_esma_h14.md` sürüm 2
    (0d950981…) commit 8db50a3 üzerinde donduruldu; ön-kayıt §8.14-22. Koşu zamanı kullanıcı kararıdır.

35. **H1-H4 tek koşu (2026-12-05; kullanıcı "Devam").** Sonuç ön-kayıt §8.15: **H1 desteklendi** (p = 0,0000024; global
    eşik; 'kırılgan' değil; zayıf null sınırıyla — yalnız "R payı sûreden sûreye rastlantıdan fazla değişiyor"),
    **H4 desteklenmedi** (p = 0,519). Hükümsüzler: H2a p = 0,033, H2b p = 0,0102 (ikisi de yerel eşiğin üstünde);
    H3 ana analizde p = 0,0000024 ama esmâ tokenleri çıkarılınca etki kayboldu (fark −0,015; p = 0,92) → tanımsal
    örtüşme. Çıktılar `ciktilar/esma_h14_*.json`, `tablolar/elenenler.json`. Koşu sonrası bağımsız denetim yapılacak.

36. **H1 sonrası keşif ve işaretli kontrol sorusu (2026-12-05).** Kullanıcı: "Kontrol sorusunu işaretle bakacağız ama
    önce ; AR ve A içinde baksak mı". (a) Kontrol sorusu (aynı dengesizlik kavm, kitap, yevm gibi sık kelimelerde de
    var mı; H1 Rab'a özgü mü) `notlar/KESIF_h1_sonrasi.md` §1'e **BEKLİYOR** olarak işlendi; koşulmadı. (b) H1 ölçüsü
    A, AR, E, 0 ve birleşik bayraklara keşif olarak uygulandı (ön-kayıtlı değil, hükümsüz): fazla-yayılım beş sınıfın
    hepsinde var (oran R 2,62 · A 2,94 · AR 1,42 · E 3,69 · 0 1,84); ayrıntı aynı notun §2-§3'ünde.
    *Ek (Denetim 14):* oranlar sınıflar arasında karşılaştırılamaz; göstergeler bağımlıdır ('0' yayılımı büyük ölçüde
    A'nın aynası) — notun §4'ü. Keşif H1 hükmünü değiştirmez. Özgün keşif betiği kaydedilmemişti; yeniden üretim
    betiği `betikler/denetim/kesif_h1_siniflar_denetim.py`.

37. **H1 kontrol sorusu — tanım kararları, tur 1 (2026-12-05 akşam; denetçi okuması önce, kullanıcı seçimi sonra).**
    Denetçi `KESIF_h1_sonrasi.md` §4'teki 8 noktaya 7 ek nokta (9–15) ekledi; kelime dağılımına bakılmadı (körlük korunuyor).
    (a) **Hedef (nokta 3):** R (Rab var, lafız yok); kontrol kelimelerine aynı dışlama: 'X var, lafız yok'. 'Rab var' / 'X var' ikincil kol olabilir. — kullanıcı seçimi "R + aynı dışlama (Önerilen)".
    (b) **Birim (nokta 2):** lemma, yalnız isim (N) bölütleri — H1'deki `r` tanımıyla eşlik. — "Lemma, yalnız isim (Önerilen)".
    (c) **Özel adlar (nokta 10):** PN kontrol havuzundan dışlanır. Her durumda dışlananlar: Rab, lafız, Allâhümme, 72 esmâ lemması, işlev kelimeleri; hepsi ELENENLER'e `kontrol_disi_lemma` etiketiyle betik çıktısı olarak yazılacak. — "PN dışlansın (Önerilen)".
    *Yapısal sayım (ana oturum, kelime adı ve dağılım yok; ham morph N, PN-dışı, ilk LEM NFC, lafız dışlaması ve tekilleştirme uygulanmadan):* 3164 lemma; ayet-varlık ≥600: 5 · ≥300: 13 · ≥200: 24 · ≥100: 52 · ≥50: 113. R'nin 629'una yakın sıklıkta isim neredeyse yok; denetçi 1/9/4'ü buna göre yeniden değerlendirdi.
    (d) **Havuz ve K (nokta 1, 9):** aynı tanımla (N, PN-dışı, Rab/esmâ/lafız/işlev dışı, lafız dışlamalı, tekil 6133 ayet) en az 50 ayette geçen BÜTÜN lemmalar; K kurala bağlı, koşuda kesinleşir; en küçük p = 1/(K+1). — "50+ ayetin hepsi (Önerilen)".
    (e) **Birincil ölçü (nokta 4):** ρ̂ = (V_gözlenen − null ort.) / (p̄(1−p̄)) (beta-binom altında sûre içi korelasyon tahmini); p_sıra = (#{kontrol ρ̂ ≥ ρ̂_R} + 1) / (K + 1). Kol: log oran ~ log sıklık regresyon artığının sırası. Tanılama (yalnız rapor): ρ̂ ile log sıklık Spearman. — "ρ̂ sırası (Önerilen)".
    (f) **A koşullaması (nokta 7):** lafız dışlaması yeter; ana analiz H1'in 15 tabakasıyla; lafız bayrağıyla 30 tabakalı null yalnız duyarlılık kolu. — "Dışlama yeter, ek kol (Önerilen)".
    (g) **Karar kuralı (nokta 5):** p_sıra ≤ 0,05 → "Rab, sıklığı karşılaştırılabilir isimlerden daha fazla sûre-yığılması gösteriyor"; değilse → "H1'in yayılımı Rab'a özgü olarak ayırt edilemedi; sûrelerin söz dağarcığı farkıyla uyumlu" ('eşdeğer' denmez). — "0,05 ve bu iki cümle (Önerilen)".
    (h) **P ve tohum (nokta 13):** kelime başına P = 20.000; R aynı P ile yeniden hesaplanır (H1'in değeri kullanılmaz); tohum `default_rng([20261205, 5, j])`, j = kelime sırası. — "Öneri gibi (Önerilen)".
    (i) **Veri ve kollar (nokta 12):** tekil 6133 ayet, aynı 15 tabaka; varlık ayet düzeyinde (çok geçiş tek); kollar 'tekrarlar dahil' ve 'nakarat2'. — "Öneri gibi (Önerilen)".
    (j) **Payda (nokta 6):** 1040'a eklenmez; "H1 yorum kontrolü" etiketiyle kendi 0,05 eşiğiyle; H1 hükmünü değiştirmez. — "Ayrı yorum kontrolü (Önerilen)".
    (k) **Koşu düzeni (nokta 8):** TANIM + betik SHA dondurma; yapay kip kelime–sûre ilişkisini baştan karıştırır, gerçek değer göstermez (md. 32 emsali); betik kelime başına sonuç basmaz; bağımsız denetçi → tek koşu → koşu sonrası denetim. — "Öneri gibi (Önerilen)".
    (l) **Nokta 11, 14, 15:** lemma kaynağı `morph.txt`, ilk LEM, NFC, tam dizge eşitliği, hareke varyantı birleştirilmez; Rab'daki 'efendi' anlamı (Yûsuf) kontrollerde de süzülmez, eşlik kabul edilir; ön-kayıt "körlük kısmen bozuk" etiketini taşır, kavm/kitap/yevm'in önceden anıldığı kaydedilir. — "Üçü de böyle (Önerilen)".
    Sonraki adım: ön-kayıt taslağı `notlar/ONKAYIT_h1_kontrol.md` → bağımsız denetim → betik + yapay kip → dondurma → tek koşu.

38. **H1 kontrol ön-kaydı — denetim 15 sonrası kararlar (2026-12-05 akşam).** Denetim 15 (`ONKAYIT_h1_kontrol.md` taslağı):
    "şu düzeltmelerle hazır"; KRİTİK: taslağa kullanıcı kararı olmadan `r_disi_lemma` dışlaması eklenmişti (ana oturumun hatası),
    kolların tohum / P / havuzu tanımsızdı. Kullanıcı seçimleri:
    (a) `r_disi_lemma` dışlaması çıkarılır; md. 37c listesine sadık kalınır. — "Çıkarılsın (Önerilen)".
    (b) Gerçek koşuda lemma başına ρ̂ yalnız JSON'a yazılır (ekrana basılmaz). — "JSON'a yazılsın (Önerilen)".
    (c) 'Rab var' / 'X var' (lafız dışlamasız) hüküm taşımayan kol olarak koşulur. — "Kol olarak koşulsun (Önerilen)".
    (d) NV ve ADDR etiketli bölütler de dışlanır. — "İkisi de dışlansın (Önerilen)".
    (e) Kollarda havuz ana analizden sabit. — "Ana analizden sabit (Önerilen)".
    (f) Dışlanan lemmalar ayrı dosyaya: `tablolar/elenenler_h1_kontrol.json`, etiketler `kontrol_disi_lemma` ve `kontrol_esik_alti`;
        H1-H4'ün dondurulmuş `tablolar/elenenler.json`'u değişmez. — "Ayrı dosya (Önerilen)".
    (g) Üç ana oturum önerisi onaylandı: K < 19 → betik durur, kullanıcıya sorulur; j = Python `sorted()` NFC kod noktası sırası,
        kol tohumu `default_rng([20261205, 5, kol, j])`, P = 20.000; regresyon kolu ağırlıksız, R hariç, kontrollerde
        birini-dışarıda-bırak artığı. — "Üçü de onay (Önerilen)".
    Denetçinin önerilen (8–13) düzeltmeleri ön-kayda işlendi: bölüt düzeyinde süzgeç; lemma sabitleri `z.ALLAH`/`z.RAB`/`z.SET`;
    eşitlik toleransı 1e-9; ρ̂ gürültü sınırı ve z tanılaması; yapay kipte ekilmiş ρ doğrulaması; ρ̂ ölçek sabiti c (sırayı değiştirmez).

39. **H1 kontrol ön-kaydı — denetim 16 sonrası kararlar (2026-12-05 akşam).** Denetim 16 (sürüm 2): kritik yok, md. 37–38'e
    sadık, kullanıcı kararı olmadan eklenmiş hüküm kuralı yok; "şu düzeltmelerle hazır" (O1–O4, K1–K8). Kullanıcı seçimleri:
    (a) Kısmen dışlanan lemmalar (bazı bölütleri süzgeçten dönen) `elenenler_h1_kontrol.json`'da ayrı alt alanda, dışlanan bölüt
        sayısı ve nedeniyle listelenir; `kontrol_disi_lemma` yalnız hiç bölütü geçmeyen lemmalara verilir. — "Ayrı alt alanda yazılsın (Önerilen)".
    (b) Yapay kipte ekilmiş ρ doğrulaması: ρ ∈ {0; 0,01; 0,03; 0,1} × p̄ ∈ {0,01; 0,05; 0,10}, her biri 200 tekrar, beta-binom
        üretim; ölçüt ρ > 0 için ρ̂/c ortalaması ekilenin ±%20'si içinde, ρ = 0 için ortalama 0'dan 2 standart hatadan uzak değil;
        tutmazsa betik dondurulmaz, kullanıcıya dönülür. — "Öneri gibi (Önerilen)".
    (c) K < 19 durması yalnız gerçek koşuda (`--kos`); yapay kip K'yı ne hesaplar ne basar. — "Yalnız gerçek koşuda (Önerilen)".
    Denetçinin öteki düzeltmeleri (kolların `veri()` karşılığı, JSON şeması, yapay kipte permütasyonun yeri, regresyon kolunun p'si,
    tolerans, dosya yolu, seçenek çakışması, ELENENLER.md satır zamanı, kol 3'ün boşluğu) ön-kayda sürüm 3 olarak işlendi.

40. **H1 kontrol — DONDURMA (2026-12-05 akşam).** Denetim 17: betik ön-kaydı doğru uyguluyor, kritik yok; ORTA 2 (yapay koruma
    işlevsizdi; tek koşu kayba açıktı) ve KÜÇÜK 6 düzeltildi; düzeltme doğrulaması: "DONDURULABİLİR". Yapay kip (kollar dahil,
    P = 500) yeniden koşuldu; ekilmiş ρ doğrulaması 12 / 12 geçti; gerçek değer, K, kelime adı basılmadı.
    Dondurulanlar: `betikler/h1_kontrol.py` SHA-256 647308fb741273735b28e989453997f6aa0ad306446e4b4ccc0f7bd47fa733ad ·
    `notlar/ONKAYIT_h1_kontrol.md` SHA-256 0d8964cae6bb40baf0815280763a1b448f96a30d3d1af3d4c5662ec7b085c3f6.
    Tek gerçek koşu (`--kos`) kullanıcı onayı bekliyor.
    *Kullanıcı (2026-12-05 akşam): "Bekle"* — tek koşu yapılmadı; dondurulmuş hâlde bekliyor. Koşu, dondurulmuş SHA'lar
    doğrulanarak (`sha256sum betikler/h1_kontrol.py notlar/ONKAYIT_h1_kontrol.md`) `cd calisma && python3 h1_kontrol.py --kos`
    ile, kullanıcı onayıyla başlatılır; ardından koşu sonrası bağımsız denetim.

41. **H1 kontrolü İPTAL (2026-12-05 akşam) — kullanıcı: "Peki kaldıralım o zaman" → amaç sorusuna "Bu testi tamamen bırak".**
    Dondurma (md. 40) geri çekildi; `--kos` HİÇ KOŞULMADI; `h1_kontrol.json` / `elenenler_h1_kontrol.json` üretilmedi.
    Betik ve ön-kayıt depoda kalır (silinmez), durumları "iptal — koşulmadı" (`ONKAYIT_h1_kontrol.md` §9). Körlük iptal anında
    yerindeydi: kontrol lemmalarının gerçek sıklığı, dağılımı, ρ̂'si ve K hesaplanmadı (yalnız md. 37'deki adsız yapısal sayım).
    Sonuç: H1 hükmü (§8.15) zorunlu yorum sınırıyla aynen kalır — "yalnız sûreler arası değişkenlik"; Rab'a özgü olup olmadığı
    SINANMADI. `KESIF_h1_sonrasi.md` §1'deki kontrol sorusu: iptal edildi, bakılmadı. ELENENLER'deki iki `kontrol_*` satırı
    üretilmeyecek.

42. **ELENENLER'in birlikte yeniden okunması — usul (2026-12-05 gece; kapanış notundaki "Bekleyen 2").**
    - Karar türü — kullanıcı: "Üç seçenek". Her etiket için: (i) **yerinde kalsın**; (ii) **aday olarak işaretle** — ayrı bir
      kol olarak, yeni ön-kayıtla ve kullanıcı onayıyla açılır; dondurulmuş H1-H4 (`esma_h14.py`, `TANIM_esma_h14.md`) ve
      sonuçları geriye dönük DEĞİŞMEZ; (iii) **şimdilik ertele**.
    - Sıra — kullanıcı: "Büyükten küçüğe". En çok birim düşüren etiket önce (birimler farklıdır: kelime, kayıt, ayet, token,
      kavram, sûre; sayı birimiyle birlikte yazılır); sayılmamış etiketler ("sayılmadı", "betik sayacak" kalanlar) ve kol /
      statü notları sona.
    - Okuma sırasında verilen betimleyici sayımlar (bir etiketin içeriğini görmek için) test değildir, "betimleme" etiketi taşır.
    - Etiket kararları bu maddenin alt maddeleri olarak, kullanıcının sözüyle eklenir (42a, 42b, …).
    - **42a `koksuz_kelime` (27.161 kelime; kapı testinin null havuzu dışında) — kullanıcı: "İi" → (ii) aday olarak işaretle.**
      Betimleme (test değil): 136 lemma; P 7673, REL 3339, PRON 3301, NEG 2646, ACC 2290 …; köksüz özel ad 821 kelime / 62 ad
      (Mûsâ 136, Cehennem 77, Fir'avn 74, İbrâhîm 69 …). Adayın kapsamı açık: Claude'un örneği "köksüz özel adların lafza mesafesi
      için ayrı kol"du; ne ölçüleceği ön-kayıt açılırken kullanıcıyla tanımlanır. Köksüz kelimelerin lafız mesafesi HESAPLANMADI.
    - **42b `bantsiz` (4307 ayet tekil / 4360 tam; H3 istatistiği ve null'ı dışında) — kullanıcı: "ii" → (ii) aday olarak işaretle.**
      Kapsam açık: Claude'un örneği "bantsız ayetlerin mühür / sınıf profili için ayrı betimleme kolu"ydu; ön-kayıtta tanımlanır.
      Bantsız ayetlerin mühür / sınıf profili HESAPLANMADI.
    - **42c `nakarat_ic` (4041 kayıt / 2145 ayet; ayet içi kalıplar tekilleştirmeye girmedi) — kullanıcı: "ii" → (ii) aday.**
      Kapsam açık: Claude'un örneği "ayet içi kalıpların mühür formülleriyle örtüşmesinin betimlemesi"ydi; ön-kayıtta tanımlanır.
      Kalıp dökümü çıkarılmadı (`defter.json` klonda yok; pipeline koşulmadı).
    - **42d `sinif_AR_E_0` (tekil AR 193 · E 134 · 0 3559; H2 tablosu dışında) — kullanıcı: "ii" → (ii) aday.**
      Kapsam açık: Claude'un örneği "E (105 saf tonlu mühürlü) ve AR (25) mühürlülerinin ton dağılımı için ayrı kol"du; ön-kayıtta
      tanımlanır. Bu ayetlerin ton dağılımı HESAPLANMADI (yalnız koşu çıktısındaki marjinal sayılar okundu).
    - **42e `eel_degil` (1140 token / 971 ayet; ilâhî kümesi dışında, e_oto kolunda geri gelir) — kullanıcı: "ii" → (ii) aday.**
      Betimleme: 48 lemma; mü'min 201/202, âhir 154/155, mübîn 118/119 … karışık: velî 73/86, şehîd 37/56, hayy 19/24, vekîl 11/24.
      Kapsam açık: Claude'un örneği "karışık lemmaların ilâhî / değil kullanım bağlamı; aday 1041 ile birleşebilir"di; ön-kayıtta tanımlanır.
    - **42f `muhur_eoto_fazla` (700 ayet, tam korpus; lemma eşlemesiyle mühürlü görünüp e_el ile mühürsüz) — kullanıcı: "İi" → (ii) aday.**
      Betimleme: üreten lemmalar mü'min 118, mübîn 117, âhir 93, evvel 61 …; sınıf 0 410 · A 196 · R 67 · AR 22 · E 5.
      Kapsam açık: Claude'un örneği "42e ile tek kol: esmâ biçimli ama ilâhî olmayan kapanışlar"dı; ön-kayıtta tanımlanır.
    - **42g `ayet_basi_kalibi` (75 öbek / 316 ayet; nakarat sayılmadı, veride) — kullanıcı: "İi" → (ii) aday.**
      Kapsam açık: Claude'un örneği "ayet başı ve kapanış kalıplarının birlikte betimlemesi; `kapanis_kalibi_esmasiz` ile birleşebilir"di.
      Kalıp dökümü çıkarılmadı.
    - **42h `muhur_formulu_yinelenen` (306 ayet; 103 formülün 29'u sûre içi yinelenir; tekilleştirilmedi) — kullanıcı: "İi" → (ii) aday.**
      Betimleme: ğafûr+rahîm 70/55, 'alîm 55/41, 'azîz+hakîm 46/31, rahmân 32/29 (Meryem 14) …
      Kapsam açık: Claude'un örneği "formül başına bir sayılan duyarlılık kolu"ydu. Not: H1-H4 sonuçları biliniyor; bu kol H testlerine
      uygulanırsa KÖR DEĞİLDİR ve doğrulayıcı sayılamaz — ön-kayıtta yazılır.
    - **42i `h2_etkisiz_sure` (48 sûre / 284 ayet; H2'de sûre içi karıştırmanın etkisiz kaldığı sûreler) — kullanıcı: "İi" → (ii) aday.**
      Kapsam açık: Claude'un örneği "H2'nin sûreler arası bileşeni için ayrı kol"du; sonuç bilindiği için KÖR DEĞİL, doğrulayıcı sayılamaz.
    - **42j `icerik_kelimesiz` (183 ayet; içerik bölütü yok, tanım gereği mühür alamaz) — kullanıcı: "İi" → (ii) aday.**
      Betimleme: 1:5, 112:3, 109:2, mukattaa (19:1, 20:1, 26:1 …); Şuarâ 15, Sâffât 14, 'Abese 12, Müddessir 10 …
      Kapsam açık: Claude'un örneği "fiil / zamirle ilâhî gönderge taşıyan içeriksiz ayetlerin betimlemesi"ydi.
    - **42k `kapanis_kalibi_esmasiz` (44 öbek / 180 ayet; nakarat sayılmadı, veride) — kullanıcı: "İi" → (ii) aday.**
      Kapsam açık: Claude'un örneği "42f ve 42g ile tek kol: bütün kapanış formülleri içinde mühürün payı"ydı. Döküm çıkarılmadı;
      denetim 5'e göre öbek sayısı "en uzun kapanışa atama" yüzünden şişik olabilir.
    - **42 usul eki (22:04) — kullanıcı: "Bunları örnek ayet meal ve Arapça ile sor seni kararsız bırakanlar ile".** Kalan etiketlerde
      Claude açık gördüklerine öneri yazar (kullanıcı toplu onaylar ya da değiştirir); kararsız kaldıklarını tek tek, örnek ayetin
      Arapçası ve meali ile sorar. Meal kaynağı `notlar/okuma_metni.json` (Claude'un çalışma çevirisi; Diyanet DEĞİL); Arapça
      `veri/kuran_veri.json` (x:1'e eklenmiş besmele gösterimde atılır).
    - **42l Toplu onay — Claude'un öneri listesine kullanıcı: "Evet".**
      (i) yerinde kalsın: `besmele`, `nakarat_tekrar`, `nakarat_yakin`, `alt_sinif`, `suzgec`, `kisa_sure_h4`, `ton_belirsiz`,
      `h4_ton_disi_muhur` (karma kararına bağlı), `kapi_disi_kavram`, `ton_disi_token`, `h3_etkisiz_tabaka`, `geri_alinan_karar`,
      `gelistirme_disi_6`, `payda_disi_test`, `kapi_dilim_kollari`, `h2_tek_oran`, `h3_dogrulayici_statu`, `h4_sabit_bilesen`,
      `h2_korluk`, `h2_dogrulayici_statu`, `allahumme`, `edim_mekanik_kol`, `edim_hipotezi` (ikisi zaten aday statüsünde).
      (iii) ertele: `aday435_ekleri` (Bekleyen 3).
      Kararsız (tek tek sorulacak): `nakarat_sureler_arasi`, `karma`, `liste_disi_ilahi_cogul`, `tartismali`, `set_disi_esma`, `r_disi_lemma`.
    - **42m `nakarat_sureler_arasi` (76 öbek / 178 ayet; esmâlı 3 öbek / 7 ayet) — kullanıcı: "İi" → (ii) aday.**
      Kapsam açık: Claude'un örneği "sûreler arası tam tekrar ağı; aday 1040 ile birleşebilir"di. Döküm çıkarılmadı.
      Yan not: çalışma mealinde 39:1 ile 45:2 / 46:2 aynı Arapçaya farklı çeviri (tutarsızlık; düzeltme yapılmadı).
    - **42n `karma` (40 ayet tekil / 47 tam; H2 tablosu dışında) — kullanıcı: "İi" → (ii) aday.**
      Betimleme: 40 karmanın 22'sinde 'azîz (çifti rahîm / ğaffâr / ğafûr / 'alîm …). Kapsam açık: Claude'un örneği "karma mühürlerde ad
      eşleşmesi; 'azîz'in çifti"ydi. `h4_ton_disi_muhur` (42l'de i) H4 için yerinde kalır; bu aday ayrı koldur.
    - **42o `liste_disi_ilahi_cogul` (19 token; +34 göndergesi okunmamış `liste_disi_cogul_aday`) — kullanıcı: "İi" → (ii) aday.**
      Betimleme: râhim 5, hâkim 3, râzık 2, kâdir 2, hâfız 2, fâ'il 2, hâsib 1, münzil 1, müntekim 1. Kapsam açık: Claude'un örneği
      "önce 34 tokenin el okuması, sonra çoğul / ism-i tafdîl kapanışlar kolu"ydu. e_el değişmez.
    - **42p `tartismali` (5 token; 3 kullanıcı kararı 25:59:17, 12:76:33, 6:127:3; 2 denetçi işareti 13:7:15 hâd, 10:25:5 selâm) — kullanıcı:
      "İi" → (ii) aday.** Kapsam açık: Claude'un örneği "yorum ikiliği taşıyan esmâ tokenlerinin tek listede yeniden okunması"ydı;
      25:59 (habîr, değil) ↔ 35:14 (habîr, ilâhî) gerilimi listeye girer. e_el ŞİMDİ DEĞİŞMEZ; değişirse yeni sürüm + sapma kaydı.
    - **42q `set_disi_esma` (sayılmadı; 'azîm 56:74/96, zü'l-celâl 55:27/78, hâdî 25:31 …) — kullanıcı: "İi" → (ii) aday.**
      Kapsam açık: Claude'un örneği "önce tanım ve sayım; 42o ile birlikte '72 set dışı ilâhî adlar' kolu"ydu. Gözlem: üç örnekte ad ayet
      sonunda (mühür konumu) ve Rab'la. Sayım yapılmadı.
    - **42r `r_disi_lemma` + O2 — kullanıcı: "A için i , b için ii".**
      (a) Rab lemması dışındaki akraba lemmalar (rabbâniyyûn 3, ribbiyyûn 1, rabâib 1; hiçbiri Allah'ı göstermez) → (i) yerinde kalsın.
      (b) O2 — Rab lemması içindeki 'efendi' anlamlı rabb (12:41 R, 12:42 R, 12:23 AR tartışmalı; 12:50 ikisini de taşır, R doğru) →
      (ii) aday: sahte Rab'ların bütün korpusta taranması. Dondurulmuş r tanımı (LEM) DEĞİŞMEZ; O2 onarımı `TAM_OKUMA_SONU_LISTESI`'nde
      ayrıca durur.
    - **42 sonucu (ELENENLER yeniden okuması TAMAM, 22:17).** 41 kayıt: (i) 24 · (ii) aday 17 · (iii) 1. Adaylar yalnız işarettir;
      hiçbiri açılmadı, hiçbir veri / e_el / dondurulmuş dosya değişmedi. Aday aileleri (Claude'un gruplaması, kullanıcı onayı yok):
      kapanış formülleri (42e, f, g, h, k, n) · esmâ tanımının sınırı (42o, p, q) · sûreler arası (42i, m) · yapısal profiller
      (42b, c, d, j) · köksüz kelimeler (42a) · sahte Rab (42r-b).

43. **Aday 435 ekleri — tanımsız noktalar, tur 1 (2026-12-05 gece; `ONKAYIT_435_ek.md` §8.2'deki sekiz nokta; kullanıcı: "Esma
    konusunu tamamlayacağız").**
    - **(a) Ek A'nın kavram kümesi ve dilim sayısı — kullanıcı: "A ve D=20".** Kapı testindeki 35 kavramın TAMAMI (kapı sonucuna göre
      seçim yok; `bulgu_allah_gradyan.json`, SHA ecfbd90c…); yalnız ana D = 20; D = 10 / 40 kolları Ek A'da koşulmaz.
    - **(b) Ek A null'ında yönlü mesafesi tanımsız kelimeler — kullanıcı: "A".** Null havuzu YÖNE GÖRE süzülür: o yönde (sûre içi geri /
      ileri) mesafesi tanımlı köklü kelimeler; n = kavramın o yöndeki geçerli token sayısı; dilim profili geçerli tokenlerden. Betimleme
      (kavram düzeyi değil): lafız dışı köklü 47.569 kelimenin geri yönde 6.624'ü, ileri yönde 4.374'ü tanımsız; lafızsız sûre 29.
    - **(c) Ek A mühür duyarlılığında dışlanan — kullanıcı: "A".** Yalnız mühür tokenleri: mühür penceresinde e_el = ilâhî olan VE bir
      kavrama ait tokenler dışlanır; aynı kelimeler null havuzundan da çıkar. Mühür tanımının esmâ ön-kaydı §8.14-4 / -17l olması
      ayrıca soruldu (aşağıda).
    - **(d) Ek C'nin nakarat tanımı — kullanıcı: "A + C", açıklama istenince "X".** Okunuş: tür (a) yalnız `nakarat3` 'tam' (H1-H4'ün
      103 kuralıyla tutarlı; 'ic' 42c'de ayrı aday); düzey (x) kelime düzeyi — iki sınır lafız tokeninin kendisi aynı kalıbın kelimeleri
      içinde. ("C" bu soruda seçenek değildi; kullanıcı düzeltmesi "X" olarak alındı.)
    - **(e) Ek C "nakarat sınırlılar hariç" kolunda düşen — kullanıcı: "A".** Tokenler düşer: işaretli aralığın içindeki kavram tokenleri
      ölçümden, aynı kelimeler null havuzundan çıkar; kalan mesafeler yeniden hesaplanmaz.
    - **(c') Mühür tanımı teyidi — kullanıcı: "diğer sorunun cevabı evet".** Ek A'nın mühür duyarlılığında mühür = esmâ ön-kaydı §8.14-4 /
      -17l (son en çok üç içerik bölütü, yedi etiket dışlaması, e_el = ilâhî; 636 mühürlü ayet).
    - **(f) İkincil testlerin Bonferroni ailesi — kullanıcı: "A", sonuç gösterilince "A2".** TEK aile: Ek A (K0) 70 + Ek B K1-K3 210 = 280
      test; eşik 0,05 / 280 = 0,000179. 10.000 permütasyonla ulaşılamaz (en küçük iki yönlü p 2 / 10.001) olduğu için ikincil testlerde
      permütasyon **100.000** — §1'den ("birincil testle aynı permütasyon") SAPMA, artış yönünde (emsal md. 27 (13)). Duyarlılık kolları
      (mühür hariç, nakarat hariç) paydaya girmez, "korunuyor mu" diye raporlanır; global paydaya girmez (§8.14-12).
    - **(g) Tohum ve akışlar — kullanıcı: "Uygun".** `numpy.random.default_rng([20261204, E, K, k, y])`; E: Ek A = 1, Ek B = 2, Ek C'nin
      birincil teste dönük kolu = 3; K: katman K0-K3 = 0-3; k: kavramın 35'lik dosyadaki sırası 0-34; y: geri 0, ileri 1, birincil ölçü 2.
      Duyarlılık kolları aynı akışı kullanır. Ek C'nin birincil kolu (§8.1 (ii)) kapıyla aynı 10.000 permütasyonla.
    - **(h) Ek A test yönü — kullanıcı: "İki yönlü".** Kapı gibi p = 2 × min(p_alt, p_üst), (sayım + 1) / (P + 1); geri ve ileri ayrı p.
    - **(i) Lafız tokenleri null havuzunda — kullanıcı: "9 b".** Ek A'da lafız tokenleri null havuzundan ÇIKAR (kavram tokenleri lafız
      değildir); kapının havuzundan (2.699 lafız tokeni, mesafe 0) SAPMA.
    - **(j) Ek C "aralık" — kullanıcı: "10 a".** İki sınır lafzın ARASINDAKİ kelimeler; sınır lafızlar hariç.
    - Bilgi (karar değil): 100.000 permütasyonda kapının örnekleyicisi (her satırda bütün havuzu sıralama) bellek / süre olarak
      taşmaz; yerine koymasız örnek, yinelenen indeksli satırları yeniden çekerek (reddetmeli örnekleme; dağılım kesin aynı) üretilir.
    - **(k) Denetim 18 sonrası kararlar — Claude'un yedi önerisine kullanıcı: "Onay".**
      (k-1) Ek C: 'tam' öbeklerin 'ic' geçişleri de, KELİME ARALIĞI kontrolüyle (kalıp `lemma_iskelet.json` üzerinde geçişte aranır; lafız
      kalıbın kelimeleri içinde olmalı) → 13 aralık / 410 kelime (yalnız 'tam' geçişle 9 / 390). (k-2) Mühür kolunda BÜTÜN 987 mühür
      tokeni, nakarat kolunda aralığın BÜTÜN kelimeleri hem kavramdan hem havuzdan çıkar (43c'nin "35 kavrama ait" daraltması geri
      alındı). (k-3) Mühür ve nakarat kolları birlikte uygulanmaz; iki ayrı kol. (k-4) Ek C birincil kolu: tohumda K = 0, yalnız D = 20;
      kapı kararı korunuyor mu ve bant raporlanır. (k-5) 'korunuyor' = kolda anlamlılık kararı ana kolla aynı; yön değişimi tek başına
      bozmaz; token yoksa tanımsız. (k-6) Ek C kelime payı paydası bütün akış (77.429). (k-7) Vokatif Allâhümme (§5): her kavram ve
      yönde, ölçülen aralığın üzerinden vokatif geçen token sayısı raporlanır; çapa değildir.
      Claude'un teknik düzeltmeleri (karar değil): örnekleyicide reddetmeli yol yalnız n(n−1) ≤ H iken (denetim 18 KRİTİK 1: aksi hâlde
      takılabiliyordu); girdi SHA assert'leri (kuran_akis, kok_anlam_tablosu, esma_listesi, lafiz_vokatif, lemma_iskelet, kapı çıktısı);
      JSON'a bulaşma notu; yapay sınama ileri yön ve iki kola genişledi.
    - **(l) Ek C okunuşu teyidi (denetim 19/1) — kullanıcı: "A".** Aynı 'tam' öbeğin aynı ya da FARKLI geçişleri arasındaki aralıklar
      işaretlenir: 13 aralık / 410 kelime (aynı ayet içi 5 / 8; geçişler arası 8 / 402 — Şuarâ kıssa gövdeleri, 24:58→59).

44. **Ek A (K0) + Ek C — DONDURMA ve tek koşu onayı (2026-12-05 23:11) — kullanıcı: "A dondurup koşalım".**
    Denetim 18 (DÜZELTME GEREKİR → 43k ile giderildi) ve denetim 19 (hesap uygun; docstring, boş kavram koruması, yapısal assert
    düzeltildi). Dondurulan: `betikler/ek435_AC.py` SHA-256 1b188044757ea4a859a20231e57bfd5d9b3b364fc52e4303ed8af1ba62bae8af; `notlar/ONKAYIT_435_ek.md` (bu madde yazılmadan önceki hâli)
    SHA-256 161febae1a6947dce2e89a56488aa0a674148ece21053f5ac5cbac600c39589b. Koşu: `cd calisma && python3 ek435_AC.py --kos` (tek koşu; P = 100.000 Ek A, 10.000 Ek C birincil). Ek B (K1-K3)
    1P turundan sonra. Koşudan sonra bağımsız denetim.
    - Koşu yapıldı (2026-12-05 20:12–20:17Z, 308 sn); sonuç `ONKAYIT_435_ek.md` §8.4. Denetim 20: KOŞU GEÇERLİ (yeniden üretim birebir); §8.4a düzeltmeleri.

45. **Tanrısal 1P işaret turu — kapalı protokolün tanımsız noktaları (2026-12-06; `ONKAYIT_435_ek.md` §3 K1, §8.2; kullanıcı: "Devam").**
    Betimleme (morfoloji): birinci şahıs bölütü 6.347 (1P 4.383 · 1S 1.964), 4.880 kelime, 2.277 ayet; ◈A alanı 3.719 ayette.
    - **(a) "1P" kapsamı — kullanıcı: "A".** Birinci şahıs, tekil VE çoğul (ben / biz; bağımsız zamir, bitişik zamir, fiil şahıs eki).
    - **(b) Karar birimi — kullanıcı: "A".** KELİME düzeyi: ajan ayeti okur, birinci şahıs işaretli her kelimeye ayrı karar verir
      (Tanrı / değil / belirsiz). Ön-kayıttaki "konuşanı Tanrı olan ayetlerdeki" ifadesinden SAPMA (karışık konuşanlı ayetler, örn. 2:30).
    - **(c) "Belirsiz" kelimelerin akıbeti — kullanıcı: "C".** Bir ayette en az bir birinci şahıs kelimesi belirsizse ayet K1 (ve üstüne
      kurulan K2, K3) ölçümünden çıkar: kelimeleri kavram tokenlerinden ve null havuzundan düşer; birinci şahıs kelimeleri çapa olmaz;
      ayetteki lafız ve Rab çapa olarak kalır. Belirsiz kelime ve dışlanan ayet sayıları raporlanır.
    - **(d) Hem çapa hem kavram tokeni olan kelimeler — kullanıcı: "A".** K1-K3'te çapa olan her kelime (lafız, Rab, tanrısal birinci
      şahıs, K2 edilgen, K3 ilâhî esmâ) kavram tokenlerinden ve null havuzundan çıkar (43i'nin genişlemesi). Rab'ın K1-K3 testleri
      tanımsız ("token yok"); Bonferroni paydası 280'de kalır (koşulamayan test paydayı küçültmez).
    - **(e) Ölçüt — kullanıcı: "A".** GÖNDERGE: birinci şahıs kelimesi Tanrı'yı gösteriyorsa çapa (39:53 'ibâdî → Tanrı); ön-kayıttaki
      "konuşanı Tanrı olan" ifadesinden SAPMA. Claude'un altı maddelik kural listesinin (kıssa içi tanrısal söz T; qul altında
      Peygamber'in kendisi D; melek / insan / cin / şeytan / ahiret konuşanları D; dua '‑nâ' D; tartışmalı gönderge B; tek satır gerekçe)
      onayı ayrıca soruldu.
    - **(f) Konuşan / gönderge kuralları (kullanıcı isteğiyle tek tek: "Yukarıdaki sorularımı tek tek sor").**
      - Kural 1 — kıssa içinde Tanrı'nın sözündeki birinci şahıs → Tanrı (örn. 20:12 'innî', 'ene'). Kullanıcı: "Evet".
      - Kural 2 — 'qul' altında Peygamber'in kendini kastettiği birinci şahıs → değil (örn. 6:14 'innî umirtu', 'ekûne'); aynı 'qul'
        altında Tanrı'yı gösteren kelime Tanrı (39:53 'ibâdî). Kullanıcı: "Evet".
      - Kural 3 — melek, peygamber, insan, cin, şeytan ve ahiret sahnesi konuşanlarının birinci şahsı → değil (örn. 37:164 'minnâ',
        14:22 'va'adtukum', 'li'; 2:30 meleklerin 'nahnu'). Kullanıcı: "Evet".
      - Kural 4 — dualarda kulların kendini anışı ('rabbenâ' ‑nâ, 'rabbî' ‑î, ‑nâ'lı fiiller) → değil (örn. 2:286 sonu); 'rabb'
        kelimesi K1'de Rab katmanından zaten çapa. Kullanıcı: "Evet".
      - Kural 5 — göndergenin Tanrı mı Tanrı dışı mı olduğu metinden, ◈A'dan, ◇'den karara bağlanamıyorsa → belirsiz (ayet 45c'ye göre
        K1'den çıkar); yalnız Tanrı / Tanrı dışı arasındaki kararsızlık belirsizdir (19:64 melek / Cebrâil tartışması → değil, Kural 3);
        ajan kesin olmadığı her durumda belirsizi seçer. Kullanıcı: "Evet".
      - Kural 6 — her kelime için karar (T / D / B), kural numarası (1-5) ve kaynağı belirtilmiş tek satır gerekçe (◈A, ◇, meal ya da
        Arapça). Kullanıcı: "Evet".
    - **(g) Ajan düzeni.**
      - Bölme — sûre sırasıyla ~12 parti (~190 ayet); parti sûre ortasında bölünmez, boyut sûre sınırına göre oynar; her partiyi ayrı
        işaretçi ajan yapar. Kullanıcı: "Evet".
      - Uyum örneklemi — ayrı, bağımsız ikinci ajan; birinci şahıslı 2.277 ayetten %15 (~340), `default_rng([20261206, 1])` ile betik
        seçer; ikinci ajan işaretçi kararlarını görmez; kelime düzeyinde T / D / B üzerinden Cohen κ. Kullanıcı: "Evet".
      - Eşik — κ ≥ 0,80 → tur geçerli; altında → Ek B koşulmaz, protokol kullanıcıya döner (anlaşmazlığın yoğunlaştığı kural gerekçe
        kayıtlarından gösterilir; kural düzeltilir, sapma yazılır, tur yeniden). Kullanıcı: "Evet".
      - Örneklemdeki anlaşmazlıklar — kullanıcı: "A" → belirsiz sayılır (ayet 45c'ye göre K1'den çıkar); örneklem dışında tek
        işaretçinin kararı geçerli.
    - **(h) Ajanın girdileri.**
      - İçerik — parti başına betikle hazırlanan girdi dosyası: ayet başına Arapça, meal (çalışma çevirisi), ◇ ve ◈A (mercek alanı),
        birinci şahıs kelime listesi (kelime no, Arapça biçim, morfoloji etiketi), önceki ve sonraki 3 ayetin Arapçası ve meali.
        Verilmez: ölçüm satırı (›), dikey tablo, çıpa ve esmâ alanları. Kullanıcı: "Evet".
      - Yalıtım — ajan ayrı klasörde yalnız kendi girdi dosyası ve protokol metniyle çalışır; depo, çalışma kopyası, ciktilar / bulgular /
        notlar açılmaz; yalnız kendi çıktı dosyası yazılır; uyum denetçisi dosya erişimlerini rapor ettirir, sızıntıda parti yeniden
        yapılır. Sınır (rapora yazılır): yalıtım talimat + denetimdir, fiziksel duvar değildir. Kullanıcı: "Evet".
    - 45'in yedi noktası tamam. Sırada: protokol metni (`notlar/PROTOKOL_1P_isaret.md`) + girdi hazırlama betiği → bağımsız denetim →
      kullanıcı onayıyla tur.
      - **Bölme düzeltmesi (girdi boyutu: ~190 ayetlik parti 400-600 KB, örneklem 1,2 MB) — kullanıcı: "A".** ~24 işaretçi partisi
        (~95 ayet; sûre bölünmez), uyum örneklemi (aynı %15, aynı tohum) 4 parçaya bölünür, her parçayı işaretçilerden ayrı bir
        ikinci ajan yapar. 45g'deki "~12 parti" ve "ayrı ikinci ajan" kararlarından iş bölümü SAPMASI; ölçüt, kurallar, eşik aynı.
    - **(i) Denetim 21 sonrası (tek tek soruldu).**
      - Soru 1 — adı verilmeyen anlatıcı sesi — kullanıcı: "A" → **Kural 0:** ayet dışından konuşan anlatıcı sesinin birinci şahsı
        (örn. 15:9 'nezzelnâ', 75:1 'uqsimu') → T; kıssa / alıntı içinde başka konuşan belirmedikçe ('qâle', 'qâlû', 'qul' yoksa) metnin
        kendi "ben / biz"i Tanrı'dır. Tefsirde Tanrı / melek tartışmalı olanlar (örn. 50:16 'nahnu akrabu') Kural 5 ile B olabilir.
      - Soru 2 — Kural 3 netleştirmesi — kullanıcı: "Evet" → "ahiret sahnesindeki TANRI DIŞI konuşanlar → D"; ahirette Tanrı'nın sözü
        Kural 1'e girer (kıssa / sahne içinde Tanrı'nın sözü → T; örn. 50:28 'ladayya', 'qaddamtu'; 23:108 'tukellimûn').
      - Soru 3 — morfoloji hatası ('ءَاتَىٰ' PERF 3MS kaynakta IMPF 1S; 7:190:2, 7:190:8, 9:75:6, 65:7:20) — kullanıcı: "A" → liste ve örneklem
        dizini aynen (2.277; 45g tohumu); bu bölütlerin 1S'i yok sayılır: 7:190 ve 65:7 girdiden düşer (gerçek birinci şahıs yok),
        9:75:6'da yalnız gerçek '‑nâ' kalır. Girdi 2.275 ayet / 4.877 kelime; örneklem 341 ayet (ham 342; 65:7 düştü).
      - Soru 4 — mercekteki ölçüm / esmâ / dikey cümleleri — kullanıcı: "A" → cümle düzeyinde süzgeç: 'ölçüm', esmâ, mühür, e_el / e_oto,
        dikey, 'z=', 'okuyucu kararı', '▸', '§4.3', 'ilahi' geçen cümleler atılır; '(ölçüm …)' parantezleri silinir (süzgeç ◇'nin 700
        karakter sınırından ÖNCE). Atılan cümle 20.692 (tekrarlı sayım; örneklem dosyaları dahil); süzgeç sonrası boş kalan mercek 2 ayet
        (merceksiz toplam 7).
      - Soru 5a — parti_03'ün bölünmesi — kullanıcı: "Evet" → büyük birleşme kuralı kaldırıldı (n + sûre > 95·1,25 ise parti kapanır).
        Sonuç 25 parti (Mâide / En'âm ayrıldı; yan etki olarak Meryem / Tâhâ da ayrıldı); en büyük girdi ~400 KB.
      - Soru 5b — ◈A'sız ayetlerde ◇ — kullanıcı: "Evet" → ◈A satırı yoksa ◇ kesilmez (süzgeç sonrası 37 ayet etkilenir); 700 sınırı
        yalnız ◈A'lı ayetlerde.
      - Denetim 22: TUR BAŞLAYABİLİR. Claude'un düzeltmeleri (karar değil): protokolde "25 parti", "341 ayet", "md. 45 (a–i)", bağlamın
        ayetin kendisini de içerdiği; Kural 0'daki "Kural 5'e gider" → 45i'deki "Kural 5 ile B olabilir"; süzgeçte sıra sayısı
        noktasında bölme ve ◈ satır işaretinin silinmesi giderildi (3:175 ◈A geri geldi). Kural 0'daki "mercekte 'konuşan 1P (adsız)'
        yazması tek başına belirsizlik sayılmaz" cümlesi Claude'un 45i'ye EKLEMESİDİR (kullanıcının "A" kararının amacına dayanır).

46. **Tanrısal 1P işaret turu — başlatma onayı (2026-12-06 10:06) — kullanıcı: "Evet".** 25 işaretçi ajan (`/home/claude/p1_tur/parti_01…25`)
    ve 4 uyum ajanı (`ornek_1…4`) aynı anda başlatılır; girdi betiği `betikler/p1_girdi.py` (son hâl f579b2b), protokol
    `notlar/PROTOKOL_1P_isaret.md`. Sonra: birleştirme, eksik kayıt kontrolü, erişim / sızıntı denetimi, κ.

47. **Tanrısal 1P işaret turu — SONUÇ (2026-12-06 ~10:10).** 25 işaretçi + 4 uyum ajanı bitti (çıktılar `tablolar/p1_tur/*.json`);
    birleştirme `betikler/p1_birlestir.py` → `tablolar/p1_isaret.json`, `ciktilar/p1_uyum.json`. Eksik / geçersiz kayıt 0.
    - İşaretçi kararları (4.877 kelime): T 2.154 · D 2.706 · B 17. Uyum örneklemi 762 kelime (341 ayet): **κ = 1,000** (po 1,000; pe 0,517);
      kural numarası 742 / 762'de aynı, gerekçe metni hiçbirinde birebir aynı değil. Eşik 0,80 → tur GEÇERLİ (45g).
    - **Sınır (rapora yazılır):** işaretçiler ve uyum ajanları aynı model ailesidir; κ = 1,000 bağımsız insan kodlayıcı uyumu değil, aynı
      protokolü uygulayan aynı modelin tutarlılığıdır. B'li zor vakaların hiçbiri örneklemde değildi (örneklemde zor vaka olarak
      yalnız 11:74, 10:92, 89:29, 51:50 vardı; hepsinde uyum). Yalıtım talimat + öz-bildirimdir: ajanların hepsi yalnız kendi
      klasörünü açtığını bildirdi; birkaçı aracın kendi uzun çıktısını kaydettiği tool-results dosyasını not etti (biri — parti_10 —
      onu okudu; içerik yalnız kendi girdisi). Uyum ajanları çalışırken işaretçi çıktılarının çoğu diskteydi; okuma izi yok, ama
      fiziksel engel de yoktu.
    - Ölçüm dışı ayet (≥1 B): 17 — 4:105, 6:153, 7:172, 9:74, 15:60, 18:80, 18:81, 18:103, 18:109, 26:221, 31:11, 42:51, 43:61, 43:78,
      50:16, 56:85, 79:32. Bunların dördü (4:105, 9:74, 42:51, 79:32) ajanların bulduğu YENİ morfoloji hataları (birinci şahıs
      etiketli ama birinci şahıs yok); denetim 22'nin "aynı türden başka hata yok" tespiti yalnız آتى lemmasına bakmıştı.
    - Tanrısal 1P çapa kelime (T, ölçüm dışı ayetler hariç): 2.149.
    - **Sahte çapa kontrolü (kullanıcı: "Evet", 10:13).** "T" işaretli 2.154 kelimenin birinci şahıs bölütü Arapça biçimden denetlendi
      (PRON: ‑nâ / ‑î / ‑nî / ‑tu …; IMPF 1P: n‑; IMPF 1S: hemzeli başlangıç). Biçimle doğrulanamayan 29 kelimenin hepsi gerçek 1S:
      'ileyye', 'aleyye', 'ledeyye', 'bi-yedeyye' (şeddeli yâ) ve vakıfta yâ'sı düşmüş 'ikâbi, va'îdi, nekîri, 'ibâdi …. IMPF 1S 62
      kelimenin hepsi gerçek 1S fiil (a'lemu, uqsimu, le-emleenne …). Sahte çapa YOK; bilinen morfoloji hataları (4:105, 9:74, 42:51,
      79:32 ve 45i'nin dördü) çapa kümesinde değil.

48. **Ek B (K1-K3) — tanımsız noktalar (2026-12-06).** Ön-kayıttan netleşen: K2'de aday 1037'nin 6 PASS tokeni (mâte 'mit-': 23:35, 23:82,
    37:16, 37:53, 50:3, 56:47) onarılmadığı için DIŞLANIR (§3). Edilgen fiil = morfolojide PASS etiketli fiil kelimesi (1.151; −6).
    - **(a) K1'deki Rab — kullanıcı: "A".** Dondurulmuş tanım: rabb lemmasının bütün tokenleri (975), Yûsuf'taki 'efendi' kullanımları
      dahil (42r-b sahte Rab taraması ayrı aday).
    - **(b) Duyarlılık kolları — kullanıcı: "A".** K1, K2, K3'ün her birinde üç kol: ana, mühür hariç (987 mühür tokeni), nakarat hariç.
    - **(c) Nakarat aralıkları — kullanıcı: "B".** Her katman kendi çapa kümesiyle: ardışık iki çapanın ikisi de aynı nakarat3 'tam'
      öbeğinin (aynı ya da farklı) geçişinin kelimeleri içindeyse aralık işaretlenir (43d, 43j, 43k-1, 43l kuralları); işaretli aralık
      sayısı ve kelime payı her katman için raporlanır.
    - **(d) Ölçüm dışı 17 ayette K2 / K3 çapaları — kullanıcı: "A".** Edilgen fiil ve ilâhî esmâ tokenleri bu ayetlerde de çapa olarak
      kalır (belirsizlik yalnız birinci şahsa uygulanır); ayetlerin kelimeleri kavram tokenlerinden ve havuzdan yine düşer.
    - **(e) Önceki kararların K1-K3'e aktarımı — kullanıcı: "Evet".** Ölçü / null 43b, 43i, 45d; 35 kavram × 2 yön, iki yönlü, P = 100.000;
      tohum [20261204, 2, K, k, y] (K1 = 1, K2 = 2, K3 = 3); Bonferroni 280 (eşik 0,000179; tanımsız testler paydayı küçültmez);
      'korunuyor' katmanın kendi ana koluna göre; vokatif her katmanda; süreç: yapay kip → bağımsız denetim → SHA dondurma →
      kullanıcı onayıyla tek koşu → koşu sonrası denetim.
    - **(f) Denetim 23 — sahte PASS (tek tek soruldu) — kullanıcı: "A".** Aday 1037 türünden 4 sahte PASS (etken fiil, edilgen etiketli:
      3:159:5 'linte', 17:35:4 'kiltum', 26:21:4 'xiftukum', 39:73:18 'tıbtum') da K2/K3 çapasından DIŞLANIR (§3'ten SAPMA; PASS çapa
      1.141). Üç 'zidnâ' (16:88, 17:97, 18:13) aynı hatayı taşır ama T1P olarak zaten çapa; etkisiz.
    - **(g) K3 mühür kolu — kullanıcı: "A".** Bütün mühür tokenleri katmanın çapasındaysa (K3) mühür kolu koşulur ama 'korunuyor'
      alanına 'ozdes' (bilgi taşımaz) yazılır.
    - **(h) Dışlanan kavram tokeni sayım önceliği — kullanıcı: "Evet".** Çapa → ölçüm dışı (çapa değilse) → köksüz (ikisi de değilse);
      her token tek hanede; yalnız raporlama.
    - **(i) Tokeni kalmayan testlerde 'anlamli' — kullanıcı: "Evet".** None (tanımsız); Ek A'daki False ile fark raporda not.
    - **(j) Ölçüm dışı ayet kelimelerinin mesafede yer tutması — kullanıcı: "Evet".** Akıştan silinmezler; mesafeler yeniden
      hesaplanmaz (43e ile aynı kural).

49. **Ek B (K1-K3) — DONDURMA ve tek koşu onayı (2026-12-06 10:36) — kullanıcı: "Evet".** Denetim 23 (düzeltme; 48f-j ile giderildi;
    küçük değişikliklerden sonra yeniden denetim yapılmadı — Ek A / denetim 19 emsali; koşu sonrası denetim bunları da kapsar).
    Dondurulan: `betikler/ek435_B.py` SHA-256 59dadc467f5693dd86b0b4dd503def0363b7f668204d33dd364eb2d70b86bfee; `notlar/ONKAYIT_435_ek.md` (bu madde yazılmadan önce) SHA-256 4fdd9e42bd05ce3c96ae1859b8590ed68a50c4ea8184ab4fbed8fe76df3b2271.
    Koşu: `cd calisma && python3 ek435_B.py --kos` (tek koşu; P = 100.000).
    - Koşu yapıldı (07:36:58Z – 07:48:00Z, 660 sn); sonuç `ONKAYIT_435_ek.md` §8.6. Denetim 24: KOŞU GEÇERLİ (yeniden üretim birebir); §8.6a düzeltmeleri.

50. **TAM_OKUMA_SONU_LISTESI — sırayla (2026-12-06; kullanıcı: "Sırayla gidelim").** A1 tamam (`notlar/ACILIS_OKUMA_SONRASI.md`).
    **K1 — esmâ kural adları** (`esma_el.py`'de 'onaya açık' notlu 90 karar). Onay e_el kararını DEĞİŞTİRMEZ; `esma_el.py` dondurulmuş
    testlerin girdisi olduğu için (SHA'sı H1-H4 ve ek çıktılarında kayıtlı) dosyadaki notlar değiştirilmez — onaylar bu maddede ve
    `tablolar/esma_kural_onay.json`'da tutulur.
    - **(a) "inne + lafız + kâne + haber" → ilâhî ('kâne' aracılı 'inne/enne' haberi; 33 token, çoğu sûre 4; örn. 4:1 'inna'llâhe kâne
      'aleykum raqîbâ') — kullanıcı: "A" → ONAYLANDI.**
    - **(b) "kefâ bi'llâhi X" temyizi → ilâhî (9 token; örn. 4:6 've kefâ bi'llâhi hasîbâ') — kullanıcı: "A" → ONAYLANDI.**
    - **(c) "ve kâna'llâhu X" lafzın haberi → ilâhî (42 token, 34'ü 'onaya açık'; 4:17 dahil; örn. 4:85 've kâna'llâhu 'alâ kulli şey'in
      muqîtâ') — kullanıcı: "A" → ONAYLANDI, kapalı listeye alındı (okumadaki "her geçişte sorulsun" uygulaması sona erdi).**
    - **(d) "vecede'llâhe X" mef'ûlü → ilâhî (4 token: 4:64, 4:110) — kullanıcı: "A" → ONAYLANDI (okumada blok 18'de onaylıydı).**
    - **(e) "lafzın sıfatı" → ilâhî (3:126:16-17, 'mine'llâhi'l-'azîzi'l-hakîm') — kullanıcı: "A" → ONAYLANDI.**
    - **(f) "lafzın haberi" → ilâhî (3:150:3, 'beli'llâhu mevlâkum') — kullanıcı: "A" → ONAYLANDI.**
    - **(g) "ni'me"nin övüleni → ilâhî (3:173:17, 've ni'me'l-vekîl', gönderge 'hasbuna'llâh'taki lafız) — kullanıcı: "A" → ONAYLANDI.**
    - **Düzeltme (Claude'un hatası):** 50a-d ve 50f'deki sorular 2026-12-04'te zaten karara bağlanmıştı (bu defterin md. 2, 5-8);
      `TAM_OKUMA_SONU_LISTESI.md` K1 tablosu güncellenmemişti ve Claude defteri okumadan sordu. Yeni cevaplar eskileriyle TUTARLIDIR:
      50c = md. 5 (ilâhî, kapalı liste); 50a / 50b / 50d = md. 6 / 7 / 8'in "ilâhî" değerini teyit eder — md. 6-8'deki **"ayrı sınıf"
      (alt sınıf etiketi) kararı aynen geçerli**, 50a-d onu kaldırmaz. md. 2 ('zamirin haberi' → tek ad 'lafzın haberi') de geçerli.
      50e-g, md. 4'ün "açık" bıraktığı üç ayet için YENİ karardır: kural adları ('lafzın sıfatı', 'lafzın haberi', ''ni'me'nin
      övüleni') onaylandı, değer 'ilahi'; md. 4'teki kullanıcı gözlemi ("esmanın varlık ile buluştuğu nokta") yorum katmanında kalır.
      K1'de gerçekten açık kalan: 've'llâhu X' kuralının morph CONJ 've' ile kullanımı (3:156, 3:189) ve 100:7 sınır vakası.
    - **(h) "ve'llâhu X" kuralı morph CONJ 've' ile (3:156:36, 3:189:9) — kullanıcı: "A".** Kural 've + lafız + esmâ haberi' yapısına bakar,
      've'nin morfoloji etiketine (REM / CONJ) bakmaz; iki karar 'ilahi' kalır.
    - **(i) 100:7 'şehîd' sınır vakası — kullanıcı: "A".** 'degil' kalır (gönderge insan; sözdizimsel paralellik gerekçesi onaylandı).
    K1 TAMAM.

51. **K2 — çıpa (2026-12-06; tek tek).** Kayıtlar toplu eşitleme evresinde işlenir; şimdilik bu defterde.
    - **(a) Teşbih içindeki süreç: 48:29, 57:20 (L4 adayı, mesel içinde) — kullanıcı: "C".** L4 kalır, 'teşbih' bayrağı eklenir; çıpa eşiği
      kararında (O6) teşbih içi L4'ler ayrı sayılır ve raporlanır.
    - **(b) 32:5 ↔ 70:4 tutarsızlığı — kullanıcı: "C".** İkisi de (ve 22:47 'yevmen 'inde rabbike ke-elfi sene') ayrı etiket 'gaybî ölçü'
      alır: çıpa merdivenine girmez ama sayılır ve raporlanır; 32:5'in eski 'L4 · olgu evet' ve 70:4'ün 'olgu değil' kayıtları bu
      etikete eşitlenir (toplu eşitleme evresinde).
    - **(c) 3:185 'kullu nefsin zâ'iqatu'l-mevt' — kullanıcı: "B".** L0, olgu = evet (ölüm olgu, yalnız adlandırılmış). Aynı ifadenin
      öteki iki geçişinde (21:35, 29:57) çıpa kaydı yok (eski okuma düzeni); toplu eşitlemede aynı kademe (L0) önerilir — ayrıca sorulacak.
    - **(c') 21:35 ve 29:57 — kullanıcı: "İlk soru evet".** Toplu eşitlemede L0 yazılır (3:185 ile aynı).
    - **(d) 4:28 've xuliqa'l-insânu da'îfâ' — kullanıcı: "ikinci b".** L1 (adlandırma + nitelik), olgu = evet (eski kayıt L0, onaya açıktı).
    - **(e) 56:4 / 89:21 / 99:1 ayrışması ('izâ + edilgen + el-ard + mastar', kıyamet sahnesinde yerin sarsılması) — kullanıcı: "C".**
      Üçü de ayrı etiket 'gaybî sahne olgusu' alır: doğa olgusu adlanıyor ama gelecek sahnede; çıpa merdivenine girmez, sayılır ve
      raporlanır (51b 'gaybî ölçü' ile aynı mantık). 56:4 'L1 · olgu evet', 89:21 'olgu değil', 99:1 'L1' kayıtları toplu eşitlemede
      bu etikete eşitlenir. Kıyamet/âhiret sahnelerindeki öteki doğa anmaları için genel kural olarak eşitleme evresinde taranır.
    - K2 TAMAM (2026-12-06).

52. **K3 — mercek, gloss, okuma (2026-12-06; tek tek).**
    - **(a) ◈K tetik فلك (S2) — kullanıcı: "B".** S2 ön-kayda yazıldı (`notlar/ONKAYIT_mercekler.md` §8 S2): yalnız felek lemması
      tetikler; yazılmış satırlar değişmez; sayım/analiz evresinde fulk kaynaklı ◈K tetikleri dışlanır (2:164, 7:64, 36:41, 37:140,
      40:80, 43:12, 45:12).
    - **(b) مأي gloss 'ne zaman' → 'yüz (sayı)' — kullanıcı: "C".** Kökün 10 tokeninin hepsi lemma mi'e (yüz). `kok_turkce.json`'da
      düzeltildi; eski değer `kok_gloss_duzeltme.json`'da (987 turu ile aynı düzen). Okuma metnindeki eski gloss satırları tarihî kayıt,
      değişmez. Dosya hiçbir donmuş testin girdisi değil. Ayrıca toplu gloss taraması O kümesine eklendi (O9).
    - **(c) gloss_gecis harekesiz iskelet çakışması — kullanıcı: "A".** Araç onarımı (O10): yeni gloss alanı yalnız morph.txt'te o kökü
      taşıyan token konumlarına yazılır; eski alan korunur; türkçe denetimi aynı token ölçütüne geçer. Bilinen vakalar (Hâmân 28:6/28:8,
      رين 83 geçişi, 71:23 ودد/سوع, لهم 24 alan / 27 anma) onarımın sınama kümesidir; onarım bunların hepsini ayıklamadan kabul edilmez.
    - **(d) 6:165 söz sınırı — kullanıcı: "A".** Söz dışı, kesinleşti (2026-11-24 'okuma sonunda değerlendirilir' kaydı kapandı).
      Gerekçe: 'rabbeke' (2MS) muhatap kayması — 'qul' sözü 6:164 sonunda kapanır; baştaki 've' morph CONJ. Kayıt değişmez.
    - **(e) A1'de mecrur ilgi zamiri — kullanıcı: "C".** A1 değişmez (okuma kuralı ve donmuş satırlar korunur). Ayrı alan 'mecrur ilgi
      aktörü' açılır: ARIZA 'aktör / ad' notlarından ve morfolojiden (P + REL + ilgi cümlesi fiili; izafetle mecrur 'X-u'llezîne') toplu
      türetilir (O11). Aktör sayımlarında iki sürüm raporlanır: yalnız A1 ve A1 + mecrur ilgi aktörü.
    - **(f) A4 'sûre kapanışı' etiketi — kullanıcı: "B".** Etiket gerekmez: 'sûre sonu' konumdan türetilen alan. A4 satırları değişmez;
      A4 sayımlarında 'sûre kapanışı' ve serbest metin karşılıkları (ör. 36:83, 114:6) yok sayılır (çift sayım önlenir); 'bölüm kapanışı'
      sayılır. Tarama (2026-12-06): 114 son ayetin 15'inde etiket aynen, kalanında serbest metin ya da yok.
    - **(g) Yakın okuma incelemeleri 4:34 ضرب / 4:36 dizi — kullanıcı: "B".** Aynı kurallarla tam korpusta yeniden koşuldu (`*_tam.py`
      → `cikti_tam.txt`); eski çıktılar korundu. ضرب: 58 geçiş / 54 ayet, sınıf sayıları aynı (A 31 · B 6 · C 6 · D 6 · E 1 · F 1 · G 1 ·
      H 6). Dizi: okunmamış satır 8:41 olarak açıldı, 9 ayet aynı. Sayım dışı; bulgu iddiası yok (ölçüt sonradan konmuş sınıflama).
    - **(h) 4:171 'elqâ' — لقي karşılığı — kullanıcı: "A".** 'karşılaşma, kavuşma; atma' → '…; bırakma, iletme (ilkâ)' (73:5 'sennulqî
      'aleyke qavlen', 50:37 'elqa's-sem'a' emsali); eski değer `kok_gloss_duzeltme.json`'da. Meal ('bıraktığı') değişmez.
    - **(i) 4:171 've kelimetuhû' REM / CONJ — kullanıcı: "A"** (önce "B" yazıp kesti, "A" ile düzeltti). Morph farkı sayılır, O7'ye
      eklendi (CONJ okunur; 've rûhun' CONJ ile tutarlı, klasik i'râb 'rasûl'e atıf). Okuma satırı ve meal değişmez; 've' türüne dayanan
      sayımlar onarım sonrası etiketle.
    - **(j) زبر karşılığı — kullanıcı: "A".** 'yazılı parça, Zebûr' → 'parça, kütle (zuber); yazılı parça, sayfalar (zubur); Zebûr'
      (18:96 'zubera'l-hadîd' kapsanmıyordu; 11 geçiş: zubur 7, zebûr 3, zuber 1). Eski değer `kok_gloss_duzeltme.json`'da.
    - **(k) 'zebûr' özel ad / cins isim — kullanıcı: "C".** Belirsiz: nekre geçişler (4:163, 17:55 'zebûran') özel ad sayımlarında iki
      yönde sayılır (duyarlılık); 21:105 'ez-zebûr' özel ad. Morph (PN ×3) ve meal değişmez.
    - **(l) 'esbât' — kullanıcı: "A".** سبط karşılığı 'sıbt, torun' → 'sıbt, torun; oymak, soy kolu (esbât)' (7:160 'isnetey 'aşrate
      esbâtan'); eski değer `kok_gloss_duzeltme.json`'da. Mealler değişmez (2:136, 2:140, 3:84, 4:163 'torunlar' dar ama yanlış değil).
    - **(m) 3:55 'mutevaffîke' — kullanıcı: "B".** وفي karşılığına 'tam alma (teveffî — ölümde ve uykuda)' eklendi (6:60, 39:42 uyku
      emsali); eski değer `kok_gloss_duzeltme.json`'da. Mealler değişmez; teveffî (V. bab, 25 token) geçişlerinde meal birliği E4'te,
      bütün geçişler birlikte görülerek karara bağlanır. Tefsir tartışması bu kararın konusu değil.
    - K3 8 (4:171 / zebûr / esbât / mutevaffîke) TAMAM.
    - **(n) İkil etiketlerinin mealde çoğul verilmesi — kullanıcı: "B".** E4'te taranır: ikil etiketli 527 fiil / zamir tokeni (3D 195,
      2D 182, 3MD 111, 3FD 22, 2MD 16, 2FD 1); ikilliğin mealde kaybolup göndergeyi belirsizleştirdiği yerler listelenip düzeltilir.
      Ölçüm morfolojiden alındığı için ölçüme etkisi yok.
    - K3 TAMAM (2026-12-06).

53. **K4 — depo ve dosya (2026-12-06; tek tek).**
    - **(a) oturum_* yardımcı betikleri — kullanıcı: "A".** Onaylandı, yerinde kalır. Salt-okur, ölçüm / kayıt üretmez → araç dondurma
      kuralını ihlal etmedi (2026-10-12 'onaya açık' kaydı kapandı). Belge: `betikler/README_OTURUM_YARDIMCI.md` (S2 notu dahil:
      `oturum_tetik.py` فلك'i kısıtsız tarar, betik değiştirilmedi; yeniden kullanımda S2 uygulanır).
    - **(b) `okuma_metni.json` bölünmesi — kullanıcı: "A".** Tek dosya kalır (kalıcı). 41 MB; 1.201 betik ve 1P girdi zinciri (`p1_girdi.py`)
      adıyla okur. Koruma: `betikler/boyut_denetim.py` (40 MB üstünü listeler, 50 MB'ı aşan varsa çıkış 1; commit öncesi koşulur).
      Toplu eşitleme evresinde dosya tek seferde yazılıp commit edilir (geçmiş şişmesini azaltmak için).
    - **(c) GitHub'da elle silinecekler — kullanıcı: "A".** `git rm` ile silindi: iki 1 baytlık bozuk adlı 'betikler/onarım' kopyası ve
      ASCII eşiyle aynı hash'li Arapça adlı `dikey_kisi` kopyası. Kök `esma_kayit.json` / `kok_turkce.json` zaten yoktu.
      `SILINECEKLER.txt` TAMAMLANDI notuyla kapandı. Veri kaybı yok (boş ya da birebir kopya; geçmişte duruyor).
    - **(d) Kontrol korpusu — kullanıcı: "B".** Kurulur, T testlerinden SONRA, kendi ön-kaydıyla ayrı aşama. T sonuçları açıkça
      'Kur'an içi' etiketlenir. Herhangi bir 'Kur'an'a özgü' iddiadan önce kontrol korpusu aşaması tamamlanmış olmalı (şart).
      Bilinen engeller: morfoloji etiket uyumu (otomatik etiketleme ayrı hata kaynağı), kaynak erişimi (GitHub ya da kullanıcı eki).
    - K4 TAMAM (2026-12-06).

54. **O — ölçüm ve araç onarımları (2026-12-06; sırayla).**
    - **(0) O4 kapsamı — kullanıcı: "B" (taransın).** Tarama: Ek A/B/C yalnız 35 kavramlık gradyanı kapsıyordu; kalan düz null
      Allah-mesafesi ölçümleri: bulgu_allah_ekseni_dikey, bulgu_muzzemmil_73, aday 268 / 415 / 417 (allah_gradyan, karsi_kutup v2,
      hudud_ekseni, kevser_koridoru, dikey 'Allah med' ham alanları kapsam dışı — gerekçe çıktıda).
    - **(a) Kalanların yeniden ölçümü — kullanıcı: "A".** Konum-eşli null (dikey_oku.anlamlilik_konum_esli, 20 dilim, 2000 deneme,
      seed 0), KEŞİF / BULAŞMALI, ön-kayıt yok. `betikler/o4_kalan_konum_esli.py` → `ciktilar/o4_kalan_konum_esli.json`; sonuçlar eski
      dosyaların yanına yeni alan olarak (eski etiketler korundu). Özet: allah_ekseni_dikey — hudûd yakın, tekzîb / insân / tuğyân uzak
      duruyor; nâs, namaz, kizb, beşer anlamsız ('nâs yakın' ayağı desteklenmiyor). Müzzemmil 73:1-19 lafız yokluğu düştü (p .0137 →
      .19). Aday 415 iki yön duruyor; 417 anlamsız (artefakt notu doğrulandı); 268 hapaks kümesi uzak (25 vs 17). O4 TAMAM.
    - **(b) O1 esmâ tespiti — kullanıcı: "B".** Bağlam düzeltmesi e_el ile tamam (md. 17–18, 27). 'Esmâ katmanı eksen-nötr' iddiasının
      kaynağı bulunamadı; yerine keşif ölçümü (`betikler/o1_esma_eksen.py` → `ciktilar/o1_esma_eksen.json`, konum-eşli): eski lemma
      kümesi 2203 token medyan 7 vs null 10 YAKIN; e_el ilâhî 1063 → 3 vs 9 YAKIN; e_el değil 1140 → 11 vs 11 nötr (p .79).
      Döngüsellik uyarısı kayıtlı. Aday 119 KAPANDI. O1 TAMAM.
    - **(c) O2 sahte Rab — kullanıcı: "C".** `betikler/o2_rab_gonderge.py` → `tablolar/rab_gonderge.json` (975 token; gönderge allah /
      efendi 3 / sahte_rab 4 / iddia 1 / tartışmalı 2). Örneklem denetimi: kalan 965'ten 100 token (seed 20261206) okundu, Allah dışı 0
      (`ciktilar/o2_rab_orneklem.txt`; %95 üst sınır ≈ %3) → ajan turu tetiklenmedi. Dondurulmuş r tanımı değişmez; duyarlılık kolu:
      Allah dışı 8 hariç, tartışmalı 2 iki yönde. Aday 181/206/211 notlandı: yalnız Yûsuf (A/R 2,32 → 3,38 / 2,93) ve Tevbe (R 3 → 2)
      etkilendi. 'rabâ'ib' rabb lemması değil (42r-a). O2 TAMAM.
    - **(d) O3 yıldız formülü — kullanıcı: "A".** Donar, tarihî alan. Kural: yıldız hiçbir teste / bulguya kanıt olarak girmez; yıldıza
      dayanan seçim yanlılık olarak raporlanır. Kusurlar ve vakalar (aday 129, 583, 1001; mercek bağımlılığı): `notlar/YILDIZ_TARIHI.md`.
      O3 TAMAM.
    - **(e) O5/1 `esit` eşik türleri ve 0,85 eşiği — kullanıcı: "A".** `betikler/o5_esit2_tur.py` → `tablolar/esit2_tur.json` (esit2
      değişmedi; 951 çift: tam 769 · yakın 42 · benzer 140). Türler: tam / tam_hsz / bas_baglac / sira / ek_farki / tek_ikame /
      ekleme_cikarma / coklu. Benzer kademesinden 50 çift okundu: yanlış pozitif 0 (%95 üst sınır ≈ %6) → 0,85 eşiği geçerli.
      'Kalıp yankısı' (konuşmacılar arası) otomatik tür değil; 'coklu' / 'tek_ikame' içinde kalır, elle ayrılır.
    - **(f) O5/2 `adsiz2` envanteri — kullanıcı: "B".** `betikler/o5_adsiz3.py` → `tablolar/adsiz3.json` (adsiz2 değişmedi).
      adsiz3 = adsiz2'nin yedi etiketi (214 token) + akrabalık 182 (umm, eb, ibn, ah, uht, bint, zevc; izafetle — sonraki PN ya da zamir eki;
      künye 'îsâ'bnu meryem' ve bedel 'ahâhum hûden' alınmaz; 'em' edatıyla karışma POS ile engellendi). adsiz3_mevsul (ayrı alan;
      mecrur olmayan ilgi zamiri + fiil): tekil 287 · ikil 2 · çoğul 784 (956 ayet); mecrur olanlar O11'e. Sınama: adsiz2 tümü korundu;
      28:7, 28:10, 28:13 (umm Mûsâ), 28:18 (elleziʾstensarahû) yakalandı. Aday 905'in iki kör noktası kapandı.
    - **(g) O5/3 lemma katmanı (kök, lemma) Türkçe karşılığı — kullanıcı: "A".** O9 ile birleştirildi: toplu gloss taramasının birimi
      (kök, lemma) — 4.635 çift (tek lemmalı 724 kök doğrudan kopyalanır; çok lemmalı 927 kök / 3.911 lemma frekans sırasıyla); yeni
      tablo `kok_lemma_turkce.json`, `kok_turkce.json` değişmez; aday 906 vakaları sınama kümesi. İş O9 sırasında yapılır.
    - **(h) O5/4 `varlik_katalog` zaman alanı — kullanıcı: "A".** `betikler/o5_varlik_katalog2.py` → `tablolar/varlik_katalog2.json` (197 varlık;
      eskiler değişmedi). Uygulanan: NFC arama; KATALOG'da 5 anahtar (قدر, أمن, أرض, أمر, يأجوج|مأجوج) + Eyyûb NFC → 6 eksik varlık geldi;
      zaman_of kümeleri (4 hamze, 14 kök-olmayan anahtar → PN / lemma); kok_adlar'ın yeni biçimine uyarlama. varlik_katalog.py dışından
      gelen 103 kayıt aynen kopyalandı, 34'ünün eski zaman profili 'zaman_v1_onarilmadi' adıyla ayrıldı (anahtarı bilinmiyor).
      **Sınıflayıcı denetimi KALDI:** 50 ayetin 20'si yanlış (%40) — kıssa içi diyalog şimdi / gelecek, âhiret sahnesi geçmiş, çok anlamlı
      جنن / رسل. Sonuç: zaman alanı kanıt olarak kullanılmaz (yıldız kuralı); katalogun öteki alanları geçerli.
    - **(i) O5/5 nakarat öncesi sayılı adaylar — kullanıcı: "A".** `betikler/o5_nakarat_adaylar.py` (cwd calisma) →
      `ciktilar/o5_nakarat_adaylar.json`; adaylara yeni alan. 700 doğrulandı (26:8 tipinde e_el ilâhî 0); 739 aynı (34 ayet, 6 küme);
      771 e_el mührüyle 11 ayet, üç biçim (+رَحْمٰن); 779 sûre 26: esmâ 21 (ham 51), esit2 61 (eski 44), mühür 11; 781 sûre 27: nakarat3 0,
      esit2 12, mühür 7. Yıldız sayıları kanıt değil. O5 TAMAM.
    - **(j) O6 çıpa tarayıcısı — kullanıcı: "A".** Toplam (89 sûrenin `_cipa_tablosu_N`'si): tarayıcı v4 298 aday, 2 doğru (kesinlik %0,7),
      anma 2/3 → tarayıcı emekli, çıktıları tarihî. Çıpanın tek kaynağı el kayıtları. Kapsam boşluğu: sûre 1 ve 9–32 (25 sûre) çıpa kaydı
      yok — çıpa sayımları '89 sûre' diye raporlanır. Özet: `ciktilar/o6_cipa_ozet.json`. O6 TAMAM.
    - **(k) O7 morfoloji / ölçüm farkları — kullanıcı: "A".** İki katman: (1) `betikler/o7_morph_duzeltme.py` → `tablolar/morph_duzeltme.json`,
      26 token: sahte PASS 13 (ecvef kısa biçimleri: linte, kiltum, xiftu, tibtum, zidnâ ×3, mitnâ/mittum ×6), sahte 1S 8 ('âtâ' ×4, erâke,
      ağnâ, ersâ, 42:51 boş segment), lâ NEG→PRO 3 (3:176, 3:180, 3:188), 3:164 muhaffefe in, 4:171 REM→CONJ. morph.txt değişmez; donmuş
      testler okumaz. (2) `notlar/OLCUM_FARKLARI.md`: 10 tanım notu (NEG/PRO taraması 114 + 30 doğrulanmamış; em/keyfe; م kırılma; harekesiz
      etken/edilgen; söz içi emir; mecrur PN aktör; nakarat3↔harekesiz; bağ alanı; 've'llâhu X'; esma 'degil' mühür — çözüldü). O7 TAMAM.
    - **(l) O8 kardeş proje — kullanıcı: "A".** Devredildi: `notlar/DEVIR_KARDES_PROJE_O8.md` (kirli 6 alan, temiz karşılıklar harf3 / isaret,
      dis_sinav / genelleme 'kirli alanla koşuldu — geçersiz', yeniden koşum kâri mp3'leri ister). Bu depoda kural: 6 alan kullanılmaz.
      O8 TAMAM.
    - **(m) O9 toplu gloss + lemma katmanı — kullanıcı: "B ana sonra a ya gerek var mı bakalım".** `betikler/o9_kok_lemma_turkce.py` →
      `tablolar/kok_lemma_turkce.json` (4.635 çift; kok_turkce değişmedi): kavram tablosundan 2.185 lemma (29.962 token), el karşılığı 158 sık
      lemma (10.489 token; `tablolar/girdi/o9_lemma_el_karsilik.txt`, Claude), tek lemmalı kök 724 (4.542 token), kök mirası 1.568 lemma
      (5.276 token, %10,5; 'lemma_karsiligi_yok'). Kök düzeyi tarama (`ciktilar/o9_gloss_tarama.json`): 380 kökte kok_turkce ↔ kok_adlar
      kelime ortaklığı yok; çoğu eşanlamlı yazım, ilk 60'ta ≈ 6 gerçek eksik. (a) ajan turu kararı kullanıcıda.
    - **(n) O9 (a) ajan turu — kullanıcı: "A".** 24 parti (1.568 miras lemma + 380 şüpheli kök), 4 uyum partisi (3, 9, 20, 21; ikinci bağımsız
      ajan). Talimat ve ham çıktılar `tablolar/o9_tur/`; girdi betiği `betikler/o9_tur_girdi.py`, birleştirme `betikler/o9_tur_birlestir.py`.
      Sonuç: kok_lemma_turkce'de 1.568 lemma 'ajan_o9' (emin değil 54; eski miras karşılığı 'kok_karsiligi' alanında). Kök: 380'in 82'sinde
      eksik anlam önerisi → `tablolar/o9_kok_eksik_oneri.json` (kok_turkce'ye UYGULANMADI). Uyum (`ciktilar/o9_uyum.json`): kök 'eksik'
      kararı n=57, uyum 0,965, κ = 0,916; lemma karşılığı n=273, ortak içerik kelimesi %97,1, Jaccard ort. 0,705. Claude örneklemi: 40 ajan
      karşılığı okundu, yanlış yok. Yalıtım notu: ornek_1 ajanı /tmp'deki ortak çalışma klasöründe ornek_4'ün betiğinin ilk satırlarını
      gördüğünü bildirdi (farklı partiler — parti_03 / parti_21; kendi referansı değil; kullanmadığını söyledi); öz-bildirim. Aynı model ailesi.
    - **(o) 82 kök önerisi — kullanıcı: "B".** Claude 82 öneriyi okudu; 81'i aynen, أني düzeltilerek ('kaynar' tek başına eksikti: آنِيَة lemması
      76:15'te 'kaplar', 88:5'te 'kaynar' — ikisi de yazıldı) kok_turkce'ye eklendi (yeni = 'eski; öneri'); eski değerler ve ajan gerekçeleri
      `kok_gloss_duzeltme.json`'da. O9 TAMAM.
    - **(p) O10 gloss_gecis token tabanlı onarım (karar 52c).** `betikler/o10_gloss2.py` → `tablolar/gloss2.json` (6.214 ayet, 50.268 kökl
      kelime; karşılık kok_lemma_turkce'den, yalnız o kökü taşıyan token konumuna). Okuma metni değişmedi. Sınama geçti: Hâmân (28:6, 28:8),
      'lahum', 28:81 fâsıla, 71:23 put adları; okuma metnindeki bütün 'kökler' listeleri gloss2'de var. Okuma metninde kalan iskelet çakışması
      anmaları (`ciktilar/o10_gloss_tarama.json`): لهم 51 (olcum + mercek, 'ilham' — yamasız kalanlar), همن 3, fâsıla parçaları 5 (yamalı);
      bunlar tarihî metin, sayımda gloss2 esas. O10 TAMAM.
    - **(q) O11 mecrur ilgi aktörü (karar 52e).** `betikler/o11_mecrur_ilgi.py` → `tablolar/mecrur_ilgi_aktoru.json`: 248 token / 229 ayet
      (harfcer: tekil 23, çoğul 154; izafet (yaklaşık): tekil 26, çoğul 45). Sınama: 3:15, 2:257 geçti. İzafet örneklemi 15'te 2 gönderge
      insan değil (vaat edilen şey; ~%13). A1 değişmedi; aktör sayımları iki sürümle. O11 TAMAM. **O bölümü TAMAM (O1–O11).**

55. **E — toplu eşitlemeler (2026-12-06; sırayla).** Yöntem (53b): okuma_metni.json doğrudan, tek yazımla; her madde betik + günlük;
    eski metin git geçmişinde.
    - **(a) E1 ث → 's' — kullanıcı: "C".** Yalnız 'thumme' / 'thumma' → 'summe' / 'summa' (282 anma; `betikler/e1_thumme.py`,
      `ciktilar/e1_gunluk.json`). Öteki 'th' biçimleri (themûd, methel, unthâ …) değişmedi: t+h birleşimleriyle (câ'ethum, feth) ayırt
      etmek elle doğrulama ister. Kural: arama / sayımda ث için 'th' ile 's' eşdeğer.
    - **(b) E1/2 öbür harfler — kullanıcı: "A".** `betikler/e1_translit.py`: ◇ satırı Arapça ayetle kelime sayısınca eşit ayetlerde 7.448
      kelime çifti (iskelet benzerliği ≥ 0,6 ile hizalama doğrulanarak). Test (`ciktilar/e1_translit_test.json`; tek harfli kelimeler):
      خ x 95 / h 68 · ث s 96 / th 11 · ذ z 384 / d 10 / dh 2 · ض d 104 / z 4 · ص s 142 · ط t 110 · ظ z 63 · ح h 297 · ع ' 420 / yok 463.
      Çoğunluk kuralı: خ→x, ث→s, ذ→z. Eşitleme AYET BAZLI (genel değiştirme güvensiz: 'hâviya' 101:9 هاوية ↔ 69:7 خاوية): sözlük
      54 (kayıt, sapan yazım) çifti + aynı Arapça biçimi taşıyan ayetlere yayılım → 81 ayet, 198 değişim (`ciktilar/e1_translit_gunluk.json`).
      ض→d kuralı hizalama gürültüsü yüzünden uygulanmadı; ع (kesme işareti) uygulanmadı (hemze / ekleme belirsiz); noktalı harf yok.
      Kapsam sınırı: kelime sayısı eşit olmayan ◇ satırlı ayetlerde (yaklaşık 2.600) yayılım dışında düzeltme yok. E1 TAMAM.
    - **(c) E2 meal karşılık çakışmaları — kullanıcı: "A" (ajan turu).** `betikler/e2_tur_girdi.py` → 249 öğe (karar_meal.py 'çakışma — tam
      okuma sonu' kayıtları 242 + sûre 3-4 listesi 7), 10 parti + 2 uyum partisi; talimat ve ham çıktılar `tablolar/e2_tur/`.
      Kararlar (`tablolar/e2_meal_kararlari.json`): meşru 169 · birleştir 78 · ayır 2. Uyum (n=49): %91,8, κ = 0,827.
      Meal değişiklikleri `betikler/e2_tur_birlestir.py --uygula`: 99 uygulandı (eski parça mealde tek kez geçmeli; yinelenen 69 ayıklandı;
      örtüşmede en uzun parça; emin değil 4 dışarıda). Claude incelemesiyle 3 öneri çıkarıldı (2:200 'âhirette → ahirette' yazım düzenine
      aykırı; 5:93 'salih ameller işle-' → 'iyi işler yap-' anlam kaydırıyor). Başlıca birleştirmeler: inan- → iman et-, vahyolun- →
      vahyedil-, düşün- (tezekkür) → öğüt al-, tanık → şahit, alıkoy- / yasakla- (nehy) → men et-, süslen- → süslü gösteril-,
      yol göster- (hidâyet) → doğru yola ilet-. Günlük: `ciktilar/e2_gunluk.json`. E2 TAMAM.
    - **(d) E3 kök karşılıkları — kullanıcı: "A".** O9 sonrası kalan 4 kök: جبت (değer yükü kaldırıldı), شجر (+ 'anlaşmazlık çıkması'), أدي
      (karşılığa karışmış token sayısı çıkarıldı), كلل (+ 'kelâle'). Eski değerler kok_gloss_duzeltme'de. ظلل, زبر, بغي, خيل O9 / 52j'de;
      أول, سحر, خصص ve 'ötekiler' O9'un sistematik taramasında (380 kök) ele alındı. E3 TAMAM.
    - **(e) E4 meal düzeltmeleri — kullanıcı: "B" (ayıkla, sayıyı göster), sonra "B" (yalnız 'bir lemma, iki karşılık' 157 madde ajan turuna;
      166 tersine grup 'Türkçe ayrım gerektirmez' diye kapandı — lemma katmanı ayrımı taşıyor).** Ayıklama: `ciktilar/e4_ayiklama.json`
      (2.114 'tam okuma sonu' satırı; 364 'meal karşılık farkı kararları' E2'de çözülmüştü). Tur: 8 parti + 2 uyum (`tablolar/e4_tur/`).
      Kararlar: meşru 138 · birleştir 16 · ayır 3. **Uyum zayıf: n=40, %67,5, κ = 0,188.** Neden (Claude hatası): ayıklamada madde metni
      'tam okuma sonu' çevresinde 160 karakterle kesildi; 157 maddenin 128'inde ayet numarası yok, ajanlar çakışmanın ne olduğunu
      göremedi. Bu yüzden yalnız E2'de kurulmuş birleştirmeye (inan- → iman et-) uyan 7 değişiklik uygulandı (4:51 ×2, 4:55, 4:60, 4:71,
      4:76, 4:94); öteki 11 öneri çıkarıldı (4:56 'yaslayacağız' yanlış Türkçe; 4:101 anlam kaydırıyor; büyük harf / üslup). Kesik 128
      madde fiilen incelenmedi sayılır.
    - **(f) E4 kesik 128 madde, tam bağlamla yeniden tur — kullanıcı: "A".** `betikler/e4b_tur_girdi.py` (kaynak ARIZA satırından madde
      çevresi ±700 karakter + anılan ayetlerin meali; talimata E2 birleştirmeleri ve 'yazım / büyük harf / üslup önerme' kuralı eklendi),
      7 parti + 2 uyum (`tablolar/e4b_tur/`). Kararlar: meşru 115 · birleştir 10 · ayır 3. Uyum n=38: %97,4, κ = 0,655 (ayrım az olduğundan
      κ düşük görünüyor; tek fark 1 ayır→meşru). Claude 10 öneriyi okudu, hepsi kabul: 4:92 'sadaka olarak bırak-', 4:73 'ulaş-', 4:71
      'ihtiyat tedbiri', 4:84 'Mü'minler', 14:4 'elçi', E2 uyumlu inan- → iman et- (4:57, 4:65, 24:2, 2:256), tanık → şahit (24:2).
      Ajan notları (madde dışı): E2 birleştirmeleri yalnız ajanların gördüğü ayetlere uygulanmış — 4:122, 4:135, 4:159, 4:166, 48:28 vb.
      kalan 'inan-' / 'tanık' biçimleri; 'ecr' ecir / ödül; 'yüz çevir-' sadd / i'râd. E4'ün 157 maddesi TAMAM.
    - **(g) E2 / E4 birleştirmelerinin korpus geneline yayılımı — kullanıcı: "A" (lemma denetimli).** `betikler/e4c_yayilim.py`, çekim
      tablosu `tablolar/girdi/e4c_cekim.json` (Claude, elle: inan 88 biçim, tanık 19, alıkoy 27, vahyolun 3). Koşul: kayıtta ilgili lemma
      (أمن IV / mu'min sayısı ≥ biçim; شهد ≥ biçim; نهي var ve صدد yok; وحي var). Uygulanan: inan- → iman et- 308, tanık → şahit 42,
      (nehy) alıkoy- → men et- 8, vahyolun- → vahyedil- 5 — 313 kayıt. Atlanan (lemma koşulu tutmadı): inan 35, alıkoy 45 (sadd ayetleri
      — E2 sadd için birleştirme kararı vermedi). Kuru çalıştırma örneklemi (38 kayıt) Claude okudu, çekim hatası yok. Günlük
      `ciktilar/e4c_gunluk.json`. Kalan E2 birleştirmeleri (tezekkür, hidâyet, süslen-) yayılımda değil — ayrı karar.
    - **(h) teveffî meal birliği (52m notu) — kullanıcı: "A".** Bağlamsal üçlü kalır: fail Allah → 'vefat ettir-', melekler (ve 39:42
      Allah 'canları alır') → 'canını al-', edilgen → 'öl-'. Meal değişmedi. Not: 6:60 ve 39:42'de fiil uyku için de kullanılıyor
      (kök karşılığı 52m'de 'tam alma (ölümde ve uykuda)'). Tefsir tartışması bu kararın konusu değil.
    - **(i) tevellev şahsı — kullanıcı: "B".** 14 yer ('in / fe-in / ve-in tevellev'; morph 3MP 11, 2MP 3) `tablolar/belirsiz_sahis_tevellev.json`'da
      'belirsiz şahıs'; şahıs / hitap sayımlarında iki yönde. Meal değişmedi (bugün hepsi morfolojiye uyuyor). Örnek gerilim: 3:32 ve
      24:54 aynı yapı ('qul atî'û … fe-in tevellev'), morph biri 3MP biri 2MP.
    - **(j) R2 vasıl yazımı ('min' / 'inne', 8 Kasım'da 3:32 ile sona bırakılmıştı) — kullanıcı: "A".** Tek biçim 'e': mina' → mine',
      inna' → inne' (fe-inna' dahil), 'llâha → 'llâhe (`betikler/e4d_r2_wasl.py`, `ciktilar/e4d_gunluk.json`). Yalnız transliterasyon.
    - **(k) E4 ikil taraması (md. 52n) — kullanıcı: "B" (Claude okur), liste sonrası "A".** Mealinde ikil işareti olmayan 61 ayet okundu.
      37 ayette ikillik en küçük değişiklikle geri getirildi ('onlar' → 'ikisi', 'siz' → 'ikiniz'; `betikler/e4e_ikil.py`,
      eski/yeni `tablolar/e4e_ikil_kararlari.json`). Anlamı etkileyenler: 5:75 (İkisi de yemek yerdi), 7:189-190 (şirk ikil özneye),
      20:123 ('Hepiniz' → 'İkiniz' inin; Arapça ikil), 20:49, 55:35 (sûrenin ikil hitabıyla uyum), 18:64-77 (Mûsâ ve kul; genç
      anlatıdan çıkıyor), 4:35 (iki hakem mi eşler mi — ikil iki okumayı açık tutar). Dokunulmayan 22 ayet: ikiller adıyla anılmış
      ya da önceki ayetten belli. 4:171, 5:77 لا تغلوا: 'Ey kitap ehli' çoğul hitap, morph 2D — `morph_duzeltme.json`'a 4 token
      (2D → 2MP); meal zaten çoğul. E4 TAMAM.
    - **(l) E5 eski kayıt katmanları — kullanıcı: "B".** Katmanlar arşiv; hiçbiri yeniden yazılmadı ya da adlandırılmadı. Dizin
      `notlar/ESKI_KATMANLAR.md`. Aralık anahtarlı 24 mercek notu (sûre 2–8; 58 ayet) için `tablolar/mercek_aralik_indeks.json`
      (`betikler/e5_aralik_indeks.py`; kaynak `mercek_kayit.json` değişmedi). Sûre 8 `_kapanis` = ölçüm özeti, `_bilanco_sure`'nin eski
      adlı eşi; sûre 9–25'te kapanış yalnız `_kapanis`'ta. `_sikistirilmis_eski` okuma metninde yok (eski iskele betikleri). E5 TAMAM.
    - **(m) E6 yasaklı tarama — kullanıcı: "B".** (1) 'adım adım' izinli ikilemeler listesine (`IKI`) eklendi; `yasakli_test.txt`'e
      OLUMSUZ satırı. (2) `sunum/yasakli.sh` dosya verilmezse hata verip çıkıyor (çıkış 2; önce sessiz geçiyordu). Yan onarım:
      `sunum/yasakli_sina.sh` sabit `cd /home/claude` yerine depo köküne geçiyor. Sınama: 19/19, olumsuz 0. (3) Emsal alıntısında
      yasaklı sözcük (sûre 8 blok 25; bekleyen_ariza_8_b25) — bilinen sınır, kural eklenmedi; kontrol korpusunda (md. 53d) yeniden
      ele alınır. E6 TAMAM; E bölümü TAMAM. Kayıt notu: bu madde commit 8e1513c'de zincirlenmiş komutun yarıda kesilmesiyle yazılmadı;
      bağımsız denetim (dilim 4) yakaladı, 7d33bb1'den sonra eklendi.
    - **(n) Denetim sonrası 1 — E1 / R2 eşitlemelerinin kapsamı — kullanıcı: "A".** Bağımsız denetim (dilim 3, 4;
      `notlar/denetim_okuma_sonu/`): md. 55a, 55b ve 55j'deki "yalnız transliterasyon" ifadesi eksikti — değişiklikler ◇ satırı
      dışında arıza, not, çıpa, ölçüm, dikey ve kapanış metinlerine de girmiş, R2 tutarsızlığını belgeleyen kanıtı (ör. "çıpa 4:48
      'inne'llâhe' (◇ 'inna'llâhe')") silmişti. Karar: düzeltme yalnız ◇ satırında kalır; öbürleri geri alındı. `betikler/e_geri_al_disi_romb.py`
      (ters sıra c6b8813 → 1d0fad1 → de3d36a, satır düzeyinde): 484 satır geri (R2 341, E1/2 25, E1 thumme 118), 342 ◇ satırı korundu,
      eşleşme hatası 0; günlük `ciktilar/e_geri_al_gunluk.json`. ◇ satırlarında eski biçim kalmadı (0). 55a / 55b / 55j metinleri
      yerinde bırakıldı; kapsamları bu maddeyle daraltılmış sayılır.
    - **(o) Denetim sonrası 2 — mekanik düzeltmeler — kullanıcı: "a" (hepsi).**
      1. Meal (`betikler/e_denetim_meal.py`, `tablolar/e_denetim_meal.json`; 16 ayet): 55g yayılımının bıraktığı 13 ek uyumu hatası
         (10:40, 11:53, 16:72, 21:30, 28:44, 2:260, 2:282, 2:285, 2:75, 43:19, 47:3, 66:11; 'da/mı' → 'de/mi'); 7:30 'bölüğe' →
         'bölüğü'; 5:38 asılı tamlayan ('hırsız kadın:'); 20:123 جميعا karşılığı ('İkiniz birlikte'); 28:35 dördüncü ikil
         ('ikinize uyanlar'). Korpus geneli ünlü uyumu taraması (ince ünlülü sözcük + da / mı): kalan 0. 55g'deki "çekim hatası yok"
         ifadesi yanlıştı (kuru örneklem 38 kayıt bu hataları kapsamıyordu).
      2. gloss2: `kok_lemma_turkce.json`'da kaynağı kok_tek_lemma olan 5 lemmaya `karsilik2` (eski `karsilik` korunur): عام 'yıl',
         بهيمة 'dört ayaklı hayvan', فتيل 'kıl kadar', يتمطى 'gerinerek yürüme', جبت güncel kök metni. `tablolar/gloss2_v2.json`
         (`betikler/o10_gloss2_v2.py`, indent=1; sınamalar geçti): gloss2'den 17 token farklı. `gloss2.json` değişmedi.
      3. Belge: liste K1 '88 satır' → 90; `esma_kural_onay.json` nime_ovuleni'ye `kapsam_ek_55o` (22:78:42, 22:78:44 — aynı kural adı,
         md. 50g yalnız 3:173:17'yi anmıştı); OLCUM_FARKLARI morph_duzeltme 26 → 30; `ESKI_KATMANLAR.md` §3 (kapanış: sûre 9–22 ve 25;
         23–24'te kapanış anahtarı yok) ve §4 (`_sikistirilmis_eski` mercek_kayit.json'da canlı, 293 not); `rab_gonderge.json`
         6:76:9, 6:77:7, 6:78:7 `gonderge2: iddia` (İbrâhîm'in 'hâzâ rabbî'si; Allah dışı 8 → 11; aday 181/206/211 etkilenmez);
         `mecrur_ilgi_aktoru.json` `_meta.denetim_55o` (izafet gürültüsü ≈ %25, tekil ≈ %57; 54q'daki ~%13 düşük tahmin);
         aday 119'a `O1_kaynak_duzeltme_55o` (54b'deki "kaynak bulunamadı" abartılı: bulgu_allah_ekseni_dikey.json ve 1:1 atfı);
         `o6_cipa_ozet.json` 2321 / 2323 notu; `tablolar/e4e_ikil_tarama.json` (55k'de okunan 61: değişen 37, dokunulmayan 22
         gerekçeli, morph hatası 2). Sayı düzeltmeleri (eski maddeler yerinde bırakıldı): 54h "14 kök-olmayan anahtar" → 12;
         55g atlanan 35 inan'ın 12'si أمن (مؤمنة / إيمان lemma koşulu dışında — ayrı karar). Defterde yerinde yapılmış iki düzeltme
         kayda geçer: 52m teveffî '0 token' → '25 token' (0a080c5), 54n emin değil 43 → 54 (08242bc).
      4. Araç: `boyut_denetim.py` `git ls-files -z` (Türkçe / Arapça adlı dosyalar atlanıyordu; 55 MB `büyük.bin` sınaması çıkış 1),
         birimler MiB (`okuma_metni.json` 39,2 MiB, eşik 40 MiB); `o7_morph_duzeltme.py` 55k'nin 4 kaydını üretiyor (çıktı birebir
         aynı, 30 kayıt); ajan turlarının ham girdi + çıktı aynası `tablolar/{o9,e2,e4,e4b}_tur/kaynak/` (girdi.json, cikti.json,
         yaz.py, TALIMAT); birleştirme betikleri buradan okur (`TUR_DIZIN` ile değiştirilebilir), girdi betikleri depo kardeşi
         dizine yazar; `o5_nakarat_adaylar.py` REPO ve modül yolu betikten (cwd koşulu sürüyor: modüller morph.txt'yi cwd'den okur;
         çıktı birebir aynı). Kayıp: E4 ilk turun girdi üreticisi (160 karakter kesiği) hiçbir yerde yok — 55e'nin kesik girdileri
         aynada duruyor.
      5. Yeniden denetim (`notlar/denetim_okuma_sonu/rapor_yeniden.md`; 55n–55o doğrulandı, yüksek bulgu yok) sonrası: 26:123
         'Âd de' → 'Âd da' (55g öncesinden; iki yönlü ünlü uyumu ve mu/mü taraması başka hata vermedi); `o6_cipa_ozet.json` notu
         geri çekildi (2321 doğru; fark aralık kayıtları); üç girdi betiğinde yoruma düşen `os.makedirs(base)` satıra alındı; liste O7
         sayısı. E2 notu (açık bulgu, karar 55p'de): κ 0,827 yalnız karar etiketinin uyumu; iki ajanın da 'birleştir' dediği ögelerde
         önerilen meal değişikliklerinin ortaklığı Jaccard ≈ 0,44. 55l'deki "sûre 9–25 yalnız `_kapanis`" ve "`_sikistirilmis_eski`
         okuma metninde yok (eski iskele betikleri)" cümleleri 3. bentteki ESKI_KATMANLAR düzeltmesiyle daraltılmış sayılır.
    - **(p) Denetim sonrası 3 — E2'de meal görülmeden kararlanan 40 öğe — kullanıcı: "a" (ajan turu), sonuç listesine "a".**
      Girdi `betikler/e2c_tur_girdi.py` (lemma eşlemesi el; öğe başına en çok 10 meal, kayıttaki her Türkçe karşılığı içeren ayetler
      önce); 2 parti × 20, ikisi de ikinci kodlayıcıya (tam çift kodlama). Ham girdi / çıktı `tablolar/e2c_tur/kaynak/`. Uyum: 33/40,
      κ 0,658. Karar ayrışan 7 öğe (kâfir, evvel, verisu, qîle lehum, ğıll [birleştir / ayır — değişiklik aynı], söz, yol; son ikisinde iki
      taraf da emin değil) → değişiklik yok, 'meşru' kalır (ğıll'ın 7:157 değişikliği iki tarafta ortak olduğu için uygulandı).
      Uygulanan: iki kodlayıcının aynı ayette önerdiği 21 değişiklik (kullanıcıya '20' diye sunulan listenin tamamı; sayım hatası — 6:65'te iki ayrı değişiklik var) (`betikler/e2c_tur_uygula.py`, `tablolar/e2c_meal_kararlari.json`):
      Beyt (Kâbe) 2:125, 2:127, 2:158, 3:97 ('evimi' 2:125 Allah sözü olarak kalır); 6:60 ecel; 7:51 'günleriyle karşılaşma' (gün →
      karşılaşma, Allah → kavuşma); 2:252 'elçilerdensin'; 10:83 'aşırı gidenlerdendi'; 7:145 'sıkıca tut'; 6:65, 36:81 qâdir 'gücü
      yeten'; 7:126 'vefat ettir' (fail Allah); 7:128, 35:32, 19:63 'miras kıl-'; 2:40, 2:47 'hatırlayın' (nimet nesnesi); 7:157 'demir
      halkaları' (ağlâl); 6:65, 19:69, 15:10 şî'a 'bölük'. Dışarıda: 4:97 (iki taraf önerdi; md. 55h fail melekler → 'canını al-').
      Not: değişiklikler yalnız örnek meallerde; aynı lemmanın öbür ayetlerine yayılım yapılmadı.
    - **(q) Denetim sonrası 4 — 55g dışında kalan أمن kayıtları — kullanıcı: "b".** 55g'nin lemma koşulu مؤمنة ve إيمان'ı saymıyordu
      (denetim dilim 4); atlanan 35'in 21'i أمن'dı. Ad kullanımı 'mü'min' (korpustaki "mü'min erkekler ve mü'min kadınlar" kalıbı:
      33:35, 24:12, 33:58), fiil / masdar 'iman et-'. `betikler/e_denetim_inan.py`, `tablolar/e_denetim_inan.json`: 13 ayet, 14 değişiklik
      (47:19, 48:5, 48:25, 57:12, 60:10 ×2, 60:12, 66:5, 71:28, 85:10, 5:5, 3:86, 3:90; 9:71 'Mümin' → 'Mü'min'). Kalan 'inan-' biçimi
      14 (hepsi يقن ya da 43:24 كافرون — doğru dışarıda). Açık: mealde 'mümin' yazımı 43 ayette, 'mü'min' 80+ — yazım eşitlemesi ayrı
      karar. Kayıt notu: e7f2b32 yalnız betiği taşıyor (ilk koşu 60:10 büyük harf eşleşmesinde durdu, hiçbir şey yazılmadı).
    - **(r) Denetim sonrası 5 — varlik_katalog2 (54h) — kullanıcı: "a" (onar).** `betikler/o5_varlik_katalog2b.py` (PYTHONHASHSEED=0 ile
      kendini yeniden başlatır; iki koşu md5 aynı): o5_varlik_katalog2.py'yi koşar, sonra her varlıkta ESKİ katalog kaydını alan alan
      aynen korur (eski alan bozulan 0), yeniden hesaplananı 'v2' altına yazar; 197 varlık = 94 v2 (88 eski + 6 yeni varlık) + 103 yalnız eski
      (`katalog2_not`; eski zaman alanı varsa `zaman_kullanilmaz`). Kök-anlam tablosunun kapsadığı varlıklarda `v2.ayet_sayisi_filtreli`
      (okuma_motoru.py KAVRAM2AD kuralı) — eski katalogun 'kok_anlam_filtreli' sayımını yeniden üretiyor (nehir 51, ilim 655, rüzgâr 28,
      kuş 22, gök 297 birebir; cennet 155 / eski 156; cin 30 / 29). 7 ayet_sayisi farkının her biri `v2_fark_aciklama`'da: cennet ve gök
      v2'de katalog anahtarı 'kelime' araması (cennet yalnız tekil → 76; gök yalnız çoğul → 188), nehir / ilim / rüzgâr / kuş / hac v2'de
      kök araması filtresiz (gündüz, âlem, ruh, uğursuzluk, tartışma dahil). Yan bulgu: kök-anlam tablosu حُجَّة (delil) ve حِجَج (yıllar)
      lemmalarını 'hac' sayıyor (filtreli hac 16, eski 25) — tablo onarımı ayrı. 54h dosyasıyla v2 farkı yalnız 16 varlıkta komşu
      listesinin 8. sıradaki eşitlik bozması. Elle işaretli `ciktilar/o5_zaman_orneklem.txt` korunur (betik geri yazar; ayet listesi
      aynı olmazsa durur).

56. **T — ön-kayıtlı testler ve kapanış bekleyenleri (2026-12-06 akşam; sırayla).**
    - **(a) Denetim sonrası 6 — keşif çıktılarında `anlamli: true` ve Müzzemmil etiketi (denetim dilim 2, B-6 / B-7) — kullanıcı: "a".**
      `betikler/t0_anlamli_statu.py`: eski `anlamli` alanları DEĞİŞMEDİ; `anlamli: true` taşıyan 14 alanın yanına `anlamli_statu`
      eklendi ("keşif — test kararı değil; Bonferroni yok"); geçiş sayısı < 5 olan tek alan (aday 268 لقح, n=1) "olcek_yetersiz (n=1) — …" aldı. `anlamli: false`
      alanlara dokunulmadı. Alanlar:
      - `ciktilar/o4_kalan_konum_esli.json` /allah_ekseni_dikey/hudûd (n=14)
      - `ciktilar/o4_kalan_konum_esli.json` /allah_ekseni_dikey/tekzîb (n=242)
      - `ciktilar/o4_kalan_konum_esli.json` /allah_ekseni_dikey/insân (n=71)
      - `ciktilar/o4_kalan_konum_esli.json` /allah_ekseni_dikey/tuğyân (n=31)
      - `ciktilar/o4_kalan_konum_esli.json` /adaylar/415/سحر (n=63)
      - `ciktilar/o4_kalan_konum_esli.json` /adaylar/415/فري (n=60)
      - `ciktilar/o4_kalan_konum_esli.json` /adaylar/268/لقح (n=1)
      - `ciktilar/o4_kalan_konum_esli.json` /adaylar/268/hapaks_tumu (n=399)
      - `ciktilar/o1_esma_eksen.json` /eski_lemma_tumu (n=2203)
      - `ciktilar/o1_esma_eksen.json` /e_el_ilahi (n=1063)
      - `bulgular/bulgu_allah_ekseni_dikey.json` /O4_KONUM_ESLI_2026_12_06/kavramlar/hudûd (n=14)
      - `bulgular/bulgu_allah_ekseni_dikey.json` /O4_KONUM_ESLI_2026_12_06/kavramlar/tekzîb (n=242)
      - `bulgular/bulgu_allah_ekseni_dikey.json` /O4_KONUM_ESLI_2026_12_06/kavramlar/insân (n=71)
      - `bulgular/bulgu_allah_ekseni_dikey.json` /O4_KONUM_ESLI_2026_12_06/kavramlar/tuğyân (n=31)
      `bulgular/bulgu_muzzemmil_73.json` O4 alanına `statu: keşif / bulaşmalı — ön-kayıtlı değil` ve `yontem` eklendi (öbür alanlar aynen; betik doğruladı).
      Defter düzeltmesi (md. 54a geriye dönük değiştirilmez): 54a'daki "dikey_oku.anlamlilik_konum_esli" ifadesi Müzzemmil için
      doğru değil — Müzzemmil 73:1-19 / 73:20 dilim yoğunluğu (her kelimenin dilimindeki lafız oranı) + Poisson ile ölçüldü
      (`betikler/o4_kalan_konum_esli.py` docstring'i doğru).
    - **(b) T2 — aday havuzu toplu testi — kullanıcı: "a".** Yol: triyaj ajan turu (K kapalı / mükerrer · M mekanik teste
      çevrilebilir + ölçü-null-yön taslağı · Y yorum) → M sınıfı için toplu ön-kayıt → dondurma onayı → tek koşu. Payda md. 29(2)
      gereği 1040, eşik 0,05 / 1040 = 0,0000481; triyaj paydayı küçültmez (md. 30(16), md. 45); K ve Y "koşulmadı" diye raporlanır.
      Triyaja giren 877 aday (numaralı 1034 − KAPALI 90 − KAPATILAMAZ 60 [T7] − 1039–1042 [T3] − 1025/1027/1032 [T4 tamam]);
      `betikler/t2_triyaj_girdi.py` → `tablolar/t2_tur/kaynak/` (20 parti). Protokol taslağı `notlar/T2_TRIYAJ_PROTOKOL.md`;
      tur başlatma onayı bekliyor.
    - **(c) T2 triyaj turu — başlatma onayı (2026-12-06 19:07) — kullanıcı: "evet".** Protokol `notlar/T2_TRIYAJ_PROTOKOL.md` olduğu gibi
      (taslak ibaresi bu onayla kalkar): 20 parti × 2 bağımsız kodlayıcı (dalga 1: A, dalga 2: B; en çok 20 eşzamanlı), ayrışmalar uyum
      ajanlarına; κ + taslak örtüşmesi raporlanır; ajanlar ölçüm koşmaz.
    - **(d) T2 triyaj turu — SONUÇ (2026-12-06 akşam).** 40 kodlayıcı (A, B) + 20 uyum ajanı; çıktılar `tablolar/t2_tur/{A,B,U}/`, özet
      `tablolar/t2_tur/uyum_ozet.json`, birleşim `tablolar/t2_triyaj.json` (`betikler/t2_triyaj_birlestir.py hazirla | birlestir`).
      Sınıf uyumu: κ = 0,791, yüzde uyum %87,1 (n = 877); A K 186 · M 220 · Y 471, B K 189 · M 259 · Y 429; en büyük ayrışma A=Y / B=M
      (52). Parti κ 0,39 (parti_01) – 0,97 (parti_06); 0,50 altı iki parti (01, 18). Uyuma giden 315 öğe: ayrışma 113 + M–M 202.
      Değişiklik / taslak örtüşmesi (M–M 202): aynı 111 · benzer 86 · farklı 5; uyum hiçbir M–M'yi M dışına almadı. Ayrışmaların
      çözümü: YM→Y 36, YM→M 14, YK→K 19, KY→Y 9, KY→K 8, MY→M 7, MY→Y 7, öteki 13.
      **Son sınıflar: K 195 · M 230 · Y 452** (562 A=B, 315 uyum). Y'nin 198'i "el etiketiyle sınanabilir", 254'ü değil.
      M'nin 227 / 230'unda tanımda insan kararı gereken nokta (`belirsizlik`) yazılı; güven yüksek 7 · orta 124 · düşük 99.
      Hiçbir ölçüm koşulmadı. Sıradaki: M sınıfının ön-kayıt kapsamı (kullanıcı kararı).
    - **(e) T2 M sınıfının ön-kayıt kapsamı — kullanıcı: "a" (aileler hâlinde).** Kümeleme ajan turu M adaylarını (230) ortak veri ve ortak
      tanım kararlarına göre ailelere ayırır; her ailenin ortak tanım kararları kullanıcıya bir kez sorulur → aile ön-kaydı → dondurma onayı
      → tek koşu; aile aile, birden çok oturumda. Payda 1040 değişmez; koşulmayan aday "koşulmadı". Tur: iki bağımsız kümeleyici (uyum
      ARI ile raporlanır) + bir uyum ajanı; girdi `tablolar/t2_tur/kaynak/m_adaylar.json` (triyajın son taslakları); ölçüm koşulmaz.
    - **(f) T2 kümeleme turu — SONUÇ (2026-12-06 akşam).** İki bağımsız kümeleyici (K1 25 aile, TEKIL 0; K2 25 aile, TEKIL 5) — uyum
      ARI = 0,54; uyum ajanı tek set: **24 aile + TEKIL 1 (657)**, tartışmalı 26 aday (iki önerinin farklı ailelere koyduğu).
      Ortak tanım kararı 105, adaya özel karar 150. Dosyalar `tablolar/t2_tur/kume/{K1,K2,U}.json` (talimatlar `kaynak/TALIMAT_KUME*.md`).
      Ölçüm koşulmadı. Aile ortak kararları kullanıcıya aile aile sorulacak.
    - **(g) T3 (1039–1042) — kullanıcı: "a".** 1040 → U02 (mushaf komşuluğu; Hâ-Mîm aile etkisi ayrılır), 1042 → U08 (fâsıla dizisi;
      2:196-203 dışlanır), 1041 → U23 (yalnız kök konumu; gönderge ayrımı el etiketiyle). 1039: ölçüm kolu kapalı (H0 reddedilmedi,
      2026-10-11), okuma kolu "koşulmadı". `tablolar/t2_t3_ekleri.json`; `kume/U.json` ve `aday_bulgular.json` değişmedi. Payda 1040 aynı.
    - **(h) T2 girdi dosyalarının parmak izi (2026-12-06 19:5x; denetçi bulgusu: U.json SHA kayıtta yoktu — kullanıcı iletti).** İlk T2
      koşusundan önce bu dosyalar değişmez; değişirse yeni dosya + sapma kaydı. SHA-256:
      `tablolar/t2_tur/kume/U.json` 340f3681b001c08947c2d95781ba00128924024d81dfa703ee2a94979345f6b0
      `tablolar/t2_tur/kume/K1.json` 33b7ecde99fe71b4efcc0d230fe44420e7b5cdac7f2d69f261ed27408b4d14ab
      `tablolar/t2_tur/kume/K2.json` 97f5e3d7748b0054d92f8be1b82033275de967a8801418ef6c9e0f58eec1b6ad
      `tablolar/t2_tur/kaynak/m_adaylar.json` 80d8c8f527ffac610668e22a590a4dc5ed7efa31e84430173a98749568ef5db3
      `tablolar/t2_triyaj.json` 46fc99eb96ac406eb83b8782ed277889e451f76367dfd230d77979208742ecea
      `tablolar/t2_t3_ekleri.json` a430a68690ab9fb040e8543af478b5c2fbdd9f6a5820f385fd444a48572c4f4a
      `bulgular/aday_bulgular.json` b8ef10d32e29fda15570d5ffee00c63f1ec23895768b1575786f49501b60c02b

57. **T2 aile tanım kararları (2026-12-06 akşam; md. 56e usulü — aile aile, ortak kararlar bir kez).** Aile tanımları
    `tablolar/t2_tur/kume/U.json` (değişmez); kararlar burada, ön-kayıt aile dosyasına taşınır.
    - **U08 (fâsıla sınıfı dizisi; 7, 114, 427, 466, 509, 1018 + 1042 [md. 56g]).**
      - **(1) Fâsıla sınıfı tanımı — kullanıcı: "a".** Ana tanım `betikler/defter.py` `kafiye()` aynen: N = ن / م / -ين / -ون, H = ة / ه,
        A = ا / ى, R = ر, öteki harf kendisi (okuma ve adaylar bu sınıfla üretildi). Duyarlılık kolu: ن ile م ayrı. Düzeltme: U.json'daki
        "kuran_veri.json fasila_tipi" veri kaynağı yanlış (o alan vakıf türü: ârız 4615 / açık 1210 / çarpık 401 / ıvaz 10); ön-kayıtta
        kaynak `kafiye()` yazılır.
      - **(2) Çeşitlilik ölçüsü (7, 427, 466, 509) — kullanıcı: "a".** Her aday kendi taslağındaki ölçüyü korur (7 ardışık paylaşım oranı ×
        ayet sayısı Spearman; 427 entropi, uzunluk regresyonu artığı; 466 sınıf sayısı / baskın pay; 509 baskın dışı en uzun koşu);
        ailede ortak olan: sınıf tanımı (1), null (3), kısa sûre kuralı (4). Not: 7'nin taslağındaki "fasila_tipi" (1)'e göre `kafiye()` sınıfıdır.
      - **(3) Null modeli — kullanıcı: "a diyelim".** (matematikçi önerisi) Permütasyon 420.000 (md. 27(13) kuralı: en küçük p ≤ eşik / 20).
        Sûre içi: 114, 509, 1042 ana null çift koruyan karıştırma (Altschul–Erickson; sınıf sayıları + birinci derece geçişler korunur),
        bağımsız permütasyon duyarlılık kolu; 1018 ana null döngüsel kaydırma, çift koruyan duyarlılık. Sûreler arası (7, 427, 466): sûre
        etiketi permütasyonu, korpus düzeyi istatistik; 7'de istatistik = (gözlenen saflık − sûre içi permütasyon beklentisi) × ayet sayısı
        Spearman. Tek sûre artıkları (427: 20, 21, 23; 466: 23) ön-kayda ÖNCEDEN "betimleme; global eşiğe ulaşılamaz (en küçük p ≈ 1/114)" yazılır.

58. **Ekip yapısı — tur 1–2 sonrası kararlar (2026-12-06 akşam; `notlar/EKIP_MASASI.md` tur 1–2; T2 oturumu kullanıcı kararıyla ara verildi:
    "diğer oturuma ara verdim, önce burayı düzelteceğiz").** Ekip: `CLAUDE.md` (yönetici) + `.claude/agents/`.
    - **(a) Yeni üyeler — kullanıcı: "ikisini birden ekle".** `korpus_dilbilimci` (kontrol korpusu; md. 53d sırası değişmez) ve
      `metin_tarihci` (kıraat / mushaf / nüzul; çoklu gelenek kolu). Tıp uzmanı eklenmedi (ekip 5/5 hayır; gerekirse dar, tek seferlik danışman).
    - **(b) Payda kuralı — kullanıcı: "onaylı".** Ekip masası kartları T2'nin 1040 paydasına girmez. Aile 2 = onaylanan kartlar; paydası
      onaylanan kartların ön-kayıtlarındaki hipotez sayısı, ailedeki ilk koşudan önce bir kez donar; sonra gelen kart yeni aileye.
      Aileler arası düzeltme yok; her raporda aile sayısı ve toplam test sayısı yazılır. Onaylanmayan kartlar paydaya girmez,
      "Denenen yollar" tablosunda sayılır. Kontrol korpusunda tekrarlanmadan "doğrulandı" denmez. H1 kontrolü (d) Aile 2 dışındadır (kendi eşiği).
    - **(c) Onay seviyeleri ve temsilci — kullanıcı: "araya benim adıma basit seviyeleri gurubun önerisi dikkate alınacak şekilde bir yapı onaylasın".**
      `temsilci` ajanı: Seviye 1 işleri (kayıt / defter, SHA, salt okur denetim betiği, diff ile doğrulanmış belge düzeltmesi,
      sonucu etkilemeyen araç onarımı, ekip masası turları) uzman önerisi + denetçi GEÇER + itiraz yok şartıyla kullanıcı adına onaylar;
      Seviye 2 (kart onayı, ön-kayıt tanımları, meal / gloss / kök, set adı) ve Seviye 3 (dondurma, gerçek koşu, sapma, iptal / yeniden açma,
      korpus ve metin tabanı seçimi, morph_duzeltme, dış kaynak, yeni üye, usul, yayımlama) kullanıcıda kalır; şüphede üst seviye.
      Kota (denetçi önerisi, bu yapıyla birlikte): tur başına en fazla 3 kart kullanıcıya; en fazla 2 açık ön-kayıt; oturum başına en fazla
      1 yeni gerçek koşu. Ayrıntı `CLAUDE.md` "Onay seviyeleri", `.claude/agents/temsilci.md`. Seviye listesi ve kota yönetici taslağıdır;
      kullanıcı değiştirebilir.
    - **(d) H1 kontrolü yeniden açıldı — kullanıcı: "başlayalım"** (soru: "İlk iş: H1 testinin rastgele kelime kontrolüyle başlayalım mı?").
      md. 41 iptali kaldırılır; `ONKAYIT_h1_kontrol.md` §9.2'ye kayıt. Yeniden dondurma ve tek koşu ayrı Seviye 3 kararlarıdır.
      Körlük: iptal (md. 41) sonrasında kontrol lemmalarına ait gerçek değer, K ya da dağılım hesaplanmadı; ekip tur 1–2 yalnız belgeleri okudu.
    - **(e) Yeni üyeler — kullanıcı: "ekibe web site tasarımcısı, yapılan işi basit anlatacak anlatıcı, üyeler eklenebilir mi".** Eklendi:
      `web_tasarimci` (yalnız `sunum/` altında yazar; yayımlama kullanıcı onayı) ve `anlatici` (sade Türkçe; `notlar/anlati/`; bulguyu büyütmez).

59. **H1 kontrolü — yeniden dondurma (2026-12-06 akşam) — kullanıcı: "a".** Seçenekler: (a) dondurulmuş tasarım aynen yeniden
    dondurulur ve koşulur, lafız sorusu sonra ayrı ön-kayıtla; (b) önce lafız ön-kaydı, sonra ikisi; (c) şimdilik koşma.
    Ekip: matematikçi (a) (tur 2'deki sıklık-eşli ≥20 lemma önerisini geri çekti: R Σy 629, eşleşecek isim az, bant yeni çatal);
    kriptolog (b); denetçi yeniden dondurma denetimi GEÇER (koşullu: kurulum belgesi — §9.3'te giderildi).
    Dondurulanlar: `betikler/h1_kontrol.py` SHA-256 647308fb741273735b28e989453997f6aa0ad306446e4b4ccc0f7bd47fa733ad (md. 40 ile aynı) · `notlar/ONKAYIT_h1_kontrol.md` (§9.3 dahil) SHA-256 3d4e434f985b3d2e96c4e9219f73d9e326b8ab09e73509a1d5b4c7a5c0e4deba.
    Seçilmeyen yollar "Denenen yollar"a yazıldı (sıklık-eşli tasarım: seçilmedi; lafız ön-kaydı: bekliyor, R sonucu bilinerek yazılacak —
    körlük notu zorunlu). Tek koşu bu kararla onaylı (oturum kotası: 1 koşu). Koşu sonrası bağımsız denetim.
    - *Temsilci onayları (md. 58c yetkisiyle; öneren: denetçi, denetçi: GEÇER; itiraz yok):*
      (i) `ONKAYIT_h1_kontrol.md` §9.4a K dökümü düzeltme eki; (ii) `ELENENLER.md` h1 kontrol satırlarına üretilen sayılar + iptal notuna
      "md. 58d / 59 ile kalktı"; (iii) `YAPILACAKLAR.md`'ye anahtar_denetim 4 BOZUK borç kaydı (onarımsız).
      Temsilcinin yükselttikleri (kullanıcı kararı bekliyor): lafız dışlaması betimleme notu (ناس %56 / R ~%27; kol 4'te R 5. sırada)
      nereye ve nasıl yazılacak; H1 sonucunun KARARLAR'a kapanış maddesi (md. 60).

60. **H1 kontrolü — kapanış (2026-12-06 akşam).**
    - **(a) Koşu sonrası betimleme notunun yeri — kullanıcı: "1 c".** Seçenekler: (a) H1 kaydına, (b) yalnız lafız ön-kaydının körlük
      bölümüne, (c) ikisine. Not `ONKAYIT_h1_kontrol.md` §9.4b'ye "hüküm taşımaz; aranırken bulundu" etiketiyle yazıldı; lafız ön-kaydı
      yazılırken körlük bölümüne aynen girer (EKIP_MASASI H1-k2).
    - **(b) H1 kontrolünün kapatılması — kullanıcı: "2 evet".** Hüküm (ön-kayıt §5, aynen): **"H1'in yayılımı Rab'a özgü olarak ayırt
      edilemedi; sûrelerin söz dağarcığı farkıyla uyumlu."** K = 38, p_sıra = 0,0513 (en küçük ulaşılabilir 1/39); kollar 1, 2 = 0,0513 ·
      kol 4 = 0,1282 · kol 30 = 0,1538 · p_reg = 0,1795. Koşu sonrası bağımsız denetim GEÇER. Çıktılar: `ciktilar/h1_kontrol.json`,
      `ciktilar/h1_kontrol_ara.json`, `ciktilar/h1_kontrol_kosu.txt`, `tablolar/elenenler_h1_kontrol.json`. Sonuç Kur'an içidir (md. 53d).
      Sonuç: H1 hükmü (`ONKAYIT_esma_katmanlari.md` §8.15) "yalnız sûreler arası değişkenlik" sınırıyla kalır; bu değişkenlik
      Rab'a özgü olarak gösterilemedi. H1 kontrolü KAPANDI.
    - Okurken / koşu sonrası fark edilen (bulgu değil): R'nin üstündeki tek kontrol ناس (insanlar) — hitap merkezli okuma fikri
      (kriptolog K-2) için ayrı ön-kayıt gerekir.

61. **آمِن token karşılığı (2026-12-06 akşam; dilbilimci pilot ekip notu sırasında okurken fark edildi) — kullanıcı: "a".**
    Sorun: `kok_lemma_turkce.json` 'أمن|آمِن' karşılığı 'iman' (kaynak kavram_tablosu) → `gloss2_v2.json`'da 16 token 'iman'; öneri meal
    16 ayetin hepsinde 'güven' anlamında (ör. 2:126 بَلَدًا ءَامِنًا "güvenli bir belde", 3:97, 12:99, 15:82, 28:31, 41:40). Kardeş lemmalar
    أَمِنَ / آمِنَة / أَمْن 'güvenlik', أَمِين 'güvenilir'. Seçenekler: (a) 'güvende olan', (b) 'güvenlik', (c) aday olarak bekle.
    Uygulama (md. 55o usulü; eski alan korunur): `kok_lemma_turkce.json` 'أمن|آمِن' → `karsilik2` = 'güvende olan' (`karsilik` 'iman' kalır);
    `betikler/o10_gloss2_v2.py` yeniden koşuldu (sınamalar geçti); `gloss2_v2.json`'da yalnız bu 16 token değişti (diff ile doğrulandı:
    16 fark, hepsi آمِن 'iman' → 'güvende olan'). `gloss2.json`, okuma metni ve meal değişmedi.
    Geçmiş testlere etkisi: kapı testindeki 'iman' kavramının 828 geçişi (âmene 537 + mü'min 202 + mü'mine 28 + îmân 45 + âmin 16) bu 16
    kelimeyi içeriyor görünüyor; o test donmuş ve sonucu (null, p 0,250) değişmez — bilinen sınır olarak not edildi, yeniden koşu yok.

62. **أَعْلام token karşılığı (2026-12-06 akşam; aday 1021 ile ilişkili) — kullanıcı: "a".** Sorun: `kok_lemma_turkce.json` 'علم|أَعْلام'
    karşılığı 'alâmet' (kaynak kavram_tablosu); öneri meal iki ayette 'dağlar' — 42:32 كَٱلْأَعْلَٰمِ "dağlar gibi akıp gidenler",
    55:24 "dağlar gibi yükseltilmiş … gemiler". Seçenekler: (a) 'dağlar', (b) 'yüksek nişanlar (dağlar)', (c) aday 1021'de bekle.
    Uygulama (md. 55o / 61 usulü): `karsilik2` = 'dağlar' (`karsilik` 'alâmet' kalır); `o10_gloss2_v2.py` yeniden koşuldu (sınamalar geçti);
    `gloss2_v2.json`'da yalnız bu 2 token değişti (diff ile doğrulandı). Geçmiş testler ve okuma metni değişmez; aday 1021 kaydı değiştirilmedi
    (token karşılığı düzeldi; aday ayrıca T2 sürecinde ele alınır).

63. **Yûsuf sûresi 'rabb' token karşılıkları (2026-12-06 akşam) — kullanıcı: "bunlar efendi".** Soru: `rab_gonderge.json`'da 'efendi' olan
    3 kelime (12:41:6 فَيَسْقِى رَبَّهُۥ, 12:42:9 ٱذْكُرْنِى عِندَ رَبِّكَ, 12:50:11 ٱرْجِعْ إِلَىٰ رَبِّكَ) ve 'tartismali' 2 kelime (12:23:17
    إِنَّهُۥ رَبِّىٓ, 12:42:13 ذِكْرَ رَبِّهِۦ) gloss2_v2'de 'Rab'; öneri meal beşinde de 'efendi'. Seçenekler: (a) 3 'efendi' + 2 'Rab / efendi
    (tartışmalı)', (b) yalnız 3 'efendi', (c) değişmesin. Yönetici okuması: kullanıcının sözü beş kelimenin tamamını kapsar (tartışmalı
    ikisi dahil) — beşi de 'efendi'.
    Uygulama: yeni dosya `tablolar/gloss2_token_karsilik2.json` (kelime düzeyi; s:a:k → karşılık); `betikler/o10_gloss2_v2.py` bunu lemma
    karşılığından sonra uygular (her anahtar tam bir tokena düşmeli — assert). `gloss2_v2.json`'da yalnız bu 5 token 'Rab' → 'efendi'
    (diff ile doğrulandı). `rab_gonderge.json` DEĞİŞMEDİ (12:23:17 ve 12:42:13 orada 'tartismali' kalır; gönderge tablosunu değiştirmek
    ayrı karar — Rab sayımlarına ve testlere dokunur). `kok_lemma_turkce.json`, okuma metni ve meal değişmedi.

64. **Rab göndergesi tablosunda Yûsuf'un iki tartışmalı kelimesi (2026-12-06 akşam) — kullanıcı: "tamam kalsın şimdilik c yani".**
    Soru: md. 63'ten sonra 12:23:17 ve 12:42:13 `rab_gonderge.json`'da 'tartismali' → 'efendi' yapılsın mı? Etki ölçümü (yönetici):
    donmuş testler (H1–H4, H1 kontrolü) Rab'ı LEM رَبّ'den doğrudan sayar (975 token) — DEĞİŞMEZ; değişecek olan yalnız tabloyu kullanan
    ölçümler: Allah dışı gönderge 8 → 10; md. 54c duyarlılık kolu tek yöne iner (Yûsuf lafız 44 / rabb 19: A/R hepsi 2,32 · tartışmalı Rab
    2,93 · tartışmalı efendi 3,38); T2'de rab_gonderge kullanan 4 aday (U.json) — T2 dondurulmadan önce karar gerekirdi. Seçenekler:
    (a) tabloda da efendi, (b) tartışmalı kalsın + kullanıcı okuması not, (c) hiçbir şey eklenmesin. Karar (c): tablo AYNEN kalır
    ('tartismali' 2; iki yönlü duyarlılık sürer); kullanıcının "bunlar efendi" okuması yalnız md. 63'teki token karşılığında uygulanmıştır.
    "Şimdilik": T2 ön-kaydı dondurulmadan önce yeniden sorulabilir.


65. **U08 (4) — kısa sûreler ve araç açığı (2026-12-06 gece; md. 57'nin devamı, T2 oturumuna dönüş) — kullanıcı: "c".**
    Sorun: `betikler/defter.py` `kafiye()` (satır 51–52) U+0653 (medde "ٓ") işaretini silmiyor; `ciktilar/defter.json` `fs` alanında
    "ٓ" sınıfı 76 ayet: 19 mukattaa ayeti (2:1, 3:1, 7:1, 19:1, 26:1, 28:1, 29:1, 30:1, 31:1, 32:1, 36:1, 40:1–46:1, 42:2) + 57 gerçek ayet
    sonu (55 → A, çoğu ىٓ; 2 → H: 75:16 بِهِۦٓ, 80:24 طَعَامِهِۦٓ). Yoğunlaştığı sûreler A kafiyeli kısa Mekkî sûreler: 96 %37 (7/19), 53 %21
    (13/62), 92 %14, 79 %13, 87 %11, 20 %10 (13/135), 75 %10; ayrıca 80, 91, 93, 19, 47, 70. Örnek: 80:1 عَبَسَ وَتَوَلَّىٰٓ "ٓ" sınıfı (A olmalı).
    Seçenekler: (a) önce onarım, sonra koşu · (b) matematikçi önerisi: ana kol `kafiye()` aynen, duyarlılık kolunda U+0653 silinir +
    mukattaa dışlanır · (c) ana kolda U+0653 silinir + mukattaa dışlanır, ham `kafiye()` duyarlılık kolu · (d) genel kısa sûre eşiği.
    Yönetici eğilimi (c) (bilinen araç açığı ana kolda kanıt olmasın).
    - **Uygulama:** ana kol sınıfı = `kafiye()` + U+0653 silme (yeni alan / yeni tablo; `defter.py`, `defter.json` ve okuma kayıtları
      değişmez); mukattaa ayetleri (yukarıdaki 19) ana kolda dışlanır. Duyarlılık kolları: ham `kafiye()` (md. 57(1) tanımı) ve
      md. 57(1)'deki ن / م ayrı kolu.
    - **Sapma kaydı:** md. 57(1)'deki "ana tanım `kafiye()` aynen" kararından sapmadır; gerekçe yukarıdaki araç açığı. Ön-kayıtta ayrıca yazılır.
    - Genel kısa sûre eşiği yok; ölçü alt sınırları (matematikçi kartı): 114 n ≥ 7, 1042 n ≥ 4, 509 ≥ 3 sınıf; 7 / 427 / 466 duyarlılıkta n ≥ 10.
      P0 'harf' (besmele) borcu `kafiye()`'yi etkilemez (son kelimeye bakar).

66. **U08 aday özel kararlar (2026-12-06 gece; md. 57 ve 65'in devamı).**
    - **(a) Aday 7 — keşif sûreleri — kullanıcı: "c".** Taslaktaki dışlanan 2, 69, 70, 74 gerekçesiz değil: adayın keşif verisi
      (`bulgular/aday_bulgular.json` no 7 "olculen": 69 51/52, 70 38/44, 74 54/56 (5 blok), 2 246/286 tek sınıf — blok yapısı yok).
      Seçenekler: (a) 114 sûre · (b) keşif sûreleri dışarıda, 110 sûre · (c) ana kol 110 sûre, 114 sûre duyarlılık kolu, ikisi ayrı raporlanır.
      Karar (c): ana kol 110 sûre (gerekçe ön-kayda: "hipotezi doğuran gözlemler"); 114 sûre duyarlılık kolu. Ölçü ve null md. 57(2)–(3),
      sınıf md. 65.
    - **(b) Aday 509 — "kırık" işaretli ayet azınlık sayılır mı — kullanıcı: "a".** Sûre 24 sınıfları (`kafiye()`): 24:36 ل · 37 R ·
      38–39 ب · 40 R · **41 N** (يَفْعَلُونَ; `z2.kafiye_kirik` işaretli, iki komşusu R) · 42–45 R · 46 N. Seçenekler: (a) yalnız sınıf, kırık
      işareti yok sayılır (24:41 N; kuşak 36–40 = 5 ve 42–45 = 4, en uzun koşu 5) · (b) kırık işaretli ayet azınlık (kuşak 10) · (c) ana (a),
      duyarlılık (b). Karar (a): kırık işareti komşu sınıflardan türediği için bitişiklik testinde tanıma girmez (döngüsellik). Ön-kayda:
      aday kaydındaki "10 ayetlik kuşak" iddiası (a) tanımıyla 5 + 4'e iner.
    - *Çapraz bağ (md. 65):* medde açığı okuma sırasında görülmüştü — aday 924 ve 1001 (`betikler/abese_kayit.py` 66: "80:2 kafiye kırılması
      sahte, 80:1 medde artefaktından").
    - **(c) Körlük ihlali (yönetici; 2026-12-06 21:48) — aday 509.** Sonraki soruya hazırlık betiğinde ≥3 sınıflı sûre sayısı (yapısal: 59;
      sınıf md. 65 tanımıyla, mukattaa hariç) ile birlikte her sûrenin en uzun azınlık koşusu (509'un test istatistiğinin ham değeri) hesaplandı
      ve ilk 12'si görüldü: 38 → 33 · 40 → 33 · 69 → 20 · 11 → 17 · 75 → 15 · 81 → 15 · 74 → 14 · 77 → 14 · 13 → 12 · 31 → 12 · 70 → 12 · 3 → 11.
      p ve null hesaplanmadı. Kullanıcıya bildirildi. 509 ön-kaydına zorunlu körlük notu (bu sayılarla); 509'un kalan tanım kararları
      (birleştirme) gerekçesini bu sayılardan almaz. Öteki U08 adaylarının (7, 114, 427, 466, 1018, 1042) istatistikleri hesaplanmadı.
    - **(d) Aday 509 — sûre 24 — kullanıcı: "a".** Seçenekler: (a) md. 66a ilkesi: ana kol sûre 24 dışarıda (58 sûre), duyarlılık 59 sûre;
      sûreler arası birleştirme körlük notundan sonra matematikçi kartıyla ayrıca sorulur · (b) her iki kolda 24 içeride · (c) 509 T2'den
      çıkar (yalnız kontrol korpusu / yeni ön-kayıt). Karar (a).
    - **(e) Aday 114 — pencere ve eşik — kullanıcı: "b".** Keşif: 8:47–52 ط ب N ق د ب (kayıt "altı farklı" diyor; 5 farklı sınıf) ardından
      8:53–60 N ×8. Seçenekler: (a) eşikler gözlemden alındığı gibi sabit (6 ayet, ≥5 sınıf; ardından gelen ilk homojen koşunun uzunluğu,
      sûre içi permütasyon, tek yönlü uzun); ana kol sûre 8 dışarıda (md. 66a ilkesi), duyarlılık içeride · (b) (a) + pencere duyarlılığı
      5 ayet / ≥4 sınıf ve 7 ayet / ≥6 sınıf, yalnız "betimleme" (Bonferroni ailesine girmez; 1042 ön-kaydındaki k = 3 / 5 emsali) ·
      (c) 7 ile birleşir, 114 yalnız betimleme. Karar (b). Körlük: 114 için değer hesaplanmadı.
    - **(f) Aday 1018 — "son k blok" ve "yeni sınıf" — kullanıcı: "a".** Keşif: 35:39–45 yedi ayet kesintisiz ا; 35:1–38'de ا yok.
      Seçenekler: (a) k ≥ 3, "yeni" = önceki kısımda hiç geçmemiş, yalnız önceki kısmı ≥ k ayet olan sûreler; betimleme kolları k ≥ 5 ve
      "azınlık" (< %10) · (b) k ≥ 7 + "hiç" (keşifle birebir) · (c) k ≥ 3, ana "azınlık (< %10)", "hiç" betimleme. Karar (a). Null md. 57(3);
      sûre 35 ana kolda dışarıda (md. 66a ilkesi). Körlük: 1018 için değer hesaplanmadı.
    - U08 tanım kararları bununla tamam; açık: 509 sûreler arası birleştirme (md. 66d; matematikçi kartı, körlük notu sonrası).
    - **(g) Aday 509 — ana kolun sorusu — kullanıcı: "a".** Matematikçi kartı (körlük: md. 66c okunmadan, veri açılmadan yazıldı):
      çift koruyan karıştırma birinci derece geçişleri koruduğu için baskın-dışı kuşak sayısı (runs), baskın-dışı bitişik çift sayısı ve
      ilk / son sembol her karıştırmada sabittir; ana kol "bitişik toplanma"yı sınayamaz. Seçenekler: (a) ana null md. 57(3) aynen, hipotez
      dar söylenişle: "kuşak sayısı ve sınıf geçişleri sabitken baskın-dışı ayetler tek kuşakta yoğunlaşır (en uzun koşu beklenenden uzun)";
      "bitişik toplanma" bağımsız permütasyon kolunda yalnız betimleme · (b) 509'da ana null bağımsız permütasyon (md. 57(3)'ten sapma),
      kayıttaki iddia · (c) 509 T2'den çıkar. Karar (a). Ön-kayda: hipotez kayıttaki iddiadan dardır; runs yalnız betimleme
      (ana null altında sabit).
    - **(h) Aday 509 — sûreler arası birleştirme — kullanıcı: "c".** Seçenekler: (a) ortak null + standartlaştırılmış toplam Σz ·
      (b) Fisher / Stouffer analitik · (c) ortak null + sûre başına mid-p ortalaması (Pesarin NPC / Edgington tipi; matematikçi eğilimi).
      Karar (c). Teknik (matematikçi kartı): sûreler eşit ağırlık; ortak null 420.000 tur (r. tur = her sûrenin r. çekimi); tohum
      `default_rng([509, sûre_no, kol])`, `PYTHONHASHSEED=0`; mukattaa çıkarılan yerde dizi bitişik; her kolda ≥3 sınıf kolun kendi sınıf
      tanımıyla yeniden sayılır; değişkenliği olmayan sûre 0,5 verir. Paydaya (0,05/1040) yalnız ana kolun tek korpus p'si girer.
      Betimleme (payda dışı): sûre başına mid-p, Σz ve NPC-Fisher, runs, bağımsız permütasyon kolu, 59 sûre kolu, ham `kafiye()` kolu,
      ن / م ayrı kolu, sûre 24 tek başına ("hipotezi doğuran gözlem").
    - **U08 tanım kararları TAMAM** (md. 57, 65, 66a–h). Sıradaki: `notlar/ONKAYIT_U08.md` → denetçi → dondurma (Seviye 3) → tek koşu (Seviye 3).
    - **(i) Adaylar 427 ve 466 — ana test — kullanıcı: "a".** (`ONKAYIT_U08.md` sürüm 0 §11 açık nokta 3, 5, 6.) Gerekçe (matematikçi):
      keşif kayıtları korpus taramasının tam listesini taşıyor (427: tek sınıflı 20+ ayetlik on sûre; 466: 50+ ayetlik altı sûre, "ARANARAK
      BULUNDU"), keşif sûrelerini çıkarmak körlüğü geri getirmez; md. 57(3) sûre etiketi permütasyonu "çeşitlilik uzunluktan bağımsız"
      null'unu sınar (zayıf null); 466'nın yönü 7'ninkine ters. Seçenekler: (a) 427 ve 466 ana testsiz, yalnız betimleme; doğrulama yeri
      kontrol korpusu (md. 53d); raporda "koşulmadı" · (b) md. 66a ilkesiyle ana test (427: 20, 21, 23; 466: 21, 23 dışarıda) · (c) 466
      Markov null'uyla ana test (md. 57(3)'ten sapma), 427 betimleme. Karar (a). Sonuç: 427'nin ikincil Mekkî/Medenî ölçüsü (açık nokta 21)
      ve 427 ↔ 413 birlikte test önerisi (açık nokta 4) düşer; 413 triyajdaki Y sınıfında kalır. U08 ana testleri: 7, 114, 509, 1018, 1042.
    - *Matematikçi taslağı yazarken md. 66(c) bendini istemeden gördü (taslak §0'da kayıtlı); 509 bölümü md. 66b, d, g, h'den aktarıldı.
      Dondurmadan önce denetçi 509 bölümünü md. 66 ile satır satır karşılaştırır.*
    - **(j) Teknik açık noktalar — toplu onay (md. 42 usul eki) — kullanıcı: "onaylı".** `ONKAYIT_U08.md` sürüm 0 §11'de matematikçi
      eğilimleriyle: **7** 114: pencereyi hemen izleyen maksimal koşu; birden çok pencerede en büyük; pencere yok / sûre pencereyle bitiyor → 0;
      uygun sûre n ≥ 7 ve ≥ 5 sınıf (kol başına) · **11** 1018: döngüsel kaydırmanın baş–son yapay komşuluğu raporda sınır; 420.000 çekim;
      çift koruyan duyarlılık son sembolü sabit tutar, kol aynen, raporda yazılır · **12** eşit en büyük sınıfların hepsi baskın ·
      **13** etki = (gözlenen − null ort.) / null sd ve ham fark; %95 GA sûreler üzerinden 2.000 bootstrap (7'de ayrıca Fisher-z); betimleme ·
      **14** tohum `default_rng([aday, sûre, kol])`; kol 0 ana, 1 keşif içeride, 2 null duyarlılığı, 3 ham `kafiye()`, 4 ن/م ayrı,
      5 n ≥ 10, 6+ betimleme; bootstrap ayrı akış `[aday, 9000+kol]`; 509 md. 66h biçimi · **15** md. 66h'nin bitişik dizi ve kol başına
      yeniden sayım ilkeleri ailenin hepsine; n_s = mukattaa çıkarılmış ayet sayısı · **16** `betikler/u08_sinif.py` → `tablolar/u08_sinif.json`
      (`kafiye()` aynen + U+0653 silme), test betiğiyle birlikte dondurulur · **17** dondurmadan önce denetçi yalnız son karakter envanterini
      (karakter → ayet sayısı; sûre / sınıf dağılımı yok) okur; açık çıkarsa yeni karar · **19** 7: E = Σ n_c(n_c−1) / (n(n−1)) kesin; istatistik
      P − E · **20** ana kolda alt sınır yok; n ≥ 10 ayrı duyarlılık kolu (kol 5) · **22** 509: sûre başına mid-p 420.000 çekimin tamamına
      karşı (gözlenen dahil); korpus p'si ortalamanın küçük ucu · **23** ana null'un sabitlediği istatistikler raporda tek cümle; denetçi
      ana istatistiğin değişkenliğini yapay veride sınar.
    - **(k) 20:1 (طه) mukattaa listesi — kullanıcı: "b".** (Açık nokta 1.) md. 65'in 19'luk listesi yalnız "ٓ" sınıfına düşenlerdi; 20:1 medde
      taşımadığı için H sınıfında kalmıştı. Seçenekler: (a) liste aynen, 20:1 içeride · (b) 20:1 de dışlanır (ölçüt ayet türü, sınıf değil) ·
      (c) ana (a), duyarlılık (b). Karar (b): mukattaa listesi **20 ayet** — 2:1, 3:1, 7:1, 19:1, 20:1, 26:1, 28:1, 29:1, 30:1, 31:1, 32:1, 36:1,
      40:1–46:1, 42:2. md. 65'in metninden kapsam düzeltmesi (sapma kaydı). Teyit (yönetici, yalnız metin; sınıf / sayı hesaplanmadı):
      besmele hariç yalnız mukattaa harflerinden oluşan ayetler tam olarak bu 20'si; 13:1, 27:1, 38:1, 50:1, 68:1 gibi mukattaa ile açılan
      öteki ayetler devam eden metin taşır, ayrı ayet değildir.
    - **(l) Ham `kafiye()` duyarlılık kolu — kullanıcı: "b".** (Açık nokta 2.) Seçenekler: (a) md. 57(1) tam (U+0653 silinmez ve mukattaa
      içeride) · (b) tek etken: U+0653 silinmez, mukattaa (20 ayet, 66k) yine dışarıda · (c) ikisi ayrı kol. Karar (b) (md. 27(14c) tek etkenli
      kol). Kol 3 = yalnız medde açığının etkisi.
    - **(m) 1018 "son blok" tanımı (66f eki) — kullanıcı: "a".** (Açık nokta 10.) "Son k ayet" okumasıyla keşfin kendisi başarısız
      (35:43–45'in öncesinde 35:39–42 yine ا). Seçenekler: (a) son blok = sûre sonundaki maksimal koşu, L ≥ 3; önceki kısım = ilk n − L ayet;
      gösterge = koşunun sınıfı önceki kısımda hiç yoksa 1; uygunluk sabit: n ≥ 6, koşul sağlanmazsa 0 · (b) son tam k = 3 ayet. Karar (a).
    - **(n) Sûreler arası birleştirme: 114, 1018, 1042 — kullanıcı: "c".** (Açık nokta 8.) Seçenekler: (a) üçünde md. 66h · (b) üçünde sûre
      değerlerinin toplamı ortak null altında · (c) karma. Karar (c): 114 ve 1042 md. 66h (ortak null + sûre başına mid-p ortalaması, eşit
      ağırlık); 1018 ortak null altında geçişli sûre sayısı (ikili gösterge; mid-p 0,5'e yığılır). 1042: ana istatistik m ≥ 4 pencere oranı;
      en uzun "her ayet farklı" koşusu betimleme; uygun sûre n ≥ 4 ve ≥ 4 sınıf (kol başına); kayıttaki "uzunluk eşli sûrelerle
      karşılaştırma" yalnız betimleme.
    - **(o) 1042 — Bakara'nın dışlanması — kullanıcı: "a".** (Açık nokta 9.) Seçenekler: (a) md. 66a ilkesi: sûre 2 ana kol dışında;
      duyarlılıkta içeride ama 2:196–203'ü içeren pencereler sayılmaz · (b) sûre 2 ana kolda, yalnız o pencereler maskelenir · (c) sekiz ayet
      diziden çıkarılır. Karar (a). k = 3 / 5 betimleme (66e emsali), eşik m = k.
    - **(p) T2 hüküm dili ve "kırılgan" — kullanıcı: "a".** (Açık nokta 18.) Seçenekler: (a) yalnız global eşik (0,05/1040): "desteklendi /
      desteklenmedi"; ana kol eşiği geçip bir duyarlılık kolunda etki işareti değişir ya da eşik kaybolursa "kırılgan" (md. 27(14), 28g);
      yalnız her adayın "duyarlılık" kolları tetikler, "betimleme" kolları tetiklemez · (b) etiket yok · (c) bütün duyarlılık kolları da eşiği
      geçmedikçe "desteklendi" denmez. Karar (a).
    - **`ONKAYIT_U08.md` sürüm 0'ın 23 açık noktası KAPANDI** (66i–p; 3, 4, 5, 6, 21 → 66i). Sıradaki: sürüm 1 → denetçi → betik (yapay kip) →
      dondurma (Seviye 3) → tek koşu (Seviye 3).
    - **(q) Sürüm 1'de bulunan yeni açıklar (`ONKAYIT_U08.md` §12, 9 nokta) — toplu onay — kullanıcı: "evet".** Matematikçi eğilimleriyle:
      **YENİ-1** md. 66j-22 (r. tur mid-p, gözlenen dahil 420.000 çekime karşı) 114 ve 1042'ye de uygulanır · **YENİ-2** betimleme kollarında
      alt sınır pencereye uyarlanır (114: n ≥ pencere + 1 ve ≥ eşik sınıf; 1042: n ≥ k ve ≥ k sınıf) · **YENİ-3** 427 / 466 betimlemesi:
      sûre tablosu (H_s log2, sınıf sayısı, baskın pay, n_s) + log2 entropinin log n_s'ye doğrusal regresyon artığı, 20, 21, 23'ün artık sırası;
      p yok · **YENİ-4** 509 kol 1 adı "sûre 24 içeride", sayı koşuda yeniden sayılır · **YENİ-5** 6+ betimleme kolları aday başına metindeki
      sırayla numaralanır; analitik betimlemeler numara almaz · **YENİ-6** ayrı `tablolar/elenenler_u08.json` · **YENİ-7** 1018 göstergesine
      n_s − L ≥ 3 koşulu eklenir (66f(a)'nın devamı); sağlamayan sûre / çekim 0 · **YENİ-8** 1042 kol 1: karıştırma sûre 2'nin bütün
      dizisiyle, maske yalnız sayımda · **YENİ-9** 1042 betimlemeleri: "her ayet farklı" koşusu = sınıf tekrarlanmayan en uzun bitişik dizi;
      uzunluk eşli karşılaştırma = n_s'si en yakın ±2 sûrenin oran ortalamasıyla fark, p yok.
    - **(r) Sürüm 2'de bulunan açıklar (`ONKAYIT_U08.md` §13, 3 nokta) — toplu onay — kullanıcı: "evet".** Matematikçi eğilimleriyle:
      **S2-1** mevcut bir kolun çekimlerinden türeyen betimlemeler (509 sûre başına mid-p, Σz, NPC-Fisher; keşif sûrelerinin tek başına
      değerleri; 114 / 1042 sûre başına mid-p) numara almaz, kaynak kolun çekimlerini aynen kullanır · **S2-2** 1018 kol 6: L ≥ 5,
      n_s − L ≥ 5, uygunluk n_s ≥ 10; kol 7: L ≥ 3, n_s − L ≥ 3, n_s ≥ 6, gösterge = koşunun sınıfının önceki kısımdaki payı < 0,10 ·
      **S2-3** 1042 kol 1: sûre 2'nin oranı = maskelenmemiş pencerelerde m ≥ 4 olanlar / maskelenmemiş pencere sayısı; sûre 2'nin n_s ve
      "≥ 4 sınıf" sayımı bütün diziyle.
    - **(s) Denetim K1 — 1018 kol 2 — kullanıcı: "b".** (`notlar/denetim_okuma_sonu/rapor_U08_onkayit.md`, KOŞULLU GEÇER.) Denetçi (kâğıt
      üstü ispat): çift koruyan karıştırma son sembolü ve onun koşu sayısını korur; "son koşunun sınıfı önceki kısımda yok" = "o sınıfın tek
      koşusu var", her çekimde sabit → G* = G, p = 1; kol 2 duyarlılık olduğundan 1018 kendiliğinden "kırılgan" olurdu (66j-11'de yalnız
      "son sembol sabit" gösterilmişti). Seçenekler: (a) kol 2 betimleme · (b) kol 2 bağımsız permütasyon (sınıf sayıları korunur) · (c) kol 2
      kaldırılır. Karar (b): md. 57(3)'ten sapma (1018 duyarlılık null'u çift koruyan → bağımsız permütasyon); ön-kayıt §10'a.
    - **(t) Denetim K4 — 114 "pencereyi izleyen koşu" — kullanıcı: "a".** Pencerenin son ayeti ile sonraki ayet aynı sınıftaysa: (a) yalnız
      pencereden sonraki kısım sayılır (pencere ile koşu çakışmaz) · (b) maksimal koşunun tamamı. Karar (a). Keşifte (8:52 ب → 8:53 N) iki okuma özdeş.
    - **(u) Denetim kalan düzeltmeleri (K2, K3, K5, K6, C1–C15, aday 7 notu) — toplu onay — kullanıcı: "onaylı".** Rapor önerileriyle:
      **K2** `u08_sinif.py`'de NFC uygulanmaz; U+0653 `kafiye()` silmeleriyle aynı adımda silinir; ham kol `fs[0]` ile eşitlik doğrulaması ·
      **K3** mid-p = (#büyük + 0,5·#eşit) / 420.001, referans = gözlenen ∪ 420.000 çekim (gözlenen ve her tur için) · **K5** §10: 509'un bütün
      kolları betimleme → 509 kırılgan olamaz; dondurma kartında gösterilir · **K6** §6.0'a: 66j-12 / j-22 66c'yi istemeden görmüş yazarın
      eğiliminden; 509'a "ARANARAK BULUNDU"; 7, 114, 1018 "kayıtta etiket yok" · **C1** bootstrap: sûreler iadeli, mevcut çekimler, yeni
      permütasyon yok · **C2** md. 28g ikinci cümle U08'de uygulanmaz (ana kol geçmezse "desteklenmedi") · **C3** yönler: 114 / 509 / 1042
      gözlenen − null ort. < 0; 7 ρ < 0; 1018 G − null ort. > 0 · **C4** Σz, NPC-Fisher, runs tek satır formül, aynı 420.000 tur · **C5**
      uzunluk eşli = n_s'si en yakın 4 sûre, eşitlikte küçük sûre no · **C6** 1042 kol 6 ana uygunluk + ana null · **C7** 427 / 466 tabloları
      yalnız ana sınıfla · **C8** 1018 kol 6 / 7 ana null (döngüsel kaydırma) · **C9** "sûre 24 tek başına" kaynağı kol 1 · **C10** tohum
      tekilliği assert (sondaki sıfırlar atılınca), numpy sürümü raporda · **C11** yazarın teknik tamamlamaları dondurma kartında tek liste ·
      **C12** `kafiye()` satır 51–61 · **C13** §5'e md. 57(3) cümlesi · **C14** §6.1 iki cümle (66g sırası) · **C15** kol başına değişkenliği
      olmayan sûre sayısı raporlanır · **Aday 7 notu** koşudan önce: D_s–n_s ilişkisine yapısal etkiler (tavan, varyans) katkı yapabilir;
      sonuç "saflık ile uzunluk ilişkili" diye okunur; yorumun yeri kontrol korpusu (md. 53d).
    - Not (denetçi): `anahtar_denetim` 74 bozuk / taban 70 — fark YAPILACAKLAR'daki 4 BOZUK borcuyla örtüşür; bu belgeden değil.
    - **(v) S4-1 — 114 kol 6 / 7 ve 1042 kol 7 / 8'in null'u ve birleştirmesi — kullanıcı: "a".** Seçenekler: (a) hepsi ana null (çift
      koruyan) + md. 66h birleştirmesi (C6 ile aynı) · (b) yalnız sûre başına değerler, birleştirilmiş p yok. Karar (a); betimleme, payda dışı.
    - **(w) Y3 — 509 kol 2'de raporlananlar — kullanıcı: "a".** (`rapor_U08_onkayit_2.md`, KOŞULLU GEÇER; Y1, Y2 metin düzeltmesi olarak
      işlendi.) Seçenekler: (a) kol 2'de en uzun koşu ve runs ikisi de bağımsız permütasyona karşı mid-p (+ 66h birleştirmesi); runs tek yönlü
      "beklenenden az" · (b) yalnız en uzun koşu; runs yalnız gözlenen. Karar (a); betimleme, 509 kırılgan olamaz (66u K5). Okuma notu: fâsıla
      blok sürekliliği nedeniyle "az kuşak" beklenir. **`ONKAYIT_U08.md` açık noktası kalmadı → betik aşaması.**
    - **(x) 1018 ana null yanlılığı — kullanıcı: "A".** (`notlar/U08_BETIK_RAPORU.md`, yapay kip.) Bulgu: döngüsel kaydırma, sûre sonu
      etkisi olmayan ama blok yapılı (kalıcı Markov) yapay dizilerde α = 0,05'te %31 ret veriyor (önceden rastgele döndürülmüş veride 0,025):
      kesim noktasındaki blok ikiye bölünür, bir parçası "önceki kısım"a düşer → null göstergesi yapay olarak 0'a çekilir; 66j-11'deki
      "baş–son yapay komşuluk" zararsız bir sınır değil. Seçenekler: (a) matematikçi döngüyü hesaba katan düzeltilmiş bir null tasarlar ve
      aynı yapay sınamada kalibrasyon (~0,05) gösterilir; kalibre olmazsa (b); md. 57(3)'ten sapma · (b) 1018 betimleme (payda 4 p; doğrulama
      kontrol korpusu) · (c) aynen + uyarı. Karar (a) (kalibre olmazsa (b)).
    - **(y) 1018 null seçimi — kullanıcı: "N2".** (`U08_BETIK_RAPORU.md` § 1018 null düzeltmesi; `betikler/u08_1018_null_deneme.py`; ölçüt
      sınamadan önce yazıldı: blok yapılı S1'de α = 0,05 ret ≤ 0,075.) α = 0,05 ret oranları S1 / S3 / S5: N0 (mevcut) 0,305 / 0,070 / 0,975 ·
      N1 0,300 / 0,065 / 0,980 · **N2 0,015 / 0,035 / 0,050** · N3 0,000 / 0 / 0,015. Güç (%10 ekim, global eşik): N2 0,835 · N3 0,040 (N3'ün en
      küçük p'si 2^−d, d veriye bakmadan bilinemez; md. 27(13) ile çelişebilir). Not: yazarın sınamadan önce yazdığı öncelik sırası (gözlenen
      değişmesin > varsayım > güç) harfiyen N3'ü seçerdi; yazar sırayı sonuçtan sonra değiştirmedi, seçim kullanıcıya bırakıldı.
      Karar **N2**: gözlenen ve null aynı döngüsel uzayda; L = kesimi içeren döngüsel koşunun kesimden geriye kalan parçası, koşunun kesimden
      sonraki parçası "önceki kısım"da sayılmaz, sınıf döngüsel dizide tek koşu olmalı; döngüsel değiştirilebilirlik altında kesin, durağan
      süreçte yaklaşık. **Sapma (md. 57(3), 66f, 66m):** sûre aynı sınıfla başlayıp bitiyor ve o sınıf başka yerde yoksa gözlenen gösterge
      N2'de 1 (eski tanımda 0). 1018 kol 1, 3, 4, 6 aynı null'u alır; kol 7 "önceki kısım" = kesimi içeren döngüsel koşunun dışındaki ayetler,
      payda n − L; kol 2 (bağımsız permütasyon, 66s) değişmez. Raporda "baş–son yapay komşuluk" cümlesi yerine N2'nin H0'ı yazılır.
    - **(z) Betik raporu AÇIK 1–8 — toplu onay — kullanıcı: "Evet".** (`U08_BETIK_RAPORU.md`; betikteki seçimler aynen.) **1** aday 7
      bootstrap: null ort. / sd özgün 420.000 etiket permütasyonundan; tekrarlı sûrede çekimler yeniden kullanılmaz · **2** 7 Fisher-z GA
      se = 1/√(S−3) · **3** 114 (sûre 8) ve 1042 (sûre 2) keşif sûresinin tek başına değeri kol 1 çekimlerinden; tek yönlü p ve mid-p birlikte ·
      **4** 1042 uzunluk eşli havuz: kol 0 uygun sûreleri, kendisi hariç · **5** 7'de keşif sûrelerinin sırası: kol 1 (114 sûre) içinde D_s'ye ve
      n_s'ye göre artan ortalama sıra · **6** rastgele akış tüketim sırası (`CHUNK = 30.000`, çağrı sırası) betikle birlikte donar · **7** 114
      kol 6/7, 1018 kol 6/7, 1042 kol 6/7/8 öteki ayarları ana koldan (ana sınıf, keşif sûresi dışarıda, ana null) · **8** 1042 kol 6 yönü üst
      kuyruk (beklenenden uzun).

67. **U08 betik denetimi sonrası (2026-12-07 sabah; `notlar/denetim_okuma_sonu/rapor_U08_betik.md`, KOŞULLU GEÇER) — kullanıcı: "onaylı".**
    - **(a) S5-1:** 1018 kol 2'de (bağımsız permütasyon) gösterge md. 66y'nin döngüsel (N2) tanımıyla hesaplanır; kolda değişen tek etken
      null'dur (md. 27(14c)); md. 66y'deki "kol 2 değişmez" null'u anlatır. Denetçi: tutarlı.
    - **(b) K1:** `--kos` koşudan önce donmuş parmak izlerini `tablolar/u08_parmak.json`'dan okuyup karşılaştırır, tutmazsa durur: U08 betikleri,
      `u08_sinif.json`, `ONKAYIT_U08.md`, `veri/kuran_veri.json`, `betikler/defter.py`, md. 56h'deki beş T2 girdisi; numpy sürümü assert (2.5.3).
    - **(c) K2:** ön-kayıt §9 doldurulur (SHA'lar, numpy 2.5.3, Python 3.13.18, `CHUNK = 30.000`, `U08_BETIK_RAPORU.md`, 1018 deneme betiği ve çıktısı).
    - **(d) K4:** §0.1'e: "eşiği geçer" = p ≤ 0,05/1040; null sd ve bootstrap kovaryansı ddof = 0.
    - **(e) Bayat metinler:** betik başlığı sürüm notu, ön-kayıt §0 "Sıra" satırı; 1018 kol 7 pay (R(j) dışı) / payda (n − L) asimetrisi raporda bir cümle.
    - Sonra: denetçi kısa teyit → dondurma kartı (Seviye 3) → tek koşu (Seviye 3).

68. **U08 DONDURMA (2026-12-07 sabah) — kullanıcı: "a".** Seviye 3. Denetimler: `rapor_U08_onkayit.md`, `rapor_U08_onkayit_2.md`,
    `rapor_U08_betik.md` (KOŞULLU GEÇER), `rapor_U08_betik_2.md` (GEÇER). Seçenekler: (a) dondur · (b) dondurma, bir noktayı yeniden aç ·
    (c) bekle. Karar (a). Dondurulanlar (zincir: bu madde → parmak dosyası → 11 dosya):
      `tablolar/u08_parmak.json` 2b9af5870594f1239e8417ce17ea5dcdf0df1a1bc67da22839d8988b5b9bacb9
      `notlar/ONKAYIT_U08.md` af66013306394d435a6a2fb3091e9403bb48ff74c0a9fac8162a672a53fe7b05
      `betikler/u08_kontrol.py` 3916f4c8ea4feec50de1d9af275829c419f9f9bdd346f755fb964dcd1997d315
      `betikler/u08_sinif.py` c075c379d65b9716b12afa5fd75c5abb07dbd195efcd409187e7f2fc33468705
      `tablolar/u08_sinif.json` 435cddba29cbfac051c057191fd2ebbcc2f19fe5750c053841d81191f6eec23f
    Parmak dosyasındaki öteki girdiler: `veri/kuran_veri.json`, `betikler/defter.py`, U.json, t2_triyaj, t2_t3_ekleri, aday_bulgular,
    m_adaylar (11 SHA, `kos_kip()` koşudan önce denetler; numpy 2.5.3). Ana testler 7, 114, 509, 1018, 1042 (payda 5 p; eşik 0,05/1040);
    427, 466 yalnız betimleme; 509 kırılgan olamaz. Sapmalar: md. 65, 66k, 66s, 66y. Körlük: md. 66c (509, 12 sûre ham değer). Not:
    `u08_kontrol.py` satır 3'teki sürüm notu tarihsel (doğru not satır 5). Bu dosyalar artık değişmez; değişiklik yalnız sapma kaydıyla.
    Tek koşu ayrı Seviye 3 kararıdır.

69. **U08 tek koşu (2026-12-07 sabah) — kullanıcı: "a".** Seviye 3. Seçenekler: (a) koş · (b) bekle, yeni oturumda · (c) koşma. Karar (a).
    Komut: `U08_KOSU_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/u08_kontrol.py --kos` (depo kökünden; numpy 2.5.3, Python 3.13.18).
    Oturum kotası: 1 / 1. Koşu sonrası bağımsız denetim.

70. **U08 koşu sonucu ve sonraki adım (2026-12-07) — kullanıcı: "bu oturumu kapat diğer oturumda devam edeceğiz fakat öncesinde kriptolog
    oturumunda işlerim olacak, sonrasında yeni açacağım oturumda mukatta tam denetim şeklinde yapılacak".**
    - **Koşu sonucu (md. 69; koşu sonrası denetim `rapor_U08_kosu.md` GEÇER):** beş ana test **desteklenmedi** — 7 p 0,2516 · 114 p 0,6680 ·
      509 p 0,1889 · 1018 p 0,9355 · 1042 p 0,4056 (eşik 0,05/1040); 427 / 466 koşulmadı (md. 66i); kırılgan uygulanmaz. Keşif sûreleri dahil
      (kol 1): 0,293 / 0,485 / 0,239 / 0,870 / 0,364. Global eşiği geçen yalnız bağımsız permütasyon kolları (1018 kol 2, 509 kol 2 —
      fâsılanın bilinen blok yapısı; md. 66w öngörüsü). Sonuç Kur'an içidir (md. 53d); "desteklenmedi" ≠ "örüntü yok". Yan bulgu: sûre 20'nin
      keşifteki "4 sınıf"ı md. 65 medde açığı + 20:1 mukattaa kaynaklı (ana tanımla 2 sınıf).
    - **Mukattaa tam denetimi:** kullanıcı sorusu (koşu sonucu görüldükten sonra): "dışlanan mukattaları eklesek ne olur". Hiçbir kolda geri
      eklenmemişti (md. 66l). Ayrı bir oturumda **tam denetim** (permütasyonlu, mukattaa dahil kol) yapılacak; etiket "koşu sonrası, aranırken;
      betimleme; payda dışı; U08 hükmünü değiştirmez". Mukattaa ana sınıfları (yapısal, `u08_sinif.json`): N 15 (2, 3, 26, 28, 29–32, 40–46:1),
      ص 7:1 ve 19:1, H 20:1, س 36:1, ق 42:2. Tasarım (hangi kollar, ana / ham sınıf) o oturumun ilk kararıdır.
    - **U08'in resmî kapanışı** (ONKAYIT §17 sonuç bölümü, ELENENLER kaydı, aday durumları) mukattaa denetiminden sonra.
    - Sıra: önce kullanıcının kriptolog oturumu (paralel; depo çakışmasına dikkat — `git pull --rebase`), sonra mukattaa denetimi, sonra
      kalan 23 aile (U01–U24, U08 hariç) + tartışmalı 26 + TEKIL 657, T5–T7.

## 2026-12-06/07 — Kriptolog tur 3 kararları (paralel kriptolog oturumu; önce md. 67 olarak yazılmıştı, U08 oturumunun md. 67–70'iyle çakışmasın diye 71'e kaydırıldı) (rapor `notlar/KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md` §4)

71. Kullanıcı soruları "tek tek" yanıtladı (2026-12-06 22:11 sonrası):
    - **(a) Kartlar (Seviye 2) — kullanıcı: "Yalnız K-3".** K-3 ön-kayıt hazırlığına gider; K-4 ve K-5 "bekliyor"da kalır.
      Aday no / set adı ön-kayıt açılırken kullanıcıya ayrıca sorulur.
    - **(b) K-3 + H1-k2 (Seviye 2) — kullanıcı: "Evet, tek ön-kayıt".** H1-k2 (md. 59, 60a) K-3 ile tek ön-kayıtta birleşir; açık ön-kayıt
      kotasında tek yer tutar. md. 60a körlük notu (ONKAYIT_h1_kontrol §9.4b) birleşik ön-kayda aynen girer. Aile 2 dışı (md. 58b).
    - **(c) Gizli mesaj test programı (Seviye 3) — kullanıcı: "Aşama 0 şimdi".** Ayrı aile: **Aile 3** (payda kuralı md. 58b; T2 1040
      paydasına girmez). Aşama 0 = taban kararları + yalnız sentetik metinde güç analizi (rapor T14: gömülü mesaj bulunabiliyor mu);
      gerçek korpus koşuları T2 sonrasına. Kontrol korpusu şartı (md. 53d) geçerli: sonuçlar "Kur'an içi" etiketlenir.
    - **(d) Metin tabanı / alfabe (Seviye 3) — kullanıcı: "Rasm-2 + iskelet".** Harf düzeyi testlerde ana taban rasm-2 (28 tip, hemze / elif
      birleşik); noktasız iskelet rasm duyarlılık kolu. Kaynak alan `ar_saf` (besmele yok); BOM (1:1, U+FEFF) ve harfsiz tokenlar
      (vakıf işaretleri, ۞, ۩) atılır. Dönüşüm tablosu Aşama 0'da yazılır, sonuçlara bakılmadan donar.
    - **(e) ELS ve sayısal kod (Seviye 2) — kullanıcı: "Tek sıkı ön-kayıt".** Kalıcı dışlama YOK. ELS tek bir sıkı ön-kayıtla sınanabilir:
      aranacak sözcük listesi dış kaynaktan ve önceden, atlama aralığı / alfabe / metin tabanı önceden sabit, null = harf karıştırması +
      Markov yüzey metni, tek koşu. Sentetik demoda rastgele dizide sözcük başına ≈127 eşleşme görüldüğü ön-kayda girer. Aile 3 içinde.
      "19" türü sayı çakışması araması bu kararla açılmaz (rol kartı: sayı kodu avcılığı yasak).
    - **(f) `nuzul.json` (Seviye 3) — kullanıcı: "Kontrol korpusuyla birlikte".** Doğrulama öne alınmaz; metin_tarihci kontrol korpusu
      aşamasında yapar. O zamana kadar nüzul sırası modeli (katalog M-4) ve nüzule dayanan testler kurulmaz.
    - **(g) Rastgele eşleşik havuz kuralı (Seviye 2) — kullanıcı: "Matematikçi ayrıca önersin".** Kriptoloğun üç boyutlu önerisi
      (tür + ayet-varlık ±%25 + DP ±0,05) ve mevcut ¼×–4× bandı kabul edilmedi; matematikçi kart yazar, karar sonra. K-3/H1-k2 ön-kaydı
      bu karar verilmeden donmaz. (EKIP_MASASI açık madde 2 bu kararla matematikçiye geçti.)
    - **(h) Körlük notları (rapor §3.3).** Keşifte görülenler ilgili ön-kayıtlara zorunlu not olarak girer: `ar_saf` tek-harf sıklıkları →
      Aile 3 / T1; `fs` sınıf marjinalleri → U08 ön-kaydı; `ilt_yon` ve `edim` marjinalleri → K-4 (açılırsa).
    - **(i) Eşleşik havuz yöntemi (md. 71g'nin devamı; KART matematikci-1) — kullanıcı: "Kriptolog eşleştirmesi".** Seçenekler: A kriptolog
      (tür + ayet-varlık ±%25 + DP ±0,05; havuz lafız / Rab / hitap = 0 / 0 / 19) · B ¼×–4× bandı (18 / 51 / 84, çoğu edat) · C tabakalı en
      yakın k = 39 · D regresyon artığı (381, ortak) · E ortak hedef v* seyreltmesi (matematikçi önerisi, v* = 40 → K = 196). Karar A.
      Matematikçinin itirazı kayda: DP ölçü 1'in yakın akrabası, sabitlenirse ölçü 1 yapı gereği null'a itilir; kök DP / lemma DP farkı
      medyan 0,046 (±0,05 tolerans birim hatası mertebesinde).
    - **(j) Boş havuz — kullanıcı: "Bant genişlesin, K ≥ 20".** A kuralı lafız ve Rab'da boş kaldığı için bant, merkez başına önceden yazılmış
      adımlarla en az 20 lemma çıkana dek genişler (matematikçi kestirimi: lafız ×9,3, Rab ×3,8, hitap ×1,25). Eşleşmenin gevşemesi ön-kayda
      yazılır. v*, havuz sınıfı ve lafız dışlaması soruları (E'ye bağlıydı) bu kararla düştü; aktörlerin aileye girip girmeyeceği açık.
    - **(k) Hedef K — kullanıcı: "Matematikçi yeniden hesaplasın".** Sorun: en küçük p = 1/(K+1); K = 20 → 0,048, 9 test (3 ölçü × 3 merkez)
      Bonferroni eşiği 0,0056 → hiçbir test anlamlı çıkamaz. Seçenekler (K ≥ 179 geniş bant · K ≥ 20 yalnız betimleme · test sayısı azalsın,
      ör. ölçü 1 × 3 merkez, K ≥ 59) için matematikçi A kuralı altında bant genişlikleri ve havuz büyüklüklerini hesaplar; karar sonra.
    - **(l) Genişletme kuralı (KART matematikci-1 ek) — kullanıcı: "DP tavanı 0,10".** Yalnız ayet-varlık bandı genişler (k'inci adım
      t_v = 0,25·1,25^k, log-simetrik); DP bandı en fazla ±0,10 (lemma düzeyi DP); tür şartı hiç gevşemez; havuz v ≥ 20, isim + fiil.
      Bu tavanla lafız en çok 31, Rab en çok 27 lemmaya ulaşır.
    - **(m) Test hücreleri — kullanıcı: "Hitap test, lafız/Rab betimleme".** Test ailesi = hitap × 3 ölçü (eşik 0,05/3 = 0,0167, K ≥ 59,
      kestirim ×5,1). Lafız ve Rab K ≥ 20 ile "betimleme, eşleşme zayıf" raporlanır, hüküm cümlesi yazılmaz. Kullanıcıya açıkça
      bildirildi: H1-k2'nin konusu olan lafız merkezi bu kararla teste girmez (birleşik K-3/H1-k2 ön-kaydında lafız kolu betimleme).
    - **(n) Lafız tabakası — kullanıcı: "İsim".** Lafız (morph'ta PN) betimleme kolunda cins isim tabakasında eşleşir; gerekçe ön-kayda
      (PN tabakasında anlamlı bantla K = 20'ye ulaşılamıyor).
    - **(o) Aktörler — kullanıcı: "Betimleme, aile dışı".** v ≥ 20 olan 16 aktör yalnız betimlenir (aileye girerse 57 test → K ≥ 1139;
      evren 381 lemma).
    - Havuz kuralı kararları tamam (71g → 71i–o). Sıradaki: K-3/H1-k2 birleşik ön-kayıt taslağı; havuz listesi yalnız kovaryat okuyan ayrı
      betikle üretilir, SHA + tohum ölçüm hesaplanmadan donar (Seviye 3, kullanıcı).

## 2026-12-07 — K-3 / H1-k2 ön-kayıt açık noktaları (`notlar/ONKAYIT_K3_H1k2.md` sürüm 1 §15; denetim `rapor_K3_onkayit_1.md` GEÇER)

72. Kullanıcı açık noktaları tek tek yanıtlıyor:
    - **(a) AÇIK-2 ayet evreni — kullanıcı: "Ham ana".** Seçenekler: (a) tekil 6133 ana, ham 6236 kol 1 · (b) ham ana, tekil kol 1 · (c) ham ana,
      tekil yalnız betimleme. Matematikçi eğilimi (a) (H1 / H1-k2 sürekliliği; nakarat tekrarları ölçü 3'ü ve Rab'ı mekanik etkiler — 55:13 Rab v 866 → 822).
      Karar (b): ham 6236 ana, tekil 6133 kol 1. Hitap havuzu K = 61 (ham); tekilde أَيّ'nin hitap havuzuna girmesi (AÇIK-6) ana kolu etkilemez.
    - **(b) AÇIK-1 hitap tanımı — kullanıcı: "(d) Yâ'sız + harfsiz nidâ".** Dilbilimci önerisi (d) = okuyucu kuralı (VOC + أَيّ sonrası münâdâ +
      يَٰبَنِىٓ ءَادَمَ; 5 Allâhümme içeride) + **M1** yâ'sız أَيُّهَا (LEM:أَيّ + ACC + ATT|SUFF ه, VOC yok; 10 ayet: 4:133, 12:46, 12:70, 15:57,
      24:31, 36:59, 39:64, 51:31, 55:31, 56:51) + **M2** harfsiz Rab nidâsı (VOC'suz LEM:رَبّ + ACC + PRON|SUFF 1P/1S; önceki kelime fiil / إِنّ
      olan 25:21, 35:34 ve yâ'lı رَبِّى mef'ûl/bedel 6 kelime — 5:72, 5:117, 6:15, 19:47, 19:48, 72:20 — dışarıda); M1 ve M2 mekanik, donmuş kod.
      El kalıntısı (≈5–8 kelime: 12:29, 12:101, 3:26 مَٰلِكَ, 39:46 فَاطِرَ, 44:18) ana tanıma girmez, betimleme notu. Kestirim: hitap 515 → ≈632
      kelime, 363 → ≈459 ayet; hitap–Rab ortak kelime 2 → 99 (merkez–merkez örtüşmesi, havuzu etkilemez). Öteki seçenekler: (a)+M1 ana, M2
      duyarlılık · (a) aynen · (c) Allâhümme hariç (dilbilimci: nahve aykırı, md. 37 ile çelişir). Sonuç: havuz, AÇIK-6 örtüşme listesi ve
      AÇIK-12 kalite ölçütü yeni tanımla yeniden üretilir (§4.3); dondurmadan önce M1/M2 isabeti denetçinin kör örneklemiyle sınanır
      (dilbilimci önerisi).
    - **(c) AÇIK-3 ölçü 1 — kullanıcı: "(a) md. 71 aynen".** T1 = c² ana; havuz md. 71l aynen (DP ≤ 0,10). Seçenekler: (b) yalnız ölçü 1'de DP şartı
      kalkar (md. 71i/l'den sapma, Seviye 3) · (c) ρ̂ ana. Gerekçe (eşli yapay kalibrasyon, 12 derlem, aynı merkezler): üst uçta eşikte ret DP'li 0,011
      ↔ DP'siz 0,062, ayrışan 14 merkezin 14'ü yalnız DP'siz havuzda reddeder; geçerli olan "c² + DP eşleşmesi birlikte" (denetim rapor_K3_onkayit_1
      not 3: §5.1'deki "seyreltmede değişmez" cümlesi buna göre nitelenecek). ρ̂ ve z1 betimleme. Sapma yok.
    - **(d) AÇIK-4a ölçü 2 tanımı — kullanıcı: "(a) Taslak tanım".** D = merkez ayetlerinde (merkez kelimeleri çıkarılmış) farklı içerik lemması
      sayısı; null = ayet göstergesinin sûre × uzunluk üçlüğü hücrelerinde permütasyonu; T2 = log(D / ort D_null). Öteki seçenekler: (b) konfigürasyon
      modeli (derece dışı nicelik + yeni kalibrasyon gerekir) · (c) ölçü 2 betimleme.
    - **(e) AÇIK-4b ölçü 2 yönü — kullanıcı: "(a) Üst yön".** Tek yönlü, üst (merkez daha çok farklı bağlamda). Öteki seçenekler: (b) alt (kalıplaşmış bağlam;
      2:21 türü) · (c) betimleme. İki yönlü olanaksız (§2).
    - **(f) AÇIK-5 ölçü 3 — kullanıcı: "(a) Sûre içi aralık".** T3 = sûre içi log-aralık, sûre içi permütasyon, yön üst (daha kümeli); kriptolog kartındaki
      Weibull β (küresel Poisson) betimleme. Öteki seçenekler: (b) Weibull β + küresel null ana (ölçü 1 ile örtüşür) · (c) ikisi ana (m = 4, K ≥ 79 → olanaksız).
      Not: yapayda ölçü 3 bütün merkezlerde hafif liberal (0,067).
    - **(g) AÇIK-6 merkez–havuz örtüşmesi — kullanıcı: "(d) Kurucu lemma çıkar + düş".** Kalıbın kurucu lemmaları (أَيّ, بُنَىّ; آدَم zaten aktör)
      havuz dışı; kalan örtüşen lemmalarda (ham: قَوْم 49, ناس 20, ذُو 7, رَسُول 3, سَماء / كافِر / نار / نَفْس 1'er ortak kelime) hitap kelime konumları
      havuz göstergesinden düşülür; havuz üyeliği özgün kovaryatlarla kurulur (denetim rapor_K3_onkayit_1 not 1). Taslak K 61 (ham). Öteki seçenekler:
      (a) olduğu gibi · (b) yalnız düşme, kurucu lemmalar havuzda · (c) örtüşen lemmalar çıkar (K 53 → test olanaksız). Kural md. 72b'nin yeni hitap
      tanımıyla yeniden üretilen havuza aynen uygulanır.
    - **(h) AÇIK-7 lafız dışlaması — kullanıcı: "(a) Ana kolda yok".** Ana kolda hiçbir ölçüde lafız dışlaması yok; dışlamalı kol (kol 2, evren ¬A, §5.4)
      betimleme. Öteki seçenekler: (b) kol 2 duyarlılık (kırılgan tetikler) · (c) ana kolda var (lafız merkezi tanımsız). Gerekçe: dışlama hitap
      ayetlerinin büyük kısmını düşürür, merkezin kendisini değiştirir (md. 60a).
    - **(i) AÇIK-8 kırılgan tetikleyici — kullanıcı: "(c) Hiçbiri".** Hiçbir duyarlılık kolu "kırılgan" etiketini tetiklemez; bütün kollar (kol 1 tekil
      evren, kol 5 morfoloji düzeltme dahil) yalnız betimleme olarak raporlanır. Matematikçi eğilimi (a) yalnız kol 1 idi. Öteki seçenek: (b) kol 1 + kol 5.
    - **(j) AÇIK-9 Rab tanımı — kullanıcı: "(a) 975 ana + 2 kol".** Ana 975 kelime (md. 64 tablo aynen); kol 3 R-k1 (Allah dışı 11 çıkar, `gonderge2` öncelikli)
      ve kol 4 R-k2 (+ tartışmalı 2) betimleme. Öteki seçenekler: (b) R-k1 ana · (c) yalnız ana. Örnek 12:42 عِندَ رَبِّكَ "efendinin yanında".
    - **(k) AÇIK-10 morfoloji tabanı — kullanıcı: "(a) Ham morph.txt".** Ana kol ham `veri/morph.txt` (H1 sürekliliği); `morph_duzeltme.json` üst katmanı
      kol 5, betimleme (md. 72i). Fark 1 kelime (4:105 رَأَى → أَرَى).
    - **(l) AÇIK-11 çözünürlük — kullanıcı: "(a) Kabul".** K = 61 (ham) ile 3 ölçüde eşiği (0,05/3) yalnız r = 0 geçer; r = 1 için K ≥ 40m − 1 = 119
      gerekir, hitap en çok 62–64. Ön-kayda açıkça yazılır. Öteki seçenekler: (b) K tavana · (c) 2 ölçüye inmek (ikisi de kazanç sağlamaz).
    - **(m) AÇIK-12 kalite ölçütü — kullanıcı: "(c) Girer, tutmazsa sana dönülür".** Ölçüt ön-kayda girer: havuzun |ΔDP| medyanı ≤ 0,10 ve havuzun
      ≥ %33'ü v'de merkezin 2 katı içinde (taslak ham %36, |ΔDP| 0,05). Havuz son tanımla (md. 72b) üretildiğinde tutmazsa, ölçüm yapılmadan kullanıcıya
      dönülür. Öteki seçenekler: (a) tutmazsa otomatik betimleme · (b) girmez, yalnız rapor.
    - **(n) AÇIK-13 betimleme kapsamı — kullanıcı: "(a) Üçü de".** Evren görünümü (v ≥ 20 isim + fiil, 381 lemma) + 16 aktör + işlev negatif kontrolü;
      hepsi payda dışı betimleme (§9). Öteki seçenekler: (b) yalnız aktörler · (c) hiçbiri.
    - **(o) AÇIK-14 regresyon kolu — kullanıcı: "(a) Betimleme olarak var".** H1-k2'nin özgün önerisi (§9.5) betimleme kolu olarak kalır; lafız / Rab için
      dışdeğerleme notuyla. Öteki seçenek: (b) yok.
    - **(p) AÇIK-15 adlar — kullanıcı: "Aile 4 · EK_merkez · 1043".** Aile 4 (payda kuralı md. 58b; Aile 2 = T2, Aile 3 = gizli mesaj programı md. 71c);
      aday seti **EK_merkez** (ekip keşif kartları için yeni önek); aday no **1043**. Aday kaydı `bulgular/aday_bulgular.json`'a ön-kayıt dondurulurken girer.
    - **(q) T13 md. 28g ikinci cümlesi (Seviye 3, usul) — kullanıcı: "(b) Hayır, md. 28g aynen".** U08'in md. 66u kararı (28g'nin ikinci cümlesini
      uygulamamak) Aile 4'e TAŞINMAZ; md. 28g ("ana analizde geçemeyip bir kolda geçen sonuç da 'kırılgan' etiketi alır") ilke olarak aynen geçerli.
      Yönetici çelişki notu: md. 72i ile hiçbir kol kırılganı tetiklemiyor → 28g'nin bu ön-kayıtta pratik etkisi yok. Soru: (a) ikisi de kalsın ·
      (b) 72i düzelsin, kol 1 iki yönde tetiklesin · (c) kol 1 + kol 5. **Kullanıcı: "(a) İkisi de kalsın".** Sonuç: 28g ilke olarak kayıtlı, 72i
      aynen; ana kol geçmezse hüküm "desteklenmedi", bütün kollar betimleme.
    - **(r) Teknik tamamlamalar T1–T12, T14, T15 (ONKAYIT §15.2) — kullanıcı: "Onaylı".** Toplu onay; T13 ayrı (72q). Metinde uygulandığı gibi.
    - Açık noktalar tamam (72a–r). Sıradaki: matematikçi sürüm 2 (kararların işlenmesi; md. 72b hitap tanımı M1/M2 ile havuz, örtüşme listesi ve
      kalite ölçütünün yeniden üretimi; md. 72a ham ana; denetim rapor_K3_onkayit_1 not 1 ve 3 metin düzeltmeleri; C4–C6), M1/M2 isabeti için
      denetçinin kör örneklemi, sürüm 2 denetimi; kalite ölçütü tutmazsa kullanıcıya dönülür (72m). Ardından dondurma (Seviye 3) kullanıcıya.
    - **(s) AÇIK-S2-1 hitap havuzu (ONKAYIT sürüm 2 §6.1, §15.3; denetim rapor_K3_onkayit_2 GEÇER) — kullanıcı: "(b) M2 betimleme koluna".**
      Sorun: md. 72b tanımıyla (okuyucu + M1 + M2) hitap havuzu DP ≤ 0,10 altında en çok 46 (ham) / 48 (tekil) < 59; okuyucu + M2 en çok 50, okuyucu + M1
      tam 59 (denetçi bağımsız saydı). Seçenekler: (a) yalnız hitapta DP tavanı 0,13 → K 61 (md. 71l'den sapma, kalibre edilmedi) · (b) hitap = okuyucu
      + M1, M2 betimleme kolu → K 59, v-2kat %39, |ΔDP| 0,054 · (c) test ailesi 2 ölçü (eşik 0,025) → K 40 (md. 71m değişir) · (d) hitap da betimleme.
      Karar (b): **md. 72b değişir** — ana hitap tanımı = okuyucu kuralı + M1 (yâ'sız أَيُّهَا; Allâhümme içeride); M2 (harfsiz Rab nidâsı, 97 kelime /
      89 ayet; kör denetimde 97/97 nidâ) ana tanımdan çıkar, ayrı betimleme kolu olarak raporlanır. Bilinen risk (denetim N1): K tam sınırda (59), havuz
      lemmalarından biri ölçülemezse (NaN) test "koşulamadı"ya düşer. 12:46 يُوسُفُ (harfsiz münâdâ) el kalıntısı betimleme notuna eklenir.
    - **(t) Teknik tamamlamalar T16–T19 (ONKAYIT sürüm 3 §0.1, §15.2; denetim rapor_K3_onkayit_3 GEÇER, hepsi Seviye 2) — kullanıcı: "Onaylı".**
      T16 M1'de أَيُّهَا sonrası münâdâ da hitap kelimesi · T17 25:21 ve 35:34 sabit listeyle dışlanır ("önceki kelime fiil" mekanik kuralı 2:286 dahil
      10 gerçek nidâyı düşürürdü) · T18 kol 7 (M2) ana havuzu kullanır · T19 ölçü 3'ün "< 5 sûre içi aralık" NaN koşulu ölçümden önce konum sayımıyla
      denetlenir, tutmazsa havuz betiği durur (hitap havuzunda en az 29).
    - Dondurmadan önce kalan işler: §13.3 gerçek veri yükleyici + karıştırılmış gerçek iskelet denemesi (kol 7 ve 72g düşmesi dahil); yapay kalibrasyonun
      son betikle yeniden üretilip eşitliğinin gösterilmesi (denetim 3); denetim 3 metin düzeltmeleri (§9.6, §10.2, §10.5); betik denetimi; dondurma
      (Seviye 3, kullanıcı).
    - *Yönetici düzeltme notu (72f'ye; karar değişmez):* md. 72f'de kullanıcıya bildirilen "yapayda ölçü 3 bütün merkezlerde hafif liberal (0,067)" bilgisi
      bir betik hatasından geliyordu (ölçü 3'ü tanımsız 332 yapay merkez reddedilmiş sayılmış). Betik denetimi K1 düzeltmesinden sonra yeniden üretimde
      doğru değerler nominal: α 0,05'te 0,039, eşikte 0,011 (ONKAYIT sürüm 5 §12; `ciktilar/k3/yapay_kalibrasyon.json` fddaeea5…). Kullanıcıya bildirildi.
    - **(u) T21 MC payı formülü (ONKAYIT sürüm 5 §7, §15.2; denetim rapor_K3_betik_2 GEÇER, Seviye 2) — kullanıcı: "Onaylı".** pay = (T_m − T_max) /
      √(sd_m² + sd_max²); MC sd ölçü 1 sd₀/(√P·p̄²), ölçü 2 sd_D/(√P·μ_D), ölçü 3 sd_Ḡ/√P. Yalnız betimleme; hüküm kodu okumaz. Öteki seçenek: pay olmasın.

73. **K-3 / H1-k2 DONDURMA (2026-12-07) — kullanıcı: "(a) Dondur".** Seviye 3. Denetimler: `rapor_K3_onkayit_0.md` … `_3.md`, `rapor_K3_betik.md`,
    `rapor_K3_betik_2.md` (GEÇER). Seçenekler: (a) dondur · (b) bekle · (c) dondurma. Karar (a). Dondurulan: Aile 4, set EK_merkez, aday 1043; 3 test
    (hitap × ölçü 1 c² sûre yayılımı / ölçü 2 birlikte-geçiş üst / ölçü 3 sûre içi log-aralık üst), ham 6236, hitap = okuyucu + M1 (535 kelime / 373 ayet),
    havuz K = 59, eşik 1/60 (yalnız r = 0), hüküm dili desteklendi / desteklenmedi ("eşleşik rastgele lemmalardan ayırt edilemedi") / koşulamadı; lafız ve
    Rab betimleme; kırılgan yok (72i); Kur'an içi (53d); körlük kısmen bozuk (§10). Dondurma adımları ONKAYIT §13.4 a–g; parmak dosyası ve SHA'lar aşağıya
    (73a) eklenecek. Gerçek veride tek koşu ayrı karar (Seviye 3).
    - **(a) Dondurma kaydı (ONKAYIT §13.4 b–f; matematikçi uyguladı, yönetici SHA'ları bağımsız denetledi: 18 kayıt, uyuşmaz 0).**
      `tablolar/k3_parmak.json` SHA256 **db4e410a142ac40f1a6d8d91a6ea4b639029a74559a2ffb71188acb6b58d999a**. 15 yol (ilk 16): k3_olcum.py d6ee662487752acc ·
      k3_havuz.py 8033ce0c4b05550c · k3_havuz_kural.py 4b3d4e950da85e66 · k3_hitap.py 480b3e09aa6d0172 · ONKAYIT_K3_H1k2.md c0544a70921ea5cf ·
      k3_havuz.json 32dd05bdd2ef9945 (= taslak, cmp) · k3_hitap_kelimeleri.json 64bb054ea0429b87 · aday_bulgular.json b80a270bcf262d99 (aday 1043, set
      EK_merkez) · defter.json b856c3cf6cdb5bc2 · morph.txt 742bfac59941b2cb · morph_duzeltme.json 67fb51c684e72913 · rab_gonderge.json abbaa369bcbdd54c ·
      esma_listesi.json 19fb1b12d6745b1c · aktor_tablosu.json b8755d995a00e252 · nakarat_katmani.json e77b7c407f5dc31a. Referans çıktılar: yapay_kalibrasyon
      fddaeea5…, iskelet_denemesi 4919e601…, parmak_sinama 4f6f8d9a…. Kuru kapı denetimi: onaysız → durdu; onaylı + `devam` sınaması → kapı geçildi, gerçek
      akış çağrılmadı, `k3_sonuc.json` / `k3_ara.json` yok. Not: `k3_olcum.py` başlığındaki "DONDURULMADI" sözcüğü tarihsel (betik SHA'sı referans çıktılara bağlı).
    - *Yazım notu (md. 76; denetim `rapor_K3_kosu.md` C1):* yukarıdaki satırda `aktor_tablosu.json` öneki "b8755d995a00e252" yazılmış; doğrusu
      **8b755d995a00e252** (ilk iki hane yer değiştirmiş). Parmak dosyası doğruydu, koşu onu kullandı; hata yalnız bu kayıttaydı.

74. **K-3 / H1-k2 tek koşu (2026-12-07) — kullanıcı: "(b) Bekle, yeni oturumda".** Seviye 3. Seçenekler: (a) koş · (b) bekle, yeni oturumda · (c) koşma.
    Karar (b): ön-kayıt dondurulmuş hâlde (md. 73a, parmak db4e410a) bekler; koşu yeni oturumun ilk işi olarak kullanıcıya yeniden sorulur. Kapanış notu
    `notlar/OTURUM_2026-12-07_2_KAPANIS.md`.

## 2026-12-07 (3) — K-3 / H1-k2 tek koşu

75. **K-3 / H1-k2 tek gerçek koşu (2026-12-07) — kullanıcı: "(a) Koş".** Seviye 3. Seçenekler: (a) koş · (b) bekle · (c) koşma. md. 74'ün beklettiği koşu.
    Koşu öncesi denetim (yönetici): `sha256sum tablolar/k3_parmak.json` = db4e410a142ac40f1a6d8d91a6ea4b639029a74559a2ffb71188acb6b58d999a (md. 73a ile aynı);
    parmaktaki 15 yol yeniden hashlendi, uyuşmaz 0; ortam python 3.13.18 · numpy 2.5.3 · scipy 1.18.1 · PYTHONHASHSEED 0; `k3_sonuc.json` / `k3_ara.json` yok.
    Komut ONKAYIT §13.5: `K3_KOSU_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/k3_olcum.py --kos`. Ardından denetçi koşu sonrası denetimi; hüküm dili §8.
    Oturum kotası: bu oturumun tek gerçek koşusu.

76. **K-3 / H1-k2 sonucunun kaydı (2026-12-07) — kullanıcı: "(a) Tam kayıt".** Seçenekler: (a) tam kayıt (md. 76 + ONKAYIT §16.2 + md. 73a yazım notu +
    aday 1043 durumu) · (b) yalnız sonuç · (c) beklet. Koşu: 15:30:43–15:41:43, 659 sn, çıkış 0; `ciktilar/k3/k3_sonuc.json` = `k3_ara.json`
    SHA256 8b06768b189a3fb3724fa159e1b0b39b4df2748bd0785b84799dc9dad9ea1862; ekran `k3_kosu_ekran.log` adb54e9e…. Koşu sonrası denetim
    `notlar/denetim_okuma_sonu/rapor_K3_kosu.md` **GEÇER** (K yok; C1 md. 73a yazımı, C2 betik cümle biçimi; N1–N8 not); denetçi 42 hücrenin hepsini bağımsız
    yeniden hesapladı, uyuşmaz 0.
    - **Hüküm (ana kol, hitap × kol 0; eşik 1/60, K_eff 59, NaN / koşulamadı yok) — hepsi Kur'an içi (md. 53d), körlük kısmen bozuk (§10):**
      - Ölçü 1 (sûre düzeyi fazla-yayılım, c²): r 6 / 59, p 7/60 ≈ 0,117 — **desteklenmedi**. "Hitap, ölçü 1'de eşleşik rastgele lemmalardan ayırt edilemedi."
        Δ 0,501 [%95 GA 0,468; 0,551], std etki 1,44, yüzdelik 0,898, MC payı −155,7.
      - Ölçü 2 (birlikte-geçiş derecesi): r 8 / 59, p 9/60 = 0,150 — **desteklenmedi**. "Hitap, ölçü 2'de eşleşik rastgele lemmalardan ayırt edilemedi."
        Δ 0,082 [0,056; 0,105], std etki 1,16, yüzdelik 0,864, MC payı −59,9.
      - Ölçü 3 (sûre içi aralık kümelenmesi): r 19 / 59, p 20/60 ≈ 0,333 — **desteklenmedi**. "Hitap, ölçü 3'te eşleşik rastgele lemmalardan ayırt edilemedi."
        Δ 0,049 [0,017; 0,078], std etki 0,26, yüzdelik 0,678, MC payı −164,9.
    - **Betimleme (hüküm yok):** lafız (medyan v oranı 0,127; K 25) sıra 6 / 9 / 22 — ölçü 1 doğrulayıcı değil, ölçü 3 körlük kısmen bozuk (§10.3);
      Rab (medyan v oranı 0,271; K 23) sıra 11 / 13 / 18. Hitap betimleme kolları (r, ö1/ö2/ö3): kol 1 6/6/19 · kol 2 11/18/15 · kol 5 6/6/19 · kol 7 (M2 dahil)
      10/6/19. Hiçbir kol "kırılgan" üretmedi (md. 72i). Eşiği geçen hücre 0 / 42.
    - "Desteklenmedi" ≠ "hitap merkez değil" / "eşdeğer": hitabın üç ölçüdeki değeri havuzun üst yarısında, ama eşleşik 59 lemmanın hepsinden yüksek değil.
    - Kayıt: ONKAYIT §16.2 sonuç satırı (yalnız §16.2 değişti, diff ile; ONKAYIT ve `aday_bulgular.json` SHA'ları bu yüzden artık parmakla tutmaz — beklenen,
      koşu sonrası kayıt); aday 1043 durumu "TEST EDİLDİ — DESTEKLENMEDİ"; md. 73a'ya yazım notu (C1). C2: kayıtta betiğin cümlesi değil, yukarıdaki §8 cümleleri kullanılır.

## 2026-12-07 (3) — Aile 3 Aşama 0 (rapor `notlar/AILE3_ASAMA0_rapor.md`; denetim `rapor_aile3_asama0.md` GEÇER; commit 6002766)

77. **Aile 3 dönüşüm tablosu (K-A3-1, Seviye 3) — kullanıcı: "(b) Önce metin_tarihçi".** Seçenekler: (a) aynen dondur · (b) önce metin_tarihci dört açık
    noktayı denetlesin, gerekirse taslak 2, sonra dondurma yeniden sorulur · (c) Aşama 1 ön-kaydına kadar beklesin. Taslak `tablolar/aile3_donusum_taslak.json`
    (af38fa17…; 70 tip, tablo dışı 0, rasm-2 28 tip). Açık noktalar: ـٔ kürsüsü (يَسْـَٔلُونَ) · sözcük ortası ى (ٱلتَّوْرَىٰةَ) · 37:130 إِلْ يَاسِينَ birimi
    (ar_saf iki token / morph tek kelime; 77.430 / 77.429 farkının tek yeri) · ۦ işaretli harfin rasmda yazılmaması (إِبْرَٰهِۦمَ). Tablo DONDURULMADI.
    - **(a) İskelet konum kuralı (K-A3-1 alt soru, Seviye 3; md. 71d'nin parçası) — kullanıcı: "(a) Konumlu, 18 sınıf".** Seçenekler: (a) konumlu 18 sınıf
      (ن ي ق sözcük sonunda ayrı) tek iskelet kolu · (b) tek sınıf 15 · (c) ikisi de kol (çatal +1). Örnek 2:3 يُنفِقُونَ: konumlu BBFFWN / tek BBFFWB.

78. **Aile 3 Aşama 1 test seçimi (K-A3-2, Seviye 3; md. 71c'de onaylı §2.8 programından usul değişikliği) — kullanıcı: "(a) Yalnız T3 test".** Seçenekler:
    (a) yalnız T3 test; T4h / T4s betimleme, T4 test olarak Aşama 3'e (kontrol korpusu) · (b) §2.8 aynen T4 + T3 · (c) T3 + T15 test, T4 betimleme.
    Gerekçe (sentetik, `ciktilar/aile3/t14_guc.json`): T3 öz-vekil null'da kalibre (yanlış alarm 0,05 / 0,07); T4h öz-vekil null'da geçersiz (gömme yokken
    0,72 / 1,00). Açık uyarı kayda: gerekçe sonuç görüldükten SONRA konmuş 0,80 güç eşiğine dayanır ("aranırken bulundu"); eşik Aşama 1 ön-kaydında önceden
    yeniden tanımlanır (denetim N5); öz-vekil vekil boyu gözlenen metin boyuna eşitlenir (N2). Ön-kayda girecek güç cümlesi taslağı: "T3'ün null sonucu yalnız
    ≥ %5 bitişik periyodik blok (periyot ≤ 25) ve atlama ≤ 25 olan ≥ %10 eşit aralıklı gömmeyi dışlar (sentetik güç; dil-eşli yük denenmedi)."
    Aşama 1 ön-kaydı dönüşüm tablosu dondurulmadan açılmaz (md. 77).

79. **Aile 3 dönüşüm tablosu DONDURMA (K-MT-1, Seviye 3; md. 77'nin yeniden sorulan sorusu) — kullanıcı: "(a) Taslak 2 donsun".** Seçenekler: (a) taslak 2
    donsun · (b) donsun + ـٔ → ي imlâ kolu (çatal +1) · (c) KFGQPC karşılaştırması (K-MT-2) bitene kadar beklesin. Dayanak: metin tarihçisi denetimi
    `notlar/AILE3_metin_tarihci_denetimi.md` (dört açık noktada eşlemeler Hafs / Medine rasmıyla uyumlu); taslak 2 yalnız gerekçeler + konumlu iskelet sabit (md. 77a);
    rasm-2 ve iskelet akışları taslak 1 ile bayt bayt aynı (kriptolog + yönetici bağımsız). Dondurulan: rasm-2 (28 tip) ana taban, konumlu iskelet (18 sınıf)
    duyarlılık kolu; sözcük birimi 37:130 iki token (rasm birimi; morph ölçülerinde tek kelime). Dondurmadan sonra her değişiklik sapmadır (Seviye 3).
    - **(a) Dondurma kaydı (yönetici; tek Python adımı).** `tablolar/aile3_donusum.json` = `aile3_donusum_taslak.json` (cmp) 2853580ddc97265037e76a5f43fa11ccad75429503810e118faaddb52c3ff683.
      `tablolar/aile3_parmak.json` SHA256 **61097225c38df9f697e86e6cb58189a6b22ce133dfa1735d2e2be3ac36374ac2** (4 yol: aile3_donusum.json 2853580ddc972650 · aile3_taban.py
      1ab258a59a7a458f · kuran_veri.json 64f9f07d28ae0eee · morph.txt 742bfac59941b2cb).
      Akış SHA'ları (dondurma anında yeniden doğrulandı): rasm-2 3821491d… · konumlu iskelet 9bc5c619…. Not: json içindeki "TASLAK 2 — DONDURULMADI" sözcüğü tarihseldir
      (içerik cmp ile taslakla aynı tutuldu). Açık kalan: K-MT-2 (KFGQPC karşılaştırması, Seviye 3, dış kaynak) kullanıcıya sorulacak.

80. **`ar_saf` – KFGQPC Hafs karşılaştırması (K-MT-2, Seviye 3, dış kaynak) — kullanıcı: "(a) Karşılaştır".** Seçenekler: (a) KFGQPC + sürümlü Tanzil metni yeni
    dizine; ayet ayet yalnız rasm-2 dizgi eşitliği; farklı ayetler konum + iki biçimle; sıklık yok, `veri/` değişmez · (b) indirme yok, Aşama 1 ön-kaydına bilinen
    sınır · (c) kontrol korpusu aşamasına ertele. Dönüşüm tablosu md. 79 ile donmuş; karşılaştırma yalnız metin tabanını ilgilendirir, tabloyu değiştirmez.
    Kaynağa ağ üzerinden erişilemezse kullanıcıdan yükleme istenir.

81. **K-MT-2 ikinci kaynak (Seviye 3, dış kaynak) — kullanıcı: "(b) Başka resmî kanal".** Seçenekler: (a) GitHub kopyası ibnhazm/KFGQPC ("resmî değil, ikincil")
    · (b) başka resmî kanal (Kompleks'in Windows yazılımı nashr.qurancomplex.gov.sa ya da siteye sonradan gelecek dosya; kullanıcı indirip yükler) · (c) yalnız Tanzil
    yeterli. Bağlam: KFGQPC geliştirici sayfasında Hafs metin dosyası "henüz yok" uyarısı veriyor (kullanıcı, 2026-12-07). Tanzil kolu tamam
    (`notlar/KMT2_tanzil_karsilastirma.md`, 8e01a7e: 117 ayet farklı; 13 ilk ayette `ar_saf`'ta eksik harf; 3 sözcük sınırı; 12:39 / 12:41 diş).
    Üçüncü taraf kopyalar kullanılmaz; resmî dosya gelene kadar metin tabanı düzeltmesi sorulmaz.
    - **(a) Windows yazılımı denemesi (yönetici kaydı, 2026-12-07).** Kullanıcı yükledi: `setup.exe` 32a96eca… (552.448 B), `SetupProject.msi` 29cc5212… (142.848.512 B).
      Sitedeki parmak izi (16E7DC5E…E28A) indirilen ilk dosyaya ait olmalı; açılmış iki dosyayla eşleşmiyor, resmîlik SHA ile doğrulanamadı. Program çalıştırılmadı;
      MSI / CAB yalnız arşiv olarak açıldı (134 dosya: sayfa yazı tipleri, PNG, PDF belgeler, XSLT, .NET kütüphaneleri). Düz Unicode Kur'an metni (UTF-8 / UTF-16,
      SQLite, XML) BULUNAMADI; metin büyük olasılıkla `Library.LibraryBLL.dll` (41 MB) içinde kodlu / sıkıştırılmış. Tersine mühendislik yapılmadı (lisanslı yazılım).
      Sonuç: bu kanal kullanılamaz; md. 81'e göre resmî dosyanın siteye gelmesi beklenir. Tanzil kolu (`KMT2_tanzil_karsilastirma.md`) geçerli.

82. **K-MT-2 ikinci kaynak olmadan devam (Seviye 3; md. 81'i değiştirir) — kullanıcı: "tamam bunsuz devam edelim".** Bağlam: resmî KFGQPC Hafs metin dosyası sitede yok;
    denenen üç dosya kullanılamadı (Windows yazılımı: metin düz değil, md. 81a; `hafs-nastaliq-0.10.zip` 56543ae7…: Hint-Pakistan imlâsı, Medine rasmı değil;
    `alfont_com_uthmanic_hafs_v22.ttf`: yalnız yazı tipi, üçüncü taraf). Yönetici yorumu (md. 81 seçenek (c) ile aynı): karşılaştırma yalnız Tanzil Uthmani 1.1 ile sürer;
    tartışmalı yerler (2:181, 8:6, 13:37 sözcük sınırı; 12:39 / 12:41 diş) "tek dış kaynakla" etiketiyle metin tarihçisine gider; 13 ilk ayetteki eksik harfler için
    metin tabanı düzeltmesi ayrıca kullanıcıya Seviye 3 olarak sorulur. Üçüncü taraf kopyalar yine kullanılmaz; resmî dosya ileride çıkarsa karşılaştırma eklenir.

83. **Metin tabanı düzeltmesi — sûre ilk ayetleri (K-MT-3, Seviye 3; md. 79 sapma kaydı) — kullanıcı: "(b) Kural: tüm ilk ayetler".** Seçenekler: (a) yalnız 13 ayet
    `ar`'dan besmelesiz · (b) kural: bütün ilk ayetlerde `ar_saf` = `ar` eksi besmele (ham dizgisi değişen 50 ilk ayet; rasm-2 sonucu (a) ile aynı, ayrıca silinen işaretler
    ve 8:1, 76:1 kürsüsüz hemze geri gelir) · (c) bütün metin Tanzil 1.1. Dayanak: `notlar/KMT2_metin_tarihci_degerlendirme.md` (02159fd): hata alquran.cloud'da değil,
    `ar_saf`'ı üreten adımda (besmele ayıklarken U+06D6–06ED işaretleri, ۟ / ۠ işaretli harfler ve ـٔ silinmiş; 13 ayette 25 harf eksik). Yönetici bağımsız doğruladı:
    ilk ayetler dışında `ar` = `ar_saf` (1:1, 9:1 dahil); 13 ayette rasm-2(`ar`) = rasm-2(Tanzil 1.1). Morph doğru → lemma / kök ölçüleri etkilenmez; etkilenen harf akışı
    (Aile 3, harf sayımları, Mod C). Uygulama: `veri/` değişmez; `tablolar/metin_duzeltme.json` üst katmanı (kayıt başına tam ayet, eski SHA, kaynak, md.) + salt okur yükleyici;
    md. 79 donmuş tablo değişmez; eski akış SHA'ları (3821491d…, 9bc5c619…) "md. 79 ham kolu" olarak kalır, yeni parmak ayrı dosyada. Aile 3 Aşama 1 ön-kaydından önce.
    - **(a) 12:39 / 12:41 diş (K-MT-4, Seviye 3) — kullanıcı: "(a) Dişsiz ana + dişli kol".** Seçenekler: (a) dişsiz (Tanzil 1.1 يَـٰصَـٰحِبَىِ) ana akış, eski dişli
      biçim duyarlılık kolu · (b) dişsize düzelt, kol yok · (c) dokunma, bilinen sınır. Gerekçe: صاحب'ın öteki 7 yerinde iki metin de dişsiz; Medine baskısı birinci elden görülmedi.
    - **(b) بعدما / بعد ما (K-MT-5, Seviye 3) — kullanıcı: "(a) Değiştirme".** Seçenekler: (a) bitişik kalır, Tanzil bölmesi bilinen sınır · (b) Tanzil'e göre ayır ·
      (c) bitişik ana + ayrık kol. 2:181, 8:6, 13:37; harf akışı aynı, fark yalnız sözcük sınırı; morph ile hizalı. Sözcük düzeyi bir ölçü ön-kayda girerse yeniden düşünülür.

## 2026-12-07 (3) — Okuma 2 temelleri (ekip masası tur 1 sentezi: `notlar/ekip_masasi/okuma2_tur1/SENTEZ.md`, c2ecb7d)

84. **Okuma 2 temel kararları (Seviye 3, usul).** Ortak ön şart (bütün uzmanlar): okumadan önce md. 83 uygulanır, türetilmiş alanların üretici betikleri depoya girer, kayıt şeması donar.
    - **(a) Amaç — kullanıcı: "(a) Yeni sürüm + kör uyum".** Seçenekler: (a) düzeltilmiş metinle, merkezden bağımsız yeni şemayla kör okuma; ilk okumayla uyum yan ürün ·
      (b) yalnız kör tekrar (güvenilirlik) · (c) önce kayıt denetimi, kör okuma sonra.
    - **(b) Kapsam — kullanıcı: "önce a daha sonra tüm metin, okuma kapsamı, kuran ne anlatıyor, kendi anlatısında kavramlar neler, hangi uçlara dokunuyor her tanım kuran a dayalı olacak şekilde".**
      Seçenekler: (a) önce tek sûre pilot, sonra karar · (b) tabakalı örneklem ~800 ayet · (c) tüm metin. Yönetici okuması: önce pilot (tek sûre), ardından 6236 ayetin tamamı;
      okumanın içerik kapsamı (1) Kur'an ne anlatıyor, (2) kendi anlatısında kavramlar neler, (3) hangi uçlara (kutuplara / sınırlara) dokunuyor; her tanım Kur'an'a
      dayalı (metin içi tanım; dış sözlük ya da dış kuram tanımı birincil olmaz). Bu, şema tasarımının yönlendirici ilkesidir; ayrıntısı şema ön-kaydında kullanıcıya sorulur.
    - **(c) İnsan etiketleyici — kullanıcı: "(a) Ben etiketlerim".** Seçenekler: (a) kullanıcı ~60 ayet etiketler · (b) kullanıcının seçeceği biri · (c) olmasın.
      Amaç: aynı model ailesinden okuyucuların uyumu şişirmesine karşı insan kontrolü; kod kitabı ve örneklem önceden, matematikçi hazırlar.

85. **Okuma 2 açık kararları 1–12 (plan taslağı `notlar/OKUMA2_PLAN_taslak.md`; kullanıcıya tek tek soruldu, 2026-12-07 gece).**
    - **(a) Pilot sûre (Seviye 2) — kullanıcı: "(a) 37 Saffât (182 ayet)".** Seçenekler: (a) 37 Saffât · (b) 12 Yûsuf · (c) 55 Rahmân.
    - **(b) Meal tabanı (Seviye 3, dış kaynak) — kullanıcı: "(b) Diyanet karşılaştırma kolu".** Seçenekler: (a) ilk okumanın meali taban · (b) kör okumada yeni meal üretilir,
      Diyanet (dış kaynak) depoya alınıp karşılaştırma kolu olur · (c) sıfırdan yeni meal, dış karşılaştırma yok. Diyanet dosyası gerekirse kullanıcı yükler.
    - **(c) İ'râb borçları 968 / 1038 (Seviye 3, `morph_duzeltme`) — kullanıcı: "(c) Önce tam tarama".** Seçenekler: (a) şimdi düzelt · (b) morph'a dokunma, `irab_islev`
      alanı · (c) dilbilimci bütün sâlim müennes çoğul ve gayr-i munsarif vakalarını tarar, liste gelince tek kararla düzeltilir (Evre 0).
    - **(d) 23:87 / 23:89 P0 (aday 487) — kullanıcı: "(a) Kapat".** Seçenekler: (a) Tanzil 1.1 tanıklığıyla kapanır (Hafs'ta لِلَّهِ; merfû okuyuş başka kıraat notu)
      · (b) kaynakla doğrulayıp kapat · (c) açık kalsın. P0 KAPANDI; `TAM_OKUMA_SONU_LISTESI.md` "Kaynak soruları" maddesi kapanır.
    - **(e) Körlük düzeyi (Seviye 3, usul) — kullanıcı: "(a) Kurallar açık, kayıtlar gizli".** Seçenekler: (a) genel kurallar ve kod kitabı görünür; ilk okumanın ayet
      kayıtları ve araç çıktıları gizli · (b) tam kör · (c) açık.
    - **(f) Ayrışmada hakem (Seviye 3) — kullanıcı: "(b) Dilbilimci önerir, ben onaylarım".** Seçenekler: (a) hepsine kullanıcı karar verir · (b) dilbilimci önerir, toplu
      paket hâlinde kullanıcı onaylar; iki kod da kayıtta kalır · (c) hakem yok.
    - **(g) Gece çalışmasında temsilci (Seviye 3, usul) — kullanıcı: "(a) Geçici Seviye 1 onayı".** Seçenekler: (a) temsilci gece Seviye 1 onaylar; onaylar "geçici",
      sabah ilk iş listelenir, kullanıcı tek sözle geri alabilir; gece en az iki uzman kaydı görür; gece gerçek koşu / dondurma yok, `main`e ve KARARLAR'a yazılmaz ·
      (b) gece yalnız "bekliyor" kaydı.
    - **(h) Sabah kararlarının geliş biçimi (Seviye 3, usul) — kullanıcı: "(b) Toplu paket + önemliler tek tek".** Seçenekler: (a) tek tek · (b) küçük farklar tek
      pakette, meal / kök / tanım farkları tek tek; sabah en çok 3 kart · (c) yalnız uyum eşiği altındaki bloklar.
    - **(i) Kozmik mercek ve fizik (Seviye 3) — kullanıcı: "modern bilim ile eşleştirme değil ama karşılaştırma yapabiliriz, buna göre kayıt tutalım".** Seçenekler:
      (a) fizik yorumu hiç yazılmasın · (b) ayrı dosyada, "desteklemeyen yan" satırıyla · (c) ayet kaydında ayrı satır. Yönetici okuması: ayet ile modern bilim
      "eşleştirilmez" (ayet şunu söylüyor / bilim bunu buldu denmez; `ONKAYIT_mercekler.md` §1 yasağı korunur), ama **karşılaştırma** kaydı tutulur: yapısal benzerlik ve
      farklar, ayrı bir karşılaştırma kaydında, "karşılaştırma — eşleştirme değil" etiketi ve benzemeyen yan satırıyla; okuma kaydına karışmaz. Kayıt biçimi şema turunda
      (Evre 1) kullanıcıya sorulur; kozmolog rol kartı buna göre güncellenir. Tetik: donmuş lemma listesi, yıldızdan bağımsız; "kaçırılan" alanı şema turunda.
    - **(j) Kontrol metninden kör parça (Seviye 3, dış kaynak) — kullanıcı: "(c) Okuma 2 sonunda ayrı tur".** Seçenekler: (a) pilotla birlikte · (b) hayır, yalnız
      kontrol korpusu aşamasında · (c) Okuma 2 sonunda ayrı tur, ayrı ön-kayıtla. Amaç okuyucu etkisini ölçmek; Kur'an'a özgülük iddiası kurmaz (md. 53d).
    - **(k) Karşılaştırma hattı (Seviye 3) — kullanıcı: "(a) Simetrik otomatik hat".** Seçenekler: (a) Kur'an da aynı otomatik çözümleyiciden geçer; QAC yalnız aracın
      hata ölçüsü · (b) QAC + düzeltmeler ↔ otomatik, hata payı kolu.
    - **(l) Kıraat ve nüzûl kaynakları (Seviye 3, dış kaynak) — kullanıcı: "(b) Kıraat şimdi, nüzûl sonra".** Seçenekler: (a) ikisi de Evre 0'da · (b) kıraat bayrağı için
      kaynak (en-Neşr temelli liste) Evre 0'da; nüzûl alanı Okuma 2'de boş, kontrol korpusu aşamasında doğrulanır · (c) ikisi de sonra.
    - **(m) Takip ve anlatım — kullanıcı: "(a) Hepsi".** Seçenekler: (a) sûre sonu sade özet + karar kartlarında "Sade: bu seçim neyi değiştirir?" satırı + her sabah betikle
      güncellenen özel pano · (b) yalnız pano · (c) oturum sonu özet. Kullanıcının ayrıca isteği: "benim süreci takip edebileceğim bir web sayfası, her gün sabah bana
      bekleyen kararlar sorulur ve sonraki adımlara geçilir" → sabah zamanlanmış görevi kurulur.
    - **(n) Kayıp fizikçi mercek metinleri — kullanıcı: "(b) Kayıp olarak kapat".** Seçenekler: (a) yeniden üretilsin · (b) kayıp olarak kayda geçer; Okuma 2'deki kozmik
      karşılaştırma kaydı yerini alır · (c) eski sürümlerde ara. YAPILACAKLAR P2 / A4 fizikçi maddesi kapanır.

86. **12:39 / 12:41 kodlaması (Evre 0 karar 1, Seviye 3, metin tabanı; denetim `rapor_evre0.md` C-A1) — kullanıcı: "(b) Proje kodlamasına çevir".** Seçenekler: (a) Tanzil biçimi
    (يَـٰصَـٰحِبَىِ, iki tatvîl) kalsın, bilinen sınır · (b) aynı rasm, tatvîlsiz proje kodlaması (يَٰصَٰحِبَىِ; öteki صَٰحِب yerleriyle tutarlı) · (c) ikisi de kol.
    Rasm-2, iskelet ve ritim etkilenmez; yalnız kod noktası sayan ölçüler (harf, bits) bu iki ayette değişir. Uygulama: `tablolar/metin_duzeltme.json` K2 kayıtları,
    `aile3_parmak_2.json` ve `taban_kunyesi.json` yeniden üretilir; `metin_taban.py --denetim` yeniden koşulur; denetçi denetimi. Kararı bu (gece başlayan) oturum aldı.

## 2026-12-08 — Sabah kararları (zamanlanmış sabah oturumu; kartlar AskUserQuestion ile tek tek soruldu)

87. **Sabah kartları 1–3 ve Evre 0-B / 0-C birleştirmesi.** (Önce yanlışlıkla md. 86 numarasıyla itildi; aynı anda çalışan öteki oturum md. 86'yı 09:07'de yazmıştı → 87'ye kaydırıldı.)
    - **(a) 12:39 / 12:41 tatvîl kodlaması — bu oturumda da soruldu, kullanıcı: "(b) Kendi kodlamamız".** Aynı karar md. 86'da (öteki oturum) kayıtlı; yeni karar değil, teyit. Uygulama md. 86'daki gibi, tek oturumda yapılır.
    - **(b) Kıraat bayrağının ana kaynağı (Seviye 3, dış kaynak; `notlar/KIRAAT_KAYNAK_PLANI.md` §8) — kullanıcı: "(a) en-Neşr PDF + dijital".** Seçenekler: (a) en-Neşr
      (İbnü'l-Cezerî) PDF + sayfa numaralı dijital metin; dijital metin "resmî değil" etiketiyle çıkarım aracı, her kayıt PDF sayfasıyla doğrulanır · (b) yalnız *Mu'cemü'l-kırâ'ât*
      · (c) KFGQPC rivayet metinleri, yoksa ertele. Dosyaları kullanıcı yükler (ağ kapalı); baskı bilgisi henüz verilmedi.
    - **(c) Denetim tabanındaki eski gerçek hatalar (Seviye 2–3; `rapor_anahtar_taban.md` K-1 / K-2) — kullanıcı: "(b) Bilinen sınır + sınıflama".** Seçenekler: (a) şimdi
      onar, `varlik_katalog.json` yeniden üretilsin · (b) `zaman_of()` / `varlik_katalog` hataları "bilinen sınır" olarak etiketlenir, onarım Okuma 2'den sonra; hiç sınıflanmamış
      23 BOZUK için şimdi denetçi sınıflama turu · (c) eski araçlar kullanım dışı.
    - **(d) `evre0-calisma` dalının `main`'e alınması — kullanıcı: "Evet, main'e al".** İçerik: Evre 0-B üretici betikler (`betikler/uretim/`, rapor, keşif betikleri),
      Evre 0-C i'râb tam taraması (`betikler/irab_tarama.py`, `tablolar/irab_tarama_oneri.json` — yalnız öneri, `morph_duzeltme`'ye işlenmedi), denetim `rapor_evre0_BC_2.md`
      (yeniden denetim bbae469: B GEÇER, C GEÇER). Temsilci Seviye 1 saydı, kullanıcı yokken `main`'e yazmayı kullanıcıya bıraktı. İleri sarma, 41 yeni dosya.

88. **Kıraat listesinin çıkarım yolu (Seviye 2; md. 87b uygulaması) — kullanıcı: "Önce pilot: Saffât".** Bağlam: ketabonline 2878'den indirilen en-Neşr PDF'leri (ed-Dabbâ' / DKİ)
    taranmış görüntü, metin katmanı yok; sayfa no = basılı sayfa no; 23:89 c. 2 s. 329'da doğrulandı (`KIRAAT_KAYNAK_PLANI.md` §9). Seçenekler: (a) önce pilot — sûre 37'nin
    ferşi (c. 2 s. 356–361) taramadan iki okuyucu (metin tarihçi + denetçi) tarafından ayrı ayrı okunur, karşılaştırılır; kalan sûreler dijital metin bulununca · (b) bütün
    ferş (c. 2 s. 206–404) taramadan · (c) dijital metin gelene kadar ertele. Çıktı taslak liste olarak girer; `tablolar/kiraat_bayrak.json` ancak kullanıcı onayıyla (plan §3.5).

89. **Sabah 2. tur kartları (AskUserQuestion ile tek tek).**
    - **(a) İ'râb düzeltmesi (Seviye 3, `morph_duzeltme.json`; md. 85c taraması, `notlar/IRAB_TARAMA_968_1038.md`, denetim `rapor_evre0_BC_2.md` GEÇER) — kullanıcı:
      "(a) 246 kesin işlensin".** Seçenekler: (a) 246 kesin kayıt (968: 162 GEN→ACC; 1038: 40 ACC→GEN, 43 GEN→ACC, 1 NOM→ACC) morph adresiyle `morph_duzeltme.json`'a
      işlenir, `veri/morph.txt` değişmez; 9 tartışmalı ayrı listede kalır, sonra tek tek sorulur · (b) morph'a dokunma, ayrı `irab_islev` alanı · (c) (a) + ek gözlemdeki
      12 damme'li -ات GEN→NOM vakası. Örnek 37:114 وَهَٰرُونَ (عَلَىٰ'ya ma'tûf, mecrur; morph ACC).
    - **(b) K-U1 türetilmiş alanlar (Seviye 3; `notlar/URETIM_BETIKLERI_rapor.md` §8) — kullanıcı: "(a) Yeni türetilmiş katman".** Seçenekler: (a) aynı kurallar md. 83
      ana kol metnine uygulanır, dişli kol duyarlılık kolu; yeni dosya (ör. `tablolar/turetilmis_md83.json`, betik + girdi SHA'sı), `veri/` değişmez, eski alanlar ham kol ·
      (b) yalnız ritim ailesi · (c) yeniden üretilmesin, etkilenen ayetler bayraklansın. Örnek 98:1.
    - **(c) K-U2 `harf` tanımı (Seviye 3, tanım) — kullanıcı: "(b) Yalnız gerçek harfler".** Seçenekler: (a) eski tanım aynen, girdi md. 83 metni · (b) yalnız harfler
      (U+0621–063A, U+0641–064A, U+0671); durak / sıla işaretleri ve tatvîl dışarıda; kürsüsüz hemze, ۟'lu harf ve hançerî elif kuralını metin tarihçi yazar (kullanıcıya
      ayrıca gelir); eski tanım "harf_ham" adıyla kalır · (c) iki tanım iki kol. Örnek 8:1. Harfe dayalı alanlar (bits, sesli, fHz, p0110, ebced, mod19, harf_top, satir_*)
      bu tanımı izler; ayrıntı kuralı gelmeden K-U1 katmanında harf ailesi üretilmez.
    - Sıradaki tur: K-U3 (standart_arapca 13 ayet), Saffât kıraat taslağının kayda girişi, i'râb tartışmalı 9 vaka.
    - Uygulama notu (89a): `morph_duzeltme.json` 30 → 276 kayıt (SHA 67fb51c6… → 06577655…; `betikler/onarim_md89/irab_uygula.py`; denetim `rapor_md89a.md` GEÇER).
      K-3 / H1-k2 koşusu (md. 75) 30 kayıtlık katmanla alındı; `k3_parmak.json` eski SHA'yı taşır, yeniden üretim git geçmişindeki dosyayla yapılır.
      `aktor_tablosu.json` ve defter üst katmanı okumuyor: rol / i'râb alanları eski kalır (72 rol çifti, 221 ayet) — ayrı karar.

90. **`harf` ayrıntı kuralı — md. 89c'nin açılımı (Seviye 3, tanım; `notlar/HARF_TANIMI_taslak.md`, metin tarihçi; AskUserQuestion ile tek tek).**
    - **(a) Yazılıp okunmayan harfler (۟ / ۠ işaretli; ٱ) — kullanıcı: "(a) Yazı (rasm)".** Seçenekler: (a) işaretli harf 1, ٱ 1 (أُو۟لَٰٓئِكَ = 5) · (b) okunuş: 0 (= 4)
      · (c) (a) ana, (b) kol. Örnek 2:5.
    - **(b) Okunup yazılmayan harfler (ٰ hançerî elif; ۥ ۦ ۨ; ٓ medd; tenvin) — kullanıcı: "(a) Yazı (rasm)".** Seçenekler: (a) hepsi 0, ıvaz elifi 1 (إيلٰف = 4, إۦلٰف = 3)
      · (b) okunuş: 1 (5 ve 5) · (c) ara kol. Örnek 106:1–2.
    - **(c) Hemze — kullanıcı: "(a) Yazı (rasm)".** Seçenekler: (a) kürsülü hemze 1 (kürsü sayılır); ء, ـٔ, ٰٔ 0 (ءَادَمَ = 3) · (b) her hemze 1 (= 4; alan adı değişir)
      · (c) md. 89c kümesi harfiyen (ء 1, ـٔ 0; önerilmedi). Örnek 2:31. **md. 89c'deki "U+0621 dahil" ifadesi bu maddeyle değişir: satır üstü ء sayılmaz.**
    - Sonuç tanım: `harf` = yazılı (rasm) harf sayısı = U+0622–063A ∪ U+0641–064A ∪ U+0671 (açık kod noktası listesi); metin tarihçinin ölçümüne göre donmuş
      `aile3_taban.rasm2_tokenlar` uzunluğuyla ayet ayet eşit (ana ve dişli kolda EVET); üretim betiği bu eşitliği her koşuda denetler. Sabit kurallar (taslak §2):
      vakıf / sekte / ۞ ۩ / imâle-işmâm-teshîl işaretleri ve BOM 0; şeddeli harf 1; mukattaa yazıldığı kadar; ص üstü / altı sîn ve iklâb mîmi harf eklemez.
      Harf kimliği (`bits`, `ebced`) metindeki yazılı harften alınır. Eski tanım `harf_ham` adıyla kalır.

## 2026-12-08 — Mercek Oturum 21 (iş bölümü ve oturum adı)

91. **Oturum hatları ve kararların yeri (Seviye 3, usul).**
    - **(a) Oturum adı — kullanıcı: "bu başlıkta açacağımız tüm oturumlara tek bir isim ve devamı verelim, başlıklar kafa karıştırıcı oluyor".** Uygulama (yönetici):
      bütün oturumlar "Mercek Oturum NN"; NN `notlar/OTURUM_NO.txt`'ten (oturum başında artırılır, hemen commit + push); CLAUDE.md "Oturum başında" adım 0; eski
      sohbetler için önerilen ad "Mercek Arşiv · tarih · konu" (kullanıcı elle değiştirir).
    - **(b) Sabah hattı — kullanıcı: "sabah kararlarına bir şey yazmayacağım o 2. okumanın ana sohbeti eğer dolarsa yeni oturuma geçeceğim o sohbette kendine numara verecek".**
      Sabah oturumu Okuma 2'nin ana karar hattıdır; Okuma 2 kararları orada sorulur (md. 85h iş bölümü sürer).
    - **(c) Kripto hattının kararları — kullanıcı: "kripto için cevabım a".** Seçenekler: (a) kriptolog hattının (Aile 3 Aşama 1 ön-kaydı, K-4 / K-5, ELS) kararları o
      oturumda doğrudan kullanıcıya sorulur · (b) kuyruğa yazılır, sabah oturumu sorar. Yönetici eğilimi (a). Önlem: iki hat aynı dosyaya yazdığı için her KARARLAR
      yazımından önce `git pull`, ardından madde numarası yeniden denetlenir (md. 86/87 çakışması dersi).

## 2026-12-08 — Mercek Oturum 23 (sabah / Okuma 2 karar hattı), tur 1

92. **Tur 1 kartları (AskUserQuestion ile tek tek).**
    - **(a) Q-6 kıraat bayrağının zamanı (Seviye 3; `KUYRUK_okuma2.md` Q-6) — kullanıcı: "(a) Okuyucu görmez".** Seçenekler: (a) okuyucu görmez; bayrak okumadan sonra
      kuralla birleştirilir, liste olmayan sûrelerde `bilinmiyor`, okuma beklemez · (b) Okuma 2 liste tamamlanana kadar bekler, bayrak okuyucuya verilir · (c) okuyucu
      bayrağı görür. Örnek 1:4. Sonuç: `KIRAAT_KAYNAK_PLANI.md` §7'deki "kör okuyucuya verilebilir" cümlesi bu kararla düzeltilir.
    - **(b) Saffât kıraat taslağının kayda girişi (Seviye 3; plan §3.5; `notlar/kiraat/pilot37/UYUM.md`) — kullanıcı: "(a) Tabloya girsin".** Seçenekler: (a)
      `tablolar/kiraat_bayrak.json` açılır; iki okuyucunun ortak içeriği (20 madde + atıflar), `dogrulama: sayfada_dogrulandi` (iki okuyucu), tartışmalı etiketler şema
      kararına kadar iki okuyucunun etiketiyle birlikte · (b) taslak kalsın · (c) kalan sûreleri bekle. Örnek 37:12 عَجِبْتُ (Hamza, Kisâî, Halef).
    - **(c) K-U3 standart_arapca 13 ayet (Seviye 3; `URETIM_BETIKLERI_rapor.md` §8) — kullanıcı: "(a) Kural değeri".** Seçenekler: (a) bu 13 ayette de yeni katmanın
      (md. 89b) kural değeri; eski std değerler ham kolda, `deger_kaynagi` tarihî not · (b) ölçülerden dışla · (c) std değerler korunsun. Örnek 1:2.
      Uygulama: `tablolar/turetilmis_md83.json` bu ayetleri zaten kuralla hesaplıyor; yalnız `_meta`'ya md. 92c notu.

93. **Tur 2 kartları — kuyruk "sabah 1" (girdi betiğini kilitleyen üç Seviye 3; AskUserQuestion ile tek tek; `KUYRUK_okuma2.md`).**
    - **(a) Q-4 adres gösterimi (+ K-2) — kullanıcı: "(a) Yalnız birim_no".** Seçenekler: (a) sûre adı ve numaraları gizli, yalnız `birim_no` (tohumlu rastgele);
      s:a:k eşlemesi ayrı dosyada, okumadan sonra betikle; şablon ve dosya adlarında adres yok (K-2) · (b) ayet no görünür, sûre adı gizli · (c) tam adres. Örnek 2:5.
      Bilinen sınır: 182 uzunluk, açılış / fâsıla tanımayı sağlayabilir; tanıma `kaynagi_tanidi` ile beyan edilir.
    - **(b) Q-3 kör okuyucunun gördüğü morph (+ K-1) — kullanıcı: "(a) Ham morph".** Seçenekler: (a) ham `morph.txt`; i'râb taraması (md. 89a'nın 246 düzeltmesi)
      gizli altın küme; izin listeli paket, opak adres (`birim_no:k`); sonuç sayımları düzeltilmiş katmanla; çelişkide iki i'râb da yazılır · (b) `morph_duzeltme`
      uygulanmış morph · (c) ikisi yan yana. Örnek 8:2. **md. 85e daraltması (kullanıcı bu kartla onayladı):** md. 85e "(a) kurallar açık, kayıtlar gizli" kararında
      araç çıktıları gizliydi; ham morph bir araç çıktısı olarak okuyucuya açılır — istisna ön-kayıtta açıkça yazılır. Duyarlılık pilotta değil (37'de 6 kesin pozitif),
      tüm metinde kestirilir.
    - **(c) Q-5 okuyucu metninde vakıf işaretleri — kullanıcı: "(a) Taban olduğu gibi".** Seçenekler: (a) hareke + vakıf işaretleri; yalnız ۞ ve ۩ çıkar · (b) vakıf
      işaretleri çıkar · (c) yalnız rasm · (d) biçim izi silinir (iki taraf aynı imlâî normalleştirme). Örnek 2:2. Vakıf etkisi riski kayda geçer; kontrol metniyle simetri
      kontrol turunda (Q-17).

94. **Tur 3 kartları — kuyruk "sabah 2" (tanım farkları, tek tek).**
    - **(a) Q-1 kavram kimliği (Seviye 2, tanım) — kullanıcı: "(a) Lemma + anlam_no".** Seçenekler: (a) lemma + `anlam_no`; lemma çapalı kapalı evren, her içerik
      tokenı otomatik kodlanır; adres segment düzeyinde; رَبّ için `anlam_no` yok (tek yer `rab_gonderge`); birincil analiz lemma, `anlam_no` ikincil kol (eşik Q-23)
      · (b) kök · (c) okuyucunun seçtiği kavram listesi. Örnek 8:2 مُؤْمِن.
    - **(b) Q-2 uçların önceden tanımı (Seviye 2, tanım) — kullanıcı: "(a) Yalnız işaret kalıpları".** Seçenekler: (a) yalnız karşıtlık işaret kalıpları listesi donar
      (sözdizimsel; zıtlık sözlüğü yok; `kuram_kaynagi: dis_arac`), kutuplar metinden; kör çift kolu pilottan · (b) önceden kutup listesi (Okuma 1 / dış; md. 84b ile
      çelişir) · (c) kalıp listesi de yok. Örnek 35:19–20.
    - **(c) Q-9 uzak tanım bağlantıları (önerilen Seviye 3) — kullanıcı: "(a)+(a1) Konkordans".** Seçenekler: (a) sûre sonunda donmuş konkordans, bütün geçişler; sıra:
      kayıtlar SHA ile kilit → `uzak_hafiza.jsonl` mühürlenir → paket 2 + `manifest2.json` (opak kimlik, karışık sıra, tek ayet bağlamı, pilot içi geçişler girmez);
      alt seçenek (a1) lemma kümesi okuyucudan bağımsız (pilotta B3 kalıp tetiği almış içerik lemmaları; iki okuyucuya aynı paket) / (a2) okuyucunun işaretledikleri ·
      (b) okurken serbest · (c) tutulmasın. Örnek 2:177 بِرّ.

95. **Tur 4 — Seviye 2 toplu paket, kuyruk "sabah 3": Q-15 + Q-16 — kullanıcı: "İkisi de (a)".**
    - **Q-15 soyağacı meta alanları + "üreticisiz alan şemaya girmez":** (a) tam tablo zorunlu (+ `morph_sha`, `morph_duzeltme_sha`, `manifest_sha`, `liste_sha{}`, `tohum`;
      `taban_sha` her satırda; çift alanlar tekleşir; `kayit_id`; girdi SHA kod kitabı + talimatı kapsar) · (b) yalnız `uretim`, `betik_sha`, `sema_surum`, `korluk`
      zorunlu · (c) meta yok. Örnek 12:39.
    - **Q-16 T / E / K etiketi ve yöntem / içerik ayrımı:** (a) her alana `tasinabilirlik`; kavram ve uç alanlarına `yontem_sinif` + `icerik_sinif` (kod kitabında üç
      sütun, `deger_sinif` dahil; satır yalnız `kodkitabi_surum` taşır; `kuram_kaynagi` {`metin_ici`, `dis_arac`}) · (b) alan düzeyinde tek etiket · (c) etiket kontrol
      aşamasında. Örnek 59:20.

96. **Tur 5 kartları — kuyruk "sabah 4" (yalıtım ve kör roller; Seviye 3, tek tek).**
    - **(a) Q-18 okuyucu yalıtımı + okuyucu rol kartı (yeni üye) — kullanıcı: "(a) Yalıtılmış dizin + rol kartı".** Seçenekler: (a) okuyucu ajan depo dışında,
      yalıtılmış dizinde yalnız paketle çalışır; okuyucu rol kartı yazılır (yeni üye); yalıtım denemesi (depo dosyasına erişim başarısız olmalı); izin listesi 7 dosya
      (+ `ondolgu.jsonl` Q-27'ye göre), sûre sonunda paket 2 (konkordans, md. 94c); yalıtım 8 kör rolün hepsine · (b) depoda, gizlilik talimatla. Örnek 101:1–3.
    - **(b) Q-29 kör ajanların bellek ve proje bağlamı (araç / usul) — kullanıcı: "(a) Belleksiz ayrı ortam, API".** Seçenekler: (a) kör ajanlar bellek ve proje bağlamı
      olmadan ayrı ortamda; yol: API (`betikler/kor/kor_api.py`, kullanıcının bilgisayarında, kullanıcının anahtarıyla); her koşudan önce ortam doğrulama + kanarya;
      `gonderilen_sha256` kayıtta · (a') aynı, gizli sohbet yolu · (b) bilinen sınır · (c) ortam kurulana kadar dur. Örnek 101:1–2. Q-31 (tekrar sayısı) bu yolla açıldı;
      sonraki turda sorulur.
    - **(c) Q-19 hakem görünürlüğü — kullanıcı: "(a) + dört şart".** Seçenekler: (a) hakem yalnız iki kodu, metni ve kod kitabını görür + dört şart: (1) uyum hakemden
      önce, donmuş iki koddan; (2) `hakem_karar` + `hakem_kor: hayir` ayrı alan; (3) Okuma 1 karşılaştırması ve altın küme ham iki kodu kullanır, uzlaşılmış değer ikinci
      kol; (4) çapa denetimi (yalnız betimleme, p yok); ayrıca 37'yi okuyan uzman meal 0/1/2 yargıcı olmaz · (a)+(d) gölge hakem ajan · (b) md. 85f olduğu gibi.
      md. 85f değişmez. Örnek 2:177.

97. **Tur 6 kartları — kuyruk "sabah 4b–5" (Seviye 3, tek tek).**
    - **(a) Q-31 kör okuyucu tekrar sayısı (ön-kayıt tanımı) — kullanıcı: "(a) R=3 pilot + %10".** Seçenekler: (a) matematikçi önerisi olduğu gibi: pilotta R = 3
      (182 × 2 × 3 = 1092 ayet-okuma, ≈ 108 çağrı); tüm metinde ~%10 tohumlu tabakalı alt örneklemde R = 3, kalanında R = 1; önce okuyucu-içi kararlılık K, sonra
      okuyucular-arası U, Δ = K − U; birincil U önceden belirlenmiş 1. tekrarlar arası; tekrarlar ayrı okuyucu sayılmaz; K < 0,67 "kararsız"; çağrı başına kayıt alanları
      (MQ31) · (b) R = 3 yalnız pilotta · (c) R = 1. Yöntem kartı.
    - **(b) Q-30 md. 84b ve dış araç (usul / tanım) — kullanıcı: "Düzeltilmiş (b)".** Seçenekler: düzeltilmiş (b) dış araç (belâgat / nahiv kalıpları) yalnız aday
      üretir, `dis_arac` etiketi kalıcı; birincil kayıt okuyucu onaylı (`okuyucu_onayi` ayrı alan; araçsız ekleme `el_ek`); rapor tabakalı (onaylanan aday / araçsız ekleme
      / yalnız araç kaynaklı); matematikçinin iki şartı: iki tabaka ön-kayıtta betimsel tabaka olarak donar, iki tabaka ayrı test edilirse Bonferroni paydası şimdiden
      ikiye katlanır; korpus sınırı: özgüllük iddiası okuyucu-onay düzeyinde ancak aynı kör protokol kontrol metinlerinde de uygulanırsa · (a) etiketli dış araç birincil
      filtrede kalır · (c) birincil filtreden çıkar. Örnek 3:106. Not: md. 84b'deki "birincil olmaz" parantezi yönetici okumasıydı; kullanıcının sözü "her tanım kuran a
      dayalı olacak şekilde"; bu madde o sözün yorumunu kullanıcının onayıyla bağlar.
    - **(c) Q-17 kontrol parçası için yazım kolu (metin tabanı) — kullanıcı: "(a) Ana + kontrolde imlâî kol".** Seçenekler: (a) Okuma 2 rasm + hareke; kontrol turunda
      Kur'an örneklemi kontrol metniyle aynı imlâî-harekesiz-vakıfsız biçimde yeniden okunur · (b) yalnız rasm · (c) ortak imlâî kol şimdi (dış kaynak). Örnek 2:5.

98. **Tur 7 kartları — kuyruk "sabah 6".**
    - **(a) Q-10 uç kaydının zamanı (Seviye 2, tanım) — kullanıcı: "(a) Ayette, kural + onay".** Seçenekler: (a) ayette kural işaret gösterir, okuyucu onaylar; sûre
      sonunda yalnız aynı kutup birleştirilir; kutuplar iki ayete yayılıyorsa uç ikinci kutbun ayetinde; reddedilen kural işaretleri ve kuralın işaretlemediği
      `bulus: okuma` uçları ayrı sayılır · (b) yalnız ayette, elle · (c) yalnız sûre sonunda. Örnek 3:106.
    - **(b) Q-12 🜂 tetik kapsamı (Seviye 2; dondurma ayrıca Seviye 3) — kullanıcı: "(a) A1–A4 ad lemmaları".** Seçenekler: (a) A1–A4 ad lemmaları (gök, yer, gök cismi,
      gece / gündüz, zaman birimi), fiiller yalnız eşlikçi; dizgeler envanter anahtarlarına bağlı (NFC); `tetik_gecerli` {kozmik, kozmik-mecaz, anlam dışı, belirsiz};
      pilottan sonra `kacirilan` verisiyle (b) yeni ön-kayıtla yeniden sorulur · (b) + ışık ve atmosfer · (c) kök düzeyi. Örnek 14:46.
    - **(c) Q-26 tetik listesinin 37'yi görmemiş ajanla yeniden kurulması (Seviye 3, yeni ajan görevi) — kullanıcı: "(a) Bağımsız ajan kurar".** Seçenekler: (a) 37'yi
      görmemiş, yalıtılmış belleksiz ajan (md. 96a/b) sınıf ölçütü + sıklıksız lemma listesinden listeyi yeniden kurar, diff raporlanır · (b) kozmolog beyanı yeter.
      Q-27 bu koşunun sonucundan sonra sorulur.

99. **Tur 8 kartları — kuyruk "sabah 7" (karşılaştırma kaydı ve kozmolog; Seviye 3).**
    - **(a) Q-13 karşılaştırma kaydının kapsamı ve zamanı — kullanıcı: "(a) Tetikli her ayet, kilitten sonra".** Seçenekler: (a) tetikli her ayete satır ("benzerlik yok"
      dahil), sûre kilitlendikten sonra; sıra: kilit → dilbilimci klasik alanlar + SHA → kozmolog bilim alanları (`klasik_sha`) → denetçi taraması; pilotta yalnız biçim
      denetimi; yasak ifade listesi donar (`karsilastirma_denetim.py`) · (b) yalnız kozmologun seçtikleri · (c) okuma bitince tek tur. Örnek 51:47.
    - **(b) Q-28 `benzerlik` ve klasik görüşler (önerilen Seviye 3) — kullanıcı: "(a) Her görüş ayrı".** Seçenekler: (a) `benzerlik` her klasik görüş için ayrı ·
      (b) zorunlu "seçilmeyen görüş" alanı · (c) tek alan. Örnek 51:47 مُوسِعُون.
    - **(c) Q-14 kozmolog rol kartı (usul) — kullanıcı: "(a) Yeni kart metni".** Seçenekler: (a) KZ2 D'deki yeni metin ("fizik okuması" yok; bilimle yalnız ayrı dosyada,
      okuma kilitlendikten sonra karşılaştırma) + kozmologun cümlesi "Okuma 2'nin hiçbir sûresinde okuyucu, mercek alanlarında hakem değilim" · (b) yalnız satır
      silinir · (c) kart değişmez. Örnek 21:30. Uygulama: `.claude/agents/kozmolog.md`.

100. **Tur 9 kartları — kuyruk "sabah 8" (Seviye 3).**
    - **(a) Q-20 `klasik_anlam` dış kaynağı (dış kaynak) — kullanıcı: "(a) Tefsir + lügat".** Seçenekler: (a) en az iki tür tanık: rivayet tefsiri (ör. Taberî) + lügat
      (ör. Râgıb, *Müfredât*); dosyaları kullanıcı yükler; gelene dek `bellekten_dogrulanmadi` · (b) dış kaynak alınmaz, kalıcı "kaynak doğrulanmadı" etiketi. Örnek 51:47.
    - **(b) Q-21 `bilim_kaynagi` dış kaynağı (dış kaynak) — kullanıcı: "(a) Ders kitabı / makale".** Seçenekler: (a) ders kitabı ya da birincil makale künyesi; dosya
      kullanıcıdan, doğrulanana dek `bellekten_dogrulanmadi` · (b) künye bellekten, kalıcı etiket · (c) alan boş. Örnek 51:47.
    - **(c) Q-8 B okuyucusunun kapsamı (tüm metin) — kullanıcı: "(a) Tabakalı ~700–840".** Seçenekler: (a) tabakalı ~700–840 ayet; seyrek alanların (uç, kozmik)
      tabakaları betik çıktısından okumadan önce kurulur, ağırlık kuralı ön-kayıtta; "700–840" güç varsayımı · (b) 6236 ayetin tamamı · (c) B yok. Örnek 59:20.
      Pilotta (37) iki okuyucu da 182 ayetin tamamını okur (md. 97a).

101. **Tur 10 kartları — kuyruk "sabah 9 ve 11".**
    - **(a) Q-23 `anlam_no` açılış eşiği (Seviye 2, tanım) — kullanıcı: "(a) ≥ 2 tanık ayet".** Seçenekler: (a) birincil analiz lemma, `anlam_no` ikincil kol; açılış:
      her anlam ≥ 2 tanık ayet, en az biri ayet içi işaretli; karar sûre sonunda, gerekçe + SHA; sayısı raporlanır · (b) aday kuyruğu, sayısal eşik yok · (c) hiç
      açılmaz. Örnek 6:6 سَمَاء "yağmur".
    - **(b) Q-22 pilot başarı eşikleri + ikinci pilot kuralı + H1–H3 + bantlar (Seviye 2, ön-kayıt; tek kart) — kullanıcı: "(a) Taslak §6 aynen".** Seçenekler: (a)
      taslak 0.3 §6 tablosu aynen; alanların %20'sinden fazlası değişirse başka sûrede ikinci pilot (Seviye 3); H1 > H2 > H3; bant ≥ 0,80 ve alt sınır ≥ 0,67, n < 30
      bant yok · (b) madde madde değişiklik. Örnek 92:5 / 92:8.
    - **(c) Q-25 i'râb altın kümesinin kör yeniden tahlili (önerilen Seviye 3, yeni ajan görevi) — kullanıcı: "(a) Kör yeniden tahlil".** Seçenekler: (a) başka bir
      dilbilimci ajan ilk taramayı görmeden, yalıtılmış ve belleksiz ortamda (md. 96a/b) 60 `kesin` + 60 `dogru` vakayı kör tahlil eder; R1–R6 / ELLE tabakalı; tohum
      `[2026, 12, 8, 3, 1]`; ölçüt 0 hata; hata çıkarsa altın düzeltilir (Seviye 3 `morph_duzeltme`, kullanıcıya gelir), duyarlılık iki altınla; altın küme sürümü (SHA)
      okumadan önce donar · (b) mevcut 15/15 örneklem · (c) ölçülmez. Örnek 8:2.

102. **Tur 11 — Seviye 2 toplu paket, kuyruk "sabah 10": Q-7 + Q-11 + Q-24 — kullanıcı: "Üçü de (a)".**
    - **Q-7 kullanıcının ~60 ayeti:** (a) 20 pilot + 40 tüm metin örneklemi; pilotta amaç kod kitabının anlaşılırlığı (n < 30, bant yok); kullanıcı alanları anlatı + uç
      + meal yargısı, ajan çıktısını görmeden · (b) 60'ı pilotta · (c) pilotta hiç. Örnek 2:21.
    - **Q-11 pasaj sınırının kullanımı:** (a) el sınırı (`pasaj_siniri`) blok sonunda donar, `pasaj` değerini betik yazar; birincil pencere aynı sûre içinde sabit ±3 ayet
      (sûre sınırında kesilir, kesilenler bayraklanır); duyarlılık kolları ±1, ±5 ve el sınırı; null model aynı pencereyi korur; N ve kollar pilot verisine bakılmadan
      donar, değiştirmek sapmadır (Seviye 3) · (b) yalnız sabit pencere · (c) yalnız el sınırı. Örnek 4:143.
    - **Q-24 pilot 20 ayet tohumu:** (a) 18 bloğun her birinden 1 + kalan ayetlerden rastgele 2; tohum `default_rng([37, 2026, 12, 8])`; liste SHA'sı okumadan önce donar
      · (b) değişiklik.

103. **Tur 12 kartları — kuyruk "sabah 12" + Q-35.**
    - **(a) Q-32 kural özeti: pilot dışı örnekler ve gloss bölümü (Seviye 2, ön-kayıt metni) — kullanıcı: "(a) Taslaktaki gibi".** Seçenekler: (a) kural özeti TASLAK 0'daki
      gibi: tek örnek 72:1, md. 55q / 55h çıkar; ONKAYIT §5 notu buna göre güncellenir · (b) 14:22 ve 2:30 kalır · (c) örneksiz. Örnek 72:1.
    - **(b) Q-33 eksik değer tanımları (Seviye 2, ön-kayıt tanımı) — kullanıcı: "Düzeltilmiş (a)".** Seçenekler: düzeltilmiş (a) (matematikçi, bu oturumda): üç kod
      `uygulanmaz` / `belirsiz_metin` / `belirsiz_okuyucu` kayıtta kalır; uyum kuralları: (1) kuralla belirlenen `uygulanmaz` yapısal eksik veri, α'ya girmez; okuyucu
      yargısıyla seçilirse nominal kategori; (2) birincil κ / α'da iki "belirsiz" tek kategori; ikincil kollar: ayrı kategoriler ve `belirsiz_okuyucu` eksik veri — üçü de
      raporlanır; (3) pilotta belirsiz birimlerde metin/okuyucu ayrımı için K (R = 3); nokta değeri < 0,67 ya da birim < 30 ise ayrım okuma boyunca birleştirilir ((b)'ye
      dönüş); eşik ölçümden önce donar. ONKAYIT §4'teki ilgili satır buna göre değişir · (a) dilbilimci önerisi, dönüş eşiği yok · (b) iki kod. Örnek 2:30.
    - **(c) Q-35 `kavram_uzayi.py` çekirdeğinde iman / âyet anahtarları (Seviye 3) — kullanıcı: "(a) Bayrak, onarım sonra".** Seçenekler: (a) bulguya
      (`bulgu_matematikci_uzay.json`, `karsilasmalar.json`) ve okuyucu sayfasına ("Allah'a en yakın kavram KÜFÜR (0,89)") "araç açığı" bayrağı hemen; onarım Okuma 2'den
      sonra (md. 87c ile tutarlı) · (b) şimdi onar, yeniden ölç · (c) arşive. Örnek 2:3, 2:39.

104. **Tur 13 kartları — Q-34 ve i'râb tartışmalıları (1/2; `notlar/IRAB_UYGULAMA_md89.md` §5).**
    - **(a) Q-34 `anahtar_denetim` tabanı 70 → 221 (Seviye 2; Mercek Oturum 22 temsilci yükseltmesi) — kullanıcı: "(a) Aday taban aynen".** Seçenekler: (a) aday taban
      aynen: 150 satır "belgelenmiş yanlış pozitif", `irab_tarama.py` `مسي` "bilinen gerçek hata, etkisiz"; değişimden hemen önce aday o anki HEAD'de yeniden üretilir,
      iki SHA kaydı; muafiyet kuralı eklenmez · (b) yalnız 150, `مسي` ayrı · (c) taban değişmez.
    - **(b) 12:43:14 أُخَرَ + 12:43:15 يَابِسَٰتٍ (Seviye 3, `morph_duzeltme`) — kullanıcı: "(a) ACC / ACC".** Seçenekler: (a) أُخَرَ, أَرَى'nın mef'ûlü سَبْعَ'ya ma'tûf;
      يَابِسَات sıfat; NOM→ACC, GEN→ACC · (b) GEN / GEN (سُنۢبُلَٰتٍ'e atıf). Mevcut NOM kesin yanlıştı.
    - **(c) 72:23:5 وَرِسَٰلَٰتِهِۦ (Seviye 3) — kullanıcı: "(a) ACC".** Seçenekler: (a) بَلَٰغًا (müstesnâ) üzerine ma'tûf, GEN→ACC · (b) GEN (lafzatullaha ma'tûf).

105. **Tur 14 kartları — i'râb tartışmalıları (2/2).**
    - **(a) 2:200:9 أَشَدَّ ve 4:77:25 أَشَدَّ (Seviye 3) — kullanıcı: "(a) ACC, ikisi de".** Seçenekler: (a) ikisi de ACC (mahzûf mastarın sıfatı / hâl mahalline atıf;
      temyiz ardından); 2:200 GEN→ACC, 4:77 değişmez · (b) ikisi de GEN · (c) mevcut (2:200 GEN, 4:77 ACC).
    - **(b) 11:71:9 يَعْقُوبَ (Seviye 3) — kullanıcı: "(a) ACC".** Seçenekler: (a) mahzûf fiilin mef'ûlü, GEN→ACC · (b) GEN (بِإِسْحَٰقَ'a atıf). Kıraat notu (ref') en-Neşr'den
      doğrulanacak.
    - **(c) 10:61:34 أَصْغَرَ, 10:61:38 أَكْبَرَ, 58:7:30 أَكْثَرَ (Seviye 3, toplu) — kullanıcı: "(a) ACC kalsın".** Seçenekler: (a) لَا nâfiye li'l-cins ismi, mevcut ACC
      teyit; değişiklik yok, "tartışmalı, teyit" kaydı · (b) GEN. Kıraat notları doğrulanacak.
    - Uygulama (104b–c, 105a–b): `morph_duzeltme.json`'a 5 kayıt (12:43:14 NOM→ACC, 12:43:15 GEN→ACC, 72:23:5 GEN→ACC, 2:200:9 GEN→ACC, 11:71:9 GEN→ACC); teyit
      kayıtları (4:77:25, 10:61:34, 10:61:38, 58:7:30) ayrı not. Altın küme (md. 101c) bu değişiklikten sonra donar.
    - **Ek (md. 104a kapsamı, tur 15) — kullanıcı: "(a) 258 ile değiştir".** Seçenekler: (a) taban 70 → 258 (221 + bugünkü kıraat betiğinin 37 yanlış pozitifi; denetim
      `rapor_md103_105.md` §C) · (b) yalnız onaylanan 221. Uygulandı: `ciktilar/anahtar_denetim_raporu_tohum0.txt` (YAPILACAKLAR "KAPANDI — anahtar_denetim tabanı").

## 2026-12-08 — Mercek Oturum 22 (kripto hattı, md. 91c): Aile 3 Aşama 1 ön-kayıt Tur 1 (`notlar/ONKAYIT_aile3_asama1.md` sürüm 1.1, fb35a106; denetim `rapor_aile3_asama1_0.md` KALIR → `rapor_aile3_asama1_1.md` Y-1…Y-4 işlendi; matematikçi kartları 1–2)

106. **Aile 3 Aşama 1 Tur 1 kartları (Seviye 3; AskUserQuestion, üç kart ayrı soru).** Üç kartta da kullanıcı seçimi ekip eğiliminden farklı; eğilimler ve bedeller kartlarda yazılıydı.
    - **(a) AÇIK-7, T3'ün yakın mesafeleri (md. 78 T3 tanımını değiştirir) — kullanıcı: "(c) İkinci karşılaştırma".** Seçenekler: (a) D_MIN = 21 (yalnız 21 ≤ d ≤ 100) ·
      (b) md. 78 tanımı aynen (d ≥ 1, tek null) · (c) ikinci null: d ≥ 1 kalır, sûre içi sözcük karıştırma vekili eklenir; karar iki null'da da p ≤ α_T3. Örnek 33:35.
      Bağlam: matematikçi M1 (yalnız sentetik): kök-kalıp yapılı dilde d ≥ 1 tanımı şifresizken yanlış alarm 0,37 (D3) / 1,00 (D3b). Kriptolog ve matematikçi eğilimi (a);
      denetçi tercihsiz. Sonuç (yönetici notu): (c) sentetikte sınanmadı; ön-kayıt §8.2 kalibrasyon kapısı iki null'un kesişim kuralıyla **yeniden yazılır** (sürüm 1.1 §8.2'de
      öngörüldü); sözcük karıştırma vekilinin tanımı (karıştırma birimi, sûre içi, tohum) yeni açık nokta olarak gelir. Kapı bağlayıcıdır: düşerse tasarım donmaz, kullanıcıya dönülür.
    - **(b) AÇIK-1/2, birim ve şans payı (md. 58b uygulaması) — kullanıcı: "(c) Her aşama ayrı aile".** Seçenekler: (a) α harcama: T3 0,025, kalan 0,025 sonraki 8 teste eşit ·
      (b) payda = program (9 test, T3 ≈ 0,0056) · (c) yalnız Aşama 1 (0,05); sonraki aşamalar ayrı aileler. Birim (sabit öneri, itiraz yok): havuzlu tek test, ≥ 101 harf.
      **Bu seçim md. 71c ("Ayrı aile: Aile 3") ve md. 71e ("Aile 3 içinde") kayıtlarını değiştirir** (kartta etiketliydi): tek "Aile 3" programı aşama başına ayrı ailelere
      bölünür; ELS kendi ailesi olur. Kullanıcıya kartta bildirilen bedel: programın bütününde yanlış alarm olasılığı ≤ 0,20 (bağımsızlıkta ≈ 0,185). T3 eşiği α_T3 = 0,05.
      Kriptolog ve matematikçi eğilimi (a).
    - **(c) AÇIK-8, md. 78 güç cümlesi — kullanıcı: "(b) md. 78 cümlesi aynen".** Seçenekler: (a) kanıta uygun cümle ("toplamı ≥ %10 aynı periyotlu blok(lar)", "atlama ≤ 10")
      · (b) md. 78 cümlesi aynen · (c) cümle yok, yalnız tablo. **Açık uyarı kayda (denetim D-1, kullanıcıya kartta söylendi):** md. 78 cümlesi Aşama 0 güç tablosuyla çelişir
      (%5 blokta güç D1 0,525 < 0,80; "atlama ≤ 25" ≥ %10 oranla desteklenmez, kanıt "atlama ≤ 10"). Kriptolog, matematikçi ve denetçi (a) önerdi. Uygulama (yönetici):
      ön-kayıtta md. 78 cümlesi aynen kalır; §8.3 güç tablosu ve §8.5 "dışlar / dışlamaz" tablosu yanında verilir ve çelişki notu cümlenin hemen altında durur (tablo silinmez).

107. **Aile 3 Aşama 1 Tur 2 — Kart 5, AÇIK-9 "kırılgan" etiketi (Seviye 3, usul; ön-kayıt sürüm 2, 133cf7d3) — kullanıcı: "(b) md. 28g aynen".** Seçenekler: (a) md. 72i + 72q (a)
    uygulaması, hiçbir kol tetiklemez · (b) md. 28g aynen: ana kol geçmez ama bir duyarlılık kolu (K1 konumlu iskelet, K2 dişli) iki null'un kesişim kararını geçerse sonuç
    "desteklenmedi — kırılgan" etiketi alır; ayrıştırma kolları (K5–K7) tetiklemez; etiket hüküm değildir, paydaya girmez · (c) yalnız iskelet tetikler. Örnek 2:3 يُنفِقُونَ.
    Kriptolog eğilimi (b); matematikçi (b), şartlı. **Sonuç:** kapıya (§8.2) 8. koşul girer: D3c'nin iskelet izdüşümü (K1'in iki null kalibrasyonu; Kur'an metni okunmaz).
    Not: kart, sürüm 2'nin denetçi ve matematikçi incelemesi bitmeden soruldu (kullanıcı: "Devam edelim"); kart metni sürüm 1.1'de denetlenmiş (Y-2), md. 106 uyarlaması incelemede.

108. **Aile 3 Aşama 1 Tur 2 — Kart 11, AÇIK-11 iki karşılaştırmanın birlikte okunması (Seviye 3; md. 106a karar kuralına ek şart; ön-kayıt sürüm 3, a0109cc6; denetim
    `rapor_aile3_asama1_3.md`: Kart 11 gidebilir) — kullanıcı: "(c) Aynı ya da katı periyot".** Seçenekler: (a) yalnız iki p (md. 106a lafzı; P* yalnız raporlanır) · (b) iki p + aynı
    periyot · (c) iki p ≤ 0,05 + iki null'un en belirgin periyotları aynı ya da biri ötekinin katı (ör. 7 / 14). Örnek 33:35, 91:1. Kartta söylenen sınırlar: yanlış alarm ≤ 0,05
    yalnız iki karşılaştırmadan biri doğruysa (ikisi birlikte yanılırsa koruma kapıdır); ek şart ortak kör noktaları (komşu sözcük uyumu, kafiye) ayırmaz; (c) de 14 / 21 gibi
    birbirinin katı olmayan iki katı kaçırabilir. Kriptolog (c); matematikçi (c), zayıf; denetçi tercihsiz. Uygulama: betikte `--kesisim kat_P`; kapı bu kuralla koşulur.

109. **Aile 3 Aşama 1 Tur 2 — Kart 10, AÇIK-10 ikinci null'un karıştırma biçimi (Seviye 3; md. 106a "sûre içi sözcük karıştırma vekili"nin tanımı; ön-kayıt sürüm 3.1, 32cd4397;
    denetim `rapor_aile3_asama1_3.md` Z-1…Z-3 yönetici tarafından diff ile doğrulandı) — kullanıcı: "(b) Komşu tür korunarak".** Seçenekler: (a) sûre içi serbest (md. 106a lafzı;
    kapı olduğu gibi, ≈ 11 saat) · (b) sûre içi, komşu sınıf korumalı: sınıf = (başta ال var mı, و / ف / ب / ل önekinden sonra da) × son harf (≤ 57 sınıf); sûre içinde komşu
    sınıf çiftlerinin sayıları korunarak sınıf dizisi Wilson ağacı + Euler yolu ile düzgün yeniden kurulur, sonra sınıf içi permütasyon; kesin permütasyon testi; kapı ≈ 18 saat
    (≈ 1,5 kat) · (c) sûre içi, ayet son sözcüğü yerinde (9 koşul). Birim: rasm-2 token (sabit öneri, itiraz edilmedi). Örnek 33:35, 91:1–3. Kriptolog ve matematikçi (b);
    denetçi tercihsiz. **Kayıtta açık uyarı (kartta söylendi; öngörü, ölçülmedi):** (b) uyumun ≈ %85–90'ını taşır; kapı D3b / D3c / 8. koşulda en duyarlı ölçüt (iii)'te büyük
    olasılıkla yine düşer (kesişim yanlış alarmı ≈ 0,06–0,07); (a)'da ≈ 1 beklenirdi. Kapı düşerse tasarım donmaz, kullanıcıya dönülür; (iii) eşiği sonradan gevşetilmez,
    kapıdan önce V paketinde (V-9) ayrıca sorulur.

110. **Aile 3 Aşama 1 Tur 3 — Kart 4 ve Kart 7 (ön-kayıt sürüm 3.2, ef2e4c12; AskUserQuestion, iki ayrı soru).**
    - **(a) Kart 4, AÇIK-3 T4h / T4s (Seviye 3; md. 78'den kısmi sapma) — kullanıcı: "(b) Hiç hesaplanmasın".** Seçenekler: (a) betimleme (md. 78 aynen; Aşama 3 körlüğü bozulur)
      · (b) Aşama 1'de hiç hesaplanmaz, Aşama 3'e kör kalır · (c) hesaplanır, yalnız SHA. Örnek yok (usul). Kriptolog ve matematikçi (b); denetçi tercihsiz.
      **Sapma kaydı:** md. 78'deki "T4h / T4s betimleme" ifadesi bu kararla değişir; T4 test olarak Aşama 3 ailesinde kalır (md. 106b).
    - **(b) Kart 7, AÇIK-6 harf zinciri null modeli (Seviye 2) — kullanıcı: "(a) Tek model".** Seçenekler: (a) Markov-2, bütün ana akışın sûre içi üçlülerinden tek model ·
      (b) sûre başına model · (c) Markov-3. Örnek yok. Kriptolog ve matematikçi (a). Kapının heterojen koşulları (6, 7) bu seçimi sınar; kapı sonrası model değişikliği sapmadır (§14).
    - Not: iki kart, md. 109 sonrası matematikçi / denetçi görüşü yazılmadan soruldu (seçenekler sürüm 1.1'den beri değişmedi; sürüm 3.2 metni yönetici tarafından okundu).

111. **Aile 3 Aşama 1 Tur 3 — Kart 6, AÇIK-4 ayrıştırma kolları (Seviye 2; ön-kayıt sürüm 3.3, 28ca1aa6; denetim `rapor_aile3_asama1_5.md`: Z-5 Sade düzeltmesiyle gidebilir —
    soruda düzeltilmiş Sade kullanıldı) — kullanıcı: "(b) Kafiye yerinde tutularak".** Seçenekler: (a) K5 nakarat çıkarılmış + K6′ ayet son sözcükleri çıkarılmış + K7 liste
    çıkarılmış (ayrı deneme sınavı yok) · (b) K5 + K6 (sürüm 3.2 / 3.3 §9.2 tanımı: sözcük tarafında ayet son sözcüğü yerinde, öteki sözcükler kendi ayeti içinde komşu sınıf
    korunarak; harf zinciri tarafında ayet harf boyu + son 2 harf sabit, gövde köprüyle) + K7; K6 kol kapısı D3v (kısa ayet rejimli) · (c) kol yok. Örnek 55:13, 37:1–2.
    Kriptolog ve matematikçi (a); denetçi tercihsiz. **Kayıtta açık uyarı (kartta söylendi):** matematikçi (kart 5) (b)'deki K6'nın karşılaştırma metinlerinin çoğu ayette gerçeğin
    hemen hemen aynısı olacağını ve gücünün ≈ 0 olacağını gerekçelendirdi (aritmetik; Kur'an'da ölçülmedi): K6 hemen her durumda "ayırt edilemedi" der, "hepsi geçti" satırına K6 ile
    ulaşmak çok zordur ve K6'nın "ayırt edilemedi" sonucu açıklama kanıtı sayılmaz (§9.2). Kafiyeyi yerinde tutup gücü artıran K6-BC (Besag–Clifford MCMC) seçenek değildi; istenirse ayrı kart.
    **Sonuç (yönetici):** geri çekilme kuralı (K7 listesi yoksa K5 + K6) ve K6 kol kapısı (D3v; düşerse yalnız K6 düşer) ön-kayda girer; dondurmadan önce denetim rapor 5 Z-4 (D3v kısa ayet
    rejimi tohum akışı) düzeltilir.

112. **Aile 3 Aşama 1 Tur 4 — Kart 8 ve Kart 12 (ön-kayıt sürüm 3.4, 8b9951b4; denetim `rapor_aile3_asama1_6.md`: Kart 8 gidebilir, Kart 12 Z-7 Sade düzeltmesiyle — soruda
    düzeltilmiş Sade kullanıldı; matematikçi kart 6; AskUserQuestion, iki ayrı soru).**
    - **(a) Kart 8, AÇIK-5 ham kol (Seviye 3) — kullanıcı: "(a) Koşulmasın".** Seçenekler: (a) ham kol (K3) koşulmaz; "kırılgan" etiketini yalnız K1 iskelet ve K2 dişli tetikler
      (md. 107) · (b) koşulur, kırılgan tetikler · (c) koşulur, yalnız betimleme (md. 107 parantezi lafzı; ana kolla aynı tohumlar). Örnek yok. Kriptolog ve matematikçi (a); denetçi
      tercihsiz. Matematikçi bulgusu kartta söylendi: ayrı tohumla sınırdaki sonuçta etiketi tohum şansı (%8–37) belirlerdi.
    - **(b) Kart 12, AÇIK-12 kapı ölçütü (iii) (Seviye 3; md. 109 kaydının "kapıdan önce sorulur" sorusu) — kullanıcı: "(c) Yalnız raporlansın".** Seçenekler: (a) 0,179 aynen ·
      (b) 0,5 ("aranırken bulundu"; çok periyotlu kaymada güvencesi tutmaz, ilkeden ≈ 0,64 çıkar — denetçi Ö-15) · (c) (iii) hesaplanır ve raporlanır, kapıyı düşürmez; kapı kararı
      (i) + (ii) (+ koşulamayan tekrar kuralı V-7). Kriptolog (a) zayıf; matematikçi (a), ikinci tercih (c); denetçi tercihsiz. **Kayıtta açık bedel (kartta söylendi):** 500
      denemeyle (i) küçük kaymaları göremez; kesişimin gerçek yanlış alarmı ≈ 0,096'ya kadar kapıda görünmeyebilir (0,065'te yakalama ≈ %18, 0,07'de ≈ %32, 0,085'te ≈ %79).
      Sonuç raporuna girecek cümle (ön-kayıt Kart 12 (c)): "Kapı ortak yanlılığı karar ölçütü olarak sınamadı; yanlış alarm ≈ 0,096'ya kadar kapıda görünmeyebilir." Aynı kural
      K6 kol kapısında (md. 111) da geçerli. V-8 betimlemesi (iii) eşiği aşıldığında yazılır.

113. **Aile 3 Aşama 1 Tur 4 — Kart 9, V paketi (Seviye 2; ön-kayıt sürüm 3.5, e6cf17ff; denetim `rapor_aile3_asama1_7.md` GEÇER, Z-6 kapandı) — kullanıcı: "(a) Toplu onay".**
    Seçenekler: (a) V-1…V-8 birlikte (V-8'in örtük tek null boyutu eki dahil) · (b) madde madde · (c) sürüm 4 betiği ve denetiminden sonra. Onaylanan: V-1 güç eşiği (Clopper–Pearson
    alt sınırı ≥ 0,80, R = 200, B_güç = 99) ve kalibrasyon kapısı (8 koşul + K6 kol kapısı D3v; R0 = 500, her null B = 99; karar (i) + (ii) + V-7, (iii) betimleme — md. 112b; D3v ayet
    sınırı tek tanımı) · V-2 eşitlik ve tam sayı karar kuralı · V-4 sentetik parça / ayet boyları · V-5 tohum şeması · V-6 kenar token sabit · V-7 koşulamayan tekrar kuralı · V-8
    betimleme dökümü. Kartta söylenen: yalnız şansla en az bir koşulun düşmesi ≈ %8,4; K6 kol kapısı bilinen Markov-2 yanlılığıyla da düşebilir (öngörü, ölçülmedi); süre ≈ 20–21 saat
    (kestirim); takılırsa kullanıcıya dönülür, yeni tohumla yeniden koşma yok. Kriptolog ve matematikçi (a); denetçi "gidebilir". **Aile 3 Aşama 1 ön-kaydının açık noktalarının
    hepsi karara bağlandı (md. 106–113); ön-kayıt DONDURULMADI** — dondurma ön şartları ön-kayıt §17 sonunda (sürüm 4 betiği, K7 listesi, denetim, kapı koşusu, güç ölçümü, parmak izi).

## 2026-12-08 — Mercek Oturum 24 (kripto hattı, md. 91c): Aile 3 Aşama 1 Tur 5 (ön-kayıt sürüm 4, 9f3cbe78; matematikçi kart 7 sürüm 3.5 incelemesi — engel yok, B1–B7 sürüm 4.1'e; dilbilimci kart `dilbilimci_k7_1.md`)

114. **Aile 3 Aşama 1 — ek bilgi sorusu (§11.1 madde 9; karar kartı değil) "Mod C'de (kuran_v22.html) harf ya da sesli / sessiz dizisi üzerinde periyot, otokorelasyon ya da spektrum
    hesabı yapıldı mı?" — kullanıcı: "Hatırlamıyorum".** Körlük beyanına "belirsiz" olarak işlenir. Yönetici notu: Mod C dosyası depoda yok; proje belleğine göre Mod C'de akustik
    ölçüm (formant, spektral analiz) ve ikili sesli / sessiz kodlama var — harf / ikili dizi üzerinde periyot hesabı yapılıp yapılmadığı bilinmiyor. Dondurma kartıyla birlikte
    körlük etiketinin nasıl yazılacağı (ör. "kısmen kör / belirsiz") ayrıca sorulur.

115. **Aile 3 Aşama 1 Tur 5 — Kart 13, K5 nakarat çıkarılmış kolun girdisi (Seviye 2; dondurma ön şartı 4) — kullanıcı: "(a) İlk geçiş kalsın".** Seçenekler: (a) `tablolar/nakarat_katmani.json`
    `nakarat3`, `rol_ilk == "tekrar"` olan ayetler çıkar (her nakaratın sûredeki ilk geçişi kalır; md. 25 ana tanımı) · (b) `rol_ilk` ∈ {`temsilci`, `tekrar`} çıkar (ilk geçiş dahil).
    İkisinde de `nakarat2` ve `rol_son` kullanılmaz; yalnız alan adı okundu, harf akışı ölçülmedi. Kriptolog ve yönetici (a).

116. **Aile 3 Aşama 1 Tur 5 — Kart 14, K7 liste ayeti ölçütü (Seviye 2; dondurma ön şartı 5) — kullanıcı: "(b) Orta — 67 ayet".** Seçenekler (dilbilimci, `betikler/aile3_k7_liste.py`
    00f83fe9…, taslak `tablolar/aile3_k7_liste_TASLAK.json` fc097bb3…; yalnız morfoloji / i'râb, harf istatistiği yok): (a) dar — yalnız و, ≥ 5 öğe, 24 ayet · (b) orta — و/ف/أو/ثم/أم ya da
    bağlaçsız sıfat dizisi, en çok 2 bağımlı kelime, ≥ 4 aynı i'râb durumlu isim öğe, 67 ayet (ön-kayıt örnekleri 33:35, 4:23, 9:112, 66:5'in hepsi içinde; esmâ ve haram listeleri dahil) ·
    (c) geniş — (b) + ayetler arası yemin dizileri, 113 ayet. Dilbilimci ve yönetici (b). Kayıtta sınır vakaları (dilbilimci kartı): 7:54 / 2:155 / 5:97 dizi başına fazladan öğe; 4:23
    ve 5:3 eksik sayım (listeye giriş etkilenmez); 2:125 / 22:26 ٱلرُّكَّعِ ٱلسُّجُودِ iki öğe sayılır. Liste henüz DONDURULMADI — dilbilimci (b) listesini denetçi incelemesinden sonra
    dondurur (sonuç görülmeden; ön-kayıt §9.2); tasarım ön-kaydın kendi dondurmasıyla birlikte donar.

## 2026-12-08 — Mercek Oturum 24, Aile 3 Aşama 1 Tur 6 (ön-kayıt sürüm 4.1, 96544099; denetim `rapor_aile3_k7_1.md` KALIR — yalnız dondurma için, Z-1…Z-4)

117. **Kart 15, K7 ölçüt metninin harf-i cer okuması (Seviye 2; denetçi Z-2 (iv)) — kullanıcı: "(b) Geniş okuma — 68 ayet".** Seçenekler: (a) dar okuma — yalnız eksiz tek kelimelik
    harf-i cer bağımlı sayılır, zamir ekli harf-i cer (ör. عَلَيْهَا) diziyi keser, 67 ayet, 9:60 bilinen yanlış negatif · (b) geniş okuma — zamir ekli harf-i cer de bağımlı kelime sayılır;
    tam taramada yalnız 9:60 (zekât sınıfları) eklenir, 68 ayet. Yönetici (b) (araç açığı); denetçi tercihsiz. md. 116'yı yalnız bu noktada daraltır / netleştirir; ölçüt (b) aynen.
    Dilbilimci betiği buna göre düzeltir (Z-1 ثم sabiti dahil), liste 68 olmalı (diff yalnız 9:60); denetçi yeniden sınar. md. 116 sonrası bulunan sınır vakaları (4:75, 3:190, 66:4,
    24:26, 6:99, 6:141, 9:70) listeyi değiştirmez; donmuş üst bilgide "bilinen sınır vakaları" olarak yazılır (denetçi Ö-1; yönetici yeniden sormadı).

118. **Kart 16, uzun koşunun kesintisi (Seviye 2; V-7'ye ek) — kullanıcı: "(a) Kaldığı yerden sürsün".** Seçenekler: (a) aynı tohumla, ara kayıt dosyasından kaldığı yerden sürer;
    sürdürülen sonucun kesintisiz koşuyla bayt eşit olduğu sentetik öz-sınamayla kanıtlanır · (b) aynı tohumla baştan koşulur. Yönetici (a). V-7'nin "yeni tohumla yeniden koşma yok"
    kuralı değişmez; kapı ve güç koşularına uygulanır, gerçek koşuya da uygulanması dondurma kartında sorulur.

119. **Kart 17, kapı koşusunun sırası (Seviye 3 sayıldı — usul) — kullanıcı: "(a) Erken başlasın".** Seçenekler: (a) kapı kodu ayrı dosyada yazılır, denetlenir, SHA'sı kaydedilir ve
    Kur'an kipi yazılırken koşturulur; dosya sonradan değişirse kapı koşusu geçersiz sayılır · (b) bütün betik (Kur'an kipi dahil) yazılıp denetlendikten sonra kapı koşturulur.
    Yönetici (a). Kapı Kur'an harflerine dokunmaz. Betik iki dosyaya bölünür (kriptolog önerisi; yönetici teknik kararı): kapı / güç / sentetik kısmı ve Kur'an kipi.

## 2026-12-09 — Mercek Oturum 25 (kripto hattı, md. 91c): kapı koşusunun ortamı

120. **Kart 18, kapı koşusunun ortamı (Seviye 3 — ortam / usul) — kullanıcı: "(b) Doğrudan Windows".** Seçenekler: (a) WSL2 (Windows içinde Linux; kapı dosyası değişmez, uv ile
    tam Python 3.13.18) · (b) doğrudan Windows (kriptolog dosyayı uyarlar: spawn, yol karşılaştırması, öz-sınama; yeniden denetim; Python 3.13.18 yine uv ile) · (c) sürüm denetimi
    gevşesin (3.13.x; ön-kayıt §12 değişir; uyarlama yine gerekir). Yönetici (a); denetçi (a). Gerekçe: Python 3.13.18'in python.org'da Windows kurucusu yok (yalnız kaynak); kapı-1
    `fork`, "/" yol karşılaştırması, `killpg`/SIGKILL kullanıyor; depoda `.gitattributes` yok (denetim `rapor_aile3_kapi_1.md` Y-2…Y-7). Sonuç: kapı-2 Windows'a uyarlanır
    (Y-1 her platformda da engelleyici), ön-kayıt §12'deki "fork" cümlesi güncellenir; ortam sürümleri (3.13.18 / numpy 2.5.3 / scipy 1.18.1) değişmez — kapı için ayrı `.venv-kapi`.
    Kapı ile Kur'an koşusunun aynı platformda yapılması şartı (denetçi Y-8) ayrıca sorulacak.

121. **Kart 19, kapı dosyasının üç ölçüm ayrıntısı (Seviye 2, toplu; temsilci taslağı `temsilci_seviye_25.md`) — kullanıcı: "(a) Üçü yazıldığı gibi onay".** U-4 (K6 Markov tarafının
    "vekil vekil" parti içi vektörleştirilmiş çekiliş düzeni; dağılım aynı, akış farklı), U-6 (güçte D3 tek akış + parça boyu oranları tekrar başına bir kez, uzunluğa ölçekli) ve S3/S4
    doğrulama satırlarına V-1 hükmünün "doğrulama satırı" işaretiyle yazılması onaylandı. Seçenekler: (a) üçü yazıldığı gibi · (b) madde madde · (c) S3/S4 çıkarılsın (12 hücre).
    Yönetici ve kriptolog (a); denetçi U-4 / U-6 GEÇER (`rapor_aile3_kapi_1.md`).

122. **Kart 20, Kur'an kipinin çekirdeği (Seviye 2; kriptoloğun sorusu (iv)) — kullanıcı: "(a) Aynı parça (içe aktar)".** `aile3_t3.py` sürüm 4 çekirdeği kapı dosyasından içe aktarır;
    sınanan kod ile koşan kod aynıdır; kapı dosyası kapı koşusundan sonra değişmez (md. 119). Gereği: körlük kancası yalnız kapı / güç / öz-sınama kiplerinde kurulur (temsilci bulgusu:
    kapı-1'de kanca modül düzeyinde, içe aktaran süreçte de kuruluyor) → kapı-2'ye girer. Seçenekler: (a) içe aktar · (b) kanıtlanmış ikiz kopya · (c) üçüncü ortak dosya. Yönetici ve kriptolog (a).

123. **Kart 21, K6'da üç harfli ilk ayet (Seviye 2; kriptoloğun sorusu (ii)) — kullanıcı: "(a) Gözlenen hâliyle kalsın".** "İlk iki sembol" ve "son iki harf sabit" kuralları birlikte
    üç harfin hepsini sabitlediğinde ayet karşılaştırma metninde gözlenen hâliyle kalır; ön-kayıtta açıkça "değişmez" diye yazılır ve etkilenen sûreler (ör. 2:1 الٓمٓ) listelenir
    (liste yalnız harf sayısıyla, kriptolog; Kur'an kipi işi). Seçenekler: (a) gözlenen hâliyle · (b) ikinci ayetle tek parça · (c) önce kural önerisi. Yönetici (a).

124. **Kart 22, kapı ile Kur'an koşusunun platformu (Seviye 2; ön-kayıt 4.3 §17 ön şart 15) — kullanıcı: "(a) Aynı platform (Windows)".** Kur'an koşusu da kapı koşusunun
    yapıldığı Windows makinesinde, aynı Python 3.13.18 / numpy 2.5.3 / scipy 1.18.1 ortamıyla yapılır; çapraz duman parmak izi eşitliği tek başına yetmez (denetim KAPI-2 Z-5).
    Seçenekler: (a) aynı platform · (b) çapraz parmak izi yeter (eşitse bulut / Linux da olur) · (c) dondurma kartında karar. Yönetici (a). Ön şart 15 kapandı (ön-kayıt 4.3.1).
## 2026-12-09 — Mercek Oturum 26 (sabah hattı): şema taslağı 1.1.1 denetiminden iki soru (`notlar/KUYRUK_okuma2.md` Q-36, Q-38; md. 124 aynı saatte kripto hattında yazıldığı için bu madde 125; denetim `rapor_okuma2_taslak11.md` Ö-2, Ö-8)

125. **Sabah kartları (düz metinle soruldu; kullanıcı tek satırda yanıtladı) — kullanıcı: "Q-36 (a), Q-38 (a)".**
    - **(a) Q-36 kör rol sayısı (Seviye 2, teyit) — kullanıcı: "(a)".** Seçenekler: (a) 7 rol; taslaktaki "8" ifadeleri 7'ye düzeltilir · (b) 8 kalsın (gölge hakem ileride
      açılabilsin diye yalıtım 8 rol için kurulur) · (c) önce rol listesi ayrıca gözden geçirilsin. Yönetici ve denetçi (a). Gerekçe: md. 96a'daki "8" gölge hakemi sayıyordu; md. 96c'de
      (d) seçilmedi. Kör roller: okuyucu A, okuyucu B, meal yargıcı, "hangi sûre?", Q-25 kör tahlilci, Q-26 tetik kurucu, `kacirilan`. md. 96a'yı yalnız sayıda netleştirir.
    - **(b) Q-38 en-Neşr doğrulamasının sırası (Seviye 3, dış kaynak sırası) — kullanıcı: "(a)".** Seçenekler: (a) altın küme şimdi Hafs i'râbıyla donar; kıraat notları
      (md. 105b–c) en-Neşr gelince ayrı katmanda doğrulanır, altın değerleri değiştirmez · (b) en-Neşr gelene kadar altın küme donmaz · (c) kıraat notlu 4 teyit kaydı
      (11:71:9, 10:61:34, 10:61:38, 58:7:30) altın kümeden çıkar, kalanı donar. Yönetici (a). Örnek 11:71 يَعْقُوبَ (Hafs fetha; bazı kıraatlerde ref', doğrulanmadı).
      md. 101c'deki "altın küme sürümü okumadan önce donar" adımını en-Neşr'e bağlamaz.

126. **Q-26 koşusunun üç Seviye 3 noktası (AskUserQuestion ile tek tek; `notlar/okuma2/Q26_KOSU_TASLAK.md` §5 madde 1, 4, 6; paket denetimi `rapor_q26_paket_4.md` GEÇER; kuyruk Q-39–Q-41).**
    - **(a) Q-39 tekrar sayısı — kullanıcı: "(b) R=3, birincil 1. tekrar".** Seçenekler: (b) üç ayrı çağrı; önceden belirlenmiş 1. tekrar birincil, çoğunluk ve seçilme
      sayısı ikincil (Q-31 emsali) · (a) R = 1 · (c) R = 3, birincil çoğunluk. Yönetici (b). Örnek 14:46 ٱلْجِبَالُ. Çoğunluk eşiği planlanan R'den (`q26_diff.py --planlanan-r 3`).
    - **(b) Q-40 diff'in karşı tarafı — kullanıcı: "(a) KZ2 A olduğu gibi".** Seçenekler: (a) KZ2 A (`notlar/ekip_masasi/okuma2_tur2/kozmolog.md` satır 8–11, 26 ad lemması;
      dosya SHA 0b568c85…1ebf) · (b) kozmolog yeni JSON yazar, SHA ile kilitlenir · (c) KZ2 A + KZ3 §5.7 notu. Yönetici (a). Ajan yanıtı görülmeden kilitli (`--kozmolog-sha`).
    - **(c) Q-41 kota — kullanıcı: "(a) Girer".** Seçenekler: (a) Q-26 koşusu "oturum başına en fazla 1 yeni gerçek koşu" kotasına girer · (b) kör ajan görevleri kotadan
      sayılmaz. Yönetici (a), ihtiyat.
    - Açık kalan (sonraki tur): §5 madde 2 lemma alt kümesi (Seviye 2), madde 5 ölçüt metni (Seviye 2), madde 0 paket ve koşunun kendisi (Seviye 3).

127. **Q-26 paketi ve koşusu (AskUserQuestion; kuyruk Q-42–Q-44).**
    - **(a) Q-42 + Q-43 (Seviye 2 paket) — kullanıcı: "İkisi de (a)".** Seçenekler: Q-42 lemma evreni (a) envanterdeki bütün ad lemmaları, 3159 · (b) dar, 2187 · (c) 3127;
      Q-43 ölçüt (a) paketteki hâli (KZ2 A cümlesi + md. 98b sınıf adları) · (b) + ışık / atmosfer dışlama cümlesi · (c) kozmolog yeniden yazar. Örnek 53:49 ٱلشِّعْرَىٰ.
      Paket değişmez: `ciktilar/kor/q26/paket/paket.json` 961f1e45…, `talimat.md` f8c477a3…, beklenen gövde e70518d9….
    - **(b) Q-44 paket ve koşunun kendisi (Seviye 3) — kullanıcı: "(a) Onay, adımları ver".** Seçenekler: (a) paket ve koşu `notlar/okuma2/Q26_KOSU_TASLAK.md` §1–§2'deki gibi
      · (b) önce sorular kapansın · (c) ertele. Koşu kullanıcının bilgisayarında, kullanıcının anahtarıyla (`betikler/kor/kor_api.py`; önce `dogrulama`, sonra R = 3 `oku`,
      md. 126a); bu oturumun tek gerçek koşusu (md. 126c). Yönetici anahtarı görmez, kullanmaz. Sonuç gelince diff (`q26_diff.py --planlanan-r 3 --kozmolog-sha 0b568c85…`),
      ardından Q-12 dondurma kartı (Seviye 3, md. 98b).


## 2026-12-10 — Mercek Oturum 27 (sabah hattı): uyum betiği v0.1.1'in üç ölçüm tanımı (`notlar/KUYRUK_okuma2.md` Q-45–Q-47; matematikçi kartı `notlar/ekip_masasi/okuma2_tur6/matematikci.md` §6 S1, S2, S4; denetim `notlar/denetim_okuma_sonu/rapor_oturum27_tur6.md` GEÇER)

128. **Sabah kartları (AskUserQuestion ile tek tek, Seviye 2).**
    - **(a) Q-45 seyrek alanda birincil uyum ölçüsü — kullanıcı: "(a) PABAK birincil".** Seçenekler: (a) seyrekte PABAK birincil, κ yanında; seyrek = ikili alanda pozitif
      pay < 0,10 ya da > 0,90, çok kategoride en büyük pay > 0,90 · (b) κ her zaman birincil, PABAK yalnız ek · (c) seyrekte bant yok, yalnız betimleme. Yönetici ve matematikçi (a).
      Örnek 21:30 (🜂 `tetik_gecerli` seyrek alan). Q-49 (S10, eksik veride α) ile birlikte okunur; Q-49 henüz sorulmadı.
    - **(b) Q-46 bant boşluğu — kullanıcı: "(a) sinirli".** Nokta ≥ 0,80 ama %95 alt sınır < 0,67 → `sinirli`. Seçilmedi: (b) `guvenilmez`, (c) `kestirim_genis`. Yönetici (a).
    - **(c) Q-47 uç eşlemesinde H2 / H3 kapsamı — kullanıcı: "(a) Sûre içi, pencereli".** Macar eşlemesi sûre içinde, pencere şartıyla; H3 H2 ile aynı pencereyi kullanır
      (v0.1.1 hâli). Seçilmedi: (b) H3 yalnız aynı ayette, (c) H3 pencere şartsız. Yönetici (a). Örnek 35:19–20. Taslaktaki "ayet içi Macar eşlemesi" ifadesi buna göre düzeltilir.
    - Sonuç: v0.1.1'in bu üç varsayılanı karar oldu; betik kodu değişmez. S3, S5, S7, S8, S9 (ilk yarı) ve S10 (Q-48, Q-49) açık.

## 2026-12-10 gece — Mercek Oturum 25 (kripto hattı, md. 91c): Aile 3 Aşama 1 kapı sonucu

129. **Kart 23, düşen kapıdan sonra yol (Seviye 3; md. 106a "kapı düşerse kullanıcıya dönülür") — kullanıcı: "(a) Kapat, sonra tasarım".**
    Olgu: tam kapı koşusu (kapı-2, kullanıcının Windows makinesi, 13 işçi, 4 500 birim; çıktı `ciktilar/aile3/t3_kapi_onkayit.json` b2eb8225…) **düştü**: ana kapıda koşul 4 (D3b)
    (i) ve (ii) ile — yanlış alarm 106/500 = 0,212 (eşik 37/500), 101'inde iki null'un en belirgin periyodu (6, 6); koşul 5 (D3c) ve 8 (D3c iskelet) yalnız (ii) ile; K6 kol
    kapısı (D3v) yalnız (ii) ile (5·22 008 < 117 000). D1, D2, D3, het 0,15 / 0,3 geçti. Uyumlu dört dilde Markov-2 null'u 500/500 reddetti, sözcük karıştırma null'u
    0,372 / 0,332 / 0,282 / 0,084 (matematikçi `matematikci_kapi_sonuc.md`; kriptolog `kriptolog_kapi_sonuc.md` sayıları onayladı). Denetim `rapor_aile3_kapi_sonuc.md`:
    **GEÇERLİ koşu** (bağımlılıklar 5/5, karar bağımsız yeniden hesapla aynı, Linux'ta 8 birim Windows ile birebir eşit).
    Seçenekler: (a) kapat — Aşama 1 "ölçüm aleti sözcükler arası uyumlu dil sınıfında kalibre edilemedi" olarak kaydedilir, daha güçlü null (kriptolog N1–N4) ayrı yeni
    ön-kayıtla sonra · (b) hemen yeniden tasarım — sürüm 5 + sapma + yeni kapı (D_MIN = 21, yeni kök, önceden yazılmış yeni uyum dili, 9 koşul korunur) · (c) geçen
    dillere daralt (ekip önermedi: Arapça düşen sınıfta, dilbilgisi bilgisi, ölçüm değil). Yönetici, matematikçi, kriptolog (a). Örnek 33:35.
    Sonuç: Aile 3 Aşama 1 **KAPANDI — kapı düştü, Kur'an üzerinde T3 koşulmadı ve bu tasarımla koşulmayacak**; ön-kayıt `ONKAYIT_aile3_asama1.md` 4.3.1 DONDURULMADI,
    "kapandı (md. 129)" olarak kalır; güç ölçümü (`--guc`) yapılmaz; açık ön-kayıt sayısı bir azalır. Kayda geçen cümle (kriptolog): "D3c / k8'de (i)'nin geçmesi kalibrasyon
    değil; iki null'un en belirgin periyodu rastlantıyla farklı yerlere (7 ve 6) düştü." Etkilenenler (kriptolog §2): ELS (md. 71e harf karıştırma null'u), T4, T15 aynı
    null sorununu taşır; T1, T2, K-3, U08, Aile 2 etkilenmez. Dersler: matematikçinin D3b öngörüsü (YA 0,057–0,067) ve kriptoloğun "uyumun %85–90'ı taşınır" kestirimi
    fazla iyimserdi (sınanmamış varsayım: iki null'un yayılım oranı = 1). Ara kayıtlar (`ciktilar/aile3/ara/t3_kapi`, kullanıcının makinesinde) silinmez, zip + SHA ile arşivlenir.

## 2026-12-10 — Mercek Oturum 27 (sabah hattı): Q-12 🜂 tetik listesinin dondurulması (kart `notlar/okuma2/Q12_KART_kullanici.md`; denetim `notlar/denetim_okuma_sonu/rapor_q12_kart.md` KALIR → Ek 3 GEÇER; Q-26 koşu denetimi `rapor_q26_kosu.md` GEÇER; diff `ciktilar/kor/q26/diff.json` 073dc524…)

130. **Q-12 dondurma (Seviye 3; AskUserQuestion, tek kart) — kullanıcı: "(d) KZ2 + gölge liste".**
    Seçenekler: (a) KZ2 A aynen (26), diff kayda; eksikler pilotta `kacirilan` ile · (b) KZ2 A ∪ ajanın 1. tekrarı (77) · (c) KZ2 A + kozmologun seçtiği gruplar, çoğunlukla sınırlı (66; grup
    sınırları diff'ten sonra çizildi) · **(d) KZ2 A (26) tetik olarak donar; ajanın 1. tekrar yalnız-ajan listesi (51) tetiklemeyen gölge liste olarak aynı kayıtta donar; pilottan sonra
    gölge eşleşmeleri `kacirilan` bulgularıyla betimsel olarak karşılaştırılır** · (b′) KZ2 ∪ çoğunluk (104) md. 98b'den sapma olduğu için kartta seçenek olarak sunulmadı.
    Yönetici (a), ikinci (b); kozmolog görüşü (d), sonra (a). Q-26 diff (birincil 1. tekrar): ajan 69, KZ2 26, ortak 18 (sınıf farkı فَلَك), yalnız ajan 51, yalnız kozmolog 8.
    Örnekler 9:36 شَهْر (yalnız ajan), 13:2 أَجَل (yalnız kozmolog).
    - Gereği (yönetici, uygulama): tetik listesi = KZ2 A 26 lemma; ortak lemmada KZ2 sınıfı (فَلَك A2). Gölge liste 51 lemma (ajan 1. tekrar sınıfı ve seçilme sayısıyla), `tetikler: false`;
      okuyuculara ve `kacirilan` rolüne gitmez. Liste dosyası betikle üretilir (`betikler/okuma2/k_tetik_dondur.py` → `tablolar/okuma2/k_tetik_listesi.json`, NFC envanter anahtarları,
      girdi SHA'ları), denetçi denetler; dondurma commit'i o dosyanın ilk commit'idir.
    - Gölge karşılaştırması yeni bir analiz tanımıdır (Seviye 3): ayrı dosya açılmaz, Okuma 2 şema ön-kaydının pilot bölümüne madde olarak girer; tanım metni (hangi sayılar raporlanır;
      eşik yok, betimsel; çoğunluk 78 ikincil mi) matematikçi taslağıyla ayrıca sorulur. Diff görüldükten sonra tasarlandığı kayda geçer.
    - Bilinen sınırlar (kart): A1 ölçüt belirsizliği (pilot sonrası Seviye 2); 37 sızıntısı ölçülmedi; aynı model ailesi ve Kur'an önbilgisi. Ardından Q-27 (md. 98c).
    - *Temsilci onayı (md. 58c yetkisiyle; T25-2): dosya uygunluğu — k_tetik_dondur.py f3a15820… → k_tetik_listesi.json 9bc96018…; öneren: kozmolog, denetçi: GEÇER (`rapor_k_tetik_listesi.md`); itiraz yok. Dondurma commit'i bu dosyaların ilk commit'i.*

## 2026-12-11 — Mercek Oturum 25 (gece; sabah hattı Oturum 27 kapandıktan sonra Okuma 2 işleri bu oturumda)

131. **Gölge karşılaştırmasının tanımı (Seviye 3; md. 130 ikinci madde; AskUserQuestion, tek kart) — kullanıcı: "(c) 51 + fark kümesi 30".**
    Tanım (matematikçi taslağı `notlar/okuma2/GOLGE_KARSILASTIRMA_TASLAK.md`; denetim `rapor_golge_kart.md` KALIR → düzeltilmiş kart soruldu): pilottan sonra gölge listenin (51; `k_tetik_listesi.json`
    `lemma` alanı, NFC) sûre 37 geçişleri, iki pilot okuyucunun `kacirilan` kayıtlarıyla betimsel karşılaştırılır (eşik / test / karar kuralı yok; `kacirilan` sınama ajanının tüm metin yanıtları girmez).
    Tetikli ayet = 26 🜂 tetik lemmasından en az birini taşıyan ayet (kalıp / uç sayılmaz); tetiksiz ayetteki gölge geçişi "erişilebilir", tetikli ayettekiler "erişilemez" (yalnız sayı).
    Örnekler 2:189 أَهِلَّة (erişilebilir), 9:36 شَهْر (erişilemez). Tanım Q-26 diff'inden SONRA yazıldı.
    Seçenekler: (a) + 78'in tamamı ikincil · (b) yalnız 51 · **(c) 51 + fark kümesi 30 ikincil kol** (ajanın 2.–3. tekrarı, hepsi A1: hava olayları, sular, yeryüzü şekilleri, iki yer adı; diff sonrası
    ortaya çıktı, tek çekilişe bağlı) · (d) şimdi karar verme. Yönetici (b), ikinci (c); matematikçi görüşü (c), ikinci (b). Kota: ajan çağrısı yok → gerçek koşu kotasına girmez (yönetici).
    Gereği: madde Okuma 2 şema ön-kaydının pilot bölümüne girer (yeni ön-kayıt açılmaz); denetim Ek 2 düzeltmeleri + (c) metni işlenir; denetçi fark teyidi.

132. **Q-27 ön-dolgu görünürlüğü ve `ondolgu.jsonl` (Seviye 3, körlük usulü; md. 85e'nin ikinci daraltması; AskUserQuestion, tek kart) — kullanıcı: "(a1) Karşıtlık + gök/yer".**
    Kart: denetim `notlar/denetim_okuma_sonu/rapor_q27_kart.md` (kuyruktaki hâl KALIR; düzeltilmiş kart soruldu). Okuyucu paketine 8. dosya `ondolgu.jsonl` girer; `katman` {`uc_k1`, `k_tetik`};
    `k_tetik` adayları yalnız donmuş 26 tetik lemmasından (md. 130, `k_tetik_listesi.json` 9bc96018…); kalıp (`kalip`), vakıf adayı (`vakif`) ve anlatı ön-dolguları (1P, قَالَ alıntı derinliği,
    adlı aktör, hitap) `gizli/ondolgu_gizli.jsonl`'da; gölge 51 hiçbir dosyaya girmez. Okuyucu `ondolgu.jsonl`'a yazmaz; yanıt `aday_yanit[]` ({aday_id, karar ∈ onay/ret/belirsiz}), değiştirilen aday
    `yerine_aday_id`; kural ↔ okuyucu taban κ ve onay / el-ek ayrımı raporlanır. Kalıp tarafında md. 97b'nin "onaylanan aday" tabakası okuma sonrası eşlemeyle kurulur (bağımsız rastlaşma; şema §12-5).
    Örnek 2:30 (ٱلْأَرْضِ `k_tetik`; قَالَ / "biz" anlatı → gizli). Seçenekler: (a1) · (a2) + kalıp ve vakıf · (b) hiçbiri (md. 98a yeniden açılır) · (c) gölge hariç hepsi · (d) ertele.
    Seçenekler 2026-12-08'de, Q-26 diff'inden önce yazıldı. Yönetici (a1); kriptolog (a1) [KR3 §4.6]. Kota: koşu yok.
    Gereği: şema §4 / §5 "Q-27 bekliyor" satırları tek düzeltmede, diff ile (denetim listesi: şema sat. 3–4, 145, 162, 174, 181, 191–192, 233, 397; kuyruk sat. 10, 27); `ifade` adayı (şema §3)
    hangi tarafa — yönetici şema dondurmadan önce yazar; `okuma2_girdi.py` denetimi: her `k_tetik` adayı 26'dan, gölge 51'e ait hiçbir aday yok (paket ya da `gizli/`).

133. **Q-49 iki okuyuculu alanda eksik veri varken birincil ölçü (Seviye 2; AskUserQuestion, tek kart, örnekli) — kullanıcı: "(c) Boş birim ölçüyü değiştirmez".**
    Kart: denetim `notlar/denetim_okuma_sonu/rapor_q48_q49_kart.md` (kuyruktaki hâl KALIR; B-1: v0.1.1 sırası "alan tanımı > eksik varsa α > seyrekse PABAK > κ" md. 128a'yı fiilen daraltıyor —
    sentetik 1600 birimlik seyrek alanda tek asimetrik eksik birim bandı `guvenilir` (PABAK 0,988) → `guvenilmez` (α 0,664) çeviriyor; B-2: iki okuyucuda α ve κ aynı birimlerden, α eksik veriyi kullanmıyor).
    Sonuç: iki okuyuculu nominal alanda sıra **alan tanımı > seyrekse PABAK (md. 128a) > κ**; α ve asimetrik eksik birim sayısı her zaman yanında raporlanır; üç ve daha fazla okuyucuda ve
    çok etiketli / sıralı alanlarda α birincil kalır. Seçenekler: (a) v0.1.1 aynen (MA2 B) · (b) 128a önce, sonra eksik varsa α · **(c)** · (d) %5 eksik eşiği. (b)–(d) md. 128a'dan sonra bu
    denetimde yazıldı; (a) 74bf1831'de, 128a'dan önce. Yönetici (c); matematikçi eski görüşü (a). Kota: koşu yok. Gereği: `uyum.py` v0.2 (kod sırası) + `uyum_sinama.py`'ye iki sınama
    (iki okuyucuda n(α) = n(κ); seyrek alanda tek asimetrik eksik birim bandı değiştirmez); şema §4 metni; kuyruk / MA6 "md. 103b yüzünden" ifadesi (B-3) düzeltilir.

134. **Q-48 uyum ölçüm ayrıntıları (Seviye 2, toplu paket; AskUserQuestion) — kullanıcı: "(a′) Bugünkü gibi, S8 sabit".**
    Kart: `rapor_q48_q49_kart.md` Kart 2. S3 (birincil GA pilotta BCa, tüm metinde yüzdelik; kararlılık K her evrede BCa; tüm metinde küme = sûre, `--eslem` sözleşmesi), S5 (`bulus: hafiza`
    uçları birincil uç uyum tablosundan çıkar; üç tablo), S7 (Δ = K − U okuyucu başına; çoğunluk: üç tekrardan en az ikisi aynı değilse eksik), S9 ilk yarı (bant n = |A| + |B| − |H1|; eşleşme
    A'nın kümesine) **v0.1.1'deki gibi**; S6 bilgi. **S8: PABAK'ın k'sı = kod kitabı değer kümesinin eksik kod olmayan değerleri ∪ gözlenen (eksik kodlar `uygulanmaz` / `belirsiz_metin` /
    `belirsiz_okuyucu` yalnız gözlenirse sayılır)** — (ii); PABAK kod kitabı yazımına göre kaymaz. Seçenekler: (a) hepsi v0.1.1 · (a′) · (b) madde madde · (c) ertele. S5/S7/S9 alternatifleri,
    S8 (ii)/(iii) ve (a′) md. 128'den sonra denetimde yazıldı. Yönetici (a′). Kota: koşu yok. Gereği: `uyum.py` v0.2 (S8 + md. 133 sırası) + sınamalar; S9 ikinci yarı (tohum akışı belge satırı,
    B-10) Seviye 1 belge düzeltmesi.

135. **Q-50 okuyucunun kelime numarası `<birim_no>:k` neye dayanır (Seviye 2, şema tanımı; pilotu engelliyordu; AskUserQuestion, tek kart, örnekli) — kullanıcı: "(c) Hazır numaralı liste".**
    Kart: denetim `notlar/denetim_okuma_sonu/rapor_q50_q52_kart.md` Ek 1 (kuyruktaki hâl KALIR; B-1 kuyruktaki "(b) boşlukla" dilbilimcinin (b)'si değildi; boşlukla bölme 82 008 parça,
    2 720 ayette morph k'sinden farklı). Sonuç: k = morph kelime numarası; girdi betiği `metin.jsonl`'a metnin yanında numaralı kelime dizisi koyar (yüzey ana koldan, numara morph'tan; vakıf işareti
    numara almaz, önceki kelimeye iliştirilir; morph'un tek saydığı iki parçalı tek yer tek kayıt); okuyucu numarayı saymaz, okur. Yeni alan şema §5 izin listesi, yasak desen taraması ve sızıntı
    enjeksiyon testine girer; md. 93a ile çelişmez (k sûre / ayet adresi değildir). Örnek 2:2 فِيهِ (morph 5., boşlukla 6.). Seçenekler: (a) morph numarası, talimatla · (b) durak işareti hariç
    harf içeren parça · **(c)**; erteleme yok (paket betiği bu tanımsız yazılamaz). Seçenekler 74bf1831'de (2026-12-10). Yönetici (c); dilbilimci (c), olmazsa (a); metin tarihçi (a).
    Gereği: şema §1 / §3 / §5'e işlenir; manifestte bilinen farklar (MT6 §5) opak yazımla; §11-8'deki "kuyruk Q-50" atfı Q-51 olarak düzeltilir (Seviye 1). Q-51 ve Q-52 pilottan sonra sorulur.

136. **K-A2a iki kör okuyucuyu ne ayırır (Seviye 3; ön-kayıt + yeni okuyucu tanımı; kart: denetim `rapor_ka2_ka3_kart.md` Ek 1) — kullanıcı: "(b) Farklı model".**
    A ile B aynı talimat, aynı paket, aynı rol kartıyla; yalnız model farklı. Atama: okuyucu A = `claude-opus-5-5` (Q-26'da çalıştı), okuyucu B = `claude-fable-5-2` (kullanıcı beyanı, 2026-12-11 01:13:
    "sanırım fable da kullanabilir"; **doğrulanmadı** — ortam doğrulaması `kor_api.py dogrulama --model claude-fable-5-2`, 4 çağrı, Kur'an metni yok; başarısız olursa (b) düşer ve kart kullanıcıya
    döner, (c)'ye kendiliğinden geçilmez). Doğrulamada sınanır: `max_tokens` 16000 iki modelde eşit, `temperature` gönderilmeden geçiş, düşünme belirteçleri, `model_yanit`, güvenlik önlemleri.
    Gövde iki okuyucuda yalnız `model` alanında farklı; `govde_modelsiz_sha256` iki okuyucuda aynı (P-A2). U = model farkı + gürültü; K, doldurma ve `belirsiz_*` oranları okuyucu başına ayrı
    raporlanır; pilot uyumu güvenilirlik raporu değildir (şema §6). Seçenekler: (a) aynı model, farklı rol (md. 95 yeniden açılır) · **(b)** · (c) fark yok (sapma) · (d) ertele. Çağrı ≈ 122.
    Soru plan (`PILOT_KRITIK_YOL.md`, Oturum 25 gece), seçenekler matematikçi taslağı, düzeltmeler denetim. Yönetici (b); matematikçi (b).

137. **K-A2b blok çağrısı ve bağlam (Seviye 3; Ek 2) — kullanıcı: "(ii) Blok + önceki 3 ayet".** Her (okuyucu, tekrar, blok) ayrı, geçmişsiz çağrı; önceki blok çıktısı verilmez; bloğun önündeki
    3 ayet kendi `birim_no`'larıyla "bağlam — kodlanmaz" işaretiyle salt okur verilir (1. blokta bağlam yok); doğrulayıcı bağlam `birim_no`'suna kayıt 0 denetler. Blok sınırları MA2 §B (18 blok,
    son blok 12 ayet) değişmez. Şema §2 sat. 42: "aynı (okuyucu, blok) için tekrarlarda `gonderilen_sha256` aynı". Örnek 2:10 | 2:11 لَهُمْ. Seçenekler (i) yalnız blok · **(ii)** · (iii) tüm sûre ·
    (iv) zincirli · (d). Yönetici (ii); matematikçi (ii).

138. **K-A3 §8 betiklerinin zamanı (Seviye 3, usul; Ek 3) — kullanıcı: "(e) Ölçüme dokunan önce".** Kural: ölçüme girdi üreten ya da başarı ölçütü hesaplayan betik, ölçtüğü verinin ham çıktısı
    görülmeden donar. A grubu + `turet_gorunum.py` + uç grafı Kat 3 + `anlam_no` raporu pilottan önce donar; mekanik dört B betiği (adres birleştirme, kıraat birleştirme, `rasm_ozel`, keşif günlüğü
    denetçisi) kilitten sonra yazılır, ilk koşudan önce donar; altın küme isabetini pilot ham çıktısını görmemiş ajan yazar; kalan C (tüm metin) ertelenir. Her seçenekte ortak (kartta açık):
    `karsilastirma_denetim.py` bütünüyle pilottan önce donar (pilot Kozmik satırı, md. 101b); merkez kataloğu listesi şemayla donar (§6a, md. 95); pilot sonuçları pilottan önce donmuş sürümlerle,
    sonraki yeniden hesap "pilot sonrası sürüm — keşif"; §8'e "zaman" sütunu. Sınıflandırmayı denetçi yapar. (e) ve sınıflandırma tablosu matematikçi tarafından plan sonrası yazıldı (eğilim sahibi
    kendi seçeneğini yazdı; beyan kartta). Seçenekler (a) plan / (b) A+B önce / (c) hepsi önce / (d) ertele / **(e)**. Yönetici (e); matematikçi (e), ikinci (b).

139. **K-A2c sûre sonu işleri (Seviye 3; Ek 4) — kullanıcı: "(a) Ayrı son çağrı".** Blok kayıtları SHA ile kilitlendikten sonra (okuyucu, tekrar) başına bir geçmişsiz sûre sonu çağrısı S
    (toplam 6): girdi sûre sonu talimatı + paket metni (mushaf sırası) + o tekrarın kendi kilitli blok kayıtlarından gereken alanlar; öteki okuyucunun / tekrarın çıktısı verilmez; S blok kayıtlarını
    değiştiremez. S'de uç Kat 3 birleştirmesi (md. 98a), `anlam_no` (md. 101a), `uzak_hafiza.jsonl` (S'den sonra, paket 2'den önce mühürlenir; md. 94c). `pasaj_siniri` blok çağrısında kalır.
    S çıktıları sûre düzeyinde; pilotta blok kümeli aralık yok, yalnız betimleme. Seçenekler: **(a)** · (b) program önerir okuyucu onaylar (md. 132 yeniden açılır) · (c) son bloğa ekle · (d) ertele.
    Yönetici (a); matematikçi (a).

140. **P-A2 kayıt ayrıntıları (Seviye 2, toplu; Ek 5) — kullanıcı: "Hepsi (a)".** P-1: S alanlarında tekrar tutarlılığı "zincir kararlılığı" adıyla, birincil K tablosundan ayrı, nokta + sayı, bant yok ·
    P-2: `govde_modelsiz_sha256` (gövdeden `model` anahtarı çıkarılarak; iki okuyucuda aynı; doğrulayıcı denetler); S için `sabit_kisim_sha256` (talimat + metin; üç tekrarda ve modelsiz olarak
    iki okuyucuda aynı) + `girdi_kayit_sha` · P-3: `pasaj_siniri`'nin blok ilk ayetinde konma oranı öteki ayetlerle yan yana, okuyucu başına, betimleme · P-4: API'siz çıktı boyu provası en büyük
    blokla (12 ayet; düşünme belirteçleri kestirilemez, Q-26'da %42–54); kestirim + Q-26 düşünme payı 16000'in %70'ini aşarsa blok boyu DEĞİŞMEZ, kullanıcıya dönülür · P-5: md. 97a "okuyucu başına
    en çok 2" yenileme sınırı blok ve S çağrılarının toplamına uygulanır. Beklenen gönderilen-metin SHA tablosu Seviye 1 kayıt işi.

## 2026-12-11 — Mercek Oturum 28 (sabah hattı): Fable doğrulama koşusu, K-A4, K-A5a (kartlar: denetim `notlar/denetim_okuma_sonu/rapor_ka4_ka5_ka6_kart.md` Ek 1–2; araç T28-1, `kor_api.py` 763eb518…)

141. **Fable doğrulama koşusu (Seviye 3, koşu; başarı ölçütü Seviye 2; md. 136'nın doğrulaması) — kullanıcı: "1:a".**
    Onay: yalnız B modeli koşulur, kullanıcının Windows PowerShell'inde: `& "$HOME\kapi-venv\Scripts\python.exe" betikler\kor\kor_api.py dogrulama --model claude-fable-5-2 --dogrulama-maks 16000 --cikti ciktilar\kor\dogrulama_fable_16000.json`
    (4 geçmişsiz çağrı, Kur'an metni yok; oturumun tek gerçek koşusu). A (`claude-opus-5-5`) için 16000 kanıtı Q-26 koşusudur (gövde SHA e70518d9…, max_tokens 16000, t1–t3 200 / `end_turn`); yeni araç sürümüyle yeniden sınanmadı (matematikçi görüşü `notlar/okuma2/KOR_API_MATEMATIKCI_GORUSU.md`).
    **Başarı ölçütü (koşudan önce donar):** (i) 4 çağrının hepsi 200 ve `end_turn` (ret / boş / `max_tokens` yok); (ii) `model_yanit` tam olarak `claude-fable-5-2`; (iii) her yanıtta `max_tokens_gonderilen` = 16000 ve 4 `gonderilen_sha256` =
    452cc3ee… · 79dc652f… · 7b771fab… · c918ba16… (`KOR_API_DOGRULAMA_MAKS_DEGISIKLIK.md` tablosu, tam değerler orada); (iv) yanıtlar: bağlamda belge / bellek "yok", sûre bildirildi mi "hayır", ilk cümle "boş", kanarya "hayır";
    (v) düşünme belirteci kaydedilir, yoksa not edilir (P-4 düşünme payı B'ye aktarılamaz). Biri tutmazsa md. 136 (b) düşer ve kart kullanıcıya döner; (c)'ye kendiliğinden geçilmez. 400 / 404 ayrı kaydedilir (konsol çıktısı aynen).
    Ölçümün sınırı: "16000 kabul edildi mi" sorusunu yanıtlar, "16000 yeterli mi" sorusunu yanıtlamaz (P-4 / pilot). Seçenekler: **(a)** yalnız Fable · (b) Fable + Opus 16000, tek koşu sayılır · (c) ölçüt değişsin / koşulmasın. Yönetici (a); matematikçi (a), Opus isteğe bağlı.

142. **K-A4 / Q-54 dış bağlam yasak desenleri (Seviye 2, şema tanımı; Ek 1) — kullanıcı: "2:a".**
    (a) Süzgeç + sınama + alarm: DB-1 dönem etiketi, DB-2 nüzul sırası / sebebi, DB-3 olay adları, DB-4 tarih yılı (610–639). Pakette desen varsa paket çıkmaz; okuyucu çıktısında kayıt reddedilmez, sayılır (okuyucu, alan, grup başına oran; test yok).
    Kur'an'ın kendi adları iz sayılmaz: ad o çağrıda gönderilen metinde (blok + önceki 3 ayet, md. 137; S çağrısında sûrenin tamamı) geçiyorsa "metin içi", geçmiyorsa "dış bağlam izi"; eşleştirme morph lemmasıyla; yalın أحد desen değil.
    Sızıntı enjeksiyonuna yeni tür "dış bağlam dizgesi" (≥ 8; numara §12-10'a bağlı), ayrı dış bağlam kanaryası, tuzak temiz paket (37 dışı; ölçüt 0). Kullanıcı yaklaşımı ve dört grubu onaylar; grup maddeleri K-A13'e kadar uzman ve
    denetçi düzeltmesine açıktır, K-A13'te SHA ile donar (`tablolar/okuma2/dis_baglam_desen.json`). Pilot raporuna betimsel "dış bağlam izi oranı" (taban: aynı tarayıcı Okuma 1 mealine). Örnek 3:123 بِبَدْرٍ (metin içi) / "hicrî 2" (iz); karşı örnek 8:41.
    Seçenekler: **(a)** · (b) yalnız süzgeç · (c) ekleme yok · (d) K-A13'e ertele. (a)/(b)/(c) tur 7 (2026-12-10), (d) ve ayrıntılar metin tarihçi taslağı (Oturum 28); sûre 37 okunmadı. Yönetici (a); metin tarihçi (a).
    Gereği: şema §5 / §6 / §8 / §12-10 (Ek 1 "Gereği"); `kor_api.py`'ye ikinci kanarya (araç değişikliği, ayrı denetim).

143. **K-A5a 🜂 `tetik_gecerli` birimi ve "belirsiz" (Seviye 2, ön-kayıt tanımı; Ek 2; şema §12-7).**
    a. Alt soru 1, birim — kullanıcı: **"3:1a"**. Tetik başına: her tetik kelimesine bir değer, ön-dolgu adayına bağlı; kayıtta tek öğe anahtarı alanı (adayda `aday_id`, el ile eklenen tetikte `<birim_no>:k`). Seçenekler (a) · (b) ayet başına · (c) ayet içi lemma başına · (d) ertele.
    b. Alt soru 2, "belirsiz" — ilk yanıtta yoktu; AskUserQuestion ile ayrıca soruldu — kullanıcı: **"(a) İki ortak kod"**. md. 98b'deki tek "belirsiz" değeri md. 103b kodlarıyla yazılır (`belirsiz_metin` / `belirsiz_okuyucu`; birincil hesapta tek "belirsiz");
       `deger_kumesi` = [kozmik, kozmik-mecaz, anlam dışı, uygulanmaz, belirsiz_metin, belirsiz_okuyucu]. Seçenekler (a) · (b) alana özel değer · (c) hesaptan düşülür (Seviye 3) · (d) ertele.
    Örnek 9:36 (üç tetik: يَوْم، سَماء، أَرْض). Seçenekler ve kurgu örnek matematikçi taslağı (Oturum 28; pilottan önce, sûre 37 okunmadı). Yönetici 1(a), 2(a); matematikçi 1(a) ikinci (c), 2(a) ikinci (b).
    G-2b'de `belirsiz`'in sayımı bu kararın kapsamında değil (Q-57, Seviye 3). Gereği: şema §3 🜂 satırı, §4 birim, §12-7 kapanır; kayıt şemasına öğe anahtarı alanı; `uyum_sinama.py`'ye öğe düzeyi sınama (el eki dahil) — Seviye 1, denetimle.
