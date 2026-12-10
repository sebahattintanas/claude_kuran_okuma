# Kapı koşusu — Windows kılavuzu (Aile 3 Aşama 1, T3 kalibrasyon kapısı)

Mercek Oturum 25 · 2026-12-09 · KARARLAR md. 118–124 · ön-kayıt `notlar/ONKAYIT_aile3_asama1.md` sürüm 4.3.1 · kapı dosyası `betikler/aile3_t3_kapi.py` **kapı-2**,
SHA256 `46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4` (Bölüm 1.4 bunu ve okuduğu dosyaları denetler). Denetim: `rapor_aile3_kapi_2.md`.

**Bu koşu ne yapar?** Yalnız yapay (sentetik) metinler üzerinde ölçüm aletimizi sınar. Kur'an metnine **hiç dokunmaz**; dosya bunu kendisi engeller.
Sonunda tek bir çıktı dosyası çıkar: `ciktilar\aile3\t3_kapi_onkayit.json`. Toplam 4 500 birim. Süre işçi sayısına bağlıdır: kabaca **20 saat ÷ işçi sayısı**
(4 işçi ≈ 5–6 saat; makineniz bulut makinesinden hızlıysa daha kısa). md. 124 gereği ileride Kur'an koşusu da **bu bilgisayarda, bu ortamla** yapılacak.

**Kural (md. 119):** Koşu başladıktan sonra depodaki hiçbir dosyayı değiştirmeyin, `git pull` yapmayın. Kapı dosyası ya da okuduğu dosyalardan biri değişirse koşu geçersiz olur.
Kesinti olursa (elektrik, yeniden başlatma) **aynı komutla** kaldığı yerden sürer (md. 118); sonuç kesintisiz koşuyla aynıdır.

**Genel kural:** Herhangi bir komut `DURDU` ya da `KÖRLÜK` içeren bir satırla biterse durun, son 20 satırın ekran görüntüsünü yöneticiye gönderin. Hiçbir şeyi silmeyin.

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

### 1.2 uv ve tam Python sürümünü kur
Kapı dosyası tam olarak **Python 3.13.18 + numpy 2.5.3 + scipy 1.18.1** ister (ön-kayıt §12). Python 3.13.18'in python.org'da Windows kurucusu yok; `uv` aracı kurabilir.
Projenin mevcut `.venv` ortamına **dokunmuyoruz**. Kapı için ayrı bir ortam kuruyoruz ve bu ortam **depo klasörünün dışında** olmalı (`$HOME\kapi-venv`):
depo içindeki bir ortamı kapının körlük kilidi reddeder ve hiçbir komut başlamaz.
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
PowerShell'i kapatıp yeniden açın (uv tanınsın), sonra:
```powershell
cd "$HOME\Documents\Projeler\claude_kuran_okuma"
uv python install 3.13.18
uv venv "$HOME\kapi-venv" --python 3.13.18
uv pip install --python "$HOME\kapi-venv\Scripts\python.exe" -r requirements_kapi.txt
& "$HOME\kapi-venv\Scripts\python.exe" -c "import platform, numpy, scipy; print(platform.python_version(), numpy.__version__, scipy.__version__)"
```
Son satır tam olarak `3.13.18 2.5.3 1.18.1` yazmalı. `uv python install 3.13.18` "bulunamadı / not found" derse durun ve yöneticiye yazın
(sürüm değişikliği kullanıcı kararıdır; kendiniz başka sürüm kurmayın).

### 1.3 Oturum değişkenleri (her yeni PowerShell penceresinde)
```powershell
cd "$HOME\Documents\Projeler\claude_kuran_okuma"
$env:PYTHONHASHSEED = "0"; $env:PYTHONUTF8 = "1"; [Console]::OutputEncoding = [Text.UTF8Encoding]::new()
$PY = "$HOME\kapi-venv\Scripts\python.exe"
```

