# Kısa teyit denetimi — U08 betik (md. 67; ön-kayıt sürüm 6)

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-07 · **Depo:** `35acebc` (git pull sonrası; çalışma ağacı temiz)
**Okunanlar:**
- `git diff 2000c75 35acebc` (`u08_kontrol.py`, `ONKAYIT_U08.md`, `U08_BETIK_RAPORU.md`, `u08_parmak.json`, KARARLAR md. 67)
- `tablolar/u08_parmak.json`

`--kos` çalıştırılmadı. Gerçek veri açılmadı.

## HÜKÜM: GEÇER

Dondurma kartına geçilebilir. Tek küçük not (N1) koşul değildir.

## 1. Önceki koşulların kapanışı (`rapor_U08_betik.md`)

| Madde | Durum | Yer |
|---|---|---|
| K1 parmak denetimi + numpy assert | **kapandı** | `parmak_denetle()`, `kos_kip()`; md. 67b |
| K2 §9 dolduruldu | **kapandı** | §9: 11 SHA tam değerle; numpy 2.5.3, Python 3.13.18, `PYTHONHASHSEED=0`, `CHUNK = 30.000`; belgeler bölümünde betik raporu, 1018 deneme betiği / json / txt ve yapay çıktılar. Belge SHA'ları yeniden hesaplandı, hepsi tutuyor. |
| K3 S5-1 onayı | **kapandı** | md. 67a; §0.1-17 "onaylı" |
| K4 eşik ≤, ddof = 0 | **kapandı** | §0.1-18, 19 (md. 67d) |
| Bayat: ön-kayıt §0 "Sıra" | **kapandı** | §0 |
| 1018 kol 7 pay / payda asimetrisi | **kapandı** | §7'ye cümle eklendi (md. 67e) |
| Bayat: betik başlığı | **kısmen** | Bkz. N1 |

## 2. `kos_kip()` sırası ve parmak dosyası

Sıra koddan okundu: (1) `U08_KOSU_ONAYI != 'evet'` → `sys.exit` · (2) `ortam_kontrol()` (`PYTHONHASHSEED=0`, yoksa çıkış) ·
(3) `parmak_denetle(PARMAK, KOK)` · (4) ancak bundan sonra `json.load(SINIF_TABLO)`. **Doğru sıra.**

Denetçinin elle yaptığı sınamalar:
- Modül içe aktarılıp `kos_kip()` onaysız çağrıldı: ilk satırda durdu.
- `parmak_sinama()` yeniden koşuldu: doğru dosya geçti. SHA bozuk, numpy farklı, dosya eksik ve parmak dosyası yok durumlarının dördü de durdu.

**11 SHA:** `u08_parmak.json`'daki her değer şu anki dosyanın SHA-256'sıyla aynı (11/11):
- `u08_sinif.py`, `u08_kontrol.py` (3916f4c8…), `u08_sinif.json`, `ONKAYIT_U08.md` (af660133…)
- `veri/kuran_veri.json`, `betikler/defter.py`
- beş T2 girdisi (md. 56h değerleriyle de aynı)

Parmak dosyasının kendi SHA'sı 2b9af587…; yöneticinin bildirdiği değerle aynı. Dosya kendini listelemiyor (doğrulandı).
Koşu çıktısına kendi SHA'sı ve donmuş içeriği yazılıyor (`parmak_izleri`, `donmus_parmak`), yani koşudan sonra da denetlenebilir.

## 3. İstatistik kodu sürüm 5'ten beri değişmedi mi

`git diff 2000c75 35acebc -- betikler/u08_kontrol.py` incelendi. Değişiklikler:
- başlık docstring'i (bir satır);
- `PARMAK` sabiti;
- `yapay_kip()`'e `parmak_sinama` adımı (rastgele akış kullanmıyor);
- yeni `parmak_denetle()` ve `parmak_sinama()`;
- `kos_kip()`'te parmak denetimi ve çıktı alanları.

İstatistik, null, birleştirme, hüküm ve tohum fonksiyonlarında **hiçbir satır değişmedi**. Rastgele akışın tüketim sırası da değişmedi,
çünkü yeni adım akış kullanmıyor. Betik raporunun duman testi iddiası (ekilmiş etki, değişkenlik ve kalibrasyonun ilk 3 tekrarı birebir aynı)
bu diff ile uyumlu.

## 4. "Beş T2 girdisi" okuması

Uygun. Benim K1'imdeki "md. 56h'deki beş T2 girdisi", ön-kayıt §9'un (sürüm 3'ten beri) saydığı beş U08 girdisini kastediyordu: U.json,
t2_triyaj, t2_t3_ekleri, aday_bulgular, m_adaylar. K1.json ve K2.json kümeleyici önerileridir; U08 tanımı U.json'dan gelir, U08 koşusu onları
okumaz. İkisinin SHA'sı md. 56h ile hâlâ aynı (33b7ecde…, 97f5e3d7…). §9 dışarıda bırakılmalarını açıkça yazıyor.

## 5. Parmak SHA'sının §9'a yazılmaması

Uygun. Bu bir döngüden kaçınma: parmak dosyası ön-kaydın SHA'sını taşıyor; ön-kayıt parmak dosyasının SHA'sını taşısaydı ikisinden biri
hep bayat olurdu. Zincirin çıpası KARARLAR'daki dondurma kartında, oradan parmak dosyasına, oradan da 11 dosyaya gidiyor. Hepsi kopmadan
doğrulanabiliyor. §9 bunu açıklıyor. Sapma değil, yazım zorunluluğu.

Dondurma kartı şu üçünü birlikte taşımalı: parmak SHA'sı (2b9af587…), ön-kayıt SHA'sı (af660133…), betik SHA'sı (3916f4c8…).

## Küçük not

**N1 (koşul değil).** `u08_kontrol.py` satır 3 hâlâ "ONKAYIT_U08 sürüm 4 + md. 66v, 66w; DONDURULMADI" diyor. Satır 5'e doğru sürüm notu
eklenmiş, ama eski satır yerinde kalmış. Düzeltmek zincirleme yeniden hash gerektirir: betik SHA'sı → §9 ve parmak dosyası → ön-kayıt SHA'sı →
parmak dosyası → dondurma kartı. Öneri: dokunmamak, dondurma kartında "satır 3 tarihsel; geçerli sürüm notu satır 5" diye bir cümle yazmak.
Düzeltilecekse yukarıdaki zincirin tamamı yeniden yazılmalı ve 11 SHA yeniden doğrulanmalı.
