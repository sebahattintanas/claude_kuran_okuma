# ÖN-KAYIT EKİ — aday 435 yeniden testi (konum-eşli null) için ek katmanlar

Tarih: 2026-10-06 (sûre 37 oturumu; kullanıcı kararı). Bu belge `ONKAYIT_esma_katmanlari.md` §4.4'teki **kapı koşulunu** (35 kavramlık gradyanın konum-eşli null ile yeniden testi, aday 435 borcu) DEĞİŞTİRMEZ; o belge dondurulmuş kalır. Burada yalnız aynı teste EKLENECEK raporlama katmanları, test koşulmadan ve tam okuma bitmeden sabitlenir.

## 1. Değişmeyenler
- Birincil ölçü ve kapı kararı: `ONKAYIT_esma_katmanlari.md` §4.4'teki tanımla (lafza en yakın kelime mesafesi, konum-eşli null). Kapıyı yalnız bu ölçü açar ya da kapar.
- Aşağıdaki ekler İKİNCİL'dir: kapıyı açamaz, kapatamaz, bant eşiklerini (≤5 / 6–20 / >20) değiştiremez. Ayrı tablo olarak raporlanır; ikincil testlerin sayısı (aşağıda 3 ek × katman) raporda açıkça yazılır ve tek tek anlamlılık iddiası Bonferroni düzeltmeli verilir.
- Null modeli her ekte aynı: konum-eşli permütasyon (aday 435), birincil testle aynı tohum ve permütasyon sayısı.

## 2. Ek A — iki yönlü mesafe (aday 1027)
Her kavram tokeni için, sûre içinde ve sûre sınırını geçmeden:
- **geri mesafe** ("lafızdan beri"): önceki lafız tokenine kelime sayısı;
- **ileri mesafe** ("lafza kadar"): sonraki lafız tokenine kelime sayısı.
Önünde (ya da arkasında) sûre içinde lafız olmayan token o yönün hesabına girmez; dışlanan sayısı raporlanır. Kavram başına iki medyan ve iki konum-eşli p. Duyarlılık: §4.3 mühür tokenleri (e_el = ilahi olan mühür kalıbı) dışlanarak yeniden (1027 karıştırıcısı).

## 3. Ek B — taşıyıcı duyarlılık katmanları (aday 1025)
"Lafız" çapası dört iç içe katmanla genişletilir; her katman Ek A ile birlikte koşulur:
- **K0** yalnız lafız — defter lafız alanı (LEM اللَّه). Birincil testle aynı çapa.
- **K1** K0 + Rab (defter Rab alanı) + tanrısal 1P. Tanrısal 1P = konuşanı Tanrı olan ayetlerdeki 1P eki. Bu işaret tam okuma bitince, e_el turuna benzer TEK bir turda, okuma kayıtlarındaki ◈A/◇ alanlarından elle konur; işaretlenemeyen ayetler K1'den dışlanır ve sayıları raporlanır.
- **K2** K1 + edilgen fiil (defter `pas`, PASS etiketi). Aday 1037'deki morfoloji tutarsızlığı (mâte 'mit-' biçimi, 6 PASS token) onarılmadıysa bu 6 token K2'den DIŞLANIR.
- **K3** K2 + gönderge-esmâ: yalnız e_el = 'ilahi' olan esmâ tokenleri (aday 1031); e_oto tek başına yetmez.
Sen/O zamir göndergesi (1025'te adı geçen) araç olmadığı için hiçbir katmana girmez; bu eksik raporda yazılır.

## 4. Ek C — nakarat sınırlı aralık işareti (aday 1032)
Her istatistikten önce: iki sınır lafız tokeninin İKİSİ de aynı nakarat3 kalıbının içinde olan aralıklar "nakarat sınırlı" işaretlenir. nakarat3 tanımı defterdeki gibi sûre içidir. Birincil ve tüm ikincil sonuçlar iki kez verilir: (i) tüm aralıklar, (ii) nakarat sınırlılar hariç. İşaretli aralık sayısı ve kelime payı raporlanır.

## 5. Açık bağımlılık
- Aday 1030 KARARLANDI (2026-10-06, kilitten önce): vokatif Allâhümme (5 token) lafız SAYILMAZ; K0 = defter lafız alanı, değişmez. Tokenler `tablolar/lafiz_vokatif.json` bayrağıyla ayrı tutulur ve her katmanın raporunda 'vokatif lafız komşuluğu' olarak ayrıca işaretlenir; hiçbir katmana çapa olarak girmez.

## 6. Sıra
Tam okuma biter → süzgeç → geriye dönük e_el turu → süzgeç doğrulaması → tanrısal 1P işaret turu (K1 için) → aday 435 yeniden testi: birincil + Ek A/B/C → H1-H4 (H3 kapısı birincil teste bağlı).

## 7. Kilit
Bu belgenin commit hash'i: **0793015** (2026-10-09 11:15 +0300; içerik o commit'teki hâliyle birebir aynı — yalnız bu satır sonradan dolduruldu). İçerik bundan sonra değiştirilmez; sapma §8'e.

