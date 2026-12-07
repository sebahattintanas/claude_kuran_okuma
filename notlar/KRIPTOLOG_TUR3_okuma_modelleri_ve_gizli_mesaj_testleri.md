# Kriptolog — Tur 3 (2026-12-06): okuma modelleri ve "gizli mesaj" testleri

Ayrı görev (yöneticiden bağımsız). Bu belge **öneridir, bulgu değildir.** Hiçbir test ve hiçbir model gerçek korpus
üzerinde koşulmadı. Yapılan sayımlar yalnız betimleyici envanterdir (§3.3'te çatallarıyla yazıldı). Bütün sonuçlar
ileride koşulursa **"Kur'an içi"** etiketi taşır (KARARLAR md. 53d). Ekip kartları T2'nin 1040 paydasına girmez (md. 58b).

Numaralandırma: kayıtta "kriptolog K-2" = hitap merkezli okuma (md. 60, kapanış notu 4). K-1 kayıtta açıkça yok
(büyük olasılıkla H1-k2 / tur 1–2 rastgele anahtar önerisi). Bu tur **K-3, K-4, K-5** kullanır.

---

## 0. Yönetici özeti

1. **Okuma modelleri:** Üç kart öneriyorum. Öncelik sırası: **K-3** (merkezi önceden seçmeyen, her merkeze aynı
   rastgele-anahtar kolunu uygulayan okuma motoru) → **K-4** (konuşan / iltifât / edim merkezli söylem okuması) → **K-5** (aktör izleri / kıssa merkezli okuma).
   K-4 ve K-5 hazır defter alanlarından üretilir, K-3 yeni betik ister ama öteki bütün merkezlerin (lafız, Rab, hitap K-2) ortak kontrol koludur.
2. Kart olmayan 13 model "katalog" satırı olarak §1.4'te. Nüzul sırası modeli `tablolar/nuzul.json` **bellekten yazıldığı** için doğrulanmadan kurulamaz.
3. **Gizli mesaj sorusunun genel cevabı:** "Metinde gizli mesaj var mı?" sorusu genel hâliyle **test edilemez**. Her metin, uygun seçilmiş bir anahtarla
   istenen her mesaja dönüştürülebilir (tek kullanımlık anahtar mantığı). Test ancak **önceden sabitlenmiş bir şema ailesi** (anahtar uzayı) için
   yapılır; sonuç da yalnız o aile için geçerlidir.
4. Literatürde kabul gören çerçeve: (i) yüzey istatistiklerinin doğal dil profiline uyup uymadığını **eşleşmiş kontrol korpusu** ve **yüzey-koruyan
   sahte metinlerle** (surrogate) karşılaştırmak; (ii) bulunan sapmayı ön-kayıtlı ve çoklu test düzeltmeli bir şema testine çevirmek.
5. En önemli 5 test: koşullu entropi ve karıştırma farkı (T4), periyot / otokorelasyon (T3), konumsal anahtar sözcük entropisi ve kümelenme (T7),
   kayan pencere yerel anomali taraması (T15), sıkıştırma tabanlı karşılaştırma (T5). Hepsi önce **yapay enjeksiyonla güç ölçümü** ister.
6. **Önerilmeyenler:** NIST / TestU01 bataryasını doğal metne uygulamak (anlamsız: kesin "rastgele değil" çıkar), ELS ("İncil kodu") taraması, "19" türü
   sayı çakışması avcılığı. Bunların usul dersleri (§2.4) proje kurallarına zaten yazılı.
7. Kullanıcı kararı bekleyen 7 soru §4'te. En kritikleri: kart onayı, test programının ayrı aile olarak açılması, alfabe / birim / metin tabanı seçimi (Seviye 3).

---

## 1. Okuma modelleri

### 1.1 Ortak çerçeve: "merkez" nedir, nasıl sınanır

Lafız merkezli okuma bir **merkez** (اللَّه lafzı), bir **birim** (ayet / kelime / aralık), bir **yön** (mushaf sırası) ve **katmanlar**
(›, ◇, ▽, esmâ) seçer. Alternatif bir model bu dört seçimden en az birini değiştirir. Kriptolog kuralı her model için aynıdır:
**merkezi rastgele bir anahtarla değiştir, aynı yapı çıkıyor mu bak.** H1 kontrolünün sonucu (md. 60: "Rab'a özgü olarak ayırt edilemedi;
sûrelerin söz dağarcığı farkıyla uyumlu") bu kuralın neden zorunlu olduğunu gösterdi: sûre düzeyi yayılım, merkezin kendisinden
değil, sûrelerin söz dağarcığı farkından geliyor olabilir.

Rastgele anahtar havuzu (EKIP_MASASI açık madde 2'ye öneri): yalnız sıklık bandı (¼×–4×) havuzu çoğunlukla edat getiriyor. Önerim
**üç boyutlu eşleştirme**: (a) aynı ana sözcük türü (morph `N`/`V`/`P`; PN için PN), (b) ayet-varlık sayısı ±%25, (c) yayılım ölçüsü
`tablolar/kok_profil.json` → `dagilim.DP` (Gries DP; dosyada var) ±0,05. Eşleşen küme K < 20 ise bant mekanik olarak genişler; genişletme
kuralı koşudan önce yazılır.

### 1.2 Kartlar (öncelik sırasıyla)

```
KRİPTOLOG ÖNERİSİ K-3   (tur 3; öncelik 1)
Fikir          : Merkezi önceden seçmeyen okuma motoru: aynı ölçüler her aday merkez için hesaplanır;
                 lafız, Rab, hitap (K-2), aktörler ve eşleşmiş rastgele lemmalar AYNI tabloda sıralanır.
                 Okuyucuya "merkez" bir seçim değil, bir dağılım içindeki konum olarak gösterilir.
Merkez / katman: Merkez = değişken (lemma / kök / bayrak kümesi). Katman = "merkez sırası" katmanı:
                 her merkez için ölçü + aynı ölçünün eşleşmiş rastgele merkez dağılımındaki yüzdeliği.
İşlemsel tanım : Girdi: veri/morph.txt (LEM:, ROOT:, POS; 130.030 segment / 77.429 kelime), tablolar/kok_envanteri.json
                 (ayet_sayisi, lemmalar), tablolar/kok_profil.json (dagilim.DP), ciktilar/defter.json (k, A, R, nuz, tip),
                 tablolar/rab_gonderge.json, tablolar/lafiz_vokatif.json (اللَّهُمَّ 5 token; ayrı bayrak).
                 Ölçü ailesi (önceden 3 ile sınırlı): (1) sûre düzeyi fazla-yayılım (H1'in ağırlıklı varyans
                 istatistiği, esma_h14.py içe aktarılarak), (2) ayet içi birlikte-geçiş ağında derece-düzeltilmiş
                 merkezlilik (lemma × lemma, aynı ayet; derece null'una göre artık), (3) ardışık geçişler arası
                 aralık dağılımının kümelenmesi (Altmann 2009 tipi Weibull β; Poisson null).
                 Yeni betik: betikler/kesif/kriptolog/merkez_motoru.py (önerilen ad; yazılmadı).
Kontrol        : (1) Allah merkezi aynı ölçüyle; (2) üç boyutlu eşleşmiş rastgele lemma kümesi (§1.1);
                 (3) sık edat kümesi (negatif kontrol: "yapı" edatta da çıkıyorsa ölçü sözcüğün anlamını ölçmüyor).
Null model     : (a) sûre etiketi korunarak ayetler arası lemma permütasyonu (lemma sıklığı + ayet uzunluğu korunur);
                 (b) ağ ölçüsü için konfigürasyon modeli (derece dizisi korunur); (c) konum-eşli null (README ilkesi:
                 lafız yoğunluğu ilk yarıda ~1,46 kat).
Etiket         : Fikir rol kartının "ağ merkezli" yönünden ve H1 kontrolü sonucundan (md. 60) geldi; hiçbir değer
                 hesaplanmadı. Etiket: "aranırken bulundu" değil, "tasarım önerisi; koşu yok".
Çatal sayısı   : Bu karta gelmeden 16 model düşünüldü (§1.4 katalog + K-4 + K-5); ölçü ailesi 7 adaydan 3'e indirildi
                 (atılanlar: PageRank, betweenness, öz-vektör, karşılıklı bilgi — hepsi sıklıkla aşırı ilişkili).
Ne kanıtlamaz  : Lafız eşleşmiş dağılımın üst ucunda çıksa bile "metnin merkezi Allah'tır" denemez; denebilecek olan
                 "bu üç ölçüde lafız, eşleşmiş lemmalardan ayırt edilir"dir. Kur'an'a özgülük için kontrol korpusu şart (md. 53d).
                 Alt uçta çıkması da "merkez değildir" demek değildir; ölçülerin kapsamı dardır.
Maliyet        : Yeni betik (orta). H1-k2 ön-kaydıyla örtüşür: H1-k2 bu motorun tek ölçülü özel hâli sayılabilir →
                 kota için öneri: H1-k2 ile BİRLEŞTİRİLSİN (tek açık ön-kayıt). Körlük: H1 kontrolünün K = 38 sonucu ve
                 ناس'ın R üstündeki konumu biliniyor → ön-kayda "körlük kısmen bozuk" notu (md. 60a usulü).
```

```
KRİPTOLOG ÖNERİSİ K-4   (tur 3; öncelik 2)
Fikir          : Konuşan merkezli (söylem) okuma: her ayet "kim konuşuyor (şahıs), hangi kipte (edim), önceki ayete göre
                 ses değişti mi (iltifât)" üçlüsüyle okunur; okuyucuya metin bir "ses haritası" olarak gösterilir.
                 K-2 (hitap = muhatap merkezi) ile birlikte konuşma durumunun iki ucunu kapatır.
Merkez / katman: Merkez = şahıs geçişi (iltifât, الالتفات "yön değiştirme"). Katmanlar: baskın şahıs, edim sınıfı, Tanrısal 1P işareti.
İşlemsel tanım : ciktilar/defter.json alanları (hepsi mevcut, doluluk betimleyici): sah {etiket: adet} 5884/6236 dolu,
                 sahset 5884, bask 5884, ilt 328 ayette 1, ilt_yon 328, edim 6236 (haber / emir / soru / şart / nida…),
                 kip 4085. Tanrısal birinci çoğul: tablolar/p1_isaret.json (KARARLAR md. 45–47).
                 Belirsiz şahıs: tablolar/belirsiz_sahis_tevellev.json (md. 55i; iki yönlü duyarlılık).
                 Üretim: defter4.py zaten üretmiş; okuyucu katmanı için yalnız görselleştirme betiği (sunum/ altında, web_tasarimci).
                 Ölçü (tek birincil, önceden): iltifât ayetlerinin sûre içi konumu ile anlatı sınırları arasındaki eşleşme
                 DEĞİL (anlatı sınırı tanımı el kararı ister → döngüsel). Öneri: iltifât yoğunluğunun edim geçişiyle
                 birlikte olma oranı (ilt=1 ayetlerde edim önceki ayetten farklı mı).
Kontrol        : (1) lafız merkezi: lafız taşıyan ayetlerde iltifât oranı vs taşımayanlar (betimleme);
                 (2) rastgele anahtar: iltifât bayrağı yerine aynı sayıda rastgele sûre-içi konum (sûre başına sayı korunur).
Null model     : Sûre içi dairesel kaydırma (iltifât dizisinin yerel yapısını korur) + şahıs dizisini birinci derece
                 geçişleri koruyarak karıştırma (Altschul–Erickson tipi; md. 57(3)'te zaten kullanılan aile).
Etiket         : Rol kartındaki yön listesinden; defterde hazır. Hiçbir değer hesaplanmadı; ilt_yon ve edim alanlarının
                 marjinal sayımları envanter sırasında GÖRÜLDÜ (körlük notu ön-kayda girer).
Çatal sayısı   : 16 model içinden 2. sıraya; ölçü için 3 aday düşünüldü (anlatı sınırı — döngüsel olduğu için atıldı;
                 iltifât × esmâ — esmâ ön-kayıtlarıyla çakıştığı için atıldı; iltifât × edim — seçildi).
Ne kanıtlamaz  : `ilt` dilbilgisel şahıs kümesinin ayrıklığıdır (defter4.py satır 53–57), konuşanın kimliği DEĞİLDİR. 3. şahıs
                 hem Allah'tan hem insanlardan söz eder; 1P bayrağı ayrı el etiketi ister (p1_isaret). Olumlu sonuç
                 "iltifât bilinçli üslup aracıdır" demez; yalnız "şahıs geçişleri edim geçişleriyle birlikte gelir" der —
                 bu, Arapça söylemin genel özelliği de olabilir (kontrol korpusu).
Maliyet        : Hazır alanlar (düşük). Okuyucu sayfası için web_tasarimci işi. Tek ön-kayıt.
```

```
KRİPTOLOG ÖNERİSİ K-5   (tur 3; öncelik 3)
Fikir          : Aktör izleri okuması: her adlı aktörün (Mûsâ, İbrâhîm, Firavun, İblîs…) metin boyunca rol dizisi
                 (fail → muhatap → konuşan → mecrur…) bir "iz" olarak okunur; merkez Allah değil, kıssanın kişisi.
Merkez / katman: Merkez = aktör (61 aktör). Katman = rol dizisi ve aktörün geçtiği ayetlerde lafız / Rab yoğunluğu.
İşlemsel tanım : tablolar/aktor_tablosu.json (61 aktör; [sûre, ayet, [roller]]), ciktilar/defter.json adli (880 dolu),
                 adli2 (880), rol (880), adsiz (101), adsiz2 (185), mm2 (125); tablolar/adsiz3.json,
                 tablolar/pn_lemma_listesi.json, tablolar/pn_turleri.json, tablolar/iliski_agi.json (dugumler: ad + ayet).
                 Ölçü (tek birincil): aktörün sûreler arası rol dağılımının tutarlılığı (aynı aktörün farklı sûrelerdeki rol
                 profilleri arasındaki Jensen–Shannon ıraksaması), aktörler arası karşılaştırmalı.
Kontrol        : (1) Allah merkezi: aktor_tablosu.json lafzı KAPSAMIYOR (doğrulandı: 61 anahtar arasında اللَّه yok) →
                 lafzın rol profili aynı kuralla morph i'râb'dan yeni betikle türetilir; (2) rastgele anahtar: aynı geçiş
                 sayısına sahip adlı-olmayan isimler (ör. ins, kavm) için rol profili (aynı türetme).
                 Not: 61 anahtar yalnız kişi değil; kavim / topluluk (يَهُود, ثَمُود, رُوم…) ve yer (مَدْيَن, سَبَإ, إِرَم) da var →
                 ana kol pn_turleri.json'daki 'kisi' türüyle sınırlanır, öteki türler duyarlılık.
Null model     : Aktör etiketlerinin, sûre ve rol sayıları korunarak aktörler arasında permütasyonu.
Etiket         : Rol kartındaki "aktör merkezli" yönden. Değer hesaplanmadı.
Çatal sayısı   : 16 model içinden 3. sıraya; ölçü için 2 aday (JS ıraksaması — seçildi; rol geçiş matrisi — veri azlığı nedeniyle atıldı).
Ne kanıtlamaz  : Rol etiketleri morfolojik i'râb'dan otomatik türetilmiştir; "aktörün karakteri tutarlı" gibi anlatı yorumu
                 bu ölçüden çıkmaz. Adsız aktör katmanı eksiktir (YAPILACAKLAR: sûre 27'de 1 → 6 token onarımı) →
                 adsız aktörlü sonuç "kapsam eksik" etiketli. Az geçişli aktörlerde (n < 10) ölçü yalnız betimleme.
Maliyet        : Hazır alanlar + küçük yeni betik (düşük–orta).
```

### 1.3 Kartların birbiriyle ve mevcut işlerle ilişkisi
- K-3, H1-k2 (lafız rastgele anahtar ön-kaydı, bekliyor) ile **aynı aile** olmalı; ayrı açılırsa iki açık ön-kayıt kotasını tek başına doldurur.
- K-4 ve K-2 (hitap) birlikte "söylem durumu" ailesini oluşturur; K-2'nin hitap kuralı (VOC + أَيّ sonrası kelime; `sunum/okuyucu/uret.py` `hitap_kelimeleri`) dilbilimci onayını bekliyor.
- Fâsıla / halka yapı modelleri **kart yapılmadı**: U08 ailesi (md. 57, 65, 66) T2 içinde dondurulmaya gidiyor; ayrı kol ancak U08 koşusundan sonra.
- Lafızdan lafza aralık birimi **zaten denendi** (`notlar/ARALIK_OKUMASI.md`, adaylar 1023–1036, null yok). Yeni öneri: aralık ölçülerine K-3 motorunun rastgele anahtar kolu eklensin (katalog M-9).

### 1.4 Model kataloğu (kart değil; sonraki turlara aday)

| No | Model | Merkez / birim / yön | Kaynak alan (doğrulandı) | Rastgele anahtar kolu / null | Ne kanıtlamaz | Maliyet |
|---|---|---|---|---|---|---|
| M-1 | Rab merkezli + lafız↔Rab geçiş okuması | Rab | `defter.R` (871 dolu), `tablolar/rab_gonderge.json` (976 anahtar) | eşleşik lemma; md. 60 sonucu bu yolu zayıflattı | Rab'a özgü yayılım (md. 60 ile zaten ayırt edilemedi) | hazır |
| M-2 | Hitap merkezli (= K-2) | muhatap | morph VOC (366 segment), `uret.py hitap_kelimeleri` | ناس dahil eşleşik isimler | hitabın "kime" olduğu el kararı ister (harfsiz nidâ رَبَّنَا) | hazır + el listesi |
| M-3 | Edim (söz edimi) merkezli tek katman | emir / soru / şart / nida | `defter.edim` (6236), `defter.kip` | sûre içi dairesel kaydırma | edim etiketi kural tabanlı; belâgat yorumu değil | hazır |
| M-4 | Nüzul sırası okuma (mushaf sırasına karşı) | yön = kronoloji | `defter.nuz` (114 değer), `tablolar/nuzul.json` | sıra permütasyonu; çoklu gelenek (Nöldeke, Blachère, Bazargan, Sadeghi) | **`nuzul.json` "bellekten yazıldı, doğrulanmadı"** (dosyanın kendi uyarısı) → metin_tarihci doğrulaması olmadan kurulamaz | hazır ama kirli |
| M-5 | Ters / iki yönlü okuma (sondan başa) | yön | `ONKAYIT_yon_testi.md` (lafız–taşıyıcı sırası; metin düzeyi ters okuma değil) | düz / ters sıra istatistiğinin permütasyonu | anlam yönü iddiası | lafız kolu yapıldı; metin düzeyi yeni betik |
| M-6 | Halka / simetri (ring composition) | biçim | `defter.sim` (2333 dolu), `betikler/simetri_olcum.py` | blok sırası permütasyonu; elle sınır seçimi = çatal | halka "tasarım" kanıtı değil; sınır seçimi döngüsel | hazır + el |
| M-7 | Fâsıla akış okuması | biçim | `defter.fs`, `kafiye()` (md. 65 medde açığı) | U08 null'ları | U08 ile çakışır — T2 sonrasına | hazır |
| M-8 | Nakarat merkezli | tekrar | `defter.nakarat3` (2260), `tablolar/nakarat*.json` | eşleşmiş n-gram tekrarları | formül yoğunluğu sözlü üslup göstergesi olabilir, tasarım değil | hazır |
| M-9 | Aralık birimi + rastgele anahtar | birim = iki merkez arası | `ARALIK_OKUMASI.md` tanımı | aynı aralık ölçüsü eşleşik lemma çiftleri için | lafza özgülük (kontrolsüz) | küçük betik |
| M-10 | Ses-mora ritim okuması | birim = mora | `kuran_veri.ritim_kod`, `mora` (temiz alanlar) | mora dizisinin sûre içi karıştırması | tilavet geleneği ile yazı farkı (ses ≠ rasm) | hazır |
| M-11 | Hurûf-u mukattaa (الٓمٓ vb.) bağlamı | 29 sûre | `kuran_veri.mukattaa`, md. 65'teki 19 ayet | eşleşmiş sûre kümeleri | **sayı kodu riski**; yalnız ön-kayıtlı tam sayım | hazır, yüksek risk |
| M-12 | Kök ağı topluluk okuması (Louvain vb.) | merkez yok | `tablolar/iliski_agi.json`, morph ROOT | konfigürasyon modeli | topluluklar konu değil, sözdizim olabilir | yeni betik |
| M-13 | Ayet benzerlik grafı (esit / xref) | ayet | `tablolar/ayet_grafi.json` (dış 5620 / iç 732 bağ), `graf2.py` | derece korunan yeniden bağlama | benzerlik tanımına bağlı | hazır |
| M-14 | Stilometrik katman (Sadeghi tipi) | sûre parçası | morph LEM sıklıkları | eşleşmiş parça permütasyonu | kronoloji kanıtı değil; yalnız üslup kümelenmesi | yeni betik |

---

## 2. "Metin gizli / kriptolu bir mesaj içeriyor mu?" — kabul görmüş genel testler

### 2.0 Önce çerçeve (pazarlık dışı)

- **Test edilebilirlik.** Şema ailesi belirtilmeden "gizli mesaj yok" ya da "var" denemez. Her metin, yeterince büyük anahtar uzayında,
  istenen her mesajı "içerir". Bu yüzden her test şunu önceden yazmalı: hangi gizleme ailesi (ör. periyodik çok-alfabeli şifre,
  eşit aralıklı harf, sözcük seçimiyle gizleme, sayısal toplam), anahtar uzayının büyüklüğü, ve kaç anahtar deneneceği (= çoklu test paydası).
- **İki soru ayrılır.** (A) "Yüzey istatistikleri doğal dil profiline uyuyor mu?" — genel, kontrollü, cevaplanabilir.
  (B) "Belirli bir gizleme şeması iz bırakmış mı?" — yalnız (A)'da sapma varsa ve şema önceden tanımlanmışsa.
  (A)'nın "uyuyor" sonucu gizli mesajı dışlamaz (iyi steganografi tam da bunu hedefler); yalnız kaba şemaları dışlar.
- **Güç ölçümü zorunlu.** Her test, gerçek metne uygulanmadan önce **yapay enjeksiyonla** sınanır: karıştırılmış / Markov sahte metne bilinen
  bir mesaj (bilinen oranda) gömülür, test bunu hangi oranda bulur? Bulamıyorsa gerçek metindeki "null" sonuç bilgisizdir.
- **Sentetik gösterim** (Kur'an verisi kullanılmadı): `betikler/kesif/kriptolog/demo_sentetik.py` → `ciktilar/kesif/kriptolog/demo_sentetik.json`
  (tohum 20261206). Sonuçlar aşağıda testlerin yanında "Demo" olarak geçer.

### 2.1 Klasik kriptanaliz

**T1 — Tek-harf frekans analizi (+ ki-kare uyum).**
Soru: Harf sıklıkları dilin beklenen profiline uyuyor mu (yerine koyma şifresi frekansları kaydırır ama biçimini korur; çok-alfabeli şifre düzleştirir)?
Varsayım: referans profil aynı dil, aynı yazım ve aynı türden bir korpustan gelir. Olumlu (uyum): basit yer değiştirme şifresi yok. Olumsuz: yazım
geleneği, tür ve konu farkı da sapma üretir → şifre kanıtı değildir.
Korpus: `ar_saf` (besmele temiz), harfsiz tokenler (vakıf / hizb / secde işaretleri 4.532) atılır; alfabe ön-kayıtla seçilir (rasm-1 36 / rasm-2 28 tip, §3.3).
Kontrol: eşleşmiş Arapça kontrol korpusu (md. 53d), aynı normalleştirme. **Körlük notu:** envanter sırasında `ar_saf` tek-harf sayımları ekrana basıldı (§3.3).
Öncelik: düşük (bilgi değeri az; yalnız temel profil).

**T2 — Friedman rastlantı indeksi (IC).**
Soru: Rastgele seçilen iki harfin aynı olma olasılığı dil düzeyinde mi (tek alfabeli), düzgün düzeye (1/M) yakın mı (çok alfabeli / rastgele)?
Demo (sentetik, 28 sembol): Markov "dil" 0,0424 · periyot 6 Vigenère 0,0369 · düzgün rastgele 0,0357 (= 1/28). Periyot 6'ya göre sütunlara
bölünce IC 0,0424'e döner, periyot 5'te dönmez — Friedman yönteminin özü.
Olumsuz (düz IC): metin tek alfabeli; çok alfabeli şifre yok. Göstermez: sözcük seçimiyle gizleme, ELS, sayısal şemalar (IC bunlara kördür).
Korpus: T1 ile aynı alfabe; ayrıca sûre başına IC (uzunluk etkisi için örneklem-düzeltmeli). Kontrol: kontrol korpusu + sûre etiketi permütasyonu.
Öncelik: orta-düşük (hızlı, ucuz; olumsuz sonucu neredeyse kesin beklenir — yine de kayıt değeri var).

**T3 — Kasiski / periyot otokorelasyonu.**
Soru: Sabit bir periyotla tekrarlayan yapı var mı? Harf dizisinde d kaymalı eşleşme oranı; ayet düzeyi dizilerde (mora, harf3, fâsıla sınıfı) spektral analiz.
Demo: Vigenère'de en yüksek otokorelasyon kaymaları 12, 1, 6, 18 (periyot 6 ve katları); düz Markov metinde 2, 4, 9, 19 (yapı yok, gürültü).
Not: kayma 1'deki yükseklik Markov yerel yapısından gelir → **yerel yapıyı koruyan null** şart.
Olumlu: periyodik bileşen var — ama şiir / fâsıla / nakarat da periyodiklik üretir (şifre değil, üslup). Olumsuz: periyodik şema yok.
Korpus: harf dizisi (`ar_saf`, sûre sınırında kesilir), ayet dizileri (`mora`, `harf3`). Fâsıla sınıfı dizisi U08 (T2) ile çakışır → U08 koşusundan sonra.
Null: birinci (ve ikinci) derece geçişleri koruyan karıştırma (Altschul–Erickson), faz-rastgeleleştirilmiş sahte seriler (Theiler 1992).
Öncelik: **yüksek** (ilk 5).

**T4 — Shannon entropisi, koşullu (blok) entropi ve karıştırma farkı.**
Soru: n-gram koşullu entropi H(Xₙ | X₁…Xₙ₋₁) n büyüdükçe dilin tipik eğrisini izliyor mu? Sözcük sırası bilgisi
D_s = H(karıştırılmış) − H(özgün) diller arasında dar bir aralıkta (~3,3 bit/sözcük; Montemurro–Zanette 2011, LZ tabanlı tahminci).
Demo: Markov metinde k=2 koşullu entropi 3,14 bit, karıştırılmışta 4,66; k=3'te karıştırılmış da 4,66 → 4,46'ya düşüyor —
**eklenti tahmincisinin sonlu örneklem yanlılığı**. Ders: mutlak değer okunmaz; aynı uzunlukta karıştırılmış ve kontrol metinleriyle **fark** okunur.
Olumlu (D_s doğal dil aralığında): sözcük sırası doğal dil düzeyinde bilgi taşıyor. Göstermez: gizli katmanın yokluğunu (steganografi D_s'yi korur).
Korpus: sözcük birimi = morph kelime (77.429) ya da lemma; harf birimi = `ar_saf` rasm. Kontrol: kontrol korpusu (aynı morfoloji hattı) + karıştırma.
Öncelik: **yüksek** (ilk 5; doğal dil profilinin ana ölçüsü).

**T5 — Sıkıştırılabilirlik / Kolmogorov yaklaşımı (LZ, NCD).**
Soru: Metin genel amaçlı sıkıştırıcıyla ne kadar küçülüyor; parçalar arası normalize sıkıştırma uzaklığı (Cilibrasi–Vitányi 2005; Benedetto vd. 2002) neyi kümeliyor?
Olumlu (sıkıştırma oranı doğal dil aralığında): rastgele / şifreli değil (şifreli metin sıkışmaz). NCD kümeleri: üslup ya da dönem farkı.
Göstermez: anlam ya da gizli mesaj; NCD sıkıştırıcıya bağlıdır (çatal: sıkıştırıcı seçimi önceden).
Korpus: `ar_saf` UTF-8 değil, tek-baytlık kodlanmış rasm (kodlama artefaktını önlemek için). Kontrol: karıştırılmış + kontrol korpusu.
Öncelik: **orta-yüksek** (ilk 5; ucuz, kabul görmüş, kontrol korpusuyla doğrudan karşılaştırılabilir).

### 2.2 "Doğal dil mi, kod mu" ayrımı

**T6 — Zipf ve Heaps yasaları.** Rastgele yazım da Zipf benzeri dağılım verir (Li 1992; Piantadosi 2014). Demo: 5 harf + boşluktan
rastgele yazımda ilk 200 sıranın log-log eğimi −1,02. **Zipf'e uyum dil ya da anlam kanıtı değildir; uyumsuzluk da kod kanıtı değildir.**
Korpus: lemma ve kelime; Heaps için mushaf sırası ve karıştırılmış sıra. Öncelik: düşük (yalnız profil tablosuna bir satır).

**T7 — Konumsal anahtar sözcük entropisi ve kümelenme (burstiness).**
Montemurro–Zanette (2013, Voynich): metin eşit parçalara bölünür; her sözcüğün parçalara dağılımının taşıdığı bilgi, karıştırılmış metindekinden
çıkarılır; bilgi taşıyan sözcükler "anahtar sözcük"tür. Altmann vd. (2009): aynı sözcüğün ardışık geçişleri arası aralıklar Poisson değil,
Weibull (gerilmiş üstel); kümelenme anlam sınıfına bağlı.
Soru: Sözcüklerin metin içindeki yerleşimi doğal dilin "konu yapısını" mı gösteriyor? Olumlu: anlamlı, konuya bağlı metin (Voynich için "hoax değil" kanıtı olarak kullanıldı).
Göstermez: gizli mesaj; yalnız açık metnin dil benzeri yapısı. **Bu proje için ikinci değeri:** K-3'ün rastgele anahtar ölçüsü olarak kullanılabilir.
Korpus: lemma; parça = ayet blokları (sûre sınırına bakmadan, eşit kelime sayılı) — parça boyu önceden sabitlenir (çatal).
Null: kelime karıştırması (çok sayıda), kontrol korpusu. Öncelik: **yüksek** (ilk 5).

**T8 — Sembol sistemi sınıflandırıcıları (koşullu entropi oranı).** Rao vd. (2009) İndus yazısı için koşullu entropiyi "dil" kanıtı saydı;
Sproat (2014) daha geniş korpusla bu ölçülerin yayımlandığı biçimde dili dil-dışı sembol sistemlerinden **ayırmadığını** gösterdi.
Ders: tek bir entropi ölçüsü "dil / kod" ayrımı için yetersiz; çoklu ölçü + geniş kontrol seti gerekir. Bu korpus zaten bilinen bir dil (Arapça)
olduğu için sınıflandırma sorusu anlamsız; öncelik: **uygulanmaz** (yalnız usul dersi).

### 2.3 Rastgelelik test bataryaları

**T9 — NIST SP 800-22 (15 test), Diehard, TestU01.** Bunlar ikili rastgele sayı üreteçlerinin çıktısını sınar. NIST metninin kendi uyarısı:
istatistik testler bir üreteci kesin onaylayamaz ve kriptanalizin yerini tutmaz. Doğal dil metni bu bataryalarda **kesinlikle** başarısız olur
(sıklık, koşu, şablon testleri) — bu "gizli düzen" değil, dilin bilinen fazlalığıdır.
Anlamlı olduğu tek durum: önceden tanımlanmış bir şemanın **çıkarım çıktısı** (ör. "her ayetin X özelliğinden türetilen bit dizisi bir şifre
metnidir" iddiası) — o zaman soru "bu dizi rastgeleden ayırt edilebilir mi" olur ve kontrol, aynı türetmenin kontrol korpusuna uygulanmasıdır.
**Uyarı:** `kuran_veri.json` `bits` alanı besmele kirli ve üreteci depoda yok (YAPILACAKLAR aday 889–890) → hiçbir koşulda kullanılmaz.
Öncelik: **uygulanmaz** (negatif kontrol örneği olarak bile önerilmez).

### 2.4 ELS ("İncil kodu") ve sayısal kod iddialarından usul dersleri

**T10 — Eşit aralıklı harf dizileri (ELS).** Witztum–Rips–Rosenberg (1994) Tekvin'de ünlü rabbilerin adları ile tarihlerinin ELS'lerinin
yakın düştüğünü bildirdi. McKay–Bar-Natan–Bar-Hillel–Kalai (1999) sonucun "deneyin tasarlanması ve verinin toplanmasındaki seçimleri" yansıttığını
gösterdi: ad biçimleri, tarih biçimleri ve ölçü seçiminde oynama payı vardı; WRR yönteminin varyasyonları sonucu genelde zayıflatıyordu (ayarlama);
aynı serbestlikle hazırlanan bir ad listesi *Savaş ve Barış*'ın İbranice çevirisinde de "milyonda bir" anlamlılık üretti.
Demo (sentetik): 80.000 sembollük düzgün rastgele dizide, rastgele 20 dört harfli "sözcük" için atlama 2–1000 aralığında sözcük başına beklenen
127,6, gözlenen ortalama 126,5 eşleşme; bulunamayan sözcük 0. **Uzun metinde kısa ELS her zaman vardır.**
Öneri: programa **alınmaz**. Kullanıcı yine de isterse asgari şartlar: sözcük listesi ve yazım biçimleri bağımsız bir uzmanca, sonuç
görülmeden; atlama aralığı, rasm normalleştirmesi ve kıraat tabanı sabit; aynı listeyle en az iki eşleşmiş kontrol metni; ön-kayıt.

**T11 — "19" ve benzeri sayısal çakışmalar.** Reşad Halife'nin iddialarına yöneltilen belgelenmiş eleştiriler (kaynak §5): elde bulunan yazım
varyantlarından 19'a bölüneni seçmek; 68. sûrenin ن harfini metinde olmayan biçimde ن-و-ن yazmak; 7:69 بَصْطَةً kelimesini ص yerine س ile
saymak; 9:128–129'u dışlamak (dahil edilince lafız 2.699 olur, 19'un katı değildir); sayımı mukattaalı 29 sûreyle sınırlamak. Şehid Beheştî
Üniversitesi'nde yapılan bir değerlendirme 52 iddianın hiçbirinin dört koşulu (önemsiz olmayan ilişki, genellik, rastlantı olasılığının sıfıra
yakınlığı, insanca yeniden üretilemezlik) birlikte sağlamadığını, bir kısmının da ayet dışlamaya ya da doğrulanmamış nüzul sırasına dayandığını bildiriyor.
**Usul hataları (genel adlarıyla):**
1. **Sayma kuralını sonuca göre seçmek** (çatallı yollar bahçesi — Gelman–Loken 2013: açık "balık avı" olmasa da veriye bağlı seçimler çoklu test üretir).
2. **Başka yere bakma etkisi** (look-elsewhere; Gross–Vitells 2010): "herhangi bir yerde, herhangi bir tabanda, herhangi bir sayımda" çakışma
   aranırsa yerel p değeri anlamsızlaşır; deneme faktörü hesaba katılmalı.
3. **Taban seçimi:** 19 yerine 7, 11, 13, 17, 23 ile aynı arama yapılırsa kaç "çakışma" çıkar? (Rastgele anahtar kolu.)
4. **Veri tabanı oynaklığı:** el yazmaları arasında yazım farkları → tek "asıl metin" yoktur; sayım tabana bağlıdır.
5. **Olumsuz örneklerin bildirilmemesi** (yalnız tutan sayımlar yayımlanır).
Proje kuralları bu dersleri zaten içeriyor (rol kartı: "sayı kodu avcılığı yapma"; README: asallık iddiası geri çekildi; `mod19`, `ebced`
alanları kirli ve kullanılmaz). Öneri: **programa alınmaz**; bu bölüm yalnız usul belgesi olarak kalır.

### 2.5 Dilbilimsel steganografi ve steganaliz

**T12 — Sözcük seçimi / eşanlam ikamesi tespiti.** Taskiran vd. (2006): dil modeli + SVM ile eşanlam ikamesiyle değiştirilmiş cümleleri %84,9
doğrulukla ayırdılar; tek cümlede duyarlılık yüksek, kesinlik düşük. Yöntem bir **örtü modeli** (o dilin, o dönemin olağan sözcük seçimi) ister.
Bu korpusa uyarlama: "eşanlam kümelerinde (aynı anlam alanı, farklı kök) seçilen sözcük, bağlamın beklediğinden daha mı az tahmin edilebilir?"
— ancak çağdaş Arapça kontrol korpusuyla eğitilmiş bir dil modeli olursa (md. 53d). Kontrol korpusu yokken model Kur'an'ın kendisinden
öğrenir ve döngüseldir. Göstermez: olumlu sonuç "gizli mesaj" değil, "olağandışı sözcük seçimi" (belâgat, kafiye zorunluluğu) demektir.
Öncelik: orta, **kontrol korpusuna bağlı** (Aşama 3).

**T13 — Ki-kare (değer çiftleri) saldırısı.** Westfeld–Pfitzmann (1999): en düşük anlamlı bite gömme, "değer çiftlerinin" sıklıklarını
eşitlediği için ki-kare ile yakalanır. Metne uyarlama: yazım çiftleri (ör. ٱ / ا, ى / ي, ة / ه, kıraat-rasm ikilileri) gömme kanalı
sayılırsa çift sıklıklarının beklenmedik eşitliği aranır. Sınır: Arapça yazımda bu çiftlerin dağılımı dilbilgisiyle belirlenir (rastgele
seçim kanalı değil) → test varsayımı karşılanmaz. Öncelik: düşük (yalnız gösterim; belki metin_tarihci'nin rasm varyantları ile).

### 2.6 Ek (literatürde kabul görmüş, istenen listede yoktu)

**T14 — Enjeksiyon–geri bulma güç analizi.** Her teste ön koşul (bkz. §2.0). Sahte metne bilinen şemayla bilinen oranda mesaj gömülür; testin
yakalama oranı ve yanlış alarm oranı raporlanır. Öncelik: **zorunlu ön adım**.

**T15 — Kayan pencere yerel anomali taraması (scan statistic).** Gizli bir katman, metnin bir bölümünde yerel istatistik sapması
(harf / n-gram entropisi, IC, sözcük uzunluğu) üretebilir. Pencere boyu önceden sabit; her pencerenin değeri sahte metinlerden elde edilen
null'a göre; en uç pencere için **look-elsewhere düzeltmesi** (null'da da en uç pencerenin dağılımı kullanılır). Bilinen tuzak: mukattaa
ayetleri, nakarat bölümleri (Rahmân 55), uzun listeler (miras ayetleri) doğal anomali üretir → ön-kayıtta "beklenen anomaliler" listesi.
Öncelik: **yüksek** (ilk 5).

**T16 — Stilometrik homojenlik / değişim noktası.** Sadeghi (2011) Kur'an'da stilometrik ölçülerle kronolojik tabakalaşma önerdi. Aynı
araç "metinde farklı bir katman var mı" sorusunun genel hâlidir. Göstermez: kronoloji ya da gizli mesaj; yalnız üslup bölgeleri.
Öncelik: orta (M-14 ile birlikte).

### 2.7 Uygulanabilirlik ve öncelik tablosu

| Test | Cevapladığı soru | Birim / alan | Kontrol + null | Kontrol korpusu şart mı | Öncelik |
|---|---|---|---|---|---|
| T14 enjeksiyon–geri bulma | test gücü | sentetik + karıştırılmış | bilinen gömme | hayır | **zorunlu ön adım** |
| T4 koşullu entropi + D_s | sözcük sırası doğal dil düzeyinde mi | morph kelime / lemma; `ar_saf` rasm | karıştırma, Markov sahte | Kur'an içi: hayır; özgülük: evet | **1** |
| T3 Kasiski / otokorelasyon | periyodik şema var mı | `ar_saf` harf; `mora`, `harf3` dizileri | 1.–2. derece korunan karıştırma, faz-rastgele | hayır | **2** |
| T7 konumsal anahtar sözcük + kümelenme | konu yapısı dil benzeri mi | lemma, eşit parça | kelime karıştırma, Poisson | özgülük için evet | **3** |
| T15 yerel anomali taraması | yerel sapma var mı | kayan pencere | sahte metin, en uç pencere null'u | hayır | **4** |
| T5 sıkıştırma / NCD | sıkışabilirlik doğal dil aralığında mı | tek-bayt rasm | karıştırma | evet | **5** |
| T2 Friedman IC | çok alfabeli şifre izi | rasm harf | sûre permütasyonu | evet | 6 |
| T16 stilometrik değişim noktası | farklı katman / bölge | lemma sıklıkları | parça permütasyonu | hayır | 7 |
| T12 eşanlam / sözcük seçimi steganalizi | olağandışı sözcük seçimi | lemma + dil modeli | kontrol korpusu dil modeli | **evet** | 8 (Aşama 3) |
| T1 harf frekansı | yerine koyma şifresi | rasm harf | kontrol korpusu | evet | 9 (körlük kısmen bozuk) |
| T6 Zipf / Heaps | — (tanı değeri düşük) | lemma | rastgele yazım | — | 10 (profil satırı) |
| T13 ki-kare değer çifti | yazım-çifti kanalı | rasm varyant çiftleri | — | evet | 11 (gösterim) |
| T8 sembol sistemi sınıflayıcı | dil mi değil mi | — | — | — | uygulanmaz |
| T9 NIST / Diehard / TestU01 | ikili dizi rastgele mi | (yalnız tanımlı şema çıktısı) | — | — | uygulanmaz |
| T10 ELS | — | — | — | — | **önerilmez** |
| T11 sayısal çakışma (19 vb.) | — | — | — | — | **önerilmez** (usul notu) |

### 2.8 Önerilen sıralı test programı (kotaya uygun, çok oturumlu)

- **Aşama 0 — taban ve güç (Seviye 2–3 kararları + sentetik iş):**
  (a) metin tabanı, alfabe ve birim ön-kaydı (rasm-1 / rasm-2 / harekeli; `ar_saf` + harfsiz token atma; BOM; besmele: sûre başı
  besmeleleri ayrı bir "parça" olarak mı, hiç mi); `kuran_veri.json` ve `morph.txt` SHA'ları; (b) T14 güç analizi (yalnız sentetik ve karıştırılmış
  metin; gerçek değer hesaplanmaz). Çıktı: hangi testin hangi gömme oranını yakaladığı tablosu.
- **Aşama 1 — Kur'an içi profil (tek ön-kayıt, tek koşu):** T4 + T3 birlikte, sahte metin null'larıyla. Sonuç "Kur'an içi" etiketli.
  Karar kuralı önceden: profil doğal dil sahte metinlerinden ayrılmıyorsa → Aşama 2 yalnız betimleme; ayrılıyorsa → hangi ölçüde, Aşama 2'de o ölçünün yerel taraması.
- **Aşama 2 — yerel ve konumsal yapı (ikinci ön-kayıt):** T15 + T7. Look-elsewhere düzeltmesi ön-kayıtta.
- **Aşama 3 — kontrol korpusu sonrası (md. 53d):** T5, T2, T1, T12 kontrol korpusuyla. "Kur'an'a özgü" ifadesi yalnız burada ve yalnız tekrarlanırsa.
- Aile: bu program **ayrı aile** (öneri: "Aile 3 — yüzey istatistikleri"); paydası ilk koşudan önce donar (md. 58b usulü).

---

## 3. Bilinen tuzaklar ve proje kurallarıyla ilişkisi

### 3.1 Veri tuzakları (bu turda doğrulandı)
1. **Besmele gömülü 112 ayet** (`kuran_veri.json` `ar` alanında; 1 ve 9 dışındaki sûre başları; 95:1 ve 97:1 şeddeli بِّسْمِ biçimiyle).
   `ar_saf`'ta 0 → `ar_saf` temiz. Kirli alanlar: `harf`, `fHz`, `sesli`, `ebced`, `mod19`, `bits` — hiçbir testte kullanılmaz.
2. **`ar_saf` boşlukla bölünürse 81.962 "token"; 4.532'si harfsiz** (vakıf işaretleri ۚ ۖ ۗ ۙ ۘ ۛ ۜ, rub-ül-hizb ۞ 199, secde ۩ 15). Harfsiz tokenler
   atılınca 77.430 — morph kelime sayısı 77.429 (1 fark; kaynağı bakılmadı). Bütün harf / sözcük testlerinde ön-kayıtlı atma kuralı şart.
3. **1:1'de BOM (U+FEFF)** var (`ar` ve `ar_saf`).
4. **Alfabe tanımı çatallıdır:** `ar_saf` Unicode harf kategorisinde 39 tip (tatwil ـ 493, küçük vav ۥ ve küçük ye ۦ dahil), 27 işaret tipi.
   Tatwil ve küçük harfler atılınca 36; hemze / elif varyantları (أ إ آ ٱ → ا, ؤ → و, ئ ى → ي, ة → ه, ء düşer) birleştirilince 28.
   Noktasız rasm (iskelet) üçüncü bir seçenektir (sayılmadı). Seçim **IC ve entropi değerlerini doğrudan değiştirir** → ön-kayıt öncesi karar.
5. **`harf` alanı harf sayısı değil** (≈ +2,94 sabit fazla; üreteci depoda yok; aday 889–890) → kullanılmaz; `harf3` / `mora` / `ar_saf`.
6. **`tablolar/nuzul.json` bellekten yazılmış** (dosyanın kendi uyarısı) → nüzul sırasına dayalı her model ve test önce metin_tarihci doğrulaması ister.
7. **`kafiye()` medde açığı** (md. 65): fâsıla sınıfına dayalı periyot testi (T3) ham alanla yapılmaz.
8. **morph segment ≠ kelime:** 130.030 segment / 77.429 kelime; README "130.030 token" diyor — testlerde birim açıkça yazılmalı.
9. **Kıraat tabanı:** `kuran_veri` kaynağı "alquran.cloud quran-uthmani" (Hafs). Harf düzeyi testler kıraat / mushaf yazım farklarına duyarlıdır (T11'deki dersin aynısı) → metin_tarihci duyarlılık kolu.

### 3.2 Proje kurallarıyla eşleştirme
| Kural (rol kartı / CLAUDE.md / KARARLAR) | Bu öneride nasıl uygulandı |
|---|---|
| Keşif ≠ doğrulama | Hiçbir test koşulmadı; kartlar "bekliyor". |
| Rastgele anahtar kontrolü zorunlu | Her kartta ve her testte kontrol kolu; K-3 bunu altyapıya çeviriyor. |
| Kontrol korpusu şartı (md. 53d) | Tabloda ayrı sütun; Aşama 3 korpusa bağlı. |
| Sayı kodu avcılığı yasak | T10, T11 programa alınmadı. |
| Araç açığı metin örüntüsü değildir | `bits`, `harf`, `kafiye()` medde açığı, `nuzul.json` açıkça dışarıda. |
| Donmuş ön-kayıtlara dokunma | U08 ile çakışan fâsıla testleri U08 sonrasına; H1-k2 ile birleştirme yalnız öneri. |
| Okuma kayıtlarına yazma | Yalnız yeni dosyalar (§5'te liste); okuma_metni / mercek_kayit / defter değişmedi. |
| Kota (≤3 kart, ≤2 açık ön-kayıt, ≤1 koşu) | 3 kart; test programı 2 ön-kayıtlı aşamaya bölündü, her aşama ayrı oturumda tek koşu. |

### 3.3 Bu turda yapılan sayımlar (dürüst kayıt; "aranırken bulundu / betimleyici")
Betik: `betikler/kesif/kriptolog/envanter.py` → `ciktilar/kesif/kriptolog/envanter.json`. Çatal: alfabe normalleştirmesi 2 (rasm-1, rasm-2).
Sayılanlar: ayet 6236, sûre 114, besmele gömülü 112 / 0 (`ar` / `ar_saf`), harf tipi 39 / 36 / 28, işaret tipi 27, morph segment 130.030,
kelime 77.429, VOC segment 366, defter alanlarının doluluk sayıları.
**Körlük kaybı (kayda geçmeli):** Keşif sırasında, betik dışındaki tek seferlik komutlarda şunlar da ekrana basıldı ve görüldü:
(i) `ar_saf` tek-harf sıklıkları (tam liste) → T1 ön-kaydına "körlük kısmen bozuk"; (ii) harfsiz token türlerinin sayıları;
(iii) `defter.fs` sınıf marjinalleri (N, A, R, …) — U08'in test istatistikleri DEĞİL (sûre içi çeşitlilik ölçüleri hesaplanmadı),
yine de U08 ön-kaydı yazılırken not edilmesi önerilir; (iv) `ilt_yon` ve `edim` marjinal dağılımları → K-4 ön-kaydına körlük notu.
Hiçbir entropi, IC, otokorelasyon, Zipf eğimi, ELS ya da p değeri gerçek korpus üzerinde hesaplanmadı. Sentetik demo Kur'an verisi okumaz.

---

## 4. Kullanıcı kararı bekleyen sorular

1. **(Seviye 2) Kartlar.** (a) K-3, K-4, K-5 üçü "bekliyor"da kalsın, sırayla ele alınsın · (b) yalnız K-3 (H1-k2 ile birleşik) ön-kayda gitsin ·
   (c) hiçbiri şimdi; T2 bitene kadar beklesin. Kriptolog eğilimi: **(b)** — kota iki açık ön-kayıtla sınırlı ve K-3 öteki merkezlerin ortak kontrolü.
2. **(Seviye 2) K-3 ile H1-k2 birleştirilsin mi?** (a) evet, tek ön-kayıt · (b) ayrı kalsın. Eğilim (a).
3. **(Seviye 3) Gizli mesaj test programı açılsın mı?** (a) Aşama 0 (taban kararları + yalnız sentetik güç analizi) şimdi; gerçek koşular T2 sonrası ·
   (b) program tümüyle kontrol korpusu sonrasına · (c) açılmasın, bu belge usul notu olarak kalsın. Eğilim (a). Açılırsa ayrı aile ("Aile 3") ve payda kuralı md. 58b.
4. **(Seviye 3) Metin tabanı ve alfabe.** Harf düzeyi testler için: (a) rasm-2 (28 tip, hemze / elif birleşik) ana, rasm-1 duyarlılık ·
   (b) noktasız iskelet rasm ana (yazım geleneğine en az duyarlı) · (c) harekeli metin ana. metin_tarihci görüşü alınmadan karar verilmemeli. Eğilim: (a) + (b) duyarlılık.
5. **(Seviye 2) ELS ve sayısal kod (19 vb.)** programdan kalıcı olarak dışlansın mı? (a) evet, usul notu yeter · (b) ELS dış uzman listesiyle tek ön-kayıt ·
   (c) karar ertelensin. Eğilim (a).
6. **(Seviye 3) `nuzul.json` doğrulaması** metin_tarihci'ye öne alınsın mı (M-4 nüzul modeli ve T11'deki nüzul dersi için)? (a) evet · (b) kontrol korpusu ile birlikte.
7. **(Seviye 2) Rastgele eşleşik havuzu kuralı** (EKIP_MASASI açık madde 2): (a) üç boyutlu eşleştirme (tür + ayet-varlık ±%25 + DP ±0,05) ·
   (b) mevcut ¼×–4× sıklık bandı · (c) matematikçi ayrıca önersin. Eğilim (a).

---

## 5. Kaynaklar

Doğrulama: aşağıdakiler bu turda WebSearch / WebFetch ile bulundu; "özet doğrulandı" işaretliler sayfa içeriği okunarak doğrulandı,
ötekiler yalnız künye / bağlantı düzeyinde.

**Klasik kriptanaliz ve bilgi kuramı**
- Friedman, W. F. (1922). *The Index of Coincidence and Its Applications in Cryptography*. Riverbank Publication No. 22. https://www.britannica.com/topic/The-Index-of-Coincidence-and-Its-Applications-in-Cryptography
- Kasiski, F. W. (1863). *Die Geheimschriften und die Dechiffrir-Kunst*. Berlin. (künye; bağlantı doğrulanmadı)
- Shannon, C. E. (1951). Prediction and Entropy of Printed English. *Bell System Technical Journal* 30(1). https://www.nokia.com/bell-labs/publications-and-media/publications/prediction-and-entropy-of-printed-english/
- Montemurro, M. A., Zanette, D. H. (2011). Universal entropy of word ordering across linguistic families. *PLoS ONE*. doi:10.1371/journal.pone.0019875. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3094390/ (özet doğrulandı)
- Benedetto, D., Caglioti, E., Loreto, V. (2002). Language trees and zipping. *Physical Review Letters* 88. https://arxiv.org/abs/cond-mat/0108530
- Cilibrasi, R., Vitányi, P. (2005). Clustering by compression. *IEEE Trans. Information Theory* 51(4). https://arxiv.org/abs/cs/0312044

**Doğal dil / kod ayrımı**
- Li, W. (1992). Random texts exhibit Zipf's-law-like word frequency distribution. *IEEE Trans. Information Theory* 38(6). https://researchr.org/publication/Li92a%3A0/bibtex
- Piantadosi, S. T. (2014). Zipf's word frequency law in natural language: A critical review and future directions. *Psychonomic Bulletin & Review* 21(5), 1112–1130. https://pmc.ncbi.nlm.nih.gov/articles/PMC4176592 (özet doğrulandı)
- Montemurro, M. A., Zanette, D. H. (2013). Keywords and co-occurrence patterns in the Voynich Manuscript: an information-theoretic analysis. *PLoS ONE* 8(6): e66344. https://pmc.ncbi.nlm.nih.gov/articles/PMC3689824 (özet doğrulandı)
- Schinner, A. (2007). The Voynich manuscript: evidence of the hoax hypothesis. *Cryptologia* 31(2). https://api.crossref.org/works/10.1080%2F01611190601133539
- Altmann, E. G., Pierrehumbert, J. B., Motter, A. E. (2009). Beyond word frequency: bursts, lulls, and scaling in the temporal distributions of words. *PLoS ONE* 4(11): e7678. https://pmc.ncbi.nlm.nih.gov/articles/PMC2770836 (özet doğrulandı)
- Rao, R. P. N. vd. (2009). Entropic evidence for linguistic structure in the Indus script. *Science* 324. https://homes.cs.washington.edu/~rao/ScienceIndus.pdf
- Sproat, R. (2014). A statistical comparison of written language and nonlinguistic symbol systems. *Language* 90, 457–481. https://research.google/pubs/a-statistical-comparison-of-written-language-and-nonlinguistic-symbol-systems/ (özet doğrulandı)

**Rastgelelik bataryaları**
- Bassham, L. E., Rukhin, A. L. vd. (2010). *A Statistical Test Suite for Random and Pseudorandom Number Generators for Cryptographic Applications*. NIST SP 800-22 Rev. 1a. https://csrc.nist.gov/publications/detail/sp/800-22/rev-1a/final · https://www.nist.gov/publications/statistical-test-suite-random-and-pseudorandom-number-generators-cryptographic?pub_id=906762 (özet doğrulandı; kısa alıntı: "statistical testing cannot serve as a substitute for cryptanalysis")
- L'Ecuyer, P., Simard, R. (2007). TestU01: A C library for empirical testing of random number generators. *ACM Trans. Mathematical Software* 33(4). https://api.crossref.org/works/10.1145%2F1268776.1268777

**ELS ve sayısal kod tartışması**
- Witztum, D., Rips, E., Rosenberg, Y. (1994). Equidistant letter sequences in the Book of Genesis. *Statistical Science* 9(3). https://www.projecteuclid.org/euclid.ss/1177010393
- McKay, B., Bar-Natan, D., Bar-Hillel, M., Kalai, G. (1999). Solving the Bible Code Puzzle. *Statistical Science* 14(2). https://users.cecs.anu.edu.au/~bdm/dilugim/StatSci/MBBK.pdf (özet doğrulandı; kısa alıntı: sonuç "merely reflects on the choices made in designing their experiment")
- Philips, A. A. B. (1987). *The Qur'an's Numerical Miracle: Hoax and Heresy*. Al Furqan. — Sardar, Z. (1989). *Explorations in Islamic Science*. (ikisi de aşağıdaki derleme sayfasından künye; birincil metin okunmadı)
- "Quran code" (Wikipedia; eleştirilerin derlemesi ve künyeleri). https://en.wikipedia.org/wiki/Quran_code (içerik okundu; ikincil kaynak)
- (Yazar adları sayfada yok) The Numerical Miraculousness of the Qur'an: Evaluating Rashad Khalifa's 52 Claims. Shahid Beheshti Üniv., Disiplinlerarası Kur'an Araştırmaları. https://iqs.sbu.ac.ir/article_104910.html (özet okundu; dergi / yıl sayfada belirtilmemiş)

**Steganografi / steganaliz**
- Westfeld, A., Pfitzmann, A. (1999/2000). Attacks on steganographic systems. *Information Hiding* (LNCS 1768). https://doi.org/10.1007%2F10719724_5
- Taskiran, C. M., Topkara, U., Topkara, M., Delp, E. J. (2006). Attacks on lexical natural language steganography systems. *Proc. SPIE* 6072, 97–105. https://www.cerias.purdue.edu/apps/reports_and_papers/view/3697 (özet doğrulandı)

**Kontrol tasarımı, çoklu test, ön-kayıt**
- Theiler, J., Eubank, S., Longtin, A., Galdrikian, B., Farmer, J. D. (1992). Testing for nonlinearity in time series: the method of surrogate data. *Physica D* 58. https://public.lanl.gov/jt/Papers/SurrogateDataTheilerEtAl.pdf
- Altschul, S. F., Erickson, B. W. (1985). Significance of nucleotide sequence alignments: a method for random sequence permutation that preserves dinucleotide and codon usage. *Mol. Biol. Evol.* 2(6). https://typeset.io/pdf/significance-of-nucleotide-sequence-alignments-a-method-for-2k57r47jf9.pdf
- Gelman, A., Loken, E. (2013). The garden of forking paths. Çalışma metni, Columbia Üniv. https://statmodeling.stat.columbia.edu/?p=34801
- Gross, E., Vitells, O. (2010). Trial factors for the look elsewhere effect in high energy physics. *Eur. Phys. J. C* 70. https://arxiv.org/abs/1005.1891
- Benjamini, Y., Hochberg, Y. (1995). Controlling the false discovery rate. *J. R. Stat. Soc. B* 57(1). https://www.dcscience.net/Benjamini-Hochberg-1995-FDR.pdf
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C., Mellor, D. T. (2018). The preregistration revolution. *PNAS* 115(11). https://pmc.ncbi.nlm.nih.gov/articles/PMC5856500

**Kur'an korpusu ve kronoloji**
- Dukes, K., Habash, N. (2010). Morphological annotation of Quranic Arabic. *LREC 2010*. https://aclanthology.org/L10-1190/ (`veri/morph.txt` kaynağı)
- Sadeghi, B. (2011). The Chronology of the Qurʾān: A Stylometric Research Program. *Arabica* 58. https://relbib.de/Record/1561996637
