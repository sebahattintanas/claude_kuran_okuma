# Okuma 2, tur 6 — `dilbilimci` kartı (DB6): token adresi ve 12:39 / 12:41 morph kusuru

2026-12-10 (Mercek Oturum 27). Öneridir, karar değildir. `veri/` ve `tablolar/` değişmedi, commit yok.
Dayanak: metin tarihçi kartı `okuma2_tur6/metin_tarihci.md` §6-1, §6-3; çıktı `ciktilar/okuma2/taban_morph_hiza.json`;
denetim `notlar/denetim_okuma_sonu/rapor_oturum27_tur6.md` §1 (Ö1-4); taslak `notlar/ONKAYIT_okuma2_sema_taslak.md` §1, §3, §5; DB3 §1, §4.10.
Arapça biçimler `metin_taban.tum_ayetler("ana")` ve `veri/morph.txt`'ten kopyalandı. Diyanet meali depoda yok; aşağıdaki mealler **bellekten, doğrulanmadı**.
Bu kartta istatistik yok, metin örüntüsü iddiası yok. §2 bir araç açığıdır; metin örüntüsü kanıtı olarak kullanılmaz.

## 1. Okuyucu token adresi `<birim_no>:k` neye dayansın?

### 1.1 Ölçüm (aranırken bulundu, bu kart için sayıldı)
- Taban `ana` kolu U+0020 ile bölününce **82.008** ham token verir. Morph kelimesi 77.429, harf içeren taban tokenı 77.430 (metin tarihçiyle aynı).
- Ham token sayısı morph k sayısından **2.720 ayette** farklıdır. Sebep, ayrı token olarak duran vakıf işaretleridir (md. 93c: taban olduğu gibi, işaretler kalır).
- (a) "morph k" ile (b) "harf içeren taban tokenı" yalnız **37:130**'da ayrışır (إِلْ يَاسِينَ: taban 2 token, morph 1 kelime, 37:130:3).
  Asıl risk (a)–(b) farkı değil, okuyucunun boşluk sayarak k bulmasıdır. 2.720 ayette bu sayım yanlış k verir.

### 1.2 Seçenekler
- **(a) Morph k'si.** 37:130 manifestte tek istisna ("taban 2 token = k 3"). Okuyucu k'yi `morph_opak.tsv`'deki `<birim_no>:k:p` satırlarından okur.
- **(b) Harf içeren taban tokenı.** 37:130'da morph'un tek kelimesi iki adrese bölünür. O kelimenin segmenti (`:3:1`) için `:3:p` mi `:4:p` mi yazılacağı tanımsız kalır.
  Lemma, kavram ve gönderge segment düzeyinde tutulduğu için (md. 94a; DB3 §1) bu tanımsızlık dil katmanına geçer.
  Okuma sonrası `birim_no → s:a:k` eşlemesinde de 37:130 için ayrı bir dönüşüm gerekir.
- **(c) (a) + açık k etiketi.** Adres yine morph k'sidir. Girdi betiği `metin.jsonl`'a taban metninin yanında kelime dizisi koyar, ör.
  `kelimeler: [[1,"ذَٰلِكَ"], [2,"ٱلْكِتَٰبُ"], …]`.
  - Yüzey taban yüzeyidir (md. 93c), k morph k'sidir.
  - Vakıf işaretleri k almaz; önceki kelimenin `isaret` alanında durur.
  - 37:130'da tek kayıt olur: `[3,"إِلْ يَاسِينَ"]` (yüzeyin içinde boşluk var).
  - Okuyucu k'yi saymaz, okur.

