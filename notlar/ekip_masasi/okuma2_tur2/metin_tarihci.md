# Okuma 2 şeması, tur 2 — `metin_tarihci` kartı: metin katmanı

2026-12-08. Öneridir, karar içermez. Bağlayıcı: md. 83 (83a, 83b), 84, 85e, 85l, 86, 87b. Örnekler sûre 37 dışından. Kur'an üzerinde istatistik
hesaplanmadı; örnek dizgiler `metin_taban.metin(s, a, "ana")`dan kopyalandı. İlk okumanın ayet kayıtlarına bakılmadı.

## A. Alanlar (ayet başına; kelime alt kaydı yalnız kıraat ve rasm için)
| alan | tanım | değer kümesi | birim | zorunlu | kural / el | körlük notu | örnek |
|---|---|---|---|---|---|---|---|
| `adres` | sûre:ayet (Kûfe sayımı) | `s:a` | ayet | evet | kural: `metin_taban.tum_ayetler()` | okuyucu görmez (bkz. B); kayıtta var | `2:5` |
| `birim_no` | okuyucuya gösterilen opak sıra no | `B0001…` | ayet | evet | kural: girdi betiği | okuyucu yalnız bunu görür | `B0005` |
| `metin_sha` | `sha256(metin(s,a,"ana"), UTF-8)` | 64 hex (görüntüde 12 önek) | ayet | evet | kural: `betikler/metin_taban.py` (`sha_metin`) | körlüğü etkilemez | — |
| `kol` | kaydın dayandığı kol | `ana` · `disli` | ayet | evet | kural | okuyucuya hep `ana` | 12:39 → `ana` (md. 86: tatvîlsiz) |
| `taban_sha` | birleşik ana kol SHA'sı (oturum başlığında, ayette yinelenmez) | 64 hex | oturum | evet | kural: `birlesik_sha("ana")` | — | `taban_kunyesi.json` ile aynı olmalı |
| `kiraat_bayrak` | on kıraatte (Neşr tarîki) en az bir râvîde Hafs'tan farklı ferş | `bilinmiyor` · `yok` · `var` · `belirsiz` | ayet | evet | kural: `tablolar/kiraat_bayrak.json` (onaylanırsa) ile birleştirme | okuyucu görmez (bkz. C) | 1:4 مَٰلِكِ → kaynak gelince `var` beklenir (bellekten); şimdilik `bilinmiyor` |
| `kiraat_kayit` | bayrağı doğuran kayıtların id listesi | `[KB-…]` | kelime | `var` ise | kural | — | — |
| `rasm_ozel` | kod noktasından çıkarılabilen rasm / dabt özelliği | liste: `sifir-mustatil` (۟ U+06DF) · `sifir-mudevver` (۠ U+06E0) · `hanceri-elif` (U+0670) · `kucuk-vav/ya` (U+06E5/06E6) · `ziyade-elif` | kelime | evet (boş liste geçerli) | kural: yeni betik, girdi ana kol | körlüğü etkilemez | 2:5 أُو۟لَٰٓئِكَ → `sifir-mustatil`; 27:21 لَأَا۟ذْبَحَنَّهُۥٓ → `ziyade-elif` |
| `rasm_kaynakli` | kod noktasıyla çıkmayan rasm özelliği: maktû' / mevsûl, bölgesel mushaf farkı, md. 83b bitişik yazım | liste + kaynak | kelime | hayır | kural, kaynak tablosundan; kaynak yoksa `bilinmiyor` | — | 2:181 بَعْدَمَا → `bitisik (md. 83b bilinen sınır)` |
| `add_farki` | ayet sınırı Kûfe dışı sayımlarda (Medine I/II, Mekke, Basra, Şam, Hıms) farklı mı | `bilinmiyor` · `yok` · `var:{sayım: sınır}` | ayet | evet | kural, kaynak tablosundan (ör. ed-Dânî, *el-Beyân fî addi âyi'l-Kur'ân*; künye bellekten, **dış kaynak kararı yok**) | — | 1:1, 1:7 ve 2:1 الٓمٓ sayım farkı taşır (bellekten) → şimdilik `bilinmiyor` |
| `nuzul` | iniş yeri / sırası | `null` | ayet | alan var, değer boş | md. 85l: Okuma 2'de boş | okuyucu doldurmaz | `null` |
| `kaynagi_tanidi` | okuyucunun beyanı: metni tanıdı mı | `hayir` · `kuran` · `sure` · `sure_ve_ayet` · `beyan_yok` | ayet | evet | okuyucu | beyan; serbest metne yazılmaz | `sure_ve_ayet` |
| `tahmin_adres` | okuyucu tanıdıysa tahmin ettiği adres | `s:a` · boş | ayet | `kaynagi_tanidi ≠ hayir` ise | okuyucu | — | `2:5` |
| `tanima_dogru` | tahmin = gerçek adres mi | `dogru` · `yanlis` · `yok` | ayet | evet | kural, okuma bittikten sonra | okuyucuya geri bildirilmez | — |

