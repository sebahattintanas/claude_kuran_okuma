# Mercek Oturum 25 — kapanış (2026-12-08 gece → 2026-12-09): kripto hattı — kapı dosyası kapı-2, Windows kılavuzu, kapı koşusu hazır

Oturum adı (md. 91a): **25** (`OTURUM_NO.txt` 24 → 25, bdfde50a). Hat: md. 91c — kripto kararları bu oturumda doğrudan soruldu.
Kararlar **md. 120–124**. Sıradaki madde: KARARLAR'ın sonundan + 1 (yazmadan önce `git pull` + son madde denetimi; paralel hat var).

## Önceki oturumun temsilci onayları (kullanıcıya listelendi)
- Mercek Oturum 24'te yeni temsilci onayı yoktu.
- Bu oturumda: **T25-1** — `anahtar_denetim` tabanı yenilendi (`notlar/temsilci_onaylari.md`; BOZUK 258 = 258, yalnız başlık satırı; taranan 83 629 → 83 696, artış kripto hattının yeni dosyaları).
  Kapanış notlarındaki "177 satır fark, taban bayat" ifadesi eskimişti (md. 104a ile kapanmış).

## Yapılan
1. **Kapı-1 denetimi** (`rapor_aile3_kapi_1.md`): **KALIR.** Ölçüm mantığı GEÇER (K6 köprüsü β + U-4 kesin dağılım sınaması, `kosul_karari`, U-3, U-5, U-6, SHA denetimi,
   md. 118 sürdürme). Engelleyiciler: **Y-1 (her platform)** tam kipte ara kayıt dizini izin listesine uymuyordu → `--kapi` ilk birimden sonra düşerdi (öz-sınama /tmp kullandığı
   için görmemişti); Y-2…Y-7 Windows (kanca "/" karşılaştırması → sessizce kapalı; fork; os.open(dizin); killpg/SIGKILL; ortam pini ↔ requirements.txt numpy 2.5.5; `.gitattributes` yok).
2. **Temsilci seviyelendirmesi** (`temsilci_seviye_25.md`): kriptoloğun dört sorusu Seviye 2 → Kart 19–21. Bulgu: kapı-1 kancası modül düzeyinde (içe aktaran süreci de kilitler).
3. **Kart 18–22** soruldu → md. 120–124 (aşağıda).
4. **`.gitattributes`** (`* -text`; Y-6) eklendi.
5. **Kapı-2** (kriptolog, `kriptolog_kapi_2.md`): `betikler/aile3_t3_kapi.py` SHA **46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4**
   (72a08b93): Y-1…Y-11; her platformda spawn; platformdan bağımsız, fail-closed kanca + canlılık sınaması (ana süreç + her işçi); md. 122 kanca yalnız `__main__` / `__mp_main__`;
   md. 123 kuralı `k6_markov_vekil`'de (kapı-1 orada NotImplementedError verirdi; kapıda doğmaz). `requirements_kapi.txt` (numpy==2.5.3, scipy==1.18.1). Öz-sınama rc 0;
   Linux parmak izleri kapı-1 ile eşit (`kosullar` 95d78820…, güç `tablo` c59e30a8…; 1 ve 2 spawn işçisi).
6. **Ön-kayıt** sürüm 4.3 (kriptolog) → **4.3.1** (yönetici, yalnız belge; SHA 0ab55a41…, 23752d4f): venv depo dışı, Z-3 liste ölçütü, ön şart 15 KAPANDI (md. 124), Z-4, Z-7.
   **DONDURULMADI.**
7. **Kapı-2 denetimi** (`rapor_aile3_kapi_2.md`): kod GEÇER; KALIR sebebi belgede (Z-1: kılavuz venv'i depo içine kuruyordu → kanca numpy/scipy'yi reddeder; K-1 SHA yer tutucusu).
   Belge düzeltmesi (1a9cc23d) yeniden sınandı: **GEÇER** (ek bölüm; depo dışı venv ile `--ozsinama` / duman rc 0, parmak izleri eşit; depo içi venv ile KÖRLÜK — uyarı doğru).
   Kalan E-1/E-3/E-4/E-5 küçük belge düzeltmeleri yapıldı (23752d4f); E-2 (eksik dosyada iz dökümü, güvenli yön) bırakıldı.
