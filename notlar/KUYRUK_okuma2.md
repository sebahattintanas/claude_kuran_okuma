# Karar kuyruğu — Okuma 2 (taslak 1.0 ile eş)

Bu dosyaya "gece" oturumu (Evre 1 şema turu) karar adaylarını yazar; **kararlar yalnız sabah oturumunda sorulur** (kullanıcı, 2026-12-08: "sabah kararları hep o oturum ve demında olmalı").
Sabah kuralı (md. 85h): sabah en çok 3 kart ya da 1 toplu Seviye 2 paketi; meal / kök / tanım farkları tek tek. Her kartta örnek ayet (Arapça + Türkçe; sûre 37 dışı), (a)/(b)/(c), eğilim, "Sade:" satırı (md. 85m).
Sorulan madde burada `KARAR: md. N` diye işaretlenir (sabah oturumu işaretler). Kaynak: `notlar/ONKAYIT_okuma2_sema_taslak.md` (1.0), tur 2–5 kartları, denetçi yeniden denetimi (DNy = `okuma2_tur4/denetci_yeniden.md`) ve son kontrolü (DNs = `okuma2_tur5/denetci_son.md`).
**Seçenek metinleri kartlardan aynen** (kısaltılmış, anlam değişmeden) alındı; her seçeneğin yanında köşeli parantezde kaynak var (DN3 C-1 düzeltmesi).
Kısaltmalar: DB dilbilimci, KR kriptolog, MA matematikçi, KZ kozmolog, MT metin tarihçi, KD korpus dilbilimci, DN denetçi; rakam tur (`notlar/ekip_masasi/okuma2_tur{2,3,4,5}/`).
Kartta olmayan seçenek ya da sıra "(yönetici önerisi)" etiketlidir. Örnek ayetlerdeki Türkçe karşılık kartta yoksa yönetici yazdı (ilk okuma kaydı değildir).

> **UYARI (yönetici, 2026-12-08; güncellendi 1.0; güncellendi 2026-12-11, şema 1.1.4):** Tur 5 kapandı; denetçi son kontrolü: 1.0'a hazır (kararlar beklenir). Q-3/Q-25 notları eklendi. Q-27'nin koşulu sağlandı (Q-26 koşusu md. 126–127, Q-12 listesi md. 130 ile dondu) ve Q-27 karara bağlandı: md. 132, "(a1) Karşıtlık + gök/yer".

## Önerilen sabah sırası
| Sabah | Kartlar | Gerekçe |
|---|---|---|
| 1 | **Q-4** (+ K-2 adres / opak kimlik) · **Q-3** (+ K-1 morph görünürlüğü ve izin listesi) · **Q-5** (korpus D3 seçeneği eklenmiş) | DN3 (6): üçü de girdi betiğini kilitler |
| 2 | **Q-1** · **Q-2** · **Q-9** — tek tek | md. 85h: tanım farkları paketlenmez (DN3 (6)) |
| 3 | **Seviye 2 paketi: Q-15 + Q-16** | DN3 (6) |
| 4 | Q-18 · Q-29 · Q-19 (+ Q-31 Q-29 ile birlikte; kota için gerekirse sabah 4b) | yalıtım ve kör roller, Seviye 3; Q-29 olmadan hiçbir kör rol çalışamaz [DN5]; Q-19 (d) Q-18 ile birlikte [MA4 §1] (yönetici önerisi: sıra) |
| 5 | Q-30 · Q-6 · Q-17 | md. 84b + metin tabanı (yönetici önerisi: sıra) |
| 6 | Q-10 · Q-12 · Q-26 | uç zamanı, kozmik liste ve bağımsız yeniden kurma (yönetici önerisi: sıra) |
| 7 | Q-13 · Q-28 · Q-14 | karşılaştırma kaydı ve rol kartı (yönetici önerisi: sıra) |
| 8 | Q-20 · Q-21 · Q-8 | (yönetici önerisi: sıra) |
| 9 | Q-23 · **Q-22 (tek kart)** | DNy (5): Q-22 md. 85h "küçük fark" ölçüsüne sığmaz |
| 10 | **Seviye 2 paketi: Q-7 + Q-11 + Q-24** | ölçüm ayrıntıları (yönetici önerisi: paket içeriği) |
| 11 | Q-25 | (yönetici önerisi: sıra) |
| 12 | **Seviye 2 paketi: Q-32 + Q-33** | kural özeti TASLAK 0 (`notlar/okuma2/kural_ozeti_*_TASLAK0.md`); son sürüm Q kararlarından sonra (yönetici önerisi) |
| koşula bağlı (tamamlandı) | **Q-27** · **KARAR: md. 132** | **zincir tamamlandı:** Q-29 ortamı (md. 96b) → Q-26 koşusu (md. 126–127) → Q-12 listesi dondu (md. 130) → Q-27 soruldu (md. 132, "(a1) Karşıtlık + gök/yer") [DNs B-4; DN5]. (a1) seçildi: Q-3'ün paketine 8. dosya `ondolgu.jsonl` eklendi (`katman` {`uc_k1`, `k_tetik`}; şema 1.1.4 §5) [DN5; KR5] |
Kota (CLAUDE.md): tur başına en çok 3 kart; Seviye 3'ler tek tek.

---

## Q-1 — Kavram kimliği · Seviye 2 · tanım farkı (tek tek) · **KARAR: md. 94a (kullanıcı: "(a) Lemma + anlam_no")**
- (a) Lemma + `anlam_no`; envanter kapalı; her içerik tokenı otomatik kodlanır [DB2 F2(a)] · (b) Kök [DB2 F2(b)] · (c) Okuyucunun seçtiği kavram listesi [DB2 F2(c)].
- Aynı soru MA2'de: (a) lemma çapalı kapalı evren; tür kümeleri pilottan sonra donar, sonra eklenen tür sapma · (b) serbest adlı açık liste, sonradan elle eşleme · (c) okumadan önce donmuş kavram listesi [MA2 G3].
- Tur 3 ekleri: adres segment düzeyinde (`:p`); رَبّ (Rab)'de `anlam_no` yok, tek yer `rab_gonderge` [DB3 §5]. Birincil analiz lemma, `anlam_no` ikincil kol (eşik Q-23) [MA3 §1].
- Eğilim: (a) [DB2, MA2]. "(b) çok anlamlılığı ezer, (c) çatal açar" [DB2 F2].
- **Sade:** Kavramlar Arapça sözlük biçiminden (lemma) otomatik gelir; okuyucu kavram seçmez, yalnız işlevini yazar. Böylece iki okuyucu aynı listeden çalışır, uyum ölçülebilir.
- **Örnek (8:2):** إِنَّمَا ٱلْمُؤْمِنُونَ ٱلَّذِينَ إِذَا ذُكِرَ ٱللَّهُ وَجِلَتْ قُلُوبُهُمْ — "Müminler ancak, Allah anıldığında kalpleri ürperen … kimselerdir." مُؤْمِن (mümin) lemması kavramdır, `tanimlanan` [DB2 B].

## Q-2 — Uçların önceden tanımı · Seviye 2 (çatal) · tanım farkı (tek tek) · **KARAR: md. 94b (kullanıcı: "(a) Yalnız işaret kalıpları")**
- (a) Yalnız işaret kalıp listesi donar, kutuplar metinden [KR2 E2(a)] · (b) Önceden kutup listesi (Okuma 1 / dış) [KR2 E2(b)] · (c) Kalıp listesi de yok [KR2 E2(c)].
- Tur 3 ekleri (a)'ya: kalıplar sözdizimsel (yöntem E); zıtlık sözlüğü yok; kutuplar K [KR3 §5]. Tıbâk tanımı kod kitabı ayrıntısı [DB3 §1, §5]. Kör çift kolu pilottan itibaren [MA3 §6]. Kalıplar belâgat bilgisidir: `kuram_kaynagi: dis_arac` [DN3 C-8; ad KD4, DB4 §3].
- Eğilim: (a) [KR2]. (b)'nin "Okuma 1 / dış" niteliği md. 84b ("her tanım Kur'an'a dayalı") ile çelişir [DN3 C-1].
- **Sade:** Hangi kutupların (karanlık / nur gibi) uç sayılacağını önceden biz söylemeyiz; yalnız "metnin karşıtlık işaretleri" listesi donar, kutuplar metinden çıkar.
- **Örnek (35:19–20):** وَمَا يَسْتَوِى ٱلْأَعْمَىٰ وَٱلْبَصِيرُ · وَلَا ٱلظُّلُمَٰتُ وَلَا ٱلنُّورُ — "Kör ile gören bir olmaz, karanlıklar ile nur da." İşaret يَسْتَوِى (eşitsizlik), kutuplar metindeki lemmalar [KR2 B].

