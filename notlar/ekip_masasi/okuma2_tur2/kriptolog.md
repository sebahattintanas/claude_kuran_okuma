# Kriptolog — Okuma 2 şeması, tur 2 (2026-12-08)

Öneridir, bulgu değildir. Kur'an üzerinde istatistik hesaplanmadı; Okuma 1 ayet kayıtlarına bakılmadı (md. 85e). Örnekler sûre 37 dışından, metin `betikler/metin_taban.py` (md. 83) ile alındı.
Dayanak: md. 84b (ne anlatıyor / kavramlar / uçlar; tanım Kur'an'a dayalı), md. 85, md. 72 (hitap sonradan türetildi), md. 76 (K-3: hitap 3/3 desteklenmedi).

## A. Anlatı katmanı ("ne anlatıyor?")
Ortak kural: her alan `kaynak: kural|el`, `belirsiz: evet/hayır + gerekçe`, şema SHA taşır. Değerler kapalı küme + `diğer:<metin sözcüğü>`; aktör kimlikleri dış adla değil, metindeki lemma ile yazılır (md. 84b). **Birim söz birimidir** (kelime aralığı: ilk–son token); ayet özeti betikle türetilir.

| Alan | Tanım | Değerler | Birim | Zorunlu | Kural / el | Körlük notu |
|---|---|---|---|---|---|---|
| `konusan` | sözü söyleyen | Allah · peygamber · melek · adlı aktör (lemma) · adsız aktör · topluluk · şeytan / İblîs · belirsiz | söz birimi | evet | el; 1P / قَالَ işareti kural ön-dolgu **okuyucuya gösterilmez**, sonra uyum | Okuma 1 `sah`/`ilt` gizli |
| `muhatap` | sözün yöneldiği | müminler · insanlar · peygamber · kitap ehli · adlı / adsız aktör · Allah (dua) · belirsiz · yok | söz birimi | evet | el | — |
| `hitap_bicimi` | yöneliş biçimi | yâ'lı · M1 yâ'sız · M2 harfsiz · قُلْ aktarımı · dolaylı (3. şahıs) · yok | söz birimi | evet | kural (yâ, قُلْ) + el (M1/M2) | md. 72 tanımları **açık kural** |
| `alinti_derinlik` | söz içinde söz düzeyi (0 = çerçeve) | 0,1,2,3… + başlangıç / bitiş token | token aralığı | evet | el; قَالَ / يَقُولُ / قِيلَ kural ön-işaret | — |
| `kip` | söz edimi | anlatı · hüküm · çağrı / emir · tasvir · soru · yemin · dua · söz aktarımı · müjde / uyarı | söz birimi (çoklu olabilir) | evet | el | — |
| `sahne` | sözün içeriğinin zamanı / yeri | dünya-şimdi · geçmiş kıssa · âhiret · yaratılış / başlangıç · gelecek-dünya · zamansız | söz birimi | evet | el | Okuma 1 `zaman_of()` gizli (bilinen sınır, md. 87c) |
| `aktor_rol` | anılan aktör + rolü | aktör lemması × {konuşan, muhatap, fail, maruz, anılan} | token | hayır (aktör varsa evet) | el; adlı aktör kural ön-dolgu | `adli2`/`adsiz3` gizli |
| `rab_gonderge` | رَبّ kimi gösteriyor | Allah · Allah dışı · tartışmalı | token | رَبّ varsa evet | el | `rab_gonderge.json` gizli |
| `pasaj_siniri` | anlatı biriminin sınırı | {başlangıç ayet, gerekçe: sahne / konuşan / kip değişimi} | ayet | evet | el; **blok sonunda donar** | testte birincil değil (E-3) |

Örnekler: 2:21 يَٰٓأَيُّهَا ٱلنَّاسُ ٱعْبُدُوا۟ رَبَّكُمُ "Ey insanlar, Rabbinize kulluk edin" → konuşan Allah, muhatap insanlar, yâ'lı, kip çağrı, sahne zamansız.
2:30 وَإِذْ قَالَ رَبُّكَ لِلْمَلَٰٓئِكَةِ … قَالُوٓا۟ أَتَجْعَلُ "Rabbin meleklere dedi … dediler: kılacak mısın" → derinlik 0 (çerçeve, peygambere hitap) → 1 (Allah → melekler) → 1 (melekler → Allah, kip soru); sahne yaratılış.
91:1 وَٱلشَّمْسِ وَضُحَىٰهَا "Güneşe ve kuşluğuna andolsun" → kip yemin. 1:6 ٱهْدِنَا ٱلصِّرَٰطَ ٱلْمُسْتَقِيمَ "Bizi dosdoğru yola ilet" → konuşan topluluk (biz), muhatap Allah, kip dua.

