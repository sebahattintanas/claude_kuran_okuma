# Denetim raporu — dilim3 (O9, O10, O11, E1–E3; md. 54 m–q, 55 a–d; 75304f1..fa49542)

Denetçi: bağımsız ajan, 2026-12-06. Depoda hiçbir dosya değiştirilmedi, commit atılmadı. Yeniden koşumlar
`git archive` ile /tmp'ye açılan anlık görüntülerde yapıldı (/tmp/d3_*). Bir ara /tmp'de geçici bir git worktree açıldı;
işi bitince `git worktree remove` + `prune` ile kaldırıldı (`git worktree list` yalnız ana depoyu gösteriyor, `git status` temiz).
Rastgele örneklem seed'leri: E2 meal örneklemi `random.seed(5503)` (35 öge), O11 `random.seed(20261206)` (25 öge),
O9 lemma okuması `random.seed(549)` (25 öge).

## DOĞRULANDI

**O9 (b) — md. 54m, 75304f1**
- `kok_lemma_turkce.json` @75304f1: 4.635 çift; kavram_tablosu 2.185 lemma / 29.962 token, el 158 / 10.489, kok_tek_lemma 724 / 4.542,
  kok_miras 1.568 / 5.276 (%10,50). `tablolar/girdi/o9_lemma_el_karsilik.txt` 158 satır. Defterdeki sayıların hepsi tutuyor.

**O9 (a) — md. 54n, 051d40f (+08242bc)**
- κ'yı ham çıktılardan (`tablolar/o9_tur/parti_*.json` ve `ornek_*`) kendi betiğimle yeniden hesapladım: kök 'eksik' kararında
  n=57, uyum 0,9649, **κ = 0,9162** (iki tarafta da eksik=17). Lemmada n=273, Jaccard ortalaması 0,7051, ortak kelime oranı 0,9707.
  Bu değerler `ciktilar/o9_uyum.json` ve defterle birebir aynı.
- Partilerin toplamı: 1.568 lemma, 380 kök, 82 eksik=true, 54 emin=false. 08242bc'deki 43 → 54 düzeltmesi doğru.
- `kok_lemma_turkce.json` içinde 1.568 'ajan_o9' kayıt var, hepsi parti çıktısıyla birebir aynı (uyumsuz 0). 'kok_miras' kaynaklı kayıt kalmadı.
- Benim okuduğum 25 ajan karşılığında (seed 549) yanlış yok.

**O9 (o) — md. 54o, 04732f4**
- `kok_turkce.json` içinde tam 82 kök değişti; bu küme `o9_kok_eksik_oneri.json` ile aynı. 81 kök "eski; öneri" biçiminde; tek istisna
  أني, defterde anlatıldığı gibi el ile genişletilmiş. Arapçayla karşılaştırdım: 55:44 آنٍ, 88:5 آنية 'kaynar', 76:15 آنية 'kaplar' doğru.
  Eski değerler ve gerekçeler `kok_gloss_duzeltme.json`'da duruyor.

**O10 — md. 54p, a1b86ef**
- `o10_gloss2.py`'yi hem a1b86ef'te hem HEAD anlık görüntüsünde yeniden koştum. Bütün assert'ler geçti.
  `gloss2.json` ve `o10_gloss_tarama.json` iki koşumda da depodakiyle bayt bayt aynı: 6.214 ayet, 50.268 token;
  لهم 51 / همن 3 / fâsıla parçaları 2+2+1=5.
  (kok_lemma_turkce'deki 50.269 token ile 1'lik fark, aynı kelimedeki iki köklü segmentin tekilleştirilmesinden geliyor; sorun değil.)
- Sınama örnekleri: 28:6 / 28:8'de همن yok; لهم yalnız 91:8'de (ألهمها, gerçek kök); 28:81'de رين yok;
  71:23'te 'Vedd-putu', 'Suvâ', 'Nesr' var, 'sevgi' / 'saat' yok.

**O11 — md. 54q, 51da322**
- `o11_mecrur_ilgi.py` HEAD'de yeniden koşuldu. Çıktı depodakiyle aynı; tek fark elle eklenmiş `_meta.orneklem` (aşağıda düşük bulgu).
  Sayılar tutuyor: 248 token / 229 ayet; harfcer tekil 23, çoğul 154; izafet tekil 26, çoğul 45. 3:15 ve 2:257 sınamaları geçti.
- Morfolojik mecrurluk doğru: 25 rastgele örnekte 25/25 vakada ilgi zamiri gerçekten harf-i cer ya da izafetle mecrur.