## 8. Sapmalar
### 8.1 Sıra sapmaları (2026-12-05; bağımsız denetim 4'ün bulgusu, kullanıcı onayı "Denetçi sırasıyla ilerleyelim")

- **(i) Birincil test eklerden ve 1P turundan önce koşuldu.** §6 "tanrısal 1P işaret turu → aday 435 yeniden testi: birincil + Ek A/B/C" der. Birincil (kapı) testi 2026-12-04'te tek başına koşuldu (`ONKAYIT_esma_katmanlari.md` §8.11-§8.12; 5 / 35 anlamlı, kapı açık). 1P turu yapılmadı, Ek A / B / C koşulmadı.
- **(ii) Ek C'nin birincil teste dönük kolu eksik.** §4 "Birincil ve tüm ikincil sonuçlar iki kez verilir: (i) tüm aralıklar, (ii) nakarat sınırlılar hariç" der; birincil yalnız (i) ile yayımlandı. Kapı kararını değiştirmez (§1); (ii) kolu Ek A / C betiğiyle birlikte koşulacak.
- **(iii) Ek ikiye bölünüyor.** 1P gerektirmeyen Ek A (K0 düzeyi) ve Ek C, H1-H4'ten ÖNCE koşulur; Ek B'nin K1-K3 katmanları 1P turundan sonraya kalır.
- **Etki ve önlem:** kapı sonucu bilinirken ekler koşulacak. Ekler mekanik ve kilitlidir; betikleri H1-H4 betikleriyle aynı commit'te SHA ile dondurulur ve koşudan önce bağımsız denetçice okunur. 1P turu elle yapıldığı için: kapalı işaret protokolü önceden yazılır, turu test sonuçlarını görmemiş ayrı bir ajan yapar.
- Tohum ve permütasyon: birincil testle aynı (10.000; 20261204), §1 gereği.

### 8.2 Eklerin H1-H4'ten sonraya bırakılması (2026-12-05; kullanıcı kararı "Ekler sonraya; önce H1-H4", karar defteri md. 31c)

- §8.1 (iii) "Ek A (K0) ve Ek C, H1-H4'ten ÖNCE koşulur" diyordu. Bağımsız denetim 10: §2 ve §4 betik yazmaya yetecek kadar tanımlı değil. Tanımsız noktalar: kavram kümesi (35 mi, kapıdan geçen 5 mi; D = 10 / 40 kolları); Ek A null'ında yönlü sûre içi mesafede lafzı olmayan kelimeler ve n eşlemesi; mühür dışlamasının kapsamı ve mühür tanımı (esmâ ön-kaydı §8.14-4 / -17l mi); Ek C'de `nakarat3` türü (yalnız 'tam' mı, 'ic' dahil mi) ve "kalıbın içinde"nin düzeyi (kelime / ayet); "nakarat sınırlılar hariç" kolunda tokenların nasıl düştüğü; ikincil testlerin Bonferroni ailesi; tohum indeksleri.
- **Karar:** ekler H1-H4'ten SONRA, bu noktalar kullanıcı kararıyla bu bölüme yazıldıktan sonra koşulur. Ekler ikincildir; kapıyı ve bantları değiştiremez (§1).
- **Bulaşma notu:** ekler H1-H4 sonuçları bilinirken tanımlanacak ve koşulacak; raporda böyle yazılır. H3 hüküm almadığı için (esmâ ön-kaydı §8.14-17d) eklerin H3 yorumuna katkısı yalnız betimleyicidir.

### 8.3 Tanımsız noktaların sabitlenmesi (2026-12-05 gece; kullanıcı kararları, karar defteri md. 43 a-g; ekler BETİKTEN ÖNCE)

