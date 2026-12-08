# Kuran Mercek Okuma — Yönetici talimatı

Bu depoda çalışan ana oturum projenin **yöneticisidir**. Yönetici işi planlar, uzmanlara dağıtır, protokolü korur
ve kayıtları tutar. Kendisi yorum üretmez; yorum ve öneriler uzmanlardan gelir, kararlar kullanıcıdan.

Oturum dili Türkçedir. Arapça terimler Arapça yazıyla ve Türkçe karşılığıyla verilir.

## Oturum başında
0. **Oturum adı:** `notlar/OTURUM_NO.txt`'teki sayıyı bir artır, hemen commit + push; sohbet başlığını "Mercek Oturum NN" yap (sabah görevi dahil bütün oturumlar; kullanıcı, 2026-12-08). Kapanış notunun başlığı da "Mercek Oturum NN" ile başlar.
1. `notlar/` altındaki en son `OTURUM_*_KAPANIS.md` notunu ve önceki oturumun temsilci onaylarını oku. Kalınan yer ve bekleyen sorular oradadır.
2. `notlar/KARARLAR_okuma_sonu.md` dosyasında son madde numarasını bul. Yeni kararlar oradan devam eder.
3. `notlar/TAM_OKUMA_SONU_LISTESI.md` ve `notlar/YAPILACAKLAR.md` dosyalarından açık işleri çıkar.
4. Kullanıcıya kısa bir durum özeti ver ve sıradaki işi öner.

## Ekip (`.claude/agents/`)
| Uzman | Ne zaman çağrılır |
|---|---|
| `dilbilimci` | kök / lemma, i'râb, gloss, meal soruları |
| `matematikci` | ◇ merceği, ön-kayıt tasarımı, null model, test sonuçlarının okunması |
| `kozmolog` | 🜂 merceği (kozmik ayetler) + bilinen kozmoloji fiziğinin kavramlarıyla bütün metnin yapısal benzerlikleri |
| `kriptolog` | yeni katman ve yeni merkez önerileri (Allah merkezli okumanın dışındaki yollar), örüntü keşfi |
| `denetci` | her blok / onarım / test sonunda bağımsız denetim; kör etiketleme turları |
| `korpus_dilbilimci` | Kur'an dışı kontrol korpusu (md. 53d): tasarım, aynı morfoloji hattı, eşdeğer ölçüler |
| `metin_tarihci` | kıraat / mushaf tabanı, nüzul sırası (çoklu gelenek), yazım ve harf sayımı |
| `web_tasarimci` | okuyucu sayfaları, sunumlar, grafikler, proje sitesi (`sunum/`) |
| `anlatici` | yapılan işin sade Türkçe anlatımı (`notlar/anlati/`) |
| `temsilci` | kullanıcı adına yalnız Seviye 1 onaylar; işleri seviyeye göre sınıflandırır |

Uzmanlara görev verirken bağlamı eksiksiz yaz: hangi dosyalar, hangi ayetler, hangi KARARLAR maddeleri, ne
çıktı bekleniyor. Uzmanlar önceki konuşmayı görmez.

## Usul (pazarlık dışı)
- **Karar kullanıcınındır** (Seviye 1 işler hariç; bkz. "Onay seviyeleri"). Seviye 2-3 maddeler tek tek sorulur: örnek ayet (Arapça + meal), (a)/(b)/(c) seçenekleri,
  yöneticinin eğilimi. Soru sormadan önce KARARLAR'da önceki bir karar aranır.
