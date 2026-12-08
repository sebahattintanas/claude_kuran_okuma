# Kozmolog — Okuma 2 şeması, tur 3 (2026-12-08)

Okunanlar: taslak 0.1, `KUYRUK_okuma2.md`, tur 2 kartlarının altısı. Okuma 1 ayet kayıtlarına bakılmadı. Sayım yapılmadı. Sûre 37 kullanılmadı.
Metin `betikler/metin_taban.py` ana koldan alındı. Bu kart öneridir, karar değildir.

## 1. Bana sorulanlar
- **Matematikçi: K1–K4 sıralı mı, nominal mi?** K1 sınıfı nominaldir; ayette birden çok sınıf varsa MASI-α kullanılır. K2 birim ve yön nominaldir: "sınırsız" ve "belirsiz" değerleri sırayı bozar. K3 sıralıdır, en küçük ve en büyük öğe için sıralı α ayrı ayrı hesaplanır. K4 bileşenlerine ayrılır: fiil kuralla gelir, uyum ölçülmez; özne ve kip nominaldir. `tetik_gecerli` nominaldir ve seyrek olacağı için PABAK uygundur.
- **Matematikçi: `kacirilan` hangi birimde?** Birim, tetiklenmemiş ayettir (var / yok). İfade token aralığı olarak yazılır, önerilen sınıf nominaldir. Bu alan açık uçludur, okuyucunun ne kadar emek verdiğine bağlıdır; bu yüzden α hesaplanmaz. Her okuyucu için sayısı raporlanır. Duyarlılık, denetçinin tohumlu kör örnekleminden kestirilir.
- **Korpus dilbilimci: kontrol parçasında mercek uygulanacak mı?** Hayır. md. 85j parçasının amacı okuyucu etkisini ölçmektir. Mercek alanları orada "uygulanamaz" olarak yazılır. Liste için önerim: `yontem_sinif` T (ad lemması sınıf ölçütü), `icerik_sinif` E. Lemmalar Arapçada geneldir, ama yazımları morph lemma gösterimine bağlıdır. Kontrol korpusu aşamasında (md. 53d) ayrı bir eşleme tablosu ve ön-kayıt gerekir.

## 2. §7 ve alan çakışmaları
- **`uc_id` bağı: katılıyorum, bir düzeltmeyle.** Benim `uc` alanım {başlangıç / son / üst / alt / görünen / görünmeyen} kriptoloğun "uç" tanımına uymuyor. Kriptolog uçta metnin kendi işaretini şart koşuyor. Alanın içeriği zaten başka yerlerde karşılanıyor: başlangıç / son K2 yönünde ve anlatı `sahne` alanında var; görünen / görünmeyen tıbâk olarak uç kaydına düşer. Önerim: `uc` alanı silinir, yerine `uc_id[]` gelir. Bu bağı betik kurar: uç kutbunun lemması `k_tetik`'te ise bağ yazılır.
- **`cift`:** Dilbilimcinin kenarlarıyla çakışmıyor. Kenar bir tanım yargısıdır, `cift` ise mekanik bir birlikte-geçiştir. Okuyucunun işi olmadığı için okuma kaydından çıkarılmalı ve üreticisi belli türetilmiş görünüm olmalı (md. 85 soyağacı ilkesi). "Eş" ya da "karşıt" yargısı dilbilimcinin `es` / `karsit` işlevinde ve uç kaydında kalır.
- **`sira`:** (i) kelime sırası ve (ii) bağlaç da türetilmiş görünüm olur. (iii) işlev alanı bir bağlaç işlevi yargısıdır ve dil katmanına aittir. Dil katmanında `baglac_islev` alanı açılmasını öneriyorum: değerler {zaman sırası / anlatım-rütbe sırası / belirsiz}, kod kitabı dilbilimcinin. Kapı kuralı: alan yalnız iki tetik lemması arasındaki و / فَ / ثُمَّ / بَعْدَ ذَٰلِكَ için açılır. Örnekler:
  - 2:29 ثُمَّ ٱسْتَوَىٰٓ إِلَى ٱلسَّمَآءِ ("sonra göğe yöneldi") ile 79:30 وَٱلْأَرْضَ بَعْدَ ذَٰلِكَ دَحَىٰهَآ ("yeri bundan sonra yaydı") birlikte okununca sıra sorusu doğar. Klasik tartışma tam olarak budur.
  - 6:1'deki ثُمَّ ٱلَّذِينَ كَفَرُوا۟ iki tetik arasında değildir, kapı açılmaz. Doğru olan da budur.
