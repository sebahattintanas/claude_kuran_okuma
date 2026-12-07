# Betik denetimi (kısa teyit) — K-3 / H1-k2, ONKAYIT sürüm 5, `k3_olcum.py` d6ee6624…

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-07 · **Depo:** `5765c48` (git pull: güncel) · Önceki: `rapor_K3_betik.md` (KOŞULLU GEÇER: K1, C1–C7).
**Okunanlar:**
- `git diff 2d8a129 HEAD -- betikler/k3_olcum.py` (tamamı);
- ONKAYIT sürüm 5 değişen satırları (§5.3, §7, §12, §13.3a, §13.4, T20 x–xii, T21, §16.1);
- KARARLAR md. 72f düzeltme notu.

**Koşulanlar (yalnız /tmp):**
- `--yapay`: gerçek veri dosyası bulunmayan kopyada, 12 derlem.
- `--yapay --iskelet`: 9 girdinin kopyasıyla.
- Karşılaştırmalar: depo çıktıları ve `2d8a129` (sürüm 4) çıktılarıyla.
- `ZORUNLU_PARMAK` ↔ §13.4 listesi.

**Yasaklar:** `--kos` yok; gerçek göstergede ölçü yok; h1_kontrol ve kok_profil açılmadı. Depoya yalnız bu rapor yazıldı.

## HÜKÜM: GEÇER — dondurma kullanıcıya götürülebilir (T21 toplu onayıyla birlikte)

## 1. K1 ve C1–C5 kodda kapandı mı — EVET

