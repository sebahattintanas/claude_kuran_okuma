# Dilbilimci kart K7-1 — "Liste ayeti" ölçütü (Aile 3 Aşama 1, K7 kolu)

**Tarih:** 2026-12-08 · **Dayanak:** ONKAYIT_aile3_asama1.md §9.1 madde 3, §9.2 (K7), KARARLAR md. 111 · **Seviye:** 2 (ön-kayıt tanımı; kullanıcı kararı)
**Durum:** TASLAK — DONDURULMADI, kullanıcı ölçüt kararını bekliyor.
**Körlük:** Ölçüt yalnız kelime / morfoloji düzeyinde kuruldu (POS, i'râb durumu, ال, cinsiyet-sayı, bağlaç). Harf istatistiği hesaplanmadı;
`aile3_t3.py` çalıştırılmadı, `ciktilar/aile3/` okunmadı.
**Dosyalar:** `betikler/aile3_k7_liste.py` (rastgelelik yok → tohum / PYTHONHASHSEED gerekmez; iki koşu aynı SHA) · `tablolar/aile3_k7_liste_TASLAK.json`
(`liste` = eğilim (b); `secenek_a`, `secenek_c` karşılaştırma için; `_meta.esik_duyarlilik_ayet_sayisi` eşik duyarlılığı).
**Meal notu:** `tablolar/` altında Diyanet meali dosyası yok. Aşağıdaki mealler `notlar/okuma_metni.json` çalışma mealidir (Diyanet DEĞİL).

## Ortak çekirdek (üç seçenekte aynı)
- **Öğe** = isim çekirdekli kelime (zamir, ism-i mevsûl, işaret ismi, zarf öğe olmaz) ve i'râb durumu (NOM / ACC / GEN) dizinin ilk öğesiyle aynı.
- **Dizi** = aynı durumda öğelerin bağlaçla art arda sayılması. Fiil, başka bağlaç (ör. REM و, CIRC و) ya da durumu farklı bağlaçlı kelime diziyi keser.
- Ayette en uzun dizi eşiği geçerse **bütün ayet** çıkarılır (§9.2 ortak kural 2: kesimli kol).
- `morph_duzeltme.json` üst katmanı uygulanır (cikar → yaz).

## Seçenekler

**(a) DAR — 24 ayet.** Yalnız و bağlacı; öğe arası en çok 1 bağımlı kelime (tamlayan GEN isim ya da aynı durumda sıfat); bağlaçsız dizi sayılmaz; **≥ 5 öğe**.
- 33:35 إِنَّ ٱلْمُسْلِمِينَ وَٱلْمُسْلِمَٰتِ وَٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ … — "Müslüman erkekler ve müslüman kadınlar, mü'min erkekler ve mü'min kadınlar, …" (17 öğe)
- 4:23 حُرِّمَتْ عَلَيْكُمْ أُمَّهَٰتُكُمْ وَبَنَاتُكُمْ وَأَخَوَٰتُكُمْ وَعَمَّٰتُكُمْ … — "Size şunlar haram kılındı: anneleriniz, kızlarınız, kız kardeşleriniz, halalarınız, …" (8 öğe)
- Dışarıda kalan: ön-kayıt örneklerinden **9:112 ve 66:5** (bağlaçsız), 24:31 (أَوْ ile), 59:23 esmâ dizisi.

**(b) ORTA — 67 ayet. (eğilimim)** Bağlaç و / ف öneki ya da ayrı yazılan أَوْ / ثُمَّ / أَمْ; **bağlaçsız** öğe yalnız bitişikse, iki öğe de sıfat sınıfındaysa
(ADJ / ism-i fâil / ism-i mef'ûl) ve ال durumu ile cinsiyet-sayısı aynıysa; öğe arası en çok 2 bağımlı kelime (tamlayan, aynı durumda sıfat, ayrı yazılmış harf-i cer); **≥ 4 öğe**.
- 9:112 ٱلتَّٰٓئِبُونَ ٱلْعَٰبِدُونَ ٱلْحَٰمِدُونَ ٱلسَّٰٓئِحُونَ … — "Tövbe edenler, kulluk edenler, hamd edenler, seyahat edenler, …" (9 öğe)
- 59:23 … ٱلْمَلِكُ ٱلْقُدُّوسُ ٱلسَّلَٰمُ ٱلْمُؤْمِنُ … — "… Melik'tir, Kuddûs'tür, Selâm'dır, Mü'min'dir, …" (8 öğe, esmâ dizisi)
- Ön-kayıtta adı geçen dört örneğin (33:35, 4:23, 9:112, 66:5) dördünü de kapsar; haram listeleri (4:23, 5:3 ve 5:90), peygamber adları (4:163, 6:84–86) ve esmâ (57:3, 59:23, 62:1) da içeride.

**(c) GENİŞ — 113 ayet.** (b) + **ayetler arası yemin dizileri**: kasem vâvıyla başlayan ayet (ya da sûrenin 1. ayeti و + GEN isimle başlıyorsa, ya da ayette
قسم kökünden 1. tekil fiil varsa) ve onu izleyen, و / ف + GEN isimle (ya da mevsûl / işaret ismiyle) başlayan ardışık ayetler; dizi ≥ 3 ayetse hepsi (+46 ayet, 12 dizi).
- 91:1–3 وَٱلشَّمْسِ وَضُحَىٰهَا · وَٱلْقَمَرِ إِذَا تَلَىٰهَا · وَٱلنَّهَارِ إِذَا جَلَّىٰهَا — "Güneşe ve kuşluğuna yemin olsun, onu izlediğinde aya, onu açığa çıkardığında gündüze,"
- 100:1–3 وَٱلْعَٰدِيَٰتِ ضَبْحًۭا · … — "Soluk soluğa koşanlara andolsun, nallarıyla kıvılcım saçanlara, sabah vakti baskın yapanlara,"

**Eşik duyarlılığı (ayet sayısı; yalnız kelime sayımı):** (a) N ≥ 3: 156 · 4: 54 · 5: 24 · 6: 10 · 8: 3 — (b) N ≥ 3: 179 · 4: 67 · 5: 31 · 6: 16 · 8: 9.

## Eğilim ve gerekçe — (b)
1. Ön-kayıt §9.1 madde 3'ün tarif ettiği kaynak "aynı kalıbın art arda sayılması"dır; bunun dilbilgisel karşılığı **aynı i'râb konumunda eş öğeler** (ma'tûf / bağlaçsız sıfat
   dizisi). Bağlacın و mu أَوْ mu olduğu ya da hiç olmaması (9:112, 66:5, 59:23) kalıbın tekrarını değiştirmez. (a) ön-kaydın kendi örneklerinden ikisini (9:112, 66:5) dışarıda bırakır.
2. (c)'deki yemin dizileri **ayet içi liste değil**, ayet başı tekrarıdır; ön-kayıt bu kaynağı ayrıca §9.1 madde 10'da (ayet başı tekrarları) ve madde 1'de (fâsıla) yazıyor ve
   "kol önerilmez" diyor. K7'ye katmak K7'yi K6 / madde 10 alanıyla karıştırır ve kısa sûrelerde kesimleri tek ayete indirir. Bu yüzden (c)'yi önermiyorum; seçenek olarak duruyor.
3. Eşik 4: 3 öğeli diziler (السَّمَاوَاتِ وَالْأَرْضِ وَمَا بَيْنَهُمَا türü) Arapçanın sıradan bağlama kalıbıdır (179 ayet); "liste" niteliği 4'ten başlar.

## Sınır vakaları (kararı etkileyebilir)
- **Dizi başı fazlalığı:** ilk öğe, dizinin gerçek başı olmayan aynı durumlu bir isim olabilir. 7:54 حَثِيثًۭا وَٱلشَّمْسَ وَٱلْقَمَرَ وَٱلنُّجُومَ (حَثِيثًا hâl, öğe değil →
  gerçek dizi 3; yine de ٱلشَّمْسَ ilk paragraftaki ٱلسَّمَٰوَٰتِ'e ma'tûftur); benzer: 2:155 بِشَىْءٍ, 5:97 ٱلْحَرَامَ. (b)'de 4 öğede kalan birkaç ayet bu yüzden içeride.
- **Dizi kesilmesi (eksik sayım):** 4:23'te gerçek liste 13 öğeye yakın; ٱلَّٰتِىٓ أَرْضَعْنَكُمْ (mevsûl + fiil) diziyi keser, 8 sayılır. 5:3'te وَمَآ أُهِلَّ diziyi böler, yalnız
  ٱلْمُنْخَنِقَةُ … ٱلنَّطِيحَةُ (4) sayılır. Ayet yine listede; yalnız öğe sayısı alt sınırdır.
- **Tür etiketi kaba:** 11:24 كَٱلْأَعْمَىٰ وَٱلْأَصَمِّ وَٱلْبَصِيرِ وَٱلسَّمِيعِ ("kör ile sağır, gören ile işiten") lemma eşleşmesi yüzünden "esmâ" etiketi aldı; esmâ
  değil, temsil. Etiket yalnız bilgi içindir, listeye giriş ölçütü değildir.
- **Bağlaçsız sıfat çifti:** 2:125 / 22:26 ٱلرُّكَّعِ ٱلسُّجُودِ ("rükû ve secde edenler") bağlaçsız iki sıfatı ayrı öğe sayar (4 öğe). Klasik i'râb'da ٱلسُّجُود sıfat
  olarak da okunur; o okumayla dizi 3'e iner ve ayet (b)'den çıkar.
- **Araç açığı (yalnız (c)):** morph 51:1 ve 52:1'deki kasem vâvını CONJ etiketler; (c) bunu "sûrenin 1. ayeti" kuralıyla telafi eder. 52:1–6 (فِى رَقٍّ araya girer),
  81:15–18, 86:1, 90:1–3, 93:1–2 (2 ayet) (c)'de yakalanmaz. Bu açık bir metin örüntüsüne kanıt değildir; `morph_duzeltme.json` önerisi Seviye 3 olduğundan yapılmadı.
- **Nakarat ile örtüşme:** K5 (nakarat) ile K7 ayrı kollardır; aynı ayetin iki listede birden bulunması bu kartta kontrol edilmedi (denetçi kontrol edebilir).

## Kullanıcıya soru (önerilen biçim)
(a) Dar — yalnız و, ≥ 5 öğe (24 ayet) · **(b) Orta — her bağlaç + bağlaçsız sıfat dizisi, ≥ 4 öğe (67 ayet; eğilim)** · (c) Geniş — (b) + yemin dizileri (113 ayet).

**Sade:** Aynı türden sözcüklerin "ve … ve … ve …" diye art arda sayıldığı ayetleri (ör. "Müslüman erkekler ve müslüman kadınlar, mü'min erkekler ve mü'min kadınlar …")
bir kenara ayırıp testi bir de onlarsız yapacağız. Önerim: en az dört öğesi olan bütün sayım ayetleri (67 ayet); ayetler arası yemin zincirleri ("Güneşe … aya … gündüze …") ayrı bir konu olduğu için buna girmesin.
