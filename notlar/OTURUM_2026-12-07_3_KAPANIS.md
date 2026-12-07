# Oturum kapanışı — 2026-12-07 (3): K-3 / H1-k2 tek koşu ve sonucu; Aile 3 Aşama 0, dönüşüm tablosu donduruldu

Önceki kapanışlar: `notlar/OTURUM_2026-12-07_2_KAPANIS.md` (kriptolog; K-3 dondurma) ve `notlar/OTURUM_2026-12-07_KAPANIS.md` (U08).
Kararlar `notlar/KARARLAR_okuma_sonu.md` **md. 75–80**. Sıradaki madde numarası: **81**. Önceki iki oturumda kayıtlı temsilci onayı yoktu; bu oturumda da temsilci onayı verilmedi.
Bütün commit'ler doğrudan `main`'e itildi; her yazımdan önce `git pull --rebase`.

## Yapılan
1. **K-3 / H1-k2 tek gerçek koşu (md. 75; kullanıcı: "(a) Koş").** Koşudan önce `tablolar/k3_parmak.json` SHA256 = md. 73a (db4e410a…999a); 15 yol yeniden
   hashlendi, uyuşmaz 0; ortam python 3.13.18 · numpy 2.5.3 · scipy 1.18.1 · PYTHONHASHSEED 0. Komut ONKAYIT §13.5; 15:30:43–15:41:43, 659 sn, çıkış 0.
   Ham çıktılar denetimden önce, yorumsuz itildi (c0ab522): `ciktilar/k3/k3_sonuc.json` = `k3_ara.json` (8b06768b…), `k3_kosu_ekran.log`.
2. **Koşu sonrası denetim** `notlar/denetim_okuma_sonu/rapor_K3_kosu.md` — **GEÇER** (42 hücre bağımsız yeniden hesaplandı, uyuşmaz 0; C1 md. 73a'da
   `aktor_tablosu` öneki yazım hatası b8755d99 → 8b755d99; C2 betik cümle biçimi).
