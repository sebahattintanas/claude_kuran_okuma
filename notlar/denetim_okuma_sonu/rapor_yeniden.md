# Bağımsız denetim — denetim sonrası düzeltmeler (yeniden denetim), 2026-12-06

Kapsam: `git log 0b00341..HEAD` (a3df25d, 0b6af92, cc636bb, efe83c3) ve 0b00341'in kendisi (md. 55m geç kaydı);
defter `notlar/KARARLAR_okuma_sonu.md` md. 55m, 55n, 55o. Depoda hiçbir dosya değiştirilmedi, commit atılmadı.
Bütün yeniden koşumlar `/tmp/den/kl` (depo klonu) içinde, ilgili commit'in bir öncesine dönülerek yapıldı.
Depo `git status` denetimden sonra temiz.

---

## DOĞRULANDI

### md. 55m (geç kayıt, 0b00341)
- Defter farkı yalnız ekleme (6 satır). Liste E6'ya "TAMAM (md. 55m)" ön eki geldi; eski metin duruyor.
- Anlatılan değişiklikler 8e1513c ve 7d33bb1 ile birebir tutuyor:
  - `IKI` kümesine 'adım adım' eklendi.
  - `yasakli_test.txt`'e `OLUMSUZ adım adım ilerledi` satırı eklendi.
  - `yasakli.sh` argümansız çağrıda exit 2 veriyor.
  - `yasakli_sina.sh` depo köküne geçiyor.
- Klonda sınama koşuldu: "olumlu 19, isabetli 19, olumsuz 0". Argümansız `yasakli.sh` çağrısı exit 2 verdi.
- Kullanıcının "B" sözü git'te doğrulanamaz; kaydın kendisi sonradan yazıldığını açıkça söylüyor.

### (1) md. 55n — `betikler/e_geri_al_disi_romb.py`
- **Bağımsız karşılaştırma.** `okuma_metni.json`'u a3df25d~1 ile a3df25d arasında alan alan (129.029 yaprak) kendi betiğimle karşılaştırdım:
  - Anahtar kümesi aynı.
  - Değişen alan 472, değişen satır 481. Hepsi de3d36a, 1d0fad1 ya da c6b8813'ün dokunduğu alanlarda.
  - Değişen her satır için zincir sınaması yaptım: B'deki satıra üç commit'in o satırdaki değişikliklerini sırayla uygulayınca A'daki satır çıkıyor. 481/481 tuttu, hata 0.
  - Bu sınama şunu da gösteriyor: arada başka bir commit'in (E2, E4, 55g, 55k meal ya da not değişikliği) aynı satıra yaptığı değişiklik bozulmadı. Öyle olsaydı zincir kırılırdı.
- **Sayılar.**
  - 484 = 481 + 3. Üç satır (2:26-29 ariza 13, 3:57-63 ariza 17 ve 22) hem de3d36a hem c6b8813 tarafından değiştirilmişti. Günlükte iki kez, net farkta bir kez sayılıyorlar; üçü de E1 öncesi hâline tam döndü.
  - Dağılım R2 341, E1/2 25, E1 thumme 118. Günlük ve defter birbiriyle tutuyor.
  - 342 ◇ satırı = 195 (c6b8813) + 81 (1d0fad1) + 66 (de3d36a). Bu sayı commit başına satır olayı sayıyor: 5 ◇ satırı (39:7, 54:43, 58:12, 59:16, 62:11) hem 1d0fad1 hem c6b8813'te geçiyor, B'de son (c6b8813) biçimleriyle duruyor.