### 1.3 Görüş ve eğilim
Adresin dayanağı **morph k'si** olmalı. DB3 §1'de "kelime birimi morph kelimesidir" demiştim; §3 dil katmanı ve md. 94a segment adresi de buna dayanıyor.
(b) segment adresini bir yerde tanımsız bırakır. Kazancı da yalnız 37:130'da "gözle sayılan token = adres" olmasıdır.
**Eğilimim (c)**, en az (a). (c) yeni bir alan eklediği için Seviye 2'dir ve Q-4 / md. 93a ("yalnız birim_no") ile çelişmez: k bir sûre / ayet adresi değildir.
(c) seçilmezse (a) yeterlidir. Ama o zaman talimata "k'yi boşluk sayarak değil `morph_opak.tsv`'den al" cümlesi girmeli. Pilotta yanlış k oranı hizalama denetimiyle ayrıca ölçülmeli.
Yanlış k bir araç hatasıdır. Okuyucular arasında yalnız k'de ayrışan iki kayıt uyumsuzluk sayılmamalıdır.

**Sade:** Okuyucunun "3. kelime" dediği kelime herkes için aynı kelime olmalı. Bunun için numara hazır morph listesinden gelir, boşluk sayılarak bulunmaz.
Arada duran durak işaretleri numara almaz.

### 1.4 Kullanıcıya gidecek kart için örnek (sûre 37 dışı)
**2:2** ذَٰلِكَ ٱلْكِتَٰبُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًۭى لِّلْمُتَّقِينَ
Diyanet (bellekten, doğrulanmadı): "Bu, kendisinde hiçbir şüphe olmayan kitaptır. Allah'a karşı gelmekten sakınanlar için yol göstericidir."
- Ham taban: 9 token, iki ayrı ۛ (muânaka) işaretiyle. Morph: 7 kelime.
- فِيهِ morph'ta **k = 5**, boşluk sayımında 6. token. هُدًۭى k = 6, boşluk sayımında 8. token.
- DB3 §1'de bu ayeti vakıf / i'râb sınır vakası saymıştım (فِيهِ hangi cümleye bağlı). Yanlış k burada doğrudan yanlış i'râb kaydı olur.
- 37:130 kartta yalnız istisnanın kendisi olarak anılır.

### 1.5 Okurken fark edildi (yöneticiye / denetçiye; doğrulanmadı, `okuma2_girdi.py` henüz yok)
Taslak §5 yasak desenleri `metin.jsonl` için `\d+:\d+`, `morph_opak.tsv` için `\d+:\d+:\d+`.
`birim_no` 6 hex olduğundan rakamla bitebilir (ör. `4f2a91`). O zaman meşru `4f2a91:3:1` içinde `91:3:1` alt dizgesi yasak desene uyar ve temiz pakette yanlış alarm verir.
Desen sola bağlanmalı (ör. `(?<![0-9a-f])\d+:\d+`) ya da `birim_no` harfle bitmeli. Bu bir şema / betik ayrıntısıdır, dil kararı değildir.

## 2. 12:39 / 12:41 يَٰصَٰحِبَىِ ٱلسِّجْنِ — morph kusuru

### 2.1 Morph satırları (`veri/morph.txt`, değişmedi)
```
12:39:1:1  يَٰ        P  VOC|PREF|LEM:ي
12:39:1:2  صَىٰحِبَ   N  ROOT:صحب|LEM:صاحِب|NOM
12:39:1:3  ىِ        N  PRON|SUFF|1S
12:39:2:2  سِّجْنِ    N  ROOT:سجن|LEM:سِجْن|M|GEN
```
12:41:1:1–3 aynıdır. `tablolar/morph_duzeltme.json`'da (281 kayıt) 12:39 ya da 12:41 için kayıt **yok**; `teyit_md105`'te de yok.
`notlar/IRAB_TARAMA_968_1038.md` yalnız sâlim müennes çoğul ve gayr-i munsarif sınıflarını kapsıyordu; bu yer orada da yok.

