# Ön-kayıt — T2 U08 ailesi: fâsıla sınıfı dizisi (adaylar 7, 114, 427, 466, 509, 1018, 1042)

## §0 Durum

**Durum:** SÜRÜM 6 (md. 66x–z, 67) — DONDURMAYA HAZIR (2026-12-07). DONDURULMADI. Gerçek veride ölçüm yapılmadı; betikler yazıldı ve
yalnız yapay kipte koşuldu (`notlar/U08_BETIK_RAPORU.md`); betik denetimi (`rapor_U08_betik.md`, KOŞULLU GEÇER) md. 67 ile işlendi. Sürüm 0'ın 23 açık
noktası md. 66i–p ile (§11), sürüm 1'in 9 açığı md. 66q ile (§12), sürüm 2'nin 3 açığı md. 66r ile (§13) kapandı. Sürüm 3'ün denetimi
(`notlar/denetim_okuma_sonu/rapor_U08_onkayit.md`, KOŞULLU GEÇER) md. 66s, 66t, 66u ile işlendi (§13.1). Sürüm 4 açığı S4-1 md. 66v ile kapandı (§14); yeniden denetim `rapor_U08_onkayit_2.md` Y1, Y2 işlendi; Y3 md. 66w ile kapandı. Açık nokta yok — betik aşamasına hazır. Sürüm 5: betik raporunun 1018 null bulgusu md. 66x–y ile, betik AÇIK 1–8 md. 66z ile kapandı (§15).
Sıra (md. 66 son bent, md. 67): sürüm 4 → yeniden denetim → betik (yapay kip) → 1018 null düzeltmesi (md. 66x–y) → betik denetimi →
md. 67 düzeltmeleri (sürüm 6) → **denetçi kısa teyit → dondurma (Seviye 3) → tek koşu (Seviye 3)**. Şu an: denetçi kısa teyidi bekleniyor.
**Etiket:** T2 aday havuzu toplu testi (md. 56b); her aday global paydaya (1040) zaten sayılıdır, bu ön-kayıt paydayı değiştirmez.
**Ana testler (md. 66i):** 7, 114, 509, 1018, 1042 — beş ana p. **427 ve 466:** ana testsiz, yalnız betimleme; raporda "koşulmadı";
doğrulama yeri kontrol korpusu (md. 53d).
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 27(13), 27(14) · 28g · 29e(2) · 29(f) · 56a–h · 57(1)–(3) · 65 · 66a, b, d–z.
md. 66c bu metnin yazarı tarafından içerik olarak KULLANILMADI (bkz. §6.0 ve aşağıdaki körlük notu).
**Girdi belgeleri (yalnız belge; veri açılmadı):** `tablolar/t2_tur/kume/U.json` (U08) · `tablolar/t2_triyaj.json` (7, 114, 427, 466,
509, 1018 uyum taslakları) · `tablolar/t2_t3_ekleri.json` (1042) · `bulgular/aday_bulgular.json` (yedi adayın keşif kayıtları; ayrıca 413) ·
`betikler/defter.py` (yalnız `kafiye()` tanımı ve çağrı yeri, satır 51–61, 79–81, 100; md. 66u C12).
**Öncelik kuralı:** Karar defteri, triyaj taslağından ve aday kaydından önce gelir. Taslakla karar çeliştiğinde karar uygulanır;
fark ilgili bölümde "taslaktan fark" diye yazılır. Sürüm 0'daki [AÇIK-n] işaretleri (md. 66i–p) ve sürüm 1'deki [YENİ-n]
işaretleri (md. 66q) ve sürüm 2'deki [S2-n] işaretleri (md. 66r) ilgili karar maddesiyle değiştirildi.

**Körlük notu (taslak yazarı, 2026-12-06).** Taslak yazarı (matematikçi ajanı) KARARLAR md. 65–66'yı tek bir satır aralığı
komutuyla ekrana basarken md. 66(c) bendini de istemeden görüntüledi (talimat bu bendi okumamaktı). Bu bendin içeriği bu metnin
hiçbir tanımında, eşiğinde ya da §11 eğiliminde kullanılmadı; 509 bölümündeki her tanım md. 66b, d, g, h ve uyum taslağından aynen
aktarıldı. Olay md. 66i'den sonraki notta kayıtlı; dondurmadan önce denetçi 509 bölümünü md. 66 ile satır satır karşılaştırır.
509'un körlük notu (md. 66c) yönetici tarafından §6.0'a eklendi; sürüm 2, 3 ve 4'ü hazırlayan yazar §6.0'ı okumadı ve değiştirmedi (değişiklikler §6.0'ı açmayan betikle, bölümün parmak izi
önce / sonra karşılaştırılarak yapıldı).
Sürüm 1–4 hazırlanırken md. 66(c) yeniden okunmadı; sürüm 4 için denetim raporu §6.0 ile ilgili B6 bölümü (66c karşılaştırması)
atlanarak okundu. Öteki altı adayın istatistikleri yazar tarafından hesaplanmadı; hiçbir veri dosyası açılmadı.
Sürüm 5 ve 6 da aynı yöntemle hazırlandı (§6.0 açılmadı; bölümün parmak izi önce / sonra karşılaştırıldı); md. 66(c) okunmadı. Betik yazarı
yalnız `tablolar/u08_sinif.json`'u üretti (doğrulama + SHA; dağılım okunmadı); gerçek veride istatistik hesaplanmadı.

