# Okuma 2, tur 6 — `metin_tarihci` kartı: taban–morph kelime hizası

2026-12-10 (Mercek Oturum 27). Altyapı denetimi; metin örüntüsü ölçümü değil, bulgu değil. Q-26 / Q-27'den bağımsız.
Dayanak: taslak §8 satırı "taban–morph kelime hizası (DB3 §4.10)", ölçüt "ayet başına kelime bölümü eşitliği; sapma listesi 0 ya da kayıtlı";
MT3 §2.3 (morph ile ana kol arasındaki dabt farkı normalleştirilmez, manifestte yazılır); md. 93c (taban olduğu gibi).

## 1. Tanım
DB3 §4.10 yalnız "ayet başına eşitlik" diyor. Ayrıntıları ben sabitledim; aynı tanım betiğin başında da yazılı.
- **Taban:** `metin_taban.tum_ayetler(kol)`. Ana kol birincil, dişli kol duyarlılık kolu (md. 83a).
- **Taban kelimesi:** U+0020 ile ayrılan ve en az bir harf içeren token. "Harf içeren" ölçüsü donmuş `aile3_taban.rasm2_token`
  çıktısının boş olmamasıdır (md. 71d harfsiz token kuralı). Buna göre şunlar kelime sayılmaz: vakıf işaretleri U+06D6–06DC,
  tek başına sekte işareti ۜ (18:1, 36:52, 69:28, 75:27, 83:14), ۞, ۩ ve 1:1'deki BOM.
  Kelimeye bitişik işaret kelimenin parçasıdır (2:245 وَيَبْصُۜطُ, 7:69 بَصْۜطَةًۭ).
- **Morph kelimesi:** `veri/morph.txt` adreslerindeki (s:a:k:p) farklı k değerleri. Betik k'nin 1..n arasında kesintisiz olduğunu da denetler.
- **İçerik:** sayısı eşit ayetlerde kelimeler sıra sıra karşılaştırılır. Önce iki taraf NFC'lenir (morph'ta 24.858 segment NFC değil).
  Sonra her kelime üç sınıftan birine girer:
  - `esit`: birebir aynı;
  - `dabt_farki`: aynı değil ama rasm-2 dizisi aynı. Sapma sayılmaz, ayrı sayaçta tutulur.
  - `rasm_farki`: rasm-2 dizisi farklı. Sapma listesine `icerik` türüyle girer.
- **GEÇER şartı:** sapma yoksa ya da her sapma sınıflanıp kayda geçmişse.

## 2. Komut
```
cd /home/claude/claude_kuran_okuma && PYTHONHASHSEED=0 python3 -B betikler/okuma2/taban_morph_hiza.py
```
Çıktı: `ciktilar/okuma2/taban_morph_hiza.json`. Zaman damgası yok. Üç koşu bayt bayt aynı çıktı verdi
(iki koşu `PYTHONHASHSEED=0` ile, biri `PYTHONHASHSEED=123` ile; `cmp` eşit).
Sentetik sınama bellekte yapıldı, dosyaya yazılmadı. Eksik kelime, tek tarafta kalan ayet ve kesintili k için birer sahte kayıt eklendi; betik üçünü de yakaladı.
Rasm farkını yakaladığı gerçek veride görülüyor (12:39 / 12:41).

## 3. Sonuç (6236 ayet)
| kol | sayısı eşit ayet | sayı sapması | içerik (rasm) sapması | eşit kelime | dabt farklı kelime | sınıflanmamış | karar |
|---|---|---|---|---|---|---|---|
| ana | 6235 | 1 (37:130) | 2 (12:39:1, 12:41:1) | 70.780 | 6.644 | 0 | GEÇER (kayıtlı) |
| dişli | 6235 | 1 (37:130) | 0 | 70.782 | 6.644 | 0 | GEÇER (kayıtlı) |

Morph'ta k numarası kesintili ayet yok. Tek tarafta kalan ayet yok. md. 83b'nin üç sözcük sınırı yerinde (2:181, 8:6, 13:37) morph tabanla aynı bölümü veriyor.

