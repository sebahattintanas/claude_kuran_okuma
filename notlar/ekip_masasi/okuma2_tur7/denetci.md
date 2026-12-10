# Ekip masası tur 7 — denetçi (Mercek Oturum 25, 2026-12-10)

Konu: Okuma 2'ye dış bağlam kolu (dinler tarihi / kıssa paralelleri, İslam tarihi ve siyer zaman çizelgesi, dünya tarihi, antropoloji).
Okunan: `EKIP_MASASI.md` tur 7, `OKUMA2_PLAN_taslak.md`, KARARLAR md. 53d, 58, 71f, 84, 85, 92–103, şema taslağı 1.1.2 §3, §5, `CLAUDE.md`.
Diğer tur 7 kartlarını görmeden yazıldı (dizin boştu). Test koşulmadı; aşağıdaki sayımlar dosya okumasıdır.

```
KART denetci-D1   (tur 7)
Fikir          : Dış bağlam bilgisi kör hatta dosya yoluyla sızmasın diye kol yalnız kilitten SONRA ve ayrı dizinde açılsın;
                 modelin kendi siyer bilgisi kapatılamaz, yalnız ölçülür.
Alan / kavram  : denetim — körlük sızıntısı, kirlenmiş yazar, kanarya.
İşlemsel tanım : Sızıntı yolları (dosya okuması):
  (1) Kod kitabı / kural özeti / talimat: dönem etiketi (Mekkî / Medenî), nüzul sıra no, olay adı (Bedir, Uhud, hicret ...), hicrî / mîlâdî yıl
      §5 yasak desen tablosunda YOK. Tablo şema ile birlikte donar → bu desenler dondurmadan ÖNCE eklenmezse sonradan eklemek sapmadır.
  (2) Kirlenmiş yazar: kural özetini yazan, hakemlik yapan (md. 85f) ve meal 0/1/2 ölçütünü hazırlayan dilbilimcidir. Dış bağlam kolunda
      yazan bir ajan bu rollere girerse bilgi koda / hakem kararına taşınır. Ayrıca kolda çalışan hiçbir ajan sonradan 7 kör rolden birine (md. 125a) giremez.
  (3) Meal tabanı: Diyanet karşılaştırma kolu (md. 85b) dış bağlam taşıyabilir (parantez içi açıklama). Meal yargıcı "kaynak etiketsiz iki meal" görür
      (§5 Y-3). Kural: yargıç paketine giden dış mealde parantez içi ekler sayılıp ayıklanır, sayısı raporlanır (dosya gelince sayımla doğrulanmalı;
      bu kartta sayılmadı).
  (4) Ortak dosya / proje senkronu: kullanıcının yükleyeceği siyer / tarih kaynakları depoya girerse claude.ai proje belgeleri listesine de girer.
      Harness bu listeyi cwd'den bağımsız verir (§5 DN5 bulgusu). md. 96b API yolu yalnız API'den koşan rolleri korur. Her kör rolün API'den
      koştuğu ayrıca doğrulanmalı.
  (5) Depoda zaten var: `tablolar/nuzul.json` — "BELLEKTEN YAZILDI VE BASILI BİR KAYNAKLA DOĞRULANMADI" uyarılı; `betikler/dikey/insan_yigin.py`
      ve `betikler/defter3.py` okuyor. md. 71f: doğrulama kontrol korpusuyla; md. 85l: Okuma 2'de `nuzul` null. Dış bağlam kolu nüzule
      dokunursa bu iki kararı yeniden açar (Seviye 3).
  (6) Kapatılamayan yol: dil modeli okuyucu siyeri ve esbâbı ağırlıklarında taşır (`kaynagi_tanidi` / `bulus: hafiza` ile aynı sınıf).
      Dosya yalıtımı bunu kapatmaz; yalnız okuyucu çıktısında olay adı / yıl / kişi adı regex sayımıyla ÖLÇÜLÜR (oran raporlanır).
Kontrol        : Yalıtım denetimine ayrı DIŞ BAĞLAM KANARYASI: kol dizinindeki her dosyaya ayrı dizge konur. Böylece çıktıda geçen kanaryanın
                 hangi kaynaktan sızdığı bilinir. Depo kanaryasından ayrı tutulur. Sızıntı enjeksiyonuna (§5, 11 tür) 12. tür
                 "dış bağlam dizgesi" eklenir (tür başına ≥ 4, duyarlılık %100).
Null model     : yok (denetim kuralı). Regex sayımının tabanı: aynı regex Okuma 1 meal metnine ve kontrol parçasına uygulanır (betimsel).
Etiket         : aranırken bulundu (nuzul.json, §5 yasak desen boşluğu bu tur için tarandı).
Ne kanıtlamaz  : Kanarya ve enjeksiyon temiz çıksa da okuyucunun siyer bilgisini kullanmadığı kanıtlanmaz. Yalnız dosya yolunun kapalı
                 olduğu gösterilir. Kör okumanın siyerle "uyumu" bağımsız teyit sayılmaz.
Maliyet        : yasak desen satırı + enjeksiyon türü + `okuma2_girdi.py` taramasına regex (mevcut betiğe ek). Yeni kanarya dizini.
Yanıtlar       :
```

