# Şema taslağı 1.1.6 → 1.1.7 — değişiklik eşlemesi (matematikçi; Mercek Oturum 28, 2026-12-11; Seviye 1 aday belge işi)

Kaynaklar: KARARLAR md. 135 (Q-50, kullanıcı: "(c) Hazır numaralı liste"), md. 136 (K-A2a, "(b) Farklı model"), md. 137 (K-A2b, "(ii) Blok + önceki 3 ayet"),
md. 138 (K-A3, "(e) Ölçüme dokunan önce"), md. 139 (K-A2c, "(a) Ayrı son çağrı"), md. 140 (P-A2, "Hepsi (a)"); kartlar `notlar/denetim_okuma_sonu/rapor_q50_q52_kart.md` Ek 1,
`notlar/denetim_okuma_sonu/rapor_ka2_ka3_kart.md` Ek 1–5. **Yeni karar üretilmedi; Kur'an üzerinde ölçüm yok; betik değişmedi.**

**SHA'lar (sha256).**
- Önceki (HEAD cf4c3d67): şema 1.1.6 3bf2d301f7170ba7054cfa2dddb20f2e90455017e018dd0306d302167570a539 · `PILOT_KRITIK_YOL.md` 164e190455291a3d6c32cc0ca3ae6da15e1e1061149de73339621eb4d716d5a9.
- Yeni: şema 1.1.7 6c33baf99e17697597aeb9b9ea2f2dd2e29b4eccbe7fabf7664a7d841823d7b6 · `PILOT_KRITIK_YOL.md` 1b9f7aa2cf7b5d45d255f8ccbd17f1b96f9629cba451b8dedd64bf8c77a190e8. Bu dosyanın SHA'sı kendi içine yazılamaz; commit'te.
Satır numaraları yeni (1.1.7) şemaya göredir. Eski metin "—" ise satır yeni eklendi.

