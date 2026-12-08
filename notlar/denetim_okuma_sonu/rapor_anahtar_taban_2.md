# Denetim — anahtar_denetim onarımı, aday taban ve 23 sınıflanmamış BOZUK (Mercek Oturum 22)

Denetçi: `denetci` · 2026-12-08 · taban HEAD `0a6f88c` · önceki rapor: `rapor_anahtar_taban.md` (HEAD `720249d`).
Dayanak: KARARLAR md. 87c (kullanıcı: "(b) Bilinen sınır + sınıflama"). Kaynak betiklere dokunulmadı.
Mevcut taban `ciktilar/anahtar_denetim_raporu_tohum0.txt` **değiştirilmedi**. §1–§4 ölçümdür, §5–§6 öneridir.

**Özet:** Eski taban 70 BOZUK, onarımlı betikle aday taban 221 BOZUK. Eski 70 satırın hepsi aday tabanda aynen ve aynı sırada duruyor.
151 yeni BOZUK'un 150'si yanlış pozitif. 1'i gerçek hata ama etkisiz (`irab_tarama.py` `'مسي'`).
23 sınıflanmamış BOZUK'un dağılımı şöyle: (i) yanlış pozitif 13, (ii) gerçek hata ama etkisiz ya da eski sürüm 8, (iii) gerçek hata ve etkili 2.
(iii)'teki 2 BOZUK `kavram_uzayi.py`'de. Kullanıcıya gidecek madde §6'da.

## 1. Koşu düzeni (ölçüm)
- Temiz kopya: `git archive HEAD | tar -x -C /tmp/at2/temiz` (HEAD `0a6f88c`). Canlı ağaçta kriptolog hattının izlenmeyen dosyaları vardı
  (`betikler/aile3_t3.py`, `ciktilar/aile3/t3_duman_*.json`). Bu dosyalar kopyaya girmedi. `veri/morph.txt` canlıdakiyle aynı (`cmp`).
- Koşu: `cd /tmp/at2/temiz/betikler && PYTHONHASHSEED=<s> python3 anahtar_denetim.py`. Hiçbir komutta `-I` / `-E` kullanılmadı (önceki raporun §7 dersi).

| betik | tohum | taranan | BOZUK | tohumlar arası |
|---|---|---|---|---|
| HEAD'deki betik (onarımsız) | 0 / 1 / 7 | 83369 | **225** | **0 ≠ 1** (sat. 60 ve 122: `قيم` → tohum 0'da `قَيِّم`, tohum 1'de `قِيَم`). 0 = 7 |
| onarımlı betik (bu commit) | 0 / 1 / 7 / 11 | 83361 | **221** | dördü bayt bayt aynı. cwd `/tmp`'den koşu da aynı |

Onarımsız 225 = eski 70 + önceki raporun 4'ü (e4c 2, o11 1, p1 1) + md. 83 sonrası dosyalardan gelen 151.
Onarım bu 4'ü düşürüyor, başka satırı değiştirmiyor (onarımsız ↔ onarımlı diff yalnız şu 3 blok: `e4c_yayilim.py (2)`, `o11_mecrur_ilgi.py (1)`, `p1_girdi.py (1)`).
Yorum satırı kuralı md. 83 sonrası dosyalardaki BOZUK'ların **hiçbirini** düşürmedi. Taranan sayısı 8 azaldı: 83369 → 83361.
Bu fark yorum satırı kuralıyla betiğin kendi metnindeki değişikliklerin (yeni docstring ve `EDAT_MUAF` dizgileri) toplamı. Ayrıca ayrıştırılmadı.

Yan denetimler (temiz kopya): `turkce_denetim.py` (`tablolar/` içinden) karşılıksız kök **0**, okunan 6236 ayette tabloda olmayan kök 0. `boyut_denetim.py` rc 0.

