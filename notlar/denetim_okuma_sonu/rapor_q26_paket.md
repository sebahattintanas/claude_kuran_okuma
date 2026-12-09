# Denetim — Q-26 kör ajan paketi TASLAĞI (2026-12-09)

Denetçi: bağımsız. Kapsam: commit edilmemiş `betikler/kor/q26_paket.py`, `betikler/kor/q26_diff.py`, `ciktilar/kor/q26/{paket/paket.json, talimat.md, manifest.json}`,
`notlar/okuma2/Q26_KOSU_TASLAK.md`; değişmemesi gereken `betikler/kor/kor_api.py`, `veri/`. Kararlar: md. 96a/b, 98b, 98c, 125a. Ağ / API çağrısı yapılmadı.
Bütün denemeler scratchpad'de; depoya yazılan tek dosya bu rapor.

## Hüküm: **KALIR** (Z-1, Z-2)

## Engelleyici bulgular

**Z-1 — `anahtar_denetim.py` taban diff'i 0 değil.** `betikler/` içinden `PYTHONHASHSEED=0 python anahtar_denetim.py` → BOZUK 258 → **260**; diff yalnız şu satırlar:
`betikler/kor/q26_paket.py sat. 221 صافات (T4 korpusta hiç yok)` ve `sat. 344 زززز (T4)`. İkisi de bilerek yazılmış anahtar-dışı dizge (yasak desen, sentetik
enjeksiyon), ama denetçi ölçütü taban diff = 0. Düzeltme: iki dizge kod noktasıyla / `\u` kaçışıyla kurulsun (ör. `"صافات"`) ya da
anahtar_denetim'e gerekçeli muafiyet eklensin (bu ayrı bir araç değişikliği; seviye yöneticinin). Sonra diff = 0 yeniden gösterilsin. `q26_diff.py` BOZUK üretmiyor.

**Z-2 — Sızıntı denetimi ölçüt / talimat metnindeki Arapça içeriği (kozmolog listesi, KZ2 A örnek ve sınır lemmaları) hiç yakalamıyor.** Bağımsız enjeksiyon
(`denetle()` ile, geçici dizinde): `sinif_olcutu`'na kozmoloğun 12 A1–A2 lemması eklendi → **TEMİZ**; KZ2 A satır 9'daki `(فُلْك değil)` eklendi → **TEMİZ**.
Bugünkü iki dosyada Arapça harf **0** (elle sayıldı), yani gönderilecek içerik temiz; ama taslak §5 soru 5 (c) "kozmolog ölçütü örneksiz yeniden yazar, sızıntı
denetiminden geçer" tam bu denetime dayanıyor ve "22/22 → GEÇER" ifadesi bu boşluğu göstermiyor. Düzeltme: `sinif_olcutu` ve talimatta herhangi bir Arapça harf
(U+0600–U+06FF, U+0750–U+077F, U+FB50–U+FDFF, U+FE70–U+FEFF) → ihlal; ayrıca KZ2 A'nın 26 lemması + sınır / liste dışı lemmaları harekesiz yasak listesi olarak
metin alanlarına uygulanır; `ENJEKSIYONLAR`'a "kozmolog lemması ölçütte" ve "KZ2 A sınır vakası" türleri eklenir.

## Öneriler

- **Ö-1 (sızıntı deseni açıkları, Z-2'ye ek).** Aynı enjeksiyon turunda kaçanlar: NFD yazılmış `Sâffât` (Latin metin NFC'lenmiyor), `Saffāt` (makron ā desende yok),
  İngilizce `surah` / `sura` (yalnız Saffat geçerse yakalanıyor), `verse`, sayının yazıyla verilmesi (`otuz yedinci`), Roma rakamı `XXXVII`, tam genişlik rakam `３７`,
  `okuma-iki`. Düzeltme: Latin metni NFKC + birleşik işaret sökerek tara; `[âāa]`, `sura(h)?`, `verse|ayah`, sayı sözcükleri, `\d` yerine `str.isdigit()` / Unicode Nd.
  Yakalananlar: `surah as-Saffat`, `37` kaçışı, `Okuma 1`, Arapça `الصافّات` (hançer elifli), `PİLOT`, `MERCEK`.
