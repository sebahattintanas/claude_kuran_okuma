# Okuma 2 şeması, tur 3: korpus_dilbilimci kartı

Yazıldı: 2026-12-08. Bu kart öneridir, karar içermez. Okunanlar: taslak 0.1, `KUYRUK_okuma2.md`, tur 2'deki altı kart. İlk okumanın kayıtları açılmadı. İstatistik hesaplanmadı. Örnekler sûre 37 dışından.

## 1. Sorulara yanıtlar
**Dilbilimci.** B3 kalıpları **T değil, E** sınıfındadır. Tetikler QAC etiketleriyle tanımlanmış (`PREV ما`, `RSLT`, `CONJ/REM`). CAMeL bu ayrımları ya hiç yapmıyor ya başka bölüyor. Kalıp genel Arapça olsa da, tetik bir eşleme tablosundan geçmeden kontrol metninde koşamaz. K-SORU (101:3 وَمَآ أَدْرَىٰكَ مَا ٱلْقَارِعَةُ) bir Kur'an formülüdür; içerik sınıfı **K** olur. `anlam_no` **K** sınıfındadır (ayrım Kur'an kanıtıyla kurulur); kontrol tarafında değeri `uygulanmaz` olur. Matematikçiye: lemma çapası **E** sınıfındadır, çünkü evren çözümleyiciye bağlı. H1–H3 hizalama betiği ise T sınıfıdır. Kontrol lemmaları aynı betiğe girebilir, ancak iki taraf aynı çözümleyiciden geçmiş olmalı (md. 85k).

**Metin tarihçi.** (1) Dabt simetrisi ana okumada kurulamaz: kontrol metinleri kısmen harekelidir ve vakıf işareti taşımaz. Bu yüzden ana Okuma 2 tam dabtla yapılabilir (Q-5a). Kontrol turunda ise iki taraf da aynı koldan okunur: **imlâî, vakıfsız, eşit hareke düzeyi** (Q-17a). Ana okuma kontrol metniyle doğrudan karşılaştırılmaz. (2) `kaynagi_tanidi` ve `tahmin_adres` kontrol tarafında da tutulur. Değerler birimden bağımsız adlandırılır: `sure` yerine `buyuk_bolum` (sûre, kaside ya da bab). Kontrol turu için `kaynak_tahmini` alanı eklenir: `kuran · kuran_disi · emin_degil`. (3) Gizleme kontrol tarafında da uygulanır. Kur'an ve kontrol birimleri aynı opak numara uzayında karışık verilir. Beyit biçimi kaynağı ele verir; bu yüzden ilk kontrol eşi nesir olmalı (secili hutbe, hadis metni).

## 2. Alanların T / E / K sınıfı
| Alan | Katman | Sınıf | Gerekçe |
|---|---|---|---|
| `birim_no`, `metin_sha`, `taban_sha`, `tanima_dogru` | metin | T | dilden bağımsız |
| `adres`, `tahmin_adres` | metin | E | adres şeması birim türüne bağlı |
| `kol`, `rasm_ozel`, `rasm_kaynakli`, `kiraat_*`, `add_farki`, `nuzul` | metin | K | Kur'an'a özgü yazım ve gelenek |
| `kaynagi_tanidi` | metin | T | değerler genelleştirilirse |
| token `adres`, `morph_sha`, `morph_suphe` | dil | E | klitik bölme ve etiket kümesi QAC'ye özgü |
| `irab_islev`, `meal_hiza` | dil | E | okuyucu morph görür; adres tokene bağlı |
| `karsilik`, `meal`, `meal_surum` | dil | T | yöntem |
| `karsilik_kaynak` | dil | E | KARARLAR kuralları |
| `kavram` (lemma), `ifade`, konkordans | kavram | E | çözümleyiciye bağlı |
| `anlam_no` | kavram | K | Kur'an kanıtıyla kurulur |
| `islev`, `tetik_kaynak`, `bulus`, `dis_yanki` | kavram | T | yöntem |
| B3 kalıpları | kavram | E; K-SORU: K | yukarıda |
| `konusan`, `muhatap`, `sahne` | anlatı | yöntem T / içerik K | Allah, kitap ehli ve âhiret değerleri Kur'an'a özgü |
| `hitap_bicimi` | anlatı | E; `قُلْ aktarımı`, M1/M2: K | md. 72 Kur'an kararıdır |
| `alinti_derinlik`, `kip`, `pasaj_siniri` | anlatı | T | |
| `aktor_rol` | anlatı | aktör E, rol T | |
| `rab_gonderge` | anlatı | K | |
| uç kalıpları (`esitsizlik`, `yon`, `duzeltme`, `ara`) | uç | E | genel Arapça sözcük + sözdizimi |
| `iki_grup` | uç | K | أَصْحَٰبُ formülü Kur'an üslubu |
| `tibak`, `karsilik` | uç | E | vezin ve tabiiyet morph'a bağlı |
| kutup lemması | uç | E | |
| `iliski`, `yon`, `pencere` | uç | T | |
| uç grafı | uç | yöntem T / içerik K | |
| merkez kataloğu M-1…M-6 | uç | K | |
| `k_tetik`, `cift` | mercek | E | lemmalar genel Arapça; liste sınıf ölçütünden kurulmuş |
| `tetik_gecerli`, `kacirilan`, `sira` (i–iii) | mercek | T | |
| K3 `olcek` | mercek | T | |
| K4 öznesi (Allah / biz) | mercek | K | |
| `karsilastirma/kozmik.jsonl` | mercek | kontrol dışı | |
| eksik değerler, uyum ölçüleri | ortak | T | |

