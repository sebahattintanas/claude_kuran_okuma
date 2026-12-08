# Denetim — Aile 3 Aşama 1 ön-kayıt sürüm 3 (a0109cc6) — rapor 3

Denetçi, Mercek Oturum 22, 2026-12-08. Girdi: `notlar/ONKAYIT_aile3_asama1.md` sürüm 3 (SHA256 96cc6753…), `betikler/aile3_t3.py` sürüm 3 (0b7c2be8…; ön-kayıt §3.1 ve
§16.1 ile aynı), önceki rapor `rapor_aile3_asama1_2.md` (Z-1…Z-5, Ö-1…Ö-7), matematikçi kartı 3, KARARLAR md. 106, 107. Denetim sürerken matematikçi kartı 4 (b9d56c8b) geldi;
yalnız Kart 10'a etkisi için okundu (aşağıda Z-3).

## Hüküm: **KALIR** (zorunlu Z-1…Z-5)

- **Kart 11: gidebilir.** Z-1, Z-2, Ö-5, Ö-6, Ö-7 doğru işlendi; alıntılar kaynaklarla aynı; Arapça ve mealler doğru. (Sıra yöneticinin: §17'ye göre Kart 10'dan sonra.)
- **Kart 10: şimdi gidemez.** (b) seçeneğinin tanımı ve kodu doğru (bağımsız sınama aşağıda), ama kartta bir yanlış maliyet cümlesi (Z-1), etiketsiz iki ölçülmemiş iddia (Z-2)
  ve eskimiş iki görüş satırı (Z-3) var. Üçü de metin düzeltmesidir; yönetici diff'le bu raporla karşılaştırıp doğrularsa Kart 10 yeni bir tam denetim beklemeden gidebilir.
- Z-4 (betik) kartları bekletmez; kapı koşusundan önce zorunludur. Z-5 (anahtar tabanı) yöneticinin Seviye 1 işi olarak açık duruyor.

## 1. Otomatik denetimler
| Denetim | Sonuç |
|---|---|
| `cd tablolar && python ../betikler/turkce_denetim.py` | 0 karşılıksız kök; okunan ayette tabloda olmayan kök 0 |
| `anahtar_denetim.py` (`betikler/`, `PYTHONHASHSEED=0`) ↔ taban | **diff = 1 satır:** `taranan anahtar/sabit: 83654` (taban 83629), BOZUK 258 = 258. §16.2'deki "83654" iddiası doğru. Taban yenilenmedi → Z-5 |
| `boyut_denetim.py` | rc 0 |

## 2. Rapor 2 maddeleri (madde 1)
| No | Durum | Kanıt |
|---|---|---|
| Z-1 | **uygulandı** | Kart 11 satır 894–895, önerilen metin aynen |
| Z-2 | **uygulandı** | Kart 11 satır 893 aynen; §6.4 satır 411–412 aynı koşul |
| Z-3 | **uygulandı, eksik bir yanla** | `_ozet` / `karar_null` / `karar_kesisim` / `p_kesisim` None; True olamıyor (madde 2). Kayan nokta açığı → Z-4 |
| Z-4 | **uygulandı** | Kart 10 satır 859; §6.3 satır 334–335 |
| Z-5 | **yapılmadı** (yöneticinin işi; kriptolog doğru beyan etti) | 83654 ≠ 83629 |
| Ö-1 | uygulandı | §16.2 satır 808 |
| Ö-2 | uygulandı | §8.2 satır 515, Kart 9 satır 962; 1 − 0,9887⁸ = 0,0869, ⁹ = 0,0969 (yeniden hesaplandı) |
| Ö-3 | uygulandı | betik `parca_no`; tekillik / ≥ 1 denetimi; §6.2, §6.3; öz-sınamada [1,2,3] ⇔ varsayılan, [7,2,3] farklı |
| Ö-4 | uygulandı | §6.3 satır 346 |
| Ö-5 | uygulandı | Kart 11 satır 895–896, §6.4 |
| Ö-6 | uygulandı | Kart 10 / 11 meali dört token'a kısaltıldı; `okuma_metni.json` mealinin başıyla aynı |
| Ö-7 | uygulandı | Kart 10 satır 870 ("ayet içi … öngörü, ölçülmedi"), Kart 11 satır 900 |
Rapor 2 §4 ve §9 zayıf noktaları da işlenmiş (§8.2 satır 502–503; Kart 11 Z-2 cümlesi, §10).

