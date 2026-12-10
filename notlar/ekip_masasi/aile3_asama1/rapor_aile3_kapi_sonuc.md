**HÜKÜM: GEÇERLİ KOŞU.** (Kapının geçip geçmemesinden bağımsız; aşağıdaki K-1…K-4 kayıt eksikleri geçerliliği bozmaz, giderilmesi önerilir.)

# Denetim — Aile 3 Aşama 1 tam kapı koşusu çıktısı (kapı-2, Windows AMD64)

**Tarih:** 2026-12-10 (Mercek Oturum 25, kripto hattı). **Denetçi:** bağımsız; işi yapanın gerekçeleri görülmedi.
**Denetlenen:** commit `eb28448a` — `ciktilar/aile3/t3_kapi_onkayit.json` (SHA256 `b2eb8225dc9d7a0fb43920d5b3911a716752fdbe5b709ccad6f595a0e93499bd`, 715 794 bayt) ve
`ciktilar/aile3/t3_kapi_onkayit.gunluk.json` (SHA256 `a3083d460db1cf9899b3d51f033edd661084e6aed3fa8e6b9433f6d6b0668257`). İki SHA `sha256sum` ile ölçüldü, görevdekiyle aynı.
`git show --stat HEAD`: commit yalnız bu iki dosyayı ekliyor (47 164 satır).
**Körlük:** `veri/` açılmadı; `--kapi` / `--guc` başlatılmadı. Linux'taki birim yeniden üretimleri kapı dosyasının körlük kancası kurulu ve canlı iken yapıldı (`kanca_canlilik()` → `[]`; sonda `modul_denetimi` → `[]`).
`turkce_denetim.py` / `anahtar_denetim.py` / `boyut_denetim.py` koşulmadı: ilk ikisi `veri/` okur (görevde yasak), commit `tablolar/`'a ve okuma metnine dokunmuyor.
Denetim betikleri depo dışında: `/tmp/dks/yeniden.py` (karar yeniden hesabı), `/tmp/dks/v8.py` (V-8 + serileştirme), `/tmp/dks/birim.py` (Linux birim yeniden üretimi). Depoya yazılan tek şey bu rapor; commit atılmadı.

## 1. Yapılandırma (md. 119, §3.1, §3.3, §12)
| Denetim | Sonuç |
|---|---|
| `yapilandirma_sha256` = kanonik(`yapilandirma`) SHA'sı (sort_keys, ensure_ascii=False, `(",",":")`) | **eşit** (`2adf8834…1684`) |
| `bagimliliklar` (5 dosya) = bugünkü dosyaların `sha256sum`'ı | **5/5 eşit:** `aile3_t3_kapi.py` 46f666cf… · `aile3_t14_guc.py` 1e8b2cf0… · `aile3_donusum.json` 2853580d… · `d3.json` 625e5d58… · `d3b.json` 4a3b2ce9…; beşi de ön-kayıt §3.1 tablosuyla da eşit. Liste §3.3'teki bağımlılık listesiyle birebir (mt_sentetik.py ve aile3_t3.py yok — doğru). |
| `kapi_surum` | `kapi-2` |
| `ortam` | python 3.13.18, numpy 2.5.3, scipy 1.18.1 (= §12) + `platform: Windows`, `makine: AMD64` (Y-8) |
| kip / kök / R / B / seçim | `kapi` / 94 / 500 / 99 / [1..9] |
| sabitler | Q 20, D_MIN 1, `kat_P`, `komsu_sinif`, KENAR_SABIT true, ESIK_I 37, ESIK_II [5, 234], V7_EN_COK 5, ESIK_III 0,179 — §8.2 ile aynı |
| `dz_sha256` | `2c7a3aee…f8da` = §8.2 V-8 (b) yazılı SHA; vektörü ön-kayıttaki metinden yeniden serileştirip hash'ledim → eşit |
| `dil_ornegi_tohumlari` | [20261208, 94, 3/4/5, 1000] (§8.2 D3c uygulama kuralı 1) |
| Dosya biçimi | `json.dumps(d, ensure_ascii=False, indent=1) + "\n"` yeniden serileştirmesi dosyayla **bayt eşit**; CR baytı yok (elle düzenleme / CRLF izi yok) |