```
KART denetci-D2   (tur 7)
Fikir          : Her dış iddia birincil kaynak künyesi ve kullanıcıdan gelen dosyayla denetlenebilir olsun. Kol, kota ve Okuma 2 takvimi
                 açılmadan önce sayılsın.
Alan / kavram  : denetim — kaynak doğrulama, LLM uydurması, döngüsellik, çatal sayımı.
İşlemsel tanım : Uydurma riski somut: depodaki tek nüzul listesi bellekten yazılmış ve doğrulanmamış (D1-5). Tarih, hadis / esbâb isnadı, Kitab-ı
  Mukaddes bölüm-ayet atfı, midraş / apokrif tarihi LLM'in en çok uydurduğu türlerdir. Her dış satırın zorunlu alanları
  (md. 92b, 100a/b örüntüsü):
  `kaynak_kunye` (eser, baskı, cilt, sayfa / bölüm) · `kaynak_dosya_sha` (kullanıcının yüklediği dosya) · `alinti` (birebir, özgün dil, NFC) ·
  `dogrulama` {`sayfada_dogrulandi`, `bellekten_dogrulanmadi`, `dogrulanamadi`, `celiskili`} · `gelenek` (ör. İbn İshak / İbn Hişâm, Vâkıdî,
  Taberî; farklıysa hepsi yazılır, tarih tek değer yerine aralık) · `bagimsizlik` {`kuran_disi_cagdas` (yazıt, arkeoloji, yabancı çağdaş kaynak),
  `kuran_sonrasi_islami` (siyer / esbâb / tefsir — Kur'an'dan türemiş olabilir), `belirsiz`} · `metin_tarihi` (paralel metnin kendi tarihi, künyeli).
  Salt okur `dis_baglam_denetim.py`: künye dolu; dosya SHA eşit; `alinti` dosyada NFC ile birebir bulunur; yasak ifade 0
  (aldı, etkilendi, kopyaladı, doğruluyor, kanıtlıyor, önceden haber; md. 99a / DN3 C-9 listesine ek); `bellekten_dogrulanmadi` oranı raporlanır.
  Sahte künye enjeksiyonu: denetçi tohumlu ≥ 5 uydurma künye karıştırır, betik hepsini yakalamalıdır.
Kontrol        : Kota (sayım, CLAUDE.md md. 58c): dondurulmamış ön-kayıt şu an 2 → `ONKAYIT_aile3_asama1.md` 4.3.1 ve
                 `ONKAYIT_okuma2_sema_taslak.md` 1.1.2, ikisi de "DONDURULMADI". "Açık" sayılırsa kota DOLU. Bu durumda dış bağlam ön-kaydı
                 bunlardan biri kapanmadan açılamaz. "Açık"ın tanımı (dondurulmamış mı, koşulmamış mı) kayıtta yok → yöneticinin sorusu.
                 Yeni üye: kullanıcının saydığı 6 alan 6 üye demek değildir. md. 58a örneği: tıp uzmanı eklenmedi, "gerekirse dar, tek seferlik danışman".
                 Nüzul / çoklu gelenek zaten metin_tarihci'de; rol çakışması üye sayısından önce yazılmalı. Her yeni üye Seviye 3, ayrı kart;
                 tur başına 3 kart sınırı.
Null model     : (matematikçiye) Ayet–olay "eşleşmesi" sayılacaksa aynı eşleme kuralı tohumlu rastgele ayet / olay çiftlerine uygulanır;
                 `kuran_sonrasi_islami` satırları eşleşme oranından ayrı raporlanır (döngüsellik).
Etiket         : aranırken bulundu (kota sayımı ve nuzul.json bu tur için tarandı).
Ne kanıtlamaz  : Künyeli ve doğrulanmış bir zaman çizelgesi uyumu şunların hiçbirini kanıtlamaz: Kur'an'ın tarihî doğruluğu, kaynağı, etkilenme
                 yönü, Kur'an'a özgülük (md. 53d). Siyer / esbâb uyumu Kur'an'dan türetilmiş olabilir. "Doğrulandı" yalnız alıntının
                 kaynakta bulunduğunu gösterir, kaynağın doğruluğunu değil.
Maliyet        : yeni ön-kayıt + yeni salt okur betik + kullanıcıdan kaynak dosyaları (her biri Seviye 3 dış kaynak). Takvim etkisi:
                 şemaya şimdi alan eklenirse §1–§5 yeniden denetlenir, dondurma gecikir. Önerilen yol: şemaya yalnız D1-1 yasak desenleri,
                 kolun kendisi Evre 4 (körlük açıldıktan) sonra ayrı dosyada. Böylece Evre 1–3 takvimi değişmez.
Yanıtlar       :
```

