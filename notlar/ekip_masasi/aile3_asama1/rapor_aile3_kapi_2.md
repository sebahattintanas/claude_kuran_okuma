# Denetçi raporu — Aile 3 Aşama 1, kapı dosyası kapı-2 yeniden denetimi (rapor KAPI-2)

**HÜKÜM: KALIR.** Sebep kodda değil, belgelenen koşu düzeninde (Z-1): kılavuz ve ön-kayıt §12 / §13, `.venv-kapi` sanal ortamını depo kökünün içine kuruyor. Bu düzende körlük kancası numpy / scipy'nin depo içindeki dosyalarını reddediyor ve her kip (`--ozsinama` dahil) ilk satırda `KÖRLÜK` ile düşüyor (Linux'ta yeniden üretildi). Ek olarak kılavuzdaki SHA yer tutucusu doldurulmamış (K-1).
**Kapı dosyasının kendisi (46f666cf…) GEÇER:** Y-1…Y-11 kapandı (Y-1 bağımsız kopyada sınandı), ölçüm çekirdeği kapı-1 ile aynı (yalnız md. 123 satırı değişti; kapıda doğmuyor), dört parmak izi yeniden üretildi.
Düzeltme yalnız metin işi: kapı dosyası değişmez, SHA aynı kalır (bkz. Z-1 seçenek (a)). Düzeltmeden sonra yalnız belge yeniden denetimi gerekir; kod yeniden denetlenmez.

**Tarih:** 2026-12-09 (Mercek Oturum 25). **Denetlenen** (`sha256sum` ile ölçüldü, bildirilenle eşit):
- kapı dosyası `betikler/aile3_t3_kapi.py`: 46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4 (commit 72a08b93);
- `notlar/ONKAYIT_aile3_asama1.md` sürüm 4.3: d29b846f5d19e0a8f50a1cf0fef432edbbf1a0eda13de353dcd4f225e92d62cd;
- `requirements_kapi.txt`: 54bae0cf8cf529550e7bb4b668f061cd81e895d25a6494c9a331f6ebca9ec90c.

Ayrıca denetlenenler: kılavuz `notlar/KAPI_KOSU_KILAVUZU.md` (0389309d), `betikler/kapi_parmak.py`, KARARLAR md. 118–123.

**Körlük ve yasaklar:**
- Kur'an verisi üzerinde ölçüm yapılmadı. `veri/` altında hiçbir dosya açılmadı. Kanca sınamalarında yalnız `notlar/YAPILACAKLAR.md` (Kur'an verisi değil) gerçek açılış denemesine girdi; `veri/` yolu yalnız kanca fonksiyonuna verildi.
- `--kapi` / `--guc` başlatılmadı, `AILE3_A1_*_ONAYI` kurulmadı.
- `turkce_denetim.py` ve `anahtar_denetim.py` koşulmadı, çünkü ikisi de `veri/` dosyalarına başvuruyor (görev yasağı). Commit 72a08b93 tablolara dokunmuyor. `boyut_denetim.py` bu denetimin konusu değil.
- Depoya yazılan tek dosya bu rapordur. Sınama betikleri ve çıktıları `/tmp/den2/` altında.

