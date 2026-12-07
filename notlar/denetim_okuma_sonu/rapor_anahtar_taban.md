# Denetim — anahtar_denetim tabanı ve Okuma 2 denetim tabanları (Okuma 2 Evre 0)

**Seviye 1 önerisi hazır** (anahtar tabanı: araç onarımı + yeni taban). Eski 70'teki gerçek hatalar ve kaynak betiklere dokunan her şey **kullanıcı kararı gerekir** (§6).

Denetçi: `denetci` · 2026-12-07 · HEAD `720249d` · commit / push yapılmadı, `ciktilar/` değiştirilmedi.
Ölçüm ile öneri ayrı tutuldu: §1–§5 ölçüm, §6 öneri.

## 1. Koşu ve taban farkı (ölçüm)
`cd betikler && PYTHONHASHSEED=0 python3 anahtar_denetim.py` → çıkış kodu 0. **taranan 82798 / BOZUK 74.** Taban: 31102 / 70.
Aynı tohumla iki koşu bayt bayt aynı. cwd'den bağımsız (KOK `__file__`'dan). Taban ile diff, başlık satırı dışında yalnız şu 4 satır:
```
── betikler/e4c_yayilim.py (2)
   ✗ sat.20 أمن4   T2 YAZIM → korpustaki hâli: أمن
   ✗ sat.26 أمن4   T2 YAZIM → korpustaki hâli: أمن
── betikler/o11_mecrur_ilgi.py (1)
   ✗ sat.22 الذي   T2 YAZIM → korpustaki hâli: الَّذِي
── betikler/p1_girdi.py (1)
   ✗ sat.47 ءَاتَىٰ  T4 korpusta HİÇ YOK
```
Eski 70 satırın hepsi yerinde duruyor, hiçbiri kaybolmadı. YAPILACAKLAR sat. 16 ve K-3 raporundaki "74, artış e4c 2 / o11 1 / p1 1" iddiası tam diff ile **doğrulandı**.

**Çalışma ağacı sırasında kirlendi (aranırken bulundu):** Denetim sürerken paralel bir iş, izlenmeyen `betikler/metin_taban.py`, `tablolar/metin_duzeltme.json`, `tablolar/taban_kunyesi.json` ve `tablolar/aile3_parmak_2.json` dosyalarını yazdı (23:01–23:03). Canlı ağaçta ikinci koşu **75** verdi: `betikler/metin_taban.py sat.29 بِّسْمِ T2`. Taranan sayısı dakikalar içinde 82798 → 82817 → 82825 oldu. Bu yüzden taban önerileri `git archive HEAD` ile alınmış temiz kopyada (`720249d`) üretildi. Bu kopyada `veri/morph.txt` canlı ağaçtakiyle aynı (cmp).

## 2. Dört yeni BOZUK'un teşhisi: dördü de denetim betiğinin yanlış pozitifi
| # | yer | dizge | ne | neden yanlış pozitif | sonuç etkisi |
|---|---|---|---|---|---|
| 1–2 | `betikler/e4c_yayilim.py` sat. 20, 26 | `أمن4` | Kök anahtarı değil, sayaç etiketi: `T[k]['أمن4']` = "أمن kökü + IV. bab fiil ya da مُؤْمِن lemması" sayımı | `govde()` yalnız `_` sonrasını etiket sayıyor, sondaki rakamı saymıyor. Gövde `أمن` (U+0623 U+0645 U+0646) NFC, korpus kökü olarak var, betikteki `== 'أمن'` karşılaştırması korpusla bayt bayt eşleşiyor. Etiket 739 tokende doluyor (tam sayım). `ciktilar/e4c_gunluk.json`: inan 308 / tanık 42 / alıkoy 8 / vahyolun 5 | yok |
| 3 | `betikler/o11_mecrur_ilgi.py` sat. 22 | `الذي` | Harekesiz karşılaştırma iskeleti: `N(LEM) == 'الذي'`, N tüm harekeleri siler | Elle yazılmış bir kök anahtarı değil. Korpustaki REL lemmaları tam sayıldı: `الَّذِي` 1468 tokenin hepsi N ile `الذي`'ye iniyor, kaçan varyant yok (öteki REL lemmaları ما / مَن / أَيّ). Betiğin kendi assert'leri (3:15, 2:257) de geçiyor | yok |
| 4 | `betikler/p1_girdi.py` sat. 47 | `ءَاتَىٰ` | **Yorum satırı** (`# md. 45i soru 3 …`). Bir kelimenin yüzey biçimi, kök ya da lemma değil | Denetim yorumlardaki tırnaklı dizgileri de tarıyor ve yalnız ROOT / LEM kümelerine bakıyor. Dizge `veri/morph.txt`'teki FORM ile birebir aynı: 7:190:2, 7:190:8, 9:75:6, 65:7:20 (`ROOT:أتي LEM:آتَى`). Kod `MORF_HATA` konumlarıyla çalışıyor, bu dizgeyi kullanmıyor | yok |

