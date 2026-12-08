# Okuma 2 şeması, tur 2 — dilbilimci kartı (2026-12-08)

Dayanak: md. 83, 84b, 85b/c/e/f, 86–87; `OKUMA2_PLAN_taslak.md`; tur 1 sentezi; `IRAB_TARAMA_968_1038.md`.
Körlük: Okuma 1 ayet kayıtlarına bakılmadı. Örnek mealler **bu kart için yazıldı (dilbilimci), Okuma 1 kaydı değildir**. Sûre 37 kullanılmadı. İstatistik yok.
Kök anahtarları (أمن، برر، قرع) `kok_envanteri.json`'da NFC ile doğrulandı.

## A. Dil katmanı alanları (birim: token = `s:a:k`, morph kelime adresi)
| alan | tanım | değer kümesi | birim | Z | kural / el | körlük notu |
|---|---|---|---|---|---|---|
| `adres` | morph kelime adresi | `s:a:k` | token | Z | kural: `morph.txt` | ham morph |
| `morph_sha`, `metin_sha` | girdi damgası | SHA-256 | ayet | Z | kural: `metin_taban.py` | betik yazar, elle kopya yok |
| `morph_suphe` | okuyucunun etikete itirazı | KAPALI: yok · şahıs · hâl · çatı (PASS) · NEG/PRO · CONJ/REM · lemma · kök · kıraat · diğer(+gerekçe) | token | Z ("yok" bilinçli değer) | el | ham morph + Arapça metin |
| `irab_islev` | amilden çıkan işlev | KAPALI: fâil · nâib-i fâil · mef'ûl bih / mutlak / leh / fîh · mübtedâ · haber · ism/haber-i inne · ism/haber-i kâne · mecrûr · muzâfun ileyh · sıfat · bedel · ma'tûf · hâl · temyiz · münâdâ · müstesnâ · tekid · diğer | token | şüphelide ve kavram tetiğinde Z | el | ham morph; **tarama listesi gizli** (bkz. F1) |
| `karsilik` + `karsilik_kaynak` | Türkçe karşılık | serbest + KAPALI kaynak: okuyucu · genel kural (md. no) | token | Z | el | yalnız KARARLAR'daki genel kurallar |
| `meal`, `meal_surum` | kör yeni meal (md. 85b) | serbest; `okuma2-kor-v1` | ayet | Z | el | Diyanet görülmez; karşılaştırma kolu ayrı dosya |
| `meal_hiza` | meal parçası ↔ token | `[{"parca": str, "token": [s:a:k…]}]`; her token en az bir parçada ya da `hizasiz` listesinde | ayet | Z | el + denetim betiği | — |

`irab_islev` ile md. 85c: tarama önerileri (246 kesin + 9 tartışmalı) Evre 0'da tek kararla `morph_duzeltme`'ye girse de girmese de kör okuyucu ham morph'u görür. Blok sonunda okuyucunun `irab_islev` / `morph_suphe` kodları tarama listesiyle karşılaştırılır. Böylece bilinen hatalar gizli bir altın küme olur: okuyucunun hata yakalama duyarlılığı ölçülür. Örnek (8:2): إِنَّمَا ٱلْمُؤْمِنُونَ ٱلَّذِينَ … → ٱلْمُؤْمِنُونَ mübtedâ, ٱلَّذِينَ haber (+ sıla).

## B. Kavram katmanı
**B1. Kimlik.** `kavram` = morph lemması (NFC, `LEM:` alanından; kural). Bunun üç sonucu var. (i) Envanter morph SHA'sıyla kapalı; okuyucu kavram "seçmez". (ii) Her içerik tokenına (N / V / ADJ, PN dahil) betik `kavram` yazar; varsayılan işlev `anma`dır. Seçim çatalı böylece kapanır. (iii) Çok anlamlılık `anlam_no` ile tutulur (lemma + anlam_no). Okuma 1'de 28 vakanın 22'si lemmayla ayrılmıştı (aday 940). Yeni `anlam_no` okuma sırasında **açılmaz**: kuyruğa "anlam ayrımı adayı" yazılır, ayrım sûre sonunda ayet kanıtıyla kurulur.
Kök yalnız gruplama anahtarıdır. Lemma kümeleri (آمَنَ / مُؤْمِن / إِيمَان) okumada kurulmaz; Evre 5'te bağlantı grafından türetilir.
Çok kelimeli kavram için `ifade`: token aralığı + baş lemma (ör. ٱلْيَوْمِ ٱلْءَاخِرِ). Aralık yalnız ayet içinde açılır.

**B2. Ayetteki işlev (KAPALI, token başına tek değer, en fazla bir ikincil):**
`tanimlanan` · `tanimlayan` · `olumsuz_tanim` (ne olmadığı) · `ornek` (mısdak / kişi / olay) · `es` · `karsit` · `kosul` · `sonuc` (karşılık, ödül, ceza) · `nitelik` · `anma` (tanımsız geçiş, varsayılan).

