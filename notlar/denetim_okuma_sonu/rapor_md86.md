# Denetim raporu — md. 86 uygulaması (12:39 / 12:41 ana kol tatvîlsiz proje kodlaması)

Denetçi, 2026-12-08. Dal `md86-uygulama` (4337dac metin_tarihci, 83456db korpus_dilbilimci); taban `main` e975e03. Düzeltme ve commit yapılmadı.
Karar: KARARLAR md. 86 ("(b) Proje kodlamasına çevir") ve md. 87 (a) teyidi ("(b) Kendi kodlamamız").
Bağımsız betikler: `/tmp/claude-0/-home-claude-claude-kuran-okuma/f5b7e83c-1418-591d-bc93-87350bc863f4/scratchpad/denetim/m86.py` (ve `b1.py` kuralları).
İki taban `git archive` ile depo dışına çıkarıldı (`…/denetim/md86/eski`, `…/md86/yeni`). Bütün koşular `PYTHONHASHSEED=0 python3 -B`.

**Hüküm: GEÇER.** K bulgusu yok. Bir C, üç N.

## Doğrulananlar (ölçüm)
1. **Metin farkı.** Bağımsız kurulumda `metin_taban.py` kullanılmadı; metin veri ile `metin_duzeltme.json`'dan elle kuruldu.
   - Eski ana ile yeni ana yalnız **12:39 ve 12:41**'de farklı. Her ikisinde de yalnız **1. token** değişiyor ve `eski_token.replace(U+0640, "") == yeni_token`.
     Öteki tokenlar aynı.
   - Yeni token: `064A 064E 0670 0635 064E 0670 062D 0650 0628 064E 0649 0650`.
   - Ana kolda U+0640 U+0670 dizisi **0** kez geçiyor. Ana koldaki 495 U+0640'ın hepsi U+0654'ten önce: ar_saf'taki 493'e 8:1 ve 76:1'in ـٔ'si ekleniyor.
   - **Kodlama tutarlılığı.** ar_saf'taki bütün صحب + U+0670 tokenları (أَصْحَٰب, صَٰحِبَة, لِصَٰحِبِهِۦ, تُصَٰحِبْنِى; 80 yer) şu dizilerden birini kullanıyor:
     `0635 064E 0670 062D` (fâil kalıbı) ya da `0635 0652 062D 064E 0670` (أَفْعَال kalıbı). Hiçbirinde tatvîl yok.
     Yeni tokendaki `0635 064E 0670 062D` dizisi ve nidâ ön eki `064A 064E 0670` ar_saf'ta var. Kodlama tutarlı.