### 2.2 Değerlendirme: kusur — **kesin**
Metin tarihçinin gördüğünden daha geniş üç ayrı hata var:
1. **Sayı:** صَاحِبَيِ ikildir. Morph ikili `MD` ile etiketler (ör. 2:83:10:4 وَٰلِدَيْنِ `MD|GEN`, 2:143:27:1 عَقِبَيْ `MD|GEN`; 149 MD etiketi). Burada sayı etiketi yok.
2. **i'râb:** münâdâ muzâf mansûbdur. İkilde nasb alameti yâ'dır; nûn izafetle düşmüştür. Doğru etiket `ACC`, morph'taki `NOM`.
3. **Segmentleme:** `:3` ىِ `PRON|SUFF|1S` (birinci tekil iyelik zamiri "-m") olarak ayrılmış. Oysa bu yâ zamir değil, ikil ekidir. Kasrası, ardından gelen ٱل ile iki sakin buluşmasından gelir.
   Gerekçeler:
   - Gövde صَٰحِبَ **fetha** ile bitiyor. Bu ikil -ay- demektir; tekil + "-ım" olsaydı ب kesreli olurdu (صَاحِبِي).
   - İkil ya da çoğul + 1S olsaydı yâ şeddeli yazılırdı (ör. 14:22 بِمُصْرِخِىَّ, çoğul + 1S; morph orada da 1S segmenti ayırmıyor, `MP|GEN` tek segment).
   - Zamirle biten bir isim ayrıca ٱلسِّجْنِ'e muzâf olamaz. Morph'un kendisi 12:39:2:2'yi `GEN` (muzâfun ileyh) yazıyor.
   - Ayet içi ikil uyumu: 12:41 أَحَدُكُمَا ve تَسْتَفْتِيَانِ ikildir.
   Kıraat notu: bu okuyuş Hafs okuyuşudur; i'râb Hafs'a göre (taslak §3). QAC'nin bu kelimeyi "accusative masculine dual" etiketlediğini hatırlıyorum (bellekten, doğrulanmadı, dış kaynak açılmadı).

**Okuma 2'ye etkisi (sayılmadı, yapı gereği):** Okuyucu ham morph'u görür (md. 93b). İki yerde sahte bir 1S zamir segmenti görür ve `gonderge` alanında hedefi "konuşan (Yusuf)" olan, metinde olmayan bir zamir kaydı açabilir.
1S zamir sayımları da 2 fazla olur. Diyanet mealindeki "arkadaş**larım**" Türkçe hitap üslubudur; Arapçada iyelik zamiri yoktur. Meal değişikliği önermiyorum, yalnız not.

### 2.3 Benzer münâdâ muzâf yerleri (tarama değil, birkaç örnek)
- **İkil münâdâ:** VOC'lu kelimelerde morph'ta `MD` / `FD` etiketi hiç yok. Bildiğim kadarıyla Kur'an'da ikil münâdâ muzâf yalnız bu iki yerdir (bellekten).
  55:31 أَيُّهَ ٱلثَّقَلَانِ münâdâ muzâf değildir.
- **Aynı sınıf, çoğul / tekil (münâdâ muzâf `NOM`):**
  - 33:30:1:2 يَٰنِسَآءَ ٱلنَّبِىِّ `FP|NOM`. Aynı ifade 33:32:1:2'de `FP|ACC`; morph kendi içinde tutarsız. **kesin**
  - 55:33:1:2 يَٰمَعْشَرَ ٱلْجِنِّ `NOM`. **kesin**
  - İkisi `IRAB_TARAMA_968_1038.md` §9'da "ayrı borç" olarak zaten not edilmiş. `morph_duzeltme.json`'da yoklar; `YAPILACAKLAR.md`'de "münâdâ" / "ayrı borç" araması boş döndü.
- **Yâ-i mütekellime muzâf münâdâ** (VOC + N + `PRON|SUFF`, aynı kelimede, betikle sayıldı):
  - يَٰقَوْمِ 28 `NOM` / 19 `ACC`; يَٰبُنَىَّ 5 / 4; عَبْد 4 / 1; أَب (1S) 4 / 4.
  - Bunlar mahallen / takdîren mansûbdur; aynı yapının iki farklı etiket alması tutarsızlıktır.
  - Doğru değer ACC. Kesinlik: tutarsızlık **kesin**, tek tek düzeltme **dogru**. Morph'un bir yüzey kuralı izleyip izlemediğini bilmiyorum.
  - Tek tek değil, md. 85c gibi ayrı bir tarama ile ele alınmalı (öneri; Seviye 3, bu oturumun işi değil).