### §0.1 Yazarın teknik tamamlamaları (md. 66u C11 — dondurma kartında kullanıcıya bu tek liste gösterilir)
Karar metninde yazılı olmayan, hiçbir kararı değiştirmeyen tamamlamalar (ilk beşi denetim C11 listesinden; 6–8 yazarın eki):
1. §2: Spearman ρ'da eşitliklerde ortalama sıra.
2. §4: log2 entropinin log n_s'ye regresyonu en küçük kareler ile.
3. §1.8: aile içi bağımlılık uyarısı (7 / 427 / 466; 114 / 509 / 1042).
4. §6.1: baskın-dışı ayetler kendi aralarında sınıf ayrımı yapılmadan tek kuşak sayılır.
5. §3: "hemen izleyen koşu" — md. 66t ile karara bağlandı (artık tamamlama değil; kayıt için listede).
6. §8: 1042 sûre oranının paydası = sûredeki k'lık pencere sayısı (n_s − k + 1; ana kolda k = 4 → n_s − 3; kol 7 / 8 için k = 3 / 5).
7. §6.1: runs betimlemesinde yalnız gözlenen değer raporlanır (ana null altında sabit olduğu için ana null p'si verilmez).
8. §6.1: Σz'de σ_s = 0 olan (değişkenliği olmayan) sûre toplama girmez; Σz ve NPC-Fisher p'leri üst kuyruktan (hipotez yönü "uzun").

Betik aşamasının tamamlamaları — **md. 66z ile onaylı** (kullanıcı: "Evet"; betikteki seçimler aynen):
9. (66z-1) Aday 7 bootstrap'ı: null ortalaması / sd'si özgün 420.000 etiket permütasyonundan; tekrarlı sûreli örnekte çekimler yeniden kullanılmaz.
10. (66z-2) Aday 7 Fisher-z GA: se = 1/√(S−3).
11. (66z-3) 114 (sûre 8) ve 1042 (sûre 2) keşif sûresinin tek başına değeri kol 1 çekimlerinden; tek yönlü p ve mid-p birlikte.
12. (66z-4) 1042 uzunluk eşli havuz: kol 0'ın uygun sûreleri, sûrenin kendisi hariç.
13. (66z-5) Aday 7 keşif sûrelerinin sırası: kol 1 (114 sûre) içinde D_s'ye ve n_s'ye göre artan ortalama sıra.
14. (66z-6) Rastgele akışın tüketim sırası (`CHUNK = 30.000`, çağrı sırası) betikle birlikte donar.
15. (66z-7) 114 kol 6/7, 1018 kol 6/7, 1042 kol 6/7/8 öteki ayarları ana koldan alır (ana sınıf, keşif sûresi dışarıda, ana null).
16. (66z-8) 1042 kol 6 yönü üst kuyruk (beklenenden uzun).

Sürüm 5 yazar eki — **onaylı (md. 67a)**:
17. §7 kol 2: bağımsız permütasyon dizisinde gösterge, gözlenenle aynı döngüsel tanımla k = 0'da (kesim dizinin sonunda) hesaplanır;
    kolda değişen tek etken null'dur (md. 27(14c)); md. 66y'deki "kol 2 değişmez" null'u anlatır.

Betik denetimi tamamlamaları — **onaylı (md. 67d, K4)**:
18. "Eşiği geçer" = p ≤ 0,05 / 1040 (eşitlik dahil); "eşik kaybolur" = p > 0,05 / 1040.
19. Null sd'leri (etki paydası) ve bootstrap kovaryansı ddof = 0 ile (çekim sayısına bölünerek) hesaplanır.

---

## §1 Ortak tanımlar (yedi adayın hepsinde geçerli; adaya özel fark ilgili bölümde)

### 1.1 Fâsıla sınıfı (md. 57(1), md. 65, md. 66j-16, 66k, 66l)
- **Ham sınıf** = `betikler/defter.py` `kafiye(w)`; `w` = ayetin `ar_saf` metnindeki son Arapça harfli kelime (satır 79–81).
  `kafiye()`: önce U+064B–U+0652, U+0670, U+06DD, U+06D6–U+06ED silinir; sonra -ين / -ون ya da son harf ن / م → **N**; ة / ه → **H**;
  ا / ى → **A**; ر → **R**; öteki her son harf kendi adıyla ayrı sınıf. Kaynak `kafiye()`'dir; U.json'daki "kuran_veri.json fasila_tipi"
  kaynağı yanlıştır (o alan vakıf türü; md. 57(1) düzeltmesi).
- **Ana kol sınıfı (md. 65):** `kafiye()` + U+0653 (medde "ٓ") silme. Üretim (md. 66j-16): `betikler/u08_sinif.py` →
  `tablolar/u08_sinif.json` (`kafiye()` aynen + U+0653 silme); tablo ve betik test betiğiyle birlikte dondurulur. `defter.py`,
  `ciktilar/defter.json` ve okuma kayıtları DEĞİŞMEZ. **Sıra (md. 66u K2):** `u08_sinif.py` `kafiye()`'nin girdisini aynen kullanır
  (`ar_saf`'taki son Arapça harfli kelime); NFC UYGULANMAZ; U+0653 `kafiye()`'nin silmeleriyle aynı adımda silinir. Salt-okur doğrulama:
  betiğin ham kol (kol 3) son kelimesi 6236 ayette `defter.json` `fs[0]` ile eşit olmalı (ana kol için `fs[0]`'dan U+0653 silinmiş hâli);
  eşit değilse betik durur.
- **Mukattaa dışlaması (md. 66k; md. 65'ten kapsam düzeltmesi, §10.2):** şu **20 ayet** her kolda dışlanır (kapalı liste): 2:1, 3:1, 7:1,
  19:1, 20:1, 26:1, 28:1, 29:1, 30:1, 31:1, 32:1, 36:1, 40:1, 41:1, 42:1, 43:1, 44:1, 45:1, 46:1, 42:2. Ölçüt ayet türüdür (besmele hariç
  yalnız mukattaa harflerinden oluşan ayet), sınıf değil. Dışlama noktasında dizi bitişik kabul edilir (md. 66h; aileye genişletme md. 66j-15).
- **Duyarlılık kolu 3 "ham" (md. 66l):** tek etken — U+0653 silinmez ("ٓ" kendi sınıfıdır); mukattaa (20 ayet) yine dışarıda. Kol 3 yalnız
  medde açığının etkisini ölçer.
- **Duyarlılık kolu 4 "ن/م ayrı" (md. 57(1)):** ana kol sınıfı + N sınıfı ikiye bölünür: son harf ن (‑ين / ‑ون dahil) ve م.
- P0 'harf' (besmele) borcu `kafiye()`'yi etkilemez (md. 65; son kelimeye bakar).
- **Karakter envanteri (md. 66j-17):** denetçi yalnız son karakter envanterini (karakter → ayet sayısı; sûre / sınıf dağılımı yok) okudu
  (denetim raporu bölüm E): Arap harfi dışı son karakter yalnız U+0653 (76 ayet; md. 65 ile tutarlı); U+0640, U+0654–U+065F yok; ana kolda
  U+0653 silindikten sonra 0. Yeni karar gerekmedi.

### 1.2 Dizi biçimi (md. 66j-12, 66j-15)
- Birim: sûre içi ayet dizisi `c_1 … c_n` (mushaf ayet sırası; mukattaa çıkarılmış, bitişik). `n_s` = mukattaa çıkarılmış dizideki ayet
  sayısı (md. 66j-15; yedi adayın hepsinde).
- **Koşu** = aynı sınıftan ayetlerin maksimal bitişik dizisi. **Baskın sınıf** = dizide en çok ayet taşıyan sınıf; eşit en büyük sınıfların
  hepsi baskın sayılır, baskın-dışı = kalanlar (md. 66j-12).
- Adaya özel alt sınırlar her kolda o kolun sınıf tanımıyla ve o kolun dizisiyle yeniden uygulanır (md. 66h; aileye genişletme md. 66j-15).

### 1.3 Keşif sûresi ilkesi (md. 66a; 66d, 66e, 66f, 66o'da uygulandı)
Hipotezi doğuran gözlemlerin bulunduğu sûre ana kolda dışarıda; aynı test sûre içeride bir duyarlılık kolu (kol 1) olarak koşulur; ikisi
ayrı raporlanır. Gerekçe cümlesi (ön-kayda aynen): "hipotezi doğuran gözlemler". Uygulanan: 7 (2, 69, 70, 74), 509 (24; md. 66h gereği
bu kol betimlemedir), 114 (8), 1018 (35), 1042 (2; md. 66o). 427 ve 466'da ana test yok (md. 66i).

### 1.4 Null ailesi (md. 57(3), 66j-11, 66j-23)
- **Sûre içi** (114, 509, 1042): ana null **çift koruyan karıştırma** (Altschul–Erickson; sınıf sayıları + birinci derece geçiş sayıları
  korunur). Duyarlılık (kol 2): bağımsız permütasyon (sınıf sayıları korunur). Çift koruyan karıştırma ilk ve son sembolü, bitişik
  aynı-sınıf çift sayısını ve koşu sayısını sabit tutar; her adayın raporunda ana null'un sabitlediği istatistikler tek cümleyle yazılır;
  denetçi ana istatistiğin ana null altında değişken olduğunu yapay veride (gerçek veri açılmadan) sınar (md. 66j-23).
- **1018:** ana null **döngüsel kaydırma** (kaydırma 0 … n−1 düzgün, 420.000 çekim); gösterge gözlenende ve null'da aynı döngüsel uzayda
  tanımlanır (md. 66y, §7). H0: sûrenin sınıf dizisinin dağılımı döngüsel kaydırmaya göre değişmez (döngüsel değiştirilebilirlik) — bu altında
  kesin; sûre sonu etkisi olmayan durağan (blok yapılı) süreçte yaklaşık (yapay sınama: `notlar/U08_BETIK_RAPORU.md`).
  Duyarlılık (kol 2) **bağımsız permütasyon** (sınıf sayıları korunur; md. 66s — md. 57(3)'ten sapma, §10.6). Gerekçe (denetim B1):
  çift koruyan karıştırma altında 1018 göstergesi her çekimde sabittir (G* = G, p = 1).
- **Sûreler arası** (7): **sûre etiketi permütasyonu** (md. 57(3)). 427 ve 466 için ana null kullanılmaz (md. 66i).

### 1.5 Permütasyon sayısı, tohum, ortam (md. 57(3), 27(13), 29(f), 66h, 66j-14)
- Her test × kol için **420.000** çekim (ulaşılabilir en küçük p = 1/420.001 ≈ 0,00000238 ≤ eşik/20 = 0,00000240).
- p = (#{null istatistiği hipotez yönünde gözlenene eşit ya da daha uç} + 1) / (420.000 + 1) (md. 29(f)); eşitlik 1e-9 göreli toleransla.
  İki yönlü p (raporda yanında) = min(1, 2·min(p_alt, p_üst)).
- **Sûre başına mid-p (md. 66u K3; 114, 509, 1042):** referans çoklu kümesi R_s = {t_s gözlenen} ∪ {T*_s,1 … T*_s,420.000} (|R_s| = 420.001);
  her x için mid-p(x) = (#{y ∈ R_s : y > x} + 0,5 · #{y ∈ R_s : y = x}) / 420.001. Gözlenen için x = t_s; r. tur için x = T*_s,r (kendisi R_s'de,
  eşitlikte sayılır). Eşitlik 1e-9 göreli toleransla. Değişkenliği olmayan sûrede mid-p = 0,5 kendiliğinden çıkar.
- Tohum (md. 66j-14): `numpy.random.default_rng([aday, sûre, kol])`; sûreler arası testte sûre = 0. Kol numaraları: **0 ana · 1 keşif sûresi
  içeride · 2 null duyarlılığı · 3 ham `kafiye()` · 4 ن/م ayrı · 5 n ≥ 10 · 6+ betimleme**. Bootstrap GA'ları ayrı akış `[aday, 9000+kol]`.
  509: md. 66h biçimi (`default_rng([509, sûre_no, kol])`) aynı kol numaralarıyla. 6+ betimleme kolları aday başına bu metindeki sırayla
  numaralanır; analitik betimlemeler numara almaz (md. 66q YENİ-5). Atanan numaralar her adayın betimleme satırında. Mevcut bir kolun
  çekimlerinden türeyen betimlemeler (509 sûre başına mid-p, Σz, NPC-Fisher; keşif sûrelerinin tek başına değerleri; 114 / 1042 sûre başına
  mid-p) numara almaz, kaynak kolun çekimlerini aynen kullanır (md. 66r S2-1).
- `PYTHONHASHSEED=0` (md. 66h). Ortak null'lu birleştirmede r. tur = her sûrenin r. çekimi (md. 66h).
- **Tohum tekilliği (md. 66u C10):** numpy `SeedSequence` sondaki sıfırları yok saydığı için betik, kullanılan bütün tohum demetlerinin sondaki
  sıfırlar atıldıktan sonra tekil olduğunu assert eder; numpy sürümü raporda yazılır.

### 1.6 Eşik, payda, hüküm dili (md. 29e(2), 56b, 66h, 66i, 66p)
- Global payda **1040**, eşik **0,05 / 1040 = 0,0000481**. Yedi aday paydada zaten sayılıdır; paydaya ek yapılmaz, payda küçültülmez.
- **Her ana aday paydaya tek p ile girer**: yalnız o adayın ana kolunun (kol 0) tek korpus p'si. U08'in payda katkısı **5 p** (7, 114, 509,
  1018, 1042). 427 ve 466 paydada sayılı kalır, "koşulmadı" diye raporlanır (md. 56b, 66i).
- **Hüküm dili (md. 66p):** ana kol global eşiği geçerse "desteklendi", geçmezse "desteklenmedi". Ana kol eşiği geçip bir **duyarlılık**
  kolunda etki işareti değişir ya da eşik kaybolursa "kırılgan" (md. 27(14), 28g). Yalnız her adayın "duyarlılık" diye sayılan kolları
  tetikler; "betimleme" kolları tetiklemez (509'da md. 66h gereği bütün kollar betimlemedir; 509 kırılgan olamaz — §10.7).
  md. 28g'nin ikinci cümlesi ("ana analizde geçemeyip bir kolda geçen sonuç da kırılgan") U08'de UYGULANMAZ: ana kol geçmezse sonuç
  "desteklenmedi"dir (md. 66u C2).
- **Etkinin işareti (md. 66u C3):** hipotez yönü — 114, 509, 1042: gözlenen ortalama mid-p − null ortalaması < 0; 7: ρ < 0; 1018: G − null
  ortalaması > 0. "Kırılgan"daki işaret değişimi bu yöne göre okunur.
- **Etki ve GA (md. 66j-13):** etki = (gözlenen − null ortalaması) / null sd ve ham fark; %95 GA sûreler üzerinden 2.000 bootstrap (yüzdelik);
  7'de ayrıca Fisher-z GA. **Bootstrap (md. 66u C1):** sûreler iadeli çekilir; her örnekte korpus istatistiği ve etki o sûrelerin mevcut
  çekimleriyle yeniden hesaplanır; yeni permütasyon yapılmaz. GA betimlemedir, payda dışı. "Anlamlı" kelimesi tek başına kullanılmaz.
- **Değişkenliği olmayan sûreler (md. 66u C15):** 114, 509, 1042'de her kol için ana null altında değişkenliği olmayan (mid-p = 0,5) sûre
  sayısı raporlanır (eşit ağırlıkta gücü seyreltir).

### 1.7 Betimleme / duyarlılık / ana ayrımı
- **Ana kol (kol 0):** paydaya giren tek p.
- **Duyarlılık kolu:** aynı test, tek etken değiştirilerek (md. 27(14c): kollar tek etkenlidir, çaprazlanmaz). "Kırılgan" etiketini
  tetikleyebilir (md. 66p).
- **Betimleme:** payda dışı, hüküm ve kırılgan tetiklemez; p verilebilir ama "betimleme" etiketiyle.
- Analiz dışı bırakılan her ayet / sûre etiketiyle ayrı `tablolar/elenenler_u08.json` dosyasına yazılır, silinmez (md. 27 genel kural;
  md. 66q YENİ-6; `elenenler_h1_kontrol.json` emsali). Dondurulmuş `tablolar/elenenler.json` değişmez.

### 1.8 Aile içi bağımlılık uyarısı (koşudan önce yazılır)
7, 427 ve 466 aynı korpus niceliğinin (sûre uzunluğu ↔ sınıf çeşitliliği / saflık) farklı yüzleridir; 466'nın taslak yönü 7'ninkine terstir
(md. 66i gerekçesi). 427 ve 466 yalnız betimleme olduğundan bu üçlüden yalnız 7 hüküm alır; betimlemeler 7'nin sonucunun bağımsız teyidi
ya da çürütmesi sayılmaz. 114, 509 ve 1042 aynı sûre içi dizileri kullanır; p'leri bağımsız kanıt sayılmaz. Raporda yazılır.

---

## §2 Aday 7 — fâsıla-menteşesi saflığı sûre uzunluğuyla ters orantılı (ANA TEST)

- **Söyleniş (dar):** Sûre içi karıştırma beklentisine göre düzeltilmiş ardışık sınıf paylaşımı (saflık fazlası) sûre uzunluğu arttıkça azalır.
- **Keşif:** `aday_bulgular.json` no 7: 69 51/52, 70 38/44, 74 54/56 (5 blok), 2 246/286 tek sınıf — blok yapısı yok. Kayıtta keşif
  etiketi yok (md. 66u K6).
- **Birim ve kapsam:** sûre. Ana kol **110 sûre** (2, 69, 70, 74 dışarıda; md. 66a, gerekçe "hipotezi doğuran gözlemler").
- **Ölçü (md. 57(2)–(3), 66j-19):** her sûre için
  - gözlenen saflık `P_s = #{i : c_i = c_{i+1}} / (n_s − 1)`;
  - sûre içi permütasyon beklentisi (kesin) `E_s = Σ_c n_c (n_c − 1) / (n_s (n_s − 1))`;
  - `D_s = P_s − E_s`.
  - İstatistik: `ρ = Spearman(D_s, n_s)`; eşitliklerde ortalama sıra. `n_s` md. 66j-15.
- **Null:** sûre etiketi permütasyonu — `n_s` değerleri sûreler arasında karıştırılır, `D_s` sabit (md. 57(3)).
- **Yön:** tek yönlü, ρ < 0. p = (#{ρ* ≤ ρ} + 1) / 420.001.
- **Ana kol (0):** 110 sûre, ana sınıf (§1.1); alt sınır yok (md. 66j-20).
- **Duyarlılık kolları (tek etkenli; kırılganı tetikler):** kol 1 = 114 sûre (md. 66a(c)); kol 3 = ham `kafiye()` (66l); kol 4 = ن/م ayrı;
  kol 5 = yalnız n_s ≥ 10 sûre (md. 65, 66j-20). Sûreler arası testte kol 2 (null duyarlılığı) tanımlı değil.
- **Betimleme:** her sûrenin `P_s`, `E_s`, `D_s`, `n_s` tablosu; 69, 70, 74, 2'nin sıradaki yeri.
- **Dışlananlar:** 2, 69, 70, 74 (ana kol); 20 mukattaa ayeti.
- **Taslaktan fark:** triyaj taslağındaki "fasila_tipi" → `kafiye()` sınıfı (md. 57(2) notu); "blok içi baskın sınıf payı" seçeneği düşer.
- **Bilinen sınır (raporda):** tek sınıflı sûrede `P_s = E_s = 1`, `D_s = 0`; uzun tek sınıflı sûreler ölçüde "fazlasız" görünür.
- **Yorum notu (koşudan önce yazılır; md. 66u aday 7 notu):** D_s–n_s ilişkisine yapısal etkiler (D_s ≤ 1 − E_s tavanı, E_s'nin bileşime
  bağlılığı, D_s varyansının n_s ile değişmesi) katkı yapabilir; sonuç yalnız "saflık ile uzunluk ilişkili" diye okunur; mekanizma ve
  yorumun yeri kontrol korpusu (md. 53d).
- **Raporlanacaklar:** ρ, p (tek yönlü; iki yönlü yanında), etki ve GA (bootstrap + Fisher-z; md. 66j-13), kol sonuçları, hüküm (66p),
  sûre tablosu, dışlanan sayısı.

## §3 Aday 114 — çeşitli pencerenin ardından uzun homojen koşu (ANA TEST)

- **Söyleniş:** Yüksek çeşitlilikli 6-ayetlik pencereyi (≥ 5 farklı sınıf) hemen izleyen homojen koşu, sûre içi null'a göre beklenenden uzundur.
- **Keşif:** 8:47–52 ط ب N ق د ب (kayıt "altı farklı" diyor; 5 farklı sınıf — md. 66e), ardından 8:53–60 N × 8. Kayıtta keşif etiketi
  yok (md. 66u K6).
- **Birim ve kapsam:** sûre içi dizi; ana kol sûre 8 dışarıda (md. 66e(a) ↔ 66a ilkesi).
- **Ölçü (md. 66e, 66j-7):** pencere 6 ayet, eşik ≥ 5 sınıf (sabit). Sûre değeri = pencereyi hemen izleyen koşunun uzunluğu:
  yalnız pencereden sonraki kısım sayılır — pencerenin son ayetinden sonraki ilk ayetten başlayıp aynı sınıf sürdükçe sayılan uzunluk;
  pencerenin son ayeti aynı sınıftan olsa da pencere ile koşu çakışmaz (md. 66t); sûrede birden çok uygun pencere varsa bu uzunlukların en büyüğü; uygun
  pencere yoksa ya da pencere sûre sonunda bitiyorsa 0.
- **Uygun sûreler (md. 65, 66j-7):** n_s ≥ 7 ve ≥ 5 sınıf (kol başına yeniden sayılır).
- **Null:** ana çift koruyan karıştırma; kol 2 bağımsız permütasyon (md. 57(3)).
- **Yön:** tek yönlü, uzun.
- **Sûreler arası birleştirme → tek p (md. 66n):** md. 66h yöntemi — sûre başına mid-p §1.5 formülüyle (md. 66u K3); değişkenliği
  olmayan sûre 0,5; korpus istatistiği = eşit ağırlıklı mid-p ortalaması; ortak null
  (r. tur = her sûrenin r. çekimi); korpus p = ortalamanın küçük ucu: (#{r : ort. mid-p*(r) ≤ gözlenen} + 1) / 420.001. Her turun sûre başına
  mid-p'si o sûrenin 420.000 çekiminin tamamına karşı (gözlenen dahil) hesaplanır (md. 66j-22; 114'e uygulanışı md. 66q YENİ-1).
- **Ana kol (0):** ana sınıf; sûre 8 dışarıda.
- **Duyarlılık kolları (kırılganı tetikler):** kol 1 = sûre 8 içeride; kol 2 = bağımsız permütasyon; kol 3 = ham `kafiye()`; kol 4 = ن/م ayrı.
- **Betimleme (md. 66e(b); Bonferroni ailesine girmez; null ve birleştirme md. 66v: ana null (çift koruyan) + md. 66h — sûre başına mid-p, ortak null, eşit ağırlıklı mid-p ortalaması):** kol 6 = pencere 5 ayet / ≥ 4 sınıf (uygun sûre n_s ≥ 6 ve
  ≥ 4 sınıf); kol 7 = pencere 7 ayet / ≥ 6 sınıf (uygun sûre n_s ≥ 8 ve ≥ 6 sınıf) — alt sınır pencereye uyarlanır: n ≥ pencere + 1 ve
  ≥ eşik sınıf (md. 66q YENİ-2); kol başına yeniden sayılır. Sûre 8'in kendi değeri ve sûre-içi p'si "hipotezi doğuran gözlem" etiketiyle; sûre başına mid-p tablosu.
- **Dışlananlar:** sûre 8 (ana); 20 mukattaa ayeti; uygun olmayan sûreler (kol başına sayıyla).
- **Ana null'un sabitledikleri (md. 66j-23):** koşu sayısı ve ardışık aynı-sınıf çift sayısı; pencereyi izleyen koşunun uzunluğu değişkendir.
- **Taslaktan fark:** uyum taslağındaki "en yüksek çeşitlilikli pencere" yerine md. 66e'nin sabit eşiği; 7 ile birleştirme önerisi (66e(c)) reddedildi.
- **Körlük:** 114 için değer hesaplanmadı (md. 66e).
- **Raporlanacaklar:** korpus p, ortalama mid-p, etki / GA (66j-13), uygun sûre sayısı, değişkenliği olmayan sûre sayısı (kol başına;
  66u C15), sûre başına değer ve null beklentisi, kollar, hüküm.

## §4 Aday 427 — uzunluk koşullu fâsıla sınıfı çeşitliliği: YALNIZ BETİMLEME (md. 66i)

- **Statü:** ana test yok; paydaya p girmez; raporda "koşulmadı (md. 66i); doğrulama yeri kontrol korpusu (md. 53d)". Payda 1040 değişmez.
- **Gerekçe (md. 66i):** keşif kaydı korpus taramasının tam listesini taşıyor (tek sınıflı 20+ ayetlik on sûre); keşif sûrelerini çıkarmak
  körlüğü geri getirmez; md. 57(3)'ün sûre etiketi permütasyonu "çeşitlilik uzunluktan bağımsız" null'unu sınar (zayıf null).
- **Keşif:** no 427 — 21: 112/112 N (ن 106 · م 6); 20: dört sınıf. Kayıt notu: "Bu bir ÖLÇÜM, aranarak bulunmadı … ama korpus
  karşılaştırması arandı."
- **Düşenler (md. 66i):** ikincil Mekkî/Medenî ölçüsü (`tablolar/nuzul.json` gerekmez); 427 ↔ 413 "birlikte tek test" önerisi (413 triyajdaki
  Y sınıfında kalır).
- **Betimleme içeriği (md. 66q YENİ-3; analitik, kol numarası yok):** sûre tablosu (H_s, log2 tabanında; sınıf sayısı; baskın pay; n_s) +
  log2 entropinin log n_s'ye doğrusal (en küçük kareler) regresyonunun artıkları; 20, 21, 23'ün artık sırası. **p verilmez** — md. 57(3)'teki
  "en küçük p ≈ 1/114" ifadesi bununla yalnız "global eşiğe ulaşılamaz" uyarısı olarak kalır; etiket permütasyonu koşulmaz.
  Tablolar yalnız ana sınıfla üretilir (md. 66u C7).
- **Dışlananlar:** 20 mukattaa ayeti (20:1 dahil — sûre 20'nin dizisi 66k ile değişir).

## §5 Aday 466 — uzun sûrenin tek sınıfta kalması: YALNIZ BETİMLEME (md. 66i)

- **Statü:** ana test yok; paydaya p girmez; raporda "koşulmadı (md. 66i); doğrulama yeri kontrol korpusu (md. 53d)". Payda 1040 değişmez.
- **Gerekçe (md. 66i):** keşif kaydı 50+ ayetli tek sınıflı altı sûrenin tam listesini taşıyor ("ARANARAK BULUNDU"); sûre etiketi permütasyonu
  zayıf null; 466'nın yönü 7'ninkine ters. Triyaj taslağındaki Markov null'u da kullanılmaz (66i seçenek (c) seçilmedi).
- **Keşif:** no 466 — 23 118/118 N (ن 114 · م 4).
- **Betimleme içeriği (md. 66q YENİ-3; analitik, kol numarası yok):** §4'teki sûre tablosu ve regresyon artıkları ortaktır (H_s log2, sınıf
  sayısı, baskın pay, n_s; log2 entropinin log n_s'ye doğrusal regresyon artığı; 20, 21, 23'ün artık sırası); md. 57(2)'nin ölçüleri (sınıf
  sayısı, baskın pay) bu tablodadır. **p verilmez**; etiket permütasyonu koşulmaz. Tablolar yalnız ana sınıfla üretilir (md. 66u C7).
- **md. 57(3)'te önceden yazılan cümle (md. 66u C13):** "466: 23 — tek sûre artığı; betimleme; global eşiğe ulaşılamaz (en küçük p ≈ 1/114)".
  md. 66q ile p verilmediğinden cümle yalnız uyarı olarak kalır.
- **Dışlananlar:** 20 mukattaa ayeti.

## §6 Aday 509 — baskın-dışı ayetlerin tek kuşakta yoğunlaşması (ANA TEST)

### 6.0 § Körlük notu (md. 66c) — yönetici

**Körlük ihlali (2026-12-06 21:48, yönetici).** md. 66d sorusuna hazırlık betiğinde ≥3 sınıflı sûre sayısıyla (md. 65 tanımı,
19 mukattaa hariç: 59) birlikte her sûrenin baskın-dışı en uzun koşusu (509 istatistiğinin ham değeri) hesaplandı; ilk 12'si
görüldü: 38 → 33 · 40 → 33 · 69 → 20 · 11 → 17 · 75 → 15 · 81 → 15 · 74 → 14 · 77 → 14 · 13 → 12 · 31 → 12 · 70 → 12 · 3 → 11.
Null ya da p hesaplanmadı. Kullanıcıya bildirildi. Bu sayılardan sonra alınan 509 kararları (66d, g, h, j-12, j-22) gerekçesini
ilkelerden aldı (66d: md. 66a ilkesi; 66g, h: matematikçi kartı, 66c okunmadan yazıldı). Matematikçi bu ön-kaydı yazarken 66c'yi
istemeden gördü (§0); 509 bölümü kararlardan aynen aktarıldı, denetçi md. 66 ile satır satır karşılaştırır. Öteki adayların
(7, 114, 427, 466, 1018, 1042) hiçbir istatistiği hesaplanmadı.

**Ek (md. 66u K6, yönetici):** md. 66j-12 (baskın sınıf eşitliği) ve 66j-22 (mid-p referansı) kararları, md. 66c'yi istemeden görmüş
yazarın (matematikçi) sürüm 0 eğilimlerinden geldi ve kullanıcı tarafından toplu onaylandı. İkisinin de bir istatistik değeri görülerek
seçildiğine dair kayıt yok; 66j-12 eşitlikli sûrelerde 509 değerini etkileyebilir (denetçi notu, `rapor_U08_onkayit_2.md`, ilk ifade
"değerine bağlı olmayan teknik tanımlar" bu notla düzeltildi). Denetçi (`rapor_U08_onkayit.md`) §6.0'daki sayıların md. 66c ile birebir
aynı olduğunu doğruladı.

### 6.1 Tanım
- **Söyleniş (dar; md. 66g(a)):** "Kuşak sayısı ve sınıf geçişleri sabitken baskın-dışı ayetler tek kuşakta yoğunlaşır (en uzun koşu
  beklenenden uzun)." Hipotez kayıttaki iddiadan dardır. "Bitişik toplanma" yalnız bağımsız permütasyon kolunda (kol 2) betimlemedir.
  Runs (baskın-dışı kuşak sayısı) ana null altında sabittir; yalnız betimlemedir (md. 66g; md. 66u C14).
- **Keşif:** sûre 24 sınıfları (`kafiye()`; md. 66b): 24:36 ل · 37 R · 38–39 ب · 40 R · 41 N (`z2.kafiye_kirik` işaretli) · 42–45 R · 46 N.
  md. 66b(a): kırık işareti yok sayılır (döngüsellik); kayıttaki "10 ayetlik kuşak" bu tanımla **5 + 4**'e iner, en uzun koşu 5.
  Ön-kayda aynen yazılır. Kayıttaki keşif etiketi: "ARANARAK BULUNDU (24:36'da fâsıla kırılması görülüp sûre taranmıştır)" (md. 66u K6).
- **Birim ve kapsam:** ≥ 3 sınıflı sûreler (md. 65; her kolda kolun kendi sınıf tanımıyla yeniden sayılır — md. 66h). Ana kol sûre 24
  dışarıda (md. 66d(a)); "≥ 3 sınıflı sûre" kümesi ana kolda sûre 24 çıkarıldıktan sonraki kümedir. Mukattaa 20 ayet (66k).
- **Ölçü:** sûre içinde baskın sınıf(lar) dışındaki ayetlerin oluşturduğu en uzun bitişik koşu (ayet; baskın-dışı ayetler kendi aralarında
  sınıf ayrımı yapılmadan). Eşit en büyük sınıfların hepsi baskın (md. 66j-12).
- **Null (md. 57(3), 66g(a)):** ana çift koruyan karıştırma.
- **Yön:** tek yönlü, uzun.
- **Sûre başına (md. 66h, 66j-22, 66u K3):** mid-p §1.5 formülüyle (referans = gözlenen ∪ 420.000 çekim, payda 420.001; gözlenen ve
  her tur için); değişkenliği olmayan sûre 0,5.
- **Birleştirme → tek p (md. 66h(c), 66j-22):** sûreler eşit ağırlık; korpus istatistiği = sûre başına mid-p'lerin ortalaması; ortak null
  420.000 tur, r. tur = her sûrenin r. çekimi; korpus p = ortalamanın küçük ucu: (#{r : ort. mid-p*(r) ≤ gözlenen} + 1) / 420.001.
- **Tohum:** `default_rng([509, sûre_no, kol])`; `PYTHONHASHSEED=0`; mukattaa çıkarılan yerde dizi bitişik (md. 66h).
- **Paydaya giren:** yalnız ana kolun tek korpus p'si (md. 66h).
- **Betimleme (payda dışı; md. 66h; kırılganı tetiklemez — md. 66p):** sûre başına mid-p, Σz ve NPC-Fisher birleştirmeleri, runs
  (baskın-dışı kuşak sayısı), bağımsız permütasyon kolu (2), sûre 24 içeride kolu (1; adı "sûre 24 içeride" — md. 66q YENİ-4;
  md. 66d'deki "59 sûre" sayısı kol adı değildir, uygun sûre sayısı koşuda kol başına yeniden sayılır), ham `kafiye()` kolu (3), ن/م ayrı kolu (4), sûre 24 tek başına ("hipotezi doğuran gözlem"; kaynak: kol 1 çekimleri —
  md. 66u C9).
- **Betimleme formülleri (md. 66u C4; ana kolun aynı 420.000 ortak turu):** Σz = Σ_s z_s, z_s = (t_s − μ_s) / σ_s (μ_s, σ_s: sûrenin 420.000
  çekiminin ortalaması ve sd'si; σ_s = 0 olan sûre dışarıda), p = (#{r : Σz*(r) ≥ Σz} + 1) / 420.001 · NPC-Fisher F = −2 Σ_s ln(mid-p_s),
  p = (#{r : F*(r) ≥ F} + 1) / 420.001 · runs_s = sûredeki baskın-dışı maksimal kuşak sayısı; ana kolda yalnız gözlenen değer (ana null altında sabit). **Kol 2 (bağımsız permütasyon; md. 66w):** en uzun koşu ve runs ikisi de sûre başına mid-p + md. 66h birleştirmesiyle raporlanır; runs tek yönlü "kuşak sayısı beklenenden az" (bitişik toplanma, md. 66g). Okuma notu: fâsılanın bilinen blok sürekliliği nedeniyle bu kolda "az kuşak" beklenir; yeni bilgi sayılmaz.
- **Ana null'un sabitledikleri (md. 66g, 66j-23):** baskın-dışı kuşak sayısı (runs), baskın-dışı bitişik çift sayısı, ilk / son sembol.
- **Dışlananlar:** sûre 24 (ana); 20 mukattaa ayeti; < 3 sınıflı sûreler (kol başına).
- **Raporlanacaklar:** korpus p, ortalama mid-p ve null dağılımındaki yeri, etki / GA (66j-13), uygun sûre sayısı ve değişkenliği olmayan
  sûre sayısı (kol başına; 66u C15), hüküm
  (66p; kırılgan uygulanmaz), betimleme tablosu.

## §7 Aday 1018 — sûre sonunda yeni sınıfa blok geçişi (ANA TEST)

- **Söyleniş:** Sûrenin son bloğu, sûrenin önceki kısmında hiç geçmemiş bir sınıfa kesintisiz geçişle biter; bu, sûre içi null'a göre
  beklenenden sık görülür.
- **Keşif:** 35:39–45 yedi ayet kesintisiz ا; 35:1–38'de ا yok. Kayıtta keşif etiketi yok (kayıttaki `etiket` alanı tanım notudur; md. 66u K6).
- **Birim ve kapsam:** sûre. Ana kol sûre 35 dışarıda (md. 66f).
- **Ölçü (md. 66f(a), 66m, 66q YENİ-7; döngüsel uzay md. 66y):** sûre dizisi döngüsel sayılır (son ayet ile ilk ayet komşu). Kesim k
  (0 … n_s − 1; gözlenen k = 0, yani kesim sûrenin sonunda) için j = k − 1 (mod n_s) kesimden önceki son konumdur. R(j) = j'yi içeren
  maksimal döngüsel koşu; **L** = R(j)'nin kesimden geriye kalan parçasının uzunluğu (j dahil, j'ye kadar); R(j)'nin kesimden sonraki parçası
  "önceki kısım"da sayılmaz. Gösterge = 1 eğer L ≥ 3 VE n_s − L ≥ 3 VE j'nin sınıfı döngüsel dizide tek koşudur (R(j) dışında o sınıftan
  ayet yok); aksi hâlde 0. Tek sınıflı sûrede gösterge 0. Gözlenen (k = 0): sûrenin sondaki koşusu L'dir; sûre aynı sınıfla başlıyorsa
  baştaki koşu R(j)'ye katılır ve o sınıf başka yerde yoksa gösterge 1'dir (sürüm 4 tanımında 0 — sapma §10.9). Öteki her durumda sürüm 4
  göstergesiyle özdeştir. Uygunluk sabit: n_s ≥ 6 (her çekimde aynı küme).
- **Null (md. 57(3), 66j-11, 66y):** ana döngüsel kaydırma: k ~ U{0 … n_s − 1}, 420.000 çekim; gösterge yukarıdaki döngüsel tanımla.
  **H0:** sûrenin sınıf dizisinin dağılımı döngüsel kaydırmaya göre değişmez (döngüsel değiştirilebilirlik) — bu altında kesin; sûre sonu
  etkisi olmayan durağan, blok yapılı süreçte yaklaşık. Yapay sınama (ölçüt sınamadan önce yazıldı: blok yapılı Markov'da α = 0,05 ret
  ≤ 0,075): 0,015; çok kalıcı Markov 0,050; döndürülmüş 0,015 (`notlar/U08_BETIK_RAPORU.md`). Sürüm 4'ün döngüsel kaydırması (kaydırılmış
  doğrusal dizide gösterge) aynı sınamada 0,305 / 0,975 verdi (md. 66x). Kol 2 bağımsız permütasyon (sınıf sayıları korunur; md. 66s, sapma
  §10.6); permütasyon dizisinde gösterge gözlenenle aynı tanımla k = 0'da hesaplanır (§0.1-17).
- **Yön:** tek yönlü, fazla.
- **Sûreler arası birleştirme → tek p (md. 66n):** korpus istatistiği = geçişli sûre sayısı G = Σ gösterge; ortak null (r. tur = her sûrenin
  r. çekimi); p = (#{r : G*(r) ≥ G} + 1) / 420.001.
- **Ana kol (0):** ana sınıf; sûre 35 dışarıda; uygun sûreler n_s ≥ 6.
- **Duyarlılık kolları (kırılganı tetikler):** kol 1 = sûre 35 içeride; kol 2 = bağımsız permütasyon (md. 66s); kol 3 = ham `kafiye()`;
  kol 4 = ن/م ayrı. Kol 1, 3, 4 ana null ve döngüsel göstergeyle (md. 66y).
- **Betimleme (md. 66f(a); numaralar md. 66q YENİ-5; döngüsel tanım md. 66y):** kol 6 = L ≥ 5, n_s − L ≥ 5, uygunluk n_s ≥ 10, sınıf
  döngüsel dizide tek koşu; kol 7 = "azınlık": L ≥ 3, n_s − L ≥ 3, uygunluk n_s ≥ 6, gösterge = j'nin sınıfının önceki kısımdaki payı < 0,10;
  önceki kısım = kesimi içeren döngüsel koşu R(j)'nin dışındaki ayetler, pay = o sınıftan R(j) dışındaki ayet sayısı, payda n_s − L
  (md. 66r S2-2, 66y). Kol 7'de pay ile payda bilerek simetrik değildir: pay yalnız R(j) dışındaki ayetleri sayar, payda n_s − L ise R(j)'nin
  kesimden sonraki parçasını da içerir (md. 66y metni; md. 67e). Uygunluk her kolda sabit (çekimden bağımsız). Kol 6 ve 7 ana null
  (döngüsel kaydırma) ile koşulur (md. 66u C8, 66y).
  Sûre 35 tek başına "hipotezi doğuran gözlem" (kaynak: kol 1 çekimleri). Gözlenen / beklenen G.
- **Dışlananlar:** sûre 35 (ana); 20 mukattaa ayeti; n_s < 6 sûreler.
- **Körlük:** 1018 için değer hesaplanmadı (md. 66f).
- **Raporlanacaklar:** korpus p, gözlenen G ve null ortalaması, etki / GA (66j-13), kollar, hüküm (66p), betimleme, null'un H0'ı (yukarıdaki
  cümle; sürüm 4'teki "baş–son yapay komşuluğu" sınır cümlesinin yerine).

## §8 Aday 1042 — kısa pencerede çok sınıf (ANA TEST)

- **Söyleniş:** k = 4 kayan pencerede (blok sınırından bağımsız, her başlangıç ayeti) dört ayetin dördü de farklı sınıftan olan (m ≥ 4)
  pencere oranı, sûre içi null'a göre fazladır.
- **Keşif:** 2:196–203 ب, ب, N, N, ق, R, ب, N; 2:200–203 dört ayette dört sınıf. Etiket: "okurken fark edildi, aranarak bulunmadı";
  "tek pencere — genelleme yok".
- **Birim ve kapsam (md. 66n, 66o):** her sûre; uygun sûre n_s ≥ 4 ve ≥ 4 sınıf (kol başına). Ana kolda sûre 2 tümüyle dışarıda (md. 66o).
- **Ölçü (md. 66n):** sûre değeri = m ≥ 4 olan pencere sayısı / sûredeki pencere sayısı (n_s − 3).
- **Null:** ana çift koruyan karıştırma (md. 57(3)); kol 2 bağımsız permütasyon.
- **Yön:** tek yönlü, fazla.
- **Sûreler arası birleştirme → tek p (md. 66n):** md. 66h yöntemi (sûre başına mid-p, eşit ağırlıklı ortalama, ortak null, ortalamanın
  küçük ucu; her turun sûre başına mid-p'si 420.000 çekimin tamamına karşı, gözlenen dahil — md. 66j-22, 66q YENİ-1; §3'teki biçim).
- **Ana kol (0):** ana sınıf; sûre 2 dışarıda.
- **Duyarlılık kolları (kırılganı tetikler):** kol 1 = sûre 2 içeride, ama 2:196–203'ten en az birini içeren pencereler sayılmaz (md. 66o);
  karıştırma sûre 2'nin bütün dizisiyle yapılır, maske yalnız sayımda uygulanır (2:196–203 konumlarını içeren pencereler her çekimde
  sayılmaz; md. 66q YENİ-8); sûre 2'nin oranı = maskelenmemiş pencerelerde m ≥ 4 olanlar / maskelenmemiş pencere
  sayısı (payda her çekimde aynı); sûre 2'nin n_s ve "≥ 4 sınıf" sayımı bütün diziyle (md. 66r S2-3); kol 2 = bağımsız permütasyon; kol 3 = ham `kafiye()`; kol 4 = ن/م ayrı.
- **Betimleme (md. 66n, 66o, 66q YENİ-2, YENİ-5, YENİ-9):** kol 6 = en uzun "her ayet farklı sınıf" koşusu (içinde hiçbir sınıfın
  tekrarlanmadığı en uzun bitişik ayet dizisi, ayet cinsinden; uygunluk ana kolla aynı — n_s ≥ 4 ve ≥ 4 sınıf; ana null; sûre başına mid-p +
  eşit ağırlıklı ortalama; md. 66u C6); kol 7 = k = 3, eşik m = 3 (uygun sûre n_s ≥ 3 ve ≥ 3 sınıf); kol 8 = k = 5,
  eşik m = 5 (uygun sûre n_s ≥ 5 ve ≥ 5 sınıf); kol 7 / 8: oran paydası n_s − k + 1, ana null + md. 66h birleştirmesi (md. 66v); kayıttaki "uzunluk eşli sûrelerle karşılaştırma" (analitik, numara yok): her sûrenin oranı
  ile n_s'si en yakın 4 sûrenin (|n_s farkı| en küçük; eşitlikte sûre numarası küçük olan) oran ortalaması arasındaki fark, tablo olarak,
  p yok (md. 66u C5); sûre başına oran ve mid-p tablosu.
- **Ana null'un sabitledikleri (md. 66j-23):** ardışık aynı-sınıf çift sayısı (k = 2 pencere çeşitliliği tamamen sabit, k = 3 kısmen);
  k = 4 pencere oranı değişkendir.
- **Dışlananlar:** sûre 2 (ana); kol 1'de 2:196–203'ü içeren pencereler; 20 mukattaa ayeti; uygun olmayan sûreler (kol başına sayıyla).
- **Raporlanacaklar:** korpus p, ortalama mid-p, etki / GA (66j-13), uygun sûre sayısı, değişkenliği olmayan sûre sayısı (kol başına;
  66u C15), sûre başına oran ve null beklentisi, kollar, hüküm,
  betimleme.

---

## §9 Girdi dosyaları ve parmak izleri (md. 56h, 66j-16, 67b–c; sürüm 6)

**Koşu öncesi denetim (md. 67b):** `u08_kontrol.py --kos`, onay (`U08_KOSU_ONAYI=evet`) ve `PYTHONHASHSEED=0` denetiminden sonra, veri
okumadan önce `tablolar/u08_parmak.json`'u okur; aşağıdaki "parmak listesi" dosyalarının SHA-256'sı ve numpy sürümü tutmazsa durur.

Parmak listesi (`u08_parmak.json` içinde; tam değerler):
- `betikler/u08_sinif.py` c075c379d65b9716b12afa5fd75c5abb07dbd195efcd409187e7f2fc33468705 (md. 66j-16)
- `tablolar/u08_sinif.json` 435cddba29cbfac051c057191fd2ebbcc2f19fe5750c053841d81191f6eec23f (md. 66j-16)
- `betikler/u08_kontrol.py` (U08 test betiği) 3916f4c8ea4feec50de1d9af275829c419f9f9bdd346f755fb964dcd1997d315
- `veri/kuran_veri.json` 64f9f07d28ae0eeed7bf2dae076713c0602e8003b365ac4635621bd8e5761853
- `betikler/defter.py` 8b208f1c54f25c3680368988b222bff8df86703156962117658583ba8a8ca969 (yalnız `kafiye()` kopyalandı; dosya değişmez)
- md. 56h'deki U08 girdileri: `tablolar/t2_tur/kume/U.json` 340f3681b001c08947c2d95781ba00128924024d81dfa703ee2a94979345f6b0 ·
  `tablolar/t2_triyaj.json` 46fc99eb96ac406eb83b8782ed277889e451f76367dfd230d77979208742ecea ·
  `tablolar/t2_t3_ekleri.json` a430a68690ab9fb040e8543af478b5c2fbdd9f6a5820f385fd444a48572c4f4a ·
  `bulgular/aday_bulgular.json` b8ef10d32e29fda15570d5ffee00c63f1ec23895768b1575786f49501b60c02b ·
  `tablolar/t2_tur/kaynak/m_adaylar.json` 80d8c8f527ffac610668e22a590a4dc5ed7efa31e84430173a98749568ef5db3
- Bu ön-kayıt metni (`notlar/ONKAYIT_U08.md`, sürüm 6): SHA'sı `u08_parmak.json`'da ve dondurma kartında (kendi içine yazılamaz).

Ortam (md. 67c): numpy **2.5.3** (koşuda assert), Python 3.13.18, `PYTHONHASHSEED=0`, `CHUNK = 30.000` (md. 66z-6).

Belgeler (parmak listesi dışı; dondurma kaydı için):
- `notlar/U08_BETIK_RAPORU.md` 1b03265e93fb1dc49c376073989a6a2be208af2ae2f525011e9b6609f930ebed
- `betikler/u08_1018_null_deneme.py` 15f65cdff1eca23c59a49f35415eb6a4ef65121fdd208fb4c50eb8a8134d389b ·
  `ciktilar/u08_1018_null_deneme.json` 67802c1b5f0c8803a262efee5cdd77097ccfefede18e46285457ec5c3a5b7fff ·
  `ciktilar/u08_1018_null_deneme.txt` bcf5799078328348fdf52224e36e03cbd806a6cb009ddaaa70b4679b64f76926
- Yapay kip çıktıları: `ciktilar/u08_yapay.json` 700e6bdffd7f8ddeffcbe0594e702177d244379a7aa783d9bd1dd1def4b61145 ·
  `ciktilar/u08_yapay.txt` 53fa3fae386de8361603d0c6d9d5f12b48da39fbcdee86c80604cdf567276e75

**`tablolar/u08_parmak.json`'un SHA'sı** bu metne yazılamaz: parmak dosyası bu metnin SHA'sını taşır; buraya yazılsaydı metin değişir ve
parmak dosyasındaki değer bayatlardı. Parmak dosyası en son yazılır, kendini listelemez; SHA'sı dondurma kartına (KARARLAR) yazılır.

(`tablolar/nuzul.json` md. 66i ile gereksiz. md. 56h'deki `K1.json`, `K2.json` öteki ailelerindir; U08 parmak listesinde değil.)

## §10 Sapma ve kapsam kaydı

**10.1 md. 65 ↔ md. 57(1) (2026-12-06 gece; kullanıcı "c").** md. 57(1) ana sınıf tanımını "`kafiye()` aynen" olarak koymuştu. md. 65 ile
ana kol sınıfı `kafiye()` + U+0653 silme olarak değişti ve mukattaa ayetleri ana kolda dışlandı; ham `kafiye()` duyarlılık koluna indi.
Gerekçe: `defter.py` `kafiye()` U+0653'ü silmiyor; `defter.json` `fs` alanında "ٓ" sınıfı 76 ayet (19 mukattaa + 57 gerçek ayet sonu: 55 → A,
2 → H), A kafiyeli kısa Mekkî sûrelerde yoğun (ör. 80:1 وَتَوَلَّىٰٓ "ٓ" sınıfı, A olmalı). Bilinen araç açığının ana kolda kanıt olmaması
amaçlandı. Sapma, hiçbir U08 istatistiği hesaplanmadan kaydedildi (md. 66c'deki 509 istisnası hariç; bkz. §6.0).

**10.2 md. 66k ↔ md. 65 — mukattaa listesi 19 → 20 ayet (2026-12-06 gece; kullanıcı "b").** md. 65'in 19'luk listesi yalnız "ٓ" sınıfına
düşen mukattaa ayetleriydi; 20:1 (طه) medde taşımadığı için H sınıfında kalıp listeye girmemişti. Karar: ölçüt ayet türüdür (besmele hariç
yalnız mukattaa harflerinden oluşan ayet), sınıf değil; 20:1 eklendi. md. 65 metninden kapsam düzeltmesidir. Teyit (yönetici, yalnız metin;
sınıf / sayı hesaplanmadı): bu tanıma uyan ayetler tam olarak 20'dir; 13:1, 27:1, 38:1, 50:1, 68:1 gibi mukattaa ile açılan öteki ayetler
devam eden metin taşır. Etki: sûre 20'nin dizisi bir ayet kısalır (427 betimlemesi ve sûre 20'nin bütün ana testlerdeki girdisi). Ham kol
(kol 3) dahil her kolda 20 ayet dışarıda (md. 66l).

**10.3 md. 66i — 427 ve 466 ana testten çıktı (2026-12-06 gece; kullanıcı "a").** md. 57(2)–(3) ile ana test olarak planlanan 427 ve 466
yalnız betimleme oldu; raporda "koşulmadı"; payda 1040 değişmez. 427'nin ikincil Mekkî/Medenî ölçüsü ve 427 ↔ 413 birlikte test önerisi
düştü. Gerekçe §4, §5. Hiçbir U08 istatistiği hesaplanmadan kararlandı.

**10.4 md. 66m — md. 66f(a)'ya ek (1018 "son blok").** "Son k ayet" okumasıyla keşfin kendisi başarısız olduğu için son blok = sûre
sonundaki maksimal koşu (L ≥ 3), uygunluk sabit n_s ≥ 6 olarak tanımlandı. Tanım açıklamasıdır; değer hesaplanmadan kararlandı.

**10.5 Triyaj taslaklarından farklar (sapma değil; karar defterinin önceliği).** 7: "fasila_tipi" → `kafiye()` sınıfı; 466: Markov null ve
ana test düştü (66i); 427: bootstrap null ve ana test düştü (66i); 509: hipotez darlaştı (md. 66g), kırık işareti yok sayılır (md. 66b);
114: "en yüksek çeşitlilik penceresi" → sabit eşik (md. 66e); 1018: döngüsel kaydırma ana null (md. 57(3)). Aile tanımı (U.json) değişmedi;
1042 eki md. 56g.

**10.6 md. 66s ↔ md. 57(3) — 1018 duyarlılık null'u (2026-12-06 gece; kullanıcı "b").** md. 57(3) 1018'de duyarlılık null'unu çift koruyan
karıştırma olarak koymuştu (md. 66j-11 kolu aynen bırakmıştı). Denetim (B1, kâğıt üstü ispat): çift koruyan karıştırma son sembolü ve onun koşu
sayısını korur; "son koşunun sınıfı önceki kısımda yok" = "o sınıfın tek koşusu var" her çekimde sabittir → G* = G, p = 1; kol 2 duyarlılık
olduğu için 1018 ana kol geçse bile kendiliğinden "kırılgan" olurdu. Karar: kol 2 = bağımsız permütasyon (sınıf sayıları korunur). md. 57(3)'ten
sapmadır; hiçbir U08 istatistiği hesaplanmadan kararlandı.

**10.7 md. 66d ↔ md. 66h — 509 kollarının statüsü (md. 66u K5).** md. 66d(a) sûre 24 içeride kolunu "duyarlılık" diye anar; md. 66h aynı kolu
ve 509'un öteki bütün kollarını "betimleme" sayar. Ön-kayıt 66h'yi uygular (sonraki ve özel karar). Sonuç: 509'da kırılganı tetikleyecek
duyarlılık kolu yoktur; **509 hiçbir koşulda "kırılgan" olamaz.** Bu sonuç dondurma (Seviye 3) kartında kullanıcıya tek satırla gösterilir.

**10.8 md. 66t — md. 66j-7'ye ek (114 "hemen izleyen koşu").** Pencerenin son ayeti ile sonraki ayet aynı sınıftaysa yalnız pencereden sonraki
kısım sayılır. Tanım açıklamasıdır; keşifte (8:52 ب → 8:53 N) iki okuma özdeş; değer hesaplanmadan kararlandı.

**10.9 md. 66y ↔ md. 57(3), 66f, 66m, 66j-11 — 1018 göstergesi ve null'u döngüsel uzayda (2026-12-07; kullanıcı "N2").** Betik yapay
kipinde (md. 66j-23) sürüm 4'ün döngüsel kaydırması, sûre sonu etkisi olmayan blok yapılı Markov dizilerde α = 0,05'te 0,305 (çok kalıcıda
0,975) ret verdi: kesim noktasındaki koşu ikiye bölünüyor, kalan parçası "önceki kısım"a düşüyor (md. 66x). Matematikçi dört aday null'u
sınadı; ölçüt sınamadan önce yazıldı (blok yapılı kurulumda ret ≤ 0,075). Karar N2 (§7): gözlenen ve null aynı döngüsel uzayda; L kesimden
geriye kalan parça; kesimi içeren koşunun kesimden sonraki parçası önceki kısımda sayılmaz; sınıf döngüsel dizide tek koşu olmalı. **Sapma:**
sûre aynı sınıfla başlayıp bitiyor ve o sınıf başka yerde yoksa gözlenen gösterge 1 (sürüm 4'te 0). Kol 1, 3, 4, 6 aynı null'u alır; kol 7'de
önceki kısım = kesimi içeren döngüsel koşunun dışındaki ayetler, payda n − L; kol 2 (bağımsız permütasyon, md. 66s) değişmez. Gerçek veride
hiçbir U08 istatistiği hesaplanmadan kararlandı. Not (md. 66y): yazarın sınamadan önce yazdığı öncelik sırası harfiyen N3'ü (zaman tersinme)
seçerdi; N3'ün en küçük p'si 2^−d (d veriye bakmadan bilinemez; md. 27(13) ile çelişebilir); seçim kullanıcıya bırakıldı.

**10.10** (Dondurmadan sonra doğacak her değişiklik buraya gerekçesiyle eklenir; yukarıdaki metin değiştirilmez.)

---

## §11 Sürüm 0 açık noktaları — KAPANDI (md. 66i–p)

| # | Konu (sürüm 0) | Karar | Özü |
|---|---|---|---|
| 1 | 20:1 (طه) mukattaa | md. 66k ("b") | 20:1 dışlanır; liste 20 ayet; sapma kaydı §10.2 |
| 2 | Ham kolda mukattaa | md. 66l ("b") | tek etken: U+0653 silinmez, mukattaa dışarıda (kol 3) |
| 3 | 427 korpus istatistiği | md. 66i ("a") | 427 ana testsiz, yalnız betimleme |
| 4 | 427 ↔ 413 birlikte test | md. 66i | düştü; 413 Y sınıfında kalır |
| 5 | 427 / 466 keşif sûreleri | md. 66i | ana test yok; doğrulama kontrol korpusunda |
| 6 | 466 ölçü / null / 7 ile yön | md. 66i | 466 ana testsiz, yalnız betimleme |
| 7 | 114 pencere ve koşu | md. 66j-7 | hemen izleyen maksimal koşu; en büyük; yoksa 0; n ≥ 7 ve ≥ 5 sınıf (66t ile netleşti: yalnız pencere sonrası) |
| 8 | 114 / 1018 / 1042 birleştirme; 1042 istatistiği | md. 66n ("c") | 114, 1042 md. 66h; 1018 geçişli sûre sayısı; 1042 ana = m ≥ 4 oranı, n ≥ 4 ve ≥ 4 sınıf |
| 9 | 1042 Bakara dışlaması; k = 3 / 5 | md. 66o ("a") | sûre 2 ana kolda dışarıda; kol 1'de içeride, 2:196–203 pencereleri sayılmaz; k = 3 / 5 betimleme, m = k |
| 10 | 1018 son blok ve uygunluk | md. 66m ("a") | maksimal son koşu L ≥ 3; uygunluk n ≥ 6 |
| 11 | 1018 null teknik | md. 66j-11 | yapay komşuluk raporda; 420.000 çekim; kol 2 aynen (66s ile değişti: kol 2 bağımsız permütasyon) |
| 12 | Baskın sınıf eşitliği | md. 66j-12 | eşit en büyüklerin hepsi baskın |
| 13 | Etki ve GA | md. 66j-13 | (gözlenen − null ort.) / null sd + ham fark; 2.000 bootstrap %95; 7'de Fisher-z |
| 14 | Tohum ve kol numaraları | md. 66j-14 | `default_rng([aday, sûre, kol])`; kol 0–5, 6+ betimleme; bootstrap `[aday, 9000+kol]` |
| 15 | 66h ilkelerinin aileye genişletilmesi; n_s | md. 66j-15 | evet; n_s = mukattaa çıkarılmış ayet sayısı |
| 16 | Sınıf tablosu | md. 66j-16 | `betikler/u08_sinif.py` → `tablolar/u08_sinif.json` |
| 17 | Karakter envanteri | md. 66j-17 | denetçi yalnız son karakter envanterini okur |
| 18 | Hüküm dili ve kırılgan | md. 66p ("a") | global eşik; duyarlılık kolları kırılganı tetikler, betimlemeler tetiklemez |
| 19 | 7 beklenen saflık | md. 66j-19 | E kesin; istatistik P − E |
| 20 | n ≥ 10 okuması | md. 66j-20 | ana kolda alt sınır yok; kol 5 |
| 21 | 427 Mekkî/Medenî | md. 66i | düştü |
| 22 | 509 NPC teknik | md. 66j-22 | 420.000 çekimin tamamına karşı (gözlenen dahil); ortalamanın küçük ucu |
| 23 | Ana null'un sabitledikleri | md. 66j-23 | raporda tek cümle; denetçi yapay veride sınar |

---

## §12 Sürüm 1 yeni açıkları — KAPANDI (md. 66q; kullanıcı: "evet")

| # | Konu (sürüm 1) | Karar | Özü | İşlendiği yer |
|---|---|---|---|---|
| YENİ-1 | 66j-22'nin 114 ve 1042'ye uygulanışı | md. 66q | r. tur mid-p'si gözlenen dahil 420.000 çekime karşı; 114 ve 1042'de de | §3, §8 |
| YENİ-2 | Betimleme kollarında alt sınır | md. 66q | pencereye uyarlanır: 114 n ≥ pencere + 1 ve ≥ eşik sınıf; 1042 n ≥ k ve ≥ k sınıf | §3, §8 |
| YENİ-3 | 427 / 466 betimleme biçimi | md. 66q | sûre tablosu (H_s log2, sınıf sayısı, baskın pay, n_s) + log2 H'nin log n_s'ye doğrusal regresyon artığı; 20, 21, 23'ün artık sırası; p yok | §4, §5 |
| YENİ-4 | 509 kol 1'in adı | md. 66q | "sûre 24 içeride"; sayı koşuda yeniden sayılır | §6.1 |
| YENİ-5 | 6+ betimleme numaraları | md. 66q | aday başına metindeki sırayla; analitik betimlemeler numara almaz | §1.5, §3, §7, §8 |
| YENİ-6 | Elenenler dosyası | md. 66q | ayrı `tablolar/elenenler_u08.json` | §1.7 |
| YENİ-7 | 1018 göstergesi | md. 66q | n_s − L ≥ 3 koşulu eklenir; sağlamayan sûre / çekim 0 | §7 |
| YENİ-8 | 1042 kol 1 maske | md. 66q | karıştırma bütün sûre 2 dizisiyle, maske yalnız sayımda | §8 |
| YENİ-9 | 1042 betimlemeleri | md. 66q | "her ayet farklı" = sınıf tekrarlanmayan en uzun bitişik dizi; uzunluk eşli = n_s'si en yakın ±2 sûrenin oran ortalamasıyla fark, p yok (66u C5: "en yakın 4 sûre") | §8 |

Atanan betimleme kol numaraları (YENİ-5): 114 → 6 (5 / ≥ 4), 7 (7 / ≥ 6) · 1018 → 6 (L ≥ 5), 7 (azınlık < %10) · 1042 → 6 ("her ayet farklı"
koşusu), 7 (k = 3), 8 (k = 5) · 7, 427, 466, 509: yeni numara yok (betimlemeleri analitik ya da mevcut kolların çekimlerinden türer; md. 66r S2-1).

---

## §13 Sürüm 2 açıkları — KAPANDI (md. 66r; kullanıcı: "evet")

| # | Konu (sürüm 2) | Karar | Özü | İşlendiği yer |
|---|---|---|---|---|
| S2-1 | Mevcut kolun çekimlerinden türeyen betimlemeler | md. 66r | numara almaz; kaynak kolun çekimlerini aynen kullanır | §1.5 |
| S2-2 | 1018 kol 6 ve 7 | md. 66r | kol 6: L ≥ 5, n_s − L ≥ 5, n_s ≥ 10; kol 7: L ≥ 3, n_s − L ≥ 3, n_s ≥ 6, önceki kısımdaki pay < 0,10 | §7 |
| S2-3 | 1042 kol 1 pay / payda | md. 66r | maskelenmemiş pencerelerde oran; sûre 2'nin n_s ve "≥ 4 sınıf" sayımı bütün diziyle | §8 |

Açık nokta kalmadı.

### §13.1 Sürüm 3 denetimi — KAPANDI (md. 66s–u; rapor `notlar/denetim_okuma_sonu/rapor_U08_onkayit.md`)

| Koşul / madde | Karar | İşlendiği yer |
|---|---|---|
| K1 (B1) 1018 kol 2 sabit | md. 66s ("b") | §1.4, §7, §10.6 |
| K2 (B2) NFC sırası | md. 66u | §1.1 |
| K3 (B3) mid-p referansı | md. 66u | §1.5, §3, §6.1, §8 |
| K4 (B4) 114 koşu | md. 66t ("a") | §3, §10.8 |
| K5 (B5) 509 statü | md. 66u | §1.6, §10.7 |
| K6 (B6) §6.0 notu | md. 66u | §6.0 — YÖNETİCİ ekler (yazar §6.0'a dokunmadı) |
| K6 (B7) keşif etiketleri | md. 66u | §2, §3, §6.1, §7 |
| B8 aday 7 notu | md. 66u | §2 |
| C1–C15 | md. 66u | C1 §1.6 · C2 §1.6 · C3 §1.6 · C4 §6.1 · C5 §8 · C6 §8 · C7 §4, §5 · C8 §7 · C9 §6.1 · C10 §1.5 · C11 §0.1 · C12 §0 · C13 §5 · C14 §6.1 · C15 §1.6, §3, §6.1, §8 |

---

## §14 Sürüm 4 açıkları — KAPANDI (md. 66v; kullanıcı: "a")

**Karar (md. 66v):** 114 kol 6 / 7 ve 1042 kol 7 / 8 ana null (çift koruyan) + md. 66h birleştirmesi (sûre başına mid-p, ortak null, mid-p ortalaması); betimleme, payda dışı. Aşağıdaki metin tarihsel.

1. **[S4-1] 114 kol 6 / 7 ve 1042 kol 7 / 8'in null'u ve birleştirmesi.** md. 66u C6 yalnız 1042 kol 6'yı ("ana null; sûre başına mid-p +
   ortalama"), C8 yalnız 1018 kol 6 / 7'yi ("ana null") yazdı. 114'ün pencere kolları (6, 7) ve 1042'nin k = 3 / 5 kolları (7, 8) için null ve
   sûreler arası birleştirme yazılı değil. (a) hepsi ana null (çift koruyan) + md. 66h birleştirmesi (C6 ile aynı) · (b) yalnız sûre başına
   değerler, birleştirilmiş p yok. **Eğilim (a):** C6 / C8 ile tutarlı; bu kollar ana istatistiğin parametre varyantıdır.

---

## §15 Betik aşaması — KAPANDI (md. 66x–z)

| Konu | Karar | Özü | İşlendiği yer |
|---|---|---|---|
| 1018 ana null yanlılığı (betik raporu, yapay kip) | md. 66x ("A") | döngüyü hesaba katan null tasarlanır; kalibre olmazsa 1018 betimlemeye iner | §1.4, §7, §10.9 |
| 1018 null seçimi | md. 66y ("N2") | gözlenen ve null aynı döngüsel uzayda; kol 1, 3, 4, 6 aynı; kol 7 önceki kısım = kesimi içeren döngüsel koşu dışı, payda n − L; kol 2 değişmez | §1.4, §7, §10.9 |
| Betik AÇIK 1–8 | md. 66z ("Evet") | betikteki seçimler aynen | §0.1 madde 9–16 |

Sürüm 5 yazar eki §0.1-17 (1018 kol 2'de göstergenin k = 0 tanımı) md. 67a ile onaylandı.

## §16 Betik denetimi — KAPANDI (md. 67; rapor `notlar/denetim_okuma_sonu/rapor_U08_betik.md`)

| Madde | Karar | İşlendiği yer |
|---|---|---|
| S5-1 / K3 (1018 kol 2 göstergesi) | md. 67a | §0.1-17 |
| K1 (koşu öncesi SHA denetimi) | md. 67b | `tablolar/u08_parmak.json`; betikte `parmak_denetle()`; §9 |
| K2 (§9 doldurma) | md. 67c | §9 |
| K4 (eşik ≤; ddof = 0) | md. 67d | §0.1-18, 19 |
| Bayat metinler; 1018 kol 7 pay / payda | md. 67e | betik başlığı; §0 Sıra; §7 |
