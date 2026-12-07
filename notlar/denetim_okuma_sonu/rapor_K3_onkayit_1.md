# Denetim (kısa teyit) — `notlar/ONKAYIT_K3_H1k2.md` SÜRÜM 1

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-07 · **Depo:** `d6193ae` (git pull: güncel) · Önceki rapor: `rapor_K3_onkayit_0.md` (KOŞULLU GEÇER, K1–K6, C1–C16)
**Okunanlar:** ONKAYIT_K3_H1k2.md sürüm 1 (473 satır, tamamı); `git diff 71ff93a d6193ae` (k3_havuz.py, havuz json); `k3_havuz_kural.py`; `k3_olcum.py` (tamamı);
`kesif/matematikci/k3_ortusme.py` + json; `yapay_kalibrasyon.json`; KARARLAR md. 66u, 67d.
**Körlük / yasaklar:** K-3 ölçüsü ve H1 istatistiği gerçek veride hesaplanmadı; `kok_profil.json` açılmadı; `--kos` çalıştırılmadı. Koşulanlar yalnız /tmp kopyalarında:
`k3_havuz.py` (PYTHONHASHSEED 0 ve 7), `k3_olcum.py --yapay` (12 derlem, ~15 dk), kovaryat düzeyinde örtüşme sayımı.

## HÜKÜM: GEÇER

K1–K6 kapandı (aşağıda kanıt satırlarıyla). Kullanıcıya gitmeden önce **iki soru metni düzeltmesi** önerilir (C1, C2); bunlar metin
düzeltmesidir, yeni denetim gerekmez (yönetici diff ile teyit eder). C3–C6 betik denetimi aşamasına (§13.3) kalır.

## A. Sürüm 0 maddelerinin durumu

| # | Durum | Kanıt |
|---|---|---|
| K1 | KAPANDI | §2 satır 56–58: r = 1 için K ≥ 40m − 1 (m 3 → 119, m 2 → 79); AÇIK-11 (c) "yine yalnız r = 0". Aritmetik doğru: 2/(K+1) ≤ 0,05/m ⇔ K ≥ 40m − 1. |
| K2 | KAPANDI | §12 satır 314–329: eşli tasarım (aynı merkezler, `m['K_dpsiz']` olanlar; k3_olcum 361). **Kopyada yeniden üretildi:** json `sure_sn` ve geçici dizin adı dışında birebir. Üst uç eşikte DP'li 3/274 = 0,011, DP'siz 0,062, ayrışan 0/14, McNemar 0,0001; derlem-küme bootstrap GA [−0,067; −0,036]. AÇIK-3 eğilimi (a); (b) "md. 71i/71l'den SAPMA, Seviye 3" (satır 387, 392). |
| K3 | KAPANDI | §10.2 satır 250–265: tablo 24/25 · 22/23 · 26/61 (ham), 24/25 · 20/22 · 27/63 (tekil) — benim sürüm 0 sayımımla aynı; ناس'ın üç havuzda olduğu yazılı; hitap × ölçü 1 "körlük kısmen bozuk"; AÇIK-3'te körlük notu (satır 389–390). |
| K4 | KAPANDI | §4.5 kararı geri alındı (satır 106–110) → AÇIK-6. Bağımsız sayım: ham 8 lemma, K_c 53, tavan−örtüşen 54; tekil 9 (+ أَيّ 144/144/184 → v_b 41), K_c 54, 55; (d) K 61 / 62. Hepsi `k3_ortusme.json` ve metinle tutuyor. |
| K5 | KAPANDI | AÇIK-4a (satır 395–401); §5.2 satır 130. |
| K6 | KAPANDI | `kos_kip` (151–159) ve `parmak_denetle` / `ortam_kontrol` (127–149) baştan sona `sys.exit`; sıra: onay → `k3_sonuc.json` / `k3_ara.json` yokluğu → parmak dosyası + `ZORUNLU_PARMAK` (11 yol; k3_olcum.py ve k3_havuz_kural.py dahil) + her SHA → PYTHONHASHSEED=0 + numpy / python / scipy → `gercek_veri()` koşulsuz `NotImplementedError` (162). Argüman denetimi de `sys.exit` (35–36). `--yapay` parmak sınaması kopyada da 7 vakada beklenenle uyumlu (doğru geçti; SHA bozuk, zorunlu eksik, boş liste, dosya yok, numpy farklı, parmak dosyası yok → durdu). |
| C1–C14 | KAPANDI | §16.1 listesi tek tek karşılaştırıldı. C7: derlem başına uygun 387–449 (toplam 4975), kurulamayan 252 (17–33), kalibrasyon 4723 — json ile tutuyor. C9: ddof gerekçesi md. 67d ile tutuyor; 1/(2P) = %0,025 doğru. C10: tek modül `k3_havuz_kural.adim_havuz`, başarısızlıkta None → `k3_havuz.py` `sys.exit` (diff satır 151–153). |
| C15 | YÖNETİCİDE | anahtar_denetim yeniden: BOZUK 74 (değişmedi), taranan 82.608 → 82.615 (yeni K-3 dosyaları); K-3 kaynaklı bozuk yok. Taban eskiliği YAPILACAKLAR işi. |

