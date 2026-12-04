# EK ÖN-KAYIT — Esmânın insan edimine bağlanması (edim sınıfı)

**Durum:** TASLAK. Betik yazıldı ve yalnız dışlanan sekiz ayette denendi; korpus sayımı yapılmadı.
**Yazıldığı an:** 2026-12-04, tam okuma bittikten sonra (6236 / 6236), taban commit 82f580b.
**İlişki:** `notlar/ONKAYIT_esma_katmanlari.md` (donduruldu; H1-H4) **değişmez**. Bu dosya ona ek bir
sınıflama eksenidir; kendi dondurma kaydı olur.
**Dondurma:** Kullanıcı ölçütü onaylayınca §9'a commit yazılır. O andan sonra tanım değişmez; her değişiklik
§8'e sapma olarak kaydedilir.

---

## 1. Soru

İlâhî isimlerin bir kısmı metinde bağımsız bir bildirim olarak gelir; bir kısmı insanın bir edimine
bağlanarak gelir. Bu iki geliş biçimi mekanik olarak ayrılabilir mi ve ayrıldığında dağılımları
(konum, ton, sûre) birbirinden farklı mı?

## 2. Kaynak gözlem

Kullanıcı gözlemi (okuma sonu karar turunda, 2026-12-04; aynen):
"Aslında bu esmanın varlık ile buluştuğu nokta." — "Bu esnaların gerçekleşmesi varlığın edimine bağlı
yani insan ile buluşması."

