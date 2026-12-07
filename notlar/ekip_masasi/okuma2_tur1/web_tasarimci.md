# Okuma 2 hazırlığı, tur 1 — web_tasarimci kartı (2026-12-07)

Etiket: **yorum / öneri — ölçüm değildir.** Bu turda karar yok.

## 1. Dersler (kendi alanımdan)
- **İyi gösterilen:** `sunum/okuyucu/` (v2) veriyi depodan üretiyor, `uret.py` testleri düşerse sayfayı üretmiyor, girdilerin sha256'sını izliyor, "ölçüm · betimleme" (yeşil) ile "yorum · aday" (kiremit) bölümlerini ayırıyor (`sunum/okuyucu/BENIOKU.md`). Bu ayrım ikinci okumada da korunmalı.
- **Kaybolan (veri / arayüz kopukluğu):** fizikçi (×4) mercek metinleri hiçbir dosyada yok; arayüz yalnız gömülü HTML'deydi (`notlar/YAPILACAKLAR.md` P2; `TAM_OKUMA_SONU_LISTESI.md` A4). Ders: **metni yalnız sayfada duran mercek, kaybolmuş mercektir.** Rozet kapsamı 21/97: kavram adları katalogda olmadığı için rozet çıkmıyor. Bu durum kayıt olarak değil, arayüzün yan etkisi olarak görülüyordu.
- **Elle yazılmış veri:** bugün kurulan `sunum/yapilacaklar.html` içinde ilerleme (`BLK`) ve karar (`KAR`) dizileri betiğe elle yazılmış (satır 137–168). Bunları üreten bir betik yok. Bu, rol kartımdaki "elle sayı yazılmaz" kuralına aykırı. Pano bugün doğru olsa bile yarın eskiyecek.
- **İlerlemenin görülme biçimi:** Kullanıcı ilerlemeyi kapanış notlarından ve `TAM_OKUMA_SONU_LISTESI.md`'den, yani düzyazıdan izledi. `ciktilar/defter.json` (6236 kayıt) ölçüm alanlarını tutuyor ama **okuyan, tarih, blok no, oturum** alanlarını tutmuyor. `harf2`, `harf3`, `z2`, `yildiz2` gibi sonek sürümlerinin yanında da sürüm notu yok. KARARLAR'da md. numarası çakışması yaşandı (md. 67 → 71'e kaydırıldı, `KARARLAR_okuma_sonu.md` satır 1339): metinden ayıklanan numara kırılgandır.

## 2. Yeni okumada benim rolüm
- **Canlı ilerleme panosu:** 114 sûrelik ızgara. Her hücrede durum (bekliyor / okunuyor / okundu / denetlendi), blok no, okuyucu kimliği ve tarih yer alır. Uyum oranı yalnız körlük açıldıktan sonra görünür. Bekleyen karar sayısı Seviye 1/2/3'e göre ayrı gösterilir.
- **Ayet görünümü:** onaylı iki sütun düzeni. Körlük bitince üçüncü kip eklenir: aynı ayette okuma 1 ve okuma 2 alan alan yan yana durur, farklar işaretlenir. "Uyuşmadı" bir yanlış etiketi değildir, sayfada "ayrışma" olarak gösterilir.
- **Karar kuyruğu:** karar no, seviye, durum, örnek ayet ve bağlantı. Kullanıcının (a)/(b)/(c) kartlarını tek sayfada görmesi bunu sağlar.
- **Kiminle:** `denetci` (körlük sızıntısı denetimi; pano ekranının kör listesi), `matematikci` (uyum ölçüsünün tanımı ve gösterimi, ör. kappa ile güven aralığı), `temsilci` (seviye alanı), `anlatici` (panodaki sade özet metni), yönetici (kayıt şeması).

## 3. Kayıt altına alınması gerekenler
- **İlerleme kaydı** (ör. `notlar/okuma2/ilerleme.jsonl`, her blok için bir satır): `okuma` (1/2), `sure`, `ayet_aralik`, `blok`, `okuyucu`, `durum`, `baslangic`, `bitis`, `oturum`, `commit`, `denetim` (GEÇER/KALIR + rapor yolu).
- **Karar kaydı** (makine okunur ikiz, ör. `notlar/kararlar.jsonl`): `md`, `tarih`, `seviye`, `durum`, `ozet`, `kullanici_sozu_yolu`, `ilgili_ayetler`. Markdown asıl belge olarak kalır, JSON ondan doğrulanarak türetilir.
- **Ayet kaydının üst verisi:** her ayet kaydında `okuma`, `okuyucu`, `tarih` ve şema sürümü (`sema: v4`). Sonek alanlar (`z2`) yerine bir sürüm tablosu tutulur.
- **Mercek metinleri dosyada:** her mercek yorumu ayrı bir JSON/MD dosyasında, kimlikli tutulur. Sayfa yalnız bunları okur, sayfaya hiçbir metin gömülmez.
- **Üretim:** `sunum/pano_uret.py` bu dosyalardan `yapilacaklar.html` ve pano sayfasını üretir. Girdi SHA'sı sayfanın altına yazılır, sayfa elle düzenlenmez.

## 4. Usul önerileri
- Pano her blok kaydı ve commit'inden sonra yeniden üretilir. Bu Seviye 1 bir defter işidir. Ayrıca oturum kapanışında bir kez daha üretilir.
- **Körlük sırasında gösterilmeyecekler:** okuma 1'in meali, gloss'u, mercek metinleri, yıldız ve z değerleri, ekip notları (`kok_notlari.json`), KARARLAR'daki yorumlar, uyum oranı. Okuyucu sayfası okuma 2 için **ayrı bir kipte** derlenir: bu alanlar veri dosyasına hiç girmez. CSS ile gizlemek yetmez, kaynakta görülür.
- Pano iki görünüm sunar: kör okuyucu görünümü (yalnız ilerleme) ve kullanıcı/denetçi görünümü. Kullanıcı görünümü okuyucuya verilmez.

## 5. Riskler ve ne yapılmamalı
- Elle güncellenen pano (bugünkü durum): sessiz eskime riski taşır.
- Okuma 1 verisini okuma 2 sayfasına "gizli" olarak koymak körlüğü bozar.
- Uyum oranını okuma sürerken göstermek okuyucuyu yönlendirir.
- Panoya yeşil/kırmızı "başarı" rengi vermek yanlış olur: uyum bir ölçümdür, hüküm değildir. "Keşif", "null", "doğrulanmadı" etiketleri küçültülmez.
- Panonun kamuya açık yayımlanması Seviye 3'tür, kullanıcı onayı ister.

## 6. İkinci okuma için amaç önerim
Eğilimim **(a) kör ikinci okuma + uyum, (b) ile birleşik.** Gerekçe: (a) ilk okumanın ne kadarının yeniden üretilebilir olduğunu ölçer. Ayrışan ayetler kendiliğinden bir (b) kayıt denetimi listesi verir. (c) ayrı bir sürüm olarak sonraya kalmalı: taban değişirse uyum ölçüsü iki değişkeni birden taşır. Kendi alanımdan bir ön şart: kayıt şeması (§3) okuma başlamadan donmalı. Yoksa pano ve karşılaştırma görünümü yine sonradan elle kurulur.

## 7. Kullanıcıya sorular
1. Pano: (a) yalnız yerel (`127.0.0.1`, okuyucu gibi), (b) özel paylaşılan sayfa, (c) ileride kamuya açık site. Eğilimim (a).
2. Fizikçi merceği metinleri: (a) okuma 2'de yeniden üretilsin, (b) kayıp olarak kaydedilip kapatılsın.
