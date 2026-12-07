# K-MT-2 metin tarihçisi değerlendirmesi — `ar_saf` / Tanzil Uthmani 1.1 farkları (B ve C sınıfları)

Tarih 2026-12-07. Uzman: `metin_tarihci`. Dayanak: KARARLAR md. 79, 80, 81, 81a, 82; `notlar/KMT2_tanzil_karsilastirma.md`;
`notlar/AILE3_metin_tarihci_denetimi.md`. Bu not yorum + öneri katmanıdır; karar kullanıcınındır (metin tabanı seçimi Seviye 3).
`veri/`, `tablolar/` ve donmuş dosyalar değiştirilmedi. Etiket: B sınıfının mekanizması **karşılaştırma sırasında bulundu** (aranırken değil).

**Körlük beyanı.** Kur'an metni üzerinde sıklık, entropi, n-gram, IC ya da başka bir istatistik hesaplanmadı ve yazdırılmadı. Yalnız konum
(ayet, token sırası), kod noktası biçimi ve dizgi eşitliği (evet / hayır) incelendi. Aşağıdaki sayılar (13 ayet, 25 token, 50 ayet vb.) yer listelerinin
boyudur, metin istatistiği değildir.

**Salt okur betikler (depo dışı):** `/home/claude/betik_mt/arsaf_tur.py`, `ilk_ayet.py`, `b_liste.py`, `c_liste.py`, `sahib.py`, `kural.py`, `son_kelime.py`.
Donmuş `betikler/aile3_taban.py` yalnız içe aktarıldı (`rasm2_token`, `rasm2_tokenlar`); değiştirilmedi. Tanzil dosyası `python3 -I` ile okundu.

---

## 1. B sınıfı — hüküm: **kaynak hatası değil, `ar_saf`'ı üreten türetme adımının hatası**

### 1.1 Kanıt (ham kod noktaları)
`veri/kuran_veri.json` her ayet için iki metin alanı taşır: `ar` (alquran.cloud `quran-uthmani` ham metni; sûre ilk ayetlerinde besmele içinde)
ve `ar_saf` (türetilmiş). Karşılaştırma (`arsaf_tur.py`, `ilk_ayet.py`, `kural.py`):

1. **İlk ayet dışındaki bütün ayetlerde `ar_saf` == `ar`** (ham dizgi eşit). 1:1 ve 9:1'de de eşit.
2. **Sûre ilk ayetlerinde (2–114, 9 hariç)** `ar_saf` = `ar` − besmele − **bir temizleme adımı**. Silinen kod noktası tipleri yalnız şunlar:
   - Kur'an işaretleri U+06D6–U+06ED aralığından: vakıf işaretleri (ۖ ۗ ۚ ۙ ۜ, önlerindeki boşlukla), küçük vâv / yâ (ۥ ۦ, sıla), küçük mîm (ۢ ۭ, iklâb);
   - **U+06DF (۟) ve U+06E0 (۠) işaretli harf, işaretiyle birlikte** (okunmayan harf: elif-i fârika, أُو۟لِى'deki vâv, أَنَا۠'daki elif);
   - kürsüsüz hemze ـٔ (U+0640 U+0654): 8:1 `ar` يَسْـَٔلُونَكَ → `ar_saf` يَسَْلُونَكَ; 76:1 `ar` شَيْـًۭٔا → `ar_saf` شَيًْا.
   - Eklenen karakter yok.
3. **`ar` alanında aynı sözcükler doğru:** 4:1 `ar` ٱتَّقُوا۟ (… 0648 0627 06DF) / `ar_saf` ٱتَّقُو (0671 062A 0651 064E 0642 064F 0648);
   35:1 `ar` أُو۟لِىٓ (0623 064F 0648 06DF 0644 0650 0649 0653) / `ar_saf` أُلِىٓ (0623 064F 0644 0650 0649 0653);
   60:1 `ar` وَأَنَا۠ (… 0646 064E 0627 06E0) / `ar_saf` وَأَنَ (0648 064E 0623 064E 0646 064E).
