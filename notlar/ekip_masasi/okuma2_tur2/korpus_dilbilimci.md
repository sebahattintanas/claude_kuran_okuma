# Okuma 2 şeması, tur 2: korpus_dilbilimci kartı — çapraz çerçeve (soyağacı ve taşınabilirlik)

Yazıldı: 2026-12-08. Dayanak: md. 53d, 84, 85 (e, j, k), 87; tur 1 kartım; `betikler/uretim/` ve `notlar/URETIM_BETIKLERI_rapor.md`.
Bu kart karar değildir. Öteki katman kartları görülmedi. Kur'an üzerinde sayım yapılmadı, ilk okumanın ayet kayıtları açılmadı. Örnekler sûre 37 dışından.

## A. Soyağacı şeması (her kayıtta zorunlu meta)
| Alan | İçerik |
|---|---|
| `kayit_id` | `<birim_turu>:<adres>:<katman>:<okuyucu>:<tur>` (ör. `ayet:12:39:dil:R2:1`) |
| `okuyucu` | rol + kimlik (R1, R2, insan-K); `model`, `model_surum` (insan için `insan`) |
| `tarih` | ISO 8601, UTC |
| `sema_surum`, `kodkitabi_surum` | ör. `O2-S1.0`, `KK-1.0`; ikisi ayrı sayılır |
| `girdi_sha` | okuyucuya verilen girdi paketinin SHA256'sı (metin + kod kitabı + talimat) |
| `metin_taban` | taban künyesi + kol (ana / dişli) + birleşik metin SHA'sı (md. 83, 86) |
| `korluk` | `kurallar_acik_kayitlar_gizli` (md. 85e) ya da öteki düzey; ihlal varsa `ihlal_notu` |
| `kaynagi_tanidi` | `evet / hayir / emin_degil` + tanıdığı yer (sûre / ayet / bağlam); okuyucu kendisi doldurur |
| `uretim` | `kural` ya da `el`; kural ise `betik` yolu + `betik_sha` + `komut`; el ise `okuyucu` |
| `karar` | dayanılan KARARLAR maddeleri (ör. `["84a","85e"]`) |
| `degistirildi` | ilk kayıtsa boş; değilse önceki `kayit_id` + neden + karar maddesi |

**Ders (Evre 0-B):** eski üretici betikler `/tmp`'de kayboldu, kurallar ayet değerlerinden geri keşfedildi. `harf` alanının vakıf işaretlerini ve
tatvîli harf saydığı ancak böyle anlaşıldı; 13 ayetin `deger_kaynagi = standart_arapca` ile karışık kaynaktan geldiği de. İlke:
**üreticisi depoda ve SHA'sı kayıtta olmayan türetilmiş alan belgesizdir**; Okuma 2'de böyle bir alan şemaya girmez. Betik depoda yaşar,
çıktı depo dışına yazılır, kayıt yalnız SHA'yı taşır.

