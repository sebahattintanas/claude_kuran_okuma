# Denetim raporu — Okuma 2 Evre 0 (md. 83 uygulaması · üretici betikler · i'râb taraması)

Denetçi, 2026-12-07. Depo HEAD 720249d (main); denetlenen dosyalar izlenmiyor (`git status`). Düzeltme ve commit yapılmadı.
Bağımsız betikler depo dışında: `/tmp/den0/` (a1–a4, b1–b2, c1–c3). Tohumlu koşular `PYTHONHASHSEED=0 python3 -B`.

| İş | Hüküm |
|---|---|
| **A. md. 83 / 83a / 83b uygulaması** (metin tarihçi) | **GEÇER** |
| **B. Üretici betikler** (korpus dilbilimci) | **KALIR** (K1: rapor ve `md83_etki.py` diş kolunu kanonik metinden farklı bir biçimle hesaplıyor; C1: körlük beyanı eksik) |
| **C. İ'râb taraması** (dilbilimci) | **KALIR** (K2: belgede yanlış sayı "0'i جَهَنَّم", doğrusu 16) |
| D. `turkce_denetim.py` | 0 karşılıksız kök (6236 ayet) |

Bulgu dereceleri: **K** = kayda yanlış bilgi giriyor, commit öncesi düzeltilmeli · **C** = düzeltilmeli, sonucu değiştirmiyor · **N** = not.

---

## A. md. 83 uygulaması — GEÇER

