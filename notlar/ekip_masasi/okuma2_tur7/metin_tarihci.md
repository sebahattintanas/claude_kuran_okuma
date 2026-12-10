# Okuma 2, tur 7 — `metin_tarihci` kartları (dış bağlam kolu: siyer, nüzul, kıssa paralelleri)

2026-12-10 (Mercek Oturum 25). Bu kartlar öneridir, karar içermez. Kur'an üzerinde ölçüm yapılmadı. Yalnız `veri/kuran_veri.json` içinde kartlarda
anılan 13 ayetin adresi doğrulandı (30:2, 3:123, 9:25, 33:13, 33:20, 33:37, 48:18, 105:1, 106:1, 111:1, 8:41, 59:2, 9:40; aranırken bulundu, sonuç iddiası yok).
Ölüm tarihleri ve eser bilgileri **bellekten, doğrulanmadı** (`kaynak_durumu: bellekten`); hiçbiri kayda kaynak gösterilmeden girmez.
Dayanak: md. 53d, 84b, 85e / 85i / 85l, 92a, 96a–b, 99a. Pilot sûre 37 örnek olarak kullanılmadı.

```
KART metin_tarihci-T7-1   (tur 7)
Fikir          : Dış kaynaklar tek "tarih" kutusuna konmaz; her kaynak Kur'an'a bağımlılık derecesiyle (D0–D3) sınıflanır. Döngüsellik bu sınıfla kayıtta görünür ve ölçülür.
Alan / kavram  : metin tarihi, kaynak eleştirisi: bağımsız tanık ile yoruma bağlı (türev) gelenek ayrımı
İşlemsel tanım : `tablolar/dis_kaynak_kunye.json` (yeni, Seviye 3 dış kaynak). Kaynak başına: ad, tür, yazıya geçiş tarihi (aralık + belirsizlik), baskı, sayfa, D sınıfı, ölçüt listesi.
                 D0 = Kur'an'a hiç değinmeyen ya da ondan önceki dış tanık: Bizans / Süryani / Ermeni kroniği, yazıt, papirüs, kıssa için Tevrat, İncil, Mişna, apokrif.
                 D1 = İslam geleneği içinde, ayet anmadan olay aktaran rivayet (ör. megâzî olay listesi, tarih sırası).
                 D2 = ayet alıntısı çevresinde kurulmuş anlatı: İbn İshak (ö. ~150/767; asıl eser kayıp, İbn Hişâm (ö. ~218/833) tahririyle elde), Vâkıdî (ö. ~207/823) Megâzî, Taberî (ö. 310/923) tefsir ve tarih içi rivayetler.
                 D3 = ayetten başlayan derleme: esbâb-ı nüzûl (Vâhidî, ö. ~468/1076), rivayet nüzul listeleri (İbn Abbas'a, Câbir b. Zeyd'e nispet edilenler), 1924 Kahire baskısı başlıkları (bu listelere dayandığı söylenir).
                 Nöldeke–Schwally, Blachère, Bell ve stilometrik sıralar (ör. Sadeghi; künye doğrulanacak) ayrı bayrak alır: `olcut_ustlup: evet`. Bu sıralar kısmen üslup ve ayet uzunluğundan kurulmuştur. Okuma 2'nin üslup ve ritim alanlarıyla karşılaştırılırsa döngüseldir.
                 Bir kaynağın D sınıfı rivayet başına değişebilir. Aynı eser içinde D1 ve D2 rivayet bulunur. Sınıf eser başına değil, rivayet başına verilir.
                 Tarihleme yönü de kayda girer: bazı "paralel" metinler Kur'an'dan sonradır (ör. Pirkê de-Rabbi Eliezer, genelde İslam sonrası tarihlenir). Bunlar D0 sayılmaz, `yon: belirsiz / sonra` etiketi alır.
Kontrol        : Allah merkezi ile karşılaştırma uygulanmaz (merkez ölçüsü değil). Kontrol, esbâb yoğunluğudur: aynı D3 kaynağın rastgele ayetlere de "sebep" verme oranı.
                 Örnek: Vâhidî'de sebebi olan ayet oranı. Bu oran eşleşmenin bilgi değerini değil, kaynağın kapsama alışkanlığını gösterir.
Null model     : Şimdi yok (test önerilmiyor). İleride: aynı D sınıfı içinde olay tarihlerinin ayet kümeleri arasında permütasyonu. D2 ve D3 kolları ayrı raporlanır, birleştirilmez.
Etiket         : okurken fark edildi (tur 1 kartı §5: `nuzul.json` bellekten; bu turda kapsam genişledi)
Ne kanıtlamaz  : D2 ve D3 kaynakla "uyuşma" bağımsız doğrulama değildir. Kaynak ayeti zaten okumuştur. Uyuşmazlık da metnin yanlış olduğunu göstermez.
                 D0 paralel (ör. 5:32 ile Mişna Sanhedrin 4:5; 18. sûre ile Efes'in Yedi Uyurları) yalnız "benzer anlatı önceden dolaşımdaydı" der. Alıntı yönünü, aracıyı, kaynağı ya da özgünlüğü göstermez (md. 53d sınırı sürer).
Maliyet        : Yeni künye dosyası ve dış kaynak yükleme (kullanıcı; ağ kapalı). Betik yok. Rivayet başına sınıflama el işidir, iki okuyucu ister.
Yanıtlar       :
```