## 3. Z-3 betik onarımı (madde 2) — kendi örneklerimle
Bütün koşular `/tmp` altındaki sarmalayıcıyla, `sys.addaudithook` ile `veri/` altına her `open` engellenerek yapıldı; engel hiç tetiklenmedi.
- **Örnek 1 (benim):** üç parça, her biri aynı 3 harflik token'ın tekrarı (60 / 70 / 80 kez) → sözcük null'u koşulamadı **ve** Markov null'u da koşulamadı (neredeyse belirlenimci
  zincir); `karar_kesisim` üç biçimde None, `p_kesisim` None. True yok.
- **Örnek 2:** yalnız Markov koşulamadı, sözcük null'u geçerli (`r = 0`) → üç biçimde ve iki sırada None. Doğru.
- **Örnek 3:** B = 0 → koşulamadı (ddof 1 NaN); B = 1 → koşuldu, karar False. Doğru.
- **Açık (→ Z-4):** kural `sd > 0` ile denetleniyor; matematiksel olarak sabit bir sütunun ss'si kayan noktada çoğu zaman tam 0 değil (sabit 0,1 değerli 20 satırda 1,4·10⁻¹⁷).
  Öz-sınamanın kendi gösteriminde 24 sütunun yalnız **6**'sında ss tam 0, 18'inde ~10⁻¹⁸; sınama bu 6 sütun sayesinde geçiyor. Bütün satırları birebir aynı (tamamen dejenere)
  rastgele 6000 `Am` matrisinin **2270**'inde hiçbir sütunun ss'si tam 0 değil → `_ozet` koşulamadı demiyor, **p = 1, karar False** veriyor (örnek: `normal(0, 0,01, 24)` tohum 0,
  1000 satır). Yön tutucu (yanlış "desteklendi" yok), ama §7.3 "hüküm yazılmaz" kuralı ve §8.2 "koşulamayan > 5 → koşul düşer" sayımı bu durumda çalışmıyor.

## 4. Komşu sınıf korumalı karıştırma (madde 3)
**Tanım (§6.3 (b)):** sınıf, H0_S(b), algoritma, kesinlik ve tohum maddeleri birbiriyle ve kodla tutarlı. Kesinlik gerekçesi doğru: Wilson yürüyüşü her düğümde çıkış kenarı
*örnekleri* arasından düzgün seçer → etiketli son çıkış ağaçları arasında düzgün; etiketli Euler yolları ↔ (ağaç, kenar sıraları) birebir (BEST); bir sınıf dizisine Π(çift
çokluğu)! etiketli yol düşer (sabit) → sınıf dizisi düzgün; sınıf içi permütasyon sayısı Π n_c! sabit → token dizilişi H0_S(b) kümesinde düzgün. "Komşu çift sayımları ve ilk sınıf
son sınıfı belirler" doğru. Kod Wilson'ı standart biçimde uyguluyor (yeniden ziyarette `sec[u]` üzerine yazılır = döngü silme; ikinci geçişte ağaca ekleme); son düğümün bütün
kenarları düzgün sıralanıyor, öteki düğümlerde ağaç kenarı en sonda.
**Bağımsız sınama (benim, sentetik girdi; kaba kuvvetle bütün geçerli dizilişler sayıldı):**
| Dizi | Özellik | Geçerli | Görülen | Geçersiz | ki-kare p |
|---|---|---|---|---|---|
| 7 token | öz-döngü (aynı sınıf yan yana) | 1440 | 1440 | 0 | 0,650 |
| 7 token | devre (ilk sınıf = son sınıf) | 24 | 24 | 0 | 0,436 |
| 7 token | boş token (sınıf −1) + و / ف önekli ال | 48 | 48 | 0 | 0,933 |
| 5 token | tek sınıf | 120 | 120 | 0 | 0,999 |
| 8 token | `--kenar-sabit` + komşu sınıf | 36 | 36 | 0 | 0,322 |
| 7 token | 4 sınıf karışık | 24 | 24 | 0 | 0,473 |
2000 rastgele girdi (1–299 token, 1–11 son harf, %3 boş token, ال ve önek+ال; yarısı kenar sabit): komşu sınıf çift sayımları, ilk sınıf, permütasyon olma ve kenar tokenları →
**0 uyumsuzluk**. Aynı tohum → aynı vekil. Sınıf kenar durumları tanımla uyumlu (ل + ال = [1,0,1,…] ال sayılır; [2,0] ال değil; ikinci önek [8,8,0,1] ال değil).
Öz-sınamanın p = 0,0156'sı yeniden üretildi (tek çekiliş; benim altı sınamamda 0,32–0,999, kriptoloğun ek sınamasında 0,40–0,76) — düzgünlük sorunu yok.
**Tohum:** (b), (a) ile aynı akışı (`[…, 32, kol, s]`; sentetik 95) kullanıyor; yalnız biri seçileceği için çakışma yok; çekiliş sırası (Wilson → kenar sıraları → sınıf içi)
belgeyle aynı. Kur'an kipi kapalı.
**Maliyet iddiası yanlış (→ Z-1):** §6.3 satır 391 "aynı mertebede", §8.2 satır 522 "Komşu sınıf kipi süreyi değiştirmez", Kart 10 satır 867 "aynı süre". Benim duman ölçümüm
(D2, ρ = 0, R = 2, B = 99, `--kenar-sabit`, metin üretimi dahil, 2 çekirdekli makine, standart çıktı atıldı): sözcük null'u serbest **2,7 sn / tekrar**, komşu sınıf **10,2 sn**;
Markov 7,5 sn; iki null komşu sınıf **15,9 sn** (serbestte ≈ 10,3). 8 × 500 tekrar → (a) ≈ 11 saat, (b) **≈ 18 saat** (≈ 1,5 kat). Kriptoloğun "6000 tokende 4,5 ms / vekil" ölçümü
yalnız fonksiyonu ölçüyor; sentetik metin ≈ 10 kat token taşıyor.

