# Okuma 2 tur 6 — matematikçi (MA6): hizalama (H1–H3) + uyum betiği, ilk sürüm (2026-12-10, Mercek Oturum 27)

Bu kart bir öneridir, karar değildir. Betik DONDURULMADI (dondurma Seviye 3). Gerçek okuma verisi yoktur, betik gerçek veriye koşulmadı.
Betikler Kur'an verisini açmaz. Sınama yalnız sentetik veriyle yapıldı (v0.1.1'den beri: kod noktalarından kurulan, korpusta geçmeyen yapay dizgeler; bkz. §8). Q-26 / Q-27'den bağımsızdır.
**Güncel sürüm 0.1.1; denetim düzeltmesi §8'de. §1'deki SHA'lar v0.1'e aittir.**

## 1. Yazılanlar
| Dosya | SHA256 |
|---|---|
| `betikler/okuma2/uyum.py` (sürüm 0.1) | `9da636585c730e7780c7cf29c2f34f7c1073f1064534ccd12a2b2c623df88b5a` |
| `betikler/okuma2/uyum_sinama.py` | `44e897708a649d68ad8e8ea0326b968b306681a20dafd276380df447949540ef` |

Kütüphaneler: standart kütüphane + numpy (2.5.3; Python 3.13). Çıktı JSON'dur (`sort_keys`, zaman damgası yok). Çıktıda betik SHA'sı ve
bütün girdi SHA'ları yer alır. Çıkış kodları: 0 hesaplandı · 2 önkoşul ihlali (uyum hesaplanmaz) · 1 kullanım hatası. `PYTHONHASHSEED=0` olmadan betik çalışmaz.

## 2. Girdi sözleşmesi
Şema JSON'u (`okuma2/sema/okuma2.schema.json`) henüz yok. Betiğin başında beklenen alanlar ayrıntısıyla yazılı. Özet:
- **`--kayit`**: okuyucu JSONL'leri. Zorunlu alanlar: `okuyucu`, `birim_no`, `kodkitabi_surum`, `sema_surum`, `girdi_sha`. `tekrar_no` isteğe bağlı (md. 97a).
  Bir değer ya düz yazılır ya da `{"deger", "uretim"}` biçiminde. `uretim: kural` + `uygulanmaz` yapısal eksik sayılır (md. 103b (1)).
- **`--uc`**: `uc.jsonl` (taslak §3 Uç Kat 2). Alanlar: `isaret_token`, `kutup_a/b.lemma` (+ isteğe bağlı `kok`), `iliski`, `yon`, `isaret_turu`, `bulus`.
- **`--eslem`**: okuma bittikten sonra gizli eşlemeden türetilen `{birim_no: {kume, sure, sira}}` (taslak §1 K-2). Küme pilotta 10 ayetlik bloktur, tüm metinde sûredir (MA2 B).
- **`--alanlar`**: alan listesi (kod kitabı madde 12). Türler: `nominal` / `cok_etiketli` / `sirali` / `hizalama`. Ayrıca `deger_kumesi`, `pozitif`, `kapi`, `duzey` (birim / öğe).
- **`--muhur`**: dondurma kaydı. Her kod dosyasının SHA'sı burada olmalı ("iki kod donup hash'lenmeden uyum yok", taslak §4).
- **`--lemma-kok`**: H3 için. Anahtarlar `kok_envanteri.json`'dan NFC kopyalanır.

## 3. Uygulanan tanımlar ve kaynakları
- **NFC.** Bütün dizgeler (anahtarlar dahil) okunur okunmaz NFC'ye çevrilir, değişen dizge sayısı raporlanır. Kaynak: taslak §4 satır 134, §8 satır 299; DN3 C-7, DNy C-7.
- **Nominal.** Cohen κ, Krippendorff α nominal ve PABAK = (k·Po − 1)/(k − 1). İkili alanda pozitif ve negatif özgül uyum da verilir.
  Okuyucu sayısı ≥ 3 ise birincil ölçü α olur. İki okuyucuda birincil ölçünün seçim sırası: eksik veri varsa α (MA2 B; v0.1.1, S10), seyrekse PABAK (taslak §4 satır 127; S1), aksi κ.
