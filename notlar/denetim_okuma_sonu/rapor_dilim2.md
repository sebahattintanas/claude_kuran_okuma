# Denetim raporu — dilim2: O1–O8 (KARARLAR md. 54 (0), (a)–(l)); commit'ler 30f9837..ff03db9

Denetçi: bağımsız (Claude alt ajanı), 2026-12-06. Depo HEAD 7d33bb1; çalışma ağacı temiz, hiçbir dosya değiştirilmedi.
Yeniden koşumlar `/tmp/d2/k` kopyasında (o dilimin son commit'i ff03db9'a, O7 için 7093a3e'ye çekilerek) yapıldı.
O5/5 betiği cwd `/home/claude/calisma` ile, `REPO` satırı `/tmp/d2/k`'ye çevrilmiş bir kopyayla koşuldu (`PYTHONDONTWRITEBYTECODE=1`).

Kapsam notu: bu dilimde meal değişikliği ve ajan turu yok. TALİMAT'taki "en az 30 meal örneği" ve "`*_tur/` ham çıktı karşılaştırması"
bu yüzden uygulanamadı. Yerine elle örneklem denetimleri yeniden okundu: O2 için 100/100, O5/1 için 50/50, O5/4 için 50 karar.

---

## DOĞRULANDI

**Genel**
- `veri/morph.txt` 74eaeac..HEAD aralığında hiç değişmedi: dosyaya dokunan son commit 5867b97 (2026-08-05). md5 74eaeac ile HEAD'de aynı (fd0df94c…).
- Dilimdeki her dosya değişikliği bir karar maddesine bağlanıyor. Tek istisna aşağıda B-9'da.
- KARARLAR dosyasına yalnız ekleme yapılmış (55 satır eklendi, 0 silindi).
- Yeni tabloların hepsi `indent=1`, `ensure_ascii=False` ile birebir yeniden üretilebilir biçimde: rab_gonderge, esit2_tur, adsiz3, varlik_katalog2, morph_duzeltme, o4/o1/o5/o6 çıktıları.
- `aday_bulgular.json` (30f9837, ec4a89c, 7ca30a7, 37b0e6a): her commit'te özyinelemeli JSON farkı alındı. Yalnız YENİ alan eklenmiş; hiçbir eski alan silinmemiş, değeri değişmemiş, aday eklenmemiş ya da çıkarılmamış. Diff'teki "−" satırları yalnız virgül eklemesi. Eklenen alanlar:
  - 268 / 415 / 417: `O4_konum_esli_2026_12_06`
  - 119: `O1_kapanis_2026_12_06`
  - 181 / 206 / 211: `O2_rab_gonderge_2026_12_06`
  - 700 / 739 / 771 / 779 / 781: `O5_yeni_alanlar_2026_12_06`
- `bulgu_allah_ekseni_dikey.json` ve `bulgu_muzzemmil_73.json`: eski alanlar korunmuş, `O4_KONUM_ESLI_2026_12_06` yeni alan olarak eklenmiş.

**O4 (md. 54 (0), (a))**
- `betikler/o4_kalan_konum_esli.py` ölçümleri `D.anlamlilik_konum_esli(..., deneme=2000, seed=0)` ile yapıyor; `_N_DILIM = 20` (dikey_oku.py:194).
- Hapaks kümesi için yazılan `konum_esli_idx` aynı prosedürün satır satır kopyası.
- ff03db9'da yeniden koşum çıktıyı bayt bayt aynı üretti.
- "Keşif" etiketi var: çıktıda `statu: keşif / bulaşmalı — ön-kayıtlı değil`. Aday 268/415/417 ve allah_ekseni_dikey alanlarının `not`'unda "keşif/bulaşmalı" yazıyor; allah_ekseni_dikey özetinde "Bonferroni uygulanmadı (keşif)" notu var. Test diye sunulmuyor. Tek eksik Müzzemmil (B-6).
- Defterdeki sayılar çıktıyla birebir tutuyor:
  - hudûd 1 / p .001 yakın; tekzîb 23, insân 43, tuğyân 42 (p .0245) uzak
  - nâs, namaz, kizb, beşer anlamsız
  - 73:1-19: p .0137 → .19077
  - 415 iki yön anlamlı; 417 p .18 / .21 / .13
  - 268 hapaks kümesi 25 vs 17 (399 kök)

**O1 (md. 54b)**
- `o1_esma_eksen.py` yeniden koşumu aynı çıktıyı verdi:
  - eski küme 2203 token, 7 vs 10
  - ilâhî 1063 token, 3 vs 9
  - değil 1140 token, 11 vs 11, p .785
  - eşleşmeyen token 0
- Döngüsellik uyarısı hem çıktıda hem aday 119'da var.

**O2 (md. 54c)**
- Yeniden koşum: 975 token, 10 el kaydı, 965 kalan, örneklem 100. Örneklem listesi `_meta.orneklem` ile aynı.
- Tablo dağılımı allah 965 / sahte_rab 4 / efendi 3 / tartışmalı 2 / iddia 1; defterle tutuyor.
- 100 örneklem satırının (`ciktilar/o2_rab_orneklem.txt`) hepsini Arapça bağlamıyla yeniden okudum: Allah dışı gönderge 0. "0/100" iddiası doğru. %95 üst sınır 1−0,05^(1/100) = %2,95 ≈ %3.
- Aday 181/206/211 aritmetiği doğru: 169/3 = 56,3 → 169/2 = 84,5; 44/19 = 2,32 → 44/13 = 3,38 ve 44/15 = 2,93.
- "Allah dışı 8" = 3 + 4 + 1.
- 'rabâ'ib' (4:23:20) lemması gerçekten `رَبائِب`.

**O3 (md. 54d)**
- Değişiklik yalnız `notlar/YILDIZ_TARIHI.md`. Aday 129 / 583 / 1001 orada.
- Kanıt dışı kuralı O5/5 aday özetlerinde de uygulanmış ("Yıldız sayıları kanıt değil").

**O5/1 (md. 54e)**
- `esit2_tur.py` yeniden koşumu: 951 çift (tam 769 · yakın 42 · benzer 140). `benzer` kademesinin benzerlik aralığı 0,85–0,949.
- `o5_esit2_orneklem.txt` bayt bayt aynı üretildi.
- 50 çiftin hepsini okudum. Hepsi gerçek yakın tekrar ya da kalıp paralelliği; yanlış pozitif 0. "50/50" iddiası doğru. %95 üst sınır 3/50 ≈ %6.
- esit2'nin kaynağı `ciktilar/defter.json` değişmedi.

**O5/2 (md. 54f)**
- `o5_adsiz3.py` yeniden koşumu bayt bayt aynı.
- Sayılar tutuyor: adsiz2 yedi etiketi 57 + 34 + 11 + 58 + 26 + 24 + 4 = 214; akrabalık 182; mevsûl 287 / 2 / 784; 956 ayet.
- Sınama mesajı doğru: "adsiz2 tümü korundu; 28:7, 28:10, 28:13, 28:18 yakalandı".

**O5/3 (md. 54g)**
- Yalnız defter ve liste güncellenmiş; dosya üretimi O9'a bırakılmış, kararla tutarlı.

**O5/4 (md. 54h)**
- '%40 hata' iddiası `ciktilar/o5_zaman_orneklem.txt` içindeki 50 kararda tam olarak 20 ✗ / 30 ✓.
- Yeniden koşum aynı 50 ayeti seçiyor (seed 20261206).
- ✗ / ✓ kararlarını tek tek okudum; makul (kıssa diyaloğu, âhiret sahnesi, جنن / رسل çok anlamlılığı).
- 197 varlık = betiğin ürettiği 94 + kopyalanan 103. 34 kayıtta `zaman_v1_onarilmadi` var. 6 eksik varlık eklenmiş: emanet, Eyyûb, yer/arz, kader/ölçü, emr, Ye'cûc-Me'cûc.
- Eski `varlik_katalog.json` değişmedi.

**O5/5 (md. 54i)**
- Betik `/home/claude/calisma` cwd'si ile yeniden koşuldu; `ciktilar/o5_nakarat_adaylar.json` bayt bayt aynı.
- `/home/claude/calisma/{esma_suzgec.py, esma_el.py, morph.txt}`, depodaki `betikler/esma_suzgec.py`, `betikler/esma_el.py` ve `veri/morph.txt` ile birebir aynı.
- Adaylara yazılan `sonuc` alanları çıktıyla birebir:
  - 700: 0 / 0 / 16 / 8
  - 739: 34 ayet / 6 küme
  - 771: 11 mühür, üç biçim
  - 779: esmâ 21, esit2 61, mühür 11
  - 781: nakarat3 0, esit2 12, mühür 7

**O6 (md. 54j)**
- `okuma_metni.json`'da `_cipa_tablosu_N` taşıyan sûre sayısı 89; eksikler 1 ve 9–32 (25 sûre).
- `tarayici_v4_aday` toplamı 298; `kesinlik` paylarının toplamı 2/298.
- Ayet düzeyindeki `cipa` alanı dağılımı özetle tutuyor: kademe yok 3436 · L0 159 · L1 280 · L2 25 · L4 8 · L4-biçim 2 · L3-benzeri 1 · cipa_true 3.

**O7 (md. 54k)**
- `morph_duzeltme.json`'daki 26 kaydın (HEAD'de E4 ile 30) her birinde:
  - `cikar` dizesi morph.txt'teki etikette TAM BİR KEZ geçiyor ve etiket sınırında (baş ya da `|` sonrası).
  - `etiket` ve `bicim` alanları morph.txt ile aynı.
  - `yaz` uygulanınca anlamlı etiket çıkıyor (dönüşümler tek tek listelendi). Tek istisna 42:51 (B-8).
