# Denetim — Aile 3 Aşama 0 (taban taslağı + T14 sentetik güç analizi): **GEÇER** (koşullu düzeltmelerle)

Denetçi, 2026-12-07. Kapsam: commit'lenmemiş 5 yol (`betikler/aile3_taban.py`, `tablolar/aile3_donusum_taslak.json`,
`ciktilar/aile3/` [taban_envanter.json, t14_guc.json, 6 parça], `betikler/aile3_t14_guc.py`, `notlar/AILE3_ASAMA0_rapor.md`).
Dayanak: md. 71c, 71d, 71e, 71h, 53d; KRIPTOLOG_TUR3 §2.0, §2.7, §2.8, §3.1, §3.3.
Hüküm gerekçesi: körlük ihlali yok, sayısal iddiaların hepsi tam taramayla doğrulandı, T14 bütünüyle bit düzeyinde yeniden üretildi.
Kayıt engelleyen (K) bulgu yok. C bulguları commit'ten önce raporda / betikte düzeltilmeli; C3 (kart seviyeleri) yöneticinin kararı.

Bu denetimde Kur'an verisi üzerinde hesaplananlar: yalnız tip kümeleri, tip sayıları, evet/hayır ve konum (37:130). Sıklık basılmadı.

## 1. Otomatik denetimler

- `cd tablolar && python ../betikler/turkce_denetim.py` → **0** karşılıksız kök (6236 ayet).
- `anahtar_denetim.py` (`betikler/` içinden, PYTHONHASHSEED=0) → taban ile **diff ≠ 0** (taranan 82.771 / BOZUK 74; taban 31.102 / 70).
  Fark önceden biliniyor (rapor_K3_onkayit_0 C15: taban eskiliği). Fark satırlarında `aile3` geçmiyor; Aile 3 dosyalarından yeni BOZUK yok.
- Yeni üç metin dosyası NFC (betik, taslak JSON, rapor).
- `boyut_denetim.py`: okuma metni değişmediği için uygulanmadı.

## 2. Körlük (madde 1)

- `aile3_t14_guc.py`: import yalnız `json, os, sys, time, math, numpy, scipy.stats.poisson`. Proje modülü yok. `betikler/` içinde stdlib / numpy /
  scipy adını gölgeleyen dosya yok. `open(` çağrıları yalnız `ciktilar/aile3/t14_guc_*` (okuma/yazma) ve `--ilk <dizin>` (ilk koşu parçaları).
  `veri/`, `tablolar/` ve başka bir `ciktilar/` dosyası açılmıyor. **Doğrulandı.** Bağımsız kanıt: betik `/tmp`'deki boş bir ağaçta (`veri/` yok)
  `python3 -I` ile hatasız koştu (bkz. §5).
- `aile3_taban.py`: `Counter`, entropi, log, sıklık hesabı yok. `envanter()` ayet başına token sayısını yalnız bellekte morph'la eşitlik için kullanıyor;
  dosyaya yalnız eşit olmayan yer yazılıyor. `kuran_akis()` tanımlı ama çağrılmıyor.
- `taban_envanter.json` içeriği: etiket, tip sayısı 70, tablo dışı 0 / liste, tablodaki ama ar_saf'ta olmayan [U+0622], tip başına {ad, rasm2 hedefi},
  rasm-2 çıktı tip sayısı 28, NFC farkı 0, boşalan harfli token yeri [], iki boy sabiti 77.430 / 322.581, morph farkı [37:130, 4/3], iki SHA.
  **Sıklık yok.** Beklenen içerikle aynı.
- Rapor §3 beyanı içerikle tutarlı. Eksikleri C2 ve N3'te.

## 3. Dönüşüm tablosu eksiksizliği (madde 2–4), bağımsız tarama

Kendi betiğimle, tabloyu JSON'dan okuyarak, `aile3_taban` import edilmeden:

| İddia | Sonuç |
|---|---|
| ar_saf tip sayısı 70 (boşluk dahil) | **70** ✓ (kategori tipleri L 39 / M 27 / diğer 4: C1 BOM, S2 ۞ ۩, Z1 boşluk; rapor §3.1 ile aynı) |
| tablo dışı tip 0 | **0** ✓ |
| rasm-2 çıktısı 28 tip, `HARF` kümesine eşit | **28, eşit** ✓ |
| NFC rasm-2 çıktısını değiştirmiyor | NFC uygulanınca rasm-2 token dizisi değişen ayet **0** ✓ (ar_saf'ın kendisi NFC değil: evet) |
| harfli olup rasm-2'de boş kalan token 0 | **0** ✓. Tatvil, ۥ ve ۦ harf sayılsa bile 0. Boşalan tokenlarda yalnız U+06D6–06DC, 06DE, 06E9 var. |
| toplam 77.430 token / 322.581 harf | **77.430 / 322.581** ✓ |
| morph farkının tek yeri 37:130 | **yalnız 37:130** ✓. ar_saf `إِلْ يَاسِينَ` iki token; morph `37:130:3:1 إِلْ يَاسِينَ` tek kelime. Morph toplamı = rasm token − 1 ✓ |
| `aile3_taban.envanter()` yeniden üretimi | dosyayla **birebir aynı** ✓ |
| `tablo_json()` yeniden üretimi | taslak JSON ile aynı (`sha256_kaynak` hariç). Kayıtlı betik SHA'sı şimdiki betiğin SHA'sına eşit ✓ |

Md. 71d ile uyum: ana taban rasm-2, 28 tip, hemze/elif birleşik (أ إ آ ٱ → ا, ؤ → و, ئ ى → ي, ة → ه, ء düşer; §3.1 madde 4 ile aynı).
İskelet duyarlılık kolu tanımlı ama uygulanmadı. Kaynak `ar_saf`; besmele yok (2:1 `الٓمٓ` ile başlıyor). BOM tablo ile atılıyor. Harfsiz tokenlar
atılıyor. Durum "TASLAK — DONDURULMADI" ✓.
Açık noktalar (ـٔ kürsüsü, sözcük ortasında ى, 37:130 birimi, ۦ) rapor §1'de ve K-A3-1(b)'de **dürüstçe açık** bırakılmış ✓.

## 4. T14: tablo, MC hatası, çatallanma (madde 5)

- Tohum açık: kök 20261207, `default_rng([TOHUM, rol, dil, şema, oran])`. `PYTHONHASHSEED=0` docstring'de var, birleşik JSON'da `"0"` olarak kayıtlı ✓.
- Birleşik `t14_guc.json`'daki 6 alt blok, parça dosyalarla **birebir eşit** ✓. Kâhin R_null/R_güç = 1000/200 (iki dil); `ilk_kosu_R300_R100` = 300/100 ✓.
- **Rapor tablosu tam tarandı:** §2.1 (5 test × 4 şema × 6 oran × {D1, D2} × {α, α_B} = 480 hücre) ve §2.2 (72 hücre). Toplam **552 hücrenin hepsi
  JSON ile tutarlı (fark 0)**. İstenen hücreler ayrıca: kâhin yanlış alarm α=0,05 aralığı 0,025–0,08 (raporda 0,03–0,08 ✓); T4h öz-vekil ρ=0
  0,72 / 1,00 ✓; T3 öz-vekil ρ=0 0,05 / 0,075 (→ 0,07) ✓; T3 S1 %5 0,53 / 1,00 ✓; T15 D2 öz-vekil 0,125 ± 0,052 ✓.
- MC hataları hücre başına JSON'da var. Kâhin en çok 0,035, öz-vekil en çok 0,079 (raporda 0,035 / 0,08) ✓.
- §2.3 "bilgisiz bölge" tablosunu 0,80 kuralıyla yeniden hesapladım; bütün satırlar tutuyor (dil nitelemelerindeki küçük kusurlar için N4).
  Eşiğin sonuçtan sonra konduğu satır 189'da ve §5'te "aranırken bulundu" etiketiyle yazılı ✓.
- Kâhin 300/100 → 1000/200 yeniden koşusu kayıtlı (rapor §2 "Çatal kaydı", §5; JSON'da ilk koşu gömülü) ✓. İki koşu arasında en büyük güç farkı 0,10.
  0,80 eşiğinin bir yanından öbür yanına geçen hücre **0** ("nitelik olarak aynı" iddiası doğrulandı).

## 5. Yeniden üretim ve betik değişikliği beyanı (madde 5–6)

Betiğin kopyası ayrı bir geçici ağaçta (`/tmp/den_a3/rep`) **tam boy** koşuldu: `PYTHONHASHSEED=0 python3 -I`, D1/D2 × kâhin/öz-vekil, 4 koşu.
Asıl çıktılara dokunulmadı. Sonuç: 6 parçanın 6'sı (`kahin`, `ozvekil`, `dil` × D1/D2) `sure_sn` dışında asıl dosyalarla **birebir aynı**.
Buna göre:
- Tekrar üretilebilirlik tam (aynı ortam: numpy 2.5.3).
- Madde 6 beyanı **doğrulandı:** şimdiki betik öz-vekil parçalarını aynen veriyor. Yani öz-vekil koşusundan sonra `oz_vekil` ve paylaşılan kod
  (`gom`, `akisa`, `akistan`, `istatistikler`, `t4h`, `t3_A`, `t15`, üreteçler) sonucu değiştirecek biçimde değişmemiş. Kâhin parçaları da şimdiki betikle
  aynen üretiliyor. Başlık ve `--birlestir` değişikliklerini diff'le göremem (dosya hiç commit'lenmedi); sonuca etkileri yok.

## 6. Bulgular

### K (kayıt engeller)
Yok.

### C (commit öncesi düzeltilmeli)

**C1 — Rapor §0 madde 4, S4 maddesi (`notlar/AILE3_ASAMA0_rapor.md` satır 24–25) eksik.** Metin "S4 yalnız kâhin null'lı T4s'de ve T7'de görünüyor" diyor.
Oysa JSON'da kâhin T4h S4 D2'de %5'ten itibaren 1,00; D1'de %25'te 0,54. §2.1 "Okuma" satır 159 bunu doğru veriyor ("T4h yalnız D2'de").
Düzeltme: §0'a "T4h'de yalnız D2'de (%5'ten itibaren)" eklenmeli. Yorum yine aynı kalır: Aşama 1 null'larıyla sınanamaz, çünkü T4h öz-vekil null'da geçersiz.

