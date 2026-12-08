# ÖN-KAYIT TASLAĞI — Okuma 2 kayıt şeması (Evre 1)

**Durum: TASLAK 1.0 — DONDURULMADI; kararlar `KUYRUK_okuma2.md`'de bekleniyor; dondurma Seviye 3.** 2026-12-08. 0.4 (e5e5f67) + denetçi son kontrolü (`okuma2_tur5/denetci_son.md` = DNs: "1.0'a hazır, kararlar beklenir"). Önceki: denetçi yeniden denetimi (`okuma2_tur4/denetci_yeniden.md` = DNy), tur 5 (DN5, KR5, DB5). Bağlayıcı: md. 83–89.
Taslak **karar içermez**; seçimler `notlar/KUYRUK_okuma2.md`'dedir (Q-n). Kartlarda olmayan her şey "(yönetici önerisi)" etiketlidir.
Kaynak kısaltmaları (`notlar/ekip_masasi/okuma2_tur{2,3}/`): DB = dilbilimci, KR = kriptolog, MA = matematikçi, KZ = kozmolog, MT = metin tarihçi,
KD = korpus dilbilimci, DN = denetçi; rakam tur no (`okuma2_tur{2,3,4,5}/`; DB3 §2 = dilbilimci tur 3, bölüm 2).

## 0. Yönlendirici ilke (md. 84b, kullanıcının sözü)
"Kur'an ne anlatıyor, kendi anlatısında kavramlar neler, hangi uçlara dokunuyor; her tanım Kur'an'a dayalı."
→ Üç içerik katmanı: **anlatı**, **kavram** (metin içi tanım), **uç** (metnin kendi işaretli karşıtlıkları). Dış sözlük / tefsir / kuram ikincildir,
grafa girmez; birincil filtreye giren dış kuram `kuram_kaynagi: dis_arac` etiketi taşır (DN3 C-8; ad KD4, kapalı küme {`metin_ici`, `dis_arac`} DB4 §3). Etiketin "birincil olmaz" sözünü karşılayıp karşılamadığı → Q-30 (DNy (4)).

## 1. Birimler, kimlikler, dosyalar (K-2 çözümü)
- **Opak kimlik:** `birim_no` tohumlu rastgele (ör. 6 hex), sırasız; okuma sırasını yalnız girdi dosyasındaki satır dizilimi taşır (MT3 §2.2; KD3 §5.1; DN3 C-2).
  Token adresi okuyucu tarafında `<birim_no>:k`, segment `<birim_no>:k:p` (KD3 §5.1; DB3 §1, §4.1). Okuyucunun yazdığı ya da gördüğü hiçbir alan
  `s:a` / `s:a:k` taşımaz (DN3 K-2). `kayit_id` okuma sırasında `birim_no` ile kurulur (KD3 §5.1).
- **Okuyucu kaydı:** `okuma2/kayit/<okuyucu>/<paket_id>.jsonl`; `paket_id` opak, dosya adında sûre yok. Birim başına bir satır; katmanlar alt nesne
  (`metin{}`, `dil{}`, `kavram{}`, `anlati{}`, `mercek{}`); satır donduktan sonra değişmez (KD3 §4).
- **Sonradan kuralla eklenen alanlar** (`adres`, kıraat, `rasm_*`, `tanima_dogru`, `kiraat_dil_notu`): `okuma2/ek/<alan>.jsonl`, `kayit_id` ile birleşir (KD3 §4; MT3 §4.7).
  `birim_no → s:a:k` eşlemesi **okuma bittikten sonra** betikle yapılır; eşleme `okuma2/gizli/`de, manifestte yalnız SHA'sı (MT3 §4.2; DN3 K-2).
- **Yalnız eklenebilir yan dosyalar:** `kavram_bag.jsonl` (tanım kenarları; `karsit` türü yok) ve `uc.jsonl` (uç kaydı), şemaları ayrı (KR3 §4.1);
  Kat 3 birleştirmeleri `uc_birlestirme.jsonl` (KD4 §10-1); `dis_not.jsonl` (ad tekleştirildi, DB2 C; KR3 §4.1); `kesif_gunlugu.jsonl` (SHA zincirli, KR2 C);
  `karsilastirma/kozmik.jsonl` (md. 85i). Tek dosya önerisi geri çekildi (KD4). Kenar / uç / birleştirme dosyaları aynı soyağacı bloğunu (§2) ve opak kimlik biçimini taşır (KD4).
- `birim_turu` kuralla dolar, okuyucuya gösterilmez (KD3 §5.2). Ayetler arası söz birimi için `soz_birimi_id`; `iliskiler[]`'e `gonderge` türü (DB3 §4.6).
- Şema `okuma2/sema/okuma2.schema.json` + `DEGISIKLIK.md`; küçük sürüm alan ekler, büyük sürüm anlam değiştirir; okuma ortasında büyük sürüm yok (KD2 C).

## 2. Soyağacı (her satırda; KD2 A + KD3 §3 + DN3 N-3) — kuyrukta Q-15
`kayit_id` · `okuyucu` + `model` / `model_surum` · `tarih` (UTC) · `sema_surum`, `kodkitabi_surum` · `girdi_sha` (metin + kod kitabı + talimat, KD2 A; + kural özeti, DN4 §10-7; + `ondolgu_sha`, KR5)
· `taban_sha` **her satırda** · `morph_sha`, `morph_duzeltme_sha` (okuyucu ham morph görse de; MT3 §4.2) · `manifest_sha` · `liste_sha{}` (B3, uç kalıpları,
🜂 tetiği, merkez kataloğu) · `tohum` (örneklem satırlarında) · `korluk` (+ `ihlal_notu`) · `uretim` (kural: betik + `betik_sha` + komut / el: okuyucu) · `karar` · `degistirildi`.
Tekleştirmeler (KD3 §3): kriptoloğun `kaynak` → `uretim`; boole `belirsiz` → üç eksik değer (§4); `bulunus_yolu` → `bulus`; `kaynagi_tanidi` soyağacından çıkar,
**tek yeri metin katmanı**. **T / E / K kod kitabı girişinde** (madde 11) iki sütunla: `yontem_sinif`, `icerik_sinif`; değer düzeyinde K için `deger_sinif`
tablosu (ör. `konusan: Allah`). Satır yalnız `kodkitabi_surum` taşır; doğrulayıcı her alanın girişte sınıfı olduğunu denetler (KD4 §10-4; Q-16 ile bağlı).
**İlkeler:** üreticisi depoda ve SHA'sı kayıtta olmayan türetilmiş alan şemaya girmez (KD2 A). Bütün alanlar tek tabloda raporlanır, **seçici raporlama yok** (MA2 B).
Okuma 2'den doğan her test **motive eden ayetleri dışlar** (MA2 E). Kur'an'a özgülük yalnız kontrol korpusuyla (md. 53d, 85j).