## 3. Soyağacı ile öteki kartların alanlarının birleşimi
**Eksik olanlar:**
- `morph_sha`, `morph_duzeltme_sha` (kozmolog ve dilbilimci istiyor)
- `manifest_sha`
- `liste_sha{}`: donmuş her liste için (B3, uç kalıpları, 🜂 tetiği, merkez kataloğu)
- `tohum`: örneklem satırlarında

**Fazla ya da çift olanlar:**
- Kriptoloğun alan başına `kaynak` alanı `uretim` ile aynı; tek ad `uretim` kalsın.
- `belirsiz` (boole) üç eksik değere indirgensin.
- `bulunus_yolu` ile `bulus` aynı alan; tek ad `bulus` olsun.
- `kaynagi_tanidi` soyağacından çıksın; tek yeri metin katmanı olsun.
- `taban_sha` oturum başlığında değil, **her satırda** dursun; satır kendi başına yetmeli.
- Alan başına T / E / K satıra yazılmasın; kod kitabındaki alan girişinde (madde 11) dursun. Satır yalnız `kodkitabi_surum` taşır.

## 4. Kayıt dosya düzeni (son öneri)
- **Okuyucu kaydı:** `okuma2/kayit/<okuyucu>/<paket_id>.jsonl`. Paket kimliği opaktır, dosya adında sûre numarası yer almaz. Birim başına bir satır olur; katmanlar alt nesnedir (`dil{}`, `kavram{}`, `anlati{}`, `uc{}`, `mercek{}`). Satır donduktan sonra değişmez.
- **Sonradan kuralla eklenen alanlar** (`adres`, kıraat, `rasm_*`, `tanima_dogru`): `okuma2/ek/<alan>.jsonl`. Bu dosyalar `kayit_id` ile birleştirilir.
- **Kenarlar:** tek dosya `kenarlar.jsonl`; `tur` değeri `tanim`, `uc` ya da `birlestirme` olur.
- **Gizli eşleme:** `okuma2/gizli/`. Okuyucuya verilmez, denetçi doğrular.
- **Kontrol turu:** `okuma2_kontrol/`. Şema aynıdır; K alanlarının değeri `uygulanmaz` olur.

## 5. Taslağa düzeltme önerileri
1. §1 ve §5: Okuyucunun yazdığı hiçbir alan `s:a` ya da `s:a:k` taşımasın. Token adresi `<birim_no>:<k>` olsun. `kayit_id` okuma sırasında `birim_no` ile kurulsun. `birim_no` sıralı olmasın, tohumlu rastgele kimlik olsun. Sıralı `B0001…` küresel numara mushaf sırasını, dolayısıyla adresi verir. Okuma sırasını girdi dosyasındaki dizilim taşır. Konkordans da çıktısını opak kimlikle versin.
2. §1: `birim_turu` kuralla doldurulan bir alan olsun ve okuyucuya gösterilmesin.
3. §3 Dil: tokene `lemma_oto` yer tutucusu eklensin (md. 85k). CAMeL kurulumu onaylanana kadar (Seviye 3, dış kaynak) değeri `bilinmiyor` kalsın.
4. §3 Kavram: B3 tetikleri soyut adlarla yazılsın (ör. `hasr_edati`, `sart_cevabi`). QAC dizgeleri tetik tanımında değil eşleme tablosunda dursun.
5. §3 Anlatı: Kur'an'a özgü değerler için `ust_kod` eşlemesi eklensin (ör. Allah → anlatıcı-tanrı).
6. §2: Soyağacına 3. bölümdeki eksikler eklensin, çift alanlar silinsin.
7. KUYRUK: Q-5 ile Q-17 birbirine bağlı. Kontrol kolu vakıfsızdır; Q-17 sorusunun metnine bu bağ yazılsın.