4. `ar` alanı besmele çıkarılınca (ilk 4 token) **rasm-2 düzeyinde Tanzil 1.1 ile 13 ayetin hepsinde eşit**; `ar` ile Tanzil arasında rasm-2 farkı
   yalnız C sınıfının 5 ayetinde kalır.

**Sonuç.** alquran.cloud metni (`ar`) doğrudur; hata `ar_saf`'ı üreten adımdadır. Silinenlerin bileşimi (okunmayan harf + Kur'an işaretleri) bir
"okunuşa göre temizleme" düzenli ifadesinin yalnız besmele ayıklanan ilk ayetlere uygulanmış olduğunu düşündürür; ancak üretici betik depoda yok
(`harf` alanının üreteci gibi) — **mekanizmanın ayrıntısı doğrulanmadı, etkisi doğrulandı.** "alquran.cloud'un besmele ayıklaması" varsayımı
geçersiz: alquran.cloud besmeleyi ayıklamıyor, `ar` alanı besmeleyle geliyor.

Ek gözlem: 95:1 ve 97:1'de `ar` alanının besmelesi بِّسْمِ (şeddeli) biçiminde; bu yalnız besmele bölgesidir, `ar_saf`'a girmez (bilgi).

### 1.2 Rasm-2 farkı olan 13 ayet — eksik harflerin konumu
Token sırası = `ar_saf` boşluk tokenı = morph kelime numarası (bu ayetlerde `ar_saf`'ta vakıf tokenı yok; Tanzil'de vakıf / besmele tokenları
atılınca hizalı; betikte assert edildi). Hepsinde Tanzil biçimi = `ar` biçimi.

