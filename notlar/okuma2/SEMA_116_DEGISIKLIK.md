# Şema taslağı 1.1.5 → 1.1.6 — değişiklik eşlemesi (matematikçi; Mercek Oturum 25 gece, 2026-12-11; Seviye 1 belge düzeltmesi)

Kaynaklar: KARARLAR md. 128 (128a Q-45, kullanıcı: "(a) PABAK birincil"; 128b Q-46, kullanıcı: "(a) sinirli"; 128c Q-47, kullanıcı: "(a) Sûre içi, pencereli");
denetim `notlar/denetim_okuma_sonu/rapor_sema_115_uyum_v02.md` (KALIR dar) §5 eşleme listesi ve hafif bulgular H-a…H-g.
**Kur'an üzerinde ölçüm yok.** `uyum_sinama.py` yalnız sentetik veriyle koştu. `uyum.py` DEĞİŞMEDİ (davranış da belge de; SHA aynı).

**SHA'lar (sha256).**
- Önceki (HEAD 9145c1ab): şema 1.1.5 2c21535bfa4a892081a0924998f28784593dd2e63d7adb76bdf20002e666e5c5 · `uyum.py` v0.2 68eb2471f969a7aac77660bee1cbadb74d0eed959dbf544cc9b05b5fd42b8383
  (Z-2 belge düzeltmesinden sonraki SHA; 940a8ddf'teki 2d050cdf… değil — `SEMA_115_UYUM_v02_DEGISIKLIK.md` sat. 6'daki "yeni SHA sonraki commit'te" bu değerdir)
  · `uyum_sinama.py` 006ae98c79aa67a81518af6c6687ad88c3c998c7ae6b5d29347cce7e0a704f15 · gölge taslağı 2.2 e9391ad3dbc078adc64c3ff885fd3c805d61b58f95e60db22f026c5050fe06f7
  · `SEMA_115_UYUM_v02_DEGISIKLIK.md` 48f337d427b2997c9eae09130a2592f1ed9ac4b0a0394134b620eee94924bad0.
- Yeni: şema 1.1.6 3bf2d301f7170ba7054cfa2dddb20f2e90455017e018dd0306d302167570a539 · `uyum.py` 68eb2471… (değişmedi) · `uyum_sinama.py` 816f276c840f6c7217489703568d26d53bbb238cc29d6f7b2824fdfbe1aa626b
  · gölge taslağı e9391ad3… (değişmedi) · `SEMA_115_UYUM_v02_DEGISIKLIK.md` eada7d570d92cf5e0f052e75ac18f858c7df7f8c2f9192b4d65da6c0f774e179. Bu dosyanın SHA'sı kendi içine yazılamaz; commit'te.
Satır numaraları yeni (1.1.6) şemaya göredir.

