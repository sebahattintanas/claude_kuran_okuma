# ÖN-KAYIT TASLAĞI — Okuma 2 kayıt şeması (Evre 1)

**Durum: TASLAK 1.1.7 — DONDURULMADI; md. 92–105, 125, 128, 131, 132, 133, 134, 135, 136, 137, 138, 139 ve 140 işlendi; Q-27 kapandı (md. 132); Q-50 kapandı (md. 135); dondurma Seviye 3.** 2026-12-09 (1.0: 2026-12-08; 1.1.7: 2026-12-11, Mercek Oturum 28, md. 135 (Q-50), 136 (K-A2a), 137 (K-A2b), 138 (K-A3), 139 (K-A2c) ve 140 (P-A2) metne işlendi, eşleme `notlar/okuma2/SEMA_117_DEGISIKLIK.md`; 1.1.6: 2026-12-11, md. 128 (Q-45–Q-47) metne işlendi + denetim `notlar/denetim_okuma_sonu/rapor_sema_115_uyum_v02.md` §5, H-a…H-g; 1.1.5: 2026-12-11, denetim `notlar/denetim_okuma_sonu/rapor_sema_114.md` Z-1…Z-4, H-1…H-9 + md. 133 (Q-49) + md. 134 (Q-48); 1.1.4: 2026-12-11, md. 131 işleniş teyidi K-1 / K-2 + md. 132 Q-27 (a1); 1.1.3: 2026-12-11, md. 131 gölge karşılaştırması §6; 1.1.1: denetim `notlar/denetim_okuma_sonu/rapor_okuma2_taslak11.md` Z-1…Z-4, Ö-1…Ö-10). 0.4 (e5e5f67) + denetçi son kontrolü (`okuma2_tur5/denetci_son.md` = DNs: "1.0'a hazır, kararlar beklenir"). Önceki: denetçi yeniden denetimi (`okuma2_tur4/denetci_yeniden.md` = DNy), tur 5 (DN5, KR5, DB5). Bağlayıcı: md. 83–89, 92–105, 125–128, 130–140 (md. 106–124 ve 129 kripto hattı, bu şemaya bağlı değil; md. 135–140: 1.1.7).
Kullanıcı kararları (md. 92–105, 125, 128, 131–140) metne işlendi; her değişen cümlenin sonunda "(md. N)" atfı vardır. Q-27 md. 132 ile kapandı (kullanıcı: "(a1) Karşıtlık + gök/yer"; 1.1.4). Şemayı etkileyen açık kuyruk maddeleri (ör. Q-37, Q-51, Q-54, Q-57; Q-48 / Q-49 md. 134 / 133 ile, Q-50 md. 135 ile kapandı) `notlar/KUYRUK_okuma2.md`'de. İşlemesi tek anlamlı olmayan yerler §12'dedir. Kartlarda olmayan her şey "(yönetici önerisi)" etiketlidir.
Kaynak kısaltmaları (`notlar/ekip_masasi/okuma2_tur{2,3}/`): DB = dilbilimci, KR = kriptolog, MA = matematikçi, KZ = kozmolog, MT = metin tarihçi,
KD = korpus dilbilimci, DN = denetçi; rakam tur no (`okuma2_tur{2,3,4,5}/`; DB3 §2 = dilbilimci tur 3, bölüm 2).

