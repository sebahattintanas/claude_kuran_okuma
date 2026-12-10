# K-A2 ve K-A3 — iki yeni Seviye 3 kart · TASLAK (matematikçi)

Mercek Oturum 25 (gece; belgelerdeki tarih 2026-12-11) · hazırlayan: matematikçi · durum: **taslak, karar değil**; kullanıcıya gitmeden önce denetçiden geçer.
Dayanak: `notlar/okuma2/PILOT_KRITIK_YOL.md` §1–§3; şema taslağı `notlar/ONKAYIT_okuma2_sema_taslak.md` 1.1.6 (§2 sat. 41–43, §4 sat. 142–172, §5 sat. 237–264, §6 sat. 286–314, §8 sat. 380–409);
KARARLAR md. 96a/b, 97a, 101b, 125a, 126a, 127b, 133, 134; `notlar/KUYRUK_okuma2.md` Q-31 (MQ31); `notlar/ekip_masasi/okuma2_tur2/matematikci.md` §D, §F; `betikler/kor/kor_api.py`.
Kur'an üzerinde ölçüm, sayım ya da API çağrısı yapılmadı. Örnekler sentetiktir; sûre 37'den ayet yoktur. Aşağıdaki sayılar çağrı sayısı ve sentetik uyum değeridir, ölçüm değildir.

---

## K-A2 — Okuyucu A ile B'yi ne ayırır · blok başına çağrı tasarımı · sûre sonu işleri

- **Seviye:** 3 (usul + ön-kayıt tanımı + yeni araç kullanımı; (b) seçilirse yeni model = yeni okuyucu tanımı).
- **Ne zaman önerildi:** Mercek Oturum 25 gece, kritik yol planı §1 (K-A2 "YENİ"); bu taslak aynı gece.
- **Kota / koşu:** bu kart koşu açmaz; API çağrısı yok. Kartın gereği pilot koşu kartına (K-A14) girer.
- **Açık ön-kayıt sayısı:** 1 (Okuma 2 şema taslağı 1.1.6). Bu kart yeni ön-kayıt açmaz; seçilen seçenek şemanın §2, §4, §6 ve §8 metnine işlenir.
- **Neden şimdi:** Hiçbir belge okuyucu A ile B'nin neyle ayrıldığını söylemiyor. Şema "aynı okuyucunun tekrarlarında `gonderilen_sha256` aynı" diyor (sat. 42), okuyucular arasındaki kuralı söylemiyor. A ve B aynı model, aynı talimat ve aynı paketle çağrılırsa gönderilen gövde birebir aynı olur. O zaman B'nin 1. tekrarı, A'nın 4. tekrarından başka bir şey değildir. U (okuyucular arası uyum) ile K (okuyucu içi kararlılık) aynı şeyi ölçer, Δ = K − U beklentide 0 olur. md. 97a / MQ31'in "Δ ≈ 0 ise model içi tekrar uyumu" etiketi böylece tasarım gereği, kendiliğinden yapışır.

### 1. Ana soru: A ile B'yi ne ayırır

Ortak kurallar (her seçenekte): K, aynı (okuyucu, blok) için gönderilen gövdesi birebir aynı 3 çağrının α'sıdır (blok kümeli BCa, md. 134 S3). U, iki okuyucunun önceden belirlenmiş 1. tekrarları arasındaki α'dır (md. 97a; md. 134 S7). Δ okuyucu başına hesaplanır.

