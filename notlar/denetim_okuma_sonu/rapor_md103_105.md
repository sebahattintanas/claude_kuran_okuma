# Denetim raporu — md. 105 (i'râb tartışmalıları), md. 103c (araç açığı bayrağı) ve md. 104a aday anahtar tabanı

Denetçi, 2026-12-08. Dal `md103-105-uygulama`, HEAD 710c1d3, taban `main` 3b7e03b. Commit yapılmadı.
Bağımsız betikler: `/tmp/claude-0/-home-claude-claude-kuran-okuma/f5b7e83c-1418-591d-bc93-87350bc863f4/scratchpad/denetim/md105/` (a.py, s*.js) ve `…/denetim/at/`.

| Parça | Hüküm |
|---|---|
| **A. md. 105 (`morph_duzeltme.json` 276 → 281)** | **GEÇER** |
| **B. md. 103c (araç açığı bayrağı)** | **GEÇER** (1 N) |
| **C. md. 104a aday taban** | Üretildi: `ciktilar/anahtar_denetim_raporu_tohum0_aday_710c1d3.txt` (258). Yeni 37 satırın hepsi yanlış pozitif. Kullanıcı onayının kapsamı için aşağıdaki C-1'e bakın |

## A. md. 105
- **SHA'lar:** 3b7e03b'de dosya **06577655…**, HEAD'de **f0ab7100…**. Betik 6c2a1f71…, belgeyle aynı.
- **Eski 276 kayıt** nesne olarak aynı. Diff'te silinen satırlar yalnız `_meta.kayit` ve `_meta.ek_md89a`; ikincisi yalnız sona virgül aldığı için silinmiş görünüyor, değeri aynı.
  `_meta`'da değişen anahtarlar yalnız `kayit`, `ek_md105` ve `teyit_md105`.
- **Eklenen 5 kayıt**, tam olarak beklenenler:
  - 12:43:14:2 أُخَرَ NOM→ACC
  - 12:43:15:1 يَابِسَٰتٍ GEN→ACC
  - 72:23:5:2 رِسَٰلَٰتِ GEN→ACC
  - 2:200:9:1 أَشَدَّ GEN→ACC
  - 11:71:9:1 يَعْقُوبَ GEN→ACC

  Her birinde `bicim` ve `etiket` morph ham satırıyla birebir aynı. `cikar` etikette bir kez geçiyor. Uygulanınca hal ACC oluyor ve etiketin değişen tek alanı hal.
- **Bağımsız yükleyici** (ham morph + 281 kayıt): 281 / 281 kayıt uygulandı. Değişen token kümesi dosyadaki 281 adresle tam olarak aynı.
- **4 teyit** (4:77:25:1, 10:61:34:1, 10:61:38:1, 58:7:30:1) düzeltme listesinde **yok**; yalnız `_meta.teyit_md105`'te duruyor. Morph etiketlerinin dördü de ACC.
- **Kararları ayet metninden okudum:**
  - 12:43 `أَرَىٰ سَبْعَ بَقَرَٰتٍ … وَسَبْعَ سُنۢبُلَٰتٍ خُضْرٍ وَأُخَرَ يَابِسَٰتٍ`: أُخَرَ, أَرَى'nın mef'ûlü سَبْعَ'ya ma'tûf, mansub ("ve yedi başka [başak]");
    يَابِسَٰتٍ onun sıfatı, mansub (kesra ile). **Sıfat ile mevsuf uyumlu: ACC / ACC.** Eski NOM ve GEN ikilisi hem kendi içinde hem yüzeyle çelişiyordu.
  - 72:23 `إِلَّا بَلَٰغًا مِّنَ ٱللَّهِ وَرِسَٰلَٰتِهِۦ`: müstesnâ بَلَٰغًا'ya atıf, ACC (Zemahşerî'nin tercihi). Tutarlı.
  - 2:200 `كَذِكْرِكُمْ ءَابَآءَكُمْ أَوْ أَشَدَّ ذِكْرًا`: ACC. Aynı yapıdaki 4:77'nin teyidiyle (ACC) birlikte, iki ayet artık tutarlı.
  - 11:71 `وَمِن وَرَآءِ إِسْحَٰقَ يَعْقُوبَ`: mahzûf fiilin mef'ûlü, ACC (Hafs fethası). Kıraat notu md. 105b'de açık bırakılmış.
