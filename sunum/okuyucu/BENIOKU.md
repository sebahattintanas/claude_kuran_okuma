# Mercek Okuyucu (v2) — yerel Kur'an okuma sitesi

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
3. `katmanlar/*.json` ve `notlar/kok_notlari.json` dosyalarını her açılışta yeniden toplar.
4. Yalnız `127.0.0.1` adresine bağlanan bir sunucu açar ve tarayıcıyı açar. Kapatmak: `Ctrl+C`.

Seçenekler: `--port 8800`, `--yeniden` (zorla üret), `--tarayicisiz`, `--diyanetsiz`.

Elle üretim:
```
python uret.py                      # site/veri/ üretir; testler düşerse ÜRETMEZ ve nedenini yazar
python uret.py --diyanet            # Diyanet'i indirir, sonra site verisini üretir
python uret.py --diyanet-dosya YOL  # tarayıcıyla indirdiğiniz alquran.cloud JSON yanıtını içe alır
python uret.py --katmanlar          # yalnız katmanları ve kök notlarını toplar
```

## Testler (uret.py)
morph.txt 130030 satır · 114 sûre · 6236 ayet · sûre başına ayet sayıları kuran_veri ↔ morph tutarlı ·
morph_duzeltme kayıtlarının hepsi uygulandı · okuma_metni aralık anahtarları (`2:11-12`, `2:19-20`) açıldı ·
öneri meal eksik ayet sayısı rapora yazılır (eksikler sayfada "meal yok") · Diyanet varsa 6236 ayet ve sûre sayıları ·
kök envanteri morph kökleriyle örtüşür · profil: kök / lemma dağılım toplamları tutarlı, lemma sayıları kök sayısını aşmaz.

## Telif ve depo
`site/veri/` (üretilmiş veri, ~45 MB) ve `yerel/` (Diyanet metni) `.gitignore`'dadır. Diyanet metni yalnız bu
bilgisayarda kalır; depoya girmez.

## Kullanım
- **Sûre / ayete git**: üst çubuk; adres çubuğuna `#2:255` de yazılabilir.
- **Kelimeye tıklayın**: kök + Türkçe karşılık, lemma, token glossu, korpus / sûre sayaçları (kelime ve ayet ayrı),
  "Bu kökü merkez yap"; "Biçim çözümlemesi" (önek / gövde / sonek, sade Türkçe etiketler); sonra **Kök / Lemma**
  sekmesinde **Genel bakış** ve **Geçişler** (aşağıda).
- **Genel bakış** iki ayrı bölümdür:
  1. *Otomatik betimleme* (yeşil, etiket "ölçüm · betimleme · Kur'an içi"): toplam kelime / ayet / sûre; 114 sûrelik
     dağılım (çubuk = ayet ÷ sûrenin ayet sayısı, ham sayı ipucunda, çubuğa tıklayınca o sûre açılır); kökün altındaki
     lemmalar; gloss2_v2 token glosslarının sıklık listesi (ilk 8); aynı ayette en sık birlikte geçtiği kökler (ilk 8,
     ham ortak ayet sayısı — **birlikte geçiş ilişki demek değildir**). Veri: `uret.py` → `site/veri/profil.json`.
  2. *Ekip notu* (kiremit, etiket "yorum · aday — ölçüm değildir"): `notlar/kok_notlari.json`'dan. Not yoksa
     "Bu kök için henüz ekip notu yok." yazar. Lemma sekmesinde lemmanın kökünün notu gösterilir.
