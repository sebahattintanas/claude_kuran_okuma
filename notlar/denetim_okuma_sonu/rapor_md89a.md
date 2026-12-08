# Denetim raporu — md. 89a uygulaması (i'râb kesin 246 kayıt → `morph_duzeltme.json`)

Denetçi, 2026-12-08. Dal `md89-uygulama` (188b854), taban `main` 868f56a. Düzeltme ve commit yapılmadı.
Karar: KARARLAR md. 89 (a), kullanıcı: "(a) 246 kesin işlensin". Kapsam dışı: `notlar/HARF_TANIMI_taslak.md`.
Bağımsız betik: `/tmp/claude-0/-home-claude-claude-kuran-okuma/f5b7e83c-1418-591d-bc93-87350bc863f4/scratchpad/denetim/md89/c89.py`.
Bu betik `irab_uygula.py`'yi, `k3_olcum`'u ve `uret.py`'yi kullanmıyor. Koşular `PYTHONHASHSEED=0 python3 -B`.

**Hüküm: GEÇER.** K bulgusu yok. Bir C, iki N.

## Doğrulananlar (ölçüm)
1. **Küme eşitliği.**
   - Eklenen 246 kaydın `token` kümesi = `irab_tarama_oneri.json`'daki kesin 246 `morph_adres` (tam eşitlik). Kayıtlar benzersiz.
   - Tartışmalı 9 adresle kesişim 0, eski 30 kayıtla kesişim 0.
   - Eski 30 kayıt nesne olarak aynı. `git diff 868f56a..md89-uygulama -- tablolar/morph_duzeltme.json` yalnız 3 satır siliyor: `_meta.tarih`, `_meta.kayit` ve `_meta.ek`.
     `ek` satırı değeri aynı kalıp yalnız sonuna virgül aldığı için silinmiş görünüyor. Öteki değişikliklerin hepsi ekleme; 30 kaydın satırlarına dokunulmamış.
   - Dosya SHA'ları: eski **67fb51c6…** (868f56a), yeni **06577655…**. Betik bea7fca4…, belgeyle aynı.
2. **Kayıt içeriği.** Her kayıtta:
   - `bicim` ve `etiket`, morph.txt'teki ham satırla birebir aynı.
   - `cikar`, etikette tam bir kez geçiyor; hem ham alt dizgi olarak hem `|`-sınırlı olarak.
   - Uygulandıktan sonra hal = önerilen. Etiketin hal dışındaki alanları değişmiyor, `cikar` = `|` + mevcut hal.
   - Geçişler: **GEN→ACC 205** (968: 162, 1038: 43), **ACC→GEN 40**, **NOM→ACC 1**.
   - Kural dağılımı (R6 180, R4 29, R2 29, R5 8), 221 ayet ve 43 sûre belgeyle aynı.
3. **Bağımsız yükleyici** (ham morph + 276 kaydı "etiket eşitse, `cikar` bir kez geçiyorsa `replace`" kuralıyla uyguladım):
   - 276 / 276 kayıt uygulandı.
   - Ham morph'a göre değişen token kümesi = **30 eski + 246 yeni adres**, tam eşitlik.
   - Hiçbir tokenda biçim ya da POS değişmedi.
4. `git diff 868f56a..md89-uygulama -- veri/` **boş**. `veri/morph.txt` SHA'sı **742bfac5…**.
   `irab_uygula.py --dogrula` depo dışı bir kopyada koşuldu: rc 0, "DOĞRULAMA GEÇTİ". Depo `git status` temiz.
5. **Rapordaki iddialar:**
   - `aktor.py`, `aktor2.py` ve `defter2.py` `morph_duzeltme`'yi okumuyor; aktor2 ve defter2 ham `morph.txt`'i cwd'ye göre açıyor. **Doğru.**
   - `tablolar/k3_parmak.json` sat. 23'te eski SHA (67fb51c6…) duruyor. `k3_olcum.py` sat. 162'deki `sys.exit('HATA: SHA uyuşmuyor …')` yüzünden K3 yeniden üretimi artık durur. **Doğru.**
   - `o7_morph_duzeltme.py`, `K` listesini yalnız kendi içindeki 30 `ekle()` çağrısıyla kuruyor ve dosyanın tamamını `json.dump` ile yeniden yazıyor.
     Yeniden koşulursa 246 kaydı **siler** ve `_meta.ek_md89a`'yı da kaybeder. **Doğru.**
   - `sunum/okuyucu/uret.py` katmanı uyguluyor (sat. 115, 454). Site yeniden üretilmeli; iddia doğru.