**E1 — md. 55a, de3d36a**
- `e1_thumme.py` 51da322 anlık görüntüsünde yeniden koşuldu. Sonuçtaki `okuma_metni.json` de3d36a ile bayt bayt aynı.
- Yaprak düzeyinde diff aldım: 138 dizge değişmiş, karakter düzeyinde **282 işlemin hepsi 'th'→'s'** (thumm[ae]→summ[ae]).
- Dokunulan alanlar: mercek 66, not_ (çıpa / işaretli) 44, ariza 26, _kapanis_notu 2. **meal ve ar alanlarına hiç dokunulmamış.**
- Ayrıca: okuma metninde ayrı bir "transliterasyon alanı" yok. Değişen yazımlar mercek'in ◇ satırında ve serbest not metinlerinde
  geçen transliterasyonlar. Yani değişiklik yalnız transliterasyon dizgelerine dokunuyor, ama birden çok alanda.

**E1/2 — md. 55b, 1d0fad1**
- `e1_translit.py --uygula` de3d36a üzerinde yeniden koşuldu. okuma_metni ile test, sözlük ve günlük çıktılarının dördü de bayt bayt aynı.
- Sayılar tutuyor: 7.448 hizalanmış çift, yayılım öncesi sözlükte 54 çift (50 ayet), sonrasında 86 çift / **81 ayet / 198 değişim**.
  Harf testi dağılımları defterle aynı.
- Karakter düzeyinde: h→x 167, th→s 26, dh→z 5 (toplam 198). Başka işlem yok.
- Alanlar: mercek 81, not_ 15, olcum 2, dikey 2. **meal ve ar alanlarına dokunulmamış.**
- 86 (ayet, yazım) çiftinin hepsini Arapçayla elle kontrol ettim (خ / ث / ذ). Hepsi doğru, yanlış harf eşlemesi yok.

