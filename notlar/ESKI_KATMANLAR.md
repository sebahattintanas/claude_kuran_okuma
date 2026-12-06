# Eski kayıt katmanları — dizin (E5, KARARLAR md. 55l)

Bu katmanlar arşivdir: yeniden yazılmaz, silinmez. Bu dosya yalnız nerede ne olduğunu söyler.

## 1. Aralık anahtarlı mercek notları
- Yer: `notlar/mercek_kayit.json`, sûre anahtarı altında `"S:a-b"` biçiminde 24 not (sûre 2–8).
- Sorun: ayet bazlı araçlar bu anahtarları görmez.
- Çözüm: `tablolar/mercek_aralik_indeks.json` (betik `betikler/e5_aralik_indeks.py`):
  `ayet` → o ayeti kapsayan aralık anahtarları (58 ayet); `aralik` → notun kaynak yolu ve metni.
  Kaynak dosya değişmez; indeks kaynaktan her zaman yeniden üretilebilir.

## 2. `_eski_ozet` (okuma_metni.json, sûre 2–8)
- Sıkıştırılmış dönemin blok özetleri (anahtar: ayet aralığı → özet metni).
- Kapanışta aynen buraya taşındı; silinen 0 (sûre 2 kapanış kararı, 2026-11-08; emsal `betikler/al_imran_kayit.py`, `betikler/araf_kapanis.py`).

## 3. Sûre kapanış anahtarları — adlandırma farkları
- Sûre 2–8 ve 33–114: `_bilanco_sure` (ölçüm özeti) + `_kapanis_notu` (metin).
- Sûre 8: ek olarak `_kapanis` — ölçüm özeti (kelime, ayet, eksen, Allah sessizliği, esmâ, söz edimi). İçerik bakımından `_bilanco_sure`'nin eski adlı eşi; ad değiştirilmedi.
- Sûre 9–22 ve 25: yalnız `_kapanis` (sözlük; ölçüm ve kapanış gözlemleri birlikte, alanları sûreden sûreye değişir); `_bilanco_sure` ve `_kapanis_notu` yok. Okuyan araç sûre dönemine göre anahtar seçmeli.
- Sûre 23 ve 24: hiçbir kapanış anahtarı yok (yalnız `_makro`, `_mercek_atlama_notu`; 24'te ayrıca `_blok_bolme_notu`). (Denetim düzeltmesi, md. 55o.)
- Sûre 26–32: kapanış anahtarı yok; `_mercek_atlama_notu` (21–32), `_makro_*` (27) bu döneme özgü.

## 4. `_sikistirilmis_eski`
- okuma_metni.json'da yok; ama `notlar/mercek_kayit.json`'da CANLI bir katman: sûre 2–8 altında 293 not (ör. 2:115, 3:48, 4:15, 5:28,
  6:21, 7:34, 8:32). Blok betikleri (`betikler/blok_*.py`) `MK[...].setdefault('_sikistirilmis_eski', …)` ile yazıyor; iskele
  betiklerinde (`yamalar/iskele_2..8.py`) de adı geçer. (İlk sürümdeki "yalnız iskele betiklerinde" ifadesi yanlıştı — denetim, md. 55o.)
