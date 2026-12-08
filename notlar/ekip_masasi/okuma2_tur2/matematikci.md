# Okuma 2 şeması, tur 2 — matematikçi kartı (2026-12-08)

Katman: kod kitabının yapısı, ölçülebilirlik, uyum planı (bütün katmanlara ortak çerçeve). Dayanak: md. 84, md. 85 (e, f, g, h, j, k).
Kur'an üzerinde istatistik hesaplanmadı. Okuma 1'in ayet kayıtlarına bakılmadı. Örnekler sûre 37 dışından alındı. Bu kart bir öneridir, karar değildir.

## A. Kod kitabı şablonu (her alan girişi için zorunlu bölümler)
1. `alan_id`, katman, sürüm, SHA (yalnız betik çıktısından).
2. **Tanım:** tek cümle. Alan Kur'an'a dayalı bir tanım taşıyorsa tanımın dayandığı ayet adresi verilir; dış kaynak yalnız `ikincil_not` alanına yazılır.
3. **Birim:** token (s:a:k) / ayet / pasaj / kenar. Birimi belli olmayan alan kabul edilmez.
4. **Değer türü ve kümesi:** ikili, nominal, sıralı, çok etiketli, serbest metin ya da ilişki. Kapalı kümelerde her değerin bir satırlık tanımı yazılır.
5. **Karar ağacı:** sıralı evet/hayır soruları; ilk "evet" değeri belirler. Ağaç, kodlayıcının metne dışarıdan bir kategori taşımasını önler.
6. **Kapı ilişkisi:** alan başka bir alana bağlıysa (ör. "alıntı içi konuşan" ancak `alinti_derinligi ≥ 1` ise) bu yazılır. Kapı alanının uyumu ayrı, koşullu alanın uyumu yalnız iki okuyucunun da kapıyı açtığı birimlerde hesaplanır; n raporlanır.
7. **Üç ayrı eksik değer:** `uygulanmaz` (kapı kapalı), `belirsiz_metin` (metin iki okumaya açık; okuyucu iki okumayı da yazar), `belirsiz_okuyucu` (okuyucu karar veremedi). Birincil uyum hesabında bu üçü ayrı kategori sayılır. Hepsinin dışarıda bırakıldığı ikinci hesap da raporlanır.
8. **Sınır vakaları:** en az 2. **Örnek ve karşı-örnek:** her biri en az 1, pilot sûre dışından.
   Örnek (kavram tanımı): 2:2–5'te مُتَّقِين (müttakîler) sonraki ayetlerle tanımlanır (ayetler arası tanım). 2:177'de بِرّ (iyilik) "وَلَٰكِنَّ ٱلْبِرَّ مَنْ…" yapısıyla ayet içinde tanımlanır. Karşı-örnek: bir kavramın yalnızca geçtiği ayet tanım sayılmaz.
9. **Kural / el:** kural ise üretici betik ve betiğin SHA'sı; el ise kodlayıcıya verilen talimat.
10. **Körlük notu (md. 85e):** okuyucunun bu alanı doldururken neyi gördüğü, neyi görmediği.
11. **T/E/K sınıfı** (korpus dilbilimci) ve zorunlu mu.
12. **Uyum ölçüsü ve bant:** B'den seçilir, ön-kayıtta alan başına yazılır.

## B. Alan türüne göre uyum ölçüsü (önceden)
| Tür | Birincil ölçü | Ek ölçü |
|---|---|---|
| İkili / kapalı nominal | Cohen κ (2 okuyucu); Krippendorff α nominal (3 okuyucu ya da eksik veri) | Yaygınlık < %10 ya da > %90 ise PABAK + pozitif/negatif özgül uyum |
| Sıralı | Krippendorff α (sıralı metrik) | karışıklık matrisi |
| Çok etiketli (ör. kavram işlevi: tanımlanan / tanımlayan / örnek / karşıt / sonuç) | Krippendorff α, MASI uzaklığıyla | etiket başına κ (yalnız pilotta en az 20 kez kullanılan etiketler) |
| Serbest metin (meal) | (i) **gönderge uyumu**: zamir ve özne göndergeleri token adresine bağlanır, nominal κ; (ii) **içerik ortaklığı**: `meal_hiza` üzerinden aynı token için aynı karşılık oranı | (iii) dilbilimcinin kör ikili yargısı (0 fark yok / 1 üslup / 2 anlam), sıralı α; dize benzerliği (chrF) yalnız betimleme |
| İlişki (tanım bağlantısı, uç çifti) | kenar düzeyinde Dice/F1 = 2·|A∩B| / (|A|+|B|): önce "kenar var mı", sonra eşleşen kenarlarda "tür" için koşullu κ | aday evren kapalıysa (aynı ayet içi çiftler) α |

