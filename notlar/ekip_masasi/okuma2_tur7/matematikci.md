# Okuma 2 tur 7 — matematikçi (MT7): dış bağlam kolu ölçülebilir mi? (2026-12-10, Mercek Oturum 25)

Bu bir tasarım önerisidir, karar değildir. Koşu yok, veri açılmadı (yalnız `tablolar/nuzul.json` anahtar adlarına bakıldı: `kaynak`, `uyari`, `sira`, `medeni`).
Dayanak: md. 53d, 84b, 85i, 85l, 96a/b, 97a/b, 99a; taslak §3 Karşılaştırma, §4, §5. Kısa yanıt: **evet, ama ayrı bir kol olarak ve yalnız
Okuma 2 kayıtları kilitlendikten sonra.** Okuma kaydına hiçbir dış alan girmez (md. 84b). Kayıt, md. 85i'deki "karşılaştırma — eşleştirme değil" biçimini izler.

## 0. Ortak tanım: kaynakların bağımlılık sınıfı (döngüselliğin sınırı)
Her dış kayıt (olay, kıssa paraleli, siyer / esbâb rivayeti) **okumadan önce donan** bir `bagimlilik` sınıfı taşır. Sınıflamayı iki kör kodlayıcı yapar; κ < 0,80 ise kol "keşif" etiketini alır (kozmolog çıpa dersi):
- **D0, Kur'an'dan önce ve bağımsız:** tarihlenmiş el yazması, yazıt, Kur'an öncesi metin (ör. Tevrat / İncil metinleri, Süryanice ve Yahudi anlatıları, Bizans ve Sâsânî kayıtları).
- **D1, Kur'an'la çağdaş ya da sonraki, Kur'an'a gönderme yapmayan:** Kur'an'ı anmayan 7. yüzyıl Bizans ve Süryanî kronikleri.
- **D2, Kur'an'a dayanan:** siyer, esbâb-ı nüzûl, tefsir, nüzûl sıraları (`nuzul.json` dahil). **D2 yapı gereği döngüseldir**: bu kaynaklar ayetin kendisinden de türemiş olabilir.

Döngüselliği ölçmek için üç sayım önerilir. Hepsi betimlemedir, test değildir:
- (i) **Atıf oranı:** D2 kayıtlarında ayeti açıkça anan ya da alıntılayan kayıtların payı. Arapça kaynakta ayetle ortak ≥ 4 lemmalı n-gram aranır, çeviride `ayet_atfi` alanı el ile kodlanır.
- (ii) **Şişme payı:** Δ_d = r(D2) − r(D0 ∪ D1). Burada r eşleşme oranıdır. Δ_d bulgu sayılmaz. Raporlanan aralık şudur: alt sınır r(D0 ∪ D1), üst sınır r(D2).
- (iii) **Esbâb çokluğu:** ayet başına birbirinden farklı sebep rivayetlerinin sayısı. Bir ayete birden çok sebep anlatılıyorsa, sebebin tarihî bilgiden çok yorumdan gelmiş olabileceğine işaret eder. Yalnız betimlenir.

**Kural:** "Eşleşme" hükmünü yalnız D0 ∪ D1 taşıyabilir. D2 yalnız "geleneğin bu ayeti nasıl bağladığı" başlığıyla betimlenir. Sûre ya da ayet zaman çizelgesi D2'den (nüzûl sırası) alınırsa, kronoloji sınaması kendi kendini doğrular.

