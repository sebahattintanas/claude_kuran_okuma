# Ekip masası — uzmanlar arası çalışma kaydı

Uzmanlar birbirini doğrudan duymaz. Ortak çalışma bu dosya üzerinden yürür: yönetici bir **tur** açar, her uzman
kendi alanından kart yazar, sonraki turda başkalarının kartlarına yanıt verir. Yönetici turları kapatır ve
olgunlaşan kartları kullanıcıya karar için götürür.

Kartlar bulgu değildir. Kullanıcı onaylarsa kart, kendi ön-kaydıyla aday havuzuna girer (KARARLAR'a kullanıcının
sözüyle). Kriptolog kartlarının durumu ayrıca `notlar/KRIPTOLOG_ONERILERI.md`'de izlenir.

## Kart biçimi

```
KART <uzman>-<no>   (tur <n>)
Fikir          : bir cümle
Alan / kavram  : hangi disiplinin hangi kavramı
İşlemsel tanım : defterdeki hangi alanlar, hangi dosyalar, hangi sayım
Kontrol        : Allah merkezi ile karşılaştırma + rastgele / eşleşmiş kontrol
Null model     : permütasyon / karıştırma biçimi
Etiket         : okurken fark edildi / aranırken bulundu
Ne kanıtlamaz  : olumlu çıksa bile söylenemeyecek olan
Maliyet        : hazır alanlardan mı, yeni betik mi
Yanıtlar       : <uzman>: ...   (sonraki turlarda eklenir)
```

## Denenen yollar (yalnız ekleme; çatal sayımı)

Önerilen her kart, sonucu ne olursa olsun buraya bir satır olarak girer. Onaylanmayanlar paydaya girmez ama burada sayılır.

| Kart | Uzman | Tarih | Fikir / ölçü | Durum | Aile |
|---|---|---|---|---|---|
| H1-k1 | matematikçi | 2026-12-06 | H1 kontrolü: sıklık-eşli ≥20 lemma + sûre sayısı eşli kol | seçilmedi (md. 59; öneren geri çekti) | H1 kontrolü |
| H1-k2 | kriptolog | 2026-12-06 | Lafız (Allah) merkezi için rastgele-anahtar ön-kaydı (tüm sözcük türleri, regresyon artığı) | bekliyor (md. 59; R sonucu bilinerek yazılacak; körlük bölümüne ONKAYIT_h1_kontrol §9.4b notu girer — md. 60a) | ayrı, Aile 2 dışı |

## Turlar

### Tur 1–2 — 2026-12-06: tanışma, proje değerlendirmesi, yeni üye

Katılan: dilbilimci, matematikçi, kozmolog, kriptolog, denetçi. Yalnız okuma; ölçüm yapılmadı, dosya değiştirilmedi.

**Uzlaşılanlar (5/5)**
- Tıp uzmanı ekibe kalıcı üye olarak girmesin (i'câz yanlılığı riski, ◈B biyolog merceğiyle örtüşme, ölçülebilir alanı yok).
  Gerekirse kozmolog kuralıyla dar, tek seferlik "çıpa sınayıcı" danışman.
- Yeni üye önceliği: **kontrol korpusu dilbilimcisi** ve **kıraat-mushaf / metin tarihçisi (nüzul dahil)**. Dördü korpusu
  birinci, dilbilimci metin tarihçisini birinci sıraya koydu (korpus doğru tabana kurulsun diye).
- Ekip kartları T2'nin 1040 paydasına **girmez**; ayrı keşif ailesi (matematikçinin kuralı: Aile 2 paydası = onaylanan
  kartların hipotez sayısı, ilk koşudan önce bir kez donar; sonra gelen kart yeni aileye; aileler arası düzeltme yok,
  aile sayısı ve toplam test sayısı her raporda yazılır). Kontrol korpusunda tekrarlanmadan "doğrulandı" denmez.
- Geri çekilen öneriler: bilim tarihçisi (kozmolog), belâgat ve ses/tilavet uzmanı (kriptolog). Belâgat "önceki bilgi"
  kontrolü olarak dilbilimciye alt görev.

**Öne çıkan bulgu ve borçlar**
- Kriptolog: H1 ölçüsü lafız ve Rab geçmeyen 3559 ayette de p≤0,00005 (`notlar/KESIF_h1_sonrasi.md`) — büyük olasılıkla
  sûre söz dağarcığı farkını ölçüyor. Rastgele anahtar (frekans-eşli lemma) kontrolü en acil iş. Matematikçi: ana kol
  sıklık-eşli (≥20 lemma), duyarlılık kolu + sûre sayısı eşli; T1'in kontrol kolu olarak, Aile 2 dışında.
- Denetçi: `tablolar/t2_tur/kume/U.json` için SHA KARARLAR'da yok (şu an sha256 340f3681…f6b0); ilk aile koşusundan önce yazılmalı.
- Denetçi: ◇ dışı taşmayı ölçen kalıcı betik yok → `betikler/denetim/romb_tasma.py` önerisi.
- Denetçi: kapanış notu md. 56–57'yi içermiyor (o oturum sürüyor olabilir).
  (Yönetici notu: anahtar_denetim tabanı `ciktilar/anahtar_denetim_raporu_tohum0.txt` olarak mevcut.)
- Kozmolog: çıpa el kayıtları tek kodlayıcılı, κ yok, kapsam eksik → çıpa sayımını kullanan her testten önce iki kör
  kodlayıcı; κ<0,80 ise "güvenilirlik yetersiz, keşif" etiketiyle raporlanır, kanıt olarak kullanılmaz.
- Dilbilimci: hitap kalıpları VOC etiketiyle mekanik çıkarılabilir; harfsiz nidâ (رَبَّنَا) el listesi ister.
  Duyarlılık kolu: düzeltmesiz / düzeltme katmanı + bağlam istisnaları.
- Matematikçi: güç sorunu (eşik 4,8e-5) → ikincil Holm/FDR rapor kolu; ölçüm tabanı commit hash + girdi SHA ile donar.

**Kullanıcı kararı bekleyen**
1. Yeni üyeler (iki aday, sırası).  2. Payda kuralı (Aile 2).  3. İş kotası önerisi (denetçi): tur başına en fazla 3 kart,
aynı anda en fazla 2 açık ön-kayıt, oturum başına en fazla 1 yeni koşu.  4. İlk iş: H1 rastgele anahtar kontrolü.

### Okuyucu site v1 — 2026-12-06 (kullanıcı isteği; `sunum/okuyucu/`)
Ekip ihtiyaçları (dilbilimci, matematikçi, kriptolog, kozmolog, denetçi) web tasarımcısına tek brif olarak verildi; v1 kuruldu.
Uzman onayı bekleyen tasarım seçimleri: (1) hitap kalıbı kuralı (VOC; أَيّ sonrası kelime; يَٰبَنِىٓ ءَادَمَ) — dilbilimci;
(2) "rastgele eşleşik sözcük" havuzu: lafız sıklığının ¼×–4× aralığı, sonuç çoğunlukla edat — kriptolog / matematikçi;
(3) ◈K fizik okuması için okuma kaydında satır yok — kozmolog (yeni kayıt mı, boş mu kalsın). Bilinen: 37:130 kelime hizası.

