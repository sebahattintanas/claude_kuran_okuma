# Denetçi raporu — Aile 3 Aşama 1, K7 liste ayetleri, dondurma öncesi (rapor K7-1)

**Tarih:** 2026-12-08 · **Denetlenen:** `betikler/aile3_k7_liste.py` (00f83fe9…), `tablolar/aile3_k7_liste_TASLAK.json` (fc097bb3…; `liste` = (b), 67 ayet),
`notlar/ekip_masasi/aile3_asama1/dilbilimci_k7_1.md`, `notlar/ONKAYIT_aile3_asama1.md` §9.1–§9.2 (yalnız okundu), KARARLAR md. 116.
**Körlük:** `aile3_t3.py` çalıştırılmadı, `ciktilar/aile3/` açılmadı, harf dizisi istatistiği hesaplanmadı. Yalnız morph etiketleri, ayet kimlikleri ve
`nakarat_katmani.json` alan adları / ayet anahtarları okundu.

## 1. SHA ve tekrarlanabilirlik — tutuyor
- `sha256sum`: betik 00f83fe9fed9a4fd13a4543c4abb2a74ae20e00fc73dee45bb05b5a4904bb878, taslak fc097bb315cd4f545be4b1e3e2bc0f595abf655b6baf39f89cc199579f131a51 (ikisi de beklenenle eşit).
  `git status` bu dosyalar, `veri/`, `tablolar/morph_duzeltme.json` için boş.
- Betik dört kez koşuldu, girdilerin kopyasıyla `/tmp` altında (KOK argümanı; depo dosyası ezilmedi): varsayılan tohum ×2, `PYTHONHASHSEED=1` ve `=987`, cwd `/tmp`.
  Dört çıktının dördü de fc097bb3… (bayt eşit, depodakiyle aynı). Koşudan sonra depo SHA'ları değişmedi.
- Girdi SHA'ları (dondurma kaydına yazılmalı, bkz. Z-3): `veri/morph.txt` 742bfac5…45c7b8 (son değişiklik 5867b978, yükleme; değiştirilmemiş),
  `tablolar/morph_duzeltme.json` f0ab7100…c7b8, `veri/kuran_veri.json` 64f9f07d…1853, `tablolar/esma_listesi.json` 19fb1b12…aca1e.

## 2. Kullanılan bilgi ve üst katman — temiz
- Betik yalnız POS, i'râb durumu (NOM/ACC/GEN), ال, cinsiyet-sayı, CONJ/P önekleri ve lemma kullanır. Harf sayımı, harf aralığı, periyot, entropi yok.
  `kuran_veri.json` yalnız `ornek_ar` kopyası, `esma_listesi.json` yalnız `tur` etiketi için (listeye girişi etkilemez; kodla doğrulandı).
- Üst katman: 281 düzeltmenin 281'i uygulanıyor (sıralı uygulamada `cikar` bulunamayan 0; kayıttaki `etiket` / `bicim` morph ile 281/281 eşit).
  42:51:11:2 `(segment yok)` düzeltmesi sahte bir segment bırakır, ama o kelimenin isim çekirdeği önceki segmentten belirlendiği için sonucu etkilemez.

## 3. Ölçüt metni ile kod — birebir değil (Z-1, Z-2)
Bağlaç kümesi, ≥ 4, en çok 2 bağımlı, aynı durum, bağlaçsız sıfat kuralı (bitişik, ikisi de ADJ/ACT_PCPL/PASS_PCPL, aynı ال, aynı ve boş olmayan cinsiyet-sayı),
"en uzun dizi eşiği geçerse ayetin tamamı" kodda doğru. Sapmalar Z-1 ve Z-2'de. **Hiçbiri 67'lik listeyi değiştirmiyor (varyant koşularıyla doğrulandı).**
Tek istisna: Z-2 (iv)'ün geniş okuması 9:60'ı ekler.

## 4. Örneklem ve sınır vakaları
- Rastgele 10 (Random(20261208).sample, `PYTHONHASHSEED=0`): 2:140, 2:177, 3:61, 4:75, 4:136, 6:84, 9:70, 9:112, 22:26, 66:4. Her birinin dizisi morph segmentleriyle
  kelime kelime izlendi. **10/10 kod kuralına göre doğru** (öğe sayısı ve bağlaç sayacı gerekçe alanıyla eşit). Dilbilim açısından 2:140, 2:177, 3:61, 4:136, 6:84, 9:112
  gerçek liste. 9:70'te dizi başı sahte (مِن قَبْلِهِمْ), sayı tesadüfen doğru (6). 22:26 bildirilmiş vaka. **4:75 ve 66:4 bildirilmemiş sınır vakası** (Ö-1).
