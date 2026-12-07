# Kart denetci-1 — Okuma 2 hazırlığı, tur 1 (2026-12-07)

Salt okur; dosya değiştirilmedi, ölçüm yapılmadı. Sayılar `ls`, `grep` ve kayıtlardan alındı.

## 1. Dersler (denetim açısından)
- **Türetilmiş alanın üreticisi depoda yoktu.** `ar_saf`, `harf` ve `mora` alanlarını yazan betik depoda yok. `betikler/` içinde 28 dosya `ar_saf` okuyor, yazan dosya yok. Hata ilk ayetlerde 25 harf (13 ayet) ve aylarca yakalanmadı (md. 83; `KMT2_metin_tarihci_degerlendirme.md` satır 34–36). Bütün denetimlerimiz **iç tutarlılığa** bakıyordu: diff, yeniden koşum, SHA eşitliği. Tabanın kendisi denetlenmiyordu. Bir SHA yalnız "değişmedi" der, "doğru" demez. Hatayı dış tanık (Tanzil 1.1) yakaladı, bizim denetimimiz değil.
- **"Yalnız X değişti" iddiaları.** md. 55a/b/j "yalnız transliterasyon" diyordu. Gerçekte 484 satır ◇ dışına taşmış ve kanıt silinmişti. Bunu dilim 3–4 denetimi yakaladı (md. 55n). Ders: kapsam iddiası alan düzeyinde tam diff ile doğrulanır.
- **Elle kopyalanan SHA.** md. 73a'da `8b755d…` yerine `b8755d…` yazılmış (md. 76 yazım notu, `rapor_K3_kosu.md` C1). Parmak dosyası doğruydu, kayıt yanlıştı.
- **Zincirli komut.** 8e1513c ve e7f2b32'de ara adım düştü, commit yine atıldı (`OTURUM_2026-12-06_2_KAPANIS.md:25`).
- **Bölüm denetimi düzeni (sûre 3–8) işe yaradı.** Okumayı görmemiş ayrı bir ajan altı sûrede **90** `bekleyen_ariza` dosyası üretti (8+16+16+19+21+10; `TAM_OKUMA_SONU_LISTESI.md` D; `ls yamalar`). Sûre 2 ve 9–114 (108 sûre) bu düzenden önce ya da dışında okundu ve **0** dosyaları var. Bu sıfır "hata yok" anlamına gelmez, "bakılmadı" anlamına gelir: bulgu sayısı denetimin varlığına bağlı. D bulguları da hâlâ (a)/(b)/(c) olarak sınıflanmadı.
- **Araç kuralları arasındaki çatışmalar** (bolum14↔22, 62/5↔2, 52/3) "elle kalanlar" olarak birikti. Denetim bunları görüyor ama çözümleri kimseye atanmadı.

## 2. Yeni okumada rolüm
- **Blok sonu:** otomatik denetimler (turkce_denetim, anahtar_denetim, boyut), kapsam diff'i, SHA'nın betikle yazıldığının sınanması. Hepsi betikle; yorum yok.
- **Sûre sonu (uzun sûrelerde 50 ayette bir):** %10 tabakalı rastgele örneklem. Tohum önceden yazılır, ayetleri okuma ajanı seçmez. Alan alan doğrulanır.
- **Bölüm sonu (≈ her 10 sûre):** kör etiketleme turu ve uyum ölçümü (bkz. 4).
- **Çalışacaklarım:** metin_tarihci (taban denetimi, dış tanık), matematikci (κ, örneklem büyüklüğü, tabakalar), dilbilimci (anlaşmazlıkların hakemi; ben hakem olmam), temsilci (yalnız Seviye 1 kayıtlarında GEÇER şartı).

## 3. Kayıt altına alınması gerekenler
- **Her türetilmiş alan için** üretici betik yolu, betiğin SHA'sı, girdi SHA'sı ve karar maddesi tutulsun (`tablolar/alan_soyagaci.json` gibi). Üreticisi olmayan alan okumaya girmesin; giriyorsa "belgesiz" damgası taşısın (`harf`, `mora` bugün böyle).
- **Her ayet kaydında denetim izi:** okuyan ajan/oturum, tarih, girdi taban SHA'sı, denetim durumu (denetlenmedi / örneklemde / kör çift), bulgu kimlikleri.
- **SHA'lar yalnız betik çıktısından** kayda yapıştırılsın. Kayıttaki SHA her blok sonunda yeniden hesaplanıp karşılaştırılsın (yeni salt okur betik, Seviye 1).
- **Taban güncelliği:** `anahtar_denetim_raporu_tohum0.txt` ve turkce_denetim beyaz listesi Okuma 2 başında yeniden üretilsin ve SHA'yla donsun. md. 83 düzeltmesi (`tablolar/metin_duzeltme.json`, `betikler/metin_taban.py`) **henüz yok**. Okuma 2 bunlar olmadan başlamasın.