- Dilbilgisi açısından kayıtlar doğru: 'âtâ' ×4, erâke, ağnâ, ersâ, linte / kiltum / xiftu / tibtum / zidnâ ×3 / mit- ×6, nehy lâ ×3, 3:164 muhaffefe, 4:171 atıf.
- Sayım: 13 + 8 + 3 + 1 + 1 = 26.
- 7093a3e'de yeniden koşum aynı dosyayı üretti ("26 kayıt").
- OLCUM_FARKLARI'ndaki "NEG lâ + meczûm 114" sayısı bağımsız sayımla tuttu (114). "te'kid nûnlu 30" için sezgisel sayımım 29 verdi; not zaten "doğrulanmadı" diyor.

**O8 (md. 54l)**
- DEVIR notundaki 39:1 ↔ 45:2 farkları `kuran_veri.json` ile tutuyor: harf +19, fHz −20, sesli −2, ebced +786, mod19 +7.
- `dis_sinav.py` / `genelleme.py` değişikliği yalnız iki satırlık uyarı yorumu; mantık değişmemiş. Bu betikler dondurulmuş listede değil.
- `defter.json`'da `isaret` toplamı 18.009 ile tutuyor.

---

## BULGULAR

### Orta

**B-1. O2: ön tarama eksik — 6:76:9, 6:77:7, 6:78:7 Allah dışı gönderge ama `allah` işaretli.**
- İbrâhîm'in yıldız / ay / güneş için "hâzâ rabbî" demesi (`tablolar/rab_gonderge.json`: `{'gonderge':'allah','kaynak':'ön tarama'}`). Aynı ayetteki 6:77:14 'lein lem yehdinî rabbî' ise doğru olarak Allah.
- Bu üç token 100'lük örnekleme düşmediği için "0/100" sonucu doğru. Ama defterdeki "kalan 965 'allah'" ve "Allah dışı 8" yanlış: en az 11 Allah dışı.
- Proje kendi verisinde de bunu görüyor: O5/4 örnekleminde 6:76 mealinde "Bu benim Rabbim, dedi" geçiyor.
- Etki: aday 181/206/211 sûre 9–12'ye bakıyor, sonuçları değişmez. Duyarlılık kolu ("Allah dışı 8 hariç") ise eksik.

