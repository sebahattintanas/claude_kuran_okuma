# Okuma 2 — plan taslağı (yönetici, 2026-12-07)

Dayanak: KARARLAR md. 84 (amaç, kapsam, insan etiketleyici), ekip masası tur 1 sentezi `notlar/ekip_masasi/okuma2_tur1/SENTEZ.md`.
**Durum: TASLAK.** Evrelerin her biri kendi kararlarıyla açılır; Seviye 2–3 kararlar kullanıcıya tek tek sorulur. Bu taslak hiçbir şeyi dondurmaz.

## Yönlendirici ilke (md. 84b, kullanıcının sözü)
"Okuma kapsamı: Kur'an ne anlatıyor, kendi anlatısında kavramlar neler, hangi uçlara dokunuyor; her tanım Kur'an'a dayalı olacak şekilde."
Buradan çıkan üç soru her ayette sorulur:
1. **Ne anlatıyor?** — anlatı birimi: kim konuşuyor, kime, hangi kipte (anlatı / hüküm / çağrı / tasvir / soru / yemin / söz aktarımı), hangi sahnede.
2. **Hangi kavramlar?** — ayette geçen kavramlar ve Kur'an'ın onları **kendi içinde** nasıl tanımladığı: tanımlayan ayetler, eş, karşıt, örnek, sonuç.
3. **Hangi uçlara dokunuyor?** — kavramların metin içinden çıkan kutupları ve sınırları (ör. karşıt çiftler, iki uç arasındaki geçişler); uçlar önceden dışarıdan verilmez, metnin kendi eşleştirmelerinden çıkar.
"Kur'an'a dayalı tanım": birincil tanım kaynağı metnin kendisidir (ayet içi ve ayetler arası tanım). Dış sözlük, tefsir ya da kuram yalnız ikincil not olarak, ayrı alanda ve etiketli girer.

## Evre 0 — Taban ve altyapı (okuma öncesi; kör okuma başlamadan biter)
| İş | Sorumlu | Seviye |
|---|---|---|
| md. 83 uygulaması: `tablolar/metin_duzeltme.json` + yükleyici, dişli kol, yeni Aile 3 parmağı | metin tarihçi, kriptolog, denetçi | 1–2 (karar alındı) |
| Türetilmiş alanların (`ar_saf`, `harf`, `mora`, `fHz`, `ebced`, `mod19`) üretici betiklerinin depoda yeniden yazılması; eski alanlarla SHA / diff karşılaştırması | metin tarihçi, denetçi | 1; fark çıkarsa 3 |
| Taban künyesi dosyası (kaynak, sürüm, rivayet, ham / türev SHA, düzeltme katmanı) | metin tarihçi | 1 |
| `anahtar_denetim` ve öteki denetim tabanlarının yenilenip dondurulması | denetçi, temsilci | 1 |
| Açık dil borçları: aday 968 (ٱلسَّمَٰوَٰت GEN), 1038 (Hârûn ACC), lâ NEG / PRO | dilbilimci | 3 (`morph_duzeltme`) |
| 23:87 / 23:89 P0'ının (aday 487) Tanzil tanıklığıyla kapatılması | metin tarihçi | kullanıcı |
| Meal tabanı (Diyanet dış kaynak mı, Okuma 1 çevirisi mi, yeni meal mi) | dilbilimci | 3 |
| Rol kartı çelişkilerinin düzeltilmesi (dilbilimci meal kaynağı; kozmolog "fizik okuması") | yönetici | 3 (usul) |

## Evre 1 — Şema ve kod kitabı (ekip masası tur 2 → ön-kayıt → dondurma)
- **Alan grupları** (tur 1 kartlarından; tur 2'de ilke 1–3'e göre yeniden düzenlenecek):
  - *Metin katmanı:* `metin_sha`, kıraat bayrağı, rasm özelliği, sayım farkı.
  - *Dil katmanı:* token adresi, `morph_suphe`, `irab_islev`, karşılık + kaynağı, `meal_hiza`, meal sürümü.
  - *Anlatı katmanı (ilke 1):* konuşan, muhatap, hitap biçimi, alıntı derinliği, anlatı kipi, sahne / zaman, aktör + rol, Rab göndergesi.
  - *Kavram katmanı (ilke 2):* kavram kimliği (lemma / kök bağlı), ayetteki işlevi (tanımlanan / tanımlayan / örnek / karşıt / sonuç), Kur'an içi tanım bağlantıları (hangi ayetler).
  - *Uç katmanı (ilke 3):* kavramın metin içi kutbu ya da sınırı, eşleştiği karşıt, geçiş işareti.
  - *Mercekler:* 🜂 donmuş lemma tetikli (K1–K4); fizik yorumu ayrı dosyada (karar bekliyor).
  - *Okuma izi:* okuyucu, tarih, şema sürümü, körlük durumu, "kaynağı tanıdı mı".
  - *Soyağacı:* her türetilmiş alan için üretici betik + SHA + girdi SHA + karar maddesi.