- **◇ ve ◇ dışı satırlar.**
  - ◇ satırlarında eski biçim (thumm…, mina', inna', 'llâha) 0.
  - ◇ dışında yeni biçimi kalan, eski biçimi olmayan satır 0.
  - Silinen kanıt geri geldi: "çıpa 4:48 'inne'llâhe' (◇ 'inna'llâhe')" ve "R2: 'mina'llâh' / 'mine'l-', 'fe-inna'llâhe' …".
- **Yeniden koşum.** Betik klonda a3df25d~1 üzerinde `--yaz` ile koşuldu. `okuma_metni.json` ve `ciktilar/e_geri_al_gunluk.json` commit'tekilerle bayt bayt aynı (484 342 0).

### (2) md. 55o meal (0b6af92)
- a3df25d ile HEAD arasında `okuma_metni.json`'da yalnız 16 `meal` alanı değişti. Kompakt biçim korunuyor.
- Betik klonda a3df25d üzerinde koşuldu. Okuma metni ve `tablolar/e_denetim_meal.json` bayt bayt aynı.
- **Arapçayla tek tek karşılaştırma** (`veri/kuran_veri.json`): 16'sının hepsi doğru, anlam kayması ya da ekleme yok.
  - 12 ek uyumu ayeti (10:40'ta iki yer, toplam 13): 'de/mi' doğru.
  - 7:30 فريقا هدى → 'Bir bölüğü' (belirtme hâli). İkinci yarıdaki 'bir bölüğe' (حق عليهم) yönelme hâliyle doğru kalıyor.
  - 5:38: konu öbeği + fe yapısı 'Hırsız erkek ve hırsız kadın: … ikisinin ellerini kesin' biçiminde. Asılı tamlayan giderildi.
  - 20:123 اهبطا … جميعا → 'İkiniz birlikte'. جميعا karşılığı geri geldi; dilim 4 bulgu 4 kapandı.
  - 28:35 اتبعكما → 'ikinize uyanlar'.
- 55g'nin getirdiği bütün yeni sözcük biçimlerini (141 biçim; 'edenlerseniz', 'etmeyecekler', 'şahitsiniz' …) tek tek gözden geçirdim. Sözcük içi ünlü uyumu hatası yok.

### (3) gloss2_v2 (cc636bb)
- `gloss2.json` ile `gloss2_v2.json` aynı ayet anahtarlarını taşıyor; token sayısı ve konum / kök / lemma değişmemiş.
- Fark tam 17 token ve yalnız 5 lemmada: عام 9, فَتِيل 3, بَهِيمَة 3, جِبْت 1, يَتَمَطَّى 1.
- `gloss2.json` cc636bb~1'den beri değişmedi. `gloss2_v2.json` indent=1.
- `kok_lemma_turkce.json`:
  - Anahtar kümesi aynı. Değişen yalnız `_meta` (yeni `ek_55o` alanı) ve 5 kayıt.
  - 5 kayıtta yalnız `karsilik2` ve `karsilik2_neden` eklendi. Bütün kayıtlarda eski `karsilik` aynen duruyor.
- 5 lemma eksiksiz: kaynağı `kok_tek_lemma` olan 724 kayıttan, kök metni 051d40f'ten sonra değişen tam bu 5'i.
- `karsilik2` değerleri güncel `kok_turkce.json` metniyle tutarlı.
- `o10_gloss2_v2.py` klonda yeniden koşuldu: `gloss2_v2.json` bayt bayt aynı, sınamalar geçti.

### (4) Belge ve tablo değişiklikleri (efe83c3)
- **`rab_gonderge.json`.**
  - Yalnız ekleme: 6:76:9, 6:77:7, 6:78:7'ye `gonderge2: iddia`, `_meta.ek_55o`. Eski `gonderge: allah` korunuyor.
  - Morph'ta üçü de 'hâzâ rabbî'deki رَبّ. 6:77:14 ('lein lem yehdinî rabbî') doğru olarak dokunulmadı.
  - "8 → 11": `tartismali` 2 dışarıda sayılınca tutuyor (sahte_rab 4 + efendi 3 + iddia 1 = 8; +3 = 11).
- **`mecrur_ilgi_aktoru.json`.** Yalnız `_meta.denetim_55o` eklendi; `orneklem` (~%13) yerinde. Sayılar dilim 3 bulgu 2 ile aynı.
- **`esma_kural_onay.json`.** `kapsam_ek_55o` eklendi (22:78:42, 22:78:44). `esma_el.py` 2313–2314'te aynı kural notu var; 50g kaydı duruyor.
- **Aday 119.** `K_enfal[10]`, no 119'a `O1_kaynak_duzeltme_55o` eklendi; `O1_kapanis_2026_12_06` duruyor.
- **`o6_cipa_ozet.json`.** `denetim_55o` eklendi, `kayit_yok_ayet: 2321` duruyor. Sayının kendisi için düşük bulgu 3'e bakın.
- **Belgeler.**
  - `TAM_OKUMA_SONU_LISTESI` K1: '90 satır (denetimde 88 yazılıydı)'. `grep -c "onaya açık" esma_el.py` = 90.
  - `OLCUM_FARKLARI`: '26 kayıt; md. 55k ile 30'. `morph_duzeltme.json` 30 kayıt.
- **`ESKI_KATMANLAR.md`.**
  - §3 'Sûre 9–22 ve 25' doğru: `_kapanis` 9–22 ve 25'te var; 23 ve 24'te kapanış anahtarı yok, 24'te `_blok_bolme_notu` var.
  - §4: `mercek_kayit.json`'da `_sikistirilmis_eski` 293 öge, doğru.
- **Defter.** 0b00341..HEAD aralığında `KARARLAR_okuma_sonu.md` farkı yalnız ekleme; silinen satır 0.
- **`e4e_ikil_tarama.json`.** 61 = 37 + 22 + 2, kesişim yok.
  - `degisen_37`, `e4e_ikil_kararlari.json`'daki 37 ayetle aynı küme.
  - Ölçütü 2983057~1 okuma metni ve `veri/morph.txt` üzerinde bağımsız kurdum: fiil ya da PRON ikil etiketi taşıyan ve mealinde 'iki…' geçmeyen ayetler. Ortaya çıkan 61 ayet, tablodaki 61'le birebir aynı.
- Dokunulan bütün JSON tabloları indent=1. Hiçbir dondurulmuş dosyaya ya da `veri/morph.txt`'ye dokunulmadı.

### (5) Araçlar
- **`boyut_denetim.py`.**
  - Klonda 55 MiB'lik `büyük.bin` ile denendi: yeni sürüm "55.0 MiB büyük.bin", exit 1; eski sürüm exit 0 (dosyayı atlıyordu).
  - HEAD'de exit 0. `okuma_metni.json` 41.121.038 bayt = 39,2 MiB.
- **`o7_morph_duzeltme.py`.** Klonda koşuldu: 30 kayıt, `morph_duzeltme.json` bayt bayt aynı.
- **`o5_nakarat_adaylar.py`.** `/tmp` cwd'de (calisma'daki `morph.txt` ve `esma_listesi.json` kopyalarıyla) koşuldu. Çıktı bayt bayt aynı.
  - `betikler/esma_el.py` ve `esma_suzgec.py`, calisma kopyalarıyla birebir.
  - `/home/claude/calisma/morph.txt` = `veri/morph.txt`.
- **Birleştirme betikleri.**
  - Dördü (`o9`, `e2`, `e4`, `e4b_tur_birlestir.py`) klonda, ait oldukları tur commit'inin bir öncesinde (051d40f~1, 84e9ba0~1, 9127fdd~1, 10e1d3f~1) HEAD sürümüyle koşuldu; `TUR_DIZIN` aynanın /tmp kopyasını gösterdi. e2 `--uygula` ile koşuldu.
  - Bütün çıktılar commit'tekilerle bayt bayt aynı: `kok_lemma_turkce.json`, `o9_kok_eksik_oneri.json`, `o9_uyum.json`, `*_meal_kararlari.json`, `*_uyum.json`, `e2_gunluk.json`, ham parti kopyaları, `TALIMAT.md` ve e2'de `okuma_metni.json`.
- **Girdi betikleri** (`o9`, `e2`, `e4b_tur_girdi.py`) aynı commit'lerde `TUR_DIZIN=/tmp/...` ile koşuldu:
  - e2 ve e4b'de bütün dosyalar aynayla bayt bayt aynı.
  - o9'da 28 `girdi.json` içerik olarak aynı, bayt olarak değil (bkz. düşük bulgu 4).
- **Aynalar.** `diff -rq /home/claude/{o9,e2,e4,e4b}_tur tablolar/*_tur/kaynak` dördünde de fark yok.

### (6) Önceki bulguların durumu — kapananlar
- Dilim 1 D1 (orta, boyut): kapandı.
- Dilim 2 B-1 (orta, 6:76-78): kapandı. B-4 (orta, O1 kaynağı): kapandı.
- Dilim 3 bulgu 1 (orta, gloss2): gloss2_v2 ile kapandı. Bulgu 2 (orta, O11 gürültü): `_meta`'ya kayıtla kapandı. Bulgu 5 (7:30): kapandı.
- Dilim 4:
  - Kapandı: 1 (yüksek, ek uyumu), 2 (yüksek, R2/E1 kapsamı → 55n), 3 (yüksek, 55m kaydı), 4 (orta, 20:123), 6 ve 7 (orta, ESKI_KATMANLAR), 9 (orta, 61/22 listesi).
  - Bulgu 8 (orta, yeniden koşulabilirlik): büyük ölçüde kapandı (kalanlar düşük bulgu 5'te). İlk E4 girdi üreticisinin kaybı defterde kayıtlı.
  - Düşük 12 (5:38, 28:35): kapandı.

---

## BULGULAR

### Yüksek
Yok.

### Orta

1. **Dilim 3 bulgu 4 (E2 κ'sı yalnız karar etiketinin uyumu) hâlâ açık ve "bilerek açık" listesinde değil.**
   Defterde 55c'deki "Uyum (n=49): %91,8, κ = 0,827" (satır 835) aynen duruyor. İki ajanın da 'birleştir' dediği 12 ögede meal değişikliği ortaklığının ≈ 0,44 (Jaccard) olduğu hiçbir yerde not edilmemiş: md. 55o'da yok, `ciktilar/e2_uyum.json`'da yok. Okur κ'yı meal değişikliklerinin güvenilirliği sanabilir. Karar gerektirmiyor; belge notu yeter.

### Düşük

1. **Korpusta bir ünlü uyumu hatası kaldı (kalın ünlü + 'de'): 26:123 "Âd de elçileri yalanladı."**
   Doğrusu "Âd da" (عاد, kalın â). 55g'den önce de böyleydi; 55o'nun değişikliği değil.
   55o taraması yalnız "ince sözcük + da/mı/mısın/mıdır/mısınız" yönüne bakıyor. Ters yönü (kalın + de/mi/…) ve yuvarlaklık uyumunu (mu/mü) taramıyor; defterdeki "kalan 0" yalnız o yön için doğru.
   Benim taramam iki yönü ve yuvarlaklığı kapsadı (kalıp: sözcük + boşluk + de/da/te/ta/mi/mı/mu/mü ve çekimli soru ekleri).
   - Ham isabet 20 biçim. Elde ayıkladıklarım: 'de ki' buyruğu (6:54, 3:20, 3:61, 10:41, 27:92, 48:16, 20:114, 43:89), 'ta kendisi' belirteci, ve ön sesi ince olan 'Rab mi' (6:164) ile 'helâk mi' (7:155).
   - Tek gerçek hata 26:123.
2. **`ESKI_KATMANLAR.md` §3 ve §4 yerinde yeniden yazıldı.**
   - §4 eski ifadenin yanlış olduğunu metin içinde söylüyor. §3 ise eski "Sûre 9–25" ifadesini anmıyor, yalnız "(Denetim düzeltmesi, md. 55o.)" diyor.
   - Dosya bir dizin belgesi, karar kaydı değil; karar bu düzeltmeyi açıkça istiyor. Kural ihlali sayılmaz.
   - Defterde md. 55l'nin "sûre 9–25'te kapanış yalnız `_kapanis`'ta" ve "`_sikistirilmis_eski` okuma metninde yok (eski iskele betikleri)" cümleleri yerinde duruyor. 55o'nun "Sayı düzeltmeleri" listesi 54h ve 55g'yi anıyor, 55l'nin bu iki cümlesini anmıyor; düzeltmeyi yalnız ESKI_KATMANLAR maddesinden çıkarmak gerekiyor.
3. **`o6_cipa_ozet.json` `denetim_55o` notu sayıyı yanlış düzeltiyor.**
   91ce19e'deki `okuma_metni.json`'da 6.232 tek ayet kaydı var; `cipa` alanı olmayan tek ayet kaydı 2.321, yani özet doğruydu. Dilim 2'nin 2.323'ü iki aralık kaydını da (`2:11-12`, `2:19-20`; ikisinde de `cipa` yok) sayıyor. Not "ayet 2323" diyerek birim farkını hata gibi kaydediyor.
4. **`o9_tur_girdi.py` bayt düzeyinde belirlenimci değil.**
   Yeniden üretilen 28 `girdi.json` içerik olarak aynayla aynı, ama 28'i de bayt olarak farklı. Örneğin `parti_01` satır 63: 'آتَى' / 'أَتَى' sırası. Lemma sayaçlarındaki eşit sayılı anahtarların sırası koşudan koşuya değişiyor (dilim 2 B-2'deki set sırası sorununun eşi). Birleştirme sonuçlarını etkilemez.
5. **Yeniden koşulabilirlikte kalan küçük sınırlar.**
   - (a) Girdi betiklerinde `os.makedirs(base, …)` çağrısı eklenen yorumun içine düştü: `e2_tur_girdi.py:51`, `e4b_tur_girdi.py:31`, `o9_tur_girdi.py:44`, yorum sonu "…; os.makedirs(base, exist_ok=True)". İşlev bozulmuyor, çünkü parti ve örnek dizinleri `os.makedirs(d)` ile özyinelemeli kuruluyor. Ama satır yanıltıcı.
   - (b) Girdi betikleri varsayılan olarak depo kardeşi `/home/claude/*_tur`'a yazıyor, birleştirme betikleri depo içi aynadan okuyor. `TUR_DIZIN` verilmezse yeni bir tur zinciri kendiliğinden kopuyor. Bu tasarım defterde yazılı.
   - (c) `o9_tur_birlestir.py` HEAD'de ikinci kez koşulunca hâlâ `AssertionError: أبو|أَبَوان` veriyor (dilim 3 bulgu 9 açık). Assert'i aşan bir koşum, betik `karsilik2` bilmediği için 55o'nun 5 `karsilik2`'sini yazmayabilir.
   - (d) `e4e_ikil.py`, `e5_aralik_indeks.py`, `e_geri_al_disi_romb.py` ve `e_denetim_meal.py` göreli yol kullanıyor, depo kökünden koşulmalı. `o5` cwd koşulu da sürüyor (betik docstring'inde yazılı).
6. **Bayat sayı.** `TAM_OKUMA_SONU_LISTESI.md:86` O7 maddesi hâlâ "`morph_duzeltme.json` (26)" diyor. Dilim 2 B-13'ün bu yarısı kapanmadı; `OLCUM_FARKLARI` düzeltildi.
7. **`e_geri_al_disi_romb.py` ◈ satırlarını da geri aldı (bilgi).** Geri alınan 484 satırın 71'i `mercek` alanındaki ◈A/◈B/◈D/◈K ölçüm satırları. Karar "yalnız ◇ satırında kalır" dediği için bu karara uygun. Defter ◈'yi ayrıca anmıyor ("ölçüm" başlığı altında sayılmış gibi).
8. **Eşik payı (bilgi).** `okuma_metni.json` 39,2 MiB, `boyut_denetim` uyarı eşiği 40 MiB. Kalan pay ~0,8 MiB.

### Hâlâ açık (önceki raporlardan; bilerek açık bırakılanlar dahil)
- **Bilerek açık:**
  - Dilim 3/3: E2'de meal görülmeden kararlanan 40 öge.
  - Dilim 4/5: مؤمنة / إيمان yayılımı. 55o'da "atlanan 35'in 12'si" diye sayısı düzeltildi; karar bekliyor.
  - Dilim 2 B-2 / B-3: `varlik_katalog2`.
  - Dilim 2 B-7: keşif alanlarında `anlamli: true`.
- **Açık ve bilerek açık listesinde olmayan:**
  - Dilim 3/4 (yukarıda orta bulgu 1).
  - Düşükler: dilim 2 B-5, B-6, B-8, B-9, B-11 (bkz. düşük bulgu 3), B-12 (çoğunlukla kapandı, cwd koşulu sürüyor), B-13 (yarısı).
  - Dilim 3: 6, 7, 8, 9, 10, 11 (gloss2'yi okuyan tüketici hâlâ yok).
  - Dilim 4: 10, 11, 13, 14 ve 12'nin ölçüt tutarsızlığı. Sonuncusu `e4e_ikil_tarama.json` `denetim_notu`'nda kayıtlı; ayrıca 55:6 'Yıldız ve ağaç, ikisi de' adıyla anılmış ikilde de değiştirildi.

---

## ÖNERİ (uygulama yok)
1. 55c κ'sının yanına, ya da `ciktilar/e2_uyum.json`'a, "içerik uyumu (ortak birleştirmelerde meal değişikliği Jaccard ≈ 0,44)" notu eklenmeli.
2. 26:123 'Âd de' → 'Âd da'. Ünlü uyumu taraması iki yöne (kalın + de/mi) ve yuvarlaklığa (mu/mü) genişletilip `e_denetim_meal.py`'ye ya da ayrı bir sınamaya bağlanmalı. Buyruk 'de ki' ve 'ta' belirteci için istisna gerekir.
3. `o6_cipa_ozet.json` notu: "tek ayet kaydı 2321 (doğru); aralık kayıtları (2:11-12, 2:19-20) ile 2323" diye ek alan.
4. Üç girdi betiğinde yorum içine düşen `os.makedirs(base, …)` ayrı satıra alınmalı. o9 girdi sayaçlarında eşit sayılar için anahtar ikincil sıralanmalı.
5. Liste O7 maddesine "(26; md. 55k ile 30)" eki.
6. Defterde 55l'nin iki yanlış cümlesi için 55o'ya bir satır: "55l'deki 9–25 ve `_sikistirilmis_eski` ifadeleri ESKI_KATMANLAR düzeltmesiyle daraltıldı".
7. `o9_tur_birlestir.py`'nin idempotent olmadığı, ve yeniden koşumun `karsilik2`'yi yazmayacağı, betik docstring'ine yazılmalı.
