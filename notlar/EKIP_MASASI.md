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
| H1-k2 | kriptolog | 2026-12-06 | Lafız (Allah) merkezi için rastgele-anahtar ön-kaydı (tüm sözcük türleri, regresyon artığı) | K-3 ile tek ön-kayıtta birleşti (md. 71b); bekliyor (md. 59; R sonucu bilinerek yazılacak; körlük bölümüne ONKAYIT_h1_kontrol §9.4b notu girer — md. 60a) | ayrı, Aile 2 dışı |
| K-3 | kriptolog | 2026-12-06 | Merkezi önceden seçmeyen okuma motoru: 3 ölçü (sûre yayılımı, derece-düzeltilmiş birlikte-geçiş merkezliliği, aralık kümelenmesi) her merkez + üç boyutlu eşleşik rastgele lemma için; H1-k2 ile birleştirme önerisi | onaylandı → ön-kayıt hazırlığı, H1-k2 ile birleşik (md. 71a–b); havuz kuralı matematikçide (md. 71g) | Aile 2 adayı (H1-k2 ile) |
| K-4 | kriptolog | 2026-12-06 | Konuşan / iltifât / edim merkezli söylem okuması (defter sah, bask, ilt, ilt_yon, edim; p1_isaret) | bekliyor, ertelendi (md. 71a; ilt_yon / edim marjinalleri görüldü — körlük notu md. 71h) | Aile 2 adayı |
| K-5 | kriptolog | 2026-12-06 | Aktör izleri okuması: aktörün sûreler arası rol profili tutarlılığı (JS ıraksaması; aktor_tablosu, adli2, rol) | bekliyor, ertelendi (md. 71a) | Aile 2 adayı |
| matematikci-1 | matematikçi | 2026-12-06 | K-3 / H1-k2 eşleşik havuz kuralı: 5 seçenek (A kriptolog üç boyut · B ¼×–4× bandı · C tabakalı en yakın k · D regresyon artığı · E ortak hedef ayet sayısına simetrik seyreltme); öneri E (v* = 40, isim + fiil, ortak havuz K = 196) + D duyarlılık kolu | bekliyor (md. 71g; kullanıcı kararı) | K-3 / H1-k2 ön-kaydının parçası (Aile 2 dışı) |
| metin_tarihci-T7 | metin tarihçi | 2026-12-10 | Dış kaynak bağımlılık sınıfı D0–D3; ayet↔olay gönderme türü A/B/C; iki yeni üye önerisi | kuyrukta (Q-53, Q-55, Q-56) | Aile 5 adayı |
| dilbilimci-T7 | dilbilimci | 2026-12-10 | Dış bağlamın anlama etkisi S0/S1/S2; sızıntı ölçüleri (meal ekleri, antropolog listesi grafı, kör↔bağlamlı fark κ); kıssa birimi motif + söz aktarımı | kuyrukta (Q-53, Q-54) | Aile 5 adayı |
| matematikci-T7-1 | matematikçi | 2026-12-10 | Kör ayet–olay eşleştirme (gerçek + yem çiftleri; Δ, AUC; sûre içi etiket karıştırma) | kuyrukta (Q-53) | Aile 5 adayı |
| matematikci-T7-2 | matematikçi | 2026-12-10 | Kör ↔ dış bağlamlı ↔ plasebo okuma karşılaştırması (~240 ayet; U(K,D)−U(K,P)) | kuyrukta (Q-53) | Aile 5 adayı |
| kriptolog-T7-1 | kriptolog | 2026-12-10 | Zaman ekseni merkezi: çoklu kronoloji + 4 sahte kronoloji | bekliyor (nuzul.json doğrulanmadan kurulamaz, md. 71f / 85l) | Aile 5 adayı |
| kriptolog-T7-2 | kriptolog | 2026-12-10 | Kıssa metinlerarası merkez: motif matrisi (ortak / yalnız Kur'an / yalnız dış / farklı biçim), ad maskeli, sahte motif kontrolü | kuyrukta (Q-53) | Aile 5 adayı |
| kriptolog-T7-3 | kriptolog | 2026-12-10 | Siyer / dünya tarihi olay eşlemesi, bağımsızlık sınıfı A/B/C, sahte olay listesi | kuyrukta (Q-53, Q-56) | Aile 5 adayı |
| denetci-T7 | denetçi | 2026-12-10 | Körlük sızıntısı yolları + 10 asgari şart; kota tanımı sorusu | kuyrukta (Q-54); kota sorusu açık | — |
| matematikci-kapi-sonuc | matematikçi | 2026-12-10 | Kapı sonucunun okunması; seçenekler (c) kapat · (a1) D_MIN = 21 + sürüm 5 + yeni kapı | kullanıcıya (Seviye 3) | Aile 3 Aşama 1 (çatal 1) |
| kriptolog-kapi-sonuc | kriptolog | 2026-12-10 | Yanıt: (c) şimdi; (a1) için 3 ek şart; güçlü null önerileri N1 üçlü-sınıf karıştırma · N2 blok karıştırma (tanı) · N3 sahte anahtar null'u · N4 karşılaştırmalı T3 | kullanıcıya (Seviye 3); N1–N4 bekliyor | Aile 3 Aşama 1 (çatal 1 alt dalları) |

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

### Tur 3 — 2026-12-06: kriptolog ayrı görev (okuma modelleri + gizli mesaj testleri)
Kullanıcı isteği: kriptolog korpustan yararlanarak okuma modelleri ve "kripto mesaj içeriyor mu" için kabul görmüş genel testler önersin.
Rapor: [`notlar/KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md`](KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md). Koşu yok; yalnız betimleyici envanter
(`betikler/kesif/kriptolog/envanter.py`) ve sentetik demo (`betikler/kesif/kriptolog/demo_sentetik.py`; Kur'an verisi okumaz).
- Kartlar (öncelik): K-3 merkez-agnostik motor (H1-k2 ile birleşsin) · K-4 konuşan / iltifât / edim · K-5 aktör izleri. 14 model katalogda (kart değil).
- Testler: genel soru şemasız test edilemez; önerilen sıra T14 güç analizi → T4 koşullu entropi + karıştırma farkı, T3 periyot → T7 konumsal
  anahtar sözcük, T15 yerel anomali → (kontrol korpusu sonrası) T5, T2, T1, T12. Önerilmeyen: NIST / TestU01 doğal metne, ELS, "19" türü sayım.
- Körlük kaybı: keşifte `ar_saf` tek-harf sıklıkları, `fs` sınıf marjinalleri, `ilt_yon` / `edim` marjinalleri görüldü (rapor §3.3).
- Veri: besmele 112 (`ar`), `ar_saf` temiz; `ar_saf` boşlukla bölününce 4.532 harfsiz token (vakıf / hizb / secde); `nuzul.json` bellekten.
- Kullanıcı kararı bekleyen 7 soru (rapor §4). Yanıt bekleyen uzmanlar: matematikçi (K-3 ölçüleri, eşleşik havuz), dilbilimci (K-4),
  metin_tarihci (alfabe / taban, nuzul.json), korpus_dilbilimci (Aşama 3), denetçi.

**Tur 3 kullanıcı kararları (md. 71):** yalnız K-3, H1-k2 ile tek ön-kayıt · Aile 3 açıldı, Aşama 0 şimdi (yalnız sentetik güç analizi) ·
taban rasm-2, iskelet duyarlılık · ELS tek sıkı ön-kayıtla (dışlanmadı; "19" açılmadı) · nuzul.json kontrol korpusuyla birlikte ·
eşleşik havuz kuralı → matematikçi kart yazacak (K-3 ön-kaydı ondan önce donmaz).

#### Tur 3 yanıtı — matematikçi: eşleşik havuz kuralı (md. 71g)

```
KART matematikci-1   (tur 3)
Fikir          : K-3 / H1-k2 için "rastgele eşleşik lemma havuzu" kuralı. Merkez seçimi etkisini sıklık ve yayılma
                 fırsatı (exposure) farkından ayırmak için havuz, merkezle aynı fırsatı taşıyan lemmalardan kurulmalı;
                 ama sonucun kendisi (sûre dağılımı / DP) sabitlenmemeli. Öneri: ortak hedef ayet sayısına simetrik
                 seyreltme (seçenek E), duyarlılık kolu regresyon artığı (seçenek D).
Alan / kavram  : nedensel çıkarımda eşleştirme (exact + kaliper + en yakın k), aşırı eşleştirme (overmatching),
                 ortak destek (common support), ekolojide seyreltme (rarefaction), sıra testinde çözünürlük 1/(K+1).
İşlemsel tanım : Kovaryatlar (yalnız bunlar; test ölçüsü DEĞİL): sınıf (isim / fiil / PN / işlev; bölüt çoğunluğu,
                 işlev = P ya da PRON, DEM, REL, T, LOC, COND, INTG, NV, ADDR — h1_kontrol DISLA_ETIKET), n = kelime
                 sıklığı, v = ayet-varlık sayısı (6236 ayet), n/v = ayet içi tekrar, kök DP (kok_profil.json).
                 Betik: betikler/kesif/matematikci/havuz_betimleme.py → ciktilar/kesif/matematikci/havuz_betimleme.json.
Kontrol        : K-3'ün kendisi bir kontrol kurgusu; bu kart yalnız havuzu tanımlar. İşlev sözcükleri ayrı negatif
                 kontrol kümesi (kriptolog K-3 (3)); hipotez sayısına girmez.
Null model     : değişmez (K-3 kartı). Havuz, sıra istatistiğinin referans dağılımıdır: p = (r + 1) / (K + 1).
Etiket         : tasarım önerisi; koşu yok. Sayımlar BETİMLEYİCİ (aşağıda çatallarıyla).
Ne kanıtlamaz  : Hiçbir havuz "merkez seçimi etkisi"ni sıklık / tür / sûre söz dağarcığından TAM ayıramaz; yalnız
                 önceden yazılmış kovaryatlara göre ayırır. Kur'an içi (md. 53d).
Maliyet        : havuz üretimi küçük betik (yalnız n, v, sınıf okur); seyreltme ölçü betiğine B = 200 tekrar yükü.
```

**1. Sorun: neyi sabit tutmalı?**
- Merkezlerin kovaryatları (betimleyici): lafız اللَّه n 2699 / v 1821 (morph'ta PN) · Rab رَبّ n 975 / v 866 (isim) ·
  hitap kalıbı (VOC + أَيّ sonrası + يَٰبَنِىٓ ءَادَمَ; okuyucu kuralı) n 515 kelime / v 363 · aktörler 61 (58 PN), v medyanı 5, 45'inde v < 20.
- Destek sorunu: lafzın v'si bütün içerik isimlerinin üstünde (en yaygın içerik ismi v 440; fiillerde 1321 ve 1149).
  Lafzın yarısına (v ≥ 910) ulaşan içerik lemması 2, Rab'ın yarısına (v ≥ 433) 5. Lafız sıklığına yakın olan yalnız
  işlev sözcükleri (v ≥ 400: 21 işlev, 2 isim, 3 fiil) → ¼×–4× bandının edat getirmesi bundan.
- Sabit tutulması gereken: yayılma fırsatı (v), ayet içi tekrar (n/v; kelime düzeyi ölçüler için), sözcük sınıfı
  (işlev / içerik), ayet evreni ve lafız ayetlerine davranış (her merkezde aynı).
- Sabit TUTULMAMASI gereken: sûre düzeyi dağılım (DP). DP, ölçü 1'in (sûre yayılımı) kendisine çok yakın ve ölçü 3'ün
  (aralık kümelenmesi) sûre ölçeğindeki karşılığı; DP ±0,05 eşleştirmesi ölçü 1'i yapı gereği null'a iter (aşırı
  eşleştirme). Ayet uzunluğu (ölçü 2'yi mekanik etkiler) havuzda değil, ölçü 2'nin null'unda (ayet boyunu koruyan
  konfigürasyon modeli) tutulmalı.
- Ölçü tanımı notu (K-3 ön-kaydına): H1'in ρ̂ = (V − μ₀) / (p̄(1 − p̄)) ölçüsü, sabit göreli türdeşsizlikte
  (c² = Var(p_s) / p̄²) p̄ ile mekanik büyür (ρ ≈ c² p̄ / (1 − p̄)) → sıklık eşlemesi bu ölçüde zorunlu.

**2. Güç ↔ yanlılık ödünleşimi (nicel).** Sıra testinde en küçük p = 1/(K+1). Aile içinde m test Bonferroni ile
sınanırsa K ≥ m/α − 1 gerekir: m = 9 (3 ölçü × lafız, Rab, hitap) → K ≥ 179; aktörler de girerse (ör. 5 aktör) m = 24 → K ≥ 479.
Eşleştirmede K büyüdükçe kalite düşer (C, isim tabakası, havuz medyan v / merkez v): lafız k19 0,13 → k39 0,076 → k99 0,038 → k199 0,024;
Rab 0,31 → 0,18 → 0,084 → 0,050; hitap 0,31 → 0,31 → 0,21 → 0,18. v oranı [½, 2] kaliperiyle K: lafız 0, Rab 2, hitap 26.
Sonuç: hiçbir eşleştirme seçeneği lafız ve Rab için hem K ≥ 179 hem iyi eşleşme veremez. Bu ikilemi kıran tek yol,
sıklık farkını merkezi (ve havuzu) ortak bir hedefe seyrelterek yapı gereği sıfırlamaktır (E).

**3. Seçenekler** (sayımlar betimleyici; ham morph, 6236 ayet, birim kelime)

| | Tanım | Havuz K (lafız / Rab / hitap) | Eşleşme kalitesi | Ortak / ayrı | Düşük sıklık, kalıp merkez | Lafız / PN |
|---|---|---|---|---|---|---|
| A kriptolog | aynı ana tür + v ±%25 + kök DP ±0,05; K < 20 ise bantlar orantılı genişler | dar: 0 / 0 / 19 (hitapta DP yok) · K ≥ 20 için genişleme ×9,3 / ×3,8 / ×1,25 | lafız PN tabakasında anlamsız (medyan v oranı 0,002); Rab v bandı 40–1692, medyan oran 0,09; hitap iyi (0,86) | merkez başına ayrı | Rab'da eşleşen yok; kalıpta tür ve DP tanımsız | PN merkezi PN ile eşler (PN'lerin en yaygını v 131) |
| B okuyucu | kelime sıklığı ¼×–4×, tür serbest | 18 / 51 / 84 | sıklık iyi (medyan v oranı 0,74 / 0,41 / 0,66) ama sınıf bozuk: işlev 16/18, 28/51, 32/84 | ayrı | çalışır | lafız dışlaması yok; PN serbest |
| C tabakalı kNN | tam tabaka (isim) + (log v, log n/v) standart uzaklıkta en yakın k; v ≥ 20; merkez / esmâ / aktör / PN dışı | k = 39: 39 / 39 / 39 (evren 217 / 217 / 381) | k39 medyan v oranı 0,076 / 0,18 / 0,31 | ayrı | hitap için isim + fiil evreni | lafız isim tabakasına konur (beyan) |
| D regresyon | v ≥ 20 bütün içerik lemmaları (isim + fiil), ölçü ~ log v + log(n/v) + sınıf; merkezin artığının sırası (H1 kontrol kol 5 emsali; H1-k2'nin özgün önerisi) | 381 (ortak) | eşleşme yok; destek: v ≥ merkez/2 olan 2 / 5 / 28 → lafız ve Rab dışdeğerleme (extrapolation) | ortak | kalıp, ayet göstergesi olarak girer | ana kolda lafız dışlaması yok |
| E simetrik seyreltme (öneri) | her lemma ve merkez ayet düzeyinde ortak hedef v*'a seyreltilir (v* ayeti yerine koymadan; B = 200 çekiliş, ölçü ortalaması); havuz = v ≥ v* bütün içerik lemmaları | v* = 40: 196 (isim 109, fiil 87; min p 0,0051) · v* = 50: 153 (0,0065) · v* = 20: 381 (0,0026) | sıklık yapı gereği birebir (p̄ herkes için aynı); sınıf karışımı ve n/v kalan kovaryat | ortak, tek donmuş liste | Rab, hitap, v ≥ v* aktörler doğrudan; v < v* merkez yalnız betimleme | ana kolda yok; PN, esmâ (72), merkezler, aktörler havuz dışı |

**4. Önerim: E (v* = 40, isim + fiil, ortak havuz K = 196) ana; D duyarlılık kolu.** Gerekçe: (i) lafız için ortak
desteği olan tek yol; (ii) m = 9'da Bonferroni eşiğine (0,0056) çözünürlük yetiyor (v* = 50'de yetmiyor); (iii) tek ortak
liste → K-3'ün "merkez bir dağılımda konumdur" fikrine uygun, tek SHA; (iv) ρ̂'nin p̄ bağımlılığını yok eder.
Bilinen bedeller (ön-kayda yazılır): seyreltme kısa erimli kümelenmeyi sık sözcükte daha çok seyreltir → ölçü 3'te lafız
ve Rab aleyhine (tutucu) yanlılık; lafız için "ayırt edilemedi" sonucu ölçü 3'te zayıf bilgidir. B çekilişin ortalaması
sık lemmada gürültüyü azaltır, havuz yayılımı daha geniş kalır → yine tutucu yön. D kolu dışdeğerleme yapar, yönü bilinmez;
iki kol ayrışırsa yalnız kaydedilir, hüküm E'den.
- Tabaka: isim + fiil karışık (yalnız isim v* = 40'ta K = 109, min p 0,009 → m = 9'a yetmez). Sınıf, D kolunda kovaryat.
- Aktörler: hipotez ailesi dışı betimleme (58/61 PN; PN havuzu v ≥ 20'de 16 lemma; v ≥ 40 olan aktör 7).
- Hitap: ayet göstergesi olarak seyreltilir; ölçü 2'de kalıbın kendi sözcükleri (يَا, أَيّ, münâdâ) komşu sayılmaz.
  Harfsiz nidâ (رَبَّنَا) VOC'ta yok → kalıp eksik sayılır (dilbilimci el listesi; bilinen sınır).
- Lafız dışlaması (md. 37 / 60): ana kolda HİÇBİR merkezde yok (lafız merkezi dışlamalı tanımlanamaz; md. 60a dışlamanın
  sıralamayı değiştirdiğini gösterdi). Lafız dışlamalı kol yalnız Rab / hitap için betimleme (v* = 40'ta K = 99; Rab v 673,
  hitap v 201). Bu kol H1 kontrolünün yinelemesidir; sonucu bilindiğinden kanıt sayılmaz.
- PN: havuzdan dışlanır (H1 kontrol emsali); lafız ve PN aktörler isim + fiil havuzuyla karşılaştırılır — bu bir beyandır,
  ön-kayda "PN tabakası yeterli değil (v ≥ 20 PN: 16, v ≥ 50: 6)" gerekçesiyle girer. ناس gibi kural seçen lemma elle çıkarılmaz.
- Duyarlılık sayısı bilerek tek (D); v* ve tabaka alternatifleri kol değil, karar olarak sorulur (çatal büyümesin).

**5. Havuz ne zaman donar (sonuçlara bakmadan).** Havuz listesi, yalnız n, v, sınıf ve dışlama kurallarını okuyan AYRI bir
betikle üretilir (ölçü kodunu içe aktarmaz); liste + betik SHA'sı K-3 / H1-k2 ön-kaydına yazılır ve ön-kayıtla birlikte
dondurulur (Seviye 3), hiçbir merkez ya da havuz lemması için hiçbir K-3 ölçüsü hesaplanmadan önce. Seyreltme tohumu
`default_rng([20261206, 67, merkez_j, b])` ön-kayıtta. Donmadan sonra liste değişirse sapma.

**6. Körlük ve veri notları (ön-kayda girer).**
- `kok_profil.json` kök düzeyinde DP ve aralık `cv` taşır = ölçü 1 ve 3'ün kök düzeyi yakın akrabaları; dosyayı okuyan her
  uzman için körlük kısmen bozuk. Bu turda yalnız DP alanı okundu (ekrana أله 0,268 ve سمو düştü); `cv` okunmadı.
- Rab × ölçü 1 hücresi H1 kontrolüyle (md. 60) ve lafız × ölçü 1 KESIF tablosuyla (A sınıfı) zaten biliniyor → bu hücreler
  "körlük bozuk; doğrulayıcı değil" etiketi taşımalı.
- Kök DP ≠ lemma DP: v ≥ 50 havuz evreninde (152 lemma; 137'sinin kökünde birden çok lemma) medyan |fark| 0,046, 75'inde > 0,05
  → kriptoloğun ±0,05 toleransı birim hatası mertebesinde (bu sayım için havuz lemmalarının lemma DP'si hesaplandı; merkezler için hesaplanmadı).
- Çatallar: ham morph (morph_duzeltme yok), 6236 ayet (H1'in tekil 6133'ü değil), kelime birimi. Tutarlılık sınaması:
  isim, lafız dışlamalı v ≥ 50 sayımı 39 (H1 kontrol K = 38; fark tekilleştirme ve bölüt süzgecinden).
- Sayım çatalları (betimleyici): A 7 yapılandırma, B 3, C 15, D 2, E 10 (5 v* × lafız dışlamalı / dışlamasız), aktörler
  61 × 2, desen havuzu 2 (hitap için etiket havuzu: 58 etiket, v ±%50'de 9 → kullanılmadı), DP farkı 1.

**Kullanıcıya sorulacaklar (tek tek; Seviye 2):**
1. Havuz yöntemi: (a) A kriptolog · (b) B ¼×–4× bandı · (c) C tabakalı kNN · (d) D regresyon · (e) E seyreltme + D duyarlılık. Eğilim (e).
2. Hedef ayet sayısı v*: (a) 40 (K 196) · (b) 50 (K 153; m = 9'da eşik çözünürlüğü yetmez) · (c) 20 (K 381; ölçü 3 gürültülü). Eğilim (a).
3. Havuz sınıfı: (a) isim + fiil · (b) yalnız isim (K 109) · (c) isim + fiil + işlev. Eğilim (a).
4. Aktörler: (a) betimleme, aile dışı · (b) v ≥ v* aktörler aileye (m büyür, K yetmez). Eğilim (a).
5. Lafız dışlaması: (a) ana kolda yok; Rab / hitap için betimleme kolu · (b) hiç yok · (c) ana kolda (lafız merkezi tanımsız). Eğilim (a).

#### KART matematikci-1 ek (tur 3) — A kuralı altında bant genişletme senaryoları (md. 71i–k)

Betik `betikler/kesif/matematikci/havuz_A_genisleme.py` → `ciktilar/kesif/matematikci/havuz_A_genisleme.json`. BETİMLEYİCİ:
yalnız havuz büyüklüğü ve eşleşme kalitesi. K-3 ölçüleri / H1 istatistiği hesaplanmadı. `kok_profil.json` okunmadı; DP lemma
düzeyinde (Gries, 114 sûre, kelime payı) yeniden hesaplandı. Merkez DP değerleri yalnız eşleştirmede kullanıldı, yazılmadı.
Veri ve dışlamalar matematikci-1 ile aynı (ham morph, 6236 ayet; merkezler, Allâhümme, 72 esmâ, 61 aktör havuz dışı).
Çatal: 5 tabaka tanımı × 4 hedef K × 3 genişletme kuralı = 60 + DP tavanlı kol 3 merkez × 3 tavan = 9.

**Genişletme adım kuralı (tanımlanan).** Adım k = 0, 1, 2, …: t_v = 0,25·1,25^k, t_dp = 0,05·1,25^k. v bandı log-simetrik
[v_m/(1+t_v), v_m·(1+t_v)] (k = 0'da alt uç −%20); DP bandı |DP − DP_m| ≤ t_dp. Durma: K ≥ hedef olan ilk k. Tür şartı hiç
gevşemez. Lafız morph'ta PN: PN tabakasında (98 lemma, en yaygını v 131) K ≥ 20 ancak k = 40'ta, bantlar anlamsızken ulaşılıyor
→ lafız için tabaka "isim" (beyan) sayıldı. Hitap: isim + fiil (tür serbest kolda edat payı %24–41).
Karşılaştırılan kurallar: R1 iki bant birlikte · R2 yalnız v (DP ±0,05 sabit) · R3 yalnız DP (v ±%25 sabit) ·
R4 DP tavanlı (|ΔDP| ≤ 0,10 sabit, v ≥ 20, yalnız v genişler).
- k = 0 (dar A, lemma DP): lafız 0 · Rab 0 · hitap 6.
- R3 hiçbir merkezde 20'ye ulaşmıyor (en çok 0 / 0 / 10); R2 en çok 14 / 11 / 31 → DP ±0,05 sabitken lafız ve Rab hiçbir v bandında K = 20'ye ulaşamaz.
- R1'de t_dp k ≈ 14'ten sonra 1'i geçer: DP şartı fiilen kalkar, havuz "en yaygın K isim"e dönüşür.

**Senaryo tablosu (R1; parantezde R4 = DP ≤ 0,10).** Medyan v oranı = havuz v / merkez v; "2×" = v'si 2 kattan az farklı olanlar.

| Senaryo | Merkez | Katsayı (1+t_v) / k | K | Medyan v oranı | 2× | |ΔDP| medyan / %90 | Edat |
|---|---|---|---|---|---|---|---|
| (2) K ≥ 20, betimleme | lafız | ×44 / 17 (R4: ×12,7 / 11) | 20 | 0,14 (0,14) | 0 | 0,052 / 0,079 (0,045) | 0 |
| | Rab | ×23 / 14 (R4: ×6,1 / 8) | 25 (20) | 0,27 (0,29) | 2 | 0,064 / 0,098 (0,051) | 0 |
| | hitap | ×2,4 / 4 (R4: ×1,6 / 2) | 21 (20) | 0,74 (0,74) | 21 (20) | 0,050 / 0,098 (0,042) | 0 |
| (3) ölçü 1 × 3 merkez, K ≥ 59 | lafız | ×108 / 21 · R4: en çok 31 | 66 | 0,06 | 0 | 0,111 / 0,224 | 0 |
| | Rab | ×56 / 18 · R4: en çok 27 | 71 | 0,11 | 2 | 0,142 / 0,232 | 0 |
| | hitap | ×11,6 / 11 (R4: ×5,1 / 7) | 63 (59) | 0,45 (0,42) | 26 (22) | 0,053 / 0,127 (0,044) | 0 |
| (3b) 2 ölçü × 3 merkez, K ≥ 119 | lafız / Rab / hitap | ×212 / ×108 / ×23 | 134 / 144 / 134 | 0,033 / 0,066 / 0,24 | 0 / 2 / 26 | 0,21 / 0,24 / 0,11 (medyan) | 0 |
| (1) 9 test, K ≥ 179 | lafız / Rab / hitap | ×331 / ×136 / ×36 | 201 / 180 / 222 | 0,024 / 0,055 / 0,18 | 0 / 2 / 26 | 0,26 / 0,26 / 0,17 (medyan) | 0 |

**Okuma.**
- (1) ve (3b): A kuralı yalnız adda kalıyor. DP farkı medyanı 0,2'yi aşıyor ve lafız ile Rab, kendilerinden 15–40 kat seyrek isimlerle karşılaştırılıyor.
- (3) lafız ve Rab: DP'yi 0,10'da tutan hiçbir bantta K = 59'a ulaşılamıyor (en çok 31 / 27).
- Hitap: K = 59'a kadar kabul edilebilir eşleşme var (R4, |ΔDP| medyanı 0,044).
- Holm düzeltmesi bu sorunu çözmez: en küçük p yine α/m ile karşılaştırılır.
- Aktörler: v ≥ 20 olan 16 aktör var. Aileye girerlerse 3 ölçüyle m = 9 + 48 = 57 test olur, K ≥ 1139 gerekir. Bu, tüm evrende (v ≥ 20 isim + fiil 381) imkânsız. Yalnız ölçü 1 ile bile m = 19 → K ≥ 379 gerekir.

**Önerim: genişletme kuralı R4, senaryo "(3) yalnız hitap test edilir, lafız ve Rab betimlenir".**
- Kural R4: v log-simetrik genişler (×1,25 adımlarla), DP tavanı ±0,10, tür gevşemez, v ≥ 20.
- Test edilen hücreler önceden yazılmış bir kalite ölçütünü geçen hücrelerdir. Ölçüt: |ΔDP| medyanı ≤ 0,10 ve havuzun en az %33'ünün v'si 2 kat içinde. Bunu yalnız hitap geçiyor.
- Hitap × 3 ölçü = 3 test → eşik 0,0167, K ≥ 59 (R4: K = 59, katsayı ×5,1).
- Lafız ve Rab K ≥ 20 ile "betimleme, eşleşme zayıf" etiketi taşır; hüküm cümlesi yazılmaz.
- Gerekçe: A kuralı kullanıcının seçimidir. Bu kural lafız ve Rab için ancak DP ve v şartı fiilen kaldırılarak test gücüne ulaşıyor. O noktada A kuralı yerine "en yaygın isimler" sınanmış olur ve yanlılık p değerinden büyük olur.
- Kalite ölçütü ve hücre listesi, ölçüm yapılmadan, havuz listesi SHA'sıyla birlikte ön-kayıtta donar.

**Kullanıcıya sorulacaklar (tek tek; Seviye 2):**
1. Genişletme kuralı: (a) R4: DP tavanı 0,10, yalnız v genişler · (b) R1: iki bant birlikte, tavan yok (DP fiilen kalkar) · (c) R2: yalnız v, DP ±0,05 (lafız 14, Rab 11'de kalır). Eğilim (a).
2. Hedef K / test edilen hücreler: (a) yalnız hitap × 3 ölçü test, K ≥ 59; lafız ve Rab betimleme · (b) ölçü 1 × 3 merkez, K ≥ 59 (lafız ve Rab için DP kalkar) · (c) 9 test, K ≥ 179 · (d) hepsi betimleme, K ≥ 20. Eğilim (a).
3. Lafız tabakası: (a) isim (beyan) · (b) PN (K ≥ 20 yalnız anlamsız bantla). Eğilim (a).
4. Aktörler: (a) betimleme, aile dışı · (b) aileye girsin (K yetmez). Eğilim (a).

## Tur — Okuma 2 hazırlığı, tur 1 (açıldı 2026-12-07, yönetici)
Kullanıcının isteği: "bu okumadan çıkardığımız dersler neler, okumaya kimler eşlik edebilir, herkesten bir görüş alalım; yeni bir okumada ne olmalı,
neler kayıt altına alınmalı; sonra okuma planı çıkaralım." Kapsam: ilk okumanın (6236 / 6236) dersleri; ikinci okumanın amacı, rolleri, kayıt şeması,
körlük ve usul. Uzmanlar: on uzmanın hepsi. Kartlar: `notlar/ekip_masasi/okuma2_tur1/<uzman>.md`. Bu turda karar yok; kartlar yönetici sentezine gider.
- Tur 1 kapandı (2026-12-07): 10 kart + yönetici sentezi `notlar/ekip_masasi/okuma2_tur1/SENTEZ.md`. Temsilci kartını (salt okur araç) yönetici dosyaya koydu. Kararlar kullanıcıya tek tek gidecek.

## Tur — Okuma 2 şeması, tur 2 (açıldı 2026-12-08, yönetici; "gece oturumu")
**İş bölümü (kullanıcı, 2026-12-08):** "sabah kararları hep o oturum ve demında olmalı" / "biz buradan kendi gündemimize devam edeceğiz" → gündem: "Şema tasarımı (Evre 1)".
Sabah oturumu kararları sorar ve Evre 0'ı yürütür; bu oturum Evre 1 şema turunu yürütür ve kararları sormaz — çıkan kararlar `notlar/KUYRUK_okuma2.md`'ye yazılır,
sabah oturumu sorar. Sabah oturumu Evre 1 dosyalarına (`notlar/ekip_masasi/okuma2_tur2/`, `notlar/ONKAYIT_okuma2_sema_taslak.md`) yazmaz.
Kapsam: md. 84 (yeni sürüm + kör uyum; Kur'an'a dayalı tanımlar: ne anlatıyor / kavramlar / uçlar), md. 85 (pilot 37, körlük (e), hakem (f), kozmik karşılaştırma (i),
kıraat (l)). Uzmanlar: dilbilimci, kriptolog, matematikçi, kozmolog, metin tarihçi, korpus dilbilimci; sonra denetçi. Pilot sûre 37 örnek olarak KULLANILMAZ (pilot temiz kalır).
Kartlar: `notlar/ekip_masasi/okuma2_tur2/<uzman>.md`.
- Tur 2 kartları geldi (6/6); yönetici taslağı `notlar/ONKAYIT_okuma2_sema_taslak.md` (0.1) ve karar kuyruğu `notlar/KUYRUK_okuma2.md` (Q-1…Q-17, sabah oturumu sorar). Sıradaki: tur 3 (çapraz yanıtlar) + denetçi.
- Tur 5 kapandı (2026-12-08): denetçi son kontrolü 'Taslak 1.0'a hazır (kararlar beklenir)'; `ONKAYIT_okuma2_sema_taslak.md` 1.0 (DONDURULMADI), kuyruk Q-1…Q-30 sabah oturumunda sorulur.

## Tur — Okuma 2: dış bağlam kolu ve yeni üyeler, tur 7 (açıldı 2026-12-10, yönetici; Mercek Oturum 25)
Kullanıcının sorusu (2026-12-10): "zamanlanmış görev aslında ilk okumadan çıkardığımız dersler ile ikinci okumayı kurmak orada acana bir antrpolog, dinler tarihçisi,
dünya tarihi, akan olayların diğer kaynaklarda eşleşmesi zaman çizelgesi açısından faydalı olur mu? ayrıca islam tarihi, siyer gib eşleşmeler" — yöneticinin ön görüşüne
"evet" (tur açılsın). Kapsam: Okuma 2'ye dış kaynaklı bir bağlam kolu (dinler tarihi / kıssa paralelleri, İslam tarihi ve siyer zaman çizelgesi, dünya tarihi, antropoloji)
girmeli mi, nereye (hangi evre), körlük ve "her tanım Kur'an'a dayalı" (md. 84) nasıl korunur, döngüsellik (siyer / nüzul / esbâb Kur'an'dan türetilmiş olabilir) nasıl
ölçülür, kaç yeni üye (Seviye 3) gerekir. Uzmanlar: metin_tarihci, dilbilimci, matematikci, kriptolog, denetci. Kartlar: `notlar/ekip_masasi/okuma2_tur7/<uzman>.md`.
Bu turda karar yok; olgunlaşan kartlar `notlar/KUYRUK_okuma2.md`'ye girer ve sabah oturumunda sorulur (md. 85h iş bölümü).
- Tur 7 kapandı (2026-12-10): 5 kart + yönetici sentezi `notlar/ekip_masasi/okuma2_tur7/SENTEZ.md`; kuyruğa Q-53…Q-56 (sabah oturumu sorar).
