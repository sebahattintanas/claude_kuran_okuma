# Denetim raporu — Okuma 2 Evre 0-B (üretici betikler) ve 0-C (i'râb tam taraması), 2. sürüm

Denetçi, 2026-12-08. Dal `evre0-calisma`, commit f232460. Düzeltme ve commit yapılmadı.
Bağımsız betikler depo dışında: `/tmp/claude-0/-home-claude-claude-kuran-okuma/f5b7e83c-1418-591d-bc93-87350bc863f4/scratchpad/denetim/`
(b1–b3, c1, c2, ctx, orn; irab_tarama koşusu `git archive f232460` ile çıkarılan bir kopyada yapıldı). Bütün koşular `PYTHONHASHSEED=0 python3 -B`.
Bu koşulardan sonra `git status` temiz.

| İş | Hüküm |
|---|---|
| **B. Üretici betikler** (korpus dilbilimci) | **KALIR**. Tek neden K-B1: raporda önceki denetim hakkında yanlış bir cümle var. Düzeltme yalnız belgede, kod ve sayı değişmiyor |
| **C. İ'râb taraması** (dilbilimci) | **GEÇER**. Bulgular C ve N düzeyinde |
| D. Otomatik denetimler | `turkce_denetim` 0. `anahtar_denetim`: yeni dosyalardan 45 isabet geliyor, hepsi yanlış pozitif (aşağıda) |

Dereceler: **K** = kayda yanlış bilgi giriyor, commit öncesi düzeltilmeli · **C** = düzeltilmeli, sonucu değiştirmiyor · **N** = not.

---

## B. Üretici betikler — KALIR

### Doğrulananlar (ölçüm)
- **Tekrar üretim.** `hepsi.py`'yi iki ayrı dizine koştum (`cwd=/tmp` ve `cwd=/`, iki ayrı `URETIM_CIKTI`). Konsol çıktıları `cmp` ile aynı. 17 çıktı dosyası `diff -r` ile aynı.
  README'deki 17 çıktı SHA'sının ve 11 betik SHA'sının hepsi tutuyor.
- **Bağımsız yeniden üretim** (`b1.py`, `b2.py`). Kodu uretim betiklerine bakmadan, yalnız docstring'lerdeki kurallardan yazdım. Hepsi ilk denemede tuttu:
  - `ar_saf` eski kuralı **6236 / 6236**.
  - `harf` **6227**. Farklar 1:2, 1:4, 1:6, 1:7, 2:2, 2:5, 2:7, 2:255 ve 55:13'te.
  - `bits` 6236, `p0110` (örtüşmeli sayım) 6236.
  - `sesli` **6232**, farklar 1:2, 1:4, 1:6, 1:7.
  - `fHz` **6226**, farklar yukarıdaki 9 harf farkı ile 2:6.
  - `ebced` ve `mod19` 6236.
  - `ritim_kod`, `mora` ve `med_yuku_waqf` **6236**. Docstring'deki 8 kural ve ârız geçişi tek başına yetiyor.
  - `fasila_tipi` ve `mukattaa` 6236.
  - Sûre alanları: `elm`, `harf_top`, `satir_tam`, `satir_artik` ve `fHz_ort` (havuzlanmış oran) 114 / 114. `besmele` 112 genel biçim + 2 None.
    `meta.toplam_harf` = 346431.
  - Bütün farklar `standart_arapca` olarak işaretli 13 ayetin içinde. 9 ayette `len(bits) ≠ harf`.
- **md83_etki** (`b3.py`). Diş kolu yalnız `metin_taban.tum_ayetler(kol)`'dan okunuyor; betikte elle yazılmış diş biçimi yok. Etki tablosunu
  (`metin_taban` metni + benim kurallarım) bağımsız olarak yeniden hesapladım. Rapor §4 tablosunun ve ek adres listelerinin hepsi tuttu:
  - ar_saf'ta ana kolda 52, dişli kolda 50 ayet değişiyor.
  - Ritim ailesinde ana kolda yalnız 12:39 ve 12:41 değişiyor, dişli kolda hiçbir ayet değişmiyor.
  - `ar` girdili alanlar: harf / bits / fHz 114 ve 112; p0110 7 ve 5; sesli 110 ve 108; ebced / mod19 114 ve 112.
  - Besmele dışı etki: harf / bits / fHz 52 / 50, p0110 22 / 20, sesli 46 / 44, ebced / mod19 15 / 13.
  - sesli'de çıkan 6 ayet: 5, 6, 14, 21, 60 ve 63'ün 1. ayetleri. Değişmeyen 4 ayet: 18:1, 65:1, 105:1, 113:1.
  - p0110'da K1'in 5 ayeti ve besmele dışı 20 ayet, ebced'in 13 ayeti rapordaki listelerle aynı.
  - Sûre alanları: harf_top 112, satir_tam 54, satir_artik 112. fHz_ort ana kolda 89, dişli kolda 88; değişmeyenler listesi de aynı.
  - **12:39 / 12:41'de `harf` kanonik metinde değişiyor** (12:39'da 45 → 46). Önceki K-B1 kapandı.
