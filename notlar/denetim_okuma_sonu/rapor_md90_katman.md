# Denetim raporu — md. 89b / md. 90 türetilmiş katman (`turetilmis_md83.py` → `tablolar/turetilmis_md83.json`)

Denetçi, 2026-12-08. Dal `md90-katman` (bc99cba), taban `main` 5ae8c48. Düzeltme ve commit yapılmadı.
Kararlar: KARARLAR md. 89 (b) "(a) Yeni türetilmiş katman", md. 89 (c), md. 90 (Kart A, B ve C, üçü de "(a) Yazı (rasm)").
Bağımsız betik: `/tmp/claude-0/-home-claude-claude-kuran-okuma/f5b7e83c-1418-591d-bc93-87350bc863f4/scratchpad/denetim/md90/c90.py`.
Bu betik `turetilmis_md83.py`'yi ve `*_uret` modüllerini kullanmıyor; kural kodu benim. Metin `metin_taban.tum_ayetler`'den okundu.

**Hüküm: GEÇER.** K bulgusu yok.
**Kart:** (3) için kullanıcı kartı **gerekmez**. (4) için kart **şimdilik gerekmez**; aşağıdaki şartla.

## Doğrulananlar (ölçüm)
1. **`harf`.** Kendi kurduğum küme U+0622–063A ∪ U+0641–064A ∪ U+0671, md. 90 metnindeki açık liste.
   - Tablodaki değerle **6236 / 6236** eşit, ana kolda da dişli kolda da (dişli = ana + `ayetler_fark`).
   - Donmuş `aile3_taban.rasm2_tokenlar` uzunluğuyla da iki kolda **6236 / 6236** eşit.
   - `metin_sha256` 6236 ayetin hepsinde metinle tutuyor.
2. **`ebced` / `mod19`.** Bağımsız hesapta yalnız yazılı harflerin ebcedi, eski "bütün kod noktaları" kuralıyla iki kolda 6236 / 6236 aynı; tablo değeriyle de eşit.
   md. 90 ilkesiyle uyumu ("harf kimliği yazılı harften"):
   - ٱ 1 (elif); kürsülü hemze kürsünün değerini alıyor (أ إ 1, ؤ 6, ئ 10).
   - ۟ / ۠ işaretli harf kendi değerini alıyor (Kart A (a): harf sayılır).
   - ء, ـٔ, hançerî elif, ۥ ۦ ۨ, tenvin ve işaretler 0 (Kart B (a), Kart C (a)).
   - ة 400, ى 10.

   Yani md. 90 ebced'i tanım olarak değiştirmiyor; değişim (114 ayet) yalnız md. 83 metninden geliyor. Uzmanın iddiası doğru.
3. **bits / p0110 / sesli / fHz** (ayrıntı aşağıda §3): kendi kodumla tablo değerlerine iki kolda 6236 / 6236 eşit.
5. **Tekrar ve girdiler.**
   - `git archive` kopyasında `cwd=/tmp` ve `cwd=/` ile iki koşu yaptım. Konsol ve çıktı `cmp` ile aynı; çıktı commit'teki `tablolar/turetilmis_md83.json` ile de bayt bayt aynı.
   - SHA'lar: çıktı **ed43c95f…**, betik **98f48ca9…**.
   - `_meta`'daki 4 girdi, 7 modül ve betik SHA'sının hepsi gerçek dosyalarla eşit.
   - `git diff 5ae8c48..md90-katman -- veri/` boş. `tablolar/` altında yalnız yeni dosya var (`A tablolar/turetilmis_md83.json`).
6. **Eski ↔ yeni değişen adres sayıları** (bağımsız sayım, rapor §10.4 ile birebir):
   - Ayet alanları: harf 5325, bits 5321, p0110 2970, sesli 5174, fHz 5324, ebced 114, mod19 114.
   - Ritim ailesi: ritim_kod / mora / med_yuku_waqf 2; fasila_tipi ve mukattaa 0; harf_ham 123.
   - Sûre alanları: harf_top 113, satir_tam 107, satir_artik 112, fHz_ort 113.
   - Dişli kolun ayrıştığı yerler yalnız 12:39 ve 12:41 ayetleri ile sûre 12.