## 2. Betik onarımı: yalnız önceki raporun §4'teki 4 değişiklik (ölçüm)
`git diff betikler/anahtar_denetim.py`: +19 / −6 satır. Dört değişiklik var, her birinin yanında "2026-12-08 onarımı" notu duruyor:
1. `govde()`: `re.sub(r'[0-9٠-٩]+$', '', s.split('_')[0])`. Sondaki rakam etiket sayılır (`أمن4`).
2. `py_sabitleri()`: dizgi eşleştirmesi aynen kalıyor. Eşleşen dizginin satırı `#` ile başlıyorsa (baştaki boşluklar atlanarak) dizgi listeye alınmıyor (p1 sat. 47).
3. `EDAT_MUAF`'a `'الذي'` eklendi, gerekçesi yorumda (o11: harekesiz karşılaştırma iskeleti; REL lemması 1468/1468).
4. `KOK_HARFSIZ` / `LEM_HARFSIZ` `sorted()` kümeden `setdefault` ile kuruluyor (ilk gelen kalır). `قيم` önerisi her tohumda `قَيِّم`, yani eski tohum0 çıktısıyla aynı.

Betik SHA'ları: HEAD `061f8835…3fd8` → onarımlı `946a0669…4cf8`. Yeni muafiyet kuralı **eklenmedi**.

## 3. Aday taban ve eski 70 (ölçüm)
`ciktilar/anahtar_denetim_raporu_tohum0_aday_0a6f88c.txt`: tam sha256 `cefd20a2215daeba8b5366200cd2fb97496fe716cff0318d7c495cced802e828`;
ilk iki satır hariç `0a1dcad09f6a32688e58c614bc1ae659e3a2c80d16bb0e64b29bd049408d2721`. Başlık: 83361 / **221**.
Mevcut taban: tam `4d7b61ed…5061`, ilk iki satır hariç `cebb4809…94c8`. Başlık: 31102 / 70.

`diff ciktilar/anahtar_denetim_raporu_tohum0.txt <aday>` çıktısının hunk başlıkları:
```
2c2          < taranan anahtar/sabit: 31102   BOZUK: 70   > … 83361   BOZUK: 221
13a14,48     > ── betikler/irab_tarama.py (34) …
43a79,80     > ── betikler/metin_taban.py (1) …
86a124,248   > ── notlar/denetim_okuma_sonu/kesif_evre0B/… ve notlar/kiraat/pilot37/… 
```
`<` ile başlayan tek satır başlık satırı. **Silinen ya da değişen BOZUK satırı 0, eklenen BOZUK satırı 151.**
Ayrıca dosya dosya karşılaştırıldı: eski 70'in her dosya bloğu aday tabanda aynı satırlarla ve aynı sırada duruyor (`True 70`).

## 4. Ölçüm: yeni BOZUK'ların teşhisi (151; md. 83 sonrası dosyalar)
Grup başına sayım (`git diff --name-only --diff-filter=AM 720249d HEAD`, 53 `.py` / `.json`):

| grup | dosya | taranan Arapça dizgi / anahtar | BOZUK |
|---|---|---|---|
| `betikler/irab_tarama.py` (md. 85c) | 1 | 160 | 34 |
| `betikler/metin_taban.py` (md. 83) | 1 | 3 | 1 |
| `notlar/denetim_okuma_sonu/kesif_evre0B/` (Evre 0-B) | 24 | 95 | 12 |
| `notlar/kiraat/pilot37/betik/` (md. 88 pilot) | 4 | 249 | 104 |
| `betikler/uretim/` 12, `betikler/onarim_md86/` 2, `betikler/onarim_md89/` 1, `betikler/kor/` 1, `ciktilar/kor/` 1, `tablolar/{turetilmis_md83, metin_duzeltme, taban_kunyesi, aile3_parmak_2, irab_tarama_oneri, morph_duzeltme}.json` | 24 | 54 | **0** |

