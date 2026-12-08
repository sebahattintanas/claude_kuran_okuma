# İ'râb borçları tam taraması — aday 968 (sâlim müennes çoğul) ve 1038 (gayr-i munsarif)

Okuma 2 · Evre 0-C · KARARLAR md. 85c (kullanıcı: "(c) Önce tam tarama") · dilbilimci · 2026-12-08

**Durum: yalnız öneri.** `veri/morph.txt` ve `tablolar/morph_duzeltme.json` değişmedi. Uygulama Seviye 3 karardır (bkz. §10 karar kartı).

- Betik: `betikler/irab_tarama.py` (salt okur) · SHA-256 `0b3d7273134dafc3b974bcf114b5d7f131d7d72268f30a04973ad6656e1fb373`
- Morph: `veri/morph.txt` · SHA-256 `742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f`
- Çıktı: `tablolar/irab_tarama_oneri.json` · çalıştırma: `PYTHONHASHSEED=0 python3 -B betikler/irab_tarama.py`
- Ölçüm / yorum: bu belge yalnız dil etiketi ölçümüdür; anlam yorumu yok. Kur'an'a özgülük iddiası yok.

## 1. Özet

| tür | çerçeve | kesin | tartışmalı | gerçekten doğru | açıkta |
|---|---|---|---|---|---|
| 968 sâlim müennes çoğul (-ات) | 664 | 162 | 2 | 500 | 0 |
| 1038 gayr-i munsarif | 691 | 84 | 7 | 600 | 0 |
| **toplam** | 1355 | 246 | 9 | 1100 | 0 |

Kesin düzeltmelerin yönü: 1038 ACC→GEN: 40 · 1038 GEN→ACC: 43 · 1038 NOM→ACC: 1 · 968 GEN→ACC: 162.

Örneklem (tohum 20261208, 15 vaka, ayet metni okunarak): betik ile elle tahlil **15 / 15** uyumlu.

## 2. Yöntem

**Neden yüzey yetmiyor.** Sâlim müennes çoğulda nasb da cer de kesra ile olur (ٱلسَّمَٰوَٰتِ); gayr-i munsarif adda cer de nasb da fetha ile olur (هَٰرُونَ). Bu iki sınıfta hareke iki hâli ayırmaz; etiket ancak amilden (bağlamdan) çıkar. Morph etiketi bu tokenlerde çoğu yerde doğru, ama bir kısmında yüzey harekesinin "varsayılan" okumasına düşmüş görünüyor (kesra → GEN, fetha → ACC; ayrıca ters yönde vakalar var).

**Çerçeve (betikteki `tur1_cerceve`, `tur2_cerceve`):**

- *968:* ad (N) gövdesi; iskelet `ات` ile biter; kök harfi ت olan -ات dışlanır (kök ت ile biter ve iskeletten `ات` atılınca kalan ت ile bitmez: أَمْوَات، أَصْوَات، مِيقَات، نَبَات); FP etiketli -ات tokenleri envantere girer; FP etiketi olmayan -ات tokenleri **yalnız şu dört durumda envantere alınır**: (c1) lemma -ة ve lemma[:-1] + `ات` = iskelet, (c2) MP etiketli -ات sıfat, (c3) M / MS taşımayan ACT/PASS_PCPL -ات, (c4) yer adı عَرَفَات. Bu yolla çerçeveye giren adresler: 7:144:7 رِسَٰلَٰتِ, 34:13:11 رَّاسِيَٰتٍ, 2:198:12 عَرَفَٰتٍ (üçü de çerçevede). Bu dört durumun dışındaki FP'siz -ات / -اة tokenleri tekildir ve dışlanır (ذَات، صَلَاة، مَرْضَات، حَيَاة، آتٍ، ٱللَّات). Envanterden dışlanan: kök-ت 25, tekil 56. Envanterde son i'râb harekesi kesra / kesra tenvin ve etiketi GEN olanlar **çerçeve**dir.
- *1038:* ad gövdesi; harfi tarifsiz, zamir eksiz, tenvinsiz; zarf (LOC / T) değil; -ين / -ون sâlim çoğul ve ikil değil (fetha nun harekesidir); 11–19 mürekkep sayı (fetha üzere mebnî) değil; son hareke fetha. Etiketi GEN olan her token (fetha + GEN ancak gayr-i munsarifte olur) ile etiketi ACC / NOM olup gayr-i munsarif sınıfına giren tokenler çerçevededir. Sınıf: özel ad (PN lemması korpusta hiç tenvinli ya da harfi tarifsiz kesreli geçmiyorsa), أَفْعَل, فَعْلَاء / فُعَلَاء / أَفْعِلَاء (kök hemzeli mastar ve أَفْعَال hariç), مَفَاعِل / مَفَاعِيل, أُخَر. Sınıf dağılımı: efal 80, fealaa/efilaa 69, fual 15, mefail/mefail 81, ozel_ad 446.

**Bağlam kuralları (`coz`), öncelik sırasıyla:** R1 bitişik harf-i cer (بِ، لِ، كَ، kasem وَ / تَ) → GEN · R2 atıf (و / ف / أَوْ / ثُمَّ): geriye doğru ilk ad (sıfat ve zamir atlanır), onun hâli · R3 ayrı harf-i cer doğrudan önde → GEN · R5 sıfat (ADJ): mevsûfun hâli · R4 izafet: önceki kelime harfi tarifsiz, tenvinsiz, zamirsiz, özel ad / zamir / işaret / mevsûl değil → GEN · R6 aksi hâlde nasb (amil türü bilgi olarak: fiil / inne ailesi). Yüzeyi belirleyici olmayan aleyh / mevsûf (-ات, gayr-i munsarif, -ين) zincirleme çözülür.

**Elle tahlil.** Kural sonucu tek başına karar değildir. R2, R4, R5, R6 listelerinin **hepsi** ayet metni okunarak tek tek gözden geçirildi; kuralın yanlış sonuç ya da eksik gerekçe verdiği 114 vaka betikteki `ELLE` tablosunda elle tahlille yazıldı (her kayıtta `kaynak` alanı hangisi olduğunu söyler). R1 / R3 (harf-i cer doğrudan önde) tek tek okunmadı; örneklem ve ters kontrolle denetlendi. Klasik i'râb kitaplarıyla satır satır karşılaştırma yapılmadı (dış kaynak Seviye 3); tartışmalılarda iki tahlil, geleneğin bilinen iki okuması olarak yazıldı, kaynak künyesi verilmedi.

**Sınıflar.** `kesin`: elle / kural tahlili tek; mevcut etiketten farklı. `tartismali`: iki tahlil de savunulmuş; ikisi yazılır, eğilim belirtilir (mevcut etiket eğilime eşitse değişiklik önerilmez). `dogru`: bağlam mevcut etiketi doğruluyor.

**NFC.** Morph ham okunur, her segment NFC'lenir; bütün dizgi karşılaştırmaları NFC iki taraf üzerinde. Elif-medde (آ) NFC'de tek kod noktasıdır; iskelette ا'ya indirildi (ilk denemede bu yapılmadığı için فَعْلَاء / أَفْعِلَاء sınıfı hiç eşleşmedi ve bu kalıptaki ACC etiketli tokenler çerçeve dışında kaldı; düzeltildi). Kök anahtarı kullanılmadı.

## 3. Çerçeve ve sayımlar

| tür | çerçeve | kesin | tartışmalı | doğru | kesin + tartışmalı + doğru | açıkta |
|---|---|---|---|---|---|---|
| 968 | 664 | 162 | 2 | 500 | 664 | 0 |
| 1038 | 691 | 84 | 7 | 600 | 691 | 0 |

968 envanteri (etiket / son hareke): ACC/i 153, ACC/in 70, GEN/i 562, GEN/in 102, GEN/u 12, NOM/i 9, NOM/u 108, NOM/un 37.

## 4. Kesin liste — Tür 1 (968, sâlim müennes çoğul)

