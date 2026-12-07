# Ön-kayıt — K-3 / H1-k2 birleşik (Aile 4 · set EK_merkez · aday 1043): merkez sırası (lafız, Rab, hitap) üç ölçüde eşleşik rastgele lemmalara göre

## §0 Durum

**Durum:** SÜRÜM 5 (2026-12-07, matematikçi). **DONDURULDU (KARARLAR md. 73; parmak `tablolar/k3_parmak.json`, SHA md. 73a). Gerçek koşu yapılmadı.** Betik denetimi (`rapor_K3_betik.md`, KOŞULLU GEÇER) K1 ve C1–C5 işlendi (§16.1). Tanım açığı yok
(md. 72a–t); **T21 (MC payı formülü) kullanıcı toplu onayı bekliyor** (§15.2). Hitap havuzu K = 59 (ham ana; tekil kol 1'de 59), kalite ölçütü (md. 72m) tuttu, ölçüm öncesi NaN denetimi (§7.1) geçti. Gerçek veri yükleyici ve
ölçüm akışı `k3_olcum.py`'de yazıldı (gerçek kip yalnız `K3_KOSU_ONAYI=evet` + `tablolar/k3_parmak.json` denetimiyle açılır; parmak dosyası ÜRETİLMEDİ). Karıştırılmış
gerçek iskelet denemesi (§13.3a) ve son betikle yapay kalibrasyon yeniden üretimi (§12) yapıldı. Gerçek veride hiçbir K-3 ölçüsü ve H1 istatistiği hesaplanmadı.
Denetimler: `rapor_K3_onkayit_0.md` KOŞULLU GEÇER → sürüm 1; `rapor_K3_onkayit_1.md` GEÇER → sürüm 2; `rapor_K3_onkayit_2.md` GEÇER → sürüm 3;
`rapor_K3_onkayit_3.md` GEÇER (C1–C3 metin; madde 5 kalibrasyon eşitliği) → sürüm 4.
**Adlar (md. 72p):** Aile 4 (payda kuralı md. 58b) · aday seti **EK_merkez** · aday no **1043** (aday kaydı `bulgular/aday_bulgular.json`'a dondurmada girer).
Yazılanlar: bu metin; hitap modülü `betikler/k3_hitap.py` → `tablolar/k3_hitap_kelimeleri.json` (dondurulacak girdi); ortak havuz kuralı
`betikler/k3_havuz_kural.py`; havuz betiği `betikler/k3_havuz.py` → `tablolar/k3_havuz_taslak.json` (yalnız kovaryat); ölçüm iskeleti `betikler/k3_olcum.py`
(yalnız `--yapay`) → `ciktilar/k3/yapay_kalibrasyon.json` (sürüm 1 koşusu), `ciktilar/k3/parmak_sinama.json` (sürüm 3); tanı / üyelik sayımları
`betikler/kesif/matematikci/k3_ortusme.py`, `k3_hitap_havuz_tani.py` → `ciktilar/kesif/matematikci/` (ölçü değil).
**Sıra:** T21 toplu onayı + denetçi kısa teyit (sürüm 5) → dondurma (Seviye 3; §13.4 paketi) → tek koşu (Seviye 3).
**Etiket:** Ekip masası kartı (K-3, kriptolog) + H1-k2 (kriptolog; md. 59, 60a). **Aile 4**, Aile 2 dışı (md. 71b, 72p; payda kuralı md. 58b).
T2'nin 1040 paydasına girmez. Sonuçlar **"Kur'an içi"**dir (md. 53d); kontrol korpusunda tekrarlanmadan "doğrulandı" denmez.
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 53d · 58b · 58c · 59 · 60 (a, b) · 64 · 71 (a, b, g, h, i, j, k, l, m, n, o) · 72 (a–t; 72s, 72b'yi değiştirdi; 72t T16–T19 onayı).
**Kaynak belgeler:** `notlar/KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md` (K-3 kartı, §1.1, §1.3, §3.3) ·
`notlar/EKIP_MASASI.md` (H1-k2 satırı; KART matematikci-1 ve ek) · `notlar/ONKAYIT_h1_kontrol.md` (§3–§6, §9.4–§9.4b) · `notlar/KESIF_h1_sonrasi.md`.
**Öncelik kuralı:** Karar defteri bu metinden önce gelir.

### §0.1 Yazarın teknik tamamlamaları
T1–T12, T14, T15 kullanıcı onaylı (md. 72r); T13 md. 72q ile ayrı karara bağlandı (§8); T16–T19 onaylı (md. 72t). Sürüm 4'te betik yazılırken gereken uygulama ayrıntıları §15.2 T20'de (karar değil, uygulama):
**T16** M1'de yâ'sız أَيُّهَا'yı izleyen kelime (münâdâ) de hitap kelimesidir (okuyucu kuralının أَيّ sonrası kuralıyla tutarlı; denetim 2: 10 münâdânın hepsi işlevce aynı,
56:51'de sıfat doğru olarak dışarıda). **T17** M2'nin "önceki kelime fiil / إِنّ" dışlaması mekanik uygulanamaz (قالَ رَبِّ ve 2:286 ٱكْتَسَبَتْ ۗ رَبَّنَا nidâdır) → md. 72b'nin
adını verdiği 2 kelime (25:21:12, 35:34:9) sabit liste; yâ'lı رَبِّى dışlaması mekanik ve md. 72b'nin 6 ayetiyle birebir (denetim 2: 8/8 doğru dışlama). M2 artık
yalnız kol 7'dedir. **T18** Kol 7 (M2 dahil hitap) ana havuzu kullanır, kendi havuzu kurulmaz (§9.6 gerekçesi). **T19** Ölçüm öncesi NaN denetimi (§7.1):
ölçü 3'ün "< 5 sûre içi aralık" koşulu yalnız konum sayımıyla, havuz betiğinde; ana kolda tutmazsa havuz betiği durur.

---

## §1 Amaç ve kapsam

**Soru (K-3):** "Merkez" önceden seçilmiş bir okuma tercihi mi, yoksa metnin ölçülebilir bir özelliği mi? Aynı üç ölçü her aday merkez için
hesaplanır ve merkez, kendisiyle eşleştirilmiş rastgele lemmaların dağılımı içinde **bir konum** olarak raporlanır (kriptolog kuralı:
"merkezi rastgele bir anahtarla değiştir, aynı yapı çıkıyor mu bak").
**Soru (H1-k2):** H1'in sûre düzeyi yayılımı lafız (اللَّه) için eşleşik rastgele anahtara göre ayırt edilebiliyor mu? md. 71m ile bu soru
**betimleme** koluna indi (lafız teste girmez; kullanıcıya açıkça bildirildi).

**Hücreler (md. 71m, n, o):**

| Merkez | Ölçü 1 | Ölçü 2 | Ölçü 3 | Statü |
|---|---|---|---|---|
| hitap (nidâ kalıbı) | TEST | TEST | TEST | Aile, m = 3, eşik 0,05/3 |
| lafız (اللَّه) | betimleme · doğrulayıcı değil | betimleme | betimleme | "betimleme, eşleşme zayıf"; hüküm cümlesi yok |
| Rab (رَبّ) | betimleme · doğrulayıcı değil | betimleme | betimleme | aynı |
| 16 aktör (v ≥ 20) | betimleme | betimleme | betimleme | aile dışı (md. 71o) |

"Doğrulayıcı değil" (md. 60, KESIF): Rab × ölçü 1 H1 kontrolüyle, lafız × ölçü 1 KESIF tablosuyla (A sınıfı) önceden biliniyor.

**Ne kanıtlamaz.** Hitap üst uçta çıksa bile "metnin merkezi hitaptır" denemez; denebilecek olan "bu ölçüde hitap, önceden yazılmış kurala
göre eşleştirilmiş lemmalardan ayırt edilir"dir. Alt uçta ya da ortada çıkması "merkez değildir" demek değildir: ölçülerin kapsamı dardır.
Havuz merkezle yalnız tür, v ve DP'de eşleşir; anlam, sözdizimsel işlev ve kalıp oluşu eşleşmez (hitap bir kelime kalıbıdır, havuz lemmadır).

## §2 Aile ve payda (md. 58b, 71b, 71m)

- **Aile:** **Aile 4** (md. 72p) — Aile 2 dışı. Set EK_merkez, aday 1043.
- **Payda: 3 test** (hitap × ölçü 1, 2, 3). Bonferroni eşiği **0,05/3 = 1/60**. Aileler arası düzeltme yok; raporda aile sayısı ve toplam test
  sayısı yazılır (md. 58b). Betimleme hücreleri (lafız, Rab, aktörler, evren, negatif kontrol, bütün kollar) paydaya girmez.
- **Çözünürlük (md. 72l: yalnız r = 0 kabul):** sıra testinde en küçük p = 1/(K+1). r = 1'in m testli ailede geçmesi için 2/(K+1) ≤ 0,05/m → K ≥ 40m − 1
  (m = 3 → 119); r = 0'ın geçmesi için K ≥ 20m − 1 (m = 3 → **59**). **Hitap K = 59 (md. 72s tanımı, ham)** → en küçük p = 1/60 = eşik; kesirli sınamada
  60·(0 + 1) ≤ 59 + 1 doğru → **yalnız r = 0 geçer ve tam sınırda geçer**. Payı sıfırdır: tek bir tanımsız (NaN) havuz T'si testi "koşulamadı"ya düşürür
  (denetim 2 N1; §7, §7.1).
- **Yön zorunlu tek yönlü:** iki yönlü p = 2·min(...) ile en küçük p = 2/60 > 1/60 → iki yönlü test hiçbir sonuçta eşiği geçemez. Her ölçünün
  yönü önceden yazılır (§5; md. 72e, 72f).

## §3 Veri, birim, evren

- **Morfoloji:** `veri/morph.txt` ham (H1 kontrol sürekliliği; `morph_duzeltme.json` ana kolda uygulanmaz, kol 5 betimleme — md. 72k). Lemma = bölütün `LEM:` alanı, NFC,
  tam dizge eşitliği; anahtarlar çapa konumundan (`capa(1,1,2)` lafız, `capa(1,2,3)` Rab, `capa(3,26,2)` Allâhümme), elle yazılmaz.
- **Sözcük sınıfı (bölüt çoğunluğu):** PN etiketi → PN; `P` ya da PRON, DEM, REL, T, LOC, COND, INTG, NV, ADDR → işlev; `V` → fiil; öteki → isim.
  (`h1_kontrol.py` DISLA_ETIKET kümesi; KART matematikci-1.)
- **Birim:** kelime (s:a:w). Bir kelimede lemmanın birden çok bölütü tek sayılır. **Ayet-varlık v** = lemmanın en az bir kez geçtiği ayet sayısı.
- **Ayet evreni (md. 72a):** **ham 6236 ana**; tekil 6133 (`nakarat_katmani.json` nakarat3 `rol_ilk == 'tekrar'` 103 ayet çıkar) **kol 1, betimleme** (md. 72i).
  Üç ölçü, havuz kovaryatları ve null'lar aynı evrende hesaplanır. Havuz listesi **ham evrende** kurulur ve bütün kollarda SABİTTİR (kol 1 dahil: lemma listesi
  aynı, yalnız ölçüm evreni değişir; md. 27(14c)). `k3_havuz_taslak.json` tekil evrenin listelerini yalnız bilgi için taşır; donan ham listedir.
- **Mushaf sırası:** evren ayetleri (sûre, ayet) artan sırada; ölçü 3'ün aralıkları bu dizide sayılır (tekil evrende çıkarılan ayetler diziden düşer,
  komşuluk sıkışır).

## §4 Merkez tanımları

### 4.1 Lafız
Morph LEM = lafız (`capa(1,1,2)`; PN). Allâhümme (اللَّهُمَّ, ayrı lemma, 5 kelime) lafız DEĞİLDİR (ELENENLER `allahumme`). Kelime kümesi:
LEM lafız taşıyan bütün kelimeler. Ayet göstergesi A = bu kelimelerden en az biri var. Havuz tabakası **isim** (md. 71n; gerekçe: PN tabakasında
anlamlı bantla K = 20'ye ulaşılamıyor — PN v ≥ 20 olan 16, en yaygını v 131).

### 4.2 Rab (md. 64: `tablolar/rab_gonderge.json` AYNEN)
**Ana tanım:** tablonun bütün anahtarları = LEM رَبّ taşıyan 975 kelime (betikte assert: tablo anahtarları = morph LEM رَبّ kelimeleri).
Tablo değiştirilmez (md. 64 (c)); 12:23:17 ve 12:42:13 'tartismali' kalır. Kullanıcının md. 63 okuması ("bunlar efendi") yalnız token karşılığına
uygulanmıştır; bu ön-kayıtta gönderge kolu olarak yalnız betimlemede görünür (md. 72j):
- R-k1: Allah dışı gönderge çıkarılır — tablonun kendi duyarlılık notu: `gonderge2` öncelikli (md. 55o ek: 6:76–78 'iddia'), 'allah' ve 'tartismali'
  dışındakiler (sahte_rab 4, efendi 3, iddia 1 + gonderge2 iddia 3 = 11 kelime) çıkar;
- R-k2: R-k1 + 'tartismali' 2 kelime de çıkar (iki yönlü duyarlılığın öteki ucu).
Havuz yalnız ana tanımla kurulur; kollar aynı havuzu kullanır.

### 4.3 Hitap (nidâ kalıbı) — md. 72s (md. 72b'yi değiştirir)
Tek mekanik tanım `betikler/k3_hitap.py` (`hitap_kumeleri`; `hitap_kelimeleri()` = ANA, `hitap_kol7()` = kol 7); donmuş liste `tablolar/k3_hitap_kelimeleri.json`
(`kelimeler` = ANA; `kol7_kelimeler`; ayrıca `O`, `M1`, `M2`, `M2_disi`). `k3_havuz.py` iki listeyi okur ve modülün çıktısıyla birebir olduğunu denetler (tutmazsa durur).
- **O — okuyucu kuralı:** VOC bölütlü kelime; o kelimede أَيّ varsa sonraki kelime (münâdâ); VOC + بُنَىّ ve sonraki kelimenin gövde lemması آدَم ise o da.
  Allâhümme'nin 5 kelimesi (VOC soneki) içeride. `sunum/okuyucu/uret.py` `hitap_kelimeleri` ile ham morph'ta **birebir aynı** (515 / 515; fark 0).
- **M1 — yâ'sız أَيُّهَا:** VOC'suz kelime; N bölütü LEM أَيّ + ACC; ATT|SUFF (ه) bölütü; ardındaki münâdâ da (T16). 10 ayet (4:133, 12:46, 12:70, 15:57, 24:31,
  36:59, 39:64, 51:31, 55:31, 56:51), 20 kelime.
- **ANA = O + M1: 535 kelime / 373 ayet** (tekil evrende 372 ayet). Hitap–Rab ortak kelime **2** (يَٰرَبِّ türü).
- **M2 — harfsiz Rab nidâsı (kol 7, betimleme; md. 72s):** VOC'suz kelime; N bölütü LEM رَبّ + ACC; PRON|SUFF 1P ya da 1S. Aday 105; dışarıda yâ'lı رَبِّى 6 (5:72,
  5:117, 6:15, 19:47, 19:48, 72:20; mekanik) ve i'râb 2 (25:21, 35:34; sabit liste, T17). M2 = **97 kelime / 89 ayet**; kör denetimde 97/97 nidâ.
  Kol 7 hitabı = ANA + M2 = 632 kelime / 459 ayet (md. 72b tanımı); bu kolda hitap–Rab ortak kelime 99.
  Ana tanımdan çıkarılma nedeni ölçüsel değil yapısaldır: M2 dahil tanımla md. 71l havuzu K = 59'a ulaşamadı (en çok 46; sürüm 2 §6.1 tanısı).
- **El kalıntısı** (12:29, 12:101, 3:26 مَٰلِكَ, 39:46 فَاطِرَ, 44:18, **12:46 يُوسُفُ** — يُوسُفُ أَيُّهَا ٱلصِّدِّيقُ'de harfsiz münâdâ, PN / aktör; denetim 2 notu) ana tanıma
  ve kol 7'ye girmez; yalnız betimleme notu (md. 72b, 72s). Kör örneklem kesinliği ölçtü; geri çağırma ölçülmedi.

### 4.4 Aktörler (md. 71o)
`tablolar/aktor_tablosu.json` 61 anahtarından evrende v ≥ 20 olan 16 lemma. Yalnız betimleme; kendi havuzları kurulmaz (§9.3).

### 4.5 Havuz dışı lemmalar ve merkez–havuz örtüşmesi (md. 72g)
Her merkezde: lafız, Allâhümme, Rab, 72 esmâ lemması, 61 aktör, PN ve işlev sınıfı. **Hitap havuzunda ayrıca kalıbın kurucu lemmaları أَيّ ve بُنَىّ**
(آدَم zaten aktör). Kalan örtüşmede (havuz lemmasının bazı kelimeleri hitap kelimesi) **ölçümde** hitap kelime konumları havuz lemmasının göstergesinden
düşülür (ayet lemmayı başka bir kelimesiyle hâlâ taşıyorsa gösterge 1 kalır; ölçü 2'deki işlemin simetriği); **havuz üyeliği özgün kovaryatlarla** (v, DP)
kurulur (denetim 1 not 1). Örtüşme tablosu (lemma, ortak kelime, ortak ayet, v, düşülmüş v) `k3_havuz_taslak.json` `hitap_havuz_ortusme`'ye yazılır.
Sürüm 3 (ham ana havuz, K 59): örtüşen 8 lemma — lemma: ortak kelime / ortak ayet / v / düşülmüş v — قَوْم 49 / 75 / 347 / 310 · ناس 21 / 33 / 225 / 204 ·
ذُو 7 / 13 / 147 / 140 · رَسُول 3 / 32 / 292 / 289 · سَماء 1 / 14 / 297 / 296 · كافِر 1 / 21 / 152 / 151 · نار 1 / 8 / 138 / 137 · نَفْس 1 / 19 / 268 / 267.

## §5 Üç ölçünün işlemsel tanımı

Ortak: her gösterge (merkez ya da lemma X) için evren üzerinde bool ayet vektörü y (merkezin / lemmanın en az bir kelimesi var) ve kelime düzeyi
merkez kümesi. Her ölçünün **ana istatistiği T** büyüdükçe "daha merkez benzeri" (ölçünün yönü) okunur. Her T, göstergenin kendi null'una göre
standartlaştırılır (P çekim; §11); sıra testi T'ler arasındadır (§7).

### 5.1 Ölçü 1 — sûre düzeyi fazla-yayılım (H1 istatistiği)
- V = Σ_s n_s (p_s − p̄)² / Σ_s n_s; p_s = y'nin sûre s'deki payı, n_s sûrenin evrendeki ayet sayısı, p̄ = Σy / N (esma_h14 `_h1_stat` aynen).
- Null: **15 tabaka** (mora bandı 5 × sûre içi konum üçlüğü 3; esma_h14 `TABAKA15`) içinde ayet permütasyonu (`tabakali_perm`/`uygula` aynen);
  μ₀, sd₀ (ddof = 0) P çekimden.
- **Ana T1 = c² = (V − μ₀) / p̄²** (md. 72c; sûreler arası oran türdeşsizliğinin kare değişim katsayısı). c² rastgele seyreltmede (thinning) kuramsal olarak
  değişmez; ama yapay kalibrasyonda yalnız v'de eşleşmiş havuzla üst uçta liberaldi (eşikte 0,062). Nominal düzeyi **c² + DP eşleşmesi birlikte** sağlıyor
  (0,011; §12) — gerekçe yalnız c² değil, ikisinin birleşimidir (denetim 1 not 3).
  Betimleme: ρ̂ = (V − μ₀)/(p̄(1 − p̄)) (H1 kontrol ölçüsü) ve z = (V − μ₀)/sd₀.
- Yön: **üst** (merkez, eşleşik lemmalardan daha çok sûre-yığılması).
- Gerekçe (KART matematikci-1 §1): sabit c²'de ρ̂ ≈ c² p̄/(1 − p̄) → ρ̂ sıklıkla mekanik büyür; havuz merkezden 2,5 kat seyrek (hitap medyan v oranı 0,41)
  olduğundan ρ̂ sırası sıklığı ölçer. Yapay kalibrasyon bunu doğruladı (§12).

### 5.2 Ölçü 2 — derece-düzeltilmiş birlikte-geçiş merkezliliği
- Komşu evreni: içerik lemmaları (isim, fiil, PN; işlev hariç).
- **Tanım (md. 72d):** taslak tanım; konfigürasyon modeli seçilmedi.
- Ayet × lemma varlık matrisi C'; **merkezin kendi kelimeleri çıkarılır** (lemma merkezde kendi sütunu; hitapta hitap kelimelerinin lemmaları
  yalnız o kelime konumlarında; Rab'da LEM رَبّ kelimeleri).
- D = merkezin ayetlerinde (y = 1) geçen farklı komşu lemma sayısı (derece; ayet içi birlikte-geçiş ağında merkezin komşu sayısı).
- Null: y'nin **hücre içi permütasyonu**, hücre = sûre × uzunluk üçlüğü; uzunluk = ayetin merkez kelimeleri çıkarılmış içerik token sayısı;
  üçlük kesimleri evrenin bütün ayetlerinin içerik token sayısının 1/3 ve 2/3 nicelikleri (merkezden bağımsız, bir kez). Null, merkezin sûre
  dağılımını ve ayet uzunluğu profilini korur → ölçü 2, ölçü 1'den ve uzunluk etkisinden ayrışık.
- **Ana T2 = log(D / ort D_null)**; betimleme z2. Yön **üst** (md. 72e).

### 5.3 Ölçü 3 — aralık kümelenmesi
- y = 1 ayetlerinin evren dizisindeki konumları; **yalnız aynı sûre içindeki** ardışık çiftlerin aralıkları g (ayet; g ≥ 1); sûre sınırını aşan aralık sayılmaz.
- Ḡ = ortalama log g. Null: **sûre içi permütasyon** (her sûrede gösterge sayısı sabit, konumlar düzgün rastgele; `tabakali_perm` tabaka = sûre).
- **Ana T3 = ort Ḡ_null − Ḡ** (= geometrik ortalama aralığın null'a oranının logu; büyük = daha kümeli). Betimleme z3 ve kriptolog kartındaki
  Weibull β (Altmann 2009; küresel Poisson null) (md. 72f).
- Sûre içi aralık sayısı < 5 ise T3 tanımsız (NaN): havuz lemması o ölçünün K'sından düşer; merkez tanımsızsa hücre "koşulamadı".
- Yön: **üst** (daha kümeli). Sûre sayıları sabit tutulduğu için ölçü 3, ölçü 1'in yerel ölçekteki yinelemesi değildir.

### 5.4 Lafız dışlaması (md. 37, 60a, 72h) — her ölçüde nasıl uygulanır
Ana kolda **hiçbir ölçüde dışlama yok** (lafız merkezi dışlamalı tanımlanamaz; md. 60a dışlamanın sırayı değiştirdiğini gösterdi). Dışlamalı kol
(Rab, hitap, havuz, aktörler; lafız hariç): evren = lafız geçmeyen ayetler (¬A), yeniden numaralanmış dizi. Ölçü 1: p_s, n_s, tabaka ¬A ayetleri
üzerinde (H1 kontrolünden fark: orada A ayetleri sıfır olarak permütasyonda kalıyordu; burada evrenden çıkar); ölçü 2: komşu evreninden lafız
çıkar, hücreler ¬A ayetleriyle; ölçü 3: aralıklar ¬A dizisinde. Havuz ana koldaki listedir (sabit).

## §6 Havuz kuralı (md. 71i, j, l, m, n) — `betikler/k3_havuz.py`

- **Tür şartı hiç gevşemez:** lafız → isim (md. 71n), Rab → isim, hitap → isim + fiil.
- **Evren:** isim + fiil, **ham 6236 ayet evreninde** v ≥ 20 (md. 72a), §4.5 dışlamaları (hitapta kurucu lemmalar dahil, md. 72g).
- **DP:** lemma düzeyi Gries DP = ½ Σ_s |o_s − e_s| (o_s: lemmanın kelimelerinin sûre payı; e_s: evrendeki bütün kelimelerin sûre payı; 114 sûre).
  Merkez DP'si merkezin kelime kümesinden (hitapta hitap kelimeleri). |DP_X − DP_m| ≤ **0,10 sabit tavan** (md. 71l). `kok_profil.json` okunmaz.
- **Tek tanım:** `betikler/k3_havuz_kural.py` `adim_havuz` (k3_havuz.py ve k3_olcum.py yapay kipi ortak kullanır; hedefe ulaşılamazsa None → `k3_havuz.py`
  hedefe ulaşamayan merkez json'a `durum: ULAŞILAMADI` + DP tavanı altındaki en büyük K ile yazılır, liste yazılmaz; `_meta.durum` DURDU olur). Gerçek kip havuzu yalnız donmuş `tablolar/k3_havuz.json`'dan (SHA ile) okur.
- **Genişletme:** adım k = 0, 1, 2, …: t_v = 0,25·1,25^k; v bandı log-simetrik v_m/(1 + t_v) ≤ v_X ≤ v_m·(1 + t_v). **Durma:** K ≥ hedef olan ilk k;
  havuz = o adımda banttaki **bütün** lemmalar (K hedefi aşabilir). Hedef: lafız 20, Rab 20, hitap 59 (md. 71j, m).
- **Sürüm 3 sonuçları** (`tablolar/k3_havuz_taslak.json`, sha256 32dd05bd…; hitap md. 72s; ana evren ham; `_meta.durum` = tamam):

| Evren | Merkez | v_m | Adım k | Çarpan (1+t_v) | v bandı | K | Medyan v oranı | v'si 2 kat içinde | Tavan altında en çok |
|---|---|---|---|---|---|---|---|---|---|
| **ham 6236 (ana)** | lafız | 1821 | 18 | ×14,9 | 123–27092 | 25 | 0,127 | 0 | 31 |
| | Rab | 866 | 14 | ×6,7 | 130–5788 | 23 | 0,271 | 2 | 27 |
| | **hitap** | **373** | **14** | **×6,7** | **56–2493** | **59** | **0,410** | **23 (%39)** | **59** |
| tekil 6133 (kol 1; liste bilgi) | lafız | 1811 | 18 | ×14,9 | 122–26943 | 25 | 0,128 | 0 | 31 |
| | Rab | 822 | 15 | ×8,1 | 102–6662 | 22 | 0,283 | 2 | 22 |
| | hitap | 372 | 14 | ×6,7 | 56–2486 | 59 | 0,409 | 23 (%39) | 59 |

  Hitap havuzu DP tavanı altındaki adayların **tamamıdır** (59 / 59); v bandının üst ucu bağlayıcı değil (en büyük v oranı 3,54 < 6,68). Sürüm 1 havuzundan (O, K 61) farkı: giren رَزَقَ, عَمِلَ, قالَ;
  çıkan أَكَلَ, اتَّقَى, خالِد, سَمِعَ, وَجْه. Kol 1 ve öteki kollar ham listeyi kullanır (T10); tekil satırı yalnız bilgi.

### 6.1 Sürüm 2'deki durma — KAPANDI (md. 72s)
md. 72b tanımıyla (O + M1 + M2) hitap havuzu en çok 46'ya ulaşıyordu; tanı M2'yi gösterdi (O + M1 tam 59). Kullanıcı (b)'yi seçti: ana = O + M1, M2 kol 7.
Tanı tablosu `ciktilar/kesif/matematikci/k3_hitap_havuz_tani.json`'da kalır.

- **Kullanıcının md. 71'de gördüğü sayılarla fark (denetim C1).** md. 71m'deki "kestirim ×5,1, K ≥ 59" ve KART ek tablosundaki R4 sütunu (hitap ×5,1 / K 59;
  lafız ×12,7 / 20; Rab ×6,1 / 20) **"en yakın K"** hesabından geldi: tavan altındaki lemmalar |log v oranı|'na göre sıralanıp ilk K alındı ve "çarpan" o K'ıncı
  lemmanın v oranıydı. Bu taslak md. 71l'nin metnini uygular (adım bandı, durma adımındaki bandın bütün üyeleri): hitap ×5,55 / K 61–63, lafız ×14,9 / 25,
  Rab ×6,7 / 23 (tekil ×8,1 / 22). Kural kararı değişmedi; sayıların kaynağı farklıydı.
- **Test hücresi kalite ölçütü (md. 72m):** havuzun |ΔDP| medyanı ≤ 0,10 ve havuzun ≥ %33'ü v'de merkezin 2 katı içinde; son tanımla üretilen havuzda tutmazsa
  ölçüm yapılmadan kullanıcıya dönülür. Betik `kalite_olcutu_hitap` alanına yazar; tutmazsa `_meta.durum` DURDU olur. **Sürüm 3: TUTTU** — |ΔDP| medyanı 0,054 (ham)
  / 0,051 (tekil) ≤ 0,10; v-2-kat payı 23/59 = 0,39 ≥ 0,33.
- Havuz listesi + betik SHA'sı dondurmada parmak dosyasına girer; donmadan sonra liste değişirse sapma (§14).

## §7 Null ve p tanımı (sıra testi)

- Her hücre (merkez m × ölçü i × kol): p = (r + 1)/(K + 1), r = #{X ∈ havuz_m : T_X ≥ T_m − tol}, tol = 1e-9·max(1, |T_m|) (`h1_kontrol.p_sira` emsali).
  **Eşitlik merkez aleyhine sayılır** (tutucu). K = o ölçüde T'si tanımlı havuz lemması sayısı.
- Karar **kesirli aritmetikle**: p ≤ 1/60 ⇔ 60·(r + 1) ≤ K + 1 (kayan nokta sınırı: K = 59'da 1/60 tam eşik değeridir).
- Null hipotezi (her test için): hitabın T'si ile havuz lemmalarının T'leri değiştirilebilir (merkez, kovaryatları eşleşmiş bir rastgele lemmadan
  farksız). Her T'nin içindeki permütasyon null'u yalnız standartlaştırma içindir; p onlardan alınmaz.
- **K_eff < 59** (tanımsız T'lerle havuz küçülürse): en küçük p > 1/60 → test yapısal olarak geçemez. Hücre **"koşulamadı"** diye raporlanır;
  "desteklenmedi" denmez. **K = 59'da pay sıfırdır** (denetim 2 N1): tek bir NaN yeter. Bu yüzden NaN olasılığı ölçümden önce denetlenir (§7.1).
- **Tanımsız merkez (denetim K1; §5.3):** merkezin T'si sonlu değilse (NaN; ölçü 2'de D = 0 → −∞) sıra tanımsızdır: `sira_p` r = p = None döndürür, eşik geçilmez,
  hitap × kol 0 hücresi **"koşulamadı"**; betimleme hücrelerinde "merkez T tanımsız". (Sürüm 4'te NaN merkez r = 0 sayılıyordu → "desteklendi" çıkabilirdi; düzeltildi,
  `birim_sinama` ile sınanır.)
- **r = 0 kararının MC payı (T21; betimleme, hüküm değiştirmez; koşudan önce sabit):** her gösterge için MC sd: ölçü 1 sd₀ / (√P · p̄²), ölçü 2 sd_D / (√P · μ_D),
  ölçü 3 sd_Ḡ / √P (null dağılımlarının sd'si, ddof 0; P = 2000). Pay = (T_m − T_max) / √(sd_m² + sd_max²); T_max = havuzdaki en büyük sonlu T (hitapta md. 72g
  düşülmüş gösterge), sd_max onun MC sd'si. Betik her hitap / lafız / Rab hücresi için `mc_pay`'i ve gösterge başına V, μ₀, sd₀, p̄, D, Ḡ, `mc_sd` alanlarını kaydeder.
  Okuma: |pay| < 2 ise r = 0 / r ≥ 1 ayrımı MC gürültüsü mertebesindedir — raporda yazılır, hüküm aynen kalır.

### 7.1 Ölçüm öncesi NaN denetimi (denetim 2 N1; T19)
Hangi T tanımsız olabilir? **Ölçü 1:** yalnız gösterge boş ya da dolu ise (betikte ValueError); v ≥ 20 havuzda olanaksız. **Ölçü 2:** D ve ort D_null > 0 (her ayette merkez dışı
içerik lemması var) → tanımlı. **Ölçü 3:** sûre içi ardışık geçiş çifti sayısı < 5 ise NaN (T5). Bu sayı ölçü değeri değil **konum sayımıdır**: Σ_s max(0, c_s − 1),
c_s = göstergenin sûre s'deki ayet sayısı. Null (sûre içi permütasyon) sûre sayılarını koruduğu için çekimlerde de aynıdır. Dolayısıyla ölçü 3'ün NaN'ı **ölçümden önce
tam olarak öngörülebilir**; ölçü 3'ün değeri hesaplanmadan denetlenir.
Uygulama: `betikler/k3_havuz_kural.py` `sure_ici_aralik_sayisi` + `EN_AZ_ARALIK = 5` (ölçü betiği aynı sabiti içe aktarır); `k3_havuz.py` her kol (0 ham, 1 tekil,
2 lafız dışı) × merkez için havuz lemmalarının (hitapta md. 72g düşülmüş gösterge) ve merkezin aralık sayısını `nan_on_denetim`'e yazar; ana kolda hitap K_eff < 59 ya da
hitap merkezi < 5 ise `_meta.durum` DURDU. Gerçek kip (§13.5) aynı denetimi parmak denetiminden sonra, ölçümden önce yineler.
**Sonuç (sürüm 3):** ana kol (ham) hitap havuzunda en az aralık **29** → K_eff = 59; merkez 312 (kol 7: 392). Kol 1 (tekil) en az 29; kol 2 (lafız dışı) en az **6** (eşiğe
yakın, ama ≥ 5; kol 2 betimleme). Lafız ve Rab havuzlarında en az 78 (kol 0 / 1), 16 (kol 2). **Hiçbir kolda NaN beklenmiyor; test "koşulamadı"ya NaN yüzünden düşmez.**
Kalan risk yalnız sayısal hata / betik hatasıdır (betik denetimi).
- Monte Carlo: her T, P çekimlik kendi null'undan; MC hatası raporlanır (yapayda MC sd / lemmalar arası sd ≈ %3–7 (P = 300); P = 2000'de ≈ %1–3).

## §8 Karar kuralı ve hüküm dili (md. 66p örnek alındı)

- Eşik 1/60 (§2). Ana kol (kol 0) p ≤ eşik → **"desteklendi"**; geçmezse **"desteklenmedi"**.
- Hüküm cümleleri (ölçü i için):
  - geçerse: "Hitap, [ölçü i adı]'nda tür, ayet-varlık ve DP bakımından eşleştirilmiş K lemmanın hepsinden yüksek (Kur'an içi; kontrol korpusunda sınanmadı)."
  - geçmezse: "Hitap, [ölçü i adı]'nda eşleşik rastgele lemmalardan ayırt edilemedi." ("Eşdeğer", "merkez değil" denmez.)
- **Kırılgan (md. 72i, 72q):** md. 72i ile **hiçbir kol "kırılgan" etiketini tetiklemez**; bütün kollar (kol 1 tekil evren, kol 5 morfoloji düzeltme dahil) yalnız
  betimleme. md. 28g ("ana analizde geçemeyip bir kolda geçen sonuç da kırılgan") ilke olarak **aynen geçerlidir** (U08'in md. 66u C2 kararı Aile 4'e taşınmadı,
  md. 72q), ama 72i yüzünden bu ön-kayıtta pratik etkisi yoktur; kullanıcı ikisinin de kalmasını seçti (72q (a)). Sonuç: ana kol geçmezse hüküm "desteklenmedi".
- **"Koşulamadı":** K_eff < 59 ise (N1; §7.1'e göre beklenmiyor) ya da hitabın T'si tanımsızsa (K1; §7) hücre "koşulamadı" — ne "desteklendi" ne "desteklenmedi".
- **Lafız, Rab:** hüküm cümlesi YOK. Rapor satırı: "betimleme, eşleşme zayıf (medyan v oranı …); sıra r / K; [ölçü 1:] doğrulayıcı değil".
- **Etki büyüklüğü (her hücre):** Δ = T_m − medyan(T_havuz); standart etki (T_m − ort)/sd(havuz); merkezin havuz içindeki yüzdelik sırası.
  **%95 GA:** Δ için havuz lemmaları üzerinden 2.000 bootstrap (yüzdelik; tohum §11). Raporda etki + GA + p (+ eşik) birlikte; "anlamlı" tek başına kullanılmaz.
- Aile içi bağımlılık: üç ölçü aynı ayet göstergesinden türer; ölçü 2 ve 3'ün null'ları sûre dağılımını sabit tuttuğundan ölçü 1'den kısmen ayrışıktır,
  yine de üç p bağımsız kanıt sayılmaz.

## §9 Betimleme kollarının raporlama biçimi (payda dışı)

1. **Merkez × ölçü tablosu (kol 0):** her merkez (hitap, lafız, Rab) için T_m, havuz medyanı ve çeyrekler arası, r / K, p (lafız/Rab "betimleme"), Δ ve GA,
   havuz kalite satırı (medyan v oranı, 2 kat içinde sayısı, |ΔDP| medyanı).
2. **Evren görünümü (K-3'ün okuyucu katmanı):** evrendeki bütün isim + fiil (v ≥ 20) lemmaların T dağılımı; merkezlerin ve aktörlerin bu dağılımdaki yüzdelik
   sırası. p yok (md. 72n).
3. **Aktörler (16):** T değerleri ve evren yüzdeliği; kendi havuzları yok, p yok.
4. **Negatif kontrol (kriptolog K-3 (3)):** v ≥ 20 işlev lemmalarının T değerleri (ölçü sözcüğün anlamını mı ölçüyor sorusu); p yok (md. 72n).
5. **Regresyon kolu (H1-k2'nin özgün önerisi; H1 kontrol kol 5 emsali):** evrende T ~ log v + log(n/v) + sınıf (isim/fiil), ağırlıksız EKK;
   merkezin artığının birini-dışarıda-bırak artıkları içindeki sırası; p_reg betimleme (md. 72o). Lafız ve Rab dışdeğerlemedir (destek yok) → raporda yazılır.
6. **Kollar (numaralı; tohumda `kol`; md. 27(14c) tek etkenli, çaprazlanmaz; havuz bütün kollarda ana listedir):**

| Kol | Değişen tek etken | Statü |
|---|---|---|
| 0 | — (ana: ham evren, ham morph) | hitap: test; öteki merkezler betimleme |
| 1 | tekil 6133 evreni (md. 72a) | betimleme (md. 72i) |
| 2 | lafız dışlaması (§5.4; lafız merkezi bu kolda yok) | betimleme (md. 72h) |
| 3 | Rab R-k1 (yalnız Rab merkezi) | betimleme (md. 72j) |
| 4 | Rab R-k2 (yalnız Rab merkezi) | betimleme (md. 72j) |
| 5 | morfoloji düzeltme katmanı | betimleme (md. 72k, 72i) |
| 7 | hitap merkezine M2 (harfsiz Rab nidâsı) eklenir: md. 72b tanımı, 632 kelime / 459 ayet (yalnız hitap merkezi) | betimleme (md. 72s) |

   Kol 7'nin havuzu ANA havuzdur (T18): kollar tek etkenlidir (md. 27(14c), T10) — değişen yalnız merkezin tanımı; ayrıca md. 72b tanımıyla md. 71l havuzu kurulamıyor
   (en çok 46 < 59), kurulsa bile o kolda ikinci bir etken (havuz) değişmiş olurdu. Kol 7 p'si betimlemedir; merkez v'si 459'a çıktığı için ana havuz medyan v oranı
   düşer (0,41 → ≈ 0,33) — raporda yazılır. (Kol 6 numarası sürüm 1'de DP şartsız havuza verilmişti, md. 72c ile düştü; karışmasın diye kullanılmadı.)

   Ölçü varyantları (ρ̂, z1, z2, z3, Weibull β) mevcut kolun çekimlerinden türer, numara almaz (U08 66r S2-1 emsali).
7. Kol başına NaN (tanımsız T) sayısı ve K_eff raporlanır.

## §10 Körlük (md. 60a, 71h; kısmen bozuk)

**Etiket: KÖRLÜK KISMEN BOZUK.** Koşudan önce bilinenler:

**10.1 md. 60a notu (ONKAYIT_h1_kontrol §9.4b, AYNEN):**
> **9.4b Koşu sonrası betimleme notu (2026-12-06; KARARLAR md. 60a — kullanıcı: "1 c"). HÜKÜM TAŞIMAZ; aranırken bulundu (koşu sonrası denetimde).**
> Lafız dışlaması (§3 hedef ve kontrol tanımı) ناس lemmasının ayetlerinin ~%56'sını, R'nin ayetlerinin ~%27'sini düşürüyor; lafız
> dışlamasız kolda (kol 4) R 39 gösterge içinde 5. sırada (p_sıra 0,1282). Gösterge tanımı sıralamayı etkiliyor. §5 hükmü değişmez.
> Aynı not, yazılacak lafız (Allah) merkezi ön-kaydının körlük bölümüne de girer (EKIP_MASASI "Denenen yollar" H1-k2).

**10.2 H1 kontrolü ve KESIF'ten bilinenler:** H1 kontrol sonucu (md. 60b: K = 38, p_sıra 0,0513; R ρ̂ 0,0326, z 13,4; R 39 gösterge içinde 2.; tek üstteki
ناس ρ̂ 0,0467). KESIF tablosu: fazla-yayılım beş sınıf göstergesinin beşinde (A oranı 2,94, R 2,62, 'Rab var' 2,10; katkı sûreleri). Sonuç: **Rab × ölçü 1
ve lafız × ölçü 1 hücreleri doğrulayıcı değil.**
**Havuzların büyük kısmının ölçü 1'e yakın akraba değeri depoda yayımlı (denetim K3).** `ciktilar/h1_kontrol.json` 38 lemma için V, μ₀, ρ̂, z taşır
(ρ̂: tekil 6133, lafız dışlamalı, 15 tabaka, isim süzgeci — c² ve bu ön-kaydın evren / gösterge tanımıyla aynı değil ama yakın akraba). Ad kesişimi
(`k3_ortusme.py`; yalnız json anahtarları okundu, değerler okunmadı):

| Evren | lafız | Rab | hitap |
|---|---|---|---|
| ham 6236 (ana; sürüm 3 havuzu) | 24 / 25 | 22 / 23 | **26 / 59** (%44) |
| tekil 6133 (bilgi) | 24 / 25 | 20 / 22 | 26 / 59 |

Ortak adlar (hitap, sürüm 3, ham): آيَة أَمْر إِلٰه بَعْد جَنَّة حَقّ خَيْر دُنْيا ذُو رَحْمَة رَسُول سَبِيل سَماء شَىْء ظالِم عَذاب غَيْر قَبْل قَوْم كافِر كِتاب نار ناس نَفْس يَد يَوْم
(sürüm 1'deki 26 adla aynı; sürüm 1 tekil havuzundaki أَيّ artık kurucu lemma olarak havuz dışı, md. 72g). Lafız (ham): آيَة أَرْض أَمْر إِلٰه بَعْد جَنَّة حَقّ خَيْر رَسُول سَبِيل سَماء شَىْء ظالِم عَذاب غَيْر قَبْل قَوْم كافِر كُلّ كِتاب نار
ناس نَفْس يَوْم. Rab (ham): lafız listesi − إِلٰه ve ظالِم. **ناس üç merkezin de havuzunda** (Rab'da yalnız ham evrende) ve H1 kontrolünde Rab'ın üstündeki tek
kontrol olduğu biliniyor.
→ **Hitap × ölçü 1 hücresi "körlük kısmen bozuk"** etiketi taşır: hücrenin havuz lemmalarının ~%44'ünün (26/59) yakın akraba ölçüdeki sırası, ölçü 1 standardı
seçilirken (md. 72c: c² ↔ ρ̂) depodaydı; not kullanıcıya AÇIK-3 sorusunda gösterildi. Sürüm 3'te kesişim md. 72s havuzuyla yeniden sayıldı
(`k3_ortusme.py`; yine yalnız anahtarlar). Lafız ve Rab satırları değişmedi. Yazar bu değerleri okumadı (bkz. 10.5); seçim yalnız yapay
kalibrasyona dayanır.

**10.3 Kriptolog §3.3:** envanter sırasında VOC bölüt sayısı (366), defter alanlarının doluluk sayıları, `ar_saf` tek-harf sıklıkları, `fs`, `ilt_yon`, `edim`
marjinalleri ve harfsiz token türlerinin sayıları (§3.3 (ii)) görüldü. K-3 ölçülerine dokunan yalnız VOC sayısıdır (hitap büyüklüğü). Lafızdan lafza aralıklar `notlar/ARALIK_OKUMASI.md`'de (adaylar
1023–1036, null'suz) daha önce incelenmiştir → **lafız × ölçü 3 hücresi de körlük kısmen bozuk** (bu taslağın yazarı o belgeyi okumadı).

**10.4 Matematikçi kartlarında ekrana düşenler (KART matematikci-1 §6, ek):** `kok_profil.json` kök DP'si okundu, ekrana أله 0,268 ve سمو düştü (`cv` alanı
OKUNMADI). Merkez kovaryatları (n, v) yazıldı. Eşleşme kalite tabloları (|ΔDP| medyan / %90) yazıldı; merkezlerin lemma DP'si hesaplandı, yazılmadı.
DP ölçü 1'in yakın akrabasıdır: havuz kuralı merkez DP'sini (eşleştirme için) kullanır — tasarım gereği (md. 71i itiraz kaydı).

**10.5 Bu taslağın yazarı (2026-12-07):** KARARLAR md. 53d, 58–71 (U08 koşu sonuçları md. 70 dahil; K-3 ile ilgisiz), ONKAYIT_h1_kontrol, KESIF, kriptolog raporu
§0–§1.3 ve §3, EKIP_MASASI okundu. `k3_havuz.py` koşuldu; ekrana yalnız havuz büyüklükleri, adım sayıları, v bandı, medyan v oranı, 2 kat içinde sayısı,
sınıf dağılımı ve tek bir üyelik sorgusu (ناس hitap havuzunda: evet) düştü. Sürüm 2'de: `k3_ortusme.py` yeniden koştu (h1_kontrol.json'dan yine yalnız anahtarlar); `k3_hitap_havuz_tani.py` yalnız kovaryat (v, |ΔDP| eşikleri, K); merkez DP'si
yazılmadı / basılmadı. Sürüm 1'de (2026-12-07): `ciktilar/h1_kontrol.json`'dan
yalnız `ana.lemmalar` anahtarları okundu (değerler okunmadan nesne silindi); havuzlarla ad kesişimi ve merkez–havuz kelime / ayet örtüşmesi (kovaryat) sayıldı. Merkez DP'leri ekrana / dosyaya yazılmadı. Gerçek veride hiçbir K-3 ölçüsü,
H1 istatistiği, `kok_profil.json` alanı okunmadı / hesaplanmadı. `k3_olcum.py` yalnız sentetik derlemde koştu (Kur'an verisi okumaz).
**Sürüm 3:** yalnız kovaryat / konum sayımı ekrana düştü — sûre içi aralık sayıları (§7.1), hitap havuzuna giren / çıkan lemma adları, örtüşme tablosu (§4.5), ad kesişimi
(yalnız anahtarlar). **Sürüm 4:** gerçek veri yükleyici yazıldı; gerçek yapıda yalnız şu denetimler koştu: merkez kelime sayıları ve Cc ≤ C eşitliği (lafız 2699, Rab 975,
R-k1 964, R-k2 962, hitap 535, kol 7 632 kelime — bilinen kovaryatlar), NaN ön-denetimi işlevinin havuz betiğiyle aynı sonucu verdiği (K_eff 59, en az 29; konum sayımı).
İskelet denemesinde (§13.3) bütün ölçüler karıştırılmış göstergelerden hesaplandı; hiçbir gerçek gösterge ölçü işlevine girmedi (§13.3a). Gerçek veride K-3 ölçüsü yok.

## §11 Tohumlar, P, ortam

- Ölçüm tohumu: `numpy.random.default_rng([20261207, 71, ölçü, kol + 1, j + 1])`; ölçü ∈ {1, 2, 3}; kol §9.6 tablosu; j: 0 lafız, 1 Rab, 2 hitap, 10 + i evren
  lemması (i = evren listesinde NFC `sorted()` sırası; havuz lemmaları evren indeksini taşır → her lemmanın T'si kol başına bir kez), 1000 + i aktör, 2000 + i işlev
  lemması. +1 kaydırmaları numpy `SeedSequence`'in sondaki sıfırları yok saymasına karşı (numpy 2.5.3'te `[5,1,0]` ≡ `[5,1]`; denetim C16 doğruladı). Gerçek kip
  `TohumKaydi` (U08 emsali) ile tohum tekilliğini assert eder (sürüm 1 betiğinde henüz yok; §13.3).
- Bootstrap GA: `default_rng([20261207, 71, 9000 + ölçü, kol + 1, j + 1])`.
- **P = 2000** çekim / gösterge / ölçü / kol. `PYTHONHASHSEED=0`. Sürümler: Python 3.13.18, numpy 2.5.3, scipy 1.18.1 (gerçek kipte parmak dosyasıyla denetlenir).
- **sd ddof = 0** (null sd ve bootstrap): U08 md. 67d emsali (tam çekim kümesinin sd'si; tahmin değil, betimleme). H1 kontrolü ddof = 1 kullanmıştı; P = 2000'de fark
  oransal 1/(2P) = %0,025. Sonuç: z1 H1 kontrolünün z'siyle (13,4) birebir karşılaştırılmaz — raporda yazılır. Ana istatistikler (T1–T3) sd kullanmaz.
- Yapay kip tohumları: derlem `[20261207, 71, 900, d]`, etki `[.., 950, d]`, ölçüler `[.., ölçü, 0, j]` (j = 1000·d + lemma; derlem 0 / lemma 0'da sondaki sıfırlar
  yok sayılır, çakışma yok), eşli bootstrap `[.., 960]`.

## §12 Yapay kalibrasyon (`ciktilar/k3/yapay_kalibrasyon.json`; sürüm 4 betiğiyle yeniden üretildi, sürüm 1 ile birebir)

**Sürüm 5 — son betikle yeniden üretim (denetim C4):** `k3_olcum.py --yapay` sürüm 5 betiğiyle yeniden koşuldu. Sürüm 4 çıktısıyla karşılaştırma: `derlem` (bütün
derlem özetleri, MC, güç), eşli DP / DP'siz karşılaştırma ve birleşik güç **birebir aynı**; farklı olan yalnız ölçü 3'ü tanımsız 332 merkezin p / eşik alanları (artık
None, "koşulamadı") ve bunlardan türeyen iki satır (`tum/T3`, `tum/z3`) — beklenen fark, denetim K1'in düzeltmesi (okuma 3). Sürüm 4 çıktısı sürüm 1 ile `_meta` dışında
birebirdi; ölçü işlevleri değişmedi. `birim_sinama` (K1; 7 vaka) ve `parmak_sinama` (15 vaka) beklenenle uyumlu.


Yalnız sentetik derlem (Kur'an verisi okunmadı): **12 derlem** × ~6.200 ayet, 114 "sûre", 3.000 lemma; lemma oranı = Zipf taban × sûre çarpanı Gamma(a_l) ×
blok çarpanı Gamma(b_l) (ortalama blok 6 ayet); a_l, b_l sıklıktan **bağımsız** → null altında merkez ile havuz değiştirilebilir. Her derlemde v ≥ 20 olan her lemma
(387–449; toplam 4.975) bir kez merkez sayıldı; havuz §6 kuralıyla (ortak modül; hedef 59, DP tavanı 0,10) kuruldu; **252 merkezde havuz kurulamadı** (DP tavanı altında
K = 59'a ulaşılamadı; derlem başına 17–33) → kalibrasyon 4.723 merkezle (seçilim: havuzu kurulabilen merkezler). P = 300. Her merkez için v, k, çarpan, medyan v oranı,
v-2-kat payı, iki havuzdaki p'ler json'da (`merkezler`). Gruplar: "üst uç" = havuz medyan v oranı ≤ 0,6 (n = 274; gerçek hitap 0,41, lafız 0,13, Rab 0,27);
"hitap benzeri" = medyan v oranı 0,3–0,5 ve çarpan ≥ ×4 (n = 46). GA Wilson %95. Sentetik en yüksek v ≈ 700: lafız / Rab'ın aşırı ucu **sınanmadı**.
Merkez–havuz kelime örtüşmesi (md. 72g) ve kalıp merkez modellenmedi.

**Null altında ret oranı** (nominal 0,05 ve eşik 1/60 = 0,0167):

| Grup | n | T1 = c² | ρ̂ | T2 | T3 |
|---|---|---|---|---|---|
| bütün, α 0,05 | 4723 (T3: 4391) | 0,035 [0,030–0,040] | 0,045 | 0,040 | 0,039 [0,034–0,045] (sürüm 4: ~~0,107~~) |
| bütün, eşik | 4723 (T3: 4391) | 0,009 [0,007–0,013] | 0,013 | 0,011 | 0,011 [0,009–0,015] (sürüm 4: ~~0,067~~) |
| üst uç, α 0,05 | 274 | 0,058 [0,036–0,093] | **0,277** [0,228–0,333] | 0,004 | 0,018 |
| üst uç, eşik | 274 | 0,011 [0,004–0,032] | **0,088** [0,060–0,127] | 0,000 [0–0,014] | 0,000 [0–0,014] |
| hitap benzeri, α 0,05 / eşik | 46 | 0,000 / 0,000 [0–0,077] | 0,152 / 0,043 | 0 / 0 | 0,065 / 0 |

**Eşli karşılaştırma — ölçü 1, aynı merkezler, DP'li havuz (md. 71l) ↔ DP şartsız havuz (sürüm 1 AÇIK-3 (b), md. 72c ile seçilmedi); "aranırken bulundu" (yapay kalibrasyonda):**

| Grup | n | düzey | ret DP'li | ret DP'siz | yalnız DP'li ret / yalnız DP'siz ret | McNemar kesin p | fark [%95 GA, derlem-küme bootstrap] |
|---|---|---|---|---|---|---|---|
| bütün | 4723 | 0,05 | 0,035 | 0,042 | 34 / 69 | 0,0007 | −0,007 [−0,011; −0,004] |
| bütün | 4723 | eşik | 0,009 | 0,012 | 12 / 26 | 0,034 | −0,003 [−0,005; −0,001] |
| üst uç | 274 | 0,05 | 0,058 | **0,168** | 0 / 30 | < 0,0001 | −0,110 [−0,136; −0,086] |
| üst uç | 274 | eşik | 0,011 | **0,062** | 0 / 14 | 0,0001 | −0,051 [−0,067; −0,036] |
| hitap benzeri | 46 | ikisi | 0 | 0 | 0 / 0 | 1 | 0 |

Okuma:
1. **Sürüm 0'daki "DP eşleşmesi ölçü 1'i liberal yapıyor" okuması YANLIŞTI ve geri alındı** (denetim K2): 3 derlemlik, farklı merkez kümeli karşılaştırmaydı (n 76 ↔ 46).
   Eşli ve 12 derlemlik tasarımda yön tersine döndü: **DP şartını kaldırmak ölçü 1'i liberal yapar** (üst uçta eşikte 0,062 ↔ DP'li 0,011; ayrışan 14 merkezin
   14'ü DP'siz havuzda reddediyor). DP eşleşmesiyle üst uç ret oranı nominal düzeyde (0,011 [0,004–0,032] ↔ 0,0167). Mekanizma kestirimi: DP'siz havuz yalnız v'de
   eşleşir; seyrek havuz lemmalarının T1'i daha gürültülü ve sentetik modelde ayet-varlık doymasıyla üst uç merkezle tutarlı biçimde farklı; DP bu farkın bir kısmını
   eşler. md. 71i'deki "aşırı eşleştirme" itirazım bu modelde desteklenmedi.
2. **ρ̂ (H1 kontrol ölçüsü) üst uç merkezde sıklığı ölçer:** eşikte 0,088 (nominalin ~5 katı). c² (T1) nominal düzeyde → md. 72c.
3. T2 ve T3 üst uç merkezde **tutucu** (eşikte 0): birinci tür hata şişmez, güç kaybedilir. **Düzeltme (sürüm 5, denetim K1):** sürüm 1–4'te raporlanan "T3 bütün
   merkezlerde liberal (0,107 / eşikte 0,067)" bulgusu **betik hatasıydı**: ölçü 3'ü tanımsız (< 5 sûre içi aralık) 332 sentetik merkez `sira_p`'de r = 0 sayılıp
   "reddedildi" diye işleniyordu. Bu merkezler "koşulamadı" olarak orandan çıkınca T3 bütün merkezlerde nominal: α 0,05'te 0,039, eşikte 0,011 (n 4391). md. 72f'deki
   "yapayda ölçü 3 bütün merkezlerde hafif liberal (0,067)" notu bu hatadan geliyordu. Üst uç, hitap benzeri, eşli ve güç satırları değişmedi (oralarda tanımsız merkez yok).
   Lafız ve Rab için "yön tutucudur" cümlesi aşırı uçta (v oranı 0,13 / 0,27) sınanmadı.
4. MC hatası (P = 300; ilk 3 derlem): MC sd / lemmalar arası sd = T1 0,03–0,05 · T2 0,04–0,07 · T3 0,04–0,06. P = 2000'de ≈ 1/2,6'sı.
5. Parmak sınaması (§13.5): beklenenle uyumlu.

**Güç** (ilk 3 derlemin üst uç merkezleri, v sabit tutularak etki gömüldü, eşik 1/60, n = 63–71):

| Gömülen etki (taşınan geçiş payı f) | T1 | T2 | T3 |
|---|---|---|---|
| ölçü 1: geçişler en yüksek oranlı 10 sûreye; f = 0,10 / 0,25 / 0,50 | 0,11 / **0,52** / **0,87** | 0 / 0 / 0 | 0 / 0 / 0 |
| ölçü 2: aynı hücrede en çok yeni komşu getiren ayete; f = 0,10 / 0,25 / 0,50 | 0,03 / 0,01 / 0,03 | 0,20 / **0,82** / **0,96** | 0 / 0 / 0 |
| ölçü 3: aynı sûrede başka geçişin hemen ardına; f = 0,10 / 0,25 / 0,50 | 0,03 / 0,03 / 0,03 | 0 / 0 / 0 | 0 / 0,16 / **0,72** |

Ölçüler birbirine sızmıyor (köşegen dışı ≤ 0,03). Etkiler yapaydır; gerçek metinde hangi büyüklüğün beklendiğini göstermez.

## §13 Parmak izi, dondurma, koşu düzeni (md. 67b, 68 usulü)

1. T16–T19 toplu onayı — **yapıldı** (md. 72t).
2. `k3_hitap.py` ve `k3_havuz.py` son tanımlarla koşuldu (sürüm 3); kalite ölçütü ve NaN ön-denetimi geçti. Dondurmada `k3_havuz_taslak.json` → `tablolar/k3_havuz.json`
   (`cp` + `cmp`; içerik aynı, yalnız ad). Gerçek kip yalnız `tablolar/k3_havuz.json`'u okur (yoksa durur); iskelet denemesi ad değişmeden önce taslağı okudu.
3. **Gerçek veri yükleyici ve ölçüm akışı — yazıldı (sürüm 4).** `k3_olcum.py`: `veri_kur()` (morph ham / düzeltmeli, 6236 ayet, TABAKA15 — mora bantları esma_h14
   denetim sayılarıyla doğrulanır —, içerik lemması ayet × lemma sayım matrisi, merkez kelime matrisleri, havuz / evren / aktör listeleri donmuş havuz json'undan,
   işlev listesi, md. 72g düşülmüş göstergeler, tekil evren), `akis()` (kollar 0, 1, 2, 5, 3, 4, 7; §9.6), `degerlendir()` (sıra p'leri, hüküm yalnız hitap × kol 0,
   etki + bootstrap GA, evren görünümü, regresyon kolu), `gercek_kos()` (NaN ön-denetimi → ölçüm → `k3_ara.json` / `k3_sonuc.json`), `TohumKaydi` (tekillik).
   Aynı akış iskelet denemesinde koştu (aşağıda 3a). Planlanıp yapılmayan: üst uç alt kümede P = 2000 kalibrasyon (yapayda MC sd / lemmalar arası sd P = 300'de
   %3–7, P = 2000'de ≈ %1–3; denetçi gerekli görürse); r = 0 kararının MC payı (T_m − max T_havuz) koşu raporunda `k3_sonuc.json`'daki T'lerden hesaplanır
   (betimleme, hüküm değiştirmez). `havuz_R4` ile donmuş listenin eşitliği: iki betik de tek `adim_havuz` işlevini kullanır (k3_havuz_kural.py).

### 13.3a Karıştırılmış gerçek iskelet denemesi (`--yapay --iskelet` → `ciktilar/k3/iskelet_denemesi.json`)
**Usul (U08 "önce yapay, sonra gerçek" emsali; h1_kontrol §8.3):** gerçek veri `veri_kur()` ile yüklenir; **ölçümden önce** `karistir()` her içerik lemması sütununu,
her merkez grubunu (lafız; Rab + R-k1 + R-k2; hitap + kol 7 — merkez kelime matrisi sayım vektörüyle birlikte), her işlev göstergesini **ayrı** bir rastgele ayet
permütasyonuyla karıştırır (tohum `[20261207, 71, 800, 1]`); lemma X'in md. 72g düşülmüş göstergesi X'in sütun permütasyonunu paylaşır. Ayet yapısı (sûre, tabaka,
tekil / ¬A evrenleri) gerçektir; lemma–sûre, lemma–lemma, merkez–bağlam ve yerel sıra ilişkileri kırılır. Sonra gerçek koşunun `akis()` ve `degerlendir()` işlevleri
aynen koşar (P = 200). Bu kipte gerçek göstergeler karıştırmadan sonra bellekten silinir; `akis()` karıştırılmamış veriyi reddeder (`_karistirildi` denetimi).
**Körlük kanıtı:** (i) karıştırma her merkezde göstergeyi ve sûre sayım vektörünü değiştirdi (eşitlik olursa betik durur); (ii) karıştırılmış merkez göstergesinin gerçekle
ortak ayet sayısı rastgele beklentiyle aynı: lafız 524 ↔ 531,8 · Rab 120 ↔ 120,3 · R-k1 118 ↔ 118,1 · R-k2 117 ↔ 117,5 · hitap 21 ↔ 22,3 · kol 7 29 ↔ 33,8 — gerçek konuma
dair bilgi kalmadı; ölçü 1 sûre sayımlarından, ölçü 2 bağlamdan, ölçü 3 sûre içi sıradan türediği için üçü de karıştırılmış veriyi ölçtü; (iii) dosyaya ve ekrana lemma
adı ya da lemma başına değer yazılmadı; yalnız boru hattı özeti (kol başına ölçülen lemma sayısı, NaN sayısı, hitap K'sı, tohum sayısı, karıştırılmış verinin p dağılımı).
**Sonuç (karıştırılmış veri; gerçek değer DEĞİL):** kol 0'da 456 lemma (381 evren + 16 aktör + 59 işlev) + 3 merkez + 8 düşülmüş; kollar 1, 2, 5'te 61 lemma (birleşik
havuz) + merkezler + 8 düşülmüş; kollar 3, 4, 7 yalnız merkez; 42 hücre; tohum 2055, tekil. Hitap K = 59 (üç ölçüde). Karıştırılmış veride üç hitap hücresi
"desteklenmedi"; 42 hücrenin p ortalaması 0,47, p ≤ 0,05 olan 0 — karıştırılmış merkez rastgele bir lemma gibi davranıyor (beklenen). Ölçü 3'te 91 NaN: karıştırma yerel
kümelenmeyi yok edip seyrek evren lemmalarını sûrelere dağıttığı için (yalnız evren görünümünde; hitap havuzunda 0).
**Sınırlama (denetim C7; bilerek bırakıldı):** merkez ve havuz lemmaları ayrı permütasyonlarla karıştırıldığı için iskelette hitap–havuz kelime örtüşmesi rastgele düzeye
iner; md. 72g düşmesi iskelette yalnız kod yolu olarak sınandı, gerçekçi örtüşme düzeyiyle sınanmadı. Gerçekçi örtüşmeyi korumak merkez ile havuz lemmasını aynı
permütasyonla karıştırmayı gerektirir; bu, merkez–bağlam ilişkisini (ölçü 2) koruyup gerçek değere yaklaştıracağından yapılmadı.
**Sürüm 5 yeniden üretimi:** betik (K1, C1–C3, C5) değiştikten sonra iskelet yeniden koştu; sürüm 4 özetinin bütün ortak alanları ve karıştırma denetimi **birebir aynı**
(yeni alanlar: `birim_sinama_uyumlu` = doğru, karıştırılmış hitap MC payları). Karıştırılmış veride hitabın MC payları −49 / −8 / −19: karıştırılmış hitap havuzun
en büyüğünün çok altında (beklenen).
**Denemenin bulduğu iki betik hatası (düzeltildi; gerçek veri değeri görülmeden):** (1) merkez kelime matrisi ayet başına tekilleştiriliyordu (aynı ayette aynı lemmayı
taşıyan iki merkez kelimesi bir sayılıyordu) → kelime × lemma birimine düzeltildi; gerçek yapıda doğrulandı: her merkezde Cc ≤ C. (2) Ölçü 2'de merkez kelimeleri,
ayette bulunup bulunmadığına bakılmadan çıkarılıyordu; karıştırılmış veride bu, uzunluk hücresini kaydırıp hitap T2'yi yapay olarak yükseltti (ilk denemede karıştırılmış
hitap T2 r = 0) → çıkarılan = min(Cc, C). Gerçek veride min(Cc, C) = Cc olduğundan gerçek koşunun tanımı değişmez (yalnız iskelette tutarlılık).
4. **Dondurma (Seviye 3) — paket TASLAĞI (parmak dosyası ÜRETİLMEDİ).** Adımlar (U08 md. 68 emsali; her adım tek Python betiğinde ya da `set -e` ile):
   (a) betik denetimi GEÇER ve kullanıcının Seviye 3 dondurma kararı (KARARLAR'a kullanıcının sözüyle); (b) `cp tablolar/k3_havuz_taslak.json tablolar/k3_havuz.json` +
   `cmp`; (c) aday 1043 kaydı `bulgular/aday_bulgular.json`'a (set EK_merkez, Aile 4; md. 72p) — parmak dosyasına bu ekleme SONRASI SHA girer; (d) §16.1'e dondurma satırı
   (bu metnin son değişikliği); (e) `tablolar/k3_parmak.json` aşağıdaki biçimde üretilir (kendini listelemez); (f) `python3 -c` ile `parmak_denetle(..., ZORUNLU_PARMAK)`
   kuru denetimi (kapı `devam` işleviyle; gerçek veri okunmaz); (g) parmak dosyasının SHA'sı + ana dosyaların SHA'ları KARARLAR'a; commit + push.
   Biçim (`u08_parmak.json` emsali; değerler dondurmada hesaplanır):
   ```json
   {"aciklama": "K-3 / H1-k2 (Aile 4, aday 1043) donmuş parmak izleri. k3_olcum.py --kos veri okumadan önce denetler; tutmazsa durur. Bu dosya kendini listelemez; SHA'sı KARARLAR'da.",
    "onkayit_surumu": 4, "numpy": "2.5.3", "python": "3.13.18", "scipy": "1.18.1", "PYTHONHASHSEED": "0", "P": 2000,
    "dosyalar": {
     "notlar/ONKAYIT_K3_H1k2.md": "…", "betikler/k3_olcum.py": "…", "betikler/k3_havuz.py": "…", "betikler/k3_havuz_kural.py": "…",
     "betikler/k3_hitap.py": "…", "tablolar/k3_hitap_kelimeleri.json": "…", "tablolar/k3_havuz.json": "…",
     "veri/morph.txt": "…", "tablolar/morph_duzeltme.json": "…", "tablolar/rab_gonderge.json": "…", "tablolar/esma_listesi.json": "…",
     "tablolar/aktor_tablosu.json": "…", "tablolar/nakarat_katmani.json": "…", "ciktilar/defter.json": "…",
     "bulgular/aday_bulgular.json": "…"}}
   ```
   Zorunlu liste (betikte `ZORUNLU_PARMAK`, **15 yol**) yukarıdaki dosyaların hepsidir; `aday_bulgular.json` denetim C5 ile zorunlu (U08 emsali; adım (c)'de aday
   1043 eklendikten SONRA SHA'sı alınır). Referans çıktılar (parmak dışı,
   dondurma kartında SHA ile anılır): `ciktilar/k3/yapay_kalibrasyon.json`, `ciktilar/k3/iskelet_denemesi.json`, `ciktilar/k3/parmak_sinama.json`.
5. **Tek koşu (Seviye 3):** `K3_KOSU_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/k3_olcum.py --kos` (depo kökünden). `kos_kip()` bütün denetimleri
   `sys.exit` ile yapar (`python -O` altında da çalışır): onay değişkeni; `ciktilar/k3/k3_sonuc.json` ve `k3_ara.json` yokluğu (yarım kalmış koşudan sonra
   ikinci koşu engellenir); parmak dosyası, zorunlu liste, her SHA; `PYTHONHASHSEED=0`; numpy / python / scipy sürümleri. `--yapay` her koşuda bu denetimi sahte
   dosyalarla sınar (`parmak_sinama`, 15 vaka: doğru → kapı geçilir, `gercek_kos` çağrılmaz; onay yok / yanlış, sonuç ya da ara dosya var, parmak dosyası yok, SHA bozuk,
   zorunlu eksik, boş liste, dosya yok, PYTHONHASHSEED yok / farklı, numpy / python / scipy farklı → durur; sürüm 4 sınaması beklenenle uyumlu). Parmak
   denetiminden sonra, ölçümden önce §7.1 NaN ön-denetimi yinelenir (K_eff < 59 → "koşulamadı", ölçüm yapılmaz). Ana sonuç ekrana basılmadan önce
   `ciktilar/k3/k3_ara.json` yazılır.
6. Koşu sonrası bağımsız denetim; sonuç §16'ya eklenir, §1–§15 değişmez.

## §14 Sapma usulü
Dondurmadan sonra bu metin, havuz listesi ve betikler değişmez. Her değişiklik: (i) gerekçe, (ii) sonucun görülüp görülmediği, (iii) etkilenen hücreler ile
§16'ya "sapma" olarak yazılır; Seviye 3 kullanıcı kararı (md. 58c). Sonuç görüldükten sonra yapılan değişiklik ana hükmü değiştirmez; yalnız betimleme
kolu olarak raporlanır.

## §15 Açık noktalar

### 15.1 Sürüm 1'in açık noktaları — KAPANDI (md. 72a–r; kullanıcı, 2026-12-07)
| Sürüm 1 | Karar | Uygulandığı yer |
|---|---|---|
| AÇIK-1 hitap tanımı | (d) okuyucu kuralı + M1 + M2 — **md. 72b**; **md. 72s ile değişti:** ana = okuyucu + M1, M2 kol 7 betimleme; Allâhümme içeride; el kalıntısı betimleme | §4.3, `k3_hitap.py` |
| AÇIK-2 ayet evreni | ham 6236 ana, tekil kol 1 — **md. 72a** | §3, §6, §9.6 |
| AÇIK-3 ölçü 1 | c², havuz md. 71l aynen; sapma yok — **md. 72c** | §5.1 |
| AÇIK-4a ölçü 2 tanımı | taslak tanım — **md. 72d** | §5.2 |
| AÇIK-4b ölçü 2 yönü | üst — **md. 72e** | §5.2 |
| AÇIK-5 ölçü 3 | sûre içi log-aralık; Weibull β betimleme — **md. 72f** | §5.3 |
| AÇIK-6 merkez–havuz örtüşmesi | (d) kurucu lemmalar (أَيّ, بُنَىّ) havuz dışı + kalan örtüşmede hitap konumları düşülür; üyelik özgün kovaryatla — **md. 72g** | §4.5, `k3_havuz.py` |
| AÇIK-7 lafız dışlaması | ana kolda yok; kol 2 betimleme — **md. 72h** | §5.4 |
| AÇIK-8 kırılgan | hiçbir kol tetiklemez — **md. 72i** (+ 72q) | §8 |
| AÇIK-9 Rab | 975 ana; R-k1, R-k2 betimleme — **md. 72j** | §4.2, §9.6 |
| AÇIK-10 morfoloji | ham ana; düzeltme kol 5 betimleme — **md. 72k** | §3, §9.6 |
| AÇIK-11 çözünürlük | yalnız r = 0, kabul — **md. 72l** | §2 |
| AÇIK-12 kalite ölçütü | girer; tutmazsa ölçümsüz kullanıcıya — **md. 72m** | §6 |
| AÇIK-13 betimleme kapsamı | evren + 16 aktör + işlev negatif kontrolü — **md. 72n** | §9 |
| AÇIK-14 regresyon kolu | betimleme — **md. 72o** | §9.5 |
| AÇIK-15 adlar | Aile 4 · EK_merkez · 1043 — **md. 72p** | §0, §2 |
| T13 md. 28g | md. 28g aynen; 72i ile etkisiz, ikisi de kalır — **md. 72q** | §8 |
| T1–T12, T14, T15 | onaylı — **md. 72r** | §15.2 |

### 15.2 Teknik tamamlamalar
T1–T12, T14, T15 onaylı (md. 72r). T13 → md. 72q (§8). T16–T19 onaylı (md. 72t).
**T20 — sürüm 4 uygulama ayrıntıları (betikte; tanım değiştirmez; betik denetimi okur):** (i) birim: içerik lemması sayım matrisi ve merkez kelime matrisi kelime × lemma
tekil (bir kelimede lemma bir kez); (ii) ölçü 2'de çıkarılan merkez kelimeleri = min(Cc, C) (gerçek veride = Cc); (iii) kol 2'de lafız sütunu komşu evreninden de çıkar (§5.4);
(iv) kol 5'te hitap kelimeleri donmuş ham-morph listesinden (`k3_hitap_kelimeleri.json`; 30 düzeltme kaydı VOC / Rab nidâ etiketlerine dokunmuyor), lemma matrisi
düzeltilmiş morph'tan; (v) md. 72g düşülmüş göstergelerin tohumu j = 5000 + evren indeksi; düşülmemiş göstergesi aynı olan havuz lemması tek T taşır; (vi) işlev negatif
kontrol listesi = ham evrende v ≥ 20 işlev lemmaları (betikte; 59 lemma); (vii) regresyon kolunda hitabın sınıf kovaryatı = havuzunun fiil payı (25/59), lafız / Rab isim;
(viii) kollar 1, 2, 5'te birleşik havuz (61 lemma) ölçülür, evren görünümü yalnız kol 0; kollar 3, 4, 7 havuz T'lerini kol 0'dan alır; (ix) iskelet denemesi P = 200;
(x) kol 3 / 4'te (R-k1, R-k2) ölçü 2'de yalnız alt kümenin kelimeleri çıkarılır; alt küme dışındaki Rab kelimeleri (11 / 13) komşu sayılabilir — §5.2 "merkezin kendi
kelimeleri çıkarılır" tanımının harfî uygulaması; kollar betimleme (denetim C6; tanım değişikliği gerektirmediği için bırakıldı); (xi) gerçek kipte Cc ≤ C denetlenir
(tutmazsa durur; denetim C3); (xii) `gercek_kos` ve `iskelet_denemesi` çıktı dizinini kurar (C2).
**T21 — r = 0 MC payı formülü (§7; denetim C1; KULLANICI TOPLU ONAYI BEKLİYOR):** gösterge başına MC sd (ölçü 1 sd₀/(√P·p̄²), ölçü 2 sd_D/(√P·μ_D), ölçü 3 sd_Ḡ/√P);
pay = (T_m − T_max)/√(sd_m² + sd_max²); betimleme, hüküm değiştirmez; formül koşudan önce sabit, betik hesaplar.

### 15.3 Sürüm 2'nin açık noktası — KAPANDI
**AÇIK-S2-1 → md. 72s (kullanıcı: "(b) M2 betimleme koluna").** Ana hitap = okuyucu kuralı + M1; M2 kol 7 (§4.3, §9.6). Havuz K = 59, kalite tuttu, NaN ön-denetimi geçti.

### 15.4 Kalan açık
Tanım açığı yok. Kullanıcıya: **T21 toplu onayı** (Seviye 2) ve dondurma kararı (Seviye 3, §13.4).

## §16 Sapma ve sonuç kaydı

### 16.1 Sürüm geçmişi (dondurma öncesi; sapma değildir)
- **Sürüm 0 → 1 (2026-12-07; denetim `rapor_K3_onkayit_0.md`, KOŞULLU GEÇER):** K1 AÇIK-11 (eski 10) aritmetiği düzeltildi · K2 §12 ve AÇIK-3 eşli kalibrasyonla
  yeniden yazıldı, (b) Seviye 3 sapma etiketi · K3 §10.2 havuz × h1_kontrol ad kesişimi · K4 §4.5 kararı geri alındı → AÇIK-6; tekilde أَيّ bulundu · K5 AÇIK-4a ·
  K6 `kos_kip` sys.exit, zorunlu parmak listesi, PYTHONHASHSEED, ara dosya, sürüm denetimleri, `parmak_sinama` · C1 §6 notu · C2 AÇIK-12 · C3 §7 / T14 · C4 §9.6
  kol tablosu · C5 §3 · C6 T13 · C7 §12 · C8 §12 + §13.3 · C9 T12 gerekçesi, §11 ddof · C10 `k3_havuz_kural.py` · C11 T12 · C12 §6 · C13 §10.3 · C14 §15 sunuş notu.
  İşlenmeyen: C15 (`anahtar_denetim` farkı K-3 dosyalarından değil; YAPILACAKLAR'a ayrı defter işi — yönetici) · C16 (doğrulama, işlem gerekmiyor).
  AÇIK numaraları değişti: eski 4 → 4b, 6 → 7, 7 → 8, 8 → 9, 9 → 10, 10 → 11, 11 → 13, 12 → 14, 13 → 15; yeni 4a, 6, 12.

- **Sürüm 1 → 2 (2026-12-07; KARARLAR md. 72a–r):** bütün açık noktalar karar göndermeleriyle kapandı (§15.1); ham ana evren (§3, §6, §9.6); hitap md. 72b tanımı
  `betikler/k3_hitap.py` + `tablolar/k3_hitap_kelimeleri.json` (632 kelime / 459 ayet; O okuyucu `uret.py` ile birebir; M1 20 / 10 ayet; M2 97 / 89 ayet; hitap–Rab ortak 99);
  kurucu lemma dışlaması ve örtüşme düşmesi (md. 72g) `k3_havuz.py`'de; kalite ölçütü alanı (md. 72m); §5.1 "c² + DP eşleşmesi birlikte" (denetim 1 not 3); §8 kırılgan
  72i / 72q; kol 6 düştü. Denetim 1 C1 / C2 / C3 soru metinleri kullanıcı kararıyla aşıldı; C4 `bas_ns` / `olcu1` assert → ValueError; C5 `parmak_sinama` 15 vaka (onay,
  çıktı / ara dosya, PYTHONHASHSEED, python / scipy dahil; `kos_kip` parametreli, gerçek çağrı varsayılanlarla); C6 `k3_havuz.py` yalnız `__main__`'de yazar.
  **Yeni durum: hitap havuzu kurulamadı → DURDU, AÇIK-S2-1 (§6.1).**

- **Sürüm 2 → 3 (2026-12-07; KARARLAR md. 72s; denetim `rapor_K3_onkayit_2.md` GEÇER):** ana hitap = okuyucu + M1 (535 kelime / 373 ayet), M2 kol 7 betimleme
  (`k3_hitap.py` `hitap_kelimeleri` / `hitap_kol7`; json `kelimeler` / `kol7_kelimeler`); havuz yeniden üretildi: hitap K 59 (k 14, ×6,7; ham ve tekil), kalite ölçütü
  tuttu (0,054 / 0,39); 12:46 يُوسُفُ el kalıntısına eklendi; denetim 2 N1 → §2, §7, §7.1, §8 ("koşulamadı") ve ölçüm öncesi NaN denetimi (`k3_havuz_kural.sure_ici_aralik_sayisi`,
  `EN_AZ_ARALIK`; ana kol en az 29 aralık → K_eff 59); §10.2 kesişim yeniden sayıldı (26 / 59); §6.1 kapandı; T18, T19 eklendi; kol 7 (§9.6); parmak listesi ve
  `parmak_sinama` yeniden. Denetim 2 N2 (DP 0,13 kalibre edilmedi) (a) seçilmediği için konu dışı.

- **Sürüm 3 → 4 (2026-12-07; KARARLAR md. 72t; denetim `rapor_K3_onkayit_3.md` GEÇER):** C1 §9.6 kol 6 tekrarı silindi; C2 §10.2 %44; C3 §10.5 sürüm 3–4 kaydı;
  T16–T19 onaylı. `k3_olcum.py`: gerçek veri yükleyici ve ölçüm akışı (`veri_kur`, `akis`, `degerlendir`, `gercek_kos`, `TohumKaydi`, `nan_on_denetim`), kapı `devam`
  parametresiyle (parmak sınaması gerçek akışı çağırmaz), `ZORUNLU_PARMAK` 14 yol (`morph_duzeltme.json` eklendi), `--yapay --iskelet` kipi. İskelet denemesi (§13.3a) iki betik
  hatası buldu, düzeltildi (T20 i–ii). Yapay kalibrasyon son betikle yeniden üretildi (§12). Dondurma paketi taslağı §13.4 (parmak dosyası üretilmedi).

- **Sürüm 4 → 5 (2026-12-07; denetim `rapor_K3_betik.md` KOŞULLU GEÇER):** K1 tanımsız merkez → "koşulamadı" (`sira_p` tanımsız dalı, `hitap_hukum`, `birim_sinama`
  7 vaka uyumlu); C1 MC payı alanları kaydı + formül §7 / T21; C2 çıktı dizini; C3 gerçek kipte Cc ≤ C denetimi; C4 yeniden üretim (§12, §13.3a); C5 `aday_bulgular.json`
  zorunlu parmak listesinde (15 yol); C6 T20 (x) ile gerekçeli bırakıldı; C7 §13.3a sınırlaması. Ölçü 2'de D = 0 artık hata yerine −∞ (tanımsız) döndürür.

- **DONDURMA (2026-12-07; KARARLAR md. 73 — kullanıcı: "(a) Dondur"; denetim `rapor_K3_betik_2.md` GEÇER; T21 md. 72u).** §13.4 adımları: (b) `tablolar/k3_havuz.json`
  (= `k3_havuz_taslak.json`, cmp) · (c) aday 1043, set EK_merkez, `bulgular/aday_bulgular.json` · (d) bu satır (metnin son değişikliği) · (e) `tablolar/k3_parmak.json`
  (15 zorunlu yol; SHA'sı KARARLAR md. 73a) · (f) kapının kuru denetimi (gerçek veri okunmadan). Bu metin, betikler ve parmaktaki dosyalar artık değişmez; değişiklik yalnız
  §16.2'ye sapma kaydıyla (Seviye 3). Not: `k3_olcum.py` başlığındaki "DONDURULMADI" sözcüğü tarihseldir (betik SHA'sı referans çıktılarla bağlı olduğu için değiştirilmedi).

### 16.2 Sapma ve sonuç
- **Sapma:** yok.
- **SONUÇ (tek koşu 2026-12-07, KARARLAR md. 75–76; `ciktilar/k3/k3_sonuc.json` 8b06768b…; denetim `rapor_K3_kosu.md` GEÇER).** Hitap × kol 0, K_eff 59, eşik 1/60:
  ölçü 1 r 6, p 7/60 · ölçü 2 r 8, p 9/60 · ölçü 3 r 19, p 20/60 — üçü de **desteklenmedi** ("Hitap, [ölçü]'de eşleşik rastgele lemmalardan ayırt edilemedi";
  Kur'an içi, md. 53d; körlük kısmen bozuk, §10). Etki, GA, MC payı ve betimleme kolları KARARLAR md. 76'da. Bu satır koşudan sonra eklendi; §1–§15 değişmedi.
