# Ön-kayıt — H1 yorum kontrolü: sûre-düzeyi yayılım Rab'a özgü mü?

**Durum:** TASLAK, sürüm 2 (2026-12-05). Ölçüm yapılmadı. Betik yazılmadı; dondurulmadı.
Sürüm 1 → 2: denetim 15 ve kullanıcı kararları (KARARLAR md. 38).
**Etiket:** H1 YORUM KONTROLÜ — çoklu test paydasına (1040) GİRMEZ; H1 hükmünü (`ONKAYIT_esma_katmanlari.md` §8.15) değiştirmez.
**Körlük:** KISMEN BOZUK (bkz. §7).
**Kararlar:** `KARARLAR_okuma_sonu.md` md. 37 (a–l), md. 38 (a–g). Kaynak soru: `KESIF_h1_sonrasi.md` §1, §4.

## 1. Soru
H1, R sınıfı (Rab var, lafız yok) ayet payının sûreler arası ağırlıklı varyansının 15 tabakalı null'u aştığını gösterdi.
Soru: Bu fazla-yayılım, sıklığı karşılaştırılabilir isim lemmalarında da aynı büyüklükte mi? Aynıysa H1 Rab'a özgü
bir bulgu olarak okunamaz.

## 2. Veri (md. 37 i, l)
- Ayetler: `esma_h14.py`'nin ana verisi `veri(tekil='ilk')` aynen — tekil 6133 ayet (TEKRAR['ilk'] 103 ayeti çıkarır),
  aynı sûre sırası, aynı 15 tabaka (`V['tab15']`).
- Morfoloji: `veri/morph.txt` (SHA-256 742bfac59941…); bölütün `LEM:` değeri, NFC, tam dizge eşitliği; hareke
  varyantları birleştirilmez.
- Lafız bayrağı: `esma_h14.py`'deki `A_VAR` aynen (Allâhümme dışarıda; ELENENLER `allahumme`).
- Lemma sabitleri elle yazılmaz: `z.ALLAH`, `z.RAB`, `z.SET` (`esma_suzgec.py`) kullanılır.
- Varlık ayet düzeyindedir: bir lemmanın bir ayette birden çok geçişi tek sayılır.

