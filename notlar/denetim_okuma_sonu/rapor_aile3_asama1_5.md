# Denetim raporu — Aile 3 Aşama 1 ön-kayıt sürüm 3.3 (rapor 5; dar)

Mercek Oturum 22, 2026-12-08. Denetçi (bağımsız). Denetlenen: `notlar/ONKAYIT_aile3_asama1.md` sürüm 3.3 (28ca1aa6): Kart 6 (§17), §9.2, §8.2 D3v kısa ayet
rejimi, §6.2 kesim tohumu, md. 110 işlenişi. Kaynaklar: rapor 4, matematikçi kart 5, KARARLAR md. 110. Kur'an üzerinde istatistik yok; `metin_taban.metin()` yalnız
kart örneklerinin bayt eşitliği için çağrıldı.

## Karar: **KALIR** (dar; Kart 6'yı durdurmaz, Z-5 tek ifade düzeltmesiyle gidebilir)

**Kart 6 denetçi satırı (sürüm 3.3 için):** "Kart 6 kullanıcıya gidebilir: K6′ tanımı tek anlamlı (çıkarılan yer parça sınırı değil, yeni null ve kol kapısı yok), 8 / 4 durumlu
tabloların 12 cümlesi yazılı cümle kuralından birebir üretiliyor, Arapça ve mealler ham bayt eşit, alıntılar kaynakla aynı; yalnız Sade'deki 'neredeyse hiçbir şey göremeyeceğini
gösterdi' ölçülmemiş bir öngörüdür, 'gerekçelendirdi (aritmetik; Kur'an'da ölçülmedi)' diye yazılmalı (Z-5)."

## 1. Otomatik denetimler
| Denetim | Sonuç |
|---|---|
| `turkce_denetim.py` (`tablolar/`) | 0 karşılıksız kök; okunan ayette tabloda olmayan kök 0 ✓ |
| `boyut_denetim.py` | rc 0 ✓ |
| `anahtar_denetim.py` (`PYTHONHASHSEED=0`) ↔ tohum0 tabanı | diff 1 satır: taranan 83654 / taban 83629, BOZUK 258 = 258 (rapor 3–4 ile aynı; sürüm 3.3 değiştirmedi) → Z-3 devreder |
| `betikler/aile3_t3.py` SHA256 | `63a2b1d4…8f5bcb22` = belgedeki ✓; `git diff ef2e4c12 28ca1aa6 -- betikler` boş ✓ |
| 28ca1aa6 kapsamı | yalnız `ONKAYIT_aile3_asama1.md` ✓; KARARLAR'a yazılmadı ✓ |

## 2. Rapor 4 bulgularının durumu
- **Z-1 kapandı:** §6.2 (satır 437–439), §9.2 ortak kural 6, Kart 9 V-5: kesimli kollarda `[.., 31 | 32, kol, s, k]`, kesimsiz kollarda dört bileşen; tekillik (s, k)
  üzerinden; betik sürüm 4'te (betik değişmedi beyanı doğru).
- **Z-2 kapandı:** §9.2 K6 (b) Markov tarafı (i) sembol düzeyi, (ii) gövde başı (önceki ayetin sabit son harfi + boşluk), (iii) köprü (son 2 harfe koşullu, düz ekleme yok),
  (v) çekiliş sırası yazılı; matematikçi kart 5 S1.4 ile aynı.
- **Ö-1 kapandı:** (b)'de "gecikirse" yok; geri çekilme kuralı (a) ve (b)'nin içinde ve §9.2 K7 maddesinde; "K7 listesi yoksa" ✓. Kalıntı: Kriptolog eğilimi satırının son
  cümlesi hâlâ "K7 gecikirse" diyor (Ö-6).
- **Ö-4 kapandı** (§11.3 madde 22 düzeltmesi), **Ö-5 kapandı** (satır 788), Ö-2 / Ö-3 Kart 7 kayıt satırında ✓.
- **Z-3 açık** (yöneticinin işi; sayı değişmedi).

## 3. K6′ tanımı
- **Tek anlamlı:** son rasm-2 token çıkar; yer parça sınırı değil, kalan akış sonraki ayetin ilk tokenına tek boşlukla bitişir; tek tokenlık ayet bütünüyle çıkar; parça = sûre;
  Markov modeli kolun kendi akışından (yapay kavşak üçlüleri dahil; ortak kural 3); sözcük null'u §6.3 aynen; tohum dört bileşen, kol 6. Ana akışta harfsiz token yok (§6.3),
  "son token" boş olamaz ✓.