| Ayet | Token | `ar_saf` | Tanzil 1.1 (= `ar`) | Eksik |
|---|---|---|---|---|
| 4:1 | 3 · 18 | ٱتَّقُو · وَٱتَّقُو | ٱتَّقُوا۟ · وَٱتَّقُوا۟ | ا۟ (elif-i fârika) |
| 5:1 | 3 · 4 | ءَامَنُوٓ · أَوْفُو | ءَامَنُوٓا۟ · أَوْفُوا۟ | ا۟ |
| 6:1 | 12 | كَفَرُو | كَفَرُوا۟ | ا۟ |
| 8:1 | 8 · 10 · 13 | فَٱتَّقُو · وَأَصْلِحُو · وَأَطِيعُو | فَٱتَّقُوا۟ · وَأَصْلِحُوا۟ · وَأَطِيعُوا۟ | ا۟ (ayrıca tok 1 ـٔ; rasm-2'yi etkilemez) |
| 22:1 | 3 | ٱتَّقُو | ٱتَّقُوا۟ | ا۟ |
| 35:1 | 9 | أُلِىٓ | أُو۟لِىٓ | و۟ (zâid vâv) |
| 47:1 | 2 · 3 | كَفَرُو · وَصَدُّو | كَفَرُوا۟ · وَصَدُّوا۟ | ا۟ |
| 49:1 | 3 · 5 · 10 | ءَامَنُو · تُقَدِّمُو · وَٱتَّقُو | ءَامَنُوا۟ · تُقَدِّمُوا۟ · وَٱتَّقُوا۟ | ا۟ |
| 60:1 | 3 · 5 · 13 · 22 · 36 | ءَامَنُو · تَتَّخِذُو · كَفَرُو · تُؤْمِنُو · وَأَنَ | …وا۟ (dördü) · وَأَنَا۠ | ا۟ (4) · ا۠ (أنا elifi) |
| 63:1 | 4 | قَالُو | قَالُوا۟ | ا۟ |
| 65:1 | 8 · 10 | وَأَحْصُو · وَٱتَّقُو | وَأَحْصُوا۟ · وَٱتَّقُوا۟ | ا۟ |
| 72:1 | 9 | فَقَالُوٓ | فَقَالُوٓا۟ | ا۟ |
| 98:1 | 4 | كَفَرُو | كَفَرُوا۟ | ا۟ |

Toplam 25 token (23 elif-i fârika, 1 zâid vâv, 1 أنا elifi). Hiçbiri ayetin son kelimesi değil.

### 1.3 Medine rasmında bu harfler yazılı mı?
- **Elif-i fârika** (الألف الفارقة, cemi vâvından sonra yazılan "ayırıcı elif"): Osmânî rasmda fiil sonundaki cemi vâvından sonra yazılır; bilinen istisnalar
  (جَآءُو, بَآءُو, فَآءُو, 34:5 سَعَوْ, 25:21 عَتَوْ, 59:9 تَبَوَّءُو gibi elifsiz yazılanlar) bu 23 tokenın hiçbirini kapsamaz. Kaynak: ed-Dânî, *el-Mukni'*,
  "الألف الفارقة / ما زيدت فيه الألف" bâbı; Ebû Dâvûd, *Muhtasaru't-Tebyîn* (bâb adları ve istisna listesi **bellekten, doğrulanmadı**).
- **أُو۟لِى'deki vâv** (أولو / أولى / أولات / أولئك zâid vâvı): bütün mushaflarda yazılı; *el-Mukni'* "ما زيدت فيه الواو" (bellekten, **doğrulanmadı**).
- **أَنَا۠'daki elif:** zamir أنا her yerde elifle yazılır (Hafs vaslda kısa okur, vakıfta uzatır); U+06E0 bunu işaretler.
- **İç kanıt (bellekten bağımsız):** aynı sözcükler `ar_saf`'ın öteki ayetlerinde elif / vâv ile yazılı (ör. ilk ayet dışında ءَامَنُوا۟ biçimi var;
  `ar_saf`'ta U+06DF yalnız ilk ayetlerde yok). İki dijital tanık (`ar`, Tanzil 1.1) ve morph aynı biçimi taşıyor.
**Hüküm: tartışmasız.** Bu harflerin yazılı olduğu konusunda rasm geleneğinde bildiğim bir ihtilaf yok; düzeltme dış kaynağa muhtaç da değil (`ar` alanı).

### 1.4 Morph tarafı (`veri/morph.txt`, yalnız 25 tokenın satırları)
25 tokenın hepsinde morph bölütleri birleştirildiğinde (NFC) Tanzil biçimine **eşit** (`b_liste.py`): elif-i fârika zamir bölütünde (`وا۟/N/PRON|SUFF|2MP`
ya da `3MP`), 35:1 `أُو۟لِىٓ/N/LEM:ذُو|MP|NOM`, 60:1 `أَنَا۠/N/PRON|1S`. Kök / lemma etiketleri doğru (ör. 4:1 `ROOT:وقي|LEM:اتَّقَى`, 47:1 `ROOT:صدد|LEM:صَدَّ`).
**Lemma / kök tabanlı ölçüler B sınıfından etkilenmez.** Etkilenen: `ar_saf` harf akışından türeyen her şey (Aile 3 rasm-2 / iskelet akışları,
harf sayımları, Mod C), ve hareke / işaret düzeyinde ilk ayetlerdeki sıla, iklâb, ـٔ kayıpları (8:1, 76:1 hemzesi fonetik ölçüleri etkileyebilir;
`mora` alanının hangi metinden üretildiği belgesiz — **doğrulanmadı**).

---

## 2. C sınıfı

### 2.1 (a) بَعْدَمَا / بَعْدَ مَا — 2:181, 8:6, 13:37
- **Konum biçimi (`c_liste.py`):** `ar_saf` (= `ar`) bu üç ayette بَعْدَمَا tek token; Tanzil 1.1 بَعْدَ مَا iki token. Üçü de mushafta **مِن'siz, dâl fethalı
  بَعْدَ** kalıbının geçtiği yerlerin tamamı (Tanzil'de بَعْدَ مَا yalnız bu üç ayette). مِنۢ بَعْدِ مَا (dâl kesreli) geçen 30 ayette iki metin de ayrı yazıyor
  (2:75, 2:109, … 98:4). Yani `ar_saf`'taki birleşik yazım gramer kalıbına bağlı bir sözcük bölme geleneği; rastgele bir yazım hatası görünümünde değil.
- **Rasm açısından:** د sola bağlanmayan harftir. Yazmada بعدما ile بعد ما arasında harf ya da bağlantı farkı **yoktur**; fark yalnız boşluğun genişliğidir.
  *el-Mukni'*'in "مقطوع وموصول" bâbının konusu bağlanabilen harflerdir (عمّا / عن ما, ممّا / من ما, كلّما / كل ما, بئسما / بئس ما, أينما / أين ما …);
  "بعد ما" bu listede hatırladığım kadarıyla **yok** (bellekten, **doğrulanmadı**). Bu yüzden Dânî bâbından bir hüküm çıkmaz.
- **Medine baskısı:** 2:181, 8:6, 13:37'de dâlden sonraki boşluğun sözcük arası mı sözcük içi mi olduğunu birinci elden **görmedim — doğrulanmadı**.
- **Tanzil 1.0 → 1.1 değişiklik notu:** Bu üç yer için bir değişiklik kaydı bilgim **yok / doğrulanmadı**. Dosya başlığı güncellemeler için
  tanzil.net/updates sayfasını gösteriyor; kullanıcı isterse o sayfaya bakılabilir (dış kaynak; indirme gerekmez, yine de kullanıcı kararı).
- **Morph:** üç ayette morph da **tek kelime, iki bölüt** (2:181 kelime 3 `بَعْدَ/N/T|ROOT:بعد` + `مَا/P/SUB`; 8:6 kelime 4 ve 13:37 kelime 8 `مَا/N/REL`).
  `ar_saf` ile morph kelime numaraları bu üç yerde **hizalı**; Tanzil 1.1 bölmesine geçmek bu hizayı üç yerde bozar.
- **Etki:** rasm-2 **harf akışı** (boşluksuz birleşim, md. 79 `harf_akisi_kurali`) iki biçimde **bayt bayt aynıdır**; fark yalnız sözcük-sınırı dizininde
  (token sayısı / sözcük uzunluğu ölçüleri, 3 konum). Lemma ölçüleri etkilenmez.
- **Hüküm:** metin farkı değil, **sözcük bölme geleneği farkı**. Hangi biçimin "Medine'ye uygun" olduğu harf düzeyinde anlamsız; boşluk düzeyinde
  doğrulanamadı. Değişiklik gerekmez; bilinen sınır olarak kaydı yeter (kart 3).

### 2.2 (b) يَٰصَىٰحِبَىِ — 12:39, 12:41 (dişli / dişsiz)
- **Biçimler:** `ar_saf` (= `ar`) 064A 064E 0670 **0635 064E 0649 0670** 062D … → ص'den sonra **ى + hançerî elif** (rasmda diş; rasm-2 يصيحبي).
  Tanzil 1.1 064A 064E 0640 0670 **0635 064E 0640 0670** 062D … → ص'den sonra **tatvîl + hançerî elif** (diş yok; rasm-2 يصحبي).
- **İç tutarlılık (`sahib.py`, yalnız konum):** صاحب kökünün elifi düşük yazılan öteki yedi yeri (6:101, 9:40, 18:34, 18:76, 70:12, 72:3, 80:36) **iki metinde de dişsiz**
  (`ar_saf`: صَٰحِ, ص + ٰ doğrudan; Tanzil: صَـٰحِ). `ar_saf`'ta ى taşıyıcılı biçim **yalnız 12:39 ve 12:41**'de; morph da aynı eski biçimi taşıyor
  (`صَىٰحِبَ/N/ROOT:صحب|LEM:صاحِب`; lemma doğru).
- **Rasm geleneği:** صاحب'ın elifi hazf ile yazılır (Ebû Dâvûd'un hazf listeleri; bellekten, **doğrulanmadı**). صاحب'ı yâ' ile (ما رسم بالياء bâbındaki
  التوريه, تقىه gibi) yazan bir rivayet bilmiyorum (**doğrulanmadı**; bilmemek yokluğun kanıtı değildir). Medine baskısı birinci elden görülmedi.
- **Hüküm:** Tanzil 1.1'in **dişsiz** biçimi Medine rasmına uygun olan biçimdir (eğilim kuvvetli: tek dış tanık + metnin kendi iç tutarlılığı + rasm
  geleneği bilgisi). `ar_saf`'taki dişli biçim büyük olasılıkla eski Tanzil sürüm(ler)inden gelen bir kodlama artığıdır (Tanzil 1.1'de düzeltildiği
  sonucu dosyadan çıkar; değişiklik notu **doğrulanmadı**). Etki: iki tokenda rasm-2'de bir ي ve iskelette bir B fazla.