Elle yazılmış, NFC olmayan ya da kök envanterinde bulunmayan bir **gerçek kök anahtarı hatası yok.**
Yan not (kapsam dışı, düzeltme önerilmedi): `p1_girdi.py` `K = '/home/claude/k/'` sabit yolu ve `cwd = calisma` varsayımıyla yazılmış; bu düzende yeniden koşmaz.

## 3. Taban 70'teki eski BOZUK'lar (yalnız mevcut kayıtlardan sınıflandı)
| sınıf | dosya (adet) | kayıt |
|---|---|---|
| **Bilinen, onarımı ertelenmiş** (35) | `varlik_makinesi.py` sat. 48–50 (14) + `kavram_arac.py` sat. 46–48 (14) = `zaman_of()` kümeleri; `varlik_katalog.py` (7) | YAPILACAKLAR "ANAHTAR DENETİMİ — REPO GENELİ (2026-08-22)" ve "VARLIK KATALOĞU DENETİMİ"; adaylar 399 / 398; OTURUM_2026-08-22 §3 "okuma hattına girmiyor". Onarım "tur sonu, toplu" diye yazılmış ve **hâlâ yapılmamış**: `varlik_katalog.json`'daki 40 kavramın `zaman` profili eksik veriyle duruyor. Not: kayıt varlik_katalog için 9 anahtar diyor, denetim 7 gösteriyor; aradaki 2'nin nedeni kayıtta yok |
| **Kabul edilmiş / belgeleyici** (12) | `onarim/28_olgu_lemma.py` (6), `onarim/30_lemma_kapanis.py` (6): `ريح زتن روس ثلج` | YAPILACAKLAR "DENETİM TABANI 58 → 70 (kasıtlı, 12 ihlâl)", aday 946. Kural: tabanda yalnız belgeleme amaçlı ihlâl kalır ve her birinin aday kaydı olur |
| **Hiç sınıflanmamış** (23; 2026-08-22'deki 58'in içinde sessizce tabana girmiş) | `aktor.py` (7), `kavram_uzayi.py` (4), `keskin.py` (3), `keskin2.py` (3), `varlik_makinesi.py` sat. 183–184 (2), `anlati_uretici.py` (1), `kuran_akis.py` (1), `sicak_anlati.py` (1), `tilavet_sentez.py` (1) | Tek tek kaydı yok. İlk bakış, doğrulanmadı: `kuran_akis` 62 (`_ciplak('الله')`) ve `tilavet_sentez` 81 (harf kümesi `صضطظ`) yanlış pozitif görünüyor. `kavram_uzayi` 59–60 (`امن`, `ايي`) zaman_of ile aynı hemze hatasına benziyor, muhtemelen gerçek. `aktor.py`'deki `ٱ`'lı anahtarlar (`ٱللَّه`, `ٱمْرَأَة` …) korpus LEM'inde hiç yok (0 adet U+0671); bu hata `aktor2.py` docstring'inde "2989 token 'diğer'e düştü (اللَّه dahil)" olarak belgelenmiş ve aktor2 ile aşılmış. `aktor.py` eski sürüm |

Toplam 35 + 12 + 23 = 70 (dosya sayımıyla doğrulandı).

## 4. Yeni taban önerisi (`/tmp/anahtar_taban/`; `ciktilar/` değişmedi)
Her ikisi de temiz `720249d` kopyasında, `PYTHONHASHSEED=0` ile üretildi. İki koşu aynı çıktıyı verdi.
| senaryo | dosya | başlık | sha256 (tam) | sha256 (`taranan` satırı hariç) |
|---|---|---|---|---|
| **A** — düzeltme yok, betik aynen | `taban_A_tohum0_720249d.txt` | 82798 / **74** | `08189823db2bbe82ed99209fb19d692d1cd25034a485dca62cebdc3cadc7c4d7` | `2960e108810e293375c3aa32d6d4c7444b9db37592b202cba36d673dcddf7937` |
| **C** — önerilen betik onarımı uygulanmış (betik depodaki yerinde, kendini de tarıyor) | `taban_C_tohum0_720249d_onarimli.txt` | 82791 / **70** | `f036ed7b1fb9c098e5f5c08557ddad42e199b5924ef601dafd93f7aa2fba787b` | `5e31245d0a073c53bbe04bae546213597ecfd5c3492e3fec2040d9a8e133b953` |
Mevcut taban `ciktilar/anahtar_denetim_raporu_tohum0.txt`: tam `4d7b61ed…5061`, `taranan` hariç `5e31245d…b953`. **C'nin BOZUK listesi eski 70 ile bayt bayt aynı** (taranan hariç SHA eşit; diff 0). C, PYTHONHASHSEED 0 / 11 / 5 / 7 ile aynı çıktıyı veriyor (tohumdan bağımsız).

