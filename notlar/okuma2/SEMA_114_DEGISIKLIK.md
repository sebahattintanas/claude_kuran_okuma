# Şema taslağı 1.1.3 → 1.1.4 — değişiklik eşlemesi (matematikçi; Mercek Oturum 25 gece, 2026-12-11)

Değişen dosyalar: `notlar/ONKAYIT_okuma2_sema_taslak.md` (1.1.3 68a25d8a… → 1.1.4), `notlar/okuma2/GOLGE_KARSILASTIRMA_TASLAK.md` (sürüm 2 cb7cc2c1… → 2.1),
`notlar/KUYRUK_okuma2.md` (cdce2b2e… → yeni). Yeni SHA'lar commit mesajında / yönetici kaydında. Kur'an üzerinde ölçüm yok; okunan tek veri 9:36'nın Arapça metni ve meali (kart örneği).
Kaynaklar: `notlar/denetim_okuma_sonu/rapor_golge_kart.md` "Ek — md. 131 işleniş teyidi" (KALIR); KARARLAR md. 132 "Gereği"; `rapor_q27_kart.md` §1 B-5, B-10, §2 "Kart dışında eskiyen satırlar".

## İş 1 — md. 131 işleniş teyidi
| Bulgu | Nerede (şema 1.1.4) | Nerede (golge taslak 2.1 / kuyruk) |
|---|---|---|
| K-1 paket denetimi cümlesi pilot öncesi betiğe | §8 `okuma2_girdi.py` denetim sütununun sonu; `golge_karsilastirma.py` satırından silindi; §6 madde "Körlük" cümlesi `okuma2_girdi.py`'ye bağlandı | §6-1 (cümle aynen); §8 tablo satırları altında `okuma2_girdi.py` satırı (aynı dizge). Python: dizge şemada 1, taslakta 2 kez (§6-1 + §8) |
| K-2a G-2b etiketi | §6 madde başlığı ("bu seçim G-1…G-10 ve ikincil kolu kapsar, G-2b'yi kapsamaz"); §6 "Ek betimsel satır — öneri; kullanıcı onayı bekliyor (Q-57)"; §8 `golge_karsilastirma.py` "(+ G-2b: …)"; §11-4 notu; §12-7 | durum satırı; §2 okuyucu kayıtları; §3.2 not; §4 G-2b satırı; §7-7; §8 madde kopyası + satır; §10-5 |
| K-2b tam silme listesi | — | kuyruk Q-57 "(b) seçilirse silinecek yerler"; taslak §10-5 özet |
| K-2c Q numarası | — | kuyruk: sondaki G-2b notu kaldırıldı, yerine **Q-57** (Seviye 3; şema dondurma kartıyla birlikte, ayrı ve örnekli; 9:36 Arapça NFC + Okuma 1 meali; (a) / (b) + bedeller; "Sade:"; "Yönetici: yönetici belirleyecek · matematikçi görüşü: (a)") |
| H-1 bağlayıcı maddeler | durum satırı: md. 83–89, 92–105, 125–128, 130–132 (106–124, 129 kripto hattı); satır 4 "md. 92–105, 125, 131, 132" | — |
| H-3 `tetik_gecerli` kardinalitesi + `belirsiz` | yeni §12-7; §6 madde G-2b paragrafı §12-7'ye bağlı | §4 G-2b satırı |
| H-4 tetikleyici tür alanı | §8 "kalıp / uç / 🜂 tetikleyicileri" denetim sütunu | — |
| G-2b sentetik ölçütü | §8 `golge_karsilastirma.py` denetimi: "G-2b kalırsa (Q-57) `anlam dışı` (bütün tetikler), karışık, `belirsiz` sentetik ayetler" | §8 aynı satır (hücreler şemayla eşit) |
| Matematikçi düzeltmesi (okurken fark edildi) | — | §3.2 "9:36'yı erişilemez yapan يَوْم'dur; sık … anlam dışı okunan" cümlesi kalktı: ayette üç tetik var (يَوْم, سَماء, أَرْض), sıklık ölçülmedi; G-2b ayeti yalnız üç tetik de `anlam dışı` ise sayar |
| Taslak sürümü | §6 madde "sürüm 2" → "sürüm 2.1" (iki dosyada aynı) | başlık, durum satırı, sürüm notu, §8 başlığı (1.1.4), §10 başlığı |

**Bayt eşitliği:** şema §6 madde bloğu ile taslak §8 madde bloğu (`- **Gölge karşılaştırması** (` … `pilotta nasıl davrandığını betimler.\n`, 45 satır, 7623 bayt) Python ile karşılaştırıldı: EŞİT. Üç dosya NFC.