## 2. Birim ve tohum sayıları
- 9 koşulun her birinde `tekrarlar` uzunluğu 500 ve `i` dizisi tam olarak 0..499 (eksik / yinelenen / sırasız birim **yok**). Toplam **4 500** birim (8 × 500 + K6 500).
- `tohum_sayisi_tekil` = 882 607. Bağımsız beklenti: birim başına alt 1 + alt 2 (2 tohum) + parça başına alt 3 ve alt 4 (2 × parça) + k = 9'da parça başına alt 5 →
  Σ = **882 607**, çıktıyla **tam eşit**. Betik birleştirmede tekilliği assert ettiği için bu, her birimin tohum listesinin tam ve çakışmasız olduğunu gösterir
  (D1 / D2 dil örneklerinin kendi sabit tohumları TohumKaydi'ne girmiyor; sayıma da girmiyor — tutarlı).
- Koşulamayan tekrar: 9 koşulun hepsinde **0** (`r_M` / `r_S` None olan birim yok).

## 3. Kapı kararı — bağımsız yeniden hesap (yalnız `tekrarlar` alanından; §8.2 md. 112b)
Kesişim kararı her birim için `r_M`, `r_S`, `P_M`, `P_S`'den yeniden kuruldu: 20·(r+1) ≤ 100 (r ≤ 4) iki null'da da ve `kat_P` (P_M | P_S ya da P_S | P_M).
**4 500 birimin hepsinde çıktıdaki `kesisim` ile aynı** (uyumsuz 0). Ölçütler: (i) x ≤ 37; (ii) 5·Σ(max(r_M, r_S)+1) ≥ 234·n (tamsayı; B1); V-7 koşulamayan ≤ 5.

| k | koşul | x (i) | Σ | 5Σ vs 234n = 117 000 | p_∩ ort. | (i) | (ii) | V-7 | koşul |
|---|---|---|---|---|---|---|---|---|---|
| 1 | D1 | 20 | 24 130 | 120 650 | 0,4826 | ✓ | ✓ | 0 | GEÇTİ |
| 2 | D2 | 17 | 27 110 | 135 550 | 0,5422 | ✓ | ✓ | 0 | GEÇTİ |
| 3 | D3 | 16 | 25 485 | 127 425 | 0,5097 | ✓ | ✓ | 0 | GEÇTİ |
| 4 | D3b | **106** | 8 419 | 42 095 | 0,1684 | **✗** | **✗** | 0 | **DÜŞTÜ** |
| 5 | D3c | 18 | 11 030 | 55 150 | 0,2206 | ✓ | **✗** | 0 | **DÜŞTÜ** |
| 6 | het γ 0,15 | 14 | 27 822 | 139 110 | 0,5564 | ✓ | ✓ | 0 | GEÇTİ |
| 7 | het γ 0,3 | 22 | 27 404 | 137 020 | 0,5481 | ✓ | ✓ | 0 | GEÇTİ |
| 8 | D3c iskelet izdüşümü | 20 | 11 518 | 57 590 | 0,2304 | ✓ | **✗** | 0 | **DÜŞTÜ** |
| 9 | D3v (K6 kol kapısı) | 16 | 22 008 | 110 040 | 0,4402 | ✓ | **✗** | 0 | **DÜŞTÜ** |

- Her koşulda çıktıdaki `kesisim_desteklendi_sayisi`, `kosulabilen_n`, `toplam_r_kesisim_arti_1`, `p_kesisim_ortalamasi`, `olcut_i/ii_gecti`, `V7_gecti`, `kosul_gecti`, `kosulamayan_tekrar`
  ve betimleme sayımları (`markov/sozcuk_p_le_005`, `markov/sozcuk_p_ort`, `P_yildiz_esit`, `P_yildiz_ayni_ya_da_kati`) yeniden hesapla **farksız**.
- **Ana kapı:** düşen = **[4, 5, 8]** (yeniden hesap = çıktı); `ana_kapi.gecti = false` doğru.
- **K6 kol kapısı (k = 9):** düşüren ölçüt **yalnız (ii)**: 5 · 22 008 = 110 040 < 117 000 (p_∩ ort. 0,44016 < 0,468); (i) 16 ≤ 37 ve V-7 (0) geçiyor.
- Koşul 4 hem (i) hem (ii)'den, koşul 5 ve 8 yalnız (ii)'den düşüyor. Hiçbir koşulun Σ'sı B1'in ayrışma penceresinde (23 385–23 399) değil; karar kayan nokta / tamsayı okumasına duyarlı değil.
- **(iii) (yalnız rapor):** `m_P_markov` / `m_P_sozcuk` listelerinden yeniden kurulan yanlı-P kümeleri ve `kat_P` çiftleri 9 koşulda çıktıyla aynı; aşılan koşullar 1, 4, 5, 6, 7, 8, 9 (2 ve 3'te aşılmadı).
  V-8 bloğu tam olarak aşılan koşullarda var. **Sınır:** m_P'lerin kendisi birim z vektörlerinden hesaplanır; z'ler son çıktıda yok (yalnız ara kayıtta) → m_P bu çıktıdan bağımsız yeniden hesaplanamaz (bkz. K-3).
- **V-8 (yalnız betimleme)** yeniden hesaplandı (scipy 1.18.1): Clopper–Pearson iki yönlü %95, Pearson(m_P^S, Δz_P), örtük tek null boyutu (c = 3,0708) — 7 koşulda çıktıyla en büyük fark 2,8·10⁻¹⁷; `b_dz_P` ön-kayıt vektörüyle eşit.

## 4. Çapraz platform: Linux'ta birim düzeyinde yeniden üretim
Ortam: Linux x86_64, Python 3.13.18 / numpy 2.5.3 / scipy 1.18.1 (= §12), `PYTHONHASHSEED=0`, OMP/OPENBLAS/MKL/NUMEXPR = 1, cwd `/tmp`, kapı dosyası içe aktarılıp `kanca_kur(False)` ile körlük
kancası kuruldu; `kapi_birimi(k, i, 94, 99, TohumKaydi())` doğrudan çağrıldı (kapı-2'nin kendi kodu, 46f666cf…). Karşılaştırılan alanlar: parça, harf, r_M, r_S, P_M, P_S, kesişim.

| birim (k, i) | neden seçildi | Linux = Windows | tohum sayısı | süre |
|---|---|---|---|---|
| (1, 0) | D1; r_M = 15, r_S = 4 (sıfırdan farklı sıralar) | **EŞİT** | 178 | 19 sn |
| (4, 0) | D3b; r_S = 24 | **EŞİT** | 172 | 17 sn |
| (4, 1) | D3b; kesişim True | **EŞİT** | 186 | 16 sn |
| (5, 78) | D3c; kesişim True, r_S = 1 | **EŞİT** | 194 | 16 sn |
| (7, 250) | het 0,3; r_M = 29, r_S = 62 | **EŞİT** | 186 | 17 sn |
| (8, 499) | iskelet izdüşümü; son birim | **EŞİT** | 180 | 17 sn |
| (9, 0) | K6 D3v; ayet bölütleme yolu | **EŞİT** | 263 | 46 sn |
| (9, 17) | K6 D3v; kesişim True | **EŞİT** | 257 | 42 sn |

**8 / 8 birim Windows sonucuyla birebir eşit** (sıra istatistikleri B = 99 vekille hesaplandığı için r değerlerinin eşitliği vekil akışlarının eşitliğinin güçlü kanıtıdır;
z vektörleri çıktıda olmadığından z düzeyinde karşılaştırılamadı). Tohum sayıları 2 + 2·parça (+ parça, k = 9) kuralıyla da tutuyor.

## 5. mt_sentetik.py / junction
- Kapı dosyasında `mt_sentetik.py` yalnız `oz_sinama()` içinde (sat. 1568) `modul_yukle` ile açılıyor; `--kapi` yolu (`calistir` → `kosucu` → `_isci` → `kapi_birimi`) onu yüklemiyor.
  `KAPIDA_YUKLENMEZ` (sat. 103) ve her birimden sonra `modul_denetimi(kapi_kipi=True)` (sat. 1197) yüklenmiş olsaydı koşuyu durdururdu. Sabit yol (`K = "/home/claude/claude_kuran_okuma"`)
  yalnız `mt_sentetik.py` sat. 8'de; kapı dosyası `K`'yi `__file__`'dan `realpath` ile türetiyor (sat. 52). Linux yeniden üretiminde de `modul_denetimi` boş döndü.
  → Junction tam kapı sonucuna girmiyor; yalnız öz-sınamanın Windows'ta koşabilmesini sağladı.

## 6. Sürdürme koşusu sonucu değiştirdi mi
- `.gunluk.json`: `bu_oturumda_hesaplanan_birim: 0`, `surdurmede_hazir_birim: 4500`, `duvar_saati_sn: 3` → ikinci koşu hiçbir birim hesaplamadı.
- Kod yolu (sat. 1229–1290): sürdürmede önce ara `yapilandirma.json`'un SHA'sı bu koşununkiyle karşılaştırılır (tutmazsa DURDU) → ikinci koşu aynı yapılandırma SHA'sıyla (aynı bağımlılık
  SHA'ları, aynı ortam ve platform) başladı; 4 500 birimin her biri `birim_dogrula` ile (yap_sha, birim kimliği, tohum şeması) yeniden denetlendi; birleştirme yalnız ara kayıtlardan,
  birim sırasıyla, rastgelelik ve süre alanı olmadan kurulur → aynı ara kayıtlardan aynı makinede **deterministik** aynı bayt. Ayrıca çıktının kendisi (bölüm 3) iç tutarlı ve
  kullanıcının ilk koşu bitişinde bildirdiği son satır (`dusen [4, 5, 8]`, K6 `false`) bugünkü çıktıyla aynı.
- **Sınır (dürüst):** ilk koşunun yazdığı çıktı dosyasının SHA'sı kayıtlı değil; "bayt eşit" yalnız kod yolu + son satır eşitliğiyle gösterilebiliyor, doğrudan iki SHA karşılaştırmasıyla değil (bkz. K-1).

## 7. Windows'a özgü anomali taraması
- Eksik / yinelenen birim yok; tohum toplamı tam; koşulamayan tekrar 0; parça sayıları 78–102, harf aralıkları koşullar arasında tutarlı (k = 9'da sonek eki yüzünden ≈ 330–336 bin, beklenen).
- CRLF / kodlama izi yok; serileştirme betiğin kendi biçimi.
- Süre: ≈ 5 sa 16 dk × 13 işçi ≈ 68 işçi-saat ⇒ birim başına ≈ 55 sn; Linux'ta aynı birimler 16–46 sn. Windows / SMT çekirdek paylaşımıyla uyumlu; sonucu etkilemez (işçi sayısı yapılandırmaya girmez,
  paralel = seri öz-sınama 13 ile gösterilmişti).

## 8. Bulgular (hiçbiri geçerliliği bozmaz; düzeltme yöneticinin)
- **K-1 (kayıt, önerilen):** `t3_kapi_onkayit.gunluk.json` sürdürme koşusuyla üzerine yazıldı; özgün süre (§13 madde 2 "süre `.gunluk.json`'da") ve ilk koşunun başlatma satırı ("0 hazır, 4500 bekliyor")
  yalnız kullanıcının `$HOME\Documents\kapi_kosu_gunluk.txt` Tee günlüğünde. Öneri: Tee günlüğünden (Append kipinde iki koşu da orada) (a) ilk koşunun başlatma satırı, (b) son ilerleme satırı (geçen süre),
  (c) iki son JSON satırı, (d) ikinci koşunun "4500 hazır (sürdürme), 0 bekliyor" satırı kapanış notuna ya da `ciktilar/aile3/t3_kapi_onkayit.gunluk_ozgun.txt` benzeri bir yan kayda aynen aktarılsın;
  mümkünse Tee günlüğünün kendisi de SHA'sıyla depoya alınsın. Bugünkü `.gunluk.json` "3 sn / 0 birim" gösterdiği için kayıtta bunun ikinci koşu olduğu yazılmalı (commit iletisinde yazıyor; kapanış notunda da tekrarlansın).
- **K-2 (köken, önerilen):** dosyalar "salt okur köprü" ile aktarıldı. Windows tarafında `Get-FileHash -Algorithm SHA256 ciktilar\aile3\t3_kapi_onkayit.json` değerinin `b2eb8225…` olduğu kullanıcıdan
  alınıp kayda yazılsın (aktarım sırasında satır sonu / kodlama değişmediğinin kanıtı; bu denetim yalnız depodaki dosyayı sınayabildi — CR yokluğu ve bayt eşit yeniden serileştirme dolaylı destek).
- **K-3 (arşiv, önerilen — güç ölçümünden ve dondurmadan önce):** `ciktilar/aile3/ara/t3_kapi/` (4 500 birim + `yapilandirma.json`) depoda yok. m_P / (iii) / V-8'in dayandığı birim z vektörleri
  ve tam tohum listeleri yalnız orada. Öneri: Windows'ta dizin silinmesin; zip + SHA256 ile arşivlensin (depoya ya da kayıtlı bir yere). Bu yapılmazsa (iii) ve V-8 sayıları ileride bağımsız
  yeniden hesaplanamaz (bu denetimde de hesaplanamadı; yalnız iç tutarlılıkları sınandı).
- **K-4 (kayıt, bilgi):** Windows çapraz parmak izi (§12: `95d78820…` / `c59e30a8…`) kapanış notunda yalnız kullanıcının "hepsinde aynı mesajları aldım" sözüyle kayıtlı; SHA'nın kendisi yazılı değil.
  Bölüm 4'teki 8 birimlik eşitlik bu boşluğu bağımsız olarak kapatıyor; yine de `kapi_parmak.py` çıktısı Tee günlüğünde varsa aynen kayda alınsın.
- **Bilgi:** junction (`C:\home\claude\claude_kuran_okuma`) ve `mt_sentetik.py` sat. 8 sabit yolu kalıcı düzeltme bekliyor (kapanış notu "Ders"). Kapı dosyası değişmeden yapılabilir
  (`mt_sentetik.py` kapının bağımlılığı değil); ama `mt_sentetik.py`'nin SHA'sı (`0d54603d…`) kapı dosyasındaki `OZSINAMA_BAGIMLILIK`'te sabit → o dosya değişirse öz-sınama durur; düzeltme
  kapı dosyası değişikliği (yeni SHA, md. 119 geçersizlik) demektir. Bu kapı koşusu için sorun değil; Kur'an koşusundan önce karar gerektirir.

## 9. Ölçüm / yorum ayrımı
Bu rapor yalnız sayıları doğrular. Neden düştüğü, (ii)'nin hangi yanlılıkla ilişkili olduğu, ön-kayıt §8.2'deki öngörülerle karşılaştırma ve ne yapılacağı denetimin kapsamı dışındadır
(§8.2 "Kapı düşerse": tasarım donmaz, kullanıcıya dönülür; yeni tohumla yeniden koşma yasak).
