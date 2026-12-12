# Okuma 2 pilotu (sûre 37) — kritik yol planı

**Güncellendi: Mercek Oturum 28, md. 138** (§1 K-A1–K-A3 karar notları; §2 betik zamanı md. 135–140 ve şema 1.1.7'ye göre; öteki bölümler Oturum 25 gece metnidir).

Mercek Oturum 25 (gece, 2026-12-11) · hazırlayan: planlama ajanı (salt okur; yönetici kaydı) · durum: **öneri, karar değil**.
Dayanaklar: şema taslağı `ONKAYIT_okuma2_sema_taslak.md` 1.1.5, `KUYRUK_okuma2.md`, KARARLAR md. 84–105, 125–134, `OKUMA2_PLAN_taslak.md`, `Q26_KOSU_TASLAK.md`, `betikler/kor/kor_api.py`.

## 0. Bugünkü durum
- Biten zincir: Q-29 ortamı (md. 96b) → Q-26 koşusu (md. 126–127) → Q-12 listesi (md. 130) → gölge tanımı (md. 131) → Q-27 (md. 132) → Q-48 / Q-49 (md. 133–134).
- Eksik büyük parçalar (depoda yok): `kodkitabi.md`, okuyucu `talimat.md`, `okuma2/sema/okuma2.schema.json`, `okuma2_girdi.py`, `okuma2_sablon.py`, şema doğrulayıcı, örneklem çekici, `kural_ozeti_denetim.py`, okuyucu rol kartı. Kural özeti TASLAK 0.
- **Usul bulgusu:** şema §8 başlığı "Betikler (pilottan önce)" — 20'den fazla betiğin hepsini pilottan önce istiyor. Herhangi bir betiği ertelemek tek bir Seviye 3 usul kartı ister (K-A3). Gerekçe: şema pilottan sonra zaten yeniden donar (şema "Pilot sonrası şema değişikliği serbest, yeniden dondurma Seviye 3").

## 1. Pilot öncesi kullanıcı kararları (dondurmayı engelleyenler)
| No | Konu | Seviye |
|---|---|---|
| K-A1 | Q-50: token adresi `<birim_no>:k` neye dayanır — karara bağlandı (md. 135) | 2 |
| K-A2 | **YENİ:** okuyucu A ile B'yi ne ayırır (model / rol kartı / tohumlu sıra) + blok başına çağrı tasarımı + sûre sonu işleri — karara bağlandı (md. 136–137, 139–140; B modeli doğrulanmadı) | 3 |
| K-A3 | **YENİ:** §8 betiklerinin pilot öncesi / pilot sonrası / tüm metin bölünmesi — karara bağlandı (md. 138) | 3 |
| K-A4 | Q-54: dış bağlam yasak desenleri, 12. enjeksiyon türü, kanarya — karara bağlandı (md. 142) | 2 |
| K-A5 | §12-7 + O-1: `tetik_gecerli` tetik başına mı ayet başına mı; `belirsiz` sayımı; K-kaydı ayet başına tek mi çok mu — K-A5a md. 143; K-A5b (K-kaydı sayısı, Seviye 3) açık | 2 / 3 |
| K-A6 | §12-8: `vakif` adayının okuyucu alanı | 2 / 3 |
| K-A7 | §12-9: kod kitabı 🜂 tetik listesini içersin mi | 2 |
| K-A8 | Q-37: eksik değer tanımlarının kural özetine girişi | 2 |
| K-A9 | Kod kitabı ve kural özeti son sürümü | 2 |
| K-A10 | Okuyucu rol kartı + talimat metni | 3 |
| K-A11 | **YENİ:** kör çift kolu kim, kaç çağrı | 3 |
| K-A12 | **YENİ:** Q-25 kör i'râb tahlili pilottan önce mi sonra mı | 3 |
| K-A13 | Şema dondurma + Q-57 (ayrı, örnekli) + `ifade` gizli teyidi + altın küme SHA | 3 |
| K-A14 | Pilot koşu kartı | 3 |

Pilottan sonraya kalabilenler: Q-51, Q-52 (tüm metinden önce), Q-53, Q-55, Q-56, §12-5, §12-6, Q-12 (b) kapsamı.

## 2. Betikler
- **A (pilottan önce zorunlu):** uç Kat 1 işaret listesi (kriptolog) ve B3 tanım kalıp listesi (dilbilimci) + tetikleyiciler; anlatı ön-dolgusu (gizli; Okuma 1 türevli tablo yasak); `okuma2_girdi.py` (+ `--enjeksiyon`); `okuma2_sablon.py`; `okuma2.schema.json` + doğrulayıcı (+ `meal_hiza`); örneklem çekicinin pilot kısmı (20 ayet, kör çift); `kural_ozeti_denetim.py` + "hangi sûre?" sınaması; örnek denetimi; sızıntı enjeksiyon testi; `uyum.py` dondurma (pilot eşiklerindeki eksik ölçüler: söz sınırı F1, taban κ, rastgele çift "karşıt" oranı); `golge_karsilastirma.py` (donar, koşmaz); **YENİ: `kor_api.py` toplu mod** (dondurulmuş koşu planı, tohumlu sıra, kesintide sürdürme, yenileme sınırı, kayıtta `tekrar_no`/`okuyucu`/`yanit_sha256`/betik SHA); konkordans paket 2 betiği (SHA dondurmaya girer).
- **Zaman kuralı (md. 138, kullanıcı: "(e) Ölçüme dokunan önce"):** ölçüme girdi üreten ya da başarı ölçütü hesaplayan betik, ölçtüğü verinin ham çıktısı görülmeden donar. Sınıflandırmayı denetçi yapar (şema §8 "zaman" sütunu; adıyla geçmeyenler "denetçi sınıflandıracak").
- **A'ya eklenenler (pilottan önce donar; md. 138):** `turet_gorunum.py`, uç grafı Kat 3, `anlam_no` raporu (eski B'den); `karsilastirma_denetim.py` bütünüyle (eski C'den; pilot Kozmik satırı, md. 101b). Merkez kataloğu listesi şemayla donar (§6a, md. 95); yalnız merkezleri hesaplayan betik tüm metne kalabilir.
- **B (mekanik; kilitten sonra yazılır, ilk koşudan önce donar; md. 138):** adres birleştirme, kıraat birleştirme, `rasm_ozel`, keşif günlüğü denetçisi.
- **C (tüm metin evresine ertelenir; md. 138):** örneklem çekicinin tüm metin kısımları, merkez hesaplama. **Altın küme isabeti:** yazarı pilot ham çıktısını görmemiş ajan (md. 138); zamanı denetçi sınıflandırmasına bağlı (şema §12-13).
- Pilot sonuçları pilottan önce donmuş sürümlerle hesaplanır; sonraki yeniden hesap "pilot sonrası sürüm — keşif" etiketi taşır (md. 138).
- Önceki bölünme (Oturum 25 gece, tarihî kayıt): B = adres birleştirme, `turet_gorunum.py`, uç grafı Kat 3, `anlam_no` raporu, keşif günlüğü denetçisi, kıraat birleştirme, `rasm_ozel`; C = altın küme isabeti, örneklem çekicinin tüm metin kısımları, `karsilastirma_denetim.py`, merkez kataloğu §6a.

## 3. Pilot koşusu (kullanıcının Windows makinesi; Q-26 emsali)
**Güncel yönlendirme (Mercek Oturum 28; aşağıdaki metin Oturum 25 gece planıdır):** çağrı sayısı md. 136'ya göre ≈ 122 (108 blok + 6 S + 8 doğrulama; iki model ayrı doğrulanır); sûre sonu çağrısı S = 6, blok kayıtları kilitlendikten sonra (md. 139); ayrıntı şema 1.1.7 §2, §6.
`git pull` + SHA denetimi → anahtar yalnız terminalde → ortam doğrulaması (4 çağrı) → **faz 1: 2 okuyucu × R = 3 × 18 blok ≈ 108 çağrı** (+ en çok 4 yenileme) → anahtar kaldırılır, ham çıktılar commit. Faz 2 (kilit, `uzak_hafiza`, paket 2, kör çift): çağrı sayısı tanımsız (2–12), K-A14'te sorulur.
Prova önerisi: API'siz çıktı boyu kestirimi (16000 token sınırı; Q-26'da tek çağrı 9–10 bin token).

## 4. Riskler
A/B tanımsızlığı (K-A2) · denetim döngüleri (betik başına 2–3 KALIR turu) · kart kotası (≈ 12–14 kart → 4–5 tur) · koşu kotası (oturum başına 1) · çıktı sınırı · kullanıcı makinesine bağımlılık · kapsam kayması.

## 5. Oturum paketi önerisi (tahmin)
28: kapanış notu + K-A2, K-A3, K-A1; tur 8 kod kitabı ve kalıp listeleri açılır · 29: K-A4, K-A5, K-A6 (+ K-A12, K-A11); girdi betiği, şablon, şema JSON · 30: kod kitabı + örnek denetimi; kural özeti + K-A8 + K-A7; tetikleyiciler + enjeksiyon · 31: "hangi sûre?" koşusu; `kor_api` toplu mod; rol kartı (K-A10); örneklem çekici · 32: şema dondurma (K-A13) + Q-57; temiz paketler; kullanıcının 20 ayet etiketi · 33: pilot koşu kartı + **pilot faz 1** · 34: faz 2, birleştirmeler, uyum, gölge karşılaştırması, denetim.
Tahmin: pilot faz 1'e kadar ~6 oturum; denetim döngüleri uzarsa 8–9.