- **Geçişler ve arama sonucu aynı sûre akordeonunu kullanır**: sûre adı, ayet / kelime sayısı, küçük çubuk; sûreye
  tıklayınca o sûredeki eşleşen ayetler açılır — Arapça (eşleşme vurgulu), Diyanet meali, öneri meal ("taslak · Claude
  çalışma çevirisi"; iki satıra kısaltılır, tıklayınca tamamı) ve "ayete git". Yalnız açılan sûrenin ayetleri çizilir
  (ilk 60; "kalan ayetleri de göster").
- **Arama** (Arapça dizge / kök / lemma / öneri meal / Diyanet meal): sonuç yan panelde; kök ve lemma aramasında üstte
  Genel bakış da vardır. Oturum arama sayacı ve "betimleyicidir, bulgu değildir" uyarısı her sonuçta görünür.
- **Merkez** = okurken öne çıkarılacak sözcük. Seçtiğin sözcük bütün ayetlerde renklenir (dolu zemin + kalın), merkezin
  geçtiği ayetin kartı solda renkli şeritle işaretlenir, sûre başındaki şerit nerelerde geçtiğini gösterir. Seçicinin
  yanındaki **?** kısa açıklamayı açar. Merkez çubuğunda: "bu sûrede X ayette, Kur'an'da Y ayette"; **◀ önceki / sonraki ▶**
  (sûre sınırını aşar; sonda başa döner); **"Yalnız merkezin geçtiği ayetleri göster"** anahtarı (öbür ayetler gizlenir;
  bağlantıyla gidilen ayet soluk olarak görünür kalır). Seçenekler: Lafız (varsayılan), Rab göndergesi, Hitap kalıpları,
  kök / lemma (listeden), Rastgele eşleşik sözcük (lafza yakın sıklıkta lemma; sabit tohum; "sıradaki ↻"). Merkez bir
  okuma aracıdır, ölçüm sonucu değildir.
- **Farkı göster**: Diyanet ↔ öneri meal kelime farkı ve varsa meal kararı (e2 / e2c / e4 / e4b, KARARLAR md.).
- **Kısayollar**: `j` / `k` sonraki / önceki ayet · `n` / `p` merkezin sonraki / önceki geçişi · `/` arama · `Esc` paneli kapat.
  ("Yalnız merkez" açıkken `j` / `k` de merkez geçişleri arasında gezer.)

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

## Ekip notu ekleme (`notlar/kok_notlari.json`)
Bu dosya depoya girer (gitignore dışı). `uret.py` onu doğrulayıp `site/veri/kok_notlari.json`'a kopyalar; dosya yoksa
site yine çalışır ("henüz ekip notu yok"). Biçim:
```json
{
  "_meta": { "aciklama": "..." },
  "رحم": {
    "ozet": "2-4 cümle genel ekip notu",
    "uzmanlar": { "dilbilimci": "...", "matematikci": "..." },
    "etiket": "yorum · aday",
    "tarih": "2026-12-06",
    "kaynak": ["KARARLAR md. ...", "2:255"]
  }
}
```
- Anahtar kök, `tablolar/kok_envanteri.json`'dan **NFC ile kopyalanır**, elle yazılmaz; envanterde / morph'ta olmayan
  kök ve `ozet`i olmayan kayıt atlanır, hata "Hakkında" panelinde kırmızıyla listelenir (öbür notlar görünür).
- `uzmanlar` anahtarları ekip adlarıdır (`dilbilimci`, `matematikci`, `kozmolog`, `kriptolog`, `denetci`,
  `korpus_dilbilimci`, `metin_tarihci` …); sayfada Türkçe adlarıyla açılır bölüm olarak görünür.
- Notlar sayfada her zaman "yorum · aday — ölçüm değildir" etiketiyle, ölçüm bölümünden ayrı renkte durur.
- Değişiklikten sonra `python uret.py --katmanlar` (ya da `baslat.py`) ve sayfayı yenileyin.

## Zorunlu uyarılar (sayfada da var)
- Öneri meal = Claude çalışma çevirisi; Diyanet meali değildir; otoriter değildir; çelişkide oturum kaydı geçerlidir.
- Ekip yorumu = yorum / aday, ölçüm değildir.
- Kök / lemma: mustafa0x/quran-morphology + morph_duzeltme üst katmanı.
- Kontrol korpusu yok: Kur'an'a özgülük iddiası kurulamaz (KARARLAR md. 53d).
- Arama sayımları ve Genel bakış betimlemesi betimleyicidir, bulgu değildir; birlikte geçiş ilişki demek değildir.
- Ekip notu = yorum / aday, ölçüm değildir.