- **"≈ %8" aritmetiği:** 6236 / 77.430 = %8,05 ✓ (77.430 AILE3_ASAMA0_rapor'daki bilinen token sayısı). Kesinlik notu: kol 104 sûre üzerindedir, eşik altı 10 sûrenin
  ayetleri pay ve paydadan düşer; oran yine ≈ %8 (Ö-7). Oran sözcük payıdır; T3 harf üzerindedir, harf payı ölçülmedi.
- **Tablolar:** cümle kuralı (§9.2 satır 801–806) ile 8 + 4 = 12 tablo cümlesi programla yeniden üretildi; **12 / 12 belgede birebir** ✓. (b) örnek cümlesi ve 2 durumlu
  K5 cümleleri kuralla tutarlı ✓.
- **D3v kısa ayet rejimi:** matematikçi S1.5 önerisiyle aynı (medyan 25); yalnız (b)'yi ilgilendirir. Tohum boşluğu Z-4'te.

## 4. Kart 6 metni
- Arapça: 55:13, 37:1, 37:2, 37:3, 77:15, 2:1, 19:1 `metin()` ile **ham bayt eşit**; Kart 6'daki son sözcükler صَفًّۭا / زَجْرًۭا ve "kalan akış" tokenları da bayt eşit ✓.
  Mealler `okuma_metni.json` `meal` ile birebir ✓.
- Alıntılar: matematikçi kart 5 S4 (Kart 6, 4, 7) ve denetçi rapor 4 satırı kaynakla **birebir** ✓; rapor 0 alıntısı ✓. Kriptolog eğilim değişikliği (sürüm 3.2: "üç kol") doğru beyan.
- (öngörü, ölçülmedi) etiketleri: maliyet, K7 yükü, (b) uyarısı, yapay komşuluk etiketli ✓. İstisna Z-5.
- md. 110: KARARLAR ile seçenek adları ve "seçilmedi" etiketleri (§1, §6.1, §15, §17, günlük) tutarlı; açık kalan AÇIK-3 / AÇIK-6 izi yok ✓.

## 5. Bulgular
**Zorunlu:**
- **Z-5 (Kart 6, kart gitmeden):** Sade, "Matematikçi, (b)'nin bu metinde neredeyse hiçbir şey göremeyeceğini gösterdi" — Kur'an'da ölçülmemiş öngörü, etiketsiz ve
  "gösterdi" ile kanıt gibi. Matematikçi kart 5 S1.2 kendisi "olasılık sınıf dağılımına bağlı, ölçülmedi" diyor. Düzeltme: "… göremeyeceğini gerekçelendirdi (aritmetik;
  Kur'an'da ölçülmedi)". Gövde paragrafındaki "gösterdi (aritmetik; Kur'an'da ölçülmedi)" etiketli, kabul edilebilir.
- **Z-4 (§8.2 satır 626; yalnız (b) seçilirse, dondurmadan önce):** "rejim, parçanın alt 5 akışından ilk çekiliştir" — alt 5 akışı parça başına değil tekrar başınadır
  (`[.., 94, k, 5, i+1]`, satır 633). Parçanın akışı tanımsız. Düzeltme: ya alt 5'e parça bileşeni eklenir (`[.., 94, 9, 5, i+1, j+1]`) ya da çekiliş sırası yazılır (tekrar
  akışından parça parça: önce rejim, sonra ayet boyları, sonra sonek).
- **Z-3** (devreden; yöneticinin işi): anahtar tabanı.

**Önerilen:**
- **Ö-6** Kart 6 Kriptolog eğilimi son cümlesi "K7 gecikirse" → "K7 listesi dondurmaya kadar yoksa".
- **Ö-7** "6236 ayet / ≈ 77 bin" yanına "(104 sûrede biraz az; oran ≈ %8; sözcük payı, harf payı ölçülmedi)".
- **Ö-8** Z-1 kuralında k numaralamasının boş olmayan kesimler üzerinden olduğu yazılsın (ardışık iki çıkarılan ayet arası boş kesim sayılmaz).
- **Ö-9** Cümle kuralında parça sırası ("önce 'ayırt edilemedi' parçası") açık yazılsın; tablolar zaten bu sırada.
- **Ö-10** Sade (c) seçeneğini anmıyor; "(c) hiç ek kontrol yazmamak" yarım cümlesi eklenebilir.
