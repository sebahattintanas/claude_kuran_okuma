# Denetim — şema taslağı 1.1.6 teyidi (A) ve 1.1.5/1.1.6 → 1.1.7 (B)

Denetçi (bağımsız), Mercek Oturum 28, 2026-12-11. Denetlenen dosyalar değiştirilmedi, commit atılmadı.
Girdiler (sha256, ilk 16):
- şema HEAD (cf4c3d67) 1.1.6 `3bf2d301f7170ba7`; çalışma ağacı 1.1.7 `6c33baf99e17697597aeb9b9ea2f2dd2e29b4eccbe7fabf7664a7d841823d7b6` (iddia ile eşit);
- `PILOT_KRITIK_YOL.md` HEAD `164e190455291a3d`, çalışma ağacı `1b9f7aa2cf7b5d45` (iddia ile eşit);
- `SEMA_117_DEGISIKLIK.md` `598b9c7f127b05ed`; KARARLAR `4ebef44074c08149` (md. 135–140 sat. 2092–2130).

## 0. Otomatik denetimler
- `cd tablolar && python ../betikler/turkce_denetim.py`: karşılıksız kök **0**, rc 0.
- `anahtar_denetim.py` (`betikler/`, `PYTHONHASHSEED=0`): tabanla tek fark 2. satır ("taranan 83827", taban 83696); BOZUK 258 = 258; öteki satırlar bayt eşit. Önceki iki denetimde de aynı fark vardı (`rapor_ka2_ka3_kart.md` sat. 32); bu işle ilgisi yok.
- `boyut_denetim.py`: çıktı yok, rc 0.
- Şema 1.1.7 NFC: evet (`unicodedata.is_normalized`).
- `uyum_sinama.py` (`PYTHONHASHSEED=0`, iki koşu): 44/44, rc 0, çıktılar bayt eşit.
- Çalışma ağacında bu işin dışında da değişiklik var: `betikler/kor/kor_api.py` (başka ajan), izlenmeyen `KART_KA4–6_TASLAK.md`, `KOR_API_DOGRULAMA_MAKS_DEGISIKLIK.md`, `rapor_kor_api_dogrulama_maks.md`. Eşleme dosyası bunu doğru söylüyor. Commit ayrılmalı (Ö-B9).

---

## (A) 1.1.6 teyidi — **GEÇER**

Diff `940a8ddf..799acdfd` (şema): `-U0` ile 13 hunk; eşleme dosyası `SEMA_116_DEGISIKLIK.md` 13 diyor, sayım doğru. Her hunk eşlemede var.
SHA iddiaları tam değerle doğrulandı: 1.1.5 (9145c1ab) `2c21535b…`, 1.1.6 `3bf2d301…`, `uyum.py` `68eb2471…` (9145c1ab ile HEAD arasında değişmedi), `uyum_sinama.py` 9145c1ab'de `006ae98c…`, şimdi `816f276c…`, gölge taslağı `e9391ad3…`, `SEMA_115_UYUM_v02_DEGISIKLIK.md` `eada7d57…`.

