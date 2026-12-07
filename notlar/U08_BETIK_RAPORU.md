# U08 betik raporu — yapay kip (ön-kayıt sürüm 4 + md. 66v, 66w; DONDURULMADI)

**Tarih:** 2026-12-07 · **Yazan:** matematikçi ajanı · **Durum:** betikler yazıldı, YALNIZ yapay kipte çalıştırıldı.
Gerçek veride hiçbir test istatistiği, p, koşu uzunluğu, sınıf dağılımı hesaplanmadı ya da okunmadı. `--kos` hiç çalıştırılmadı.
Ön-kayıt §0–§14 okundu; §6.0 ve KARARLAR md. 66(c) okunmadı. Denetim raporları (`rapor_U08_onkayit*.md`) açılmadı.

## 1. Ne yazıldı

| Dosya | İş | SHA-256 |
|---|---|---|
| `betikler/u08_sinif.py` | §1.1 sınıf tablosu (md. 66j-16) | `c075c379d65b9716b12afa5fd75c5abb07dbd195efcd409187e7f2fc33468705` |
| `tablolar/u08_sinif.json` | 6236 ayet: `k`, `w_ham`, `w_ana`, `ham`, `ana`, `nm`, `mukattaa` | `435cddba29cbfac051c057191fd2ebbcc2f19fe5750c053841d81191f6eec23f` |
| `betikler/u08_kontrol.py` | test betiği (`--yapay` / `--kos`) | `c732d86da20746f22085c70b32f63a0d212f15f2f066c8583ca0fbc0313bb716` |
| `ciktilar/u08_yapay.json` | yapay sınama sonuçları | `5b9a5d998acf30501e4268fe17e5c3111a4625d737491114146d865566af7980` |
| `ciktilar/u08_yapay.txt` | yapay sınama günlüğü | `d4c587b5f2f3afd9217928833b7d35387845fa27f9baa9ca1f6c884695ae6f3d` |

Ortam: numpy 2.5.3, Python 3.13.18, `PYTHONHASHSEED=0`, 2 çekirdek. numba yok, kurulmadı (saf numpy vektörleştirme).

### 1.1 `u08_sinif.py`
- `kafiye()` `defter.py` satır 51–61'den aynen kopyalandı (`defter.py` import edilmedi). Son kelime seçimi satır 79 ile aynı (`ar_saf`'taki son Arapça harfli kelime).
- Ana sınıf: aynı gövde, silme düzenli ifadesine yalnız U+0653 eklendi (aynı adım; NFC yok; md. 66u K2).
- `nm`: ana sınıf N ise son harf ن → `Nn` (‑ين / ‑ون dahil), م → `Nm` (md. 57(1)).
- `mukattaa`: md. 66k kapalı listesi (20 ayet).
- Doğrulama (assert): 6236 ayette `k` sırası, `w_ham == fs[0]`, `w_ana == fs[0]` − U+0653, `ham == fs[2]`; 20 bayrak; `w_ana`'da U+0653 yok. Geçti.
- Ekran çıktısı yalnız: "6236 ayet yazıldı, doğrulama geçti, SHA-256 = 435cddba…". Tablodan hiçbir özet okunmadı.

### 1.2 `u08_kontrol.py`
- `--yapay`: yalnız yapay veri; `tablolar/u08_sinif.json` açılmaz.
- `--kos`: `U08_KOSU_ONAYI=evet` yoksa ilk satırda `sys.exit` (veri okunmadan). Sonra `PYTHONHASHSEED=0` denetimi, girdi SHA'ları (betik, tablo, `u08_sinif.py`, ön-kayıt), `ciktilar/u08_kosu.json`, `ciktilar/u08_kosu.txt`, `tablolar/elenenler_u08.json` (§1.7). Bu kip ÇALIŞTIRILMADI (ret koşulu yalnız kod okunarak doğrulandı).

## 2. Ön-kayıt bölümü → fonksiyon eşlemesi