- Bildirilen vakalar doğrulandı: 7:54 (حَثِيثًا baş), 2:155 (بِشَىْءٍ baş; iki atıf düzeyi karışır), 5:97 (ٱلْحَرَامَ baş; قِيَٰمًا ACT_PCPL ACC sıfat sayılıp bağımlı olur,
  sayı gerçek ma'tûf sayısıyla aynı: 4), 4:23 (8; ٱلَّٰتِىٓ keser), 5:3 (4; وَمَآ keser), 2:125 / 22:26 (ٱلسُّجُودِ morph'ta `ADJ`, bağlaçsız öğe sayılır),
  11:24 (tür "esmâ", yanlış etiket; girişi etkilemez).

## 5. Kesimli kol olarak uygulanabilirlik — uygulanabilir
- 67 kimlik `S:N` biçiminde, tekil, mushaf sırasında, hepsi var (114 sûre / 6236 ayet). `secenek_a` ⊂ `liste` ⊂ `secenek_c`. 23 sûre etkileniyor, hiçbir sûre tamamen boşalmıyor;
  en küçüğü 62 (11 ayet). Listedeki en büyük sûre no 66, yani §4'ün dışarıda bıraktığı kısa sûrelerin hiçbiri yok (harf sayılmadı; sûre numarasından çıkarım).
- Sûre başı / sonu: 62:1 (ilk ayet), 33:73 ve 58:22 (son ayet). 6:84–86 ardışık. Ortak kural 6'ya göre baştaki / sondaki / aradaki harfsiz aralıklar numara almaz. Çelişki yok.
  Ortak kural 2 (çıkarılan ayetin yeri parça sınırı) listenin biçimiyle doğrudan uygulanabilir.
- K5 ile örtüşme: K7 ∩ `nakarat3.ayet` anahtarları = ∅ (yalnız `rol_ilk == tekrar` değil, bütün anahtarlar).

## Bağlayıcı maddeler
**Z-1 — `ثُمَّ` hiç eşleşmiyor (betik sat. 45).** Kodda `'ثُمَّ'` (U+062B U+064F U+0645 **U+064E** U+0651), morph lemması `LEM:ثُمّ` (U+062B U+064F U+0645 U+0651).
Fazla fetha yüzünden ayrı yazılmış 337 ثُمَّ kelimesinin hiçbiri bağlaç sayılmıyor; ölçüt metni ve kullanıcıya giden seçenek adı "ثم" diyor. Anahtar elle yazılmış,
morph'tan NFC kopya değil (usul ihlali). **Etki:** düzeltilmiş varyantta (b) ve (c) listeleri ve N ≥ 3/4/5/6/8 sayıları birebir aynı (ثم içeren en uzun dizi yalnız 2 öğeli, 2 ayette).
**Düzeltme:** sabiti `veri/morph.txt`'teki `LEM:` değerinden NFC kopyala, yeniden koş, `liste` alanının diff = 0 olduğunu kaydet, yeni betik SHA'sını md. 116 dipnotuna bağla.

**Z-2 — (b) ölçüt metni kodu tam anlatmıyor; dondurulan metin kodla aynı olmalı.** Liste değişmeden metin şu noktalarda kodu yazmalı:
(i) Öğe tanımı (zamir, mevsûl, işaret ismi, zarf / T / LOC, şart, soru isimleri öğe değil) yalnız (a) metninde. (b) metni kendi başına yetmeli.
(ii) "Başka bağlaç keser": kod yalnız ayrı yazılmış, kümede olmayan bağlaç kelimesinde ve durumu farklı CONJ-önekli kelimede keser. REM / CIRC / SUP / RSLT / CAUS / COM
önekli و / ف kelimeleri sıradan kelime gibi işlenir. Varyant (bunlar keserse) 67'de 0 değişiklik verdi; 2:215 ve 59:7'de ف önekli kelime dizi başıdır.
(iii) "Tamlayan (GEN isim)": kod **her** GEN ismi bağımlı sayar, harf-i cer önekiyle mecrûr olanlar dahil (5:97 لِّلنَّاسِ, 9:112 بِٱلْمَعْرُوفِ).
(iv) "Ayrı yazılmış harf-i cer": kod yalnız eksiz tek kelimeyi sayar (مِن، فِي، عَنِ). Zamir ekli harf-i cer (عَلَيْهَا) diziyi keser. Bu yüzden **9:60 (zekât sınıfları) dışarıda**.
Geniş okuma yalnız 9:60'ı ekler (tam tarama, tek fark). Metin dar okumayı açıkça yazmalı (liste 67 kalır, Seviye 1 belge düzeltmesi). 9:60 eklenmek istenirse
bu bir liste değişikliğidir (Seviye 2, kullanıcıya).
(v) Artık kural: öğe ya da bağımlı olmayan her kelime keser (işaret ismi, mevsûl, zamir, ekli harf-i cer, olumsuzluk / istisna edatı, durumu farklı sıfat olmayan isim, kasem vâvı).
(vi) Bağlaç = morph `CONJ` etiketi; و / ف önekinde yalnız CONJ.
(vii) Öncelik: sıfat sınıfı bir öğeyi izleyen, şartları tutan sıfat sınıfı kelime **öğedir**, bağımlı değil (2:125 / 22:26).
(viii) Dizi her olası başlangıçtan aranır, en uzunu alınır, ayet sınırını geçmez; "aynı durum" morfolojik durumdur, atıf düzeyi değildir.