**B-2. O5/4: `varlik_katalog2.json` yeniden üretilemiyor.**
- Betik yalnız 94 varlık üretiyor. Yeniden koşum committed dosyadan 4.897 satır siliyor.
- Eksik adımlar betikte yok: "103 kaydın kopyalanması", `katalog2_not`, `zaman_v1_onarilmadi` ayrımı ve `_meta.zaman_UYARI`. Hepsi elle eklenmiş görünüyor (de0462b).
- Ayrıca `komsu` sıralamasında eşit sayılı öğelerin sırası koşudan koşuya değişiyor (set sırası, PYTHONHASHSEED'e bağlı).

**B-3. O5/4: katalog2 eski katalogun üst kümesi değil, ve defterde yazmayan değişiklikler var.**
- Yeniden hesaplanan 88 kayıtta eski alanlar düşmüş:
  - `alt_tur` 82 kayıtta
  - `zaman_yonelim` 19
  - `zit_turu` 19
  - `kok_anlam_filtreli` 7
  - `kok` 1
- `ayet_sayisi` 7 varlıkta değişmiş; defter bunu anmıyor:

  | varlık | eski | yeni |
  |---|---|---|
  | cennet | 156 | 76 |
  | gök(çoğul) | 297 | 188 |
  | nehir | 51 | 102 |
  | ilim | 655 | 728 |
  | rüzgâr | 28 | 52 |
  | kuş | 22 | 24 |
  | hac | 25 | 26 |

- Defterin "katalogun öteki alanları geçerli" cümlesi katalog2 için tam doğru değil: alan kaybı ve açıklanmamış sayı farkları var.

**B-4. O1: "kaynağı hiçbir dosyada bulunamadı" ifadesi abartılı.**
- `notlar/YAPILACAKLAR.md:52`, `:5487` ve `TAM_OKUMA_SONU_LISTESI` O1 maddesi kaynağı `bulgu_allah_ekseni_dikey.json` diye gösteriyor.
- O dosyada `GERÇEK_ÖRÜNTÜ` (satır 50) "Rahmet bile nötr … (rahmet dahil) nötr/uzak" diyor.
- `notlar/okuma_metni.json` 1:1 `olcum` alanı da "'esmâ katmanı eksen-nötr' bulgusuyla uyumlu" diyor; رحم için konum-eşli p = .546.
- Birebir ifade yok ama iddianın izlenebilir kökü var. O1 ölçümünün sonucu (esmâ kümesi YAKIN) bu iki kaydı çürütüyor, ama iki kayda da işaret düşülmemiş.

### Düşük

**B-5. O2 ve O5/1: örneklem sonucu betikle değil elle eklenmiş.**
- `rab_gonderge.json._meta.orneklem_sonucu` ve `esit2_tur.json._meta.orneklem_sonucu` betik çıktısında yok. Yeniden koşum bu alanları siler (O2'de 8 satır, O5/1'de 8 satır fark).
- `o2_rab_orneklem.txt`'yi hiçbir betik üretmiyor ve dosya token başına hüküm taşımıyor; "okundu, 0" yalnız `_meta`'da yazıyor.
- `o5_esit2_orneklem.txt`'de de çift başına hüküm sütunu yok. O5/4'teki ✓/✗ biçimi daha iyi.

**B-6. O4: Müzzemmil kolu farklı bir yöntemle ölçülmüş ve "keşif" etiketi taşımıyor.**
- Defter (a) bütün kalanlar için "dikey_oku.anlamlilik_konum_esli" diyor. Müzzemmil ise dilim yoğunluğundan Poisson ile ölçülmüş; betiğin docstring'i bunu doğru yazıyor.
- `bulgu_muzzemmil_73.json`'a eklenen `O4_KONUM_ESLI_2026_12_06` alanında "keşif / bulaşmalı" ibaresi yok. Öteki O4 alanlarında var.
- Bu alan, dosyanın kendi biçiminden farklı olarak tek satır yazılmış.

**B-7. O4 / O1: keşif alanlarında `anlamli: true` boolean'ı test kararı gibi okunabilir.**
- Örnek: aday 268'de لقح için n = 1, p .032 `anlamli: true`. Özet bunu "anlamsız ölçek" diye düzeltiyor, ama boolean alan duruyor.
- Aday 415/417/268 alanlarında çoklu karşılaştırma notu yok (allah_ekseni_dikey'de var).

**B-8. O7: 42:51:11:2 kaydında `yaz` = `'(segment yok)'` bir etiket değil.**
- Üst katmanı `cikar → yaz` dize değişimiyle uygulayan bir tüketici geçersiz etiket alır.
- `_meta.kural` silme anlamını tanımlamıyor.

**B-9. Kapsam: kararsız eklenen madde.**
- de0462b, `TAM_OKUMA_SONU_LISTESI.md`'ye "Kaynak soruları (K4-4 sınıfı) — kıraat tabanı 23:87/23:89" maddesini ekliyor.
- md. 54h metninde bu ekleme anılmıyor; yalnız commit mesajında geçiyor.

**B-10. O5/4 defter sayısı: "14 kök-olmayan anahtar" tutmuyor.**
- Eski `varlik_makinesi.py` GECMIS / GELECEK / SIMDI kümelerinde morph'ta kök olarak bulunmayan anahtar 16 tane. Bunların 4'ü hamze (اخر ءمن ايي امر), kalan 12.
- Betiğin docstring'inde sayılanlar da 12: 7 özel ad + ارسل تقو قيم نار ساع.

**B-11. O6 küçük sayı farkı.**
- `o6_cipa_ozet.json` `kayit_yok_ayet` 2321 diyor; 91ce19e anındaki `okuma_metni.json`'da `cipa` alanı olmayan ayet sayısı 2323.
- `okuma_metni` 6.234 ayet kaydı taşıyor (korpus 6.236).
- O6 özetini üreten betik yok.

**B-12. O5/5 betiği depo dışına bağımlı (kural 6).**
- `o5_nakarat_adaylar.py` `import esma_suzgec, esma_el`'i cwd'den (`/home/claude/calisma`) yapıyor.
- `REPO = '/home/claude/k'` sabit mutlak yol.
- Oysa aynı modüller `betikler/` içinde birebir mevcut. Docstring bunu not ediyor, ama betik depo içinden koşamaz.

**B-13. Bayat sayılar.**
- `notlar/OLCUM_FARKLARI.md` ve `TAM_OKUMA_SONU_LISTESI` O7 maddesi "morph_duzeltme (26 kayıt)" diyor. 2983057'den (E4, md. 55k) beri tabloda 30 kayıt var. E4 diliminin konusu ama O7 notunu bayatlatıyor.
- DEVIR notundaki "341.021" toplamı eski aday kaydından alınmış; bugünkü `kuran_veri.json`'da `harf` toplamı 346.406. Pay %5,3 değişmiyor (18.009 / 341.021), ama sayı yeniden üretilemiyor.

---

## ÖNERİ (uygulama yok)

1. **B-1:** `rab_gonderge.json`'a yeni bir alan ya da ek kayıt ekleyin; eski değerin üzerine yazmayın.
   - 6:76:9, 6:77:7, 6:78:7 → `iddia` ya da `tartismali` (İbrâhîm'in istidlâli).
   - Duyarlılık kolunu "Allah dışı 11" diye güncelleyin.
   - Ön tarama için "hâzâ rabbî" / söz içi rab taraması ekleyin; yalnız rastgele örnekleme güvenmeyin.
2. **B-2/B-3:** `o5_varlik_katalog2.py`'ye kopyalama, `zaman_v1_onarilmadi` ayrımı ve `_meta` adımlarını ekleyin.
   - `komsu` sıralamasında eşit sayılı öğeleri adla ikincil sıralayın.
   - Eski katalogdaki `alt_tur`, `zaman_yonelim`, `zit_turu`, `kok_anlam_filtreli` alanlarını taşıyın ya da düşürüldüklerini `_meta`'ya yazın.
   - 7 `ayet_sayisi` farkının nedenini (NFC / anahtar değişimi) deftere bir satırla kaydedin.
3. **B-4:** Aday 119 notuna şu kaynakları ekleyin: `bulgu_allah_ekseni_dikey.json` GERÇEK_ÖRÜNTÜ ve `okuma_metni` 1:1. İki kayda O1 sonucuna işaret eden yeni bir alan yazın (eski metin korunur).
4. **B-5:** Örneklem hükümlerini satır bazında dosyaya yazın (O5/4 biçimi). `orneklem_sonucu` alanlarını betiğin ayrı bir "sonuç kaydı" adımına taşıyın, ya da `_meta`'da "elle eklendi" diye belirtin.
5. **B-6/B-7:** Müzzemmil alanına `statu: keşif / bulaşmalı` ekleyin; defter (a)'ya "Müzzemmil: dilim yoğunluğu + Poisson" ibaresini ekleyin. Keşif alanlarında `anlamli` yerine `p_kesif` gibi nötr bir ad kullanın ya da n < 5 için `olcek_yetersiz` işareti koyun.
6. **B-8:** `yaz` için silme işaretini tanımlayın (ör. `null` + `islem: 'segment_sil'`).
7. **B-12:** `sys.path.insert(0, KOK/'betikler')` kullanın; giriş dosyalarını symlink'li geçici dizin desenine taşıyın (o4/o1'deki gibi). `REPO`'yu `__file__`'dan türetin.
8. **B-9/B-10/B-11/B-13:** Defterde bir satırlık düzeltmeler:
   - kıraat maddesinin karar kaydı
   - "14" → "12"
   - 2321 / 2323
   - OLCUM_FARKLARI'na "26 (O7) + 4 (E4, md. 55k) = 30" notu
