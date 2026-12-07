# Betik denetimi — U08 (ön-kayıt sürüm 5; md. 66a–z)

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-07 · **Depo:** `2000c75` (git pull sonrası; çalışma ağacı temiz)

**Denetlenenler:**
- `betikler/u08_sinif.py` · `tablolar/u08_sinif.json` · `betikler/u08_kontrol.py` (1280 satır, tamamı okundu)
- `notlar/ONKAYIT_U08.md` sürüm 5 · `notlar/U08_BETIK_RAPORU.md` · `ciktilar/u08_yapay.*`
- `betikler/u08_1018_null_deneme.py` — SHA'sı doğrulandı, kodu satır satır okunmadı; görev 3'teki N2 karşılaştırması `u08_kontrol.py`'nin `st1018()`'ine karşı yapıldı.
- Kararlar: md. 57, 65, 66a–z.

**Körlük:** gerçek veride istatistik, p ya da sınıf dağılımı hesaplanmadı. `--kos` çalıştırılmadı. `u08_sinif.json` yalnız iki şey için açıldı:
`defter.json` ile alan alan eşlik denetimi (sayı özeti yok) ve "ham ≠ ana" sayısı (76; md. 65'te zaten yazılı).
Bütün yapay denemeler `/tmp` altında, bu raporun dışında hiçbir dosya yazılmadan yapıldı.

**SHA-256 doğrulaması** (rapor § "SHA-256 (sürüm 5)" ile aynı):
`u08_kontrol.py` 555b4e6d… · `u08_sinif.py` c075c379… · `u08_sinif.json` 435cddba… · `ONKAYIT_U08.md` 4929fec1… · `u08_yapay.json` 700e6bdf… ·
`u08_yapay.txt` 53fa3fae… · `u08_1018_null_deneme.py` 15f65cdf… · `u08_1018_null_deneme.json` 67802c1b… — hepsi ✔.
Ortam: numpy 2.5.3.

## HÜKÜM: KOŞULLU GEÇER

Engelleyici bulgu yok. Betik ön-kayda satır satır sadık. Bağımsız yeniden denemeler betik raporuyla tutarlı. Dondurmadan önce:

| # | Koşul | Tür |
|---|---|---|
| K1 | `--kos` parmak izlerini yalnız kaydediyor, **doğrulamıyor**. §9 "koşu öncesi `sha256sum` ile doğrulanır" der. Betik koşudan önce şu dosyaların SHA-256'sını donmuş değerlerle karşılaştırıp tutmazsa durmalı: `u08_kontrol.py`, `u08_sinif.py`, `u08_sinif.json`, ön-kayıt, `veri/kuran_veri.json`, `betikler/defter.py`, md. 56h'deki beş T2 girdisi. Aynı yerde numpy sürümü de assert edilmeli (`== '2.5.3'`), çünkü bit düzeyinde tekrar `Generator.permuted` ve `integers` algoritmalarının sürümüne bağlıdır. Donmuş değerler betiğe sabit olarak yazılırsa betiğin kendi SHA'sı döngüye girer; bu yüzden ayrı bir `tablolar/u08_parmak.json` önerilir (kendi SHA'sı §9'da). | önemli |
| K2 | §9 yer tutucuları doldurulmalı ve şunlar eklenmeli: numpy 2.5.3, Python 3.13.18, `CHUNK = 30.000` (md. 66z-6), `U08_BETIK_RAPORU.md` ve `u08_1018_null_deneme.py` / `.json` (md. 66y kalibrasyon kanıtı). | önemli (dondurma işi) |
| K3 | S5-1 (§0.1-17) kullanıcı onayı bekliyor (Seviye 2). Denetçi görüşü: **onaylanabilir** (bölüm 5). | onay |
| K4 | §0.1'e iki tamamlama eklenmeli. Betikte uygulanmışlar ama ön-kayıtta yazılı değiller: (a) "eşiği geçer" = p ≤ 0,05/1040 (`hukum()`, `<=`); (b) null ortalaması / sd'si ve bootstrap kovaryansı ddof = 0 (önceki raporun ddof notu). | küçük |

---

## 1. Ön-kayıt ↔ betik eşlemesi (satır satır)

| Ön-kayıt | Betik | Durum |
|---|---|---|
| §1.1 `kafiye()` aynen; ana = + U+0653 aynı adımda; NFC yok (K2) | `u08_sinif.py` `kafiye`, `kafiye_ana`. Düzenli ifade kod noktaları tek tek denetlendi: ham U+064B–U+0652, U+0670, U+06DD, U+06D6–U+06ED; ana aynı + U+0653. `unicodedata`/NFC yok. Son kelime `[ء-ي]` = U+0621–U+064A (defter.py satır 79). | ✔ |
| §1.1 salt-okur doğrulama, 6236 ayet | `u08_sinif.py` assert'leri; denetçi ayrıca bağımsız `kafiye_ana` yazıp 6236 ayette `defter.json fs[0]`'a karşı sınadı: uyumsuzluk 0. `nm` yalnız N'de değişir. | ✔ |
| §1.1 mukattaa 20 ayet (66k), her kolda dışarıda (66l) | `MUKATTAA` (iki betikte de aynı 20); `korpus_kur()` bayrağı listeyle assert ediyor ve ayeti diziden çıkarıyor (bitişik). | ✔ |
| Kol 3 ham / kol 4 ن-م | `sinif='ham'` / `'nm'`; `nm` = Nn/Nm. | ✔ |
| §1.2 baskın: eşit en büyüklerin hepsi (66j-12) | `baskin_siniflar()` | ✔ |
| §1.3 keşif sûreleri | `dis`: 7 {2, 69, 70, 74}, 114 {8}, 509 {24}, 1018 {35}, 1042 {2}; kol 1'de boş. | ✔ |
| §1.4 çift koruyan (114, 509, 1042 kol 0, 1, 3, 4, betimleme) | `ae_karistir` (Euler / Wilson, düzgün). Denetçinin kendi tam sayımı iki yeni dizide: 36 ve 45 geçerli dizi, ki-kare 33,0 (df 35) ve 39,4 (df 44), geçersiz çekim 0. | ✔ |
| §1.4 kol 2 bağımsız permütasyon (114, 509, 1042; 1018 md. 66s) | `null='perm'` | ✔ |
| §7 1018 ana null döngüsel (66y) | `dongu_hepsi` + `integers(0, n, B)`; satır k = k kadar kaydırma; gözlenen satır 0. | ✔ |
| §1.5 B = 420.000; p = (#+1)/(B+1); iki yönlü | `B_KOSU`, `p_sayim()` | ✔ |
| §1.5 mid-p (66u K3): R = gözlenen ∪ B, payda B+1 | `midp_pay()`: tamsayı pay 2·#> + #=, payda 2(B+1). Çekimin kendisi R'de ve eşitlikte sayılır; sabit sûrede 0,5. | ✔ |
| md. 66h birleştirme: eşit ağırlık, ortak tur, küçük uç | `birlestir()` (tamsayı toplam; `p_sayim(..., 'alt', tam=True)`) | ✔ |
| Yön (C3): 114 / 509 / 1042 üst; 509 kol 2 runs alt (66w); 7 ρ < 0; 1018 G üst | `YON`, `yonler`, `hukum.ozet` | ✔ |
| Hüküm (66p, C2): ana geçmezse "desteklenmedi"; yalnız `tur == 'duyarlilik'` kollar kırılganı tetikler; 509 kırılgan olamaz | `hukum()` | ✔ (eşik ≤ — K4a) |
| Kol listeleri | 7: 0, 1, 3, 4, 5 (kol 2 yok) · 114: 0–4 duyarlılık, 6 (5 / ≥4), 7 (7 / ≥6) · 509: 0 ana, 1–4 betimleme · 1018: 0–4, 6, 7 · 1042: 0–4, 6, 7, 8 | ✔ §12 / §15 ile aynı |
| Uygunluk | 114: n ≥ w+1 ve ≥ eşik sınıf · 509: ≥ 3 sınıf · 1018: n ≥ 6 (kol 6: ≥ 10) · 1042: n ≥ k ve ≥ k sınıf (kol 6 ana gibi). Hepsi kol başına, kolun sınıfıyla. | ✔ |
| 114 ölçü (66t): yalnız pencere sonrası koşu; en büyük; yoksa 0 | `st114`: pencere çeşitliliği `onceki()` ile; `rf[:, w + a]` ileri koşu; sûre sonunda biten pencere sayılmaz. | ✔ |
| 509: en uzun baskın-dışı koşu + runs; runs kol 0, 1, 3, 4'te yalnız gözlenen; kol 2'de mid-p + 66h (66w) | `st509`; `aday_midp` (i == 1 ve kol ≠ 2 → birleştirme yok) | ✔ |
| 509 Σz / NPC-Fisher (C4, §0.1-8): kol 0 turları; σ_s = 0 dışarıda; üst kuyruk | `sz_npc()` | ✔ |
| 1042 ölçü; kol 1 maske (YENİ-8, S2-3); kol 6 en uzun "her ayet farklı" (üst kuyruk, 66z-8); k = 3 / 5 | `st1042`, `maske_2`, `st1042_farkli` | ✔ |
| 1042 uzunluk eşli (C5, 66z-4) | `uzunluk_esli()`: kol 0 uygunları, kendisi hariç, (|Δn|, sûre no) sırası, ilk 4 | ✔ |
| 7: P, E, D kesin; ortalama sıra; etiket permütasyonu; Fisher-z se 1/√(S−3); bootstrap (66z-1) | `saflik`, `spearman_tam`, `aday_7`, `bootstrap_7` | ✔ |
| 427 / 466 analitik, yalnız ana sınıf, p yok | `betimle_427_466()`; regresyon ln n ile yapılıyor. Artık sırası taban seçiminden bağımsız. | ✔ |
| Tohum `[aday, sûre, kol]`, bootstrap `[aday, 9000+kol]`, tekillik assert (C10) | `TohumKaydi` (sondaki sıfırlar atılarak). 509 runs bootstrap'ı `[509, 9000+kol, 1]`. Gerçek koşu şemasında çakışma yok. | ✔ |
| `PYTHONHASHSEED=0` | `ortam_kontrol()` → yoksa çıkış | ✔ |
| C15 değişkenliği olmayan sûre sayısı | `degiskenliksiz_sure` | ✔ |
| Keşif sûresi tek başına (C9, 66z-3) | `kesif_tek_basina` kol 1 tablosundan | ✔ |
| §1.7 elenenler | `elenenler_yaz()` (yalnız `--kos`) | ✔ |

**Ön-kayıtta olmayan karar:** yok. Uygulama eşdeğerlikleri doğru:
- Tamsayı pay, 1e-9 toleransıyla özdeş.
- 1042'de oran yerine sayı kullanılıyor; payda sûre içinde sabit olduğundan sonuç aynı.
- 7'de kovaryans payıyla karşılaştırma yapılıyor; payda sabit olduğundan sonuç aynı.

Yazılı olmayan iki küçük seçim K4'te.

Bir not (karar gereği, koşul değil): 1018 kol 7'de pay "R(j) dışı" ayetlerden sayılıyor, payda ise n − L. Payda kesimi içeren koşunun ön parçasını da içerir. Bu tam olarak md. 66y'nin metni; tutarlı ama asimetrik. Raporda bir cümleyle belirtilmesi yeter.

## 2. `--kos` koruması (kod okunarak; çalıştırılmadı)

- `main()`'de `--yapay` / `--kos` birbirini dışlar ve biri zorunludur. `--kos` → `kos_kip()`. İlk deyim `U08_KOSU_ONAYI != 'evet'` ise `sys.exit`. Bu deyim, `ortam_kontrol()`'den, SHA hesabından ve `u08_sinif.json` okunmasından ÖNCE gelir.
- Modül düzeyinde veri okuyan kod yok. Denetçi modülü `import` ederek kullandı; hiçbir dosya açılmadı.
- `SINIF_TABLO` yalnız `kos_kip()` içinde okunuyor (grep: satır 1231, 1233). `--yapay` gerçek tabloyu açmıyor.
- **Sonuç:** koruma koşuyu gerçekten engelliyor. Ancak bu teknik değil usulî bir korumadır: ortam değişkenini koyan herkes geçer. Ayrıca girdi bütünlüğünü sınamıyor (K1).

## 3. N2 (`st1018`) ↔ md. 66y — bağımsız yeniden uygulama

Denetçi md. 66y / §7 metninden, betiğin `st1018_tek()`'ine bakmadan kendi başvuru fonksiyonunu yazdı:
- y = x[k:] + x[:k], kesim sonda.
- L = sondan geriye aynı sınıf.
- Ön parça = baştan ileri aynı sınıf, R = L + ön parça.
- Gösterge: L ≥ Lmin, n − L ≥ Pmin ve sınıf R dışında yok. Kol 7'de bu son koşulun yerine 10·(dışarıdaki) < n − L.
- Tek sınıflı dizide gösterge 0.

| Deneme | Kesim | Uyuşmazlık |
|---|---|---|
| 4.000 rastgele dizi (iid ve bloklu; n 1–29; K 1–4) × (3/3 yok, 5/5 yok, 3/3 pay) | — | — |
| n ≤ 8, K ≤ 3 bütün diziler (tam sayım) × (3/3 yok, 3/3 pay, 2/2 yok) | — | — |
| **Toplam** | **394.092** | **0** |

Elle bakılan örnekler:
- [1,1,0,0,0,2,2,1,1,1] k = 0 → 1. Bu, md. 66y'nin sapma durumu (aynı sınıfla başlayıp biten, başka yerde olmayan sınıf).
- [0,1,1,1,0,2,2,2] → 1.
- [5,5,5,1,2,3,4,5] → 0. Burada R = 4, sınıf sayısı 4, ama L = 1 < 3.

**Sonuç:** `st1018` md. 66y tanımına uyuyor. Döngüsel null'da satır k'nın kesim k'ya karşılık geldiği de doğrulandı.

## 4. Yapay sonuçların bağımsız tekrarı (farklı tohum, farklı üreteç)

Denetçinin kendi Markov üreteci kullanıldı:
- Dirichlet(0,7) geçişler, kalıcılık karışımı, 100 adım ısınma.
- 80 sûre, n U{5..149}, K U{2..6}.
- Tohum `[31337, r]`, çekim eki `(5, r)`.
- Betiğin test fonksiyonları kol 0 biçiminde çağrıldı. Keşif dışlaması yok.

| Test (null) | Tekrar × B | ret 0,05 | ret 0,10 | ret 0,01 | ort. p | Betik raporu (ret 0,05) |
|---|---|---|---|---|---|---|
| 1018 N2, kalıcılık U(0, 0,8) (S1 benzeri) | 200 × 1.000 | 0,045 | 0,065 | 0,000 | 0,587 | 0,025 |
| 1018 N2, kalıcılık U(0,6, 0,9) (S5 benzeri) | 200 × 1.000 | 0,060 | 0,100 | 0,015 | 0,547 | 0,050 |
| 114 kol 0 | 300 × 1.000 | 0,050 | 0,093 | 0,003 | 0,497 | 0,050 |
| 509 kol 0 | 300 × 1.000 | 0,060 | 0,113 | 0,013 | 0,523 | 0,040 |
| 1042 kol 0 | 300 × 1.000 | 0,053 | 0,120 | 0,007 | 0,488 | 0,050 |
| 7 kol 0 | 300 × 1.000 | 0,013 | 0,020 | 0,003 | 0,764 | 0,005 |

Binom se ≈ 0,015 (200 tekrar) / 0,013 (300 tekrar).

**Tutarlı:**
- 114, 509 ve 1042 kalibre.
- 1018 N2 iki kalıcılık düzeyinde de md. 66x ölçütünün (≤ 0,075) altında. S5 benzeri kurulumda 0,060 sınıra yakın ama içeride.
- 7 tutucu (raporla aynı yön; §2 yorum notunun öngördüğü yapısal etki).

## 5. S5-1 (1018 kol 2'de N2 göstergesi) — görüş

**Tutarlı, onaylanabilir.**
- md. 27(14c): kollar tek etkenlidir. Kol 2'nin md. 66s ile değişen tek etkeni null'dur.
- Gözlenen istatistik kol 0 ile aynı kalmalı. md. 66y gözlenen göstergeyi döngüsel tanımla yeniden tanımladığı için, kol 2'de sürüm 4 doğrusal göstergesini kullanmak ikinci bir etken (gösterge tanımı) eklerdi.
- md. 66y'nin "kol 2 (bağımsız permütasyon, 66s) değişmez" ifadesi null'u anlatıyor; göstergeyi değil. Okuma bu yüzden kararla çelişmiyor.
- Bağımsız permütasyon değiştirilebilir bir null'dur; herhangi bir istatistik için, döngüsel olanlar dahil, geçerlidir.
- Betik raporuna göre iid veride ret 0,000 / ort. p 0,93 (tutucu, kesikli G). Geçerliliği bozmaz.

## 6. Dondurma öncesi eksikler

- **§9:** yer tutucular boş. K1 ve K2'deki SHA listesi, numpy 2.5.3, Python 3.13.18 ve `CHUNK = 30.000` eklenmeli.
- **CHUNK ve çağrı sırası:** betikte sabit (`CHUNK`, `tumu()` sırası 7 → 114 → 509 → 1018 → 1042, kol listeleri sırayla). md. 66z-6 ile donar. Betikte assert yok; SHA dondurması bunu kapsar.
- **numpy sürümü:** `ortam_kontrol()` yalnız kaydediyor. `--kos`'ta eşitlik assert'i gerekiyor (K1).
- **Bayat metinler (küçük):**
  - `u08_kontrol.py` başlık satırı "ONKAYIT_U08 sürüm 4 + md. 66v, 66w" diyor.
  - ONKAYIT §0'da "Sıra: sürüm 4 → yeniden denetim → …" satırı bayat.
  - Bu ikisi dondurmadan önce düzeltilirse betiğin SHA'sı değişir; yeniden yapay koşu gerekmez (yalnız yorum satırı).
- **Süre:** rapordaki ≈ 0,7 saat tahmini oturum kotası için sorun değil. Bellek tepe ≈ 1–1,5 GB.
- **Otomatik:** önceki denetimlerden beri depo betikleri dışında değişen bir şey yok. `turkce_denetim` bu turda yeniden koşulmadı (U08 dosyaları kök tablosuna dokunmuyor).