**Z-3 — JSON üst bilgisi dondurmaya uygun değil.** Gerekenler: `durum` "DONDURULMADI — kullanıcı ölçüt kararını bekliyor" → donmuş durum + md. 116 + kullanıcının sözü
("(b) Orta — 67 ayet"); `surum` `taslak-1` → donmuş sürüm adı; `egilim` → `secim: b (kullanıcı, md. 116)`; `dayanak`'a md. 116 eklenmeli; `olcut` yalnız (b)'nin Z-2 metni
(a / c "seçilmedi, md. 116" diye ayrı alanda ya da dosyadan çıkarılmış); `secenek_a` / `secenek_c` dosyada kalacaksa kolun okumayacağı açıkça yazılmalı; betik SHA'sı (Z-1
sonrası), dört girdi SHA'sı ve `liste` kimliklerinin özeti; `tur` alanına "bilgi, ölçüt değil" notu (11:24 yanlış etiket). Dosya adı `_TASLAK` olmaktan çıkmalı;
betiğin çıktı yolu sabit (sat. 317), bu yüzden ad değişikliği betikte yapılır ve SHA'ya girer.

**Z-4 — Ön-kayıt K7'nin okuyacağı dosyayı ve alanı adlandırmıyor** (§9.2 K7 maddesi, sat. 951). K5 için "alan adı dondurmadan önce sabitlenir" kuralı var, K7 için yok.
Donmuş ön-kayıtta dosya yolu, alan (`liste[*].ayet`) ve dosya SHA'sı parmak izine (ön şart 12) yazılmalı. Bu kriptoloğun sürüm 4.1 işidir; ben ön-kayda dokunmadım.

## Öneriler
**Ö-1 — Kayda girmemiş sınır vakaları** (md. 116'daki liste eksik; listeyi değiştirmez, donmuş üst bilgide "bilinen sınır vakaları" olarak yazılmalı):
4:75 (سَبِيلِ baş; iki atıf düzeyi karışık; gerçek paralel dizi ٱلرِّجَالِ وَٱلنِّسَآءِ وَٱلْوِلْدَٰنِ = 3) · 3:190 (iki ikili: خَلْقِ … وَٱخْتِلَٰفِ / ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ / ٱلَّيْلِ وَٱلنَّهَارِ;
4 öğe iki düzeyden) · 66:4 (وَجِبْرِيلُ'in atfı tartışmalı) · 24:26 (dört isim cümlesi, isim listesi değil) · 6:99, 6:141 (وَغَيْرَ öğe sayılıyor) · 9:70 (sahte baş, sayı doğru) ·
yanlış negatif 9:60 (Z-2 iv). Kullanıcı md. 116'yı eksik sınır listesiyle verdi. Yeniden sorulup sorulmayacağı yöneticinin kararı. Benim eğilimim: liste kalsın, vakalar kayda geçsin.
**Ö-2 — `anahtar_denetim` tabanı kaydı:** diff ≠ 0, yalnız 2. satırda: taranan 83629 → 83679 (+50), BOZUK 258 → 258 (raporun geri kalanı aynı). Bu +50'nin ≈ 25'i K7
dosyalarından (betikte 21 Arapça sabit + JSON'da 4 üst anahtar), kalanı 04841c2e'den bu yana değişen öteki dosyalardan. Taban yenilemesi Seviye 1'dir.
**Aracın kör noktası:** 2 harfli sabitler ELEME 2 ile atıldığı için Z-1'deki `ثُمَّ` yakalanmadı. Lemma sabitlerinde morph lemma kümesiyle tam eşleme önerilir (ekip masası kartı adayı).
**Ö-3 — cwd bağımlılığı:** `KOK = '.'` varsayılanı yalnız depo kökünden doğru çalışır. `__file__`'dan türetilmesi önerilir (Z-1 ile aynı betik değişikliğine girebilir).
**Ö-4 — Üst katman assert'i:** her düzeltmenin uygulandığını (`cikar` bulundu) ve `etiket` alanının morph ile eşleştiğini kontrol eden assert eklenmeli. Bugün 281/281 tutuyor, ama sessiz atlama mümkün.
**Ö-5 — Örnek kaynağı:** 62:1 `ornek_ar` morph biçimlerinden (kelime sayısı tutmuyor). Bilgi alanı, sorun değil.
`turkce_denetim.py` (tablolar/'dan) 0 karşılıksız kök verdi.

## Sonuç
**KALIR** (dondurma için). Bağlayıcı maddeler Z-1…Z-4. Liste içeriği (67 ayet) sağlam: Z-1 ve Z-2 düzeltmeleri listeyi değiştirmez (doğrulandı). Dondurma Z-1 düzeltmesi + yeniden koşu
(`liste` diff = 0), Z-2 metni, Z-3 üst bilgisi ve Z-4 ön-kayıt bağlantısından sonra yapılabilir. Yeniden denetimde yalnız bu dört madde ve yeni SHA'lar sınanır.
