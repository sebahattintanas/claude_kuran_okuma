# Denetim (kısa teyit) — `notlar/ONKAYIT_K3_H1k2.md` SÜRÜM 3 (md. 72s)

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-07 · **Depo:** `0ccda48` (git pull: güncel) · Ölçüt: KARARLAR md. 71l, 71m, 72b, 72g, 72m, 72s; CLAUDE.md onay seviyeleri.
**Yöntem:** Bağımsız sayım betiği `/tmp/den/s2/s3.py`. Depo modüllerini içe aktarmaz; O / M1 / M2, sınıf, esmâ, DP, v, adım bandı ve aralık sayımı md. metninden yeniden yazıldı.
**Yasaklar:** Gerçek kip yok, K-3 ölçü değeri yok. `h1_kontrol.json`'dan yalnız `ana.lemmalar` anahtarları okundu (ad kesişimi için), değerler okunmadı. Depoya yazılmadı.

## HÜKÜM: GEÇER

Sayılar bağımsız tuttu. md. 72s metne doğru işlenmiş. T16–T19 toplu onaya gidebilir. Dondurmadan önce kalan iş listesine iki madde eklenmeli (5. bölüm).

## 1. Sayılar — HEPSİ TUTTU

| Yazar | Bağımsız |
|---|---|
| Ana hitap 535 kelime / 373 ayet (tekil 372) | 535 / 373 / 372; json `kelimeler` ile küme olarak eşit |
| Hitap–Rab ortak 2 | 2 |
| Kol 7: 632 / 459 | 632 / 459; json `kol7_kelimeler` ile eşit |
| Hitap havuzu K 59 / tavan altı 59; k 14, ×6,7, v bandı 56–2493 | k 14, ×6,684, 56–2493, K 59 = tavan altı 59; en büyük v oranı 3,54; json listesiyle birebir; `_meta.durum` tamam |
| Sürüm 1'den giren / çıkan | giren رَزَقَ, عَمِلَ, قالَ; çıkan أَكَلَ, اتَّقَى, خالِد, سَمِعَ, وَجْه (+3 / −5) |
| Lafız 25 / 25, Rab 23 / 22 (ham / tekil) | 25 / 25, 23 / 22 |
| Kalite: \|ΔDP\| 0,054 / 0,051; v-2kat 23/59 = 0,39 | 0,054 / 0,051; 23/59 |
| NaN ön-denetimi: hitap havuzu en az 29 (kol 0, 1), kol 2 en az 6; merkez 312, kol 7 392; lafız + Rab en az 78 / 16 | kol 0: 29 · 312 · 392 · 78; kol 1: 29 · 311 · 391 · 78; kol 2: **6** · 157 · 215 · 16 |
| §10.2 hitap ad kesişimi 26/59 | 26/59 |
| §4.5 örtüşme 8 lemma (قَوْم 49, ناس 21, …) | aynı (ناس 20 → 21: M1'in 4:133 ٱلنَّاسُ'ü) |
| Kol 7'de ana havuz medyan v oranı ≈ 0,33 | 0,333 |

`parmak_sinama.json`: 15 vaka, beklenenle uyumlu, `betik_sha` güncel `k3_olcum.py` (d49dabb5…) ile aynı.

## 2. md. 72s'nin işlenmesi

- §4.3 başlığı ve tanımı md. 72s'ye göre yazılmış. M2 yalnız kol 7'de; 12:46 يُوسُفُ el kalıntısı notunda (metinde ve `k3_hitap.py` meta alanında).
- `ZORUNLU_PARMAK` listesine `k3_hitap.py` ve `k3_hitap_kelimeleri.json` eklenmiş.
- "632 / 459 / 99 / md. 72b" geçen bütün satırlar tarandı. Hepsi ya kol 7'ye, ya sürüm geçmişine (§16.1), ya da md. 72b'den kalan ve hâlâ geçerli M2 alt kurallarına (T17) atıf yapıyor. **Çelişen cümle yok.**

Küçük metin düzeltmeleri (C1–C3) — kullanıcıya gitmez:
- **C1:** §9.6'da kol 6'nın düştüğü iki kez yazılmış (satır 266–269). Biri silinsin.
- **C2:** §10.2'de "~%43" yazıyor; sürüm 3 kesişimi 26/59 = %44. Oran güncellensin.
- **C3:** §10.5'te sürüm 3 kaydı yok. Sürüm 3'te ekrana yeni kovaryat sayıları düştü: aralık sayıları, giren / çıkan lemma adları, örtüşme tablosu. "Sürüm 3: yalnız kovaryat / konum sayımı" satırı eklensin.

