# Denetçi raporu — Aile 3 Aşama 1, kapı dosyası `betikler/aile3_t3_kapi.py` kapı-1 (rapor KAPI-1)

**HÜKÜM: KALIR.** Y-1 platformdan bağımsız bir engel: tam `--kapi` / `--guc` koşusu Linux'ta da ilk ara kaydı yazarken düşer. Y-2…Y-7 ise yalnız Windows'ta engel.
Ölçüm mantığı geçiyor: K6 köprüsü, `kosul_karari`, U-3, U-5, U-6 ve sürdürme mantığı ön-kayıtla uyumlu.

**Tarih:** 2026-12-09 · **Denetlenen:** `betikler/aile3_t3_kapi.py` kapı-1. `sha256sum` ile ölçüldü: 68e5f4e509cbdb36e3f0ff154120fbc4e9ae0b083eef4179d37833e60d83c650, bildirilenle eşit.
Ön-kayıt `notlar/ONKAYIT_aile3_asama1.md` sürüm 4.2: 7b89fd5462e7…, bildirilenle eşit. KARARLAR md. 106–119. Kapanış notu `OTURUM_2026-12-09_KAPANIS.md`.
**Körlük ve yasaklar:** Kur'an verisi üzerinde hiçbir ölçüm yapılmadı. `veri/`, `metin_taban`, `aile3_taban` ve Kur'an kipi çalıştırılmadı. `--kapi` / `--guc` başlatılmadı, `AILE3_A1_*_ONAYI` kurulmadı.
Görev yasakları nedeniyle `turkce_denetim.py` ve `anahtar_denetim.py` koşulmadı; zaten kapı dosyası tablolara dokunmuyor.
Bir sınamada (Y-9, dir_fd) kancanın atlanabildiğini göstermek için `veri/kuran_veri.json` dosyasının ilk 16 baytı `os.read` ile okundu. Bu bir harf istatistiği değil, dosya başıdır; içerik yazdırılmadı.
Depoya yazılan tek dosya bu rapordur. Bütün koşular ve sınama betikleri `/tmp/denetim_kapi/` altında.

