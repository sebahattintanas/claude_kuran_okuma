# Q-12 — 🜂 tetik listesinin dondurulması · Seviye 3 · kullanıcı kartı (yönetici, Mercek Oturum 27, 2026-12-10)

Kaynak: kozmolog taslağı `notlar/okuma2/Q12_DONDURMA_KARTI_TASLAK.md` (ayrıntı, gruplar, Ek A tam liste); denetim `notlar/denetim_okuma_sonu/rapor_q12_kart.md` (KALIR → bu kart B-1…B-10 ve E-1…E-6'yı işler);
koşu denetimi `rapor_q26_kosu.md` (GEÇER); diff `ciktilar/kor/q26/diff.json` (073dc524…365a). Sayılar yalnız diff'ten; Kur'an üzerinde sayım ya da test yapılmadı.

## Ne karar veriliyor
md. 98b (kullanıcı: "(a) A1–A4 ad lemmaları") kapsamı seçti ve "dondurma ayrıca Seviye 3" dedi. md. 98c (kullanıcı: "(a) Bağımsız ajan kurar") listenin 37'yi görmemiş
bir ajan tarafından **yeniden kurulmasını** ve diff'in raporlanmasını istedi. md. 98c, diff'in donacak listeye nasıl yansıyacağını **söylemez**; bu kart o boşluğu doldurur.
Ölçüt (md. 127a, pakette aynen): "fiziksel evrenin bir öğesini, bir zaman birimini ya da bir gök/yer olayını adlandıran ad lemması. Sınıflar: A1 — gök/yer · A2 — gök cismi · A3 — gece/gündüz · A4 — zaman birimi."

## Diff (birincil = 1. tekrar, md. 126a)
| Düzey | Ajan | KZ2 A | Ortak | Yalnız ajan | Yalnız kozmolog |
|---|---|---|---|---|---|
| **1. tekrar (birincil)** | 69 | 26 | 18 (sınıf farkı 1: فَلَك) | 51 | 8 |
| çoğunluk (≥ 2/3, ikincil) | 100 | 26 | 22 | 78 | 4 |
| kesişim (3/3, ikincil) | 62 | 26 | 18 | 44 | 8 |

- **Yalnız ajan (1. tekrar, 51):** gün vakitleri 24 (ضُحًى، سَحَر، عَشِيّ…), gök cismi 8 (شِعْرَى، أَهِلَّة، بُرُوج…), ufuk / doğu-batı 5, takvim birimi 3 (شَهْر، عام، حِجَج), deprem 3, mevsim 2, özel gün adı 3 (سَبْت، جُمُعَة، رَمَضان), belirsiz süre 3. **Hava olayı ve yeryüzü şekli yok** (1. tekrar A1'i dar okudu; 2. ve 3. tekrar bunlardan 30 lemma aldı).
- **Yalnız kozmolog (1. tekrar, 8):** بَحْر، جَبَل، رِيح، سَحاب (2. ve 3. tekrar seçti), حِين (yalnız 3. tekrar), ماء، أَجَل، أَبَدًا (hiçbir tekrar seçmedi; ajan notları: ماء "madde"; أَجَل T1–T2 "birim değil", T3 "belirli süre, ecel"; أَبَدًا "zarf").
- **Örnek, iki yönden (meal bellekten):**
  - Yalnız ajan — **9:36** إِنَّ عِدَّةَ ٱلشُّهُورِ عِندَ ٱللَّهِ ٱثْنَا عَشَرَ شَهْرًۭا — "Allah katında ayların sayısı on iki aydır." شَهْر (ay) KZ2'de yok; kozmolog bunu kendi eksiği sayıyor.
  - Yalnız kozmolog — **13:2** … كُلٌّۭ يَجْرِى لِأَجَلٍۢ مُّسَمًّۭى — "…her biri belirlenmiş bir süreye kadar akar." أَجَل (süre sonu) KZ2'de var; ajan üç tekrarda da almadı (T1–T2 notu "birim değil").

## Seçenekler
| | Ne donar | Lemma | md. 98b | Not |
|---|---|---|---|---|
| **(a)** | KZ2 A olduğu gibi; diff kayda eklenir; eksikler pilotta `kacirilan` ile görülür | 26 | uyumlu | Bilinen açık eksikler (شَهْر، عام، ضُحًى، مَشْرِق، أَهِلَّة…) pilotta bilerek kalır. |
| **(b)** | KZ2 A ∪ ajanın **1. tekrarı**; ortakta KZ2 sınıfı | 77 | uyumlu, ama yalnız 1. tekrar A1'i dar okuduğu için (bu diff'te görüldü; 2. ya da 3. tekrar birincil olsaydı (b) sapma olurdu) | Birleşim kuralı mekaniktir, ama **diff'ten sonra önerildi**: md. 126a 1. tekrarı diff raporu için birincil yaptı, listeyi kurmak için değil. Bedeli: `kacirilan` karma bir listenin (kozmolog + tek çekiliş) eksiklerini ölçer; sonraki denetim için bağımsız kurucu kalmaz; 1. tekrar üç çekilişin en dar A1 okumasıdır. Zayıf adaylar da girer (سَبْت، رَمَضان, belirsiz süreler); çok anlamlılık `tetik_gecerli` ile ayıklanır. |
| (b′) | KZ2 A ∪ ajanın **çoğunluğu** | 104 | **sapma** — 15 hava olayı lemması md. 98b'de seçilmeyen "(b) + atmosfer" kapsamıdır | Ayrı Seviye 3 sapma kararı gerektirir. |
| **(c)** | KZ2 A + ölçüte "açıkça uyan" gruplar, çoğunlukla sınırlı (kozmolog alt kümesi) | 66 | uyumlu (atmosfer yok) | **Grup sınırları diff görüldükten sonra kozmolog tarafından çizildi** ve birincil yerine ikincil düzeyi (çoğunluk) kullanır; 1. tekrarla kurulsa 26 + 43 = 69. |
| **(d)** | KZ2 A tetik olarak donar; ajanın 1. tekrar yalnız-ajan listesi (51) tetiklemeyen **gölge liste** olarak aynı kayıtta donar; pilottan sonra gölge eşleşmeleri `kacirilan` bulgularıyla betimsel olarak karşılaştırılır | 26 + 51 gölge | uyumlu | **Yeni analiz tanımı (Seviye 3)**; diff görüldükten sonra tasarlandı; eşik yok, betimsel. Ayrı dosya değil, Okuma 2 şema ön-kaydına (pilot bölümü) madde olarak girer. Açık ön-kayıt sayısı bugün 1 (Okuma 2 şeması; Aile 3 Aşama 1 md. 129 ile kapandı; sayım `OTURUM_2026-12-08_2_KAPANIS.md`). |

**Sade:** (a) kozmologun listesi aynen · (b) kozmolog + kör ajanın ilk listesi, kural gereği birleşir · (b′) her şey, hava olayları dahil · (c) seçilmiş gruplar · (d) kozmolog listesi tetikler, ajanınki yalnız sayılır.

## Bilinen sınırlar (her seçenekte)
1. **A1 ölçüt belirsizliği:** ajanın tekrarları "gök/yer"i iki ayrı biçimde okudu. Bu metin bulgusu değil, ölçüt metninin belirsizliğidir; ölçüt md. 127a ile donmuştur, pilot sonrası Seviye 2 soru olur.
2. **37 sızıntısı sorusu (md. 98c'nin amacı) açık:** KZ2'yi yazan kozmolog Okuma 1'de 37'yi okumuştu. Birincil düzeyde 8 lemmanın hepsi yalnız kozmolog tarafında; ikincil (çoğunluk) düzeyde bunların 4'ünü ajan da seçti. Ajan bu projede 37'yi görmedi; ajandan eklenen lemmalar proje içi maruziyetten gelen sızıntıyı taşımaz, ama model önbilgisi (sınır 3) kapatılamaz. Bu kart sızıntıyı ölçmez.
3. **Aynı model ve Kur'an önbilgisi:** kör ajan ile ekip uzmanları aynı model ailesindendir; ajanın notları Kur'an'a özgü anlam bilgisi taşır (ör. ساعَة "kıyamet", سَبْت "Sebt"). Körlük ihlali değil; kılavuz §5'teki kapatılamaz sınır (koşu denetimi Ö-5).
4. **فَلَك sınıfı:** 1. tekrar A1, çoğunluk ve KZ2 A2. Hangi seçenekte olursa olsun ortak lemmada KZ2 sınıfı (A2) kalır (yönetici önerisi; K1 değerini etkiler, tetik kümesini etkilemez). KZ2'nin A2'yi "gök cismi ve yolu" diye kurduğu açıklaması kozmologun bugünkü beyanıdır, KZ2 metninde yazılı değildir.

## Eğilim
- **Yönetici: (a).** Gerekçe: (a), diff görüldükten sonra hiçbir kural, alt küme ya da analiz eklemeyen tek seçenektir; md. 98b'nin öngördüğü yol (pilotta `kacirilan`, sonra "(b) ışık / atmosfer" kapsamının yeni ön-kayıtla yeniden sorulması) olduğu gibi işler ve diff bu genişlemenin kayıtlı girdisi olur. Bedeli gerçektir: شَهْر، عام، ضُحًى، مَشْرِق، أَهِلَّة gibi ölçüte açıkça uyan eksikler pilotta kalır ve `kacirilan`'da görünmesi beklenir. İkinci tercih (b): eksikleri hemen kapatır, ama birleşim kuralı diff'ten sonra önerildi ve md. 98b'ye uyması 1. tekrarın dar A1 okumasına bağlı (denetim E-3). md. 98c bağımsız kurmayı seçti; diff'in listeye nasıl yansıyacağını sizin bu kartta seçmeniz gerekir, karar metni bir yönü zorunlu kılmaz.
- **Kozmolog görüşü (ayrı, kendi listesi söz konusu):** (d), ikinci tercih (a); (b) ve (c) "diff'i listeye taşır, `kacirilan` karma bir listeyi ölçer" diye önermiyor.

## Dondurma kaydı (karardan sonra)
Betik üretir (`betikler/okuma2/k_tetik_dondur.py`, envanter anahtarlarından NFC; olmayan dizgede durur) → `tablolar/okuma2/k_tetik_listesi.json`; girdi SHA'ları: morph 742bfac5…, morph_duzeltme f0ab7100…, kok_envanteri 9c79c3ac…, KZ2 0b568c85…, diff 073dc524…; her lemmada `kaynak` (KZ2 / ajan_t1). Denetçi denetler. Ardından Q-27 sorulur.
