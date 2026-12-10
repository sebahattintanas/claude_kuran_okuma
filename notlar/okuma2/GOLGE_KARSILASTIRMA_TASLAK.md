# Gölge karşılaştırması — tanım (matematikçi; sürüm 2.2, md. 131 uygulaması)

**Durum: KARAR VERİLDİ (md. 131, kullanıcı: "(c) 51 + fark kümesi 30"; G-2b bu kararın dışında: öneri; kullanıcı onayı bekliyor (Q-57)) — DONDURULMADI; şema ön-kaydıyla (`notlar/ONKAYIT_okuma2_sema_taslak.md` 1.1.5 §6) birlikte SHA ile donar.**

**Sürüm notu.**
- Sürüm 1 (c2a55576, 0df88b04…): Mercek Oturum 25 gece, 2026-12-10; kart taslağı. Denetim `notlar/denetim_okuma_sonu/rapor_golge_kart.md` KALIR (B-1…B-7, satır 105 ساعَة, Ek 2, O-1…O-4).
  Kullanıcıya denetimin Ek 1'deki düzeltilmiş kartı soruldu.
- **Sürüm 2 (bu dosya; Mercek Oturum 25 gece, 2026-12-11):** md. 131 seçeneği (c) işlendi — 51 birincil, fark kümesi 30 ikincil kol; 30'un listesi betikle türetildi
  (`tablolar/okuma2/golge_fark30.json`, §5); denetim B-5, B-6, ساعَة düzeltmesi, Ek 2'nin bütün maddeleri, §10-1 cümlesi ve O-1…O-4 işlendi (madde → yer eşlemesi
  `notlar/okuma2/GOLGE_md131_DEGISIKLIK.md`). Kart metinleri (B-1, B-2, B-3, B-7) soruldu ve kapandı; §9 yalnız kayıt.