7. `cd tablolar && python ../betikler/turkce_denetim.py` → **0**.

## §3. bits / sesli / fHz / p0110: "tek anlamlı, seçim gerekmiyor" iddiasının sorgusu
**Eski `sesli` neyi sayıyordu?** Kural yeniden kurulduğunda (rapor_evre0_BC_2 §B, 6236 / 6236) şu çıkıyor:
- `oran` = harf dizisindeki {ا و ى ي ٱ أ إ ؤ ئ} kod noktalarının sayısı / harf dizisinin uzunluğu.
- Harekeler (َ ِ ُ, tenvin) **hiç sayılmıyordu**. Meta'daki "U+0670 hareke olarak işlendi" de bunu söylüyor: hançerî elif ünlü harf değil, işaret sayılmış.

Demek ki eski ölçü **fonetik bir ünlü oranı değildi**. Ölçülen şey yazıdaki illet harflerinin (elif, vâv, yâ; hemze kürsüleri; vasl elifi) payıydı.
Eski ölçünün bozuk yanı **paydasıydı**: harf dizisi vakıf işaretlerini, ۞ ۩'yı, tatvîli, satır üstü ء'yı ve ۥ ۦ'yı da içeriyordu ve bunların hepsi "1" (ünsüz) sayılıyordu.

Somut örnekler (ana kol; eski = `veri` alanı, besmeleli `ar` girdisi):

| ayet | eski (harf / sesli / fHz) | yeni (harf / sesli / fHz) | eski dizide olup yenide olmayanlar (eski bitleri) | iki tanımda da sayılmayan okunuşlar |
|---|---|---|---|---|
| 106:2 إِۦلَٰفِهِمْ رِحْلَةَ ٱلشِّتَآءِ وَٱلصَّيْفِ | 22 / 27 / 895 | 20 / 30 / 931 | ۦ (U+06E6) → 1; ٱلشِّتَآءِ'deki ء → 1 | ٰ ×1, ۦ ×1 |
| 2:31 وَعَلَّمَ ءَادَمَ ٱلْأَسْمَآءَ … | 70 / 27 / 893 | 64 / 30 / 927 | ء ×4 → 1; ۢ → 1; ـ (ـٔ taşıyıcısı) → 1 | ٰ ×3 |
| 1:2 ٱلْحَمْدُ لِلَّهِ رَبِّ ٱلْعَٰلَمِينَ | 18 / 22 / 831 | 17 / 18 / 777 | — | ٰ ×1 |
| 2:5 أُو۟لَٰٓئِكَ عَلَىٰ هُدًۭى … | 27 / 30 / 983 | 33 / 33 / 978 | ۟ ×2, ۭ, ۖ → 1 (işaretin kendisi) | ٰ ×3, tenvin ×1 |

- 1:2 ve 2:5 `standart_arapca` ayetleri. Eski değerleri başka bir metinden geliyor (eski harf 18 ve 27), bu yüzden fark tanımdan değil metin değişiminden. Temiz örnekler 106:2 ve 2:31.
- 106:2'de ۦ, okunan bir uzun ünlü (ī) olduğu hâlde eski ölçüde **ünsüz ("1")** sayılıyordu. 2:31'de satır üstü hemzeler ve iklâb mîmi de "1" sayılıyordu. Yeni tanım bu yapay ünsüzleri paydadan atıyor.
- 2:5'te ۟ işaretli elif ve vâv iki tanımda da "0", yani ünlü harf sayılıyor. Yeni tanımda işaretin kendisi ("1") düşüyor.

