# Denetim raporu — dilim4 (E4, E5, E6; KARARLAR_okuma_sonu.md md. 55 e–m; commit 41f772d..HEAD)

Denetlenen commit'ler: 9127fdd (55e), 10e1d3f (55f), 6f6f652 (55g), cccd0e5 (55h), f560048 (55i), c6b8813 (55j),
2983057 (55k), a57a1af (55l), 8e1513c + 7d33bb1 (E6, "md. 55m").
Yöntem: okuma_metni.json her commit çifti arasında alan alan karşılaştırıldı (/tmp/d4_omdiff.py); 55g, 55j, 55l
betikleri `git archive` ile /tmp'ye açılan önceki commit üzerinde yeniden koşuldu. Depoda hiçbir dosya değiştirilmedi.

## DOĞRULANDI

- **Kapsam:** 41f772d..HEAD aralığında `veri/` (morph.txt dahil), ONKAYIT_* / ON_KAYIT_* / esma_h14 / ek435 dosyaları ve
  `notlar/mercek_kayit.json` değişmemiş. okuma_metni.json her commit'te kompakt biçimde (separators=(',',':'), ensure_ascii=False).
- **55e κ:** `tablolar/e4_tur/` ham çıktılarından (ornek_1↔parti_02, ornek_2↔parti_07) n=40, uyum 0,675, κ=0,1875 (≈0,188).
  Karışıklık matrisi ciktilar/e4_uyum.json ile birebir aynı. Dağılım 157 öğe: meşru 138 / birleştir 16 / ayır 3 ✓.
  157 öğenin 128'inde ayet numarası olmadığı /home/claude/e4_tur/*/girdi.json'da doğrulandı (her öğede `mealler` vardı).
- **55e, 7 değişiklik:** diff tam olarak 6 kayıtta 7 parça değişikliği: 4:51 ×2, 4:55, 4:60, 4:71, 4:76, 4:94. Hepsi آمن/يؤمنون
  (IV. bab) karşılığı, Arapçaya sadık. Ret sayımları (emin değil 1, yinelenen 3, örtüşme 1, Claude çıkardı 11) teker teker
  yeniden sayıldı. Çıkarılan 11 öneri (4:162 ×2, 4:57, 4:101, 4:60 hakem, 4:56, 4:71 ihtiyat, 4:84, 4:105, 4:116, 4:42) gerekçeyle uyumlu.
- **55f κ:** n=38, uyum 0,9737, κ=0,6545 ✓; tek fark ayır→meşru (E4B-028) ✓. Dağılım 115/10/3 ✓. 10 değişiklik (9 kayıt):
  4:92, 4:73, 4:71, 4:84, 14:4, 4:57, 4:65, 2:256, 24:2 ×2. Defterdeki listeyle birebir; hepsi Arapçayla tutarlı
  (يصدقوا 'sadaka olarak bırak-', فأفوز 'ulaş-', حذركم, حرض المؤمنين, رسول, يؤمنون, وليشهد).
- **55g yeniden üretim:** 10e1d3f üzerinde `e4c_yayilim.py --uygula` çıktısı 6f6f652'deki okuma_metni.json ve e4c_gunluk.json ile
  bayt bayt aynı. Sayılar: inan 308, tanık 42, alıkoy 8, vahyolun 5 = 363 biçim, 313 kayıt ✓; atlanan inan 35, alıkoy 45 ✓.
  Çekim tablosu: inan 88, tanık 19, alıkoy 27, vahyolun 3 biçim ✓. Yalnız `meal` alanı değişmiş (313 kayıt).
  Sözcük düzeyindeki her değişiklik tablodaki bir (biçim → karşılık) çiftine denk geliyor; lemma koşulu dışında değişen bir şey yok.
  Yayılımdan sonra korpusta tabloda olmayan inan/tanık/alıkoy/vahyolun biçimi kalmamış; kalanlar tam olarak atlanan 35 + 45.
  alıkoy 8 kaydın 8'i de نهي (79:40, 3:110, 22:41, 29:45, 31:17, 9:67, 9:71, 9:112); vahyolun 5 kaydın 5'i de وحي ✓.