| Madde | Denetim isteği (`rapor_sema_115_uyum_v02.md` §5 / Bulgular) | 1.1.6'da | Sonuç |
|---|---|---|---|
| 128a | md. 128a metni birebir, yorumsuz | ölçek tablosu sat. 128: kullanıcı sözü "(a) PABAK birincil", seyrek tanımı ve seçilmeyen (b) / (c) KARARLAR ile birebir | tamam |
| 128b | `sinirli` / `guvenilmez`, bant boşluğu | 0,67–0,80 `sinirli` MA2 B'ye atıflı (MA2 B `okuma2_tur2/matematikci.md` sat. 31 ile aynı), boşluk md. 128b'ye atıflı; kullanıcı sözü "(a) sinirli"; `kestirilemedi` "kod `bant()`" etiketli | tamam |
| 128c | "ayet içi" → "sûre içi, pencereli" | sat. 155–158. "ayet içi Macar eşlemesi" dizgesi HEAD'de yalnız sat. 157'deki alıntıda geçiyor (tam tarama) | tamam |
| §9, durum, §11-9 | 1.1.6 satırı | var | tamam |
| H-a | kuyruk Q-57 atfı eşlemeye | `SEMA_115_UYUM_v02_DEGISIKLIK.md` +1 satır; kuyruk sat. 392'deki metin satırla aynı | tamam |
| H-b | `k_tetik` adayı + Z-3 | §8 `okuma2_girdi.py` | tamam |
| H-c | H1 koşullu κ md. 133 sırasında | §4 Uç | tamam |
| H-d | k = 1 kenarı + sınama | §4 md. 134 bloğu, §8, `uyum_sinama.py` 44/44 (yeniden koşuldu) | tamam |
| H-e | "ikili" bilgi notu | "bilgi, karar değil" etiketiyle | tamam |
| H-f | "(denetim B-9; md. 134 metninde yok)" | var | tamam |
| H-g | §12-9 tek ölçüt | (i) küme eşitliği = 26, (ii) kesişim boş; "⊆ 26" kalktı, gerekçe yazılı | tamam |

§6 gölge karşılaştırması maddesi (`- **Gölge karşılaştırması** (` … `pilotta nasıl davrandığını betimler.\n`): 1.1.5, 1.1.6, 1.1.7 ve `GOLGE_KARSILASTIRMA_TASLAK.md` §8'de **bayt eşit**. Dört dosyada da 45 satır, 7738 bayt, sha256 `dfb1f5e4b549dd29…`, birer kez geçiyor.

Ö-A1 (hafif): sat. 128'de md. 128a cümlesi "nominal κ / α (…)" parantezinin içine iç içe parantezle girmiş. Okunuyor ama "iki okuyucuda birincil ölçü sırası md. 133" parçası kolayca karışıyor. Dondurmadan önce tek cümleye bölünebilir.
Ö-A2: §11-9 "Durum (1.1.6): … fark teyidi bekliyor". Bu rapor o teyittir; bir sonraki sürümde "teyit: `rapor_sema_117.md` (A) GEÇER" yazılabilir.
Ö-A3 (bilgi): H-d'deki "v0.1.1'de PABAK 1,0 `guvenilir` verirdi" cümlesini yeniden koşmadım. Kaynağı denetim §3 (ii); eski sürümle yaprak farkı ayrıca istenmedi.

---

## (B) 1.1.7 — **KALIR (dar: Z-1)**

### B.1 İddia–kanıt
- **Hunk ↔ eşleme:** `git diff` 19 hunk; hepsi `SEMA_117_DEGISIKLIK.md`'de bir satıra düşüyor. Eşlemede satır numarası verilen 36 yeri tek tek okudum; hepsi 1.1.7'deki satırla uyuşuyor.
- **Kullanıcı sözleri:** altı alıntı md. 135–140 ile birebir. md. 136'daki beyan ("2026-12-11 01:13: 'sanırım fable da kullanabilir'") da birebir.
- **"Değişmedi" iddiaları diff ile doğrulandı:**
  - §6 gölge bloğu bayt eşit (yukarıda).
  - §6'nın "Okuyucu / hakem dışlaması" maddesinden §7'ye kadarki 83 satırı satır satır eşit.
  - 1.1.6 §9 satırı değişmedi; yalnız arkasına ekleme var.
  - `PILOT_KRITIK_YOL.md`'de yalnız 3 hunk var (sat. 3, §1, §2); §0 ve §3–§5 değişmedi.
- **`DOĞRULANMADI` (md. 136):** `claude-fable-5-2` şemada sat. 308–309 (§6), 534 (§9) ve 550 (§11-1) olmak üzere üç yerde geçiyor; üçünde de "DOĞRULANMADI / doğrulanmadı" var. `PILOT_KRITIK_YOL.md` §1'de de "B modeli doğrulanmadı" yazıyor. §2 "Okuyucular arası gövde" ve §4 sat. 186 model adı vermiyor. Eksik yok.
- **≈ 122 çağrı:** kart Ek 1 (b) "108 + 6 + 8". (a)'nın "108 + 6 + 4"ü ile karşılaştırınca 8 = iki modelin 4'er doğrulama çağrısı. Şemadaki "S (6) ve ortam doğrulaması" okunuşu bununla tutarlı.