```
KART matematikci-T7-1   (tur 7)
Fikir          : Ayet ↔ dış olay eşleşmesinin özgüllüğünü (genel benzerlikten ayrılıp ayrılmadığını) kör eşleştirme sınamasıyla ölç.
Alan / kavram  : kör eşleştirme (blind matching) deneyi, sinyal algılama (isabet / yanlış alarm), permütasyon testi.
İşlemsel tanım : Birim = (ayet, olay) çifti. Olay kaydı: tür, aktörler, yer, tarih aralığı, bağımlılık sınıfı. Ayet tarafında
                 yalnız Okuma 2'nin kilitli alanları kullanılır: `sahne`, `aktor_rol`, `kip`, kavram lemmaları.
                 Gerçek çiftler D0 ∪ D1 listesinin önerdiği eşlemelerdir. Yem (decoy) çiftleri iki türdür:
                 (Y1) aynı ayet + aynı türden rastgele bir olay; (Y2) aynı olay + aynı sûre ve aynı `kip` tabakasından rastgele bir ayet.
                 Yalıtılmış ve belleksiz bir kodlayıcı (md. 96a/b), gerçek ve yem çiftleri karışık sırada, hangisinin hangisi olduğunu
                 bilmeden 0/1/2 ölçeğiyle "eşleşir mi" diye kodlar.
                 Ölçü: Δ = P(eşleşir | gerçek) − P(eşleşir | yem). Ayrıca AUC verilir.
Kontrol        : (N3) Sahte olay listesi: aynı türden, Kur'an'da adı geçmeyen dönem ve bölge olayları. Kodlayıcının yanlış alarm
                 oranını kalibre eder, test değildir. Kapsam oranı ("anlatı ayetlerinin %x'inin D0 paraleli var") ancak
                 md. 53d kontrol korpusunda aynı eşleştiriciyle karşılaştırılırsa yorumlanır.
Null model     : (N1) sûre tabakası içinde gerçek / yem etiketinin permütasyonu; B = 10 000, tohum default_rng([20261210, 7, 1, b]).
                 (N2) Zaman kaydırma, yalnız kronoloji hipotezi için: D0 tarihli çapaların tarih ekseninde dairesel kaydırması,
                 aralıklar korunur. İstatistik: Kendall τ(çapa tarihi, sıra). Bu test ancak sıra D2 dışından (D0 ∪ D1) gelirse yorumlanabilir.
                 Çapa sayısı n ≤ 5 ise en küçük p 1/120 olur ve α/m'ye ulaşılamaz → bu durumda yalnız betimleme yapılır.
Etiket         : tasarım; okurken fark edilmedi. Önerilen eşlemeler dış listeden gelir. Okuma 2 sırasında bulunan eşleşmeler
                 `kesif_gunlugu`'na yazılır ve testte dışlanır.
Ne kanıtlamaz  : Paralel bulunması kaynağı ya da etkinin yönünü göstermez. Eşleşme bulunmaması "tarihsiz" anlamına gelmez.
                 D2 ile eşleşme tarihî doğrulama değildir. Δ > 0 yalnız "önerilen eşleme genel benzerlikten özgüldür" der;
                 olayın yaşandığını söylemez. Kur'an'a özgülük iddiası kurulamaz (md. 53d).
Maliyet        : dış kaynak dosyaları kullanıcıdan gelir (Seviye 3); olay listesi + iki kör sınıflayıcı + bir kör eşleştirici;
                 yeni betik (çift üretici + permütasyon). Okuma 2 alanları hazır.
```

```
KART matematikci-T7-2   (tur 7)
Fikir          : Dış bağlamın okumayı ne kadar değiştirdiğini ölç: kör kod ↔ dış bağlamlı kod, plasebo bağlamlı kola karşı.
Alan / kavram  : etkileşimli deney tasarımı (plasebo kolu), okuyucu güvenilirliği (κ / α), eşleştirilmiş fark.
İşlemsel tanım : Örneklem: Okuma 2 kilitlendikten sonra (Evre 4 körlük açılımından sonra; md. 99a sırası) tabakalı ~240 ayet. Sabitler:
                 ön-kayıtta donmuş tohum, D0/D2 bağlamı yoğun ve seyrek tabakalar. Okuyucu 37'yi okumuş olmamalıdır.
                 Üç kol, aynı paket ve aynı kod kitabı; hepsi yalıtılmış ve belleksiz, R = 1:
                   K  = Okuma 2'nin donmuş 1. tekrarı (yeniden okunmaz);
                   D  = paket + ayete bağlı dış bağlam notu (D0 ∪ D1 ∪ D2, kaynak sınıfı görünür);
                   P  = plasebo: paket + başka bir ayetin bağlam notu (Y1 kuralıyla karıştırılmış).
                 Okuyucu-içi tabanı md. 97a'dan gelir: K tekrarları arası kararlılık K_kk.
                 Ölçüler, alan başına ve önceden donmuş 5 alanla: `sahne`, `aktor_rol`, `muhatap`, `gonderge = metin_disi`
                 oranı, kavram `islev`. Bunlara ek olarak tanım kenarı Dice (Kur'an içi tanım kenarlarının dış bağlamla
                 azalıp azalmadığı) betimleme olarak verilir.
                 Birincil kontrast: Δ_bağlam = U(K, D) − U(K, P). Bağlamın içeriğinin etkisi, "herhangi bir ek metin" etkisinden
                 bu fark sayesinde ayrılır. İkincil: K_kk − U(K, D).
Kontrol        : P kolu (plasebo) ve K_kk (aynı okuyucunun tekrar gürültüsü).
Null model     : her ayette D ve P etiketlerinin yer değiştirmesi (eşleştirilmiş işaret permütasyonu), sûre kümeli; B = 10 000;
                 GA için sûre kümeli BCa.
Etiket         : tasarım; sonuç görülmeden donar.
Ne kanıtlamaz  : Hangi okumanın "doğru" olduğunu göstermez: fark, yalnız dış bilginin kodu değiştirdiğini ölçer.
                 D okuyucusu da aynı model ailesindendir (md. 84c'deki insan çapası burada yoktur). Kullanıcının etiketlediği
                 40 ayetlik tüm metin örnekleminden (md. 102 Q-7) bir alt küme D kolunda da kodlanırsa insan çapası kurulabilir
                 (Seviye 2 sorusu).
Maliyet        : 2 × 240 ayet okuma, yaklaşık 50 çağrı; dış bağlam notu üretimi (kart 1'in listesi); mevcut `uyum.py`
                 (MA6) kullanılır, yalnız permütasyon sarmalayıcısı yazılır.
```

