# Ön-kayıt — K-3 / H1-k2 birleşik: merkez sırası (lafız, Rab, hitap) üç ölçüde eşleşik rastgele lemmalara göre

## §0 Durum

**Durum:** SÜRÜM 1 — TASLAK (2026-12-07, matematikçi). **DONDURULMADI.** Gerçek veride hiçbir K-3 ölçüsü ve H1 istatistiği hesaplanmadı
(hiçbir merkez, hiçbir havuz lemması için). Sürüm 0 denetimi: `notlar/denetim_okuma_sonu/rapor_K3_onkayit_0.md` — KOŞULLU GEÇER (K1–K6, C1–C16);
sürüm 1 bu koşulları işler (§16.1 değişiklik listesi). Kullanıcıya bu sürümde soru sorulmadı; yeni kullanıcı kararı yok, md. 71 aynen geçerli.
Yazılanlar: bu metin; ortak havuz kuralı `betikler/k3_havuz_kural.py`; havuz listesi betiği `betikler/k3_havuz.py` → `tablolar/k3_havuz_taslak.json`
(yalnız kovaryat: tür, v, lemma DP); ölçüm betiği iskeleti `betikler/k3_olcum.py` (yalnız `--yapay` kipte koşuldu) → `ciktilar/k3/yapay_kalibrasyon.json`;
üyelik / örtüşme sayımı `betikler/kesif/matematikci/k3_ortusme.py` → `ciktilar/kesif/matematikci/k3_ortusme.json` (ölçü değil).
**Sıra (md. 66–68 usulü):** sürüm 1 → denetçi kısa teyit → kullanıcıya AÇIK noktalar (§15; önce AÇIK-1 dilbilimciye) → sürüm 2 → gerçek veri yükleyici +
karıştırılmış gerçek iskelet denemesi (§13.3) → betik denetimi → dondurma (Seviye 3; `tablolar/k3_parmak.json`) → tek koşu (Seviye 3; oturum kotası 1).
**Etiket:** Ekip masası kartı (K-3, kriptolog) + H1-k2 (kriptolog; md. 59, 60a). **Aile 2 dışı**, ayrı aile (md. 71b; payda kuralı md. 58b).
T2'nin 1040 paydasına girmez. Sonuçlar **"Kur'an içi"**dir (md. 53d); kontrol korpusunda tekrarlanmadan "doğrulandı" denmez.
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 53d · 58b · 58c · 59 · 60 (a, b) · 64 · 71 (a, b, g, h, i, j, k, l, m, n, o).
**Kaynak belgeler:** `notlar/KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md` (K-3 kartı, §1.1, §1.3, §3.3) ·
`notlar/EKIP_MASASI.md` (H1-k2 satırı; KART matematikci-1 ve ek) · `notlar/ONKAYIT_h1_kontrol.md` (§3–§6, §9.4–§9.4b) · `notlar/KESIF_h1_sonrasi.md`.
**Öncelik kuralı:** Karar defteri bu taslaktan önce gelir. Karar metninde olmayan her seçim ya §15.1'de AÇIK olarak ya da §15.2'de yazarın teknik
tamamlaması olarak işaretlidir.

### §0.1 Yazarın teknik tamamlamaları (karar metninde yok; toplu onaya sunulur)
Karar metninde bulunmayan işlemsel ayrıntılar §15.2'de tek listede (T1–T15). Hiçbiri md. 71'in bir bendini değiştirmez. Sürüm 0'da §4.5'te yazarın kendisinin
karara bağladığı merkez–havuz örtüşmesi (denetim K4) sürüm 1'de geri alındı ve AÇIK-6 oldu.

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

- **Aile:** K-3/H1-k2 ailesi — Aile 2 dışında ayrı aile (aile adı / set adı / aday no kullanıcı verir: §15 AÇIK-15).
- **Payda: 3 test** (hitap × ölçü 1, 2, 3). Bonferroni eşiği **0,05/3 = 1/60**. Aileler arası düzeltme yok; raporda aile sayısı ve toplam test
  sayısı yazılır (md. 58b). Betimleme hücreleri (lafız, Rab, aktörler, evren, negatif kontrol, bütün kollar) paydaya girmez.
- **Çözünürlük:** sıra testinde en küçük p = 1/(K+1). Taslak havuzda hitap K = 61 (ham) / 63 (tekil) → en küçük p = 1/62 ya da 1/64 < 1/60.
  **Eşiği yalnız r = 0 geçer** (hitap havuzdaki bütün lemmaların kesin üstünde). r = 1 → 2/62 = 0,032 > 1/60. Genel kural: r = 1'in m testli ailede
  geçmesi için 2/(K+1) ≤ 0,05/m → K ≥ 40m − 1 (m = 3 → 119; m = 2 → 79). Hitabın DP tavanı altındaki en büyük K'sı 62 (ham) / 64 (tekil) → aile
  2 ya da 3 ölçü olsa da **yalnız r = 0** geçer (kesirli sınama K = 59–64). Bu bir tasarım sonucudur; raporda yazılır.
- **Yön zorunlu tek yönlü:** iki yönlü p = 2·min(...) ile en küçük p = 2/62 > 1/60 → iki yönlü test hiçbir sonuçta eşiği geçemez. Her ölçünün
  yönü önceden yazılır (§5; AÇIK-4b, AÇIK-5).

## §3 Veri, birim, evren

- **Morfoloji:** `veri/morph.txt` ham (H1 kontrol sürekliliği; `morph_duzeltme.json` uygulanmaz — AÇIK-10). Lemma = bölütün `LEM:` alanı, NFC,
  tam dizge eşitliği; anahtarlar çapa konumundan (`capa(1,1,2)` lafız, `capa(1,2,3)` Rab, `capa(3,26,2)` Allâhümme), elle yazılmaz.
- **Sözcük sınıfı (bölüt çoğunluğu):** PN etiketi → PN; `P` ya da PRON, DEM, REL, T, LOC, COND, INTG, NV, ADDR → işlev; `V` → fiil; öteki → isim.
  (`h1_kontrol.py` DISLA_ETIKET kümesi; KART matematikci-1.)
- **Birim:** kelime (s:a:w). Bir kelimede lemmanın birden çok bölütü tek sayılır. **Ayet-varlık v** = lemmanın en az bir kez geçtiği ayet sayısı.
- **Ayet evreni (AÇIK-2):** ham 6236 ya da tekil 6133 (`nakarat_katmani.json` nakarat3 `rol_ilk == 'tekrar'` 103 ayet çıkar; esma_h14 'ilk').
  Üç ölçü, havuz kovaryatları ve null'lar **aynı** evrende hesaplanır. Havuz listesi **ana evrende** kurulur ve bütün kollarda SABİTTİR (öteki evren
  kolu dahil: lemma listesi aynı, yalnız ölçüm evreni değişir; md. 27(14c) tek etken). `k3_havuz_taslak.json` iki evrenin listelerini bilgi için taşır;
  donan yalnız seçilen ana evrenin listesidir.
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
uygulanmıştır; bu ön-kayıtta gönderge kolu olarak yalnız betimlemede görünür (AÇIK-9):
- R-k1: Allah dışı gönderge çıkarılır — tablonun kendi duyarlılık notu: `gonderge2` öncelikli (md. 55o ek: 6:76–78 'iddia'), 'allah' ve 'tartismali'
  dışındakiler (sahte_rab 4, efendi 3, iddia 1 + gonderge2 iddia 3 = 11 kelime) çıkar;