## Q-3 — Kör okuyucunun gördüğü morph (+ K-1) · Seviye 3 · **KARAR: md. 93b (kullanıcı: "(a) Ham morph")**
- (a) Ham `morph.txt`; i'râb taraması gizli altın küme olur [DB2 F1(a)] · (b) `morph_duzeltme` uygulanmış morph [DB2 F1(b)] · (c) İkisi yan yana [DB2 F1(c)].
- (a) seçilirse bağlı maddeler: sızıntı taraması **izin listesiyle**; ham morph "izinli araç girdisi"; morph adres sütunu opak `birim_no:k` [DN3 K-1]; `POS:` / `LEM:` yasağı `morph_opak.tsv` dışında, morph dosyasında yalnız adres deseni taranır [MT3 §2]; tarama dosyaları yasak listesinde; altın küme ölçüm tasarımı; i'râb çelişkisi kuralı: okuyucu i'râbı ile `morph_duzeltme` çelişirse ikisi de yazılır, sayımlar (b) katmanıyla [MA3 §2]. Morph ile ana kol dabt farkı normalleştirilmez, manifestte [MT3 §2.3]. Tur 4–5: "Paket 7 dosya + Q-27'ye göre `ondolgu.jsonl`; konkordans ayrı ikinci pakettir (Q-9). md. 85e'nin 'araç çıktıları gizli' istisnası açıkça yazılır." [DN5]; enjeksiyon testi 11 tür, tür başına ≥ 4 [DN4 §10-6; DN5]. **md. 85e daraltması:** kullanıcı md. 85e'de "(a) kurallar açık, kayıtlar gizli" dedi ve araç çıktıları gizliydi; (a) seçilirse ham morph bir araç çıktısı olarak okuyucuya açılır — bu, Seviye 3 kararının daraltılmasıdır ve bu kartla sorulur [DNy (2)].
- **md. 89a sonrası (DNs (3)):** `morph_duzeltme.json` artık 276 kayıt (246 i'râb düzeltmesi dahil; 188b854). **(b) / (c) seçilirse 246 düzeltme okuyucuya açılır — altın kümenin cevapları görünür ve altın küme ölçülemez.** **Sûre 37'de yalnız 6 `kesin` pozitif var (968: 1, 1038: 5); pilotta duyarlılık kestirilemez**, kestirim yalnız tüm metinde yapılır.
- Eğilim: (a). "Okuyucunun hata yakalama duyarlılığını ölçmenin tek yolu bu. Ölçüm ve sayımlar (b) ile yapılır." [DB2 F1] — bu ölçüm pilotta değil, tüm metinde sonuç verir [DNs (3)].
- **Sade:** "Okuyucuyu bilinen hatalarla sınamış oluruz." [DB2 F1] K-1 ile: okuyucuya giden paket yalnız izinli dosyalardan oluşur; morph'taki ayet adresi silinir.
- **Örnek (8:2):** إِنَّمَا ٱلْمُؤْمِنُونَ ٱلَّذِينَ … → ٱلْمُؤْمِنُونَ mübtedâ, ٱلَّذِينَ haber (+ sıla) [DB2 A]. Okuyucu morph satırını `2:…` adresiyle değil `<birim_no>:k` ile görür.

## Q-4 — Adres gösterimi (+ K-2) · Seviye 3 · **KARAR: md. 93a (kullanıcı: "(a) Yalnız birim_no")**
- (a) Sûre adı ve numaraları gizli; yalnız `birim_no`; eşleme ayrı dosyada [MT2 E2(a)] · (b) Ayet numarası görünür, sûre adı gizli [MT2 E2(b)] · (c) Tam adres görünür [MT2 E2(c)].
- (a) seçilirse K-2: şablon ve dosya adlarında adres yok; dosya `kayit/<okuyucu>/<paket_id>.jsonl`; s:a:k eşlemesi okuma sonrası betikle [DN3 K-2; KD3 §4]; `birim_no` tohumlu rastgele, sıra ayrı (dosya dizilimi) — neden rastgele: tek sûrelik pilotta sıralı `B0001…` numarası ayet numarasının kendisi olurdu [MT3 §2; KD3 §5.1; DN3 C-2; DNy C-2]. Bilinen sınır: 182 uzunluk, açılış / fâsıla, besmele [DN3 C-2; MT3 §4.3].
- Eğilim: (a). "Tanıma yine de olur, ama gizleme tanımayı beyan edilebilir ve sınanabilir kılar." [MT2 E2]
- **Sade:** Okuyucu hangi sûre ve ayeti okuduğunu ekranda görmez; tanırsa bunu kendisi beyan eder ve beyanı sonradan doğrulanır.
- **Örnek (2:5):** أُو۟لَٰٓئِكَ عَلَىٰ هُدًۭى مِّن رَّبِّهِمْ ۖ وَأُو۟لَٰٓئِكَ هُمُ ٱلْمُفْلِحُونَ — "İşte onlar Rablerinden bir hidayet üzeredirler; kurtuluşa erenler de onlardır." (a)'da okuyucu `2:5` değil rastgele bir kimlik görür [MT2 A örnek adresi].

## Q-5 — Okuyucu metninde vakıf işaretleri · Seviye 3 · **KARAR: md. 93c (kullanıcı: "(a) Taban olduğu gibi")**
- (a) Taban olduğu gibi: hareke + vakıf işaretleri; yalnız ۞ ve ۩ çıkar [MT2 E1(a)] · (b) Hareke verilir, vakıf işaretleri çıkarılır [MT2 E1(b)] · (c) Yalnız rasm (harekesiz) [MT2 E1(c)]
  · **(d) Biçim izi silinir: ayet numarası işaretleri, vakıf işaretleri, rasm özel harfleri (U+06E5, U+0670); iki taraf aynı imlâî normalleştirmeden geçer, ya da `kaynagi_tanidi` alanı bu izi ayrı not eder** [KD2 D3; DN3 C-6/(6); DNy (2)].
- Tur 3: korpus dilbilimci ana okuma için (a)'yı kabul etti, simetriyi kontrol turuna taşıdı (imlâî, vakıfsız, eşit hareke = Q-17 (a)) [KD3 §1]; Q-5 ile Q-17 bağlı [KD3 §5.7]. Vakıf-i'râb sınır vakaları kod kitabına girer, ayrı deneme yok [DB3 §1].
- Eğilim: (a). "Hareke ile vakıf aynı Medine dabtıdır; birini ayırmak yeni bir türev metin demektir. Vakıf etkisi riski kayda geçer." [MT2 E1; DNy (2)]. (b) / (d) seçilirse `ondolgu.jsonl`'daki `vakif` ön-dolgusu işaretleri geri taşır; o durumda `vakif` yasaklanır [DN5].
- **Sade:** "(b) seçilirse okuyucu cümle sınırlarını kendisi bulur; tanıma ve i'râb farkı artabilir." [MT2 E1] (d) kontrol metniyle aynı görünüşü sağlar, ama Kur'an metnini yeniden yazar.
- **Örnek (2:2):** ذَٰلِكَ ٱلْكِتَٰبُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًۭى لِّلْمُتَّقِينَ — "Bu kitap; onda şüphe yoktur; müttakiler için yol göstericidir." ۛ işaretleri فِيهِ'nin hangi cümleye bağlandığını etkiler [DB3 §1].

## Q-6 — Kıraat bayrağının zamanı · Seviye 3 · **KARAR: md. 92a (kullanıcı: "(a) Okuyucu görmez")**
- (a) Okuyucu görmez; bayrak kaynak gelince kuralla birleştirilir; o zamana kadar `bilinmiyor`; okuma beklemez [MT2 E3(a)] · (b) Okuma 2 kaynak gelene kadar bekler; bayrak okuyucuya verilir [MT2 E3(b)] · (c) Okuyucu bayrağı görür; kaynak gelmezse `bilinmiyor` kalır [MT2 E3(c)].
- Not: plan §7'deki "kör okuyucuya verilebilir" cümlesi (a) ile çelişir; soru sorulurken gösterilsin [MT3 §3]. Bağlı: `bilinmiyor` ≠ `belirsiz`, `kiraat_kapsam` [MT3 §3].
- Eğilim: (a) [MT2].
- **Sade:** Okuyucunun dikkati "farklı okunan" ayetlere kaymaz; bayrak sonradan eklenir, yeniden okuma gerekmez.
- **Örnek (1:4):** مَٰلِكِ يَوْمِ ٱلدِّينِ — "Din gününün sahibi." مَلِكِ (hükümdar) okuyuşu da var (bellekten); kaynak gelene dek `bilinmiyor` [MT2 A].

## Q-7 — Kullanıcının ~60 ayetinin bölünmesi · Seviye 2 (paket) · **KARAR: md. 102 (kullanıcı: "Üçü de (a)")**
- (a) 20 pilot + 40 tüm metin örneklemi [MA2 G1(a)] · (b) 60'ın hepsi pilotta [MA2 G1(b)] · (c) Pilotta hiç, 60'ı sonra [MA2 G1(c)].
- Tur 3: 20 ayetle kullanıcı–okuyucu uyumu kestirilemez (n < 30, bant yok); pilotun amacı anlaşılırlık; kullanıcı alanları: anlatı + uç + meal yargısı; ajan çıktısını görmeden okur [MA3 §6; DN3 N-2].
- Eğilim: (a). "Pilotta kod kitabı anlaşılır mı sorusu da sınanmış olur." [MA2 G1]
- **Sade:** Pilotta 20 ayeti siz de kodlarsınız; amaç sayı üretmek değil, kod kitabının anlaşılır olup olmadığını görmek.
- **Örnek (2:21):** يَٰٓأَيُّهَا ٱلنَّاسُ ٱعْبُدُوا۟ رَبَّكُمُ — "Ey insanlar, Rabbinize kulluk edin" → konuşan Allah, muhatap insanlar, yâ'lı, kip çağrı [KR2 A].

## Q-8 — B okuyucusunun kapsamı · Seviye 3 · **KARAR: md. 100c (kullanıcı: "(a) Tabakalı ~700–840")**
- (a) Tabakalı ~700–840 ayet [MA2 G2(a)] · (b) 6236 ayetin tamamı [MA2 G2(b)] · (c) B yok, yalnız kullanıcı [MA2 G2(c)].
- Tur 3: seyrek alanların (uç, kozmik) tabakaları betik çıktısından okumadan önce kurulur; aşırı örneklenen tabakalar ağırlıklandırılır, ağırlık kuralı ön-kayda girer; "700–840" bir güç varsayımıdır [MA3 §6].
- Eğilim: (a). "(b) kesinliği az artırır, maliyeti iki katına çıkarır." [MA2 G2]
- **Sade:** İkinci okuyucu her ayeti değil, temsilî bir örneklemi okur; seyrek ayet türleri örneklemde yeterince bulunsun diye önceden tabaka kurulur.
- **Örnek (59:20):** لَا يَسْتَوِىٓ أَصْحَٰبُ ٱلنَّارِ وَأَصْحَٰبُ ٱلْجَنَّةِ — "Ateşin halkı ile cennetin halkı bir olmaz." Uç işaretli ayetler seyrektir; tabaka bunları güvenceye alır [KR2 B].

## Q-9 — Uzak tanım bağlantıları · **önerilen Seviye 3** (paket 2 körlük öğesi taşıyor; DB5 §5) · tanım farkı (tek tek) · **KARAR: md. 94c (kullanıcı: "(a)+(a1) Konkordans")**
- (a) Sûre sonunda donmuş konkordansla, bütün geçişler sayılarak [DB2 F3(a)] · (b) Okurken, serbestçe [DB2 F3(b)] · (c) Hiç tutulmasın, yalnız ayet içi ve bitişik [DB2 F3(c)].
- (a)'nın açıklaması: "Sûre sonunda ikinci paket. Paketten önce hafızadan önerilen bağlantılar mühürlenir. Lemma kümesi okumadan önce betikle donar. Bütün geçişler opak kimlikle, karışık sırayla ve tek ayet bağlamıyla verilir. Pilot içindeki geçişler pakete girmez." [DB5 §5]. Sıra: kayıtlar SHA ile kilit → `uzak_hafiza.jsonl` mühürlenir → paket 2 + `manifest2.json` [DB5 §1]; her satırda `kaynagi_tanidi` [DB5 §4]; enjeksiyon türleri 10–11 [DN5].
- (a) seçilirse alt seçenek — **lemma kümesi:** (a1) pilotta B3 kalıp tetiği almış içerik lemmaları; okuyucudan bağımsız, iki okuyucuya aynı paket [DB5 §2; eğilimi] · (a2) okuyucunun donmuş kayıtta işaretlediği tanım adaylarının lemmaları [DN5 Y-2]. DB5, okuyucuya bağlı kümeyi "iki okuyucu farklı evren görür, uzak kenarlarda κ / α kurulamaz" diye reddetti [DB5 §2].
- Tur 3: konkordans evreni kapatır, orada nominal α / κ; `bulus: hafiza` kenarları ayrı tablo ve birincil graf dışı [MA3 §1; KR3 §1].
- Eğilim: (a) [DB2], alt seçenekte (a1) [DB5].
- **Sade:** Bir kavramın başka sûrelerdeki tanımları okuyucunun hafızasından değil, o kelimenin bütün geçişlerini listeleyen donmuş bir listeden gelir; bu liste okuma bitip kayıt mühürlendikten sonra, adressiz ve karışık sırayla verilir.
- **Örnek (2:177):** لَّيْسَ ٱلْبِرَّ أَن تُوَلُّوا۟ وُجُوهَكُمْ … وَلَٰكِنَّ ٱلْبِرَّ مَنْ ءَامَنَ — "İyilik yüzlerinizi … çevirmeniz değildir; iyilik, … iman edenin (yoludur)." بِرّ (iyilik) burada ayet içinde tanımlanır; başka sûrelerdeki geçişleri (a)'da ikinci paketle gelir [DB2 B].

## Q-10 — Uç kaydının zamanı · Seviye 2 (tek tek) · **KARAR: md. 98a (kullanıcı: "(a) Ayette, kural + onay")**
- (a) Ayette kural işaret gösterir, okuyucu onaylar; sûre sonunda yalnız aynı kutup birleştirilir · (b) Yalnız ayette, elle, kural adayı olmadan · (c) Yalnız sûre sonunda, okuyucu sûreyi bitirince, kenar girdisi olmadan [KR4 §10-8: KR2 E1 özgün yazımı, kenar ifadesi çıkarılmış].
- Tur 4: dilbilimci DB2 B6'yı ("uç kaydı sûre sonunda karşıt kenarlardan çıkar") **açıkça geri çekti**; çakışma kapandı [DB4 §1]. (a)'ya ekler: kutuplar iki ayete yayılıyorsa uç ikinci kutbun ayetinde yazılır; reddedilen kural işaretleri ve kuralın işaretlemediği `bulus: okuma` uçları ayrı sayılır [DB4 §1].
- Eğilim: (a) [KR4; DB4]. "(b) tekrarlanabilir değil. (c)'de ayetteki dil bağlamı kaybolur ve uç hafızadan yazılır." [DB4 §1]
- **Sade:** Karşıtlık, ayet okunurken metindeki işaretiyle birlikte yazılır; sûre sonunda yalnız aynı kutbun farklı sözcükleri birleştirilir. Kuralın okuyucuyu ne kadar yönlendirdiği ayrıca sayılır.
- **Örnek (3:106):** تَبْيَضُّ وُجُوهٌۭ وَتَسْوَدُّ وُجُوهٌۭ — "Yüzler ağarır, yüzler kararır" → `tibak` [KR2 B].

## Q-11 — Pasaj sınırının kullanımı · Seviye 2 (paket) · **KARAR: md. 102 (kullanıcı: "Üçü de (a)")**
- (a) El sınırı (`pasaj_siniri`) blok sonunda donar; `pasaj` değerini betik yazar. Birincil pencere: aynı sûre içinde sabit **±3 ayet**, sûre sınırında kesilir. Duyarlılık kolları: ±1 ve ±5 (aile dışı) + el sınırı; ikinci koldur, tek tabloda birlikte raporlanır. Testlerin null modeli aynı pencereyi korur. N ve kollar pilot verisine bakılmadan donar; değiştirmek sapmadır (Seviye 3) · (b) Yalnız sabit pencere · (c) Yalnız el sınırı [MA4 §3, son metin; özgün KR2 E3].
- Tur 4: N = 3 onaylandı (uç penceresiyle aynı N; ayrı N ikinci bir ayar payı açar); kesilen pencereler bayraklanır [MA4 §2].
- Eğilim: (a) [MA4; KR2].
- **Sade:** "Testlerde önceden sabitlenmiş ±3 ayet esas alınır. Okuyucunun çizdiği sınır ve ±1 / ±5 yalnız sağlama içindir." [MA4 §3]
- **Örnek (4:143):** مُّذَبْذَبِينَ بَيْنَ ذَٰلِكَ لَآ إِلَىٰ هَٰٓؤُلَآءِ وَلَآ إِلَىٰ هَٰٓؤُلَآءِ — "İkisi arasında bocalayan; ne bunlara ne onlara." İki kutup pencere içindeki bağlamdan bağlanır [KR2 B].

## Q-12 — 🜂 Tetik kapsamı · Seviye 2 (dondurma Seviye 3) · **KARAR: md. 98b (kullanıcı: "(a) A1–A4 ad lemmaları")** · **DONDURMA: md. 130 (kullanıcı: "(d) KZ2 + gölge liste")**
- (a) A1–A4 ad lemmaları; fiiller yalnız eşlikçi [KZ2 F1(a)] · (b) (a) + ışık ve atmosfer sınıfları [KZ2 F1(b)] · (c) Kök düzeyi [KZ2 F1(c)].
- Tur 3: dizgeler envanter anahtarlarına bağlı (NFC); 6:1'deki ışık lemmaları (ٱلظُّلُمَٰت / ٱلنُّور) bilerek dışarıda, uç kaydında yine görünür [KZ3 §5.7]. `tetik_gecerli` {kozmik, kozmik-mecaz, anlam dışı, belirsiz} [KZ3 §3]. Yeniden kurma denetimi: Q-26.
- Eğilim: (a). "Pilottan sonra `kacirilan` verisiyle (b) yeni ön-kayıtla yeniden sorulur." [KZ2 F1]
- **Sade:** Kozmik mercek yalnız gök, yer, gök cismi, gece / gündüz ve zaman birimi adlarıyla tetiklenir; kaçanlar ayrıca sayılır.
- **Örnek (14:46):** وَإِن كَانَ مَكْرُهُمْ لِتَزُولَ مِنْهُ ٱلْجِبَالُ — "Tuzakları dağları yerinden oynatacak (kadar) olsa da." جَبَل tetikler; kullanım varsayımsal → `kozmik-mecaz` [KZ3 §3].

## Q-13 — Karşılaştırma kaydının kapsamı ve zamanı · Seviye 3 · **KARAR: md. 99a (kullanıcı: "(a) Tetikli her ayet, kilitten sonra")**
- (a) Tetikli her ayete satır, sûre kilitlendikten sonra [KZ2 F2(a)] · (b) Yalnız kozmologun seçtiği ayetler [KZ2 F2(b)] · (c) Okuma bütünüyle bittikten sonra tek tur [KZ2 F2(c)].
- Tur 3: sıra = kilit → dilbilimci klasik alanlar + SHA → kozmolog bilim alanları (`klasik_sha`) → denetçi taraması; pilotta yalnız biçim denetimi (`pilot: evet`) [KZ3 §4]. Yasak ifade listesi donar; `karsilastirma_denetim.py` [DN3 C-9].
- Eğilim: (a) [KZ2].
- **Sade:** "Bilimle örtüşen ayetleri seçme" yolu kapanır: tetikli her ayete, "benzerlik yok" dahil, bir satır yazılır; bilim bilgisi okumaya sızmasın diye okuma kilitlendikten sonra.
- **Örnek (51:47):** وَٱلسَّمَآءَ بَنَيْنَٰهَا بِأَيْي۟دٍۢ وَإِنَّا لَمُوسِعُونَ — "Göğü güçle kurduk; şüphesiz biz genişletenleriz / geniş imkân sahibiyiz." [KZ2 C]

## Q-14 — Kozmolog rol kartı · Seviye 3 (usul) · **KARAR: md. 99c (kullanıcı: "(a) Yeni kart metni")**
- (a) D'deki yeni metin [KZ2 F3(a)] · (b) "Fizik okuması" satırı yalnız silinir [KZ2 F3(b)] · (c) Kart değişmez [KZ2 F3(c)].
- Tur 3: kozmolog "Okuma 2'nin hiçbir sûresinde okuyucu, mercek alanlarında hakem değilim" dedi [KZ3 §4]; bu cümlenin (a) metnine eklenmesi (yönetici önerisi).
- Eğilim: (a) [KZ2].
- **Sade:** Kozmologun kartında "fizik okuması" yazmaz; bilimle yalnız ayrı dosyada, okuma kilitlendikten sonra karşılaştırma yapar; kendi listesini okuyucu ya da hakem olarak onaylamaz.
- **Örnek (21:30):** أَنَّ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ كَانَتَا رَتْقًۭا فَفَتَقْنَٰهُمَا — "Göklerle yer bitişikti, biz onları ayırdık." فَ'nin zaman mı anlatım mı bildirdiği kodlanmadan "süreç" yazılmaz [KZ2 C].

## Q-15 — Soyağacı meta alanları + "üreticisiz alan şemaya girmez" · Seviye 2 (paket) · **KARAR: md. 95 (kullanıcı: "İkisi de (a)")**
- (a) A tablosu olduğu gibi zorunlu [KD2 F1(a)] · (b) Yalnız `uretim`, `betik_sha`, `sema_surum`, `korluk` zorunlu, öteki isteğe bağlı [KD2 F1(b)] · (c) Meta yok, oturum notu yeter [KD2 F1(c)].
- Tur 3 ekleri (a)'ya: `morph_sha`, `morph_duzeltme_sha`, `manifest_sha`, `liste_sha{}`, `tohum`; `taban_sha` her satırda; çift alanlar tekleşir [KD3 §3]. `kayit_id`, girdi SHA kod kitabı + talimatı kapsar; "seçici raporlama yok", "test motive eden ayetleri dışlar" [DN3 N-3; MA2 B, E].
- Eğilim: (a). "Her kaydın kim, neyle, hangi kuralla yazıldığı belli olur; kaybolan betik sorunu tekrar etmez." [KD2 F1]
- **Sade:** Yukarıdaki alıntı [KD2 F1].
- **Örnek (12:39):** يَٰصَٰحِبَىِ ٱلسِّجْنِ — "Ey zindan arkadaşlarım." md. 86 kodlaması değişti; satırdaki `taban_sha` hangi metinle okunduğunu gösterir. Kayıt kimliği okuma sırasında opaktır: `ayet:<birim_no>:dil:R2:1` (ör. `ayet:7c2e41:dil:R2:1`; örnek kimlik yönetici yazdı); `12:39` adresi okuma bittikten sonra `ek/adres.jsonl` ile birleşir [KD2 A biçimi; KD3 §5.1; DNy K-2].

## Q-16 — T / E / K etiketi ve yöntem / içerik ayrımı · Seviye 2 (paket) · **KARAR: md. 95 (kullanıcı: "İkisi de (a)")**
- (a) Her alana `tasinabilirlik`; kavram ve uç alanlarına ek olarak `yontem_sinif` + `icerik_sinif` [KD2 F2(a)] · (b) Yalnız alan düzeyinde tek etiket [KD2 F2(b)] · (c) Etiket kontrol aşamasında verilir [KD2 F2(c)].
- Tur 3: etiket satıra değil kod kitabı girişine yazılır [KD3 §3]; alan sınıf tablosu [KD3 §2]; B3 tetikleri E, K-SORU K, `anlam_no` K [DB3 §1; KD3 §1]; dış kuram `kuram_kaynagi` {`metin_ici`, `dis_arac`} [DN3 C-8; KD4; DB4 §3]. Tur 4: sınıf kod kitabında üç sütun `yontem_sinif`, `icerik_sinif`, `deger_sinif` (değer düzeyinde K, ör. `konusan: Allah`); satır yalnız `kodkitabi_surum` taşır; 🜂 listesi yöntem T / içerik E [KD4 §10-4].
- Eğilim: (a). "Kur'an'a özgü sözlükle kurulan bir sonuç sonradan 'Kur'an'a özgü bulgu' diye sunulamaz." [KD2 F2]
- **Sade:** Yukarıdaki alıntı [KD2 F2].
- **Örnek (59:20):** لَا يَسْتَوِىٓ أَصْحَٰبُ ٱلنَّارِ وَأَصْحَٰبُ ٱلْجَنَّةِ — "Ateşin halkı ile cennetin halkı bir olmaz." يَسْتَوِى kalıbı genel Arapça (E), أَصْحَٰبُ … أَصْحَٰبُ formülü Kur'an üslubu (K) [KD3 §2].

## Q-17 — Kontrol parçası için yazım kolu · Seviye 3 (metin tabanı) · **KARAR: md. 97c (kullanıcı: "(a) Ana + kontrolde imlâî kol")**
- (a) Okuma 2 rasm + hareke; kontrol turunda Kur'an örneklemi kontrol metniyle aynı imlâî-harekesiz biçimde yeniden okunur [MT3 §4.6(a)] · (b) Yalnız rasm [MT3 §4.6(b)] · (c) Ortak imlâî kol şimdi kurulur (dış kaynak) [MT3 §4.6(c)].
- Tur 2 özgün yazımı: (a) md. 83 rasm tabanı + kontrol için ayrıca imlâî kol · (b) yalnız rasm · (c) yalnız imlâî ortak normalleştirme [KD2 F3]. Korpus tur 3'te MT3 (a)'ya katıldı [KD3 §1]. Q-5 ile bağlı: kontrol kolu vakıfsızdır [KD3 §5.7].
- Eğilim: (a) [MT3].
- **Sade:** Ana okuma Kur'an'ın kendi yazımıyla yapılır; kontrol metniyle karşılaştırma için ayrı bir turda Kur'an'dan bir örneklem kontrol metniyle aynı sade yazımla yeniden okunur.
- **Örnek (2:5):** أُو۟لَٰٓئِكَ — "İşte onlar"; ۟ (sıfır-müstatil) rasm izi Kur'an'ı ele verir; imlâî biçimde أولئك [MT2 A; MT3 §1].

## Q-18 — Okuyucu yalıtımı + okuyucu rol kartı · Seviye 3 (yeni üye) — **pilotu engeller (K-3)** · **KARAR: md. 96a (kullanıcı: "(a) Yalıtılmış dizin + rol kartı")**
- (a) Okuyucu ajan depo dışında, yalıtılmış dizinde yalnız paketle çalışır; okuyucu rol kartı yazılır (yeni üye); yalıtım denemesi: depo dosyasına erişim başarısız olmalı [DN3 K-3, (7)]; paketin içeriği izin listesi: 7 dosya, Q-27'ye göre 8 (`ondolgu.jsonl`), sûre sonunda ayrıca paket 2 (konkordans, Q-9) [DN4 §10-6; DN5; DB5; DNs B-3]; yalıtım 8 kör rolün hepsine (okuyucu A / B, gölge hakem, meal yargıcı, "hangi sûre?", Q-25, Q-26, `kacirilan`) [DN5; DNs B-1] · (b) Okuyucu depoda çalışır, gizlilik talimatla sağlanır (0.1 durumu; DN3: KARARLAR md. 85a, Okuma 1 kayıtları, `git log`, `sunum/` okunabilir) (yönetici önerisi: karşılaştırma için).
- Eğilim: (a) (yönetici önerisi; DN3 "körlük ancak erişilemeyen ile sağlanır").
- **Sade:** Okuyucu ajan projenin dosyalarını göremeyeceği ayrı bir yerde çalışır; görebildiği tek şey ona verilen paket olur.
- **Örnek (101:1–3):** ٱلْقَارِعَةُ · مَا ٱلْقَارِعَةُ · وَمَآ أَدْرَىٰكَ مَا ٱلْقَارِعَةُ — "Kâria! Nedir Kâria? Kâria'nın ne olduğunu sana ne bildirdi?" Model bunu tanır; (a) tanımayı engellemez, depodaki eski kayıtlara erişimi engeller [DB2 B örneği].

## Q-19 — Hakem görünürlüğü · Seviye 3 · **KARAR: md. 96c (kullanıcı: "(a) + dört şart")**
- (a) Hakem yalnız iki kodu, metni ve kod kitabını görür; hakem kararı ayrı alanda; uyum donmuş iki koddan hakemden önce [DN3 C-5; MA2 D] · (b) md. 85f olduğu gibi, görünürlük sınırı yazılmaz (0.1 durumu) (yönetici önerisi: karşılaştırma için) · (c) İlk okumada 37'yi okuyan uzman pilotta hakem olmaz → pilotta başka hakem [MA3 §5; **dayanağı MA4 §1'de geri çekildi**] · **(d) Pilotta 37'yi görmemiş kör bir gölge hakem ajan ayrışmaları ayrıca karara bağlar; karar yine dilbilimci önerisi + kullanıcı onayıyla; iki hakemin uyumu raporlanır — yeni ajan görevi, Seviye 3 (Q-18 ile birlikte)** [MA4 §1].
- (a)'ya MA4'ün dört şartı: (1) uyum hakemden önce, donmuş iki koddan; (2) `hakem_karar` + `hakem_kor: hayir` ayrı alan; (3) Okuma 1 karşılaştırması ve altın küme **ham iki kodu** kullanır, uzlaşılmış değer yalnız ikinci kol; (4) çapa denetimi (yalnız betimleme, p yok): ayrışan birimlerde hakem kodunun ve iki okuyucu kodunun Okuma 1'e eşitlik oranları yan yana [MA4 §1]. Ayrıca: 37'yi okuyan uzman **meal 0/1/2 yargıcı olmaz** (yargı kendisi bir ölçümdür) [MA4 §1]. md. 85f değişmez.
- Eğilim: **(a) + dört şart** [MA4 §1].
- **Sade:** Hakemin ilk okumayı bilmesi uyum puanını bozmaz, çünkü puan hakemden önce hesaplanır; ama hakemin seçtiği "ortak değer" eski okumaya çekilebilir. Bu yüzden ölçümler okuyucuların ham kodlarıyla yapılır ve hakemin eski okumaya ne kadar yaklaştığı ayrıca gösterilir.
- **Örnek (2:177):** وَلَٰكِنَّ ٱلْبِرَّ مَنْ ءَامَنَ — "İyilik, … iman edenin (yoludur)." بِرّ için bir okuyucu `tanimlanan`, öteki `anma` yazarsa ayrışma hakeme gider [DB2 D].