Notlar: `bilinmiyor` ile `yok` ayrıdır; `yok` ancak sûrenin ferşi (ya da âdd listesi) kaynakta baştan sona okunmuşsa yazılır. Metin katmanının
bütün alanları "önceki bilgi"dir, ölçüm değildir. Okuyucunun doldurduğu tek metin alanı tanıma beyanıdır.

## B. Okuyucuya verilen metin
- **Metin:** düzeltilmiş ana kol, `metin_taban.metin(s, a, "ana")`. md. 86 uygulandıktan sonra taban dondurulur. Girdi bu dondurulmuş SHA'dan üretilir.
- **Dabt:** hareke, küçük harfler ve ۟ / ۠ işaretleri verilir. Bunlar Hafs okuyuşunun kendisidir; çıkarılırsa i'râb tahmine dönüşür.
  Vakıf işaretleri (ۖ ۗ ۚ ۛ …) da dabt katmanıdır. Ancak cümle bölmesi konusunda editörün yorumunu taşırlar → karar adayı 1.
  Bölüm / secde işaretleri ۞ (U+06DE) ve ۩ (U+06E9) metinde var. Konum bilgisi sızdırdıkları için çıkarılması önerilir.
- **Adres:** sûre adı, sûre numarası ve ayet numarası gösterilmez. Okuyucu yalnız `birim_no` görür (korpus dilbilimcinin önerisi).
  Pilotta uygulanabilir: tek sûre sırayla okunur, bağlam korunur. Eşleme tablosu (`birim_no` → `s:a`) okuyucuya verilmeyen ayrı bir dosyadır.
  Sınır: dil modeli metni yine de tanır. Gizleme tanımayı engellemez, yalnız kayıt altına alır (`kaynagi_tanidi`, `tanima_dogru`).
- **Üretim:** girdi elle yazılmaz. Önerilen betik `betikler/okuma2_girdi.py` (salt okur) şunları üretir: girdi dosyası, gizli eşleme ve bir manifest.
  Manifest şunları taşır: `taban_sha`, girdi SHA256, çıkarılan kod noktası listesi, betik SHA'sı. Denetçi her oturum başında manifesti betikle doğrular.

## C. Kıraat bayrağı ne zaman doldurulur
- **Okuma sırasında doldurulmaz.** Bayrak okuma bittikten sonra kuralla birleştirilir: `adres` + `metin_sha` anahtarıyla `kiraat_bayrak.json`'dan gelir.
  Okuyucu bayrağı görmez. Görürse dikkati "farklı okunan" ayetlere kayar; bu da okumanın kendisini değiştiren bir işarettir.
