# Denetim — Q-48 (uyum ölçüm ayrıntıları, paket) ve Q-49 (iki okuyucuda eksik veride birincil ölçü) kartları

**Hüküm: iki kart da kuyruktaki hâliyle KALIR** (`notlar/KUYRUK_okuma2.md` sat. 342–350). Birebir sorulabilir düzeltilmiş metin Ek 1 (Q-49) ve Ek 2 (Q-48) bölümlerinde.

En ağır bulgular:
- **B-1.** Q-49 (a) md. 128a ile fiilen çelişiyor. Seyrek bir alanda tek bir asimetrik eksik birim, PABAK'ı birincil olmaktan çıkarıyor. Sentetik örnekte bant `guvenilir` iken `guvenilmez` oluyor.
- **B-2.** İki okuyucuda α, κ ile aynı birimlerden hesaplanıyor. "Eksik veri varsa α" kuralı eksik veriyi hesaba katmıyor; yalnız ölçüyü değiştiriyor.
- **B-6.** Q-48 S8 (PABAK'ın k'si) md. 128a'dan sonra artık "küçük ayrıntı" değil. Kod kitabının değer kümesine bağlı olarak PABAK 0,667 ya da 0,778 çıkıyor. Bu yüzden (a)'nın ne yapacağı bugün belli değil.

Denetçi: bağımsız denetim, Mercek Oturum 25 (gece), 2026-12-11. Kur'an üzerinde ölçüm yapılmadı.
Yalnız `uyum.py` v0.1.1 (SHA `a1887112…cdaa`, doğrulandı) sentetik veriyle koşturuldu. Sentetik betikler depo dışında, `/tmp/q49/` altında (`sentetik.py` bb6f9086…, `kos.py` 92ac0e25…).
Veri: iki okuyucu (A, B), ikili alan {var, yok}, kapılı, `evre tum`, 20 küme, tohum 2026,12,11, B = 2000.
Koşu iki kez yapıldı; 8 çıktı dosyası bayt bayt aynı. cwd `/` iken de aynı sonuç alındı.