---

## 3. Tek kaynakla çözülebilirlik — etiketler

| Nokta | Tanıklar | Önerilen etiket | Yeterli mi |
|---|---|---|---|
| B (13 ayet, 25 token) | `ar` alanı (alquran.cloud) + Tanzil 1.1 + morph + `ar_saf`'ın kendi öteki ayetleri + rasm geleneği | **"iç kaynakla doğrulandı (`ar` alanı); Tanzil 1.1 tanık"** | **Evet.** Dış kaynağa bağımlı değil; mekanizma (türetme hatası) görünür. |
| C-a بعدما (3) | alquran.cloud + morph (birleşik) / Tanzil 1.1 (ayrı) | **"sözcük bölme geleneği farkı; harf akışı aynı; Medine boşluğu doğrulanmadı"** | Karar gerektirmez. "Tek dış kaynakla doğrulandı" etiketi burada **yanlış olur** (doğrulanan bir şey yok, iki gelenek var). |
| C-b diş (2) | Tanzil 1.1 (dişsiz) + iç tutarlılık (7 yer) / alquran.cloud + morph (dişli) | **"tek dış kaynak + iç tutarlılık; KFGQPC görülmedi"** | Düzeltme için yeterli; ama kaynaklar çeliştiği için eski biçim **duyarlılık kolu** olarak taşınmalı (kural: çelişkide seçim yerine çoklu kol). KFGQPC metni çıkarsa yeniden bakılır (md. 82). |