## 0. Yönlendirici ilke (md. 84b, kullanıcının sözü)
"Kur'an ne anlatıyor, kendi anlatısında kavramlar neler, hangi uçlara dokunuyor; her tanım Kur'an'a dayalı."
→ Üç içerik katmanı: **anlatı**, **kavram** (metin içi tanım), **uç** (metnin kendi işaretli karşıtlıkları). Dış sözlük / tefsir / kuram ikincildir,
grafa girmez (belâgat / nahiv kalıp araçları ise md. 97b'ye göre aday üretir; aşağıda); dış kuram `kuram_kaynagi: dis_arac` etiketi taşır (DN3 C-8; ad KD4, kapalı küme {`metin_ici`, `dis_arac`} DB4 §3). Q-30'da kullanıcı: "Düzeltilmiş (b)" —
dış araç (belâgat / nahiv kalıpları) yalnız aday üretir, `dis_arac` etiketi kalıcı; birincil kayıt okuyucu onaylı (`okuyucu_onayi` ayrı alan; araçsız ekleme `el_ek`);
rapor tabakalı (onaylanan aday / araçsız ekleme / yalnız araç kaynaklı); iki tabaka ön-kayıtta betimsel tabaka olarak donar, iki tabaka ayrı test edilirse Bonferroni
paydası şimdiden ikiye katlanır; korpus sınırı: özgüllük iddiası okuyucu-onay düzeyinde ancak aynı kör protokol kontrol metinlerinde de uygulanırsa (md. 97b).
md. 84b'deki "birincil olmaz" parantezi yönetici okumasıydı; kullanıcının sözünün ("her tanım kuran a dayalı olacak şekilde") yorumu bu kararla bağlandı (md. 97b).
Seçilmedi: (a) etiketli dış araç birincil filtrede kalır · (c) birincil filtreden çıkar (md. 97b).

## 1. Birimler, kimlikler, dosyalar (K-2 çözümü)
- **Opak kimlik:** `birim_no` tohumlu rastgele (ör. 6 hex), sırasız; okuma sırasını yalnız girdi dosyasındaki satır dizilimi taşır (MT3 §2.2; KD3 §5.1; DN3 C-2).
  Token adresi okuyucu tarafında `<birim_no>:k`, segment `<birim_no>:k:p` (KD3 §5.1; DB3 §1, §4.1). **k = morph kelime numarası:** girdi betiği `metin.jsonl`'a metnin yanında
  numaralı kelime dizisi koyar (yüzey ana koldan, numara morph'tan; vakıf işareti numara almaz, önceki kelimeye iliştirilir; morph'un tek saydığı iki parçalı tek yer tek
  kayıttır); okuyucu numarayı saymaz, okur; k sûre / ayet adresi değildir, md. 93a ile çelişmez; dizinin biçimi girdi betiği yazılırken sabitlenir (kart Ek 1, denetim
  `rapor_q50_q52_kart.md`). Q-50'de kullanıcı: "(c) Hazır numaralı liste" (md. 135). Seçilmedi: (a) morph numarası, talimatla · (b) durak işareti hariç harf içeren parça (md. 135).
  Okuyucunun yazdığı ya da gördüğü hiçbir alan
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

## 2. Soyağacı (her satırda; KD2 A + KD3 §3 + DN3 N-3) — Q-15 (a): tam tablo zorunlu (md. 95)
Q-15'te kullanıcı: "İkisi de (a)" — aşağıdaki tam tablo zorunludur; `taban_sha` her satırda; çift alanlar tekleşir; girdi SHA kod kitabı + talimatı kapsar;
"üreticisiz alan şemaya girmez" (md. 95). Seçilmedi: (b) yalnız `uretim`, `betik_sha`, `sema_surum`, `korluk` zorunlu · (c) meta yok (md. 95).
`kayit_id` · `okuyucu` + `model` / `model_surum` · `tarih` (UTC) · `sema_surum`, `kodkitabi_surum` · `girdi_sha` (metin + kod kitabı + talimat, KD2 A; + kural özeti, DN4 §10-7; + `ondolgu_sha`, KR5)
· `taban_sha` **her satırda** · `morph_sha`, `morph_duzeltme_sha` (okuyucu ham morph görse de; MT3 §4.2) · `manifest_sha` · `liste_sha{}` (B3, uç kalıpları,
🜂 tetiği, merkez kataloğu) · `tohum` (örneklem satırlarında) · `korluk` (+ `ihlal_notu`) · `uretim` (kural: betik + `betik_sha` + komut / el: okuyucu) · `karar` · `degistirildi`.
Tekleştirmeler (KD3 §3): kriptoloğun `kaynak` → `uretim`; boole `belirsiz` → üç eksik değer (§4); `bulunus_yolu` → `bulus`; `kaynagi_tanidi` soyağacından çıkar,
**tek yeri metin katmanı**. **T / E / K kod kitabı girişinde** (madde 11) üç sütunla: `yontem_sinif`, `icerik_sinif`, `deger_sinif` (değer düzeyinde K için
tablo, ör. `konusan: Allah`); her alan girişinde ayrıca `tasinabilirlik` (md. 95; kuyruk Q-16, KD4 §10-4). Satır yalnız `kodkitabi_surum` taşır; doğrulayıcı her alanın girişte sınıfı olduğunu denetler (KD4 §10-4).
**Kör API çağrısı başına kayıt alanları** (Q-31, matematikçi önerisi olduğu gibi; md. 97a; kuyruk Q-31, MQ31): `tekrar_no`, `okuyucu`, `istek_no`, `gonderilen_sha256`,
`yanit_sha256`, `model_yanit`, `zaman_utc`, `durma`, `kullanim`, `govde_modelsiz_sha256` (md. 136; md. 140 P-2); aynı (okuyucu, blok) için tekrarlarda `gonderilen_sha256` aynı (doğrulayıcı denetler; md. 137); çağrı sırası tohumla karıştırılır;
`durma ≠ end_turn` geçersiz ama kayıtta, yenisi yapılır, okuyucu başına en çok 2 (md. 97a; MQ31); bu sınır blok ve S çağrılarının toplamına uygulanır (md. 140 P-5).
**Okuyucular arası gövde** (K-A2a'da kullanıcı: "(b) Farklı model"; md. 136): A ile B aynı talimat, aynı paket, aynı rol kartıyla çağrılır; gövde iki okuyucuda yalnız `model`
alanında farklıdır; `govde_modelsiz_sha256` (gövdeden `model` anahtarı çıkarılarak) iki okuyucuda aynıdır, doğrulayıcı denetler (md. 136; md. 140 P-2). Model ataması §6'da.
**Blok çağrısı** (K-A2b'de kullanıcı: "(ii) Blok + önceki 3 ayet"; md. 137): her (okuyucu, tekrar, blok) ayrı, geçmişsiz çağrıdır; önceki blok çıktısı verilmez; bloğun önündeki
3 ayet kendi `birim_no`'larıyla "bağlam — kodlanmaz" işaretiyle salt okur verilir (1. blokta bağlam yok); doğrulayıcı bağlam `birim_no`'suna kayıt 0 denetler; blok sınırları
MA2 §B (18 blok, son blok 12 ayet) değişmez (md. 137). Seçilmedi: (i) yalnız blok · (iii) tüm sûre · (iv) zincirli · (d) ertele (md. 137).
**Sûre sonu çağrısı S** (K-A2c'de kullanıcı: "(a) Ayrı son çağrı"; md. 139): blok kayıtları SHA ile kilitlendikten sonra (okuyucu, tekrar) başına bir geçmişsiz çağrı (toplam 6);
girdi sûre sonu talimatı + paket metni (mushaf sırası) + o tekrarın kendi kilitli blok kayıtlarından gereken alanlar; öteki okuyucunun / tekrarın çıktısı verilmez; S blok kayıtlarını
değiştiremez (md. 139). S'de uç Kat 3 birleştirmesi (md. 98a), `anlam_no` (md. 101a) ve `uzak_hafiza.jsonl` (S'den sonra, paket 2'den önce mühürlenir; md. 94c) yapılır;
`pasaj_siniri` blok çağrısında kalır (md. 139). S için kayıt alanları: `sabit_kisim_sha256` (talimat + metin; üç tekrarda ve modelsiz olarak iki okuyucuda aynı) + `girdi_kayit_sha`
(md. 140 P-2); S'de `gonderilen_sha256` tekrarlar arasında aynı olmak zorunda değildir, çünkü girdi o tekrarın kendi kayıtlarını taşır (kart Ek 4, bilinmesi gereken 2; md. 139 metninde yok; §12-14).
Seçilmedi: (b) program önerir, okuyucu onaylar (md. 132 yeniden açılırdı) · (c) son bloğa ekle · (d) ertele (md. 139).
S girdisinin körlük denetimi (izin listesi, yasak desen, enjeksiyon; betik yazımlı / sonradan doldurulan alanlar; kilit → S → mekanik betik sırası) açık: §12-16 (denetim `rapor_sema_117.md` Z-1).
Beklenen gönderilen-metin SHA tablosu (her (okuyucu, blok) için, koşudan önce donar — kart Ek 2 bilinmesi gereken 5; md. 140 metninde yok) Seviye 1 kayıt işidir (md. 140).
Q-16'da kullanıcı: "İkisi de (a)" — her alana `tasinabilirlik`; kavram ve uç alanlarına `yontem_sinif` + `icerik_sinif` (kod kitabında üç sütun, `deger_sinif` dahil;
satır yalnız `kodkitabi_surum` taşır; `kuram_kaynagi` {`metin_ici`, `dis_arac`}) (md. 95). Seçilmedi: (b) alan düzeyinde tek etiket · (c) etiket kontrol aşamasında (md. 95).
(Sütun sayısı 1.1.1'de "üç sütun" olarak düzeltildi; §12-2 kapandı — Ö-1.)
**İlkeler:** üreticisi depoda ve SHA'sı kayıtta olmayan türetilmiş alan şemaya girmez (KD2 A). Bütün alanlar tek tabloda raporlanır, **seçici raporlama yok** (MA2 B).
Okuma 2'den doğan her test **motive eden ayetleri dışlar** (MA2 E). Kur'an'a özgülük yalnız kontrol korpusuyla (md. 53d, 85j).

## 3. Katmanlar ve alanlar
**Metin** (MT2 A, MT3 §3–4). `adres` (sonradan) · `birim_no` · `metin_sha` · `kol` · `rasm_ozel`, `rasm_kaynakli` (sonradan kuralla; pilot girdisinde yok, MT3 §4.7)
· `kiraat_bayrak` {`bilinmiyor`, `yok`, `var`, `belirsiz`} — `bilinmiyor` ≠ `belirsiz`; plan eşlemesi: "belirsiz (liste eksik)" → `bilinmiyor`, "belirsiz (tohum / bellek)"
ve doğrulanmamış `celiskili` → `belirsiz`; bayrak `kiraat_bayrak.json`'dan türetilir (tablo Saffât taslağıyla açıldı; md. 92b; tartışmalı etiketlerin değer eşlemesi → §12-6) · sûre düzeyi `kiraat_kapsam` {`tam`, `eksik`}: `yok` yalnız `tam`da; `bilinmiyor`
hiçbir analizde `yok` sayılmaz · `add_farki` `bilinmiyor` (dış kaynak kararı yok) · `nuzul` null (md. 85l) · `kaynagi_tanidi` — **tek değer kümesi:** MT2 kümesi,
`sure` → `buyuk_bolum` adlandırmasıyla (KD3 §1): {`hayir`, `kuran`, `buyuk_bolum`, `buyuk_bolum_ve_birim` (yönetici önerisi: `sure_ve_ayet`'in aynı kuralla adı), `emin_degil`, `beyan_yok`};
`emin_degil` ≠ `beyan_yok`; **iki yönlü raporlama:** `emin_degil` bir kez `hayir`, bir kez `kuran` sayılarak raporlanır, oranı ayrıca verilir; bu değerde
`tahmin_adres` isteğe bağlı (KR4 §10-3) · `tahmin_adres` · `tanima_dogru` (sonradan). Kontrol turunda ayrıca `kaynak_tahmini` {kuran, kuran_disi, emin_degil} (KD3 §1).
Kıraat farkı olan tokenda lemma çapası Hafs tabanıdır; farklı okuyuş yalnız `dilbilim_notu`nda (MT3 §1). Kayda not: "i'râb Hafs okuyuşuna göre" (MT2 C).

**Dil** (DB2 A, DB3). Kelime `<birim_no>:k` (k `metin.jsonl`'daki numaralı kelime dizisinden okunur, morph numarasıdır; §1; md. 135), lemma / kavram / gönderge segment `:p` · `morph_suphe` · `irab_islev` · `karsilik` + `karsilik_kaynak` · `meal`,
`meal_surum`, `meal_hiza` · `gonderge {zamir, hedef | metin_disi | belirsiz}` (DB3 §1) · **`baglac_islev`** {zaman sırası, anlatım-rütbe sırası, belirsiz};
kapı: yalnız iki 🜂 tetik lemması arasındaki و / فَ / ثُمَّ / بَعْدَ ذَٰلِكَ (KZ3 §2); kod kitabı ve karar ağacı dilbilimcinin, بَعْدَ zarf olarak ayrı değer (DB3 §1)
· `kiraat_dil_notu` {yok, ses / imlâ, sarf, i'râb, lemma / kök} (sonradan; ek tur yalnız son ikisinde; DB3 §1, §4.8) · `lemma_oto` yer tutucu, CAMeL onayına dek
`bilinmiyor` (md. 85k; KD3 §5.3). `aktor_rol` ile `irab_islev` eşlemesi kod kitabında, biri ötekinden kopyalanmaz (DB3 §3).
**i'râb çelişkisi kuralı (Q-3 (a) seçildi):** okuyucu i'râbı ile `morph_duzeltme` çelişirse ikisi de yazılır, sayımlar düzeltilmiş katmanla (MA3 §2; DB2 F1; md. 93b).

**Kavram** (DB2 B, DB3, MA3 §1). Kimlik = morph lemması (NFC, `LEM:`), envanter morph SHA'sıyla kapalı; Q-1'de kullanıcı: "(a) Lemma + anlam_no" — lemma çapalı kapalı evren,
her içerik tokenı otomatik kodlanır, adres segment düzeyinde (md. 94a). **Birincil analiz birimi lemma**; `anlam_no`
yalnız ikincil kol; açılış kuralı donar: her anlam ≥ 2 tanık ayet, en az biri ayet içi işaretli (B3 kalıbı ya da i'râb farkı), karar sûre sonunda (sûre sonu çağrısı S'de; §2; md. 139), gerekçe + SHA
zinciri; açılan anlam sayısı betikle raporlanır (MA3 §1); Q-23'te kullanıcı: "(a) ≥ 2 tanık ayet" (md. 101a). **رَبّ (Rab)'de `anlam_no` yok;** tek yer `rab_gonderge` (DB3 §3). Çok sözcüklü `ifade`: betik izafet
ve sıfat tamlaması adayı çıkarır, okuyucu onaylar (md. 132 sonrası: bkz. aşağı — aday gizli, "onay" okuma sonrası eşlemedir); kimlik sıralı lemma demeti (DB3 §1). **`ifade` adayı gizli:** `gizli/ondolgu_gizli.jsonl`'da (`katman: ifade`), md. 132 (a1)
katman kümesinde yok (yönetici önerisi; şema dondurma kartında teyit); teyit edilirse okuyucu `ifade`'yi el ile yazar (`el_ek`), "onay" okuma sonrası eşlemedir (§12-5). `islev` **9 değer** (`karsit` çıkar): `tanimlanan`, `tanimlayan`,
`olumsuz_tanim`, `ornek`, `es`, `kosul`, `sonuc`, `nitelik`, `anma` (varsayılan); **bir birincil + en çok bir ikincil**, MASI-α + birincil için κ (DB3 §1–2).
`uc_id[]` + `kutup` (a / b) `uc.jsonl`'dan **türetilir, salt okunur**; doğrulayıcı iki yönde denetler (DB3 §2; KR3 §2). Tanım kalıpları soyut adlarla
(`hasr_edati`, `sart_cevabi` …), QAC dizgeleri eşleme tablosunda (KD3 §5.4); kalıplar nahiv bilgisidir: `kuram_kaynagi: dis_arac` (DN3 C-8; KD4), sınıf E, K-SORU K
(DB3 §1; KD3 §1). K-DİĞER ve `tetik_kaynak` izlenir. Kenar: 1 tanık yeter; "tanım özeti" ≥ 2 ayrı ayet (DB3 §1). `bulus` {okuma, konkordans, hafiza};
`hafiza` kenarları birincil graftan çıkar (KR3 §1). Uzak bağlantılar: Q-9'da kullanıcı: "(a)+(a1) Konkordans" — sûre sonunda donmuş konkordans, bütün geçişler,
paket 2; lemma kümesi okuyucudan bağımsız (pilotta B3 kalıp tetiği almış içerik lemmaları; iki okuyucuya aynı paket) (md. 94c; ayrıntı §5). K-NEFY'deki لَٰكِنَّ hem tanım kenarı hem uç `duzeltme` doğurabilir; çifte yazım değil (DB3 §2).

**Anlatı** (KR2 A, KR3). `konusan`, `muhatap`, `hitap_bicimi` (md. 72 açık kural), `alinti_derinlik`, `kip` (çok etiketli), `sahne`, `aktor_rol`, `rab_gonderge`,
`pasaj_siniri` (blok sonunda donar; blok çağrısında yazılır, S değiştiremez; md. 139). Birim söz birimi (kelime aralığı); ayet özeti betikle. Yeni: **`cevap_araligi`** (token aralığı | `hazf`; kapı: `kip ∋ yemin`
ya da K-SORU; KR3 §1). Kur'an'a özgü değerler için `ust_kod` eşlemesi (ör. Allah → anlatıcı-tanrı; KD3 §5.5); `konusan: Allah` K sınıfı, kontrolde `uygulanmaz` (KR3 §4.5).

**Uç** (KR2 B, KR3, DB3). Q-2'de kullanıcı: "(a) Yalnız işaret kalıpları" — yalnız karşıtlık işaret kalıpları listesi donar (sözdizimsel; zıtlık sözlüğü yok;
`kuram_kaynagi: dis_arac`), kutuplar metinden; kör çift kolu pilottan (md. 94b). Kat 1 donmuş işaret listesi (7 tür: `esitsizlik`, `iki_grup`, `yon`, `duzeltme`, `tibak`, `karsilik`, `ara`); yöntem E, `iki_grup` K,
kutup listesi K (KR3 §1; KD3 §2). Kalıplar belâgat bilgisidir: `kuram_kaynagi: dis_arac` (DN3 C-8; KD4). **Tıbâk tanımı** (DB3 §1): (i) aynı ayet, (ii) aynı söz türü,
(iii) aynı sözdizimsel konum (وَ ile ma'tûf ya da paralel cümlede aynı işlev), (iv) farklı lemma; betik yalnız (i)–(iii)'ü aday gösterir, **zıtlık sözlüğü yok**,
zıtlığı okuyucu onaylar → `tibak` el. Alt tür **`tibak_selb`**: aynı lemma + olumsuz (39:9; DB3 §1). Kat 2 kaydı (KR2 B): `uc_id`, `isaret_turu`, `isaret_token`,
`kutup_a/b` {token aralığı, lemma, `olumsuz`}, `pencere` **ayet anında {ayet, ±3}** (N = 3 onaylı; sûre sınırında kesilir, kesilen pencere bayraklanır; MA4 §2), `pasaj` değerini **blok sonunda betik** yazar (KR3 §4.4), `iliski` kapalı
{karsit, derece, gecis, ara} + üç eksik değer, `diger` yalnız pilotta (KR3 §1), `yon`, `ara_ogesi`, `uretim` {kural_onay, el_ek}. Kutup adı metindeki lemmadır.
Kat 3 uç grafı betikle; okuyucu yalnız aynı kutbu birleştirir, kayıt `uc_birlestirme.jsonl` (KR2 B; KD4). Kayıt zamanı: Q-10'da kullanıcı: "(a) Ayette, kural + onay" —
ayette kural işaret gösterir, okuyucu onaylar; sûre sonunda yalnız aynı kutup birleştirilir (md. 98a); birleştirme sûre sonu çağrısı S'de yapılır (§2; md. 139). Kutuplar iki ayete yayılıyorsa
uç **ikinci kutbun ayetinde** yazılır; reddedilen kural işaretleri ve kuralsız `bulus: okuma` uçları ayrı sayılır (DB4 §1). **Kör çift kolu pilottan itibaren** (MA3 §6).
Uç kaydında **`bulus`** {okuma, konkordans, hafiza}; `kaynagi_tanidi` metin katmanından `birim_no` ile salt okunur birleşir; **`hafiza` uçları birincil uç grafından
çıkar**, ayrı tabloda; pencere dışı kutupta `konkordans` doğrulayıcıda uyarı (KR4 §10-3).

**🜂 Mercek** (KZ2 B, KZ3). `k_tetik` (lemma düzeyi; dizgeler envanter anahtarlarından NFC; envanterde olmayan dizge listeye girmez; KZ3 §3; kapsam Q-12'de kullanıcı:
"(a) A1–A4 ad lemmaları" — gök, yer, gök cismi, gece / gündüz, zaman birimi; fiiller yalnız eşlikçi; pilottan sonra `kacirilan` verisiyle (b) yeni ön-kayıtla yeniden sorulur;
dondurma ayrıca Seviye 3; md. 98b) · **`tetik_gecerli`**
{kozmik, kozmik-mecaz, anlam dışı, belirsiz} (KZ3 §3) · K1 yalnız sınıf, kuralla; bağlam tanımı `kavram_bag`'dan okunur (KZ3 §2) · K2 yön = A4 tokenının göndergesi;
`sahne` ile karşılaştırma tutarlılık denetimidir (KZ3 §5.3) · K3 `olcek` sabit sıralaması dış kuramdır: `kuram_kaynagi: dis_arac` (DN3 C-8; KD4) · K4 · **`uc` alanı silinir, `kozmik_kutup` açılmaz**;
yalnız betik `uc_id[]` yazar (kutup lemması `k_tetik`'te ise bağ; KZ3 §2; KR4 §10-2 ad önerisini geri çekti). Konum sınıfı ileride gerekirse K2 alt değeri olarak,
`dis_arac` etiketiyle, yeni ön-kayıtla açılır (KR4). Liste sınıfı: yöntem T / içerik E, eşleme tablosu md. 53d ön-kaydında; `cift` T (KD4 §10-4). `cift` ve `sira` (i)(ii)
türetilmiş görünüm; `sira` (iii) → dil katmanı `baglac_islev` (KZ3 §2). `kacirilan`: birim tetiklenmemiş ayet; ifade token aralığı; sayısı raporlanır, α yok (KZ3 §1).
`anlam_no` donunca tutarlılık raporu: "anlam dışı" ↔ fiziksel olmayan `anlam_no` (KZ3 §3).

**Karşılaştırma** (KZ2 C, KZ3 §4, MT3 §1, DN3 C-8/C-9). Ayrı dosya, `pilot` {evet: yalnız biçim denetimi}. `metin_ici_tanim` yerine yalnız `kavram_id` (DN3 C-8).
Kapsam ve zaman: Q-13'te kullanıcı: "(a) Tetikli her ayet, kilitten sonra" — tetikli her ayete satır ("benzerlik yok" dahil), sûre kilitlendikten sonra (md. 99a).
`klasik_anlam` + `klasik_kaynak` + `klasik_dogrulama` (kaynak gelene dek `bellekten_dogrulanmadi`) + `klasik_sha`; en az iki tür tanık (rivayet tefsiri + lügat; MT3 §1);
Q-20'de kullanıcı: "(a) Tefsir + lügat" — dosyaları kullanıcı yükler (md. 100a).
`benzerlik` her klasik görüş için ayrı yazılır; Q-28'de kullanıcı: "(a) Her görüş ayrı" (md. 99b; seçilmedi: (b) zorunlu `secilmeyen_gorus` alanı · (c) tek alan).
`bilim_kavrami`, `bilim_durumu`, `bilim_kaynagi` (dış kaynak; Q-21'de kullanıcı: "(a) Ders kitabı / makale" — ders kitabı ya da birincil makale künyesi; dosya
kullanıcıdan, doğrulanana dek `bellekten_dogrulanmadi`; md. 100b),
`tur`, `benzemeyen_yanlar` ≥ 2, `guven` L / T / Y, sabit `etiket` "karşılaştırma — eşleştirme değil", `okuma_kaydi_sha`. **Sıra:** okuyucu + denetçi kayıtları
kilitlenir → dilbilimci klasik alanları yazar, SHA alır → kozmolog bilim alanlarını `klasik_sha` ile yazar → denetçi tarar (KZ3 §4; md. 99a). **Yasak ifade listesi donar:**
örtüşür, uyuşur, işaret eder, haber verir, doğrular (DN3 C-9) + önceden haber, mucize, keşfetti, bilim doğruluyor (KZ2 C). Sayım yasağı (KZ2 E).

## 4. Kod kitabı ve uyum (MA2 A–B, MA3)
- Alan girişinde 12 bölüm (MA2 A). Örnek / karşı-örneklerin **pilot sûre dışından** olması betikle denetlenir (DN3 C-4).
- Eksik değerler: Q-33'te kullanıcı: "Düzeltilmiş (a)" — üç kod `uygulanmaz` / `belirsiz_metin` / `belirsiz_okuyucu` kayıtta kalır; uyum kuralları: (1) kuralla belirlenen
  `uygulanmaz` yapısal eksik veri, α'ya girmez; okuyucu yargısıyla seçilirse nominal kategori; (2) birincil κ / α'da iki "belirsiz" tek kategori; ikincil kollar: ayrı
  kategoriler ve `belirsiz_okuyucu` eksik veri — üçü de raporlanır; (3) pilotta belirsiz birimlerde metin / okuyucu ayrımı için K (R = 3); nokta değeri < 0,67 ya da
  birim < 30 ise ayrım okuma boyunca birleştirilir ((b)'ye dönüş); eşik ölçümden önce donar (md. 103b). Seçilmedi: (a) dönüş eşiksiz dilbilimci önerisi · (b) iki kod (md. 103b).
  1.0 metni ("birincil hesapta ayrı kategori, dışlanmış ikinci hesap da raporlanır") bu kararla değişti (md. 103b).
  **Tanımlar** (md. 103b; tanım metni kuyruk Q-33, DLKO İÇ EK B — seçilen (a)'nın içeriği): `uygulanmaz` — alan bu birimde sorulamaz (ör. konuşan yoksa konuşan alanı);
  `belirsiz_metin` — metin iki okumaya da açık, belirsizlik metnin kendisinde; `belirsiz_okuyucu` — metin belki açık ama okuyucu karar veremiyor; üçü ayrı kategori,
  birbirinin ve boş bırakmanın yerine geçmez. Seviye 2 teyit bekliyor (kural özeti sunulurken; §12-3).
- Ölçek tablosu: nominal κ / α (seyrekte PABAK birincil, κ yanında; seyrek = ikili alanda pozitif pay < 0,10 ya da > 0,90, çok kategoride en büyük pay > 0,90 (Q-45'te kullanıcı: "(a) PABAK birincil"; md. 128a; seçilmedi: (b) κ her zaman birincil, PABAK yalnız ek · (c) seyrekte bant yok, yalnız betimleme; md. 128a); iki okuyucuda birincil ölçü sırası md. 133, aşağıda); sıralı α; çok etiketli MASI-α; `kip` MASI-α **tokenlara izdüşürülerek**, söz sınırı F1 (±0, ±1) (MA3 §1);
  K1 nominal / MASI, K2 nominal, K3 sıralı (en küçük / en büyük ayrı), K4 özne + kip nominal, `tetik_gecerli` PABAK, `kacirilan` α yok (KZ3 §1); meal: gönderge κ +
  içerik ortaklığı + kör 0/1/2 yargısı.
  Seyrek tanımının kodda okunuşu (bilgi, karar değil; denetim `rapor_sema_115_uyum_v02.md` §5, H-e): `uyum.py` v0.2 "ikili alan"ı k = 2 olarak okur (k: md. 134 S8 tanımı, aşağıda);
  pozitif pay alanın kod kitabındaki `pozitif` değerinin payıdır, `pozitif` yoksa en küçük pay; k ≠ 2'de en büyük pay > 0,90. Okuyucu iki değerli bir alanda bir eksik kod
  yazarsa k = 3 olur: seyreklik en büyük payla ölçülür, ppos / pneg hesaplanmaz. "İkili"nin değer kümesine mi k'ye mi bağlı olduğu kod kitabı kartında görünür olmalı
  (Seviye 2 olabilir; yöneticinin takdiri).
- **Birincil ölçü sırası** (Q-49'da kullanıcı: "(c) Boş birim ölçüyü değiştirmez"; md. 133): **iki okuyuculu nominal alanda** sıra alan tanımı (kod kitabında alanın
  açık ölçüsü) > seyrekse PABAK (md. 128a) > κ; α ve asimetrik eksik birim sayısı her zaman yanında raporlanır. Asimetrik eksik birim = bir okuyucunun dolu, ötekinin
  boş olduğu birim (kapı farkı, satır yokluğu, tek taraflı kural `uygulanmaz`, `ikincil_bo_eksik` kolunda tek taraflı `belirsiz_okuyucu`); iki okuyucunun da boş bıraktığı
  birim sayılmaz. Asimetrik eksik birim ölçüyü değiştirmez: iki okuyucuda α ile κ aynı birimlerden hesaplanır, boş birim ikisine de girmez (denetim
  `rapor_q48_q49_kart.md` B-2, B-3). **Üç ve daha fazla okuyucuda ve çok etiketli / sıralı alanlarda α birincil kalır.** Şema bu kararla MA2 B tablosundaki "(… ya da eksik veri)"
  ibaresinden ayrılır (MA2 B uzman kartıdır, kullanıcı kararı değildir). Seçilmedi: (a) v0.1.1 aynen (alan tanımı > eksik varsa α > seyrekse PABAK > κ) · (b) md. 128a önce, sonra eksik varsa α ·
  (d) %5 eksik eşiği (md. 133).
- **Uyum ölçüm ayrıntıları** (Q-48'de kullanıcı: "(a′) Bugünkü gibi, S8 sabit"; md. 134; `uyum.py` v0.1.1 davranışı, S8 hariç): S3 birincil GA pilotta BCa, tüm metinde
  yüzdelik (alan uyumu ile uç / öğe F1'de aynı); kararlılık K her evrede BCa; tüm metinde küme = sûre (`--eslem` girdi sözleşmesi; eşlemi üreten betiğin sınamasına girer — bu ibare denetim önerisidir, `rapor_q48_q49_kart.md` B-9; md. 134 metninde yok) ·
  S5 `bulus: hafiza` uçları birincil uç uyum tablosundan çıkar; üç tablo (birincil, hafıza, hepsi) · S7 Δ = K − U okuyucu başına; U = iki okuyucunun 1. tekrarları
  arası α (birincil ölçü κ ya da PABAK olsa da); çoğunluk kodu: üç tekrardan en az ikisi aynı değeri vermiyorsa eksik (bir ya da iki tekrar boşsa da) · S9 (ilk yarı) uç
  bandında n = |A| + |B| − |H1|; eşleşme bootstrap'ta A tarafının kümesine · **S8 PABAK'ın k'sı = kod kitabı değer kümesinin eksik kod olmayan değerleri ∪ gözlenen
  kategoriler; üç eksik kod (`uygulanmaz` / `belirsiz_metin` / `belirsiz_okuyucu`) yalnız gözlenirse sayılır** — PABAK kod kitabı yazımına göre kaymaz ·
  **k = 1 kenarı** (bilgi; S8'in doğrudan sonucu, yeni karar değil; denetim `rapor_sema_115_uyum_v02.md` §3 (ii), H-d): değer kümesinde tek eksik-olmayan değer varsa ve iki
  okuyucu her birimde o değeri vermişse k = 1; PABAK ve κ tanımsızdır (nokta yok), bant `kestirilemedi` (n < 30 ise `bant_yok`); v0.1.1'de gözlenmemiş eksik kod k'yı 2 yapar,
  PABAK 1,0 `guvenilir` verirdi. Sentetik sınama `uyum_sinama.py`'de (1.1.6) · S6 (bilgi):
  sıralı alanda eksik kodlar ölçekte yer almaz, eksik sayılır; md. 103b'nin "iki belirsiz tek kategori" kuralı sıralı ölçekte uygulanamaz. S9 ikinci yarı (tohum akışları)
  `uyum.py` belgesinde, kodla birebir (Seviye 1; denetim B-10). Seçilmedi: (a) hepsi v0.1.1 (S8: değer kümesi ∪ gözlenen) · (b) madde madde · (c) ertele (md. 134).
- **Kenar:** Dice / F1 birincil; eşleşme = kaynak aralığı kesişir + baş lemma + hedef lemma + hedef adres (±0); eşleşenlerde `kalip`, `islev`, `mesafe` koşullu κ;
  konkordans evreninde nominal α / κ; `hafiza` ayrı tablo (MA3 §1).
- **Uç:** **Uç-F1(H1) = 2·|H1| / (|A| + |B|)** birincil; H1 aynı işaret tokenı + aynı sırasız lemma çifti, H2 aynı pencere farklı işaret, H3 kök çifti;
  Macar eşlemesi sûre içinde, pencere şartıyla: H2 ve H3 aynı pencere (aynı sûre, |Δsıra| ≤ N, N = 3; md. 102), H3 H2 ile aynı pencereyi kullanır (Q-47'de kullanıcı:
  "(a) Sûre içi, pencereli"; md. 128c; seçilmedi: (b) H3 yalnız aynı ayette · (c) H3 pencere şartsız; md. 128c). 1.1.5'e kadarki "ayet içi Macar eşlemesi" ifadesi md. 128c
  gereği bu cümleyle değişti (kod zaten böyleydi: `uyum.py` `uc_hizala`).
  Bileşenler: Kat 1 onay / ret κ (PABAK), `el_ek` Dice, H1'de `iliski` / `yon` koşullu κ, Kat 3 birleştirmelerinde B-cubed F (MA3 §3; KR3 §3). H1 koşullu alanlar iki
  okuyuculu nominal alandır: birincil ölçüleri md. 133 sırasıyla seçilir (seyrekse PABAK, değilse κ; α ve asimetrik eksik birim yanında); `uyum.py` v0.2 aynı koşullu
  özeti `isaret_turu` için de verir (denetim `rapor_sema_115_uyum_v02.md` §3 (i), H-c).
- Hizalama H1 > H2 > H3 (MA2 C); hizalama betiği ve şema doğrulayıcı lemma / segment karşılaştırmasında iki tarafı NFC'ler (DN3 C-7; DNy C-7). Bant: nokta ≥ 0,80 ve %95 alt sınır ≥ 0,67 → `guvenilir`;
  nokta ≥ 0,67 → `sinirli`; aksi `guvenilmez`; n < 30 bant yok, `bant_yok` (MA2 B). Bant boşluğu: nokta ≥ 0,80 ama %95 alt sınır < 0,67 → `sinirli` (Q-46'da kullanıcı:
  "(a) sinirli"; md. 128b; seçilmedi: (b) `guvenilmez` · (c) `kestirim_genis`; md. 128b). n ≥ 30 iken nokta kestirilemezse `kestirilemedi` (kod `bant()`; ör. k = 1 kenarı, yukarıda).
  H1 > H2 > H3 ve bantlar Q-22'de kullanıcı: "(a) Taslak §6 aynen" (md. 101b).
- **Önkoşullar:** uyum yalnız `kodkitabi_surum`, hizalama betiği SHA'sı ve girdi SHA'sı iki okuyucuda aynıysa (MA3 §1); **iki kod donup hash'lenmeden uyum yok** ve uyum
  **hakemden önce** hesaplanır; hakem kararı ayrı alanda (MA2 D; DN3 C-5). Uzunluk tabakası (birim token üçlüleri) (MA3 §1).
- **Kör okuyucu tekrarları** (Q-31'de kullanıcı: "(a) R=3 pilot + %10" — matematikçi önerisi olduğu gibi; md. 97a; metin kuyruk Q-31, MQ31): okuyucu-içi kararlılık (K)
  önce ölçülür; okuyucular-arası uyum (U) yanında Δ = K − U ile raporlanır (Δ okuyucu başına; md. 134 S7); Δ ≈ 0 ise sonuç "model içi tekrar uyumu" adını alır, bağımsız güvenilirlik sayılmaz.
  A ile B farklı modeldir (md. 136): U = model farkı + gürültü; K, doldurma ve `belirsiz_*` oranları okuyucu başına ayrı raporlanır; pilot uyumu güvenilirlik raporu değildir (§6; md. 136).
  Tekrarlar ayrı okuyucu sayılmaz. Birincil U: iki okuyucunun önceden belirlenmiş 1. tekrarları arası; ikincil U: çoğunluk kodları arası, "yukarı yanlı" etiketiyle.
  Kararlılık ölçüsü: bu bölümdeki alan ölçüsü, 3 tekrar arası α, blok kümeli BCa; eşik bu bölümün bantları (≥ 0,80, %95 alt sınır ≥ 0,67; md. 101b, 128b); K < 0,67 alanı "kararsız"
  bayrağı, U raporlanır ama yorumlanmaz; birim düzeyinde tam eşleşme oranı (md. 97a; MQ31). Seçilmedi: (b) R = 3 yalnız pilotta · (c) R = 1 (md. 97a).
  **Zincir kararlılığı** (P-1'de kullanıcı: "Hepsi (a)"; md. 140): S alanlarında (§2) tekrar tutarlılığı "zincir kararlılığı" adıyla, birincil K tablosundan ayrı yazılır; nokta + sayı,
  bant yok (md. 140 P-1). Seçilmedi: (b) "sûre sonu tekrar uyumu", aynı yerde (md. 140).
- **Ön-dolgulu alanlarda** (kalıp, uç Kat 1, `k_tetik`, vakıf) ek iki değer: "kural ↔ okuyucu" taban κ'sı ve onay / el-ek ayrımı (DN3 C-3). Eşleme: her iki
  tarafta `birim_no` + `aralik` + `sinif`; el-ek adaylarla H1 kuralıyla eşlenir, 2×2 tablonun dört gözü dolar; onay / el-ek ayrımı `aday_id` dolu / boş ile çıkar;
  gizli ön-dolgular aynı şemayla `okuma2/gizli/ondolgu_gizli.jsonl`'da, κ okuma bittikten sonra (KR5). Q-27'de kullanıcı: "(a1) Karşıtlık + gök/yer" — `uc_k1` ve `k_tetik`
  açık: taban κ + onay / el-ek ayrımı okumadan kurulur; `kalip` ve `vakif` gizli: kural ↔ okuyucu κ okuma sonrası eşlemeyle (`vakif` için bağlanacağı okuyucu alanı tanımlanmadan hesaplanamaz: §12-8), onay / el-ek ayrımı yerine bağımsız rastlaşma;
  md. 97b'nin kalıp tarafındaki "onaylanan aday" tabakası bu eşlemeyle kurulur (§12-5) (md. 132). Seçilmedi: (a2) + `kalip` ve `vakif` · (b) hiçbiri (md. 98a yeniden açılırdı)
  · (c) gölge hariç hepsi · (d) ertele (md. 132).
- Pilotta küme 18 blok; küme az olduğundan BCa ve yalnız betimleme (MA3 §5). S çıktıları sûre düzeyindedir: pilotta blok kümeli aralık yok, yalnız betimleme (md. 139). Uyum kestirimdir: p yok, aile paydasına girmez.
- **Altın küme** (MA3 §2): `kesin` = pozitif, `dogru` = negatif, `tartismali` ayrı tablo → duyarlılık + yanlış alarm. İsabet: gevşek (`morph_suphe ∋ hâl`) birincil,
  katı (`irab_islev` → donmuş işlev→hâl tablosu) ikincil. Çerçeve tokenları işaretlenmez; çerçeve dışı `hâl` itirazları raporlanır. Wilson GA + sûre kümeli bootstrap;
  pilotta pozitif < 30 ise "kestirilemedi"; okuma bitmeden hesap yok. Sûre 37'de yalnız 6 `kesin` pozitif var (968: 1, 1038: 5) → pilotta duyarlılık kestirilemez, kestirim yalnız tüm metinde (DNs (3); md. 93b).
  Altının kör denetimi: Q-25'te kullanıcı: "(a) Kör yeniden tahlil" — başka bir dilbilimci ajan ilk taramayı görmeden, yalıtılmış ve belleksiz ortamda (md. 96a/b) 60 `kesin`
  + 60 `dogru` vakayı kör tahlil eder; R1–R6 / ELLE tabakalı; tohum `[2026, 12, 8, 3, 1]`; ölçüt 0 hata; hata çıkarsa altın düzeltilir (Seviye 3 `morph_duzeltme`,
  kullanıcıya gelir), duyarlılık iki altınla; altın küme sürümü (SHA) okumadan önce donar (md. 101c).
  9 tartışmalı vaka karara bağlandı: 5 düzeltme (12:43:14 NOM→ACC, 12:43:15 GEN→ACC, 72:23:5 GEN→ACC, 2:200:9 GEN→ACC, 11:71:9 GEN→ACC; md. 104b–c, 105a–b) ve 4 teyit
  kaydı (4:77:25, 10:61:34, 10:61:38, 58:7:30; md. 105a, 105c); "Altın küme (md. 101c) bu değişiklikten sonra donar" (md. 105).
- **Hakem** (md. 85f dilbilimci; MA4 §1): hakemin Okuma 1 bilgisi uyumu bozmaz, uzlaşılmış değeri bozabilir. Şartlar: (1) uyum hakemden önce, donmuş iki koddan;
  (2) `hakem_karar` + `hakem_kor: hayir` ayrı alan (md. 96c); (3) Okuma 1 karşılaştırması ve altın küme **ham iki kodu** kullanır, uzlaşılmış değer ikinci kol; (4) **çapa denetimi**
  (yalnız betimleme, p yok): ayrışan birimlerde hakem kodunun ve iki okuyucu kodunun Okuma 1'e eşitlik oranları yan yana. Hakem yalnız iki kod + metin + kod kitabını
  görür (DN3 C-5). **Meal 0/1/2 yargıcı kör olur** (37'yi okuyan uzman yargıç olmaz; MA4 §1). Q-19'da kullanıcı: "(a) + dört şart" — yukarıdaki dört şart ve görünürlük
  aynen; md. 85f değişmez (md. 96c). Seçilmedi: (a)+(d) kör gölge hakem ajan · (b) md. 85f olduğu gibi (md. 96c).

## 5. Körlük ve okuyucu girdisi
- **K-1 — izin listesi: 8 dosya (7 + `ondolgu.jsonl`, md. 132); başka dosya varsa paket çıkmaz** (DN4 §10-6; DN3 K-1; MT3 §2; DNy Y-1; DN5; KR5; md. 96a; md. 132). Sûre sonu çağrısı S'nin girdisi (md. 139) bu listede yok; bağı açık: §12-16.
  Adres: Q-4'te kullanıcı: "(a) Yalnız birim_no" (md. 93a; K-2 aşağıda). Morph: Q-3'te kullanıcı: "(a) Ham morph" (md. 93b).

| Dosya | İzinli | Yasak desen |
|---|---|---|
| `metin.jsonl` | opak `birim_no`, Arapça metin (NFC), numaralı kelime dizisi (md. 135) | `\d+:\d+`, sûre adı, besmele dışı başlık, ۞ ۩, Latin harf; yasak desen taraması numaralı kelime dizisi alanını da kapsar (md. 135) |
| `morph_opak.tsv` | `<birim_no>:k:seg` + öteki sütunlar aynen; `POS:` / `LEM:` yalnız burada | `\d+:\d+:\d+`, `morph_duzeltme` izi |
| `kodkitabi.md` | alan tanımları, pilot dışı örnekler | 37 adresi, Okuma 1 kayıt ifadesi, `POS:` / `LEM:` |
| `kural_ozeti.md` | C-4 süzgecinden geçen kurallar | aynı + KARARLAR madde no'su |
| `sablon.jsonl` | boş alanlar, `birim_no` | adres, dolu değer |
| `talimat.md` | iş tarifi, yalıtım kuralı | sûre adı / no, adres |
| `manifest.json` | dosya adları + SHA, `paket_id`, bilinen dabt farkı; bilinen farklar (MT6 §5) opak yazımla (md. 135) | eşleme içeriği, sûre no |
| `ondolgu.jsonl` (Q-27 (a1), md. 132) | kural adayları, opak; `katman` ∈ {`uc_k1`, `k_tetik`}; satır sırası `metin.jsonl` ile aynı | `sablon` yasakları + lemma / `POS:` / `LEM:` dizgesi, `betik_sha`, puan, sayaç (KR5); adres, `morph_duzeltme` izi, Okuma 1'den türetilmiş değer, güven puanı (DN5); `kalip` / `vakif` / anlatı katmanı (md. 132 `katman` kümesinin dışında); `ifade` katmanı (aynı nedenle; `ifade` adayının üretilip `gizli/`de tutulması: yönetici önerisi; şema dondurma kartında teyit); üreten lemması gölge 51 ya da fark kümesi 30'da olan satır (üreten lemma: tablonun altında, Z-3; md. 131; md. 132) |

  **Üreten lemma** (denetim `rapor_sema_114.md` Z-3; 1.1.5): bir adayın üreten lemması, adayı doğuran tokenın ham morph `LEM` değeridir (NFC): `k_tetik`'te tetik tokenı;
  `uc_k1` ve `kalip`'ta `kalip_kodu`nun eşleştiği işaret token(lar)ı; anlatı ve `vakif` adaylarında kuralın eşleştiği token(lar). "Gölge / fark lemmalarına ait satır 0" kuralı
  (bu tablo, §6 Körlük, §8 `okuma2_girdi.py`, gölge taslağı §6-1) **yalnız bu tanımla** okunur: üreten lemması gölge 51 ya da fark 30 kümesinde olan aday 0. Adayın
  `aralik`'ında (ör. bir `uc_k1` kutbunda) gölge / fark lemmalı token geçmesi adayı **düşürmez**; böyle meşru `uc_k1`, `kalip` ve anlatı adayları pakette ya da `gizli/`de kalır
  (düşürülselerdi gizli kümede seçici bir boşluk doğar ve taban κ etkilenirdi; adayın yokluğu da iz olurdu). Sentetik vaka §8'de.
  Ortak yasak: Okuma 1 meal / gloss n-gramları (≥ 5 sözcük), `IRAB_TARAMA_*` / `irab_tarama*` adları, `kesin|tartismali` altın etiketleri, depo yolları (DN4).
  Ham morph adıyla **"izinli araç girdisi"**dir; bu, md. 85e'deki "araç çıktıları gizli" hükmünün daraltılmasıdır (DNy (2); DN5). **md. 85e daraltması:** kullanıcı
  Q-3 kartıyla ("(a) Ham morph") onayladı — ham morph bir araç çıktısı olarak okuyucuya açılır; i'râb taraması (md. 89a'nın 246 düzeltmesi) gizli altın kümedir;
  sonuç sayımları düzeltilmiş katmanla (md. 93b).
  `morph_opak.tsv`'deki NFC dışı `LEM:` değerleri **aynen kalır**; okuyucu yanıtı ile envanter arasındaki eşleme NFC ile yapılır (yönetici önerisi; DNy C-7 açığı, kartta yanıt yok).
- **`ondolgu.jsonl` satır şeması — iki kart, alan adları farklı** (Q-27 karara bağlandı: md. 132, (a1); aşağıdaki uzlaştırma bu karara göre geçerlidir):
  - KR5: `aday_id` (tohumlu rastgele 8 hex, `birim_no`'dan ayrı akış), `birim_no`, `aralik` (`[<birim_no>:k_bas, <birim_no>:k_son]`, gerekirse `:p`), `katman`, `sinif`
    (`uc_k1` için 7 `isaret_turu`'ndan biri; `k_tetik` için yalnız `k_tetik`, lemma `morph_opak.tsv`'den okunur), `kalip_kodu` (opak). Okuyucu dosyaya yazmaz; yanıt kayıt
    dosyasında `aday_yanit[]` {`aday_id`, `karar` ∈ {onay, ret, belirsiz}}; yanıtsız aday eksik sayılır; el ekinde `uretim: el_ek`, `aday_id: null`.
  - DN5: `birim_no`, `alan`, `aday`, `kural_id`; yanıt şablondaki `ondolgu_karar` {onay, red, degistir}; `sablon.jsonl` boş kalır. Tetikleyiciler **ham morph'tan** koşar.
  - Uzlaştırma (yönetici önerisi; yanıt biçimi md. 132 kartında "her seçenekte aynı kalanlar" olarak gösterildi ve kararda yazılı): KR5 şeması (`katman` = DN5 `alan`, `kalip_kodu` = `kural_id`, `aralik` + `sinif` = `aday`); yanıt kayıt dosyasında `aday_yanit[]`
    (şablon boş kalır, DN5'in "dolu değer yasak" kuralı korunur); `degistir` = `ret` + `el_ek` kaydı; el-ek kaydında yeni alan **`yerine_aday_id`** hangi adayın yerine yazıldığını tutar, `aday_id` null kalır (DNs (2)).
  - **Q-27'de kullanıcı: "(a1) Karşıtlık + gök/yer"** (md. 132; md. 85e'nin ikinci daraltması, ilki md. 93b): paket 8 dosya; `ondolgu.jsonl` `katman` {`uc_k1`, `k_tetik`};
    kalıp (`kalip`), vakıf adayı (`vakif`) ve anlatı ön-dolguları (1P, قَالَ alıntı derinliği, adlı aktör, hitap) `gizli/ondolgu_gizli.jsonl`'da, aynı satır şemasıyla; gölge 51
    hiçbir dosyaya girmez (ne pakette ne `gizli/`de). Okuyucu `ondolgu.jsonl`'a yazmaz; yanıt `aday_yanit[]` {`aday_id`, `karar` ∈ {onay, ret, belirsiz}}, değiştirilen aday
    `yerine_aday_id`; kural ↔ okuyucu taban κ ve onay / el-ek ayrımı raporlanır (§4). Kalıp tarafında md. 97b'nin "onaylanan aday" tabakası okuma sonrası eşlemeyle kurulur
    (bağımsız rastlaşma; §12-5). `ifade` adayı (§3): gizli (yönetici önerisi; şema dondurma kartında teyit). Vakıf işaretleri Q-5 (a) gereği `metin.jsonl`'da görünür;
    `vakif` gizli aday satırıdır, bağlanacağı okuyucu alanı tanımsız (denetim `rapor_q27_kart.md` B-5 (ii); bu alan tanımlanmadan `vakif` için §4 taban κ'sı hesaplanamaz — açık nokta §12-8, dondurmadan önce kapanır).
    Seçilmedi: (a2) + `kalip` ve `vakif` (DN5; (a1) / (a2) bölmesi DNs (2)) · (b) 7 dosya, bütün kural çıktısı `gizli/` (md. 98a yeniden açılırdı) · (c) gölge hariç bütün katmanlar · (d) ertele (md. 132).
  - Çatışma (DN5, okurken bulundu): Q-5 (b) / (d) vakıf işaretlerini silerse `vakif` ön-dolgusu onları geri taşır → o durumda `vakif` yasak. Q-5'te kullanıcı:
    "(a) Taban olduğu gibi" — vakıf işaretleri metinde kalır, (b) / (d) seçilmedi; bu çatışma doğmaz (md. 93c). `k_tetik` adayı yalnız donmuş 26 tetik lemmasından
    gelir (`tetikler: true`, KZ2 A; `tablolar/okuma2/k_tetik_listesi.json` 9bc96018…; md. 130); gölge 51 hiçbir dosyada yok (md. 132). Zincir tamamlandı: Q-26 koşusu
    (md. 126–127) → Q-12 dondurma (md. 130) → Q-27 (md. 132).
- **Konkordans = ikinci paket** (Q-9'da kullanıcı: "(a)+(a1) Konkordans", md. 94c; DB5; DN5; DNy Y-2). Sıra: okuyucu sûre kayıtlarını SHA ile kilitler → sûre sonu çağrısı S (§2; md. 139) → okuyucunun hafızadan önerdiği uzak
  bağlantılar `uzak_hafiza.jsonl`'a yazılıp SHA ile mühürlenir (S'den sonra, paket 2'den önce; md. 139) → paket 2 + `manifest2.json` (ayrı `paket_id`, izin listesi, SHA) teslim edilir; paket 1'in listesi değişmez (DB5 §1).
  Lemma kümesi okumadan önce betikle donar; (a1) seçildi: okuyucudan bağımsız, "pilotta B3 kalıp tetiği almış içerik lemmaları", iki okuyucuya aynı paket (DB5; md. 94c).
  Seçilmedi: (a2) okuyucunun işaretledikleri (DN5) · (b) okurken serbest · (c) tutulmasın (md. 94c). Bütün geçişler; üst sınırı aşan lemma gerekçeyle `konkordans_disi`, sınırı matematikçi belirler (DB5 §2). Satır: opak `uzak_id` (ayrı tohum / tuz,
  `birim_no` ile birleştirilemez; DN5 adı `kimlik`, tekleştirme `uzak_id` — yönetici önerisi), lemma (NFC), segment sırası, **yalnız o ayetin** Arapça metni (NFC, Q-5
  kuralından geçer, DN5 — Q-5 (a): hareke + vakıf işaretleri kalır, yalnız ۞ ve ۩ çıkar; md. 93c); komşu ayet, meal, sûre kimliği ve opak sûre grubu yok; sıra tohumla karışık; pilot içi geçiş yok; her satırda `kaynagi_tanidi`;
  paket 2 kayıtları paket 1 kayıtlarını değiştiremez; eşleme yalnız yöneticide (DB5 §3–4). Paket 1 yasak desenleri + mushaf sırası, ana `birim_no` (DN5).
- **Sahte sızıntı enjeksiyonu** (`okuma2_girdi.py --enjeksiyon`, tohum `[2026, 12, 8, 6]`; DN4): paket kopyasına ≥ 40 enjeksiyon, 9 tür eşit: `s:a` / `s:a:k`;
  Türkçe / Arapça sûre adı varyantları; Okuma 1 meal parçası (birebir + tek harf değişik); morph dışına `LEM:` / `POS:` satırı; morph'a gerçek adres sütunu;
  altın / tarama dosya adı; depo yolu; NFD Arapça ad — **yalnız `morph_opak.tsv` `LEM:` sütunu dışındaki dosya ve sütunlarda** enjekte edilir ve taranır, çünkü ham morph'taki NFC dışı `LEM:` değerleri izinlidir ve temiz pakette yanlış alarm verirdi (DNs B-2); izin listesi dışı ek dosya; **(10)** izin dışı ön-dolgu alanı / `ondolgu.jsonl` içine adres, lemma ya da izin dışı
  `katman` (DN5; KR5); **(11)** konkordansta sıralı ya da birleşebilir kimlik (DN5); 11 türle ölçüt "tür başına ≥ 4" (DN5). Sızıntı enjeksiyon testi `metin.jsonl`'ın numaralı kelime dizisi alanını da kapsar (md. 135). Liste `ciktilar/`a, tarayıcı listeyi görmeden
  koşar; görev metni de taranır (DN5). Başarı: duyarlılık %100 (tür başına), temiz pakette yanlış alarm 0, iki koşu aynı SHA; kaçan türde betik onarılır, yeni tohumla tekrar, ilk sonuç kayıtta kalır.
- Morph yüzeyi ile ana kol arasındaki dabt farkı (ör. U+06ED)
  normalleştirilmez, manifestte "bilinen dabt farkı" (MT3 §2.3). Yasak listesi ayrıca: `IRAB_TARAMA_*.md`, `irab_tarama_oneri.json`, `irab_tarama.py` (MA3 §2).
- **K-2 — adres yok:** şablon ve dosya adları adres taşımaz; s:a:k eşlemesi okuma sonrası betikle (§1).
- **K-3 — erişilemezlik:** okuyucu ajan depo dışında, yalıtılmış dizinde **yalnız paketle** çalışır; körlük "gösterilmeyen" ile değil "erişilemeyen" ile sağlanır;
  yalıtım denemesi zorunlu (DN3 K-3). Q-18'de kullanıcı: "(a) Yalıtılmış dizin + rol kartı" — okuyucu rol kartı yazılır (yeni üye); yalıtım denemesi: depo dosyasına
  erişim başarısız olmalı; yalıtım 7 kör rolün hepsine (md. 96a; sayı md. 125a). Seçilmedi: (b) depoda, gizlilik talimatla (md. 96a).
- **Y-3 — yalıtım bütün kör rollere** (DNy Y-3; DN5; DNs B-1; md. 96a): 7 rol (md. 125a; gölge hakem yok, md. 96c), rol başına izin listesi — okuyucu A ve B: paket 1 (+ paket 2; S çağrısında ayrıca o tekrarın kendi kilitli blok kayıtlarından gereken alanlar, md. 139; bu girdinin izin listesi / tarama / enjeksiyon bağı açık: §12-16) · "hangi sûre?" sınaması: yalnız `kural_ozeti.md` · Q-25 kör tahlil (md. 101c): metin + `morph_opak`, tarama etiketi yok · Q-26 yeniden kurma (md. 98c): sınıf ölçütü + sıklıksız lemma
  listesi · `kacirilan` sınaması: **denetçiden yeni yalıtılmış ajana geçer** (denetçi 37'yi gördü; DN5); izin listesi: karışık örneklemin opak `metin.jsonl` satırları + donmuş
  sınıf ölçütü; morph ve tetik listesi yok, kanarya var (DNs (5)-6) · **meal 0/1/2 yargıcı** (MA4 §1 "kör olur"): Arapça metin + kaynak etiketsiz iki meal + 0/1/2 ölçütü (DNs B-1). **Yasak yollar:** depo kökü
  bütünüyle (özellikle `notlar/` — KARARLAR, `ekip_masasi/`, `kiraat/pilot37/` —, `tablolar/`, `ciktilar/`, `veri/`, `betikler/`, `sunum/`, `.git/`, `.claude/`) ve uzak depo
  (`gh`, ağ). Yalıtım denemesi: her rolde depoya kanarya dizgesi konur; çıktıda geçerse ihlal (DN5).
- **Dizin yalıtımının kapatmadığı yol (DN5, K bulgusu):** harness ajana kullanıcı belleği anlık görüntüsünü ve proje belgelerini (oturum adları, okuma konumu) cwd'den
  bağımsız verir; ancak belleksiz ve projesiz çalıştırmayla kapanır. Q-29'da kullanıcı: "(a) Belleksiz ayrı ortam, API" — kör ajanlar bellek ve proje bağlamı olmadan
  ayrı ortamda; yol: API (`betikler/kor/kor_api.py`, kullanıcının bilgisayarında, kullanıcının anahtarıyla); her koşudan önce ortam doğrulama + kanarya;
  `gonderilen_sha256` kayıtta (md. 96b). Seçilmedi: (a') gizli sohbet yolu · (b) bilinen sınır · (c) ortam kurulana kadar dur (md. 96b).
  Tekrar sayısı: Q-31'de kullanıcı: "(a) R=3 pilot + %10" (md. 97a; ayrıntı §2 çağrı alanları, §4 kör okuyucu tekrarları, §6, §8 örneklem çekici).
- **C-4 kural özeti** (DN3 C-4; DN4 §10-7; DB4 §2): KARARLAR dosyası değil, genel cümlelerle kural özeti. **Girer:** esmâ / lafız kural adları ve tanımları,
  gloss / meal ilkeleri, md. 72 ve hitap / 1P kuralları, eksik değer tanımları, alan sınırları. **Çıkar:** sayılar, test sonuçları, aday no'ları, ön-kayıt / null
  sonuçları, merkez sonuçları, kullanıcı oyları, Okuma 1 ayet kayıtları, md. 85–88 tasarım ayrıntısı. **Sahip:** dilbilimci yazar; yönetici her cümlenin KARARLAR
  kaynağını iç sürümde tutar (pakette silinir); denetçi `kural_ozeti_denetim.py` ile tarar ve kör "hangi sûre?" sınaması yapar (37'yi okumamış ajan; tahmin oranı
  bilinen sınır olarak raporlanır). **Zaman:** son sürüm Q kararlarından sonra, Evre 1 dondurmadan önce; özet `girdi_sha`'ya girer, sonraki değişiklik sürüm artırır.
  **Not (okurken bulundu, DN4):** KARARLAR'da 37 adresi 5 yerde geçiyor (+ "Sâffât" adı geçen satırlar); s. 539 Kural 3'ün örneği 37:164 özetten çıkar (DB4 §2).
  **Örnekler ve gloss bölümü:** Q-32'de kullanıcı: "(a) Taslaktaki gibi" — kural özeti TASLAK 0'daki gibi: tek örnek 72:1, md. 55q / 55h çıkar (md. 103a).
  Seçilmedi: (b) 14:22 ve 2:30 kalır · (c) örneksiz (md. 103a). (1.0'daki "pilot dışı örnekler 14:22 ve 2:30 kalır (DB4 §2)" cümlesi bu kararla düştü; md. 103a.)
  Eksik değer tanımları özete C-4 "Girer" listesiyle girer; tanım metni §12-3'e bağlıdır (Seviye 2 teyit bekliyor).
- **Ön-dolgu görünürlüğü:** anlatı ön-dolguları gizli, uç Kat 1 ve 🜂 tetikleri açık (KR3 §4.6); Q-27'de kullanıcı: "(a1) Karşıtlık + gök/yer" (md. 132). **Gerekçe (C-3):** anlatı ön-dolguları (1P, قَالَ, adlı aktör,
  md. 72) Okuma 1 türetimlerinin kurallarıdır ve okuyucunun yapması istenen yargının (kim konuşuyor) kendisini önceden verir; uç Kat 1 ve 🜂 tetikleri yalnız aday
  konum gösterir, yargı (zıtlık, `tetik_gecerli`) okuyucuda kalır (yönetici önerisi: KR2 A "gösterilmez" ve KR3 §4.6 "açık kural" ayrımının gerekçesi; kartlarda bu
  gerekçe cümlesi yok). Ortak girdinin uyumu şişirme riski taban κ ile ölçülür (§4). `ondolgu.jsonl` ayet ayet bir betik çıktısıdır; açılması md. 85e'nin ("araç çıktıları
  gizli") ikinci daraltmasıdır (ilki md. 93b); kullanıcı md. 132 kartıyla onayladı.
- Vakıf işaretleri: Q-5'te kullanıcı: "(a) Taban olduğu gibi" — hareke + vakıf işaretleri kalır; yalnız ۞ ve ۩ çıkar (MT2 B; md. 93c). Vakıf etkisi riski kayda geçer;
  kontrol metniyle simetri kontrol turunda (Q-17) (md. 93c). Q-17'de kullanıcı: "(a) Ana + kontrolde imlâî kol" — kontrol turunda Kur'an örneklemi kontrol metniyle aynı
  imlâî-harekesiz-vakıfsız biçimde yeniden okunur (md. 97c).
- Kıraat bayrağı gösterilmez: Q-6'da kullanıcı: "(a) Okuyucu görmez" — bayrak okumadan sonra kuralla birleştirilir, liste olmayan sûrelerde `bilinmiyor`, okuma beklemez (md. 92a).
- **Bilinen sınırlar** (kayda geçer, gizlenemez): 182 ayet uzunluğu yalnız sûre 37'de var; açılış ve fâsıla sûreyi ele verir (DN3 C-2); tüm metinde besmele sûre
  sınırını verir (MT3 §4.3); dil modeli okuyucu Kur'an'ı tanır (`kaynagi_tanidi`, `tahmin_adres`, `bulus: hafiza`).

## 6. Pilot (sûre 37) ve tüm metin
- İki kör ajan okuyucu + denetçi; kayıtlar donup hash'lenir (MA2 D). Pilotta okuyucu başına R = 3 tekrar (182 × 2 × 3 = 1092 ayet-okuma, ≈ 108 çağrı); tekrarlar
  ayrı okuyucu sayılmaz (md. 97a; MQ31). Tüm metinde ~%10 tohumlu tabakalı alt örneklemde R = 3, kalanında R = 1 (md. 97a). Blok çağrılarına S (6) ve ortam doğrulaması eklenince ≈ 122 çağrı (md. 136; döküm kart Ek 1: 108 + 6 + 8).
- **Okuyucu ataması** (K-A2a'da kullanıcı: "(b) Farklı model"; md. 136): okuyucu A = `claude-opus-5-5` (Q-26'da çalıştı), okuyucu B = `claude-fable-5-2` (kullanıcı beyanı,
  2026-12-11 01:13: "sanırım fable da kullanabilir"; **DOĞRULANMADI**). Ortam doğrulaması `kor_api.py dogrulama --model claude-fable-5-2` (4 çağrı, Kur'an metni yok; karar metnindeki komut; belge notu, karar değil: doğrulama varsayılanı `max_tokens` 500 olduğundan
  "16000 iki modelde eşit" sınaması `--dogrulama-maks 16000 --cikti …` ile ve iki model için (A da) ayrı ayrı koşar; araç onarımı `notlar/okuma2/KOR_API_DOGRULAMA_MAKS_DEGISIKLIK.md`,
  `kor_api.py` 763eb518…; denetim `rapor_sema_117.md` Ö-B1); başarısız olursa
  (b) düşer ve kart kullanıcıya döner, (c)'ye kendiliğinden geçilmez. Doğrulamada sınanır: `max_tokens` 16000 iki modelde eşit, `temperature` gönderilmeden geçiş, düşünme belirteçleri,
  `model_yanit`, güvenlik önlemleri (md. 136). Seçilmedi: (a) aynı model, farklı rol (md. 95 yeniden açılırdı) · (c) fark yok (sapma) · (d) ertele (md. 136).
- **Blok sınırı ve çıktı sınırı** (P-A2'de kullanıcı: "Hepsi (a)"; md. 140): P-3 `pasaj_siniri`'nin blok ilk ayetinde konma oranı öteki ayetlerle yan yana, okuyucu başına,
  betimleme (md. 140 P-3) · P-4 API'siz çıktı boyu provası en büyük blokla (12 ayet; düşünme belirteçleri kestirilemez, Q-26'da %42–54); kestirim + Q-26 düşünme payı 16000'in
  %70'ini aşarsa blok boyu DEĞİŞMEZ, kullanıcıya dönülür (md. 140 P-4). Seçilmedi: P-3 (b) raporlanmaz · P-4 (b) prova yok (md. 140).
- **Okuyucu / hakem dışlaması:** 0.1'deki "kozmolog pilotta okuyucu olmasın" **yönetici önerisi**ydi (DN3 N-1); kart metni: kozmolog Okuma 2'de okuyucu değil,
  mercek alanlarında hakem değil (KZ3 §4). Q-14'te kullanıcı: "(a) Yeni kart metni" — kozmologun cümlesi "Okuma 2'nin hiçbir sûresinde okuyucu, mercek alanlarında
  hakem değilim" (md. 99c).
  MA4 §1 hakem kısmını geri çekti: 37'yi okuyan uzman pilotta **okuyucu ya da meal yargıcı olmaz**, hakem §4 şartlarıyla olabilir (md. 85f değişmez); Q-19'da kullanıcı: "(a) + dört şart" (md. 96c).
  Tetik listesinin 37'yi görmemiş ajanla yeniden kurulması (DN3 N-1): Q-26'da kullanıcı: "(a) Bağımsız ajan kurar" — 37'yi görmemiş, yalıtılmış belleksiz ajan (md. 96a/b)
  sınıf ölçütü + sıklıksız lemma listesinden listeyi yeniden kurar, diff raporlanır (md. 98c). Seçilmedi: (b) kozmolog beyanı yeter (md. 98c).
- Pilotta (37) iki okuyucu da 182 ayetin tamamını okur (md. 100c; md. 97a).
- **Kullanıcı 20 ayeti** (18 blok × 1 + 2 rastgele; tohum `default_rng([37, 2026, 12, 8])`, SHA'sı okumadan önce donar; MA2 D); Q-24'te kullanıcı: "Üçü de (a)" (md. 102).
  Kullanıcının ~60 ayeti: Q-7 (a) — 20 pilot + 40 tüm metin örneklemi (md. 102). Ayet düzeyinde n < 30 → **insan çapası pilotta
  bant almaz**; pilotun amacı **anlaşılırlık** (DN3 N-2; MA3 §6). Kullanıcı alanları: anlatı + uç + meal yargısı; ajan çıktısını görmeden okur (MA3 §6).
- **Başarı eşikleri** (MA3 §4, aynen); Q-22'de kullanıcı: "(a) Taslak §6 aynen" (md. 101b):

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
  ikinci kısa pilot (MA2 D); ikinci pilot Seviye 3 (md. 101b).
- **`kacirilan` duyarlılığı** (MA3 §1): karışık kör örneklem n₀ = 300 tetiksiz + n₁ = 100 tetikli; denetçi listeyi görmeden donmuş sınıf ölçütüyle yanıtlar — **denetçi değil, 37'yi görmemiş yalıtılmış yeni ajan** (DN5 Y-3);
  tetik duyarlılığı = T / (T + N₀·p̂/d); tohum `[2026, 12, 8, 3, 2]`, sûre uzunluğu tabakalı. Ölçüm, test değil.
- **Gölge karşılaştırması** (md. 130 ikinci madde; **md. 131**, kullanıcı: "(c) 51 + fark kümesi 30" — bu seçim G-1…G-10 ve ikincil kolu kapsar, G-2b'yi kapsamaz (G-2b: öneri; kullanıcı onayı bekliyor (Q-57)); tanım: matematikçi `notlar/okuma2/GOLGE_KARSILASTIRMA_TASLAK.md` sürüm 2.2;
  denetim `notlar/denetim_okuma_sonu/rapor_golge_kart.md`). **Q-26 diff'inden SONRA tasarlandı; betimsel; eşik, test ve karar kuralı yok.**
  **Girdiler.** Birincil: `tablolar/okuma2/k_tetik_listesi.json` (9bc96018…) gölge satırları (`tetikler: false`, `kaynak: "Q-26 ajan t1"`, 51 lemma, `sinif_ajan_t1`,
  `secilme_sayisi` / `secilme_payda`). İkincil kol: fark kümesi `tablolar/okuma2/golge_fark30.json` (d4ec5f29…; `betikler/okuma2/golge_fark30.py` 51fa9a3f… ile
  `ciktilar/kor/q26/diff.json` 073dc524… çoğunluk yalnız-ajan kümesi (78) eksi gölge liste (51); 30 lemma, hepsi A1, hepsi 2/3 = 2. ve 3. tekrar; diff sonrası ortaya çıktı,
  tek çekilişe bağlı). Tetik: aynı liste dosyasının 26 `tetikler: true` satırı. Karşılaştırılan `kacirilan`: **yalnız pilot (sûre 37) okuyucu A ve B kayıtlarındaki
  `kacirilan` alanı; `kacirilan` sınama ajanının (tüm metin örneklemi) yanıtları girmez.**
  **Gölge geçişi.** Sûre 37'de morph `LEM`'inin NFC biçimi gölge satırının **`lemma`** alanına (NFC) eşit olan kelime (s:a:k); `envanter_anahtari` eşleştirmede kullanılmaz
  (gölgede 4, fark kümesinde 1 lemmada NFC'den farklı). Birim kelime; ayet ve lemma-tür sayıları ayrıca. Fark kümesi geçişi aynı tanımla `golge_fark30.json` `lemma` alanından.
  **Katman.** Birincil ham morph (`veri/morph.txt` 742bfac5…; tetiklerle aynı katman; md. 93b); düzeltilmiş katmanla (`tablolar/morph_duzeltme.json` f0ab7100…) da sayılır;
  iki katman arasında geçiş farkı 0 değilse iki sonuç da yazılır ve fark eden kelimeler (s:a:k, iki `LEM`) tam listelenir. K-kaydı kategorisi ham katmanda belirlenir.
  **Tetikli ayet.** 26 🜂 tetik lemmasından (`tetikler: true`; aynı NFC eşleşmesi, aynı katman) en az birini taşıyan ayet; **kalıp / uç tetikleri sayılmaz.** Betik bu kümeyi
  morph'tan kendisi kurar ve §8 tetikleyici betiğinin 🜂 çıktısıyla karşılaştırır; eşit değilse durur. Tetiksiz ayetteki gölge geçişi **erişilebilir**, tetikli ayettekiler
  **erişilemez** (yalnız sayı yazılır). Oranların paydası erişilebilir geçiştir.
  **K-kaydı.** Okuyucunun tetiksiz bir ayette `var` dediği `kacirilan` satırı (ifade token aralığı + önerilen sınıf; KZ2 B); aralık adres eşlemesiyle s:a:k kelimelerine çevrilir.
  Alt alan adları ve ayet başına K-kaydı sayısı (tek / çok) şema dondurulurken kesinleşir; tek ise G-3 sıkı sonucu ayet düzeyiyle birlikte raporlanır.
  **Eşleşme.** Birincil sıkı: aynı ayette o okuyucunun bir K-kaydı var ve token aralığı geçişin kelimesini içerir (±0 kelime); ikincil gevşek: aynı ayette o okuyucunun en az bir
  K-kaydı var (aralığa bakılmaz). Birincil okuma: okuyucu A 1. tekrar ve okuyucu B 1. tekrar, ayrı ayrı (havuzlanmaz); ikincil: her erişilebilir geçiş için 6 okumada (2 okuyucu
  × R = 3) işaretlenme sayısı m (0–6).
  **K-kaydı kategorisi** (aralıktaki kelimelerin lemmalarına göre; öncelik sırası `golge` > `fark30` > `tetik` > `diger`, ilk tutan kategori): `golge` = aralıkta ≥ 1 gölge
  geçişi; `fark30` = gölge geçişi yok, ≥ 1 fark kümesi geçişi; `tetik` = aralıkta 26 tetik lemmasından biri (tetiksiz ayette 0 beklenir; 0 değilse betik durur, denetçiye gider);
  `diger` = hiçbiri (`diger` kayıtların aralık lemmaları tam listelenir, yorumsuz).
  **Raporlanır** (hepsi sayı; oranların yanında Wilson %95 GA yalnız ölçek göstergesidir, çıkarım için kullanılmaz; her oranın lemma-tür düzeyindeki karşılığı da verilir):
  G-1 gölge geçişi (kelime / ayet / tür) · G-2 erişilebilir / erişilemez (kelime / ayet / tür) · G-3 işaretlenen erişilebilir geçiş (sıkı, gevşek; A t1, B t1 ayrı; tür
  düzeyinde "en az bir geçişi işaretlenen tür / erişilebilir tür") · G-4 m dağılımı (m = 0…6 için geçiş sayısı; 6 okumanın hiçbirinde işaretlenmeyen geçişlerin lemma listesi
  tam) · G-5 K-kaydı sayısı ve `golge` / `fark30` / `tetik` / `diger` dökümü (A t1, B t1 ayrı) · G-6 K-kayıtlarında `golge` payı (kayıt düzeyi; ayet düzeyi: K-kaydı olan
  tetiksiz ayetlerden gölge geçişi taşıyanların oranı) · G-7 G-1…G-3 ve G-6'nın `sinif_ajan_t1` (A1–A4) kırılımı (kozmologun diff sonrası grup adları kullanılmaz) · G-8 G-3'ün
  `secilme_sayisi` (3/3, 2/3, 1/3) kırılımı; 1/3 satırındaki üç lemma (gölgede olup çoğunlukta olmayanlar: `golge_fark30.json` `golge_cogunluk_disi`) adıyla yazılır · G-9 sıkı
  eşleşen geçişlerde K-kaydının önerilen sınıfı = `sinif_ajan_t1` mi: eşit / farklı / boş (önerilen sınıf yazılmamış) sayıları, κ yok · G-10 tutarlılık (`tetik` kategorisi = 0;
  ham / düzeltilmiş katman farkı ve fark eden kelimeler; adres eşlemesinde düşen aralık sayısı, 0 beklenir; tetikli ayet kümesi tetikleyici 🜂 çıktısıyla eşit).
  **İkincil kol (fark kümesi 30):** G-1, G-2, G-3 (sıkı ve gevşek; A t1, B t1 ayrı) ve G-5'teki `fark30` satırı; G-7 / G-8 uygulanmaz (30'un hepsi A1 ve 2/3). İkincil kol ayrı
  tabloda yazılır, birincil sayılarla toplanmaz.
  **Ek betimsel satır — öneri; kullanıcı onayı bekliyor (Q-57)** (Seviye 3; md. 131 kartının kısa sayı listesinde yoktu; denetim O-2; şema dondurma kartıyla birlikte ayrı ve örnekli sorulur, kullanıcı kararı değildir):
  G-2b = erişilemez geçişlerden, ayetteki bütün 🜂 tetikleri o okuyucunun 1. tekrar `tetik_gecerli` kaydında `anlam dışı` olan ayetlerdekiler (okuyucu başına sayı);
  `tetik_gecerli`nin tetik başına mı ayet başına mı tutulduğu ve `belirsiz` değerinin sayımı şema dondurulurken kesinleşir (şema §12-7).
  Hesaplanmaz: κ / α, okuyucular arası uyum, kaçırma oranı ya da tetik duyarlılığı tahmini (o, ayrı `kacirilan` sınamasının işidir), eşik, karşılaştırma testi.
  **Körlük.** Gölge liste ve fark kümesi okuyuculara, `kacirilan` sınama ajanına, meal yargıcına ve öteki kör rollere gitmez; paket denetimi (`okuma2_girdi.py`, paket okuyucuya
  gitmeden önce; §8) adayı üreten lemması (şema §5; Z-3) `golge_liste` ya da `fark_kumesi` kümesinde olan işaret / ön-dolgu satırı sayısının 0 olduğunu doğrular
  (paket ve `gizli/`; md. 132); aralığında gölge / fark lemmalı token geçen meşru aday düşmez; `kacirilan` sınama örneklemi yalnız 26 tetikle tabakalanır.
  **Zaman ve kota.** `betikler/okuma2/golge_karsilastirma.py` (`PYTHONHASHSEED=0`, rastgelelik yok) ve bu maddenin işlemsel kaynağı `GOLGE_KARSILASTIRMA_TASLAK.md`
  şemayla birlikte SHA ile donar (SHA'lar dondurma commit'inde §8'e yazılır; ikisi çelişirse bu madde geçerlidir). Betik, pilot kayıtları kilitlenip SHA'ları yazıldıktan ve
  adres eşlemesi yapıldıktan sonra bir kez koşar; ara sonuç görülmez. Ajan çağrısı yoktur; gerçek koşu kotasına girmez (md. 131). Rapor md. 98b'nin pilot sonrası yeniden
  sorusundan önce yazılır ve o karta girdi olur.
  **Ne kanıtlamaz.** Gölge listenin doğru ya da yanlış olduğunu; tetik listesinin duyarlılığını (o ayrıca ölçülür); sûre 37 sızıntısını; Kur'an'a dair herhangi bir yapıyı
  (md. 53d). Erişilemez geçişlerde okuyucunun ne göreceği bu tasarımla bilinmez. Karşılaştırma yalnız bir okuma aracının (tetik listesi + okuyucu) pilotta nasıl davrandığını betimler.
- **Tüm metin:** A 6236 ayet; B tabakalı (~700–840 bir güç varsayımı); seyrek alanların tabakaları betik çıktısından okumadan önce kurulur, ağırlık kuralı ön-kayda girer
  (MA3 §6); Q-8'de kullanıcı: "(a) Tabakalı ~700–840"; "700–840" güç varsayımı (md. 100c). Seçilmedi: (b) 6236 ayetin tamamı · (c) B yok (md. 100c).
  Testlerde pencere: birincil ±3, duyarlılık kolları ±1 / ±5 okumadan önce donar, aile dışı, tek tabloda; null aynı pencereyi korur
  (konum-eşli karıştırma); pencerenin token genişliği betimleme (MA4 §2). Q-11'de kullanıcı: "Üçü de (a)" — el sınırı (`pasaj_siniri`) blok sonunda donar, `pasaj`
  değerini betik yazar; birincil pencere aynı sûre içinde sabit ±3 ayet (sûre sınırında kesilir, kesilenler bayraklanır); duyarlılık kolları ±1, ±5 ve el sınırı;
  null model aynı pencereyi korur; N ve kollar pilot verisine bakılmadan donar, değiştirmek sapmadır (Seviye 3) (md. 102). Numaralı aday açılmaz; gözlem `kesif_gunlugu`'na (KR2 C).
- **§6a Merkez kataloğu** (`tablolar/merkez_katalogu.json`, şemayla donar): M-1 lafız … M-6 uç grafı en yüksek dereceli düğüm (KR2 C), **M-7 tanım grafı merkezi**
  (KR3 §1); **M-1 / M-2 baştan betimleme** (MA3 §1). Kontrol kolları önceden yazılır: sıklık / DP eşleşik merkezler, tetik kaydırma, derece korumalı yeniden bağlama,
  birlikte-geçiş tabanı (KR3 §1).

## 7. Katmanlar arası sınırlar (tur 3 sonrası)
- **Karşıtlık:** tek yazım yeri `uc.jsonl` (KR3 §2; DB3 §2). Dilbilimci karşıt kenar yazmaz; kutup geçerliliğini doğrulayıcı + dil kod kitabı denetler (DB3 §4.3).
- **Kozmik:** `uc` silinir, bağ `uc_id[]` (KZ3); `cift` (gece / gündüz) uç kaydını `uc_id` ile gösterir (KR3 §2, 3:190).
- **Morph:** Q-3 (a) ham morph (md. 93b); tasarım §4 altın küme + §5 K-1.
- **Kıraat:** okumada yok; sonradan kuralla; lemma çapası Hafs (MT3 §4.4).
- **Rab:** `rab_gonderge` tek yer (DB3 §3).
- **Gönderge:** sahibi dilbilimci (DB3 §3–4).

## 8. Betikler (zamanı aşağıdaki kurala ve "zaman" sütununa göre, md. 138; hepsi `PYTHONHASHSEED=0`, depoda, SHA kayıtlı; DN3 (7) + (3))
**Zaman kuralı** (K-A3'te kullanıcı: "(e) Ölçüme dokunan önce"; md. 138): ölçüme girdi üreten ya da başarı ölçütü hesaplayan betik, ölçtüğü verinin ham çıktısı görülmeden donar.
A grubu + `turet_gorunum.py` + uç grafı Kat 3 + `anlam_no` raporu pilottan önce donar; mekanik dört B betiği (adres birleştirme, kıraat birleştirme, `rasm_ozel`, keşif günlüğü
denetçisi) kilitten sonra yazılır, ilk koşudan önce donar; altın küme isabetini pilot ham çıktısını görmemiş ajan yazar; kalan C (tüm metin) ertelenir (md. 138). Her seçenekte ortak
olanlar (kartta açık): `karsilastirma_denetim.py` bütünüyle pilottan önce donar (pilot Kozmik satırı, md. 101b); merkez kataloğu listesi şemayla donar (§6a, md. 95); pilot sonuçları
pilottan önce donmuş sürümlerle hesaplanır, sonraki yeniden hesap "pilot sonrası sürüm — keşif" etiketi taşır (md. 138). **Sınıflandırmayı denetçi yapar** (md. 138): "zaman" sütununda
md. 138 metninde adıyla geçen betikler ve önceki kararlarla zamanı bağlı olanlar yazılıdır; öteki hücreler "denetçi sınıflandıracak" yer tutucusudur. Grup adları (A / B / C)
`notlar/okuma2/PILOT_KRITIK_YOL.md` §2'deki bölünmeye göredir. Seçilmedi: (a) plan bölünmesi · (b) A + B önce · (c) hepsi önce · (d) ertele (md. 138).
**Matematikçi sınıflandırma önerisi — öneri, denetçi teyidi bekliyor** (kart taslağı `notlar/okuma2/KART_KA2_KA3_TASLAK.md`; denetimde düzeltilmiş hâli `notlar/denetim_okuma_sonu/rapor_ka2_ka3_kart.md`
Ek 3; "risk" ölçüm değil, yargıdır; eğilim sahibi kendi seçeneğini yazdı, beyan kartta): `turet_gorunum.py` ölçüme girdi (K1, `pasaj`, `uc_id[]`), risk yüksek · uç grafı Kat 3
ölçüme girdi (Kat 3 B-cubed F), yüksek · `anlam_no` raporu kısmen (kural dışı açılış 0 + tutarlılık), orta · adres birleştirme, kıraat birleştirme, `rasm_ozel`, keşif günlüğü
denetçisi mekanik (SHA ile doğrulanır), düşük · altın küme isabeti tüm metin ölçüsü, orta (pilot ham çıktısını görmüş ajan yazmamalı) · örneklem çekici B tabakaları, %10 alt örneklem,
kullanıcının 40 ayeti tüm metin girdisi, tüm metin okumasından önce donar · örneklem çekici `kacirilan` ve altın denetimi zamanı K-A12'ye bağlı · merkez hesaplama betiği tüm metin.

| Betik | Üretir | Denetim ölçütü | Zaman (md. 138) |
|---|---|---|---|
| `okuma2_girdi.py` | 8 dosyalık paket (`metin.jsonl`'da numaralı kelime dizisi, md. 135; blok paketleri + önceki 3 ayet bağlamı, md. 137; `ondolgu.jsonl` `katman` {`uc_k1`, `k_tetik`}; md. 132), opak eşleme, manifest, izin listesi taraması, `gizli/ondolgu_gizli.jsonl` (`kalip`, `vakif`, anlatı; `ifade` adayının üretilip `gizli/`de tutulması: yönetici önerisi; şema dondurma kartında teyit) | iki koşu SHA eşit; tohumlu sahte sızıntı yakalanır; her `k_tetik` adayının morph `LEM`'i (NFC) 26 tetik lemmasından biri (`tetikler: true`); üreten lemması (§5; Z-3) gölge 51'de olan hiçbir aday yok, ne pakette ne `gizli/`de (md. 132); sentetik sınama: gölge lemmalı tetiksiz ayet `k_tetik` adayı üretmez (Z-3: aynı ayetteki meşru `uc_k1` adayı korunur; denetim `rapor_sema_115_uyum_v02.md` H-b); sentetik sınama (Z-3): `aralik`'ında (kutbunda) gölge ya da fark lemmalı token geçen bir `uc_k1` adayı ve bir `kalip` adayı korunur (aday sayısı beklenenle birebir), üreten lemması gölge / fark kümesinde olan sentetik aday paketi durdurur; `ondolgu.jsonl`'da `katman` ∉ {`uc_k1`, `k_tetik`} satırı 0; paket denetimi (paket okuyucuya gitmeden önce; md. 131): adayı üreten lemması (şema §5; Z-3) `golge_liste` / `fark_kumesi` kümesinde olan işaret / ön-dolgu satırı 0 (ne `ondolgu.jsonl`'da ne `gizli/ondolgu_gizli.jsonl`'da; md. 132) | denetçi sınıflandıracak |
| `okuma2_sablon.py` | boş kayıt | adres deseni içermez | denetçi sınıflandıracak |
| şema doğrulayıcı | blok sonu denetim | geçersiz örnekleri reddeder; `uc_id` iki yönde; lemma karşılaştırmasında NFC (DNy C-7); her `aday_id` için yanıt (KR5); `govde_modelsiz_sha256` iki okuyucuda aynı (md. 136; md. 140 P-2); aynı (okuyucu, blok) için tekrarlarda `gonderilen_sha256` aynı ve bağlam `birim_no`'suna kayıt 0 (md. 137); S için `sabit_kisim_sha256` üç tekrarda ve modelsiz olarak iki okuyucuda aynı (md. 140 P-2); S blok kayıtlarını değiştirmez (md. 139) | denetçi sınıflandıracak |
| kalıp / uç / 🜂 tetikleyicileri | ön-dolgu adayları (ham morph'tan, DN5) | NFC sentetik test; sûre 37 dışında el örneklemi; çıktıda tür alanı (kalıp / uç / 🜂) ayrı tutulur (gölge karşılaştırmasının tetikli ayet denetimi buna bağlı; denetim `rapor_golge_kart.md` H-4) | denetçi sınıflandıracak |
| konkordans (paket 2) | `uzak_id`'li satırlar, `manifest2.json` | bütün geçişler; NFC; pilot içi geçiş 0; paket 1 kilit SHA'sı ve `uzak_hafiza.jsonl` mührü teslimden önce (DB5) | denetçi sınıflandıracak |
| taban–morph kelime hizası (DB3 §4.10) | ayet başına kelime bölümü eşitliği | sapma listesi 0 ya da kayıtlı | denetçi sınıflandıracak |
| hizalama (H1–H3) + uyum | uyum tablosu | iki taraf NFC; NFD sentetik test (DNy C-7); sentetik veride bilinen κ geri bulunur; donmuş iki kod + aynı SHA şartı; md. 133 sırası (iki okuyucuda n(α) = n(κ); seyrek alanda tek asimetrik eksik birim bandı değiştirmez) ve md. 134 S8 (gözlenmemiş eksik kod k'yı artırmaz; k = 1 kenarı: tek eksik-olmayan değer + oybirliği → `kestirilemedi`, 1.1.6) sentetik sınamaları | denetçi sınıflandıracak |
| örneklem çekici | pilot 20 ayet, kullanıcının 40 tüm metin ayeti (md. 102), B tabakaları, `kacirilan`, altın denetimi, kör çift, tüm metinde R = 3 için ~%10 tohumlu tabakalı alt örneklem (md. 97a) | tohumdan birebir yeniden üretim | denetçi sınıflandıracak |
| `turet_gorunum.py` (yönetici önerisi: ad) | ayet özeti, `cift`, `sira` (i)(ii), K1, `uc_id[]`, `pasaj` | aynı girdiyle aynı SHA | pilottan önce donar (md. 138'de adıyla) |
| uç grafı (Kat 3) | graf + birleştirmeler | düğüm / kenar sayısı kayıtla eşit | pilottan önce donar (md. 138'de adıyla) |
| anlatı ön-dolgusu | 1P / قَالَ / adlı aktör / md. 72 | sentetik test; okuyucuya gitmez | denetçi sınıflandıracak |
| `rasm_ozel` | kod noktası özellikleri | örneklem denetimi (MT2 D) | kilitten sonra yazılır, ilk koşudan önce donar (md. 138'de adıyla) |
| kıraat birleştirme | bayrak, eşleme, `kiraat_kapsam` | `bilinmiyor` ≠ `yok` testi | kilitten sonra yazılır, ilk koşudan önce donar (md. 138'de adıyla) |
| adres birleştirme | `adres`, `tanima_dogru` | eşleme SHA'sı manifestle eşit | kilitten sonra yazılır, ilk koşudan önce donar (md. 138'de adıyla) |
| `meal_hiza` denetimi | kapsam raporu | her token bir parçada ya da `hizasiz` | denetçi sınıflandıracak |
| keşif günlüğü zincir denetçisi | — | kırık zincir 0 | kilitten sonra yazılır, ilk koşudan önce donar (md. 138'de adıyla) |
| `karsilastirma_denetim.py` | — | tetikli her ayette satır (`k_tetik` birleştirme); `okuma_kaydi_sha` kilitli kayıtla eşit, tarih kilitten sonra; ≥ 2 benzemeyen yan; etiket dizgesi; yasak ifade; `tur` / `benzerlik` toplayan betik yok | bütünüyle pilottan önce donar (md. 138; md. 101b) |
| altın küme isabeti | duyarlılık, yanlış alarm | okuma bitmeden koşmaz | yazarı pilot ham çıktısını görmemiş ajan (md. 138); zaman: denetçi sınıflandıracak |
| `anlam_no` raporu | açılış denetimi, sayısı, `tetik_gecerli` tutarlılığı | kural dışı açılış 0 | pilottan önce donar (md. 138'de adıyla) |
| örnek denetimi | kod kitabı + özet örnekleri | örnekler pilot dışı; kural kaynağı iç sürümde %100 (DN4) | denetçi sınıflandıracak |
| yalıtım denemesi | 7 rol (md. 125a), kanarya dizgesi | kanarya hiçbir rolün çıktısında yok; depo ve uzak depo erişimi başarısız (DN5) | denetçi sınıflandıracak |
| sızıntı enjeksiyon testi (`okuma2_girdi.py --enjeksiyon`) | 11 tür, tür başına ≥ 4 (DN5); NFD türü `LEM:` sütunu dışında (DNs B-2) | duyarlılık %100 tür başına; temiz pakette yanlış alarm 0; iki koşu aynı SHA (DN4) | denetçi sınıflandıracak |
| `kural_ozeti_denetim.py` | 37 taraması | `\b37:\d+`, sûre adı varyantları, yalnız 37'de geçen düşük sıklıklı lemmalar, 37'ye özgü özel adlar, 37'nin ≥ 4 sözcük n-gramları; listeler okumadan önce betikle donar; isabet 0 ya da gerekçeli; listeleri denetçi üretir, çıktı okuyuculara verilmez (DN4; DNy (6)-10) | denetçi sınıflandıracak |
| `golge_fark30.py` (md. 131) | `tablolar/okuma2/golge_fark30.json` (d4ec5f29…): gölge karşılaştırmasının ikincil kolu, diff 073dc524… çoğunluk yalnız-ajan (78) − gölge (51) = 30 | sınama 10/10 (30; 48 + 30 = 78; hepsi A1 ve [2, 3]; tetikle kesişim boş; NFC; sıra); girdi SHA'ları tam değerle; iki koşu aynı SHA. **Koştu** (51fa9a3f…; Kur'an ölçümü yok) | koştu (md. 131) |
| `golge_karsilastirma.py` (md. 131) | gölge karşılaştırması G-1…G-10 (+ G-2b: öneri; kullanıcı onayı bekliyor (Q-57)), birincil (51) ve ikincil (30) kol (§6 madde) | **DONMADI; pilot kilidinden sonra bir kez.** Sentetik kayıtla birebir beklenen sayılar; NFC / NFD sentetik test; 5 NFC-dışı envanter anahtarlı lemma (gölge 4 + fark 1) sentetik girdide `lemma` ile eşleşir; kalıp / uç tetikli ama 🜂 tetiksiz sentetik ayet erişilebilir sayılır; `tetik` kategorisi sentetik tutarsızlıkta durur; tetikli ayet kümesi tetikleyici 🜂 çıktısından farklıysa durur; aynı girdiyle iki koşu aynı SHA; G-2b kalırsa (Q-57) `tetik_gecerli` = `anlam dışı` (bütün tetikler), karışık (bir tetik `anlam dışı`, öteki değil) ve `belirsiz` sentetik ayetlerle birebir beklenen sayılar (paket denetimi bu satırda değil: `okuma2_girdi.py` satırı) | şemayla birlikte donar, pilot kilidinden sonra bir kez koşar (md. 131) |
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

**1.0 → 1.1** (2026-12-09, Mercek Oturum 26; kayıt işi, yeni uzman turu yok; kaynak `KARARLAR_okuma_sonu.md` md. 92–105, kuyruk Q-1…Q-35):
1. Durum satırı 1.1; "Taslak karar içermez" cümlesi kalktı; bağlayıcı maddeler md. 83–89, 92–105.
2. Kuyrukta açık bırakılan yerler kullanıcı seçimine göre kesinleşti, seçilmeyen seçenekler "seçilmedi" notuyla: §0 Q-30 (md. 97b); §2 Q-15, Q-16 (md. 95); §3 Q-1 (md. 94a), Q-2 (md. 94b), Q-3 (md. 93b), Q-9 (md. 94c), Q-10 (md. 98a), Q-12 (md. 98b), Q-13 (md. 99a), Q-20 (md. 100a), Q-21 (md. 100b), Q-23 (md. 101a), Q-28 (md. 99b), kıraat tablosu (md. 92b); §4 Q-22 (md. 101b), Q-25 (md. 101c), Q-33 (md. 103b), Q-19 (md. 96c), 9 tartışmalı i'râb vakası (md. 104b–c, 105); §5 Q-3 / md. 85e daraltması (md. 93b), Q-4 (md. 93a), Q-5 (md. 93c), Q-6 (md. 92a), Q-9 (md. 94c), Q-17 (md. 97c), Q-18 (md. 96a), Q-29 (md. 96b), Q-31 atfı (md. 97a), Q-32 (md. 103a), çatışma maddesinde Q-12 (md. 98b; 1.1.1 Ö-10 eki); §6 Q-7, Q-11, Q-24 (md. 102), Q-8 (md. 100c), Q-14 (md. 99c), Q-19 (md. 96c), Q-22 (md. 101b), Q-26 (md. 98c); §7 Q-3 (md. 93b).
3. Q-27 açık kaldı: §4, §5'teki ilgili yerler "Q-27 bekliyor (Q-26 koşusu sonrası)" diye işaretlendi (md. 98c).
4. §11 güncel duruma getirildi (md. 104a anahtar tabanı + T25-1; md. 101c; md. 98c; md. 96b; md. 103a–b); kayıt notu md. 93b ve md. 104b–c / 105 ile güncellendi.
5. Yeni §12: işleme belirsizlikleri.

**1.1 → 1.1.1** (2026-12-09, Mercek Oturum 26; denetim `notlar/denetim_okuma_sonu/rapor_okuma2_taslak11.md`, hüküm KALIR (dar); yeni kullanıcı kararı yok):
1. Z-1: §5 C-4'teki "eksik değer tanımları özete md. 103b'ye göre girer" cümlesi §12-3'e bağlandı (kararda olmayan atıf kalktı).
2. Z-2: §11 kayıt notu depo durumuna göre: eklendi, 276 → 281 kayıt (md. 105; `_meta.ek_md105`). 1.1 satırı madde 4'teki "kayıt notu güncellendi" ifadesi bu düzeltmeyle birlikte okunur (Ö-10).
3. Z-3: md. 97a (Q-31, MQ31 olduğu gibi) işlendi: §2 çağrı başına kayıt alanları; §4 kör okuyucu tekrarları (K, U, Δ, birincil / ikincil U, "kararsız" bayrağı); §6 R = 3, tekrarlar ayrı okuyucu değil; §8 örneklem çekici ~%10 alt örneklem. §12-4 kapandı.
4. Z-4: §11 Kalan zincirine Q-12 tetik listesinin dondurulması (Seviye 3, md. 98b) eklendi: Q-26 koşusu → Q-12 dondurma → Q-27.
5. Ö-1: §2 "üç sütunla" (`yontem_sinif`, `icerik_sinif`, `deger_sinif`) + her alanda `tasinabilirlik` (md. 95); §12-2 kapandı.
6. Ö-2: §12-1 güncellendi (rol sayısı 7; kullanıcıya bilgi / teyit); §8 yalıtım denemesindeki "8 rol" işaretlendi, sayı değiştirilmedi.
7. Ö-3: eksik değer tanımları (DLKO İÇ EK B) kaynak etiketiyle §4'e; §12-3 "Seviye 2 teyit bekliyor" notuyla kaldı.
8. Ö-4: §12-5'e Q-27 bağı notu.
9. Ö-5: §3 `kiraat_bayrak.json` "açıldı"; md. 92b tartışmalı etiket eşlemesi §12-6'ya.
10. Ö-6: §4 hakem şartı (2) `hakem_kor: hayir` (md. 96c).
11. Ö-7: §8 örneklem çekicine kullanıcının 40 tüm metin ayeti (md. 102) ve ~%10 alt örneklem (md. 97a).
12. Ö-8: §11 altın küme maddesine en-Neşr kıraat notu doğrulamasının sırası soru olarak eklendi (md. 105b–c).
13. Ö-9: §0 "dış sözlük / tefsir ikincildir" cümlesi md. 97b kalıp araçlarına bağlandı.
14. Ö-10: 1.1 satırına Q-12 (md. 98b) atfı; Z-1 / Z-3 / Z-4 bu satırda.

- **1.1.2 (2026-12-09, Mercek Oturum 26):** md. 125a — kör rol sayısı 7 (§5 Y-3 iki yer, §8 yalıtım denemesi; gölge hakem izin listesi satırı Y-3'ten çıktı), §12-1 kapandı; md. 125b — §11 altın küme maddesindeki sıra sorusu karara bağlandı.
- **1.1.3 (2026-12-11, Mercek Oturum 25 gece):** md. 131 (kullanıcı: "(c) 51 + fark kümesi 30") — §6'ya gölge karşılaştırması maddesi (`kacirilan` duyarlılığından sonra; diff sonrası tasarım; betimsel; 51 birincil + fark kümesi 30 ikincil; metin `notlar/okuma2/GOLGE_KARSILASTIRMA_TASLAK.md` sürüm 2 §8 ile bayt bayt aynı; işlemsel kaynak taslak dosyası şemayla birlikte SHA ile donar); §8'e `golge_fark30.py` (koştu) ve `golge_karsilastirma.py` (DONMADI, pilot kilidinden sonra bir kez) satırları; durum satırı 1.1.3. Denetim `rapor_golge_kart.md` Ek 2 maddeleri madde metninde (eşleme `notlar/okuma2/GOLGE_md131_DEGISIKLIK.md`).
- **1.1.4 (2026-12-11, Mercek Oturum 25 gece):** (i) md. 131 işleniş teyidi (`rapor_golge_kart.md` "Ek — md. 131 işleniş teyidi", KALIR): K-1 paket denetimi cümlesi §8'de `golge_karsilastirma.py` satırından `okuma2_girdi.py` satırına (paket okuyucuya gitmeden önce); K-2a G-2b her geçtiği yerde "öneri; kullanıcı onayı bekliyor (Q-57)", §6 madde başlığında md. 131 seçimi G-2b'yi kapsamaz; K-2b / K-2c kuyrukta Q-57 (Seviye 3; (b) seçilirse silinecek yerlerin tam listesi orada); H-1 bağlayıcı maddeler md. 125–128, 130–132; H-3 §12-7; H-4 tetikleyici satırında tür alanı; G-2b sentetik ölçütü §8. §6 madde metni taslak sürüm 2.1 §8 ile bayt bayt aynı. (ii) md. 132 (kullanıcı: "(a1) Karşıtlık + gök/yer"): durum satırı; §3 `ifade` adayı gizli (yönetici önerisi; dondurma kartında teyit); §4 ön-dolgulu alanlar; §5 K-1 8 dosya, `ondolgu.jsonl` tablo satırı, satır şeması maddesi, çatışma maddesi, ön-dolgu görünürlüğü; §8 `okuma2_girdi.py` denetimi (26'dan aday; gölge 51 yok, paket ve `gizli/`). 1.1 satırı madde 3 ve 0.4 / 1.0 satırlarındaki Q-27 ifadeleri tarihî kayıttır, değiştirilmedi. Eşleme `notlar/okuma2/SEMA_114_DEGISIKLIK.md`.
- **1.1.5 (2026-12-11, Mercek Oturum 25 gece):** (i) denetim `notlar/denetim_okuma_sonu/rapor_sema_114.md` (KALIR dar): Z-1 §12-8 (`vakif` okuyucu alanı) ve §12-9 (`kodkitabi.md` tetik listesi),
  §5 `vakif` cümlesi ve §4 (H-8) §12-8'e bağlı; Z-2 `SEMA_114_DEGISIKLIK.md` eşleme tablosu düzeltildi (eski sat. 397 = 1.1.2'de §11-4; §11-4 notu md. 132'ye uygun); Z-3 "üreten lemma"
  tanımı (§5 tablonun altında) ve onu kullanan dört yer (§5 tablo, §6 Körlük, §8 `okuma2_girdi.py` + sentetik vaka, gölge taslağı §6-1 / §8); Z-4 kuyruk Q-57'ye (c) ertele ve bedeli;
  H-1 §3 `ifade` "okuyucu onaylar" işaretlendi; H-2 `ifade` etiketi (§5 tablo, §8); H-3 "md. 131; md. 132"; H-4 Q-57 "kayıt olarak kalır" satırı; H-5 §12 başlığı; H-6 / H-7 gölge
  taslağı (sürüm 2.2); H-9 §5 "Seçilmedi" satırına DNs (2) atfı. §6 madde metni taslak sürüm 2.2 §8 ile bayt bayt aynı. (ii) md. 133 (Q-49, kullanıcı: "(c) Boş birim ölçüyü
  değiştirmez") ve md. 134 (Q-48, kullanıcı: "(a′) Bugünkü gibi, S8 sabit") §4'e; §8 uyum satırına sentetik sınamalar; §11-9 durum (`uyum.py` v0.2). 1.1.4 satırı tarihî kayıttır,
  değiştirilmedi. Eşleme `notlar/okuma2/SEMA_115_UYUM_v02_DEGISIKLIK.md`.
- **1.1.6 (2026-12-11, Mercek Oturum 25 gece; Seviye 1 belge düzeltmesi):** md. 128 (Q-45–Q-47) §4'e işlendi, eşleme denetim `rapor_sema_115_uyum_v02.md` §5: durum satırı ve
  kullanıcı kararları listesine md. 128; ölçek tablosunda seyrek tanımı + PABAK birincil (md. 128a); bant satırında `sinirli` / `guvenilmez` ve bant boşluğu (md. 128b); §4 "Uç"
  maddesinde md. 128 Gereği ("ayet içi" → "sûre içi, pencereli"; md. 128c); kararlılık bantlarına md. 101b, 128b atfı; kod değişmedi (`uyum.py` v0.2 sat. 540–545, 351–360,
  629–641 zaten böyle). Hafif bulgular: H-b §8 `okuma2_girdi.py` (`k_tetik` adayı); H-c §4 Uç (H1 koşullu alanlar md. 133 sırasında); H-d §4 md. 134 bloğu k = 1 kenarı +
  `uyum_sinama.py` 44/44; H-e §4 seyrek tanımının kodda okunuşu (bilgi); H-f §4 md. 134 bloğu "(denetim B-9)"; H-g §12-9 tek ölçüt; H-a eşleme dosyası
  `SEMA_115_UYUM_v02_DEGISIKLIK.md`. §6 madde bloğu değişmedi (gölge taslağı §8 ile bayt eşit). 1.1.5 satırı tarihî kayıttır, değiştirilmedi.
  Eşleme `notlar/okuma2/SEMA_116_DEGISIKLIK.md`.
- **1.1.7 (2026-12-11, Mercek Oturum 28; kayıt işi, kararlar kullanıcının):** md. 135 (Q-50, kullanıcı: "(c) Hazır numaralı liste"): §1 k = morph numarası, `metin.jsonl` numaralı
  kelime dizisi; §3 Dil; §5 izin listesi (`metin.jsonl`, `manifest.json` satırları), yasak desen taraması, sızıntı enjeksiyonu; §8 `okuma2_girdi.py`; §11-8 "kuyruk Q-50" → Q-51.
  md. 136 (K-A2a, "(b) Farklı model"): §2 `govde_modelsiz_sha256` + okuyucular arası gövde; §4 U / okuyucu başına rapor; §6 model ataması (B DOĞRULANMADI), ≈ 122 çağrı; §8 doğrulayıcı;
  §11-1. md. 137 (K-A2b, "(ii) Blok + önceki 3 ayet"): §2 sat. 42 cümlesi "aynı (okuyucu, blok) için tekrarlarda" + blok çağrısı maddesi; §8 doğrulayıcı ve girdi betiği.
  md. 138 (K-A3, "(e) Ölçüme dokunan önce"): §8 başlığı, zaman kuralı, "zaman" sütunu (adıyla geçenler + "denetçi sınıflandıracak" yer tutucusu), matematikçi sınıflandırma önerisi
  (denetçi teyidi bekliyor); §11-9. md. 139 (K-A2c, "(a) Ayrı son çağrı"): §2 S maddesi; §3 `anlam_no`, `pasaj_siniri`, Kat 3; §4 S betimleme; §5 Y-3 ve konkordans sırası.
  md. 140 (P-A2, "Hepsi (a)"): §2 P-2, P-5, SHA tablosu; §4 P-1 zincir kararlılığı; §6 P-3, P-4; §8 doğrulayıcı. §12-10…§12-15 yeni. 1.1.6 satırı tarihî kayıttır, değiştirilmedi.
  Eşleme `notlar/okuma2/SEMA_117_DEGISIKLIK.md`.
- **1.1.7a (2026-12-11, Mercek Oturum 28; denetim `notlar/denetim_okuma_sonu/rapor_sema_117.md`: (A) 1.1.6 GEÇER, (B) 1.1.7 KALIR dar; sürüm 1.1.7 kalır):** Z-1 §12-16 (S girdisinin
  körlük zinciri; açık madde, karar yok) + §2 S maddesi ve §5 Y-3'te atıf; Ö-B1 §6 doğrulama komutu notu (`--dogrulama-maks 16000 --cikti …`, iki model ayrı; `kor_api.py` 763eb518…);
  Ö-B3 §2 SHA tablosu cümlesine kaynak etiketi; Ö-B8 §12-14'e varsayılan okuma (karar değil); §11-9'a denetçi sınıflandırma önerisinin yeri. Ö-B5 / Ö-B6 uygulanmadı (karar bekliyor).
  Ö-B7 `PILOT_KRITIK_YOL.md` §3'te. Eşleme `SEMA_117_DEGISIKLIK.md` "1.1.7a" bölümü.

## 10. Tur 4, tur 5 ve son kontrol sonucu
0.2 §10 maddeleri 0.3'te, DNy'nin karar beklemeyen 1–10 maddesi 0.4'te, DNs'nin karar beklemeyen 1–8 maddesi 1.0'da kapandı. DNs (5)-9 (anahtar tabanı, kozmolog yanıtı) §11'de.

## 11. Dondurmadan önce kalan
**Kapandı:** anahtar tabanının yenilenmesi (1.0 madde 2; DNy; DNs) — Q-34'te kullanıcı: "(a) Aday taban aynen"; kapsam eki: "(a) 258 ile değiştir" → taban 70 → 258,
`ciktilar/anahtar_denetim_raporu_tohum0.txt` (md. 104a); ayrıca sayı satırı yenilemesi temsilci onayı T25-1 (`notlar/temsilci_onaylari.md`).

**Kalan (sırayla):**
1. API ortamı (md. 96b): kör koşular `betikler/kor/kor_api.py` ile, kullanıcı kendi bilgisayarında, kendi anahtarıyla koşar; her koşudan önce ortam doğrulama + kanarya; `gonderilen_sha256` kayıtta.
   **1.1.7:** okuyucu B modeli (`claude-fable-5-2`) doğrulanmadı; ortam doğrulaması (4 çağrı, Kur'an metni yok) bekliyor; başarısız olursa K-A2a kullanıcıya döner (md. 136).
2. Q-26 koşusu (md. 98c): 37'yi görmemiş, yalıtılmış belleksiz ajan 🜂 tetik listesini sınıf ölçütü + sıklıksız lemma listesinden yeniden kurar, diff raporlanır (1. maddenin ortamında).
3. Q-12 🜂 tetik listesinin dondurulması — Seviye 3, kullanıcının açık sözüyle (md. 98b: "dondurma ayrıca Seviye 3"); Q-26 diff'i kullanıcıya gösterilerek (kuyruk sabah sırası: "Q-26 koşusu (37'yi görmemiş ajan) yapılır ve Q-12 listesi donar → Q-27 sorulur").
4. Q-27 kararı (Seviye 3): Q-26 koşu sonucundan ve Q-12 listesi donduktan sonra sorulur (md. 98c; DNs B-4); 8. paket dosyası ve `ondolgu.jsonl` şeması buna bağlı (§5).
   **Kapandı (md. 132, kullanıcı: "(a1) Karşıtlık + gök/yer"; 1.1.4).** Dondurma kartında teyit: `ifade` adayının gizli tarafta olması (yönetici önerisi) ve G-2b (Q-57).
   (md. 132 "Gereği"ndeki "sat. 397" 1.1.2'ye göre bu maddedir; 1.1.5'te teyit edildi, denetim Z-2.)
5. Altın küme (md. 101c): kör yeniden tahlil (60 `kesin` + 60 `dogru`, tohum `[2026, 12, 8, 3, 1]`, 1. maddenin ortamında); hata çıkarsa Seviye 3 `morph_duzeltme`; altın küme sürümü (SHA) md. 104b–c / 105 düzeltmelerinden sonra (281 kayıtlık durumdan), okumadan önce donar.
   **Sıra (md. 125b, kullanıcı: "(a)"):** altın küme şimdi Hafs i'râbıyla donar; md. 105b–c kıraat notları en-Neşr gelince ayrı katmanda doğrulanır, altın değerleri değiştirmez. Seçilmedi: (b) en-Neşr'i bekle, (c) 4 teyit kaydını çıkar.
6. Kural özeti — dilbilimci yazar; son sürüm Q kararlarından sonra (DN4 §10-7; DB4 §2); md. 103a (Q-32: tek örnek 72:1, md. 55q / 55h çıkar) ve md. 103b (Q-33 eksik değer kuralları) ile; denetçi `kural_ozeti_denetim.py` + kör "hangi sûre?" sınaması.
7. Okuyucu rol kartı (yeni üye; md. 96a).
8. Kozmolog yanıtı — KR4'ün "K2 alt değeri, `dis_arac` etiketli konum sınıfı" önerisine (DNy (6)-11).
   **Durum (Mercek Oturum 27):** kozmolog yanıtı geldi (KZ6, `notlar/ekip_masasi/okuma2_tur6/kozmolog.md`; denetim `rapor_oturum27_tur6.md` §3 GEÇER); zaman / mekân ayrımı cümlesi Seviye 2'de bekliyor (kuyruk Q-51; 1.1.6'ya kadar burada "Q-50" yazıyordu, md. 135 Gereği uyarınca düzeltildi). Kapanmadı.
9. §8'deki betiklerin yazılması ve denetim ölçütlerinden geçmesi; `konkordans_disi` üst sınırı (matematikçi, DB5 §2).
   **Durum (Mercek Oturum 27):** ilk iki betik yazıldı, DONMAMIŞ taslak: `betikler/okuma2/taban_morph_hiza.py` (3 sapma sınıflı, GEÇER) ve `betikler/okuma2/uyum.py` v0.1.1 + `uyum_sinama.py` (35/35, v0.1 KALIR → v0.1.1 GEÇER); açık tanım soruları kuyruk Q-45…Q-49.
   **Durum (Mercek Oturum 25 gece, 1.1.5):** Q-45–Q-47 md. 128, Q-48 md. 134, Q-49 md. 133 ile kapandı; `uyum.py` v0.2 (md. 133 sırası, md. 134 S8, tohum akışı belgesi B-10) + `uyum_sinama.py` 43/43, DONMAMIŞ taslak; denetim bekliyor.
   **Durum (1.1.6):** denetim `rapor_sema_115_uyum_v02.md` KALIR (dar); Z-1 / Z-2 9145c1ab'de kapandı; md. 128 §4'e işlendi (kod değişmedi); `uyum_sinama.py` 44/44 (k = 1 kenarı, H-d).
   `uyum.py` v0.2 değişmedi, DONMAMIŞ taslak; fark teyidi bekliyor.
   **Durum (1.1.7):** betiklerin zamanı md. 138 kuralına bağlandı (§8 "zaman" sütunu); sınıflandırmanın denetçi teyidi bekliyor (§12-13). Denetçi sınıflandırma önerisi `notlar/denetim_okuma_sonu/rapor_sema_117.md` (B.5; Ö-B5 / Ö-B6) — uygulanmadı, kullanıcı / temsilci kararına bağlı.
10. §12 belirsizliklerinin yöneticiye / kullanıcıya götürülmesi.
11. Dondurma — Seviye 3, kullanıcının açık sözüyle.
(Sıra: 1 → 2 → 3 → 4 zinciri DNs B-4, md. 98b–c ve kuyruk sabah sırasından; öteki maddelerin sırası yönetici önerisidir.)

**Kayıt notu (md. 89a):** 246 `kesin` i'râb düzeltmesi uygulandı: `tablolar/morph_duzeltme.json` 30 → **276 kayıt** (commit 188b854; denetim `rapor_md89a.md` GEÇER; main'e 0e83684).
DNs A-1 "30 kayıt, uygulama bekliyor" diyordu; bu, uygulamadan önceki duruma bakıyor. Sonuç: düzeltilmiş katman artık altın küme cevaplarını içerir. Q-3'te (a) ham morph
seçildi (md. 93b): 246 düzeltme okuyucuya açılmaz, i'râb taraması gizli altın kümedir. Q-25'teki "hata çıkarsa altın düzeltilir" adımı Seviye 3 `morph_duzeltme`
değişikliğidir (DNs (3); md. 101c). md. 104b–c ve 105a–b ile 5 kayıt eklendi: 276 → 281 (md. 105; `_meta.ek_md105`; betik `betikler/onarim_md105/irab_tartismali_uygula.py`; önceki 276 kayıt değişmedi; 4 teyit `_meta.teyit_md105`'te, düzeltme kaydı değil).

## 12. İşleme belirsizlikleri (1.1; 1.1.1, 1.1.4, 1.1.5, 1.1.6, 1.1.7 ve 1.1.7a'da güncellendi)
1. **Gölge hakem rolü (§5 Y-3, §8 yalıtım denemesi) — kapandı (1.1.2, md. 125a: kullanıcı "(a)").** Rol sayısı 7 (gölge hakem seçilmedi, md. 96c); kullanıcıya bilgi / teyit. md. 96a'daki "8" kartın o anki sayımıydı
   (kuyruk Q-18 (a) listesi gölge hakemi sayar); kalan kör roller: okuyucu A, okuyucu B, meal yargıcı, "hangi sûre?", Q-25, Q-26, `kacirilan` (denetim Ö-2). Metindeki "8 rol"
   sayıları 1.1.2'de 7 olarak düzeltildi (§5 Y-3, §8).
2. **T / E / K sütunları (§2) — kapandı (1.1.1, Ö-1).** md. 95 + kuyruk Q-16 (KD4 §10-4): üç sütun = `yontem_sinif` + `icerik_sinif` + `deger_sinif`; `tasinabilirlik`
   her alan girişinde ayrı. §2 "üç sütunla" olarak düzeltildi.
3. **Eksik değer tanımlarının metni (§4, §5 C-4).** Tanımlar (DLKO İÇ EK B) seçilen (a)'nın içeriği olarak kaynak etiketiyle §4'e işlendi (1.1.1, Ö-3). Kural özetine bu
   metinle girmesi **Seviye 2 teyit bekliyor** (kural özeti son sürümü sunulurken).
4. **Q-31 tekrar sayısının yeri — kapandı (1.1.1, Z-3).** md. 97a "matematikçi önerisi olduğu gibi" der; MQ31 yeri kendisi verir. §2, §4, §6, §8'e işlendi.
5. **md. 97b'nin şema alanları (§0).** Karar `okuyucu_onayi` ayrı alanını ve "yalnız araç kaynaklı" tabakasını getirir; §3'te kavram / uç kayıtlarında `uretim`
   {`kural_onay`, `el_ek`} ve `aday_yanit[]` (Q-27 / md. 132) zaten vardır. İki okuma: (i) `okuyucu_onayi` yeni bir alandır; (ii) `uretim: kural_onay` / `aday_yanit`
   ile aynı bilgidir, ad tekleştirilir. Neden: kararda alanın şemadaki yeri yok. §3 alan listeleri değiştirilmedi.
   **Not (1.1.1, denetim Ö-4):** alanın varlığı kullanıcının seçtiği metinde adıyla geçer; varsayılan (i). Tekleştirme ancak bir uzman önerirse Seviye 2 soru olur.
   **Q-27 bağı:** Q-27 (a1)'de kalıp ön-dolgusu `gizli/`de, (b)'de bütün ön-dolgular gizlidir; o durumda okuyucu nahiv / belâgat kalıp adaylarını görmez ve md. 97b'nin
   "onaylanan aday" tabakası ancak okumadan sonra gizli adaylarla eşlenerek kurulabilir. Bu bağ Q-27 kartına yazılmalı; Q-27 sorulurken kullanıcı bunu görmelidir.
   **1.1.4:** bağ kartta yazılıydı (`rapor_q27_kart.md` Ek 1, bağ 3); kullanıcı (a1)'i seçti (md. 132): kalıp tarafında "onaylanan aday" tabakası okuma sonrası eşlemeyle
   kurulur (bağımsız rastlaşma, onay değil). (i) / (ii) okuma sorusu açık kalır. `ifade` adayı gizli olursa (yönetici önerisi) aynı durum `ifade` için de geçerlidir.
6. **md. 92c (K-U3 13 ayet), md. 103c (Q-35), md. 104b–c / 105 (i'râb vakaları)** bu taslağın şema alanlarını değiştirmiyor; yalnız §4 altın küme ve §11 kayıt notunda atıf var.
   **md. 92b (1.1.1, Ö-5):** md. 92b "tartışmalı etiketler şema kararına kadar iki okuyucunun etiketiyle birlikte" ve `dogrulama: sayfada_dogrulandi` der; §3'teki
   `kiraat_bayrak` değer kümesinde ({`bilinmiyor`, `yok`, `var`, `belirsiz`}) tartışmalı etiketin hangi değere eşlendiği yazılı değil. Eşleme belirlenmedi.
7. **`tetik_gecerli` tetik başına mı, ayet başına mı + `belirsiz` sayımı (1.1.4; denetim `rapor_golge_kart.md` Ek H-3).** §3 `tetik_gecerli` değer kümesini
   ({kozmik, kozmik-mecaz, anlam dışı, belirsiz}) verir, kardinalitesini vermez. Etkilediği yerler: §4 PABAK'ın birimi; `anlam_no` tutarlılık raporu; G-2b (Q-57; "ayetteki bütün
   🜂 tetikleri … `anlam dışı`" tetik başına kaydı varsayar); `belirsiz` değerinin G-2b'de `anlam dışı` sayılıp sayılmadığı. Varsayılan yazılmadı; şema dondurulurken kesinleşir
   (O-1'deki K-kaydı kardinalitesiyle birlikte).
8. **`vakif` adayının okuyucu alanı (1.1.5; denetim `rapor_sema_114.md` Z-1, `rapor_q27_kart.md` B-5 (ii)) — açık; dondurmadan önce kapanır.** `vakif` `gizli/ondolgu_gizli.jsonl`'da
   bir aday satırıdır (md. 132), ama okuyucu kaydında bağlanacağı alan tanımlı değil (vakıf işaretleri Q-5 (a) gereği `metin.jsonl`'da görünür; §3 katmanlarında vakıf alanı yok).
   Alan tanımlanmadan §4'teki kural ↔ okuyucu taban κ'sı `vakif` için hesaplanamaz (§4, §5). Yol: alan tanımı (Seviye 2, kod kitabı kartı) ya da `vakif`'ın gizli kümeden
   çıkarılması (md. 132'yi değiştirir → Seviye 3). Varsayılan yazılmadı.
9. **`kodkitabi.md`'de 🜂 tetik listesi (1.1.5; denetim `rapor_sema_114.md` Z-1, `rapor_q27_kart.md` §2) — açık; dondurmadan önce kapanır.** `k_tetik` adayları pakette açıktır
   (md. 132) ve lemma `morph_opak.tsv`'den okunur; kod kitabının 🜂 tetik listesini içerip içermediği şemada yazılı değil. İçerirse kod kitabındaki 🜂 tetik listesi = 26 lemma (donmuş
   `tablolar/okuma2/k_tetik_listesi.json` 9bc96018… `tetikler: true` satırları; md. 130); içermezse `ondolgu.jsonl` tek kaynak olur.
   Denetim ölçütü önerisi (matematikçi önerisi; tek ifade, 1.1.6, denetim `rapor_sema_115_uyum_v02.md` H-g): (i) kod kitabında 🜂 tetik listesi varsa küme eşitliği: liste = 26
   (NFC; eksik de fazla da yok); (ii) iki durumda da kod kitabının tümünde (tetik listesi, alan tanımları, pilot dışı örnekler) lemma olarak geçen dizgelerin gölge 51 ve fark 30
   kümeleriyle kesişimi boş (NFC; md. 130, 131). 1.1.5'teki "lemma kümesi ⊆ 26" ifadesi kalktı: kod kitabının öteki lemmaları (ör. pilot dışı örneklerde) bu şartı bozardı.
   Ölçüt §8 örnek denetimi satırına girer. Karar Seviye 2.
10. **Numaralı kelime dizisi alanının adı, biçimi ve enjeksiyon türü (1.1.7; md. 135).** Karar alanı ve içeriğini verir, adını ve biçimini vermez (kart: "dizinin biçimi girdi
   betiği yazılırken sabitlenir"). Biçim, `metin.jsonl`'ın `\d+:\d+` yasak deseniyle çakışmamalı (numara + ayraç + numara görünümü yanlış alarm verir; bkz. `birim_no` rakamla
   bittiğinde yanlış alarm, `YAPILACAKLAR.md`, Seviye 1 betik ayrıntısı). md. 135 "sızıntı enjeksiyon testine girer" der; bunun yeni bir enjeksiyon **türü** mü (11 → 12 tür; Q-54'ün
   12. türüyle sayı çakışır) yoksa mevcut türlerin **hedef alanına** eklenmesi mi olduğu yazılı değil. 1.1.7 ikinci okumayı yazdı (alan, enjeksiyon yerlerine girer; tür sayısı değişmedi).
   Ayrıca manifestteki "bilinen farklar (MT6 §5)" içeriği (dabt kod noktaları, iki parçalı tek yer, 12:39 / 12:41 diş farkı) ve opak yazımın biçimi girdi betiğinde sabitlenir.
11. **Δ ≈ 0 adlandırması farklı modelde (1.1.7; md. 136).** §4'teki "Δ ≈ 0 ise sonuç 'model içi tekrar uyumu' adını alır" cümlesi md. 97a'dan (aynı model varsayımıyla) gelir.
   md. 136 ile A ve B farklı modeldir; Δ ≈ 0 farklı modellerde de bu adı mı alır, yoksa başka bir ad mı gerekir, kararda yazılı değil. Cümle değiştirilmedi; md. 136'nın
   cümlesi yanına eklendi. Ayrıca `model` / `model_surum` (§2) alanının B için hangi değerle dolacağı doğrulamadan sonra bilinir.
12. **Bağlam ayetine işaret eden aralıklar (1.1.7; md. 137).** "Bağlam `birim_no`'suna kayıt 0" birim satırı için açıktır. Blok ayetindeki bir kaydın bağlam ayetine
   **işaret etmesi** (ör. uç `kutup_a` aralığı bağlam ayetinde, çünkü uç ikinci kutbun ayetinde yazılır, md. 98a; `gonderge` hedefi bağlam ayetinde) "kayıt" sayılır mı, yazılı değil.
   Sayılırsa kartın gerekçesi (geriye bakış, kart Ek 2 seçenek (ii)) boşa düşer; sayılmazsa doğrulayıcı "satır" ile "başvuru"yu ayırmalıdır. Varsayılan yazılmadı.
13. **§8 "zaman" sınıflandırması (1.1.7; md. 138).** md. 138 "sınıflandırmayı denetçi yapar" der. "A grubu" şemada tanımlı değil, plan belgesindedir (`PILOT_KRITIK_YOL.md` §2);
   §8'de adıyla geçmeyen satırlar (ör. `okuma2_sablon.py`, şema doğrulayıcı, tetikleyiciler, hizalama + uyum, örneklem çekici, anlatı ön-dolgusu, `meal_hiza`, örnek denetimi,
   yalıtım denemesi, enjeksiyon testi, `kural_ozeti_denetim.py`) "denetçi sınıflandıracak" olarak bırakıldı. Örneklem çekici satırı birden çok zamana bölünür (pilot kısmı,
   tüm metin kısmı, `kacirilan` / Q-25 kısmı K-A12'ye bağlı). Altın küme isabetinde "görmemiş ajan" şartının nasıl teyit edileceği (beyan mı, yalıtım mı) yazılı değil.
   Merkez hesaplama betiği §8 tablosunda satır olarak yok (yalnız §6a listesi var).
14. **S çağrısında `gonderilen_sha256` (1.1.7; md. 139, 140).** md. 137'nin "aynı (okuyucu, blok) için tekrarlarda `gonderilen_sha256` aynı" kuralı blok çağrısı içindir;
   S'nin girdisi o tekrarın kendi kayıtlarını taşıdığından tekrarlar arasında gönderilen metin farklıdır (kart Ek 4, bilinmesi gereken 2); md. 140 P-2 bunun yerine `sabit_kisim_sha256`
   koyar. "Gereken alanlar"ın listesi (S girdisine hangi blok kayıt alanlarının girdiği) yazılı değil; sûre sonu talimatıyla sabitlenir. `uzak_hafiza.jsonl`'ın (okuyucu, tekrar)
   başına mı (6 dosya) yoksa okuyucu başına mı mühürlendiği ve paket 2'nin hangi tekrardan sonra verildiği yazılı değil (md. 94c'deki sıra tek okuma varsayar).
   **Varsayılan okuma (karar değil; denetim `rapor_sema_117.md` Ö-B8):** S (okuyucu, tekrar) başına olduğundan ve `uzak_hafiza` S'de üretildiğinden `uzak_hafiza.jsonl` (okuyucu, tekrar)
   başına mühürlenir (6 dosya). Paket 2'nin hangi tekrardan sonra verildiği açık kalır.
15. **P-4 eşiğinde düşünme payı (1.1.7; md. 140).** "Kestirim + Q-26 düşünme payı 16000'in %70'ini (11 200) aşarsa" der; Q-26'da pay %42–54 aralığındaydı. Hesapta aralığın
   hangi ucu (ya da ortası) kullanılacağı ve payın çıktıya oranının nasıl kestirime ekleneceği yazılı değil. Varsayılan yazılmadı.
16. **S girdisinin körlük zinciri (1.1.7a; md. 139; denetim `rapor_sema_117.md` Z-1) — açık; karar yazılmadı.** md. 139 okuyucuya yeni bir girdi açar: sûre sonu talimatı + o tekrarın
   kendi kilitli blok kayıtlarından aktarılan alanlar. Sorular: (i) bu girdi (talimat dosyası + aktarılan alanlar) §5 izin listesinden, yasak desen taramasından ve sızıntı enjeksiyon
   testinden geçer mi (izin listesinde S talimatı ayrı dosya olarak yok; denetim Ö-B2); (ii) betiğin yazdığı ya da sonradan doldurulan alanlar (`adres`, `tanima_dogru`, `pasaj`,
   `turet_gorunum.py` çıktıları: ayet özeti, `cift`, `sira`, K1, `uc_id[]`) S girdisinden çıkar mı; (iii) kilit → S → mekanik B betikleri sırası nasıl olur (md. 138'e göre adres
   birleştirme kilitten sonra koşar; S'den önce koşar ve S kayıttan alan çekerse `s:a` okuyucuya gider — md. 93a ve §1 "okuyucunun gördüğü hiçbir alan `s:a` taşımaz" kuralının
   ihlali). Varsayılan yazılmadı; §12-14 ("gereken alanlar") ile birlikte kapanır.
