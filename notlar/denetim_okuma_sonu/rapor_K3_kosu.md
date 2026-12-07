# Koşu sonrası bağımsız denetim — K-3 / H1-k2 tek koşu (Aile 4, set EK_merkez, aday 1043; md. 75)

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-07 · **Depo:** `c0ab522` (main = origin/main, çalışma ağacı temiz)

**Denetlenenler (SHA-256):**

| Dosya | SHA-256 |
|---|---|
| `tablolar/k3_parmak.json` | db4e410a142ac40f1a6d8d91a6ea4b639029a74559a2ffb71188acb6b58d999a ✔ (md. 73a ile aynı) |
| `ciktilar/k3/k3_sonuc.json` | 8b06768b189a3fb3724fa159e1b0b39b4df2748bd0785b84799dc9dad9ea1862 |
| `ciktilar/k3/k3_ara.json` | 8b06768b… (`cmp`: `k3_sonuc.json` ile bayt bayt aynı) |
| `ciktilar/k3/k3_kosu_ekran.log` | adb54e9e580ae93cfba08286a5a7b3bb1da87b21baa12966f026247c39292f67 (`cikis=0`) |

Bağımsız yeniden hesaplar denetçinin kendi kodu ile `/tmp/k3den/` altında yapıldı (`yeniden.py`, `ek.py`). Betiğin işlevleri çağrılmadı. Ağır yeniden koşu
yapılmadı. Depoda bu rapor dışında dosya yazılmadı.

## HÜKÜM: GEÇER

Koşu donmuş zincirle yapıldı. Parmak, betik SHA'sı ve sürümler tutuyor. Donmuş dosyalarda koşudan sonra fark yok. Çıktıdaki 42 hücrenin hepsinde r, K, p, kesirli
karar, Δ, standart etki, yüzdelik ve MC payı bağımsız hesapla birebir aynı. Bootstrap GA aynı tohumla birebir, bağımsız tohumla uyumlu. Hüküm yalnız hitap × kol 0'da
ve §8 diliyle. "Kırılgan" etiketi hiçbir yerde yok. NaN ya da "koşulamadı" durumu yok.
Kritik bulgu yok. Küçük bulgular (C1, C2) kayıt ve yazım düzeyindedir, sonucu etkilemez.

## 1. Parmak bütünlüğü ve donmuş zincir