- Her okuma kaydına şu not düşülür: **"i'râb Hafs okuyuşuna göre"**.
- **Kaynak Okuma 2'den önce gelmezse:** bütün değerler `bilinmiyor` kalır ve okuma beklemez. Birleştirme sonradan ucuzdur; yeniden okuma gerekmez.
  Bir istisna var: bayrağı `var` olan ve dilbilimcinin "i'râb / anlam kıraate göre değişir" dediği ayetler. Bunlar için ayrı ön-kayıtla küçük bir ek tur yapılabilir.
- Kayıt `metin_sha` ile bağlıdır. Taban sonradan değişirse uyuşmazlığı betik yakalar; kayıt yeniden denetime düşer.

## D. Riskler ve sorular
**Riskler:**
- Hareke tanımayı kolaylaştırır (ezber); körlük kısmidir.
- Vakıf işaretleri i'râbı yönlendirebilir; ayrışmaların bir bölümü vakıftan gelebilir.
- md. 86 uygulanmadan girdi üretilirse 12:39 / 12:41 eski biçimle okunur. Girdi, taban dondurulduktan sonra üretilmeli.
- `bilinmiyor` değeri analizde `yok` sayılırsa sahte null sonuç çıkar.
- `ziyade-elif` gibi etiketlerin kod noktasından çıkarılması yanlış eşleşebilir. Kural tablosu örneklemle denetlenmeli.
- Âdd ve maktû' / mevsûl için dış kaynak kararı yok. Bu alanlar Okuma 2 boyunca `bilinmiyor` kalabilir.

**Dilbilimciye:**
- (1) Vakıf işaretsiz bir metinde i'râb kararlarınız değişir mi? Pilot öncesi küçük bir deneme ister misiniz (sûre 37 dışında)?
- (2) Bayrak gelince `dilbilim_notu` (kıraate göre i'râb / kök değişimi) sizden. Ek turun eşiğini siz mi önerirsiniz?
- (3) Okuyucu kaydının sözcük birimi morph mu, boşluk tokeni mi (2:181 بَعْدَمَا)?

**Korpus dilbilimciye:**
- (1) Kontrol metni aynı dabt düzeyinde mi verilecek (tam harekeli ve vakıflı)? Simetri bozulursa okuyucu etkisi karışır.
- (2) `kaynagi_tanidi` ve `tahmin_adres` kontrol metninde de aynı biçimde tutulsun mu?
- (3) `birim_no` gizlemesi kontrol tarafında da uygulanacak mı?

## E. Sabah kuyruğu için karar adayları
1. **Okuyucu metninde vakıf işaretleri** — Seviye 3 (metin tabanı / usul).
   - (a) Taban olduğu gibi verilir: hareke + vakıf işaretleri. Yalnız ۞ ve ۩ çıkar.
   - (b) Hareke verilir, vakıf işaretleri çıkarılır.
   - (c) Yalnız rasm verilir (harekesiz).
   - **Eğilim: (a).** Hareke ile vakıf aynı Medine dabtıdır; birini ayırmak yeni bir türev metin demektir. Vakıf etkisi riski kayda geçer.
   - Sade: (b) seçilirse okuyucu cümle sınırlarını kendisi bulur; tanıma ve i'râb farkı artabilir.
2. **Adres gösterimi** — Seviye 3 (körlük usulü, md. 85e ayrıntısı).
   - (a) Sûre adı ve numaraları gizli; yalnız `birim_no`; eşleme ayrı dosyada.
   - (b) Ayet numarası görünür, sûre adı gizli.
   - (c) Tam adres görünür.
   - **Eğilim: (a).** Tanıma yine de olur, ama gizleme tanımayı beyan edilebilir ve sınanabilir kılar.
3. **Kıraat bayrağının zamanı** — Seviye 3.
   - (a) Okuyucu görmez; bayrak kaynak gelince kuralla birleştirilir; o zamana kadar `bilinmiyor`; okuma beklemez.
   - (b) Okuma 2 kaynak gelene kadar bekler; bayrak okuyucuya verilir.
   - (c) Okuyucu bayrağı görür; kaynak gelmezse `bilinmiyor` kalır.
   - **Eğilim: (a).**