- **Önceki bulguların durumu.** K-B1 (elle yazılmış diş) kapandı. C-B2'ye bu sürümde gerek kalmadı: kayıp sürümün keşif dosyaları yok ve bu sürümün beyanı aşağıda sınandı.
  C-B3: `uretim/` içinde 0 isabet.
- **Körlük beyanı** (§6). 24 keşif dosyasının hepsini okudum. Depodaki kopya (`notlar/denetim_okuma_sonu/kesif_evre0B/`) scratch'teki `kesif/` ile `diff -r` ile aynı.
  Bastıkları beyanla birebir uyumlu:
  - kesif20 ve kesif21 ortalama adaylarını bellekte hesaplıyor, ama yalnız `x / 114` ve fark adresi basıyor. Sapma doğru tarif edilmiş.
    kesif21'i bir kopyada koştum: ortalama adayları en çok 6 / 114, "ayet oranlarının ortalaması" 11 / 114, havuzlanmış oran 114 / 114. Rapor §5.2 ve docstring'le aynı.
  - kesif03 8 kaydın değerini tek tek basıyor; kesif06 mukattaa kayıtlarını tek tek basıyor; kesif18 belirsiz bağlam tipi sayısı basıyor. Üçü de beyan edilmiş.
  - Beyan dışı ortalama, ortanca, sıklık, n-gram ya da entropi basan dosya **yok**.
- **Karar kartları.**
  - K-U1 (98:1): değişen ve değişmeyen alanlar ölçümle tutarlı.
  - K-U3: "9 / 4 / 10" ve "9 ayette len(bits) ≠ harf" tutuyor.
  - K-U2'nin 8:1 ayrıntıları da tutuyor: 3 adet ۖ, 1 adet ۥ, 1 tatvîl, 3 adet ۟.

### Açık soru 1 — ritim_kod "üç biçimde aynı" mı? (kendi hesabım)
**İki taraf da kendi karşılaştırmasında doğru. Ancak uzmanın eski cümleye itirazı yanlış.** Eski C-A1'deki "üç biçim", diş içermeyen üç kodlamaydı:
Tanzil'in iki tatvîlli biçimi `يَـٰصَـٰحِبَىِ`, kayıp md83_etki'nin tek tatvîlli biçimi `يَٰصَـٰحِبَىِ` ve iç tutarlı, tatvîlsiz biçim `يَٰصَٰحِبَىِ`.
Dişli biçim (`يَٰصَىٰحِبَىِ`) bu üçünden biri değildi. Bu sürümün kuralıyla (`b3.py`):

| biçim (12:39 1. token) | Lo birim | ritim_kod (ayet başı) | birim sayısı (ayet) | harf (ayet) |
|---|---|---|---|---|
| kanonik, 2 tatvîl | 5 | `AA111112…` | 43 | 46 |
| eski md83_etki, 1 tatvîl | 5 | `AA111112…` | 43 | 45 |
| iç tutarlı, tatvîlsiz | 5 | `AA111112…` | 43 | 44 |
| dişli (eski ar_saf) | 6 | `A1A11111…` | 44 | 45 |

12:41'de de aynı tablo çıkıyor (85 / 85 / 85 / 86). Tatvîl Lm sınıfında olduğu için birim açmıyor; bu yüzden üç dişsiz biçimin ritim_kod'u aynı.
Eski sürümün "harf değişmez" hükmünün nedeni de tabloda görülüyor: eski md83_etki biçiminin `harf`'ı (45), dişli biçimin `harf`'ıyla aynı.