<!-- tablo:968:kesin -->
| # | adres | morph adresi | segment | mevcut → önerilen | gerekçe (bağlam, amil) |
|---|---|---|---|---|---|
| 1 | 9:11:11 | 9:11:11:2 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil نُفَصِّلُ) |
| 2 | 9:36:14 | 9:36:14:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 3 | 9:57:5 | 9:57:5:1 | مَغَٰرَٰتٍ | GEN → **ACC** | ma'tûf (أَوْ): لَوْ يَجِدُونَ مَلْجَـًٔا أَوْ مَغَٰرَٰتٍ — مَلْجَأً (يَجِدُونَ'un mef'ûlü, tenvinli mansub) üzerine |
| 4 | 9:68:4 | 9:68:4:3 | مُنَٰفِقَٰتِ | GEN → **ACC** | ma'tûf: وَعَدَ ٱللَّهُ ٱلْمُنَٰفِقِينَ وَٱلْمُنَٰفِقَٰتِ — وَعَدَ'nin birinci mef'ûlü üzerine |
| 5 | 9:72:4 | 9:72:4:3 | مُؤْمِنَٰتِ | GEN → **ACC** | ma'tûf: وَعَدَ ٱللَّهُ ٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ — وَعَدَ'nin birinci mef'ûlü üzerine |
| 6 | 9:72:5 | 9:72:5:1 | جَنَّٰتٍ | GEN → **ACC** | وَعَدَ'nin ikinci mef'ûlü: وَعَدَ ... جَنَّٰتٍ |
| 7 | 9:89:4 | 9:89:4:1 | جَنَّٰتٍ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَعَدَّ) |
| 8 | 9:99:11 | 9:99:11:1 | قُرُبَٰتٍ | GEN → **ACC** | يَتَّخِذُ مَا يُنفِقُ قُرُبَٰتٍ — اتَّخَذَ'nin ikinci mef'ûlü |
| 9 | 9:99:14 | 9:99:14:2 | صَلَوَٰتِ | GEN → **ACC** | ma'tûf: يَتَّخِذُ مَا يُنفِقُ قُرُبَٰتٍ ... وَصَلَوَٰتِ ٱلرَّسُولِ — قُرُبَات (ikinci mef'ûl) üzerine; مَا يُنفِقُ üzerine atıf tahlilinde de mansub |
| 10 | 9:100:16 | 9:100:16:1 | جَنَّٰتٍ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَعَدَّ) |
| 11 | 9:104:11 | 9:104:11:2 | صَّدَقَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَأْخُذُ) |
| 12 | 10:67:13 | 10:67:13:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 13 | 11:7:4 | 11:7:4:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 14 | 11:11:5 | 11:11:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 15 | 11:23:5 | 11:23:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 16 | 11:78:9 | 11:78:9:2 | سَّيِّـَٔاتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَعْمَلُ) |
| 17 | 11:114:9 | 11:114:9:2 | حَسَنَٰتِ | GEN → **ACC** | إِنَّ ismi |
| 18 | 11:114:11 | 11:114:11:2 | سَّيِّـَٔاتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُذْهِبْ) |
| 19 | 12:35:8 | 12:35:8:2 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil رَأَ) |
| 20 | 12:76:26 | 12:76:26:1 | دَرَجَٰتٍ | GEN → **ACC** | نَرْفَعُ دَرَجَٰتٍ مَّن نَّشَآءُ — mef'ûl / zarf / temyiz tahlillerinin hepsinde mansub |
| 21 | 13:2:4 | 13:2:4:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil رَفَعَ) |
| 22 | 13:2:22 | 13:2:22:2 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُفَصِّلُ) |
| 23 | 13:3:22 | 13:3:22:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 24 | 13:4:25 | 13:4:25:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 25 | 13:29:4 | 13:29:4:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 26 | 14:5:18 | 14:5:18:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 27 | 14:19:6 | 14:19:6:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 28 | 14:23:5 | 14:23:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 29 | 14:23:6 | 14:23:6:1 | جَنَّٰتٍ | GEN → **ACC** | وَأُدْخِلَ ٱلَّذِينَ ... جَنَّٰتٍ — ikinci mef'ûl ya da nez'ü'l-hâfıd (mekân); iki tahlilde de mansub |
| 30 | 14:32:4 | 14:32:4:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 31 | 15:75:4 | 15:75:4:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 32 | 15:81:2 | 15:81:2:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil ءَاتَيْ) |
| 33 | 15:85:3 | 15:85:3:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقْ) |
| 34 | 16:3:2 | 16:3:2:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 35 | 16:12:13 | 16:12:13:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 36 | 16:16:1 | 16:16:1:2 | عَلَٰمَٰتٍ | GEN → **ACC** | ma'tûf: 16:15 وَأَلْقَىٰ فِى ٱلْأَرْضِ رَوَٰسِىَ ... وَأَنْهَٰرًا وَسُبُلًا üzerine (ya da mahzûf جَعَلَ'in mef'ûlü); iki tahlilde de mansub |
| 37 | 16:45:4 | 16:45:4:2 | سَّيِّـَٔاتِ | GEN → **ACC** | مَكَرُوا۟ ٱلسَّيِّـَٔاتِ — mahzûf mef'ûl mutlakın sıfatı ya da (أَمِنَ ile) mef'ûl; iki tahlilde de mansub |
| 38 | 16:57:3 | 16:57:3:2 | بَنَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَجْعَلُ) |
| 39 | 16:79:5 | 16:79:5:1 | مُسَخَّرَٰتٍ | GEN → **ACC** | hâl: إِلَى ٱلطَّيْرِ مُسَخَّرَٰتٍ — marife ٱلطَّيْر'den hâl |
| 40 | 16:79:16 | 16:79:16:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 41 | 17:9:12 | 17:9:12:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَعْمَلُ) |
| 42 | 17:21:9 | 17:21:9:1 | دَرَجَٰتٍ | GEN → **ACC** | temyiz: وَلَلْءَاخِرَةُ أَكْبَرُ دَرَجَٰتٍ وَأَكْبَرُ تَفْضِيلًا — أَكْبَرُ haber (merfû, muzâf değil); paralel تَفْضِيلًا da temyiz |
| 43 | 17:99:7 | 17:99:7:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 44 | 18:30:5 | 18:30:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 45 | 18:107:5 | 18:107:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 46 | 21:30:6 | 21:30:6:2 | سَّمَٰوَٰتِ | GEN → **ACC** | أَنَّ ismi |
| 47 | 22:14:7 | 22:14:7:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 48 | 22:14:8 | 22:14:8:1 | جَنَّٰتٍ | GEN → **ACC** | يُدْخِلُ ٱلَّذِينَ ... جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub |
| 49 | 22:16:3 | 22:16:3:1 | ءَايَٰتٍۭ | GEN → **ACC** | hâl: أَنزَلْنَٰهُ ءَايَٰتٍۭ بَيِّنَٰتٍ — mef'ûl zamirinden hâl |
| 50 | 22:16:4 | 22:16:4:1 | بَيِّنَٰتٍ | GEN → **ACC** | na't: mevsûf ءَايَٰتٍۭ ile uyumlu → ACC |
| 51 | 22:23:7 | 22:23:7:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 52 | 22:23:8 | 22:23:8:1 | جَنَّٰتٍ | GEN → **ACC** | يُدْخِلُ ٱلَّذِينَ ... جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub |
| 53 | 22:30:4 | 22:30:4:1 | حُرُمَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُعَظِّمْ) |
| 54 | 22:50:4 | 22:50:4:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 55 | 22:52:24 | 22:52:24:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُحْكِمُ) |
| 56 | 22:56:9 | 22:56:9:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 57 | 22:72:5 | 22:72:5:1 | بَيِّنَٰتٍ | GEN → **ACC** | hâl: تُتْلَىٰ عَلَيْهِمْ ءَايَٰتُنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl (sıfat olamaz) |
| 58 | 22:72:17 | 22:72:17:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَتْلُ) |
| 59 | 23:30:4 | 23:30:4:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 60 | 24:21:10 | 24:21:10:1 | خُطُوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَتَّبِعْ) |
| 61 | 24:33:30 | 24:33:30:1 | فَتَيَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil تُكْرِهُ) |
| 62 | 24:41:12 | 24:41:12:1 | صَٰٓفَّٰتٍ | GEN → **ACC** | hâl: وَٱلطَّيْرُ صَٰٓفَّٰتٍ — marife ٱلطَّيْر'den hâl |
| 63 | 24:55:7 | 24:55:7:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 64 | 24:58:46 | 24:58:46:2 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُبَيِّنُ) |
| 65 | 24:59:16 | 24:59:16:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُبَيِّنُ) |
| 66 | 24:61:74 | 24:61:74:2 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُبَيِّنُ) |
| 67 | 25:10:10 | 25:10:10:1 | جَنَّٰتٍ | GEN → **ACC** | جَعَلَ لَكَ خَيْرًا مِّن ذَٰلِكَ جَنَّٰتٍ — خَيْرًا'dan bedel |
| 68 | 25:59:3 | 25:59:3:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 69 | 25:70:11 | 25:70:11:1 | سَيِّـَٔاتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُبَدِّلُ) |
| 70 | 25:70:12 | 25:70:12:1 | حَسَنَٰتٍ | GEN → **ACC** | يُبَدِّلُ ٱللَّهُ سَيِّـَٔاتِهِمْ حَسَنَٰتٍ — ikinci mef'ûl |
| 71 | 26:227:5 | 26:227:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 72 | 27:60:3 | 27:60:3:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 73 | 27:86:13 | 27:86:13:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 74 | 27:93:5 | 27:93:5:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُرِي) |
| 75 | 28:36:5 | 28:36:5:1 | بَيِّنَٰتٍ | GEN → **ACC** | hâl: جَآءَهُم مُّوسَىٰ بِـَٔايَٰتِنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl (harf-i cerin etkisi hâle geçmez) |
| 76 | 28:45:15 | 28:45:15:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil تَتْلُوا۟) |
| 77 | 28:47:15 | 28:47:15:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil نَتَّبِعَ) |
| 78 | 28:59:13 | 28:59:13:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَتْلُوا۟) |
| 79 | 28:84:14 | 28:84:14:2 | سَّيِّـَٔاتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 80 | 29:7:4 | 29:7:4:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 81 | 29:7:7 | 29:7:7:1 | سَيِّـَٔاتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil نُكَفِّرَ) |
| 82 | 29:9:4 | 29:9:4:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 83 | 29:24:18 | 29:24:18:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 84 | 29:58:4 | 29:58:4:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 85 | 29:61:5 | 29:61:5:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 86 | 30:8:8 | 30:8:8:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 87 | 30:15:5 | 30:15:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 88 | 30:21:18 | 30:21:18:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 89 | 30:22:12 | 30:22:12:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 90 | 30:23:12 | 30:23:12:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 91 | 30:24:19 | 30:24:19:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 92 | 30:28:25 | 30:28:25:2 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil نُفَصِّلُ) |
| 93 | 30:37:13 | 30:37:13:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 94 | 30:45:5 | 30:45:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 95 | 31:8:5 | 31:8:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 96 | 31:10:2 | 31:10:2:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 97 | 31:25:5 | 31:25:5:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 98 | 31:31:16 | 31:31:16:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 99 | 32:4:4 | 32:4:4:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 100 | 32:19:5 | 32:19:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 101 | 32:26:16 | 32:26:16:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 102 | 33:4:15 | 33:4:15:1 | أُمَّهَٰتِ | GEN → **ACC** | مَا جَعَلَ أَزْوَٰجَكُمُ ٱلَّٰٓـِٔى تُظَٰهِرُونَ مِنْهُنَّ أُمَّهَٰتِكُمْ — جَعَلَ'in ikinci mef'ûlü |
| 103 | 33:39:3 | 33:39:3:1 | رِسَٰلَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُبَلِّغُ) |
| 104 | 33:49:6 | 33:49:6:2 | مُؤْمِنَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil نَكَحْ) |
| 105 | 33:50:17 | 33:50:17:2 | بَنَاتِ | GEN → **ACC** | ma'tûf: إِنَّآ أَحْلَلْنَا لَكَ أَزْوَٰجَكَ ... وَبَنَاتِ عَمِّكَ — أَزْوَاج (أَحْلَلْنَا'nın mef'ûlü) üzerine |
| 106 | 33:50:19 | 33:50:19:2 | بَنَاتِ | GEN → **ACC** | ma'tûf: أَحْلَلْنَا لَكَ أَزْوَٰجَكَ ... وَبَنَاتِ عَمَّٰتِكَ — أَزْوَاج üzerine |
| 107 | 33:50:21 | 33:50:21:2 | بَنَاتِ | GEN → **ACC** | ma'tûf: أَحْلَلْنَا لَكَ أَزْوَٰجَكَ ... وَبَنَاتِ خَالِكَ — أَزْوَاج üzerine |
| 108 | 33:50:23 | 33:50:23:2 | بَنَاتِ | GEN → **ACC** | ma'tûf: أَحْلَلْنَا لَكَ أَزْوَٰجَكَ ... وَبَنَاتِ خَٰلَٰتِكَ — أَزْوَاج üzerine |
| 109 | 34:4:5 | 34:4:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 110 | 34:11:3 | 34:11:3:1 | سَٰبِغَٰتٍ | GEN → **ACC** | أَنِ ٱعْمَلْ سَٰبِغَٰتٍ — mahzûf mevsûfun (دُرُوعًا) sıfatı, mef'ûl |
| 111 | 34:19:16 | 34:19:16:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 112 | 34:43:5 | 34:43:5:1 | بَيِّنَٰتٍ | GEN → **ACC** | hâl: تُتْلَىٰ عَلَيْهِمْ ءَايَٰتُنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl |
| 113 | 35:7:9 | 35:7:9:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 114 | 35:8:20 | 35:8:20:1 | حَسَرَٰتٍ | GEN → **ACC** | mef'ûlün leh ya da hâl: فَلَا تَذْهَبْ نَفْسُكَ عَلَيْهِمْ حَسَرَٰتٍ — iki tahlilde de mansub |
| 115 | 35:27:11 | 35:27:11:1 | ثَمَرَٰتٍ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَخْرَجْ) |
| 116 | 35:41:4 | 35:41:4:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُمْسِكُ) |
| 117 | 36:34:3 | 36:34:3:1 | جَنَّٰتٍ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil جَعَلْ) |
| 118 | 36:81:4 | 36:81:4:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 119 | 37:153:2 | 37:153:2:2 | بَنَاتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil صْطَفَى) |
| 120 | 38:24:20 | 38:24:20:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 121 | 38:29:6 | 38:29:6:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَدَّبَّرُ) |
| 122 | 39:5:2 | 39:5:2:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 123 | 39:38:5 | 39:38:5:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 124 | 39:42:24 | 39:42:24:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 125 | 39:52:13 | 39:52:13:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 126 | 40:13:4 | 40:13:4:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُرِي) |
| 127 | 40:45:3 | 40:45:3:1 | سَيِّـَٔاتِ | GEN → **ACC** | فَوَقَىٰهُ ٱللَّهُ سَيِّـَٔاتِ مَا مَكَرُوا۟ — وَقَى'nin ikinci mef'ûlü |
| 128 | 40:58:8 | 40:58:8:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 129 | 40:81:2 | 40:81:2:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُرِي) |
| 130 | 41:8:5 | 41:8:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 131 | 41:53:2 | 41:53:2:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil نُرِي) |
| 132 | 42:22:12 | 42:22:12:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 133 | 42:23:9 | 42:23:9:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 134 | 42:26:5 | 42:26:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 135 | 42:33:12 | 42:33:12:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 136 | 43:9:5 | 43:9:5:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 137 | 43:16:5 | 43:16:5:1 | بَنَاتٍ | GEN → **ACC** | أَمِ ٱتَّخَذَ مِمَّا يَخْلُقُ بَنَاتٍ — ٱتَّخَذَ'nin mef'ûlü (يَخْلُقُ sıla fiilidir, amil değil) |
| 138 | 43:32:16 | 43:32:16:1 | دَرَجَٰتٍ | GEN → **ACC** | وَرَفَعْنَا بَعْضَهُمْ فَوْقَ بَعْضٍ دَرَجَٰتٍ — hâl / temyiz / nez'ü'l-hâfıd tahlillerinin hepsinde mansub |
| 139 | 45:3:5 | 45:3:5:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 140 | 45:8:2 | 45:8:2:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَسْمَعُ) |
| 141 | 45:13:14 | 45:13:14:2 | ءَايَٰتٍ | GEN → **ACC** | إِنَّ ismi (haberden sonra gelen muahhar isim, lâm-ı müzahlaka) |
| 142 | 45:17:2 | 45:17:2:1 | بَيِّنَٰتٍ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil ءَاتَيْ) |
| 143 | 45:21:11 | 45:21:11:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 144 | 45:25:5 | 45:25:5:1 | بَيِّنَٰتٍ | GEN → **ACC** | hâl: تُتْلَىٰ عَلَيْهِمْ ءَايَٰتُنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl |
| 145 | 45:30:5 | 45:30:5:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 146 | 45:35:4 | 45:35:4:1 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil ٱتَّخَذْ) |
| 147 | 46:3:3 | 46:3:3:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقْ) |
| 148 | 46:7:5 | 46:7:5:1 | بَيِّنَٰتٍ | GEN → **ACC** | hâl: تُتْلَىٰ عَلَيْهِمْ ءَايَٰتُنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl |
| 149 | 46:20:8 | 46:20:8:1 | طَيِّبَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَذْهَبْ) |
| 150 | 46:27:8 | 46:27:8:2 | ءَايَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil صَرَّفْ) |
| 151 | 46:33:7 | 46:33:7:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقَ) |
| 152 | 47:2:4 | 47:2:4:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 153 | 47:2:16 | 47:2:16:1 | سَيِّـَٔاتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil كَفَّرَ) |
| 154 | 47:12:7 | 47:12:7:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 155 | 47:12:8 | 47:12:8:1 | جَنَّٰتٍ | GEN → **ACC** | يُدْخِلُ ٱلَّذِينَ ... جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub |
| 156 | 48:5:4 | 48:5:4:1 | جَنَّٰتٍ | GEN → **ACC** | لِّيُدْخِلَ ٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub |
| 157 | 48:5:13 | 48:5:13:1 | سَيِّـَٔاتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يُكَفِّرَ) |
| 158 | 48:17:18 | 48:17:18:1 | جَنَّٰتٍ | GEN → **ACC** | يُدْخِلْهُ جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub |
| 159 | 48:29:50 | 48:29:50:2 | صَّٰلِحَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَمِلُ) |
| 160 | 50:9:8 | 50:9:8:1 | جَنَّٰتٍ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَنۢبَتْ) |
| 161 | 50:10:2 | 50:10:2:1 | بَاسِقَٰتٍ | GEN → **ACC** | hâl: وَٱلنَّخْلَ بَاسِقَٰتٍ — marife ٱلنَّخْل'den hâl |
| 162 | 50:38:3 | 50:38:3:2 | سَّمَٰوَٰتِ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil خَلَقْ) |
<!-- /tablo -->