### Doğrulananlar (ölçüm)
- `metin_taban.py --denetim`: **18 / 18 EVET**, çıkış kodu 0 (cwd `/tmp`'den koşuldu, cwd bağımlılığı yok).
- **Kural 1'i bağımsız yeniden uyguladım** (`a1.py`). Bu betik metin_taban'ın `kural1()` işlevini kullanmıyor, besmeleyi harf iskeletiyle tanıyor.
  Sûre 2–114'te (9 hariç) 112 ilk ayetin hepsinde ilk 4 token besmele. Yüzey biçimi yalnız 95:1 ve 97:1'de farklı:
  `U+0628 U+0651 U+0650 …` (بِّسْمِ). Kural ilk ayetlerin **50**'sini değiştiriyor; bu 50 metin `metin_duzeltme.json`'daki K1 kayıtlarıyla
  **birebir aynı** (fark kümesi boş). 50 ayetin hepsinde eski `ar_saf`, yeni metnin **alt dizisi**: düzeltme yalnız ekleme yapıyor.
  Geri gelen kod noktaları md. 83'ün tarifiyle uyumlu: harf+۟ / ۠ çiftleri, U+06D6–06ED işaretleri ve 2 yerde U+0640 U+0654 (8:1, 76:1).
- İlk ayetler dışında `ar` = `ar_saf` (0 fark). 1:1 ve 9:1'de de `ar` = `ar_saf`. Düzeltilmiş ana metin, ilk ayetler ile 12:39 / 12:41 dışında `ar_saf`'la aynı.
- Kategori Lo harf dizisi (tatvîl hariç) **13** ilk ayette değişiyor: 4, 5, 6, 8, 22, 35, 47, 49, 60, 63, 65, 72, 98. Bu ayetlere toplam **25** harf ekleniyor.
  Rasm-2'si değişen ayetler: bu 13 ayet ile 12:39 ve 12:41, toplam 15. JSON'daki `rasm2_degisir` bayrağı da tam bu 15 kayıtta.
- **Tanzil 1.1** (`/home/claude/dis_kaynak/tanzil/quran-uthmani.txt`, SHA 7f30c647…a7f326, 6236 ayet): ana metin ile Tanzil'in rasm-2 token
  dizisi yalnız **2:181, 8:6 ve 13:37**'de farklı (بعدما; md. 83b, değişmez). Ham `ar_saf`'ta bu fark 18 ayetti: 13 ilk ayet, 12:39/41 ve bu 3 yer.
- Akış SHA'larını, kendi kurduğum metin ve donmuş `aile3_taban` işlevleriyle yeniden ürettim:
  ana rasm-2 **abd31f92**…, ana iskelet **32e89655**…, dişli rasm-2 7b7ac07a…, dişli iskelet 7cdfcfd4…, ham rasm-2 **3821491d**…,
  ham iskelet **9bc5c619**… (ham kol md. 79a ile aynı). Birleşik metin SHA'ları: ana 99c44a8e…, dişli 4e94bccf…, ar_saf ham 83133e06…,
  ar 873765d9…. Hepsi `aile3_parmak_2.json` ve `taban_kunyesi.json` ile eşit.
- Değişmeyen dosyalar: `veri/kuran_veri.json` 64f9f07d…, `veri/morph.txt` 742bfac5…, `tablolar/aile3_parmak.json` **61097225**…,
  `aile3_donusum.json` 2853580d…, `betikler/aile3_taban.py` 1ab258a5…. `git diff HEAD -- veri/ tablolar/morph_duzeltme.json` boş.
- K2 kayıtlarında yalnız 1. token değişiyor, dişli kol eski `ar_saf`'la aynı. Ana kol ile dişli kol yalnız 12:39 ve 12:41'de ayrışıyor.

### Bulgular
- **C-A1 (tatvîl kodlaması: kullanıcı kararı gerekiyor, yorum).** `metin_duzeltme.json` 12:39 / 12:41'de
  `yeni_token_kod` = `064A 064E 0640 0670 0635 064E 0640 0670 …` (Tanzil 1.1 harfiyen). Tam sayım: `ar_saf`'ta **U+0640 U+0670 dizisi 0 kez** geçiyor.
  `ar_saf`'taki 493 U+0640'ın hepsi U+0654'ten önce. Tanzil 1.1'de aynı dizi 6036 kez var. `ar_saf`'taki öteki صاحب ve أصحاب yerlerinin hepsi tatvîlsiz
  (ör. 6:101 صَٰحِبَةٌ, 18:34 لِصَٰحِبِهِۦ, 70:12, 72:3, 80:36). Düzeltme bu yüzden metne **iki karışık kodlamalı token** sokuyor.
  Rasm-2 ve iskelet etkilenmiyor: üç biçim de `يصحبي` / `BCGBY` veriyor, `ritim_kod` da aynı çıkıyor. Kod noktası düzeyindeki ölçüler ise etkileniyor:
  `harf` kümesi U+0640'ı sayıyor, `bits` ـ'yi 1 sayıyor. Kanonik biçimde 12:39 ve 12:41'in `harf` değeri +1 artıyor. İç tutarlı biçim (`064A 064E 0670 0635 064E 0670 …`) seçilseydi −1 azalacaktı.
  md. 83a'nın sözü ("dişsiz (Tanzil 1.1 يَـٰصَـٰحِبَىِ)") şimdiki uygulamayla uyumlu. md. 83'ün genel ilkesi "`ar` alanının kendi kodlaması" ise iç tutarlılıktan yana.
  Künye bu durumu bilinen sınır olarak zaten yazmış (`taban_kunyesi.json` bilinen_sinirlar[1]). **Karar kullanıcının** (Seviye 3, metin tabanı):
  (a) Tanzil biçimi kalsın, bilinen sınır olarak kaydedilsin · (b) `ar_saf` kodlamasına çevrilsin (U+0640 düşer, U+0670 doğrudan ص'ye bağlanır) · (c) iki biçim de kol olsun.
  Rasm düzeyindeki bütün ölçüler için seçim sonucu değiştirmiyor.
- **N-A2.** K2 kaydı karma bir kayıt: 1. token Tanzil'den, öteki tokenlar `ar_saf`'tan geliyor. Tanzil'in 12:39 / 41 öteki tokenları da kodlamada farklı
  (ءَأَرْبَابٌ'da U+06ED yok; 12:41 ٱلْـَٔاخَرُ / ٱلْءَاخَرُ). Bu, `kaynak` alanında doğru yazılmış. Not olarak kalsın.
- **N-A3.** `--denetim` (v), kuralı aynı dosyadaki `kural1()` ile yeniden uyguluyor. Bu yüzden denetim kendi içinde döngüsel. Bağımsız doğrulama yukarıda yapıldı ve tuttu.
- **N-A4.** `metin_taban.py` sat. 29'daki `بِّسْمِ` sabiti `anahtar_denetim.py`'de **yeni bir yanlış pozitif** üretiyor (bkz. D). Commit sonrası taban bu satırı belgelemeli.

## B. Üretici betikler — KALIR

### Doğrulananlar
- `hepsi.py`'yi `URETIM_CIKTI` ile iki ayrı dizine iki kez koştum. Konsol çıktısı bayt bayt aynı, 17 çıktı dosyası da bayt bayt aynı.
  README'deki 9 çıktı SHA'sı ve 11 betik SHA'sı tutuyor. `veri/` ve `tablolar/` yazılmadı (`git status` değişmedi).
- Bildirilen eşitlikler: `ar_saf`, `bits`, `p0110`, `ebced`, `mod19`, `ritim_kod`, `mora`, `med_yuku_waqf`, `fasila_tipi` ve `mukattaa`'nın her biri 6236 / 6236.
  `harf` 6227, `sesli` 6232, `fHz` 6226. Sûre alanları 114 / 114. Hepsi koşuda çıktı.
- **Bağımsız yeniden üretim** (`b1.py`; kod betiklerden değil docstring tanımlarından yazıldı):
  - `ar_saf` eski kural: karakter döngüsüyle **6236 / 6236**.
  - `harf`: **6227 / 6236**. 9 fark 1:2, 1:4, 1:6, 1:7, 2:2, 2:5, 2:7, 2:255 ve 55:13'te; hepsi 13 "standart_arapca" ayetin içinde. `meta.toplam_harf` (346431) ve 114 `harf_top` eşit.
  - `ritim_kod` ve `mora`: **6236 / 6236**. Docstring'deki kural takımı alanları tek başına tam olarak veriyor.
- A ile B tutarlılığı (`b2.py`): `ar_saf_uret.ar_saf_md83()` 50 K1 kaydıyla **50 / 50 eşit**. B metni A'nın **dişli** koluyla
  6236 / 6236 aynı, **ana** koldan yalnız 12:39 ve 12:41'de ayrılıyor (B diş düzeltmesini kapsamıyor, docstring de bunu söylüyor).
- Körlük sapması: `/tmp/uretim/kesif16.py` var. Bağlam türü başına ritim kodu sayısını basıyor (`G[...][kod]+=1`, ilk 40 belirsiz bağlam).
  Bu dosyanın içeriği depoya girmemiş: `betikler/uretim/` içinde Counter / most_common / kesif yok, çıktılarda da sıklık yok.

### Bulgular
- **K-B1 (iddia–kanıt uyumsuzluğu).** `betikler/uretim/md83_etki.py` sat. 17'de `ESKI_DIS = "صَىٰ"; YENI_DIS = "صَـٰ"` tanımlı.
  Betik diş kolunu `يَٰصَـٰحِبَىِ` biçimiyle kuruyor: tek tatvîl, baştaki يَٰ tatvîlsiz. Bu biçim ne kanonik `metin_duzeltme.json` kaydına
  (`يَـٰصَـٰحِبَىِ`, iki tatvîl) ne de iç tutarlı biçime uyuyor. Bu yüzden `notlar/URETIM_BETIKLERI_rapor.md` sat. 102 ve README / konsol çıktısı
  "`harf` … 12:39/12:41 diş: **değişmez** (ى ve ـ ikisi de sayılır)" diyor. Kanonik metinde bu yanlış: `harf` 12:39 ve 12:41'de **değişiyor**
  (b1.py: `harf degisir(kanonik) True`, `md83_etki bicimi False`). Öteki satırların hükmü (ritim_kod / mora / bits … "evet") kanonik biçimle de tutuyor.
  **Düzeltme:** diş kolu elle yazılmamalı. `metin_taban.tum_ayetler("ana")` ya da K2 kaydının `yeni_metin` alanı okunmalı. Ardından rapor §5 tablosu
  (`harf` satırı → "evet (12:39, 12:41)") ve README çıktı SHA'ları yenilenmeli. K-U1 kartı bu tabloya dayandığı için kart kullanıcıya bu düzeltmeden sonra gitmeli.
  md83_etki docstring sat. 5'teki "U+0649 yerine tatvîl" tarifi de kanonik kaydı yansıtmıyor.
- **C-B2 (körlük beyanı eksik).** Rapor sat. 10 "**Bir sapma**" diyor. Oysa `/tmp/uretim/kesif10.py` sat. 12, ilk 6 sûre için
  `statistics.mean` / `statistics.median` (fHz ortalaması ve ortancası) basıyor. Bu ikinci bir istatistik çıktısı. Betiğin gerçekten koşulduğunu dosya
  zamanından (23:01) çıkarıyorum; çıktısı saklanmamış. Etkisi küçük (6 sûre, zaten veride bulunan `fHz_ort`'un yakını), ama beyan tam olmalı.
  Öteki keşif betikleri (kesif12, 14, 15, 18, rit*, fas*) yalnız eşitlik sayısı ya da tip / konum basıyor; bunlar kural kapsamında.
  **Düzeltme:** rapordaki sapma cümlesine kesif10 eklenmeli.
- **C-B3 (anahtar denetimi).** Canlı ağaçta `anahtar_denetim.py` üç yeni T4 isabeti veriyor: `uretim/bits_uret.py` sat. 21 `أؤإئاوىيٱ`,
  `uretim/ebced_uret.py` sat. 17 (ebced alfabesi), `uretim/ritim_uret.py` sat. 36 `ءأإؤئ`. Hepsi harf kümesi sabiti, yani yanlış pozitif.
  `rapor_anahtar_taban.md` bunları anmıyor, yalnız metin_taban sat. 29'u anıyor. Yeni taban üretilirken bunlar da belgelenmeli.
- **N-B4.** `besmele_ayiklanir_mi()` sabit "ilk 4 token" kuralı. Besmele denetimi (`_besmele_denetimi`) yalnız U+0621–064A ve ٱ harfleriyle yapılıyor,
  bu yüzden 95:1 / 97:1'deki şedde farkını görmüyor. Sonucu etkilemiyor.
- **N-B5.** K-U2 / K-U3 kartları rapordaki bilgiyle tutarlı. Ancak "1:2 ve 1:4 elle sınandı" iddiası betikte değil, raporda duruyor; bağımsız yeniden üretilmedi.

## C. İ'râb taraması — KALIR

### Doğrulananlar
- `git diff HEAD -- veri/ tablolar/morph_duzeltme.json` **boş**. `morph.txt` SHA 742bfac5….
- Sayımlar (JSON ve md tablosu, tam sayım): 968 kesin **162** + tartışmalı 2. 1038 kesin cer ACC→GEN **41**, nasb GEN→ACC **46**, tartışmalı 3.
  Toplam kesin **249**. md tablolarındaki 249 adres JSON'daki kesin adreslerle aynı küme, tekrar eden adres yok.
  Her kaydın `mevcut_etiket` alanı morph etiketinde var. Segmentler NFC karşılaştırmada morph'la eşit (aşağıda N-C3).
- **Tarama çerçevesini bağımsız yeniden kurdum** (`c3.py`): FP + GEN + (ا|ٰ)ت + kesra / kesra-tenvin, kökü ت ile bitmeyenler → **660**.
  Bu 660, 164 vaka (kesin + tartışmalı) ile 496 doğru GEN adresinin toplamı; kümede açıkta kalan token **0**.
- Bölge: kesin vakaların sûreleri **9–57** arasında (en küçük 9, en büyük 57). 1–8 ve 58–114'te kesin vaka yok, tartışmalı vakalar 2:200, 11:71, 12:43 ×2 ve 72:23.
  "Bölgesel" iddiası listeyle tutarlı. Yalnız konum sayımı yapıldı; bölgenin nedeni doğrulanmadı ve belge de bunu yazıyor.
- **Örneklem** (`random.Random(20261207).sample`, adres sırasına dizilmiş 249 kesin vakadan 15).
  Morph ve ayet metninden bağımsız okudum; **15 / 15 öneri doğru**:
  53:20 وَمَنَوٰةَ ACC (ٱللَّٰتَ'e atıf, mef'ûl) · 14:6 مِّنْ ءَالِ فِرْعَوْنَ GEN · 40:45 بِـَٔالِ فِرْعَوْنَ GEN · 12:20 دَرَٰهِمَ GEN (بِثَمَنٍ'den bedel; sıfatı مَعْدُودَةٍ kesralı)
  · 48:6 وَأَعَدَّ لَهُمْ جَهَنَّمَ ACC · 37:120 عَلَىٰ مُوسَىٰ وَهَٰرُونَ GEN · 13:29 عَمِلُوا۟ ٱلصَّٰلِحَٰتِ ACC · 13:4 إِنَّ فِى ذَٰلِكَ لَءَايَٰتٍ ACC
  · 34:11 ٱعْمَلْ سَٰبِغَٰتٍ ACC · 22:23 يُدْخِلُ … جَنَّٰتٍ ACC · 22:14 ٱلصَّٰلِحَٰتِ ACC · 21:79 فَفَهَّمْنَٰهَا سُلَيْمَٰنَ ACC · 11:97 أَمْرَ فِرْعَوْنَ GEN
  · 9:72 وَعَدَ … ٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ ACC · 11:78 يَعْمَلُونَ ٱلسَّيِّـَٔاتِ ACC.
  Kesin vakalarda gerçek hata oranının %95 üst sınırı 15 / 15'ten yaklaşık %18'dir. Örneklem, liste tek tek okunmuş gibi güvence vermez.
- Tartışmalı 5 vaka: 12:43:15 يَابِسَٰتٍ, 12:43:14 وَأُخَرَ, 72:23 وَرِسَٰلَٰتِهِۦ, 2:200 أَشَدَّ, 11:71 يَعْقُوبَ. Beşinde de iki tahlil gerçekten var ve doğru aktarılmış.
  12:43'teki NOM etiketinin "hiçbir tahlilde yok" olduğu doğru. 12:46'nın kesin, 12:43'ün tartışmalı olması tutarlı: 12:46'da iki atıf da mecrur.

### Bulgular
- **K-C1 (yanlış sayı).** `notlar/IRAB_TARAMA_968_1038.md` sat. 345: "76 özel ad (PN) … **Bunların 0'i جَهَنَّم**". Tam sayım:
  76 PN tokenının **16**'sı `LEM:جَهَنَّم`. Aynı belgenin sat. 23'ü ("cehennem 16") ve sat. 337'si ("جَهَنَّم PN olarak aktör listesinde") de bununla çelişiyor.
  Muhtemel neden **NFC'siz dizgi karşılaştırması**: morph ham biçimdeyken elle yazılmış ya da NFC'lenmiş anahtar eşleşmiyor. İlk denemede aynı hata bende de 0 verdi.
  **Düzeltme:** sayı 16 olmalı ve sayımı yapan betikte iki taraf da NFC'lenmeli. Aynı betikte başka dizgi eşlemesi varsa (ör. "kökü ت ile bitmeyen", hariç tutulan lemmalar) NFC ile yeniden sınanmalı.
  Çerçeve sayımı (660) bende NFC ile tuttu, yani tarama çerçevesi bu hatadan etkilenmemiş görünüyor.
- **C-C2.** `tablolar/irab_tarama_oneri.json` kayıtlarında `"sure_bolgesi": "9-58"` (252 kayıt), md ve `_meta.bolge_gozlemi` ise "9-57" diyor.
  Kesin vakaların en büyük sûresi 57. **Düzeltme:** alan değeri "9-57" olmalı, ya da tanım yazılmalı.
- **N-C3.** JSON'daki `segment` alanı NFC'lenmiş; `veri/morph.txt` ham, 114 segment bayt düzeyinde farklı. `morph_duzeltme.json`'a işlenirken eşleme
  **adresle** yapılmalı, segment dizgisiyle değil (ya da iki taraf NFC'lenmeli). Yoksa sessiz eşleşmeme olur.
- **N-C4.** §5'teki "diğer aday türleri" de 9–57 arasında (9, 11, 12, 18, 19, 21, 23, 25–27, 34, 37–39, 49, 57). Bu, bölge gözlemini destekliyor.
  Ancak bunlar "okurken fark edildi" ve tam tarama değil; yalnız 1. tür tam taranmış. Bölge iddiası kanıt olarak değil, aday olarak kalmalı.

## D. Otomatik denetimler
- `cd tablolar && python ../betikler/turkce_denetim.py` → **TOPLAM karşılıksız kök anması: 0**, tabloda olmayan kök 0 (6236 ayet).
- `anahtar_denetim.py` (`betikler/` içinden, `PYTHONHASHSEED=0`, canlı ağaç): 82887 taranan, 78 isabet.
  Eski taban `ciktilar/anahtar_denetim_raporu_tohum0.txt` (31102 / 70) ile fark sıfır değil. Taban yenileme ayrı bir iş (`rapor_anahtar_taban.md`); ona dokunulmadı.
  Evre 0 dosyalarının getirdiği yeni isabetler: `betikler/metin_taban.py` **sat. 29 `بِّسْمِ` T2** (95:1 / 97:1 yüzey biçimi, kod sabiti, yanlış pozitif)
  ve C-B3'teki üç `uretim/` satırı. Commit sonrası yeni tabanda dördü de "belgelenmiş yanlış pozitif" olarak yer almalı, ya da muafiyet kararı verilmeli.
- `boyut_denetim.py`: bu üç iş okuma metni üretmediği için uygulanmadı.
- N: `betikler/__pycache__/kuran_akis.cpython-313.pyc` 23:04'te `-B` olmadan bir koşuyla oluşmuş; `.gitignore` kapsamında, kayda girmez.

## Commit şartları
1. A tek başına commit edilebilir. Kod / kayıt düzeltmesi gerekmiyor; C-A1 kullanıcıya gider. Commit sonrası anahtar tabanı yenilenmeli (N-A4).
2. B: K-B1 düzeltilmeden (diş kolu kanonik metinden okunmalı, rapor §5 ve README SHA'ları yenilenmeli) ve C-B2 eklenmeden commit atılmaz. K-U1 kartı da o zaman gider.
3. C: K-C1 (sat. 345 → 16, NFC) ve C-C2 düzeltilmeden commit atılmaz. Karar kartı (§8) sayıları (249 / 162 / 87 / 5) doğru.

## Ekip masası için kart önerisi (denetçi; yazılmadı, yönetici açarsa)
"NFC sessiz eşleşmeme": morph ham, tablolar NFC. Dizgi eşlemesi yapan her sayım (lemma, segment, kök) NFC'siz yapılırsa 0 ya da eksik sayı verir,
hata da vermez. K-C1 bunun yeni bir örneği. Öneri: ortak bir `nfc_esit()` yardımcısı yazılsın ve `anahtar_denetim`'e "ham morph dizgisiyle `==` / `in`"
kalıbı arayan bir kural eklensin.