**B3. Tanım kalıbı (KAPALI; betik tetikler, okuyucu onaylar ya da reddeder, el ile ekler):**
| kod | kalıp | sözdizimsel tetik (morph) |
|---|---|---|
| K-HASR | إِنَّمَا X Y | `إِنّ`+`PREV ما` → mübtedâ / haber |
| K-ULAİKE | أُو۟لَٰٓئِكَ هُمُ X | DEM + PRON (fasl) + DET N |
| K-HUVE | هُوَ ٱلَّذِي + sıla | PRON + REL |
| K-SILA | X ٱلَّذِينَ + sıla | REL, N'den sonra (sıfat / bedel / haber) |
| K-SORU | وَمَآ أَدْرَىٰكَ مَا X → cevap | ما + أدرى + ما |
| K-NEFY | لَيْسَ X … وَلَٰكِنَّ X | لَيْسَ ile لٰكِنّ aynı lemma |
| K-MESEL | مَثَلُ X كَمَثَلِ Y | LEM مَثَل + كَ |
| K-ŞART | مَن يَفْعَلْ … فَـ | COND + RSLT |
| K-BEDEL / K-TEMYİZ / K-SIFAT | i'râb işlevinden | `irab_islev` |
| K-DİĞER | el; gerekçe zorunlu | — |
`tetik_kaynak`: kural / el. Bu alan kuralın ve okuyucunun duyarlılığını ayrı ayrı ölçer.

