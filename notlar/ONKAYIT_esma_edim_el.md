# EK ÖN-KAYIT 2 — Edim sınıfı: bağımsız el etiketiyle yeniden sınama

**Durum:** DONDURULDU (bu dosyanın ilk commit'i dondurma commit'idir). Etiketleme ve test bu commit'ten SONRA.
**Tarih:** 2026-12-04. **Kullanıcı kararı:** "2" (bağımsız el etiketlemesi) — `notlar/KARARLAR_okuma_sonu.md` madde 14.
**İlişki:** `notlar/ONKAYIT_esma_edim.md` (H-e1; mekanik ölçüt κ = 0,65 ile "ölçüt yetersiz" kaldı). Bu dosya
aynı soruyu, mekanik ölçüt yerine **el etiketiyle** sınar.

## 1. Neden
Mekanik sınıflayıcı, elle 'edime bağlı' olan tokenların yaklaşık üçte birini kaçırıyor (şart cevabı, esmâdan
sonraki tümleç, 'rabbeke' yapısı). Soru ölçüm aracından bağımsız olarak bir kez daha sorulur.

## 2. Veri ve yeniden kullanım uyarısı
- Evren: doğrulama kümesinin (sûre 1 ve 9–32) 'ilahi' kararlı 342 esmâ tokenı
  (`ciktilar/esma_edim_dogrulama.json` anahtarları; el kararları `yamalar/esma_dogrulama/`).
- **Bu veri H-e1 testinde bir kez kullanıldı** (toplu sonuç görüldü: ayet düzeyinde celâl payı %11,6 / %26,5).
  Bu yüzden buradaki sonuç bağımsız bir doğrulama DEĞİLDİR; "aynı veride, bağımsız etiketleyiciyle
  yeniden sınama"dır ve öyle raporlanır.

## 3. Etiketleme
- Etiketleyici: okumayı ve hipotezi görmemiş ayrı bir ajan. Ajana ton, mekanik sınıf, test sorusu ve
  önceki sonuçlar VERİLMEZ; yalnız ayet metni (token işaretli) ve aşağıdaki tanım verilir.