### B.2 Karar → metin (md. 135–140)
| Karar | Gereği / içerik | Metinde | Not |
|---|---|---|---|
| 135 | §1 / §3 / §5; manifest MT6 §5 opak; §11-8 Q-50 → Q-51; izin listesi + yasak desen + enjeksiyon | hepsi var; §11-8 düzeltmesi doğru (kuyrukta Q-51 = zaman / mekân, sat. 358) | "dizinin biçimi girdi betiğinde sabitlenir" kart Ek 1 (c) bedel hücresinden geliyor, kaynağı yazılı |
| 136 | atama, doğrulama, sınananlar, `govde_modelsiz_sha256`, U / K okuyucu başına, ≈ 122 | hepsi var | Ö-B1 (doğrulama komutu) |
| 137 | geçmişsiz blok, 3 ayet bağlam, kayıt 0, MA2 §B, §2 sat. 42 cümlesi | hepsi var; sat. 34 cümlesi karar metniyle birebir | Ö-B2 (talimat) |
| 138 | kural, gruplar, ortak üç madde, "zaman" sütunu, sınıflandırma denetçide, beyan | kural cümlesi birebir; beyan sat. 414–415'te | B.4'e bakınız |
| 139 | S tanımı, girdi, Kat 3 / `anlam_no` / `uzak_hafiza`, `pasaj_siniri` blokta, betimleme | hepsi var (§2, §3 üç yer, §4, §5 konkordans, Y-3) | **Z-1** |
| 140 | P-1…P-5, SHA tablosu Seviye 1 | hepsi var | Ö-B3, Ö-B4 |

**Kararda olmayan ama karar gibi yazılmış bir şey var mı?**
- §2 sat. 57–58: "S'de `gonderilen_sha256` tekrarlar arasında aynı olmak zorunda değildir … (kart Ek 4, bilinmesi gereken 2; md. 139 metninde yok; §12-14)" — **uygun.** Kart bunu bir olgu olarak yazıyor: girdi o tekrarın kendi kayıtlarını taşıdığı için gönderilen metin farklı olur. md. 137'nin kuralı "(okuyucu, blok)" diye sınırlı olduğundan S'yi zaten kapsamıyor. Cümle yeni bir kural koymuyor; bir çelişkiyi önlüyor. Etiketi ve §12-14 bağlantısı doğru. P-2'nin `sabit_kisim_sha256`'sı yerine geçen denetimi kuruyor.
- §2 sat. 59: "(her (okuyucu, blok) için, koşudan önce donar)" kart Ek 2'deki 5. bilinmesi gereken maddesinden ve Ek 5 notundan geliyor; md. 140 metninde yok ve etiketsiz. Yukarıdaki cümleyle tutarlı olsun diye aynı etiket konmalı (Ö-B3).
- §12-10'daki "1.1.7 ikinci okumayı yazdı (tür sayısı değişmedi)" bir yorum seçimi. §12'de açıkça "tek anlamlı değil" diye yazılmış ve sat. 266 yalnız karar cümlesini taşıyor. Kabul edilebilir.
- §8 sat. 414–418'deki matematikçi sınıflandırması "öneri, denetçi teyidi bekliyor" diye etiketli; karar gibi değil. `golge_karsilastirma.py` için "şemayla birlikte donar (md. 131)" ifadesinin dayanağı gölge taslağı sat. 154 ("Betik … pilottan önce SHA ile donar (şema dondurmasıyla birlikte)"). Uygun.

