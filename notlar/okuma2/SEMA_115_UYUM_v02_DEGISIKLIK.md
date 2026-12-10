# Şema taslağı 1.1.4 → 1.1.5 ve `uyum.py` v0.1.1 → v0.2 — değişiklik eşlemesi (matematikçi; Mercek Oturum 25 gece, 2026-12-11)

Kaynaklar: denetim `notlar/denetim_okuma_sonu/rapor_sema_114.md` (KALIR dar: Z-1…Z-4, H-1…H-9); KARARLAR md. 133 (Q-49, kullanıcı: "(c) Boş birim ölçüyü değiştirmez")
ve md. 134 (Q-48, kullanıcı: "(a′) Bugünkü gibi, S8 sabit"); denetim `notlar/denetim_okuma_sonu/rapor_q48_q49_kart.md` (B-2, B-3, B-10).
**Kur'an üzerinde ölçüm yok.** `uyum.py` yalnız sentetik veriyle koşturuldu (`uyum_sinama.py`). Önceki SHA'lar: şema f52f9889…, gölge taslağı e115c737…, kuyruk cd9b654c…,
`uyum.py` a1887112…, `uyum_sinama.py` 2c2989ab…, MA6 439c11d6…, `SEMA_114_DEGISIKLIK.md` 8797a655…. Yeni SHA'lar (commit 940a8ddf; denetim `rapor_sema_115_uyum_v02.md` Z-1 üzerine yazıldı): şema 1.1.5 2c21535b… · gölge taslak 2.2 e9391ad3… · kuyruk 8f7bc593… · `uyum.py` v0.2 2d050cdf… · `uyum_sinama.py` 006ae98c… · MA6 0a4b6019… · `SEMA_114_DEGISIKLIK.md` 8e9a9303…; `uyum.py` belge cümlesi (Z-2) bu kayıttan sonra düzeltildi, yeni SHA sonraki commit'te.
Satır numaraları yeni (1.1.5) dosyaya göredir.

