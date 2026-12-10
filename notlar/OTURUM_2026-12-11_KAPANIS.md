# Mercek Oturum 25 (gece devamı, 2026-12-11 00:00–02:00) — kapanış: Okuma 2 kararları md. 130 uygulaması, md. 131–140, pilot kritik yol

Bu not, Mercek Oturum 25'in (kripto hattı; ilk kapanışı `OTURUM_2026-12-09_2_KAPANIS.md`, Aile 3 md. 120–124, 129) **gece devamıdır**. Sabah hattı (Mercek Oturum 27) kullanıcı
tarafından kapatıldıktan sonra kullanıcı: "sabah kararları oturumunu kapattım, nota bakabilirsin, biz bu oturumda yapcaklarımıza devam edelim" ve sonra "devam edelim, 2. okumaya başlamak
istiyoprum, ilk okuma aylarımızı verdik, hiç bir işe yaramadı bu sefer tam kayıt altına alıp her şeyi daha düzenli yapmalıyız". Okuma 2 kararları bu oturumda soruldu.
`OTURUM_NO.txt` = 27 (sabah hattı artırdı); yeni oturum 28 olur. Kararlar: **md. 130 uygulaması (T25-2), md. 131–140.** Sıradaki madde: KARARLAR'ın sonundan + 1 (`git pull` + son madde denetimi).

## Temsilci onayları
- **T25-2** (`notlar/temsilci_onaylari.md`): md. 130 dosya uygunluğu — `betikler/okuma2/k_tetik_dondur.py` f3a15820… → `tablolar/okuma2/k_tetik_listesi.json` 9bc96018… (tetik 26 KZ2 A,
  gölge 51 `tetikler: false`; NFC: `lemma` = NFC(envanter anahtarı), ham anahtar `envanter_anahtari`; 4 gölge lemması etkilenir). Dondurma commit'i 4da3b4f7.