### B.3 §12-10…15 gerçekten açık mı
| No | Açık mı | Not |
|---|---|---|
| 10 | evet | md. 135 alanın adını ve biçimini vermiyor; "testine girer" ifadesi tür mü hedef mi, belirsiz. YAPILACAKLAR sat. 8749 da var |
| 11 | evet | md. 97a'nın "model içi tekrar uyumu" adı aynı modeli varsayıyor; md. 136 yeni bir ad vermiyor |
| 12 | evet | "kayıt 0" satır için açık, başvuru için açık değil (uç ikinci kutbun ayetinde, md. 98a) |
| 13 | kısmen | Sınıflandırma bu raporla öneriye bağlandı (B.4). Örneklem çekicinin bölünmesi ve altın isabetindeki "görmemiş ajan" teyidi açık kalıyor |
| 14 | evet, ama yarısı md. 139'dan çıkarılabilir | S (okuyucu, tekrar) başına olduğuna ve `uzak_hafiza` S'de üretildiğine göre en yakın okuma "(okuyucu, tekrar) başına 6 dosya". Paket 2'nin hangi tekrardan sonra verildiği gerçekten açık. **Eksik: Z-1** |
| 15 | evet | %42–54'ün hangi ucu kullanılacak, yazılı değil |

### B.4 §8 "Zaman (md. 138)" sütunu
Adıyla geçen betikler md. 138 ile birebir uyuşuyor:
- `turet_gorunum.py`, Kat 3, `anlam_no` → pilottan önce;
- dört mekanik betik → kilitten sonra yazılır, ilk koşudan önce donar;
- `karsilastirma_denetim.py` → bütünüyle pilottan önce;
- altın isabeti → yazar şartı.

`golge_fark30.py` "koştu", `golge_karsilastirma.py` "şemayla donar, kilitten sonra bir kez" — ikisi de md. 131 ile tutarlı. "Denetçi sınıflandıracak" satırları 14 + 1, sayım doğru.
Yine de sat. 407–408 grup adlarını `PILOT_KRITIK_YOL.md` §2'ye bağlıyor ve md. 138 "A grubu … pilottan önce donar" diyor. 14 satırın 12'si plan A listesinde var. Bu satırların yer tutucuları kararın kendisinden doldurulabilirdi (Ö-B5). Aşağıdaki tablo bunu ve kalanları kapatmayı öneriyor.

### B.5 Denetçi sınıflandırma ÖNERİSİ (md. 138: "Sınıflandırmayı denetçi yapar")
Kural (md. 138, birebir): *ölçüme girdi üreten ya da başarı ölçütü hesaplayan betik, ölçtüğü verinin ham çıktısı görülmeden donar.*
Kısaltmalar: **P** = pilottan önce donar · **K** = kilitten sonra yazılır, ilk koşudan önce donar (yalnız mekanik) · **T** = tüm metne ertelenir (tüm metin ham çıktısından önce donar).
Bu bir öneridir, ölçüm değildir. Kesin olmayan satırlar "kullanıcıya" diye işaretlendi.

