# Okuma 2 hazırlığı, tur 1 — matematikçi kartı (2026-12-07)

Bu kartta Kur'an üzerinde yeni bir istatistik hesaplanmadı. Sayılar kayıtlardan alındı. Aday kaydı alanlarına ait sayımlar `bulgular/aday_bulgular.json` dosyasının alan envanteridir, metin ölçümü değildir.

## 1. Dersler
- **Aday havuzu yanlı bir örneklemdir.** Toplam 1043 kayıt var (1034 numaralı aday, 8 numarasız, 1043 numaralı EK). 938 kayıtta `olculen` alanı dolu, yani adayların çoğu okuma anında sayılmış. Bu, çatal sayısını görünmez kılıyor. Etiketler serbest metin: 464 kayıtta `etiket` yok. "Okurken fark edildi" ya da "aranırken bulundu" ifadesi yalnız birkaç kayıtta açıkça geçiyor. Motive eden ayet yapılandırılmış bir alan olarak tutulmamış: T2 triyajında `dislanan` alanı her aday için elle çıkarıldı (`T2_TRIYAJ_PROTOKOL.md` §2).
- **Adaylar birbirinden bağımsız değil.** Aday 600'ün kaydına göre sûre 25'teki fâsıla kısıtı 550, 564, 566, 573, 576, 585 ve 596 numaralı adayları birlikte üretmiş olabilir. Bonferroni paydası (1040, md. 29(2)) bu bağımlılık yüzünden tutucu kalıyor. Bu doğru yönde bir hata, ama güç kaybettiriyor.
- **Çatallar sonuç görüldükten sonra açılmış.** Üç örnek: H2 tanımı ton marjinali görüldükten sonra dört kez değişti (md. 29e körlük notu). Aile 3'teki 0,80 güç eşiği sonuçtan sonra kondu (md. 78). K-3'te bant genişletme kuralı 60 + 9 senaryo üzerinden seçildi (EKIP_MASASI K-3 tur 3).
- **Ölçü geçerliliği sonucu belirledi.**
  - T1b mekanik ölçütle (κ 0,65) p 0,021 verdi; bağımsız el etiketiyle p 0,121 çıktı (TAM_OKUMA_SONU_LISTESI T1b).
  - O3 yıldız formülü kozmolojik içeriği görmüyor ve kısa ayetleri şişiriyor (YILDIZ_TARIHI).
  - O6 çıpa tarayıcısının kesinliği 2/298 (md. 54j).
  - O4: Müzzemmil'de konum-eşli null kullanılınca p 0,0137'den 0,19'a çıktı (md. 54a).
  - O1 mühür işaretlerinin 406/832'si yanlıştı. Zaman sınıflayıcısında hata %40 (md. 54h).
  - Ders: ölçünün geçerliliği testten önce, ayrı bir el örneklemiyle doğrulanmalı.
- **Null sonuçların değeri.** U08 5/5, K-3 3/3 ve H1 kontrolü desteklenmedi (md. 60b, 70, 76). Global eşiği geçen tek ana hipotez H1, o da Rab'a özgü çıkmadı. Bu, okuma adaylarının çoğunun seçim ve araç etkisi olduğu varsayımıyla uyumlu.
- **Taban.** md. 83 hatası bütün ölçülerin altında; taban hash ile dondurulmadan okuma başlamaz.

## 2. Rolüm ve birlikte çalışacaklarım
- **Rolüm:** kod kitabı (codebook), örneklem, uyum ölçüleri, güven aralığı yöntemi ve aile paydası, hepsi önceden. ◇ merceği yalnız bu alanlarla; okumada test yok.
- **Denetçi:** körlük düzeni, ajanların yalıtılması ve kör etiketleme.
- **Dilbilimci:** kategori tanımları.
- **Metin tarihçisi:** taban.
- **Korpus dilbilimci:** aynı kod kitabının kontrol korpusuna taşınabilmesi (md. 53d).
- **Kriptolog:** rastgele anahtar ya da sahte girdi kontrolleri.
- **Temsilci:** SHA ve defter işleri.

## 3. Kayıt altına alınması gerekenler
**Aday şeması.** Okuma anında doldurulan zorunlu alanlar:
- `motive_eden_ayetler` (liste)
- `kaynak_turu`: okurken fark edildi / aranırken bulundu / araç uyarısı
- `acik_mi_iken`: aday açılırken ilgili ölçü ya da sayım ekranda açık mıydı
- `gecikme_ayet`: ilk gözlemden kayda kadar okunan ayet sayısı
- `goren`: ajan rolü ve oturum
- `denenen_olcu_sayisi`, yani çatal sayacı
- `bagli_adaylar` (bağımlılık için)
- `olcu_taslagi`: ölçü, null, yön

**Çatal sayacı.** Keşif amaçlı her ölçüm salt okur bir sarmalayıcıyla yapılır. Sarmalayıcı yalnız eklenebilir bir günlüğe (`kesif_gunlugu.jsonl`) zaman, betik SHA'sı, parametreler ve ilgili aday numarasını yazar. Sayaç günlükten sayılır, beyana dayanmaz.

**Ölçülebilir alanlar okuma başlamadan donar.** Örnekler: mercek tetiği (her mercek için evet / hayır), esmâ e_el sınıfı, çıpa düzeyi L0–L4, edim sınıfı, aday açıldı mı. Kategoriler ve tanımlar SHA ile dondurulur. Okuma sırasında alan eklemek sapma sayılır.

