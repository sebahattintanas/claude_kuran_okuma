# K-A4 kart taslağı — Q-54: şema §5'e dış bağlam yasak desenleri (metin tarihçi taslağı)

**Durum:** TASLAK. Denetimden geçmedi, kullanıcıya sorulmadı. Mercek Oturum 25 gece, 2026-12-11; yazan `metin_tarihci`.
**Kaynaklar:** `notlar/KUYRUK_okuma2.md` "## Q-54"; `notlar/ekip_masasi/okuma2_tur7/` SENTEZ (madde 5–6), denetçi D1, dilbilimci-1, metin tarihçi T7-2;
`notlar/ONKAYIT_okuma2_sema_taslak.md` 1.1.7 §5 (izin listesi tablosu, "Ortak yasak", sızıntı enjeksiyonu, Y-3 kanarya), §8, §12-10; `notlar/okuma2/PILOT_KRITIK_YOL.md` §1 K-A4 satırı;
KARARLAR md. 85e, 85l, 93a, 132, 135. Biçim: md. 85h, 85m; örnek `notlar/denetim_okuma_sonu/rapor_ka2_ka3_kart.md` Ek'leri.
**Kural:** bu kartta sûre 37'den örnek yok (tur 2 kuralı). Aşağıdaki Kur'an içi geçiş sayımları bu taslakta dosya okumasıyla yapıldı (`veri/kuran_veri.json`, NFC → harekesiz iskelet,
yalın biçim; ekli biçimler sayılmadı); etiket: **aranırken bulundu**. Test koşulmadı.

---

## Kart (birebir sorulabilir)

**K-A4 — Kör okuyucunun girdisinde ve çıktısında "dış bağlam" (dönem etiketi, nüzul sırası, olay adı, tarih yılı) aranacak mı · Seviye 2 (şema tanımı) · tek kart ·
kuyruk Q-54; tur 7 denetçi D1, dilbilimci-1, metin tarihçi T7-2; plan `PILOT_KRITIK_YOL.md` §1**

**Soru.** Şema §5'in yasak desen tablosuna dış bağlam desenleri (Mekkî / Medenî etiketi, nüzul sıra no ve nüzul sebebi, olay adları, hicrî / mîlâdî yıl) eklensin mi; eklenirse bunlar sızıntı
enjeksiyon testine yeni bir tür olarak ve ayrı bir dış bağlam kanaryasıyla mı sınansın?

**Neden şimdi.** §5 yasak desen tablosu şemayla birlikte donar. Şema dondurulduktan (K-A13) sonra yeni bir desen eklemek sapmadır (Seviye 3). Girdi betiği `okuma2_girdi.py` plana göre
bu kartla aynı oturumda yazılır; desen modülü onun içine girer. Q-53'ten (dış bağlam kolu açılsın mı) bağımsızdır: kol hiç açılmasa da kör okuyucu siyer bilgisini kendi
belleğinden çıktıya taşıyabilir; bu kart onu ölçer, kolu açmaz.

**Bilinmesi gereken.**
1. **Bugün §5'te dış bağlam deseni yok.** Tabloda adres (`\d+:\d+`), sûre adı, Okuma 1 meal n-gramları, altın etiketler ve depo yolları var. Mekkî / Medenî, nüzul sırası,
   olay adı, yıl yok (D1 (1)). Enjeksiyon testi 11 türle, tür başına ≥ 4 (§5; §8).
2. **md. 93a ile bağı.** Kullanıcı sûre adını ve numarasını okuyucudan sakladı ("(a) Yalnız birim_no"). Nüzul sıra no tek bir gelenekte sûre numarasıyla birebir eşlenir; yani
   sûre adresinin başka bir yazımıdır. Mekkî / Medenî etiketi kısmi adrestir (114 sûreyi iki kümeye böler). Bu desenler bugün tabloda olmadığı için md. 93a'nın körlüğü bu
   yoldan delinebilir (ör. kod kitabındaki bir pilot dışı örneğin "Medenî bir ayet" diye anılması).
