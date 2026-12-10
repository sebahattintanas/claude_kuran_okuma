# Denetim — Mercek Oturum 27, Okuma 2 tur 6 (2026-12-10)

Denetçi bağımsız denetimi. Kapsam: taslak `notlar/ONKAYIT_okuma2_sema_taslak.md` §8 / §11. Hiçbiri dondurulmadı, gerçek okuma verisi yok.
Denetlenen durum: HEAD 4b7c37f9 + izlenmeyen `betikler/okuma2/`, `ciktilar/okuma2/`, `notlar/ekip_masasi/okuma2_tur6/`.
Denetçi `veri/` ve `tablolar/` dosyalarına dokunmadı. Commit atmadı. Geçici dosyalar oturumun scratchpad dizininde.

| İş | Karar | Engelleyici |
|---|---|---|
| 1. Taban–morph kelime hizası (metin tarihçi) | **GEÇER** | yok |
| 2. Uyum + hizalama v0.1 (matematikçi) | **KALIR** | Y2-1, Y2-2, Y2-3 |
| 3. Kozmolog yanıt kartı (KZ6) | **GEÇER** (seviye notuyla) | yok |

## Ortak otomatik denetimler
- `cd tablolar && python ../betikler/turkce_denetim.py` → `TOPLAM karşılıksız kök anması: 0`, tabloda olmayan kök 0 (6236 ayet). rc 0.
  Not: betik yalnız kök tablolarını tarar; yeni `.md` kartları bu betiğin kapsamında değil.
- `cd betikler && PYTHONHASHSEED=0 python anahtar_denetim.py` → taban `ciktilar/anahtar_denetim_raporu_tohum0.txt` ile **diff ≠ 0**:
  `taranan 83749 BOZUK 274` (taban 83696 / 258). Fark tümüyle yeni `betikler/okuma2/uyum_sinama.py` (16 kayıt, sat. 18, 131, 149, 170–177). Bkz. Y2-3.
  `taban_morph_hiza.py` ve `uyum.py` fark üretmiyor.
