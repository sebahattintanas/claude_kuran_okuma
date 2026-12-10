# Aile 3: Metnin içinde gizli, düzenli bir yapı var mı? (sade anlatım)

10 Aralık 2026 · anlatıcı · Kaynaklar: KARARLAR md. 71, 77–79, 106–124 · `notlar/ONKAYIT_aile3_asama1.md` (sürüm 4.3.1, donmadı) ·
Mercek Oturum 24 ve 25 kapanış notları · `notlar/KAPI_KOSU_KILAVUZU.md`

**Önce en önemlisi: Henüz hiçbir sonuç yok.** Kur'an metni üzerinde bu testle tek bir ölçüm bile yapılmadı. Bu yazı ne
yaptığımızı ve neyi beklediğimizi anlatıyor, bir bulgu anlatmıyor.

---

## 1. Soru ne?

Soru basit: **Kur'an'ın harf dizisinde, düzenli aralıklarla tekrar eden gizli bir yapı var mı?**

Bunu "gizli mesaj" sorusunun en sade hâli diye düşünebilirsiniz. Eski şifrelerin çoğu iz bırakır. Kriptolog bu izleri
arayan bir dizi test önerdi. Bu testlerin hepsine birlikte **"Aile 3"** diyoruz. "Aile" kelimesi bir test grubunu anlatıyor.
Bir aile içindeki testler birlikte hesaba katılır. Böylece çok sayıda test yapıp birinin şans eseri tutmasından medet ummayız.

Şu anki adım bu ailenin ilk aşaması. Bu aşamada **tek bir test** var: **T3**, yani Kasiski / periyot testi (md. 78).

**T3 ne arar? Bir benzetme:** 1800'lerde Kasiski adlı bir subay, bazı şifrelerin bir anahtar kelimeyi tekrar tekrar
kullandığını fark etti. Anahtar 6 harfliyse şifreli metinde her 6 harfte bir aynı düzen geri gelir. Şifre çözücüler bu yüzden
metinde **tekrar eden harf öbeklerini bulur, aralarındaki mesafeleri sayar**. Mesafeler hep 6'nın katıysa anahtarın boyu
büyük olasılıkla 6'dır.

T3 bunun bilgisayarla yapılan hâli. Her sûrede şunu sayar: "Bir harf, kendisinden 1, 2, 3 … 100 harf sonraki harfle ne sıklıkta
aynı?" Sonra 2 ile 25 harf arasındaki her aralık için bakar: Bu aralığın katlarında belirgin bir yükselme var mı?
Yani T3 **2–25 harflik bir ritim** arar.

## 2. Neden bu kadar dikkatli olmak gerekiyor?

Çünkü **her doğal metin kendiliğinden tekrar üretir.** Arapçada bu daha da belirgindir:

- **Kafiye (fâsıla):** Ayet sonları aynı seslerle biter. Örnek 37:1–3:
  وَٱلصَّٰٓفَّٰتِ صَفًّۭا · فَٱلزَّٰجِرَٰتِ زَجْرًۭا · فَٱلتَّٰلِيَٰتِ ذِكْرًا
  ("Saf saf dizilenlere andolsun, sürüp azarlayanlara, zikri okuyanlara ki,")
  Kısa ayetlerde bu sonlar neredeyse düzenli aralıklarla döner.