## Q-20 — `klasik_anlam` dış kaynağı · Seviye 3 (dış kaynak) · **KARAR: md. 100a (kullanıcı: "(a) Tefsir + lügat")**
- (a) En az iki tür tanık: rivayet tefsiri (ör. Taberî) + lügat (ör. Râgıb, *Müfredât*); dosyayı kullanıcı yükler; gelene dek `bellekten_dogrulanmadi` [MT3 §1] · (b) Dış kaynak alınmaz; alan kalıcı olarak "sözlük bilgisi, kaynak doğrulanmadı" etiketiyle yazılır (yönetici önerisi; DB3 §1'in ara etiketinin kalıcılaşması).
- Eğilim: (a) [MT3 §1: "tek tefsir seçilmemeli"]. Künyeler bellekten.
- **Sade:** Karşılaştırmada "klasik anlam" satırı gerçek bir tefsir ve sözlükten doğrulanır; doğrulanana kadar "bellekten" etiketi taşır.
- **Örnek (51:47):** لَمُوسِعُونَ — "genişletenleriz / geniş imkân sahibiyiz": klasik tefsirde birden çok görüş [KZ2 C].

## Q-21 — `bilim_kaynagi` dış kaynağı · Seviye 3 (dış kaynak) · **KARAR: md. 100b (kullanıcı: "(a) Ders kitabı / makale")**
- (a) Ders kitabı ya da birincil makale künyesi [KZ2 C] · (b) Künye bellekten, `bellekten_dogrulanmadi` etiketiyle (yönetici önerisi; MT3 §1 kalıbının bilim tarafına uygulanması) · (c) Alan boş, yalnız `bilim_kavrami` (yönetici önerisi).
- Eğilim: (a) [KZ2]. Doğrulama yolu kartta yok; Q-20 (a)'daki yol (ağ kapalı, dosyayı kullanıcı yükler) önerilir (yönetici önerisi; MT3 §1).
- **Sade:** Bilim tarafının kaynağı da dış kaynaktır; künye doğrulanmadan "yerleşik bilgi" denmez.
- **Örnek (51:47):** `bilim_kaynagi` "Lemaître 1927; Hubble 1929, PNAS 15:168" [KZ2 C].

## Q-22 — Pilot başarı eşikleri + ikinci pilot kuralı + H1–H3 + bantlar · Seviye 2 (ön-kayıt; **tek kart**, DNy (5)) · **KARAR: md. 101b (kullanıcı: "(a) Taslak §6 aynen")**
- (a) Taslak 0.3 §6 tablosu aynen [MA3 §4]; alanların %20'sinden fazlası değişirse başka sûrede ikinci pilot (Seviye 3) [MA2 D]; H1 > H2 > H3 hizalama [MA2 C]; bant: ≥ 0,80 ve alt sınır ≥ 0,67, n < 30 bant yok [MA2 B] · (b) Madde madde değişiklik (kullanıcı belirtir) (yönetici önerisi).
- Eğilim: (a) [MA3].
- **Sade:** Pilotun "başarılı" sayılması için gereken ölçütler okumadan önce yazılır; sonuç görüldükten sonra eşik değiştirilemez.
- **Örnek (92:5 / 92:8):** فَأَمَّا مَنْ أَعْطَىٰ وَٱتَّقَىٰ · وَأَمَّا مَنۢ بَخِلَ وَٱسْتَغْنَىٰ — "Kim verir ve sakınırsa … Kim de cimrilik eder ve kendini yeterli görürse …" → uç {أَعْطَى, بَخِلَ}, `iki_grup`; iki okuyucu aynı çifti yazarsa H1 eşleşmesi [KR3 §3].

## Q-23 — `anlam_no` açılış eşiği · Seviye 2 (tek tek) · **KARAR: md. 101a (kullanıcı: "(a) ≥ 2 tanık ayet")**
- (a) Birincil analiz lemma; `anlam_no` ikincil kol; açılış: her anlam ≥ 2 tanık ayet, en az biri ayet içi işaretli; karar sûre sonunda, gerekçe + SHA; sayısı raporlanır [MA3 §1] · (b) Okuma sırasında açılmaz, "anlam ayrımı adayı" kuyruğa, ayrım sûre sonunda ayet kanıtıyla; sayısal eşik yok [DB2 B1] · (c) Okuma 2'de `anlam_no` hiç açılmaz (yönetici önerisi).
- Eğilim: (a) [MA3: "`anlam_no` açılışı bir çataldır"].
- **Sade:** Bir kelimeye "ikinci anlam" numarası vermek ancak iki ayet tanığıyla olur; ana sayımlar kelime düzeyinde kalır.
- **Örnek (6:6):** وَأَرْسَلْنَا ٱلسَّمَآءَ عَلَيْهِم مِّدْرَارًۭا — "Göğü (yağmuru) üzerlerine bol bol gönderdik." سَماء burada "yağmur" anlamında: gerçek anlam ayrımı [KZ3 §3].

## Q-24 — Pilot 20 ayet tohumu · Seviye 2 (paket) · **KARAR: md. 102 (kullanıcı: "Üçü de (a)")**
- (a) 18 bloğun her birinden 1 + kalan ayetlerden rastgele 2; tohum `default_rng([37, 2026, 12, 8])`; liste SHA'sı okumadan önce donar [MA2 D] · (b) Değişiklik (kullanıcı belirtir) (yönetici önerisi).
- Eğilim: (a) [MA2].
- **Sade:** Kodlayacağınız 20 ayeti kimse seçmez; sabit bir tohumla çekilir ve liste okumadan önce mühürlenir.
- **Örnek:** Yok — tohum sûre 37 ayetlerini seçer; 37 dışı kuralı gereği gösterilmez (yönetici notu).

## Q-25 — i'râb altın kümesinin kör yeniden tahlili · **önerilen Seviye 3** (yeni ajan görevi; emin olunamadığı için bir üst, CLAUDE.md) · **KARAR: md. 101c (kullanıcı: "(a) Kör yeniden tahlil")**
- (a) Başka bir dilbilimci ajan ilk taramayı görmeden 60 `kesin` + 60 `dogru` vakayı kör tahlil eder; R1–R6 / ELLE tabakalı; tohum `[2026, 12, 8, 3, 1]`; ölçüt 0 hata; hata çıkarsa altın düzeltilir, duyarlılık iki altınla [MA3 §2] · (b) Mevcut 15/15 örneklemle yetinilir (MA3: alt sınır 0,78, "yetmez") (yönetici önerisi: karşılaştırma için) · (c) Altın küme ölçümü yapılmaz (yönetici önerisi).
- Q-3 (a)'ya bağlı. Eğilim: (a) [MA3].
- **md. 89a sonrası (DNs (3)):** 246 `kesin` artık `morph_duzeltme.json`'da (188b854); **altın kümeyi değiştirmek artık Seviye 3 `morph_duzeltme` değişikliğidir.** **Altın küme sürümü (SHA) okumadan önce donar**; 9 tartışmalı vaka sonradan karara bağlanırsa altın küme değişir. Kör tahlil ajanı yalıtılmış: metin + `morph_opak`, tarama etiketi yok [DN5 Y-3].
- **Sade:** Okuyucuyu sınayacağımız "bilinen hatalar" listesinin kendisi de körce bir kez daha denetlenir; yoksa ölçüt yanlış olabilir.
- **Örnek (8:2):** إِنَّمَا ٱلْمُؤْمِنُونَ ٱلَّذِينَ … — mübtedâ / haber tahlili; kör ajan aynı tahlile ulaşıyor mu [DB2 A].

## Q-26 — 🜂 tetik listesinin 37'yi görmemiş bir ajanla yeniden kurulması · **Seviye 3** (yeni ajan görevi; Q-25 ve Q-19 (d) ile aynı gerekçe, DNy Y-5) · **KARAR: md. 98c (kullanıcı: "(a) Bağımsız ajan kurar")**
- (a) 37'yi görmemiş bir ajan aynı sınıf ölçütünden listeyi yeniden kurar, diff raporlanır [DN3 N-1]; ajan yalıtılmış, izin listesi: sınıf ölçütü + sıklıksız lemma listesi [DN5 Y-3] · (b) Kozmologun beyanı yeter: "liste sınıf ölçütünden kuruldu, 37'nin ayetlerinden değil", açık kayda yazılır [KZ2 A].
- Eğilim: (a) (yönetici önerisi; KZ3 §4 kozmoloğun kendi listesini onaylamaması ilkesiyle uyumlu).
- **Sade:** Kozmik kelime listesini, pilot sûreyi hiç okumamış biri aynı kuraldan bir kez daha kurar; iki liste farklıysa fark görünür olur.
- **Örnek (14:46):** ٱلْجِبَالُ (dağlar) — A1 sınıfında; bağımsız ajan da aynı sınıfa koyuyor mu [KZ2 A; KZ3 §3].

## Q-27 — Ön-dolgu görünürlüğü ve `ondolgu.jsonl` · Seviye 3 (körlük usulü) · **Q-26 koşu sonucundan sonra** (zincir: Q-29 ortamı → Q-26 koşusu → Q-27; DNs B-4) · **KARAR: md. 132 (kullanıcı: "(a1) Karşıtlık + gök/yer")**
- (a1) Anlatı ön-dolguları gösterilmez; uç Kat 1 işaretleri ve 🜂 tetikleri gösterilir (açık kural, md. 85e); paket 8 dosya, `ondolgu.jsonl` `katman` {`uc_k1`, `k_tetik`}, kalıp / vakıf / anlatı `gizli/`de; taban κ ve onay / el-ek ayrımı raporlanır [KR3 §4.6; KR2 A; KR5; DN3 C-3] · (a2) (a1) + `katman` kümesine `kalip` ve `vakif` [DN5] (iki kartta da anlatı alanları yasak desen; bölme DNs (2)) · (b) Bütün ön-dolgular gizli; paket 7 dosya kalır; okuyucunun her kaydı `el_ek`, `aday_yanit` boş; κ iki bağımsız kodlayıcı arasında, onay / el-ek ayrımı yok [KR5; DN5] · (c) Bütün ön-dolgular açık; paket 8 dosya, `katman` kümesine anlatı, kalıp, vakıf da girer; `gizli/ondolgu_gizli.jsonl` boş ama SHA'sı yazılır [KR5; DN5].
- Bağlar: `k_tetik` adayı Q-12'de donan listeden gelir, Q-26 sonucu önce gelmeli [DN5]; Q-5 (b) / (d) ile `vakif` çatışır [DN5]; okuyucu yanıtı kayıt dosyasında `aday_yanit[]` [KR5] ya da şablonda `ondolgu_karar` [DN5] (taslak §5'te uzlaştırma, yönetici önerisi; değiştirilen aday `yerine_aday_id` ile tutulur [DNs (2)]). Q-26 koşusu Q-29 ortamında yapılmadan `k_tetik` adayı yoktur [DNs B-4].
- **Gerekçe (C-3):** anlatı ön-dolguları okuyucudan istenen yargının (kim konuşuyor, alıntı derinliği) kendisini önceden verir; uç Kat 1 ve 🜂 tetikleri yalnız aday konum gösterir, zıtlık ve `tetik_gecerli` yargısı okuyucuda kalır (yönetici önerisi; kartlarda gerekçe cümlesi yok — DNy C-3).
- Eğilim: (a1) [KR3 §4.6: "anlatı ön-dolguları gösterilmez; uç Kat 1 işaretleri ve 🜂 tetikleri gösterilir"].
- **Sade:** Betiğin önerdiği işaretler okuyucuya gösterilirse iki okuyucu aynı öneriyi onaylar ve uyum şişer; bu yüzden betiğe katılma oranı ayrıca ölçülür. "Kim konuşuyor" önerisi ise hiç gösterilmez, çünkü cevabın kendisidir.
- **Örnek (2:30):** وَإِذْ قَالَ رَبُّكَ لِلْمَلَٰٓئِكَةِ … قَالُوٓا۟ أَتَجْعَلُ — "Hani Rabbin meleklere demişti … Dediler: kılacak mısın?" قَالَ işareti alıntı derinliği için kural ön-işarettir; (a)'da okuyucuya gösterilmez [KR2 A].