**C2 — Körlük beyanında eksik: üreteçlerin bir parametresi Kur'an'a ayarlı** (`aile3_t14_guc.py` satır 4–6, 66–75, 130; rapor satır 77–79, 219–220).
D1'in λ'sı ve D2'nin boşluk olasılığı, Kur'an'ın rasm-2 ortalama sözcük boyuna (N_HARF / N_SOZ = 4,166) ayarlanıyor. Bu iki izinli boy sabitinden
türüyor ve hiçbir test istatistiğine dokunmuyor. Ama "Kur'an'dan EĞİTİLMEZ / yalnız boy" cümlesi, bir momentin üretece *ayar* olarak girdiğini söylemiyor.
Rapor satır 79'daki "4,17" de Kur'an kaynaklı olduğu belirtilmeden geçiyor. Düzeltme: §3'e ve betik docstring'ine bir satır eklenmeli:
"Üreteçlerin tek bir parametresi (ortalama sözcük boyu ≈ 4,17 harf = 322.581 / 77.430) iki boy sabitinin oranına ayarlandı; başka hiçbir Kur'an
özelliği kullanılmadı."

**C3 — Kart seviyeleri (rapor §4, satır 225–242).** Görüşüm aşağıda §7'de. Yönetici kartları kullanıcıya götürmeden önce seviyeyi düzeltmeli.

