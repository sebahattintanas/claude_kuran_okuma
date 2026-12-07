# Kozmolog — Okuma 2 hazırlığı, tur 1 (2026-12-07)

Yalnız okuma yapıldı; Kur'an üzerinde yeni sayım yapılmadı. Bu karttaki sayılar mevcut kayıtlardan alındı.

## 1. Dersler (kendi alanından)
- **Mercek kapsamı iki rejimli, bu yüzden sayılamaz.** 1:1–36:20 arasında kozmik mercek ("uzay bilimci") yalnız yıldızlı ayetlerde açıldı (`notlar/okuma_protokolu.json` `7_mercekler`). Yıldız dağılımında 4029 ayet 0 yıldızdı (`4_anomali_bayragi`). 36:21'den sonra ◈K kök tetikliydi ve her ayete "—" dahil yazıldı (`notlar/ONKAYIT_mercekler.md` §2, §7). Geriye dönük doldurma yapılmadı. Sonuç: ilk okumanın ◈K kayıtlarından "kozmik ayetler" üzerine korpus düzeyinde hiçbir sayım kurulamaz. → KAPATILAMAZ.
- **Kozmik ayet seçimi yanlıydı.** Yıldız formülü gök cismi adlarını, ölçü terimlerini ve hareket fiillerini görmüyordu. Dokuz sapma vakası kaydedildi: 9:36, 10:5, 10:6, 10:67, 11:7, 13:2, 13:3, 13:12, 13:41 (`notlar/YAPILACAKLAR.md` satır 60–72). 16:12 beş gök terimi taşıdığı hâlde 0 yıldız aldı (P0 borç #2, aday 293). Yıldız donduruldu ve kanıt sayılmıyor (md. 54d, `notlar/YILDIZ_TARIHI.md` kusur 1–2). Okumada fark edilen kozmik gözlemler yalnız yıldızlı ayetlerden geldi. Bu yüzden bu gözlemler "okurken fark edildi" etiketiyle aday olarak kalmalı.
- **Tetik kök düzeyinde tanımlanınca çok anlamlılık sızdı.** فلك tetiği gemi (فُلْك) için çalıştı. Kararla yalnız felek lemması tetikleyecek; yedi ayet sayımdan düşer (md. 52a, S2). Daha önce ريح، ساعة، سنن، سمو için de lemma düzeltmesi gerekmişti (ön-kayıt §8). Ders: tetik **lemma** düzeyinde tanımlanmalı, kök düzeyinde değil.
- **"Kelime sırası ≠ olay sırası" borcu açık.** Yaratılış sahnesindeki 16 ikili "değişmez sıra" ilişkisi kelime sırasından okundu (`bulgular/bulgu_yaratilis_sahnesi.json` `degismez_sira`). Denetim maddesi hâlâ açık (`YAPILACAKLAR.md` 146). ثُمَّ ve فَ bağlaçları zaman sırası kadar anlatım sırası da bildirebilir. Gök/yer yaratılış sırası tartışması buna klasik örnektir (2:29, 41:11 ثُمَّ, 79:30 بَعْدَ ذَٰلِكَ).
- **Fizik okuması kayıtsız kaldı.** Rol kartım her ayete "Lafız" ve "Fizik okuması (yorum)" satırı istiyor. Mercek ön-kaydı ise modern bilimle eşleştirme yazılmasını yasaklıyor (§1). Kayıtta fizik okuması satırı yok (EKIP_MASASI, okuyucu site v1, madde 3). İkisi çelişiyor; çelişki çözülmedi.
- **Düzey 2 benzetmeleri ölçüye çevrilmedi.** Genişleme (Heaps), faz geçişi, entropi gibi önerilerin hiçbiri ön-kayıtlı bir ölçü olmadı. Gök/yer yapışıklığını öteki kozmik çiftlere genişletme maddesi de açık (`YAPILACAKLAR.md` 148).

## 2. Yeni okumada benim rolüm
- 🜂 merceği **okumadan önce donan** bir lemma listesiyle, bütün ayetlere, yıldızdan ve her türlü dikkat puanından bağımsız uygulanır. Tetik yoksa "—" yazılır.
- Tetik betikle **mekanik** belirlenir: liste, morph ve düzeltme katmanı SHA'ları kayda girer. Okuyucu tetiği seçmez; yalnız K1–K4 sorularını yanıtlar. Ayetin tamamı okunur ama tetik tek bir lemmadan doğar. Tetiklenmeyen ayette sonradan fark edilen kozmik içerik ayrı bir "kaçırılan" alanına yazılır. Bu alan tetik listesinin duyarlılığını ölçmeye yarar, listeyi değiştirmez.
- Çalışma ortakları: dilbilimci (lemma ayrımı, bağlacın zaman/anlatım işlevi), matematikçi (çift ve sıra ölçülerinin null modeli), denetçi (kör ikinci kodlama ve κ), korpus dilbilimci (aynı tetik listesinin kontrol korpusunda karşılığı), metin tarihçi (md. 83 tabanı, nüzul sırası).

## 3. Kayıt altına alınması gerekenler
- **Kozmik terim alanları (lemma düzeyinde, ayrı sütunlar):** gök (سَماء), yer (أَرْض), güneş/ay/yıldız (شَمْس قَمَر نَجْم كَوْكَب), gece/gündüz (لَيْل نَهار), su/deniz/dağ/rüzgâr/bulut, felek (فَلَك, fulk hariç), zaman birimleri (يَوْم أَجَل سَنَة ساعَة دَهْر أَبَد حِين). Ayrıca o güne kadar uygulanmamış duyarlılık sınıfları (نور ظلم ظلل ضوأ, ön-kayıt §8 "uygulanmayanlar") yalnız yeni ön-kayıtla eklenir.
- **Yaratılış ve düzen fiilleri:** خلق، فطر، بدأ، سخّر، جرى، رفع، بسط، فتق، سوّى. Her biri için özne, nesne, kip ve zaman kaydedilir.
- **Sahne ve sıra:** her ikili sıra ilişkisi için üç ayrı alan tutulur. (i) kelime sırası, (ii) bağlaç (و / فَ / ثُمَّ / بَعْدَ), (iii) dilbilimcinin kodu: zaman sırası, anlatım sırası ya da belirsiz. Olay sırası iddiası yalnız (iii) "zaman" olan kayıtlardan kurulur.
- **Çiftler:** gök/yer, güneş/ay, gece/gündüz. Bitişiklik penceresi (aynı ayet, n kelime) önceden tanımlanır.
- **Ölçek (K3):** en küçük ve en büyük birim önceden sabit bir sıralı listeden seçilir; serbest metin kullanılmaz.

## 4. Usul önerileri
- Okuma kaydı, mercek kaydı ve ölçüm ayrı dosyalarda tutulur. Mercek satırı hiçbir teste girdi olmaz; ancak ayrı bir ön-kayıtla kodlama verisi olarak kullanılabilir.
- **Körlük:** ikinci kodlayıcı ilk okumanın ◈K satırlarını, yıldızı ve aday listesini görmez. κ < 0,80 olan alan "keşif" etiketi taşır (bu kuralı 2026-12-06 turunda önermiştim).
- Tetik listesi, alan şeması ve sıra kodları okuma başlamadan donar ve commit hash'i kayda girer. Sapmalar §8 tarzı kayda yazılır; yazılmış satır değişmez.
- Fizik okuması ayet kaydına girmez. Yalnız ayrı bir yorum dosyasında, "yorum" etiketiyle ve "desteklemeyen yan" satırıyla yazılır. Klasik dönem anlamı her zaman önce gelir.

## 5. Riskler ve ne yapılmamalı
- Yıldız ya da başka bir "ilginçlik" puanı mercek tetiğine bağlanmamalı.
- Kelime sırasından olay sırası okunmamalı.
- Fizik eşleştirmesi ("önceden haber veriyor") ölçüm satırına yazılmamalı.
- İlk okumanın ◈K kayıtları ikinci okumayla birleştirilip sayılmamalı, çünkü rejimler farklı.
- Okuma sırasında tetik listesi genişletilmemeli.
- Zipf, Heaps ve entropi sonuçları kontrol korpusu olmadan özgülük diye sunulmamalı (md. 53d).
- Tek kodlayıcılı sıra ve çift kodları kanıt sayılmamalı.

## 6. İkinci okumanın amacı için önerim
Önerim **(a) + (c)**: düzeltilmiş tabanda (md. 83) kör ikinci okuma ve uyum ölçümü. **(b)** buna bir modül olarak eklenir.
- Gerekçe: Benim alanımda ilk okumanın en büyük açığı kapsamdır, yani 36:21 öncesinde kayıt yok ve yıldıza bağlı seçim var. Kayıt denetimi (b) tek başına bu açığı kapatamaz, olmayan satırı denetleyemez.
- Kozmik alanların çoğu morph'tan gelir ve md. 83'ten etkilenmez. Harf akışı yine de değiştiği için yeni sürüm SHA'sı gerekir.
- Uyum ölçümü, 36:21 sonrasında ilk okumanın ◈K satırlarıyla karşılaştırma yapılarak yalnız **betimleyici** bir güvenilirlik sayısı verir.

## 7. Kullanıcıya sorular
1. Fizik okuması (yorum) hangi biçimde tutulsun? (a) ikinci okumada hiç yazılmasın, (b) ayrı yorum dosyasında, "desteklemeyen yan" satırıyla yazılsın, (c) ayet kaydında ayrı bir satır olarak yazılsın. Eğilimim (b).
2. Okuma sırasında tetiklenmeyen ayetlerde fark edilen kozmik içerik ne olsun? (a) "kaçırılan" alanına yazılsın, tetik listesi okuma bitene kadar değişmesin, (b) hiç yazılmasın. Eğilimim (a).
