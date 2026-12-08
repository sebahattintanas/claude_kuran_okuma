# Denetim raporu — Aile 3 Aşama 1 ön-kayıt sürüm 3.4 (rapor 6; dar)

Mercek Oturum 22, 2026-12-08. Denetçi (bağımsız). Denetlenen: `notlar/ONKAYIT_aile3_asama1.md` sürüm 3.4 (8b9951b4; dosya SHA256 `3d772372…0d8500`): md. 111'in
işlenişi (§9.2, §10), §8.2 D3v (Z-4 düzeltmesi ve sürüm 3.4 kuralları), Tablo A–D, §17 Tur 4 kartları (8, 12, 9). Kaynaklar: KARARLAR md. 28(g), 107, 109, 111; rapor 3, 5;
matematikçi kart 1, 2, 4. Kur'an üzerinde istatistik yok; Kur'an metni açılmadı. Aritmetik `/tmp` içinde scipy ile (yapısal; Kur'an verisi değil).

## Karar: **KALIR** (dar; Z-6 D3v tek anlamlı değil, Z-7 Kart 12 Sade; Z-3 devreden)

## Tur 4 kartları — gidebilir mi
| Kart | Gidebilir mi | Denetçi satırı (tek cümle) |
|---|---|---|
| Kart 8 (AÇIK-5; Seviye 3) | **Evet** (Ö-11 isteğe bağlı) | "Kart 8 gidebilir: Seviye 3'e yükseltme CLAUDE.md kuralına uygun, md. 107 sözü ve md. 28(g) alıntısı kaynakla aynı, (c) md. 107 parantezinin lafzına dayanıyor ve 322.581 + 25 − 2 = 322.604 doğru; Sade'deki 'birkaç sûre' 13 sûredir." |
| Kart 12 (AÇIK-12; Seviye 3) | **Z-7 düzeltilip matematikçi 0,5'i gördükten sonra** | "Kart 12 Z-7 düzeltmesiyle gidebilir: aritmetik bir yuvarlama dışında doğru (0,049 → 0,052; 0,058; %18 / %32 / %79), alıntılar aynen; ama Sade 'şimdiden biliyoruz' diyerek öngörüyü bilgi gibi sunuyor ve (b)'nin büyük olasılıkla sorunu çözmediğini söylemiyor; (b)'nin 0,5'i yazılı ilkeden çıkmıyor (ilke ≈ 0,64 verir), 'aranırken bulundu' etiketi bu yüzden yerinde." |
| Kart 9 (V paketi; Seviye 2) | **Hayır, şimdilik: Kart 12 kararından ve Z-6 düzeltmesinden sonra** | "Kart 9 Kart 12'den sonra ve Z-6 düzeltildikten sonra gidebilir: V-1, D3v'yi §8.2'ye gönderme yaparak onaylatıyor, D3v'de ayet sınırının nereden sayılacağı ise iki türlü okunabiliyor; '%8,7' Kart 12'nin (a) seçeneği altında geçerli." |

## 1. Otomatik denetimler
| Denetim | Sonuç |
|---|---|
| `turkce_denetim.py` (`tablolar/`) | 0 karşılıksız kök; okunan ayette tabloda olmayan kök 0 ✓ |
| `boyut_denetim.py` | rc 0, çıktı yok ✓ |
| `anahtar_denetim.py` (`PYTHONHASHSEED=0`) ↔ tohum0 tabanı | diff 1 satır: taranan 83654 / taban 83629, BOZUK 258 = 258 (rapor 3–5 ile aynı) → **Z-3 devreder** |
| `betikler/aile3_t3.py` SHA256 | `63a2b1d4…8f5bcb22` = belgedeki ✓; `git diff 28ca1aa6 8b9951b4 -- betikler` boş ✓ |
| 8b9951b4 kapsamı | yalnız `ONKAYIT_aile3_asama1.md` ✓; KARARLAR'a yazılmadı ✓ |

## 2. md. 111'in işlenişi
- **§9.2 tek anlamlı ✓.** Kollar K5 + K6 + K7; K6 tanımı "bağlayıcı", sürüm 3.3 ile aynı; geri çekilme iki dallı (K7 yok → K5 + K6; K6 kapısı düşer → K5 + K7 / yalnız K5); ortak kural 6'da
  Ö-8 (boş olmayan kesim) işlendi. md. 111'deki seçenek adları ve "kriptolog ve matematikçi (a); denetçi tercihsiz" ifadesi §17 ile aynı.
- **K6′ "seçilmedi" ✓.** Satır 305'ten sonra K6′ yalnız "seçilmedi" / tarihçe bağlamında geçiyor (470, 793, 805, 848, 1060, 1093, 1229, 1238); kurulum ya da kod izi yok.
- **Güç ≈ 0 uyarısı ✓:** §9.2 (ayrı madde + K6 tanımı içinde), §10 ("geçerse" maddesi) ve ek cümle 3'te; "açıklama kanıtı değil" üç yerde. Etiket "aritmetik, Kur'an'da ölçülmedi" ✓.
  Kozmetik: §10'daki "matematikçinin aritmetik gerekçesi (kart 5 S1.2) ≈ 0'dır" cümlesi "gerekçe gücün ≈ 0 olduğunu söyler" olmalı (Ö-12).

## 3. D3v (Z-4 düzeltmesi ve sürüm 3.4 kuralları)
- **Z-4 kapandı:** alt 5 parça başına `[.., 94, 9, 5, i+1, j+1]`; §8.2 tohum şemasında eski `[.., 94, k, 5, i+1]` düştü; V-5 ile aynı. Çekiliş sırası (rejim → boylar → sonek →
  ekleme) yazılı. Tohum bileşenlerinde sıfır yok; alt 1–5 ve dil örneği (`…, 1000`) çakışmıyor ✓.
- **Tek anlamlı olanlar:** < 8 harflik artığın önceki ayete katılması; parça boyunun sonek öncesi boy olması; K6 kol kapısında parçanın ilk tokenının sabit, son tokenının ayet sonu
  kuralıyla sabit olması (V-6 ile aynı) ✓.
- **Z-6 (tek anlamlı değil):** §8.2 D3v (2)(b), "ayet sınırı, kümülatif harf sayısının ulaştığı token'ın sonuna kaydırılır". İki okuma mümkün:
  (A) sınırlar çekilen boyların ham kümülatif toplamlarında (Σ L) hesaplanır, sonra her biri token sonuna kaydırılır; (B) her ayetin L'si bir önceki **kaydırılmış** sınırdan sayılır.
  İki okuma farklı ayet dizileri verir. (A)'da iki ardışık toplam aynı token içine düşerse boş ayet doğar (kural yok). Ayrıca "çekiliş parçanın harfleri bitene kadar sürer"in
  hangi konuma (ham toplam mı, kaydırılmış sınır mı) bakıldığı yazılı değil; bu, çekiliş sayısını, dolayısıyla aynı akıştaki (c) sonek ve (d) ekleme çekilişlerini değiştirir →
  bayt eşit yeniden üretim tanıma bağlı değil koda bağlı kalır. **Düzeltme:** bir cümle: "her ayetin L'si önceki (kaydırılmış) sınırdan sayılır; sınır, o noktadan L'inci harfi
  içeren token'ın sonudur; kalan harf sayısı 0 olunca çekiliş durur" (ya da (A) seçilir ve boş ayet kuralı yazılır). Sonuç görülmeden, dondurmadan ve Kart 9'dan önce.
- Ö-13: D3v'de K6 Markov modelinin sonek eklenmiş akıştan kurulduğu (ortak kural 3 "kolun kendi akışı") açıkça yazılabilir.

## 4. Tablo A–D
Cümle kuralı (§9.2) bağımsız bir programla (`/tmp/den6/gen.py`; Kur'an verisi okumaz) yeniden uygulandı: **18 / 18 cümle belgede birebir** (A 8, B 4, C 4, D 2); her tabloda
bütün durumlar var; ek cümle 1 / 2 / 3 koşulları ve Ö-9 parça sırası tutuyor ✓. Kural gereği "Nakarat ayetleri çıkarılınca ve ayet içi yapı ve ayet sonları korunan vekillere
karşı" ve tek kollu Tablo D'de "(kolların gücü düşüktür)" gibi biçim pürüzleri var; kural donmadan değiştirilecekse kural + tablo birlikte değişmeli (öneri değil, not).

## 5. Tur 4 kartları
**Seviyeler:** Kart 8 → 3 (gerekçe: md. 107'nin kapsamını belirler; "emin olunamayan bir üst seviyeye" ✓). Kart 12 → 3 (eşik ön-kayıt tanımıdır, normalde Seviye 2; kapının
sonucunu belirlediği ve md. 109 kaydı "ayrıca sorulur" dediği için yükseltme savunulabilir ✓). Kart 9 → 2 toplu ✓. Tur başına 3 kart, kota içinde ✓.

**Alıntılar (programla, boşluk normalleştirilerek kaynakta alt dizgi):** md. 107 sözü "(b) md. 28g aynen" ✓; md. 28(g) "ana analizde geçemeyip bir kolda geçen" ✓; md. 107
parantezi (K1, K2) ✓; matematikçi kart 1 "(a) iskelet + dişli…" ✓ (kart 2 "doğru" ✓); kart 4 S4-4 ✓; rapor 3 Ö-2 ve §5 ✓; rapor 3 §10 ✓; rapor 5 Kart 6 satırı ✓. Kart 12
"Beklenen" sayıları (|m_6| 0,55–0,83; ≈ 1,5 kat; 0,06–0,085) matematikçi kart 4 S2.3 tablosuyla tutarlı ✓.

**Kart 12 aritmetiği (24 bağımsız N(0,1), çift yönlü Bonferroni c = 3,078; tek P'de kayma d):**
| İddia | Yeniden hesap | Durum |
|---|---|---|
| taban ≈ 0,049 | 0,04882 | ✓ |
| 0,179 → +0,0004 | +0,00033 | **≈ +0,0003** (Ö-14) |
| 0,5 → 0,049 → 0,052 (+0,003) | 0,05173 (+0,00291) | ✓ |
| 0,8 → 0,058 (+0,009) | 0,05771 (+0,00889) | ✓ |
| Bin(500; 0,065) > 37 ≈ %18 | %18,1 | ✓ |
| 0,07 ≈ %32 | %32,3 | ✓ |
| 0,085 ≈ %79 | %78,6 | ✓ |
| %95'e ≈ 0,095'te | 0,095'te %94,0; %95'e ≈ 0,0965'te | **yaklaşık** (Ö-14) |
Ek bulgular:
- **Ö-15 (önemli, karta bir cümle):** (b)'nin ilkesi "tek periyotta yanlış alarmı ≈ 0,005'ten az kaydıran sapma kapıyı düşürmesin" yazılı; aynı aritmetikle +0,005'e karşılık
  gelen kayma ≈ 0,64'tür, 0,5 değil. 0,5 ilkeden türemiyor, "yarım SS" yuvarlak sayısıdır → ayar serbestliği bir derece daha; "aranırken bulundu" etiketi doğru, ama gerekçe
  cümlesi "ilke ≈ 0,64 verir, 0,5 daha tutucu yuvarlak seçimdir" diye dürüstleşmeli.
- **Ö-16:** gerekçe tek periyot kayması üzerinden; matematikçi kart 4 S2.3 tablosu kalıntının birden çok P'de birlikte kaydığını gösteriyor (f %10'da 4 P 0,179'u aşıyor, toplam
  0,057; f %15'te 0,067). Tek-P aritmetiği toplam etkiyi küçük gösterir; kartta "birden çok P birlikte kayarsa etki toplanır" notu.
- **Ö-17:** (a)'daki "dönüşte V-8 betimlemesi önünüzde olur" V-8'in Kart 9'da onaylanmasına bağlı → "(V-8 onaylanırsa)".
- **Ö-18:** V-1'deki "≈ %8,7 / %1,1" (iii)'ün 0,179 olduğu (a) için geçerli; (b) / (c)'de koşul başı şansla düşme ≈ %0,9'a, 8 koşulda ≈ %7,5'e iner. V-1'e "(Kart 12 (a) altında)" eki.

**Sade'ler:**
- Kart 8: dürüst; "birkaç sûre başındaki 25 harf" → "13 sûre başındaki 25 harf" (Ö-11).
- **Z-7 (Kart 12, kart gitmeden):** Sade "sınavın bu ölçütte büyük olasılıkla takılacağını şimdiden **biliyoruz** (öngörü, ölçülmedi)" — etiket ile fiil çelişiyor (Z-5 emsali);
  ayrıca (b) "biraz gevşetelim mi" diye sunuluyor ama gövdede yazılı olan "(b) ile de büyük olasılıkla takılır" ve "sayı öngörü bilinirken seçildi" Sade'de yok; kullanıcı (b)'yi
  çözüm sanabilir. Düzeltme: "…takılacağını **bekliyoruz** (öngörü, ölçülmedi)… şimdiden biraz gevşetelim mi (b; bu sayı da öngörüye göre büyük olasılıkla yetmez ve beklentiyi
  bilirken seçildi)…".
- Kart 9: dürüst; D3v / K6 kol kapısını anmıyor (bilgi eksik, yanıltıcı değil).

**"(öngörü, ölçülmedi)" etiketleri:** Kart 8 "ne kadar fark eder" ve maliyet ✓; Kart 12 "Beklenen" ve (b) sınır (1) ✓; Kart 9 süre "kestirim" ✓. İstisna Z-7.

**Sıra / gitme şartı (Ö-19):** §17 "Kart 8 ve Kart 9 bunu beklemeden gidebilir (yönetici kararı)" cümlesi aynı paragraftaki "Kart 12 Kart 9'dan önce gelir … Kart 9 son kalır"
ile çelişiyor; Kart 9'un V-1'i Kart 12'ye bağlı. Ayrıca "yönetici kararı" ifadesi kriptoloğun metninde yöneticinin henüz vermediği bir kararı kayıtlı gibi gösteriyor → "Kart 8
beklemeden gidebilir; Kart 9 Kart 12'nin kararından sonra (yönetici sıralar)".

## 6. Bulgular
**Zorunlu:**
- **Z-6** §8.2 D3v (2)(b): ayet sınırı kaydırmasının sayım başlangıcı ve çekilişin durma koşulu iki türlü okunuyor; boş ayet kuralı yok → bir cümleyle sabitlenmeli (Kart 9 ve dondurmadan önce).
- **Z-7** §17 Kart 12 Sade: "biliyoruz" → "bekliyoruz"; (b)'nin büyük olasılıkla yetmediği ve "aranırken bulundu" olduğu Sade'ye girmeli (kart gitmeden).
- **Z-3** (devreden; yöneticinin işi): anahtar tabanı 83654 / 83629.

**Önerilen:** Ö-11 (Kart 8 "13 sûre"), Ö-12 (§10 cümlesi), Ö-13 (D3v Markov modeli sonekli akıştan), Ö-14 (+0,0003; %95 ≈ 0,0965), Ö-15 (0,5 ilkeden türemiyor; ilke ≈ 0,64),
Ö-16 (çok-P toplamı), Ö-17 (V-8 koşulu), Ö-18 (%8,7 Kart 12 (a) altında), Ö-19 (gitme şartı çelişkisi).

**Kapanan:** Z-4 (parça bileşeni + çekiliş sırası), Z-5 (md. 111 kaydı), Ö-6, Ö-7 (gerekçeli uygulanmadı), Ö-8, Ö-9, Ö-10.
