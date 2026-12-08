# Denetçi raporu — Aile 3 Aşama 1, K7 liste ayetleri, yeniden denetim (rapor K7-2)

**Tarih:** 2026-12-09 · **Denetlenen:** git eb331ec4, yani `betikler/aile3_k7_liste.py` (ad6296dd…), `tablolar/aile3_k7_liste.json` (cbb06230…), `notlar/ekip_masasi/aile3_asama1/dilbilimci_k7_2.md`.
Karşılaştırma: `tablolar/aile3_k7_liste_TASLAK.json` (fc097bb3…). Ölçüt: KARARLAR md. 116 ve md. 117 ("(b) Geniş okuma — 68 ayet"). Önceki rapor: `rapor_aile3_k7_1.md` (KALIR, Z-1…Z-4).
**Körlük:** `aile3_t3.py` çalıştırılmadı, `ciktilar/aile3/` açılmadı, harf dizisi istatistiği hesaplanmadı. Yalnız morph etiketleri, ayet kimlikleri ve dosya SHA'ları kullanıldı.
`ONKAYIT_aile3_asama1.md` yalnız grep ile okundu, değiştirilmedi.

## 1. SHA ve tekrarlanabilirlik: tutuyor
- Betik ad6296dd3742b2dbceb43850d8227742d0c07286a4e006844a5daea746318f16, liste cbb0623070159dd688bc9ef3787fabb3c69f4b89cefe7e65b4b77aa4a8551143. İkisi de görevdeki değerle aynı, `git status` temiz.
- Beş koşu yapıldı, dördü `/tmp` altındaki girdi kopyalarıyla: (i) cwd `/tmp`, `PYTHONHASHSEED=0`, KOK argümanı; (ii) cwd `/`, `=1`, argümanla; (iii) betiğin `/tmp` kopyası, cwd `/home`, `=42`,
  argümansız (KOK `__file__`'dan türetildi); (iv) cwd `/tmp/k7r_C`, `=987`, argümansız. **Açıklama:** (iv) KOK'u `__file__`'dan türettiği için depo dosyasının üstüne yazdı. Bayt eşit olduğu için
  depo SHA'sı değişmedi; koşudan önceki ve sonraki 7 dosyanın SHA listesi `diff` ile 0 fark verdi. Kalan üç çıktı da cbb06230…. Bayt eşitlik tutuyor.
- `_meta.betik_sha256` ve dört `girdi_sha256` gerçek dosyalarla eşit. Girdiler 710c1d3a'dan beri değişmedi.
- `liste_kimlik_ozeti` yeniden hesaplandı (sha256('\n'.join(liste[*].ayet)), sonda satır sonu yok): 52b0cfbc543a6b7a5fad4b7b62fc75092a62248c07ac290260227ac084a3a976, eşit. `ayet_sayisi` 68, kimlikler tekil ve mushaf sırasında.

## 2. Z-1 (lemma sabitleri): KAPANDI
- Altı sabitin altısı da `kopya()` ile morph token'ından alınıyor: و 1:5:3:1, ف 2:18:4:1, أَو 2:19:1:1, ثُمّ 2:28:7:1, أَم 2:6:7:1, kasem و 4:65:2:1. Her biri için ilk etiket assert'li,
  NFC assert'li, lemma kümesinde tam eşleşme ve beklenen biçimde geçiş sayısı > 0 kontrolleri var. Token'lar morph'ta tek tek doğrulandı.
- Mantıkta elle yazılmış başka Arapça sabit yok. Kalan Arapça yalnız yorum, `OLCUT_METNI` ve `SINIR` metinlerinde.
- Morph'taki CONJ envanteri: ayrı yazılanlar أَم 137, أَو 280, بَل 1, ثُمّ 338; önekliler و 8177, ف 517. Kümeler bu envanterle tutarlı.
- Not: `ARAPCA_LEMMA_SABITLERI <= LEMMA_KUMESI` assert'i kopyalama yüzünden zaten doğrudur. Asıl koruma `kopya()` içindeki etiket assert'i ve geçiş sayısı kontrolüdür. Bu yeterli.

## 3. md. 117 uygulaması: liste doğru, gerekçe metni yanlış (Z-5)
- Yeni `liste` taslak `liste` + {9:60}. Başka kimlik farkı yok. Ortak 67 kaydın bütün alanları taslakla aynı. 9:60 dizisi ٱلْفُقَرَآءِ، ٱلْمَسَٰكِينِ، ٱلْعَٰمِلِينَ، [عَلَيْهَا], ٱلْمُؤَلَّفَةِ: 4 GEN öğe. Bunu sağlayan kelime
  عَلَيْهَا (morph 9:60:6: `P|LEM:عَلَى` + `PRON|SUFF`).
- Betik içindeki assert'ler (dar okuma 67, fark yalnız 9:60) dış koşuda da tuttu. Dar okumadan geniş okumaya geçince en uzun dizi 19 ayette uzuyor. Eşiği geçen tek ayet 9:60.
  N ≥ 3 sayısı 179'dan 182'ye çıkıyor (3:55, 4:96, 9:21).
- **Ön ek biçimli harf-i cer (لَهُمْ، بِهِ): kod bunları bağımlı SAYMIYOR.** Morph bu kelimelerde zamiri ek olarak değil gövde olarak etiketliyor, `SUFF` yok:
  2:10:7 `لَ P|PREF|LEM:ل` + `هُمْ PRON|3MP`; 2:22:13 `بِ P|PREF|LEM:ب` + `هِۦ PRON|3MS`. `zamir_ekli_harf()` (sat. 128) ise `'SUFF' in sg['et']` arıyor.
  Tam tarama sonucu: kod ayrı yazılmış harf-i cer + zamir biçiminde 2098 kelimeyi bağımlı sayıyor, ön ek biçiminde 0 kelimeyi.
  Ölçüt metni (sat. 188), betiğin docstring'i (sat. 126) ve kart K7-2 ise "عَلَيْهَا، لَهُمْ، بِهِ" diyor. Ayrıntı Z-5'te.
- Varyantlar (depo dışında, `exec` ile; liste ve alan karşılaştırması):
  V1, yalnız ayrı yazılan harf + zamir: 68, fark yok (bugünkü kod fiilen bu).
  V2, yalnız ön ek biçimi: 67, 9:60 düşüyor.
  **V4, ön ek biçimi de dahil (`SUFF` şartı kaldırılmış; 1787 kelime daha): 68, kimlik farkı yok, 68 kaydın bütün alanları aynı. 10 ayetin dizisi uzuyor ve hiçbiri eşiği geçmiyor. Yalnız N ≥ 3 182'den 183'e çıkıyor.**
  V3, bağlaç önekli harf + zamir de bağımlı (وَلَهُمْ): 68, fark yok.
- md. 117 uyumu: kullanıcının seçtiği metin "zamir ekli harf-i cer de bağımlı kelime sayılır" diyor, ayrı yazılan ile ön ek biçimi arasında ayrım yapmıyor. لَهُمْ dilbilgisinde zamir ekli harf-i cerdir.
  Yani md. 117'ye sadık olan V4'tür. Bugünkü kod md. 117'yi sessizce daraltıyor ve kendi ölçüt metniyle çelişiyor. **Liste iki okumada da 68 ve aynı**, sorun yalnız metin ile kod arasında.

## 4. Z-2 (ölçüt metni kodu anlatıyor mu): Z-5 dışında KAPANDI
`OLCUT_METNI` [1]…[7] kodla satır satır karşılaştırıldı:
- Öğe tanımı (sat. 149–157): tutuyor.
- Bağlaç yalnız CONJ; REM / CIRC / SUP / RSLT / CAUS / COM önekleri atlanıyor (sat. 139–148): tutuyor.
- Ayrı bağlaç kelimesinden sonraki kelimenin bağlaçsız ve aynı durumda bir öğe olması gerekiyor; art arda iki bağlaç kesiyor (sat. 213–223): tutuyor.
- Bağlaçsız sıfat kuralı ve öncelik (sat. 231–234): tutuyor.
- Bağımlı (a) her GEN isim, (b) dizinin durumundaki sıfat, (c) eksiz harf-i cer: tutuyor. (c)'deki zamirli harf-i cer kısmı tutmuyor, bkz. Z-5.
- Kesme ve karar kuralları: tutuyor.
- REM vb. önekler kesici sayıldığında liste yine 68 (V6), yani bu kuralın metindeki anlatımı listeyi etkilemiyor.
- Küçük belirsizlik (Ö-7): kasem vâvlı ve öğe olabilen 28 kelime kodda **dizi başı olabiliyor**, metin [6] ise "keser" diyor. Kasem vâvlı kelimenin baş olması yasaklandığında liste yine 68 (V5).

## 5. Z-3 (üst bilgi): büyük ölçüde KAPANDI, durum alanı ve taslak yolu açık (Z-6)
- Tutanlar: `surum` k7-1.0; `secim`; `kullanici_sozu` md. 116 ve 117 kullanıcının sözüyle; `dayanak` md. 111, 116, 117; betik SHA'sı ve dört girdi SHA'sı; kimlik özeti doğru hesaplanmış
  ve tanımı yazılmış; `kolun_okuyacagi_alan`; `tur_notu`; 15 bilinen sınır vakası (rapor K7-1 Ö-1'deki 7 vaka + 8 eski vaka); `secilmeyen_secenekler` "kol okumaz" diyor, (a) ve (c) dosyada yok; `md117_denetimi`.
- Açık kalanlar Z-6'da: (i) `durum` "DONDURULMADI" diyor. Dosya bu haliyle dondurulursa donmuş dosya kendi içinde "dondurulmadı" der. (ii) `secilmeyen_secenekler` taslağa dosya yoluyla atıf yapıyor (§8).
- Sınır vakaları listesinde 9:60'ın kendisi yok. Öğe sayısı 4, gerçek sınıf sayısı 8, yani bir alt sınır. Kart bunu yazıyor, `SINIR` yazmıyor (Ö-8).

## 6. Ö-3 / Ö-4: KAPANDI
- Ö-3: KOK `__file__`'dan türetiliyor. Argümansız koşu `/home` cwd'sinden doğru dizini buldu (§1 iii).
- Ö-4: her düzeltme için token var mı, `etiket` ve `bicim` morph ile eşit mi, `cikar` bulundu mu kontrol ediliyor; `uygulanan == 281` assert'i var.
  Assert yalnız ilk kaydın `etiket` alanına bakıyor. Bir token'a birden çok düzeltme bugün yok (281 kayıt, 281 tekil token), bu yüzden şimdilik yeterli.

## 7. Z-4: AÇIK, kriptolog sürüm 4.2'de
Bu turda ön-kayıt işi. Ön-kayıtta sat. 516–517 ve 1051–1052 hâlâ eski betiği (00f83fe9…) ve taslağı (fc097bb3…) gösteriyor. Bu sonuç kararının dışında tutuldu.

## 8. `_TASLAK` dosyasının silinmesi
- Hiçbir betik bu dosyayı okumuyor (`aile3_t3.py`, `aile3_t14_guc.py` ve `aile3_taban.py`'de `k7` / `K7` geçmiyor; yalnız grep).
- Dosyaya metin içinde atıf yapan yerler:
  `tablolar/aile3_k7_liste.json` `_meta.secilmeyen_secenekler` ve onu üreten betik sat. 367;
  `notlar/ONKAYIT_aile3_asama1.md` sat. 16, 517 (parmak izi satırı), 1052, 1590;
  `notlar/KARARLAR_okuma_sonu.md` md. 116 (tarihsel kayıt);
  `kriptolog_surum4_betik_plani.md` sat. 67;
  `dilbilimci_k7_1.md` ve `dilbilimci_k7_2.md`;
  `rapor_aile3_k7_1.md`.
- Silmek hiçbir hesabı bozmaz. Ama donacak JSON'un içinde var olmayan bir dosyaya yol atfı kalır, ön-kayıt parmak izinde de silinmiş bir dosya satırı kalır.
  Bu yüzden silme ancak Z-6 (ii) düzeltildikten ve sürüm 4.2 parmak izi satırı değiştirildikten sonra yapılmalı. Dosya 9f3cbe78'de eklendi; git geçmişinde kalır.

## Otomatik denetimler
- `turkce_denetim.py` (`tablolar/` içinden): 0 karşılıksız kök, okunan 6236 ayette tabloda olmayan kök 0.
- `boyut_denetim.py`: çıktı vermedi.
- `anahtar_denetim.py` (`betikler/`, `PYTHONHASHSEED=0`) taban `ciktilar/anahtar_denetim_raporu_tohum0.txt` (04841c2e) ile karşılaştırıldı: **diff ≠ 0.** Taranan sayısı 83629'dan 83669'a,
  BOZUK sayısı 258'den 259'a çıktı. Yeni BOZUK `betikler/aile3_k7_liste.py` sat. 320 `وَجِبْرِيلُ` ("T4 korpusta HİÇ YOK"). Bu **yanlış pozitif**: dize, `kuran_veri.json` 66:4'teki kelimeyle
  kod noktası kod noktası aynı (U+0648 U+064E U+062C …). Morph bu kelimeyi و ve جِبْرِيلُ olarak iki segmente böldüğü için araç bulamıyor. Bkz. Ö-2.

## Bağlayıcı maddeler
**Z-5: Ölçüt metni ile kod md. 117'nin kapsamında ayrışıyor** (betik sat. 126 ve 128, `OLCUT_METNI` sat. 187–188, kart K7-2 "Ne değişti" maddesi 2).
Metin لَهُمْ ve بِهِ'yi bağımlı sayıyor, kod saymıyor, çünkü morph'ta bu zamirler `SUFF` etiketi taşımıyor.
**Düzeltme (önerim a):**
(a) Kodu md. 117'nin sözüne uydur. Sat. 128'deki `'SUFF' in sg['et']` şartını kaldır ve bir P segmenti + yalnız PRON segmentleri şartını koru. Metin aynen kalır. Sonuç V4 ile doğrulandı:
liste 68, kimlik özeti aynı (52b0cfbc…), 68 kaydın alanları aynı. Yalnız `esik` N ≥ 3 182'den 183'e çıkar, betik ve JSON SHA'ları değişir. Liste değişmediği için bu Seviye 1 sayılabilir.
(b) Metni koda uydur: "yalnız ayrı yazılmış harf-i cer + zamir eki; ب / ل / ك öneki + zamir (لَهُمْ، بِهِ) keser". Bu md. 117'yi daraltır, kullanıcıya sorulması gerekir.
Hangisi seçilirse seçilsin kart K7-2'deki iddia da düzeltilir.

**Z-6: Dondurma için üst bilgi** (betik sat. 338 ve 366–367).
(i) `durum` dondurmadan önce de sonra da doğru kalacak bir metne çevrilmeli. Örnek: "donma adayı k7-1.x; donmuş sayılması KARARLAR'daki dondurma kararı ve ön-kayıt parmak izindeki bu SHA ile olur".
Ya da dondurma kararından sonra son bir koşuyla donmuş durum ve md. numarası yazılır, SHA'lar yeniden sınanır. Usul yöneticinin; seçilen yol kayda yazılmalı.
(ii) `secilmeyen_secenekler` taslağa yol yerine kalıcı kaynakla atıf yapmalı: "git 9f3cbe78, `tablolar/aile3_k7_liste_TASLAK.json`, SHA256 fc097bb3…".
İkisi de Z-5 ile aynı yeniden koşuda yapılabilir. Listeyi etkilemez.

## Öneriler
- **Ö-2:** `anahtar_denetim` tabanını yenile (Seviye 1). Yeni BOZUK kaydına "yanlış pozitif, önekli kelime, 66:4 korpus kelimesiyle bayt eşit" notu yazılmalı.
  Bunun yerine `SINIR` metninde morph biçimi جِبْرِيلُ de kullanılabilir.
- **Ö-7:** Ölçüt metni [6]'ya "kasem vâvlı kelime dizinin içinde keser; dizi başı olabilir" eklenmeli (bugünkü kod böyle; liste etkilenmez, V5).
- **Ö-8:** `SINIR`'a 9:60 eklenmeli: "öğe sayısı 4; قُلُوبُهُمْ (NOM) keser; gerçek 8 sınıf; giriş etkilenmez".
- **Ö-9:** Z-5 düzeltilince kart K7-2'nin "N ≥ 3: 179 → 182" bilgisi de güncellenmeli (a yolunda 183).

## Sonuç
**KALIR** (Z-4 sonuç kararına katılmadı). Bağlayıcı maddeler Z-5 (metin ile kod md. 117 kapsamında ayrışıyor) ve Z-6 (durum alanı ve taslak atfı).
Z-1, Z-2 (Z-5 dışında), Z-3 (Z-6 dışında), Ö-3 ve Ö-4 kapandı.
**68 ayetlik liste sağlam.** md. 117'nin iki okumasında da (V1 ve V4) liste aynı, kimlik özeti 52b0cfbc… değişmiyor.
Yeniden denetimde yalnız şunlar sınanır: Z-5 düzeltmesi, Z-6 metni, yeni SHA'lar ve kimlik özetinin 52b0cfbc… kaldığı.