"Tek dış kaynakla doğrulandı" etiketi tek başına yetersizdir: B için fazla zayıf (gerçekte daha güçlü), C-a için yanlış (doğrulama yok), C-b için
eksik (iç tutarlılık dayanağını ve çelişen tanığı söylemiyor). Yukarıdaki üç ayrı etiket önerilir.

---

## 4. Akış tanımı önerisi (düzeltme katmanı)

- `veri/kuran_veri.json` değişmez → `aile3_parmak.json`'daki kuran_veri SHA'sı (64f9f07d…5761853) **geçerli kalır**; md. 79 dosyası değiştirilmez.
- Yeni dosya `tablolar/metin_duzeltme.json` (Seviye 3 onayıyla; `morph_duzeltme.json` emsali): `taban` = `veri/kuran_veri.json` + tam SHA, `alan` = `ar_saf`,
  her kayıt: ayet, eski metnin SHA'sı, yeni tam ayet metni, `yeni_kaynak` ("`ar` alanı, ilk 4 boşluk tokenı (besmele) atılmış" ya da "Tanzil 1.1 biçimi, 12:39 tok 1"),
  tanık, karar maddesi. Kural tabanlı tanım tercih edilir, tablo ise kuralın çıktısını sabitler (iki yönlü denetim: kural yeniden uygulanınca tablo çıkar).
- Yükleyici: yeni salt okur modül (ör. `betikler/metin_taban.py`: `ar_saf_duzeltilmis()` → {ayet: metin}); donmuş `aile3_taban.py`'nin saf
  `rasm2_tokenlar` fonksiyonu bu metne uygulanır. `kuran_akis()` (donmuş, ham `ar_saf` okur) **ham kol** olarak kalır.
- Yeni parmak izi dosyası (ör. `tablolar/aile3_parmak_2.json`): eski dört yol + `metin_duzeltme.json` + `metin_taban.py` SHA'ları + yeni akış SHA'ları
  (rasm-2, konumlu iskelet). Eski akış SHA'ları (3821491d…, 9bc5c619…) "md. 79 ham kolu" olarak kayıtta kalır.
- Dönüşüm tablosu değişmez; geri yüklenen bütün kod noktası tipleri tabloda var (`kural.py` tablo dışı karakter hatası vermedi).
- Akış değiştiği için bu, md. 79'a göre **sapma kaydıdır** (Seviye 3); Aşama 1 ön-kaydı açılmadan önce yapılırsa hiçbir test sonucu etkilenmez.

