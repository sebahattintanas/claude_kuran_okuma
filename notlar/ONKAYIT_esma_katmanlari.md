# ÖN-KAYIT — Esmâ katmanlarına göre dikey sınıflandırma

**Durum:** TASLAK. Ölçüm yapılmadı. *(Bu satır dondurma öncesinden kalmadır. Güncel durum, 2026-12-05: donduruldu (§9); H1-H4 tek koşuyla yapıldı — sonuç §8.15 ve §8.15a.)*
**Yazıldığı an:** okuma 2.325 / 6.236 ayet (%37,3), Secde (32) tamam.
**Uygulama zamanı:** Tam okuma bittikten sonra. Tur sonu toplu testle birlikte yapılır.
**Dondurma:** İlk çalıştırmada repo commit hash'i ve `esma_listesi.json` SHA-256'sı bu dosyanın sonuna yazılır. O andan sonra tanım, eşik ve hipotez değişmez. Her değişiklik §8'e sapma olarak kaydedilir.

---

## 1. Soru

Kur'an ayetleri ve sureleri, ilâhî isim katmanlarına göre rastlantıdan ayırt edilebilir bir yapıda mı sınıflanıyor?

Burada "esmâ katmanı" üç eksenden oluşur:
- **İsim katmanı:** Ayette hangi ilâhî isimlerin geçtiği.
- **Mühür tonu:** Ayet sonundaki esmâ çiftinin tonu.
- **Mesafe bandı:** Ayetteki kavramların Allah lafzına uzaklığı.

## 2. Önceki bilgi ve kaynağı

Bu bulgular sınıflandırmayı motive ediyor. Ancak **hipotez olarak yeniden test edilmezler**, çünkü aynı korpustan türetildiler ve yeniden test etmek döngüsel olur.

| Bulgu | Kaynak | Nasıl bulundu |
|---|---|---|
| Rab 0/980 mutlak geçiş; Allah tarafı ve Rab tarafı kavram kümeleri | `bulgu_rab_allah.json` | ararken bulundu |
| 35 kavramın Allah-mesafesi gradyanı | `bulgu_allah_gradyan.json` | ararken bulundu; düz null ile |
| Tâhâ'nın A/R oranı 0,22; A'râf'ın Rab-baskın olması; Nûr'un sıfır-Rab olması | okuma | okurken fark edildi |
| Esmâ dağılımı 21 cemâl / 4 denge / 2 celâl | `varlik_katalog.json` | geleneksel liste etiketi |

**Yasak:** Allah tarafı ve Rab tarafı kavram listeleri bu çalışmada bağımlı değişken olarak kullanılmaz.

## 3. Veri ve temizlik

- **Kaynak:** `morph.txt` (LEM alanı) ve `defter.json`.
- **Kirli alanlar kullanılmaz:** `kuran_veri.json` içindeki `harf`, `fHz`, `sesli`, `ebced`, `mod19` ve `bits` alanları besmele kirlenmesi taşıyor. Uzunluk ölçüsü olarak `mora` ve `ar_saf` kullanılır.
- **Nakarat:** Ana analiz `nakarat3` (onarım 17, aday 942 — 3 kelimelik lemma dizisi) ile tekilleştirilmiş veri üzerinde yapılır. `nakarat2` ile tekilleştirilmiş sonuç ve tekilleştirilmemiş sonuç iki ayrı duyarlılık kolu olarak raporlanır. *(Dondurma öncesi karar D1, 2026-09-28.)* Gerekçe: Rahmân'daki nakarat ve Şuarâ'daki "Rab + azîz-rahîm" nakaratı, isim katmanını ve mühür tonunu tek başına şişirebilir.
- **Besmele:** Ayet sayılmayan besmeleler hariç tutulur. Fâtiha 1:1 dahil edilir ve ayrıca işaretlenir.

## 4. Operasyonel tanımlar

### 4.1 Eksen A — İsim katmanı (ayet düzeyi)

Her ayet için üç ikili bayrak tanımlanır:

- **`a`:** Ayette `LEM` değeri Allah lafzı olan en az bir token var. "Allâhümme" ayrı bir lemma olarak sayılır ve ayrıca raporlanır.
- **`r`:** Ayette `LEM` değeri Rab olan en az bir token var. Aynı kökten gelen diğer lemmalar (rabbânî, rabâib, ribbiyyûn) sayılmaz.
- **`e`:** Ayette §4.2'deki doğrulanmış esmâ setinden en az bir lemma var.

Bu bayraklardan beş sınıf türetilir:
- **A:** yalnız `a`
- **R:** yalnız `r`
- **AR:** `a` ve `r` birlikte
- **E:** `e` var, `a` ve `r` yok
- **0:** hiçbiri yok

Bu tanımda `e` bayrağı sınıfı yalnızca A ya da R olmadığında belirler. `e` ayrıca ortogonal bir değişken olarak da raporlanır.

**Ölü etiket koruması:** Her lemma etiketinin korpusta en az bir eşleşme vermesi `assert` ile zorunlu tutulur. Gerekçe: yanlış yazılmış bir etiket hata vermez, sadece hiç eşleşmez. Bu hata daha önce `ريح` ve `زتن` köklerinde yaşandı.

### 4.2 Doğrulanmış esmâ seti

