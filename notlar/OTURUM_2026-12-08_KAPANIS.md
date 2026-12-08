# Mercek Oturum 21 — kapanış (2026-12-08): Okuma 2 şeması (Evre 1), karar kuyruğu, kör okuyucu API yolu, kural özeti

**Oturum adı kuralı (kullanıcı, 2026-12-08: "bu başlıkta açacağımız tüm oturumlara tek bir isim ve devamı verelim, başlıklar kafa karıştırıcı oluyor"):**
bütün oturumlar (sabah görevi dahil) **"Mercek Oturum NN"** adını taşır. NN, `notlar/OTURUM_NO.txt`'teki sayının bir fazlasıdır; oturum başında sayı artırılıp hemen
commit + push edilir (çakışmayı önlemek için), sohbet başlığı da bu ada çevrilir. Kapanış notu dosya adı tarihli kalır, başlık satırı "Mercek Oturum NN" ile başlar.
Bu oturum **21** (önceki 20 kapanış notu sayıldı); sıradaki **22**.

Önceki kapanış: `notlar/OTURUM_2026-12-07_3_KAPANIS.md` (Ek 1, Ek 2). Bu oturumun ilk kısmı oradadır (md. 75–86).
**İş bölümü (kullanıcı, 2026-12-08: "sabah kararları hep o oturum ve demında olmalı"; "biz buradan kendi gündemimize devam edeceğiz"):** bu oturum karar sormadı,
karar adaylarını `notlar/KUYRUK_okuma2.md`'ye yazdı. md. 87–90 sabah oturumunundur. Bu oturumun tek maddesi **md. 91** (oturum adı; sabah = Okuma 2 karar hattı;
**kripto hattının kararları o oturumda doğrudan sorulur**, kullanıcı: "kripto için cevabım a"). Sıradaki madde: **92** (yazmadan önce `git pull` ile denetle).
Temsilci onayı: bu oturumun bu kısmında verilmedi.

## Yapılan
1. **Okuma 2 şeması (Evre 1), ekip masası tur 2–5** (`notlar/ekip_masasi/okuma2_tur{2..5}/`) → `notlar/ONKAYIT_okuma2_sema_taslak.md` **TASLAK 1.0, dondurulmadı** (49dcc14).
2. **Karar kuyruğu** `notlar/KUYRUK_okuma2.md`: Q-1…Q-33, önerilen sabah sırası (sabah 1–12 + koşullu Q-27 zinciri). Bu kısımda eklenenler:
   - Q-30 ekip görüşü (5 uzman; ortak zemin: `dis_arac` etiketi silinmez, onay ayrı alanda) + **atıf düzeltmesi**: "birincil olmaz" md. 84b'de yönetici okumasıdır, kullanıcının sözü değil (denetçi bulgusu) (55bc2a0).
   - Q-29 uygulanabilir üç yol + yol (2) denemesi (aşağıda) · Q-31 tekrar sayısı (matematikçi, R = 3) · Q-32 kural özeti örnek sapması · Q-33 eksik değer tanımları.
3. **Q-29 yol (2) — API ile belleksiz kör okuyucu, deneme (kullanıcı: "q29 2 . yolu deneyelim"; karar değil):** `betikler/kor/kor_api.py` (c0e5bca, db20b6b; yalnız
   stdlib; `dogrulama` ve `oku` modları). Kullanıcının bilgisayarında, kendi anahtarıyla koşuldu; 4 geçmişsiz soru, bağlam boş / sûre bilinmiyor / ilk cümle "boş" /
   kanarya hayır. Kayıt `ciktilar/kor/dogrulama_2026-12-08.json`; 4 `gonderilen_sha256` yönetici tarafından yeniden hesaplandı, 4/4 eşleşti (05849f0).
4. **Kural özeti TASLAK 0** (dilbilimci; denetçi 1. ve 2. tur KALIR, 3. tur **GEÇER**): `notlar/okuma2/kural_ozeti_ic_TASLAK0.md` + `kural_ozeti_paket_TASLAK0.md`
   (711 sözcük; 37 taraması 3 turda 0; 11 Q yer tutucusu). **Kullanıcı onayı bekliyor** (Q-32, Q-33); onaydan önce `girdi_sha`'ya ve pakete girmez (9a2e11d).

## Dersler
- **API anahtarı sohbete yapıştırılırsa:** yönetici kullanmaz; iptal önerilir (kullanıcı iptal etti). Anahtar yalnız kullanıcının kendi terminalinde tanımlanır.
- `claude-opus-5-5` `temperature` kabul etmiyor (API 400) → tekrarlar deterministik değil; tekrar sayısı ön-kayıtta (Q-31).
- Ajan sonuçları ve kuyruk yazımı: kullanıcı sözü ile yönetici yorumu ayrı gösterilmeli (Q-30 atıf hatası).
- Dilbilimci istenmeyen değişiklik yaptı (14:22 / 2:30 çıkarıldı) → sapma notu + kuyruğa karar; sessizce kabul edilmez.
- Kural özeti paketi iç sürümden betikle türetiliyor: iç sürüme köşeli parantez dışı not yazılırsa pakete sızar (denetçi 3. tur).
- Ajanlarda `git pull --rebase` hatası → `git fetch origin && git merge --ff-only origin/main`.

## Bekleyen (sırayla)
1. **Sabah oturumu kararları:** kuyruk sırası (sabah 1 → 12; Q-31 Q-29 ile, Q-32 + Q-33 Seviye 2 paketi).
2. **Kör "hangi sûre?" sınaması** (kural özeti paket sürümü, API yolu ile; 37'yi görmemiş okuyucu; Kur'an metni yok) — `kor_api.py`'ye bir mod ya da ayrı talimat; kullanıcı koşar.
3. **`anahtar_denetim` tabanı yenileme** (Seviye 1, temsilci; denetçi: 177 satır fark, taban bayat).
4. **Şema §8 betikleri:** `okuma2_girdi.py`, şema doğrulayıcı, şablon, tetikleyiciler + NFC testleri, örneklem çekici, uyum hesaplayıcı, keşif günlüğü zincir denetçisi,
   `karsilastirma_denetim.py`, `kural_ozeti_denetim.py`, sızıntı enjeksiyon testi, yalıtım denemesi; `konkordans_disi` üst sınırı (matematikçi); kozmolog KR4 yanıtı.
5. Q kararlarından sonra: kural özeti son sürümü, taslak 1.x, dondurma (Seviye 3).

## Yeni oturum için (Mercek Oturum 22)
`notlar/OTURUM_NO.txt`'i 22 yap, commit + push, sohbet başlığını "Mercek Oturum 22" yap. Sonra bu not, `notlar/KUYRUK_okuma2.md` başı (sabah sırası),
`notlar/ONKAYIT_okuma2_sema_taslak.md` §5, §8, §11. Sabah oturumu açıksa kararlar orada; bu hattaki iş: bekleyenler 2–4.
Kullanıcı yeni oturumda ayrıca **kriptolog hattına** dönecek: Aile 3 Aşama 1 ön-kaydı (yalnız T3, md. 78; `notlar/AILE3_ASAMA0_rapor.md`, md. 71–79,
`notlar/OTURUM_2026-12-07_2_KAPANIS.md`, `notlar/OTURUM_2026-12-07_3_KAPANIS.md`); K-4 / K-5 ertelendi; ELS açılmadı. Bu hattın kararları o oturumda sorulur (md. 91c).
Ön-kayıt kotası: açık ön-kayıt en çok 2 (Okuma 2 şeması 1).
