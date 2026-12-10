# Denetim — Q-27 kartı (`notlar/KUYRUK_okuma2.md` satır 212–218): ön-dolgu görünürlüğü ve `ondolgu.jsonl`

**Hüküm: kart kuyruktaki hâliyle KALIR.** Kart 2026-12-08'deki duruma göre yazılmış. Bugün (md. 126–131'den sonra) birebir sorulamaz. En ağır üç bulgu şunlar:
gölge listenin (51) hiçbir seçenekte okuyucuya gitmediği yazılı değil (B-1); §12-5 bağı yok (B-2); (b) seçeneği md. 98a ile çelişiyor ve bedeli yazılı değil (B-3).
Düzeltilmiş kart Ek 1'de.

Denetçi: bağımsız denetim, Mercek Oturum 25 (gece), 2026-12-11. Kur'an üzerinde ölçüm yapılmadı. Yalnız örnek ayet 2:30 için lemmaların tetik ve gölge listesine üyeliğine bakıldı (ham morph, NFC).
Bu bir araç tablosu bakışıdır, okuyucu verisi değil.

## 0. Otomatik denetimler
- `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0. **GEÇER.**
- `anahtar_denetim.py` (`betikler/` içinden, `PYTHONHASHSEED=0`): tabanla fark yalnız 2. satırda: "taranan 83827" (taban 83696). BOZUK 258 = 258, BOZUK listesi birebir aynı (1–2. satırlar dışında diff 0 satır).
  Artış, taban tarihinden sonra eklenen betik ve JSON dosyalarından geliyor (önceki denetimde 83806 idi; aradaki fark çalışma ağacındaki commit edilmemiş `betikler/okuma2/golge_fark30.py` ve `tablolar/okuma2/golge_fark30.json` ile uyumlu, matematikçinin süren işi).
  Bu kartı engellemez. Tabanın yenilenmesi ayrı bir Seviye 1 iş.
- `boyut_denetim.py`: rc 0, uyarı yok.

## 1. Bulgular

**B-1 (ağır) — `k_tetik` kaynağı ve gölge liste eskimiş / eksik.** Satır 212 başlığı "**Q-26 koşu sonucundan sonra**" diyor. Satır 214 ise "Q-26 sonucu önce gelmeli" ve "Q-26 koşusu Q-29 ortamında yapılmadan `k_tetik` adayı yoktur [DNs B-4]" diyor.
Koşul sağlandı: koşu md. 126–127 ile yapıldı (kayıtlar 2e08fa56, diff 24e6257e), liste md. 130 ile dondu (4da3b4f7, `tablolar/okuma2/k_tetik_listesi.json` 9bc96018…).
Kartta şu iki şey yazılı değil:
(i) `k_tetik` adayı yalnız 26 lemmadan gelir. Doğrulandı: `tetik_listesi` 26/26 `tetikler: true`, `kaynak: "KZ2 A"`.
(ii) Gölge 51 hiçbir seçenekte okuyucuya gitmez. Doğrulandı: `golge_liste` 51 kayıt, 0'ı `tetikler: true`; `golge_notu` "okuma paketlerine girmez" diyor; md. 130 "okuyuculara ve `kacirilan` rolüne gitmez" diyor.
Özellikle (c) "Bütün ön-dolgular açık" gölgeyi de kapsıyormuş gibi okunabiliyor.
Gölgenin `gizli/ondolgu_gizli.jsonl`'a da yazılmaması gerekiyor. Yazılırsa `k_tetik` taban κ'sı tetik olmayan lemmaları da sayar; md. 131 betiği liste dosyasını zaten kendisi okuyor.
Düzeltme: Ek 1, "Bugünkü durum" paragrafı.

**B-2 (ağır) — §12-5 bağı yok.** Şema taslağı satır 428–429 "Bu bağ Q-27 kartına yazılmalı; Q-27 sorulurken kullanıcı bunu görmelidir" diyor. Oturum 27 kapanışında da (Bekleyen 3) aynı not var. Kartta bu bağ yok.
İçeriği şu: md. 97b'ye göre dış araç (belâgat / nahiv kalıpları) yalnız aday üretir, birincil kayıt okuyucu onaylıdır. Rapor üç tabakadır: onaylanan aday, araçsız ekleme, yalnız araç kaynaklı.
(a1)'de `kalip` gizli. (b)'de bütün ön-dolgular gizli. Bu iki seçenekte okuyucu tanım kalıbı adayını görmez, dolayısıyla onaylayamaz.
"Onaylanan aday" tabakası ancak okumadan sonra, okuyucunun el ile yazdığı kayıtlar gizli adaylarla eşlenerek kurulabilir. Bu bir "onay" değil, bağımsız rastlaşmadır.
Böylece md. 97b'nin birincil sayımının anlamı kalıp tarafında değişir; (b)'de uç tarafında da değişir.
Dilbilimcinin md. 97b'deki görüşü de (DLQ30, kuyruk satır 241) "`hasr_edati` / `sart_cevabi` yalnız aday üretir; rapor aday / onaylanan / reddedilen" diyordu. Bu görüş okuyucunun adayı gördüğünü varsayıyor.
Düzeltme: Ek 1, bağ 3 ve tablodaki bedeller.

**B-3 (ağır) — (b), md. 98a ile çelişiyor.** md. 98a'da (Q-10) kullanıcının sözü: "(a) Ayette, kural + onay". Seçenek metni şu: "ayette kural işaret gösterir, okuyucu onaylar".
Şema §3 satır 90–91 de aynısını söylüyor. Uç Kat 1 adaylarının gösterilmesi bu kararda zaten var.
Q-27 (b) bütün ön-dolguları gizler. Bu, uygulamada Q-10'da seçilmeyen (b) seçeneğine ("yalnız ayette, elle, kural adayı olmadan") döner; yani md. 98a'yı yeniden açar (Seviye 3, "iptal / yeniden açma").
(b)'nin öteki bedelleri de kartta yok:
- `kacirilan` yalnız tetiklenmemiş ayette açılır (şema satır 103). md. 131'in "erişilebilir" tanımı tetik konumuna bağlıdır. (b)'de okuyucu tetikli ayetleri görmez, o ayetleri kendisi bulmak zorunda kalır. Bu durumda md. 131 tanımıyla okuyucunun gördüğü ayrışır.
- `tetik_gecerli` her tetik için yazılır. `baglac_islev` kapısı "yalnız iki 🜂 tetik lemması arasındaki و / فَ / ثُمَّ" der (şema satır 62). İkisi de tetik konumunu bilmeyi gerektirir.
Düzeltme: Ek 1, bağ 2 ve 5, (b) satırının bedeli.

**B-4 (orta) — md. 85e atfı ters yönde.** Satır 213 "(açık kural, md. 85e)" diyor. md. 85e'nin seçilen metni şu: "genel kurallar ve kod kitabı görünür; ilk okumanın ayet kayıtları ve **araç çıktıları gizli**".
`ondolgu.jsonl` ayet ayet bir betik çıktısıdır. Kural (örneğin 26 lemmalık liste) açıktır; o kuralın ayetlere uygulanmış çıktısı ise araç çıktısıdır.
Bu yüzden 8. dosyayı açan her seçenek ((a1), (a2), (c)) md. 85e'nin **ikinci daraltmasıdır**. İlki md. 93b idi (ham morph; kullanıcı Q-3 kartıyla açıkça onayladı, KARARLAR satır 1708).
md. 98a uç tarafında bu daraltmayı fiilen içeriyor, ama md. 85e'yi anmıyor. Kartta açıkça yazılıp sorulmalı. "(açık kural, md. 85e)" ifadesi kriptoloğun okuması olarak etiketlenmeli (KR3 §4.6).

**B-5 (orta) — Q-5 çatışması eskimiş; `vakif` katmanı tanımsız.** Satır 214 "Q-5 (b) / (d) ile `vakif` çatışır" diyor. md. 93c'de "(a) Taban olduğu gibi" seçildi; bu çatışma doğmaz (şema satır 190–191 bunu zaten yazıyor).
Kartta iki eksik daha var:
(i) Vakıf işaretleri Q-5 (a) gereği **her seçenekte** `metin.jsonl`'da görünür. (a1)'deki "vakıf `gizli/`de" ifadesi yalnız ayrı bir `vakif` aday satırının gizli olduğu anlamına gelir. Yazıldığı hâliyle yanıltıcı.
(ii) `vakif` adayının bağlanacağı okuyucu alanı şemada yok. §3'te vakıf alanı yok. §4 satır 143 "Ön-dolgulu alanlarda (kalıp, uç Kat 1, `k_tetik`, vakıf)" taban κ ister. Bu durumda (a2) ve (c)'de `vakif` için κ tanımsız.
Düzeltme: Ek 1, bağ 4 ve (a2) satırının bedeli. Kart sorulmadan önce yönetici bu açığı kapatmalı (`vakif` katmanı neyi önerir) ya da kartta açık nokta olarak bırakmalı. Ek 1 ikincisini yapıyor.

**B-6 (orta) — Bedeller ve ertele seçeneği yok.** Seçeneklerin artısı / eksisi yazılı değil. Yalnız (a1)'in gerekçesi var (C-3, yönetici önerisi). Seviye 3 için "şimdi karar verme" yolu yok (emsal `rapor_golge_kart.md` B-7).
Paket dosya sayısı (7 / 8) doğru ve güncel: §5 tablosundaki 7 dosya + `ondolgu.jsonl`; konkordans ayrı ikinci paket (md. 94c), bu karardan etkilenmiyor.

**B-7 (orta) — Eğilim satırı usule aykırı.** Satır 216: "Eğilim: (a1) [KR3 §4.6 …]". Bu eğilim uzmandan geliyor, yöneticinin eğilimi yok (Oturum 27 Dersler; `rapor_q12_kart.md` B-3; `rapor_golge_kart.md` B-1).
Doğru biçim: "Yönetici: yönetici belirleyecek · uzman görüşleri: …". Ayrıca DN5 (a2)'nin alan kümesini yazdı ama eğilim bildirmedi; bu eğilim gibi okunmamalı.

**B-8 (orta) — Usul satırları yok.** Kartta şunlar yazılı değil: Seviye gerekçesi (md. 85e daraltması; (b)'de md. 98a'nın yeniden açılması), seçeneklerin ne zaman önerildiği, kota, açık ön-kayıt sayısı (E-1 ve E-3 dersleri).
Olgular:
- Seçenekler 2026-12-08'de yazıldı (şema e5e5f676 "Q-27 varyantları", 09:53; DN5 / KR5 / DNs). Bu tarih Q-26 koşusundan (2e08fa56, 2026-12-10 23:37) ve diff'ten (24e6257e, 23:38) **önce**. Seçenekler diff içeriğine bağlı değil.
- Diff'ten sonra gelen tek şey, `k_tetik` kümesinin 26 lemma olması ve gölgenin dışlanması (md. 130 (d)).
- Bu raporda eklenen (d) seçeneği ile md. 98a / 97b / 131 bedel satırları da diff'ten sonra yazıldı, ama diff içeriğine dayanmıyor.
- Açık ön-kayıt sayısı bugün 1 (Okuma 2 şeması; md. 129 Aile 3 Aşama 1'i kapattı). Karar bu ön-kaydın §5'ine girer, yeni ön-kayıt açmaz.
- Kart koşu başlatmıyor; gerçek koşu kotasına girmez.

**B-9 (hafif) — Örnek 2:30.** Arapça parçalar korpusun NFC biçimiyle birebir (ham korpus NFC değil; `veri/kuran_veri.json` 2:30 `ar`, NFC).
Meal depodakinden farklı. Kartta "Hani Rabbin meleklere demişti … Dediler: kılacak mısın?" yazıyor; `notlar/okuma_metni.json` 2:30 `meal` ise şöyle: "Hani Rabbin meleklere 'Ben yeryüzünde bir halife kılacağım' demişti. 'Orada bozgunculuk yapacak, kan dökecek birini mi kılacaksın? …' dediler. …".
"(a)'da okuyucuya gösterilmez" ifadesi eksik: anlatı işaretleri (a1), (a2) ve (b)'de gizli, yalnız (c)'de açık.
Örneğin bir yararı daha var: 2:30'da أَرْض (2:30:8:2) 26 tetikten biri, ayette gölge lemması yok. Örnek iki katmanı birlikte gösterebilir.
Not: 2:30, md. 103a ile kural özetinden çıkarılmıştı (pilottaki meleklerin "biz" sözüne yakın). Kart örneği yalnız kullanıcıya gösterilir, okuyucu paketine girmez; kartta bu söylenmeli.

**B-10 (hafif) — Katman envanteri eksik.** Şema §3 satır 70–71 şöyle diyor: "Çok sözcüklü `ifade`: betik izafet ve sıfat tamlaması adayı çıkarır, okuyucu onaylar". Bu da bir ön-dolgu, ama Q-27'nin hiçbir seçeneğinde (`uc_k1`, `k_tetik`, `kalip`, `vakif`, anlatı) yer almıyor.
Kartta bilgi satırı olarak yazılmalı. Hangi katmana gireceği şema işidir; seçilen seçeneğe göre yönetici önerir, kullanıcıya ayrıca sorulmaz, ama dondurmadan önce kapanmalı.

## 2. Kart dışında eskiyen satırlar (dokunulmadı; yöneticiye)
- `KUYRUK_okuma2.md` satır 10 (UYARI) ve satır 27 ("koşula bağlı … zincir"): koşul sağlandı. Satır 27'deki "Q-27 (a1) / (a2) / (c) seçilirse Q-3'ün paketine 8. dosya eklenir" cümlesi doğru.
- `ONKAYIT_okuma2_sema_taslak.md` (matematikçi düzenliyor; dokunulmadı): satır 3–4, 145, 162, 174, 181, 233, 397'deki "Q-27 bekliyor (Q-26 koşusu sonrası)" eskidi. Doğrusu "Q-27 bekliyor (koşul sağlandı, md. 130)".
  Satır 174'teki "(yalnız Q-27 (a) / (c)" → "(a1) / (a2) / (c)". Satır 191–192 "`k_tetik` adayı Q-12'de donan listeden gelir" → "… 26 lemma, `tetikler: true` (md. 130); gölge 51 hiçbir dosyada yok".
  Bunlar karar sonrası tek düzeltmede, diff ile yapılmalı.
- Seçim ne olursa olsun `okuma2_girdi.py` denetimine şu satır eklenmeli: "her `k_tetik` adayının morph `LEM`'i (NFC) 26 tetik lemmasından biri; gölge 51'den hiçbirine aday yok (ne pakette ne `gizli/`de)". Sentetik bir sınama girdisi de eklenmeli: gölge lemmalı tetiksiz ayet aday üretmez.
  Ayrıca `kodkitabi.md`'de 🜂 tetik listesi yer alıyorsa tam 26 lemma olmalı. Kod kitabının listeyi içerip içermediği şemada yazılı değil; (b)'de okuyucunun tetikleri bulabilmesi buna bağlı.

## 3. GEÇER için gerekenler
B-1 … B-9 düzeltilmeli; B-10 bilgi satırı olarak eklenmeli. Ek 1 bunları karşılıyor.
Yönetici kartı Ek 1'den farklı yazarsa, kısa bir fark (diff) teyidi yeter.

---

## Ek 1 — Düzeltilmiş kullanıcı kartı (birebir sorulabilir)

**Q-27 — Ön-dolgu görünürlüğü ve `ondolgu.jsonl` · Seviye 3 (körlük usulü; md. 85e daraltması) · tek kart · koşul sağlandı (Q-26 koşusu md. 126–127; Q-12 listesi md. 130 ile dondu, 4da3b4f7)**

**Ne karar veriliyor.** Okumadan önce bir betik ayetlerde "aday" işaretler çıkarır; bunlara ön-dolgu denir. Beş türü var:
- uç Kat 1 karşıtlık işaretleri (`uc_k1`),
- 🜂 tetik kelimeleri (`k_tetik`),
- tanım kalıpları (`kalip`: hasr, şart gibi nahiv kalıpları),
- vakıf adayları (`vakif`),
- anlatı işaretleri (1P "biz", قَالَ ile alıntı derinliği, adlı aktör, md. 72 hitap).

Soru şu: bunlardan hangileri kör okuyucuya paketin 8. dosyası `ondolgu.jsonl` ile aday olarak gösterilecek, hangileri `gizli/ondolgu_gizli.jsonl`'da saklanıp okumadan sonra okuyucunun kaydıyla karşılaştırılacak?
Paket bugün 7 dosya (md. 96a): metin, morph, kod kitabı, kural özeti, şablon, talimat, manifest. 8. dosya bu karara bağlı. Konkordans ayrı ikinci pakettir (md. 94c), bu karardan etkilenmez.

**Bugünkü durum (md. 130, 131).**
- `k_tetik` adayı yalnız donmuş listenin 26 tetik lemmasından gelir (`tablolar/okuma2/k_tetik_listesi.json` 9bc96018…, `tetikler: true`, KZ2 A).
- Gölge liste (kör ajanın 51 lemması, `tetikler: false`) **hiçbir seçenekte, (c) dahil,** okuyucuya gitmez. `ondolgu.jsonl`'a, `gizli/ondolgu_gizli.jsonl`'a, kod kitabına ve kural özetine girmez. Yalnız pilottan sonra md. 131 karşılaştırmasında kullanılır.

**Önceki kararlarla bağlar.**
1. **md. 85e** "(a) Kurallar açık, kayıtlar gizli": bu kararda araç çıktıları gizliydi. `ondolgu.jsonl` ayet ayet bir betik çıktısıdır. Bu yüzden 8. dosyayı açan her seçenek ((a1), (a2), (c)) md. 85e'nin ikinci daraltmasıdır; ilki md. 93b'deki ham morph idi. Bu kartla açıkça sorulur.
   Kriptolog bunu "açık kural, md. 85e" diye okuyor (KR3 §4.6): kural açık olduğu için çıktısı da açık sayılabilir.
2. **md. 98a** (Q-10, "(a) Ayette, kural + onay"): "ayette kural işaret gösterir, okuyucu onaylar". Uç Kat 1 işaretlerinin gösterilmesi bu kararda zaten var. (b) bunları da gizler; (b) seçilirse md. 98a yeniden açılmış olur.
3. **md. 97b** (Q-30, "Düzeltilmiş (b)") ve şema §12-5: dış araç (belâgat / nahiv kalıpları) yalnız aday üretir, birincil kayıt okuyucu onaylıdır. Rapor üç tabakadır: onaylanan aday, araçsız ekleme, yalnız araç kaynaklı.
   Kalıp adayları gizli olursa ((a1) ve (b)) okuyucu bu adayları görmez. "Onaylanan aday" tabakası ancak okumadan sonra, okuyucunun kendi yazdığı kayıtlar gizli adaylarla eşlenerek kurulur. Bu bir onay değil, bağımsız rastlaşmadır.
   (b)'de aynı durum uç işaretleri için de geçerlidir.
4. **Q-5** (md. 93c, "(a) Taban olduğu gibi"): vakıf işaretleri her seçenekte metinde görünür; çatışma doğmaz. `vakif` katmanı yalnız ayrı bir aday satırıdır. Bu adayı onaylayacak okuyucu alanı şemada henüz yazılı değil (açık nokta).
5. **md. 131** (gölge karşılaştırması): "erişilebilir" geçiş, 26 tetikten hiçbirini taşımayan ayettedir. `kacirilan` yalnız tetiksiz ayette açılır. Okuyucu tetikli ayetleri `k_tetik` adaylarından görür. `tetik_gecerli` ve `baglac_islev` kapısı (iki 🜂 tetik arasındaki bağlaç) da tetik konumuna bağlıdır.

Her seçenekte aynı kalanlar (yönetici önerisi, şema §5): okuyucu `ondolgu.jsonl`'a yazmaz. Yanıt kayıt dosyasında `aday_yanit[]` alanına yazılır ({`aday_id`, `karar` ∈ {onay, ret, belirsiz}}). Değiştirilen adayın yerine yazılan kayıt `yerine_aday_id` taşır. Ön-dolgulu alanlarda "kural ↔ okuyucu" taban κ'sı ve onay / el-ek ayrımı raporlanır (DN3 C-3).

| | Seçenek | Paket | Bedel |
|---|---|---|---|
| **(a1)** | Anlatı ön-dolguları gösterilmez; uç Kat 1 işaretleri ve 🜂 tetikleri gösterilir. `katman` {`uc_k1`, `k_tetik`}; kalıp, vakıf adayı ve anlatı `gizli/`de [KR3 §4.6; KR2 A; KR5; DN3 C-3] | 8 dosya | md. 85e daraltılır. md. 98a ile uyumlu. Kalıp tarafında md. 97b'nin "onaylanan aday"ı yalnız okumadan sonraki eşlemeyle kurulur (bağ 3). İki okuyucu aynı uç / tetik adaylarını gördüğü için uyum şişebilir; bu taban κ ile ölçülür |
| **(a2)** | (a1) + `kalip` ve `vakif` de gösterilir [DN5; (a1) / (a2) bölmesi DNs (2)] | 8 dosya | md. 85e daha geniş daraltılır. md. 97b ile tam uyumlu (okuyucu kalıp adayını onaylar). Tanım (`islev`) alanında da ortak aday uyumu şişirebilir. `vakif` adayının hangi alana bağlanacağı tanımsız: ya tanımlanır ya `vakif` kümeden çıkar |
| **(b)** | Bütün ön-dolgular gizli. Okuyucunun her kaydı `el_ek`, `aday_yanit` boş; κ iki bağımsız kodlayıcı arasında, onay / el-ek ayrımı yok [KR5; DN5] | 7 dosya | md. 85e olduğu gibi kalır; ortak girdi şişmesi en düşük. Ama md. 98a yeniden açılır; md. 97b'nin onay tabakası uçta da kalıpta da kurulamaz. Okuyucu `kacirilan`, `tetik_gecerli` ve `baglac_islev` için tetikleri kendisi bulmak zorunda kalır; md. 131'in "erişilebilir" tanımı okuyucunun gördüğünden ayrışır |
| **(c)** | Bütün ön-dolgular açık (anlatı, kalıp, vakıf dahil; gölge hariç); `gizli/ondolgu_gizli.jsonl` boş, SHA'sı yine yazılır [KR5; DN5] | 8 dosya | md. 85e en geniş biçimde daraltılır. Anlatı ön-dolgusu okuyucudan istenen yargının (kim konuşuyor, alıntı derinliği) kendisini önceden verir; anlatı alanlarında uyum ve Okuma 1 karşılaştırması anlamını yitirir (gerekçe C-3, yönetici önerisi; KR2 A "gösterilmez") |
| **(d)** | Şimdi karar verme / ertele (denetçi önerisi) | — | 8. dosya, `ondolgu.jsonl` şeması ve `okuma2_girdi.py` açık kalır; şema dondurma ve pilot bekler |

**Örnek (2:30; Arapça korpustan, NFC; meal Okuma 1 mealinden, `notlar/okuma_metni.json`; örnek yalnız bu kart içindir, okuyucu paketine girmez).**
وَإِذْ قَالَ رَبُّكَ لِلْمَلَٰٓئِكَةِ إِنِّى جَاعِلٌۭ فِى ٱلْأَرْضِ خَلِيفَةًۭ ۖ قَالُوٓا۟ أَتَجْعَلُ فِيهَا مَن يُفْسِدُ فِيهَا وَيَسْفِكُ ٱلدِّمَآءَ وَنَحْنُ نُسَبِّحُ بِحَمْدِكَ وَنُقَدِّسُ لَكَ ۖ قَالَ إِنِّىٓ أَعْلَمُ مَا لَا تَعْلَمُونَ
"Hani Rabbin meleklere 'Ben yeryüzünde bir halife kılacağım' demişti. 'Orada bozgunculuk yapacak, kan dökecek birini mi kılacaksın? Oysa biz seni övgünle tesbih ediyor, seni takdis ediyoruz' dediler. 'Ben sizin bilmediğinizi bilirim' dedi."
- Üç söz de قَالَ / قَالُوٓا۟ ile açılıyor; meleklerin sözünde 1P "biz" var (وَنَحْنُ). Bunlar anlatı işaretidir: (a1), (a2) ve (b)'de okuyucuya gösterilmez, (c)'de gösterilir.
- ٱلْأَرْضِ (أَرْض) 26 tetikten biridir: (a1), (a2) ve (c)'de `k_tetik` adayı olarak görünür, (b)'de görünmez. Ayette gölge listeden lemma yoktur.
- ۖ vakıf işaretleri Q-5 (a) gereği her seçenekte metinde durur.

**Bilgi.** Kavram katmanındaki çok sözcüklü `ifade` adayı (izafet / sıfat tamlaması; şema §3) bu beş türden hiçbirine yazılmamış. Seçiminize göre hangi tarafa gireceğini yönetici şema dondurulmadan önce yazar.

**Ne zaman önerildi (beyan).** (a1), (a2), (b) ve (c) seçenekleri 2026-12-08'de, ekip masası tur 3–5'te yazıldı. Bu tarih Q-26 koşusundan ve diff'inden (2026-12-10) önce; seçenekler diff içeriğine bağlı değil.
Diff'ten sonra değişen tek şey şu: `k_tetik` kümesi 26 lemma oldu ve gölge 51 dışarıda kaldı (md. 130).
(d) seçeneği ile md. 98a / 97b / 131 bedel satırları bu kart düzeltilirken diff'ten sonra yazıldı, ama diff içeriğine dayanmıyor.

**Kota ve kayıt.** Tek Seviye 3 kart (tur başına en çok 3 kart). Bu kart koşu başlatmaz, ajan çağrısı yok; gerçek koşu kotasına girmez.
Açık ön-kayıt sayısı bugün 1 (Okuma 2 şeması; Aile 3 Aşama 1 md. 129 ile kapandı). Karar bu ön-kaydın §5'ine girer, yeni ön-kayıt açılmaz.

**Eğilim.** Yönetici: yönetici belirleyecek · uzman görüşleri: kriptolog (a1) — "anlatı ön-dolguları gösterilmez; uç Kat 1 işaretleri ve 🜂 tetikleri gösterilir" [KR3 §4.6; KR2 A]. Denetçi (DN5) (a2)'nin alan kümesini yazdı, eğilim bildirmedi. Öteki uzmanların yazılı görüşü yok.

**Seçildikten sonra (uygulama; karar değil).** Şema §4 / §5'teki "Q-27 bekliyor" satırları seçilen seçeneğe göre tek düzeltmede yazılır ve diff ile doğrulanır. `okuma2_girdi.py` şunu denetler: her `k_tetik` adayı 26 lemmadan birine ait; gölge 51'e ait hiçbir aday yok, ne pakette ne `gizli/`de.

**Sade:** Betik, okumadan önce bazı kelimelerin yanına "burada karşıtlık olabilir", "burada gök / yer kelimesi var", "burada biri konuşuyor" gibi işaretler koyabiliyor. Soru, bu işaretlerden hangilerini okuyucuya göstereceğimiz.
Gösterirsek iki okuyucu aynı işareti onaylar ve uyum yapay olarak yükselebilir; bunu ayrıca ölçeriz. Hiç göstermezsek (b), daha önce verdiğiniz "kural işaret gösterir, okuyucu onaylar" kararı (md. 98a) bozulur.
"Kim konuşuyor" işareti ise cevabın kendisi olduğu için yalnız (c)'de gösterilir. Kör ajanın bulduğu 51 yedek kelime hiçbir seçenekte gösterilmez.
(a1) karşıtlık ve gök / yer işaretleri görünsün · (a2) bunlara ek olarak dilbilgisi kalıpları ve vakıf adayları da görünsün · (b) hiçbiri görünmesin · (c) hepsi görünsün · (d) şimdi karar verme.
