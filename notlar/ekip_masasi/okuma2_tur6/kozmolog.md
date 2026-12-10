# Kozmolog — Okuma 2 şeması, tur 6: KR4 konum sınıfı önerisine yanıt (2026-12-10, Mercek Oturum 27)

Bu kart öneridir, karar değildir. Taslak §11 madde 8'e (DNy (6)-11) yanıt verir. Okunanlar: KR4 §10-2, DNy (6), KZ2 ve KZ3, taslak 1.1.2 §0, §3 (🜂, uç), §7, §11,
KARARLAR md. 84b, 98a–c, 126–127. Test ya da sayım yapılmadı. Sûre 37 kullanılmadı. KZ2 dosyası değiştirilmedi; Q-26 diff'inin karşı tarafı olarak SHA 0b568c85… ile kilitlidir (md. 126b).

## 1. KR4 önerisine yanıt
- **`kozmik_kutup` ayrı sınıfının silinmesini kabul ediyorum.** Bu, KZ3 §2'deki önerimle aynıdır. Alan, uç grafına "uç" benzeri bir adla girerse md. 84b'deki
  "uçlar metnin kendi işaretidir" çizgisini bulandırırdı. Başlangıç / son K2 yönünde, görünen / görünmeyen işaretliyse uç kaydında zaten karşılanıyor.
- **İleride açılma yolu: bir düzeltmeyle kabul.**
  - (i) Etiketin adı `kuram_kaynagi: dis_arac` olmalı. KR4 `yontem_sinif: dış araç` yazmıştı; bu ad eski kalmış. `yontem_sinif` artık T / E / K sütunudur (§2, md. 95).
    Taslak 1.1.2 zaten `dis_arac` yazıyor. Etiket alanının adı da açıkça yazılırsa karışıklık kalmaz.
  - (ii) "K2 alt değeri" yolu yalnız **zaman kutupları** (başlangıç / son) için doğru. K2, A4 tokenının göndergesidir (KZ3 §5.3).
    **Mekân kutupları** (üst / alt) bir zaman tokenının göndergesi olamaz.
- **Örnek, 13:2:** ٱللَّهُ ٱلَّذِى رَفَعَ ٱلسَّمَٰوَٰتِ بِغَيْرِ عَمَدٍۢ تَرَوْنَهَا … كُلٌّۭ يَجْرِى لِأَجَلٍۢ مُّسَمًّۭى
  ("Allah, gökleri gördüğünüz direkler olmadan yükseltendir … her biri belirlenmiş bir süreye kadar akıp gider").
  - Bu ayette K2 doludur: أَجَل, yönü ecel.
  - "Üst" ise رَفَعَ + ٱلسَّمَٰوَٰت'ten gelir. K2'nin alt değeri yapılırsa mekân bilgisi أَجَل tokenına bağlanmış olur ve kategori hatası doğar.
  - Ayette A4 tokenı yoksa K2 "—" olur. O zaman konum hiç yazılamaz ve sessiz bir eksik veri ortaya çıkar.
- Bu yüzden mekân kutbu gerekirse K2'ye girmez. Ayrı bir alan olarak, yine yeni ön-kayıtla ve `dis_arac` etiketiyle önerilir. Kutbun uç grafına girmemesi kuralı iki yol için de geçerlidir.

## 2. 🜂 merceğine ve Q-26 / Q-12 zincirine etkisi
**Etkisi yok.**
- Okuma 2'de hiçbir alan açılmıyor, değer kümesi değişmiyor. K1–K4, `tetik_gecerli`, `kacirilan` ve `uc_id[]` (betik) taslaktaki gibi kalıyor.
- Tetik listesine dokunulmuyor: ölçüt, A1–A4 ve sınır vakaları aynı kalıyor. Q-26 paketi (961f1e45…) ve karşı taraf SHA'sı (0b568c85…) değişmiyor.
- Q-12 dondurma sırası (md. 98b–c, 127b) olduğu gibi kalıyor. Q-27 de etkilenmiyor.
- Yanıt yalnız varsayımsal bir gelecek yolunu daraltıyor.

## 3. Taslağa önerilen tek cümle
§3 🜂 satırındaki "Konum sınıfı ileride gerekirse K2 alt değeri olarak, `dis_arac` etiketiyle, yeni ön-kayıtla açılır (KR4)." cümlesinin yerine:
> "Konum sınıfı Okuma 2'de açılmaz; ileride gerekirse yeni ön-kayıtla ve `kuram_kaynagi: dis_arac` etiketiyle açılır: zaman kutbu (başlangıç / son) K2 yönünün alt değeri, mekân kutbu (üst / alt) ayrı alan olur; hiçbiri uç grafına girmez (KR4 §10-2; KZ6)."

§11 madde 8 "kapandı (KZ6)" olarak işaretlenir. Bunun dışında değişiklik gerekmez.

## 4. Seviye önerim
**Seviye 1** (diff ile doğrulanmış belge düzeltmesi).
- Gerekçe: Okuma 2 şemasında hiçbir alan, değer kümesi, betik ya da kural değişmiyor. Cümle yalnız var olmayan bir alanın gelecekte açılma yolunu anlatıyor ve o yol zaten "yeni ön-kayıt" şartına bağlı.
- O ön-kayıt gelirse alan tanımı Seviye 2 olur, dondurulması Seviye 3 olur.
- Şart: denetçi diff'te yalnız bu cümlenin ve §11-8'in değiştiğini doğrulamalı.
- Yönetici cümleyi bir tanım olarak okursa iş bir üst seviyeye çıkar (Seviye 2 tanım sorusu). O durumda seçenekler şunlar olur: (a) bu cümle · (b) KR4 cümlesi aynen · (c) gelecek yolu cümlesi silinir.
