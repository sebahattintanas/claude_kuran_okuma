# Kıraat bayrağı — kaynak planı (Evre 0)

2026-12-07. Uzman: `metin_tarihci`. Dayanak: KARARLAR md. 85l ("(b) Kıraat şimdi, nüzûl sonra"), md. 85d (23:87 / 89 kapandı),
md. 81–82 (üçüncü taraf kopyalar ana tabana girmez), md. 53d. Bu not **plandır**; dosya indirilmedi, kaynak seçimi yapılmadı.
Kaynak seçimi ve dış kaynak alımı **Seviye 3** (kullanıcı). Künyelerdeki "bellekten" işaretli bilgiler (baskı, cilt, yayınevi) dosya
gelince sayfa üzerinden doğrulanır; doğrulanmadan kayda geçmez.

**Çalışma alanının ağı kısıtlı:** GitHub ve paket depoları dışındaki siteler kapalı. Bu yüzden basılı / PDF kaynakları **kullanıcı
indirip yükler**. Yüklenen her dosya depo dışına (`/home/claude/dis_kaynak/kiraat/<kaynak>/`) konur, SHA256'sı kaydedilir, yalnız
veri olarak okunur (`python3 -I`); depoya kopyalanmaz (lisans).

## 1. Ne arıyoruz
Kıraat bayrağı = "bu ayette / kelimede on kıraatin (yirmi râvî) en az birinde Hafs'tan farklı bir okuyuş var".
- **Ana kapsam: ferşu'l-hurûf** (kelimeye özgü farklar: harf, hareke, sîga, sözcük ayrımı; ör. مَٰلِكِ / مَلِكِ 1:4). Anlam ya da i'râb
  değişebilen farklar bunlardır; dilbilimciye gidecek liste bundan çıkar.
- **Ayrı alt alan: usûlü'l-kırâ'a** (bütün metne yayılan ses kuralları: imâle, idgâm-ı kebîr, hemzenin teshîli, medlerin miktarı, zamir
  sılası). Bunlar kelime kelime listelenmez; kural + râvî olarak bir kez kaydedilir. Ayet başına bayrağı şişirmemesi için ferşten ayrı tutulur.
- **Tarîk:** en-Neşr (Tayyibe) tarîkleri ana; Şâtıbiyye + Dürre tarîkleri ikincil. Ferş farkları iki tarîkte büyük ölçüde aynıdır, usûlde
  ayrışırlar (bellekten, doğrulanmadı) — bu yüzden her kayıt tarîkini taşır.
- Şâz kıraatler (on dışı) kapsam dışı; bir kaynak ayırmıyorsa kayıt `kapsam_disi` işaretlenir, silinmez.

## 2. Aday kaynaklar
Güvenilirlik: **A** = birincil klasik kaynak, tahkikli baskı · **B** = akademik ikincil derleme · **C** = dijital, üçüncü taraf ("resmî değil").

