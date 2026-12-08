# İ'râb düzeltmesi uygulaması — KARARLAR md. 89a (2026-12-08)

Kullanıcı kararı (md. 89a): **"(a) 246 kesin işlensin"**. Kaynak tarama: md. 85c, `betikler/irab_tarama.py`
(SHA-256 `0b3d7273134dafc3b974bcf114b5d7f131d7d72268f30a04973ad6656e1fb373`), öneri `tablolar/irab_tarama_oneri.json`,
rapor `notlar/IRAB_TARAMA_968_1038.md`. Uygulayan: dilbilimci. Commit yöneticide.

## 1. Ne yapıldı
- `tablolar/morph_duzeltme.json` listesine **246 kayıt** eklendi (sona; mevcut 30 kaydın sırası ve baytları korunarak). Toplam **276**.
- `veri/morph.txt` **değişmedi**: SHA-256 `742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f` (önce = sonra = öneri dosyasındaki).
- Tartışmalı **9 kayıt eklenmedi** (§5).
- Betik: `betikler/onarim_md89/irab_uygula.py` (SHA-256 `bea7fca44dd70d40ffc574815de738f0ad5b0ce675d42ee0c0008564849b199e`). Tek seferlik:
  ikinci koşuda "DUR: md. 89a kayıtları zaten ekli" deyip çıkar (çıkış 1; sınandı). `--dogrula` kipi salt okurdur ve tüm kontrolleri yeniden koşar (sınandı: GEÇTİ).
  Doğrulama düşerse betik eski dosyayı geri yazar (ilk denemede k3_olcum modül-başı argüman denetimi yüzünden düştü, geri yazma çalıştı; düzeltilip yeniden koşuldu).
- Çalıştırma: `PYTHONHASHSEED=0 python3 -B betikler/onarim_md89/irab_uygula.py`

| | dosya SHA-256 |
|---|---|
| eski `morph_duzeltme.json` (30 kayıt) | `67fb51c684e72913e826290ad1f2048ebfcbfe527b958135dc0f0bceec4c70f2` |
| yeni `morph_duzeltme.json` (276 kayıt) | `06577655e872ac25378bc9398baf64a48747dad071d574a2a9ccd71cc4617c67` |

## 2. Kayıt biçimi (mevcut kurala uygun: "etiket içinde cikar → yaz")
- `token` = öneri dosyasındaki `morph_adres` (S:A:W:G). Eşleme **adresle**; segment dizgisi kullanılmadı.
  (Bilgi: 115 kayıtta öneri dosyasındaki `segment` morph biçiminin NFC hâli; 131'inde birebir. Hepsi NFC'de eşit.)
- `bicim`, `etiket` = morph.txt'teki ham biçim ve ham etiket (betikle kopyalandı).
- `cikar` / `yaz` = `|<mevcut hal>` → `|<önerilen hal>` (ör. `|GEN` → `|ACC`). Mevcut `|2D` → `|2MP` kaydıyla aynı biçim.
  İki yükleyicinin iki uygulama biçiminde de tek eşleşme assert edildi: ham alt dizgi (`k3_olcum.morph_kur`) ve `|`-sınırlı (`uret.morph_oku`).