| # | §8 satırı | Öneri | Gerekçe (kuralın hangi kolu) |
|---|---|---|---|
| 1 | `okuma2_girdi.py` | **P** | Ölçüme girdi üretir: paket, blok paketleri + bağlam (md. 137), numaralı kelime dizisi (md. 135), ön-dolgu. Plan A |
| 2 | `okuma2_sablon.py` | **P** | Okuyucunun gördüğü boş kayıt, yani girdi. Plan A |
| 3 | şema doğrulayıcı (+ `okuma2.schema.json`) | **P** | Blok sonunda hangi kaydın geçerli olduğuna, yenilemeye (md. 97a / P-5) ve SHA kurallarına (md. 136, 137, 140) karar verir. Ölçüme girecek veriyi belirler. Plan A |
| 4 | kalıp / uç / 🜂 tetikleyicileri | **P** | Ön-dolgu adaylarını üretir; "kural ↔ okuyucu" κ'sının kural tarafıdır. Plan A |
| 5 | konkordans (paket 2) | **P** | Faz 2'nin girdisidir. Lemma kümesi okumadan önce donar (md. 94c), okuyucu çıktısına bağlı değildir. Plan A ("SHA dondurmaya girer") |
| 6 | taban–morph kelime hizası | **P** | md. 135'teki k numarası ve hizalama bu tabana dayanır, yani girdi. Betik var (DONMAMIŞ taslak). Plan A'da adı yok, eklenmeli |
| 7 | hizalama (H1–H3) + uyum (`uyum.py`) | **P** | Başarı ölçütünü hesaplar (bantlar, md. 101b / 128). Plan A ("`uyum.py` dondurma") |
| 8a | örneklem çekici: pilot 20 ayet (md. 102), kör çift | **P** | Pilot ölçümünün girdisi. Plan A |
| 8b | örneklem çekici: B tabakaları, %10 R = 3 alt örneklemi (md. 97a), kullanıcının 40 ayeti (md. 102) | **T** | Tüm metin girdisidir, pilot verisini ölçmez. Tüm metin okumasından önce donar (kart Ek 3; şema sat. 418 matematikçi önerisi) |
| 8c | örneklem çekici: `kacirilan` sınaması, altın denetimi (Q-25) | **P, eğer pilotta kullanılırsa; değilse T — kullanıcıya (K-A12)** | `kacirilan` sınaması 37'yi içeren karışık örneklemle yapılıyor (§5 Y-3). Pilot kayıtlarını ölçüyorsa (md. 131 gölge karşılaştırması pilot `kacirilan` kayıtlarını kullanıyor) kural P der. Satır üçe bölünmeli |
| 9 | anlatı ön-dolgusu | **P** | Gizli ön-dolgu; "kural ↔ okuyucu" κ'sının kural tarafı (md. 132). Plan A |
| 10 | `meal_hiza` denetimi | **P** | Okuyucu çıktısı üzerinde kapsam ölçütü hesaplar. Plan A'da doğrulayıcının parçası |
| 11 | örnek denetimi | **P** | Paket okuyucuya gitmeden önce sızıntıyı keser. Plan A |
| 12 | yalıtım denemesi | **P** | Körlüğün ön koşuludur ve ilk çağrıdan önce koşar; "kilitten sonra" olamaz. Plan A'da adı yok, eklenmeli |
| 13 | sızıntı enjeksiyon testi | **P** | Paket öncesi. Plan A |
| 14 | `kural_ozeti_denetim.py` | **P** | "Listeler okumadan önce betikle donar" (şema satırı). Plan A |
| 15 | altın küme isabeti | **T, iki şartla; şartlar tutmazsa P — kullanıcıya (Seviye 2/3)** | Tüm metin ölçüsü; pilotta hesap yok (6 pozitif < 30). Şart 1: yazar pilot ham çıktısını görmemiş olmalı (md. 138). Şart 2: pilot kayıtları ana veriye girerse (MA2 §D) 37'nin kayıtları ölçülen verinin içindedir ve ham çıktısı görülmüştür, kuralın düz okuması P'dir; T kalacaksa 37 isabeti ayrı katmanda raporlanır. "Görmemiş ajan" teyidi beyanla değil yalıtımla yapılmalı: yazar ajanın izin listesinde pilot ham çıktı yolları yok |

**§8 tablosunda satırı olmayan ama kuralın kapsadığı betikler** (ekleme önerisi):
| Betik | Öneri | Gerekçe |
|---|---|---|
| `kor_api.py` toplu mod (plan A) | **P** | Gönderilen gövdeyi kurar (`gonderilen_sha256`, `govde_modelsiz_sha256`), yani ölçüm girdisi |
| S çağrısı girdi derleyicisi (kilitli blok kayıtlarından "gereken alanlar", md. 139) | **P** (K değil) | Ölçüme girdi üretir ve girdisi pilotun ham blok çıktısıdır. K'ye konursa pilot ham çıktısı görüldükten sonra yazılır; kural bunu yasaklıyor |
| beklenen gönderilen-metin SHA tablosu üreticisi (md. 140) | **P** | "Koşudan önce donar" (kart Ek 2) |
| P-4 çıktı boyu provası (md. 140) | **P** | Tanımı gereği pilottan önce |
| merkez hesaplama betiği (§6a; şema §12-13) | **T** | Liste şemayla donar (md. 95); yalnız hesap ertelenir |

Bu tabloyla mekanik dört (K) dışındaki her pilot betiği P'ye düşüyor. Bu md. 138'in (e) seçeneğiyle tutarlı: (e) "ölçüme dokunanlar önce, mekanikler sonra" demişti.

