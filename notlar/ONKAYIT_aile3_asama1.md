# Ön-kayıt — Aile 3 Aşama 1: T3 (Kasiski / periyot) testi, rasm-2 harf akışı, iki null (öz-vekil Markov-2 ∩ sûre içi sözcük karıştırma vekili)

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

**Durum:** SÜRÜM 2, TASLAK (2026-12-08, kriptolog, Mercek Oturum 22). **DONDURULMADI.** Kur'an verisi üzerinde hiçbir T3 / T4 değeri,
sıklık, otokorelasyon, entropi ya da p değeri hesaplanmadı (§11). Betik `betikler/aile3_t3.py` (sürüm 2) yalnız sentetik kipte çalışır; Kur'an kipi kapalıdır.
md. 106 kararları işlendi (D_MIN = 1, iki null kesişimi, α_T3 = 0,05, md. 78 güç cümlesi aynen). **Karıştırma kapsamı (AÇIK-10) ve kesişimin biçimi (AÇIK-11) seçilmedi.**
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 28g · 53d · 58b · 58c · 71c · 71d · 71e · 71h · 72i · 72m · 72q · 77 · 77a · 78 · 79 (79a) · 83 · 83a · 83b · 86 · 89c · 90 · 91c · **106 (106a, 106b, 106c)**.
**Kaynak belgeler:** `notlar/AILE3_ASAMA0_rapor.md` (§2.2 öz-vekil, §2.3, §4 K-A3-2, §5 N2 / N5, §6 körlük notu) · `notlar/KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md`
(§2.1 T3, §2.8 program) · `notlar/AILE3_metin_tarihci_denetimi.md` · `betikler/aile3_t14_guc.py` (T3 kodu) · denetim `rapor_aile3_asama1_0.md` ve `rapor_aile3_asama1_1.md` · matematikçi kartı 1 ve kartı 2 · biçim örneği `notlar/ONKAYIT_K3_H1k2.md`.
**Öncelik kuralı:** Karar defteri bu metinden önce gelir. Bu metindeki her "eğilim" kriptoloğun önerisidir; kararı kullanıcı verir (§15).
**Sıra:** §15 açık noktaları (kullanıcı; md. 91c; Tur 1 md. 106 ile kapandı, Tur 2–4 kaldı) → sürüm 3 (kararlar işlenir; kapı dilleri betiğe) → §8.2 kalibrasyon kapısı → §8.3 güç ölçümü →
denetçi denetimi → betik tamamlanır (Kur'an kipi, parmak denetimi) → betik denetimi → **dondurma (Seviye 3)** → **T2'den sonra** tek gerçek koşu (Seviye 3; md. 71c).

---

## §1 Amaç ve kapsam

**Soru:** Kur'an'ın rasm-2 harf akışında, sûre içinde, sabit bir periyotla (P = 2..25 harf) tekrarlayan ve metnin kendi yerel (2. derece Markov) yapısıyla
açıklanamayan bir bileşen var mı? Bu, çok alfabeli (Vigenère tipi) bir şifrenin ya da kısa atlamalı eşit aralıklı bir gömmenin bırakacağı izdir (Aşama 0 §2, şema S1 / S2).

- **Test:** yalnız **T3** (md. 78 (a)), **iki null'a karşı** (md. 106a): öz-vekil Markov-2 (§6.1–6.2) ve sûre içi sözcük karıştırma vekili (§6.3); karar kesişimdir,
  iki null'da da p ≤ α_T3 (§6.4). Aşama 1 ailesinin tek hüküm taşıyan hücresi.
- **T4h / T4s:** md. 78 "betimleme" dedi. Bu taslak, T4'ün Aşama 3'teki (kontrol korpusu) test hâlini kör tutmak için **hiç hesaplanmamasını** önerir →
  **AÇIK-3** (Seviye 3, md. 78'in betimleme kısmından sapma). Karar verilene kadar betikte T4 yoktur.
- **T3 tanımı:** d ≥ 1 (D_MIN = 1), md. 78'in onayladığı tanım aynen (md. 106a). Gecikme alt sınırı (D_MIN = 21) seçilmedi (md. 106a).
- **Etiket:** bütün sonuçlar **"Kur'an içi"** (md. 53d). Kontrol korpusu yoktur; "Kur'an'a özgü" hiçbir cümle kurulmaz.
- **Zaman:** **Gerçek koşu T2'den sonra yapılır (md. 71c).** Dondurma ve koşu ayrı Seviye 3 kararlarıdır; oturum başına en çok 1 gerçek koşu (md. 58c).
- **Kapsam dışı:** T15, T7 (Aşama 2), ELS (md. 71e, ayrı sıkı ön-kayıt), T1, T2-IC, T5, T12, T4 testi (Aşama 3), fâsıla sınıfı / `mora` / `harf3` dizilerinde
  spektral analiz (TUR3 §2.1'deki ayet düzeyi kol; bu ön-kayıtta YOK), "19" türü sayı araması (md. 71e: açılmaz).
- **H0 = H0_M ∪ H0_S** (kesişim–birleşim; §6.4): sûre içi rasm-2 harf akışının T3 istatistiği ya aynı akışın kendi 2. derece Markov vekillerinin S'lerinden (H0_M)
  ya da aynı sûrenin sözcüklerinin sûre içinde karıştırılmasıyla elde edilen vekillerin S'lerinden (H0_S) ayırt edilemez.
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
- Duyarlılık (§3.2) ve ayrıştırma (§9.2) kolları paydaya girmez (betimleme / yorum seçici). **Kırılgan (md. 28g)** kuralının bu ön-kayıttaki işleyişi → **AÇIK-9** (Seviye 3, tek kart).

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
| `tablolar/aile3_donusum.json` | 2853580ddc97265037e76a5f43fa11ccad75429503810e118faaddb52c3ff683 |
| `betikler/aile3_taban.py` | 1ab258a59a7a458fefac4950add6ffecce1c37c009776bdd4299b9286c8d861d |
| `betikler/metin_taban.py` | 5b83779acbe0099877d96e0ef0c72ca5cf10455970981e31a7374389349b4eeb |
| `tablolar/metin_duzeltme.json` | 600b486091d5376a830aa94843454a7a3abbb0f3efaa9839d7de0fc9e60498bc |
| `veri/kuran_veri.json` | 64f9f07d28ae0eeed7bf2dae076713c0602e8003b365ac4635621bd8e5761853 |
| `betikler/aile3_t14_guc.py` (T3 kodu kaynağı) | 1e8b2cf0caa58e7e5ec548b32a6c65ad84cc1cd40e1275c9cad0059f75cd2a31 |
| `ciktilar/aile3/t14_guc.json` (Aşama 0 güç tablosu) | 5765b7b0a06c76cd509140afebc3a982012d1968f6e19658cfd88abf84286ce9 |
| `tablolar/nakarat_katmani.json` (§9.2 K5 için aday girdi) | e77b7c407f5dc31a16b55f17b23a5a9adbd177e1df075fbf02dd32572acbd1f2 |
| `betikler/aile3_t3.py` (sürüm 2 iskelet; iki null; dondurmada yeniden yazılır) | b8abe319a6ea4798e8f18426cf552d7a82f3598371cc7d71195b9ed7e9e40010 |
| `notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik/mt_sentetik.py` (D3 / D3b / heterojen üreteçleri; kapı için kaynak) | 0d54603dbae5245fb54020c875f284632f4110f417860d2761fcada5bbfc992d |

Gerçek kip, koşudan önce `metin_taban.akis_sha("ana","rasm2")` = abd31f92… eşitliğini ve yukarıdaki dosya SHA'larını denetler; tutmazsa durur.

### 3.2 Duyarlılık kolları (betimleme; paydaya girmez)
| Kol | Tanım | Sembol | Dayanak | Durum |
|---|---|---|---|---|
| K1 iskelet | ana metin, konumlu iskelet (18 sınıf) | 19 (18 + boşluk) | md. 71d, 77a, 79 ("duyarlılık kolu") | **koşulur (md. 79 gereği)** |
| K2 dişli | 12:39 / 12:41 eski dişli biçim, rasm-2 | 29 | md. 83a ("eski dişli biçim duyarlılık kolu") | **koşulur (md. 83a gereği)** |
| K3 ham | md. 79 ham kolu (düzeltmesiz `ar_saf`) | 29 | md. 79, 83 | açık → **AÇIK-5** (Seviye 2); eğilim koşulmaz |
K3 ile ana arasındaki fark: 13 ilk ayette +25 harf (md. 83) ve 12:39 / 12:41'de −2 harf (diş; md. 86) → 322.581 + 25 − 2 = 322.604 (denetim B-3).
Kollar ana kolla aynı tasarımı (birim, D_MIN = 1, iki null ve kesişim kuralı, B, tohum şeması) kullanır.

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
4. **Model havuzu:** bütün ana akışın parça içi üçlülerinden tek model (§6.1, AÇIK-6).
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
- **Model havuzu → AÇIK-6:** "tek model" (eğilim) · "sûre başına model" · "Markov-3". Sözcük null'u bu seçimden bağımsızdır.

### 6.2 Markov vekil üretimi
- Her sûre s için B vekil: gözlenen sûrenin ilk iki sembolünden başlar, model sembol üretir, boşluklar atılır, **ilk n_s harfe kesilir**. Vekil sûreler aynı eşik ve parça
  yapısıyla havuzlanır → paydalar Σ(n_s − d) gözlenenle birebir aynı.
- **Kesinlik notu (M3.6):** vekiller gözlenenden kestirilmiş modelden üretilir (parametrik bootstrap); gözlenen ile vekil tam değiştirilebilir değildir, test yalnız asimptotik
  olarak kesindir. Kalibrasyon bu yüzden ampirik ölçülür (§8.2).
- **B:** gerçek koşu **B = 999** (her null; md. 106b, §7.2). Kapı ve güç ölçümünde B = 99 (§7.2, §8.2, §8.3).
- **Tohum:** `numpy.random.default_rng([20261208, 31, kol, s])` (kol ∈ {1 ana, 2 iskelet, 3 dişli, 4 ham, 5 nakarat çıkarılmış, 6 fâsıla korumalı, 7 liste çıkarılmış};
  s = sûre no 1..114; hiçbir bileşen 0 değil — numpy `SeedSequence` sondaki sıfırları yok sayar). Bir sûrenin B vekili bu tek akıştan, 250'lik partilerle üretilir.
  Markov tohumu sürüm 1 ile aynıdır (sözcük null'u ayrı akış kullanır, §6.3). `PYTHONHASHSEED=0`. Gerçek kip iki null'un bütün tohumlarının tekilliğini assert eder (K-3 `TohumKaydi` emsali; sürüm 3'te).
- Sentetik kip tohumları: metin `[20261208, 90, dil]`, gömme `[.., 91, dil, şema+1, ρ·1000+1, i+1 (, atlama)]`, parça boyu `[.., 92, dil, i+1]`,
  Markov vekili `[.., 93, dil, şema+1, ρ·1000+1, i+1 (, atlama), j+1]`, **sözcük vekili `[.., 95, dil, şema+1, ρ·1000+1, i+1 (, atlama), j+1]`** (sürüm 2); `S2_ELS_atlama` şema no 5.
  Kapı ve güç koşuları için kök bileşen **94** (matematikçinin 777 kökünden bağımsız; Ek B.4); alt bileşenleri §8.2 ve §8.3'te.

### 6.3 İkinci null: sûre içi sözcük karıştırma vekili (md. 106a; tanım sürüm 2, sonuç görülmeden)
- **Karıştırma birimi: rasm-2 token** — ana akışın `aile3_taban.rasm2_tokenlar` tokenları (§3.1; md. 83, 83a, 83b, 86, 90). Token = akışta iki boşluk sembolü arasındaki harf
  dizisi. Bitişik yazılan önekler (و، ف، ب، ل، ال) ve ekli zamirler token'ın içindedir (ör. 33:35'te وَٱلْمُسْلِمَٰتِ tek token); md. 83b gereği بعدما tek token. **Token içi harf sırası korunur.**
  Morfoloji segmenti düzeyi (önekler ayrı birim) önerilmez ve kartta seçenek değildir: segment sınırları rasm-2 akışında yoktur, `veri/morph.txt` hattını harf akışına bağlar.
- **Kapsam (md. 106a lafzı "sûre içi"):** her sûrenin tokenları yalnız kendi sûresi içinde karıştırılır; sûreler arası token geçişi yoktur. Öneri **sûre içi serbest permütasyon**;
  "ayet içi" ve "ayet son sözcüğü yerinde" yorumları → **AÇIK-10** (Seviye 3). Aşağıdaki maddeler "sûre içi serbest" içindir; öteki iki seçenekte yalnız permütasyonun kümesi değişir.
- **Parçalar ve sınırlar:** parça = sûre; eşik ≥ 101 harf (104 sûre; §4, md. 106b) — Markov null'uyla aynı parça kümesi ve aynı c_d paydaları. 1:1 besmelesi sûre 1'in tokenlarıdır;
  öteki sûre başı besmeleleri akışta yoktur (§4). Hurûf-u mukattaa tokenları (ör. الٓمٓ) sıradan token gibi karıştırılır. Ayet sınırı akışta sembol değildir; "sûre içi serbest"te karıştırmada rol oynamaz.
- **Harfsiz tokenlar:** akışta harf taşımayan token varsa permütasyona girer; düzgün permütasyonda yerleri harf akışının dağılımını değiştirmez (harfli tokenların göreli sırası
  yine düzgün permütasyondur). Betik bunu öz-sınamada boş token'la sınar (§16.2).
- **Vekil:** sûre s'nin m_s tokenı için π ~ düzgün permütasyon (numpy `Generator.permutation(m_s)`); vekil harf akışı = tokenların π sırasıyla birleştirilmesi, boşluklar atılır.
  Harf çok-kümesi, harf sayısı n_s ve token çok-kümesi gözlenenle **birebir aynıdır**; c_d paydaları Σ(n_s − d) gözlenenle aynıdır.
- **İstatistik:** aynı T3 (d ≥ 1, P = 2..25, DMAX 100, yerel taban ±3; §5.1) ve aynı gözlenen c_d. z_P bu null'un **kendi** B vekili + gözlenenle simetrik standartlaştırılır;
  S_S = max_P |z_P^S|; p_S = (r_S + 1)/(B + 1), eşitlik gözlenen aleyhine (§5.2 madde 2). P*_S betimlemedir (AÇIK-11'de ek şart seçilirse karar şartına girer).
- **B ve tohum:** gerçek koşu B = 999 (Markov null'uyla aynı). Tohum `numpy.random.default_rng([20261208, 32, kol, s])` (kol numaraları §6.2; s = sûre no 1..114; Markov akışı 31 ile
  çakışmaz; hiçbir bileşen 0 değil); sûrenin B permütasyonu bu tek akıştan sırayla çekilir. Sentetik kip `[.., 95, …]` (§6.2); kapı / güç kök 94 alt bileşenleri (§8.2, §8.3).
- **Kesinlik:** Markov null'undan farklı olarak bu null bir **permütasyon testidir**: H0_S ("sûre içinde token sırası değiştirilebilir") altında gözlenen ve vekiller tam
  değiştirilebilir; simetrik standartlaştırma bunu bozmaz → p_S H0_S altında sonlu B'de de geçerlidir. Bu, H0_S'nin doğal dil için doğru olduğu anlamına gelmez (aşağıda).
- **Neyi taşır / neyi taşımaz.** Taşır: sözcük içi bütün yapı (kök-kalıp şablonu, önek / sonek; md. 106a'nın amacı, 33:35 türü biçimbilim), sûre başına harf ve sözcük sıklığı
  (sûreler arası heterojenlik; §6.1 bilinen sınır 2), sözcük boy dağılımı. Taşımaz: sözcükler arası bağımlılık (sıfat / isim uyumu, tamlama, "inna'llâha …" türü kalıp ifadeler,
  nakarat ayetlerinin iç sözcük sırası), ayet sonu kafiyesinin konumu (fâsıla; 91:1–3 türü), liste ayetlerinin paralel dizimi.
- **Öngörü (sonuç görülmeden; ölçülmedi; tasarımdan çıkarım):** (1) Sözcükler arası doğal düzen sözcük boyunun birkaç katı gecikmede c_d'ye girebilir; vekilde yoktur → sözcük
  null'u tek başına doğal dilde liberal olabilir. (2) Sentetik D3b'nin uyum mekanizması (izleyen sözcük `AL` önekini ve aynı soneki alır) tam olarak sözcükler arası bağımlılıktır;
  Markov-2 de taşımaz (sürüm 1'de tek null yanlış alarmı 1,00). Bu yüzden **kapıda D3b'de iki null'un birlikte yanılması mümkündür**; kesişimin işe yaraması iki null'un
  yanılgılarının farklı yerlerde olmasına bağlıdır. Kapı bunu sınar; düşerse tasarım donmaz, kullanıcıya dönülür (md. 106a). (3) Fâsıla (91:1–3) ve nakarat iki null'u da
  yükseltebilir; bunları ayırma işi K5 / K6'dır (AÇIK-4), AÇIK-10'daki "ayet son sözcüğü yerinde" seçeneği fâsıla payını ana null'a taşır.

### 6.4 Kesişim kuralı (md. 106a; α ve B ilişkisi)
- **Karar:** "desteklendi" ⇔ **q · (r_M + 1) ≤ B_M + 1 ve q · (r_S + 1) ≤ B_S + 1** [+ AÇIK-11 ek şartı]. Kesir kuralı her null'da ayrı, aynı q ile (md. 106b: q = 20,
  α_T3 = 0,05). B_M = B_S = 999 → r_M ≤ 49 ve r_S ≤ 49. Kapı / güç B = 99 → her ikisinde r ≤ 4 (ulaşılabilir boyut α* = 5/100 = 0,05; §7.2). Betik `karar_kesisim`.
- **α bölünmez:** kesişim–birleşim testidir (H0 = H0_M ∪ H0_S; ret ancak ikisi de reddedince). H0_M doğruysa ret olasılığı ≤ P(p_M ≤ α_T3) ≤ α_T3; H0_S doğruysa
  ≤ P(p_S ≤ α_T3) ≤ α_T3 → boyut ≤ α_T3. Düzeltme gerekmez, ek test sayılmaz (§2); iki p'nin bağımsızlığı gerekmez (aynı gözlenen c_d'yi kullanırlar). Sınır, her null'un
  kendi H0'ı altındaki geçerliliğine dayanır: Markov null'u yaklaşık (parametrik bootstrap, §6.2), sözcük null'u kesin (permütasyon, §6.3). Doğal metin iki H0'ı da sağlamayabilir;
  asıl kalibrasyon kanıtı kapıdır (§8.2).
- **Tek p:** p_∩ = max(p_M, p_S) raporlanır ("yalnız iki p" kuralında karar p_∩ ≤ α_T3 ile aynıdır). Etki: S_M, S_S, P*_M, P*_S ve z işaretleri.
- **Tek null sonuçları:** yalnız bir null'da p ≤ α_T3 hüküm değildir, etiket doğurmaz; betimleme başlığında "Markov-2 vekiline göre …" / "sözcük karıştırmaya göre …" diye raporlanır.
- **Kesişimin biçimi → AÇIK-11 (Seviye 3):** "yalnız iki p" (md. 106a lafzı) · "iki p + aynı P*" (P*_M = P*_S) · "iki p + aynı ya da katı P*" (biri ötekini böler).
  Ek şartlar ret bölgesini yalnız daraltır → boyut ≤ α_T3 korunur, güç düşebilir. Karşılaştırma için (yapısal aritmetik): P = 2..25'ten bağımsız düzgün iki P'nin aynı olma
  olasılığı 0,042, aynı ya da katı olma olasılığı 0,174. Betik üç biçimi de taşır (`iki_p`, `ayni_P`, `kat_P`); seçilen biçim kapıdan önce sabitlenir.

## §7 p, eşik ve karar

### 7.1 Eşik
- Aşama 1 ailesi α = 0,05 (md. 58b, md. 106b); aile tek test içerir → **α_T3 = 0,05, q = 20**. Seçilmedi (md. 106b): "α harcama" (q = 40), "payda = program" (q = 180).
- Karar tam sayı aritmetiğiyle, **her null'da ayrı**: p ≤ α_T3 ⇔ **(r + 1) · q ≤ B + 1** (betik `karar(r, B, q)`; M4); hüküm iki null'un kesişimi (§6.4, betik `karar_kesisim`).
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
- "Koşulamadı": ana akış SHA'sı tutmazsa, eşiği geçen sûre yoksa ya da herhangi bir null'da ss_P = 0 olan bir P çıkarsa — hüküm yazılmaz.

## §8 Kalibrasyon kapısı, güç eşiği, güç cümlesi

### 8.1 Güç eşiği (denetim N5, D-8; matematikçi M6)
**Köken etiketi:** 0,80 değeri Aşama 0 güç tablosu görüldükten **sonra** seçildi (md. 78: "aranırken bulundu"). Burada yalnız §8.3 ölçümüne göre önceden konuyor.
Bir şema × oran hücresi için "**T3'ün null sonucu bunu dışlar**" denebilmesi için: §8.3 ölçümünde, seçilen tasarımla (birim, eşik, D_MIN = 1, iki null ve AÇIK-11'de seçilen
kesişim biçimi, AÇIK-10'da seçilen karıştırma kapsamı, α_T3 = 0,05, B_güç = 99), **kesişim kararının** gücü için, **güç dillerinin
hepsinde** (D1, D2, D3) güç için **tek yönlü %95 Clopper–Pearson alt sınırı ≥ 0,80**; R = 200 → **≥ 170 / 200 başarı** (170 / 200'ün alt sınırı 0,802; 169 / 200'ün 0,797).
Biri tutmazsa hücre "bilgisiz". B_güç < gerçek koşu B'si olduğundan ölçülen güç **tutucu kestirimdir** (§7.2) ve böyle raporlanır. Her null'un tek başına gücü betimlemedir.
md. 106c gereği bu kural güç cümlesini değiştirmez; §8.5 tablosunu ve §8.4 çelişki notunu doldurur.
Bu kural §8.3 çıktısı görüldükten sonra değiştirilemez (değişirse sapma, §14).

### 8.2 Kalibrasyon kapısı (önceden; md. 106a ile iki null kesişimi için yeniden yazıldı; sonuç görülmeden, kapı koşusu yapılmadan)
**Ne sınanır:** §6.4 kesişim kararı, AÇIK-11'de seçilen biçimle ve AÇIK-10'da seçilen karıştırma kapsamıyla; D_MIN = 1, q = 20. Tek null'ların kalibrasyonu kapı kararına
girmez, betimleme olarak raporlanır (Markov null'unun D3 / D3b'de tek başına yanılması md. 106a'nın gerekçesidir ve beklenir). **Kapı bağlayıcıdır.** AÇIK-10 ve AÇIK-11
seçilmeden kapı koşulmaz.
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
| 8 | D3c iskelet izdüşümü | aşağıda | AÇIK-9'da "md. 28g aynen" seçilirse |
| 9 | D3v (ayetli, kafiyeli D3c) | aşağıda | AÇIK-10'da "ayet içi" ya da "ayet son sözcüğü yerinde" seçilirse, ya da AÇIK-4'te K6 seçilirse |
**Sözcük null'u sentetik dillerde:** token = iki boşluk arası harf dizisi; sentetik parça başları / sonları harf konumundan kesildiği için ilk / son token yarım olabilir (yarım token
da token sayılır; Kur'an'da sûre tokenları bütündür). **Ayetli kapsamlar:** AÇIK-10'da "ayet içi" ya da "ayet son sözcüğü yerinde" seçilirse ayetsiz diller (1–8) bu kapsamla
koşulamaz; o durumda 1–8'in hepsi D3v'deki ayet bölütleme kuralıyla (kafiyesiz) ayetlendirilerek koşulur ve D3v (kafiyeli) 9. koşul olur.
**D3c tanımı (sürüm 1.1; değişmedi):** D3 sınıfı, şu değişikliklerle — kök sayısı 2000; işlev sözcüğü oranı 0,25; KALIP ağırlıkları D3'teki sıranın tersi
(13 kalıp aynı, ağırlık listesi ters çevrilir, toplam 1'e normalize); ÖNEK = ("",0,40) ("AL",0,30) ("W",0,12) ("WAL",0,08) ("F",0,04) ("B",0,03) ("L",0,03);
SONEK = ("",0,45) ("WN",0,10) ("YN",0,10) ("H",0,08) ("A",0,07) ("HM",0,06) ("T",0,06) ("NA",0,04) ("K",0,02) ("WA",0,02); D3b'deki uyum mekanizması olasılık 0,5 ile.
**D3c uygulama kuralları (sürüm 1.1, matematikçi N2; değişmedi):** (1) **Dil örneği tohumu:** D3, D3b ve D3c'nin dil örneği (kök harf olasılıkları `kp`,
kök tablosu, 40 işlev sözcüğü) kök 94'ten kurulur: `default_rng([20261208, 94, dil_no, 1000])`, dil_no D3 = 3, D3b = 4, D3c = 5 (1000 metin / vekil tohumlarında kullanılmaz).
`mt_sentetik.py`'nin kök 777 tohumları ve `hash(kos)` tabanlı tohumu kapıda kullanılmaz. (2) **"Kök sayısı 2000":** kök tablosu ve Zipf ağırlığı `(i + 2,7)⁻¹` 2000 kök üzerinden;
öteki her şey (`kp` kuralı, işlev sözcükleri, `fw[0]`) D3 koduyla aynı. (3) **Uyum:** D3b kodu aynen (izleyen sözcük yalnız `AL` önekini ve aynı soneki alır; yeni kök, yeni kalıp), olasılık 0,5.
**D3c'nin bağımsızlık sınırı (Ö-6, N2):** D3c, D3 ile aynı üreteçten ve aynı 13 kalıp ailesindendir; önek / sonek envanteri de aynıdır. Bağımsızlığı ağırlık ve parametre
düzeyindedir, yapı düzeyinde değil (beklenen içerik sözcüğü boyu D3 5,51 → D3c 6,34 harf; matematikçi N2).
**D3c iskelet izdüşümü (k = 8; matematikçi N4):** D3c sentetik harf indislerine projenin 28 → 18 sınıf iskelet eşlemesi (`tablolar/aile3_donusum.json` `iskelet` yapısal tablosu;
kesin alan / konum kuralı sürüm 3'te) uygulanır; K1 kolunun iki null'u sınanır: 19 sembollü Markov-2 ve izdüşüm akışında aynı token sınırlarıyla sözcük karıştırma. Kur'an metni okunmaz.
**D3v (k = 9):** D3c + ayet bölütleme (ayet harf boyu log-normal, medyan 60, log-SS 0,6, en az 8) + parça başına bir kafiye soneki (WN ya da YN, 0,5 / 0,5) ayetin son sözcüğüne
0,8 olasılıkla eklenir. K6 null'ları D3v'de kapıdan geçmezse K6 kullanılmaz.
**Kapı tohum şeması (sürüm 2; sonuç görülmeden):** `default_rng([20261208, 94, k, alt, …])`, k = koşul no (tablo), tekrar i = 0..R0−1, parça j:
alt 1 metin `[.., 94, k, 1, i+1]` · alt 2 parça boyu `[.., 94, k, 2, i+1]` · alt 3 Markov vekili `[.., 94, k, 3, i+1, j+1]` · alt 4 sözcük vekili `[.., 94, k, 4, i+1, j+1]` ·
alt 5 ayet bölütleme (yalnız ayetli koşullar) `[.., 94, k, 5, i+1]`. Dil örneği `[.., 94, dil_no, 1000]` (yukarıda; son bileşen 1000 alt 1–5 ile çakışmaz). k = 8 metni kendi
tohumuyla üretilen D3c metninin izdüşümüdür (dil örneği D3c'ninki, dil_no 5).
**Tekrar:** her koşulda **R0 = 500** null tekrar (ρ = 0), her null için **B = 99** (sıra testi B'den bağımsız düzgün; r ≤ 4 ⇔ p ≤ 0,05, α* = 0,05).
**Ölçütler (üçü de tutmalı; her koşulda):**
- **(i) Kesişim kararı sayımı ≤ 37 / 500.** α* = (r_maks + 1)/(B + 1) = 5/100 = 0,05 (ulaşılabilir boyut, Y-4); Bin(500; 0,05)'in %99 üst sayımı 37 (P(X > 37) = 0,0077).
  Kesişimin boyutu ≤ 0,05 olduğundan sınır tutucu yöndedir. (Sürüm 1.1'deki "α harcama" ≤ 18 ve "payda = program" ≤ 7 sınırları seçilmedi, md. 106b.)
- **(ii) p_∩ = max(p_M, p_S) ortalaması ≥ 0,468** (0,5 − 2,5 · 0,289 / √500; sürüm 1.1 eşiği). Null altında iki null'dan biri geçerliyse p_∩ o null'un p'sinden
  stokastik olarak büyüktür → E[p_∩] ≥ (B + 2)/(2(B + 1)) = 0,505 (B = 99). Ölçüt tek yönlüdür (liberalliği yakalar).
- **(iii) Ortak yanlılık yok.** Her null X ∈ {M, S} ve her P için m_P^X = R0 tekrarda ortalama z_P^X; "yanlı" ⇔ |m_P^X| > **0,179** (= 4 / √500). Kapı düşer ⇔
  AÇIK-11 biçimine göre ortak yanlılık var: "yalnız iki p" → herhangi bir P'de Markov yanlı **ve** herhangi bir P′'de sözcük null'u yanlı; "iki p + aynı P*" → aynı P'de ikisi de
  yanlı; "iki p + aynı ya da katı P*" → P ile P′ aynı ya da biri ötekinin katı iken ikisi de yanlı. Gerekçe: kesişim ancak iki null'un yanlılıkları karar kuralının
  birleştirebileceği yerde buluşursa liberal olur.
**Betimleme (kapı kararına girmez; aynı çıktı dosyasına yazılır):** her koşulda iki null'un ayrı ayrı p ≤ 0,05 sayısı, ortalama p'leri, m_P profilleri; P*_M = P*_S ve
kat oranları. Tek null sayımları yalnız bilgi içindir; "Markov tek başına geçti / düştü" kapı sonucu sayılmaz.
**Şansla düşme:** doğru kalibre bir kesişimde koşul başına ≤ ≈ %1,1 ((i) ≤ 0,77 % — boyut 0,05'in altındaysa daha az; (ii) ≲ %0,2; (iii) ≲ %0,15) → 7 koşulda ≤ ≈ %7,5;
8 koşulda ≤ ≈ %8,5; 9 koşulda ≤ ≈ %9,5.
**Sürüm 1.1'den kalan, değişmeyen:** %99 üst sınır kuralı (7 koşulda %95 ile yalnız şansla en az bir düşme ≈ %30 olurdu), R0 = 500, D3c (matematikçinin Ek B.4 şartı:
kapı en az bir bağımsız şablon varyantıyla sınanır), ölçüt (ii) eşiği. Sürüm 1.1'in "seçilen D_MIN ile" ifadesi md. 106a ile "D_MIN = 1, iki null" oldu.
**Kapı düşerse:** tasarım donmaz; hangi koşul ve ölçütün düştüğü ve betimleme satırları yazılır, kullanıcıya dönülür (md. 72m emsali; md. 106a). Yeni tohumla yeniden koşmak
**yasak** (çatal). Kapı sonucu görüldükten sonra AÇIK-10 / AÇIK-11 seçimi, koşul kümesi ya da ölçütler değiştirilirse sapmadır (§14).
**Sınır:** kapı yalnız sentetik dillere karşı kalibrasyon gösterir; Arapçaya karşı değil. Bu cümle §10 sonuç raporuna girer.
**Maliyet (kestirim):** işlerlik / süre dumanında (D2, R = 1, B = 49, metin üretimi dahil; §16.2) sözcük null'u ≈ 2,9 sn, Markov null'u ≈ 6,5 sn. Matematikçinin ölçtüğü Markov
hızıyla (≈ 6–8 sn / tekrar, B = 99) iki null ≈ 9–12 sn / tekrar → 7 × 500 ≈ 9–12 saat tek çekirdek; 8–9 koşulda ≈ 10–15 saat. Arka plan koşusu.

### 8.3 Güç ölçümü (yalnız sentetik; kapıdan SONRA, son istatistikle)
- Diller **D1, D2, D3** (kök 94). Şemalar: **S1 VIG blok** ve **S2 ELS aralık** (Aşama 0 tanımı: atlama = 1/ρ) × ρ ∈ {0,01; 0,05; 0,10; 0,25}; ayrıca
  **S2_ELS_atlama** (sürüm 1 tanımı, denetim B-4): round(ρN) harf, sabit **atlama a** aralıkla, uzunluğu (k − 1)·a + 1 olan bitişik pencerede düzgün rastgele harfle değişir
  (pencere başı düzgün rastgele; ρ·a ≤ 1 şart) — hücreler a = 20 × ρ ∈ {0,01; 0,025} ve a = 50 × ρ ∈ {0,005; 0,01} (hepsinde ρ·a < 1). Sürüm 1'deki ρ·a = 1 hücreleri
  (a = 20 × 0,05; a = 50 × 0,02) pencereyi bütün metne yayar ve Aşama 0 `S2_ELS_aralik` ile aynı dağılımdadır; bağımsız bilgi taşımadıkları için sürüm 1.1'de değiştirildi (Ö-3; sonuç görülmeden).
  S3, S4 yalnız ρ = 0,10'da doğrulama satırı.
- R = 200 (tek değer), **B_güç = 99** her null için (md. 106b; §7.2). Gerçek koşu B = 999; B_güç gücü tutucu kestirim olarak raporlanır.
- **Ölçülen güç kesişim kararının gücüdür** (AÇIK-11 biçimi, AÇIK-10 kapsamı); her null'un tek başına gücü betimleme sütunudur. Kesişimin gücü iki null'un güçlerinin küçüğünü aşamaz.
- Tohum (sürüm 2): `[20261208, 94, k, alt, …]`, k güç dili (D1 = 1, D2 = 2, D3 = 3; §8.2 ile aynı numara), alt 11 metin `[.., 11, i+1]` · alt 12 parça boyu `[.., 12, i+1]` ·
  alt 13 gömme `[.., 13, şema+1, ρ·1000+1, i+1 (, atlama)]` · alt 14 Markov vekili `[.., 14, şema+1, ρ·1000+1, i+1 (, atlama), j+1]` · alt 15 sözcük vekili `[.., 15, …, j+1]` (kapının 1–5'iyle çakışmaz).
- Maliyet (B = 99): 3 dil × (8 + 4) hücre ≈ 36 hücre; iki null ile hücre başına ≈ 35–40 dk (sürüm 1.1 kestirimi 25 dk × ≈ 1,5) ≈ 21–24 saat tek çekirdek (kestirim).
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
   yükseltebilir** (§6.3 öngörü). Etiket: tasarımdan çıkarım (sentetik D3b mekanizması); Kur'an'da ölçülmedi; kapı D3b'de sınar. Madde 1 (fâsıla) ve 2 (nakarat) "sûre içi serbest"
   karıştırmada da iki null'u birlikte yükseltebilir (AÇIK-10).

### 9.2 Önceden yazılmış ayrıştırma kuralı (yalnız ana hüküm "desteklendi" çıkarsa yorumu seçer; hükmü değiştirmez) → AÇIK-4
- P* ve katları raporlanır; sûre katkı tablosu (§9.4).
- **Kollar (paydaya girmez; bütün kollar ana kolun D_MIN = 1, α_T3 = 0,05, B'si ve iki null kesişim kuralı ile — "kol geçti" = kolda kesişim kararı geçti):**
  - **K5 nakarat çıkarılmış:** `tablolar/nakarat_katmani.json`'daki nakarat ayetleri akıştan çıkarılır; **çıkarılan ayetin yeri parça sınırı sayılır** (komşu ayetler birleştirilmez;
    sûre kesme ilkesiyle aynı; M8). Kullanılacak alan / kural adı sürüm 3'te sabitlenir (alan adı okunur, harf akışı ölçülmez).
  - **K6 fâsıla korumalı vekiller (iki null; sürüm 2):** Markov tarafı — vekiller ayet ayet; her ayetin harf boyu ve son 2 harfi gözlenenden sabit, gövde Markov-2'den.
    Sözcük tarafı — her ayetin son tokenı yerinde, öteki tokenlar sûre içinde karıştırılır (AÇIK-10 "ayet son sözcüğü yerinde" tanımı; AÇIK-10'da bu seçenek ana null olursa
    K6 yalnız Markov tarafını değiştirir). **Yeni null'lardır**; §8.2 kapısından D3v'de geçmeden kullanılmaz (geçmezse kol düşer, tablo K5 + K7 ile kurulur).
  - **K7 liste ayetleri çıkarılmış:** listeyi dilbilimci dondurmadan önce, sonuç görülmeden yazar; çıkarılan yer parça sınırı.
- **Kesişim–birleşim gerekçesi (M8):** tek olumlu yorum cümlesi (satır 1) ana + K5 + K6 + K7'nin **hepsinde** kesişim kararı geçerken kurulur; bu, α düzeyinde düzeltmesiz geçerli bir
  kesişim–birleşim testidir → kollar aileye girmez. "Geçmedi" reddetmeme demektir; kolların gücü ana kolunkinden düşüktür (K5 veri atar, K6 null'u daraltır), bu yüzden
  "geçmedi" bir açıklama kanıtı değildir.
- **Yorum tablosu (ana kol geçtiyse; 8 durum, her durum tek cümle):**
  | K5 | K6 | K7 | Raporda yazılacak yorum |
  |---|---|---|---|
  | geçti | geçti | geçti | "Nakarat, fâsıla ve liste ayetleri ayrı ayrı denetlendiğinde de bileşen ayırt edildi (Kur'an içi; kaynağı belirsiz; şifre kanıtı değildir; şablon biçimbilimi bu kollarla ayrılmaz)." |
  | geçti | geçti | geçmedi | "Liste ayetleri çıkarılınca bileşen ayırt edilemedi; nakarat ve fâsıla denetimlerinde ayırt edildi." |
  | geçti | geçmedi | geçti | "Fâsıla korunan vekillere karşı bileşen ayırt edilemedi; nakarat ve liste denetimlerinde ayırt edildi." |
  | geçmedi | geçti | geçti | "Nakarat ayetleri çıkarılınca bileşen ayırt edilemedi; fâsıla ve liste denetimlerinde ayırt edildi." |
  | geçti | geçmedi | geçmedi | "Fâsıla korunan vekillere karşı ve liste ayetleri çıkarılınca bileşen ayırt edilemedi; nakarat denetiminde ayırt edildi." |
  | geçmedi | geçti | geçmedi | "Nakarat ve liste ayetleri çıkarılınca bileşen ayırt edilemedi; fâsıla denetiminde ayırt edildi." |
  | geçmedi | geçmedi | geçti | "Nakarat çıkarılınca ve fâsıla korunan vekillere karşı bileşen ayırt edilemedi; liste denetiminde ayırt edildi." |
  | geçmedi | geçmedi | geçmedi | "Üç denetimin hiçbirinde bileşen ayırt edilemedi." |
  Satır 2–8'in hepsine ek cümle: "Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür)." K6 ya da K7 düşerse tablo kalan kollarla aynı
  kuralla (tek olumlu satır = hepsi geçti) kurulur. Ana kol geçmediyse kollar yalnız betimleme, yorum cümlesi yok.

### 9.3 Örtüşme notu
K5–K7 kurulumu yalnız ayet kimliği kullanır; harf akışı üzerinde hiçbir ölçü içermez. Listeler dondurmadan önce sabitlenir.

### 9.4 Betimleme
Sûre başına S_s ve P*_s (kendi vekilleriyle), sûre katkısı: sûre s çıkarılınca, **aynı vekil kümesinden** o sûrenin parçaları çıkarılır, c_d gözlenen ve her vekil için yeniden
havuzlanır, z_P **yeniden standartlaştırılır** (gözlenen + aynı B vekil), S_{−s} hesaplanır; katkı = S − S_{−s}. Hüküm yok; p yazılırsa "betimleme, düzeltmesiz" (M10.3).

## §10 Sonuç yorum kuralları (önceden)

- **Geçerse (ana kol, kesişim kararı geçti):** "Kur'an'ın rasm-2 harf akışında, sûre içinde, periyodu P* (2–25) olan bir bileşen hem kendi 2. derece Markov vekillerinden
  hem de sûre içi sözcük karıştırma vekillerinden ayırt edildi (S_M = …, p_M = …, P*_M = …; S_S = …, p_S = …, P*_S = …; B = 999; d ≥ 1; kesişim biçimi …; Kur'an içi;
  kontrol korpusunda sınanmadı)." P*_M ≠ P*_S ise ("yalnız iki p" biçiminde olabilir) iki periyot da yazılır, "periyodu P*" yerine "periyotları P*_M ve P*_S". Ardından §9.2 yorum satırı.
- **Geçmezse:** "Kur'an'ın rasm-2 harf akışında, sûre içinde, 2–25 harflik periyotlu bir bileşen iki karşılaştırmanın en az birinde (2. derece Markov vekilleri; sûre içi
  sözcük karıştırma vekilleri) ayırt edilemedi (p_M = …, p_S = …)." Ardından md. 106c düzeni: §8.4 güç cümlesi (md. 78) **aynen**, hemen altında §8.4 çelişki notu,
  yanında §8.3 güç tablosu ve §8.5 tablosu. "Gizli mesaj yoktur" / "şifre yoktur" **denmez**. Yalnız bir null'da ayırt edilme betimleme başlığında (§6.4).
- **Sınırlar (her iki durumda):** (i) T3 olumlu sonucu **şifre ya da gizli mesaj kanıtı değildir**: doğal dil, biçimbilim, sözcükler arası düzen, fâsıla, nakarat periyodiklik
  üretir (§9.1); (ii) Kur'an'a özgülük kurulamaz (md. 53d); (iii) "iki vekilden ayırt edildi" yalnız "metnin yerel harf yapısının ve sözcük içi yapısının ötesinde bir düzen var"
  demektir; sözcükler arası doğal düzen dışlanmaz (§6.3); (iv) null sonucunun neyi dışladığı §8.5 tablosu ve §8.4 çelişki notuyla birlikte okunur; (v) kalibrasyon yalnız sentetik
  dillere karşı gösterildi, Arapçaya karşı değil (§8.2).
- Raporda aile sayısı ve toplam test sayısı (md. 58b; md. 106b: program dört aile — Aşama 1, Aşama 2, ELS, Aşama 3; Aşama 1 ailesi 1 test); duyarlılık kolları "betimleme"
  başlığı altında; kırılgan etiketi AÇIK-9 kararına göre.

### 10.1 Aşama 2'ye etkisi (TUR3 §2.8 kuralı, md. 71c; aynen uygulanır; md. 106b aile yapısıyla)
**Etiket (Ö-5):** aşağıdaki işlemsel okuma kriptolog yorumudur: "profil … ayrılmıyor" ⇔ ana hüküm "desteklenmedi" (iki null'dan en az birinde ayırt edilemedi); "doğal dil
sahte metinleri" ⇔ md. 106a'dan beri **iki null** (öz-vekil Markov-2 ve sûre içi sözcük karıştırma). TUR3 kuralının lafzı yalnız §2'deki tırnak içidir. Yorum dondurma kartıyla
kullanıcı onayına girer.
- Ana hüküm **"desteklenmedi"** → **Aşama 2 (T15 + T7) yalnız betimleme** olarak ön-kayda girer; test olmaz. Aşama 2 ailesi (md. 106b) bu durumda test içermez; program
  raporunda "Aşama 2 ailesi: test yok" diye yazılır.
- Ana hüküm **"desteklendi"** → Aşama 2'de **T3'ün yerel taraması** (periyot P* ve katlarının metin içinde nerede yoğunlaştığı) yapılır; P*_M ≠ P*_S ise iki periyot da taranır.
  Tasarımı ve α bölüşümü Aşama 2 ailesinin kendi ön-kaydındadır (α = 0,05, md. 106b).
- Yalnız bir null'da ayırt edilme "ayrılıyor" sayılmaz (§6.4).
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
    **K6 (fâsıla korumalı vekil) yorumunun körlüğü "kısmen bilinir"**. §9.1 listesi bu yüzden "okurken fark edildi" etiketli.
12. Aşama 0 ve matematikçi kartı 1 sentetik güç / kalibrasyon tabloları yalnız sentetiktir. D_MIN önerisi sentetik D3 profili görüldükten sonra yapıldı (AÇIK-7 çatal notu; md. 106a ile seçilmedi).
13. **(Sürüm 2)** md. 106a'nın ikinci null'u (sözcük karıştırma) hiçbir sentetik dilde kalibrasyon ya da güç için koşulmadı; yalnız betik öz-sınaması ve D2'de R = 1 işlerlik /
    süre dumanı (§16.2). §6.3 öngörüleri ve AÇIK-10 / AÇIK-11 seçenekleri bu yüzden sonuç görülmeden yazıldı.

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
Başka hiçbir Kur'an verisi okunmadı; hiçbir sıklık, otokorelasyon, periyot, entropi ya da p hesaplanmadı.

## §12 Ortam
Python 3.13.18, numpy 2.5.3, scipy 1.18.1 (gerçek kipte denetlenir). `PYTHONHASHSEED=0` (betik yoksa durur).

## §13 Parmak izi, dondurma, koşu düzeni (yer tutucular)
1. Sürüm 2 (bu sürüm): md. 106 kararları işlendi; ikinci null ve kesişim kararı betikte (sentetik kip). **Sürüm 3:** Tur 2–4 kararları işlenir; kapı dilleri (D3, D3b, D3c, het;
   seçilirse D3v, ayetlendirilmiş diller ve D3c iskelet izdüşümü) ve kapı / güç tohum şeması (§8.2, §8.3) betiğe alınır (kaynak `mt_sentetik.py` SHA'sı §3.1); `aile3_t3.py`'ye Kur'an kipi
   (metin_taban `tum_ayetler`, rasm-2 / iskelet akışları ve token sınırları, SHA denetimleri, iki null, K5–K7, `TohumKaydi`, D_MIN = 1 assert'i, seçilen `KESISIM` ve karıştırma kapsamı sabitleri) yazılır.
2. §8.2 kapısı (AÇIK-10 ve AÇIK-11 seçildikten sonra) → `ciktilar/aile3/t3_kapi_onkayit.json` (SHA ‹…›). Düşerse kullanıcıya dönülür.
3. §8.3 güç ölçümü → `ciktilar/aile3/t3_guc_onkayit.json` (SHA ‹…›); §8.5 tablosu ve §8.4 çelişki notunun ölçüm satırları §8.1 kuralıyla doldurulur (md. 78 cümlesi değişmez; md. 106c).
4. Karıştırılmış gerçek iskelet denemesi (K-3 §13.3a emsali; Kur'an harflerini okur; S değeri raporlanmaz) — **dondurma kartıyla birlikte** kullanıcıya sorulur.
5. Denetçi denetimi (ön-kayıt + betik). 6. **Dondurma (Seviye 3):** `tablolar/aile3_t3_parmak.json` (SHA ‹…›), içinde betikler, bu metin, girdi dosyaları ve akış SHA'ları (§3.1), kapı ve güç çıktıları.
7. **Gerçek koşu (Seviye 3, T2'den sonra, oturumun tek koşusu):** `AILE3_A1_KOSU_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/aile3_t3.py --kuran`;
   çıktı `ciktilar/aile3/t3_sonuc.json` (SHA'ya giren; süre `t3_sonuc.gunluk.json`'da, D-10); ardından denetçi koşu denetimi; kayıt §16.3.

## §14 Sapma usulü
Dondurmadan sonra bu metin ve betikler değişmez. Her değişiklik: (i) gerekçe, (ii) sonucun görülüp görülmediği, (iii) etkilenen hücreler ile §16'ya "sapma" olarak
yazılır; Seviye 3 kullanıcı kararı (md. 58c). Sonuç görüldükten sonraki değişiklik ana hükmü değiştirmez; yalnız betimleme kolu olur. Dondurma öncesi sürüm farkları
sapma değildir, günlükte ve §16.1'de listelenir. §8.2 / §8.3 çıktısı görüldükten sonra §8.1 eşiği, §8.2 kapısı, D_MIN, karıştırma kapsamı, kesişim biçimi ve tasarım değiştirilirse bu bir sapmadır.

## §15 Açık noktalar (dizin; kartların tam metni §17'de)

**Karara bağlananlar (md. 106):** AÇIK-7 → "(c) İkinci karşılaştırma" (md. 106a) · AÇIK-1/2 → "(c) Her aşama ayrı aile" (md. 106b) · AÇIK-8 → "(b) md. 78 cümlesi aynen" (md. 106c).

| Nokta | Konu | Seviye | Bağımlılık / sıra gerekçesi |
|---|---|---|---|
| AÇIK-10 (yeni) | Sözcük karıştırmanın kapsamı: "sûre içi serbest" · "ayet içi" · "ayet son sözcüğü yerinde" | 3 (md. 106a'daki "sûre içi" lafzının yorumu; ikinci null'un tanımı) | İlk: kapı koşul kümesi (ayetli diller, D3v) ve K6 tanımı buna bağlı |
| AÇIK-11 (yeni) | Kesişimin biçimi: "yalnız iki p" · "iki p + aynı P*" · "iki p + aynı ya da katı P*" | 3 (md. 106a karar kuralına ek şart) | Kapı ölçütü (i) / (iii), §10 cümleleri ve §10.1 buna bağlı |
| AÇIK-9 | md. 28g "kırılgan" kuralının Aile 3'teki işleyişi (iki null'la) | 3 (usul; md. 72q emsali) | V paketinden önce: "md. 28g aynen" kapıya 8. koşul ekler (N4) |
| AÇIK-3 | T4h / T4s Aşama 1'de betimleme mi, hiç mi | 3 (md. 78'den kısmi sapma) | — |
| AÇIK-4 | Ayrıştırma kolları K5–K7 (iki null'la) ve 8 durumlu yorum tablosu | 2 | AÇIK-10'dan sonra (K6'nın sözcük tarafı) |
| AÇIK-6 | Markov-2 model havuzu (sözcük null'u bundan bağımsız) | 2 | AÇIK-10 / 11'den sonra |
| AÇIK-5 | Ham kol (K3) koşulsun mu (iskelet, dişli karar gereği koşulur) | 2 | — |
| V paketi | V-1 güç eşiği + kapı (iki null), V-2, V-4, V-5 | 2 (toplu) | Son: kapı AÇIK-9, 10, 11'e bağlı |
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
| D2, ρ = 0, R = 1, B = 9, `--null iki --kesisim iki_p` | iki null yolunun işlerliği (kalibrasyon değil) | çalıştı; **B = 9, q = 20: red tanım gereği imkânsız**, sonuç bilgi taşımaz; yalnız özet satırı ekrana geldi (red_orani 0,0), ayrıntı p'ler açılmadı; aynı komut ikinci kez → bayt eşit (geçici dosya silindi) | `t3_v2_duman_iki_D2_rho0.json` 0bb5ff91774d6583c7de01c5be6fb6f17f098c82c5305cd0479671ff1df9e5b8 |
| D2, ρ = 0, R = 1, B = 49, `--null markov` ve `--null sozcuk` (çıktı yazılmadı; ekran çıktısı atıldı) | yalnız süre (§8.2 maliyet kestirimi) | ≈ 6,5 sn / ≈ 2,9 sn (metin üretimi dahil) | — |
Çatal notu: bu sürümde tasarım seçimi için hiçbir sentetik deneme yapılmadı; işlerlik ve süre koşuları dışında koşu yok.

### 16.3 Sapma ve sonuç
(boş — dondurma ve koşu yapılmadı)

## §17 Kullanıcı kart sırası

Kota: tur başına en çok 3 kart (CLAUDE.md, md. 58c); Seviye 3'ler tek tek. Örnek Arapça metinler `metin_taban.metin(s, a, "ana")` ham baytı; mealler `notlar/okuma_metni.json`
`meal` alanı. Kartlar kriptoloğun önerisidir; karar kullanıcınındır. Seçenekler kart içinde (a)/(b)/(c) sırasıyla dizilir, eğilim ve görüş satırlarında **adıyla** anılır (Y-3).
**Sıra ve bağımlılık (sürüm 2):**
- **Tur 1 — karara bağlandı (md. 106):** Kart 1 AÇIK-7 → "(c) İkinci karşılaştırma" (106a) · Kart 2 AÇIK-1/2 → "(c) Her aşama ayrı aile" (106b) · Kart 3 AÇIK-8 → "(b) md. 78 cümlesi aynen" (106c).
  Kart metinleri sürüm 1.1 §17'de (git `fb35a106`); bu belgeden çıkarıldı.
- **Tur 2 (ikinci null tanımı önce):** Kart 10 (AÇIK-10) → Kart 11 (AÇIK-11) → Kart 5 (AÇIK-9). Üçü de Seviye 3, tek tek. Kapının koşul kümesi (ayetli diller, D3v, iskelet
  izdüşümü) ve ölçüt (iii) bu üç karara bağlı; Kart 10 ilk, çünkü K6'nın sözcük tarafı ve kapının ayetli dilleri onun seçimine göre kurulur.
- **Tur 3:** Kart 4 (AÇIK-3; Seviye 3) → Kart 6 (AÇIK-4; Kart 10'dan sonra) → Kart 7 (AÇIK-6).
- **Tur 4:** Kart 8 (AÇIK-5) → Kart 9 (V paketi; **son**, çünkü kapı Kart 5, 10 ve 11'in kararlarını taşır).
- **Gitme şartları:** Tur 2 kartları sürüm 2'nin denetçi denetiminden ve matematikçinin ikinci null tanımı / kesişim görüşünden sonra gider; kartlardaki "Matematikçi / denetçi"
  satırları o turda doldurulur (bugün boş, çünkü ikisi de bu sürümü görmedi). Yönetici diff'i denetimle karşılaştırır.

### Tur 2

**Kart 10 — AÇIK-10: Sözcük karıştırmanın kapsamı (Seviye 3; md. 106a'daki "sûre içi sözcük karıştırma vekili"nin tanımı).**
Örnek 91:1–3 وَٱلشَّمْسِ وَضُحَىٰهَا · وَٱلْقَمَرِ إِذَا تَلَىٰهَا · وَٱلنَّهَارِ إِذَا جَلَّىٰهَا ("Güneşe ve kuşluğuna yemin olsun, onu izlediğinde aya, onu açığa çıkardığında gündüze,").
Her ayet aynı sesle biter (fâsıla): ayet sonları birkaç sözcük arayla aynı harfleri tekrar eder. Sözcükler sûre içinde serbestçe karıştırılırsa bu kafiyeli sözcükler sûreye dağılır ve
sahte metinde kafiye düzeni kalmaz.
Üç seçenekte ortak: birim rasm-2 token (sözcük; bitişik önekler ve zamirler içinde), sözcük içi harf sırası korunur, sûreler arası geçiş yok, ≥ 101 harfli 104 sûre, B = 999,
karar iki karşılaştırmanın ikisinde de p ≤ 0,05 (md. 106a, 106b).
- (a) **Sûre içi serbest:** sûrenin bütün sözcükleri tek torbada karıştırılır (md. 106a kartındaki lafız). Kapı ayetsiz sentetik dillerle doğrudan kurulur. Kafiye ve nakarat düzeni
  sahte metinde yok olur; olumlu bir sonucun bunlardan gelip gelmediğini ayırmak Kart 6'daki K5 / K6 kollarının işi kalır.
- (b) **Ayet içi:** sözcükler yalnız kendi ayeti içinde karıştırılır; ayet sırası ve ayet boyları korunur. Kafiyeli sözcük ayetinde kalır (sonunda kalmayabilir). 2–4 sözcüklü
  kısa ayetlerde karıştırma çok az şey değiştirir → sahte metin gözlenene çok benzer, test körleşir. Kapı bütün sentetik dillerin ayetlendirilmiş sürümlerini ve D3v'yi ister.
  "Sûre içi" lafzının daraltıcı yorumu.
- (c) **Sûre içi, ayet son sözcüğü yerinde:** her ayetin son sözcüğü yerinde kalır, öteki sözcükler sûre içinde karıştırılır. Kafiye düzeni sahte metne taşınır; fâsıla ikinci
  karşılaştırmada "açıklanmış" olur. Kapı (b)'deki gibi ayetli dilleri ister. Lafza ek kısıt.
Hiçbir seçenek sözcükler arası doğal düzeni (sıfat uyumu, tamlama, kalıp ifade) sahte metne taşımaz. Öngörü (ölçülmedi): kapıdaki uyumlu yapay dilde (D3b) iki karşılaştırma
birlikte yanılabilir; o durumda kapı düşer ve size dönülür.
**Kriptolog eğilimi: sûre içi serbest** — kartınızdaki lafız; kapı en az varsayımla kurulur; kafiye ayrımı tek yerde (Kart 6, K6) yapılır, ana karşılaştırmaya gömülmez;
"ayet içi" kısa ayetli sûrelerde testi körleştirir. **Matematikçi / denetçi:** sürüm 2 turunda yazılacak.
Sade: "İkinci karşılaştırma için sahte metni her sûrenin sözcüklerini karıştırarak üreteceğiz. Sözcükler sûrenin her yerine serbestçe mi dağılsın, yalnız kendi ayetinde mi karışsın,
yoksa ayet sonundaki kafiyeli sözcükler yerinde mi kalsın?"

**Kart 11 — AÇIK-11: İki karşılaştırma birlikte nasıl okunur (Seviye 3; md. 106a karar kuralına ek şart seçenekleri).**
Örnek 33:35 إِنَّ ٱلْمُسْلِمِينَ وَٱلْمُسْلِمَٰتِ وَٱلْمُؤْمِنِينَ … ("Müslüman erkekler ve müslüman kadınlar, mü'min erkekler ve mü'min kadınlar, …"; meal kısaltılmış) ve 91:1 وَٱلشَّمْسِ وَضُحَىٰهَا ("Güneşe ve kuşluğuna
yemin olsun,"). İlki sözcük içi kalıbın (biçimbilim) birinci karşılaştırmayı (harf zinciri sahte metni) yanıltabileceği türden, ikincisi kafiyenin ikinci karşılaştırmayı (sözcük
karıştırma) yanıltabileceği türden yapıdır. İki ayrı doğal kaynak iki karşılaştırmayı **farklı periyotlarda** ayrı ayrı yanıltırsa, "iki karşılaştırmada da fazlalık" tek bir gizli
periyot gibi görünebilir.
- (a) **Yalnız iki p (md. 106a lafzı):** iki karşılaştırmada da p ≤ 0,05 yeter; en belirgin periyotlar (P*) yalnız raporlanır.
- (b) **İki p + aynı periyot:** ayrıca iki karşılaştırmanın en belirgin periyodu aynı olmalı.
- (c) **İki p + aynı ya da katı periyot:** en belirgin periyotlar aynı ya da biri ötekinin katı (ör. 7 ve 14) olmalı.
Yanlış alarm üç seçenekte de ≤ 0,05 (ek şart yalnız daraltır). Güç: tek periyotlu gerçek bir şifrede en belirgin periyot katları arasında oynayabilir (7, 14, 21); (b) bunu kaçırabilir,
(c) kaçırmaz. Rastgele iki periyodun (2–25) aynı olma olasılığı 0,042, aynı ya da katı olma olasılığı 0,174. Seçim kapıdan önce donar; kapı seçilen kuralla koşulur.
**Kriptolog eğilimi: iki p + aynı ya da katı periyot** — rastgele anahtar kontrolü mantığı: tek bir gizli periyot iki karşılaştırmada aynı periyot ailesinde iz bırakır; iki ayrı
doğal kaynağın iki ayrı periyodu bunu taklit etmesin. Bedel: güçte küçük kayıp. **Matematikçi / denetçi:** sürüm 2 turunda yazılacak.
Sade: "Test iki ayrı sahte metinle karşılaştırılıyor. İkisinde de 'fazlalık' çıkarsa, bu fazlalığın ikisinde de aynı (ya da katı olan) bir periyotta görünmesini şart koşalım mı?
Bu, iki farklı doğal sebebin birlikte 'gizli düzen' gibi görünmesini önler."

**Kart 5 — AÇIK-9: "Kırılgan" etiketi Aile 3'te nasıl işlesin (Seviye 3, usul; md. 28g, md. 72i / 72q emsali; eski V-3; sürüm 2'de iki null'a uyarlandı).**
Örnek 2:3 يُنفِقُونَ ("…verirler"): konumlu iskelet kolunda noktalar kalkar (md. 77a kaydı: BBFFWN). İskelet kolu bu tür bir yazımla ölçülen kontrol koludur.
md. 28g: "ana analizde geçemeyip bir kolda geçen sonuç da 'kırılgan' etiketi alır". K-3 (Aile 4) emsali, KARARLAR'dan aynen: md. 72i — kullanıcı: "(c) Hiçbiri" (hiçbir duyarlılık kolu
tetiklemez); md. 72q — kullanıcı önce: **"(b) Hayır, md. 28g aynen"**; yöneticinin çelişki notu (72i ile hiçbir kol tetiklemiyor) üzerine: **"(a) İkisi de kalsın"** (sonuç: 28g ilke olarak
kayıtlı, 72i aynen, o ön-kayıtta pratik etkisi yok). Emsal iki yönlüdür: ilk söz "md. 28g aynen" seçeneğinin lafzına, ikinci söz "md. 72i + 72q (a) uygulaması"na yakındır.
md. 106 sonrası: duyarlılık kolları da iki karşılaştırmayla koşulur; "kolda geçti" = kolda kesişim kararı (Kart 11'deki biçimle) geçti. Tek karşılaştırmada geçme etiket doğurmaz.
- (a) **md. 72i + 72q (a) uygulaması:** hiçbir kol "kırılgan" tetiklemez; 28g ilke olarak kayıtta (Aile 3'te pratik etkisi yok).
- (b) **md. 28g aynen:** ana kol geçmez ama bir duyarlılık kolu (K1 iskelet, K2 dişli; seçilirse K3 ham) kesişim kararını geçerse sonuç "desteklenmedi — kırılgan" etiketi alır.
  Ayrıştırma kolları (K5–K7) tetiklemez (hüküm değil yorum seçerler). Etiket hüküm değildir, paydaya girmez. Bu seçenekle kapıya 8. koşul girer: D3c'nin iskelet izdüşümü
  (K1'in iki karşılaştırmasının — 19 sembollü harf zinciri ve izdüşüm akışında sözcük karıştırma — kalibrasyonu; Kur'an metni okunmaz; §8.2).
- (c) **Yalnız iskelet tetikler:** yalnız K1. (Matematikçi: K2 ana koldan yalnız 2 ayette ayrıldığı için pratikte "md. 28g aynen" ile aynı.)
**Kriptolog eğilimi: md. 28g aynen**, kapıdaki 8. koşulla — gizli mesaj alanı yüksek riskli bir iddia alanıdır; ana ölçü "yok" derken kontrol kolunda çıkan bir sinyal sessizce
betimlemede kalmamalı; etiket ek test sayılmaz. **Matematikçi (kart 2, N4; md. 106 öncesi): md. 28g aynen, koşullu** — K1 null'u kapıda D3c iskelet izdüşümüyle sınanırsa; bu koşul
kurulmazsa "md. 72i + 72q (a) uygulaması" ("kalibrasyonu bilinmeyen bir null'a etiket bağlanmamalı"). Matematikçinin null altında etiket oranı kestirimi (≈ 0,02–0,03) α_T3 = 0,025
içindi; α_T3 = 0,05'te (md. 106b) aynı akıl yürütmeyle ≈ 0,05–0,06 beklenir (kriptolog kestirimi, ölçülmedi). **Denetçi:** ayrı Seviye 3 kart istedi (D-4); iki kullanıcı sözünün
de tırnakla verilmesini istedi (Y-2); tercih yazmadı. İki null uyarlamasını ikisi de henüz görmedi.
Sade: "Ana ölçüm 'bir şey yok' derken noktasız yazımla yapılan kontrol ölçümü 'var' derse, sonucun yanına 'kırılgan' notu düşelim mi?"

### Tur 3

**Kart 4 — AÇIK-3: T4h / T4s Aşama 1'de betimleme mi, hiç mi (Seviye 3; md. 78'den kısmi sapma).**
Örnek yok: usul sorusu (bir ölçünün ne zaman hesaplanacağı); bir ayetle gösterilecek metin özelliği yok.
Aşama 0: T4h öz-vekil null'da geçersiz (gömme yokken yanlış alarm 0,72 / 1,00); T4 testi md. 78 ile Aşama 3'e (kontrol korpusu) gitti; md. 106b ile Aşama 3 ayrı bir ailedir.
- (a) **Betimleme (md. 78 aynen):** T4h / T4s Kur'an'da hesaplanır, yalnız betimleme olarak raporlanır (Aşama 3 ailesindeki T4 testinin körlüğü bozulur).
- (b) **Hiç hesaplanmaz:** T4 Aşama 1'de hesaplanmaz, Aşama 3'e kör kalır.
- (c) **Yalnız SHA:** hesaplanır ama yalnız SHA'sı yazılır; değer Aşama 3 ön-kaydı donunca açılır.
**Kriptolog eğilimi: hiç hesaplanmaz** — betimleme değerinin tek kullanımı Aşama 3'ü etkilemek olur; "yalnız SHA" aynı ekipte "görmemeyi" taahhüde dayanır. md. 106 bu kartı değiştirmez
(T4 iki null tasarımına girmez). **Matematikçi: hiç hesaplanmaz.** **Denetçi:** sapma etiketi doğru; tercih yazmadı.
Sade: "Harf düzeni ölçümünün ikinci türünü şimdi hesaplayıp not mu edelim, yoksa ileride karşılaştırma metniyle düzgün sınanacağı için şimdi hiç bakmayalım mı?"

**Kart 6 — AÇIK-4: Olumlu sonucu doğal kaynaklardan ayırma kolları (Seviye 2; Kart 10'dan sonra).**
Örnek 55:13 فَبِأَىِّ ءَالَآءِ رَبِّكُمَا تُكَذِّبَانِ ("Öyleyse ikiniz de Rabbinizin hangi nimetlerini yalanlarsınız?") — Rahmân sûresinde aynı ayet tekrar tekrar gelir; 37:1–2 وَٱلصَّٰٓفَّٰتِ صَفًّۭا · فَٱلزَّٰجِرَٰتِ زَجْرًۭا
("Saf saf dizilenlere andolsun, sürüp azarlayanlara,") — ayet sonu kafiyesi.
Bütün kollar ana kolun kararını aynen kullanır: iki karşılaştırma + Kart 11'deki birleştirme biçimi; "kol geçti" = kolda ikisi de geçti.
- (a) **Üç kol:** K5 nakarat çıkarılmış (çıkarılan yer parça sınırı); K6 fâsıla korumalı sahte metinler — harf zinciri tarafında ayet boyu ve son 2 harf sabit, sözcük tarafında
  ayet son sözcüğü yerinde (Kart 10'da "ayet son sözcüğü yerinde" seçilirse ana karşılaştırma zaten böyledir, K6 yalnız harf zinciri tarafını değiştirir); önce ayetli sentetik dil
  D3v'de kapıdan geçmeli; K7 liste ayetleri çıkarılmış (liste dilbilimciden, sonuç görülmeden) + 8 durumlu yorum tablosu (§9.2); tek olumlu yorum "hepsi geçti" (kesişim–birleşim;
  kollar aileye girmez).
- (b) **Yalnız K5 + K6** (4 durumlu tablo).
- (c) **Kol yok:** olumlu sonuç yalnız "periyodik bileşen var" diye yazılır.
**Kriptolog eğilimi: üç kol**; K7 listesi gecikirse "yalnız K5 + K6". **Matematikçi (md. 106 öncesi): üç kol** koşullarıyla (hepsi §9.2'ye işlendi). Not: hiçbir kol Arapça biçimbilimini
ayırmaz; md. 106a'dan beri o iş ikinci karşılaştırmanındır. **Denetçi:** kart biçimi tam; ayrı görüş yok. İki null uyarlamasını ikisi de henüz görmedi.
Sade: "Test 'düzen var' derse, bunun bilinen nakarat, kafiye ve sıralı listelerden gelip gelmediğini anlamak için şimdiden hangi ek kontrolleri yazalım?"

**Kart 7 — AÇIK-6: Harf zinciri sahte metninin kuralı (birinci null, Markov-2) (Seviye 2; Kart 10 ve 11'den sonra).**
Örnek yok: soru, karşılaştırma için üretilecek sahte metinlerin kuralıyla ilgili; bir ayetle gösterilebilecek metin özelliği değil. B bu karttan çıktı (md. 106b: B = 999).
md. 106 sonrası: bu kart yalnız birinci karşılaştırmayı (harf zinciri) ilgilendirir; ikinci karşılaştırma (sözcük karıştırma) her sûrenin kendi sözcüklerini kullandığı için sûreler
arası harf dağılımı farkını zaten taşır. Bu yüzden "sûre başına model"in artısı kesişim kararında küçülür (öngörü, ölçülmedi; kapının heterojen koşulları sınar).
- (a) **Tek model:** Markov-2, tek model (bütün ana akışın sûre içi üçlüleri).
- (b) **Sûre başına model:** Markov-2 — artısı: sûreler arası harf dağılımı farkını taşır (D-11); eksisi: kısa sûrelerde sahte metin gözleneni kopyalar, test körleşir.
  (Ara yol: üç boy grubunda grup başına model; yalnız kapı heterojen koşulda düşerse önerilir.)
- (c) **Markov-3** (sahte metin gözleneni kopyalamaya başlar; biçimbilim uyumsuzluğunu yine taşımaz; md. 106a'dan beri biçimbilim ikinci karşılaştırmanın işi).
**Kriptolog eğilimi: tek model** + kapıda heterojen koşullar. **Matematikçi (md. 106 öncesi): tek model** (M2, M9). **Denetçi:** "sûre başına model"in artısı karta yazılsın dedi
(yazıldı); örnek yok gerekçesi istedi (yazıldı).
Sade: "Karşılaştırma için üretilecek 'sahte Kur'an' metinlerinden harf zinciriyle üretilenleri, bütün metinden çıkarılmış tek bir kuralla mı üretelim, her sûreye ayrı kuralla mı?"

### Tur 4

**Kart 8 — AÇIK-5: Düzeltmesiz eski metinle kontrol ölçümü (ham kol, K3) (Seviye 2).**
Örnek yok: ana ile ham kol arasındaki fark 13 sûre ilk ayetinde toplam 25 harf ve 12:39 / 12:41'deki diştir (md. 83, 86); farkı göstermek için ham kol metni açılmalı, bu kart
için açılmadı. İskelet (md. 79) ve dişli (md. 83a) kolları karar gereği zaten koşulur; sürüm 0'daki "yalnız iskelet" seçeneği md. 83a'yı düşürdüğü için kaldırıldı (D-5).
- (a) **Koşulmaz:** ham kol koşulmaz (md. 83 ile yerine geçti).
- (b) **Betimleme olarak koşulur:** ham kol da betimleme olarak, iki karşılaştırmayla koşulur.
**Kriptolog eğilimi: koşulmaz.** **Matematikçi: koşulmaz** (iskelet + dişli koşulur). **Denetçi:** "yalnız iskelet" seçeneğinin kalkmasını istedi (yapıldı); ham kol için görüş yok.
Sade: "Ana ölçümün yanında, düzeltmeden önceki eski metinle de bir kontrol ölçümü yapalım mı? Fark yalnız birkaç sûre başındaki 25 harftir."

**Kart 9 — V paketi (Seviye 2, toplu onay önerisi; Kart 5, 10 ve 11'den sonra).**
Örnek yok: hepsi sentetik deneme ve hesap usulü.
- **V-1** Güç eşiği: kesişim kararının gücü, güç dillerinin (D1, D2, D3) hepsinde Clopper–Pearson alt sınırı ≥ 0,80 (R = 200 → ≥ 170 / 200; B_güç = 99); eşiğin kökeni "aranırken
  bulundu" (§8.1); md. 106c gereği güç cümlesini değil §8.5 tablosunu ve çelişki notunu doldurur. Kalibrasyon kapısı §8.2 (sürüm 2): iki null kesişimi; 7 sentetik koşul (D1, D2, D3,
  D3b, D3c, heterojen γ 0,15 / 0,3) + Kart 5'te "md. 28g aynen" seçilirse D3c iskelet izdüşümü + Kart 10'da ayetli kapsam ya da Kart 6'da K6 seçilirse D3v (ve ayetlendirilmiş diller);
  R0 = 500, her null B = 99; üç ölçüt: (i) kesişim kararı sayısı ≤ 37 / 500 (α* = 0,05'ten %99 sınırı), (ii) max(p_M, p_S) ortalaması ≥ 0,468, (iii) Kart 11 biçimine göre iki
  null'da ortak yanlılık yok (|ortalama z_P| ≤ 0,179). Doğru kalibre bir kesişimde 7 koşulda yalnız şansla en az bir düşme ≤ ≈ %7,5. Düşerse kullanıcıya dönülür, yeni tohumla yeniden koşma yok.
- **V-2** Her null'da eşitlik gözlenen aleyhine; tam sayı karar (r + 1)·q ≤ B + 1, q = 20, her null'da ayrı; tek yönlü üst uç; p_∩ = max(p_M, p_S) raporlanır.
- **V-4** §8.2 / §8.3'te parça boyları sentetik (Kur'an sûre boyları kullanılmaz).
- **V-5** Tohum şeması: gerçek koşu Markov `[20261208, 31, kol, s]`, sözcük `[20261208, 32, kol, s]`; sentetik 93 / 95; kapı kök 94 alt 1–5, güç alt 11–15 (§6.2, §6.3, §8.2, §8.3);
  D3c dil örneği tohumu §8.2; ortam §12.
**Kriptolog eğilimi:** toplu onay. **Matematikçi / denetçi:** sürüm 1.1 kapısını onaylamışlardı (N1 / N5; Y-4); iki null kapısı için görüşleri sürüm 2 turunda yeniden alınacak.
Sade: "Testin kendisi doğru çalışıyor mu diye önce yapay metinlerde sınamanın kurallarını toplu olarak onaylar mısınız?"
**Ek bilgi sorusu (karar kartı değil; körlük beyanı için, §11.1 madde 9):** "Mod C'de (kuran_v22) harf ya da sesli / sessiz dizisi üzerinde periyot, otokorelasyon ya da spektrum
hesabı yapıldı mı?"