Önerilen onarım: `/tmp/anahtar_taban/anahtar_denetim_onarim.patch` (sha256 `760d7d33…8f33`), tam betik `anahtar_denetim_onerilen.py` (`5ff20d54…0c0b`). Dört değişiklik var, dördü de yalnız denetim betiğinde:
1. `govde()`: sondaki rakam `_` gibi etiket sayılır → `أمن4`.
2. `py_sabitleri()`: `#` ile başlayan satırdaki dizgiler taranmaz → p1 sat. 47. Taranan sayısı 8 azalır, BOZUK listesi bundan etkilenmez.
3. `EDAT_MUAF`'a `'الذي'` eklenir, gerekçesi: harekesiz karşılaştırma iskeleti, REL lemması (1468/1468) → o11.
4. `KOK_HARFSIZ` / `LEM_HARFSIZ` sıralı kümeden kurulur → öneri metni hash tohumundan bağımsız olur. **Aranırken bulundu:** mevcut betikte `PYTHONHASHSEED=1` ile `قيم`'nin önerisi `قَيِّم` yerine `قِيَم` çıkıyor (kavram_arac 47, varlik_makinesi 49). Tohum0 tabanı bu yüzden zorunlu. Onarımla seçilen öneri tohum0'dakiyle aynı.

Kaynak betikler (`e4c_yayilim.py`, `o11_mecrur_ilgi.py`, `p1_girdi.py`) **değiştirilmemeli**: e4c `--uygula` ile koşulmuş (md. 55g), p1 md. 45 girdisi. Değiştirilirse koşulmuş betik ile depodaki betik ayrışır.

**Zamanlama şartı:** md. 83 dosyaları (`metin_taban.py` vb.) commit edilince taban yeniden üretilmeli. `metin_taban.py` sat. 29 `بِّسْمِ` (95:1 / 97:1 yüzey biçimi, kod sabiti) **yeni bir yanlış pozitif** getiriyor ve C kuralları onu muaf tutmuyor. Bu satır ya yeni tabana "belgelenmiş yanlış pozitif" olarak girer ya da ayrı bir muafiyet kararı gerekir.

## 5. Okuma 2 başında donması gereken öteki denetim tabanları (koşuldu)
| betik | koşu | sonuç | durum / not |
|---|---|---|---|
| `betikler/turkce_denetim.py` (`tablolar/` içinden) | rc 0 | karşılıksız kök **0**; kok_turkce 1651 kök; okunan 6236 ayette tabloda olmayan kök **0** | Çıktı sha256 `f4672415…3315`. Girdiler: `kok_turkce.json` `e4cdd13b…a771`, `okuma_metni.json` `556f01d4…7eb2`. **"Beyaz liste" yok**: betik "İSTİSNA YOKTUR" diyor; tur 1 denetçi kartındaki "turkce_denetim beyaz listesi" ifadesinin karşılığı yok, dondurulacak şey girdi SHA'ları |
| `betikler/anahtar_denetim.py` | rc 0 | 74 (A) / 70 (C) | §4 |
| `betikler/boyut_denetim.py` | rc 0 | 40 MiB üstü dosya yok | Taban gerekmez, her commit öncesi koşar |
| `betikler/tablo_dogrula.py` | **repo düzeninde koşmuyor** (rc 1: `morph.txt bulunamadı`). Betik `morph.txt`, `kok_anlam_tablosu.json` ve `kuran_akis.py`'yi cwd'de arıyor (eski düz `calisma` düzeni) | Bu dört dosyanın düz kopyasında (`/tmp/anahtar_taban/td_duz`) rc 0, **430 / 430 ✓**, ~ 0, ✗ 0 | Çıktı sha256 `c6ce3311…bdd7`. Yol onarımı gerekir (§6) |
| `sunum/yasakli_sina.sh` | rc 0 | olumlu 19 / isabet 19 / olumsuz isabet 0, "tamam" | Sabit sınama, donmaya hazır |
| `sunum/denetim*.sh`, `sunum/bolum*_kurallar.py`, `esma_muhur.py`, `geriye_donuk.py` … (33 dosya) | koşulmadı | `/home/claude/{k,repo,calisma}` sabit yolları var ve bu dizinler **yok** | Okuma 1'in blok denetim hattı bu düzende çalışmaz. Okuma 2 için yeni bir hat gerekir |
| `betikler/metin_taban.py` (`birlesik_sha`) | koşulmadı (izlenmiyor, başka bir iş yazıyordu) | — | Okuma 2'nin asıl metin tabanı SHA'sı buradan çıkacak. Commit edildikten sonra donar |
| `betikler/aile3_taban.py` | — | "TASLAK 2 — DONDURULMADI" | Denetim tabanı değil, ölçüm tabanı. Dondurması Seviye 3 (md. 71d) |