- **55h:** yalnız defter (cccd0e5) — meal değişmemiş ✓.
- **55i:** `belirsiz_sahis_tevellev.json` 14 yer, 3MP 11 / 2MP 3 ✓. morph'tan bağımsız tarama 16 'تولوا' buldu; fazla gelen
  2:177 ve 21:57 'en' (أن), şart 'in' değil; dışarıda kalmaları doğru.
- **55j yeniden üretim:** 6f6f652 üzerinde betik çıktısı c6b8813 ile bayt bayt aynı; 151 + 828 + 9 = 988 ✓. Değişiklik JSON
  anahtarlarına dokunmamış; Arapça alanlarda (ar) değişiklik yok.
- **55k:** 61 ayet listesi morph'tan yeniden kuruldu (ikil etiketli 527 token, 197 ayet; mealinde 'iki' geçmeyen 61 ayet) ✓.
  Değişen 37 ayetin 37'si de bu listede; geriye 24 ayet kalıyor = dokunulmayan 22 + 4:171, 5:77 ✓.
  37 ayet tek tek Arapça ve ikil etiketleriyle karşılaştırıldı: her değişiklik gerçekten ikil bir tokene (هما/كما/-ا/-ان, 3MD/2D…)
  karşılık geliyor; gönderge doğru (Âdem–eşi, Mûsâ–Hârûn, Mûsâ–kul, Dâvûd–Süleymân, gökler–yer, iki deniz, cin–ins, ana-baba, sığır–koyun).
  Dokunulmayan 22 ayetin gerekçesi tutuyor: ikil, aynı ayette adıyla anılmış ('sen ve eşin', 'Mûsâ ve kardeşi', 'Safâ ile Merve',
  'ana baba', 'zindan arkadaşlarım', 'yer ve dağlar', 'sen ve Rabbin') ya da önceki ayetten belli (18:62, 20:44, 25:36, 26:16).
- **55k morph_duzeltme:** 4 yeni kaydın token adresleri (4:171:4:1/2, 5:77:5:1/2), `bicim` ve `etiket` alanları morph.txt ile birebir.
  `cikar` her etikette tek kez geçiyor: '|2D|' fiil etiketinde (LEM içinde eşleşme yok); '|2D' PRON|SUFF|2D sonunda.
  Sonuç 'IMPF|…|2MP|MOOD:JUS' ve 'PRON|SUFF|2MP'. Dosyadaki 30 kaydın 30'unda da etiket eşleşiyor ve cikar tek.
  Dilbilgisi: تَغْلُوا۟ (vav + sessiz elif) çoğul, ayrıca دينكم çoğul → 2MP düzeltmesi doğru.
- **55l (E5):** `e5_aralik_indeks.py` /tmp kopyada yeniden koşuldu; çıktı depodakiyle bayt bayt aynı (24 aralık, 58 ayet; hepsi
  sûre anahtarının hemen altında, sûre 2–8) ✓. Doğrulanan ESKI_KATMANLAR iddiaları:
  - `_eski_ozet` sûre 2–8, aralık anahtarlı ✓
  - `_bilanco_sure` + `_kapanis_notu` sûre 2–8 ve 33–114 ✓
  - sûre 8 `_kapanis` alanları (kelime, ayet, eksen, allah_sessizligi, esma, soz_edimi …) ✓
  - `_mercek_atlama_notu` 21–32 ✓; `_makro_*` yalnız 27 ✓
  - `_sikistirilmis_eski` okuma_metni.json'da yok ✓
