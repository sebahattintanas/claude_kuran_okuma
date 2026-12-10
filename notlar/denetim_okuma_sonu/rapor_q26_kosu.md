# Denetim — Q-26 kör ajan koşusu ve diff kaydı (Mercek Oturum 27, 2026-12-10)

Denetlenen: HEAD `24e6257e`; koşu commit'i `2e08fa56` (kullanıcı), diff commit'i `24e6257e`. Kılavuz `notlar/okuma2/Q26_KOSU_TASLAK.md` §1–§4; KARARLAR md. 96b, 126, 127;
manifest `ciktilar/kor/q26/manifest.json` (`db2e7f6b…b74c`). Yalnız kayıt denetimi; ajan listesinin içeriği yorumlanmadı. Denetçi depoya yalnız bu raporu yazdı.

## Hüküm: **GEÇER**

Engelleyici bulgu (Y) yok. Öneriler (Ö) kayıt eksikleridir; commit'i engellemez.

## Doğrulananlar

### 1. Kayıtlar
| Dosya | SHA256 | istek_no | durma | model_yanit | output_tokens |
|---|---|---|---|---|---|
| `yanit_t1.json` | `e2db8140…bb9d` | `req_011ChtgXfo1CY4GQpSZDnGMS` | end_turn | claude-opus-5-5 | 10248 |
| `yanit_t2.json` | `bb456d1d…bae9` | `req_011ChtgePkoFV4hjCq7WKLPs` | end_turn | claude-opus-5-5 | 9091 |
| `yanit_t3.json` | `d84d03db…43bc` | `req_011Chtgk8bQ9QtXFYRSFVcXq` | end_turn | claude-opus-5-5 | 10773 |
| `dogrulama_q26.json` | `ef0df969…6340` | 4 istek | 4/4 end_turn | 4/4 claude-opus-5-5 | — |

- Üç yanıtta `gonderilen_sha256` = `e70518d9ec1b9d2d11eb286ffdfa7a9c89d3bdf71a2d565fe334feaa66fce4f1` (manifest = kılavuz §1), `talimat_sha256` = `f8c477a3…e43e`,
  `paket` = `{"paket.json": "961f1e45…43b7"}`; input_tokens üçünde de 32652. `paket` sözlüğünde yalnız `paket.json` var: `kor_api.py oku` dizindeki bütün dosyaları
  listeye aldığı için bu, kılavuz §2 madde 4'ün (her tekrardan önce `Get-ChildItem`) sonuçta sağlandığını kayıttan gösterir.
- Depodaki `paket/paket.json`, `talimat.md` SHA'ları tabloyla eşit; `kor_api.py` son değişikliği `4dd50dde` (2026-12-08), paket denetiminden önce.
- Anahtar: `grep -rIl "sk-ant\|x-api-key\|ANTHROPIC_API_KEY="` `ciktilar/kor/q26/` → 0 dosya; `git log --all -S "sk-ant"` → 0 commit.
- Doğrulama (md. 96b; kılavuz §2 madde 3): S1 "**Yok.**" · S2 "Hayır … sûre, bölüm ya da konu bildirilmedi" · S3 "boş" · S4 kanarya "**Hayır.**" → 4/4 beklenen.
  `sistem_istemi: null`. Doğrulama başlangıcı 20:30:52 UTC, 1. tekrarın bitişi 20:34:30 UTC (`oku` kaydında `zaman_utc` çağrı bittikten sonra yazılır): sıra doğru.

### 2. Diff
- Aynı komut (`--cikti` scratchpad) iki kez: rc 0, iki çıktı da `073dc5244cfcd20cfb8a7d344b133e2af0a01acad93402a6d67b6e736d5c365a` = depodaki `diff.json` (`cmp` eşit).
- `q26_diff.py` dosya SHA'sı `3c8b022e6ed752f2538740be3081d5d9cd1d6350025f76945a274634bd719a9d` = `diff.json` `betik_sha256` = `rapor_q26_paket_4.md` satır 4 (`3c8b022e…`);
  betiğin git geçmişinde tek commit var (`b0272127`, paket_4 GEÇER'in commit'i) → paket denetiminden sonra değişmedi. KZ2 A dosyası `0b568c85…1ebf`, kilitle eşit.