**E2 — md. 55c, 84e9ba0**
- κ'yı ham çıktılardan yeniden hesapladım: n=49, uyum 0,9184, **κ = 0,8275**. Karışıklık matrisi `e2_uyum.json` ile aynı.
- Karar dağılımı 249 öge: meşru 169, birleştir 78, ayır 2. `e2_meal_kararlari.json` parti çıktılarıyla birebir aynı.
- Önerilen değişiklik sayısı 187 = 99 uygulanan + 4 emin değil + 69 yinelenen + 3 Claude çıkardı + 12 örtüşme. Bu döküm tutuyor.
- `e2_tur_girdi.py` (çıktısını /tmp'ye yönlendirdim): 249 öge, 10 parti, uyum partileri [2, 10]. Girdiler /home/claude/e2_tur'dakilerle aynı.
- `e2_tur_birlestir.py --uygula` 1d0fad1 üzerinde yeniden koşuldu. okuma_metni, günlük, uyum ve kararlar dosyası bayt bayt aynı.
- `okuma_metni.json` diff'i: 1d0fad1→84e9ba0 arasında **yalnız `meal` alanı** değişmiş; 90 kayıtta 99 değişiklik, kayıt kümesi günlükle aynı.
  51da322→84e9ba0 aralığındaki öteki alan değişiklikleri E1'e ait.
- Rastgele 35 değişiklik (seed 5503) ve ayrıca 99'unun tamamı Arapçayla karşılaştırıldı. Anlam kaydırma ya da ekleme bulmadım
  (عمل işle-→yap-, دعو dua et-→çağır-, نهي alıkoy-→men et-, تذكر düşün-→öğüt al-, أوحي, زُيِّن, شهد, أطاع, جعل nesne yapısına göre).
  Tek dilbilgisi hatası 7:30'da (aşağıda).
- Dışlananlar gerekçeli: 2:200 ve 5:93 ×2 defterde açıklanmış.

**E3 — md. 55d, fa49542**
- `kok_turkce.json`'da yalnız 4 kök değişti (جبت, شجر, أدي, كلل); eski değerler `kok_gloss_duzeltme.json`'da (94→98 kayıt).
  Arapçayla uyumlu: 4:65 شَجَرَ بَيْنَهُمْ; 4:12 / 4:176 كَلالَة.

**Genel**
- Dondurulmuş dosyalara (`veri/morph.txt`, ONKAYIT*, esma_h14*, ek435_*) bu aralıkta dokunulmamış.
- `okuma_metni.json` kompakt JSON; öteki tablolar indent=1 (gloss2 hariç, aşağıda).
- Her commit'teki dosya kümesi kararla örtüşüyor; kararsız değişen dosya ya da alan bulmadım.

## BULGULAR

**Orta**

1. **gloss2 ile kok_lemma_turkce, O9 kök düzeltmelerini almamış.** 04732f4 (O9) 82 kökü genişletti, fa49542 (E3) جبت'in değer yükünü kaldırdı.
   Ama `kok_lemma_turkce.json` en son 051d40f'te değişti; kok_tek_lemma kaydı olan lemmalar eski kök karşılığıyla duruyor.
   gloss2 de a1b86ef'te bu tablodan üretildiği için yanlış karşılıkları taşıyor. Etkilenen 5 lemma, 17 token:
   - عوم|عام → 'yüzme' (9 token; doğrusu 'yıl')
   - بهم|بَهِيمَة → 'dilsizlik, belirsizlik' (3)
   - فتل|فَتِيل → 'bükme, ip' (3)
   - مطو|يَتَمَطَّى → 'uzatma, mühlet' (1)
   - جبت|جِبْت → eski, değer yüklü metin (1; gloss2 4:51'de doğrulandı)

   O9'un tam bulduğu hatalar gloss2'de, yani "sayımda esas" olan alanda, sürüyor.
2. **O11: 'aktör' alanında insan / fail olmayan göndergeler, defterde bildirilenden çok daha fazla.**
   Tekil vakaların 49'unu tek tek okudum; yaklaşık 28'inde gönderge bir şey ya da içerik, kişi değil.
   - İzafet tekil 26'nın 18'i: 2:59, 2:120, 3:50, 4:81, 7:53, 7:162, 10:46, 13:40, 27:72, 29:7, 30:41, 35:37, 39:35 ×2, 40:28, 40:77, 41:27, 43:63
     ('gayra'llezî', 'ba'da'llezî', 'ahsene'llezî kânû ya'melûn' …).
   - Harfcer tekil 23'ün 10'u: 3:72, 3:183, 7:76, 7:87, 9:69 (tartışmalı), 17:73, 17:86, 29:46, 34:37, 43:43 ('bi'llezî ûhiye' …).

   Buna göre izafet türünde gürültü en az 18/71 ≈ %25 (defter "~%13" diyor), tekil türde ≈ %57, bütün alanda ≈ %11.
   Çoğul (allezîne) vakalarında sorun görmedim. Defterdeki 15'lik izafet örneklemi gürültüyü düşük tahmin ediyor.
3. **E2: 40/249 öge (%16) ajana meal verilmeden karara bağlanmış.** `e2_tur_girdi.py` çıktısında "meal yok 40" yazıyor; bunların 38'i 'meşru'.
   Gerekçelerde "meal görülmedi" deniyor (ör. 'ecel', 'ehl'). Defterdeki "meşru 169" sayısı bu 38 incelenmemiş ögeyi ayırmıyor.
   E4'te kesik girdiler için verilen "fiilen incelenmedi" hükmünün benzeri burada da geçerli.
4. **E2: κ = 0,827 yalnız karar etiketinin uyumu; değişikliğin içeriğinde uyum çok daha düşük.**
   Uyum partilerinde iki ajanın da 'birleştir' dediği 12 öge var. Bunlarda önerilen meal değişikliklerinin ortaklığı 12/27 ≈ 0,44 (Jaccard).
   - 'ağnâ': bir ajan 'yarar sağla-', öteki 'fayda ver-' yönünde birleştirmiş; ortak değişiklik 0. Uygulanan yön 'fayda → yarar' (7:48, 40:82).
   - 'zikrâ': ortak değişiklik 0.

   Defterdeki "uyum %91,8, κ 0,827" ifadesi meal değişikliklerinin güvenilirliği gibi okunabilir.

**Düşük**

5. **E2, 7:30'da dilbilgisi hatası.** "Bir bölüğe yol gösterdi" → "Bir bölüğe doğru yola iletti". 'doğru yola ilet-' belirtme hâli ister;
   doğrusu "Bir bölüğü doğru yola iletti" (فَرِيقًا هَدَىٰ). Talimat "ek uyumunu koru" diyor; 5:108 ve 64:11'de aynı dönüşüm doğru yapılmış.
6. **E2'deki 'ayır 2' kararının ikisi de `emin: false` ve hiç değişiklik içermiyor** ('bırak- elqâ/terake', 'yol sebîl/tarîq/sırât').
   Defter bunları çözülmüş karar gibi sayıyor; aslında açık kaldılar.
7. **E2 birleştirmeleri kısmi kaldı.** Ör. 'elîm' için 'acı' seçildi, ama okuma metni mealinde 16 'acıklı' hâlâ duruyor
   (değişen 2 ayet: 5:36, 5:73). Ajanlar yalnız gördükleri mealde değişiklik yapabildi.
   Sonraki 6f6f652 (md. 55g, yayılım) bunu kısmen ele alıyor olabilir; o commit dilimimin dışında.
8. **E1/2: kök tabloları ile okuma metni ayrıştı.** 56:28 ve 55:66'nın `olcum` / `dikey` alanlarındaki kök karşılığı metni
   ('mahdûd'→'maxdûd', 'naddâhatân'→'naddâxatân') değişti; kaynağı olan `kok_turkce.json` ve `kok_lemma_turkce.json` eski yazımda kaldı.
   Ayrıca e1_translit.py docstring'i "bütün dizgelerde" diyor; kod ayet kaydıyla sınırlı (kod doğru, belge yanlış).
9. **Yeniden koşulabilirlik (kural 6).** `o9_tur_birlestir.py` ve `e2_tur_birlestir.py` sabit mutlak yoldan (`/home/claude/o9_tur`,
   `/home/claude/e2_tur`) okuyor; ajan **girdi.json**'ları depoda yok, yalnız çıktılar `tablolar/*_tur/` altına kopyalanmış.
   Girdiler girdi betiğiyle yeniden üretilebiliyor (E2'de doğruladım), ama üretim depo durumuna bağlı. Ek olarak:
   - `o9_tur_birlestir.py` ikinci kez koşulursa `assert kaynak == 'kok_miras'`'ta düşer (idempotent değil).
   - `e2_tur_birlestir.py` docstring'i "çakışan iki değişiklik varsa ikisi de uygulanmaz" diyor; kod en uzun parçayı uyguluyor (defter bununla uyumlu).
10. **O11 `_meta.orneklem` elle eklenmiş.** Betik bu alanı yazmıyor; yeniden koşumda kaybolur.
11. **O10: `gloss2.json` indent=1 değil** (tek satır; kural 3'e göre öteki tablolar indent=1).
    Ayrıca karar 52c'deki "türkçe denetimi aynı token ölçütüne geçer" adımı uygulanmamış: gloss2'yi okuyan başka betik yok,
    blok betikleri hâlâ `gloss_gecis` kullanıyor. Liste "O10 TAMAM" diyor.
12. **08242bc defterdeki 54n satırını geriye dönük düzeltti** (emin değil 43 → 54). Yeni değer doğru; ama düzeltme ek not olarak değil,
    satırın üzerine yazılarak yapılmış.
13. **O9 yalıtım** (bilgi): ornek_1 ajanının başka ajanın betiğini gördüğü yalnız öz-bildirimle kayıtlı; iki ajan da aynı model ailesinden.
    κ 0,916 bu sınırla okunmalı (defter bunu zaten yazıyor).

## ÖNERİ (uygulama yok)

- (1) `kok_lemma_turkce.json`'da kaynağı kok_tek_lemma olan lemmaları güncel `kok_turkce`'den yenileyin. Yeni değeri yeni alana yazın,
  eskisini koruyun (ya da lemma karşılığını el ile verin; عام → 'yıl'). Sonra `o10_gloss2.py`'yi yeniden koşun ve 17 tokenlik farkı deftere yazın.
- (2) `mecrur_ilgi_aktoru`'na bir 'gönderge' alt alanı ekleyin (kişi / şey). Hiç değilse tekil vakaları (49) elle sınıflayın.
  Aktör sayımlarının ikinci sürümü yalnız çoğul ve kişi göndergeli vakalarla verilsin. Defterdeki "~%13" ifadesi ek notla düzeltilsin.
- (3) E2'de meal görülmeden 'meşru' denen 38 ögeyi "incelenmedi" diye işaretleyin. Gerekirse meal bağlamıyla yeniden tura sokun (E4b gibi).
- (4) Uyum raporuna değişiklik düzeyi ölçü ekleyin: birleştir / birleştir çiftlerinde seçim ve değişiklik örtüşmesi.
- (5) 7:30'u "Bir bölüğü doğru yola iletti" yapın. Bu bir E düzeltmesi olarak kararla girmeli.
- (6) 'ayır' kararlı iki ögeyi defterde "açık (emin değil)" diye işaretleyin.
- (8) E1/2'nin olcum / dikey'e yaydığı yazımları kök tablolarıyla eşitleyin, ya da metin–tablo ayrımını not edin.
- (9) Ajan girdi.json dosyalarını `tablolar/*_tur/` altına kopyalayın. TUR yolunu argümana ya da depo içi bir göreli yola çevirin.
- (10) `orneklem` notunu betiğe taşıyın ya da ayrı bir dosyaya yazın.
- (11) Kural 3'ün gloss2 için istisna olup olmadığına karar verin. "türkçe denetimi gloss2'ye geçer" adımını yapılacaklara ekleyin.