**C4 — `--hizli` asıl çıktı dosyasının üzerine yazıyor** (`aile3_t14_guc.py` satır 454–457). `t14_guc_<dil>_dil.json`, `--hizli` ile de
`ciktilar/aile3/`'e yazılıyor. Bugünkü içerik deterministik olduğu için zarar yok. Ama commit'lenmiş bir artefaktın deneme koşusuyla değişebilmesi
(ör. numpy sürümü alanı) tekrar üretilebilirlik açığıdır. Düzeltme: meta yazımı `if not HIZLI:` altına alınmalı. Bu sonucu etkilemeyen bir araç
onarımıdır; diff ile gösterilmeli.

**C5 — Gizli çatallanma: hızlı denemelerin sayısı ve sonrasında ne değiştiği raporda yok** (rapor §5, satır 247–249). Rapor iki şey söylüyor:
"T4h geçersizliği hızlı denemede görüldü" ve "tek hata düzeltmesi ilk tam koşudan önce yapıldı". Ama kaç `--hizli` koşusu yapıldığını yazmıyor.
Öz-vekil tasarım seçimlerinin (test alt kümesi T4h/T3/T15, ρ ızgarası {0, 0,01, 0,05, 0,10}, S4'ün dışlanması, Robs = 40, B = 19) hızlı sonuçlardan
önce mi sonra mı konduğunu da yazmıyor. Düzeltme: §5'e bir satır eklenmeli: "hızlı koşu sayısı n; hızlı sonuçtan sonra değişen tasarım öğeleri: …
(yoksa 'yok')". Sentetik olduğu için sonuç değeri sınırlı. Yine de K-A3-3'ün gerekçesi bu tabloya dayandığı için kayıt gerekli.

### N (not; kayda geçsin, engellemez)

**N1 — Yanlış kod yorumu** (`aile3_t14_guc.py` satır 403): "kâhin bloğundaki güç tabanının ilk Robs metniyle aynı tohum". Tohum aynı, metinler
aynı değil. `uret(R, r)` R metni vektörel üretiyor (`r.random(R)` adım adım), bu yüzden `uret(40)` ≠ `uret(200)`'ün ilk 40'ı. Raporda bu iddia
kullanılmıyor. Düzeltme: yorum "aynı tohum kökü; metinler aynı değil" olarak değişmeli.

**N2 — Öz-vekil uzunluk eşleşmesi** (`aile3_t14_guc.py` satır 387). Vekiller, 40 gözlenen metnin **en kısasının** boyuna kırpılıyor. D1'de gözlenen
metinler vekillerinden uzun. Eklenti h3 ve pencere sayısı uzunluğa bağlı olduğundan D1'deki T4h yanlış alarmının (0,72) bir kısmı bu farktan gelebilir.
D2'de bütün akışlar eşit boyda, dolayısıyla D2'deki 1,00 bununla açıklanamaz. Rapordaki "eklenti yanlılığı" açıklaması D2 için yeterli; D1 için eksik.
Öz-vekil Aşama 1'de kullanılacaksa vekil boyu gözlenen metnin boyuna eşitlenmeli (gerçek metinde sûre boyları çok farklıdır).

**N3 — Tek seferlik komutlar kayıtsız** (rapor §3, satır 208–213). "Dört tek seferlik komut" (NFC evet/hayır, U+0654'ün öncül tip kümesi, morph 37:130
satırları vb.) betikte değil, yeniden üretilemez. U+0654'ün öncül kümesi, tip düzeyinde de olsa bir bigram desteği taramasıdır. Körlük açısından küçük
ama beyan edilmiş. Öneri: komut metinleri rapora eklenmeli ya da `--envanter`'e taşınmalı.

**N4 — §2.3 nitelemeleri** (satır 194, 198). T4h S4 için "bütün oranlar (D1)" diyor. Oysa %0,1 ve %1'de iki dil de 0,80'in altında; D1'e özgü olan
yalnız ≥ %5. T7 S2/S4 için "(D2'de)" diyor. Oysa %0,1 ve %1'de iki dil de 0,80'in altında; T7 S4'te D1 %10'da 0,59. Sözcük düzeltmesi yeterli.

**N5 — 0,80 eşiği** sonuçtan sonra konmuş ve öyle etiketlenmiş ✓. Bu eşik Aşama 1 ön-kaydında güç cümlesine girecekse ön-kayıtta yeniden ve
önceden tanımlanmalı. Ön-kayıt K-A3-3'ün (a) cümlesini bu tablodan kopyalıyor (satır 239–240).

**N6 — İlk koşunun (300/100) ham parça dizini depoda değil**; içeriği `t14_guc.json → ilk_kosu_R300_R100`'de gömülü. Yeterli.

**N7 — Kayıt eksiksizliği:** KARARLAR'da bu iş için henüz madde yok. Doğal: iş commit'lenmedi, kullanıcı kararı bekliyor.
Commit 12 dosyayı içermeli: 2 betik, 1 tablo, `ciktilar/aile3/` altında 8 JSON, 1 rapor. Bu denetim raporu da eklenmeli.
`set -e` ile tek adımda yapılmalı.

## 7. Kart seviyeleri üzerine görüş (madde 8)

- **K-A3-1 (dondurma) Seviye 3 — doğru.** CLAUDE.md "dondurma" ve "metin tabanı seçimi" Seviye 3. Eğilim (b) (önce metin_tarihci denetlesin)
  md. 71d'nin "sonuçlara bakılmadan donar" şartıyla tutarlı. Henüz hiçbir Kur'an sonucu yok, bu yüzden (b) gizli çatal üretmez.
- **K-A3-2 (iskelet konum kuralı) Seviye 2 → Seviye 3'e çıkmalı ya da K-A3-1'in içine alınmalı.** Bu kural iskelet kolunun alfabesini (15 / 18 sınıf)
  tanımlıyor. md. 71d'de "metin tabanı / alfabe" Seviye 3'te karara bağlandı. K-A3-1(a) da "iskelet kipi K-A3-2 ile birlikte donsun" diyor; yani K-A3-2
  dondurulacak tablonun bir parçası. Ayrı Seviye 2 sorusu olarak kalırsa dondurmanın bir bileşeni daha düşük seviyede onaylanmış olur.
  Seçenek (c) (iki alt kol) çatal sayısını artırıyor; bu da Aile 3 paydasına dokunur (md. 58b). Seviyeden emin olunamayan iş üst seviyeye çıkar.
- **K-A3-3 (Aşama 1 test seçimi) Seviye 2 → Seviye 3'e çıkmalı.** §2.8 programı md. 71c'de kullanıcıca Seviye 3'te kabul edildi ("Aşama 0 şimdi";
  program onaylı). (a) ve (c) programı değiştiriyor: T4'ü Aşama 1'den Aşama 3'e alıyor, (c)'de T15'i Aşama 2'den öne çekiyor. Bu onaylı bir
  test programında sapma ya da usul değişikliğidir; CLAUDE.md'de ikisi de Seviye 3, tek tek ve örnekli. Ayrıca kartın gerekçesi sonradan konmuş
  0,80 eşiğine ve sentetik güce dayanıyor (C5, N5). Kullanıcıya bu yanıyla açıkça gösterilmeli. (b) tek başına programı değiştirmez, ama kart bir bütün
  olarak Seviye 3 sorulmalı.
- Kota: 3 kart, sınırda. K-A3-2 K-A3-1'e katılırsa kart sayısı 2'ye iner.

## 8. Hüküm

**GEÇER.** Körlük korunmuş. Sayısal iddiaların hepsi (70 / 0 / 28 / NFC 0 / boşalan 0 / 77.430 / 322.581 / 37:130 tek yer / 552 tablo hücresi)
bağımsız taramayla doğrulandı. T14 tam boyda bit düzeyinde yeniden üretildi. Öz-vekil parçaları şimdiki betikle tutarlı. C1, C2, C4, C5 commit'ten önce
kriptoloğa düzelttirilmeli; düzeltmeler diff ile gösterilmeli (sonucu etkilemez). C3 (kart seviyeleri) yöneticinin kararıdır. Kartlar bu seviye düzeltmesi
yapılmadan kullanıcıya götürülmemeli.