| | A ile B arasındaki fark | U neyi ölçer | K neyi ölçer | Δ = K − U'nun anlamı | `gonderilen_sha256` kuralı | Çağrı (faz 1 + sûre sonu + doğrulama) | Bedel |
|---|---|---|---|---|---|---|---|
| **(a)** | Aynı model; farklı rol kartı / talimat çerçevesi (ör. "dilbilimci gözüyle okur" / "anlatıbilimci gözüyle okur") | model gürültüsü + çerçeve etkisi | model gürültüsü (aynı çerçeve) | çerçevenin uyuma etkisi (gürültü üstü) | aynı okuyucunun tekrarlarında aynı; okuyucular arası **farklı**. Ortak kısım (paket + kod kitabı + ortak talimat) için ayrı `ortak_sha256`, iki okuyucuda aynı olmalı | 108 + 6 + 4 = 118 (+ ≤ 4 yenileme) | **Şema önkoşulunu bozar:** §4 sat. 166 "uyum yalnız girdi SHA'sı iki okuyucuda aynıysa" der ve `girdi_sha` talimatı kapsar (§2 sat. 35). (a) için `girdi_sha` ortak kısma daraltılmalı, rol kartı ayrı `rol_karti_sha` olmalı (şema değişikliği). Tanım alanları rol kartından etkilenir: A dil alanlarında, B anlatı alanlarında "daha çalışkan" olur. Böylece U güvenilirliği değil bakış farkını ölçer. md. 96a "okuyucu rol kartı (yeni üye)" tek kart varsayıyordu; iki kart iki yeni üye demektir (K-A10'u büyütür). |
| **(b)** | Farklı model; aynı talimat, aynı paket, aynı rol kartı | model farkı + gürültü | o modelin gürültüsü | modelden gelen fark (okuyucu yetkinliği dahil) | aynı okuyucunun tekrarlarında aynı. Okuyucular arasında yalnız `model` alanı yüzünden farklı. Ek alan `govde_modelsiz_sha256` (gövdeden `model` anahtarı çıkarılarak) iki okuyucuda **aynı olmalı**; doğrulayıcı denetler | 108 + 6 + 8 = 122 (doğrulama her model için 4) (+ ≤ 4) | **Hangi modellere erişildiği bilinmiyor.** Kullanıcıya, anahtarının API'de hangi modellere eriştiği sorulmalı. Model adı bu kartta uydurulmaz; seçim ortam doğrulamasıyla (`kor_api.py dogrulama --model …`, 4 çağrı) teyit edilir. Farklılık modelden gelir: zayıf model U'yu düşürür, U düşüklüğü "şema belirsiz" ile "okuyucu zayıf" arasında ayrılamaz. Bu yüzden K ve doldurma / `belirsiz_*` oranları okuyucu başına ayrı raporlanmalı. İki model de aynı aileden (Claude) olur: MA2 §F "aynı aile uyumu şişirir" riski azalır ama kalkmaz. Parametre simetrisi: `temperature` gönderilmez (Q-29 notu: bir model 400 verdi); `max_tokens` iki modelde aynı; çıktı sınırı küçük modelde farklıysa (b) uygulanamaz. |
| **(c)** | Aynı model + aynı talimat; fark yalnız tohumlu blok çağrı sırası ya da blok içi satır sırası | çağrı sırası farkı: geçmişsiz çağrıda **hiç etkisi yok**, U ≡ K (beklentide). Satır sırası farkı: sıra etkisi | model gürültüsü | çağrı sırası: Δ yalnız örnekleme gürültüsü. Satır sırası: sıra etkisi | çağrı sırası: iki okuyucunun gövdeleri **aynı**, A / B ayrımı kayıtta yalnız etiket. Satır sırası: farklı | 108 + 6 + 4 = 118 | U ≈ K, Δ anlamsızlaşır; "iki okuyucu" fiilen tek okuyucunun 6 tekrarıdır. Satır sırasını karıştırmak mushaf sırasıyla okumayı (MA2 §D; şema §1 "okuma sırasını yalnız satır dizilimi taşır") bozar; anlatı katmanı (`konusan`, `pasaj_siniri`, `cevap_araligi`) sıraya bağlıdır. |
| **(d)** | Ertele | — | — | — | — | — | Pilot dondurması (K-A13) ve koşu kartı (K-A14) bekler. §2 sat. 42'deki kural okuyucular arası durumu tanımsız bırakır, doğrulayıcı yazılamaz. |
| (e) bilgi | 2 × 2 tasarım: {model 1, model 2} × {çerçeve 1, çerçeve 2} | model ve çerçeve etkisi ayrı kestirilir | — | ayrıştırılmış | dört okuyucu, her biri kendi sabit gövdesiyle | 216 + 12 + 8 = 236 | Çağrı iki katı; pilot amacını (şema geliştirme) aşar. Yalnız kayıt için yazıldı, önerilmez. |

**Sentetik örnek (ölçüm değil).** Bir nominal alanda pilot sonucu şöyle çıksın: K_A = 0,92, K_B = 0,90, U = 0,85. O zaman Δ_A = 0,07 ve Δ_B = 0,05 olur.
- (a)'da okuma şöyledir: "rol kartı farkı, tekrar gürültüsünün üstüne 0,05–0,07 kadar ayrışma ekliyor".
- (b)'de okuma şöyledir: "model farkı 0,05–0,07 ekliyor". K_B < K_A ise B modeli kendi içinde de daha kararsızdır.
- (c)'de (çağrı sırası) beklenen Δ 0'dır. 0,07 çıksa bile bu yalnız 18 kümeli örnekleme oynaklığıdır; BCa aralığı 0'ı kapsar.
- Üç seçenekte de U = 0,85 "bağımsız güvenilirlik" sayılmaz (md. 97a). (b)'de bu sayı insana en yakın yorumu taşır: "iki ayrı makine okuyucu".

### 2. Alt soru: her blok ayrı, geçmişsiz çağrı mı?

**Tavsiye: evet.** Her (okuyucu, tekrar, blok) üçlüsü için ayrı ve geçmişsiz bir çağrı yapılır. Önceki blokların okuyucu çıktısı verilmez. Gerekçeler:
1. **`gonderilen_sha256` kuralı ancak böyle tutar.** Önceki blok çıktısı girdiye eklenirse, 2. bloktan itibaren her tekrarın gövdesi farklı olur, çünkü her tekrarın önceki çıktısı farklıdır. Şemanın "aynı okuyucunun tekrarlarında aynı" kuralı (sat. 42) o noktada bozulur ve K artık sabit girdide model gürültüsünü ölçmez.
2. **Bağımlılık ve hata yayılımı:** zincirli çağrıda 3. bloktaki bir gönderge hatası 4.–18. bloklara taşınır. Bloklar artık bağımsız küme olmaz, blok kümeli BCa (md. 134 S3) kümeler arası bağımlılığı varsaymadığı için yanlış dar aralık verir.
3. Tohumlu çağrı sırası (sat. 42), kesintide sürdürme (plan §2 `kor_api.py` toplu mod) ve tek blok yenilemesi ancak geçmişsiz çağrıda mümkündür.
4. Bağlam her çağrıda kısa kalır. Bu, 16000 token çıktı sınırı için de önemlidir (Q-26'da tek çağrı 9–10 bin token).

**Bedel:** bloklar arası başvuru kaybolur. Örnekler: önceki bloktaki bir göndergeye işaret eden zamir, blok sınırını aşan söz birimi (`soz_birimi_id`), ikinci kutbu yeni blokta olan uç (şema: "uç ikinci kutbun ayetinde yazılır"), ±3 pencere.
**Hafifletme (bağlam varyantı; kart içinde alt seçenek):**
- (i) **yalnız blok.** En temiz seçenektir, başvuru kaybı en büyüktür.
- (ii) **blok + önceki 3 ayet salt okur bağlam.** Bağlam ayetleri `birim_no`'larıyla gösterilir ve "bağlam — kodlanmaz" diye işaretlenir. N = 3, md. 102'deki pencereyle aynıdır. Uç ve gönderge önceki ayetlere başvurabilir, ama yalnız kendi bloğunun satırları kodlanır. 1. blokta bağlam yoktur.
- (iii) **paket 1'in tamamı + "yalnız şu satırları kodla" görevi.** Başvuru kaybı yoktur. Girdi her çağrıda 182 ayettir, okuyucu sonraki ayetleri görür (mushaf sırasıyla okuma varsayımı gevşer), blok dışı kodlama riski vardır.

Matematikçi görüşü (ii). Blok paketleri `okuma2_girdi.py` ile önceden üretilir ve her birinin SHA'sı vardır. Her (okuyucu, blok) için **beklenen `gonderilen_sha256` tablosu** koşudan önce donar: (a) ve (b)'de 2 × 18 = 36 değer, (c)'de 18 değer. Bu Q-26 emsalidir (beklenen gövde e70518d9…). Doğrulayıcı her çağrıyı tabloyla karşılaştırır.

**Artefakt denetimi (betimleme, eşik yok):** blok sınırları 10 ayetlik yapay sınırlardır. `pasaj_siniri`'nin blok ilk ayetinde konma oranı, öteki ayetlerdeki oranla birlikte okuyucu başına raporlanır. Bloğun ilk ayetinde belirgin bir yığılma, sınırın metinden değil çağrı tasarımından geldiğini gösterir.

### 3. Alt soru: sûre sonu işleri hangi çağrıda

| İş | Şemadaki zaman | Önerilen çağrı |
|---|---|---|
| `pasaj_siniri` | "blok sonunda donar" (sat. 81, 365) | **Blok çağrısının içinde**, sûre sonu çağrısında değil. Sûre sonu çağrısı bunu değiştiremez. (Görev metnindeki "sûre sonu" listesinde geçiyor, ancak şema blok sonu diyor; şema metni korunur.) |
| uç Kat 3 birleştirmesi (`uc_birlestirme.jsonl`) | sûre sonu; okuyucu yalnız aynı kutbu birleştirir (md. 98a) | **Sûre sonu çağrısı S** |
| `anlam_no` kararı | sûre sonunda, ≥ 2 tanık ayet (md. 101a) | **S** |
| `uzak_hafiza.jsonl` (hafızadan uzak bağlantı önerisi) | kilitten sonra, paket 2'den önce mühürlenir (md. 94c) | **S**. Mühür S'nin çıktısından sonra, paket 2 teslim edilmeden önce yapılır. |
| konkordans (paket 2) | kilit + mühürden sonra | **Faz 2 çağrısı** (sayısı K-A14'te sorulur) |

**Çağrı S tasarımı (öneri):** (okuyucu, tekrar) başına bir geçmişsiz çağrı yapılır, toplam 2 × 3 = 6.
- Girdi: sûre sonu talimatı + paket 1 metni (182 ayet, mushaf sırası) + **o tekrarın kendi kilitli blok kayıtlarından** yalnız gereken alanlar (uç kayıtları, kavram tanık listeleri).
- Kendi çıktısını görmek burada yalıtım ihlali değildir, çünkü aynı okuyucunun aynı tekrarıdır. Öteki okuyucunun ya da öteki tekrarın çıktısı verilmez.
- S, blok kayıtlarını değiştiremez (paket 2 kuralının emsali). Blok kayıtları S'den önce SHA ile kilitlenir.

**S'de `gonderilen_sha256` kuralı ayrışır.** Girdi tekrarın kendi çıktısını içerdiği için üç tekrarın gövdeleri zorunlu olarak farklıdır. Öneri: `sabit_kisim_sha256` (talimat + metin) üç tekrarda ve iki okuyucuda aynı olmalı ((b)'de modelsiz olarak). Değişken kısım `girdi_kayit_sha` olarak kayda geçer. Sonuç olarak S alanlarında K artık "sabit girdide model gürültüsü" değildir, "**zincir kararlılığı**"dır (blok çıktısının oynaklığı + S'nin oynaklığı). Ad ve raporlama bu etiketle yapılır, birincil K tablosuna karışmaz.

Değerlendirilen öteki yollar:
- **S2: betik aday önerir, okuyucu onaylar.** Kat 3'te aynı lemmalı kutuplar aday olarak önerilir. Bu yol K'yı temizler, ancak yeni bir ön-dolgu katmanı demektir (md. 132 kapsamı dışında). Yeni Seviye 3 gerekir.
- **S3: son blok çağrısına eklemek.** Reddedildi: son blok çağrısı öteki 17 bloğu görmez.

**Çağrı sayısı özeti ((b) ile):** ortam doğrulaması 8 + faz 1 blok 108 + S 6 = 122. Buna okuyucu başına en çok 2, toplam en çok 4 yenileme eklenir (md. 97a). Faz 2 (paket 2) için iki seçenek var: her tekrar için çağrı (6) ya da yalnız 1. tekrar için (2). Bu K-A14'te sorulur.
**Prova (API'siz, kart gereği):**
- Sentetik 10 ayetlik bir blok kaydıyla çıktı boyu kestirilir. Kestirim 16000 token sınırının %70'ini aşarsa blok boyu 10 ayetten küçültülür. Blok boyunun değişmesi küme tanımını değiştirir (MA2 §B "18 blok"), bu yüzden karar koşudan önce verilir.
- Beklenen SHA tablosu iki kez üretilir ve iki üretim aynı SHA'yı vermelidir.

**Sade:** İki yapay okuyucu birbirinden ne bakımdan farklı olacak? Bu belirlenmezse "iki okuyucu anlaştı" sonucu aslında "aynı okuyucu kendisiyle anlaştı" anlamına gelir. Ayrıca her 10 ayetlik bölüm ayrı ve hafızasız okunur. Sûrenin bütününe bakan işler (aynı kutupları birleştirme, kelime anlamı ayırma, hafızadan uzak bağlantı) bölümler kilitlendikten sonra ayrı bir son çağrıda yapılır.

**Eğilim:** Yönetici: yönetici belirleyecek · matematikçi görüşü: **(b) + geçmişsiz blok çağrısı, bağlam varyantı (ii) + sûre sonu çağrısı S.** Gerekçe: (b) şemanın "girdi SHA'sı iki okuyucuda aynı" önkoşulunu bozmayan, U ile K'yı birbirinden ayıran tek seçenektir. (a) önkoşulu bozar ve U'yu bakış farkına çevirir, (c) U'yu K'ya eşitler. (b) için önce kullanıcıdan erişilebilen modellerin listesi alınır. Tek model erişilebilirse (b) düşer. O durumda matematikçinin ikinci tercihi (c)'dir: açıkça "tek okuyucu, 6 tekrar" olarak adlandırılır, Δ raporlanmaz, U yerine K yazılır. (a) üçüncü tercihtir.

---

## K-A3 — §8 betiklerinin pilot öncesi / pilot sonrası / tüm metin bölünmesi (usul)

- **Seviye:** 3 (usul değişikliği: şema §8 başlığı "Betikler (pilottan önce; …)").
- **Ne zaman önerildi:** Mercek Oturum 25 gece, kritik yol planı §0 "usul bulgusu" ve §2 (A / B / C).
- **Kota / koşu:** koşu yok, API yok. Karar şema metnine işlenir (§8 başlığı + tablo sütunu "zaman").
- **Açık ön-kayıt sayısı:** 1 (Okuma 2 şema taslağı 1.1.6). Yeni ön-kayıt açılmaz.
- **Neden şimdi:** §8, 20'den fazla betiğin hepsini pilottan önce istiyor. Plan bunları üç gruba bölüyor: A pilottan önce, B pilot kilidinden sonra koşar, C tüm metne kalır. §8'in bir kısmını bile ertelemek usul kararıdır. Şema pilottan sonra zaten yeniden donar (sat. 313: "pilot sonrası şema değişikliği serbest, yeniden dondurma Seviye 3"). Bu nedenle pilottan önce donan her betiğin pilot sonrasında yeniden donma olasılığı vardır.

**Ölçüt önerisi (matematikçi):** Bir betiğin ne zaman donacağını, betiğin ne zaman koştuğu değil **ürettiği şeyin ne olduğu** belirler. Kural: **ölçüme girdi üreten ya da bir pilot başarı ölçütünü hesaplayan her betik, pilotun ham çıktısı görülmeden donar.** Sonuç görüldükten sonra yazılan böyle bir betik, ölçüyü veriye göre ayarlama yolu açar. Bu, donmuş ön-kayıt kuralının betik düzeyindeki karşılığıdır. Mekanik birleştirme ve denetim betikleri (çıktısı deterministik bir eşleme ve SHA'yla doğrulanabilen) kilitten sonra yazılabilir, ama ilk koşularından önce donarlar.

B ve C gruplarının bu ölçüte göre sınıflandırması:

| Betik (plan grubu) | Ölçüm girdisi / başarı ölçütü mü | Körlük riski (sonradan yazılırsa) |
|---|---|---|
| `turet_gorunum.py` (B) | **evet**: K1 (§4 uyum listesinde K1 nominal / MASI), `pasaj` (pencere testleri, md. 102), `uc_id[]` | yüksek |
| uç grafı Kat 3 (B) | **evet**: Kat 3 B-cubed F bir uç uyum bileşeni (§4 sat. 159) | yüksek |
| `anlam_no` raporu (B) | kısmen: "kural dışı açılış 0" denetimi + `tetik_gecerli` tutarlılık raporu (betimsel) | orta |
| adres birleştirme (B) | hayır (mekanik; SHA manifestle eşit). Ancak gölge karşılaştırması bundan sonra koşar | düşük |
| kıraat birleştirme, `rasm_ozel` (B) | hayır (pilot girdisinde yok; sonradan kural) | düşük |
| keşif günlüğü zincir denetçisi (B) | hayır (kırık zincir 0) | düşük |
| `karsilastirma_denetim.py` (C) | **evet, pilotta**: başarı tablosu "Kozmik: `benzemeyen_yanlar` ≥ 2 %100; yasak ifade 0" (sat. 308) bu denetimle hesaplanır | orta. C'ye ertelenirse bu pilot ölçütünü hesaplayan betik kalmaz |
| altın küme isabeti (C) | tüm metinde; pilotta kestirilemez (6 pozitif; §4 sat. 182) | — (pilotta koşmaz) |
| örneklem çekicinin tüm metin kısımları (C) | tüm metin tabakaları "okumadan önce" donar (sat. 362) | — (tüm metinden önce donar; pilot şemayı değiştirebileceği için ertelemek doğal) |
| merkez kataloğu §6a (C) | tüm metin | — |

| | Ne yapılır | Körlük | Takvim | Denetim döngüsü | Bedel |
|---|---|---|---|---|---|
| **(a)** | Planın A / B / C bölünmesi aynen. B için alt seçenek: **(a1)** B betiği pilottan önce yazılıp donar, kilitten sonra koşar · **(a2)** B betiği kilitten sonra yazılır, ilk koşudan önce donar; yazarı pilot ham çıktısını görmemiş ajan olur, denetçi bunu teyit eder | (a1) tam. (a2) yüksek riskli üç betikte açık: Kat 3, K1 / `pasaj` ve `anlam_no` ölçüleri veriye göre ayarlanabilir; "ham çıktıyı görmemiş yazar" teyidi yalnız beyana dayanır | (a1): A + 7 betik önce. (a2): pilot ~1 oturum erken | (a1) 7 ek betik × 2–3 KALIR turu pilottan önce. (a2) aynı turlar pilottan sonra | `karsilastirma_denetim.py` C'de kaldığı için pilotun "yasak ifade 0" ve "benzemeyen yanlar" ölçütleri hesapsız kalır (her alt seçenekte) |
| **(b)** | A + B pilottan önce donar; yalnız C ertelenir | tam (B için) | en yavaş pilot başlangıcı: 7 ek betik | pilottan önce en çok tur | (a1) ile aynı. Mekanik B betikleri de (kıraat, `rasm_ozel`) pilotu boşuna bekletir. `karsilastirma_denetim.py` sorunu burada da var |
| **(c)** | §8 olduğu gibi: hepsi pilottan önce | tam | en yavaş: C betikleri (merkez kataloğu, tüm metin örneklemi) pilottan önce | en çok | C betikleri pilot sonrası şema değişikliğiyle büyük olasılıkla yeniden donar, iş iki kez yapılır |
| **(d)** | Ertele | — | pilot bu kart çözülene kadar donamaz (§8 başlığı bağlayıcı) | — | kritik yol durur |
| **(e)** | **Ölçüt temelli bölünme** (yukarıdaki kural): A + {`turet_gorunum.py`, uç grafı Kat 3, `anlam_no` raporu} + `karsilastirma_denetim.py`'nin pilot ölçütlerini hesaplayan kısmı (yasak ifade + `benzemeyen_yanlar`) pilottan önce donar. Mekanik B {adres birleştirme, kıraat birleştirme, `rasm_ozel`, keşif günlüğü denetçisi} kilitten sonra yazılır, ilk koşudan önce donar. Kalan C ertelenir | ölçüme dokunan her betikte tam; mekaniklerde düşük risk kabul edilir ve kayda geçer | A + 4 ek betik önce; (b)'den hızlı, (a2)'den yavaş | 4 ek betik × 2–3 tur pilottan önce | karşılaştırma denetimini ikiye bölmek bir betik yerine iki parça demektir. Sınıflandırma tablosunun kendisi de denetçiden geçmeli. (e) bu taslakta, plan okunduktan sonra yazıldı (plan önerisi değildir) |

**Her seçenekte ortak kural (öneri):**
- Pilot sonuçları **pilottan önce donmuş** betik sürümleriyle hesaplanır ve raporlanır.
- Pilot sonrası yeniden dondurmada betik değişebilir. Değişen sürümle pilot verisi yeniden hesaplanırsa çıktı "pilot sonrası sürüm — keşif" etiketi taşır ve pilot raporunun yerine geçmez.
- §8 tablosuna "zaman" sütunu eklenir: `pilot_oncesi_donar` / `kilit_sonrasi_ilk_kosudan_once_donar` / `tum_metin_oncesi_donar`.

**Sade:** Pilot verisini işleyen programlardan hangileri pilottan önce yazılıp mühürlenmeli? Ölçüm sonucunu etkileyen bir program sonuç görüldükten sonra yazılırsa, ölçü farkında olmadan veriye göre ayarlanabilir. Yalnız kayıt birleştiren mekanik programlar ise sonra yazılabilir.

**Eğilim:** Yönetici: yönetici belirleyecek · matematikçi görüşü: **(e)**, ikinci tercih (b). (a) seçilecekse (a1) seçilmeli: (a2), ölçüme girdi üreten üç betiği sonuç görüldükten sonra yazdırır. Hangi seçenek seçilirse seçilsin `karsilastirma_denetim.py`'nin pilot ölçütlerini hesaplayan kısmı pilottan önce donmalıdır. Aksi halde pilot başarı tablosunun "Kozmik" satırı (sat. 308) hesaplanamaz.

---

### Denetçiye notlar (taslak içi)
1. (b)'deki `govde_modelsiz_sha256` ile (a)'daki `ortak_sha256` yeni kayıt alanlarıdır. Seçilen seçenek şema §2 sat. 41–43'e işlenir; doğrulayıcı satırı (§8) da genişler.
2. Sûre sonu çağrısındaki "zincir kararlılığı" adı ve birincil K tablosundan ayrı tutulması matematikçi önerisidir, kararlarda yoktur.
3. (e) seçeneği ile K-A3'teki sınıflandırma tablosu plan belgesinde yoktur. Bu taslakta, plan okunduktan sonra yazıldı.
4. `kor_api.py`'deki `--hedef` varsayılanı 37'dir (yerel puanlama, `sure_tahmin`). Okuma modu buna dokunmaz. Toplu mod yazılırken bu varsayılanın okuyucu gövdesine sızmadığı sınanmalı (bilgi; okurken fark edildi).
