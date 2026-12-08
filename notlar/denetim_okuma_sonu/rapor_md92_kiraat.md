# Denetim raporu — md. 92a / 92b uygulaması (`tablolar/kiraat_bayrak.json`, sûre 37)

Denetçi, 2026-12-08. Dal `md92-kiraat` (0461e41), taban `main` 73f345e. Düzeltme ve commit yapılmadı.
Kararlar: md. 92 (a) "(a) Okuyucu görmez" ve md. 92 (b) "(a) Tabloya girsin".
Bağımsız betik: `/tmp/claude-0/-home-claude-claude-kuran-okuma/f5b7e83c-1418-591d-bc93-87350bc863f4/scratchpad/denetim/md92/c92.py`.
Bu betik `kiraat_tablo_uret.py`'yi kullanmıyor; okuyucu kayıtlarını doğrudan okuyor.

**Bağımsızlık sınırı (beyan).** Okuyucu B kaydı bu denetçinin önceki okumasıdır. (1) ve (4)'te B ile ilgili sınamalar kendi okumamı denetlemek demektir.
Bu yüzden (4)'teki hüküm, B'nin yazdığına değil, sayfanın 600 dpi taramasına dayanıyor.

**Hüküm: GEÇER.** K bulgusu yok. İki C, üç N.

## Doğrulananlar (ölçüm)
1. **Ortak içerik.** 26 ana kayıt, 6 usûl atfı, 1 belirsiz kayıt ve 1 kapsam dışı kaydın her birini, `okuyucu_kayitlari`'nda adı geçen A ve B kayıtlarıyla karşılaştırdım.
   Karşılaştırılan alanlar: okuyan kümesi (Arapça ad), tarif cümlesi (normalleştirilince biri ötekini kapsıyor mu), harekeli biçim ve morph adresi.
   - İçerikte ayrışan kayıt tabloya **girmemiş**.
   - Betiğimin ilk geçişte işaretlediği uyumsuzlukların hepsi elle bakınca biçim farkı çıktı, içerik aynı:
     - ad yazımı: "الأصبهاني عن ورش" ↔ "ورش (رواية الأصبهاني)"; "ابن عامر" + `ihtilaf` ↔ "ابن عامر (بخلاف)"; "حمزة والكسائي وخلف" ↔ üç ayrı ad;
     - tarifte boşluk ve noktalama: "يا آن" ↔ "ياآن", "، / ·";
     - B'nin tarifinin A'nınkini kapsaması: KB-0007, 0015, 0017, 0023, 0025;
     - A'nın harekeli alanındaki parantez açıklaması: KB-0012, 0013, 0021;
     - 37:126'da kayıt bölme (A tek kayıt, B üç kayıt; KB-0022).
   - Her kayıtta tablodaki harekeli biçim iki okuyucunun biçimiyle aynı. Morph adresi iki okuyucuda kesişiyor; 37:149 yalnız A'da, tabloda bayrak "yok" olarak not edilmiş.
2. **Hafs biçimleri.** Bütün kayıtlarda `hafs_bicim`, `metin_taban.metin(37, a, "ana")`'nın ilgili token(lar)ı ile birebir aynı. Çok ayetli kayıtlar da sınandı (KB-0010 beş ayet, KU-0001 üç ayet).
   `hafs_metin_sha` her ayette metnin SHA256'sına eşit. `_meta`'daki 3 girdi SHA'sı gerçek dosyalarla eşit. PDF SHA'sı bc28da0b… dosyayla eşit.
3. **Ayet bayrağı.**
   - Bağımsız kural: ana listede (`kayitlar`) ayeti kapsayan bir `sayfada_dogrulandi` kaydı varsa "var". Bununla elde ettiğim küme tablodaki "var" kümesine **eşit (22)**; geri kalan 160 ayet "yok". Toplam 182, metin_taban'daki sûre 37 ayet sayısıyla aynı.
   - Usûl atıfları, belirsiz kayıt ve kapsam dışı kayıt bayrağı etkilemiyor; bunların ayetleri (37:1–3, 16, 53, 46, 163) "yok".
   - Ferş atıfları (KB-0004, 0008, 0009, 0010, 0016, 0026) "var" yazıyor. Bu, md. 92b'nin "20 madde + atıflar" sözüyle tutarlı.
   - 37:56 ve 37:99 (zevâid) "var" çünkü A'nın etiketi ferş; B'nin etiketiyle (usûl) "yok" olurdu. Bu `ayet_bayragi_etiket_bagimli`'de açıkça yazılmış.
     Yâ'ât-ı izâfe kayıtları da etikete bağlı, ama 37:102 zaten KB-0019 (ترى, iki okuyucuda da ferş) ile "var" olduğu için listede yok. Bu doğru.
   - Öteki sûreler: `oteki_sureler: "bilinmiyor"` (md. 92a sözüyle).
5. **Plan §7.** `git diff 73f345e..md92-kiraat -- notlar/KIRAAT_KAYNAK_PLANI.md` yalnız **bir satır** değiştiriyor (§7 körlük satırı). Eski metin satırın içinde alıntılanmış.
6. **Tekrar ve diff'ler.**
   - `git archive` ile iki kopya çıkardım, tablo dosyasını silip betiği `cwd=/` ile iki kez koştum. Çıktı ve konsol bayt bayt aynı, commit'teki dosyayla da aynı (**c07fbc99…**).
   - `veri/` diff boş. `turkce_denetim` **0**.