- **Çok etiketli.** MASI-α, uzaklık 1 − MASI (taslak §4 satır 72, 127; MA2 B). **Sıralı.** Krippendorff α, sıralı metrik (taslak §4 satır 127).
- **Eksik değerler.** md. 103b uygulandı (taslak §4 satır 119–122). Üç kol raporlanır: `birincil` (iki "belirsiz" tek kategori), `ikincil_ayri`, `ikincil_bo_eksik`.
- **Kapı.** Koşullu alan yalnız iki okuyucunun da kapıyı açtığı birimlerde ölçülür; n raporlanır (MA2 A madde 6).
- **Güven aralığı.** Küme bootstrap, B = 10.000 (MA2 B). Hem yüzdelik hem BCa hesaplanır; BCa'nın ivme terimi kümeler üzerinden jackknife ile kestirilir.
  Birincil aralık pilotta BCa (taslak §4 satır 146; MQ31), tüm metinde yüzdeliktir (MA2 B).
  Tohum: `default_rng([*tohum, alan_sirasi])` (MA2 B biçimi), tohum `--tohum` argümanıyla açıkça verilir.
- **Bant.** n < 30 ise bant verilmez. Nokta ≥ 0,80 ve %95 alt sınır ≥ 0,67 ise `guvenilir`; nokta ≥ 0,67 ise `sinirli`; aksi `guvenilmez`. Kaynak: taslak §4 satır 134; md. 101b; MA2 B.
- **Önkoşullar** (taslak §4 satır 136; MA3 §1). Taslaktan gelenler:
  - aynı birimi okuyan bütün okuyucu ve tekrarlarda `kodkitabi_surum` ve `girdi_sha` aynı olmalı. Denetim birim başınadır, çünkü tüm metinde paketler farklı SHA taşır;
  - **hizalama betiği SHA'sı** mühürde (`{"ad": "uyum.py", "sha256": …}`) olmalı ve çalışan betiğin SHA'sıyla aynı olmalı (v0.1.1; v0.1'de eksikti, denetim Y2-2);
  - her kod dosyası mühürde olmalı (MA2 D);
  - `hakem_karar` dolu satır olmamalı (uyum hakemden önce; DN3 C-5);
  - önceden belirlenmiş birincil tekrar her okuyucuda bulunmalı (MQ31; v0.1.1).
  Taslaktan SIKI / ek şartlar (v0.1 seçimi, denetim Ö2-2):
  - `sema_surum` da birim başına aynı olmalı;
  - `kodkitabi_surum` bütün kayıtta tek olmalı;
  - öğe düzeyinde yinelenen anahtar olmamalı (v0.1.1; denetim Ö2-3).
- **Kararlılık** (md. 97a; MQ31; taslak §4 satır 138–142):
  - K = okuyucunun R tekrarı arası α (blok kümeli GA); birim düzeyinde tam eşleşme oranı da verilir;
  - birincil U, `--birincil-tekrar` ile önceden belirlenen tekrarlar arasında hesaplanır;
  - ikincil U çoğunluk kodları arasındadır ve `yukari_yanli` etiketi taşır;
  - Δ = K − U; K < 0,67 olan alan `kararsiz` bayrağı alır.
- **Uç hizalaması** (taslak §4 satır 132–134; MA3 §3; md. 101b):
  - H1: aynı `isaret_token` + aynı sırasız lemma çifti. H2: aynı pencere (aynı sûre, |Δsıra| ≤ 3; md. 102, MA4 §2) + aynı çift, farklı işaret. H3: kök çifti;
  - öncelik H1 > H2 > H3; her katta Macar eşlemesi yapılır (önce en çok eşleşme, sonra en küçük ayet uzaklığı);
  - birincil ölçü Uç-F1(H1) = 2·|H1| / (|A| + |B|). Birikimli F1 değerleri ve H1 eşleşmelerinde `iliski` / `yon` / `isaret_turu` koşullu κ ayrıca verilir.
- **Öğe hizalaması** (MA2 C): H1 aynı adres + aynı lemma; H2 aynı birim + aynı lemma; H3 aynı birim + aynı kök, farklı lemma.
- **Ek raporlar:** doldurma ve `belirsiz_*` oranı (taslak §6 eşik 1–2), hizalanamayan birimler (eşik 4).

## 4. Sınama
Komut: `cd /home/claude/claude_kuran_okuma && PYTHONHASHSEED=0 python3 betikler/okuma2/uyum_sinama.py` → **rc 0, 31/31 geçti** (~6 sn; sınamada B = 1000).
Sentetik veri: 1600 birim, 40 küme.

| Sınama | Sonuç |
|---|---|
| Krippendorff (2011) yayımlanmış örneği, 4 kodlayıcı, eksik veri | α nominal 0,7434 (yayımlanan 0,743); sıralı 0,8154 (yayımlanan 0,815) |
| Tam kurulmuş tablolar, bilinen κ = 0 / 0,5 / 0,8 / 1 | κ 0,0 / 0,5 / 0,8 / 1,0, fark < 1e-6. α analitik değere eşit (0,000312 / 0,500156 / 0,800063 / 1). PABAK tam. |
| Bantlar | κ = 0,8: GA(BCa) [0,780; 0,820] → güvenilir. κ = 0,5 → güvenilmez. κ = 0: GA 0'ı kapsar. κ = 1: GA [1; 1]. |
| Olasılıksal κ (B, A'yı q = 0,6 olasılıkla kopyalar) | κ̂ = 0,621, GA [0,593; 0,650] (q'yu kapsar) |
| Seyrek ikili alan (10 / 5 / 5 / 1580) | PABAK birincil seçildi. PABAK 0,9875, κ 0,6635, ppos 0,667, pneg tam. |
| MASI | tekil kümelerde MASI-α = nominal α; MASI değerleri 1, 1/3, 1/9, 0 |
| md. 103b kolları | n 1550 / 1550 / 1450; po 1,0 / 0,935 / 1,0 (beklenen) |
| Kapı | kapısı kapalı 300 birim çıktı (n = 1300) |
| Uç | \|A\| 66, \|B\| 68, H1 40, H2 12 (Macar tuzağı dahil), H3 8, pencere dışı eşleşmedi, hafıza H1 3 ayrı tabloda. Uç-F1(H1) = 80/134 = 0,597. Koşullu `iliski` po 36/40. |
| Öğe hizalaması | H1 30, H2 5, H3 3 (beklenen) |
| NFD | B tarafının bütün dizgeleri NFD yazıldı (dosya bayt olarak farklı; 12.637 dizge NFC'de değişti). Sonuç gövdesi NFC koşusuyla birebir aynı. |
| Determinizm | aynı tohumla iki koşu bayt-eşit. Başka tohumda nokta değerleri aynı, GA farklı. |
| Önkoşullar | kod kitabı sürümü farkı, mühürsüz dosya, dolu `hakem_karar` ve birimde okuyucular arası `girdi_sha` farkı → rc 2. İki paketli geçerli veri → rc 0. |
| Kararlılık | A'nın 3 tekrarı özdeş → K = 1. B'de t3'te 160 birim değişti → K = 0,911126; bağımsız analitik hesap 0,911126. Tam eşleşme 0,9; U = 0,800063; Δ_A = 1 − U; çoğunluk U = U. |

Kayıt için ("okurken fark edildi", betik geliştirilirken):
- İlk koşuda 30/30 geçti. Elle yaptığım denetimde hizalanamayan raporunun aynı birimi iki listede saydığını gördüm ve düzelttim.
- `girdi_sha` denetimi tüm kayıt düzeyindeydi; birim düzeyine çevirdim, çünkü tüm metinde birden çok paket olacak.
- Bu değişiklikten sonra eklenen sınama ilk koşuda kaldı (30/31). Neden sınama kurgusuydu: uç kayıtları da birimin paket SHA'sını taşımalıydı ve betik bunu doğru yakaladı. Kurgu düzeltildi, 31/31.
- Hepsi dondurmadan önce ve gerçek veri yokken yapıldı.

## 5. Uygulanmayanlar (v0.2 işleri; Seviye 1 araç işi, tanım taslakta var)
- `kip` için tokenlara izdüşürülmüş MASI-α ve söz sınırı F1 (±0, ±1) (MA3 §1);
- kenar Dice/F1 (`kavram_bag`; eşleşme tanımı taslak §4 satır 130);
- Kat 3 B-cubed F; `el_ek` Dice;
- uzunluk tabakası (MA3 §1);
- kural ↔ okuyucu taban κ (Q-27'ye bağlı, Q-27 karara bağlanmadan yazılmaz);
- tabakalı örneklemde ağırlıklı uyum (Q-8: ağırlık kuralı henüz yazılı değil).

## 6. Açık noktalar: taslakta yazılı olmayan v0.1 seçimleri (betikte "(v0.1 seçimi)" etiketli)
Kendim karar vermedim. Betik bir varsayılanla çalışıyor ama bu varsayılan ölçüm tanımıdır, dondurmadan önce kullanıcıya gitmelidir.
Önerim **Seviye 2**: S1, S2 ve S4 ayrı kart olarak, S3, S5–S9 ve S10 tek toplu paket olarak (S6 matematiksel zorunluluktur, pakete bilgi olarak girer; denetim).
- **S1 (kart). Seyrek alanda birincil ölçü ve yaygınlık tanımı.** Taslak §4 "seyrekte PABAK" diyor, MA2 B ise PABAK'ı "ek ölçü" sayıyordu.
  Çok kategorili alanda "seyrek"in ne demek olduğu da yazılı değil.
  (a) seyrekte PABAK birincil, κ yanında; seyrek = ikili alanda pozitif payı < 0,10 ya da > 0,90, çok kategoride en büyük pay > 0,90 (v0.1) ·
  (b) κ her zaman birincil, PABAK yalnız ek · (c) seyrek alanlarda bant yok, yalnız betimleme. Eğilim (a).
  Sade: Bir etiket çok nadir ya da çok yaygınsa κ yapay olarak düşük çıkar; o durumda hangi sayıya bakılacağı.
- **S2 (kart). Bant boşluğu.** Nokta ≥ 0,80 ama %95 alt sınır < 0,67 durumu tanımlı değil.
  (a) `sinirli` (v0.1) · (b) `guvenilmez` · (c) ayrı etiket `kestirim_genis`. Eğilim (a).
  Sade: Ortalama iyi ama belirsizlik çok büyükse etiketin ne olacağı.
- **S3. Birincil GA türü.** Alan uyumunda pilotta BCa, tüm metinde yüzdelik (v0.1); seçenek: her yerde BCa. Okuyucu-içi kararlılıkta (K) v0.1.1'den beri her evrede BCa, çünkü taslak §4 satır 141 bunu açıkça yazıyor ("blok kümeli BCa"). S3'ün yanıtı K'yi de kapsar: tüm metinde K'nin kümesi sûredir, blok değildir; "blok kümeli" ifadesinin tüm metindeki karşılığı da bu soruyla teyit edilmeli (denetim Ö2-1).
- **S4 (kart). Uç H2 / H3 eşleme kapsamı.**
  - Taslak "ayet içi Macar eşlemesi" diyor, ama H2 tanımı gereği ayetler arasıdır (aynı pencere). v0.1'de Macar eşlemesi sûre içinde, pencere koşuluyla yapılıyor.
  - H3'ün pencere koşulu yazılı değil; v0.1 H2 ile aynı pencereyi kullanıyor.
  - (a) v0.1 · (b) H3 yalnız aynı ayette · (c) H3 pencere koşulsuz, sûre içinde. Eğilim (a).
  - Sade: İki okuyucunun aynı karşıtlığı biraz farklı yerde ya da aynı kökün başka sözcüğüyle yazdığı durumda neyin "aynı uç" sayılacağı.
- **S5.** `bulus: hafiza` uçları uç uyumunda birincil tablodan çıkar, ayrı tabloda verilir. Bu, MA3 §1'in kenar kuralının uca uygulanmasıdır.
  Taslak §3 bunu uç grafı için söylüyor, uyum için söylemiyor.
- **S6.** Sıralı alanlarda (K3 `olcek`) eksik kodlar sıralı ölçekte yer alamaz, eksik veri sayılır. md. 103b'nin "tek kategori" kuralı burada uygulanamıyor.
- **S7.** Δ = K − U okuyucu başına ayrı verilir (MQ31 tek Δ diyor). 3 tekrarın hepsi farklıysa çoğunluk kodu eksik sayılır.
- **S8.** PABAK'taki k = kod kitabındaki değer kümesi ∪ gözlenen kategoriler (eksik kodları gözlenmişse dahil).
- **S9.** Uç bandı için n = |A| + |B| − |H1| (birleşik uç sayısı). Pencere blok sınırını aşan bir eşleşme bootstrap'ta A tarafının kümesine yazılır.
  Tohum akışları: ikincil kollar `[*tohum, alan, kol]`, kararlılık `[*tohum, alan, 100 + okuyucu]`, uç `[*tohum, 900 + j, tablo]`.
  Denetçi önerisi: ilk yarı (n ve küme ataması) Seviye 2; tohum akışları tekrarlanabilirlik ayrıntısıdır, dondurmadan önce sabitlenmesi yeter (Seviye 1).
- **S10 (toplu pakete; denetim Y2-1). İki okuyucuda eksik veri varken birincil ölçü.** (v0.1 seçimi: MA2 B'ye göre)
  - MA2 B tablosu "Cohen κ (2 okuyucu); Krippendorff α nominal (3 okuyucu ya da eksik veri)" diyor. v0.1 kodu bunu uygulamıyordu, iki okuyucuda her zaman κ seçiyordu; v0.1.1 yazılı tanıma uyduruldu.
  - Eksik veri: en az bir okuyucunun değer verdiği ama en az birinin eksik olduğu birim (kural `uygulanmaz`, kapı kapalı, `ikincil_bo_eksik` kolunda `belirsiz_okuyucu`, satırı olmayan okuyucu).
  - Seçim sırası: alan tanımı > eksik veri varsa α > seyrekse PABAK > κ. Çıktıda `secim_gerekcesi` ve `eksik_veri_birim` yazılı.
  - Seçenekler: (a) MA2 B aynen (v0.1.1) · (b) iki okuyucuda her zaman κ, α yanında · (c) eksik birim oranı bir eşiği (ör. %5) aşarsa α. Eğilim (a).
  - Not: kapı / satır asimetrisi yüzünden (bir okuyucu kapıyı açar, öteki kapatır; bir okuyucuda satır yok; tek taraflı kural `uygulanmaz`; `ikincil_bo_eksik` kolunda tek taraflı `belirsiz_okuyucu`) kapılı alanların çoğunda en az bir asimetrik eksik birim çıkacak; iki okuyucunun da boş bıraktığı birim sayılmaz. [Düzeltme, denetim `rapor_q48_q49_kart.md` B-3; eski ifade "md. 103b'den dolayı hemen her alanda yapısal eksik olacak" idi.] Bu yüzden (a) pratikte iki okuyuculu alanların çoğunda α'yı birincil yapar; seyrek alanda (ör. `tetik_gecerli`, taslakta açıkça PABAK) eksik veri varsa α PABAK'ın önüne geçer. S1 ile birlikte okunmalı.
  - Sade: Bir okuyucunun boş bıraktığı birimler varken hangi uyum sayısına bakılacağı.
  - **Karar: md. 133** (kullanıcı: "(c) Boş birim ölçüyü değiştirmez"); `uyum.py` v0.2'de işlendi. S8 → md. 134 (a′).

## 7. Sonraki adım önerisi
- Denetçi bağımsız denetimi: betik + sınama (Seviye 1 işi; kayıt ve SHA).
- S1–S9 kullanıcıya gittikten sonra v0.2 yazılır: seçilen tanımlar ve §5'teki eksik ölçüler eklenir.
- Dondurma, kod kitabı ve şema JSON'u ile birlikte yapılır (Seviye 3).
- Gerçek veriye ilk koşu ancak iki pilot kaydı donup mühürlendikten sonra yapılır.

## 8. v0.1.1 düzeltmesi (2026-12-10; denetim `notlar/denetim_okuma_sonu/rapor_oturum27_tur6.md` §2, hüküm KALIR)
| Dosya | SHA256 (v0.1.1) |
|---|---|
| `betikler/okuma2/uyum.py` (SURUM 0.1.1) | `a1887112f1fa0cae1a5d41c3ac36a40e2987c4672b009d26c9251fcc58ffcdaa` |
| `betikler/okuma2/uyum_sinama.py` | `2c2989ab83308366e9a8d08f90a9ed56436ff79e811963e5496ffe0d799eaa63` |

Yapılanlar:
- **Y2-1:** iki okuyucuda eksik veri varsa birincil ölçü α oldu (MA2 B yazılı tanımı). Seçim kullanıcı teyidine bırakıldı: §6 S10, "(v0.1 seçimi: MA2 B'ye göre)".
  Çıktıda `secim_gerekcesi` ve `eksik_veri_birim` var.
- **Y2-2:** mühürde `uyum.py` satırı zorunlu oldu. SHA çalışan betikle uyuşmazsa ya da satır yoksa betik rc 2 verir ve uyum hesaplanmaz. §3'teki önkoşul listesi buna göre düzeltildi.
- **Y2-3:** sınamadaki gerçek lemma ve kök dizgeleri kaldırıldı. Yerlerine çalışma anında kod noktalarından kurulan 20 yapay üç harfli dizge geldi; kaynakta hiç Arapça literal yok.
  - Bir kerelik salt okur denetimde 20 dizgenin hiçbiri `veri/morph.txt`'in ROOT / LEM kümelerinde harekesiz olarak bulunmadı. Bu denetim scratchpad'de yapıldı; sınama betiği `veri/` açmaz.
  - Belge cümlesi "yapay, korpusta geçmeyen" olarak düzeltildi. Kök değerleri de yapaydır; gerçek kök anahtarı yoktur.
- **Öneriler:**
  - Ö2-3: öğe düzeyinde yinelenen anahtar artık rc 2 veriyor.
  - Ö2-4: `--birincil-tekrar` bir okuyucuda (kayıt ya da uç) yoksa rc 2 (önceden sessizce ilk tekrara düşüyordu).
  - Ö2-5: iki betikte de `sys.dont_write_bytecode = True`. v0.1 koşularından kalan `betikler/okuma2/__pycache__` silindi; yeni koşu oluşturmuyor.
  - Ö2-1: K'nin GA'sı her evrede BCa oldu (taslak §4 sat. 141); S3'e not eklendi.
  - Ö2-2: taslaktan sıkı önkoşullar §3'te etiketlendi.
- **Yeni sınamalar:**
  - MA2 B α seçimi: kapı alanında 300 eksik birim, `ikincil_bo_eksik` kolunda 100 eksik birim → α; eksiksiz alanda κ;
  - mühürde yanlış betik SHA'sı → rc 2, tek ihlal;
  - yinelenen öğe anahtarı → rc 2;
  - birincil tekrar eksik → rc 2;
  - "mühürsüz dosya" sınaması artık ihlal gerekçesini de denetliyor.

Sınama: `cd /home/claude/claude_kuran_okuma && PYTHONHASHSEED=0 python3 betikler/okuma2/uyum_sinama.py` → **rc 0, 35/35 geçti**.
Sayısal sonuçlar §4 ile aynı (κ / α / PABAK / Uç-F1 / K değerleri değişmedi). Yalnız NFD sınamasında NFC'de değişen dizge sayısı 12.796 oldu (yapay dizgeler farklı).

Anahtar denetimi:
- Komut: `cd betikler && PYTHONHASHSEED=0 python3 -B anahtar_denetim.py > <scratchpad>/anahtar_yeni.txt`. Betik stdout'a yazar; taban dosyasının üzerine yazılmadı.
- `diff <(tail -n +3 ciktilar/anahtar_denetim_raporu_tohum0.txt) <(tail -n +3 anahtar_yeni.txt)` → **0 satır** (rc 0).
- BOZUK 258, tabanla aynı; `okuma2` yolu raporda hiç geçmiyor.
- İkinci satırdaki "taranan" sayısı 83.718 (taban 83.696). Bu satır karşılaştırma dışında; fark bu oturumda başka uzmanların eklediği dosyalardan geliyor, iki betikte Arapça literal yok.
- `git status --short` (koşudan sonra): yalnız takip edilmeyen `betikler/okuma2/`, `ciktilar/okuma2/`, `notlar/denetim_okuma_sonu/rapor_oturum27_tur6.md`, `notlar/ekip_masasi/okuma2_tur6/`. Takip edilen hiçbir dosya değişmedi.

Seviye (denetçinin önerisiyle aynı):
- Yeniden denetimden sonra betik + sınama + kartın **taslak (donmamış)** olarak kaydı Seviye 1.
- S1–S8 ve S10 Seviye 2.
- Dondurma Seviye 3.