## 5. Kesin liste — Tür 2 (1038, gayr-i munsarif)

<!-- tablo:1038:kesin -->
| # | adres | morph adresi | segment | mevcut → önerilen | gerekçe (bağlam, amil) |
|---|---|---|---|---|---|
| 1 | 9:31:10 | 9:31:10:1 | مَرْيَمَ | ACC → **GEN** | muzâfun ileyh (muzâf ٱبْنَ) |
| 2 | 9:49:13 | 9:49:13:1 | جَهَنَّمَ | GEN → **ACC** | إِنَّ ismi |
| 3 | 10:21:7 | 10:21:7:1 | ضَرَّآءَ | ACC → **GEN** | muzâfun ileyh (muzâf بَعْدِ) |
| 4 | 11:10:5 | 11:10:5:1 | ضَرَّآءَ | ACC → **GEN** | muzâfun ileyh (muzâf بَعْدَ) |
| 5 | 11:97:6 | 11:97:6:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf أَمْرَ) |
| 6 | 11:97:9 | 11:97:9:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf أَمْرُ) |
| 7 | 11:119:11 | 11:119:11:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَمْلَأَ) |
| 8 | 12:20:4 | 12:20:4:1 | دَرَٰهِمَ | ACC → **GEN** | bedel: بِثَمَنٍۭ بَخْسٍ دَرَٰهِمَ مَعْدُودَةٍ — ثَمَن (بِ ile mecrur) bedeli; sıfatı مَعْدُودَةٍ kesreli |
| 9 | 12:38:4 | 12:38:4:1 | إِبْرَٰهِيمَ | ACC → **GEN** | bedel: مِلَّةَ ءَابَآءِىٓ إِبْرَٰهِيمَ — ءَابَاء (muzâfun ileyh, mecrur) bedeli; aynı ayette ma'tûfları وَإِسْحَٰقَ وَيَعْقُوبَ GEN etiketli |
| 10 | 12:46:15 | 12:46:15:2 | أُخَرَ | ACC → **GEN** | ma'tûf: فِى سَبْعِ بَقَرَٰتٍ ... وَسَبْعِ سُنۢبُلَٰتٍ خُضْرٍ وَأُخَرَ — سُنۢبُلَات'a da سَبْع'e de (ikisi de mecrur) atıfta GEN |
| 11 | 12:58:3 | 12:58:3:1 | يُوسُفَ | ACC → **GEN** | muzâfun ileyh (muzâf إِخْوَةُ) |
| 12 | 12:94:9 | 12:94:9:1 | يُوسُفَ | ACC → **GEN** | muzâfun ileyh (muzâf رِيحَ) |
| 13 | 14:6:13 | 14:6:13:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf ءَالِ) |
| 14 | 14:29:1 | 14:29:1:1 | جَهَنَّمَ | GEN → **ACC** | bedel: 14:28 دَارَ ٱلْبَوَارِ (أَحَلُّوا۟'nun ikinci mef'ûlü) → جَهَنَّمَ; ya da iştiğal (يَصْلَوْنَهَا) — iki tahlilde de mansub |
| 15 | 14:39:9 | 14:39:9:2 | إِسْحَٰقَ | GEN → **ACC** | ma'tûf (وَ); ma'tûfun aleyh adayı 14:39:8 إِسْمَٰعِيلَ → ACC [R6_nasb] |
| 16 | 15:43:2 | 15:43:2:1 | جَهَنَّمَ | GEN → **ACC** | إِنَّ ismi |
| 17 | 17:8:9 | 17:8:9:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil جَعَلْ) |
| 18 | 17:18:15 | 17:18:15:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil جَعَلْ) |
| 19 | 17:55:14 | 17:55:14:1 | دَاوُۥدَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil ءَاتَيْ) |
| 20 | 17:59:12 | 17:59:12:1 | ثَمُودَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil ءَاتَيْ) |
| 21 | 17:63:7 | 17:63:7:1 | جَهَنَّمَ | GEN → **ACC** | إِنَّ ismi |
| 22 | 17:70:4 | 17:70:4:1 | ءَادَمَ | ACC → **GEN** | muzâfun ileyh (muzâf بَنِىٓ) |
| 23 | 18:100:2 | 18:100:2:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil عَرَضْ) |
| 24 | 18:102:12 | 18:102:12:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَعْتَدْ) |
| 25 | 21:29:10 | 21:29:10:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil نَجْزِي) |
| 26 | 21:72:3 | 21:72:3:1 | إِسْحَٰقَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil وَهَبْ) |
| 27 | 21:72:4 | 21:72:4:2 | يَعْقُوبَ | GEN → **ACC** | ma'tûf (وَ); ma'tûfun aleyh adayı 21:72:3 إِسْحَٰقَ → ACC [R6_nasb] |
| 28 | 21:78:1 | 21:78:1:2 | دَاوُۥدَ | GEN → **ACC** | ma'tûf: 21:76 وَنُوحًا إِذْ نَادَىٰ üzerine (ya da mahzûf ٱذْكُرْ'un mef'ûlü); iki tahlilde de mansub |
| 29 | 21:78:2 | 21:78:2:2 | سُلَيْمَٰنَ | GEN → **ACC** | ma'tûf: دَاوُۥدَ (mansub) üzerine |
| 30 | 21:79:2 | 21:79:2:1 | سُلَيْمَٰنَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil فَهَّمْ) |
| 31 | 21:83:1 | 21:83:1:2 | أَيُّوبَ | GEN → **ACC** | ma'tûf: 21:76 وَنُوحًا üzerine (ya da mahzûf ٱذْكُرْ'un mef'ûlü); iki tahlilde de mansub |
| 32 | 21:85:2 | 21:85:2:2 | إِدْرِيسَ | GEN → **ACC** | ma'tûf: وَإِسْمَٰعِيلَ وَإِدْرِيسَ وَذَا ٱلْكِفْلِ — ذَا elifle mansub; إِسْمَاعِيل ACC (mahzûf ٱذْكُرْ ya da 21:76 نُوحًا'ya atıf) |
| 33 | 23:17:5 | 23:17:5:1 | طَرَآئِقَ | ACC → **GEN** | muzâfun ileyh (muzâf سَبْعَ) |
| 34 | 23:50:3 | 23:50:3:1 | مَرْيَمَ | ACC → **GEN** | muzâfun ileyh (muzâf ٱبْنَ) |
| 35 | 24:13:5 | 24:13:5:1 | شُهَدَآءَ | ACC → **GEN** | muzâfun ileyh (temyiz): بِأَرْبَعَةِ شُهَدَآءَ — sayı muzâf, fetha ile mecrur; 24:4 aynı dizge GEN etiketli |
| 36 | 26:11:2 | 26:11:2:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf قَوْمَ) |
| 37 | 26:44:6 | 26:44:6:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf عِزَّةِ) |
| 38 | 26:48:3 | 26:48:3:2 | هَٰرُونَ | ACC → **GEN** | ma'tûf: رَبِّ مُوسَىٰ وَهَٰرُونَ — مُوسَى muzâfun ileyh (7:122 aynı dizge GEN etiketli) |
| 39 | 26:95:2 | 26:95:2:1 | إِبْلِيسَ | ACC → **GEN** | muzâfun ileyh (muzâf جُنُودُ) |
| 40 | 27:15:3 | 27:15:3:1 | دَاوُۥدَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil ءَاتَيْ) |
| 41 | 27:15:4 | 27:15:4:2 | سُلَيْمَٰنَ | GEN → **ACC** | ma'tûf (وَ); ma'tûfun aleyh adayı 27:15:3 دَاوُۥدَ → ACC [R6_nasb] |
| 42 | 27:36:3 | 27:36:3:1 | سُلَيْمَٰنَ | GEN → **ACC** | فَلَمَّا جَآءَ سُلَيْمَٰنَ — جَاءَ'nin mef'ûlü (fâil: elçi, müstetir zamir) |
| 43 | 28:3:6 | 28:3:6:2 | فِرْعَوْنَ | ACC → **GEN** | ma'tûf: مِن نَّبَإِ مُوسَىٰ وَفِرْعَوْنَ — مُوسَى muzâfun ileyh |
| 44 | 28:8:3 | 28:8:3:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf ءَالُ) |
| 45 | 28:9:3 | 28:9:3:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf ٱمْرَأَتُ) |
| 46 | 28:76:2 | 28:76:2:1 | قَٰرُونَ | GEN → **ACC** | إِنَّ ismi |
| 47 | 29:27:3 | 29:27:3:1 | إِسْحَٰقَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil وَهَبْ) |
| 48 | 29:27:4 | 29:27:4:2 | يَعْقُوبَ | GEN → **ACC** | ma'tûf (وَ); ma'tûfun aleyh adayı 29:27:3 إِسْحَٰقَ → ACC [R6_nasb] |
| 49 | 29:39:1 | 29:39:1:2 | قَٰرُونَ | GEN → **ACC** | ma'tûf: 29:38 وَعَادًا وَثَمُودَا۟ (mansub) üzerine; aynı ayette وَفِرْعَوْنَ وَهَٰمَٰنَ ACC etiketli |
| 50 | 29:54:4 | 29:54:4:1 | جَهَنَّمَ | GEN → **ACC** | إِنَّ ismi |
| 51 | 31:12:3 | 31:12:3:1 | لُقْمَٰنَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil ءَاتَيْ) |
| 52 | 32:13:12 | 32:13:12:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَمْلَأَ) |
| 53 | 33:13:6 | 33:13:6:1 | يَثْرِبَ | ACC → **GEN** | muzâfun ileyh (muzâf أَهْلَ) |
| 54 | 34:10:3 | 34:10:3:1 | دَاوُۥدَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil ءَاتَيْ) |
| 55 | 34:13:7 | 34:13:7:2 | تَمَٰثِيلَ | ACC → **GEN** | ma'tûf (وَ); ma'tûfun aleyh adayı 34:13:6 مَّحَٰرِيبَ → GEN [R3_cer] |
| 56 | 36:60:5 | 36:60:5:1 | ءَادَمَ | ACC → **GEN** | muzâfun ileyh (muzâf بَنِىٓ) |
| 57 | 37:46:1 | 37:46:1:1 | بَيْضَآءَ | ACC → **GEN** | na't: 37:45 بِكَأْسٍ مِّن مَّعِينٍۭ → بَيْضَآءَ — كَأْس (بِ ile mecrur) sıfatı, fetha ile mecrur |
| 58 | 37:114:5 | 37:114:5:2 | هَٰرُونَ | ACC → **GEN** | ma'tûf (وَ); ma'tûfun aleyh adayı 37:114:4 مُوسَىٰ → GEN [yuzey] |
| 59 | 37:120:4 | 37:120:4:2 | هَٰرُونَ | ACC → **GEN** | ma'tûf (وَ); ma'tûfun aleyh adayı 37:120:3 مُوسَىٰ → GEN [yuzey] |
| 60 | 37:123:2 | 37:123:2:1 | إِلْيَاسَ | GEN → **ACC** | إِنَّ ismi |
| 61 | 37:139:2 | 37:139:2:1 | يُونُسَ | GEN → **ACC** | إِنَّ ismi |
| 62 | 38:30:3 | 38:30:3:1 | سُلَيْمَٰنَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil وَهَبْ) |
| 63 | 38:34:3 | 38:34:3:1 | سُلَيْمَٰنَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil فَتَ) |
| 64 | 38:41:3 | 38:41:3:1 | أَيُّوبَ | GEN → **ACC** | bedel: وَٱذْكُرْ عَبْدَنَآ أَيُّوبَ — عَبْدَنَا (ٱذْكُرْ'un mef'ûlü) bedeli |
| 65 | 38:45:4 | 38:45:4:2 | إِسْحَٰقَ | GEN → **ACC** | ma'tûf: إِبْرَٰهِيمَ (عِبَٰدَنَآ'dan bedel, ACC) üzerine |
| 66 | 38:45:5 | 38:45:5:2 | يَعْقُوبَ | GEN → **ACC** | ma'tûf: إِبْرَٰهِيمَ (عِبَٰدَنَآ'dan bedel, ACC) üzerine |
| 67 | 38:56:1 | 38:56:1:1 | جَهَنَّمَ | GEN → **ACC** | bedel: 38:55 لَشَرَّ مَـَٔابٍ (inne'nin ismi) → جَهَنَّمَ; ya da iştiğal (يَصْلَوْنَهَا) — iki tahlilde de mansub |
| 68 | 38:85:2 | 38:85:2:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَمْلَأَ) |
| 69 | 39:23:7 | 39:23:7:1 | مَّثَانِىَ | NOM → **ACC** | na't: كِتَٰبًا مُّتَشَٰبِهًا مَّثَانِىَ — كِتَابًا (mansub) sıfatı; mevcut NOM etiketi fetha yüzeyiyle de çelişiyor |
| 70 | 40:24:3 | 40:24:3:2 | هَٰمَٰنَ | ACC → **GEN** | ma'tûf (وَ); ma'tûfun aleyh adayı 40:24:2 فِرْعَوْنَ → GEN [R3_cer] |
| 71 | 40:28:6 | 40:28:6:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf ءَالِ) |
| 72 | 40:37:20 | 40:37:20:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf كَيْدُ) |
| 73 | 40:45:8 | 40:45:8:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf ـَٔالِ) |
| 74 | 40:46:11 | 40:46:11:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf ءَالَ) |
| 75 | 40:60:12 | 40:60:12:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil يَدْخُلُ) |
| 76 | 41:50:7 | 41:50:7:1 | ضَرَّآءَ | ACC → **GEN** | muzâfun ileyh (muzâf بَعْدِ) |
| 77 | 43:51:10 | 43:51:10:1 | مِصْرَ | ACC → **GEN** | muzâfun ileyh (muzâf مُلْكُ) |
| 78 | 43:57:4 | 43:57:4:1 | مَرْيَمَ | ACC → **GEN** | muzâfun ileyh (muzâf ٱبْنُ) |
| 79 | 44:17:5 | 44:17:5:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf قَوْمَ) |
| 80 | 48:6:19 | 48:6:19:1 | جَهَنَّمَ | GEN → **ACC** | nasb: fiilin mef'ûlü (amil أَعَدَّ) |
| 81 | 53:20:1 | 53:20:1:2 | مَنَوٰةَ | GEN → **ACC** | ma'tûf: أَفَرَءَيْتُمُ ٱللَّٰتَ وَٱلْعُزَّىٰ وَمَنَوٰةَ — ٱللَّات (رَأَيْتُم'ün mef'ûlü) üzerine |
| 82 | 54:41:4 | 54:41:4:1 | فِرْعَوْنَ | ACC → **GEN** | muzâfun ileyh (muzâf ءَالَ) |
| 83 | 56:18:2 | 56:18:2:2 | أَبَارِيقَ | ACC → **GEN** | ma'tûf (وَ); ma'tûfun aleyh adayı 56:18:1 أَكْوَابٍ → GEN [yuzey] |
| 84 | 57:27:9 | 57:27:9:1 | مَرْيَمَ | ACC → **GEN** | muzâfun ileyh (muzâf ٱبْنِ) |
<!-- /tablo -->