| # | Kaynak | Tür | Güven | Lisans / erişim | Biçim | Rol |
|---|---|---|---|---|---|---|
| K1 | İbnü'l-Cezerî, *en-Neşr fi'l-kırââti'l-aşr* — ferşu'l-hurûf bölümü (sûre sûre). Bilinen baskı: tsh. Ali Muhammed ed-Dabbâ', Kahire (Mustafa Muhammed matbaası), 2 cilt; sonraki ofset baskıları Dâru'l-Kütübi'l-İlmiyye, Beyrut (künye bellekten, doğrulanmadı). Daha yeni tahkikli baskılar var (künye **doğrulanmadı**; kullanıcı elindeki baskıyı bildirir). | basılı / taranmış PDF | **A** | Metin klasik (telif dışı); tahkik ve dizgi telifli olabilir → yalnız iç araştırma, depoya ve siteye konmaz | taranmış PDF (Arapça OCR zor) | **ana kaynak** (md. 85l "en-Neşr temelli") |
| K2 | *en-Neşr*'in sayfa numaralı dijital metni (ör. el-Mektebetü'ş-Şâmile ya da benzeri dijital kütüphane dökümü; basılı baskının cilt / sayfa numarasını taşıyanı) | dijital metin | **C** (resmî değil; dizgi hatası olabilir) | sitesine göre; iç araştırma | HTML / metin | K1'in **aranabilir kopyası**: kayıt dijital metinden çıkar, cilt / sayfa K1 taramasında gözle doğrulanır |
| K3 | Ahmed Muhtâr Ömer – Abdülâl Sâlim Mükrem, *Mu'cemü'l-kırââti'l-Kur'âniyye*, Kuveyt (ilk baskı 1980'ler, 8 cilt; künye bellekten, doğrulanmadı) | basılı / PDF | **B** | telifli; iç araştırma | taranmış PDF, kelime kelime tablo | **çapraz denetim** (örneklem) |
| K4 | Abdüllatîf el-Hatîb, *Mu'cemü'l-kırâ'ât*, Dımaşk, Dâru Sa'deddîn (2000 civarı, 11 cilt; künye bellekten, doğrulanmadı) | basılı / PDF | **B** | telifli | taranmış PDF | K3'ün yerine ya da ek çapraz denetim |
| K5 | Mushaf-kenarı on kıraat baskıları: Muhammed Kerîm Râcih, *el-Kırââtü'l-aşrü'l-mütevâtira min tarîkayi'ş-Şâtıbiyye ve'd-Dürre*, Medine, Dâru'l-Muhâcir (künye bellekten, doğrulanmadı) | basılı mushaf / PDF | **B** (Şâtıbiyye–Dürre tarîki; Neşr değil) | telifli | taranmış PDF, sayfa kenarı | ferş listesinin **eksiksizlik denetimi** (mushaf sayfasında farkı olan kelimeler işaretli) |
| K6 | Kral Fahd Kompleksi (KFGQPC) Hafs dışı rivayet metinleri (Verş, Kâlûn, Dûrî, Sûsî, Şu'be gibi; Kompleks bu rivayetlerin mushaflarını basmıştır; Unicode metin dosyalarının sitede bulunup bulunmadığı **doğrulanmadı** — Hafs dosyası "henüz yok" idi, md. 81) | resmî dijital metin (varsa) | **A** (yalnız kapsadığı rivayetler için) | Kompleks şartları | düz metin / yazı tipi | **otomatik tohum**: Hafs ile kelime hizalı fark → aday kayıt. Yalnız birkaç râvîyi kapsar; Neşr'in 20 râvîsinin yerini tutmaz |
| K7 | K6'nın GitHub'daki üçüncü taraf kopyaları (JSON / metin) | dijital | **C — resmî değil** | depoya göre | JSON | md. 81 gereği ana kaynak olamaz; yalnız K6 resmî dosyası yoksa ve kullanıcı onaylarsa "aday tohum, resmî değil" etiketiyle |
| K8 | Corpus Coranicum (Berlin-Brandenburg Akademisi) varyant okuyuşlar veritabanı (klasik kaynaklardan derlenmiş; erişim ve lisans **doğrulanmadı**; site ağdan kapalı) | akademik veritabanı | **B** | lisansı kullanıcı / site üzerinden doğrulanır | web / olası dışa aktarım | ikinci akademik tanık; dışa aktarım yoksa yalnız örneklem denetimi |

Notlar:
- **Tanzil yalnız Hafs taşır**; kıraat farkı kaynağı değildir. Morph (`veri/morph.txt`) da Hafs'tır.
- **Türkçe kaynaklar** (kıraat ilmi el kitapları, DİA "Kıraat" maddesi) genel bilgi verir, kelime düzeyi tam liste vermez (bilgime göre);
  ikincil not olarak kullanılabilir, bayrak kaynağı olmaz.
- **"Resmî değil" etiketi** K2, K7 ve kopya PDF'lerin hepsine konur. Taranmış PDF'nin kendisi de basılı baskının kopyasıdır; kayıtta
  baskı künyesi + cilt / sayfa verilir, PDF'nin SHA'sı ayrıca tutulur.

## 3. Önerilen yol (eğilim; karar kullanıcının)
1. **Ana:** K1 (en-Neşr ferşu'l-hurûf) — kayıtlar K2'nin aranabilir metninden çıkarılır, her kayıt K1 taramasında cilt / sayfa ile doğrulanır.
2. **Otomatik tohum (isteğe bağlı):** K6 resmî dosyaları varsa Hafs ile kelime hizalı karşılaştırma → aday listesi (yalnız konum + iki biçim,
   sıklık yok). Tohum, K1'de karşılığı bulunmadıkça bayrak olmaz.
3. **Çapraz denetim:** K3 ya da K4'ten tabakalı örneklem (sûre başına birkaç ferş maddesi; örneklem matematikçiden). Uyuşmazlık → `celiskili`,
   iki kaynak da kayıtta (seçim yapılmaz).
4. **Eksiksizlik:** K5'in sayfa kenarı işaretleriyle sûre sûre "K1'de var mı" denetimi (Şâtıbiyye–Dürre tarîki olduğu kayıtta belirtilir).
5. Denetçi bağımsız örneklem okur (`GEÇER` şartı). Tablo `tablolar/kiraat_bayrak.json` adıyla ancak kullanıcı onayıyla eklenir (Seviye 3).

## 4. Kullanıcının yüklemesi gereken dosyalar
| Öncelik | Dosya | Neden | Nereye |
|---|---|---|---|
| **zorunlu** | *en-Neşr*'in elinizdeki baskısının ferşu'l-hurûf ciltleri (PDF; kapak / künye sayfası dahil) | ana kaynak; sayfa doğrulaması | `/home/claude/dis_kaynak/kiraat/nesr_pdf/` |
| **zorunlu** | *en-Neşr*'in sayfa numaralı dijital metni (bulunduğu sitenin dökümü; metin / HTML / EPUB) | kayıtların aranabilir çıkarımı | `/home/claude/dis_kaynak/kiraat/nesr_metin/` |
| önerilir | K3 ya da K4 (*Mu'cem*) PDF — en azından birkaç cilt | çapraz denetim örneklemi | `/home/claude/dis_kaynak/kiraat/mucem/` |
| isteğe bağlı | K5 on kıraat kenar mushafı PDF | eksiksizlik denetimi | `/home/claude/dis_kaynak/kiraat/kenar_mushaf/` |
| isteğe bağlı | K6: qurancomplex.gov.sa geliştirici bölümünde Hafs dışı rivayet metinleri **varsa** (resmî sayfadan) | otomatik tohum | `/home/claude/dis_kaynak/kiraat/kfgqpc/` |
Her yüklemeyle birlikte: kaynağın adresi, indirme tarihi, baskı künyesi (kapak sayfası yeter). Arşiv dosyaları açılmadan önce ayrı boş dizine konur.

## 5. Bayrak alanının şeması (taslak; Evre 1 şema ön-kaydında kullanıcıya sunulur)
Tablo: `tablolar/kiraat_bayrak.json` (onaylanırsa). Bir kayıt = bir kelimede bir farklı okuyuş grubu.

| Alan | Tür | Zorunlu | Açıklama / örnek |
|---|---|---|---|
| `id` | str | evet | `KB-0001` |
| `ayet` | str | evet | `"1:4"` |
| `kelime_adresi` | {`morph`: "s:a:k", `token`: int} | evet | morph kelime no + düzeltilmiş tabanda (`metin_taban.metin(s,a,"ana")`) U+0020 token sırası; sözcük ayrımı farkında birden çok token |
| `hafs_bicim` | str | evet | düzeltilmiş ana tabandan **betikle** kopyalanır (elle yazılmaz), ör. مَٰلِكِ |
| `hafs_metin_sha` | str | evet | ayetin düzeltilmiş metninin SHA256'sı (taban değişirse kayıt yeniden denetlenir) |
| `farkli_okuyus` | str | evet | kaynaktaki biçim, harekeli, ör. مَلِكِ |
| `fark_turu` | enum | evet | `ferş-hareke` · `ferş-harf` · `ferş-sîga` · `ferş-sözcük-sınırı` · `usûl` |
| `okuyan` | liste | evet | râvî düzeyinde: ör. `["Nâfi'/Kâlûn","Nâfi'/Verş","İbn Kesîr/Bezzî", …]`; kaynak imam düzeyinde veriyorsa `["İbn Âmir"]` + `okuyan_duzeyi: "imam"` |
| `okuyan_duzeyi` | enum | evet | `ravi` · `imam` · `tarik` |
| `hafs_ile_okuyan` | liste | hayır | Hafs biçimini paylaşan öteki râvîler (kaynak veriyorsa) |
| `tarik` | enum | evet | `Neşr (Tayyibe)` · `Şâtıbiyye–Dürre` · `belirtilmemiş` |
| `rasm_uyumu` | enum | evet | `aynı rasm` · `bölgesel mushaf farkı` · `belirsiz` (rasm-2 ile betikle sınanır) |
| `kaynak` | liste | evet | her biri {`kod`: "K1", `baski`, `cilt`, `sayfa`, `satir_ya_da_bolum`, `dosya_sha256`} |
| `kaynak_turu` | enum | evet | `birincil` · `ikincil` · `dijital-resmi` · `dijital-resmi-degil` |
| `dogrulama` | enum | evet | `sayfada_dogrulandi` · `iki_kaynak_uyumlu` · `tek_kaynak` · `tohum_dogrulanmadi` · `celiskili` · `bellekten_dogrulanmadi` |
| `dilbilim_notu` | str | hayır | i'râb / kök değişiyor mu — **dilbilimci doldurur**; metin tarihçisi boş bırakır |
| `giren`, `tarih`, `md` | str | evet | kim, ne zaman, hangi karar maddesiyle |

Ayet düzeyi türetilmiş alan (Okuma 2 metin katmanı, `OKUMA2_PLAN_taslak.md` Evre 1): `kiraat_bayrak` ∈ {`yok`, `var`, `belirsiz`, `bilinmiyor`} (`bilinmiyor` md. 92a ile eklendi: listesi çıkarılmamış sûre) — `var` ancak en az bir
kaydın `dogrulama`'sı `sayfada_dogrulandi` ya da `iki_kaynak_uyumlu` ise; yalnız tohum / bellek kaydı varsa `belirsiz`; liste tamamlanmamış
sûrelerde `bilinmiyor` (md. 92a ile düzeltildi; önceki değer `belirsiz`) (yok demek için sûrenin ferşi kaynakta baştan sona okunmuş olmalı).
Usûl farkları ayrı tabloda (kural, râvî, kaynak); ayet bayrağını etkilemez.

## 6. Örnek kayıt (biçim gösterimi; içerik **bellekten, doğrulanmadı**)
`23:89` — Hafs لِلَّهِ (md. 85d: Tanzil 1.1 ve morph aynı) / farklı okuyuş ٱللَّهُ; okuyan: Ebû Amr ve Ya'kûb (bellekten);
`rasm_uyumu`: `bölgesel mushaf farkı` (Basra mushafında elifli yazım — bellekten); `dogrulama`: `bellekten_dogrulanmadi`. K1 gelince sayfa
ile doğrulanır; o zamana kadar ayet bayrağı `belirsiz`.

## 7. Sınırlar ve riskler
- Taranmış Arapça PDF'den otomatik OCR güvenilmez; çıkarım dijital metinden, doğrulama taramadan yapılır.
- Ferş listesi bir kaynağın seçimine bağlıdır (tarîk, râvî ayrıntısı); kaynaklar çelişirse seçim yapılmaz, iki kayıt tutulur.
- Kıraat bayrağı **önceki bilgi**dir, ölçüm değildir; bir örüntünün kanıtı olarak kullanılmaz. Bayrağa dayanan bir ölçü ancak ön-kayıtla girer.
- Körlük: bayrak metin katmanıdır, ilk okumanın kaydı değildir; okuyucu bayrağı görmez, bayrak okumadan sonra kuralla birleştirilir; liste olmayan sûrelerde `bilinmiyor` (md. 92a ile düzeltildi; önceki metin: "kör okuyucuya verilebilir (md. 85e kuralıyla uyumlu; şema turunda sorulur)").
- Bayrak ile aday havuzu kesişimi (rol görevi 3) liste tamamlandıktan sonra yalnız konum eşleşmesi olarak çıkarılır; sıklık yok.

## 8. Kullanıcıya sorular (Seviye 3, dış kaynak)
1. Ana kaynak: (a) en-Neşr basılı / PDF + sayfa numaralı dijital metin (eğilim) · (b) yalnız *Mu'cem* (K3 / K4) · (c) K6 resmî rivayet metinleri, yoksa liste ertelensin.
2. Üçüncü taraf dijital metin (K2, K7) "resmî değil" etiketiyle çıkarım aracı olarak kullanılabilir mi: (a) yalnız K2 (sayfası taramayla doğrulanmak şartıyla) · (b) K2 ve K7 · (c) hiçbiri.
3. Elinizde hangi baskı var / hangisini indirebilirsiniz (künye sayfası yeter).

## 9. Yüklenen dosyalar (2026-12-08; md. 87b uygulaması, kayıt)
Kullanıcı sohbete iki PDF yükledi (kaynak, kullanıcının sözüyle: "bu dosyalar ketabonline dan indirildi kitap 2878"; indirme tarihi 2026-12-08). Not: ketabonline sayfası nüshayı "كتاب نصي" (metin) diye etiketliyor, ama indirilen PDF'ler taranmış görüntü; metin yalnız sitenin çevrimiçi okuyucusunda. Dosyalar depo dışına kopyalandı (`/home/claude/dis_kaynak/kiraat/nesr_metin/`, salt okunur), depoya konmadı.
| Dosya | SHA256 | Sayfa | Künye (kapak / içerikten) |
|---|---|---|---|
| `nesr_cilt1.pdf` | `2046457c0ac5b43753faef1e485c19008675f875174f7def4efd5663381688f1` | 510 | en-Neşr c. 1; PDF künyesi "النشر فى القراءات العشر - ج 1", Adobe Acrobat 7.0 Image Conversion (2009). Kapak sayfası yok, PDF s. 1 = metin s. 1. Son sayfalar ricâl fihristi (s. 505–510). |
| `nesr_cilt2.pdf` | `bc28da0bc0005463ac8efbd9dbc38e16efeec2cb36f549a476f65f79be90ff9c` | 475 | Kapak: "أشرف على تصحيحه ومراجعته للمرة الأخيرة … علي محمد الضباع", Dâru'l-Kütübi'l-İlmiyye, Beyrut (ed-Dabbâ' baskısının DKİ ofseti); fihrist s. 471–475. |
- **Tür:** taranmış görüntü (metin katmanı yok; `pdftotext` boş). Yani bu iki dosya **K1** (basılı baskının taraması) rolündedir; **K2** (sayfa numaralı aranabilir dijital metin) hâlâ yok.
- **Sayfa eşlemesi:** iki ciltte de PDF sayfa no = basılı sayfa no (c. 2 s. 474 başlığında ٤٧٤; c. 1 s. 2 başlığında ٢).
- **Ferşu'l-hurûf:** c. 2 s. 206 "باب فرش الحروف"; Bakara 210 … Mü'minûn 328 … Saffât 356 … "ومن سورة الأعلى إلى آخر القرآن" 399; tekbîr bâbı 405 (c. 2 fihristinden).
- **Doğrulama örneği (§6 kaydı):** 23:87 / 23:89 — c. 2 s. 329: "سيقولون لله، سيقولون لله الأخيرين فقرأ البصريان بإثبات ألف الوصل قبل اللام فيهما ورفع الهاء من الجلالتين
  وكذلك رسماً في المصاحف البصرية … وقرأ الباقون (لله) بغير ألف وخفض الهاء وكذا رسماً في مصاحف الحجاز والشام والعراق". Basrîyân = Ebû Amr ve Ya'kûb; §6'daki bellekten kayıt
  sayfada **doğrulandı** (yönetici gözle okudu; kayıt tablosu henüz açılmadı).
- **Eksik:** K2 dijital metin (ketabonline 2878 ya da Şâmile 22642, aynı ed-Dabbâ' baskısı, "ترقيم الكتاب موافق للمطبوع"). Gelince kayıtlar ondan çıkarılır, bu taramalarla sayfa doğrulanır.