- **Başlangıç:** Dondurulmuş `esma_listesi.json`.
- **Doğrulama:** Her girdinin `morph.txt` içinde bir LEM karşılığı olmalı. Anahtarlar NFC normalizasyonuyla korpustan kopyalanır, elle yazılmaz.
- **Eşleşmeyen girdi:** Setten düşer ve listelenir. Tahminle düzeltilmez. **Tek istisna (D2):** yazım farkından eşleşmeyen iki girdi, girdi bazında ve yalnız isim (N) konumunda, `esma_kayit.py` içindeki eşleme tablosuyla korpus lemmasına bağlanır: `هادٍ` → `هاد` (tenvin; ACT_PCPL, 7 ayet) ve `حَىّ` → `حَيّ` (ى/ي harf farkı; 24 ayet). Aynı iskeletteki fiiller (`هادُ` 'Yahudi oldular', `حَيَّ` 'selamladı') açıkça dışarıdadır. Genel hareke/tenvin normalizasyonu YAPILMAZ. `esma_listesi.json` ve SHA'sı değişmez.
- **Kapsam sınırı:** Aynı lemma ilâhî isim olmayan bağlamda da geçebilir (mü'min = inananlar, âhir = âhiret günü, kebîr = lânetin sıfatı). Bu nedenle `e` bayrağı yalnız göndergesi Allah olan konumlarda verilir. **Üç sürüm tutulur (D4):**
  - **`e_suzgec` — ANA TANIM.** Morfoloji ve sözdiziminden otomatik konum süzgeci. Bir esmâ tokeni şu konumlardan birindeyse ilâhî sayılır: (i) öznesi Allah lafzı ya da O'na dönen zamir olan kâne / inne cümlesinin haberi; (ii) kefâ bi-llâhi kalıbında temyiz; (iii) Allah lafzının ya da O'na dönen zamirin sıfatı / bedeli; (iv) nidâ ya da isnatla doğrudan Allah'a verilen ad. Olumsuzlanan 'Allah'tan başka' birine verilen sıfat, başka bir ismin sıfatı ve insan göndergeli kullanım sayılmaz. Süzgeç kodu, araç dondurması gereği **tam okuma bittikten sonra** yazılır.
  - **`e_el` — geliştirme ve doğrulama referansı; süzgeç eşiği geçemezse YEDEK ANA TANIM.** Okuyucu kararı, yukarıdaki kuralın elle uygulanması; `esma_el.py` içinde konum anahtarıyla. Okuma boyunca toplanan kararlar süzgecin **geliştirme kümesi**dir. Okuma bitince, testlerden hemen önce, daha önce okunan sûrelerdeki (1, 9-32, 2:1-20) 794 token için yapılacak geriye dönük karar turu süzgecin görmediği **doğrulama kümesi**dir.
  - **`e_oto` — üst sınır, duyarlılık kolu.** Lemma eşleşmesi, konum bakılmaz.
  - **Kabul eşiği (kullanıcı onayı 2026-09-28):** süzgeç, doğrulama kümesinde `e_el`'e karşı **üç koşulun üçünü birden** sağlarsa ana tanım olur: (1) token düzeyinde Cohen κ ≥ **0,80**; (2) ilâhî sınıfında duyarlılık ≥ **0,90** ve kesinlik ≥ **0,90**; (3) ayet düzeyinde §4.3 mühür bayrağında uyum ≥ **0,90**. Doğrulama **tek koşudur**; sonrasında süzgeç değiştirilmez, eşik gevşetilmez. Geçemezse `e_el` ana tanım olur, süzgeç yalnız raporlanır. Her durumda karışıklık matrisi ve uyuşmayan tokenlerin listesi yayımlanır.

### 4.3 Eksen B — Mühür tonu (ayet düzeyi)

- **Mühür:** Ayetin son üç içerik lemmasında (N, ADJ ya da PN) §4.2'nin ana tanımına (`e_suzgec`) göre ilâhî sayılan en az bir esmâ tokeni bulunması. Çift mühür, ton ve A/R/E/0 sınıfı da aynı ana tanımdan türetilir; `e_el` ve `e_oto` sürümleri ayrıca hesaplanır (D4). Tanım token düzeyinde değil lemma düzeyindedir, çünkü token düzeyindeki bayrağın iki vakada çalışmadığı görüldü.
- **Çift mühür:** Son üç içerik lemmasından ikisinin esmâ olması.
- **Ton (D3):** Ön-kaydın kendi tablosu `tablolar/esma_ton.json`'dan: 72 lemmanın her biri için cemâl, denge, celâl ya da **belirsiz**, tek satırlık gerekçeyle. Tablo §4.3.1 ölçütünün mekanik uygulamasıdır. `varlik_katalog.json` kullanılmaz ve değiştirilmez. Mühür tonunun hesabı: mühür lemmalarının tonlarından gerçek tonlar (cemâl/denge/celâl) ayrılır; birden çok farklı gerçek ton → **karma**; tek gerçek ton → o ton; gerçek ton yoksa ve üyelerden biri belirsizse → **belirsiz**; hiçbiri yoksa → **eksik**. Gerçek tonun yanında belirsiz ya da eksik bir üye varsa **`ton_kismi`** işareti konur. H2 ana analizinde belirsiz ve eksik tonlu mühürler dışarıda kalır; duyarlılık kolunda belirsiz 'denge'ye katılır. azîm listede olmadığı için tabloya girmez (bilinen eksik).

#### 4.3.1 Ton ölçütü (kullanıcı onayı 2026-09-28)

1. **Birim lemmadır, ayet bağlamı değil.** Ton, ismin sözlük anlamının ana bileşeninden belirlenir.
2. **cemâl:** anlamın merkezinde kula yönelen iyilik — rahmet, bağış, lütuf, koruma, yakınlık, kabul.
   **celâl:** anlamın merkezinde güç ve üstünlük — kudret, üstün gelme, zorlama, azamet, büyüklük, hesaba çekme, egemenlik.
   **denge:** iyilik ya da güç merkezde değil — bilgi, algı, yaratma, varlık/zât, zaman, kapsama.
3. **Eşitlik kuralı:** iki bileşen eşit ağırlıktaysa ya da ana bileşen belirsizse **belirsiz** (kullanıcı değişikliği; taslakta 'denge' idi). Tahminle sınıf verilmez.
4. **Kaynak sırası:** kök anlamı, sonra Kur'an'daki baskın kullanım. Ayet sayımı yapılmaz.
5. Katalogla karşılaştırma tablo bittikten sonra yalnız rapor olarak yapılabilir; tabloyu değiştirmez.

**Uygulama sonucu:** `tablolar/esma_ton.json` (`esma_ton_kur.py`) — cemâl 23 · denge 28 · celâl 14 · belirsiz 7 (hakîm, latîf, mevlâ, selâm, müheymin, fettâh, mukît). SHA-256 başlangıcı: `1e01912d59e48990`.
- **Uyarı:** Ton etiketi geleneksel sınıflandırmaya dayanır. Bu yüzden ton dağılımının kendisi (örneğin "cemâl-baskın") **hipotez değildir**. Yalnızca tonun başka, bağımsız ölçülen değişkenlerle ilişkisi test edilir.

### 4.4 Eksen C — Mesafe bandı (ayet düzeyi)

**Kapı koşulu:** Önce 35 kavramlık gradyan, pozisyon-eşli null ile yeniden test edilir (aday 435'in borcu). Yalnızca bu testte anlamlı kalan kavramlar bant hesabına girer.

**Kavram bandı:** Pozisyon-eşli testte elde edilen medyan kelime-mesafesine göre belirlenir:
- **merkez:** ≤ 5
- **orta:** 6–20
- **çeper:** > 20

Bu eşikler şimdi sabitlenir. Yeni medyanlar bir kavramı bant değiştirirse bu durum raporlanır, ama eşikler değişmez.

**Ayet bandı:** Ayetteki anlamlı kavram tokenlarının bantlarının çoğunluğu alınır. Eşitlikte daha merkezde olan bant seçilir. Anlamlı kavram içermeyen ayet "bantsız" sayılır.

### 4.5 Sure profili

Her sure için şu değerler hesaplanır:
- A, R, AR, E ve 0 sınıflarının payları
- Mühürlü ayet payı ve ton dağılımı
- Merkez, orta ve çeper bant payları

Her değer, Laplace +1 düzeltmesiyle bir log-oran olarak ifade edilir. Tek ayetli ya da 5 ayetten kısa sureler profile girer, ama H4 kümelemesinde ağırlığı ayet sayısıyla sınırlanır.

## 5. Doğrulayıcı hipotezler

Doğrulayıcı hipotezler dört tanedir, daha fazlası yoktur. Bunların dışındaki her gözlem keşifsel olarak etiketlenir.

**H1 — Sure düzeyinde isim ayrışması**
- **Hipotez:** R payının sureler arasındaki yayılımı, ayet uzunluğu ve sure içi konum sabit tutulduğunda rastlantıdan büyüktür.
- **Null:** A, R, AR, E ve 0 etiketleri, aynı mora bandı ve aynı konum üçte-birliği (baş, orta, son) içinde sureler arasında karıştırılır. 10.000 permütasyon yapılır.
- **İstatistik:** Sure R paylarının ayet sayısıyla ağırlıklandırılmış varyansı.

**H2 — Mühür tonu ile isim katmanı ilişkisi**
- **Hipotez:** Celâl ve denge tonlu mühürler A sınıfında, cemâl tonlu mühürler R sınıfında rastlantıdan sık görülür.
- **Null:** Ton etiketleri sure içinde karıştırılır. 10.000 permütasyon yapılır.
- **İstatistik:** Mühürlü ayetlerde ton × sınıf (A ve R) tablosunun log-odds oranı.
- **Not:** Celâl sayısı küçük olabilir (listede 2 isim var). Hücre sayısı 5'in altında kalırsa, önceden sabitlenmiş kural olarak celâl ve denge birleştirilir.

**H3 — Mühür ve mesafe bandı**
- **Hipotez:** Mühürlü ayetlerin bant dağılımı, mühürsüz ayetlere göre merkeze kaymıştır.
- **Null:** Mühür bayrağı aynı mora bandı ve aynı a/r durumu içinde karıştırılır. 10.000 permütasyon yapılır.
- **İstatistik:** Merkez payı farkı.
- **Koşul:** Yalnızca §4.4'teki kapı açılırsa test edilir. Kapı açılmazsa H3 "test edilemedi" olarak raporlanır, düşürülmez.

**H4 — Sınıflandırmanın varlığı**
- **Hipotez:** Sure profilleri, rastlantıdan daha belirgin bir küme yapısı gösterir.
- **Yöntem:** Profil vektörleri standartlaştırılır. k = 2…6 için hiyerarşik kümeleme (Ward) uygulanır. En iyi k, siluet skoruna göre seçilir.
- **Null:** Ayet etiketleri H1'deki gibi tabakalı karıştırılır, profiller yeniden hesaplanır ve aynı k-seçim süreci uygulanır. 1.000 permütasyon yapılır.
- **İstatistik:** En iyi siluet skoru. Seçim sürecinin kendisi de null içinde tekrarlandığı için bu skor "k seçme serbestliği" açısından düzeltilmiş olur.
- **Olumlu sonucun anlamı:** Olumlu sonuç yalnızca "yapı var" demektir. Kümelere ad verme işi (yorum) ölçümden ayrı, ◇ düzeyinde yapılır.

## 6. Karar kuralları

- **Anlamlılık:** Bu ön-kaydın dört testi, tur sonu toplu testin Bonferroni paydasına eklenir. Yerel raporlamada tabanı α = 0,05 / 4 = 0,0125 alınır. Ancak nihai hüküm, global paydaya göre verilir.
- **Etki büyüklüğü:** Her test için p değerinin yanında etki büyüklüğü ve %95 permütasyon aralığı raporlanır.
- **Null sonuçlar:** Olumlu sonuçlarla aynı ayrıntıda yazılır.
- **Duyarlılık:** Şu kollardan herhangi birinde sonuç yön değiştirirse bulgu "kırılgan" olarak etiketlenir: nakaratlı veri · `nakarat2` ile tekilleştirme · `e_el` · `e_oto` (üst sınır).

## 7. Bu ön-kaydın yapmadığı şeyler

- Esmânın cemâl/celâl sınıflandırmasını doğrulamaz. Bu etiketi yalnızca girdi olarak kullanır.
- Mekkî/Medenî ayrımı gibi geleneksel etiketleri değişken olarak almaz.
- Okuma sırasında fark edilen "şu isimle gelen ayetler şöyledir" türü iddiaları test etmez. Bu iddialar ayrı adaylar olarak KAPATILAMAZ statüsünde kalır.
- Araç geliştirmesi yapmaz. Gereken kod, okuma bittikten sonra ve dondurma kararına uygun olarak yazılır.

## 8. Sapmalar

*(Dondurmadan sonra yapılan her değişiklik buraya tarih, gerekçe ve etki bilgisiyle yazılır.)*

### 8.0 Dondurma öncesi karar günlüğü (2026-09-28, kullanıcı kararı)

Hiçbir H testi koşulmadan verildi. Karar sırasında görülen tek veri sûre 33'ün KAYDI (aday 996); bu bulaşma riski burada açıkça yazılır.

- **D1 — nakarat:** ana `nakarat3`, duyarlılık `nakarat2`. Gerekçe: `nakarat2` onarılmamış, bilinen yanlış pozitifi var (10:2 ↔ 10:76); okuma `nakarat3` ile koşuluyor. §3'te işlendi.
- **D2 — Hâdî / Hayy:** girdi bazında düzeltme, yalnız isim (N), eşleme tablosu; genel normalizasyon yok. Gerekçe: iki girdinin eşleşmeme nedeni farklı (tenvin; ى/ي harfi) ve aynı iskelette fiiller var (`هادُ` 11, `حَيَّ` 4). Düşürme el-Hayy'ı setten çıkarırdı. §4.2'de işlendi.
- **D3 — ton:** ön-kaydın kendi 72 lemmalık tablosu, önce yazılıp onaylanan ölçüte göre; katalog kullanılmaz. Gerekçe: katalog 72 lemmanın yalnız 26'sını kapsıyor ve 26'nın 21'i cemâl (azîz, kadîr, kebîr, alîm dahil) — H2 ekseni neredeyse tek değerli. §4.3'te işlendi. Ölçüt onaylandı (eşitlikte 'belirsiz'); tablo kuruldu, SHA §4.3.1'de.
- **D4 — esmâ bayrağı:** ana tanım otomatik konum süzgeci (`e_suzgec`); `e_el` geliştirme/doğrulama referansı ve yedek ana tanım; `e_oto` duyarlılık. Geriye dönük `e_el` turu tam okuma bitince, testlerden hemen önce. Gerekçe: sûre 33'te `e_oto` ile §4.3 mühürlerinin 12/32'si yanlış, E sınıfı 6'ya karşı 1. §4.2 ve §4.3'te işlendi. Kabul eşiği onaylandı (κ ≥ 0,80 · recall ve precision ≥ 0,90 · mühür uyumu ≥ 0,90).
- **D5 — kök glossu:** 6 kök (نور بلو ولي حيي دور سدد) şimdi düzeltildi, eski gloss `tablolar/kok_gloss_duzeltme.json`'da, yamalanan ayet kayıtlarında `_gloss_duzeltildi` damgası (`yama_gloss_duzeltme_987.py`). 1112 kökün sistematik taraması borç (P1). Ölçüm etkisi yok.

### 8.1 Commit alanı dolduruldu (sûre 34 oturumu başı)

- §9'daki boş commit alanı, depoda bu dosyayı içeren son commit'in kimliğiyle dolduruldu (`git log -- notlar/ONKAYIT_esma_katmanlari.md`). Dondurma sonrası ilk ve tek izinli dokunuş. Tanım, küme, eşik ya da hipotezlerde değişiklik YOK. `esma_listesi.json` ve `esma_ton.json` SHA-256 değerleri yeniden hesaplandı, §9 ile aynı.

### 8.2 Sıra sapması — el turu süzgeçten önce yapıldı (2026-12-04, kullanıcı onayı)

- **Ne oldu:** `ONKAYIT_435_ek.md` §6 sırayı "süzgeç → geriye dönük e_el turu → süzgeç doğrulaması" olarak verir. Geriye dönük el turu (sûre 1, 9-32) edim ek ön-kaydının sınaması için süzgeç yazılmadan ÖNCE yapıldı (`yamalar/esma_dogrulama/`, commit cedc630 / 88ef883).
- **Etki:** süzgeci yazacak olan, doğrulama kümesinin kararlarını görmüş durumdadır; §4.2'deki "süzgecin görmediği küme" koşulu zayıflamıştır. Geri alınamaz.
- **Önlem:** süzgeç yalnız §4.2'nin dört konum kuralından ve geliştirme kümesinden (sûre 2:21-8, 33-114) yazılır; doğrulama kararları dosyası süzgeç kodu SHA ile dondurulana kadar açılmaz ve kayıt dosyalarına işlenmez. 2:1-20'nin okuma sırasında verilmiş 6 kararı doğrulama kümesine aittir, geliştirme verisinden çıkarılır. Doğrulama yine tek koşudur; eşikler değişmez.
- **Raporlama:** doğrulama sonucu bu sapmaya atıfla, "kör değil" notuyla yayımlanır.

### 8.3 Doğrulama kümesi boyutu — 794 değil 755 (2026-12-04, kullanıcı onayı)

- §4.2 doğrulama kümesini "794 token" diye anar. `esma_kayit.py` sayım kuralıyla (yalnız N, 72 lemma, D2 eşlemesi) bugünkü sayım: sûre 1 ve 9-32 için **749**, 2:1-20 için **6**, toplam **755**.
- 39 tokenlik farkın kaynağı **açıklanamadı**; 794'ün hesabı dondurma günü kayda geçmemiş. Tahminle uzlaştırılmadı.
- Esas alınan: **755**. Tanım, eşik ve hipotezlerde değişiklik yok.

### 8.4 Süzgeç donduruldu (2026-12-04, kullanıcı onayı "1 tamam")

- `betikler/esma_suzgec.py` SHA-256: `34cf557dc296ec96a6bf7cef69e37874d9012aafbf25a75d1394330c33d8bc65`
- `betikler/esma_suzgec_dogrulama.py` SHA-256: `e58e0fbdbd600050d6f457b4cb7cad54153889aa511aaa7429f31f3bb485276a`
- Süzgeç yalnız morfolojiye bakar (sözdizimi ağacı yok); yalnız geliştirme kümesiyle (sûre 2:21-8, 33-114; 1387 token) yazıldı. Geliştirme kümesinde: κ 0,909 · duyarlılık 0,945 · kesinlik 0,965 · mühür uyumu (dar payda) 0,962. Bu rakamlar ayar kümesindendir, kabul ölçüsü DEĞİLDİR.
- Bilinen kör noktalar (geliştirme kümesinde görülen): azamet çoğulu çoğul diye dışlanır; insan göndergeli 'huve' ilâhî sayılır; cümle ortasındaki muzâf esmâ kaçar. Düzeltilmedi (aşırı uyum riski).
- Bu satırdan sonra süzgeç değişmez. Doğrulama tek koşudur.

### 8.5 Mühür uyumunun paydası (2026-12-04, kullanıcı kararı "dar paydayı esas almak")

- §4.2 kabul eşiğinin (3) koşulu paydayı tanımlamıyordu. **Esas payda:** son üç içerik lemmasında en az bir esmâ seti lemması bulunan ayetler. Tüm ayetler üzerinden uyum yalnız raporlanır (esmâsız ayetler uyumu kendiliğinden yükseltir).
- Karar doğrulama koşusundan ÖNCE verildi; eşik (0,90) değişmedi.

### 8.6 Doğrulama kümesi boyutu düzeltmesi — 755 değil 810; 55 eksik el kararı (2026-12-04)

- §8.3'teki 755 sayımı YANLIŞTI: 749 karar, eski defter kayıtlarındaki `esma` alanından listelenmişti; bu alan sûre 9-32'de D2 eşlemesinden (Hayy, Hâdî) ve bazı lemmalardan önceki sürümle yazılmıştı. Ön-kaydın kendi sayım kuralıyla (yalnız N, 72 lemma, D2) sûre 1 ve 9-32'de **804**, 2:1-20'de 6, toplam **810** token var. (Ön-kayıttaki 794 ile fark 16; açıklanamadı.)
- Eksik 55 token: evvel 33, hayy 12, hâd 4, melik 3, alîm 1, mütekebbir 1, kayyûm 1.
- **Koşu sırası:** dondurulmuş doğrulama betiği ilk çağrıda, hiçbir karşılaştırma yapmadan, token kümesi bütünlük denetiminde (`assert`) durdu; sonuç üretilmedi, görülmedi. 55 tokenin el kararı bundan SONRA, süzgecin bu tokenlardaki çıktısına bakılmadan verildi (`yamalar/esma_dogrulama/elle_ek55.txt`; ilâhî 5, değil 50). Sonra betik değiştirilmeden bir kez koşuldu.
- Bu 55 karar, öteki 749'un aksine süzgeç dondurulduktan sonra verildi; kararı veren süzgecin kurallarını biliyordu. Kayda geçer.

### 8.7 Doğrulama sonucu — süzgeç eşiği GEÇEMEDİ; ana tanım `e_el` (2026-12-04, tek koşu)

| ölçü | sonuç | eşik | |
|---|---|---|---|
| token κ | 0,805 | 0,80 | geçti |
| ilâhî duyarlılık | **0,868** | 0,90 | **kaldı** |
| ilâhî kesinlik | 0,907 | 0,90 | geçti |
| mühür uyumu (dar payda, 509 ayet) | 0,906 | 0,90 | geçti |

- n = 810: el ilâhî + süzgeç ilâhî 303 · el ilâhî + süzgeç değil 46 · el değil + süzgeç ilâhî 31 · ikisi değil 430. Geniş paydada mühür uyumu 2277/2325 = 0,979 (yalnız rapor).
- §4.2 kuralı gereği üç koşulun üçü birden sağlanmadı → **`e_el` ana tanımdır**; `e_suzgec` yalnız raporlanır ve §6 duyarlılık kollarına `e_suzgec` eklenir. Süzgeç değiştirilmez, koşu yinelenmez.
- Karışıklık matrisi ve uyuşmayan 77 token: `ciktilar/esma_suzgec_dogrulama.json` (geliştirme kümesi: `esma_suzgec_gelistirme.json`).
- Not: doğrulama kör değildi (§8.2).

### 8.8 `e_el` bütün korpusta tamamlandı (2026-12-04)

- 804 geriye dönük karar `betikler/esma_el.py`'ye işlendi (`yamalar/esma_el_geriye_donuk_1_9_32.txt`); `esma_kayit.py` sûre 1 ve 9-32 için koşuldu. `tablolar/esma_kayit.json`: **6236 ayet · 2203 esmâ tokeni · ilâhî 1063 · değil 1140 · kararsız 0**.
- **Okuma döneminden eksik 6 karar bulundu** (4:17:19, 4:17:20, 4:39:15, 4:109:18, 8:40:8, 8:40:10): geliştirme kümesinde karar girilmemiş, `e_el` = ? kalmıştı. Emsalle karara bağlandı (`yamalar/esma_el_eksik6.txt`; ilâhî 5, değil 1). Bu 6 token §8.4'teki geliştirme rakamlarına (1387 token) dahil DEĞİLDİ; doğrulama kümesinde de değildir, §8.7 sonucunu etkilemez.
- Sayım mutabakatı: geliştirme 1387 + 6 = 1393 · doğrulama 804 + 6 (2:1-20) = 810 · toplam 2203.
- H1-H4 koşulmadı.

### 8.9 Bağımsız denetim (2026-12-04, HEAD 9e7de13 üzerinde; kullanıcı talimatı) — kayda geçen düzeltme ve açıklamalar

Tam rapor: `notlar/DENETIM_esma_suzgec_2026-12-04.md`. Kritik bulgu yok; §8.7 sayıları bağımsız olarak aynen üretildi; hüküm sınanan her senaryoda aynı.

- **Açıklama (denetim 6a) — el kararlarının kaynağı:** 804 geriye dönük kararın **345'i (%43) tek tek elle değil, `yamalar/esma_dogrulama/karar.py` içindeki mekanik kuralla** (lemma temelli dışlama, lafza bitişiklik) üretildi; 459'u elle. Bu §8.2 / §8.6-8.8'de yazılmamıştı. Alt küme uyumu: mekanik 345 token κ 0,852 · elle 404 token (ek 55 hariç) **κ 0,777**. Yani §8.7'deki κ'nın 0,80'i geçmesi mekanik kısma bağlıdır; duyarlılık her alt kümede 0,90'ın altında, hüküm değişmez. `e_el` ana tanım olduğu için 345 mekanik kararın gözden geçirilmesi açık iştir.
- **Düzeltme (denetim 10) — 794:** §8.3 ve §8.6'daki "fark açıklanamadı" ifadesi düzeltilir: 794 = 810 − 16; 16, D2 eşlemeli iki lemmanın (hayy 12, hâd 4) doğrulama kümesindeki tokenleridir. 794, D2 uygulanmadan 70 lemmayla yapılmış sayımla aritmetik olarak tam örtüşür (o günkü hesabın kaydı yok).
- **Ek kör nokta (denetim 3b):** süzgeç harf-i cerli her adı dışlar ('bi'r-rahmân', 'li'l-hayyi'l-kayyûm'); 46 yanlış negatifin en büyük kümesi. §8.4 listesinde yoktu. Süzgeç ayrıca §4.2'yi genişletir (Rab çapa sayılır; 3. tekil ve inne'ye bitişik 1./2. şahıs zamiri gönderge denetimi olmadan ilâhî; belirlilik ilâhîliğin vekili). Duyarlılık kolu raporlanırken bu notla verilir.
- **Uyarı (denetim 8):** `esma_kayit.json`'daki `muhur` / `cift` / `ton` alanları lemma temellidir (`e_oto`); `muhur=True` 1336 ayetin 700'ünde `e_el`'e göre mühür yoktur. H2 / H3 betikleri bu alanları doğrudan KULLANMAZ; mühür ana tanımdan (`e_el`) yeniden hesaplanır.
- **Doğrulanamayan (denetim 6b):** "55 karar süzgeç çıktısına bakılmadan verildi" ve "payda kararı koşudan önce" iddiaları yalnız beyana dayanır; commit zamanları (dondurma → sonuç 71 sn) bağımsız kanıt olamaz. 55 token çıkarılınca: κ 0,815 · duyarlılık 0,875 · kesinlik 0,921 · mühür 0,904 — hüküm aynı.
- **Tartışmalı el kararları:** 25:59:17, 12:76:33 (kullanıcı kararıyla 'degil'; denetçi 25:59 için 35:14:18 emsaliyle tutarsızlık notu düştü), 13:7:15, 10:25:5; azamet / sınıf çoğulu ilkesi (23:14:21, 21:89:11, 37:125:5) karar defterine yazılacak.
- Not: yanlış kopya `esma_kayit.json` (depo kökü, 2026-11-04) bayattır; geçerli olan `tablolar/esma_kayit.json`.

### 8.10 Denetim 2 — mekanik 'degil' kararları okundu (2026-12-04)

- §8.9'daki açık iş kapandı: 345 mekanik kararın 'ilahi' 134'ü denetim 1'de, 'degil' 211'i denetim 2'de bağımsız ajanca ayet metnine karşı tek tek okundu; **yanlış 0**, tartışmalı 1 (10:25:5, 'degil' kalır). Hiçbir karar değeri değişmedi; `esma_kayit.json` sayıları §8.8'deki gibi.
- 25:59:17 kullanıcı kararıyla 'degil' kalır, tartışmalı notuyla. Çoğul ilkesi (Allah'ı niteleyen tamlamadaki çoğul → ilahi) karar defteri md. 20c'de; mevcut kararların hepsi ilkeye uygun bulundu.
- Kapsam sınırı: 72'lik set dondurulmuş olduğundan, lemması sette olmayan ilâhî çoğul kalıplar (râhimîn, hâkimîn, râzikîn …) hiçbir tanımda sayılmaz; liste değişmez.

### 8.11 §4.4 kapı testinin tanımı sabitlendi (2026-12-04, kullanıcı onayı "Onaylı"; koşudan ÖNCE)

§4.4 "35 kavramlık gradyan, pozisyon-eşli null" der; dört nokta tanımsızdı. Sabitlenen:

- **Kavram kümesi:** §2'nin gösterdiği `bulgular/bulgu_allah_gradyan.json` içindeki 35 ad, aynen (SHA-256 `ecfbd90cbd4fb6fc777e8d2d59642ce24fb452ac1b1cf8c4b47fc197a7446f5e`); bugünkü kavram katmanıyla çözülür. 35 adın hepsi çözülüyor ve geçiş sayıları dosyadakiyle aynı (yalnız sayım yapıldı).
- **Ölçü:** mushaf akışında (sûre sınırı tanımadan) en yakın Allah lafzına mutlak kelime mesafesi; kavramın medyanı (`dikey_oku` tanımı).
- **Null:** konum-eşli — korpus D eşit dilime bölünür; null örneği kavramın dilim profilini birebir taklit eden, yerine koymasız rastgele köklü kelimelerdir. **Ana D = 20** (kapı kararını yalnız bu verir); duyarlılık D = 10 ve D = 40. 20 dilim Ağustos'ta sonradan seçilmişti; burada değiştirilmeden alındı.
- **Permütasyon / tohum:** 10.000; tohum 20261204.
- **Anlamlılık:** iki yönlü p = 2 × min(p_alt, p_üst), (sayım + 1) / (10.001); Bonferroni eşiği 0,05 / 35 = 0,00143. Bu test kapıdır, §6'daki dört doğrulayıcı testin paydasına girmez.
- **Betik:** `betikler/aday435_kapi.py` SHA-256 `7b7b217d73dc5cd88719ac9c2942bb7007b1fc93505c33e9d4b98ddc66f45f2e`. Çıktı `ciktilar/aday435_kapi.json`.
- **Körlük notu:** aynı null 2026-08-06'da 40 kavramlık başka bir listeyle (2000 perm, tek yönlü) koşuldu ve sonucu biliniyor (yakın: hudûd, takvâ, ilim, hidâyet; uzak: Rab, tekzîb, insân); o listenin 16 adı bu 35'le örtüşür. Ayrıca bugün aracın çalıştığını denemek için eski işlevle iki kavram (hudûd, ilim) koşuldu; çıkan sayılar Ağustos kaydıyla aynıydı. Kapı testi bu yüzden kör değildir.
- Ek A / B / C (`ONKAYIT_435_ek.md`) ikincildir, bu koşuda yoktur; tanrısal 1P turu sonradan.

### 8.12 §4.4 kapı testi sonucu — KAPI AÇIK (2026-12-04, tek koşu; betik koşudan önce bağımsız denetçice okundu)

35 kavramdan **5'i** iki yönlü p ≤ 0,00143 (Bonferroni 0,05 / 35) ile anlamlı kaldı (D = 20, 10.000 perm):

| kavram | n | medyan | null medyanı | yön | p (D=20) | bant | D=10 | D=40 |
|---|---|---|---|---|---|---|---|---|
| hüküm | 186 | 4 | 8 | yakın | 0,0002 | merkez | 0,0002 | 0,0002 |
| ilim | 778 | 6 | 10 | yakın | 0,0002 | orta | 0,0002 | 0,0002 |
| hidâyet | 307 | 7 | 11 | yakın | 0,0006 | orta | 0,0004 | 0,0004 |
| عبد (kök) | 275 | 8 | 14 | yakın | 0,0002 | orta | 0,0018 | 0,0002 |
| Rab | 975 | 23 | 15 | uzak | 0,0002 | çeper | 0,0002 | 0,0002 |

- **Kapı açıktır; H3 test edilebilir.** Bant hesabına yalnız bu 5 kavram girer (§4.4). Çeper bandını tek başına Rab kavramı, merkez bandını tek başına hüküm kavramı taşır — H3 yorumlanırken bu darlık yazılır.
- Duyarlılık: 'عبد' kökü D = 10'da eşiği geçmez (0,0018) → **kırılgan**; öteki dördü üç dilim sayısında da anlamlı.
- **Kapıdan geçemeyenler (30):** eşiğe en yakınlar tekzib 0,0020 · غفر 0,0028 · insan 0,0032 · hudûd 0,0052 (n = 14; D = 10'da 0,0002) · âyet 0,018. Düz null ile 'yakın / uzak' etiketi taşıyan öteki kavramlar konum-eşli null altında ayrışmıyor. Tam tablo: `ciktilar/aday435_kapi.json`.
- Denetçinin koşu öncesi yöntem notları (hüküm: KOŞULABİLİR): ayrık medyanda iki yönlü p tutucudur; null tokenları bağımsız çeker, pasaj içinde kümelenen kavramlarda p iyimser olabilir (ölçülmedi); lafız tokenları (mesafe 0) havuzdadır, 'yakın' yönünde tutucu, 'uzak' yönünde biraz cömert; köksüz kelimeler havuz dışıdır. Ayrıntı: `notlar/DENETIM_esma_suzgec_2026-12-04.md`, Denetim 3.
- Ek A / B / C koşulmadı. H1-H4 koşulmadı.

### 8.13 Sıra sapmaları ve koşu düzeni (2026-12-05; denetim 4, kullanıcı onayı)

- Kapı testinin eklerden ve 1P turundan önce koşulması `ONKAYIT_435_ek.md` §6'dan sapmadır; orada §8.1'e yazıldı.
- **"Tur sonu toplu testle birlikte" ifadesinden ayrılma:** H1-H4 toplu test aşaması beklenmeden koşulabilir; bu durumda sonuç yalnız **"yerel, α = 0,0125; nihai hüküm global paydayı bekliyor"** diye raporlanır, 'desteklendi / doğrulandı' denmez. `TAM_OKUMA_SONU_LISTESI` sırası (K → O → E → T) bu test için öne alınmış olur; O2 (Yûsuf'ta 'rabb' = efendi) onarımı beklemededir — `r` bayrağı ön-kayıtta LEM ile tanımlı olduğundan tanım değişmez, sınır olarak raporlanır.
- **Koşu düzeni (denetçi önerisi):** tanımsız noktalar kullanıcı kararıyla §8.14'te sabitlenir → 1P protokolü yazılır → H1-H4, Ek A (K0), Ek C betikleri tek commit'te dondurulur, denetçi koşudan önce okur → koşu: önce Ek A + Ek C, sonra H1-H4 → 1P turu → Ek B K1-K3 → toplu testte nihai hüküm.
- Bayat notlar (düzeltme değil, işaret): belge başlığındaki "Durum: TASLAK" ve §5 H2'deki "(listede 2 isim var)" notu dondurma öncesinden kalmadır; geçerli olan §9 (donduruldu) ve §4.3.1'dir (celâl 14 lemma).

### 8.14 Tanımsız noktaların sabitlenmesi (H1-H4 betiklerinden ÖNCE; kullanıcı kararlarıyla, madde madde)

**8.14-1 Nakarat tekilleştirme kuralı (2026-12-05; kullanıcı: "nakaratlar ayrı bir kategori" · "önce denetçinin dediğini yapalım"; denetim 5, seçenek S1).** §3 "nakarat3 ile tekilleştirilmiş veri" der, kuralı yazmaz. Sabitlenen:

- **Nakarat ayrı kategoridir; hiçbir ayet silinmez.** Her ayete bayrak ve öbek kimliği yazılır: `tablolar/nakarat_katmani.json` (`betikler/nakarat_katmani.py`).
- **Ayet nakaratı** = defterin `nakarat3` alanında türü **'tam'** olan kalıp (kalıp ayetin tamamı). Öbek = (sûre, kalıp), en az iki 'tam' ayet. 'ic' türü (ayet içi kalıp) tekilleştirmeye GİRMEZ — girerse mühürün kendisini siler (denetim 5: 1480 ayet / 268 mühürlü).
- **Ana analiz:** öbek tek birim sayılır; **temsilci = öbeğin sûredeki ilk 'tam' ayeti**, ötekiler çıkar. Sayım: 32 öbek · 131 ayet · **99 ayet çıkar** · bunların 7'si mühürlü (hepsi Şuarâ 'azîz + rahîm') · sûre başına: Rahmân 30, Şuarâ 28, Sâffât 12, Mürselât 9, Kamer 5. (Denetçinin sayımı 103: kalıbın ayet içi önceki geçişini de 'ilk geçiş' saymıştı; burada temsilci tam ayet olmak zorunda.)
- **Duyarlılık kolları:** (a) tekrarlar dahil (tekilleştirilmemiş); (b) `nakarat2` alanıyla aynı kural (28 öbek · 123 ayet · 95 çıkar · 7 mühürlü); (c) **son geçiş temsilci** — ilk geçişi tutmak kalan ayetleri sûre başına yığar (denetim 5: tutulan ilk geçişler baş / orta / son 14 / 10 / 4), H1 null'ı konum dilimiyle tabakalı olduğundan bu kol not olarak raporlanır.
- **Nakarat sayılmayanlar (veride kalır, ayrı betimleme):** mühür formüllerinin yinelenmesi — `tablolar/muhur_formulleri.json`: 636 mühürlü ayet · 103 formül · aynı sûrede en az iki kez geçen formül 306 ayet; yakın tekrarlar (bir iki kelimesi değişen), ayet başı kalıpları, sûreler arası tekrarlar (ön-kaydın 'sûre içi' tanımının dışında; 178 ayet, esmâlı 7).
- Betimleme notu: gerçek ayet nakaratında ilâhî esmâ yalnız Şuarâ'dadır (8 ayet, 16 token); Rahmân nakaratı mühürü değil Rab sayımını şişirir (35 Rab'lı ayetin 31'i).

**8.14-1a Nakarat kuralında düzeltme (2026-12-05; denetim 7 sonrası kullanıcı teyidi: "103: denetçinin okuması").** 8.14-1'deki "temsilci = öbeğin ilk 'tam' ayeti · 99 ayet çıkar" ifadesi ana oturumun inceltmesiydi; kullanıcı denetçinin okumasını seçti. GEÇERLİ KURAL:

- `nakarat3` alanında türü 'tam' olan kalıbı **sûrede daha önce herhangi bir türde ('ic' dahil) geçmiş** olan ayet tekrardır ve ana analizden çıkar. Temsilci = kalıbın sûredeki ilk geçtiği ayet (kalıp orada ayetin yalnız bir parçası olabilir).
- Sayım: **103 ayet çıkar** · 7'si mühürlü (hepsi Şuarâ) · Rahmân 31, Şuarâ 28, Sâffât 13, Mürselât 9, Kamer 6 · çıkanların konum dilimi baş / orta / son = 11 / 44 / 48. 99'luk kurala göre ek dört ayet: 37:110, 38:40, 54:39, 55:74 (kalıpları daha önce bir ayetin içinde geçiyor).
- Duyarlılık kolları aynı kuralla: nakarat2 → 99 ayet çıkar; son geçiş kolu ('tam' kalıbı sûrede daha SONRA geçen ayet çıkar) → 111 ayet.
- 8.14-1'deki "tutulan ilk geçişler baş / orta / son 14 / 10 / 4" sayısı benimsenen kuralın sayısı değildi (denetim 7, bulgu 15); geçerli dağılım yukarıdadır. Konum dilimi tam sûre uzunluğuyla hesaplandığı için temsilciler sûre başına yığılır; bu bilinen bir yan etkidir.
- `tablolar/nakarat_katmani.json` bu kuralla yeniden üretildi.

**8.14-2 … 8.14-16 — H1-H4 betiklerinden ÖNCE sabitlenen tanımlar (2026-12-05; kullanıcı kararları, `KARARLAR_okuma_sonu.md` md. 26-28; bağımsız denetim 6 ve 7 sonrası).** Ara kararlardan geri alınanlar 8.14-16'dadır; aşağıda yalnız SON değerler yazılıdır. Bu maddeler ön-kaydın boş bıraktığı tanımları doldurur; ön-kayıt metnini değiştirenler "SAPMA" diye işaretlidir.

**8.14-2 Mora bandı.** Beş bant, sınırlar sayı olarak: **≤27 · 28-47 · 48-67 · 68-99 · ≥100** (tam korpusta 1248 / 1321 / 1196 / 1240 / 1231 ayet). H1, H3 ve H4'te aynı bantlar. Sınır: üst bant 100-707 mora arasını tek bant sayar. (Reddedilen: altı bant; on bant.)

**8.14-3 Konum dilimi.** dilim = ceil(3·i / n); i = ayetin MUSHAF numarası, n = sûrenin tam ayet sayısı (tekilleştirmeden önce). (Reddedilen: tekilleştirilmiş sırayla.) Bilinen yan etki: nakarat temsilcileri sûre başına yığılır (8.14-1a).

**8.14-4 Mühür ve ton.** Mühür `e_el`'den sıfırdan hesaplanır: ayetin **varsa en çok son üç** içerik kelimesinde (N; kökü olan ya da PN; zamir / işaret / ilgi / zarf edatı değil) `e_el` = 'ilahi' olan en az bir esmâ tokeni. Üçten az içerik kelimesi olan ayetler de mühürlü olabilir (27 ayet). Ton yalnız penceredeki İLÂHÎ tokenların lemmalarından, §4.3 kuralıyla alınır (`ton_kismi` mühürler gerçek tonlarıyla analize girer; sayıları raporlanır). `tablolar/esma_kayit.json` içindeki `muhur`, `cift`, `ton`, `bant` ve `_profil_*` alanları OKUNMAZ (betikte assert). Sayım: mühürlü 636 (tekil veri ayrıca raporlanır); ton cemâl 187 · denge 274 · celâl 122 · karma 47 · belirsiz 6.

**8.14-5 Allâhümme.** `a` bayrağına girmez (§4.1); 5 token ayrıca raporlanır; etkilenen dört ayet 3:26 (E), 5:114 (R), 8:32 (0), 39:46 (E). (Reddedilen: lafız sayılsın.)

**8.14-6 H1 formülü.** R payı = sûredeki YALNIZ R sınıfı ayet sayısı / sûrenin ana analizdeki (tekilleştirilmiş) ayet sayısı. İstatistik = ayet sayısıyla ağırlıklı sûreler arası varyans, Σ n_s (p_s − p̄)² / Σ n_s. Null §5'teki gibi (mora bandı × konum dilimi tabakaları içinde sınıf etiketi karıştırılır). Tek yönlü (gözlenen ≥ null). (Reddedilen: R + AR; ağırlıksız varyans.)

**8.14-7 H2.** Tablo: ton (cemâl, denge, celâl) × sınıf (A, R), mühürlü ayetler. Dışarıda: karma (tekil veride 40: celâl+denge 15, celâl+cemâl 14, cemâl+denge 11), belirsiz, eksik tonlu mühürler ve AR / E / 0 sınıfı — sayıları raporlanır. §5'teki Not aynen: bir hücre 5'in altındaysa raporlanan tabloda celâl ile denge birleştirilir. **İstatistik §5'teki gibi TEK log-odds oranıdır ve hipotez cümlesindeki karşıtlıktan hesaplanır:** OR = [(celâl+denge, A) · (cemâl, R)] / [(celâl+denge, R) · (cemâl, A)]; her hücreye her zaman 0,5 eklenir (gerçek tablo ve her permütasyon); istatistik ln(OR). Null: ton etiketi, tabloya giren ayetler arasında sûre içinde karıştırılır. Ana sonuç hipotez yönünde tek yönlü p (gözlenen ≥ null); iki yönlü p = 2·min yanında raporlanır. Etkin örneklem (iki ton grubunu birden taşıyan sûre ve ayet sayısı) bilgi olarak verilir; **güç kuralı YOKTUR, test her durumda koşulur ve raporlanır.** (Reddedilen: iki ayrı oran; ki-kare; koşulsuz birleştirme + 15 karmanın tabloya alınması — bkz. 8.14-16.)

**8.14-8 H3.** *Statü:* **H3 koşulur ama doğrulayıcı kanıt SAYILMAZ** (8.14-13 körlük notu). *Bant ataması:* kavram çözücüsü kapı testindekiyle aynıdır (`dikey_oku` kavram katmanı; kapıdan geçen beş kavram: hüküm = merkez; ilim, hidâyet, 'abd kökü = orta; Rab = çeper); ilâhî esmâ tokenleri ana analizde kavram tokeni SAYILIR; ayetin bandı = en çok token alan bant, eşitlikte merkeze yakın olan; beş kavramdan hiçbirini taşımayan ayet bantsızdır. *İstatistik:* merkez payı (merkez bantlı ayet / bantlı ayet) mühürlü ve mühürsüz ayetlerde ayrı hesaplanır; istatistik = mühürlü − mühürsüz. *Null:* mühür bayrağı YALNIZ bantlı ayetler arasında, mora bandı (5) × a/r durumu ((lafız var/yok) × (Rab var/yok), 4) = 20 tabaka içinde karıştırılır; küçük tabakalar birleştirilmez, karıştırmanın etkisiz kaldığı ayet sayısı raporlanır. Tek yönlü (gözlenen ≥ null). *Doğrulayıcı olmayan üç örtüşme kolu:* (1) ilâhî esmâ tokenleri bant hesabından çıkarılarak; (2) Rab kavramı çıkarılarak; (3) 'abd kökü çıkarılarak; her kolda n, etki ve p raporlanır. *'Kaybolma' ölçütü:* kol 1'de tek yönlü p > 0,05 ya da farkın işaret değiştirmesi → "tanımsal örtüşme; bağımsız destek yok". Kol 1'de etki kalırsa bu yeni bir ön-kayıtla sınanacak ADAYDIR. *Sonuç cümlesinde zorunlu:* "merkez ve çeper bantları tek kavramdır (hüküm; Rab)" ve "154 merkez ayetin 83'ü bandını yalnız 'hakîm'den alır". (Reddedilen: esmâ tokenlerini ana analizden çıkarmak; mühürü bütün ayetler arasında karıştırmak; küçük tabakaları birleştirmek; H3'ü doğrulayıcı saymak.)

**8.14-9 H4.** *Profil:* sûre başına 12 bileşen — beş sınıf payı (A, R, AR, E, 0) ve mühürlü payı (payda: sûrenin ana analizdeki ayetleri); üç ton payı (cemâl, denge, celâl; payda: sûrenin mühürlü ayetleri); üç bant payı (merkez, orta, çeper; payda: sûrenin bantlı ayetleri). Dönüşüm log((k+1)/(n−k+1)); bileşen bazında z-puanı; sıfır varyanslı bileşen atılır. Öklid uzaklığı, Ward bağlantısı (standart kütüphane; sürümü raporda); k = 2…6, en yüksek ortalama siluet; eşitlikte küçük k. Siluet ortalamasında 5 ayetten kısa sûrenin ağırlığı = ayet sayısı / 5. *Null:* ayetin dört etiketi (sınıf, mühür, ton, bant) BİRLİKTE, H1 tabakaları içinde sûreler arasında karıştırılır; her permütasyonda profil, standartlaştırma ve k seçimi yeniden yapılır. Tek yönlü (gözlenen ≥ null). *Ek kol:* 10 ayet ve altındaki 19 sûre kümeleme dışında. *Koşudan önce yazılan yorum notları:* "H4, H1'den bağımsız kanıt değildir; siluet sürekli bir yelpazede de yükselir" · "12 bileşen gerçekte iki üç eksene iner (Rab, mühür); 39 sûrede mühür, 9 sûrede bantlı ayet yoktur" · "kontrol korpusu olmadan H1 ve H4'ün olumlu sonucu yalnız sûreler arası değişkenlik olarak okunur". (Reddedilen: etiketleri ayrı ayrı karıştırmak; ek kolsuz sürüm.)

**8.14-10 Tohum, p, permütasyon, etki büyüklüğü.** Tohum 20261205; her test × kol ayrı akış (`default_rng([20261205, test, kol])`). p = (sayım + 1) / (permütasyon + 1); dört test de hipotez yönünde tek yönlü. **Permütasyon — SAPMA (yalnız artış yönünde): ana analizde dört testte de 420.000** (§5: 10.000 / 1.000); gerekçe: global eşiğin çözünürlüğü (gereken ≥ 415.599; en küçük p ≈ 0,0000024). Duyarlılık ve ek kollarda 20.000 (yalnız yerel eşikle karşılaştırılır). Etki büyüklüğü: H1 gözlenen varyans / null ortalaması; H2 ln(OR); H3 merkez payı farkı; H4 gözlenen siluet − null ortalaması. Aralık: null dağılımının %2,5-%97,5'i, gözlenen değerle birlikte.

**8.14-11 Duyarlılık kolları ve 'kırılgan'.** Kollar tek etkenlidir, çaprazlanmaz. *'Kırılgan' hükmünü tetikleyen (ön-kayıtlı) kollar:* tekrarlar dahil · nakarat2 · `e_oto` · belirsiz → denge (§4.3) · `e_suzgec` (§8.7). *Yalnız raporlanan kollar:* son geçiş temsilci · alt sınıflar 'degil' · H3 örtüşme kolları · H4 kısa sûreler. `e_oto` ve `e_suzgec` kollarında sınıf, mühür ve ton o kolun tanımından yeniden türetilir. **'Kırılgan' = SIKI okuma:** ana analizde yerel eşiği (0,0125) geçen bir sonuç tetikleyici kollardan birinde eşiği geçemiyorsa ya da etkinin işareti dönüyorsa; ya da ana analizde geçemeyen sonuç bir tetikleyici kolda geçiyorsa. Bilinen: `e_oto` kolu büyük oynatır (mühür 636 → 1336); belirsiz → denge kolunda 'azîz + hakîm' karmaya dönüşüp H2 tablosundan çıkar. *Alt sınıf kolu (KARARLAR md. 5-8'de söz verilen ek):* inne + kâne, temyiz ('kefâ bi-rabbike / bihî' dahil) ve vecede alt sınıflarının tokenları tek kolda 'degil' sayılır; kapalı token listesi mekanik kuralla çıkarılıp betiklerle aynı commit'te dondurulur ve bağımsız denetçice metne karşı okunur.

**8.14-12 Global payda.** **Payda = 1039**, H1-H4 koşulmadan önce sabitlendi, küçültülemez: aday havuzundaki 1034 tekil numaralı aday (numara 1-1042; kapalı, geri çekilmiş, araç / onarım kayıtları dahil; numarasız 8 kayıt hariç) + H1-H4 + H-e1. Dayanak havuzun `kural` metni DEĞİL, 2026-08-20 `_sayim_notu`'ndaki uygulamadır ("bonferroni_paydasi" = numaralı kayıt sayısı); bu, ana oturumun çıkarımıdır ve tutucudur. Kapı testi, süzgeç doğrulaması ve 435 ekleri paydaya girmez. **Raporlama:** her test iki eşikle — yerel 0,05 / 4 = 0,0125 ve global 0,05 / 1039 = 0,0000481; "nihai hüküm" yalnız global eşiğe göredir. İleride ayıklama yapılırsa yalnız "ek, daha gevşek okuma" olarak raporlanır. (Reddedilen: taban 5 + büyüme kuralı; ayıklama.)

**8.14-13 Körlük notları (bağımsız denetim 7).**
- **H3:** H3'ün gözlenen yönü ve kabaca büyüklüğü tanım kararlarından ÖNCE biliniyordu (154 merkez ayetin 83'ü 'hakîm'; 'azîz + hakîm' 46 ve 'alîm + hakîm' 27 ayetlik mühür formülleri; Rab kavramlı ayetler = `r` bayraklı ayetler 866 / 866). 8.14-8'deki null kapsamı, kavram tokeni ve kaybolma ölçütü kararları bu bilgiyle verildi. H3 doğrulayıcı değil, tanımsal örtüşmenin ölçümüdür.
- **H1 ve H4:** `tablolar/esma_kayit.json` içinde 89 sûrenin `_profil_N` kayıtları (sûre başına sınıf sayımı ve mühür tonu) okuma boyunca depodaydı; sûre başına nakarat ve Rab sayıları (ör. Rahmân'da 35 Rab'lı ayetin 31'i nakarat) yayımlandı. Mora, konum ve nakarat kararları bu kayıtlar varken verildi.
- **H2:** ton marjinali, sınıf marjinali, mühür formülleri, "iki ton grubunu birden taşıyan en çok 44 sûre" bilgisi ve edim testindeki celâl dağılımı (sûre 1, 9-32) tanım kararlarından önce görüldü. Ton × sınıf tablosu üretilmedi.
- Denetim 6 sırasında `/tmp/denetim6` altında ayet düzeyinde mühür / bant ara dosyaları oluştu; betikler bunları okumaz.

**8.14-14 Elenenler kuralı.** Analiz dışı bırakılan her şey etiketiyle kayıtta kalır (`notlar/ELENENLER.md`; betikler dondurulurken `tablolar/elenenler.json`); çalışma sonunda liste birlikte yeniden okunur; yeni analiz ayrı karar gerektirir.

**8.14-15 Fâtiha 1:1 ve besmele.** 1:1 analizde kalır (§3), raporda dipnotla işaretlenir (mühürlü, A sınıfı); öteki 112 besmele sayılmaz.

**8.14-16 Geri alınan ara kararlar (iz).** (a) H2'de celâl + dengenin koşulsuz birleştirilmesi ve 15 celâl+denge karmasının tabloya alınması (md. 26 (6)) — kullanıcı "Ön-kayıttaki gibi olsun" dedi; geçerli olan 8.14-7. (b) H2 güç kuralı "hücre < 5 ya da etkin örneklem < 10 sûre → test edilemedi" (md. 27 (7)) — kaldırıldı. (c) 'Yön değiştirme = yalnız işaret değişimi' (md. 27 (14a)) — sıkı okumaya çevrildi (8.14-11). (d) Nakaratta "temsilci ilk tam ayet / 99 ayet" (8.14-1) — 8.14-1a ile 103 ayet. (e) Permütasyon 100.000 / 10.000 (md. 27 (13)) — 420.000. (f) Global paydada "payda 500'ü aşarsa artırma kuralı" — payda sabitlendiği için gereksiz. Not: geri alınan (a), (b), (c) kararlarını ana oturum önermişti ve üçü de hipotez lehine çalışıyordu (denetim 7, bulgu 9-11); geri alındılar.

**8.14-17 Denetim 8 sonrası değişiklikler ve netleştirmeler (2026-12-05; `KARARLAR_okuma_sonu.md` md. 29; bu madde 8.14-1, -4, -7, -8, -10, -11, -12'nin ilgili ifadelerinin YERİNE GEÇER).**

- **(a) H2 → H2a ve H2b — SAPMA (§5 H2 tek istatistik sayar).** 8.14-7'deki "tek oran, cemâl ↔ (celâl + denge)" GEÇERSİZ (ana oturumun kullanıcıya göstermeden yazdığı okumaydı; "hücre < 5 ise birleştir" notunu etkisiz kılıyordu). Geçerli: **H2a = celâl ↔ cemâl, H2b = denge ↔ cemâl**; her biri A ↔ R sınıfıyla 2×2; OR = [(celâl | denge, A) · (cemâl, R)] / [(celâl | denge, R) · (cemâl, A)]; dört hücreye her zaman 0,5; istatistik ln(OR). Null: ton etiketi, o tabloya giren ayetler arasında sûre içinde karıştırılır. Tabloya girenler 8.14-7'deki gibi (karma, belirsiz, eksik ve AR / E / 0 dışarıda; `ton_kismi` mühürler gerçek tonlarıyla içeride). **§5 Notu:** iki tablodan birinde bir hücre 5'in altındaysa celâl ile denge birleştirilir ve H2 tek oranla (celâl + denge ↔ cemâl) koşulur; eşikler yine 5 teste göre kalır. H2a ve H2b aynı cemâl grubunu kullanır, bağımsız değildir; ikisi birlikte anlamlı çıksa da iki ayrı kanıt sayılmaz. Etkin örneklem = karıştırmanın bir şey değiştirebildiği sûre / ayet (iki ton grubunu VE iki sınıfı birden taşıyan sûreler).
- **(b) Test sayısı, eşikler, payda.** Doğrulayıcı test sayısı **5** (H1, H2a, H2b, H3, H4). **Yerel eşik 0,05 / 5 = 0,01** (0,0125 geçersiz). **Global payda 1040** (1034 + beş test + H-e1); global eşik 0,05 / 1040 = 0,0000481; 420.000 permütasyon yeterlidir (gereken ≥ 416.000).
- **(c) Nihai hüküm.** Payda sabit olduğundan hüküm VERİLİR (§8.13'teki "bekliyor; 'desteklendi' denmez" ifadesi bununla değişir): global eşiği geçen → 'desteklendi'; yalnız yerel eşiği geçen → 'yerel düzeyde; global eşiği geçemedi'; hiçbirini geçemeyen → 'desteklenmedi'. H3 her durumda hükümsüzdür.
- **(d) H3 statüsü — SAPMA (tutucu yönde; §5 "doğrulayıcı hipotezler dört tanedir").** H3 koşulur, p ve etki raporlanır, 'desteklendi' hükmü kurulmaz; test sayısındaki ve global paydadaki yeri KORUNUR (eşikler H3 yokmuş gibi gevşetilmez).
- **(e) 'Belirsiz → denge' kolu MÜHÜR düzeyindedir (§4.3'ün öznesi mühür).** Yalnız tümüyle belirsiz tonlu mühürler (6) denge sayılır; 'azîz + hakîm' celâl kalır. 8.14-11'deki "azîz + hakîm karmaya dönüşür" ifadesi GEÇERSİZ.
- **(f) p kuyruğu.** p = (#{null ≥ gözlenen} + 1) / (permütasyon + 1); beş test de 'büyük' yönünde (H1 varyans; H2a / H2b ln(OR); H3 merkez payı farkı; H4 siluet); eşitlik 1e-9 göreli toleransla. H2a, H2b ve H3 için iki yönlü p = min(1, 2·min) ayrıca raporlanır.
- **(g) H1.** p̄ = ayet sayısıyla ağırlıklı ortalama (toplam R sınıfı ayet / toplam ayet; permütasyonda sabit). Sonuç cümlesinde zayıf null notu (8.14-9'daki kontrol korpusu notu) yer alır.
- **(h) Kol × test.** Bir kol bir testin girdi verisini değiştirmiyorsa o test için KOŞULMAZ; raporda "ana analizle özdeş" yazılır; özdeşlik betikte veri karşılaştırılarak saptanır. Beklenen: tekrarlar dahil ve son geçiş → beş test; nakarat2 → H1, H4; `e_oto`, `e_suzgec`, alt sınıf → H2a, H2b, H3, H4; belirsiz → denge → H2b, H4; H3 örtüşme kolları → H3; kısa sûreler → H4. `e_oto` / `e_suzgec` kollarında bant değişmez (yalnız mühür, sınıf, ton).
- **(i) 'Kırılgan'da etkinin işareti.** H2a / H2b: ln(OR)'nin işareti; H3: farkın işareti; H1 ve H4: (gözlenen − null ortalaması)'nın işareti.
- **(j) H3 örtüşme kolları.** Her kolda her şey o kolun tanımıyla baştan kurulur: çıkarılan tokenlar yok sayılarak bant yeniden hesaplanır; kavram tokeni kalmayan ayet o kolda bantsızdır; mühür yalnız o kolun bantlı ayetleri arasında aynı 20 tabakayla karıştırılır; bantlı / merkez ayet sayısı, etki ve p raporlanır. Kol 1'de çıkarılan = hem beş kavramdan birine ait hem `e_el` 'ilahi' tokenlar; kol 2'de çeper kalmaz (soru merkez ↔ orta'ya iner).
- **(k) H4 kısa sûre kolu.** Önce 19 sûre çıkarılır, sonra etiketler kalan ayetler arasında karıştırılır. Siluetin ağırlıklı ortalaması Σ w_i s_i / Σ w_i; n = 0 olan payda (mühürsüz / bantsız sûre) formülde 0 verir (log(1/1)).
- **(l) İçerik kelimesi (8.14-4'teki tanımın düzeltmesi).** Birim BÖLÜTTÜR. İçerik bölütü = isim türü (N; ADJ / PN dahil) ve (kökü var ya da PN) ve şu YEDİ etiketten hiçbiri değil: PRON, DEM, REL, T, LOC, COND, INTG. 8.14-4'teki beş etiketli metin yazım hatasıydı; 636 ve bütün mühür sayıları yedi etiketli tanımla üretildi.
- **(m) Alt sınıf kolunun mekanik kuralı** (`betikler/esma_alt_sinif.py`; yalnız `e_el` 'ilahi' tokenlar): *temyiz* — token nasb ve nekre; geriye en çok 5 kelime içinde, arada başka fiil olmadan 'kefâ' fiili ve hemen ardından 'bi' + lafız / Rab / zamir; *vecede* — tokenın (ya da bitişik esmâ zincirinin) hemen önünde lafız / Rab, onun önünde 'vecede' fiili; *inne + kâne* — tokenın önünde (araya yalnız cerli öbek ya da 'bi-mâ + fiil' girerek) 'kâne', onun hemen önünde 'inne + lafız / Rab' ya da zamirli 'inne'. 've kâna'llâhu X' alt sınıf değildir. Sayım: **temyiz 23 · vecede 4 · inne + kâne 63 · toplam 90** (Nisâ 46, İsrâ 12, Ahzâb 12). Liste betiklerle aynı commit'te dondurulur; denetçi 90 tokeni metne karşı okur.
- **(n) Bayat sayıların düzeltmesi (nakarat 103 kuralından sonra).** 8.14-1'in gövdesindeki "99 ayet · 32 öbek · 131 · nakarat2 28 / 123 / 95 · en az iki 'tam' ayet" ifadeleri 8.14-1a ile GEÇERSİZDİR. Geçerli: nakarat3 47 öbek · 165 ayet · 103 çıkar (Rahmân 31, Şuarâ 28, Sâffât 13, Mürselât 9, Kamer 6, öteki 13 sûrede 16) · 7 mühürlü; nakarat2 38 öbek · 146 ayet · 99 çıkar; son geçiş kolu 111 çıkar. Tekil veri 6133 ayet; sınıf marjinali A 1618 · R 629 · AR 193 · E 134 · **0 = 3559** (3563 değil); tekil mühürlü 629. Bantlı / bantsız sayıları dondurulmuş betik yeniden üretir.
- **(o) Körlük notuna ek.** H2'nin tanımı ton marjinali görüldükten sonra dört kez değişti (md. 26 (6) → 28d → 28e → 29a); son hâl üç tonu ayrı tutan ve eşiği sıkılaştıran seçenektir.
- **(p) 8.14-16'ya ek (iz).** Geri alınanlar: (g) H2'de "tek oran, cemâl ↔ (celâl + denge)" okuması (md. 28e); (h) belirsiz → denge kolunun lemma düzeyi okuması (md. 28i); (i) global paydada ilk yanıt "ayıklama" (md. 27 (16) "3"), ardından "A" (1039), ardından 1040. 8.14-16'daki "üçü de hipotez lehine çalışıyordu" ifadesi fazla güçlüdür; denetim 7'nin hükmü "hafif eğilim; sistematik örüntü yok, karışık"tır.

**8.14-18 Denetim 9 sonrası kararlar ve yazım tamamlamaları (2026-12-05; `KARARLAR_okuma_sonu.md` md. 30). Bu madde, çeliştiği yerde 8.14-2 … 8.14-17'nin ve §8.13'ün ilgili ifadelerinin yerine geçer; geçerli tanımın tamamı için bkz. sondaki "geçerli değerler" özeti.**

*Kararlar (kullanıcı):*
- **(a) H2'nin hükmü.** 'H2 desteklendi' yalnız H2a VE H2b'nin ikisi de eşiği geçerse kurulur; yalnız biri geçerse "kısmen: yalnız celâl (ya da denge) kolu". H2a ve H2b ayrıca tek tek raporlanır; 'kırılgan' ve duyarlılık kolları ikisine ayrı uygulanır. (8.14-17o'daki "eşiği sıkılaştıran" ifadesi bu kararla doğrudur: H2 iki atışla değil, iki koşulla sınanır.)
- **(b) §5 Notu.** Hücre sayısına yalnız ANA analizin gözlenen tablosunda (tekil veri, 0,5 eklenmeden) bakılır. H2a ya da H2b'nin dört hücresinden biri < 5 ise ana analiz ve BÜTÜN kollar birleşik tek oranla (celâl + denge ↔ cemâl) koşulur: test sayısı 4 olur ama yerel eşik 0,01 ve payda 1040 kalır; hüküm tek test üzerinden verilir. Değilse hepsi H2a / H2b ile koşulur; bir kolda hücre < 5 olursa kol aynı biçimde koşulur ve "küçük hücre" notu düşülür.
- **(c) H2 null'ı.** Tabloya giren bütün mühürlerin tonu (cemâl, denge, celâl) sûre içinde BİRLİKTE karıştırılır; H2a ve H2b aynı karıştırmadan hesaplanır (tek akış). 8.14-17a'daki "o tabloya giren ayetler arasında" ifadesi GEÇERSİZ. Etkin örneklem = en az iki farklı ton VE iki sınıf (A, R) taşıyan sûreler ve ayetleri.
- **(d) H4.** §4.5'teki "ağırlığı ayet sayısıyla sınırlanır" şöyle OKUNUR (yorum): ağırlık yalnız siluet ortalamasında, w = min(1, ayet sayısı / 5), ortalama = Σ w_i s_i / Σ w_i; kümeleme ağırlıksız. Mühürü ya da bantlı ayeti olmayan sûrede ilgili bileşenler dönüşümde 0 olur (log(1/1)). Tek üyeli kümenin silueti 0 sayılır.

*Yazım tamamlamaları (karar değil):*
- **(e) §6'dan SAPMA, adıyla.** §6 "dört testi … α = 0,05 / 4 = 0,0125" der; geçerli olan beş test ve 0,05 / 5 = 0,01'dir (8.14-17b). 8.14-7'deki "(Reddedilen: iki ayrı oran …)", 8.14-10'daki "dört test" ve "≥ 415.599", 8.14-11'deki "(0,0125)", 8.14-12'deki "1039 … 0,0125" ve §8.13'teki "yerel, α = 0,0125 … toplu testte nihai hüküm" ifadeleri GEÇERSİZDİR. Permütasyon gereği: (perm + 1) ≥ 416.000; 420.000 yeterli.
- **(f) Tohum dizisi.** `numpy.random.default_rng([20261205, T, K])`. T: H1 = 1, H2 (H2a ve H2b ortak akış; birleşik H2 de) = 2, H3 = 3, H4 = 4. K: ana analiz = 0; tekrarlar dahil = 1; nakarat2 = 2; `e_oto` = 3; `e_suzgec` = 4; belirsiz → denge = 5; son geçiş temsilci = 6; alt sınıflar 'degil' = 7; H3 örtüşme kol 1 / 2 / 3 = 11 / 12 / 13; H4 kısa sûreler = 21.
- **(g) Kaynaklar (dondurma commit'inde SHA-256 assert edilir).** Morfoloji `morph.txt` (742bfac59941b2cb…); ayet uzunluğu = `defter.json` 'mora' alanı (b856c3cf6cdb5bc2…), bant boyutları 8.14-2'deki sayılarla assert; nakarat = `defter.json` 'nakarat3' / 'nakarat2' → `nakarat_katmani.json`; el kararları `esma_el.py`; `e_suzgec` kolu kararları dondurulmuş `esma_suzgec.karar()` ile üretilir (§8.4; bütün korpusta e_el ile 141 / 2203 token farklı); kavram katmanı `dikey_oku.py` (b4cea95e7d021121…) + `kuran_akis.py` (afcc699d603d57f4…) + `kok_anlam_tablosu.json` (235af8340951bd00…) + `kok_anlam_istisna.json` (d0076edad835e1b6…); bantlar `ciktilar/aday435_kapi.json`'dan. Kavram tokeni birimi kapı testindeki gibidir (akıştaki köklü kelime; bir kelime tek kavrama düşer). `esma_kayit.json`'ın `muhur`, `cift`, `ton`, `bant`, `_profil_*` alanları ve `/tmp` altındaki denetim ara dosyaları okunmaz.
- **(h) Kollarda yeniden türetme.** `e_oto`, `e_suzgec` VE alt sınıf kolunda sınıf (E / 0), mühür ve ton o kolun 'ilahi' tanımından yeniden türetilir; bant değişmez.
- **(i) Alt sınıf kuralının betikle birebir metni** (`betikler/esma_alt_sinif.py`; 8.14-17m'nin yerine): yalnız `e_el` 'ilahi' tokenlar; sıra temyiz → vecede → inne + kâne. *Temyiz:* token nasb ve nekre; tokenın önündeki en çok 6 kelime içinde geriye doğru ilk fiil kökü 'kefâ' olan fiildir ve onu izleyen kelime harf-i cerli lafız / Rab ya da zamir taşıyan cerli kelimedir. *Vecede:* tokenın önündeki bitişik esmâ tokenları atlandıktan sonraki kelime lafız / Rab, ondan önceki kelime kökü 'vecede' olan fiil. *İnne + kâne:* bitişik esmâ tokenları atlandıktan sonra, yalnız edat, tümü mecrûr ad ya da 'cerli ilgi edatı + fiil' atlanarak kökü 'kâne' olan bir fiile (her çekim; 20:35:4 'kunte' dahil) varılır; onun hemen önünde zamirli nasb edatı ('innehû', 'inneke' …) ya da lafız / Rab ve ondan önce nasb edatı vardır. 90 token: temyiz 23 · vecede 4 · inne + kâne 63; bağımsız denetimde yanlış 0, kaçan 0 (denetim 9).
- **(j) Çıktılar.** `betikler/esma_h14.py` (testler) → `ciktilar/esma_h14_ana.json` (beş test: gözlenen, null ortalaması, %2,5-%97,5, p tek / iki yönlü, etki, hüküm) ve `ciktilar/esma_h14_kollar.json` (kol × test; 'özdeş' işaretleri; 'kırılgan' hükmü); `tablolar/elenenler.json` şeması: {etiket: {tur: 'ayet' | 'token' | 'kavram' | 'kol' | 'karar', sayi, liste (varsa 'sûre:ayet' ya da 'sûre:ayet:kelime' dizisi), kaynak}}. H4: `scipy.cluster.hierarchy` (Ward) + elle yazılmış ağırlıklı siluet; sürümler raporda (scipy 1.18.1, numpy 2.5.3).
- **(k) 1:1 dipnotu.** "Fâtiha 1:1 (besmele) ön-kayıt §3 gereği ayet olarak sayıldı: A sınıfı, mühürlü (rahmân + rahîm). Öteki 112 besmele sayılmadı."
- **(l) Eksik sayılar.** Son geçiş kolunda çıkan 111 ayetin 9'u mühürlü. Tümüyle belirsiz tonlu mühür tam korpusta 6; tekil sayıyı betik üretir. 25:31:10 'hâdiyen' lemması 72'lik sette olmadığından (D2 yalnız 'hâd'ı bağlar) hiçbir tanımda esmâ sayılmaz (`set_disi_esma`).

*Geçerli değerler özeti (betik yazarı için tek bakış):* veri = nakarat3 kuralıyla tekil 6133 ayet · beş bant (≤27 … ≥100) · konum ceil(3i/n) · mühür = e_el, varsa en çok son üç içerik bölütü (yedi etiket dışı) · testler H1, H2a, H2b, H3 (hükümsüz), H4 · tek yönlü p = (#{null ≥ gözlenen} + 1) / (perm + 1) · ana analiz 420.000, kollar 20.000 permütasyon · yerel eşik 0,01 · global eşik 0,05 / 1040 · 'kırılgan' = sıkı okuma, tetikleyiciler: tekrarlar dahil, nakarat2, e_oto, belirsiz → denge (mühür düzeyi), e_suzgec.

**8.14-19 Denetim 10 sonrası (2026-12-05; md. 31) ve birleşik tanım.**

- **(a) H2'nin hükmü** = H2a ve H2b'den ZAYIF olanın düzeyi: ikisi de global → 'desteklendi'; ikisi de en az yerel → 'yerel düzeyde'; yalnız biri en az yerel → 'kısmen'; hiçbiri → 'desteklenmedi'.
- **(b) Tek üyeli kümenin silueti 0** — kullanıcı onayı şimdi alındı (8.14-18d'de onaysız yazılmıştı).
- **(c) Aday 435 ekleri H1-H4'ten SONRAYA bırakıldı** (8.14-13'ten önceki §8.13 koşu düzeninden SAPMA; `ONKAYIT_435_ek.md` §8.2). Gerekçe: Ek A / Ek C betik yazmaya yetecek kadar tanımlı değil (denetim 10); H3 artık hüküm almıyor ve kendi örtüşme kolları var.
- **(d) Düzeltmeler (yazım):** 8.14-17h'deki beklenen listede 'belirsiz → denge' kolu H2a'yı da etkiler (üç ton birlikte karıştırıldığı için) — doğrusu H2a, H2b, H4. 'Özdeş' saptaması test başına girdi yapılarının eşitliğiyle yapılır (H1: ayet kümesi, R göstergesi, tabaka; H2: havuz; H3: bantlı küme, mühür, bant, tabaka; H4: ayet kümesi, dört etiket, tabaka). H2 karıştırma havuzu = saf tonlu VE A / R sınıfı mühürlü ayetler. H3 tabakasında 'lafız var' = `a` bayrağı (Allâhümme 'yok' tarafında). H1 null'ı tekil ayetler arasındadır. Hükümsüz H3 'kırılgan' etiketi almaz; H1, H2a, H2b, H4 için iki ölçüt (eşik ve işaret) uygulanır.
- **(e) BİRLEŞİK TANIM:** geçerli son değerlerin tamamı `notlar/TANIM_esma_h14.md` belgesindedir (kaynak SHA'larıyla). 8.14-18'in sonundaki "geçerli değerler özeti" kısmidir; 8.14-7, -10, -11, -12 ve -17a / h'nin gövdelerindeki eski ifadeler tek başına okunmamalıdır. Betikler birleşik tanıma karşı yazılır; denetçi betikleri ona karşı okur. Birleşik tanım yeni karar içermez; çelişki olursa karar defteri esastır.

**8.14-20 KÖRLÜK İHLALİ — yapay deneme koşusunda H2a, H2b ve H3'ün gerçek gözlenen değerleri göründü (2026-12-05; ana oturumun hatası).**

- **Ne oldu:** `esma_h14.py` betiğinin ilk yapay deneme kipi, ayetlerin (sınıf, mühür, ton, bant) etiket beşlisini BİRLİKTE karıştırıyordu. Beşli bozulmadığı için ton × sınıf ve mühür × bant ilişkisi korundu; H2a, H2b ve H3'ün GÖZLENEN istatistikleri (havuz düzeyinde hesaplandıkları için sûre atamasından bağımsızdır) gerçek değerleriyle ekrana geldi: **H2a ln(OR) ≈ 1,49 · H2b ln(OR) ≈ 1,02 · H3 merkez payı farkı ≈ 0,204**. O koşudaki p değerleri gerçek null'a ait DEĞİLDİR (beşlilerin sûre ataması karışmıştı; P = 2.000); H1 ve H4'ün gözlenen değerleri sûre atamasına bağlı olduğundan görünmedi.
- **Sıra:** birleşik tanım (`notlar/TANIM_esma_h14.md`, commit 400333b) ve bütün kullanıcı kararları bu olaydan ÖNCE yazılmıştı. Olaydan sonra hiçbir tanım değiştirilmedi.
- **Düzeltme:** yapay kip artık sınıf, mühür, ton ve bant etiketlerini birbirinden BAĞIMSIZ karıştırıyor (yalnız marjinaller kalıyor); düzeltilmiş kipte beş testin p'leri 0,19 – 0,71 (P = 2.000).
- **Sonuç:** H2a ve H2b'nin yönü ve kabaca büyüklüğü, H3 gibi, tek gerçek koşudan önce bilinmektedir. H3 zaten hükümsüzdür. H2a / H2b için: bu noktadan sonra H2 ile ilgili HİÇBİR tanım, eşik, kol ya da hüküm kuralı değiştirilemez; değiştirilirse sonuç doğrulayıcı sayılmaz. Tek koşunun p değerleri (gerçek sûre içi null) henüz görülmedi. Raporda H2'nin yanına "gözlenen etki koşudan önce görüldü (§8.14-20)" notu düşülür.

**8.14-20a İhlal kaydına ekler (2026-12-05; bağımsız denetim 11'in istediği yazılı beyan — ana oturum).**

- **Ekranda görülen satırların tamamı** (ihlal koşusu; `--yapay --P 2000 --PK 300`; beşli birlikte karışmış): H1 gözlenen 0,00176 · null 0,00168 · p 0,3378 (bilgisiz: sûre ataması karışık) — H2a gözlenen 1,49178 · null ortalaması 0,24916 · p 0,0004998 — H2b gözlenen 1,02146 · null ortalaması 0,31872 · p 0,0044978 — H3 gözlenen 0,20360 · null ortalaması −0,00028 · p 0,0004998 — H4 gözlenen 0,19837 · null 0,21910 · p 0,7221 (bilgisiz). Yani §8.14-20'de yazılanın ötesinde, H2a / H2b / H3 için **karışık sûre atamalı (yaklaşık global) null'a göre p'ler de görüldü**; 0,0004998 = P = 2.000'deki taban değerdir (1 / 2001). Bunlar ön-kayıtlı sûre içi null'ın p'leri değildir.
- **§5 Notu:** ekrana H2a ve H2b satırlarının ayrı gelmesi, gerçek veride altı hücrenin de ≥ 5 olduğunu (birleştirmenin tetiklenmediğini) gösterdi.
- **JSON dosyaları:** o koşunun `/tmp/esma_h14_yapay_ana.json` ve `_kollar.json` dosyaları (gerçek 3×2 tablo, havuz boyu, etkin örneklem, kolların gözlenen H2 değerleri) ana oturumca AÇILMADI, okunmadı; düzeltilmiş koşu üzerlerine yazdı.
- **15:49:18'deki modül import'u:** düzeltilmiş yapay kipte H2 null ortalamasının neden sıfırdan farklı çıktığını anlamak için yapılan hata ayıklamadır; `yapay_karistir` (düzeltilmiş) uygulanmış veride hücre sayıları ve sûre içi korunum yazdırıldı (yapay tablo: 45 / 26 / 85 / 29 / 38 / 10; havuz 233). Gerçek etiketli veri hiçbir `h*` işlevine verilmedi.
- **Görülen değerler hatalı ton eşlemesinden:** denetim 11 bulgu 1 — betik ton tablosunu D2 eşlemesinden geçirmiyordu (hayy, hâd); 3 mühür etkileniyor. Görülen 1,49 / 1,02 "betiğin o günkü H2'si"dir; TANIM'daki H2'den en çok 3 ayet farklı olabilir.
- Zaman çizelgesi (denetim 11; commit ve dosya damgaları): TANIM commit'i 15:43:39 → betik dosyası ilk kez 15:48:01 → ihlal koşusunun çıktısı 15:48:25 → düzeltme 15:48:48 → commit 15:49:58. Tanım ihlalden önce yazılmış ve push edilmişti; bağımsız kanıt GitHub push zamanlarıdır.

**8.14-21 H2 HÜKÜMSÜZ — SAPMA (2026-12-05; kullanıcı kararı "Hükümsüz (H3 gibi)", md. 33; bağımsız denetim 11 sonrası).**

- Körlük ihlali (8.14-20, -20a) nedeniyle **H2a ve H2b, H3 gibi hüküm almaz**: testler yazıldığı gibi koşulur; gözlenen, null, p (tek / iki yönlü) ve etki raporlanır; 'desteklendi' hükmü kurulmaz; 'kırılgan' etiketi almazlar (kol sonuçları yalnız raporlanır). Test sayısındaki (5) ve global paydadaki (1040) yerleri KORUNUR; eşikler gevşetilmez. 8.14-17c, -18a ve -19a'daki H2 hüküm kuralı yalnız betimleme düzeyi olarak raporlanır.
- **Doğrulayıcı hüküm alan testler yalnız H1 ve H4'tür** (§5 "doğrulayıcı hipotezler dört tanedir" cümlesinden SAPMA; tutucu yönde). İkisi için de 8.14-9 / -17g'deki zayıf null notu geçerlidir: kontrol korpusu olmadan olumlu sonuç yalnız sûreler arası değişkenlik olarak okunur.
- Denetçinin önerisi koşullu hükümdü (damga + dört koşul); kullanıcı daha temkinli olanı seçti.
- **Betik düzeltmeleri (denetim 11):** ton tablosunun anahtarları D2 kuralıyla korpus lemmalarına bağlandı (hayy, hâd; 3 mühür etkileniyordu; assert 187 / 274 / 122 / 47 / 6, eksik 0) — ihlalden SONRA H2 girdisine dokunan tek değişiklik, denetçinin reçetesiyle; H2 "tablo dışı" sayıları ve körlük damgaları çıktıya eklendi; tam SHA'lar; çıktı `_meta`'sına betik ve tanım SHA'sı; ara kayıt; yapay kipe koruma. Parti boyları değişmedi.
- H2 kodu dondurmadan sonra bağımsız denetçice tanımdan yeniden yazılıp yapay veride karşılaştırılır.
- Geçerli tanım: `notlar/TANIM_esma_h14.md` sürüm 2.

**8.14-22 DONDURMA — H1-H4 betiği ve birleşik tanım (2026-12-05; bağımsız denetim 12: "DONDURULABİLİR").**

- Dondurulan commit: `8db50a3c6a2f94cdf68703cbf6f815a2226e2f6d`.
- `betikler/esma_h14.py` SHA-256: `f94a41aa4c9d90c34dc9bcde10052362a513420733a52b5f657aac597f077b7b`
- `notlar/TANIM_esma_h14.md` (sürüm 2) SHA-256: `0d95098118e3ef9fe9f3c2573526eb27c62b2729a3b5270a36774327585b59de`
- Bağımsız H2 uygulaması (denetçinin yazdığı; md. 33c): `betikler/denetim/h2_bagimsiz.py` SHA-256 `13fda4f1c8cfdfefaec6418bdf17e908a65f4cf8901ca2645d472028f80695e3`. Yapay veride ana betikle karşılaştırma: havuz, 3×2 tablo, gözlenen ln(OR)'ler, §5 Notu tetiği, etkin örneklem, tablo dışı sayılar BİREBİR; aynı permütasyon indeksleriyle (gerçek koşu tohumu [20261205, 2, 0], parti 4000) sayım ve p'ler BİREBİR; bağımsız akışlarla null dağılımı dağılımca aynı; kenar durumlarının hepsinde uyum. Uyuşmazlık yok.
- Fark denetimi (428a37e → 8db50a3): dayanağı olmayan değişiklik yok; H2 hesabına ton eşlemesi dışında dokunulmamış; H1 / H3 / H4 hesapları, parti boyları, tohum şeması, P değişmemiş (ortak 690 sayısal çıktı yaprağı yapay kipte birebir aynı). Ton eşlemesi reçeteyle birebir; ton 187 / 274 / 122 / 47 / 6 / 0, mühür 636 / 629.
- Ortam: python 3.13.18 · numpy 2.5.3 · scipy 1.18.1 · 2 çekirdek. Süre tahmini 15-25 dk.
- **Koşu komutu** (cwd = calisma; önce iki SHA doğrulanır ve `esma_h14_*.json`, `elenenler.json` dosyalarının bulunmadığı görülür): `sha256sum esma_h14.py TANIM_esma_h14.md && python3 esma_h14.py --kos 2>&1 | tee esma_h14_kosu.txt`
- **Bilinen yazım kusurları (dosyalara dokunulmadan kayda geçer; hesabı etkilemez; denetim 12):** TANIM §4 Null'daki "(tablo toplamı permütasyona göre değişir)" olgusal olarak yanlıştır — sûre içi karıştırma ton sayılarını korur, H2a tablosunun toplamı sabittir; değişen tabloya giren ayet kümesi ve A / R sütun toplamlarıdır. TANIM §4'te "hüküm tek test üzerinden" ve §8'de "H2 birleşik hükmü" ifadeleri eski statüden kalmadır (H2 hükümsüz; §2.8 geçerli). TANIM §0'daki "(assert)" betikte yorum satırıdır (betik `esma_kayit.json`'ı hiçbir yerde açmaz). Betikte: `_meta.hukumsuz_testler` birleşik kipte de H2a / H2b yazar; kol 11-13 ve 21 kayıtlarında `ozdes` / `duzey` alanı yok; ara JSON dört ana test bittikten sonra yazılır (H4 sırasında çökülürse H1-H3 dosyada olmaz); yapay kip koruması modülün içe alınıp `veri()`'nin doğrudan test işlevlerine verilmesini engellemez; `tabakali_perm`'deki kuramsal yuvarlama (≈ 1e-28) bilerek bırakıldı.
- Not: md. 33c'deki bağımsız yeniden yazım bu SHA üzerinde, dondurma kaydından hemen önce yapıldı; SHA değişmediği sürece geçerlidir.
- Bu satırdan sonra betik ve tanım DEĞİŞMEZ. Koşu tektir; zamanı kullanıcı kararıdır. Çökme olursa ham çıktı saklanır ve bağımsız denetçiye bildirilmeden hiçbir şey değiştirilmez.

### 8.15 SONUÇ — H1, H2a, H2b, H3, H4 (2026-12-05, TEK KOŞU; 14:16:31Z – 14:39:07Z; 1352 sn)

Betik `esma_h14.py` (f94a41aa…) ve tanım `TANIM_esma_h14.md` sürüm 2 (0d950981…) dondurulmuş hâlleriyle; çıktı `_meta`'sındaki SHA'lar aynı. Çökme yok; yeniden koşu yok. Çıktılar değiştirilmeden: `ciktilar/esma_h14_ana.json`, `esma_h14_kollar.json`, `esma_h14_ara.json`, `esma_h14_kosu.txt`; `tablolar/elenenler.json`. Eşikler: yerel 0,01 · global 0,05 / 1040 = 0,0000481. P = 420.000 (kollar 20.000).

| test | gözlenen | null ortalaması [%2,5 – %97,5] | #{null ≥ gözlenen} | p (tek yönlü) | statü / hüküm |
|---|---|---|---|---|---|
| **H1** R payının sûreler arası ağırlıklı varyansı | 0,004854 | 0,001855 [0,001449 – 0,002328] | 0 | 0,0000024 | doğrulayıcı — **desteklendi** (global eşik) |
| H2a celâl ↔ cemâl, ln(OR) | 1,4918 | 0,9375 [0,4204 – 1,5350] | 13.814 | 0,0329 (iki yönlü 0,0658) | HÜKÜMSÜZ (körlük bozuk) — yerel eşiği geçmiyor |
| H2b denge ↔ cemâl, ln(OR) | 1,0215 | 0,6184 [0,2925 – 0,9482] | 4.298 | 0,0102 (iki yönlü 0,0205) | HÜKÜMSÜZ (körlük bozuk) — yerel eşiği geçmiyor |
| H3 merkez payı farkı | 0,2036 | 0,0437 [0,0094 – 0,0788] | 0 | 0,0000024 | HÜKÜMSÜZ — **kol 1'de etki kayboldu: tanımsal örtüşme; bağımsız destek yok** |
| **H4** en iyi ağırlıklı siluet (k = 2) | 0,2180 | 0,2183 [0,1831 – 0,2508] | 218.040 | 0,519 | doğrulayıcı — **desteklenmedi** |

**H1.** 6133 ayet, 114 sûre, R sınıfı 629 ayet (p̄ = 0,1026); gözlenen / null = 2,62. Kollar: tekrarlar dahil 0,00636 (p = 0,00005 — 20.000 permütasyonun tabanı), nakarat2 0,00485 (p = 0,00005), son geçiş 0,00487 (p = 0,00005); e_oto, e_suzgec, belirsiz → denge, alt sınıf kollarında girdi özdeş. **'Kırılgan' değil.** *Zorunlu yorum sınırı (koşudan önce yazıldı; §8.14-9, -17g, -21):* bu null ayetleri sûreler arasında değiştirilebilir sayar; kontrol korpusu olmadan bu sonuç yalnız **"R sınıfı ayetlerin payı sûreden sûreye rastlantıdan fazla değişiyor"** diye okunur — Rab kullanımına özgü bir düzenin kanıtı değildir.

**H4.** Seçilen k = 2; atılan bileşen yok; gözlenen siluet null ortalamasının hafifçe altında (işaret −). Kollar: tekrarlar dahil p = 0,571 · nakarat2 0,516 · e_oto 0,868 · e_suzgec 0,714 · belirsiz → denge 0,902 · son geçiş 0,533 · alt sınıf 0,239 · kısa sûreler dışarıda (6023 ayet) 0,171. Hiçbir kolda yerel eşik geçilmedi; **'kırılgan' değil.** Sûre profilleri, tabakalı karıştırmadan beklenenden daha belirgin kümelenmiyor.

**H2 (hükümsüz; betimleme).** Havuz 453 ayet / 64 sûre; tablo (ton × sınıf): cemâl A 98 · R 35 | denge A 196 · R 25 | celâl A 92 · R 7. §5 Notu tetiklenmedi (en küçük hücre 7). Tablo dışı: karma 40, belirsiz 6, eksik 0, AR 25, E 105. `ton_kismi` 79 mühür. **Etkin örneklem yalnız 16 sûre / 169 ayet.** Sûre içi null'ın ortalaması sıfırdan uzak (0,94 ve 0,62): havuz düzeyindeki ilişkinin büyük kısmı sûreler arası yığılmadan gelir; sûre içinde kalan fark her iki testte de yerel eşiği (0,01) geçmiyor. Betimleme düzeyi: 'yok'. Kollar (p): e_oto H2a 0,164 · H2b 0,0035; e_suzgec 0,025 · 0,018; belirsiz → denge 0,032 · 0,0098; son geçiş 0,032 · 0,010; alt sınıf 0,043 · 0,019; tekrarlar dahil ve nakarat2 özdeş. İşaret bütün kollarda artı. (Koşudan önce görülen gözlenen değerler — 1,49178 ve 1,02146 — gerçek koşuyla aynı çıktı: ton eşlemesi düzeltmesi H2 havuzunu değiştirmemiş.)

**H3 (hükümsüz; tanımsal örtüşme ölçümü).** Bantlı 1826 ayet (merkez 154, orta 1016, çeper 656), mühürlü 359, 20 tabaka, etkisiz 13 ayet. 154 merkez ayetin **83'ü** bandını yalnız ilâhî esmâ tokeninden alıyor. Örtüşme kolları: **kol 1 (ilâhî esmâ tokenleri çıkarılınca): bantlı 1668, merkez 72, fark −0,0153, p = 0,919 → etki kayboldu**; kol 2 (Rab çıkarılınca; çeper yok) fark 0,234, p = 0,00005; kol 3 ('abd çıkarılınca) fark 0,210, p = 0,00005. Öteki kollar: tekrarlar dahil 0,200; e_oto 0,137; e_suzgec 0,206; son geçiş 0,201; alt sınıf 0,204 (hepsi p = 0,00005). Sonuç, koşudan önce yazılan kurala göre: mühürlü ayetlerin merkeze kayması, mühürü üreten tokenin ('hakîm') aynı zamanda merkez bandını üretmesinden ibarettir; **mühür ile lafza yakın kavramlar arasında bağımsız bir ilişki gösterilemedi.** Merkez ve çeper bantları tek kavramdır (hüküm; Rab).

**Özet.** Beş testten hüküm alan ikisi: H1 desteklendi (zayıf null sınırıyla), H4 desteklenmedi. H2a, H2b ve H3 hükümsüzdür; H2'de sûre içi etki yerel eşiği geçmedi, H3'ün etkisi tanımsal örtüşmedir. Global payda 1040; test sayısı 5.

Dipnot: Fâtiha 1:1 (besmele) ön-kayıt §3 gereği ayet olarak sayıldı: A sınıfı, mühürlü (rahmân + rahîm). Öteki 112 besmele sayılmadı.

### 8.15a Koşu sonrası bağımsız denetim (denetim 13) ve §8.15'e ekler (2026-12-05)

Denetim hükmü: **koşu GEÇERLİ; sonuç kaydı şu eklerle geçerli.** Betik ve tanım dondurma commit'inden beri değişmemiş; çıktı `_meta`'sı, 13 girdi SHA'sı ve çıktı dosyaları tutarlı; tek koşunun izi var, ikinci gerçek koşu yok. Denetçi dondurulmuş betiği kendi kopyasında tam koştu: ana çıktının 155, kol çıktısının 628 sayısal yaprağı (süre alanı dışında) BİREBİR aynı. Bağımsız hesaplar: H1 gözlenen değeri betik kullanılmadan son haneye kadar aynı (kendi 40.000 permütasyonunda null'ın en büyüğü 0,002918 < gözlenen 0,004854); H2 `h2_bagimsiz.py` ile tablo, ln(OR)'ler ve p'ler aynı (0,0339 / 0,0102); H3 ve kolları aynı; H4 silueti sklearn ile aynı (0,2180054; kümeler 77 / 37). Hükümler kurallara uygun. Hiçbir sayı ya da hüküm değişmez; aşağıdakiler §8.15'e EKLENİR:

- **H3 zorunlu körlük cümlesi (TANIM §5; §8.15'te eksikti):** H3'ün gözlenen yönü tanım kararlarından önce biliniyordu; koşudan önce görülen fark (0,204; §8.14-20) gerçek koşuyla aynı çıktı (0,20360). H3'ün iki yönlü p'si 0,0000048. H3'te nakarat2 ve belirsiz → denge kolları ana analizle özdeştir. Kol 1'de karıştırmanın etkisiz kaldığı ayet 87 / 1668.
- **H2b'nin sunumu (düzeltme):** "her iki testte de yerel eşiği geçmiyor" yalnız ANA analiz için doğrudur. H2b ana p = 0,0102 eşiğin **hemen üstündedir** (sayım 4.298; eşik için ≤ 4.199 gerekirdi; Monte Carlo %95 aralığı ≈ 0,0099 – 0,0105; özgün §6 eşiği 0,0125 ile geçerdi — 0,01'e sıkılaştırma koşudan önce yazılmıştı, §8.14-17b). İki kolda H2b eşiğin ALTINDADIR: e_oto p = 0,0035; belirsiz → denge p = 0,0098. **H2 hüküm alsaydı H2b 'kırılgan' etiketi alırdı.** H2a hiçbir kolda eşiği geçmez.
- **H2'nin yorumu (ton düzeltmesi):** havuzdaki 64 sûrenin 48'inde (284 ayet) karıştırma etkisizdir, 33 sûre yalnız A sınıfı taşır; sûre içi null'ın yüksek ortalaması kısmen mekaniktir. Etkin 16 sûrede ham ln(OR) 1,58 / 1,35'tir. Doğru ifade "sûre içinde ilişki yok" değil, **"16 sûre / 169 ayetlik güçle gösterilemedi"**dir. H2a ve H2b aynı cemâl grubunu kullanır; bağımsız değildir.
- **H3'ün yorumu:** §8.15'teki "… üretmesinden ibarettir" ifadesi yerine "… üretmesiyle açıklanır" okunur. Kol 1'in null aralığı [−0,027; +0,035]: ≈ 0,04 üstü bir fark görülürdü; kayıp güç kaybından değil (merkez ∧ mühürlü ayet 89'dan 6'ya düşer).
- **H4 yorum notları** (§8.14-9) H4 desteklenmediği için hükümsüz kalır.
- **H1 — betimleyici ayrıştırma (ÖN-KAYITLI DEĞİL; denetçinin kendi koduyla, P = 20.000):** etki yaygındır, birkaç sûreye dayanmaz. En çok katkı yapan 1 / 3 / 5 / 10 / 20 sûre çıkarılınca gözlenen / null 2,51 / 2,35 / 2,09 / 1,69 / 1,30 (p: taban, taban, taban, 0,0001, 0,026). Tabakaya Mekkî / Medenî eklenince 1,57 (p taban); yalnız Mekkî 1,71; yalnız Medenî 2,20 (p = 0,0027). Sûre boyuna göre: ≤ 20 ayet 1,08 (p = 0,32) · 21-60 ayet 2,03 · > 60 ayet 4,56. İlk on katkı (R / n): İsrâ 28/111, Kehf 26/109, A'râf 41/205, Nisâ 2/176, Secde 9/30, Tevbe 1/129, Hûd 24/123, Sebe 13/54, Cin 8/28, Nûr 0/64 (toplam %47); varyansın %58'i R'si yüksek, %42'si R'si düşük sûrelerden. Rahmân'ın katkısı yoktur (tekilde 5/47 ≈ p̄); tekilleştirme tutucu yöndedir. Mekkî / Medenî farkı varyansın %16,5'idir. **Bu bakış §8.15'teki sınırı kaldırmaz:** null zayıftır; kontrol korpusu olmadan sonuç yalnız sûreler arası değişkenliktir.
- `tablolar/elenenler.json` tutarlı (bantsız 4307).

- *(Denetim 14 eki, 2026-12-05)* H1 sonrası sınıf bazında keşif tablosu (ön-kayıtlı değil; hükmü değiştirmez): `notlar/KESIF_h1_sonrasi.md`; kontrol sorusu BEKLİYOR (KARARLAR md. 36).

## 9. Dondurma kaydı

- dondurma tarihi: **2026-09-28** (sûre 33 tur sonu; okunan 2398 / 6236 ayet)
- commit: `b58c430c3a2ba8e8056f8d590f3001d7be303d5c` (2026-09-28 19:08:40 +0300; dondurulmuş içerik bu commit'tedir)
- `esma_listesi.json` SHA-256: `19fb1b12d6745b1c75c14d3411e4c2037b9fac84bc9794885c1b4dfd7e2aca1e`
- `esma_ton.json` SHA-256: `1e01912d59e48990bda16dd7e9e4f850b301033053d080a47798c2dc3bf3c1f0`
- doğrulanmış esmâ seti boyutu / düşen girdiler: **72 / 0** (D2 eşlemesi: `هادٍ`→`هاد`, `حَىّ`→`حَيّ`; yalnız N)
- ana tanımlar: nakarat `nakarat3` (D1) · ton `esma_ton.json` (D3) · esmâ bayrağı `e_suzgec`, eşiği geçemezse `e_el` (D4)
- testler: H1-H4 **koşulmadı** *(dondurma anı kaydı; koşu 2026-12-05, §8.15)*; tam okuma bitince, global Bonferroni paydasıyla
- bundan sonraki her değişiklik §8'e tarih, gerekçe ve etkiyle yazılır