### B.6 `PILOT_KRITIK_YOL.md` §2 — md. 138'e **uyuyor**
- Kural birebir.
- Eski B'den `turet_gorunum.py`, Kat 3 ve `anlam_no` A'ya; eski C'den `karsilastirma_denetim.py` A'ya alınmış.
- B mekanik dört; C örneklem tüm metin kısmı + merkez hesaplama; altın isabeti yazar şartıyla.
- "Pilot sonrası sürüm — keşif" maddesi var. Eski bölünme tarihî kayıt olarak duruyor.

Eksikler Ö-B6 ve Ö-B7'de.

### B.7 Bulgular

**Z-1 (zorunlu; körlük zinciri; Seviye 1 belge işi: §12'ye açık madde).**
md. 139 okuyucuya yeni bir girdi açıyor: sûre sonu talimatı ve "o tekrarın kendi kilitli blok kayıtlarından gereken alanlar". Bu girdi §5 izin listesine, yasak desen taramasına ve sızıntı enjeksiyon testine bağlanmadı; §12-14 de yalnız "gereken alanlar"ın listesini soruyor.
Risk somut:
- Blok kaydında betiğin yazdığı alanlar var: `pasaj` (sat. 105, "blok sonunda betik yazar"), `turet_gorunum.py` çıktıları (ayet özeti, `cift`, `sira`, K1, `uc_id[]`).
- Mekanik B betiklerinden "adres birleştirme" `adres` ve `tanima_dogru` üretiyor ve md. 138'e göre **kilitten sonra** koşuyor.

Adres birleştirme S'den önce koşar ve S girdisi kayıttan alan çekerse `s:a` okuyucuya gider. Bu md. 93a'nın ve §1 "okuyucunun gördüğü hiçbir alan `s:a` taşımaz" kuralının ihlali olur.
Düzeltme: §12-14'e (ya da yeni §12-16'ya) açık madde olarak eklenmeli; karar yazılmaz. Madde şunları sorar:
- S girdisi (talimat dosyası + aktarılan alanlar) §5 izin listesinden, yasak desen taramasından ve enjeksiyon testinden geçer mi?
- Betik yazımlı ve sonradan doldurulan alanlar (`adres`, `tanima_dogru`, `pasaj`, ayet özeti) S girdisinden çıkar mı?
- Kilit → S → mekanik B sırası nasıl olacak?

Eşleme dosyasına bir satır eklenir.

**Öneriler**
- **Ö-B1:** md. 136 ve şema sat. 309'daki doğrulama komutu `kor_api.py dogrulama --model claude-fable-5-2`. Çalışma ağacındaki `kor_api.py`'de doğrulama varsayılanı `max_tokens` 500; md. 136'nın "16000 iki modelde eşit" sınaması bu komutla yapılmaz. Komut `--dogrulama-maks 16000` (ve `--cikti`) ister. Şema karar metnini doğru aktarıyor; ama `kor_api.py` onarımı onaylanırsa §6'ya "(16000 sınaması `--dogrulama-maks 16000` ile; araç onarımı …)" notu eklenmeli. Komut iki model için ayrı ayrı koşmalı (A da 16000 ile).
- **Ö-B2:** Kart Ek 2'nin kayıt satırı "§5 (talimat)" diyor. `talimat.md` satırında "bağlam — kodlanmaz" işareti ve blok yapısı yok; S için "sûre sonu talimatı" da izin listesinde ayrı dosya olarak geçmiyor (Z-1 ile birlikte).
- **Ö-B3:** Sat. 59'daki "(her (okuyucu, blok) için, koşudan önce donar)" ifadesine "(kart Ek 2 bilinmesi gereken 5; md. 140 metninde yok)" etiketi konmalı.
- **Ö-B4:** "Seçilmedi" yazımı tutarsız: P-1, P-3 ve P-4'te var; P-2 ((b) "alan yok; yalnız `gonderilen_sha256`") ve P-5 ((b) "S için ayrıca okuyucu başına 1") için yok.
- **Ö-B5:** B.5 tablosu kabul edilirse "zaman" hücreleri diff ile doldurulur (Seviye 1). İki istisna var: 8c ve 15 kullanıcıya (Seviye 2/3) gider. Örneklem çekici satırı üçe bölünmeli. `kor_api.py` toplu mod, S girdi derleyicisi, SHA tablosu üreticisi, P-4 provası ve merkez hesaplama §8'e satır olarak girmeli.
- **Ö-B6:** `PILOT_KRITIK_YOL.md` §2 A listesine şunlar eklenmeli: taban–morph hizası, yalıtım denemesi, S girdi derleyicisi, beklenen SHA tablosu, P-4 provası.
- **Ö-B7:** `PILOT_KRITIK_YOL.md` §3 hâlâ "faz 1 ≈ 108 çağrı" ve "faz 2 çağrı sayısı tanımsız (2–12)" diyor. Koşu sırası bu bölümden okunacağı için tarihî metin olsa bile bir satırla md. 136 (≈ 122) ve md. 139'a (S = 6, kilitten sonra) yönlendirilmeli. Eşlemedeki "§3 eski plan metni" notu doğru ama sahada yanıltır.
- **Ö-B8:** §12-14'ün `uzak_hafiza` yarısı için md. 139'dan çıkan okuma ((okuyucu, tekrar) başına) varsayılan olarak yazılabilir; paket 2 zamanı açık kalır.
- **Ö-B9:** Commit'te bu iş (şema, plan, eşleme, bu rapor) `kor_api.py` değişikliğinden ve KA4–6 taslaklarından ayrı tutulmalı.