**Havuz listeleri sürüm 0 ile aynı:** `git show 71ff93a:tablolar/k3_havuz_taslak.json` ↔ d6193ae: iki evren × üç merkez için `havuz`, `alternatif_dpsiz.havuz`,
`evren_betimleme`, `aktorler_betimleme`, `birlesik_havuz`, `bilgi`, `alternatif_dp_kademeli` birebir. Diff yalnız `betik_sha`, `girdi_sha` (+ k3_havuz_kural.py) ve yeni
`v_2kat_payi` alanı. Yeni json yeniden üretilebilir: kopyada sha256 **b043f518…** (PYTHONHASHSEED 0 ve 7; farklı cwd).
**Otomatik:** turkce_denetim 0.

## B. Yeni küçük maddeler

**C1 — AÇIK-6 (b) seçeneğinde eşleşme kovaryatı belirsiz (satır 413–415; kullanıcıya gidecek metin).** (b) "üyelik değişmez" diyor, yani havuz özgün v / DP ile
kuruluyor, ölçüm ise hitap konumları düşülmüş göstergeyle yapılıyor. Tekilde أَيّ v 184 ile banda (66–2008) girip v 41 ile ölçülüyor, yani bandın altında kalıyor. (d)'de أَيّ havuz
dışı olduğu için sorun yalnız saf (b)'de. **Düzeltme:** (b)'ye tek cümle eklenmeli: "üyelik özgün kovaryatlarla; düşülmüş göstergenin v'si bandın dışına çıkabilir (tekilde
أَيّ 41 < 66); bu yüzden (b) tek başına tekil evrende önerilmez". Eğilim (d) zaten bunu çözüyor.

**C2 — T13 (md. 28g ikinci cümlesi K-3'te uygulanmaz) toplu onayda (satır 458).** Bu, bir usul kuralının yeni bir aileye taşınmasıdır. CLAUDE.md'ye göre usul değişikliği Seviye 3'tür
ve seviyeden emin olunamayan iş bir üst seviyeye çıkar. U08'de aynı madde toplu onayla geçmişti (md. 66u C2), ama orada kapsam "U08'de" diye sınırlıydı. **Öneri:** T13
toplu onay listesinden çıkıp ayrı bir AÇIK olarak sorulmalı ((a) uygulanmaz · (b) uygulanır: ana kolda geçemeyip bir duyarlılık kolunda geçen sonuç "kırılgan").
Ya da toplu onayda **ayrı satırda** ve "usul kuralı, U08 dışına ilk kez taşınıyor" notuyla gösterilmeli.

**C3 — §5.1 gerekçesi ("c² rastgele seyreltmede değişmez") eşli sonuçla gerilimde.** DP'siz (yalnız v bandı) havuzda üst uçta T1'in liberal çıkması (eşikte 0,062), bu sentetik modelde
T1'in sıklıkla ilişkili kaldığını gösteriyor. Nominal düzeyi DP eşleşmesi sağlıyor. AÇIK-3 (a) gerekçesi bu yüzden "c² + DP eşleşmesi birlikte" olmalı. §5.1 satır 122 ve 125–126'ya
bir cümle eklenmeli. Mekanizma açıklanmadı (§12 okuma 1 "kestirim" diyor; doğru etiket).

**C4 — Kalan `assert`'ler (`bas_ns` 55, `olcu1` 64).** Bunlar veri sağlık denetimidir; `-O` altında atlanır. `bas_ns` sırasızlığı sessizce yanlış V üretir. Betik denetiminden önce bunlar
`raise ValueError`'a çevrilmeli.

**C5 — `parmak_sinama` `kos_kip`'in iki dalını sınamıyor.** Sınanmayanlar: onay değişkeninin yokluğu ve `k3_sonuc.json` / `k3_ara.json`'un var olması. Ayrıca python / scipy farkı ve
PYTHONHASHSEED ≠ 0 için de vaka yok. Bu dallar kodda doğru; betik denetiminde sahte DEPO ile sınanmalı.

**C6 — `k3_ortusme.py` `k3_havuz.py`'yi runpy ile koşuyor.** Bu, depodaki `tablolar/k3_havuz_taslak.json`'u yeniden yazar (içerik aynı; docstring'de yazılı). Dondurmadan sonra
çalıştırılırsa yalnız taslak adını yazdığı için donmuş `k3_havuz.json`'a dokunmaz, ama kesif betiğinin tablolar/'a yazması istenmeyen bir yan etkidir. Öneri: ileride runpy yerine
`k3_havuz.py`'de `--yazma` bayrağı.

## C. Kullanıcıya soru listesinde değişmesi gerekenler
1. AÇIK-6 (b) metnine C1 cümlesi.
2. T13'ün toplu onaydan ayrılması ya da ayrı satırda gösterilmesi (C2).
3. AÇIK-3 sorusunda gerekçe "c² + DP eşleşmesi" olarak yazılmalı (C3); eğilim (a) değişmez.