- **Ö-2 (ölçüt metni ↔ md. 98b / KZ2 A; madde 3).** Cümle 1 KZ2 A satır 7 ile birebir (yalnız kalın biçim düştü). Sınıf adları md. 98b ve KZ2 A satır 8–11 ile aynı.
  **Eklemeler:** (i) "aynı kökten gelen bir lemma kendiliğinden sınıfa girmez; **her lemma kendi anlamıyla değerlendirilir**" — KZ2 A'da yalnız "Kök tetiklemez" +
  satır 14 "lemma ayrımı tetiği korur" var; ikinci yarı yeni bir yönerge. (ii) "Fiiller bu listede yoktur; fiiller **tetik** değildir" — md. 98b "fiiller yalnız eşlikçi"den
  türer; "tetik" ajana tanımlanmamış proje terimi; "listede fiil yok" ifadesi de tam doğru değil: pakette 3 lemma (أَحْصَى، أَوْفَى، عَصا) morph'ta başka yerde `V` olarak da geçer.
  **Çıkarmalar:** "(S1, S2 dersi)" (doğru çıkarılmış, proje atfı); KZ2 A satır 15'teki çok anlamlılık kuralı (بُرُوج "bu yüzden liste dışı") taslağın "bilerek alınmadı"
  listesinde anılmıyor. Ayrıca kozmoloğun kendi listesinde A1'de سَحاب، رِيح (atmosferik) var, "Atmosfer" sınıfı ise dışarıda; diff'te "yalnız ajan" farkları bu
  asimetriden de gelebilir — soru 5'in notuna eklensin. Eklemeler ya kaldırılsın ya da soru 5'te açıkça seçenek olarak gösterilsin.
- **Ö-3 (diff kilitleri).** `q26_diff.py` taslak §2.4'teki "gonderilen_sha256 ≠ 8e19a02b… ise kayıt geçersiz" kuralını uygulamıyor (geçersiz kayıt toplu kümeye girer) ve
  kozmolog tarafının SHA kilidini (soru 4: "ajan yanıtı görülmeden kilitlenmeli") denetlemiyor, yalnız yazıyor. Öneri: `--beklenen-gonderilen` ve `--kozmolog-sha`
  argümanları; eşleşmeyen kayıt `hata` olur, eşleşmeyen kozmolog dosyası betiği durdurur.