### B.8 GEÇER için
Yalnız Z-1: §12'ye açık madde ve eşleme satırı. Sonra kısa bir fark teyidi yeter: diff yalnız §12 ve eşlemede, §6 bloğu yine bayt eşit, NFC, `turkce_denetim` 0.
B.5 sınıflandırması bu teyidin şartı değildir. Ayrı bir Seviye 1 işidir (8c ve 15 hariç) ve yöneticiye öneridir.

## Ekip masası (denetçi alanı; kart önerisi — görev "yalnız rapor" olduğu için masaya yazılmadı)
"Yeni çağrı türü = yeni okuyucu girdisi" kontrolü: her yeni çağrı tanımında (S gibi) şu üç soru sorulsun:
1. Girdi hangi izin listesinden geçiyor?
2. Girdiye betik yazımlı alan giriyor mu?
3. Sonradan doldurulan alanlar (`adres` vb.) o çağrıdan önce mi koşuyor?

Bu denetimde Z-1 yalnız bu yolla görüldü; karar metni ve kart bu soruyu sormuyordu.

## Ek — 1.1.7a fark teyidi

Denetçi (bağımsız), Mercek Oturum 28, 2026-12-11. Denetlenen dosyalar değiştirilmedi, commit atılmadı. Sonuç: **GEÇER**.

**SHA (sha256, tam değerle):** şema 1.1.7a `1a38a4e2b7f88812…`, `PILOT_KRITIK_YOL.md` `d8c8375c89f37e74…`, `SEMA_117_DEGISIKLIK.md` `eb37316e6408ade6…`. Üçü de iddia ile eşit. `kor_api.py` çalışma ağacı `763eb518…`, şemadaki atıfla eşit.

**Ara sürümün geri kurulması (1.1.7, 6c33baf9).** Bu sürüm çalışma ağacında yok. Eşlemedeki "1.1.7a" tablosunun on değişikliğini 1.1.7a'dan geri aldım (`replace` / satır silme; betik scratchpad'de, depoya yazılmadı):
- 13 satır silindi: §2 sat. 59, §9 sat. 543–546, §12-14 sat. 639–640, §12-16 sat. 643–648.
- §6 sat. 310–312'deki not geri alındı ve tek satırda "(4 çağrı, Kur'an metni yok); başarısız olursa" kaldı.
- Dört ek parça silindi: sat. 60, 215, 275 ve 574.
- §12 başlığı "1.1.6 ve 1.1.7'de güncellendi" yapıldı.

