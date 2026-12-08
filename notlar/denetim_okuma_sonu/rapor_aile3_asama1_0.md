# Denetim — Aile 3 Aşama 1 ön-kayıt taslağı sürüm 0 (kriptolog, 385429a5)

**Denetçi**, Mercek Oturum 22, 2026-12-08. Denetlenen: `notlar/ONKAYIT_aile3_asama1.md` (sürüm 0, DONDURULMADI), `betikler/aile3_t3.py`
(4f570b2f…), `ciktilar/aile3/t3_duman_*.json` (4 dosya). Bağlam: `AILE3_ASAMA0_rapor.md`, `KRIPTOLOG_TUR3_…md` §2.8 ve §3.1, KARARLAR md. 28g, 53d, 58b–c,
71c–h, 72i/m/q, 77–79, 83, 86, 89c, 90, 91c; `aile3_parmak_2.json`; `aile3_t14_guc.py`; CLAUDE.md "Usul".

## SONUÇ: **KALIR**

Betik, SHA'lar ve körlük çekirdeği temiz. Ama belgede iddia–kanıt uyuşmazlığı (güç cümlesi), onaylı programın bir karar kuralının eksikliği,
iki seviye hatası ve AÇIK-2 gerekçesinde kullanıcı sözünün yeniden yorumlanması var. Bunlar kullanıcıya kart gitmeden düzelmeli (§8, D-1 … D-9 zorunlu).

---

## 1. Otomatik denetimler

| Denetim | Sonuç |
|---|---|
| `cd tablolar && python ../betikler/turkce_denetim.py` | karşılıksız kök **0** ✓ |
| `PYTHONHASHSEED=0 anahtar_denetim.py` vs `ciktilar/anahtar_denetim_raporu_tohum0.txt` | diff ≠ 0 (taban 70 BOZUK, şimdi 221). Neden bu commit değil: BOZUK listesi aday taban `…tohum0_aday_0a6f88c.txt` ile **satır satır aynı**; tek fark taranan sayı 83.361 → 83.413 (yeni dosyalar). Taban değişimi KUYRUK Q-34'te kullanıcı kararı bekliyor. Bu commit yeni BOZUK eklemiyor ✓ |
| `boyut_denetim.py` | 40 MiB üstü dosya yok, çıkış 0 ✓ |

## 2. KARARLAR atıfları (madde no + içerik)

§0'daki 18 atıf ve gövdedeki atıflar (28g, 53d, 58b, 58c, 71c, 71d, 71e, 71h, 72i, 72m, 72q, 77, 77a, 78, 79, 79a, 83, 83a, 83b, 86, 89c, 90, 91c) tek tek açıldı.
Madde numaraları ve içerikleri doğru. 72m bir emsal olarak doğru kullanılmış ("tutmazsa sana dönülür").
Kullanıcı sözü ile yorumun ayrılması üç yerde eksik:
- **AÇIK-2 (b)** (satır 325–327): md. 71e'deki kullanıcı sözü "Aile 3 içinde", "Aile 3 programı içinde, ayrı payda" diye **yeniden okunuyor**. Bu kriptoloğun yorumu,
  ama metinde kullanıcı kararının değiştirilmesi olarak işaretlenmemiş. md. 71c'de de kullanıcının onayladığı program tümüyle "Ayrı aile: **Aile 3**".
  Eğilimin gerekçesi olan "58b'nin lafzına en yakın" ifadesi de tartışmalı. 58b'deki "sonra gelen kart yeni aileye" hükmü, ilk koşudan sonra gelen *yeni kartlar*
  içindir. Aşama 2, Aşama 3 ve ELS ise yeni kart değil, md. 71c / 71e ile zaten onaylanmış programın parçaları (bkz. §6) → D-3.
