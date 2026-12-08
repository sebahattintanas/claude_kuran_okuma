# Ön-kayıt — Aile 3 Aşama 1: T3 (Kasiski / periyot) testi, rasm-2 harf akışı, öz-vekil Markov-2 null'u

## §0 Durum

**Durum:** SÜRÜM 0, TASLAK (2026-12-08, kriptolog, Mercek Oturum 22). **DONDURULMADI.** Kur'an verisi üzerinde hiçbir T3 / T4 değeri,
sıklık, otokorelasyon, entropi ya da p değeri hesaplanmadı (§11). Betik iskeleti `betikler/aile3_t3.py` yalnız sentetik kipte çalışır; Kur'an kipi kapalıdır.
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 53d · 58b · 58c · 71c · 71d · 71e · 71h · 77 · 77a · 78 · 79 (79a) · 83 · 83a · 83b · 86 · 89c · 90 · 91c.
**Kaynak belgeler:** `notlar/AILE3_ASAMA0_rapor.md` (§2.2 öz-vekil, §2.3, §4 K-A3-2, §5 N2 / N5, §6 körlük notu) · `notlar/KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md`
(§2.1 T3, §2.8 program) · `notlar/AILE3_metin_tarihci_denetimi.md` · `betikler/aile3_t14_guc.py` (T3 kodu) · biçim örneği `notlar/ONKAYIT_K3_H1k2.md`.
**Öncelik kuralı:** Karar defteri bu metinden önce gelir. Bu metindeki her "eğilim" kriptoloğun önerisidir; kararı kullanıcı verir (§15).
**Sıra:** §15 açık noktaları (kullanıcı; md. 91c: kripto hattı kararları bu hatta doğrudan sorulur) → sürüm 1 (kararlar işlenir) → seçilen tasarımla sentetik güç
yeniden ölçümü (§8.3) → denetçi denetimi → betik tamamlanır (Kur'an kipi, parmak denetimi) → betik denetimi → **dondurma (Seviye 3)** → **T2'den sonra** tek
gerçek koşu (Seviye 3; md. 71c).

---

## §1 Amaç ve kapsam

**Soru:** Kur'an'ın rasm-2 harf akışında, sûre içinde, sabit bir periyotla (P = 2..25 harf) tekrarlayan ve metnin kendi yerel (2. derece Markov) yapısıyla
açıklanamayan bir bileşen var mı? Bu, çok alfabeli (Vigenère tipi) bir şifrenin ya da kısa atlamalı eşit aralıklı bir gömmenin bırakacağı izdir (Aşama 0 §2, şema S1 / S2).

- **Test:** yalnız **T3** (md. 78 (a)). Aile 3 Aşama 1'in tek hüküm taşıyan hücresi (§4 birim seçimine göre bir ya da m test; §2).
- **T4h / T4s:** md. 78 "betimleme" dedi. Bu taslak, T4'ün Aşama 3'teki (kontrol korpusu) test hâlini kör tutmak için **hiç hesaplanmamasını** önerir →
  **AÇIK-3** (Seviye 3, çünkü md. 78'in betimleme kısmından sapmadır). Karar verilene kadar betikte T4 yoktur.
- **Etiket:** bütün sonuçlar **"Kur'an içi"** (md. 53d). Kontrol korpusu yoktur; "Kur'an'a özgü" hiçbir cümle kurulmaz.
- **Zaman:** **Gerçek koşu T2'den sonra yapılır (md. 71c).** Dondurma ve koşu ayrı Seviye 3 kararlarıdır; oturum başına en çok 1 gerçek koşu (md. 58c).
- **Kapsam dışı:** T15, T7 (Aşama 2), ELS (md. 71e, ayrı sıkı ön-kayıt), T1, T2-IC, T5, T12, T4 testi (Aşama 3), fâsıla sınıfı / `mora` / `harf3` dizilerinde
  spektral analiz (TUR3 §2.1'deki ayet düzeyi kol; bu ön-kayıtta YOK — yalnız harf akışı), "19" türü sayı araması (md. 71e: açılmaz).
- **H0:** Sûre içi rasm-2 harf akışının T3 istatistiği S, aynı akışın kendi 2. derece Markov vekillerinin S'lerinden ayırt edilemez (değiştirilebilirlik).
- **H1 (yön):** S gözlenende büyüktür (S = max_P |z_P| iki yönlü bir sapmayı tek uçlu büyüklükle ölçer; p üst uçtan).

## §2 Aile ve payda (md. 58b, 71c)

- **Aile 3** (md. 71c). **T2'nin 1040 paydasına girmez**; Aile 2 ve Aile 4 ile arasında düzeltme yoktur (md. 58b). Her raporda aile sayısı ve toplam test sayısı yazılır.
- md. 58b: payda, ailedeki **ilk koşudan önce bir kez donar**; sonra gelen kart yeni aileye gider. Aşama 1, Aile 3'ün ilk koşusudur → Aile 3 paydası bu ön-kayıt
  donarken donar. Programın sonraki aşamaları (Aşama 2: T15 + T7; ELS md. 71e "Aile 3 içinde"; Aşama 3: T5, T2-IC, T1, T12, T4) henüz ön-kayıtlı değildir.
  Bu yüzden paydanın neyi kapsadığı bir karardır → **AÇIK-2** (Seviye 3). Seçeneklerin α'ya etkisi §7.2'de hesaplandı.
- Duyarlılık ve ayrıştırma kolları (§3.2, §9.3) paydaya girmez; betimlemedir. **Kırılgan (md. 28g):** taslak varsayılanı K-3 emsali (md. 72i, 72q): hiçbir kol
  "kırılgan" etiketini tetiklemez, ilke kayıtta kalır → **V-3** (varsayılan).

## §3 Taban

### 3.1 Ana taban (md. 79, 83, 83a, 83b, 86, 90)
Ana akış = `tablolar/aile3_parmak_2.json` **ana rasm-2** akışı: `betikler/metin_taban.py` `tum_ayetler("ana")` (md. 83 kural 1: ilk ayetler `ar` eksi besmele;
md. 83a + md. 86: 12:39 / 12:41 dişsiz, tatvîlsiz proje kodlaması) → donmuş `aile3_taban.rasm2_tokenlar` (28 tip). md. 83b: بعدما bitişik (harf akışı etkilenmez).
md. 90: harf = rasm-2 token uzunluğu (`harf` alanı ile ayet ayet eşit; metin tarihçi doğruladı) → T3'ün harf akışı md. 90 harf tanımıyla aynı birimdir.

| Dosya / akış | SHA256 |
|---|---|
| `tablolar/aile3_parmak_2.json` (bu taslak yazılırken) | e53bab7ce8ceab99ff071e880de64e598f197fa292c2aa479408c6167b58fb1d |
| ana rasm-2 akışı (`akis_sha("ana","rasm2")`) | abd31f92287f97b602b21a5c99fe961f6d9fea020a599463f54f44b9a5d34d78 |
| ana konumlu iskelet akışı | 32e89655c4a4978582418ee2cc0a0a5d274cef95690fbfd4b9aeb32312e00deb |
| dişli rasm-2 akışı | 7b7ac07aa2937810ad077e45b2458a44a5f595887949770ee17e2aae659cb7c7 |
| dişli konumlu iskelet akışı | 7cdfcfd46ce4607d3c633392ef80b793f24e15a51e39b9a97110358cffb9b216 |
| ham kol rasm-2 (md. 79; `aile3_taban.kuran_akis()`) | 3821491dcb9ccdedca03e900662cd900daefccb83e9a0964712f8fb34314a2a2 |
| ham kol konumlu iskelet | 9bc5c619067377a265e52945e8b01a51acd9fa257348bc941f75a4e4e00f1aed |
| birleşik metin ana / dişli | 9d071b4bdd6e585b140694cfa7236aff762e48dd4396775116bdb911095f32d8 / 4e94bccfdc8ed4440eef332235857fde7161033078ce52c3ff545529552b352b |
| `tablolar/aile3_parmak.json` (md. 79a) | 61097225c38df9f697e86e6cb58189a6b22ce133dfa1735d2e2be3ac36374ac2 |
| `tablolar/aile3_donusum.json` | 2853580ddc97265037e76a5f43fa11ccad75429503810e118faaddb52c3ff683 |
| `betikler/aile3_taban.py` | 1ab258a59a7a458fefac4950add6ffecce1c37c009776bdd4299b9286c8d861d |
| `betikler/metin_taban.py` | 5b83779acbe0099877d96e0ef0c72ca5cf10455970981e31a7374389349b4eeb |
| `tablolar/metin_duzeltme.json` | 600b486091d5376a830aa94843454a7a3abbb0f3efaa9839d7de0fc9e60498bc |
| `veri/kuran_veri.json` | 64f9f07d28ae0eeed7bf2dae076713c0602e8003b365ac4635621bd8e5761853 |
| `betikler/aile3_t14_guc.py` (T3 kodu kaynağı) | 1e8b2cf0caa58e7e5ec548b32a6c65ad84cc1cd40e1275c9cad0059f75cd2a31 |
| `ciktilar/aile3/t14_guc.json` (Aşama 0 güç tablosu) | 5765b7b0a06c76cd509140afebc3a982012d1968f6e19658cfd88abf84286ce9 |
| `tablolar/nakarat_katmani.json` (§9.3 kolu için aday girdi) | e77b7c407f5dc31a16b55f17b23a5a9adbd177e1df075fbf02dd32572acbd1f2 |
| `betikler/aile3_t3.py` (sürüm 0 iskelet; dondurmada yeniden yazılır) | 4f570b2f324cf499eadd0ef10196f2b99f43802975ae19af9f4290872d12e838 |

Gerçek kip, koşudan önce `metin_taban.akis_sha("ana","rasm2")` = abd31f92… eşitliğini ve yukarıdaki dosya SHA'larını denetler; tutmazsa durur.

### 3.2 Duyarlılık kolları (betimleme; paydaya girmez)
| Kol | Tanım | Sembol | Dayanak | Taslak eğilimi |
|---|---|---|---|---|
| K1 iskelet | ana metin, konumlu iskelet (18 sınıf) | 19 (18 + boşluk) | md. 71d, 77a, 79 ("duyarlılık kolu") | **koşulur** (karar gereği) |
| K2 dişli | 12:39 / 12:41 eski dişli biçim, rasm-2 | 29 | md. 83a ("duyarlılık kolu") | koşulur (ucuz; fark 2 ayet) |
| K3 ham | md. 79 ham kolu (düzeltmesiz `ar_saf`) | 29 | md. 79, 83 | **koşulmaz** (md. 83 ile yerine geçti; fark 13 ilk ayette 25 harf) |
Hangi kolların koşulacağı → **AÇIK-5** (Seviye 2). Kollar ana kolla aynı tasarımı (birim, null, B, tohum şeması) kullanır.

## §4 Birim, kesme ve sûre seçimi

- **Akış:** her sûre için, ayetler mushaf sırasıyla, rasm-2 tokenları arasına tek boşluk sembolü konarak 29 sembollü akış; ayet sınırı ayrı bir sembol değildir
  (sözcük sınırı gibi boşluktur). T3 yalnız harfler üzerinde çalışır (boşluklar atılır); boşluk yalnız Markov vekil modelinde bulunur (T14 ile aynı).
- **Sûre sınırında kesme:** hiçbir c_d çifti iki sûreye yayılmaz (Aşama 0 §1; TUR3 §2.1). 1:1 (besmele ayettir) dahil; öteki sûre başı besmeleleri `ar_saf`'ta yok.
- **Birim seçenekleri** (→ **AÇIK-1**, Seviye 2; payda etkisi AÇIK-2 ile birlikte):
  - **(a) Havuzlu tek test:** boyu eşiği geçen bütün sûrelerin parça içi çiftleri tek c_d'de toplanır (§5.2); tek S, tek p. Aşama 0 güç tablosuna en yakın tasarım.
  - **(b) Sûre sûre test:** eşiği geçen her sûre ayrı test (m test, Bonferroni α/m). Uzun sûrelerde yerel bir şemayı görmeye daha duyarlı, ama her sûrede güç
    düşük (bir sûrede "%5'lik blok" yüzlerce harftir) ve m büyüdükçe B büyür (§7.2).
  - **(c) Bütün metin tek akış, sûre sınırı yok:** T14 ile birebir; ama sûre sınırını aşan çiftler 113 yapay birleşme noktası üretir; Aşama 0 §1 ve TUR3 kesme kararına aykırı.
  - Taslak eğilimi **(a)** ana; sûre başına S değerleri ve P* yalnız betimleme (sûre katkı tablosu, §9.4).
- **En az boy eşiği (önceden; AÇIK-1 alt sorusu).** d = 1..100 gecikmenin bir sûrede anlamlı olması için en az n_s ≥ 101 harf gerekir. Yapısal sayım
  (yalnız `tablolar/turetilmis_md83.json` `harf_top`; §11.3): ana metinde toplam **322.604** harf (md. 83 + md. 90 tanımı).

  | Eşik (harf) | Eşiği geçen sûre | Kapsanan harf oranı |
  |---|---|---|
  | ≥ 101 | 104 | 0,998 |
  | ≥ 200 | 93 | 0,993 |
  | ≥ 1000 | 68 | 0,949 |
  | ≥ 2000 | 46 | 0,855 |
  | ≥ 5000 | 20 | 0,578 |
  | ≥ 10000 | 7 | 0,327 |

  Seçenekler: (a) ≥ 101 (bütün gecikmeler tanımlı; 10 kısa sûre dışarıda) · (b) ≥ 200 (her gecikmede sûrenin en az yarısı çift verir) · (c) birim (b) seçilirse ≥ 2000
  (m = 46). Taslak eğilimi: birim (a) ile **≥ 101**; birim (b) seçilirse ≥ 2000.

## §5 İstatistik

### 5.1 T3 tanımı (TUR3 §2.1; Aşama 0 §2; `aile3_t14_guc.py` ile birebir)
- c_d = P(x_t = x_{t+d}), d = 1..100 (DMAX = 100).
- P = 2..25 (PMAX = 25) için A_P = ort_{d = kP ≤ 100} [ c_d − ort{ c_e : e ∈ [d−3, d+3], 1 ≤ e ≤ 100, e ≠ d, e mod P ≠ 0 } ] (yerel taban ±3, P'nin katları tabandan çıkar).
- z_P = (A_P − ort_P) / ss_P; ortalama ve ss gözlenen + B vekilin ortak kümesinden (simetrik standartlaştırma, ddof 1; T14 öz-vekil bloğu).
- **S = max_P |z_P|**; ayrıca betimleme olarak P* = argmax_P |z_P| ve işareti.
- Kod: `aile3_t3.py` `t3_A`'yı `aile3_t14_guc.py`'den **içe aktarır** (kopya değil); `S_simetrik` T14 öz-vekil bloğundaki satırla aynı formül.

### 5.2 T14 kodundan farklar (açıkça)
1. **c_d parça içi havuzlu:** c_d = Σ_s eşleşme_s(d) / Σ_s (n_s − d) (yalnız eşiği geçen sûreler). T14'te tek metin vardı. Tek parçada `c_havuzlu` ≡ `otokor`
   (öz-sınama: fark 0,0; üç parçalı elle hesapla fark 0,0; §16.2).
2. **p tanımı genelleşti:** T14'te B = 19 ve "S_0 > max S_b" kuralı vardı. Burada p = (r + 1)/(B + 1), r = #{b : S_b ≥ S_0 − tol}, tol = 1e-9·max(1, |S_0|);
   eşitlik gözlenen aleyhine. B = 19'da iki kural aynı kararı verir (öz-sınama 2000 rastgele örnekte eşit).
3. **Vekil boyu:** T14'te vekiller en kısa gözlenen metne kırpılıyordu (denetim N2). Burada her sûrenin vekili o sûrenin **harf** boyuna eşittir (§6.2).
4. **Model havuzu:** T14'te model tek metinden kestiriliyordu; burada (eğilim) bütün ana akışın parça içi üçlülerinden tek model (§6.1, AÇIK-6).

## §6 Null: öz-vekil (Markov-2)

### 6.1 Model
- **2. derece Markov, 29 sembol** (28 rasm-2 harfi + boşluk; iskelet kolunda 19). Üçlü sayımlar yalnız sûre içinden (sûre sınırını aşan üçlü yok); düzeltme T14'teki gibi
  c + 1e-9 × (tek-sembol sıklığı) (görülmemiş geçişlere fiilen sıfır olasılık).
- **Derece seçiminin gerekçesi:** (i) Aşama 0'da öz-vekil null'da kalibre olan tek derece budur (T3 yanlış alarm D1 0,05 / D2 0,07; bu taslağın sûre kesimli
  duman denemesinde D1 0,05 / D2 0,075, §16.2); (ii) c_d'nin küçük d'deki yüksekliği yerel yapıdan gelir (TUR3 §2.1) ve yerel taban ±3 düzgün kısmı zaten çıkarır;
  Markov-2 sözcük içi harf dizilimini taşır; (iii) 3. derece: 29⁴ ≈ 707 bin hücre / ≈ 400 bin sembol → vekil metni büyük ölçüde kopyalar (aşırı uyum), güç düşer
  ve kalibrasyonu ölçülmedi; (iv) 1. derece: sözcük içi yapı eksik kalır, küçük P'lerde yanlış alarm riski (ölçülmedi).
- **Model havuzu (AÇIK-6):** (a) tek model, bütün ana akışın sûre içi üçlülerinden (eğilim; T14'teki ≈ 400 bin sembollük kestirimle aynı ölçek) · (b) her sûreye kendi
  modeli (kısa sûrelerde vekil gözleneni kopyalar → test o sûrelerde körleşir) · (c) Markov derecesi 3.

### 6.2 Vekil üretimi
- Her sûre s için B vekil: gözlenen sûrenin ilk iki sembolünden başlar (T14 ile aynı), model 29 sembol üretir, boşluklar atılır, **ilk n_s harfe kesilir**
  (n_s = gözlenen sûrenin harf boyu; N2). Vekil sûreler aynı eşik ve aynı parça yapısıyla havuzlanır → paydalar Σ(n_s − d) gözlenenle birebir aynı.
- **B (AÇIK-6 içinde, §7.2 hesabıyla):** taslak eğilimi **B = 999** (birim (a), payda ≤ 9 için yeter). Süre: sentetik D2'de B = 999 ile tek metin ≈ 50 sn (§16.2) →
  bir kol için ≈ 1 dk; B = 9999 ≈ 9 dk.
- **Tohum:** `numpy.random.default_rng([20261208, 31, kol, s])` (kol ∈ {1 ana, 2 iskelet, 3 dişli, 4 ham, 5 nakarat çıkarılmış, 6 fâsıla korumalı}; s = sûre no 1..114;
  hiçbir bileşen 0 değil — numpy `SeedSequence` sondaki sıfırları yok sayar, K-3 §11 dersi). Bir sûrenin B vekili bu tek akıştan, 250'lik partilerle sırayla üretilir.
  `PYTHONHASHSEED=0`. Gerçek kip tohum tekilliğini assert eder (K-3 `TohumKaydi` emsali; sürüm 1'de eklenecek).
- Sentetik kip tohumları: metin `[20261208, 90, dil]`, gömme `[.., 91, dil, şema+1, ρ·1000+1, i+1]`, parça boyu `[.., 92, dil, i+1]`, vekil `[.., 93, dil, şema+1, ρ·1000+1, i+1, j+1]`.

## §7 p, eşik ve karar

### 7.1 Eşik
- α = 0,05 aile düzeyinde (md. 58b); aile içi düzeltme **Bonferroni**, payda AÇIK-2 ile donar. Karar kesirli aritmetikle: p ≤ α/m ⇔ **20 · m · (r + 1) ≤ B + 1**.
- Tek yönlü (üst uç; S büyük). Etki: S_0, P*, z_{P*} işaretiyle, ve gözlenenin vekil dağılımındaki yüzdeliği; "anlamlı" kelimesi tek başına kullanılmaz.

### 7.2 B ile Bonferroni ilişkisi (p tabanı 1/(B + 1))
En küçük ulaşılabilir p = 1/(B + 1); p ≤ α/m'ye ulaşılabilmesi için **B ≥ 20m − 1**. Gücün rank tabanında boğulmaması için B bunun ≈ 5–10 katı önerilir.

| Tasarım | m (Aile 3 paydasında bu testin payı) | α/m | En az B | Önerilen B | Karar (r ≤) |
|---|---|---|---|---|---|
| Birim (a), payda yalnız Aşama 1 (AÇIK-2 b) | 1 | 0,05 | 19 | 999 | r ≤ 49 |
| Birim (a), α harcama α₁ = 0,025 (AÇIK-2 c) | 2 | 0,025 | 39 | 999 | r ≤ 24 |
| Birim (a), payda = program 9 test (AÇIK-2 a) | 9 | 0,00556 | 179 | 999 | r ≤ 4 |
| Birim (b), ≥ 5000 harf, payda yalnız Aşama 1 | 20 | 0,0025 | 399 | 3999 | r ≤ 9 |
| Birim (b), ≥ 2000 harf, payda yalnız Aşama 1 | 46 | 0,00109 | 919 | 9999 | r ≤ 9 |
| Birim (b), ≥ 1000 harf, payda yalnız Aşama 1 | 68 | 0,000735 | 1359 | 9999 | r ≤ 6 |
Program sayımı (AÇIK-2 a): Aşama 1 T3 (1) + Aşama 2 T15, T7 (2) + ELS (1) + Aşama 3 T5, T2-IC, T1, T12, T4 (5) = 9 (T4 tek test sayılırsa; T4h ve T4s ayrı sayılırsa 10).
Birim (b) ile payda (a) birleşirse m çarpılır (ör. 46 × 9 → B ≥ 8279).
Not: Aşama 0'daki öz-vekil güçleri B = 19, α = 0,05'te ölçüldü; daha küçük α'da güç düşer → §8.3 yeniden ölçümü seçilen α ve B ile yapılır.

### 7.3 Hüküm hücreleri
- Birim (a): tek hücre (ana kol, ana tasarım). Birim (b): sûre başına hücre; herhangi biri p ≤ α/m geçerse "desteklendi" o sûre için.
- "Koşulamadı": ana akış SHA'sı tutmazsa, eşiği geçen sûre yoksa ya da ss_P = 0 olan bir P çıkarsa (sayısal) — hüküm yazılmaz.

## §8 Güç: eşik önceden, kalibrasyon kapısı, güç cümlesi

### 8.1 Güç eşiği (denetim N5; Aşama 0'daki 0,80 sonradan konmuştu — burada ÖNCEDEN yeniden tanımlanır)
Bir şema × oran hücresi için "**T3'ün null sonucu bunu dışlar**" denebilmesi için: §8.3 yeniden ölçümünde, **seçilen tasarımla** (birim, eşik, B, α/m),
**iki sentetik dilin ikisinde de** güç nokta kestirimi **≥ 0,80** ve tekrar sayısı R ≥ 100 (MC hatası ≤ 0,04). Biri < 0,80 ise hücre "bilgisiz". Bu eşik
sonuç görülmeden, bu sürümde konuyor; §8.3'ün çıktısı görüldükten sonra değiştirilemez (değişirse sapma, §14).

### 8.2 Kalibrasyon kapısı (önceden)
§8.3'te ρ = 0 yanlış alarm oranı **her iki dilde** ≤ α/m + 2·MC hatası olmalı. Tutmazsa test bu tasarımla dondurulmaz; kullanıcıya dönülür (K-3 md. 72m emsali).

### 8.3 Dondurmadan önce yapılacak sentetik güç yeniden ölçümü (yalnız sentetik; Kur'an okunmaz)
- `aile3_t3.py --sentetik`: D1 ve D2 (Aşama 0 üreteçleri, aynı parametreler) × şema {S1 VIG blok, S2 ELS aralık} (S3, S4 T3'e Aşama 0'da kördü; yalnız ρ = 0.10'da
  doğrulama satırı) × ρ ∈ {0; 0,01; 0,05; 0,10; 0,25} × R = 200; parça boyları **sentetik** (log-düzgün, 114 parça, aynı eşik). Ek kol: S2'de atlama 20 ve 50 ayrı.
- Maliyet: B = 999'da R = 200 ≈ 3 saat / hücre; B ≥ 20m − 1'in 5 katı yeterlidir (payda 1'de B = 99 ile ≈ 25 dk / hücre). Kullanılacak B ön-kayıt sürüm 1'de yazılır.
- Açık sınır: sentetik parça boyları Kur'an sûre boylarının dağılımı değildir. İstenirse yapısal boy vektörü (`harf_top`, 114 sayı; §11.3) kullanılabilir — bu da
  körlük beyanına yazılır (**V-4**, varsayılan: sentetik boylar).

### 8.4 Güç cümlesi (md. 78 taslağının son hâli; köşeli yerler §8.3'ten §8.1 kuralıyla doldurulur, başka hiçbir şey değişmez)
> "T3'ün null sonucu (Kur'an içi) yalnız şunları dışlar: [güç ≥ 0,80 olan hücreler; Aşama 0'a göre beklenen: sûre içinde bitişik, ≥ %5 oranında, periyodu ≤ 25 olan
> çok alfabeli blok şifre ve atlaması ≤ 25 olan ≥ %10 eşit aralıklı harf gömmesi]. Bu yargı sentetik güç ölçümüne dayanır; yük düzgün rastgeledir, dil-eşli yük
> denenmemiştir; gerçek dilin yerel yapısı daha zengin olduğundan gerçek güç daha düşük olabilir."

### 8.5 Null sonucu neyi dışlar / neyi dışlamaz (Aşama 0 §2.2–2.3'e göre beklenen; §8.3 ile kesinleşir)
| Gizleme biçimi | T3 null sonucu dışlar mı | Dayanak (sentetik, öz-vekil) |
|---|---|---|
| Bitişik periyodik blok şifre (periyot ≤ 25), oran ≥ %10 | **evet** (beklenen) | S1 %10: 1,00 / 1,00 |
| Aynı, oran %5 | belirsiz (D1 0,53 < 0,80) | S1 %5: 0,53 / 1,00 |
| Aynı, oran ≤ %1 | hayır | S1 %1: 0,03 / 0,03 |
| Periyot > 25 olan blok şifre | hayır (P aralığı dışında) | yapı gereği |
| Eşit aralıklı gömme, atlama ≤ 25 (oran ≥ %4), oran ≥ %10 | **evet** (beklenen) | S2 %10: 1,00 / 1,00 |
| Eşit aralıklı gömme, atlama > 25 (oran < %4) — ELS tipi | **hayır** | yapı gereği kör; S2 %1: 0,05 / 0,10 |
| Yerel yoğun bozulma (tek bölgede) | hayır | S3: 0,00–0,15 |
| Sözcük ikamesi / sözcük seçimi steganografisi | hayır | S4: kâhin null'da bile ≈ 0,05 |
| Dil-eşli yük (sıklığı korunmuş mesaj) | hayır (denenmedi) | §2 Aşama 0 |
| Sûreler arası (sınırı aşan) şema | hayır | birim tanımı |
| Anlam / sayısal kod / ELS sözcükleri | hayır | kapsam dışı |

## §9 Beklenen doğal anomaliler (sonuç görülmeden) ve ayrıştırma

### 9.1 Liste (T3'ü gerçek metinde şifre olmadan yükseltebilecek kaynaklar)
1. **Fâsıla / kafiye:** ayet sonu harflerinin tekrarı (ör. -ūn / -īn, -ā). Ayet boyları kısa ve düzenli olan sûrelerde ayet sonları yarı düzenli aralıklarla döner →
   P ≈ ortalama ayet boyu (harf) ≤ 25 ise ve katlarında A_P yükselir. Örnek 37:1–3 وَٱلصَّٰٓفَّٰتِ صَفًّۭا · فَٱلزَّٰجِرَٰتِ زَجْرًۭا · فَٱلتَّٰلِيَٰتِ ذِكْرًا ("Saf saf dizilenlere andolsun, sürüp
   azarlayanlara, zikri okuyanlara ki").
2. **Nakarat:** aynı ayetin aralıklarla tekrarı — 55. sûre (فَبِأَىِّ ءَالَآءِ رَبِّكُمَا تُكَذِّبَانِ, 55:13 vb.), 77. sûre (وَيْلٌۭ يَوْمَئِذٍۢ لِّلْمُكَذِّبِينَ, 77:15 vb.), 54, 26, 37'deki tekrarlar.
   Tekrar aralığı ≤ 100 harf ise belirli d'lerde c_d sıçrar.
3. **Uzun listeler ve paralel dizimler:** aynı kalıbın art arda tekrarı (33:35 إِنَّ ٱلْمُسْلِمِينَ وَٱلْمُسْلِمَٰتِ وَٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ …; 4:23; 9:112; 66:5) → sözcük boyu (≈ 8–14 harf)
   periyotlu yerel düzen.
4. **Hurûf-u mukattaa:** sûre başlarında harf dizileri (الٓمٓ 2:1, كٓهيعٓصٓ 19:1); kısa, etkisi küçük beklenir.
5. **Arapça biçimbilim:** ال öneki, و / ف bağlaçları, kalıp (vezin) tekrarları → küçük P'lerde (2–6) hafif yapı; Markov-2 kısmen taşır, sözcükler arası kısmı taşımaz.
6. **Sık formüller:** إِنَّ ٱللَّهَ, وَٱللَّهُ … kalıplarının sık tekrarı — rastgele aralıklarla olduğundan düzgün c_d artışı verir, yerel taban çoğunu siler.
7. **Metin tabanı kalıntıları:** bilinen sınırlar (md. 83b بعدما, ـٔ / ى kuralları) harf akışını tek tük değiştirir; periyot üretmez.

### 9.2 Önceden yazılmış ayrıştırma kuralı (yalnız ana hüküm "desteklendi" çıkarsa yorumu belirler; hükmü değiştirmez)
- P* ve katları raporlanır; sûre katkı tablosu (§9.4) ile S'yi taşıyan sûreler gösterilir.
- **Ayrıştırma kolları (betimleme, paydaya girmez; →AÇIK-4):**
  - **K5 nakarat çıkarılmış:** `tablolar/nakarat_katmani.json`'daki (SHA e77b7c40…; sürüm 1'de alan / kural adıyla sabitlenir) nakarat ayetleri akıştan çıkarılır, sûre içi kalan ayetler birleşir.
  - **K6 fâsıla korumalı vekil:** vekiller ayet ayet üretilir; her ayetin harf boyu ve son 2 harfi gözlenenden sabit tutulur, gövde Markov-2'den. Bu null fâsılayı ve ayet boyu
    düzenini korur; geriye kalan T3 fazlası fâsıla ile açıklanamaz.
  - **K7 liste ayetleri çıkarılmış:** liste / paralel dizim ayetlerinin listesi dondurmadan önce dilbilimci tarafından (sonuç görülmeden) yazılır.
- Yorum tablosu (önceden):
  | Ana | K5 | K6 | Raporda yazılacak yorum |
  |---|---|---|---|
  | geçti | geçti | geçti | "Nakarat ve fâsıla ile açıklanamayan periyodik bileşen (Kur'an içi; kaynağı belirsiz; şifre kanıtı değildir)." |
  | geçti | geçmedi | — | "Periyodik bileşen nakarat ayetleriyle uyumlu." |
  | geçti | geçti | geçmedi | "Periyodik bileşen fâsıla / ayet boyu düzeniyle uyumlu." |
  | geçti | geçmedi | geçmedi | "Periyodik bileşen önceden listelenen doğal kaynaklarla uyumlu." |
  Kollar ana kolun α/m eşiğiyle okunur ama "geçti / geçmedi" yalnız yorum seçer.

### 9.3 Örtüşme notu
K5–K7 kurulumu (nakarat listesi, liste ayetleri) yalnız ayet kimliği kullanır; harf akışı üzerinde hiçbir ölçü içermez. Listeler dondurmadan önce sabitlenir.

### 9.4 Betimleme
Sûre başına S_s ve P*_s (kendi vekilleriyle), sûre katkısı (bir sûre çıkarılınca S'deki değişim) — hüküm yok, p yazılırsa "betimleme, düzeltmesiz" etiketiyle.

## §10 Sonuç yorum kuralları (önceden)

- **Geçerse (ana kol, p ≤ α/m):** "Kur'an'ın rasm-2 harf akışında, sûre içinde, periyodu P* (2–25) olan bir bileşen kendi 2. derece Markov vekillerinden ayırt
  edildi (S = …, p = …, B = …; Kur'an içi; kontrol korpusunda sınanmadı)." Ardından §9.2 yorum satırı.
- **Geçmezse:** "Kur'an'ın rasm-2 harf akışında, sûre içinde, 2–25 harflik periyotlu bir bileşen kendi 2. derece Markov vekillerinden ayırt edilemedi (S = …, p = …)."
  Ardından §8.4 güç cümlesi aynen. "Gizli mesaj yoktur" / "şifre yoktur" **denmez**.
- **Sınırlar (her iki durumda raporda):** (i) T3 olumlu sonucu **şifre ya da gizli mesaj kanıtı değildir**: doğal dil, şiir, fâsıla, nakarat periyodiklik üretir (§9.1);
  (ii) Kur'an'a özgülük kurulamaz (md. 53d; Arapça kontrol korpusu yok — aynı test başka bir Arapça metinde de olumlu çıkabilir); (iii) "Markov-2 vekilden ayırt edildi"
  yalnız "metnin yerel yapısının ötesinde bir düzen var" demektir, düzenin ne olduğunu söylemez; (iv) null sonucu yalnız §8.5'te "evet" olan hücreleri dışlar.
- Raporda aile sayısı (Aile 2, 3, 4 …) ve toplam test sayısı yazılır (md. 58b). Duyarlılık kolları "betimleme" başlığı altında, hüküm cümlesi olmadan.

## §11 Körlük beyanı

**Etiket önerisi: T3 için körlük KORUNMUŞ (dolaylı bilgi notlarıyla).** Hiçbir harf akışı otokorelasyonu, periyot ölçüsü ya da Markov modeli Kur'an üzerinde
hesaplanmadı ve görülmedi. Aşağıdakiler bilinir:

### 11.1 Önceki turlarda görülenler
1. **md. 71h / TUR3 §3.3:** `ar_saf` tek-harf sıklıkları (tam liste) ekrana basıldı ve görüldü. T3 için etkisi: tek-harf sıklıkları c_d'nin genel düzeyini (Σ p_i²)
   belirler, ama A_P yerel tabana göre fark ve z vekillere göre olduğu için T3'ün karar istatistiği hakkında bilgi taşımaz. T1 için "körlük kısmen bozuk" (aynen).
   Aynı turda harfsiz token türlerinin sayıları, VOC sayısı, defter doluluk sayıları, `fs` / `ilt_yon` / `edim` marjinalleri görüldü (T3 ile ilgisiz).
2. **Aşama 0 §3:** 70 karakter tipi (sayım yok), NFC denetimi, U+0654 öncesi tip kümesi, 37:130 token / kelime farkı, iki boy sabiti (77.430 token, 322.581 harf),
   SHA'lar. Bayt eşitliği kanıtında rasm-2 ve iskelet dönüşümü Kur'an'a toplu uygulandı, yalnız karma görüldü.
3. **Aşama 0 §6 (metin tarihçi denetimi §8):** dört yapısal sayı — ـٔ geçen kelime **493**; sözcük ortasında ى geçen kelime **559**; sözcük içinde ۦ geçen kelime
   **39**; ۥ geçen kelime **29**. T3 için doğrudan bilgi taşımaz; T1 / T2-IC / T4 notunu genişletir.
4. **md. 80–83 (K-MT-2):** Tanzil karşılaştırması — 117 ayet farklı, 13 ilk ayette 25 harf eksik, 3 sözcük sınırı (2:181, 8:6, 13:37), 12:39 / 12:41 diş. Yapısal.
5. **md. 89c, 90:** harf tanımı; `tablolar/turetilmis_md83.json` (metin tarihçi / üretim) ayet ve sûre başına `harf_top`, `fHz_ort`, `satir_*` alanları taşır; depodadır.
   Bu taslağın yazarı yalnız `harf_top`'u okudu (§11.3).
6. **K-3 / H1-k2 koşusu (md. 75–76):** lemma düzeyi hitap ölçüleri; harf akışına dokunmaz; sonuçları KARARLAR'da (T3 ile ilgisiz).
7. **Depodaki öteki "otokorelasyon" geçişleri** (`tablolar/t2_triyaj.json`, `tablolar/t2_tur/`, `bulgular/aday_bulgular.json`): sûre düzeyinde Allah lafzı yoğunluğunun
   mushaf sırasındaki komşuluk otokorelasyonu (T2 adayı) — harf akışı değil; yazar bu adayların değerlerini okumadı (yalnız bağlam cümlesi görüldü). Ses dosyası
   betiklerindeki (`dalga.py`, `sesli_sinav2.py`, `formant_top_rung.py`) FFT akustiktir, harf akışı değildir. Yazar başka harf düzeyi periyot ölçüsü bulmadı;
   **denetçinin bağımsız taraması önerilir** (Mod C / ses çalışmaları dahil).
8. Aşama 0 sentetik güç tabloları (T3 güçleri, P* örnekleri) yalnız sentetiktir.

### 11.2 Kriptoloğun bilgisi
Kriptolog genel bilgi olarak Arapça metinlerde ال öneki ve fâsıla düzeninin varlığını bilir (§9.1); bu bilgi Kur'an harf akışının ölçümü değildir ve beklenen anomali
listesine sonuç görülmeden yazıldı.

### 11.3 Bu taslak yazılırken Kur'an üzerinde yapılan her şey (2026-12-08)
1. Dosya SHA256'ları (§3.1 tablosu; `sha256sum`).
2. `tablolar/taban_kunyesi.json` ve `tablolar/turetilmis_md83.json` için yalnız anahtar yapısı (alan adları) okundu.
3. `turetilmis_md83.json` → `kollar.ana.sureler[*].harf_top`: toplam (322.604) ve §4 eşik tablosu (eşiği geçen sûre sayısı, kapsanan harf oranı) hesaplandı ve ekrana basıldı.
   Sûre başına boylar ekrana basılmadı. Yapısal boydur; c_d, sıklık ya da periyot bilgisi içermez.
4. Örnek ayet metinleri (`metin_taban.metin(s, a, "ana")`; 12:39 ayrıca "disli") ve mealler (`notlar/okuma_metni.json`, `tablolar/calisma_meali.json`) okundu: 2:1, 2:3,
   12:39, 19:1, 33:35 (ilk 9 token), 37:1–3, 55:1, 55:2, 55:13, 77:15, 108:1–3, 112:1.
5. Depoda "otokor / kasiski / fft / periyodogram" sözcükleri dosya adı düzeyinde arandı; eşleşen satırların yalnız bağlam cümleleri görüldü (11.1 madde 7).
6. Başka hiçbir Kur'an verisi okunmadı. `aile3_t3.py` Kur'an verisini açmaz; sentetik denemeler `aile3_t14_guc.py` üreteçleriyle (Kur'an'dan eğitilmemiş; Aşama 0 §3 ayar beyanı).

## §12 Ortam
Python 3.13.18, numpy 2.5.3, scipy 1.18.1 (Aşama 0 ve K-3 ile aynı; gerçek kipte denetlenir). `PYTHONHASHSEED=0` (betik yoksa durur).

## §13 Parmak izi, dondurma, koşu düzeni (yer tutucular)
1. Sürüm 1: §15 kararları işlenir; `aile3_t3.py`'ye Kur'an kipi (metin_taban `tum_ayetler`, rasm-2 / iskelet akışları, SHA denetimleri, K5–K7 kolları, `TohumKaydi`) yazılır.
2. §8.3 güç yeniden ölçümü → `ciktilar/aile3/t3_guc_onkayit.json` (SHA: ‹…›); §8.1–8.2 kurallarıyla §8.4 köşeli yerleri doldurulur.
3. Karıştırılmış gerçek iskelet denemesi (K-3 §13.3a emsali): gerçek sûre yapısında, harfleri sûre içinde karıştırılmış akışla uçtan uca akış (S değeri raporlanmaz, yalnız "koştu").
   Bu adım Kur'an harflerini okur; yapılıp yapılmayacağı sürüm 1'de kullanıcıya sorulur.
4. Denetçi denetimi (ön-kayıt + betik). 5. **Dondurma (Seviye 3, kullanıcı):** `tablolar/aile3_t3_parmak.json` (SHA: ‹…›), içinde: `aile3_t3.py` ‹…›, bu metin ‹…›,
   `aile3_t14_guc.py` 1e8b2cf0…, `aile3_taban.py` 1ab258a5…, `metin_taban.py` 5b83779a…, `metin_duzeltme.json` 600b4860…, `aile3_donusum.json` 2853580d…,
   `kuran_veri.json` 64f9f07d…, `nakarat_katmani.json` e77b7c40…, güç çıktısı ‹…›; akış SHA'ları §3.1.
6. **Gerçek koşu (Seviye 3, T2'den sonra, oturumun tek koşusu):** `AILE3_A1_KOSU_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/aile3_t3.py --kuran` (sürüm 1'de açılır);
   çıktı `ciktilar/aile3/t3_sonuc.json`; ardından denetçi koşu denetimi; kayıt §16.3.

## §14 Sapma usulü
Dondurmadan sonra bu metin ve betikler değişmez. Her değişiklik: (i) gerekçe, (ii) sonucun görülüp görülmediği, (iii) etkilenen hücreler ile §16'ya "sapma" olarak
yazılır; Seviye 3 kullanıcı kararı (md. 58c). Sonuç görüldükten sonraki değişiklik ana hükmü değiştirmez; yalnız betimleme kolu olur. Dondurma öncesi sürüm farkları
sapma değildir, §16.1'de listelenir. §8.3 çıktısı görüldükten sonra §8.1 eşiği, §8.2 kapısı ve tasarım değiştirilirse bu bir sapmadır.

## §15 Açık noktalar (kullanıcıya; önem sırasıyla)

Kota notu: kullanıcıya tur başına en çok 3 kart (md. 58c). Öneri: tur 1 = AÇIK-1, AÇIK-2, AÇIK-3; tur 2 = AÇIK-4, AÇIK-5, AÇIK-6 + V paketi (toplu).
Açık ön-kayıt kotası (≤ 2): bu taslak bir yer tutar; yönetici öteki açık ön-kayıtları denetlemeli.

**AÇIK-1 — Test birimi ve en az sûre boyu (Seviye 2; ön-kayıt tanımı).**
Örnek: 108. sûre (Kevser) üç ayet, 100 harfin altında: إِنَّآ أَعْطَيْنَٰكَ ٱلْكَوْثَرَ · فَصَلِّ لِرَبِّكَ وَٱنْحَرْ · إِنَّ شَانِئَكَ هُوَ ٱلْأَبْتَرُ ("Şüphesiz biz sana Kevser'i verdik. Öyleyse Rabbin için namaz kıl ve kurban kes.
Asıl ardı kesik olan, sana buğzedenin ta kendisidir.") — 100 harflik gecikme bu sûrede hiç ölçülemez.
(a) Havuzlu tek test: ≥ 101 harflik 104 sûrenin sûre içi çiftleri tek ölçüde, tek p · (b) sûre sûre test: ≥ 2000 harflik 46 sûre ayrı ayrı, Bonferroni (B ≥ 919) ·
(c) bütün metin tek akış, sûre sınırı yok (T14 ile birebir; kesme kararına aykırı). **Eğilim (a)** + eşik ≥ 101; sûre başına değerler betimleme.
Sade: "Bütün sûreleri tek bir ölçümde mi tartalım, yoksa uzun sûreleri tek tek mi? Tek ölçüm daha güçlü; tek tek bakmak hangi sûrede olduğunu söyler ama her birinde zayıf kalır."

**AÇIK-2 — Aile 3 paydası ve α (Seviye 3; md. 58b yorumu, usul).**
Örnek ayet yok (usul sorusu). md. 58b: payda ailedeki ilk koşudan önce donar; Aşama 1 Aile 3'ün ilk koşusu.
(a) Payda = programın bütün planlı testleri (Aşama 1–3 + ELS = 9): T3 eşiği 0,05/9 ≈ 0,0056; sonraki aşamalar yeni aile açmadan bu paydayı kullanır ·
(b) Payda = yalnız Aşama 1 (1 test, eşik 0,05); Aşama 2, ELS, Aşama 3 her biri kendi ön-kaydıyla yeni aile (58b'nin "sonra gelen kart yeni aileye" hükmü; md. 71e'deki
"ELS Aile 3 içinde" ifadesi "Aile 3 programı içinde, ayrı payda" diye okunur) · (c) α harcama: Aşama 1'e 0,025, kalan 0,025 sonraki aşamalara (onların ön-kayıtlarında bölünür).
**Eğilim (b)** — 58b'nin lafzına en yakın; henüz tanımlanmamış testleri saymak spekülatif; aile sayısı her raporda yazıldığından okur toplam test sayısını görür.
Bilinen bedel: aileler arası düzeltme olmadığı için programın bütününde yanlış alarm olasılığı 0,05'i aşar.
Sade: "Bu test için 'şans eseri çıkma' payını ne kadar dar tutalım? Bütün programı hesaba katarsak bu test çok zorlaşır; yalnız bu testi sayarsak kolaylaşır ama
sonraki testlerin her biri kendi payını ayrıca kullanır."

**AÇIK-3 — T4h / T4s Aşama 1'de betimleme mi, hiç mi (Seviye 3; md. 78'den kısmi sapma).**
Örnek ayet yok (usul). Aşama 0: T4h öz-vekil null'da geçersiz (yanlış alarm 0,72 / 1,00); T4 testi md. 78 ile Aşama 3'e (kontrol korpusu) gitti.
(a) md. 78 aynen: T4h / T4s Kur'an'da hesaplanır, yalnız betimleme olarak raporlanır (Aşama 3'teki T4 testinin körlüğü bozulur) · (b) hiç: T4 Aşama 1'de hesaplanmaz,
Aşama 3'e kör kalır · (c) hesaplanır ama yalnız SHA'sı yazılır, değer Aşama 3 ön-kaydı donunca açılır. **Eğilim (b)** — betimleme değerinin tek kullanımı Aşama 3'ü
etkilemek olur; (c) aynı ekipte "görmemeyi" taahhüt etmeye dayanır, (b)'den fazlasını vermez.
Sade: "Harf düzeni ölçümünün ikinci türünü şimdi hesaplayıp yalnız not mu edelim, yoksa ileride karşılaştırma metniyle düzgün sınanacağı için şimdi hiç bakmayalım mı?"

**AÇIK-4 — Olumlu sonucu doğal kaynaklardan ayırma kolları (Seviye 2; ön-kayıt tanımı).**
Örnek 55:13 فَبِأَىِّ ءَالَآءِ رَبِّكُمَا تُكَذِّبَانِ ("Öyleyse ikiniz de Rabbinizin hangi nimetlerini yalanlarsınız?") — Rahmân sûresinde aynı ayet tekrar tekrar gelir; harf düzeninde
periyot gibi görünebilir. 37:1–2 وَٱلصَّٰٓفَّٰتِ صَفًّۭا · فَٱلزَّٰجِرَٰتِ زَجْرًۭا ("Saf saf dizilenlere andolsun, sürüp azarlayanlara") — ayet sonu kafiyesi.
(a) Üç kol önceden: K5 nakarat çıkarılmış, K6 fâsıla korumalı vekil, K7 liste ayetleri çıkarılmış (liste dilbilimciden, sonuç görülmeden) + §9.2 yorum tablosu ·
(b) yalnız K5 + K6 · (c) kol yok; olumlu sonuç yalnız "periyodik bileşen var" diye yazılır. **Eğilim (a)**; K7 listesi gecikirse (b).
Sade: "Test 'düzen var' derse, bunun bilinen nakarat ve kafiyeden mi geldiğini anlamak için şimdiden hangi ek kontrolleri yazalım?"

**AÇIK-5 — Duyarlılık kolları (Seviye 2).**
Örnek 2:3 يُنفِقُونَ ("…verirler"): rasm-2 ينفقون, konumlu iskelet BBFFWN (noktalar kalkar; ن sonda ayrı). 12:39 يَٰصَٰحِبَىِ (ana, dişsiz) / يَٰصَىٰحِبَىِ (dişli kol)
("Ey zindan arkadaşlarım!").
(a) İskelet + dişli koşulur, ham koşulmaz · (b) üçü de · (c) yalnız iskelet. **Eğilim (a)** — iskelet md. 79'da kararlaştırılmış kol; dişli md. 83a'da; ham kol md. 83 ile yerine geçti.
Sade: "Ana ölçümün yanında, noktasız yazım ve iki ayetteki yazım farkı için kontrol ölçümleri de yapalım mı?"

**AÇIK-6 — Null ayrıntısı: Markov derecesi, model havuzu, B (Seviye 2; varsayılan olarak toplu onaylanabilir).**
(a) Markov-2, 29 sembol, tek model (bütün ana akışın sûre içi üçlüleri), B = 999 (AÇIK-1/2 kararına göre §7.2 tablosundan; birim (b) ise 9999) · (b) Markov-2, sûre başına
model · (c) Markov-3. **Eğilim (a)** — Aşama 0'da ve bu taslağın duman denemesinde kalibre olan tek yapı.
Sade: "Karşılaştırma için üretilecek 'sahte Kur'an' metinlerinin kurallarını, önceden denenmiş biçimiyle mi kullanalım?"

**Varsayılanlar (V paketi; Seviye 2, toplu onay önerisi):**
- **V-1** Güç eşiği 0,80, iki dilde, R ≥ 100 (§8.1) ve kalibrasyon kapısı (§8.2), önceden.
- **V-2** Eşitlik gözlenen aleyhine; kesirli karar (§7.1); tek yönlü üst uç.
- **V-3** Kollar betimleme; hiçbir kol "kırılgan" tetiklemez (K-3 md. 72i emsali), md. 28g ilke olarak kayıtta.
- **V-4** §8.3 güç ölçümünde parça boyları sentetik (Kur'an sûre boyları kullanılmaz).
- **V-5** Tohum şeması §6.2; ortam §12.

## §16 Sürüm geçmişi, çatal kaydı, sonuç

### 16.1 Sürüm geçmişi
- Sürüm 0 (2026-12-08, kriptolog): ilk taslak; `betikler/aile3_t3.py` iskeleti (yalnız sentetik + öz-sınama), SHA256 4f570b2f…; duman çıktıları
  `t3_duman_D2_rho0.json` 37b8efd8…, `t3_duman_D1_rho0.json` f4979f2f…, `t3_duman_D2_S1_10.json` 83837775…, `t3_duman_D2_B999_sure.json` 066d1dab….

### 16.2 Bu taslakta yapılan sentetik denemeler (çatal kaydı; dürüst)
Hepsi `aile3_t3.py --sentetik`, sentetik parça boyları (log-düzgün 114 parça, eşik 101 → 85–105 parça), Kur'an verisi okunmadı. Tasarım (havuzlu c_d, simetrik standartlaştırma,
p kuralı, Markov-2 tek model, vekil boyu = parça harf boyu) **denemelerden önce** yazıldı; denemelerden sonra tasarımda değişen öğe yok.
| Deneme | Sonuç | Çıktı |
|---|---|---|
| `--oz-sinama` | tek parçada c_havuzlu ≡ otokor (fark 0); t3_A farkı 0; üç parçalı elle hesapla fark 0; B = 19'da karar ≡ T14 kuralı (2000/2000); kesirli karar örnekleri doğru | ekran |
| `--kuran` | durdu (kapalı) | ekran |
| D2, ρ = 0, R = 1, B = 3 | çalışma sınaması (5,7 sn) | ekran |
| D2, ρ = 0, R = 40, B = 19 | yanlış alarm 3/40 = 0,075 (MC 0,042) | `ciktilar/aile3/t3_duman_D2_rho0.json` |
| D1, ρ = 0, R = 40, B = 19 | yanlış alarm 2/40 = 0,05 (MC 0,034) | `t3_duman_D1_rho0.json` |
| D2, S1 VIG blok, ρ = 0,10, R = 20, B = 19 | güç 20/20 = 1,00 (P* = 7 her tekrarda; anahtar periyodu 7) | `t3_duman_D2_S1_10.json` |
| D2, ρ = 0, R = 2, B = 999 | süre sınaması: ≈ 50 sn / metin | `t3_duman_D2_B999_sure.json` |
Etiket: duman denemesi; güç tablosu değildir (R küçük). Güç yeniden ölçümü §8.3'te.

### 16.3 Sapma ve sonuç
(boş — dondurma ve koşu yapılmadı)