- R-k2: R-k1 + 'tartismali' 2 kelime de çıkar (iki yönlü duyarlılığın öteki ucu).
Havuz yalnız ana tanımla kurulur; kollar aynı havuzu kullanır.

### 4.3 Hitap (nidâ kalıbı) — **TANIM DİLBİLİMCİ KARARINA BAĞLI (AÇIK-1)**
Taslak (okuyucu kuralı, `sunum/okuyucu/uret.py` `hitap_kelimeleri`; EKIP_MASASI okuyucu site açık maddesi (1)):
(i) morph'ta VOC bölütü taşıyan her kelime; (ii) o kelimede أَيّ varsa sonraki kelime (münâdâ: ٱلنَّاسُ, ٱلَّذِينَ …); (iii) VOC + بُنَىّ ve sonraki kelimenin
lemması آدَم ise o da (يَٰبَنِىٓ ءَادَمَ). Morph'ta VOC: 361 önek (يَا) + 5 sonek (اللَّهُمَّ'in mîm'i) = 366 bölüt.
Bilinen sınırlar: harfsiz nidâ (ör. رَبَّنَا) VOC'ta yok → kalıp eksik; 5 Allâhümme kelimesi (i) ile kalıba giriyor; يَٰرَبِّ türü kelimeler hem hitap
hem Rab kelimesidir (merkezler örtüşür). **Tekil evrende kalıbın kurucu lemması أَيّ kural gereği hitap havuzuna giriyor** (184 kelimesinin
144'ü hitap kelimesi; ham evrende DP / v bandı dışında kalıyor) — AÇIK-6. Ayet göstergesi H = en az bir hitap kelimesi var. Taslak değerler: n 515 kelime, v 363 (ham) / 362 (tekil).
**Hitap tanımı değişirse havuz yeniden üretilir** (v ve DP değişir); havuz listesi dondurmadan önce son tanımla üretilir.

### 4.4 Aktörler (md. 71o)
`tablolar/aktor_tablosu.json` 61 anahtarından evrende v ≥ 20 olan 16 lemma. Yalnız betimleme; kendi havuzları kurulmaz (§9.3).

### 4.5 Havuz dışı lemmalar (her merkezde)
Lafız, Allâhümme, Rab, 72 esmâ lemması (`esma_suzgec` eşleme mantığı: `esma_listesi.json` + iskelet eşlemesi), 61 aktör, PN ve işlev sınıfı.
**Merkez–havuz kelime örtüşmesi (denetim K4; AÇIK-6):** hitap kelimelerinin lemmaları arasında havuza giren 8 (ham) / 9 (tekil) lemma var
(`k3_ortusme.json`; ortak kelime / ortak ayet / v): قَوْم 49 / 75 / 347 · ناس 20 / 31 / 225 · ذُو 7 / 12 / 147 · رَسُول 3 / 32 / 292 (tekil 288) · سَماء 1 / 14 / 297 ·
كافِر 1 / 21 / 152 · نار 1 / 8 / 138 · نَفْس 1 / 19 / 268; tekilde ayrıca **أَيّ 144 / 144 / 184**. Bu lemmalarda havuz göstergesi kısmen merkezin göstergesidir
→ §7'deki değiştirilebilirlik varsayımı kurgu gereği bozuk. Lafız ve Rab havuzlarında örtüşme yok. Nasıl ele alınacağı AÇIK-6'dır (sürüm 0'daki
"kural seçen lemma elle çıkarılmaz" kararı geri alındı).

## §5 Üç ölçünün işlemsel tanımı

Ortak: her gösterge (merkez ya da lemma X) için evren üzerinde bool ayet vektörü y (merkezin / lemmanın en az bir kelimesi var) ve kelime düzeyi
merkez kümesi. Her ölçünün **ana istatistiği T** büyüdükçe "daha merkez benzeri" (ölçünün yönü) okunur. Her T, göstergenin kendi null'una göre
standartlaştırılır (P çekim; §11); sıra testi T'ler arasındadır (§7).

### 5.1 Ölçü 1 — sûre düzeyi fazla-yayılım (H1 istatistiği)
- V = Σ_s n_s (p_s − p̄)² / Σ_s n_s; p_s = y'nin sûre s'deki payı, n_s sûrenin evrendeki ayet sayısı, p̄ = Σy / N (esma_h14 `_h1_stat` aynen).
- Null: **15 tabaka** (mora bandı 5 × sûre içi konum üçlüğü 3; esma_h14 `TABAKA15`) içinde ayet permütasyonu (`tabakali_perm`/`uygula` aynen);
  μ₀, sd₀ (ddof = 0) P çekimden.
- **Ana T1 = c² = (V − μ₀) / p̄²** (AÇIK-3; sûreler arası oran türdeşsizliğinin kare değişim katsayısı; rastgele seyreltmede değişmez).
  Betimleme: ρ̂ = (V − μ₀)/(p̄(1 − p̄)) (H1 kontrol ölçüsü) ve z = (V − μ₀)/sd₀.
- Yön: **üst** (merkez, eşleşik lemmalardan daha çok sûre-yığılması).
- Gerekçe (KART matematikci-1 §1): sabit c²'de ρ̂ ≈ c² p̄/(1 − p̄) → ρ̂ sıklıkla mekanik büyür; havuz merkezden 2,5 kat seyrek (hitap medyan v oranı 0,41)
  olduğundan ρ̂ sırası sıklığı ölçer. Yapay kalibrasyon bunu doğruladı (§12).

### 5.2 Ölçü 2 — derece-düzeltilmiş birlikte-geçiş merkezliliği
- Komşu evreni: içerik lemmaları (isim, fiil, PN; işlev hariç).
- **Tanım ve null AÇIK-4a'dır** (aşağıdaki taslak tanım (a); K-3 kartı ve KART matematikci-1 "konfigürasyon modeli" önermişti).
- Ayet × lemma varlık matrisi C'; **merkezin kendi kelimeleri çıkarılır** (lemma merkezde kendi sütunu; hitapta hitap kelimelerinin lemmaları
  yalnız o kelime konumlarında; Rab'da LEM رَبّ kelimeleri).
- D = merkezin ayetlerinde (y = 1) geçen farklı komşu lemma sayısı (derece; ayet içi birlikte-geçiş ağında merkezin komşu sayısı).
- Null: y'nin **hücre içi permütasyonu**, hücre = sûre × uzunluk üçlüğü; uzunluk = ayetin merkez kelimeleri çıkarılmış içerik token sayısı;
  üçlük kesimleri evrenin bütün ayetlerinin içerik token sayısının 1/3 ve 2/3 nicelikleri (merkezden bağımsız, bir kez). Null, merkezin sûre
  dağılımını ve ayet uzunluğu profilini korur → ölçü 2, ölçü 1'den ve uzunluk etkisinden ayrışık.
- **Ana T2 = log(D / ort D_null)**; betimleme z2. Yön: **AÇIK-4b** (eğilim üst: merkez daha çok farklı bağlamda).

### 5.3 Ölçü 3 — aralık kümelenmesi
- y = 1 ayetlerinin evren dizisindeki konumları; **yalnız aynı sûre içindeki** ardışık çiftlerin aralıkları g (ayet; g ≥ 1); sûre sınırını aşan aralık sayılmaz.
- Ḡ = ortalama log g. Null: **sûre içi permütasyon** (her sûrede gösterge sayısı sabit, konumlar düzgün rastgele; `tabakali_perm` tabaka = sûre).
- **Ana T3 = ort Ḡ_null − Ḡ** (= geometrik ortalama aralığın null'a oranının logu; büyük = daha kümeli). Betimleme z3 ve kriptolog kartındaki
  Weibull β (Altmann 2009; küresel Poisson null) (AÇIK-5).
- Sûre içi aralık sayısı < 5 ise T3 tanımsız (NaN): havuz lemması o ölçünün K'sından düşer; merkez tanımsızsa hücre "koşulamadı".
- Yön: **üst** (daha kümeli). Sûre sayıları sabit tutulduğu için ölçü 3, ölçü 1'in yerel ölçekteki yinelemesi değildir.

### 5.4 Lafız dışlaması (md. 37, 60a) — her ölçüde nasıl uygulanır (AÇIK-7)
Ana kolda **hiçbir ölçüde dışlama yok** (lafız merkezi dışlamalı tanımlanamaz; md. 60a dışlamanın sırayı değiştirdiğini gösterdi). Dışlamalı kol
(Rab, hitap, havuz, aktörler; lafız hariç): evren = lafız geçmeyen ayetler (¬A), yeniden numaralanmış dizi. Ölçü 1: p_s, n_s, tabaka ¬A ayetleri
üzerinde (H1 kontrolünden fark: orada A ayetleri sıfır olarak permütasyonda kalıyordu; burada evrenden çıkar); ölçü 2: komşu evreninden lafız
çıkar, hücreler ¬A ayetleriyle; ölçü 3: aralıklar ¬A dizisinde. Havuz ana koldaki listedir (sabit).

## §6 Havuz kuralı (md. 71i, j, l, m, n) — `betikler/k3_havuz.py`

- **Tür şartı hiç gevşemez:** lafız → isim (md. 71n), Rab → isim, hitap → isim + fiil.
- **Evren:** isim + fiil, evrende v ≥ 20, §4.5 dışlamaları.
- **DP:** lemma düzeyi Gries DP = ½ Σ_s |o_s − e_s| (o_s: lemmanın kelimelerinin sûre payı; e_s: evrendeki bütün kelimelerin sûre payı; 114 sûre).
  Merkez DP'si merkezin kelime kümesinden (hitapta hitap kelimeleri). |DP_X − DP_m| ≤ **0,10 sabit tavan** (md. 71l). `kok_profil.json` okunmaz.
- **Tek tanım:** `betikler/k3_havuz_kural.py` `adim_havuz` (k3_havuz.py ve k3_olcum.py yapay kipi ortak kullanır; hedefe ulaşılamazsa None → `k3_havuz.py`
  durur, sessiz kısmi liste yazılmaz). Gerçek kip havuzu yalnız donmuş `tablolar/k3_havuz.json`'dan (SHA ile) okur.
- **Genişletme:** adım k = 0, 1, 2, …: t_v = 0,25·1,25^k; v bandı log-simetrik v_m/(1 + t_v) ≤ v_X ≤ v_m·(1 + t_v). **Durma:** K ≥ hedef olan ilk k;
  havuz = o adımda banttaki **bütün** lemmalar (K hedefi aşabilir). Hedef: lafız 20, Rab 20, hitap 59 (md. 71j, m).
- Taslak sonuçlar (`tablolar/k3_havuz_taslak.json`, sha256 b043f518…; hitap tanımı taslak, AÇIK-1):

| Evren | Merkez | v_m | Adım k | Çarpan (1+t_v) | v bandı | K | Medyan v oranı | v'si 2 kat içinde | Tavan altında en çok |
|---|---|---|---|---|---|---|---|---|---|
| ham 6236 | lafız | 1821 | 18 | ×14,9 | 123–27092 | 25 | 0,127 | 0 | 31 |
| | Rab | 866 | 14 | ×6,7 | 130–5788 | 23 | 0,271 | 2 | 27 |
| | hitap | 363 | 13 | ×5,5 | 66–2013 | **61** | 0,405 | 22 | 62 |
| tekil 6133 | lafız | 1811 | 18 | ×14,9 | 122–26943 | 25 | 0,128 | 0 | 31 |
| | Rab | 822 | 15 | ×8,1 | 102–6662 | 22 | 0,283 | 2 | 22 |
| | hitap | 362 | 13 | ×5,5 | 66–2008 | **63** | 0,417 | 24 | 64 |

  Okuma: K ≥ 59'a ulaşıldığı adımda hitap havuzu "v ≥ 66 ve |ΔDP| ≤ 0,10 olan bütün isim + fiil"e neredeyse eşittir (61/62, 63/64); v bandının üst ucu
  bağlayıcı değildir. Lafız ve Rab havuzları merkezden 4–8 kat seyrektir ("eşleşme zayıf"). Tekil evrende Rab tavan altındaki bütün adayları kullanır (22/22).
  DP şartını kademeli okuma (t_dp = min(0,05·1,25^k; 0,10)) aynı k ve K'yı verdi (`alternatif_dp_kademeli`). Bu eşitlik **yapı gereğidir, kanıt değildir**:
  kademeli tavan k ≥ 4'te 0,10'a ulaşır, bütün merkezler k ≥ 13'te duruyor. Ayrı karar gerekmez.
- **Kullanıcının md. 71'de gördüğü sayılarla fark (denetim C1).** md. 71m'deki "kestirim ×5,1, K ≥ 59" ve KART ek tablosundaki R4 sütunu (hitap ×5,1 / K 59;
  lafız ×12,7 / 20; Rab ×6,1 / 20) **"en yakın K"** hesabından geldi: tavan altındaki lemmalar |log v oranı|'na göre sıralanıp ilk K alındı ve "çarpan" o K'ıncı
  lemmanın v oranıydı. Bu taslak md. 71l'nin metnini uygular (adım bandı, durma adımındaki bandın bütün üyeleri): hitap ×5,55 / K 61–63, lafız ×14,9 / 25,
  Rab ×6,7 / 23 (tekil ×8,1 / 22). Kural kararı değişmedi; sayıların kaynağı farklıydı.
- **Test hücresi kalite ölçütü (KART ek; AÇIK-12):** "|ΔDP| medyanı ≤ 0,10 ve havuzun ≥ %33'ü v'de 2 kat içinde". Taslak hitap: |ΔDP| medyanı 0,050 / 0,052;
  2 kat içi 22/61 = %36 (ham), 24/63 = %38 (tekil) — eşiğe yakın; AÇIK-1 ya da AÇIK-6 seçimi düşürebilir.
- Havuz listesi + betik SHA'sı dondurmada parmak dosyasına girer; donmadan sonra liste değişirse sapma (§14).

## §7 Null ve p tanımı (sıra testi)

- Her hücre (merkez m × ölçü i × kol): p = (r + 1)/(K + 1), r = #{X ∈ havuz_m : T_X ≥ T_m − tol}, tol = 1e-9·max(1, |T_m|) (`h1_kontrol.p_sira` emsali).
  **Eşitlik merkez aleyhine sayılır** (tutucu). K = o ölçüde T'si tanımlı havuz lemması sayısı.
- Karar **kesirli aritmetikle**: p ≤ 1/60 ⇔ 60·(r + 1) ≤ K + 1 (kayan nokta sınırı: K = 59'da 1/60 tam eşik değeridir).
- Null hipotezi (her test için): hitabın T'si ile havuz lemmalarının T'leri değiştirilebilir (merkez, kovaryatları eşleşmiş bir rastgele lemmadan
  farksız). Her T'nin içindeki permütasyon null'u yalnız standartlaştırma içindir; p onlardan alınmaz.
- **K_eff < 59** (tanımsız T'lerle havuz küçülürse; ham K = 61'de 3 NaN yeter): en küçük p > 1/60 → test yapısal olarak geçemez. Hücre
  **"koşulamadı"** diye raporlanır; "desteklenmedi" denmez. Aynı kural AÇIK-6 (c) gibi havuzu küçülten seçeneklerde de geçerlidir.
- Monte Carlo: her T, P çekimlik kendi null'undan; MC hatası raporlanır (yapayda MC sd / lemmalar arası sd ≈ %3–7 (P = 300); P = 2000'de ≈ %1–3).

## §8 Karar kuralı ve hüküm dili (md. 66p örnek alındı)

- Eşik 1/60 (§2). Ana kol (kol 0) p ≤ eşik → **"desteklendi"**; geçmezse **"desteklenmedi"**.
- Hüküm cümleleri (ölçü i için):
  - geçerse: "Hitap, [ölçü i adı]'nda tür, ayet-varlık ve DP bakımından eşleştirilmiş K lemmanın hepsinden yüksek (Kur'an içi; kontrol korpusunda sınanmadı)."
  - geçmezse: "Hitap, [ölçü i adı]'nda eşleşik rastgele lemmalardan ayırt edilemedi." ("Eşdeğer", "merkez değil" denmez.)
- **Kırılgan (md. 27(14), 28g; 66p):** ana kol geçip bir **duyarlılık** kolunda (AÇIK-8) eşik kaybolursa ya da T_m − medyan(T_havuz) işaret
  değiştirirse "kırılgan". Betimleme kolları tetiklemez. md. 28g'nin ikinci cümlesi ("ana analizde geçemeyip bir kolda geçen sonuç da kırılgan") **uygulanmaz** — bu U08'e özgü
  karardı (md. 66u C2); K-3'e taşınması toplu onaya sunulur (§15.2 T13).
- **Lafız, Rab:** hüküm cümlesi YOK. Rapor satırı: "betimleme, eşleşme zayıf (medyan v oranı …); sıra r / K; [ölçü 1:] doğrulayıcı değil".
- **Etki büyüklüğü (her hücre):** Δ = T_m − medyan(T_havuz); standart etki (T_m − ort)/sd(havuz); merkezin havuz içindeki yüzdelik sırası.
  **%95 GA:** Δ için havuz lemmaları üzerinden 2.000 bootstrap (yüzdelik; tohum §11). Raporda etki + GA + p (+ eşik) birlikte; "anlamlı" tek başına kullanılmaz.
- Aile içi bağımlılık: üç ölçü aynı ayet göstergesinden türer; ölçü 2 ve 3'ün null'ları sûre dağılımını sabit tuttuğundan ölçü 1'den kısmen ayrışıktır,
  yine de üç p bağımsız kanıt sayılmaz.

## §9 Betimleme kollarının raporlama biçimi (payda dışı)

1. **Merkez × ölçü tablosu (kol 0):** her merkez (hitap, lafız, Rab) için T_m, havuz medyanı ve çeyrekler arası, r / K, p (lafız/Rab "betimleme"), Δ ve GA,
   havuz kalite satırı (medyan v oranı, 2 kat içinde sayısı, |ΔDP| medyanı).
2. **Evren görünümü (K-3'ün okuyucu katmanı):** evrendeki bütün isim + fiil (v ≥ 20) lemmaların T dağılımı; merkezlerin ve aktörlerin bu dağılımdaki yüzdelik
   sırası. p yok (AÇIK-13).
3. **Aktörler (16):** T değerleri ve evren yüzdeliği; kendi havuzları yok, p yok.
4. **Negatif kontrol (kriptolog K-3 (3)):** v ≥ 20 işlev lemmalarının T değerleri (ölçü sözcüğün anlamını mı ölçüyor sorusu); p yok (AÇIK-13).
5. **Regresyon kolu (H1-k2'nin özgün önerisi; H1 kontrol kol 5 emsali):** evrende T ~ log v + log(n/v) + sınıf (isim/fiil), ağırlıksız EKK;
   merkezin artığının birini-dışarıda-bırak artıkları içindeki sırası; p_reg betimleme (AÇIK-14). Lafız ve Rab dışdeğerlemedir (destek yok) → raporda yazılır.
6. **Kollar (numaralı; tohumda `kol`; md. 27(14c) tek etkenli, çaprazlanmaz; havuz bütün kollarda ana listedir):**

| Kol | Değişen tek etken | Statü |
|---|---|---|
| 0 | — (ana) | hitap: test; öteki merkezler betimleme |
| 1 | öteki ayet evreni (AÇIK-2) | duyarlılık (AÇIK-8 seçimine göre) |
| 2 | lafız dışlaması (§5.4; lafız merkezi bu kolda yok) | betimleme (AÇIK-7) |
| 3 | Rab R-k1 (yalnız Rab merkezi) | betimleme |
| 4 | Rab R-k2 (yalnız Rab merkezi) | betimleme |
| 5 | morfoloji düzeltme katmanı (AÇIK-10 (b) ya da AÇIK-8 (b) seçilirse) | — |
| 6 | ölçü 1'de DP şartsız havuz (yalnız AÇIK-3 (b) seçilirse; o zaman ana olur, kol 0 DP'li havuz betimleme) | — |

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
| ham 6236 | 24 / 25 | 22 / 23 | **26 / 61** (%43) |
| tekil 6133 | 24 / 25 | 20 / 22 | **27 / 63** (%43) |

Ortak adlar (hitap, ham): آيَة أَمْر إِلٰه بَعْد جَنَّة حَقّ خَيْر دُنْيا ذُو رَحْمَة رَسُول سَبِيل سَماء شَىْء ظالِم عَذاب غَيْر قَبْل قَوْم كافِر كِتاب نار ناس نَفْس يَد يَوْم; tekilde ayrıca أَيّ
(H1 kontrolünde kontrol lemmasıydı; kalıbın kurucu lemması, §4.3). Lafız (ham): آيَة أَرْض أَمْر إِلٰه بَعْد جَنَّة حَقّ خَيْر رَسُول سَبِيل سَماء شَىْء ظالِم عَذاب غَيْر قَبْل قَوْم كافِر كُلّ كِتاب نار
ناس نَفْس يَوْم. Rab (ham): lafız listesi − إِلٰه ve ظالِم. **ناس üç merkezin de havuzunda** (Rab'da yalnız ham evrende) ve H1 kontrolünde Rab'ın üstündeki tek
kontrol olduğu biliniyor.
→ **Hitap × ölçü 1 hücresi "körlük kısmen bozuk"** etiketi taşır: hücrenin havuz lemmalarının ~%43'ünün yakın akraba ölçüdeki sırası, ölçü 1 standardı
seçilirken (AÇIK-3: c² ↔ ρ̂) depodaydı. AÇIK-3 sorulurken kullanıcıya bu not gösterilir. Yazar bu değerleri okumadı (bkz. 10.5); seçim yalnız yapay
kalibrasyona dayanır.

**10.3 Kriptolog §3.3:** envanter sırasında VOC bölüt sayısı (366), defter alanlarının doluluk sayıları, `ar_saf` tek-harf sıklıkları, `fs`, `ilt_yon`, `edim`
marjinalleri ve harfsiz token türlerinin sayıları (§3.3 (ii)) görüldü. K-3 ölçülerine dokunan yalnız VOC sayısıdır (hitap büyüklüğü). Lafızdan lafza aralıklar `notlar/ARALIK_OKUMASI.md`'de (adaylar
1023–1036, null'suz) daha önce incelenmiştir → **lafız × ölçü 3 hücresi de körlük kısmen bozuk** (bu taslağın yazarı o belgeyi okumadı).

**10.4 Matematikçi kartlarında ekrana düşenler (KART matematikci-1 §6, ek):** `kok_profil.json` kök DP'si okundu, ekrana أله 0,268 ve سمو düştü (`cv` alanı
OKUNMADI). Merkez kovaryatları (n, v) yazıldı. Eşleşme kalite tabloları (|ΔDP| medyan / %90) yazıldı; merkezlerin lemma DP'si hesaplandı, yazılmadı.
DP ölçü 1'in yakın akrabasıdır: havuz kuralı merkez DP'sini (eşleştirme için) kullanır — tasarım gereği (md. 71i itiraz kaydı).

**10.5 Bu taslağın yazarı (2026-12-07):** KARARLAR md. 53d, 58–71 (U08 koşu sonuçları md. 70 dahil; K-3 ile ilgisiz), ONKAYIT_h1_kontrol, KESIF, kriptolog raporu
§0–§1.3 ve §3, EKIP_MASASI okundu. `k3_havuz.py` koşuldu; ekrana yalnız havuz büyüklükleri, adım sayıları, v bandı, medyan v oranı, 2 kat içinde sayısı,
sınıf dağılımı ve tek bir üyelik sorgusu (ناس hitap havuzunda: evet) düştü. Sürüm 1'de (2026-12-07): `ciktilar/h1_kontrol.json`'dan
yalnız `ana.lemmalar` anahtarları okundu (değerler okunmadan nesne silindi); havuzlarla ad kesişimi ve merkez–havuz kelime / ayet örtüşmesi (kovaryat) sayıldı. Merkez DP'leri ekrana / dosyaya yazılmadı. Gerçek veride hiçbir K-3 ölçüsü,
H1 istatistiği, `kok_profil.json` alanı okunmadı / hesaplanmadı. `k3_olcum.py` yalnız sentetik derlemde koştu (Kur'an verisi okumaz).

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

## §12 Yapay kalibrasyon (`ciktilar/k3/yapay_kalibrasyon.json`; sürüm 1 koşusu)

Yalnız sentetik derlem (Kur'an verisi okunmadı): **12 derlem** × ~6.200 ayet, 114 "sûre", 3.000 lemma; lemma oranı = Zipf taban × sûre çarpanı Gamma(a_l) ×
blok çarpanı Gamma(b_l) (ortalama blok 6 ayet); a_l, b_l sıklıktan **bağımsız** → null altında merkez ile havuz değiştirilebilir. Her derlemde v ≥ 20 olan her lemma
(387–449; toplam 4.975) bir kez merkez sayıldı; havuz §6 kuralıyla (ortak modül; hedef 59, DP tavanı 0,10) kuruldu; **252 merkezde havuz kurulamadı** (DP tavanı altında
K = 59'a ulaşılamadı; derlem başına 17–33) → kalibrasyon 4.723 merkezle (seçilim: havuzu kurulabilen merkezler). P = 300. Her merkez için v, k, çarpan, medyan v oranı,
v-2-kat payı, iki havuzdaki p'ler json'da (`merkezler`). Gruplar: "üst uç" = havuz medyan v oranı ≤ 0,6 (n = 274; gerçek hitap 0,41, lafız 0,13, Rab 0,27);
"hitap benzeri" = medyan v oranı 0,3–0,5 ve çarpan ≥ ×4 (n = 46). GA Wilson %95. Sentetik en yüksek v ≈ 700: lafız / Rab'ın aşırı ucu **sınanmadı**.
Merkez–havuz kelime örtüşmesi (AÇIK-6) ve kalıp merkez modellenmedi.

**Null altında ret oranı** (nominal 0,05 ve eşik 1/60 = 0,0167):

| Grup | n | T1 = c² | ρ̂ | T2 | T3 |
|---|---|---|---|---|---|
| bütün, α 0,05 | 4723 | 0,035 [0,030–0,040] | 0,045 | 0,040 | **0,107** [0,098–0,116] |
| bütün, eşik | 4723 | 0,009 [0,007–0,013] | 0,013 | 0,011 | **0,067** [0,061–0,075] |
| üst uç, α 0,05 | 274 | 0,058 [0,036–0,093] | **0,277** [0,228–0,333] | 0,004 | 0,018 |
| üst uç, eşik | 274 | 0,011 [0,004–0,032] | **0,088** [0,060–0,127] | 0,000 [0–0,014] | 0,000 [0–0,014] |
| hitap benzeri, α 0,05 / eşik | 46 | 0,000 / 0,000 [0–0,077] | 0,152 / 0,043 | 0 / 0 | 0,065 / 0 |

**Eşli karşılaştırma — ölçü 1, aynı merkezler, DP'li havuz (md. 71l) ↔ DP şartsız havuz (AÇIK-3 (b)); "aranırken bulundu" (yapay kalibrasyonda):**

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
2. **ρ̂ (H1 kontrol ölçüsü) üst uç merkezde sıklığı ölçer:** eşikte 0,088 (nominalin ~5 katı). c² (T1) nominal düzeyde → AÇIK-3 (a).
3. T2 ve T3 üst uç merkezde **tutucu** (eşikte 0): birinci tür hata şişmez, güç kaybedilir. T3 bütün merkezlerde **liberal** (eşikte 0,067; çoğu merkez havuzunun alt / orta
   ucunda): T3'ün sıklıkla azalan mekanik bir bileşeni var → ölçü 3 her zaman havuzdaki konumla (medyan v oranı) birlikte okunur. Lafız ve Rab için "yön tutucudur"
   cümlesi aşırı uçta (v oranı 0,13 / 0,27) sınanmadı.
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

1. Sürüm 1 (AÇIK'lar kapandıktan sonra) → denetçi (metin + havuz betiği; hitap tanımı dilbilimci kararıyla).
2. `k3_havuz.py` son tanımlarla yeniden koşulur; `k3_havuz_taslak.json` → `tablolar/k3_havuz.json` (taslak adı değişir).
3. `k3_olcum.py` gerçek veri yükleyici yazılır; `--yapay` kipine **karıştırılmış gerçek iskelet** denemesi eklenir (h1_kontrol §8.3 emsali: göstergeler tabaka
   içinde ayrı ayrı karıştırılır; K, kelime adı, değer basılmaz). Bu denemede (denetim C8): kalıp merkez + örtüşen havuz lemmaları (AÇIK-6) dahil; üst uç alt kümede
   P = 2000; r = 0 kararının MC kararlılığı (T_m − max T_havuz, MC sd biriminde; raporlanır, hüküm değiştirmez); `havuz_R4` ile donmuş listenin aynı kovaryatlarda
   aynı olduğu sınaması → betik denetimi.
4. **Dondurma (Seviye 3):** `tablolar/k3_parmak.json` = {`dosyalar`: {yol: sha256}, `numpy`, `python`, `scipy`}; zorunlu içerik (betikte `ZORUNLU_PARMAK`;
   eksikse `--kos` durur): `notlar/ONKAYIT_K3_H1k2.md`, `betikler/k3_havuz.py`, `betikler/k3_havuz_kural.py`,
   `tablolar/k3_havuz.json`, `betikler/k3_olcum.py`, `veri/morph.txt`, `tablolar/rab_gonderge.json`, `tablolar/esma_listesi.json`, `tablolar/aktor_tablosu.json`,
   `tablolar/nakarat_katmani.json`, `ciktilar/defter.json` (mora → tabaka), hitap el listesi (AÇIK-1 (b) seçilirse). Parmak dosyasının SHA'sı KARARLAR'a.
5. **Tek koşu (Seviye 3):** `K3_KOSU_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/k3_olcum.py --kos` (depo kökünden). `kos_kip()` bütün denetimleri
   `sys.exit` ile yapar (`python -O` altında da çalışır): onay değişkeni; `ciktilar/k3/k3_sonuc.json` ve `k3_ara.json` yokluğu (yarım kalmış koşudan sonra
   ikinci koşu engellenir); parmak dosyası, zorunlu liste, her SHA; `PYTHONHASHSEED=0`; numpy / python / scipy sürümleri. `--yapay` her koşuda bu denetimi sahte
   dosyalarla sınar (`parmak_sinama`: doğru → geçer; SHA bozuk, zorunlu eksik, boş liste, dosya yok, sürüm farklı, parmak dosyası yok → durur; son sınama
   beklenenle uyumlu). Ana sonuç ekrana basılmadan önce `ciktilar/k3/k3_ara.json` yazılır.
6. Koşu sonrası bağımsız denetim; sonuç §16'ya eklenir, §1–§15 değişmez.

## §14 Sapma usulü
Dondurmadan sonra bu metin, havuz listesi ve betikler değişmez. Her değişiklik: (i) gerekçe, (ii) sonucun görülüp görülmediği, (iii) etkilenen hücreler ile
§16'ya "sapma" olarak yazılır; Seviye 3 kullanıcı kararı (md. 58c). Sonuç görüldükten sonra yapılan değişiklik ana hükmü değiştirmez; yalnız betimleme
kolu olarak raporlanır.

## §15 AÇIK NOKTALAR (sürüm 1)

Her madde: seçenekler · matematikçi eğilimi · seviye · gerekiyorsa örnek. Önceki karar arandı (md. 37, 54c, 55o, 60, 64, 66u, 71); bulunamayanlar burada.
Önerilen sunuş (denetim C14; kota tur başına ≤ 3 kart): AÇIK-1 önce dilbilimciye; AÇIK-3 (b) Seviye 3 ayrı ve tek tek; kalanlar gruplar hâlinde.

### 15.1 Kullanıcıya

**AÇIK-1 — Hitap merkezinin tanımı (Seviye 2; dilbilimci kararı, matematikçi karar vermez).** (a) Okuyucu kuralı aynen (VOC + أَيّ sonrası + يَٰبَنِىٓ ءَادَمَ; 5 Allâhümme
kelimesi VOC soneki yüzünden içeride; harfsiz nidâ yok) · (b) (a) + dilbilimcinin harfsiz nidâ el listesi (ör. 2:286 رَبَّنَا لَا تُؤَاخِذْنَآ "Rabbimiz, bizi sorumlu
tutma"); Rab ile örtüşme büyür, el listesi parmak izine girer · (c) (a) − Allâhümme (3:26 قُلِ ٱللَّهُمَّ مَٰلِكَ ٱلْمُلْكِ "De ki: Allah'ım, mülkün sahibi!").
Matematik notu: her seçenek v ve DP'yi değiştirir → havuz, AÇIK-6 örtüşme listesi ve AÇIK-12 kalite ölçütü yeniden sayılır; (b) el listesi tek kodlayıcılıysa κ şartı.

**AÇIK-2 — Ayet evreni (Seviye 2).** (a) tekil 6133 ana, ham 6236 kol 1 · (b) ham ana, tekil kol 1 · (c) ham ana, tekil yalnız betimleme. Eğilim **(a)**: H1 / H1-k2
sürekliliği; nakarat tekrarları ölçü 3'ü ve Rab'ı mekanik etkiler — ör. 55:13 فَبِأَىِّ ءَالَآءِ رَبِّكُمَا تُكَذِّبَانِ "O hâlde Rabbinizin hangi nimetlerini yalanlarsınız?"
(tekil evren Rab'ın v'sini 866 → 822 indirir). Hitap havuzu: (a) K = 63, (b) K = 61. Dikkat: tekilde أَيّ hitap havuzuna giriyor (AÇIK-6).

**AÇIK-3 — Ölçü 1'in standardı ve havuzu (Seviye 2; (b) seçeneği md. 71i / 71l'den SAPMA, Seviye 3 tek tek).** Kullanıcı md. 71i'de matematikçinin "DP aşırı
eşleştirme" itirazını görerek A kuralını (DP dahil) seçti. Sürüm 0'daki (b) gerekçesi yanlıştı (§12 okuma 1). Eşli yapay kalibrasyon (12 derlem, aynı merkezler):
üst uç eşikte ret DP'li 0,011 [0,004–0,032] ↔ DP'siz 0,062; hitap benzeri 46 merkezde ikisi 0. **Körlük notu (§10.2):** hitap havuzunun 26–27 lemmasının yakın
akraba ölçüdeki (ρ̂) değeri `h1_kontrol.json`'da yayımlı; yazar okumadı, seçim yalnız yapaya dayanır.
(a) T1 = c² ana; havuz md. 71l aynen (DP ≤ 0,10) · (b) T1 = c² ana; **yalnız ölçü 1 hücresinde** havuzun DP şartı kalkar (hitap k = 11, ×3,9, K 63 ham / 62 tekil,
medyan v oranı 0,45) — **md. 71i / 71l'den sapma, Seviye 3**; yapayda üst uçta liberal (eşikte 0,062) · (c) ρ̂ ana (H1 kontrol sürekliliği; yapayda üst uçta eşikte 0,088).
Eğilim **(a)** (sürüm 0'daki (b) eğilimi geri alındı). ρ̂ ve z1 betimleme olarak raporlanır.

**AÇIK-4a — Ölçü 2'nin tanımı ve null'u (Seviye 2; denetim K5).** (a) Taslak: D = merkez ayetlerinde (merkez kelimeleri çıkarılmış) farklı içerik lemması sayısı;
null = ayet göstergesinin sûre × uzunluk üçlüğü hücrelerinde permütasyonu; T2 = log(D / ort D_null). Ağ açıkça kurulmaz; D, ayet içi birlikte-geçiş ağında
merkezin derecesidir. Null sûre dağılımını ve ayet uzunluğunu sabit tutar → ölçü 1'den ayrışık. Yapay: null altında üst uçta tutucu (ret 0), güç 0,82 (f = 0,25) ·
(b) K-3 kartı / KART matematikci-1: lemma × lemma ağı, konfigürasyon modeli (derece dizisi korunur) altında artık. Not: konfigürasyon modeli merkezin derecesini
sabitler, artık ancak derece dışı bir nicelik (ör. ağırlıklı güç, komşuların derecesi, kümelenme katsayısı) için tanımlıdır — bu seçilirse önce o nicelik
seçilmeli, yeni tanım + yapay kalibrasyon gerekir (sürüm 2'ye iş) · (c) ölçü 2 betimlemeye iner; aile 2 ölçü (eşik 0,025; çözünürlük kazancı yok, §2).
Eğilim **(a)**: tam tanımlı, kalibre, ölçü 1 ve 3'ten ayrışık.

**AÇIK-4b — Ölçü 2'nin yönü (Seviye 2).** (a) üst: merkez daha çok farklı bağlamda (kart: "merkezlilik") · (b) alt: kalıplaşmış bağlam (ör. 2:21 يَٰٓأَيُّهَا ٱلنَّاسُ
ٱعْبُدُوا۟ رَبَّكُمُ "Ey insanlar! Rabbinize kulluk edin" türü tekrar eden dizgeler) · (c) ölçü 2 betimleme (AÇIK-4a (c) ile aynı). İki yönlü olanaksız (§2).
Eğilim **(a)**; hitabın kalıp oluşu (b) yönünü de akla getiriyor — "ayırt edilemedi" (a) yönünde bilgi taşır, (b) yönünde taşımaz.

**AÇIK-5 — Ölçü 3'ün tanımı ve null'u (Seviye 2).** (a) T3 (sûre içi log-aralık, sûre içi permütasyon) ana; kriptolog kartındaki Weibull β (küresel Poisson) betimleme ·
(b) Weibull β + küresel null ana (sûre dağılımını sabit tutmaz → ölçü 1 ile örtüşür) · (c) ikisi ana (m = 4, eşik 0,0125, K ≥ 79 gerekir; hitap tavan altında en çok
62–64 → olanaksız). Eğilim **(a)**. Yön üst (daha kümeli).

**AÇIK-6 — Merkez–havuz kelime örtüşmesi (Seviye 2; denetim K4; yeni).** Hitap kelimelerinin lemmalarından 8 (ham) / 9 (tekil) tanesi havuzda (§4.5).
(a) Olduğu gibi: K 61 / 63; havuz göstergesi kısmen merkezden türer → yön büyük olasılıkla tutucu (ölçü 1, 2), ölçü 3'te belirsiz; raporda örtüşme tablosu ·
(b) Örtüşen lemmaların göstergesinden hitap kelime konumları düşülür (ölçü 2'deki işlemin simetriği; ayet başka bir kelimesiyle lemmayı hâlâ taşıyorsa gösterge 1
kalır). Üyelik değişmez: K 61 / 63. v düşüşü (ham): قَوْم 347 → 310, ناس 225 → 205, ذُو 147 → 140, öteki beşi 1–3; tekilde أَيّ 184 → **41** (lemma fiilen kalıbın
artığına iner) · (c) Örtüşen lemmalar havuz dışı: K 53 (ham) / 54 (tekil); bant genişlese de tavan altında en çok 54 / 55 < 59 → **test olanaksız**, hücreler
"koşulamadı" (§7) · (d) Yalnız kalıbın kurucu lemmaları (kural metninde adı geçen أَيّ, بُنَىّ; آدَم zaten aktör) havuz dışı + kalan örtüşmede (b): K 61 (ham; أَيّ
ham havuzda yok) / 62 (tekil). Eğilim **(d)**: kurucu lemma merkezin parçasıdır, rastgele anahtar olamaz; öteki örtüşmeler içerik lemmalarıdır ve (b) ile
değiştirilebilirlik onarılır. Yapay kalibrasyon bu yapıyı içermiyor (§13.3'te karıştırılmış gerçek iskelette sınanır).

**AÇIK-7 — Lafız dışlaması (Seviye 2; md. 71j ile düşen soru yeniden).** (a) Ana kolda hiçbir ölçüde yok; dışlamalı kol (kol 2, evren ¬A, §5.4) betimleme · (b) ana
kolda yok; kol 2 duyarlılık (kırılgan tetikler) · (c) ana kolda var (H1 kontrol gibi; lafız merkezi o zaman tanımsız). Eğilim **(a)**: dışlama hitap ayetlerinin büyük
kısmını düşürür (يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ ٱتَّقُوا۟ ٱللَّهَ türü), merkezin kendisini değiştirir; md. 60a.

**AÇIK-8 — "Kırılgan"ı tetikleyen duyarlılık kolları (Seviye 2).** (a) yalnız kol 1 (öteki evren) · (b) kol 1 + kol 5 (morfoloji düzeltme) · (c) hiçbiri (bütün kollar
betimleme). Eğilim **(a)**.

**AÇIK-9 — Rab tanımı (Seviye 2; md. 64 tablo aynen).** (a) ana 975 kelime; kol 3 R-k1 (Allah dışı 11 çıkar, `gonderge2` öncelikli) ve kol 4 R-k2 (+ tartışmalı 2)
betimleme · (b) ana R-k1 (havuz yeniden) · (c) yalnız ana, kol yok. Eğilim **(a)** (Rab zaten betimleme; tablonun kendi notu). Örnek: 12:42 ٱذْكُرْنِى عِندَ رَبِّكَ
"beni efendinin yanında an".

**AÇIK-10 — Morfoloji tabanı (Seviye 2).** (a) ham `morph.txt` (H1 sürekliliği) · (b) `morph_duzeltme.json` üst katmanı (30 kayıt; lemmayı değiştiren yalnız 4:105
رَأَى → أَرَى). Eğilim **(a)**; fark 1 kelime.

**AÇIK-11 — Hitap testinin çözünürlüğü (Seviye 2; bilgi + onay; denetim K1 düzeltmesi).** K = 61–63'te eşiği yalnız r = 0 geçer (§2). (a) Kabul · (b) hitap hedefi
tavan altındaki en büyük K'ya çıkarılır (62 / 64): yine yalnız r = 0, kazanç yok · (c) aile 2 ölçüye iner (eşik 0,025): r = 1'in geçmesi için K ≥ 79 gerekir, hitap
en çok 62 / 64 → **yine yalnız r = 0**; çözünürlük kazancı yok, yalnız çoklu test yükü azalır (bir ölçü betimlemeye düşer). Eğilim **(a)**.

**AÇIK-12 — Test hücresi kalite ölçütü (Seviye 2; denetim C2; KART ek'te önerilmişti).** Ölçüt: |ΔDP| medyanı ≤ 0,10 ve havuzun ≥ %33'ü v'de 2 kat içinde; taslak
hitap %36 (ham) / %38 (tekil), |ΔDP| medyanı 0,05. (a) Ölçüt ön-kayda girer; havuz son tanımla üretildiğinde tutmazsa hitap hücreleri ölçüm yapılmadan
"betimleme, eşleşme zayıf"a iner (test ailesi boşalır; payda 0) · (b) ölçüt girmez; kalite yalnız raporlanır · (c) ölçüt girer, tutmazsa kullanıcıya dönülür
(ölçümden önce). Eğilim **(c)**: kural ölçümden önce işler, ama ailenin tümden boşalması kullanıcının vermesi gereken bir karardır.

**AÇIK-13 — Betimleme kapsamı (Seviye 2).** (a) evren görünümü (381 lemma) + 16 aktör + işlev negatif kontrolü · (b) yalnız aktörler · (c) hiçbiri. Eğilim **(a)**.

**AÇIK-14 — Regresyon kolu (Seviye 2; H1-k2'nin özgün önerisi).** (a) betimleme olarak var (§9.5) · (b) yok. Eğilim **(a)**; lafız / Rab dışdeğerlemedir.

**AÇIK-15 — Aile adı, set adı, aday no (Seviye 2).** Kullanıcı verir (md. 71a). Matematikçi önermez.

### 15.2 Teknik tamamlamalar (toplu onay; yazarın eğilimi metinde uygulandı)
- **T1** Sözcük sınıfı = bölüt çoğunluğu (§3). **T2** DP'de e_s = evrendeki bütün kelimelerin (işlev dahil) sûre payı. **T3** Havuz = durma adımındaki
  bütün bant (en yakın K değil; §6 C1 notu). **T4** Ölçü 2 komşu evreni isim + fiil + PN; merkez kelimeleri çıkarılır; uzunluk üçlüğü kesimleri merkezden bağımsız.
  **T5** Ölçü 3: yalnız sûre içi aralıklar; < 5 aralıkta NaN; NaN havuz lemması K'dan düşer. **T6** Eşitlik merkez aleyhine; kesirli eşik.
  **T7** P = 2000; sd ddof = 0 (gerekçe §11). **T8** Tohum şeması §11 (+1 kaydırmalı, tekillik assert). **T9** Etki Δ = T_m − medyan; GA havuz üzerinden 2.000
  bootstrap. **T10** Kollar tek etkenli (md. 27(14c)); havuz bütün kollarda ana evrenin listesi (§3). **T11** Lafız dışlamalı kolda evren ¬A (H1 kontrolünden fark §5.4).
  **T12** Ölçü 1 tabakası: esma_h14 `TABAKA15` (mora `defter.json`); tekil evrende 6236 üzerinden kurulmuş tabakanın alt kümesi (`h.TABAKA15[ix]`, H1 kontrol
  emsali; mora kesimleri yeniden hesaplanmaz). esma_h14 işlevleri betiğe kopyalandı: esma_h14 `cwd = calisma` düz kurulumu ve 13 girdi SHA assert'iyle içe
  aktarılır (h1_kontrol öyle yapıyor); kopya yolu kurulumu sadeleştirmek için seçildi. Denetçi kopyaların bit eşitliğini sınadı (rapor C9: AST eşit, null dizisi bit eşit).
  **T13** md. 28g'nin ikinci cümlesi K-3'te de uygulanmaz (ana kol geçmezse "desteklenmedi"; U08 md. 66u C2 kararının bu aileye taşınması).
  **T14** K_eff < 59 → "koşulamadı" (§7). **T15** Havuz kuralı tek modülde (`k3_havuz_kural.py`); hedefe ulaşılamazsa havuz betiği durur.

## §16 Sapma ve sonuç kaydı

### 16.1 Sürüm geçmişi (dondurma öncesi; sapma değildir)
- **Sürüm 0 → 1 (2026-12-07; denetim `rapor_K3_onkayit_0.md`, KOŞULLU GEÇER):** K1 AÇIK-11 (eski 10) aritmetiği düzeltildi · K2 §12 ve AÇIK-3 eşli kalibrasyonla
  yeniden yazıldı, (b) Seviye 3 sapma etiketi · K3 §10.2 havuz × h1_kontrol ad kesişimi · K4 §4.5 kararı geri alındı → AÇIK-6; tekilde أَيّ bulundu · K5 AÇIK-4a ·
  K6 `kos_kip` sys.exit, zorunlu parmak listesi, PYTHONHASHSEED, ara dosya, sürüm denetimleri, `parmak_sinama` · C1 §6 notu · C2 AÇIK-12 · C3 §7 / T14 · C4 §9.6
  kol tablosu · C5 §3 · C6 T13 · C7 §12 · C8 §12 + §13.3 · C9 T12 gerekçesi, §11 ddof · C10 `k3_havuz_kural.py` · C11 T12 · C12 §6 · C13 §10.3 · C14 §15 sunuş notu.
  İşlenmeyen: C15 (`anahtar_denetim` farkı K-3 dosyalarından değil; YAPILACAKLAR'a ayrı defter işi — yönetici) · C16 (doğrulama, işlem gerekmiyor).
  AÇIK numaraları değişti: eski 4 → 4b, 6 → 7, 7 → 8, 8 → 9, 9 → 10, 10 → 11, 11 → 13, 12 → 14, 13 → 15; yeni 4a, 6, 12.

### 16.2 Sapma ve sonuç
(boş)