**B4. Tanım bağlantısı** (`kavram_bag.jsonl`, kenar kaydı):
`{kaynak: s:a:k–s:a:k, hedef_kavram, hedef_adres, kalip, islev, mesafe: ayet_ici | bitisik | uzak, baglayici: token (zamir / işaret / lemma tekrarı), bulus: okuma | konkordans | hafiza}`
- *Ayet içi* ve *bitişik* (aynı pasaj; zamir ya da işaret göndergesiyle, ör. 8:4 أُو۟لَٰٓئِكَ → 8:2'deki ٱلْمُؤْمِنُونَ): **okurken** doldurulur.
- *Uzak* (başka sûre): **sûre sonunda**, donmuş bir lemma konkordans betiğiyle doldurulur. Lemmanın bütün geçişleri listelenir ve her biri ya B3 koduyla ya `anma` olarak işaretlenir. Seçme yapılmaz. `hafiza` ile bulunan bağlantı ayrı sayılır; okuyucu modelin Kur'an'ı tanıdığını gizleyemez, bu alan bunu ölçülebilir kılar.

**B5. Dış kaynak.** `dis_not.jsonl` ayrı dosyadır: künye, tür (sözlük / tefsir / kuram), `ikincil` etiketi. Bağlantı grafına **girmez**. Okuyucunun tanımı bilinen bir dış tanımı yansıtıyorsa `dis_yanki: evet` işaretlenir.

**B6. Uçlar (ilke 3) için girdi.** `karsit` kenarları uç katmanının hammaddesidir. Uç kaydı sûre sonunda bu kenarlardan çıkar; okuyucu önceden bir kutup listesi görmez.

**Örnek 1 (8:2 → 8:4)**
إِنَّمَا ٱلْمُؤْمِنُونَ ٱلَّذِينَ إِذَا ذُكِرَ ٱللَّهُ وَجِلَتْ قُلُوبُهُمْ …
"Müminler ancak, Allah anıldığında kalpleri ürperen … kimselerdir."
- ٱلْمُؤْمِنُونَ (lemma مُؤْمِن): `tanimlanan`, K-HASR.
- Sıla fiilleri (وَجِلَتْ، زَادَتْهُمْ، يَتَوَكَّلُونَ): `tanimlayan`, K-SILA.
- 8:4 أُو۟لَٰٓئِكَ هُمُ ٱلْمُؤْمِنُونَ حَقًّا: K-ULAİKE, `bitisik`. لَهُمْ دَرَجَٰتٌ: `sonuc`.

**Örnek 2 (2:177)**
لَّيْسَ ٱلْبِرَّ أَن تُوَلُّوا۟ وُجُوهَكُمْ … وَلَٰكِنَّ ٱلْبِرَّ مَنْ ءَامَنَ …
"İyilik yüzlerinizi … çevirmeniz değildir; iyilik, … iman edenin (yoludur)."
- بِرّ: K-NEFY; ilk yarı `olumsuz_tanim`, ikinci yarı `tanimlayan`.

**Örnek 3 (101:1–3)**
ٱلْقَارِعَةُ … وَمَآ أَدْرَىٰكَ مَا ٱلْقَارِعَةُ
- K-SORU. Cevap 101:4'ten başlar; bağlantı `bitisik`.

## C. Kayıt birimi ve biçim
- `okuma2/kayit/<sûre>.jsonl`: ayet başına bir satır.
  - Ayet alanları: `meal`, `meal_hiza`, okuma izi, SHA'lar.
  - `token[]` alt kaydı: dil alanları + `kavram`, `anlam_no`, `islev`, `kalip`.
- `okuma2/kavram_bag.jsonl` (kenarlar), `okuma2/dis_not.jsonl`, `okuma2/kesif_gunlugu.jsonl`. Hepsine yalnız ekleme yapılır.
- Şema `okuma2/sema/okuma2.schema.json` (JSON Schema, sürümlü). Doğrulayıcı betik her blok sonunda koşar: kapalı listeler, adres geçerliliği, hiza kapsamı, aralık anahtarı yasağı.
- Kural alanlarını (`adres`, `kavram`, tetik adayları) okuyucu boş kayıt şablonunda hazır alır. Şablonu üretecek `okuma2_sablon.py` henüz yok; yazılacak.

## D. Kod kitabı örneği — `islev` karar ağacı (token başına)
1. Token B3 kalıbının **konusu** mu (إِنَّمَا'dan sonraki mübtedâ, أُو۟لَٰٓئِكَ هُمُ'nün haberi, مَا أَدْرَىٰكَ مَا'nın konusu)? → `tanimlanan`.
2. Konuyu niteleyen sıla, haber, bedel, temyiz ya da sıfat içinde mi? → `tanimlayan`. لَيْسَ kolundaysa → `olumsuz_tanim`.
3. Aynı ayette ya da pasajda konuya و / أَوْ ile eşit konumda bağlı mı? → `es`. Konuyla karşılık konumunda mı (… وَٱلَّذِينَ كَفَرُوا۟ karşısında, mukabele) → `karsit`.
4. Şartın ilk cümlesi mi → `kosul`; cevabı (فَـ, لَهُمْ, جَزَاؤُهُمْ) mı → `sonuc`.
5. Konuya ad, olay ya da kişi örneği mi → `ornek`.
6. Konuyu niteleyen sıfat, ama tanım kalıbı yok → `nitelik`.
7. Hiçbiri → `anma`.
Tereddüt varsa iki değer yazılır ve `belirsiz: true` işaretlenir; ayrışma hakeme (md. 85f) gider.

## E. Riskler ve sorular
- Kör okuyucunun Kur'an'ı tanıması uzak bağlantıları hafızadan üretir. Önlem: `bulus` alanı ve konkordans zorunluluğu.
- B3 listesi Kur'an'dan bilinen kalıplarla kuruldu. Kalıpları ben seçtim, bu bir yanlılık kaynağı. K-DİĞER sıklığı pilotta izlenir.
- `anma` varsayılanı tembel kodlamayı ödüllendirebilir. Denetçi örnekleminde `anma` → başka işlev oranı ölçülmeli.
- **Matematikçiye:** Kavram envanteri lemmaya bağlı ve kapalı; açık büyüyen yalnız `anlam_no`. Bu, çatal riskini yeterince kapatıyor mu? `anlam_no` açılışı ön-kayıtlı bir eşiğe bağlanmalı mı? Kenar kayıtlarının uyumu nasıl ölçülür (kenar kümesi Jaccard mı, α mı)?
- **Kriptoloğa:** Tanım grafının "merkezleri" ancak ön-kayıtlı bir ölçüyle okunabilir. Rastgele anahtar kontrolü için ne öneriyorsun: lemma etiketlerinin karıştırılması mı, kalıp tetiklerinin rastgele kaydırılması mı?
- **Korpus dilbilimciye:** B3 kalıpları klasik Arapçada genel. Bunları T sınıfı saymayı ve `anlam_no`'yu K sınıfı saymayı öneriyorum. Kontrol metninde aynı tetik betiği koşabilir mi?

## F. Sabah kuyruğu karar adayları
1. **(Seviye 3, usul / körlük) Kör okuyucunun gördüğü morph.**
   - (a) Ham `morph.txt`; i'râb taraması gizli altın küme olur.
   - (b) `morph_duzeltme` uygulanmış morph.
   - (c) İkisi yan yana.
   - Eğilim: **(a)**. Okuyucunun hata yakalama duyarlılığını ölçmenin tek yolu bu. Ölçüm ve sayımlar (b) ile yapılır.
   - Sade: okuyucuyu bilinen hatalarla sınamış oluruz.
2. **(Seviye 2) Kavram kimliği.**
   - (a) Lemma + `anlam_no`; envanter kapalı; her içerik tokenı otomatik kodlanır.
   - (b) Kök.
   - (c) Okuyucunun seçtiği kavram listesi.
   - Eğilim: **(a)**. (b) çok anlamlılığı ezer, (c) çatal açar.
3. **(Seviye 2) Uzak tanım bağlantıları.**
   - (a) Sûre sonunda donmuş konkordansla, bütün geçişler sayılarak.
   - (b) Okurken, serbestçe.
   - (c) Hiç tutulmasın, yalnız ayet içi ve bitişik.
   - Eğilim: **(a)**.
