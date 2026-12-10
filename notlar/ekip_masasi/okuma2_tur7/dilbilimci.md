# Tur 7 — dilbilimci: dış bağlam kolu (dinler tarihi, siyer, dünya tarihi, antropoloji)

Dayanak: md. 84b ("her tanım kuran a dayalı"), md. 85b (Diyanet karşılaştırma kolu), md. 85i ("eşleştirme değil ama karşılaştırma"),
md. 94a (lemma + `anlam_no`), md. 94c (konkordans), md. 97b (dış araç yalnız aday üretir, `dis_arac`), md. 99a (kilit → klasik → bilim sırası),
md. 100a (`klasik_anlam`, tefsir + lügat). Şema 1.1.2 §0, §3. Bu kart ölçüm yapmaz; ayet metinleri `veri/kuran_veri.json`'dan alındı, sayım yok.

**Kısa yanıt:** Evet, faydalı olur; ama yalnız **okuma kilitlendikten sonra, ayrı dosyada** ve dış bağlamın sözcük anlamına ne yaptığı ayrıca
kodlanırsa. Dil açısından asıl risk "yanlış bilgi" değil, **sessiz daraltma**dır: siyer bir genel sözcüğü bir kişiye, etimoloji bir Kur'an
kavramını kaynak dildeki anlamına bağlar. Bu yüzden dış bağlamı anlam üzerindeki etkisine göre üç sınıfa ayırmayı öneriyorum.

```
KART dilbilimci-1   (tur 7)
Fikir          : Dış bağlamı konusuna göre değil, sözcük anlamına etkisine göre sınıfla: S0 yalnız karşılaştırma · S1 daraltma ·
                 S2 yer değiştirme (etimoloji). Kör okuyucu hiçbirini görmez; S1 ve S2 yalnız "fark kaydı" olarak girer.
Alan / kavram  : anlambilim (gönderge çözümü, anlam daralması), tarihsel sözlükbilim (alıntı sözcük), etimoloji yanılgısı.
İşlemsel tanım : Yeni yan dosya `karsilastirma/dis_baglam.jsonl` (md. 85i dosyasının kardeşi). Satır: `kavram_id` (lemma, md. 94a) ya da
                 token aralığı · `dis_tur` {dinler_tarihi, siyer_esbab, dunya_tarihi, antropoloji, alinti_sozcuk} · `etki` {S0, S1, S2}
                 · `kuran_ici_tanim_sha` (kilitli kaydın SHA'sı) · `dis_kaynak` + `dogrulama` (`bellekten_dogrulanmadi` varsayılan)
                 · `benzemeyen_yanlar` ≥ 2 · sabit etiket "karşılaştırma — eşleştirme değil".
                 S0 örnekleri (anlam değişmez, karşılaştırma değerli): kıssa özel adları; ذِى ٱلْقَرْنَيْنِ (18:83) dış kimlik
                   önerileri; عُزَيْرٌ (9:30), ٱلصَّٰبِـِٔينَ (2:62) grup kimlikleri — metin içi tanım yalnız "kim, kiminle birlikte sayılıyor".
                 S1 örnekleri (siyer göndergeyi daraltır): ٱلْأَعْمَىٰ (80:2) → tek kişi; لِصَٰحِبِهِۦ (9:40) → adı verilen sahabe;
                   ٱلْمَسْجِدِ ٱلْأَقْصَا (17:1) → belirli şehir; ٱلْكَوْثَرَ (108:1) → havuz / nehir (çalışma meali "Kevser'i" diye özel ad
                   yaparak sözcük anlamını gizliyor); أَبِى لَهَبٍ (111:1) künye mi tasvir mi. Karşı örnek: 33:37'de
                   لِلَّذِىٓ أَنْعَمَ ٱللَّهُ عَلَيْهِ göndergesini metnin kendisi زَيْدٌ ile çözer — dış bağlam gerekmez.
                 S2 örnekleri (etimoloji anlam önerir): حَنِيفًا (3:67, 2:135) — kaynak dildeki olumsuz anlamın tersine metin içi tanım
                   olumsuz tanımla kurulur (ne يَهُودِيًّا ne نَصْرَانِيًّا, مُشْرِكِينَ'den değil); ٱلْفُرْقَانَ (25:1) "ayırıcı" ↔
                   alıntı kökenli "kurtuluş" önerisi; ayrıca صلاة, زكاة, سكينة, ملكوت, جهنم, فردوس türü alıntı adayları.
Kontrol        : Kural: S1 / S2 bilgisi `gonderge`, `karsilik`, `anlam_no`, `kavram_bag` alanlarına HİÇ yazılmaz; şemadaki
                 `gonderge: metin_disi` değeri metin dışı göndergeyi işaretler ama doldurmaz. `morph_duzeltme` ve lemma / kök kararları
                 dış tarih gerekçesiyle değişmez (yalnız Arapça dilbilgisi gerekçesi). Alıntı sözcük katmanı lemma düzeyinde
                 `alinti_aday` olarak, kaynak (klasik mu'arrab eserleri + modern alıntı sözlüğü) gelene dek `bellekten_dogrulanmadi`.
Null model     : bu kart sınıflama; test yok.
Etiket         : tasarım önerisi; örnekler okurken fark edildi (Okuma 1 bilgisi), sayılmadı.
Ne kanıtlamaz  : S0 / S1 / S2 sınıfı bir dış bilginin doğru ya da yanlış olduğunu söylemez; S2'de alıntı kökeni Kur'an'daki anlamı
                 belirlemez (etimoloji yanılgısı) ve metin içi tanımın "kaynağı düzelttiği" de söylenemez.
Maliyet        : yeni yan dosya + doğrulayıcı kuralı (S1 / S2 içeriği okuma alanlarında aranır); dış kaynak seçimi Seviye 3.
```

