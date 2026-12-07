# Ön-kayıt — K-3 / H1-k2 birleşik: merkez sırası (lafız, Rab, hitap) üç ölçüde eşleşik rastgele lemmalara göre

## §0 Durum

**Durum:** SÜRÜM 0 — TASLAK (2026-12-07, matematikçi). **DONDURULMADI.** Gerçek veride hiçbir K-3 ölçüsü ve H1 istatistiği hesaplanmadı
(hiçbir merkez, hiçbir havuz lemması için). Yazılan: bu metin, havuz listesi betiği `betikler/k3_havuz.py` → `tablolar/k3_havuz_taslak.json`
(yalnız kovaryat: tür, ayet-varlık v, lemma DP), ölçüm betiği iskeleti `betikler/k3_olcum.py` (yalnız `--yapay` kipte koşuldu) →
`ciktilar/k3/yapay_kalibrasyon.json`.
**Sıra (md. 66–68 usulü):** sürüm 0 → kullanıcıya AÇIK noktalar (§15) → sürüm 1 → denetçi → gerçek veri yükleyici + yapay boru hattı denemesi
→ betik denetimi → dondurma (Seviye 3; parmak izi `tablolar/k3_parmak.json`) → tek koşu (Seviye 3; oturum kotası 1).
**Etiket:** Ekip masası kartı (K-3, kriptolog) + H1-k2 (kriptolog; md. 59, 60a). **Aile 2 dışı**, ayrı aile (md. 71b; payda kuralı md. 58b).
T2'nin 1040 paydasına girmez. Sonuçlar **"Kur'an içi"**dir (md. 53d); kontrol korpusunda tekrarlanmadan "doğrulandı" denmez.
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 53d · 58b · 58c · 59 · 60 (a, b) · 64 · 71 (a, b, g, h, i, j, k, l, m, n, o).
**Kaynak belgeler:** `notlar/KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md` (K-3 kartı, §1.1, §1.3, §3.3) ·
`notlar/EKIP_MASASI.md` (H1-k2 satırı; KART matematikci-1 ve ek) · `notlar/ONKAYIT_h1_kontrol.md` (§3–§6, §9.4–§9.4b) · `notlar/KESIF_h1_sonrasi.md`.
**Öncelik kuralı:** Karar defteri bu taslaktan önce gelir. Karar metninde olmayan her seçim ya §15'te AÇIK olarak ya da §0.1'de yazarın teknik
tamamlaması olarak işaretlidir.

### §0.1 Yazarın teknik tamamlamaları (karar metninde yok; toplu onaya sunulur — §15 T-listesi)
Bu metindeki işlemsel ayrıntıların karar metninde bulunmayanları §15.2'de tek listede (T1–T12). Hiçbiri md. 71'in bir bendini değiştirmez.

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

- **Aile:** K-3/H1-k2 ailesi — Aile 2 dışında ayrı aile (aile adı / set adı / aday no kullanıcı verir: §15 AÇIK-13).
- **Payda: 3 test** (hitap × ölçü 1, 2, 3). Bonferroni eşiği **0,05/3 = 1/60**. Aileler arası düzeltme yok; raporda aile sayısı ve toplam test
  sayısı yazılır (md. 58b). Betimleme hücreleri (lafız, Rab, aktörler, evren, negatif kontrol, bütün kollar) paydaya girmez.
- **Çözünürlük:** sıra testinde en küçük p = 1/(K+1). Taslak havuzda hitap K = 61 (ham) / 63 (tekil) → en küçük p = 1/62 ya da 1/64 < 1/60.
  **Eşiği yalnız r = 0 geçer** (hitap havuzdaki bütün lemmaların kesin üstünde). r = 1 → 2/62 > 1/60. Bu bir tasarım sonucudur; raporda yazılır.
- **Yön zorunlu tek yönlü:** iki yönlü p = 2·min(...) ile en küçük p = 2/62 > 1/60 → iki yönlü test hiçbir sonuçta eşiği geçemez. Her ölçünün
  yönü önceden yazılır (§5; AÇIK-4, AÇIK-5).

## §3 Veri, birim, evren

- **Morfoloji:** `veri/morph.txt` ham (H1 kontrol sürekliliği; `morph_duzeltme.json` uygulanmaz — AÇIK-9). Lemma = bölütün `LEM:` alanı, NFC,
  tam dizge eşitliği; anahtarlar çapa konumundan (`capa(1,1,2)` lafız, `capa(1,2,3)` Rab, `capa(3,26,2)` Allâhümme), elle yazılmaz.
- **Sözcük sınıfı (bölüt çoğunluğu):** PN etiketi → PN; `P` ya da PRON, DEM, REL, T, LOC, COND, INTG, NV, ADDR → işlev; `V` → fiil; öteki → isim.
  (`h1_kontrol.py` DISLA_ETIKET kümesi; KART matematikci-1.)