**Sapmalar** (bütün liste bu kadar, 20'nin altında):
1. **37:130**, taban 4 / morph 3 kelime. Sınıf: **tanım kaynaklı**. Mushaf rasmı إِلْ يَاسِينَ'i iki token olarak yazar.
   Morph bunu tek kelime sayar (37:130:3; segmentin içinde boşluk var). Hafs إِلْيَاسِينَ okur, tek ad.
   Nâfi', İbn Âmir ve Ya'kûb آلِ يَاسِينَ okur (kıraat bilgisi bellekten, doğrulanmadı). Bu fark önceden de kayıtlıydı (`notlar/AILE3_ASAMA0_rapor.md`, 77.430 / 77.429).
2. **12:39:1** ve 3. **12:41:1**, yalnız ana kolda. Sınıf: **taban kaynaklı**, bilinen ve karara bağlı bir fark.
   md. 83a / 86 (K2) ana kola dişsiz يَٰصَٰحِبَىِ yazdı. Morph eski `ar_saf`'ın dişli يَٰصَىٰحِبَىِ biçimini taşıyor (dişli kolla aynı).
   Kelime sayısı eşit; rasm-2'de fark tek diş (يصحبي / يصيحبي). Morph satırı `12:39:1:2 صَىٰحِبَ ROOT:صحب|LEM:صاحِب|NOM`; kök ve lemma dişten etkilenmiyor (gözle bakıldı, sayılmadı).

**Morph kaynaklı sapma: 0.**

**Dabt farkının içeriği** (kod noktası türleri yalnız iki kaynak arasındaki farktan sayıldı; bu bir metin istatistiği değil):
- Farkın hepsi tabanda fazla olan işaretlerden geliyor: U+06ED küçük alt mim (4.708) ve U+06E2 küçük üst mim (1.935).
  İkisi de iklâb / tenvin için tecvid işaretidir (ör. 2:5 هُدًۭى / morph هُدًى).
- Bir de 1:1'in ilk tokenında U+FEFF (BOM) var.
- Morph'ta fazla olan işaret yok.
- MT3 §2.3 gereği normalleştirilmez. Manifeste "bilinen dabt farkı" olarak bu üç kod noktası yazılmalı.

## 4. SHA256
- betik `betikler/okuma2/taban_morph_hiza.py`: `f5cce614716c2eca71c16317f4aed42f7f7013da3ad503aadfbde09b76fac794`
- çıktı `ciktilar/okuma2/taban_morph_hiza.json`: `38e8b20772b0a24023f9d93f7dda6fafd4e57243c15467672220da0fbb9f9846`
- `veri/morph.txt`: `742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f`
- `veri/kuran_veri.json`: `64f9f07d28ae0eeed7bf2dae076713c0602e8003b365ac4635621bd8e5761853`
- `tablolar/metin_duzeltme.json`: `600b486091d5376a830aa94843454a7a3abbb0f3efaa9839d7de0fc9e60498bc`
- `metin_taban.py` ve `aile3_taban.py` SHA'ları ile iki kolun birleşik metin SHA'ları çıktı JSON'unda.

## 5. Seviye önerisi
- Betiği, çıktıyı ve 3 sapmanın sınıflı kaydını depoya eklemek **Seviye 1**'dir (kayıt + salt okur denetim betiği). Önce denetçi `GEÇER` vermeli.
- **Düzeltme önermiyorum.** `morph_duzeltme.json` değişikliği Seviye 3 olurdu.
  - 37:130 bir sözcük birimi tanımı farkıdır. Doğru yaklaşım iki birimi de kayıtta tutmaktır: rasm tokenı 2, morph kelimesi 1.
  - 12:39 / 12:41'de morph yüzeyi dişli kolla zaten tutarlı.
- **Girdi betiğine not (`okuma2_girdi.py`):** okuyucuya ham morph ile ana kol birlikte gidecek (Q-3 (a)). Bu üç yerde iki metin farklı kelime bölümü ya da farklı diş gösterecek. Manifeste eklenmeli.
  37:130'da `<birim_no>:k` ana kolun token sırasıyla değil, morph k'siyle kurulmalı.

## 6. Açık sorular
1. Okuyucu token adresi `<birim_no>:k` neye dayanacak: morph k'sine mi, taban tokenına mı? Önerim morph k'si; 37:130 tek istisna olarak manifestte yazılır. Karar dilbilimci ve yöneticinin.
2. Morph'ta iklâb mimleri yok. Okuyucu ham morph yüzeyini gördüğünde bu fark "iki metin" etkisi yaratır mı? Bu şema tasarımının sorusu (MT3 §2.3), ölçüm sorusu değil.
3. Hiza sapması değil, yan gözlem (okurken fark edildi): 12:39:1:2 ve 12:41:1:2'de morph صاحِب için `NOM` yazıyor, ikil (dual) etiketi yok.
   Oysa münâdâ muzâf mansûbdur ve صَاحِبَيِ ikildir (Hafs okuyuşuna göre). Bu olası bir morph i'râb kusuru; değerlendirme dilbilimcinin.
   Düzeltme yapılacaksa `morph_duzeltme.json`'a girer, o da Seviye 3'tür.
4. `ciktilar/okuma2/` yeni bir klasör. Deponun çıktı düzenine uyup uymadığına yönetici baksın.