- `veri/` diff boş, morph.txt SHA'sı 742bfac5…. `turkce_denetim` 0.
- **N.** Bu uygulamayla `onarim_md89/irab_uygula.py --dogrula` artık düşüyor, çünkü 276 kayda sabit. Belgede yazılı ve beklenen bir durum.
  o7 riski bu 5 kaydı ve `teyit_md105` alanını da kapsıyor; rapor_md89a C-1 (koruma assert'i) hâlâ açık.

## B. md. 103c
- **JSON ağaç karşılaştırması** (`bulgu_matematikci_uzay.json`, `karsilasmalar.json`): yeni anahtar yalnız `arac_acigi`. Öteki bütün anahtarların değerleri eşit ve sıraları korunmuş
  (bulguda `baslik`'tan sonra, karşılaşmalarda başta). İki dosya da `indent=1` biçimiyle gidiş-dönüş aynı.
- **HTML:** numstat +5 / −1, beyanla aynı (1 uyarı `div`'i, `guncelle()`'nin erken çıkış satırı değişmiş, 3 satır gizle / göster eklenmiş).
  Sayfadaki 4 `<script>` bloğu ayrı dosyalara çıkarılıp `node --check` ile denetlendi (Node 22): **dördü de sözdizimi geçerli**.
  Koşul `aktif.indexOf('matematik')===0 || metin.indexOf('KÜFÜR')>=0`. Mercek anahtarı "matematikçi" olduğu için koşul tutar.
- **Bayrak metni ve sayılar** rapor_anahtar_taban_2 §5.1 ile tutarlı:
  - `امن` ve `ايي` hiçbir tablo sürümünde eşleşmiyor;
  - d(Allah, iman) 0,836, d(Allah, küfür) 0,897;
  - 29'luk çekirdek yeniden üretilemiyor (güncel tabloyla 16, tablosuz 27 tutuyor);
  - onarım Okuma 2'den sonra (md. 103c).
- **N-B1.** Bayraktaki "(16/27)" bir oran gibi okunuyor. Doğrusu "güncel tabloyla 16, tablosuz 27 anahtar tutuyor (bulgu 29)". Okuyucu sayfasındaki "yazım hatası" ifadesi sade dil için kabul edilebilir; teknik adı "anahtar hatası (hemzesiz kök anahtarı)".

## C. md. 104a aday taban
- **Üretim:** `git archive 710c1d3` ile temiz bir kopya çıkardım. Komut: `cd betikler && PYTHONHASHSEED=0 python3 anahtar_denetim.py` (`-I` / `-E` yok).
  `PYTHONHASHSEED=1` ile çıktı bayt bayt aynı, yani tohumdan bağımsız.
- **Dosya:** `ciktilar/anahtar_denetim_raporu_tohum0_aday_710c1d3.txt`, izlenmiyor, commit edilmedi.
  - tam sha256 `eaf0b597fa7ce37435d98f6bc59112f678fb458bf1acd1fe7e2cac42f9559162`
  - ilk iki satır hariç `f1aac6ea8dd65a931da288786a581c93b4549d377ed0cc8162d0e45d15f969e6`
  - Başlık: taranan 83629, **BOZUK 258**.
- **Oturum 22 adayıyla fark** (`…_aday_0a6f88c.txt`, 221; ilk iki satır hariç 0a1dcad0…):
  - Başlık satırı dışında yalnız bir **ekleme** bloğu var, silinen satır yok. Eski 221 satırın hepsi aynen ve aynı sırada duruyor.
  - Ekleme bloğu `betikler/kiraat/kiraat_tablo_uret.py`'den **37** satır.
  - `onarim_md105`, `onarim_md103c` ve `tablolar/kiraat_bayrak.json` isabet getirmiyor.
- **37 satırın sınıflaması: hepsi yanlış pozitif (YP).**
  | satır | dizgiler | sınıf | gerekçe |
  |---|---|---|---|
  | 87–89 (`ADLAR`) | المدنيان، الباقون، الأصبهاني، الأزرق، الكسائي، البزي، نافع، عاصم، حمزة، يعقوب، حفص، قالون، ورش، رويس، هشام، الحسن، عكرمة، هؤلاء | YP (kıraat imamı / râvî adı ve kaynak sözcüğü) | Kaynak cümlesinden okuyan adı ayıklamak için kullanılan ad listesi. Kök ya da lemma anahtarı değil, korpusta aranmıyor. عاصم / يعقوب T2'si de aynı |
  | 89–96 (`AD_TR` anahtarları) | aynı adlar | YP | Ad → Türkçe karşılık sözlüğü |
  | 315 | بخلاف | YP | Kaynak metninde "ihtilaflı" işaretini arayan dizgi |
  | 395 | الإمالة، الوقف | YP | Usûl / ferş atıf ayrımı için kaynak sözcükleri (`USUL_ISARET`) |
  | 541 | الباقون | YP | `_meta` açıklama metni |

  Gerçek hata: **0**.
- **C-1 (onay kapsamı).** md. 104a'da kullanıcının onayladığı aday 221 satırlık 0a6f88c adayıydı ("150 satır YP, `مسي` bilinen gerçek hata"). Karar metni şunu da söylüyor:
  "değişimden hemen önce aday o anki HEAD'de yeniden üretilir, iki SHA kaydı". HEAD'deki aday ise 258 satır.
  Eklenen 37 satır aynı türden yanlış pozitif ve eski 221 satır aynen duruyor. Ancak bu 37 satırın sınıflaması kullanıcının gördüğü pakette yoktu.
  Öneri: taban 258 ile değiştirilsin, iki SHA (0a6f88c adayı ve 710c1d3 adayı) ve bu tablo kayda girsin.
  Bunun md. 104a kapsamında (Seviye 1 kayıt işi) mı sayılacağına yönetici ya da temsilci karar versin; emin olunamazsa CLAUDE.md'ye göre bir üst seviyeye (kullanıcıya, toplu onay) çıkar.
  Değişim md. 92 dalının birleştirilmesinden sonra yapılıyorsa aday o HEAD'de yeniden üretilmeli.

## Otomatik denetimler
`turkce_denetim` 0. `veri/` diff boş.