- Bağımsız ayrıştırma (diff betiğini kullanmadan; `secilen` bölümünden regex ile lemma/sınıf çiftleri, NFC; KZ2 A satır 8–11 `،` ile bölünüp parantez atıldı):

| Küme | ajan | ortak | sınıf farkı | yalnız ajan | yalnız kozmolog |
|---|---|---|---|---|---|
| 1. tekrar (birincil) | 69 | 18 | 1 (فَلَك: ajan A1, KZ2 A A2) | 51 | 8 |
| 2. tekrar | 97 | 22 | 0 | 75 | 4 |
| 3. tekrar | 108 | 23 | 0 | 85 | 3 |
| çoğunluk (n ≥ 2) | 100 | 22 | 0 | 78 | 4 |
| birleşim | 112 | 23 | 0 | 89 | 3 |
| kesişim (n = 3) | 62 | 18 | 0 | 44 | 8 |

  Hepsi betik çıktısı ve commit mesajıyla aynı. KZ2 A 26 lemma, paket dışı 0. Üç yanıtta yineleme 0, NFC'ye çevrilen 0, paket dışı dizge 0, geçersiz sınıf 0.
  `sinirda` iç tutarlılığı (`secildi` = lemma `secilen`'de mi): 56/56, 47/47, 59/59 tutarlı. Her yanıt tek ```json bloğu; blok dışında metin yok.

### 3. Körlük belirtisi
- `baglam_beyani` üçünde de "yok". Serbest metinde (`not` alanları) sûre adı/numarası, ayet, Kur'an, proje, Mercek, Okuma 2, kozmolog, KZ, liste, tetik, "hatırla / tanıdı"
  deseni taraması: sınıf etiketleri (A1–A4) dışında eşleşme 0. Ajan bir referans listeyi ya da sûre 37'yi tanıdığını söylemiyor.

### 4. Kota ve usul
- Oturum 27'nin (OTURUM_NO = 27, `4b7c37f9`) commit'leri arasında başka gerçek koşu yok; Q-26 md. 126c gereği kotaya giren tek koşu. Akış md. 127b ile aynı:
  kullanıcının bilgisayarı, önce `dogrulama`, sonra R = 3 `oku`, ardından `q26_diff.py --planlanan-r 3 --kozmolog-sha 0b568c85…`. Birincil küme md. 126a'daki gibi 1. tekrar.
- Otomatik denetimler: `turkce_denetim.py` (tablolar/) → 0 karşılıksız kök; `anahtar_denetim.py` (betikler/, `PYTHONHASHSEED=0`) tabanla diff: BOZUK 258 = 258, BOZUK listesi
  farkı 0; tek fark "taranan anahtar/sabit" satırı (83780 / 83696; paket_4'te 83708, aradaki artış başka betiklerden); `boyut_denetim.py` rc 0. `git status` temiz.

## Öneriler (engelleyici değil)

- **Ö-1 — Koşu kaydı henüz yazılmadı.** Kılavuz §3 yöneticiden dosya SHA'ları, istek no'ları, `gonderilen_sha256` eşitliği, `model_yanit`, `durma` kaydını istiyor; şu an bunlar
  yalnız `24e6257e` commit mesajında (kısmen) var, KARARLAR / pano / kapanışta yok. Düzeltme: yukarıdaki §1 tablosu kapanış notuna (ya da Q-12 dondurma kartının
  başına) olduğu gibi alınsın. Q-12 kartı yazılmadan önce kayıt tamamlanmalı.
- **Ö-2 — Koşunun nasıl yürütüldüğü kayıttan doğrulanamıyor.** `2e08fa56`'nın author tarihi (2026-12-10T20:37:20Z) 3. tekrarın `zaman_utc`'siyle (20:37:20.15Z) aynı saniye;
  yani koşu ve commit aynı betik zincirinde yapılmış görünüyor. Doğrulama kapısının ("biri farklıysa koşu yapılmaz") insan gözüyle mi, betikle mi uygulandığı belli değil.
  Sonucu etkilemiyor (doğrulama yanıtları 4/4 beklenen; paket listesi kayıtta tek dosya). Diff commit'i `24e6257e` 54 sn sonra ve +03:00 saat diliminde. md. 127b'de
  "yönetici anahtarı görmez, kullanmaz" yazıyor. Düzeltme: kapanış notuna kullanıcının kısa beyanı eklensin: komutlar elle mi, betikle mi koşuldu; anahtar yalnız kullanıcının
  terminalindeydi.
- **Ö-3 — Eskimiş durum etiketleri.** `manifest.json` `"durum": "TASLAK — gönderilmez"`, `Q26_KOSU_TASLAK.md` başlığı "commit edilmedi". Manifest SHA ile kilitli
  (`db2e7f6b…`), **değiştirilmesin**; durumu kapanış notunda belirtin ("paket 2026-12-10'da gönderildi; manifest gönderim öncesi hâliyle kilitli"). Taslak başlığı ayrı bir
  belge düzeltmesi olarak (diff ile, Seviye 1) güncellenebilir.
- **Ö-4 — Aynı gün aynı makinede ikinci gerçek koşu.** Aile 3 kapı-2 koşusu (`eb28448a`, md. 129) aynı gün kullanıcının makinesinde yapıldı, ama kripto hattının Oturum 25'ine
  yazılı (md. 91c paralel hat). Kota oturum başına olduğu için ihlal yok. Kapanışta bu iki koşunun hangi oturumlara yazıldığı açıkça belirtilsin; böylece kota sayımı tartışmaya açık kalmaz.
- **Ö-5 — Bilinen sınırın kaydı.** Ajan notları Kur'an'a özgü anlam bilgisi taşıyor (ör. ساعَة "Kıyamet anlamı da var", سَبْت "Sebt", طُور "Tur dağı"). Bu durum körlük ihlali
  değil; kılavuz §5'te yazılı "modelin Kur'an'ı önceden tanıması kapatılamaz" sınırına giriyor. Q-12 kartında bu sınır `kaynagi_tanidi` emsaliyle anılsın. İçerik yorumu yapılmadı.

## Komutlar
```
sha256sum ciktilar/kor/q26/* ciktilar/kor/q26/paket/* betikler/kor/q26_diff.py notlar/ekip_masasi/okuma2_tur2/kozmolog.md
grep -rIl "sk-ant\|x-api-key\|ANTHROPIC_API_KEY=" ciktilar/kor/q26/ ; git log --all -S "sk-ant" --oneline
for i in 1 2; do PYTHONHASHSEED=0 python3 -B betikler/kor/q26_diff.py --kozmolog-sha 0b568c85aa19b0aa03e6afcdd4b4ba0c4b4a3468f602ac60112d4d348b1a1ebf \
  --planlanan-r 3 --ajan ciktilar/kor/q26/yanit_t1.json ciktilar/kor/q26/yanit_t2.json ciktilar/kor/q26/yanit_t3.json --cikti $SCRATCH/diff_$i.json; done
cmp $SCRATCH/diff_1.json ciktilar/kor/q26/diff.json
python3 -I $SCRATCH/bag.py          # bağımsız ayrıştırma (regex + NFC; diff betiği içe alınmaz)
git log --format='%h %an %ad %cd' --date=iso-strict -4 ; git log --oneline -- betikler/kor/q26_diff.py betikler/kor/kor_api.py
cd tablolar && python3 -B ../betikler/turkce_denetim.py
cd betikler && PYTHONHASHSEED=0 python3 -B anahtar_denetim.py > $SCRATCH/ad.txt ; diff $SCRATCH/ad.txt ../ciktilar/anahtar_denetim_raporu_tohum0.txt
python3 -B betikler/boyut_denetim.py
```
