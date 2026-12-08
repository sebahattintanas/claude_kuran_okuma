# Kozmolog — Okuma 2 şeması, tur 2 (2026-12-08)

Bağlayıcı: md. 84 (b) Kur'an'a dayalı tanım, md. 85 (a/e/i/n). Sûre 37 örnek olarak kullanılmadı. İlk okumanın ayet kayıtlarına bakılmadı.
Kur'an üzerinde sayım yapılmadı. Lemma dizgeleri `veri/morph.txt`'ten NFC ile kopyalandı (sayı alınmadı). Liste **taslaktır**; donan sürümü betik üretir.

## A. Tetik: donmuş lemma listesi (taslak)
**Ölçüt:** fiziksel evrenin bir öğesini, bir zaman birimini ya da bir gök/yer olayını adlandıran **ad lemması**. Kök tetiklemez (S1, S2 dersi).
- **A1 gök/yer:** سَماء، أَرْض، جَبَل، بَحْر، ماء، سَحاب، رِيح
- **A2 gök cismi:** شَمْس، قَمَر، نَجْم، كَوْكَب، فَلَك (فُلْك değil)
- **A3 gece/gündüz:** لَيْل، لَيْلَة، نَهار، فَجْر، صُبْح، شَفَق
- **A4 zaman birimi:** يَوْم، أَجَل، سَنَة، سِنِين، ساعَة، دَهْر، أَبَدًا، حِين
- **Eşlikçi fiiller (tek başına tetiklemez; tetikli ayette K4'e yazılır):** خَلَقَ، فَطَرَ، بَدَأَ، سَخَّرَ، رَفَعَ، بَسَطَ، فَتَقْ، دَحَى، طَحَى، سَوَّى، اسْتَوَى. Gerekçe: خَلَقَ insan için de, رَفَعَ derece için de kullanılır. Bu fiiller tek başına bırakılırsa mercek biyolog ve anlatı alanına taşar.

**Sınır vakaları (lemma ayrımı tetiği korur):** سَماء ↔ اسْم (aynı kök سمو); نَهار ↔ نَهَر (ırmak; A1'e alınmaz) ↔ تَنْهَرْ; رِيح ↔ رُوح; جَبَل ↔ جِبِلَّة (topluluk); سَنَة ↔ سَنا (parıltı) ↔ سُواع (put adı); خَلَقَ ↔ خُلُق (huy) ↔ اخْتِلاق (uydurma); سَخَّرَ ↔ سَخِرَ (alay etti).
**Lemma içinde çok anlamlılık sürer:** يَوْم çoğu yerde "din günü" anlamındadır; بُرُوج hem burç hem kale (4:78 بُرُوجٍ مُّشَيَّدَةٍ) anlamına gelir. Bu yüzden liste dışı bırakılır. Kural: tetik mekanik kalır, okuyucu `tetik_gecerli` alanına bir değer yazar. Bu alan kesinliği ölçer, listeyi değiştirmez.
**Liste dışında kalanlar, ayrı kararla eklenebilir:**
- Işık sınıfı: ضِياء، نُور، ظُلُمَة، سِراج. نُور çoğunlukla mecazdır. 10:5 ضِياء ilk okumada kaçmıştı.
- Atmosfer: مَطَر، غَيْث، رَعْد، بَرْق.
- Klasik kozmolojinin teolojik üst katı: عَرْش، كُرْسِيّ.

**Dondurma sırası:**
1. Kozmolog önerir.
2. Dilbilimci lemma ayrımını doğrular.
3. Matematikçi tetik betiğini yazar; çıktı lemma ve ayet listesi olur.
4. Denetçi GEÇER verir.
5. Kullanıcı tanımı onaylar (Seviye 2), dondurmayı onaylar (Seviye 3).

Bunların hepsi pilot okumadan **önce** yapılır. Kayda şunlar girer: betik SHA, morph SHA, `morph_duzeltme.json` SHA, md. 83 sonrası taban SHA.
Not: Ben 37'yi ilk okumada okudum. Liste sınıf ölçütünden kuruldu, 37'nin ayetlerinden değil. Bu açık yine de kayda yazılır.

## B. Okuma kaydındaki mercek alanları
Tetik yoksa bütün alanlar "—" olur (atlanmaz).

| Alan | Tanım / değer kümesi | Kural ya da el |
|---|---|---|
| `k_tetik` | ayetteki listeli lemmalar ve konumları (kelime no) | betik |
| `tetik_gecerli` | her lemma için: kozmik / kozmik değil / belirsiz | el |
| K1 `kozmik_oge` | sınıf A1–A4 + lemma; ayetin kendi bağlamındaki tanımı (md. 84 b): ayet içi ya da çapraz ayet tanığı | betik + el |
| K2 `zaman` | birim (A4 lemması) × yön {geçmiş, şimdi, ertelenmiş/ecel, son/kıyamet, sınırsız, belirsiz} | el |
| K3 `olcek` | en küçük ve en büyük öğe; **sabit sıralı liste**: zerre < canlı < insan < yer öğesi (dağ, deniz) < yer < gök cismi < gök/gökler | el, serbest metin yok |
| K4 `hareket_duzen` | eşlikçi fiil × özne {Allah / "biz" / gök cismi / adsız} × nesne × kip | morph + el |
| `cift` | gök/yer · güneş/ay · gece/gündüz; aynı ayette var/yok + kelime aralığı | betik |
| `sira` | her ikili sıra için üç alt alan: (i) kelime sırası (betik), (ii) bağlaç {وَ، فَ، ثُمَّ، بَعْدَ، yok} (betik), (iii) işlev {zaman sırası / anlatım sırası / belirsiz} (dilbilimci, el) | olay sırası yalnız (iii) = zaman olanlardan |
| `uc` | md. 84 "uçlar": ayetin dokunduğu kozmik kutup {başlangıç / son / üst / alt / görünen / görünmeyen / yok} | el |
| `kacirilan` | tetiklenmemiş ayette fark edilen kozmik içerik: {yok / var + ifade + önerilen sınıf} | el, okuma anında |

**Körlük notu:** Okuyucu listeyi ve kod kitabını görür (md. 85 e). İlk okumanın ◈K satırlarını, yıldızı ve aday listesini görmez. Karşılaştırma kaydını (C) okuma sırasında görmez, çünkü kayıt o sırada henüz yazılmamış olur.
`kacirilan` yalnız okuma anında yazılır, geriye dönük doldurulmaz. Duyarlılık için ikinci bir yol önerilir: denetçi, tetiklenmemiş ayetlerden tohumlu rastgele bir örneklemi körce işaretler (örneklemi matematikçi tasarlar).

**Örnek (51:47):** وَٱلسَّمَآءَ بَنَيْنَٰهَا بِأَيْي۟دٍ وَإِنَّا لَمُوسِعُونَ
- `k_tetik` سَماء@1; `tetik_gecerli` kozmik.
- K2 —.
- K3 en küçük = en büyük = gök.
- K4 بَنَى (eşlikçi listede yok; serbest notta kalır) × "biz".
- `sira` yok.
- مُوسِع (kök وسع) tetik değildir. Bu yüzden "genişletme" okuması mercek alanına girmez.

## C. Karşılaştırma kaydı (md. 85 i)
**Dosya:** `karsilastirma/kozmik.jsonl`, sûre başına satırlar. Okuma kaydına bağlantı yalnız ayet anahtarıyla kurulur. Okuma kaydı bu dosyayı hiç okumaz.

**Alanlar:**
- `ayet`
- `metin_ifadesi`: Arapça + meal.
- `metin_ici_tanim`: Kur'an'a dayalı tanım, çapraz ayet tanıklarıyla.
- `klasik_anlam`: dilbilimci ya da metin tarihçi; kaynak adıyla. Bilim satırından **önce** yazılır.
- `bilim_kavrami`
- `bilim_durumu` {yerleşik / tartışmalı / spekülatif}
- `bilim_kaynagi`: ders kitabı ya da birincil makale künyesi.
- `tur` {sözcük / yapı / süreç / ölçek / yok}
- `benzerlik`
- `benzemeyen_yanlar`: **zorunlu, boş olamaz; en az iki madde.**
- `guven`: Kur'an tarafının dayanağı {L lafız açık / T klasik tefsirde var / Y yalnız modern okumada}. Y bayrağı anakronizm uyarısıdır.
- `etiket`: sabit dizge "karşılaştırma — eşleştirme değil".
- `yazan`, `denetleyen`, `tarih`, `okuma_kaydi_sha`.

**Ne zaman ve kim:**
- Bir sûrenin okuma kaydı ve kör uyumu kilitlendikten **sonra** yazılır. Böylece bilim bilgisi okumaya sızmaz.
- **Her tetikli ayete bir satır** yazılır; `tur: yok` da bir satırdır. Böylece payda belli olur, ayet seçme yolu kapanır.
- Kozmolog yazar. Dilbilimci `klasik_anlam` ve `metin_ici_tanim` alanlarını denetler. Denetçi yasak ifade taramasını salt okur betikle yapar ("önceden haber", "mucize", "keşfetti", "bilim doğruluyor" vb.) ve zorunlu alanları kontrol eder.

**Tam örnek (taslak; klasik kaynakları dilbilimci doğrulayacak):**
```json
{"ayet":"51:47","metin_ifadesi":"وَٱلسَّمَآءَ بَنَيْنَٰهَا بِأَيْي۟دٍ وَإِنَّا لَمُوسِعُونَ — Göğü güçle kurduk; şüphesiz biz genişletenleriz / geniş imkân sahibiyiz",
 "metin_ici_tanim":"سَماء: kurulmuş bina ve korunmuş tavan (2:22 بِنَاءً, 21:32 سَقْفًا مَّحْفُوظًا); 'genişlik' Kur'an'da çoğu yerde Allah'ın sıfatı ve rızık bağlamında (وسع kökü)",
 "klasik_anlam":"أَيْد = kuvvet; مُوسِعُون: 'güç/imkân sahibi' ya da 'göğü/rızkı geniş kılan' (klasik tefsirde birden çok görüş — kaynak dilbilimciden)",
 "bilim_kavrami":"Uzayın metrik genişlemesi (Hubble–Lemaître yasası)","bilim_durumu":"yerleşik",
 "bilim_kaynagi":"Lemaître 1927; Hubble 1929, PNAS 15:168",
 "tur":"süreç","benzerlik":"İkisi de göğe 'genişlik / genişleme' niteliği yüklüyor; ikisinde de gök değişmez bir dekor değil.",
 "benzemeyen_yanlar":["مُوسِع ad-fiil (ism-i fâil); sürmekte olan fiziksel bir süreci mi, öznenin kudretini mi bildirdiği lafızdan belirlenemez",
  "Ayette hız, ölçü, gözlem ya da zaman yönü yok; Hubble yasası nicel bir uzaklık–hız ilişkisidir",
  "Metindeki gök kurulmuş bir yapıdır (bina, tavan); kozmolojide genişleyen şey uzay-zamanın ölçüsüdür, bir yapı değil"],
 "guven":"T","etiket":"karşılaştırma — eşleştirme değil","yazan":"kozmolog","denetleyen":"dilbilimci; denetçi"}
```
21:30 (رَتْقًا فَفَتَقْنَٰهُمَا) ikinci örnek olabilir. Bu ayette `sira` alanı devreye girer: فَ bağlacının zaman mı anlatım mı bildirdiği (iii) alanında kodlanmadan "süreç" türü yazılmaz.

## D. Rol kartı çelişkisi: önerilen yeni metin (uygulama değil)
Düzey 1'deki "Her okumada iki satır … Fizik okuması (yorum)" maddesinin yerine şu metin önerilir:
> "Okuma kaydına yalnız **Lafız** ve mercek alanları (K1–K4, çift, sıra, uç, kaçırılan) yazılır. Modern bilimle eşleştirme hiçbir kayıtta yazılmaz (`ONKAYIT_mercekler.md` §1). Bilimle **karşılaştırma**, okuma kaydı kilitlendikten sonra yalnız `karsilastirma/kozmik.jsonl`'a yazılır (md. 85i). Her satırda önce klasik anlam yazılır, ardından zorunlu 'benzemeyen yanlar' ve 'karşılaştırma — eşleştirme değil' etiketi gelir. Tetikli her ayete bir satır yazılır, 'yok' da bir satırdır."

## E. Riskler, sorular
- **Anakronizm:** Bilim kavramı lafzın anlamını geriye doğru belirler. Önlem: `klasik_anlam` önce yazılır, `guven` alanında Y bayrağı kullanılır.
- **Seçim yanlılığı:** Yalnız "çarpıcı" ayetler yazılır. Önlem: tetikli her ayete bir satır.
- **Kayma:** "Benzerlik" zamanla "doğrulama"ya dönüşür. Önlem: yasak ifade betiği, en az iki benzemeyen yan, sabit etiket.
- **Sayım yasağı:** Karşılaştırma kaydı hiçbir teste girdi olmaz. "Kaç ayet bilimle örtüşüyor" sayımı yapılmaz, yapılırsa yorum katmanında da yanlış olur.
- Dilbilimciye: ثُمَّ / فَ işlev kodunun kod kitabı (yalnız (iii) alanı için).
- Matematikçiye: `kacirilan` alanı ile rastgele örneklemden duyarlılık kestirimi.
- Denetçiye: `tetik_gecerli` için κ eşiği.
- Metin tarihçiye: `klasik_anlam` alanı için hangi tefsirler taban olur? Bu bir dış kaynak (Seviye 3) mı?

## F. Sabah kuyruğu için karar adayları
1. **Tetik kapsamı** (tanım Seviye 2, dondurma Seviye 3):
   - (a) A1–A4 ad lemmaları; fiiller yalnız eşlikçi
   - (b) (a) + ışık ve atmosfer sınıfları
   - (c) kök düzeyi
   - Eğilim (a). Pilottan sonra `kacirilan` verisiyle (b) yeni ön-kayıtla yeniden sorulur.
2. **Karşılaştırma kaydının kapsamı ve zamanı** (Seviye 3):
   - (a) tetikli her ayete satır, sûre kilitlendikten sonra
   - (b) yalnız kozmologun seçtiği ayetler
   - (c) okuma bütünüyle bittikten sonra tek tur
   - Eğilim (a).
3. **Rol kartı güncellemesi** (Seviye 3, usul):
   - (a) D'deki metin
   - (b) "fizik okuması" satırı yalnız silinir
   - (c) kart değişmez
   - Eğilim (a).