## 4. Usul önerileri
- **Körlük:** kör okuyucuya yalnız `ar`, morph ve ölçüt verilsin. Okuma 1'in meali, mercekleri, adayları ve KARARLAR görülmesin. Girdi dosyası betikle üretilsin, SHA'sı kaydedilsin ve yasaklı alanlar için grep sınaması yapılsın (sızıntı denetimi).
- **Ayrılık:** okuma ajanı, denetçi ve hakem ayrı oturumlarda çalışsın. Denetçi okuma ajanının gerekçesini görmez, okuma ajanı da örneklem listesini görmez.
- **Uyum ölçümü hangi alanlarda:** kategorik alanlarda κ ölçülür (edim / kip, aktör, mercek etiketi, aday var/yok, kök/lemma onayı). Meal ve gloss gibi serbest metinde κ yok: orada "aynı göndergeyi korudu mu" ikili etiketi ve ayrıca değişiklik örtüşmesi raporlansın. κ, prevalans ve yanlılık için PABAK ve ham uyumla birlikte verilsin.
- **Bulgu sınıfları:** (T) taban/kaynak · (Ü) türetme/üretici betik · (A) araç kuralı · (O) okuma kararı · (K) kayıt/defter. Ayrıca her bulguya "nasıl yakalandı" yazılsın: otomatik / örneklem / kör uyum / dış tanık / tesadüf. Okuma 1'de taban hatası "tesadüf + dış tanık" ile bulundu. Bu sütun denetimin kör noktasını gösterir.

## 5. Riskler ve ne yapılmamalı
- Okuma 1 çıktısını "altın standart" saymak. Uyumsuzluk iki tarafın hatası da olabilir.
- Uyum sonucunu gördükten sonra ölçütü ya da alan listesini değiştirmek. Ölçüt ve alanlar ön-kayıtla donsun.
- Anlaşmazlıkları okuma ajanına "düzelttirmek" (bağımsızlık bozulur) ya da κ'yı bütün alanların ortalamasıyla tek sayıya indirmek.
- Okuma 2'de araç ya da taban değiştirip farkı "okuma farkı" diye raporlamak. Taban ve araçlar okuma boyunca donar; değişiklik sapma (Seviye 3) olur.
- Örneklemsiz kalan 108 sûreyi "denetlendi" diye işaretlemek.
- Yalnız bitmiş sûreleri denetleyip ilk blokları atlamak. Hata sûre başlarında yoğundu (md. 83).

## 6. İkinci okuma için amaç önerim
Eğilimim **(c) → (a), arada dar bir (b)**.
1. Önce (c): md. 83 üst katmanı uygulansın, alan soyağacı çıkarılsın, tabanlar yeniden donsun. Bozuk tabanla yapılan kör okuma uyumu bile kirli olur.
2. (b) tam bir kayıt denetimi değil, tabakalı örneklem olsun: sûre 2 ve 9–114'ten okuma ilerledikçe örnek alınsın. Bu, 90'a karşı 0 asimetrisini ölçer.
3. Ardından (a): kör ikinci okuma, ön-kayıtlı alanlarda κ ile.

Gerekçe: (a) tek başına okuyucular arası uyumu ölçer, taban hatasını ölçmez. İki okuyucu aynı bozuk `ar_saf`'ı görürse tam uyum içinde yanılır.

## 7. Kullanıcıya sorular
1. Kör ikinci okuma bütün metni mi kapsasın, yoksa tabakalı bir örneklemi mi (ör. %15, her sûreden en az 1 ayet)? Bütün metin aylar sürer; örneklem uyumu ölçer, metni yeniden okumaz.
2. Okuma 1 ile Okuma 2 ayrışınca hakem kim olsun: (a) siz · (b) dilbilimci + sizin onayınız · (c) ikisi de kayıtta kalsın, hakem olmasın?