- `python3 betikler/boyut_denetim.py` → rc 0. Yeni dosyalar 4–44 KB.
- `.gitignore` `__pycache__/` içeriyor; `betikler/okuma2/__pycache__/` (birisi `uyum_sinama.py`'yi `-B` olmadan koşmuş) izlenmiyor.

## 1. Taban–morph kelime hizası — GEÇER
Dosyalar: `betikler/okuma2/taban_morph_hiza.py`, `ciktilar/okuma2/taban_morph_hiza.json`, `notlar/ekip_masasi/okuma2_tur6/metin_tarihci.md`.

**Tanım.** DB3 §4.10 (`okuma2_tur3/dilbilimci.md` sat. 45: "taban kelime bölümü ile morph kelime bölümünün ayet başına eşitliği") ve taslak §8 sat. 298
("sapma listesi 0 ya da kayıtlı") ile uyumlu. Kartta ayrıntı (harfsiz token = md. 71d kuralı, NFC, dabt / rasm ayrımı) betik başında aynen yazılı; ölçüt genişletilmemiş.

**Koşturulan komutlar ve çıktılar**
```
sha256sum veri/morph.txt veri/kuran_veri.json tablolar/metin_duzeltme.json betikler/okuma2/*.py ciktilar/okuma2/taban_morph_hiza.json
  742bfac5…645f morph · 64f9f07d…1853 kuran_veri · 600b4860…98bc metin_duzeltme · f5cce614…c794 betik · 38e8b207…9846 çıktı   (kartla birebir)
PYTHONHASHSEED=0 python3 -B betikler/okuma2/taban_morph_hiza.py --cikti <tmp>/k1.json    (iki kez; bir kez PYTHONHASHSEED=7; bir kez cwd=/)
  [ana]   ayet 6236 · sapma 3 {'icerik': 2, 'sayi': 1} · kelime eşit 70780 dabt 6644 rasm 2 · GEÇER
  [disli] ayet 6236 · sapma 1 {'sayi': 1} · kelime eşit 70782 dabt 6644 rasm None · GEÇER
  cmp k1 k2 k3 k4 kayıtlı → dördü de bayt-eşit (sha 38e8b207…9846)
git status --short veri tablolar → boş; morph.txt SHA koşu sonrası aynı
```
- `veri/`'ye yazma yok: betik yalnız `--cikti` yoluna yazar; `metin_taban.py` salt okur; `aile3_taban.py` yazan dalları `if __name__ == "__main__"` altında, `exec_module` ile tetiklenmiyor.
- **Bağımsız sorgu** (kendi betiğim; `rasm2_token` yerine Unicode `Lo` harf ölçütü, kendi morph ayrıştırmam):
  ana ve dişli kolda tek sayı sapması `(37:130) 4 / 3`; toplam token 77.430 / morph 77.429 (AILE3 raporuyla aynı);
  birebir eşit olmayan kelime ana 6.646 (= 6.644 dabt + 2 rasm), dişli 6.644. Rastgele 5 ayet (tohum 0: 26:224, 109:3, 30:37, 3:39, 17:93) + 12:39 + 1:1 sayıları eşit.
  37:130 morph k'leri: `سَلَٰمٌ · عَلَىٰٓ · إِلْ يَاسِينَ` (3. kelimede boşluk) — kart doğru.
- Morph'ta NFC olmayan segment sayısı 24.858 — kartla aynı.
- Dabt farkı kod noktaları: tabanda fazla U+06E2 1935, U+06ED 4708, U+FEFF 1; morph'ta fazla yok — çıktı JSON'uyla aynı.

**Öneriler (engelleyici değil)**
- Ö1-1 `taban_morph_hiza.py` sat. 132–139: `SINIF` ayet anahtarlı (`"12:39"`). Taban ileride değişirse aynı ayette yeni, farklı bir sapma da otomatik "taban"
  sınıfı alır ve `GEÇER` görünür. Anahtar `(adres, tur, taban, morph)` dörtlüsü olmalı; beklenmeyen değer `siniflanmadi` kalmalı.
- Ö1-2 Çıktı JSON'unda 37:130 açıklamasındaki kıraat bilgisi (Nâfi', İbn Âmir, Ya'kûb) kartta "bellekten, doğrulanmadı" etiketli, JSON'da etiketsiz. Aynı etiket JSON metnine eklenmeli.
- Ö1-3 Sıfır sayaçlar JSON'a yazılmıyor (dişli kolda `kelime_rasm_farki` anahtarı yok, ekranda `rasm None`). Açık `0` yazılmalı.
- Ö1-4 Kart §6-3 (12:39:1:2 morph `NOM`, ikil etiketi yok) "okurken fark edildi" etiketiyle doğru kaydedilmiş; dilbilimciye ayrı iş olarak gitmeli, bu denetimin konusu değil.

**Seviye önerisi:** depoya kayıt (betik + çıktı + kart) **Seviye 1** (salt okur denetim betiği + kayıt). Kart §6-1 (`<birim_no>:k` morph k'sine mi dayanacak)
bir şema tanımıdır → **Seviye 2** (37:130 istisnasıyla birlikte toplu pakete).

## 2. Uyum + hizalama v0.1 — KALIR
Dosyalar: `betikler/okuma2/uyum.py` (SHA 9da63658…8b5a), `betikler/okuma2/uyum_sinama.py` (SHA 44e89770…40ef) — kartla aynı. Kart `okuma2_tur6/matematikci.md`.

**Koşturulan komutlar ve çıktılar**
```
PYTHONHASHSEED=0 python3 -B betikler/okuma2/uyum_sinama.py   → rc 0, "31/31 sınama geçti" (~7 sn); ikinci koşu çıktısı diff = 0
env -u PYTHONHASHSEED python3 -B betikler/okuma2/uyum.py …   → "PYTHONHASHSEED=0 ile çalıştırın." rc 1
grep "veri/|morph|kuran|tablolar" uyum*.py                   → yalnız belge satırları; Kur'an verisi açılmıyor, depoya yazılmıyor (tempfile)
```
**Formüllerin kod okuması** — doğru bulundu:
- Cohen κ `(po − pe)/(1 − pe)`, pe satır × sütun marjinali (sat. 267–270); PABAK `(k·po − 1)/(k − 1)` (sat. 261); ppos `2a/(2a+b+c)`, pneg aynı formül öbür hücreyle.
- Krippendorff α: birim başı çakışma `(cnt cntᵀ − diag cnt)/(m − 1)`, `α = 1 − Do/De`, `De = Σ n_c n_k δ /(n − 1)` (sat. 204–249) — standart tanım.
  Sıralı δ = (Σ_{g=c..k} n_g − (n_c + n_k)/2)²; her bootstrap replikasında replikanın marjinallerinden yeniden kuruluyor (doğru).
- MASI = Jaccard · M (1, 2/3, 1/3, 0); BCa: z0 eşitlik yarım, ivme jackknife `Σd³ / (6 (Σd²)^1.5)`, sınır `Φ(z0 + (z0+zq)/(1 − a(z0+zq)))` — standart.
- Bant: n < 30 → yok; ≥ 0,80 ve alt ≥ 0,67 → güvenilir; ≥ 0,67 → sınırlı; aksi güvenilmez (MA2 B sat. 31 ile aynı; S2 boşluğu doğru tespit).

**Elle hesap (bağımsız, kesirli aritmetik, `uyum.py` kullanmadan)**
- Krippendorff (2011) 4 kodlayıcı × 12 birim: α nominal **0,743421**, sıralı **0,815388** — yayımlanmış 0,743 / 0,815 ve betikle aynı.
- 2×2 seyrek tablo (10 / 5 / 5 / 1580): κ 0,663512 · PABAK 0,9875 · ppos 0,666667 — sınamayla aynı.
- Kendi küçük verim (2 okuyucu, 40 birim, 4 birimde A eksik, `belirsiz_metin`/`belirsiz_okuyucu` çifti): `uyum.py` κ 0,666667, α 0,671296, n 36;
  elle κ 0,666667, α 0,671296. Birincil kolda iki "belirsiz" tek kategori (md. 103b) — doğru.

**Engelleyici bulgular**
- **Y2-1 Gizli karar: eksik veride κ / α seçimi.** MA2 B tablosu (`okuma2_tur2/matematikci.md` sat. 24): "Cohen κ (2 okuyucu); Krippendorff α nominal (3 okuyucu **ya da eksik veri**)".
  Betik belgesi de (`uyum.py` sat. 37) "α nominal (≥ 3 okuyucu ya da eksik veri)" diyor. Kod ise (sat. 527–531) 2 okuyucuda eksik veri olsa da birincil ölçüyü κ seçiyor;
  benim küçük verimde 4 eksik birime rağmen `birincil.olcu = kappa` çıktı. md. 103b gereği hemen her alanda yapısal eksik olacağından bu ayrım pratikte birincil ölçüyü belirler.
  Seçim ne "(v0.1 seçimi)" etiketli ne de kart §6'daki S1–S9'da. Düzeltme: ya MA2 B'ye uygulanır (eksik varsa α birincil) ya da S listesine S10 olarak eklenir ve belge satırı koda uydurulur.
- **Y2-2 Önkoşul eksik, kart tam diyor.** Taslak §4 sat. 136 ve MA3 §1 (`okuma2_tur3/matematikci.md` sat. 9): uyum yalnız `kodkitabi_surum`, **hizalama betiği SHA'sı**
  ve girdi SHA'sı aynıysa. Betik (sat. 707–736) kod kitabı / şema sürümü / `girdi_sha` / mühür / hakem denetliyor; hizalama betiği SHA'sını hiçbir şeyle karşılaştırmıyor
  (yalnız çıktıya yazıyor, sat. 699). Kart §3 önkoşulları bu kaynaklarla tam uygulanmış gibi listeliyor; §5 "uygulanmayanlar"da da yok.
  Düzeltme: mühürde `uyum.py` SHA'sı zorunlu olsun ve çalışan betiğin SHA'sıyla karşılaştırılsın (uymazsa rc 2), ya da madde açıkça "uygulanmadı / tek koşuda kendiliğinden sağlanır" diye yazılsın.
- **Y2-3 `anahtar_denetim` tabanı bozuluyor ve "anlamsız dizge" iddiası yanlış.** `uyum_sinama.py` 16 yeni BOZUK üretiyor (yukarıda). Ayrıca belge (sat. 4) ve kart §0
  "anlamsız Arapça harfli dizgeler" diyor; oysa dizgeler gerçek Kur'an lemma / kökleri ve gerçek karşıtlık çiftleri: `KAT` = أمر، إله، آية، سؤال (sat. 18);
  `L` = نور/ظلمة، أعمى/بصير، حياة/موت، سماء/أرض (sat. 131); أحيا/أمات + kök حيي/موت (sat. 148–149); صبر، إيمان، مؤمن + kök أمن (sat. 166–177).
  Kök anahtarları elle yazılmış (CLAUDE.md: kök anahtarları `kok_envanteri.json`'dan NFC kopyalanır). Sentetik sınamada gerçek karşıtlık çiftleri ölçümü etkilemez,
  ama kayıttaki iddia kanıtla eşleşmiyor ve tabanla diff 0 şartı çiğneniyor. Düzeltme: korpusta bulunmayan yapay hemzeli dizgeler (ör. ؤبج، ئدز) kullanılsın;
  `anahtar_denetim` diff 0'a dönsün; belge cümlesi buna göre kalsın.

**Öneriler**
- Ö2-1 Kararlılık K'nin GA'sı `evre=tum`'da yüzdelik oluyor (sat. 865); taslak §4 sat. 141 "3 tekrar arası α, blok kümeli BCa" diyor. S3 sorusunda K'nin de kapsandığı açıkça yazılmalı.
- Ö2-2 `kodkitabi_surum bütün kayıtta tek` ve `sema_surum` eşitliği taslaktan sıkı / ek şartlar; kartta listeli ama "(v0.1 seçimi)" etiketi yok. Etiketlenmeli.
- Ö2-3 Öğe düzeyinde aynı birimde aynı `anahtar`lı iki öğe varsa sonuncusu sessizce ezer (sat. 434, 452). Yinelenen anahtar sayılıp raporlanmalı.
- Ö2-4 `--birincil-tekrar` bir okuyucuda yoksa ilk tekrara sessizce düşüyor (sat. 748, 797). Önceden belirlenmiş tekrar şartı (MQ31) için bu önkoşul ihlali olmalı ya da çıktıda bayraklanmalı.
- Ö2-5 Kart §4 komutunda `-B` yok; `sys.dont_write_bytecode = True` eklenmeli (taban_morph_hiza.py'deki gibi).

**S1–S9 değerlendirmesi** (betik bunları gizlice karara bağlıyor mu?)
- S1–S9'un hepsi betikte "(v0.1 seçimi)" etiketli ya da kartta açık; gizli bağlama yok — **Y2-1 hariç** (listede olmayan tek ölçüm seçimi).
- Gerçekten kullanıcı kararı (Seviye 2) gerektirenler: S1, S2, S3, S4, S5, S7, S8 — birincil ölçüyü, bandı ya da sayılan kümeyi değiştiriyor. Y2-1 de bu gruba girer.
- S6 matematiksel zorunluluk (eksik kod sıralı ölçekte yer alamaz); alternatif yalnız "alanı sıralı ölçmemek". Bilgi olarak pakete girebilir.
- S9'un ikinci yarısı (tohum akışları) ölçüm tanımı değil, tekrarlanabilirlik ayrıntısı; dondurmadan önce sabitlenmesi yeter → Seviye 1. İlk yarısı (uç bandında n ve küme ataması) Seviye 2.

**Seviye önerisi:** Y2-1..3 düzeltilip yeniden denetlendikten sonra betik + sınama + kartın **taslak (donmamış) olarak** depoya kaydı **Seviye 1**.
S1–S8 (+ Y2-1 seçimi) **Seviye 2** (kart önerisi: S1, S2, S4 ayrı kart; geri kalanı toplu paket — uygun). Dondurma Seviye 3.

## 3. Kozmolog yanıt kartı — GEÇER
Dosya: `notlar/ekip_masasi/okuma2_tur6/kozmolog.md`.

**Doğrulananlar**
- KR4 (`okuma2_tur4/kriptolog.md` sat. 9) gerçekten `yontem_sinif: dış araç` yazıyor; md. 95 / taslak §2 sat. 39–45 `yontem_sinif`'i T / E / K sütunu yaptı;
  DN3 C-8 alanının adı `kuram_kaynagi` {`metin_ici`, `dis_arac`} (taslak §0 sat. 11; §11 kayıt 7). Kartın ad düzeltmesi doğru.
- Değiştirilecek cümle taslak sat. 101–102'de kartta alıntılandığı gibi duruyor; §11 madde 8 = "Kozmolog yanıtı — KR4 …" (sat. 402). DNy (6)-11 eski numarayla §11-5 diyor; içerik aynı.
- 13:2 alıntısının iki parçası ana kol metninde NFC ile birebir geçiyor.
- KZ2 SHA: `okuma2_tur2/kozmolog.md` = `0b568c85…1ebf` (md. 126b ile aynı; dosya değişmemiş). Q-26 paket SHA 961f1e45… KARARLAR sat. 2004 ile aynı.
- "hiçbiri uç grafına girmez" yeni bir kural değil: taslak §0 sat. 10–11 dış kuramın grafa girmediğini zaten söylüyor.

**Şema alanı / değer kümesi değişiyor mu?** Okuma 2'nin bugünkü alanları ve değer kümeleri **değişmiyor** (K1–K4, `tetik_gecerli`, `kacirilan`, `uc_id[]` aynı).
Ama cümle, ön-kayıt taslağında gelecekteki bir alanın tanım biçimini yeniden yazıyor: KR4 "konum sınıfı = K2 alt değeri" diyordu; kart bunu "zaman kutbu K2 alt değeri,
mekân kutbu ayrı alan" diye ikiye ayırıyor. Bu bir tanım içeriğidir (ön-kayıt tanımı) ve kart da bu okumayı açıkça olası sayıyor (§4 son madde).

**Öneriler**
- Ö3-1 Seviye bölünsün: (i) alan adının açık yazılması (`dis_arac` → `kuram_kaynagi: dis_arac`) ve §11-8'in "kapandı (KZ6)" işareti → **Seviye 1** (md. 95'e uygun, diff ile doğrulanan belge düzeltmesi);
  (ii) zaman / mekân ayrımı → **Seviye 2**, toplu pakette tek satır, kartın (a)/(b)/(c) seçenekleriyle. Seviyeden emin olunamayan iş üst seviyeye çıkar (CLAUDE.md).
- Ö3-2 Uygulandığında diff'te yalnız taslak sat. 101–102 cümlesi ve §11-8 satırı değişmeli; denetçi bunu diff ile doğrular.

## Bellek / tekrarlanabilirlik notları (denetçi alanı)
- `taban_morph_hiza.py` cwd'den bağımsız (cwd=/ ile bayt-eşit). `uyum_sinama.py` iki koşuda aynı çıktı.
- `anahtar_denetim` tabanına yeni betik dizinleri eklendikçe diff kaçınılmaz büyüyecek; yeni sentetik betiklerde Arapça dizge politikası (yapay dizge ya da NFC kopya) bir kez yazılmalı.

## Ek: v0.1.1 yeniden denetimi (yalnız iş 2) — GEÇER
Dosyalar: `uyum.py` SHA `a1887112…cdaa` (SURUM 0.1.1), `uyum_sinama.py` SHA `2c2989ab…aa63` — kart §8 ile aynı.

**Koşturulan komutlar ve çıktılar**
```
PYTHONHASHSEED=0 python3 -B betikler/okuma2/uyum_sinama.py   → rc 0, "35/35 sınama geçti"; ikinci koşu çıktısı diff = 0
cd betikler && PYTHONHASHSEED=0 python anahtar_denetim.py > <scratch>/an2.txt  (taban dosyasına yazılmadı)
diff <scratch>/an2.txt ../ciktilar/anahtar_denetim_raporu_tohum0.txt
  2c2  < taranan anahtar/sabit: 83718   BOZUK: 258   > taranan anahtar/sabit: 83696   BOZUK: 258
  → yalnız 2. satır (taranan sayısı) farklı; BOZUK 258 = taban; geri kalan diff 0.
git status --short → yalnız izlenmeyen yeni dosyalar; betikler/okuma2/__pycache__ artık oluşmuyor.
```

**Y2-1 kapandı.** `uyum.py` sat. 474–479 `eksik_birim` (en az bir okuyucuda dolu, en az birinde eksik birim sayısı), sat. 546–548: iki okuyucuda eksik varsa
`olcu = alfa`, `secim_gerekcesi` "eksik veri var (MA2 B; v0.1 seçimi, S10)". Kart §6 S10 olarak (a)/(b)/(c) ile kullanıcı teyidine bırakılmış.
Kendi küçük verimle (4 eksik birim) yeniden koştum: `olcu: alfa`, nokta 0,671296 (elle hesapla aynı), `eksik_veri_birim: 4`.
Bu örnekte bant `guvenilmez` (κ 0,6667) → `sinirli` (α 0,6713) oldu; S10'un sonucu değiştirebildiğinin somut örneği, pakette "Sade:" satırına konabilir.

**Y2-2 kapandı.** Sat. 749–750: mühürde çalışan `uyum.py` SHA'sı yoksa önkoşul ihlali. Eski mühürle (uyum.py SHA'sız) koşu → rc 2,
"hizalama betiği (uyum.py) SHA'sı mühürde yok ya da çalışan betikle uyuşmuyor"; SHA eklenince rc 0. Sınamada ayrı test var (uyuşmayan SHA → rc 2).

**Y2-3 kapandı.** `uyum_sinama.py`'de Arapça literal yok (U+0600–06FF taraması: `uyum.py` ve `uyum_sinama.py`'de 0 satır).
20 yapay dizge `chr()` ile kuruluyor (sat. 21–32). anahtar_denetim bunları göremeyeceği için bağımsız denetledim: 20 dizgenin hiçbiri morph'taki
lemma (harekesiz, NFC), kök ya da harekesiz yüzey kümesinde yok (kesişim üçünde de boş).

**Ö2-1..5:** Ö2-1 (K her evrede BCa; S3 metninde K kapsamı yazılı), Ö2-2 (sat. 63 "(v0.1 seçimi)" etiketi), Ö2-3 (yinelenen öğe anahtarı → rc 2, sat. 751–760),
Ö2-4 (birincil tekrar yoksa rc 2, sat. 762–767), Ö2-5 (`sys.dont_write_bytecode`, sat. 76) — kodda ve sınamada görüldü.

**Yeni öneriler (engelleyici değil)**
- Ö2-6 Yapay dizgeler `chr()` ile kurulduğu için `anahtar_denetim` artık bunları kapsamıyor; diff 0 kısmen yapısal. Korpusta geçmediği yukarıda ayrıca doğrulandı;
  sınamaya "Y, morph lemma / kök kümesinde yok" savı eklenirse bu kanıt kalıcı olur (ancak o zaman sınama `veri/` açar; o yüzden ayrı salt okur denetim betiği daha uygun).
- Ö2-7 Tek bir eksik birim bile birincil ölçüyü α'ya çeviriyor (eşiksiz). Bu S10 (c) seçeneğinin konusu; kartta doğru yazılı.

**Seviye:** betik + sınama + kartın taslak (donmamış) olarak depoya kaydı **Seviye 1** (denetçi GEÇER). S1–S5, S7, S8, S10 **Seviye 2**; dondurma Seviye 3.