| Ön-kayıt | Fonksiyon / sabit |
|---|---|
| §1.1 sınıf, mukattaa, kol 3 / 4 | `u08_sinif.py`; `korpus_kur()` (mukattaa bayrağının md. 66k listesine eşitliğini assert eder) |
| §1.2 dizi, koşu, baskın (eşitlerin hepsi baskın) | `korpus_kur()`, `baskin_siniflar()` |
| §1.3 keşif sûresi | `KOL_*` tablolarında `dis` (kol 0 dışarıda, kol 1 içeride); `KESIF` |
| §1.4 çift koruyan karıştırma | `ae_hazirla()`, `ae_karistir()` (bkz. §3) |
| §1.4 bağımsız permütasyon / döngüsel kaydırma | `bagimsiz_perm()`; `sure_cekimleri()` içinde `dongu_hepsi()` + `rng.integers(0, n, B)` |
| §1.5 B = 420.000, p formülü, iki yönlü p | `B_KOSU`, `p_sayim()` |
| §1.5 mid-p (md. 66u K3) | `midp_pay()` (tamsayı pay 2·#büyük + #eşit; payda 2(B+1)) |
| §1.5 / md. 66h birleştirme, ortak null, küçük uç | `birlestir()` (pay toplamları tamsayı; eşitlik kesin) |
| §1.5 tohum `default_rng([aday, sûre, kol])`, bootstrap `[aday, 9000+kol]`, tekillik (C10) | `TohumKaydi` (sondaki sıfırlar atılarak assert); `sure_cekimleri()`, `birlestir()`, `aday_1018()`, `aday_7()` |
| §1.5 `PYTHONHASHSEED=0`, numpy sürümü | `ortam_kontrol()` |
| §1.6 eşik 0,05/1040, hüküm, kırılgan, işaret (C2, C3) | `ESIK`, `hukum()` (509: kırılgan yok; md. 28g ikinci cümle uygulanmaz) |
| §1.6 etki + GA (66j-13, C1) | `birlestir()` / `aday_1018()` → `bootstrap_dogrusal()`; 7 → `bootstrap_7()` + Fisher-z |
| §1.6 değişkenliği olmayan sûre (C15) | `degiskenliksiz_sure` alanları (kol başına, kolun null'u altında) |
| §1.7 elenenler | `elenenler_yaz()` (yalnız `--kos`) |
| §1.8 bağımlılık uyarısı | `kos_kip()` → `notlar` alanı |
| §2 aday 7 | `saflik()` (P, E, D kesin kesir), `ort_sira()`, `spearman_tam()`, `aday_7()` (kollar 0, 1, 3, 4, 5) |
| §3 aday 114 | `st114()`, `aday_midp(114)` (kollar 0–4, betimleme 6, 7) |
| §4–§5 427 / 466 | `betimle_427_466()` (H log2, sınıf sayısı, baskın pay, n_s, EKK artığı, 20/21/23 sırası; p yok) |
| §6.1 aday 509 | `st509()` (en uzun baskın-dışı koşu + runs), `aday_midp(509)`, `sz_npc()` (Σz, NPC-Fisher; kol 0 turları) |
| §7 aday 1018 | `st1018()` (kol 7: 10·sayı < n−L tamsayı karşılaştırması), `aday_1018()` (kollar 0–4, 6, 7) |
| §8 aday 1042 | `st1042()` (k = 3/4/5; kol 1 maskesi `maske_2()`), `st1042_farkli()` (kol 6), `aday_midp(1042)`, `uzunluk_esli()` |
| keşif sûresi tek başına (C9) | `kesif_tek_basina` (kol 1 tablosundan) |

Uygulama notları (karar değil, ön-kayıtla özdeş): sûre istatistikleri tamsayıdır (1042'de oran yerine pencere sayısı; payda sûre içinde sabit olduğundan mid-p özdeş); bu yüzden 1e-9 toleransı tam eşitlikle aynıdır. 7'de ρ* ≤ ρ karşılaştırması tamsayı kovaryans payıyla yapılır (payda sabit). Döngüsel kaydırmada her sûrenin n kaydırması bir kez hesaplanır, çekimler bu tablodan seçilir (dağılım aynı). Bootstrap'ta null ortalaması ve sd'si "o sûrelerin mevcut çekimlerinden" kovaryans matrisiyle KESİN hesaplanır (μ_w = w·μ, σ²_w = wᵀCw; ddof 0) — yeni çekim yok.

## 3. Çift koruyan karıştırma algoritması
Altschul–Erickson (1985) korunum tanımı (sınıf sayıları + birinci derece geçiş sayıları), örnekleme Euler yolu tabanlı ve DÜZGÜN:
Kandel, Matias, Unger, Winkler (1996) *Discrete Applied Mathematics* 71:171–185; uShuffle (Jiang ve ark. 2008, *BMC Bioinformatics* 9:192).
Son çıkış kenarı ağacı Wilson (1996) döngü-silmeli yürüyüşüyle (etiketli kenarlarda düzgün), öteki kenarlar düzgün rastgele sıralanır,
ilk sembolden yürünür (BEST eşlemesi). B çekim boyunca vektörleştirildi.
**Düzgünlük sınaması (tam sayım, 200.000 çekim):** 3 küçük dizide geçerli dizi sayısı 12, 12, 60; ki-kare p ≈ 0,79, 0,74, 0,48; geçersiz çekim 0.

## 4. AÇIK listesi (betikte `# AÇIK-n:` yorumu olarak)
1. **AÇIK-1 (aday 7 bootstrap'ı):** md. 66u C1 "mevcut çekimlerle yeniden hesapla" der; tekrarlı sûreli bootstrap örneğinde sûre etiketi permütasyonu çekimleri yeniden kullanılamaz. Seçilen: ρ_b yeniden hesaplanır, null ortalaması / sd'si özgün 420.000 permütasyondan alınır.
2. **AÇIK-2 (Fisher-z GA):** Spearman için se = 1/√(S−3) alındı; Fieller (≈1,03/√(S−3)) ya da Bonett–Wright seçilmedi.
3. **AÇIK-3 (keşif sûresi tek başına, 114 ve 1042):** C9 yalnız 509 için "kol 1 çekimleri" der; 114 (sûre 8) ve 1042 (sûre 2, maskeli) için de kol 1 çekimleri kullanıldı. "Sûre-içi p" hem md. 29(f) biçiminde tek yönlü p hem mid-p olarak verilir.
4. **AÇIK-4 (1042 uzunluk eşli havuz):** "n_s'si en yakın 4 sûre" havuzu = kol 0'ın uygun sûreleri (sûre 2 dışarıda), sûrenin kendisi hariç.
5. **AÇIK-5 (aday 7 "sıradaki yer"):** 69, 70, 74, 2 için kol 1 (114 sûre) içinde D_s'ye ve n_s'ye göre artan ortalama sıra.
6. **AÇIK-6 (rastgele akış sırası):** ön-kayıt tohum demetini sabitler, akışın tüketim sırasını sabitlemez. `CHUNK = 30.000` ve fonksiyon sırası betikle birlikte dondurulmalı (dağılımı değiştirmez; bit düzeyinde tekrar için gerekir).
7. **AÇIK-7 (betimleme kollarının öteki ayarları):** 114 kol 6/7, 1018 kol 6/7, 1042 kol 6/7/8 ana kolun öteki ayarlarını alır (ana sınıf, keşif sûresi dışarıda, ana null) — md. 27(14c) tek etken ilkesinden çıkarım; kol bazında yazılı değil.
8. **AÇIK-8 (1042 kol 6 yönü):** "her ayet farklı" koşusu üst kuyruk (uzun = çok sınıf) alındı; ön-kayıtta açık yön yazılı değil.

## 5. Yapay sınama sonuçları (md. 66j-23)

### (i) Değişkenlik ve ana null'un sabitledikleri (100 yapay Markov sûresi; 300 çekim / sûre)
- Çift koruyan karıştırma 100 sûrenin hepsinde her çekimde korudu: sınıf sayıları, geçiş matrisi, ilk / son sembol, koşu sayısı, ardışık aynı-sınıf çift sayısı, baskın-dışı kuşak sayısı (509 runs), baskın-dışı bitişik çift sayısı, k = 2 pencere çeşitliliği. k = 3 pencere sayısı 100 sûrenin 76'sında değişken ("kısmen").
- Değişkenlik (500 çekim; "değişken sûre / uygun sûre", korpus toplamı null sd):
  - 114 kol 0 (çift koruyan) 47/48, sd 13,8 · kol 2 (bağımsız) 48/48, sd 6,7
  - 509 kol 0 en uzun 75/82, sd 36,6 · **kol 0 runs 0/82, sd 0 (beklenen sabit)** · kol 2 en uzun 81/82 · kol 2 runs 81/82
  - 1018 kol 0 (döngüsel) 9/96, sd 0,73 · **kol 2 bağımsız permütasyon 7/96, sd 0,27 (md. 66s: artık değişken)** · eski kol 2 (çift koruyan) 0/96, sd 0 (denetim B1 doğrulandı: G* = G)
  - 1042 kol 0 62'de 59, sd 17,1 · kol 2 62/62, sd 38,4
  - 7 sûre etiketi permütasyonu: ρ* sd 0,098 (S = 100)

### (ii) Kalibrasyon (200 yapay korpus; 100 sûre, n U{3..200}, sûre başına rastgele Markov K ∈ 2..8; B = 2.000; binom se 0,015)

| Test (null) | ret α=0,05 | α=0,10 | α=0,01 | ort. p |
|---|---|---|---|---|
| 7 kol 0 (etiket perm.) | **0,005** | 0,005 | 0,000 | 0,806 |
| 114 kol 0 (çift koruyan) | 0,050 | 0,095 | 0,020 | 0,478 |
| 509 kol 0 (çift koruyan) | 0,040 | 0,100 | 0,000 | 0,509 |
| 1018 kol 0 (döngüsel; veri rastgele döndürülmüş = kesin null) | 0,025 | 0,050 | 0,005 | 0,710 |
| **1018 kol 0 (döngüsel; döndürülmemiş durağan Markov)** | **0,310** | 0,410 | 0,140 | 0,302 |
| 1042 kol 0 (çift koruyan) | 0,050 | 0,100 | 0,020 | 0,477 |
| 114 kol 2 (bağımsız; iid veri) | 0,045 | 0,080 | 0,005 | 0,505 |
| 509 kol 2 runs (bağımsız; iid) | 0,090 | 0,150 | 0,030 | 0,491 |
| 1018 kol 2 (bağımsız; iid) | 0,015 | 0,025 | 0,000 | 0,954 |
| 1042 kol 2 (bağımsız; iid) | 0,055 | 0,115 | 0,010 | 0,505 |

Okuma:
- 114, 509, 1042 (çift koruyan + md. 66h) ve 114 / 1042 kol 2 kalibre.
- **509 kol 2 runs 0,090:** ayrı tohumlarla 400 tekrarlık ek sınama (betik dışı, aynı fonksiyonlar; tohum `[5570, r]`, ek `(80, r)`): ret 0,035 / 0,085 / 0,015, ort. p 0,484; en uzun koşu 0,025 / 0,090 / 0,000. 600 tekrar birlikte 0,053 → ilk değer şans dalgalanması.
- **1018 ana null (döngüsel kaydırma) — ÖNEMLİ BULGU:** veri döndürülerek kesin null kurulduğunda kalibre (tutucu); ama uç etkisi olmayan durağan, kalıcı Markov veride ret oranı α = 0,05'te 0,31. Sebep: döngüsel kaydırma gözlenen dizinin doğal sonunu rastgele bir kesime taşır; kesik koşunun kalanı başa geçer ve "önceki kısımda yok" koşulu kaydırılmış dizilerde sistemli olarak düşer. Ön-kayıt bunu "baş–son yapay komşuluğu raporda sınır" diye yazıyor; yapay sınamaya göre bu bir raporlama sınırı değil, blok yapılı dizilerde hipotez yönünde **yanlı** bir null'dur. Fâsıla dizileri blok yapılı olduğundan 1018 kol 0'da "desteklendi" yalnız blok sürekliliğinden doğabilir. Karar benim değil; dondurmadan önce kullanıcı / denetçiye götürülmeli (seçenekler örn.: ana null'u değiştirmek — sapma; ya da sınırı hüküm metnine bağlamak). Betik ön-kayda sadık bırakıldı.
- **7 tutucu:** Markov veride ρ pozitife kayık (ort. p 0,81); E_s'nin küçük n'de sapması ve D_s varyansının n_s ile değişmesi (ön-kayıt §2 yorum notunun öngördüğü yapısal etkiler). Hipotez yönü ρ < 0 olduğundan test bu üreteçte tutucu; gerçek veride yönü bilinmez.
- 1018 kol 2 iid veride tutucu (G çoğunlukla 0; kesikli).

### (iii) Ekilmiş etki (100 yapay sûre; B = 2.000; ulaşılabilir en küçük p = 1/2001 ≈ 0,0005)
| Aday | Ekilen | Sonuç |
|---|---|---|
| 7 | kısa sûreler bloklu, uzunlar iid | ρ = −0,59, p = 0,0005 |
| 114 | 6 farklı sınıflı pencere + 12'lik koşu | ort. mid-p 0,008, p = 0,0005 |
| 509 | baskın-dışı ayetler tek uzun kuşakta | ort. mid-p 0,034, p = 0,0005 |
| 1018 | sûrelerin %30'u yeni sınıfa 4–6'lık son blokla biter | G = 35, null ort. 1,6, p = 0,0005 |
| 1042 | 4 sınıfın permütasyonları art arda | ort. mid-p 0,005, p = 0,0005 |

Beş ana test de ekilen etkiyi yakaladı.

### (iv) Süre tahmini
Uçtan uca kuru koşu (yapay, Kur'an biçimli korpus: 114 sûre, log-normal uzunluklar, toplam ≈ 6236; gerçek uzunluklar kullanılmadı; bütün kollar,
betimlemeler, bootstrap, 427/466): B = 30.000 → 210 s. Doğrusal ekstrapolasyon (× 14): **B = 420.000 için ≈ 0,82 saat** (2 çekirdek).
Ağır kollar 114, 509, 1042'nin çift koruyan kollarıdır (her biri B = 30.000'de 9–15 s → 420.000'de 2–3,5 dk); 1018 döngüsel ve 7 saniyeler.
Gerçek korpusta uygun sûre sayısı yapaydan fazla olursa süre artar; bütün sûreler bütün kollarda uygun olsa bile kaba üst sınır ≈ 1,5 saat (< 2 saat hedefi).
Bellek: kol başına (S × 420.000) int32/int64 matrisler, tepe ≈ 1–1,5 GB.

## 6. Dondurmadan önce bilinmesi gerekenler
- 1018 ana null yanlılığı (§5-ii) — kullanıcı kararı gerekir.
- AÇIK-1 … AÇIK-8 kullanıcı / denetçi onayı bekler.
- §9 yer tutucuları için SHA'lar yukarıda (`u08_sinif.py`, `u08_sinif.json`, test betiği). Betik AÇIK kararlarıyla değişirse SHA yeniden alınır; `u08_sinif.json` değişmez.
- Commit / push yapılmadı.

---

## § 1018 null düzeltmesi (md. 66x)

### Kalibrasyon ölçütü — SINAMADAN ÖNCE yazıldı (2026-12-07; henüz hiçbir aday null koşulmadı)
- **Birincil ölçüt (md. 66x, yönetici):** blok yapılı kurulumda (kalıcı Markov, sûre sonu etkisiz; §5-ii'de %31'i veren kurulum aynen:
  `yapay_korpus_null(default_rng([555, r]))`, r = 0…199) 200 korpus, B = 2.000, kol 0 biçimi; **α = 0,05'te ret oranı ≤ 0,075** ise
  aday null kalibre sayılır. α = 0,01 ret oranı yanında raporlanır.
- Öteki kurulumlar (döndürülmüş veri, az kalıcı Markov, bağımsız sınıflar, çok kalıcı Markov) aynı 200 × B = 2.000 ile **betimleme** olarak
  raporlanır; birincil ölçüte eklenmez. Ancak bir aday birincil ölçütü geçip bunlardan birinde açıkça yüksek ret verirse (> 0,075) bu
  raporda ayrıca işaretlenir ve önerilmez.
- Güç: ekilmiş sûre sonu etkisi (sûrelerin %30'u ve %10'u önceki kısımda olmayan yeni sınıfa 4–6 ayetlik son blokla biter; taban kalıcı
  Markov), 200 korpus, B = 2.000, α = 0,05 ret oranı.
- Adaylar (tanımlar aşağıda): N0 = mevcut döngüsel kaydırma (karşılaştırma), N1 = döngüsel koşu birleştirmeli kaydırma (gözlenen
  istatistik değişmez), N2 = gözlenen ve null aynı döngüsel uzayda (kesimden geriye koşu parçası; kesimi içeren döngüsel koşu dışlanır),
  N3 = zaman tersinme null'u (sûre başına {son, baş} eşit olasılıkla).
- Birden çok aday ölçütü geçerse öneri sırası: (1) gözlenen istatistiği değiştirmeyen, (2) varsayımı daha zayıf, (3) gücü yüksek olan.

### Aday null'lar (tanım ve geçerlilik)
Gösterge (ön-kayıt §7, kol 0): son koşu L ≥ 3, n − L ≥ 3, sınıfı önceki kısımda yok. Dizi döngüsel düşünülür (son ayet ile ilk ayet komşu); kesim k ∈ {0…n−1}, j = k − 1.
- **N0 (mevcut):** kaydırılmış doğrusal dizide ön-kayıt göstergesi. Yanlılığın kaynağı: kesim çoğu kez bir koşunun içine düşer, koşunun kalanı başa geçer ve "önceki kısım"da sayılır.
- **N1 (döngüsel koşu birleştirme; gözlenen değişmez):** I1(k) = [c_j ≠ c_k] ∧ L ≥ 3 ∧ n − L ≥ 3 ∧ sınıf döngüsel dizide tek koşu (L: j'de biten döngüsel koşu). I1(0) ön-kayıt göstergesiyle özdeş (her yapay sûrede assert edildi). H0: döngüsel değiştirilebilirlik altında kesin.
- **N2 (gözlenen ve null aynı döngüsel uzayda):** I2(k) = L ≥ 3 ∧ n − L ≥ 3 ∧ sınıf döngüsel dizide tek koşu; L = j'yi içeren döngüsel koşunun kesimden geriye kalan parçası (koşunun kesimden sonraki parçası "önceki kısım"da sayılmaz). Gözlenen I2(0). Ön-kayıttan tek fark: sûre aynı sınıfla başlayıp bitiyor ve o sınıf başka hiçbir yerde yoksa I2 = 1 (ön-kayıt 0). H0: döngüsel değiştirilebilirlik altında kesin; durağan süreçte yaklaşık (kesim gözlenende ve null'da koşuyu aynı biçimde böler; kalan fark yapay baş–son kavşağının null'da "geri kalan" kısımda bulunması).
- **N3 (zaman tersinme):** sûre başına null değeri {I(dizi), I(ters dizi)} eşit olasılıkla; gözlenen değişmez. H0: dizi ile tersi aynı dağılımlı (tersinir durağan süreç) altında kesin. Sorduğu soru "son, baştan farklı mı"dır.

Deneme betiği: `betikler/u08_1018_null_deneme.py` (SHA `aac3623933a3740d74661c17e46e331458836eb2c5f1832cbcfa10480275d8c0`);
çıktılar `ciktilar/u08_1018_null_deneme.json` (`3545e6c5…`), `.txt` (`bcf57990…`). `u08_kontrol.py` değiştirilmedi (SHA `c732d86d…` aynı).

### Kalibrasyon (200 korpus × 100 yapay sûre, n U{3..200}, B = 2.000, kol 0 biçimi, uygunluk n ≥ 6)

| Kurulum | N0 0,05 / 0,01 | N1 0,05 / 0,01 | N2 0,05 / 0,01 | N3 0,05 / 0,01 |
|---|---|---|---|---|
| **S1 blok yapılı Markov, kalıcılık U(0, 0,8) (birincil)** | 0,305 / 0,135 | 0,300 / 0,150 | **0,015 / 0,010** | **0,000 / 0,000** |
| S2 döndürülmüş (döngüsel değiştirilebilir) | 0,015 / 0,005 | 0,020 / 0,005 | 0,015 / 0,005 | 0,000 / 0,000 |
| S3 az kalıcı Markov U(0, 0,3) | 0,070 / 0,005 | 0,065 / 0,000 | 0,035 / 0,005 | 0,000 / 0,000 |
| S4 bağımsız (iid) | 0,000 / 0,000 | 0,000 / 0,000 | 0,000 / 0,000 | 0,000 / 0,000 |
| S5 çok kalıcı Markov U(0,6, 0,9) | **0,975** / 0,890 | **0,980** / 0,885 | 0,050 / 0,005 | 0,015 / 0,005 |

**Ölçüt (S1, ret α=0,05 ≤ 0,075):** N0 KALDI · N1 KALDI · **N2 GEÇTİ** · **N3 GEÇTİ**. N2 ve N3 öteki dört kurulumda da ≤ 0,05.
N1 beklendiği gibi kaldı: koşuları birleştirmek yetmiyor, çünkü gözlenen kesim (yapay kavşak) neredeyse her zaman bir koşu sınırıdır, rastgele kesim ise kalıcı dizide nadiren öyledir. Çok kalıcı dizide (S5) mevcut null %97,5 ret veriyor; fâsıla dizilerinin blok yapısı düşünülürse N0 ile koşu yapılmamalı.

### Güç (ekilmiş sûre sonu etkisi; taban kalıcı Markov U(0, 0,8); 200 korpus)

| Ekim | N2 α=0,05 (B = 2.000) | N3 α=0,05 | N2 küresel eşik 0,05/1040 (kesin p) | N3 küresel eşik (kesin p) |
|---|---|---|---|---|
| %30 sûre | 1,000 | 1,000 | 1,000 | 1,000 |
| %10 sûre | 0,970 | 0,860 | **0,835** | **0,040** |

(N0 / N1'in güç değerleri yanlı null nedeniyle anlamsız: S1'de zaten %30 ret.)
Kesin p: N2 için sûre başına null olasılığıyla Poisson-binom, N3 için Binom(d, ½) (d = son ve baş göstergesi farklı sûre sayısı).
**N3'ün yapısal sınırı:** ulaşılabilir en küçük p = 2^−d. Küresel eşiğe (0,0000481) ulaşmak için d ≥ 15 gerekir; S1'de d'nin medyanı 2, %10 ekimde 11. §1.5'in "ulaşılabilir en küçük p ≤ eşik/20" ilkesi N3'te d'ye bağlı olarak bozulur ve d gerçek veriye bakmadan bilinemez.

### Öneri
- Sınamadan önce yazdığım öneri sırasına (1. gözlenen değişmesin, 2. zayıf varsayım, 3. güç) harfiyen uyulursa **N3** seçilir (gözleneni değiştirmez).
  Ancak N3 küresel eşikte güçsüz (%10 ekimde 0,04) ve §1.5'in ulaşılabilirlik ilkesiyle çelişebilir. Bu sınır sıralamayı yazarken hesaba katılmamıştı; sıralamayı sonuçtan sonra kendim değiştirmiyorum, kararı kullanıcıya bırakıyorum.
- **Matematikçinin eğilimi: N2** (S1 0,015; S5 0,050; S2–S4 ≤ 0,035; küresel eşik gücü %10 ekimde 0,835). Bedeli: gözlenen göstergenin tanımında küçük bir değişiklik (yukarıda) gerekir. Bu md. 57(3) / §7'den sapmadır ve dondurmadan önce ön-kayda yazılmalıdır.
- Hangisi seçilirse seçilsin md. 66x'teki (b) koşulu (betimlemeye inme) DEVREYE GİRMEZ: iki aday da ölçütü geçti.
- **Açık kalanlar (seçimden sonra ön-kayda yazılmalı):** (i) 1018 kol 1, 3, 4, 6 aynı null'u alır; kol 6'da L ≥ 5 / n − L ≥ 5 doğrudan uyarlanır. (ii) Kol 7 ("azınlık" payı < 0,10) için N2'de "önceki kısım"ın tanımı gerekir; öneri: kesimi içeren döngüsel koşu dışındaki ayetlerde sınıf payı, payda n − L. N3'te tanım aynen kalır. (iii) Kol 2 (bağımsız permütasyon) değişmez. (iv) Raporda "baş–son yapay komşuluğu" cümlesi yerine seçilen null'un H0'ı yazılır (N2: döngüsel değiştirilebilirlik / yaklaşık durağanlık; N3: tersinirlik).
- Commit / push yapılmadı.

---

## Sürüm 5 yapay sonuçları (md. 66y, 66z; 2026-12-07)

### Ne değişti
- `notlar/ONKAYIT_U08.md` → **SÜRÜM 5**:
  - §7 N2'ye göre yeniden yazıldı (H0, döngüsel tanım, kollar 1/3/4/6, kol 7'nin önceki kısmı, kol 2).
  - §1.4 ve §7'deki "baş–son yapay komşuluğu" sınır cümlesi N2'nin H0'ıyla değiştirildi.
  - §10.9'a md. 66y sapması eklendi; boş yer tutucu §10.10 oldu.
  - §0.1'e md. 66z-1…8 onaylı olarak eklendi (madde 9–16), yazar eki madde 17 olarak eklendi.
  - §15 (md. 66x–z kapanış tablosu) eklendi; durum "SÜRÜM 5 — BETİK DENETİMİNE HAZIR".
  - §6.0 açılmadı; bölümün SHA-256 parmak izi değişiklikten önce ve sonra aynı (assert).
- `betikler/u08_kontrol.py`:
  - `st1018()` md. 66y döngüsel tanımıyla yeniden yazıldı. Her satır döngüsel dizi, kesim satır sonunda; gözlenen ve döngüsel kaydırma null'u aynı fonksiyonla hesaplanıyor; kol 7'de pay = sınıfın R(j) dışındaki ayet sayısı, payda n − L.
  - Düz başvuru uygulaması `st1018_tek()` ve doğrulama `st1018_dogrula()` eklendi: 200.685 kesimde uyuşmazlık 0. Deneme betiğinin `gosterge_N2()`'siyle 2.000 dizide uyuşmazlık 0 (betik dışı sınama).
  - `# AÇIK-n` yorumları `# md. 66z-n` oldu. `--kos` korumasına dokunulmadı; `--kos` çalıştırılmadı.
- `betikler/u08_1018_null_deneme.py`: `u08_kontrol.st1018` değiştiği için sürüm 4 göstergesinin kopyası (`st1018_s4`) betiğin içine alındı. Yeniden koşuldu; `sonuc` ve `kuresel_esik_kesin` alanları öncekiyle birebir aynı (yalnız süre alanı değişti).

### Sonuçlar (`ciktilar/u08_yapay.*`, aynı ayarlar: kalibrasyon B = 2.000 × 200 tekrar, kuru koşu B = 30.000)
- Düzgünlük, sabitlenenler, 114 / 509 / 1042 / 7 değişkenlik ve kalibrasyon değerleri sürüm 4 ile aynı (aynı tohumlar; yalnız 1018 değişti).
- **1018 değişkenlik:** kol 0 (döngüsel, N2) 96 uygun sûrenin 10'unda değişken, korpus null sd 0,91; kol 2 (bağımsız permütasyon) 11/96, sd 0,32.
- **1018 kalibrasyonu:**

| Kurulum | ret 0,05 | ret 0,10 | ret 0,01 | ort. p |
|---|---|---|---|---|
| **S1 blok yapılı kalıcı Markov, döndürülmemiş (md. 66x ölçütü ≤ 0,075)** | **0,025** | 0,055 | 0,005 | 0,590 |
| Döndürülmüş veri (kesin null) | 0,020 | 0,050 | 0,005 | 0,643 |
| Kol 2 bağımsız permütasyon, iid veri | 0,000 | 0,030 | 0,000 | 0,928 |

  S1'de ölçüt geçti (deneme betiğinde aynı kurulum başka çekim tohumlarıyla 0,015 vermişti). Kol 2 iid'de tutucu (kesikli G).
- **Öteki testlerin kalibrasyonu (değişmedi):**

| Test | ret 0,05 |
|---|---|
| 7 | 0,005 (tutucu) |
| 114 | 0,050 |
| 509 | 0,040 |
| 1042 | 0,050 |
| 114 kol 2 | 0,045 |
| 509 kol 2 runs | 0,090 |
| 1042 kol 2 | 0,055 |

  509 kol 2 runs için yapılan ayrı 400 tekrarlık ek sınama 0,035 vermişti (bkz. §5-ii).
- **Ekilmiş etki:** beş ana testte de p = 1/2001. 1018'de G = 35, N2 null ortalaması 5,26 (sürüm 4'te 1,61).
- **Süre:** kuru koşu B = 30.000'de 176 s; doğrusal ekstrapolasyonla **B = 420.000 için ≈ 0,69 saat**. Kaba üst sınır ≈ 1,5 saat, yani 2 saatlik hedefin altında.

### SHA-256 (sürüm 5)

| Dosya | SHA-256 |
|---|---|
| `betikler/u08_kontrol.py` | `555b4e6d6ed2b3715e95634e4864bf6c7c1e0eefc20546a3c748bd193ac20d6a` |
| `betikler/u08_sinif.py` (değişmedi) | `c075c379d65b9716b12afa5fd75c5abb07dbd195efcd409187e7f2fc33468705` |
| `tablolar/u08_sinif.json` (değişmedi) | `435cddba29cbfac051c057191fd2ebbcc2f19fe5750c053841d81191f6eec23f` |
| `notlar/ONKAYIT_U08.md` (sürüm 5) | `4929fec1b00e4eec2df0c193845ebc3e4b331948670b82be9b61dac080e46558` |
| `ciktilar/u08_yapay.json` | `700e6bdffd7f8ddeffcbe0594e702177d244379a7aa783d9bd1dd1def4b61145` |
| `ciktilar/u08_yapay.txt` | `53fa3fae386de8361603d0c6d9d5f12b48da39fbcdee86c80604cdf567276e75` |
| `betikler/u08_1018_null_deneme.py` | `15f65cdff1eca23c59a49f35415eb6a4ef65121fdd208fb4c50eb8a8134d389b` |
| `ciktilar/u08_1018_null_deneme.json` | `67802c1b5f0c8803a262efee5cdd77097ccfefede18e46285457ec5c3a5b7fff` |

### Yeni AÇIK
- **S5-1 (ön-kayıt §0.1-17; onay bekler):** md. 66y "kol 2 değişmez" diyor. Betikte kol 2'nin null'u (bağımsız permütasyon) aynen kaldı; ancak gösterge gözlenenle aynı olmak zorunda olduğu için permütasyon dizisinde de md. 66y'nin döngüsel tanımıyla, k = 0'da hesaplanıyor. Öteki okuma (kol 2'de sürüm 4 doğrusal göstergesi) kolu iki etkenli yapardı (null + gösterge; md. 27(14c)).
- Commit / push yapılmadı.

---

## md. 67 işlemleri (2026-12-07; denetim `rapor_U08_betik.md` KOŞULLU GEÇER sonrası)

### Betik (`betikler/u08_kontrol.py`)
- **K1 (md. 67b):** `parmak_denetle()` eklendi. `kos_kip()` önce onayı (`U08_KOSU_ONAYI=evet`), sonra `PYTHONHASHSEED=0`'ı denetler; ardından, **veri okunmadan önce**, `tablolar/u08_parmak.json`'u okur. Her dosyanın SHA-256'sı ve numpy sürümü donmuş değerle karşılaştırılır; tutmayan, eksik dosya ya da parmak dosyasının yokluğu → `sys.exit`.
  - Parmak dosyasının kendi SHA'sı ve donmuş içerik koşu çıktısına (`u08_kosu.json`) yazılır.
- **Sahte parmak sınaması (`--yapay` içinde `parmak_sinama()`; gerçek dosyalara dokunmaz):**
  - Doğru parmak dosyası → **geçti**.
  - SHA bozuk → **durdu** ("SHA tutmuyor").
  - numpy sürümü farklı → **durdu**.
  - Listede olup diskte olmayan dosya → **durdu**.
  - Parmak dosyası yok → **durdu**.
- Başlığa sürüm notu eklendi (sürüm 5 + md. 66x–z, 67).
- `--kos` çalıştırılmadı.
- **Duman testi** (yalnız kos_kip ve yorumlar değil, `--yapay`'a da yeni bir adım eklendiği için koşuldu). Yeni betikle şunlar yeniden hesaplandı ve `ciktilar/u08_yapay.json` (sürüm 5 koşusu, SHA `700e6bdf…`) ile karşılaştırıldı:
  - parmak sınaması (yukarıdaki beş durum, beklenen gibi);
  - 1018 gösterge doğrulaması (200.685 kesim, uyuşmazlık 0) → aynı;
  - ekilmiş etki (beş test) → birebir aynı;
  - değişkenlik ve sabitlenenler → birebir aynı;
  - kalibrasyonun ilk 3 tekrarı (10 test) → p'ler birebir aynı.
  
  İstatistik kodu değişmediği için `u08_yapay.*` yeniden üretilmedi. Bu dosyalar sürüm 5 betiğiyle üretildi; parmak sınaması anahtarını içermez.

### Parmak dosyası ve döngü
- `tablolar/u08_parmak.json` en son yazılır ve kendini listelemez.
- Listede şunlar var:
  - U08 betikleri (`u08_sinif.py`, `u08_kontrol.py`), `u08_sinif.json`, `ONKAYIT_U08.md`, `veri/kuran_veri.json`, `betikler/defter.py`;
  - ön-kayıt §9'daki beş T2 girdisi: `U.json`, `t2_triyaj.json`, `t2_t3_ekleri.json`, `aday_bulgular.json`, `m_adaylar.json`;
  - numpy "2.5.3".
- **Not (döngü):** ön-kaydın SHA'sı parmak dosyasının içinde olduğu için parmak dosyasının SHA'sı ön-kayıt §9'a yazılamaz. Yazılsaydı ön-kayıt değişir, parmak dosyasındaki SHA bayatlardı. §9 bunu açıklar; parmak SHA'sı dondurma kartına (KARARLAR) ve yönetici özetine yazılır.
  - Aynı nedenle bu raporun SHA'sı §9'dadır; bu rapor ise ön-kayıt ve parmak SHA'larını içermez.
- **Not (md. 56h listesi):** md. 56h yedi dosya sayar; md. 67b'nin "beş T2 girdisi" ifadesi ön-kayıt §9'daki beş U08 girdisine karşılık gelir. Parmak listesine bu beşi alındı. `K1.json` ve `K2.json` (öteki aileler) eklenmedi; şu anki SHA'ları da md. 56h ile aynı.

### SHA-256 (ön-kayıt ve parmak dosyası hariç)

| Dosya | SHA-256 |
|---|---|
| `betikler/u08_kontrol.py` | `3916f4c8ea4feec50de1d9af275829c419f9f9bdd346f755fb964dcd1997d315` |
| `betikler/u08_sinif.py` | `c075c379d65b9716b12afa5fd75c5abb07dbd195efcd409187e7f2fc33468705` |
| `tablolar/u08_sinif.json` | `435cddba29cbfac051c057191fd2ebbcc2f19fe5750c053841d81191f6eec23f` |
| `betikler/u08_1018_null_deneme.py` | `15f65cdff1eca23c59a49f35415eb6a4ef65121fdd208fb4c50eb8a8134d389b` |
| `ciktilar/u08_1018_null_deneme.json` | `67802c1b5f0c8803a262efee5cdd77097ccfefede18e46285457ec5c3a5b7fff` |
| `ciktilar/u08_1018_null_deneme.txt` | `bcf5799078328348fdf52224e36e03cbd806a6cb009ddaaa70b4679b64f76926` |
| `ciktilar/u08_yapay.json` | `700e6bdffd7f8ddeffcbe0594e702177d244379a7aa783d9bd1dd1def4b61145` |
| `ciktilar/u08_yapay.txt` | `53fa3fae386de8361603d0c6d9d5f12b48da39fbcdee86c80604cdf567276e75` |

1018 kol 7 için §7'ye bir cümle eklendi: pay R(j) dışındaki ayetlerden, payda n − L'den alınır; R(j)'nin kesimden sonraki parçası paydada kalır (md. 66y'de yazıldığı gibi). Commit / push yapılmadı.
