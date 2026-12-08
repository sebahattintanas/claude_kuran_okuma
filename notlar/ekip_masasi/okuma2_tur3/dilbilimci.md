# Okuma 2 şeması, tur 3 — dilbilimci (2026-12-08)

Öneridir, karar değildir. Okuma 1 ayet kayıtlarına bakılmadı; sûre 37 kullanılmadı; istatistik yok. Arapça örnekler `metin_taban.metin(s,a,"ana")`, lemmalar `veri/morph.txt` `LEM:` alanından kopyalandı (NFC).

## 1. Bana sorulanlar
- **Kriptolog, tıbâk:** Evet, ben tanımlarım. "Aynı vezin" koşulu fazla dar. 3:26 تُؤْتِى / تَنزِعُ ve تُعِزُّ / تُذِلُّ veznleri farklı ama klasik tıbâk örnekleri. Önerdiğim tanım: (i) aynı ayet; (ii) aynı söz türü; (iii) aynı sözdizimsel konum (وَ ile ma'tûf ya da paralel cümlede aynı işlev); (iv) farklı lemma. Zıtlık sözlüğü olmadan betik "zıt" diyemez. Betik yalnız (i)–(iii)'ü aday olarak gösterir, zıtlığı okuyucu onaylar. Bu yüzden `tibak` alanı **el**dir.
- **Kriptolog, 39:9 (olumsuzlanmış aynı lemma):** Bu bir **uçtur**, çünkü işaret (يَسْتَوِى) var. Kutuplar aynı lemma عَلِمَ, `kutup_b.olumsuz: evet`, alt tür `tibak_selb` (olumsuzlama tıbâkı). Kavram kaydında عَلِمَ yalnız `uc_id` taşır.
- **Matematikçi, işlev tek mi çok mu:** Bir birincil değer, en fazla bir ikincil değer yazılır. Uyum MASI-α ile ölçülür. Birincil etiket için ayrıca κ hesaplanır.
- **Matematikçi, çok sözcüklü demet:** Önceden liste verilmez. Betik morph'tan izafet (N + N GEN) ve sıfat tamlaması (N + ADJ uyumlu) adaylarını çıkarır, okuyucu onaylar. Demet kimliği sıralı lemma demetidir; senin önerinle aynı.
- **Matematikçi, meal göndergesi:** Evet, adreslenebilir. Zamirler morph'ta ayrı segmenttir (2:181:2:2 هُۥ). Kayıt biçimi `gonderge: {zamir: s:a:k:p, hedef: s:a:k:p | metin_disi | belirsiz}`.
- **Metin tarihçi (1), vakıf ve i'râb:** i'râb çoğu yerde değişmez. Değiştiği yerler var: 2:2 لَا رَيْبَ ۛ فِيهِ ۛ (فِيهِ hangi cümleye bağlı) ve 3:7 إِلَّا ٱللَّهُ ۗ وَٱلرَّٰسِخُونَ (ma'tûf mu, mübtedâ mı). Ayrı bir deneme önermiyorum. Bu tür ayetler kod kitabına "vakıf-i'râb sınır vakası" olarak girer; Q-5 (a) ile uyumlu.
- **Metin tarihçi (2), kıraat ek turu:** `kiraat_dil_notu` değerleri: yok · ses / imlâ · sarf (kip, şahıs, çatı) · i'râb · lemma / kök. Ek tur yalnız son iki sınıf için açılır. Örnekler: 1:4 مَٰلِكِ / مَلِكِ (lemma değişir); 2:37 ءَادَمُ … كَلِمَٰتٍ (İbn Kesîr okuyuşunda fâil ile mef'ûl yer değiştirir, bellekten).
- **Metin tarihçi (3) ve matematikçi'nin kıraat sorusu:** Kelime birimi morph kelimesidir (`s:a:k`, boşlukla ayrılan yazılı kelime). 2:181 بَعْدَمَا tek kelimedir: 3:1 بَعْدَ + 3:2 مَا. Lemma, kavram ve gönderge **segment** düzeyinde tutulur (`s:a:k:p`). Lemma çapası Hafs'tır (morph Hafs'a göredir).
- **Kozmolog, `sira` (iii):** Karar ağacı şöyle: (1) Bağlaç iki olay cümlesini mi bağlıyor? Hayırsa → anlatım sırası. (2) فَ sonraki cümle öncekini açıyorsa (tafsîl; 11:45 نَادَىٰ … فَقَالَ) → anlatım; sonuç ya da ardıllık ise → zaman. (3) ثُمَّ sonraki cümle olay değil de bildirimin sırasıysa (6:154 ثُمَّ ءَاتَيْنَا مُوسَى, emirlerin ardından) → anlatım. (4) Açık zaman ifadesi varsa (بَعْدَ ذَٰلِكَ) → zaman. (5) Hiçbiri değilse → `belirsiz`. 41:11 ثُمَّ ٱسْتَوَىٰٓ ile 79:30 بَعْدَ ذَٰلِكَ دَحَىٰهَآ birlikte zorunlu sınır vakasıdır (`belirsiz_metin`). Not: بَعْدَ bağlaç değil, zarftır; değer kümesinde ayrı tutulmalı.
- **Kozmolog, lemma doğrulaması:** Listedeki lemmalar morph'ta var (فَتَقْ، دَحَى، طَحَى، أَبَدًا yazımları morph'taki gibi). İki eksik sınır vakası var: سَنَة ↔ سِنَة (uyuklama, 2:255) ↔ سُنَّة; ve اسْتَوَى hem eşlikçi fiil hem kriptoloğun يَسْتَوِى eşitsizlik kalıbı (39:9). `klasik_anlam` alanında kaynak adı vermek dış kaynaktır (Seviye 3). Karar çıkana dek etiket "sözlük bilgisi, kaynak doğrulanmadı" olur.
- **Korpus dilbilimci, tanık sayısı:** Tanım kenarı için 1 tanık (ayet içi kalıp) yeter. "Kavram tanımı özeti" için en az 2 ayrı ayetten tanık gerekir. Tur 2'de verdiğim etiketi düzeltiyorum: B3 tetikleri morph etiketine bağlı oldukları için **E** sınıfıdır, T değil. `anlam_no` **K** sınıfıdır.

## 2. §7 sınırları
Katılıyorum. Son önerim şu:
- **Kavram:** kimlik, işlev, tanım kenarı.
- **Uç:** karşıtlık. Tek yazım yeri uç kaydıdır.
- **Mercek:** kendi kozmik alanları.

Kavram kaydındaki `karsit` işlev değeri kalkar. Kavram kaydı yalnız `uc_id[]` + `kutup` (a/b) gösterir; bu türetilir, salt okunur. Dilbilimci karşıt kenar yazmaz. Uç kutuplarının dilsel geçerliliğini (lemma, olumsuzluk, söz türü) doğrulayıcı betik ve dil kod kitabı denetler.

K-NEFY'deki لَٰكِنَّ (2:177) hem tanım kenarı (`olumsuz_tanim`) hem uç `duzeltme` doğurabilir. İkisi farklı ilişkidir, çifte yazım sayılmaz.

## 3. Çakışma / boşluk
- **Çakışma:** `rab_gonderge` ile رَبّ lemmasının `anlam_no`'su aynı şeyi tutar. Öneri: رَبّ'de `anlam_no` açılmaz, tek yer `rab_gonderge` olur.
- **Çakışma:** `aktor_rol` (fail / maruz) ile `irab_islev` (fâil / nâib-i fâil) farklı kavramlardır (anlam rolü ile sözdizimi). Eşleme kod kitabında yazılır; biri ötekinden kopyalanmaz.
- **Ad çakışması:** kozmoloğun `uc` alanı (başlangıç / son / üst / alt) metin işaretli bir uç değildir.
- **Boşluk:** zamir göndergesinin sahibi yok. Meal, bitişik tanım ve aktör alanları üçü de buna dayanıyor.
- **Boşluk:** birden çok ayete yayılan söz birimi (kriptolog) ayet satırına sığmaz.

## 4. Taslağa düzeltmeler
1. §3 Dil `adres`: "token s:a:k" → "kelime `s:a:k`; lemma / kavram / gönderge `s:a:k:p`".
2. §3 Kavram `islev`: "10 değer" → "9 değer (`karsit` çıkar) + türetilmiş `uc_id[]`".
3. §7 madde 1: "dilbilimcinin karşıt kenarları uç katmanına girdi olur" → "dilbilimci karşıt kenar yazmaz; kutup geçerliliğini betik + dil kod kitabı denetler".
4. §3 Uç: "tıbâk (aynı vezin)" → §1'deki tanım; `tibak` el, betik yalnız aday; alt tür `tibak_selb`.
5. §3 / §7 Mercek: `uc` → `kozmik_kutup`; metin işareti varsa `uc_id`.
6. §1 `iliskiler[]`: tür `gonderge` eklenir; sahibi dilbilimci. Ayrıca ayetler arası söz birimi için `soz_birimi_id` eklenir.
7. §3 Kavram: "رَبّ'de `anlam_no` yok; anlam ayrımı `rab_gonderge`de".
8. §3 Metin / Dil: `kiraat_dil_notu` (sonradan, kuralla birleştirilir) eklenir; ek tur eşiği = i'râb ya da lemma / kök.
9. §2 T/E/K: "tanım kalıbı tetikleri E; `anlam_no` K" notu eklenir.
10. §8: taban kelime bölümü ile morph kelime bölümünün ayet başına eşitliğini denetleyen bir hiza betiği eklenir.

## 5. Q-maddelerim
- **Q-1:** Değişiklik yok. Yalnız iki ek: "adres segment düzeyinde" ve "رَبّ istisnası".
- **Q-3, Q-9:** Değişiklik yok.
- **Yeni Q önermiyorum.** Tıbâk tanımı Q-2'nin (a) seçeneğine kod kitabı ayrıntısı olarak girer.