- **Birim:** kelime (s:a:w). Bir kelimede lemmanın birden çok bölütü tek sayılır. **Ayet-varlık v** = lemmanın en az bir kez geçtiği ayet sayısı.
- **Ayet evreni (AÇIK-2):** ham 6236 ya da tekil 6133 (`nakarat_katmani.json` nakarat3 `rol_ilk == 'tekrar'` 103 ayet çıkar; esma_h14 'ilk').
  Üç ölçü, havuz kovaryatları ve null'lar **aynı** evrende hesaplanır; havuz listesi evrene göre ayrı üretilir (`k3_havuz_taslak.json` iki evreni taşır).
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
uygulanmıştır; bu ön-kayıtta gönderge kolu olarak yalnız betimlemede görünür (AÇIK-8):
- R-k1: Allah dışı gönderge çıkarılır — tablonun kendi duyarlılık notu: `gonderge2` öncelikli (md. 55o ek: 6:76–78 'iddia'), 'allah' ve 'tartismali'
  dışındakiler (sahte_rab 4, efendi 3, iddia 1 + gonderge2 iddia 3 = 11 kelime) çıkar;
- R-k2: R-k1 + 'tartismali' 2 kelime de çıkar (iki yönlü duyarlılığın öteki ucu).
Havuz yalnız ana tanımla kurulur; kollar aynı havuzu kullanır.

### 4.3 Hitap (nidâ kalıbı) — **TANIM DİLBİLİMCİ KARARINA BAĞLI (AÇIK-1)**
Taslak (okuyucu kuralı, `sunum/okuyucu/uret.py` `hitap_kelimeleri`; EKIP_MASASI okuyucu site açık maddesi (1)):
(i) morph'ta VOC bölütü taşıyan her kelime; (ii) o kelimede أَيّ varsa sonraki kelime (münâdâ: ٱلنَّاسُ, ٱلَّذِينَ …); (iii) VOC + بُنَىّ ve sonraki kelimenin
lemması آدَم ise o da (يَٰبَنِىٓ ءَادَمَ). Morph'ta VOC: 361 önek (يَا) + 5 sonek (اللَّهُمَّ'in mîm'i) = 366 bölüt.
Bilinen sınırlar: harfsiz nidâ (ör. رَبَّنَا) VOC'ta yok → kalıp eksik; 5 Allâhümme kelimesi (i) ile kalıba giriyor; يَٰرَبِّ türü kelimeler hem hitap
hem Rab kelimesidir (merkezler örtüşür). Ayet göstergesi H = en az bir hitap kelimesi var. Taslak değerler: n 515 kelime, v 363 (ham) / 362 (tekil).
**Hitap tanımı değişirse havuz yeniden üretilir** (v ve DP değişir); havuz listesi dondurmadan önce son tanımla üretilir.

### 4.4 Aktörler (md. 71o)
`tablolar/aktor_tablosu.json` 61 anahtarından evrende v ≥ 20 olan 16 lemma. Yalnız betimleme; kendi havuzları kurulmaz (§9.3).

### 4.5 Havuz dışı lemmalar (her merkezde)
Lafız, Allâhümme, Rab, 72 esmâ lemması (`esma_suzgec` eşleme mantığı: `esma_listesi.json` + iskelet eşlemesi), 61 aktör, PN ve işlev sınıfı.
Kural seçen lemma elle çıkarılmaz (ör. نَاس hitap havuzundadır; §10 körlük notu).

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
- Ayet × lemma varlık matrisi C'; **merkezin kendi kelimeleri çıkarılır** (lemma merkezde kendi sütunu; hitapta hitap kelimelerinin lemmaları
  yalnız o kelime konumlarında; Rab'da LEM رَبّ kelimeleri).
- D = merkezin ayetlerinde (y = 1) geçen farklı komşu lemma sayısı (derece; ayet içi birlikte-geçiş ağında merkezin komşu sayısı).
- Null: y'nin **hücre içi permütasyonu**, hücre = sûre × uzunluk üçlüğü; uzunluk = ayetin merkez kelimeleri çıkarılmış içerik token sayısı;
  üçlük kesimleri evrenin bütün ayetlerinin içerik token sayısının 1/3 ve 2/3 nicelikleri (merkezden bağımsız, bir kez). Null, merkezin sûre
  dağılımını ve ayet uzunluğu profilini korur → ölçü 2, ölçü 1'den ve uzunluk etkisinden ayrışık.
- **Ana T2 = log(D / ort D_null)**; betimleme z2. Yön: **AÇIK-4** (eğilim üst: merkez daha çok farklı bağlamda).