## 3. Katmanlar ve alanlar
**Metin** (MT2 A, MT3 §3–4). `adres` (sonradan) · `birim_no` · `metin_sha` · `kol` · `rasm_ozel`, `rasm_kaynakli` (sonradan kuralla; pilot girdisinde yok, MT3 §4.7)
· `kiraat_bayrak` {`bilinmiyor`, `yok`, `var`, `belirsiz`} — `bilinmiyor` ≠ `belirsiz`; plan eşlemesi: "belirsiz (liste eksik)" → `bilinmiyor`, "belirsiz (tohum / bellek)"
ve doğrulanmamış `celiskili` → `belirsiz`; bayrak `kiraat_bayrak.json`'dan türetilir · sûre düzeyi `kiraat_kapsam` {`tam`, `eksik`}: `yok` yalnız `tam`da; `bilinmiyor`
hiçbir analizde `yok` sayılmaz · `add_farki` `bilinmiyor` (dış kaynak kararı yok) · `nuzul` null (md. 85l) · `kaynagi_tanidi` — **tek değer kümesi:** MT2 kümesi,
`sure` → `buyuk_bolum` adlandırmasıyla (KD3 §1): {`hayir`, `kuran`, `buyuk_bolum`, `buyuk_bolum_ve_birim` (yönetici önerisi: `sure_ve_ayet`'in aynı kuralla adı), `emin_degil`, `beyan_yok`};
`emin_degil` ≠ `beyan_yok`; **iki yönlü raporlama:** `emin_degil` bir kez `hayir`, bir kez `kuran` sayılarak raporlanır, oranı ayrıca verilir; bu değerde
`tahmin_adres` isteğe bağlı (KR4 §10-3) · `tahmin_adres` · `tanima_dogru` (sonradan). Kontrol turunda ayrıca `kaynak_tahmini` {kuran, kuran_disi, emin_degil} (KD3 §1).
Kıraat farkı olan tokenda lemma çapası Hafs tabanıdır; farklı okuyuş yalnız `dilbilim_notu`nda (MT3 §1). Kayda not: "i'râb Hafs okuyuşuna göre" (MT2 C).

**Dil** (DB2 A, DB3). Kelime `<birim_no>:k`, lemma / kavram / gönderge segment `:p` · `morph_suphe` · `irab_islev` · `karsilik` + `karsilik_kaynak` · `meal`,
`meal_surum`, `meal_hiza` · `gonderge {zamir, hedef | metin_disi | belirsiz}` (DB3 §1) · **`baglac_islev`** {zaman sırası, anlatım-rütbe sırası, belirsiz};
kapı: yalnız iki 🜂 tetik lemması arasındaki و / فَ / ثُمَّ / بَعْدَ ذَٰلِكَ (KZ3 §2); kod kitabı ve karar ağacı dilbilimcinin, بَعْدَ zarf olarak ayrı değer (DB3 §1)
· `kiraat_dil_notu` {yok, ses / imlâ, sarf, i'râb, lemma / kök} (sonradan; ek tur yalnız son ikisinde; DB3 §1, §4.8) · `lemma_oto` yer tutucu, CAMeL onayına dek
`bilinmiyor` (md. 85k; KD3 §5.3). `aktor_rol` ile `irab_islev` eşlemesi kod kitabında, biri ötekinden kopyalanmaz (DB3 §3).
**i'râb çelişkisi kuralı (Q-3 (a)'ya bağlı):** okuyucu i'râbı ile `morph_duzeltme` çelişirse ikisi de yazılır, sayımlar düzeltilmiş katmanla (MA3 §2; DB2 F1).

**Kavram** (DB2 B, DB3, MA3 §1). Kimlik = morph lemması (NFC, `LEM:`), envanter morph SHA'sıyla kapalı (Q-1). **Birincil analiz birimi lemma**; `anlam_no`
yalnız ikincil kol; açılış kuralı donar: her anlam ≥ 2 tanık ayet, en az biri ayet içi işaretli (B3 kalıbı ya da i'râb farkı), karar sûre sonunda, gerekçe + SHA
zinciri; açılan anlam sayısı betikle raporlanır (MA3 §1; Q-23). **رَبّ (Rab)'de `anlam_no` yok;** tek yer `rab_gonderge` (DB3 §3). Çok sözcüklü `ifade`: betik izafet
ve sıfat tamlaması adayı çıkarır, okuyucu onaylar; kimlik sıralı lemma demeti (DB3 §1). `islev` **9 değer** (`karsit` çıkar): `tanimlanan`, `tanimlayan`,
`olumsuz_tanim`, `ornek`, `es`, `kosul`, `sonuc`, `nitelik`, `anma` (varsayılan); **bir birincil + en çok bir ikincil**, MASI-α + birincil için κ (DB3 §1–2).
`uc_id[]` + `kutup` (a / b) `uc.jsonl`'dan **türetilir, salt okunur**; doğrulayıcı iki yönde denetler (DB3 §2; KR3 §2). Tanım kalıpları soyut adlarla
(`hasr_edati`, `sart_cevabi` …), QAC dizgeleri eşleme tablosunda (KD3 §5.4); kalıplar nahiv bilgisidir: `kuram_kaynagi: dis_arac` (DN3 C-8; KD4), sınıf E, K-SORU K
(DB3 §1; KD3 §1). K-DİĞER ve `tetik_kaynak` izlenir. Kenar: 1 tanık yeter; "tanım özeti" ≥ 2 ayrı ayet (DB3 §1). `bulus` {okuma, konkordans, hafiza};
`hafiza` kenarları birincil graftan çıkar (KR3 §1). Uzak bağlantılar → Q-9. K-NEFY'deki لَٰكِنَّ hem tanım kenarı hem uç `duzeltme` doğurabilir; çifte yazım değil (DB3 §2).

**Anlatı** (KR2 A, KR3). `konusan`, `muhatap`, `hitap_bicimi` (md. 72 açık kural), `alinti_derinlik`, `kip` (çok etiketli), `sahne`, `aktor_rol`, `rab_gonderge`,
`pasaj_siniri` (blok sonunda donar). Birim söz birimi (kelime aralığı); ayet özeti betikle. Yeni: **`cevap_araligi`** (token aralığı | `hazf`; kapı: `kip ∋ yemin`
ya da K-SORU; KR3 §1). Kur'an'a özgü değerler için `ust_kod` eşlemesi (ör. Allah → anlatıcı-tanrı; KD3 §5.5); `konusan: Allah` K sınıfı, kontrolde `uygulanmaz` (KR3 §4.5).

**Uç** (KR2 B, KR3, DB3). Kat 1 donmuş işaret listesi (7 tür: `esitsizlik`, `iki_grup`, `yon`, `duzeltme`, `tibak`, `karsilik`, `ara`); yöntem E, `iki_grup` K,
kutup listesi K (KR3 §1; KD3 §2). Kalıplar belâgat bilgisidir: `kuram_kaynagi: dis_arac` (DN3 C-8; KD4). **Tıbâk tanımı** (DB3 §1): (i) aynı ayet, (ii) aynı söz türü,
(iii) aynı sözdizimsel konum (وَ ile ma'tûf ya da paralel cümlede aynı işlev), (iv) farklı lemma; betik yalnız (i)–(iii)'ü aday gösterir, **zıtlık sözlüğü yok**,
zıtlığı okuyucu onaylar → `tibak` el. Alt tür **`tibak_selb`**: aynı lemma + olumsuz (39:9; DB3 §1). Kat 2 kaydı (KR2 B): `uc_id`, `isaret_turu`, `isaret_token`,
`kutup_a/b` {token aralığı, lemma, `olumsuz`}, `pencere` **ayet anında {ayet, ±3}** (N = 3 onaylı; sûre sınırında kesilir, kesilen pencere bayraklanır; MA4 §2), `pasaj` değerini **blok sonunda betik** yazar (KR3 §4.4), `iliski` kapalı
{karsit, derece, gecis, ara} + üç eksik değer, `diger` yalnız pilotta (KR3 §1), `yon`, `ara_ogesi`, `uretim` {kural_onay, el_ek}. Kutup adı metindeki lemmadır.
Kat 3 uç grafı betikle; okuyucu yalnız aynı kutbu birleştirir, kayıt `uc_birlestirme.jsonl` (KR2 B; KD4). Kayıt zamanı → Q-10. Kutuplar iki ayete yayılıyorsa
uç **ikinci kutbun ayetinde** yazılır; reddedilen kural işaretleri ve kuralsız `bulus: okuma` uçları ayrı sayılır (DB4 §1). **Kör çift kolu pilottan itibaren** (MA3 §6).
Uç kaydında **`bulus`** {okuma, konkordans, hafiza}; `kaynagi_tanidi` metin katmanından `birim_no` ile salt okunur birleşir; **`hafiza` uçları birincil uç grafından
çıkar**, ayrı tabloda; pencere dışı kutupta `konkordans` doğrulayıcıda uyarı (KR4 §10-3).

**🜂 Mercek** (KZ2 B, KZ3). `k_tetik` (lemma düzeyi; dizgeler envanter anahtarlarından NFC; envanterde olmayan dizge listeye girmez; KZ3 §3) · **`tetik_gecerli`**
{kozmik, kozmik-mecaz, anlam dışı, belirsiz} (KZ3 §3) · K1 yalnız sınıf, kuralla; bağlam tanımı `kavram_bag`'dan okunur (KZ3 §2) · K2 yön = A4 tokenının göndergesi;
`sahne` ile karşılaştırma tutarlılık denetimidir (KZ3 §5.3) · K3 `olcek` sabit sıralaması dış kuramdır: `kuram_kaynagi: dis_arac` (DN3 C-8; KD4) · K4 · **`uc` alanı silinir, `kozmik_kutup` açılmaz**;
yalnız betik `uc_id[]` yazar (kutup lemması `k_tetik`'te ise bağ; KZ3 §2; KR4 §10-2 ad önerisini geri çekti). Konum sınıfı ileride gerekirse K2 alt değeri olarak,
`dis_arac` etiketiyle, yeni ön-kayıtla açılır (KR4). Liste sınıfı: yöntem T / içerik E, eşleme tablosu md. 53d ön-kaydında; `cift` T (KD4 §10-4). `cift` ve `sira` (i)(ii)
türetilmiş görünüm; `sira` (iii) → dil katmanı `baglac_islev` (KZ3 §2). `kacirilan`: birim tetiklenmemiş ayet; ifade token aralığı; sayısı raporlanır, α yok (KZ3 §1).
`anlam_no` donunca tutarlılık raporu: "anlam dışı" ↔ fiziksel olmayan `anlam_no` (KZ3 §3).

**Karşılaştırma** (KZ2 C, KZ3 §4, MT3 §1, DN3 C-8/C-9). Ayrı dosya, `pilot` {evet: yalnız biçim denetimi}. `metin_ici_tanim` yerine yalnız `kavram_id` (DN3 C-8).
`klasik_anlam` + `klasik_kaynak` + `klasik_dogrulama` (kaynak gelene dek `bellekten_dogrulanmadi`) + `klasik_sha`; en az iki tür tanık (rivayet tefsiri + lügat; MT3 §1).
`benzerlik` her klasik görüş için ayrı **ya da** zorunlu `secilmeyen_gorus` (DN3 C-9) → Q-28. `bilim_kavrami`, `bilim_durumu`, `bilim_kaynagi` (dış kaynak; Q-21),
`tur`, `benzemeyen_yanlar` ≥ 2, `guven` L / T / Y, sabit `etiket` "karşılaştırma — eşleştirme değil", `okuma_kaydi_sha`. **Sıra:** okuyucu + denetçi kayıtları
kilitlenir → dilbilimci klasik alanları yazar, SHA alır → kozmolog bilim alanlarını `klasik_sha` ile yazar → denetçi tarar (KZ3 §4). **Yasak ifade listesi donar:**
örtüşür, uyuşur, işaret eder, haber verir, doğrular (DN3 C-9) + önceden haber, mucize, keşfetti, bilim doğruluyor (KZ2 C). Sayım yasağı (KZ2 E).

## 4. Kod kitabı ve uyum (MA2 A–B, MA3)
- Alan girişinde 12 bölüm (MA2 A). Örnek / karşı-örneklerin **pilot sûre dışından** olması betikle denetlenir (DN3 C-4).
- Eksik değerler: `uygulanmaz`, `belirsiz_metin`, `belirsiz_okuyucu`; birincil hesapta ayrı kategori, dışlanmış ikinci hesap da raporlanır.
- Ölçek tablosu: nominal κ / α (seyrekte PABAK); sıralı α; çok etiketli MASI-α; `kip` MASI-α **tokenlara izdüşürülerek**, söz sınırı F1 (±0, ±1) (MA3 §1);
  K1 nominal / MASI, K2 nominal, K3 sıralı (en küçük / en büyük ayrı), K4 özne + kip nominal, `tetik_gecerli` PABAK, `kacirilan` α yok (KZ3 §1); meal: gönderge κ +
  içerik ortaklığı + kör 0/1/2 yargısı.
- **Kenar:** Dice / F1 birincil; eşleşme = kaynak aralığı kesişir + baş lemma + hedef lemma + hedef adres (±0); eşleşenlerde `kalip`, `islev`, `mesafe` koşullu κ;
  konkordans evreninde nominal α / κ; `hafiza` ayrı tablo (MA3 §1).
- **Uç:** **Uç-F1(H1) = 2·|H1| / (|A| + |B|)** birincil; H1 aynı işaret tokenı + aynı sırasız lemma çifti, H2 aynı pencere farklı işaret, H3 kök çifti; ayet içi Macar eşlemesi.
  Bileşenler: Kat 1 onay / ret κ (PABAK), `el_ek` Dice, H1'de `iliski` / `yon` koşullu κ, Kat 3 birleştirmelerinde B-cubed F (MA3 §3; KR3 §3).
- Hizalama H1 > H2 > H3 (MA2 C); hizalama betiği ve şema doğrulayıcı lemma / segment karşılaştırmasında iki tarafı NFC'ler (DN3 C-7; DNy C-7) → Q-22. Bant: nokta ≥ 0,80 ve %95 alt sınır ≥ 0,67; n < 30 bant yok (MA2 B) → Q-22.
- **Önkoşullar:** uyum yalnız `kodkitabi_surum`, hizalama betiği SHA'sı ve girdi SHA'sı iki okuyucuda aynıysa (MA3 §1); **iki kod donup hash'lenmeden uyum yok** ve uyum
  **hakemden önce** hesaplanır; hakem kararı ayrı alanda (MA2 D; DN3 C-5). Uzunluk tabakası (birim token üçlüleri) (MA3 §1).
- **Ön-dolgulu alanlarda** (kalıp, uç Kat 1, `k_tetik`, vakıf) ek iki değer: "kural ↔ okuyucu" taban κ'sı ve onay / el-ek ayrımı (DN3 C-3). Eşleme: her iki
  tarafta `birim_no` + `aralik` + `sinif`; el-ek adaylarla H1 kuralıyla eşlenir, 2×2 tablonun dört gözü dolar; onay / el-ek ayrımı `aday_id` dolu / boş ile çıkar;
  gizli ön-dolgular aynı şemayla `okuma2/gizli/ondolgu_gizli.jsonl`'da, κ okuma bittikten sonra (KR5). Q-27 (b)'de onay / el-ek ayrımı yoktur (KR5).
- Pilotta küme 18 blok; küme az olduğundan BCa ve yalnız betimleme (MA3 §5). Uyum kestirimdir: p yok, aile paydasına girmez.
- **Altın küme** (MA3 §2): `kesin` = pozitif, `dogru` = negatif, `tartismali` ayrı tablo → duyarlılık + yanlış alarm. İsabet: gevşek (`morph_suphe ∋ hâl`) birincil,
  katı (`irab_islev` → donmuş işlev→hâl tablosu) ikincil. Çerçeve tokenları işaretlenmez; çerçeve dışı `hâl` itirazları raporlanır. Wilson GA + sûre kümeli bootstrap;
  pilotta pozitif < 30 ise "kestirilemedi"; okuma bitmeden hesap yok. Altının kör denetimi → Q-25. Sûre 37'de yalnız 6 `kesin` pozitif var (968: 1, 1038: 5) → pilotta duyarlılık kestirilemez, kestirim yalnız tüm metinde (DNs (3)).
  Altın küme sürümü (SHA) okumadan önce donar; 9 tartışmalı vaka sonradan karara bağlanırsa altın küme değişir (DNs (3)).
- **Hakem** (md. 85f dilbilimci; MA4 §1): hakemin Okuma 1 bilgisi uyumu bozmaz, uzlaşılmış değeri bozabilir. Şartlar: (1) uyum hakemden önce, donmuş iki koddan;
  (2) `hakem_karar` + `hakem_kor` ayrı alan; (3) Okuma 1 karşılaştırması ve altın küme **ham iki kodu** kullanır, uzlaşılmış değer ikinci kol; (4) **çapa denetimi**
  (yalnız betimleme, p yok): ayrışan birimlerde hakem kodunun ve iki okuyucu kodunun Okuma 1'e eşitlik oranları yan yana. Hakem yalnız iki kod + metin + kod kitabını
  görür (DN3 C-5). **Meal 0/1/2 yargıcı kör olur** (37'yi okuyan uzman yargıç olmaz; MA4 §1). Kör gölge hakem → Q-19 (d).

## 5. Körlük ve okuyucu girdisi
- **K-1 — izin listesi: 7 dosya + Q-27'ye göre 8. dosya `ondolgu.jsonl`; başka dosya varsa paket çıkmaz** (DN4 §10-6; DN3 K-1; MT3 §2; DNy Y-1; DN5; KR5):

| Dosya | İzinli | Yasak desen |
|---|---|---|
| `metin.jsonl` | opak `birim_no`, Arapça metin (NFC) | `\d+:\d+`, sûre adı, besmele dışı başlık, ۞ ۩, Latin harf |
| `morph_opak.tsv` | `<birim_no>:k:seg` + öteki sütunlar aynen; `POS:` / `LEM:` yalnız burada | `\d+:\d+:\d+`, `morph_duzeltme` izi |
| `kodkitabi.md` | alan tanımları, pilot dışı örnekler | 37 adresi, Okuma 1 kayıt ifadesi, `POS:` / `LEM:` |
| `kural_ozeti.md` | C-4 süzgecinden geçen kurallar | aynı + KARARLAR madde no'su |
| `sablon.jsonl` | boş alanlar, `birim_no` | adres, dolu değer |
| `talimat.md` | iş tarifi, yalıtım kuralı | sûre adı / no, adres |
| `manifest.json` | dosya adları + SHA, `paket_id`, bilinen dabt farkı | eşleme içeriği, sûre no |
| `ondolgu.jsonl` (yalnız Q-27 (a) / (c)) | kural adayları, opak; satır sırası `metin.jsonl` ile aynı | `sablon` yasakları + lemma / `POS:` / `LEM:` dizgesi, `betik_sha`, puan, sayaç (KR5); adres, `morph_duzeltme` izi, Okuma 1'den türetilmiş değer, güven puanı (DN5) |

  Ortak yasak: Okuma 1 meal / gloss n-gramları (≥ 5 sözcük), `IRAB_TARAMA_*` / `irab_tarama*` adları, `kesin|tartismali` altın etiketleri, depo yolları (DN4).
  Ham morph adıyla **"izinli araç girdisi"**dir (Q-3); bu, md. 85e'deki "araç çıktıları gizli" hükmünün daraltılmasıdır ve Q-3'te açıkça sorulur (DNy (2); DN5).
  `morph_opak.tsv`'deki NFC dışı `LEM:` değerleri **aynen kalır**; okuyucu yanıtı ile envanter arasındaki eşleme NFC ile yapılır (yönetici önerisi; DNy C-7 açığı, kartta yanıt yok).
- **`ondolgu.jsonl` satır şeması — iki kart, alan adları farklı:**
  - KR5: `aday_id` (tohumlu rastgele 8 hex, `birim_no`'dan ayrı akış), `birim_no`, `aralik` (`[<birim_no>:k_bas, <birim_no>:k_son]`, gerekirse `:p`), `katman`, `sinif`
    (`uc_k1` için 7 `isaret_turu`'ndan biri; `k_tetik` için yalnız `k_tetik`, lemma `morph_opak.tsv`'den okunur), `kalip_kodu` (opak). Okuyucu dosyaya yazmaz; yanıt kayıt
    dosyasında `aday_yanit[]` {`aday_id`, `karar` ∈ {onay, ret, belirsiz}}; yanıtsız aday eksik sayılır; el ekinde `uretim: el_ek`, `aday_id: null`.
  - DN5: `birim_no`, `alan`, `aday`, `kural_id`; yanıt şablondaki `ondolgu_karar` {onay, red, degistir}; `sablon.jsonl` boş kalır. Tetikleyiciler **ham morph'tan** koşar.
  - Uzlaştırma (yönetici önerisi): KR5 şeması (`katman` = DN5 `alan`, `kalip_kodu` = `kural_id`, `aralik` + `sinif` = `aday`); yanıt kayıt dosyasında `aday_yanit[]`
    (şablon boş kalır, DN5'in "dolu değer yasak" kuralı korunur); `degistir` = `ret` + `el_ek` kaydı; el-ek kaydında yeni alan **`yerine_aday_id`** hangi adayın yerine yazıldığını tutar, `aday_id` null kalır (DNs (2)).
  - Q-27 varyantları: (a1) 8 dosya, `katman` {`uc_k1`, `k_tetik`}, kalıp / vakıf / anlatı `gizli/`de (KR5; KR3 §4.6) · (a2) 8 dosya, {`uc_k1`, `k_tetik`, `kalip`, `vakif`} (DN5);
    (a1) / (a2) bölmesi DNs (2); iki kartta da anlatı (1P, قَالَ derinliği, adlı aktör, md. 72) yasak desen · (b) 7 dosya, bütün kural çıktısı `gizli/`, `aday_yanit` boş · (c) 8 dosya, bütün katmanlar.
  - Çatışma (DN5, okurken bulundu): Q-5 (b) / (d) vakıf işaretlerini silerse `vakif` ön-dolgusu onları geri taşır → o durumda `vakif` yasak. `k_tetik` adayı Q-12'de
    donan listeden gelir; Q-26 sonucu Q-27'den önce (DN5).
- **Konkordans = ikinci paket** (Q-9 (a) seçilirse; DB5; DN5; DNy Y-2). Sıra: okuyucu sûre kayıtlarını SHA ile kilitler → okuyucunun hafızadan önerdiği uzak
  bağlantılar `uzak_hafiza.jsonl`'a yazılıp SHA ile mühürlenir → paket 2 + `manifest2.json` (ayrı `paket_id`, izin listesi, SHA) teslim edilir; paket 1'in listesi değişmez (DB5 §1).
  Lemma kümesi okumadan önce betikle donar; iki öneri Q-9 altında: DB5 "pilotta B3 kalıp tetiği almış içerik lemmaları" · DN5 "okuyucunun donmuş kayıtta işaretlediği tanım
  adaylarının lemmaları". Bütün geçişler; üst sınırı aşan lemma gerekçeyle `konkordans_disi`, sınırı matematikçi belirler (DB5 §2). Satır: opak `uzak_id` (ayrı tohum / tuz,
  `birim_no` ile birleştirilemez; DN5 adı `kimlik`, tekleştirme `uzak_id` — yönetici önerisi), lemma (NFC), segment sırası, **yalnız o ayetin** Arapça metni (NFC, Q-5
  normalleştirmesinden geçer, DN5); komşu ayet, meal, sûre kimliği ve opak sûre grubu yok; sıra tohumla karışık; pilot içi geçiş yok; her satırda `kaynagi_tanidi`;
  paket 2 kayıtları paket 1 kayıtlarını değiştiremez; eşleme yalnız yöneticide (DB5 §3–4). Paket 1 yasak desenleri + mushaf sırası, ana `birim_no` (DN5).
- **Sahte sızıntı enjeksiyonu** (`okuma2_girdi.py --enjeksiyon`, tohum `[2026, 12, 8, 6]`; DN4): paket kopyasına ≥ 40 enjeksiyon, 9 tür eşit: `s:a` / `s:a:k`;
  Türkçe / Arapça sûre adı varyantları; Okuma 1 meal parçası (birebir + tek harf değişik); morph dışına `LEM:` / `POS:` satırı; morph'a gerçek adres sütunu;
  altın / tarama dosya adı; depo yolu; NFD Arapça ad — **yalnız `morph_opak.tsv` `LEM:` sütunu dışındaki dosya ve sütunlarda** enjekte edilir ve taranır, çünkü ham morph'taki NFC dışı `LEM:` değerleri izinlidir ve temiz pakette yanlış alarm verirdi (DNs B-2); izin listesi dışı ek dosya; **(10)** izin dışı ön-dolgu alanı / `ondolgu.jsonl` içine adres, lemma ya da izin dışı
  `katman` (DN5; KR5); **(11)** konkordansta sıralı ya da birleşebilir kimlik (DN5); 11 türle ölçüt "tür başına ≥ 4" (DN5). Liste `ciktilar/`a, tarayıcı listeyi görmeden
  koşar; görev metni de taranır (DN5). Başarı: duyarlılık %100 (tür başına), temiz pakette yanlış alarm 0, iki koşu aynı SHA; kaçan türde betik onarılır, yeni tohumla tekrar, ilk sonuç kayıtta kalır.
- Morph yüzeyi ile ana kol arasındaki dabt farkı (ör. U+06ED)
  normalleştirilmez, manifestte "bilinen dabt farkı" (MT3 §2.3). Yasak listesi ayrıca: `IRAB_TARAMA_*.md`, `irab_tarama_oneri.json`, `irab_tarama.py` (MA3 §2).
- **K-2 — adres yok:** şablon ve dosya adları adres taşımaz; s:a:k eşlemesi okuma sonrası betikle (§1).
- **K-3 — erişilemezlik:** okuyucu ajan depo dışında, yalıtılmış dizinde **yalnız paketle** çalışır; körlük "gösterilmeyen" ile değil "erişilemeyen" ile sağlanır;
  yalıtım denemesi zorunlu (DN3 K-3). Rol kartı yeni üyedir → **kuyrukta Q-18 (Seviye 3)**.
- **Y-3 — yalıtım bütün kör rollere** (DNy Y-3; DN5; DNs B-1): 8 rol, rol başına izin listesi — okuyucu A ve B: paket 1 (+ paket 2) · gölge hakem (Q-19 d): metin, iki kod, kod
  kitabı · "hangi sûre?" sınaması: yalnız `kural_ozeti.md` · Q-25 kör tahlil: metin + `morph_opak`, tarama etiketi yok · Q-26 yeniden kurma: sınıf ölçütü + sıklıksız lemma
  listesi · `kacirilan` sınaması: **denetçiden yeni yalıtılmış ajana geçer** (denetçi 37'yi gördü; DN5); izin listesi: karışık örneklemin opak `metin.jsonl` satırları + donmuş
  sınıf ölçütü; morph ve tetik listesi yok, kanarya var (DNs (5)-6) · **meal 0/1/2 yargıcı** (MA4 §1 "kör olur"): Arapça metin + kaynak etiketsiz iki meal + 0/1/2 ölçütü (DNs B-1). **Yasak yollar:** depo kökü
  bütünüyle (özellikle `notlar/` — KARARLAR, `ekip_masasi/`, `kiraat/pilot37/` —, `tablolar/`, `ciktilar/`, `veri/`, `betikler/`, `sunum/`, `.git/`, `.claude/`) ve uzak depo
  (`gh`, ağ). Yalıtım denemesi: her rolde depoya kanarya dizgesi konur; çıktıda geçerse ihlal (DN5).
- **Dizin yalıtımının kapatmadığı yol (DN5, K bulgusu):** harness ajana kullanıcı belleği anlık görüntüsünü ve proje belgelerini (oturum adları, okuma konumu) cwd'den
  bağımsız verir; ancak belleksiz ve projesiz çalıştırmayla kapanır → **kuyrukta Q-29 (Seviye 3, araç)**.
- **C-4 kural özeti** (DN3 C-4; DN4 §10-7; DB4 §2): KARARLAR dosyası değil, genel cümlelerle kural özeti. **Girer:** esmâ / lafız kural adları ve tanımları,
  gloss / meal ilkeleri, md. 72 ve hitap / 1P kuralları, eksik değer tanımları, alan sınırları. **Çıkar:** sayılar, test sonuçları, aday no'ları, ön-kayıt / null
  sonuçları, merkez sonuçları, kullanıcı oyları, Okuma 1 ayet kayıtları, md. 85–88 tasarım ayrıntısı. **Sahip:** dilbilimci yazar; yönetici her cümlenin KARARLAR
  kaynağını iç sürümde tutar (pakette silinir); denetçi `kural_ozeti_denetim.py` ile tarar ve kör "hangi sûre?" sınaması yapar (37'yi okumamış ajan; tahmin oranı
  bilinen sınır olarak raporlanır). **Zaman:** son sürüm Q kararlarından sonra, Evre 1 dondurmadan önce; özet `girdi_sha`'ya girer, sonraki değişiklik sürüm artırır.
  **Not (okurken bulundu, DN4):** KARARLAR'da 37 adresi 5 yerde geçiyor (+ "Sâffât" adı geçen satırlar); s. 539 Kural 3'ün örneği 37:164 özetten çıkar, pilot dışı
  örnekler 14:22 (şeytan, وَعَدتُّكُمْ) ve 2:30 (melekler, نَحْنُ) kalır (DB4 §2).
- **Ön-dolgu görünürlüğü:** anlatı ön-dolguları gizli, uç Kat 1 ve 🜂 tetikleri açık (KR3 §4.6) → Q-27. **Gerekçe (C-3):** anlatı ön-dolguları (1P, قَالَ, adlı aktör,
  md. 72) Okuma 1 türetimlerinin kurallarıdır ve okuyucunun yapması istenen yargının (kim konuşuyor) kendisini önceden verir; uç Kat 1 ve 🜂 tetikleri yalnız aday
  konum gösterir, yargı (zıtlık, `tetik_gecerli`) okuyucuda kalır (yönetici önerisi: KR2 A "gösterilmez" ve KR3 §4.6 "açık kural" ayrımının gerekçesi; kartlarda bu
  gerekçe cümlesi yok). Ortak girdinin uyumu şişirme riski taban κ ile ölçülür (§4).
- Vakıf işaretleri → Q-5; ۞ ve ۩ çıkar (MT2 B). Kıraat bayrağı gösterilmez (Q-6).
- **Bilinen sınırlar** (kayda geçer, gizlenemez): 182 ayet uzunluğu yalnız sûre 37'de var; açılış ve fâsıla sûreyi ele verir (DN3 C-2); tüm metinde besmele sûre
  sınırını verir (MT3 §4.3); dil modeli okuyucu Kur'an'ı tanır (`kaynagi_tanidi`, `tahmin_adres`, `bulus: hafiza`).

## 6. Pilot (sûre 37) ve tüm metin
- İki kör ajan okuyucu + denetçi; kayıtlar donup hash'lenir (MA2 D).
- **Okuyucu / hakem dışlaması:** 0.1'deki "kozmolog pilotta okuyucu olmasın" **yönetici önerisi**ydi (DN3 N-1); kart metni: kozmolog Okuma 2'de okuyucu değil,
  mercek alanlarında hakem değil (KZ3 §4).
  MA4 §1 hakem kısmını geri çekti: 37'yi okuyan uzman pilotta **okuyucu ya da meal yargıcı olmaz**, hakem §4 şartlarıyla olabilir (md. 85f değişmez) → Q-19. Tetik listesinin 37'yi görmemiş ajanla yeniden kurulması (DN3 N-1) → Q-26.
- **Kullanıcı 20 ayeti** (18 blok × 1 + 2 rastgele; tohum `[37, 2026, 12, 8]`, SHA'sı okumadan önce donar; MA2 D) → Q-24. Ayet düzeyinde n < 30 → **insan çapası pilotta
  bant almaz**; pilotun amacı **anlaşılırlık** (DN3 N-2; MA3 §6). Kullanıcı alanları: anlatı + uç + meal yargısı; ajan çıktısını görmeden okur (MA3 §6).
- **Başarı eşikleri** (MA3 §4, aynen) → Q-22:

| Kapsam | Eşik |
|---|---|
| Genel | (1) doldurma ≥ %98 · (2) `belirsiz_*` ≤ %15 (%25 üstü yeniden tanım) · (3) uyum bantları (< 30 birim: bant yok) · (4) hizalanamayan ≤ %5 · (5) sızıntı 0 · (6) kuyruk ≤ 1 kart ve ≤ 10 paket maddesi / 100 ayet · (7) süre |
| Dil | `meal_hiza` kapsamı %100; doğrulayıcı reddi 0 |
| Kavram | K-DİĞER ≤ %10; denetçi örnekleminde `anma` → başka işlev düzeltmesi ≤ %10; `hafiza` oranı raporlanır |
| Anlatı | söz sınırı F1 (±1) ≥ 0,80 |
| Uç | kör çift kolu zorunlu; rastgele çiftlere "karşıt" deme ≤ %10 |
| Kozmik | `tetik_gecerli` bandı; `benzemeyen_yanlar` ≥ 2 %100; yasak ifade 0 |
| Metin | manifest doğrulama %100; `kaynagi_tanidi` dolu %100; tanıma oranı yalnız raporlanır |
| Soyağacı | zorunlu meta %100; üreticisiz alan 0 |
| Kullanıcı | anlaşılırlık ortancası ≥ 2/3 |

- Pilot sonrası şema değişikliği serbest, yeniden dondurma Seviye 3; pilot uyumu güvenilirlik raporu değildir; alanların %20'sinden fazlası değişirse başka sûrede
  ikinci kısa pilot (MA2 D) → Q-22.
- **`kacirilan` duyarlılığı** (MA3 §1): karışık kör örneklem n₀ = 300 tetiksiz + n₁ = 100 tetikli; denetçi listeyi görmeden donmuş sınıf ölçütüyle yanıtlar — **denetçi değil, 37'yi görmemiş yalıtılmış yeni ajan** (DN5 Y-3);
  tetik duyarlılığı = T / (T + N₀·p̂/d); tohum `[2026, 12, 8, 3, 2]`, sûre uzunluğu tabakalı. Ölçüm, test değil.
- **Tüm metin:** A 6236 ayet; B tabakalı (~700–840 bir güç varsayımı); seyrek alanların tabakaları betik çıktısından okumadan önce kurulur, ağırlık kuralı ön-kayda girer
  (MA3 §6) → Q-8. Testlerde pencere: birincil ±3, duyarlılık kolları ±1 / ±5 okumadan önce donar, aile dışı, tek tabloda; null aynı pencereyi korur
  (konum-eşli karıştırma); pencerenin token genişliği betimleme (MA4 §2) → Q-11. Numaralı aday açılmaz; gözlem `kesif_gunlugu`'na (KR2 C).
- **§6a Merkez kataloğu** (`tablolar/merkez_katalogu.json`, şemayla donar): M-1 lafız … M-6 uç grafı en yüksek dereceli düğüm (KR2 C), **M-7 tanım grafı merkezi**
  (KR3 §1); **M-1 / M-2 baştan betimleme** (MA3 §1). Kontrol kolları önceden yazılır: sıklık / DP eşleşik merkezler, tetik kaydırma, derece korumalı yeniden bağlama,
  birlikte-geçiş tabanı (KR3 §1).

## 7. Katmanlar arası sınırlar (tur 3 sonrası)
- **Karşıtlık:** tek yazım yeri `uc.jsonl` (KR3 §2; DB3 §2). Dilbilimci karşıt kenar yazmaz; kutup geçerliliğini doğrulayıcı + dil kod kitabı denetler (DB3 §4.3).
- **Kozmik:** `uc` silinir, bağ `uc_id[]` (KZ3); `cift` (gece / gündüz) uç kaydını `uc_id` ile gösterir (KR3 §2, 3:190).
- **Morph:** Q-3; tasarım §4 altın küme + §5 K-1.
- **Kıraat:** okumada yok; sonradan kuralla; lemma çapası Hafs (MT3 §4.4).
- **Rab:** `rab_gonderge` tek yer (DB3 §3).
- **Gönderge:** sahibi dilbilimci (DB3 §3–4).

## 8. Betikler (pilottan önce; hepsi `PYTHONHASHSEED=0`, depoda, SHA kayıtlı; DN3 (7) + (3))
| Betik | Üretir | Denetim ölçütü |
|---|---|---|
| `okuma2_girdi.py` | 7 (+ `ondolgu.jsonl`) dosyalık paket, opak eşleme, manifest, izin listesi taraması, `gizli/ondolgu_gizli.jsonl` | iki koşu SHA eşit; tohumlu sahte sızıntı yakalanır |
| `okuma2_sablon.py` | boş kayıt | adres deseni içermez |
| şema doğrulayıcı | blok sonu denetim | geçersiz örnekleri reddeder; `uc_id` iki yönde; lemma karşılaştırmasında NFC (DNy C-7); her `aday_id` için yanıt (KR5) |
| kalıp / uç / 🜂 tetikleyicileri | ön-dolgu adayları (ham morph'tan, DN5) | NFC sentetik test; sûre 37 dışında el örneklemi |
| konkordans (paket 2) | `uzak_id`'li satırlar, `manifest2.json` | bütün geçişler; NFC; pilot içi geçiş 0; paket 1 kilit SHA'sı ve `uzak_hafiza.jsonl` mührü teslimden önce (DB5) |
| taban–morph kelime hizası (DB3 §4.10) | ayet başına kelime bölümü eşitliği | sapma listesi 0 ya da kayıtlı |
| hizalama (H1–H3) + uyum | uyum tablosu | iki taraf NFC; NFD sentetik test (DNy C-7); sentetik veride bilinen κ geri bulunur; donmuş iki kod + aynı SHA şartı |
| örneklem çekici | pilot 20 ayet, B tabakaları, `kacirilan`, altın denetimi, kör çift | tohumdan birebir yeniden üretim |
| `turet_gorunum.py` (yönetici önerisi: ad) | ayet özeti, `cift`, `sira` (i)(ii), K1, `uc_id[]`, `pasaj` | aynı girdiyle aynı SHA |
| uç grafı (Kat 3) | graf + birleştirmeler | düğüm / kenar sayısı kayıtla eşit |
| anlatı ön-dolgusu | 1P / قَالَ / adlı aktör / md. 72 | sentetik test; okuyucuya gitmez |
| `rasm_ozel` | kod noktası özellikleri | örneklem denetimi (MT2 D) |
| kıraat birleştirme | bayrak, eşleme, `kiraat_kapsam` | `bilinmiyor` ≠ `yok` testi |
| adres birleştirme | `adres`, `tanima_dogru` | eşleme SHA'sı manifestle eşit |
| `meal_hiza` denetimi | kapsam raporu | her token bir parçada ya da `hizasiz` |
| keşif günlüğü zincir denetçisi | — | kırık zincir 0 |
| `karsilastirma_denetim.py` | — | tetikli her ayette satır (`k_tetik` birleştirme); `okuma_kaydi_sha` kilitli kayıtla eşit, tarih kilitten sonra; ≥ 2 benzemeyen yan; etiket dizgesi; yasak ifade; `tur` / `benzerlik` toplayan betik yok |
| altın küme isabeti | duyarlılık, yanlış alarm | okuma bitmeden koşmaz |
| `anlam_no` raporu | açılış denetimi, sayısı, `tetik_gecerli` tutarlılığı | kural dışı açılış 0 |
| örnek denetimi | kod kitabı + özet örnekleri | örnekler pilot dışı; kural kaynağı iç sürümde %100 (DN4) |
| yalıtım denemesi | 8 rol, kanarya dizgesi | kanarya hiçbir rolün çıktısında yok; depo ve uzak depo erişimi başarısız (DN5) |
| sızıntı enjeksiyon testi (`okuma2_girdi.py --enjeksiyon`) | 11 tür, tür başına ≥ 4 (DN5); NFD türü `LEM:` sütunu dışında (DNs B-2) | duyarlılık %100 tür başına; temiz pakette yanlış alarm 0; iki koşu aynı SHA (DN4) |
| `kural_ozeti_denetim.py` | 37 taraması | `\b37:\d+`, sûre adı varyantları, yalnız 37'de geçen düşük sıklıklı lemmalar, 37'ye özgü özel adlar, 37'nin ≥ 4 sözcük n-gramları; listeler okumadan önce betikle donar; isabet 0 ya da gerekçeli; listeleri denetçi üretir, çıktı okuyuculara verilmez (DN4; DNy (6)-10) |
`morph_sha` üreticisi: `metin_taban.py`'de morph işlevi yok (DN3 (3)) → girdi betiği üretir (yönetici önerisi). `rasm_kaynakli`, `add_farki`: kaynak yok, değer sabit
`bilinmiyor`; sabiti yazan betik üreticidir (yönetici önerisi).

## 9. Değişiklik geçmişi
**0.1 → 0.2:** 30 madde, 0.2 sürümünün §9'unda (commit 30f4776; DN3 K-1…N-3 ve tur 3 kartları).

**0.2 → 0.3** (tur 4):
1. Kenar dosyaları ayrı; yeni `uc_birlestirme.jsonl`; ortak soyağacı ve opak kimlik (KD4 §10-1).
2. Kozmik `uc` silindi, `kozmik_kutup` açılmadı, yalnız betikle `uc_id[]` (KR4 §10-2; KZ3 §2).
3. `kaynagi_tanidi` kümesine `emin_degil` + iki yönlü raporlama (KR4 §10-3).
4. Uç kaydında `bulus`; `hafiza` uçları birincil grafın dışında; pencere dışı `konkordans` uyarısı (KR4 §10-3).
5. T / E / K kod kitabında: `yontem_sinif`, `icerik_sinif`, `deger_sinif` (KD4 §10-4).
6. 🜂 listesi yöntem T / içerik E; `cift` T (KD4 §10-4; KZ3 §1).
7. DN3 C-8 alanı `kuram_kaynagi` {`metin_ici`, `dis_arac`}; §0, §3 kavram / uç / K3 geçişleri değişti (KD4; DB4 §3).
8. Hakem dört şartı, `hakem_karar` + `hakem_kor`, çapa denetimi; meal yargıcı kör; MA3 §5 hakem kısmı geri çekildi (MA4 §1).
9. İzin listesi 7 dosya + yasak desenler tablosu (DN4 §10-6).
10. Sahte sızıntı enjeksiyonu tasarımı (DN4 §10-6).
11. Kural özeti: içerik, sahipler, zaman, kör "hangi sûre?" sınaması; 37:164 çıktı, 14:22 ve 2:30 kaldı; KARARLAR'daki 37 adresleri notu (DN4 §10-7; DB4 §2).
12. Q-10: B6 geri çekildi; seçenekler KR4 son metni; çok ayetli uç ikinci kutbun ayetinde, reddedilen işaretler ve `bulus: okuma` uçları ayrı sayılır (DB4 §1; KR4 §10-8).
13. Uç penceresi N = 3 onaylı; ±1 / ±5 aile dışı kollar; null aynı pencereyi korur; sûre sınırında kesilir (MA4 §2). Q-11 son metni MA4 §3.
14. §8'e sızıntı enjeksiyon testi ve `kural_ozeti_denetim.py`; girdi paketindeki dosya adları DN4'e göre (`morph_girdi` → `morph_opak.tsv`).

**0.3 → 0.4** (denetçi yeniden denetimi + tur 5):
1. 8. paket dosyası `ondolgu.jsonl` (Q-27'ye bağlı); KR5 ve DN5 şemaları yan yana + uzlaştırma (yönetici önerisi); `aday_yanit[]`; `gizli/ondolgu_gizli.jsonl`; taban κ eşlemesi (DNy Y-1; KR5; DN5).
2. Konkordans ikinci paket: kilit → `uzak_hafiza.jsonl` mührü → paket 2 + `manifest2.json`; opak `uzak_id`, tek ayet, karışık sıra, pilot içi geçiş yok; lemma kümesi iki öneri Q-9 altında (DNy Y-2; DB5; DN5).
3. Enjeksiyon türleri 10–11, tür başına ≥ 4; görev metni taranır (DN5; KR5).
4. Yalıtım 7 kör role, rol başına izin listesi, yasak yollar, kanarya; `kacirilan` sınaması yeni ajana (DNy Y-3; DN5).
5. Bellek / proje bağlamı yolu → Q-29 (DN5).
6. md. 84b `dis_arac` sorusu → Q-30 (DNy (4)).
7. Q-27 gerekçesi (C-3) yazıldı (yönetici önerisi; DNy C-3).
8. NFC: hizalama ve doğrulayıcı; `morph_opak` `LEM:` aynen, eşleme NFC (yönetici önerisi) (DNy C-7).
9. `girdi_sha` atfı düzeltildi: kural özeti DN4 §10-7 (DNy (1)); `ondolgu_sha` eklendi (KR5).
10. md. 85e daraltması §5'te ve Q-3'te açık (DNy (2)).
11. Kuyruk: Q-3 `morph_opak.tsv`; Q-4 "neden rastgele"; Q-5 (a)/(d) düşen cümleler; Q-15 örneği opak `kayit_id`; Q-21 / Q-27 ertelemeleri kaldırıldı; Q-26 Seviye 3; Q-22 tek kart; Q-9 Seviye 3 önerisi (DB5); sabah sırası (DNy (2), (5)).

**0.4 → 1.0** (denetçi son kontrolü; yeni uzman turu yok):
1. Durum satırı 1.0; dondurma Seviye 3, kararlar kuyrukta.
2. md. 89a kayıt notu düzeltildi (§11): `morph_duzeltme.json` 276 kayıt, 188b854 (DNs A-1 eski duruma bakıyordu; yönetici düzeltmesi).
3. Altın küme: sûre 37'de 6 pozitif, pilotta kestirilemez; altın SHA'sı okumadan önce donar (§4; DNs (3)). Q-3 ve Q-25 notları.
4. Q-27 (a) → (a1) KR5 / (a2) DN5 (DNs (2)).
5. `yerine_aday_id` (DNs (2)).
6. Meal yargıcı 8. kör rol + izin listesi (DNs B-1); `kacirilan` ajanının izin listesi (DNs (5)-6).
7. NFD enjeksiyon türü yalnız `LEM:` sütunu dışında (DNs B-2).
8. Kuyruk: Q-18 dosya sayısı 7 / 8 (+ paket 2) (DNs B-3); Q-27 ← Q-26 koşu sonucu ← Q-29 ortamı zinciri ve sabah sırası (DNs B-4); Q-29 (a) ortam doğrulama adımı, (b) "K bulgusunu kapatmaz" (DNs (2)); Q-30 (b) `dis_arac` izini korur (DNs (2)).

## 10. Tur 4, tur 5 ve son kontrol sonucu
0.2 §10 maddeleri 0.3'te, DNy'nin karar beklemeyen 1–10 maddesi 0.4'te, DNs'nin karar beklemeyen 1–8 maddesi 1.0'da kapandı. DNs (5)-9 (anahtar tabanı, kozmolog yanıtı) §11'de.

## 11. Dondurmadan önce kalan (karar beklemeyen)
1. Kural özeti — dilbilimci yazar; son sürüm Q kararlarından sonra (DN4 §10-7; DB4 §2).
2. Anahtar tabanının yenilenmesi — Seviye 1 (DNy; DNs).
3. Kozmolog yanıtı — KR4'ün "K2 alt değeri, `dis_arac` etiketli konum sınıfı" önerisine (DNy (6)-11).
4. §8'deki betiklerin yazılması ve denetim ölçütlerinden geçmesi; `konkordans_disi` üst sınırı (matematikçi, DB5 §2).

**Kayıt notu (md. 89a):** 246 `kesin` i'râb düzeltmesi uygulandı: `tablolar/morph_duzeltme.json` 30 → **276 kayıt** (commit 188b854; denetim `rapor_md89a.md` GEÇER; main'e 0e83684).
DNs A-1 "30 kayıt, uygulama bekliyor" diyordu; bu, uygulamadan önceki duruma bakıyor. Sonuç: düzeltilmiş katman artık altın küme cevaplarını içerir. Q-3 (b) / (c) seçilirse
246 düzeltme okuyucuya açılır ve altın küme ölçülemez; Q-25'teki "hata çıkarsa altın düzeltilir" adımı artık Seviye 3 `morph_duzeltme` değişikliğidir (DNs (3)).