## B. T / E / K sınıflama kuralı (her alana zorunlu `tasinabilirlik` etiketi)
- **T:** kural yalnız metin yüzeyine ya da dilden bağımsız bir sayıma dayanır; aynı betik kontrol metnine değiştirilmeden uygulanır.
  Ölçüt: betiğin girdisinde Kur'an'a özgü bir sabit (sûre adı, ayet listesi, Kur'an sözlüğü) yok.
- **E:** kural aynı, ama girdi etiketi araca ya da yazıma bağlı (QAC ↔ CAMeL, rasm ↔ imlâ, ayet ↔ beyit). Eşleme tablosu + bilinen uyumsuzluk
  dosyası olmadan karşılaştırmaya girmez. md. 85k gereği ana kolda iki taraf da aynı otomatik çözümleyiciden geçer; QAC yalnız hata ölçüsü.
- **K:** tanım Kur'an'a özgü bir sözlüğe, listeye ya da karara dayanır (esmâ, Rab göndergesi, md. 86 kodlaması). Özgüllük iddiasına giremez.
- Emin olunamayan alan bir üst sınıfa (T → E → K) çıkar.

**Kavram ve uç katmanları (md. 84b, "Kur'an'a dayalı tanım").** İki alt etiket ayrı tutulur:
`yontem_sinif` ve `icerik_sinif`. Ör. "bir kavram, metnin kendi içinde birlikte geçtiği ve karşıtlandığı sözcüklerle tanımlanır" yöntemi
**T** olabilir. Bunun için yöntem tanım listesinden bağımsız bir yordam olarak yazılır: hangi bağlam penceresi, hangi karşıtlık işareti, kaç tanık.
Bu yordamla Kur'an'dan çıkan kavram listesi ise **K** sınıfındadır. Kontrol metnine taşınan liste değil, yordamdır. Kontrol metninde
yordam kendi listesini üretir. Karşılaştırılan şey liste içeriği değil, yordamın davranışıdır (kaç kavram, kaç uç, tanık yoğunluğu).
Ör. "hayat / mevt" (2:28 tipi karşıtlık) Kur'an'da bir uç olabilir, şiirde aynı yordam başka uçlar bulur. Kur'an'ın uç listesini şiire
dayatmak K içeriğini E gibi kullanmak olur, bu yasaklanmalı.

## C. Kayıt biçimi ve sürümleme
- **JSONL, birim başına bir satır.** Üst düzey: meta (A) + `birim` + katman alanları. Alt kayıtlar aynı satırda dizi olarak tutulur:
  `tokenler[]` (konum, yüzey, kök, lemma; her biri `uretim` + `tasinabilirlik` taşır), `iliskiler[]` (kaynak token, hedef, tür, kanıt).
  Okuyucu başına ayrı dosya: `okuma2/<katman>/<okuyucu>.jsonl`; uyum dosyaları ayrı.
- **Şema** `sema/okuma2.schema.json` (JSON Schema). Her kayıt `sema_surum` taşır. Doğrulayıcı betik, şemaya uymayan satırı reddeder.
- **Değişiklik günlüğü** `sema/DEGISIKLIK.md`: sürüm, tarih, alan ekle / sil / yeniden adlandır, karar maddesi. Küçük sürüm = alan eklendi;
  büyük sürüm = anlam değişti (eski kayıtlarla birleştirilemez).
- **Okuyucu girdisi betikle üretilir** (`paket_uret.py`, donmuş): taban metin + kod kitabı + talimat. Girdi paketinin SHA'sı kayda girer.
- **Sızıntı taraması** (paket çıkmadan, salt okur betik): yasaklı alanlar listesi —
  ilk okuma ayet kayıtları ve defter alanları (`veri/kuran_veri.json` yargı alanları, `bulgu_*.json`, `rab_gonderge`, `aktor_tablosu`, e_el),
  araç çıktıları (morph etiketleri, kök envanteri değerleri, `uretim` çıktıları), meal, gloss, çıpalar, yıldız / z, sûre adı. Tarama alan adı
  ve değer parmak izi (ör. QAC etiket dizgesi `POS:`, `LEM:`) ile yapılır; isabet 0 değilse paket çıkmaz.

## D. Kontrol parçası turunun (md. 85j) şemadan istediği
Ayrı tur ve ön-kayıt Okuma 2 sonunda olacak. Ama şema şimdi buna izin verecek biçimde kurulmalı:
1. `birim_turu` alanı: `ayet | beyit | misra | hadis_metn | seci_kesiti`. Adres şeması birime göre (ör. `beyit:<eser>:<kaside>:<no>`).
2. Hiçbir katman alanı "ayet", "sûre", "fâsıla", "Allah", "nüzûl" ile tanımlanmamalı. Bunların yerine şunlar kullanılmalı: "birim sonu ses dizisi"
   (fâsıla / kafiye ortak adı), "önceki birim" (ilt için), "büyük bölüm" (sûre / kaside / bab), "merkez varlık" (önceden atanmış değil, okuyucunun bulduğu).
3. Okuyucu girdisinde birimin kaynağını ele veren biçim izi silinmeli: ayet numarası işaretleri, vakıf işaretleri, rasm özel harfleri (ör. U+06E5,
   U+0670). Kontrol metinleri imlâî. Ya iki taraf da aynı imlâî normalleştirmeden geçer, ya da `kaynagi_tanidi` alanı bu izi ayrı not eder.
4. Hadiste isnad ayrı alan; okuyucu yalnız metni görür.
5. K sınıfı alanlar kontrol parçasında **boş ve "uygulanamaz"** olarak kaydedilir, tahminle doldurulmaz.

## E. Riskler; öteki uzmanlara sorular
- **Riskler:** (1) okuyucu Kur'an'ı tanır, kontrol metnini tanımayabilir. Tanıma asimetrisi κ farkını açıklayabilir; `kaynagi_tanidi` bu yüzden zorunlu.
  (2) Kavram listesinin K içeriği yanlışlıkla E gibi taşınabilir. (3) Birim boyu farkı: ayet ile beyit uzunlukları farklı; uyum ölçüsünde uzunluk
  tabakası gerekir. (4) Şema sürümü okumanın ortasında değişirse kayıtlar birleşmez.
- **dilbilimci:** kavram tanımında "tanık" en az kaç birim? Yordam elle mi, yarı-kuralla mı? (T mi K mı belirler.)
- **kriptolog:** uç katmanında karşıtlık işareti sözcük listesine mi bağlı (K), yoksa sözdizimsel kalıba mı (E)?
- **kozmolog:** mercek tetik listesi donmuş lemma listesi (md. 85i) K'dır. Kontrol parçasında mercek uygulanmayacak mı?
- **metin_tarihci:** okuyucu girdisinde rasm mı imlâ mı? Simetri için imlâî ortak kol öneriyorum.
- **matematikci:** kod kitabı sürümü ile κ hesabı arasında hangi alanlar donmuş olmalı? Uzunluk tabakası gerekir mi?

## F. Sabah kuyruğu için karar adayları (en çok 3)
1. **Soyağacı meta alanları ve "üreticisiz alan şemaya girmez" ilkesi** (Seviye 2, ön-kayıt tanımı).
   (a) A tablosu olduğu gibi zorunlu · (b) yalnız `uretim`, `betik_sha`, `sema_surum`, `korluk` zorunlu, öteki isteğe bağlı · (c) meta yok, oturum notu yeter.
   Eğilim (a). Sade: "Her kaydın kim, neyle, hangi kuralla yazıldığı belli olur; kaybolan betik sorunu tekrar etmez."
2. **T / E / K etiketi ve yöntem / içerik ayrımı** (Seviye 2). (a) her alana `tasinabilirlik`; kavram ve uç alanlarına ek olarak `yontem_sinif` + `icerik_sinif`
   · (b) yalnız alan düzeyinde tek etiket · (c) etiket kontrol aşamasında verilir. Eğilim (a). Sade: "Kur'an'a özgü sözlükle kurulan bir sonuç
   sonradan 'Kur'an'a özgü bulgu' diye sunulamaz."
3. **Okuyucu girdisinin yazım biçimi** (Seviye 3, metin tabanı; metin_tarihci ile). (a) Okuma 2 girdisi md. 83 rasm tabanı; kontrol parçası için
   ayrıca imlâî kol (iki kol) · (b) yalnız rasm · (c) yalnız imlâî ortak normalleştirme. Eğilim (a). Sade: "Okuyucu metni hangi yazımla görür;
   kontrol metniyle aynı yazımı görmezse fark yazımdan gelebilir."