H1-H4 sonuçları bilinirken tanımlandı (§8.2 bulaşma notu geçerli). Sekiz nokta:
- **Kavram kümesi ve dilim (43a):** kapıdaki 35 kavramın TAMAMI (`bulgular/bulgu_allah_gradyan.json`, SHA-256 ecfbd90c…); yalnız D = 20; D = 10 / 40 kolları eklerde koşulmaz.
- **Ek A null'ı (43b):** null havuzu yöne göre süzülür — o yönde sûre içi mesafesi tanımlı köklü kelimeler; n = kavramın o yöndeki geçerli token sayısı; dilim profili geçerli tokenlerden.
- **Mühür duyarlılığı (43c, teyit):** mühür = `ONKAYIT_esma_katmanlari.md` §8.14-4 / -17l; dışlanan = mühür penceresinde e_el = ilâhî olan VE bir kavrama ait tokenler; aynı kelimeler null havuzundan da çıkar.
- **Ek C nakarat tanımı (43d):** yalnız `nakarat3` 'tam'; kelime düzeyi — iki sınır lafız tokeninin kendisi aynı kalıbın kelimeleri içinde.
- **"Nakarat sınırlılar hariç" kolu (43e):** işaretli aralığın içindeki kavram tokenleri ölçümden, aynı kelimeler null havuzundan çıkar; kalan mesafeler yeniden hesaplanmaz.
- **Bonferroni ailesi (43f) — SAPMA:** ikincil testler TEK aile, 280 test (Ek A K0 70 + Ek B K1-K3 210); eşik 0,05 / 280. Bu eşik 10.000 permütasyonla ulaşılamaz olduğundan ikincil testlerde permütasyon **100.000** (§1'den artış yönünde sapma). Duyarlılık kolları paydaya girmez; global paydaya girmez.
- **Test yönü (43h):** iki yönlü, kapı gibi; geri ve ileri ayrı p.
- **Lafız tokenleri (43i) — SAPMA:** Ek A null havuzunda lafız tokenleri YOK (kapıda vardı).
- **Ek C aralığı (43j):** iki sınır lafzın arasındaki kelimeler, sınırlar hariç.
- **Örnekleyici:** yerine koymasız örnek reddetmeli yöntemle (yinelenen indeksli satır yeniden çekilir); dağılım kapınınkiyle aynı, rastgele akış farklı.
- **Tohum (43g):** `default_rng([20261204, E, K, k, y])` (E: A 1, B 2, C-birincil 3; K: 0-3; k: 0-34; y: geri 0, ileri 1, birincil 2). Ek C'nin birincil kolu kapıyla aynı 10.000 permütasyonla.
- **Denetim 18 sonrası (43k; kullanıcı "Onay"):** Ek C 'tam' öbeklerin 'ic' geçişlerini de kelime aralığı kontrolüyle sayar (13 aralık / 410 kelime); mühür kolunda bütün mühür tokenleri (987), nakarat kolunda aralığın bütün kelimeleri hem kavramdan hem havuzdan çıkar (43c'deki daraltma geri alındı); iki kol ayrı uygulanır; Ek C birincil kolu kapı kararının korunup korunmadığını ve bandı raporlar; 'korunuyor' = aynı anlamlılık kararı; Ek C kelime payı paydası bütün akış; vokatif Allâhümme (§5) her kavram × yönde "ölçülen aralığın üzerinden geçen" token sayısı olarak raporlanır. Örnekleyici sapması (DÜŞÜK, denetim 18/7): yoğun dilimde (n·4 ≥ H ya da n(n−1) > H) rastgele anahtar yöntemi; dağılım aynı.
- **Dondurma (md. 44, 2026-12-05 23:11):** `betikler/ek435_AC.py` SHA-256 `1b188044757ea4a859a20231e57bfd5d9b3b364fc52e4303ed8af1ba62bae8af`. Tek koşu kullanıcı onayıyla.

### 8.4 SONUÇ — Ek A (K0) + Ek C (2026-12-05, TEK KOŞU; 20:12:07Z – 20:17:17Z; 308 sn; betik 1b188044…)
Çıktı `ciktilar/ek435_AC.json`, döküm `ciktilar/ek435_AC_kosu.txt`. Bulaşma notu geçerli (§8.2): kapı ve H1-H4 bilinirken tanımlandı. İkincildir; kapıyı ve bantları değiştiremez (§1). Eşik 0,05 / 280 = 0,000179 (Ek B'nin 210 testi henüz koşulmadı; payda yine 280). Koşu sonrası bağımsız denetim BEKLİYOR.

**Ek A, ana kol — eşiği geçen 7 test / 70:** hudûd ileri (n 14, medyan 1 / null 12, p 0,00002) · hüküm geri (168; 7 / 15; 0,00002) · ilim geri (710; 11 / 18; 0,00002) · 'غفر' geri (220; 8 / 16; 0,00002) · hidâyet geri (277; 13 / 20; 0,00014) · Rab geri UZAK (783; 31 / 23; 0,00004) · Rab ileri UZAK (803; 36 / 26; 0,00002). Yakınlık yalnız GERİ yönde (kavram lafızdan SONRA); ileri yönde yakın anlamlı kavram yalnız hudûd.
**Mühür kolu (987 mühür tokeni çıkarılınca):** hüküm (p 0,042), ilim (0,0015), 'غفر' (0,198) ve hidâyet (0,00078; yalnız 1 token düştü) eşiğin ALTINA iner — korunmuyor; hudûd ve Rab (iki yön) korunur. **Nakarat kolu:** bütün anlamlılar korunur; 'رسل' geri yalnız bu kolda eşiği geçer (ana 0,0014 → 0,00010).
**Ek C birincil kolu (nakarat sınırlılar hariç; D = 20; 0,05 / 35):** kapının 5 kararı ve bantları korunur (hüküm merkez; ilim, hidâyet, 'abd orta; Rab çeper); ek olarak **tekzîb** eşiği geçer (6 token düşer; medyan 23; p 0,00100; çeper) — kapıda geçmemişti.
Vokatif Allâhümme: ölçülen aralığın üzerinden geçen token toplamı 34 (bütün kavram × yön).

### 8.4a Koşu sonrası bağımsız denetim (denetim 20) ve §8.4'e düzeltmeler (2026-12-05)
Hüküm: **KOŞU GEÇERLİ.** Betik dondurmadan sonra değişmedi (SHA 1b188044…); `girdi_sha` 12 dosyada güncel; tek gerçek koşunun izi var. Denetçinin dondurulmuş betik kopyasıyla yeniden koşusu bütün sayısal yaprakları BİREBİR verdi (fark yalnız `sure_sn`). Bağımsız kodla n ve medyan beş kavram × yönde, mühür kolunda dışlanan sayılar ve 987 mühür tokeni aynı. Sayıların hiçbiri değişmez; §8.4 şu düzeltmelerle okunur:
- "Yakınlık yalnız GERİ yönde" yerine: **yakın anlamlı 5 testin 4'ü geri yönde (kavram lafızdan sonra); ileri yöndeki tek yakın sonuç hudûd.**
- **hudûd ileri yapısaldır:** 14 tokenin 12'sinde hemen sonraki kelime lafız — "ḥudūdu'llāh" tamlaması (2:187, 2:229 ×4, 2:230 ×2, 4:13, 9:112, 58:4, 65:1 ×2); öteki ikisi 4:14 (zamirli), 9:97. Konusal yakınlık değildir; n küçük.
- "Eşiğin ALTINA iner" yerine: **p eşiği aşar, anlamlılık kaybolur.**
- **Mühür kolu ikiye ayrılır:** hüküm (168 tokenin 86'sı mühür tokeni), ilim (149) ve 'غفر' (92) — geri yöndeki yakınlık büyük ölçüde mühür formüllerine dayanır (mühür tokenlerinin geri medyanı 3, havuzunki 19). **hidâyet** ayrıdır: yalnız 1 token (22:54:16, geri mesafe 1) düşer, gözlenen medyan 13'ten 14'e kayar; p'yi yükselten bu kesikli kaymadır (havuz değişimi ters yönde etkilidir). Ana sonuç eşiğe yakın ve kırılgandır (p 0,00014; eşik 0,000179); mühür formülüne dayandığı söylenemez.
- **'رسل' geri:** `korunuyor = False` burada KAZANIM yönünde bir karar farkıdır (ana kolda anlamsız, nakarat kolunda anlamlı); bulgu sayılmaz, kararsızlık işaretidir.
- **Ek C:** kapının 35 kararından **34'ü korunur**; **tekzîb** anlamsızdan anlamlıya geçer — yön UZAK; kapıda p 0,0020 (sınırda), D = 40'ta anlamsız, duyarlılık tutarsızdı; P = 10.000 çözünürlüğü kaba (0,0002 adım).
- **Sınır:** Ek B'nin 210 testi koşulmadan 280'lik aile eksiktir; bütün Ek A / C sonuçları ikincil ve bulaşmalıdır (§8.2), kapıyı ve bantları değiştirmez. Beş test p tabanında (0,00002); hidâyet eşiğe çok yakın. Hüküm, ilim, 'غفر' yakınlığı ve hudûd sonucu konusal "lafza yakınlık" diye okunmamalıdır.

### 8.5 Ek B (K1-K3) tanımları (2026-12-06; karar defteri md. 45-48; BETİKTEN ÖNCE; bulaşma notu §8.2 geçerli)
- **Çapalar:** K1 = lafız (2.699) + rabb lemmasının bütün tokenleri (975; 48a) + tanrısal birinci şahıs kelimeleri (`tablolar/p1_isaret.json`, nihai T, ölçüm dışı ayetler hariç: 2.149; md. 45-47); K2 = K1 + PASS etiketli fiil kelimeleri (1.151, aday 1037'nin 6 'mâte' tokeni hariç; §3); K3 = K2 + e_el = ilâhî esmâ tokenleri (§3).
- **Ölçüm dışı ayetler (45c, 48d):** en az bir B kelimeli 17 ayetin bütün kelimeleri K1-K3'te kavram tokenlerinden ve null havuzundan çıkar; bu ayetlerin birinci şahıs kelimeleri çapa olmaz; lafız, Rab, edilgen ve esmâ çapaları kalır.
- **Çapa ↔ kavram (45d):** her katmanda çapa olan kelimeler kavram tokenlerinden ve null havuzundan çıkar (Rab testleri tanımsız).
- **Kollar (48b):** ana, mühür hariç (987), nakarat hariç. **Nakarat aralıkları (48c):** her katmanın kendi çapa kümesiyle, 43d / 43j / 43k-1 / 43l kurallarıyla.
- Ölçü, null, p, P = 100.000, tohum [20261204, 2, K, k, y], Bonferroni 280, 'korunuyor', vokatif: 48e (Ek A ile aynı).
- **Ek B dondurma (md. 49, 2026-12-06 10:36):** `betikler/ek435_B.py` SHA-256 `59dadc467f5693dd86b0b4dd503def0363b7f668204d33dd364eb2d70b86bfee`. Ek değişiklikler: md. 48f (4 sahte PASS dışlandı — §3'ten sapma), 48g ('ozdes'), 48h-j.

### 8.6 SONUÇ — Ek B (K1-K3) (2026-12-06, TEK KOŞU; 07:36:58Z – 07:48:00Z; 660 sn; betik 59dadc46…)
Çıktı `ciktilar/ek435_B.json`, döküm `ciktilar/ek435_B_kosu.txt`. Bulaşma notu (§8.2) geçerli; ikincildir, kapıyı ve bantları değiştiremez. Eşik 0,05 / 280 = 0,000179; 280'lik aile şimdi tam (K0 70 + K1-K3 210; Rab'ın 6 testi tanımsız, payda küçülmedi). Koşu sonrası bağımsız denetim BEKLİYOR.
- **Null medyanı katmanla küçülür** (çapa sıklaşır): K0 ~15-26 → K1 9 → K2 8 → K3 7. Medyanlar küçük tamsayılar; test kaba ve tutucu.
- **Ana kolda eşiği geçen (yakın) testler:** K1 10 — hudûd ileri, hüküm geri, ilim geri, 'غفر' geri, hidâyet geri (0,00016), 'عبد' ileri (0,00012), 'دعو' ileri, 'رسل' geri, rahmet geri, âyet ileri (0,00014); K2 7 — hudûd, hüküm, ilim, 'غفر', hidâyet (0,00010), 'رسل', rahmet; K3 5 — hudûd, 'عبد' ileri, 'رسل' geri, 'كتب' geri, rahmet ileri (0,00016). Uzak yönde anlamlı test yok. Rab: K1-K3 tanımsız (bütün tokenleri çapa).
- **Mühür kolu:** K1 ve K2'de hüküm, ilim, 'غفر', rahmet (ve K1'de 'عبد') eşiği aşar — korunmaz; hudûd, hidâyet, 'رسل', 'دعو', âyet korunur. K3'te mühür kolu ana kolla özdeş ('ozdes'). K3'te (esmâ çapa olunca) ilim (0,049) ve 'غفر' (0,35) anlamlılığını kaybeder, hüküm (0,00086) ve hidâyet (0,00076) eşiğin üstüne çıkar.
- **Nakarat kolu:** bütün anlamlılar her katmanda korunur. İşaretli aralık K1 44 / 284 kelime, K2 43 / 247, K3 67 / 253.
- **Katmanlar boyunca sağlam (K0-K3 hepsinde anlamlı):** yalnız hudûd ileri (yapısal 'ḥudūdu'llāh' tamlaması, §8.4a). 'رسل' geri K1-K3'te anlamlı, K0'da değil (0,0014).

### 8.6a Koşu sonrası bağımsız denetim (denetim 24) ve §8.6'ya düzeltmeler (2026-12-06)
Hüküm: **KOŞU GEÇERLİ.** Betik dondurmadan sonra değişmedi (59dadc46…); `girdi_sha` güncel; dondurulmuş betiğin kopyasıyla yeniden koşu 7.811 sayısal yaprağın hepsini BİREBİR verdi; bağımsız kodla 210 testin hepsinde n, medyan, çapa_dislanan aynı; 48f-j doğru uygulanmış (4 sahte PASS etken fiil; aynı hata türünün tamamı 6 mâte + 4 + 3 'zidnâ'). Sayılar değişmez; §8.6 şu düzeltmelerle okunur:
- **Null medyanı:** K0 12-31 → K1 9-10 → K2 7-8 → K3 7-8. Gözlenen medyan null medyanına eşit olduğu için p = 1 çıkan test: K0 4, K1 12, K2 15, K3 21 — katmanla test kabalaşır ve tutuculaşır. p tabanında (0,00002) K0 5, K1 6, K2 5, K3 4 test.
- **Uzak yön:** K1-K3'te uzak yönde anlamlı test yok (K0'da Rab'ın iki testi uzak yönde anlamlı).
- **Mühür kolu:** "eşiği aşar" = mühür hariç kolda p eşiğin üstüne çıkar: K1 hüküm 0,0004 · ilim 0,0006 · 'غفر' 0,0045 · 'عبد' 0,0004 · rahmet 0,0014; K2 hüküm 0,0002 · ilim 0,0019 · 'غفر' 0,116 · rahmet 0,0015. K2'de 'كتب' geri TERS yönde korunmaz (ana 0,00040 → mühür hariç 0,00004).
- **Sınırda kararlar:** hidâyet geri K1 (0,00016) ve rahmet ileri K3 (0,00016) son anlamlı sayımda (null aşımı c = 7); âyet ileri K1 (c = 6) ve 'عبد' ileri K1 (c = 5) eşiğe yakın — Monte Carlo hatasına duyarlı.
- **Bileşim (45d):** K3'te esmâ tokenleri kavramdan çıkar (rahmet −171, ilim −167, 'غفر' −96, hüküm −91); K1'de T1P tokenleri ('رسل' −104, âyet −106, 'عبد' −46); K2'de PASS ('كتب' −14). K3'te anlamlılığın kaybolması esmâ dışı tokenlerde etki olmaması demektir; mühür kolu bulgusuyla aynı kaynaktan gelir, ondan bağımsız değildir.
- **Yapısallık:** 'رسل' geri (K1'de mesafe 1'deki 96 tokenin 80'i "Allâhi ve-resûlihî"), 'كتب' geri ("ûtû'l-kitâb", "âteynâ … el-kitâb"), âyet ileri ("âyâtu'llâh / âyâti rabbihim"), 'عبد' ileri ("'ibâdallâh") anlamlılıkları hudûd gibi tamlama ya da fiil-nesne bitişikliğidir. "Katmanlar boyunca sağlam" yalnız hudûd'dur ve o da yapısaldır (n = 14, medyan 1).
- **Meta:** çapa K1 5.823 · K2 6.961 · K3 8.024; PASS çapası 1.141 (§8.5'teki "1.151 … 6 hariç" ifadesi 48f'den öncedir; bkz. 48f).
- **Biçim:** K3'te Rab (n = 0) mühür kolunda 'ozdes' yazılı; None olmalıydı; sonucu etkilemez.
- **Yorum sınırı:** K1-K3 ikincil ve duyarlılık amaçlıdır; katmanlar arası anlamlılık değişimi "çapa kapsamına karşı sağlamlık" diye okunmaz (her katman farklı kavram tokeni kümesini ve 7-9 kelimelik kaba bir ölçeği ölçer). Tek yapısal olmayan aday sinyal hüküm / ilim / 'غفر' geri (K0-K2) mühür (esmâ) tokenlerine bağlıdır ve K3'te bileşim değişince kaybolur — esmâ fâsılasının yan etkisi olarak okunur. Bütün sonuçlar bulaşmalıdır (§8.2).