## 3. Hedef ve kontrol havuzu (md. 37 a–d; md. 38 a, d, e)
- **Hedef:** y_R = R_VAR ∧ ¬A_VAR (H1'in `sinif == 1` tanımı aynen).
- **Süzgeç (bölüt düzeyinde):** bir bölüt havuza katkı verir ancak şunların hepsi doğruysa: biçim etiketi N
  (morph.txt kaba N; ADJ, VN, ACT/PASS_PCPL alt türleri dahil); PN etiketi yok; PRON, DEM, REL, T, LOC, COND, INTG,
  NV, ADDR etiketlerinden hiçbiri yok; `LEM:` alanı var; LEM ≠ `z.RAB`; LEM ∉ `z.SET` (72 esmâ lemması).
  Lafız ve Allâhümme PN etiketlidir; PN dışlaması onları kapsar — betikte assert edilir.
- **Kontrol göstergesi:** X_VAR(ayet) = süzgeçten geçen N bölütlerinden LEM == X olan en az biri var;
  y_X = X_VAR ∧ ¬A_VAR.
- **Havuz kuralı:** Σ y_X (6133 tekil ayet) ≥ 50 olan BÜTÜN lemmalar. K koşuda kesinleşir; kelime elle seçilmez,
  kavm/kitap/yevm ancak kural seçerse girer.
- **K < 19** (en küçük p > 0,05) çıkarsa betik ρ̂ hesaplamadan durur; durum kaydedilir, kullanıcıya sorulur.
- Dışlananlar `tablolar/elenenler_h1_kontrol.json`'a betik çıktısı olarak yazılır: kategori süzgecinden dönen lemmalar
  `kontrol_disi_lemma`, süzgeçten geçip eşik altında kalanlar `kontrol_esik_alti`. H1-H4'ün `tablolar/elenenler.json`'u
  değişmez; `ELENENLER.md`'ye iki satır eklenir.

## 4. Ölçü (md. 37 e, h; md. 38 g)
Her gösterge (R ve her X) için:
- V = H1 istatistiği aynen (`_h1_stat`): Σ_s n_s (p_s − p̄)² / Σ n_s; p̄ göstergenin kendi ortalaması.
- Null: 15 tabaka içinde ayet permütasyonu (`tabakali_perm`), P = 20.000; null ortalaması μ₀, sd₀.
- **ρ̂ = (V − μ₀) / (p̄ (1 − p̄))**.
  Not (denetim 15 md. 13): beta-binom altında yansız tahmin ρ̂ / c'dir, c = 1 − Σn_s²/N² − (S−1)/N (tekil veride ≈ 0,965).
  c bütün göstergelerde aynı olduğundan sıra ve p_sıra değişmez; ρ̂ "sûre içi korelasyon" diye raporlanırsa ρ̂/c verilir.
  Tabakalı null altında ρ, tabaka bileşiminin ötesindeki korelasyondur.
- Tohum: `default_rng([20261205, 5, kol, j])`; kol: ana 0, tekrarlar dahil 1, nakarat2 2, 'Rab var' 4, 30 tabaka 30;
  j = 0 R için, kontroller 1…K Python `sorted()` ile NFC kod noktası sırasıyla.

**Birincil istatistik:** p_sıra = (#{X : ρ̂_X ≥ ρ̂_R} + 1) / (K + 1); eşitlik 1e-9 göreli toleransla (`esma_h14.p_hesap`
emsali). En küçük ulaşılabilir p = 1/(K + 1).

## 5. Karar kuralı (md. 37 g, j)
Eşik 0,05 (kendi eşiği; global Bonferroni uygulanmaz).
- p_sıra ≤ 0,05 → "Rab, sıklığı karşılaştırılabilir isimlerden daha fazla sûre-yığılması gösteriyor."
- p_sıra > 0,05 → "H1'in yayılımı Rab'a özgü olarak ayırt edilemedi; sûrelerin söz dağarcığı farkıyla uyumlu."
  ('Eşdeğer' denmez.)

## 6. Kollar ve tanılama (hüküm taşımaz; md. 37 a, e, f, i; md. 38 c, e, g)
Bütün kollarda havuz ana analizden SABİTTİR (aynı K lemma), P = 20.000.
1. Tekrarlar dahil (tekilleştirme yok) — kol 1.
2. `nakarat2` — kol 2.
3. 'Rab var' / 'X var' (lafız dışlamasız: y = R_VAR, y = X_VAR) — kol 4.
4. 30 tabaka: null tabakası tab15 × A_VAR — kol 30.
5. Regresyon: log(V/μ₀) ~ log(Σy) doğrusal, ağırlıksız; R hariç kontrollerle kurulur; R'nin artığı tam modelden,
   kontrollerin artığı birini-dışarıda-bırak ile; R'nin artığının kontroller içindeki sırası. Σy tekil, lafız
   dışlamalı toplamdır. Ana analizin V ve μ₀ değerleri kullanılır (yeni permütasyon yok).
6. Tanılama (yalnız rapor): kontrollerde ρ̂ ile log Σy arasında Spearman; her gösterge için z = (V − μ₀)/sd₀.
Kol sonuçları birincil hükmü değiştirmez; ayrışma olursa yalnız kaydedilir.

## 7. Körlük ve bilinen sınırlar (md. 37 l; KESIF §4; denetim 15)
- Koşudan önce bilinenler: H1'in gözlenen değeri ve katkı sûreleri; fazla-yayılımın bütün sınıf göstergelerinde
  olduğu; A/0 aynası; kavm, kitap, yevm bu soruda anıldı ve dağılımları okumadan tanınıyor.
- Havuz büyüklüğüne dair yapısal sayım (adsız, dağılımsız, ham morph) görüldü: ≥50 ayet ≈ 113 lemma (md. 37).
- ρ̂'nin gürültüsü eşit değildir: seyrek göstergelerde (Σy ≈ 50) varyansı çok daha büyüktür; bu, sıra testini
  "ayırt edilemedi" yönüne iter. z tanılaması bunun için raporlanır.
- Rab'daki 'efendi' anlamı (Yûsuf) süzülmez; kontrollerdeki çokanlamlılık da süzülmez — eşlik kabul edilir.
- Kontrol korpusu yoktur; sonuç yalnız Kur'an içi karşılaştırmadır.

## 8. Koşu düzeni (md. 37 k; md. 38 b)
1. Bu taslak (sürüm 2) bağımsız denetimden geçer.
2. Betik `betikler/h1_kontrol.py` yazılır; `esma_h14.py` değiştirilmeden içe aktarılır, aynı `--yapay` / `--kos`
   bayraklarını taşır; cwd = calisma.
3. Yapay kip: her göstergenin ayet vektörü en başta tabaka içinde permüte edilir (kelime–sûre ilişkisi yok edilir);
   ayrıca bilinen ρ ile ekilmiş yapay göstergeler üretilir ve ρ̂'nin onları geri bulduğu yalnız özet olarak raporlanır.
   Yapay kip gerçek değer, K, kelime adı ya da kelime başına sonuç basmaz.
4. Betik ve bu ön-kayıt SHA ile dondurulur; bağımsız denetçi okur.
5. Tek koşu. Ekrana yalnız özet basılır. Çıktılar: `ciktilar/h1_kontrol.json` (lemma başına ρ̂, V, μ₀, sd₀, Σy dahil),
   `tablolar/elenenler_h1_kontrol.json`.
6. Koşu sonrası bağımsız denetim. Sonuç §9'a eklenir; bu metin değiştirilmez, düzeltmeler §9 sapma kaydı olur.

## 9. Sapma ve sonuç kaydı
(boş)