## B. Uç katmanı ("hangi uçlara dokunuyor?") — en önemli kısım
**İlke:** uç = metnin **kendi işaretiyle** iki kavramı karşı karşıya koyduğu yer. Okuyucu kutup icat etmez; işaret yoksa uç kaydı yoktur (o zaman en çok keşif günlüğüne not).

**Katman 1 — işaret (kural, donmuş kalıp listesi, ayet okunurken betik ön-dolgu):**
| İşaret türü | Kalıp | Örnek |
|---|---|---|
| `esitsizlik` | لَا / مَا / هَلْ + يَسْتَوِى | 35:19–20 وَمَا يَسْتَوِى ٱلْأَعْمَىٰ وَٱلْبَصِيرُ · وَلَا ٱلظُّلُمَٰتُ وَلَا ٱلنُّورُ "Kör ile gören bir olmaz, karanlıklar ile nur da" |
| `iki_grup` | أَصْحَٰبُ X … أَصْحَٰبُ Y; فَأَمَّا … وَأَمَّا | 59:20 لَا يَسْتَوِىٓ أَصْحَٰبُ ٱلنَّارِ وَأَصْحَٰبُ ٱلْجَنَّةِ "Ateşin halkı ile cennetin halkı bir olmaz" |
| `yon` | مِنَ X إِلَى Y (ve tersi) | 2:257 يُخْرِجُهُم مِّنَ ٱلظُّلُمَٰتِ إِلَى ٱلنُّورِ … مِّنَ ٱلنُّورِ إِلَى ٱلظُّلُمَٰتِ "karanlıklardan nura … nurdan karanlıklara" |
| `duzeltme` | بَلْ · لَٰكِنْ / لَٰكِن · أَمْ (ayırıcı) | 2:154 أَمْوَٰتٌۢ ۚ بَلْ أَحْيَآءٌۭ "ölüler demeyin; bilakis diridirler" |
| `tibak` | aynı pencerede tek kalıpta iki zıt fiil / sıfat (tabiiyet: aynı vezin, وَ ile bağlı) | 3:106 تَبْيَضُّ وُجُوهٌۭ وَتَسْوَدُّ وُجُوهٌۭ "yüzler ağarır, yüzler kararır" |
| `karsilik` | ödül–ceza paralel cümlesi (mukâbele) | 57:13 بَاطِنُهُۥ فِيهِ ٱلرَّحْمَةُ وَظَٰهِرُهُۥ مِن قِبَلِهِ ٱلْعَذَابُ "içi rahmet, dışı azap" |
| `ara` | بَيْنَ ذَٰلِكَ · لَا إِلَىٰ … وَلَا إِلَىٰ | 4:143 مُّذَبْذَبِينَ بَيْنَ ذَٰلِكَ لَآ إِلَىٰ هَٰٓؤُلَآءِ وَلَآ إِلَىٰ هَٰٓؤُلَآءِ "ikisi arasında bocalayan; ne bunlara ne onlara" |

**Katman 2 — uç kaydı (el, ayet anında; okuyucu işareti onaylar / reddeder / işaretsiz kalıp ekler):**
`{uc_id, ayet, isaret_turu, isaret_token, kutup_a: {token aralığı, lemma}, kutup_b: {…}, pencere: ayet|pasaj|±3 ayet, iliski: karsit|derece|gecis|ara, yon: simetrik|a→b, ara_ogesi (varsa), kaynak: kural_onay|el_ek, belirsiz}`.
- Kutup adı **metindeki lemma**dır (ٱلظُّلُمَٰت / ٱلنُّور), dış etiket ("kötülük / iyilik") yazılmaz; serbest Türkçe karşılık ayrı alan, ikincil.
- **Ara durum:** `iliski: ara`, `ara_ogesi` = aradaki grup (4:143 مُّذَبْذَبِينَ), iki kutup bağlamdan (pencere ±N) bağlanır; bağlanamazsa `belirsiz`.
- 39:9 قُلْ هَلْ يَسْتَوِى ٱلَّذِينَ يَعْلَمُونَ وَٱلَّذِينَ لَا يَعْلَمُونَ "Bilenlerle bilmeyenler bir olur mu?" → `esitsizlik`, kutuplar aynı lemma + olumsuzluk: `iliski: karsit`, `kutup_b.olumsuz: evet` alanı gerekir.

**Katman 3 — uç grafı (betik, sûre sonu ve okuma sonu):** düğüm = lemma, kenar = uç kaydı (tür etiketli). Sûre sonunda okuyucu yalnız **birleştirme** yapar (aynı kutbun farklı lemmaları: el, gerekçeli, ayrı kayıt), yeni uç eklemez.