```
KART metin_tarihci-T7-2   (tur 7)
Fikir          : Ayet ile dış olay eşlemesi üç gönderme türüyle tanımlanır (A metinde adlı, B metinde tarifli, C yalnız gelenekte). Okuyucuya hiç verilmeyen, okuma kilitlendikten sonra açılan ayrı bir kayıtta tutulur.
Alan / kavram  : metin tarihi, gönderge türü; md. 99a'daki kozmoloji "karşılaştırma, eşleştirme değil" kaydının tarih ikizi
İşlemsel tanım : `dis_esleme.jsonl` satırı: `esleme_id`, `aralik` (s:a–s:a), `gonderme` {A, B, C}, `olay`, `tanik[]` {kaynak, sayfa, D sınıfı, tarih aralığı}, `guven` {yüksek, orta, düşük, çelişkili}, `gelenek{}` (çoklu kol), `kiraat_bagimli` (bool), `seçilmeyen_gorus[]`.
                 A = metinde özel ad ya da olay adı var: 30:2 الروم, 3:123 بدر, 9:25 حنين, 33:13 يثرب, 33:20 الأحزاب, 105:1 الفيل, 106:1 قريش, 111:1 أبي لهب, 33:37 زيد.
                     A seçimi donmuş özel ad lemma listesiyle betikle yapılır. Bu yüzden md. 84b'ye uyar: tespit Kur'an'a dayanır, yalnız tarih dışarıdan gelir.
                 B = ad yok, metin içi tarif var. Ör. 8:41 يوم الفرقان, 48:18 ağaç altında bey'at, 59:2 "ehl-i kitaptan inkâr edenler", 9:40 mağara. Bağlantıyı yalnız gelenek kurar, bu yüzden `guven` en çok orta.
                 C = metinde işaret yok, bağlantı yalnız esbâbda. Ayrı tutulur, A/B sayımlarına girmez.
                 Kıraat kesişimi (benim alanım): 30:2–4'te غَلَبَتِ / سَيُغْلَبُونَ okuyuşu aktarılır (bellekten; muhtemelen şâz, on kıraat dışı, doğrulanmadı). Bu okuyuşta olayın yönü ve tarihi değişir, `kiraat_bagimli: evet` olur. Kaynak en-Neşr ve şâz derlemeleri (md. 87b hattı).
                 Mekkî / Medenî ve nüzul sırası aynı satıra gelenek kolu olarak girer. Tek "doğru" seçilmez. Ör. 13, 55, 76, 98, 99'un sınıfı geleneklere göre değişir; `nuzul.json` bunları Medenî yazıyor ve hâlâ doğrulanmamış. Ayet istisnaları ("şu ayetler hariç") ayrı alandır.
Kontrol        : B ve C satırlarında aynı olaya başka gelenekte bağlanan ayetlerin sayısı (çoklu sebep oranı). Rastgele ayet kümesinde aynı D3 kaynağın eşleme oranı.
Null model     : Okuma 2'de yok. Ölçüme ancak ayrı ön-kayıtla girer (kota: en çok 2 açık ön-kayıt).
Etiket         : aranırken bulundu (adres doğrulaması bu tur yapıldı)
Ne kanıtlamaz  : A eşlemesi yalnız metnin bir adı andığını kaydeder. Olayın o ayetle aynı anda olduğunu ya da ayetin olaydan sonra/önce indiğini göstermez.
                 30:2–4 gibi "öngörü" okumaları bu kayıttan çıkarılamaz. Tarihleme dış kaynaktan, okuyuş kıraatten gelir; ikisi de metnin dışındadır. Tarih çizelgesi yorum için bağlamdır, kanıt değildir.
Körlük / evre  : Evre 0–3: okuyucu paketlerine hiçbir dış bağlam girmez. Dosya izin listesinde yok, yasak desenlere olay ve sebep adları eklenir.
                 Evre 1'de yalnız künye ve özel ad listesi donar. Evre 3'te kayıt kilitlendikten sonra (md. 99a sırası) dilbilimci ve tarih uzmanı satırları doldurur, denetçi tarar.
                 Evre 4'te körlük açılırken ayrı dosya olarak kalır. Evre 5'te "anlatı haritası × zaman çizelgesi" ayrı ürün olur.
                 md. 85l gereği nüzul alanı Okuma 2'de boş kalır. Bu kart onu değiştirmez.
Maliyet        : A betiği küçük (donmuş lemma listesi). B ve C el işi, dış kaynak ister (Seviye 3).
Yanıtlar       :
```

