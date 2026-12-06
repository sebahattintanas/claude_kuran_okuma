# Yeniden denetim — `notlar/ONKAYIT_U08.md` sürüm 4 (+ md. 66v)

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-06 gece · **Depo:** `ab2fb33` (git pull sonrası; çalışma ağacı temiz)
**Okunanlar:** `git diff f4496e0 ab2fb33 -- notlar/ONKAYIT_U08.md` (sürüm 3 → 4 farkının tamamı) ve ilgili bölümler; KARARLAR md. 66s, 66t, 66u, 66v.
Önceki rapor: `notlar/denetim_okuma_sonu/rapor_U08_onkayit.md` (KOŞULLU GEÇER).
**Körlük:** veri açılmadı; sınıf dağılımı, sûre değeri ya da test istatistiği hesaplanmadı.
**Otomatik:** `turkce_denetim.py` → 0 karşılıksız kök.

## HÜKÜM: KOŞULLU GEÇER

Engelleyici bulgu yok. Önceki K1–K6, B8 ve C1–C15'in hepsi kapandı. Kalan üç koşul küçük metin düzeltmeleridir; yeni kullanıcı kararı
gerektirmiyorlar (eğilimler aşağıda). Dondurmadan önce yönetici tarafından yapılmalı:

| # | Koşul | Yer |
|---|---|---|
| Y1 | md. 66v gövdeye işlenmeli: §3 kol 6/7 ve §8 kol 7/8 satırlarına "ana null (çift koruyan) + md. 66h birleştirmesi (md. 66v)". §0 satır 7'deki "Açık: §14" ifadesi "§14 kapandı (md. 66v)" olmalı; §0 "Kararlar" satırı "66a, b, d–v" olmalı. | §0, §3, §8 |
| Y2 | 1042 kol 7/8'in oran paydası yazılmalı: n_s − k + 1 (k = 3 → n_s − 2, k = 5 → n_s − 4). §0.1 madde 6 yalnız k = 4'ü yazıyor. | §0.1(6), §8 |
| Y3 | 509 kol 2'de (bağımsız permütasyon) istatistik ve runs açıkça yazılmalı. Eğilim: kol 2 = ana istatistik (en uzun baskın-dışı koşu), tek etken null. Runs kol 2'de de yalnız gözlenen değerle verilir; ya da kol 2'de runs p'si de verilir (md. 66g'nin "bitişik toplanma bağımsız permütasyon kolunda betimleme" ifadesinin doğal ölçüsü). İkisinden biri yazılmalı. | §0.1(7), §6.1 |

---

## 1. Önceki koşulların ve küçük bulguların kapanışı

| Madde | Durum | Yer / not |
|---|---|---|
| K1 (B1) 1018 kol 2 sabit | **kapandı** | md. 66s ("b"): §1.4, §7 (null + duyarlılık satırı), §10.6 (sapma kaydı), §11 satır 11 notu. Bağımsız permütasyon altında 1018 göstergesi değişkendir (son koşunun sınıfı ve uzunluğu değişir). |
| K2 (B2) NFC sırası | **kapandı** | §1.1: NFC uygulanmaz; U+0653 aynı adımda silinir; 6236 ayette `fs[0]` eşitlik doğrulaması, eşit değilse betik durur. |
| K3 (B3) mid-p referansı | **kapandı** | §1.5'teki formül önerimle aynı; §3, §6.1, §8 buna bağlanmış. |
| K4 (B4) 114 koşu | **kapandı** | md. 66t ("a"): §3 ölçü satırı, §10.8, §11 satır 7 notu. |
| K5 (B5) 509 statüsü | **kapandı** | §1.6 ve §10.7: "509 hiçbir koşulda kırılgan olamaz"; dondurma kartında gösterilecek. |
| K6 (B6) §6.0 eki | **kapandı** | Bkz. bölüm 3. |
| K6 (B7) keşif etiketleri | **kapandı** | 509'da "ARANARAK BULUNDU …" kayıttaki metinle birebir aynı. 7, 114 ve 1018'de "kayıtta etiket yok" yazılı. |
| B8 aday 7 notu | **kapandı** | §2 yorum notu md. 66u'nun ifadesiyle aynı. |
| C1 bootstrap | kapandı | §1.6 |
| C2 md. 28g ikinci cümle | kapandı | §1.6 |
| C3 etki yönü | kapandı | §1.6 |
| C4 Σz / NPC-Fisher / runs | kapandı | §6.1. Yazarın eklerinden doğan küçük açık: Y3. |
| C5 uzunluk eşli | kapandı | §8: en yakın 4 sûre, eşitlikte küçük sûre no. §12'deki YENİ-9 satırına not düşülmüş. |
| C6 1042 kol 6 | kapandı | §8 |
| C7 427/466 tabloları | kapandı | §4 ve §5; kol 4 notu kaldırıldı. |
| C8 1018 kol 6/7 null | kapandı | §7 |
| C9 sûre 24 kaynağı | kapandı | §6.1 (kol 1) |
| C10 tohum tekilliği | kapandı | §1.5 |
| C11 teknik tamamlamalar listesi | kapandı | §0.1 |
| C12 satır 51–61 | kapandı | §0 |
| C13 466 cümlesi | kapandı | §5 |
| C14 §6.1 iki cümle | kapandı | §6.1 |
| C15 değişkenliği olmayan sûre sayısı | kapandı | §1.6, §3, §6.1, §8 |
| S4-1 (md. 66v) | **kısmen** | Karar §14'te yazılı, ama gövdeye (§3, §8) işlenmemiş; §0'da bayat ifadeler var. Bkz. Y1. |

## 2. Sürüm 4'te yeni giren metin

**§0.1 maddeler 1–5:** önceki C11 listesiyle aynı. Madde 5 md. 66t ile karara dönüştü ve doğru işaretlenmiş.

**Madde 6 — 1042 oran paydası n_s − 3:** md. 66n ("m ≥ 4 pencere oranı") ve sürüm 3 §8 ile tutarlı; kararla çelişmiyor.
Kol 1'in maskeli paydası ayrıca S2-3 ile tanımlı. Eksik: k = 3 ve k = 5 kollarının paydası (Y2).

**Madde 7 — runs yalnız gözlenen:** md. 66g ("runs yalnız betimleme, ana null altında sabit") ve md. 66h ile tutarlı. Ana null altında runs'ın
p'si tanım gereği 1 ya da anlamsız olurdu, bu yüzden vermemek doğru. Açık nokta: bağımsız permütasyon kolunda (kol 2) runs değişkendir ve
md. 66g "bitişik toplanma"yı tam bu kola koyar. Kol 2'de ne raporlanacağı yazılmamış (Y3).

**Madde 8 — Σz'de σ_s = 0 sûre dışarıda; Σz ve F p'leri üst kuyruk:** kararla çelişmiyor (md. 66u C4 formülü bana bıraktı; yazar tamamladı).
- Yön doğru: uzun koşu büyük z verir; küçük mid-p büyük F = −2Σ ln(mid-p) verir. İkisi de üst kuyruk.
- mid-p hiçbir zaman 0 olmaz (en küçüğü 0,5 / 420.001), dolayısıyla ln tanımlı.
- Sabit sûre F'ye sabit bir terim (−2 ln 0,5) ekler; p'yi bozmaz.
- σ_s = 0 dışlaması Σz için zorunlu, tutarlı.

Küçük not (koşul değil): μ_s ve σ_s'de sd'nin ddof'u yazılmamış. 420.000 çekimde etkisi ihmal edilebilir; betikte ddof = 0 sabitlenip raporda
yazılması yeter. Aynı not §1.6'daki "null sd" için de geçerli.

**§1.1 karakter envanteri satırı:** önceki raporun bölüm E'siyle birebir aynı (U+0653, 76 ayet; ana kolda 0).

**§10.6–10.8, §13.1, §14:** md. 66s, t, u, v metinleriyle tutarlı. Kararda olmayan bir şey eklenmemiş.

**md. 66v'nin değişkenlik denetimi (md. 66j-23, kâğıt üstü):**
- 114 kol 6/7 ana null altında, ana istatistik gibi genelde değişkendir.
- 1042 kol 7 (k = 3): ardışık çiftler sabit, a ≠ c koşulu değişir; §8 bunu "kısmen" diye doğru yazmış.
- 1042 kol 8 (k = 5): değişkendir.
- Hiçbirinde 1018 kol 2'deki türden yapısal sabitlik yok.

## 3. §6.0 eki

- "md. 66j-12 ve 66j-22 … 66c'yi istemeden görmüş yazarın sürüm 0 eğilimlerinden geldi ve kullanıcı tarafından toplu onaylandı" → doğru (md. 66j, md. 66i sonrası not).
- "Denetçi §6.0'daki sayıların md. 66c ile birebir aynı olduğunu doğruladı" → doğru (önceki rapor B6).
- §6.0'ın özgün metni değişmemiş; diff yalnız "Ek" paragrafını ekliyor.

Küçük not: "ikisi de bir istatistiğin değerine bağlı olmayan teknik tanımlardır" yöneticinin yargısıdır. 66j-12 (eşitlikte hepsi baskın)
eşitlikli sûrelerde 509 değerini etkileyebilir. Daha doğru ifade: "değer görülerek seçildiğine dair kayıt yok". Koşul değil; md. 66u K6'nın
istediği içerik eksiksiz.

## 4. Değişmeyen kontroller

- Kol numaraları, duyarlılık / betimleme ayrımı, payda 5 p, eşik 0,0000481, 420.000 çekim, tohum şeması ve 20 mukattaa listesi sürüm 3'teki gibi.
- 1018 kol 2'nin değişmesi kol numarasını ve "duyarlılık" statüsünü değiştirmiyor; tek etken (yalnız null) korunuyor.