### Bulgular
- **K-B1 (yanlış kayıt).** `notlar/URETIM_BETIKLERI_rapor.md` sat. 121–123 (§4 "Uyarı") ve sat. 241 (§9 soru 1) şunu söylüyor:
  "rapor_evre0 C-A1'deki 'üç biçimde ritim_kod aynı' cümlesi bu sürümün kuralıyla **tutmuyor** … hiçbir Lo-birimli kural aynı kodu veremez".
  Bu yanlış. C-A1'in üç biçimi dişsizdi ve bu sürümün kuralıyla da üçü aynı kodu veriyor (tablo yukarıda). Birim sayısı farkı yalnız dişli biçimde var.
  **Düzeltme:** §4 "Uyarı" paragrafındaki C-A1 cümleleri şöyle değiştirilsin: "C-A1'in üç dişsiz biçimi bu kuralla da aynı ritim_kod'u verir. Ayrışma yalnız
  ana ↔ dişli arasında, çünkü ى ayrı bir birimdir." Ardından §9 soru 1 silinsin. Raporun geri kalanı ve bütün sayılar doğru. Kod ve SHA değişmiyor.
  (U+0640 U+0670 dizisinin eski veride hiç geçmemesi ve bu yüzden kuralın burada bir uzatma olması ise doğru bir uyarı; kalabilir.)
- **C-B2.** Rapor §6 keşif betiklerini "hepsi depo dışı: …/scratchpad/kesif/" diye tanıtıyor, §9 soru 3 de "depoya kopyalansın mı" diye soruyor.
  Oysa f232460'ta dosyalar `notlar/denetim_okuma_sonu/kesif_evre0B/` altında zaten var (içerik aynı). §6 başlığı ve §9.3 depo yoluna güncellensin.
- **C-B3 (anahtar).** Keşif dosyaları depoya girince `anahtar_denetim` bu dosyalarda **12** yeni T4 isabeti veriyor:
  kesif04 ×4, kesif12, kesif13, kesif14, kesif15 ×3, kesif21 ve ritim_aday. Hepsi harf kümesi sabiti, yani yanlış pozitif.
  README'deki "C-B3 kapandı" yalnız `betikler/uretim/` için doğru. Yeni anahtar tabanında bunlar belgelenmeli ya da `notlar/**/kesif*` muaf tutulmalı.
- **N-B4.** Bu sürüm körlüğün yanında hedef sayıları da biliyordu. Rapor §0 açıkça şöyle diyor: "Sayılar denetçinin kayıp sürüm için bildirdiği sayılarla aynı".
  Hedef zaten kayıtlı alanla eşitlik olduğu için sonucu etkilemiyor. Ancak "bağımsız yeniden keşif" iddiası bu kadar sınırlıdır.
- **N-B5.** K-U2 örneğindeki "Hançerî elif … sayılmıyor" cümlesi genel kuralı anlatıyor; 8:1'de hançerî elif yok. Kart dilinde "bu kuralda" denebilir.
- **N-B6.** kesif20'de elle yazılmış besmele dizgisi kayıtlı değerle yalnız 2 / 114 eşleşiyor. kesif21 kod noktasıyla 114 / 114 buluyor.
  Bu, aşağıdaki "NFC sessiz eşleşmeme" kartının yeni bir örneği. Uzman bunu kendisi yakalayıp düzeltmiş.
- **N-B7.** Keşif betikleri `from ortak import *` kullanıyor; yalnız kendi dizinlerinden koşulabilirler.

## C. İ'râb taraması — GEÇER

### Doğrulananlar (ölçüm)
- **Tekrar.** `irab_tarama.py` bir kopyada argümansız koşuldu. Çıkan JSON ve md, depodakilerle **bayt bayt aynı**.
  Betiğin SHA'sı 98da5e09… ve morph'un SHA'sı 742bfac5… belgeyle aynı. `git diff 33ac302 f232460 -- veri/ tablolar/morph_duzeltme.json` **boş**.
- **Sayılar** (JSON tam sayım; md tabloları ayrıştırıldı):
  - 968: kesin 162, tartışmalı 2, doğru 500 (toplam 664).
  - 1038: kesin 84 (ACC→GEN 40, GEN→ACC 43, NOM→ACC 1), tartışmalı 7, doğru 600 (toplam 691). Açıkta kalan 0.
  - md'deki kesin tabloları JSON'la sıra, adres, morph adresi, segment ve yön bakımından aynı (162 / 84). Tekrarlanan adres yok.
  - Tartışmalı tablosunda 9 satır var, sırası aynı. Aktör tablosu 72 satır; 53'ünde `var`.
  - Defter etkisi tutuyor: 221 ayet; ACC +166 = 205 − 40 + 1; GEN −165; NOM −1. `P`+`ACC` segment sayısı 2292.
  - `okuma_metni.json` 37:114 ve 37:123 alıntıları doğru.