- Her alan için: tanım, değer kümesi, örnek ayet, "kural mı el mi", T / E / K sınıfı (kontrol korpusuna taşınabilirlik), zorunlu mu.
- **Keşif günlüğü** (`kesif_gunlugu.jsonl`, yalnız eklenebilir) ve **karar kuyruğu** (`KUYRUK_okuma2`); okuma sırasında numaralı aday açılmaz.
- **Uyum planı** (matematikçi): κ / PABAK / Krippendorff α, sûre kümeli bootstrap, yorum bantları 0,80 / 0,67; uyum kestirimdir, aile paydasına girmez.
- **Körlük kuralları:** kör okuyucu Okuma 1 kayıtlarını, araç çıktılarını (yıldız, tetik, eski not, aday) görmez; girdi betikle üretilir ve sızıntı taraması yapılır.
- Çıktı: `ONKAYIT_okuma2_sema.md` → kullanıcı onayı (Seviye 2 tanımlar) → dondurma (Seviye 3).

## Evre 2 — Pilot (tek sûre)
- Aday sûre: 37 (Saffât; dilbilimcinin önerisi — aday 1037 / 1038 vakaları, ikil, özel ad i'râbı). Seçim kullanıcının.
- İki kör ajan okuyucu + denetçi; sûre sonu sade özet (anlatıcı).
- Kullanıcı etiketlemesinin bir kısmı (md. 84c) pilotta denenir: kod kitabı anlaşılır mı.
- Pilot ölçer: şemanın işleyişi, kayıt süresi, karar kuyruğunun gerçek boyu, uyum.
- Pilot sonrası şema düzeltmesi serbesttir; ardından şema **yeniden donar** (Seviye 3). Pilot kayıtları ana veriye ancak donmuş şemaya uyarsa girer.

## Evre 3 — Tüm metin (6236 ayet, mushaf sırası)
- Gece çalışması: zamanlanmış görev; ayrı dal / klasör, `main`'e ve KARARLAR'a gece yazılmaz; sabah karar kuyruğu (en fazla 3 kart ya da 1 toplu Seviye 2 paketi).
- Blok sonu otomatik denetim; sûre sonu %10 tabakalı örneklem denetimi; bölüm sonu kör etiketleme + κ.
- Pano depodan betikle üretilir (`sunum/pano_uret.py`); ilerleme `ilerleme.jsonl`.
- Gerçek koşu ve dondurma gece yapılmaz.

## Evre 4 — Körlüğün açılması ve uyum
- Bütün kör kodlar donduktan sonra Okuma 1 kayıtları tek seferde açılır (Seviye 3).
- Uyum raporu: Okuma 1 ↔ Okuma 2, ajan ↔ ajan, ajan ↔ kullanıcı (~60 ayet, md. 84c).
- Ayrışmalar: hakem kararı (kullanıcı sorusu bekliyor); ikisi de kayıtta kalır.

## Evre 5 — Okuma 2'nin ürünleri
- Kur'an içi kavram haritası: kavramlar, Kur'an'a dayalı tanımları, uçları.
- Anlatı haritası: kim, kime, ne anlatıyor.
- Ardından kontrol korpusu aşaması (md. 53d) — taşınabilir (T) alanlarla.

## Açık kararlar (sırayla sorulacak)
1. Pilot sûre seçimi (Seviye 2).
2. Meal tabanı (Seviye 3, dış kaynak).
3. i'râb borçları 968 / 1038 ve `morph_duzeltme` (Seviye 3).
4. 23:87 / 23:89 P0 kapatma.
5. Körlük düzeyi (dil katmanı yarı kör mü).
6. Ayrışmada hakem.
7. Gece çalışmasında temsilci Seviye 1 onayı.
8. Uyuşmazlıkların size geliş biçimi.
9. 🜂 fizik yorumu biçimi; tetiksiz kozmik içerik.
10. Kontrol metninden kör parça; Kur'an tarafının otomatik hattan geçmesi.
11. Kıraat / nüzul kaynakları (dış kaynak).
12. Pano paylaşımı; fizikçi mercek metinleri; özet sıklığı ve "Sade" satırı.

## İş bölümü notu (2026-12-08)
Evre 0 ve bütün kullanıcı kararları: sabah oturumu (zamanlanmış görev). Evre 1 şema turu: ayrı ("gece") oturum — ekip masası tur 2 (`notlar/EKIP_MASASI.md`).
Evre 1'den çıkan kararlar `notlar/KUYRUK_okuma2.md`'ye yazılır ve sabah oturumunda sorulur.
