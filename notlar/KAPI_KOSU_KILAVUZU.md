# Kapı koşusu — Windows kılavuzu (Aile 3 Aşama 1, T3 kalibrasyon kapısı)

Mercek Oturum 25 · 2026-12-09 · md. 118–123 · ön-kayıt `notlar/ONKAYIT_aile3_asama1.md` sürüm 4.3 · kapı dosyası `betikler/aile3_t3_kapi.py` **kapı-2**
(SHA256: `KAPI2_SHA` — Bölüm 3'teki denetim komutu bunu doğrular).

**Bu koşu ne yapar?** Yalnız yapay (sentetik) metinler üzerinde ölçüm aletimizi sınar. Kur'an metnine **hiç dokunmaz**; dosya bunu kendisi engeller.
Sonunda tek bir çıktı dosyası çıkar: `ciktilar\aile3\t3_kapi_onkayit.json`. Süre işçi sayısına bağlıdır: kabaca **20 saat ÷ işçi sayısı** (4 işçi ≈ 5–6 saat).

**Kural (md. 119):** Koşu başladıktan sonra depodaki hiçbir dosyayı değiştirmeyin, `git pull` yapmayın. Kapı dosyası ya da okuduğu dosyalardan biri değişirse koşu geçersiz olur.
Kesinti olursa (elektrik, yeniden başlatma) **aynı komutla** kaldığı yerden sürer (md. 118); sonuç kesintisiz koşuyla aynıdır.

Bütün komutlar **PowerShell**'de yazılır (Başlat → "PowerShell" yazın → açın). Satırları tek tek kopyalayıp yapıştırın.

---

## 1. Hazırlık (bir kez, ~20 dakika)

### 1.1 Depoyu güncelle
```powershell
cd "$HOME\Documents\Projeler\claude_kuran_okuma"
git status
git pull
```
`git status` "nothing to commit, working tree clean" demiyorsa durun ve yöneticiye yazın.

### 1.2 Satır sonlarını düzelt (bir kez)
Depoya `.gitattributes` eklendi: Windows artık dosyaların satır sonlarını değiştirmeyecek. Ama daha önce indirilmiş dosyalar eski hâlde kalmış olabilir.
Önce kontrol edin:
```powershell
(Get-FileHash betikler\aile3_t3_kapi.py -Algorithm SHA256).Hash.ToLower()
```
Çıkan değer yukarıdaki `KAPI2_SHA` ile aynıysa bu adımı atlayın. Farklıysa (ve 1.1'de `git status` temizdiyse) dosyaları yeniden çıkarın:
```powershell
git rm --cached -r -q .
git reset --hard HEAD
(Get-FileHash betikler\aile3_t3_kapi.py -Algorithm SHA256).Hash.ToLower()
```
Şimdi aynı olmalı. Hâlâ farklıysa durun ve yöneticiye yazın.

### 1.3 uv ve tam Python sürümünü kur
Kapı dosyası tam olarak **Python 3.13.18 + numpy 2.5.3 + scipy 1.18.1** ister (ön-kayıt §12). Python 3.13.18'in python.org'da Windows kurucusu yok; `uv` aracı bunu kurabilir.
Projenin mevcut `.venv` ortamına **dokunmuyoruz**; kapı için ayrı bir `.venv-kapi` kuruyoruz.
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
PowerShell'i kapatıp yeniden açın (uv yolu tanınsın), sonra:
```powershell
cd "$HOME\Documents\Projeler\claude_kuran_okuma"
uv python install 3.13.18
uv venv .venv-kapi --python 3.13.18
uv pip install --python .venv-kapi -r requirements_kapi.txt
.\.venv-kapi\Scripts\python.exe -c "import platform, numpy, scipy; print(platform.python_version(), numpy.__version__, scipy.__version__)"
```
Son satır tam olarak `3.13.18 2.5.3 1.18.1` yazmalı. `uv python install 3.13.18` "bulunamadı" derse durun ve yöneticiye yazın (sürüm değişikliği kullanıcı kararıdır).

`.venv-kapi` klasörü `.gitignore`'dadır; git'e eklenmez.

### 1.4 Çekirdek sayısını öğren ve işçi sayısını seç
```powershell
(Get-CimInstance Win32_Processor | Measure-Object -Property NumberOfCores -Sum).Sum
$env:NUMBER_OF_PROCESSORS
```
Birinci sayı **fiziksel çekirdek**, ikincisi **mantıksal işlemci**. İşçi sayısı = **fiziksel çekirdek − 1** (bilgisayar kullanılabilir kalsın; en az 1).
Örnek: 6 çekirdek → `--isci 5`. Bilgisayarı koşu boyunca hiç kullanmayacaksanız fiziksel çekirdek sayısının kendisini seçebilirsiniz. İşçi sayısı sonucu değiştirmez, yalnız süreyi.

### 1.5 Oturum değişkenlerini kur (her yeni PowerShell penceresinde)
```powershell
cd "$HOME\Documents\Projeler\claude_kuran_okuma"
$env:PYTHONHASHSEED = "0"; $env:PYTHONUTF8 = "1"
$PY = ".\.venv-kapi\Scripts\python.exe"
```

---

## 2. Duman denetimi (kurulumun doğru olduğunun kanıtı, ~10–15 dakika)

Üç adım. Üçü de geçmeden tam koşuyu başlatmayın.

**2.1 Öz-sınama** (kancanın ve sürdürmenin Windows'ta çalıştığının kanıtı):
```powershell
& $PY betikler\aile3_t3_kapi.py --ozsinama; "çıkış kodu: $LASTEXITCODE"
```
Sonda `HEPSI_GECTI: true` ve `çıkış kodu: 0` görünmeli.

**2.2 Kısa kapı dumanı** (Linux ile aynı sonucu veriyor mu):
```powershell
& $PY betikler\aile3_t3_kapi.py --duman --R 2 --B 9 --isci 1; "çıkış kodu: $LASTEXITCODE"
& $PY betikler\aile3_t3_kapi.py --duman --guc --R 1 --B 9 --diller 3; "çıkış kodu: $LASTEXITCODE"
& $PY betikler\kapi_parmak.py
```
Son komut `SONUÇ: Linux ile bayt eşit` demeli. "FARKLI" derse durun ve çıktının ekran görüntüsünü yöneticiye gönderin.

**2.3 Paralel dumanı** (çok işçinin de aynı sonucu verdiği):
```powershell
Remove-Item -Recurse -Force ciktilar\aile3\kapi_duman
& $PY betikler\aile3_t3_kapi.py --duman --R 2 --B 9 --isci 2
& $PY betikler\kapi_parmak.py
```
Yine `bayt eşit` (güç dosyası bu kez "yok" görünür, sorun değil). Duman çıktıları (`ciktilar\aile3\kapi_duman`) kapı sonucu değildir; git'e eklemeyin.

---

## 3. Bilgisayarı uzun koşuya hazırla

### 3.1 Önce mevcut ayarları not edin (geri almak için)
```powershell
powercfg /query SCHEME_CURRENT SUB_SLEEP STANDBYIDLE | Select-String "AC Power Setting"
powercfg /query SCHEME_CURRENT SUB_SLEEP HIBERNATEIDLE | Select-String "AC Power Setting"
powercfg /query SCHEME_CURRENT SUB_BUTTONS LIDACTION | Select-String "AC Power Setting"
```
Üç satırdaki onaltılık değerleri bir yere yazın (ör. `0x00000708` = 1800 sn = 30 dk; kapak için `0x00000001` = uyku).

### 3.2 Prize takılıyken: uyku yok, kapak kapanınca hiçbir şey yapma
```powershell
powercfg /change standby-timeout-ac 0
powercfg /change hibernate-timeout-ac 0
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 0
powercfg /setactive SCHEME_CURRENT
```
(Ayarlar → Sistem → Güç ve pil'de "Prize takılıyken uyku: Hiçbir zaman" olarak da görünür; kapak ayarı Denetim Masası → Güç Seçenekleri → "Kapağı kapatmanın ne yapacağını seçin" → Prize takılı: **Hiçbir şey yapma**.)
Bilgisayar koşu boyunca **prize takılı** kalsın. Ekranın kapanması sorun değildir.

### 3.3 Windows Update'i 1 hafta duraklat
Ayarlar → Windows Update → "Güncelleştirmeleri duraklat" → **1 hafta**. (Gece yeniden başlatma koşuyu keser; sürer ama zaman kaybettirir.)

### 3.4 OneDrive
`Belgeler` klasörünüz OneDrive ile eşitleniyorsa, görev çubuğundaki OneDrive simgesi → Ayarlar → **Eşitlemeyi duraklat → 24 saat** (yetmezse yeniden). Eşitleme ara kayıt dosyalarını kilitleyebilir.

---

## 4. Tam kapı koşusunu başlat

Yönetici "hazır" dedikten sonra. Yeni bir PowerShell penceresinde (1.5'teki değişkenler + onay değişkeni), `N` yerine 1.4'te seçtiğiniz işçi sayısını yazın:
```powershell
cd "$HOME\Documents\Projeler\claude_kuran_okuma"; $env:PYTHONHASHSEED="0"; $env:PYTHONUTF8="1"; $env:AILE3_A1_KAPI_ONAYI="evet"; .\.venv-kapi\Scripts\python.exe betikler\aile3_t3_kapi.py --kapi --isci N 2>&1 | Tee-Object -FilePath "$HOME\Documents\kapi_kosu_gunluk.txt" -Append
```
Bu **tek satırlık** komut. Pencereyi kapatmayın; küçültebilirsiniz. Eski Windows PowerShell'de (5.1) ilk satır kırmızı `NativeCommandError` ile görünebilir — zararsızdır, koşu sürer.

### İlerlemeyi ve kalan süreyi görmek
Pencerede her biten birim için bir satır çıkar:
`[kapi] birim (…) bitti (… sn) — 37/180; geçen 1 sa 12 dk; kalan ≈ 4 sa 50 dk`
Pencere kapalıysa ya da başka yerden bakmak isterseniz ikinci bir PowerShell'de:
```powershell
Get-Content "$HOME\Documents\kapi_kosu_gunluk.txt" -Tail 5 -Wait
```
(Ctrl+C yalnız izlemeyi durdurur, koşuyu değil.) Günlük dosyası depo dışında (`Belgeler`) durur.

### Kesinti olursa (md. 118)
Elektrik gitti, bilgisayar yeniden başladı ya da pencere kapandı: **4. bölümdeki aynı tek satırı aynen yeniden çalıştırın.** Biten birimler atlanır, kalanlar aynı tohumlarla
hesaplanır; sonuç kesintisiz koşuyla bayt eşittir. `ciktilar\aile3\ara\t3_kapi` klasörünü **silmeyin**. Komut "DURDU: …" ile biterse mesajı olduğu gibi yöneticiye gönderin;
yeni tohumla yeniden koşma yoktur (V-7).

### Bittiğinde
Son satırda `{"cikti": …, "ana_kapi": …, "k6_kol_kapisi": …}` görünür ve komut kendiliğinden biter. Sonucu yorumlamayın; yöneticiye gönderin.

---

## 5. Çıktıyı depoya gönder
```powershell
cd "$HOME\Documents\Projeler\claude_kuran_okuma"
git status
git add ciktilar/aile3/t3_kapi_onkayit.json ciktilar/aile3/t3_kapi_onkayit.gunluk.json
git commit -m "Aile 3 Aşama 1: tam kapı koşusu (kapı-2, Windows) çıktısı"
git pull --rebase
git push
```
`git push` kimlik sorarsa ya da hata verirse: iki dosyayı (`ciktilar\aile3\t3_kapi_onkayit.json` ve `.gunluk.json`) Claude oturumuna ek olarak yükleyin; yönetici depoya koyar.
`ciktilar\aile3\ara\t3_kapi` ara kayıtlarını şimdilik silmeyin ve eklemeyin (denetçi isteyebilir).

Güç ölçümü (`--guc`, ≈ 27 saat ÷ işçi × 2) kapı sonucundan **sonra**, ayrı oturumda, ayrı onayla başlar.

---

## 6. Koşudan sonra ayarları geri al
3.1'de not ettiğiniz değerlerle (örnekte 30 dk uyku, kapak = uyku):
```powershell
powercfg /change standby-timeout-ac 30
powercfg /change hibernate-timeout-ac 0
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 1
powercfg /setactive SCHEME_CURRENT
```
(`standby-timeout-ac` dakika alır: not ettiğiniz onaltılık değeri saniyeye çevirip 60'a bölün; kapak: 0 = hiçbir şey, 1 = uyku, 2 = hazırda beklet, 3 = kapat.)
Windows Update → "Güncelleştirmeleri sürdür". OneDrive → "Eşitlemeyi sürdür".

---

## Sorun çıkarsa
| Belirti | Ne yapın |
|---|---|
| `DURDU: ortam {…} ≠ ön-kayıt §12` | `$PY` yerine başka bir Python çalıştı ya da sürüm tutmuyor → 1.3'teki son komutu tekrarlayın |
| `DURDU: PYTHONHASHSEED=0 gerekli` | 1.5'teki satırı bu pencerede çalıştırın |
| `DURDU: … bağımlılık SHA …` | dosya değişmiş ya da satır sonu dönüşmüş → 1.2; koşu başladıktan sonraysa yöneticiye yazın |
| `KÖRLÜK: … açamaz` | beklenen koruma; yalnız tam koşuda çıkarsa mesajı yöneticiye gönderin |
| `.ps1 cannot be loaded … execution policy` | bu kılavuz etkinleştirme betiği kullanmaz; komutu `.\.venv-kapi\Scripts\python.exe` ile başlatın |
| Türkçe / Arapça karakterler bozuk görünüyor | yalnız görüntü; `$env:PYTHONUTF8="1"` kurulu olsun |
