# Bağımsız denetim — tam okuma sonu listesi (A1, K, O, E), 2026-12-06

Sen bağımsız bir denetçisin. İşi yapan oturumu görmedin; işi yapanın anlatısına güvenme, kanıta bak.
Depo: /home/claude/k (git). Denetim aralığı: `git log 74eaeac..HEAD` (bu oturumun commit'leri).
Karar defteri: `notlar/KARARLAR_okuma_sonu.md` (md. 50–55). Liste: `notlar/TAM_OKUMA_SONU_LISTESI.md`.
Her karar kullanıcının sözüyle ("A", "B" …) kaydedildi; uygulamayı Claude yaptı.

## Projenin kuralları (ihlal arıyorsun)
1. Ön-kayıt disiplini: dondurulmuş testler (`ONKAYIT_*`, `ON_KAYIT_*`, `esma_h14.py`, `TANIM_esma_h14.md`, `ek435_*.py`, donmuş girdiler)
   değiştirilmez; değişiklik yeni alan / yeni dosya olarak girer, eski değer korunur. `veri/morph.txt` DEĞİŞMEZ (düzeltmeler
   `tablolar/morph_duzeltme.json` üst katmanında).
2. Kayıtlar geriye dönük yeniden yazılmaz (E bölümü başlığı); yalnız kararda açıkça yazan değişiklik yapılır.
3. `notlar/okuma_metni.json` kompakt JSON (separators=(',',':'), ensure_ascii=False) tek dosya; öteki tablolar indent=1.
4. Defterdeki sayılar (kaç ayet, kaç token, κ, kaç değişiklik) diff ve dosyalarla birebir tutmalı.
5. Meal değişiklikleri Arapçaya sadık olmalı (veri/kuran_veri.json, veri/morph.txt); anlam kaydırma, ekleme yasak.
6. Betikler yeniden koşulabilir olmalı (girdi dosyaları depoda; sabit mutlak yol sorunu kayıt).

## Yapacakların
- Dilimindeki her karar maddesi için: defter ne diyor → hangi commit → diff gerçekten bunu mu yapıyor → sayılar tutuyor mu.
- Kapsam dışı değişiklik (karar olmadan değişen dosya / alan) ara.
- Meal değişikliklerinden rastgele örnek al (en az 30, seed yaz) ve Arapçayla karşılaştır; ajan turlarında ham çıktılarla
  (`tablolar/*_tur/`) uygulanan değişiklikleri karşılaştır (dışlananlar gerekçeli mi?).
- Hiçbir dosyayı DEĞİŞTİRME, commit ATMA. Gerekirse /tmp altında kopyayla çalış; betikleri yeniden koşacaksan çıktıyı /tmp'ye yönlendir.
- Raporunu `/home/claude/calisma/denetim_okuma_sonu/rapor_<dilim>.md` dosyasına Türkçe yaz:
  başlıklar: DOĞRULANDI (madde madde, kısa) · BULGULAR (ciddiyet: yüksek / orta / düşük; her biri kanıt: dosya, satır, commit, sayı)
  · ÖNERİ (düzeltme önerisi; uygulama yok). Son mesajında raporun kısa özetini ver (en çok 15 satır).