## Çoklu test ve çatal sayımı
- **Yeni aile: Aile 5 ("Okuma 2 dış bağlam").** Aile 2, 3 ve 4'e karışmaz; aileler arasında düzeltme yapılmaz (md. 58b). Payda ilk koşudan önce bir kez donar.
  Önerilen payda m = 7: kart 1'de N1 ile 1 test (yalnız D0 ∪ D1) ve N2 ile 1 test (yalnız n_çapa ≥ 6 ise; değilse m = 6), kart 2'de 5 alan.
  Bonferroni α/m = 0,0071. Holm ikincil olarak verilir. Permütasyonda B = 10 000 yeterlidir (çözünürlük 1e-4).
- **Payda büyümesi:** D2 de ayrı test edilirse md. 97b emsalinde olduğu gibi payda ikiye katlanır (m = 13–14). Öneri: D2 test edilmez, yalnız betimlenir.
  Antropoloji, dünya tarihi ve dinler tarihi her biri ayrı bir alan ailesi olarak girerse m yaklaşık 3 kat artar ve 240 ayetlik örneklemin gücü yetmez.
  Bu yüzden öneri, bunların tek "dış bağlam notu" içinde, kaynak sınıfıyla etiketlenmiş olarak girmesidir.
- **Çatallar** ("Denenen yollar" tablosuna her biri bir satır olarak yazılır; hepsi aile dışı ve tek tabloda): yem türü Y1 / Y2; tabaka sûre / global;
  n-gram eşiği 3 / 4 / 5; 0/1/2 ölçeğinin ikiye indirilmesi (≥ 1 / = 2); D1'in D0'a katılması / dışarıda tutulması; plasebonun Y1 / Y2 kuralı.
  Birincil seçim (Y1+Y2 birlikte, sûre tabakası, 4-gram, = 2, D0 ∪ D1, Y1) ön-kayıtta donar; sonuç görüldükten sonra değiştirilirse sapma (Seviye 3) sayılır.
- Raporda her test için etki (Δ, AUC) + %95 GA + düzeltilmiş p + aile sayısı + toplam test sayısı birlikte verilir.

## Yer, üye, maliyet
- **Evre:** Evre 5'ten sonra, kontrol korpusuyla paralel ya da ondan sonra. Hazırlık (olay listesi, D sınıflaması, yem üretici) Evre 3 sürerken
  yapılabilir; yeter ki bu işi yapan kişi kör okuyucu olmasın ve liste okuyucu paketine girmesin. Bunu sağlamak için K-1 yasak desenine
  "dış bağlam" dosya adı eklenir. Pilot: 37'nin kıssa ayetleri (D0 yoğun, siyer seyrek) + siyer yoğun bir Medine sûresi (ör. 8). Her ikisi de kendi Okuma 2 kilidinden sonra.
- **Üye:** en fazla **1 yeni uzman.** Önerilen rol "karşılaştırmalı dinler ve Geç Antik Çağ tarihi"; kaynak listesini ve D sınıfını önerir.
  Siyer ve nüzûl metin_tarihci'nin alanında kalır. Antropolog şimdilik önerilmez: ölçülebilir bir alanı tanımlanmadı (tıp uzmanı emsali, tur 1–2).
  Ayrıca 3 yeni kör rol gerekir: D okuyucusu, P okuyucusu ve kör eşleştirici. Bunlar md. 96a yalıtımına girer ve 7 kör rol 10'a çıkar.
- **Kullanıcıya sorulacaklar** (Seviye 3, tek tek): (1) dış bağlam kolu açılsın mı ve zamanı (eğilim: Evre 5 sonrası) · (2) "D2 yalnız betimleme" kuralı
  (eğilim: evet) · (3) yeni üye: (a) 1 uzman · (b) dinler tarihçisi ve siyer uzmanı ayrı (m büyür) · (c) yok; eğilim (a).