- **Ö-4 (diff ayrıntıları; madde 5).** Sentetik sınamam (kor_api kayıt biçimi, ```json çiti, 3 sınıf farkı, 4 ekstra, paket dışı, A9, yineleme, NFD yanıt, bozuk JSON) beklenen
  sayıları verdi (t1: ortak 20 / sınıf farklı 3 / yalnız ajan 4 / yalnız kozmolog 6; t2: 26/0/0/0; t3 hata). Betik yorum / karar üretmiyor; birincil küme seçmiyor. Notlar:
  çoğunluk eşiği **geçerli** tekrar sayısından (R/2) hesaplanıyor, planlanan R'den değil (uyarı yazılıyor ama kural ön-kayıtta sabitlenmeli); eşit sınıf çoğunluğu
  "A1/A4" yazılıp "sınıf farklı" sayılıyor; ajan dizgeleri sessizce NFC'leniyor (talimat "harfi harfine" diyor; normalleştirilen sayısı kayda yazılsın); ```json çiti
  açgözlü `\{.*\}` ile birden çok kod bloğunu birleştirebilir. Taslaktaki "ortak 18, yalnız ajan 5, yalnız kozmolog 8" sınaması depoda yok, yeniden üretilemedi.
- **Ö-5 (CRLF dili).** `.gitattributes` `* -text` (md. 120): Windows checkout dönüştürmez. Taslak §1 ve §2.1'deki "CRLF çevrimi varsa farklı çıkar" payı gereksiz ve
  tehlikeli (gerçek bir bozulmayı mazur gösterir). Dosya SHA'ları tabloyla **eşit olmalı**; değilse koşu yapılmaz. (Ağsız sınama: CRLF'li kopyada `gonderilen_sha256`
  gerçekten aynı kalıyor, dosya SHA'sı değişiyor — iddia doğru, ama gerekmiyor.)
- **Ö-6 (her tekrar öncesi dizin denetimi).** `kor_api.py oku` paket dizinindeki nokta ile başlamayan bütün dosyaları gönderir. `--cikti` yanlışlıkla `paket\` içine
  verilirse sonraki tekrar önceki yanıtı da gönderir. `Get-ChildItem ciktilar\kor\q26\paket` her tekrardan önce yinelensin.
- **Ö-7 (kaynak atfı ve bilinen sınır).** Envanter kısıtı yalnız KZ3 §3'e değil **md. 98b**'ye bağlı ("dizgeler envanter anahtarlarına bağlı (NFC)"); atıf eklensin. Dışarıda
  kalan 99 köksüz ad lemmasının (hepsi ROOT'suz, doğrulandı) arasında أَمْس (dün), سَيْناء، سِينِين var: iki taraf da bunları seçemez; bilinen sınır olarak yazılsın.
- **Ö-8 (tarih iddiası).** "KZ2 A md. 98b'den önce yazıldı" git ile doğrulanamıyor: `kozmolog.md` ve md. 98 aynı kök commit'te (04841c2e, depo geçmişinin ilk commit'i).
  "Sonra değişmedi" doğrulandı (tek commit, SHA 0b568c85…ebf). İfade "kök commit'ten beri değişmedi; yazılış sırası tur numarasından (tur 2 < tur 7)" diye düzeltilsin.
- **Ö-9 (açık soruların seviyeleri; madde 7).** Hiçbiri mevcut bir kararla tamamen çözülmüş değil. Soru 1 (R): md. 97a yalnız okuyucular için; Seviye 3, Q-31 emsaliyle
  tutarlı. Soru 2 (evren): envanter kısmı md. 98b ile çözülü; geriye kalan alt küme seçimi Seviye 2 uygun. Soru 3 (katman): ham = düzeltilmiş (3159 = 3159, aynı dizi;
  tek lemma değişikliği 4:105:10:1 رَأَى→أَرَى, fiil — doğrulandı); sonucu etkilemediği için kullanıcıya sorulmadan kayıt maddesi olabilir. **Soru 4'e seviye
  verilmemiş**: karşılaştırma tabanını belirliyor ve (b) dondurmadan önce yeni liste sürümü demek (Q-12 dondurması Seviye 3) → Seviye 3 önerilir. Soru 5: Seviye 2
  uygun; (b) cümlesi md. 98b'de seçilmeyen (b)'den değil, seçilen (a)'nın dışlamasından türer — ifade düzeltilsin. Soru 6: belirsiz → Seviye 3 uygun. **Eksik soru:**
  md. 98c görevi onayladı; paketin kendisi (izin listesi içeriği) ve koşu (CLAUDE.md "gerçek koşu" Seviye 3) için ayrı onay maddesi taslakta yok.

## Doğrulananlar (kanıtla)

1. **Yeniden üretim.** Betik modül olarak yüklendi, çıktı yolları scratchpad'e yönlendirildi, `PYTHONHASHSEED=0` ile iki kez üretildi: `paket.json`, `talimat.md`,
   `manifest.json` depodakilerle ve birbirleriyle **bayt eşit** (`cmp`). SHA'lar taslakla aynı: paket `396034be…63c4`, talimat `b40de589…1812`; betik SHA
   `e1c30499…55ba` manifestteki ile aynı.
2. **gonderilen_sha256.** `kor_api.py oku` sahte `urlopen` ile (ağsız) çalıştırıldı: gövde SHA **`8e19a02b4eecc56a50006e35e7063b99e3f6af808da9766d380481a00e65b69e`**
   = taslak = manifest. `paket` alanı `{"paket.json": "396034be…"}`, `talimat_sha256` `b40de589…`. CRLF kopyasında gövde SHA aynı.
3. **Paket dizini.** `ciktilar/kor/q26/paket/` içinde yalnız `paket.json` (nokta dosyası yok); talimat ve manifest dizin dışında, gönderilmez.
4. **Gönderilen içerik.** Ölçüt ve talimatta Arapça harf 0; rakamlar yalnız A1–A4; adres, sûre adı / numarası, proje / rol adları, sıklık, kök yok. Lemma listesinde
   Latin harf, rakam, boşluk yok; yalnız dizge. `--denetim` rc 0, `--denetim-sinama` 22/22 (yeniden koşuldu).
5. **Lemma evreni.** Bağımsız gerçekleme (envanter lemma anahtarları NFC ∩ morph sütun 3 = N, ilk `LEM:`) → 3159, paket listesiyle **aynı dizi**. Envanter dışı N lemması
   99, hepsi ROOT'suz. Dar 2187, PN-yalnız 32 (شِعْرَى، جُودِيّ dahil) — taslakla aynı. `morph_duzeltme.json` 281 kayıt, hepsi uygulanabilir.
6. **Kozmolog listesi.** `kozmolog.md` satır 8–11 → 26 lemma (A1 7, A2 5, A3 6, A4 8); `q26_diff.kozmolog_md` aynı 26'yı ve satırları [8, 9, 10, 11] buluyor;
   26'nın hepsi envanterde ve pakette (`paket_disi: []`). Dosya NFC. Liste pakete konmamış.
7. **Değişmeyenler.** `git status`: yalnız 4 izlenmeyen yol; `git diff HEAD -- betikler/kor/kor_api.py veri/` boş. `turkce_denetim.py` (tablolar/ içinden): 0.