## 6. Öneriler: Seviye 1 ile yükseltilecekler ayrı
**Seviye 1 (temsilci; uzman önerisi + bu denetimin GEÇER'i + itiraz yok):**
- S1-1 `anahtar_denetim.py` onarımı (§4 patch). Salt okur bir denetim aracı; ölçüm çıktısına dokunmuyor. Diff ile doğrulandı: BOZUK listesi eski 70'e birebir dönüyor. Uygulandıktan sonra depo yerinde yeniden koşulup SHA C ile karşılaştırılmalı.
- S1-2 Yeni taban: md. 83 dosyaları commit edildikten sonra, `git archive HEAD` kopyasında ya da temiz ağaçta üretilmeli. HEAD SHA'sı ile birlikte iki SHA kaydedilmeli (tam ve `taranan` hariç). Ölçüt: `taranan` hariç diff 0 (`OTURUM_PROMPT_*` zaten böyle yapıyor).
- S1-3 Kayıt düzeltmesi: YAPILACAKLAR sat. 16'daki borç teşhisle kapanır. Satırda geçen `051d40f` bu deponun geçmişinde **yok** (26 commit; taban dosyası ilk kez `baafb9b`'de görünüyor). Doğrulanamayan referans not düşülmeli.
- S1-4 `tablo_dogrula.py` yol onarımı (KOK'tan `veri/morph.txt`, `tablolar/kok_anlam_tablosu.json`). Sonucu etkilemeyen araç onarımı; ölçüt 430 / 430 aynı kalmalı.
- S1-5 Okuma 2 için salt okur bir denetim hattı (`denetim_8.sh`'nin yerine, sabit yolsuz). Bu araç işidir, ama kapsamı usul seçimi içeriyorsa S2'ye çıkar.

**Yükseltilecek (kullanıcı):**
- K-1 (Seviye 2–3) Eski 70'teki gerçek hataların onarımı: `zaman_of()` (2 dosya), `varlik_katalog.py`, muhtemelen `kavram_uzayi.py`. `varlik_katalog.json` yeniden üretilir ve `zaman` alanı değişir, yani **ölçüm çıktısına dokunur**.
- K-2 (Seviye 2) Hiç sınıflanmamış 23 BOZUK için ayrı bir sınıflama turu yapılsın mı, ve tabanda kalan her ihlâl için aday kaydı kuralı (58 → 70 kuralı) geriye dönük uygulansın mı.
- K-3 (Seviye 3) Okuma 2 denetim tabanlarının "dondurma" anı ve kapsamı: metin tabanı `birlesik_sha` ile birlikte. Kaynak betiklerde (e4c / o11 / p1) değişiklik **önerilmez**. Biri isterse, koşulmuş betik değişeceği için Seviye 3'tür.

## 7. Denetimin kendi bulguları (tekrarlanabilirlik; ekip masası kartı adayı, masaya yazılmadı)
- **Kendi hatam, düzeltildi:** Senaryo koşularını önce `python3 -I` ile yaptım. `-I`, `-E`'yi de içerdiği için **PYTHONHASHSEED'i yok sayar.** İki koşu farklı çıktı verdi (قيم önerisi). Sonuçlar `-P -s` ile yeniden üretildi. Ders: tohuma bağlı betikleri saran hiçbir komut `-I` / `-E` kullanmamalı.
- Taban yalnız temiz bir anlık görüntüden üretilmeli. Paralel işlerin izlenmeyen dosyaları denetimi dakikalar içinde değiştiriyor (74 → 75).
- `taranan` sayısı yapısal olarak kayıyor: depoya giren her dosya ve denetim betiğinin kendisi onu değiştiriyor. "Tam diff = 0" ölçütü bu yüzden her yeni dosyada kırılıyor. Asıl ölçüt BOZUK listesi olmalı.
- Denetimin kapsam açığı: `.md` ön-kayıtlarındaki elle yazılmış kökler taranmıyor (YAPILACAKLAR P1, mercek tetik). Yorum satırı muafiyeti (S1-1) bu açığı büyütmez, çünkü yorumlar koşmaz. Yine de bir ön-kayıdın kökleri yorumda duruyorsa denetimin dışında kalır.