- **Nakarat:** Aynı ayet tekrar tekrar gelir. Örneğin 55. sûrede فَبِأَىِّ ءَالَآءِ رَبِّكُمَا تُكَذِّبَانِ ("Rabbinizin hangi
  nimetlerini yalanlarsınız?") defalarca tekrarlanır.
- **Kalıplar ve listeler:** Kökler kalıplara dökülür, ekler tekrar eder. 33:35 gibi listelerde aynı yapı peş peşe sıralanır.

Bunların hiçbiri gizli mesaj değil, ama hepsi T3'ü yükseltebilir. O yüzden gerçek metni "hiç" ile değil, **sahte ama benzer
metinlerle** karşılaştırıyoruz. Bilim dilinde bunlara **null** denir: "aradığımız şeyin olmadığı dünya" örnekleri.

**Benzetme:** Bir zarın hileli olup olmadığını anlamak için onu hilesiz zarlarla karşılaştırırsınız. Burada da gerçek metni,
aynı harf alışkanlıklarına sahip ama içine kimsenin mesaj koymadığı metinlerle kıyaslıyoruz. İki tür sahte metin kullanıyoruz
(md. 106a, 109):

1. **Harf zinciri sahte metni (Markov-2):** Bilgisayar, Kur'an'da "hangi iki harften sonra hangi harf gelir" alışkanlığını
   öğrenir ve harf harf yeni bir metin yazar. Yerel harf düzeni aynıdır, gizli ritim yoktur.
2. **Sözcük karıştırma:** Aynı sûrenin sözcükleri sûre içinde karıştırılır. Sözcüklerin içi bozulmaz. Yan yana duran sözcüklerin
   türü de korunur: başında "el" var mı, son harfi ne? Bu, sıfat-isim uyumu gibi doğal düzeni sahte metne taşır.

**Karar kuralı (md. 106a, 108):** T3'ün "evet" demesi için gerçek metin **iki sahte metin türünden de** ayrışmalı.
Ayrıca iki karşılaştırmada öne çıkan ritim aynı olmalı ya da biri ötekinin katı olmalı (ör. 7 ve 14). İkisinden biri
yetmez. Her karşılaştırmada şans payı en çok %5'tir (α = 0,05).

## 3. Hangi aşamalardan geçiyoruz?

**Aşama 0 (bitti):** Yalnız **yapay metinlerle** çalışıldı. Yapay metinlerin içine bilerek gizli mesaj gömüldü ve şu soruldu:
"Alet bunu bulabiliyor mu?" Buna **güç analizi** diyoruz. Benzetme: Bir metal dedektörünü, kumun içine kendi elinizle
gömdüğünüz bir anahtarla denemek.
Sonuç şuydu (yalnız yapay metinde, tek sahte metin türüyle): Mesaj metnin %10'unu kaplıyorsa alet bunu hemen her denemede buldu.
%5'te bazı yapay dillerde ancak yarı yarıya buldu (0,525). %1'de neredeyse hiç bulamadı.

**Aşama 1 (sürüyor):** Bu aşamanın **ön-kaydı** yazıldı. Ön-kayıt, ölçümden önce kuralların yazıldığı belgedir. Maçtan önce
yazılan kural kitabı gibi düşünün: Sonucu görünce kural değiştirilemez. Belge henüz **dondurulmadı**, yani son hâline gelmedi.
Sıra şöyle:

1. **Kapı koşusu (şimdi):** Alet önce yine yalnız yapay metinlerde sınanır. Bu kez soru şu: "İçinde hiçbir mesaj yokken alet
   yanlışlıkla 'buldum' diyor mu?" Sekiz farklı yapay dil var. Bazıları Arapçanın kök-kalıp yapısını, sıfat uyumunu
   taklit ediyor. Her dilde 500 deneme yapılır. Yanlış alarm sınırı aşılırsa (500'de 37'den fazla) **kapı düşer**. O zaman
   tasarım dondurulmaz, size geri dönülür (md. 106a). Benzetme: Terazi, bilinen ağırlıklarla ayarlanmadan gerçek yük tartılmaz.
2. **Güç ölçümü:** Kapıdan sonra yapılır. Alet iki sahte metin türüyle birlikte gömülü mesajı ne kadar iyi buluyor, yeniden
   ölçülür. Ayrı bir onayla başlar.
3. **Kur'an kipi ve dondurma:** Kur'an'ı okuyacak kısım yazılır ve denetlenir. Ardından ön-kayıt dondurulur. Dondurma sizin
   kararınızdır (Seviye 3).
4. **Gerçek koşu:** Projenin ana toplu testi **T2'den sonra** yapılır (md. 71c). Kur'an metnine ilk dokunuş budur.

## 4. Şu an neredeyiz?

- 10 Aralık akşamı **kapı koşusu sizin Windows bilgisayarınızda sürüyor.** Yöneticinin bildirdiğine göre 13 işçiyle
  (paralel çalışan 13 işlem). Toplam **4 500 birim** var: 8 yapay dilin her birinde 500 deneme, artı fâsıla kolu için 500
  deneme. Kılavuzun kaba hesabı: süre ≈ 20 saat ÷ işçi sayısı. Koşu başlamadan önce kurulum denetimi (duman) geçti. Sonuç iki kez
  "Linux ile bayt eşit" çıktı, yani aynı kod iki bilgisayarda aynı sonucu verdi.
- **Körlük kilidi:** Kapı dosyası Kur'an verisini **açamaz**. Açmaya kalkarsa kendini durdurur. Böylece aleti ayarlarken
  Kur'an'a "gizlice bakmak" olanaksız olur.
- **Neden Windows?** Kapı tam olarak belirli bir Python sürümünü istiyor (3.13.18). Ekip WSL2'yi (Windows içinde Linux) önerdi,
  siz "(b) Doğrudan Windows" dediniz (md. 120). Dosya buna göre uyarlandı ve yeniden denetlendi.
- **Neden aynı bilgisayar?** md. 124 ile Kur'an koşusu da **aynı makinede, aynı ortamla** yapılacak. Mantık şu: Ayarı hangi
  terazide yaptıysak, gerçek tartıyı da o terazide yaparız. Kur'an'da çalışacak kod, kapıda sınanan kodun kendisidir (md. 122).
- Koşu sürerken depoda hiçbir dosya değiştirilmez. Kapı dosyası değişirse koşu geçersiz sayılır (md. 119). Elektrik kesilirse
  aynı komutla kaldığı yerden sürer (md. 118).

## 5. Sonuç gelince ne diyebiliriz, ne diyemeyiz?

**Olumlu sonuç çıkarsa:** Bu **"gizli mesaj var" demek değildir.** Yalnız şunu söyler: "Metinde, bu iki tür sahte metnin
taşıdığından fazla bir ritim var." Bu ritim kafiyeden, nakarattan ya da sözcükler arası doğal düzenden de gelebilir.
Bunları ayırmak için ek kollar var (nakarat çıkarılmış, kafiye yerinde tutulmuş, listeler çıkarılmış). Ama bu kollar
hükmü değiştirmez, yalnız yorumu yönlendirir. Ayrıca:
- Sonuç **"Kur'an içi"** etiketi taşır. Başka Arapça metinlerle (kontrol korpusu) karşılaştırma yapılmadan "Kur'an'a özgü"
  denemez (md. 53d).
- Yanlış alarm güvencesi, iki sahte metin türünden en az birinin "doğru sahte metin" olmasına bağlıdır. Arapça için bu bir
  varsayımdır. Kanıt yalnız yapay metindeki kapıdır.
- Aile 3'ün bütün aşamaları birlikte düşünülünce şans eseri en az bir yanlış alarm olasılığı **%20'ye kadar** çıkabilir.
  Bunu siz kabul ettiniz (md. 106b, "her aşama ayrı aile").

**Olumsuz sonuç çıkarsa:** Bu da **"gizli mesaj yok" demek değildir.** Yalnız "bu aletin görebildiği türden bir şey
bulunamadı" demektir. Alet şunları göremez: 25 harften uzun ritimler, çok seyrek gömmeler (ELS tipi atlamalar), sözcük
seçimiyle saklanan mesajlar, sayısal kodlar. Raporda "şifre yoktur" cümlesi kurulmaz (§10).
Bir dürüstlük notu: Raporda kullanılacak "null sonuç şunu dışlar" cümlesini siz olduğu gibi bıraktınız (md. 106c). Ekip bu
cümlenin Aşama 0 kanıtından biraz geniş olduğunu söyledi. Örneğin %5'lik blokta güç 0,525'ti ve 0,80 eşiğinin altında
kaldı. Bu çelişki notu cümlenin hemen altına basılacak.

**Her iki durumda da** sonuç kaydedilir. Null sonuçlar da olumlu sonuçlar kadar özenle yazılır.

## 6. Sizin verdiğiniz kararlar (sizin sözünüzle)

- md. 71c: Gizli mesaj programı — "Aşama 0 şimdi"
- md. 71d: Harf tabanı — "Rasm-2 + iskelet" (28 harfli ana yazım, noktasız iskelet yan kol)
- md. 71e: ELS / sayısal kod — "Tek sıkı ön-kayıt" ("19" türü sayı araması açılmadı)
- md. 77: Dönüşüm tablosu — "(b) Önce metin_tarihçi"; md. 77a: iskelet — "(a) Konumlu, 18 sınıf"
- md. 78: Aşama 1 testi — "(a) Yalnız T3 test"
- md. 79: Dönüşüm tablosu dondurma — "(a) Taslak 2 donsun"
- md. 106a: Yakın mesafeler — "(c) İkinci karşılaştırma" (sözcük karıştırma eklendi)
- md. 106b: Şans payı — "(c) Her aşama ayrı aile"
- md. 106c: Güç cümlesi — "(b) md. 78 cümlesi aynen"
- md. 107: Kırılgan etiketi — "(b) md. 28g aynen"
- md. 108: İki karşılaştırmanın birlikte okunması — "(c) Aynı ya da katı periyot"
- md. 109: Sözcük karıştırma biçimi — "(b) Komşu tür korunarak"
- md. 110a: T4 testleri — "(b) Hiç hesaplanmasın"; md. 110b: harf zinciri — "(a) Tek model"
- md. 111: Ayrıştırma kolları — "(b) Kafiye yerinde tutularak"
- md. 112a: Ham kol — "(a) Koşulmasın"; md. 112b: kapı ölçütü (iii) — "(c) Yalnız raporlansın"
- md. 113: Ayrıntı paketi V-1…V-8 — "(a) Toplu onay"
- md. 114: Mod C'de periyot hesabı yapıldı mı — "Hatırlamıyorum"
- md. 115: Nakarat kolu — "(a) İlk geçiş kalsın"
- md. 116: Liste ayetleri — "(b) Orta — 67 ayet"; md. 117: "(b) Geniş okuma — 68 ayet"
- md. 118: Kesinti — "(a) Kaldığı yerden sürsün"
- md. 119: Kapının sırası — "(a) Erken başlasın"
- md. 120: Kapının ortamı — "(b) Doğrudan Windows"
- md. 121: Üç ölçüm ayrıntısı — "(a) Üçü yazıldığı gibi onay"
- md. 122: Kur'an kipinin çekirdeği — "(a) Aynı parça (içe aktar)"
- md. 123: Üç harfli ilk ayet (ör. 2:1 الٓمٓ) — "(a) Gözlenen hâliyle kalsın"
- md. 124: Kur'an koşusunun yeri — "(a) Aynı platform (Windows)"

**Sizi bekleyenler (sırası gelince):** kapı sonucu ve denetimi, güç ölçümüne onay, Mod C körlük etiketinin yazımı (md. 114),
dondurma kartı. Gerçek koşu T2'den sonra.