## İş 1 — şema 1.1.5, gölge taslağı 2.2, kuyruk
| Bulgu | Nerede | Not |
|---|---|---|
| Z-1 `vakif` okuyucu alanı | şema §12-8 (sat. 529); §5 `vakif` cümlesi "açık nokta §12-8"; §4 (H-8) §12-8 atfı | "dondurmadan önce kapanır"; yol: alan tanımı (Seviye 2) ya da `vakif`'ı gizliden çıkarmak (md. 132'yi değiştirir, Seviye 3); varsayılan yazılmadı |
| Z-1 `kodkitabi.md` 26 tetik listesi | şema §12-9 (sat. 533) | içerirse tam 26 (`k_tetik_listesi.json` 9bc96018…), gölge / fark yok; denetim ölçütü "(matematikçi önerisi)" etiketli |
| Z-1 yanlış iddia | `SEMA_114_DEGISIKLIK.md` "Yapılmayanlar" | "şemada açık" → düzeltme notu (doğru olmadığı ve 1.1.5'te §12-8 / §12-9 olarak eklendiği) |
| Z-2 eşleme tablosu | `SEMA_114_DEGISIKLIK.md` İş 2 tablosu | başa "satır numaraları 1.1.2'ye göre (74bf1831)" notu; satır ikiye ayrıldı: eski 397 = 1.1.2'de §11-4 → **değişti** (Kapandı notu); §9 1.1 madde 3 → tarihî, değiştirilmedi |
| Z-2 §11-4 teyidi | şema §11-4 | `git show 74bf1831` sat. 397 = §11 madde 4 ("Q-27 kararı … sorulur") doğrulandı. Bugünkü §11-4 md. 132 "Gereği"ne uygun: "Kapandı (md. 132 …)" + dondurma kartı teyitleri (`ifade` gizli: yönetici önerisi; G-2b: Q-57). Maddeye teyit cümlesi eklendi |
| Z-3 "üreten lemma" | şema §5 tablonun altı (sat. 195) tanım; §5 tablo yasak sütunu; §6 Körlük; §8 `okuma2_girdi.py` (+ sentetik vaka); taslak §6-1, §8 madde, §8 K-1 cümlesi | tanım (i): üreten lemması gölge 51 / fark 30'da olan aday 0; `aralik`'ta gölge / fark lemmalı token geçmesi adayı düşürmez. Sentetik vaka (§8 `okuma2_girdi.py`): kutbunda gölge / fark lemmalı token geçen `uc_k1` adayı ve bir `kalip` adayı korunur; üreten lemması gölge / fark kümesinde olan sentetik aday paketi durdurur. `okuma2_girdi.py` henüz yazılmadı; vaka onun denetim ölçütüdür |
| Z-4 Q-57 ertele | kuyruk Q-57 (c) (sat. 396); "Sade:" satırı | bedel: G-2b'siz donarsa fiilen (b), G-2b'li donarsa fiilen (a); erteleme ancak şema dondurma kartına kadar; ne zaman yazıldığı beyanı |
| H-1 | şema §3 `ifade` | "okuyucu onaylar (md. 132 sonrası: bkz. aşağı — aday gizli, "onay" okuma sonrası eşlemedir)" |
| H-2 | şema §5 tablo; §8 `okuma2_girdi.py` üretir sütunu | `ifade` katmanı yasağı md. 132 katman kümesinden; "üretilip `gizli/`de tutulması: yönetici önerisi; şema dondurma kartında teyit" |
| H-3 | şema §5 tablo | "(… md. 131; md. 132)" |
| H-4 | kuyruk Q-57 silme listesi | "Kayıt olarak kalır, silinmez": şema §9 1.1.4 ve 1.1.5 satırları + değişiklik / denetim dosyaları; taslak 2.1 **ve 2.2** notları |
| H-5 | şema §12 başlığı | "(1.1; 1.1.1, 1.1.4 ve 1.1.5'te güncellendi)" |
| H-6 | taslak sürüm 2.1 notu | "**okurken fark edildi**, matematikçi — etiket 2.2'de eklendi" |
| H-7 | taslak §6-1 | "Paket betiği `k_tetik` katmanına yalnız `tetikler: true` satırlarının girdiğini doğrular (`uc_k1` adayları işaret kalıplarından gelir; md. 132)" |
| H-8 | şema §4 ön-dolgulu alanlar | `vakif` κ'sı → §12-8 |
| H-9 | şema §5 "Seçilmedi" | "(a2) + `kalip` ve `vakif` (DN5; (a1) / (a2) bölmesi DNs (2))" |
| md. 133 | şema §4 "Birincil ölçü sırası" (sat. 131); ölçek tablosu satırına atıf | iki okuyuculu nominal: alan tanımı > seyrekse PABAK (md. 128a) > κ; α + asimetrik eksik birim sayısı yanında; 3+ okuyucu ve çok etiketli / sıralı alanda α; asimetrik eksik tanımı (B-3); seçilmeyenler |
| md. 134 | şema §4 "Uyum ölçüm ayrıntıları" (sat. 138); kör tekrarlar maddesine "Δ okuyucu başına" | S3, S5, S7, S9 (ilk yarı) v0.1.1 gibi; S8 (ii); S6 bilgi; S9 ikinci yarı `uyum.py` belgesinde; seçilmeyenler |
| md. 133 / B-3 | kuyruk Q-49 (sat. 349); MA6 `okuma2_tur6/matematikci.md` sat. 124 | "md. 103b yüzünden" → kapı / satır asimetrisi; eski ifade düzeltme notunda alıntı olarak durur. MA6 S10'a "Karar: md. 133" satırı |
| durum / §8 / §9 / §11-9 | şema sat. 3–4; §8 uyum satırı; §9 1.1.5 satırı (sat. 465); §11-9 durum | bağlayıcı md. 130–134; Q-48 / Q-49 kapandı; uyum sentetik sınamaları; `uyum.py` v0.2 durumu |
| taslak sürümü | başlık, durum, sürüm 2.2 notu, §8 başlığı (1.1.5), §8 satır notları, §10 başlığı | Z-3 madde metnini değiştirdiği için 2.1 → 2.2; §6 madde başlığındaki "sürüm 2.2" iki dosyada aynı |
| kuyruk Q-57 "Soru" satırı (1.1.6'da eklendi; denetim `rapor_sema_115_uyum_v02.md` H-a) | kuyruk Q-57 "Soru" (sat. 392) | sürüm atfı "1.1.4 §6" → "§6 (1.1.4'ten beri; 1.1.5'te de)"; içerik değişmedi, yalnız atıf |

**Bayt eşitliği:** şema §6 madde bloğu ile taslak §8 madde bloğu (`- **Gölge karşılaştırması** (` … `pilotta nasıl davrandığını betimler.\n`) Python ile karşılaştırıldı:
**EŞİT**, 45 satır, 7738 bayt, sha256 dfb1f5e4b549dd29…; her dosyada tek geçiş. K-1 cümlesi (Z-3 sürümü) şemada 1, taslakta 2 kez (§6-1, §8), aynı dizge. Bütün dosyalar NFC.
Bloktaki değişiklik yalnız iki yer: "sürüm 2.1" → "sürüm 2.2" ve Körlük cümlesi (Z-3).

## İş 2 — `betikler/okuma2/uyum.py` v0.2 (DONMAMIŞ taslak)
| Değişiklik | Kod | Kaynak |
|---|---|---|
| Birincil ölçü seçimi | `alan_kol_uyumu`: `eksik_birim > 0 → α` dalı kalktı; iki okuyuculu nominal alanda alan `olcu` > seyrekse PABAK > κ; 3+ okuyucu / çok etiketli / sıralı değişmedi (α) | md. 133 |
| `birincil.yaninda` | {`alfa`, `alfa_n_birim`, `eksik_veri_birim`} her alanda, her kolda | md. 133 "her zaman yanında" |
| S8 k | `kk` = değer kümesinin eksik kod olmayan değerleri (kol eşlemesinden geçmiş) ∪ gözlenen; eksik kod yalnız gözlenirse | md. 134 |
| Belge | başlık (v0.2, şema 1.1.5, md. 128 / 133 / 134); "Nominal" maddesi; tohum akışları kodla birebir (alan, ikincil kol, kararlılık, öğe, uç, koşullu H1 çocuk akışı; W paylaşımı; çakışma koşulu); md. 128 / 134 ile karara bağlanan "v0.1 seçimi" etiketleri madde numarasına çevrildi | md. 128, 134; B-10 |
| Akış koruması | alan sayısı ≥ 900 → rc 1 (çakışma alan sayısı ≥ 901'de doğar — `sira` = 900; koruma bir alan temkinli, zararsız; denetim Z-2) | B-10 (yeni davranış yalnız bu uç durumda) |

`SURUM = "0.2"`. Hesap yolu (bootstrap, GA, bant, hizalama, kararlılık) değişmedi.

**`uyum_sinama.py`: 43/43** (önce 35/35). İki koşu (`PYTHONHASHSEED=0`) çıktısı bayt bayt aynı; içte "aynı tohumla iki koşu bayt-eşit" sınaması da geçti.
- **Beklenen değeri değişen tek sınama** (35'ten): "MA2 B: eksik veri varsa α birincil (kapı 300, bo_eksik 100), yoksa κ" → "md. 133: iki okuyucuda eksik veri ölçüyü değiştirmez".
  `cevap` (kapı, 300 asimetrik eksik) ve `eksik` alanının `ikincil_bo_eksik` kolu (100) için beklenen ölçü α → κ (iki alan da seyrek değil: 4 kategori, düzgün). Gerekçe: md. 133. Eksik birim sayıları aynı; `yaninda` alanı ayrıca sınanır.
- Öteki 34 sınama aynı beklenen değerlerle geçti. Ana veriye iki alan **listenin sonuna** eklendi (`tetik_s8`, `eksik_s8`), bu yüzden mevcut alanların sırası ve tohum akışları değişmedi.
- Yeni 8 sınama:
  1. md. 133, Örnek B (seyrek, 1600 birim, 10 / 1580 / 5 / 5): tek asimetrik eksik birim (A kapı kapalı, B "yok") birincil özeti değiştirmez: PABAK 0,9875, `guvenilir`; α 0,663617 yanında (birincil olsaydı `guvenilmez`); n(α) = n(κ) = 1600.
  2. md. 133, Örnek A (yaygın, 15 / 15 / 3 / 3 + 4 eksik): κ 0,666667 `guvenilmez` birincil; α 0,671296 yanında ve eksiksiz veriyle aynı; n = 36.
  3. md. 134 S8 (işlev düzeyi): değer kümesinde üç eksik kod yazılı, hiçbiri gözlenmemiş → üç kolda k = 2, PABAK 0,666667, ppos / pneg hesaplanır (v0.1.1: k = 4 / 5, 0,778 / 0,792; denetim B-6).
  4. md. 133 son cümle: üç okuyuculu nominal ve iki okuyuculu sıralı alanda α birincil.
  5. Ana koşu: bütün nominal alanlarda (10 alan × 3 kol) n(α) = n(κ) (B-2).
  6. Ana koşu S8: `tetik_s8` üç kolda k = 2, PABAK ve bant `tetik_gecerli` ile aynı; `eksik_s8` gözlenen eksik kodları sayar (k 6 / 7 / 5 = değer kümesinde eksik kod yazılı olmayan `eksik` alanıyla aynı). Ayıran kol `ikincil_bo_eksik`: v0.1.1'de gözlenmemiş `belirsiz_metin` k'yı 6 yapardı.
  7. B-10: belgedeki akışlarla (alan `[t, sıra]`, kol `[t, sıra, 1]`, uç `[t, 900 + 0, 0]` + koşullu H1 çocuk akışı) GA'lar betik dışından birebir yeniden üretilir.
  8. B-10: 900 alanlık liste → rc 1.

## Yapılmayanlar / açık (yöneticiye)
- **md. 128 (Q-45–Q-47) şema metnine işlenmemiş** (okurken fark edildi). Bağlayıcı listede (125–128) var, ama §4'te seyrek tanımı / PABAK birincil (128a), `sinirli` bandı (128b) ve
  md. 128c'nin istediği "ayet içi Macar eşlemesi" → "sûre içi, pencereli" düzeltmesi yok (§4 "Uç" maddesi hâlâ "ayet içi Macar eşlemesi" diyor). Bu işin listesinde yoktu; dokunulmadı.
  md. 133 metni 128a'ya atıf yapıyor. Ayrı bir Seviye 1 belge düzeltmesi önerilir (diff ile).
- §12-8 ve §12-9 açık noktalardır, karar değildir. §12-9'daki denetim ölçütü matematikçi önerisidir.
- B-5 (`rapor_q48_q49_kart.md`; hangi alanlar kod kitabında `olcu` taşır) kod kitabı kartının işi; dokunulmadı.
- `okuma2_girdi.py` yazılmadı; Z-3 sentetik vakası onun §8 denetim ölçütü olarak yazıldı.
- `uyum.py` v0.2 denetlenmedi; dondurma Seviye 3.
