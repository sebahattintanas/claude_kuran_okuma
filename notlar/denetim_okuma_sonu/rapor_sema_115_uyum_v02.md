# Denetim — Şema taslağı 1.1.4 → 1.1.5 fark teyidi + `uyum.py` v0.1.1 → v0.2 (commit 940a8ddf)

**Hüküm: KALIR (dar).** Diff'teki bütün değişiklikler dayanağa bağlanıyor (Z-1…Z-4, H-1…H-9, B-3, B-10, md. 133, md. 134). Kapsam dışı davranış değişikliği yok.
Şema §6 ile taslak §8 bayt bayt eşit. `uyum.py` v0.2'de md. 133 sırası ve md. 134 S8 tanımı kodda doğru. 43/43, iki koşu bayt-eşit. Eski ve yeni betiği aynı sentetik veride koşturup çıktı farkını tam taradım; fark yalnız beklenen alanlarda.
Kalma nedenleri iki dar kayıt maddesi: Z-1 (yeni SHA'lar "kayıtta" deniyor, ama hiçbir kayıtta yoklar) ve Z-2 (belgedeki "≥ 900 alanda çakışır" cümlesi bir eksik). İkisi de Seviye 1 belge düzeltmesi.
md. 128'in şemaya işlenmemiş olması bu commit'in kusuru değil, dondurmadan önce kapanmalı. Eşleme listesi §5'te.

Denetçi: bağımsız denetim, Mercek Oturum 25 gece. HEAD = 940a8ddf, HEAD~1 = 8aef3c5f. Kur'an üzerinde ölçüm yapılmadı. Yalnız sentetik veri kullanıldı; betikler depo dışında, `/tmp/den115/` altında
(`karsilastir.py`, `fark.py`, `bagimsiz.py`; eski sürümler `git show HEAD~1:` ile `/tmp/den115/eski/`).

## 0. Otomatik denetimler ve SHA
- `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0. **GEÇER.**
- `anahtar_denetim.py` (`betikler/` içinden, `PYTHONHASHSEED=0`): tabanla tek fark 2. satır (taranan 83827, taban 83696). BOZUK 258 = 258. Önceki iki denetimdeki farkla aynı. **GEÇER**; taban yenileme hâlâ ayrı bir Seviye 1 iş.
- `boyut_denetim.py`: rc 0. `git status` temiz.
- Önceki SHA'lar (eşleme sat. 5–6) HEAD~1 ile birebir: şema f52f9889, taslak e115c737, kuyruk cd9b654c, `uyum.py` a1887112, `uyum_sinama.py` 2c2989ab, MA6 439c11d6, `SEMA_114_DEGISIKLIK.md` 8797a655. **GEÇER.**
- Yeni SHA'lar: şema 2c21535b…, taslak e9391ad3…, kuyruk 8f7bc593…, `uyum.py` 2d050cdf…, `uyum_sinama.py` 006ae98c…, MA6 0a4b6019…, `SEMA_114_DEGISIKLIK.md` 8e9a9303…
  Bunlar commit mesajında yok, `notlar/` altında da hiçbir dosyada yok. Bkz. **Z-1**.

## 1. Diff kapsamı
- **Şema.** Hunk'lar şunlar: durum (sat. 3–4), §3 `ifade` (H-1), §4 ölçek tablosu + md. 133 bloğu + md. 134 bloğu (sat. 128–145), kör tekrarlarda Δ (md. 134 S7), ön-dolgulu alanlar (H-8), §5 tablo (H-2, H-3, Z-3), "Üreten lemma" tanımı (Z-3), §5 `vakif` (Z-1), "Seçilmedi" (H-9), §6 (sürüm 2.2, Körlük Z-3), §8 `okuma2_girdi.py` (H-2, Z-3), §8 uyum satırı, §9 1.1.5, §11-4 (Z-2), §11-9, §12 başlığı (H-5), §12-8 ve §12-9 (Z-1).
  Hepsi eşleme tablosunda. Eşlenmemiş bir değişiklik yok. **GEÇER.**
- **Taslak.** Word-diff ile baktım: başlık, durum, 2.1 notu (H-6), 2.2 notu, §6-1 (H-7, Z-3), §8 başlığı, madde, K-1 satırı, §10 başlığı. **GEÇER.**
- **Kuyruk.** Q-49 B-3 düzeltmesi (eski ifade alıntı olarak duruyor), Q-57 (c) ertele + bedel (Z-4), "Sade" satırı, silme listesine "2.2", "Kayıt olarak kalır" satırı (H-4). Q-57 "Soru" satırındaki "1.1.4 §6" → "§6 (1.1.4'ten beri; 1.1.5'te de)" değişikliği eşleme tablosunda yok, ama içerik değiştirmiyor (H-a). **GEÇER.**
- **MA6 ve `SEMA_114_DEGISIKLIK.md`.** B-3 düzeltmesi ve "Karar: md. 133" satırı var. Z-2 satır ayrımı, sürüm notu ve Z-1 düzeltme notu doğru. **GEÇER.**
- **Q-57 (c).** Seçenek ve bedeli yazılı: G-2b'siz donarsa fiilen (b), G-2b'li donarsa fiilen (a). Ne zaman yazıldığı beyan edilmiş. Z-4 karşılandı.

## 2. Bayt eşitliği ve Z-3
- Şema §6 bloğu = taslak §8 bloğu: **eşit**, 45 satır, 7738 bayt, sha256 dfb1f5e4b549dd29…, her dosyada tek geçiş. Eşlemedeki sayılarla aynı. Üç dosya NFC.
  1.1.4'e göre blokta yalnız iki yer değişti (difflib): "sürüm 2.1 → 2.2" ve Körlük cümlesi. **GEÇER.**
- K-1 cümlesinin yeni dizgesi şemada 1 kez, taslakta 2 kez (§6-1, §8) birebir geçiyor. Eski "lemmalarına ait" ifadesi yalnız alıntı olarak duruyor (taslak 2.2 notu, şema sat. 196); kural metninde kalmadı. **GEÇER.**
- Z-3 tanımı (i) olarak yazılmış: üreten lemma = adayı doğuran tokenın ham `LEM`'i; `aralik`'ta gölge / fark lemmalı token geçmesi adayı düşürmez. Sentetik vaka §8'de. Dört kullanım yeri tutarlı.
  Tek pürüz: §8'deki 1.1.4 cümlesi "gölge lemmalı tetiksiz ayet **aday üretmez**". Z-3'ten sonra bu cümle, aynı ayette bir işaret varsa `uc_k1` adayının da düşeceği biçiminde okunabilir (H-b).

## 3. `uyum.py` v0.2
**Seçim sırası (md. 133).** Kod sat. 568–582:
- iki okuyuculu nominal alanda `olcu` > `seyrek` → PABAK > κ;
- `eksik_birim` dalı kalkmış;
- öteki durumlarda (3+ okuyucu, çok etiketli, sıralı) `olcu` yoksa α.

Bağımsız sentetik vakalarla doğruladım (`bagimsiz.py`; tohum [7, 7, 7], B = 2000, 20 küme):

| Vaka | v0.2 | v0.1.1 |
|---|---|---|
| Örnek B, 10 / 1580 / 5 / 5 + A'da **satır yok** (1 birim) | PABAK 0,9875 `guvenilir`, yanında α 0,663617, eksik 1, n(α) = 1600 | α 0,6636 `guvenilmez` |
| Örnek B + tek taraflı **kural `uygulanmaz`** | PABAK 0,9875 `guvenilir` | α `guvenilmez` |
| kol_farki (A `belirsiz_okuyucu`, B `yok`), üç kol | 0,9897 / 0,9897 / 0,9875; üçü PABAK, `guvenilir` (B-4 kalktı) | `ikincil_bo_eksik` α 0,664 `guvenilmez` |
| 3 okuyucu, seyrek nominal | α (0,7757 `sinirli`) | — |
| `olcu: alfa` / `olcu: pabak` (2 okuyucu, yaygın) | α 0,6713 / PABAK 0,6667 | — |
| çok etiketli, 2 okuyucu | MASI-α | — |

**S8 (md. 134 (ii)).** Değer kümesinde üç eksik kod yazılı ama gözlenmemişse, üç kolda k = 2 ve PABAK 0,666667 (v0.1.1: k 4 / 5 / 4, PABAK 0,7778 / 0,7917 / 0,7778).
Okuyucu `uygulanmaz` ve `belirsiz_metin` / `belirsiz_okuyucu` yazdığında bunlar sayılıyor: birincil kolda k = 4 (`belirsiz` birleşik), `ikincil_ayri`'de 5, `ikincil_bo_eksik`'te 3. Kod (sat. 530–531) md. 134 metniyle birebir. **GEÇER.**

**`yaninda`.** {`alfa`, `alfa_n_birim`, `eksik_veri_birim`} her alanda ve her kolda var; uç koşullu H1 κ özetlerinde de var. `sonuc["alfa"]` her zaman dict olduğu için `None` hatası olmaz. **GEÇER.**

**Tohum akışı belgesi = kod.**
- alan `[t, sira]` / `[t, sira, kol_no]` (sat. 836);
- kararlılık `[t, sira, 100 + o_i]` (sat. 921);
- öğe `[t, sira, j]` (sat. 904);
- uç `[t, 900 + j, k_no]` (sat. 875);
- koşullu H1: F1 bootstrap'ından sonra, H1 boşsa çekilmez (sat. 661, 678–683).

Hepsi belgeyle birebir. `[…, 900]` ile `[…, 900, 0]` farklı akış veriyor (denendi). **GEÇER**, Z-2 dışında.

**≥ 900 koruması.** Gerekçe doğru (B-10). Ama çakışma `sira ≥ 900` olduğunda doğar, yani alan sayısı ≥ **901** olunca. Denedim: alan sira 900 kol 1 = uç j 0 k_no 1, akışlar özdeş.
Koruma 900'de kesiyor, yani bir birim fazla temkinli; zararsız. Belge (sat. 75) "alan sayısı ≥ 900 olursa çakışır" diyor; bu yanlış. Sınama da tam 900 alanla, yani çakışmayan sınırda deniyor. Bkz. **Z-2**.

**v0.1.1 → v0.2 davranış farkı (tam tarama).** Eski ve yeni betiği aynı ana sentetik veride (12 alan, uç dahil) koşturdum ve JSON'u yaprak yaprak karşılaştırdım (`fark.py`, 133 fark).
Farklar yalnız şunlar:
- `secim_gerekcesi` metinleri;
- yeni `yaninda` alanı;
- `olcu` α → κ: `cevap` 3 kol, `eksik` alanının `ikincil_bo_eksik` kolu, `eksik_s8` alanının `ikincil_bo_eksik` kolu (md. 133);
- `tetik_s8` ve `eksik_s8` alanlarında k, kategoriler, tablo, PABAK ve GA'ları, `yayginlik`, ppos / pneg (md. 134 S8);
- sürüm ve SHA.

Uç F1 ve GA'ları (S3, S5, S9 ilk yarı), kararlılık K / U / Δ / çoğunluk (S7), öğe hizalaması ve öteki bütün sayılar **bit bit aynı**. S3 / S5 / S7 / S9'da değişiklik yok. **GEÇER.**

Eşlemede yazmayan iki yan etki var; ikisi de md. 133 / 134'ün doğrudan sonucu:
- (i) uç koşullu H1 κ'sı (`iliski`, `yon`, `isaret_turu`) da md. 133 sırasına girer; eksik veride α'dan κ / PABAK'a geçebilir (H-c).
- (ii) **K = 1 kenarı.** Değer kümesinde tek eksik-olmayan değer varsa ve iki okuyucu hep aynı değeri vermişse, v0.1.1 eksik kod sayesinde k = 2 ile PABAK 1,0 `guvenilir` veriyordu. v0.2'de k = 1, PABAK `None`, bant `kestirilemedi`. Bu md. 134 (ii)'nin doğru sonucu, ama belgede ve sınamada yok (H-d).

## 4. `uyum_sinama.py`
- `PYTHONHASHSEED=0`, iki koşu: rc 0, **43/43**. Çıktılar bayt-eşit (`cmp`).
- Eski 35 sınamayla ad ve değer karşılaştırması: 34 satır, ayrıntı değerleri dahil birebir aynı. Değişen tek sınama "MA2 B: eksik veri varsa α…" → "md. 133: … κ". Gerekçesi md. 133 ve kod yorumunda yazılı. **GEÇER.**
- Yeni iki alan listenin sonuna eklenmiş (indeks 10, 11). Mevcut alanların sırası ve akışları değişmemiş; bunu 34 aynı satır doğruluyor.
- Yeni 8 sınama eşlemedeki tanımlarla örtüşüyor. md. 133 Gereği'ndeki iki sınama ("n(α) = n(κ)" ve "seyrek alanda tek eksik bandı değiştirmez") var.

## 5. md. 128 şemaya işlenmemiş — doğrulandı (okurken fark edildi, matematikçi; denetimde teyit)
Şemada `sinirli`, "0,10", "0,90", "Q-45/46/47" dizgeleri hiç geçmiyor. "md. 128" yalnız durum satırındaki bağlayıcı listede (125–128), md. 133 bloğundaki "(md. 128a)" atfında ve §11-9'da geçiyor.
md. 128 metni (KARARLAR sat. 2013–2021) ise taslağın düzeltilmesini açıkça istiyor: "Taslaktaki 'ayet içi Macar eşlemesi' ifadesi buna göre düzeltilir".
**§4 "Uç" maddesi (sat. 148) hâlâ "ayet içi Macar eşlemesi" diyor.** Bu, kodla (sûre içi, pencereli) ve md. 128c ile çelişiyor. Dondurmadan önce kapanmazsa ön-kayıt ile betik ayrışır.

**Kod 128'i zaten uyguluyor:**
- 128a: sat. 540–545 (ikili alanda pozitif pay, `pozitif` yoksa en küçük pay, < 0,10 ya da > 0,90; çok kategoride en büyük pay > 0,90) ve sat. 573;
- 128b: `bant()` sat. 351–360, nokta ≥ 0,67 → `sinirli`; ≥ 0,80 ama alt sınır < 0,67 de buraya düşer;
- 128c: `uc_hizala` sat. 629–641. H2 ve H3 grup anahtarı (sûre, çift), maliyet `pencere` (aynı sûre, |Δsıra| ≤ N). Macar eşlemesi grup içinde, yani sûre içinde (`katmanli_hizala` sat. 429–451). H1 ise aynı `isaret_token`.

Yani md. 128 için kod değişmez; yalnız şema metni değişir.

**Seviye 1 belge düzeltmesi, eşleme listesi** (yeni sürüm 1.1.6; diff ile; kullanıcının sözleri KARARLAR md. 128'den birebir):
| # | Yer (1.1.5 satırı) | Bugün | Olması gereken | Kod karşılığı |
|---|---|---|---|---|
| 1 | sat. 3 durum | "md. 92–105, 125, 131, 132, 133 ve 134 işlendi" | listeye 128 eklenir; sat. 4 "Kullanıcı kararları (md. 92–105, 125, 128, 131–134)" | — |
| 2 | sat. 128 ölçek tablosu, "(seyrekte PABAK; …)" | seyrek tanımı yok, karar atfı yok | "seyrekte PABAK birincil, κ yanında; seyrek = ikili alanda pozitif pay < 0,10 ya da > 0,90, çok kategoride en büyük pay > 0,90 (Q-45'te kullanıcı: "(a) PABAK birincil"; md. 128a). Seçilmedi: (b) κ her zaman birincil · (c) seyrekte bant yok" | sat. 540–545, 573 |
| 3 | sat. 150 "Bant: nokta ≥ 0,80 ve %95 alt sınır ≥ 0,67; n < 30 bant yok (MA2 B)" | `sinirli` ve `guvenilmez` tanımsız; boşluk durumu yok | "… → `guvenilir`; nokta ≥ 0,67 → `sinirli` (nokta ≥ 0,80 ama alt sınır < 0,67 de `sinirli`; Q-46'da kullanıcı: "(a) sinirli"; md. 128b); aksi `guvenilmez`. Seçilmedi: (b) `guvenilmez` · (c) `kestirim_genis`" | `bant()` sat. 351–360 |
| 4 | sat. 148 "Uç" | "ayet içi Macar eşlemesi" | "Macar eşlemesi sûre içinde, pencere şartıyla (±N, md. 102); H3 H2 ile aynı pencereyi kullanır (Q-47'de kullanıcı: "(a) Sûre içi, pencereli"; md. 128c). Seçilmedi: (b) H3 yalnız aynı ayette · (c) H3 pencere şartsız" | `uc_hizala` sat. 629–641 |
| 5 | §9 | — | 1.1.6 satırı: "md. 128 (Q-45–Q-47) §4'e işlendi; md. 128 Gereği ('ayet içi' → 'sûre içi, pencereli'); kod değişmedi" | — |
| 6 | §4 sat. 157 kararlılık bantları | "(≥ 0,80, %95 alt sınır ≥ 0,67)" | "bu bölümün bantları (md. 101b, 128b)" atfı (isteğe bağlı) | `kararlilik` sat. 935 |

Satır 2'de "ikili alan" tanımının açık kalan bir yanı var (bilgi; yeni karar değil). md. 134 (ii)'den sonra, iki değerli bir alanda bir okuyucu bir eksik kod yazarsa kodda k = 3 olur. Seyreklik o zaman pozitif payla değil, en büyük payla ölçülür ve ppos / pneg hesaplanmaz.
Bu satır md. 128a'nın metnini birebir aktarmalı, yorum eklememeli. "İkili" sözünün değer kümesine mi yoksa k'ye mi bağlı olduğu kod kitabı kartında görünür olmalı (H-e; Seviye 2 olabilir, yöneticinin takdiri).

## Bulgular
**Z-1 (zorunlu; iddia–kanıt; Seviye 1).** `SEMA_115_UYUM_v02_DEGISIKLIK.md` sat. 6 "Yeni SHA'lar yönetici kaydında / commit mesajında" diyor. Commit 940a8ddf'in mesajında SHA yok; `notlar/` altında da 2d050cdf / 006ae98c hiçbir dosyada geçmiyor.
Düzeltme: yeni SHA'lar (§0'daki yedi dosya) eşleme dosyasına ya da yönetici kaydına yazılsın, ya da cümle "henüz yazılmadı" olarak düzeltilsin.

**Z-2 (zorunlu; belge = kod; Seviye 1).** `uyum.py` sat. 75 ve sat. 8–9 "alan sayısı ≥ 900 olursa çakışır" diyor. Doğrusu: `sira` ≥ 900, yani alan sayısı ≥ 901. Bunu denedim.
Düzeltme: cümle "alan sayısı > 900 olursa çakışır; koruma bir fazla temkinle 900'de keser" olsun. Ya da koşul `> 900` yapılıp sınama 901 ile koşsun. Kod değişirse SHA değişir.
Belge cümlesi en kısa yol.

**Hafif**
- H-a: Kuyruk Q-57 "Soru" satırındaki sürüm atfı değişikliği eşleme tablosunda yok. Bir satır eklenmeli.
- H-b: Şema §8 `okuma2_girdi.py`'deki "gölge lemmalı tetiksiz ayet aday üretmez" ifadesi "… `k_tetik` adayı üretmez (Z-3: aynı ayetteki meşru `uc_k1` adayı korunur)" olmalı.
- H-c: Uç koşullu H1 κ'sının da md. 133 sırasına girdiği eşlemeye ve belgeye bir cümleyle yazılmalı.
- H-d: K = 1 kenarı (§3 (ii)) belgeye yazılmalı ve bir sınama eklenmeli: tek değerli değer kümesi + oybirliği → PABAK `None`, `kestirilemedi`.
- H-e: §5 satır 2'deki "ikili alan" belirsizliği (bilgi).
- H-f: Şema md. 134 bloğundaki "eşlemi üreten betiğin sınamasına girer" ibaresi denetim önerisidir (`rapor_q48_q49_kart.md` B-9), md. 134 metninde yok. "(denetim B-9)" etiketi eklenmeli.
- H-g: §12-9 iki şey söylüyor: "İçerirse liste tam 26" ve ölçüt "kod kitabındaki lemma kümesi ⊆ 26". Bunlar aynı şey değil. Ayrıca kod kitabının pilot dışı örneklerindeki öteki lemmalar ⊆ 26 şartını bozar.
  Öneri: "kod kitabındaki 🜂 tetik listesi = 26 (içerirse); kod kitabının tümünde gölge / fark lemmalarıyla kesişim boş".

## GEÇER için gerekenler
Z-1 ve Z-2 (ikisi de Seviye 1 belge düzeltmesi). Hafifler önerilir. md. 128 eşlemesi (§5) ayrı bir Seviye 1 düzeltmesi olarak dondurmadan önce yapılmalı.
Sonra kısa bir fark teyidi yeter: yalnız bu satırların değiştiği diff ile gösterilir. `uyum.py` değişirse 43/43 ve iki koşu yeniden yapılır.
Ekip masası için kart önerisi (görev "yalnız rapor" dediği için yazmadım): betik sürüm geçişlerinde "eski ve yeni betik aynı sentetik veride, JSON yaprak farkı" taraması her v0.x denetiminin standart adımı olsun. Bu denetimde S3 / S5 / S7 / S9'un değişmediği yalnız bu yolla tam gösterilebildi.