Nasıl bulundu: **okurken / karar verirken fark edildi** (aranarak bulunmadı). Gözlemi doğuran ayetler:
3:126, 3:150, 3:173 ve 'ayrı sınıf' kararı verilen yapılar ('inna'llâhe kâne X', 'kefâ bi'llâhi X',
'vecede'llâhe X' — `notlar/KARARLAR_okuma_sonu.md` madde 4, 6, 7, 8).

Bu bir yorumdur. Aşağıdaki ölçüt onu ölçülebilir bir sınıflamaya çevirir; ölçütün gözlemi tam karşıladığı
iddia edilmez.

## 3. Evren

- Birim: esmâ **tokenı** (kelime). Evren: `tablolar/esma_kayit.json`'da el kararı 'ilahi' olan tokenlar.
- Ön koşul: geriye dönük e_el geçişi tamamlanmış olmalı (sûre 1 ve 9–32 dahil bütün korpus).
- 'degil' kararlı tokenlar evren dışıdır.

## 4. Sınıflar (kullanıcı kararı 2026-12-04: "Ölçüt bu şekilde kalsın ama ayrı sınıflansın")

Her token için üç işaret ayrı ayrı bakılır; işaretler birbirini dışlamaz, üçü de kayda yazılır.

Tanımlar yalnız `veri/morph.txt` etiketlerine dayanır (A1 / A3 okuma kayıtları kullanılmaz — keşif ve
doğrulama kümelerinde eşit uygulanabilsin diye). Betik: `betikler/esma_edim.py`. Değerler: 1 (var), 0 (yok),
'?' (fail ya da gönderge mekanik ayrılamadı).

**Ortak tanım — fiilin faili:** fiil kelimesinden sonraki kelime zamir olmayan NOM adsa fail o addır
(kökü أله / ربب ise 'ilâhî', değilse 'varlık'). Böyle bir ad yoksa fiilin şahsına bakılır: 2. şahıs → varlık;
3. şahıs çoğul / ikil → varlık; 3. şahıs tekil ve ayette fiilden önce ad türünde şart edatı ('men' türü)
varsa → varlık; geri kalanlar (1. şahıs, zamirsiz 3. tekil) → '?'.

### 4.1 İşaret Ş — şart cevabı
Tokendan önce morph COND etiketli bir edat vardır, onu izleyen fiilin (şart fiili) faili 'varlık'tır ve
şart fiili ile token arasında morph REM önekli (yeni cümle başı) kelime **yoktur**. Fail '?' ise Ş = '?'.
REM'e bakmayan geniş tanım duyarlılık kolu olarak ayrıca raporlanır ('Ş geniş').
- Motive eden örnekler: 4:110, 4:64. Dar tanımın dışarıda bıraktığı örnekler: 4:100, 5:95.

### 4.2 İşaret İ — iliştirme
Pencere: tokenın en çok 4 kelime gerisindeki en yakın **yöneten** (lafız; kökü كون / كفي olan fiil; morph ACC
etiketli edat — 'inne' ailesi; bağımsız 3. tekil zamir) ile token arasındaki kelimeler ve tokenın kendisi.
Yöneten yoksa pencere yalnız tokendır. Pencerede 1. / 2. şahıs zamiri ya da 3. şahıs çoğul / ikil zamir
varsa İ = 1; yalnız 3. tekil zamir varsa İ = '?'.
- Fiildeki fail zamiri de zamirdir ('bi-mâ ta'melûne xabîr' İ = 1 verir).
- Motive eden örnekler: 3:150 ('mevlâkum'), 4:29 ('bikum rahîmâ'), 4:1 (''aleykum raqîbâ').

### 4.3 İşaret A — algı / söz nesnesi
- **Algı:** tokendan önce kökü وجد / علم / رأي / ظنن / حسب olan I. bab bir fiil vardır, o fiille token arasında
  başka fiil yoktur ve fiilin faili 'varlık'tır.
- **Söz:** tokendan önce kökü قول olan I. bab bir fiil vardır ve faili 'varlık'tır. Söz sınırı **ayet sonudur**
  (ana tanım). Morph REM etiketinde kesen dar tanım duyarlılık kolu olarak ayrıca raporlanır ('A dar').
- Motive eden örnekler: 4:64, 4:110 (algı); 3:173 (söz — dar tanımda düşer: 've ni'me' morph REM).

### 4.3b İşaret G — emir + gerekçe (keşiften sonra eklendi; kullanıcı kararı 2026-12-04 "Ekleyip koşalım")
Tokenı en çok 4 kelime geriden yöneten bir 'inne' ailesi edatı (morph ACC) vardır, o edattan önceki en yakın
fiil emirdir (morph IMPV) ve emir fiili ile token arasında morph REM önekli kelime yoktur.
- Motive eden örnek: 2:199 ('ve'stağfiru'llâhe inna'llâhe ğafûrun rahîm').
- Yasak (nehy) + gerekçe yapısı bu işarete dahil değildir.

### 4.4 Sınıf adları
- **E0 — bağımsız:** dört işaretin hiçbiri yok (örnek: 4:96 've kâna'llâhu ğafûran rahîmâ').
- **EŞ, Eİ, EA, EG:** ilgili işareti taşıyan tokenlar (bir token birden çok sınıfta görünebilir).
- **E+ — edime bağlı:** Ş ∪ İ ∪ A ∪ G.
- Yapı alt sınıfları (KARARLAR madde 6-8) ayrıca etiketlenir: 'kâne' aracılı, temyiz, ikinci nesne.

### 4.5 Bilinen açık
3:126 ('mine'llâhi'l-'azîzi'l-hakîm' — lafzın sıfatı) dört işaretin hiçbirini taşımıyor; bu ölçütle E0'a
düşer (G işareti eklendikten sonra da). Gözlemi doğuran ayetlerden ölçütün kapsamadığı tek ayet budur.

## 5. Sınanacaklar

Bu taslakta **doğrulayıcı hipotez yok**; aşağıdakiler aday sorulardır, kullanıcı onayıyla doğrulayıcıya
alınır ve o zaman global Bonferroni paydasına girer:
- a) E+ ve E0 tokenlarının ayet sonu (mühür) konumunda bulunma oranı farklı mı?
- b) E+ ve E0 tokenlarının ton dağılımı (cemâl / denge / celâl; `tablolar/esma_ton.json`) farklı mı?
- c) E+ payı sûreler arasında ayet sayısına göre beklenenden farklı mı dağılıyor?

Betimsel çıktı (her durumda üretilir): sınıf başına token sayısı, lemma dağılımı, sûre dağılımı.

## 6. Tasarım, karar kuralları ve dışlamalar

**Tasarım (kullanıcı kararı 2026-12-04: "B" — keşif + doğrulama):**
- **Keşif kümesi:** el kararı bugün var olan sûreler — sûre 2–8 ve 33–114 ('ilahi' 711 token; dışlananlar
  çıkınca kalanı). Burada betik koşulur, sayılar "KEŞİF" etiketiyle raporlanır, ölçüt gerekirse düzeltilir.
  Keşif sonuçları doğrulama sayılmaz.
- **Dondurma:** keşiften sonra ölçüt ve (seçilirse) doğrulayıcı sorular sabitlenir; §9 doldurulur.
- **Doğrulama kümesi:** sûre 1 ve 9–32 (557 ayette 749 esmâ kelimesi; el kararı henüz yok). El kararları
  dondurmadan SONRA, kapalı kural listesiyle verilir; ardından betik bir kez koşulur.
- Bilinen sınır: doğrulama kümesi korpusun bir dilimidir (mushaf sırasıyla 9–32); bütününü temsil ettiği
  iddia edilmez.

**Dışlamalar ve denetim:**
- Motive eden ayetler testten dışlanır: 3:126, 3:150, 3:173, 4:64, 4:110; ölçüt yazılırken örnek
  olarak kullanılan 4:1, 4:29, 4:96, 2:199, 4:100, 5:95 (toplam 11 ayet).
- Karşılaştırmalar **ayet uzunluğu eşlenerek** yapılır (bantlar: ≤10, 11-20, 21-30, >30 kelime; null
  permütasyonu bant içinde).
- Mekanik sınıflamanın el denetimi: doğrulama kümesinden rastgele 100 tokenlık örneklemde el etiketiyle
  uyum raporlanır (κ); κ < 0,80 ise sonuçlar "ölçüt yetersiz" notuyla raporlanır, ölçüt sonradan
  değiştirilmez.
- '?' değerli tokenlar ana sayımda ayrı sınıftır (E+ ya da E0'a katılmaz); duyarlılık kolunda her iki
  yöne katılarak yeniden raporlanır.
- Null: konum-eşli permütasyon (düz null kullanılmaz).

## 7. Bu ön-kaydın yapmadığı şeyler

- H1-H4'ü değiştirmez, onların yerine geçmez.
- "Edime bağlı" sınıfın teolojik anlamı hakkında iddia taşımaz; yalnız geliş biçimini sayar.
- Kur'an dışı Arapça ile karşılaştırma yapmaz (kontrol korpusu yok).

## 8. Sapmalar

### 8.0 Dondurma öncesi taslak günlüğü
- 2026-12-04 — betik yalnız dışlanan sekiz ayette denendi (`python3 esma_edim.py 3:126 3:150 3:173 4:64
  4:110 4:1 4:29 4:96`). İlk sürümde iki sapma görüldü ve tanım düzeltildi: (1) 4:110'da 'yecid' zamirsiz
  3. tekil olduğu için A = '?' çıkıyordu → ad türünde şart edatı ('men') fail sayıldı; (2) 3:173'te söz
  morph REM'de kesildiği için A = 0 çıkıyordu → ana tanımda söz sınırı ayet sonu yapıldı, REM'de kesen
  tanım duyarlılık koluna alındı. Son deneme sonucu: 3:126 (0, 0, 0); 3:150 İ; 3:173 A (dar tanımda 0);
  4:64 Ş + A; 4:110 Ş + A; 4:1 İ; 4:29 İ; 4:96 (0, 0, 0) — beklenenle eş.
- A1 / A3 okuma kayıtlarından yararlanma fikri bırakıldı (kümeler arasında eşit bulunmuyor).
- 2026-12-04 — kullanıcı (aynen): "Aslında insan değil varlık ama orada da bence bir ayrım olabilir."
  → fail tanımı 'Allah dışı varlık' olarak kalır; insan / öteki varlık ayrımı ayrı bir alt soru olarak not
  edildi (morfolojiden doğrudan okunamıyor; ölçütü yazılmadı).
- 2026-12-04 — **KEŞİF koşusu** (`python3 esma_edim.py --kume kesif`; çıktı `ciktilar/esma_edim_kesif.json`;
  doğrulama DEĞİLDİR). Sûre 2–8 ve 33–114, dışlananlar çıkınca 699 'ilahi' token. Ana tanımla: E+ 298,
  E0 372, '?' 29. İşaretler: Ş 162, İ 76, A 120 (birden çok işaret taşıyan 56).
  Keşifte görülen iki kusur:
  (1) **Ş fazla geniş.** "Tokendan önce herhangi bir şart" tanımı, ayet sonunda morph REM ile başlayan
      bağımsız kapanışları da yakalıyor (ör. 4:100 've kâna'llâhu ğafûran rahîmâ', 5:95 've'llâhu 'azîzun').
      Şart fiili ile token arasında REM'li kelime varsa Ş saymayan dar tanımla Ş 162 → 81; sınıflar
      (Ş dar + A dar) E+ 202, E0 475, '?' 22.
  (2) **Ayet uzunluğu karışıyor.** E+ tokenların ayetleri daha uzun (medyan 21 kelime; E0'da 13; dar
      tanımla 18 / 14). Uzun ayette tokendan önce şart / söz fiili bulunma olasılığı zaten yüksek; sûre
      dağılımındaki fark (uzun hüküm ayetli sûrelerde yüksek E+ payı) bu yüzden olduğu gibi yorumlanamaz.
  Keşifte görülen dağılımlar (yorum yok; ana tanım): ton — E+ denge %44, cemâl %34, celâl %11; E0 denge
  %34, cemâl %30, celâl %24. Lemma E+ payı — 'azîz %23, kadîr %35, rahmân %36; gafûr %55, basîr %53,
  alîm %51. Ayet sonu kelimesi olma — E+ %53,7, E0 %47,8.
  Ölçüt dışında kalan bir yapı: emir + 'inne' gerekçesi (ör. 2:199 've'stağfiru'llâhe inna'llâhe ğafûrun
  rahîm') üç işaretin hiçbirini taşımıyor, E0'a düşüyor.
- 2026-12-04 — **2. KEŞİF koşusu** (üç değişiklikle: Ş dar tanım ana tanım; G işareti; uzunluk bantları).
  Deneme ayetlerinde sonuç beklenenle eş (2:199 G; 4:100 ve 5:95 E0). 694 token: E+ 257, E0 416, '?' 21
  (Ş geniş kolunda E+ 317; A dar kolunda E+ 226). İşaretler: Ş 81, İ 76, A 120, G 60.
  Uzunluk bandına göre E+ payı: ≤10 → %20; 11-20 → %33; 21-30 → %53; >30 → %58 (uzunluk etkisi sürüyor —
  eşleme zorunlu). Bant içinde ton (E+ / E0 celâl payı): %7 / %27; %11 / %22; %10 / %24; %10 / %15.
  Ayet sonu kelimesi olma bant içinde fark göstermiyor (%53 / %49; %50 / %47; %54 / %55; %58 / %52).
  Lemma E+ payı: azîz %17, hakîm %23, kadîr %29, alîm %36; gafûr %55, habîr %57, basîr %53, rahîm %52.
  Uyarı (keşifte görüldü): tokenlar bağımsız değil — ayet sonu çiftleri ('ğafûrun rahîm', ''azîzun hakîm')
  aynı sınıfa birlikte düşüyor; doğrulama **ayet düzeyinde** (ayet başına bir gözlem) yapılmalı.

## 9. Dondurma kaydı

(doldurulmadı — kullanıcı onayı bekleniyor)