- **K1 "bağlam tanımı":** Dilbilimcinin tanım kenarlarıyla çakışıyor. K1 yalnız sınıf olarak kalsın ve kuralla doldurulsun; tanım `kavram_bag` kaydından okunsun.

## 3. Tetik listesi ile `anlam_no`
`tetik_gecerli` alanının yerine `anlam_no` tam olarak geçemez. İki neden var:
- **(i) Zaman:** `anlam_no` okuma sırasında açılmıyor, sûre sonunda kuruluyor. Tetik ise okumadan önce donmuş olmalı. Listeyi (lemma, `anlam_no`) çiftlerine bağlamak, sonuç görüldükten sonra listeyi değiştirmek demek olur.
- **(ii) Anlam ile kullanım farklı:** 6:6 وَأَرْسَلْنَا ٱلسَّمَآءَ عَلَيْهِم مِّدْرَارًۭا ("göğü / yağmuru bol bol gönderdik") gerçek bir anlam ayrımıdır, `anlam_no` bunu tutar. 14:46 لِتَزُولَ مِنْهُ ٱلْجِبَالُ ("dağları yerinden oynatacak") ise aynı anlamdır, ama kullanım varsayımsal ve mecazdır.

Önerim:
- Tetik lemma düzeyinde kalır. Dizgeler dilbilimcinin envanter anahtarlarından NFC ile alınır; envanterde olmayan dizge listeye girmez.
- `tetik_gecerli` değerleri {kozmik / kozmik-mecaz / anlam dışı / belirsiz} olur.
- `anlam_no` donunca betik bir tutarlılık raporu üretir: "anlam dışı" kodu fiziksel olmayan bir `anlam_no` ile örtüşüyor mu?

## 4. §6: pilotta okuyucu olmamam
Katılıyorum, kapsamı da genişletiyorum: Okuma 2'nin hiçbir sûresinde okuyucu olmam, mercek alanlarında hakem de olmam. Listeyi ve kod kitabını ben yazdım; okuyucu ya da hakem olursam kendi kodlamamı onaylamış olurum.

Pilotta karşılaştırma kaydı yazılır, ama yalnız biçim denetimi olarak (`pilot: evet`). Sıra şöyle:
1. İki kör okuyucunun ve denetçinin kayıtları kilitlenir.
2. Dilbilimci `klasik_anlam` ve `metin_ici_tanim` alanlarını yazar ve kaydın SHA'sını alır.
3. Ben bilim alanlarını, bu SHA'yı (`klasik_sha`) taşıyarak yazarım. Böylece "klasik anlam önce yazılır" kuralı zaman damgasıyla denetlenebilir.
4. Denetçi yasak ifade betiğini çalıştırır.

## 5. Taslağa somut düzeltmeler
1. §3 mercek satırı: `uc` alanı silinir, `uc_id[]` (kural) eklenir. `cift` ile `sira` (i) ve (ii) türetilmiş görünüme taşınır. K1 yalnız sınıf olur.
2. §3 dil satırına `baglac_islev` alanı eklenir (yukarıdaki kapı kuralıyla).
3. K2 yönü, A4 tokenının göndergesi olarak tanımlanır. `sahne` ile karşılaştırması uyum ölçüsü olarak değil, tutarlılık denetimi olarak yapılır.
4. §4 kod kitabına ölçek tablosu eklenir: K1 nominal / MASI, K2 nominal, K3 sıralı, `tetik_gecerli` PABAK, `kacirilan` için α yok.
5. §1: karşılaştırma satırına `klasik_sha` ve `pilot` alanları eklenir.
6. §6 notu: "kozmolog Okuma 2'de okuyucu değildir; mercek alanlarında hakem değildir."
7. Q-12: liste dizgelerinin envanter anahtarlarına bağlı olduğu ve 6:1'deki ışık lemmalarının (ٱلظُّلُمَٰت / ٱلنُّور) bilerek liste dışında bırakıldığı not edilir. Bu lemmalar uç kaydında yine görünür.