- **NFC.** Bütün 1355 kaydın `segment` alanı, morph ham segmentinin NFC'siyle eşit. `mevcut` etiketin hepsi morph etiketinde var.
  Betikte segment ve lemma `N()` ile NFC'leniyor. Arapça sabitlerden işaret içerenler `N()` içinde; işaretsiz harf dizileri zaten NFC'de değişmiyor.
  `ISARET` sınıfı (sat. 41) kod noktası olarak [0610–061A, 064B–065F, 0670, 06D6–06ED, 0640]; doğru.
  Elif-medde notu doğru: NFC, morph'taki 2942 ا+ٓ dizisini آ'ya (U+0622) birleştiriyor (2682'si tek başına, 260'ı fethadan sonra). İskelette آ → ا eşlemesi olmasa فَعْلَاء sınıfı eşleşmezdi.
  Eşleme `morph_adres` ile öneriliyor (önceki N-C3 karşılanmış).
- **Önceki bulgular.** K-C1 kapandı: "0'i جَهَنَّم" türünden NFC'siz sayım belgede yok. C-C2 kapandı: `sure_bolgesi` alanı yok.
- **Çerçeve, bağımsız.**
  - 968'i eski denetimin tanımıyla yeniden kurdum (FP + GEN + ات + kesra / kesra tenvin, kökü ت ile bitmeyen): **661**. Bu kümenin tamamı yeni çerçevenin içinde.
  - 1038'in GEN kolunu (fetha + GEN, harfi tarifsiz, zamirsiz, tenvinsiz, zarf değil, -ين / -ون / ikil değil, 11–19 değil) ayrıca kurdum: **357 = yeni çerçevenin GEN kolu**.
    İki küme tam aynı.
