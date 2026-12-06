# Ön-kayıt — H1 yorum kontrolü: sûre-düzeyi yayılım Rab'a özgü mü?

**Durum:** DONDURULDU, sürüm 3 (2026-12-05). Ölçüm yapılmadı. Betik `betikler/h1_kontrol.py` yalnız yapay kipte denendi;
bu metin ve betik birlikte donduruldu (SHA'lar KARARLAR md. 40'ta). Sonraki değişiklik yalnız §9 sapma kaydı olarak eklenir.
Sürüm 1 → 2: denetim 15 ve KARARLAR md. 38. Sürüm 2 → 3: denetim 16–17 ve KARARLAR md. 39.
**Etiket:** H1 YORUM KONTROLÜ — çoklu test paydasına (1040) GİRMEZ; H1 hükmünü (`ONKAYIT_esma_katmanlari.md` §8.15) değiştirmez.
**Körlük:** KISMEN BOZUK (bkz. §7).
**Kararlar:** `KARARLAR_okuma_sonu.md` md. 37 (a–l), md. 38 (a–g), md. 39 (a–c). Kaynak soru: `KESIF_h1_sonrasi.md` §1, §4.

## 1. Soru
H1, R sınıfı (Rab var, lafız yok) ayet payının sûreler arası ağırlıklı varyansının 15 tabakalı null'u aştığını gösterdi.
Soru: Bu fazla-yayılım, sıklığı karşılaştırılabilir isim lemmalarında da aynı büyüklükte mi? Aynıysa H1 Rab'a özgü
bir bulgu olarak okunamaz.

## 2. Veri (md. 37 i, l)
- Ayetler: `esma_h14.py`'nin ana verisi `veri(tekil='ilk')` aynen — tekil 6133 ayet (TEKRAR['ilk'] 103 ayeti çıkarır),
  aynı sûre sırası, aynı 15 tabaka (`V['tab15']`).
- Morfoloji: `morph.txt` (depoda `veri/morph.txt`; betik cwd = calisma'daki kopyayı okur, aynı dosya: SHA-256 742bfac59941…); bölütün `LEM:` değeri, NFC, tam dizge eşitliği; hareke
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
- **K < 19** (en küçük p > 0,05) çıkarsa betik ρ̂ hesaplamadan durur; durum kaydedilir, kullanıcıya sorulur. Bu durma yalnız
  gerçek koşuda (`--kos`) uygulanır; yapay kip K'yı ne hesaplar ne basar (md. 39c).
- Dışlananlar `tablolar/elenenler_h1_kontrol.json`'a betik çıktısı olarak yazılır (`elenenler.json` emsali:
  {etiket: {tur, sayi, liste, kaynak}}): hiç bölütü süzgeçten geçmeyen N lemmaları `kontrol_disi_lemma` (dışlama
  nedeniyle); bazı bölütleri dönen ama en az biri geçen lemmalar aynı etiketin `kismi` alt alanında (dönen bölüt sayısı
  ve nedeni; md. 39a); süzgeçten geçip Σy < 50 kalanlar `kontrol_esik_alti`. H1-H4'ün `tablolar/elenenler.json`'u
  değişmez; `ELENENLER.md`'ye iki satır dondurmadan ÖNCE eklenir (sayı sütunu "koşuda" yazılır).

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

**Birincil istatistik:** p_sıra = (#{X : ρ̂_X ≥ ρ̂_R − tol} + 1) / (K + 1); tol = 1e-9 · max(1, |ρ̂_R|) (`esma_h14.p_hesap`
emsali; ρ̂ < 1 olduğundan fiilen 1e-9 mutlak). En küçük ulaşılabilir p = 1/(K + 1).

## 5. Karar kuralı (md. 37 g, j)
Eşik 0,05 (kendi eşiği; global Bonferroni uygulanmaz).
- p_sıra ≤ 0,05 → "Rab, sıklığı karşılaştırılabilir isimlerden daha fazla sûre-yığılması gösteriyor."
- p_sıra > 0,05 → "H1'in yayılımı Rab'a özgü olarak ayırt edilemedi; sûrelerin söz dağarcığı farkıyla uyumlu."
  ('Eşdeğer' denmez.)