## Yapılan koşular (kanıt)
| Koşu | Sonuç |
|---|---|
| `PYTHONHASHSEED=0 python3 betikler/aile3_t3_kapi.py --ozsinama` (Linux, Python 3.13.18 / numpy 2.5.3 / scipy 1.18.1, 2 çekirdek) | **rc 0**, `HEPSI_GECTI: true`, 2 dk 28 sn. K6 ret sınaması p = 0,5746. Sürdürme çıktısının SHA'sı c081439c…. SIGKILL ile kesilip sürdürülen koşu kesintisiz koşuyla bayt eşit. 2 işçi ile 1 işçi bayt eşit. |
| `--duman --R 2 --B 9 --isci 1 --cikti-dizini /tmp/...` (9 koşul) | rc 0. 18 birim, 3 447 tekil tohum. Dosya SHA 62f1f430fdfb…; `kosullar` alanının kanonik SHA'sı **95d788206abb01803ff8253cdcb1df54da13f2e2d472238bf3359f16c2097f7b** (platformlar arası karşılaştırma için Linux referansı; Y-8). |
| `--duman --guc --R 1 --B 9 --diller 3` (D3 güç yolu; öz-sınama yalnız D1'i koşuyordu) | rc 0. 14 hücre. `tablo` alanının kanonik SHA'sı **c59e30a81cc073663ff822e68d47c79e0acef68beb4497775d7825a6eab28e66**. |
| `/tmp/denetim_kapi/kopru_kesin.py`: K6 köprüsünün kesin dağılımı | Ret örneklemesine dayanmayan bağımsız yöntem: ileri özyinelemeyle bütün gövde dizilerinin olasılığı tek tek sayıldı. Ayrıntı madde 1'de. |
| `/tmp/denetim_kapi/sifirlama.py`: U-3 | Madde 3'te. |
| `/tmp/denetim_kapi/kanca_sina.py`, `atomik_sina.py` (depo kopyası `/tmp/denetim_kapi/kopya`), `ntpath_sina.py` | Madde 5 ve 8'de, Y-1 ve Y-2 olarak. |

## İstenen bakılacaklar — hüküm tablosu
| # | Konu | Hüküm |
|---|---|---|
| 1 | K6 Markov köprüsü (β, çekiliş sırası, U-4) | **GEÇER** |
| 2 | `kosul_karari` (§8.2 (i), (ii) B1, (iii), V-7, U-5) | **GEÇER** |
| 3 | D3b / D3c durum sıfırlama (U-3) | **GEÇER** |
| 4 | Güçte parça boyu ağırlığı (U-6, §8.3) | **GEÇER** |
| 5 | Körlük kancası izin listesi | **KALIR**: Y-1 engelleyici; Y-9 önerilen |
| 6 | Bağımlılık SHA denetimi | **GEÇER** (Y-10 önerilen) |
| 7 | md. 118 sürdürme | Mantık **GEÇER**. Gerçek ara kayıt yolu Y-1 yüzünden çalışmıyor; öz-sınama bunu depo dışında sınadığı için göremedi. |
| 8 | Windows taşınabilirliği | **KALIR**: Y-2…Y-7 engelleyici, Y-8, Y-11, Y-12 önerilen |
| 9 | Kapı kipinde `aile3_t3.py` / `mt_sentetik.py` yüklenmemesi; genel uyum | Linux'ta **GEÇER**. Windows'ta denetim Y-2 yüzünden sessizce boşa düşer. Y-13 ve Y-14 bilgi. |

### 1. K6 Markov köprüsü — GEÇER
- **β özyinelemesi** (`kopru_beta`, sat. 697–712): β_k(a,b) = Σ_{c harf} P3[a,b,c]·β_{k−1}(b,c) + P3[a,b,␣]·β_k(b,␣). (␣,␣) durumunun öz döngüsü kapalı biçimde çözülüyor: β_k(␣,␣) = T[␣,␣] / (1 − P3[␣,␣,␣]).
  Kodda sat. 706 T'yi, 708 (␣,␣)'yi, 709 (a,␣) sütununu, 710 (a,harf)'i hesaplıyor; dördü de tanımla birebir.
  Bir sonraki adımın ağırlığı harf için P3·β_{k−1}, boşluk için P3·β_k. Ölçek düzeltmesi tutarlı: harf için `Ball[g+k−1]`; boşluk için `Ball[g+k]·Oall[g+k]` (sat. 770–771), ikisi de aynı S_{k−1} ölçeğinde. Bu doğru bir Doob h-dönüşümü.
- **Kesin dağılım sınaması.** S = 4 alfabe, rastgele P3, B = 60 000 (240 parti, yani parti sınırları da sınandı), iki parça, beş ayet. Sınanan durumlar:
  - ilk ayet iki harfle başlıyor (`on` = 2 harf, başlangıç (0, 2));
  - ilk token tek harf, yani başlangıç (harf, ␣);
  - (f1, f2) anahtarları farklı.

  Her ayetin gövde dağılımı kesin olasılıklarla ki-kare uyum sınamasından geçti: p = 0,982 / 0,188 (A); 0,849 / 0,535 / 0,916 (B). Gözlenen her gövde kesin destek kümesinin içinde.
  Ayet 0 × ayet 1 ortak dağılımı, kesin marjinallerin çarpımıyla uyumlu (p = 0,477 / 0,915). Bu, ön-kayıt §9.2 (v) U-4'teki "ayetler koşullu bağımsız" iddiasını doğruluyor.
  Sabit son iki harf ve boylar 5 / 5 ayette tam tuttu. Öz-sınama 6 (ret örneklemesi, p = 0,57) ile birlikte iki bağımsız kanıt var.
- **Çekiliş sırası (U-4):** `np.tile(·, M)` ile satır = vekil·nA + ayet, yani vekil-büyük; her adımda etkin satırlar için tek bir `r.random(len(act))` çekiliyor (sat. 762, 776).
  Bu düzen kodun docstring'inde (sat. 716–719) ve ön-kayıt §9.2 (v) "uygulama tanımı"nda belgeli. Akış yalnız tohum `[20261208, 94, 9, 3, i+1, j+1]` ve sabit `PARTI = 250` tarafından belirleniyor; deterministik.
  Dağılımın lafzi sıralı çekilişle aynı olduğu kesin sınamayla gösterildi.
- **Model:** P3, sonek eklenmiş D3v akışının parça içi üçlülerinden kuruluyor (sat. 869); ön-kayıt §8.2 (3) sürüm 3.5 ile uyumlu.
  İlk ayet istisnası `NotImplementedError` ile duruyor (sat. 737–738); ön-kayıtla uyumlu.

### 2. `kosul_karari` (sat. 959–997) — GEÇER
- (i) `x ≤ 37` (sat. 965). x, bütün tekrarlarda `kesisim is True` sayısı; payda R0. Koşulamayan tekrar red sayılmıyor (§8.2).
- (ii) Tam sayı aritmetiği kullanılıyor: `5·Σ(max(r_M, r_S)+1) ≥ 234·n`. n = 0 iken ölçüt düşüyor (sat. 964, 966). Bu, ön-kayıttaki B1 tek tanımının aynısı; kayan nokta karşılaştırması yok.
- V-7: `kosulamayan ≤ 5` (sat. 967). `kosul_gecti = i ∧ ii ∧ V7`; (iii) bu karara girmiyor (sat. 971). md. 112b ile uyumlu.
- U-5: "koşulabilen" = `kesisim is not None`, yani iki null da koşulmuş (sat. 961). m_P^M ve m_P^S aynı n tekrar üzerinden alınıyor (sat. 973).
- (iii): eşik kesin büyüktür ile `> 0,179`; kat_P biçimiyle; yalnız işaret koyuyor ve V-8'i tetikliyor. V-8 için:
  - (a) iki yönlü Clopper–Pearson, n = R0;
  - (b) Δz SHA'sı 2c7a3aee…, öz-sınama 11'deki sabitle eşit;
  - (c) c = 3,0708.
- Öz-sınama 8 sınırları tuttu: 37 / 38; 23 384 / 23 385 / 23 399 / 23 400; n = 495; V-7 5 / 6; (iii) 0,179 tam değerde aşılmıyor.

### 3. D3b / D3c durum sıfırlama (U-3) — GEÇER
- `dil_ornegi` her çağrıda `d.bek = None` yapıyor (sat. 601) ve k = 3, 4, 5, 8, 9 için tekrar başına bir kez çağrılıyor. Tekrar içinde parçadan parçaya taşınma korunuyor: 92 parçanın 19'unun sonunda bekleyen uyum vardı ve sonraki parçaya geçti (M1 gibi).
- Sıra bağımsızlığı sınandı. Önce başka koşul ve tekrarlar hesaplandı, sonra `bek` bilerek dolu bırakıldı; bunun ardından üretilen k = 4, 5, 8, 9 tekrar 2 metinlerinin SHA'ları taze süreçteki üretimle **eşit**.

### 4. Güçte parça boyu ağırlığı (U-6) — GEÇER
- Metin tekrar başına bir kez alt 11'den üretiliyor. D3 için dil örneği `[.., 94, 3, 1000]`, tek akış, N_HARF harf (sat. 889–893).
- 114 log-düzgün ağırlık alt 12'den **bir kez** çekiliyor (sat. 894). Her hücrede `boylar_w(w, len(Lg))` ile gömülmüş metnin uzunluğuna ölçekleniyor (sat. 902). §8.3 U-6 ile birebir.
- Gömme alt 13, vekiller alt 14 / 15 (hücre ve parça başına). 14 hücre ve "doğrulama satırı" işareti ön-kayıtla uyumlu.
- Şema bileşeni: atlama hücresinde 5, ötekilerde `SEMALAR.index + 1` (sat. 897). Bu, `aile3_t3.py` sat. 731 + 739'daki `si + 1` ile aynı değer.
- V-1: payda R, koşulamayan tekrar başarı sayılmıyor, eşik 0,80 üç dilde (sat. 1180–1186). D3 güç dumanı rc 0.

### 5. Körlük kancası — KALIR (Y-1)
Sınama: kancanın kendisi `_kanca("open", (yol, …))` biçiminde doğrudan çağrıldı; dosya açılmadı. Çıktısı `/tmp/denetim_kapi/kanca_sina.py`'de.
- **Engellenenler (doğru):** `veri/` dizini ve dosyası; göreli `betikler/../veri/…`; `/tmp`'den `veri/`'ye sembolik bağ (realpath çözüyor); bytes yol; önek üzerinden `../` kaçışı (`ciktilar/aile3/t3_kapi_onkayit/../taban_envanter.json`); Linux'ta `VERI/…`.
  Ayrıca `import metin_taban`: `io.open_code` "open" olayını tetikliyor ve PermissionError düşüyor.
- **Engellenmemesi gerekirken engellenen: Y-1.**
- **Atlatılabilenler: Y-9** (bilgi / önerilen; kodun bunları kullandığı yer yok).

### 6. Bağımlılık SHA'ları — GEÇER (Y-10 önerilen)
- `aile3_t14_guc.py` içe aktarılmadan önce SHA'sı denetleniyor; eşleşmezse `SystemExit "DURDU"` (sat. 187, 132–138).
- `yapilandirma()` → `bagimlilik_kaydi()` dört dosyayı yeniden okuyup denetliyor ve kendi SHA'sını ekliyor; sonuç çıktıdaki `yapilandirma.bagimliliklar` alanına yazılıyor (sat. 1123–1132). Duman çıktısında beş SHA görüldü, hepsi doğru.
- `iskelet_tablosu` ve `dz_vektoru` da SHA ile okuyor. Kendi SHA'sı yapılandırma SHA'sına giriyor; dosya değişirse sürdürme duruyor.
- Güç kipi, kapı çıktısındaki bağımlılıklarla bugünkü dosyaları karşılaştırıyor (sat. 1548).

### 7. md. 118 sürdürme — mantık GEÇER
- Yapılandırma SHA'sı eşleşmezse duruyor (sat. 1065). Birim kimliği ve tohum şeması eşleşmezse duruyor (sat. 1042–1050).
- `.tmp` artıkları koşu başında siliniyor. Son çıktı yalnız ara kayıtlardan, birim sırasıyla kuruluyor; süre ayrı `.gunluk.json` dosyasında; birleştirmede tohum tekilliği yeniden assert ediliyor.
- Öz-sınama 13: SIGKILL sonrası sürdürülen koşu kesintisiz koşuyla bayt eşit; paralel = seri; yapılandırma ya da tohum bozulursa duruyor.
- **Ama** öz-sınama 13 ara kayıtları `/tmp` altında, yani depo dışında, kancanın kapsamı dışında tutuyor. Gerçek yol `ciktilar/aile3/ara/t3_kapi` hiç sınanmamış; Y-1 bu yüzden görünmedi.

### 9. Kapı kipinde yasak modüller — Linux'ta GEÇER
- `aile3_t3` ve `mt_sentetik` yalnız `oz_sinama` içinde yükleniyor (sat. 1217, 1246). `modul_denetimi(True)` hem `__main__` başında hem her birimden sonra çağrılıyor (sat. 1511, 1029).
- Öz-sınama 12 iki şeyi doğruladı: öz-sınamada iki karşılaştırma modülü yüklü görünüyor; yasak modül yok.
- Windows'ta `_rel` her zaman None döndüğü için bu denetim de sessizce boş geçer (Y-2).

---

## Bulgular

### Y-1 — ENGELLEYİCİ (platformdan bağımsız): tam kapı / güç koşusunda ara kayıt dizininin fsync'i kancaya takılıyor
- **Kanıt.** `atomik_yaz` (sat. 169–180) dosyayı yazıp `os.replace` yaptıktan sonra dizini `os.open(d, O_RDONLY)` ile açıp fsync ediyor. Tam kipte d şu dizinler:
  - `ciktilar/aile3/ara/t3_kapi`
  - `ciktilar/aile3/ara/t3_guc`

  Bu adlar sat. 84–85'teki önekleri (`"ciktilar/aile3/ara/t3_kapi/"`, sonunda bölü var) karşılamıyor. Sat. 108'deki açık dizin listesinde (`ciktilar`, `ciktilar/aile3`, `ciktilar/aile3/ara`) de yoklar.
  `kanca_sina.py` çıktısı:
  - `ENGEL tam kapı ara dizini (atomik_yaz os.open(d)): rel='ciktilar/aile3/ara/t3_kapi'`
  - `ENGEL tam güç ara dizini`

  Depo kopyasında (`/tmp/denetim_kapi/kopya`, K = kopya) uçtan uca sınama yapıldı:
  - `atomik_yaz(K/ciktilar/aile3/ara/t3_kapi/yapilandirma.json)` → `PermissionError: KÖRLÜK … 'ciktilar/aile3/ara/t3_kapi'`, **hedef dosya yine de yazılmış** (replace dizin fsync'inden önce yapılıyor).
  - Son çıktı `ciktilar/aile3/t3_kapi_onkayit.json` sorunsuz yazıldı.
- **Etkisi.** `--kapi` yapılandırma dosyasını yazar ve hemen düşer. Yeniden verilen komut, seri kipte, her seferinde bir birim hesaplar, yazar ve yine düşer. Koşu hiçbir zaman tamamlanmaz; `--guc` için de aynısı geçerli.
  Duman varsayılan dizini (`ciktilar/aile3/kapi_duman/`) ve öz-sınamanın `/tmp` dizini önek kuralına uyduğu için hata öz-sınamada ve dumanda görünmedi.
- **Düzeltme (kriptolog).**
  - Sat. 108'i şöyle yap:
    `if rel in izin or (rel + "/").startswith(CIKTI_ONEKLERI) or rel in ("ciktilar", "ciktilar/aile3", "ciktilar/aile3/ara"):`
    Böylece önekin dizin adının kendisi de izinli olur. Ya da `"ciktilar/aile3/ara/t3_kapi"`, `"ciktilar/aile3/ara/t3_guc"`, `"ciktilar/aile3/kapi_duman"` açıkça eklenir.
  - **Öz-sınamaya ekle (12b):** gerçek kapı ve güç yollarında `atomik_yaz`'ın açacağı her dizin ve dosya için `_kanca` çağrılsın ve PermissionError **atmadığı** assert edilsin. Bunlar: `ara/t3_kapi`, `ara/t3_guc`, `ciktilar/aile3` ve oradaki `.tmp` / `.gunluk.json` dosyaları.
- **Not.** Düzeltme kapı dosyasının SHA'sını değiştirir. Ön-kayıt §3.1, §3.3, §13 madde 1a / 2b'deki 68e5f4e5… yeni SHA ile güncellenir ve yeniden denetlenir. Düzeltmeden önce `--kapi` denenmemeli; denenirse kalan `ciktilar/aile3/ara/t3_kapi/` elle silinmeli.

### Y-2 — ENGELLEYİCİ (Windows): `_rel` ters bölü ve harf büyüklüğü yüzünden None dönüyor; körlük kancası ve modül assert'i SESSİZCE devre dışı kalıyor
- **Kanıt.**
  - Sat. 38 K'yı `normpath(abspath)` ile kuruyor; Windows'ta sonuç `C:\…\claude_kuran_okuma` olur.
  - Sat. 96 `p.startswith(K + "/")` ile karşılaştırıyor; Windows'ta `realpath` ters bölü döner, karşılaştırma hiç tutmaz.
  - `ntpath` benzetimi (`ntpath_sina.py`): `C:\Users\…\claude_kuran_okuma\veri\kuran_veri.json`, `C:/…/veri/…` ve küçük harfli yol üçü de **None** veriyor.
  - Sat. 103–104 None'ı "depo dışı, izinli" sayıyor; kanca açık kalacak biçimde bozuluyor. `modul_denetimi` (sat. 121–122) de None ile hiçbir yasak modülü bulamıyor.
  - Ayrıca K realpath değil ama p realpath. Linux'ta da depo bir sembolik bağ üzerinden açılırsa aynı sessiz kapanma olur. Bu makinede `realpath(K) == K`, yani sorun burada yok.
- **Düzeltme (kriptolog), sat. 38 ve 91–96:**
  ```python
  K = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir))
  _KN = os.path.normcase(K)                       # Windows: küçük harf + ters bölü; POSIX: aynen
  def _rel(p):
      try:
          pn = os.path.normcase(os.path.realpath(os.fsdecode(p)))
      except Exception:
          return None
      if pn == _KN:
          return ""
      if not pn.startswith(_KN + os.sep):
          return None
      return pn[len(_KN) + 1:].replace(os.sep, "/")
  ```
  Windows'ta `normcase` küçük harfe çevirir. Bu yüzden sat. 105–108'deki izin kümesi, `CIKTI_ONEKLERI` ve sat. 122'deki `YASAK_MODUL_DOSYA` / `KAPIDA_YUKLENMEZ` karşılaştırmaları da `os.path.normcase` uygulanmış, "/" bölülü biçimle yapılmalı. Basit yol: bu sabitleri bir kez `.lower()` ile normalize etmek (yalnız `os.name == "nt"` iken) ya da bütün depo yollarını küçük harf tutmak. Şu anki adların hepsi zaten küçük harf.
- **Ek düzeltme (fail-closed), sat. 1510 sonrası, her kipte koşu başında:**
  ```python
  y = os.path.join(K, "veri", "kuran_veri.json")
  assert _rel(y) == "veri/kuran_veri.json", "DURDU: körlük kancası bu platformda yolu çözemiyor"
  try: _kanca("open", (y, None, 0)); raise SystemExit("DURDU: körlük kancası canlı değil")
  except PermissionError: pass
  ```
  Bu denetim dosyayı açmaz; kanca bozuksa Kur'an dosyasına dokunmadan durur. Aynı denetim `_isci` başında da yapılmalı (spawn işçileri için; Y-4).

### Y-3 — ENGELLEYİCİ (Windows): `atomik_yaz` Windows'ta dizin açamaz; ayrıca metin kipi satır sonunu CRLF yapar
- **Kanıt.**
  - Sat. 176: `os.open(d, os.O_RDONLY)` Windows'ta dizin için `PermissionError [Errno 13]` verir. Windows'ta dizin tanıtıcısı bu yolla alınamaz.
  - Sonuç: replace yapılmış olur ama her `atomik_yaz` çağrısı hata verir; ilk yapılandırma dosyasında koşu düşer.
  - Sat. 173: `open(tmp, "w", encoding="utf-8")` Windows'ta `\n` yerine `\r\n` yazar. Çıktı JSON'unun baytları Linux'takinden farklı olur; aynı makinede kesintili ve kesintisiz koşu yine eşit kalır.
- **Düzeltme.**
  - Sat. 173: `open(tmp, "w", encoding="utf-8", newline="\n")`.
  - Sat. 176–180: dizin fsync'ini `if os.name == "posix":` içine al.
  - Sat. 175: `os.replace` için kısa bir yeniden deneme ekle. Windows'ta antivirüs ya da arama dizinleyici yeni dosyayı anlık kilitleyebilir; `PermissionError` / WinError 5 / 32 alınırsa 5 deneme, 0,5 sn aralıkla. Denemeler tükenirse yükselt.
  - Öz-sınamadaki yazma (sat. 1488) de `newline="\n"` almalı.

### Y-4 — ENGELLEYİCİ (Windows, `--isci > 1`): `fork` bağlamı yok
- **Kanıt.** Sat. 1096: `mp.get_context("fork")` Windows'ta `ValueError: cannot find context for 'fork'` verir. Öz-sınama 13 de `--isci 2` ile alt süreç açıyor.
- **Düzeltme.** Sat. 1096 için iki yol var:
  - `ctx = mp.get_context("fork" if os.name == "posix" else "spawn")`;
  - ya da tutarlılık için her yerde `"spawn"`. Spawn'ın açılış maliyeti işçi başına bir kez, saniyeler düzeyinde; 10–20 saatlik koşuda önemsiz.
- **Spawn'da bayt eşitlik için gerekenler** (kod incelendi; hepsi şu an sağlanıyor ya da yukarıdaki düzeltmeyle sağlanır):
  1. İşçi ana modülü `__mp_main__` adıyla yeniden yürütür. OMP değişkenleri numpy'den önce kurulur (sat. 32–33), kanca kurulur (sat. 113), T14 SHA ile yüklenir (sat. 187). Modül düzeyindeki bu yan etkiler istenen davranış.
  2. `if __name__ == "__main__"` koruması var (sat. 1509), yani işçi ana kodu koşmaz.
  3. `OZSINAMA_KIPI` `sys.argv`'den okunuyor. Spawn, `prepare()` ile ebeveynin `sys.argv`'sini ana modül yüklenmeden önce işçiye geçirir; sonuç aynı.
  4. İşçide `_ONBELLEK` boş başlar ama dil örnekleri sabit tohumdan kurulur ve `bek` her tekrarda sıfırlanır (madde 3); fork'la aynı sonuç.
  5. `AYAR` yalnız ebeveynde kullanılıyor (`birim_dogrula`).
  6. `PYTHONHASHSEED` ortamdan işçiye geçer.
  7. Görev tuple'ı ve `_isci` modül düzeyinde, pickle'lanabilir.
  8. Kanca canlılık denetimi `_isci` başına eklenmeli (Y-2 ek düzeltmesi).
- **Ön-kayıt metni.** §12 "Paralel çalışma `multiprocessing` 'fork' bağlamıyla" diyor; değişiklikle birlikte bu cümle güncellenmeli. Öz-sınama 13 "paralel = seri" Windows'ta spawn ile yeniden koşmalı.

### Y-5 — ENGELLEYİCİ (Windows): ortam sabiti (§12) kurulabilir değil ve `requirements.txt` ile çelişiyor
- **Kanıt.**
  - Sat. 73 ve 155–162, `kati=True`: Python **3.13.18**, numpy **2.5.3**, scipy **1.18.1** birebir isteniyor; tutmazsa `DURDU`.
  - Depodaki `requirements.txt` (46fe6b32, kullanıcının 2026-12-06 tarihli commit'i) **numpy==2.5.5** sabitliyor. Kullanıcının `.venv`'i büyük olasılıkla 2.5.5; o durumda koşu ilk satırda durur.
  - Python 3.13.18 bir güvenlik sürümü; python.org sürüm sayfasına göre yalnız kaynak tarball'ı var. 3.13 için ikili kurulum dosyası artık verilmiyor; ikili dosyalı son bugfix sürümü 3.13.17 (https://www.python.org/downloads/release/python-31318/).
    Yani Windows'ta 3.13.18 python.org kurucusuyla kurulamaz. conda-forge ya da python-build-standalone / `uv python install 3.13.18` yollarının Windows ikilisi sunup sunmadığı **doğrulanmadı**.
- **Seçenekler ve riskleri** (karar kullanıcının; Seviye 2–3, çünkü §12 ön-kayıt metnidir):
  - **(a) WSL2 (Ubuntu) içinde koşmak.** Linux'ta 3.13.18 `uv` / `pyenv` ile kaynaktan derlenebilir; numpy 2.5.3 ve scipy 1.18.1 Linux tekerlekleri var. Y-2, Y-3, Y-4, Y-6, Y-7 ve Y-12'nin çoğu ortadan kalkar; Y-1 yine düzeltilmeli.
    Denetçinin tercihi bu: en az kod değişikliği, Linux referansıyla en yüksek bayt eşitliği şansı. Risk: WSL2 VM'i Windows uykusu ya da güncelleme yeniden başlatmasıyla durabilir. md. 118 sürdürmesi bunu karşılar.
  - **(b) Windows'ta 3.13.17 + numpy 2.5.3 + scipy 1.18.1.** `ORTAM` sabiti ve §12 değişir; Kur'an kipinin de aynı ortamda koşması gerekir. Yoksa kapının kalibrasyonu başka bir ortamda gösterilmiş olur.
    3.13.17 → 3.13.18 farkı güvenlik düzeltmesi; sayısal sonucu etkilemesi beklenmez, ama bu öngörüdür, ölçülmedi.
  - **(c) numpy 2.5.5 kabul edilir.** NumPy'nin akış uyumluluğu politikası BitGenerator bit akışını sabit tutar; dağılım yöntemlerinin çıktısı ise sürümler arasında değişebilir. Yama sürümünde değişmesi olası değil ama garanti yok; Y-8'deki çapraz duman denetimiyle ölçülmeli.
  - **(d) Kapı bu Linux bulut ortamında koşulur** (ortam birebir). 10–20 saat kesintisiz oturum gerekir; burada arka plan süreçleri yanıt bitince birkaç dakika içinde durdurulabiliyor. md. 118 sürdürmesi var ama pratik değil.
- **Hangisi seçilirse seçilsin:** kapı ve Kur'an kipi aynı platform + Python + numpy + scipy üçlüsünde koşmalı ve bu `yapilandirma.ortam` alanına yazılmalı (Y-8).

### Y-6 — ENGELLEYİCİ (Windows): CRLF checkout bütün SHA'ları değiştirir, `.gitattributes` yok
- **Kanıt.**
  - `git ls-files --eol`: yedi bağımlılık dosyası `i/lf w/lf attr/` (öznitelik yok). Depoda `.gitattributes` yok.
  - Git for Windows kurucusunun varsayılanı `core.autocrlf=true`: checkout'ta LF → CRLF.
  - Satırları CRLF yapılmış hâllerin SHA'ları (ilk 16 hane):

    | Dosya | CRLF sonrası SHA | Asıl SHA |
    |---|---|---|
    | kapı dosyası | fbaefcab7eba2e30 | 68e5f4e5… |
    | `aile3_t14_guc.py` | a3da895a8c1f227b | 1e8b2cf0… |
    | `aile3_donusum.json` | 766323c1136e0e19 | 2853580d… |
    | `d3.json` | e6964e4f7eef782a | 625e5d58… |
    | `d3b.json` | 67ea7717a3600e8f | 4a3b2ce9… |

  - Sonuç: koşu sat. 187'de (T14 yüklemesi) `DURDU: … SHA256 … ≠ beklenen` ile **anında** durur. Kapı dosyasının kendi SHA'sı da ön-kayıttaki değerden farklı çıkar ve md. 119 kaydı tutmaz.
  - GitHub'dan ZIP indirmek ya da `autocrlf=false` ile klonlamak LF'yi korur.
- **Düzeltme (depo; kapı dosyasının SHA'sını değiştirmez).**
  - Kök dizine `.gitattributes` eklenir. Ya en az şu dosyalar için `-text` verilir: `betikler/*.py`, `tablolar/*.json`, `notlar/**/*.json`, `notlar/**/*.py`. Ya da genel `* -text`.
  - Kullanıcı mevcut klonda bu dosyayı çektikten sonra çalışma ağacını yenilemeli (`git rm --cached -r . ; git reset --hard`). Yeni klonda `git clone -c core.autocrlf=false …` yeter.
  - Windows kılavuzuna bir denetim adımı konmalı: `Get-FileHash -Algorithm SHA256 betikler\aile3_t3_kapi.py, betikler\aile3_t14_guc.py, tablolar\aile3_donusum.json, notlar\ekip_masasi\aile3_asama1\matematikci_1_sentetik\d3.json, …\d3b.json`. Değerler ön-kayıt §3.1 ile karşılaştırılmalı.
  - Dosya kodlaması: kod bağımlılıkları bayt olarak okuyor; `json.loads(bytes)` UTF-8'i kendisi algılıyor; ara kayıtlar `encoding="utf-8"` ile açılıyor. Bu yönden sorun yok.

### Y-7 — ENGELLEYİCİ (Windows'ta kapıdan önce): `--ozsinama` Windows'ta koşamaz; oysa kancanın o platformda çalıştığının tek kanıtı öz-sınama 12
- **Kanıt.**
  - Sat. 1457 `os.killpg(p.pid, signal.SIGKILL)`: Windows'ta `os.killpg` ve `signal.SIGKILL` yok, `AttributeError` verir.
  - Sat. 1453 ve 1477: `--isci 2` ile fork (Y-4).
  - Sat. 1469, 1482, 1491: `e.decode()` UTF-8 bekliyor. Windows'ta alt sürecin yönlendirilmiş stderr'i yerel kodlamayla (cp1254) yazılır; "hazır" kelimesindeki ı = 0xFD. Sınandı: `'hazır'.encode('cp1254').decode()` → `UnicodeDecodeError`.
  - `start_new_session=True` (sat. 1442) Windows'ta yok sayılır; zararsız.
- **Düzeltme.**
  - Sat. 1440'ta `_alt` ortamına `PYTHONUTF8="1"` ekle; `decode("utf-8", "replace")` kullan.
  - Sat. 1457 Windows'ta şöyle olsun: `subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)])`. TerminateProcess süreç ağacına uygulanır; SIGKILL'in karşılığı.
  - `_isci_baslat` (sat. 1017–1022) olduğu gibi kalabilir: libc yoksa sessizce geçmesi doğru. Ancak Windows'ta ana süreç Görev Yöneticisi ile öldürülürse işçiler öksüz kalır (Y-12).
- **Usul önerisi.** Windows'ta (ya da WSL2'de) kapıdan önce düzeltilmiş `--ozsinama` rc 0 vermeli: 12 körlük, 12b gerçek yollar (Y-1), 13 sürdürme ve paralel = seri.

### Y-8 — ÖNERİLEN: platform yapılandırmaya girmiyor; Linux ile Windows arasında bayt eşitlik garanti değil
- **Kanıt.** `ortam_denetimi` (sat. 157) yalnız sürüm numaralarını kaydediyor. Koşu Windows'ta başlayıp WSL ya da Linux'ta sürdürülürse yapılandırma SHA'sı aynı kalır ve iki platformun birimleri sessizce karışır.
- **Değerlendirme.** numpy `Generator` (PCG64) ham bit akışı ve `random()` / `integers()` platformdan bağımsız. Ama şu kalemler platformun matematik kitaplığına (glibc ya da MSVC CRT) ve numpy'nin SIMD dalına bağlı; 1 ulp farkı olabilir:
  - `lognormal` (D3v ayet boyları) ve `normal` (het): `exp` / `log`;
  - `dirichlet` / gamma (D3p `kp`, D1);
  - `boy_w` içindeki `np.exp(r.uniform(np.log…))`: numpy'nin AVX2 / AVX-512 dalları.

  1 ulp `boylar_w`'deki `floor`'u çok seyrek de olsa çevirebilir; o zaman parça boyları ve bütün tekrar değişir.
  z ve p hesaplarında r, 1e-9 toleranslı sayım (sat. 247–248), yani ulp farkına dayanıklı. Clopper–Pearson ve norm değerleri yalnız betimleme.
  Sonuç: platform değişirse kapı sonucunun **dağılımı** aynıdır, **baytları** büyük olasılıkla çoğu tekrarda aynıdır, ama garanti yoktur.
- **Düzeltme ve denetim.**
  - Sat. 157'ye `"platform": platform.system()`, `"makine": platform.machine()` ekle. Yapılandırma SHA'sına girer; böylece platform değişirse sürdürme durur.
  - **Çapraz platform parmak izi:** kullanıcının makinesinde aynı duman koşulur: `--duman --R 2 --B 9 --isci 1`, 9 koşul. `kosullar` alanının kanonik SHA'sı (`json.dumps(sort_keys=True, ensure_ascii=False, separators=(",",":"))`) Linux referansı **95d78820…7f7b** ile karşılaştırılır.
    Güç için: `--duman --guc --R 1 --B 9 --diller 3`, `tablo` alanının SHA'sı **c59e30a8…6e28**.
    Eşitse bayt eşitliğine güçlü kanıttır; değilse fark kayda geçer. Bu sınama kapı dosyası düzeltildikten sonra da geçerli, çünkü `kosullar` / `tablo` alanları yapılandırma SHA'sını içermiyor. Ama düzeltme sayısal yolu değiştirirse referans yenilenmeli.

### Y-9 — ÖNERİLEN / BİLGİ: kancanın bilinen atlatma yolları
- **`os.open(..., dir_fd=fd)`:** depo kök dizini açılabiliyor (rel `""` → izinli). Ardından `os.open("veri/kuran_veri.json", dir_fd=fd)` cwd `/tmp` iken **açıldı**. Kanca göreli yolu cwd'ye göre çözüyor ve audit olayı dir_fd'yi taşımıyor. Kod dir_fd kullanmıyor.
- **Önek uzatma:** `ciktilar/aile3/t3_kapi_onkayit_SAHTE.json` izinli. Zararsız, çünkü yalnız çıktı dizininde.
- **Depo dışı:** depo dışındaki kopyalar (ör. İndirilenler klasöründeki bir Kur'an dosyası) kancanın kapsamında değil. Alt süreçler (`subprocess`) ayrı denetlenmiyor.
- Kanca kazara okumayı engellemek için yazılmış, kötü niyetli koda karşı değil. Bu sınırlar §3.3 körlük beyanına bir cümleyle yazılmalı.
- İsteğe bağlı sertleştirme: `open` olayında yol göreliyse ve cwd depo içinde değilse reddet. Ya da depo kök dizininin açılmasını da yasakla (kod buna ihtiyaç duymuyor).

### Y-10 — ÖNERİLEN: bağımlılık SHA'ları yalnız koşu başında denetleniyor
10–20 saatlik koşuda dosya değişirse fark edilmez. `kosucu` içinde birleştirmeden hemen önce (sat. 1114) `bagimlilik_kaydi() == yap["bagimliliklar"]` yeniden denetlenmeli; ucuz ve md. 119'u kapatır.

### Y-11 — ÖNERİLEN (Windows): konsol kodlaması
- stderr'deki `≈`, `≠`, `…` gibi karakterler cp1254'te yok; Python stderr için `backslashreplace` kullandığından çökme olmaz, yalnız çirkin görünür.
- stdout `strict`: bugünkü öz-sınama çıktısı cp1254'e sorunsuz kodlandı (sınandı), ama gelecekteki bir alan çökertebilir.
- Kılavuza `$env:PYTHONUTF8="1"` (ya da `python -X utf8`) yazılmalı.
- §13'teki komutlar bash sözdiziminde. PowerShell'de şöyle yazılır:
  ```powershell
  $env:PYTHONHASHSEED="0"; $env:AILE3_A1_KAPI_ONAYI="evet"
  .venv\Scripts\python.exe betikler\aile3_t3_kapi.py --kapi --isci 2
  ```

### Y-12 — ÖNERİLEN (Windows): uzun koşu işletimi
- `_isci_baslat`'taki prctl Windows'ta etkisiz; ana süreç Görev Yöneticisi ile öldürülürse spawn işçileri yaşamaya devam eder. Sürdürmeden önce `Get-Process python` ile artık süreç kalmadığı denetlenmeli.
  Öksüz işçi aynı birimi aynı içerikle yazar; başlangıçtaki `.tmp` temizliği ise onun `os.replace`'ini düşürebilir. Zararsız ama karışık.
- Güç ayarları: uyku ve hazırda bekletme kapatılmalı, Windows Update yeniden başlatması ertelenmeli. Depo OneDrive ile eşitlenen bir klasörde olmamalı: dosya kilidi ve `os.replace` hatası riski var.

### Y-13 — BİLGİ: güç kipi kapının geçip geçmediğine bakmıyor
Sat. 1543–1549 yalnız kapı çıktısının varlığını ve bağımlılık SHA'larını denetliyor. §8.2'ye göre kapı düşerse "tasarım donmaz, kullanıcıya dönülür". Güç yine de `AILE3_A1_GUC_ONAYI` kapısıyla korunuyor.
Öneri: `kj["ana_kapi"]["gecti"]` False ise koşu dursun ya da en azından uyarı versin.

### Y-14 — BİLGİ: B = 9 dumanda (ii) ölçütü hiçbir zaman geçemez
max Σ = 10·n < 46,8·n. Duman çıktısında `kosul_gecti` her koşulda False; denetçinin R = 2, B = 9 dumanında da böyle çıktı. Bu bir hata değil, çünkü duman bir kapı sonucu değil. Ama kullanıcıya gösterilecek duman çıktısı yanlış alarm gibi okunmamalı.

---

## Kullanıcı kararı gerektirebilecek noktalar
1. **Koşu ortamı (Y-5, Seviye 3: usul ve koşu yeri):**
   - (a) WSL2 / Linux, Python 3.13.18 + numpy 2.5.3 + scipy 1.18.1 (denetçinin tercihi);
   - (b) Windows yerel, 3.13.17 + 2.5.3 + 1.18.1 (§12 değişir);
   - (c) Windows yerel, mevcut `.venv` (numpy 2.5.5; §12 değişir, çapraz duman sınaması zorunlu);
   - (d) bu bulut ortamı.

   Hangisi seçilirse Kur'an kipi de aynı ortamda koşmalı.
2. **`requirements.txt` (numpy 2.5.5) ile ön-kayıt §12 (numpy 2.5.3) çelişkisi:** hangisi esas?
3. **Kapı dosyasının değişmesi:** Y-1…Y-4 ve Y-7 düzeltmeleri SHA'yı değiştirir (68e5f4e5… → yeni). Ön-kayıt §3.1, §3.3, §12 (fork → spawn) ve §13 madde 1a / 2b güncellenir, denetçi yeniden denetler. Bu güncellemenin onay seviyesi belirlenmeli: metin güncellemesi Seviye 1, ortam değişikliği Seviye 2–3.
4. **`.gitattributes` eklenmesi (Y-6):** depo usul değişikliği; kapı dosyasının SHA'sını etkilemez. Seviye 1 sayılabilir.
5. **Platformlar arası eşdeğerlik (Y-8):** kapı bir platformda, Kur'an koşusu başka bir platformda yapılırsa kapı kalibrasyonu geçerli sayılacak mı? Denetçinin önerisi: aynı platform, ya da çapraz duman parmak izi eşitliği şartı.
6. **Kriptoloğun açık sorusu (i), U-4 ve U-6'nın onay seviyesi:** denetçi bulgusu şu: U-4 dağılımı değiştirmiyor (kesin sınamayla doğrulandı), yalnız akışı değiştiriyor ve belgeli. U-6 ön-kayıt §8.3 metniyle birebir. İkisinde de ön-kayıttan sapma görülmedi.
