# Kriptolog — Okuma 2 hazırlığı, tur 1 (2026-12-07)

Bu belge öneridir, bulgu değildir. Kur'an üzerinde yeni istatistik hesaplanmadı. Yalnız mevcut kayıtlar okundu ve defterin alan adları listelendi; değerlere bakılmadı.

## 1. Dersler (kendi alanımdan)
- **Merkez önceden seçildi, kayıt ona göre biçimlendi.** Defterde lafız (`A`) ve Rab (`R`) alanı var. Muhatap, konuşanın kimliği, anlatı modu ve sahne alanı yok. `ilt` yalnız dilbilgisel şahsın değiştiğini gösterir, konuşanın kim olduğunu göstermez (TUR3 K-4, "Ne kanıtlamaz"). Bu yüzden hitap merkezi sonradan türetildi: okuyucu kuralı + M1 + M2. Bu türetme 3 karar turu sürdü (md. 72b → 72s; M2 ana tanımdan çıktı) ve geride el kalıntısı bıraktı (12:29, 12:46, 44:18…).
- **En çok okunan merkez, en az sınanabilen merkez oldu.** Lafız ve Rab K-3'te test edilemedi, yalnız betimlendi (md. 71m). Bunun iki nedeni var. Birincisi, eşleşik havuz kurulamadı: DP ≤ 0,10 şartıyla lafız için en çok 31, Rab için en çok 27 lemma çıktı (md. 71l). İkincisi, körlük bozulmuştu: lafız × ölçü 3 hücresi ARALIK_OKUMASI yüzünden, hitap × ölçü 1 hücresi ise havuzun %44'ünün yakın akraba ölçüdeki değeri depoda yayımlı olduğu için (ONKAYIT_K3 §10).
- **Merkezin "özel" görünmesi çoğu zaman bileşimden geliyor.** H1 kontrolünün hükmü (md. 60b): "Rab'a özgü olarak ayırt edilemedi; sûrelerin söz dağarcığı farkıyla uyumlu". K-3'te hitap üç ölçünün üçünde de desteklenmedi (md. 76). Bunlar null sonuçlardır, "merkez değil" anlamına gelmez. Ama okurken merkezde gözlenen yapı büyük olasılıkla sıklık ve sûre bileşiminin de izini taşıyor.
- **Körlük kaybı geri alınamaz.** Kur'an tek metindir; yeni veri yoktur. Okurken fark edilen her örüntü aynı metinde artık "aranırken bulundu" sayılır. İnsan okuyucunun körlüğü geri gelmez, ancak yeni ajanların körlüğü kurulabilir.
- **Türetilmiş alanlar denetlenmedi.** `ar_saf`'ta 13 ilk ayette 25 harf eksikti ve bu aylarca fark edilmedi (md. 83). Elle kopyalanan SHA önekinde de hata çıktı (md. 73a C1). Okuma Arapça metni görerek yapılıyordu, ama harf akışı ayrı bir boru hattından geçiyordu.

## 2. Yeni okumada benim rolüm
- Merkezler ikinci okumada **yorum olarak değil, sabit alan olarak** kayda girmeli. Ayet başına "Allah merkezli katman" yerine merkezden bağımsız bir şema doldurulur. Lafız, Rab, hitap ve aktörler sonradan bu alanlardan sorgu olarak türetilir.
- Okumadan önce, şema donarken iki iş yapılmalı:
  - Alan sözlüğü ve merkez adayı kataloğu (TUR3 §1.4 M-1…M-14) yazılır.
  - Her merkez adayı için rastgele anahtar havuz kuralı ve havuzun kurulup kurulamayacağı yazılır. Havuzu kurulamayan merkez baştan "betimleme" etiketini alır; md. 71 deneyimi bunun gerekli olduğunu gösterdi.
- Kiminle çalışmalıyım:
  - **dilbilimci:** alan tanımları ve kural / el ayrımı.
  - **matematikçi:** uyum ölçüsü ve sıralı tutma (holdout) tasarımı.
  - **denetçi:** kör etiket turları.
  - **korpus_dilbilimci:** şema kontrol korpusunda da uygulanabilir olmalı (md. 53d). Kur'an'a özgü alan şemaya girmemeli.
  - **metin_tarihci:** taban ve SHA.

