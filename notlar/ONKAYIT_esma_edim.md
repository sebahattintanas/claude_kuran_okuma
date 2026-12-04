# EK ÖN-KAYIT — Esmânın insan edimine bağlanması (edim sınıfı)

**Durum:** TASLAK. Sayım yapılmadı, betik yazılmadı.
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

### 4.1 İşaret Ş — şart cevabı
Token, bir şart cümlesinin **cevabında** yer alır ve şart fiilinin faili insandır.
- Şart: ayette morph COND etiketli edat; cevap: şart fiilinden sonra gelen bölüm (morph RSLT 'fe' varsa
  ondan itibaren, yoksa şart fiilinden sonraki ikinci fiil / isim cümlesinden itibaren).
- "Faili insan": şart fiilinin morph şahsı 1. ya da 2. şahıs; ya da 3. şahıs olup faili lafız, 'rabb' ya da
  bunlara dönen zamir değil (A1 kaydı olan ayetlerde A1'den; olmayanlarda fiilin ardındaki NOM addan ya da
  en yakın önceki özneden).
- Motive eden örnek: 4:110.

### 4.2 İşaret İ — iliştirme
Esmâ kelimesinin kendisinde, ya da esmâ ile onu yöneten öğe (lafız / 'inne' / 'kâne' / 'kefâ') arasındaki
kelimelerde insan göndergeli zamir bulunur.
- Sayılan zamirler: 1. ve 2. şahıs zamirleri (bağımsız ya da bitişik); 3. şahıs **çoğul** bitişik zamirler.
- 3. şahıs tekil zamir sayılmaz (göndergesi mekanik ayrılamıyor); ayrı bir 'belirsiz' bayrağıyla kaydedilir.
- Motive eden örnekler: 3:150 ('mevlâkum'), 4:29 ('bikum rahîmâ'), 4:1 (''aleykum raqîbâ').

### 4.3 İşaret A — algı / söz nesnesi
Token, faili insan olan bir bulma, bilme, görme, sanma ya da söyleme fiilinin nesnesi ya da söz içeriğidir.
- Fiil lemmaları kapalı listedir ve dondurmada sabitlenir (taslak: 'vecede', ''alime', 'ra'â', 'zanne',
  'hasibe', 'qâle').
- Algı: lafız fiilin nesnesi (ACC), esmâ ikinci nesne / hâl.
- Söz: token, 'qâle' lemmasıyla açılan ve faili insan olan bir sözün içindedir (söz sınırı: A3 kaydı olan
  ayetlerde A3'ten; olmayanlarda 'qâle'den ayet sonuna ya da morph REM'e kadar).
- Motive eden örnekler: 4:64, 3:173.

### 4.4 Sınıf adları
- **E0 — bağımsız:** üç işaretin hiçbiri yok (örnek: 4:96 've kâna'llâhu ğafûran rahîmâ').
- **EŞ, Eİ, EA:** ilgili işareti taşıyan tokenlar (bir token birden çok sınıfta görünebilir).
- **E+ — edime bağlı:** Ş ∪ İ ∪ A.
- Yapı alt sınıfları (KARARLAR madde 6-8) ayrıca etiketlenir: 'kâne' aracılı, temyiz, ikinci nesne.

### 4.5 Bilinen açık
3:126 ('mine'llâhi'l-'azîzi'l-hakîm' — lafzın sıfatı) üç işaretin hiçbirini taşımıyor; bu ölçütle E0'a
düşer. Gözlemin bu ayeti de kapsaması isteniyorsa dördüncü bir işaret gerekir (dondurmadan önce karar).

## 5. Sınanacaklar

Bu taslakta **doğrulayıcı hipotez yok**; aşağıdakiler aday sorulardır, kullanıcı onayıyla doğrulayıcıya
alınır ve o zaman global Bonferroni paydasına girer:
- a) E+ ve E0 tokenlarının ayet sonu (mühür) konumunda bulunma oranı farklı mı?
- b) E+ ve E0 tokenlarının ton dağılımı (cemâl / denge / celâl; `tablolar/esma_ton.json`) farklı mı?
- c) E+ payı sûreler arasında ayet sayısına göre beklenenden farklı mı dağılıyor?

Betimsel çıktı (her durumda üretilir): sınıf başına token sayısı, lemma dağılımı, sûre dağılımı.

## 6. Karar kuralları ve dışlamalar

- **Motive eden ayetler testten dışlanır:** 3:126, 3:150, 3:173, 4:64, 4:110; ölçüt yazılırken örnek
  olarak kullanılan 4:1, 4:29, 4:96.
- Betik, dondurmadan önce yalnız bu dışlanan ayetlerde denenir (sınıfı elle bilinen küme); korpus
  sayımı dondurmadan sonra bir kez koşulur.
- Mekanik sınıflamanın el denetimi: dondurmadan sonra rastgele 100 tokenlık örneklemde el etiketiyle
  uyum raporlanır (κ); κ < 0,80 ise sonuçlar "ölçüt yetersiz" notuyla raporlanır, ölçüt sonradan
  değiştirilmez.
- Null: konum-eşli permütasyon (flat null kullanılmaz).

## 7. Bu ön-kaydın yapmadığı şeyler

- H1-H4'ü değiştirmez, onların yerine geçmez.
- "Edime bağlı" sınıfın teolojik anlamı hakkında iddia taşımaz; yalnız geliş biçimini sayar.
- Kur'an dışı Arapça ile karşılaştırma yapmaz (kontrol korpusu yok).

## 8. Sapmalar

(boş)

## 9. Dondurma kaydı

(doldurulmadı — kullanıcı onayı bekleniyor)