### 4.1 Teşhis tablosu
| yer | dizgi(ler) | adet | teşhis | kanıt |
|---|---|---|---|---|
| `irab_tarama.py` 155 | `عرفات` | 1 | YP | `sk == 'عرفات'`, `sk = iskelet(seg.ar)` (harekesiz yüzey iskeleti). Korpusta `iskelet(segment)=عرفات` 1 PN token (2:198). Kök ya da lemma anahtarı değil |
| `irab_tarama.py` 201–202 `SESLI_OZEL` | `بنين … ذوين` | 23 | YP (yüzey iskeleti) | `sk in SESLI_OZEL`, `sk = hnorm(iskelet(seg.ar))`. 15'i korpusta var (ör. `اولين` 32, `اخرين` 27, `بنين` 12, `سنين` 12). 8'i yok (`ارضين عشرين ثلثين ثمنين تسعين اهلين اهلون ذوين`). Bunlar savunma amaçlı varyantlar: eşleşmezler, zarar vermezler (`ثلثين` / `ثمنين`'in korpustaki karşılığı ٰ→ا ile `ثلاثين` / `ثمانين`, onlar da kümede var) |
| `irab_tarama.py` 222 | `أشياء` | 1 | YP | `sk == 'أشياء'`, korpusta 4 segment |
| `irab_tarama.py` 223–224 | `أإاٱت` | 2 | YP (harf kümesi) | `bas not in 'أإاٱت'` |
| `irab_tarama.py` 230 | `اخر` | 1 | YP (etkisiz yedek) | `N(LEM) == N('آخَر') or sk in ('اخر',)`. İskelet hemzeyi koruduğu için `اخر` 0 segmentte eşleşiyor. Asıl kol LEM karşılaştırması |
| `irab_tarama.py` 539–549 | `كَانَ يَقُصُّ أَدْخِلُوٓا۟ كُونُوا۟ ٱتَّخَذُوا۟` | 5 | YP (tırnak eşleştirme artefaktı) | Türkçe gerekçe dizgileri `"كَانَ'nin haberi…"`. Denetimin deseni `"` ile Türkçe ek apostrofunu eşleştiriyor. Bunlar ayet kelimeleri, anahtar değil |
| `irab_tarama.py` 585 `NAKIS_KOK` | `مسي` | 1 | **GERÇEK HATA — etkisiz** | Kök karşılaştırması: `N(vs[0].val('ROOT')) in NAKIS_KOK`. Korpusta `ROOT:مسي` 0, `ROOT:مسو` 1 (tek token 30:17:4 `تُمْسُ`). Kullanıldığı tek yer `oto_gerekce()` (yalnız gerekçe metni; i'râb kararı değil). `tablolar/irab_tarama_oneri.json`'da 30:17 adresi **hiç yok**, `morph_duzeltme.json`'da da yok. Hiçbir çıktı ya da md. 89a kaydı etkilenmiyor |
| `metin_taban.py` 29 | `بِّسْمِ` | 1 | YP (yüzey metin sabiti) | Kod noktaları `628 651 650 633 652 645 650`; `veri/kuran_veri.json` 95:1 ve 97:1 `ar`'ın ilk tokenıyla **bayt bayt aynı** (`True`). Betik TAM eşitlik arıyor (Kural 1). Sabit NFC değil, çünkü veri NFC değil. Bu doğru davranış (aranırken bulundu: iki ayetin besmelesi verideki tek NFC-dışı şedde-kesre sırası olabilir, ayrıca sayılmadı) |
| `kesif_evre0B/` kesif04, 12, 13, 14, 15, 21, ritim_aday | `أؤإئاوىيٱ`, `اوىيٱأإؤئء`, `ءأإؤئ` … | 12 | YP (harf kümesi) | Hepsi `c in '…'`, `set('…')` ya da `for Vs in [...]` harf sınıfı tanımı |
| `pilot37/betik/uret_B.py` + `yaz_A.py` | okuyucu adları (`حمزة الكسائي الباقون حفص نافع يعقوب المدنيان ورش رويس قالون البزي`) | 63 | YP | `okuyan=[…]`, `hafs_ile_okuyan=[…]`, `ad_ar`: kıraat imamı ya da râvî adı. `يعقوب` → `يَعْقُوب` önerisi yanlış: bu Ya'kûb (el-Hadramî) kıraat imamı |
| aynı | harekeli biçimler (`بِزِينَةِ ٱلْكَوَاكِبَ إِنِّىَ ٱصْطَفَى` …) | 32 | YP | `farkli_okuyus={'harekeli': …}` / `bicim`: tam çekimli kelime ve çoğu Hafs dışı okuyuş. Tanımı gereği korpusta (Hafs) yok |
| aynı | Arapça kaynak cümlesinden sözcükler (`تقدم والياس بذلك هؤلاء الموضعين`) | 9 | YP | `not_` / `belirsiz` alanlarındaki en-Neşr alıntıları |

**Toplam: 150 YP + 1 gerçek hata (etkisiz).** Yeni bir "etkili" hata yok.

## 5. Ölçüm: 23 sınıflanmamış BOZUK (salt okur)
| # | yer | dizgi | sınıf | kanıt |
|---|---|---|---|---|
| 1–7 | `aktor.py` 28, 33, 35, 38 (×2), 41, 66 | `داوُۥد ٱلْيَسَع ٱللَّه طُوَى ٱلطُّور ٱمْرَأَة ٱللَّه` | **(ii) eski sürüm** | 7'si de gerçek uyuşmazlık. Korpus LEM'leri: `داوُد`, `الْيَسَع` (6:86, 38:48), `اللَّه`, `طُوًى`, `طُور`, `امْرَأَت` / `امْرَأ`. Kayıtlı vaka: `notlar/OKUMA_STANDARDI.md` "LEMMA ANAHTARI KURALI" 1. madde, `aktor2.py` docstring'i. Kullanan: README sat. 51 ve README_OTURUM yalnız `aktor2.py`'yi koşuyor, `aktor.py`'yi içe aktaran betik yok. Çıktı kanıtı: `tablolar/aktor_tablosu.json`'da `داوُد` 16 kayıtla var. `aktor.py` Dâvûd'u `diger`'e düşürür, tabloya hiç yazmaz. Yani tablo aktor2'nin çıktısı. (`irab_tarama.py` 724 / 993'te geçen "aktor.py kuralı" NOM→fail metnidir, aktor2'de de aynısı var) |
| 8 | `anlati_uretici.py` 59 | `الله` | (i) YP | `ay_lemhsz` = `hsz(LEM)`, hsz şeddeyi de siliyor. `اللَّه` → `الله`, 2699 token, tek lemma |
| 9 | `kavram_uzayi.py` 23 | `الله` | (i) YP | Betiğin kendi koyduğu kavram adı: `d['الله'].add(…)` (`is_allah` ise) |
| 10 | `kavram_uzayi.py` 59 | `الله` | (i) YP | `CEKIRDEK`'te 9. satırdaki aynı anahtar, eşleşiyor |
| 11 | `kavram_uzayi.py` 59 | `امن` | **(iii) etkili** | §5.1 |
| 12 | `kavram_uzayi.py` 60 | `ايي` | **(iii) etkili** | §5.1 |
| 13–15 | `keskin.py` 42 | `اما فاما واما` | (i) YP | `sadk(w) in AMMA`. `sadk` أ / إ / آ / ٱ → ا indiriyor. Normalize metinde 17 / 29 / 41 kelime. Not: v1 bu normalizasyonla أمّا ile إمّا'yı birleştiriyordu (`اما` 17 = أما 8 + إما 9). Bu bir anahtar hatası değil, tasarım hatası. `keskin2.py` docstring'inde "ÖLÇÜM ARTEFAKTI" olarak kayıtlı ve v2 ile aşılmış |
| 16–18 | `keskin2.py` 34 | `إما وإما فإما` | (i) YP | `sadk` (v2) أ / إ'yi koruyor, harekeyi siliyor. Normalize metinde 9 / 13 / 7. Küme tahyîri **dışarıda tutmak** için tanımlanmış |
| 19 | `kuran_akis.py` 62 | `الله` | (i) YP | `_ciplak(lem) == _ciplak('الله')`, `_ciplak` şeddeyi de siliyor. 2699 token, tek lemma `اللَّه` |
| 20 | `sicak_anlati.py` 31 | `الا` | **(ii) etkisiz** | Gerçek hata: `lems` = `hsz(LEM)`, korpusta `إلا` 659 / `ألا` 39 / `الا` **0**. Ama aynı koşuldaki `'RES' in blob or 'EXP' in blob` 659 `إِلّا` tokeninin **659'unu** zaten yakalıyor. `sınırlama` etiketi değişmez |
| 21 | `tilavet_sentez.py` 81 | `صضطظ` | (i) YP | `EMFATIK=set('صضطظ')` harf kümesi |
| 22–23 | `varlik_makinesi.py` 183–184 | `موسى`, `ثمود` | (i) YP | `kelime` modu regex'i `basit(metin)` üzerinde (harekesiz yüzey). Ayet kümesi PN lemmasıyla birebir aynı: موسى 131 = 131, ثمود 25 = 25 (simetrik fark 0). Üstelik yalnız `__main__` test bloğunda |

**Dağılım: (i) 13 · (ii) 8 (aktor.py 7 + sicak_anlati 1) · (iii) 2 (kavram_uzayi 59 `امن`, 60 `ايي`).** Toplam 23.

### 5.1 (iii) ayrıntısı: `kavram_uzayi.py` `CEKIRDEK`'te `امن` ve `ايي`
- **Hata:** `cekirdek()` yalnız `kavram_ayet_kumeleri()` anahtarlarında 15 ve üstü ayeti olanları alıyor. Anahtarlar `kuran_akis.kavram(kok, lem)`'den geliyor.
  Bu fonksiyon ya korpus kökünü (`أمن` 879 token, `أيي` 597 token) ya da `kok_anlam_tablosu.json` etiketini (`iman`, `emanet`, `güvenlik`; `âyet`, `hangi`) döndürüyor.
  `امن` ve `ايي` **hiçbir tablo sürümünde** anahtar olamaz: tabloda bu değerler yok, korpusta bu kökler yok. Sonuç: İman ve Âyet çekirdekten **sessizce** düşüyor.
- **Etkilenen çıktı:** `bulgular/bulgu_matematikci_uzay.json` (geometri bölümü). Aynı metin `tablolar/karsilasmalar.json` "matematikçi_uzay" altında ve
  `ciktilar/kuran_okuma.html` "Matematikçi · kavram-uzayı" mercek panelinde de var. Bulgudaki "üçgen 0/10962" = 3·C(29,3), yani hesap 29 kavramlık bir çekirdekle yapılmış.
  Bulguda betik adı geçmiyor. Kaynak bağı çıkarım; bulgunun kendi metriği bu betiğinkiyle aynı (Jaccard, 15 ayet eşiği, üçlü sayımı).
- **Sonuca duyarlılık (yeniden ölçüm, salt okur, `/tmp`):** Bulgu ve panel "Allah'a en yakın kavram KÜFÜR (0.89)" diyor. İman çekirdekte olsaydı:
  - güncel tabloyla: d(Allah, iman) = **0.836**, d(Allah, küfür) = 0.897;
  - tablosuz (ham kök): d(الله, أمن) = **0.831**, d(الله, كفر) = 0.892.
  İki kurguda da iman küfürden **daha yakın**. Yani "merkeze en yakın küfür" cümlesi bu anahtar hatasına bağlı. Çiftler arası Jaccard değerleri (ölüm~hayat …) iki kümeye bağlı olduğu için **etkilenmez**.
  "Allah ortalamada herkese en yakın", boyut ve özdeğer profili ise çekirdek kümeye bağlı, bu yüzden bunlar da etkilenir (büyüklüğü ölçülmedi).
- **Kararlar:** KARARLAR'da kavram uzayı geçmiyor (grep). Etkilenen şey bir Okuma 1 bulgusu ve okuyucu sayfasındaki anlatı. Ölçüm kararı ya da aday etkilenmiyor.
- **Aranırken bulundu:** Güncel `kok_anlam_tablosu.json` ile `cekirdek()` 36 anahtardan yalnız **16**'sını tutuyor (`ربب رحم عذب كفر علم خلق …` gibi 20 anahtar artık tablo etiketine dönüşüyor).
  Tablosuz koşuda 27 tutuyor. Hiçbir kurgu bulgunun 29'unu vermiyor, yani bulgu bu depodaki betik ve tablolarla **yeniden üretilemiyor**.

### 5.2 "varlik_katalog 9 anahtar / denetim 7" farkı (çözüldü)
Kayıttaki 9 (YAPILACAKLAR "VARLIK KATALOĞU DENETİMİ" tablosu) **kayıt** sayısı: `قدr`, `امن`, `ارض`, `امر`, `ياجوج|ماجوج`, `أَيُّوب`, `Tûr`, `arı (نَحْل)`, `Hüdhüd`.
Denetimin 7'si ise **dizgi** sayısı: `امن ارض امر` (ortak 3) + `ثمود جهنم عنكبوت ذباب` (4).
- Ortak olmayan 4 (`ثمود جهنم عنكبوت ذباب`): `kelime` modundaki harekesiz regex'ler (`ayetleri_bul` → `re.search(kelime, basit(metin))`). Bunlar **YP**.
- Denetimin göremediği 6. `denetle()` doğrudan sınandı, 6'sı da `[]` döndü:
  - `قدr`: Latin `r` atılınca Arapça harf 2 kalıyor ve ELEME 2 (`< 3 harf`) dizgiyi T1'den önce eliyor.
  - `ياجوج|ماجوج`: `'|' not in n` koşulu dizgiyi atlıyor.
  - `أَيُّوب`: denetim NFC'ye çevirip karşılaştırıyor, tüketici ham `in` kullanıyor. Hata NFC farkında olduğu için görünmez kalıyor.
  - `طُور`, `نَحْل`, `هُدْهُد`: korpusta var. Hata yazımda değil, `pn` modu seçiminde.
- Sonuç: aynı ad ("9 anahtar" / "7 BOZUK") iki ayrı şeyi sayıyor. Ayrıca denetimin üç **kör noktası** var: Latin + kısa dizgi, `|` deseni, NFC-öncesi ham karşılaştırma. Taban 70'e güvenilse bile `varlik_katalog`'un 6 hatası denetimde görünmez.

## 6. Öneriler
### Seviye 1 öneri bloğu — temsilciye: `anahtar_denetim.py` onarımı + taban değişimi
- **S1-a (araç onarımı):** Bu commit'teki 4 değişiklik. Salt okur denetim betiği, ölçüm çıktısına dokunmuyor.
  Kanıt §1–§3: eski 70 aynen korunuyor, dört yanlış pozitif düşüyor, tohum 0 / 1 / 7 / 11 ile aynı çıktı veriyor.
  Denetçi kararı: **GEÇER** (betik onarımı için).
- **S1-b (taban değişimi):** `ciktilar/anahtar_denetim_raporu_tohum0.txt` → aday `…_aday_0a6f88c.txt` (221). Değiştirmeyi yönetici yapar. **Şartlar:**
  1. Değiştirmeden hemen önce aday, o anki HEAD'in `git archive` kopyasında `PYTHONHASHSEED=0` ile yeniden üretilmeli. Ölçüt: ilk iki satır hariç sha256 `0a1dcad0…2721`.
     Tutmazsa fark teşhis edilmeden taban değişmez. Kriptolog hattının `betikler/aile3_t3.py` dosyası henüz commit'lenmedi; commit'lenirse yeni BOZUK getirebilir.
  2. 151 yeni satır tabana **"belgelenmiş yanlış pozitif"** olarak girer (§4.1). Bunun tek istisnası `irab_tarama.py` 585 `مسي`: o "bilinen gerçek hata, etkisiz" etiketiyle girer.
     Muafiyet kuralı eklenmez. Muafiyet kararı ayrı bir iştir (desen eşleştirmede apostrof düzeltmesi, harf kümesi ve okuyucu adı muafiyetleri ancak o kararla eklenir).
  3. Kayıtta HEAD SHA'sı ve iki SHA (tam ve ilk iki satır hariç) birlikte yazılmalı. Ölçüt "ilk iki satır hariç diff = 0" olmalı, çünkü `taranan` her yeni dosyada kayar.
  4. md. 87c gereği eski 70'in etiketleri: 35 "bilinen sınır, onarım Okuma 2 sonrası" (zaman_of ×28, varlik_katalog ×7), 12 "kasıtlı / belgeleyici",
     23 bu raporun §5 sınıfları. Taban dosyası değişmez, etiketler kayıtta (YAPILACAKLAR) tutulur.
- Bu blokta kullanıcı onayı gerektiren iş yok. Kaynak betiklere dokunulmadı.

### Kullanıcıya gidecek (Seviye 2–3; temsilci onaylayamaz)
- **K-a (iii) — `kavram_uzayi.py` `CEKIRDEK` `امن` / `ايي`:** Okuma 1 bulgusu `bulgu_matematikci_uzay.json`, onun `karsilasmalar.json` kopyası ve okuyucu sayfasındaki
  "Allah'a en yakın kavram küfür" cümlesi İman ve Âyet'in sessizce düşmesine bağlı (§5.1). Bulgu güncel depoyla yeniden de üretilemiyor. Olası yollar:
  (a) bulguya "araç açığı: çekirdekte iman / âyet yok, 'en yakın küfür' bu açığa bağlı" bayrağı konur, onarım md. 87c'deki gibi Okuma 2 sonrasına kalır ·
  (b) betik onarılır, bulgu yeniden ölçülür (Seviye 3: bulgu metni değişir) ·
  (c) bulgu "yeniden üretilemez" diye arşive alınır. Denetçinin eğilimi **(a)**, çünkü md. 87c'nin "bilinen sınır" çizgisiyle tutarlı ve okuyucu sayfası düzeltilmeden kalmamalı.
  Bayrak yeri ve sözcükleri yöneticiyle kullanıcıya bırakıldı.
- Bilgi (karar gerekmez): (ii) sınıfındaki 8 BOZUK etkisiz (`aktor.py` eski sürüm, `sicak_anlati.py` yedek koşul). `irab_tarama.py` `مسي` de etkisiz.

## 7. Denetimin kendi notları
- Önceki rapordaki "taranan 8 azalır" sayısı bu HEAD'de de 8 çıktı (83369 → 83361). Bileşenlerine ayrılmadı, çünkü BOZUK listesini etkilemiyor.
- İlk yamada `٠-٩` kaçışı, düzenleme aracında gerçek Arapça rakamlara dönüştü. Çıktıyı değiştirmedi (taranan +1, BOZUK aynı), yine de kaçışlı biçime çevrildi ve bütün koşular yinelendi.
  Ders: Arapça içeren desenler `\u` kaçışıyla yazılmalı ve SHA ile doğrulanmalı.
- Denetimin taranan / BOZUK sayısı artık kıraat, keşif ve i'râb betiklerinin **Arapça açıklama ve okuyucu adı** dizgilerinden şişiyor (151'in 150'si). "BOZUK sayısı" gerçek hata ölçüsü olarak giderek anlamsızlaşıyor.
  Muafiyet kararı verilmezse, sınıflanmış taban (bu rapor) tek güvenilir okuma yolu olarak kalır.