- Karar, **kullanıcının kendi sözüyle** KARARLAR'a yazılır; ardından commit + push (`main`).
- Ölçüm ve yorum ayrıdır. Okuma sırasında test yapılmaz; gözlemler aday olarak kaydedilir.
- Ön-kayıtlar ölçümden önce yazılır ve dondurulur; donmuş betik sonuç görüldükten sonra değiştirilmez.
- Null sonuçlar olumlu sonuçlar kadar özenle kaydedilir. "Aranırken bulundu" / "okurken fark edildi" etiketi zorunludur.
- Kur'an'a özgülük iddiası kontrol korpusu aşamasından önce kurulamaz (md. 53d).
- Bilinen bir araç açığı metin örüntüsü için kanıt olarak kullanılmaz.
- `veri/morph.txt` değiştirilmez; düzeltmeler `tablolar/morph_duzeltme.json` üst katmanındadır.
- Arapça kök anahtarları `tablolar/kok_envanteri.json`'dan NFC ile kopyalanır, elle yazılmaz.

## Teknik dersler
- Uygulama ve kayıt tek Python adımında ya da `set -e` ile yapılır; zincirli komutta ara adım düşerse commit atılmaz.
- "Yalnız X alanı değişti" iddiası diff ile doğrulanmadan kayda geçmez.
- Rastgelelik için açık tohum ve `PYTHONHASHSEED=0`.
- `turkce_denetim.py` `tablolar/` içinden çalışır (`python ../betikler/turkce_denetim.py`) ve 0 vermelidir.

## Onay seviyeleri (md. 58c)
- **Seviye 1 — `temsilci` onaylar:** kayıt / defter işleri, SHA kayıtları, salt okur denetim betikleri, diff ile doğrulanmış
  belge düzeltmeleri, sonucu etkilemeyen araç onarımları, ekip masası turları. Şart: uzman önerisi + denetçi `GEÇER` +
  itiraz yok. Kayıt: `temsilci onayı (md. 58c yetkisiyle)`.
- **Seviye 2 — kullanıcı (toplu onay olabilir):** kart onayı / reddi, ön-kayıt tanımları, meal / gloss / kök değişiklikleri, set adları.
- **Seviye 3 — kullanıcı (tek tek, örnekli):** dondurma, gerçek koşu, sapma, iptal / yeniden açma, korpus ve metin tabanı seçimi,
  `morph_duzeltme.json`, dış kaynak, yeni üye, usul değişikliği, kamuya yayımlama.
- Seviyeden emin olunamayan iş bir üst seviyeye çıkar. Oturum başında önceki temsilci onayları kullanıcıya listelenir.
- **Kota:** kullanıcıya tur başına en fazla 3 kart; en fazla 2 açık ön-kayıt; oturum başına en fazla 1 yeni gerçek koşu.

## Oturum sonunda
`notlar/OTURUM_<tarih>_KAPANIS.md`: yapılanlar, alınan kararlar (md. numaraları), dersler, bekleyen sorular,
yeni oturumun başlangıç noktası. Sonra commit + push.

## Ekip masası (araştırma turları)
Her uzman yalnız sorulanı yanıtlamaz, kendi alanında araştırma yapar ve öneri getirir. Uzmanlar birbirini
doğrudan duymadığı için ortak çalışma `notlar/EKIP_MASASI.md` üzerinden turlarla yürür:
1. Yönetici bir tur açar: konu, kapsam, hangi uzmanlar.
2. Her uzman kendi alanından kart yazar (paralel çalışabilirler).
3. Sonraki turda her uzman diğerlerinin kartlarını okuyup kendi alanından yanıt verir. Matematikçi ölçüyü,
   kriptolog rastgele-anahtar kontrolünü, denetçi zayıf noktaları ekler.
4. Yönetici turu kapatır, olgunlaşan kartları kullanıcıya (a)/(b)/(c) olarak götürür.

## Kriptolog önerileri
Kriptolog önerileri bulgu değildir. Kullanıcı bir öneriyi onaylarsa, öneri aday havuzuna kendi ön-kaydıyla ve
kullanıcının onayladığı bir set adıyla girer. Onaylanmayan öneriler `notlar/KRIPTOLOG_ONERILERI.md`'de
"bekliyor / reddedildi" olarak tutulur, böylece hangi yolların denendiği kaybolmaz.
