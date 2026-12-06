# Mercek Okuyucu (v1) — yerel Kur'an okuma sitesi

Bilgisayarınızda, internetsiz çalışan okuma sitesi. Veriler depodan üretilir; hiçbir depo dosyası değiştirilmez.

## Kurulum
- Python 3.10+ (3.13 denendi). Ek paket gerekmez.
- Arapça yazı tipi: **Amiri** ya da **Noto Naskh Arabic** kurulu olmalı (site `'Amiri','Noto Naskh Arabic',serif` kullanır).
- git kuruluysa "Hakkında" panelinde depo HEAD'i ve temiz/kirli durumu görünür; yoksa "bilinmiyor" yazar.

## Çalıştırma
```
cd sunum\okuyucu
python baslat.py
```
`baslat.py` şunları yapar:
1. Diyanet meali (`yerel/diyanet.json`) yoksa indirmeyi dener (https://api.alquran.cloud/v1/quran/tr.diyanet).
   İnternet yoksa çökmez; site Diyanet sütununda "indirilmedi" yazar.
2. Site verisi yoksa ya da girdi dosyaları değiştiyse (sha256 karşılaştırması) `uret.py` ile yeniden üretir.
3. `katmanlar/*.json` dosyalarını her açılışta yeniden toplar.
4. Yalnız `127.0.0.1` adresine bağlanan bir sunucu açar ve tarayıcıyı açar. Kapatmak: `Ctrl+C`.

Seçenekler: `--port 8800`, `--yeniden` (zorla üret), `--tarayicisiz`, `--diyanetsiz`.

Elle üretim:
```
python uret.py                      # site/veri/ üretir; testler düşerse ÜRETMEZ ve nedenini yazar
python uret.py --diyanet            # Diyanet'i indirir, sonra site verisini üretir
python uret.py --diyanet-dosya YOL  # tarayıcıyla indirdiğiniz alquran.cloud JSON yanıtını içe alır
python uret.py --katmanlar          # yalnız katmanları toplar
```

## Testler (uret.py)
morph.txt 130030 satır · 114 sûre · 6236 ayet · sûre başına ayet sayıları kuran_veri ↔ morph tutarlı ·
morph_duzeltme kayıtlarının hepsi uygulandı · okuma_metni aralık anahtarları (`2:11-12`, `2:19-20`) açıldı ·
öneri meal eksik ayet sayısı rapora yazılır (eksikler sayfada "meal yok") · Diyanet varsa 6236 ayet ve sûre sayıları ·
kök envanteri morph kökleriyle örtüşür.

## Telif ve depo
`site/veri/` (üretilmiş veri, ~45 MB) ve `yerel/` (Diyanet metni) `.gitignore`'dadır. Diyanet metni yalnız bu
bilgisayarda kalır; depoya girmez.

## Kullanım
- **Sûre / ayete git**: üst çubuk; adres çubuğuna `#2:255` de yazılabilir.
- **Kelimeye tıklayın**: segmentler (önek / gövde / sonek), kök + Türkçe karşılık, lemma, token glossu, sade Türkçe
  etiketler, korpus / sûre sayaçları (kelime ve ayet ayrı), geçiş listesi, "Bu kökü merkez yap".
- **Merkez**: Lafız (varsayılan), Rab göndergesi, Hitap kalıpları, kök / lemma (listeden), Rastgele eşleşik sözcük
  (lafza yakın sıklıkta lemma; sabit tohum; "sıradaki ↻" her basışta bir sonrakini getirir).
- **Farkı göster**: Diyanet ↔ öneri meal kelime farkı ve varsa meal kararı (e2 / e2c / e4 / e4b, KARARLAR md.).
- **Kısayollar**: `j` / `k` sonraki / önceki ayet · `/` arama · `Esc` paneli kapat.

## Yeni katman ekleme
`katmanlar/` altına bir JSON dosyası koyun (bu klasör depoya girer):
```json
{
  "kart": "Kartın adı",
  "uzman": "kriptolog",
  "durum": "bekliyor",
  "etiket": "okurken fark edildi",
  "ayetler": { "2:255": "kısa not", "3:2": "kısa not" }
}
```
- `durum`: `bekliyor` | `aday` | `reddedildi` · `etiket`: `okurken fark edildi` | `aranırken bulundu` (zorunlu).
- `baslat.py`'yi yeniden çalıştırın (ya da `python uret.py --katmanlar`) ve sayfayı yenileyin. Geçersiz dosya
  sayfada kırmızıyla listelenir, öbürleri yine görünür. Durum rozeti şeritte hep görünür.
- `ornek_katman.json` yalnız biçim örneğidir ("ÖRNEK — içerik değil").

## Zorunlu uyarılar (sayfada da var)
- Öneri meal = Claude çalışma çevirisi; Diyanet meali değildir; otoriter değildir; çelişkide oturum kaydı geçerlidir.
- Ekip yorumu = yorum / aday, ölçüm değildir.
- Kök / lemma: mustafa0x/quran-morphology + morph_duzeltme üst katmanı.
- Kontrol korpusu yok: Kur'an'a özgülük iddiası kurulamaz (KARARLAR md. 53d).
- Arama sayımları betimleyicidir, bulgu değildir.