3. **Sonuç kaydı (md. 76; kullanıcı: "(a) Tam kayıt").** Hitap × kol 0, K_eff 59, eşik 1/60:
   ölçü 1 (c²) r 6, p 7/60 · ölçü 2 (birlikte-geçiş) r 8, p 9/60 · ölçü 3 (sûre içi aralık) r 19, p 20/60 — üçü de **desteklenmedi**
   ("Hitap, [ölçü]'de eşleşik rastgele lemmalardan ayırt edilemedi"; Kur'an içi, md. 53d; körlük kısmen bozuk). Lafız ve Rab yalnız betimleme; kırılgan yok.
   ONKAYIT §16.2 dolduruldu (yalnız §16.2 değişti, diff ile); aday 1043 "TEST EDİLDİ — DESTEKLENMEDİ"; md. 73a'ya yazım notu.
4. **Aile 3 Aşama 0** (kriptolog; `notlar/AILE3_ASAMA0_rapor.md`): dönüşüm tablosu taslağı (`betikler/aile3_taban.py`; ar_saf 70 tip, tablo dışı 0, rasm-2 28 tip;
   77.430 / 77.429 farkının tek yeri 37:130 إِلْ يَاسِينَ) ve **T14 güç analizi yalnız sentetik** (`betikler/aile3_t14_guc.py` → `ciktilar/aile3/t14_guc.json`;
   iki yapay dil × 4 gömme şeması × 6 oran × 5 istatistik; kâhin ve öz-vekil null'ları). Kur'an üzerinde hiçbir test istatistiği hesaplanmadı.
   Denetim `rapor_aile3_asama0.md` **GEÇER** (C1, C2, C4, C5 işlendi; tam boy yeniden üretim birebir).
5. **Kararlar:** md. 77 (tablo: önce metin_tarihçi) · md. 77a (iskelet konumlu, 18 sınıf) · md. 78 (Aşama 1 yalnız T3 test; T4 betimleme, test olarak Aşama 3'e —
   md. 71c'deki §2.8 programından usul değişikliği; gerekçenin sonradan konmuş 0,80 eşiğine dayandığı kayıtlı).
6. **Metin tarihçisi denetimi** `notlar/AILE3_metin_tarihci_denetimi.md`: dört açık noktada (ـٔ kürsüsü, ortada ى, 37:130, ۦ / ۥ / ٰ) taslak eşlemeleri Hafs / Medine
   rasmıyla uyumlu; yalnız gerekçeler değişti → **taslak 2**; rasm-2 ve konumlu iskelet akışları taslak 1 ile bayt bayt aynı (kriptolog + yönetici bağımsız).
7. **DONDURMA (md. 79; kullanıcı: "(a) Taslak 2 donsun").** `tablolar/aile3_donusum.json` (= taslak, cmp); parmak `tablolar/aile3_parmak.json`
   SHA256 61097225c38df9f697e86e6cb58189a6b22ce133dfa1735d2e2be3ac36374ac2 (4 yol + iki akış SHA'sı).
8. **md. 80 (kullanıcı: "(a) Karşılaştır"):** `ar_saf` – KFGQPC Hafs karşılaştırması onaylandı, ama **yapılamadı**: fonts.qurancomplex.gov.sa ve tanzil.net
   çalışma alanından erişilemiyor (proxy 403); doğrulanmamış GitHub kopyaları kullanılmadı. Kullanıcı oturumu kapattı.

## Dersler
- Koşu öncesi parmak denetimi ve ham çıktının denetimden önce yorumsuz itilmesi işe yaradı; denetçi çıktıyı kendi hesabıyla birebir doğrulayabildi.
- KARARLAR'a elle kopyalanan SHA önekleri hata yapabilir (md. 73a C1): önekler betikle üretilip yazılmalı (md. 79a böyle yapıldı).
- Sentetik güç analizinde gerçekten kurulabilecek null (öz-vekil) ile kâhin null'u ayrı raporlanmalı: T4h kâhinde güçlü, öz-vekilde geçersiz çıktı.
- Güç eşiği (0,80) sonuç görüldükten sonra kondu; Aşama 1 ön-kaydında önceden yeniden tanımlanmalı (denetim N5).
- Dış kaynak gerektiren kararlarda ağ erişimi önceden sınanmalı; erişilemezse kullanıcıdan dosya istenir.

## Körlük kaydı
- Aile 3: Kur'an üzerinde yalnız karakter tipi envanteri, NFC / eşitlik denetimleri, 37:130 konumu, iki boy sabiti (77.430 token, 322.581 harf; sentetik dillerin
  ortalama sözcük boyu 4,17'ye ayarlandı) ve akışların yalnız SHA'sı. Metin tarihçisi dört yapısal sayı gördü (ـٔ geçen kelime 493, ortada ى 559, ۦ 39, ۥ 29) —
  Aşama 1 ön-kaydının körlük bölümüne girer. Hiçbir sıklık, entropi, IC, n-gram, p hesaplanmadı.

## Bekleyen (sırayla)
1. **md. 80 / K-MT-2:** kullanıcı iki dosyayı yüklerse karşılaştırma — KFGQPC resmî UthmanicHafs metin paketi (sürüm ≥ 2.0) ve tanzil.net sürümlü Uthmani metni.
   Ayet ayet yalnız rasm-2 dizgi eşitliği (donmuş `aile3_taban.py` ile), farklı ayetler konum + iki biçim; sıklık yok; `veri/` değişmez. Aşama 1 koşusundan önce.
2. **Aile 3 Aşama 1 ön-kaydı** (yalnız T3 test, md. 78): eşik ve güç cümlesi önceden; öz-vekil vekil boyu gözlenen metin boyuna eşit (N2); körlük bölümü yukarıdaki
   kayıtla. Açık ön-kayıt kotası uygun (K-3 kapandı).
3. **Mukattaa tam denetimi (U08)** — tasarım kararı; sonra U08 resmî kapanışı (ONKAYIT_U08 §17, ELENENLER, aday durumları).
4. K-4, K-5 kartları; ELS tek ön-kayıt (Aile 3 içinde, açılmadı).
5. `anahtar_denetim` tabanı eskimiş (BOZUK 74 / taban 70; artış `e4c_yayilim.py` 2, `o11_mecrur_ilgi.py` 1, `p1_girdi.py` 1 — K-3 ve Aile 3 dışı) + YAPILACAKLAR'daki 4 BOZUK borcu.
6. Küçük notlar: K-3 denetimi N1–N8 (çıktı biçimi; NaN'lı JSON; `_meta` parmak SHA'sı taşımıyor) — donmuş betik değişmez, gelecek betiklere ders.
   `nuzul.json` doğrulaması kontrol korpusu aşamasında (md. 71f).

## Yeni oturum için
Önce bu not, sonra KARARLAR md. 75–80, `notlar/AILE3_ASAMA0_rapor.md` (§4 kartlar, §6 taslak 2), `notlar/AILE3_metin_tarihci_denetimi.md`. Oturum kotası: ≤ 1 gerçek koşu.

## Ek (kapanıştan sonra, aynı akşam) — K-MT-2 metin tabanı (md. 80–83)
- Tanzil Uthmani 1.1 (kullanıcı yükledi; 7f30c647…) ile rasm-2 karşılaştırması: `notlar/KMT2_tanzil_karsilastirma.md` (117 ayet: 99 yalnız besmele, 13 ilk ayette eksik harf, 5 başka).
- KFGQPC resmî metni bulunamadı (md. 81, 81a; Windows yazılımı, Nastaleeq paketi, alfont.com yazı tipi kullanılamadı) → md. 82: yalnız Tanzil ile devam.
- Metin tarihçisi (`notlar/KMT2_metin_tarihci_degerlendirme.md`): hata `ar_saf`'ı üreten adımda (ilk ayetlerde besmele ayıklarken 25 harf + işaretler silinmiş); morph doğru.
- md. 83: ilk ayetlerde `ar_saf` = `ar` eksi besmele (kural); 12:39 / 12:41 dişsiz ana + dişli kol; بعدما değişmez.

**Yeni oturumun ilk işi (bekleyenlerde 1. sıraya):** md. 83 uygulaması — `tablolar/metin_duzeltme.json` + salt okur yükleyici (ör. `betikler/metin_taban.py`),
dişli kol tanımı, yeni Aile 3 parmağı (ayrı dosya; md. 79 ham kolu korunur), denetçi denetimi; ardından Aile 3 Aşama 1 ön-kaydı (yalnız T3). Sıradaki KARARLAR maddesi: **84**.

## Ek 2 (gece) — Okuma 2 (md. 84–85) ve sabah görevi
- Pano: https://claude.ai/artifact/19wdvDtdjxdtcYzjuE3qV6 (`sunum/yapilacaklar.html`; slug 013f9f00-cf70-441c-a8c8-05a2fa0905bd).
- Ekip masası Okuma 2 tur 1: 10 kart + `notlar/ekip_masasi/okuma2_tur1/SENTEZ.md`; plan `notlar/OKUMA2_PLAN_taslak.md`.
- md. 84 (yeni sürüm + kör uyum; pilot sonra tüm metin; Kur'an'a dayalı tanımlar; kullanıcı ~60 ayet etiketler), md. 85 (12 açık karar).
- Zamanlanmış görev "Mercek sabah kararları": her gün 07:37 (İstanbul); bekleyen kararları sorar, sonraki adıma geçer, panoyu yeniler.
- Sıradaki: Evre 0 (md. 83 uygulaması, üretici betikler, taban künyesi, i'râb tam taraması, kıraat kaynağı). Sıradaki KARARLAR maddesi: **86**.
