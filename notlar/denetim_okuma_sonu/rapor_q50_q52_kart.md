# Denetim — Q-50 (okuyucu kelime adresi `<birim_no>:k`), Q-51 (konum sınıfının gelecek yolu), Q-52 (12:39 / 12:41 morph kusuru) kartları

**Hüküm: üç kart da kuyruktaki hâliyle KALIR** (`notlar/KUYRUK_okuma2.md` sat. 352–368). Birebir sorulabilir düzeltilmiş metinler Ek 1 (Q-50), Ek 2 (Q-51), Ek 3 (Q-52).

| Kart | Seviye | Şema dondurmayı engelliyor mu | Ne zaman sorulmalı |
|---|---|---|---|
| Q-50 | 2 | **EVET** — girdi betiği, talimat, `metin.jsonl` biçimi ve md. 131 / 132 / 128c'deki token aralıkları k tanımına bağlı; pilot sûresinde de boşluk sayımı ile morph k'si ayrışıyor | şimdi, şema dondurmadan önce |
| Q-51 | 2 | **HAYIR** — Okuma 2'de hiçbir alan, değer kümesi, betik değişmiyor; tek cümle, gelecekteki ayrı bir ön-kaydın yolu | **pilottan sonra sorulabilir** (bedeli Ek 2 (d)) |
| Q-52 | 3 | **HAYIR** — 12:39 / 12:41 pilot sûresinde değil; pilot sayımları değişmez | **pilottan sonra sorulabilir**, tüm metin okumasından önce (şartlar Ek 3) |

En ağır bulgular: Q-50 (b) kuyrukta DB6'nın (b)'si değil (B-1); Q-50 (a)'nın "manifestte istisna" yazımı şema §5 manifest yasak deseniyle çelişiyor (B-2); Q-52 (a)'daki kod kitabı uyarısı, Kur'an'da yalnız iki yerde bulunan bir yapıyı kör okuyucuya fiilen gösteriyor (B-15).

Denetçi: bağımsız denetim, Mercek Oturum 25 (gece), 2026-12-11. HEAD 940a8ddf (şema 1.1.5). Kur'an üzerinde ölçüm yapılmadı. Yalnız kartlardaki altyapı sayıları
(token / morph k sayımı, morph etiketleri, `morph_duzeltme.json` kayıtları) salt okur betikle doğrulandı; betikler depo dışında `/tmp/q50/`. Pilot sûre 37'den örnek kullanılmadı.