## md. 128 — denetim §5 eşleme listesi
| # | Denetim satırı | Nerede (1.1.6) | Yapılan | Kod karşılığı (`uyum.py` v0.2) |
|---|---|---|---|---|
| 1 | durum | sat. 3–4 | işlenen listeye md. 128; tarih parantezine 1.1.6; "Kullanıcı kararları (md. 92–105, 125, 128, 131–134)" | — |
| 2 | ölçek tablosu, seyrek | sat. 128 | "seyrekte PABAK birincil, κ yanında; seyrek = ikili alanda pozitif pay < 0,10 ya da > 0,90, çok kategoride en büyük pay > 0,90 (Q-45'te kullanıcı: "(a) PABAK birincil"; md. 128a; seçilmedi: (b) · (c))" — md. 128a metni birebir, yorum yok | sat. 540–545 (seyrek), 573 (seçim) |
| 3 | bant | sat. 162–164 | `guvenilir` / `sinirli` (nokta ≥ 0,67; MA2 B) / `guvenilmez` / `bant_yok`; bant boşluğu → `sinirli` (Q-46'da kullanıcı: "(a) sinirli"; md. 128b; seçilmedi: (b) · (c)); `kestirilemedi` durumu | `bant()` sat. 351–360 |
| 4 | §4 "Uç" | sat. 155–158 | "ayet içi Macar eşlemesi" → "Macar eşlemesi sûre içinde, pencere şartıyla … H3 H2 ile aynı pencereyi kullanır (Q-47'de kullanıcı: "(a) Sûre içi, pencereli"; md. 128c; seçilmedi: (b) · (c))"; eski ifade yalnız alıntı olarak duruyor (md. 128 Gereği) | `uc_hizala` sat. 629–641; `katmanli_hizala` |
| 5 | §9 | sat. 486–492 | 1.1.6 satırı | — |
| 6 | kararlılık bantları (isteğe bağlı) | sat. 171 | "(≥ 0,80, %95 alt sınır ≥ 0,67; md. 101b, 128b)" | `kararlilik` (`bant()` çağrısı) |

Kullanıcının sözleri KARARLAR md. 128 (sat. 2013–2021) ile karşılaştırıldı: üç alıntı birebir. `sinirli` için 0,67–0,80 aralığı kullanıcı kararı değil, MA2 B (tur 2 matematikçi kartı) bandıdır; md. 128b yalnız boşluğu bağlar — metinde ayrı yazıldı.

## Hafif bulgular H-a…H-g
| Bulgu | Nerede | Yapılan |
|---|---|---|
| H-a | `SEMA_115_UYUM_v02_DEGISIKLIK.md` İş 1 tablosu (yeni satır, "taslak sürümü" satırından sonra) | kuyruk Q-57 "Soru" satırındaki sürüm atfı değişikliği kayda eklendi; 1.1.6'da eklendiği ve kaynağı yazılı. Kuyruk dosyası değişmedi |
| H-b | şema §8 `okuma2_girdi.py` (sat. 383) | "gölge lemmalı tetiksiz ayet `k_tetik` adayı üretmez (Z-3: aynı ayetteki meşru `uc_k1` adayı korunur)" — Z-3 "üreten lemma" tanımıyla çelişmez. `SEMA_114_DEGISIKLIK.md` sat. 37'deki eski ifade tarihî kayıt, değiştirilmedi |
| H-c | şema §4 Uç bileşenleri (sat. 159–161) | H1 koşullu alanlar iki okuyuculu nominal: md. 133 sırası (seyrekse PABAK, değilse κ; α + eksik birim yanında); kod `isaret_turu` için de verir. `uyum.py` belgesine yazılmadı (SHA değişmesin diye; gerekirse ayrı Seviye 1 iş) |
| H-d | şema §4 md. 134 bloğu (sat. 148–150); bant satırı (sat. 164); §8 uyum satırı (sat. 389); `uyum_sinama.py` `v02_islev_sinamalari` sonu | k = 1 kenarı belgelendi; yeni sınama: değer kümesi ["var"] + üç eksik kod, 40 birim oybirliği → üç kolda k = 1, PABAK ve κ nokta `None`, birincil ölçü PABAK, bant `kestirilemedi`; 20 birimde `bant_yok`. **44/44** |
| H-e | şema §4 sat. 131–134 | bilgi notu (karar değil): kod "ikili"yi k = 2 okur; k = 3 durumunda en büyük pay, ppos / pneg yok; kod kitabı kartında görünür olmalı (Seviye 2 olabilir, yöneticinin takdiri) |
| H-f | şema §4 md. 134 bloğu (sat. 143) | "eşlemi üreten betiğin sınamasına girer — bu ibare denetim önerisidir, `rapor_q48_q49_kart.md` B-9; md. 134 metninde yok" |
| H-g | şema §12-9 (sat. 556–562); §12 başlığı | tek ölçüt: (i) tetik listesi varsa = 26 (küme eşitliği, NFC); (ii) iki durumda da kod kitabında lemma olarak geçen dizgelerin gölge 51 / fark 30 ile kesişimi boş. "⊆ 26" kalktı (gerekçe yazılı). Matematikçi önerisi etiketi duruyor; karar Seviye 2 |

Ayrıca: §11-9'a "Durum (1.1.6)" satırı (denetim KALIR dar; Z-1 / Z-2 9145c1ab; md. 128 işlendi; 44/44; `uyum.py` değişmedi; fark teyidi bekliyor).

## Doğrulamalar
- **Bayt eşitliği:** şema §6 madde bloğu = gölge taslağı §8 madde bloğu: **EŞİT**, 45 satır, 7738 bayt, sha256 dfb1f5e4b549dd29… (1.1.5 ile aynı; blok değişmedi, taslak dosyası değişmedi).
- **`uyum_sinama.py`:** `PYTHONHASHSEED=0`, iki koşu rc 0, **44/44**, çıktılar bayt-eşit. Eski sınama dosyası (HEAD) aynı `uyum.py` ile 43/43; yeni çıktı ile farkı yalnız yeni sınama satırı ve sayaç.
- `git diff`: şemada 13 hunk (`-U0`), hepsi yukarıdaki tablolarda; `uyum.py` diff'i boş. Şema NFC. `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0.
- "ayet içi Macar" dizgesi şemada yalnız md. 128c Gereği alıntısında (sat. 157) geçer.

## Yapılmayanlar
- `uyum.py` belge başlığı hâlâ "TASLAK 1.1.5" ve H-c cümlesi yok: SHA'yı korumak için dokunulmadı (davranış değişmez şartı). İstenirse ayrı Seviye 1 iş, 43+1 sınama ve iki koşu yeniden.
- H-e "ikili" sorusu karara bağlanmadı (kod kitabı kartı). §12-8 / §12-9 açık.
- Commit / push yapılmadı (görev gereği).