## 5. Önceki testler — nitel etki notu (hesap yapılmadı)
- **K-3 / H1-k2:** lemma ve VOC / Rab etiketleri `veri/morph.txt`'ten; morph 18 ayetin ilgili kelimelerinde doğru → B ve C'den **etkilenmez**.
  `mora` bantlarını kullanıyorsa: `mora` alanının üretildiği metin belgesiz; 8:1 / 76:1 ـٔ kaybı ve okunmayan harflerin düşmesi fonetik bir ölçüyü
  etkileyebilir ya da etkilemeyebilir — **doğrulanmadı**.
- **U08:** `ar_saf`'ın son Arapça kelimesini kullanır. 18 ayetin hiçbirinde etkilenen token son kelime değil; ilk ayetlerdeki son kelime farkları
  yalnız U+06D6–U+06ED işaretleri (ör. 4:1 ۭ), U08 bunları zaten siliyor (`SIL_HAM`, `SIL_ANA`) → **etkilenmez** (`son_kelime.py`, yalnız eşitlik).
- **Aile 3:** Aşama 0 envanteri ve md. 79 akış SHA'ları 25 eksik harfli akış üzerinde; Aşama 1 henüz koşulmadı → düzeltme Aşama 1 ön-kaydından
  önce yapılmalı. 12:39 / 12:41 dişi iskelet akışında iki fazla B.
- **Harf sayımları / Mod C / `tablolar/harf_sayilan_kodnoktalari.json` tabanlı ölçüler:** B'nin 13 ayetinde eksik harf, ayrıca hareke / işaret düzeyinde
  ilk ayetlerin bir bölümünde silinmiş işaretler → etkilenebilir; hangi sonuçların hangi alandan üretildiği ayrıca denetlenmeli.

---

## 6. Karar kartları (Seviye 3 — metin tabanı; kullanıcıya tek tek)

### Kart K-MT-3 — Sûre ilk ayetlerindeki türetme hatası (B sınıfı)
Örnek: **4:1** — `ar_saf` يَٰٓأَيُّهَا ٱلنَّاسُ **ٱتَّقُو** رَبَّكُمُ … / doğru (`ar` alanı ve Tanzil 1.1) **ٱتَّقُوا۟** رَبَّكُمُ
"Ey insanlar! Sizi tek bir nefisten yaratan Rabbinizden **sakının** …". Sorun kaynakta değil, `ar_saf` üretiminde; `ar` alanı doğru metni taşıyor.
- **(a)** Yalnız rasm-2 farkı olan 13 ayet: `ar_saf` yerine `ar` − besmele (tam ayet) düzeltme katmanından.
- **(b)** Kural: bütün sûre ilk ayetlerinde `ar_saf` = `ar` − besmele (ilk 4 token); ham dizgisi değişen 50 ilk ayet tabloya yazılır. Rasm-2 akışı (a) ile
  **aynı**; (b) ayrıca ilk ayetlerde silinmiş vakıf / sıla / iklâb işaretlerini ve 8:1, 76:1 hemzesini geri getirir (ilk ayetler öteki 6.100+ ayetle aynı
  kurala girer).
- **(c)** `ar_saf`'ın tamamı Tanzil 1.1 (besmele ayıklanmış) ile değişir. Sakınca: Tanzil ile `ar_saf` ham dizgide yalnız 1351 ayette eşit (hareke / tatvîl
  kodlama farkları) → bütün hareke düzeyi katmanlar değişir; morph hizası 3 yerde bozulur; Tanzil lisansı "değiştirmeden dağıtım" diyor, besmele
  ayıklanmış türev dosyanın depoya konması ayrıca sorun.
- **Eğilim (b).** Gerekçe: hatanın tanımı kural düzeyinde (ilk ayetlere uygulanmış fazladan temizleme); düzeltme dış kaynağa değil aynı dosyanın `ar`
  alanına dayanır; rasm-2 sonucu (a) ile aynı, ama hareke katmanları da tutarlı olur. Akış tanımı §4; md. 79 sapma kaydı.

