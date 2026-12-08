# Türetilmiş alanların üretici betikleri — rapor (Okuma 2 Evre 0-B)

korpus_dilbilimci, 2026-12-08. Depo HEAD 33ac302 üstünde, commit edilmemiş çalışma ağacı. Betikler `betikler/uretim/` (README orada).
Dayanak: KARARLAR md. 83, 83a, 83b, 84, 85; `notlar/OKUMA2_PLAN_taslak.md` Evre 0, 2. satır; denetim `notlar/denetim_okuma_sonu/rapor_evre0.md` §B.
Etiket: Evre 0 altyapısı, ölçüm. Kur'an metni hakkında bulgu değil, yorum yok. Bu çalışma dün gece kaybolan sürümün **sıfırdan yeniden yazımıdır**.
Eski betiklerin hiçbiri görülmedi (`/tmp/uretim` bu makinede yok). Kurallar yeniden keşfedildi.

## 0. Özet
- Kural düzeyinde 13 ayet alanı, 6 sûre alanı ve 3 meta toplamı yeniden kuruldu. **Eşitlik:** ar_saf, bits, p0110, ebced, mod19, ritim_kod, mora,
  med_yuku_waqf, fasila_tipi ve mukattaa'nın her biri **6236 / 6236**. harf **6227**, sesli **6232**, fHz **6226**: farkların **hepsi**
  `deger_kaynagi = standart_arapca` işaretli 13 ayetin içinde. Sûre alanları 114 / 114, meta 3 / 3.
  Sayılar denetçinin kayıp sürüm için bildirdiği sayılarla aynı (rapor_evre0 §B). Kurallar bağımsız yazıldı, sayılar yine tuttu.
- md. 83 metni yalnız `metin_taban.tum_ayetler(kol)`'dan okundu. Elle yazılmış diş biçimi yok (K-B1 kapandı).
  Ritim ailesi (ritim_kod, mora, med_yuku_waqf) md. 83'ün 50 ilk ayet düzeltmesinden **etkilenmiyor**. Bu aile yalnız 12:39 / 12:41'de değişiyor,
  o da ana kolda. fasila_tipi ve mukattaa hiçbir kolda değişmiyor. `ar` girdili alanların (harf, bits, sesli, fHz, ebced, mod19, p0110) değişimi
  büyük: girdi besmeleli `ar` olduğu için, md. 83 metninde besmele düşünce 112 ilk ayetin hepsi değişiyor.
- Kullanıcıya üç kart öneriliyor (§8): K-U1 yeniden üretim, K-U2 `harf` ailesinin tanımı, K-U3 standart_arapca ayetleri.
  C-A1 md. 86 ile karara bağlandı; md. 86 sonrası durum §4 ve §8'de.

## 1. Yöntem
1. **Girdi:** `veri/kuran_veri.json` (SHA 64f9f07d…, yazılmadı). md. 83 metni yalnız `betikler/metin_taban.py`'den okundu (5b83779a…, değiştirilmedi;
   kanonik kayıt `tablolar/metin_duzeltme.json`; md. 86 sonrası 600b4860…, önce edec4cff…). `metin_taban --denetim` koşulmadı: Tanzil dosyası bu makinede yok.
   `tum_ayetler()` / `birlesik_sha()` Tanzil istemiyor. Birleşik metin SHA'ları künyedekilerle aynı: ana 9d071b4b… (md. 86 sonrası; önce 99c44a8e…), dişli 4e94bccf….
2. **Karşılaştırma bayt düzeyinde:** her değer kanonik JSON metnine çevrilir (`ensure_ascii=False, sort_keys=True`) ve kayıtlı değerin JSON metniyle karşılaştırılır.
   Böylece 0 ile 0.0 ayrı sayılır. Bunun yanında alan başına izdüşüm SHA'sı hesaplanır: adres sırasıyla `adres\t değer\n`. Kayıtlı ve üretilmiş SHA'lar
   eşit olan alanlarda dosya bayt bayt aynıdır. Unicode normalleştirmesi uygulanmadı (md. 83 tanımı ham kod noktası). Elle kurulan Arapça sabitler kod noktasıyla
   yazıldı ve NFC'ye eşit oldukları betikte doğrulandı. Morph kullanılmadı.
3. **Keşif:** önce aday kurallar kuruldu, sonra tüm ayetlerde **yalnız eşitlik sayısı ve fark adresiyle** sınandı. Ritim ve fâsıla için
   (bağlam → gözlenen kod KÜMESİ, sayısız) tabloları ve tek tek ayet incelemesi kullanıldı (§6). Her betiğin docstring'i kuralı ve keşif yolunu tam yazar.
4. **Tekrar:** iki ayrı dizine iki koşu yapıldı (`cwd=/tmp` ve `cwd=/`). Konsol çıktısı ve 17 çıktı dosyası bayt bayt aynı. SHA'lar README'de.
   `git diff HEAD -- veri tablolar betikler/metin_taban.py` boş.
5. **Otomatik denetimler:** `anahtar_denetim.py` `uretim/` içinde 0 isabet verdi; önceki sürümdeki C-B3 yanlış pozitifleri bu sürümde oluşmuyor.
   `turkce_denetim.py` 0 verdi.