## 6. Tartışmalılar (ayrıntılı)

<!-- tablo:tartismali -->
| # | tür | adres | morph adresi | segment | mevcut | tahlil A (eğilim) | tahlil B |
|---|---|---|---|---|---|---|---|
| 1 | 968 | 12:43:15 | 12:43:15:1 | يَابِسَٰتٍ | GEN | **ACC** — na't: وَأُخَرَ يَابِسَٰتٍ — أُخَر, سَبْعَ (أَرَىٰ'nın mef'ûlü) üzerine ma'tûf ise ('ve yedi başka kuru') mansub | GEN — na't: أُخَر, سُنۢبُلَٰتٍ üzerine ma'tûf ise mecrur — mevcut etiket bu tahlile uyar |
| 2 | 968 | 72:23:5 | 72:23:5:2 | رِسَٰلَٰتِ | GEN | **ACC** — ma'tûf: إِلَّا بَلَٰغًا مِّنَ ٱللَّهِ وَرِسَٰلَٰتِهِۦ — بَلَاغًا (müstesnâ, mansub) üzerine: 'Allah'tan tebliğ ve O'nun risaletleri(ni tebliğ)' | GEN — ma'tûf: مِّنَ ٱللَّهِ'deki lafzatullah üzerine: 'Allah'tan ve O'nun risaletlerinden (gelen) tebliğ' — mevcut etiket bu tahlile uyar |
| 3 | 1038 | 2:200:9 | 2:200:9:1 | أَشَدَّ | GEN | **ACC** — كَذِكْرِكُمْ öbeği mahzûf mastarın sıfatı (ذِكْرًا كَذِكْرِكُمْ) / hâl, mahallen mansub; أَشَدَّ bu mahalle ma'tûf → mansub; ذِكْرًا temyiz. 4:77 ile aynı yapı, aynı eğilim | GEN — atıf: كُم zamirine (ذِكْر'in muzâfun ileyhine) ya da ذِكْر'e — fetha ile mecrur; zamire atıf câr tekrarlanmadan (Basra'da zayıf), ذِكْر'e atıf temyizle çakışır |
| 4 | 1038 | 4:77:25 | 4:77:25:1 | أَشَدَّ | ACC | **ACC** — كَخَشْيَةِ ٱللَّهِ öbeği mahzûf mastarın sıfatı (خَشْيَةً كَخَشْيَةِ ٱللَّهِ) / hâl, mahallen mansub; أَشَدَّ bu mahalle ma'tûf → mansub; خَشْيَةً temyiz. 2:200 ile aynı yapı, aynı eğilim | GEN — atıf: خَشْيَة'ya (كَ ile mecrur) — fetha ile mecrur; ardından gelen temyiz خَشْيَةً ile çakışır |
| 5 | 1038 | 10:61:34 | 10:61:34:1 | أَصْغَرَ | ACC | **ACC** — لَا nâfiye li'l-cins ismi: وَلَآ أَصْغَرَ مِن ذَٰلِكَ — fetha üzere mebnî, mahallen mansub — mevcut etiket | GEN — ma'tûf: مِن مِّثْقَالِ ذَرَّةٍ'deki مِثْقَال'e lafzen atıf, fetha ile mecrur |
| 6 | 1038 | 10:61:38 | 10:61:38:1 | أَكْبَرَ | ACC | **ACC** — لَا nâfiye li'l-cins ismi: وَلَآ أَكْبَرَ إِلَّا فِى كِتَٰبٍ — fetha üzere mebnî, mahallen mansub — mevcut etiket | GEN — ma'tûf: مِن مِّثْقَالِ ذَرَّةٍ'deki مِثْقَال'e lafzen atıf, fetha ile mecrur |
| 7 | 1038 | 11:71:9 | 11:71:9:1 | يَعْقُوبَ | GEN | **ACC** — mahzûf fiilin mef'ûlü: وَمِن وَرَآءِ إِسْحَٰقَ يَعْقُوبَ — 've İshak'ın ardından Yakub'u (müjdeledik / bağışladık)' | GEN — إِسْحَاق üzerine ma'tûf (araya câr-mecrur girdiği için Basra nahvinde zayıf sayılan tahlil) — mevcut etiket bu tahlile uyar |
| 8 | 1038 | 12:43:14 | 12:43:14:2 | أُخَرَ | NOM | **ACC** — ma'tûf: أَرَىٰ سَبْعَ بَقَرَٰتٍ ... وَسَبْعَ سُنۢبُلَٰتٍ خُضْرٍ وَأُخَرَ — سَبْعَ (mef'ûl) üzerine ('ve yedi başka') | GEN — ma'tûf: سُنۢبُلَٰتٍ (muzâfun ileyh, mecrur) üzerine — mevcut NOM etiketi iki tahlille de uyuşmaz (fetha yüzeyi ref' olamaz) |
| 9 | 1038 | 58:7:30 | 58:7:30:1 | أَكْثَرَ | ACC | **ACC** — لَا nâfiye li'l-cins ismi: وَلَآ أَدْنَىٰ مِن ذَٰلِكَ وَلَآ أَكْثَرَ — fetha üzere mebnî, mahallen mansub — mevcut etiket | GEN — ma'tûf: مَا يَكُونُ مِن نَّجْوَىٰ'deki نَجْوَى'ya lafzen atıf (مِن zâide ile mecrur), fetha ile mecrur |
<!-- /tablo -->