## İş 2 — md. 132 (Q-27, kullanıcı: "(a1) Karşıtlık + gök/yer")
Satır numaraları ("eski sat. N") md. 132 "Gereği" ve `rapor_q27_kart.md` §2'deki gibi **şema 1.1.2'ye göredir** (74bf1831); 1.1.3 değil. (1.1.5'te eklendi, denetim `rapor_sema_114.md` Z-2.)

| Gereklilik | Nerede (şema 1.1.4) |
|---|---|
| Durum satırı / satır 4 "Q-27 açık" | sat. 3–4: Q-27 kapandı (md. 132); açık kuyruk maddeleri örnekle |
| §4 "Q-27 bekliyor" (eski sat. 145) | §4 ön-dolgulu alanlar: `uc_k1`, `k_tetik` açık (taban κ + onay / el-ek); `kalip`, `vakif` gizli (okuma sonrası eşleme, bağımsız rastlaşma; md. 97b kalıp tabakası §12-5); seçilmeyenler |
| §5 K-1 (eski 162) | 8 dosya (7 + `ondolgu.jsonl`, md. 132) |
| §5 tablo `ondolgu.jsonl` (eski 174) | "(Q-27 (a1), md. 132)"; `katman` ∈ {`uc_k1`, `k_tetik`}; yasaklara `kalip` / `vakif` / `ifade` / anlatı katmanı ve gölge 51 / fark 30 satırı |
| §5 satır şeması (eski 181) | başlık karara bağlandı; uzlaştırma md. 132'de yazılı (`aday_yanit[]`, `yerine_aday_id`) |
| §5 Q-27 varyantları | seçilen (a1) metni: paket 8 dosya, `katman`, `gizli/ondolgu_gizli.jsonl` (kalıp / vakıf / anlatı), gölge hiçbir yerde, `aday_yanit[]` / `yerine_aday_id`, taban κ + onay / el-ek, md. 97b okuma sonrası eşleme (§12-5), md. 85e ikinci daraltması; `vakif` okuyucu alanı tanımsız (B-5 (ii), açık nokta); seçilmeyenler |
| §5 çatışma maddesi (eski 191–192) | `k_tetik` adayı yalnız 26 lemmadan (`tetikler: true`, 9bc96018…; md. 130); gölge 51 hiçbir dosyada; zincir tamamlandı |
| §5 ön-dolgu görünürlüğü (eski 233) | md. 132 seçimi + md. 85e ikinci daraltması cümlesi |
| `ifade` adayı (B-10) | §3 kavram; §5 varyant maddesi; §8 `okuma2_girdi.py` üretir sütunu; §11-4; §12-5 — hepsi "gizli (yönetici önerisi; şema dondurma kartında teyit)" |
| `okuma2_girdi.py` denetimi | §8: her `k_tetik` adayının `LEM`'i (NFC) 26'dan; gölge 51'e ait aday yok (paket ve `gizli/`); sentetik: gölge lemmalı tetiksiz ayet aday üretmez; `katman` dışı satır 0; K-1 cümlesi |
| §11-4 | "Kapandı (md. 132)" notu |
| §12-5 | 1.1.4 notu: bağ kartta vardı, (a1) seçildi |
| Eski sat. 397 (1.1.2'de §11 madde 4: "Q-27 kararı … sorulur") | **değişti:** §11-4'e "Kapandı (md. 132 …)" notu ve dondurma kartı teyitleri (`ifade`, G-2b) eklendi; md. 132'nin istediği iş bu. [1.1.5 düzeltmesi, denetim Z-2: bu satır önceden §9 satırıyla birleşikti ve yanlışlıkla "değiştirilmedi" diyordu.] |
| 1.1 satırı madde 3 (§9) ve 0.4 / 1.0 satırlarındaki Q-27 ifadeleri | **değiştirilmedi:** değişiklik geçmişi tarihî kayıttır; 1.1.4 satırı bunu açıkça yazar |
| Kuyruk sat. ~10 (UYARI), ~27 (zincir) | UYARI güncellendi (koşul sağlandı, md. 132); sabah sırası satırı "koşula bağlı (tamamlandı) · KARAR: md. 132", zincir md. 96b → 126–127 → 130 → 132 |

## Yapılmayanlar / açık
- `rapor_golge_kart.md` H-2 (taslak §5 "10/10" cümlesi kaba) bu işin listesinde yoktu; dokunulmadı.
- `vakif` adayının okuyucu alanı (B-5 (ii)) ve `kodkitabi.md`'de 26 lemmalık listenin yer alıp almadığı (`rapor_q27_kart.md` §2) dondurmadan önce kapanmalı. [1.1.5 düzeltmesi, denetim `rapor_sema_114.md` Z-1: 1.1.4'te burada "şemada açık" yazıyordu; bu doğru değildi — `vakif` alanı yalnız §5'te yan cümleydi, `kodkitabi.md` listesi şemada hiç yoktu. 1.1.5'te §12-8 ve §12-9 olarak eklendi.]
- `ifade` gizli önerisi ve G-2b (Q-57) şema dondurma kartında kullanıcıya gider.