| # | Kanıt |
|---|---|
| K1 | `sira_p` (satır 112–117): T_m None ya da sonlu değilse `r = p = None`, `esik_gecer = False`, `tanimsiz = True`. `hitap_hukum` tanımsız merkezde ya da K < 59'da "koşulamadı" veriyor. `degerlendir` tanımsız merkezde etki, GA ve yüzdeliği boş bırakıyor ve betimlemeye "merkez T tanımsız" yazıyor. Ölçü 2'de D = 0 artık hata yerine −∞, yani tanımsız. `birim_sinama` 7 vakada beklenenle uyumlu (NaN, +∞, −∞ ve None → koşulamadı; üst → desteklendi; orta → desteklenmedi; K 58 → koşulamadı). Hem yapay hem iskelet çıktısında `uyumlu = True`. |
| C1 | `_olc_gosterge` gösterge başına V, μ₀, sd₀ ve p̄ (ölçü 1), D, μ₀ ve sd₀ (ölçü 2), Ḡ, μ₀ ve sd₀ (ölçü 3), ayrıca P ve `mc_sd` kaydediyor. `degerlendir` her hücreye `mc_pay` yazıyor. Formül §7'de ve T21'de. |
| C2 | `gercek_kos` çıktı dizinini iki dalda da kuruyor (koşulamadı dalı ve ARA öncesi). `iskelet_denemesi` de kuruyor. Temiz /tmp kopyasında iskelet bu kez çökmeden tamamlandı. |
| C3 | `veri_kur`: her merkezde `Cc − min(Cc, C)` boş değilse `sys.exit`. Gerçek yapıda geçiyor (iskelet koşusu veri_kur'u iki morfolojiyle de çalıştırdı ve durmadı). |
| C5 | `ZORUNLU_PARMAK` 15 yol, `bulgular/aday_bulgular.json` dahil. Betikteki küme §13.4 JSON taslağındaki 15 yolla **birebir** (fark kümesi boş). |

Kapı ve parmak sınaması değişmedi: 15/15 vaka uyumlu (yeniden koşuda da).

## 2. T21 — formül ve seviye

**Formül doğru (delta yöntemi):**
- T1 = (V − μ̂₀) / p̄²; MC hatası μ̂₀'dan gelir, Var(μ̂₀) = sd₀² / P → sd(T1) = sd₀ / (√P · p̄²).
- T2 = log(D / μ̂_D) → sd ≈ sd_D / (√P · μ_D).
- T3 = μ̂_Ḡ − Ḡ → sd = sd_Ḡ / √P.
- Merkez ve havuz lemmaları ayrı tohumlu, yani bağımsız. Bu yüzden payın paydası √(sd_m² + sd_max²) doğru.

**Sınırı (betimleme için yeterli):** Pay yalnız havuzun en büyüğünü hesaba katıyor. Merkeze ikinci en yakın lemma da yakınsa, MC gürültüsünün r'yi değiştirme olasılığı biraz daha büyüktür.
Raporda "|pay| < 2 ise ayrım MC mertebesinde" okuması bu yüzden tutucu bir eşik değil, kaba bir işarettir.
**Seviye 2 (toplu onay).** Hüküm hesabına girmiyor (`hitap_hukum` `mc_pay`'i okumuyor); formül koşudan önce yazılı ve betikte sabit.

## 3. Yeniden üretim (bağımsız)

- **İskelet:** /tmp çıktısı depodakiyle `sure_sn` dışında birebir. Sürüm 4'le ortak bütün özet alanları ve karıştırma denetimi birebir. Karıştırılmış hitap MC payları −49 / −8 / −19; "desteklenmedi" ×3 (beklenen).
- **Yapay:** /tmp çıktısı depodakiyle (fddaeea5…) `sure_sn` ve geçici dizin adı dışında birebir. Sürüm 4'e göre `derlem`, eşli DP / DP'siz ve güç alanları birebir.
  Merkez kayıtlarında değişen yalnız T3 / z3 p ve eşik alanları; null özetinde yalnız `tum/T3` ve `tum/z3` satırları.
- **332 tanımsız merkez açıklaması DOĞRULANDI:**
  - Yeni çıktıda `p_T3 = None` olan merkez **332**. Bunların v medyanı 22, en büyüğü 32; tanımlı merkezlerde medyan 41. Yani bunlar < 5 sûre içi aralıklı seyrek merkezler.
  - Eski çıktıda bu 332 merkezin **332'si** α 0,05'te, **268'i** eşikte "reddedildi" sayılmış. Kalan 64'te havuz K'sı 59'un altına düşmüş, o yüzden eşiği geçmemiş.
  - Tanımlı 4391 merkezde eski ve yeni p_T3 birebir.
  - Aritmetik: α 0,05'te (503 − 332) / 4391 = 0,0389; eşikte (318 − 268) / 4391 = 0,0114 [GA 0,034–0,045 ve 0,009–0,015]. Nominal düzeyde.
  - Üst uç (0,018 / 0) ve hitap benzeri (0,065 / 0) satırları değişmedi; tanımsız merkez yalnız seyrek uçta.
- **Not (denetçinin öz-eleştirisi):** "T3 liberal" okuması sürüm 0'dan beri metindeydi. Benim `rapor_K3_onkayit_0`–`3` denetimlerim bunu sayı olarak doğruladı ama nedenini sorgulamadı.
  Hatanın kaynağı (NaN merkezin r = 0 sayılması) ancak betik denetiminde bulundu. Ders: "liberal" ya da "tutucu" bir kalibrasyon bulgusu kayda geçmeden önce tanımsız (NaN / ±∞) yolların sayımı istenmeli.
  md. 72f düzeltme notu kayıtta; kullanıcının kararı ((a) T3 ana) yanlış bilgiyle verilmişti, ama bilgi T3'ü olduğundan kötü gösteriyordu, yani düzeltme kararı zayıflatmıyor.

## 4. C6 / C7 gerekçesi — KABUL; tanım değişikliği gerekmiyor

- **C6 (T20 x):** Kol 3 ve 4'te merkezin dışında kalan Rab kelimelerinin (11 / 13) komşu sayılması, §5.2'deki "merkezin kendi kelimeleri çıkarılır" tanımının harfî uygulaması. Kollar betimleme ve hükme girmiyor.
  Öteki yol (رَبّ sütununu tümden çıkarmak) da savunulabilirdi, ama hiçbiri tanımı ihlal etmiyor. Seçim T20'de yazılı.
- **C7 (§13.3a sınırlaması):** Merkez ile havuz lemmasını aynı permütasyonla karıştırmak, merkez–bağlam ilişkisini koruyup iskeleti gerçek değere yaklaştırırdı. Körlük gerekçesi doğru.
  md. 72g düşmesinin kod yolu sınandı; gerçekçi örtüşme düzeyi sınanmadı ve bu metinde yazılı.

## 5. Dondurma — kullanıcıya gösterilmesi gereken son özet

**Götürülebilir.** Önce ya da birlikte: T21 toplu onayı (Seviye 2). Dondurma Seviye 3 olduğu için tek tek ve örnekli sorulur.

1. **Test ailesi:** Aile 4, set EK_merkez, aday 1043. 3 test: hitap × ölçü 1 (c², sûre yayılımı), ölçü 2 (birlikte-geçiş derecesi, üst yön), ölçü 3 (sûre içi aralık kümelenmesi, üst yön). Ana evren ham 6236; hitap = okuyucu kuralı + M1 (535 kelime / 373 ayet).
2. **Eşik ve çözünürlük:** 0,05/3 = 1/60. Havuz K = 59 → en küçük p = 1/60 = eşik → **yalnız r = 0 geçer** (hitap 59 eşleşik lemmanın hepsinden yüksek olmalı). Payı sıfır: tek bir tanımsız havuz T'si testi "koşulamadı"ya düşürür.
   NaN ön-denetimi bunu beklemiyor: en az 29 aralık.
3. **Hüküm dili:** "desteklendi" — "Hitap, [ölçü]'nda tür, ayet-varlık ve DP bakımından eşleştirilmiş 59 lemmanın hepsinden yüksek (Kur'an içi; kontrol korpusunda sınanmadı)" · "desteklenmedi" — "… eşleşik rastgele lemmalardan ayırt edilemedi" ("eşdeğer" ya da "merkez değil" denmez) · "koşulamadı" (K_eff < 59 ya da merkez T'si tanımsız).
   Lafız ve Rab: hüküm yok, "betimleme, eşleşme zayıf; ölçü 1'de doğrulayıcı değil". Bütün kollar betimleme; kırılgan tetikleyen kol yok (md. 72i).
4. **Sınırlar:** Sonuç Kur'an içi (md. 53d). Körlük kısmen bozuk: hitap × ölçü 1 havuzunun 26/59'unun yakın akraba ölçüdeki değeri depoda; lafız × ölçü 3. Yapay kalibrasyon kalıp merkezi ve gerçekçi örtüşmeyi içermiyor.
   md. 72f düzeltmesi: yapayda ölçü 3 nominal (0,011). MC payı (T21) betimleme.
5. **Parmak listesi (15 yol):**
   - Metin ve betikler: `notlar/ONKAYIT_K3_H1k2.md`, `betikler/k3_olcum.py`, `betikler/k3_havuz.py`, `betikler/k3_havuz_kural.py`, `betikler/k3_hitap.py`.
   - Tablolar: `tablolar/k3_hitap_kelimeleri.json`, `tablolar/k3_havuz.json` (taslaktan `cp` + `cmp`), `tablolar/morph_duzeltme.json`, `tablolar/rab_gonderge.json`, `tablolar/esma_listesi.json`, `tablolar/aktor_tablosu.json`, `tablolar/nakarat_katmani.json`.
   - Veri ve kayıt: `veri/morph.txt`, `ciktilar/defter.json`, `bulgular/aday_bulgular.json` (aday 1043 eklendikten sonra).
   - Parmak dosyasının SHA'sı KARARLAR'a.
   - Referans çıktılar (parmak dışı, kartta SHA ile): `yapay_kalibrasyon.json` fddaeea5…, `iskelet_denemesi.json` 4919e601…, `parmak_sinama.json` 4f6f8d9a… (üçü de betik d6ee6624… ile üretilmiş).
6. **Sıra (§13.4 a–g):** kullanıcı kararı KARARLAR'a → havuz json adı → aday kaydı → §16.1 dondurma satırı → parmak dosyası → kapı kuru denetimi (`devam` ile, veri okunmaz) → SHA'lar KARARLAR'a → commit + push.
   **Önemli:** Bu sırada ONKAYIT ya da betik değişirse parmak yeniden üretilir. Dondurma satırı ONKAYIT'in son değişikliğidir.
