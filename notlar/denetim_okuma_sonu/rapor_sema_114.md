# Denetim — Şema taslağı 1.1.3 → 1.1.4 fark teyidi (commit e3bc751d)

**Hüküm: KALIR (dar).** Değişikliklerin hepsi A'ya (`rapor_golge_kart.md` "Ek — md. 131 işleniş teyidi") ya da B'ye (md. 132 "Gereği" + `rapor_q27_kart.md` §2) bağlanıyor. Kapsam dışı değişiklik yok.
Bayt eşitliği, K-1 cümlesinin yeri, G-2b etiketi ve Q-57 örneği doğru. Kalma nedenleri dört dar madde: Z-1 (§12'de açık noktalar kayıtlı değil), Z-2 (eşleme tablosunda yanlış bir "değiştirilmedi" iddiası),
Z-3 ("lemmalarına ait" tanımı belirsiz), Z-4 (Q-57'de ertele yolu yok). Düzeltmeden sonra kısa bir fark teyidi yeter.

Denetçi: bağımsız denetim, Mercek Oturum 25 gece. HEAD = e3bc751d, HEAD~1 = c17da038. Kur'an üzerinde ölçüm yapılmadı. Yalnız 9:36 için ham morph `LEM` değerlerine ve bu değerlerin tetik / gölge / fark listelerine üyeliğine bakıldı. Bu bir araç tablosu bakışıdır, okuyucu verisi değil.

## 0. Otomatik denetimler ve SHA
- SHA'lar: şema HEAD~1 68a25d8a… → HEAD f52f9889…; taslak cb7cc2c1… → e115c737…; kuyruk HEAD~1 cdce2b2e… (eşleme dosyasındaki değerle aynı). **GEÇER.**
- `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0. **GEÇER.**
- `anahtar_denetim.py` (`betikler/` içinden, `PYTHONHASHSEED=0`): tabanla tek fark 2. satır ("taranan 83827"; taban 83696). BOZUK 258 = 258. Bu fark önceki denetimdeki farkla aynı; bu commit yalnız `.md` dosyalarını değiştirdi. **GEÇER.** Taban yenileme hâlâ ayrı bir Seviye 1 iş.
- `boyut_denetim.py`: rc 0.
- Çalışma ağacı: commit edilmemiş tek dosya `notlar/denetim_okuma_sonu/rapor_q48_q49_kart.md` (izlenmiyor). Bu işle ilgisi yok; yönetici bilsin.

## 1. Diff kapsamı (`git diff HEAD~1 HEAD`)
- Şema: 12 hunk. Bölümler: §0 durum (sat. 3–4), §3 (`ifade`), §4, §5 (K-1, tablo, satır şeması, varyant, çatışma, görünürlük), §6 (başlık, Ek satır, Körlük), §8 (üç satır), §9 (1.1.4 satırı), §11-4, §12-5, §12-7.
  Bunların hepsi eşleme tablosunda var ve A ya da B'ye bağlanıyor. `--word-diff` ile 47 silinen parça tek tek okundu. Hepsi "Q-27 bekliyor" / 7 dosya / varyant metni ya da A'nın istediği parçalar.
  Silinen kaynak atıflarından biri: "(a1) / (a2) bölmesi DNs (2)" (bkz. H-9). **GEÇER.**
- Taslak: başlık, durum, sürüm notu, §2, §3.2, §4, §6-1, §7-7, §8 (başlık, madde, satırlar), §10. Hepsi A'ya bağlı; §3.2 için aşağıdaki nota bakın. **GEÇER.**
- Kuyruk: UYARI (sat. 10) ve sabah sırası (sat. 27) B'ye (`rapor_q27_kart.md` §2) bağlı. Sondaki G-2b notu yerine Q-57 geldi; bu A K-2c. **GEÇER.**
- **Matematikçinin 9:36 düzeltmesi (taslak §3.2): uygun.** Eski cümle "sık geçen ve sık 'anlam dışı' okunan" diyordu; bu, ölçülmemiş bir sıklık iddiasıydı. Ayrıca ayette üç tetik olduğu için G-2b tanımıyla çelişiyordu.
  Ham morph ile doğrulandı: 9:36:12:1 يَوْم, 9:36:14:2 سَماء, 9:36:15:3 أَرْض tetik listesinde (26); 9:36:3:2 ve 9:36:8:1 شَهْر gölgede; fark 30'dan lemma yok.
  Düzeltme bir iddiayı kaldırıyor, yenisini getirmiyor. Q-57 örneğiyle uyumlu olması için de gerekli. Etiket eksiği: H-6.
- **§9 tarihî satırlara dokunmama kararı: uygun.** Değişiklik geçmişi kayıttır. 1.1.4 satırı bunu açıkça söylüyor.

## 2. Bayt eşitliği (kendim doğruladım)
- Şema §6 bloğu ile taslak §8 madde bloğu (`- **Gölge karşılaştırması** (` … `pilotta nasıl davrandığını betimler.\n`): **eşit**. 45 satır, 7623 bayt, sha256 b67f3b44aa10…; her dosyada tek geçiş.
- Şema §8 `golge_karsilastirma.py` satırının üç hücresi, taslak §8'deki satır kopyasıyla hücre hücre eşit.
- K-1 cümlesi ("paket denetimi (paket okuyucuya gitmeden önce; md. 131): … md. 132)"): şemada 1 kez geçiyor, sat. 349, `okuma2_girdi.py` satırında. Taslakta 2 kez geçiyor (§6-1 ve §8). Üç dosya da NFC. **GEÇER.**

## 3. K-1, G-2b, Q-57
- K-1: cümle pilottan önce koşan betiğe (`okuma2_girdi.py`) taşınmış. `golge_karsilastirma.py` satırında bunun yerine "paket denetimi bu satırda değil" yazıyor. **GEÇER.**
- K-2a: G-2b her geçtiği yerde etiketli. Şema: sat. 283, 315, 373 (iki parça), §11-4 (Q-57), §12-7 (Q-57). Taslak: durum, §2, §3.2, §4, §7-7, §8 madde ve satır, §10-5. Etiketsiz geçiş yok. **GEÇER.**
- Q-57 kartı:
  - Seviye 3 ve gerekçesi (md. 130) var. "Ne zaman önerildi" beyanı var. (a) / (b) için bedeller ve "Sade" satırı var. **GEÇER.**
  - Örnek 9:36: Arapça satır, `veri/kuran_veri.json` 9:36 `ar` değerinin NFC biçimiyle birebir aynı (ham korpus NFC değil). Meal, `notlar/okuma_metni.json` 9:36 `meal` ile birebir. Adresler ve tetik / gölge üyelikleri ham morph ile doğru. **GEÇER.**
  - Eğilim satırı ("Yönetici: yönetici belirleyecek · matematikçi görüşü: (a) …") usule uygun. **GEÇER.**
  - Silme listesinin tamlığı: depo genelinde `G-2b` geçen dosyalar şema, taslak, kuyruk ve üç kayıt dosyası (`GOLGE_md131_DEGISIKLIK.md`, `SEMA_114_DEGISIKLIK.md`, `rapor_golge_kart.md`). Betik yok (`golge_karsilastirma.py` henüz yazılmadı).
    Şemada 8 satır, taslakta 13 satır sayıldı. Listede olmayan tek geçiş şema §9 1.1.4 satırı (sat. 444). Bu tarihî kayıt, ama liste bunu söylemiyor (H-4). Bunun dışında liste tam.
  - **Z-4:** ertele seçeneği yok. Bkz. bulgular.

## 4. md. 132
- Kalan "Q-27 bekliyor" ifadesi: şemada yalnız §9 1.1 satırı madde 3'te (sat. 422; tarihî). Kuyruk sat. 49 ve 157 karara bağlanmış Q-3 / Q-18 kart metinleri. **GEÇER.**
- Tutarlı bulunanlar: paket 8 dosya (K-1, §5 varyant, §8); `katman` {`uc_k1`, `k_tetik`} (tablo, varyant, §8 denetimi); `gizli/`de `kalip`, `vakif` ve anlatı; gölge 51 ne pakette ne `gizli/`de; `aday_yanit[]` + `yerine_aday_id`; taban κ ve onay / el-ek ayrımı (§4, §5); §12-5 bağı; md. 85e ikinci daraltma beyanı (§5 varyant ve "Ön-dolgu görünürlüğü"; ilki md. 93b).
  `okuma2_girdi.py` denetimi md. 132 "Gereği" listesini ve `rapor_q27_kart.md` §2'nin sentetik sınamasını içeriyor. **GEÇER**, H-3 ve H-8 dışında.
- md. 132 "Gereği"ndeki satır numaraları 1.1.2'ye göre yazılmış (74bf1831). O sürümde sat. 397 = §11 madde 4. Bkz. Z-2.

## 5. `ifade` etiketi
Şu yerlerde etiket var: §3 (sat. 71–72, "(yönetici önerisi; şema dondurma kartında teyit)"), §5 varyant (sat. 196, tam dizge), §11-4, §12-5, §9 1.1.4.
Eksik ya da kısaltılmış: §5 tablo yasak desen (sat. 178; etiket yok) ve §8 `okuma2_girdi.py` (sat. 349; yalnız "`ifade` yönetici önerisi"). Bkz. H-2.

## 6. Açık kalanlar §12'de mi
**Hayır.** Bkz. Z-1.

## Bulgular

**Z-1 (zorunlu) — Dondurma öncesi açık iki nokta §12'de yok.**
- `vakif` adayının okuyucu alanı (B-5 (ii)) yalnız §5 sat. 197'de bir yan cümle olarak geçiyor ("açık nokta, dondurmadan önce kapanır"). §11'de ve §12'de yok.
- `kodkitabi.md`'de 🜂 tetik listesinin yer alıp almadığı ve yer alıyorsa tam 26 lemma olması (`rapor_q27_kart.md` §2) şemanın hiçbir yerinde yok. Yalnız `SEMA_114_DEGISIKLIK.md` "Yapılmayanlar" bölümünde "şemada açık" deniyor. Bu iddia doğru değil.
Düzeltme: §12'ye iki madde (12-8 `vakif` okuyucu alanı; 12-9 `kodkitabi.md` tetik listesi = 26 lemma), "dondurmadan önce kapanır" notuyla. §5 sat. 197 §12-8'e bağlanmalı.

**Z-2 (zorunlu; iddia–kanıt) — `SEMA_114_DEGISIKLIK.md`'de yanlış bir "değiştirilmedi" iddiası.**
Tablodaki "Eski sat. 397 ve 1.1 satırı madde 3 (§9) | değiştirilmedi" satırı yanlış. md. 132 "Gereği" ve `rapor_q27_kart.md` §2'deki satır numaraları 1.1.2'ye göre (74bf1831). 1.1.2'de sat. 397 = §11 madde 4 ("Q-27 kararı … sorulur").
Bu satır 1.1.4'te değişti: "Kapandı (md. 132 …)" notu eklendi ve md. 132'nin istediği iş yapıldı. Tablo ise bu satırı tarihî §9 satırıyla karıştırıyor ve "değiştirilmedi" diyor.
Düzeltme: satırı ayırın: "eski 397 = §11-4 → Kapandı notu" ve "§9 1.1 madde 3 → tarihî, değiştirilmedi". Tablonun başına satır numaralarının hangi sürüme göre olduğunu yazın.

**Z-3 (zorunlu; tanım) — "gölge / fark lemmalarına ait satır 0" belirsiz.**
Bu ifade dört yerde geçiyor: §5 tablo yasak deseni (sat. 178), §6 Körlük, §8 `okuma2_girdi.py` ve taslak §6-1. md. 132 ile kapsam `gizli/`yi de içine aldı.
"Ait" iki türlü okunabilir:
(i) adayı üreten lemma gölge ya da fark lemmasıdır;
(ii) adayın `aralik`'ı gölge ya da fark lemmalı bir token içerir.
(ii) okunursa, bir gölge ya da fark lemmasının üzerine düşen meşru `uc_k1`, `kalip` ya da anlatı adayları ya paketi durdurur ya sessizce düşer. Fark 30'da hava olayları ve sular var; karşıtlık işaretleri bu tokenlara düşebilir. Bu düşüş, gizli kümede seçici bir boşluk yaratır ve taban κ'yı etkiler. Adayın yokluğu da bir iz olur.
Düzeltme: tanım (i) olarak yazılmalı ("adayı üreten lemma / `kalip_kodu` kaynağı"). Sentetik bir sınama eklenmeli: gölge lemmalı token içeren `uc_k1` adayı korunur.

**Z-4 (zorunlu; usul emsali) — Q-57'de "şimdi karar verme / ertele" yolu yok.**
Seviye 3 kartlarda bu yol isteniyor (`rapor_golge_kart.md` B-7; `rapor_q27_kart.md` B-6). Burada ertelemenin bedeli özel: G-2b pilottan sonra eklenemez, yani erteleme pratikte (b) + sapma demek.
Düzeltme: ya (c) ertele seçeneği bu bedelle yazılmalı ya da kartta "ertele yok, çünkü …" satırı olmalı.

**Hafif**
- H-1: §3 sat. 70–71'de "betik … adayı çıkarır, **okuyucu onaylar**" sözü duruyor. Hemen ardından gelen "ifade adayı gizli … onay okuma sonrası eşlemedir" ile çelişiyor. "okuyucu onaylar" ifadesi "(md. 132 sonrası: bkz. aşağı)" diye işaretlenmeli.
- H-2: §5 tablodaki `ifade` yasağı aslında md. 132'nin katman kümesinden ({`uc_k1`, `k_tetik`}) çıkıyor. Yönetici önerisi olan kısım, `ifade` adayının `gizli/`de üretilmesi. Tablo ve §8 bu ayrımı tam etiketle yazmalı ("üretilip `gizli/`de tutulması: yönetici önerisi; şema dondurma kartında teyit").
- H-3: §5 tablo "gölge 51 ve fark kümesi 30 … (md. 132)" diyor. md. 132 yalnız gölge 51'i anıyor; fark 30 md. 131'den (taslak §6-1) geliyor. Atıf "md. 131; md. 132" olmalı.
- H-4: Q-57 silme listesine şu satır eklenmeli: "şema §9 1.1.4 satırı kayıt olarak kalır" (taslak sürüm notu için yazılana benzer).
- H-5: §12 başlığı "(1.1; 1.1.1'de güncellendi)". 1.1.4'te §12-5 ve §12-7 değişti; başlık güncellenmeli.
- H-6: Taslak §3.2 düzeltmesinde "okurken fark edildi" etiketi dosyanın kendisinde yok; yalnız `SEMA_114_DEGISIKLIK.md`'de var. Sürüm 2.1 notuna eklenmeli.
- H-7: Taslak §6-1'de "Paket betiği `ondolgu` / `k_tetik` alanlarına yalnız `tetikler: true` satırlarının girdiğini doğrular" cümlesi (a1) ile eskidi. `ondolgu.jsonl`'da `uc_k1` adayları da var; cümle `k_tetik` katmanına daraltılmalı.
- H-8: §4 (sat. 147) `kalip` ve `vakif` için "κ okuma sonrası eşlemeyle" diyor. §5 sat. 197 ise `vakif` κ'sının alan tanımlanmadan hesaplanamayacağını söylüyor. §4'e Z-1'deki §12-8'e atıf eklenmeli.
- H-9: §5'ten silinen "(a1) / (a2) bölmesi DNs (2)" kaynak atfı "Seçilmedi" satırına geri konabilir.

## GEÇER için gerekenler
Z-1 … Z-4. Hafifler önerilir. Sonra kısa bir fark teyidi yapılmalı: §6 / taslak §8 bayt eşitliği yeniden sınanır; yalnız bu satırların değiştiği diff ile gösterilir.