6. **Tohumlu örneklemim** (`random.Random(20261210).sample`, eklenen 246 kayıttan 10; bağlam morph'tan okundu). **10 / 10 doğru:**
   - 32:13 لَأَمْلَأَنَّ جَهَنَّمَ ACC (mef'ûl)
   - 45:17 وَءَاتَيْنَٰهُم بَيِّنَٰتٍ ACC (2. mef'ûl)
   - 28:59 يَتْلُوا۟ عَلَيْهِمْ ءَايَٰتِنَا ACC
   - 39:42 إِنَّ فِى ذَٰلِكَ لَءَايَٰتٍ ACC (inne'nin muahhar ismi)
   - 38:29 لِّيَدَّبَّرُوٓا۟ ءَايَٰتِهِۦ ACC
   - 24:58 يُبَيِّنُ ٱللَّهُ لَكُمُ ٱلْءَايَٰتِ ACC
   - 14:29 دَارَ ٱلْبَوَارِ جَهَنَّمَ ACC (bedel ya da iştiğal)
   - 16:57 وَيَجْعَلُونَ لِلَّهِ ٱلْبَنَٰتِ ACC
   - 33:50:21 وَبَنَاتِ خَالِكَ ACC (أَزْوَٰجَكَ'e atıf)
   - 29:7 وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ ACC

   Önceki iki denetim örneklemiyle (rapor_evre0 ve rapor_evre0_BC_2) birlikte kesin vakalarda 40 / 40.
7. `cd tablolar && python ../betikler/turkce_denetim.py` → **0** (6236 ayet).

## Bulgular
- **C-1 (araç riski, açık iş).** `o7_morph_duzeltme.py` hâlâ yazıcı ve hiçbir korumaya sahip değil. Rapor ve `_meta.ek_md89a` uyarıyı yazmış, ama yanlış bir yeniden koşu 246 kaydı sessizce siler.
  Seviye 1 araç onarımı önerilir: o7'nin başına "dosyada `ek_md89a` varsa DUR" assert'i eklensin ya da o7 salt okur kipine alınsın.
  Commit'i engellemez; YAPILACAKLAR'a girmeli.
- **N-1.** K3 sonucu 30 kayıtlık katmanla (67fb51c6…) alındı. Bu artık yalnız git geçmişinden yeniden üretilebilir. Rapor §4 A'daki KARARLAR notu önerisi yerinde.
- **N-2.** aktor ve defter i'râb / rol alanları katmanı okumuyor. 72 (ayet, özel ad) rol çifti ve 221 ayetin i'râb sayımı bu dosyalarda eski kalıyor.
  Bu iş ayrı bir karar konusu (rapor §4 D). Okuma 2'de bu alanlar kullanılmadan önce çözülmeli.

## Commit şartı
K bulgusu yok; commit edilebilir.

## C-1 kapanış teyidi (denetçi, 2026-12-08, Mercek Oturum 23) — GEÇER
1. `git diff -- betikler/o7_morph_duzeltme.py`: numstat 7 / 0; yalnız `json.dump` öncesi 2 yorum + koruma (30'dan fazla kayıt ya da `_meta.ek_md89a` varsa `SystemExit`).
2. `git archive HEAD` kopyasında yeni o7: "DUR", rc 1; `morph_duzeltme.json` SHA f0ab7100… değişmedi.
3. 868f56a'daki 30 kayıtlı dosyayla kopyada: betik eskisi gibi yazdı, rc 0; çıktı eski dosyayla bayt bayt aynı (67fb51c6…). Dosya yoksa koruma devreye girmez.
Yeni `o7_morph_duzeltme.py` SHA256 b711a6867579428f24d9445d8ab3c9240823bead80692fcdd9dc1c6a29d9692d; `morph_duzeltme.json` f0ab71003bf76d2a8d7d359f1a433d2e257c87819714c832664c824ae459c7b8 (değişmedi).