- **Güven aralığı:** kümeli bootstrap, B = 10.000, yüzdelik aralık. Tohum `default_rng([2026, 12, 8, alan_sirasi])`, `PYTHONHASHSEED=0`. Tüm metinde küme sûredir. Pilot tek sûre olduğu için pilotta küme, önceden sabitlenen 10 ayetlik ardışık bloktur (171–182 son blok, 18 blok).
- **Bantlar:** nokta kestirimi ≥ 0,80 ve %95 alt sınır ≥ 0,67 ise *güvenilir*. 0,67–0,80 arası *sınırlı*: yalnız betimleme, uyarı notuyla. < 0,67 *güvenilmez*.
- Bir alanda uygulanabilir birim 30'dan azsa sonuç "kestirilemedi" olarak raporlanır, bant verilmez.
- Bütün alanlar tek tabloda raporlanır; seçici raporlama yapılmaz.

## C. "Kur'an'a dayalı tanım" ve "uç": ölçülebilirlik riski
**Risk:** iki okuyucu serbest adlı, açık uçlu listeler üretirse ("sabır", "sabır ve tevekkül", "dayanma") uyum ölçülemez. Ayrışma, okumanın değil adlandırmanın farkını ölçmeye başlar.
**Önerim: lemma çapası, kapalı evren.**
- **Kavram kimliği** donmuş lemma envanterinden gelir (NFC, elle yazılmaz). Çok sözcüklü kavram sıralı bir lemma demetidir (ör. يَوْم + دِين). Her geçiş token adresine bağlanır. Serbest ad yalnız `ad_serbest` yan alanında tutulur ve hizalamaya girmez. Böylece "liste açık mı" sorusu kalkar: evren lemma envanteridir, okuyucu yalnız bu evrenden *seçer*.
- **Hizalama kuralı** (betik donar ve sentetik veriyle sınanır):
  - H1: aynı token + aynı lemma, tam eşleşme. Birincil ölçü budur.
  - H2: aynı ayette aynı lemma, farklı token. Kısmi eşleşme.
  - H3: aynı kök, farklı lemma. Ayrı raporlanır, birincil ölçüde eşleşme sayılmaz.
  - Çoka çok eşleşmede ayet içinde en büyük eşleşme (Macar yöntemi) kullanılır.
- **Tanım bağlantısı** bir kenardır: (kavram_id, tanımlayan ayet adresi, tür). Birincil ölçüde tolerans ±0 ayettir. İkincil ölçüde aynı pasaj eşleşme sayılır. Risk: model okuyucu bilinen tanım ayetlerini bellekten getirir (ör. 2:177). Bu yüzden "kaynağı tanıdı mı" alanı burada da zorunludur.
- **Uç** sırasız bir lemma çiftidir {k1, k2} ve metnin eşleştirdiği yerin adresiyle birlikte yazılır. Örnek: 35:19–22'de ٱلْأَعْمَىٰ / ٱلْبَصِير (kör / gören), ٱلظُّلُمَٰت / ٱلنُّور (karanlıklar / nur). 103:2–3'te istisna yapısı (insan hüsrandadır / ancak …) bir sınır işareti olarak görülür. Uç türü (karşıt / derece / geçiş) eşleşen çiftlerde koşullu κ ile ölçülür.
- **Donma:** evren (lemma) zaten kapalıdır. *Tür kümeleri* (kavram işlevi, kenar türü, uç türü) pilottan sonra donar. Donmadan sonra yeni tür eklemek şema değişikliğidir, yani sapmadır.
- **Çatal sayımı (md. 58b):** kayıt test değildir. İleride uç listesinden bir test türetilirse, o testin ön-kaydında payda okuma sonundaki *liste boyundan* alınır, seçilen alt kümeden alınmaz. Okuma sonunda liste boyu betikle kaydedilir.

## D. Pilot (sûre 37, 182 ayet)
- **Okuyucular:** iki kör ajan okuyucu (A, B), ayrı oturumlarda, mushaf sırasıyla okur. Girdi paketi betikle üretilir ve sızıntı taramasından geçer. Denetçi biçim ve sızıntı denetimi yapar. İki kayıt da donup hash'lenmeden uyum hesaplanmaz.
- **Kullanıcı örneklemi:** ~60 ayetin **20'si pilotta**. 18 bloğun her birinden 1 ayet, artı geri kalan ayetlerden rastgele 2 ayet. Tohum `default_rng([37, 2026, 12, 8])`. Liste çekildikten sonra SHA'sı alınır ve okumadan önce dondurulur. Kalan 40 ayet tüm metnin örnekleminden gelir.
- Kullanıcıya her alan için "anlaşılır mı" sorusu (1–3) da sorulur.
- **Başarı ölçütleri** (alan başına, önceden yazılır):
  1. Doldurma (belirsiz dahil) ≥ %98.
  2. `belirsiz_*` ≤ %15. %25'in üstündeyse alan yeniden tanımlanır.
  3. Uyum B bantlarına göre değerlendirilir. < 0,67 çıkan alan için üç yol var: yeniden tanım, elle doldurmadan kurala geçiş ya da alanın kaldırılması.
  4. Hizalanamayan kayıt (kimlik hatası) ≤ %5.
  5. Sızıntı = 0.
  6. Karar kuyruğu, tüm metne izdüşürüldüğünde: tek tek gelecek kart ≤ 1 / 100 ayet, toplu paket maddesi ≤ 10 / 100 ayet (md. 85h ile sabah en çok 3 kart).
  7. Süre: ajan için ayet başına süre ve token kaydedilir, eşiği yönetici belirler. Kullanıcı için ayet başına ortanca ≤ 5 dk.
