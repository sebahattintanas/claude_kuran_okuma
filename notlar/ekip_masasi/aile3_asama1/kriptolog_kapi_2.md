# Kriptolog — kapı dosyası kapı-1 → kapı-2 (Mercek Oturum 25, 2026-12-09)

Girdi: denetim `rapor_aile3_kapi_1.md` (KALIR; Y-1…Y-14), KARARLAR md. 118–123, temsilci notu `temsilci_seviye_25.md`. **Kur'an verisi üzerinde hiçbir ölçüm yok:**
`veri/` açılmadı, `metin_taban` çağrılmadı. Tam `--kapi` / `--guc` başlatılmadı, `AILE3_A1_*_ONAYI` kurulmadı. Commit / push yapılmadı (yönetici yapacak). Etiket: araç onarımı; bulgu değil.

**Dosyalar ve SHA256**
| Dosya | Önce | Sonra |
|---|---|---|
| `betikler/aile3_t3_kapi.py` | kapı-1 `68e5f4e509cbdb36e3f0ff154120fbc4e9ae0b083eef4179d37833e60d83c650` | **kapı-2 `46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4`** (1 937 satır) |
| `notlar/ONKAYIT_aile3_asama1.md` | sürüm 4.2 `7b89fd5462e7…` | **sürüm 4.3 `d29b846f5d19e0a8f50a1cf0fef432edbbf1a0eda13de353dcd4f225e92d62cd`** |
| `requirements_kapi.txt` (yeni) | — | numpy==2.5.3, scipy==1.18.1 (kapı ve yüklediği betikler standart kitaplık dışında yalnız bunları içe aktarır) |