```
KART dilbilimci-2   (tur 7)
Fikir          : "Dış bağlam anlamı sızdırıyor mu" ölçülebilir olsun: (A) Diyanet mealinde Arapça tokena hizalanmayan ekler,
                 (B) antropolojik kategorilerin Kur'an içi kavram grafında küme olup olmadığı, (C) kör tanım ↔ dış-bağlamlı tanım fark kodu.
Alan / kavram  : çeviri bilimi (açımlama / ekleme), antropolojide emik ↔ etik kategori ayrımı.
İşlemsel tanım : (A) md. 85b Diyanet dosyası gelince `meal_hiza` aynı kuralla Diyanet'e uygulanır; hizasız parçalar (parantez içi
                   dahil) içinde özel ad, yer, zaman ya da kişi taşıyanlar "meal sızıntısı" olarak sayılır (betimleyici; dosya depoda yok).
                 (B) Antropolog kategori → lemma listesini Okuma 2 kayıtlarını GÖRMEDEN yazar, SHA ile donar (ör. kurban: قُرْبَان 3:183,
                   5:27 + kurbanlık / kesim lemmaları; soy-onur: 49:13 شُعُوبًا وَقَبَآئِلَ … أَكْرَمَكُمْ … أَتْقَىٰكُمْ; akrabalık: 25:54
                   نَسَبًا وَصِهْرًا; hediye: 27:35 بِهَدِيَّةٍ). Ölçü: liste içi `kavram_bag` kenar yoğunluğu ↔ eşleşik rastgele lemma
                   kümeleri. Metin içi tanım kendi çizgisini çekebilir: 22:37 لَن يَنَالَ ٱللَّهَ لُحُومُهَا … وَلَٰكِن يَنَالُهُ ٱلتَّقْوَىٰ
                   kurbanı olumsuz tanımla, 49:13 kabile-onur ilişkisini لِتَعَارَفُوٓا۟ ile tanımlar — kategori bunu ezmemeli.
                 (C) Kilitli Kur'an içi tanım + dış bağlam yazarının tanımı → iki kör kodlayıcı `sizinti` {yok, daraltma, genisletme,
                   yer_degistirme, celiski} kodlar; κ raporlanır (md. 101b bantları).
Kontrol        : (B) kategori listesi ve rastgele küme havuzu ölçümden önce donar (havuz: matematikçi-1 E kuralı emsali).
Null model     : (B) sıklık ve sınıf eşli rastgele lemma kümeleri; küme büyüklüğü sabit.
Etiket         : tasarım; ölçüm yok. Ön-kayıt ve gerçek koşu Okuma 2 kavram grafı donduktan sonra (Evre 5).
Ne kanıtlamaz  : (A) yüksek sızıntı Diyanet'in "yanlış" olduğunu göstermez, açımlama bir çeviri tercihidir. (B) düşük bağlılık
                 kategorinin Kur'an'a yabancı olduğunu kanıtlamaz; `kavram_bag` okuyucu yargısı taşır ve tek dil modeli ailesindendir.
                 Hiçbiri Kur'an'a özgülük kurmaz (md. 53d).
Maliyet        : (A) Diyanet dosyası (kullanıcı yükler) + var olan hiza betiği; (B) küçük betik; (C) iki kör kodlayıcı turu.
```