- Münâdâ müfred alem (يَٰٓـَٔادَمُ, يَٰمُوسَىٰٓ) `NOM`: mebnî alâ'd-damm, mahallen mansûb. Yüzey etiketi olarak kabul edilebilir; kusur saymıyorum.

### 2.4 Düzeltme önerisi (UYGULANMADI; `morph_duzeltme.json` Seviye 3, kullanıcıya tek tek)
Önerilen iki kayıt; biçim mevcut 281 kayıtla aynı, `cikar` / `yaz` etiket alt dizgesi:
```json
{"token":"12:39:1:2","bicim":"صَىٰحِبَ","etiket":"ROOT:صحب|LEM:صاحِب|NOM","cikar":"|NOM","yaz":"|MD|ACC",
 "neden":"münâdâ muzâf ikil (صَاحِبَيِ ٱلسِّجْنِ): sayı ikil, nasb alameti yâ; NOM yanlış","kaynak":"DB6 §2 (okurken fark edildi: metin tarihçi tur 6 §6-3)"}
{"token":"12:41:1:2", … aynı …}
```
Sonuç etiketi `ROOT:صحب|LEM:صاحِب|MD|ACC`, 2:83:10:4 sırasıyla uyumlu.
**:3 sahte zamir segmenti** mevcut üst katman biçimiyle düzeltilemez, çünkü biçim yalnız etiket değiştirir, segment birleştiremez.
Morph etiket kümesinde "ikil eki" diye bir etiket de yok; uydurma etiket yazmayı önermiyorum.

Kullanıcı kartı (Seviye 3):

**12:39** يَٰصَٰحِبَىِ ٱلسِّجْنِ ءَأَرْبَابٌۭ مُّتَفَرِّقُونَ خَيْرٌ أَمِ ٱللَّهُ ٱلْوَٰحِدُ ٱلْقَهَّارُ
Diyanet (bellekten, doğrulanmadı): "Ey zindan arkadaşlarım! Ayrı ayrı birçok ilah mı daha iyi, yoksa kahhâr olan bir tek Allah mı?"

- **(a)** İki etiket kaydı eklenir (:2 → `MD|ACC`). :3 için `morph_duzeltme.json` `_meta`'ya "bilinen segment kusuru" notu düşülür.
  Gönderge / zamir sayan betikler bu iki adresi sabit listeyle dışlar. Okuyucu ham morph'u görmeye devam eder; kod kitabına "ikil eki zamir gibi ayrılmış olabilir" uyarısı girer.
  Uyarı genel ifadeyle yazılır, adres verilmez.
- **(b)** (a) + üst katmana yeni bir düzeltme türü (`segment_birlestir`) açılır. Bu usul / şema değişikliğidir; tüketici betiklerin hepsi güncellenir.
- **(c)** Düzeltme yok, yalnız kayıt (bilinen araç açığı listesi).

**Eğilimim (a).** Hata kesin; etiket düzeltmesi mevcut biçimle temiz yapılır. Segment yapısını değiştirmek iki token için bütün hattı değiştirmeye değmez.
33:30, 55:33 ve يَٰقَوْمِ sınıfı bu karta karıştırılmamalı; ayrı bir "münâdâ i'râb taraması" kartı olarak sonra gelir.

**Sade:** Yusuf zindandaki **iki** arkadaşına sesleniyor. Kullandığımız dil aracı burada kelimeyi tek kişi ve "benim" diye çözümlemiş, hâli de yanlış yazmış.
Biz aracın dosyasına dokunmadan üstüne düzeltme notu koyabiliriz.
Bu bir araç hatasıdır; Kur'an metninde bir örüntü olarak okunmamalı.