2. **SHA'lar** (bağımsız yeniden üretim):
   - Birleşik metin: ana **9d071b4b…** (eski 99c44a8e…), dişli 4e94bccf… (aynı).
   - Akışlar (donmuş `aile3_taban` işlevleriyle):
     - ana rasm-2 abd31f92…, iskelet 32e89655… (**aynı**; eski ana da aynı SHA'ları veriyor)
     - dişli 7b7ac07a… / 7cdfcfd4… (aynı)
     - ham kol 3821491d… / 9bc5c619… (aynı)
   - `metin_duzeltme.json` dosya SHA'sı **600b4860…**.
   - `aile3_parmak_2.json`'daki 5 dosya SHA'sı ve `taban_kunyesi.json`'daki dosya SHA'ları (veri, morph, metin_duzeltme, yükleyici) gerçek dosyalarla eşit.
   - K2 kayıtlarında `yeni_sha256`, `yeni_token_kod` ve `yeni_metin`'in 1. tokenı tutarlı. `tanik_token` eksi U+0640 = `yeni_token`.
3. `git diff e975e03..md86-uygulama -- veri/ tablolar/aile3_parmak.json tablolar/aile3_donusum.json betikler/aile3_taban.py betikler/metin_taban.py` **boş**.
4. `metin_taban.py --denetim` (yeni kopya, `cwd=/tmp`): **rc 0**, "SONUÇ: GEÇER (13 / 13 evet)". (ii) satırı "ATLANDI (ii) Tanzil 1.1 dosyası yok".
   Künye `duzeltme_katmani.denetim` alanında bu doğru beyan edilmiş: "(ii) Tanzil bölümü bu makinede ATLANDI … Tanzil dosyalı makinede yeniden koşulmalı".
   (ii) bölümü yalnız rasm-2 karşılaştırıyor. Ana kolun rasm-2 SHA'sı değişmediği için Tanzil dosyalı makinede de geçmesi beklenir.
5. **hepsi.py.** Eski (e975e03) ve yeni kopyada `cwd=/` ile ayrı çıktı dizinlerine koştum.
   - `diff -rq`: yalnız `md83_etki.json` farklı, yeni SHA **094f9d52…**. Öteki 16 dosya aynı.
   - Konsolda yalnız 3 satır değişiyor: ana birleşik SHA, ana fHz_ort 89 → 88 ve md83_etki SHA'sı. README ve rapor bu koşuyla tutarlı.
   - Rapordaki ayrım doğru. Ritim ailesi eski girdiye (dişli ar_saf) göre 12:39 / 12:41'de değişiyor, eski ana ↔ yeni ana arasında değişmiyor.
     Her iki ayette 3 dişsiz kodlama aynı ritim_kod'u veriyor (43 / 85 birim), dişli biçim 44 / 86 birim.
   - Rapordaki öteki iddialar da tutuyor:
     - Dişli girdiye göre harf, bits, p0110, sesli, fHz, ebced ve mod19 değişiyor.
     - fHz_ort'ta değişmeyen sûreler 1–12, 16, 18, 20–22, 25–30, 33, 37, 39.
     - `0635 064E 0670` ve `064A 064E 0670 0635` dizileri ar_saf'ta var.
6. **metin_duzeltme.json yapısal diff'i.** Değişen alanlar tam olarak `md86_uygula.py`'nin beyan ettikleri:
   - `surum`, `tarih`, `kararlar` (+ md. 86, md. 87a)
   - K2 kuralının `md`, `ad`, `tanim` ve `kodlama_notu` alanları
   - iki K2 kaydının `md`, `yeni_metin`, `yeni_sha256`, `yeni_token`, `yeni_token_kod` ve `kaynak` alanları; ek olarak `tanik_token` ve `tanik_token_kod` eklenmiş.
   K1 kayıtları, `tanik`, `taban`, `bilinen_sinirlar` ve `kollar.disli` değişmemiş.
7. `cd tablolar && python ../betikler/turkce_denetim.py` → **0** (6236 ayet).
   `anahtar_denetim` (yeni ↔ eski kopya): isabet sayısı aynı (121). `betikler/onarim_md86/` yeni isabet getirmiyor.

## Bulgular
- **C-1 (eksik beyan).** `metin_duzeltme.json` K2 `kodlama_notu` şöyle diyor: "kod noktası sayan ölçüler (harf, bits) 12:39 / 12:41'de surum 1'e göre değişir".
  Ölçüm (eski ana → yeni ana) farklı: **harf, bits, sesli ve fHz** değişiyor; p0110, ebced, mod19 ve ritim ailesi değişmiyor.
  **Düzeltme:** "(harf, bits ve bunlardan türeyen sesli, fHz)" yazılsın. (KARARLAR md. 86'daki aynı ifade kullanıcı sözüyle kayıtlı; ona dokunulmaz, tablo notu düzeltilir.)
- **N-1.** `--denetim` (ii) yalnız rasm-2 sınıyor. Yeni `tanik_token` alanının Tanzil 1.1'in 1. tokenıyla kod noktası düzeyinde aynı olduğunu hiçbir denetim sınamıyor;
  bu bu makinede yapılamaz da. Tanzil dosyalı makinede yapılacak koşuya `tanik_token == Tanzil[12:39 / 12:41].split()[0]` sınaması eklenmesi önerilir.
  Künye yeniden koşu borcunu yazıyor; `YAPILACAKLAR`'a da girmeli.
- **N-2.** `betikler/onarim_md86/md86_uygula.py` tek seferlik bir betik. Yeniden koşulursa "2 tatvîl" assert'inde durur ve hiçbir şey yazmaz. Bu güvenli, ama docstring'de "yalnız bir kez koşulur" diye belirtilmeli.
- **N-3.** "md. 87a" atfı, KARARLAR'daki md. 87'nin (a) alt maddesine gidiyor. Okunabilir; ancak numaralı alt madde biçimi ("87a") KARARLAR'da yazılı değil.

## Commit şartı
K bulgusu yok; commit edilebilir. C-1 tek satırlık bir tablo notu düzeltmesi; istenirse commit'ten önce yapılsın (yapılırsa `metin_duzeltme.json` SHA'sı değişir ve parmak_2, künye, README zinciri yenilenir).
Bu yüzden C-1'in, Tanzil dosyalı makinedeki yeniden koşuyla (N-1) birlikte ayrı bir küçük onarımda yapılması daha az zahmetli olur.