- `neden` = `"<mevcut> → <önerilen>: <tarama gerekçesi>"`; `kaynak` = `md. 85c tarama (irab_tarama.py 0b3d7273…), md. 89a; aday 968 / 1038`.
- Geçiş dağılımı: GEN→ACC 205 (968: 162, 1038: 43) · ACC→GEN 40 (1038) · NOM→ACC 1 (39:23:7:1 مَّثَانِىَ). 221 ayet, 43 sûre.
- Kural dağılımı: R6_nasb 180 · R4_izafet 29 · R2_atif 29 · R5_sifat 8.
- `_meta`: `kayit` 30 → 276, `tarih` 2026-12-06 → 2026-12-08, yeni alan `ek_md89a` (karar, sayılar, betik, o7 uyarısı). `karar`, `kural`, `ek` alanları aynı
  (`ek` satırı yalnız sona virgül aldığı için diff'te görünür).

## 3. Kontroller (hepsi assert; hepsi geçti)
1. Öneri dosyasının `betik_sha256` = `betikler/irab_tarama.py` SHA'sı; `morph_sha256` = `veri/morph.txt` SHA'sı.
2. Kesin 246 (968: 162, 1038: 84); tartışmalı 9; iki küme adres olarak ayrık; tüm kayıtlar `sinif = kesin`.
3. 246 adres benzersiz; mevcut 30 kayıtla çakışma 0; birleşik 276 adres benzersiz.
4. Her adres morph.txt'te var; `adres` = `morph_adres`'in ilk üç alanı; morph etiketindeki hal = öneri dosyasındaki `mevcut`.
5. Her kayıtta `cikar` etiket içinde tam bir kez (ham ve `|`-sınırlı); uygulandıktan sonra etiketteki hal = `onerilen`; etiketin hal dışındaki alanları aynı.
6. Mevcut 30 kayıt bayt düzeyinde aynı: dosya `json.dumps(…, ensure_ascii=False, indent=1)` ile gidiş-dönüş aynı; eski 30 kaydın bloğu yeni dosyada dizgi olarak aynen var.
   `git diff -U0`: değişen satırlar yalnız `_meta` (satır 4-5 `tarih`/`kayit`, satır 7 `ek` virgülü + `ek_md89a`) ve satır 278'den sonraki 2214 eklenen satır; 9-278 arası (30 kayıt) dokunulmadı.
7. **Yükleyicilerle sınama** (30 kayıtlık taban ile 276 kayıtlık katman karşılaştırıldı):
   - `sunum/okuyucu/uret.py` `morph_oku`: uygulanan 30 → 276 (276/276); 130.029 segmentte değişen tam olarak 246 adres (küme eşit);
     her birinde hal = öneri; kök, lemma, yüzey, rol değişmedi.
   - `betikler/k3_olcum.py` `morph_kur(True)` (diskten 276 kayıt; 276/276 uygulanmazsa sys.exit): ham ile fark 276 adres = 30 eski + 246 yeni;
     246'nın hepsinde hal = öneri; başka hiçbir token değişmedi.
8. `veri/morph.txt` SHA koşudan önce ve sonra aynı.
9. `cd tablolar && python ../betikler/turkce_denetim.py` → TOPLAM 0.

## 4. `morph_duzeltme.json`'u okuyan / ondan etkilenen betik ve tablolar (yeniden üretim YAPILMADI; yalnız liste)

**A. Katmanı uygulayan kod**
| dosya | durum | öneri |
|---|---|---|
| `sunum/okuyucu/uret.py` → `sunum/okuyucu/site/` verisi | 276 kaydı sorunsuz uyguluyor (yukarıda sınandı); sitede "N kayıt uygulandı" sayacı ve kelime başına düzeltme rozeti var | **yeniden üretilmeli** (web_tasarimci) |
| `betikler/k3_olcum.py` (`veri_kur(True)`, kol 5) | K3 gerçek koşusu yapıldı (md. 76); `tablolar/k3_parmak.json` eski SHA `67fb51…`'i taşır → K3 yeniden üretimi artık `HATA: SHA uyuşmuyor: tablolar/morph_duzeltme.json` ile durur | yeniden koşulmaz; KARARLAR'a "K3 sonucu 30 kayıtlık katmanla (67fb51…) alındı" notu düşülmeli; yeniden üretim gerekirse eski dosya git geçmişinden (bu commit'in öncesi) alınır |
| `betikler/o7_morph_duzeltme.py` | dosyanın **üreticisi**; yeniden koşulursa 246 kaydı **siler** (yalnız 30 kaydı yazar) | o7'ye uyarı satırı ya da sonuna `irab_uygula.py` çağrısı (Seviye 1 araç onarımı olabilir; yönetici kararı). `_meta.ek_md89a`'ya uyarı yazıldı |

**B. Katmanı bilerek UYGULAMAYAN (ham morph) — etkilenmez**
`betikler/k3_havuz.py` / `tablolar/k3_havuz.json` (donmuş, "ham"), `betikler/kesif/matematikci/havuz_betimleme.py` ("çatal", ham).
`betikler/irab_tarama.py`: başlık "okunur" der ama dosyayı açmaz (yalnız metinde anar); yeniden koşulsa çıktısı değişmez. Raporundaki "yalnız öneri; değişmedi" cümlesi artık tarihseldir.

**C. Yalnız metin / künye anması (değişiklik gerekmez):** `tablolar/taban_kunyesi.json`, `tablolar/e4e_ikil_tarama.json`, `sunum/okuyucu/BENIOKU.md`,
`sunum/okuyucu/site/app.js` (sayacı üretilen veriden okur), `notlar/denetim_okuma_sonu/rapor_K3_kosu.md` ve KARARLAR (eski SHA kaydı; tarihsel).

**D. İ'râba bağlı ama katmanı HENÜZ okumayan türetilmiş tablolar** (etki öneri dosyası `etki` bölümünde ölçülmüş; md. 85c §8):
| tablo | üretici | etki | not |
|---|---|---|---|
| `tablolar/aktor_tablosu.json` | `betikler/aktor.py` / `aktor2.py` (NOM→fail, ACC→meful, GEN→mecrur) | 72 (ayet, özel ad) çiftinde rol kümesi değişir; 53'ü tabloda kayıtlı | üretici morph_duzeltme'yi okumuyor: önce okuyucu eklenmeli, sonra yeniden üretim. Tablo K3 parmağında (donmuş girdi) → yeniden üretim Seviye 3 olabilir |
| `ciktilar/defter.json` `irab` alanı | `betikler/defter2.py` | 221 ayetin sayımı; net ACC +166, GEN −165, NOM −1 | aynı: üretici katmanı okumuyor; defter K3 parmağında |
| `ciktilar/defter.json` `rol` alanı | defter üreticileri | 72 çift (yer / kitap adları dahil, ör. جَهَنَّم 19 ayet) | aynı |
| `notlar/okuma_metni.json` ölçüm satırları | okuma kayıtları | ör. 37:114 هارُون "rol meful" (doğrusu mecrur), 37:123 إِلْياس "rol mecrur" (doğrusu mansub) | okuma kaydı; dilbilimci doğrudan değiştirmez, yöneticiye öneri |

## 5. Tartışmalı 9 kayıt (EKLENMEDİ; sonraki tur kartı için)

Meal notu: Diyanet meali depoda dosya olarak yok, `tablolar/calisma_meali.json`'da bu yedi ayet yok. Aşağıdaki mealler **dilbilimci çalışma çevirisidir**
(Diyanet'e yakın tutuldu, kelimesi kelimesine Diyanet değildir). Kıraat notları metin_tarihci'ye doğrulatılmalıdır.

Özet: 4 kayıtta eğilim = mevcut etiket (değişiklik gerekmez: 4:77:25, 10:61:34, 10:61:38, 58:7:30). 5 kayıtta eğilim farklı
(12:43:15, 12:43:14, 72:23:5, 2:200:9, 11:71:9). **12:43:14 ve 12:43:15 birlikte karara bağlanmalıdır** (sıfat-mevsuf uyumu: أُخَرَ ACC ise يَابِسَٰتٍ de ACC).

### T1-T2. 12:43:14 أُخَرَ (mevcut NOM) ve 12:43:15 يَابِسَٰتٍ (mevcut GEN)
وَقَالَ ٱلْمَلِكُ إِنِّىٓ أَرَىٰ سَبْعَ بَقَرَٰتٍۢ سِمَانٍۢ يَأْكُلُهُنَّ سَبْعٌ عِجَافٌۭ وَسَبْعَ سُنۢبُلَٰتٍ خُضْرٍۢ **وَأُخَرَ يَابِسَٰتٍۢ** ۖ يَٰٓأَيُّهَا ٱلْمَلَأُ أَفْتُونِى فِى رُءْيَٰىَ إِن كُنتُمْ لِلرُّءْيَا تَعْبُرُونَ
> Kral dedi ki: "Ben (rüyamda) yedi semiz ineği yedi zayıf ineğin yediğini, yedi yeşil başak ile diğer (yedi) kuru başağı görüyorum. Ey ileri gelenler! Eğer rüya yoruyorsanız, rüyam hakkında bana bilgi verin."
- (a) **ACC / ACC**: أُخَرَ, أَرَى'nın mef'ûlü سَبْعَ üzerine ma'tûf ("ve yedi başka kuru [başak]"); يَابِسَات onun sıfatı, mansub (kesra ile).
- (b) **GEN / GEN**: أُخَرَ, سُنۢبُلَٰتٍ (muzâfun ileyh) üzerine ma'tûf, gayr-i munsarif olduğu için fetha ile mecrur; يَابِسَات sıfat, mecrur. Bu tahlilde kuru başaklar da "yedi"nin içinde sayılır; Zemahşerî bu atfı anlam yönünden zayıf bulur.
- (c) Mevcut: **NOM / GEN** — أُخَرَ için NOM **kesin yanlış** (fetha yüzeyi ref' olamaz; iki tahlilin hiçbiri NOM vermez); (c) seçeneği yoktur.
- Eğilim (tarama + dilbilimci): **(a)**. İki kayıt da değişir (NOM→ACC, GEN→ACC). (b) seçilse bile 12:43:14 NOM→GEN olarak değişmelidir.

### T3. 72:23:5 رِسَٰلَٰتِهِۦ (mevcut GEN)
إِلَّا بَلَٰغًۭا مِّنَ ٱللَّهِ **وَرِسَٰلَٰتِهِۦ** ۚ وَمَن يَعْصِ ٱللَّهَ وَرَسُولَهُۥ فَإِنَّ لَهُۥ نَارَ جَهَنَّمَ خَٰلِدِينَ فِيهَآ أَبَدًا
> "(Benim elimden gelen) ancak Allah'tan gelen bir tebliğ ve O'nun mesajlarıdır." Kim Allah'a ve Resûlüne karşı gelirse, şüphesiz ona, içinde ebedî kalacakları cehennem ateşi vardır.
- (a) **ACC**: بَلَٰغًا (müstesnâ, mansub) üzerine ma'tûf — "tebliğden ve O'nun risaletlerinden başka" (Zemahşerî'nin tercih ettiği tahlil).
- (b) **GEN**: مِّنَ ٱللَّهِ'deki lafzatullah üzerine ma'tûf — "Allah'tan ve O'nun risaletlerinden (gelen) tebliğ" (mevcut etiket).
- Eğilim: **(a)** (GEN→ACC). Meal iki tahlile de açık; yukarıdaki meal (a)'ya uyar.

### T4. 2:200:9 أَشَدَّ (mevcut GEN)
فَإِذَا قَضَيْتُم مَّنَٰسِكَكُمْ فَٱذْكُرُوا۟ ٱللَّهَ كَذِكْرِكُمْ ءَابَآءَكُمْ **أَوْ أَشَدَّ** ذِكْرًۭا ۗ فَمِنَ ٱلنَّاسِ مَن يَقُولُ رَبَّنَآ ءَاتِنَا فِى ٱلدُّنْيَا وَمَا لَهُۥ فِى ٱلْءَاخِرَةِ مِنْ خَلَٰقٍۢ
> Hac ibadetlerinizi bitirdiğinizde, babalarınızı andığınız gibi, hatta daha güçlü bir anışla Allah'ı anın. İnsanlardan kimi "Rabbimiz! Bize dünyada ver" der; onun ahirette hiçbir nasibi yoktur.
- (a) **ACC**: كَذِكْرِكُمْ mahzûf mastarın sıfatı / hâl (mahallen mansub); أَشَدَّ bu mahalle ma'tûf; ذِكْرًا temyiz.
- (b) **GEN**: كُم zamirine (ذِكْر'in muzâfun ileyhine) ma'tûf, fetha ile mecrur ("sizin ya da daha güçlü anan bir topluluğun anışı gibi"); câr tekrarlanmadan zamire atıf Basra'da zayıf.
- Eğilim: **(a)** (GEN→ACC); 4:77 ile aynı yapı, aynı karar verilmeli.

### T5. 4:77:25 أَشَدَّ (mevcut ACC)
أَلَمْ تَرَ إِلَى ٱلَّذِينَ قِيلَ لَهُمْ كُفُّوٓا۟ أَيْدِيَكُمْ وَأَقِيمُوا۟ ٱلصَّلَوٰةَ وَءَاتُوا۟ ٱلزَّكَوٰةَ فَلَمَّا كُتِبَ عَلَيْهِمُ ٱلْقِتَالُ إِذَا فَرِيقٌۭ مِّنْهُمْ يَخْشَوْنَ ٱلنَّاسَ كَخَشْيَةِ ٱللَّهِ **أَوْ أَشَدَّ** خَشْيَةًۭ ۚ وَقَالُوا۟ رَبَّنَا لِمَ كَتَبْتَ عَلَيْنَا ٱلْقِتَالَ لَوْلَآ أَخَّرْتَنَآ إِلَىٰٓ أَجَلٍۢ قَرِيبٍۢ ۗ قُلْ مَتَٰعُ ٱلدُّنْيَا قَلِيلٌۭ وَٱلْءَاخِرَةُ خَيْرٌۭ لِّمَنِ ٱتَّقَىٰ وَلَا تُظْلَمُونَ فَتِيلًا
> Kendilerine "Ellerinizi (savaştan) çekin, namazı kılın, zekâtı verin" denilenleri görmedin mi? Onlara savaş yazılınca, içlerinden bir grup hemen Allah'tan korkar gibi, hatta daha şiddetli bir korkuyla insanlardan korkmaya başladı ve "Rabbimiz! Savaşı bize niçin yazdın? Bizi yakın bir süreye kadar erteleseydin ya!" dediler. De ki: "Dünya metaı azdır; ahiret, sakınan için daha hayırlıdır. Size kıl kadar haksızlık edilmez."
- (a) **ACC** (mevcut): T4 ile aynı tahlil (mahzûf mastarın sıfatı / hâl mahalline atıf; خَشْيَةً temyiz).
- (b) **GEN**: كَ ile mecrur خَشْيَة'ya ma'tûf; ardından gelen temyiz خَشْيَةً ile çakışır.
- Eğilim: **(a)** — değişiklik gerekmez.

### T6-T7. 10:61:34 أَصْغَرَ ve 10:61:38 أَكْبَرَ (mevcut ACC)
وَمَا تَكُونُ فِى شَأْنٍۢ وَمَا تَتْلُوا۟ مِنْهُ مِن قُرْءَانٍۢ وَلَا تَعْمَلُونَ مِنْ عَمَلٍ إِلَّا كُنَّا عَلَيْكُمْ شُهُودًا إِذْ تُفِيضُونَ فِيهِ ۚ وَمَا يَعْزُبُ عَن رَّبِّكَ مِن مِّثْقَالِ ذَرَّةٍۢ فِى ٱلْأَرْضِ وَلَا فِى ٱلسَّمَآءِ **وَلَآ أَصْغَرَ** مِن ذَٰلِكَ **وَلَآ أَكْبَرَ** إِلَّا فِى كِتَٰبٍۢ مُّبِينٍ
> Hangi işte bulunursan bulun, Kur'an'dan ne okursan oku, (ey insanlar) hangi işi yaparsanız yapın, ona daldığınız anda biz sizi mutlaka gözetmekteyiz. Yerde ve gökte zerre ağırlığınca bir şey bile Rabbinden gizli kalmaz. Bundan daha küçüğü de daha büyüğü de yoktur ki apaçık bir kitapta olmasın.
- (a) **ACC** (mevcut): لَا nâfiye li'l-cins ismi, fetha üzere mebnî, mahallen mansub; yeni cümle ("… yoktur ki kitapta olmasın").
- (b) **GEN**: مِن مِّثْقَالِ'deki مِثْقَال'e lafzen atıf, gayr-i munsarif → fetha ile mecrur ("… zerre ağırlığınca, ondan küçük ya da büyük hiçbir şey gizli kalmaz"); bu tahlilde إِلَّا فِى كِتَٰبٍ istisnası anlamca zorlanır.
- Kıraat notu (doğrulanacak): Hamza, Ya'kûb, Halef'te ref' (أَصْغَرُ / أَكْبَرُ) — mahalle atıf okuyuşu; Hafs fetha.
- Eğilim: **(a)** — değişiklik gerekmez (iki kayıt).

### T8. 11:71:9 يَعْقُوبَ (mevcut GEN)
وَٱمْرَأَتُهُۥ قَآئِمَةٌۭ فَضَحِكَتْ فَبَشَّرْنَٰهَا بِإِسْحَٰقَ وَمِن وَرَآءِ إِسْحَٰقَ **يَعْقُوبَ**
> Karısı da ayakta duruyordu; güldü. Biz de ona İshak'ı, İshak'ın ardından da Yakub'u müjdeledik.
- (a) **ACC**: mahzûf fiilin mef'ûlü ("İshak'ın ardından Yakub'u [bağışladık / müjdeledik]"; Sîbeveyh çizgisi).
- (b) **GEN**: بِإِسْحَٰقَ üzerine ma'tûf (gayr-i munsarif, fetha ile mecrur); ma'tûf ile ma'tûfun aleyh arasına câr-mecrur (وَمِن وَرَآءِ إِسْحَٰقَ) girdiği için Basra nahvinde zayıf.
- Kıraat notu (doğrulanacak): Hafs, İbn Âmir, Hamza fetha; Nâfi', İbn Kesîr, Ebû Amr, Kisâî ref' (يَعْقُوبُ, mübtedâ). Hafs fethası iki tahlile de açık.
- Eğilim: **(a)** (GEN→ACC). Aktör tablosu: يَعْقُوب rolü mecrur → meful.

### T9. 58:7:30 أَكْثَرَ (mevcut ACC)
أَلَمْ تَرَ أَنَّ ٱللَّهَ يَعْلَمُ مَا فِى ٱلسَّمَٰوَٰتِ وَمَا فِى ٱلْأَرْضِ ۖ مَا يَكُونُ مِن نَّجْوَىٰ ثَلَٰثَةٍ إِلَّا هُوَ رَابِعُهُمْ وَلَا خَمْسَةٍ إِلَّا هُوَ سَادِسُهُمْ وَلَآ أَدْنَىٰ مِن ذَٰلِكَ **وَلَآ أَكْثَرَ** إِلَّا هُوَ مَعَهُمْ أَيْنَ مَا كَانُوا۟ ۖ ثُمَّ يُنَبِّئُهُم بِمَا عَمِلُوا۟ يَوْمَ ٱلْقِيَٰمَةِ ۚ إِنَّ ٱللَّهَ بِكُلِّ شَىْءٍ عَلِيمٌ
> Allah'ın göklerde ve yerde olanı bildiğini görmedin mi? Üç kişi gizli konuşmaz ki dördüncüleri O olmasın; beş kişi gizli konuşmaz ki altıncıları O olmasın. Bundan daha azı da daha çoğu da yoktur ki, nerede olurlarsa olsunlar, O onlarla beraber olmasın. Sonra kıyamet günü yaptıklarını onlara haber verecektir. Şüphesiz Allah her şeyi bilendir.
- (a) **ACC** (mevcut): لَا nâfiye li'l-cins ismi, mebnî, mahallen mansub.
- (b) **GEN**: نَّجْوَىٰ'ya (zâide مِن ile mecrur) lafzen atıf, fetha ile mecrur. أَدْنَىٰ'nın hali görünmez; aynı karar ona da uyar (o token çerçeve dışı).
- Kıraat notu (doğrulanacak): Ya'kûb'da ref' (أَكْثَرُ).
- Eğilim: **(a)** — değişiklik gerekmez.

## 6. Açık işler (yöneticiye)
1. Sonraki tur kartı: §5'teki 5 değişiklik eğilimli kayıt (T1-T2 birlikte, T3, T4, T8); 4 "mevcut doğru" kaydı toplu onaya.
2. `o7_morph_duzeltme.py` yeniden koşma riski (§4 A).
3. K3 parmak SHA uyuşmazlığının KARARLAR'a not olarak düşülmesi (§4 A).
4. Okuyucu sitenin yeniden üretimi; aktör tablosu ve defterin katmanı okuyacak biçimde güncellenip güncellenmeyeceği (§4 D; K3 parmağında oldukları için Seviye 3 olabilir).
5. Çerçeve dışı borçlar (md. 85c §9; bu uygulamaya girmedi): 12 damme'li -ات GEN→NOM, 5 fetha+NOM, elif-i maksûre adları (KAPATILAMAZ).