## 6. Kollar ve tanılama (hüküm taşımaz; md. 37 a, e, f, i; md. 38 c, e, g)
Bütün kollarda havuz ana analizden SABİTTİR (aynı K lemma), P = 20.000. Gösterge vektörleri 6236 ayet üzerinde
kurulur, sonra kolun `V['ix']`'i ile alt kümeye indirilir. Kol numaraları tohum içindir; 3 bilerek boş bırakıldı
(H1-H4'teki kol numaralarıyla karışmasın diye ayrılmadı; anlamı yoktur).
1. Tekrarlar dahil (tekilleştirme yok): `veri(tekil='yok')` — kol 1.
2. `nakarat2`: `veri(tekil='nakarat2')` — kol 2.
3. 'Rab var' / 'X var' (lafız dışlamasız): `veri(tekil='ilk')`, y = `V['r']`, y = X_VAR[`V['ix']`] — kol 4.
4. 30 tabaka: `veri(tekil='ilk')`, null tabakası `V['tab15'] * 2 + V['a']` — kol 30.
5. Regresyon: log(V/μ₀) ~ log(Σy) doğrusal, ağırlıksız; R hariç kontrollerle kurulur; R'nin artığı tam modelden,
   kontrollerin artığı birini-dışarıda-bırak ile; R'nin artığının kontroller içindeki sırası. Σy tekil, lafız
   dışlamalı toplamdır. Ana analizin V ve μ₀ değerleri kullanılır (yeni permütasyon yok).
   p_reg = (#{X : artık_X ≥ artık_R − tol} + 1) / (K + 1), aynı tolerans.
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
1. Bu metin bağımsız denetimden geçer (denetim 15, 16, 17).
2. Betik `betikler/h1_kontrol.py` yazılır; `esma_h14.py` değiştirilmeden içe aktarılır, aynı `--yapay` / `--kos`
   bayraklarını taşır (esma_h14 içe aktarılırken bunları okur); `h1_kontrol.py` `--P` / `--PK` seçeneği TANIMLAMAZ;
   cwd = calisma.
3. Yapay kip: R_VAR, A_VAR ve her X_VAR 6236 ayet üzerinde AYRI AYRI tabaka içinde permüte edilir, y'ler sonra
   türetilir (kelime–sûre ve kelime–lafız ilişkisi yok edilir); betikte `_yapay` koruma assert'i bulunur.
   Yapay havuz (uygulama ayrıntısı; K hesaplanmasın diye): süzgeçten geçen lemmalar rastgele sıralanır, karıştırılmış
   göstergesi (lafız dışlamalı y_X) tekil veride en az 5 olan ilk 40 lemma alınır; eşik 50 uygulanmaz; sayı basılmaz. P yapayda 500.
   Allâhümme lemması PN assert'i için çapa konumundan (3:26 kelime 2) alınır.
   Ekilmiş ρ doğrulaması (md. 39b): ρ ∈ {0; 0,01; 0,03; 0,1} × p̄ ∈ {0,01; 0,05; 0,10}, her biri 200 tekrar;
   p_s ~ Beta(p̄(1−ρ)/ρ, (1−p̄)(1−ρ)/ρ) (ρ = 0'da p_s = p̄), ayetler Bernoulli(p_s), tekil verinin sûre boylarıyla;
   ölçüt: ρ > 0 için ρ̂/c ortalaması ekilenin ±%20'si içinde, ρ = 0 için ortalama 0'dan 2 standart hatadan uzak değil.
   Tutmazsa betik dondurulmaz, kullanıcıya dönülür. Yapay kip gerçek değer, K, kelime adı ya da kelime başına sonuç
   basmaz; yalnız geri bulma özeti basılır.
4. Betik ve bu ön-kayıt SHA ile dondurulur; bağımsız denetçi okur.
5. Tek koşu. Ekrana yalnız özet basılır. Çıktılar:
   `h1_kontrol.json`: `_meta` (girdi ve betik SHA'ları, tohum şeması, P, K, c, sürümler, körlük notu) ·
   `ana` {R: {ρ̂, V, μ₀, sd₀, z, Σy, p̄}, lemmalar: {lemma: aynı alanlar}, p_sira, hüküm cümlesi} ·
   `kollar` {1, 2, 4, 30: aynı yapı} · `regresyon` {katsayılar, R artığı, p_reg} · `tanilama` {spearman};
   `elenenler_h1_kontrol.json` (§3). Betik bunları cwd'ye (calisma) yazar; ana sonuç ekrana basılmadan önce ve her koldan
   sonra `h1_kontrol_ara.json` yazılır; çıktılardan biri zaten varsa `--kos` durur. Koşudan sonra `h1_kontrol.json` ve
   `h1_kontrol_ara.json` depoda `ciktilar/`, `elenenler_h1_kontrol.json` `tablolar/` altına kopyalanır (cmp ile).
   Yapay kip kolları da P = 500 ile koşar (yalnız özet).
6. Koşu sonrası bağımsız denetim. Sonuç §9'a eklenir; bu metin değiştirilmez, düzeltmeler §9 sapma kaydı olur.

## 9. Sapma ve sonuç kaydı
**9.1 İPTAL (2026-12-05 akşam; KARARLAR md. 41).** Kullanıcı kararıyla test bırakıldı; dondurma (md. 40) geri çekildi.
Tek koşu YAPILMADI; çıktı üretilmedi. Yukarıdaki metin değiştirilmedi. Körlük iptal anında yerindeydi (§7'deki bilgilere
ek bilgi edinilmedi). H1'in Rab'a özgüllüğü sınanmamış olarak kalır. Bu ön-kayıt ileride yeniden açılırsa yeni bir karar
maddesi ve yeniden dondurma gerekir; bu metnin SHA'sı (md. 40) iptal öncesine aittir.

**9.2 YENİDEN AÇILDI (2026-12-06 akşam; KARARLAR md. 58d — kullanıcı: "başlayalım").** md. 41 iptali kaldırıldı. Yukarıdaki metin
(§1–§8) değiştirilmedi. Körlük: 9.1'den bu yana kontrol lemmalarının gerçek değeri, K'sı ya da dağılımı hesaplanmadı. Yeniden dondurma
(betik ve bu metnin güncel SHA'ları) ve tek koşu (`--kos`) ayrı kullanıcı kararlarıdır (Seviye 3); öncesinde bağımsız denetim.

**9.3 Kurulum ve yeniden dondurma (2026-12-06 akşam; KARARLAR md. 59 — kullanıcı: "a").** §1–§8 değiştirilmedi. Denetim
(yeniden dondurma denetimi, 2026-12-06): betik SHA md. 40 ile aynı; §1–§8 md. 40 sürümüyle (619dfc6) aynı; 13 girdi dosyası ve
`esma_h14.py` değişmedi; körlük yerinde. Koşu düzeni belgesi düzeltmesi (§8 adım 2'deki "cwd = calisma" için tek geçerli kurulum):
1. Depo klonu; `betikler/* tablolar/* veri/* ciktilar/*` dosyaları `calisma/` içine **düz** kopyalanır (alt dizin olarak değil;
   `notlar/ACILIS_OKUMA_SONRASI.md`'deki `cp -r k/ciktilar calisma/` bu koşu için geçersiz).
2. `cp notlar/ONKAYIT_h1_kontrol.md calisma/` (yoksa betik `onkayit_sha=None` yazar).
3. `sha256sum h1_kontrol.py ONKAYIT_h1_kontrol.md` md. 59'daki değerlerle karşılaştırılır.
4. `calisma/` içinde `h1_kontrol*.json` ve `elenenler_h1_kontrol.json` olmadığı görülür.
5. `python3 h1_kontrol.py --kos 2>&1 | tee h1_kontrol_kosu.txt`; çıktılar §8 adım 5'e göre depoya kopyalanır (`cmp`).
Bu metnin bu sürümü (§9.3 dahil) md. 59'da SHA ile dondurulur; koşu sonucu §9.4'e eklenir.

**9.4 Tek koşu (2026-12-06 akşam; md. 59).** `--kos` bir kez koşuldu (`PYTHONHASHSEED=0`; süre 740 sn; çıkış 0). Çıktılar:
`ciktilar/h1_kontrol.json`, `ciktilar/h1_kontrol_ara.json`, `ciktilar/h1_kontrol_kosu.txt`, `tablolar/elenenler_h1_kontrol.json`
(cmp ile doğrulandı). **K = 38** (md. 37'deki ≈113 ham yapısal sayımdan küçük; süzgeç §3). En küçük ulaşılabilir p = 1/39 ≈ 0,0256.
**Ana: p_sıra = 0,0513 → §5 hükmü: "H1'in yayılımı Rab'a özgü olarak ayırt edilemedi; sûrelerin söz dağarcığı farkıyla uyumlu."**
Kollar (hüküm taşımaz): kol 1 0,0513 · kol 2 0,0513 · kol 4 0,1282 · kol 30 0,1538 · regresyon p_reg 0,1795 · Spearman(ρ̂, log Σy) 0,116.
Betimleme (hüküm değil): R ρ̂ = 0,0326, z = 13,4, Σy 629; R 39 göstergede 2. sırada; tek üstteki kontrol ناس (ρ̂ 0,0467).
Koşu sonrası bağımsız denetim: bekliyor.

**9.4a Düzeltme eki (2026-12-06; koşu sonrası denetim GEÇER; temsilci onayı md. 58c).** §9.4'teki "K = 38 (… süzgeç §3)" ifadesi
eksik: döküm 113 (md. 37 ham yapısal sayım) → 86 (bölüt süzgeci: Rab, esmâ, işlev etiketleri) → 38 (lafız dışlamalı Σy ≥ 50);
tekilleştirmenin bu eşikte etkisi yok. Sayılar denetçinin morph.txt'den bağımsız yeniden sayımıyla doğrulandı. Hüküm değişmez.
Koşu sonrası denetim: GEÇER (SHA'lar, K ve Σy yeniden sayım, ρ̂ bit düzeyinde yeniden üretim, p_sıra, kollar, PYTHONHASHSEED duyarsız).

**9.4b Koşu sonrası betimleme notu (2026-12-06; KARARLAR md. 60a — kullanıcı: "1 c"). HÜKÜM TAŞIMAZ; aranırken bulundu (koşu sonrası denetimde).**
Lafız dışlaması (§3 hedef ve kontrol tanımı) ناس lemmasının ayetlerinin ~%56'sını, R'nin ayetlerinin ~%27'sini düşürüyor; lafız
dışlamasız kolda (kol 4) R 39 gösterge içinde 5. sırada (p_sıra 0,1282). Gösterge tanımı sıralamayı etkiliyor. §5 hükmü değişmez.
Aynı not, yazılacak lafız (Allah) merkezi ön-kaydının körlük bölümüne de girer (EKIP_MASASI "Denenen yollar" H1-k2).

