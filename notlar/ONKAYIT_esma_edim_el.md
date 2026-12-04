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