**Hüküm.**
- Yeni bits / sesli / fHz / p0110, eski ölçünün **aynı türden** (yazılı illet harfi oranı) ama paydası temizlenmiş hâli. Eski ölçünün bir anlamı varsa yeni ölçü onu koruyor.
- Kalan seçimlerin her biri kullanıcının md. 90 kararında **açıkça** cevaplanmış:
  - Kürsülü hemze bit 0: md. 90 "harf kimliği (bits, ebced) metindeki yazılı harften alınır".
  - ۟'lu elif bit 0: Kart A (a) "Sade" satırında yazılı.
  - ٰ ve ۥ ۦ dışarıda: Kart B (a).
  - ء dışarıda: Kart C (a).
- **Yeni bir tanım kartı gerekmez.**
- Sınır ve not:
  - Ad yanıltıcı. `sesli` fonetik ünlü oranı değil, `fHz` de bir frekans değil, sabit bir formülün etiketi. Bu eski ölçüde de böyleydi.
    Okuma 2 şemasında (Evre 1) alan tanımı şöyle yazılsın: "sesli = yazılı illet harfi oranı (ا و ى ي ٱ + hemze kürsüsü)". Seviye 1 / 2 belge işi, karar kartı değil.
  - Kullanıcı ileride fonetik bir ünlü ölçüsü isterse (hareke + okunan uzun ünlü), bu **yeni bir ölçü** olur ve kart gerektirir. Bu katmanın kapsamında değil.

## §4. satir_* ve N = 43
- `meta.N = 43` depoda hiçbir yerde açıklanmıyor (meta'da yalnız `"N": 43`; grep'le tarandı). Formül `divmod(harf_top, 43)` yeni harf tanımıyla da tanımlı ve tek anlamlı.
  Ancak 43'ün anlamı ("satır başına harf") eski harf sayımına göre seçildiyse, yeni sayımla "satır" artık aynı uzunluğu temsil etmiyor. Kaynak bilinmediği için bu yargılanamıyor.
- `satir_tam` / `satir_artik` alanlarını hiçbir betik, sayfa ya da ön-kayıt okumuyor. Yalnız üretim betikleri ve `md83_etki` hesaplıyor (`grep`).
- **Hüküm:** kart **şimdilik gerekmez**. Alan ölçü olarak kullanılmıyor ve formül, değişiklik yapılmadan uygulanmış.
  Şart şu: katmanın `_meta.not` alanına (ve rapor §10.3'e) "N = 43'ün kaynağı bilinmiyor; satir_* ölçü olarak kullanılmaz" bayrağı yazılsın (Seviye 1 belge).
  Bir ön-kayıt ya da okuma satir_* kullanmak isterse, o zaman kaynak araştırması + kullanıcı kartı gerekir (Seviye 3, tanım).

## Bulgular
- **C-1.** `_meta.not` ve rapor §10.3, satir_* için yukarıdaki "kullanılmaz" bayrağını taşımalı. Şu anki "açık soru" ifadesi alanın kullanılabileceğini ima ediyor.
- **N-1.** Rapor §10.4'teki eski ↔ yeni sayılarına 13 `standart_arapca` ayetinin başka metinden gelen eski değerleri de karışıyor (ör. 1:2, 2:5). Sayılar doğru; bir dipnotla belirtilmeli.
- **N-2.** Katmanda eski tanımın yalnız `harf_ham`'ı md. 83 metniyle üretilmiş. bits / sesli / fHz için "ham" karşılık yok; eski değerler yalnız `veri`'de, besmeleli `ar` üzerinde duruyor.
  Okuma 1 ile karşılaştırma bu alanlarda metin farkı ile tanım farkını ayıramaz. Gerekirse `sesli_ham` eklenebilir (Seviye 1 / 2).
- **N-3.** Uzmanın "ebced eski kuralla yeni tanım altında aynı" iddiası doğru. Ebced değişimi tamamen md. 83 metninden geliyor (112 ilk ayet + 12:39, 12:41).

## Commit şartı
K bulgusu yok; commit edilebilir. C-1 tek satırlık bir belge düzeltmesi; commit öncesinde ya da sonrasında yapılabilir (dosya SHA'sı değişirse README zinciri yenilenir).
