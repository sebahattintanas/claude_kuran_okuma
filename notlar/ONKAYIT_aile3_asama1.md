# Ön-kayıt — Aile 3 Aşama 1: T3 (Kasiski / periyot) testi, rasm-2 harf akışı, iki null (öz-vekil Markov-2 ∩ sûre içi sözcük karıştırma vekili)

## Değişiklik günlüğü — sürüm 3.2 (ef2e4c12) → sürüm 3.3 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: KARARLAR **md. 110** (0a60c41e; Kart 4, kullanıcı: "(b) Hiç hesaplanmasın" — md. 78 kısmi sapma; Kart 7, kullanıcı: "(a) Tek model") · matematikçi
`notlar/ekip_masasi/aile3_asama1/matematikci_5.md` (1820fd1e; S1–S4) · denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_4.md` (7e7228d6; KALIR dar: Z-1, Z-2, Z-3;
Ö-1…Ö-5; Kart 6 satırı). Bu sürümde Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı. `metin_taban.metin()` yalnız Kart 6 örneklerinin bayt denetimi için çağrıldı
(§11.3 madde 26). **Kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yapılmadı.** KARARLAR'a yazılmadı. **Betik değişmedi** (sürüm 3.2, SHA256 `63a2b1d4…bcb22`); kol kodu sürüm 4'te.

**Bölüm 1 — md. 110'un işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 110a (AÇIK-3, Kart 4) | "(b) Hiç hesaplanmasın" | T4h / T4s Aşama 1'de hiç hesaplanmaz, Aşama 3'e kör kalır; md. 78'in "betimleme" ifadesinden kısmi sapma (KARARLAR'daki sapma kaydı). Betikte T4 yok (değişmedi). | "betimleme (md. 78 aynen)" seçilmedi (md. 110a); "yalnız SHA" seçilmedi (md. 110a) | §1, §15, §17, Kart 8 |
| md. 110b (AÇIK-6, Kart 7) | "(a) Tek model" | Markov-2, bütün ana akışın sûre içi üçlülerinden tek model (betiğin tek yolu). Kollarda aynı kural kolun kendi akışına. Kapının heterojen koşulları (6, 7) seçimi sınar; kapı sonrası model değişikliği sapmadır. | "sûre başına model" seçilmedi (md. 110b); "Markov-3" seçilmedi (md. 110b) | §5.2, §6.1, §9.2, §14, §15, §17, Kart 8, Kart 9 |
| Kart 4 / 7 | — | "karara bağlandı"; metinleri sürüm 3.2 §17'de (git ef2e4c12), bu belgeden çıkarıldı; kayıt satırları (matematikçi kart 5 S4 satırları aynen; Kart 7 için denetçi rapor 4 Ö-2 / Ö-3 gerekçe düzeltmeleri) §17'de. | — | §15, §17 |

**Bölüm 2 — matematikçi kart 5:**
| No | Ne yapıldı | Yer |
|---|---|---|
| S1.2 (K6 sözcük tarafının gücü ≈ 0) / S1.5 (K6′, K6-BC) | **Kart 6 yeniden yazıldı:** (a) üç kol K5 + K6′ (ayet son sözcükleri çıkarılmış; çıkarılan yer parça sınırı değil; yeni null yok, kol kapısı yok) + K7, "K7 listesi yoksa K5 + K6′" kuralı (a)'nın içinde · (b) üç kol, K6 sürüm 3.2 tanımıyla, güç ≈ 0 uyarısıyla · (c) kol yok. K6-BC "kartta seçenek olmayan yol". Matematikçinin bulgusu kartta sade dille. Kriptolog eğilimi "üç kol (K6 sürüm 3.2)"dan (a)'ya döndü (gerekçe kartta). | Kart 6, §9.2 |
| S1.4 (K6 Markov tarafı) | (b) için tanım (sembol düzeyi, gövde başı, köprü, model, çekiliş sırası) | §9.2 |
| S1.5 (D3v kısa ayet rejimi) / S1.2 (kapı gücü göstermez) | (b) seçilirse D3v parça başına iki rejimli (medyan 60 / 25); kapının gücü göstermediği cümlesi | §8.2 |
| S1.5 kapsam dışı not | §9.1 madde 10: ayet başı tekrarları ("okurken fark edildi"; Seviye 1 belge eki) | §9.1 |
| S1.2 yorum karışıklığı | (b)'nin tablo ifadesi "ayet içi yapı ve ayet sonları korunan vekillere karşı" | §9.2 |
| S2 eksik 1 / 2 | Markov modeli kolun kendi akışının parça içi üçlülerinden (tek model, md. 110b); n_k < 3 harflik parçada vekil = gözlenen | §9.2 ortak kural 3, 4 |
| S3(a) | "ayırt edildi" parçalı satırlara uyarı cümlesi (Seviye 1 belge eki) | §9.2 ek cümle 2 |
| S3(b) | şart eklenmedi; satır 1'e "periyotlar yan yana, aynı olmaları şart değil" cümlesi; şart Kart 6'da seçenek olmayan yol (Seviye 2; matematikçinin deyişiyle zayıf) | §9.2, Kart 6 |
| S4 | Kart 6 matematikçi satırı aynen; Kart 4 / 7 satırları kayıt satırı | §17 |

**Bölüm 3 — denetçi rapor 4:**
| No | Ne yapıldı | Yer |
|---|---|---|
| Z-1 | Kesim tohumu `[20261208, 31 | 32, kol, s, k]`, k = sûre içi kesim no (≥ 1); kesimsiz kollarda dört bileşen; `parca_no` tekilliği (s, k) çifti üzerinden — sürüm 4 kuralı (betik değişmedi) | §6.2, §9.2 ortak kural 6, Kart 9 V-5 |
| Z-2 | (b) seçilirse K6 Markov tarafı tek anlamlı (gövde başı, son 2 harfe koşullu köprü, çekiliş sırası); (a)'da bu taraf yok | §9.2 |
| Z-3 | **Yapılmadı** (görev gereği; yöneticinin işi) | — |
| Ö-1 | "(K7 listesi gecikirse)" (b)'den çıktı; geri çekilme kuralı (a) ve (b)'nin içinde; §9.2 "K7 düşerse" → "K7 listesi yoksa"; 4 ve 2 durumlu tablolar cümle kuralıyla yazıldı | Kart 6, §9.2 |
| Ö-2, Ö-3 | Kart 7 karara bağlandı; iki gerekçe düzeltmesi kayıt satırında | §17 |
| Ö-4 | §11.3 madde 22'ye düzeltme: 91:1–3 belgede yok; denetlenmedi | §11.3 |
| Ö-5 | "düzgün örneklenemez" → "bilinen basit kesin yöntemle örneklenemez" | §9.2 |
| Kart 6 denetçi satırı | aynen, "sürüm 3.2 tanımı için" bağlamıyla | Kart 6 |

---


## Değişiklik günlüğü — sürüm 3.1 (32cd4397) → sürüm 3.2 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: KARARLAR **md. 108** (b2fd5e50; Kart 11, kullanıcı: "(c) Aynı ya da katı periyot") · **md. 109** (caf2f37a; Kart 10, kullanıcı: "(b) Komşu tür korunarak") · md. 106, 107.
Bu sürümde Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı. `metin_taban.metin()` yalnız kart örneklerinin bayt denetimi için çağrıldı (§11.3 madde 22). **Kapı, güç ya da
komşu sınıflı T3 ölçüm koşusu yapılmadı.** KARARLAR'a yazılmadı.

**Bölüm 1 — md. 108 ve md. 109'un işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 108 (AÇIK-11, Kart 11) | "(c) Aynı ya da katı periyot" | Karar kuralı tek anlamlı: iki null'da p ≤ α_T3 **ve** P*_M ile P*_S aynı ya da biri ötekinin katı. Kapı ölçütü (iii) yalnız bu biçimle (aynı ya da katı periyotlarda ortak yanlılık). §10 "geçmezse" cümlesine "iki karşılaştırmada ayırt edildi ama periyotlar ilişkisiz" durumu eklendi; §10.1'de bu durum "ayrılmıyor". Betik `KARAR_KESISIM = "kat_P"`. | "yalnız iki p" seçilmedi (md. 108); "iki p + aynı periyot" seçilmedi (md. 108) | §1, §6.4, §7.1, §8.1–8.3, §10, §10.1, betik |
| md. 109 (AÇIK-10, Kart 10) | "(b) Komşu tür korunarak" | İkinci null = sûre içi, komşu sınıf korumalı karıştırma; §6.3'te bağlayıcı tanım bu alt bölüm, serbest kip maddeleri "seçilmedi" etiketli. Birim rasm-2 token (itiraz edilmedi). **Kapı 8 koşul**: sürüm 3.1'in 9. koşulu (D3v) ve ayetlendirme kuralı ana kapıdan çıktı; D3v yalnız K6 seçilirse K6'nın kol kapısı (düşerse yalnız K6 düşer). Kapı süresi ≈ 18 saat. Betik `KARAR_KARISTIRMA = "komsu_sinif"`. | "sûre içi serbest" seçilmedi (md. 109); "sûre içi, ayet son sözcüğü yerinde" seçilmedi (md. 109) | §1, §3.2, §6.3, §8.2, §8.3, §9.1, §10, betik |

**Bölüm 2 — sonuçları (kriptolog; sonuç görülmeden):**
| Konu | Ne yapıldı | Yer |
|---|---|---|
| K6 | md. 109 sonrası K6 kolun iki null'unun ikisinin de yerine geçer: Markov tarafı ayet ayet (boy + son 2 harf sabit); sözcük tarafı **ayet içi komşu sınıf + ayet son tokenı yerinde** (sürüm 2'deki "öteki tokenlar sûre içinde serbest" düştü: komşu uyumunu K6'da yeniden kaybettirirdi). K6 kol kapısı D3v. Matematikçi ve denetçi görmedi. | §8.2, §9.2, Kart 6 |
| K5 / K7 parça kuralı | iki null kesim içi (çıkarılan ayetler arasındaki bitişik kesimler); sûre eşiği aynı; ayrı kapı yok. Kriptolog önerisi, görülmedi. | §9.2, Kart 6 |
| Kollar ve P* | "kol geçti" = kolda `kat_P` kesişimi; kol P*'ları ana P*'la birlikte raporlanır, karar şartı değil. | §9.2 |
| Kart 7 ara yol | "yalnız kapı heterojen koşulda düşerse önerilir" ifadesi §14 ile çelişiyordu (kapı sonrası tasarım değişikliği sapmadır) → düzeltildi. | Kart 7 |
| (iii) yapısal not | `kat_P`'de P = 2, 12 periyotla; P = 3, 8 periyotla ilişkili (aritmetik). | §8.2, Kart 7 |
| Tur 2 | Kart 10 ve 11 "karara bağlandı"; metinleri §17'den çıkarıldı (sürüm 3.1'de, git 32cd4397); kayıt satırları §17'de. | §15, §17 |
| Tur 3 / 4 | Kart 4, 6, 7 md. 106–109 ışığında güncellendi ("md. 106–109 ne değiştirdi", maliyet, görüş satırları + "md. 109 sonrası görüş yok"); Kart 8 ve 9 kısaca. Kart 6'nın (b) seçeneği aynı kaldı; K6'sız yol kart dışı. | §17 |
| Betik 3.2 | `KARAR_KESISIM`, `KARAR_KARISTIRMA` sabitleri; `KESISIM` / `KARISTIRMA` bunlara bağlı; `oz_sinama_3_2`; `--kuran` iletisi ve seçenek hata iletileri güncellendi. **Komut satırı varsayılanları değişmedi** (bayt eşit yeniden üretim); sürüm 3.1 dumanları ve komşu sınıf + `kat_P` dumanı bayt eşit (§16.2). | betik, §13, §16 |

Betik sürüm 3.2 SHA256 `63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22`.

---


## Değişiklik günlüğü — sürüm 3 (a0109cc6) → sürüm 3.1 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_3.md` (4dd50dde, KALIR; zorunlu Z-1…Z-5, önerilen Ö-1…Ö-3, §9 kart satırları, §10 ekip masası zayıf noktası) ·
matematikçi `notlar/ekip_masasi/aile3_asama1/matematikci_4.md` (b9d56c8b; S1.2, S2.4, S3, S4-1…S4-5). Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı;
`veri/` açılmadı, `metin_taban.metin()` çağrılmadı, `okuma_metni.json` açılmadı (kart Arapçası ve mealleri değişmedi). Sentetik: yalnız betik öz-sınaması ve sürüm 1 / 2 duman
çıktılarının (sürüm 3'te yeniden üretilenler) bayt eşit yeniden üretimi (§16.2). **Kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yapılmadı.** KARARLAR'a yazılmadı.

**Bölüm 1 — denetçi (rapor_aile3_asama1_3):**
| No | Ne yapıldı | Yer |
|---|---|---|
| Z-1 | Maliyet üç yerde ölçülen değerle yazıldı: §6.3 "aynı mertebede" → denetçi duman ölçümü (iki null komşu sınıf ≈ 15,9 sn / tekrar, serbest ≈ 10,3; kapı (a) ≈ 11 saat, (b) ≈ 18 saat, ≈ 1,5 kat); §8.2 "Komşu sınıf kipi süreyi değiştirmez" → aynı ölçüm; Kart 10 (b) "aynı süre" → denetçinin önerdiği metin aynen. | §6.3, §8.2, Kart 10 |
| Z-2 | Kart 10: "şifre izini yine bozar" → "şifre izini yine bozması beklenir (öngörü, ölçülmedi; §8.3 ölçer)"; eğilim satırında "aritmetikle görülüyor" → "öngörülüyor (öngörü, ölçülmedi; matematikçi kart 3 S1.4)". | Kart 10 |
| Z-3 | Kart 10 matematikçi satırı kart 4 S3 satırıyla, denetçi satırı rapor 3 §9 satırıyla değiştirildi (ikisi de görevde verilen metinle aynen); eski satırlar ve kriptolog köşeli notları çıkarıldı (sürüm 3 metni git a0109cc6'da). | Kart 10 |
| Z-4 | **Betik 3.1:** `_ozet` dejenereliği ss'ye ek olarak tam eşitlikle denetler (`np.any(np.ptp(Am, 0) == 0)` → koşulamadı). Öz-sınamaya `oz_sinama_3_1`: denetçinin örneği (`np.tile(default_rng(0).normal(0, 0.01, 24), (1000, 1))`, B = 999; 24 sütunun hiçbirinde ss tam 0 değil, eski kural yakalamazdı) → koşulamadı, p None, `karar_null` / `karar_kesisim` None; tek satırı bozulmuş eşi koşulur. Dejenerelik yokken dönüşler sürüm 3 ile bayt aynı (§16.2). §7.3'e tam eşitlik cümlesi. | betik, §7.3 |
| Z-5 | **Yapılmadı** (görev gereği; yöneticinin Seviye 1 işi). Betiğe yeni Arapça harf eklenmedi; belgeye Kart 10 / §6.3 sınır cümlelerinde ـون / ـين eklendi (anahtar sayımı değişebilir; koşulmadı). | — |
| Ö-1 | Öz-sınamaya komşu sınıf düzgünlüğü için dört ek tohum (aynı 8 tokenlık dizi, her biri 30 000 çekiliş): ki-kare p 0,40 / 0,93 / 0,34 / 0,83; 432 dizilişin hepsi her tohumda görüldü, geçersiz 0. | betik, §6.3, §16.2 |
| Ö-2 | Kart 8'e: K3 koşulursa md. 28g / md. 107 gereği "kırılgan" etiketini tetikleyebilir; 8. kapı koşulu yalnız iskelet kolunu (K1) sınar. | Kart 8 |
| Ö-3 | §8.2'ye: kapı çıktısı `karistirma` ve `kenar_sabit` alanlarını her koşulda zorunlu yazar (sürüm 4 kapı kodu); kip parmak izine (`KARISTIRMA`) girer, tohum bileşeni değildir. Sentetik duman kipi bayt eşitlik için değişmedi. Kart 9 V-5'e eklendi. | §8.2, Kart 9, betik belge dizgisi |
| §9 Kart 11 satırı | Kart 11'e rapor 3 §9 denetçi satırı **eklendi** (aynen); Kart 11'in öteki metni değişmedi (kart kullanıcıya soruluyor). | Kart 11 |
| §10 zayıf nokta | Ölçüt (iii) eşiği (0,179) kapıdan önce açıkça tartışılsın → Kart 9'da ayrı madde **V-9**. | Kart 9, §8.2, §15 |

**Bölüm 2 — matematikçi (kart 4):**
| No | Ne yapıldı | Yer |
|---|---|---|
| S1.2 / S4-5 | §6.3 (b) kesinlik: "gözlenenin yörüngesinde düzgün" → "T(x) düzey kümesi Ω(x) üzerinde düzgün"; gerekçe: H0_S(b) altında x ve vekiller Ω(x)'e koşullu i.i.d. → değiştirilebilir (komşu çift sayımlarını koruyan dizilişler bir grubun yörüngesi değildir). | §6.3 |
| S2.4 / S4-5 | Kart 10 (b) ve §6.3 bilinen sınırlar: "وال / بال kayması sınıfta yok" düştü (وال / بال ال_var = 1; kayma token'ın içinde taşınır). Taşınmayan: iki harflik soneklerin ilk harfi, sözcük boyuna körlük; uyumun ≈ %85–90'ı taşınır (matematikçinin cümlesi aynen). | Kart 10, §6.3 |
| S3 | Kart 10 matematikçi satırı (görevde verilen metin aynen). Kart 11 matematikçi satırı doğru kalıyor; değişmedi. | Kart 10 |
| S4-1 | Kart 10 (b)'ye beklenen kapı sonucu ölçüt ölçüt: D3b'de (i) geçer, (iii) büyük olasılıkla düşer; D3c ve 8. koşulda (iii) düşer, (i) sınırda; kesişim yanlış alarmı ≈ 0,06–0,07; (a)'da iki ölçüt de düşer, oran ≈ 1 (öngörü, ölçülmedi); "(b) açığı kapatan seçenek değil; kapı onunla da düşebilir, düşüş biçimi farklı". | Kart 10 |
| S4-2 | Kart 9'a **V-8** (betimleme; karar kuralını değiştirmez): (iii) düşünce (i) oranı Clopper–Pearson %95 aralığıyla ve sözcük null'unun m_P profilinin M1 uyum profiliyle korelasyonu yazılır. §8.2 betimleme paragrafına bağlandı. | Kart 9, §8.2 |
| S4-3 | Kart 10 "kartta seçenek olmayan yollar"a (b′) sınıfı: "seçenek değil, istenirse ayrı kart". | Kart 10 |
| S4-4 | (iii)'ün neden gevşetilmediği cümlesi Kart 9 V-9'a. | Kart 9 |

Betik sürüm 3.1 SHA256 `e52683d970d846133bbda0cb6af85dd53fbc30a2b24b9ecc0072c15c8b52c3cc`.

---


## Değişiklik günlüğü — sürüm 2 (133cf7d3) → sürüm 3 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: KARARLAR **md. 107** (2c90e9c0; Kart 5, kullanıcı: "(b) md. 28g aynen") · denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_2.md` (a432152e, KALIR; zorunlu Z-1…Z-5,
önerilen Ö-1…Ö-7) · matematikçi `notlar/ekip_masasi/aile3_asama1/matematikci_3.md` (0ca404ba; S1–S4, S4-1…S4-5). Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı;
`veri/` açılmadı, `metin_taban.metin()` çağrılmadı (kartlardaki Arapça parçalar sürüm 2 metninden bayt olarak kopyalandı). Sentetik: yalnız betik öz-sınaması, sürüm 1 / 2 duman
çıktılarının bayt eşit yeniden üretimi ve karıştırma algoritmasının düzgünlük / süre sınaması (§16.2). **Kalibrasyon kapısı ve güç koşusu yapılmadı; komşu sınıf karıştırması hiçbir
T3 koşusunda kullanılmadı.**

**Bölüm 1 — md. 107'nin işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 107 (AÇIK-9, Kart 5) | "(b) md. 28g aynen" | Ana kol geçmez ama bir duyarlılık kolu (K1 iskelet, K2 dişli; Kart 8'de koşulursa K3 ham) iki karşılaştırmanın kesişim kararını geçerse sonuç "desteklenmedi — kırılgan"; ayrıştırma kolları (K5–K7) tetiklemez; etiket hüküm değildir, paydaya girmez. **Kapıya 8. koşul her zaman:** D3c iskelet izdüşümü; kesin tanım (harf eşlemesi, konum kuralı, iki null) bu sürümde, sonuç görülmeden yazıldı. Şansla düşme sayısı 8 koşulla. Kart 5 "karara bağlandı, md. 107"; kart metni §17'den çıkarıldı (sürüm 2'de, git 133cf7d3). | "md. 72i + 72q (a) uygulaması" seçilmedi (md. 107); "yalnız iskelet tetikler" seçilmedi (md. 107) | §2, §3.2, §8.2, §10, §15, §17 |