## Yapılan koşular (kanıt)
| Koşu | Sonuç |
|---|---|
| `PYTHONHASHSEED=0 python3 betikler/aile3_t3_kapi.py --ozsinama` (cwd depo kökü; Python 3.13.18, numpy 2.5.3, scipy 1.18.1, 2 çekirdek) | **rc 0**, `HEPSI_GECTI: true`, 3 dk 34 sn. Ayrıntılar: 6b geçti; 12'de ntpath 15/15 doğru, kapı-1 mantığı 8 yolu kaçırırdı; 12b'de 25/7 yol doğru, kopya uçtan uca geçti; 12c geçti; 13'te çıktı SHA'sı ca1cc723…, spawn paralel = seri, geçici dizin silindi. Kartta bildirilen değerlerin hepsi tuttu. |
| Linux parmak izleri: `--duman --R 2 --B 9 --isci 1` ve `--isci 2`; `--duman --guc --R 1 --B 9 --diller 3`, `--isci 1` ve `--isci 2`. Hepsi `--cikti-dizini /tmp/den2/...` ile; karşılaştırma `kapi_parmak.py <dizin>` ile | Dördü de **EŞİT**: `kosullar` kanonik SHA 95d78820…7f7b, `tablo` c59e30a8…6e28. Dosya SHA'ları: kapı 196cdf34… (1 işçi = 2 işçi), güç 036f9994… (1 = 2); kartla aynı. Tohum sayıları 3 447 / 2 592. |
| Kapı-1 duman çıktısı (`/tmp/denetim_kapi/dmn_*`, önceki denetim) ile kapı-2 karşılaştırması | Değişen üst alanlar yalnız `yapilandirma` ve `yapilandirma_sha256`. Yapılandırmanın içinde de yalnız üç alan değişti: `bagimliliklar` (yalnız kapı dosyasının kendi SHA'sı), `kapi_surum`, `ortam` (`platform: Linux`, `makine: x86_64` eklendi). Kapı ve güç için aynı sonuç. |
| `/tmp/den2/sc/y1_kopya.py`: Y-1'in bağımsız sınaması, depo dışı kopya `/tmp/den2/kopya` | Ayrıntı Y-1 satırında. |
| `/tmp/den2/sc/isci_sina.py`: spawn işçisinde kanca, md. 122 | Ayrıntı madde 4'te. |
| `/tmp/den2/sc/md123.py`: sentetik sınır vakaları | Ayrıntı madde 3'te. |
| `/tmp/den2/sc/kanca_kenar.py`: kanca kenar vakaları ve ntpath benzetimi | Ayrıntı madde 1 (Y-9) ve madde 5'te. |
| Kopyada depo içi sanal ortam: `/tmp/den2/kopya/.venv-kapi` (numpy / scipy kopyalandı) ile `--duman` | **rc 1**, `PermissionError: KÖRLÜK … '.venv-kapi/lib/python3.13/site-packages/scipy/__init__.py'` → Z-1. |
| Gerçek depoda `--yol-sinama` | Beklendiği gibi `DURDU: … işaret dosyası yok`, rc 1. |

---

## 1. Y-1…Y-11 kapandı mı
| Bulgu | Hüküm | Kanıt |
|---|---|---|
| Y-1 tam kip ara dizini | **KAPANDI** | Bağımsız sınama, 12b'den ayrı olarak yapıldı. Kopya (`/tmp/den2/kopya`) yalnız kapı dosyasından, dört bağımlılıktan ve dört tuzak dosyadan oluşuyor; tuzakların içeriği `{"TUZAK_DENETCI":1}`. Kopyadaki kapı dosyası `__mp_main__` adıyla yüklendi: kanca kuruldu, `__main__` bloğu koşmadı. `calistir` gerçek `kosu_yollari("kapi"/"guc", duman=False)` yollarıyla çağrıldı; duman kökü 96 ve küçük R / B kullanıldı. Sonuçlar: **(i)** Kapı, `ciktilar/aile3/ara/t3_kapi/` altına yapılandırmayı ve dört birimi, `ciktilar/aile3/` altına `t3_kapi_onkayit.json` ile `.gunluk.json` dosyasını yazdı. **(ii)** Bir birim silinip aynı çağrı tekrarlandı: sürdürme çalıştı, son çıktı bayt eşit. **(iii)** Güç 2 spawn işçisiyle (işçide `_isci_baslat(True)` canlılık sınaması dahil) `ara/t3_guc/` ve `t3_guc_onkayit(.gunluk).json` dosyalarını yazdı. **(iv)** Dört tuzak engellendi, `.tmp` artığı kalmadı, canlılık hatası çıkmadı. |
| Y-2 `_rel` platformu | **KAPANDI** | Sat. 109–235. `K` realpath ile kuruluyor, karşılaştırma normcase + `os.sep` ile; çözülemeyen yol `"\0"` dönüyor ve reddediliyor; modül listeleri normcase'li. Canlılık sınaması (sat. 199) `__main__` başında (sat. 1888) ve her işçide çalışıyor. ntpath benzetimi madde 5'te. |
| Y-3 atomik_yaz | **KAPANDI** | Sat. 305–327: `newline="\n"`; dizin fsync'i yalnız POSIX'te; `os.replace` yalnız `nt` + WinError 5 / 32 olunca 5 × 0,5 sn yeniden deneniyor. Öz-sınama yazımı da `newline="\n"` ile. |
| Y-4 fork | **KAPANDI** | Sat. 1264: `spawn` ve `initargs=(KANCA["kurulu"],)`. İşçide durma `_durdu` ile RuntimeError olarak yükseliyor; negatif sınamada doğrulandı (madde 4). Not: işçi **önyükleme** hatasında havuz yine takılır (Z-4). |
| Y-5 ortam | **KAPANDI** (md. 120) | `requirements_kapi.txt` numpy==2.5.3, scipy==1.18.1. `uv pip compile --python-platform x86_64-pc-windows-msvc --python-version 3.13 --only-binary :all:` ikisini de **çözdü**, yani Windows cp313 tekerlekleri var. Python 3.13.18'in Windows ikilisi doğrulanamadı: buradaki uv 0.11.32'nin indirme listesi Windows için en çok 3.13.14 gösteriyor. Kılavuz 1.3 bu durumda "dur" diyor (Z-6). |
| Y-6 CRLF | **KAPANDI** | `.gitattributes` `* -text`; `git ls-files --eol` dört dosyada `attr/-text`. |
| Y-7 öz-sınama Windows'ta | **Kod incelemesiyle KAPANDI**; Windows'ta sınanmadı | `_alt`, `_agaci_oldur`, `_agac_sil` ve `decode("utf-8","replace")` kod incelemesiyle doğrulandı (madde 5). |
| Y-8 platform | **KAPANDI** | Sat. 293. Katı denetim yalnız üç sürümü karşılaştırıyor; platform yapılandırma SHA'sına giriyor (duman çıktısında görüldü). |
| Y-9 atlatma | **KAPANDI** (kapsam beyanıyla) | Hepsi KÖRLÜK verdi: sembolik bağlı dizin; bağ üzerinden depo kökü ve `notlar/` açılışı; depo üstü bağ + dir_fd + göreli yol; izinli dizin + dir_fd + `..`; izinli `ciktilar` + dir_fd + izinsiz dosya; bytes yol; `kapi_duman` önek uzatma. Kalan Windows kaçışları Z-7'de (bilgi). |
| Y-10 | **KAPANDI** | Sat. 1282. |
| Y-11 | **KAPANDI** (Python tarafı) | Sat. 1884. PowerShell borusundaki kodlama için K-6. |

## 2. Sadakat: `git diff 4120feae..72a08b93 -- betikler/aile3_t3_kapi.py`, 19 hunk
| Hunk (yeni satır) | İçerik | Sınıf |
|---|---|---|
| 1–58 | docstring; `_KIP_SURECI` (OMP, `dont_write_bytecode` yalnız kip sürecinde); `io`, `platform` içe aktarımları, `shutil` çıkarıldı; `K` realpath; `OZSINAMA_KIPI` | md. 122 + platform |
| 97–251 | `IZINLI_DIZINLER`, kanca yeniden yazımı, `kanca_kur`, `kanca_canlilik`, `_dir_fd_ac` | kanca |
| 254 | `modul_denetimi` normcase | kanca / platform |
| 288 | `ortam` alanına platform ve makine eklendi | platform (yalnız yapılandırma SHA'sı) |
| 303 | `atomik_yaz` | G-Ç |
| 873, 905 | `k6_markov_vekil` `sabit` kümesi | **ölçüm (md. 123)**. `len(h) ≤ 2` için davranış birebir aynı; tek yeni dal kapı-1'in `NotImplementedError` verdiği dal |
| 1164 | `_isci_baslat`, `_durdu`, `_isci` | platform / kanca |
| 1261 | fork → spawn | platform. Sonucu değiştirmiyor: 1 işçi = 2 spawn işçisi bayt eşit |
| 1279 | Y-10 | G-Ç / kayıt |
| 1363–1530 | `kosu_yollari` (tam kip yolları kapı-1 ile aynı dizgiler), `calistir(yollar=)`, öz-sınama yardımcıları | G-Ç + sınama |
| 1657 | öz-sınama 6b | md. 123 sınaması |
| 1752, 1773, 1819–1868 | öz-sınama 12 / 12b / 12c; `_alt`, `_agaci_oldur`, `_agac_sil`; sürdürme sınaması | sınama / platform |
| 1879 | `__main__`: reconfigure, canlılık, `--yol-sinama` | platform / kanca |

Sonuç: md. 123 dışında ölçüm yolu değişmedi. Parmak izleri ve karar dışı bütün alanlar kapı-1 ile eşit.

## 3. md. 123 (`k6_markov_vekil`, sat. 873–910) — GEÇER
- **Doğruluk.** Yeni dal yalnız `v == 0` ve `len(on) > m` iken çalışıyor. Bu koşul aritmetik olarak yalnız n_v = 3 ve ilk iki sembolün ikisi de harf olduğunda doğar.
  Ayet sabit kümeye giriyor ve `satir`'a eklenmiyor, yani çekiliş yok ve akış değişmiyor. Sonraki ayet (sabit son harf, boşluk) durumundan başlıyor.
  `out` dolumu `v in sabit` koşuluna bağlandı; bu, eski `len(h) ≤ 2` koşulunun üst kümesi.
- **Sentetik sınır vakaları** (S = 4, rastgele P3, B = 400). Her vakada boy doğru, her ayetin son iki harfi sabit, ikinci ayet 61–69 farklı gövde üretiyor. "Tam sabit" sütunu ilk ayetin bütün harflerinin gözlenen hâliyle kaldığını gösterir.

  | Vaka | İlk ayet | Tam sabit? | Yol |
  |---|---|---|---|
  | a | 3 harf, tek sözcük | evet | md. 123 dalı |
  | e | 3 harf, 2 + 1 | evet | md. 123 dalı |
  | b | 3 harf, 1 + 2 (x1 boşluk) | evet | k0 = 0 (genel kural) |
  | g | 3 harf, 1 + 1 + 1 | evet | k0 = 0 |
  | c, c2 | 2 harf | evet | n_v ≤ 2 |
  | f | 1 harf | evet | n_v ≤ 2 |
  | d | **4 harf**, ilk iki sembol harf | evet | k0 = 0 |
  | d2 | 4 harf, 1 + 3 | hayır: 3 farklı gövde, ilk harf sabit | 1 serbest harf |
  | h | 5 harf, 1 + 4 | hayır: 9 farklı gövde | |
  | i | 5 harf, 2 + 3 | hayır: 3 farklı gövde | |
  | j | tek ayetlik parça, 3 harf | evet | |
  | k | ikinci ayet 3 harf | 3 farklı gövde | v > 0 kuralı değişmedi |

  Hata ya da istisna çıkmadı.
- **Kapıyı etkiliyor mu? Hayır.**
  - `d3v_parca` boyu `max(8, …)` ile çekiyor; `ayet_sinirlari` hedefe ulaşana kadar token ekliyor, yani her ayet ≥ L ≥ 8 harf.
  - Son ayet R harf alıyor. R ya parçanın tamamı (≥ 101, `boylar_m1`) ya da kesimden kalan; kalan 1–7 ise önceki ayete katılıyor. Yani son ayet de ≥ 8 harf.
  - Sonek yalnız harf ekliyor. Bu yüzden kapıda n_v ≥ 8 ve yeni dal doğamaz.
  - Kapı-1'de `NotImplementedError` hiçbir yerde yakalanmıyordu: doğsaydı koşu düşerdi, "koşulamayan" diye sayılmazdı. Parmak izlerinin eşit çıkması da bunu doğruluyor.
- **Not (Z-3, önerilen):** md. 123 "üç harfli ilk ayet" diyor. Oysa vaka d (4 harf, ör. 7:1 المص biçimi) ve vaka b / g (3 harf, ilk sözcük tek harf) genel kuralla zaten tam sabit kalıyor.
  Ön-kayıt sat. 1185'teki "etkilenen sûreler listesi (yalnız harf sayısıyla)" ölçütü n_v = 3 değil, **"çekilecek gövde harfi yok"** olmalı: n_v ≤ 2 + (ilk iki semboldeki harf sayısı).
  Bu davranış değişikliği değil; kayıt eksiksizliği sorunu.

## 4. md. 122 — GEÇER
- **Alt süreçte `import aile3_t3_kapi`:**
  - Öz-sınama 12c (argv'de `--ozsinama` varken) geçti: kanca yok, OMP yok, öz-sınama kipi açılmadı.
  - Bağımsız kanıt: `/tmp/den2/sc/md123.py` modülü normal yolla içe aktarıyor ve `KANCA["kurulu"] is False` assert'inden geçiyor.
- **`__main__`:** canlılık sınaması her kipte çalışıyor (öz-sınama ve dumanlar rc 0).
- **Spawn işçisi (`__mp_main__`), pozitif sınama** (`isci_sina.py pozitif`): ana modül kapı dosyası, iki işçi. Her işçide:
  - `__mp_main__.__file__` kapı dosyası;
  - `KANCA.kurulu = true`, `OMP_NUM_THREADS = 1`;
  - `open(notlar/YAPILACAKLAR.md)` → **KÖRLÜK**;
  - `kanca_canlilik()` → `[]`.
- **Negatif sınama:** kanca kurulmamış bir işçide `initargs=(True,)` verildi. `_isci` şu hatayı yükseltti: `RuntimeError: DURDU: işçide körlük kancası canlı değil: ['kanca kurulu değil']`. Yani işçi denetimi boşa dönmüyor.
- **Kur'an kipi için bilgi (Kur'an kipi tasarımına not; bu denetimde bulgu değil):**
  - İçe aktarma OMP değişkenlerini kurmuyor. Kur'an kipi bayt eşitliği için `OMP_NUM_THREADS = 1` değerini numpy'den önce kendisi kurmalı.
  - Kur'an kipi `kosucu` / `_isci` yolunu kullanırsa `modul_denetimi(kapi_kipi=True)`, yüklü `aile3_t3.py`'yi yasak modül sayar.

## 5. Windows benzetimi ve kod incelemesi
- **ntpath** (`_rel_genel(p, ntpath, kn)`):
  - Ters bölü, `/`, büyük harf, `..` ve önek kaçışı doğru sınıflanıyor; öz-sınama 15/15.
  - `veri.\` ve `veri \` (Windows'un sondaki nokta / boşluk kırpması) izin listesinde olmadığı için reddediliyor. İzin listesi mantığı burada koruyucu.
  - `\\?\C:\…`, `\\?\UNC\localhost\C$\…`, `\\localhost\C$\…` ve `\\.\C:\…` önekleri ise None dönüyor, yani "depo dışı, izinli" (Z-7).
  - 8.3 kısa adlar (`KULLAN~1`) benzetimde None dönüyor. Gerçek Windows'ta `realpath` var olan yolu uzun ada çözdüğü için muhtemelen yakalanır; sınanmadı.
- **taskkill / CREATE_NEW_PROCESS_GROUP** (sat. 1776–1812):
  - `_alt` POSIX'te `start_new_session`, Windows'ta `CREATE_NEW_PROCESS_GROUP` kullanıyor.
  - `_agaci_oldur` `taskkill /F /T /PID` çağırıyor, rc ≠ 0 ise `p.kill()`. Ardından `p.wait()` ve 1 sn bekleme var.
  - venv başlatıcısı → gerçek python → spawn işçileri zinciri `/T` ile bütünüyle ölür.
  - Hata yok. Yalnız öldürülen işçinin `.tmp` dosyası Windows'ta bir süre kilitli kalırsa sürdürmedeki `os.remove` (sat. 1229) WinError 32 ile düşebilir. Bu yanlış bir "geçmedi" üretir, güvenlik sorunu değil.
- **Windows'ta sınanamayan riskler ve kullanıcı dumanının (kılavuz Bölüm 2) bunları yakalayıp yakalamadığı:**

  | Risk | Yakalanır mı? |
  |---|---|
  | Depo içi venv (Z-1) | **Evet, 2.1 ilk satırda** düşer. Ama kılavuzla koşu hiç başlayamaz. |
  | Kanca Windows'ta açık kalırsa (yol çözümü) | Evet: her komutun başındaki canlılık sınaması, 2.3'te işçide de. |
  | Bayt eşitliği Linux ↔ Windows (ulp) | Kısmen. 2.2 9 koşulun hepsini ve güç D3'ü küçük R / B ile kapsar. Güç D1 / D2 ve seyrek `floor` dönmeleri dumanda görünmeyebilir. Dağılım aynı kalır. Kalan risk kayda geçmeli. |
  | spawn + venv başlatıcısı, taskkill | Evet: 2.1 öz-sınama 13 (`--isci 2` + taskkill + sürdürme) ve 2.3. |
  | CRLF / bağımlılık SHA | Evet: koşu başında DURDU. |
  | Öksüz işçiler (PDEATHSIG yok) | Hayır; işletim konusu (K-5). |
  | 2,5 sn'den uzun dosya kilidi | Hayır. Tam koşuda düşer, md. 118 ile sürer. |
  | Ctrl+C / konsol kapatma | Hayır; zararsız (sürdürme). |
  | PowerShell borusunun kodlaması (Tee-Object) | Hayır. Bölüm 4'te görünür, yalnız görüntü (K-6). |
  | `\\?\` / UNC kaçışı | Hayır. Yalnız kasıtlı kodla doğar (Z-7). |
  | Python 3.13.18 Windows ikilisi | Evet: 1.3 son komut ve `ortam_denetimi`. |

## 6. Kılavuz (`notlar/KAPI_KOSU_KILAVUZU.md`) — ayrı bölüm aşağıda (K-1…K-9)

## 7. Ön-kayıt 4.3 ile kod uyumu
- Uyumlu olanlar:
  - §3.3 kanca yeri, canlılık ve sınır beyanı;
  - §9.2 (v) md. 123 koşulu ("aritmetikle yalnız n_v = 3 ve ilk iki sembol harf");
  - §12 spawn, platform kaydı, Windows uyarlamaları;
  - §13 madde 2b Y-10;
  - §16.2 sayıları (3 447 / 2 592; 196cdf34… / 036f9994…; ca1cc723…);
  - §3.1 SHA.
- **Uyumsuz:**
  - §12 ve §13'teki `.venv-kapi\Scripts\python.exe betikler\…` komutları depo içi venv'i varsayıyor (sat. 1446, 1459, 1483, 1858; ayrıca `requirements_kapi.txt` sat. 2) → Z-1.
  - §12 ve günlük Bölüm 2 Y-4: "havuz takılmaz" yalnız görev hataları için doğru → Z-4.
  - Sat. 1185 liste ölçütü → Z-3.

---

## Bulgular

### Z-1 — ENGELLEYİCİ (her platform): depo içindeki `.venv-kapi` kancaya takılıyor; kılavuzdaki düzenle hiçbir kip koşamaz
- **Kanıt.** Kopyada `/tmp/den2/kopya/.venv-kapi` (site-packages içinde numpy 2.5.3 / scipy 1.18.1) ile `--duman` koşuldu. Sonuç rc 1:
  `ortam_denetimi → import scipy → get_data → _kanca → PermissionError: KÖRLÜK: … '.venv-kapi/lib/python3.13/site-packages/scipy/__init__.py'`.
  - Kanca modül düzeyinde (sat. 246) numpy'den sonra, scipy'den **önce** kuruluyor. Tembel yüklenen her saf Python modülü io.open_code ile açılıyor; `numpy.random` gibi numpy alt modülleri de bunlara dahil.
  - Yol depo içinde ve izin listesinde değil, bu yüzden ret ediliyor.
  - ntpath benzetimi Windows yolu için de aynı ret sonucunu verdi.
  - Öz-sınama 12b'nin kopyasında venv yoktu; Linux ortamında paketler depo dışında (`/usr/local`). Hata bu yüzden görünmedi.
  - Kılavuz 1.3 (`uv venv .venv-kapi`, depo kökünde), 1.5 (`$PY = ".\.venv-kapi\…"`) ve Bölüm 4 bu düzeni kuruyor. Ön-kayıt §12 / §13 de aynı komutu yazıyor.
- **Etkisi.** Fail-closed çalışıyor: Kur'an verisine dokunulmaz, kullanıcı 2.1'de rc 1 görüp durur. Ama kapı koşusu belgelendiği biçimde hiç başlayamaz.
- **Düzeltme (yönetici kararı; Seviye 1 belge düzeltmesi olarak önerilir):**
  - **(a) Önerilen; kod değişmez, SHA 46f666cf kalır.** Sanal ortam depo **dışında** kurulur, ör. `uv venv "$HOME\kapi-venv" --python 3.13.18` ve `uv pip install --python "$HOME\kapi-venv" -r requirements_kapi.txt`.
    Ardından `$PY = "$HOME\kapi-venv\Scripts\python.exe"`, Bölüm 4 komutu da aynı yolla. Ön-kayıt sat. 1446 / 1459 / 1483 / 1858 ve `requirements_kapi.txt` sat. 2 aynı biçimde düzeltilir.
    Bu düzen, Linux referansının üretildiği düzenle aynı: paketler depo dışında.
  - (b) Kodda `sys.prefix` / site-packages yolları izinliye alınır. SHA değişir ve tam yeniden denetim gerekir; önerilmez.
  - Hangisi seçilirse seçilsin, kılavuza bir uyarı eklenmeli: "projenin depo içindeki `.venv`'i de kullanılmaz".

### Z-2 — ENGELLEYİCİ (kılavuz): SHA yer tutucusu doldurulmamış → K-1

### Z-3 — ÖNERİLEN: md. 123 listesinin ölçütü
Madde 3'teki nota bakın. Ön-kayıt sat. 1185'e şu cümle eklenmeli: "Gövdesinde çekilecek harf kalmayan ilk ayetler (n_v ≤ 2 + ilk iki semboldeki harf sayısı) de gözlenen hâliyle kalır; liste bunların hepsini içerir."
Kur'an kipi listesi bu ölçütle çıkarılmalı. Ölçüt yalnız harf sayısına dayanıyor; harf dağılımına bakılmıyor.

### Z-4 — ÖNERİLEN / BİLGİ: işçi önyükleme hatasında spawn havuzu sonsuza dek bekler
- **Kanıt.** Denetçi koşum düzeneğinin bir hatası (işçi `__mp_main__`'i bulamadı) gerçek bir koşuyu 10 dakika boyunca hiçbir çıktı vermeden beklemede tuttu. `multiprocessing.Pool` önyüklemede ölen işçiyi sürekli yeniden başlatıyor. `_durdu` / `ISCI_DURUM` yalnız **görev içindeki** hataları kapsıyor.
- **Kapıda nasıl doğar?** İşçiler yalnız havuz açılırken kurulur; dolayısıyla risk ancak bir işçi ölüp yeniden başlatılırsa doğar. O sırada `aile3_t14_guc.py` değişmişse işçi modül yüklenirken `SystemExit` alır ve koşu DURDU demek yerine takılır.
- **Düzeltme.** Kod değişikliği önerilmez. Kılavuz Bölüm 4'e bir cümle yeter: "30 dakikadan uzun süre yeni satır gelmezse ve Görev Yöneticisi'nde python CPU kullanmıyorsa koşuyu kapatıp aynı komutla sürdürün, yöneticiye yazın." Ön-kayıt sat. 27'deki "havuz takılmaz" ifadesi "görev hatasında havuz takılmaz" diye daraltılmalı.

### Z-5 — ÖNERİLEN: Windows ile Linux arasındaki kalan bayt eşitliği riski kayda geçmeli
Çapraz parmak izi yalnız küçük R / B ile koşuluyor ve güçte yalnız D3'ü kapsıyor. Eşitlik güçlü bir kanıt ama tam koşunun bayt eşitliğini garanti etmez.
§17 ön şart 15 sorulurken kullanıcıya şu bilgi verilmeli: "parmak izi eşit + dağılım aynı; bayt eşitliği garanti değil".

### Z-6 — BİLGİ: Python 3.13.18'in Windows ikilisi
Bu ortamdaki uv 0.11.32'nin indirme listesinde Windows için en yüksek sürüm 3.13.14. Kullanıcının kuracağı yeni uv'de 3.13.18 olup olmadığı doğrulanamadı.
Kılavuz 1.3 "bulunamadı → dur" diyor, bu doğru. Sürüm değişikliği gerekirse Seviye 3 kararı olur (§12).

### Z-7 — BİLGİ: Windows'ta kancanın bilinen kaçışları
`\\?\` önekli yollar, UNC yönetim paylaşımları (`\\localhost\C$\…`) ve `\\.\` önekli aygıt yolu depo dışı sayılıyor. Kod bu yolları hiç kurmuyor; yalnız kasıtlı kodla doğarlar.
Ön-kayıt §3.3'teki "kapsam dışı" cümlesine "Windows'ta `\\?\` / UNC / `\\.\` önekli yollar" eklenmeli.
Ters yönde bir bilgi daha: cwd depo dışındayken bile, adı bir depo dosyasıyla eşleşen göreli yol reddediliyor (sınandı). Bu yanlış pozitif üretir ama güvenli yönde.

### Z-8 — BİLGİ: artık geçici dizin
`/tmp/kapi_oz_ne5raat6` denetçinin kapı-1 koşusundan kalmış; kapı-2 öz-sınaması artık bırakmıyor (`gecici_dizin_silindi: true`). Depo dışında, zararsız.

---

## Kılavuz hataları (`notlar/KAPI_KOSU_KILAVUZU.md`)
| # | Bölüm (satır) | Önem | Ne yanlış | Düzeltme |
|---|---|---|---|---|
| K-1 | Başlık sat. 4; 1.2 sat. 32 | **engelleyici** | `KAPI2_SHA` yer tutucusu duruyor. Kullanıcı 1.2'de karşılaştırma yapamaz. Başlıktaki "Bölüm 3'teki denetim komutu" ifadesi de yanlış; denetim 1.2'de. | `46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4` yazılır; "Bölüm 1.2" denir. |
| K-2 | 1.3 sat. 50–52; 1.5 sat. 70; 4 sat. 135 | **engelleyici** | Depo içi `.venv-kapi` (Z-1). | Venv depo dışında; komutlar `$HOME\kapi-venv` ile. |
| K-3 | 1.2 sat. 30–37 | önerilen | Yalnız kapı dosyasının SHA'sı denetleniyor. Kapı dosyası son `git pull` ile `-text` kuralıyla yeniden yazıldığı için LF olur ve eşit çıkar. O çekişte değişmeyen eski bağımlılıklar (`aile3_t14_guc.py`, `d3*.json`, `aile3_donusum.json`) ise CRLF kalmış olabilir. Kullanıcı 1.2'yi atlar ve 2.1 `DURDU: betikler/aile3_t14_guc.py SHA256 … ≠ beklenen` ile düşer. Kurtarılabilir bir durum ama kafa karıştırır. | Kapı dosyası yerine `betikler\aile3_t14_guc.py` (1e8b2cf0…) denetlensin ya da beş dosyanın hepsi ön-kayıt §3.1 ile karşılaştırılsın. |
| K-4 | 1.2 sat. 34–35 | bilgi (güvenli) | `git rm --cached -r -q .; git reset --hard HEAD` yalnız izlenen dosyaları HEAD'den yeniden yazar. İzlenmeyen ve yok sayılan dosyalara (venv, `ciktilar`) dokunmaz. Yerel değişiklik varsa siler; bu yüzden 1.1'deki "git status temiz" şartı zorunlu ve kılavuzda var. Komut depo kökünde verilmeli; 1.2'nin başına `cd` satırı eklenmesi önerilir. | `cd` satırı. |
| K-5 | 4 "Kesinti olursa" sat. 149–151 | önerilen | Ön-kayıt §12'deki "sürdürmeden önce `Get-Process python` ile artık süreç denetimi" adımı kılavuzda yok (öksüz işçi). | Şu satır eklensin: `Get-Process python -ErrorAction SilentlyContinue`; çıktı boş olmalı, değilse `Stop-Process -Name python` ve sonra aynı komut. |
| K-6 | 4 sat. 135 | önerilen | Python UTF-8 yazıyor (sat. 1884). PowerShell borusu (`2>&1 \| Tee-Object`) ise `[Console]::OutputEncoding` ile çözüyor (Türkçe Windows'ta OEM 857). Günlükte ve ekranda Türkçe karakterler ve `≈` bozuk görünür. 5.1'de Tee-Object dosyayı UTF-16 yazar, 7'de UTF-8; `-Append` ile karışabilir. Yalnız görüntü sorunu; çıktı JSON'u etkilenmez. | 1.5'e şu satır eklensin: `[Console]::OutputEncoding = [Text.UTF8Encoding]::new()`. |
| K-7 | 3.1 sat. 107–109 | önerilen | `Select-String "AC Power Setting"` Türkçe Windows'ta hiçbir satır bulmaz; powercfg çıktısı yerelleştirilmiş. | Filtre kaldırılsın ya da `Select-String "0x"` kullanılsın. |
| K-8 | 4 sat. 141; 2.1 sat. 83 | önerilen | Örnek satırda `37/180` yazıyor; gerçek payda 4 500 (9 koşul × 500). Süre biçimi `… sa … dk … sn`. 2.1'deki çıktı JSON biçiminde, yani `"HEPSI_GECTI": true`. | Örnekler düzeltilsin. |
| K-9 | "Sorun çıkarsa" sat. 192–193 | önerilen | Bağımlılık satırı gerçek iletiyle eşleşmiyor; ileti "bağımlılık" kelimesini içermez, `DURDU: <dosya> SHA256 … ≠ beklenen …` biçimindedir. "KÖRLÜK … yalnız tam koşuda çıkarsa" ifadesi yanıltıcı: 2.1 / 2.2'de KÖRLÜK izleme dökümü (Z-1 gibi) de durma sebebidir. Ayrıca `DURDU: körlük kancası bu platformda canlı değil` satırı tabloda yok. | Gerçek iletiler yazılsın. Kural: "komut satırında KÖRLÜK ya da DURDU ile biten her komut → dur, yöneticiye gönder." |

Doğrulananlar (hata yok):
- Duman çıktı dizini: kod `K/ciktilar/aile3/kapi_duman`, `kapi_parmak.py` de aynı dizini okuyor.
- Dosya adları `t3_kapi_duman.json` / `t3_guc_duman.json` / `t3_kapi_onkayit.json` / `t3_kapi_onkayit.gunluk.json` kodla aynı.
- 2.3'teki `Remove-Item` gerekli; olmasa paralel koşu yalnız sürdürme yapardı.
- `kapi_parmak.py` çıkış kodları ve "yok" satırı doğru.
- `ciktilar/aile3/t3_kapi_onkayit*.json` `.gitignore`'a takılmıyor (`git check-ignore` boş).
- `uv pip install --python <venv dizini>` uv'de geçerli (uv 0.11.32 ile denendi).
- `& $PY …; "… $LASTEXITCODE"`, `$env:` ve `Get-FileHash … .Hash.ToLower()` 5.1 ve 7'de geçerli.
- 5.1'deki `NativeCommandError` notu doğru.
- `--isci N` sonucu değiştirmiyor (sınandı).
- Bölüm 4 tek satırlık komutu kodla uyumlu: `AILE3_A1_KAPI_ONAYI`; `--R` / `--B` verilmiyor.

## GEÇER için gerekenler
1. Z-1 / K-2: venv depo dışına alınır. Kılavuz, ön-kayıt §12 / §13 ve `requirements_kapi.txt` yorumu güncellenir. Kod değişmez.
2. K-1: SHA yazılır.
3. Önerilenler (Z-3, Z-4, K-3, K-5…K-9) aynı belge düzeltmesinde yapılabilir. GEÇER için şart değiller.

Denetçi bu belge düzeltmelerini diff ile yeniden sınar. Kapı dosyası 46f666cf… değişmediği sürece kod yeniden denetlenmez.

---

## Ek — belge düzeltmesi yeniden sınaması (1a9cc23d)

**HÜKÜM: GEÇER.** İki engelleyici (Z-1 / K-2 ve K-1) kapandı. Kalan maddeler önerilen düzeyinde (aşağıda E-1…E-5); hiçbiri kapı koşusunu engellemiyor.

**Tarih:** 2026-12-09 (Mercek Oturum 25). **Denetlenen:** commit 1a9cc23d (`git show --stat`: yalnız 6 dosya — `kapi_parmak.py`, kılavuz, KARARLAR, ön-kayıt, bu rapor, `requirements_kapi.txt`). `72a08b93..1a9cc23d` aralığındaki öteki dosyalar (okuma-2 şeması, kuyruk, pano) ara commit'lerden geliyor, bu düzeltmenin parçası değil.
Kapı dosyası `sha256sum` ile ölçüldü: `46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4`. **Değişmedi.** Kod yeniden denetlenmedi.
**Körlük:** `veri/` açılmadı. Depo kopyası `git archive 1a9cc23d -- . ':(exclude)veri'` ile `/tmp/den3/kopya` altına çıkarıldı (kopyada `veri/` yok). `--kapi` / `--guc` başlatılmadı. `turkce_denetim.py` / `anahtar_denetim.py` koşulmadı: ikisi de `veri/` okuyor ve commit `tablolar/`'a dokunmuyor. Depoya yazılan tek şey bu ek. `git status` temiz kaldı.

### 1. Z-1 kapandı mı — EVET
| Koşu (cwd `/tmp/den3/kopya`, `PYTHONHASHSEED=0 PYTHONUTF8=1`) | Sonuç |
|---|---|
| Depo **dışı** yalıtılmış venv `/tmp/den3/kv2` (sistem paketleri kapalı; numpy 2.5.3 / scipy 1.18.1 venv'in kendi site-packages'ına kopyalandı = Windows'taki `$HOME\kapi-venv` düzeninin benzeri), `--ozsinama` | **rc 0**, `"HEPSI_GECTI": true`, 4 dk 41 sn, stderr'de KÖRLÜK yok |
| Aynı venv, `--duman --R 2 --B 9 --isci 1` | **rc 0**; son satır `[kapi] birim (9, 1) bitti (8.0 sn) — 18/18; geçen 0 sa 01 dk 57 sn; kalan ≈ 0 sa 00 dk 00 sn` |
| Aynı venv, `--duman --guc --R 1 --B 9 --diller 3` (kılavuz 2.2'nin ikinci satırı) | **rc 0** |
| `python3 betikler/kapi_parmak.py /tmp/den3/kopya/ciktilar/aile3/kapi_duman` | `EŞİT t3_kapi_duman.json [kosullar] 95d788206abb0180…`, `EŞİT t3_guc_duman.json [tablo] c59e30a81cc07366…`, `SONUÇ: Linux ile bayt eşit`, rc 0. `kosullar` kanonik SHA'sı betikten bağımsız olarak da hesaplandı: `95d788206abb01803ff8253cdcb1df54da13f2e2d472238bf3359f16c2097f7b` |
| Depo **içi** venv `/tmp/den3/kopya/.venv-kapi` (aynı paketler), `--ozsinama` ve `--duman --R 2 --B 9 --isci 1` | İkisi de **rc 1**, `PermissionError: KÖRLÜK: kapı dosyası depo içinde '.venv-kapi/lib/python3.13/site-packages/scipy/__init__.py' dosyasını açamaz …`. Kılavuz 1.2'deki uyarı ("depo içindeki bir ortamı kapının körlük kilidi reddeder") doğru. Kopyadaki venv sınamadan sonra silindi. |

`--system-site-packages` ile kurulan venv yerine yalıtılmış venv seçildi, çünkü Windows'taki düzeni (paketler venv'in içinde, venv depo dışında) birebir benzetiyor. Sistem paketleriyle kurulan venv'de paketler zaten `/usr/local` altında kalırdı; o düzen kanıt değeri düşük olurdu.

### 2. `kapi_parmak.py --dosyalar` — GEÇER
- **Salt okur:** `strace -f -e openat,open,rename,unlink,mkdir` ile koşuldu. Yazma, oluşturma, silme ya da yeniden adlandırma çağrısı **0**. `veri/` erişimi **0**. `git status` değişmedi. rc 0, `SONUÇ: 7 dosyanın hepsi eşit`.
- **Liste eşitliği:** `DOSYALAR` sözlüğü, kapı dosyasının `BAGIMLILIK` (4) ve `OZSINAMA_BAGIMLILIK` (2) sözlükleri ile kapının kendi SHA'sının birleşimine **eşit** (7 öğe; iki dosyadan ayrı ayrı yürütülerek karşılaştırıldı). Diskteki 7 dosyanın SHA'sı da beklenenle eşit. `M1` yolu iki dosyada aynı.
- **CRLF:** `/tmp/den3/crlf` kopyasında `aile3_t14_guc.py` CRLF'ye çevrildi → `FARKLI betikler/aile3_t14_guc.py`, `SONUÇ: 1 dosya FARKLI …`, rc 1. Kapı dosyası da çevrildi → 2 FARKLI, rc 1.
- **Eksik dosya:** `d3b.json` silindiğinde `FileNotFoundError` izleme dökümü çıkıyor ve rc 1 dönüyor. Güvenli yönde kapanıyor, ama ileti "FARKLI" değil (E-2).

### 3. Kılavuz ↔ kod tutarlılığı
- **Bayraklar ve dosya adları:** `--ozsinama`, `--duman`, `--R`, `--B`, `--isci`, `--guc`, `--diller`, `--kapi`, `AILE3_A1_KAPI_ONAYI=evet`, `--dosyalar`, `ciktilar\aile3\kapi_duman`, `t3_kapi_onkayit(.gunluk).json`, `ara\t3_kapi` kodla aynı. Bölüm 4'te `--R` / `--B` verilmiyor; doğru, çünkü kod bu durumda DURDU verir.
- **4 500 birim:** `KAPI_R0 = 500` × 9 koşul = 4 500.
- **İlerleme satırı:** kılavuzdaki örnek `[kapi] birim (3, 120) bitti (17.4 sn) — 912/4500; geçen 1 sa 12 dk 05 sn; kalan ≈ …`, kodun sat. 1255–1256 ve `_sure_yaz` biçimiyle aynı; gerçek koşu satırıyla da karşılaştırıldı.
- **Öz-sınama çıktısı:** kod `indent=1` ile yazıyor ve gerçek çıktıda `"HEPSI_GECTI": true` görünüyor (2.1 doğru).
- **Sorun tablosu:** satırlardaki ileti metinleri kodla birebir eşleşiyor: `DURDU: ortam {…} ≠ ön-kayıt §12` (sat. 297), `DURDU: PYTHONHASHSEED=0 gerekli` (295), `DURDU (md. 119): bağımlılık SHA'ları koşu sırasında değişti` (1283), `DURDU (md. 118)` (1212–1234), `DURDU: körlük kancası bu platformda canlı değil` (1890), `KÖRLÜK:` (168). SHA satırının kapsamı için bkz. E-3.
- **Bölüm iç göndermeleri:** 1.1 / 1.2 / 1.3 / 1.4 / 1.5 hepsi doğru bölüme gidiyor. Tek istisna betik iletisi (E-1).
- **K-1:** SHA başlıkta tam olarak yazılı. "Bölüm 1.4 denetler" doğru.
- **Ön-kayıt 4.3.1:** `.venv-kapi` geçişi **0**. `requirements_kapi.txt` ve kılavuzda da 0; kılavuzdaki tek `.venv` geçişi "projenin mevcut `.venv`'ine dokunmuyoruz" cümlesi. §12, §13 madde 1 ve §17 madde 7'nin hepsi `$HOME\kapi-venv` (depo dışı) diyor.
- **md. 124 ↔ ön şart 15:** tutarlı. md. 124 KARARLAR'ın son maddesi (123'ten sonra, boşluksuz). Kullanıcının sözü tırnak içinde, seçenekler ve yönetici eğilimi yazılı. Ön şart 15 "KAPANDI (md. 124 …)" olarak işaretli. §12'ye md. 124 cümlesi eklendi. Kılavuz sat. 8 ve 193 de md. 124'e uyuyor. Not: kullanıcının sözünün özgün kaydı (sohbet) buradan doğrulanamıyor; denetim KARARLAR kaydına dayanıyor.

### 4. Önceki raporun öteki maddeleri
| Madde | Durum |
|---|---|
| Z-1 / K-2 | **Kapandı** (madde 1) |
| K-1 / Z-2 | **Kapandı** |
| Z-3 | **Kapandı.** Sat. 1191'e "çekilecek gövde harfi kalmayan ilk ayet … 4 harfli المص biçimi de" ölçütü eklendi; kuralın değişmediği yazılı |
| Z-4 | **Kısmen.** Kılavuza 30 dk uyarısı eklendi. Ön-kayıt sat. 30'daki "(havuz takılmaz)" ifadesi **daraltılmadı** (E-4) |
| Z-5 | **Kapandı** (md. 124; "çapraz parmak izi tek başına yetmez") |
| Z-7 | **Kısmen.** Cümle §3.3 yerine §12'ye eklendi. `\\.\` önekli aygıt yolu eksik (E-5) |
| K-3 | **Kapandı.** Adım 1.4 artık 7 dosyayı denetliyor |
| K-4 | **Kapandı.** 1.4'te `cd` satırı var |
| K-5 | **Kapandı** |
| K-6 | **Kapandı.** `OutputEncoding` hem 1.3'te hem Bölüm 4'te var |
| K-7 | **Kapandı.** Filtre kaldırıldı; AC / DC açıklaması powercfg çıktı düzeniyle uyumlu |
| K-8 | **Kapandı** |
| K-9 | **Kapandı.** Genel kural (DURDU / KÖRLÜK → dur) sat. 13'te; iletiler gerçek. Küçük kapsam notu E-3'te |

### Kalan bulgular (hepsi önerilen; GEÇER'i engellemez)
| # | Dosya (satır) | Ne yanlış | Düzeltme |
|---|---|---|---|
| E-1 | `betikler/kapi_parmak.py` sat. 12 ve **44** | Kullanıcıya görünen ileti `kılavuz 1.2'deki yeniden çıkarma adımını uygulayın` diyor. Kılavuz yeniden numaralandı: 1.2 artık uv / venv kurulumu, yeniden çıkarma adımı **1.4**. Kılavuz metni adımı doğru yerde tarif ettiği için zarar yok, ama kullanıcı ileti yüzünden 1.2'ye dönebilir. | İki yerde "1.2" → "1.4". Salt okur araçta ileti onarımı; Seviye 1, sonucu etkilemez. **Koşudan önce yapılması önerilir.** |
| E-2 | `kapi_parmak.py` `dosya_denetimi` | Eksik dosyada iz dökümü çıkıyor (rc 1, güvenli yönde). | İsteğe bağlı: `FileNotFoundError` → `FARKLI (yok)`. |
| E-3 | Kılavuz sat. 202 | Satırdaki desen `DURDU: betikler/… SHA256 …`. Oysa kodun iletisi `DURDU: {rel} SHA256 …` ve `rel` `tablolar/…` ya da `notlar/…` de olabilir. | `DURDU: <dosya> SHA256 … ≠ beklenen …`. |
| E-4 | `ONKAYIT_aile3_asama1.md` sat. 30 (günlük, Y-4) | "(havuz takılmaz)" daraltılmadı (Z-4). | "(görev hatasında havuz takılmaz; işçi önyükleme hatasında takılabilir → kılavuz 30 dk kuralı)". |
| E-5 | Ön-kayıt §12 (md. 124 cümlesinin ardı); §17 madde 15 | (i) Z-7 cümlesinde `\\.\` eksik, ve cümle §3.3'teki kapsam dışı listesine (sat. 633) eklenmedi. (ii) Madde 15 "KAPANDI" diye işaretli, ama devamında hâlâ "kullanıcıya sorulur; … önerilir" kipi duruyor. | (i) `\\.\` eklensin, §3.3 sat. 633'ten §12'ye gönderme yapılsın. (ii) Devamı geçmiş kipe çevrilsin. |

**Hata türü notu (araştırma):** E-1, K-1'in aynı türden bir hatası: belge yeniden numaralandı, ama koda gömülü bölüm göndermesi güncellenmedi. Belge yeniden numaralandığında `grep -rn "kılavuz [0-9]"` taraması düzeltme adımına eklenmeli.
Sınama düzeneği `/tmp/den3/` altında (kopya, `kv2` venv, `strace.txt`, `crlf/`).