### 5.3 Ölçü 3 — aralık kümelenmesi
- y = 1 ayetlerinin evren dizisindeki konumları; **yalnız aynı sûre içindeki** ardışık çiftlerin aralıkları g (ayet; g ≥ 1); sûre sınırını aşan aralık sayılmaz.
- Ḡ = ortalama log g. Null: **sûre içi permütasyon** (her sûrede gösterge sayısı sabit, konumlar düzgün rastgele; `tabakali_perm` tabaka = sûre).
- **Ana T3 = ort Ḡ_null − Ḡ** (= geometrik ortalama aralığın null'a oranının logu; büyük = daha kümeli). Betimleme z3 ve kriptolog kartındaki
  Weibull β (Altmann 2009; küresel Poisson null) (AÇIK-5).
- Sûre içi aralık sayısı < 5 ise T3 tanımsız (NaN): havuz lemması o ölçünün K'sından düşer; merkez tanımsızsa hücre "koşulamadı".
- Yön: **üst** (daha kümeli). Sûre sayıları sabit tutulduğu için ölçü 3, ölçü 1'in yerel ölçekteki yinelemesi değildir.

### 5.4 Lafız dışlaması (md. 37, 60a) — her ölçüde nasıl uygulanır (AÇIK-6)
Ana kolda **hiçbir ölçüde dışlama yok** (lafız merkezi dışlamalı tanımlanamaz; md. 60a dışlamanın sırayı değiştirdiğini gösterdi). Dışlamalı kol
(Rab, hitap, havuz, aktörler; lafız hariç): evren = lafız geçmeyen ayetler (¬A), yeniden numaralanmış dizi. Ölçü 1: p_s, n_s, tabaka ¬A ayetleri
üzerinde (H1 kontrolünden fark: orada A ayetleri sıfır olarak permütasyonda kalıyordu; burada evrenden çıkar); ölçü 2: komşu evreninden lafız
çıkar, hücreler ¬A ayetleriyle; ölçü 3: aralıklar ¬A dizisinde. Havuz ana koldaki listedir (sabit).

## §6 Havuz kuralı (md. 71i, j, l, m, n) — `betikler/k3_havuz.py`

- **Tür şartı hiç gevşemez:** lafız → isim (md. 71n), Rab → isim, hitap → isim + fiil.
- **Evren:** isim + fiil, evrende v ≥ 20, §4.5 dışlamaları.
- **DP:** lemma düzeyi Gries DP = ½ Σ_s |o_s − e_s| (o_s: lemmanın kelimelerinin sûre payı; e_s: evrendeki bütün kelimelerin sûre payı; 114 sûre).
  Merkez DP'si merkezin kelime kümesinden (hitapta hitap kelimeleri). |DP_X − DP_m| ≤ **0,10 sabit tavan** (md. 71l). `kok_profil.json` okunmaz.
- **Genişletme:** adım k = 0, 1, 2, …: t_v = 0,25·1,25^k; v bandı log-simetrik v_m/(1 + t_v) ≤ v_X ≤ v_m·(1 + t_v). **Durma:** K ≥ hedef olan ilk k;
  havuz = o adımda banttaki **bütün** lemmalar (K hedefi aşabilir). Hedef: lafız 20, Rab 20, hitap 59 (md. 71j, m).
- Taslak sonuçlar (`tablolar/k3_havuz_taslak.json`, sha256 5efa5f13…; hitap tanımı taslak, AÇIK-1):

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
  DP şartını kademeli okuma (t_dp = min(0,05·1,25^k; 0,10)) aynı k ve K'yı verdi (betikte `alternatif_dp_kademeli`); ayrı karar gerekmez.
- Havuz listesi + betik SHA'sı dondurmada parmak dosyasına girer; donmadan sonra liste değişirse sapma (§14).

## §7 Null ve p tanımı (sıra testi)

- Her hücre (merkez m × ölçü i × kol): p = (r + 1)/(K + 1), r = #{X ∈ havuz_m : T_X ≥ T_m − tol}, tol = 1e-9·max(1, |T_m|) (`h1_kontrol.p_sira` emsali).
  **Eşitlik merkez aleyhine sayılır** (tutucu). K = o ölçüde T'si tanımlı havuz lemması sayısı.
- Karar **kesirli aritmetikle**: p ≤ 1/60 ⇔ 60·(r + 1) ≤ K + 1 (kayan nokta sınırı: K = 59'da 1/60 tam eşik değeridir).
- Null hipotezi (her test için): hitabın T'si ile havuz lemmalarının T'leri değiştirilebilir (merkez, kovaryatları eşleşmiş bir rastgele lemmadan
  farksız). Her T'nin içindeki permütasyon null'u yalnız standartlaştırma içindir; p onlardan alınmaz.
- Monte Carlo: her T, P çekimlik kendi null'undan; MC hatası raporlanır (yapayda MC sd / lemmalar arası sd ≈ %3–7 (P = 300); P = 2000'de ≈ %1–3).

## §8 Karar kuralı ve hüküm dili (md. 66p örnek alındı)

- Eşik 1/60 (§2). Ana kol (kol 0) p ≤ eşik → **"desteklendi"**; geçmezse **"desteklenmedi"**.
- Hüküm cümleleri (ölçü i için):
  - geçerse: "Hitap, [ölçü i adı]'nda tür, ayet-varlık ve DP bakımından eşleştirilmiş K lemmanın hepsinden yüksek (Kur'an içi; kontrol korpusunda sınanmadı)."
  - geçmezse: "Hitap, [ölçü i adı]'nda eşleşik rastgele lemmalardan ayırt edilemedi." ("Eşdeğer", "merkez değil" denmez.)
- **Kırılgan (md. 27(14), 28g; 66p):** ana kol geçip bir **duyarlılık** kolunda (AÇIK-7) eşik kaybolursa ya da T_m − medyan(T_havuz) işaret
  değiştirirse "kırılgan". Betimleme kolları tetiklemez. md. 28g'nin ikinci cümlesi uygulanmaz (ana kol geçmezse "desteklenmedi"; U08 66u C2 emsali).
- **Lafız, Rab:** hüküm cümlesi YOK. Rapor satırı: "betimleme, eşleşme zayıf (medyan v oranı …); sıra r / K; [ölçü 1:] doğrulayıcı değil".
- **Etki büyüklüğü (her hücre):** Δ = T_m − medyan(T_havuz); standart etki (T_m − ort)/sd(havuz); merkezin havuz içindeki yüzdelik sırası.
  **%95 GA:** Δ için havuz lemmaları üzerinden 2.000 bootstrap (yüzdelik; tohum §11). Raporda etki + GA + p (+ eşik) birlikte; "anlamlı" tek başına kullanılmaz.
- Aile içi bağımlılık: üç ölçü aynı ayet göstergesinden türer; ölçü 2 ve 3'ün null'ları sûre dağılımını sabit tuttuğundan ölçü 1'den kısmen ayrışıktır,
  yine de üç p bağımsız kanıt sayılmaz.

## §9 Betimleme kollarının raporlama biçimi (payda dışı)

1. **Merkez × ölçü tablosu (kol 0):** her merkez (hitap, lafız, Rab) için T_m, havuz medyanı ve çeyrekler arası, r / K, p (lafız/Rab "betimleme"), Δ ve GA,
   havuz kalite satırı (medyan v oranı, 2 kat içinde sayısı, |ΔDP| medyanı).
2. **Evren görünümü (K-3'ün okuyucu katmanı):** evrendeki bütün isim + fiil (v ≥ 20) lemmaların T dağılımı; merkezlerin ve aktörlerin bu dağılımdaki yüzdelik
   sırası. p yok (AÇIK-11).
3. **Aktörler (16):** T değerleri ve evren yüzdeliği; kendi havuzları yok, p yok.
4. **Negatif kontrol (kriptolog K-3 (3)):** v ≥ 20 işlev lemmalarının T değerleri (ölçü sözcüğün anlamını mı ölçüyor sorusu); p yok (AÇIK-11).
5. **Regresyon kolu (H1-k2'nin özgün önerisi; H1 kontrol kol 5 emsali):** evrende T ~ log v + log(n/v) + sınıf (isim/fiil), ağırlıksız EKK;
   merkezin artığının birini-dışarıda-bırak artıkları içindeki sırası; p_reg betimleme (AÇIK-12). Lafız ve Rab dışdeğerlemedir (destek yok) → raporda yazılır.
6. **Rab gönderge kolları** R-k1, R-k2 (§4.2). **Lafız dışlamalı kol** (§5.4). **Öteki evren kolu** (AÇIK-2) ve **ölçü varyantları** (ρ̂, z1, z2, z3, Weibull β).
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
ve lafız × ölçü 1 hücreleri doğrulayıcı değil.** ناس hitap havuzundadır (kural seçti; §4.5) ve ölçü 1'e yakın H1 ölçüsünde Rab'ın üstünde olduğu biliniyor;
hitap × ölçü 1 testinin havuzunda bir lemmanın değeri dolaylı olarak biliniyor demektir (ρ̂, tekil, lafız dışlamalı tanımla; c² ve bu evren tanımıyla değil).

**10.3 Kriptolog §3.3:** envanter sırasında VOC bölüt sayısı (366), defter alanlarının doluluk sayıları, `ar_saf` tek-harf sıklıkları, `fs`, `ilt_yon`, `edim`
marjinalleri görüldü. K-3 ölçülerine dokunan yalnız VOC sayısıdır (hitap büyüklüğü). Lafızdan lafza aralıklar `notlar/ARALIK_OKUMASI.md`'de (adaylar
1023–1036, null'suz) daha önce incelenmiştir → **lafız × ölçü 3 hücresi de körlük kısmen bozuk** (bu taslağın yazarı o belgeyi okumadı).

**10.4 Matematikçi kartlarında ekrana düşenler (KART matematikci-1 §6, ek):** `kok_profil.json` kök DP'si okundu, ekrana أله 0,268 ve سمو düştü (`cv` alanı
OKUNMADI). Merkez kovaryatları (n, v) yazıldı. Eşleşme kalite tabloları (|ΔDP| medyan / %90) yazıldı; merkezlerin lemma DP'si hesaplandı, yazılmadı.
DP ölçü 1'in yakın akrabasıdır: havuz kuralı merkez DP'sini (eşleştirme için) kullanır — tasarım gereği (md. 71i itiraz kaydı).

**10.5 Bu taslağın yazarı (2026-12-07):** KARARLAR md. 53d, 58–71 (U08 koşu sonuçları md. 70 dahil; K-3 ile ilgisiz), ONKAYIT_h1_kontrol, KESIF, kriptolog raporu
§0–§1.3 ve §3, EKIP_MASASI okundu. `k3_havuz.py` koşuldu; ekrana yalnız havuz büyüklükleri, adım sayıları, v bandı, medyan v oranı, 2 kat içinde sayısı,
sınıf dağılımı ve tek bir üyelik sorgusu (ناس hitap havuzunda: evet) düştü. Merkez DP'leri ekrana / dosyaya yazılmadı. Gerçek veride hiçbir K-3 ölçüsü,
H1 istatistiği, `kok_profil.json` alanı okunmadı / hesaplanmadı. `k3_olcum.py` yalnız sentetik derlemde koştu (Kur'an verisi okumaz).

## §11 Tohumlar, P, ortam

- Ölçüm tohumu: `numpy.random.default_rng([20261207, 71, ölçü, kol + 1, j + 1])`; ölçü ∈ {1, 2, 3}; j: 0 lafız, 1 Rab, 2 hitap, 10 + i evren lemması
  (i = evren listesinde NFC `sorted()` sırası; havuz lemmaları evren indeksini taşır → her lemmanın T'si kol başına bir kez), 1000 + i aktör, 2000 + i işlev
  lemması. +1 kaydırmaları numpy `SeedSequence`'in sondaki sıfırları yok saymasına karşı; betik tohum tekilliğini assert eder (U08 66u C10 emsali).
- Bootstrap GA: `default_rng([20261207, 71, 9000 + ölçü, kol + 1, j + 1])`.
- **P = 2000** çekim / gösterge / ölçü / kol (T1–T3 hepsi). `PYTHONHASHSEED=0`. Sürümler: Python 3.13.18, numpy 2.5.3, scipy 1.18.1 (dondurmada assert).
- Yapay kip tohumları: derlem `[20261207, 71, 900, d]`, etki `[.., 950, d]`, ölçüler `[.., ölçü, 0, j]`.

## §12 Yapay kalibrasyon (`ciktilar/k3/yapay_kalibrasyon.json`)

Yalnız sentetik derlem (Kur'an verisi okunmadı): 3 derlem × ~6.200 ayet, 114 "sûre", 3.000 lemma; lemma oranı = Zipf taban × sûre çarpanı
Gamma(a_l) × blok çarpanı Gamma(b_l) (ortalama blok 6 ayet); a_l, b_l sıklıktan **bağımsız** → null altında merkez ile havuz değiştirilebilir. Her derlemde
v ≥ 20 olan her lemma (402–424) bir kez merkez sayıldı, havuzu §6 kuralıyla (hedef 59, DP tavanı 0,10) kuruldu, sıra p'si hesaplandı. P = 300.
"Üst uç" = havuz medyan v oranı ≤ 0,6 olan merkezler (gerçek hitap 0,41; lafız 0,13; Rab 0,27). GA: Wilson %95.

**Null altında ret oranı** (nominal: 0,05 ve eşik 1/60 = 0,0167):

| Merkez kümesi | n | T1 = c² | ρ̂ | T2 | T3 |
|---|---|---|---|---|---|
| bütün merkezler, α = 0,05 | 1193 | 0,034 [0,025–0,045] | 0,045 | 0,040 | **0,113** [0,096–0,132] |
| bütün merkezler, eşik | 1193 | 0,010 | 0,014 | 0,013 | **0,078** |
| üst uç, α = 0,05 | 76 | **0,092** [0,045–0,178] | **0,289** [0,20–0,40] | 0,000 [0–0,048] | 0,000 [0–0,048] |
| üst uç, eşik | 76 | 0,026 [0,007–0,091] | **0,079** | 0,000 | 0,000 |
| üst uç, havuzda DP şartı YOK (tanı), α = 0,05 | 46 | 0,022 | 0,109 | 0,000 | 0,022 |

Okuma:
1. **ρ̂ (H1 kontrol ölçüsü) üst uç merkezde sıklığı ölçer:** α = 0,05'te ret %29 (nominalin ~6 katı). c² (T1) bundan çok daha iyidir → AÇIK-3 eğilimi.
2. **T1'de kalan şişme DP eşleşmesinden geliyor:** aynı merkezlerde DP şartı kaldırılınca ret 0,092 → 0,022. Mekanizma (KART matematikci-1 md. 71i itirazının
   nicel karşılığı): seyrek lemmanın DP'si örnekleme gürültüsüyle şişer; merkezin DP'sine eşlenen seyrek havuz lemmalarının **gerçek** türdeşsizliği daha
   düşüktür → merkez üstte çıkar. Örneklem küçük (n = 76; GA geniş), ama yön tutarlı (3 derlemin üçünde). → AÇIK-3.
3. T2 ve T3 üst uç merkezde **tutucu** (ret 0): sıklık arttıkça ayet-varlık doyar, göreli kümelenme / bağlam çeşitliliği düşer. Hitap testinde birinci tür hata
   şişmez, güç kaybedilir. T3 bütün merkezlerde (çoğu havuzunun alt / orta ucunda) **liberal** (0,113): T3'ün sıklıkla azalan bir mekanik bileşeni var →
   ölçü 3 sonuçları her zaman havuzdaki konumla (medyan v oranı) birlikte okunur; lafız ve Rab (üst uç) için yön tutucudur.
4. MC hatası (P = 300): MC sd / lemmalar arası sd = T1 0,03–0,05 · T2 0,04–0,07 · T3 0,04–0,06. P = 2000'de ≈ 1/2,6'sı.

**Güç** (üst uç merkezler, v sabit tutularak etki gömüldü, eşik 1/60, n = 63–71):

| Gömülen etki (taşınan geçiş payı f) | T1 | T2 | T3 |
|---|---|---|---|
| ölçü 1: geçişler en yüksek oranlı 10 sûreye; f = 0,10 / 0,25 / 0,50 | 0,11 / **0,52** / **0,87** | 0 / 0 / 0 | 0 / 0 / 0 |
| ölçü 2: aynı hücrede en çok yeni komşu getiren ayete; f = 0,10 / 0,25 / 0,50 | 0,03 / 0,01 / 0,03 | 0,20 / **0,82** / **0,96** | 0 / 0 / 0 |
| ölçü 3: aynı sûrede başka geçişin hemen ardına; f = 0,10 / 0,25 / 0,50 | 0,03 / 0,03 / 0,03 | 0 / 0 / 0 | 0 / 0,16 / **0,72** |

Ölçüler birbirine sızmıyor (köşegen dışı ≤ 0,03). Ölçü 3'ün gücü en düşük: yerel kümelenmenin ancak yarısı yeniden düzenlenince %72. Etkiler yapaydır;
gerçek metinde hangi büyüklüğün beklendiğini göstermez. Sentetik derlemde merkezler lemmadır (hitap bir kalıptır); lafız ve Rab'ın aşırı üst ucu
(v oranı 0,13 / 0,27) sentetikte az temsil edildi (sentetik en yüksek v 712).

## §13 Parmak izi, dondurma, koşu düzeni (md. 67b, 68 usulü)

1. Sürüm 1 (AÇIK'lar kapandıktan sonra) → denetçi (metin + havuz betiği; hitap tanımı dilbilimci kararıyla).
2. `k3_havuz.py` son tanımlarla yeniden koşulur; `k3_havuz_taslak.json` → `tablolar/k3_havuz.json` (taslak adı değişir).
3. `k3_olcum.py` gerçek veri yükleyici yazılır; `--yapay` kipine **karıştırılmış gerçek iskelet** denemesi eklenir (h1_kontrol §8.3 emsali: göstergeler tabaka
   içinde ayrı ayrı karıştırılır; K, kelime adı, değer basılmaz) → betik denetimi.
4. **Dondurma (Seviye 3):** `tablolar/k3_parmak.json` = {`dosyalar`: {yol: sha256}, `numpy`}; içerik: `notlar/ONKAYIT_K3_H1k2.md`, `betikler/k3_havuz.py`,
   `tablolar/k3_havuz.json`, `betikler/k3_olcum.py`, `veri/morph.txt`, `tablolar/rab_gonderge.json`, `tablolar/esma_listesi.json`, `tablolar/aktor_tablosu.json`,
   `tablolar/nakarat_katmani.json`, `ciktilar/defter.json` (mora → tabaka), hitap el listesi (AÇIK-1 (b) seçilirse). Parmak dosyasının SHA'sı KARARLAR'a.
5. **Tek koşu (Seviye 3):** `K3_KOSU_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/k3_olcum.py --kos` (depo kökünden). `kos_kip()` parmak dosyasındaki bütün
   SHA'ları ve numpy sürümünü denetler, `ciktilar/k3/k3_sonuc.json` varsa durur. Ana sonuç ekrana basılmadan önce `ciktilar/k3/k3_ara.json` yazılır.
6. Koşu sonrası bağımsız denetim; sonuç §16'ya eklenir, §1–§15 değişmez.

## §14 Sapma usulü
Dondurmadan sonra bu metin, havuz listesi ve betikler değişmez. Her değişiklik: (i) gerekçe, (ii) sonucun görülüp görülmediği, (iii) etkilenen hücreler ile
§16'ya "sapma" olarak yazılır; Seviye 3 kullanıcı kararı (md. 58c). Sonuç görüldükten sonra yapılan değişiklik ana hükmü değiştirmez; yalnız betimleme
kolu olarak raporlanır.

## §15 AÇIK NOKTALAR (sürüm 0)

### 15.1 Kullanıcıya tek tek (Seviye 2; dondurma kararları Seviye 3)

Her madde: seçenekler · matematikçi eğilimi · gerekiyorsa örnek. Önceki karar arandı (md. 37, 54c, 55o, 60, 64, 71); bulunamayanlar burada.

**AÇIK-1 — Hitap merkezinin tanımı (dilbilimci kararı; matematikçi karar vermez).** (a) Okuyucu kuralı aynen (VOC + أَيّ sonrası + يَٰبَنِىٓ ءَادَمَ; 5 Allâhümme
kelimesi VOC soneki yüzünden içeride; harfsiz nidâ yok) · (b) (a) + dilbilimcinin harfsiz nidâ el listesi (ör. 2:286 رَبَّنَا لَا تُؤَاخِذْنَآ "Rabbimiz, bizi sorumlu
tutma"); Rab ile örtüşme büyür, el listesi parmak izine girer · (c) (a) − Allâhümme (3:26 قُلِ ٱللَّهُمَّ مَٰلِكَ ٱلْمُلْكِ "De ki: Allah'ım, mülkün sahibi!").
Matematik notu: her seçenek v ve DP'yi değiştirir → havuz yeniden üretilir; (b) el listesi tek kodlayıcılıysa güvenilirlik (κ) şartı (EKIP_MASASI kozmolog notu).

**AÇIK-2 — Ayet evreni.** (a) tekil 6133 ana, ham 6236 duyarlılık · (b) ham ana, tekil duyarlılık · (c) ham ana, tekil yalnız betimleme. Eğilim **(a)**: H1 / H1-k2
sürekliliği; nakarat tekrarları ölçü 3'ü (bitişik aralık) ve Rab'ı mekanik etkiler — ör. 55:13 فَبِأَىِّ ءَالَآءِ رَبِّكُمَا تُكَذِّبَانِ "O hâlde Rabbinizin hangi
nimetlerini yalanlarsınız?" (tekil evren Rab'ın v'sini 866 → 822 indirir). Hitap havuzu: (a) K = 63, (b) K = 61.

**AÇIK-3 — Ölçü 1'in standardı ve DP eşleşmesi (yapay kalibrasyon §12).** (a) T1 = c² ana; havuz md. 71l aynen (DP ≤ 0,10); kalibrasyon bulgusu hüküm cümlesine
uyarı olarak eklenir ("yapayda üst uç merkezde ret ≈ 0,09 / α 0,05") · (b) T1 = c² ana; **yalnız ölçü 1 hücresinde** havuzun DP şartı kalkar (aynı v adımı;
hitap: k = 11, ×3,9, K = 62 tekil / 63 ham, medyan v oranı 0,45); ölçü 2 ve 3 md. 71l havuzunu kullanır — md. 71l'den sapma, Seviye 3 · (c) ρ̂ ana (H1
kontrol sürekliliği; yapayda ret 0,29 — önerilmez). Eğilim **(b)**: DP ölçü 1'in akrabasıdır; eşleştirme gürültülü DP üzerinden testi liberal yapıyor.

**AÇIK-4 — Ölçü 2'nin yönü.** (a) üst: merkez daha çok farklı bağlamda (kriptolog K-3 "merkezlilik") · (b) alt: merkez kalıplaşmış bağlamda (ör. 2:21 يَٰٓأَيُّهَا ٱلنَّاسُ
ٱعْبُدُوا۟ رَبَّكُمُ "Ey insanlar! Rabbinize kulluk edin" türü tekrar eden dizgeler) · (c) ölçü 2 betimlemeye iner, aile 2 test (eşik 0,025, K ≥ 39). İki yönlü
mümkün değil (§2). Eğilim **(a)** (kartın sorusu); hitabın kalıp oluşu (b) yönünü de akla getiriyor — "ayırt edilemedi" sonucu (a) yönünde bilgi taşır, (b) yönünde taşımaz.

**AÇIK-5 — Ölçü 3'ün tanımı ve null'u.** (a) T3 (sûre içi log-aralık, sûre içi permütasyon) ana; kriptolog kartındaki Weibull β (küresel Poisson) betimleme ·
(b) Weibull β + küresel null ana (sûre dağılımını sabit tutmaz → ölçü 1 ile örtüşür) · (c) ikisi ana (m = 4, eşik 0,0125, K ≥ 79 gerekir; hitap tavan
altında en çok 62–64 → olanaksız). Eğilim **(a)**. Yön üst (daha kümeli).

**AÇIK-6 — Lafız dışlaması (md. 71j ile düşen soru yeniden).** (a) Ana kolda hiçbir ölçüde yok; dışlamalı kol (evren ¬A, §5.4) betimleme · (b) ana kolda yok;
dışlamalı kol duyarlılık (kırılgan tetikler) · (c) ana kolda var (H1 kontrol gibi; lafız merkezi o zaman tanımsız). Eğilim **(a)**: dışlama hitap ayetlerinin büyük
bir kısmını düşürür (يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ ٱتَّقُوا۟ ٱللَّهَ türü), merkezin kendisini değiştirir; md. 60a.

**AÇIK-7 — "Kırılgan"ı tetikleyen duyarlılık kolları.** (a) yalnız öteki evren kolu (AÇIK-2) · (b) evren + morfoloji düzeltme kolu · (c) hiçbiri (bütün kollar
betimleme). Eğilim **(a)**.

**AÇIK-8 — Rab tanımı (md. 64 tablo aynen).** (a) ana 975 kelime; R-k1 (Allah dışı 11 çıkar, `gonderge2` öncelikli) ve R-k2 (+ tartışmalı 2) betimleme ·
(b) ana R-k1 (havuz yeniden) · (c) yalnız ana, kol yok. Eğilim **(a)** (Rab zaten betimleme; tablonun kendi notu). Örnek: 12:42 ٱذْكُرْنِى عِندَ رَبِّكَ "beni efendinin yanında an".

**AÇIK-9 — Morfoloji tabanı.** (a) ham `morph.txt` (H1 sürekliliği) · (b) `morph_duzeltme.json` üst katmanı (30 kayıt; lemmayı değiştiren yalnız 4:105 رَأَى → أَرَى).
Eğilim **(a)**; fark 1 kelime.

**AÇIK-10 — Hitap testinin çözünürlüğü (bilgi + onay).** K = 61–63'te eşiği yalnız r = 0 geçer (§2). (a) Kabul · (b) hitap hedefi tavan altındaki en büyük K'ya
çıkarılır (62 / 64; kazanç yok) · (c) aile 2 ölçüye iner (eşik 0,025; r ≤ 1 geçer). Eğilim **(a)**.

**AÇIK-11 — Betimleme kapsamı.** (a) evren görünümü (381 lemma) + 16 aktör + işlev negatif kontrolü · (b) yalnız aktörler · (c) hiçbiri. Eğilim **(a)** (K-3'ün
"merkez bir dağılımda konumdur" fikrinin kendisi; maliyet yalnız hesap süresi).

**AÇIK-12 — Regresyon kolu (H1-k2'nin özgün önerisi).** (a) betimleme olarak var (§9.5) · (b) yok. Eğilim **(a)**; lafız / Rab dışdeğerlemedir, raporda yazılır.

**AÇIK-13 — Aile adı, set adı, aday no.** Kullanıcı verir (md. 71a). Matematikçi önermez.

### 15.2 Teknik tamamlamalar (toplu onay; yazarın eğilimi metinde uygulandı)
- **T1** Sözcük sınıfı = bölüt çoğunluğu (§3). **T2** DP'de e_s = evrendeki bütün kelimelerin (işlev dahil) sûre payı. **T3** Havuz = durma adımındaki
  bütün bant (en yakın K değil). **T4** Ölçü 2 komşu evreni isim + fiil + PN; merkez kelimeleri çıkarılır; uzunluk üçlüğü kesimleri merkezden bağımsız.
  **T5** Ölçü 3: yalnız sûre içi aralıklar; < 5 aralıkta NaN; NaN havuz lemması K'dan düşer. **T6** Eşitlik merkez aleyhine; kesirli eşik.
  **T7** P = 2000; sd ddof = 0. **T8** Tohum şeması §11 (+1 kaydırmalı, tekillik assert). **T9** Etki Δ = T_m − medyan; GA havuz üzerinden 2.000
  bootstrap. **T10** Kollar tek etkenli (md. 27(14c)); havuz kollarda sabit. **T11** Lafız dışlamalı kolda evren ¬A (H1 kontrolünden fark §5.4).
  **T12** Ölçü 1 tabakası: esma_h14 `TABAKA15` (mora `defter.json`); tekil evrende o evrenin ayetleriyle; esma_h14 işlevleri betiğe kopyalanır,
  denetçi yapay girdide bit eşitliğini sınar (esma_h14 `cwd = calisma` ve SHA assert'leri nedeniyle içe aktarılmaz).

## §16 Sapma ve sonuç kaydı
(boş — sürüm 0)