**Bölüm 2 — denetçi (rapor_aile3_asama1_2):**
| No | Ne yapıldı | Yer |
|---|---|---|
| Z-1 | Kart 11 güç cümlesi düzeltildi: "(c) aynı periyodun katları arasındaki oynamanın bir kısmını yakalar (7 / 14, 7 / 21), ama iki kat birbirinin katı değilse (14 / 21) o da kaçırır." (denetçinin metni aynen) | Kart 11 |
| Z-2 | Kart 11 yanlış alarm cümlesi koşullu yazıldı (denetçinin metni aynen; §6.4 koşuluyla aynı). | Kart 11, §6.4 |
| Z-3 | **Betik:** `_ozet` ss_P = 0 ya da sonlu olmayan değerde `{"kosulamadi": True, p = r = None}` döner; `karar_null` ve `karar_kesisim` bu durumda **None** döner (True / False değil); `p_kesisim` None; sentetik kipte koşulamayan tekrar red sayılmaz, `kosulamadi_sayisi` alanında ayrıca sayılır (yalnız > 0 iken yazılır). NaN yokken dönüşler sürüm 2 ile bayt aynı. Öz-sınama: denetçinin gösterimi (boşluksuz 3 parça, sözcük null'u, B = 19) → koşulamadı, karar None, üç kesişim biçiminde ve iki sırada None; Markov kolu aynı girdide koşuldu. §7.3 ve §8.2'ye kapı kuralı. | betik, §7.3, §8.2 |
| Z-4 | Kart 10'a birim satırı: "Birim (sabit öneri; itiraz ederseniz ayrı kart): rasm-2 token. Seçenek dışı bırakılan: morfoloji segmenti (önek / sonek ayrı birim; gerekçe §6.3)". §6.3 birim maddesi "sabit öneri, itiraz yolu Kart 10" diye yazıldı (md. 106a notu). | Kart 10, §6.3 |
| Z-5 | **Yapılmadı** (görev gereği): anahtar denetimi tabanı yöneticinin Seviye 1 işidir. Bu sürüm de betiğe Arapça harf içeren yorum / sabit ekledi (ال، و، ف، ب، ل); sayım yeniden değişir — sayı §16.2 sürüm 3 satırında. | §16.2 |
| Ö-1 | §16.2 sürüm 2 satırı düzeltildi: "betik her tekrarda ayrıntıyı ekrana basar; ekran çıktısı okunmadı (öz-beyan)". Sürüm 3 koşularında standart çıktı `/dev/null`'a yönlendirildi. | §16.2 |
| Ö-2 | Şansla düşme "≈ %7,6 / %8,7 / %9,7" (bağımsızlıkla; toplamla %7,9 / %9,0 / %10,1); md. 107 ile koşul sayısı en az 8 → Kart 9 V-1 "8 koşulda ≈ %8,7". | §8.2, Kart 9 |
| Ö-3 | **Betik:** `t3_test(…, parca_no=None)`; verilirse vekil tohumunun son bileşeni parca_no[j] (Kur'an kipinde sûre no 1..114), yoksa j + 1 (sentetik; sürüm 2 ile bayt aynı); tekillik ve ≥ 1 denetlenir. Öz-sınama: parca_no = [1, 2, 3] ⇔ varsayılan. §6.2 / §6.3 metni "Kur'an kipinde sûre numarası `parca_no` ile; sentetikte parça sırası" diye düzeltildi; `TohumKaydi` (sürüm 4) iki null'un bütün tohumlarını sûre numarasıyla kapsar. | betik, §6.2, §6.3, §13 |
| Ö-4 | §6.3'e: "md. 71d gereği ana akışta harfsiz token yoktur (atılır); kural sağlamlık içindir." | §6.3 |
| Ö-5 | Kart 11'e "birbirinden bağımsız ve 2–25'te düzgün dağılan iki periyot için"; aynı metinden çıkan iki P* için oranın farklı olduğu (matematikçi S3 ile) eklendi. §6.4 aynı. | Kart 11, §6.4 |
| Ö-6 | Kart 11 33:35 meali Arapçadaki dört token'a kısaltıldı ("Müslüman erkekler ve müslüman kadınlar, mü'min erkekler …"); Arapça değişmedi (`metin()` açılmadı). | Kart 11 |
| Ö-7 | "test körleşir" ve "güçte küçük kayıp" → "(öngörü, ölçülmedi)" (Kart 10, 11). | Kart 10, 11 |
| §4 zayıf nokta | §8.2 ölçüt (ii)'ye: "kesişimin liberalliğini fiilen ölçen (i)'dir; (ii) tek null'dakinden zayıf okunur". | §8.2 |
| §9 zayıf nokta | Kart 11 Z-2 cümlesi ve §10 S4-4 cümlesiyle kapandı. | Kart 11, §10 |

**Bölüm 3 — matematikçi (kart 3) ve kartlar:**
| No | Ne yapıldı | Yer |
|---|---|---|
| S1.2 / S4-4 | §10 "Geçerse" cümlesinin yanına ve Sınırlar'a: "Boyut güvencesi (≤ 0,05) iki karşılaştırmadan birinin doğru sahte metin üretmesine bağlıdır; Kur'an için ikisi de varsayımdır, kanıt yalnız sentetik kapıdır." | §10, §6.4 |
| S1.4 / S1.5 | §6.3 "Taşır: … 33:35 türü biçimbilim" yarım doğru → düzeltildi (sözcük içi biçimbilim taşınır; komşu sözcüklerin aynı ال ve aynı sonla dizilmesi (a)'da taşınmaz). §6.3 öngörüsü matematikçinin M1 ayrıştırmasıyla güncellendi (uyum payı d = 5–8'de +11…+31 SS; yeni koşu değil). | §6.3, §9.1 |
| **S4-1** | **Kart 10'un yeniden yazımıyla birleştirildi** (tek soru: ikinci sahte metin neyi korusun). Yeni seçenekler: (a) sûre içi serbest (md. 106a lafzı; kapı olduğu gibi koşulur, düşerse dönülür — S4-1 (b) yolu) · (b) **sûre içi, komşu sınıf korumalı** (S4-1 (a), matematikçi önerisi) · (c) sûre içi, ayet son sözcüğü yerinde. Kart dışı, kartta adıyla duran yollar: "ayet içi" (sürüm 2 kartının (b)'si), md. 106a'yı yeniden açmak (S4-1 (c); D_MIN = 21), D3b / D3c'yi kapıdan çıkarmak. Komşu sınıf karıştırmasının tam tanımı §6.3'te (sınıf, H0, algoritma, kesinlik, tohum, sınırlar); betikte yalnız seçenek (`--karistirma komsu_sinif`, `token_sinifi`, `komsu_sinif_sirasi`, `token_permutasyonu`); öz-sınamayla doğrulandı (komşu sınıf çift sayımları, ilk / son sınıf, token içi sıra, belirlenimcilik, 432 dizilişlik kaba kuvvet düzgünlüğü). Kriptolog eğilimi "sûre içi serbest"ten **"komşu sınıf korumalı"**ya döndü (gerekçe kartta). | §6.3, Kart 10, betik |
| S4-2 | §8.5'e satır: "Sözcük içi konuma bağlı şema (her sözcükte aynı yere gömme) → hayır (ikinci karşılaştırma bunu taşır)"; §8.3'e P = 2–4 güç kaybı beklentisi (öngörü, ölçülmedi). | §8.3, §8.5 |
| S4-3 | Sentetik kapı ve güç koşularında parçanın yarım ilk / son tokenı yerinde sabit (öneri; V paketi V-6). Betikte `--kenar-sabit` seçeneği (iki karıştırma kipinde); varsayılan kapalı (sürüm 2 bayt eşitliği). Kur'an kipinde kullanılmaz (sûre tokenları bütün). | §8.2, §8.3, Kart 9, betik |
| S4-5 | = Ö-2. | §8.2, Kart 9 |
| Kart satırları | Kart 10 ve 11'e matematikçi satırı (kart 3, S3; aynen) ve denetçi satırı (rapor §5; aynen) girdi; Kart 5'in kayıt satırları (matematikçi "kayıt için", denetçi §6) karar özetinde. | §17 |
| Sıra | Tur 2 kalan: Kart 10 (yeni) → Kart 11. Tur 3: Kart 4 (AÇIK-3) → Kart 6 (AÇIK-4) → Kart 7 (AÇIK-6). Tur 4: Kart 8 (AÇIK-5) → Kart 9 (V paketi). | §17 |
| Numara kayması | Sürüm 2'nin §13'teki "sürüm 3" işleri (kapı dilleri betiğe, Kur'an kipi) **sürüm 4**'e kaydı: Tur 2–4 kararları gelmeden yazılmaları çatal olurdu. | §0, §13 |

Betik sürüm 3 SHA256 `0b7c2be8f3f65154eb2575c78448ae3b65932a72cfff9739c6b373d8200f0cd9`.

---


## Değişiklik günlüğü — sürüm 1.1 (fb35a106) → sürüm 2 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdi: `notlar/KARARLAR_okuma_sonu.md` **md. 106** (Tur 1 kullanıcı kararları; 5d704c3d). Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı. Sentetik koşu yalnız
betik öz-sınaması, sürüm 1 duman çıktılarının bayt eşit yeniden üretimi, bir iki-null işlerlik dumanı ve iki süre ölçümüdür (§16.2). **Kalibrasyon kapısı ve güç koşusu yapılmadı;**
§8.2 kapısı ve ikinci null tanımı hiçbir kapı / güç sonucu görülmeden yazıldı. Seçilmeyen seçenekler aşağıda ve ilgili bölümlerde "seçilmedi (md. 106x)" diye kısaca tutuldu.

**Bölüm 1 — md. 106 kararlarının işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 106a (AÇIK-7) | "(c) İkinci karşılaştırma" | d ≥ 1 kalır (D_MIN = 1; md. 78 tanımı aynen). İkinci null = sûre içi sözcük karıştırma vekili; tam tanım §6.3. Karar iki null'da da p ≤ α_T3 (kesişim; §6.4, §7). §8.2 kapısı iki null kesişim kuralıyla yeniden yazıldı. Betikte ikinci null ve kesişim kararı. | "D_MIN = 21" seçilmedi (md. 106a); "md. 78 tanımı aynen kalır" (tek null) seçilmedi (md. 106a). D_MIN kodu yalnız sürüm 1 çıktılarının yeniden üretimi için kalır, varsayılan 1. | §1, §5.1, §6.3–6.4, §7, §8.2, betik |
| md. 106b (AÇIK-1/2) | "(c) Her aşama ayrı aile" | α_T3 = 0,05, q = 20. Aşama 1 ailesi tek test (T3; iki null'un kesişimi tek karardır). md. 71c ve 71e değişti: Aşama 2, ELS ve Aşama 3 ayrı aileler. Birim havuzlu tek test, ≥ 101 harf. Gerçek koşu B = 999 (her null'da r ≤ 49); kapı / güç B = 99 (r ≤ 4, α* = 0,05). §10.1 kuralı yeni aile yapısıyla. | "α harcama" seçilmedi (md. 106b); "payda = program" seçilmedi (md. 106b) | §2, §4, §7, §8, §10.1 |
| md. 106c (AÇIK-8) | "(b) md. 78 cümlesi aynen" | §8.4: md. 78 cümlesi aynen; hemen altında çelişki notu (denetim D-1 kanıtı); §8.3 güç tablosu ve §8.5 "dışlar / dışlamaz" tablosu yanında. §10 "geçmezse" aynı düzenle. | "Kanıta uygun cümle" seçilmedi (md. 106c); "cümle yok, yalnız tablo" seçilmedi (md. 106c) | §8.4, §8.5, §10 |

**Bölüm 2 — ikinci null tanımı, kapı, betik, kartlar:**
| Konu | Ne yapıldı | Yer |
|---|---|---|
| İkinci null tanımı | birim rasm-2 token; kapsam sûre içi (md. 106a lafzı); parça = sûre (≥ 101 harf, Markov null'uyla aynı küme); harfsiz token kuralı; token içi sıra korunur; kendi vekilleriyle ayrı standartlaştırma; B = 999; tohum `[20261208, 32, kol, s]`; permütasyon testi olarak kesinlik notu; neyi taşır / taşımaz | §6.3 |
| Kesişim kuralı | her null'da kesir kuralı (r + 1)·q ≤ B + 1, aynı q = 20; α bölünmez (kesişim–birleşim testi, boyut ≤ α_T3); p_∩ = max(p_M, p_S); tek null sonuçları yalnız betimleme | §6.4, §7 |
| Yeni açık noktalar | **AÇIK-10** karıştırma kapsamı ("sûre içi serbest" · "ayet içi" · "ayet son sözcüğü yerinde"; Seviye 3) · **AÇIK-11** kesişimin biçimi ("yalnız iki p" · "iki p + aynı P*" · "iki p + aynı ya da katı P*"; Seviye 3). İkisi de kapıdan önce donmalı. | §6.3, §6.4, §15, §17 |
| Öngörü (ölçülmedi) | Sözcük karıştırma vekili sözcükler arası doğal bağımlılığı (uyum, tamlama, kalıp ifade) bozar; Markov-2 de taşımaz. D3b'nin uyum mekanizması tam bu türdendir → kapıda D3b'de iki null'un birlikte yanılması mümkündür. Kapı karar verir. | §6.3, §8.2, §9.1 madde 9 |
| §8.2 kapı | kesişim kararı sınanır; koşullar D1, D2, D3, D3b, D3c, het γ 0,15 / 0,3 (+ AÇIK-9 "md. 28g aynen" ise D3c iskelet izdüşümü; + AÇIK-10'da ayetli kapsam ya da K6 seçilirse D3v ve ayetlendirilmiş diller); ölçüt (i) α* = 0,05 → ≤ 37 / 500; (ii) p_∩ ortalaması ≥ 0,468; (iii) AÇIK-11 kuralına bağlı ortak yanlılık; kapı tohum şeması (kök 94 alt bileşenleri) | §8.2 |
| Betik sürüm 2 | `sozcuk_vekil`, `karar_kesisim`, `t3_test(…, nuller, tohum_s)`, `--null` (varsayılan iki), `--kesisim` (iki null kipinde zorunlu; AÇIK-11 seçilmedi), `--dmin` isteğe bağlı (varsayılan 1), öz-sınama `oz_sinama_2` (11 alan). Kur'an kipi kapalı, `veri/` açılmaz. Tek null kipi (`--null markov`) sürüm 1 duman çıktılarını **bayt eşit** üretti. | betik, §16.2 |
| Kalan kartlar | AÇIK-3, AÇIK-9, AÇIK-4, AÇIK-6, AÇIK-5 ve V paketi md. 106 ışığında yeniden yazıldı (kollar ve kapı iki null'la; Markov-2 model havuzu sözcük null'unun yanında) | §17 |
| Kart sırası | Tur 2: AÇIK-10 → AÇIK-11 → AÇIK-9 · Tur 3: AÇIK-3 → AÇIK-4 → AÇIK-6 · Tur 4: AÇIK-5 → V paketi | §17 |

---


## Değişiklik günlüğü — sürüm 1 (b6bafff9) → sürüm 1.1 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_1.md` (057bd4a0, KALIR; zorunlu Y-1…Y-4, önerilen Ö-1…Ö-6) · matematikçi
`notlar/ekip_masasi/aile3_asama1/matematikci_2.md` (e3dc70b0, N1–N5). Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı; sentetik T3 koşusu yalnız
sürüm 1 duman çıktılarının bayt eşit yeniden üretimi için yapıldı (§16.2). Seçenekler bu sürümden başlayarak günlükte ve kartlarda **adıyla** anılır (Y-3); harf yalnız kartın seçenek listesindeki sıradır.

**Denetçi — zorunlu (Y-1…Y-4; hepsi yapıldı):**
| No | Ne yapıldı | Yer |
|---|---|---|
| Y-1 | Kart 1'e "md. 78 tanımı aynen kalır" (d ≥ 1, tek null; kullanıcının md. 78'de onayladığı tanım) **seçenek olarak** girdi, bedeliyle (matematikçinin sentetik D3 / D3b yanlış alarmları 0,37 / 1,00; kapıda büyük olasılıkla düşer, kullanıcıya dönülür). Kart en çok 3 seçenek: "D_MIN = 21", "md. 78 tanımı aynen kalır", "ikinci null"; "D_MIN = 12" kartta seçenek olmaktan çıktı, gerekçesiyle **notta** tutuldu (isterse kullanıcı açar). Çatal notuna Ek B madde 2 ve 3 aynen eklendi. Sayı satırına "D2 0/30 → 2/30 (D_MIN 21; R = 30 gürültüsü içinde)" eklendi. Denetçi satırı: "(a) ile (b) arasında tercih yok; şartlar: eski tanım seçenek olarak görünsün, D_MIN kapıdan önce donsun, kapı bağlayıcı olsun" (denetçinin (a) / (b)'si sürüm 1 kartındaki D_MIN = 21 ve D_MIN = 12'dir; bu kartta yazılı). | §17 Kart 1, §15 |
| Y-2 | Kart 5'te md. 72q'daki iki kullanıcı sözü KARARLAR'dan aynen tırnakla verildi: "(b) Hayır, md. 28g aynen" ve "(a) İkisi de kalsın"; md. 72i sözü "(c) Hiçbiri" de aynen. Seçenek adı "K-3 emsali" yerine **"md. 72i + 72q (a) uygulaması"**; emsalin iki yönlü olduğu yazıldı. | §17 Kart 5 |
| Y-3 | Seçenekler harf yerine adıyla anıldı: sürüm 1 günlüğü D-3 satırı ("her aşama ayrı aile" seçeneğinden α harcamaya), Kart 2 eğilim satırı (sürüm 0 ve matematikçi kartı 1 etiketleri yerine "α harcama", "payda = program", "yalnız Aşama 1"), bütün kartların eğilim / görüş satırları, §7.1, §15. | günlük, §7.1, §15, §17 |
| Y-4 | §8.2 ölçüt (i) eşiği **ulaşılabilir boyut** α* = (r_maks + 1)/(B_kapı + 1) üzerinden: α harcama 0,02 → **≤ 18** (21 değil) · payda = program 0,005 → ≤ 7 · yalnız Aşama 1 0,05 → ≤ 37. Ölçüt (ii)'de "≈ %0,6" → **≈ %0,2** (B = 99'da null altında E[p] = (B + 2)/(2(B + 1)) = 0,505; eşik 0,468 değişmedi). Kart 9 V-1 aynı sayılarla. | §8.2, Kart 9 |

**Denetçi — önerilen (Ö-1…Ö-6):**
| No | Ne yapıldı / neden | Yer |
|---|---|---|
| Ö-1 | **Yapıldı (betik 1.1).** Öz-sınamada atlama denetimi −1 dolgusuyla: değişen konum sayısı **tam 400**, ardışık aralık kümesi **{50}** (alan adı `atlama_sayi_tam_400_aralik_kumesi_50`: true). | betik, §16.2 |
| Ö-2 | **Yapıldı (betik 1.1).** `--dmin` 1..25 dışında durur (`--dmin 0` ve `26` sınandı); (B + 1) < q iken stderr'e uyarı (SHA'ya giren çıktıya alan eklenmedi); §16.2 atlama20 satırına "B = 9, q = 20: red tanım gereği imkânsız". Kur'an kipinde aynı aralık assert'i sürüm 2'de (§13). Öz-sınama yeniden koşuldu (bütün alanlar doğru); sürüm 1 duman çıktıları `t3_v1_tekrar_D2_S1_10.json` (a07e33cf…) ve `t3_v1_duman_atlama20.json` (403ea22a…) betik 1.1 ile **bayt eşit** yeniden üretildi (`cmp`), geçici dosyalar silindi. | betik, §5.1, §16.2 |
| Ö-3 | **Yapıldı.** §8.3'teki ρ·a = 1 hücreleri (a = 20 × 0,05; a = 50 × 0,02; pencere bütün metin, Aşama 0 `S2_ELS_aralik` ile aynı dağılım) ρ·a = 0,5 hücreleriyle değiştirildi: a = 20 × ρ ∈ {0,01; 0,025}, a = 50 × ρ ∈ {0,005; 0,01}. Sonuç görülmeden (hiçbir güç koşusu yok). | §8.3 |
| Ö-4 | **Yapıldı.** §11.1 madde 8'e `turetilmis_md83.json` `_meta.alanlar_ayet` listesindeki `ritim_kod`, `ebced`, `mod19` alan adları eklendi (değer okunmadı). | §11.1 |
| Ö-5 | **Yapıldı.** §10.1'deki işlemsel okuma "kriptolog yorumu" diye etiketlendi; TUR3 kuralının lafzı yalnız §2'deki tırnak içidir. | §2, §10.1 |
| Ö-6 | **Yapıldı.** §8.2'ye sınır cümlesi: D3c, D3 ile aynı üreteç ve aynı 13 kalıp ailesindendir; bağımsızlığı ağırlık / parametre düzeyindedir, yapı düzeyinde değil (matematikçi N2 ile aynı). | §8.2 |

**Matematikçi (kart 2, N1–N5; hepsi yapıldı):**
| No | Ne yapıldı | Yer |
|---|---|---|
| N1 | = Y-4: ölçüt (i) α* ile (α harcama ≤ 18); ölçüt (ii) koşul başına ≈ %0,2; üç ölçüt birlikte doğru kalibre testte koşul başına ≈ %1,0 → **7 koşulda ≈ %7** (8 koşulda ≈ %8; "≈ %10 (kabaca)" yerine). İki fark (D3c, %99) matematikçice kabul edildi; bu karta yazıldı. | §8.2, Kart 9 |
| N2 | D3c'nin üç uygulama kuralı **bu sürümde yazıldı** (betiğe geçmeden; uygulayıcı serbestliği çatal olmasın diye): (1) D3 / D3b / D3c dil örneği tohumu kök 94'ten, (2) "kök sayısı 2000" kök tablosu ve Zipf ağırlığı 2000 üzerinden, öteki her şey D3 kodu, (3) uyum D3b kodu aynen, olasılık 0,5. Tek uyarlama: matematikçinin örnek tohumu `[20261208, 94, dil, 0]` sonda 0 taşıyor; numpy `SeedSequence` sondaki sıfırları yok saydığı için (§6.2 kuralı) son bileşen **1000** yazıldı. Bilinen sınır (kalıp ve önek / sonek envanteri aynı) Ö-6 ile birlikte. | §8.2, §13 |
| N3 | Kart 1 Sade cümlesi matematikçinin önerdiği metinle değişti ("zaten zor yakalanan küçük gizlemelerde … 0,37'den 0,23'e"); 33:35 için "aynı ayet K7'de liste örneği olarak da geçer" yarım cümlesi eklendi; §6.1 "D_MIN > 3" → **"D_MIN ≥ 3"** (basamak d = 2 → 3 arasında). | Kart 1, §6.1 |
| N4 | AÇIK-9 (Kart 5): matematikçinin görüşü "md. 28g aynen", **koşullu**: kapıya 8. koşul olarak **D3c'nin iskelet izdüşümü** (sentetik harf indislerine projenin 28 → 18 sınıf yapısal eşlemesi; Kur'an metni okunmaz; ≈ 1 saat); koşul kurulmazsa "md. 72i + 72q (a) uygulaması". Kriptolog koşulu benimsedi: "md. 28g aynen" seçilirse kapı 8 koşul olur (§8.2). | §8.2, §15, Kart 5 |
| N5 | Kart 2'de kalan payın test sayısı **kesinleşti:** T4 tek pay (md. 78: "T4 test olarak Aşama 3'e"); Aşama 3 T4h ve T4s'i iki test yaparsa T4'ün payı ikisine bölünür, başka testin payı değişmez → α harcamada 8 pay (0,003125), payda = programda 9 (q = 180 değişmez). Matematikçinin öteki yolu (çiftse 9 pay, ≈ 0,00278) seçilmedi: T4'ün iki istatistiği öteki testlerin payını küçültmesin ve "payda = program"ın q'su sabit kalsın diye. §8.2'ye "AÇIK-7'de 'ikinci null' seçilirse kapı tasarımı yeniden yazılır" cümlesi eklendi. "Henüz görmedi / görüş yazmadı / görüşü yok" ifadeleri (Kart 1 denetçi, Kart 3 ve 5 matematikçi, Kart 9 matematikçi) güncellendi; Kart 3'e matematikçinin görüşü ("kanıta uygun cümle") girdi. | Kart 1, 2, 3, 5, 9, §7.2, §8.2 |

Ayrıca: §17 kart sırası bağımlılıklarla yeniden yazıldı (Kart 9'daki kapı Kart 1, 2 ve 5'e bağlı; sıra aynı kaldı, gerekçesi ve tur başına gitme şartları eklendi). Betik sürüm 1.1 SHA256 `c20c091d6dfbfc32fd0fa2874e900114e66ab206770369bcfd2471224dd8cc70`.
Bu sürümde okunan Kur'an dışı / yapısal girdiler §11.3 madde 11–13'te.

---

## Değişiklik günlüğü — sürüm 0 (385429a5) → sürüm 1 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_0.md` (7f47bebd, KALIR; D-1…D-13) · matematikçi
`notlar/ekip_masasi/aile3_asama1/matematikci_1.md` (3ab0c10c, M1–M10) + `matematikci_1_sentetik/`. Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı (§11.3).

**Denetçi — zorunlu (D-1…D-9; hepsi uygulandı):**
| No | Ne yapıldı | Yer |
|---|---|---|
| D-1 | Güç cümlesi kanıtın desteklediği kadara indirildi: S1 yalnız ≥ %10 (≈ 32 bin harf); %5 "bilgisiz"; S2 yalnız atlama ≤ 10 (ρ ≥ %10); atlama 11–25 "bilgisiz". "Sûre içinde bitişik" yerine "toplamı …, aynı periyotlu blok(lar)" (M3.2). md. 78'deki kullanıcı onaylı taslak cümlenin aynı hatayı taşıdığı **ayrı Seviye 3 kartta** (AÇIK-8) söyleniyor. | §8.4, §8.5, AÇIK-8 |
| D-2 | TUR3 §2.8'deki Aşama 1 → Aşama 2 karar kuralı (md. 71c onaylı program) **aynen uygulandı** ve §10'a yazıldı; kaldırılması ancak sapma kartıyla (Seviye 3) olur. AÇIK-1/2'deki test sayımı bu kurala göre yeniden yazıldı. | §2, §10.1, AÇIK-1/2 |
| D-3 | AÇIK-2'de md. 71c / 71e kayıt sözlerinden sapan seçenek "**md. 71c/e'yi değiştirir**" diye etiketlendi; iki söz tırnakla verildi. Sürüm 0'daki "58b'nin lafzına en yakın" gerekçesi **geri çekildi** ve düzeltildi (58b "sonra gelen kart"tan söz eder; Aşama 2, 3 ve ELS yeni kart değil, onaylı programın parçalarıdır). Eğilim sürüm 0'daki "her aşama ayrı aile" seçeneğinden (sürüm 1 kartında "yalnız Aşama 1") "α harcama"ya döndü (sürüm 1.1, Y-3: harf yerine ad). | §2, AÇIK-1/2 |
| D-4 | V-3 (kırılgan) V paketinden çıkarıldı; md. 72q emsaliyle ayrı Seviye 3 kart oldu (AÇIK-9). | §2, AÇIK-9 |
| D-5 | AÇIK-5 (c) "yalnız iskelet" **kaldırıldı** (md. 83a'yı düşürüyordu). İskelet (md. 79) ve dişli (md. 83a) kolları karar gereği koşulur; kart yalnız ham kolu soruyor (Seviye 2). K2 satırına "md. 83a gereği" yazıldı. | §3.2, AÇIK-5 |
| D-6 | Güç ve kapı ölçümünün B'si tek anlamlı: **B_güç = 99** (AÇIK-1/2'de "payda = program" seçilirse 999); gerçek koşu B = 999. B = 99 ile ölçülen güç "tutucu kestirim" diye raporlanır (M4). | §7.2, §8.1, §8.3 |
| D-7 | Bütün örnek Arapça metinler `betikler/metin_taban.py` `metin()` çıktısından **ham bayt** olarak kopyalandı (NFC yapılmadı); belge yazılırken bayt eşitliği denetlendi (§11.3 madde 7). | §9.1, kartlar |
| D-8 | 0,80 eşiğinin kökeni etikete girdi: değer Aşama 0 tablosu görüldükten sonra seçildi (md. 78, "aranırken bulundu"); yalnız §8.3 ölçümüne göre "önceden". | §8.1 |
| D-9 | Körlük beyanına dört eksik eklendi (bits / p0110 / ritim_kod alanları; Mod C / `kuran_v22.html` depoda yok → denetlenemedi + kullanıcıya tek satır soru; "43 harf / satır" totolojisi; Okuma 1 fâsıla bilgisi ve §9.1 için "okurken fark edildi" etiketi). AÇIK-6'ya "örnek yok" gerekçesi yazıldı ve kart üç eksenden ikiye indi (B artık AÇIK-1/2'den türetilir). | §9.1, §11, AÇIK-6 |

**Denetçi — önerilen (D-10…D-13):**
| No | Ne yapıldı / neden | Yer |
|---|---|---|
| D-10 | **Uygulandı.** `sure_sn` SHA'ya giren çıktıdan çıktı; ayrı `<ad>.gunluk.json`'a yazılıyor. Aynı tohumla iki koşu bayt bayt aynı çıktı verdi (§16.2). | betik, §16.2 |
| D-11 | **Uygulandı.** §6'ya "bilinen sınır" (tek havuzlu model sûreler arası heterojenliği taşımaz); kapıya heterojen sentetik kol (γ 0,15 / 0,3) girdi (M2, M7); AÇIK-6 "sûre başına model" seçeneğinin artısı karta yazıldı. | §6.1, §8.2, AÇIK-6 |
| D-12 | **Uygulandı.** B-2 (0,075); B-3 (ham ile ana farkı: +25 harf ilk ayetler, −2 harf dişli → 322.581 + 25 − 2 = 322.604); B-4 (betiğe `S2_ELS_atlama` şeması: atlama orandan bağımsız, yazılı tanım §8.3); B-6 (B artık AÇIK-1/2'ye bağlı tek tablo); §3.1 iskelet akışının API kip adı `"iskelet"`. | §3, §6.1, §7.2, §8.3, betik |
| D-13 | **Uygulandı (birleştirme).** AÇIK-1 ve AÇIK-2 tek Seviye 3 kart: AÇIK-1/2. Birim "havuzlu tek test" olarak sabit öneriliyor; sûre sûre ve sınırsız birim kartta seçenek değil, gerekçesi yazılı (kullanıcı isterse ayrıca açılır). | §4, AÇIK-1/2 |

**Matematikçi (M1–M10):**
| No | Ne yapıldı / neden | Yer |
|---|---|---|
| M1 | **Yeni açık nokta AÇIK-7 (D_MIN), Seviye 3** (md. 78'in onayladığı T3 tanımını değiştirir). Çatal notu aynen taşındı. Betiğe `t3_A_dmin` eklendi; **varsayılan yok** (`--dmin` zorunlu; Kur'an kipi kapalı). D_MIN = 1 ⇔ T14 `t3_A` (öz-sınama fark 0); matematikçinin `t3_A_dmin`'iyle 150 rastgele girdide fark 0. Kart sırası: AÇIK-7, AÇIK-4'ten önce. | §5.1, AÇIK-7, betik |
| M2 | **Uygulandı.** Basamak mekanizması §6.1 "bilinen sınır"a; heterojen kol kapıya; boy tabakalı ara yol AÇIK-6'da not. | §6.1, §8.2 |
| M3 | **Kısmen.** (1) ağırlık notu §5.2'ye; (2) güç cümlesi biçimi §8.4'e; (4) ≥ 101 gerekçesi "sadelik" oldu; (6) parametrik bootstrap notu §6.2'ye. (3) bileşim kayması onarımı **uygulanmadı**: matematikçinin kestirimi SS(c_d)'nin ≈ %1'i, kendisi "zorunlu değil" diyor; onarım çiftlerin ≈ %3'ünü atar ve T14 birebirliğinden bir fark daha açar. (5) değişiklik istemiyor. | §4, §5.2, §6.2, §8.4 |
| M4 | **Uygulandı.** Karar kuralı genel biçim: α_T3 = 1/q, (r + 1)·q ≤ B + 1 ("m" yerine "q, α ağırlığı"); betik `karar(r, B, q)`. | §7.1, betik |
| M5 | **Uygulandı.** Aile düzeyi yanlış alarm sütunu AÇIK-1/2'ye; kriptolog eğilimi α harcamaya döndü (matematikçinin iki koşuluyla). | AÇIK-1/2 |
| M6 | **Uygulandı.** "Dışlar" kuralı: tek yönlü %95 Clopper–Pearson alt sınırı ≥ 0,80 (R = 200 → ≥ 170 / 200); R tek değer: 200. | §8.1 |
| M7 | **Uygulandı, iki farkla** (gerekçe §8.2): (i) kapıya D3c (yeni şablon varyantı, parametreleri bu sürümde, sonuç görülmeden yazıldı) eklendi — matematikçinin Ek B.4 şartı; (ii) ölçüt (i) binom üst **%99** (önerideki %95 değil), çünkü 7 koşulda %95 ile yalnız şansla en az bir kapı düşmesi ≈ %30 olur. R0 = 500, B = 99, üç ölçüt; §8.3'teki B = 999 planı kaldırıldı. | §8.2, §8.3 |
| M8 | **Uygulandı.** Tam 8 durumlu yorum tablosu; "uyumlu" yerine "… altında ayırt edilemedi"; kesişim–birleşim gerekçesi (kollar aileye girmez); K5'te çıkarılan ayetin yeri parça sınırı; K6 kapıdan (ayetli sentetik dil D3v) geçmeden 1. satır kullanılamaz; bütün kollar aynı D_MIN. | §9.2, AÇIK-4 |
| M9 | **Uygulandı.** Markov-3'e karşı gerekçe AÇIK-6'ya; eğilim "tek model" aynı. | §6.1, AÇIK-6 |
| M10 | **Uygulandı.** (1) "kalibre olan tek derece" → "uyumlu (kesin değil; 3/40 için %95 aralık ≈ 0,016–0,20)"; (2) = M4; (3) §9.4 yeniden standartlaştırma tanımı yazıldı; (4) = M3; (5) AÇIK-6 ikiye indi; (6) = D-13. | §6.1, §9.4 |

Ayrıca: §13 madde 3'teki "karıştırılmış gerçek iskelet denemesi" sorusu bu turda **sorulmuyor**; dondurma kartıyla birlikte sorulacak (Kur'an harflerini okur; ancak tasarım kesinleşince anlamlı). Kart sayısı kotası için.

---

## §0 Durum

