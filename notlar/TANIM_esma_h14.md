# TANIM — esmâ ön-kaydı H1, H2a, H2b, H3, H4: tek parça birleşik tanım (sürüm 2, 2026-12-05)

**Statü.** Bu belge `notlar/ONKAYIT_esma_katmanlari.md` §3-§6 (dondurulmuş, 2026-09-28) ile §8.14-1 … §8.14-21'in (2026-12-05) GEÇERLİ SON DEĞERLERİNİN tek yerde toplanmış hâlidir. Yeni karar içermez; her satırın dayanağı parantez içinde gösterilir (§ = ön-kayıt; md. = `KARARLAR_okuma_sonu.md`). Çelişki olursa kullanıcı kararı (karar defteri) esastır ve bu belge düzeltilir. Betikler bu belgeye karşı yazılır ve bağımsız denetçi betikleri bu belgeye karşı okur. Ön-kayıttan SAPMA olan satırlar **[SAPMA]** ile işaretlidir.

## 0. Kaynaklar (betik başında SHA-256 assert edilir)

| dosya | SHA-256 |
|---|---|
| `morph.txt` (morfoloji) | `742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f` |
| `defter.json` ('mora', 'nakarat3', 'nakarat2' alanları) | `b856c3cf6cdb5bc2b469975ac941ae8133ea3ef5c9bb810509794884a830d910` |
| `esma_el.py` (KARAR: el kararları — ANA 'ilahi' tanımı) | `de06fda2d83dd1f6e6be1c118ad774bff7174b6cd29d9c6fb7f00e035fa111c4` |
| `esma_listesi.json` (72 lemma) | `19fb1b12d6745b1c75c14d3411e4c2037b9fac84bc9794885c1b4dfd7e2aca1e` |
| `esma_ton.json` (ton tablosu) | `1e01912d59e48990bda16dd7e9e4f850b301033053d080a47798c2dc3bf3c1f0` |
| `esma_suzgec.py` (dondurulmuş süzgeç; e_suzgec kolu `karar()` ile üretilir) | `34cf557dc296ec96a6bf7cef69e37874d9012aafbf25a75d1394330c33d8bc65` |
| `nakarat_katmani.json` | `e77b7c407f5dc31a16b55f17b23a5a9adbd177e1df075fbf02dd32572acbd1f2` |
| `esma_alt_sinif.json` (90 token) | `c3cf06f070ea1a89c20b931e74da0bb96d06bcfdd7f6ea62f6b09090d780adcd` |
| `dikey_oku.py` · `kuran_akis.py` | `b4cea95e7d02112136ebd223f4467fb02e730d9fb93f7262f8f490be86b3c323` · `afcc699d603d57f48394d573419c5f1883effc1a32c1691ec9857b72460f3683` |
| `kok_anlam_tablosu.json` · `kok_anlam_istisna.json` | `235af8340951bd00e65a5ad608d457368e70a388123f5962053eca897767512f` · `d0076edad835e1b6085d119c3695881bc6600e3c890ae66c0f46588b4342a7bc` |
| `ciktilar/aday435_kapi.json` (bantlar) | `683663fe7a46db730bdbb19a11dd3d1f2dcb468af70ed053dbeb3f300de8e521` |

OKUNMAZ (assert): `esma_kayit.json`'ın `muhur`, `cift`, `ton`, `bant`, `_profil_*` alanları; `/tmp` altındaki denetim ara dosyaları (§8.14-4, §8.14-13).

## 1. Veri ve ayet düzeyi etiketler