- **§8.4** (satır 186): "md. 78 taslağının son hâli" deniyor. Ama md. 78'de kullanıcının onay verdiği cümle "≥ %5 bitişik periyodik blok … dışlar" diyor ve bu cümle
  Aşama 0 tablosuyla çelişiyor (D1 0,525 < 0,80). Taslak bu çelişkiyi adıyla söylemiyor; köşeli yere bırakıyor ve "beklenen" diye yine %5 yazıyor (§3 bulgu B-1) → D-1.
- **§8.1**: 0,80 eşiği md. 78'de "aranırken bulundu" etiketiyle kayıtlı (Aşama 0 tablosu görüldükten SONRA konmuş). §8.1 aynı değeri "ÖNCEDEN" diye tanımlıyor.
  Bu yalnız Aşama 1 ölçümüne göre doğru; değerin kökeni (Aşama 0 sonrası) etiketle taşınmalı → D-8.

## 3. İddia–kanıt (tam sayım)

**Doğrulananlar:**
- §4 eşik tablosu. `turetilmis_md83.json` `kollar.ana.sureler[*].harf_top` ile yeniden hesaplandı (sûre başına değer ekrana basılmadı): toplam 322.604; 101 → 104 / 0,998 ·
  200 → 93 / 0,993 · 1000 → 68 / 0,949 · 2000 → 46 / 0,855 · 5000 → 20 / 0,578 · 10000 → 7 / 0,327. **Hepsi aynı.** md. 90 eşitliği:
  Σ len(rasm2_tokenlar(metin_taban ana)) = **322.604** = harf_top toplamı ✓. 108. sûre < 101 harf ✓.
- §7.2 tablosu: 6 satırın hepsinde α/m, en az B = 20m − 1, karar r eşiği (20·m·(r+1) ≤ B+1) yeniden hesaplandı ✓. "46 × 9 → B ≥ 8279" ✓.
- §8.5 sayıları, `t14_guc.json` öz-vekil hücreleriyle: S1 %5 0,525 / 1,00; %1 0,025 / 0,025; %10 1 / 1; S2 %1 0,05 / 0,10; S3 0,00–0,15 ✓ (yuvarlamalar doğru).
- §16.2 duman tablosu: yanlış alarm D2 3/40 (r = 0 olan tekrarlar 6, 9, 13), D1 2/40 (2, 31); S1 %10 20/20, P* = 7 her tekrarda; parça sayısı 85–105 ✓.
- Süre kestirimleri (≈ 50 sn / metin, B = 9999 ≈ 9 dk, R = 200 ≈ 3 sa / hücre) çıktılardaki `sure_sn` ile tutarlı ✓.

**Uyuşmayanlar:**
- **B-1 (güç cümlesi, §8.4 ↔ §8.5).**
  - §8.4'teki "beklenen" metin "**≥ %5** oranında … çok alfabeli blok şifre" diyor. §8.5 ise aynı hücre için "%5 **belirsiz** (D1 0,53 < 0,80)" diyor. Belge kendi içinde çelişiyor.
  - S2'de gömme tanımı atlama = 1/ρ (Aşama 0 §2: 1000, 100, 20, 10, 4). Buna göre "oran ≥ %10" ⇔ "atlama ≤ 10". §8.4'teki "atlama ≤ 25 olan ≥ %10 … gömme" ve §8.5'teki
    "atlama ≤ 25 (oran ≥ %4), oran ≥ %10 → evet" satırı kanıtın ötesine geçiyor. Atlama 20'de (ρ = 0,05) güç yalnız D1 0,25 / D2 0,675, yani "bilgisiz".
    Kanıtla desteklenen yalnız "atlama ≤ 10" (ρ ≥ 0,10). md. 78 taslağındaki ifade de aynı hatayı taşıyor; sürüm 1'de düzeltilip kullanıcıya gösterilmeli.