- **Pilot sonrası:** şema değişikliği serbesttir. Değişiklikler listelenir, sonra yeniden dondurma yapılır (Seviye 3). Pilot uyumu yalnız şema geliştirme ölçüsüdür; şema 37'ye göre ayarlanmış olacağı için **güvenilirlik raporu sayılmaz**. Alanların %20'sinden fazlası değişirse, başka bir sûrede ikinci kısa pilot yapılır (Seviye 3). Pilot kayıtları ana veriye yalnız yeniden donan şemaya birebir uyuyorsa girer.

## E. Tüm metin
- A okuyucusu 6236 ayetin hepsini okur (yeni sürüm). B okuyucusu tabakalı bir örneklemi kör okur: ~700–840 ayet (tur 1 güç hesabı; Kur'an verisi kullanılmadı). Kullanıcının 40 ayeti bu örneklemin içinden çekilir, yani bu ayetler üç okuyuculu olur. Tabakalar ve tohum okumadan önce donar.
- Uyum bir kestirimdir: p değeri yok, aile paydasına girmez. Okuma 2'de numaralı aday açılmaz. Gözlemler `kesif_gunlugu.jsonl`'a yazılır.
- Dikkat: tüm metin okunacağı için ayrılmış (okunmamış) ayet kalmaz. Okuma 2'den doğan her test, motive eden ayetleri dışlar. Kur'an'a özgülük iddiası yine yalnız kontrol korpusuyla kurulur (md. 53d, 85j).

## F. Riskler ve öteki uzmanlara sorular
- **Riskler:** aynı model ailesinden okuyucular uyumu şişirir; kullanıcı ayetleri bu yüzden çapa görevi görür. Pilota göre ayarlanmış şema pilot uyumunu şişirir. Kapı alanlarında koşullu n küçük kalabilir. Kenar sayısı okuyucunun çalışkanlığına bağlıdır: F1 düşer ama hata yoktur. Bu yüzden iki okuyucunun kenar sayısı ayrıca raporlanır.
- **Dilbilimci:** kavram işlevi tek etiketli mi, çok etiketli mi? Çok sözcüklü kavram demetlerinin listesi önceden mi verilecek? Meal için gönderge alanı token adresli olabilir mi?
- **Kriptolog:** uç türü kümesi kapalı tutulabilir mi? Anlatı kipi kapı alanı mı (yemin → yeminin cevabı)?
- **Metin tarihçi:** kıraat farkı olan tokenlarda lemma çapası hangi okuyuşa bağlanacak?
- **Korpus dilbilimci:** lemma çapası T sınıfı mıdır? Kontrol korpusunun otomatik lemmaları (md. 85k) aynı hizalama betiğine girebilir mi?
- **Kozmolog:** K1–K4 sıralı mı, nominal mi? "Kaçırılan" alanı hangi birimde ölçülecek?

## G. Sabah kuyruğuna karar adayları
1. **Kullanıcının ~60 ayetinin bölünmesi (Seviye 2):** (a) 20 pilot + 40 tüm metin örneklemi · (b) 60'ın hepsi pilotta · (c) pilotta hiç, 60'ı sonra. Eğilim: (a). Pilotta kod kitabı anlaşılır mı sorusu da sınanmış olur.
2. **B okuyucusunun kapsamı (Seviye 3, usul / kapsam):** (a) tabakalı ~700–840 ayet · (b) 6236 ayetin tamamı · (c) B yok, yalnız kullanıcı. Eğilim: (a). (b) kesinliği az artırır, maliyeti iki katına çıkarır.
3. **Kavram ve uç kimliği (Seviye 2, ön-kayıt tanımı):** (a) lemma çapalı kapalı evren; tür kümeleri pilottan sonra donar, sonra eklenen tür sapma sayılır · (b) serbest adlı açık liste, sonradan elle eşleme · (c) okumadan önce donmuş kavram listesi. Eğilim: (a). (b) uyumu ölçülemez kılar; (c) "Kur'an'a dayalı" ilkesine aykırı olarak dışarıdan liste verir.