**Çatal:** uçlar önceden listelenmez (Okuma 1 / tefsir kutup listesi yok); **yalnız işaret kalıp listesi donar.** Pilottan sonra kalıp eklemek yeni şema sürümüdür (çatal sayılır).

**Rastgele-anahtar kontrolü (yalnız öneri, sonradan):**
1. *Birlikte-geçiş nullı:* uç çiftlerinin aynı pencerede birlikte geçişi, sıklık / DP eşleşik rastgele lemma çiftlerine karşı (havuz kuralı md. 71l usulü).
2. *İşaret-yer değiştirme:* kalıp konumu sûre içinde karıştırılır; kalıbın yakaladığı çiftlerin "karşıtlık" oranı mekanik hata düzeyini verir.
3. *Kör çift etiketleme:* gerçek uç çiftleri + aynı pencereden rastgele çiftler karışık verilir, ikinci okuyucu / kullanıcı "karşıt mı" der — okuyucunun her şeye karşıtlık atama eğilimi ölçülür.
4. *Kontrol korpusu (md. 53d):* aynı kalıp listesi (T sınıfı) kontrol metninde.
Ne kanıtlamaz: Kur'an'ın "ikili yapıda" olduğunu; Arapçada tıbâkın genel yaygınlığından ayrımı; grafın merkez düğümünün anlam merkezi olduğunu.

## C. Keşif günlüğü ve merkez kataloğu
`kesif_gunlugu.jsonl` (yalnız ekleme; her satır önceki satırın SHA'sını taşır, zincir betikle denetlenir):
`{no, zaman, okuyucu, sema_sha, okunan_son_ayet, ilk_fark_ayeti, motive_eden_ayetler[], gozlem (yorumsuz, ≤2 cümle), ekranda_acik[] (alan / ölçü), etiket: "okurken fark edildi", ileri_tahmin: null | {kapsam: okunmamış sûreler, tahmin, sayım kuralı}, onceki_sha}`.
Okuma sırasında numaralı aday açılmaz; ileri tahmin ancak sûre sınırında ve okunmamış bölüm için yazılır.

**Merkez kataloğu** (`tablolar/merkez_katalogu.json`, şema ile birlikte donar): `{M-id, ad, sorgu (hangi alanlardan), havuz_kurali, havuz_kurulur_mu, statu: test|betimleme, gerekce}`. Önerilen başlangıç: M-1 lafız · M-2 Rab (`rab_gonderge=Allah`) · M-3 hitap (yâ'lı ∪ M1) · M-4 konuşan=Allah 1P · M-5 âhiret sahnesi · M-6 uç grafının en yüksek dereceli düğümü (tanım önceden, kimliği sonra). md. 71l deneyimiyle M-1/M-2 baştan "betimleme" olabilir; matematikçi karar vermeli.

## D. Riskler ve sorular
- **Apofeni:** okuyucu her yakın çiftte karşıtlık görür → B-3 kör çift kolu şart. **Tefsir belleği:** model kutupları ezberden tanır → "kaynağı tanıdı mı" alanı uç kaydına da.
- İşaret listesini sonuca bakarak genişletmek; pasaj sınırının döngüselliği (K-4).
- **Dilbilimciye:** sınır önerim: kavram kimliği (lemma / kök, tanım bağlantıları, işlev) dilbilimcinin; "karşıt" ilişkisinin **tek yazım yeri uç kaydı**, kavram kaydı yalnız `uc_id` gösterir (iki yerde yazılırsa çelişki). `tibak` kalıbında vezin / tabiiyet koşulunu sen mi tanımlarsın? Olumsuzlanmış aynı lemma (39:9) kavram mı, uç mu?
- **Matematikçiye:** uç kaydı için uyum birimi (çift düzeyi; kutup sınırı farkı nasıl sayılır)? Çok değerli `kip` için α türü? M-1/M-2 havuzu yeni tabanla kurulabilir mi?

## E. Sabah kuyruğu karar adayları
1. **Uç kaydının doldurulma zamanı (Seviye 2).** (a) ayette kural işaret + okuyucu onayı, sûre sonunda yalnız birleştirme · (b) yalnız ayette el · (c) yalnız sûre sonunda. Eğilim (a).
2. **Uçların önceden tanımı (Seviye 2, çatal).** (a) yalnız işaret kalıp listesi donar, kutuplar metinden · (b) önceden kutup listesi (Okuma 1 / dış) · (c) kalıp listesi de yok. Eğilim (a).
3. **Pasaj sınırının kullanımı (Seviye 2).** (a) el sınırı blok sonunda donar; testlerde birincil pencere sabit (±N ayet), el sınırı ikinci kol · (b) yalnız sabit pencere · (c) yalnız el sınırı. Eğilim (a).