### Kart K-MT-4 — 12:39 / 12:41 صاحب dişi (C-b)
Örnek: **12:39** — `ar_saf` **يَٰصَىٰحِبَىِ** ٱلسِّجْنِ (ص'den sonra diş) / Tanzil 1.1 **يَـٰصَـٰحِبَىِ** ٱلسِّجْنِ (diş yok)
"**Ey zindan arkadaşlarım!** Ayrı ayrı birçok rab mi daha hayırlıdır, yoksa bir ve kahhâr olan Allah mı?"
- **(a)** Ana kol Tanzil 1.1 dişsiz biçim (2 token, düzeltme katmanında; etiket "tek dış kaynak + iç tutarlılık"); eski dişli biçim duyarlılık kolu
  olarak kayıtta (yalnız harf / iskelet ölçülerinde raporlanır).
- **(b)** Dişsiz biçime düzelt, kol taşıma.
- **(c)** Dokunma; "bilinen sınır" kaydı, KFGQPC metni çıkınca yeniden sor.
- **Eğilim (a).** Gerekçe: صاحب'ın öteki 7 yeri iki metinde de dişsiz, dişli biçim yalnız bu iki yerde; ama tanıklar çeliştiği ve Medine baskısı
  birinci elden görülmediği için eski biçim kol olarak korunur (çelişkide tek seçim yapılmaz). Lemma etkilenmez.

### Kart K-MT-5 — بَعْدَمَا sözcük sınırı (C-a)
Örnek: **2:181** — `ar_saf` فَمَنۢ بَدَّلَهُۥ **بَعْدَمَا** سَمِعَهُۥ … / Tanzil 1.1 **بَعْدَ مَا** سَمِعَهُۥ
"Kim onu (vasiyeti) **işittikten sonra** değiştirirse, günahı ancak onu değiştirenlerin üzerinedir …"
- **(a)** Değiştirme: birleşik yazım ana (morph kelime numarasıyla hizalı); Tanzil 1.1 bölmesi "bilinen sınır" olarak kaydedilir.
- **(b)** Tanzil 1.1'e göre ayır; morph hizası için 3 ayette eşleme notu.
- **(c)** Ana birleşik + ayrık duyarlılık kolu, yalnız sözcük-sınırı kullanan ölçülerde (çatal +1).
- **Eğilim (a).** Gerekçe: د sola bağlanmadığı için harf akışı iki biçimde aynı; fark yalnız 3 sözcük sınırında; Medine baskısındaki boşluk doğrulanamadı;
  morph hizası birleşik biçimden yana. Usuldeki "çelişkide çoklu kol" kuralına en yakın seçenek (c)'dir; çatal maliyeti (md. 58b paydası) sözcük
  düzeyi bir ölçü ön-kayda girdiğinde yeniden değerlendirilmeli.

---

## 7. Kaynaklar
- Birinci el (bu oturumda okundu): `veri/kuran_veri.json` (`ar`, `ar_saf`, `meta`), `veri/morph.txt` (yalnız 18 ayetin ilgili satırları),
  `/home/claude/dis_kaynak/tanzil/quran-uthmani.txt` (Tanzil Uthmani 1.1, SHA 7f30c647…; başlık "Copyright 2007-2026 Tanzil Project", CC BY 3.0, güncellemeler
  tanzil.net/updates), `tablolar/aile3_donusum.json`, `tablolar/aile3_parmak.json`, `betikler/aile3_taban.py`, `betikler/u08_sinif.py`.
- Bellekten (**doğrulanmadı**): ed-Dânî, *el-Mukni' fî ma'rifeti merâsimi mesâhifi ehli'l-emsâr* (الألف الفارقة, زيادة الواو, ما رسم بالياء, مقطوع وموصول bâbları ve
  içerikleri); Ebû Dâvûd Süleymân b. Necâh, *Muhtasaru't-Tebyîn li-hicâi't-Tenzîl* (hazf listeleri); elif-i fârika istisna listesi; Tanzil 1.0 → 1.1 değişiklik içeriği;
  Medine (KFGQPC) baskısında 2:181, 8:6, 13:37 boşluğu ve 12:39 / 12:41 dişi.