```
KART metin_tarihci-T7-3   (tur 7)
Fikir          : Nüzul ve Mekkî / Medenî kolları ile kıraat × olay kesişimi metin tarihçide kalır. Siyer / İslam tarihi ile dinler tarihi (kıssa paralelleri) için iki ayrı yeni üye önerilir.
                 Antropoloji ve dünya tarihi bu ikisinin içinde kalır, ayrı üye gerekmez.
Alan / kavram  : iş bölümü; kaynak uzmanlığı ile çıkar çatışması
İşlemsel tanım : (1) `metin_tarihci` görev genişlemesi (rol kartı güncellemesi, usul): nüzul paralel tabloları, `dis_kaynak_kunye.json` D sınıflaması, `kiraat_bagimli` alanı.
                 (2) Yeni üye `tarih_siyer` (Seviye 3): megâzî, tarih ve D0 Bizans / Sâsânî tanıkları, `dis_esleme` A/B/C satırları, zaman çizelgesi.
                 (3) Yeni üye `dinler_tarihci` (Seviye 3): Tevrat, İncil, Talmud, Midraş, apokrif ve Süryani paralelleri. Her paralel için metin + tarihleme + yön (önce / sonra / belirsiz) + farklar satırı (md. 99a biçimi).
                 Ayrım gerekçesi: siyer ile dinler tarihinin kaynak dilleri, tarihleme sorunları ve döngüsellik türleri farklıdır. İkisi de kör okuyucu olamaz (Kur'an'ı ve geleneği bilir), yalnız kilit sonrası çalışır.
Kontrol        : Her yeni üyenin satırları denetçinin örneklem denetiminden geçer. Çoklu gelenek kolu zorunludur. Tek kaynaklı satır `guven: düşük` alır.
Null model     : uygulanmaz (iş bölümü kartı)
Etiket         : okurken fark edildi
Ne kanıtlamaz  : Üye eklemek kaynakların güvenilirliğini artırmaz. Ajan üyenin tarih ve künye bilgisi bellekten gelir ve dosyayla doğrulanana dek `bellekten_dogrulanmadi` kalır (md. 100a / 100b emsali).
Maliyet        : İki rol kartı (yönetici yazar), dış kaynak dosyaları (kullanıcı yükler). Okuma 2 takvimine etkisi yok, çünkü iş kilit sonrasındadır.
Yanıtlar       :
```

**Kullanıcıya gidebilecek sorular (KUYRUK adayları, karar değil):**
1. Dış bağlam kolu (`dis_esleme`) Okuma 2'ye kilit sonrası ayrı kayıt olarak girsin mi? Seçenekler: (a) evet, A/B/C + D0–D3 · (b) yalnız A (metinde adlı) · (c) kontrol korpusu sonrasına.
2. Yeni üyeler: (a) `tarih_siyer` + `dinler_tarihci` · (b) tek "tarih" üyesi · (c) metin tarihçinin görevi genişler, yeni üye yok.
3. Dış kaynak listesi (Seviye 3): İbn Hişâm, Vâkıdî, Vâhidî baskıları, Nöldeke–Schwally ve bir kıssa paralelleri derlemesi. Dosyaları kullanıcı yükler.