- **E6:** `bash sunum/yasakli_sina.sh` (/tmp'den çağrıldı; depo köküne geçiyor) → "olumlu satır 19, isabetli satır 19, olumsuz 0 —
  tamam". Argümansız `yasakli.sh` artık exit 2 ile hata veriyor; eski sürüm argümansız koşunca stdin bekleyip asılı kalıyordu
  (sınamada zaman aşımı). Eski betik 'adım adım' satırını yakalıyordu, yeni betik yakalamıyor. Bu deyim 7:182 / 68:44'teki
  'nestedricuhum' karşılığı; izin gerekçeli.

## BULGULAR

### Yüksek

1. **55g — Türkçe ek uyumu hataları, 12 kayıtta 13 yer (HEAD'de duruyor).** Yayılım sözcüğü değiştirdi ama arkasından gelen
   'da/de' ve 'mı/mi' eklerini kalın ünlüde bıraktı:
   - 10:40 'iman eden da var, iman etmeyen da'
   - 11:53 'iman edecek da değiliz'
   - 16:72 'iman edip da'
   - 21:30 'iman etmeyecekler mı'
   - 28:44 'şahitlerden da'
   - 2:260 'İman etmedin mı'
   - 2:282 'şahit da'
   - 2:285 'iman edenler da'
   - 2:75 'iman edeceklerini mı'
   - 43:19 'şahit mı'
   - 47:3 'iman edenlerin da'
   - 66:11 'iman edenlere da'

   Defterdeki "Kuru çalıştırma örneklemi (38 kayıt) Claude okudu, çekim hatası yok" ifadesi bu hataları kapsamıyor.
   Kuru çalıştırma çıktısı (`ciktilar/e4c_kuru.json`) depoda olmadığı için iddia denetlenemiyor. 40'lık rastgele örneklemde
   (seed 20261206) 3 hata çıktı: 28:44, 2:282, 16:72. Tam tarama ek-uyum regex'iyle yapıldı.

2. **55j — "Yalnız transliterasyon" ifadesi kayıtların geriye dönük yeniden yazılmasını örtüyor.** Betik dosyanın tamamında ham
   regex çalıştırıyor. 988 değişikliğin dağılımı:

   | Yer | Değişiklik |
   |---|---|
   | mercek ◇ satırları | 543 |
   | mercek'in öbür satırları (A3 alıntıları, ◈) | 20 |
   | `_bilanco` / ariza kayıt listeleri (94 kayıt) | 395 |
   | `not_` | 28 |
   | `_kapanis_notu` | 2 |

   Ariza (denetim kaydı) metinleri, kural 2'ye ("kayıtlar geriye dönük yeniden yazılmaz") karşın yeniden yazılmış. Daha ağırı:
   R2 tutarsızlığını belgeleyen kayıtların kanıtı silinmiş (HEAD'de):
   - "R2: 'mine'llâh' / 'mine'l-', 'fe-inne'llâhe' / 'inne'llezîne'" (önceki: 'mina'llâh' / 'mine'l-', 'fe-inna'llâhe' / 'inne'llezî…')
   - "çıpa 4:48 'inne'llâhe' (◇ 'inne'llâhe')" — artık anlamsız
   - "(R2) … nasb lafız 'llâhe' / 'llâhe' tek biçim" — anlamsız
   - "'rabbehû … 'llâhe' / 've'ttequ'llâhe'" — tutarsızlık örneği kendi kendini silmiş

   Ölçüm kayıtlarında da alıntılanan dizgiler değişmiş ("harekesiz 'inna'llâhe kâne' 22 ayet" vb.).

3. **E6 için karar kaydı yok.** 8e1513c ve 7d33bb1 "md. 55m"ye atıf yapıyor, ama KARARLAR_okuma_sonu.md 883. satırda (55l) bitiyor;
   55m maddesi yok, kullanıcı sözü kayıtlı değil. TAM_OKUMA_SONU_LISTESI'nde E6 TAMAM işaretli değil. E6'nın üçüncü kalemi
   ('yasaklı sözcük taşıyan emsal alıntıları — bekleyen_ariza_8_b25') ele alınmamış görünüyor.

### Orta

4. **55k — 20:123'te anlam öğesi düştü.** اهبطا منها جميعا: 'Hepiniz oradan inin' → 'İkiniz oradan inin'. İkil geri geldi ama
   جميعًا ('hep birlikte') artık karşılıksız. Kural 5'e göre eksiltme sayılır.
5. **55g — lemma koşulunda boşluk; atlanan 35'in bir kısmı aslında أمن.** `KOSUL['inan']` yalnız IV. bab fiili ve LEM مُؤْمِن sayıyor;
   مُؤْمِنَة (FP) ve إيمان sayılmıyor. Bu yüzden şu kayıtlarda 'inanan' biçimi kaldı:
   - 'inanan erkekler ve inanan kadınlar' türü: 47:19, 48:5, 48:25, 57:12, 60:10, 60:12, 66:5, 71:28, 85:10, 5:5
   - 3:86 ve 3:90 'İnandıktan' (إيمانهم)

   Korpusta 'iman eden' / 'inanan' tutarsızlığı sürüyor. Defter atlananları "lemma koşulu tutmadı" diye anıyor ve bunların
   bir kısmının أمن olduğunu söylemiyor. (Öteki atlananlar يقن ve 43:24 كافرون; doğru atlanmış.)
6. **E5 — ESKI_KATMANLAR.md §4 yanlış.** "`_sikistirilmis_eski` … yalnız eski iskele betiklerinde adı geçer; `_eski_ozet`'e taşınmıştır"
   deniyor. Oysa `notlar/mercek_kayit.json` içinde canlı bir katman olarak duruyor: sûre 2–8'de 293 not
   (2:115, 3:48, 4:15, 5:28, 6:21, 7:34, 8:32). 318 blok betiği (`betikler/blok_*.py`) bunu
   `MK[...].setdefault('_sikistirilmis_eski', …)` ile yazıyor. Dizin en büyük eski katmanı yanlış tanımlıyor.
7. **E5 — "Sûre 9–25: yalnız `_kapanis`" yanlış.** `_kapanis` yalnız sûre 9–22 ve 25'te var. Sûre 23 ve 24'te hiçbir kapanış anahtarı
   yok (yalnız `_makro`, `_mercek_atlama_notu`, 24'te ayrıca `_blok_bolme_notu`). Aynı ifade defterde (55l) de geçiyor.
8. **Yeniden koşulabilirlik (kural 6):**
   - `e4_tur_birlestir.py` ve `e4b_tur_birlestir.py` girdiyi sabit `/home/claude/e4_tur` ve `/home/claude/e4b_tur` yollarından okuyor;
     `girdi.json`, `KAYNAK.txt` ve `yaz.py` depoda değil.
   - `e4b_tur_girdi.py` de oraya yazıyor.
   - İlk turun girdi üreticisi (55e'de kesiğe yol açan 160 karakter betiği) depoda hiç yok; hata kaynağı denetlenemiyor.
   - `e4e_ikil.py` ve `e5_aralik_indeks.py` göreli yol kullanıyor (depo kökünden koşulmalı).
   - `morph_duzeltme.json`'a eklenen 4 kayıt elle girilmiş; dosyanın üreticisi `betikler/o7_morph_duzeltme.py` yeniden koşulursa
     bu kayıtlar silinir. `_meta.karar` hâlâ "md. 54k".
9. **55k — 61 / 22 listesi kayıtsız.** `tablolar/e4e_ikil_kararlari.json` yalnız değişen 37 ayeti tutuyor. Okunan 61 ayetin ve
   dokunulmayan 22'nin listesiyle gerekçesi hiçbir dosyada yok. Bu rapordaki liste morph'tan yeniden kuruldu:
   2:35, 2:125, 2:158, 4:12, 5:24, 7:19, 7:27, 10:87, 12:41, 17:24, 18:62, 18:80, 20:42, 20:44, 24:2, 25:36, 26:16, 29:8, 31:15,
   46:17, 58:3, 69:14.

### Düşük

10. **55e / 55f — uyum ölçümü kabul edilen değişiklikleri pek kapsamıyor.**
    - 55e'de uygulanan 7 inan→iman değişikliği E4-015, 125, 126, 131, 133 ve 135'ten geliyor. Bunların asıl konusu başkaydı
      (söz dizimi öne alma, 've' karşılıksız …). Bu maddelerden parti_07'de olan beşinde ikinci kodlayıcı 'meşru' dedi.
      Değişiklikler E2 ile uyumlu, ama maddelerin yanıtı değil. Nasılsa 55g yayılımı da kapsayacaktı.
    - 55f'de κ örnekleminde kabul edilen 10 değişiklikten yalnız E4B-027 (4:92) var; birleştir kararları hiç ölçülmedi.
11. **55e / 55f — çelişkili gerekçe.** 55e'de 4:84 'Mü'minleri' "E2 ile çelişen" diye (betik yorumu) ve 4:71 'ihtiyat tedbiri'
    reddedildi. 55f'de aynı iki öneri kabul edildi; tutum değişikliği defterde açıklanmamış.
12. **55k — küçük Türkçe ve tutarlılık sorunları.**
    - 5:38 'Hırsız erkek ve hırsız kadının, … ikisinin ellerini kesin': çift tamlayan, ilk 'kadının' artık asılı kalıyor.
    - 28:35 dördüncü ikil (اتبعكما) 'size uyanlar' olarak kalmış.
    - Ölçüt tam tutarlı değil: 5:38 adıyla anılmış ikil olduğu hâlde değiştirildi; eşdeğer 24:2 ve 17:24 değiştirilmedi.
13. **55j — betik R2 önceki biçim kalıntısını ölçmüyor.** Örneğin 'mina'l-' (13 yer) de 'mine'l-' oldu. Kararla uyumlu, ancak
    günlükte yalnız toplam sayılar var; yer listesi yok.
14. **E6 test sınaması** yalnız OLUMSUZ satırı ekliyor; argümansız çağrının exit 2 verdiğini sınayan bir test eklenmemiş.

## ÖNERİ (uygulama yok)

- **(1)** 13 ek uyumu hatası için ayrı bir düzeltme maddesi açılmalı ('iman eden de', 'şahit mi' …). Yayılım betiğine ek uyumu
  denetimi eklenmeli (sonraki sözcük da/de/mı/mi/mu/mü ise uyumla). Defterdeki "çekim hatası yok" cümlesine düzeltme notu düşülmeli
  (yeni madde olarak; eskisi yeniden yazılmadan).
- **(2)** 55j için ariza / not_ / _kapanis_notu / A3 alanlarındaki 445 değişiklik geri alınmalı ya da en azından R2 tutarsızlığını
  belgeleyen kayıtlar (R2 listesi, 4:48 çıpa, nasb lafız, 'rabbehû … 'llâhe') eski metne döndürülmeli. Bu karar kullanıcıya
  sorulmalı. Betik yalnız ◇ satırlarıyla sınırlanmalı ve günlüğe yer listesi yazılmalı.
- **(3)** E6 için KARARLAR'a 55m maddesi kullanıcı sözüyle eklenmeli (ya da yapılan değişikliğin onaylanmadığı kaydedilmeli).
  'bekleyen_ariza_8_b25' kalemi açık olarak işaretlenmeli.
- **(4)** 20:123 'İkiniz hep birlikte oradan inin' gibi جميعا karşılığı geri getirilmeli. 5:38 'Hırsız erkek ve hırsız kadın —'
  biçiminde tamlayan düzeltilmeli. 28:35 'size uyanlar' → 'ikinize uyanlar' değerlendirilmeli.
- **(5)** 55g koşulu LEM مُؤْمِنَة ve إيمان (VF:4 VN) için genişletilmeli. Atlanan 12 أمن kaydı ayrı karar konusu yapılmalı; defterde
  "atlanan 35'in 12'si أمن (lemma kapsamı dışı)" diye not düşülmeli.
- **(6)** ESKI_KATMANLAR.md §3–4 düzeltilmeli: `_sikistirilmis_eski` mercek_kayit.json'da sûre 2–8'de 293 not; sûre 23–24'te kapanış
  anahtarı yok.
- **(7)** Ajan turlarının girdi dosyaları (`girdi.json`, `KAYNAK.txt`) ve ilk tur girdi üreticisi depoya alınmalı; sabit yollar
  KOK'a göre olmalı. Eklenen 4 morph kaydı `o7_morph_duzeltme.py`'nin kaynak listesine taşınmalı. 61 / 22 ikil listesi gerekçeleriyle
  bir tabloya yazılmalı.