- **Örneklemim** (`random.Random(20261209).sample`; 246 kesin kayıt (tür, adres) sırasına dizildi; 15 vaka; bağlam morph'tan okundu). **15 / 15 öneri doğru:**
  40:46:11 أَدْخِلُوٓا۟ ءَالَ فِرْعَوْنَ GEN · 35:7:9 وَعَمِلُوا۟ ٱلصَّٰلِحَٰتِ ACC · 31:25:5 مَّنْ خَلَقَ ٱلسَّمَٰوَٰتِ ACC ·
  10:67:13 إِنَّ فِى ذَٰلِكَ لَءَايَٰتٍ ACC · 13:4:25 aynı kalıp ACC · 47:12:7 ٱلصَّٰلِحَٰتِ ACC · 22:52:24 يُحْكِمُ ٱللَّهُ ءَايَٰتِهِۦ ACC ·
  33:50:19 وَبَنَاتِ عَمَّٰتِكَ (أَزْوَٰجَكَ'e atıf) ACC · 40:28:6 مِّنْ ءَالِ فِرْعَوْنَ GEN · 29:7:4 ٱلصَّٰلِحَٰتِ ACC · 28:84:14 عَمِلُوا۟ ٱلسَّيِّـَٔاتِ ACC ·
  27:93:5 سَيُرِيكُمْ ءَايَٰتِهِۦ ACC · 35:8:20 فَلَا تَذْهَبْ نَفْسُكَ عَلَيْهِمْ حَسَرَٰتٍ (mef'ûlün leh / hâl) ACC · 9:11:11 وَنُفَصِّلُ ٱلْءَايَٰتِ ACC · 30:28:25 aynı ACC.
  %95 üst sınır yaklaşık %18. Önceki denetimin örneklemiyle (20261207) birlikte 30 / 30.
- **R1 / R3 (harf-i cer doğrudan önde).**
  - Tohumlu 10 vaka okudum (aynı tohum; 465 R1 / R3 kaydından): 3:109:4, 40:64:14, 32:15:3, 6:118:9, 7:156:29, 18:9:9, 37:1:1 (kasem vâvı), 3:21:4, 27:65:6, 27:25:8. **10 / 10 GEN doğru.**
    Örneklem şans eseri yalnız 968'den geldi.
  - Bu yüzden 1038'in **bütün** R1 / R3 listesini (117) ayrıca bağlamla okudum. Hepsi doğru; harf-i cerin amil olmadığı bir yer görmedim.
- **Elle tahlil izi.** Kural sonucu ile son karar 65 ELLE kaydında farklı. Okuduklarım doğru:
  - Kasem vâvına atıf: 37:2–3, 51:1–4, 77:2–5, 79:2–5, 100:2–3. Hepsi GEN.
  - Mecrura bedel: 2:102:22, 2:133:20–22, 5:27:5, 6:74:5, 7:142:15, 12:38:4–6, 22:78:17, 85:18, 89:7. Hepsi GEN.
  - 11:13:9 مُفْتَرَيَٰتٍ, 34:13:11 رَّاسِيَٰتٍ ve 71:25:2 مِّمَّا خَطِيٓـَٰٔتِهِمْ GEN.
- **Bölge ve ek gözlemler.**
  - §9.5'teki konum sayımı (968: 1–8 / 9–50 / 51–114) "aralıklar listeye bakıldıktan sonra seçildi, neden iddiası ve test yok" diye etiketlenmiş. Aday olarak doğru kaydedilmiş.
  - Ek gözlem 1 (GEN→NOM, 12 token), ek gözlem 2 (fetha + NOM, 9 token) ve ek gözlem 3 (elif-i maksûre, sayılmadı) "aranırken bulundu; çerçeve dışı; öneri listesine girmez" etiketini taşıyor.
    Kanıt iddiası yok. Karar kartının (c) şıkkı bunları ayrı onaya bağlıyor.

### 660 ↔ 664 açıklaması (968 çerçevesi)
Yeni çerçeve = FP etiketli -ات (bende 661) + FP etiketi taşımayan **3 token**:

| adres | segment | etiket | neden çerçevede | sınıf |
|---|---|---|---|---|
| 2:198:12 | عَرَفَٰتٍ (مِّنْ عَرَفَٰتٍ) | PN, GEN | yer adı | doğru (R3) |
| 7:144:7 | بِرِسَٰلَٰتِى | F, GEN; lemma رِسالَة | lemma -ة + ات = iskelet | doğru (R1) |
| 34:13:11 | وَقُدُورٍ رَّاسِيَٰتٍ | ACT_PCPL FS, GEN | M / MS taşımayan sıfat-fiil -ات | doğru (mecrur قُدُور'un sıfatı, ELLE) |

Üçü de **doğru** sınıfında. Bu yüzden kesin (162) ve tartışmalı (2) değişmiyor; yalnız doğru 496'dan 500'e çıkıyor.
Eski denetimin 660'ıyla benim FP kurulumumun 661'i arasındaki 1 tokenın izi sürülemiyor, çünkü eski c3.py kayıp. Kesin sayısı iki sürümde de 162.
Belgede 2:198'in dili karışık: "tekil -ات dışlanır (FP etiketi yoksa yalnız: … yer adı عَرَفَات)". Bu cümle عرفات'ı dışlanan gibi okutuyor, oysa çerçeveye **alınıyor** (C-C1).
**Hangisi doğru:** 664. Üç ek de sâlim müennes çoğul i'râbı alıyor ve doğru sınıflanmış.

### 41 / 46 ↔ 40 / 43 + 1 açıklaması (1038)
Kayıp sürümün adres listesi yok. Elde yalnız sayılar, eski örneklemin 15 adresi ve 5 tartışmalı vaka var. Bu yüzden adres adres eşleme **yapılamaz**. Doğrulanabilenler:
1. Eski örneklemin 15 adresinin **hepsi** yeni kesin listesinde ve aynı yönde: 53:20, 14:6, 40:45, 12:20, 48:6, 37:120, 13:29, 13:4, 34:11, 22:23, 22:14, 21:79:2, 11:97, 9:72, 11:78.
   Eski tartışmalı 5 vakanın hepsi yeni sürümde de tartışmalı. Kesin vakaların bölgesi değişmedi (sûre 9–57).
2. Yeni sürümün eklediği **NOM→ACC 1** vaka 39:23:7. Ayet `كِتَٰبًا مُّتَشَٰبِهًا مَّثَانِىَ`; مَثَانِىَ mansub كِتَٰبًا'nın sıfatı ya da bedeli, morph'taki NOM fetha yüzeyiyle de çelişiyor.
   Kesin olması doğru. Eski sürümde NOM sınıfı yoktu.
3. Yeni sürümün eklediği **4 tartışmalı** vaka: 4:77:25 أَشَدَّ, 10:61:34 أَصْغَرَ, 10:61:38 أَكْبَرَ, 58:7:30 أَكْثَرَ. Dördünde de mevcut etiket ACC ve eğilim ACC.
   10:61 ve 58:7'de iki tahlil (لَا nâfiye li'l-cins ↔ lafzen atıf) gerçekten var.
4. **Tam okuma:** 1038 çerçevesindeki doğru-GEN 312 kaydı ve doğru-ACC 288 kaydı bağlamla tek tek okudum. Yeni sürümün kaçırdığı kesin vaka bulmadım.
   Yeni listenin 43 GEN→ACC ve 40 ACC→GEN kaydı benim okumamla eksiksiz görünüyor.
5. Buradan şu çıkıyor: eski sürümdeki fazla 3 GEN→ACC ve 1 ACC→GEN, yeni sürümün **doğru** ya da **tartışmalı** dediği vakalardandı.
   Sayılarla uyumlu ama doğrulanamayan bir açıklama: eski sürüm 12:38'i ters çözmüş olabilir (إِبْرَٰهِيمَ ACC kalır, إِسْحَٰقَ / يَعْقُوبَ GEN→ACC olur),
   22:78:17'yi de GEN→ACC saymış olabilir. 4:77'yi ve bir ACC vakasını ise ACC→GEN almış olabilir.
   Ayet metninden okuduğum: مِلَّةَ ءَابَآءِىٓ إِبْرَٰهِيمَ وَإِسْحَٰقَ وَيَعْقُوبَ (12:38) ve مِّلَّةَ أَبِيكُمْ إِبْرَٰهِيمَ (22:78). Her ikisinde de ad, mecrur ءَابَاء / أَب'in bedeli, dolayısıyla **GEN**.
   Yeni sürüm bu ayetlerde doğru: 12:38:4 ACC→GEN kesin, 12:38:5–6 ve 22:78:17 doğru-GEN.
**Hangisi doğru:** benim okumamla yeni sürüm (40 / 43 / 1). 4:77'yi kesin değil tartışmalı saymak da doğru.

### Bulgular
- **C-C1.** `notlar/IRAB_TARAMA_968_1038.md` §2 sat. 30 (ve `_meta.cerceve_tanimi`): "tekil -ات / -اة dışlanır (FP etiketi yoksa yalnız: …)" cümlesi çift okunabiliyor.
  Şöyle yazılsın: "FP etiketi olmayan -ات tokenları yalnız şu dört durumda çerçeveye **alınır**: …". Bu dört durumla çerçeveye giren 3 adres de yazılsın.
- **C-C2 (tartışmalılarda eğilim tutarsız).** 2:200:9 `كَذِكْرِكُمْ ءَابَآءَكُمْ أَوْ أَشَدَّ ذِكْرًا` ile 4:77:25 `كَخَشْيَةِ ٱللَّهِ أَوْ أَشَدَّ خَشْيَةً` aynı yapı:
  كَ + mastar + أَوْ أَشَدَّ + temyiz. Buna karşın eğilim 2:200'de GEN (atıf), 4:77'de ACC (hâl / mahzûf mastar). İki eğilim de o ayetteki mevcut etikete eşit.
  Eğilim morph'u izlemiş görünüyor, bağımsız bir tahlil değil. (a) seçilir ve "eğilim = mevcut" uygulanırsa morph bu iki ayette iç tutarsız kalır.
  **Düzeltme:** iki vaka için tek bir eğilim yazılsın ya da "eğilim yok" denip kullanıcıya birlikte sorulsun.
- **N-C3 (gerekçe metni).** 28 doğru satırında otomatik gerekçe yanlış adlandırıyor: kâne haberini, istisnadaki müstesnâyı ve تَكُون / أَكُون haberini "fiilin mef'ûlü (amil كَانُ / سَجَدُ …)" diye yazıyor.
  Örnek: 4:12:67, 9:69:5, 2:34:8 إِلَّآ إِبْلِيسَ, 2:78:7.
  Birkaç atıf satırında ma'tûfun aleyh yanlış seçilmiş, sonuç doğru: 9:72:12 (aleyh خَٰلِدِينَ değil جَنَّٰتٍ), 89:9:1 / 89:10:1 (aleyh بِلَٰدِ / وَادِ değil عَاد), 16:81:17, 9:69:8.
  7:137:6'da amil يُسْتَضْعَفُ değil أَوْرَثْنَا. **Kesin satırlarda bu tür hata yok**: kesin gerekçelerini taradım. Hüküm değişmiyor; ancak bu gerekçeler ileride kayda girerse düzeltilmeli.
- **N-C4.** Belgedeki örneklem (20261208) çerçevenin tamamından çekilmiş (9 doğru + 6 kesin). Elle sütunu da betik sonucu görülerek doldurulmuş (`ORNEKLEM_ELLE` sabit sözlük). Kör değil.
  Kesin hata oranı için benim örneklemim ve önceki örneklem kullanılsın.
- **N-C5.** Çıktıya `datetime.date.today()` yazılıyor (`_meta.tarih` ve md başlığı). Betik başka bir gün koşulursa JSON ve md SHA'sı değişir. Tekrar üretilebilirlik için tarih sabitlenebilir.
- **N-C6.** 12:43:14 أُخَرَ "tartışmalı" sınıfında. Ancak mevcut NOM etiketi iki tahlille de uyuşmuyor, yani etiketin yanlış olduğu kesin; tartışmalı olan yalnız ACC / GEN seçimi. Kart (a)'da bu ayrım belirtilsin.

## D. Otomatik denetimler
- `cd tablolar && python ../betikler/turkce_denetim.py` → **TOPLAM karşılıksız kök anması: 0**, tabloda olmayan kök 0 (6236 ayet).
- `cd betikler && PYTHONHASHSEED=0 python3 anahtar_denetim.py` (canlı ağaç): 83088 taranan, 120 isabet. Taban (31102 / 70) ile fark sıfır değil. Taban yenileme ayrı bir iş.
  **Yeni dosyalardan gelen isabetler** (yalnız f232460 dosyaları):
  - `betikler/irab_tarama.py`: **33** isabet. Bunlar sat. 155 `عرفات` (T2), sat. 201–202 sâlim çoğul / sayı iskelet sabitleri (23; T2 / T4),
    sat. 222–224 ve 230 (`أشياء`, `أإاٱت` ×2, `اخر`) ve sat. 539–549 ELLE gerekçe metinlerindeki Arapça parçalar (5).
    Hepsi kök ya da lemma anahtarı değil, iskelet / harf sabiti ya da açıklama metni, yani **yanlış pozitif**.
  - `notlar/denetim_okuma_sonu/kesif_evre0B/`: **12** T4 isabeti (harf kümesi sabitleri, C-B3).
  - `betikler/uretim/`: **0**.
- `boyut_denetim.py`: bu iki iş okuma metni üretmediği için uygulanmadı.

## Commit şartları
1. **B:** K-B1 düzeltilsin (rapor §4 "Uyarı" paragrafındaki C-A1 cümleleri ve §9 soru 1). C-B2 yolu güncellensin. Bu belge düzeltmesi diff ile doğrulandıktan sonra B commit edilebilir.
   Kod ve SHA değişmediği için yeniden koşu gerekmiyor. K-U1..K-U3 kartları bu düzeltmeye bağlı değil; gidebilir.
2. **C:** commit edilebilir. C-C1 ve C-C2 belge düzeltmesi olarak önerilir. C-C2 kullanıcıya gidecek tartışmalı paketini etkilediği için kart gitmeden önce yapılmalı.
3. Anahtar tabanı yenilenirken irab_tarama.py'nin 33 ve kesif_evre0B'nin 12 isabeti "belgelenmiş yanlış pozitif" olarak yazılmalı.

## Ekip masası için kart önerisi (denetçi; yazılmadı, yönetici açarsa)
"Tartışmalı eğilimin morph'u izlemesi": tartışmalı vakalarda eğilim sütunu mevcut etikete eşit çıkıyorsa, bu sütun bağımsız bir tahlil değil, morph'un yankısıdır.
Ölçü: aynı yapıdaki ayet çiftlerinde (2:200 ↔ 4:77 gibi) eğilim eşit mi? Eğilim, mevcut etiket gizlenerek ikinci bir okuyucuya kör olarak verilip κ ile ölçülebilir.

---

## § Yeniden denetim (bbae469)

Denetçi, 2026-12-08. Dal `evre0-calisma`, commit bbae469. Commit atılmadı. Betik `git archive bbae469` ile çıkarılan iki ayrı kopyada koşuldu.

| İş | Hüküm |
|---|---|
| **B** | **GEÇER** (K-B1 ve C-B2 kapandı) |
| **C** | **GEÇER** (C-C1, C-C2, N-C3 (kısmen), N-C5 ve N-C6 kapandı) |

### B
- `git diff f232460..bbae469 -- notlar/URETIM_BETIKLERI_rapor.md` üç yeri değiştiriyor, başka değişiklik yok:
  1. **§4 Uyarı:** "tutmuyor / hiçbir Lo-birimli kural …" cümleleri çıkmış. Yerine şu yazılmış: C-A1'in üç dişsiz kodlaması aynı kodu veriyor (12:39'da 43, 12:41'de 85 birim), ayrışan yalnız dişli biçim (44 / 86).
     Bu, benim hesabımla (§B tablosu) birebir aynı. "Uzatma" uyarısı yerinde kalmış; doğru.
  2. **§6:** keşif betiklerinin depo yolu `notlar/denetim_okuma_sonu/kesif_evre0B/` olarak yazılmış.
  3. **§9:** eski soru 1 (C-A1) ve soru 3 (kopyalama) silinmiş. Kalan üç soru yeniden numaralanmış.
- §8'deki "C-A1'e ek bilgi" bölümü değişmemiş ve hâlâ doğru.
- Kod, README ve SHA'lar değişmedi. Yeniden koşu gerekmiyor.
- C-B3'teki anahtar isabetleri hâlâ duruyor; bunlar taban yenileme işine aktarıldı.

### C
- **Tekrar:** iki kopyada iki koşu yapıldı. JSON ve md iki koşuda **bayt bayt aynı**, commit'teki dosyalarla da aynı. Tarih artık sabit (`TARIH = '2026-12-08'`).
  md'deki betik SHA'sı (0b3d7273…) betiğin gerçek SHA'sıyla aynı. Sayı sınaması GEÇTİ.
- **Sayılar değişmedi:**
  - 968: 664 / 162 / 2 / 500.
  - 1038: 691 / 84 / 7 / 600; yön 40 / 43 / 1.
  - Örneklem 15 / 15. Aktör 72; defter 221 ayet, +166 / −165 / −1.
- **f232460 ↔ bbae469 JSON karşılaştırması** (morph adresiyle, alan alan):
  - Kesin, tartışmalı ve doğru adres kümeleri altı listenin altısında da aynı. Kesin kayıtlarda hiçbir alan değişmemiş (162 + 84).
  - Değişen yalnız şunlar:
    - (i) 1038 doğru kayıtlarının **31**'inde gerekçe metni. Bunlar 23 nâkıs fiil haberi (كان / كون ve 42:33 يَظْلَلْ) ve 8 istisna (إِبْلِيسَ ×6, 2:78 أَمَانِىَّ dahil); 31'ini tek tek okudum, hepsi doğru adlandırılmış.
      Bu düzeltmeyle N-C3'teki adlandırma hatalarının hepsi kapandı (bir yeniden taramada kalan tek isabet 17:100:5 تَمْلِكُونَ; o gerçek bir mef'ûl).
    - (ii) 9 tartışmalı kayda `mevcut_kesin_yanlis` alanı eklenmiş. Yalnız 12:43:14'te `True`, ki doğru.
    - (iii) 2:200 ve 4:77'nin gerekçe metinleri değişmiş.
    - (iv) `_meta`'da çerçeve tanımı, örneklem beyanı (`kor: false`) ve betik SHA'sı değişmiş.
  - **Bir öneri etiketi değişti:** 2:200:9'da eğilim GEN'den ACC'ye döndü, bu yüzden `onerilen` de GEN'den ACC'ye döndü. Bu, C-C2 düzeltmesinin beklenen sonucu, kayıt değil karar değişikliği.
    md'deki karar kartı (a) buna göre güncellenmiş: "4'ünde eğilim mevcutla aynı, 5'inde farklı (… 2:200:9 …)". Tutarlı.
- **C-C1:** çerçeve cümlesi md'de ve `_meta`'da "yalnız şu dört durumda çerçeveye **alınır**" diye yazılmış. Giren 3 adres (7:144:7, 34:13:11, 2:198:12) adlarıyla verilmiş. Kapandı.
- **C-C2, yeni tahlil.** **İkna edici.** Gerekçesi:
  - İki ayet artık tek eğilimde (ACC) ve bu eğilim morph etiketinden bağımsız. 2:200'de eğilim mevcut etiketle ters düştü; bu, eğilimin artık morph'u izlemediğini gösteriyor.
  - ACC tahlili nahiv geleneğinde bilinen bir tahlil: كَ-öbeği mahzûf mastarın sıfatı ya da hâl olarak mahallen mansub, أَشَدَّ bu mahalle ma'tûf, ardından gelen mastar temyiz.
  - GEN tahlilinin iki zayıflığı da doğru tarif edilmiş:
    - أَشَدَّ'yı mastara atfetmek, ardından gelen temyizle çakışıyor.
    - كُم zamirine atıf, câr tekrarlanmadan zamire atıf demek. Bunu Kûfe nahvi kabul eder, Basra nahvi zayıf sayar. Belgede "Basra'da zayıf" diye yazılmış, doğru.
  - Sınır: bu değerlendirme genel nahiv bilgisine dayanıyor. Klasik i'râb kitaplarıyla satır satır karşılaştırma yapılmadı (dış kaynak Seviye 3).
  - Bir eksik: 2:200'de ءَابَآءَكُمْ'e atıfla kurulan ikinci bir ACC tahlili de var ("atalarınızı ya da daha şiddetli olanı anar gibi"). Bu tahlil eğilimi değiştirmez, belgede anılmamış (N).
- **Kalan notlar (N, commit'i engellemez):**
  - N-C3'ün ikinci yarısı duruyor. Atıf satırlarında yanlış aleyh hâlâ var (9:72:12, 89:9:1, 89:10:1, 16:81:17, 9:69:8), 7:137:6'da amil hâlâ يُسْتَضْعَفُ yazıyor. Sonuçlar doğru, hepsi doğru sınıfında.
  - Örneklemin kör olmadığı artık beyan ediliyor (N-C4 karşılandı).