- Girdi: `yamalar/esma_dogrulama/etiket_girdi.txt` (anahtar + ayetin tam metni, token ⟦ ⟧ içinde).
- Tanım (ajana aynen verilir):
  - **Ş — şart cevabı:** esmâ cümlesi, faili Allah dışı bir varlık olan bir şart cümlesinin (in / men / mâ /
    lev / immâ … ile kurulan) cevabıdır ya da cevaba 'fe' ile bağlanan gerekçesidir. Şartla bağı olmayan,
    ayet sonunda bağımsız gelen kapanış (ör. 've'llâhu …', 've kâna'llâhu …') sayılmaz.
  - **İ — iliştirme:** esmâ sözcüğünün kendisinde ya da esmâ öbeğinde (esmâyı yöneten lafız / 'rabb' /
    'inne' / 'kâne' / 'kefâ' ile esmâ arası ve esmânın kendi tümleci) Allah dışı bir varlığa dönen zamir
    vardır ('mevlâkum', 'bikum rahîm', 'rabbuke … ', 'bimâ ta'melûne xabîr', ''alîmun bimâ yef'alûn').
    Allah'a dönen zamir sayılmaz ('bi-'ibâdihî'deki 'hî').
  - **A — algı / söz:** esmâ, faili Allah dışı bir varlık olan bilme / görme / bulma / sanma fiilinin nesnesi
    ya da içeriğidir; ya da Allah dışı bir varlığın sözünün (qâle / qâlû / qul … ile aktarılan söz, dua dahil)
    içindedir. Söz bittikten sonra gelen anlatıcı cümlesi sayılmaz.
  - **G — emir + gerekçe:** esmâ cümlesi, hemen öncesindeki, bir varlığa yönelik emrin gerekçesi olarak
    'inne' ile bağlanır ('ve'stağfiru'llâhe inna'llâhe ğafûrun rahîm').
  - Konuşan Allah olduğunda 1. şahıs zamiri 'varlık' sayılmaz.
  - Sınıf: işaretlerden en az biri varsa **E+**, hiçbiri yoksa **E0**; gerçekten karar verilemiyorsa **?**.
- Çıktı: `yamalar/esma_dogrulama/ajan_etiket.json` (anahtar → sınıf, işaretler, kısa gerekçe).

## 4. Test (H-e1 ile eş; yalnız sınıf kaynağı değişir)
- Birim ayet. Ayet sınıfı: 'ilahi' tokenlardan en az biri E+ ise E+; hepsi E0 ise E0; geri kalan '?' (dışarıda).
- Sonuç: ayetin 'ilahi' tokenlarından en az biri `tablolar/esma_ton.json`'da 'celâl' tonlu.
- T = E+ ayetler içindeki celâl'li ayet sayısı; null: etiketler uzunluk bandı (≤10, 11-20, 21-30, >30)
  içinde karıştırılır; 10.000 permütasyon; tohum 20261204; tek yönlü (alt kuyruk); α = 0,05.
- Güç koşulu: E+ ayet < 30 ise "güç yetersiz".
- Duyarlılık kolları (birlikte raporlanır): '?' → E+; '?' → E0; token düzeyi; ''azîz + hakîm' çiftli ayetler
  çıkarılmış.
- Betik: `betikler/esma_edim_test.py`'nin mantığı; sınıf alanı ajan etiketinden doldurulur
  (`betikler/esma_edim_el_test.py`).

## 5. Raporlanacak uyum ölçüleri (test değil)
- Ajan etiketi ↔ mekanik sınıf (342 token): uyum ve κ.
- Ajan etiketi ↔ önceki el denetimi örneklemi (100 token; `kappa_el.json`): uyum ve κ. Bu κ < 0,60 ise
  kavramsal tanımın kendisi iki etiketleyici arasında tutarsız demektir; sonuç "tanım belirsiz" notuyla
  raporlanır.

## 6. Karar kuralı
- p < 0,05 ve ''azîz + hakîm' kolu da p < 0,05: "el etiketiyle desteklendi (aynı veride)".
- p < 0,05 ama ''azîz + hakîm' kolu p ≥ 0,05: "desteklendi; kalıp etkisi ayrılamıyor".
- p ≥ 0,05: "el etiketiyle desteklenmedi" — H-e1'in mekanik sonucu da bu notla birlikte okunur.
- Sonuç ne olursa olsun kayda geçer; ölçüt ve etiketler sonuçtan sonra değiştirilmez.

## 7. Sonuç kaydı (2026-12-04)

Etiketleme: bağımsız ajan, yalnız `etiket_girdi.txt` ve §3 tanımıyla; 342 token — E+ 148, E0 194, '?' 0
(işaretler: İ 85, A 79, Ş 19, G 14). Çıktı `yamalar/esma_dogrulama/ajan_etiket.json`. Test bir kez koşuldu
(`betikler/esma_edim_el_test.py`; çıktı `ciktilar/esma_edim_el_test.json`; ilk koşuda yalnız çıktı dosyasının
yazımı hata verdi, sayılar değişmeden yeniden yazdırıldı).

**Ana test (ayet düzeyi):** E+ 101 ayet, celâl'li 18 (%17,8); E0 119 ayet, celâl'li 30 (%25,2).
T = 18; null beklenen 22,1; tek yönlü **p = 0,121**.
**Karar (§6): el etiketiyle DESTEKLENMEDİ.** H-e1'in mekanik sonucu (p = 0,021) bu notla birlikte okunur.

| Bant | E+ ayet | celâl | E0 ayet | celâl |
|---|---|---|---|---|
| ≤10 | 29 | 11 | 37 | 9 |
| 11-20 | 50 | 6 | 52 | 14 |
| 21-30 | 16 | 0 | 23 | 4 |
| >30 | 6 | 1 | 7 | 3 |

**Duyarlılık kolları:** token düzeyi p = 0,130; ''azîz + hakîm' çiftli ayetler çıkarılmış p = 0,423
('?' etiketi yok; o iki kol ana testle eş).

**Uyum ölçüleri:** ajan ↔ önceki 100 tokenlık el örneklemi: uyum %95, κ = 0,90 (kavramsal tanım iki
etiketleyici arasında tutarlı). Ajan ↔ mekanik sınıf (315 token): uyum %78,7, κ = 0,55.

**Farkın kaynağı (betimsel; sonradan bakıldı, test değil):** el etiketiyle E+ ve celâl'li 18 ayetin 8'i
sûre 26'nın nakaratı ('ve inne rabbeke le-huve'l-'azîzu'r-rahîm': 26:9, 68, 104, 122, 140, 159, 175, 191).
El etiketi bunları 'rabbeke' yüzünden iliştirme (E+) sayıyor; mekanik sınıflayıcı en yakın yöneteni 'huve'
aldığı için E0 saymıştı. ≤10 bandında yön bu yüzden tersine dönüyor (E+ 11 / 29, E0 9 / 37). Yani mekanik
sonucun bir kısmı, bu sekiz eş ayetin hangi sınıfa düştüğüne bağlıydı. Nakarat ayetleri bağımsız gözlem
değildir (proje kaydı: nakaratlar ölçüleri şişirir); nakaratı tek gözlem sayan bir çözümleme ön-kayıtlı
değildi ve burada YAPILMADI.

**Genel durum:** keşif (p = 0,0001; ölçüt orada geliştirildi), mekanik doğrulama (p = 0,021; κ = 0,65 —
ölçüt yetersiz), bağımsız el etiketi (p = 0,121). Yön üçünde de aynı; ancak ölçüm aracından bağımsız
sınamada eşik geçilmedi. Kayıt: **aday — doğrulanmadı.**