## 3. T18 ve T19 — ölçüm değerine bakmadan mı kuruldu? Körlük sızıntısı var mı?

- **T18 (kol 7 ana havuzu kullanır):** Gerekçe iki tanesi ve ikisi de yapısal. (i) md. 27(14c) tek etken kuralı. (ii) md. 72b tanımıyla havuz kurulamıyor (kovaryat, 46 < 59). Hiçbir T değeri gerekmiyor.
  Kol 7 betimleme olduğu için test hükmüne de etkisi yok. **Sızıntı yok.**
- **T19 (NaN ön-denetimi):** Kullanılan sayı Σ_s max(0, c_s − 1); bu, göstergenin sûre başına ayet sayısından türeyen bir **konum sayımı**.
  Ölçü 3'ün değeri (log-aralık ortalaması, null'a göre fark) hesaplanmıyor. Sûre başına sayılar DP'nin (eşleştirmede zaten kullanılan kovaryat) girdisinin bir yüzü; T3'ün yönü hakkında yeni bilgi taşımıyor. Bunu kodda da doğruladım:
  `sure_ici_aralik_sayisi` yalnız sayım döndürüyor. **Sızıntı yok.**
- **Not:** md. 72s'nin seçimi K'ya (kovaryata) bakılarak yapıldı, ölçüme değil. Bu bir çatallanmadır ama sonuçtan bağımsızdır; §6.1 ve KARARLAR'da kayıtlı. Yeterli.

## 4. T16–T19'un seviyesi

| T | Ne | Seviye | Gerekçe |
|---|---|---|---|
| T16 | M1'de münâdâ kelimesi de sayılır | 2 (toplu) | Okuyucu kuralının أَيّ sonrası kuralıyla aynı; denetim 2'de 10/10 işlevce doğrulandı |
| T17 | M2 i'râb dışlaması sabit liste; yâ'lı mekanik | 2 (toplu) | md. 72b'nin adını verdiği kelimeler aynen; artık yalnız kol 7 (betimleme) |
| T18 | Kol 7 ana havuzu kullanır | 2 (toplu) | Betimleme kolunun kurulumu; md. 27(14c) uygulaması |
| T19 | NaN ön-denetimi; tutmazsa havuz betiği durur | 2 (toplu) | Ölçümden önce işleyen bir durma kuralı; md. 72m (c) ilkesiyle aynı yönde (tutmazsa kullanıcıya dönülür). Test, eşik ya da tanım değiştirmiyor |

**Hiçbiri Seviye 3 değil.** Hiçbiri dondurma, koşu, sapma, metin tabanı ya da usul değişikliği içermiyor. Toplu onaya gidebilir.

## 5. Dondurmadan önce kalan işler

Yazarın listesi (§13.1–3): T16–T19 toplu onay → `k3_havuz_taslak.json` → `tablolar/k3_havuz.json` → gerçek veri yükleyici + karıştırılmış gerçek iskelet denemesi → betik denetimi → dondurma.
Bu liste doğru ama **eksik**. Eklenecekler:
1. **Yapay kalibrasyon son betikle yeniden koşulmalı.** `yapay_kalibrasyon.json` `betik_sha` 225f4bcf… = sürüm 1 betiği; güncel `k3_olcum.py` d49dabb5…. Metinde "sürüm 1 koşusu" diye yazılı.
   Ölçü kodunun değişmediği beklenir, ama dondurulacak betiğin çıktısı olarak kayda girmeli. Ya yeniden koşulsun ve birebir eşitlik gösterilsin, ya da ölçü işlevlerinin sürüm 1'den beri değişmediği diff ile kaydedilsin.
2. **T16–T19 onayının KARARLAR'a kullanıcının sözüyle yazılması.** Bu, §13.1'in kayıt adımı; açıkça listelensin.

Ayrıca hatırlatmalar (yeni iş değil):
- Aday 1043 kaydı dondurmada `aday_bulgular.json`'a girecek (§0).
- C15 `anahtar_denetim` taban eskiliği yöneticide.
- Kol 2'de hitap havuzunun en az aralığı 6, eşiğe 1 uzakta. Kol 2 betimleme olduğu için engel değil; gerçek kipteki ön-denetim bunu yineler.