- **B-2.** §6.1 (i) Aşama 0 D2 yanlış alarmını "0,07" yazıyor; `t14_guc.json` değeri 0,075 (md. 78'de de 0,07). Kesme yuvarlaması; yazılırsa 0,075.
- **B-3.** §3.2 K3 "fark 13 ilk ayette 25 harf" diyor. Ham kol ile ana arasındaki fark buna ek olarak 12:39 / 12:41 dişini de içeriyor (322.581 + 25 − 2 = 322.604).
- **B-4.** §8.3'te "Ek kol: S2'de atlama 20 ve 50 ayrı" yazıyor, ama `gom()` atlamayı orana bağlıyor (d = 1/ρ). Atlamanın oranla bağımsız ayarlanması betikte YOK.
  Sürüm 1'de ya yeni bir şema olarak (yazılı tanımıyla) eklenmeli ya da cümle çıkmalı.
- **B-5.** §8.1 güç ölçümünün "**seçilen tasarımla** (birim, eşik, B, α/m)" yapılacağını söylüyor. §8.3 ise "B ≥ 20m − 1'in 5 katı yeterlidir (… B = 99)" diyor.
  Gerçek koşuda B = 999 ise güç B = 99 ile ölçülmüş olur ve bu "seçilen tasarım" değildir. Hangisi geçerli olacak, sürüm 1'de tek cümleyle sabitlenmeli → D-6.
- **B-6.** AÇIK-6 (a) "birim (b) ise 9999" diyor; §7.2'de birim (b) ≥ 5000 için önerilen B 3999. Eşiğe bağlı yazılmalı.

## 4. SHA'lar

Bütün dosya SHA256'ları `sha256sum` ile, akış SHA'ları `metin_taban.akis_sha` / `birlesik_sha` ve `aile3_taban.kuran_akis()` ile yeniden üretildi (yalnız karma; sıklık yok):

| Öğe | Belge | Yeniden | |
|---|---|---|---|
| aile3_parmak_2.json | e53bab7c… | e53bab7c… | ✓ |
| ana rasm-2 / ana iskelet | abd31f92… / 32e89655… | aynı | ✓ |
| dişli rasm-2 / dişli iskelet | 7b7ac07a… / 7cdfcfd4… | aynı | ✓ |
| ham kol rasm-2 / iskelet (md. 79) | 3821491d… / 9bc5c619… | aynı | ✓ |
| birleşik ana / dişli | 9d071b4b… / 4e94bccf… | aynı | ✓ |
| aile3_parmak.json, aile3_donusum.json, aile3_taban.py, metin_taban.py, metin_duzeltme.json, kuran_veri.json | §3.1 | aynı (6/6) | ✓ |
| aile3_t14_guc.py / t14_guc.json / nakarat_katmani.json | 1e8b2cf0… / 5765b7b0… / e77b7c40… | aynı | ✓ |
| **aile3_t3.py** | 4f570b2f324cf499… | 4f570b2f324cf499eadd0ef10196f2b99f43802975ae19af9f4290872d12e838 | ✓ |
| duman çıktıları (4) | 37b8efd8 / f4979f2f / 83837775 / 066d1dab | aynı | ✓ |

`aile3_parmak_2.json` içindeki `akis_sha` ve `dosyalar` alanları belgedeki tabloyla birebir aynı ✓. Not: belge "ana konumlu iskelet akışı" diyor, API'deki kip adı `"iskelet"`
(`akis_sha("ana","iskelet_konumlu")` ValueError veriyor). Sürüm 1'de gerçek kip yazılırken kip adı doğru kullanılmalı.

## 5. Betik

- **Kur'an kipi kapalı:** `--kuran` satır 195–196'da, hiçbir veri yüklenmeden `sys.exit` ile çıkıyor. `kuran_parcalari()` NotImplementedError veriyor.
  `--kuran` bayrağını bu denetimde **koşmadım** (izin sistemi engelledi); kapanış statik okumayla doğrulandı.
- **`veri/` açılmıyor:** `--oz-sinama`, Python audit hook'u ile koşuldu. Depodan açılan dosyalar yalnız `aile3_t3.py`, `aile3_t14_guc.py` ve onun `__pycache__` .pyc'si.
  `metin_taban` / `aile3_taban` içe aktarılmıyor. `aile3_t14_guc.py` da `veri/`'yi açmıyor (satır 4 ve `open(` taraması).
- **İçe aktarma:** `t3_A`, `otokor`, `DMAX`, `PMAX`, `akisa`, `gom`, `D1`, `D2`, `SEMALAR`, `A`, `SP` → `T14.*`. Kopya değil, `spec_from_file_location` ile aynı dosya ✓.
- **§5.2'deki dört fark kodla uyumlu:** (1) `Parcalar` + `c_havuzlu` = Σ_s eşleşme / Σ_s(n_s − d) ✓ · (2) `p_sira`: r = #{S_b ≥ S_0 − tol}, p = (r+1)/(B+1) ✓ ·
  (3) `vekil_parca`: boşluk atılıp ilk `n_harf` harfe kesiliyor ✓ · (4) `markov2(parca_akislari)`: bütün parçaların üçlülerinden tek model ✓.
  Düzeltme terimi 1e-9 × (tek-sembol sıklığı) T14 ile aynı; standartlaştırma simetrik, ddof = 1 ✓.
  Bildirilmemiş öteki farklar (önemsiz): rastgele sayı tüketim sırası (parça başına ayrı akış) ve "B = 19'da aynı karar" iddiası. İkinci iddia yalnız S_b'nin S_0'ın tol
  kadar altında olduğu (ölçüsü sıfır) durumda ayrışır.
- **Öz-sınama:** `PYTHONHASHSEED=0 python3 -B betikler/aile3_t3.py --oz-sinama` koşuldu. c_havuzlu ≡ otokor: true; t3_A farkı 0,0; B = 19'da karar ≡ T14 kuralı: true;
  sınırı aşan çift farkı 0,0; karar örnekleri (r 49 / 50, m 8 r 5 / 6) doğru ✓. (Örnekler m = 8 ile, tablodaki m = 9 değil; zararsız.)
- **Duman yeniden üretimi:** `--sentetik --dil D2 --sema S1_VIG_blok --oran 0.10 --R 20 --B 19` aynı tohumla koşuldu (çıktı depo dışına).
  SHA b2427fcf…, kayıtlı dosyanınki 83837775… → **bayt eşit DEĞİL**. Tek fark `sure_sn` alanı (69 / 66 sn; duvar saati).
  Bu alan 66 yapılıp aynı `json.dump` biçimiyle yazılınca SHA = **83837775…** → geri kalan içerik bayt bayt aynı ✓.
  Sonuç: tohum, sıralama ve cwd'den bağımsızlık sağlam; ama çıktı SHA'sı zamana bağlı alan yüzünden yeniden üretilemiyor → D-10.

## 6. Usul

- **md. 71c "gerçek koşu T2'den sonra"** §0, §1 ve §13.6'da yazılı ✓. Dondurma ve koşu ayrı Seviye 3 ✓. Oturum başına 1 koşu ✓.
- **md. 78'den sapma:** AÇIK-3 (b) "md. 78'den kısmi sapma", Seviye 3 olarak etiketli ✓.
- **Eksik (önemli): TUR3 §2.8'deki Aşama 1 karar kuralı.** md. 78'in "md. 71c'de onaylı §2.8 programı" dediği programda Aşama 1'in bir kuralı var: "profil doğal dil sahte
  metinlerinden ayrılmıyorsa → Aşama 2 yalnız betimleme; ayrılıyorsa → … Aşama 2'de o ölçünün yerel taraması". Ön-kayıt bu kuralı ne uyguluyor ne kaldırıyor.
  §10'da Aşama 1 sonucunun Aşama 2'yi nasıl etkileyeceği yazılı değil. Oysa bu kural AÇIK-2'deki test sayımını doğrudan değiştirir: AÇIK-2 (a)'daki "9 test",
  Aşama 1 null çıkarsa Aşama 2'nin test olmaktan çıkabileceğini hesaba katmıyor → D-2.
- **Seviye hataları:**
  - **V-3** (hiçbir kol kırılganı tetiklemez) Seviye 2 toplu pakette. Ama K-3'teki emsali (md. 72i + 72q) kullanıcıya **Seviye 3 usul** olarak tek tek soruldu
    (72q: "md. 28g aynen", çelişki notuyla). V-3, md. 28g'yi Aile 3'te fiilen etkisiz bırakır → paketten çıkıp tek kart (Seviye 3) olmalı → D-4.
  - **AÇIK-5 (c)** "yalnız iskelet", md. 83a'da kullanıcının kararıyla ("(a) Dişsiz ana + dişli kol", Seviye 3) kurulan dişli kolu düşürüyor.
    `aile3_parmak_2.json` `kol_tanimi.disli` de "duyarlılık kolu (md. 83a)" diyor. Bu seçenek Seviye 2 kartta sunulamaz; ya çıkmalı ya kart Seviye 3'e çıkmalı.
    §3.2 K2 satırındaki "koşulur (ucuz)" gerekçesi de "md. 83a gereği" diye yazılmalı → D-5.
  - **AÇIK-1** Seviye 2 olarak sunuluyor, ama (b) seçeneği Aile 3 paydasını m = 46'ya çıkarıyor (payda AÇIK-2'de Seviye 3). Şüphede üst seviye kuralı gereği
    Seviye 3'e çıkmalı ya da AÇIK-2 ile tek kart olmalı (öneri, D-13).