## 1. Y-x → yapılan (satır numaraları kapı-2'de)
| Bulgu | Yapılan | Satır |
|---|---|---|
| Y-1 | `IZINLI_DIZINLER`: `ara/t3_kapi`, `ara/t3_guc`, `kapi_duman` + üst dizinler. Öz-sınama **12b**: (i) süreç içinde tam kip yollarının 25 dizin / dosyası kancadan geçer, 7 komşu yol geçmez; (ii) depo dışında kurulan **depo kopyasında** (tuzak `veri/kuran_veri.json` vb.; içerik `{"TUZAK": …}`) betik `--yol-sinama` ile tam kip yollarına gerçekten yazar, aynı komutla sürdürür (bayt eşit), güçte 2 spawn işçisi. `--yol-sinama` işaret dosyası olmayan dizinde (gerçek depo) DURUR. | 100, 1366 (`kosu_yollari`), 1415, 1437, 1465, 1893 |
| Y-2 | `K` realpath; `_rel_genel(p, pm, kn)` normcase + `os.sep`; izin kümeleri / modül listeleri normcase'li; çözülemeyen yol reddedilir. **Canlılık** (`kanca_canlilik`): veri/ yolu yalnız kanca fonksiyonuna; `notlar/YAPILACAKLAR.md` `open` / `io.open_code` / `os.open`, depo kökü `os.open`, POSIX'te dir_fd ve dir_fd + '..' → hepsinde KÖRLÜK PermissionError beklenir; `__main__` başında ve her işçide; tutmazsa DURUR. `ntpath_sinamasi`: 15 Windows yolu (ters bölü, '/', büyük harf, '..', önek kaçışı, depo dışı) doğru; kapı-1 mantığı 8 yasak yolu kaçırırdı. | 52, 109–150, 171–235, 1383, 1888 |
| Y-3 | Dizin fsync'i yalnız `os.name == "posix"`; `newline="\n"`, UTF-8; `os.replace` WinError 5 / 32'de 5 × 0,5 sn. Öz-sınama yazımı da `newline="\n"`. | 305–327, 1859 |
| Y-4 | `mp.get_context("spawn")` her platformda; `initargs=(KANCA["kurulu"],)`; `_isci_baslat` prctl yalnız Linux, kanca canlılığı; işçide durma RuntimeError (`_durdu`; havuz takılmasın). | 1167–1200, 1264 |
| Y-7 | `_alt`: `PYTHONUTF8=1`, POSIX yeni oturum / Windows `CREATE_NEW_PROCESS_GROUP`; `_agaci_oldur`: POSIX killpg SIGKILL, Windows `taskkill /F /T` (olmazsa `Popen.kill()`); çıktılar `decode("utf-8", "replace")`; `_agac_sil` (rmtree yerine). | 1776–1812, 1827 |
| Y-8 | `ortam` = python, numpy, scipy, `platform`, `makine`; SHA'ya girer (platform değişirse sürdürme durur); katı denetim yalnız üç sürüm. Gerekçe: denetçi önerisi; `kosullar` / `tablo` parmak izleri yapılandırmayı içermediğinden çapraz karşılaştırma etkilenmez. Aynı platform şartı kullanıcıya (ön-kayıt §17 ön şart 15). | 290–299 |
| Y-9 | Göreli yolda '..' reddi; göreli yol depo kökü + ataları + izinli dizinler üzerinden de çözülür (var olan depo dosyasına düşerse ret); depo kökü açılamaz. Kalan sınırlar §3.3'te. | 155, 171–188 |
| Y-10 | Birleştirmeden önce `bagimlilik_kaydi() == yap["bagimliliklar"]`. | 1282 |
| Y-11 | `__main__` başında stdout / stderr `reconfigure(utf-8, errors="replace")`. | 1882 |
| md. 122 | `_KIP_SURECI = __name__ in ("__main__", "__mp_main__")`: OMP, `dont_write_bytecode`, kanca yalnız bunlarda; `OZSINAMA_KIPI` de buna bağlı. Öz-sınama **12c**: alt süreçte `import aile3_t3_kapi` (argv'de `--ozsinama` ile) → kanca yok (var olmayan `veri/__kanca_yok_deneme__` FileNotFoundError verir; hiçbir dosya açılmaz), OMP kurulmadı, öz-sınama kipi kapalı, çekirdek erişilebilir. | 44–55, 246, 1497 |
| md. 123 | `k6_markov_vekil`: kapı-1 `NotImplementedError` veriyordu (kural genel olarak doğru davranmıyordu; md. 122 ile Kur'an kipi bu fonksiyonu kullanacak) → ilk ayet `sabit` kümesine, çekiliş yok, gözlenen harfler yazılır. Kapıda doğmaz; öz-sınama **6b** sınar. **Denetçinin bakması istenir** (ölçüm satırı). | 862–910, 1660–1670 |
| Y-5, Y-6 | md. 120 / `.gitattributes` ile kapandı; kapı tarafında `requirements_kapi.txt` ve §12 metni. | — |
| Y-12, Y-13, Y-14 | Kod değişmedi; Y-12 işletim notu §12'de. | — |
| Ek (Y-7 ile görüldü) | Kapı-1 öz-sınaması `shutil.rmtree(ignore_errors=True)` ile `/tmp/kapi_oz_*` bırakıyordu (rmtree POSIX'te dir_fd + göreli ad kullanır, cwd depo kökü iken kanca reddeder). `/tmp/kapi_oz_ne5raat6` denetçinin koşusundan kalma (bu oturumda silinmedi). Kapı-2: mutlak yollarla silme, `gecici_dizin_silindi` true. | 1795 |

## 2. Sadakat kanıtı (Linux; kapı-1 = kapı-2)
| Koşu | kapı-1 (/tmp kopyası) | kapı-2 `--isci 1` | kapı-2 `--isci 2` (spawn) |
|---|---|---|---|
| `--duman --R 2 --B 9` (9 koşul) `kosullar` kanonik SHA | 95d788206abb01803ff8253cdcb1df54da13f2e2d472238bf3359f16c2097f7b | **eşit** | **eşit** |
| `--duman --guc --R 1 --B 9 --diller 3` `tablo` kanonik SHA | c59e30a81cc073663ff822e68d47c79e0acef68beb4497775d7825a6eab28e66 | **eşit** | **eşit** |
Tohum sayıları 3 447 / 2 592 (aynı). Kapı dumanında yapılandırma dışındaki **bütün** alanlar kapı-1 ile eşit; yapılandırmada yalnız `bagimliliklar` (kendi SHA), `kapi_surum`,
`ortam` farklı. 1 işçi ile 2 spawn işçisinin çıktı dosyaları bayt eşit (kapı 196cdf34…, güç 036f9994…; kapı-2 46f666cf ile). Karar alanları okunmadı.

## 3. Öz-sınama (`PYTHONHASHSEED=0 python3 betikler/aile3_t3_kapi.py --ozsinama`, cwd depo kökü)
**rc 0, `HEPSI_GECTI` true**, 3 dk 28 sn. 1–11 kapı-1 ile aynı (K6 ret p = 0,5746; Δz 2c7a3aee…). 6b md. 123 geçti. 12: dört yasak dosya engellendi, canlılık hatası yok,
ntpath 15 / 15. 12b: 25 / 7 yol doğru; kopyada 8 tam kip dosyası yazıldı, sürdürme bayt eşit, `.tmp` artığı yok, güç 2 spawn işçisi. 12c geçti. 13: süreç grubu SIGKILL →
sürdürme bayt eşit (2 hazır birim atlandı), paralel (spawn) = seri, yapılandırma / tohum bozulunca durdu, güç dumanı rc 0, geçici dizin silindi (çıktı SHA'sı c081439c… değil,
ca1cc723…: yapılandırmadaki kendi SHA ve platform değişti — beklenen).

## 4. Windows'ta sınanamayan, kalan riskler (açıkça)
Bu ortamda Windows yok; Windows davranışı yalnız `ntpath` benzetimi ve kod incelemesiyle gösterildi. Kapıdan önce Windows'ta `--ozsinama` rc 0 ve iki çapraz parmak izi şart.
1. **Python 3.13.18 Windows ikilisi:** `uv python install 3.13.18`'in Windows için ikili sunduğu doğrulanmadı (python.org'da yalnız kaynak).
2. **Bayt eşitliği Linux ↔ Windows garanti değil:** `lognormal`, `normal`, `dirichlet` / gamma, `exp` / `log` platformun matematik kitaplığına bağlı; 1 ulp fark `floor`'u çevirebilir. Çapraz parmak izi tutmazsa fark kayda geçer, kullanıcıya dönülür (dağılım aynı, baytlar değil).
3. **`realpath` tuhaflıkları:** `\\?\` önekli yollar, junction / subst / ağ sürücüsü, OneDrive yer tutucuları. Kanca bu durumda sessizce açık kalmaz — canlılık sınaması **durdurur** — ama koşu hiç başlayamayabilir (fail-closed bedeli).
4. **spawn + venv başlatıcısı:** Windows'ta `.venv-kapi\Scripts\python.exe` ayrı bir başlatıcı süreç açabilir; öz-sınama 13'te `taskkill /T` ağacı öldürür, `Popen.kill()` yedeği yalnız başlatıcıyı öldürür (artık işçi kalabilir). İşçide kanca `__mp_main__` olarak kurulur ve canlılık işçi başlangıcında sınanır — Windows'ta gerçek koşuda görülmedi.
5. **Öksüz işçiler (Y-12):** PR_SET_PDEATHSIG Windows'ta yok; ana süreç Görev Yöneticisi ile öldürülürse spawn işçileri yaşayabilir. Sürdürmeden önce `Get-Process python`.
6. **Dosya kilidi:** yeniden deneme yalnız WinError 5 / 32 ve 2,5 sn; daha uzun antivirüs / OneDrive kilidinde koşu düşer (sürdürme ile devam edilir).
7. **taskkill** yetki / bulunabilirlik varsayıldı; `CREATE_NEW_PROCESS_GROUP` ile Ctrl+C davranışı sınanmadı.
8. **Konsol:** `reconfigure` Python tarafını korur; PowerShell yönlendirmesinin kodlaması sınanmadı (`PYTHONUTF8=1` önerilir).
9. **Kanca sınırları (her platformda):** ctypes ile doğrudan sistem çağrısı, başka bir programın alt süreci, depo dışı kopyalar, depo dışı bir sembolik bağın altından dir_fd ile açılış kapsam dışı (§3.3 beyanı). Windows'ta `os.open` dir_fd desteklemez (o sınama orada atlanır).

## 5. Yöneticiye
- Kapı-2 yeniden denetim ister (Seviye 1 değil: ölçüm satırı md. 123 ve kanca mantığı değişti; denetçi GEÇER'e kadar `--kapi` yok).
- Kullanıcıya gidecek soru (ön-kayıt §17 ön şart 15, yeni): kapı (Windows) ile Kur'an koşusunun aynı platformda yapılması şartı mı, yoksa çapraz parmak izi eşitliği şartı mı.
- Sınama artıkları yalnız `/tmp/k1*`, `/tmp/k2*` (depo dışında); depoya yazılan: kapı dosyası, ön-kayıt, `requirements_kapi.txt`, bu kart.
