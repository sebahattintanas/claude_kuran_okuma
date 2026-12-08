# Saffât (sûre 37) kıraat farkları: en-Neşr c. 2, okuyucu B

- Kaynak: `/home/claude/dis_kaynak/kiraat/nesr_metin/nesr_cilt2.pdf`, SHA256 `bc28da0bc0005463ac8efbd9dbc38e16efeec2cb36f549a476f65f79be90ff9c` (okumadan önce yeniden hesaplandı, eşleşiyor).
- Okuma: s. 355–361 PDF'den 300 dpi'ye (taramanın kendi çözünürlüğü) basılıp şeritlere bölündü, gözle okundu. Okuyucu A'nın dosyalarına, Okuma 1 kayıtlarına ve aday havuzuna bakılmadı.
- Bölümün sınırları: başlangıç s. 356, satır 15 ("سورة والصافات" ara başlığından hemen sonra; önceki satırlar Yâsîn'in sonu). Bitiş s. 361, satır 2 ("سورة ص" ara başlığından hemen önce).
- Satır numarası: sayfa başlığı (sûre adı + sayfa no) ve ara başlıklar sayılmadan metin satırı. Bu yüzden "yaklaşık" diye verildi.
- Hafs biçimleri, morph adresleri ve ayet SHA'ları betikle alındı: `metin_taban.metin(37,a,"ana")` + `veri/morph.txt`. Betik `/tmp/claude-0/-home-claude-claude-kuran-okuma/f5b7e83c-1418-591d-bc93-87350bc863f4/scratchpad/kiraat37_B_betik/uret.py`. Token→morph eşlemesi doğrulama yapıyor (assert). 37:102'de vakıf işareti tokenları yüzünden token no ≠ morph no. 37:130'da ana taban iki token (إِلْ | يَاسِينَ), morph ise tek kelime (37:130:3).
- Kaynak harekesiz. `farkli_okuyus.harekeli` alanını B, kaynaktaki tarif cümlesinden kurdu. `tarif` alanı kaynaktan aynen alındı (ى/ي ve hemze yazımı standartlaştırıldı).
- Toplam 35 kayıt (JSON'dan sayıldı): ferş 17, bunun 1'i kapsam dışı (B-20). Ferşin dağılımı: hareke 10, harf 4, sîga 2, sözcük sınırı 1. Atıf 12 (biri usûle gönderme, B-18). Usûl (yâ'lar) 6.

## Sayfa sayfa döküm

### s. 356 (satır 15–21)
| id | ayet | ne | okuyan |
|---|---|---|---|
| B-01 | 37:1–3 | **atıf**: "تقدم موافقة حمزة لأبي عمرو في إدغام (والصافات صفا فالزاجرات زجرا فالتاليات ذكرا) من باب الإدغام الكبير" | Hamza, Ebû Amr ile birlikte |
| B-02 | 37:6 بِزِينَةٍ → بِزِينَةِ | ferş-hareke (tenvin). "فقرأ عاصم وحمزة بالتنوين وقرأ الباقون بغير تنوين" | الباقون (Âsım ve Hamza dışındaki 8 imam) |
| B-03 | 37:6 ٱلْكَوَاكِبِ → ٱلْكَوَاكِبَ | ferş-hareke. "فروى أبو بكر بنصب الباء وقرأ الباقون بخفضها" | Şu'be (râvî) |
| B-04 | 37:8 يَسَّمَّعُونَ → يَسْمَعُونَ | ferş-sîga. "فقرأ حمزة والكسائي وخلف وحفص بتشديد السين والميم وقرأ الباقون بتخفيفهما" | الباقون (Şu'be dahil) |
| B-05 | 37:11 فَٱسْتَفْتِهِمْ | **atıf**: "وتقدم (فاستفتهم) لرويس في أم القرآن" | Ruveys |
| B-06 | 37:12 عَجِبْتَ → عَجِبْتُ | ferş-hareke. "فقرأ حمزة والكسائي وخلف بضم التاء وقرأ الباقون بفتحها" | Hamza, Kisâî, Halef |
| B-07 | 37:16, 37:53 | **atıf** (s. 357:1'e taşıyor): "وتقدم (أإذا متنا، أإنا) في الموضعين من باب الهمزتين من كلمة" | belirtilmemiş |

### s. 357 (satır 1–23)
| id | ayet | ne | okuyan |
|---|---|---|---|
| B-08 | 37:17 أَوَءَابَآؤُنَا → أَوْ ءَابَآؤُنَا | ferş-hareke. "فقرأ أبو جعفر وابن عامر وقالون بإسكان الواو فيهما" ("هنا وفي الواقعة") | Ebû Ca'fer, İbn Âmir, Kâlûn |
| B-09 | 37:17 | aynı madde: "واختلف عن ورش فروى الأصبهاني عنه كذلك إلا أنه بنقل حركة الهمزة بعدها اليها كسائر السواكن. وروى الأزرق عنه فتح الواو وكذلك قرأ الباقون" | Verş, el-Isbahânî tarîki |
| B-10 | 37:18 نَعَمْ | **atıf**: "وتقدم نعم للكسائي في الأعراف" | Kisâî |
| B-11 | 37:25 تَنَاصَرُونَ | **atıf**: "وتقدم (لا تناصرون) لأبي جعفر والبزي في البقرة" | Ebû Ca'fer, el-Bezzî |
| B-12 | 37:40, 74, 128, 160, 169 | **atıf**: "وتقدم (المخلصين) في يوسف". Kaynak yerleri saymıyor; B yerleri ana tabanda arayarak buldu, yalnız konum olarak | belirtilmemiş |
| B-13 | 37:46 لِّلشَّٰرِبِينَ | **atıf**: "وتقدم (للشاربين) لابن ذكوان في الإمالة" | İbn Zekvân |
| B-14 | 37:47 يُنزَفُونَ → يُنزِفُونَ | ferş-hareke. "فقرأ حمزة والكسائي وخلف بكسر الزاي فيهما، ووافقهم عاصم في الواقعة". Burada Âsım Hafs gibi fethalı okur | Hamza, Kisâî, Halef |
| B-15 | 37:94 يَزِفُّونَ → يُزِفُّونَ | ferş-hareke. "فقرأ حمزة بضم الياء وقرأ الباقون بفتحها" | Hamza |
| B-16 | 37:102 يَٰبُنَىَّ | **atıf**: "وتقدم فتح (يابني) لحفص في سورة هود" | Hafs |
| B-17 | 37:102 تَرَىٰ → تُرِى | ferş-sîga. "فقرأ حمزة والكسائي وخلف بضم التاء وكسر الراء فيصير بعدها ياء وقرأ الباقون بفتحهما فيصير بعد الراء ألف" | Hamza, Kisâî, Halef |
| B-18 | 37:102 تَرَىٰ | usûle gönderme (metinde "تقدم" yok): "وهم على أصولهم في الإمالة وبين بين" | الباقون (imâle edenler atıfta) |
| B-19 | 37:123 إِلْيَاسَ → ٱلْيَاسَ (vasl) | ferş-harf. "واختلف عن ابن عامر في (وإن إلياس)…" s. 357:13'te başlıyor, s. 360:9'a kadar sürüyor | İbn Âmir, ihtilaflı (tarîk düzeyinde) |

s. 357:13–23, B-19'un rivayet zinciri: Bağdatlılar İbn Zekvân'ın talebelerinden (es-Sûrî, et-Tağlibî, Ahmed b. Enes, et-Tirmizî, İbnü'l-Muallâ) vasl rivayet eder. en-Nakkâş el-Ahfeş'ten, ed-Dâcûnî Hişâm ve İbn Zekvân'dan vasl ile alırdı. el-Kârzînî el-Ahfeş'in Şamlı talebelerinden vasl rivayet eder. Ayrıca İbnü'l-Ahrem talebelerinden ve el-Mutavvi'î yoluyla İbn Zekvân'dan "الوجهين". Ebü'l-Fazl er-Râzî ed-Dârânî yoluyla İbn Âmir'in bütününden vasl. İbnü'l-Allâf ve en-Nehrevânî de vasl.

### s. 358 (satır 1–24): yalnız B-19'un tartışması
- Hibetullah ve es-Saydalânî, el-Ahfeş'ten vasl rivayet eder.
- "ونص غير واحد من العراقيين على ذلك لابن عامر بكماله وأكثرهم على استثناء الحلواني فقط عن هشام".
- Ebü'l-Alâ el-Hulvânî ile İbnü'l-Ahrem'i, İbn Fâris el-Hulvânî ile el-Velîd'i istisna eder. Mekkî ve Mağrib imamları başka bir şey anmaz (قطع).
- ed-Dânî el-Fârisî'ye, o da en-Nakkâş'a okumuştur: hemze ve kat' ile. ed-Dânî: "وهو الصحيح عن ابن ذكوان … والوصل غير صحيح عنه". Gerekçesi İbn Zekvân'ın "بغير همز" sözünün yorumu.
- (قلت) ile başlayan bölümde İbnü'l-Cezerî ed-Dânî'ye itiraz eder.
- Yeni madde yok.

### s. 359 (satır 1–23): B-19 tartışması sürüyor
- s. 359:13–14: "(قلت) وبالوجهين جميعا آخذ في رواية ابن عامر".
- **B-20 (kapsam dışı)**, s. 359:16–19: er-Râzî'nin *el-Levâmih*'inden nakil: "أنها قراءة ابن محيصن وأبي الرجاء من غير خلاف عنهما قال وكذلك الحسن وعكرمة بخلاف عنهما وذلك في (وان الياس، وعلى الياسين) جميعا وافقهم ابن عامر في (وإن الياس)". On kıraat dışı olduğu için `kapsam_disi` işaretlendi, silinmedi.
- s. 359:20–21: Enâm sûresi için Hasan, Katâde ve İbn Hürmüz'ün "(والياس)" okuyuşu anılıyor. Sûre 37 dışında olduğu için kayda girmedi.
- s. 359:23: "هذا حالة الوصل؛ وأما حالة الابتداء…".

### s. 360 (satır 1–23)
- Satır 1–9: B-19'un ibtidâ hâli. Vasl okuyanlar kesreyle ya da fethayla başlar; İbnü'l-Cezerî'ye göre fetha "الصواب". "وقرأ الباقون بقطع الهمزة مكسورة في الحالين" (s. 360:8).

| id | ayet | ne | okuyan |
|---|---|---|---|
| B-21/22/23 | 37:126 ٱللَّهَ رَبَّكُمْ وَرَبَّ → ٱللَّهُ رَبُّكُمْ وَرَبُّ | ferş-hareke. "فقرأ يعقوب وحمزة والكسائي وخلف وحفص بالنصب في الأسماء الثلاثة وقرأ الباقون برفعها". Bir okuyuş grubu, üç kelime | الباقون (Nâfi', İbn Kesîr, Ebû Amr, İbn Âmir, Şu'be, Ebû Ca'fer) |
| B-24 | 37:130 إِلْ يَاسِينَ → ءَالِ يَاسِينَ | ferş-sözcük-sınırı. "فقرأ نافع وابن عامر ويعقوب (آل ياسين) بفتح الهمزة والمد وقطع اللام من الياء … وكذا رسمت في جميع المصاحف وقرأ الباقون بكسر الهمزة واسكان اللام بعدها ووصلها بالياء كلمة واحدة في الحالين . وانفرد ابن مهران بذلك عن روح فخالف فيه سائر الرواة" | Nâfi', İbn Âmir, Ya'kûb |
| B-25 | 37:130 | **atıf**: "وتقدم في الوقف على المرسوم في وصل المقطوع أنها على قراءة هؤلاء لا يجوز قطعها فيوقف على اللام…" | "هؤلاء" (belirsiz) |
| B-26 | 37:153 أَصْطَفَى → ٱصْطَفَى | ferş-harf. "فقرأ أبو جعفر بوصل الهمزة على لفظ الخبر فيبتدئ بهمزة مكسورة" | Ebû Ca'fer |
| B-27 | 37:153 | aynı madde: "واختلف عن ورش فروى الأصبهاني عنه كذلك وهي رواية إسماعيل بن جعفر عن نافع وروى عنه الأزرق بقطع الهمزة على لفظ الاستفهام وكذلك قرأ الباقون" | Verş, el-Isbahânî tarîki |
| B-28 | 37:155 | **atıf**: "وتقدم (أفلا تذكرون) في الأنعام" | belirtilmemiş |
| B-29 | 37:163 صَالِ | **atıf**: "وتقدم الوقف على (صال الجحيم) ليعقوب في بابه" | Ya'kûb |
| B-30/31/32 | 37:102 إِنِّىٓ (أرى), أَنِّىٓ (أذبحك), سَتَجِدُنِىٓ | usûl, ياءات الإضافة. "(وفيها من الإضافة ثلاث ياآت) (إني أرى · إني أذبحك) فتحهما المدنيان وابن كثير وأبو عمرو، (ستجدني إن شاء الله) فتحها المدنيان" | ilk ikisi: المدنيان (Nâfi', Ebû Ca'fer), İbn Kesîr, Ebû Amr. Üçüncüsü: المدنيان |

### s. 361 (satır 1–2)
| id | ayet | ne | okuyan |
|---|---|---|---|
| B-33 | 37:99 سَيَهْدِينِ → سَيَهْدِينِى | usûl, ياءات الزوائد. "(سيهدين) أثبتها في الحالين يعقوب" | Ya'kûb |
| B-34 | 37:56 لَتُرْدِينِ → لَتُرْدِينِى | usûl, zevâid: "(لتردين) أثبتها وصلا ورش" | Verş (yalnız vasl) |
| B-35 | 37:56 | usûl, zevâid: "وأثبتها في الحالين يعقوب" | Ya'kûb |

s. 361 satır 3'ten sonrası: "سورة ص" başlığı. Sûre 37 bölümü bitti.

## Belirsizler
1. **B-09** (37:17, el-Isbahânî): Kaynak yalnız "إسكان الواو + نقل حركة الهمزة". B'nin kurduğu yüzey biçimi (أَوَ ابَآؤُنَا) kaynakta yazılı değil, doğrulanmalı.
2. **B-24** (37:130): "وانفرد ابن مهران بذلك عن روح" cümlesinde "بذلك"nin neye gönderdiği belirsiz: Ya'kûb'un آل ياسين okuyuşu mu, الباقون okuyuşu mu? Ravh'ın tam konumu bu yüzden çözülmedi.
3. **B-25** (37:130 vakıf atfı): "على قراءة هؤلاء"daki "هؤلاء" hangi grup? Belirsiz, çözülmedi.
4. **B-28** (37:155): Atıf iki kelimelik ifadeyi anıyor; farkın hangi kelimede olduğu atıfta. Adres ikinci kelimeye verildi, bu B'nin seçimi.
5. **B-31** (37:102): Kaynak "إنى أذبحك" yazıyor, Hafs ana tabanı أَنِّىٓ (hemze fethalı). Bu kelimenin hemzesi için bölümde ayrı bir madde yok. B bunun dizgi ya da alıntı biçimi olup olmadığına karar vermedi.
6. Genel: Bütün `harekeli` biçimleri B'nin kurgusudur (kaynak harekesiz). `fark_turu` etiketi yüzeye göre verildi. Çatı, şahıs ya da bab değişen hareke farkları (B-06, B-14, B-15) `ferş-hareke` etiketi taşıyor, değişiklik notta yazılı. Başka bir kural seçilirse bu üç kayıt değişir.
7. Okuyan açılımları kıraat terimlerinin olağan karşılıklarıdır: المدنيان = Nâfi' + Ebû Ca'fer; "خلف" = Halef el-Âşir'in kendi ihtiyârı; "أبو بكر" = Şu'be; "الباقون" = sayfadaki maddede anılmayan imam ya da râvîler. "الباقون" listeleri B'nin çıkarımıdır, kaynakta adlar tek tek sayılmıyor.
8. Okunaksız yer yok. Tarama temiz; bütün satırlar okundu.

## Atıflar (çözülmedi)
| id | ayet | atıf metni | gönderilen bâb |
|---|---|---|---|
| B-01 | 37:1–3 | تقدم موافقة حمزة لأبي عمرو في إدغام (والصافات صفا فالزاجرات زجرا فالتاليات ذكرا) من باب الإدغام الكبير | باب الإدغام الكبير |
| B-05 | 37:11 | وتقدم (فاستفتهم) لرويس في أم القرآن | Fâtiha (أم القرآن) |
| B-07 | 37:16, 37:53 | وتقدم (أإذا متنا، أإنا) في الموضعين من باب الهمزتين من كلمة | باب الهمزتين من كلمة |
| B-10 | 37:18 | وتقدم نعم للكسائي في الأعراف | A'râf ferşi |
| B-11 | 37:25 | وتقدم (لا تناصرون) لأبي جعفر والبزي في البقرة | Bakara ferşi |
| B-12 | 37:40, 74, 128, 160, 169 | وتقدم (المخلصين) في يوسف | Yûsuf ferşi |
| B-13 | 37:46 | وتقدم (للشاربين) لابن ذكوان في الإمالة | باب الإمالة |
| B-16 | 37:102 | وتقدم فتح (يابني) لحفص في سورة هود | Hûd ferşi |
| B-18 | 37:102 | وهم على أصولهم في الإمالة وبين بين | imâle / beyne beyne usûlü (bâb adı yok) |
| B-25 | 37:130 | وتقدم في الوقف على المرسوم في وصل المقطوع … | الوقف على مرسوم الخط (وصل المقطوع) |
| B-28 | 37:155 | وتقدم (أفلا تذكرون) في الأنعام | En'âm ferşi |
| B-29 | 37:163 | وتقدم الوقف على (صال الجحيم) ليعقوب في بابه | "في بابه" (vakıf bâbı, adı yok) |

## Kapsam notları
- "هنا وفي الواقعة" (B-08, B-14): Vâkıa sûresindeki karşılıkları kayda girmedi (pilot yalnız sûre 37).
- B-20 kapsam dışıdır (on dışı; İbnü'l-Cezerî delil olarak naklediyor).
