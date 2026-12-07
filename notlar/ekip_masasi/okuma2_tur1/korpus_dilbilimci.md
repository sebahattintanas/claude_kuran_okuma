# Okuma 2 hazırlığı, tur 1: korpus_dilbilimci kartı

Yazıldı: 2026-12-07. Kapsam: kontrol korpusu (md. 53d). Bu kart karar değildir. Kur'an üzerinde yeni sayım yapılmadı; kaynak yalnız
mevcut belgeler ve betik başlıklarıdır.

## 1. Dersler (kendi alanımdan)
- **Defter alanlarının çoğu `morph.txt` etiketinden kuralla üretiliyor, bu da taşınabilir.** `defter2.py` (vf, pas, apc, ppc, irab, zmn),
  `defter4.py` (sah, ilt, kip, edim), `defter5.py` (fig: HASR = RES, ISTISNA = EXP, IDRAB = RET, DIKKAT = ATT, NEHY = PRO) Quranic Arabic
  Corpus (QAC) etiketlerine bağlı. Bu ince edat etiketlerinin (RES, EXP, RET, ATT, PRO, CERT, EMPH) otomatik çözümleyicide (ör. CAMeL Tools)
  birebir karşılığı yok ya da kaba. Eşleme tablosu kurulmadan bu alanlar kontrol korpusunda "aynı ölçü" sayılamaz.
- **Kur'an tarafı elle düzeltildi, kontrol tarafı düzeltilmeyecek.** `morph_duzeltme.json` (30 kayıt, md. 55k), OLCUM_FARKLARI 1–9 (md. 54k)
  ve QAC'nin kısmen elle denetlenmiş etiketleri yüzünden iki tarafın hata oranı farklı. Bu fark kendi başına sahte "Kur'an farkı" üretir.
- **Elle doldurulmuş alanlar aynı yolla üretilemez.** Bunlar: e_el (esmâ ilâhî / değil, md. 17–18), `rab_gonderge.json` (md. 54c),
  `aktor_tablosu`, `mecrur_ilgi_aktoru`, `lafiz_vokatif`, söz içi edim (OLCUM 5), kafiye kırılması el notları (OLCUM 3), meal, gloss ve
  kök anlam tabloları, çıpalar. Bu alanların hepsi Kur'an'a özgü sözlükle tanımlı; kontrol metninde bir karşılıkları bile yok.
- **Birim sorunu.** Ayet, Kur'an'a özgü bir bölümleme. Şiirde birim beyit (dize), hadiste metin (isnad ayrı), nesirde seci kesiti ya da cümle.
  fs (fâsıla), z ve yıldız (protokol md. 4: korpus içi z), ilt (önceki ayetle karşılaştırma), esit ve xref (sûre birimi) bu yüzden birime bağlı.
- **Yazım.** Kur'an metni Osmânî rasm ve tam harekeli. OpenITI metinleri çoğunlukla imlâî yazımlı ve harekesiz. Bu yüzden mora kontrol
  tarafında üretilemez. Harf sayısı da yazıma bağlı. md. 83 bugün `ar_saf`'ta harf eksiği gösterdi. Taban doğrulanmadan harf düzeyinde
  eşleme yapılamaz.
- **Biçim farkları.** QAC lemma biçimleri (ör. `LEM:اسْتَعِينُ`) ve kök biçimleri (سمو, ربب, أله) CAMeL kurallarından farklı. Lemma
  düzeyindeki karşılaştırma, kök düzeyindekinden daha kırılgan. Hapaks ve kök çeşitliliği hem lemma ayrıntı düzeyine hem korpus boyuna bağlı.
- nuz ve tip Kur'an'a özgü alanlar ve doğrulanmamış durumda (md. 71f: kontrol korpusuyla birlikte doğrulanacak).

## 2. Yeni okumada benim rolüm
Görevim, ikinci okumanın kayıt şemasındaki her alanı **T** (taşınabilir), **E** (eşleme gerekir) ya da **K** (Kur'an'a özgü, taşınamaz)
diye etiketlemek. Her E alanı için bir QAC ↔ CAMeL eşleme satırı yazarım, bilinen uyumsuzlukları ayrı dosyada tutarım. Kontrol korpusuyla
özgüllük karşılaştırmasına yalnız T ve E alanları girer. Birlikte çalışacaklarım:
- `metin_tarihci`: taban, rasm ↔ imlâ eşlemesi, birim tanımı;
- `dilbilimci`: etiket eşlemesi ve hata örneklemi;
- `matematikci`: boy eşleme ve null;
- `denetci`: eşleme tablosunun kör denetimi.

## 3. Kayıt altına alınması gerekenler
**Kuralla üretilecek alanlar.** Donmuş betikle, okumasız ve metinden bağımsız üretilir.