**Durum:** SÜRÜM 3.3, TASLAK (2026-12-08, kriptolog, Mercek Oturum 22). **DONDURULMADI.** Kur'an verisi üzerinde hiçbir T3 / T4 değeri,
sıklık, otokorelasyon, entropi ya da p değeri hesaplanmadı (§11). Betik `betikler/aile3_t3.py` (sürüm 3.2; sürüm 3.3'te değişmedi) yalnız sentetik kipte çalışır; Kur'an kipi kapalıdır.
md. 106 kararları (D_MIN = 1, iki null kesişimi, α_T3 = 0,05, md. 78 güç cümlesi aynen), md. 107 ("md. 28g aynen"; kapıya 8. koşul), **md. 108** (kesişim: iki p + aynı ya da
katı periyot, `kat_P`), **md. 109** (ikinci null: sûre içi, komşu sınıf korumalı karıştırma, `komsu_sinif`) ve **md. 110** (T4h / T4s Aşama 1'de hiç hesaplanmaz;
Markov-2 tek model) işlendi. **Kapı 8 koşuldur** (§8.2). Kart 6 (AÇIK-4) sürüm 3.3'te matematikçi kart 5 ışığında yeniden yazıldı (§9.2, §17).
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 28g · 53d · 58b · 58c · 71c · 71d · 71e · 71h · 72i · 72m · 72q · 77 · 77a · 78 · 79 (79a) · 83 · 83a · 83b · 86 · 89c · 90 · 91c · **106 (106a, 106b, 106c)** · **107** · **108** · **109** · **110 (110a, 110b)**.
**Kaynak belgeler:** `notlar/AILE3_ASAMA0_rapor.md` (§2.2 öz-vekil, §2.3, §4 K-A3-2, §5 N2 / N5, §6 körlük notu) · `notlar/KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md`
(§2.1 T3, §2.8 program) · `notlar/AILE3_metin_tarihci_denetimi.md` · `betikler/aile3_t14_guc.py` (T3 kodu) · denetim `rapor_aile3_asama1_0.md`, `_1.md`, `_2.md`, `_3.md`, `_4.md` · matematikçi kartı 1, 2, 3, 4 ve 5 · biçim örneği `notlar/ONKAYIT_K3_H1k2.md`.
**Öncelik kuralı:** Karar defteri bu metinden önce gelir. Bu metindeki her "eğilim" kriptoloğun önerisidir; kararı kullanıcı verir (§15).
**Sıra:** §15 açık noktaları (kullanıcı; md. 91c; Tur 1 md. 106 ile, Tur 2 md. 107, 108, 109 ile kapandı; Tur 3'ten Kart 4 ve 7 md. 110 ile kapandı; Kart 6 ve Tur 4 kaldı) → sürüm 4 (kararlar işlenir; kapı dilleri ve Kur'an kipi betiğe) → §8.2 kalibrasyon kapısı → §8.3 güç ölçümü →
denetçi denetimi → betik tamamlanır (Kur'an kipi, parmak denetimi) → betik denetimi → **dondurma (Seviye 3)** → **T2'den sonra** tek gerçek koşu (Seviye 3; md. 71c).

---

## §1 Amaç ve kapsam

**Soru:** Kur'an'ın rasm-2 harf akışında, sûre içinde, sabit bir periyotla (P = 2..25 harf) tekrarlayan ve metnin kendi yerel (2. derece Markov) yapısıyla
açıklanamayan bir bileşen var mı? Bu, çok alfabeli (Vigenère tipi) bir şifrenin ya da kısa atlamalı eşit aralıklı bir gömmenin bırakacağı izdir (Aşama 0 §2, şema S1 / S2).

- **Test:** yalnız **T3** (md. 78 (a)), **iki null'a karşı** (md. 106a): öz-vekil Markov-2 (§6.1–6.2) ve sûre içi, komşu sınıf korumalı sözcük karıştırma vekili (§6.3; md. 109);
  karar kesişimdir: iki null'da da p ≤ α_T3 **ve** iki null'un P*'ı aynı ya da biri ötekinin katı (§6.4; md. 108). Aşama 1 ailesinin tek hüküm taşıyan hücresi.
- **T4h / T4s (md. 110a; kullanıcı: "(b) Hiç hesaplanmasın"; md. 78'in "betimleme" ifadesinden kısmi sapma, KARARLAR'daki sapma kaydı):** Aşama 1'de **hiç hesaplanmaz**;
  T4'ün Aşama 3'teki (kontrol korpusu) test hâli kör kalır (md. 106b). Betikte T4 yoktur. Seçilmedi (md. 110a): "betimleme (md. 78 aynen)", "yalnız SHA".
- **T3 tanımı:** d ≥ 1 (D_MIN = 1), md. 78'in onayladığı tanım aynen (md. 106a). Gecikme alt sınırı (D_MIN = 21) seçilmedi (md. 106a).
- **Etiket:** bütün sonuçlar **"Kur'an içi"** (md. 53d). Kontrol korpusu yoktur; "Kur'an'a özgü" hiçbir cümle kurulmaz.
- **Zaman:** **Gerçek koşu T2'den sonra yapılır (md. 71c).** Dondurma ve koşu ayrı Seviye 3 kararlarıdır; oturum başına en çok 1 gerçek koşu (md. 58c).
- **Kapsam dışı:** T15, T7 (Aşama 2), ELS (md. 71e, ayrı sıkı ön-kayıt), T1, T2-IC, T5, T12, T4 testi (Aşama 3), fâsıla sınıfı / `mora` / `harf3` dizilerinde
  spektral analiz (TUR3 §2.1'deki ayet düzeyi kol; bu ön-kayıtta YOK), "19" türü sayı araması (md. 71e: açılmaz).
- **H0 = H0_M ∪ H0_S** (kesişim–birleşim; §6.4): sûre içi rasm-2 harf akışının T3 istatistiği ya aynı akışın kendi 2. derece Markov vekillerinin S'lerinden (H0_M)
  ya da aynı sûrenin sözcüklerinin sûre içinde, komşu sınıf çiftleri korunarak karıştırılmasıyla elde edilen vekillerin S'lerinden (H0_S; md. 109, tanım §6.3) ayırt edilemez.
- **H1 (yön):** S iki karşılaştırmada da gözlenende büyüktür (S = max_P |z_P| iki yönlü bir sapmayı tek uçlu büyüklükle ölçer; p üst uçtan). İki yönlülük gerekli: S1 A_P'yi yükseltir, S2 düşürür (M3.5).

## §2 Aile, α ve payda (md. 58b, 71c, 71e, 106b)

- **Aşama 1 ailesi (md. 106b; kullanıcı: "(c) Her aşama ayrı aile").** Aile 3 programı aşama başına ayrı ailelere bölündü: Aşama 1 (T3) · Aşama 2 (T15, T7) ·
  ELS (md. 71e; kendi ailesi) · Aşama 3 (T5, T2-IC, T1, T12, T4). Her ailenin α'sı 0,05; aileler arasında düzeltme yoktur (md. 58b). Aşama 1 ailesi **tek test** içerir: T3.
  İki null'un kesişimi tek karardır (kesişim–birleşim testi; ek test sayılmaz, α bölünmez; §6.4). T2'nin 1040 paydasına girmez; Aile 2 ve Aile 4 ile arasında düzeltme yoktur.
- Kayıt sözleri: md. 71c — "Ayrı aile: **Aile 3** (payda kuralı md. 58b; T2 1040 paydasına girmez)"; md. 71e (ELS) — "Aile 3 içinde". **İkisi de md. 106b ile değişti**
  (kartta etiketliydi): tek "Aile 3" programı aşama başına ayrı ailelere bölündü, ELS kendi ailesi oldu. Kullanıcıya kartta bildirilen bedel: programın bütününde (dört aile)
  yanlış alarm olasılığı ≤ 0,20 (bağımsızlıkta ≈ 0,185). Her raporda aile sayısı ve toplam test sayısı yazılır (md. 58b).
- "Aşama 1 ailesi", "Aşama 2 ailesi", "ELS ailesi", "Aşama 3 ailesi" bu metinde yalnız betimleyici adlardır; set / aile adı önerisi değildir (set adları Seviye 2, kullanıcı).
- md. 58b "sonra gelen kart yeni aileye": Aşama 1 ailesinin paydası (1 test) dondurmada donar; sonradan gelecek her yeni T3 kolu ya da testi yeni aileye gider.
- Seçilmedi (md. 106b): "α harcama" (T3 0,025, kalan 0,025 sekiz teste), "payda = program" (9 test, T3 ≈ 0,0056).
- **Aşama 1 → Aşama 2 karar kuralı (TUR3 §2.8, md. 71c onaylı program; aynen):** "profil doğal dil sahte metinlerinden ayrılmıyorsa → Aşama 2 yalnız betimleme;
  ayrılıyorsa → hangi ölçüde, Aşama 2'de o ölçünün yerel taraması". md. 106b aileleri ayırdı, bu kuralı kaldırmadı. Bu ön-kayıttaki işlemsel okuması §10.1'de ve **kriptolog yorumudur** (Ö-5);
  kuralın lafzı yalnız tırnak içidir. Kaldırılması ya da değiştirilmesi sapmadır (Seviye 3).
- Duyarlılık (§3.2) ve ayrıştırma (§9.2) kolları paydaya girmez (betimleme / yorum seçici). **Kırılgan (md. 28g; md. 107, kullanıcı: "(b) md. 28g aynen"):** ana kol
  "desteklenmedi" iken bir duyarlılık kolu (K1 iskelet, K2 dişli; Kart 8'de koşulursa K3 ham) iki karşılaştırmanın kesişim kararını geçerse sonuç **"desteklenmedi — kırılgan"**
  etiketi alır. Ayrıştırma kolları (K5–K7) tetiklemez. Etiket hüküm değildir, paydaya girmez, §10.1'deki Aşama 2 kuralını değiştirmez (kriptolog yorumu; dondurma kartıyla onaya).
  Tek karşılaştırmada geçme etiket doğurmaz. K1'in iki null'u kapıda 8. koşulla (D3c iskelet izdüşümü) sınanır (§8.2); 8. koşul düşerse kapı düşer (kullanıcıya dönülür).
  Seçilmedi (md. 107): "md. 72i + 72q (a) uygulaması", "yalnız iskelet tetikler".

## §3 Taban

### 3.1 Ana taban (md. 79, 83, 83a, 83b, 86, 90)
Ana akış = `tablolar/aile3_parmak_2.json` **ana rasm-2** akışı: `betikler/metin_taban.py` `tum_ayetler("ana")` (md. 83 kural 1: ilk ayetler `ar` eksi besmele;
md. 83a + md. 86: 12:39 / 12:41 dişsiz, tatvîlsiz proje kodlaması) → donmuş `aile3_taban.rasm2_tokenlar` (28 tip). md. 83b: بعدما bitişik (harf akışı etkilenmez).
md. 90: harf = rasm-2 token uzunluğu → T3'ün harf akışı md. 90 harf tanımıyla aynı birimdir.

| Dosya / akış | SHA256 |
|---|---|
| `tablolar/aile3_parmak_2.json` | e53bab7ce8ceab99ff071e880de64e598f197fa292c2aa479408c6167b58fb1d |
| ana rasm-2 akışı (`akis_sha("ana","rasm2")`) | abd31f92287f97b602b21a5c99fe961f6d9fea020a599463f54f44b9a5d34d78 |
| ana konumlu iskelet akışı (`akis_sha("ana","iskelet")`; API kip adı `"iskelet"`) | 32e89655c4a4978582418ee2cc0a0a5d274cef95690fbfd4b9aeb32312e00deb |
| dişli rasm-2 akışı | 7b7ac07aa2937810ad077e45b2458a44a5f595887949770ee17e2aae659cb7c7 |
| dişli konumlu iskelet akışı | 7cdfcfd46ce4607d3c633392ef80b793f24e15a51e39b9a97110358cffb9b216 |
| ham kol rasm-2 (md. 79; `aile3_taban.kuran_akis()`) | 3821491dcb9ccdedca03e900662cd900daefccb83e9a0964712f8fb34314a2a2 |
| ham kol konumlu iskelet | 9bc5c619067377a265e52945e8b01a51acd9fa257348bc941f75a4e4e00f1aed |
| birleşik metin ana / dişli | 9d071b4bdd6e585b140694cfa7236aff762e48dd4396775116bdb911095f32d8 / 4e94bccfdc8ed4440eef332235857fde7161033078ce52c3ff545529552b352b |
| `tablolar/aile3_parmak.json` (md. 79a) | 61097225c38df9f697e86e6cb58189a6b22ce133dfa1735d2e2be3ac36374ac2 |
| `tablolar/aile3_donusum.json` (sürüm 3: `rasm2_alfabe` ve `iskelet` alanları 8. kapı koşulunun eşlemesi; §8.2) | 2853580ddc97265037e76a5f43fa11ccad75429503810e118faaddb52c3ff683 |
| `betikler/aile3_taban.py` | 1ab258a59a7a458fefac4950add6ffecce1c37c009776bdd4299b9286c8d861d |
| `betikler/metin_taban.py` | 5b83779acbe0099877d96e0ef0c72ca5cf10455970981e31a7374389349b4eeb |
| `tablolar/metin_duzeltme.json` | 600b486091d5376a830aa94843454a7a3abbb0f3efaa9839d7de0fc9e60498bc |
| `veri/kuran_veri.json` | 64f9f07d28ae0eeed7bf2dae076713c0602e8003b365ac4635621bd8e5761853 |
| `betikler/aile3_t14_guc.py` (T3 kodu kaynağı) | 1e8b2cf0caa58e7e5ec548b32a6c65ad84cc1cd40e1275c9cad0059f75cd2a31 |
| `ciktilar/aile3/t14_guc.json` (Aşama 0 güç tablosu) | 5765b7b0a06c76cd509140afebc3a982012d1968f6e19658cfd88abf84286ce9 |
| `tablolar/nakarat_katmani.json` (§9.2 K5 için aday girdi) | e77b7c407f5dc31a16b55f17b23a5a9adbd177e1df075fbf02dd32572acbd1f2 |
| `betikler/aile3_t3.py` (sürüm 3.2 iskelet; iki null, koşulamadı kuralı (tam eşitlikle), komşu sınıf kipi, karar sabitleri `KARAR_KESISIM` / `KARAR_KARISTIRMA` (md. 108 / 109); dondurmada yeniden yazılır) | 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22 |
| `notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik/mt_sentetik.py` (D3 / D3b / heterojen üreteçleri; kapı için kaynak) | 0d54603dbae5245fb54020c875f284632f4110f417860d2761fcada5bbfc992d |

Gerçek kip, koşudan önce `metin_taban.akis_sha("ana","rasm2")` = abd31f92… eşitliğini ve yukarıdaki dosya SHA'larını denetler; tutmazsa durur.

### 3.2 Duyarlılık kolları (betimleme; paydaya girmez)
| Kol | Tanım | Sembol | Dayanak | Durum |
|---|---|---|---|---|
| K1 iskelet | ana metin, konumlu iskelet (18 sınıf) | 19 (18 + boşluk) | md. 71d, 77a, 79 ("duyarlılık kolu") | **koşulur (md. 79 gereği)** |
| K2 dişli | 12:39 / 12:41 eski dişli biçim, rasm-2 | 29 | md. 83a ("eski dişli biçim duyarlılık kolu") | **koşulur (md. 83a gereği)** |
| K3 ham | md. 79 ham kolu (düzeltmesiz `ar_saf`) | 29 | md. 79, 83 | açık → **AÇIK-5** (Seviye 2); eğilim koşulmaz |
K3 ile ana arasındaki fark: 13 ilk ayette +25 harf (md. 83) ve 12:39 / 12:41'de −2 harf (diş; md. 86) → 322.581 + 25 − 2 = 322.604 (denetim B-3).
Kollar ana kolla aynı tasarımı (birim, D_MIN = 1, iki null, kesişim kuralı `kat_P` (md. 108), komşu sınıf korumalı karıştırma (md. 109; sınıf kolun kendi sembolleriyle, §6.3), B, tohum şeması) kullanır. K1 / K2 (ve koşulursa K3)
kesişim kararı "kırılgan" etiketini tetikler (md. 107; §2).

## §4 Birim, kesme ve sûre seçimi

- **Akış:** her sûre için, ayetler mushaf sırasıyla, rasm-2 tokenları arasına tek boşluk sembolü konarak 29 sembollü akış; ayet sınırı ayrı bir sembol değildir.
  T3 yalnız harfler üzerinde çalışır (boşluklar atılır); boşluk yalnız Markov vekil modelinde bulunur (T14 ile aynı).
- **Sûre sınırında kesme:** hiçbir c_d çifti iki sûreye yayılmaz (Aşama 0 §1; TUR3 §2.1). 1:1 (besmele ayettir) dahil; öteki sûre başı besmeleleri `ar_saf`'ta yok.
- **Birim (md. 106b ile; kartta sabit öneriydi, itiraz yok): havuzlu tek test** — eşiği geçen bütün sûrelerin parça içi çiftleri tek c_d'de toplanır (§5.2); tek S, tek p. Sûre başına S ve P*
  yalnız betimleme (§9.4). İki null aynı parça kümesini ve aynı havuzlu c_d'yi kullanır. Kartta seçenek olmayan birimler ve gerekçe: **sûre sûre test** (≥ 2000 harf, m = 46; her sûrede güç düşük, B ≥ 919; matematikçi ve kriptolog
  önermiyor) · **sınırsız tek akış** (113 yapay birleşme noktası; Aşama 0 §1 ve TUR3 kesme kararına aykırı). Kullanıcı isterse ayrı kartla açılır.
- **En az boy eşiği: ≥ 101 harf** (104 sûre, harflerin 0,998'i). Gerekçe **sadelik** (her d = 1..100 her sûrede tanımlı); havuzlamada tanımlılık için eşik gerekmez,
  "hepsi" ile farkı harflerin ≈ %0,2'si (M3.4). Yapısal sayım (yalnız `tablolar/turetilmis_md83.json` `harf_top`; §11.3): toplam **322.604** harf.

  | Eşik (harf) | Eşiği geçen sûre | Kapsanan harf oranı |
  |---|---|---|
  | ≥ 101 | 104 | 0,998 |
  | ≥ 200 | 93 | 0,993 |
  | ≥ 1000 | 68 | 0,949 |
  | ≥ 2000 | 46 | 0,855 |
  | ≥ 5000 | 20 | 0,578 |
  | ≥ 10000 | 7 | 0,327 |

## §5 İstatistik

### 5.1 T3 tanımı (TUR3 §2.1; Aşama 0 §2; `aile3_t14_guc.py`; md. 78, md. 106a)
- c_d = P(x_t = x_{t+d}), d = 1..100 (DMAX = 100), parça içi havuzlu (§5.2).
- P = 2..25 (PMAX = 25) için A_P = ort_{d = kP, D_MIN ≤ d ≤ 100} [ c_d − ort{ c_e : e ∈ [d−3, d+3], D_MIN ≤ e ≤ 100, e ≠ d, e mod P ≠ 0 } ], **D_MIN = 1**.
  **md. 106a: d ≥ 1 kalır** (md. 78'in onayladığı T14 tanımı). D_MIN > 1 seçilmedi (md. 106a, "D_MIN = 21"). `t3_A_dmin` kodu ve `--dmin` (1..25 denetimiyle) yalnız
  sürüm 1 duman çıktılarının yeniden üretimi için kalır; varsayılan 1. Kur'an kipinde D_MIN = 1 sabittir (assert; §13).
- z_P = (A_P − ort_P) / ss_P; ortalama ve ss **her null için ayrı**, gözlenen + o null'un B vekilinin ortak kümesinden (simetrik standartlaştırma, ddof 1).
- **S = max_P |z_P|** her null için (S_M, S_S); betimleme olarak P* = argmax_P |z_P| ve işareti (P*_M, P*_S).
- Kod: `aile3_t3.py` `t3_A_dmin(c, D_MIN)`; D_MIN = 1'de T14 `t3_A` ile birebir (öz-sınama fark 0,0).

### 5.2 T14 kodundan farklar (açıkça)
1. **c_d parça içi havuzlu:** c_d = Σ_s eşleşme_s(d) / Σ_s (n_s − d). Tek parçada `c_havuzlu` ≡ `otokor` (fark 0,0). Sûre s'nin ağırlığı boyla orantılıdır: en uzun 7 sûre
   çiftlerin ≈ %33'ünü, en uzun 20 sûre ≈ %58'ini taşır (yapısal; M3.1). Yalnız kısa sûrelere yerleşmiş bir şema havuzda kendi harf payı kadar ρ üretir.
   Havuzlu c_d anahtardan ve evreden bağımsızdır; farklı periyotlar sinyali seyreltir (M3.2). d'ye bağlı bileşim kayması ihmal edilir (M3.3; onarılmadı, gerekçe günlükte).
2. **p tanımı:** p = (r + 1)/(B + 1), r = #{b : S_b ≥ S_0 − tol}, tol = 1e-9·max(1, |S_0|); eşitlik gözlenen aleyhine. B = 19'da T14'ün "S_0 > max S_b" kuralıyla
   aynı karar (öz-sınama 2000 / 2000; yalnız S_b'nin S_0'ın tol kadar altında olduğu ölçüsü sıfır durumda ayrışır).
3. **Vekil boyu:** her sûrenin vekili o sûrenin **harf** boyuna eşit (denetim N2).
4. **Model havuzu:** bütün ana akışın parça içi üçlülerinden tek model (§6.1; md. 110b, kullanıcı: "(a) Tek model").
5. **İki null** (md. 106a; §6.3–6.4). D_MIN = 1 olduğu için T14 tanımından fark yok.

## §6 Null'lar: öz-vekil (Markov-2) ve sûre içi sözcük karıştırma vekili (md. 106a)

### 6.1 Markov-2 modeli (birinci null)
- **2. derece Markov, 29 sembol** (iskelet kolunda 19). Üçlü sayımlar yalnız sûre içinden; düzeltme T14'teki gibi c + 1e-9 × (tek-sembol sıklığı).
- **Derece seçiminin gerekçesi:** (i) Aşama 0'da öz-vekil null'da kalibrasyonla **uyumlu (kesin değil)** tek derece (T3 yanlış alarm D1 0,05 / D2 0,075, R = 40, B = 19;
  0,075'in %95 aralığı ≈ 0,016–0,20; bu taslağın sûre kesimli duman denemesinde D1 0,05 / D2 0,075, §16.2); (ii) c_d'nin küçük d'deki yüksekliği yerel yapıdan gelir,
  yerel taban ±3 düzgün kısmı çıkarır; (iii) 3. derece: 29⁴ ≈ 707 bin hücre / ≈ 400 bin sembol → vekil metni kopyalar, güç düşer; matematikçi (M9): D3b'deki uyumsuzluk
  d = 12'ye uzanıyor, hiçbir makul derece bunu taşımaz; (iv) 1. derece: sözcük içi yapı eksik kalır.
- **Bilinen sınır 1 — şablon biçimbilimi (M1):** Markov-2 vekil iki harften uzun bağımlılığı taşımaz. Kök-kalıp biçimbilimli sentetik dilde (D3, D3b) şifre yokken
  yanlış alarm 0,37 / 1,00 (matematikçi, R = 30, B = 99). Arapça şablon biçimbilimli bir dildir. **Onarım md. 106a ile ikinci null'dur** (sözcük karıştırma vekili sözcük içi
  yapıyı taşır; §6.3); D_MIN önerisi seçilmedi (md. 106a). Kapı (§8.2) şablon dillerini içerir.
- **Bilinen sınır 2 — sûreler arası heterojenlik (D-11, M2):** gözlenen akış sûre başına farklı zincirlerin karışımıdır, tek havuzlu model ortalama zinciri üretir. Mekanizma:
  c_d farkı d ≤ 2'de ≈ 0, ötesinde ≈ V_b (sûreler arası harf sıklığı varyansı) → küçük d'de bir **basamak**. Sabit düzeyi yerel taban siler; basamak P = 2–5'in ilk katlarına yanlılık sokar.
  Sentetikte (γ = 0,3) yanlış alarm 2/30, ortalama sıra −2,0 SE (hafif liberallik işareti, kesin değil). D_MIN = 1 kaldığı için (md. 106a) basamak Markov null'unda durur
  (basamak d = 2 → 3 arasında; matematikçi N3). Sözcük karıştırma vekili sûre başına harf sıklığını birebir koruduğundan basamağı vekillerinde de üretir, bu yanlılığa açık değildir →
  kesişimde etkisinin sınırlı kalması beklenir (öngörü, ölçülmedi). Heterojen kollar kapıya girer (§8.2).
  Mekkî / Medenî ya da fâsıla rejimi farkının gerçek büyüklüğü ölçülmedi (Kur'an'da ölçülmez; körlük).
- **Model havuzu (md. 110b; kullanıcı: "(a) Tek model"):** Markov-2, bütün ana akışın sûre içi üçlülerinden **tek model**. Seçilmedi (md. 110b): "sûre başına model",
  "Markov-3". Sözcük null'u bu seçimden bağımsızdır. Kapının heterojen koşulları (6, 7) seçimi sınar; kapı sonucu görüldükten sonra model değişikliği sapmadır (§14).
  Kollarda aynı kural kolun kendi akışına uygulanır (§3.2; ayrıştırma kolları §9.2 ortak kural 3).

### 6.2 Markov vekil üretimi
- Her sûre s için B vekil: gözlenen sûrenin ilk iki sembolünden başlar, model sembol üretir, boşluklar atılır, **ilk n_s harfe kesilir**. Vekil sûreler aynı eşik ve parça
  yapısıyla havuzlanır → paydalar Σ(n_s − d) gözlenenle birebir aynı.
- **Kesinlik notu (M3.6):** vekiller gözlenenden kestirilmiş modelden üretilir (parametrik bootstrap); gözlenen ile vekil tam değiştirilebilir değildir, test yalnız asimptotik
  olarak kesindir. Kalibrasyon bu yüzden ampirik ölçülür (§8.2).
- **B:** gerçek koşu **B = 999** (her null; md. 106b, §7.2). Kapı ve güç ölçümünde B = 99 (§7.2, §8.2, §8.3).
- **Tohum:** `numpy.random.default_rng([20261208, 31, kol, s])` (kol ∈ {1 ana, 2 iskelet, 3 dişli, 4 ham, 5 nakarat çıkarılmış, 6 kafiye kolu — Kart 6 (a) K6′ ayet son sözcükleri çıkarılmış ya da (b) K6 fâsıla korumalı, 7 liste çıkarılmış};
  s = sûre no 1..114; hiçbir bileşen 0 değil — numpy `SeedSequence` sondaki sıfırları yok sayar). **Ö-3 (sürüm 3):** betikte son bileşen `t3_test(…, parca_no)` ile verilir;
  Kur'an kipi (sürüm 4) eşiği geçen sûrelerin **sûre numaralarını** geçirir. `parca_no` verilmezse son bileşen eşiği geçen parçalar arasındaki sıra j + 1'dir (yalnız sentetik kip). Bir sûrenin B vekili bu tek akıştan, 250'lik partilerle üretilir.
  Markov tohumu sürüm 1 ile aynıdır (sözcük null'u ayrı akış kullanır, §6.3). `PYTHONHASHSEED=0`. Gerçek kip iki null'un bütün tohumlarının tekilliğini assert eder (K-3 `TohumKaydi` emsali; sürüm 3'te).
  **Kesimli kollar (K5, K7; sürüm 3.3, denetçi rapor 4 Z-1):** tohum beş bileşenli — Markov `[20261208, 31, kol, s, k]`, sözcük `[20261208, 32, kol, s, k]`, k = sûre s içindeki
  kesimin mushaf sırasıyla numarası (1, 2, …); kesimsiz kollarda (ana, K1–K3, K6′ / K6) dört bileşen kalır. Betiğin `parca_no` kuralı sürüm 4'te (s, k) çiftine genişletilir
  (tekillik çift üzerinden); sürüm 3.3 betiği değişmedi (§9.2 ortak kural 6).
- Sentetik kip tohumları: metin `[20261208, 90, dil]`, gömme `[.., 91, dil, şema+1, ρ·1000+1, i+1 (, atlama)]`, parça boyu `[.., 92, dil, i+1]`,
  Markov vekili `[.., 93, dil, şema+1, ρ·1000+1, i+1 (, atlama), j+1]`, **sözcük vekili `[.., 95, dil, şema+1, ρ·1000+1, i+1 (, atlama), j+1]`** (sürüm 2); `S2_ELS_atlama` şema no 5.
  Kapı ve güç koşuları için kök bileşen **94** (matematikçinin 777 kökünden bağımsız; Ek B.4); alt bileşenleri §8.2 ve §8.3'te.

### 6.3 İkinci null: sûre içi, komşu sınıf korumalı sözcük karıştırma vekili (md. 106a, md. 109; tanım sürüm 2, seçenek (b) sürüm 3; sonuç görülmeden)
- **Karıştırma birimi: rasm-2 token** — ana akışın `aile3_taban.rasm2_tokenlar` tokenları (§3.1; md. 83, 83a, 83b, 86, 90). Token = akışta iki boşluk sembolü arasındaki harf
  dizisi. Bitişik yazılan önekler (و، ف، ب، ل، ال) ve ekli zamirler token'ın içindedir (ör. 33:35'te وَٱلْمُسْلِمَٰتِ tek token); md. 83b gereği بعدما tek token. **Token içi harf sırası korunur.**
  Morfoloji segmenti düzeyi (önekler ayrı birim) önerilmez ve kartta seçenek değildir: segment sınırları rasm-2 akışında yoktur, `veri/morph.txt` hattını harf akışına bağlar.
  **Birim sabit öneri olarak gitti ve itiraz edilmedi (md. 109: "Birim: rasm-2 token (sabit öneri, itiraz edilmedi)").**
- **Kapsam ve kip — KARAR md. 109 (AÇIK-10, Kart 10; kullanıcı: "(b) Komşu tür korunarak"):** her sûrenin tokenları yalnız kendi sûresi içinde, **komşu sınıf çiftlerinin
  sayıları korunarak** karıştırılır (tanım, algoritma, kesinlik aşağıda "Komşu sınıf korumalı karıştırma" alt bölümünde; bağlayıcı tanım odur). Sûreler arası token geçişi yoktur.
  Betik sabiti `KARAR_KARISTIRMA = "komsu_sinif"`; kapı, güç ve Kur'an kipi yalnız bu kiple koşulur. Seçilmedi (md. 109): "(a) sûre içi serbest", "(c) sûre içi, ayet son sözcüğü
  yerinde". Kart dışı kalan "ayet içi" ana null olarak açılmadı (K6'nın sözcük tarafında daraltılmış biçimiyle önerilir, §9.2). Betikte "serbest" yol yalnız sürüm 2 duman
  çıktılarının bayt eşit yeniden üretimi için kalır (komut satırı varsayılanı bu yüzden değişmedi; §16.2). Aşağıdaki "Parçalar", "Harfsiz tokenlar", "İstatistik", "B ve tohum"
  maddeleri seçilen kip için aynen geçerlidir; "Vekil (serbest)", "Kesinlik (serbest)" ve "Neyi taşır (serbest)" maddeleri seçilmeyen (a)'nın tanımıdır, karşılaştırma için kalır.
- **Parçalar ve sınırlar:** parça = sûre; eşik ≥ 101 harf (104 sûre; §4, md. 106b) — Markov null'uyla aynı parça kümesi ve aynı c_d paydaları. 1:1 besmelesi sûre 1'in tokenlarıdır;
  öteki sûre başı besmeleleri akışta yoktur (§4). Hurûf-u mukattaa tokenları (ör. الٓمٓ) sıradan token gibi karıştırılır. Ayet sınırı akışta sembol değildir; "sûre içi serbest"te karıştırmada rol oynamaz.
- **Harfsiz tokenlar:** akışta harf taşımayan token varsa permütasyona girer; düzgün permütasyonda yerleri harf akışının dağılımını değiştirmez (harfli tokenların göreli sırası
  yine düzgün permütasyondur). Betik bunu öz-sınamada boş token'la sınar (§16.2). md. 71d gereği ana akışta harfsiz token yoktur (atılır); kural sağlamlık içindir (Ö-4).
- **Vekil (serbest; seçilmedi, md. 109):** sûre s'nin m_s tokenı için π ~ düzgün permütasyon (numpy `Generator.permutation(m_s)`); vekil harf akışı = tokenların π sırasıyla birleştirilmesi, boşluklar atılır.
  Harf çok-kümesi, harf sayısı n_s ve token çok-kümesi gözlenenle **birebir aynıdır**; c_d paydaları Σ(n_s − d) gözlenenle aynıdır. (Bu üç eşitlik seçilen komşu sınıf kipinde de aynen tutar.)
- **İstatistik:** aynı T3 (d ≥ 1, P = 2..25, DMAX 100, yerel taban ±3; §5.1) ve aynı gözlenen c_d. z_P bu null'un **kendi** B vekili + gözlenenle simetrik standartlaştırılır;
  S_S = max_P |z_P^S|; p_S = (r_S + 1)/(B + 1), eşitlik gözlenen aleyhine (§5.2 madde 2). P*_S karar şartına girer (md. 108: P*_M ile aynı ya da katı; §6.4).
- **B ve tohum:** gerçek koşu B = 999 (Markov null'uyla aynı). Tohum `numpy.random.default_rng([20261208, 32, kol, s])` (kol numaraları §6.2; s = sûre no 1..114, betikte
  `parca_no` ile geçirilir (Ö-3; §6.2); Markov akışı 31 ile çakışmaz; hiçbir bileşen 0 değil); sûrenin B permütasyonu bu tek akıştan sırayla çekilir. Sentetik kip `[.., 95, …]` (§6.2); kapı / güç kök 94 alt bileşenleri (§8.2, §8.3).
- **Kesinlik (serbest; seçilmedi, md. 109 — seçilen kipin kesinliği aşağıda):** Markov null'undan farklı olarak bu null bir **permütasyon testidir**: H0_S ("sûre içinde token sırası değiştirilebilir") altında gözlenen ve vekiller tam
  değiştirilebilir; simetrik standartlaştırma bunu bozmaz → p_S H0_S altında sonlu B'de de geçerlidir. Bu, H0_S'nin doğal dil için doğru olduğu anlamına gelmez (aşağıda).
- **Neyi taşır / neyi taşımaz (serbest; seçilmedi, md. 109).** Taşır: sözcük içi bütün yapı (kök-kalıp şablonu, önek / sonek; md. 106a'nın amacı; 33:35'teki her sözcüğün kendi ال'si ve kendi
  soneki), sûre başına harf ve sözcük sıklığı (sûreler arası heterojenlik; §6.1 bilinen sınır 2), sözcük boy dağılımı. Taşımaz: sözcükler arası bağımlılık (sıfat / isim uyumu;
  33:35'te **komşu sözcüklerin aynı ال ve aynı sonla dizilmesi** — sürüm 2'deki "33:35 türü biçimbilim taşınır" cümlesi bu yüzden yarım doğruydu (matematikçi kartı 3 S1.5);
  tamlama, "inna'llâha …" türü kalıp ifadeler, nakarat ayetlerinin iç sözcük sırası), ayet sonu kafiyesinin konumu (fâsıla; 91:1–3 türü), liste ayetlerinin paralel dizimi.
- **Öngörü (sonuç görülmeden; ölçülmedi; tasarımdan çıkarım + M1'de zaten görülmüş sentetik çıktıların ayrıştırması):** (1) Sözcükler arası doğal düzen sözcük boyunun birkaç katı
  gecikmede c_d'ye girer; (a)'nın vekilinde yoktur → sözcük null'u tek başına doğal dilde liberal olabilir. (2) Sentetik D3b'nin uyum mekanizması (izleyen sözcük `AL` önekini ve
  aynı soneki alır) tam olarak sözcükler arası bağımlılıktır; Markov-2 de taşımaz. Matematikçi (kart 3, S1.4) M1 çıktılarından (`d3.json`, `d3b.json`; yeni koşu değil) D3b − D3
  farkını ayrıştırdı: uyum payı d = 5, 6, 7, 8'de gözlenen c_d'yi Markov vekil ortalamasının +18,2 / +31,1 / +18,6 / +11,5 SS üstüne çıkarır; (a)'nın sözcük vekili bu komşuluğu
  da yok eder → (a) seçilseydi kapının D3b'de, D3c'de (uyum 0,5) ve md. 107'nin 8. koşulunda düşmesi büyük olasılıkla beklenirdi (kesişimin biçimi bunu değiştirmez: uyum tümseği
  iki null'a aynı yerde görünür). **md. 109 ile seçilen komşu sınıf kipinde öngörü (matematikçi kart 4 S2.3, S4-1; ölçülmedi):** D3b'de (i) geçer, (iii) büyük olasılıkla düşer;
  D3c ve 8. koşulda (iii) düşer, (i) sınırda; kesişim yanlış alarmı ≈ 0,06–0,07. Kapı yine de karar verir; düşerse tasarım donmaz, kullanıcıya dönülür (md. 106a, md. 109).
  (3) Fâsıla (91:1–3) ve nakarat iki null'u da yükseltebilir (komşu sınıf kipi ayet sonlarını yerinde tutmaz; md. 109'da "ayet son sözcüğü yerinde" seçilmedi) → ikisinin de
  ortak kör noktasıdır; ayırma işi K5 / K6'dır (AÇIK-4, Kart 6).

#### Komşu sınıf korumalı karıştırma — SEÇİLDİ (md. 109; tanım sürüm 3, düzeltmeler sürüm 3.1; sonuç görülmeden; matematikçi kartı 3 S4-1) — bağlayıcı tanım
- **Amaç:** sözcükler arası yazılı uyumun (komşu sözcüklerde aynı ال, aynı son harf) vekile taşınması; serbest karıştırmanın kesinliği korunarak.
- **Sınıf (önceden donmuş, yalnız token'ın kendi harflerinden, morfolojisiz):** sınıf = (ال_var, son_harf). **ال_var** ⇔ token ا ل ile başlar **ya da** tek harflik bir önek
  (و، ف، ب، ل) + ا ل ile başlar. **son_harf** = token'ın son harfi (28 rasm-2 harfinden biri). Harfsiz token ayrı sınıf (ana akışta yoktur; Ö-4). En çok 2 × 28 + 1 = 57 sınıf.
  Betik `token_sinifi` (kod: ال_var · 64 + son harf; harfsiz −1). Harf indisleri: Kur'an kipinde (sürüm 4) `aile3_taban` rasm-2 tip listesinden karakterle (ا، ل، و، ف، ب) kurulur;
  sentetik kipte `mt_sentetik.py` satır 48'deki indisler (0 ا, 1 ل, 2 و, 8 ب, 9 ف; D1 / D2'nin soyut harflerinde aynı indisler). **İskelet kolunda (K1) ve 8. kapı koşulunda** aynı kural
  kolun kendi sembolleriyle: ال = (A, L) iskelet sınıfları; önek kümesi و، ف، ب، ل'nin iskelet sınıfları (W, F, B, L) — iskelette F ve B başka harfleri de kapsar (bilinen genişleme).
- **Bilinen sınırlar (kriptolog + matematikçi):** كال ve لِلْ… (ل + ال → لل) biçimleri ال sayılmaz; iki harflik soneklerin ilk harfi (ـون / ـين'deki و / ي) sınıfta yoktur ve
  sınıf sözcük boyuna kördür → D3b'nin uyumunun ≈ %85–90'ını taşır, tamamını değil (aritmetik, ölçülmedi; matematikçi kart 4 S2). وال / بال sınıftadır (ال_var = 1); bir harflik
  önek kayması token'ın içinde taşınır (sürüm 3'teki "kayma sınıfta yok" ifadesi yanlıştı; sürüm 3.1). Kapı karar verir.
- **H0_S(b):** her sûrede token dizisi, **ilk sınıfı ve komşu sınıf çiftlerinin sayıları gözlenenle aynı olan** bütün dizilişler arasında değiştirilebilirdir (her biri eşit olası).
  (Komşu çift sayımları ve ilk sınıf, son sınıfı da belirler.) (a)'nın H0_S'sinden dardır (daha az şeyi "rastlantı" sayar).
- **Algoritma (her vekil; betik `komsu_sinif_sirasi`, `token_permutasyonu`):** (1) Sınıf dizisinden çoklu yönlü çizge: her komşu sınıf çifti bir kenar örneği. (2) Son sınıfa
  yönelik **düzgün rastgele son çıkış ağacı**: Wilson algoritması (döngüsü silinen rastgele yürüyüş; her düğümde o düğümün çıkış kenarı örnekleri arasından düzgün seçim); düğümler
  artan sınıf koduyla işlenir. (3) Her düğümün öteki çıkış kenarları düzgün rastgele sıralanır (`Generator.permutation`), ağaç kenarı en sona; son sınıfın bütün çıkış kenarları
  düzgün sıralanır. (4) İlk sınıftan başlanıp her düğümde sıradaki kenardan yürünür → yeni sınıf dizisi (Euler yolu). (5) Her sınıfın tokenları (artan sınıf koduyla) düzgün
  permüte edilir ve yeni dizide o sınıfın yerlerine sırayla konur. (6) Harfler birleştirilir; token içi harf sırası korunur. Kaynak: Altschul ve Erickson 1985; Kandel ve ark. 1996;
  Jiang ve ark. 2008 (uShuffle).
- **Kesinlik:** etiketli Euler yolları ile (son çıkış ağacı, kenar sıraları) çiftleri birebirdir (BEST teoremi); Wilson algoritması etiketli ağaçlar arasında düzgündür; aynı sınıf
  dizisine düşen etiketli yol sayısı Π (çift çokluğu)! ile sabittir → (2)–(4) koşullu küme üzerinde düzgün sınıf dizisi, (5) sınıf içi düzgün → vekil, gözlenenin **T(x) düzey
  kümesi Ω(x)** üzerinde düzgündür (T(x) = token çok-kümesi, ilk sınıf, komşu sınıf çift sayımları; Ω(x) = {y : T(y) = T(x)}). H0_S(b) altında x de Ω(x) üzerinde koşullu
  düzgündür → (x, v₁, …, v_B) Ω(x)'e koşullu i.i.d. → değiştirilebilir; simetrik standartlaştırma bunu bozmaz, p_S sonlu B'de geçerlidir (matematikçi kart 4 S1.2). Sürüm 3'teki
  "yörüngesinde" ifadesi düzeltildi: komşu çift sayımlarını koruyan dizilişler bir grubun yörüngesi değildir; sonuç değişmez.
  Öz-sınama (§16.2): 8 tokenlık bir dizide geçerli 432 dizilişin hepsi görüldü, geçersiz diziliş 0, 30 000 çekilişte ki-kare p = 0,0156 (önceden konan eşik 0,001); sürüm 3.1'de
  aynı dizide dört ek tohumla p 0,40 / 0,93 / 0,34 / 0,83 (denetçi Ö-1). Bağımsız sınamalar: denetçi (rapor 3 §4; altı dizi kaba kuvvetle, 2000 rastgele girdide 0 uyumsuzluk) ve
  matematikçi (kart 4 S1.3; 9 token, p = 0,19).
- **Tohum:** serbest kiple aynı akış ve aynı şema (`[20261208, 32, kol, s]`; sentetik 95; kapı alt 4; güç alt 15). Çekiliş sırası betikteki sıradır (Wilson → kenar sıraları →
  sınıf içi permütasyonlar) ve değiştirilmez; dondurmada betik SHA'sıyla donar.
- **Taşır / taşımaz:** Taşır: serbest kipin taşıdıkları + komşu tokenlarda ال–ال ve son harf–son harf birlikteliği (D3b uyumunun ve 33:35 dizilişinin yazılı izi; sınıf sayısı kadar).
  Taşımaz: sınıfa girmeyen uyum (yukarıdaki sınırlar), komşu olmayan sözcükler arası bağımlılık, tamlama / kalıp ifadelerin sözcük kimliği, fâsıla konumu, nakarat.
- **Bedel (öngörü, ölçülmedi):** vekil gözlenene serbest kiptekinden çok benzer → güç düşebilir; şifre izi sözcükler arası harf çiftlerinden geldiği ve karıştırma bunları yine bozduğu için
  kaybın küçük olması beklenir (§8.3 ölçer). "Sûre içi" lafzına ek kısıt (md. 106a); kullanıcı md. 109'da bu kısıtı seçti.
- **Maliyet:** karıştırma fonksiyonu 6000 tokenlık bir dizide vekil başına ≈ 4,5 ms (yalnız fonksiyon süresi; T3 koşusu değil). Bütün tekrar daha yavaştır (sentetik metin ≈ 10 kat
  token taşır): denetçi duman ölçümü (rapor 3 §4; D2, ρ = 0, R = 2, B = 99, `--kenar-sabit`, metin üretimi dahil, 2 çekirdekli makine) sözcük null'u serbest ≈ 2,7 sn / tekrar,
  komşu sınıf ≈ 10,2 sn; iki null komşu sınıf ≈ 15,9 sn (serbestte ≈ 10,3) → kapı 8 × 500 tekrar (a) ≈ 11 saat, (b) **≈ 18 saat (≈ 1,5 kat)**. Sürüm 3'teki "(a) ile aynı
  mertebede" yanlıştı (Z-1).
- **Sentetik kenar tokenları (S4-3; seçilen kipte, V-6 ile onaya):** sentetik parçalar harf konumundan kesildiği için ilk / son token yarım olabilir; kapı ve güç koşularında
  parçanın **ilk ve son tokenı yerinde sabit** kalır, karıştırma iç tokenlarda yapılır (betik `--kenar-sabit`; (b)'de iç tokenların komşu çiftleri korunur, kenar–iç çiftleri de
  korunur çünkü iç dizinin ilk ve son sınıfı korunur). Kur'an kipinde kullanılmaz (sûre tokenları bütün).

### 6.4 Kesişim kuralı (md. 106a; α ve B ilişkisi)
- **Karar (md. 106a + md. 108):** "desteklendi" ⇔ **q · (r_M + 1) ≤ B_M + 1 ve q · (r_S + 1) ≤ B_S + 1 ve (P*_M mod P*_S = 0 ya da P*_S mod P*_M = 0)**. Kesir kuralı her null'da ayrı, aynı q ile (md. 106b: q = 20,
  α_T3 = 0,05). B_M = B_S = 999 → r_M ≤ 49 ve r_S ≤ 49. Kapı / güç B = 99 → her ikisinde r ≤ 4 (ulaşılabilir boyut α* = 5/100 = 0,05; §7.2). Betik `karar_kesisim`.
- **α bölünmez:** kesişim–birleşim testidir (H0 = H0_M ∪ H0_S; ret ancak ikisi de reddedince). H0_M doğruysa ret olasılığı ≤ P(p_M ≤ α_T3) ≤ α_T3; H0_S doğruysa
  ≤ P(p_S ≤ α_T3) ≤ α_T3 → boyut ≤ α_T3. Düzeltme gerekmez, ek test sayılmaz (§2); iki p'nin bağımsızlığı gerekmez (aynı gözlenen c_d'yi kullanırlar). Sınır, her null'un
  kendi H0'ı altındaki geçerliliğine dayanır: Markov null'u yaklaşık (parametrik bootstrap, §6.2), sözcük null'u kesin (permütasyon, §6.3). Doğal metin iki H0'ı da sağlamayabilir;
  asıl kalibrasyon kanıtı kapıdır (§8.2).
- **Tek p:** p_∩ = max(p_M, p_S) raporlanır. md. 108 kuralında karar "p_∩ ≤ α_T3 **ve** P*'lar aynı ya da katı"dır (p_∩ ≤ α_T3 tek başına yetmez). Etki: S_M, S_S, P*_M, P*_S ve z işaretleri.
- **Tek null sonuçları:** yalnız bir null'da p ≤ α_T3 hüküm değildir, etiket doğurmaz; betimleme başlığında "Markov-2 vekiline göre …" / "sözcük karıştırmaya göre …" diye raporlanır.
  İki null'da p ≤ α_T3 olup P*'lar aynı ya da katı değilse hüküm "desteklenmedi"dir (md. 108); betimlemede "iki karşılaştırmada ayırt edildi, en belirgin periyotlar ilişkisiz" diye yazılır, etiket doğurmaz.
- **Kesişimin biçimi — KARAR md. 108 (AÇIK-11, Kart 11; kullanıcı: "(c) Aynı ya da katı periyot"):** "iki p + aynı ya da katı P*" (biri ötekini böler; P*_M = P*_S dahil).
  Betik sabiti `KARAR_KESISIM = "kat_P"` (`karar_kesisim(…, "kat_P")`); kapı, güç ve Kur'an kipi yalnız bu biçimle koşulur. Seçilmedi (md. 108): "yalnız iki p" (md. 106a lafzı),
  "iki p + aynı P*". Betikte öteki iki biçim yalnız yeniden üretim ve öz-sınama için kalır. Ek şart ret bölgesini yalnız daraltır → boyut ≤ α_T3 korunur (iki H0'dan biri doğruysa), güç düşebilir. Karşılaştırma için (yapısal aritmetik): P = 2..25'ten
  **birbirinden bağımsız ve düzgün dağılan** iki P'nin aynı olma olasılığı 0,042, aynı ya da katı olma olasılığı 0,174 (Ö-5). Aynı gözlenen c_d'den çıkan P*_M ve P*_S bağımsız ve
  düzgün değildir (null altında P* küçük periyotlara çekilir, §6.1; P ile 2P ortak terim taşır) → gerçek çakışma oranı farklıdır; 0,174 bir yanlış alarm koruma oranı olarak
  okunmaz (matematikçi kart 3 S3). "Katı" ilişkisi geçişli değildir: 7'nin katları 14 ve 21 birbirinin katı değildir (Z-1). Ek şart iki karşılaştırmanın **ortak** kör noktasını
  (uyum, kafiye, nakarat) ayırmaz: orada P*'lar zaten aynı yere düşer. md. 108 kaydındaki sınırlar (kartta söylendi): yanlış alarm ≤ 0,05 yalnız iki karşılaştırmadan biri doğruysa;
  ek şart ortak kör noktaları ayırmaz; 14 / 21 gibi birbirinin katı olmayan iki katı kaçırabilir. Eşitlik durumunda P* = en küçük argmax (numpy `argmax`; betik `_ozet`).
- **Boyut güvencesinin koşulu (matematikçi S1.2, S4-4):** "≤ α_T3" yalnız H0_M ya da H0_S'den **biri doğruysa** geçerlidir. Arapça için ikisi de büyük olasılıkla yanlıştır
  (H0_M'yi biçimbilim, H0_S'yi sözcükler arası bağımlılık bozar); ikisi birlikte yanılırsa sınır yoktur, yalnız sentetik kapı sınar. Bu koşul §10 sonuç cümlesinin yanında basılır.

## §7 p, eşik ve karar

### 7.1 Eşik
- Aşama 1 ailesi α = 0,05 (md. 58b, md. 106b); aile tek test içerir → **α_T3 = 0,05, q = 20**. Seçilmedi (md. 106b): "α harcama" (q = 40), "payda = program" (q = 180).
- Karar tam sayı aritmetiğiyle, **her null'da ayrı**: p ≤ α_T3 ⇔ **(r + 1) · q ≤ B + 1** (betik `karar(r, B, q)`; M4); hüküm iki null'un kesişimi + aynı ya da katı P* (§6.4; md. 108; betik `karar_kesisim(…, "kat_P")`).
  Tek yönlü (üst uç). Etki: S_M, S_S, P*_M, P*_S, z işaretleri, gözlenenin iki vekil dağılımındaki yüzdeliği; "anlamlı" kelimesi tek başına kullanılmaz.

### 7.2 B, q ve karar eşiği (p tabanı 1/(B + 1))
| Koşu | α_T3 | q | B (her null) | Karar (her null'da r ≤) | Ulaşılabilir boyut (her null) |
|---|---|---|---|---|---|
| Gerçek koşu | 0,05 | 20 | 999 | 49 | 0,05 |
| Kapı / güç (B_güç) | 0,05 | 20 | 99 | 4 | 0,05 |
Kesişimin boyutu ≤ 0,05 (§6.4). B_güç = 99'da ulaşılabilir boyut gerçek koşununkiyle aynıdır; B_güç gücü yine **tutucu kestirimdir** (B = 99'da p'nin ve standartlaştırmanın
Monte Carlo gürültüsü gücü düşürür; M4) ve böyle raporlanır.
Program (md. 106b; bilgi için): Aşama 2 ailesi (T15, T7; §10.1'e göre betimleme olabilir) · ELS ailesi (md. 71e; kendi sıkı ön-kaydı) · Aşama 3 ailesi (T5, T2-IC, T1, T12, T4;
**T4 tek test sayılır**, md. 78: "T4 test olarak Aşama 3'e"; T4h / T4s'in ikiye ayrılması o ailenin kendi ön-kaydında). Her ailenin α'sı 0,05 ve aile içi bölüşümü kendi ön-kaydında;
bir ailenin kullanılmayan α'sı başka aileye geçmez.
Not: Aşama 0 güçleri B = 19, α = 0,05, D_MIN = 1, tek metinde ve **tek null** (Markov-2) ile ölçüldü; iki null tasarımına taşınamaz → §8.3.

### 7.3 Hüküm hücreleri
- Tek hücre (ana kol, iki null kesişimi).
- "Koşulamadı": ana akış SHA'sı tutmazsa, eşiği geçen sûre yoksa ya da herhangi bir null'da ss_P = 0 (ya da sonlu olmayan bir standartlaştırma değeri) olan bir P çıkarsa —
  hüküm yazılmaz. **Betik (sürüm 3, Z-3):** o null'un özeti `kosulamadi: True` ve p = r = None; `karar_null` / `karar_kesisim` **None** döner (ne "desteklendi" ne "desteklenmedi");
  sürüm 2'deki NaN → r = 0 → "desteklendi" yolu kapandı. **Sürüm 3.1 (Z-4):** ss_P = 0 ayrıca **tam eşitlikle** denetlenir (bir P sütununun bütün satırları birebir aynıysa
  koşulamadı; `np.ptp(Am, 0) == 0`), çünkü matematiksel olarak sabit bir sütunun ss'si kayan noktada çoğu zaman tam 0 çıkmaz (≈ 10⁻¹⁷). Gerçek koşuda kesişim None ise hüküm hücresine "koşulamadı" yazılır ve kullanıcıya dönülür. Kapıdaki kural §8.2'de.

## §8 Kalibrasyon kapısı, güç eşiği, güç cümlesi

### 8.1 Güç eşiği (denetim N5, D-8; matematikçi M6)
**Köken etiketi:** 0,80 değeri Aşama 0 güç tablosu görüldükten **sonra** seçildi (md. 78: "aranırken bulundu"). Burada yalnız §8.3 ölçümüne göre önceden konuyor.
Bir şema × oran hücresi için "**T3'ün null sonucu bunu dışlar**" denebilmesi için: §8.3 ölçümünde, seçilen tasarımla (birim, eşik, D_MIN = 1, iki null, kesişim biçimi
`kat_P` (md. 108), karıştırma kipi `komsu_sinif` (md. 109), α_T3 = 0,05, B_güç = 99), **kesişim kararının** gücü için, **güç dillerinin
hepsinde** (D1, D2, D3) güç için **tek yönlü %95 Clopper–Pearson alt sınırı ≥ 0,80**; R = 200 → **≥ 170 / 200 başarı** (170 / 200'ün alt sınırı 0,802; 169 / 200'ün 0,797).
Biri tutmazsa hücre "bilgisiz". B_güç < gerçek koşu B'si olduğundan ölçülen güç **tutucu kestirimdir** (§7.2) ve böyle raporlanır. Her null'un tek başına gücü betimlemedir.
md. 106c gereği bu kural güç cümlesini değiştirmez; §8.5 tablosunu ve §8.4 çelişki notunu doldurur.
Bu kural §8.3 çıktısı görüldükten sonra değiştirilemez (değişirse sapma, §14).

### 8.2 Kalibrasyon kapısı (önceden; md. 106a ile iki null kesişimi için yeniden yazıldı, md. 107 ile 8. koşul, md. 108 / 109 ile biçim ve kip; sonuç görülmeden, kapı koşusu yapılmadan)
**Ne sınanır:** §6.4 kesişim kararı, `kat_P` biçimiyle (md. 108) ve `komsu_sinif` karıştırma kipiyle (md. 109); D_MIN = 1, q = 20. Tek null'ların kalibrasyonu kapı kararına
girmez, betimleme olarak raporlanır (Markov null'unun D3 / D3b'de tek başına yanılması md. 106a'nın gerekçesidir ve beklenir). **Kapı bağlayıcıdır.** AÇIK-10 (md. 109) ve
AÇIK-11 (md. 108) seçildi; kapı yalnız bu kip ve biçimle koşulur (betik sabitleri `KARAR_KARISTIRMA`, `KARAR_KESISIM`; sürüm 4 kapı kodu bunları komut satırından değil sabitten alır).
**Kapı 8 koşuldur** (aşağıdaki tablo); başka koşul eklenmez.
**Kapı koşulları (hepsi sentetik; Kur'an'dan eğitilmez; parça boyları sentetik, V-4):**
| k | Koşul | Kaynak | Ne zaman |
|---|---|---|---|
| 1 | D1 | Aşama 0 (`aile3_t14_guc.D1`) | her zaman |
| 2 | D2 | Aşama 0 (`aile3_t14_guc.D2`) | her zaman |
| 3 | D3 | `mt_sentetik.py`, aynı parametreler, kök 94 | her zaman |
| 4 | D3b (sıfat uyumu) | `mt_sentetik.py`, kök 94 | her zaman |
| 5 | D3c | aşağıdaki tanım (sürüm 1.1) | her zaman |
| 6 | heterojen D2, γ = 0,15 | `het_metinler` | her zaman |
| 7 | heterojen D2, γ = 0,3 | `het_metinler` | her zaman |
| 8 | D3c iskelet izdüşümü | aşağıda (sürüm 3) | **her zaman (md. 107)** |

Sürüm 3.1'deki 9. satır (D3v) ana kapıdan çıktı: "ayet son sözcüğü yerinde" seçilmedi (md. 109). D3v yalnız Kart 6'da (b) (K6 sürüm 3.2 tanımı) seçilirse **K6'nın kendi kol kapısıdır** (aşağıda "K6 kol kapısı";
ana kapının koşulu değildir, düşerse yalnız K6 düşer). Kart 6 (a)'da (K6′) ve (c)'de kol kapısı yoktur: K6′ yeni null kullanmaz (§9.2 ortak kural 7).
**Sözcük null'u sentetik dillerde:** token = iki boşluk arası harf dizisi; sentetik parça başları / sonları harf konumundan kesildiği için ilk / son token yarım olabilir (yarım token
da token sayılır; Kur'an'da sûre tokenları bütündür). **Kenar tokenları (sürüm 3, matematikçi S4-3; V-6 ile onaya):** kapıda ve güç ölçümünde parçanın ilk ve son tokenı yerinde
sabit kalır (betik `--kenar-sabit`), karıştırma iç tokenlarda yapılır; böylece H0_S yarım token yüzünden bozulmaz. Ayetli kapsam gerekmez ("ayet son sözcüğü yerinde" seçilmedi, md. 109;
sürüm 3.1'deki ayetlendirme kuralı düştü).
**Komşu sınıf kipi (md. 109):** koşul kümesi ayetsiz 8 koşuldur; sınıf tanımı §6.3; sentetik harf indisleri `mt_sentetik.py` satır 48.
**D3c tanımı (sürüm 1.1; değişmedi):** D3 sınıfı, şu değişikliklerle — kök sayısı 2000; işlev sözcüğü oranı 0,25; KALIP ağırlıkları D3'teki sıranın tersi
(13 kalıp aynı, ağırlık listesi ters çevrilir, toplam 1'e normalize); ÖNEK = ("",0,40) ("AL",0,30) ("W",0,12) ("WAL",0,08) ("F",0,04) ("B",0,03) ("L",0,03);
SONEK = ("",0,45) ("WN",0,10) ("YN",0,10) ("H",0,08) ("A",0,07) ("HM",0,06) ("T",0,06) ("NA",0,04) ("K",0,02) ("WA",0,02); D3b'deki uyum mekanizması olasılık 0,5 ile.
**D3c uygulama kuralları (sürüm 1.1, matematikçi N2; değişmedi):** (1) **Dil örneği tohumu:** D3, D3b ve D3c'nin dil örneği (kök harf olasılıkları `kp`,
kök tablosu, 40 işlev sözcüğü) kök 94'ten kurulur: `default_rng([20261208, 94, dil_no, 1000])`, dil_no D3 = 3, D3b = 4, D3c = 5 (1000 metin / vekil tohumlarında kullanılmaz).
`mt_sentetik.py`'nin kök 777 tohumları ve `hash(kos)` tabanlı tohumu kapıda kullanılmaz. (2) **"Kök sayısı 2000":** kök tablosu ve Zipf ağırlığı `(i + 2,7)⁻¹` 2000 kök üzerinden;
öteki her şey (`kp` kuralı, işlev sözcükleri, `fw[0]`) D3 koduyla aynı. (3) **Uyum:** D3b kodu aynen (izleyen sözcük yalnız `AL` önekini ve aynı soneki alır; yeni kök, yeni kalıp), olasılık 0,5.
**D3c'nin bağımsızlık sınırı (Ö-6, N2):** D3c, D3 ile aynı üreteçten ve aynı 13 kalıp ailesindendir; önek / sonek envanteri de aynıdır. Bağımsızlığı ağırlık ve parametre
düzeyindedir, yapı düzeyinde değil (beklenen içerik sözcüğü boyu D3 5,51 → D3c 6,34 harf; matematikçi N2).
**D3c iskelet izdüşümü (k = 8; matematikçi N4; md. 107 ile her zaman; kesin tanım sürüm 3, sonuç görülmeden):** K1 kolunun iki null'unun kalibrasyonu. Kur'an metni okunmaz.
(1) **Metin:** k = 8'in kendi tohumuyla (`[.., 94, 8, 1, i+1]`, parça boyu `[.., 94, 8, 2, i+1]`) üretilen D3c metni (dil örneği D3c'ninki, `[.., 94, 5, 1000]`), 29 sembollü akış.
(2) **Sentetik harf → Arapça harf (sabit tablo):** indis 0–10 `mt_sentetik.py` satır 48'deki adlarla: 0 ا · 1 ل · 2 و · 3 ي · 4 م · 5 ن · 6 ه · 7 ت · 8 ب · 9 ف · 10 ك;
indis 11–27 `tablolar/aile3_donusum.json` `rasm2_alfabe` sırasında bu 11 harf çıkarıldıktan sonra kalan 17 harf, sırayla: ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ق.
(3) **Arapça harf → iskelet sınıfı:** aynı dosyanın `iskelet` alanı (md. 77a, konumlu 18 sınıf): `sabit` tablosu; `konuma_bagli` harfler (ن، ي، ق) token'ın son harfiyse
`sozcuk_sonu`, değilse `sozcuk_ici` (`sozcuk_sonu_tanimi`: rasm-2 token'ının son harfi). Token = iki boşluk arası; yarım son token'ın son harfi akışta göründüğü gibi "sözcük sonu"
sayılır. Boşluk 19. sembol. Eşleme D3c üretildikten sonra, token sınırları değişmeden uygulanır (konum token içi olduğundan izdüşüm ile karıştırmanın sırası sonucu değiştirmez).
(4) **Null'lar:** 19 sembollü Markov-2 (K1 ile aynı model kuralı; vekil tohumu alt 3) ve izdüşüm akışında aynı token sınırlarıyla komşu sınıf korumalı sözcük karıştırma (md. 109;
sınıf kolun kendi sembolleriyle, §6.3; vekil tohumu alt 4; kenar tokenları sabit); karar `kat_P` (md. 108).
**Öngörü (matematikçi kart 3 S1.4, kart 4 S2.3 / S4-1; ölçülmedi):** 8. koşul D3c'nin uyumunu taşır (ا ve ل iskelette ayrı sınıflardır, sonekler kısmen). Serbest karıştırmayla
büyük olasılıkla düşerdi; md. 109'un komşu sınıf kipinde (iii) büyük olasılıkla düşer, (i) sınırdadır. Düşerse md. 107'nin etiketi kalibrasyonu gösterilmemiş bir kola bağlanmış olur —
bu durum kapı raporunda kullanıcıya ayrıca yazılır.
**K6 kol kapısı — D3v (yalnız Kart 6'da (b) seçilirse; ana kapının koşulu değil; sürüm 3.2, kısa ayet rejimi sürüm 3.3):** D3c + ayet bölütleme (ayet harf boyu log-normal,
en az 8; **parça başına rejim** (sürüm 3.3, matematikçi kart 5 S1.5; sonuç görülmeden): 0,5 olasılıkla uzun ayet rejimi — medyan 60, log-SS 0,6 —, değilse kısa ayet rejimi —
medyan 25, log-SS 0,5; rejim, parçanın alt 5 akışından ilk çekiliştir) + parça başına bir kafiye soneki (WN ya da YN, 0,5 / 0,5) ayetin son sözcüğüne 0,8 olasılıkla eklenir.
Sınanan: K6'nın iki null'u (§9.2; ayet ayet, son 2 harfe bağlanan Markov-2 köprüsü; ayet içi komşu sınıf karıştırma + ayet son tokenı yerinde) `kat_P` kesişimiyle; R0 = 500, B = 99, ölçütler (i)–(iii) aynen; tohum `[.., 94, 9, alt, …]` (alt 1–4 yukarıdaki gibi, alt 5 ayet bölütleme).
Düşerse **yalnız K6 düşer** (tablo K5 + K7 ile kurulur, §9.2); ana kapı ve ana hüküm etkilenmez. Şansla düşme ≈ %1,1 (tek koşul).
**Kapı gücü göstermez (matematikçi kart 5 S1.2):** D3v boyutu (yanlış alarmı) sınar; K6'nın sözcük tarafı zaten kesindir. K6'nın neredeyse sıfır gücü (kısa ayetlerde vekil ≈
gözlenen) kapıda görünmez; kollar için güç ölçümü yapılmaz (§8.3).
**Kapı tohum şeması (sürüm 2; sonuç görülmeden):** `default_rng([20261208, 94, k, alt, …])`, k = koşul no (tablo), tekrar i = 0..R0−1, parça j:
alt 1 metin `[.., 94, k, 1, i+1]` · alt 2 parça boyu `[.., 94, k, 2, i+1]` · alt 3 Markov vekili `[.., 94, k, 3, i+1, j+1]` · alt 4 sözcük vekili `[.., 94, k, 4, i+1, j+1]` ·
alt 5 ayet bölütleme (yalnız ayetli koşullar) `[.., 94, k, 5, i+1]`. Dil örneği `[.., 94, dil_no, 1000]` (yukarıda; son bileşen 1000 alt 1–5 ile çakışmaz). k = 8 metni kendi
tohumuyla üretilen D3c metninin izdüşümüdür (dil örneği D3c'ninki, dil_no 5).
**Tekrar:** her koşulda **R0 = 500** null tekrar (ρ = 0), her null için **B = 99** (sıra testi B'den bağımsız düzgün; r ≤ 4 ⇔ p ≤ 0,05, α* = 0,05).
**Ölçütler (üçü de tutmalı; her koşulda):**
- **(i) Kesişim kararı sayımı ≤ 37 / 500.** α* = (r_maks + 1)/(B + 1) = 5/100 = 0,05 (ulaşılabilir boyut, Y-4); Bin(500; 0,05)'in %99 üst sayımı 37 (P(X > 37) = 0,0077).
  Kesişimin boyutu ≤ 0,05 olduğundan sınır tutucu yöndedir. (Sürüm 1.1'deki "α harcama" ≤ 18 ve "payda = program" ≤ 7 sınırları seçilmedi, md. 106b.)
- **(ii) p_∩ = max(p_M, p_S) ortalaması ≥ 0,468** (0,5 − 2,5 · 0,289 / √500; sürüm 1.1 eşiği). Null altında iki null'dan biri geçerliyse p_∩ o null'un p'sinden
  stokastik olarak büyüktür → E[p_∩] ≥ (B + 2)/(2(B + 1)) = 0,505 (B = 99). Ölçüt tek yönlüdür (liberalliği yakalar). **Okuma notu (denetçi rapor 2 §4):** max ile (ii) gevşektir;
  iki null birlikte liberal olsa bile ortalama 0,468'in üstünde kalabilir. Kesişimin liberalliğini fiilen ölçen ölçüt (i)'dir; (ii) kapı raporunda "tek null'dakinden zayıf" diye okunur.
- **(iii) Ortak yanlılık yok.** Her null X ∈ {M, S} ve her P için m_P^X = R0 tekrarda ortalama z_P^X; "yanlı" ⇔ |m_P^X| > **0,179** (= 4 / √500). **Kapı düşer ⇔ (md. 108
  biçimi) bir P'de Markov null'u yanlı ve P ile aynı ya da biri ötekinin katı olan bir P′'de sözcük null'u yanlı** (P = P′ dahil). Gerekçe: kesişim ancak iki null'un yanlılıkları
  karar kuralının birleştirebileceği yerde buluşursa liberal olur. Seçilmeyen biçimlerin (iii) tanımları ("yalnız iki p": herhangi P ve P′; "aynı P*": aynı P) düştü (md. 108).
  Yapısal not (aritmetik, sonuç görülmeden): `kat_P`'de küçük periyotlar çok periyotla ilişkilidir — P = 2, 2–25'te 12 periyotla (bütün çiftler), P = 3 sekiz periyotla ilişkili;
  Markov null'u P = 2–3'te yanlıysa (iii) "yalnız iki p" biçimine yaklaşır.
**Koşulamayan tekrarlar (sürüm 3, Z-3; §7.3):** bir tekrarda iki null'dan birinde ss_P = 0 / sonlu olmayan değer çıkarsa o tekrarın kesişim kararı None'dır: **red sayılmaz**, ayrıca
sayılır ve raporlanır. Ölçüt (i)'nin paydası R0 = 500 kalır (koşulamayan tekrar "red değil" sayıldığı için bu kapıyı kolaylaştırır) → bu yüzden **bir koşulda koşulamayan tekrar
sayısı > 5 (%1) ise o koşul düşmüş sayılır** (kullanıcıya dönülür). Ölçüt (ii) ve (iii) koşulabilen tekrarlar üzerinden hesaplanır (payda ve sayı yazılır). Beklenti: sentetik
parçalarda (≥ 101 harf, çok token) koşulamama olasılığı çok düşüktür (denetçi; ölçülmedi).
**Betimleme (kapı kararına girmez; aynı çıktı dosyasına yazılır):** her koşulda iki null'un ayrı ayrı p ≤ 0,05 sayısı, ortalama p'leri, m_P profilleri; P*_M = P*_S ve
kat oranları. Tek null sayımları yalnız bilgi içindir; "Markov tek başına geçti / düştü" kapı sonucu sayılmaz. **(iii) düşen koşulda ek betimleme (V-8 onaylanırsa; matematikçi
kart 4 S4-2):** aynı koşulun (i) kesişim oranı Clopper–Pearson %95 aralığıyla ve sözcük null'unun m_P profilinin M1 uyum profiliyle (Δz_P = ort z_P(D3b) − ort z_P(D3);
`matematikci_1_sentetik/d3.json`, `d3b.json`'dan sürüm 4'te, kapıdan önce hesaplanıp SHA'sıyla buraya yazılır) korelasyonu. Ölçütler ve eşikler değişmez.
**Kapı çıktısı alanları (denetçi rapor 3 Ö-3):** kapı çıktısı her koşulda `karistirma` ve `kenar_sabit` alanlarını **zorunlu** yazar (sürüm 4 kapı kodu); karıştırma kipi tohum
bileşeni değildir (yalnız biri seçilir), parmak izine (`KARISTIRMA`) girer.
**Ölçüt (iii) eşiği kapıdan önce açıkça onaya gider (denetçi rapor 3 §10; Kart 9 V-9; md. 109 kaydı):** 0,179 yanlış alarmı ≈ 0,001 kaydıran yanlılıkları da yakalar; md. 109 ile
komşu sınıf kipi seçildiği için kapının (iii)'te düşmesi büyük olasılıkla beklenir (matematikçi kart 4 S2.3; öngörü, ölçülmedi; kullanıcıya Kart 10'da söylendi). Eşik sonuç görülmeden kondu; kapıdan sonra gevşetilmesi sapmadır (§14).
**Şansla düşme:** doğru kalibre bir kesişimde koşul başına ≤ ≈ %1,1 ((i) ≤ 0,77 % — boyut 0,05'in altındaysa daha az; (ii) ≲ %0,2; (iii) ≲ %0,15) → kapı 8 koşul
(md. 107, md. 109): **≈ %8,7** (bağımsızlıkla, 1 − 0,9887⁸; birleşim sınırıyla %9,0; denetçi Ö-2, matematikçi S4-5). (iii)'ün koşul başı payı tek null'un şansla aşmasıdır
(matematikçi kart 3 S2: 24 P'de ≈ %0,15); `kat_P` ortak yanlılık şartı bunu yalnız azaltır. K6 kol kapısı ayrı sayılır (§9.2).
**Sürüm 1.1'den kalan, değişmeyen:** %99 üst sınır kuralı (7 koşulda %95 ile yalnız şansla en az bir düşme ≈ %30 olurdu), R0 = 500, D3c (matematikçinin Ek B.4 şartı:
kapı en az bir bağımsız şablon varyantıyla sınanır), ölçüt (ii) eşiği. Sürüm 1.1'in "seçilen D_MIN ile" ifadesi md. 106a ile "D_MIN = 1, iki null" oldu.
**Kapı düşerse:** tasarım donmaz; hangi koşul ve ölçütün düştüğü ve betimleme satırları yazılır, kullanıcıya dönülür (md. 72m emsali; md. 106a, md. 109). Yeni tohumla yeniden koşmak
**yasak** (çatal). Kapı sonucu görüldükten sonra karıştırma kipi (md. 109), kesişim biçimi (md. 108), koşul kümesi ya da ölçütler değiştirilirse sapmadır (§14).
**Sınır:** kapı yalnız sentetik dillere karşı kalibrasyon gösterir; Arapçaya karşı değil. Bu cümle §10 sonuç raporuna girer.
**Maliyet (kestirim):** işlerlik / süre dumanında (D2, R = 1, B = 49, metin üretimi dahil; §16.2) sözcük null'u ≈ 2,9 sn, Markov null'u ≈ 6,5 sn. Matematikçinin ölçtüğü Markov
hızıyla (≈ 6–8 sn / tekrar, B = 99) iki null ≈ 9–12 sn / tekrar (serbest kip). **Seçilen komşu sınıf kipinde (md. 109) süre ≈ 1,5 kat** (denetçi duman ölçümü, rapor 3 §4;
D2, B = 99: iki karşılaştırma ≈ 16 sn / tekrar, serbestte ≈ 10 sn) → **kapı 8 × 500 ≈ 18 saat** tek çekirdek (§6.3). Kart 6 (b) seçilirse K6 kol kapısı ≈ 2,5–3 saat ek (kestirim); (a) ve (c)'de ek kapı yok.
Sürüm 3'teki "Komşu sınıf kipi süreyi değiştirmez" yanlıştı (Z-1). Arka plan koşusu.

### 8.3 Güç ölçümü (yalnız sentetik; kapıdan SONRA, son istatistikle)
- Diller **D1, D2, D3** (kök 94). Şemalar: **S1 VIG blok** ve **S2 ELS aralık** (Aşama 0 tanımı: atlama = 1/ρ) × ρ ∈ {0,01; 0,05; 0,10; 0,25}; ayrıca
  **S2_ELS_atlama** (sürüm 1 tanımı, denetim B-4): round(ρN) harf, sabit **atlama a** aralıkla, uzunluğu (k − 1)·a + 1 olan bitişik pencerede düzgün rastgele harfle değişir
  (pencere başı düzgün rastgele; ρ·a ≤ 1 şart) — hücreler a = 20 × ρ ∈ {0,01; 0,025} ve a = 50 × ρ ∈ {0,005; 0,01} (hepsinde ρ·a < 1). Sürüm 1'deki ρ·a = 1 hücreleri
  (a = 20 × 0,05; a = 50 × 0,02) pencereyi bütün metne yayar ve Aşama 0 `S2_ELS_aralik` ile aynı dağılımdadır; bağımsız bilgi taşımadıkları için sürüm 1.1'de değiştirildi (Ö-3; sonuç görülmeden).
  S3, S4 yalnız ρ = 0,10'da doğrulama satırı.
- R = 200 (tek değer), **B_güç = 99** her null için (md. 106b; §7.2). Gerçek koşu B = 999; B_güç gücü tutucu kestirim olarak raporlanır.
- **Ölçülen güç kesişim kararının gücüdür** (`kat_P` biçimi, md. 108; `komsu_sinif` kipi, md. 109); her null'un tek başına gücü betimleme sütunudur. Kesişimin gücü iki null'un güçlerinin küçüğünü aşamaz.
- **Beklenen güç kaybı (matematikçi S4-2; öngörü, ölçülmedi):** sözcük içi harf çiftleri gözlenende ve sözcük vekilinde aynıdır; d = kP sözcük içinde kalıyorsa şifrenin o çiftlerdeki
  izi iki tarafta birlikte bulunur ve götürülür. Ortalama token ≈ 4–5 harfken d = 2'de çiftlerin kabaca yarısı, d = 4'te ≈ %15'i sözcük içidir → P = 2–4'te ikinci null'un gücü,
  dolayısıyla kesişimin gücü, Aşama 0 tek null güçlerinin altında beklenir. Sentetik kenar tokenları kapıdaki gibi sabit (S4-3).
- Tohum (sürüm 2): `[20261208, 94, k, alt, …]`, k güç dili (D1 = 1, D2 = 2, D3 = 3; §8.2 ile aynı numara), alt 11 metin `[.., 11, i+1]` · alt 12 parça boyu `[.., 12, i+1]` ·
  alt 13 gömme `[.., 13, şema+1, ρ·1000+1, i+1 (, atlama)]` · alt 14 Markov vekili `[.., 14, şema+1, ρ·1000+1, i+1 (, atlama), j+1]` · alt 15 sözcük vekili `[.., 15, …, j+1]` (kapının 1–5'iyle çakışmaz).
- Maliyet (B = 99): 3 dil × (8 + 4) hücre ≈ 36 hücre; iki null ile hücre başına ≈ 35–40 dk (sürüm 1.1 kestirimi 25 dk × ≈ 1,5) ≈ 21–24 saat tek çekirdek (kestirim, serbest kip);
  komşu sınıf kipinde (md. 109) sözcük null'u ≈ 1,5 kat yavaş olduğundan ≈ 30–36 saat (kestirim; denetçi duman oranıyla ölçeklendi, ölçülmedi).
- Açık sınır: sentetik parça boyları Kur'an sûre boylarının dağılımı değildir (V-4).

### 8.4 Güç cümlesi (md. 106c; kullanıcı: "(b) md. 78 cümlesi aynen")
Null sonucu raporunda kullanılacak güç cümlesi md. 78'deki kullanıcı onaylı cümledir, **aynen** (KARARLAR md. 78'den kopya):
> "T3'ün null sonucu yalnız ≥ %5 bitişik periyodik blok (periyot ≤ 25) ve atlama ≤ 25 olan ≥ %10 eşit aralıklı gömmeyi dışlar (sentetik güç; dil-eşli yük denenmedi)."

**Çelişki notu (md. 106c; denetim D-1; cümlenin hemen altında durur, sonuç raporunda da aynı yerde basılır):** Bu cümle eldeki sentetik güç kanıtıyla çelişir.
(1) %5 blokta güç D1'de **0,525** (< 0,80 eşiği; Aşama 0: öz-vekil, B = 19, D_MIN = 1, tek metin; D2'de 1,00). (2) Eşit aralıklı gömmede atlama = 1 / oran olduğundan
"≥ %10" zaten "atlama ≤ 10" demektir; atlama 20'de (%5) güç D1 **0,25** / D2 **0,675** — "atlama ≤ 25" ≥ %10 oranla desteklenmez, kanıt "atlama ≤ 10"dur. (3) "Bitişik"
sözcüğü havuzlu c_d'de karşılık bulmaz: havuzlu c_d aynı periyotlu blokların toplam oranını ölçer, bitişikliğini değil (M3.2). (4) Bu kanıt **tek null** (Markov-2) içindir;
md. 106a ile karar iki null'un kesişimidir ve kesişimin gücü iki null'un güçlerinin küçüğünü aşamaz — cümle iki null tasarımında henüz hiç sınanmadı.
§8.3 ölçümü gelince bu notun altına, §8.1 kuralıyla, ölçülen hücreler eklenir; **cümle değişmez**. Kanıt tabloları cümlenin yanında verilir: §8.3 güç tablosu (ölçülünce) ve §8.5.
Seçilmedi (md. 106c): "kanıta uygun cümle" (metni sürüm 1.1 §8.4'te, git `fb35a106`), "cümle yok, yalnız tablo".

### 8.5 Null sonucu neyi dışlar / neyi dışlamaz (md. 106c gereği §8.4 cümlesinin yanında verilir; Aşama 0 tek null kanıtı, §8.3 ile kesinleşir)
| Gizleme biçimi | T3 null sonucu dışlar mı | Dayanak (sentetik, öz-vekil, Aşama 0) |
|---|---|---|
| Aynı periyotlu (≤ 25) blok şifre, toplam ≥ %10 | **evet** (bugünkü kanıt) | S1 %10: 1,00 / 1,00 |
| Aynı, toplam %5 | **bilgisiz** (D1 0,525 < 0,80) | S1 %5: 0,525 / 1,00 |
| Aynı, ≤ %1 | hayır | S1 %1: 0,025 / 0,025 |
| Farklı sûrelerde farklı periyotlar | hayır (sinyal seyrelir; denenmedi) | M3.2 |
| Periyot > 25 olan blok şifre | hayır (P aralığı dışında) | yapı gereği |
| Eşit aralıklı gömme, atlama ≤ 10 (ρ ≥ %10) | **evet** (bugünkü kanıt) | S2 %10: 1,00 / 1,00 |
| Eşit aralıklı gömme, atlama 11–25 | **bilgisiz** (atlama 20: D1 0,25 / D2 0,675) | S2 %5 |
| Eşit aralıklı gömme, atlama > 25 — ELS tipi | **hayır** | S2 %1: 0,05 / 0,10 |
| Yerel yoğun bozulma (tek bölgede) | hayır | S3: 0,00–0,15 |
| Sözcük ikamesi / sözcük seçimi steganografisi | hayır | S4 |
| Dil-eşli yük (sıklığı korunmuş mesaj) | hayır (denenmedi) | Aşama 0 §2 |
| Sûreler arası (sınırı aşan) şema | hayır | birim tanımı |
| Anlam / sayısal kod / ELS sözcükleri | hayır | kapsam dışı |
| Sözcük içi konuma bağlı şema (her sözcükte aynı yere gömme) | **hayır** (ikinci karşılaştırma bunu taşır; sürüm 3, matematikçi S4-2) | yapı gereği (§6.3) |
Tablo Aşama 0 tek null (Markov-2) kanıtıdır. Kesişimin gücü tek null gücünü aşamayacağından "evet" hücreleri §8.3 ölçülmeden iki null tasarımı için kesin değildir.

## §9 Beklenen doğal anomaliler (sonuç görülmeden) ve ayrıştırma

### 9.1 Liste (T3'ü gerçek metinde şifre olmadan yükseltebilecek kaynaklar)
**Etiket:** liste T3 sonucu görülmeden yazıldı; ama kaynaklarının bir kısmı (fâsıla, nakarat; 37 / 55 / 77 örnekleri) projenin Okuma 1 deneyiminden gelir → **"okurken fark edildi"**
(ör. aday 804, sûre 27 fâsıla harf dağılımı "aranırken bulundu"). Madde 5 matematikçinin M1 sentetik bulgusundan eklendi (sürüm 1; "aranırken bulundu", yalnız sentetik).
1. **Fâsıla / kafiye:** ayet sonu harflerinin tekrarı. Ayet boyları kısa ve düzenli olan sûrelerde ayet sonları yarı düzenli aralıklarla döner → P ≈ ortalama ayet boyu ≤ 25 ise
   ve katlarında A_P yükselir. Örnek 37:1–3 وَٱلصَّٰٓفَّٰتِ صَفًّۭا · فَٱلزَّٰجِرَٰتِ زَجْرًۭا · فَٱلتَّٰلِيَٰتِ ذِكْرًا ("Saf saf dizilenlere andolsun, sürüp azarlayanlara, zikri okuyanlara ki,").
2. **Nakarat:** aynı ayetin aralıklarla tekrarı — 55. sûre (فَبِأَىِّ ءَالَآءِ رَبِّكُمَا تُكَذِّبَانِ, 55:13 vb.), 77. sûre (وَيْلٌۭ يَوْمَئِذٍۢ لِّلْمُكَذِّبِينَ, 77:15 vb.), 54, 26, 37'deki tekrarlar.
3. **Uzun listeler ve paralel dizimler:** 33:35 إِنَّ ٱلْمُسْلِمِينَ وَٱلْمُسْلِمَٰتِ وَٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ … ; 4:23; 9:112; 66:5 → sözcük boyu periyotlu yerel düzen.
4. **Hurûf-u mukattaa:** الٓمٓ 2:1, كٓهيعٓصٓ 19:1; kısa, etkisi küçük beklenir.
5. **Arapça biçimbilim (şablon, önek / sonek, sıfat uyumu):** d ≈ 3–12'de düzgün olmayan c_d profili; Markov-2 taşımaz, yerel taban silemez (M1; sentetikte yanlış alarm 0,37 / 1,00).
   Sürüm 0 bunu "küçük P'lerde hafif yapı" diye küçümsemişti; düzeltildi. **Onarım md. 106a ile ikinci null'dur** (sözcük karıştırma vekili sözcük içi yapıyı taşır; §6.3).
   K5–K7 bu kaynağı **ayıramaz**.
6. **Sık formüller:** "inna'llâha", "va'llâhu" … kalıplarının sık tekrarı — rastgele aralıklarla olduğundan düzgün c_d artışı verir, yerel taban çoğunu siler.
7. **Sûreler arası heterojenlik:** küçük d'de basamak (§6.1 bilinen sınır 2).
8. **Metin tabanı kalıntıları:** md. 83b بعدما, ـٔ / ى kuralları harf akışını tek tük değiştirir; periyot üretmez.
9. **(Sürüm 2) Sözcükler arası doğal düzen** (sıfat / isim uyumu, tamlama, kalıp ifadeler): sözcük karıştırma vekilinde yoktur, Markov-2'de de yoktur → **iki null'u birlikte
   yükseltebilir** (§6.3 öngörü). Etiket: tasarımdan çıkarım (sentetik D3b mekanizması; matematikçinin M1 ayrıştırması, +11…+31 SS); Kur'an'da ölçülmedi; kapı D3b, D3c ve
   8. koşulda sınar. md. 109 ile seçilen komşu sınıf korumalı karıştırma bunun yazılı izini (komşu sözcüklerde aynı ال, aynı son harf) vekile taşır (≈ %85–90; matematikçi kart 4);
   tamlama / kalıp ifade düzeyi yine dışarıda kalır. Madde 1 (fâsıla) ve 2 (nakarat) seçilen kipte de iki null'u birlikte yükseltebilir ("ayet son sözcüğü yerinde" seçilmedi,
   md. 109); ayrımı AÇIK-4 K5 / K6′ / K6'nındır.
10. **(Sürüm 3.3) Ayet başı tekrarları:** ardışık ayetlerin aynı önek ve harflerle başlaması (و / ف + ال ile kurulan yemin dizileri; madde 1'in 37:1–3 örneğinde de görülür),
   ayet sonu kafiyesinin ayna görüntüsü olarak yarı düzenli aralıklarla döner. Etiket: **"okurken fark edildi"** (matematikçi kart 5 S1.5; ölçülmedi). Ne K6′ ne K6 bunu ayırır;
   kol önerilmez (Seviye 1 belge eki).

### 9.2 Önceden yazılmış ayrıştırma kuralı (yalnız ana hüküm "desteklendi" çıkarsa yorumu seçer; hükmü değiştirmez) → AÇIK-4
- P* ve katları raporlanır; sûre katkı tablosu (§9.4).
- **Kollar (paydaya girmez; bütün kollar ana kolun D_MIN = 1, α_T3 = 0,05, B'si, iki null'u ve kesişim kuralıyla — md. 108 `kat_P`, md. 109 komşu sınıf, md. 110b tek model;
  "kol geçti" = kolda iki null'da p ≤ α_T3 **ve** kolun P*_M ile P*_S'si aynı ya da katı). Kol P*'ları ana kolun P*'larıyla birlikte raporlanır; ana kolun P*'ıyla ilişki karar şartı
  değildir (sürüm 3.2; matematikçi kart 5 S3(b)'nin şart önerisi Kart 6'da seçenek olmayan yol). K5–K7 "kırılgan" etiketini tetiklemez (md. 107).
  Hangi kolların kurulacağı Kart 6'nın kararıdır (AÇIK-4): (a) K5 + K6′ + K7 · (b) K5 + K6 (sürüm 3.2 tanımı) + K7 · (c) kol yok. Aşağıdaki tanımlar her seçenek için tek anlamlıdır;
  karardan sonra seçilmeyen kolun tanımı "seçilmedi" etiketlenir.**
- **Kollarda ortak kurallar (sürüm 3.3; matematikçi kart 5 S2, denetçi rapor 4 Z-1; sonuç görülmeden):**
  1. **Sûre kümesi:** kolun sûreleri ana kolun eşiği geçen sûreleridir (≥ 101 harf, 104 sûre; §4); eşik kol akışında yeniden uygulanmaz, kesimlere ayrı eşik yoktur (havuzlamada
     tanımlılık için eşik gerekmez). Kolda hiç harfi kalmayan sûre kolun dışında kalır (sayısı raporlanır).
  2. **Parça:** kesimli kollarda (K5, K7) parça = sûrenin çıkarılan ayetler arasında kalan bitişik kesimi (çıkarılan ayetin yeri parça sınırı; komşu ayetler birleştirilmez; M8);
     kesimsiz kollarda (K6′, K6) parça = sûre. c_d her parçanın içinden havuzlanır (§5.2); paydalar Σ(n_k − d)⁺ gözlenen ve vekil için aynıdır.
  3. **Markov modeli (md. 110b tek model; matematikçi kart 5 S2 eksik 1, (b) yolu):** kolun **kendi akışının** parça içi üçlülerinden tek model (bütün parçalar havuzlanır;
     düzeltme §6.1). K6′'de yapay ayet kavşaklarındaki üçlüler kol akışının parçası olduğu için modele girer; K6'da (b) kol akışı ana akış olduğundan model ana kolunkiyle aynıdır.
     Vekil her parçada §6.2 kuralıyla (parçanın ilk iki sembolünden başlar, boşluklar atılır, parçanın harf boyuna kesilir); K6 (b) için aşağıdaki ayet ayet kural.
  4. **Çok kısa parça (matematikçi kart 5 S2 eksik 2):** harf boyu n_k < 3 olan parçanın Markov vekili tanım gereği gözlenenin kendisidir (üretilmez); c_d'ye katkısı yalnız
     d < n_k. Sözcük tarafında tek tokenlık parça zaten sabittir. Ayrı eşik konmaz.
  5. **Sözcük karıştırma:** §6.3 komşu sınıf kuralı her parçanın içinde, sınıf kolun kendi tokenlarıyla; Kur'an kipinde `kenar_sabit` kullanılmaz (K6 (b) son token kuralı hariç).
  6. **Tohum (denetçi rapor 4 Z-1):** kesimli kollarda Markov `[20261208, 31, kol, s, k]`, sözcük `[20261208, 32, kol, s, k]`, k = sûre s içindeki kesimin mushaf sırasıyla numarası
     (1, 2, …; tek kesimli sûrede k = 1); kesimsiz kollarda `[20261208, 31 | 32, kol, s]` (§6.2). Bir parçanın B vekili kendi tek akışından, 250'lik partilerle. Gerçek kip bütün kol
     tohumlarının tekilliğini assert eder; betiğin `parca_no` kuralı sürüm 4'te (s, k) çiftine genişletilir (sürüm 3.3 betiği değişmedi).
  7. **Kapı:** K5, K7 ve K6′ ana null'ların aynısını (kısalmış ya da eksiltilmiş parçalarla) kullanır → ayrı kapı koşulu yok (kapının sentetik parça boyları kısa parçaları da içerir,
     V-4). Yalnız K6 (b) yeni null'dur ve K6 kol kapısından (§8.2, D3v) geçmeden kullanılmaz.
  - **K5 nakarat çıkarılmış ((a) ve (b)):** `tablolar/nakarat_katmani.json`'daki nakarat ayetleri akıştan çıkarılır; kesimli kol (ortak kural 2). Kullanılacak alan / kural adı
    sürüm 4'te sabitlenir (alan adı okunur, harf akışı ölçülmez). Nakaratı sık sûrelerde (55, 77) kesimler çoğunlukla tek ayettir → vekil gözlenene yaklaşır; bu yanlılık değil
    seyrelmedir (matematikçi kart 5 S2; öngörü, ölçülmedi).
  - **K6′ ayet son sözcükleri çıkarılmış (yalnız Kart 6 (a); matematikçi kart 5 S1.5; sonuç görülmeden):** her ayetin son rasm-2 tokenı akıştan çıkarılır; **çıkarılan yer parça
    sınırı sayılmaz** — ayetin kalan tokenları, sonraki ayetin ilk tokenına tek boşluk sembolüyle bitişik akar (sınır sayılsaydı parçalar ayet boyuna iner, vekil gözlenene
    yapışırdı). Tek tokenlık ayet bütünüyle çıkar. Kesimsiz kol (parça = sûre); iki null ana kolunkilerin aynısı (ortak kural 3, 5). **Yeni null yok → kol kapısı yok.**
    Bilinen sınırlar: tokenların ≈ %8'i atılır (6236 / ≈ 77 bin; aritmetik); çok sözcüklü kapanış kalıplarının yalnız son sözcüğü atılır; ayet sınırında yapay komşuluk oluşur
    (tek başına aynı harf tekrarı üretmesi beklenmez; öngörü, ölçülmedi); ayet başı tekrarları (§9.1 madde 10) ayrılmaz. Sorusu "kafiye sözcükleri çıkarılınca bileşen kalıyor
    mu?"dur; "kafiyeli vekillere karşı ayırt ediliyor mu?" sorusu değildir.
  - **K6 fâsıla korumalı vekiller (yalnız Kart 6 (b); sürüm 2, md. 109 sonrası sürüm 3.2, Markov tarafı sürüm 3.3'te tamamlandı):** K6 kolun **iki null'unun ikisinin de yerine**
    geçer (üçüncü null eklenmez; ana kolun null'ları K6'da kullanılmaz). Kesimsiz kol (parça = sûre); kol akışı ana akış.
    **Markov tarafı (matematikçi kart 5 S1.4 = denetçi rapor 4 Z-2):** (i) "son 2 harf" = ayetin boşluksuz harf dizisinin son iki harfi; gövde 29 sembolde (boşluk dahil) üretilir,
    ayetin harf sayısı n_v − 2'ye ulaşınca durulur, sabit iki harf eklenir; n_v ≤ 2 olan ayet bütünüyle sabittir. (ii) Gövde başı: sûrenin ilk ayeti gözlenen ilk iki sembolden
    başlar; sonraki her ayet, önceki ayetin **sabit** son harfi ve ayet arası boşluktan oluşan durumla başlar (ayetler arası zincir kopmaz). (iii) Köprü: gövde, sabit son iki harfe
    ulaşma koşuluyla üretilir (Markov köprüsü; geri özyineleme, 29² = 841 durum); serbest üretip düz ekleme yapılmaz. (iv) Model: tek model (md. 110b; ortak kural 3). (v) Çekiliş
    sırası: bir sûrenin B vekili `[20261208, 31, 6, s]` tek akışından, vekil vekil, her vekilde ayetler mushaf sırasıyla. Kesinlik ana kol gibi yaklaşık (parametrik bootstrap).
    **Sözcük tarafı:** her ayetin son tokenı yerinde; öteki tokenlar **kendi ayeti içinde, komşu sınıf çiftleri korunarak** karıştırılır (§6.3 algoritması, ayet = karıştırma
    birimi, son token sabit; `--kenar-sabit` kuralının yalnız son token hâli). Çekiliş sırası: `[20261208, 32, 6, s]` tek akışından, vekil vekil, ayetler mushaf sırasıyla.
    Ayet sonu sabit ve sonraki ayetin ilk sınıfı korunduğu için sûrenin bütün komşu sınıf çift sayımları da korunur → ana null'un (md. 109) daraltılmışı; kesin permütasyon testi
    (matematikçi kart 5 S1.1). Sürüm 2'deki "öteki tokenlar sûre içinde serbest" tanımı düştü (md. 109'un taşıdığı komşu uyumunu K6'da yeniden kaybettirirdi); komşu sınıf
    korunarak ayet sonlarını sabitlemek sûre ölçeğinde **bilinen basit kesin yöntemle örneklenemez** (sabit konumlu Euler yolu; kriptolog gerekçesi, ölçülmedi; denetçi rapor 4
    Ö-5; MCMC ile kesin yol K6-BC, Kart 6'da seçenek olmayan yol). **Güç uyarısı (matematikçi kart 5 S1.2; aritmetik, Kur'an'da ölçülmedi):** iki kısıt birlikte konunca ayet
    içi sınıf dizisi çoğu ayette tektir; vekil gözlenenden yalnız aynı sınıftaki tokenların yer değiştirmesiyle ayrılır. Kısa ayetli, kafiyeli sûrelerde vekil ≈ gözlenen → bu
    sûreler K6'da fiilen sınanmaz; K6'nın "geçmedi"si bilgi taşımaz; satır 1'e K6 ile ulaşmak çok zordur (öngörü, ölçülmedi). K6'nın sınayabildiği yer uzun ayetli sûrelerdir;
    sonucu sûreler arası rejim farkıyla karışır. **Yeni null'lardır**; §8.2'deki K6 kol kapısından (D3v) geçmeden kullanılmaz (geçmezse yalnız K6 düşer).
  - **K7 liste ayetleri çıkarılmış ((a) ve (b)):** listeyi dilbilimci dondurmadan önce, sonuç görülmeden yazar; kesimli kol (ortak kural 2). **K7 listesi dondurma anına kadar
    yazılmamışsa K7 kurulmaz** ve tablo kalan kollarla kurulur (Kart 6 (a) ve (b)'nin içindeki kural; ayrıca sorulmaz; denetçi rapor 4 Ö-1).
- **Kesişim–birleşim gerekçesi (M8; matematikçi kart 5 S3):** tek olumlu yorum cümlesi (satır 1) ana kol ve kurulan **bütün** kollarda kesişim kararı geçerken kurulur; bu, α düzeyinde
  düzeltmesiz geçerli bir kesişim–birleşim testidir (`kat_P` ret bölgesini yalnız daraltır) → kollar aileye girmez. Koşul: her kolda iki null'dan en az birinin H0'ı doğru olmalı.
  **Sınır (S3(a)):** öteki satırlardaki "… ayırt edildi" parçaları tek tek α düzeyindedir, kollar arası toplamda değil (birden çok kolun H0'ı aynı anda doğruysa en az bir yanlış
  "ayırt edildi" olasılığı en kötü 3α) → bu satırlara uyarı cümlesi eklenir (ek cümle 2). "Geçmedi" reddetmeme demektir; kolların gücü ana kolunkinden düşüktür (K5 / K7 / K6′
  veri atar, K6 null'u daraltır), bu yüzden "geçmedi" bir açıklama kanıtı değildir.
- **Yorum tabloları (ana kol geçtiyse; her durum tek cümle; sonuç görülmeden):**
  **Cümle kuralı (bütün tablolar bundan üretilir):** kollar K5, K6′ / K6, K7 sırasıyla. Geçmeyen kolların **koşul ifadeleri** sırayla birleştirilir (iki öğe "A ve B", üç öğe
  "A, B ve C") + "bileşen ayırt edilemedi"; geçen kolların **denetim adları** aynı biçimde birleştirilir + "denetiminde" (bir) / "denetimlerinde" (birden çok) + "ayırt edildi";
  iki parça noktalı virgülle ayrılır, ilk harf büyük. Hepsi geçtiyse **satır 1** cümlesi: "{denetim adları} ayrı ayrı denetlendiğinde de bileşen ayırt edildi (Kur'an içi; kaynağı
  belirsiz; şifre kanıtı değildir; şablon biçimbilimi bu kollarla ayrılmaz). Kolların en belirgin periyotları ana kolunkilerle yan yana verilmiştir; aynı olmaları şart değildir."
  (tek kol kaldıysa "ayrı ayrı" yerine "ayrı"; "kolların" yerine "kolun", "periyotları ana kolunkilerle"). Hiçbiri geçmediyse "{İki | Üç} denetimin hiçbirinde bileşen ayırt
  edilemedi."; tek kol kaldıysa "{koşul ifadesi} bileşen ayırt edilemedi.".
  | Kol | Koşul ifadesi (geçmedi) | Denetim adı (geçti) |
  |---|---|---|
  | K5 | nakarat ayetleri çıkarılınca | nakarat |
  | K6′ (Kart 6 (a)) | ayet son sözcükleri (kafiye) çıkarılınca | kafiye |
  | K6 (Kart 6 (b)) | ayet içi yapı ve ayet sonları korunan vekillere karşı | ayet içi yapı korumalı kafiye |
  | K7 | liste ayetleri çıkarılınca | liste |
  **Ek cümleler:** (1) satır 1 dışındaki her satıra: "Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür)." (2) Hem en az bir "ayırt edildi" hem
  en az bir "ayırt edilemedi" parçası olan her satıra (matematikçi kart 5 S3(a); Seviye 1 belge eki): "Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur."
  (3) Kart 6 (b)'de K6'nın geçmediği her satıra: "K6 kısa ayetli, kafiyeli sûreleri fiilen sınamaz; K6'nın 'ayırt edilemedi' sonucu bilgi taşımaz."
  **Kart 6 (a), üç kol (8 durum):**
  | K5 | K6′ | K7 | Raporda yazılacak yorum (ek cümleler yukarıdaki kuralla eklenir) |
  |---|---|---|---|
  | geçti | geçti | geçti | "Nakarat, kafiye ve liste ayrı ayrı denetlendiğinde de bileşen ayırt edildi (Kur'an içi; kaynağı belirsiz; şifre kanıtı değildir; şablon biçimbilimi bu kollarla ayrılmaz). Kolların en belirgin periyotları ana kolunkilerle yan yana verilmiştir; aynı olmaları şart değildir." |
  | geçti | geçti | geçmedi | "Liste ayetleri çıkarılınca bileşen ayırt edilemedi; nakarat ve kafiye denetimlerinde ayırt edildi." |
  | geçti | geçmedi | geçti | "Ayet son sözcükleri (kafiye) çıkarılınca bileşen ayırt edilemedi; nakarat ve liste denetimlerinde ayırt edildi." |
  | geçmedi | geçti | geçti | "Nakarat ayetleri çıkarılınca bileşen ayırt edilemedi; kafiye ve liste denetimlerinde ayırt edildi." |
  | geçti | geçmedi | geçmedi | "Ayet son sözcükleri (kafiye) çıkarılınca ve liste ayetleri çıkarılınca bileşen ayırt edilemedi; nakarat denetiminde ayırt edildi." |
  | geçmedi | geçti | geçmedi | "Nakarat ayetleri çıkarılınca ve liste ayetleri çıkarılınca bileşen ayırt edilemedi; kafiye denetiminde ayırt edildi." |
  | geçmedi | geçmedi | geçti | "Nakarat ayetleri çıkarılınca ve ayet son sözcükleri (kafiye) çıkarılınca bileşen ayırt edilemedi; liste denetiminde ayırt edildi." |
  | geçmedi | geçmedi | geçmedi | "Üç denetimin hiçbirinde bileşen ayırt edilemedi." |
  **Kart 6 (a), K7 listesi yoksa (4 durum):**
  | K5 | K6′ | Raporda yazılacak yorum |
  |---|---|---|
  | geçti | geçti | "Nakarat ve kafiye ayrı ayrı denetlendiğinde de bileşen ayırt edildi (Kur'an içi; kaynağı belirsiz; şifre kanıtı değildir; şablon biçimbilimi bu kollarla ayrılmaz). Kolların en belirgin periyotları ana kolunkilerle yan yana verilmiştir; aynı olmaları şart değildir." |
  | geçti | geçmedi | "Ayet son sözcükleri (kafiye) çıkarılınca bileşen ayırt edilemedi; nakarat denetiminde ayırt edildi." |
  | geçmedi | geçti | "Nakarat ayetleri çıkarılınca bileşen ayırt edilemedi; kafiye denetiminde ayırt edildi." |
  | geçmedi | geçmedi | "İki denetimin hiçbirinde bileşen ayırt edilemedi." |
  **Kart 6 (b):** aynı iki tablo, K6′ yerine K6 ifadeleriyle cümle kuralından üretilir (ör. K5 geçti, K6 geçmedi, K7 geçti: "Ayet içi yapı ve ayet sonları korunan vekillere karşı
  bileşen ayırt edilemedi; nakarat ve liste denetimlerinde ayırt edildi." + ek cümle 1, 2, 3). K6 kol kapısı düşerse tablo K5 + K7 ile (4 durum), K7 listesi de yoksa yalnız K5 ile
  (2 durum: "Nakarat ayrı denetlendiğinde de bileşen ayırt edildi (…). Kolun en belirgin periyotları ana kolunkilerle yan yana verilmiştir; aynı olmaları şart değildir." /
  "Nakarat ayetleri çıkarılınca bileşen ayırt edilemedi.") aynı kuralla kurulur.
  **Kart 6 (c):** kol kurulmaz; olumlu sonuç yalnız §10 cümlesiyle yazılır, yorum tablosu yok. Ana kol geçmediyse (her seçenekte) kollar yalnız betimleme, yorum cümlesi yok.

### 9.3 Örtüşme notu
K5–K7 kurulumu yalnız ayet kimliğini (K6′ / K6'da ayrıca ayet sınırını ve ayetin son token konumunu) kullanır; harf akışı üzerinde hiçbir ölçü içermez. Listeler dondurmadan önce sabitlenir.

### 9.4 Betimleme
Sûre başına S_s ve P*_s (kendi vekilleriyle), sûre katkısı: sûre s çıkarılınca, **aynı vekil kümesinden** o sûrenin parçaları çıkarılır, c_d gözlenen ve her vekil için yeniden
havuzlanır, z_P **yeniden standartlaştırılır** (gözlenen + aynı B vekil), S_{−s} hesaplanır; katkı = S − S_{−s}. Hüküm yok; p yazılırsa "betimleme, düzeltmesiz" (M10.3).

## §10 Sonuç yorum kuralları (önceden)

- **Geçerse (ana kol, kesişim kararı geçti):** "Kur'an'ın rasm-2 harf akışında, sûre içinde, periyodu P* (2–25) olan bir bileşen hem kendi 2. derece Markov vekillerinden
  hem de sûre içi, komşu sınıf korumalı sözcük karıştırma vekillerinden ayırt edildi (S_M = …, p_M = …, P*_M = …; S_S = …, p_S = …, P*_S = …; B = 999; d ≥ 1; iki karşılaştırmanın
  en belirgin periyotları aynı ya da biri ötekinin katı; Kur'an içi; kontrol korpusunda sınanmadı)." P*_M ≠ P*_S ise (md. 108 gereği biri ötekinin katıdır) iki periyot da yazılır,
  "periyodu P*" yerine "periyotları P*_M ve P*_S (biri ötekinin katı)". **Cümlenin hemen
  yanında (matematikçi S4-4):** "Yanlış alarm güvencesi (≤ 0,05) iki karşılaştırmadan birinin doğru sahte metin üretmesine bağlıdır; Kur'an için ikisi de varsayımdır, kanıt yalnız
  sentetik kalibrasyon kapısıdır." Ardından §9.2 yorum satırı.
- **Geçmezse:** "Kur'an'ın rasm-2 harf akışında, sûre içinde, 2–25 harflik periyotlu bir bileşen iki karşılaştırmanın en az birinde (2. derece Markov vekilleri; sûre içi, komşu
  sınıf korumalı sözcük karıştırma vekilleri) ayırt edilemedi (p_M = …, p_S = …)." **İki karşılaştırmada da p ≤ 0,05 ama periyotlar ilişkisizse (md. 108)** cümle şudur: "…bir bileşen
  iki karşılaştırmada ayrı ayrı ayırt edildi, ancak en belirgin periyotlar aynı ya da biri ötekinin katı değildi (P*_M = …, P*_S = …; p_M = …, p_S = …); önceden konan karar kuralına
  göre desteklenmedi." Ardından md. 106c düzeni: §8.4 güç cümlesi (md. 78) **aynen**, hemen altında §8.4 çelişki notu,
  yanında §8.3 güç tablosu ve §8.5 tablosu. "Gizli mesaj yoktur" / "şifre yoktur" **denmez**. Yalnız bir null'da ayırt edilme betimleme başlığında (§6.4).
- **Sınırlar (her iki durumda):** (i) T3 olumlu sonucu **şifre ya da gizli mesaj kanıtı değildir**: doğal dil, biçimbilim, sözcükler arası düzen, fâsıla, nakarat periyodiklik
  üretir (§9.1); (ii) Kur'an'a özgülük kurulamaz (md. 53d); (iii) "iki vekilden ayırt edildi" yalnız "metnin yerel harf yapısının, sözcük içi yapısının ve komşu sözcüklerin sınıf
  uyumunun (md. 109) ötesinde bir düzen var" demektir; sınıfa girmeyen sözcükler arası doğal düzen ve kafiye dışlanmaz (§6.3); (iv) null sonucunun neyi dışladığı §8.5 tablosu ve §8.4 çelişki notuyla birlikte okunur; (v) kalibrasyon yalnız sentetik
  dillere karşı gösterildi, Arapçaya karşı değil (§8.2); (vi) boyut güvencesi iki null'dan birinin doğruluğuna bağlıdır (§6.4).
- Raporda aile sayısı ve toplam test sayısı (md. 58b; md. 106b: program dört aile — Aşama 1, Aşama 2, ELS, Aşama 3; Aşama 1 ailesi 1 test); duyarlılık kolları "betimleme"
  başlığı altında; kırılgan etiketi md. 107'ye göre ("desteklenmedi — kırılgan"; §2).

### 10.1 Aşama 2'ye etkisi (TUR3 §2.8 kuralı, md. 71c; aynen uygulanır; md. 106b aile yapısıyla)
**Etiket (Ö-5):** aşağıdaki işlemsel okuma kriptolog yorumudur: "profil … ayrılmıyor" ⇔ ana hüküm "desteklenmedi" (iki null'dan en az birinde ayırt edilemedi, ya da md. 108
gereği periyotlar ilişkisiz); "doğal dil sahte metinleri" ⇔ md. 106a'dan beri **iki null** (öz-vekil Markov-2 ve sûre içi, komşu sınıf korumalı sözcük karıştırma, md. 109). TUR3 kuralının lafzı yalnız §2'deki tırnak içidir. Yorum dondurma kartıyla
kullanıcı onayına girer.
- Ana hüküm **"desteklenmedi"** → **Aşama 2 (T15 + T7) yalnız betimleme** olarak ön-kayda girer; test olmaz. Aşama 2 ailesi (md. 106b) bu durumda test içermez; program
  raporunda "Aşama 2 ailesi: test yok" diye yazılır.
- Ana hüküm **"desteklendi"** → Aşama 2'de **T3'ün yerel taraması** (periyot P* ve katlarının metin içinde nerede yoğunlaştığı) yapılır; P*_M ≠ P*_S ise iki periyot da taranır.
  Tasarımı ve α bölüşümü Aşama 2 ailesinin kendi ön-kaydındadır (α = 0,05, md. 106b).
- Yalnız bir null'da ayırt edilme, ya da iki null'da ayırt edilip periyotların ilişkisiz çıkması "ayrılıyor" sayılmaz (§6.4; md. 108).
- **ELS ayrı aile (md. 106b):** md. 71e'deki "Aile 3 içinde" sözü md. 106b ile değişti; ELS kendi ailesidir, α'sı ve paydası kendi sıkı ön-kaydında. ELS ve Aşama 3 ailesi bu
  kuraldan etkilenmez.
- α / payda: aileler ayrı olduğundan bir ailenin kullanılmayan α'sı başka aileye geçmez; programın bütününde yanlış alarm ≤ 0,20 (md. 106b; bağımsızlıkta ≈ 0,185).

## §11 Körlük beyanı

**Etiket önerisi: T3 için körlük KORUNMUŞ (dolaylı bilgi notlarıyla).** Hiçbir harf akışı otokorelasyonu, periyot ölçüsü ya da Markov modeli Kur'an üzerinde
hesaplanmadı ve görülmedi (denetçi bağımsız taraması bu çekirdeği doğruladı, rapor §7). Aşağıdakiler bilinir:

### 11.1 Önceki turlarda görülenler
1. **md. 71h / TUR3 §3.3:** `ar_saf` tek-harf sıklıkları (tam liste) görüldü. *Kriptolog yorumu:* A_P yerel tabana göre fark, z vekillere göre olduğu için tek-harf
   sıklıkları T3'ün karar istatistiği hakkında bilgi taşımaz. T1 için "körlük kısmen bozuk" (aynen). Aynı turda harfsiz token sayıları, VOC sayısı, defter doluluk sayıları,
   `fs` / `ilt_yon` / `edim` marjinalleri görüldü.
2. **Aşama 0 §3:** 70 karakter tipi, NFC denetimi, U+0654 öncesi tip kümesi, 37:130 farkı, iki boy sabiti (77.430 token, 322.581 harf), SHA'lar.
3. **Aşama 0 §6:** dört yapısal sayı (ـٔ 493; sözcük ortası ى 559; ۦ 39; ۥ 29).
4. **md. 80–83 (K-MT-2):** 117 ayet farklı, 13 ilk ayette 25 harf, 3 sözcük sınırı, 12:39 / 12:41 diş.
5. **md. 89c, 90:** `tablolar/turetilmis_md83.json` ayet ve sûre başına alanlar; yazar yalnız `harf_top` değerlerini okudu (§11.3).
6. **K-3 / H1-k2 koşusu (md. 75–76):** lemma düzeyi; harf akışına dokunmaz.
7. **Depodaki öteki "otokorelasyon" geçişleri:** `t2_triyaj.json`, `t2_tur/` (sûre düzeyi Allah yoğunluğu komşuluk otokorelasyonu — harf akışı değil); ses betiklerindeki FFT
   akustiktir; `kesif/kriptolog/demo_sentetik.*` yalnız sentetik; `bulgu_fatiha_fraktal.json` sözcük düzeyi uzaklık profili (denetçi sınıflaması).
8. **(Sürüm 1, D-9) Harf düzeyi türetilmiş akışlar:** `veri/kuran_veri.json` ve `turetilmis_md83.json` ayet başına `bits` (harf başına sesli / değil 0-1 dizgisi), `p0110`
   ("0110" örtüşmeli sayısı) ve `kuran_veri.json`'da `ritim_kod` taşır; harf akışının 2 sınıflı / tecvid izdüşümleridir, Mod C ses çalışmaları bunlarla yapıldı.
   Yazar sürüm 0'da `turetilmis_md83.json`'un anahtar yapısını okurken `bits`, `p0110`, `mora`, `fasila_tipi` vb. **alan adlarını gördü; değerlerini okumadı**.
   (Sürüm 1.1, Ö-4) Aynı dosyanın `_meta.alanlar_ayet` listesinde ayrıca **`ritim_kod`**, **`ebced`** ve **`mod19`** alan adları var (denetçi bildirdi; yazarın okuduğu anahtar
   yapısında da bulunuyorlardı). Değerleri okunmadı; T3'e bilgi taşımazlar, ama görülen alan adları listesi eksiksiz olsun diye yazıldı.
   Bu alanların değerlerinin Okuma 1 / Mod C sürecinde ekipçe görülüp görülmediği bilinmiyor; periyot hesabı yapıldığına dair depoda iz yok.
9. **(Sürüm 1, D-9) Mod C / `kuran_v22.html` depoda yok** (`git ls-files`). Orada harf ya da bits dizisi üzerinde periyot / spektrum yapılıp yapılmadığı bu depodan
   **denetlenemedi**. Kullanıcıya tek satırlık bilgi sorusu (kart değil): "Mod C'de (kuran_v22) harf ya da sesli / sessiz dizisi üzerinde periyot, otokorelasyon ya da
   spektrum hesabı yapıldı mı?" Yanıt "evet" ise körlük etiketi "kısmen bozuk (Mod C)" olur ve yanıt kayda girer.
10. **(Sürüm 1, D-9) `tablolar/matematikci_mercek.json`:** "Döngüsel '43 harf/satır' yakalandı (satir_tam = harf // 43, totoloji)". Depoda kayıtlı tek "harf periyodu" gözlemi;
    P = 43 > PMAX ve alan tanımından gelen yapay iz; T3'e bilgi taşımaz.
11. **(Sürüm 1, D-9) Okuma 1:** bütün ekip 6.236 ayeti okudu; `fs` / `fasila_tipi` marjinalleri sûre sûre görüldü (aday 804 vb.). T3 ana istatistiği için bilgi değil;
    **K6′ / K6 (kafiye kolu) yorumunun körlüğü "kısmen bilinir"**. §9.1 listesi bu yüzden "okurken fark edildi" etiketli.
12. Aşama 0 ve matematikçi kartı 1 sentetik güç / kalibrasyon tabloları yalnız sentetiktir. D_MIN önerisi sentetik D3 profili görüldükten sonra yapıldı (AÇIK-7 çatal notu; md. 106a ile seçilmedi).
13. **(Sürüm 2)** md. 106a'nın ikinci null'u (sözcük karıştırma) hiçbir sentetik dilde kalibrasyon ya da güç için koşulmadı; yalnız betik öz-sınaması ve D2'de R = 1 işlerlik /
    süre dumanı (§16.2). §6.3 öngörüleri ve AÇIK-10 / AÇIK-11 seçenekleri bu yüzden sonuç görülmeden yazıldı.
14. **(Sürüm 3)** Komşu sınıf korumalı karıştırma (AÇIK-10 (b)) hiçbir T3 koşusunda kullanılmadı; yalnız öz-sınama ve karıştırma fonksiyonunun düzgünlük / süre sınaması (§16.2).
    §6.3'teki uyum payı sayıları (+11…+31 SS) matematikçinin M1'de görülmüş çıktılarının ayrıştırmasıdır (kart 3); yazar bu sayıları kart 3'ten okudu, `d3.json` / `d3b.json` açılmadı.
15. **(Sürüm 3.2)** md. 108 ve md. 109 kararları hiçbir kapı, güç ya da T3 sonucu görülmeden verildi ve işlendi; K6'nın yeni sözcük tarafı (ayet içi komşu sınıf + ayet sonu sabit) ve
    K5 / K7 parça kuralı sonuç görülmeden yazıldı. Sürüm 3.2'de komşu sınıflı bir duman koşusu yalnız bayt eşitlik için yapıldı (B = 9; red tanım gereği imkânsız; çıktı okunmadı).
16. **(Sürüm 3.3)** md. 110 kararları hiçbir kapı, güç ya da T3 sonucu görülmeden verildi. Kart 6'nın yeniden yazımı matematikçinin tanım incelemesine ve aritmetiğine dayanır
    (kart 5; Kur'an verisi okunmadı); K6′ tanımı, kollarda ortak kurallar ve D3v kısa ayet rejimi sonuç görülmeden yazıldı. Bu sürümde yalnız betik öz-sınaması ve bayt eşitlik
    dumanları koşuldu (çıktılar okunmadı; yalnız `cmp`).

### 11.2 Kriptoloğun bilgisi
Kriptolog genel bilgi olarak Arapçada ال öneki, kök-kalıp biçimbilimi ve fâsıla düzeninin varlığını bilir; bu bilgi Kur'an harf akışının ölçümü değildir.

### 11.3 Bu taslak yazılırken Kur'an üzerinde yapılan her şey
Sürüm 0 (2026-12-08): 1. Dosya SHA256'ları. 2. `taban_kunyesi.json` ve `turetilmis_md83.json` için anahtar yapısı (alan adları). 3. `harf_top` toplamı ve §4 eşik tablosu
(sûre başına boylar ekrana basılmadı — öz-beyan; denetçi doğrulayamaz, boylar yapısal). 4. Örnek ayet metinleri (`metin_taban.metin`) ve mealler okundu. 5. Depoda
"otokor / kasiski / fft / periyodogram" dosya adı araması. 6. Başka Kur'an verisi okunmadı.
Sürüm 1 (2026-12-08): 7. Örnek ayetler yeniden `metin_taban.metin(s, a, kol)` ile alındı ve belgeye **ham bayt** olarak yazıldı (NFC yok); yazım sırasında her örneğin
`metin()` çıktısının (ya da onun boşlukla ayrılmış ilk token(lar)ının) alt dizgisi olduğu bayt düzeyinde denetlendi: 2:1, 2:3 (son token), 19:1, 33:35 (ilk 5 token), 37:1, 37:2, 37:3, 55:13, 77:15, 108:1, 108:2, 108:3
(12:39 örneği sürüm 1'de kartlardan çıktı). Belgedeki öteki Arapça parçalar harekesiz tekil biçimlerdir (ال, بعدما, ى, ـٔ, ۦ, ۥ), ayet örneği değildir. 8. Mealler `notlar/okuma_metni.json` `meal` alanından (33:35 kısaltılmış).
9. `turetilmis_md83.json` anahtar yapısı yeniden okundu (alan adları; §11.1 madde 8 beyanı için); değer okunmadı. 10. KARARLAR md. 28g, 58b, 71, 72i/q, 78, 83, 83a ve TUR3 §2.8 metni okundu.
Sürüm 1.1 (2026-12-08): 11. KARARLAR md. 72i ve 72q metni (Kart 5 alıntıları için) ve md. 78 satırı ("T4 test olarak Aşama 3'e") okundu. 12. `tablolar/aile3_donusum.json`'un
üst düzey anahtar adları okundu (iskelet eşlemesinin yerini göstermek için; Kur'an metni değil, yapısal tablo). 13. Kart metinlerindeki Arapça örnekler sürüm 1'den değiştirilmeden
taşındı (yeni örnek yok). Sentetik: betik 1.1 öz-sınaması ve iki duman çıktısının yeniden üretimi (§16.2); binom üst sayımları (scipy; yalnız aritmetik).
Sürüm 2 (2026-12-08): 14. KARARLAR md. 106 ve md. 78 metni okundu (güç cümlesi md. 78'den kopya). 15. 91:1, 91:2, 91:3 `metin_taban.metin(91, a, "ana")` ile alındı ve kartlara
**ham bayt** olarak yazıldı (yeni örnek; Kart 10, 11); 33:35 ilk token'ları sürüm 1'den. Mealler `notlar/okuma_metni.json` `meal` alanından. Yazımdan sonra her örneğin
`metin()` çıktısının alt dizgisi olduğu bayt düzeyinde denetlendi. 16. Yapısal aritmetik (Kur'an verisi değil): Bin(500; 0,05) üst sayımı; P = 2..25 çiftlerinde eşitlik / kat oranı.
Sentetik: §16.2 sürüm 2 satırları.
Sürüm 3 (2026-12-08): 17. **Kur'an metni açılmadı:** `veri/` açılmadı, `metin_taban` içe aktarılmadı; Kart 10 / 11'deki Arapça parçalar (33:35 ilk dört token, 91:1, 91:1–3) sürüm 2
metninden bayt olarak kopyalandı (yazımdan sonra kopyaların eski metnin alt dizgisi olduğu bayt düzeyinde denetlendi); 33:35 meali eski kart metninden kısaltıldı (Ö-6). 18. KARARLAR
md. 107 metni okundu. 19. `tablolar/aile3_donusum.json` `rasm2_alfabe` ve `iskelet` alanları okundu (yapısal tablo; 8. kapı koşulunun eşlemesi için; Kur'an metni değil).
20. Kur'an verisi üzerinde hiçbir sayım yapılmadı. Sentetik: §16.2 sürüm 3 satırları.
Sürüm 3.1 (2026-12-08): Kur'an metni açılmadı (günlük, belge başı).
Sürüm 3.2 (2026-12-08): 21. KARARLAR md. 106–109 metni okundu. 22. Kart 6 örnekleri (55:13, 37:1, 37:2) ve Kart 10 / 11'den kalan örnekler (33:35 ilk tokenlar, 91:1–3) için
`metin_taban.metin(s, a, "ana")` çağrıldı; belgedeki Arapçanın `metin()` çıktısının alt dizgisi olduğu bayt düzeyinde denetlendi (55:13, 37:1, 37:2, 91:1, 91:2, 91:3 tam ayet; 33:35
belgede ilk tokenlarıyla). **Düzeltme (sürüm 3.3; denetçi rapor 4 Ö-4):** 91:1–3'ün Arapçası sürüm 3.1'den beri belgede yok (Kart 10 / 11 çıkarıldı; §6.3'te yalnız "91:1–3
türü" atfı) → bu üç ayet için beyan yanlıştı: **91:1–3 belgede yok; denetlenmedi.** 55:13, 37:1, 37:2 ve 33:35 için beyan doğru. 23. Mealler `notlar/okuma_metni.json` `meal` alanından okundu (55:13, 37:1, 37:2; değişmedi). 24. Matematikçi kart 1–4 ve denetçi rapor 0–3'ün Tur 3–4
kart satırları okundu (alıntı için). Kur'an verisi üzerinde hiçbir sayım yapılmadı.
Sürüm 3.3 (2026-12-08): 25. KARARLAR md. 110 metni okundu. 26. Kart 6 örnekleri için `metin_taban.metin(s, a, "ana")` çağrıldı (55:13, 37:1, 37:2); tam ayet metinleri
ile 37:1 / 37:2'nin ilk ve son tokenları (Kart 6'da ayrıca yazılanlar) belgedeki Arapçanın `metin()` çıktısının alt dizgisi olarak bayt düzeyinde denetlendi. Mealler
`notlar/okuma_metni.json` `meal` alanından (değişmedi). 27. Matematikçi kart 5 ve denetçi rapor 4 okundu (alıntı için). "≈ %8" (6236 / ≈ 77 bin) §11.1 madde 2'deki bilinen
token sayısından aritmetiktir; Kur'an verisi üzerinde hiçbir sayım yapılmadı.
Başka hiçbir Kur'an verisi okunmadı; hiçbir sıklık, otokorelasyon, periyot, entropi ya da p hesaplanmadı.

## §12 Ortam
Python 3.13.18, numpy 2.5.3, scipy 1.18.1 (gerçek kipte denetlenir). `PYTHONHASHSEED=0` (betik yoksa durur).

## §13 Parmak izi, dondurma, koşu düzeni (yer tutucular)
1. Sürüm 2: md. 106 kararları işlendi; ikinci null ve kesişim kararı betikte (sentetik kip). Sürüm 3: md. 107; koşulamadı kuralı (Z-3), komşu sınıf seçeneği, kenar sabit
   seçeneği, `parca_no` (Ö-3) betikte. Sürüm 3.2 (bu sürüm): md. 108 / 109 → betikte `KARAR_KESISIM = "kat_P"`, `KARAR_KARISTIRMA = "komsu_sinif"` (sentetik duman kipinin komut
   satırı varsayılanları bayt eşitlik için değişmedi). Sürüm 3.3: md. 110 (T4 hiç hesaplanmaz; Markov-2 tek model) — **betik değişmedi** (betikte T4 yok; tek model betiğin
   tek yolu); Kart 6 yeniden yazıldı. **Sürüm 4:** Tur 3–4 kararları işlenir; Kart 6'da seçilen kolların kodu (§9.2 ortak kurallar; kesimli kollarda (s, k) `parca_no`; (b)
   seçilirse K6 Markov köprüsü ve ayet içi karıştırma); kapı dilleri (D3, D3b, D3c, het, D3c iskelet izdüşümü; Kart 6 (b) seçilirse K6 kol kapısı için kısa ayet rejimli
   D3v) ve kapı / güç tohum şeması (§8.2, §8.3) betiğe alınır (kaynak `mt_sentetik.py` SHA'sı §3.1); `aile3_t3.py`'ye Kur'an kipi (metin_taban `tum_ayetler`,
   rasm-2 / iskelet akışları ve token sınırları, komşu sınıf harf indisleri karakterle, SHA denetimleri, iki null, K5–K7, `TohumKaydi` (iki null, sûre numarasıyla, Ö-3), D_MIN = 1
   assert'i, `KESISIM` / `KARISTIRMA` sabitleri — sürüm 3.2'de `KARAR_*` değerlerine bağlandı; kapı / güç / Kur'an kodu komut satırından değil bu sabitlerden okur) yazılır.
2. §8.2 kapısı (AÇIK-10 / AÇIK-11 md. 109 / md. 108 ile seçildi; sürüm 4 denetlendikten sonra; 8 koşul, Kart 6 (b) seçilirse ayrıca K6 kol kapısı) → `ciktilar/aile3/t3_kapi_onkayit.json` (SHA ‹…›). Düşerse kullanıcıya dönülür.
3. §8.3 güç ölçümü → `ciktilar/aile3/t3_guc_onkayit.json` (SHA ‹…›); §8.5 tablosu ve §8.4 çelişki notunun ölçüm satırları §8.1 kuralıyla doldurulur (md. 78 cümlesi değişmez; md. 106c).
4. Karıştırılmış gerçek iskelet denemesi (K-3 §13.3a emsali; Kur'an harflerini okur; S değeri raporlanmaz) — **dondurma kartıyla birlikte** kullanıcıya sorulur.
5. Denetçi denetimi (ön-kayıt + betik). 6. **Dondurma (Seviye 3):** `tablolar/aile3_t3_parmak.json` (SHA ‹…›), içinde betikler, bu metin, girdi dosyaları ve akış SHA'ları (§3.1), kapı ve güç çıktıları.
7. **Gerçek koşu (Seviye 3, T2'den sonra, oturumun tek koşusu):** `AILE3_A1_KOSU_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/aile3_t3.py --kuran`;
   çıktı `ciktilar/aile3/t3_sonuc.json` (SHA'ya giren; süre `t3_sonuc.gunluk.json`'da, D-10); ardından denetçi koşu denetimi; kayıt §16.3.

## §14 Sapma usulü
Dondurmadan sonra bu metin ve betikler değişmez. Her değişiklik: (i) gerekçe, (ii) sonucun görülüp görülmediği, (iii) etkilenen hücreler ile §16'ya "sapma" olarak
yazılır; Seviye 3 kullanıcı kararı (md. 58c). Sonuç görüldükten sonraki değişiklik ana hükmü değiştirmez; yalnız betimleme kolu olur. Dondurma öncesi sürüm farkları
sapma değildir, günlükte ve §16.1'de listelenir. §8.2 / §8.3 çıktısı görüldükten sonra §8.1 eşiği, §8.2 kapısı, D_MIN, karıştırma kipi (kapsam ya da komşu sınıf; md. 109), sınıf tanımı, kesişim biçimi (md. 108), Markov model havuzu (md. 110b), betiğin karar sabitleri (`KARAR_KESISIM`, `KARAR_KARISTIRMA`) ve tasarım değiştirilirse bu bir
sapmadır. md. 108 / 109 / 110'un kendisini dondurmadan önce değiştirmek de yeniden açmadır (Seviye 3).

## §15 Açık noktalar (dizin; kartların tam metni §17'de)

**Karara bağlananlar:** AÇIK-7 → "(c) İkinci karşılaştırma" (md. 106a) · AÇIK-1/2 → "(c) Her aşama ayrı aile" (md. 106b) · AÇIK-8 → "(b) md. 78 cümlesi aynen" (md. 106c) ·
AÇIK-9 → "(b) md. 28g aynen" (md. 107; kapıya 8. koşul) · **AÇIK-11 → "(c) Aynı ya da katı periyot" (md. 108; `kat_P`)** · **AÇIK-10 → "(b) Komşu tür korunarak" (md. 109;
`komsu_sinif`; birim rasm-2 token, itiraz edilmedi)** · **AÇIK-3 → "(b) Hiç hesaplanmasın" (md. 110a; md. 78'den kısmi sapma)** · **AÇIK-6 → "(a) Tek model" (md. 110b)**.
Seçilmeyenler: AÇIK-11 "yalnız iki p", "iki p + aynı periyot" (md. 108); AÇIK-10 "sûre içi serbest", "sûre içi, ayet son sözcüğü yerinde" (md. 109); AÇIK-3 "betimleme (md. 78
aynen)", "yalnız SHA" (md. 110a); AÇIK-6 "sûre başına model", "Markov-3" (md. 110b).

| Nokta | Konu | Seviye | Bağımlılık / sıra gerekçesi |
|---|---|---|---|
| AÇIK-4 | Ayrıştırma kolları: (a) K5 + K6′ (ayet son sözcükleri çıkarılmış) + K7 · (b) K5 + K6 (sürüm 3.2 tanımı; güç ≈ 0 uyarısı) + K7 · (c) kol yok; yorum tabloları (§9.2); sürüm 3.3'te matematikçi kart 5 ile yeniden yazıldı | 2 | md. 109 ile açıldı; yalnız (b)'de K6 kol kapısı (D3v) |
| AÇIK-5 | Ham kol (K3) koşulsun mu (iskelet, dişli karar gereği koşulur) | 2 | — |
| V paketi | V-1 güç eşiği + kapı (iki null, `kat_P`, komşu sınıf, 8 koşul), V-2, V-4, V-5, V-6 (kenar tokenları), V-7 (koşulamayan tekrar kuralı), V-8 ((iii) düşünce ek betimleme), V-9 (ölçüt (iii) eşiği 0,179, ayrı madde) | 2 (toplu) | Son: kapı md. 107–110'u taşır; AÇIK-4'e bağlı ((b) seçilirse K6 kol kapısı) |
Açık ön-kayıt kotası (≤ 2): bu taslak bir yer tutar; yönetici öteki açık ön-kayıtları denetlemeli.

## §16 Sürüm geçmişi, çatal kaydı, sonuç

### 16.1 Sürüm geçmişi
- Sürüm 0 (2026-12-08, kriptolog, 385429a5): ilk taslak; `aile3_t3.py` iskeleti SHA256 4f570b2f…; duman çıktıları `t3_duman_D2_rho0.json` 37b8efd8…, `t3_duman_D1_rho0.json` f4979f2f…,
  `t3_duman_D2_S1_10.json` 83837775…, `t3_duman_D2_B999_sure.json` 066d1dab….
- Sürüm 1 (2026-12-08, kriptolog): denetim D-1…D-13 ve matematikçi M1–M10 işlendi (günlük, belge başı). `aile3_t3.py` sürüm 1 SHA256 0f9ae6783b7a1634493dbb627fb908f3f54ada960848578d080ae0fcc006bed4: `t3_A_dmin` + `--dmin`
  zorunlu (varsayılan yok), `karar(r, B, q)`, `S2_ELS_atlama` şeması + `--atlama`, `sure_sn` ayrı günlük dosyasına (D-10), öz-sınama genişletildi.
- Sürüm 1.1 (2026-12-08, kriptolog): denetim Y-1…Y-4, Ö-1…Ö-6 ve matematikçi kartı 2 N1–N5 işlendi (günlük, belge başı). `aile3_t3.py` sürüm 1.1 SHA256 c20c091d6dfbfc32fd0fa2874e900114e66ab206770369bcfd2471224dd8cc70:
  öz-sınamada atlama denetimi −1 dolgusuyla kesin (Ö-1); `--dmin` 1..25 denetimi ve (B + 1) < q uyarısı (Ö-2; stderr, SHA'ya giren çıktı değişmez).
- Sürüm 2 (2026-12-08, kriptolog): md. 106a / b / c işlendi (günlük, belge başı); ikinci null tanımı (§6.3), kesişim kuralı (§6.4), §8.2 kapısı yeniden yazıldı; yeni açık noktalar
  AÇIK-10, AÇIK-11. `aile3_t3.py` sürüm 2 SHA256 b8abe319a6ea4798e8f18426cf552d7a82f3598371cc7d71195b9ed7e9e40010: `sozcuk_vekil`, `karar_kesisim`, `t3_test(…, nuller, tohum_s)`, `--null` (varsayılan iki), `--kesisim`
  (iki null kipinde zorunlu), `--dmin` isteğe bağlı (varsayılan D_MIN = 1), `oz_sinama_2`; tek null (`markov`) kipinde dönüş sözlüğü ve özet alanları sürüm 1.1 ile aynı.
- Sürüm 3 (2026-12-08, kriptolog): md. 107, denetim rapor 2 (Z-1…Z-4, Ö-1…Ö-7; Z-5 yöneticide) ve matematikçi kartı 3 (S4-1…S4-5) işlendi (günlük, belge başı); Kart 10 yeniden
  yazıldı (S4-1 birleşti), Kart 11 düzeltildi, Kart 5 karara bağlandı. `aile3_t3.py` sürüm 3 SHA256 0b7c2be8f3f65154eb2575c78448ae3b65932a72cfff9739c6b373d8200f0cd9: koşulamadı
  kuralı (`_ozet`, `karar_null`, `karar_kesisim` → None; Z-3), komşu sınıf korumalı karıştırma seçeneği (`token_sinifi`, `komsu_sinif_sirasi`, `token_permutasyonu`, `--karistirma`),
  kenar sabit seçeneği (`--kenar-sabit`; S4-3), `t3_test(…, parca_no)` (Ö-3), `oz_sinama_3`; varsayılan yollarda dönüşler ve çıktılar sürüm 2 ile bayt aynı.
- Sürüm 3.1 (2026-12-08, kriptolog): denetim rapor 3 (Z-1…Z-4, Ö-1…Ö-3; Z-5 yöneticide) ve matematikçi kartı 4 (S1.2, S2.4, S3, S4-1…S4-5) işlendi (günlük, belge başı); Kart 10
  metin düzeltmeleri, Kart 11'e denetçi satırı, Kart 8'e Ö-2, Kart 9'a V-8 / V-9. `aile3_t3.py` sürüm 3.1 SHA256 e52683d970d846133bbda0cb6af85dd53fbc30a2b24b9ecc0072c15c8b52c3cc: `_ozet` tam eşitlik
  dejenerelik denetimi (Z-4), `oz_sinama_3_1` (Z-4 örneği, Ö-1 çoklu tohum); dejenerelik yokken dönüşler ve çıktılar sürüm 3 ile bayt aynı.
- Sürüm 3.2 (2026-12-08, kriptolog): md. 108 ve md. 109 işlendi (günlük, belge başı); §6.3 / §6.4 / §7 / §8 tek anlamlı (kapı 8 koşul, komşu sınıf + `kat_P`); K6 iki null'u ve
  K5 / K7 parça kuralı yeniden yazıldı (§9.2); Kart 10 ve 11 karara bağlandı; Tur 3 kartları (4, 6, 7) md. 106–109 ışığında güncellendi, Kart 8 ve 9 kısaca. `aile3_t3.py` sürüm 3.2
  SHA256 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22: `KARAR_KESISIM = "kat_P"`, `KARAR_KARISTIRMA = "komsu_sinif"`, `KESISIM` / `KARISTIRMA` bunlara bağlı,
  `oz_sinama_3_2`; komut satırı varsayılanları değişmedi; çıktılar sürüm 3.1 ile bayt aynı.
- Sürüm 3.3 (2026-12-08, kriptolog): md. 110 işlendi (Kart 4 / 7 karara bağlandı); matematikçi kart 5 ve denetçi rapor 4 işlendi (günlük, belge başı); Kart 6 yeniden yazıldı
  ((a) K5 + K6′ + K7, geri çekilme kuralıyla · (b) K5 + K6 sürüm 3.2 + K7, güç uyarısıyla · (c) kol yok); §9.2 kollarda ortak kurallar, kesim tohumu, K6 Markov köprüsü, yorum
  tabloları cümle kuralıyla. **Betik değişmedi** (sürüm 3.2, SHA256 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22).

### 16.2 Sentetik denemeler (çatal kaydı; dürüst)
Hepsi `aile3_t3.py --sentetik` ya da `--oz-sinama`, sentetik parça boyları, Kur'an verisi okunmadı.
**Sürüm 0** (tasarım denemelerden önce yazıldı — öz-beyan; tek commit olduğu için git geçmişiyle doğrulanamaz, denetçi §9):
| Deneme | Sonuç | Çıktı |
|---|---|---|
| `--oz-sinama` | c_havuzlu ≡ otokor; t3_A farkı 0; üç parçalı elle hesap farkı 0; B = 19'da karar ≡ T14 kuralı (2000 / 2000) | ekran |
| `--kuran` | durdu (kapalı) | ekran |
| D2, ρ = 0, R = 1, B = 3 | çalışma sınaması | ekran |
| D2, ρ = 0, R = 40, B = 19 | yanlış alarm 3/40 = 0,075 | `t3_duman_D2_rho0.json` |
| D1, ρ = 0, R = 40, B = 19 | yanlış alarm 2/40 = 0,05 | `t3_duman_D1_rho0.json` |
| D2, S1 VIG blok, ρ = 0,10, R = 20, B = 19 | güç 20/20, P* = 7 | `t3_duman_D2_S1_10.json` |
| D2, ρ = 0, R = 2, B = 999 | süre sınaması | `t3_duman_D2_B999_sure.json` |

**Sürüm 1** (betik değişiklikleri denemelerden önce yazıldı; D_MIN değeri seçilmedi, hiçbir deneme bir değer seçmek için yapılmadı):
| Deneme | Amaç | Sonuç | Çıktı (SHA256) |
|---|---|---|---|
| `--oz-sinama` | yeni öğelerin birebirliği | t3_A_dmin(·, 1) ≡ t3_A (fark 0,0); D_MIN 12 / 21 her P'de tanımlı; S2_ELS_atlama aralığı tam 50; karar örnekleri (q 20 / 40 / 180; B 99 / 999) doğru; eski denetimler aynı | ekran |
| `--kuran`; `--sentetik` `--dmin`'siz | kapalılık / zorunluluk | ikisi de durdu | ekran |
| `t3_A_dmin` ↔ matematikçinin `mt_sentetik.t3_A_dmin` | aynı tanım mı | 50 rastgele c × D_MIN {1, 12, 21}: en büyük fark 0,0 | ekran |
| D2, S1 VIG, ρ = 0,10, R = 20, B = 19, `--dmin 1` | sürüm 0 duman koşusunun yeniden üretimi | `ayrinti` (S0, r, P*, parça, harf) sürüm 0 dosyasıyla (83837775…) birebir aynı; red 20/20 | `t3_v1_tekrar_D2_S1_10.json` a07e33cf5b05bb40a25f87db8cefc26dab6d0f00467e1100c0c5e4147419740d |
| D2, S2_ELS_atlama, a = 20, ρ = 0,05, R = 2, B = 9, `--dmin 21` | yeni şemanın çalışma sınaması (güç değil) | çalıştı; 0/2 red — **B = 9, q = 20: (B + 1) < q, red tanım gereği imkânsız** (Ö-2); sonuç bilgi taşımaz | `t3_v1_duman_atlama20.json` 403ea22a7eab7398fb096f557b14d9011c559a79ec5f0dd4bfb8f54552ac59bb |
| aynı komut ikinci kez, başka çıktı adıyla | D-10 tekrarlanabilirlik | SHA aynı (403ea22a…); geçici dosya silindi | — |
Süreler `*.gunluk.json` dosyalarında (SHA kaydına girmez). Etiket: duman / birebirlik denemesi; güç tablosu değildir.

**Sürüm 1.1** (betik değişiklikleri Ö-1 / Ö-2; yeni deneme yok, yalnız yeniden üretim):
| Deneme | Amaç | Sonuç |
|---|---|---|
| `--oz-sinama` | Ö-1 sonrası bütün alanlar | hepsi doğru; `atlama_sayi_tam_400_aralik_kumesi_50`: true; öteki alanlar sürüm 1 ile aynı |
| `--sentetik --dmin 0`, `--dmin 26`; `--kuran` | Ö-2 aralık denetimi; kapalılık | üçü de durdu |
| `t3_v1_tekrar_D2_S1_10` komutu (`--dmin 1 … --R 20 --B 19`), geçici çıktı adıyla | betik 1.1 ile yeniden üretim | `cmp` **bayt eşit** (a07e33cf…); geçici dosya silindi |
| `t3_v1_duman_atlama20` komutu (`--dmin 21 … --R 2 --B 9`), geçici çıktı adıyla | betik 1.1 ile yeniden üretim; Ö-2 uyarısı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı göründü; geçici dosya silindi |

**Sürüm 2** (betik değişiklikleri denemelerden önce yazıldı; AÇIK-10 / AÇIK-11 seçenekleri hiçbir sentetik çıktı görülmeden yazıldı; kapı ve güç koşusu yok):
| Deneme | Amaç | Sonuç | Çıktı (SHA256) |
|---|---|---|---|
| `--oz-sinama` | sürüm 2 öğeleri | sürüm 1.1 alanlarının hepsi aynı değerlerle doğru; 11 yeni `s2_*` alanı doğru: sözcük vekilinde harf çok-kümesi ve boy korunur, token permütasyonu ve token içi sıra (baştaki / sondaki / ardışık boşlukla, boş token'la), aynı tohum → aynı vekil, tek token'lı parça → vekil = gözlenen, D_MIN varsayılanı 1 ve t3_A ile fark 0,0, kesişim örnekleri (q 20; B 999 r 49/50, B 99 r 4/5; aynı / katı P*) doğru, iki null kipinde Markov ve sözcük kolları tek null kipleriyle aynı, p_∩ = max | ekran |
| `--kuran`; `--null iki` `--kesisim`'siz; `--kesisim yok`; `--dmin 26` | kapalılık / zorunluluk / aralık | dördü de durdu | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu, `--null markov --dmin 1` ve `--null markov` (`--dmin`'siz; varsayılan 1), geçici çıktı adlarıyla | sürüm 2 ile bayt eşit yeniden üretim | ikisi de `cmp` **bayt eşit** (a07e33cf…); geçici dosyalar silindi | — |
| `t3_v1_duman_atlama20` komutu, `--null markov --dmin 21`, geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| D2, ρ = 0, R = 1, B = 9, `--null iki --kesisim iki_p` | iki null yolunun işlerliği (kalibrasyon değil) | çalıştı; **B = 9, q = 20: red tanım gereği imkânsız**, sonuç bilgi taşımaz; betik her tekrarda ayrıntıyı (p'ler dahil) ekrana basar; ekran çıktısı okunmadı, yalnız özet satırına bakıldı (red_orani 0,0) — öz-beyan, süzme gösterilemez (Ö-1; yalnız sentetik, körlüğe etkisi yok); aynı komut ikinci kez → bayt eşit (geçici dosya silindi) | `t3_v2_duman_iki_D2_rho0.json` 0bb5ff91774d6583c7de01c5be6fb6f17f098c82c5305cd0479671ff1df9e5b8 |
| D2, ρ = 0, R = 1, B = 49, `--null markov` ve `--null sozcuk` (çıktı yazılmadı; ekran çıktısı atıldı) | yalnız süre (§8.2 maliyet kestirimi) | ≈ 6,5 sn / ≈ 2,9 sn (metin üretimi dahil) | — |
Çatal notu: bu sürümde tasarım seçimi için hiçbir sentetik deneme yapılmadı; işlerlik ve süre koşuları dışında koşu yok.

**Sürüm 3** (betik değişiklikleri denemelerden önce yazıldı; komşu sınıf tanımı ve kenar kuralı hiçbir T3 çıktısı görülmeden yazıldı; **kapı, güç ya da komşu sınıflı T3 koşusu yok**;
bütün koşularda standart çıktı `/dev/null`'a yönlendirildi):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` | sürüm 3 öğeleri | sürüm 1.1 ve 2 alanlarının hepsi aynı değerlerle doğru; yeni `s3_*` alanları doğru: koşulamadı (denetçinin gösterimi: boşluksuz 3 parça, sözcük null'u, B = 19 → `kosulamadi`, p None, `karar_null` None, `karar_kesisim` None üç biçimde ve ters sırada, `p_kesisim` None; aynı girdide Markov kolu koşuldu); komşu sınıf: sınıf tanımı örnekleri (ال, و + ال, ال'siz, "ل ا" ال sayılmaz, boş token), 30 vekilde komşu sınıf çift sayımları ve ilk / son sınıf korunur, token permütasyonu, 20 vekilde harf akışı = tokenların pm sırasıyla birleşimi (token içi sıra), aynı tohum → aynı vekil; 8 tokenlık dizi (sınıf dizisi A B A B A C A B): geçerli 432 dizilişin 432'si görüldü, geçersiz 0, 30 000 çekilişte ki-kare p = 0,0156 (önceden konan eşik 0,001); kenar sabit iki kipte ilk / son token yerinde; `parca_no = [1, 2, 3]` ⇔ varsayılan, farklı numara → farklı vekil | ekran |
| `--kuran`; `--karistirma xx`; `--null markov --karistirma komsu_sinif`; `--null markov --kenar-sabit` | kapalılık / seçenek denetimi | dördü de durdu | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu, `--null markov --dmin 1` ve `--null markov` (varsayılan D_MIN), geçici çıktı adlarıyla | sürüm 3 ile bayt eşit yeniden üretim | ikisi de `cmp` **bayt eşit** (a07e33cf…); geçici dosyalar silindi | — |
| `t3_v1_duman_atlama20` komutu, `--null markov --dmin 21`, geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| `t3_v2_duman_iki_D2_rho0` komutu (`--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9`), geçici çıktı adıyla | sürüm 2 iki null çıktısının bayt eşit yeniden üretimi | `cmp` **bayt eşit** (0bb5ff91…); geçici dosya silindi | — |
| Karıştırma fonksiyonu, kayda girmeyen çalışma dosyasında (`/tmp`): 8 tokenlık dizide 3 tohum × 150 000 çekiliş; 10 sınıflık 3 sınıflı dizide 100 000 çekiliş | Euler karıştırmasının düzgünlüğü (öz-sınamadan bağımsız ek sınama) | ki-kare p 0,40 / 0,40 / 0,76 (432 dizilişin hepsi); 30 / 30 geçerli sınıf dizisi, geçersiz 0, p 0,54 | — |
| Karıştırma fonksiyonu, 6000 tokenlık rastgele sınıf dizisi, 20 vekil | süre (§6.3 maliyet) | ≈ 4,5 ms / vekil | — |
| `anahtar_denetim.py` (`PYTHONHASHSEED=0`) ↔ taban | denetçi Z-5 bilgisi (taban yenilenmedi; yöneticinin Seviye 1 işi) | `taranan anahtar/sabit: 83654` (taban 83629; sürüm 2 sonrası 83648; bu sürüm +6 — betiğe ve belgeye eklenen Arapça harf yorumları / listeleri; kaynak dosyaya göre ayrıştırılmadı; belge bitince yeniden koşuldu, aynı), BOZUK 258 = 258 | ekran |
| `turkce_denetim.py` (`tablolar/`), `boyut_denetim.py` | proje denetimleri | 0 karşılıksız kök, okunan ayette tabloda olmayan kök 0; boyut rc 0 | ekran |

**Sürüm 3.1** (betik değişikliği denemelerden önce yazıldı; **kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yok**; bütün koşularda standart çıktı `/dev/null`'a yönlendirildi):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` | sürüm 3.1 öğeleri | sürüm 1.1, 2 ve 3 alanlarının hepsi sürüm 3 betiğinin çıktısıyla **aynı değerlerde** (alan alan karşılaştırıldı); yeni `s31_*` alanları doğru: denetçinin dejenere örneği (24 sütunun 0'ında ss tam 0 → eski kural yakalamazdı) → koşulamadı, p None, `karar_null` None, `karar_kesisim` None; tek satırı bozulmuş eşi koşuldu; komşu sınıf düzgünlüğü dört ek tohumla ki-kare p 0,4046 / 0,9252 / 0,3389 / 0,8305, her tohumda 432 / 432 diziliş, geçersiz 0; `False` alan yok | ekran |
| `--kuran` | kapalılık | durdu (rc 1) | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu, `--null markov --dmin 1` ve `--null markov` (varsayılan D_MIN), geçici çıktı adlarıyla | sürüm 3.1 ile bayt eşit yeniden üretim | ikisi de `cmp` **bayt eşit** (a07e33cf…); geçici dosyalar silindi | — |
| `t3_v1_duman_atlama20` komutu, `--null markov --dmin 21`, geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| `t3_v2_duman_iki_D2_rho0` komutu (`--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9`), geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (0bb5ff91…); geçici dosya silindi | — |
| `--null iki --kesisim kat_P --karistirma komsu_sinif --kenar-sabit --dil D2 --oran 0 --R 1 --B 9`, sürüm 3 ve sürüm 3.1 betiğiyle, geçici çıktı adlarıyla | Z-4'ün komşu sınıf yolunu değiştirmediğinin sınaması (işlerlik; B = 9, q = 20: red tanım gereği imkânsız, sonuç bilgi taşımaz; çıktı okunmadı) | iki çıktı `cmp` **bayt eşit**; geçici dosyalar silindi | — |
Çatal notu: tasarım seçimi için hiçbir sentetik deneme yapılmadı. Z-5 (anahtar denetimi tabanı) bu sürümde koşulmadı.

**Sürüm 3.2** (betik değişikliği denemelerden önce yazıldı; **kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yok**; bütün koşularda standart çıktı `/dev/null`'a yönlendirildi):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` | sürüm 3.2 öğeleri | sürüm 1.1, 2, 3 ve 3.1 alanlarının hepsi sürüm 3.1 betiğinin çıktısıyla **aynı değerlerde** (alan alan karşılaştırıldı); yeni `s32_*` alanları doğru: `KARAR_KESISIM` = kat_P, `KARAR_KARISTIRMA` = komsu_sinif, `KESISIM` / `KARISTIRMA` bunlara eşit, ikisi de seçenek listelerinde; kat_P örnekleri 7/7, 7/14, 7/21 geçer; 14/21, 21/14, 2/25 geçmez; 7/14 ama r = 5 (B = 99) geçmez | ekran |
| `--kuran` | kapalılık | durdu (rc 1; ileti md. 108 / 109'u anar) | ekran |
| `--sentetik --karistirma xx`; `--sentetik --null iki` (`--kesisim`'siz) | seçenek denetimi | ikisi de durdu (rc 1; iletiler karar değerlerini anar) | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu, `--null markov --dmin 1` ve `--null markov` (varsayılan D_MIN), geçici çıktı adlarıyla | sürüm 3.2 ile bayt eşit yeniden üretim | ikisi de `cmp` **bayt eşit** (a07e33cf…); geçici dosyalar silindi | — |
| `t3_v1_duman_atlama20` komutu, `--null markov --dmin 21`, geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| `t3_v2_duman_iki_D2_rho0` komutu (`--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9`), geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (0bb5ff91…); geçici dosya silindi | — |
| `--null iki --kesisim kat_P --karistirma komsu_sinif --kenar-sabit --dil D2 --oran 0 --R 1 --B 9`, sürüm 3.1 ve sürüm 3.2 betiğiyle, geçici çıktı adlarıyla | karar sabitlerinin seçilen yolu değiştirmediğinin sınaması (işlerlik; B = 9, q = 20: red tanım gereği imkânsız, sonuç bilgi taşımaz; çıktı okunmadı) | iki çıktı `cmp` **bayt eşit**; geçici dosyalar silindi | — |
Çatal notu: tasarım seçimi için hiçbir sentetik deneme yapılmadı; K6 / K5 tanımları sonuç görülmeden yazıldı.

**Sürüm 3.3** (betik değişmedi, SHA256 63a2b1d4…bcb22; **kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yok**; koşular yalnız yeniden üretim; standart çıktı `/dev/null`'a):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` | betik değişmedi; öz-sınama geçiyor mu | `s32_karar_sabitleri_md108_md109_dogru` true; `s31_*` alanları true (ki-kare p 0,4046 / 0,9252 / 0,3389 / 0,8305; 432 / 432; geçersiz 0); `kat_P` örnekleri 7/7, 7/14, 7/21 true, 14/21, 21/14, 2/25 ve 7/14 r = 5 false (beklenen); `veri/` açılmadı | ekran |
| `--kuran` | kapalılık | durdu (rc 1) | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu (`--null markov --dmin 1 … --R 20 --B 19`), geçici çıktı adıyla | bayt eşit yeniden üretim | `cmp` **bayt eşit** (a07e33cf…); geçici dosya silindi | — |
| `t3_v1_duman_atlama20` komutu (`--null markov --dmin 21 … --R 2 --B 9`), geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| `t3_v2_duman_iki_D2_rho0` komutu (`--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9`), geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (0bb5ff91…); geçici dosya silindi | — |
| `--null iki --kesisim kat_P --karistirma komsu_sinif --kenar-sabit --dil D2 --oran 0 --R 1 --B 9`, geçici çıktı adıyla | seçilen yolun işlerliği (B = 9: red tanım gereği imkânsız; çıktı okunmadı) | çalıştı (rc 0); geçici dosya silindi | — |
Çatal notu: tasarım seçimi için hiçbir sentetik deneme yapılmadı; K6′, ortak kol kuralları ve D3v kısa ayet rejimi sonuç görülmeden yazıldı.

### 16.3 Sapma ve sonuç
(boş — dondurma ve koşu yapılmadı)

## §17 Kullanıcı kart sırası

Kota: tur başına en çok 3 kart (CLAUDE.md, md. 58c); Seviye 3'ler tek tek. Örnek Arapça metinler `metin_taban.metin(s, a, "ana")` ham baytı; mealler `notlar/okuma_metni.json`
`meal` alanı. Kartlar kriptoloğun önerisidir; karar kullanıcınındır. Seçenekler kart içinde (a)/(b)/(c) sırasıyla dizilir, eğilim ve görüş satırlarında **adıyla** anılır (Y-3).
**Sıra ve bağımlılık (sürüm 3.3):**
- **Tur 1 — karara bağlandı (md. 106):** Kart 1 AÇIK-7 → "(c) İkinci karşılaştırma" (106a) · Kart 2 AÇIK-1/2 → "(c) Her aşama ayrı aile" (106b) · Kart 3 AÇIK-8 → "(b) md. 78 cümlesi aynen" (106c).
  Kart metinleri sürüm 1.1 §17'de (git `fb35a106`); bu belgeden çıkarıldı.
- **Tur 2 — karara bağlandı (md. 107, 108, 109):** Kart 5 AÇIK-9 → "(b) md. 28g aynen" (md. 107; kapıya 8. koşul, D3c iskelet izdüşümü; kart metni sürüm 2 §17'de, git `133cf7d3`) ·
  **Kart 11 AÇIK-11 → "(c) Aynı ya da katı periyot" (md. 108; `kat_P`)** · **Kart 10 AÇIK-10 → "(b) Komşu tür korunarak" (md. 109; `komsu_sinif`; birim rasm-2 token, itiraz
  edilmedi)**. Kart 10 ve 11'in metinleri sürüm 3.1 §17'de (git `32cd4397`); bu belgeden çıkarıldı.
  Kayıt satırları (Kart 5): **Matematikçi (kart 3, md. 107 sonrası; aynen):** "md. 28g aynen, kapının 8. koşuluyla; ancak 8. koşul D3c'nin uyumunu taşıdığı için S4-1 çözülmeden büyük
  olasılıkla düşer." **Denetçi (rapor 2 §6):** kart sürüm 2 denetimi bitmeden soruldu (kullanıcı: "Devam edelim"); usul ihlali değil, kayıtlı istisna; geriye dönük denetimde kart
  kullanıcıyı yanıltacak hata içermiyor; küçük kusur: Sade cümle yalnız K1'i anlatıyordu, (b) K2'yi de kapsar.
  Kayıt satırları (Kart 10 / 11; KARARLAR md. 108 / 109 ile aynı): Kart 11 — kriptolog (c), matematikçi (c) zayıf, denetçi tercihsiz. Kart 10 — kriptolog ve matematikçi (b), denetçi
  tercihsiz; kayıttaki açık uyarı (öngörü, ölçülmedi): (b) uyumun ≈ %85–90'ını taşır, kapı D3b / D3c / 8. koşulda (iii)'te büyük olasılıkla yine düşer (kesişim yanlış alarmı
  ≈ 0,06–0,07); kapı düşerse tasarım donmaz, kullanıcıya dönülür; (iii) eşiği sonradan gevşetilmez, kapıdan önce Kart 9 V-9'da ayrıca sorulur.
- **Tur 3 — Kart 4 ve Kart 7 karara bağlandı (md. 110); Kart 6 açık:** **Kart 4 AÇIK-3 → "(b) Hiç hesaplanmasın" (md. 110a; md. 78'den kısmi sapma)** · **Kart 7 AÇIK-6 → "(a) Tek
  model" (md. 110b)**. Seçilmedi: Kart 4 "(a) Betimleme (md. 78 aynen)", "(c) Yalnız SHA" (md. 110a); Kart 7 "(b) Sûre başına model", "(c) Markov-3" (md. 110b). Kart 4 ve 7'nin
  metinleri sürüm 3.2 §17'de (git `ef2e4c12`); bu belgeden çıkarıldı.
  Kayıt satırları (Kart 4 / 7; KARARLAR md. 110 ile aynı): Kart 4 — kriptolog ve matematikçi (b), denetçi tercihsiz. Kart 7 — kriptolog ve matematikçi (a). KARARLAR notu: iki kart
  md. 109 sonrası matematikçi / denetçi görüşü yazılmadan soruldu; görüşler sonradan geldi, eğilimler değişmedi:
  **Matematikçi (kart 5 S4, Kart 4; aynen):** "Hiç hesaplanmasın: md. 106b Aşama 3'ü ayrı aile yaptı, T4 iki karşılaştırmalı (komşu sınıf + `kat_P`) düzende hiç kalibre edilmedi; Aşama 1'de görülecek değer yorumlanamaz ve tek etkisi Aşama 3'ün körlüğünü bozmak olur."
  **Matematikçi (kart 5 S4, Kart 7; aynen):** "Tek model: Markov-2'nin sûreler arası heterojenlikten gelen küçük periyot yanlılığı md. 108 gereği karara ancak sözcük karşılaştırması aynı ya da katı periyotta da yanlıysa geçer, sözcük karşılaştırması sûre başına harf sıklığını birebir taşıdığı için bu beklenmez; yine de `kat_P`'de P = 2 on iki periyotla ilişkili olduğundan son sözü kapının iki heterojen koşulu verir ve düşerse model değişikliği sapma olarak sorulur."
  **Kart 7 metnindeki iki gerekçe düzeltmesi (denetçi rapor 4 Ö-2, Ö-3; karar sonrası kayıt, seçenekleri ve kararı değiştirmez):** (1) "Heterojen koşullar uyum içermeyen D2 tabanlı
  olduğundan ikinci karşılaştırmanın orada yanlı olması beklenmez" cümlesinin gerekçesi eksikti: D2 boşluk dahil 2. derece Markov zinciridir, sözcük sınırı ötesi harf bağımlılığı
  vardır ve komşu sınıf bunu yalnız kısmen taşır; kapı koşulu 2 ve 6–7 bunu sınar (öngörü, ölçülmedi). (2) "md. 109'dan sonra heterojenliği ikinci karşılaştırma taşıdığı" →
  "md. 106a'dan beri": sûre başına harf sıklığını taşıma sûre içi karıştırmadan gelir (serbest kipte de vardı).
  **Kart 6 gitme şartı (kriptolog önerisi):** Kart 6 sürüm 3.3'te yeniden yazıldı. K6′ matematikçinin önerisidir, ama §9.2'deki yazımı (ortak kol kuralları, kesim tohumu, yorum
  tabloları, (b)'nin Markov köprüsü, D3v kısa ayet rejimi) kriptoloğundur ve kimse görmedi → Kart 6, denetçinin sürüm 3.3 denetiminden sonra gider (matematikçinin yazıma bakması
  isteğe bağlı).
- **Tur 4:** Kart 8 (AÇIK-5) → Kart 9 (V paketi; **son**, çünkü kapı md. 107–110'u taşır ve K6 kol kapısı Kart 6'ya bağlıdır).

### Tur 3

**Kart 6 — AÇIK-4: Olumlu sonucu doğal kaynaklardan ayırma kolları (Seviye 2; md. 109 ile açıldı; sürüm 3.3'te matematikçi kart 5 ve denetçi rapor 4 ışığında yeniden yazıldı).**
Örnek 55:13 فَبِأَىِّ ءَالَآءِ رَبِّكُمَا تُكَذِّبَانِ ("Öyleyse ikiniz de Rabbinizin hangi nimetlerini yalanlarsınız?") — Rahmân sûresinde aynı ayet tekrar tekrar gelir (nakarat). 37:1–2 وَٱلصَّٰٓفَّٰتِ صَفًّۭا · فَٱلزَّٰجِرَٰتِ زَجْرًۭا
("Saf saf dizilenlere andolsun, sürüp azarlayanlara,") — ayet sonu kafiyesi: iki ayetin son sözcükleri صَفًّۭا ve زَجْرًۭا aynı sesle biter. (a)'daki K6′ bu son sözcükleri
akıştan çıkarır, kalan akış وَٱلصَّٰٓفَّٰتِ فَٱلزَّٰجِرَٰتِ … olur; (b)'deki K6 onları karşılaştırma metinlerinde yerinde tutar. (Arapça `metin_taban.metin(s, a, "ana")` ham baytı; mealler
`notlar/okuma_metni.json` `meal` alanı.)
**Bu kart neden yeniden yazıldı (matematikçi kart 5; sade):** Sürüm 3.2'deki K6, kafiyeyi sahte metinlerde yerinde tutmak için her ayetin son sözcüğünü sabitliyor, öteki sözcükleri
yalnız kendi ayeti içinde ve yan yana uyumu bozmadan karıştırıyordu. Matematikçi, bilinen bir dizi teoremine dayanarak şunu gösterdi (aritmetik; Kur'an'da ölçülmedi): bu kısıtlar
birlikte konunca çoğu ayette sözcüklerin dizilişi neredeyse tek kalır, yani "sahte" metin gerçek metnin hemen hemen aynısı olur. Bu en çok kafiyenin en güçlü olduğu kısa ayetli
sûrelerde olur. Sonuç: o K6 hemen her durumda "ayırt edilemedi" der, "hepsi geçti" satırına fiilen ulaşılamaz ve "ayırt edilemedi" sonucu bir şey öğretmez. K6'nın ayrı deneme sınavı
(D3v) bunu göstermez: sınav yanlış alarmı ölçer, kontrolün gücünü ölçmez. Matematikçinin önerisi K6′: kafiyeyi sahte metne taşımak yerine **veriden çıkarmak** — her ayetin son
sözcüğünü atıp kalan metni ana testin aynı iki karşılaştırmasıyla sınamak (K5 ve K7 ile aynı mantık).
**Değişmeyen çerçeve (md. 106–110):** her kol ana kolun kuralını aynen kullanır: iki karşılaştırma (harf zinciri, tek model, md. 110b; sûre içi, komşu sınıf korumalı sözcük
karıştırma, md. 109), ikisinde p ≤ 0,05 **ve** en belirgin periyotlar aynı ya da katı (md. 108). Kollar aileye girmez (tek olumlu yorum "hepsi geçti"; kesişim–birleşim) ve
"kırılgan" etiketini tetiklemez (md. 107). md. 109'da "ayet son sözcüğü yerinde" seçilmediği için kafiye iki karşılaştırmanın ortak kör noktasıdır → kafiyeyi ayırabilen tek kol
K6′ / K6'dır. Komşu sınıf karıştırması 33:35 türü yan yana uyumu büyük ölçüde taşıdığından K7'nin yükü küçüldü ama bitmedi (öngörü, ölçülmedi).
- (a) **Üç kol: K5 + K6′ + K7, 8 durumlu yorum tablosu (§9.2).**
  **K5 nakarat çıkarılmış** — nakarat ayetleri çıkarılır; çıkarılan yer parça sınırıdır, iki karşılaştırma kalan bitişik ayet kesimlerinin içinde yapılır.
  **K6′ ayet son sözcükleri çıkarılmış** — her ayetin son sözcüğü çıkarılır; çıkarılan yer parça sınırı **değildir** (ayetin kalanı sonraki ayete bitişik akar; sınır sayılsaydı
  parçalar ayet boyuna iner, sahte metin yine gerçeğe yapışırdı). İki karşılaştırma ana kolunkilerin aynısıdır; yeni karşılaştırma olmadığı için ayrı deneme sınavı gerekmez.
  **K7 liste ayetleri çıkarılmış** — listeyi dilbilimci sonuç görülmeden dondurur; parça kuralı K5 ile aynı.
  **Geri çekilme kuralı (önceden yazılır, ayrıca sorulmaz):** K7 listesi dondurma anına kadar yazılmamışsa tablo K5 + K6′ ile kurulur (4 durum, §9.2).
  Bilinen sınırlar: sözcüklerin ≈ %8'i atılır (6236 ayet / ≈ 77 bin sözcük; aritmetik); birden çok sözcüklü kapanış kalıplarının yalnız son sözcüğü atılır; ayet sınırında yapay
  komşuluk oluşur (tek başına harf tekrarı üretmesi beklenmez; öngörü, ölçülmedi); ayet başı tekrarları (yemin dizileri, §9.1 madde 10) ayrılmaz. K6′ "kafiye sözcükleri
  çıkarılınca bileşen kalıyor mu?" diye sorar; "kafiyeli sahte metinlere karşı ayırt ediliyor mu?" diye sormaz.
- (b) **Üç kol: K5 + K6 (sürüm 3.2 tanımı) + K7.** K5 ve K7 (a)'daki gibi. K6 kafiyeyi sahte metinlerde yerinde tutar: sözcük tarafında her ayetin son sözcüğü yerinde, öteki
  sözcükler kendi ayeti içinde, komşu sınıf korunarak karıştırılır; harf zinciri tarafında her ayetin harf boyu ve son 2 harfi sabit, gövde bu iki harfe bağlanarak üretilir (§9.2).
  Yeni karşılaştırmalar oldukları için önce kendi deneme sınavından (kafiyeli yapay dil D3v, kısa ayet rejimiyle; K6 kol kapısı) geçmeli; geçmezse yalnız K6 düşer, tablo K5 + K7
  ile kurulur. Aynı geri çekilme kuralı: K7 listesi yoksa K5 + K6. **Uyarı (matematikçi kart 5):** bu K6'nın gücü neredeyse sıfırdır — kısa ayetli, kafiyeli sûreleri fiilen
  sınamaz, "ayırt edilemedi" sonucu bilgi taşımaz, "hepsi geçti" satırına K6 ile ulaşmak çok zordur (aritmetik gerekçe; öngörü, ölçülmedi).
- (c) **Kol yok:** olumlu sonuç yalnız "periyodik bileşen var" diye yazılır; nakarat, kafiye ve liste ayrılmaz.
**Maliyet (kestirim; öngörü, ölçülmedi):** gerçek koşuda her kol ≈ 3 dk (iki karşılaştırma × B = 999; denetçinin duman ölçümünden ölçekle, Kur'an boyunda). (a): K5 nakarat alanı
okunur, K6′ son sözcüğü atan küçük kod, K7 dilbilimci listesi + küçük kod; deneme sınavı yok. (b): K5 / K7 aynı + K6 için yeni kod (kısa ayet rejimli D3v, ayet ayet bağlanan harf
zinciri vekili, ayet içi komşu sınıf karıştırma) + K6 kol kapısı 500 tekrar ≈ 2,5–3 saat. (c): sıfır. Kollar için sentetik güç ölçümü (§8.3) yapılmaz; kolların gücü bilinmez
("ayırt edilemedi" açıklama kanıtı değildir, §9.2).
**Kartta seçenek olmayan yollar (isterseniz ayrı kart):** **K6-BC** — kafiyeyi yerinde tutan, ama sözcüklerin sûre içinde ayetler arasında da yer değiştirebildiği kesin bir
zincirleme karşılaştırma (Besag–Clifford MCMC); (b)'nin güç sorununu azaltması beklenir (öngörü, ölçülmedi), ama yeni kod, adım sayısının önceden sabitlenmesi ve kendi deneme
sınavı ister (ağır; matematikçinin ikinci tercihi) · **K5 + K7, K6'sız** (kafiye hiç ayrılmaz) · kafiyeyi ana karşılaştırmaya taşımak (md. 109'u yeniden açmak; Seviye 3) ·
"hepsi geçti" satırı için **"her kolun periyodu ana kolunkiyle aynı ya da katı"** ek şartı (matematikçi kart 5 S3(b), kendi deyişiyle zayıf öneri; şimdiki tanımda periyotlar yan
yana yazılır, şart değildir).
**Kriptolog eğilimi: (a)** — eğilimimi değiştirdim. Sürüm 3.2'de K6'yı kafiyeyi sahte metne taşıyan tek yol diye savundum; matematikçinin gösterdiği, o yolda sahte metnin gerçek
metnin kendisine dönüştüğüdür. Rastgele anahtar diliyle: anahtarı metnin kendisiyle denemek kontrol değildir — her seferinde "aynı" çıkar, hiçbir şey öğretmez. K6′ şüpheli kaynağı
(kafiye sözcüklerini) metinden söker ve kalanı, kapıdan geçecek aynı iki karşılaştırmayla sınar; K5 ve K7 ile aynı mantık, yeni karşılaştırma ve ek kapı yok. Bedeli sorunun
değişmesidir ("kafiye mi?" değil, "kafiye dışında da var mı?") ve kafiyenin son sözcük dışına taşan kısmının akışta kalmasıdır. (b)'yi önermiyorum; kafiyeyi yerinde tutma fikri
sizin için önemliyse doğru yol K6-BC'dir (ayrı kart). K7 gecikirse kural (a)'nın içindedir.
**Matematikçi (kart 5 S4; aynen):** "Üç kol, bir şartla: K6'nın sözcük tarafı yazıldığı hâliyle geçerli bir kesin test ama ayet içinde komşu sınıf korununca sahte metin çoğu ayette gözlenenin aynısı olur — en çok da kafiyenin güçlü olduğu kısa ayetli sûrelerde — bu yüzden K6 hemen her durumda 'geçmedi' der ve olumlu satıra fiilen ulaşılamaz; K6'yı K5 / K7 gibi 'ayet son sözcükleri çıkarılmış' kol olarak (ana iki karşılaştırmayla, ayrı deneme sınavı gerekmeden) kurmayı öneriyorum." (Kart 5'teki eğilim satırı: (a) üç kol, K6'nın yeniden tanımı şartıyla; K6′ tercihi, olmazsa K6-BC — bu kartın (a)'sı.)
**Denetçi (rapor 4; sürüm 3.2 tanımı için yazıldı; aynen):** "Kart 6 kullanıcıya gidebilir: Arapça ve mealler ham bayt eşit, maliyetler duman ölçümüyle tutarlı, K6'nın iki tarafı doğru tanımlanmış (sûre çift sayımları gerçekten korunur); yalnız (b) satırındaki 'K7 listesi gecikirse' ibaresi ya silinmeli ya da (a)'nın geri çekilme kuralı olarak ayrı yazılmalı (Ö-1); K5 tohumu ve K6 Markov kavşağı (Z-1, Z-2) kartı değil ön-kaydı ilgilendirir." Bağlam: satır sürüm 3.2 kartına yazıldı (K6 bugünkü (b)'deki tanımla); Ö-1 (a) ve (b)'nin içinde geri çekilme
kuralı olarak, Z-1 / Z-2 §9.2'de işlendi. K6′ tanımı ve sürüm 3.3 düzeltmeleri denetçinin sürüm 3.3 denetimini bekler. Denetçi rapor 0'ın sınırı ("K5 ve K6 kolları nakarat ve
fâsılayı ayırıyor, ama sûreler arası rejim farkını ayırmıyor.") (a) ve (b) için de geçerlidir. Önceki görüş satırları (matematikçi kart 1–3, denetçi rapor 0–1) sürüm 3.2 kartında
(git `ef2e4c12`).
Sade: "Test 'düzen var' derse, bunun tekrar eden ayetlerden, ayet sonlarındaki kafiyeden ya da sıralı listelerden gelip gelmediğini anlamak için şimdiden hangi ek kontrolleri
yazalım? Kafiye için iki yol var: kafiyeli son sözcükleri metinden çıkarıp kalan metne bakmak (a) ya da kafiyeyi karşılaştırma metinlerinde yerinde tutmak (b). Matematikçi, (b)'nin
bu metinde neredeyse hiçbir şey göremeyeceğini gösterdi, çünkü karşılaştırma metinleri gerçek metnin hemen hemen aynısı oluyor. (a) ucuzdur ve ek deneme sınavı istemez."

### Tur 4

**Kart 8 — AÇIK-5: Düzeltmesiz eski metinle kontrol ölçümü (ham kol, K3) (Seviye 2).**
Örnek yok: ana ile ham kol arasındaki fark 13 sûre ilk ayetinde toplam 25 harf ve 12:39 / 12:41'deki diştir (md. 83, 86); farkı göstermek için ham kol metni açılmalı, bu kart
için açılmadı. İskelet (md. 79) ve dişli (md. 83a) kolları karar gereği zaten koşulur; sürüm 0'daki "yalnız iskelet" seçeneği md. 83a'yı düşürdüğü için kaldırıldı (D-5).
- (a) **Koşulmaz:** ham kol koşulmaz (md. 83 ile yerine geçti).
- (b) **Betimleme olarak koşulur:** ham kol da betimleme olarak, iki karşılaştırmayla koşulur.
**Kırılgan etiketiyle ilişkisi (denetçi rapor 3 Ö-2):** (b) seçilirse ham kol da duyarlılık kolu olur ve md. 107 ("(b) md. 28g aynen"; md. 28g "bir kolda geçen") gereği, ana kol
"desteklenmedi" iken iki karşılaştırmada geçerse sonuç **"desteklenmedi — kırılgan"** etiketini alabilir (§2). Kapının 8. koşulu (D3c iskelet izdüşümü) yalnız iskelet kolunu (K1) sınar;
ham kol ana kolla aynı 29 sembollü harf akışını kullanır, ona ayrı kapı koşulu eklenmez.
**md. 108 / 109 sonrası (sürüm 3.2):** (b)'de ham kol ana kolun tasarımını aynen kullanır: komşu sınıf korumalı karıştırma (md. 109; sınıf ham akışın kendi harfleriyle, aynı kural) ve
"aynı ya da katı periyot" (md. 108); "kol geçti" = iki karşılaştırma + periyot şartı. Maliyet ≈ 3 dk gerçek koşu (kestirim) + ham akış SHA'sı zaten kayıtlı (§3.1); kapı 8 koşul kalır.
**md. 110 sonrası (sürüm 3.3):** (b)'de ham kol Markov-2 tek modelini (md. 110b) kendi akışının sûre içi üçlülerinden kurar (§3.2 kuralı); T4 ham kolda da hesaplanmaz (md. 110a).
**Kriptolog eğilimi: koşulmaz.** **Matematikçi: koşulmaz** (iskelet + dişli koşulur). **Denetçi:** "yalnız iskelet" seçeneğinin kalkmasını istedi (yapıldı); ham kol için görüş yok.
md. 109 sonrası matematikçi ve denetçi görüşü yok (matematikçi kart 5 ve denetçi rapor 4 bu kartı ele almadı).
Sade: "Ana ölçümün yanında, düzeltmeden önceki eski metinle de bir kontrol ölçümü yapalım mı? Fark yalnız birkaç sûre başındaki 25 harftir."

**Kart 9 — V paketi (Seviye 2, toplu onay önerisi; Kart 6'dan sonra; sürüm 3.2'de md. 108 / 109, sürüm 3.3'te md. 110 işlendi).**
Örnek yok: hepsi sentetik deneme ve hesap usulü.
- **V-1** Güç eşiği: kesişim kararının gücü, güç dillerinin (D1, D2, D3) hepsinde Clopper–Pearson alt sınırı ≥ 0,80 (R = 200 → ≥ 170 / 200; B_güç = 99); eşiğin kökeni "aranırken
  bulundu" (§8.1); md. 106c gereği güç cümlesini değil §8.5 tablosunu ve çelişki notunu doldurur. Kalibrasyon kapısı §8.2: iki null kesişimi, `kat_P` (md. 108), komşu sınıf
  karıştırma (md. 109), Markov-2 tek model (md. 110b); **8 sentetik koşul** (D1, D2, D3, D3b, D3c, heterojen γ 0,15 / 0,3, D3c iskelet izdüşümü — md. 107); D3v ana kapıda yok,
  Kart 6'da (b) seçilirse yalnız K6'nın kol kapısıdır (kısa ayet rejimiyle; düşerse yalnız K6 düşer); (a) ve (c)'de kol kapısı yok. R0 = 500, her null B = 99; üç ölçüt: (i) kesişim kararı sayısı ≤ 37 / 500 (α* = 0,05'ten %99 sınırı), (ii) max(p_M, p_S) ortalaması
  ≥ 0,468, (iii) aynı ya da katı periyotlarda iki null'da ortak yanlılık yok (|ortalama z_P| ≤ 0,179). Doğru kalibre bir kesişimde 8 koşulda yalnız şansla en az bir düşme ≈ %8,7.
  Düşerse kullanıcıya dönülür, yeni tohumla yeniden koşma yok. Süre ≈ 18 saat (komşu sınıf kipi).
- **V-2** Her null'da eşitlik gözlenen aleyhine; tam sayı karar (r + 1)·q ≤ B + 1, q = 20, her null'da ayrı; tek yönlü üst uç; p_∩ = max(p_M, p_S) raporlanır; P* eşitliğinde en küçük
  periyot (§6.4).
- **V-4** §8.2 / §8.3'te parça boyları sentetik (Kur'an sûre boyları kullanılmaz).
- **V-5** Tohum şeması: gerçek koşu Markov `[20261208, 31, kol, s]`, sözcük `[20261208, 32, kol, s]` (s = sûre no, betikte `parca_no`); kesimli kollarda (K5, K7) beşinci bileşen
  k = sûre içi kesim no (`[.., 31 | 32, kol, s, k]`; sürüm 3.3, denetçi rapor 4 Z-1; §9.2 ortak kural 6); sentetik 93 / 95; kapı kök 94 alt 1–5,
  güç alt 11–15 (§6.2, §6.3, §8.2, §8.3); D3c dil örneği tohumu §8.2; ortam §12. Kapı çıktısı `karistirma` ve `kenar_sabit` alanlarını her koşulda yazar (sürüm 3.1, denetçi rapor 3 Ö-3).
  Sürüm 3.2: kapı, güç ve Kur'an kodu karıştırma kipini ve kesişim biçimini komut satırından değil betik sabitlerinden alır (`KARAR_KARISTIRMA = "komsu_sinif"`, `KARAR_KESISIM = "kat_P"`).
- **V-6** (sürüm 3, matematikçi S4-3) Sentetik kapı ve güç koşularında parçanın ilk ve son tokenı yerinde sabit; karıştırma iç tokenlarda (§6.3, §8.2).
- **V-7** (sürüm 3, denetçi Z-3) Koşulamayan tekrar (ss_P = 0 / sonlu olmayan değer) red sayılmaz, ayrıca sayılır; bir koşulda > 5 / 500 ise o koşul düşmüş sayılır (§8.2).
  Sürüm 3.1 (denetçi rapor 3 Z-4): ss_P = 0 tam eşitlikle de denetlenir (sütunun bütün satırları aynıysa koşulamadı).
- **V-8** (sürüm 3.1, matematikçi kart 4 S4-2; betimleme, karar kuralını değiştirmez) Bir koşulda ölçüt (iii) düşerse kapı raporu aynı koşulun (i) kesişim oranını Clopper–Pearson
  %95 aralığıyla ve sözcük null'unun m_P profilinin M1 uyum profiliyle (Δz_P; kapıdan önce yazılır, §8.2) korelasyonunu yazar. Ölçütler ve eşikler değişmez.
- **V-9** (sürüm 3.1, denetçi rapor 3 §10; ayrı madde) **Ölçüt (iii) eşiği 0,179 (= 4 / √500) kapıdan önce açıkça onaylanır.** Bu eşik yanlış alarm oranını yalnız ≈ 0,001
  kaydıran yanlılıkları da yakalar (matematikçi kart 4 S2.3); md. 109 ile komşu sınıf kipi seçildiği için kapının (iii)'te düşmesi büyük olasılıkla beklenir (öngörü, ölçülmedi;
  md. 109 kaydı). Neden gevşetilmiyor (matematikçi kart 4 S4-4): eşik tasarımda istenen tutuculuktur ve sonuç görülmeden konmuştur. Kapı sonucu görüldükten sonra eşiği değiştirmek
  sapmadır (§14). Onaylanırsa eşik olduğu gibi kalır; itiraz edilirse ayrı Seviye 3 kart.
**Kriptolog eğilimi:** toplu onay. **Matematikçi (kart 3, S2):** kesişim kuralı ve §8.2 sayıları doğru; tek düzeltme şansla düşme %7,6 / %8,7 / %9,7 (işlendi). **Denetçi (rapor 2 §4):**
§8.2 sayıları yeniden hesaplandı, doğru; yuvarlama Ö-2 (işlendi); ölçüt (ii)'nin gevşekliği okuma notu olarak §8.2'de. V-6 / V-7'yi ikisi de henüz görmedi. V-8 matematikçinin
(kart 4 S4-2), V-9 denetçinin (rapor 3 §10) önerisidir; karşı uzmanın denetiminden geçmedi. md. 108–110 sonrası (8 koşul, `kat_P` biçiminde (iii), tek model, K6 kol kapısı) görüş
yok.
Sade: "Testin kendisi doğru çalışıyor mu diye önce yapay metinlerde sınamanın kurallarını toplu olarak onaylar mısınız?"
**Ek bilgi sorusu (karar kartı değil; körlük beyanı için, §11.1 madde 9):** "Mod C'de (kuran_v22) harf ya da sesli / sessiz dizisi üzerinde periyot, otokorelasyon ya da spektrum
hesabı yapıldı mı?"