- **Kart biçimi (CLAUDE.md: örnek ayet Arapça + meal, (a)/(b)/(c), eğilim, Sade):** AÇIK-1, AÇIK-4 ve AÇIK-5 tam ✓. AÇIK-2 ve AÇIK-3'te "Örnek ayet yok (usul)" gerekçesi yazılı.
  **AÇIK-6'da örnek ayet yok ve neden olmadığı da yazılmamış**. AÇIK-6 tek kartta üç ayrı soruyu (derece, model havuzu, B) topluyor; seçenekler bu üç ekseni kapsamıyor
  (D-9, öneri).
- **Örnek Arapça metinler bayt eşitliği** (`metin_taban.metin(s, a, kol)` ile; 14 parça): 2:1, 19:1 TAM ✓; 2:3, 12:39 ana, 12:39 dişli alt dizgi ✓.
  **37:1, 37:2, 37:3, 55:13, 77:15, 33:35 (ilk 5 sözcük), 108:1, 108:2, 108:3 bayt bayt AYNI DEĞİL.** Hepsinde `NFC(metin()) ⊂ belge` doğru.
  Belgedeki biçimler NFC'lenmiş: şedde + hareke sırası kanonik sıraya dönmüş (U+0651 U+064E → U+064E U+0651), ا + ٓ (U+0627 U+0653) → آ (U+0622) birleşmiş.
  `kuran_veri.json` `ar` alanında NFC olmayan ayet sayısı 5.771. Kanonik eşdeğer, görsel fark yok, rasm-2'yi değiştirmiyor (Aşama 0 denetimi: NFC ile değişen ayet 0).
  Yine de §11.3 madde 4 metinlerin `metin()`'den alındığını söylüyor → D-7.