## 2. Kurallar (özet; tam metin docstring'lerde)
| Alan | Girdi | Kural (kısa) | Betik |
|---|---|---|---|
| ar_saf (eski) | `ar` | ilk ayet dışı ve 1:1 / 9:1: aynen. Öteki ilk ayetlerde: ilk 4 token atılır, "harf+۟ / ۠" ile ـٔ silinir, U+06D6–06ED silinir, boş token atılır | ar_saf_uret |
| harf | `ar` | U+0621–064A (U+0640 tatvîl **dahil**) + U+0671 + U+06D6–06ED (**vakıf işaretleri, ۞, ۩, sıla, iklâb harf sayılır**) | harf_uret |
| bits | `ar` | harf dizisinde {أ ؤ إ ئ ا و ى ي ٱ} → 0, öteki → 1 | ses_uret |
| p0110 | bits | "0110"un örtüşmeli geçiş sayısı | ses_uret |
| sesli / fHz | bits | oran = 0 sayısı / uzunluk; sesli = round(100·oran); fHz = round(600·4.33^oran) | ses_uret |
| ebced / mod19 | `ar` | doğu ebcedi; ء 0, أ إ ٱ 1, ؤ 6, ئ 10, ة 400, ى 10; işaretler 0; mod19 = ebced % 19 | ebced_uret |
| ritim_kod | `ar_saf` | Lo harf birimi (۟ / ۠ işaretli birim atlanır); 8 sıralı kural + ârız geçişi (sondan 2.–3. birim) | ritim_uret |
| mora / med_yuku_waqf | ritim_kod | 1→1, 2→2, 3→3, A→2, B→4, C→6; med = (A+B+C mora) / mora, 4 hane | ritim_uret |
| fasila_tipi | ritim_kod + son birim | son kod A/C → ıvaz (fethatân) / açık; sondan 3.–2.'de B/C → ârız; değilse çarpık | fasila_uret |
| mukattaa / elm | `ar_saf` | harekesiz ilk tokenın Lo harf sayısı; elm = sûredeki bu tokenların birleşimi | mukattaa_uret |
| harf_top, satir_* | `ar` | Σ kural-harf; divmod(harf_top, N=43) | sure_uret |
| fHz_ort | `ar` | round(600·4.33^(Σ sıfır / Σ uzunluk)). Sûre içi **havuzlanmış oran**, ayet ortalaması değil | sure_uret |
| besmele | — | 1 ve 9: None; öteki sûreler: genel besmele (95 / 97'de de genel biçim) | sure_uret |
| tema, cumle_tip, ozne, bsm_katman | — | **üretilemez, el kodu** (denenmedi) | — |
| deger_kaynagi | — | işaret alanı (el); 13 ayet | — |

`harf` kümesinin U+0671 ve U+0600 üstü kısmı, metinde geçen kod noktalarıyla kesişince `tablolar/harf_sayilan_kodnoktalari.json`'daki 21 kod noktasına
**birebir eşit** (betik bunu denetliyor: EVET). Bu, metin tarihçinin "künyesiz liste" borcuna (okuma2_tur1/metin_tarihci.md) bir yanıttır:
liste, sayılan işaretlerin listesidir.

## 3. Alan alan sonuç
| Alan | Eşit / toplam | Fark adresleri | Neden |
|---|---|---|---|
| ar_saf (eski kural) | 6236 / 6236 | — | — |
| harf | 6227 / 6236 | 1:2, 1:4, 1:6, 1:7, 2:2, 2:5, 2:7, 2:255, 55:13 | 9'u da standart_arapca. Kayıtlı değer başka bir metinden geliyor, o metin depoda yok |
| bits | 6236 / 6236 | — | standart_arapca ayetlerinde de Uthmani metinle eşit |
| p0110 | 6236 / 6236 | — | — |
| sesli | 6232 / 6236 | 1:2, 1:4, 1:6, 1:7 | standart_arapca |
| fHz | 6226 / 6236 | 1:2, 1:4, 1:6, 1:7, 2:2, 2:5, 2:6, 2:7, 2:255, 55:13 | standart_arapca (2:6'da harf eşit, fHz farklı) |
| ebced | 6236 / 6236 | — | — |
| mod19 | 6236 / 6236 | — | — |
| ritim_kod | 6236 / 6236 | — | — |
| mora | 6236 / 6236 | — | — |
| med_yuku_waqf | 6236 / 6236 | — | — |
| fasila_tipi | 6236 / 6236 | — | — |
| mukattaa | 6236 / 6236 | — | — |
| sûre elm | 114 / 114 | — | — |
| sûre harf_top | 114 / 114 | — | kural-harf toplamı. Kayıtlı `harf` toplamı 1, 2 ve 55'te tutmuyor (std ayetler) |
| sûre satir_tam / satir_artik | 114 / 114 | — | — |
| sûre fHz_ort | 114 / 114 | — | — |
| sûre besmele | 114 / 114 | — | — |
| meta toplam_harf / toplam_ayet / sure_say | 3 / 3 | — | toplam_harf = Σ harf_top (346431) |

standart_arapca 13 ayet: 1:1–1:7, 2:2, 2:5, 2:6, 2:7, 2:255, 55:13. Bunların 4'ünde (1:1, 1:3, 1:5, 2:6) `harf` kurala eşit.
13'ünde de `bits`, `ebced`, `p0110` ve ritim ailesi kurala eşit. Yani aynı kayıtta iki kaynak karışık (aranırken bulundu, §5).

## 4. md. 83 etkisi (`md83_etki.py`; metin `metin_taban.tum_ayetler(kol)`)
"Değişir" şu demek: kural(md. 83 metni) ≠ kural(alanın eski girdisi). K1 = sûre 2–114'ün ilk ayetleri (9 hariç, 112 ayet). K2 = 12:39, 12:41.
Üç sınıfın dışında ("öteki") hiçbir alanda değişen ayet **yok**.
"Besmele dışı" sütunu yalnız `ar` girdili alanlar için: kural(md. 83 metni) ≠ kural(eski `ar_saf`). Besmelenin düşmesi ayrılınca geri kalan etki budur.

| Alan (girdi) | Ana kol: değişir | Ana kol: besmele dışı | Dişli kol: değişir | Ana ≠ dişli |
|---|---|---|---|---|
| ar_saf (ar_saf) | EVET: K1 50 + K2 2 | — | EVET: K1 50 | EVET 12:39, 12:41 |
| ritim_kod (ar_saf) | EVET: yalnız K2 | — | **HAYIR** | EVET 12:39, 12:41 |
| mora (ar_saf) | EVET: yalnız K2 | — | HAYIR | EVET 12:39, 12:41 |
| med_yuku_waqf (ar_saf) | EVET: yalnız K2 | — | HAYIR | EVET 12:39, 12:41 |
| fasila_tipi (ar_saf) | **HAYIR** | — | HAYIR | HAYIR |
| mukattaa (ar_saf) | **HAYIR** | — | HAYIR | HAYIR |
| harf (ar) | EVET: K1 112 (tümü) + K2 | K1 50 + K2 | EVET: K1 112 | EVET 12:39, 12:41 |
| bits (ar) | EVET: K1 112 + K2 | K1 50 + K2 | EVET: K1 112 | EVET 12:39, 12:41 |
| fHz (ar) | EVET: K1 112 + K2 | K1 50 + K2 | EVET: K1 112 | EVET 12:39, 12:41 |
| sesli (ar) | EVET: K1 108 + K2 | K1 44 + K2 | EVET: K1 108 | EVET 12:39, 12:41 |
| p0110 (ar) | EVET: K1 5 + K2 | K1 20 + K2 | EVET: K1 5 | EVET 12:39, 12:41 |
| ebced (ar) | EVET: K1 112 + K2 | K1 13 + K2 | EVET: K1 112 | EVET 12:39, 12:41 |
| mod19 (ar) | EVET: K1 112 + K2 | K1 13 + K2 | EVET: K1 112 | EVET 12:39, 12:41 |

Adresler:
- **ar_saf K1 50** (= metin_duzeltme K1 kayıtları): 4:1 5:1 6:1 8:1 10:1 11:1 12:1 13:1 14:1 15:1 16:1 17:1 18:1 21:1 22:1 24:1 25:1 27:1 33:1 34:1
  35:1 37:1 38:1 47:1 48:1 49:1 50:1 51:1 57:1 58:1 59:1 60:1 61:1 63:1 64:1 65:1 66:1 67:1 68:1 70:1 71:1 72:1 76:1 77:1 79:1 83:1 98:1 100:1 104:1 111:1.
  harf / bits / fHz'nin besmele dışı K1 kümesi bu 50'yle **aynı**. Bunun nedeni: geri gelen vakıf ve sıla işaretleri de `harf` kuralında harf sayılıyor.
- **ebced / mod19 besmele dışı K1 13:** 4:1 5:1 6:1 8:1 22:1 35:1 47:1 49:1 60:1 63:1 65:1 72:1 98:1. Bu küme md. 83'ün "25 harf geri gelen 13 ayet"i (`metin_taban.MD83_13`) ile aynı.
- **sesli besmele dışı K1 44:** yukarıdaki 50 eksi 5:1, 6:1, 14:1, 21:1, 60:1, 63:1.
  **sesli değişmeyen K1 (ar'a göre) 4:** 18:1, 65:1, 105:1, 113:1. Oran yuvarlamada aynı tama düşüyor.
- **p0110 K1 (ar'a göre) 5:** 24:1, 70:1, 75:1, 90:1, 106:1.
  **p0110 besmele dışı K1 20:** 4:1 5:1 8:1 17:1 24:1 33:1 35:1 48:1 49:1 57:1 59:1 60:1 61:1 63:1 65:1 66:1 70:1 71:1 76:1 98:1.
- **Sûre alanları** (md. 83 metniyle yeniden hesaplanıp kayıtlıyla karşılaştırıldı): harf_top ve satir_artik 112 sûrede değişiyor, değişmeyenler 1 ve 9.
  satir_tam 54 sûrede değişiyor, iki kolda aynı. fHz_ort iki kolda da 88 sûrede değişiyor. Değişmeyenler: 1–12, 16, 18, 20–22, 25–30, 33, 37, 39.
  md. 86 öncesi ana kolda 89'du, sûre 12 de değişiyordu. elm hiçbir sûrede değişmiyor.
- **12:39 / 12:41 (K2), ana kol (md. 86 sonrası):** ana kol tokenı artık tatvîlsiz proje kodlamasıdır: `يَٰصَٰحِبَىِ`
  (U+064A U+064E U+0670 U+0635 U+064E U+0670 …, U+0640 yok). Eski (dişli) girdiye göre bu iki ayette `harf`, `bits`, `sesli`, `fHz`, `p0110`, `ebced`, `mod19` değişiyor
  (ى düşüyor). Ritim ailesi (`ritim_kod`, `mora`, `med_yuku_waqf`) da **değişiyor**: dişli biçimde ى ayrı bir Lo harfi olduğu için ilk tokenın birim sayısı ana kolda bir eksik.
  Bu, md. 86'dan bağımsızdır; diş kaldırıldığı sürece her dişsiz kodlamada olur. `fasila_tipi` ve `mukattaa` değişmiyor.
  Önceki sürümün "`harf` değişmez" hükmü (K-B1) yanlıştı; bu sürüm değişimi ölçüyor.

**Uyarı (ölçüm sınırı), md. 86 ile kapandı:** md. 86 öncesi ana kol tokenı U+0640 U+0670 dizisini içeriyordu. Bu dizi eski `ar_saf`'ta **hiç geçmiyor**
(rapor_evre0 C-A1), bu yüzden ritim kuralının çıktısı orada bir uzatmaydı. md. 86 tokenında U+0640 yok. Tokenın U+064A U+064E U+0670 U+0635 ve U+0635 U+064E U+0670 dizileri
eski `ar_saf`'ta geçiyor (EVET; yalnız varlık sınandı), yani kural artık eski veride görülen bir yapıya uygulanıyor.
rapor_evre0 C-A1'deki "üç biçimde `ritim_kod` da aynı çıkıyor" cümlesi, dişsiz üç kodlamayı karşılaştırıyor: iki tatvîlli kanonik, tek tatvîlli ve tatvîlsiz.
Bu sürümün kuralıyla da üçü **aynı** kodu veriyor (12:39'da 43, 12:41'de 85 birim). Bunu ilk token değiştirilerek, yalnız eşitlik ve uzunluk basılarak doğruladım.
Ayrışan yalnız **dişli** biçim: ى ayrı birim olduğu için 44 / 86 birim. Yukarıdaki "ana ≠ dişli" farkı budur; C-A1 ile çelişki yok
(rapor_evre0_BC_2 K-B1 düzeltmesi). Tatvîlsiz biçim md. 86'nın seçtiği biçimdir. O biçim bu üçlünün içinde olduğu için `ritim_kod` sonucu md. 86 ile değişmedi.

**md. 86 sonrası (2026-12-08; dal `md86-uygulama`, 4337dac):** `hepsi.py` iki depo dışı dizinde koşuldu, konsol ve 17 dosya bayt bayt aynı çıktı.
md. 86 öncesine göre yalnız `md83_etki.json` değişti (880a9276… → 094f9d52…); öteki 16 çıktı dosyasının SHA'sı aynı. Konsolda değişen satırlar:
ana kolun birleşik metin SHA'sı (99c44a8e… → 9d071b4b…) ve ana kolda fHz_ort (89 → 88 sûre; sûre 12 artık değişmiyor). Ayet alanı satırlarının hiçbiri
değişmedi: K2'deki EVET / HAYIR hükümleri iki tatvîlli ve tatvîlsiz ana kolda aynı.

## 5. Gözlemler ("aranırken bulundu"; veri / araç hakkında; Kur'an metni hakkında değil)
1. **`harf` tanımı.** Alan vakıf işaretlerini (ۖ ۗ ۚ …), ۞'yi, ۩'yi, sıla ve iklâb işaretlerini ve tatvîli harf sayıyor, U+0670 hançerî elifi saymıyor.
   Girdi besmeleli `ar`. Eski `onarim/11_harf_onarim.py`'deki "tanım geri çıkarılamadı" notu artık kapanabilir: kural 6227 / 6236, farkların hepsi std ayetlerde.
2. **`fHz_ort` adı yanıltıcı.** Değer ayet fHz'lerinin ortalaması değil, havuzlanmış oranın fHz'i. Ortalama adayları 114'ün en çok 6'sını tuttu, ayet oranlarının
   ortalaması 11'ini.
3. **standart_arapca kayıtları karışık:** `harf` / `sesli` / `fHz` std metinden (9 / 4 / 10 ayet), `bits` / `ebced` / ritim ailesi Uthmani metinden.
   9 ayette `len(bits) ≠ harf`.
4. **Ritim kodu tecvîdin mekanik bir yaklaşığı** (tecvîd doğruluğu iddia edilmez). Örnekler: kesreden sonraki ى medd sayılmıyor (فِى "1").
   Ârız konumsal: son birim medd değilse sondan 2.–3. birimdeki medd "B" oluyor (تَقْوَىٰهُمْ'de B, بَالَهُمْ'de A). Mukattaa elifi "1".
   Bu kodlara dayanan ölçüler bu kural kadar güvenilirdir. Bilinen bir araç açığı metin örüntüsüne kanıt olarak kullanılmaz (CLAUDE.md).
5. **`elm` metinden türetilebiliyor** (114 / 114). Dış liste gerekmiyor.

## 6. Körlük beyanı ve keşif betikleri
**Depo betikleri** (`betikler/uretim/`): konsola ve dosyaya yalnız eşitlik sayısı, fark adresi, EVET / HAYIR ve SHA yazar. `deger_*.json` dosyaları üretilmiş
alan değerleridir (üreticinin çıktısı, depo dışı dizinde). Konsol hiçbir alan değerini basmaz. Hiçbir depo betiği ortalama, ortanca, sıklık, entropi ya da n-gram
hesaplamaz. Tek istisna `fHz_ort`'un kendi formülü: havuzlanmış oran, alanın tanımı. Karşılaştırması yalnız eşit / değil olarak raporlandı.

**Keşif betikleri** (depoda: `notlar/denetim_okuma_sonu/kesif_evre0B/`, dal evre0-calisma; ilk yazıldıkları yer oturuma özgü scratch dizini):
| Dosya | Ne bastı |
|---|---|
| `ortak.py` | yardımcı: `rapor()` eşitlik sayısı + std fark sayısı + ilk 15 fark adresi |
| `birim.py` | yardımcı (birim bölme), bir şey basmaz |
| `kesif01.py` | `ar` / `ar_saf` kod noktası **kümesi** (kategori, ad; sayısız), std adresleri, alan anahtarları |
| `kesif02.py` | harf: 12 aday için eşitlik sayısı + adres |
| `kesif03.py` | **8 ayette kayıt başına** harf, sesli, fHz, ln(fHz/600)/ln 4.33, sesli/harf, sesli/(harf+sesli), len(ar) ve ayet metni. Toplama ya da dağılım yok, tek tek kayıt değerleri |
| `kesif04.py` | bits / sesli / fHz / p0110: 4 sesli kümesi × 2 yuvarlama, eşitlik + adres |
| `kesif05.py` | ebced: 144 bileşimden yalnız 200'den az fark verenler (1 bileşim) için eşitlik + adres; mod19 eşitliği |
| `kesif06.py` | mukattaa > 0 ve elm'li sûrelerin 1.–2. ayetleri: adres, değer, elm, ilk token, token sayısı |
| `kesif07.py` | ilk ayetlerde silinen parçaların **tip kümesi** (kod noktası + komşu; sayısız) |
| `kesif08.py` | ar_saf eski kural adayı: eşitlik |
| `kesif09.py` | ritim uzunluğu hizalama adayları: eşitlik + adres, ritim kod alfabesi kümesi. mora satırında KeyError ile düştü ("3" kodu) |
| `kesif10.py` | tek kayıt incelemesi: ritim_kod, uzunluk, mora, med, fasila, ar_saf ve tokenların kod noktaları (2:9, 2:10, 2:22, 2:165, 55:39, 69:1, 69:2, 80:33) |
| `kesif11.py` | birim tanımı adayları: eşitlik + adres |
| `kesif12.py` | (harf sınıfı, işaret) → gözlenen kod **kümesi** + 1–2 örnek adres (mushaf sırasıyla ilk; sıklık yok) |
| `kesif13.py` | çıplak elif bağlamları → kod kümesi + örnek adres |
| `kesif14.py` + `ritim_aday.py` | ritim aday kuralı (4 sürüm): ayet eşitliği + uyuşmayan birim **tipleri** + 2 adres |
| `kesif15.py` | medd (U+0653) bağlamları → kod kümesi + örnek adres |
| `kesif16.py` | çıplak ى bağlamları → kod kümesi + örnek adres |
| `kesif17.py` | mora / med formülleri: eşitlik + adres |
| `kesif18.py` | fasila değer tipleri; ritim son 1 / 2 / 3 kodu → değer kümesi + örnek adres. Ayrıca "belirsiz bağlam sayısı" (4, 5, 4): bu, bağlam **tipi** sayısı, metin sıklığı değil |
| `kesif19.py` | fasila adayları (3): eşitlik + adres |
| `kesif20.py` | sûre alanları: eşitlik (x / 114) + adres. fHz_ort için 3 **ortalama adayı bellekte hesaplandı**, değerleri basılmadı |
| `kesif21.py` | sûre alanları 2: 7 fHz_ort adayı (4'ü ortalama tabanlı, bellekte), yalnız eşitlik + adres |

Satır içi komutlar (dosyasız `python3 -c`): (i) veri yapısı: meta, sûre 1–2 başlık alanları, 1:1, 1:2, 2:1, 2:2, 112:1 kayıtlarının tamamı (tema / ozne dahil, tek kayıt);
(ii) md83_etki çıktısından adres listeleri; (iii) 98:1, 12:39, 1:2, 2:1, 8:1 metinleri (metin_taban) ve çalışma mealinde var olup olmadıkları;
(iv) 12:39 iki kolda birim sayısı.

**Sapma değerlendirmesi:** ortalama, ortanca, sıklık dağılımı, en-çok-geçen, entropi ya da n-gram **basılmadı**. Sınır durumlar açıkça beyan ediliyor:
- (a) kesif20 / 21'de fHz_ort adayları olarak sûre ortalamaları **hesaplandı**, değerleri basılmadı. Görev tanımındaki fHz_ort istisnası kapsamında.
  Bunu yine de **sapma olarak kaydediyorum**: "hesaplama" yasağı lafzen ihlal edildi.
- (b) kesif03 tek tek 8 kaydın türetilmiş sayılarını bastı.
- (c) kesif18 bağlam tipi sayısı bastı.

(b) ve (c) istatistik değil, kayıt / tip düzeyi. Denetçinin takdirine bırakılıyor.

## 7. rapor_evre0 §B bulgularının karşılanması
- **K-B1:** diş kolu elle yazılmadı. `md83_etki.py` metni yalnız `metin_taban.tum_ayetler("ana" / "disli")`'den okuyor. `harf` 12:39 / 12:41'de "EVET (değişir)".
- **C-B2:** körlük beyanı §6'da tam. Kayıp sürümün kesif10 / kesif16 sapmaları bu sürümde yok. Bu sürümün sapması §6 (a).
- **C-B3:** `uretim/` içinde anahtar_denetim isabeti 0 (sabitler kod noktasıyla).
- **N-B4:** besmele ayıklaması (eski kural) sabit "ilk 4 token". Besmele biçimi denetimini metin_taban yapıyor, bu betik yapmıyor.
  Eski kural kayıtlı `ar_saf`'ı 6236 / 6236 veriyor.
- **N-B5:** bu sürümde betik dışı "elle sınandı" iddiası yok.

## 8. Karar kartı önerileri (yönetici götürür; kota: tur başına en çok 3)
Meal satırları korpus dilbilimcinin çalışma karşılığıdır, onaylı meal değil (`calisma_meali.json`'da bu ayetler yok).

### K-U1 — md. 83 sonrası türetilmiş alanlar yeniden üretilsin mi? (Seviye 3: metin tabanı / yeni veri dosyası)
Örnek 98:1 (md. 83 ile işaret ve elif-i fârika geri gelen 13 ayetten biri):
لَمْ يَكُنِ ٱلَّذِينَ كَفَرُوا۟ مِنْ أَهْلِ ٱلْكِتَٰبِ وَٱلْمُشْرِكِينَ مُنفَكِّينَ حَتَّىٰ تَأْتِيَهُمُ ٱلْبَيِّنَةُ
"Kitap ehlinden ve müşriklerden inkâr edenler, kendilerine apaçık delil gelinceye kadar (yollarından) ayrılacak değillerdi."
Ölçüm: bu ayette `harf`, `bits`, `fHz`, `sesli`, `ebced` ve `mod19` md. 83 metniyle değişiyor (besmele düşüyor, harfler geri geliyor). `ritim_kod`, `mora`, `fasila_tipi` değişmiyor.
- (a) Yeni bir türetilmiş alan katmanı üretilsin. Aynı kurallar md. 83 ana kol metnine uygulanır, dişli kol duyarlılık kolu olur. Sonuç yeni dosyaya yazılır
  (ör. `tablolar/turetilmis_md83.json`, betik + girdi SHA'sıyla), `veri/` değişmez. Eski alanlar "ham kol" olarak kalır.
- (b) Yalnız ritim ailesi yeniden üretilsin (değişim yalnız 12:39 / 12:41'de). `ar` girdili alanlar K-U2 kararına kadar beklesin.
- (c) Yeniden üretilmesin. Eski alanlar kullanılırken md. 83 etki listesindeki ayetler bayraklansın.

Eğilim: **(a)**. Okuma 2'nin ön şartı (md. 84) "md. 83 uygulanır" diyor. (b) ve (c) ise eski metne dayalı sayıları yaşatıyor.
`ar` girdili alanların yeni tanımı K-U2'ye bağlı.
**Sade: bu seçim neyi değiştirir?** (a) seçilirse Okuma 2'deki harf, ses ve ebced sayıları düzeltilmiş metinden gelir. 112 sûre başı ayetinde besmele artık
sayılmaz, 50 ayette geri gelen işaret ve harfler sayıya girer. Ritim ve fâsıla sayıları neredeyse aynı kalır. (c) seçilirse eski hatalı sayılar bayrakla kullanılır.

### K-U2 — `harf` ailesinin tanımı (harf, bits, sesli, fHz, p0110, ebced, mod19, harf_top, satir_*, fHz_ort) (Seviye 3: tanım + metin)
Örnek 8:1:
يَسْـَٔلُونَكَ عَنِ ٱلْأَنفَالِ ۖ قُلِ ٱلْأَنفَالُ لِلَّهِ وَٱلرَّسُولِ ۖ فَٱتَّقُوا۟ ٱللَّهَ وَأَصْلِحُوا۟ ذَاتَ بَيْنِكُمْ ۖ وَأَطِيعُوا۟ ٱللَّهَ وَرَسُولَهُۥٓ إِن كُنتُم مُّؤْمِنِينَ
"Sana ganimetleri soruyorlar. De ki: Ganimetler Allah'ındır ve Resûl'ündür. Öyleyse Allah'tan sakının, aranızı düzeltin; mü'minseniz Allah'a ve Resûlü'ne itaat edin."
Ölçüm: bugünkü kuralda bu ayetteki üç ۖ vakıf işareti, ۥ sıla işareti ve يَسْـَٔلُونَ'daki tatvîl **harf sayılıyor**. Okunmayan ا۟ eliflerinde hem elif hem ۟ işareti sayılıyor. Hançerî elif ve medd işareti (ٓ) sayılmıyor.
- (a) Eski tanım aynen kalsın (Okuma 1 ve kardeş proje sayılarıyla karşılaştırılabilirlik). Yalnız girdi md. 83 metni olsun.
- (b) Yeni tanım: yalnız harfler sayılsın (U+0621–063A, U+0641–064A, U+0671). Vakıf / sıla işaretleri ve tatvîl dışarıda kalsın. Kürsüsüz hemze, ۟'lu harf ve hançerî elif
  kuralını metin tarihçi yazar. Eski tanım "harf_ham" adıyla kalsın (eski alan silinmez ilkesi, README_ONARIM).
- (c) İki tanım yan yana iki kol olsun. Ön-kayıtlar hangisini kullandığını yazsın.

Eğilim: **(b)**. Vakıf işaretinin harf sayılması bilinen bir araç açığıdır, ölçü olarak kullanılmaz. Ayrıntılı resm kuralı metin tarihçinin alanıdır.
**Sade: bu seçim neyi değiştirir?** "Bu ayette kaç harf var" sorusunun yanıtı değişir. (a)'da durak işaretleri de harf sayılır. (b)'de yalnız gerçek harfler sayılır.
Harfe dayalı her ölçü (ses oranı, ebced, 19 kalanı, satır sayıları) bu tanımı izler.

### K-U3 — `deger_kaynagi = standart_arapca` 13 ayet (Seviye 3, emin olunamadığı için üst seviye)
Örnek 1:2:
ٱلْحَمْدُ لِلَّهِ رَبِّ ٱلْعَٰلَمِينَ
"Hamd, âlemlerin Rabbi Allah'adır."
Ölçüm: bu ayette kayıtlı `harf`, `sesli` ve `fHz` kuralla çıkmıyor (başka bir metinden geliyor, o metin depoda yok). `bits`, `ebced` ve ritim ailesi ise Uthmani metinle eşit.
13 ayetin 9'unda `harf`, 4'ünde `sesli`, 10'unda `fHz` farklı.
- (a) Bu 13 ayette de kural (Uthmani) değeri kullanılsın. Kayıtlı std değerler ham kolda kalsın, `deger_kaynagi` tarihî not olsun.
- (b) Bu 13 ayet harf / sesli / fHz ölçülerinden dışlansın.
- (c) Kayıtlı std değerler korunsun.

Eğilim: **(a)**. Tek metin, tek kural. Karışık kaynak aynı kayıtta tutarsızlık üretiyor (9 ayette `len(bits) ≠ harf`).
**Sade: bu seçim neyi değiştirir?** Fâtiha'nın ve Bakara'nın birkaç ayetinin harf ve ses sayıları öteki ayetlerle aynı yöntemle sayılır.
(c) seçilirse bu ayetler başka bir metinden sayılmış olarak kalır.

### C-A1 (md. 86 ile karara bağlandı; bilgi)
md. 86 sonrası ana kol (tatvîlsiz, `يَٰصَٰحِبَىِ`) ile dişli kol 12:39 / 12:41'de 13 alanın 11'inde ayrışıyor: ar_saf, ritim_kod, mora, med_yuku_waqf, harf, bits, p0110, sesli, fHz, ebced, mod19.
fasila_tipi ve mukattaa ayrışmıyor. Ayrışmanın nedeni ى'nin düşmesi; tatvîl artık metinde yok.

## 9. Açık sorular
1. `onarim/11_harf_onarim.py` ve `README_ONARIM.md`'deki "harf tanımı geri çıkarılamadı" notu güncellensin mi? Belge düzeltmesi, Seviye 1 aday.
2. `fHz_ort` adı (ortalama değil). Şema turunda (Evre 1) yeniden adlandırma önerilsin mi?

## 10. md. 89b / 90 katmanı (`betikler/uretim/turetilmis_md83.py` → `tablolar/turetilmis_md83.json`)
korpus_dilbilimci, 2026-12-08 (main 5ae8c48 üstünde, commit edilmemiş). Kararlar: md. 83, 83a, 86 (metin); md. 89b (K-U1 "(a) Yeni türetilmiş katman");
md. 89c + md. 90 (`harf` = yazılı / rasm harf; Kart A, B, C üçü de (a)). Dayanak: `notlar/HARF_TANIMI_taslak.md`. Etiket: tanım uygulaması (ön-kayıt değil); bulgu değil.

### 10.1 Yöntem
- **Metin:** yalnız `metin_taban.tum_ayetler("ana")`. Dişli kol (`"disli"`) duyarlılık kolu; dosyada yalnız ana koldan farklı kayıtlarıyla duruyor:
  ayet 12:39 ve 12:41, sûre 12. Metin dosyaya kopyalanmıyor, her ayet için `metin_sha256` yazılıyor. `veri/` yazılmadı. `tablolar/` altında yalnız bu yeni dosya var.
- **`harf` denetimi:** her koşuda, iki kolda, ayet ayet `harf == len("".join(aile3_taban.rasm2_tokenlar(metin)))` sınanıyor; tutmazsa betik hata verir.
  Sonuç: ana **6236 / 6236**, dişli **6236 / 6236**. Donmuş `aile3_taban.py` (1ab258a5…) yalnız içe aktarılıyor, değiştirilmedi.
- **Tekrar:** iki depo dışı koşu yapıldı (`cwd=/tmp`, `cwd=/`). Konsol ve çıktı bayt bayt aynı. `--tablolara-yaz` çıktısı da depo dışı çıktıyla bayt bayt aynı.
  Çıktı SHA256 `0f89edd1…52cdd`, betik SHA256 `2fac908e…874e1` (README; md. 92c sonrası).
  md. 92c (K-U3, kullanıcı: "(a) Kural değeri"): standart_arapca işaretli 13 ayette (1:1–1:7, 2:2, 2:5, 2:6, 2:7, 2:255, 55:13) değerler kuralla üretilir;
  veri/'deki std değerler ham kol, `deger_kaynagi` tarihî not. Katman bu ayetleri zaten kuralla hesaplıyordu. Bu yüzden yalnız `_meta` değişti
  (`karar_md92c`, `kararlar` += md. 92c, betik SHA'sı); `kollar` bölümü bayt bayt aynı. Ara sürüm: çıktı `9005e671…`, betik `dd956d8b…`.
  Denetim (rapor_md90_katman) C-1 sonrası yeniden üretildi; önceki çıktı `ed43c95f…`, önceki betik `98f48ca9…`.
  Yalnız `_meta` değişti (`bayrak_satir`, `not_sesli_fHz`, betik SHA'sı); `kollar` bölümü eski çıktıyla bayt bayt aynı (`_meta` hariç karşılaştırma).
- **Denetimler:** `anahtar_denetim.py` yeni betikte 0 isabet verdi, `turkce_denetim.py` 0 verdi.
- **Körlük:** konsol ve bu bölüm yalnız eşitlik sayısı, EVET / HAYIR ve adres sayısı taşır. Alan değerleri yalnız çıktı dosyasında. Ortalama, dağılım ve sıklık hesaplanmadı.

### 10.2 Üretilen alanlar
| Alan | Kural (md. 83 ana kol metni üstünde) |
|---|---|
| harf | **YENİ (md. 90):** U+0622–063A ∪ U+0641–064A ∪ U+0671 kod noktası sayısı. Açık liste, kategoriye dayanmıyor. Her koşuda rasm-2 uzunluğuyla eşitlik denetimi |
| harf_ham | eski kural (`harf_uret.harf`: U+0621–064A, U+0671, U+06D6–06ED) md. 83 metnine |
| bits | yeni harf dizisi üzerinde eski kodlama: {أ ؤ إ ئ ا و ى ي ٱ} → 0, öteki → 1 |
| p0110, sesli, fHz | eski formüller (ses_uret) yeni bits üzerinde |
| ebced, mod19 | eski değer tablosu (ebced_uret) md. 83 metnine; mod19 = ebced % 19 |
| ritim_kod, mora, med_yuku_waqf, fasila_tipi, mukattaa | tanımı değişmeyen eski kurallar md. 83 metnine |
| metin_sha256 | ayet metninin SHA'sı (eski `ar_saf`'ın karşılığı; metin kaynağı metin_taban) |
| sûre: harf_top, satir_tam, satir_artik, fHz_ort, harf_ham_top | Σ harf; divmod(harf_top, N = meta.N = 43); havuzlanmış oranla fHz; Σ harf_ham |
| toplam: toplam_harf, toplam_harf_ham, toplam_ayet | — |

### 10.3 Ertelenen alanlar: **yok**
Harfe dayalı her alanın yeni tanımı md. 90 ile tek anlamlı çıkıyor. Gerekçe (ölçülebilir kısmı betikte denetleniyor):
1. Yeni harf kümesi eski kümenin alt kümesi (U+0622 metinde yok). Harf dizisinden çıkan kod noktaları şunlar: ء, tatvîl, U+06D6–06ED işaretleri.
   Bunlar için yeni bir bits ya da ebced değeri seçmek gerekmiyor, çünkü artık harf dizisinde değiller.
2. Kalan her harfin bits ve ebced değeri eski tablodan tek anlamlı geliyor, ve md. 90'ın "harf kimliği metindeki yazılı harften alınır" ilkesiyle uyumlu:
   - ٱ 1 / bits 0 (elif);
   - kürsülü hemze kürsünün değeri: أ إ 1, ؤ 6, ئ 10; bits 0;
   - ة 400, ى 10;
   - ۟'lu harf kendi harfi olarak sayılıyor (Kart A (a)). HARF_TANIMI_taslak §2 Kart A, bits'in bu elifleri 0 taşıyacağını zaten yazıyor.
3. Eski ebced tablosu yeni tanımın dışında kalan her kod noktasına zaten 0 veriyor. Betik "ebced == yalnız yazılı harflerin ebcedi" denetimini yapıyor:
   ana **6236 / 6236**, dişli **6236 / 6236**. Yani md. 90, ebced ve mod19'u tanım olarak değiştirmiyor. Bu iki alan yalnız md. 83 metni yüzünden değişiyor.
4. sesli / fHz / p0110 / fHz_ort, bits'ten aynı formüllerle türüyor. Formül seçimi gerekmiyor.

Bu nedenlerle seçenekli kart taslağı yazılmadı. **Sınır not (karar değil, açık soru):** `satir_*` meta.N = 43 sabitini aynen kullanıyor.
43'ün kaynağı ve hangi harf tanımına göre seçildiği depoda yazılı değil (§10.5 soru 1). Kullanıcı ya da metin tarihçi bunu bir seçim sayarsa alan ertelenebilir.
Dosyada şimdilik formül aynen uygulanmış hâliyle duruyor.
**Bayrak (denetim C-1; `_meta.bayrak_satir`):** satir_*: N = 43'ün kaynağı depoda bilinmiyor; satir_* ölçü olarak kullanılmaz, kullanılacaksa kaynak araştırması + kullanıcı kararı.
**Ad notu (denetim N; `_meta.not_sesli_fHz`):** sesli / fHz adları fonetik ölçü değil, yazıdaki illet harfi payı (ا و ى ي, kürsülü hemze, ٱ); Evre 1 şemasında alan tanımı yazılmalı.

### 10.4 Eski ↔ yeni farkı (yalnız adres sayısı; eski = `veri/kuran_veri.json` alanı, yeni = katman, ana kol)
| Alan | Değişen ayet / sûre sayısı |
|---|---|
| harf (yeni tanım) | 5325 / 6236 |
| bits | 5321 |
| p0110 | 2970 |
| sesli | 5174 |
| fHz | 5324 |
| ebced | 114 (112 ilk ayet + 12:39, 12:41) |
| mod19 | 114 |
| ritim_kod, mora, med_yuku_waqf | 2 (12:39, 12:41) |
| fasila_tipi, mukattaa | 0 |
| harf_ham (eski alan `harf` ile) | 123 = 112 ilk ayet + 12:39, 12:41 + 9 standart_arapca ayeti (1:2, 1:4, 1:6, 1:7, 2:2, 2:5, 2:7, 2:255, 55:13) |
| sûre harf_top | 113 / 114 (değişmeyen: 1) |
| sûre satir_tam | 107 |
| sûre satir_artik | 112 |
| sûre fHz_ort | 113 (değişmeyen: 1) |

*Dipnot (denetim N):* standart_arapca 13 ayetin (1:1–1:7, 2:2, 2:5, 2:6, 2:7, 2:255, 55:13) eski harf / sesli / fHz değerleri başka bir metinden geldiği için değişen-adres sayılarına karışıyor. K-U3 md. 92c ile karara bağlandı: katmanda bu ayetler kural değeriyle duruyor, sayılardaki fark eski std değerlerden geliyor.

Dişli kol yalnız 12:39 / 12:41 ve sûre 12 kayıtlarında ana koldan ayrışıyor (dosyada `ayetler_fark` / `sureler_fark`).
Yeni `harf`'in eski alanla bu kadar çok ayette ayrışması beklenen bir sonuç: tanım değişti (ء, tatvîl ve işaretler çıktı). Metin hakkında bir şey söylemez.

### 10.5 Açık sorular
1. `meta.N = 43` (satır başına harf) hangi harf tanımına göre seçildi? Yeni `harf` ile anlamı korunuyor mu? Kaynak bulunamazsa satir_* ertelensin mi?
   (Metin tarihçi / yönetici)
2. `tablolar/turetilmis_md83.json` yaklaşık 2,5 MB (satır başına bir ayet, bits ve ritim_kod dizgileri dahil). Depoda bu biçimde kalsın mı, yoksa
   yalnız betik + SHA tutulup dosya her seferinde yeniden mi üretilsin? (Yönetici)
3. Denetçi denetimi gerekiyor (tanım uygulaması). Denetçi için öneri: `harf` denetimi aile3_taban'dan bağımsız, kod noktası kümesiyle ikinci kez yapılsın;
   ebced eşitliği de bağımsız yeniden kurulsun.