## 4. Usul önerileri (kör ikinci okuma yapılırsa)
- **Ne karşılaştırılır.** Yalnız insan yargısı gerektiren alanlar. Aynı araç çıktısı uyumu şişirir: kör okuyucu yalnız Arapça, morph ve meal görür; yıldız, tetik, eski not, aday görmez.
- **Uyum ölçüleri.**
  - İkili alanlar için Cohen κ. Seyrek alanlarda (aday açıldı mı) κ paradoksu yüzünden ayrıca pozitif uyum ve PABAK verilir.
  - Sıralı alanlar (çıpa düzeyi) için Krippendorff α, sıralı metrikle.
  - Okuyucu sayısı ikiden fazlaysa nominal α.
  - Güven aralığı sûre kümeli bootstrap ile hesaplanır (10.000 yeniden örnekleme, tohum `default_rng([...])`, `PYTHONHASHSEED=0`).
  - Yorum bantları önceden yazılır: ≥ 0,80 güvenilir, 0,67–0,80 sınırlı, < 0,67 alan güvenilmez.
- **Uyum kestirimdir, test değil:** p yok, aile paydasına girmez (md. 58b). Güvenilmez çıkan alanı kullanmış testlere not düşülür; donmuş sonuçlar yeniden yazılmaz.
- **Örneklem.** Tabakalı örneklem öneriyorum, tamamını okumak gerekmez.
  - Tabakalar: okuma rejimi (sûre 1–8 denetimli, 2 ile 9–114 denetimsiz; TAM_OKUMA_SONU_LISTESI D) × ayet uzunluğu üçte biri.
  - İlk okumada aday açılan ayetlere fazla örneklem verilir, sonuçlar ağırlıkla geri düzeltilir.
  - Güç hesabı (genel formül, Kur'an verisi kullanmadan): SE(κ) ≈ √(p_o(1−p_o)/n) / (1−p_e). p_o ≈ 0,87 ve p_e ≈ 0,5 alındığında (T2 triyajındaki düzey) ±0,05 genişliğinde %95 güven aralığı için n ≈ 700 ayet gerekir, ±0,066 için n ≈ 400. Kümeleme etkisi için %20 pay eklenirse n ≈ 840.
- **Ön-kayıt içeriği:** kod kitabı SHA'sı; örneklem listesi ve tohum; körlük koşulları; ölçüler, güven aralığı yöntemi ve bantlar; uzlaştırma (adjudication) kuralı (ayrışma hata demek değildir, yeni katman olarak yazılır); karşılaştırma betiği SHA'sı; aynı model ailesinden ajanların κ'yı şişirme uyarısı (ACILIS_OKUMA_SONRASI).
- **Kayıtların açılması.** Kör kodların tümü donup hash'lendikten sonra, tek seferde. Ara bakış yok; biçim denetimi yalnız şemaya bakar.
- **Okuma ile test ayrı.** İkinci okumada test yok. Yeni gözlemler Aile 4'ten sonraki yeni aileye girer, payda ilk koşudan önce donar (md. 58b); sınama motive eden ayetler ve kör örneklem dışlanarak yapılır.

## 5. Riskler ve yapılmaması gerekenler
- **Yeni aday fırtınası.** Numaralı aday açılmaz; gözlemler mühürlü dosyaya (en fazla 1 / 50 ayet), uyum raporundan önce açılmaz.
- **Ayrışmaya dayanarak ilk kaydı düzeltmek.** Bu, okumayı ikinci okuyucuya uydurmak olur. Düzeltme yalnız ayrı bir karar ve sapma kaydıyla yapılır.
- **Eski adayları ikinci okuma sırasında yeniden ölçmek.** Bu yeni çatal açar.
- **Kör okuyucuya araç çıktısı göstermek.** Uyum, okuyucu yerine aracın uyumunu ölçer hale gelir.
- **"κ yüksek, öyleyse örüntü gerçek" demek.** Uyum güvenilirliği gösterir, geçerliliği göstermez.
- **Taban dondurulmadan başlamak** (md. 83).

## 6. Amaç önerim
**Sıra (b) → (c) → (a).**
- **(b) Kayıt denetimi.** Ayet okunmaz; 1043 kayıt yeni şemaya eşlenir, eksik `motive_eden_ayetler` / `kaynak_turu` doldurulur. Ucuz; T2 dışlama listelerini doğrudan iyileştirir.
- **(c) Düzeltilmiş taban.** md. 83 uygulanır, otomatik alanlar yeniden üretilir; yalnız etkilenen ilk ayetler (13 ayet ile işaretler) elle bakılır. Maliyet 114 ayetten az.
- **(a) Kör ikinci okuma.** Tabakalı 700–840 ayet (%11–13). Tamamı aylar sürer, kesinliği az artırır.
- **(d) Ek öneri, sonraya.** Kör okuyucunun yanlış alarm oranını ölçmek için kriptologla sahte girdi kolu: sûre içi sırası karıştırılmış ayet blokları. Bu bir Seviye 3 tasarımıdır ve md. 53d ile birlikte düşünülmelidir.

## 7. Kullanıcıya sorular
1. Kör okumanın amacı nedir: (a) ilk okumanın güvenilirliğini ölçmek (tabakalı örneklem, ~700–840 ayet) mi, (b) yeni bir tam sürüm (6236 ayet) mi, (c) yalnız kayıt denetimi ve düzeltilmiş taban mı? Eğilimim (c) ardından (a).
2. Model ailesinin κ'yı şişirmesine karşı bir insan çapası gerekir. Kör örneklemin yaklaşık 60 ayetini kendiniz (ya da seçeceğiniz bir insan okuyucu) aynı kod kitabıyla etiketleyebilir misiniz?