| Alan | Üretim kuralı | Sınıf |
|---|---|---|
| n | boşlukla ayrılmış sözcük sayısı (normalleştirilmiş taban) | T |
| harf | rasm-2 (md. 71d) ve imlâî normalleştirme iki kolu | E |
| kök, lemma | çözümleyici çıktısı + eşleme tablosu; ana kol kök | E |
| vf, pas, zmn, irab, sah | POS / özellik eşlemesi | E |
| kip, fig, edim (kaba) | edat eşleme tablosu; karşılığı yoksa "üretilemedi" | E |
| fs | birimin son sözcüğünün son harfi + ses sınıfı; birim tanımı ön-kayıtta | E |
| hapaks, çeşitlilik | eşit boylu pencerelerde (token sayısı sabit) | T |
| ilt | ardışık birimlerde şahıs kümesi ayrıklığı | E |
| z, yıldız | korpus içi; çapraz karşılaştırmada kullanılmaz | K |

**İnsan ya da ajan kararı gerektirenler:** e_el, Rab göndergesi, aktör, söz içi edim, kafiye kırılması yargısı, meal, gloss, aday gözlem.
Her kayıtta üç bilgi tutulur: karar veren, protokol sürümü, kör mü değil mi. Bunlar özgüllük iddiasına ancak aynı protokolün kontrol
metnine de uygulanmasıyla girer.

**Kaynak alanı.** Her alanın kaynağı ayrı yazılır: QAC ham, QAC + düzeltme, otomatik. Karşılaştırmalar yalnız aynı kaynak sınıfı arasında yapılır.

## 4. Usul önerileri
- **Sıra.** md. 53d'ye göre kontrol aşaması T'den sonra gelir. Önerim: taşınabilir şema ve eşleme tablosu ikinci okumadan ÖNCE donsun.
  Kontrol korpusunun seçimi ve koşusu T'den sonra kalsın (sıra değişmez).
- **Simetrik hat.** Kur'an'ın harekesiz ve imlâî kopyası da aynı otomatik hattan geçirilsin. Ana karşılaştırma "otomatik ↔ otomatik"
  olur. QAC ile otomatik çıktı arasındaki fark, aracın hata ölçüsü olarak kullanılır (kalibrasyon). Kanıt olarak kullanılmaz.
- **Kör parça.** Kontrol metninden küçük bir parça (ör. 200–300 birim) ikinci okumaya karıştırılabilir. Amaç okuyucu etkisini ölçmek:
  aynı protokolle verilen yargı alanlarında κ Kur'an'da ve kontrolde ayrı ayrı hesaplanır. Bu bir özgüllük testi değildir. Sonuç
  "okuyucu ölçümü" etiketi taşır. Ancak dış kaynak gerektirir (Seviye 3) ve md. 53d sırasına dokunur, bu yüzden karar kullanıcınındır.
- **Körlük.** Dil modeli okuyucular Kur'an metnini tanır, bu yüzden kaynağı gizlemek mümkün değildir. Her kayıtta "kaynağı tanıdı mı"
  alanı tutulur. Sûre adı, ayet numarası ve önceki okuma kayıtları okuyucuya verilmez.

## 5. Riskler ve ne yapılmamalı
- Elle düzeltilmiş QAC ile otomatik etiketli kontrol korpusu doğrudan karşılaştırılmamalı.
- Tür karışıklığı. Şiirde kafiye zorunludur, bu yüzden fâsıla saflığı şiirle karşılaştırılırsa fark türden gelir. Ana kol ve duyarlılık
  kolları türe göre ayrı kurulmalı.
- Korpus, sonuçlar görüldükten sonra seçilmemeli ya da değiştirilmemeli.
- Sahih olmayan ya da geç kaydedilmiş metinler (kâhin secileri, sonradan uydurulmuş şiir) ana kola alınmamalı; en fazla duyarlılık kolu olabilir.
- `veri/morph.txt` değiştirilmemeli. Kontrol verisi onay olmadan indirilmemeli.
- K sınıfı bir alana dayanarak "Kur'an'a özgü" denmemeli.

## 6. İkinci okuma için önerdiğim amaç
**(d) Birleşik: (c) + (a), ikisi de taşınabilir şemayla.** Düzeltilmiş taban (md. 83) ile kural katmanı donmuş betikle yeniden üretilir.
Bunun için okuma gerekmez. Asıl okuma yalnız yargı katmanına yapılır ve kör ikinci okuma + uyumla (a) yürür.

Gerekçe: Kural alanlarını elle yeniden okumak emek israfı olur ve kontrol korpusunda aynı yolla yapılamaz. Yargı alanlarının güvenilirliği
ise κ ölçülmeden bilinmiyor. (b) kayıt denetimi bu sürümün içinde kalır: eski ve yeni kural katmanının diff'i alınır.

## 7. Kullanıcıya sorular
1. **Kör parça.** Kontrol metninden küçük bir kör parça (okuyucu etkisi ölçümü; dış kaynak, Seviye 3) ikinci okumaya karıştırılsın mı?
   (a) evet, T'den önce yalnız okuyucu ölçümü olarak · (b) hayır, kontrol tamamen T sonrasına · (c) ikinci okumanın sonunda ayrı tur olarak.
   Eğilimim (c): md. 53d sırasını en az zorlayan seçenek.
2. **Simetrik hat.** Kontrol karşılaştırmasında Kur'an tarafı da otomatik hattan geçirilsin mi? (a) evet, ana kol otomatik ↔ otomatik;
   QAC yalnız kalibrasyon · (b) hayır, QAC ↔ otomatik + hata payı kolu. Eğilimim (a).