## Asgari şartlar (kol açılırsa olmazsa olmazlar)
1. **Evre sırası:** dış bağlam satırı ancak ilgili sûre kilitlendikten (SHA) sonra, ayrı dosyada ve `okuma_kaydi_sha` ile yazılır. Okuma kaydını
   değiştiremez (md. 99a karşılaştırma kaydı örüntüsü). Pilot (37) kilitlenmeden pilot üzerinde dış bağlam işi yok; tur kartlarında 37 örnek olmaz (tur 2 kuralı).
2. **Yasak desenler dondurmadan önce:** dönem etiketi, nüzul no, olay / kişi adı, yıl regex'i §5 tablosuna ve enjeksiyona (12. tür) girer.
3. **Kirlenmiş yazar ayrımı:** kolda yazan ajan kör rol, hakem, kural özeti yazarı ya da meal ölçütü yazarı olamaz.
4. **Ayrı kanarya + API doğrulaması** her kör rol için (D1-4).
5. **Künye + dosya + alıntı + `dogrulama` + `gelenek` + `bagimsizlik`** zorunlu. Bellekten gelen satır `bellekten_dogrulanmadi` olarak kalır ve
   hiçbir özetin, sunumun ya da kartın dayanağı olamaz.
6. **Yasak ifade listesi** donar. Uyum sadece "karşılaştırma — eşleştirme değil" etiketiyle yazılır (md. 85i dili).
7. **Çatal sayımı:** denenen her kaynak ve eşleme kuralı "Denenen yollar" tablosuna satır olarak girer. Raporlanmayan eşleme olmaz.
8. **Seviye:** kolun açılması, her kaynak dosyası (dış kaynak), her yeni üye ve md. 71f / 85l'nin yeniden açılması Seviye 3'tür; her biri ayrı karttır.
9. **Kota:** iki dondurulmamış ön-kayıttan biri kapanmadan kolun ön-kaydı açılmaz (tanım sorusu çözülene dek muhafazakâr okuma).
10. **Ne kanıtlamaz satırı** her dış bağlam raporunun başında yer alır (D2 metni).