### 1.4 Dosyaların satır sonlarını denetle
Depoya `.gitattributes` eklendi: Windows artık satır sonlarını değiştirmeyecek. Ama daha önce indirilmiş dosyalar eski hâlde kalmış olabilir.
```powershell
& $PY betikler\kapi_parmak.py --dosyalar
```
`SONUÇ: 7 dosyanın hepsi eşit` derse 1.5'e geçin. "FARKLI" derse (ve 1.1'de `git status` temizdiyse) dosyaları yeniden çıkarın ve yeniden denetleyin:
```powershell
cd "$HOME\Documents\Projeler\claude_kuran_okuma"
git rm --cached -r -q .
git reset --hard HEAD
& $PY betikler\kapi_parmak.py --dosyalar
```
(Bu adım yalnız git'in izlediği dosyaları depodaki hâline getirir; yerel değişiklik varsa siler — o yüzden 1.1'deki "temiz" şartı zorunlu.) Hâlâ "FARKLI" ise durun.

### 1.5 Çekirdek sayısını öğren ve işçi sayısını seç
```powershell
(Get-CimInstance Win32_Processor | Measure-Object -Property NumberOfCores -Sum).Sum
$env:NUMBER_OF_PROCESSORS
```
Birinci sayı **fiziksel çekirdek**, ikincisi **mantıksal işlemci**. İşçi sayısı = **fiziksel çekirdek − 1** (bilgisayar kullanılabilir kalsın; en az 1).
Örnek: 6 çekirdek → `--isci 5`. Bilgisayarı koşu boyunca hiç kullanmayacaksanız fiziksel çekirdek sayısının kendisini seçebilirsiniz. İşçi sayısı sonucu değiştirmez, yalnız süreyi.

---

## 2. Duman denetimi (kurulumun doğru olduğunun kanıtı, ~15 dakika)

