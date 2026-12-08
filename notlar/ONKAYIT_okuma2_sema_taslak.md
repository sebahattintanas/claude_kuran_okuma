# ÖN-KAYIT TASLAĞI — Okuma 2 kayıt şeması (Evre 1)

**Durum: TASLAK 0.1 — DONDURULMADI.** Yazan: yönetici ("gece" oturumu), 2026-12-08. Kaynak: ekip masası tur 2 kartları
`notlar/ekip_masasi/okuma2_tur2/{dilbilimci, kriptolog, matematikci, kozmolog, metin_tarihci, korpus_dilbilimci}.md`.
Bağlayıcı kararlar: md. 83, 84, 85, 86, 87. Bu taslak karar içermez; açık seçimler `notlar/KUYRUK_okuma2.md`'de, sabah oturumunda sorulur.
Ayrıntı her alanın kartındadır; burada yalnız iskelet, alan adları, sınırlar ve çakışmaların çözümü (öneri) var.

## 0. Yönlendirici ilke (md. 84b, kullanıcının sözü)
"Kur'an ne anlatıyor, kendi anlatısında kavramlar neler, hangi uçlara dokunuyor; her tanım Kur'an'a dayalı."
→ Üç içerik katmanı: **anlatı** (ne anlatıyor), **kavram** (Kur'an içi tanım), **uç** (metnin kendi karşıtlıkları). Dış sözlük / tefsir yalnız ayrı dosyada, ikincil, bağlantı grafına girmez.

## 1. Kayıt birimleri ve dosyalar (korpus dilbilimci + dilbilimci)
- Ana kayıt: sûre başına `okuma2/kayit/<sure>.jsonl`, ayet (birim) başına bir satır; içinde `tokenler[]` ve `iliskiler[]` alt kayıtları. Anlatı birimi kelime aralığıdır (söz birimi); ayet özeti betikle türetilir.
- Ayrı, yalnız eklenebilir dosyalar: `kenarlar.jsonl` (tanım bağlantıları, uç çiftleri), `dis_notlar.jsonl` (sözlük / tefsir, ikincil), `kesif_gunlugu.jsonl` (SHA zincirli), `karsilastirma/kozmik.jsonl` (md. 85i).
- Sürümlü JSON Schema + doğrulayıcı betik; `DEGISIKLIK.md`. Küçük sürüm alan ekler, büyük sürüm anlam değiştirir. Okuma ortasında büyük sürüm yok.
- Her kayıtta **`birim_turu`** (ayet / beyit / hadis metni / seci kesiti) — kontrol parçası (md. 85j) için.

## 2. Soyağacı (her satırda zorunlu; korpus dilbilimci A)
okuyucu kimliği + model / sürüm · tarih · şema ve kod kitabı sürümü · girdi SHA · metin tabanı + kol (`metin_taban.py`, md. 83 / 86) · körlük durumu · kaynağı tanıdı mı · kural mı el mi (kural ise üretici betik + SHA) · karar maddesi · değişiklik zinciri.
İlke: **üreticisi depoda olmayan türetilmiş alan belgesizdir, şemaya girmez** (Evre 0-B dersi).
Her alanda **T / E / K** etiketi; kavram ve uç katmanlarında ayrıca `yontem_sinif` (yordam taşınabilir mi) ve `icerik_sinif` (liste Kur'an'a özgü mü).

## 3. Katmanlar ve alanlar (özet; tanım, değer kümesi, körlük notu kartlarda)
| Katman | Sahibi | Alanlar (özet) | Kim doldurur |
|---|---|---|---|
| Metin | metin tarihçi | `adres`, okuyucuya opak `birim_no`, `metin_sha`, `kol`, `taban_sha`, `rasm_ozel`, `rasm_kaynakli`, `kiraat_bayrak` (bilinmiyor / yok / var / belirsiz), `add_farki`, `nuzul` (null, md. 85l), `kaynagi_tanidi`, `tahmin_adres`, `tanima_dogru` | çoğu kural; tanıma beyanı okuyucu; kıraat sonradan kuralla |
| Dil | dilbilimci | token `adres`, SHA'lar, `morph_suphe`, `irab_islev`, `karsilik` + kaynağı, `meal` / `meal_surum`, `meal_hiza` | okuyucu (kör); morph ham |
| Kavram | dilbilimci | kavram kimliği = morph lemması + `anlam_no` (envanter morph SHA'sıyla kapalı); `islev` (10 değerli kapalı liste; varsayılan `anma`); tanım kalıpları (K-HASR, K-ULAİKE, K-HUVE, K-SILA, K-SORU, K-NEFY, K-MESEL, K-ŞART, bedel / temyiz / sıfat, K-DİĞER — betik tetikler, okuyucu onaylar); tanım kenarları (ayet içi / bitişik okurken; uzak bağlantılar sûre sonunda donmuş konkordansla; `bulunus_yolu`: okuma / konkordans / hafıza) | betik + okuyucu |
| Anlatı | kriptolog | konuşan, muhatap, hitap biçimi (md. 72 kuralları açık), alıntı derinliği, kip, sahne, aktör + rol (metindeki lemmayla), Rab göndergesi, pasaj sınırı | okuyucu; kural ön-dolguları okuyucuya gösterilmez |
| Uç | kriptolog | Kat 1: donmuş işaret kalıp listesi (yedi tür: يَسْتَوِى eşitsizliği, iki grup أَصْحَٰبُ…/أَصْحَٰبُ…, مِنَ…إِلَى yön, بَلْ/لَٰكِنْ/أَمْ düzeltme, tıbâk, mukâbele, بَيْنَ ذَٰلِكَ ara durum) · Kat 2: okuyucu onayı; uç kaydı = kutup a / b (token + lemma), pencere, ilişki (karşıt / derece / geçiş / ara), yön · Kat 3: sûre sonunda betik uç grafı; okuyucu yalnız aynı kutbu birleştirir | betik + okuyucu |
| 🜂 Mercek | kozmolog | `k_tetik` (donmuş lemma listesi: gök/yer, gök cismi, gece/gündüz, zaman birimi; fiiller yalnız eşlikçi), `tetik_gecerli`, K1–K4, `cift`, `sira` (kelime sırası / bağlaç / işlev), `uc`, `kacirilan` | betik + okuyucu |
| Karşılaştırma (md. 85i) | kozmolog | ayrı dosya; klasik anlam önce; en az iki "benzemeyen yan" zorunlu; `guven` L / T / Y (Y = anakronizm bayrağı); etiket "karşılaştırma — eşleştirme değil"; sûre kilitlendikten sonra yazılır | kozmolog; dilbilimci + denetçi denetler |

## 4. Kod kitabı ve uyum (matematikçi)
- Her alan girişinde 12 zorunlu bölüm (tanım, değer kümesi, karar ağacı, sınır vakaları, örnek / karşı-örnek, birim, eksik değerler, kural / el, körlük notu …).
- Üç eksik değer: `uygulanmaz`, `belirsiz_metin`, `belirsiz_okuyucu`. Kapı alanlarında koşullu uyum + koşullu n.
- Uyum: nominal κ / α (seyrekte PABAK), sıralı α, çok etiketli MASI-α, meal için gönderge κ + içerik ortaklığı + dilbilimcinin kör 0/1/2 yargısı, ilişki kayıtları için kenar Dice / F1 + koşullu tür κ. Kümeli bootstrap (B = 10.000; tüm metinde sûre, pilotta 10 ayetlik 18 blok). Bant: nokta ≥ 0,80 ve %95 alt sınır ≥ 0,67; n < 30 ise bant yok. Uyum kestirimdir: p yok, aile paydasına girmez.
- Açık liste sorunu: kavram ve uç kimlikleri lemma envanterine çapalı (kapalı evren); hizalama H1 > H2 > H3; tür kümeleri pilottan sonra donar, sonra eklenen tür sapma.

## 5. Körlük ve okuyucu girdisi (metin tarihçi + korpus dilbilimci)
- Okuyucuya: düzeltilmiş ana kol (md. 83 / 86), hareke ve küçük harfler dahil; ۞ ve ۩ çıkar; yalnız opak `birim_no` (sûre adı / numarası yok; eşleme gizli dosyada).
- Girdi donmuş betikle üretilir (`betikler/okuma2_girdi.py` — yazılacak); manifest: taban SHA, girdi SHA, çıkarılan kod noktaları.
- Sızıntı taraması (paket çıkmadan): ilk okuma kayıtları, araç çıktıları (yıldız, tetik, eski not, aday), meal / gloss, çıpalar, z, sûre adı; `POS:` / `LEM:` parmak izleri.
- Genel kurallar açık (md. 85e). Kıraat bayrağı okuyucuya gösterilmez.
- Bilinen sınır: dil modeli okuyucu Kur'an'ı tanır → `kaynagi_tanidi`, `tahmin_adres` alanları; "hafıza" bulunuş yolu ayrı.

## 6. Pilot (sûre 37) ve tüm metin (matematikçi)
- Pilot: iki kör ajan okuyucu + denetçi; kullanıcı 20 ayet (18 bloğun her birinden 1 + rastgele 2; tohum `[37, 2026, 12, 8]`); 7 başarı eşiği (kartta). Pilot uyumu güvenilirlik raporu sayılmaz. Alanların %20'sinden fazlası değişirse ikinci pilot başka sûrede.
- Tüm metin: okuyucu A 6236 ayet; okuyucu B ~700–840 ayetlik tabakalı örneklem; kullanıcının kalan 40 ayeti bu örneklemden.
- Okuma 2'de numaralı aday açılmaz; gözlemler keşif günlüğüne.
- Not (kozmolog beyanı): sûre 37'yi ilk okumada kozmolog okudu; tetik listesini sınıf ölçütünden kurdu, 37 ayetlerinden değil. Pilotta kozmolog okuyucu olmamalı (öneri).

## 7. Katmanlar arası sınırlar (çakışmaların önerilen çözümü)
- **Karşıtlık:** tek yazım yeri uç kaydı (kriptolog); kavram kaydı yalnız `uc_id` gösterir; dilbilimcinin karşıt kenarları uç katmanına girdi olur.
- **Kozmik `uc`:** mercek kaydı ayrı uç yazmaz, uç kaydına `uc_id` ile bağlanır.
- **Morph:** kör okuyucu ham morph görür; i'râb taramasının (md. 85c) vakaları okuyucudan gizli "altın küme" olur ve hata yakalama duyarlılığı ölçülür — sabah kararı.
- **Kıraat:** okuma sırasında yok; sonradan kuralla.

## 8. Yazılması gereken betikler (Evre 1 sonu / Evre 2 öncesi)
`okuma2_girdi.py` (girdi + manifest + sızıntı taraması) · `okuma2_sablon.py` (boş kayıt) · şema doğrulayıcı · tanım kalıbı tetikleyici · uç işaret tetikleyici · 🜂 tetik · konkordans · uyum hesaplayıcı (önceden donar).

## 9. Sonraki adımlar
1. Tur 3: her uzman öteki kartları okur, sorulara yanıt verir, çakışmaları kapatır (ekip masası).
2. Denetçi: taslağın körlük ve soyağacı denetimi.
3. Sabah oturumu: `KUYRUK_okuma2.md` kararları.
4. Taslak 1.0 → kullanıcı onayı (Seviye 2 tanımlar) → dondurma (Seviye 3) → Evre 2 pilot.