1. **Ayetler.** 6236 ayet; 1:1 dahil, öteki 112 besmele sayılmaz (§3; §8.14-15). Dipnot metni: "Fâtiha 1:1 (besmele) ön-kayıt §3 gereği ayet olarak sayıldı: A sınıfı, mühürlü (rahmân + rahîm). Öteki 112 besmele sayılmadı."
2. **Tekilleştirme (ana analiz).** `nakarat_katmani.json` → `nakarat3` → `rol_ilk == 'tekrar'` olan 103 ayet çıkar; kalan 6133 ayet (§8.14-1a; md. 28b). Kural: 'tam' türü kalıbı sûrede daha önce herhangi bir türde geçmiş ayet tekrardır.
3. **Mora bandı.** `defter.json` 'mora'; bantlar ≤27 · 28-47 · 48-67 · 68-99 · ≥100; tam korpusta 1248 / 1321 / 1196 / 1240 / 1231 (assert) (§8.14-2).
4. **Konum dilimi.** ceil(3·i / n); i mushaf ayet numarası, n sûrenin TAM ayet sayısı; bütün kollarda aynı (§8.14-3).
5. **'İlahi' token (ana tanım e_el).** Esmâ tokeni = `esma_suzgec.tokenlar()` (N bölütü, lemması 72'lik sette; D2 eşlemesi); ilâhî = `esma_el.KARAR[anahtar] == 'ilahi'`. 2203 token: ilâhî 1063, değil 1140 (assert) (§8.7, §8.8).
6. **Bayraklar ve sınıf (§4.1).** a = ayette lemması Allah lafzı olan N bölütü var (Allâhümme lemması a'ya GİRMEZ; §8.14-5); r = lemması Rab olan N bölütü var (yalnız lemma; çoğul dahil); e = ayette en az bir ilâhî esmâ tokeni var. Sınıf: a∧r → AR; a → A; r → R; e → E; yoksa 0. Tekil veride A 1618 · R 629 · AR 193 · E 134 · 0 3559 (assert).
7. **İçerik bölütü.** POS = N ve (ROOT var ya da PN) ve şu yedi etiketten hiçbiri yok: PRON, DEM, REL, T, LOC, COND, INTG (§8.14-17l).
8. **Mühür.** Ayetin VARSA EN ÇOK son üç içerik bölütünden en az biri ilâhî esmâ tokeniyse ayet mühürlüdür (§8.14-4). Tam korpusta 636, tekil 629 (assert).
9. **Mühür tonu (§4.3).** Yalnız penceredeki İLÂHÎ tokenların lemmalarının `esma_ton.json` tonlarından (ton tablosunun anahtarları, esmâ listesiyle aynı kuralla — NFC, yoksa harekesiz eşitlik; D2 — korpus lemmalarına bağlanır; 72 lemmanın hepsinin tonu vardır, 'eksik' = 0): tek gerçek ton (cemâl / denge / celâl) → o ton; iki farklı gerçek ton → 'karma'; gerçek ton + 'belirsiz' lemma → gerçek ton (`ton_kismi` işareti); yalnız 'belirsiz' lemmalar → 'belirsiz'. Tam korpusta cemâl 187 · denge 274 · celâl 122 · karma 47 · belirsiz 6 (assert).
10. **Kavram tokenı ve bant (§4.4; §8.12; §8.14-8).** Çözücü kapı testindekiyle aynıdır (`dikey_oku._akis`, `_hedef_indeksler`; ad Arapça ise kök, değilse kavram adı; yalnız `_MESAFE` tanımlı köklü kelimeler). Beş kavram ve bantları `aday435_kapi.json`'dan (`anlamli == true`): hüküm = merkez; ilim, hidâyet, 'abd kökü = orta; Rab = çeper. Ayetin bandı = ayetteki kavram tokenlarının en çok düştüğü bant; eşitlikte merkez > orta > çeper önceliği. Kavram tokeni olmayan ayet BANTSIZ. İlâhî esmâ tokenleri kavram tokeni sayılır (md. 27 (9c)).

## 2. Ortak kurallar

1. **Testler.** H1, H2a, H2b, H3, H4 — beş test **[SAPMA: §5-§6 dört test der]** (§8.14-17a, b).
2. **Eşikler.** Yerel 0,05 / 5 = 0,01. Global payda 1040 (1034 numaralı aday + beş test + H-e1), global eşik 0,05 / 1040 = 0,0000481; payda küçültülemez (§8.14-12; §8.14-17b). §5 Notu tetiklenip H2 tek oranla koşulsa da eşikler değişmez (§8.14-18b).
3. **p.** p = (#{null ≥ gözlenen} + 1) / (P + 1); eşitlik 1e-9 göreli toleransla (`null >= gözlenen − 1e-9·max(1, |gözlenen|)`); beş test de 'büyük' yönünde tek yönlü. H2a, H2b, H3 için iki yönlü p = min(1, 2·min(p_büyük, p_küçük)) ayrıca raporlanır (§8.14-17f).
4. **Permütasyon.** Ana analiz P = 420.000 **[SAPMA: §5 10.000 / 1.000; yalnız artış]**; kollar P = 20.000 (§8.14-10; §8.14-18e).
5. **Tohum.** `numpy.random.default_rng([20261205, T, K])`; T: H1 = 1, H2 (H2a + H2b ortak; birleşik H2 de) = 2, H3 = 3, H4 = 4; K: ana = 0, tekrarlar dahil = 1, nakarat2 = 2, e_oto = 3, e_suzgec = 4, belirsiz → denge = 5, son geçiş = 6, alt sınıf = 7, H3 örtüşme kolları = 11 / 12 / 13, H4 kısa sûreler = 21 (§8.14-18f).
6. **Etki büyüklüğü.** H1 gözlenen / null ortalaması; H2 ln(OR); H3 fark; H4 gözlenen − null ortalaması. Her testte null dağılımının %2,5 ve %97,5'i raporlanır (§8.14-10).
7. **Etkinin işareti.** H2: ln(OR)'nin işareti; H3: farkın işareti; H1, H4: (gözlenen − null ortalaması)'nın işareti (§8.14-17i).
8. **Hüküm (§8.14-17c).** Test başına: p ≤ global eşik → 'desteklendi'; global eşik < p ≤ 0,01 → 'yerel düzeyde; global eşiği geçemedi'; p > 0,01 → 'desteklenmedi'. **H2'nin hükmü** = H2a ve H2b'den ZAYIF olanın düzeyi: ikisi de global → 'desteklendi'; ikisi de en az yerel → 'yerel düzeyde'; yalnız biri en az yerel → 'kısmen: yalnız celâl (ya da denge) kolu'; hiçbiri → 'desteklenmedi' (md. 30 K1; md. 31a). H2a ve H2b aynı cemâl grubunu kullanır, bağımsız değildir; ikisi birlikte anlamlı çıksa da iki ayrı kanıt sayılmaz. **H3 hüküm almaz [SAPMA]**: p ve etki raporlanır, 'desteklendi' kurulmaz; test sayısındaki ve paydadaki yeri korunur (§8.14-17d). **H2a ve H2b de hüküm ALMAZ [SAPMA] (md. 33; §8.14-21):** körlük ihlali (§8.14-20, -20a) nedeniyle H2 koşulur, p ve etki raporlanır, 'desteklendi' kurulmaz; yukarıdaki "H2'nin hükmü" kuralı yalnız betimleme düzeyi olarak raporlanır; test sayısındaki (5) ve paydadaki (1040) yeri korunur. **Doğrulayıcı hüküm alan testler yalnız H1 ve H4'tür.**

## 3. H1 — R sınıfının sûrelere dağılımı

- Veri: tekil 6133 ayet. Sûre s için n_s = ayet sayısı, k_s = R sınıfı ayet sayısı (yalnız R; AR değil), p_s = k_s / n_s; p̄ = Σ k_s / Σ n_s.
- İstatistik: V = Σ n_s (p_s − p̄)² / Σ n_s (§8.14-6; §8.14-17g).
- Null: R göstergesi (R / değil), tekil ayetler arasında, (mora bandı × konum dilimi) = 15 tabaka içinde karıştırılır; sûre üyeliği sabit (§5 H1).
- Sonuç cümlesinde zorunlu: "kontrol korpusu olmadan olumlu sonuç yalnız sûreler arası değişkenlik olarak okunur" (§8.14-9; §8.14-17g).

## 4. H2a ve H2b — mühür tonu × sınıf

- **Havuz:** tekil veride mühürlü, tonu cemâl / denge / celâl (saf; `ton_kismi` dahil) VE sınıfı A ya da R olan ayetler. Dışarıda (sayıları raporlanır): karma, belirsiz, eksik tonlu mühürler; AR, E, 0 sınıfı (§8.14-7; §8.14-18c).
- **H2a tablosu:** havuzun celâl ve cemâl ayetleri × (A, R). **H2b tablosu:** denge ve cemâl ayetleri × (A, R). OR = [(X, A) + 0,5]·[(cemâl, R) + 0,5] / ([(X, R) + 0,5]·[(cemâl, A) + 0,5]), X = celâl (H2a) ya da denge (H2b); istatistik ln(OR) (§8.14-17a) **[SAPMA: §5 tek istatistik sayar]**.
- **Null:** havuzdaki ayetlerin ton etiketi (üç ton birlikte) sûre içinde karıştırılır; sınıf sabit; H2a ve H2b AYNI karıştırmadan hesaplanır (tek akış, T = 2). Karıştırmada denge alan ayet H2a tablosunun dışında kalır (tablo toplamı permütasyona göre değişir) (md. 30 K3).
- **§5 Notu:** ANA analizin gözlenen H2a ve H2b tablolarının (0,5 eklenmeden) sekiz hücresinden biri < 5 ise ana analiz ve BÜTÜN kollar tek birleşik oranla koşulur: X = celâl ∪ denge; hüküm tek test üzerinden; eşikler değişmez. Değilse hepsi H2a / H2b ile; bir kolda hücre < 5 olursa "küçük hücre" notu düşülür (md. 30 K2).
- **Raporlanır:** 3×2 gözlenen tablo; tablo dışı sayılar; `ton_kismi` mühür sayısı; etkin örneklem = havuzda en az iki farklı ton VE iki sınıf taşıyan sûre ve ayet sayısı (birleşik durumda 'iki farklı ton' = cemâl ile celâl ∪ denge); tek ve iki yönlü p.

## 5. H3 — mühür × bant (hükümsüz)

- Veri: tekil veride BANTLI ayetler.
- İstatistik: D = (mühürlü ayetlerde merkez bantlı payı) − (mühürsüz ayetlerde merkez bantlı payı); paydalar bantlı ayetler (§8.14-8; md. 28j).
- Null: mühür bayrağı yalnız bantlı ayetler arasında, (mora bandı × a bayrağı × r bayrağı) = 20 tabaka içinde karıştırılır; tabakalar birleştirilmez; karıştırmanın etkisiz kaldığı (tek üyeli ya da tek değerli tabakadaki) ayet sayısı raporlanır.
- **Örtüşme kolları (doğrulayıcı değil; her biri baştan kurulur):** kol 1 (K = 11) hem beş kavramdan birine ait hem e_el 'ilahi' olan tokenlar kavram tokeni sayılmaz; kol 2 (K = 12) Rab kavramı çıkarılır (çeper kalmaz); kol 3 (K = 13) 'abd kökü çıkarılır. Her kolda bant yeniden hesaplanır; kavram tokeni kalmayan ayet bantsızdır; null o kolun bantlı ayetlerinde, aynı tabaka tanımıyla. Bantlı ve merkez ayet sayısı, D, p raporlanır (§8.14-17j).
- **'Kaybolma':** kol 1'de tek yönlü p > 0,05 ya da D ≤ 0 → "tanımsal örtüşme; bağımsız destek yok". Kol 1'de etki kalırsa yeni ön-kayıtla sınanacak ADAY (md. 26 (10); md. 28k).
- Sonuç cümlesinde zorunlu: körlük notu ("H3'ün gözlenen yönü tanım kararlarından önce biliniyordu"); "merkez ve çeper bantları tek kavramdır (hüküm; Rab)"; merkez ayetlerin kaçının bandını yalnız ilâhî esmâ tokeninden aldığı (betik sayar).

## 6. H4 — sûre profilleri

- Veri: tekil veride ayeti olan bütün sûreler.
- Profil (sûre başına 12 bileşen; her biri log((k + 1) / (n − k + 1))): beş sınıf payı ve mühürlü payı (n = sûrenin ayet sayısı); üç ton payı — cemâl, denge, celâl (n = sûrenin mühürlü ayet sayısı; karma ve belirsiz paydada var, payda yok); üç bant payı (n = sûrenin bantlı ayet sayısı). n = 0 → 0. Bileşen bazında z-puanı (sûreler üzerinden, ağırlıksız, ddof = 0); sıfır varyanslı bileşen atılır (raporlanır) (§8.14-9; md. 30 K4).
- Kümeleme: Öklid, `scipy.cluster.hierarchy.linkage(method='ward')`, `fcluster(criterion='maxclust')`, k = 2 … 6. Siluet: nokta bazında klasik tanım; tek üyeli kümede 0 (md. 31b). Ortalama = Σ w_i s_i / Σ w_i, w_i = min(1, n_i / 5), n_i sûrenin o analizdeki ayet sayısı. İstatistik = k üzerinden en büyük ortalama; eşitlikte küçük k.
- Null: ayetin dört etiketi (sınıf, mühür, ton, bant) birlikte, tekil ayetler arasında, 15 tabaka (mora × konum) içinde sûreler arasında yer değiştirir; her permütasyonda profil, z-puanı, k seçimi yeniden.
- Ek kol (K = 21; yalnız rapor): tam ayet sayısı ≤ 10 olan 19 sûre ÖNCE çıkarılır, sonra karıştırılır (§8.14-17k).
- Koşudan önce yazılı yorum notları: "H4, H1'den bağımsız kanıt değildir; siluet sürekli bir yelpazede de yükselir"; "12 bileşen gerçekte iki üç eksene iner"; "kontrol korpusu olmadan olumlu sonuç yalnız sûreler arası değişkenlik olarak okunur".

## 7. Duyarlılık kolları

| K | kol | ne değişir | 'kırılgan'ı tetikler |
|---|---|---|---|
| 1 | tekrarlar dahil | tekilleştirme yok (6236 ayet) | evet |
| 2 | nakarat2 | `nakarat2` → `rol_ilk` (99 ayet çıkar) | evet |
| 3 | e_oto | her esmâ tokeni ilâhî | evet |
| 4 | e_suzgec | ilâhî = `esma_suzgec.karar()` | evet |
| 5 | belirsiz → denge | tümüyle belirsiz tonlu MÜHÜR denge sayılır (lemma düzeyi değil) | evet |
| 6 | son geçiş temsilci | `rol_son == 'tekrar'` çıkar (111 ayet) | hayır |
| 7 | alt sınıflar 'degil' | `esma_alt_sinif.json`'daki 90 token ilâhî sayılmaz | hayır |
| 11-13 | H3 örtüşme | bkz. §5 | hayır |
| 21 | H4 kısa sûreler | bkz. §6 | hayır |

- K = 3, 4, 7'de e bayrağı, sınıf (E / 0), mühür ve ton o kolun ilâhî tanımından yeniden türetilir; bant değişmez. Kollar tek etkenlidir.
- **Özdeşlik.** Bir kol bir testin GİRDİSİNİ değiştirmiyorsa o test için koşulmaz, "ana analizle özdeş" yazılır. Girdi tanımları — H1: (ayet kümesi, R göstergesi, tabaka); H2: havuz (ayet kümesi, ton, A / R, sûre); H3: (bantlı ayet kümesi, mühür, bant, 20 tabaka); H4: (ayet kümesi, dört etiket, tabaka). Karşılaştırma betikte bu yapıların eşitliğiyle yapılır (denetim 10).
- **'Kırılgan' (sıkı okuma; md. 28g).** Tetikleyici kollardan (K = 1-5) birinde: ana analizde p ≤ 0,01 olan test kolda p > 0,01 çıkar ya da etkinin işareti döner; ya da ana analizde p > 0,01 olan test kolda p ≤ 0,01 çıkar. Hükümsüz testler (H2a, H2b, H3) 'kırılgan' etiketi ALMAZ; kol sonuçları yalnız raporlanır. Etiket yalnız H1 ve H4 için kurulur.

## 8. Çıktılar

- `betikler/esma_h14.py` → `ciktilar/esma_h14_ana.json`: test başına {gözlenen, null ortalaması, null %2,5 / %97,5, sayım #{null ≥ gözlenen}, P, p (tek / iki yönlü), etki, işaret, hüküm}; H2: 3×2 tablo, tablo dışı sayılar, §5 Notu tetiği, etkin örneklem, H2 birleşik hükmü; H3: bantlı / merkez n, etkisiz ayet sayısı; H4: seçilen k, atılan bileşen; tohumlar; girdi SHA'ları; sürümler (scipy, numpy).
- `ciktilar/esma_h14_kollar.json`: kol × test {özdeş mi, gözlenen, p, işaret, eşik durumu}; 'kırılgan' hükümleri.
- `tablolar/elenenler.json`: {etiket: {tur: 'ayet' | 'token' | 'kavram' | 'kol' | 'karar', sayi, liste, kaynak}} (§8.14-14).
- Betik çıktıları cwd'ye (calisma) yazar: `esma_h14_ana.json`, `esma_h14_kollar.json` ('kırılgan' ikisinde de), `esma_h14_ara.json` (ana testler biter bitmez), `elenenler.json`; koşudan sonra değiştirilmeden `ciktilar/` ve `tablolar/` altına kopyalanır. Çıktı `_meta`'sında betiğin ve bu belgenin SHA-256'sı bulunur.
- **Koşu protokolü:** tek komut (`python3 esma_h14.py --kos`), ekran çıktısı dosyaya alınır. Çökme olursa ham çıktı ve ara dosya saklanır; bağımsız denetçiye bildirilmeden hiçbir şey değiştirilmez. Betik deterministiktir (parti boyları ve paralel parçalama permütasyon akışının parçasıdır; dondurmadan sonra dokunulmaz).
- Koşu tek seferdir; betik ve bu belge koşudan önce SHA ile dondurulur. H2 kodu dondurmadan sonra bağımsız denetçice tanımdan yeniden yazılır ve yapay veride karşılaştırılır (md. 33).

## 9. Bu belgenin kapsamı dışında

Aday 435'in ekleri (Ek A, Ek B, Ek C) ve tanrısal 1P turu H1-H4'ten SONRAYA bırakılmıştır (md. 31c; `ONKAYIT_435_ek.md` §8.2).