## (4) KD-0001: c. 2 s. 359'u okudum (PDF sayfa 359; 300 ve 600 dpi `pdftoppm` taraması, kelime düzeyinde büyütülerek)
Sayfadaki cümle (sat. 16–21; aktarımım):
> فقد أثبتها الامام أبو الفضل الرازى فى كتابه **اللوامح** أنها قراءة ابن محيصن وأبى الرجاء من غير خلاف عنهما قال وكذلك الحسن وعكرمة بخلاف عنهما وذلك فى (وان الياس، وعلى الياسين) جميعا **وافقهم ابن عامر فى (وإن الياس)** قال وهذا ما دخل فيه لام التعريف على (ياس) وكذلك (الياسين) **وقال فى سورة الانعام قرأ الحسن وقتادة وابن هرمز (والياس) بوصل الهمزة** فاللام فيه للتعريف والاسم (ياس) انتهى.

- **Kitap adı: B doğru, اللوامح.** 600 dpi büyütmede elifin ardında ح'ye bağlı küçük dolu bir mîm halkası var. ئ dişi ve hemze işareti yok.
  (Not: 150 dpi'lık ilk sayfa görüntüsünde kelime "اللوائح" gibi okunabiliyordu. A'nın hatası büyük olasılıkla bu çözünürlük yanılgısı.
  Kitabın bilinen adı da el-Levâmih'tir, ancak hüküm sayfadaki yazıya dayanıyor.) Sayfada "الامام" hemzesiz yazılı; B'nin yazımı bu.
- **Ek cümle: ikisi de doğru ama eksik alıntı.**
  - B cümleyi "وافقهم ابن عامر في (وإن الياس)" ile bitirmiş: sayfadaki metnin kesintisiz bir baş kısmı.
  - A "جميعا"dan sonra "..." ile atlamış ve el-En'âm cümlesini almış: sayfada var, atlama işaretlenmiş.
  - Ayrışma bir okuma hatası değil, alıntı sınırının farklı seçilmesi. "وافقهم ابن عامر" parçası içerik olarak önemli: on kıraat içindeki KB-0021 ile bağlantı kuruyor ve A'nın alıntısında eksik.

## Bulgular
- **C-1 (KD-0001 kayıt düzeltmesi).** `tarif_ar_A`'daki "اللوائح" sayfada "اللوامح". `tarif_uyumu: "AYRIŞIYOR"` alanı şöyle çözülebilir:
  "kitap adı sayfada اللوامح (denetçi 600 dpi okuması); iki alıntı aynı cümlenin farklı kesitleri". Tam cümle (yukarıda) kayda eklenmeli.
  Kapsam dışı kayıt bayrağı etkilemediği için sonucu değiştirmiyor. Ancak tabloya yanlış bir kitap adı girmiş olduğundan düzeltilmeli. Okuyucu A dosyası tarihî kayıt olarak kalabilir.
- **C-2 (planda iç çelişki).** `KIRAAT_KAYNAK_PLANI.md` §5'in son cümlesi (sat. 86–87) hâlâ "liste tamamlanmamış sûrelerde `belirsiz`" diyor.
  md. 92a ve tablo ise `bilinmiyor` kullanıyor. Tablo `_meta.ayet_bayragi_kurali` ayrımı açıklıyor ("'bilinmiyor' ile 'belirsiz' karıştırılmaz"), ama plan §5 güncellenmedi.
  §7 tek satır değişikliği doğru; §5'e de aynı düzeltme yapılmalı (diff ile doğrulanmış belge düzeltmesi, Seviye 1).
- **N-1.** KB-0007 ve KB-0025'te (İsbahânî yüzey biçimleri) `dogrulama: sayfada_dogrulandi`. UYUM.md ise "ortak belirsizler … `tek_kaynak / belirsiz` kalır" diyordu.
  Tarif cümlesi sayfada doğrulandı; harekeli biçim kuruldu ve `belirsiz` alanında yazılı. md. 92b'nin sözü (sayfada_dogrulandi) uygulanmış. Bayrağı etkilemiyor, çünkü 37:17 ve 37:153 başka kayıtlarla da "var".
  Şema turunda "tarif doğrulandı / biçim kuruldu" ayrımı için ayrı bir alan düşünülebilir.
- **N-2.** 37:56 ve 37:99 bayrağı A'nın etiketine dayanıyor. Bu açıkça işaretlenmiş, ama bir seçim: şema sorusu 1 (UYUM.md) çözülene kadar bu iki ayetin "var" değeri geçici. Ölçüde kullanılacaksa ön-kayıt bunu yazmalı.
- **N-3.** KB-0001 37:6 ve KB-0002'de tarif yalnız bu sayfadaki cümleyi aktarıyor. İbnü'l-Cezerî'nin başka yerdeki ayrıntısı (ör. Şu'be'nin الكواكبَ nasbı) KB-0002'de ayrı kayıt olarak var. Kayıtlar kaynağa sadık, eksik yok.

## Commit şartı
K bulgusu yok; commit edilebilir. C-1 ve C-2 küçük belge düzeltmeleri.
C-1 tablo ürettiği için betik girdisi ya da kural tarafında yapılmalı; ardından tablo SHA'sı değişir. Commit'ten önce yapılması önerilir.