- `sha256sum tablolar/k3_parmak.json` = db4e410a…999a, md. 73a ile aynı.
- Parmaktaki **15 yolun 15'i** şu anki dosyalarla aynı (uyuşmaz 0): `k3_olcum.py` d6ee6624…, `k3_havuz.py` 8033ce0c…, `k3_havuz_kural.py` 4b3d4e95…,
  `k3_hitap.py` 480b3e09…, `ONKAYIT_K3_H1k2.md` c0544a70…, `k3_havuz.json` 32dd05bd…, `k3_hitap_kelimeleri.json` 64bb054e…, `aday_bulgular.json` b80a270b…,
  `defter.json` b856c3cf…, `morph.txt` 742bfac5…, `morph_duzeltme.json` 67fb51c6…, `rab_gonderge.json` abbaa369…, `esma_listesi.json` 19fb1b12…,
  `aktor_tablosu.json` **8b755d99…**, `nakarat_katmani.json` e77b7c40… (aktör tablosu önekinin md. 73a'daki yazımı için bkz. C1).
- `_meta.betik_sha` = d6ee662487752acc…3d32a = parmaktaki `betik_sha` ve parmaktaki `betikler/k3_olcum.py` SHA'sı.
- `_meta.surum` python 3.13.18 · numpy 2.5.3 · scipy 1.18.1 = parmak. `_meta.P` 2000 = parmak. `_meta.kip` "kos". `_meta.havuz.kaynak` `tablolar/k3_havuz.json` (donmuş liste).
- `git diff baafb9b -- notlar/ONKAYIT_K3_H1k2.md betikler/ tablolar/` **boş**. `git diff --stat baafb9b HEAD` yalnız şunları gösteriyor: `k3_ara.json`, `k3_sonuc.json`,
  `k3_kosu_ekran.log` ve `KARARLAR_okuma_sonu.md` (+8 satır, md. 75).
- `_meta.K_eff_on_denetim` = 59. Hitap havuzunda en az sûre içi aralık 29 (≥ 5), merkez 312.

## 2. Ana hücreler (hitap × kol 0) — bağımsız yeniden hesap

Kural: §7. r = #{X : T_X ≥ T_m − tol}, tol = 1e-9·max(1, |T_m|). Havuz donmuş `k3_havuz.json` `ham6236.merkez.hitap.havuz` (59 lemma). md. 72g'deki 8 lemma
(قَوْم ناس ذُو رَسُول سَماء كافِر نار نَفْس) için düşülmüş göstergenin T'si kullanıldı. Düşülmüş v'ler: 310 / 204 / 140 / 289 / 296 / 151 / 137 / 267, §4.5 tablosuyla aynı.
Karar kesirli: 60·(r + 1) ≤ K + 1.

| Hücre | T_m | r | K | NaN | p (kesir) | 60(r+1) ≤ K+1 | Hüküm (çıktı) | Denetçi |
|---|---|---|---|---|---|---|---|---|
| hitap × ölçü 1 (c²) | 0,78473 | 6 | 59 | 0 | 7/60 = 0,1167 | 420 ≤ 60 yanlış | desteklenmedi | ✔ |
| hitap × ölçü 2 (birlikte-geçiş) | 0,01139 | 8 | 59 | 0 | 9/60 = 0,1500 | 540 ≤ 60 yanlış | desteklenmedi | ✔ |
| hitap × ölçü 3 (sûre içi aralık) | 0,20888 | 19 | 59 | 0 | 20/60 = 0,3333 | 1200 ≤ 60 yanlış | desteklenmedi | ✔ |

- Her T_m gösterge alanlarından da yeniden kuruldu: T1 = (V1 − μ₀)/p̄², T2 = log(D/μ_D), T3 = μ_Ḡ − Ḡ. Fark 0.
- K_eff = 59, NaN yok, `r` hiçbir hücrede None değil. "Koşulamadı" durumu yok.
- Hüküm etiketleri §8'e uyuyor. `hukum` alanı **yalnız** `0|hitap|T1–T3`'te var. `esik_gecer` 42 hücrenin hiçbirinde doğru değil.
- 42 hücrenin hepsinde (bütün kollar, bütün merkezler) r, K, p, eşik kararı bağımsız hesapla aynı (uyuşmaz 0 / 42).

## 3. Etki büyüklüğü, %95 bootstrap GA, T21 MC payı

| Hücre | Δ = T_m − medyan | Havuz medyanı [Ç1, Ç3] | Std etki | Yüzdelik | %95 GA (Δ) | T_max (lemma) | MC payı |
|---|---|---|---|---|---|---|---|
| hitap × ö1 | 0,5008 | 0,2839 [0,1407; 0,3850] | 1,442 | 0,898 | [0,4676; 0,5511] | 1,2153 (أَمْر) | −155,7 |
| hitap × ö2 | 0,0820 | −0,0706 [−0,1254; −0,0205] | 1,161 | 0,864 | [0,0561; 0,1049] | 0,0717 (غَيْر) | −59,9 |
| hitap × ö3 | 0,0489 | 0,1599 [0,0873; 0,2311] | 0,263 | 0,678 | [0,0173; 0,0782] | 0,5681 (أَخَذَ) | −164,9 |

- **Alanların varlığı:** 42 hücrenin hepsinde `delta`, `delta_ga95`, `std_etki`, `yuzdelik`, `mc_pay` var. Hiçbiri None değil.
- **Bağımsız hesap:** Δ (medyan), standart etki (ddof 0) ve yüzdelik (havuzda T_m'den küçük payı) 42 hücrenin hepsinde 1e-12 içinde aynı.
- **Bootstrap:** §11 tohumu `[20261207, 71, 9000 + ölçü, kol + 1, j + 1]` ve 2.000 yeniden örneklemle kol 0'daki 9 hücrenin (hitap, lafız, Rab × 3) GA'sı
  denetçi koduyla **birebir** üretildi. Bağımsız tohumla (B = 20.000) üretilen GA'lar ya aynı ya da 0,004'ten az farklı. Örneğin hitap × ö2 alt ucu 0,0527 / 0,0561
  (havuz medyanının ayrık değerlerinden doğan beklenen oynama).
- **T21 MC payı:** pay = (T_m − T_max)/√(sd_m² + sd_max²). T_max havuzun en büyük sonlu T'si (hitapta düşülmüş gösterge), sd_max onun `mc_sd`'si. Formül 42 hücrede
  aynı. Gösterge başına MC sd de §7'nin formülüyle alanlardan yeniden kuruldu: ölçü 1 sd₀/(√P·p̄²), ölçü 2 sd_D/(√P·μ_D), ölçü 3 sd_Ḡ/√P. Fark 0.
  Üç hitap hücresinde |pay| ≫ 2. r = 0 ile r ≥ 1 ayrımı MC gürültüsü mertebesinde değil.
- Ek not (N5): hitap × ö2'de T_m'ye en yakın havuz T'si 2,1e-4 uzakta. Hitabın MC sd'si 5,4e-4. Bu yüzden r = 8 MC gürültüsüyle ±1 oynayabilir.
  Karar r = 0'dan çok uzak olduğu için hükmü etkilemez.

## 4. Lafız ve Rab hücreleri; betimleme kolları

- Lafız ve Rab hücrelerinin (kol 0, 1, 2, 3, 4, 5) **hiçbirinde** `hukum` ya da `cumle` alanı yok. `etiket` "betimleme, eşleşme zayıf" ve ölçü 1'de
  "; doğrulayıcı değil". Bu §8'e uygun. Hitabın kol 1, 2, 5, 7 hücreleri yalnız "betimleme".
- `degerlendir` (satır 511–561) hükmü yalnız `m == 'hitap' and kol == '0'` dalında üretir. Kollar, evren görünümü ve regresyon `hitap_hukum`'a girmiyor.
  Kod okuması ve çıktı aynı şeyi gösteriyor.
- Çıktıda "kırılgan" / "kirilgan" dizgesi **0** kez geçiyor (md. 72i). Doğru.
- Kol başına NaN (§9.7): kol 0'da 19 gösterge × T3 (ölçü 3 < 5 aralık; evren görünümü / aktör / işlev lemmaları, 1'i aktör; hitap havuzunda 0). Kol 1, 2, 5, 3, 4, 7'de 0.
  K_eff hitapta bütün kollarda 59, lafızda 25, Rab'da 23.
- Kol 7 (M2 dahil, v 459): ana havuzun medyan v oranı 0,333. Ön-kayıt §9.6'nın "≈ 0,33" öngörüsüyle aynı; raporda yazılmalı.
- Tohum sayımı 3·(467 + 72 + 71 + 72 + 1 + 1 + 1) = 2055 = `tohum_sayisi`.

**Betimleme özetleri (sayı, yorum yok):**

| Kol | hitap ö1 / ö2 / ö3: r / K (p) | Not |
|---|---|---|
| 1 tekil 6133 | 6 (0,117) / 6 (0,117) / 19 (0,333), K 59 | |
| 2 lafız dışı (¬A) | 11 (0,200) / 18 (0,317) / 15 (0,267), K 59 | |
| 5 morfoloji düzeltme | 6 (0,117) / 6 (0,117) / 19 (0,333), K 59 | |
| 7 M2 dahil | 10 (0,183) / 6 (0,117) / 19 (0,333), K 59 | medyan v oranı 0,333 |

Evren görünümü (kol 0; 381 isim + fiil lemma, p yok): hitabın yüzdeliği ö1 0,559 · ö2 0,774 · ö3 0,441. Lafız 0,459 / 0,667 / 0,179. Rab 0,302 / 0,514 / 0,242.
İşlev lemmalarının medyan yüzdeliği 0,265 / 0,680 / 0,339.
Regresyon kolu (p_reg betimleme): hitap ö1 artık 0,758, p_reg 0,168 · ö2 −0,046, 0,683 · ö3 −0,219, 0,750. Lafız ve Rab "dışdeğerleme" notunu taşıyor.

## 5. Tohum tekilliği ve tekrar üretilebilirlik (§11)

- Ölçüm tohumları betikte `TOHUM + [ölçü] + [kol + 1, j + 1]` (satır 426–428, 462, 466, 469). j: 0 lafız, 1 Rab, 2 hitap, 10 + evren, 1000 + aktör, 2000 + işlev,
  5000 + evren (düşülmüş). Bu tanım, parmak dosyasındaki `tohum` alanının metniyle ve §11 ile aynı. `TohumKaydi` sondaki sıfırları atarak tekilliği
  assert ediyor (satır 244–255). Koşu çıkış 0 verdiği için çakışma yok.
- Bootstrap tohumları ayrı bir `TohumKaydi` örneğinde tutuluyor (satır 579). 42 demet var. Üçüncü öğe 9001–9003 olduğu için ölçüm demetleriyle (1–3) yapısal
  olarak çakışamaz. `tohum_sayisi` bu demetleri saymıyor (N1).
- Tekrar üretilebilirlik: GA'ların aynı tohumla denetçi kodunda birebir çıkması, bootstrap zincirinin tohumdan yeniden kurulabildiğini gösteriyor. Ölçüm zinciri
  yeniden koşulmadı; ikinci koşu kapısı zaten engelliyor.

## 6. Kayıt eksiksizliği

- md. 75 kullanıcının sözüyle var: "(a) Koş". Seçenekler, koşu öncesi SHA denetimi, ortam ve komut yazılmış. Koşunun **sonucu** henüz kayıtta yok
  (md. 75 yalnız karar). §16.2 "(boş)". Bu denetimden sonra yapılacaklar için N6'ya bakın.
- Ön-kayıt §1–§15 koşudan sonra değişmedi (diff boş). Commit c0ab522 ham çıktıları ve log'u içeriyor. Çalışma ağacı temiz ve origin ile eşit.

## 7. Otomatik denetimler

- `cd tablolar && python ../betikler/turkce_denetim.py` → **0** karşılıksız kök. Okunan 6236 ayette tabloda olmayan kök 0.
- `PYTHONHASHSEED=0 python3 anahtar_denetim.py` (betikler/; salt okur) → BOZUK **74**, taban (`anahtar_denetim_raporu_tohum0.txt`) 70. Başlık diff'ine göre artan
  4 BOZUK'un hepsi K-3 dışı: `betikler/e4c_yayilim.py` (2), `betikler/o11_mecrur_ilgi.py` (1), `betikler/p1_girdi.py` (1). Tabandaki dosyaların sayıları değişmedi.
  K-3 dosyalarında BOZUK yok. Taranan anahtar sayısı 31.102'den 82.665'e çıktı; büyük K-3 JSON'ları da taranıyor ve hiçbirinde BOZUK yok. Bilinen borç (YAPILACAKLAR)
  bu koşudan bağımsızdır.
- `boyut_denetim.py`: okuma metni değişmediği için koşulmadı.

## 8. Körlük (§10) ve hüküm dili taslağı

`_meta.korluk` = "KISMEN BOZUK (ön-kayıt §10)". Hücre düzeyindeki iki körlük etiketi çıktıda yok, yalnız genel etiket var. Raporda hücre düzeyinde yazılmalı:
**hitap × ölçü 1** (§10.2: havuzun 26/59'unun yakın akraba ölçüsü depodaydı) ve **lafız × ölçü 3** (§10.3: ARALIK_OKUMASI). Rab × ölçü 1 ile lafız × ölçü 1
"doğrulayıcı değil" (§10.2).

**§8 hüküm cümleleri (taslak; Kur'an içi, md. 53d):**

1. *Hitap, ölçü 1'de (sûre düzeyi fazla-yayılım, c²) eşleşik rastgele lemmalardan ayırt edilemedi.* r = 6 / K = 59, p = 7/60 ≈ 0,117 (eşik 1/60);
   Δ = 0,501 [%95 GA 0,468; 0,551]; yüzdelik 0,898; MC payı −155,7. Kur'an içi (md. 53d). Körlük kısmen bozuk (§10.2).
2. *Hitap, ölçü 2'de (birlikte-geçiş derecesi) eşleşik rastgele lemmalardan ayırt edilemedi.* r = 8 / K = 59, p = 9/60 = 0,150 (eşik 1/60);
   Δ = 0,082 [0,056; 0,105]; yüzdelik 0,864; MC payı −59,9. Kur'an içi (md. 53d).
3. *Hitap, ölçü 3'te (sûre içi aralık kümelenmesi) eşleşik rastgele lemmalardan ayırt edilemedi.* r = 19 / K = 59, p = 20/60 ≈ 0,333 (eşik 1/60);
   Δ = 0,049 [0,017; 0,078]; yüzdelik 0,678; MC payı −164,9. Kur'an içi (md. 53d).

Aile: Aile 4, 3 test, eşik 0,05/3 = 1/60. Aileler arası düzeltme yok (md. 58b).

**Lafız / Rab betimleme satırları (§8 biçimi; hüküm cümlesi yok):**

| Hücre | Satır |
|---|---|
| lafız × ö1 | betimleme, eşleşme zayıf (medyan v oranı 0,127); sıra r 6 / K 25 (p 0,269); doğrulayıcı değil. Δ 0,256 [0,207; 0,392] |
| lafız × ö2 | betimleme, eşleşme zayıf (0,127); r 9 / K 25 (p 0,385). Δ 0,029 [−0,015; 0,107] |
| lafız × ö3 | betimleme, eşleşme zayıf (0,127); r 22 / K 25 (p 0,885). Δ −0,090 [−0,180; −0,082]. Körlük kısmen bozuk (§10.3) |
| Rab × ö1 | betimleme, eşleşme zayıf (medyan v oranı 0,271); r 11 / K 23 (p 0,500); doğrulayıcı değil. Δ 0,008 [−0,094; 0,092] |
| Rab × ö2 | betimleme, eşleşme zayıf (0,271); r 13 / K 23 (p 0,583). Δ −0,013 [−0,064; 0,055] |
| Rab × ö3 | betimleme, eşleşme zayıf (0,271); r 18 / K 23 (p 0,792). Δ −0,031 [−0,078; −0,023] |

## 9. Bulgular

**Kritik (K):** yok.

**Küçük (C):**
- **C1 — `notlar/KARARLAR_okuma_sonu.md` satır 1478 (md. 73a):** `aktor_tablosu.json` öneki "b8755d995a00e252" yazılmış. Parmak dosyasındaki ve şu anki dosyanın
  SHA'sı **8b755d995a00e252…** (ilk iki hane yer değiştirmiş). Parmak dosyası doğru ve koşunun kapısı parmak dosyasını kullandı. Hata yalnız kayıttaki önekte, koşuyu
  etkilemez. *Düzeltme:* md. 73a'ya diff ile doğrulanmış bir yazım düzeltme notu eklenir (Seviye 1). Not, md. 75'teki "uyuşmaz 0" iddiasının parmak dosyasına
  göre yapıldığını da söylemeli.
- **C2 — `betikler/k3_olcum.py` satır 486 / `k3_sonuc.json` `cumle` alanları:** Betiğin ürettiği cümle "ölçü 1 (sûre düzeyi fazla-yayılım, c²)'nda" biçiminde.
  Ek, parantezin arkasına yapışmış ve "ölçü 3 …'nda" ünlü uyumuna da aykırı ("ölçü 3'te" olmalı). Cümle ayrıca "Kur'an içi" etiketini taşımıyor (etiket yalnız
  `_meta.etiket`'te). Betik donmuş olduğu için değiştirilmez. *Düzeltme:* §16.2 sonuç kaydında ve anlatıda §8 kalıbının okunur biçimi (bölüm 8'deki taslaklar)
  ve "Kur'an içi (md. 53d)" etiketi kullanılır. Çıktıdaki `cumle` alanı olduğu gibi kalır.

**Not (N):**
- **N1** `tohum_sayisi` (2055) yalnız ölçüm demetlerini sayıyor. Bootstrap'in 42 demeti ayrı bir kayıtta ve yapısal olarak çakışamaz. §16.2'de bir cümleyle yazılabilir.
- **N2** `_meta` parmak SHA'sını, ön-kayıt sürümünü ve havuz SHA'sını taşımıyor (U08'in `donmus_parmak` emsali). Bağ betik SHA'sı + commit + md. 73a üzerinden
  kuruluyor. Sonraki ön-kayıtlarda `_meta`'ya eklenebilir.
- **N3** Ekran log'unda zaman damgası yok. Süre `_meta.sure_sn` = 659, bildirilen 15:30:43–15:41:43 (660 sn) ile tutarlı (yuvarlama).
- **N4** §9.1'in çeyrekler arası ve §9.7'nin kol başına NaN / K_eff değerleri çıktıda ayrı alan olarak yok, ama ham T'lerden türetilebiliyor. Bu raporda verildi
  (bölüm 3–4).
- **N5** hitap × ö2: en yakın havuz T farkı (2,1e-4) MC sd'sinden (5,4e-4) küçük, r ±1 belirsiz. Hükmü etkilemez.
- **N6** Sonuç kaydı: §13.6 gereği sonuç ONKAYIT §16.2'ye eklenecek. Bu eklemeden sonra ONKAYIT'in SHA'sı parmakla tutmaz. Bu beklenen bir durumdur, ama eklemenin
  yalnız §16.2'yi değiştirdiği `git diff` ile gösterilmeli. Sonuç ayrıca KARARLAR'a (md. 75 eki ya da yeni madde) yazılmalı.
- **N7** `k3_sonuc.json` standart dışı `NaN` sabitleri taşıyor (57 yer; kol 0'da 19 göstergenin T3 / z3 / mc_sd.T3 alanları). Python okuyor; katı JSON
  ayrıştırıcıları (jq, JS `JSON.parse`) okumaz. Donmuş çıktı değiştirilmez. Sunum katmanı bunu okurken dönüştürmeli.
- **N8** Hücre düzeyi körlük etiketleri çıktıda yok (bölüm 8). Rapor metninde hücre düzeyinde yazılmalı.