```
KART dilbilimci-3   (tur 7)
Fikir          : Dinler tarihçisinin karşılaştırma birimi ayet değil "motif + söz aktarımı" olsun ve önce metnin KENDİSİNİN dış metne
                 işaret ettiği yerlerden başlasın.
Alan / kavram  : metinlerarasılık; anlatı çözümlemesi (aktör rolü, konuşan, alıntı derinliği).
İşlemsel tanım : Küme 1 (metin içi atıf işaretli, karşılaştırma metne çapalı): 21:105 كَتَبْنَا فِى ٱلزَّبُورِ …; 5:32 كَتَبْنَا عَلَىٰ بَنِىٓ
                   إِسْرَٰٓءِيلَ …; 53:36–37 ve 87:18–19 (önceki sahifeler). Küme 2 (kıssa blokları): 12 (Yûsuf, bütünlü), 18:9–26 ve 18:83–98,
                   19:16–34 + 3:35–47, 5:27–32. Birim: motif satırı = Okuma 2 anlatı alanlarından (`konusan`, `muhatap`, `aktor_rol`,
                   `alinti_derinlik`, `sahne`) türetilir; dış metinle fark kodu {eklenen, atlanan, konuşanı değişen, yeniden çerçevelenen}.
                 Dilbilimsel katkı: söz kimin ağzında, hangi kipte (soru / emir / yemin), hangi bağlaçla bağlanmış (`baglac_islev`).
                 Zaman çizelgesi: 30:2–3 غُلِبَتِ ٱلرُّومُ … سَيَغْلِبُونَ tarihlemesi fiillerin etken / edilgen okunuşuna bağlıdır
                   (başka okuyuş bildirilir; en-Neşr'den doğrulanmadı, bellekten) → tarih eşlemesi kıraat bayrağından önce yapılmaz.
                 Siyer / esbâb döngüselliği: rivayet ayetin kendi sözcüklerini taşıyorsa (80:1–2 ٱلْأَعْمَىٰ → kişi) bilgi bağımsız tanık
                   sayılmaz; örtüşme kodu `ayetten_turemis_olabilir` (metin tarihçiyle ortak).
Kontrol        : Yasak ifade listesi (md. 99a / DN3 C-9 emsali) + "aldı, kopyaladı, düzeltti, etkilendi, kaynağı". Kıssa dışı eşleşik
                 blok (aynı uzunlukta öğüt / hüküm bloğu) aynı motif şemasıyla kodlanır: şema her bloğa "paralel" üretiyorsa birim gevşektir.
Null model     : yok (betimleme); ileride yalnız ön-kayıtla.
Etiket         : tasarım; örnekler okurken fark edildi.
Ne kanıtlamaz  : paralellik etkilenme yönünü, kaynağı ya da tarihi göstermez; farklılık da "düzeltme" iddiası kurmaz.
Maliyet        : yeni üye (dinler tarihçisi) + dış metin künyeleri (Seviye 3); anlatı alanları Okuma 2'den hazır gelir.
```

**Önerilen yer ve körlük.** Evre 0–1: yalnız şemaya `dis_baglam.jsonl` biçimi ve doğrulayıcı kuralı (S1 / S2 içeriği okuma alanlarında
bulunursa hata) eklenir; antropolog kategori listesi okumadan ÖNCE donar. Evre 2–3: kör okuyucu dış bağlamın hiçbirini görmez; pilotta yalnız biçim
denetimi. Sûre kilidinden sonra sıra md. 99a gibi: kilit → dilbilimci (`alinti_aday`, S sınıfı) → dış bağlam uzmanı (`kuran_ici_tanim_sha` ile)
→ denetçi. Asıl ölçüler (kart 2 B, C) Evre 4–5'te, kavram grafı donduktan sonra. Dış bağlamı yazan uzman aynı sûrenin Kur'an içi tanım okuyucusu olamaz.

**Yeni üye (Seviye 3; kullanıcıya):** (a) bir kalıcı üye — **dinler tarihçisi** (kıssa paralelleri, Ehl-i kitap terimleri, Geç Antik
dünya tarihi bağlamı); siyer / esbâb metin tarihçisine eklenir (nüzul zaten onda, md. 85l); antropolog tek seferlik danışman (yalnız kategori
listesi) · (b) iki kalıcı üye: dinler tarihçisi + antropolog · (c) yeni üye yok, alıntı sözcük katmanı dilbilimcide, geri kalanı Okuma 2'den
sonra. **Eğilimim (a):** antropoloji ölçülebilir katkısını tek bir donmuş listeyle verir; kalıcı üye olursa kategorileri okuma sözlüğüne
taşıma riski artar. Dünya tarihi için ayrı üye gerekmiyor.

**Ne kanıtlamaz (bütün kartlar):** Dış bağlam kolu Kur'an içi tanımı doğrulamaz ya da çürütmez; paralellik etkilenme, farklılık "özgünlük"
göstermez; hiçbir sonuç Kur'an'a özgülük kurmaz (md. 53d).