- **Mealler** `notlar/okuma_metni.json` ile aynı (37:1–3, 55:13, 108:1–3, 12:39 ilk cümle, 2:3 kısmi) ✓.
  (108:3 `calisma_meali.json`'da farklı: "Asıl soyu kesik olan, sana kin besleyendir". Belge okuma metnini izliyor; kaynak §11.3'te iki dosyayı birlikte anıyor. Hangi meal kaynağı, tek cümle.)
- **"Aranırken bulundu / okurken fark edildi" etiketleri:**
  - §16.2 sentetik; §4 tablosu yapısal; ikisi için etiket gerekmez ✓.
  - Eksik 1: 0,80 eşiğinin kökeni (yukarıda, D-8).
  - Eksik 2: §9.1'deki doğal anomali listesinin bir kısmı (fâsıla, nakarat, 37 / 55 / 77 örnekleri) projenin Okuma 1 deneyiminden geliyor
    (ör. aday 804: sûre 27'de fâsıla harf dağılımı tam sayımla "ararken bulundu"). Liste "sonuç görülmeden" yazıldı (T3 sonucu açısından doğru), ama kaynağı
    "okurken fark edildi" diye etiketlenmeli (D-9 içinde).
- **Ölçüm / yorum ayrımı:** §11.1(1)'deki "tek-harf sıklıkları T3'ün karar istatistiği hakkında bilgi taşımaz" bir yorumdur ve makul. "Kriptolog yorumu" diye işaretlenebilir.

## 7. Körlük (bağımsız tarama)

Tarama: `git grep` (8.159 izli dosya) otokor / autocorr / kasiski / periyodogram / fft / coincidence / vigen / spektr / tesadüf indeksi; ayrıca harf + periyot / döngü
eş-geçişleri; `bulgular/aday_bulgular.json`, `tablolar/t2_*`, `tablolar/matematikci_mercek.json`, ses betikleri, `betikler/uretim/*`.

- **Gerçek Kur'an harf akışında periyot / otokorelasyon / Kasiski / IC / FFT hesabı BULUNMADI** ✓. Kriptoloğun beyanı bu çekirdekte doğru.
- Doğru sınıflanmış eşleşmeler: `t2_triyaj.json` / `t2_tur/*` (sûre düzeyi Allah yoğunluğu lag-1 otokorelasyonu); `dalga.py`, `formant_top_rung.py`, `sesli_sinav2.py`,
  `imza_nedir.py` (akustik spektrum); `kesif/kriptolog/demo_sentetik.*` (yalnız sentetik); `bulgu_fatiha_fraktal.json` (sözcük düzeyi uzaklık profili, harf akışı değil).
- **Beyanda eksik olanlar (D-9):**
  1. **Harf düzeyi türetilmiş akışlar:** `veri/kuran_veri.json` ve `turetilmis_md83.json` içinde ayet başına `bits` (her harf için sesli / değil 0-1 dizgisi),
     `p0110` (bits içinde "0110" örtüşmeli sayısı) ve `ritim_kod` (birim başına kod dizisi) var. Bunlar harf akışının 2 sınıflı / tecvid izdüşümleri; Mod C ses çalışmaları
     bunlarla yapıldı. Kriptolog `turetilmis_md83.json`'u açtı (yalnız anahtarlar + `harf_top` okunduğu beyan ediliyor). Bu alanların varlığı ve görülüp görülmediği yazılmalı.
  2. **Mod C / `kuran_v22.html` depoda yok** (`git ls-files`'ta yok). Orada harf ya da bits dizisi üzerinde periyot / spektrum yapılıp yapılmadığı bu depodan
     **denetlenemez**. Beyan "denetlenemedi" demeli; kullanıcıya tek satırlık soru önerilir.
  3. `tablolar/matematikci_mercek.json`: "Döngüsel '43 harf/satır' yakalandı (satir_tam = harf // 43, totoloji)". Depoda kayıtlı tek "harf periyodu" gözlemi bu.
     P = 43 > PMAX ve alan tanımından gelen bir yapay iz; T3'e bilgi taşımaz. Yine de "görülenler" listesine girmeli.
  4. Okuma 1'de bütün ekip 6.236 ayeti okudu; `fs` / `fasila_tipi` marjinalleri sûre sûre görüldü (aday 804 vb.). T3 ana istatistiği için bilgi değil.
     Ama K6 (fâsıla korumalı vekil) yorumunun körlüğü için "kısmen bilinir" notu gerekir.
- **`turetilmis_md83.json` `harf_top`'tan çıkarılan sûre-boy tablosu körlük açısından SORUN DEĞİL.** Gerekçe: T3'te sûre boyu yalnız paydayı (Σ(n_s − d)) ve parça
  yapısını belirler; gözlenen ile vekilde aynıdır, c_d / A_P / z hakkında bilgi taşımaz. Eşik seçimini (AÇIK-1) yapısal bilgiye dayandırmak usule uygun.
  Ben de aynı toplamları yeniden hesapladım (sûre başına değer basmadan); yeni bilgi yok.
  İki koşul: (i) V-4 (b) seçilip yapısal boy vektörü sentetik güçte kullanılırsa bu körlük beyanına yazılmalı (taslak zaten öyle diyor ✓);
  (ii) "Sûre başına boylar ekrana basılmadı" iddiası doğrulanamaz (öz-beyan). Boylar zaten yapısal ve kamuya açık olduğundan önemsiz.

## 8. Düzeltme listesi

**Zorunlu (kullanıcıya kart gitmeden, sürüm 0 → 0.1 ya da sürüm 1'de):**
1. **D-1 (§8.4, §8.5, satır 187–199):** Güç cümlesinin "beklenen" kısmı §8.5 ile uyumlu olmalı: S1 için "≥ %10", %5 "bilgisiz". S2 için "atlama ≤ 10 (oran ≥ %10)" yazılmalı;
   "atlama ≤ 25" ifadesi kaldırılmalı ya da atlama 20–25 için "bilgisiz (D1 0,25)" denmeli. md. 78'de kullanıcının onayladığı taslak cümlenin %5 kısmı ve atlama ifadesi
   Aşama 0 tablosuyla çelişiyor. Bu çelişki AÇIK kartında kullanıcıya açıkça söylenmeli (cümle değişikliği = md. 78 metninden sapma; Seviye 3, tek tek).
2. **D-2 (§10, §2, AÇIK-2):** TUR3 §2.8'deki Aşama 1 → Aşama 2 karar kuralı (md. 71c onaylı program) ön-kayda yazılmalı: ya aynen uygulanır (§10'a cümle)
   ya da kaldırılması bir sapma olarak (Seviye 3) AÇIK listesine girer. AÇIK-2 (a)'daki "9 test" sayımı bu kurala göre yeniden yazılmalı.
3. **D-3 (AÇIK-2, satır 325–328):** (b) seçeneği md. 71c ("Ayrı aile: Aile 3") ve md. 71e ("Aile 3 içinde") kullanıcı sözlerini değiştirir. Kart bunu "kullanıcı kararının
   yeniden yorumu / değişikliği" olarak açıkça yazmalı ve iki sözü tırnakla vermeli. "58b'nin lafzına en yakın" gerekçesi düzeltilmeli: 58b "sonra gelen *kart*"tan
   söz ediyor; Aşama 2, 3 ve ELS yeni kart değil.
4. **D-4 (V-3, §2 satır 38–39):** V paketinden çıkarılmalı; md. 72q emsaliyle Seviye 3 usul kartı olarak tek tek sorulmalı (md. 28g'nin Aile 3'teki etkisi).
5. **D-5 (AÇIK-5, §3.2):** (c) "yalnız iskelet" seçeneği md. 83a'yı düşürüyor; ya kaldırılmalı ya kart Seviye 3'e çıkmalı. K2 dişli satırına dayanak olarak "md. 83a gereği koşulur" yazılmalı.
6. **D-6 (§8.1 ↔ §8.3):** Güç yeniden ölçümünün B'si tek anlamlı olmalı: ya gerçek koşunun B'si ile ölçülür ya da §8.1'deki "seçilen tasarımla" cümlesi
   "B = 5 × (20m − 1) ile, gerçek koşu B'si daha büyükse güç alt sınırdır" diye değişir.
7. **D-7 (örnek Arapça metinler; §9.1, AÇIK-1, AÇIK-4):** 9 parça `metin()` çıktısının NFC biçimi, ham baytı değil. Ya ham metin aynen kopyalanmalı ya da §11.3 madde 4'e
   "örnekler NFC biçimindedir (kanonik eşdeğer)" notu yazılmalı.
8. **D-8 (§8.1):** 0,80 eşiğinin değeri Aşama 0 güç tablosu görüldükten sonra seçildi (md. 78 "aranırken bulundu"). "ÖNCEDEN" yalnız §8.3 ölçümüne göre doğru;
   cümleye bu etiket ve köken eklenmeli.
9. **D-9 (§11 körlük beyanı; AÇIK-6):** §7'deki dört eksik eklenmeli (bits / p0110 / ritim_kod alanları; Mod C / kuran_v22 depoda yok, denetlenemedi;
   "43 harf/satır" totolojisi; Okuma 1 fâsıla bilgisi ve §9.1 için "okurken fark edildi" etiketi). AÇIK-6'ya örnek ayet ya da "örnek yok (null ayrıntısı)" gerekçesi yazılmalı.

**Önerilen (sürüm 1'de; bunlar olmadan da kart gidebilir):**
10. **D-10 (tekrarlanabilirlik):** `sure_sn` duvar saati alanı ayrı bir günlük dosyasına alınmalı ya da SHA kaydı "sure_sn hariç kanonik JSON" üzerinden tutulmalı.
    Gerçek koşu çıktısının (`t3_sonuc.json`) SHA'sı bu yüzden yeniden üretilemez olur.
11. **D-11 (yöntem sınırı, §6.1 / §8.2):** Tek havuzlu Markov-2 modeli sûreler arası heterojenliği (Mekkî kısa sûreler ile uzun Medenî sûreler arasında farklı harf ve
    üçlü dağılımları) taşımaz. D1 / D2 sentetik dilleri homojen; §8.2 kalibrasyon kapısı bu kaynaktan gelebilecek yanlış alarmı **sınayamaz**.
    Yerel taban ±3 düzgün kısmı siler, ama yine de ön-kayda "bilinen sınır" yazılmalı. Güç ölçümüne parça başına farklı parametreli sentetik dil karışımı
    (heterojen kol) eklenmesi önerilir. AÇIK-6 (b)'nin artısı olarak da karta yazılmalı.
12. **D-12:** B-2 (0,075), B-3 (dişli −2 harf), B-4 (S2 atlama 20 / 50 kolu betikte yok), B-6 (AÇIK-6 B değeri) düzeltmeleri; §3.1'deki iskelet akışının API kip adı "iskelet".
13. **D-13:** AÇIK-1'i Seviye 3'e çıkar ya da AÇIK-2 ile birleştir (birim (b) paydayı değiştirir).

## 9. Ekip masası için kart önerisi (yazılmadı; yöneticiye)

"Bu ölçü neyi kaçırır": T3 öz-vekil testi, gözlenen metnin kendi Markov-2 modeline karşı sınanıyor. Kalibrasyon homojen sentetik dillerle yapılıyor;
gerçek metnin heterojenliği (sûre türleri, fâsıla rejimleri) ise havuzlu modelde ortalanıyor. "Geçti" sonucu şifreden çok model uyumsuzluğunu ölçebilir.
K5 ve K6 kolları nakarat ve fâsılayı ayırıyor, ama sûreler arası rejim farkını ayırmıyor. Matematikçi turuna önerilir.
Ayrıca gizli çatallanma kaydı: §16.2'de 7 deneme listelenmiş; depoda 4 çıktı var ve listeyle tutarlı. Commit tek (385429a5) olduğu için "tasarım denemelerden önce yazıldı"
iddiası git geçmişiyle doğrulanamaz (öz-beyan).

## 10. Bu denetimde Kur'an üzerinde yapılanlar

SHA'lar (dosya ve akış karması). `harf_top` toplamı ve eşik sayımları (§4 tablosunun aynısı). Σ rasm-2 token uzunluğu (322.604). 14 örnek parçanın `metin()` ile bayt
karşılaştırması. `kuran_veri.json` `ar` alanında NFC olmayan ayet sayısı (5.771). Hiçbir harf sıklığı, otokorelasyon, periyot, entropi ya da p değeri hesaplanmadı veya görülmedi.