## Kararlar (kullanıcının sözüyle; ayrıntı KARARLAR'da)
- md. 131 gölge karşılaştırması — "(c) 51 + fark kümesi 30" (`golge_fark30.json` d4ec5f29…).
- md. 132 Q-27 ön-dolgu görünürlüğü — "(a1) Karşıtlık + gök/yer" (paket 8 dosya; `ondolgu.jsonl` katman {uc_k1, k_tetik}; kalıp / vakıf / anlatı gizli).
- md. 133 Q-49 — "(c) Boş birim ölçüyü değiştirmez" (iki okuyucu: alan tanımı > seyrekse PABAK > κ; α yanında).
- md. 134 Q-48 — "(a′) Bugünkü gibi, S8 sabit".
- md. 135 Q-50 — "(c) Hazır numaralı liste" (k = morph numarası; `metin.jsonl`'da numaralı kelime dizisi).
- md. 136 K-A2a — "(b) Farklı model" (A = `claude-opus-5-5`, B = `claude-fable-5-2` — kullanıcı beyanı, DOĞRULANMADI).
- md. 137 K-A2b — "(ii) Blok + önceki 3 ayet".
- md. 138 K-A3 — "(e) Ölçüme dokunan önce".
- md. 139 K-A2c — "(a) Ayrı son çağrı" (S, 6 çağrı).
- md. 140 P-A2 — "Hepsi (a)".
- Bilgi yanıtları (karar değil): Fable ortam doğrulaması — "Yarın, ilk iş"; API bütçesi — "Sınır yok".

## Yapılan (dosyalar)
- Şema taslağı `notlar/ONKAYIT_okuma2_sema_taslak.md` 1.1.2 → **1.1.6** (DONMADI): md. 131–134 + md. 128 metne işlendi; denetimler `rapor_golge_kart.md` (+ ekler), `rapor_q27_kart.md`,
  `rapor_sema_114.md`, `rapor_sema_115_uyum_v02.md`. **md. 135–140 şemaya henüz işlenmedi.** 1.1.6'nın denetim teyidi (md. 128 + H-a…H-g; `SEMA_116_DEGISIKLIK.md`) yapılmadı.
- `betikler/okuma2/uyum.py` v0.2 (68eb2471…; DONMAMIŞ taslak; md. 133 / 134) + `uyum_sinama.py` 44/44 (816f276c…).
- Kuyruk: Q-57 (G-2b önerisi; şema dondurma kartıyla, ayrı, örnekli).
- Kart denetimleri: `rapor_q48_q49_kart.md`, `rapor_q50_q52_kart.md` (Q-51, Q-52 pilottan sonra), `rapor_ka2_ka3_kart.md`.
- Plan: `notlar/okuma2/PILOT_KRITIK_YOL.md` (öneri; K-A1…K-A14; betik grupları A/B/C; pilot ≈ 122 çağrı + S 6; ~6 oturum).
- Ekip masası tur 7 (dış bağlam kolu): SENTEZ + kuyruk Q-53…Q-56 (pilotu engellemez).

## Dersler
- Bir kartı yazan uzman eğilimi de yazınca aynı seçenek iki adla görünebiliyor (K-A3'te (a1) = (b)); kart denetimden geçmeden sorulmamalı — bu gece her kart önce denetlendi (7 / 7 KALIR → düzeltilmiş).
- Okuma 2 şema metni kararların gerisinde kalıyordu (md. 128 hiç işlenmemişti): her karar turundan sonra "şemaya işlendi mi" denetimi.
- `git stash -u` paralel ajanların izlenmeyen dosyalarını geçici olarak kaldırır — kullanma.
- Haftalık kullanım sınırı gece iki ajanı durdurdu; `SendMessage` ile kaldıkları yerden sürdürüldü, iş kaybolmadı.

## Bekleyen (sırayla) — yeni oturum (28)
1. **Fable ortam doğrulaması** (kullanıcı: "Yarın, ilk iş"; oturumun tek gerçek koşusu): kullanıcının Windows PowerShell'inde, Q-26 adımlarıyla:
   `$env:ANTHROPIC_API_KEY = "..."` → `& "$HOME\kapi-venv\Scripts\python.exe" betikler\kor\kor_api.py dogrulama --model claude-fable-5-2 --cikti ciktilar\kor\dogrulama_fable.json` → yanıtlar 4/4
   beklenen mi (belge/bellek yok, sûre bildirilmedi, ilk cümle boş, kanarya hayır) + `model_yanit`. **Dikkat:** `dogrulama` modu `max_tokens` 500 kullanıyor (`kor_api.py` sat. 64);
   md. 136'nın "16000 iki modelde eşit" şartını sınamıyor → 16000'lik tek bir boş çağrı ya da `--maks` parametresinin `dogrulama`'ya geçirilmesi gerekir (araç değişikliği; denetçi). Başarısızsa md. 136 (b) düşer, kart kullanıcıya döner.
2. md. 135–140'ın şemaya işlenmesi (1.1.7) + 1.1.6/1.1.7 denetim teyidi; `PILOT_KRITIK_YOL.md` §2'nin md. 138'e göre düzeltilmesi (Seviye 1).
3. Kalan pilot öncesi kartlar (plan K-A4…K-A14): Q-54, §12-7 + O-1, §12-8 (vakif alanı), §12-9 (kod kitabı 26 liste), Q-37, kod kitabı + kural özeti, rol kartı + talimat (K-A10), kör çift (K-A11),
   Q-25 sırası (K-A12), şema dondurma + Q-57 + `ifade` teyidi (K-A13), pilot koşu kartı (K-A14). Tur başına en çok 3 kart.
4. Ekip masası tur 8: kod kitabı yazımı (dilbilimci, kriptolog, kozmolog, metin tarihçi, korpus dilbilimci); uç Kat 1 ve B3 kalıp listeleri; `okuma2_girdi.py` / şablon / şema JSON / doğrulayıcı
   (md. 135 numaralı kelime dizisi, md. 137 bağlam, md. 132 katmanlar); `kor_api.py` toplu mod (md. 136 iki model, md. 137 blok, md. 139 S, md. 140 alanlar; plan, sürdürme).
5. Q-51, Q-52 (pilottan sonra; Q-52 tüm metinden önce), Q-53…Q-56 (dış bağlam), "Kur'an içinden anahtar" kriptolog kartı (kullanıcı sözü bekliyor).
6. Anahtar denetimi tabanı yenilemesi (taranan 83 827 / taban 83 696; BOZUK 258 değişmedi; Seviye 1).

## Yeni oturum için
`OTURUM_NO.txt`'i bir artır (27 → 28; paralel hattı denetle), commit + push, başlık "Mercek Oturum 28". Sonra bu not, `PILOT_KRITIK_YOL.md`, KARARLAR md. 130–140, `rapor_ka2_ka3_kart.md`.
İlk iş: Fable doğrulaması (Bekleyen 1; araç düzeltmesi önce).
