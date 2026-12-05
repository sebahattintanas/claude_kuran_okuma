# Ön-kayıt — H1 yorum kontrolü: sûre-düzeyi yayılım Rab'a özgü mü?

**Durum:** TASLAK (2026-12-05). Ölçüm yapılmadı. Bağımsız denetimden geçmedi; betik yazılmadı; dondurulmadı.
**Etiket:** H1 YORUM KONTROLÜ — çoklu test paydasına (1040) GİRMEZ; H1 hükmünü (§8.15, ön-kayıt `ONKAYIT_esma_katmanlari.md`) değiştirmez.
**Körlük:** KISMEN BOZUK (bkz. §7).
**Kararlar:** `KARARLAR_okuma_sonu.md` md. 37 (a–l). Kaynak soru: `KESIF_h1_sonrasi.md` §1, §4.

## 1. Soru
H1, R sınıfı (Rab var, lafız yok) ayet payının sûreler arası ağırlıklı varyansının 15 tabakalı null'u aştığını gösterdi.
Soru: Bu fazla-yayılım, sıklığı karşılaştırılabilir isim lemmalarında da aynı büyüklükte mi? Aynıysa H1 Rab'a özgü
bir bulgu olarak okunamaz.

## 2. Veri (md. 37 i, l)
- Ayetler: `esma_h14.py`'nin ana verisiyle aynı tekil 6133 ayet (tekil = 'ilk'), aynı sûre sırası, aynı 15 tabaka (`tab15`).
- Morfoloji: `veri/morph.txt` (SHA-256 742bfac59941…); her bölütün ilk `LEM:` değeri, NFC, tam dizge eşitliği; hareke
  varyantları birleştirilmez.
- Lafız bayrağı: `esma_h14.py`'deki `A_VAR` aynen (Allâhümme dışarıda, ELENENLER `allahumme`).
- Varlık ayet düzeyindedir: bir lemmanın bir ayette birden çok geçişi tek sayılır.

## 3. Hedef ve kontrol havuzu (md. 37 a, b, c, d)
- **Hedef:** y_R = R_VAR ∧ ¬A_VAR (H1'in `sinif == 1` tanımı aynen).
- **Kontrol lemması X:** biçim etiketi N olan bölütlerin lemması; aşağıdakiler hariç:
  Rab lemması; lafız (`اللَّه`) ve `اللَّهُمَّ`; 72 esmâ lemması (TANIM'daki küme aynen); `r_disi_lemma` akrabaları;
  PN etiketli bölütler; PRON, DEM, REL, T, LOC, COND, INTG işlev etiketli bölütler; lemması olmayan bölütler.
- **Kontrol göstergesi:** y_X = X_VAR ∧ ¬A_VAR.
- **Havuz kuralı:** y_X'in 6133 tekil ayetteki toplamı ≥ 50 olan BÜTÜN lemmalar. K koşuda kesinleşir; kelime seçimi
  elle yapılmaz, kavm/kitap/yevm ancak kural seçerse girer.
- Dışlanan her lemma `tablolar/elenenler.json`'a `kontrol_disi_lemma` etiketiyle betik çıktısı olarak yazılır
  (ELENENLER kuralı, md. 27).

## 4. Ölçü (md. 37 e, h)
Her gösterge (R ve her X) için:
- V = H1 istatistiği aynen: Σ_s n_s (p_s − p̄)² / Σ n_s.
- Null: 15 tabaka içinde ayet permütasyonu, P = 20.000; null ortalaması μ₀.
- **ρ̂ = (V − μ₀) / (p̄ (1 − p̄))** — beta-binom altında sûre içi korelasyon tahmini.
- Tohum: `default_rng([20261205, 5, j])`; j = gösterge sırası (R için j = 0, kontroller lemma NFC dizgesinin
  Unicode sırasıyla 1…K — *ana oturum önerisi, kullanıcı onayı bekliyor*). R, H1'in değeri kullanılmadan aynı P ile yeniden hesaplanır.

**Birincil istatistik:** p_sıra = (#{X : ρ̂_X ≥ ρ̂_R} + 1) / (K + 1). En küçük ulaşılabilir p = 1/(K + 1).

## 5. Karar kuralı (md. 37 g, j)
Eşik 0,05 (kendi eşiği; global Bonferroni uygulanmaz).
- p_sıra ≤ 0,05 → "Rab, sıklığı karşılaştırılabilir isimlerden daha fazla sûre-yığılması gösteriyor."
- p_sıra > 0,05 → "H1'in yayılımı Rab'a özgü olarak ayırt edilemedi; sûrelerin söz dağarcığı farkıyla uyumlu."
  ('Eşdeğer' denmez.)
*[ana oturum önerisi — kullanıcı onayı bekliyor]* K < 19 çıkarsa (en küçük p > 0,05) test koşulmaz; durum kaydedilir ve kullanıcıya sorulur.

## 6. Kollar ve tanılama (hüküm taşımaz; md. 37 e, f, i)
1. Regresyon kolu: log(V/μ₀) ~ log(Σy) doğrusal (ağırlıksız, R hariç kontrollerle kurulur — *ana oturum önerisi, kullanıcı onayı bekliyor*); R'nin artığının kontroller
   içindeki sırası.
2. 30 tabaka kolu: null tabakası tab15 × lafız bayrağı.
3. Tekrarlar dahil kolu (tekilleştirme yok) ve `nakarat2` kolu.
4. Tanılama: kontrollerde ρ̂ ile log sıklık arasındaki Spearman katsayısı — yalnız raporlanır.
Kol sonuçları birincil hükmü değiştirmez; ayrışma olursa yalnız kaydedilir.

## 7. Körlük ve bilinen sınırlar (md. 37 l; KESIF §4)
- Koşudan önce bilinenler: H1'in gözlenen değeri ve katkı sûreleri; fazla-yayılımın bütün sınıf göstergelerinde
  olduğu; A/0 aynası; kavm, kitap, yevm bu soruda anıldı ve dağılımları okumadan tanınıyor.
- Havuz büyüklüğüne dair yapısal sayım (adsız, dağılımsız, ham) görüldü: ≥50 ayet ≈ 113 lemma (md. 37).
- Rab'daki 'efendi' anlamı (Yûsuf) süzülmez; kontrollerdeki çokanlamlılık da süzülmez — eşlik kabul edilir.
- Kontrol korpusu yoktur; sonuç yalnız Kur'an içi karşılaştırmadır.

## 8. Koşu düzeni (md. 37 k)
1. Bu taslak bağımsız denetimden geçer.
2. Betik `betikler/h1_kontrol.py` yazılır; `esma_h14.py` değiştirilmeden içe aktarılır.
3. Yapay kip: kelime–sûre ilişkisi en başta karıştırılır (her göstergenin ayet vektörü tabaka içinde permüte edilir);
   yapay kip gerçek değer, kelime adı ya da kelime başına sonuç basmaz.
4. Betik ve bu ön-kayıt SHA ile dondurulur; bağımsız denetçi okur.
5. Tek koşu. Çıktı: `ciktilar/h1_kontrol.json`, `tablolar/elenenler.json` eki.
6. Koşu sonrası bağımsız denetim. Sonuç §9'a eklenir; bu metin değiştirilmez, düzeltmeler §9 sapma kaydı olur.

## 9. Sapma ve sonuç kaydı
(boş)