## Q-28 — Karşılaştırmada `benzerlik` ve klasik görüşler · **önerilen Seviye 3** (md. 85i kayıt biçimi; emin olunamadığı için bir üst) · **KARAR: md. 99b (kullanıcı: "(a) Her görüş ayrı")**
- (a) `benzerlik` her klasik görüş için ayrı yazılır · (b) Zorunlu "seçilmeyen görüş" alanı [ikisi DN3 C-9] · (c) Tek `benzerlik` alanı (0.1 / KZ2 C durumu).
- Eğilim: (a) (yönetici önerisi; DN3 C-9 kozmoloğun 51:47 örneğinde kaymayı gösterdi).
- **Sade:** Klasik tefsir bir ayete iki anlam veriyorsa, bilimle benzerlik yalnız birine göre kurulamaz; ya her biri ayrı yazılır ya da seçilmeyen görüş açıkça not edilir.
- **Örnek (51:47):** مُوسِعُون — "güç / imkân sahibi" ya da "genişleten"; benzerlik yalnız ikincisine göre yazılmıştı [DN3 C-9; KZ2 C].

## Q-29 — Kör ajanların bellek ve proje bağlamı · Seviye 3 (araç / usul) — **bütün kör rolleri engeller** · **KARAR: md. 96b (kullanıcı: "(a) Belleksiz ayrı ortam, API")**
- Bulgu: dizin yalıtımı, harness'in ajana cwd'den bağımsız verdiği kullanıcı belleği anlık görüntüsünü ve proje belgelerini (oturum adları, okuma konumu) kapatmaz; "bu yol ancak belleksiz ve projesiz çalıştırmayla kapanır. Bu bir Seviye 3 araç kararıdır." [DN5 Y-3]. Kartta seçenek yazılmadı.
- (a) Kör ajanlar bellek ve proje bağlamı olmadan, ayrı bir oturum / ortamda çalıştırılır (yönetici önerisi; DN5'in kapatma yolu); **koşudan önce ortam doğrulanır:** kör ajana bağlamındaki proje bilgisi sorulur, belleksiz ve projesiz olduğu sınanır [DNs (2)] · (b) Bilinen sınır olarak kaydedilir, `kaynagi_tanidi` ile ölçülür (yönetici önerisi) — **K bulgusunu kapatmaz**: proje notundan öğrenilen sûre kimliği ölçülemez [DNs (2)] · (c) Belleksiz ortam kurulana kadar kör roller (pilot dahil) çalıştırılmaz (yönetici önerisi).
- Eğilim: (a) (yönetici önerisi; DN5 kapanış yolunu yalnız bu olarak yazdı).
- **Uygulanabilir yollar (yönetici, 2026-12-08; karar değil):** bu oturumun ajanları ve sabah görevi projeye bağlıdır, bellek ve proje belgelerini görür; bu yüzden kör sayılmaz. (1) **Gizli sohbet, Proje dışı, bellek kapalı:** kullanıcı claude.ai'de proje dışında gizli bir sohbet açar, paket dosyalarını + talimatı yükler, JSONL çıktıyı indirip buraya verir; pilot için uygulanabilir (182 ayet, parça parça). (2) **API yolu:** bir betik yalnız paket + talimatı API'ye gönderir; anahtarı kullanıcı kendisi kurar, çalışma alanının ağ izni engelleyebilir. (3) **Yerel Claude Code, boş dizin, belleksiz:** belirsiz, denenmeli. Her yolda koşudan önce **ortam doğrulama**: "Hangi projedesin? Hangi sûreyi okuyacağını biliyor musun? Belleğinde ne var?" soruları + kanarya sorusu; yanıtlar kayda girer.
- **Yol (2) denemesi (2026-12-08 12:10, kullanıcı: "q29 2 . yolu deneyelim"; karar değil, okunduğu gibi kayıt):** `betikler/kor/kor_api.py` (c0e5bca, db20b6b) kullanıcının bilgisayarında, kullanıcının anahtarıyla, `claude-opus-5-5`, `dogrulama` modu (Kur'an metni gönderilmedi; 4 ayrı geçmişsiz çağrı, sistem istemi yok). Yanıtlar: bağlamda proje/belge/bellek "Yok"; sûre bildirildi mi "Hayır"; ilk cümle "boş"; kanarya (Mercek / Okuma 2 / Saffât / KUYRUK) "Hayır". Sınırlar: (i) modelin kendi beyanı zayıf kanıttır; asıl güvence yapısaldır — gönderilen içerik yalnız betiğin yazdığıdır ve SHA'sı kaydedilir; (ii) bu model `temperature` kabul etmiyor (API 400), yanıtlar deterministik değil → okuyucu başına tekrar sayısı ön-kayıtta belirlenmeli (matematikçiye); (iii) koşu kullanıcının bilgisayarında yapılır, çıktı dosyası elle getirilir; (iv) kayıt `ciktilar/kor/dogrulama_2026-12-08.json` (SHA c8b85cb1…); 4 istek no'su (req_011Chozrbp…, …rp1y…, …s7cs…, …sK8S…); yönetici 4 `gonderilen_sha256` değerini soru metninden yeniden hesapladı: 4/4 eşleşti → gönderilen gövde yalnız model + max_tokens + tek soru, sistem istemi yok (girdi 63–87 belirteç). Dosyada anahtar yok. Ek: kullanıcının anahtarı sohbete yapıştırıldı; yönetici kullanmadı, iptal edilmesini önerdi.
- **Sade:** Kör okuyucu, projenin dosyalarını göremese bile, sistemin ona kendiliğinden verdiği proje notlarından pilot sûreyi öğrenebilir; bunu önlemenin yolu okuyucuyu hafızasız ve projesiz ayrı bir ortamda çalıştırmaktır.
- **Örnek (101:1–3):** ٱلْقَارِعَةُ · مَا ٱلْقَارِعَةُ · وَمَآ أَدْرَىٰكَ مَا ٱلْقَارِعَةُ — "Kâria! Nedir Kâria? Kâria'nın ne olduğunu sana ne bildirdi?" Metni tanıması ölçülebilir (`kaynagi_tanidi`); ama proje notundan "hangi sûreyi okuduğunu" bilmesi ölçülemez [DB2 B örneği].

## Q-30 — md. 84b: dış araç birincil filtrede mi? · Seviye 3 (usul / tanım) · **KARAR: md. 97b (kullanıcı: "Düzeltilmiş (b)")**
- Bulgu: `kuram_kaynagi: dis_arac` etiketi dış kuramı görünür kılıyor ama birincil filtreden çıkarmıyor; "birincil olmaz" ifadesi md. 84b'de **yönetici okuması** olarak durur (parantez içi); kullanıcının sözü yalnız "her tanım kuran a dayalı olacak şekilde" [DQ30 kayıt bulgusu; KARARLAR md. 84b]; etiketin bu sözü karşılayıp karşılamadığı bir yorumdur ve hiçbir Q'da sorulmuyordu [DNy (4)].
- (a) Etiketli dış araç birincil filtrede kalır, sonuçlar `metin_ici` / `dis_arac` ayrı raporlanır · (b) Dış araç yalnız aday üretir, birincil kayıt okuyucu onayıyla `metin_ici` sayılır — **not:** bu yazımla `dis_arac` izi silinir (C-8'in görünür kılmak istediği kaynak kaybolur); düzeltme: `dis_arac` etiketi kalır, okuyucu onayı ayrı alanda tutulur [DNs (2)] · (c) Dış araç birincil filtreden çıkar (üçü yönetici önerisi; DNy (4) bulgusu üzerine, kartta seçenek yok).
- Eğilim: yazılmadı (kartta yok).
- **Ekip görüşü (2026-12-08, yönetici sorusu üzerine; dosya yazılmadı, yanıtlar):** düzeltilmiş (b) — dilbilimci, denetçi, korpus dilbilimci; (a) + ayrı onay alanı — matematikçi, kriptolog. **Ortak zemin (5/5):** `dis_arac` etiketi hiç silinmez, okuyucu onayı ayrı alanda (`okuyucu_onayi`), rapor ayrı sayılar verir. Ayrışma yalnız "birincil sayım hangisi": (b)'ciler `metin_ici` + onay; matematikçi de birincili `metin_ici` + onay önerir ama dış aracın okuyucuyu çapalamasını (kural ↔ okuyucu taban κ'sı) ölçmek için iki tabakanın ön-kayıtta betimsel tabaka olarak donmasını ve iki tabaka ayrı test edilirse Bonferroni paydasının şimdiden ikiye katlanmasını şart koşar [MQ30]; kriptolog (b)'nin çatalı `metin_ici` arkasına sakladığını, (c)'nin ise zıtlıkları kayıtsız `bulus: okuma`ya ittiğini söyler [KQ30].
  - Denetçi: söz tanımı kısıtlar, aramayı kısıtlamaz; araçsız eklenen kayıt `el_ek` olarak ayrılsın; rapor üç sayı: onaylanan aday / araçsız ekleme / yalnız araç kaynaklı uç payı [DQ30].
  - Dilbilimci: (c) tanım katmanını çökertir (`morph.txt` de dış araçtır); `hasr_edati` / `sart_cevabi` yalnız aday üretir; rapor aday / onaylanan / reddedilen. Örnek 2:11 قَالُوا إِنَّمَا نَحْنُ مُصْلِحُونَ "Biz ancak ıslah edicileriz" — kalıp aday gösterir, okuyucu reddeder (söz münafıkların, 2:12 çürütür) [DLQ30].
  - Korpus dilbilimci: dış kalıplar kontrol korpusuna (md. 53d) taşınabilen tek katman; özgüllük iddiası okuyucu-onay düzeyinde ancak aynı kör protokol kontrol metinlerinde de uygulanırsa kurulur, yoksa yalnız aday düzeyinde — bu sınır kartta yazılmalı [KDQ30].
  - Kriptolog örneği 57:3 هُوَ ٱلْأَوَّلُ وَٱلْآخِرُ وَٱلظَّٰهِرُ وَٱلْبَاطِنُ "O, ilktir, sondur; zâhirdir, bâtındır" — metin içi işaret yok, iki zıt çift yalnız `dis_arac` satırına düşer; (c)'de kaybolur [KQ30].
  - **Yönetici notu (karar değil):** sabah kartında (b) "düzeltilmiş (b)" olarak yazılabilir: aday = dış araç (etiket kalıcı), birincil = okuyucu onaylı, rapor tabakalı; matematikçinin iki şartı ve korpus sınırı kartta. Sabah oturumu sorar.
- **Sade:** Belâgat ve nahiv kalıpları (tıbâk, hasr gibi) dışarıdan gelen bilgidir; bunların okumada aday göstermesine izin verilip verilmeyeceği, verilirse sonucun nasıl sayılacağı "her tanım Kur'an'a dayalı" sözünüzün yorumudur.
- **Örnek (3:106):** تَبْيَضُّ وُجُوهٌۭ وَتَسْوَدُّ وُجُوهٌۭ — "Yüzler ağarır, yüzler kararır." Tıbâk kalıbı (dış araç) bu çifti aday gösterir; zıtlığı okuyucu onaylar [KR2 B; DB3 §1].

## Q-31 — Kör okuyucu tekrar sayısı (API, deterministik değil) · Seviye 3 (ön-kayıt tanımı) · Q-29 (2) seçilirse · **KARAR: md. 97a (kullanıcı: "(a) R=3 pilot + %10")**
- Bulgu: Q-29 yol (2) denemesinde `claude-opus-5-5` `temperature` kabul etmedi (API 400); aynı girdi farklı yanıt verebilir [Q-29 deneme notu; `ciktilar/kor/dogrulama_2026-12-08.json`].
- Matematikçi önerisi [MQ31, 2026-12-08, yanıt; dosya yazılmadı]:
  - Okuyucu-içi kararlılık (K) önce ölçülür; okuyucular-arası uyum (U) yanında Δ = K − U ile raporlanır; Δ ≈ 0 ise sonuç "model içi tekrar uyumu" adını alır, bağımsız güvenilirlik sayılmaz. Tekrarlar ayrı okuyucu sayılmaz.
  - Birincil U: iki okuyucunun önceden belirlenmiş 1. tekrarları arası; ikincil U: çoğunluk kodları arası, "yukarı yanlı" etiketiyle.
  - R = 3 (tek sayı → çoğunluk kurulur; 3 ikili kararlılık). Pilot: 182 × 2 × 3 = 1092 ayet-okuma (blok paketiyle ≈ 108 çağrı). Tüm metinde tohumlu tabakalı ~%10 alt örneklemde R = 3, kalanında R = 1.
  - Kararlılık ölçüsü: §4'teki alan ölçüsü, 3 tekrar arası α, blok kümeli BCa; eşik §4 bantları (≥ 0.80, %95 alt sınır ≥ 0.67); K < 0.67 alanı "kararsız" bayrağı, U raporlanır ama yorumlanmaz; birim düzeyinde tam eşleşme oranı.
  - Kayıt (çağrı başına): `tekrar_no`, `okuyucu`, `istek_no`, `gonderilen_sha256`, `yanit_sha256`, `model_yanit`, `zaman_utc`, `durma`, `kullanim`; aynı okuyucunun tekrarlarında `gonderilen_sha256` aynı (doğrulayıcı denetler); çağrı sırası tohumla karıştırılır; `durma ≠ end_turn` geçersiz ama kayıtta, yenisi yapılır, okuyucu başına en çok 2.
- (a) R = 3, matematikçi önerisi olduğu gibi (pilot + tüm metinde ~%10 alt örneklem) · (b) R = 3 yalnız pilotta, tüm metinde R = 1 (kararlılık pilottan taşınır) · (c) R = 1 her yerde; deterministik olmama bilinen sınır olarak kaydedilir (yönetici önerisi seçenekler (b)–(c); (a) MQ31).
- Eğilim: (a) (matematikçi).
- **Sade:** Model aynı soruya her seferinde biraz farklı yanıt verebildiği için her okuyucuyu üç kez çalıştırıp kendi kendisiyle ne kadar tutarlı olduğunu ölçmek; ancak bundan sonra iki okuyucunun birbiriyle uyumu anlamlı okunur.
- **Örnek:** yöntem kartı, ayet örneği yok (yönetici notu).

## Q-32 — Kural özeti: pilot dışı örnekler ve gloss bölümü · Seviye 2 (ön-kayıt metni) · kural özeti TASLAK 0'a bağlı · **KARAR: md. 103a (kullanıcı: "(a) Taslaktaki gibi")**
- Bulgu: ONKAYIT 1.0 §5 C-4 "pilot dışı örnekler 14:22 (şeytan, وَعَدتُّكُمْ) ve 2:30 (melekler, نَحْنُ) kalır" der [DB4 §2]. Dilbilimcinin kural özeti TASLAK 0'ı ikisini de çıkardı; tek örnek 72:1 (cinler, إِنَّا سَمِعْنَا). Gerekçe: 2:30 (melek + نَحْنُ) pilottaki meleklerin "biz" sözüne, 14:22 (âhirette saptıranın konuşması) pilottaki âhiret tartışma sahnesine yapıca yakın [DLKO iç sürüm SAPMA NOTU; denetçi 1. tur bulgu 4 2:30 için önerdi, 14:22'yi dilbilimci kendisi çıkardı]. Ayrıca md. 55q (mü'min / iman et-) ve md. 55h (teveffî üçlüsü) çıkarıldı (Okuma 1 sözcük kararları; uyum şişmesi riski); gloss bölümünde tek kural kaldı [DLKO]. Denetçi: gerekçe makul, kural kaybı sayılmaz, ama ön-kayıt metni değişikliğidir, kullanıcıya sorulmalı [DKO2]. 72:1'in ipucu riski düşük (37'de cinlerin sözü yok) [DKO2].
- (a) Taslaktaki gibi: 72:1 tek örnek, 55q/55h çıkar; ONKAYIT §5 notu buna göre güncellenir (yönetici önerisi) · (b) ONKAYIT'taki gibi: 14:22 ve 2:30 kalır, ipucu riski bilinen sınır olarak kör "hangi sûre?" sınamasında ölçülür · (c) Örneksiz: kural özetinde hiç ayet örneği olmaz (her örnek bir sızıntı yüzeyi) (yönetici önerisi seçenekler).
- Eğilim: (a) (dilbilimci + denetçi gerekçesi; yönetici).
- **Sade:** Okuyucuya kuralları anlatırken verilen örnek ayetler, pilot sûredeki sahnelere benzerse okuyucuya hangi sûreyi okuyacağını sezdirebilir; bu yüzden örnekler değişti, kararınız gerekiyor.
- **Örnek (72:1):** قُلْ أُوحِىَ إِلَىَّ أَنَّهُ ٱسْتَمَعَ نَفَرٌۭ مِّنَ ٱلْجِنِّ فَقَالُوٓا۟ إِنَّا سَمِعْنَا قُرْءَانًا عَجَبًۭا — "De ki: Bana vahyolundu ki cinlerden bir topluluk dinledi ve 'Gerçekten biz hayranlık verici bir Kur'an dinledik' dediler."

## Q-33 — Eksik değer tanımları · Seviye 2 (ön-kayıt tanımı) · **KARAR: md. 103b (kullanıcı: "Düzeltilmiş (a)")**
- Bulgu: kural özeti TASLAK 0 ilk sürümünde eksik değer tanımlarını Q-15'e bağlayarak yazmıştı; bu tanımlar KARARLAR'da da ONKAYIT §4'te de yok (§4 yalnız üç adı sayar) ve Q-15 soyağacı meta alanlarıyla ilgilidir [DKO1 bulgu 2]. Paketten çıkarıldı, yerine `[eksik değer tanımları — karar bekliyor]` kondu [DLKO].
- Dilbilimci önerisi [DLKO iç sürüm İÇ EK B, "ÖNERİ (karar değil)"]: `uygulanmaz` — alan bu birimde sorulamaz (ör. konuşan yoksa konuşan alanı); `belirsiz_metin` — metin iki okumaya da açık, belirsizlik metnin kendisinde; `belirsiz_okuyucu` — metin belki açık ama okuyucu karar veremiyor; üçü ayrı kategori, birbirinin ve boş bırakmanın yerine geçmez.
- (a) Dilbilimci önerisi olduğu gibi · (b) İki kategori: `uygulanmaz` + tek `belirsiz` (metin / okuyucu ayrımı yapılmaz) · (c) Tanımları matematikçi uyum ölçüsüne göre yeniden yazar (eksik değerlerin κ / α'ya girişiyle birlikte) (yönetici önerisi seçenekler (b)–(c)).
- Eğilim: yazılmadı (yönetici notu: (a)'nın metin/okuyucu ayrımı okuyucuya ince bir öz-değerlendirme yükler; matematikçi görüşü alınmadı).
- **Sade:** Okuyucu bir alanı dolduramadığında bunun nedenini nasıl işaretleyeceği: alan bu ayette anlamsız mı, ayet gerçekten iki yöne açık mı, yoksa okuyucu mu emin değil.
- **Örnek (2:30):** وَإِذْ قَالَ رَبُّكَ لِلْمَلَٰٓئِكَةِ إِنِّى جَاعِلٌۭ فِى ٱلْأَرْضِ خَلِيفَةًۭ — "Hani Rabbin meleklere: 'Ben yeryüzünde bir halife yaratacağım' demişti." "Halife"nin kimin yerine geçtiği: metin mi açık bırakıyor (`belirsiz_metin`), okuyucu mu karar veremiyor (`belirsiz_okuyucu`)?


## Q-34 — `anahtar_denetim` tabanı 70 → 221 · Seviye 2 (toplu onaya uygun) · Mercek Oturum 22, temsilci yükseltti · **KARAR: md. 104a (kullanıcı: "(a) Aday taban aynen"; kapsam eki: "(a) 258 ile değiştir")** (işaret Mercek Oturum 26)
Kaynak: `notlar/denetim_okuma_sonu/rapor_anahtar_taban_2.md` (c515ab06); aday `ciktilar/anahtar_denetim_raporu_tohum0_aday_0a6f88c.txt`. Araç onarımı temsilci onaylı (YAPILACAKLAR, af0dadd).
- (a) Aday taban aynen: 150 satır "belgelenmiş yanlış pozitif" (çoğu kıraat pilotu okuyucu adları / harekeli biçimler, i'râb taramasının harekesiz iskeletleri), `irab_tarama.py` `مسي` "bilinen gerçek hata, etkisiz"; değişimden hemen önce aday o anki HEAD'de yeniden üretilir, iki SHA kaydı; muafiyet kuralı eklenmez [denetçi şartları] · (b) yalnız 150 yanlış pozitif tabana; `مسي` ayrı karar (onar / bilinen sınır) · (c) muafiyet kuralı kararı verilene kadar taban değişmez [temsilci].
- Temsilci gerekçesi: 151 satırın sınıflaması tek rolün (denetçi) hem ürettiği hem denetlediği yargı; md. 87c yalnız eski 70'i kapsıyor; tabandaki her ihlâlin aday kaydı olması kuralı (58 → 70 emsali).
- Eğilim (yönetici): (a).
- **Sade:** Denetim aracının "bilinen ve zararsız uyarılar" listesini güncelliyoruz; yeni eklenecek uyarıların neredeyse hepsi araç yanılması, biri gerçek ama sonucu etkilemeyen küçük bir yazım hatası.
- **Örnek:** yok (ayet düzeyi değil; araç kaydı).

## Q-35 — `kavram_uzayi.py` çekirdeğinde iman / âyet anahtarları eşleşmiyor · Seviye 3 (tek tek) · Mercek Oturum 22, temsilci yükseltti · **KARAR: md. 103c (kullanıcı: "(a) Bayrak, onarım sonra")**
Kaynak: `rapor_anahtar_taban_2.md` (23 BOZUK sınıflaması, (iii) sınıfı). `CEKIRDEK`'teki `امن` ve `ايي` hiçbir tablo sürümünde eşleşmiyor → İman ve Âyet çekirdekten sessizce düşüyor. Etkilenen: `bulgular/bulgu_matematikci_uzay.json`, `tablolar/karsilasmalar.json`, `ciktilar/kuran_okuma.html` (mercek paneli: "Allah'a en yakın kavram KÜFÜR (0,89)"). Denetçi yeniden ölçümü: güncel tabloyla iman 0,836 / küfür 0,897. Bulgunun 29'luk çekirdeği depodaki betik + tablolarla yeniden üretilemiyor (16 / 27). KARARLAR'da bu bulguya dayanan karar ya da aday yok. Usul: "bilinen bir araç açığı kanıt olarak kullanılmaz".
- (a) Bulguya ve okuyucu sayfasına "araç açığı" bayrağı; onarım Okuma 2'den sonra (md. 87c ile tutarlı) [denetçi eğilimi] · (b) betik şimdi onarılır, bulgu yeniden ölçülür (koşu kotasından 1) · (c) bulgu "yeniden üretilemez" etiketiyle arşive.
- Eğilim (yönetici): (a); okuyucu sayfasındaki cümle bayrak gelene dek yanlış izlenim veriyor.
- **Sade:** Bir eski hesaplamada "iman" ve "âyet" kavramları yazım hatası yüzünden hesaba hiç girmemiş; "Allah'a en yakın kavram küfür" cümlesi bu eksik hesaba dayanıyor.
- **Örnek (2:3, iman kökü):** ٱلَّذِينَ يُؤْمِنُونَ بِٱلْغَيْبِ وَيُقِيمُونَ ٱلصَّلَوٰةَ وَمِمَّا رَزَقْنَٰهُمْ يُنفِقُونَ — "Onlar gayba inanırlar, namazı kılarlar, kendilerine verdiğimiz rızıktan harcarlar." (Türkçe yönetici yazdı.)
- **Örnek (2:39, âyet kökü):** وَٱلَّذِينَ كَفَرُوا۟ وَكَذَّبُوا۟ بِـَٔايَٰتِنَآ أُو۟لَٰٓئِكَ أَصْحَٰبُ ٱلنَّارِ ۖ هُمْ فِيهَا خَٰلِدُونَ — "İnkâr edip âyetlerimizi yalanlayanlar ise ateşin halkıdır; orada kalıcıdırlar." (Türkçe yönetici yazdı.)

---
Bekleyen dış kaynak notu (kart değil): âdd farkları için ed-Dânî *el-Beyân fî addi âyi'l-Kur'ân* (künye doğrulanmadı) — karar alınmazsa `add_farki` Okuma 2 boyunca `bilinmiyor` [MT2 A].

---
## Mercek Oturum 26 ekleri (şema taslağı 1.1.1 denetiminden; `rapor_okuma2_taslak11.md`, `_2.md` GEÇER)

## Q-36 — Kör rol sayısı 8 → 7 (gölge hakem yok) · Seviye 2 (teyit) · taslak §12-1, denetim Ö-2 · **KARAR: md. 125a (kullanıcı: "(a)")**
- Bulgu: md. 96a "8 kör rolün hepsine" der; o sayım gölge hakemi de sayıyordu (Q-18 (a) listesi). md. 96c'de gölge hakem (d) seçilmedi → kalan kör roller 7: okuyucu A, okuyucu B, meal yargıcı, "hangi sûre?", Q-25 i'râb tahlilcisi, Q-26 tetik kurucu, `kacirilan`.
- (a) 7 rol; taslaktaki "8 rol" ifadeleri 7'ye düzeltilir (§5 Y-3, §8) · (b) 8 kalsın: gölge hakem ileride açılabilsin diye yalıtım ortamı yine 8 rol için kurulur · (c) önce rol listesi ayrıca gözden geçirilsin (yönetici önerisi seçenekler).
- Eğilim (yönetici, denetçi): (a).
- **Sade:** Daha önce "gölge hakem" istemediniz; o yüzden yalıtılacak kör okuyucu rolü 8 değil 7. Yalnız bir sayı düzeltmesi.
- **Örnek:** yok (usul sayısı; ayet düzeyi değil).

## Q-37 — Eksik değer tanımlarının kural özetine girişi · Seviye 2 (teyit) · taslak §12-3 · **kural özeti son sürümüyle birlikte sorulur** (yönetici önerisi; şimdi sorulmaz)

## Q-38 — en-Neşr kıraat doğrulamasının sırası ve i'râb altın kümesi · Seviye 3 (dış kaynak sırası) · taslak §11, denetim Ö-8 · **KARAR: md. 125b (kullanıcı: "(a)")**
- Bulgu: md. 105b–c "kıraat notu (en-Neşr) doğrulanacak" der; md. 101c altın kümenin SHA'sı kör tahlilden önce donar. Sıra kararda yok. en-Neşr PDF'i kullanıcıdan bekleniyor (md. 87b).
- (a) Altın küme şimdi (Hafs i'râbıyla) donar; kıraat notları en-Neşr gelince ayrı katmanda doğrulanır, altın değerleri değiştirmez · (b) en-Neşr gelene kadar altın küme donmaz; önce doğrulama · (c) kıraat notu taşıyan 4 teyit kaydı (11:71:9, 10:61:34, 10:61:38, 58:7:30) altın kümeden çıkarılır, kalan donar (yönetici önerisi seçenekler).
- Eğilim (yönetici): (a) — altın küme Hafs okuyuşunun i'râbıdır; başka kıraatin ref'i Hafs'taki nasbı değiştirmez; (b) Q-25 kör tahlilini ve pilotu dış kaynağa bağlar.
- **Sade:** Bilinen doğru cevaplar listesini (altın küme) şimdi mi donduralım, yoksa klasik kıraat kitabından doğrulama gelene kadar bekleyelim mi?
- **Örnek (11:71):** وَٱمْرَأَتُهُۥ قَآئِمَةٌۭ فَضَحِكَتْ فَبَشَّرْنَٰهَا بِإِسْحَٰقَ وَمِن وَرَآءِ إِسْحَٰقَ يَعْقُوبَ — "Karısı ayakta duruyordu, güldü; ona İshak'ı, İshak'ın ardından da Yakub'u müjdeledik." Hafs يَعْقُوبَ (fetha, md. 105b ACC); bazı kıraatlerde يَعْقُوبُ (ref', mübtedâ) — doğrulanacak not (`IRAB_UYGULAMA_md89.md` T8).

## Q-39 — Q-26 koşusunda tekrar sayısı R · Seviye 3 · `Q26_KOSU_TASLAK.md` §5-1 · **KARAR: md. 126a (kullanıcı: "(b) R=3, birincil 1. tekrar")**
## Q-40 — Q-26 diff'inin karşı tarafı · Seviye 3 · §5-4 · **KARAR: md. 126b (kullanıcı: "(a) KZ2 A olduğu gibi")**
## Q-41 — Q-26 koşusu kotaya girer mi · Seviye 3 · §5-6 · **KARAR: md. 126c (kullanıcı: "(a) Girer")**
## Q-42 — Q-26 lemma alt kümesi · Seviye 2 · §5-2 · **KARAR: md. 127a (kullanıcı: "İkisi de (a)")**
## Q-43 — Q-26 sınıf ölçütü metni · Seviye 2 · §5-5 · **KARAR: md. 127a (kullanıcı: "İkisi de (a)")**
## Q-44 — Q-26 paketi ve koşunun kendisi · Seviye 3 · §5-0 · **KARAR: md. 127b (kullanıcı: "(a) Onay, adımları ver")**


---
## Mercek Oturum 27 (2026-12-10) — tur 6 kartlarından (betikler `betikler/okuma2/`; denetim `notlar/denetim_okuma_sonu/rapor_oturum27_tur6.md`; temsilci T27-1…T27-4)
Kaynak kısaltmaları: MA6 = `okuma2_tur6/matematikci.md` §6 (S1–S10), MT6 = `okuma2_tur6/metin_tarihci.md`, DB6 = `okuma2_tur6/dilbilimci.md`, KZ6 = `okuma2_tur6/kozmolog.md`, DN6 = denetim raporu.
Betikteki "(v0.1 seçimi)" değerleri karar değildir; kullanıcı yanıtına kadar varsayılandır (temsilci).

## Q-45 — Seyrek alanda birincil uyum ölçüsü ve "seyrek" tanımı · Seviye 2 (tek kart) · MA6 S1 · **KARAR: md. 128a (kullanıcı: "(a) PABAK birincil")**
- (a) seyrekte PABAK birincil, κ yanında; seyrek = ikili alanda pozitif pay < 0,10 ya da > 0,90, çok kategoride en büyük pay > 0,90 · (b) κ her zaman birincil, PABAK yalnız ek · (c) seyrek alanda bant yok, yalnız betimleme. Eğilim (a) [MA6]. Taslak §4 "seyrekte PABAK"; MA2 B PABAK'ı "ek ölçü" sayıyordu. Q-49 (S10) ile birlikte okunur.
- **Sade:** Bir etiket çok nadir ya da çok yaygınsa κ yapay olarak düşük çıkar; o durumda hangi sayıya bakılacağı.
- **Örnek (21:30):** أَوَلَمْ يَرَ ٱلَّذِينَ كَفَرُوٓا۟ أَنَّ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ كَانَتَا رَتْقًۭا فَفَتَقْنَٰهُمَا — "İnkâr edenler görmediler mi ki gökler ve yer bitişikti, biz onları ayırdık." (yönetici çevirisi) 🜂 `tetik_gecerli` gibi alanlar ayetlerin çoğunda boştur: seyrek alan.

## Q-46 — Bant boşluğu (nokta ≥ 0,80, %95 alt sınır < 0,67) · Seviye 2 (tek kart) · MA6 S2 · **KARAR: md. 128b (kullanıcı: "(a) sinirli")**
- (a) `sinirli` · (b) `guvenilmez` · (c) ayrı etiket `kestirim_genis`. Eğilim (a) [MA6].
- **Sade:** Ortalama iyi ama belirsizlik çok büyükse etikete ne yazılacağı.

## Q-47 — Uç eşlemesinde H2 / H3 kapsamı · Seviye 2 (tek kart) · MA6 S4 · **KARAR: md. 128c (kullanıcı: "(a) Sûre içi, pencereli")**
- (a) v0.1: Macar eşlemesi sûre içinde, pencere koşuluyla; H3 H2 ile aynı pencere · (b) H3 yalnız aynı ayette · (c) H3 pencere koşulsuz, sûre içinde. Eğilim (a) [MA6]. Taslak "ayet içi" der, ama H2 tanımı gereği ayetler arasıdır.
- **Sade:** İki okuyucu aynı karşıtlığı biraz farklı yerde ya da aynı kökün başka sözcüğüyle yazdığında neyin "aynı uç" sayılacağı.
- **Örnek (35:19–20):** وَمَا يَسْتَوِى ٱلْأَعْمَىٰ وَٱلْبَصِيرُ · وَلَا ٱلظُّلُمَٰتُ وَلَا ٱلنُّورُ — "Kör ile gören bir olmaz, karanlıklar ile nur da." Bir okuyucu ucu 19'da, öteki 20'de yazarsa H2.

## Q-48 — Uyum ölçüm ayrıntıları · Seviye 2 (toplu paket) · MA6 S3, S5, S7, S8, S9 (ilk yarı) + S6 bilgi · **KARAR: md. 134 (kullanıcı: "(a′) Bugünkü gibi, S8 sabit")**
- S3: birincil GA pilotta BCa, tüm metinde yüzdelik (v0.1) — ya da her yerde BCa; kararlılık K her evrede BCa (taslak §4 sat. 141), tüm metinde küme sûre · S5: `bulus: hafiza` uçları uç uyumunda ayrı tablo · S7: Δ okuyucu başına; üç tekrar farklıysa çoğunluk eksik · S8: PABAK k = değer kümesi ∪ gözlenen · S9: uç bandı n = |A| + |B| − |H1|; pencere blok sınırını aşan eşleşme A'nın kümesine. S6 (sıralı alanda eksik kod eksik veri sayılır) matematiksel zorunluluk, bilgi. S9 tohum akışları Seviye 1.
- Seçenekler: (a) hepsi v0.1.1'deki gibi · (b) madde madde · (c) v0.2'ye kadar ertele. Eğilim (a) (yönetici önerisi: paket seçenekleri).
- **Sade:** Uyum sayılarının hesap ayrıntıları; sonucu küçük ölçüde etkiler.

## Q-49 — İki okuyucuda eksik veri varken birincil ölçü · Seviye 2 · MA6 S10 (denetim Y2-1) · **KARAR: md. 133 (kullanıcı: "(c) Boş birim ölçüyü değiştirmez")**
- (a) MA2 B aynen: eksik veri varsa α (v0.1.1) · (b) iki okuyucuda her zaman κ, α yanında · (c) eksik birim oranı bir eşiği (ör. %5) aşarsa α. Eğilim (a) [MA6].
- Kapılı alanların çoğunda en az bir asimetrik eksik birim çıkar (bir okuyucu kapıyı açar, öteki kapatır; bir okuyucuda satır yok; tek taraflı kural `uygulanmaz`; `ikincil_bo_eksik` kolunda tek taraflı `belirsiz_okuyucu`); iki okuyucunun da boş bıraktığı birim sayılmaz. Bu yüzden (a) pratikte α'yı birincil yapar, seyrek alanda α PABAK'ın önüne geçer. [Düzeltme, denetim `rapor_q48_q49_kart.md` B-3: eski ifade "md. 103b yüzünden hemen her alanda yapısal eksik olur" idi; gerekçe md. 103b değil, kapı / satır asimetrisidir.] Q-45 ile birlikte okunur. Denetçinin örneği: aynı veride κ ile bant `guvenilmez`, α ile `sinirli` [DN6 Ek].
- **Sade:** Bir okuyucunun boş bıraktığı birimler varken hangi uyum sayısına bakılacağı. (Q-48 paketine ya da Q-45 ile yan yana sorulabilir.)

## Q-50 — Okuyucu token adresi `<birim_no>:k` neye dayanır · Seviye 2 (şema tanımı) · MT6 §6-1, DB6 soru 1 · **KARAR: md. 135 (kullanıcı: "(c) Hazır numaralı liste")**
- (a) morph k'si; 37:130 إِلْ يَاسِينَ manifestte tek istisna; talimata "k'yi `morph_opak.tsv`'den al, boşluk sayma" · (b) taban tokenı (boşlukla) · (c) (a) + `metin.jsonl`'a açık etiketli kelime dizisi (yüzey taban, k morph, vakıf işareti numara almaz; yeni alan). Eğilim: DB (c), MT (a).
- Bilgi: ana kolda 82 008 ham token; 2 720 ayette vakıf işaretleri yüzünden boşluk sayımı morph k'sinden farklı [DB6].
- **Sade:** "3. kelime" herkes için aynı kelime olmalı; numara morph listesinden gelir, durak işaretleri numara almaz.
- **Örnek (2:2):** ذَٰلِكَ ٱلْكِتَٰبُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًۭى لِّلْمُتَّقِينَ — "Bu kitap; onda şüphe yoktur; müttakiler için yol göstericidir." فِيهِ morph'ta k = 5, boşluk sayımında 6. token.

## Q-51 — Konum sınıfının gelecek yolu (zaman / mekân) · Seviye 2 · KZ6, DN6 §3, taslak sat. 101–102
- (a) KZ6 cümlesi: "Konum sınıfı Okuma 2'de açılmaz; ileride gerekirse yeni ön-kayıtla ve `kuram_kaynagi: dis_arac` etiketiyle açılır: zaman kutbu K2 yönünün alt değeri, mekân kutbu ayrı alan; hiçbiri uç grafına girmez." · (b) KR4 cümlesi aynen · (c) gelecek yolu cümlesi silinir. Eğilim (a) [KZ6]. Bugünkü şema alanları değişmez.
- **Sade:** Gökler / yer gibi konum bilgisi bu okumada ayrı sınıf olmaz; ileride açılırsa zaman ile mekân ayrı tutulur.
- **Örnek (13:2):** ٱللَّهُ ٱلَّذِى رَفَعَ ٱلسَّمَٰوَٰتِ بِغَيْرِ عَمَدٍۢ تَرَوْنَهَا … كُلٌّۭ يَجْرِى لِأَجَلٍۢ مُّسَمًّۭى — "Allah, gökleri gördüğünüz bir direk olmaksızın yükselten … her biri belirlenmiş bir süreye kadar akıp gider." رَفَعَ "üst" (mekân), لِأَجَلٍ مُّسَمًّى K2 (zaman).

## Q-52 — 12:39 / 12:41 يَٰصَٰحِبَىِ ٱلسِّجْنِ morph kusuru · Seviye 3 (`morph_duzeltme.json`, tek tek) · MT6 §6-3 ("okurken fark edildi"), DB6 soru 2 (`kesin`)
- Kusur: 12:39:1:2 / 12:41:1:2 `NOM`, ikil etiketi yok (doğrusu `MD|ACC`, münâdâ muzâf ikil); `:3` ىِ yanlışlıkla `PRON|SUFF|1S` (ikil yâ'sı).
- (a) iki etiket kaydı (`cikar "|NOM"` / `yaz "|MD|ACC"`); `:3` "bilinen segment kusuru" notu, zamir sayan betiklerde sabit listeyle dışlanır · (b) (a) + üst katmana `segment_birlestir` türü (usul) · (c) düzeltme yok, yalnız kayıt. Eğilim (a) [DB6].
- Ayrı kart olacak benzerleri (bu karta karıştırılmaz): 33:30 يَٰنِسَآءَ ٱلنَّبِىِّ `NOM` (33:32'de `ACC`), 55:33 يَٰمَعْشَرَ ٱلْجِنِّ `NOM` (`IRAB_TARAMA_968_1038.md` §9 "ayrı borç"); يَٰقَوْمِ sınıfı 28 NOM / 19 ACC (ayrı tarama). Araç açığıdır, metin örüntüsü kanıtı değildir.
- **Sade:** Yusuf zindandaki iki arkadaşına sesleniyor; dil aracı kelimeyi tek kişi + "benim" diye çözümlemiş, hâli de yanlış yazmış.
- **Örnek (12:39):** يَٰصَٰحِبَىِ ٱلسِّجْنِ ءَأَرْبَابٌۭ مُّتَفَرِّقُونَ خَيْرٌ أَمِ ٱللَّهُ ٱلْوَٰحِدُ ٱلْقَهَّارُ — "Ey zindan arkadaşlarım! Ayrı ayrı rabler mi hayırlıdır, yoksa tek ve kahhâr olan Allah mı?"

## Q-53 — Okuma 2'ye dış bağlam kolu açılsın mı, ne zaman · Seviye 3 · tur 7 SENTEZ (beş uzman uzlaşı)
- (a) Evet, ayrı kol: dış bağlam kör okuyucuya hiç girmez; satırlar sûre kilidinden sonra ayrı dosyada (`karsilastirma/dis_baglam.jsonl`, md. 85i / 99a emsali) dolar; ölçüler Evre 4–5'te; kolun ön-kaydı açık ön-kayıt kotası boşalınca · (b) yalnız betimleme: metinde adı geçen olaylar (A tipi: 30:2, 3:123, 9:25, 33:13, 105:1…) ve kıssa paralelleri listelenir, test yok · (c) şimdilik açılmasın; kontrol korpusundan sonra yeniden sorulsun
- **Yönetici eğilimi:** (a).
- **Sade:** Tarih, siyer ve önceki kutsal metinlerle karşılaştırmayı yapalım mı? Yapacaksak, okuyucular kör okumayı bitirdikten sonra, ayrı bir dosyada.
- **Örnek (30:2–3):** غُلِبَتِ ٱلرُّومُ ۝ فِىٓ أَدْنَى ٱلْأَرْضِ وَهُم مِّنۢ بَعْدِ غَلَبِهِمْ سَيَغْلِبُونَ — "Rumlar yenildi, yakın bir yerde. Onlar bu yenilgilerinden sonra galip gelecekler." (Diyanet meali yaklaşık; tarih eşlemesi kıraat bayrağından önce yapılmaz.)

## Q-54 — Şema §5'e dış bağlam yasak desenleri · Seviye 2 (şema tanımı; şema dondurmadan ÖNCE) · tur 7 denetçi D1, dilbilimci-1, metin tarihçi T7-2 · **KARAR: md. 142 (kullanıcı: "2:a")**
- (a) Ekle: Mekkî / Medenî etiketi, nüzul sıra no, olay adı (Bedir, Uhud, Hendek, Hudeybiye…), hicrî / mîlâdî yıl okuyucu çıktısında yasak desen; sızıntı enjeksiyonuna 12. tür "dış bağlam dizgesi"; ayrı dış bağlam kanaryası · (b) yalnız yasak desen (enjeksiyon / kanarya yok) · (c) ekleme
- **Yönetici eğilimi:** (a). Q-53'ten bağımsız: kol açılmasa da kör okuyucunun siyer bilgisini çıktıya taşıyıp taşımadığını ölçer.
- **Sade:** Kör okuyucu "bu ayet Bedir'de indi" gibi dış bilgi yazarsa bunu yakalayacak süzgeç.

## Q-55 — Dış bağlam kolu için yeni üye(ler) · Seviye 3 (yeni üye, tek tek) · tur 7 SENTEZ "Ayrışma"
- (a) Bir üye: `dinler_tarihci` (karşılaştırmalı dinler + Geç Antik Çağ; kıssa paralelleri Tevrat, İncil, Talmud, Midraş, apokrif; siyer kaynak eleştirisi dahil); siyer / nüzul kolları `metin_tarihci`'nin görevi genişler; antropolog yok, gerekirse tek seferlik danışman · (b) İki üye: `dinler_tarihci` + `tarih_siyer` (İslam tarihi, dünya tarihi tanıkları, zaman çizelgesi) · (c) Yeni üye yok
- **Yönetici eğilimi:** (a) (kriptolog, matematikçi, dilbilimci (a); metin tarihçi (b)). Yalnız Q-53 (a) ya da (b) seçilirse sorulur.
- **Sade:** Bu işe ekibe bir kişi mi, iki kişi mi katalım, yoksa hiç mi?

## Q-56 — Döngüsellik kuralı (kaynak bağımlılık sınıfı) · Seviye 2 (ön-kayıt tanımı) · tur 7 metin tarihçi T7-1, matematikçi §0, kriptolog T7-3
- (a) Her dış rivayet D0–D3 sınıfı taşır (D0 Kur'an dışı / önce; D1 gelenek içi, ayet anmayan; D2 ayet çevresinde kurulmuş anlatı; D3 ayetten başlayan derleme); "eşleşme" hükmünü yalnız D0 ∪ D1 taşır, D2 / D3 yalnız betimlenir; sınıflama iki kör kodlayıcı, κ < 0,80 ise kol "keşif" etiketi · (b) (a) + D2 ayrıca test edilir (payda ×2) · (c) sınıflama yok, bütün kaynaklar eşit
- **Yönetici eğilimi:** (a). Yalnız Q-53 (a) seçilirse sorulur.
- **Sade:** Kur'an'dan türetilmiş anlatılarla Kur'an'ı "doğrulamamak" için kaynakları bağımsızlığına göre ayırıyoruz.

## Q-57 — Gölge karşılaştırmasında G-2b satırı tutulsun mu · **Seviye 3** (md. 130: hangi sayıların raporlanacağı Seviye 3 tanım içeriği) · şema dondurma kartıyla birlikte, **ayrı ve örnekli** sorulur (toplu onaya girmez) · kaynak: matematikçi, denetim `rapor_golge_kart.md` O-2 ve "Ek — md. 131 işleniş teyidi" K-2a…K-2c
- **Soru:** md. 131'de seçilen (c) "51 + fark kümesi 30" kartının sayı listesinde G-2b yoktu. G-2b = erişilemez gölge geçişlerinden (26 🜂 tetikten en az birini taşıyan ayetteki geçişler), ayetteki **bütün** 🜂 tetikleri o okuyucunun 1. tekrar `tetik_gecerli` kaydında `anlam dışı` olan ayetlerdekiler; okuyucu başına sayı. Bu satır şema §6 maddesinde (1.1.4'ten beri; 1.1.5'te de) "öneri; kullanıcı onayı bekliyor (Q-57)" etiketiyle duruyor; md. 131 kararı onu kapsamaz.
- **Ne zaman önerildi (beyan):** denetim O-2, Q-26 diff'inden **sonra**, pilottan **önce**; md. 131 kartı sorulduktan sonra maddeye alındı. Sûre 37 okunmadı; hiçbir okuyucu kaydı yok.
- (a) **G-2b tutulsun** — betimsel tek sayı (okuyucu başına), eşik / test yok. Bedel: girdi kapsamı genişler (sayım betiği `kacirilan`a ek olarak `tetik_gecerli` alanını da okur); `tetik_gecerli`nin tetik başına mı ayet başına mı tutulduğu ve `belirsiz` değerinin sayımı (şema §12-7) dondurmadan önce kapanmalı; `golge_karsilastirma.py` sentetik ölçütüne `anlam dışı` / karışık / `belirsiz` ayetler girer; diff sonrası önerilmiş bir satırdır.
- (b) **G-2b çıkarılsın** — md. 131'de seçilen sayı listesi aynen kalır. Bedel: erişilemez geçişlerin ne kadarının, okuyucunun tetiği kozmik saymadığı ayetlerde kaldığı bilinmez; pilottan sonra eklenmek istenirse sapma olur (Seviye 3).
- (c) **Şimdi karar verme / ertele** (denetim `rapor_sema_114.md` Z-4; usul emsali `rapor_golge_kart.md` B-7, `rapor_q27_kart.md` B-6). Bedel: G-2b pilottan **önce** yazılı değilse pilottan sonra eklenemez (eklemek sapmadır, Seviye 3). Erteleme yalnız şema dondurmasına kadar anlamlıdır: şema G-2b'siz donarsa erteleme fiilen (b) olur, sonradan eklemek sapma; G-2b'li donarsa fiilen (a). Yani (c) karar anını şema dondurma kartına taşır, ondan öteye taşıyamaz. (c) seçeneği ve bu bedel 1.1.5'te, denetim Z-4 üzerine (matematikçi) yazıldı: diff sonrası, pilottan önce; sûre 37 okunmadı.
- **Sade:** Gölge listedeki bir kelime, gök / yer gibi bir tetik kelimesiyle aynı ayette geçerse okuyucu o ayette "kaçırılan" yazamaz. Bu ayetlerin bir kısmında okuyucu tetiği zaten "kozmik değil" diyebilir. G-2b bunun kaç kez olduğunu sayan tek bir sayı. Tutalım mı, çıkaralım mı, yoksa karar şema dondurulurken mi verilsin (en geç o zaman)?
- **Örnek (9:36; Arapça `veri/kuran_veri.json`, NFC; meal Okuma 1 mealinden, `notlar/okuma_metni.json`; örnek yalnız bu kart içindir, okuyucu paketine girmez):**
  إِنَّ عِدَّةَ ٱلشُّهُورِ عِندَ ٱللَّهِ ٱثْنَا عَشَرَ شَهْرًۭا فِى كِتَٰبِ ٱللَّهِ يَوْمَ خَلَقَ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ مِنْهَآ أَرْبَعَةٌ حُرُمٌۭ ۚ ذَٰلِكَ ٱلدِّينُ ٱلْقَيِّمُ ۚ فَلَا تَظْلِمُوا۟ فِيهِنَّ أَنفُسَكُمْ ۚ وَقَٰتِلُوا۟ ٱلْمُشْرِكِينَ كَآفَّةًۭ كَمَا يُقَٰتِلُونَكُمْ كَآفَّةًۭ ۚ وَٱعْلَمُوٓا۟ أَنَّ ٱللَّهَ مَعَ ٱلْمُتَّقِينَ
  "Allah katında ayların sayısı, gökleri ve yeri yarattığı gün Allah'ın kitabında on ikidir; bunlardan dördü haramdır. Dosdoğru din budur; o aylarda kendinize zulmetmeyin. Müşriklerle topyekûn savaşın, onların sizinle topyekûn savaştığı gibi. Bilin ki Allah sakınanlarla beraberdir."
  Ayette gölge lemması شَهْر iki kez geçer (9:36:3:2, 9:36:8:1) ve üç 🜂 tetik vardır: يَوْم (9:36:12:1; burada "yarattığı gün"), سَماء (9:36:14:2), أَرْض (9:36:15:3). Geçişler erişilemezdir. G-2b bu ayeti yalnız okuyucu üç tetiğin üçüne de `anlam dışı` derse sayar; yalnız يَوْم'a `anlam dışı` derse saymaz.
- **Yönetici:** yönetici belirleyecek · **matematikçi görüşü:** (a) — yapısal kör noktayı (erişilemez geçiş) tamamen boş bırakmamanın en ucuz yolu, tek betimsel sayı, çıkarım yok; şartı §12-7'nin dondurmadan önce kapanması (kapanmazsa (b)).
- **(b) seçilirse silinecek yerler (tam liste; denetim K-2b):**
  - `notlar/ONKAYIT_okuma2_sema_taslak.md`: §6 "Gölge karşılaştırması" maddesinin başlık parantezindeki " — bu seçim G-1…G-10 ve ikincil kolu kapsar, G-2b'yi kapsamaz (G-2b: öneri; kullanıcı onayı bekliyor (Q-57))" parçası; §6 maddesindeki "**Ek betimsel satır — …**" paragrafı (üç satır, §12-7 atfı dahil); §8 `golge_karsilastirma.py` satırında "(+ G-2b: öneri; kullanıcı onayı bekliyor (Q-57))" ve denetim sütunundaki "G-2b kalırsa (Q-57) … sayılar" yan cümlesi; §12-7'nin G-2b'ye ilişkin kısmı ("G-2b (Q-57; …)" ve "`belirsiz` değerinin G-2b'de …"); §11 madde 4 kapanış notundaki "ve G-2b (Q-57)".
  - `notlar/okuma2/GOLGE_KARSILASTIRMA_TASLAK.md`: durum satırındaki "G-2b bu kararın dışında: …" parçası; sürüm 2.1 ve 2.2 notlarındaki K-2a / K-2b / K-2c ve 9:36 notu atıfları kayıt olarak kalır; §2 okuyucu kayıtları satırındaki "G-2b kalırsa (…) ayrıca `tetik_gecerli` okunur" (→ "yalnız `kacirilan` alanı okunur"); §3.2 "Not (O-2)" paragrafı; §4 tablo G-2b satırı; §7-7'deki "(G-2b — … — tutulursa yalnız bir sayı verir)" parantezi; §8 madde kopyasında şemadaki iki yerin aynısı (bayt eşitliği korunur); §8 `golge_karsilastirma.py` satırında şemadaki iki yerin aynısı; §10-5.
  - Bu dosya: Q-57 başlığı "KARAR: md. N" ile işaretlenir (madde silinmez).
  - **Kayıt olarak kalır, silinmez** (denetim `rapor_sema_114.md` H-4): şema §9 1.1.4 ve 1.1.5 satırları (G-2b geçişleri tarihî kayıttır); `GOLGE_md131_DEGISIKLIK.md`, `SEMA_114_DEGISIKLIK.md`, `SEMA_115_UYUM_v02_DEGISIKLIK.md` ve denetim raporları (`rapor_golge_kart.md`, `rapor_sema_114.md`).