## 3. Kayıt altına alınması gerekenler (merkezden bağımsız ham alanlar)
Alanlar kelime konumuna bağlanır, ayet özeti bundan sonra türetilir. Her alan şunları taşır: `kaynak: kural | el`, `belirsiz: evet/hayır + gerekçe` ve şema sürümünün SHA'sı.
1. **Konuşan kimliği:** Allah / peygamber / melek / adlı aktör / adsız aktör / topluluk / belirsiz. Dilbilgisel şahıstan ayrı tutulur; 1P işaret turu (md. 45–47) bu alanın sonradan yapılmış hâliydi.
2. **Muhatap:** müminler / insanlar / peygamber / kitap ehli / aktör / Allah (dua) / belirsiz. **Hitap biçimi:** yâ'lı, yâ'sız (M1), harfsiz (M2), dolaylı.
3. **Alıntı derinliği:** iç içe konuşma düzeyi (قَالَ "dedi" zinciri), alıntının başladığı ve bittiği kelime.
4. **Anlatı modu:** kıssa, buyruk / hüküm, tartışma, dua, yemin (قَسَم), eskatolojik sahne, kozmik betim.
5. **Sahne / zaman:** geçmiş, şimdi, ahiret, zamansız.
6. **Aktör ve rol:** adlı ve adsız aktörler tek şemada tutulur (`adsiz` onarım borcu bundan doğdu).
7. **Rab göndergesi:** Allah / Allah dışı / tartışmalı (md. 64'teki 11 + 2 sonradan ayrıştırıldı).
8. **Pasaj sınırı:** el ile belirlenir, ölçümden önce donar. K-4'te anlatı sınırı döngüsel olduğu için atılmıştı.

İlk okumada eksik kalıp sonradan türetilen alanlar: 1, 2, 3, 6, 7, 8.

## 4. Usul önerileri
- **Körlük:** ikinci okumanın ajanları `okuma_metni.json`, `mercek_kayit.json`, defterin yorum alanlarını ve önceki test sonuçlarını görmez. Yalıtılmış klasörde, yalnız şema ve tabanla çalışırlar.
- **Okuma ile keşfin ayrılması:** okuma ajanı yalnız şemayı doldurur. Fark ettiği bir örüntüyü yorumsuz olarak **keşif defterine** yazar; kayıt zaman damgası ve o ana dek okunan aralığı taşır.
- **İleri tahmin (sıralı tutma):** keşif defterindeki örüntü, henüz okunmamış sûrelerde ne beklendiğini söyleyen bir tahmin olarak ön-kayda girebilir. Bu, tek metinde kurulabilecek tek yarı-bağımsız sınamadır. Sûreler bağımsız olmadığı için sınırlıdır; matematikçi değerlendirmeli.
- **Rastgele anahtar:** her merkez sorgusunun yanında eşleşik havuz kolu bulunur. Hiçbir merkez, bu kol yokken "merkez" diye raporlanmaz.
- **Çatal sayımı:** şema sürümleri, alan ekleme ve çıkarmaları ve sorgu tanımları ayrı bir çatal kaydında sayılır. Alan seçiminin kendisi de çataldır, çünkü ilk okumadan etkilenmiştir. Bu not kayda girmeli.
- **Uyum:** κ her alan için ayrı hesaplanır, toplam bir κ verilmez. Aynı model ailesinin κ'yı şişirdiği rapora yazılır (ACILIS "Usul").

## 5. Riskler ve ne yapılmamalı
- İkinci okumayı birincinin "doğrulaması" saymamalı. Kullanıcı aynı, model ailesi aynı. En fazla tutarlılık ölçer.
- Şemayı ilk okumanın bulgularına göre biçimlendirmemeli. Okuma sırasında yeni alan ya da merkez eklenmemeli; eklenecekse yeni sürüm açılır ve sapma kaydı tutulur.
- Merkezi değiştirip yeniden "anlam" bulmamalı. Her yeni merkez aynı rastgele anahtar kontrolünden geçer.
- Düzeltilmemiş tabanla harf düzeyi kayıt yapılmamalı (md. 83). Araç açıkları örüntü olarak kayda girmemeli.
- Sayı kodu (mukattaa, "19") ikinci okumanın konusu olmamalı.

## 6. İkinci okuma için amaç önerim
**Eğilimim (d) + (c):** düzeltilmiş tabanla (md. 83 üst katmanı), merkezden bağımsız şema üzerinde kör ikinci okuma. Uyum (a), ilk okumanın kural tabanlı alanlarıyla (`sah`, `ilt`, `edim`, `adli`, `R`) ve iki kör ajan arasında ölçülür.

Gerekçe:
- K-3 ve Aile 3'te alanları sonradan türetmenin maliyeti çok yüksek oldu (md. 71i–o, 72a–u).
- K-4 ve K-5 bu alanlar olmadan kurulamıyor.
- "Farklı merkezli okuma" (yalnız hitap ya da yalnız Rab) önermiyorum. Merkez seçimi önyargısını yeniden üretir ve md. 60 ile 76 merkezlerin ayırt edilemediğini gösterdi.
- (b) kayıt denetimi değerlidir ama okuma değil denetçi işidir; ayrı yürüsün.

## 7. Kullanıcıya sorular
1. İkinci okumanın birincil ürünü ne olsun? (a) merkezden bağımsız ham şema (merkezler sonra sorgu olarak) · (b) ilk okumanın katmanlarının kör tekrarı + uyum · (c) ikisi birlikte (maliyet yaklaşık iki kat). Eğilimim (a).
2. Keşif defteri ve ileri tahmin kurulsun mu? (a) evet: okurken fark edilen örüntü, okunmamış sûreler için önceden kayıtlı tahmine dönüşebilir · (b) hayır: yalnız "okurken fark edildi" adayı olarak kalsın. Eğilimim (a).