- **Sürüm 2.1 (Mercek Oturum 25 gece, 2026-12-11; şema 1.1.4 ile):** md. 131 işleniş teyidi (`rapor_golge_kart.md` "Ek — md. 131 işleniş teyidi", KALIR): K-1 paket
  denetimi cümlesi şema §8 `okuma2_girdi.py` satırına (§6-1, §8); K-2a G-2b her geçtiği yerde "öneri; kullanıcı onayı bekliyor (Q-57)"; K-2b / K-2c kuyruk Q-57 (§10-5); §3.2 9:36 notu
  düzeltildi (ayette üç tetik var; sıklık iddiası kalktı; **okurken fark edildi**, matematikçi — etiket 2.2'de eklendi, denetim `rapor_sema_114.md` H-6); md. 132 (gölge `gizli/`de de yok) §6-1 ve maddeye. Eşleme `notlar/okuma2/SEMA_114_DEGISIKLIK.md`.
- **Sürüm 2.2 (Mercek Oturum 25 gece, 2026-12-11; şema 1.1.5 ile):** denetim `notlar/denetim_okuma_sonu/rapor_sema_114.md` (KALIR dar): Z-3 "gölge / fark lemmalarına ait satır 0"
  → "adayı üreten lemması (şema §5; Z-3) gölge / fark kümesinde olan satır 0"; aralığında gölge / fark lemmalı token geçen meşru aday düşmez (§6-1, §8 madde Körlük cümlesi, §8 K-1
  cümlesi; şemayla aynı dizgeler); H-6 2.1 notuna "okurken fark edildi" etiketi; H-7 §6-1 paket betiği cümlesi `k_tetik` katmanına daraltıldı. Eşleme `notlar/okuma2/SEMA_115_UYUM_v02_DEGISIKLIK.md`.

Okunanlar: KARARLAR md. 98b, 98c, 99a, 126–131; `notlar/okuma2/Q12_KART_kullanici.md`; `notlar/ONKAYIT_okuma2_sema_taslak.md` (§3 🜂 Mercek, §4, §5 Y-3, §6, §8, §11);
`notlar/ekip_masasi/okuma2_tur2/kozmolog.md` (KZ2 B `kacirilan` satırı); `ciktilar/kor/q26/diff.json` (073dc5244cfcd20cfb8a7d344b133e2af0a01acad93402a6d67b6e736d5c365a);
`tablolar/okuma2/k_tetik_listesi.json` (9bc96018638e44a291eea5d3e4e2ab0f68c76de98b4c99c52daedcbddf640bc8).
**Kur'an üzerinde sayım yapılmadı.** Bütün sayılar diff ve liste dosyalarındaki lemma kümelerinden gelir (küme işlemleri); sûre 37'ye bakılmadı. Örnek ayetler pilot dışındandır.

**Beyan (zorunlu satır; denetim B-4 (iii)).** Bu analiz Q-26 diff'i görüldükten sonra tasarlandı (md. 130: "Diff görüldükten sonra tasarlandığı kayda geçer"). Diff görülmeden
önceki ön-kayıtta böyle bir karşılaştırma yoktu; gölge listenin içeriği (51 lemma), sınıfları ve seçilme sayıları tasarım sırasında bilinmektedir. Ne zaman ne belirlendi:
1. tekrarın birincil düzey olması md. 126a'da diff'ten **önce**; gölge = 1. tekrar md. 130'da diff'ten **sonra**; çoğunluk eşiği (n > R/2, R = 3) diff'ten **önce**, planlanan R'den;
30'luk fark kümesi diff'ten **sonra** ortaya çıktı ve tamamen 2. ve 3. tekrarın ortak seçimidir (1. tekrar başka bir çekiliş olsaydı küme farklı olurdu).
Sûre 37'deki geçişler ve `kacirilan` kayıtları bilinmemektedir (pilot okunmadı).

---

## 1. Ne soruluyor (ve ne sorulmuyor)
Soru betimseldir: **"KZ2 A (26) tetik olarak donduğunda, kör ajanın 1. tekrarında bulunup KZ2'de olmayan 51 lemmanın pilottaki geçişleri, okuyucuların `kacirilan`
kayıtlarında ne ölçüde görünüyor; ve okuyucuların `kacirilan` kayıtlarının ne kadarı gölge geçişi içeriyor?"** (O-4: "açıklanıyor" yerine "gölge geçişi içeriyor".)
İkincil kol aynı soruyu fark kümesi (30) için sorar.
Eşik yok, hipotez yok, test yok, p yok, karar kuralı yok. Sonuç tek başına hiçbir listeyi değiştirmez; md. 98b'nin "pilottan sonra `kacirilan` verisiyle (b) yeni ön-kayıtla
yeniden sorulur" adımına **betimsel girdi** olur.
Karşılaştırılan `kacirilan` (§10-1 kapandı): **yalnız pilot (sûre 37) okuyucu A ve B kayıtlarındaki `kacirilan` alanı; `kacirilan` sınama ajanının yanıtları girmez.**

## 2. Girdiler (hepsi sayımdan önce SHA'lı ve donmuş)
| Girdi | Kaynak | Not |
|---|---|---|
| Tetik listesi (26) ve gölge liste (51) | `tablolar/okuma2/k_tetik_listesi.json` 9bc96018… (md. 130; dondu, 4da3b4f7) | tetik satırları `tetikler: true`, `kaynak: "KZ2 A"`, `sinif`; gölge satırları `tetikler: false`, `kaynak: "Q-26 ajan t1"`, `sinif_ajan_t1`, `secilme_sayisi` / `secilme_payda` (1–3 / 3); eşleşme alanı `lemma` (NFC) |
| Fark kümesi (30; ikincil kol, md. 131) | `tablolar/okuma2/golge_fark30.json` d4ec5f29… (betik `betikler/okuma2/golge_fark30.py` 51fa9a3f…; girdi diff 073dc524…, liste 9bc96018…, envanter 9c79c3ac…) | satırlar `lemma` (NFC), `envanter_anahtari` (ham), `sinif_cogunluk`, `sinif_tekrar`, `secen_tekrarlar`, `secilme_sayisi`, `tetikler: false`, `kaynak: "Q-26 çoğunluk − gölge"` |
| Tetikli ayet kümesi | betik, morph + 26 `tetikler: true` satırından kurar (aynı NFC eşleşmesi, aynı katman); §8 tetikleyici betiğinin **yalnız 🜂** çıktısıyla karşılaştırılır | kalıp / uç tetikleri sayılmaz (B-5); eşit değilse betik durur |
| Okuyucu kayıtları | pilot (37) okuyucu A ve B, R = 3 (md. 97a), kilitli ve SHA'lı | yalnız `kacirilan` alanı; G-2b kalırsa (öneri; kullanıcı onayı bekliyor (Q-57)) ayrıca `tetik_gecerli` okunur |
| Adres eşlemesi | `birim_no` → s:a:k, okuma sonrası betik (§1, K-2) | token aralıklarını morph kelime adreslerine çevirir |
| Morph | `veri/morph.txt` 742bfac5… (ham) ve `tablolar/morph_duzeltme.json` f0ab7100… | birincil katman: ham (§3.4) |

## 3. İşlemsel tanımlar
3.1 **Gölge geçişi (B-6):** sûre 37'de bir kelimenin (morph s:a:k) herhangi bir segmentinin `LEM` değerinin NFC biçimi, `k_tetik_listesi.json` gölge satırının **`lemma`**
alanına (NFC) eşit. **`envanter_anahtari` eşleştirmede kullanılmaz:** gölgede 4 lemmada (أَهِلَّة، خُنَّس، عَشِيَّة، كُنَّس) ve fark kümesinde 1 lemmada (صَيِّب) ham anahtar
NFC'den farklıdır; ham anahtarla eşleştirme bu lemmaları sessizce düşürür. Sayım birimi kelimedir; aynı ayette iki geçiş iki sayılır. Ayet düzeyi: en az bir gölge geçişi taşıyan ayet.
**Fark kümesi geçişi** aynı tanımla `golge_fark30.json` `lemma` alanından.

3.2 **Tetikli ayet, erişilebilir / erişilemez geçiş (B-5).** **Tetikli ayet = 26 🜂 tetik lemmasından (`tetikler: true`) en az birini taşıyan ayet; kalıp / uç tetikleri
sayılmaz.** (§8 tetikleyici betiği üç tür tetik üretir — B3 tanım kalıbı, uç işareti, 🜂; `kacirilan`ın birimi yalnız 🜂 bakımından tetiklenmemiş ayettir, şema §3.)
- **erişilebilir geçiş** = tetiksiz ayetteki gölge geçişi (okuyucu bunu `kacirilan` olarak yazabilir);
- **erişilemez geçiş** = tetikli ayetteki gölge geçişi (o ayette `kacirilan` alanı açılmaz; yapı gereği görünmez).
Örnek (pilot dışı; denetim §2'de ham morph ile teyitli): 9:36'daki iki شَهْر geçişi (9:36:3:2, 9:36:8:1) erişilemezdir (ayette يَوْم 9:36:12:1, سَماء 9:36:14:2, أَرْض 9:36:15:3
tetiktir); 2:189'daki أَهِلَّة (2:189:3:2) erişilebilirdir (ayette 26 tetikten hiçbiri yok). Bütün oranların paydası **erişilebilir geçiş**tir; erişilemez geçiş yalnız sayı olarak yazılır.
Not (O-2): 9:36'da üç 🜂 tetik var (يَوْم, سَماء, أَرْض); يَوْم burada "yarattığı gün" anlamında zaman sözcüğüdür. Bir tetiğin `anlam dışı` okunduğu ayette gölge geçişi yine
erişilemez kalır; bunun ne kadar olduğunu G-2b betimsel satırı (§4; öneri; kullanıcı onayı bekliyor (Q-57)) sayar. G-2b ayeti ancak bütün tetikleri `anlam dışı` ise sayar; 9:36'da yalnız يَوْم
`anlam dışı` okunsa ayet G-2b'ye girmez. (Sürüm 2'deki "9:36'yı erişilemez yapan يَوْم'dur; sık … anlam dışı okunan" cümlesi kalktı: ayette üç tetik var, sıklık ölçülmedi.)

3.3 **`kacirilan` kaydı (K-kayıt):** okuyucunun tetiksiz bir ayette `var` dediği satır; ifade token aralığı ve önerilen sınıf ile (KZ2 B: {yok / var + ifade + önerilen sınıf}).
Yalnız pilot okuyucu A ve B kayıtları (§1). Alt alan adları şema dondurulurken kesinleşir; bu taslakta `durum`, `ifade` (token aralığı), `sinif` diye anılır. Aralık, adres
eşlemesiyle s:a:k kelimelerine çevrilir.
**Kardinalite (O-1; şema dondurma işi):** ayet başına K-kaydı sayısı (tek / çok) şemada yazılı değil. Tek kayıt olursa, iki ayrı yerde gölge geçişi taşıyan ayette sıkı eşleşme
yapı gereği eksik sayar; bu durumda G-3 sıkı sonucu ayet düzeyiyle birlikte raporlanır. Maddeye bağımlılık olarak yazıldı.

3.4 **Katman (O-3):** gölge geçişleri tetik betiğiyle aynı katmanda bulunur: **ham morph** (tetikler ham morph'tan; DN5). md. 93b gereği aynı sayım düzeltilmiş katmanla da
yapılır; iki katman arasında geçiş farkı 0 değilse iki sonuç da yazılır ve fark eden kelimeler (s:a:k, iki `LEM`) tam listelenir. **K-kaydı kategorisi (§3.7) ham katmanda
belirlenir.** (Denetim O-3'e göre bugünkü `morph_duzeltme` f0ab7100'de tek `LEM` değişikliği 4:105:10:1'dedir ve hiçbir listede yoktur; fark yapı gereği 0 beklenir, yine de sayılır.)

3.5 **Eşleşme (bir geçiş "işaretlendi"):**
- **sıkı (birincil):** aynı ayette o okuyucunun bir K-kaydı var ve kaydın token aralığı geçişin kelimesini içerir (±0 kelime);
- **gevşek (ikincil):** aynı ayette o okuyucunun en az bir K-kaydı var (aralığa bakılmaz).

3.6 **Okuyucu-tekrar düzeyi:** pilotta 2 okuyucu × 3 tekrar = 6 okuma (md. 97a). **Birincil:** okuyucu A 1. tekrar ve okuyucu B 1. tekrar, **ayrı ayrı** (havuzlanmaz;
md. 126a "önceden belirlenmiş 1. tekrar birincil" emsali). **İkincil:** her erişilebilir geçiş için m = onu işaretleyen okuma sayısı (0–6) ve m'nin dağılımı.

3.7 **K-kaydının kategorisi:** her K-kaydı, aralığındaki kelimelerin lemmalarına göre tek kategoriye düşer; **öncelik sırası `golge` > `fark30` > `tetik` > `diger`** (ilk tutan):
`golge` (aralıkta ≥ 1 gölge geçişi) · `fark30` (gölge yok, aralıkta ≥ 1 fark kümesi geçişi; eski adı `cogunluk_ek`) · `tetik` (aralıkta 26 KZ2 lemmasından biri; tetiksiz ayette
**0 beklenir** — 0 değilse tetik kümesi ile morph arasında tutarsızlık vardır, betik durur ve denetçiye gider) · `diger` (aralıkta liste lemması yok: fiil, hava olayı, çok
kelimeli ifade vb.). `diger` kayıtların aralık lemmaları tam olarak yazılır (yorumsuz).

## 4. Raporlanacak sayılar (hepsi sayı; oranlar yanında Wilson %95 GA)
GA notu: aynı lemma ve aynı ayet tekrarları bağımsız değildir; Wilson GA yalnız **ölçek göstergesi**dir, çıkarım için kullanılmaz. Her oranın yanında lemma-tür düzeyindeki
karşılığı da verilir.

| No | Sayı | İşlemsel tanım (alanlar) |
|---|---|---|
| G-1 | Gölge geçişi (pilot) | §3.1; toplam kelime, ayet, farklı lemma (tür) sayısı; katman §3.4 |
| G-2 | Erişilebilir / erişilemez ayrımı | §3.2; G-1'in iki parçası (kelime, ayet, tür); payda budur |
| G-2b | Erişilemez geçişin "anlam dışı" tetikli payı (O-2) — **öneri; kullanıcı onayı bekliyor (Q-57)** | erişilemez geçişlerden, ayetteki bütün 🜂 tetikleri o okuyucunun t1 `tetik_gecerli` kaydında `anlam dışı` olan ayetlerdekiler; okuyucu başına sayı. md. 131 kartının kısa listesinde yoktu, md. 131 seçimi kapsamaz; Seviye 3, şema dondurma kartıyla birlikte ayrı ve örnekli sorulur; `tetik_gecerli` kardinalitesi ve `belirsiz` sayımı şema §12-7 |
| G-3 | İşaretlenen erişilebilir geçiş | §3.5 sıkı (birincil) ve gevşek; okuyucu A t1, okuyucu B t1 ayrı: x / G-2 erişilebilir, Wilson GA; lemma-tür düzeyinde "en az bir geçişi işaretlenen tür / erişilebilir tür"; ayet başına tek K-kaydı ise ayet düzeyiyle birlikte (O-1) |
| G-4 | m dağılımı | §3.6 ikincil; m = 0…6 için geçiş sayısı; 6 okumanın hiçbirinde işaretlenmeyen geçişlerin lemma listesi **tam** |
| G-5 | K-kaydı sayısı ve kategori dökümü | okuyucu A t1, B t1 ayrı: toplam K-kaydı; `golge` / `fark30` / `tetik` / `diger` sayıları (§3.7) |
| G-6 | K-kayıtlarında `golge` payı (O-4) | G-5'te `golge` / toplam K-kaydı (okuyucu başına, t1); ayrıca ayet düzeyi: K-kaydı olan tetiksiz ayetlerden gölge geçişi taşıyanların oranı |
| G-7 | Sınıf düzeyi kırılım | G-1…G-3 ve G-6, `sinif_ajan_t1`'e göre (A1 8, A2 8, A3 23, A4 12 — listede donmuş); kozmologun diff sonrası grup adları (gün vakitleri, takvim…) **kullanılmaz** |
| G-8 | Seçilme sayısına göre kırılım | G-3, `secilme_sayisi`na göre: 3/3 (44 lemma), 2/3 (4), 1/3 (3); 1/3 satırının üç lemması (حِجَج، رَجْفَة، مَطْلَع — gölgede olup çoğunlukta olmayanlar, `golge_fark30.json` `golge_cogunluk_disi`) adıyla yazılır |
| G-9 | Sınıf uyumu | sıkı eşleşen geçişlerde K-kaydının önerilen sınıfı = `sinif_ajan_t1` mi: **eşit / farklı / boş** (boş = önerilen sınıf yazılmamış) sayıları (κ yok; şema §4 "`kacirilan` α yok") |
| G-10 | Tutarlılık satırı | `tetik` kategorisi sayısı (0 beklenir); ham / düzeltilmiş katman farkı ve fark eden kelimeler; adres eşlemesinde düşen aralık sayısı (0 beklenir); tetikli ayet kümesi = tetikleyici 🜂 çıktısı |

**İkincil kol (fark kümesi 30; md. 131 (c)):** G-1, G-2, G-3 (sıkı ve gevşek; A t1, B t1 ayrı) ve G-5'teki `fark30` satırı. G-7 / G-8 uygulanmaz (30'un hepsi A1, hepsi 2/3).
İkincil kol ayrı tabloda yazılır, birincil sayılarla toplanmaz.

Hesap yok: κ / α, okuyucular arası uyum, "kaçırma oranı" tahmini, tetik duyarlılığı (o, ayrı `kacirilan` sınamasının işidir; §7-2), herhangi bir eşik ya da karşılaştırma testi.

## 5. Çoğunluk listesi — karar ve fark kümesi (md. 131)
Küme ilişkisi (diff'ten): çoğunluk yalnız-ajan 78 = gölgeyle ortak 48 + **yalnız çoğunlukta 30**; gölgede olup çoğunlukta olmayan 3 (حِجَج، رَجْفَة، مَطْلَع; her biri 1/3).
Yalnız çoğunluktaki 30 lemmanın **hepsi A1** ve hepsi 2/3 (yalnız 2. ve 3. tekrar).
**İçerik (B-3; denetçinin kaba ayrımı, ölçüm değil):** hava olayları ≈13, sular ≈6, yeryüzü şekilleri ≈9, iki yer adı. Hava olayları kısmı md. 98b'de seçilmeyen
"(b) + ışık / atmosfer" kapsamına, su ve yeryüzü kısmı A1 ölçüt belirsizliğine (md. 130 sınırı) girer; küme bu iki ayrı sorunun **birleşimine** yakındır (sürüm 1'deki
"kesişim" / "tam bu kapsam" ifadeleri yanlıştı, düzeltildi).

**Karar (md. 131): (c) 51 birincil + fark kümesi 30 ikincil kol.** Seçilmedi: (a) 78'in tamamı ikincil · (b) yalnız 51 · (d) şimdi karar verme. Yönetici (b), ikinci (c);
matematikçi görüşü (c), ikinci (b). Bedel (kartta yazıldığı gibi): 30'luk küme diff'ten sonra ortaya çıktı (78 − 51) ve tamamen 2. ve 3. tekrarın seçimi; 1. tekrar başka bir
çekiliş olsaydı küme farklı olurdu; bir kol daha eklenir.

**Türetim: şimdi, betikle, dondurulmuş dosyaya (seçim ve gerekçe).** İki yol vardı: (i) listeyi şimdi betikle türetip SHA'lı bir dosyaya yazmak; (ii) sayım betiğinin pilottan
sonra diff'ten türetmesi. **(i) seçildi.** Gerekçe: (1) liste pilottan önce görünür ve denetlenebilir (denetçi "fark teyidi" md. 131 gereği bu dosya üzerinden yapılır);
(2) sayım betiği yalnız SHA'sı bilinen bir dosyayı okur, türetim mantığı sayım betiğinin içinde gizli kalmaz ve sayım betiğinde bir hata listeyi sessizce değiştiremez;
(3) girdilerin üçü de zaten donmuş (diff 073dc524…, liste 9bc96018…, envanter 9c79c3ac…), dolayısıyla şimdi türetmek hiçbir bilgiyi önceden kullanmaz; (4) aynı desen
md. 130'da `k_tetik_dondur.py` → `k_tetik_listesi.json` ile kuruldu. Türetim kuralı (kesin): `fark = {NFC(l) : l ∈ diff.toplu.cogunluk.yalniz_ajan} − {o.lemma : o ∈ liste.golge_liste}`;
betik ayrıca liste dosyasının gölge kümesinin diff 1. tekrar yalnız-ajan kümesine eşit olduğunu, 78 = 48 + 30'u, 30'un hepsinin A1 ve `secen_tekrarlar = [2, 3]` olduğunu,
tetik listesiyle kesişimin boş olduğunu ve NFC'yi sınar (10/10 GEÇER); zaman damgası ve rastgelelik yok; iki koşu aynı SHA (d4ec5f29…).

**Fark kümesi (30; `tablolar/okuma2/golge_fark30.json` d4ec5f29ad1d1cee56e1ac658b599e9e870029110e4594d435f0a34fd13cab50; `lemma` NFC; hepsi `sinif_cogunluk` A1, iki tekrarda da A1;
`secilme_sayisi` 2/3; `secen_tekrarlar` [2, 3]):**

| # | lemma | # | lemma | # | lemma |
|---|---|---|---|---|---|
| 1 | أَحْقاف | 11 | ساحِل | 21 | مَطَر |
| 2 | أَوْدِيَة | 12 | سَيْل | 22 | مَوْج |
| 3 | إِعْصار | 13 | شاطِئ | 23 | مُزْن |
| 4 | بَرَد | 14 | صاعِقَة | 24 | نَهَر |
| 5 | بَرّ | 15 | صَيِّب (ham envanter anahtarı NFC değil) | 25 | وابِل |
| 6 | بَرْق | 16 | طَوْد | 26 | واد |
| 7 | ثَرَى | 17 | طُوفان | 27 | وادِي |
| 8 | جُودِيّ | 18 | عارِض | 28 | وَدْق |
| 9 | رَعْد | 19 | غَمام | 29 | يَمّ |
| 10 | رَواسِي | 20 | غَيْث | 30 | يَنبُوع |

Sıra: `lemma` alanına göre Python dizge sırası (NFC kod noktası), dosyadakiyle aynı. Sınıf ve seçilme sütunları bütün satırlarda aynı olduğu için tabloda tekrarlanmadı.

## 6. Zaman, sıra, körlük
1. **Gölge liste ve fark kümesi kimseye gitmez:** okuyucu A / B paketlerine, `kacirilan` sınama ajanına, meal yargıcına, "hangi sûre?" sınamasına girmez (md. 130). Paket betiği
   `k_tetik` katmanına yalnız `tetikler: true` satırlarının girdiğini doğrular (`ondolgu.jsonl`'daki `uc_k1` adayları işaret kalıplarından gelir; md. 132; 2.2, H-7); gölge ve fark lemmaları metinde doğal olarak geçer, hiçbir alan onları işaretlemez.
   Şema §8 `okuma2_girdi.py` satırına (paket okuyucuya gitmeden önce; `golge_karsilastirma.py` satırına değil — o betik pilot kilidinden sonra koşar; denetim K-1) şu cümle:
   "paket denetimi (paket okuyucuya gitmeden önce; md. 131): adayı üreten lemması (şema §5; Z-3) `golge_liste` / `fark_kumesi` kümesinde olan işaret / ön-dolgu satırı 0 (ne `ondolgu.jsonl`'da ne `gizli/ondolgu_gizli.jsonl`'da; md. 132)". md. 132 gereği gölge 51 `gizli/ondolgu_gizli.jsonl`'a da girmez.
2. **`kacirilan` sınama örneklemi** (şema §6, n₀ = 300 / n₁ = 100) yalnız 26 tetikle tabakalanır; gölge liste ve fark kümesi örneklemeye girmez.
3. **Sayım pilot kilidinden sonra:** bütün okuyucu kayıtları kilitlenip SHA'ları yazıldıktan ve adres eşlemesi yapıldıktan sonra, tek betik (`betikler/okuma2/golge_karsilastirma.py`,
   `PYTHONHASHSEED=0`, rastgelelik yok) koşar. Betik ve bu dosya pilottan **önce** SHA ile donar (şema dondurmasıyla birlikte; SHA'lar dondurma commit'inde şema §8'e yazılır;
   çelişkide şema maddesi geçerli). Ara sonuç görülmez; betik bir kez koşar.
4. Sayımı yapan ve okuyan uzmanlar pilot kayıtlarını değiştiremez (kilit). Rapor md. 98b'nin "(b) yeniden sorulur" kartından **önce** yazılır ve o karta girdi olarak eklenir.
5. Kota (md. 131): ajan çağrısı yok → gerçek koşu kotasına girmez. Açık ön-kayıt: madde Okuma 2 şema ön-kaydına girer, yeni ön-kayıt açılmaz.

## 7. Ne kanıtlamaz / bilinen sınırlar
1. **Gölge listenin doğruluğunu kanıtlamaz.** Yüksek işaretlenme "bu lemmalar tetik olmalıydı" demek değildir; düşük işaretlenme "gölge liste yanlış" demek değildir
   (`kacirilan` açık uçlu, emeğe bağlı bir alandır; şema §3–4'te α bu yüzden yok). Bağlamda kozmik olmayan gölge geçişleri (ör. سَبْت "Sebt [günü]", غَد "yarın" mecazen
   "âhiret") işaretlenmemekte haklı olabilir; gölge geçişlerinde `tetik_gecerli` yoktur. (Sürüm 1'deki ساعَة örneği yanlıştı: ساعَة KZ2 A4 tetik lemmasıdır, gölgede değil.)
2. **Tetik duyarlılığını ölçmez.** Duyarlılık, ayrı `kacirilan` sınamasının işidir (şema §6: T / (T + N₀·p̂/d), tüm metin örneklemi). Bu karşılaştırma onun yerine geçmez ve
   onunla birleştirilmez.
3. **37 sızıntısını ölçmez** (Q-12 kartı sınır 2).
4. **Tek sûre, tek tür:** sûre 37 kısa ayetli, belirli bir anlatı yapısındadır; gölge lemmalarından birkaç türün geçmesi olasıdır, G-7 hücreleri küçük kalabilir. Küçük hücre
   ayrıca işaretlenmez, sayı olduğu gibi yazılır; oran yorumlanmaz. Fark kümesi (30) için de aynı.
5. **Kur'an'a dair bir bulgu değildir**; özgülük iddiası kurulamaz (md. 53d). Ölçülen şey bir okuma aracının (tetik listesi + okuyucu) davranışıdır.
6. **Diff sonrası tasarım:** tanım, gölge listenin ve fark kümesinin içeriği bilinerek yazıldı; eşik ve hipotez olmaması bunu kısmen dengeler, ortadan kaldırmaz.
7. **Yapısal kör nokta:** erişilemez geçişler (§3.2) hiçbir okumada görünemez; gölgenin tetikli ayetlerde ne kattığı bu tasarımla bilinmez (G-2b — öneri; kullanıcı onayı bekliyor (Q-57) — tutulursa yalnız bir sayı verir).
8. **Fark kümesi tek çekilişe bağlıdır** (§5 bedel); 30'un `kacirilan`'da görünmesi okuyucunun donmuş A1 ölçütünü geniş okuduğunu da gösterebilir — bu ayrılmaz, raporda yazılır.

## 8. Şema ön-kaydına giren madde (md. 131; `notlar/ONKAYIT_okuma2_sema_taslak.md` 1.1.5 §6, `kacirilan` duyarlılığı maddesinden sonra; aşağıdaki metinle bayt bayt aynı)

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

Şemadaki §8 betik tablosu satırları (1.1.3'te eklendi; 1.1.4'te `golge_karsilastirma.py` satırı düzeltildi ve `okuma2_girdi.py` satırına paket denetimi cümlesi girdi):
- `golge_fark30.py` | `tablolar/okuma2/golge_fark30.json` (d4ec5f29…) | sınama 10/10 (30; 48 + 30 = 78; hepsi A1 ve [2, 3]; tetikle kesişim boş; NFC; sıra); iki koşu aynı SHA; girdi SHA'ları tam değerle denetlenir. **Koştu** (çıktı pilottan önce; Kur'an ölçümü yok).
- `golge_karsilastirma.py` (md. 131) | gölge karşılaştırması G-1…G-10 (+ G-2b: öneri; kullanıcı onayı bekliyor (Q-57)), birincil (51) ve ikincil (30) kol (§6 madde) | **DONMADI; pilot kilidinden sonra bir kez.** Sentetik kayıtla birebir beklenen sayılar; NFC / NFD sentetik test; 5 NFC-dışı envanter anahtarlı lemma (gölge 4 + fark 1) sentetik girdide `lemma` ile eşleşir; kalıp / uç tetikli ama 🜂 tetiksiz sentetik ayet erişilebilir sayılır; `tetik` kategorisi sentetik tutarsızlıkta durur; tetikli ayet kümesi tetikleyici 🜂 çıktısından farklıysa durur; aynı girdiyle iki koşu aynı SHA; G-2b kalırsa (Q-57) `tetik_gecerli` = `anlam dışı` (bütün tetikler), karışık (bir tetik `anlam dışı`, öteki değil) ve `belirsiz` sentetik ayetlerle birebir beklenen sayılar (paket denetimi bu satırda değil: `okuma2_girdi.py` satırı)
- `okuma2_girdi.py` satırının denetim sütununa eklenen cümle (1.1.4; denetim K-1; 1.1.5'te Z-3 "üreten lemma"; şemadakiyle aynı dizge): paket denetimi (paket okuyucuya gitmeden önce; md. 131): adayı üreten lemması (şema §5; Z-3) `golge_liste` / `fark_kumesi` kümesinde olan işaret / ön-dolgu satırı 0 (ne `ondolgu.jsonl`'da ne `gizli/ondolgu_gizli.jsonl`'da; md. 132)

§9 değişiklik geçmişine: "1.1.2 → 1.1.3: md. 131 — gölge karşılaştırması pilot bölümüne eklendi (diff sonrası tasarım; betimsel; 51 birincil + 30 ikincil)."
1.1.4'te: md. 131 işleniş teyidi K-1 / K-2 (şema §9 1.1.4 satırı). 1.1.5'te: Z-3 üreten lemma tanımı (şema §9 1.1.5 satırı).

## 9. Kullanıcı kartı (kayıt)
Sorulan kart: denetimin Ek 1'deki düzeltilmiş kartı (`notlar/denetim_okuma_sonu/rapor_golge_kart.md` satır 108–156): B-1 (eğilim satırı "Yönetici … · Matematikçi görüşü"),
B-2 (mealler Okuma 1 mealinden, `notlar/okuma_metni.json`; Arapça korpustan NFC, ayetin başı), B-3 (fark kümesinin içeriği birleşim olarak), B-4 (açık ön-kayıt 1, kota bilgisi,
"ne zaman önerildi" beyanı), B-7 (bedel sütunu + (d) seçeneği) o kartta işlendi. Kullanıcı yanıtı: "(c) 51 + fark kümesi 30" (md. 131). Sürüm 1'in §9 kart taslağı
(c2a55576) bu yüzden kaldırıldı; tarihçe git'te.

Örnek ayetler (kartla aynı, Okuma 1 meali):
- **2:189** يَسْـَٔلُونَكَ عَنِ ٱلْأَهِلَّةِ ۖ قُلْ هِىَ مَوَٰقِيتُ لِلنَّاسِ وَٱلْحَجِّ … — "Sana hilâlleri soruyorlar. De ki: "Onlar insanlar ve hac için vakit ölçüleridir." …" (erişilebilir)
- **9:36** إِنَّ عِدَّةَ ٱلشُّهُورِ عِندَ ٱللَّهِ ٱثْنَا عَشَرَ شَهْرًۭا فِى كِتَٰبِ ٱللَّهِ يَوْمَ خَلَقَ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ … — "Allah katında ayların sayısı, gökleri ve yeri yarattığı gün Allah'ın kitabında on ikidir; …" (erişilemez)

## 10. Açık noktalar (sürüm 2.2 durumu)
1. **`kacirilan`ın iki kaynağı — kapandı.** Yalnız pilot okuyucu A ve B kayıtları; sınama ajanının yanıtları girmez (kartta ve maddede aynı cümle).
2. **Alt alan adları (`durum`, `ifade`, `sinif`) ve ayet başına K-kaydı sayısı (O-1) — şema dondurma işi.** Maddede bağımlılık olarak yazılı; kullanıcıya ayrıca sorulmaz.
3. **Kota — kapandı** (md. 131: ajan çağrısı yok, gerçek koşu kotasına girmez).
4. **Liste dosyası — kapandı** (4da3b4f7; alan adları maddede dosyadakiyle aynı: `kaynak: "Q-26 ajan t1"`, `sinif_ajan_t1`, `secilme_sayisi` / `secilme_payda`).
5. **G-2b — öneri; kullanıcı onayı bekliyor (Q-57).** G-2b (O-2) md. 131 kartının kısa sayı listesinde yoktu; önceden yazılmazsa pilottan sonra eklenemeyeceği için maddeye alındı ve işaretlendi.
   Kuyruk maddesi Q-57 (`notlar/KUYRUK_okuma2.md`; Seviye 3, şema dondurma kartıyla birlikte, ayrı ve örnekli). (b) seçilirse silinecek yerlerin **tam listesi** Q-57'dedir
   (şema §6 madde iki yer + §8 iki yer + §11 madde 4 notu + §12-7'nin G-2b kısmı; bu dosyada sürüm notu, §2, §3.2, §4, §7-7, §8 madde ve satır, bu madde); yalnız §4 satırını silmek yetmez (denetim K-2b).