Notlar:
- **12:43:14 أُخَرَ:** mevcut **NOM etiketi kesin yanlış** (fetha yüzeyi ref' olamaz; iki tahlilin hiçbiri NOM vermez). Tartışma yalnız ACC / GEN arasındadır; kullanıcı hangisini seçerse seçsin NOM değişir.
- **2:200:9 ve 4:77:25 (denetim C-C2):** aynı yapı (كَ + mastar + أَوْ أَشَدَّ + temyiz). İlk sürümde eğilim iki ayette farklıydı ve ikisinde de mevcut etikete eşitti, yani morph'u izlemişti. Morph etiketine bakılmadan yeniden tahlil edildi: iki vaka için **tek eğilim ACC** (كَ-öbeğinin mansub mahalline atıf; GEN okuması temyizle çakışır ya da câr tekrarlanmadan zamire atıf gerektirir). Bu yüzden 2:200'de eğilim artık mevcut etiketten (GEN) farklıdır. İkisi kullanıcıya birlikte sorulmalı.
- 10:61 ve 58:7'de mevcut ACC, لَا nâfiye li'l-cins tahliline (mahallen mansub) uyar; üçü aynı yapı, eğilim üçünde de ACC.

## 7. Kontroller

**Örneklem** (`random.Random(20261208).sample`, çerçevenin tamamından 15; elle doğrulama ayet metni okunarak). **Beyan: kör değil** — "elle" sütunu, betiğin önerisi görüldükten sonra dolduruldu; bu yüzden betikten bağımsız bir doğrulama olarak değil, gözden geçirme olarak okunmalı. Kör tekrar için denetçiye yalnız adres + ayet metni verilmesi önerilir.

| # | tür | adres | segment | mevcut | betik | elle | uyum | not |
|---|---|---|---|---|---|---|---|---|
| 1 | 968 | 26:57:3 | جَنَّٰتٍ | GEN | GEN | GEN | evet | مِّن جَنَّٰتٍ وَعُيُونٍ — harf-i cer |
| 2 | 1038 | 17:59:12 | ثَمُودَ | GEN | ACC | ACC | evet | وَءَاتَيْنَا ثَمُودَ ٱلنَّاقَةَ — ءَاتَى'nin birinci mef'ûlü |
| 3 | 1038 | 3:35:4 | عِمْرَٰنَ | GEN | GEN | GEN | evet | ٱمْرَأَتُ عِمْرَٰنَ — muzâfun ileyh |
| 4 | 968 | 30:25:2 | ءَايَٰتِ | GEN | GEN | GEN | evet | وَمِنْ ءَايَٰتِهِۦٓ — harf-i cer |
| 5 | 968 | 4:124:4 | صَّٰلِحَٰتِ | GEN | GEN | GEN | evet | مِنَ ٱلصَّٰلِحَٰتِ — harf-i cer |
| 6 | 1038 | 60:1:8 | أَوْلِيَآءَ | ACC | ACC | ACC | evet | لَا تَتَّخِذُوا۟ عَدُوِّى وَعَدُوَّكُمْ أَوْلِيَآءَ — ikinci mef'ûl |
| 7 | 1038 | 10:66:17 | شُرَكَآءَ | ACC | ACC | ACC | evet | يَدْعُونَ مِن دُونِ ٱللَّهِ شُرَكَآءَ — يَدْعُونَ'un mef'ûlü |
| 8 | 968 | 46:7:5 | بَيِّنَٰتٍ | GEN | ACC | ACC | evet | ءَايَٰتُنَا بَيِّنَٰتٍ — hâl |
| 9 | 968 | 15:75:4 | ءَايَٰتٍ | GEN | ACC | ACC | evet | إِنَّ فِى ذَٰلِكَ لَءَايَٰتٍ — inne'nin muahhar ismi |
| 10 | 1038 | 28:8:9 | فِرْعَوْنَ | ACC | ACC | ACC | evet | إِنَّ فِرْعَوْنَ — inne'nin ismi |
| 11 | 968 | 42:53:7 | سَّمَٰوَٰتِ | GEN | GEN | GEN | evet | مَا فِى ٱلسَّمَٰوَٰتِ — harf-i cer |
| 12 | 968 | 27:93:5 | ءَايَٰتِ | GEN | ACC | ACC | evet | سَيُرِيكُمْ ءَايَٰتِهِۦ — ikinci mef'ûl |
| 13 | 968 | 29:61:5 | سَّمَٰوَٰتِ | GEN | ACC | ACC | evet | مَّنْ خَلَقَ ٱلسَّمَٰوَٰتِ — mef'ûl |
| 14 | 968 | 42:33:12 | ءَايَٰتٍ | GEN | ACC | ACC | evet | إِنَّ فِى ذَٰلِكَ لَءَايَٰتٍ — inne'nin muahhar ismi |
| 15 | 968 | 64:4:4 | سَّمَٰوَٰتِ | GEN | GEN | GEN | evet | مَا فِى ٱلسَّمَٰوَٰتِ — harf-i cer |

Sonuç: 15 / 15 uyumlu. Örneklemde 6 kesin düzeltme, 9 doğru etiket var; 5 vaka R1 / R3 (tek tek okunmayan) kuralından.

**Ters kontrol (968):** ACC etiketli kesreli -ات tokenlerinde kuralın ACC dışı dediği 16 vaka elle okundu (2:185:9, 6:99:25, 7:32:9, 19:73:5, 33:35:9, 33:35:11, 33:35:13, 33:35:15, 33:35:17, 66:5:10, 66:5:11, 66:5:12, 66:5:13, 66:5:14, 66:5:15, 66:5:16); hepsinde mevcut ACC doğru (hâl, mansub ada atıf, mansub ada sıfat). Ters yönde hata: 0.

**Sızıntı kontrolü (1038):** sınıf dışı kalan, fetha ile biten, ACC etiketli bir ad doğrudan harf-i cer arkasında mı? 0. (Munsarif ad cer konumunda fetha alamaz; çıksaydı sınıf kuralı bir gayr-i munsarifi kaçırmış olurdu.)

**Munsarif kontrol (özel ad):** tenvinli PN tokenlerinde (لُوطًا، نُوحًا، هُودًا، عَادٍ …) etiket yüzeyle uyumlu mu? 163 / 163 uyumlu. Örnek: 37:133 وَإِنَّ لُوطًا لَّمِنَ ٱلْمُرْسَلِينَ — لُوطًا ACC (doğru); aynı kalıpta 37:123 إِلْيَاسَ ve 37:139 يُونُسَ GEN (kesin listede). Hata, tenvinin olmadığı yerde toplanıyor.

## 8. Etki: aktör rol alanı ve defter i'râb alanı

`betikler/aktor.py` rolü i'râbdan türetir (NOM → fail, ACC → meful, GEN → mecrur). Kesin düzeltmeler uygulanırsa, ayet başına rol kümesi değişen (ayet, özel ad) çifti: **72**; bunların **53**'i `tablolar/aktor_tablosu.json`'da kayıtlı (kişi / gayb / kavim), kalanı yer / kitap adı (ör. جَهَنَّم; yalnız defter `rol` alanını etkiler).

<!-- tablo:aktor -->
| # | ayet | özel ad | eski rol | yeni rol | aktor_tablosu |
|---|---|---|---|---|---|
| 1 | 9:31 | مَرْيَم | meful | mecrur | var |
| 2 | 9:49 | جَهَنَّم | mecrur | meful | — |
| 3 | 11:97 | فِرْعَوْن | mecrur, meful | mecrur | var |
| 4 | 11:119 | جَهَنَّم | mecrur | meful | — |
| 5 | 12:38 | إِبْراهِيم | meful | mecrur | var |
| 6 | 12:58 | يُوسُف | meful | mecrur | var |
| 7 | 12:94 | يُوسُف | meful | mecrur | var |
| 8 | 14:6 | فِرْعَوْن | meful | mecrur | var |
| 9 | 14:29 | جَهَنَّم | mecrur | meful | — |
| 10 | 14:39 | إِسْحاق | mecrur | meful | var |
| 11 | 15:43 | جَهَنَّم | mecrur | meful | — |
| 12 | 17:8 | جَهَنَّم | mecrur | meful | — |
| 13 | 17:18 | جَهَنَّم | mecrur | meful | — |
| 14 | 17:55 | داوُد | mecrur | meful | var |
| 15 | 17:59 | ثَمُود | mecrur | meful | var |
| 16 | 17:63 | جَهَنَّم | mecrur | meful | — |
| 17 | 17:70 | آدَم | meful | mecrur | var |
| 18 | 18:100 | جَهَنَّم | mecrur | meful | — |
| 19 | 18:102 | جَهَنَّم | mecrur | meful | — |
| 20 | 21:29 | جَهَنَّم | mecrur | meful | — |
| 21 | 21:72 | إِسْحاق | mecrur | meful | var |
| 22 | 21:72 | يَعْقُوب | mecrur | meful | var |
| 23 | 21:78 | داوُد | mecrur | meful | var |
| 24 | 21:78 | سُلَيْمان | mecrur | meful | var |
| 25 | 21:79 | سُلَيْمان | mecrur | meful | var |
| 26 | 21:83 | أَيُّوب | mecrur | meful | var |
| 27 | 21:85 | إِدْرِيس | mecrur | meful | var |
| 28 | 23:50 | مَرْيَم | meful | mecrur | var |
| 29 | 26:11 | فِرْعَوْن | meful | mecrur | var |
| 30 | 26:44 | فِرْعَوْن | meful | mecrur | var |
| 31 | 26:48 | هارُون | meful | mecrur | var |
| 32 | 26:95 | إِبْلِيس | meful | mecrur | var |
| 33 | 27:15 | داوُد | mecrur | meful | var |
| 34 | 27:15 | سُلَيْمان | mecrur | meful | var |
| 35 | 27:36 | سُلَيْمان | mecrur | meful | var |
| 36 | 28:3 | فِرْعَوْن | meful | mecrur | var |
| 37 | 28:8 | فِرْعَوْن | meful | mecrur, meful | var |
| 38 | 28:9 | فِرْعَوْن | meful | mecrur | var |
| 39 | 28:76 | قارُون | mecrur | meful | var |
| 40 | 29:27 | إِسْحاق | mecrur | meful | var |
| 41 | 29:27 | يَعْقُوب | mecrur | meful | var |
| 42 | 29:39 | قارُون | mecrur | meful | var |
| 43 | 29:54 | جَهَنَّم | mecrur | meful | — |
| 44 | 31:12 | لُقْمان | mecrur | meful | var |
| 45 | 32:13 | جَهَنَّم | mecrur | meful | — |
| 46 | 33:13 | يَثْرِب | meful | mecrur | — |
| 47 | 34:10 | داوُد | mecrur | meful | var |
| 48 | 36:60 | آدَم | meful | mecrur | var |
| 49 | 37:114 | هارُون | meful | mecrur | var |
| 50 | 37:120 | هارُون | meful | mecrur | var |
| 51 | 37:123 | إِلْياس | mecrur | meful | var |
| 52 | 37:139 | يُونُس | mecrur | meful | var |
| 53 | 38:30 | سُلَيْمان | mecrur | meful | var |
| 54 | 38:34 | سُلَيْمان | mecrur | meful | var |
| 55 | 38:41 | أَيُّوب | mecrur | meful | var |
| 56 | 38:45 | إِسْحاق | mecrur | meful | var |
| 57 | 38:45 | يَعْقُوب | mecrur | meful | var |
| 58 | 38:56 | جَهَنَّم | mecrur | meful | — |
| 59 | 38:85 | جَهَنَّم | mecrur | meful | — |
| 60 | 40:24 | هامان | meful | mecrur | var |
| 61 | 40:28 | فِرْعَوْن | meful | mecrur | var |
| 62 | 40:37 | فِرْعَوْن | mecrur, meful | mecrur | var |
| 63 | 40:45 | فِرْعَوْن | meful | mecrur | var |
| 64 | 40:46 | فِرْعَوْن | meful | mecrur | var |
| 65 | 40:60 | جَهَنَّم | mecrur | meful | — |
| 66 | 43:51 | مِصْر | meful | mecrur | — |
| 67 | 43:57 | مَرْيَم | meful | mecrur | var |
| 68 | 44:17 | فِرْعَوْن | meful | mecrur | var |
| 69 | 48:6 | جَهَنَّم | mecrur | meful | — |
| 70 | 53:20 | مَناة | mecrur | meful | — |
| 71 | 54:41 | فِرْعَوْن | meful | mecrur | var |
| 72 | 57:27 | مَرْيَم | meful | mecrur | var |
<!-- /tablo -->

Defter `irab` alanı (`betikler/defter2.py`, ayet başına NOM / ACC / GEN sayımı): kesin düzeltmeler 221 ayetin sayımını değiştirir; net kayma ACC +166, GEN -165, NOM -1.

Okuma kayıtlarına geçmiş örnek: `notlar/okuma_metni.json` 37:114 ölçüm satırı "adlı هارُون 5. sırada (kisi, rol meful)", 37:123 "adlı إِلْياس … rol mecrur" diyor; bağlam 37:114'te mecrur, 37:123'te mansub.

## 9. Ek gözlemler (aranırken bulundu; aday; çerçeve dışı, öneri listesine girmez)

1. **-ات + damme, etiket GEN (12 token):** 9:67:2, 9:71:2, 18:46:6, 18:46:7, 19:76:6, 19:76:7, 37:48:2, 38:31:5, 38:52:2, 39:38:22, 39:38:29, 57:13:4. Yüzey ref' (damme); hepsi mübtedâ / ma'tûf / haber konumunda. Üçüncü bir etiket yönü (GEN → NOM); ayrı borç önerilir.
2. **Fetha + NOM, gayr-i munsarif sınıfı dışı (9 aday token; elle: 5 etiket yanlış görünüyor, 4 nun / harf fethası, etiket doğru ya da ayrı konu):** 8:65:10 عِشْرُونَ — nun fethası, i'râb harekesi değil; NOM doğru (ek gözlemden düşer); 10:41:9 بَرِيٓـُٔونَ — sâlim çoğul nunu; NOM doğru; 15:2:1 رُّبَمَا — رُبَّ harfi; etiket ayrı konu; 18:18:6 ذَاتَ ٱلْيَمِينِ — zarf, mansub; NOM etiketi yanlış görünüyor (ayrı borç); 18:18:8 وَذَاتَ ٱلشِّمَالِ — zarfa ma'tûf, mansub; NOM etiketi yanlış görünüyor (ayrı borç); 27:60:13 حَدَآئِقَ ذَاتَ بَهْجَةٍ — mansub حَدَائِق sıfatı; NOM etiketi yanlış görünüyor (ayrı borç); 27:66:14 عَمُونَ — sâlim çoğul nunu; NOM doğru; 33:30:1 يَٰنِسَآءَ ٱلنَّبِىِّ — muzâf münâdâ, mansub; NOM etiketi yanlış görünüyor (ayrı borç); 55:33:1 يَٰمَعْشَرَ ٱلْجِنِّ — muzâf münâdâ, mansub; NOM etiketi yanlış görünüyor (ayrı borç).
3. **Elif-i maksûre ile biten adlar (مُوسَى، عِيسَى):** hareke görünmediği için çerçeve dışı. Elle okumada mansub / mecrur konumda NOM etiketli örnekler görüldü (21:48 ءَاتَيْنَا مُوسَىٰ; 26:48 رَبِّ مُوسَىٰ; 28:3 مِن نَّبَإِ مُوسَىٰ). Sayılmadı: KAPATILAMAZ (bu taramada). Aktör rol alanını aynı yoldan etkiler.
4. **Defter `irab` sayımı edatları da sayıyor:** `defter2.py` ACC'yi her segmentte arıyor; morph inne ailesi edatlarını (إِنَّ، أَنَّ، لَعَلَّ …) da `ACC` özelliğiyle etiketliyor → 2292 edat segmenti ACC sayımına giriyor. Araç açığı; metin örüntüsü kanıtı olarak kullanılmamalı.
5. **Konum (968):** nasb konumunda kesreli -ات tokenlerinin GEN etiketli (kesin listedeki) ve ACC etiketli (doğru) sayıları sûre aralığına göre: 1–8: GEN 0, ACC 115; 9–50: GEN 162, ACC 61; 51–114: GEN 0, ACC 47. Kesin ACC düzeltmesi geçen sûreler: 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 45, 46, 47, 48, 50. **Konum (1038):** kesin düzeltme geçen sûreler: 9, 10, 11, 12, 14, 15, 17, 18, 21, 23, 24, 26, 27, 28, 29, 31, 32, 33, 34, 36, 37, 38, 39, 40, 41, 43, 44, 48, 53, 54, 56, 57. Sûre aralıkları betikte önceden sabit (1–8 / 9–50 / 51–114) değil, listeye bakıldıktan sonra seçildi; bu yüzden yalnız konum betimlemesidir, neden iddiası ve test yok. Aday: morph i'râb etiketinin sûre bloklarına göre farklı yollarla üretilmiş olabileceği metin tarihçisi / korpus dilbilimcisine soru olarak.

## 10. Karar kartı

**Soru:** Bu taramanın kesin düzeltmeleri morfoloji katmanına nasıl girsin? (Seviye 3 — `morph_duzeltme.json`)

Örnek ayetler (Türkçe: çalışma meali, `notlar/okuma_metni.json`; Diyanet değil):

- **37:114** وَلَقَدْ مَنَنَّا عَلَىٰ مُوسَىٰ وَهَٰرُونَ — "Andolsun, Mûsâ'ya ve Hârûn'a da lütufta bulunduk."  
  هَٰرُونَ: `عَلَىٰ` harf-i cerine bağlı مُوسَىٰ'ya ma'tûf → mecrur (fetha ile, gayr-i munsarif). Morph: ACC → aktör alanı "meful".
- **9:72** وَعَدَ ٱللَّهُ ٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ جَنَّٰتٍۢ تَجْرِى مِن تَحْتِهَا ٱلْأَنْهَٰرُ خَٰلِدِينَ فِيهَا وَمَسَٰكِنَ طَيِّبَةًۭ فِى جَنَّٰتِ عَدْنٍۢ ۚ وَرِضْوَٰنٌۭ مِّنَ ٱللَّهِ أَكْبَرُ ۚ ذَٰلِكَ هُوَ ٱلْفَوْزُ ٱلْعَظِيمُ — "Allah, mümin erkeklere ve mümin kadınlara, içinde ebedî kalacakları, altından ırmaklar akan cennetler ve Adn cennetlerinde güzel meskenler vaad etti. Allah'tan bir hoşnutluk ise daha büyüktür. Büyük kurtuluş işte budur."  
  ٱلْمُؤْمِنَٰتِ (وَعَدَ'nin mef'ûlüne ma'tûf) ve جَنَّٰتٍ (ikinci mef'ûl) → mansub (kesra ile). Morph: ikisi de GEN.

- **(a)** Liste olduğu gibi `morph_duzeltme.json`'a işlensin: 246 kesin kayıt (968: 162, 1038: 84), eşleme morph adresiyle, `cikar` / `yaz` biçiminde; 9 tartışmalı ayrı listede bekler, her biri ayrıca sorulur (4'inde eğilim mevcut etiketle aynı, değişiklik gerekmez; 5'inde eğilim farklı: 12:43:15, 72:23:5, 2:200:9, 11:71:9, 12:43:14).
- **(b)** Morph katmanına dokunulmasın; ayrı bir `irab_islev` alanı (token başına bağlamdan i'râb) kurulsun; aktör / defter yalnız bu alanı okusun.
- **(c)** Başka: ör. (a) ile birlikte ek gözlem 1'deki 12 GEN → NOM vakası da aynı paketle işlensin; ya da elif-i maksûre (§9.3) taraması bitene kadar bekletilsin.

**Dilbilimcinin eğilimi: (a).** Gerekçe: hata morfolojik etiketin kendisinde; mevcut üst katman ilkesi (md. 54k) tam bu iş için kuruldu, geri izlenebilir (her kayıt morph adresi + gerekçe). (b) ikinci bir i'râb kaynağı yaratır, iki alanın hangisinin okunacağı her betikte ayrı karar olur. Tartışmalılar (a)'da da ayrı sorulmalı; ek gözlem 1 kesin nitelikte (yüzey damme) ama bu taramanın çerçevesi dışında kaldığı için ayrı onay ister.

**Sade: bu seçim neyi değiştirir?** (a) seçilirse morfoloji etiketini okuyan her sayım (aktör rolleri, defter i'râb sayıları) 246 kelimede yeni etiketi görür; örneğin Hârûn 37:114'te 'nesne' değil 'harf-i cerle bağlı ad' sayılır. (b) seçilirse eski etiket kalır, yeni bilgi yanında durur; hangi sayımın yeniyi kullanacağı tek tek kararlaştırılır.

## 11. Sayı sınaması

| denetim | belge / JSON | beklenen | sonuç |
|---|---|---|---|
| §4/§5 968 kesin satır = özet | 162 | 162 | tutarlı |
| JSON 968 kesin = özet | 162 | 162 | tutarlı |
| JSON 968 tartışmalı = özet | 2 | 2 | tutarlı |
| JSON 968 doğru = özet | 500 | 500 | tutarlı |
| 968 çerçeve = kesin+tartışmalı+doğru | 664 | 664 | tutarlı |
| §1 satırı belgede (968) | 1 | 1 | tutarlı |
| §3 satırı belgede (968) | 1 | 1 | tutarlı |
| §4/§5 1038 kesin satır = özet | 84 | 84 | tutarlı |
| JSON 1038 kesin = özet | 84 | 84 | tutarlı |
| JSON 1038 tartışmalı = özet | 7 | 7 | tutarlı |
| JSON 1038 doğru = özet | 600 | 600 | tutarlı |
| 1038 çerçeve = kesin+tartışmalı+doğru | 691 | 691 | tutarlı |
| §1 satırı belgede (1038) | 1 | 1 | tutarlı |
| §3 satırı belgede (1038) | 1 | 1 | tutarlı |
| §6 tartışmalı satır = özet | 9 | 9 | tutarlı |
| §8 aktör satır = JSON | 72 | 72 | tutarlı |
| §10 (a) kesin toplamı | 246 | 246 | tutarlı |
| örneklem uyumu (meta = tablo) | 15 | 15 | tutarlı |

Sınama sonucu: **GEÇTİ** (18 denetim). Belge ve JSON aynı koşuda, aynı sayım nesnesinden yazıldı.