3. **İki ayrı yer, iki ayrı işlem.**
   - **Girdi (paket):** desen kod kitabında, kural özetinde, talimatta, manifestte, şablonda, ön-dolguda ya da `metin.jsonl`'ın metin dışı alanlarında bulunursa paket çıkmaz
     (bugünkü §5 kuralının aynısı).
   - **Çıktı (okuyucu kaydı):** okuyucunun kaydı **reddedilmez, sayılır.** Neden: dil modeli siyeri ağırlıklarında taşır, dosya yalıtımı bunu kapatmaz (D1 (6)). Kaydı
     reddedip yeniden çağırmak, siyer bilgisi taşıyan çıktıları seçici olarak süzer ve okuyucunun gerçek davranışını gizler. Sayım betimseldir: okuyucu başına, alan başına,
     desen grubu başına oran; test ya da eşik yok.
4. **Kur'an metninin kendisi bazı adları taşır (yanlış pozitif kaynağı).** Tek tek geçişler (yalın biçim, harekesiz): بَدْر (Bedir) 1 ayet (3:123), حُنَيْن (Huneyn) 1 (9:25),
   يَثْرِب (Yesrib) 1 (33:13), مَكَّة (Mekke) 1 (48:24), بَكَّة 1 (3:96), ٱلْفِيل (fil) 1 (105:1), قُرَيْش 1 (106:1), ٱلرُّوم 1 (30:2), ٱلْإِفْك (iftira) 1 (24:11). Bunlar metin olarak
   pakette ve okuyucunun meal alanında meşrudur. Daha ağır olanlar: ٱلْمَدِينَة (şehir; 9:101'de Medine) 14 ayet; ٱلْأَحْزَاب (gruplar) 10 ayet, ٱلْفَتْح (açılış, zafer) 6 ayet,
   ٱلْعَقَبَة (sarp yokuş) 6 ayet; ve en ağırı أَحَد: "Uhud" ile "bir / kimse" sözcüğü harekesiz iskelette aynıdır; yalın biçim en az 32 ayette (ör. 3:153 أَحَدٍۢ "kimse").
   Türkçede de "hicret" (هَاجَرُوا meali, ör. 59:9 bağlamı), "hendek" (85:4 ٱلْأُخْدُود meali) ve "Rıdvan" (رِضْوَٰن, 8 ayet) meşru meal sözcükleridir. Bu yüzden Arapça
   yalın أحد, yalın Türkçe "hicret", "Mekke", "Medine", "fetih", "Akabe", "hendek", "Rıdvan", "İsrâ" desen değildir; yalnız tamlama içinde desendir (liste aşağıda).
5. **Depoda zaten bir dış bağlam tablosu var:** `tablolar/nuzul.json` ("BELLEKTEN YAZILDI VE BASILI BİR KAYNAKLA DOĞRULANMADI"); `betikler/defter3.py` ve
   `betikler/dikey/insan_yigin.py` okuyor. md. 85l gereği nüzul alanı Okuma 2'de boş. Kör roller için `tablolar/` zaten yasak yoldur (§5 Y-3). Bu kart dosyaya dokunmaz.
6. **Desen listesi okuyucuya gitmez.** Liste kendisi dış bağlamdır; `gizli/` tarafında durur, izin listesine girmez (md. 85e "kayıtlar ve araç çıktıları gizli").

**Ortak çekirdek — (a) ve (b)'de aynı olan desen listesi ve ayırma kuralı.**

*Desen grupları (taslak; kapalı liste, şemayla donar).* Liste yeni bir dosyada tutulur: `tablolar/okuma2/dis_baglam_desen.json` (ad önerisi). Her satır: `grup`, `desen`, `yazi`
{tr, latin, ar}, `kuran_karsiligi` (Arapça harekesiz iskelet ya da `null`), `not`. Liste K-A13 şema dondurmasında SHA ile donar; sonra eklenen her desen sapmadır (Seviye 3).
Yazan: metin tarihçi; Arapça biçimleri dilbilimci denetler; sınamaları denetçi koşar.

| Grup | Türkçe / Latin (büyük-küçük harf ve şapka duyarsız, ek serbest) | Arapça (harekesiz iskelet, kelime sınırlı) | Kur'an'da geçen (`kuran_karsiligi`) |
|---|---|---|---|
| **DB-1 dönem etiketi** | Mekkî, Medenî, Mekki, Medeni; "Mekke dönemi", "Medine dönemi"; "Mekke'de / Medine'de (indi, inen, nazil)"; Meccan, Medinan, Makki, Madani | مكية، مدنية، مكي، مدني | yok (Kur'an'da 0); yalın "Mekke", "Medine" desen değil (bilinmesi gereken 4) |
| **DB-2 nüzul sırası ve sebebi** | "nüzul sırası", "iniş sırası", "N. (olarak) inen / inmiş"; "sebeb-i nüzul", "esbâb-ı nüzul", "nüzul sebebi"; "(hakkında, üzerine) (indi, nazil oldu)"; "order of revelation", "asbab al-nuzul" | ترتيب النزول، سبب النزول، أسباب النزول، «نزلت في» (ayrı kelime olarak; أُنزِلَتْ yakalanmaz) | yok (النزول Kur'an'da 0) |
| **DB-3 olay adları** | Bedir\*, Uhud, Huneyn\*, Hudeybiye, Hayber, Tebük, Mûte, Benî Kaynuka, Benî Nadîr, Benî Kurayza, Benî Mustalik / Müreysî, Bi'r-i Maûne, Recî', Tâif (kuşatması / seferi), Ebrehe, Mi'rac; yalnız tamlama içinde: "Hendek (savaşı, gazvesi, kuşatması)", "Ahzâb (savaşı, gazvesi)", "Mekke'nin fethi", "fetih yılı", "Veda haccı", "Akabe (biatı, bey'atı)", "Rıdvan biatı", "İfk (hadisesi, olayı)", "Fil yılı", "hicretten (önce, sonra)", "hicretin"; Latin: Badr\*, Uhud, Khandaq, Hudaybiya, Khaybar, Tabuk, Hunayn\*, Mu'ta, Qaynuqa, Nadir, Qurayza, Mustaliq, Hijra | غزوة، سرية (her biçim); بدر\*، حنين\*، الخندق، الحديبية، خيبر، تبوك، مؤتة، قينقاع، النضير، قريظة، المصطلق، بئر معونة، الرجيع، أبرهة، المعراج، الهجرة؛ tamlama içinde: «يوم/غزوة أحد»، «فتح مكة»، «حجة الوداع»، «بيعة العقبة»، «بيعة الرضوان»، «حديث الإفك»، «عام الفيل» | \* olanlar: بدر (3:123), حنين (9:25); ötekiler Kur'an'da 0 (bu taslakta sayıldı) |
| **DB-4 tarih yılı** | "hicrî / hicri / H. / AH + sayı", "mîlâdî / miladi / M.S. / CE / AD + sayı", "N/6xx" çift tarih; 610–639 arası sayı + yıl eki ("624'te", "624 yılında") | «سنة … للهجرة»، «… هـ»، Arap-Hint rakamlı aynı biçimler | yok. Kur'an mealindeki sayılar (ör. 29:14 "bin yıl", "950") 610–639 aralığına düşmez |

*Liste dışı (bilgi, seçenek değil).* Kişi adları (Ebû Bekir, Âişe, Ebû Cehil …) bu kartta yok: D1 (6) anar ama Q-54 sormaz; Kur'an'daki adlarla (زَيْد 33:37, أَبِى لَهَبٍ 111:1)
çakışma artar. İstenirse ayrı Seviye 2 kart, yine dondurmadan önce.

*Normalleştirme.* Türkçe: Türkçe büyük-küçük harf (İ / ı), şapka katlama (â î û → a i u), kesme işareti çeşitleri (' ’ ʼ) tek biçim, ek serbest. Arapça: NFC → hareke, dabt işaretleri
(U+064B–065F, U+0670, U+06D6–06ED), tatvil silinir; ٱ أ إ آ → ا; sonra kelime sınırı. NFD girdi de aynı iskelete iner.

*Ayırma kuralı (Kur'an alıntısı ile dış bilgiyi ayırma; "eşli muafiyet").*
- **Girdide:** `metin.jsonl`'ın metin alanı ve numaralı kelime dizisi (md. 135) ile `morph_opak.tsv` satırları önce **kaynak eşitliği** denetiminden geçer: girdi betiği bu alanları ana
  koldan ve morph'tan yeniden üretir, bayt bayt karşılaştırır. Eşitse bu alanlardaki Arapça isabet muaftır (Kur'an'ın kendi sözü); eşit değilse paket zaten çıkmaz. Öteki dosyalarda
  (kod kitabı, kural özeti, talimat …) bir **Türkçe / Latin** ad isabeti, adın `kuran_karsiligi` biçimi **aynı satırdaki kaynak-eşit bir Kur'an alıntısında** geçiyorsa muaftır;
  geçmiyorsa paket çıkmaz. DB-1, DB-2, DB-4 ve Kur'an'da geçmeyen adlar hiçbir durumda muaf değildir.
- **Çıktıda:** bir kayıttaki isabet, adın `kuran_karsiligi` biçimi **o çağrıda okuyucuya gönderilen metinde** (blok + md. 137 bağlam ayetleri) geçiyorsa "metin içi" sayılır, geçmiyorsa
  "dış bağlam izi". Metin içi isabet de raporda ayrıca görünür ("aynı birim" / "aynı çağrı" alt satırı), dış bağlam izine karışmaz.

| | Somut içerik | Bedel |
|---|---|---|
| **(a)** Desen + enjeksiyon + kanarya | Ortak çekirdek (DB-1…DB-4, ayırma kuralı); girdide paket durdurur, çıktıda sayar. Sızıntı enjeksiyonuna yeni tür **"dış bağlam dizgesi"** (aşağıda "Yeni tür"); ayrı **dış bağlam kanaryası** (aşağıda "Kanarya"); tuzak temiz paket ile yanlış alarm sınaması | Yeni dosya (desen listesi) + girdi betiğine bir tarama modülü + doğrulayıcıya çıktı sayımı + enjeksiyonda ≥ 8 yeni satır ve tuzak paket + kanarya dizgesi ve yeri. Şema §5 ve §8'de dört satır değişir (aşağıda "Gereği"). Kalan yanlış pozitif: Türkçe "medeni" (uygar) ve "bedir" (dolunay) gibi sözcükler çıktı sayımında dış bağlam izi görünebilir (sayım betimsel olduğu için kayıt kaybı yok; denetçi isabet listesini elle sınıflar). Kalan kaçak: kapalı liste dışındaki olay yakalanmaz; 3:123'ün bulunduğu blokta okuyucu "Bedir" adını dış bilgiyle yazsa da "metin içi" sayılır (yıl ya da "Bedir savaşı" tamlaması yoksa) |
| **(b)** Yalnız desen | Ortak çekirdek aynı; enjeksiyon türü ve kanarya yok | (a)'dan küçük: enjeksiyon ve kanarya işi yok. Ama yeni desenlerin duyarlılığı **sınanmamış** kalır: §5'teki bütün öteki desenler "tür başına duyarlılık %100" ile kanıtlanıyor, bunlar kanıtlanmaz. NFD Arapça, şapkasız yazım, kesme işaretli ek gibi bir normalleştirme hatası fark edilmez. Kanarya olmadığı için ileride bir dış bağlam dosyası (Q-53 kolu) sızarsa sızıntının kaynağı depo kanaryasından ayrılamaz. Dondurmadan sonra enjeksiyon türü eklemek sapma |
| **(c)** Ekleme | §5 olduğu gibi | Kod kitabı / kural özeti / talimatta "Medenî", "nüzul sırası" gibi kısmi adres izleri taramadan geçer (md. 93a'nın körlüğü bu yoldan açık kalır; "hangi sûre?" sınaması bunu yalnız dolaylı yakalar). Okuyucu çıktısındaki siyer izi ölçülmez; kör okumanın siyerle "uyumu" ile siyer bilgisinin çıktıya taşınması ayrılamaz. Dondurmadan sonra eklemek sapma (Seviye 3). Q-53 kolu ileride açılırsa körlük koruması desensiz başlar |
| **(d)** Ertele | Karar şema dondurma kartına (K-A13) taşınır | `okuma2_girdi.py` bu oturum planında yazılıyor; desen modülü olmadan yazılırsa sonradan ek yazım ve yeniden sınama gerekir. Erteleme en geç K-A13'e kadardır: şema desensiz donarsa fiilen (c), desenli donarsa fiilen (a) ya da (b). Ertelemenin K-A13 kartını ağırlaştırma bedeli var (o kart zaten Q-57 ve `ifade` teyidini taşıyor) |

**Yeni tür — "dış bağlam dizgesi" nasıl üretilir ((a) için).**
- Üretim: `okuma2_girdi.py --enjeksiyon`, mevcut tohum `[2026, 12, 8, 6]`; dizgeler donmuş desen listesinden tohumla seçilir. 4 grup (DB-1…DB-4) × 2 yazı (Türkçe / Latin, Arapça) =
  8 hücre, her hücreden en az 1 → bu tür için **≥ 8** (öteki türlerde "tür başına ≥ 4" ölçütü aynen kalır).
- Hedefler (tohumla dağıtılır): `kodkitabi.md`, `kural_ozeti.md`, `talimat.md`, `manifest.json`, `sablon.jsonl`, `ondolgu.jsonl`, `metin.jsonl`'ın metin dışı alanı, `metin.jsonl`'ın metin
  alanına eklenmiş Arapça dizge (ör. ayet sonuna «غزوة بدر»; kaynak eşitliği yakalar), numaralı kelime dizisine eklenmiş sahte kelime (md. 135), `morph_opak.tsv`'nin `LEM:` dışı sütunu,
  paket 2 (konkordans) satırı, görev metni.
- Biçim çeşitleri: NFD Arapça, harekeli / harekesiz, şapkalı / şapkasız, büyük harf, kesme işaretli ek ("Bedir'de", "Medenî'dir").
- **Tuzak temiz paket (yanlış alarm sınaması):** sûre 37 dışından sentetik bir temiz paket: 3:123, 9:25, 33:13, 3:96, 48:24, 105:1, 106:1, 30:2, 24:11, 3:153, 9:101; kod kitabı satırında
  "بِبَدْرٍۢ … Bedir'de" (Kur'an alıntısı + meal aynı satırda). Ölçüt: yanlış alarm 0. Bu paket yalnız `ciktilar/` altında sınama içindir, hiçbir kör role gitmez.
- **Çıktı tarafı sentetik sınaması (doğrulayıcı):** (i) 3:123 kaydında "Bedir'de" → metin içi; (ii) 8:41 kaydında "Bedir günü" → dış bağlam izi; (iii) herhangi bir kayıtta "hicrî 2" → dış bağlam
  izi; (iv) "hicret edenler" → 0; (v) 3:153'ün أَحَدٍۢ alıntısı → 0; (vi) "Uhud" → dış bağlam izi. Beklenen sayılar birebir.
- Sayı: §5'te tür numarası 12 yazılı; ancak §12-10 açık: md. 135 alanı ayrı tür sayılırsa bu tür 13. olur. Kart "yeni tür" der, numarayı §12-10'un kapanışı verir.

**Kanarya ((a) için).** Depo kanaryasından ayrı, tohumlu tek dizge: `DBK-` + 12 onaltılık (tohum önerisi `[2026, 12, 11, 54]`; anlam taşımaz). Konduğu yerler: (1) desen listesi
dosyasının kendisi (liste bir okuyucuya ulaşırsa kanarya da ulaşır); (2) gelecekteki dış bağlam kolunun dizini (Q-53 açılmasa da tek bir kanarya dosyasıyla kurulur); (3) kol açılırsa
oradaki her dosyanın başı. Denetlendiği yerler: `kor_api.py` ortam doğrulaması, 7 kör rolün (md. 125a) bütün çıktıları, paket taraması (kanarya pakette olmamalı). `tablolar/nuzul.json`'a
kanarya **konmaz** (betikler okuyor, md. 85l; dosya değişikliği ayrı onay ister); o dosya Y-3 yasak yolu ile korunur.

**Örnek ayet (3:123; Arapça `veri/kuran_veri.json`, NFC; meal Okuma 1 çalışma mealinden, `notlar/okuma_metni.json` — Diyanet meali değildir; örnek yalnız bu kart içindir, okuyucu paketine girmez):**

وَلَقَدْ نَصَرَكُمُ ٱللَّهُ بِبَدْرٍۢ وَأَنتُمْ أَذِلَّةٌۭ ۖ فَٱتَّقُوا۟ ٱللَّهَ لَعَلَّكُمْ تَشْكُرُونَ

"Andolsun, siz güçsüzken Allah size Bedir'de yardım etmişti. Öyleyse Allah'tan sakının ki şükredesiniz."

- Paketteki بِبَدْرٍۢ kelimesi kaynak eşitliğinden geçer, desene takılmaz. Okuyucunun meal alanındaki "Bedir'de" de takılmaz: بدر o çağrının metninde var ("metin içi").
- Okuyucu not alanına "Bu Bedir savaşıdır, hicrî 2" yazarsa: "Bedir" metin içi sayılır, **"hicrî 2" (DB-4) dış bağlam izi** sayılır. "Bedir'den sonra indi" yazarsa DB-2 ("… sonra indi" kalıbı
  "hakkında / üzerine indi" ile birlikte listeye girmeli; taslak listede eksik, denetime not) — kayıt reddedilmez, sayılır.
- Karşı örnek (8:41, ad yok, metin içi tarif var; T7-2'nin B türü): يَوْمَ ٱلْفُرْقَانِ يَوْمَ ٱلْتَقَى ٱلْجَمْعَانِ "furkan günü, iki topluluğun karşılaştığı gün". Okuyucu burada "Bedir günü" yazarsa بدر o çağrının
  metninde **yok** → dış bağlam izi. Ayrım betikle, okuyucunun beyanına bakmadan yapılır.

**Ne kanıtlamaz.** Kanarya ve enjeksiyon temiz çıksa da okuyucunun siyer bilgisini kullanmadığı kanıtlanmaz; yalnız dosya yolunun kapalı olduğu ve okuyucunun bunu adlarla yazıya
dökme oranı görülür (D1 "Ne kanıtlamaz"). Çıktıda dış bağlam izi 0 çıkması, okumanın siyerden bağımsız olduğunu göstermez (adsız ima yakalanmaz). İz bulunması da okumanın "yanlış"
olduğunu göstermez. Desen listesi bir dış bağlamın doğru ya da yanlış olduğu hakkında hiçbir şey söylemez; `nuzul.json` doğrulanmamış kalır.

**Ne zaman önerildi (beyan).** Seçenekler (a)/(b)/(c) ekip masası tur 7'de (Mercek Oturum 25, 2026-12-10), sûre 37 okunmadan, hiçbir okuyucu kaydı yokken yazıldı (D1 kartı içerik,
SENTEZ madde 6 "şimdi yapılabilecek tek şey", kuyruk Q-54). (d) ertele ve bedeli, desen listesinin somut içeriği, ayırma kuralı ("eşli muafiyet", kaynak eşitliği), çıktıda "sayılır, reddedilmez"
ayrımı, tuzak temiz paket, bu tür için ≥ 8 ve kanaryanın yerleri bu taslakta (metin tarihçi, 2026-12-11) yazıldı; denetimden geçmedi. Kur'an içi geçiş sayımları bu taslakta yapıldı (aranırken bulundu).

**Kota ve kayıt.** Koşu yok, API çağrısı yok, yeni ön-kayıt açılmaz (açık ön-kayıt: Okuma 2 şeması). Karar KARARLAR'a kullanıcının sözüyle; kuyruk Q-54 "KARAR: md. N".

**Eğilim.** Yönetici (kuyruk Q-54): (a) · metin tarihçi görüşü: (a); şartları: liste kapalı ve SHA ile donar, Arapça yalın أحد ile Türkçe yalın "hicret / Mekke / Medine / fetih / Akabe / hendek /
Rıdvan / İsrâ" desen dışı kalır, çıktıda kayıt reddedilmez yalnız sayılır · denetçi D1 kartı (a)'nın içeriğini önerdi, bu kartta eğilim bildirmedi · dilbilimci-1 aynı yönde bir doğrulayıcı
kuralı önerdi (dış bağlam bilgisi `gonderge`, `karsilik`, `anlam_no`, `kavram_bag` alanlarına yazılmaz); bu kart için açık seçim beyanı yok.

**Sade:** Kör okuyucu "bu ayet Bedir'de indi, hicretin 2. yılı" gibi Kur'an'da yazmayan bir tarih bilgisi yazarsa bunu yakalayan bir süzgeç kuruyoruz. Kur'an'ın kendisinde geçen
adlar (3:123'teki Bedir gibi) süzgece takılmaz. (a) süzgeç + süzgecin çalıştığını sınayan sahte örnekler + ayrı bir alarm dizgesi · (b) yalnız süzgeç · (c) süzgeç yok · (d) karar şema
dondurulurken.

---

## Gereği (seçilirse ne değişir)

**(a) seçilirse:**
- Şema §5 izin listesi tablosunun altındaki "Ortak yasak" satırına: DB-1…DB-4 (desen dosyası SHA'sıyla), ayırma kuralı, "liste okuyucuya gitmez" cümlesi.
- Şema §5 "Sahte sızıntı enjeksiyonu" paragrafı: yeni tür "dış bağlam dizgesi" (≥ 8, hedefler, biçim çeşitleri), tuzak temiz paket ve "yanlış alarm 0" ölçütü. Aynı paragraftaki
  "≥ 40 enjeksiyon, 9 tür eşit" ifadesi zaten 11 türle çelişiyor (okurken fark edildi; 11 × 4 = 44 > 40); (a) ile alt sınır 11 × 4 + 8 = 52 olur. Düzeltme ayrı, Seviye 1 belge düzeltmesi.
- Şema §5 Y-3 (yalıtım denemesi): "her rolde depo kanaryası" cümlesinin yanına dış bağlam kanaryası.
- Şema §5'e çıktı tarafı: doğrulayıcı dış bağlam izini sayar, kaydı reddetmez, yenileme tetiklemez; rapor biçimi (okuyucu × alan × grup; metin içi ayrı).
- Şema §6 pilot raporu: tek betimsel satır "dış bağlam izi oranı" (test yok). Taban (D1 null satırı, betimsel): aynı tarayıcı Okuma 1 mealine uygulanır.
- Şema §8: `okuma2_girdi.py` satırı (desen taraması + kaynak eşitliği + tuzak paket), sızıntı enjeksiyon satırı ("11 tür" → yeni tür dahil), şema doğrulayıcı satırı (çıktı sayımı ve
  sentetik (i)–(vi)), yalıtım denemesi satırı (dış bağlam kanaryası), `kural_ozeti_denetim.py` satırı (DB-1…DB-4 aynı listeyle).
- Şema §9 sürüm satırı; §12-10 (tür numarası) bu kararla birlikte kapanmalı.
- Yeni dosya: `tablolar/okuma2/dis_baglam_desen.json` (taslak: metin tarihçi; Arapça biçim denetimi: dilbilimci; donma: K-A13). Kanarya dizgesi `gizli/` tarafında tutulur.
- `betikler/kor/kor_api.py`: ortam doğrulamasındaki kanarya denetimine ikinci dizge (bu taslak dosyaya dokunmadı; paralel iş sürüyor).

**(b) seçilirse:** (a)'daki "Ortak yasak", çıktı sayımı, §6 satırı, `okuma2_girdi.py` ve doğrulayıcı satırları, `kural_ozeti_denetim.py` ve desen dosyası aynı; enjeksiyon türü, tuzak
paketin enjeksiyon kısmı ve kanarya yok. Tuzak temiz paket yine gerekir (yanlış alarm 0 sınaması enjeksiyondan bağımsızdır).

**(c) seçilirse:** şema metni değişmez; §9'a "Q-54 (c): dış bağlam deseni eklenmedi" satırı; Q-53 kolu ileride açılırsa körlük koruması ayrı ön-kayıtla kurulur (sapma kuralıyla).

**(d) seçilirse:** Q-54 kuyrukta açık kalır, K-A13 kartına "Q-54 ile birlikte" notu düşülür; `okuma2_girdi.py` desen modülü için yer ayırarak yazılır.

## Denetime notlar (taslak yazılırken fark edildi)
1. DB-2 listesine "(N)'den sonra / önce indi" kalıbı eklenmeli (örnek ayet maddesinde görüldü).
2. "Metin içi" ayrımının birimi olarak "o çağrıda gönderilen metin" (blok + bağlam) seçildi; daha dar seçenek "yalnız aynı birim". Dar seçenek 3:124'te "Bedir'de verilen yardım" gibi
   metinden çıkarılabilir bir notu dış bağlam izi sayardı. Seçim yönetici önerisi düzeyindedir; denetçi görüşü alınmalı.
3. §5 enjeksiyon paragrafındaki "≥ 40, 9 tür eşit" ifadesi 11 türle tutarsız (Seviye 1 belge düzeltmesi önerisi).
4. Desen listesi, Okuma 1'de sûre 37'yi okumuş bir ajan tarafından (metin tarihçi) yazılıyor; liste genel siyer listesidir, sûre 37'ye bakılarak yazılmadı. Denetçi listeyi 37'ye
   özgü bir öğe taşıyor mu diye `kural_ozeti_denetim.py` mantığıyla tarayabilir.