## Karar → şema eşlemesi
| Karar | Bölüm / satır (1.1.7) | Eski metin (1.1.6) | Yeni metin (özet; tam metin şemada) |
|---|---|---|---|
| md. 135 | §1 sat. 20–24 | "Token adresi okuyucu tarafında `<birim_no>:k`, segment `<birim_no>:k:p` (…). Okuyucunun yazdığı …" | araya: k = morph kelime numarası; `metin.jsonl` numaralı kelime dizisi (yüzey ana koldan, numara morph'tan; vakıf işareti numara almaz, önceki kelimeye iliştirilir; iki parçalı tek yer tek kayıt); okuyucu saymaz, okur; md. 93a ile çelişmez; biçim girdi betiğinde sabitlenir; kullanıcı sözü + seçilmedi (a) / (b) |
| md. 135 | §3 Dil sat. 76 | "Kelime `<birim_no>:k`, lemma …" | "Kelime `<birim_no>:k` (k `metin.jsonl`'daki numaralı kelime dizisinden okunur, morph numarasıdır; §1; md. 135), lemma …" |
| md. 135 | §5 tablo sat. 219 (`metin.jsonl`) | "opak `birim_no`, Arapça metin (NFC)" · yasak "`\d+:\d+`, …, Latin harf" | izinliye "numaralı kelime dizisi (md. 135)"; yasağa "yasak desen taraması numaralı kelime dizisi alanını da kapsar (md. 135)" |
| md. 135 | §5 tablo sat. 225 (`manifest.json`) | "…, bilinen dabt farkı" | "…, bilinen dabt farkı; bilinen farklar (MT6 §5) opak yazımla (md. 135)" |
| md. 135 | §5 enjeksiyon sat. 266 | "… 11 türle ölçüt "tür başına ≥ 4" (DN5). Liste …" | araya: "Sızıntı enjeksiyon testi `metin.jsonl`'ın numaralı kelime dizisi alanını da kapsar (md. 135)." (tür sayısı değişmedi; §12-10) |
| md. 135 | §8 `okuma2_girdi.py` sat. 422 | "8 dosyalık paket (`ondolgu.jsonl` …" | "8 dosyalık paket (`metin.jsonl`'da numaralı kelime dizisi, md. 135; blok paketleri + önceki 3 ayet bağlamı, md. 137; `ondolgu.jsonl` …" |
| md. 135 | §11-8 sat. 561 | "… Seviye 2'de bekliyor (kuyruk Q-50). Kapanmadı." | "… (kuyruk Q-51; 1.1.6'ya kadar burada "Q-50" yazıyordu, md. 135 Gereği uyarınca düzeltildi). Kapanmadı." |
| md. 135 | durum sat. 3–4 | "(ör. Q-37, Q-50, Q-51, Q-54, Q-57; Q-48 / Q-49 md. 134 / 133 ile kapandı)" | "(ör. Q-37, Q-51, Q-54, Q-57; Q-48 / Q-49 md. 134 / 133 ile, Q-50 md. 135 ile kapandı)"; durum satırına "Q-50 kapandı (md. 135)" |
| md. 136 | §2 sat. 46 | kayıt alanları "… `durma`, `kullanim`;" | "… `kullanim`, `govde_modelsiz_sha256` (md. 136; md. 140 P-2);" |
| md. 136 | §2 sat. 48–49 | — | "Okuyucular arası gövde": aynı talimat / paket / rol kartı; gövde yalnız `model`'de farklı; `govde_modelsiz_sha256` iki okuyucuda aynı, doğrulayıcı denetler |
| md. 136 | §4 sat. 186 | — (Δ ≈ 0 cümlesi değişmedi) | "A ile B farklı modeldir (md. 136): U = model farkı + gürültü; K, doldurma ve `belirsiz_*` okuyucu başına ayrı; pilot uyumu güvenilirlik raporu değildir" |
| md. 136 | §6 sat. 307–311 | "… ≈ 108 çağrı; tekrarlar ayrı okuyucu sayılmaz (md. 97a; MQ31). Tüm metinde …" | aynı + "≈ 122 çağrı (md. 136; döküm kart Ek 1: 108 + 6 + 8)"; yeni madde "Okuyucu ataması": A = `claude-opus-5-5`, B = `claude-fable-5-2` (kullanıcı beyanı, **DOĞRULANMADI**), doğrulama komutu, başarısızlıkta kart döner, (c)'ye geçilmez, sınananlar; seçilmedi (a) / (c) / (d) |
| md. 136 | §8 şema doğrulayıcı sat. 424 | "… her `aday_id` için yanıt (KR5)" | + "`govde_modelsiz_sha256` iki okuyucuda aynı (md. 136; md. 140 P-2); …" |
| md. 136 | §11-1 sat. 550 | — | "1.1.7: okuyucu B modeli doğrulanmadı; ortam doğrulaması bekliyor; başarısız olursa K-A2a kullanıcıya döner (md. 136)" |
| md. 137 | §2 sat. 46 | "aynı okuyucunun tekrarlarında `gonderilen_sha256` aynı (doğrulayıcı denetler)" | "aynı (okuyucu, blok) için tekrarlarda `gonderilen_sha256` aynı (doğrulayıcı denetler; md. 137)" |
| md. 137 | §2 sat. 50–52 | — | "Blok çağrısı": her (okuyucu, tekrar, blok) ayrı, geçmişsiz; önceki blok çıktısı yok; önceki 3 ayet "bağlam — kodlanmaz", salt okur (1. blokta yok); bağlam `birim_no`'suna kayıt 0; blok sınırları MA2 §B değişmez; seçilmedi (i) / (iii) / (iv) / (d) |
| md. 137 | §8 doğrulayıcı sat. 424; `okuma2_girdi.py` sat. 422 | — | tekrarlarda `gonderilen_sha256` aynı + bağlam `birim_no`'suna kayıt 0; girdi betiğinde blok paketleri + bağlam |
| md. 138 | §8 başlığı sat. 406 | "## 8. Betikler (pilottan önce; hepsi `PYTHONHASHSEED=0`, …)" | "## 8. Betikler (zamanı aşağıdaki kurala ve "zaman" sütununa göre, md. 138; hepsi …)" |
| md. 138 | §8 sat. 407–413 | — | zaman kuralı (karar metni); ortak üç madde (`karsilastirma_denetim.py` bütünüyle önce; merkez kataloğu listesi şemayla; pilot sonrası yeniden hesap "pilot sonrası sürüm — keşif"); "Sınıflandırmayı denetçi yapar"; grup adları plan §2'ye göre; seçilmedi (a)–(d) |
| md. 138 | §8 sat. 414–418 | — | **matematikçi sınıflandırma önerisi — öneri, denetçi teyidi bekliyor** (kart Ek 3 tablosu, düz yazı) |
| md. 138 | §8 tablo sat. 420–446 | üç sütun | dördüncü sütun "Zaman (md. 138)": md. 138'de adıyla geçen 8 betik (`turet_gorunum.py`, uç grafı Kat 3, `anlam_no` raporu → pilottan önce; adres / kıraat birleştirme, `rasm_ozel`, keşif günlüğü denetçisi → kilitten sonra yazılır, ilk koşudan önce donar; `karsilastirma_denetim.py` → bütünüyle pilottan önce); altın küme isabeti → yazar kuralı + "zaman: denetçi sınıflandıracak"; `golge_fark30.py` / `golge_karsilastirma.py` → md. 131'deki zaman; öteki 14 satır "denetçi sınıflandıracak" |
| md. 138 | §11-9 sat. 567 | — | "Durum (1.1.7): betiklerin zamanı md. 138 kuralına bağlandı; sınıflandırmanın denetçi teyidi bekliyor (§12-13)" |
| md. 139 | §2 sat. 53–58 | — | "Sûre sonu çağrısı S": kilitten sonra (okuyucu, tekrar) başına 1, toplam 6; girdi; öteki çıktılar verilmez; blok kayıtlarını değiştiremez; S'de Kat 3, `anlam_no`, `uzak_hafiza`; `pasaj_siniri` blokta; S'de `gonderilen_sha256` tekrarlar arası aynı değil (kart Ek 4, md. 139 metninde yok; §12-14); seçilmedi (b) / (c) / (d) |
| md. 139 | §3 Kavram sat. 85 | "karar sûre sonunda, gerekçe + SHA" | "karar sûre sonunda (sûre sonu çağrısı S'de; §2; md. 139), gerekçe + SHA" |
| md. 139 | §3 Anlatı sat. 97 | "`pasaj_siniri` (blok sonunda donar)." | "`pasaj_siniri` (blok sonunda donar; blok çağrısında yazılır, S değiştiremez; md. 139)." |
| md. 139 | §3 Uç sat. 108 | "sûre sonunda yalnız aynı kutup birleştirilir (md. 98a)." | + "; birleştirme sûre sonu çağrısı S'de yapılır (§2; md. 139)." |
| md. 139 | §4 sat. 198 | "Pilotta küme 18 blok; … (MA3 §5)." | + "S çıktıları sûre düzeyindedir: pilotta blok kümeli aralık yok, yalnız betimleme (md. 139)." |
| md. 139 | §5 konkordans sat. 256–257 | "kilitler → okuyucunun hafızadan önerdiği uzak bağlantılar `uzak_hafiza.jsonl`'a yazılıp SHA ile mühürlenir →" | "kilitler → sûre sonu çağrısı S (§2; md. 139) → … mühürlenir (S'den sonra, paket 2'den önce; md. 139) →" |
| md. 139 | §5 Y-3 sat. 274 | "okuyucu A ve B: paket 1 (+ paket 2) ·" | "okuyucu A ve B: paket 1 (+ paket 2; S çağrısında ayrıca o tekrarın kendi kilitli blok kayıtlarından gereken alanlar, md. 139) ·" |
| md. 140 P-1 | §4 sat. 190–191 | — | "Zincir kararlılığı": S alanlarında, birincil K tablosundan ayrı, nokta + sayı, bant yok; seçilmedi (b) |
| md. 140 P-2 | §2 sat. 46, 48–49, 57–58; §8 sat. 424 | — | `govde_modelsiz_sha256`; S için `sabit_kisim_sha256` + `girdi_kayit_sha`; doğrulayıcı |
| md. 140 P-3, P-4 | §6 sat. 312–314 | — | "Blok sınırı ve çıktı sınırı": P-3 betimleme; P-4 prova, %70 eşiği, blok boyu DEĞİŞMEZ, kullanıcıya dönülür; seçilmedi (b) |
| md. 140 P-5 | §2 sat. 47 | "… okuyucu başına en çok 2 (md. 97a; MQ31)." | + "; bu sınır blok ve S çağrılarının toplamına uygulanır (md. 140 P-5)." |
| md. 140 not | §2 sat. 59 | — | "Beklenen gönderilen-metin SHA tablosu … Seviye 1 kayıt işidir (md. 140)." |
| hepsi | durum sat. 3–4 | "TASLAK 1.1.6 …; md. 92–105, 125, 128, 131, 132, 133 ve 134 işlendi" · "Bağlayıcı: md. … 130–134" · "Kullanıcı kararları (md. … 131–134)" | "TASLAK 1.1.7 …; md. … 134, 135, 136, 137, 138, 139 ve 140 işlendi"; 1.1.7 tarih girdisi; "Bağlayıcı: md. … 130–140 (…; md. 135–140: 1.1.7)"; "(md. … 131–140)" |
| hepsi | §9 sat. 532–539 | — | 1.1.7 satırı |
| hepsi | §12 başlığı sat. 577; §12-10…§12-15 sat. 612–633 | "(1.1; 1.1.1, 1.1.4, 1.1.5 ve 1.1.6'da güncellendi)" | "(…, 1.1.6 ve 1.1.7'de güncellendi)"; altı yeni işleme belirsizliği |

Kullanıcının sözleri KARARLAR md. 135–140 (sat. 2092–2130) ile karşılaştırıldı: altı alıntı birebir. md. 136'daki model adı ve kullanıcı beyanı karar metninden aynen.

## `PILOT_KRITIK_YOL.md`
| Yer | Eski | Yeni |
|---|---|---|
| sat. 3 | — | "Güncellendi: Mercek Oturum 28, md. 138" satırı |
| §1 K-A1 / K-A2 / K-A3 | konu metni | + "— karara bağlandı (md. 135)" / "(md. 136–137, 139–140; B modeli doğrulanmadı)" / "(md. 138)" |
| §2 B, C | B: 7 betik kilitten sonra; C: altın isabeti, örneklem tüm metin, `karsilastirma_denetim.py`, merkez kataloğu | zaman kuralı; A'ya eklenenler (`turet_gorunum.py`, Kat 3, `anlam_no`, `karsilastirma_denetim.py`); B = mekanik dört; C = örneklem tüm metin + merkez hesaplama; altın isabeti yazar kuralı; "pilot sonrası sürüm — keşif"; eski bölünme tarihî kayıt olarak |
§0, §3–§5 değişmedi (sat. 4'teki "şema taslağı 1.1.5" dayanağı tarihî; §3'teki "≈ 108 çağrı" md. 136'nın ≈ 122'sinden önceki plan metni).

## Doğrulamalar
- Şema NFC (yazmadan önce ve sonra). `turkce_denetim.py` (`tablolar/` içinden): toplam karşılıksız kök 0, rc 0.
- §6 gölge karşılaştırması madde bloğu değişmedi (diff hunk'ları bloğun dışında: sat. 307–314 bloktan önce, sat. 406 sonrası §8).
- `git diff --stat`: yalnız iki belge (+ bu dosya); `betikler/kor/kor_api.py` ve `notlar/okuma2/KART_KA*` bu işte açılmadı (kor_api.py'deki değişiklik başka ajanın).

## İşlenemeyen / tek anlamlı olmayan
Şema §12-10…§12-15. md. 135–140'ın "Gereği" kısımlarından işlenemeyen yok; sınıflandırma tablosu md. 138 gereği denetçinin işidir, doldurulmadı (yalnız adıyla geçenler ve öneri).

## 1.1.7a — denetim `notlar/denetim_okuma_sonu/rapor_sema_117.md` ((A) 1.1.6 GEÇER; (B) 1.1.7 KALIR dar, Z-1) — sürüm 1.1.7 kalır
SHA (sha256): şema 1.1.7 (ilk işleme) 6c33baf99e17697597aeb9b9ea2f2dd2e29b4eccbe7fabf7664a7d841823d7b6 → 1.1.7a 1a38a4e2b7f88812ef8360b87deee031f5a37d0de609906ef06b958257bf897b ·
`PILOT_KRITIK_YOL.md` 1b9f7aa2cf7b5d45d255f8ccbd17f1b96f9629cba451b8dedd64bf8c77a190e8 → d8c8375c89f37e74cd0ca1c8ccc2a2c3d1f7db1e92101b39a0d27b132c826ece. Satır numaraları 1.1.7a'ya göredir.

| Bulgu | Yer (1.1.7a) | Eski | Yeni |
|---|---|---|---|
| **Z-1** | §12-16 sat. 643–648 | — | yeni açık madde (karar yok): S girdisi §5 izin listesi / yasak desen / enjeksiyondan geçer mi; `adres`, `tanima_dogru`, `pasaj`, `turet_gorunum.py` çıktıları S girdisinden çıkar mı; kilit → S → mekanik B sırası (`s:a` sızıntı riski, md. 93a, §1) |
| Z-1 atfı | §2 sat. 59 | — | "S girdisinin körlük denetimi (…) açık: §12-16 (denetim `rapor_sema_117.md` Z-1)." |
| Z-1 atfı | §5 K-1 sat. 215 | "… md. 96a; md. 132)." | + "Sûre sonu çağrısı S'nin girdisi (md. 139) bu listede yok; bağı açık: §12-16." |
| Z-1 atfı | §5 Y-3 sat. 275 | "… gereken alanlar, md. 139) ·" | "… gereken alanlar, md. 139; bu girdinin izin listesi / tarama / enjeksiyon bağı açık: §12-16) ·" |
| Ö-B1 | §6 sat. 309–311 | "(4 çağrı, Kur'an metni yok); başarısız olursa" | araya belge notu (karar değil): 16000 sınaması `--dogrulama-maks 16000 --cikti …` ile, iki model ayrı ayrı; araç onarımı `KOR_API_DOGRULAMA_MAKS_DEGISIKLIK.md`, `kor_api.py` 763eb518… |
| Ö-B3 | §2 sat. 60 | "(her (okuyucu, blok) için, koşudan önce donar)" | "(… koşudan önce donar — kart Ek 2 bilinmesi gereken 5; md. 140 metninde yok)" |
| Ö-B8 | §12-14 sat. 639–640 | — | "Varsayılan okuma (karar değil …): `uzak_hafiza.jsonl` (okuyucu, tekrar) başına (6 dosya); paket 2 zamanı açık" |
| Ö-B5 / Ö-B6 | §11-9 sat. 574 | — | yalnız yer bildirimi: "Denetçi sınıflandırma önerisi `rapor_sema_117.md` (B.5; Ö-B5 / Ö-B6) — uygulanmadı, kullanıcı / temsilci kararına bağlı." |
| Ö-B7 | `PILOT_KRITIK_YOL.md` §3 başı | — | "Güncel yönlendirme": ≈ 122 çağrı (md. 136), S = 6 kilitten sonra (md. 139); alttaki metin Oturum 25 gece planı |
| sürüm | §9 sat. 543–546; §12 başlığı sat. 584 | — | 1.1.7a satırı; başlığa "1.1.7a" |

Uygulanmayanlar: Ö-B2 (S talimatının izin listesindeki yeri — §12-16 (i)'ye bağlandı), Ö-B4 (P-2 / P-5 "Seçilmedi" yazımı), Ö-B5, Ö-B6 (karar bekliyor), Ö-B9 (commit ayrımı — yöneticinin işi).
Doğrulama: NFC; `turkce_denetim.py` toplam 0; §6 gölge bloğuna dokunulmadı.
