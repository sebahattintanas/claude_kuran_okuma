# K-A6 — `vakif` adayının okuyucu alanı (şema §12-8) · TASLAK (dilbilimci)

Mercek Oturum 28 (belgelerdeki tarih 2026-12-11) · hazırlayan: dilbilimci · durum: **taslak, karar değil**; kullanıcıya gitmeden önce denetçiden geçer.
Dayanak: şema taslağı `notlar/ONKAYIT_okuma2_sema_taslak.md` **1.1.6** (okunduğu anki SHA-256 3bf2d301…; satır numaraları bu sürüme göre; şema şu an 1.1.7'ye işleniyor, bu kart şemayı değiştirmedi)
§3 (sat. 60–107), §4 (sat. 173–178), §5 (sat. 207–234), §8 (sat. 383), §12-8 (sat. 552–554); KARARLAR md. 93c (Q-5), 132, 135, 139, 140 (P-3);
`notlar/KUYRUK_okuma2.md` Q-5; denetim `notlar/denetim_okuma_sonu/rapor_q27_kart.md` B-5 (i)–(ii), `rapor_sema_114.md` Z-1, H-8;
tur kartları `okuma2_tur2/metin_tarihci.md` (E1), `okuma2_tur3/denetci.md` C-3, `okuma2_tur3/dilbilimci.md` §1, `okuma2_tur5/denetci.md` Y-1, `okuma2_tur6/dilbilimci.md` §1.

**Beyan.** Sûre 37 okunmadı; sûre 37'den ayet, sayı ya da örnek yok. Arapça metin `betikler/metin_taban.py` `metin(s, a, "ana")`'dan (NFC), kelime numaraları `veri/morph.txt`'ten.
Aşağıdaki işaret sayıları bu kart için **sûre 37 hariç** sayıldı (araç sayımı, tasarım bilgisi; metin örüntüsü iddiası değil, test değil). Mealler `notlar/okuma_metni.json`'daki
**çalışma çevirisidir, Diyanet meali değildir** (Diyanet meali depoda yok). Seçeneklerin hepsi bu taslakta (2026-12-11) dilbilimci tarafından yazıldı; şema §12-8 yalnız iki yolu adıyla anıyordu
("alan tanımı" / "gizli kümeden çıkarma").

---

## 1. Önce bilinmesi gerekenler

**1.1 `vakif` kuralı hiçbir yerde tanımlı değil (aranırken bulundu).** Şemada, tur kartlarında ve `betikler/okuma2/` altında `vakif` adayını üreten bir kural ya da betik yok.
Ön-dolgu olarak "vakıf" ilk kez denetçinin C-3'ünde geçiyor (`okuma2_tur3/denetci.md`: "Vakıf işaretleri, tanım kalıbı ve uç işareti ön-dolguları ve `k_tetik` iki okuyucuya aynı gider").
Orada kastedilen, metindeki **vakıf işaretlerinin kendisidir**: iki okuyucuya aynı giden ortak girdi. DN5 (`okuma2_tur5/denetci.md` Y-1) bunu `ondolgu.jsonl`'da bir `alan: vakif` yaptı.
Şema §5 sat. 233 de aynı anlamı taşıyor: "Q-5 (b) / (d) vakıf işaretlerini silerse `vakif` ön-dolgusu onları geri taşır". Yani `vakif` adayı = mushaftaki vakıf işaretinin satır biçimi.

**1.2 Bu aday okuyucudan gizli değildir.** Q-5'te kullanıcı: "(a) Taban olduğu gibi" — vakıf işaretleri `metin.jsonl`'da görünür (md. 93c).
md. 135'e göre işaret numara almaz, önceki kelimeye iliştirilir. Bir `vakif` aday satırının taşıyacağı her şey (`birim_no`, `aralik` [k, k], `sinif` = işaret türü) okuyucunun
paketindeki numaralı kelime dizisinden birebir okunur. `gizli/ondolgu_gizli.jsonl`'daki `vakif` satırı, görünen bilginin kopyasıdır.
Denetim B-5 (i) bunu söylemişti ("vakıf `gizli/`de ifadesi … yanıltıcı"). Bu kartın bütün seçenekleri bu olguya dayanır: **`vakif` için körlük kurulamaz**, Q-5 (a) değişmedikçe.
Ek olarak ham morph (okuyucuya açık, md. 93b) bazı yerlerde aynı kararı etiketle taşır: 3:7'de ٱللَّهُ ۗ'dan sonraki وَ `3:7:32:1` `REM` (isti'nâf) etiketlidir, yani durağı varsayar.

**1.3 Sayılar (sûre 37 hariç; 113 sûre, 6 054 ayet; kelimeler arası boşluk ≈ 70 515).**

| İşaret | Ad (Hafs / Medine dabtı) | Anlamı | Sayı |
|---|---|---|---|
| ۘ U+06D8 | lâzım (mîm) | durmak gerekir | 22 |
| ۗ U+06D7 | kıllı evlâ | durmak daha iyi | 602 |
| ۚ U+06DA | câiz (cîm) | durmak da geçmek de olur | 1 967 |
| ۖ U+06D6 | sılı evlâ | geçmek daha iyi, durmak olur | 1 675 |
| ۙ U+06D9 | memnû (lâ) | durulmaz | 68 |
| ۛ U+06DB | mu'ânaka | iki konumdan yalnız birinde durulur (hep çift) | 12 (6 ayet, hepsi çift) |
| ۜ U+06DC | sekte | nefes almadan kısa kesiş; vakıf değil, okuyuş özelliği | 7 |

Toplam 4 353 işaret, 2 628 ayette (ortalama ≈ 0,72 işaret / ayet). Hiçbir işaret ayetin ilk ya da son tokenı değildir (0 / 0): ayet sonu işaretsiz bir duraktır.
4 351 işaret ayrı token, 2'si bitişik. Pilot sûrenin sayısı bu kartta sayılmadı.

---

## 2. Örnek ayet (sûre 37 dışından)

**2:2** — ذَٰلِكَ ٱلْكِتَٰبُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًۭى لِّلْمُتَّقِينَ

Kelime numaraları (morph k; md. 135 gereği işaretler numara almaz, önceki kelimeye iliştirilir):
1 ذَٰلِكَ · 2 ٱلْكِتَٰبُ · 3 لَا · 4 رَيْبَ **[ۛ]** · 5 فِيهِ **[ۛ]** · 6 هُدًۭى · 7 لِّلْمُتَّقِينَ

İki ۛ mu'ânaka işaretidir: ya 4'ten sonra ya 5'ten sonra durulur, ikisinde birden değil.
- **5'ten sonra durulursa** (لَا رَيْبَ فِيهِ | هُدًى …): فِيهِ, لَا'nın haberidir. Çalışma meali bu okuyuşu izliyor: "O kitap — onda şüphe yok — sakınanlar için bir hidâyettir."
- **4'ten sonra durulursa** (لَا رَيْبَ | فِيهِ هُدًى …): لَا'nın haberi hazf edilmiştir; فِيهِ öne alınmış haber, هُدًى mübtedâdır. Meal: "O kitap — şüphe yok — onda sakınanlar için hidâyet vardır."
- Bu, DB3 §1'deki "vakıf-i'râb sınır vakası"dır (Q-5 tur 3 notu: "kod kitabına girer, ayrı deneme yok"). İ'râb alanı (`irab_islev`) فِيهِ için iki okuyuşta farklıdır.

**Yardımcı örnek, 3:7 (parça)** — يَعْلَمُ تَأْوِيلَهُۥٓ إِلَّا ٱللَّهُ ۗ وَٱلرَّٰسِخُونَ فِى
ۗ (kıllı evlâ) ٱللَّهُ'dan sonra durmayı önerir; o zaman وَٱلرَّٰسِخُونَ yeni cümlenin mübtedâsıdır (çalışma meali: "Onun te'vîlini Allah'tan başkası bilmez. İlimde derinleşenler: … derler").
Geçilirse وَ atıf olur ("Allah ve ilimde derinleşenler bilir"). Bu bir tefsir tercihidir; bir durak alanı okuyucuyu bu tercihe zorlar (bkz. (a) bedeli).

---

## 3. Seçenekler

Her seçenekte aynı kalanlar: vakıf işaretleri `metin.jsonl`'da görünür (md. 93c değişmez); işaret numara almaz (md. 135 değişmez); `pasaj_siniri` blok çağrısında kalır (md. 139);
`ondolgu.jsonl` `katman` {`uc_k1`, `k_tetik`} (md. 132'nin paket tarafı değişmez); vakıf-i'râb sınır vakaları kod kitabında örnek olarak durur (Q-5 tur 3 notu).

### (a) Yeni okuyucu alanı `durak` (dil katmanı; kelime düzeyi)
- **Birim:** ayet içi kelime sonu, `<birim_no>:k` (k = morph kelime numarası; "k'den sonra"). Ayet sonu birim değildir (her ayet sonu duraktır, işaretsiz).
- **Değer kümesi:** {`kes` (burada söz / cümle sınırı var), `gec` (sınır yok; durmak anlamı bozar)} + üç eksik kod (md. 103b). Varsayılan `gec`; okuyucu yalnız `kes` yazar.
- **Kural tarafı (`vakif` aday satırı, gizli):** ۘ ۗ ۚ ۖ → `kes`; ۙ → `gec` (açık aday; "durulmaz" işareti); işaretsiz konum → aday yok. ۜ sekte aday değildir (vakıf değil).
  **ۛ mu'ânaka çifti taban κ'nın dışında** tutulur: kural iki konumdan hangisinin seçileceğini söylemez; çift tek birim sayılır, okuyucunun seçimi {ilk, ikinci, iki_yonlu} ayrı betimlenir.
  Sûre 37 hariç 6 çift var; κ için n < 30, `bant_yok`.
- **İşaret türleriyle ilişki:** dört "durulabilir" türü tek değere iner; güç farkı (lâzım > kıllı evlâ > câiz > sılı evlâ) değer kümesine alınmaz, tür kural satırının `sinif`'inde kalır ve
  betimlemede tabakalanır (ör. ۖ'da `gec` oranı ۗ'dakinden yüksek beklenir — bu bir beklenti, ön-kayıt değil).
- **κ hesaplanabilir mi:** **Evet.** 2×2 tablo dört gözüyle dolar (işaretli `kes` / `gec`, işaretsiz el-ek `kes`). `kes` payı ≈ 4 266 / 70 515 ≈ 0,06 (sûre 37 hariç) → seyrek → PABAK birincil, κ yanında (md. 128a, 133).
  Ama bu κ **körlüksüzdür**: kural çıktısı okuyucunun gözünün önündedir (§1.2). Raporda "kural görünür — taban κ işaret kopyalama oranının üst sınırıdır" etiketi zorunlu olur.
  Ölçtüğü şey "okuyucu Medine dabtının durak kararına ne kadar uyuyor"dur; okuyucunun bağımsız cümle bölmesi değildir.
- **Okuyucu yükü:** işaretli konumda ≈ 0,72 karar / ayet + işaretsiz konumlarda `kes` taraması (ayet başına ≈ 11,6 kelime sonu). Çıktı boyu artar (P-4: 16 000 belirteç sınırı, Q-26'da düşünme payı %42–54).
  3:7 türü yerlerde okuyucu bir tefsir tercihi yazmak zorunda kalır.
- **Taşınabilirlik:** kontrol korpusunda vakıf işareti yok (Q-17 (a): imlâî, vakıfsız). Kural tarafı Kur'an'a özgüdür (sınıf K); okuyucu tarafı `durak` kontrolde ölçülebilir ama kural ↔ okuyucu κ ölçülemez (md. 53d karşılaştırması yok).
- **Seviye:** 2 (yeni alan + kod kitabı girişi: 12 bölüm, T / E / K, `tasinabilirlik`; md. 95).
- **Gereği:** şema §3 dil katmanına `durak`; §4 sat. 173 listesinde vakıf kalır + "kural görünür" etiketi; §5 sat. 210 / 231 güncellenir; §8 `okuma2_girdi.py` `vakif` satır üretimi (sınama: aday sayısı = işaret sayısı, ۜ hariç);
  `uyum.py`'de `durak` alanı; kod kitabı girişi (örnek 2:2, 3:7; pilot dışı); `sablon.jsonl`'a boş `durak[]`; §12-8 kapanır.

### (b) `pasaj_siniri`'ne bağla
- **Eşleme kuralı (zorunlu olarak):** `pasaj_siniri` ayet düzeyindedir (başlangıç ayeti + gerekçe: sahne / konuşan / kip değişimi; KR2 A), vakıf işaretleri ayet içindedir.
  Konum çakışması **sıfırdır**: hiçbir işaret ayet başında ya da sonunda değil (§1.3). Tek kurulabilir eşleme ayet birimlidir: "ayet a'da en az bir `kes` sınıfı işaret var" ↔ "okuyucu a'dan sonra pasaj sınırı koydu".
- **κ hesaplanabilir mi:** biçimce evet (ayet birimli 2×2), anlamca **hayır**. Ayet içi durak ile ayetler arası pasaj sınırı farklı yapılardır; çıkan sayı "kural ↔ okuyucu" taban κ'sı değil, iki ayrı şeyin rastlaşmasıdır.
  Ayrıca P-3 (md. 140) `pasaj_siniri`'nin blok ilk ayetindeki yığılmasını betimliyor; aynı alanı vakıfla eşlemek bu artefakt denetimini karıştırır.
- **Okuyucu yükü:** yok (alan zaten var).
- **Seviye:** 2 (eşleme tanımı). Dilbilimci görüşü: önerilmez; yalnız şema §12-8'in sorduğu "bağlanacağı alan" sorusunun mevcut alanla cevabı olarak, eksiksizlik için yazıldı.
- **Gereği:** §4'e eşleme satırı; `uyum.py`'de ayet birimli ek tablo; §12-8 kapanır.

### (c) `vakif`'ı gizli aday kümesinden çıkar; vakıf metin katmanının bilgisi olarak kalır
- **Ne değişir:** md. 132'deki gizli küme {`kalip`, `vakif`, anlatı} → {`kalip`, anlatı} (daraltma); §4 sat. 173 listesinden "vakıf" düşer; `okuma2_girdi.py` `vakif` satırı üretmez.
  Vakıf işaretleri `metin.jsonl`'da md. 135'teki gibi önceki kelimeye iliştirilmiş kalır; bilgi kaybolmaz, yalnız ayrı bir aday satırı olarak çoğaltılmaz.
- **κ hesaplanabilir mi:** gerekmez; vakıf ön-dolgulu alan olmaktan çıkar. §4'te hesaplanamayan bir ölçü vaat edilmemiş olur (seçici raporlama riski kalkar).
- **İsteğe bağlı betimleme kolu (alan açmadan):** pilot raporunda iki okuyucunun `irab_islev` ayrışma oranı işaretli kelimelerde (işaretin iliştiği kelime ve bir sonraki) ve işaretsiz kelimelerde
  yan yana verilir. MT2'nin "ayrışmaların bir bölümü vakıftan gelebilir" riskini (Q-5'te "vakıf etkisi riski kayda geçer") ölçmeden önce tanımlanmış bir betimlemeyle görünür kılar.
  Bu kol ayrı bir Seviye 2 tanımdır; (c) seçilip kol istenmezse risk yalnız kayıtta kalır.
- **Bedel:** md. 132 değişir → **Seviye 3**. DN3 C-3'ün "ortak girdi uyumu şişirir" kaygısı vakıf için ölçülmez, yalnız betimlenir (kol seçilirse) ya da kayıtta kalır.
  Okuyucunun durak yargısı hiç kaydedilmez; ileride gerekirse yeni ön-kayıtla `durak` alanı açılır (kural satırı o gün `metin.jsonl`'dan yeniden türetilebilir, çünkü işaretler orada).
- **Gereği:** KARARLAR'a md. 132 daraltması (kullanıcının sözüyle); şema §4 sat. 173 / 176–177, §5 sat. 207 (yasak desen satırı: `vakif` "katman kümesinin dışında" ifadesi kalabilir), 210, 227, 231, §8 sat. 383; §12-8 kapanır;
  `okuma2_girdi.py` sınaması: `gizli/ondolgu_gizli.jsonl`'da `katman: vakif` satırı 0.

### (d) Ertele (şema dondurmasına, K-A13'e kadar)
- §12-8 "dondurmadan önce kapanır" diyor. K-A13'te hâlâ alan yoksa iki yol kalır: dondurma bekler, ya da şema `vakif` satırlarını üretip κ'yı "hesaplanamadı" diye raporlar.
  İkincisi fiilen (c)'dir, ama md. 132 metni değişmeden: kayıt ile uygulama ayrışır.
- **κ hesaplanabilir mi:** hayır (karar gelene kadar).
- **Bedel:** girdi betiği (`okuma2_girdi.py`) ve şablon yazımı (kritik yol, oturum 29–30) `vakif` satırı ve `durak` alanı belirsizken yazılır; kart K-A13 yüküne eklenir (o kart zaten Q-57, `ifade` teyidi ve altın küme SHA'sını taşıyor).
- **Seviye:** 3 (dondurma öncesi açık noktayı ertelemek ve fiilen md. 132'den sapma riski).

---

## 4. Eğilim

- **Yönetici:** yönetici belirleyecek.
- **Dilbilimci görüşü: (c)** — betimleme koluyla. Gerekçe: `vakif` adayının içeriği okuyucunun zaten gördüğü işarettir (§1.2); gizli tutulacak bir şey yok, onun κ'sı körlüksüz bir kopyalama oranı olur.
  Vakıfın asıl dilbilim etkisi i'râbdadır (2:2 فِيهِ), ve bu zaten `irab_islev` alanında iki okuyucudan kaydediliyor; ayrı alan açmadan oradan betimlenebilir.
- **İkinci tercih: (a)**, "kural görünür" etiketi ve ۛ dışlamasıyla. Okuyucunun durak yargısını kaydetmek isteniyorsa doğru yol budur; bedeli okuyucu yükü ve 3:7 türü tefsir zorlamasıdır.
- (b) önerilmez (yapı uyuşmazlığı); (d) önerilmez (fiilen (c)'ye döner, kayıtsız).

## 5. Usul satırları

- **Kartın seviyesi: 3.** (c) md. 132'yi değiştirir; (d) dondurma öncesi açık noktayı erteler. (a) ve (b) tek başına Seviye 2'dir. Kart bir Seviye 3 seçenek taşıdığı için tek kart, örnekli sorulur
  (CLAUDE.md: "Seviyeden emin olunamayan iş bir üst seviyeye çıkar").
- **Ne zaman önerildi:** açık nokta 1.1.5'te (denetim `rapor_sema_114.md` Z-1, kaynağı `rapor_q27_kart.md` B-5 (ii)); (a)–(d) seçenekleri ve (c)'nin betimleme kolu bu taslakta (2026-12-11, dilbilimci).
  md. 132 sorulurken (2026-12-08 seçenekleri) `vakif` kuralının içeriği tanımlı değildi; §1.1 bu kartta bulundu.
- **Kota:** koşu yok, API çağrısı yok. Sayımlar (§1.3) araç sayımıdır, sûre 37 hariç.
- **Açık ön-kayıt:** 1 (Okuma 2 şema taslağı). Bu kart yeni ön-kayıt açmaz; seçilen seçenek şema metnine işlenir.
- **Bağlar:** K-A13 (şema dondurma); `okuma2_girdi.py` (§8 sat. 383); `uyum.py` ((a) seçilirse yeni alan); kod kitabı (K-A9).
- **Denetçiye:** §1.1 (kural tanımsız) ve §1.2 (adayın içeriği görünür bilginin kopyası) iddiaları şema 1.1.6 + tur kartları üzerinden doğrulanmalı;
  §1.3 sayıları `metin_taban.tum_ayetler("ana")` ile, sûre 37 hariç, U+06D6–06DC token taramasıyla yeniden üretilebilir.

**Sade:** Mushaftaki küçük durak işaretleri okuyucunun önündeki metinde zaten duruyor. Bunları bir de "gizli kural önerisi" diye saklamak bir şey gizlemiyor;
okuyucunun işaretlere uyup uymadığını ölçmek de yalnız ne kadar kopyaladığını gösterir. Seçenek: ya okuyucuya "burada cümle bitiyor mu" diye ayrı bir alan açarız (a),
ya da durak işaretini gizli listeden çıkarır, etkisini i'râb ayrışmalarına bakarak izleriz (c).

**Gereği (seçimden sonra):** kullanıcının sözü KARARLAR'a yeni madde olarak (son madde md. 140); seçilen seçeneğin "Gereği" satırı şemaya diff ile işlenir; §12-8 kapanış notu;
denetçi fark teyidi; commit + push yönetici tarafından.