8. **Windows kılavuzu** `notlar/KAPI_KOSU_KILAVUZU.md` + salt okur `betikler/kapi_parmak.py` (Linux referans parmak izi; `--dosyalar` 7 dosya SHA denetimi).
   Ortam `$HOME\kapi-venv` (depo dışı), uv ile Python 3.13.18. Kapı koşusu **başlatılmadı** (bulutta başlatılmaz; kullanıcının bilgisayarında).

## Kararlar (kullanıcı)
- md. 120: Kart 18 ortam — "(b) Doğrudan Windows" (yönetici ve denetçi (a) WSL2 demişti).
- md. 121: Kart 19 — "(a) Üçü yazıldığı gibi onay" (U-4, U-6, S3/S4 doğrulama satırı hükmü).
- md. 122: Kart 20 — "(a) Aynı parça (içe aktar)" (Kur'an kipi çekirdeği kapı dosyasından alır).
- md. 123: Kart 21 — "(a) Gözlenen hâliyle kalsın" (tam sabit kalan ilk ayet).
- md. 124: Kart 22 — "(a) Aynı platform (Windows)" (Kur'an koşusu da aynı makine + ortam).

## Dersler
- Öz-sınama gerçek yolları kullanmazsa, gerçek yolda düşen bir hata (Y-1) görünmez; öz-sınamaya depo kopyasında gerçek-yol sınaması (12b) eklendi.
- Kilit (kanca) doğru çalıştığında kurulum belgesindeki bir yol (depo içi venv) bütün koşuyu durdurur: belge de kodla birlikte denetlenmeli.
- Python yama sürümü pinlenirken o sürümün hedef platformda ikili dağıtımı olup olmadığı önceden denetlenmeli (3.13.18 yalnız kaynak; uv'de Windows ikilisi burada doğrulanamadı).

## Ek — 2026-12-10, kullanıcının Windows makinesinde duman
- `uv python list 3.13.18` → `cpython-3.13.18-windows-x86_64-none` mevcut (Z-6 kapandı). Kurulum 1.1–1.4 tamam (kullanıcı: "tamam buraya kadar").
- İlk `--ozsinama`: FileNotFoundError — `mt_sentetik.py` (öz-sınama bağımlılığı, SHA 0d54603d…) sat. 8'de depo yolu sabit `K = "/home/claude/claude_kuran_okuma"`
  → Windows'ta `C:\home/claude/...`. Kapı dosyası, `aile3_t3.py`, `aile3_t14_guc.py` K'yi `__file__`'dan türetir; tam `--kapi` bu dosyayı yüklemez.
  **Geçici çözüm (dosya değişmedi, SHA'lar aynı):** `C:\home\claude\claude_kuran_okuma` → depo junction'ı. Sonra 2.1–2.3 kullanıcı: "2.3 adımıda bitti hepsinde aynı mesajları aldım"
  (beklenen iletiler: HEPSI_GECTI, iki kez "Linux ile bayt eşit").
- **Ders:** öz-sınama yardımcılarında da sabit mutlak yol aranmalı (denetim 1 ve 2 bunu kaçırdı). Kalıcı düzeltme (mt_sentetik K'yi `__file__`'dan) bir sonraki kapı değişikliğine; junction o zamana dek kalır.

## Ek 2 — 2026-12-10 gece: kapı sonucu ve tur 7
- Tam kapı koşusu Windows'ta 17:54–~23:10, 13 işçi, ~32 sn/birim. Çıktı kullanıcının push'u ulaşmadığı için salt okur köprüyle alındı (b2eb8225…). Kapı DÜŞTÜ (4, 5, 8; K6).
  Denetim GEÇERLİ koşu (Linux'ta 8 birim birebir eşit). Matematikçi + kriptolog okuması → **md. 129 "(a) Kapat, sonra tasarım"**: Aşama 1 kapandı, güç yok.
- Ekip masası tur 7 (dış bağlam kolu, yeni üyeler): 5 kart + SENTEZ; kuyruğa Q-53…Q-56 (sabah oturumu).
- Anlatıcı: `notlar/anlati/aile3_sade_anlatim.md` (md. 129'dan önce yazıldı; güncellenmeli).
- Denetim K-2 / K-3 kapandı (kullanıcının PowerShell çıktısı, 2026-12-10 23:49): Windows'ta `ciktilar/aile3/t3_kapi_onkayit.json` SHA256 B2EB8225DC9D7A0FB43920D5B3911A716752FDBE5B709CCAD6F595A0E93499BD (depodakiyle eşit);
  ara kayıt arşivi `$HOME\Documents\t3_kapi_ara.zip` (kullanıcının makinesinde, depoda değil) SHA256 2BE92E71729EF15703937C26E1CCD06A1ECE5DF0FF59D31A4E08C50EF44D347D. Q-26 kör koşusu yapıldı (2e08fa56) ve diff kaydı başka oturumda (24e6257e); Q-12 dondurma kartı sabah oturumuna.
- Bekleyen:
  "Kur'an içinden anahtar" öneri kartı yazılsın mı sorusu açık (kriptolog: yalnız sahte anahtar null'u N3 ile kurulabilir).
- Ders: kapı bitince başlatma satırı yeniden çalıştırılırsa `.gunluk.json` üzerine yazılır → kılavuza "bitince yeniden çalıştırmayın" notu.

## Bekleyen (sırayla)
1. **Kullanıcı:** kılavuz Bölüm 1–2 (kurulum + üç adımlı duman); geçerse Bölüm 3–4 ile **tam kapı koşusu** (Windows; ≈ 20 sa ÷ işçi). Çıktı `ciktilar/aile3/t3_kapi_onkayit.json` (+ `.gunluk.json`) depoya ya da sohbete.
   `uv python install 3.13.18` bulunamazsa → sürüm kartı (Seviye 3). Çapraz parmak izi FARKLI çıkarsa → kayıt + kullanıcı kararı (md. 124 gereği yine Windows).
2. Kapı sonucu gelince: denetçi kapı çıktısını sınar (bağımlılık SHA'ları, platform, birim sayısı 4 500); sonra **güç ölçümü** (`--guc`, ayrı oturum, ayrı onay).
3. Kur'an kipi (`aile3_t3.py` sürüm 4; çekirdeği kapıdan içe aktarır, md. 122) + denetim; md. 123 etkilenen sûre listesi (ölçüt: çekilecek gövde harfi kalmayan ilk ayet; yalnız harf sayısı);
   parmak izi (K7 betik be7e7b21…, JSON 539be6ca…, özet 52b0cfbc…); karıştırılmış gerçek iskelet sorusu; md. 118'in gerçek koşuya uygulanması sorusu; körlük etiketi (md. 114);
   **dondurma kartı (Seviye 3)**. Gerçek koşu T2'den sonra (md. 71c).
4. Q-35 sabah kuyruğunda; K-4 / K-5 ertelenmiş; ELS açılmadı. `tablolar/aile3_k7_liste_TASLAK.json` silinmesi sorulmadı.

## Yeni oturum için
`notlar/OTURUM_NO.txt`'i bir artır (şu an 25; paralel hattı denetle), commit + push, başlık "Mercek Oturum NN". Sonra bu not, kılavuz, `rapor_aile3_kapi_2.md`, KARARLAR md. 120–124.
Kullanıcı kapı çıktısını getirdiyse: önce denetim, sonra güç ölçümü kılavuzu (aynı kılavuza Bölüm 7 olarak).