Üç adım (1.3'teki değişkenler kurulu pencerede). Üçü de geçmeden tam koşuyu başlatmayın.

**2.1 Öz-sınama** (kilidin ve kesinti-sürdürmenin Windows'ta çalıştığının kanıtı, ~4 dk):
```powershell
& $PY betikler\aile3_t3_kapi.py --ozsinama; "çıkış kodu: $LASTEXITCODE"
```
Çıktının sonunda `"HEPSI_GECTI": true` ve `çıkış kodu: 0` görünmeli.

**2.2 Kısa kapı ve güç dumanı** (Linux ile aynı sonucu veriyor mu):
```powershell
& $PY betikler\aile3_t3_kapi.py --duman --R 2 --B 9 --isci 1; "çıkış kodu: $LASTEXITCODE"
& $PY betikler\aile3_t3_kapi.py --duman --guc --R 1 --B 9 --diller 3; "çıkış kodu: $LASTEXITCODE"
& $PY betikler\kapi_parmak.py
```
Son komut `SONUÇ: Linux ile bayt eşit` demeli. "FARKLI" derse durun ve çıktının ekran görüntüsünü yöneticiye gönderin (platform farkı kayda geçer, karar sizindir).

**2.3 Paralel duman** (çok işçinin de aynı sonucu verdiği):
```powershell
Remove-Item -Recurse -Force ciktilar\aile3\kapi_duman
& $PY betikler\aile3_t3_kapi.py --duman --R 2 --B 9 --isci 2
& $PY betikler\kapi_parmak.py
```
Yine `bayt eşit` (güç dosyası bu kez "yok" görünür, sorun değil). Duman çıktıları kapı sonucu değildir ve `.gitignore`'dadır.

---

## 3. Bilgisayarı uzun koşuya hazırla

### 3.1 Önce mevcut ayarları not edin (geri almak için)
```powershell
powercfg /query SCHEME_CURRENT SUB_SLEEP STANDBYIDLE
powercfg /query SCHEME_CURRENT SUB_BUTTONS LIDACTION
```
Her çıktının son iki satırında `0x…` ile başlayan iki değer vardır: ilki **prize takılı (AC)**, ikincisi pilde (DC). AC değerlerini not edin
(ör. `0x00000708` = 1800 sn = 30 dk; kapak için `0x00000001` = uyku).

### 3.2 Prize takılıyken: uyku yok, kapak kapanınca hiçbir şey yapma
```powershell
powercfg /change standby-timeout-ac 0
powercfg /change hibernate-timeout-ac 0
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 0
powercfg /setactive SCHEME_CURRENT
```
(Ayarlar → Sistem → Güç ve pil'de "Prize takılıyken uyku: Hiçbir zaman" olarak görünür; kapak: Denetim Masası → Güç Seçenekleri → "Kapağı kapatmanın ne yapacağını seçin"
→ Prize takılı: **Hiçbir şey yapma**.) Bilgisayar koşu boyunca **prize takılı** kalsın. Ekranın kapanması sorun değildir.

### 3.3 Windows Update'i 1 hafta duraklat
Ayarlar → Windows Update → "Güncelleştirmeleri duraklat" → **1 hafta**. (Gece yeniden başlatma koşuyu keser; sürer ama zaman kaybettirir.)

### 3.4 OneDrive
`Belgeler` klasörünüz OneDrive ile eşitleniyorsa, görev çubuğundaki OneDrive simgesi → Ayarlar → **Eşitlemeyi duraklat → 24 saat** (gerekirse yenileyin).

---

## 4. Tam kapı koşusunu başlat

Yönetici "hazır" dedikten ve siz onayladıktan sonra. Yeni bir PowerShell penceresinde, `N` yerine 1.5'te seçtiğiniz işçi sayısını yazın — **tek satır**:
```powershell
cd "$HOME\Documents\Projeler\claude_kuran_okuma"; $env:PYTHONHASHSEED="0"; $env:PYTHONUTF8="1"; [Console]::OutputEncoding=[Text.UTF8Encoding]::new(); $env:AILE3_A1_KAPI_ONAYI="evet"; & "$HOME\kapi-venv\Scripts\python.exe" betikler\aile3_t3_kapi.py --kapi --isci N 2>&1 | Tee-Object -FilePath "$HOME\Documents\kapi_kosu_gunluk.txt" -Append
```
Pencereyi kapatmayın; küçültebilirsiniz. Eski Windows PowerShell'de (5.1) ilk satır kırmızı `NativeCommandError` ile görünebilir — zararsızdır, koşu sürer.

### İlerlemeyi ve kalan süreyi görmek
Pencerede her biten birim için bir satır çıkar, ör.:
`[kapi] birim (3, 120) bitti (17.4 sn) — 912/4500; geçen 1 sa 12 dk 05 sn; kalan ≈ 4 sa 43 dk 10 sn`
Başka bir pencereden bakmak için:
```powershell
Get-Content "$HOME\Documents\kapi_kosu_gunluk.txt" -Tail 5 -Wait
```
(Ctrl+C yalnız izlemeyi durdurur, koşuyu değil.) Günlük dosyası depo dışında durur.
**30 dakikadan uzun süre yeni satır gelmezse** (ve bilgisayar uyumadıysa) bir işçi takılmış olabilir: pencerede Ctrl+C, sonra aşağıdaki "Kesinti olursa" adımları.

### Kesinti olursa (md. 118)
Elektrik gitti, bilgisayar yeniden başladı, pencere kapandı ya da Ctrl+C yaptınız:
1. Artık süreç kalmadığını denetleyin:
   ```powershell
   Get-Process python -ErrorAction SilentlyContinue
   ```
   Çıktı boş olmalı. Değilse (başka bir Python işiniz açık değilse) `Stop-Process -Name python -Force` ve yeniden denetleyin.
2. **4. bölümdeki aynı tek satırı aynen yeniden çalıştırın.** Biten birimler atlanır, kalanlar aynı tohumlarla hesaplanır; sonuç kesintisiz koşuyla bayt eşittir.

`ciktilar\aile3\ara\t3_kapi` klasörünü **silmeyin**. Yeni tohumla yeniden koşma yoktur (V-7).

### Bittiğinde
Son satırda `{"cikti": …, "ana_kapi": …, "k6_kol_kapisi": …}` görünür ve komut kendiliğinden biter. Sonucu yorumlamayın; yöneticiye gönderin. **Başlatma satırını bittikten sonra yeniden çalıştırmayın** (sonucu değiştirmez ama `.gunluk.json` süre kaydını 0 birimle üzerine yazar).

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
`git push` kimlik sorarsa ya da hata verirse: iki dosyayı (`ciktilar\aile3\t3_kapi_onkayit.json` ve `t3_kapi_onkayit.gunluk.json`) Claude oturumuna ek olarak yükleyin;
yönetici depoya koyar. `ciktilar\aile3\ara\t3_kapi` ara kayıtlarını şimdilik silmeyin ve eklemeyin (denetçi isteyebilir).

Güç ölçümü (`--guc`; kapıdan uzun) kapı sonucundan **sonra**, ayrı oturumda, ayrı onayla başlar.

---

## 6. Koşudan sonra ayarları geri al
3.1'de not ettiğiniz AC değerleriyle (örnekte 30 dk uyku, kapak = uyku):
```powershell
powercfg /change standby-timeout-ac 30
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 1
powercfg /setactive SCHEME_CURRENT
```
(`standby-timeout-ac` dakika alır: onaltılık değeri saniyeye çevirip 60'a bölün — `0x708` = 1800 sn = 30. Kapak: 0 = hiçbir şey, 1 = uyku, 2 = hazırda beklet, 3 = kapat.
Hazırda bekletme önceden açıksa `powercfg /change hibernate-timeout-ac <dakika>`.) Windows Update → "Güncelleştirmeleri sürdür". OneDrive → "Eşitlemeyi sürdür".
Bu ayarları Kur'an koşusu ve güç ölçümü için yeniden kullanacağız; `$HOME\kapi-venv` klasörünü **silmeyin** (md. 124: aynı ortam).

---

## Sorun çıkarsa
| Belirti (satırda geçen) | Ne yapın |
|---|---|
| `DURDU: ortam {…} ≠ ön-kayıt §12` | `$PY` yerine başka bir Python çalıştı ya da sürüm tutmuyor → 1.2'deki son komutu tekrarlayın, sonra 1.3 |
| `DURDU: PYTHONHASHSEED=0 gerekli` | 1.3'teki satırları bu pencerede çalıştırın |
| `DURDU: <dosya yolu> SHA256 … ≠ beklenen …` (koşu başında; `betikler/`, `tablolar/` ya da `notlar/` altındaki bir dosya) | satır sonu dönüşmüş ya da dosya değişmiş → 1.4 |
| `DURDU (md. 119): bağımlılık SHA'ları koşu sırasında değişti` | koşu sırasında bir dosya değişti → durun, yöneticiye yazın |
| `DURDU (md. 118): …` | ara kayıt başka bir koşuya ait → durun, yöneticiye yazın; hiçbir şey silmeyin |
| `DURDU: körlük kancası bu platformda canlı değil` / `KÖRLÜK: …` | kilit beklenmedik bir yolda devreye girdi ya da çalışmadı (ör. ortam depo içinde) → 1.2'deki ortam yolunu denetleyin, sonra yöneticiye yazın |
| `.ps1 cannot be loaded … execution policy` | bu kılavuz etkinleştirme betiği kullanmaz; komutlar `$HOME\kapi-venv\Scripts\python.exe` ile çalışır |
| Türkçe karakterler bozuk görünüyor | yalnız görüntü; 1.3'teki `[Console]::OutputEncoding` satırını çalıştırın |