## 0. Otomatik denetimler
- `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0, tabloda olmayan kök 0 (6236 ayet). **GEÇER.**
- `anahtar_denetim.py` (`betikler/` içinden, `PYTHONHASHSEED=0`, çıktı `/tmp/q50/an.txt`): tabanla diff yalnız 2. satır ("taranan 83827", taban 83696); BOZUK 258 = 258. Önceki iki denetimle aynı; yeni fark yok.
- `boyut_denetim.py`: rc 0, uyarı yok.
- `git status`: yalnız `betikler/okuma2/uyum_sinama.py` değişmiş (başkasının süren işi; dokunulmadı). `betikler/okuma2/__pycache__/` var (`.gitignore`'da; biri `-B` olmadan koşmuş).
- SHA: `veri/morph.txt` 742bfac5…645f (şema ile aynı) · `tablolar/morph_duzeltme.json` f0ab7100…c7b8 (şema §6 ile aynı) · `ciktilar/okuma2/taban_morph_hiza.json` 38e8b207…9846 (MT6 ile aynı).

## 1. İddia–kanıt (tam sayımla)
| İddia (kaynak) | Sonuç |
|---|---|
| Ana kolda 82 008 ham (boşlukla) token (kuyruk Q-50; DB6 §1.1) | **doğru** (82 008) |
| 2 720 ayette boşluk sayımı ≠ morph k sayısı (aynı) | **doğru** (2 720; pilot sûresi de içinde) |
| Morph kelimesi 77 429 (DB6) | **doğru** |
| 2:2'de فِيهِ morph k = 5, boşluk sayımında 6. token (kuyruk) | **doğru**; هُدًۭى k = 6 / 8. token da doğru |
| 12:39:1:2 ve 12:41:1:2 `ROOT:صحب|LEM:صاحِب|NOM`, `:3` `PRON|SUFF|1S` (kuyruk Q-52; DB6 §2.1) | **doğru**; bicim صَىٰحِبَ NFC, etiket DB6 kaydındaki dizgeyle bayt eşit |
| `morph_duzeltme.json` 281 kayıt, 12:39 / 12:41 için kayıt yok (DB6) | **doğru** (281; 0 kayıt; `teyit_md105`'te de yok) |
| Morph'ta 149 `MD` etiketi; VOC'lu kelimelerde `MD` / `FD` yok (DB6 §2.2, §2.3) | **doğru** (149; 0) |
| 33:30:1:2 `FP|NOM`, 33:32:1:2 `FP|ACC`, 55:33:1:2 `NOM` (kuyruk; DB6) | **doğru** |
| يَٰقَوْمِ (VOC + قَوْم + 1S) 28 `NOM` / 19 `ACC` (kuyruk; DB6) | **doğru** (ayrıca 1P ekli 2 `ACC`, sınıf dışı) |
| "14:22 بِمُصْرِخِىَّ … morph orada da 1S segmenti ayırmıyor, `MP|GEN` tek segment" (DB6 §2.2 madde 3) | **yanlış**: `14:22:33:3` boş yüzeyli `PRON|SUFF|1S` segmenti var (bkz. B-19) |
| `2:83:10:4` `MD|GEN`, `2:143:27:1` `MD|GEN` (DB6) | **doğru**; önerilen sonuç etiketi `…|MD|ACC` bu sırayla uyumlu |
| Örnek Arapçaları (2:2, 12:39, 13:2) ana kolla NFC eşit | **doğru**; ama 12:39'da `veri/kuran_veri.json` ve morph dişli يَٰصَىٰحِبَىِ yazar, ana kol dişsiz (md. 86) — kaynak etiketi gerekir (B-20) |
| Kuyruktaki mealler | **Okuma 1 meali değil** (2:2, 12:39, 13:2; B-8, B-12, B-20) |

## 2. Bulgular

### Q-50
**B-1 (ağır) — (b) seçeneği yanlış aktarılmış.** Kuyruk: "(b) taban tokenı (boşlukla)". DB6 §1.2 (b): "**harf içeren** taban tokenı" (vakıf işaretleri numara almaz).
İkisi farklı şeyler: boşlukla sayım 82 008 parça verir ve 2 720 ayette `morph_opak.tsv`'deki `<birim_no>:k:seg` ile çelişir; harf içeren parça 77 430 verir ve morph'tan yalnız bir yerde ayrışır.
Kullanıcı "(b)"yi kuyruktaki sözle seçerse, DB6'nın "asıl risk" dediği durumu (boşluk sayımı) tanım yapmış olur. Düzeltme: Ek 1 (b) = harf içeren parça; ham boşluk sayımı seçenek değil, risk olarak yazıldı.

**B-2 (ağır) — (a)'nın "37:130 manifestte tek istisna" yazımı §5 ile çelişiyor.** `manifest.json` okuyucu paketindedir; yasak deseni "eşleme içeriği, sûre no" (şema §5 tablo). İstisna manifeste adresle yazılamaz; ancak opak `birim_no` ile ("bu birimde iki parça = bir kelime") yazılabilir.
Ayrıca örnek ve istisna yeri pilot sûresinde: karta adres ya da Arapça konmamalı (görev şartı; DB6 §1.4 da "yalnız istisnanın kendisi olarak anılır" diyor). Düzeltme: Ek 1'de istisna adressiz anlatıldı.

**B-3 (ağır) — Kartta bağlar yok; engelleme gerekçesi buradan çıkıyor.** k şu donmuş ya da karara bağlanmış tanımlara doğrudan girer:
- md. 131 gölge karşılaştırması: sıkı eşleşme "token aralığı geçişin kelimesini içerir (±0 kelime)", aralık "adres eşlemesiyle s:a:k kelimelerine çevrilir" (şema §6 sat. 317–319). s:a:k morph adresidir; okuyucu boşluk sayarsa vakıf işaretli ayette aralık bir kelime kayar, sıkı eşleşme sessizce düşer.
- md. 132 `ondolgu.jsonl` `aralik` (`[<birim_no>:k_bas, <birim_no>:k_son]`) ve `aday_yanit[]` eşlemesi.
- md. 128c H1 / H2 / H3 uç eşlemesi (kutup token aralıkları).
Düzeltme: Ek 1 "Bilinmesi gereken" madde 4.

**B-4 (orta) — (c)'nin bedeli eksik.** `metin.jsonl` izinli sütunu bugün "opak `birim_no`, Arapça metin (NFC)" (§5). (c) yeni alan ekler; izin listesi satırı, yasak desen taraması ve sızıntı enjeksiyon testi (§5, §8) yeni alanı kapsamalı.
DB6'nın örnek biçimi (`[[1,"ذَٰلِكَ"], …]`) vakıf işaretinin "önceki kelimenin `isaret` alanında" duracağı yuvayı göstermiyor; biçim girdi betiği yazılırken sabitlenmeli (Seviye 1 betik ayrıntısı, karar değil).

**B-5 (orta) — Gizli karar riski.** DB6 §1.3 iki ek öneri taşıyor: "yalnız k'de ayrışan iki kayıt uyumsuzluk sayılmamalı" ve "pilotta yanlış k oranı ayrıca ölçülmeli". İkisi de hizalama / uyum tanımıdır (md. 128c, 133, 134 ile bağlı), kuyrukta yok.
Bu kartın cevabıyla örtük olarak kabul edilmiş sayılmamalı. Ek 1'de "bu kartın karara bağlamadıkları" olarak ayrıldı.

**B-6 (orta) — Manifestteki bilinen farklar şemaya işlenmemiş.** MT6 §5: "Bu üç yerde iki metin farklı kelime bölümü ya da farklı diş gösterecek. Manifeste eklenmeli." Şema §5 manifest satırı yalnız "bilinen dabt farkı" diyor (sözcük birimi farkı ve 12:39 / 12:41 diş farkı yok).
Q-50 hangi seçenekle kapanırsa kapansın, Seviye 1 belge düzeltmesi (diff ile).

**B-7 (hafif; Seviye 1) — Adres biçiminin yasak desenle çakışması.** `birim_no` 6 hex rakamla bitebilir; `4f2a91:3:1` içindeki `91:3:1` `morph_opak.tsv` yasak deseni `\d+:\d+:\d+`'e uyar (DB6 §1.5; `YAPILACAKLAR.md` sat. 8749). Karar değil; kartta bilgi olarak.

**B-8 (usul) — Usul satırları eksik / aykırı.** Eğilim satırı "Eğilim: DB (c), MT (a)" (yönetici satırı yok); Seviye gerekçesi, ne zaman önerildiği, kota, açık ön-kayıt sayısı yok. 2:2 meali Okuma 1 meali değil (Okuma 1: "O kitap — onda şüphe yok — sakınanlar için bir hidâyettir.").
Şema §11 "Dondurmadan önce kalan" listesinde k dayanağı madde olarak yok (Q-50 yalnız sat. 4'te "açık kuyruk" diye anılıyor).

### Q-51
**B-9 (orta) — (b) "KR4 cümlesi aynen" belirsiz.** KR4'ün sözü (`okuma2_tur4/kriptolog.md` sat. 9): "K2'nin alt değeri olarak ve `dış araç` etiketiyle, yeni bir ön-kayıtla açılır". Eski ad `yontem_sinif: dış araç`, bugün T / E / K sütunu (md. 95).
Taslak 1.1.5 sat. 102–103'teki bugünkü cümle zaten `dis_arac` diyor. (b) = "bugünkü taslak cümlesi" olarak yazılmalı; KR4'ün eski adı seçenek olarak geri gelmemeli.

**B-10 (orta) — Seviye bölünmesi kartta yok.** Denetim `rapor_oturum27_tur6.md` Ö3-1: ad açıklığı (`dis_arac` → `kuram_kaynagi: dis_arac`) ve §11-8 kapanış işareti Seviye 1; zaman / mekân ayrımı Seviye 2. T27-3: ad açıklığı uygulanmadı.
Kart yalnız Seviye 2 kısmı sormalı; Seviye 1 kısmı ayrıca, diff ile.

**B-11 (hafif) — Atıflar eskimiş.** Kuyruk "taslak sat. 101–102"; 1.1.5'te sat. 102–103. Kart dışı: şema §11-8 (sat. 492) "kuyruk **Q-50**" diyor, doğrusu Q-51 (74bf1831'den beri; T27-3 doğru olarak Q-51 diyor).

**B-12 (usul).** "Eğilim (a) [KZ6]" uzmandan geliyor; yönetici satırı yok. 13:2 meali Okuma 1 meali değil. Ne zaman / kota / açık ön-kayıt yok. (a)'daki KZ6 cümlesi kısaltılmış (parantezler ve atıf düşmüş); kullanıcı, şemaya girecek tam cümleyi görmeli.

**B-13 (bilgi) — Engelleme.** Cümle Okuma 2'nin hiçbir alanını, değer kümesini, betiğini değiştirmiyor (KZ6 §2; denetim §3 doğruladı). Dondurma anında metinde hangi cümle varsa o donar.
Pilottan sonra (a) ya da (c) seçilirse, değişiklik pilot sonrası yeniden dondurmaya girer (şema §6 sat. 299: "Pilot sonrası şema değişikliği serbest, yeniden dondurma Seviye 3"). Bu yüzden engellemez.

### Q-52
**B-14 (ağır) — Altın küme bağı yazılı değil.** Altın küme henüz donmadı (§11 madde 5: "281 kayıtlık durumdan, okumadan önce donar"; md. 101c, 105, 125b). Altın, i'râb taramasının `kesin` / `dogru` vakalarından kurulur (§4).
Q-52 pilottan (ve altın dondurmasından) **önce** uygulanırsa, iki kaydın altına girip girmediği belirsiz kalır. Okurken bulunmuş tek bir yerin, sistematik taramadan kurulmuş altına eklenmesi seçici bir ekleme olur.
Pilottan sonra sorulursa altın zaten 281 kayıtlık durumdan donmuş olur; iki kayıt ona girmez. Ek 3'te bilgi maddesi.

**B-15 (ağır) — (a)'daki kod kitabı uyarısı fiilen adres veriyor.** DB6 (a): "kod kitabına 'ikil eki zamir gibi ayrılmış olabilir' uyarısı girer; uyarı genel ifadeyle yazılır, adres verilmez."
Ama bu yapı (ikil münâdâ muzâf) Kur'an'da bilinen yalnız iki yerde var (DB6, bellekten; morph'ta VOC'lu kelimede `MD` / `FD` 0, doğrulandı). Genel ifade bu iki yeri gösterir.
md. 93b'ye göre düzeltmeler okuyucuya açılmaz (i'râb taraması gizli altın). Uyarı ayrı bir alt seçenek olmalı. Ek 3'te (a) uyarılı, (a′) uyarısız; (a′) bu denetimde yazıldı.

**B-16 (orta) — Sınıf tutarsızlığı bedeli ve eksik (d).** (a) yalnız iki yeri düzeltir; aynı münâdâ muzâf sınıfında 33:30 (NOM; aynı ifade 33:32'de ACC), 55:33 (NOM) ve يَٰقَوْمِ (28 NOM / 19 ACC) kalır.
Düzeltilmiş katman sınıf içinde karışık olur; NOM / ACC sayımlarında okurken bulunan bir yer düzelir, sistematik tarama yapılmamış yerler düzelmez. Kuyruk bunları "ayrı kart" diyor; doğru, ama "hepsini birlikte, taramayla" seçeneği kartta yok.
Ek 3 (d): münâdâ i'râb taramasıyla birlikte (bu denetimde yazıldı).

**B-17 (orta) — "Sabit listeyle dışlama" çok yerde gizli ayar doğurur.** DB6 (a): "gönderge / zamir sayan betikler bu iki adresi sabit listeyle dışlar". Liste her betikte ayrı yazılırsa izlenemez.
Ek 3'te liste `morph_duzeltme.json` `_meta` altında tek kaynak; betikler oradan okur.
Ayrıca **okurken fark edildi (denetçi)**: Okuma 1 kaydında (`notlar/okuma_metni.json`) 12:39 ve 12:41 `olcum` alanları "1S 1" diyor. İki ayette metinde 1S yok; sayılan, sahte segmenttir. Kayıt değişmez; bilgi olarak.

**B-18 (orta) — SHA bağı.** Şema §6 gölge maddesi düzeltilmiş katmanı `morph_duzeltme.json` f0ab7100… ile adlandırıyor; §2 her satırda `morph_duzeltme_sha` istiyor. Q-52 uygulanınca SHA değişir (281 → 283).
Pilot sûresinde fark 0'dır; ama dondurma metni bu SHA'yı taşıdığı için, karar pilottan sonra uygulanırsa yeni bir sürüm olarak kaydedilir; pilot satırları eski SHA'yı taşır. Tüm metin okuması tek bir sürümle yapılmalı; bu yüzden karar tüm metin okumasından önce verilmeli.

**B-19 (hafif; kart dışı) — DB6 §2.2 madde 3 parantezi yanlış.** `14:22:33:2` مُصْرِخِىَّ `MP|GEN` ve ardından `14:22:33:3` boş yüzeyli `PRON|SUFF|1S` var. Yani morph orada 1S'yi ayırıyor (doğru olarak: çoğul yâ'sı + 1S yâ'sı, şeddeli).
DB6'nın sonucunu değiştirmez (12:39'da şedde yok, gövde fethalı; yâ zamir değil). Ama karta bu parantez girmemeli; dilbilimciye düzeltme notu. Bir de not: morph'ta boş yüzeyli segment zaten var; (b) `segment_birlestir` tasarlanırsa bu emsal dikkate alınmalı.

**B-20 (usul).** Etiket ayrımı: diş farkı hiza betiğiyle **aranırken bulundu** (MT6 §3 sapma 2–3); i'râb / ikil kusuru aynı satıra bakarken **okurken fark edildi** (MT6 §6-3). Kuyruk yalnız ikincisini yazıyor.
Arapça kaynak: kuyruk örneği ana kol (dişsiz, md. 86) ile NFC eşit; `veri/kuran_veri.json` ve morph dişli يَٰصَىٰحِبَىِ. İkisi de belirtilmeli. 12:39 meali Okuma 1 meali değil. Eğilim satırı "Eğilim (a) [DB6]" uzmandan; yönetici satırı yok. Ne zaman / kota yok.

## 3. Kart dışı (dokunulmadı; yöneticiye)
- Şema §11-8 (sat. 492) "kuyruk Q-50" → "kuyruk Q-51". Belge düzeltmesi, Seviye 1, diff ile.
- Q-50 kararından sonra şema §1 / §3 (k tanımı), §5 manifest satırı (B-6: sözcük birimi farkı + diş farkı, opak yazımla), gerekirse §5 `metin.jsonl` satırı ((c) seçilirse) ve §11'e bir madde. Tek düzeltme, diff ile.
- DB6 §2.2 madde 3 parantezi (B-19) dilbilimciye.
- Ekip masası için denetçi kartı önerisi (bu raporda yazılmadı; görev "yalnız rapor dosyası"): "okurken bulunan tek tek morph düzeltmeleri düzeltilmiş katmanda sınıf içi seçici tutarsızlık doğurur" (B-16); düzeltme kararlarında sınıf kapsamı sorusu kartın sabit satırı olabilir.

## 4. GEÇER için gerekenler
B-1 … B-6, B-8 … B-10, B-12, B-14 … B-18, B-20 kartlarda düzeltilmeli; Ek 1–3 bunları karşılıyor. B-7, B-11 (kart dışı kısmı), B-13, B-19 bilgi / Seviye 1.
Yönetici kartları Ek 1–3'ten farklı yazarsa kısa bir fark (diff) teyidi yeter.

---

## Ek 1 — Düzeltilmiş kart: Q-50 (birebir sorulabilir) · ŞEMA DONDURMADAN ÖNCE

**Q-50 — Okuyucunun yazdığı kelime numarası (`<birim_no>:k`) neye dayanır · Seviye 2 (şema tanımı) · tek kart, örnekli · MT6 §6-1, DB6 §1, denetim `rapor_oturum27_tur6.md` §1**

**Ne karar veriliyor.** Kör okuyucu bir kelimeyi `<birim_no>:k` diye anar (şema §1, §3). k'nin hangi saymaya dayandığı yazılı değil. Okuyucunun gördüğü metinde vakıf işaretleri ayrı parça olarak durur (md. 93c, "taban olduğu gibi"); morph listesinde ise numara almaz.

**Bilinmesi gereken.**
1. Ana kol boşlukla bölününce 82 008 parça çıkar; morph listesinde 77 429 kelime var. 2 720 ayette boşlukla sayım morph numarasından farklıdır. Pilot sûresi de bu ayetlerin içinde.
2. Vakıf işaretleri sayılmazsa (yalnız harf içeren parçalar) iki sayım tüm Kur'an'da yalnız bir yerde ayrışır. Orası, mushafta iki parça yazılan, morph'un tek kelime saydığı bir özel addır (pilot sûresinde; adres bu kartta verilmiyor).
3. Okuyucunun gördüğü morph dosyası (`morph_opak.tsv`) zaten `<birim_no>:k:seg` biçimindedir ve morph numarasını kullanır. Lemma, kavram ve gönderge segment düzeyinde tutulur (md. 94a).
4. k şu kararlara doğrudan girer: uç kutuplarının eşlenmesi (md. 128c); ön-dolgu adaylarının `aralik` alanı (md. 132); gölge karşılaştırmasında "aralık geçişin kelimesini içerir (±0 kelime)" kuralı. Bu kuralda aralık, okumadan sonra morph adresine çevrilir (md. 131).
   Okuyucu boşluk sayarsa vakıf işaretli ayetlerde aralık bir kelime kayar ve eşleşme sessizce düşer.
5. 12:39 / 12:41'de kelime sayısı aynıdır; yalnız morph yüzeyi dişli, ana kol dişsizdir (md. 86). Bu k'yi etkilemez; her seçenekte manifeste "bilinen fark" olarak (opak yazımla) girer.

| | Seçenek | Bedel |
|---|---|---|
| **(a)** | **Morph numarası.** Talimat: "k'yi `morph_opak.tsv`'den oku, boşluk sayma." Tek istisna manifestte opak `birim_no` ile yazılır ("bu birimde iki parça = bir kelime"); adres ya da sûre numarası yazılmaz (manifest yasak deseni, şema §5) | En az değişiklik (talimat + manifest satırı). Okuyucu yine de sayabilir; yanlış numara kayıtta kendini göstermez, çünkü okuyucunun hangi parçayı kastettiği yazılı değildir |
| **(b)** | **Harf içeren metin parçası** (vakıf işaretleri numara almaz) | O tek yerde morph'un bir kelimesi iki numaraya bölünür. O kelimenin segment adresi (`:k:p`) tanımsız kalır; lemma / gönderge kaydı oraya bağlanamaz. Metindeki numara ile `morph_opak.tsv` numarası o birimde ayrışır; okuma sonrası adres eşlemesine özel dönüşüm gerekir. Kazanç: o tek yerde "gözle sayılan = numara" |
| **(c)** | **(a) + açık numaralı kelime dizisi.** Girdi betiği `metin.jsonl`'a, metnin yanında numaralı kelime dizisi koyar: yüzey ana koldan, numara morph'tan; vakıf işareti numara almaz, önceki kelimeye iliştirilir; o tek yerde iki parça tek kayıttır. Okuyucu numarayı saymaz, okur | `metin.jsonl`'a yeni alan: şema §5 izin listesi satırı, yasak desen taraması ve sızıntı enjeksiyon testi bu alanı kapsamalı; dizinin biçimi girdi betiği yazılırken sabitlenir. md. 93a ("yalnız `birim_no`") ile çelişmez: k bir sûre / ayet adresi değildir |

Ham boşluk sayımı seçenek değildir: 2 720 ayette okuyucunun gördüğü morph dosyasıyla çelişir.
**(d) ertele yok.** Gerekçe: girdi betiği, talimat ve `metin.jsonl` biçimi bu tanım olmadan yazılamaz; şema bu tanım olmadan donamaz; pilot başlayamaz.

**Bu kartın karara bağlamadıkları.** Yalnız k'de ayrışan iki okuyucu kaydının uyumda nasıl sayılacağı ve pilotta yanlış numara sayımı (DB6 önerileri) hizalama tanımıdır; ayrıca yazılır.
`birim_no` rakamla bittiğinde yasak desenin yanlış alarm vermesi (`YAPILACAKLAR.md` sat. 8749) betik ayrıntısıdır (Seviye 1).

**Ne zaman önerildi (beyan).** (a) metin tarihçi, (b) ve (c) dilbilimci; commit 74bf1831 (2026-12-10 08:10 +0300, Oturum 27 tur 6). Taban–morph hiza betiğinin altyapı denetiminden doğdu. Okuma yok, test yok; seçenekler hiçbir sonuca bağlı değil.
(a)'daki "opak yazım" ve (b)'nin "harf içeren parça" tanımına dönmesi bu denetimde yazıldı.

**Kota ve kayıt.** Bu turda önerilen tek kart (Q-51 ve Q-52 pilottan sonra sorulabilir). Koşu yok, ajan çağrısı yok. Açık ön-kayıt sayısı 1 (Okuma 2 şeması). Karar şemanın §1 / §3 / §5 maddelerine girer; yeni ön-kayıt açılmaz.

**Eğilim.** Yönetici: yönetici belirleyecek · uzman görüşleri: dilbilimci (c), olmazsa (a) [DB6 §1.3]; metin tarihçi (a) [MT6 §6-1] · denetçi eğilim bildirmez.

**Sade:** Okuyucu "3. kelime" dediğinde herkes aynı kelimeyi anlamalı. Metinde durak işaretleri ayrı duruyor. Boşluk sayan okuyucu, durak işaretli ayetlerde bir kelime kayar.
(a) numara hazır morph listesinden okunur · (b) durak işaretleri sayılmadan metinden sayılır · (c) metnin yanına numaralı kelime listesi konur, okuyucu saymaz.

**Örnek (2:2; Arapça korpustan, NFC; meal Okuma 1 mealinden, `notlar/okuma_metni.json`; örnek yalnız bu kart içindir, okuyucu paketine girmez):**
ذَٰلِكَ ٱلْكِتَٰبُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًۭى لِّلْمُتَّقِينَ
"O kitap — onda şüphe yok — sakınanlar için bir hidâyettir."

| Boşlukla parça | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Metin | ذَٰلِكَ | ٱلْكِتَٰبُ | لَا | رَيْبَ | ۛ | فِيهِ | ۛ | هُدًۭى | لِّلْمُتَّقِينَ |
| Morph numarası (k) | 1 | 2 | 3 | 4 | — | 5 | — | 6 | 7 |

فِيهِ morph'ta 5. kelime, boşluk sayımında 6. parça. Bu ayette فِيهِ'nin hangi cümleye bağlandığı (iki ۛ işareti) bir i'râb sınır vakasıdır; yanlış numara burada doğrudan yanlış i'râb kaydı olur (DB6 §1.4).

**Şema dondurmayı engelliyor mu: EVET.** Girdi betiği, talimat ve `metin.jsonl` biçimi bu tanıma bağlı; md. 128c, 131 ve 132'deki token aralıkları k'ye dayanıyor; pilot sûresinde de iki sayım ayrışıyor.

---

## Ek 2 — Düzeltilmiş kart: Q-51 (birebir sorulabilir) · PİLOTTAN SONRA SORULABİLİR

**Q-51 — Konum sınıfının gelecek yolu (zaman / mekân) · Seviye 2 (ön-kayıt metninde tek cümle) · tek kart, örnekli · KZ6, KR4 §10-2, denetim `rapor_oturum27_tur6.md` §3 · taslak 1.1.5 §3 sat. 102–103**

**Ne karar veriliyor.** Okuma 2'de gök / yer gibi "konum" bilgisi için ayrı bir sınıf açılmıyor; bu değişmiyor. Soru yalnız şu: ileride, **ayrı ve yeni bir ön-kayıtla** açılırsa nasıl açılacağını anlatan cümle şemada ne desin?
Okuma 2'nin hiçbir alanı, değer kümesi, betiği ya da 🜂 tetik listesi değişmez (KZ6 §2; denetim doğruladı). Q-26 paketi, Q-12 listesi ve Q-27 etkilenmez.

**Bugünkü cümle (taslak 1.1.5):** "Konum sınıfı ileride gerekirse K2 alt değeri olarak, `dis_arac` etiketiyle, yeni ön-kayıtla açılır (KR4)."
K2 = zaman birimi tetik kelimesinin (A4) gösterdiği yön (başlangıç / son; şema §3).

| | Seçenek | Bedel |
|---|---|---|
| **(a)** | **Kozmoloğun cümlesi:** "Konum sınıfı Okuma 2'de açılmaz; ileride gerekirse yeni ön-kayıtla ve `kuram_kaynagi: dis_arac` etiketiyle açılır: zaman kutbu (başlangıç / son) K2 yönünün alt değeri, mekân kutbu (üst / alt) ayrı alan olur; hiçbiri uç grafına girmez (KR4 §10-2; KZ6)." | Gelecekteki ön-kayda bir yön çizer. O ön-kayıt kendi kararlarıyla bunu yine değiştirebilir. Okuma 2'ye iş yükü yok |
| **(b)** | **Bugünkü cümle kalır** (kriptoloğun KR4 önerisi; ad bugünkü `dis_arac`) | Mekân kutbu (üst / alt) K2'ye bağlanır. K2 bir zaman kelimesinin göstergesi olduğundan, "üst" bilgisi bir zaman kelimesine yazılmış olur (kategori hatası). Ayette zaman kelimesi yoksa konum hiç yazılamaz; sessiz eksik veri doğar [KZ6 §1] |
| **(c)** | **Cümle silinir** | Gelecek yol yazılı kalmaz; ileride açılırsa her şey yeni ön-kayıtta baştan tanımlanır. Okuma 2 için bir şey kaybolmaz; ayrı sınıfın neden açılmadığı §9 değişiklik geçmişinde kalır |
| **(d)** | **Pilottan sonra sor** | Dondurmada bugünkü cümle (b) donar. Pilottan sonra (a) ya da (c) seçilirse, değişiklik pilot sonrası yeniden dondurmaya bir satır olarak girer (şema §6: pilot sonrası şema değişikliği serbest, yeniden dondurma Seviye 3). Pilot verisi bu cümleye bağlı olmadığı için sapma doğmaz |

**Seviye notu.** Etiket adının açık yazılması (`dis_arac` → `kuram_kaynagi: dis_arac`) ve şema §11 madde 8'in kapanış işareti Seviye 1'dir (denetim Ö3-1); kullanıcıya sorulmaz, diff ile yapılır. Bugün uygulanmadı (T27-3). Bu kart yalnız zaman / mekân ayrımını sorar.

**Ne zaman önerildi (beyan).** (b) kriptoloğun KR4 metni (ekip masası tur 4; depoya ilk girişi a7353737, 2026-12-09). (a) kozmologun KZ6 yanıtı (74bf1831, 2026-12-10 08:10 +0300). (c) KZ6 §4'te seçenek olarak yazıldı; (d) bu denetimde.
Hiçbiri okuma ya da test sonucuna bağlı değil. Q-26 diff'iyle (2026-12-10) ilgisi yok: tetik listesine dokunulmuyor.

**Kota ve kayıt.** Pilottan sonraki turda sorulursa o turun kotasına girer (tur başına en çok 3 kart). Koşu yok. Açık ön-kayıt sayısı 1 (Okuma 2 şeması); karar bu ön-kaydın §3'üne girer. Yeni ön-kayıt açılmaz; konum sınıfının kendisi açılırsa o ayrı ön-kayıttır ve kotaya o zaman girer.

**Eğilim.** Yönetici: yönetici belirleyecek · uzman görüşleri: kozmolog (a) [KZ6 §1, §3]; kriptoloğun yazılı görüşü KR4 metnidir ((b)'nin kaynağı), KZ6'ya yanıtı yok · denetçi eğilim bildirmez.

**Sade:** Bu okumada "gök yukarıda, yer aşağıda" gibi konum bilgisi için ayrı bir etiket yok; olmayacak da. Soru, ileride böyle bir etiket açılırsa nasıl açılacağını anlatan tek bir cümle.
(a) zaman (başlangıç / son) ile mekân (üst / alt) ayrı tutulsun · (b) bugünkü cümle kalsın: ikisi de zaman alanının alt değeri olsun · (c) cümle silinsin · (d) pilottan sonra karar verelim.

**Örnek (13:2; Arapça korpustan, NFC; meal Okuma 1 mealinden, `notlar/okuma_metni.json`; örnek yalnız bu kart içindir, okuyucu paketine girmez):**
ٱللَّهُ ٱلَّذِى رَفَعَ ٱلسَّمَٰوَٰتِ بِغَيْرِ عَمَدٍۢ تَرَوْنَهَا ۖ ثُمَّ ٱسْتَوَىٰ عَلَى ٱلْعَرْشِ ۖ وَسَخَّرَ ٱلشَّمْسَ وَٱلْقَمَرَ ۖ كُلٌّۭ يَجْرِى لِأَجَلٍۢ مُّسَمًّۭى ۚ يُدَبِّرُ ٱلْأَمْرَ يُفَصِّلُ ٱلْءَايَٰتِ لَعَلَّكُم بِلِقَآءِ رَبِّكُمْ تُوقِنُونَ
"Gökleri, görebileceğiniz bir direk olmaksızın yükselten Allah'tır. Sonra arşa istivâ etti; güneşi ve ayı buyruğu altına aldı — her biri belirli bir süreye kadar akıp gider. İşi çekip çevirir, âyetleri ayrıntılandırır; belki Rabbinize kavuşacağınıza kesin olarak inanırsınız."
- لِأَجَلٍۢ مُّسَمًّۭى "belirli bir süreye kadar": zaman kutbu (son). أَجَل 🜂 tetik listesinde A4 (zaman birimi); K2 burada dolar.
- رَفَعَ ٱلسَّمَٰوَٰتِ "gökleri yükseltti": mekân kutbu (üst). Bu bilgi bir zaman kelimesine bağlı değil. (b)'de K2'nin alt değeri olarak أَجَل kelimesine yazılırdı. Ayette أَجَل olmasaydı hiç yazılamazdı.

**Şema dondurmayı engelliyor mu: HAYIR.** Okuma 2'nin alanlarını, değer kümelerini, betiklerini değiştirmiyor. Dondurmada bugünkü cümle donar. Pilottan sonra (a) ya da (c) seçilirse pilot sonrası yeniden dondurmaya girer. **Pilottan sonra sorulabilir.**

---

## Ek 3 — Düzeltilmiş kart: Q-52 (birebir sorulabilir) · PİLOTTAN SONRA, TÜM METİN OKUMASINDAN ÖNCE

**Q-52 — 12:39 / 12:41 يَٰصَٰحِبَىِ ٱلسِّجْنِ: morph çözümleme kusuru · Seviye 3 (`morph_duzeltme.json` üst katmanı; tek kart, iki token aynı kusur) · örnekli · MT6 §6-3, DB6 §2**

**Ne karar veriliyor.** Dil aracı (morph) iki ayette Yusuf'un "iki zindan arkadaşı"na hitabını yanlış çözümlemiş. Düzeltilecek mi, nasıl? `veri/morph.txt` hiçbir seçenekte değişmez; düzeltmeler üst katmandadır (CLAUDE.md).

**Kusur** (`veri/morph.txt`; 12:41'de aynısı):
```
12:39:1:1  يَٰ        P  VOC|PREF|LEM:ي
12:39:1:2  صَىٰحِبَ   N  ROOT:صحب|LEM:صاحِب|NOM
12:39:1:3  ىِ        N  PRON|SUFF|1S
12:39:2:2  سِّجْنِ    N  ROOT:سجن|LEM:سِجْن|M|GEN
```
Dilbilimcinin değerlendirmesi `kesin` (DB6 §2.2):
1. **Sayı:** kelime ikildir ("iki arkadaş"); morph ikil etiketi (`MD`) koymamış.
2. **Hâl:** münâdâ muzâf mansûbdur; `NOM` yanlış, doğrusu `ACC`.
3. **Segment:** `:3` ىِ "benim" zamiri sayılmış. Oysa bu yâ ikil ekidir. Gövde fethalı (صَٰحِبَ), yâ şeddesiz; zamirle biten bir isim ayrıca ٱلسِّجْنِ'e tamlanamaz.

**Bilinmesi gereken.**
1. Bu bir araç açığıdır; metin örüntüsü kanıtı olarak kullanılmaz.
2. Okuyucu ham morph'u görür (md. 93b). Bu iki yerde metinde olmayan bir "benim" zamiri görür; gönderge alanına hedefi "konuşan" olan bir kayıt açabilir.
   Okuma 1 kaydında bu sahte zamir zaten sayılmış: `notlar/okuma_metni.json` 12:39 ve 12:41 ölçüm satırları "1S 1" diyor; iki ayette metinde birinci tekil yok (denetçi okurken fark etti; kayıt değişmez).
3. Pilot sûresinde bu yapı yok; pilot sayımları hiçbir seçenekte değişmez.
4. Mevcut üst katman biçimi yalnız etiket değiştirir (`cikar` → `yaz`); segment birleştiremez. Morph etiket kümesinde "ikil eki" diye bir etiket yok.
5. Aynı sınıfta (hitapta tamlama, `NOM` yazılmış) başka yerler de var: 33:30 يَٰنِسَآءَ ٱلنَّبِىِّ `NOM` (aynı ifade 33:32'de `ACC`), 55:33 يَٰمَعْشَرَ ٱلْجِنِّ `NOM`, يَٰقَوْمِ 28 yerde `NOM`, 19 yerde `ACC` (morph'tan sayıldı).
   İkil olan hitap tamlaması ise morph'ta başka yerde yok (VOC'lu kelimelerde ikil etiketi 0). Dilbilimci bellekten, Kur'an'da bu iki yer dışında bilmiyor.
6. Altın küme (i'râb doğru cevapları) henüz donmadı; 281 kayıtlık durumdan, okumadan önce donar (md. 101c, 105). Bu kart pilottan sonra sorulursa iki kayıt altın kümeye girmez.
   (Pilottan önce sorulursa altına girip girmeyeceği ayrıca yazılmalı: okurken bulunmuş tek bir yerin, sistematik taramadan kurulmuş altına eklenmesi seçicidir.)
7. Şema düzeltilmiş katmanı `morph_duzeltme.json` f0ab7100… (281 kayıt) diye adlandırıyor; her kayıt satırı `morph_duzeltme_sha` taşır. Düzeltme yeni bir sürüm doğurur (283 kayıt). Tüm metin okuması tek bir sürümle yapılmalı.

| | Seçenek | Bedel |
|---|---|---|
| **(a)** | **İki etiket kaydı + segment notu + kod kitabı uyarısı** (dilbilimci). `12:39:1:2` ve `12:41:1:2`: `|NOM` → `|MD|ACC` (sonuç `ROOT:صحب|LEM:صاحِب|MD|ACC`). `:3` için `_meta` altında "bilinen segment kusuru" listesi; zamir / gönderge sayan betikler bu listeyi okur (tek kaynak). Kod kitabına genel bir uyarı: "ikil eki zamir gibi ayrılmış olabilir" (adres verilmez) | Bu yapı Kur'an'da bilinen yalnız iki yerde olduğundan, genel uyarı kör okuyucuya fiilen bu iki yeri gösterir. md. 93b'ye göre düzeltmeler okuyucuya açılmaz. Düzeltilmiş katmanda aynı sınıf karışık kalır (madde 5). Yeni sürüm (madde 7) |
| **(a′)** | **(a), kod kitabı uyarısı olmadan** | Okuyucu bu iki yerde sahte zamiri görmeye devam eder; yanlış gönderge kaydı açarsa sayım düzeltilmiş katmanla yapılır, ham ve düzeltilmiş iki kayıt da yazılır (md. 93b'nin çelişki kuralı). Sınıf karışıklığı ve yeni sürüm (a)'daki gibi |
| **(b)** | **(a) + yeni düzeltme türü `segment_birlestir`** (üst katman `:2` ile `:3`'ü birleştirebilir) | Usul / şema değişikliği; tüketici betiklerin hepsi güncellenir. Okuyucu yine ham morph'u görür; kazanç yalnız düzeltilmiş katmandaki sayımlarda olur ve (a)'daki `_meta` listesi bunu zaten sağlar. Morph'ta boş yüzeyli segment emsali var (14:22:33:3); yeni tür tasarlanırsa bu dikkate alınır |
| **(c)** | **Düzeltme yok, yalnız kayıt** (bilinen araç açıkları listesi) | Düzeltilmiş katmanda iki yer tekil ve `NOM` kalır; sahte zamir sayımlarda kalır (2 fazla). Her tüketici bunu kendisi bilmek zorunda |
| **(d)** | **Ertele: hitap tamlaması i'râb taramasıyla birlikte** (33:30, 55:33, يَٰقَوْمِ sınıfı; md. 85c / 89a tipi tarama; ayrı Seviye 3 kart) | Tarama yapılana kadar bu iki yer düzelmez. Tarama tüm metin okumasından önce bitmezse, tüm metin sayımları kusurlu katmanla yapılır. Kazanç: sınıf tek seferde, tutarlı düzelir; okurken bulunan tek yerin seçici düzeltilmesi olmaz |

**Ne zaman önerildi (beyan).**
- Diş farkı (يصحبي / يصيحبي) taban–morph hiza betiğiyle **aranırken bulundu** (MT6 §3).
- Hâl / ikil kusuru aynı morph satırına bakarken **okurken fark edildi** (MT6 §6-3).
- Dilbilimcinin `kesin` değerlendirmesi ve (a)–(c) seçenekleri: 74bf1831, 2026-12-10 08:10 +0300.
- (a′) ve (d) ile 6.–7. maddeler bu denetimde yazıldı.
- Hiçbir seçenek okuma ya da test sonucuna bağlı değil.

**Kota ve kayıt.** Tek Seviye 3 kart. Koşu yok, ajan çağrısı yok. Uygulama betikle yapılır (emsal `betikler/onarim_md105/irab_tartismali_uygula.py`); `morph_duzeltme.json` SHA'sı ve kayıt sayısı kayda geçer.
Açık ön-kayıt sayısı 1 (Okuma 2 şeması); bu kart ön-kayıt açmaz. (d) seçilirse tarama ayrı bir iştir ve o zaman ayrıca sorulur.

**Eğilim.** Yönetici: yönetici belirleyecek · uzman görüşleri: dilbilimci (a) [DB6 §2.4]; metin tarihçi düzeltme önermedi, değerlendirmeyi dilbilimciye bıraktı [MT6 §5, §6-3] · denetçi eğilim bildirmez.

**Sade:** Yusuf zindandaki **iki** arkadaşına sesleniyor. Kullandığımız dil aracı kelimeyi tek kişi + "benim" diye çözümlemiş, hâlini de yanlış yazmış. Aracın dosyasına dokunmadan üstüne düzeltme notu koyabiliriz.
(a) düzelt ve okuyuculara genel bir uyarı yaz · (a′) düzelt, uyarı yazma · (b) düzelt ve kelime parçalarını birleştirebilen yeni bir düzeltme türü aç · (c) düzeltme, yalnız not al · (d) aynı türden öteki hitapları tarayınca hepsini birlikte düzelt.

**Örnek (12:39; Arapça: Okuma 2 ana kolu, `metin_taban.tum_ayetler("ana")`, md. 83a / 86, NFC. `veri/kuran_veri.json` ve morph dişli يَٰصَىٰحِبَىِ yazar; fark yalnız diştir, i'râbı etkilemez. Meal Okuma 1 mealinden, `notlar/okuma_metni.json`. Örnek yalnız bu kart içindir, okuyucu paketine girmez):**
يَٰصَٰحِبَىِ ٱلسِّجْنِ ءَأَرْبَابٌۭ مُّتَفَرِّقُونَ خَيْرٌ أَمِ ٱللَّهُ ٱلْوَٰحِدُ ٱلْقَهَّارُ
"Ey zindan arkadaşlarım! Ayrı ayrı rabler mi hayırlı, yoksa tek ve her şeye üstün olan Allah mı?"
Mealdeki "arkadaşlarım" Türkçe hitap üslubudur; Arapçada "benim" zamiri yoktur. Meal değişikliği önerilmiyor (DB6 §2.2).

**Şema dondurmayı engelliyor mu: HAYIR.** 12:39 / 12:41 pilot sûresinde değil; pilot sayımları değişmez. Şema düzeltilmiş katmanı SHA ile adlandırıyor; sonraki bir düzeltme yeni sürüm olarak kaydedilir.
**Pilottan sonra sorulabilir**, ama tüm metin okumasından önce karara bağlanmalı. Pilottan sonra sorulursa iki kayıt altın kümeye girmez (madde 6).