## 5. md. 107 ve 8. koşul (madde 4)
- md. 107 kullanıcı sözü "(b) md. 28g aynen" günlükte ve §2'de; seçilmeyenler adıyla. "Kapıya 8. koşul" §8.2 tablosunda "her zaman (md. 107)".
- **Harf eşlemesi doğrulandı:** `mt_sentetik.py` (SHA 0d54603d… = §3.1) satır 48 `AL, LL, WW, YY, MM, NN, HH, TT, BB, FF, KK = range(11)` → 0 ا · 1 ل · 2 و · 3 ي · 4 م · 5 ن · 6 ه ·
  7 ت · 8 ب · 9 ف · 10 ك. `aile3_donusum.json` (2853580d… = §3.1) `rasm2_alfabe` 28 harften bu 11'i çıkarınca sıra **ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ق** (17) — belgeyle aynı.
  `iskelet.sabit` ve `konuma_bagli` (ن، ي، ق; `sozcuk_sonu_tanimi` = token'ın son harfi) belgedeki kuralla aynı; 18 sınıf + boşluk = 19 sembol doğru.
- "Konum token içi olduğundan izdüşüm ile karıştırmanın sırası sonucu değiştirmez" doğru (token sınırları ve token içi sıra korunuyor).
- Tohum: 8. koşul metni `[…, 94, 8, 1, i+1]`, dil örneği `[…, 94, 5, 1000]` → k = 5 (D3c) metinleriyle aynı değil, bağımsız D3c metni. Çakışma yok.
- Not: eşlemenin 11–27 kısmı rasm-2 sırasıyla yapılıyor; hangi soyut kök harfinin iskelette çöken sınıfa (B, G, …) düşeceği bu sıraya bağlı. Sonuç görülmeden donmuş; çatal değil.
- §2 "Kart 8'de koşulursa K3 ham" eklemesi md. 28g lafzıyla ("bir kolda geçen") tutarlı, ama md. 107 parantezi yalnız K1 / K2 sayıyor ve Kart 8 bunu kullanıcıya söylemiyor → Ö-2.

## 6. Kart 10 ve Kart 11 (madde 5)
**Arapça ham bayt (`metin_taban.metin(s, a, "ana")`, ayrı süreçte):** 33:35 parçası (54 karakter) `metin(33,35)`'in alt dizgisi; 91:1, 91:2, 91:3 **tam eşit**; iki kartta aynı.
**Mealler** `okuma_metni.json` ile: 91:1 / 91:2 / 91:3 aynen; 33:35 kısaltması mealin başıyla aynen.
**Alıntılar:** Kart 10 / 11'deki matematikçi satırları kart 3 satır 89 ve 99 ile, denetçi satırları rapor 2 §5 ile boşluk normalleştirilerek **aynı**.
| Kart | Seviye | Seçenekler | Eğilim | Sade | Bulgu |
|---|---|---|---|---|---|
| 10 | 3, doğru | (a)/(b)/(c) adlı; kart dışı yollar adıyla | (b), gerekçeli; sürüm 2'deki eğilimden dönüş yazılı | var, üç seçeneği anlatıyor | Z-1 maliyet; Z-2 etiketsiz iki iddia; Z-3 eski görüş satırları |
| 11 | 3, doğru | (a)/(b)/(c) | "iki p + aynı ya da katı periyot" | var | Yok. Güç cümleleri "kaçırabilir" diye koşullu; "güçte küçük kayıp" etiketli |

## 7. Yeniden üretim ve körlük (madde 6)
| Komut (geçici adla, `cmp`, sonra silindi) | Hedef | Sonuç |
|---|---|---|
| `--null markov --dmin 1 --dil D2 --sema S1_VIG_blok --oran 0.1 --R 20 --B 19` | `t3_v1_tekrar_D2_S1_10.json` a07e33cf… | **bayt eşit** |
| aynı, `--dmin`'siz | aynı | **bayt eşit** |
| `--null markov --dmin 21 --sema S2_ELS_atlama --oran 0.05 --atlama 20 --R 2 --B 9` | `t3_v1_duman_atlama20.json` 403ea22a… | **bayt eşit**; stderr uyarısı |
| `--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9` | `t3_v2_duman_iki_D2_rho0.json` 0bb5ff91… | **bayt eşit** |
Audit hook altında açılan depo dosyaları yalnız `aile3_t3.py`, `aile3_t14_guc.py` (+ .pyc) ve geçici çıktılar; `veri/` hiç açılmadı. `--kuran` → DURDU (rc 1). `--oz-sinama`: bütün
alanlar doğru, `False` alan yok.
**Bu denetimde Kur'an üzerinde yapılanlar:** `metin()` ile 33:35, 91:1–3 (bayt eşitliği); `okuma_metni.json`'dan aynı ayetlerin meali. Mealleri ararken bir yazdırma hatası
`okuma_metni.json`'daki 23, 26, 27. sûre özet alanlarını ve 37:1 / 56:1 okuma notlarını ekrana getirdi (var olan okuma notları; T3 ile ilgisiz). Proje denetim betikleri. Hiçbir sıklık,
otokorelasyon, periyot, entropi ya da p hesaplanmadı. Sentetik: öz-sınama, dört yeniden üretim, Z-3 örnekleri, karıştırma sınamaları, süre ölçümü (D2, R = 2; çıktı ayrıntısı atıldı).

## 8. Bulgular

**Zorunlu**
- **Z-1** Maliyet. `notlar/ONKAYIT_aile3_asama1.md` satır 867 (Kart 10 (b)) "Kapı (a) ile aynı 8 koşul, aynı süre." → "Kapı (a) ile aynı 8 koşul; süre ≈ 1,5 kat (denetçi
  duman ölçümü, D2, B = 99: iki karşılaştırma ≈ 16 sn / tekrar, (a)'da ≈ 10 sn; 8 × 500 tekrar ≈ 18 saat)." Satır 522 "Komşu sınıf kipi süreyi değiştirmez (§6.3)" ve satır 391
  "aynı mertebede" aynı ölçümle düzeltilsin.
- **Z-2** Etiketsiz ölçülmemiş iddialar, Kart 10: satır 865–866 "şifre izini yine bozar" → "şifre izini yine bozması beklenir (öngörü, ölçülmedi; §8.3 ölçer)"; satır 874
  "serbest karıştırmanın kapıda düşeceği şimdiden aritmetikle görülüyor" → "… şimdiden öngörülüyor (öngörü, ölçülmedi; matematikçi kart 3 S1.4)".
- **Z-3** Kart 10 satır 876–881: matematikçi satırı (kart 3) ve denetçi satırı (rapor 2) sürüm 2 kartının seçenekleri için yazılmış; ikisi de eski. Matematikçi satırı kart 4 S3'teki
  yeni satırla değiştirilsin (bu satır (b) ile de kapının (iii) ölçütünde büyük olasılıkla düşeceği öngörüsünü kullanıcıya taşıyor; kartın (b) maddesindeki "kapı karar verir"
  cümlesi bununla çelişmez ama kullanıcı bu öngörüyü kartta görmeli). Denetçi satırı aşağıdaki satırla değiştirilsin.
- **Z-4** `betikler/aile3_t3.py` satır 290 (`_ozet`): `sd > 0` kayan noktada sabit sütunu yakalamıyor (§3). Düzeltme (sürüm 4, kapı koşusundan önce): dejenerelik tam eşitlikle
  denetlensin, ör. `np.any(np.ptp(Am, 0) == 0)` ya da `np.any(np.all(Am == Am[0], 0))` (ss'ye ek olarak); `oz_sinama_3`'e hiçbir sütunu tam 0 ss vermeyen tam dejenere bir
  örnek eklensin (ör. `np.tile(default_rng(0).normal(0, 0.01, 24), (1000, 1))`, B = 999 → koşulamadı beklenir). NaN yokken ve dejenerelik yokken çıktılar değişmez (bayt eşitlik korunur).
- **Z-5** (rapor 2'den devreden) Anahtar denetimi tabanı: 83629 → şimdi 83654, BOZUK 258 aynı. Taban yenilensin (Seviye 1) ya da fark gerekçesiyle kayda geçsin.

**Önerilen**
- **Ö-1** `oz_sinama_3` ki-kare eşiği tek çekilişte 0,001; düzgünlük sınaması için birden çok tohum (kriptoloğun `/tmp` ek sınaması gibi) öz-sınamaya alınabilir.
- **Ö-2** Kart 8 (AÇIK-5): K3 koşulursa md. 28g gereği "kırılgan" etiketini tetikleyebileceği ve 8. koşulun yalnız iskelet kolunu sınadığı kartta yazılsın (§2'deki ekleme
  kullanıcıya henüz gösterilmedi).
- **Ö-3** Kapı tohum şemasında karıştırma kipi tohum bileşeni değil; kip parmak izine (`KARISTIRMA`) giriyor, yeterli. Kapı çıktısına `karistirma` alanı zorunlu yazılsın (betik
  yalnız varsayılan dışı kipte yazıyor).

## 9. Kartlar için denetçi satırları (yönetici ekler)
- **Kart 10:** "Denetçi: tercih yok; (b)'nin algoritması bağımsız sınamada doğru çıktı (komşu sınıf çiftleri korunuyor, küçük dizilerde bütün geçerli dizilişler eşit sıklıkta),
  ama (b) kapı süresini yaklaşık 1,5 kat uzatır (≈ 18 saat) ve D3b / D3c'deki uyumu tam taşımadığı için kapı onunla da düşebilir."
- **Kart 11:** "Denetçi: tercih yok; düzeltmeler doğru: yanlış alarm sınırı yalnız iki karşılaştırmadan biri doğruysa geçerlidir (ikisi birlikte yanılırsa koruma kapıdır) ve
  (c) de 14 / 21 gibi katları kaçırabilir."

## 10. Ekip masası için zayıf nokta (kart önerisi; yazmadım)
Kapı ölçüt (iii) eşiği (0,179 SS) çok duyarlı (matematikçi kart 4 S4-4): yanlış alarmı ≈ 0,001 kaydıran yanlılığı da yakalıyor. (b) seçilirse kapının (iii)'de düşmesi beklenirken
"düşerse kullanıcıya dönülür" yolu bir sonraki adımda ölçütü gevşetme baskısı yaratır; bu sonuç görüldükten sonra yapılırsa sapmadır (§14). Ölçütün kendisi kapıdan **önce**
(Kart 9 / V paketi) yeniden tartışılmalı; aksi halde kapının (b) için düşmesi tasarımın değil eşiğin sonucu olabilir.