## 0. Otomatik denetimler
- `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0. **GEÇER.**
- `anahtar_denetim.py` (`betikler/` içinden, `PYTHONHASHSEED=0`, çıktı scratch'e yazıldı): ilk 2 satır dışında tabanla diff 0 satır. BOZUK 258 = 258.
  "taranan" 83827, taban 83696; bu fark önceki denetimle (`rapor_q27_kart.md`) aynı, yeni bir fark yok.
- `boyut_denetim.py`: rc 0, uyarı yok.
- `uyum_sinama.py`: rc 0, **35/35**. SHA'lar kart §8 ile aynı (`uyum.py` a1887112…, `uyum_sinama.py` 2c2989ab…).
- `git status`: izlenen dosyalardan yalnız `KUYRUK_okuma2.md`, `ONKAYIT_okuma2_sema_taslak.md` ve `GOLGE_KARSILASTIRMA_TASLAK.md` değişmiş. Bunlar matematikçinin süren işi; dokunulmadı.
  Q-48 / Q-49 satırları bu değişiklikte yok (git diff ile bakıldı).

## 1. Sentetik koşu sonuçları (kanıt tablosu)
| Koşu | Hücreler (ikisi var / ikisi yok / A var B yok / A yok B var) + eksik | eksik_veri_birim | n (α) = n (κ) | κ | α | PABAK | v0.1.1 birincil → bant |
|---|---|---|---|---|---|---|---|
| ornek1_eksiksiz | 15 / 15 / 3 / 3 | 0 | 36 = 36 | 0,666667 | 0,671296 | 0,666667 | κ → `guvenilmez` |
| ornek1_4eksik | aynı + 4 birimde A kapı kapalı | 4 | 36 = 36 | 0,666667 | 0,671296 | 0,666667 | **α → `sinirli`** |
| ornek2_eksiksiz | 10 / 1580 / 5 / 5 (pozitif pay 0,0094, seyrek) | 0 | 1600 = 1600 | 0,663512 | 0,663617 | 0,9875 | PABAK → `guvenilir` |
| ornek2_1eksik | aynı + 1 birimde A kapı kapalı | **1** | 1600 = 1600 | 0,663512 | 0,663617 | 0,9875 | **α → `guvenilmez`** |
| ornek2_ikisi_kapali | aynı + 50 birimde ikisi de kapı kapalı | **0** | 1600 = 1600 | 0,663512 | 0,663617 | 0,9875 | PABAK → `guvenilir` |
| kol_farki | 10 / 1580 / 5 / 5 + 1 birimde A `belirsiz_okuyucu`, B `yok` | birincil kol 0, `ikincil_bo_eksik` 1 | 1601 | — | — | — | birincil kol PABAK 0,990 `guvenilir`; `ikincil_bo_eksik` kolu **α 0,664 `guvenilmez`** |
| s8, örnek 1, değer kümesinde üç eksik kodu var | 15 / 15 / 3 / 3 | 0 | 36 | 0,666667 | — | **0,777778** (k = 4; `ikincil_ayri` k = 5 → 0,791667) | κ → `guvenilmez` |
| s8, örnek 2, değer kümesinde üç eksik kodu var | 10 / 1580 / 5 / 5 | 0 | 1600 | 0,663512 | — | 0,991667 (k = 4) | PABAK; yaygınlık artık "en büyük pay 0,9906" (ikili dal değil) |

ornek1 DN6 Ek'teki küçük verinin aynısı: κ 0,666667, α 0,671296, n 36 (`rapor_oturum27_tur6.md` Ek). Hücreleri bu raporda kesirli aritmetikle yeniden bulup betikle doğruladım.
GA (ornek1, κ): yüzdelik [0,444; 0,879], BCa [0,424; 0,842]. ornek2 PABAK: yüzdelik [0,9825; 0,9925], BCa [0,9825; 0,9938].

## 2. Bulgular

**B-1 (ağır) — Q-49 (a), md. 128a ile çelişiyor.** Kodda seçim sırası şöyle (`uyum.py` sat. 545–552): alan `olcu` > `eksik_birim > 0` ise α > seyrekse PABAK > κ.
md. 128a'da kullanıcının sözü "(a) PABAK birincil". Bu seçenek koşulsuzdu: "seyrekte PABAK birincil, κ yanında".
Kuyruktaki (a) seçilirse, seyrek bir alanda **tek bir** asimetrik eksik birim PABAK'ı birincil olmaktan çıkarır. ornek2_1eksik'te tek bir kapı farkı bandı `guvenilir`den (PABAK 0,9875) `guvenilmez`e (α 0,6636) çeviriyor.
Kuyruk bunu yalnız "seyrek alanda α PABAK'ın önüne geçer" diye söylüyor. Bedeli (bant değişimi, eşik yok) yazılı değil.
128a "Q-49 ile birlikte okunur" notuyla verildi, yani (a) 128a'yı yeniden açmıyor. Ama 128a'yı "eksik verisi olmayan seyrek alanlar"la sınırlıyor; bu sınırlama kartta açıkça yazılmalı.
Düzeltme: Ek 1'de seçenekler 128a'ya göre yeniden kuruldu. Her seçeneğin iki örnekteki sonucu tabloda verildi.

**B-2 (ağır) — İki okuyucuda α eksik veriyi kullanmıyor.** α yalnız en az iki değeri olan birimlerden kuruluyor (sat. 486 `if len(vs) >= 2`). İki okuyucuda bu, κ'nın kullandığı ortak birimlerin aynısı.
Kanıt: dört eksikli koşunun hepsinde n(α) = n(κ) (36 = 36, 1600 = 1600).
MA2 B'nin "(3 okuyucu ya da eksik veri)" gerekçesi üç ve daha fazla okuyucuda geçerli. İki okuyucuda α'ya geçmek yalnız tahmin ediciyi değiştiriyor: ortak marjinal ve küçük örneklem düzeltmesi.
ornek1'de α ile κ arasındaki fark (0,6713 − 0,6667) eksik birimlerden gelmiyor; eksiksiz koşuda da α 0,6713.
Kart "bir okuyucunun boş bıraktığı birimler varken hangi sayıya bakılacağı" diye soruyor. Bu soru, sanki α boş birimleri kullanıyormuş izlenimi veriyor. Düzeltme: Ek 1, "Bilinmesi gereken" maddesi.

**B-3 (orta) — "md. 103b yüzünden hemen her alanda yapısal eksik" ifadesi kodla tam örtüşmüyor.** `eksik_birim` yalnız **asimetrik** eksikleri sayıyor (sat. 474–478: `0 < dolu < okuyucu sayısı`).
İki okuyucuda da kural `uygulanmaz` olan ya da iki okuyucunun da kapıyı kapattığı birim sayılmıyor (ornek2_ikisi_kapali: 50 birim, eksik 0, PABAK kalıyor).
Tetikleyen durumlar şunlar: kapı farkı (bir okuyucu açar, öteki kapatır), bir okuyucuda satır olmaması, tek taraflı kural `uygulanmaz`, `ikincil_bo_eksik` kolunda tek taraflı `belirsiz_okuyucu`.
Kapılı alanlarda en az bir kapı farkı çıkması çok olası. Bu yüzden "pratikte çoğu kapılı alanda α" sonucu doğru, ama gerekçesi md. 103b değil, kapı / satır asimetrisi. Ek 1'de düzeltildi.

**B-4 (orta) — (a)'da kollar farklı ölçüyle raporlanıyor.** Birincil ölçü her kolda ayrı seçiliyor (sat. 808–809, kol başına `alan_kol_uyumu`).
kol_farki koşusunda tek bir `belirsiz_okuyucu` birimi `ikincil_bo_eksik` kolunu α'ya çeviriyor (0,664, `guvenilmez`). Birincil kol ise PABAK'ta kalıyor (0,990, `guvenilir`).
md. 103b'nin üç kolu karşılaştırılırken bu fark, "belirsiz_okuyucu'yu eksik saymanın etkisi" gibi okunabilir. Oysa fark ölçünün değişmesinden geliyor. (a)'nın bedeline yazıldı.

**B-5 (orta) — `tetik_gecerli` taslakta açıkça PABAK.** Taslak §4 sat. 129 (şema 1.1.4, e3bc751d) bunu yazıyor. Alan dosyasında `olcu: pabak` yazılırsa "alan tanımı" eksik veriden önce geliyor (sat. 545); o zaman Q-49 bu alanı etkilemiyor.
MA6 S10 notundaki "`tetik_gecerli`… eksik veri varsa α PABAK'ın önüne geçer" cümlesi yalnız alan dosyası `olcu` taşımazsa doğru. Alan dosyası (kod kitabı madde 12) henüz yok.
Kartta bilgi satırı olarak yazıldı. Kod kitabı dondurulurken hangi alanların `olcu` taşıdığı listelenmeli (yönetici; Seviye 2 kod kitabı kartında görünür olmalı).

**B-6 (ağır) — Q-48 S8, md. 128a'dan sonra sonuç değiştiren bir madde oldu.** Kod (sat. 506): k = gözlenen kategoriler ∪ kol eşlemesinden geçmiş `deger_kumesi`.
Kod kitabının değer kümesinde üç eksik kodu (`uygulanmaz`, `belirsiz_metin`, `belirsiz_okuyucu`) yazılıysa, bunlar hiç gözlenmese de k'ye giriyor. Birincil kolda k = 4, `ikincil_ayri` kolunda k = 5 oluyor.
Etkileri (s8 koşuları):
- PABAK 0,667'den 0,778'e çıkıyor (örnek 1), veri hiç değişmeden. Genel olarak PABAK = 1 − (1 − Po)·k/(k − 1); k 2'den 4'e çıkınca PABAK'ın 1'e uzaklığı üçte bir küçülür.
  Seyrek ve çok yüksek uyumlu alanda fark küçük kalıyor (örnek 2: 0,9875 → 0,9917, bant aynı). Ama seyrek bir alanda gözlenen uyum 0,85 ise PABAK 0,70'ten (`sinirli`) 0,80'e çıkıyor; GA alt sınırı da ≥ 0,67 olursa bant `guvenilir` oluyor (elle hesap).
- Aynı veride kollar arasında PABAK farklı çıkıyor: 0,7778 / 0,7917 / 0,7778.
- Alan K = 2 dalından çıkıyor (sat. 514). Seyreklik artık pozitif payla değil, en büyük payla ölçülüyor; ppos / pneg hiç hesaplanmıyor.
MA6'nın cümlesi ("eksik kodları gözlenmişse dahil") kodla birebir değil: kod, değer kümesinde yazılı her şeyi sayıyor.
Kuyruktaki "(a) hepsi v0.1.1'deki gibi" seçeneğinin S8 sonucu bugün belirsiz, çünkü kod kitabının değer kümesine bağlı. Kuyruktaki "Sade: sonucu küçük ölçüde etkiler" de S8 için yanlış.
Düzeltme: Ek 2'de S8 için açık alt seçenekler var. Bu alt seçenekleri (ii) ve (iii) bu denetimde ben yazdım.

**B-7 (orta) — Q-48 (b) "madde madde" yanıtlanamaz.** Kuyrukta yalnız S3 için bir alternatif var ("her yerde BCa"). S5, S7, S8 ve S9 için alternatif yazılmamış.
Düzeltme: Ek 2'de her maddenin v0.1.1 hâli (satır numarasıyla), alternatifi ve bedeli tek satırda.

**B-8 (orta) — S7 metni kodla tam örtüşmüyor.**
- `cogunluk()` (sat. 576–585), en az iki tekrar aynı değeri vermiyorsa ya da en çok görülen değer tek değilse eksik döndürüyor. Bu yüzden "bir tekrar eksik + iki farklı" ve "iki tekrar eksik" durumları da eksik sayılıyor. Kuyrukta "üç tekrar farklıysa" yazıyor; dar kalıyor.
- Δ'daki U, alanın birincil kolundaki **α**'dır (sat. 886). Birincil ölçü κ ya da PABAK olsa da böyle. Δ = K − U okuyucu başına veriliyor (sat. 910), U ise iki okuyucu için tek.
- Taslak §4 sat. 141 (1.1.4) U'yu tek tanımlıyor, MQ31 "tek Δ" diyor. Ek 2'de doğru metin var.

**B-9 (orta) — S3'ün "tüm metinde küme sûre" kısmı kodun davranışı değil.** Kod kümeyi `--eslem` dosyasından alıyor (belge sat. 25–26). Bu dosyayı üreten betik henüz yok (taslak §8).
Yani (a) "v0.1.1'deki gibi" bu kısım için kodu değil, girdi sözleşmesini onaylıyor. Kod tarafı şöyle:
- birincil GA pilotta BCa, tüm metinde yüzdelik. Bu hem alan uyumunda (sat. 532) hem uç ve öğe F1'de (sat. 637) geçerli;
- K her evrede BCa (sat. 906–907).
Kuyruk uç / öğe F1'in de kapsandığını yazmıyor. Ek 2'de eklendi. Eşlem betiği yazıldığında "tüm metinde küme = sûre" denetimi o betiğin sınamasına girmeli (Seviye 1).

**B-10 (hafif; Seviye 1) — S9 tohum akışlarının belgesi eksik.**
- Belge sat. 53–54 uç akışını `[*tohum, 900 + j]` diye yazıyor; kod (sat. 847) `[*tohum, 900 + j, k_no]` kullanıyor (birincil / hafiza / tumu).
- Öğe hizalaması `[*tohum, sira_no, j]` (sat. 876) ve koşullu H1 κ'nın çocuk tohumu `rng.integers(0, 2**32, size=4)` (sat. 658) ne belgede ne MA6 S9 listesinde var.
- Çakışma yok: akış önekleri ayrışık. numpy'de `[…, 3]` ile `[…, 3, 0]` farklı akış veriyor (denendi). Uç `[900 + j, …]` ile alan `[sira_no, …]` ancak 900'den fazla alan olursa çakışır.
- Düzeltme: dondurmadan önce belge satırı koda uydurulsun. Bu bir belge düzeltmesi, Seviye 1, diff ile; kullanıcıya sorulmaz.

**B-11 (orta) — Usul satırları eksik.** İki kartta da şunlar yok: Seviye gerekçesi, seçeneklerin ne zaman yazıldığı, kota, açık ön-kayıt sayısı, "Sade:" ve örnek (Q-48'de hiç yok; Q-49'da yalnız atıf var).
Eğilim satırı da usule aykırı: "Eğilim (a) [MA6]" uzmandan gelen bir eğilim. Q-48'de "Eğilim (a) (yönetici önerisi: paket seçenekleri)" yazıyor (Oturum 27 Dersler; `rapor_q27_kart.md` B-7).
Olgular:
- Q-48 / Q-49 seçenekleri commit 74bf1831'de (2026-12-10 08:10 +0300) yazıldı. md. 128, f3b5c099 ile (2026-12-10 17:35 +0300) geldi. Yani Q-49 seçenekleri **128a'dan önce** yazıldı.
- `uyum.py` hiçbir Kur'an verisine koşulmadı. Seçenekler hiçbir sonuca bağlı değil.
- Açık ön-kayıt bugün 1 (Okuma 2 şeması; md. 129 Aile 3 Aşama 1'i kapattı). Kararlar bu ön-kaydın §4'üne girer.
- Koşu yok, ajan çağrısı yok.

**B-12 (karar önerisi) — paket mi, ayrı kart mı.** Q-49 ayrı ve örnekli sorulmalı. 128a ile etkileşiyor ve bandı değiştirebiliyor.
Seviyeden emin olunamayan iş bir üst seviyeye çıkar: 128a'yı sınırlayan bir seçim toplu onaya gömülmemeli.
Q-48 paket kalabilir. S8 içinde açık alt seçenek olmalı, S6 bilgi olarak girer, S9 tohum maddesi Seviye 1 notu olarak kalır.
Toplam 2 kart, kota (tur başına en çok 3) içinde. Sorulma sırası: önce Q-49, sonra Q-48. S8'in bedeli PABAK'ın nerede birincil olduğuna bağlı.
Q-57 (şema dondurma kartıyla, Seviye 3) bu tura girmez.

## 3. Kart dışında (dokunulmadı; yöneticiye)
- MA6 S10 notu (`okuma2_tur6/matematikci.md` sat. 124) ve kuyruk sat. 349'daki "md. 103b yüzünden" ifadesi B-3'e göre düzeltilmeli. Belge düzeltmesi, Seviye 1, diff ile.
- `uyum.py` belge sat. 53–54 (B-10): v0.2'de ya da dondurma öncesi.
- Q-49 hangi seçenekle kapanırsa kapansın, `uyum_sinama.py`'ye iki sınama eklenmeli:
  - "iki okuyucuda n(α) = n(κ)" (B-2);
  - "seyrek alanda tek asimetrik eksik birim → seçilen kurala göre ölçü" (ornek2_1eksik).
- Ekip masası için denetçi kartı önerisi (bu raporda yazmadım; görev "yalnız rapor dosyası" diyor): sentetik ölçü sınamalarında "aynı veri, farklı tahmin edici" farkının "eksik veri etkisi" gibi raporlanma riski (B-2, B-4).

## 4. GEÇER için gerekenler
B-1 … B-9 ve B-11 kartta düzeltilmeli. Ek 1 ve Ek 2 bunları karşılıyor. B-10 Seviye 1 notu olarak kalır.
Yönetici kartları Ek 1–2'den farklı yazarsa, kısa bir fark (diff) teyidi yeter.

---

## Ek 1 — Düzeltilmiş kart: Q-49 (birebir sorulabilir)

**Q-49 — İki okuyuculu nominal alanda, bir okuyucunun boş bıraktığı birim varken birincil uyum ölçüsü · Seviye 2 · tek kart, örnekli (md. 128a ile etkileşir) · MA6 S10, denetim Y2-1**

**Ne karar veriliyor.** İki okuyucu aynı tek değerli alanı (ör. bir kapılı "var / yok" alanı) kodladığında, bant (`guvenilir` / `sinirli` / `guvenilmez`) hangi uyum sayısından okunacak? Soru yalnız şu durum için: en az bir birimde bir okuyucu değer vermiş, öteki vermemiş.
Öteki okuyucunun değer vermemesinin nedeni kapıyı kapatması, satır yazmaması, tek taraflı kural `uygulanmaz` ya da ikincil kolda `belirsiz_okuyucu` olabilir.
Çok etiketli ve sıralı alanlar, ayrıca üç ve daha fazla okuyucu, bu karardan etkilenmez; orada her zaman α kullanılır.

**Bilinmesi gereken.**
1. İki okuyucuda α da κ da yalnız iki okuyucunun da değer verdiği birimlerden hesaplanır. Boş bırakılan birim ikisine de girmez. Yani α "eksik veriyi kullanan ölçü" değildir; seçim yalnız ölçünün türünü değiştirir.
2. İki okuyucunun da boş bıraktığı birim (ikisinde de kural `uygulanmaz` ya da ikisi de kapı kapalı) "eksik" sayılmaz. Yalnız biri dolu, öteki boş olan birim sayılır. Kapılı alanlarda böyle en az bir birim çıkması çok olasıdır.
3. md. 128a: seyrek alanda (pozitif pay < 0,10 ya da > 0,90) PABAK birincil. Bu kararın kayıt notu "Q-49 ile birlikte okunur" der.
4. Kod kitabı bir alana açıkça ölçü yazarsa (taslak §4: `tetik_gecerli` PABAK), o yazı her kuraldan önce gelir. Bu karar o alanı etkilemez.

**Örnek (sentetik veri, Kur'an verisi değil; `uyum.py` v0.1.1 ile koşturuldu).**
- **Örnek A — yaygın alan.** 40 birim. İki okuyucunun da değer verdiği 36 birimde 15'inde ikisi "var", 15'inde ikisi "yok" demiş, 6'sında ayrışmışlar (3 + 3). Kalan 4 birimde A kapıyı kapatmış, B "var" demiş.
  κ = 0,667, α = 0,671; ikisi de aynı 36 birimden. Bant eşiği 0,67: κ ile `guvenilmez`, α ile `sinirli`. Eksik 4 birim hiç olmasaydı da α yine 0,671 olurdu.
- **Örnek B — seyrek alan.** 1600 birim: 10'unda ikisi "var", 1580'inde ikisi "yok", 10'unda ayrışmışlar (5 + 5).
  PABAK = 0,988 (`guvenilir`), κ = 0,664, α = 0,664. Bir tek birimde A kapıyı kapatırsa (B "yok" demiş), eksik birim sayısı 1 olur.

| | Seçenek | A: bant | B, 1 eksik: bant | Bedel |
|---|---|---|---|---|
| **(a)** | v0.1.1 aynen (MA2 B): alan tanımı > eksik varsa α > seyrekse PABAK > κ | α 0,671 `sinirli` | **α 0,664 `guvenilmez`** | md. 128a eksik verisi olmayan seyrek alanlarla sınırlanır: tek bir kapı farkı PABAK'ı devre dışı bırakır. Eşik yok, bir birim yeter. md. 103b'nin üç kolu farklı ölçülerle raporlanabilir (tek bir `belirsiz_okuyucu` yalnız `ikincil_bo_eksik` kolunu α'ya çevirir; sentetikte 0,990 → 0,664). α'nın eksik veri üstünlüğü iki okuyucuda yok (madde 1) |
| **(b)** | 128a önce: alan tanımı > seyrekse PABAK > eksik varsa α > κ | α 0,671 `sinirli` | PABAK 0,988 `guvenilir` | 128a koşulsuz kalır. Seyrek olmayan alanda tek eksik birim ölçüyü yine κ'dan α'ya çevirir (A'da bant değişir), aynı birimlerle. Eşiksiz anahtar sürer. Kod sırası değişir (v0.2) |
| **(c)** | İki okuyucuda α birincil olmaz: alan tanımı > seyrekse PABAK > κ. α ve eksik birim sayısı her zaman yanında raporlanır | κ 0,667 `guvenilmez` | PABAK 0,988 `guvenilir` | 128a koşulsuz kalır. Bir eksik birim ölçüyü değiştirmez. MA2 B tablosundaki "(… ya da eksik veri)" ibaresinden ayrılınır; MA2 B uzman kartıdır, kullanıcı kararı değildir. Kod değişir (v0.2). α üç ve daha fazla okuyucuda birincil kalır |
| **(d)** | (b) gibi, ama α yalnız eksik birim oranı bir eşiği (ör. %5; payda tüm birimler) aşarsa | A'da 4/40 = %10 → α 0,671 `sinirli` | PABAK 0,988 `guvenilir` | Eşiğin dayanağı yok: %5 MA6'nın örneği, kaynaklı değil. Eşik çevresinde tek birim bandı değiştirebilir. Madde 1 yüzünden eşik α'ya veri kazandırmaz |

**Ne zaman önerildi (beyan).**
- (a), (b eski: "her zaman κ, α yanında") ve (c eski: %5 eşik) 2026-12-10 sabahı, commit 74bf1831'de yazıldı. Bu md. 128a'dan (aynı gün öğleden sonra) önceydi.
- Bu karttaki (b) "128a önce" ve (c) "iki okuyucuda α yok", ayrıca (d)'nin sırası 128a'dan **sonra**, bu denetimde yazıldı.
- Hiçbir seçenek gerçek veriye dayanmıyor: uyum betiği Kur'an üzerinde hiç koşulmadı. Örnekler sentetiktir.

**Kota ve kayıt.** Bu turda 2 kart var (Q-49 ve Q-48 paketi; tur başına en çok 3). Koşu yok, ajan çağrısı yok.
Açık ön-kayıt sayısı 1 (Okuma 2 şeması). Karar bu ön-kaydın §4'üne ve `uyum.py` v0.2'ye girer; yeni ön-kayıt açılmaz. (a) seçilirse kayda "md. 128a eksik verisiz seyrek alanlarla sınırlanır" cümlesi de yazılır.

**Eğilim.** Yönetici: yönetici belirleyecek · matematikçi görüşü: (a) [MA6 S10; md. 128a'dan önce yazıldı] · denetçi eğilim bildirmez. Bulgu olarak: (a)'nın 128a ile çelişkisi ve iki okuyucuda α'nın eksik veri üstünlüğünün olmaması.

**Sade:** İki okuyucudan biri bir birimi boş bırakınca hangi uyum sayısına bakacağımızı soruyoruz. Boş birim iki sayıya da girmiyor; yani bu seçim yalnız "hangi formül" seçimi.
Bugünkü kodda tek bir boş birim, nadir etiketlerde sizin seçtiğiniz PABAK'ı devre dışı bırakıyor. Örnek B'de bu, bandı "güvenilir"den "güvenilmez"e çeviriyor.
(a) bugünkü kod · (b) nadir etiketlerde PABAK her zaman önce gelsin · (c) iki okuyucuda boş birim ölçüyü hiç değiştirmesin · (d) boş birimler belli bir oranı aşınca α.

---

## Ek 2 — Düzeltilmiş kart: Q-48 (birebir sorulabilir)

**Q-48 — Uyum ölçüm ayrıntıları · Seviye 2 (toplu paket; S8 açık alt seçenekli) · MA6 S3, S5, S7, S8, S9 (ilk yarı) + S6 bilgi · `uyum.py` v0.1.1 (a1887112…), betik kodu bugün böyle çalışıyor**

**Ne karar veriliyor.** Uyum sayılarının hesap ayrıntıları. Her madde için betiğin bugünkü davranışı, satır numarası, alternatifi ve bedeli aşağıda.
"(a) hepsi bugünkü gibi" seçilirse, S8 dışındaki maddelerde kod değişmez. S8'in sonucu kod kitabına bağlı; aşağıda açıklandı.

| Madde | Bugünkü davranış (v0.1.1; satır) | Alternatif | Bedel / not |
|---|---|---|---|
| **S3** Birincil güven aralığı (GA) türü | Alan uyumu (sat. 532), uç ve öğe F1 (sat. 637): pilotta BCa, tüm metinde yüzdelik. Kararlılık K: her evrede BCa (sat. 906–907; taslak §4 sat. 142 (1.1.4), kodda "sat. 141" diye anılıyor). Tüm metinde küme = sûre: bu kodda değil, `--eslem` girdi sözleşmesinde (belge sat. 25–26); eşlemi üreten betik henüz yok | Her yerde BCa | Fark küçük. Sentetik örnekte alt sınır yüzdelik 0,444, BCa 0,424. Bant alt sınıra (0,67) yakınsa değişebilir. "Blok kümeli" ifadesinin tüm metindeki karşılığı sûre kümesidir; seçiminiz bunu da teyit eder |
| **S5** Hafızadan bulunan uçlar | `bulus: hafiza` uçları uç uyumunun birincil tablosundan çıkar. Üç tablo verilir: birincil (hafıza hariç), hafıza, hepsi (sat. 842–847) | Hafıza uçları birincil tabloda kalır | Ezberden gelen ortak bilgi iki okuyucuda uyumu şişirebilir; ayrı tablo bunu gösterir. Kaynak: MA3 §1'in kenar kuralı uca uygulandı; taslak §3 bunu uç grafı için söylüyor, uyum için söylemiyor |
| **S7** Kararlılık farkı Δ ve çoğunluk kodu | Δ = K − U, okuyucu başına ayrı verilir (sat. 910). U, iki okuyucunun 1. tekrarları arasındaki α'dır (sat. 886); birincil ölçü κ ya da PABAK olsa da α kullanılır. Çoğunluk kodu: üç tekrardan en az ikisi aynı değeri vermiyorsa eksik (sat. 576–585). Bu, bir ya da iki tekrar boşsa da geçerli | Tek Δ (MQ31 metni: okuyucuların K ortalaması − U) | Okuyucu başına Δ, okuyuculardan birinin kararsız olduğunu gizlemez. Tek Δ MQ31'in sözüne daha yakın. Çoğunluk kuralı yalnız ikincil U'yu ("yukarı yanlı") etkiler |
| **S8** PABAK'taki kategori sayısı k | k = gözlenen kategoriler ∪ kod kitabı değer kümesi (sat. 506). Değer kümesinde üç eksik kodu (`uygulanmaz`, `belirsiz_metin`, `belirsiz_okuyucu`) yazılıysa, hiç gözlenmeseler de sayılır | **(ii)** k = değer kümesinin eksik kod olmayan değerleri ∪ gözlenen (eksik kod yalnız gözlenirse sayılır) · **(iii)** k = yalnız gözlenen kategoriler | **md. 128a'dan sonra sonuç değiştirir:** seyrek alanda PABAK birincildir. Aynı veriyle k 2'den 4'e çıkınca PABAK'ın 1'e uzaklığı üçte bir küçülür: gözlenen uyum 0,833 ise 0,667 → 0,778; seyrek alanda gözlenen uyum 0,85 ise 0,70 (`sinirli`) → 0,80 (alt sınıra göre `guvenilir` olabilir); 0,994 ise 0,988 → 0,992. Kollar arasında da k farklı (sentetik: 0,778 / 0,792 / 0,778). Ayrıca alan ikili sayılmaz: seyreklik pozitif payla değil en büyük payla ölçülür, pozitif / negatif özgül uyum hesaplanmaz. (ii)'de iki durumda da 0,667. Değer kümesinin eksik kodları içerip içermeyeceği kod kitabında henüz yazılı değil; o yüzden bugünkü davranışın sonucu belirsiz. (ii) ve (iii) bu denetimde yazıldı |
| **S9** (ilk yarı) Uç bandında n ve küme | Bant n'i = \|A\| + \|B\| − \|H1\| (sat. 638). Eşleşme, bootstrap'ta A tarafının kümesine yazılır (sat. 629) | Eşleşme B'nin kümesine yazılır ya da iki kümeye yarım yarım | Küme sınırını aşan eşleşme yalnız pilotta olur (10 ayetlik bloklar); tüm metinde pencere sûre içinde, küme de sûre. Etkisi çok küçük |
| **S6** (bilgi) | Sıralı alanlarda eksik kodlar ölçekte yer alamaz, eksik sayılır (sat. 164) | — | Matematiksel zorunluluk. md. 103b'nin "iki belirsiz tek kategori" kuralı sıralı ölçekte uygulanamaz |
| **S9** (ikinci yarı; Seviye 1, sorulmaz) | Tohum akışları. Kodda: alan `[t, sıra]`, ikincil kol `[t, sıra, kol]`, kararlılık `[t, sıra, 100 + okuyucu]`, uç `[t, 900 + çift, tablo]`, öğe `[t, sıra, çift]`, koşullu H1 κ çocuk tohumla | — | Belge satırı (sat. 53–54) kodla birebir değil. Dondurmadan önce düzeltilir (Seviye 1, diff ile). Akışlar çakışmıyor |

**Seçenekler.**
- **(a)** Hepsi bugünkü gibi. S8'de bugünkü davranış kalır; PABAK, kod kitabının değer kümesine göre değişir.
- **(a′)** Hepsi bugünkü gibi, S8 hariç: S8'de (ii) (denetçi önerisi bu kartta yazıldı).
- **(b)** Madde madde: her madde için tablodaki "bugünkü" ya da "alternatif" sütununu söyleyin.
- **(c)** Şimdi karar verme. Uyum v0.2 ve şema dondurma bekler.

**Ne zaman önerildi (beyan).**
- S3–S9'un bugünkü davranışları ve S3'ün "her yerde BCa" alternatifi 2026-12-10 sabahı yazıldı (74bf1831; MA6 §6). Bu, md. 128'den önceydi.
- S5, S7, S9 alternatifleri, S8 (ii)–(iii) ve (a′) bu denetimde, md. 128'den sonra yazıldı.
- Uyum betiği Kur'an üzerinde hiç koşulmadı; seçenekler hiçbir sonuca bağlı değil.

**Kota ve kayıt.** Bu turun 2. kartı (Q-49 ile; tur başına en çok 3). Koşu yok. Açık ön-kayıt sayısı 1 (Okuma 2 şeması). Kararlar ön-kaydın §4'üne ve `uyum.py` v0.2'ye girer.
Q-49'dan **sonra** sorulmalı: S8'in ağırlığı, PABAK'ın hangi alanlarda birincil olacağına (Q-49) bağlı.

**Eğilim.** Yönetici: yönetici belirleyecek · matematikçi görüşü: bugünkü davranışlar (MA6 §6; madde madde eğilim yazılı değil) · denetçi eğilim bildirmez. Bulgu olarak: S8'in sonucu kod kitabına bağlı (B-6).

**Örnek (sentetik).**
- S8: 36 birimde iki okuyucu 30'unda aynı, 6'sında farklı demiş (uyum oranı 0,833). k = 2 ise PABAK = (2 · 0,833 − 1) / 1 = 0,667. k = 4 ise (4 · 0,833 − 1) / 3 = 0,778. Veri aynı, sayı farklı.
  Nadir bir etikette uyum oranı 0,85 ise: k = 2 → 0,70 (`sinirli`), k = 4 → 0,80.
- S7: bir okuyucunun üç tekrarı "var, var, yok" ise çoğunluk "var". "var, yok, belirsiz" ise eksik. "var, (boş), yok" da eksik.

**Sade:** Uyum sayılarının hesap ayrıntıları. Çoğu sonucu çok az etkiler. Biri (S8) önemli: nadir etiketlerde baktığımız PABAK sayısı, kod kitabına "belirsiz / uygulanmaz" seçeneklerinin yazılıp yazılmamasına göre, aynı veriyle değişebiliyor (ör. 0,70 ya da 0,80; bant değişebilir).
(a) hepsi bugünkü gibi · (a′) hepsi bugünkü gibi, yalnız S8'de bu kaymayı önleyen tanım · (b) madde madde · (c) şimdi karar verme.