Sonuç **bayt eşit `6c33baf99e17697597aeb9b9ea2f2dd2e29b4eccbe7fabf7664a7d841823d7b6`**. Demek ki 1.1.7 → 1.1.7a farkı eşlemede yazılanlardan **ibarettir**; başka değişiklik yok. (Başlık için öbür aday "1.1.6, 1.1.7'de" `02a3d7d7…` verdi; eşleşmedi.)
`PILOT_KRITIK_YOL.md`'de yalnız §3 sat. 43'teki "Güncel yönlendirme" satırı silinince `1b9f7aa2…` bayt eşit çıkıyor; tek değişiklik bu. Böylece HEAD (1.1.6) → 1.1.7 farkı (B.1'de denetlendi) ile 1.1.7 → 1.1.7a farkı birbirinden ayrılmış oluyor.

**Z-1 — karşılandı.**
- §12-16 (sat. 643–648) üç soruyu da taşıyor: (i) izin listesi, yasak desen ve enjeksiyon, Ö-B2 bağıyla; (ii) `adres`, `tanima_dogru`, `pasaj` ve `turet_gorunum.py` çıktıları; (iii) kilit → S → mekanik B sırası ve `s:a` riski (md. 93a, §1).
- Madde "açık; karar yazılmadı" ve "Varsayılan yazılmadı" diye etiketli.
- Atıflar §2 sat. 59, §5 K-1 sat. 215 ve Y-3 sat. 275'te. Eşleme satırı da var.

**Karar gibi yazılmış ekleme var mı — yok.**
- Ö-B8 (sat. 639–640) "Varsayılan okuma (karar değil …)" diye etiketli ve paket 2 zamanını açık bırakıyor.
- Ö-B1 notu "belge notu, karar değil" diye etiketli. "İki model ayrı koşar" ifadesi md. 136'nın "16000 iki modelde eşit" sınamasının gereği; yeni kural koymuyor.
- Ö-B3 etiketi B.7'deki öneriyle birebir.
- §11-9 ekinde "uygulanmadı, kullanıcı / temsilci kararına bağlı" yazıyor.
- PILOT §3 yönlendirmesindeki sayılar md. 136 ve kart Ek 1 ile tutarlı: 108 + 6 + 8 ≈ 122, 8 = 2 × 4.

**Öteki denetimler.**
- §6 gölge bloğu bayt eşit: 45 satır, 7738 bayt, `dfb1f5e4b549dd29…`, bir kez geçiyor.
- NFC: üç dosya da evet.
- `cd tablolar && python ../betikler/turkce_denetim.py`: karşılıksız kök **0**, rc 0.
- `anahtar_denetim.py` (`PYTHONHASHSEED=0`): tabanla tek fark yine 2. satır (83827 / 83696, BOZUK 258 = 258). Bu fark önceden biliniyor ve bu işle ilgisi yok.

**Hafif notlar (GEÇER'i etkilemez).**
- **E-1:** Eşlemedeki Ö-B1 satırı "§6 sat. 309–311" diyor; not 1.1.7a'da sat. 310–312'de duruyor (sat. 309 maddenin başı). Bir satır kayık; bir sonraki eşleme düzeltmesinde düzeltilebilir.
- **E-2:** Ö-B1 notu `kor_api.py` `763eb518…`'e atıf yapıyor. Bu sürüm henüz commit edilmedi; denetimi `rapor_kor_api_dogrulama_maks.md` GEÇER, temsilci kaydı yok. Şema bu sürümle birlikte commit edilirse ya da araç onarımı önce kayda geçerse atıf sahipsiz kalmaz. Ö-B9'daki commit ayrımında, araç commit'i şema commit'inden **önce** gelmeli.
- **E-3:** Sat. 3'teki durum satırı hâlâ "TASLAK 1.1.7" diyor ve 1.1.7a'yı anmıyor. "Sürüm 1.1.7 kalır" kararıyla tutarlı; 1.1.7a §9'da kayıtlı. Ö-A2 (§11-9'daki 1.1.6 "fark teyidi bekliyor") uygulanmadı; bu da zorunlu değildi.
