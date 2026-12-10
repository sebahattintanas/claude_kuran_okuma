# Denetim — K-A2 (okuyucu A / B, blok çağrısı, sûre sonu) ve K-A3 (§8 betiklerinin zamanı) kart taslakları

**Hüküm: KALIR.** İki taslak da `notlar/okuma2/KART_KA2_KA3_TASLAK.md`'deki hâliyle sorulamaz.
Olgu iddialarının çoğu doğru (§1). KALIR'ın nedenleri şunlar:
- K-A2'de md. 97a'ya dayanmayan bir hüküm var (B-1).
- Sentetik örnek şemada tanımlı olmayan bir aralığın sonucunu söylüyor (B-2).
- (c)'ye dönüş yolu md. 97a'yla ve §6 sat. 287'yle çelişiyor (B-3).
- Bir kartta beş ayrı karar var (B-6).
- K-A3'te iki seçenek aynı (B-14).
- Merkez kataloğunun ertelenmesi §2 soyağacını bozuyor (B-15).

Birebir sorulabilir düzeltilmiş metinler Ek 1–Ek 5'te: K-A2 üç karta ve bir Seviye 2 pakete bölündü, K-A3 tek kart kaldı.

| Sıra | Kart | Seviye | Tur | Pilot dondurmayı engeller mi |
|---|---|---|---|---|
| 1 | **K-A2a** okuyucu A ile B'yi ne ayırır (Ek 1) | 3 (tek tek) | tur 1 | evet |
| 2 | **K-A2b** blok çağrısı geçmişsiz mi + bağlam varyantı (Ek 2) | 3 (tek tek, örnekli) | tur 1 | evet |
| 3 | **K-A3** §8 betiklerinin zamanı (Ek 3) | 3 (tek tek) | tur 1 | evet (§8 başlığı bağlayıcı) |
| 4 | **K-A2c** sûre sonu işleri ve çağrı S (Ek 4) | 3 (tek tek) | tur 2 | evet |
| 5 | **P-A2** Seviye 2 toplu alt paket (Ek 5) | 2 (toplu) | tur 2 (K-A2a/b/c'den sonra) | evet |

Kota: tur başına en çok 3 kart. Tur 1 = K-A2a, K-A2b ve K-A3. Tur 2 = K-A2c ve P-A2 (paket, ihtiyatla 1 kart sayıldı).
K-A2b ve K-A2c'deki SHA kuralları K-A2a'nın cevabına bağlıdır. Bu yüzden K-A2a önce sorulur. K-A3 bağımsızdır.
**Kart dışı olgu soruları kartlardan önce sorulmalı (§4).** K-A2a'nın (b) seçeneğinin bedeli bu sorulara bağlıdır.

Denetçi: bağımsız denetim, Mercek Oturum 25 (gece). HEAD ff9b8672 (şema 1.1.6). Kur'an üzerinde ölçüm yapılmadı, API çağrısı yapılmadı.
Doğrulananlar şunlar: Q-26 çıktılarındaki `kullanim` / `model_yanit` alanları (salt okur), şema ve karar satırları, `kor_api.py` kodu.
Örnek ayet pilot sûre dışından (2:10–2:11).

## 0. Otomatik denetimler
- `turkce_denetim.py` (`tablolar/` içinden): karşılıksız kök 0; tabloda olmayan kök 0 (6236 ayet). **GEÇER.**
- `anahtar_denetim.py` (`betikler/`, `PYTHONHASHSEED=0`, çıktı `/tmp/ka_an.txt`): tabanla tek fark 2. satır ("taranan 83827", taban 83696). BOZUK 258 = 258. Önceki denetimlerle aynı, yeni fark yok.
- `boyut_denetim.py`: rc 0, uyarı yok.
- `git status`: temiz.

## 1. İddia–kanıt
| İddia (taslak) | Sonuç |
|---|---|
| §2 sat. 35: `girdi_sha` talimatı kapsar | **doğru** ("metin + kod kitabı + talimat … + kural özeti … + `ondolgu_sha`") |
| §2 sat. 41–43: çağrı alanları; "aynı okuyucunun tekrarlarında `gonderilen_sha256` aynı"; okuyucular arası kural yok | **doğru** |
| §4 sat. 166: "uyum yalnız girdi SHA'sı iki okuyucuda aynıysa" | **kısaltılmış.** Tam metin: "uyum yalnız `kodkitabi_surum`, hizalama betiği SHA'sı ve girdi SHA'sı iki okuyucuda aynıysa (MA3 §1)". Anlam değişmiyor; kartta tam alıntı yazılmalı (B-10) |
| sat. 308 Kozmik satırı: "`tetik_gecerli` bandı; `benzemeyen_yanlar` ≥ 2 %100; yasak ifade 0" | **doğru** |
| sat. 313 "Pilot sonrası şema değişikliği serbest, yeniden dondurma Seviye 3" | **doğru** |
| sat. 81, 365: `pasaj_siniri` blok sonunda donar | **doğru** (md. 102 Q-11, kullanıcı kararı) |
| sat. 159: Kat 3 B-cubed F uç uyum bileşeni · sat. 182: 37'de 6 `kesin` pozitif · sat. 362: tüm metin tabakaları okumadan önce | **doğru** |
| §8: 20'den fazla betik | **doğru** (sat. 383–407, 25 satır) |
| Plan B grubunda 7 betik | **doğru** (adres, `turet_gorunum.py`, Kat 3, `anlam_no`, keşif günlüğü, kıraat, `rasm_ozel`) |
| 108 = 2 × 3 × 18 · (a)/(c) 108 + 6 + 4 = 118 · (b) 108 + 6 + 8 = 122 · (e) 216 + 12 + 8 = 236 · S = 2 × 3 = 6 | **aritmetik doğru.** `kor_api.py dogrulama` 4 soruyu 4 ayrı çağrıyla sorar (sat. 64–66): model başına 4. (e) satırında yenileme sınırı (≤ 8) eksik (B-12) |
| Beklenen `gonderilen_sha256`: (a) ve (b) 2 × 18 = 36, (c) 18 | **doğru, yalnız faz 1 için.** `kor_api.cagir` gövdeye `model` alanını koyar (sat. 44, 57); (b)'de okuyucular arası SHA zorunlu olarak farklıdır. S çağrılarının gövdesi tablo dışıdır; taslak bunu ayrıca söylüyor |
| `temperature` gönderilmez; bir model 400 verdi | **doğru**: `kor_api.py` sat. 43; KUYRUK Q-31 "Bulgu" satırı (`claude-opus-5-5`, 2026-12-08). Kaynak "Q-29 notu" değil, Q-29 deneme kaydı (KUYRUK sat. 231) ve kod yorumu |
| `--maks` 16000 · `--hedef` 37 varsayılan | **doğru** (sat. 163, 166) |
| "Q-26'da tek çağrı 9–10 bin token" | **eksik.** `ciktilar/kor/q26/yanit_t{1,2,3}.json` `output_tokens` = 10 248 / 9 091 / 10 773. Bunun 5 481 / 3 825 / 4 518'i `thinking_tokens`. Düşünme belirteçleri `max_tokens` sınırına sayılıyor ve API'siz provada kestirilemiyor (B-5) |
| md. 96a "okuyucu rol kartı (yeni üye)" tek kart | **doğru** (KARARLAR sat. 1737: tekil) |
| md. 97a / MQ31 "Δ ≈ 0 ise model içi tekrar uyumu" | **doğru**. Ancak taslağın "Üç seçenekte de U bağımsız güvenilirlik sayılmaz (md. 97a)" cümlesi md. 97a'yı aşıyor (B-1) |
| md. 94c `uzak_hafiza` kilitten sonra, paket 2'den önce · md. 98a sûre sonunda aynı kutup birleştirme · md. 101a `anlam_no` sûre sonunda | **doğru** (şema sat. 237–238, 91–92, 69–70) |
| MA2 §F "aynı aile uyumu şişirir" | **doğru** (`okuma2_tur2/matematikci.md` sat. 69; ayrıca DB tur 1 sat. 67, md. 54n) |
| "10 ayetlik bloklar, 18 blok" | **yaklaşık.** MA2 §B sat. 30: "171–182 son blok, 18 blok". Son blok 12 ayet (B-11) |
| Sentetik örnek: Δ_A = 0,92 − 0,85 = 0,07, Δ_B = 0,90 − 0,85 = 0,05 | **aritmetik doğru.** Yorum cümleleri hatalı (B-1, B-2) |
| "Hiçbir belge A ile B'nin neyle ayrıldığını söylemiyor" | **doğru** (`notlar/` içinde "farklı model / iki model / ayrı model" 0 isabet; MA2 §D yalnız "iki kör ajan okuyucu (A, B), ayrı oturumlarda") |
| Model adı uydurulmamış | **doğru.** Taslakta model adı yok. Depoda bilinen tek model `claude-opus-5-5` (Q-26: 14 `model_yanit` kaydı). İkinci model adı (`claude-fable-5-2`) yönetici iletisiyle geldi (kullanıcı beyanı, 2026-12-11 01:13, "sanırım fable da kullanabilir"). **Doğrulanmadı**; bu raporda yalnız o etiketle geçer |

## 2. Bulgular — K-A2
**B-1 (ağır) — md. 97a'nın kapsamı aşılmış.** Taslak sat. 34: "Üç seçenekte de U = 0,85 'bağımsız güvenilirlik' sayılmaz (md. 97a)." md. 97a'nın hükmü koşulludur: "Δ ≈ 0 ise … bağımsız güvenilirlik sayılmaz". Örnekte Δ 0,05–0,07'dir.
Doğru dayanak şema §6 sat. 313 / MA2 §D'dir: "pilot uyumu güvenilirlik raporu değildir". Kartta bu dayanak yazılmalı.
Taslaktaki "(b)'de bu sayı insana en yakın yorumu taşır" cümlesi ölçülebilir bir şey söylemiyor; çıkarılmalı.

**B-2 (ağır) — Sentetik örnekte tanımsız aralık ve önceden söylenmiş sonuç.** "(c)'de … 0,07 çıksa bile … BCa aralığı 0'ı kapsar." Şemada Δ için aralık tanımlı değil: md. 134 S7 yalnız "Δ = K − U okuyucu başına" diyor; BCa yalnız K ve U için var.
Bir aralığın 0'ı kapsayacağını önceden söylemek, sonucu ölçmeden söylemektir. Düzeltme: "(c)'de beklenen Δ 0'dır; gözlenen fark bu tasarımda örnekleme oynaklığı dışında bir şey taşımaz. Δ için aralık şemada tanımlı değil."

**B-3 (ağır) — (c)'ye dönüşün bedeli kartta yok.** Eğilim satırı: tek model erişilebilirse "(c) … 'tek okuyucu, 6 tekrar' … Δ raporlanmaz, U yerine K yazılır". Bu yol üç kayıtla çelişir:
- md. 97a: "tekrarlar ayrı okuyucu sayılmaz".
- §6 sat. 287 / MA2 §D: "iki kör ajan okuyucu".
- md. 101b başarı eşiği (3): uyum bantları U ile değerlendirilir.

Bu yol bir sapmadır (Seviye 3). Kartta "(b) olmazsa kendiliğinden (c)" diye geçemez, kullanıcıya geri dönülmelidir.
Ayrıca (c)'nin "satır sırası" alt türü `metin.jsonl` dizilimini değiştirir. Bu, `girdi_sha`'yı okuyucular arasında farklılaştırır (sat. 166'yı (a) gibi bozar) ve §1 sat. 19 ile MA2 §D'deki mushaf sırasını bozar. Taslak yalnız ikinci bedeli yazıyor. Ek 1'de alt tür bilgi satırına indirildi.

**B-4 (ağır) — (b)'nin bedeli eksik.**
(i) `kor_api.py` yalnız Anthropic API'sine gider (sat. 24). Bu araçla erişilebilecek her ikinci model aynı ailedendir. Başka aileden model yeni araç, yeni anahtar ve dış kaynak demektir (Seviye 3, ayrı kart). Kart bunu "seçenek değil" diye açıkça yazmalı.
(ii) Bilinen: `claude-opus-5-5` Q-26'da çalıştı. Kullanıcı beyanı (doğrulanmadı): `claude-fable-5-2`. Kart bu ayrımı yazmalı.
(iii) "Tek model erişilebilirse" durumu yalnız eğilim satırında; seçenek satırına girmeli ve B-3'e bağlanmalı.
(iv) Atama yazılı değil: hangi model A? Birincil U'yu "önceden belirlenmiş 1. tekrarlar" kuruyor; atama gizli bir karar olarak kalmamalı.
(v) Yönetici iletisindeki noktalar bedel satırına "yönetici bilgisi, doğrulamada sınanır" etiketiyle girer: iki model farklı katmandan, yetkinlik farkı U'yu etkiler; maliyet ve hız farkı; `max_tokens` ve çıktı sınırı eşit verilebiliyor mu; ek güvenlik önlemleri bu görevi etkiliyor mu.
(vi) Düşünme belirteçleri: Q-26'da `output_tokens`'ın %42–54'ü düşünme (B-5). İki model farklı düşünürse kesilme (`durma = max_tokens`) asimetrik olur. Yenileme sınırı (okuyucu başına 2) bir modelde çabuk tükenebilir.

**B-5 (orta) — Prova ve blok boyu.**
(i) API'siz kestirim (sentetik kayıttan çıktı boyu) düşünme belirteçlerini göremez. Q-26'da tek çağrı 9 091–10 773 belirteçti; %70 eşiği 11 200'dür. Eşik yeni bir sayıdır ve kullanıcı kararı değildir.
(ii) "Blok boyu küçültülür" md. 102 (Q-24: "18 bloğun her birinden 1") ve MA2 §B ile çelişir. Küçültme küme tanımını ve kullanıcının 20 ayetini değiştirir; Seviye 3 sapmadır.
Önerilen düzeltme: blok sabit kalır. Sınır aşılırsa kullanıcıya dönülür; seçenekler (i) bloğu iki çağrıya bölmek (küme yine blok) ya da (ii) `max_tokens`'ı değiştirmek (her model için). Prova ölçütü P-A2 paketine girer.

**B-6 (orta) — Bir kartta beş karar.** K-A2 taslağında şu kararlar bir arada:
- A / B ayrımı (Seviye 3).
- Geçmişsiz blok çağrısı (Seviye 3; md. 97a "blok paketiyle ≈ 108 çağrı" blok çağrısını zaten öngörüyor, ama geçmişsizliği söylemiyor).
- Bağlam varyantı (i)/(ii)/(iii) (Seviye 3: okuyucu girdisi / körlük).
- Sûre sonu çağrısı S (Seviye 3: yeni çağrı türü, yeni SHA kuralı).
- "Zincir kararlılığı" adı ve ayrı tablo (Seviye 2).
- Yeni kayıt alanları (Seviye 2).
- `pasaj_siniri` zamanı (karar değil, B-7).

md. 85h: "meal / kök / tanım farkları tek tek; sabah en çok 3 kart". Tek kartla verilen cevap bu kararların hepsini örtük onaylar. Bu yüzden bölündü (tablo, baş).

**B-7 (orta) — `pasaj_siniri` karar tablosunda yer almamalı.** Zamanı md. 102 (Q-11, kullanıcı) ve şema sat. 81, 365 ile bağlı. Taslak da "şema metni korunur" diyor. Kartta bilgi satırı olmalı.
"Görev metnindeki 'sûre sonu' listesinde geçiyor" cümlesi kullanıcıya gidecek kartta yer almamalı.

**B-8 (orta) — S alanlarında K hesaplanamaz.** Taslak S alanları için "zincir kararlılığı" adlı bir K öneriyor. Ancak §4 sat. 171'deki K "3 tekrar arası α, blok kümeli BCa"dır. S çıktıları (`anlam_no`, Kat 3 birleştirmeleri, `uzak_hafiza`) sûre düzeyindedir, bloğa bölünmez. Pilotta tek sûre var, yani küme 1. BCa kurulamaz.
Düzeltme: S alanlarında tekrar uyumu yalnız betimlenir (nokta değer + sayı), aralık ve bant yoktur. Ad, P-A2'de Seviye 2 olarak sorulur.

**B-9 (orta) — (a)'nın bedeli bir kullanıcı kararını yeniden açar.** `girdi_sha`'nın talimatı kapsaması md. 95'tir (Q-15 (a), kullanıcı: "İkisi de (a)"). (a), `girdi_sha`'yı ortak kısma daraltır. Bu yalnız "şema değişikliği" değil, md. 95'in yeniden açılmasıdır; kartta öyle yazılmalı.
(a)'da S çağrısının sabit kısmı da okuyucular arasında farklıdır (rol kartı). Taslak sat. 69 "iki okuyucuda aynı" diyor.

**B-10 (hafif)** — sat. 166 tam alıntılanmalı (§1).
**B-11 (hafif)** — Son blok 12 ayet. Artefakt betimlemesi ve çıktı boyu provası en büyük bloğa göre yapılmalı.
**B-12 (hafif)** — (e) bilgi satırında yenileme ≤ 8 yazılmalı. S çağrılarının yenilemesinin md. 97a'nın "okuyucu başına en çok 2" sınırına girip girmediği yazılı değil; P-A2'ye eklendi.

**B-13 (usul) — Örnek ayet yok.** CLAUDE.md'ye göre Seviye 2–3 maddeler örnek ayetle (Arapça + meal) sorulur. K-A2a'da ayet örneği anlam taşımaz; sentetik sayı örneği yeterlidir, bunun gerekçesi kartta yazılır. K-A2b'de ayet örneği gerekir: Ek 2'de 2:10 | 2:11 sınırı var. Metin `veri/kuran_veri.json`'dan NFC'lenerek alındı (dosyadaki biçim NFC değil). Meal Okuma 1'den alındı (`notlar/okuma_metni.json`; 2:11 orada 2:11–12 birlikte).

## 3. Bulgular — K-A3
**B-14 (ağır) — (a1) ile (b) aynı seçenek.** (a1): "B betiği pilottan önce yazılıp donar, kilitten sonra koşar". (b): "A + B pilottan önce donar; yalnız C ertelenir". B betikleri tanım gereği kilitten sonra koşar. Taslağın bedel hücresi de "(a1) ile aynı" diyor.
Aynı şey iki adla sunulursa seçenekler dengesiz görünür. Ek 3'te (a) = eski (a2), (b) = eski (a1) / (b).

**B-15 (ağır) — Merkez kataloğu ertelenemez.** Şema §6a sat. 368: "`tablolar/merkez_katalogu.json`, şemayla donar". §2 sat. 36–37'ye göre `liste_sha{}` her satırda merkez kataloğunu kapsar (md. 95, Q-15 (a)). Taslağın tablosu "merkez kataloğu §6a (C) | tüm metin | —" diyor.
Ertelemek pilot satırlarında soyağacını eksik bırakır ve md. 95'le çelişir. Düzeltme: katalog listesi (dosya + SHA) her seçenekte şemayla donar. Yalnız merkez hesaplayan betik (M-1…M-7 hesapları, kontrol kolları) tüm metne ertelenebilir.

**B-16 (orta) — `karsilastirma_denetim.py` ikiye bölünmemeli.** Taslağın bulgusu doğru: sat. 308'deki ölçütü bu betik hesaplar. Plan onu C'ye koyuyor; bu, md. 101b'yle (Q-22, kullanıcı: "(a) Taslak §6 aynen") çelişir.
Ancak şema §3 sat. 107 karşılaştırma dosyası için "`pilot` {evet: yalnız biçim denetimi}" diyor. §8 sat. 399'daki denetimlerin hepsi biçim denetimidir ve pilotta kullanılır: tetikli her ayette satır, `okuma_kaydi_sha`, ≥ 2 benzemeyen yan, etiket dizgesi, yasak ifade. Betiği "pilot ölçütü kısmı" diye bölmek gereksiz bir iş açar.
Düzeltme: betik bütünüyle pilottan önce donar. Bu bir seçenek değil, md. 101b'nin gereğidir; her seçenekte ortak kural olarak yazıldı.

**B-17 (orta) — Ölçüt cümlesinin kapsamı açık.** "Ölçüme girdi üreten … her betik pilotun ham çıktısı görülmeden donar" kuralı, altın küme isabeti betiğini de kapsar. Bu betik bir ölçüm betiğidir. Taslak tablosu ise onu "— (pilotta koşmaz)" diye dışarıda bırakıyor.
Pilot kayıtları yeniden donan şemaya uyarsa ana veriye girer (MA2 §D). Bu durumda 37'nin 6 pozitifi tüm metin isabetine girer; betiğin yazarı pilot çıktısını görmüş olabilir.
Ölçüt "ölçtüğü verinin ham çıktısı görülmeden; pilot ham çıktısını görmüş ajan tüm metin ölçü betiğini yazmaz" diye yazılmalı. Altın isabeti satırı buna göre düzeltildi.

**B-18 (orta) — Örneklem çekicinin hangi kısımlarının "tüm metin" olduğu yazılı değil.** §8 sat. 390'da şu kısımlar var: pilot 20 ayet, kullanıcının 40 ayeti, B tabakaları, `kacirilan`, altın denetimi (Q-25, 60 + 60), kör çift, %10 alt örneklemi. Plan A'da yalnız "pilot 20 ayet, kör çift" geçiyor. `kacirilan` ve altın denetiminin zamanı K-A12 ile bağlı. Kartta kısım kısım yazıldı.

**B-19 (orta) — (d)'nin bedeli yanlış.** Taslak: "(d) ertele: pilot bu kart çözülene kadar donamaz … kritik yol durur". Oysa erteleme §8'i bugünkü hâliyle bağlayıcı bırakır, yani fiilen (c) olur. Pilot, bütün betiklerle donabilir; yalnız en yavaş yoldan.

**B-20 (orta) — "Ortak kural" maddeleri gizli karar.** "Pilot sürümüyle hesaplanır", "keşif" etiketi ve "zaman" sütunu her seçenekte kabul edilmiş sayılıyor. Kartta açıkça "bu üç kural seçimle birlikte kabul edilir" yazılmalı. Kullanıcı ayrıca sorulmasını isterse P-A2'ye taşınır.

**B-21 (usul) — (e) beyanı yeterli ama yeri yanlış.** "(e) bu taslakta, plan okunduktan sonra yazıldı" cümlesi yalnız bedel hücresinde ve "Denetçiye notlar"da geçiyor. Taslağın yazıldığı sırada pilot verisi yoktu; veri görülerek yazılmış seçenek riski bu yüzden yok, beyan içerik olarak yeterli.
Ancak beyan "Ne zaman önerildi" satırında olmalı. Şu da yazılmalı: eğilim sahibi (matematikçi), eğildiği seçeneği ve sınıflandırma tablosunu kendisi yazdı. Tablodaki "körlük riski" dereceleri matematikçinin yargısıdır, ölçüm değildir. Denetçi tabloyu bu denetimde düzeltti (B-15–B-18).
"(a2): pilot ~1 oturum erken" bir tahmindir; etiketlenmeli.

## 4. Kart dışı olgu soruları (kartlardan önce; yönetici kullanıcıya düz soru olarak sorar)
1. **İkinci model.** Yönetici iletisine göre kullanıcı "sanırım fable da kullanabilir" dedi (`claude-fable-5-2`). Bu, `kor_api.py dogrulama --model claude-fable-5-2 --cikti …` ile (4 çağrı, Kur'an metni gönderilmez) doğrulanmadan bilinmez. Kullanıcıya sorulacaklar:
   (a) Doğrulamayı K-A2a'dan önce mi yapacak?
   (b) Bu 4 çağrılık doğrulama "oturum başına en çok 1 yeni gerçek koşu" kotasına girer mi? md. 126c'de Q-26 koşusu kotaya girdi, ama o koşuda Kur'an verisi vardı. Q-29 denemesi kart açılmadan yapılmıştı (KUYRUK sat. 231). Seviye belirsiz olduğu için kullanıcıya sorulur.
2. **Doğrulamada ayrıca sınanacaklar.** Bunlar bilgi kaydıdır, karar değildir:
   - `max_tokens` = 16000 kabul ediliyor mu?
   - `temperature` gönderilmeden çağrı geçiyor mu?
   - `usage.output_tokens_details.thinking_tokens` geliyor mu?
   - `model_yanit` dizgesi (sürüm sabitlenmesi) ne?
   - Ek güvenlik önlemleri doğrulama sorularına yanıtı engelliyor mu?

   Dört soru Kur'an metni içermediği için, görev türünün (Arapça metin kodlama) etkilenip etkilenmediği doğrulamada **görülmez**. Bu ancak ilk pilot çağrısında anlaşılır. Kartta bilinen sınır olarak yazıldı.
3. **Maliyet tavanı.** Faz 1'de ≈ 54 çağrı ikinci modele gider. Kullanıcının bir bütçe sınırı var mı?
4. **Atama.** (b) seçilirse okuyucu A hangi model olacak? Öneri: A = Q-26'da çalıştığı bilinen model. K-A2a'nın içinde (b) alt satırı olarak soruldu.

## 5. Kart dışı (yöneticiye)
- Şema §2 sat. 42'deki "aynı okuyucunun tekrarlarında" kuralı, K-A2a/b kararından sonra "aynı (okuyucu, blok) için tekrarlarda" diye yazılmalı. Kararın gereğidir, diff ile.
- `PILOT_KRITIK_YOL.md` §2'de `karsilastirma_denetim.py` ve merkez kataloğu C grubunda; md. 101b ve §6a ile çelişiyor (B-15, B-16). Plan belgesi düzeltmesi, Seviye 1, diff ile.
- KUYRUK Q-31 / taslakta `temperature` kaynağı "Q-29 notu" diye geçiyor; doğrusu KUYRUK sat. 231 + `kor_api.py` sat. 43. Bilgi.
- Ekip masası kartı önerisi (görev "yalnız rapor" olduğu için yazılmadı): "seçenek tablosunu eğilim sahibi yazınca aynı seçenek iki adla görünebilir (B-14). Kartlarda her seçenek çiftinin farkı bir satırla gösterilsin."

## 6. GEÇER için gerekenler
B-1…B-9, B-13…B-21 kartlarda düzeltilmeli; Ek 1–5 bunları karşılıyor. B-10…B-12 hafif ve Ek'lerde işlendi. §4'teki olgu soruları kartlardan önce sorulmalı.
Yönetici kartları Ek'lerden farklı yazarsa kısa bir diff teyidi yeter.

---

## Ek 1 — K-A2a · Okuyucu A ile B'yi ne ayırır (birebir sorulabilir) · TUR 1, kart 1

**K-A2a — İki kör okuyucuyu birbirinden ne ayırır · Seviye 3 (ön-kayıt tanımı + yeni okuyucu tanımı) · tek kart · plan `PILOT_KRITIK_YOL.md` §1; matematikçi taslağı `KART_KA2_KA3_TASLAK.md`; denetim `rapor_ka2_ka3_kart.md`**

**Ne karar veriliyor.** Pilotta iki kör okuyucu (A, B) var ve her biri 3 kez okuyor (md. 97a). Şema "aynı okuyucunun tekrarlarında gönderilen metin aynı" diyor (§2 sat. 42). İki okuyucunun neyle farklı olacağını hiçbir belge söylemiyor.
A ve B aynı model, aynı talimat ve aynı paketle çağrılırsa gönderilen metin birebir aynı olur. O zaman "iki okuyucu anlaştı" sonucu "aynı okuyucu kendisiyle anlaştı" anlamına gelir: U (okuyucular arası uyum) ile K (okuyucu içi kararlılık) aynı şeyi ölçer.

**Bilinmesi gereken.**
1. Şema §4 sat. 166: "uyum yalnız `kodkitabi_surum`, hizalama betiği SHA'sı ve girdi SHA'sı iki okuyucuda aynıysa". Girdi SHA'sı metin, kod kitabı, talimat, kural özeti ve ön-dolguyu kapsar (§2 sat. 35; md. 95). Modeli kapsamaz.
2. Kör çağrı aracı (`kor_api.py`) yalnız Anthropic API'sine gider. İkinci model ancak aynı aileden olabilir. Aynı aileden iki model uyumu şişirebilir (MA2 §F; md. 54n), farklı modeller bu riski azaltır ama kaldırmaz. Başka aileden model yeni araç ve dış kaynak demektir; bu kartta seçenek değildir.
3. Erişim: `claude-opus-5-5` Q-26'da çalıştı. İkinci model için kullanıcı beyanı (doğrulanmadı): `claude-fable-5-2`. Ortam doğrulaması (4 çağrı, Kur'an metni yok) yapılmadan bilinmez.
4. Pilot uyumu güvenilirlik raporu değildir (şema §6 sat. 313; MA2 §D). Hangi seçenek seçilirse seçilsin U şema geliştirme ölçüsüdür.

| | A ile B arasındaki fark | U neyi ölçer · Δ = K − U'nun anlamı | Bedel |
|---|---|---|---|
| **(a)** | Aynı model; farklı rol kartı / talimat çerçevesi | U: gürültü + çerçeve etkisi · Δ: çerçevenin etkisi | Talimat girdi SHA'sına girdiği için §4 sat. 166'daki önkoşul bozulur. Önkoşulu korumak için girdi SHA'sı ortak kısma daraltılır; bu **md. 95'in yeniden açılmasıdır**. Rol kartı tanım alanlarını etkiler, U güvenilirliği değil bakış farkını ölçer. md. 96a tek okuyucu rol kartı öngörüyordu; iki kart iki yeni üye demektir (rol kartı işi büyür). Çağrı: 108 + 6 + 4 = 118 (+ en çok 4 yenileme) |
| **(b)** | Farklı model; aynı talimat, aynı paket, aynı rol kartı | U: model farkı + gürültü · Δ: modelden gelen fark (yetkinlik dahil) | **Önce erişim doğrulanmalı** (bilinmesi gereken 3). Doğrulama ikinci modelde başarısız olursa (b) düşer ve kart kullanıcıya geri döner; (c)'ye kendiliğinden geçilmez. Yönetici bilgisi (doğrulamada sınanır): iki model farklı katmandan; yetkinlik farkı U'yu düşürebilir ve bu düşüş "şema belirsiz" ile "okuyucu zayıf" arasında ayrılamaz, bu yüzden K, doldurma ve `belirsiz_*` oranları okuyucu başına ayrı raporlanır; maliyet ve hız farklı; ikinci modelin ek güvenlik önlemleri bu görevi etkilememeli (Kur'an metni içermeyen doğrulamada bu görülmez, ilk pilot çağrısında görülür). `max_tokens` iki modelde aynı (16000) verilebilmeli; verilemezse (b) uygulanamaz. Q-26'da çıktının %42–54'ü düşünme belirteciydi; iki model farklı düşünürse kesilme asimetrik olur. Okuyucular arası gönderilen gövde yalnız `model` alanında farklıdır; yeni kayıt alanı `govde_modelsiz_sha256` iki okuyucuda aynı olmalı (P-A2). Atama: okuyucu A = `claude-opus-5-5` (Q-26 modeli), B = ikinci model (aksi söylenirse değişir). Çağrı: 108 + 6 + 8 = 122 (+ en çok 4) |
| **(c)** | Aynı model, aynı talimat; fark yalnız tohumlu çağrı sırası | U ≡ K (beklentide) · Δ beklentide 0 | "İki okuyucu" fiilen tek okuyucunun 6 tekrarıdır. md. 97a "tekrarlar ayrı okuyucu sayılmaz" ve §6 sat. 287 "iki kör ajan okuyucu" ile çelişir. Başarı eşiği (3)'teki uyum bantları (md. 101b) anlamını yitirir. Bu yüzden (c) bir sapmadır; seçilirse şema §4 ve §6'daki U / Δ satırları yeniden yazılır. Çağrı: 118 |
| **(d)** | Ertele | — | Doğrulayıcı okuyucular arası SHA kuralını bilmeden yazılamaz. Şema dondurması (K-A13) ve pilot koşu kartı (K-A14) bekler |

Bilgi (seçenek değil):
- Blok içi satır sırasını okuyucular arasında karıştırmak girdi SHA'sını değiştirir ve mushaf sırasıyla okumayı bozar (şema §1; MA2 §D). Bu yüzden seçenek olarak yazılmadı.
- 2 model × 2 çerçeve tasarımı 236 çağrı (+ en çok 8 yenileme) ister; pilotun amacını aşar.

**Sentetik örnek (ölçüm değil; bu kart okuyucu kimliği üzerine olduğu için ayet örneği anlam taşımaz).** Bir alanda pilot şöyle çıksın: K_A = 0,92, K_B = 0,90, U = 0,85. O zaman Δ_A = 0,07, Δ_B = 0,05.
(a)'da bu fark "çerçeve farkı tekrar gürültüsünün üstüne ayrışma ekliyor" diye okunur. (b)'de "model farkı ayrışma ekliyor" diye okunur; K_B < K_A ise B kendi içinde de daha kararsızdır. (c)'de beklenen Δ 0'dır; gözlenen fark bu tasarımda örnekleme oynaklığından başka bir şey taşımaz (Δ için aralık şemada tanımlı değil).
Üç durumda da U = 0,85 güvenilirlik raporu değildir (§6 sat. 313).

**Ne zaman önerildi (beyan).** Soru planlama ajanının kritik yol planında (`PILOT_KRITIK_YOL.md` §1, Mercek Oturum 25 gece). Seçenekler matematikçi taslağından (aynı gece). (b)'ye eklenen yönetici bilgisi ve model adı kullanıcının 2026-12-11 01:13 sözünden (doğrulanmadı). (c)'nin sapma olduğu ve satır sırası alt türünün bilgiye indirilmesi bu denetimde yazıldı. Okuma, test ya da çağrı sonucu yok.

**Kota ve kayıt.** Koşu yok, API çağrısı yok (doğrulama ayrıca sorulur). Açık ön-kayıt 1 (Okuma 2 şeması 1.1.6); yeni ön-kayıt açılmaz. Karar şema §2 sat. 41–43, §4 sat. 166–172, §6 ve §8 doğrulayıcı satırına işlenir.

**Eğilim.** Yönetici: yönetici belirleyecek · matematikçi görüşü: (b); tek model erişilebilirse ikinci tercih (c) (sapma olarak), üçüncü (a) · denetçi eğilim bildirmez.

**Sade:** İki yapay okuyucu birbirinden ne bakımdan farklı olacak? Aynı model aynı metni iki kez okursa "anlaştılar" demek "kendisiyle anlaştı" demektir. (a) aynı model, farklı rol · (b) iki farklı model · (c) fark yok, tek okuyucu gibi sayılır · (d) sonra.

---

## Ek 2 — K-A2b · Blok çağrısı geçmişsiz mi, okuyucu ne kadar bağlam görür (birebir sorulabilir) · TUR 1, kart 2

**K-A2b — Her 10 ayetlik blok ayrı ve hafızasız mı okunur; bloğun önündeki ayetler gösterilir mi · Seviye 3 (okuyucu girdisi / körlük usulü) · tek kart, örnekli · K-A2a'dan sonra**

**Ne karar veriliyor.** md. 97a pilotta "blok paketiyle ≈ 108 çağrı" (2 okuyucu × 3 tekrar × 18 blok) öngördü. Önceki blokların okuyucu çıktısının sonraki çağrıya verilip verilmeyeceği ve okuyucunun blok dışından ne kadar metin göreceği yazılı değil.

**Bilinmesi gereken.**
1. Önceki çıktı girdiye eklenirse 2. bloktan sonra her tekrarın gönderdiği metin farklı olur. O zaman şemanın "tekrarlarda gönderilen metin aynı" kuralı (§2 sat. 42) tutmaz ve K artık sabit girdide model gürültüsünü ölçmez.
2. Zincirli çağrıda bir bloktaki hata sonraki bloklara taşınır. Bloklar bağımsız küme olmaz; blok kümeli BCa (md. 134 S3) olduğundan dar aralık verir.
3. Geçmişsiz çağrıda bloklar arası başvuru kaybolur: önceki bloktaki göndergeye işaret eden zamir, blok sınırını aşan söz birimi, ikinci kutbu yeni blokta olan uç.
4. Blok sınırları MA2 §B'de sabit (18 blok, son blok 171–182, 12 ayet) ve kullanıcının 20 ayeti bloklara bağlı (md. 102). Blok boyu bu kartta değişmez.
5. Hangi seçenek seçilirse seçilsin her (okuyucu, blok) için beklenen gönderilen-metin SHA'sı koşudan önce donar ve doğrulayıcı her çağrıyı onunla karşılaştırır (Q-26 emsali). Bu bir kayıt işidir.

| | Seçenek | Bedel |
|---|---|---|
| **(i)** | **Geçmişsiz, yalnız blok** | En temiz girdi. Başvuru kaybı en büyük: blok başındaki zamirler göndergesiz kalır, `gonderge: belirsiz` ya da `metin_disi` artar |
| **(ii)** | **Geçmişsiz, blok + önceki 3 ayet salt okur bağlam.** Bağlam ayetleri kendi `birim_no`'larıyla, "bağlam — kodlanmaz" işaretiyle verilir; 1. blokta bağlam yoktur | 3 = md. 102'deki pencere. Uç zaten ikinci kutbun ayetine yazıldığı için (md. 98a) geriye bakış çoğu durumu karşılar. Girdi uzar. Okuyucunun bağlam ayetini kodlaması riski doğrulayıcıyla denetlenir (bağlam `birim_no`'suna kayıt 0) |
| **(iii)** | **Geçmişsiz, paketin tamamı + "yalnız şu satırları kodla"** | Başvuru kaybı yok. Her çağrıda 182 ayet gider; okuyucu sonraki ayetleri görür, mushaf sırasıyla okuma gevşer; blok dışı kodlama riski büyür; çıktı sınırına baskı artar |
| **(iv)** | **Zincirli** (önceki blok çıktısı girdiye eklenir) | Bilinmesi gereken 1–2: tekrar SHA kuralı ve blok kümeli aralık bozulur. Taslakta seçenek değildi; kayıt için yazıldı |
| **(d)** | Ertele | Okuma talimatı ve girdi betiği yazılamaz; pilot donamaz |

**Örnek (2:10 → 2:11; Arapça `veri/kuran_veri.json`'dan NFC'lenerek, meal Okuma 1'den `notlar/okuma_metni.json`; örnek yalnız bu kart içindir, okuyucu paketine girmez).** Bir blok sınırının 2:10 ile 2:11 arasına düştüğünü varsayalım:
2:10 فِى قُلُوبِهِم مَّرَضٌۭ فَزَادَهُمُ ٱللَّهُ مَرَضًۭا ۖ وَلَهُمْ عَذَابٌ أَلِيمٌۢ بِمَا كَانُوا۟ يَكْذِبُونَ — "Kalplerinde bir hastalık var; Allah hastalıklarını artırdı." (Okuma 1 meali ayetin ilk kısmını veriyor.)
2:11 وَإِذَا قِيلَ لَهُمْ لَا تُفْسِدُوا۟ فِى ٱلْأَرْضِ قَالُوٓا۟ إِنَّمَا نَحْنُ مُصْلِحُونَ — "'Yeryüzünde bozgunculuk yapmayın' denince 'biz düzelticileriz' derler." (Okuma 1 meali 2:11–12 birlikte.)
(i)'de 2:11'deki لَهُمْ "onlara" zamirinin göndergesini okuyucu göremez. (ii)'de 2:8–2:10 bağlamda görünür, ama kodlanmaz. (iii)'te bütün paket görünür.

**Bilgi (karar değil).** `pasaj_siniri` blok çağrısında yazılır ve blok sonunda donar (şema sat. 81, 365; md. 102). Sûre sonu çağrısı onu değiştiremez. Blok sınırları yapay olduğu için `pasaj_siniri`'nin blok ilk ayetinde konma oranı, öteki ayetlerle yan yana betimlenir (P-A2).

**Ne zaman önerildi (beyan).** (i)–(iii) matematikçi taslağı (Mercek Oturum 25 gece); (iv) ve örnek bu denetimde yazıldı. Okuma, test ya da çağrı sonucu yok.

**Kota ve kayıt.** Koşu yok. Açık ön-kayıt 1; yeni ön-kayıt açılmaz. Şema §2 sat. 42 ("aynı (okuyucu, blok) için tekrarlarda"), §5 (talimat), §8 (`okuma2_girdi.py` blok paketleri; doğrulayıcı) satırlarına işlenir.

**Eğilim.** Yönetici: yönetici belirleyecek · matematikçi görüşü: geçmişsiz + (ii) · denetçi eğilim bildirmez.

**Sade:** Her 10 ayetlik bölüm ayrı ve hafızasız okunursa iki tekrar aynı girdiyi görür ve tutarlılık doğru ölçülür. Ama bölüm başındaki "onlar" kimdir, okuyucu göremez. (i) yalnız bölüm · (ii) bölüm + önceki 3 ayet, yalnız okunur · (iii) bütün sûre görünür, yalnız bölüm kodlanır · (iv) önceki cevaplar da verilir · (d) sonra.

---

## Ek 3 — K-A3 · §8 betiklerinin zamanı (birebir sorulabilir) · TUR 1, kart 3

**K-A3 — Pilot verisini işleyen betikler ne zaman yazılıp mühürlenir · Seviye 3 (usul: şema §8 başlığı "Betikler (pilottan önce; …)") · tek kart · plan `PILOT_KRITIK_YOL.md` §0, §2**

**Ne karar veriliyor.** Şema §8, 25 betiğin hepsini pilottan önce istiyor. Plan bunları üç gruba bölüyor:
- **A:** pilottan önce.
- **B:** pilot kilidinden sonra koşanlar: adres birleştirme, `turet_gorunum.py`, uç grafı Kat 3, `anlam_no` raporu, keşif günlüğü denetçisi, kıraat birleştirme, `rasm_ozel`.
- **C:** tüm metne kalanlar.

Herhangi bir betiği ertelemek usul kararıdır. Şema pilottan sonra zaten yeniden donar (sat. 313); pilottan önce donan bir betik sonra yine değişebilir.

**Her seçenekte geçerli olanlar (seçim bunlarla birlikte kabul edilir).**
1. `karsilastirma_denetim.py` bütünüyle pilottan önce donar. Pilot başarı tablosunun Kozmik satırı ("`benzemeyen_yanlar` ≥ 2 %100; yasak ifade 0", sat. 308; md. 101b) bu betikle hesaplanır. Pilottaki karşılaştırma dosyası zaten "yalnız biçim denetimi"dir (§3 sat. 107). Planın bu betiği C'ye koyması md. 101b ile çelişiyordu.
2. Merkez kataloğu listesi (`tablolar/merkez_katalogu.json`) şemayla donar (§6a sat. 368). Her kayıt satırındaki `liste_sha{}` onu kapsar (§2 sat. 36–37; md. 95). Yalnız merkezleri hesaplayan betik tüm metne kalabilir.
3. Pilot sonuçları pilottan önce donmuş betik sürümleriyle hesaplanır. Pilot sonrası değişen sürümle yapılan yeniden hesap "pilot sonrası sürüm — keşif" etiketi taşır ve pilot raporunun yerine geçmez. §8 tablosuna "zaman" sütunu eklenir.

**Betiklerin sınıflandırması** (matematikçi önerisi, denetimde düzeltildi; "risk" sütunu ölçüm değil, yargıdır):

| Betik | Ölçüme girdi ya da başarı ölçütü mü | Sonradan yazılırsa veriye göre ayarlanma riski |
|---|---|---|
| `turet_gorunum.py` (B) | evet: K1, `pasaj` (pencere testleri, md. 102), `uc_id[]` | yüksek |
| uç grafı Kat 3 (B) | evet: Kat 3 B-cubed F uç uyum bileşeni (§4 sat. 159) | yüksek |
| `anlam_no` raporu (B) | kısmen: "kural dışı açılış 0" + tutarlılık raporu | orta |
| adres birleştirme, kıraat birleştirme, `rasm_ozel`, keşif günlüğü denetçisi (B) | hayır (mekanik; SHA ile doğrulanır) | düşük |
| altın küme isabeti (C) | evet, tüm metin ölçüsü. Pilot kayıtları yeniden donan şemaya uyarsa ana veriye girer (MA2 §D); 37'nin 6 pozitifi de tüm metin isabetine girer | orta: pilot ham çıktısını görmüş ajan yazmamalı |
| örneklem çekici: B tabakaları, %10 alt örneklem, kullanıcının 40 ayeti (C) | tüm metin girdisi; tüm metin okumasından önce donar (sat. 362) | — |
| örneklem çekici: `kacirilan`, altın denetimi (Q-25) | zamanı K-A12 ile bağlı; bu kart karara bağlamaz | — |
| merkez hesaplama betiği (C) | tüm metin | — |

| | Ne yapılır | Körlük | Takvim | Bedel |
|---|---|---|---|---|
| **(a)** | Planın A / B / C bölünmesi. B betikleri kilitten sonra yazılır, ilk koşularından önce donar. Yazarı pilot ham çıktısını görmemiş bir ajandır; denetçi bunu teyit eder | Yüksek riskli üç betikte (Kat 3, `turet_gorunum.py`, `anlam_no`) açık kalır; "çıktıyı görmemiş yazar" teyidi beyana dayanır | En hızlı (tahmin: pilot ~1 oturum erken) | Ölçüler veriye göre ayarlanabilir; 7 betiğin denetim turları pilottan sonraya kayar |
| **(b)** | A + B pilottan önce yazılır ve donar; yalnız C ertelenir | Tam | 7 ek betik pilottan önce | 7 ek betik × 2–3 denetim turu pilottan önce. Mekanik B betikleri (kıraat, `rasm_ozel` …) pilotu boşuna bekletir |
| **(c)** | §8 olduğu gibi: hepsi pilottan önce | Tam | En yavaş | C betikleri pilot sonrası şema değişikliğiyle büyük olasılıkla yeniden donar; iş iki kez yapılır |
| **(d)** | Ertele | — | §8 bugünkü hâliyle bağlayıcı kalır; fiilen (c) | (c) ile aynı |
| **(e)** | **Ölçüt temelli bölünme.** Kural: ölçüme girdi üreten ya da başarı ölçütü hesaplayan betik, ölçtüğü verinin ham çıktısı görülmeden donar. A + `turet_gorunum.py` + uç grafı Kat 3 + `anlam_no` raporu pilottan önce donar. Mekanik dört B betiği kilitten sonra yazılır, ilk koşudan önce donar. Altın küme isabetini pilot ham çıktısını görmemiş bir ajan yazar. Kalan C ertelenir | Ölçüme dokunan betiklerde tam; mekaniklerde düşük risk kabul edilir ve kayda geçer | (b)'den hızlı, (a)'dan yavaş: 3 ek betik önce | 3 ek betik × 2–3 tur pilottan önce. Her yeni betik için "ölçüm mü, mekanik mi" sınıflandırması gerekir; sınıflandırmayı denetçi yapar, kayda geçer |

**Ne zaman önerildi (beyan).** (a)–(c) planın A / B / C bölünmesinden ve §8'den gelir. (d) her kartta var. (e) seçeneğini ve sınıflandırma tablosunu matematikçi, planı okuduktan sonra aynı gece yazdı; bunlar plan önerisi değildir. Eğilimi bildiren uzman bu seçeneği kendisi yazdı.
Denetim şunları yaptı: eski (a1) ile (b) aynı olduğu için birleştirildi; `karsilastirma_denetim.py` ve merkez kataloğu ortak kurala alındı; altın isabeti ve örneklem satırları düzeltildi. Pilot verisi yok; hiçbir seçenek bir sonuca bakılarak yazılmadı.

**Kota ve kayıt.** Koşu yok, API yok. Açık ön-kayıt 1; yeni ön-kayıt açılmaz. Karar şema §8 başlığına ve yeni "zaman" sütununa işlenir; `PILOT_KRITIK_YOL.md` §2 buna göre düzeltilir.

**Eğilim.** Yönetici: yönetici belirleyecek · matematikçi görüşü: (e), ikinci tercih (b) · denetçi eğilim bildirmez.

**Sade:** Pilot verisini işleyecek programlardan hangileri pilottan önce yazılıp mühürlenmeli? Ölçüm sonucunu etkileyen bir program sonuç görüldükten sonra yazılırsa, ölçü farkında olmadan veriye göre ayarlanabilir. Yalnız kayıt birleştiren programlar sonra yazılabilir. (a) plan gibi, sonra yazılanlar sonra · (b) pilotta kullanılanların hepsi önce · (c) hepsi önce · (d) sonra karar · (e) ölçüme dokunanlar önce, mekanikler sonra.

---

## Ek 4 — K-A2c · Sûre sonu işleri ve çağrı S (birebir sorulabilir) · TUR 2, kart 1

**K-A2c — Sûrenin bütününe bakan işler hangi çağrıda yapılır · Seviye 3 (yeni çağrı türü, yeni SHA kuralı) · tek kart · K-A2a ve K-A2b'den sonra**

**Ne karar veriliyor.** Üç iş sûre sonunda yapılır ve blok çağrısı sûrenin bütününü görmez:
- Aynı kutupların birleştirilmesi (uç Kat 3; md. 98a).
- Kelime anlamı ayrımı (`anlam_no`, ≥ 2 tanık ayet; md. 101a).
- Hafızadan uzak bağlantı önerileri (`uzak_hafiza.jsonl`; kilitten sonra, konkordans paketinden önce mühürlenir; md. 94c).

Bu işlerin hangi çağrıda yapılacağı yazılı değil.

**Bilinmesi gereken.**
1. Blok kayıtları bu işlerden önce SHA ile kilitlenir. Sûre sonu işi blok kayıtlarını değiştiremez (paket 2 kuralının emsali).
2. Sûre sonu çağrısı okuyucunun kendi blok kayıtlarını görmek zorundadır. Bu yüzden üç tekrarın gönderdiği metin farklı olur; §2 sat. 42'deki SHA kuralı bu çağrıda tutmaz. Sabit kısım (talimat + metin) ayrıca SHA'lanır.
3. Bu çağrının çıktıları sûre düzeyindedir, bloğa bölünmez. Pilotta tek sûre var; blok kümeli aralık kurulamaz. Tekrarlar arası uyum yalnız betimlenir, bant almaz.
4. Konkordans paketi (paket 2) çağrılarının sayısı pilot koşu kartında (K-A14) sorulur.

| | Seçenek | Bedel |
|---|---|---|
| **(a)** | **Ayrı sûre sonu çağrısı S:** (okuyucu, tekrar) başına bir geçmişsiz çağrı, toplam 6. Girdi: sûre sonu talimatı + paketin metni (mushaf sırası) + **o tekrarın kendi kilitli blok kayıtlarından** gereken alanlar. Öteki okuyucunun ya da öteki tekrarın çıktısı verilmez. `uzak_hafiza` S'nin çıktısından sonra mühürlenir | +6 çağrı. Bu alanlarda tekrar tutarlılığı blok çıktısının oynaklığını ve S'nin oynaklığını birlikte taşır. Birincil K tablosuna karışmaz, ayrı yazılır (ad: P-A2). S'nin yenilemesinin md. 97a'nın "okuyucu başına en çok 2" sınırına girip girmediği P-A2'de |
| **(b)** | **Betik aday önerir, okuyucu blok çağrısında onaylar.** Aynı lemmalı kutuplar aday olarak gösterilir | Tekrar tutarlılığı sabit girdide kalır; ama bu yeni bir ön-dolgu katmanıdır (md. 132 kapsamı dışında) ve md. 132 yeniden açılır. `anlam_no` ve `uzak_hafiza` bu yolla çözülmez |
| **(c)** | **Son blok çağrısına eklenir** | Son blok çağrısı öteki 17 bloğu görmez; iş yapılamaz. Kayıt için yazıldı |
| **(d)** | Ertele | Şema dondurması ve pilot koşu kartı bekler |

**Örnek (sentetik, ölçüm değil).** Okuyucu A'nın 1. tekrarında 3. blokta "X ↔ Y", 11. blokta "X ↔ Z" uçları var. S, A-1'in kilitli uç kayıtlarını görür ve yalnız aynı kutup X'i birleştirip birleştirmeyeceğine karar verir (md. 98a). A-2'nin kayıtları farklıysa A-2'nin S çağrısı farklı bir girdi görür.

**Ne zaman önerildi (beyan).** (a)–(c) matematikçi taslağı (Mercek Oturum 25 gece). "Bant yok, yalnız betimleme" ve (b)'nin md. 132 bedeli bu denetimde yazıldı. Sonuç yok.

**Kota ve kayıt.** Koşu yok. Açık ön-kayıt 1. Şema §3 (Kat 3, `anlam_no`), §5 (konkordans sırası), §2 (S çağrı alanları), §8 (doğrulayıcı) satırlarına işlenir.

**Eğilim.** Yönetici: yönetici belirleyecek · matematikçi görüşü: (a) · denetçi eğilim bildirmez.

**Sade:** Sûrenin tamamına bakmayı gerektiren üç iş var: aynı karşıtlıkları birleştirmek, kelime anlamlarını ayırmak, hafızadan uzak bağlantı önermek. Bölümler kilitlendikten sonra her okuma için bir son çağrı mı yapılsın? (a) evet, ayrı son çağrı · (b) program önersin, okuyucu bölümde onaylasın · (c) son bölüme eklensin · (d) sonra.

---

## Ek 5 — P-A2 · Seviye 2 toplu alt paket (birebir sorulabilir) · TUR 2, kart 2

**P-A2 — K-A2a/b/c kararlarının kayıt ve raporlama ayrıntıları · Seviye 2 (toplu; md. 85h "küçük farklar tek pakette") · kullanıcı "hepsi (a)" ya da madde madde yanıt verebilir**

| No | Madde | (a) öneri | (b) | Bağlı olduğu kart |
|---|---|---|---|---|
| P-1 | Sûre sonu alanlarında tekrar tutarlılığının adı ve yeri | "zincir kararlılığı"; birincil K tablosundan ayrı; nokta + sayı, bant yok | "sûre sonu tekrar uyumu"; aynı yerde | K-A2c (a) |
| P-2 | Yeni kayıt alanları | K-A2a (b) seçildiyse `govde_modelsiz_sha256` (gövdeden `model` anahtarı çıkarılarak; iki okuyucuda aynı olmalı; doğrulayıcı denetler) · K-A2a (a) seçildiyse `ortak_sha256` + `rol_karti_sha` · S için `sabit_kisim_sha256` (talimat + metin; üç tekrarda aynı, okuyucular arasında (b)'de modelsiz olarak aynı, (a)'da farklı) + `girdi_kayit_sha` | alan yok; yalnız `gonderilen_sha256` | K-A2a, K-A2c |
| P-3 | Blok sınırı artefaktı | `pasaj_siniri`'nin blok ilk ayetinde konma oranı, öteki ayetlerle yan yana, okuyucu başına; betimleme, eşik yok | raporlanmaz | K-A2b |
| P-4 | Çıktı sınırı provası | API'siz çıktı boyu kestirimi en büyük blokla (12 ayet). Kestirim düşünme belirteçlerini içermez (Q-26'da çıktının %42–54'ü); bu bilinen sınır olarak yazılır. Kestirim + Q-26 düşünme payı 16000'in %70'ini aşarsa **blok boyu değişmez**, kullanıcıya dönülür (seçenekler: bloğu iki çağrıya bölmek, küme yine blok; ya da `max_tokens` değişikliği) | prova yok; sınır ilk çağrıda görülür | K-A2b |
| P-5 | Yenileme sınırı | md. 97a'nın "okuyucu başına en çok 2" sınırı blok ve S çağrılarının toplamına uygulanır | S çağrıları için ayrıca okuyucu başına 1 | K-A2c (a) |

Not: Beklenen gönderilen-metin SHA tablosu (faz 1: (a) ve (b)'de 36, (c)'de 18 değer; iki üretim aynı SHA) bir kayıt işidir, Seviye 1'dir; bu pakette sorulmaz.
**Ne zaman önerildi.** P-1, P-2, P-3 ve P-4'ün %70 eşiği matematikçi taslağından geliyor. P-1 (b), P-4'teki "blok boyu değişmez" ve P-5 bu denetimde yazıldı. **Eğilim.** Yönetici: yönetici belirleyecek · matematikçi görüşü: P-1…P-4 (a); P-5 görüş yok · denetçi eğilim bildirmez.
**Sade:** Önceki üç kararın kayıt ayrıntıları: yeni ölçünün adı, hangi parmak izlerinin tutulacağı, yapay bölüm sınırının izlenmesi, çıktı sınırına sığma provası, tekrar hakkı.
