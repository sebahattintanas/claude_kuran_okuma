# Mercek Oturum 24 — kapanış (2026-12-08 akşam → 2026-12-09 gece): kripto hattı — Aile 3 Aşama 1 sürüm 4 → 4.2, K7 listesi, kapı dosyası

Oturum adı (md. 91a): **24** (`OTURUM_NO.txt` 23 → 24, 10331ce9). Hat: md. 91c — kripto kararları bu oturumda doğrudan soruldu.
Kararlar **md. 114–119**. Sıradaki madde: KARARLAR'ın sonundan + 1 (yazmadan önce `git pull` + son madde denetimi; paralel hat var).

## Önceki oturumun temsilci onayları (kullanıcıya listelendi)
- `anahtar_denetim.py` onarımı (c515ab06), Seviye 1, md. 58c yetkisiyle (Mercek Oturum 22).
- Bu oturumda yeni temsilci onayı yok.

## Yapılan
1. **Ön-kayıt `notlar/ONKAYIT_aile3_asama1.md`:** sürüm 3.5 → **4** (9f3cbe78; md. 113, Ö-20…22, K5 önerisi) → **4.1** (96544099; md. 114–116, matematikçi B1–B7) →
   **4.2** (c4a81e17, SHA 7b89fd54…; md. 117–119, K7 dosya yolu / alan `liste[*].ayet`, Z-4 SHA yer tutucu, kesinti-sürdürme, iki dosyalı betik, yeni ön şart 14). **DONDURULMADI.**
2. **Matematikçi kart 7** (`matematikci_7.md`): sürüm 3.5 incelemesi — dondurmayı engelleyen yok; şansla düşme aritmetiği doğrulandı (≈ %0,97 / %7,5 / %8,4, "en çok");
   bağlayıcı B1–B7 sürüm 4.1'de işlendi. Dondurma ön şartı 2 matematikçi tarafında kapandı.
3. **K7 listesi** (dilbilimci): ölçüt (b) + md. 117 geniş okuma → **68 ayet** (67 + 9:60). `betikler/aile3_k7_liste.py` be7e7b21…, `tablolar/aile3_k7_liste.json` **k7-1.2** 539be6ca…,
   kimlik özeti 52b0cfbc…. Denetim `rapor_aile3_k7_1` … `_4`: KALIR → KALIR → KALIR → **GEÇER** (Z-1…Z-7 kapandı; Z-4 ön-kayıt parmak izi işi). Liste ön-kayıtla birlikte donar (md. 116).
   Eski `tablolar/aile3_k7_liste_TASLAK.json` yerinde (k7-1.2 ona git 9f3cbe78 + SHA ile atıf yapıyor; silinmesi kullanıcıya sorulmadı).
4. **Kapı dosyası** `betikler/aile3_t3_kapi.py` **kapı-1** (68e5f4e5…; md. 119): sentetik + kapı + güç; çekirdek `aile3_t3.py`'den **taşındı** (import yok — `mt_sentetik.py` `aile3_t3.py`'yi
   yüklediği için). Bağımlılıklar: kendisi, `aile3_t14_guc.py`, `aile3_donusum.json`, `d3.json`, `d3b.json` (SHA'lar koşu başında denetlenir, çıktıya yazılır). `--ozsinama` rc 0:
   taşınan çekirdek sürüm 3.2 ile bayt eşit; denetçi rapor 7 elle örnekleri tuttu; K6 köprüsü bağımsız ret örneklemesiyle uyumlu (p = 0,57); B1 / V-7 / (iii) sınırları; Kur'an
   dosyası açma denemesi engellendi; **SIGKILL → sürdürme = kesintisiz (bayt eşit)**, 2 işçi = 1 işçi. `aile3_t3.py` değişmedi (63a2b1d4…). **Tam kapı / güç koşusu başlatılmadı.**
   Süre kestirimi (duman): kapı ≈ 10 sa (2 çekirdek) / ≈ 20 sa (1); güç ≈ 13,5 sa (2) / ≈ 27 sa (1).

## Kararlar (kullanıcı)
- md. 114: Mod C bilgi sorusu — "Hatırlamıyorum" (körlük madde 9 BELİRSİZ; etiket yazımı dondurma kartında).
- md. 115: K5 — "(a) İlk geçiş kalsın". md. 116: K7 — "(b) Orta — 67 ayet". md. 117: 9:60 — "(b) Geniş okuma — 68 ayet".
- md. 118: kesinti — "(a) Kaldığı yerden sürsün". md. 119: kapı sırası — "(a) Erken başlasın" (Seviye 3 sayıldı).

## Dersler
- Denetçinin "ölçüt metni ↔ kod" sınaması üç turda üç ayrı uyumsuzluk yakaladı (ثم sabiti, ön ek harf-i cer, dondurma alanı); hiçbiri listeyi değiştirmedi ama dondurulmuş metni yanlış yapacaktı.
- Uzman raporundaki "kod X'i yapıyor" iddiası denetimle doğrulanmadan kayda geçmemeli (dilbilimci k7-1.0 iddiası yanlıştı, kartta düzeltildi).
- Elle yazılmış Arapça sabitler (2 harfli olanlar dahil) `anahtar_denetim`'den kaçabiliyor → lemma sabitleri morph'tan + assert.

## Bekleyen (sırayla)
1. **Kapı dosyasının denetimi** (denetçi): K6 Markov köprüsü β özyinelemesi ve çekiliş sırası (U-4), `kosul_karari`, D3b/D3c durum sıfırlama, güçte parça boyu ağırlığı (U-6), körlük kancası izin listesi.
2. **Kriptoloğun açık soruları:** (i) U-4 ve U-6'nın onay seviyesi; (ii) Kur'an kipinde ilk ayet başlangıç harflerinden kısaysa; (iii) S3/S4 doğrulama satırları V-1 hükmüne girsin mi;
   (iv) `aile3_t3.py` sürüm 4 çekirdeği kapı dosyasından import etsin mi (kriptolog: evet). Seviye 2+ olanlar kullanıcıya kart olarak.
3. **Kapı koşusu** (denetim GEÇER'den sonra; kullanıcının bilgisayarında, ≈ 10–20 sa; md. 118 sürdürme var) → `ciktilar/aile3/t3_kapi_onkayit.json` SHA. Ardından güç ölçümü.
4. Kur'an kipi (`aile3_t3.py` sürüm 4) + denetim; anahtar denetimi tabanı (Seviye 1); parmak izi (K7 betik be7e7b21…, JSON 539be6ca…, özet 52b0cfbc…); karıştırılmış gerçek iskelet
   denemesi sorusu; md. 118'in gerçek koşuya uygulanması sorusu; körlük etiketi (md. 114); **dondurma kartı (Seviye 3)**. Gerçek koşu T2'den sonra (md. 71c).
5. Q-35 (kavram uzayı İman / Âyet hatası) sabah kuyruğunda; K-4 / K-5 ertelenmiş; ELS açılmadı.

## Yeni oturum için
`notlar/OTURUM_NO.txt`'i bir artır (şu an 24; paralel hattı denetle), commit + push, başlık "Mercek Oturum NN". Sonra bu not, ön-kayıt §0 + §17, KARARLAR md. 114–119.
Kripto hattının ilk işi: denetçiye kapı dosyası (`betikler/aile3_t3_kapi.py` 68e5f4e5…) denetimi; kriptoloğun dört sorusundan kart çıkarmak; GEÇER'den sonra kullanıcıya kapı koşusu komutu.
