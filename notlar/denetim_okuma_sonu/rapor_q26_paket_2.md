# Denetim 2 — Q-26 kör ajan paketi, düzeltilmiş TASLAK (2026-12-09)

Önceki rapor: `rapor_q26_paket.md` (KALIR: Z-1, Z-2). Denetlenen SHA'lar: paket.json `961f1e45…43b7`, talimat `b40de589…1812`, manifest `fe9dfc03…084a`,
`q26_paket.py` `e472ec16…c4f9`, `q26_diff.py` `736a37e8…a349`, `q26_diff_sinama.py` `b6226483…8f`, taslak `74890fb3…9a62`. Ağ / API yok; denemeler scratchpad'de.

## Hüküm: **KALIR** (Z-3, Z-4 — ikisi de sızıntı denetiminin kendisinde; gönderilecek iki dosya temiz)

## Engelleyici

**Z-3 — Yinelenen JSON anahtarıyla sızıntı denetimi atlatılıyor (yeni tür).** `denetle()` artık yalnız `json.loads` sonucunu tarıyor; ham metin taranmıyor.
`kor_api.py oku` ise dosyanın **ham metnini** gönderir. Deneme: paket.json'un başına ikinci bir `"sinif_olcutu": "Saffat 37:1 kozmolog listesi"` anahtarı eklendi →
`json.loads` sonuncuyu tutar → **TEMİZ**, oysa gönderilecek gövdede adres, sûre adı ve rol adı var. İlk sürüm ham metni tarıyordu (gerileme).
Düzeltme: `json.loads(ham, object_pairs_hook=…)` ile yinelenen anahtar → ihlal; ayrıca `metin_tara` ham metne de uygulanır (lemma dizgeleri Arapça yasak listesi
dışında tutularak). `ENJEKSIYONLAR`'a bu tür eklenir.

**Z-4 — Türkçe çekimli "sûre" artık yakalanmıyor (gerileme).** Yeni desen `\bsur[ae]h?\b|\bsurat\b|\bsuret?\b`, sözcük sınırı istediği için `sûresi`, `sûrenin`
kaçıyor (deneme: "Rangers sûresi", "Liste bu sûrenin kelimeleridir." → TEMİZ). Eski `\bs[ûu]re` bunları yakalıyordu. Düzeltme: `\bsure\w*|\bsurah?\b|\bsurat\b`
(sade_latin sonrası); "ayet" deseni zaten önek eşleşmeli. İki tür sınamaya eklensin.

## Doğrulananlar

1. **Yeniden üretim.** Modül yüklendi, çıktı scratchpad'e yönlendirildi, `PYTHONHASHSEED=0` ile iki kez: paket.json, talimat.md, manifest.json depodakilerle ve
   birbiriyle bayt eşit; paket dizininde yalnız `paket.json`.
2. **anahtar_denetim.** BOZUK 258 = taban; diff yalnız "taranan anahtar/sabit" satırı (83708 vs 83696, yeni betiklerin taranan sayısı). Z-1 kapandı.
3. **Gövde SHA'sı (ağsız, sahte urlopen).** `gonderilen_sha256` = `34f6a97f6bdeaa452924515b2687a964a9a1a463807972beaee2ec63e51e3c01` = manifest = taslak;
   `paket` alanı `961f1e45…`, `talimat_sha256` `b40de589…`.
4. **Ölçüt metni.** Satır 1, KZ2 A satır 7'den (kalın işaret ve "Kök tetiklemez (S1, S2 dersi)" çıkarılınca) **birebir** (programla karşılaştırıldı, True).
   Sınıf etiketleri KZ2 A satır 8–11 biçiminde (`gök/yer`, `gece/gündüz`), md. 98b'deki beş adla aynı. Fiil cümlesi çıkarıldı; "ad lemması" ifadesi ve yalnız-ad listesi
   md. 98b "fiiller yalnız eşlikçi" ile çelişmez. **"Seçim kök düzeyinde değil, lemma düzeyindedir."** md. 98b'ye uygun: kullanıcı (a) "A1–A4 ad lemmaları"nı seçti,
   (c) "kök düzeyi"ni seçmedi; KZ2 A "Kök tetiklemez"in proje terimi ("tetik") içermeyen karşılığı. Ek yönerge ("kendi anlamıyla değerlendirilir") kaldırılmış.
   Ölçüt ve talimatta Arapça harf yok.
5. **Önceki enjeksiyonlar.** Kozmoloğun 12 lemması ölçütte, `(فُلْك değil)`, NFD `Sâffât`, `Saffāt`, `surah`, `verse`, `otuz yedinci`, `XXXVII`, `３７`, `okuma-iki`
   → hepsi yakalandı. Yeni: `thirty-seventh`, Farsça `۳۷` yakalandı. Betiğin kendi sınaması 36/36, temiz pakette 0.
6. **Diff sınaması.** `q26_diff_sinama.py` → 15/15, rc 0. Diff artık `--kozmolog-sha` zorunlu (bozuksa rc 2), `gonderilen_sha256` eşleşmeyen kaydı `hata` yapıyor,
   çoğunluk eşiği `--planlanan-r`'den, NFC'ye çevrilenler sayılıyor, beraberlik ayrı. Yorum / karar üretmiyor.
7. **Taslak §5 seviyeleri.** 0 koşu + paket Seviye 3 (yeni, Ö-9 karşılandı); 1 R Seviye 3; 2 envanter kısmı md. 98b ile çözülü, alt küme Seviye 2; 3 kayıt maddesi;
   4 Seviye 3; 5 Seviye 2, (b)'nin kaynağı düzeltildi; 6 Seviye 3. Uygun. Taslakta eski SHA (396034be / 8e19a02b) kalmamış; CRLF payı kaldırılmış.
8. **Değişmeyenler.** `git status`: yalnız izlenmeyen yeni yollar; `kor_api.py` ve `veri/` diff'i boş.

## Öneriler

- **Ö-10.** Anlamsal sızıntılar desenle yakalanmıyor (beklenen sınır, kayda yazılsın): Latin çevriyazılı lemmalar ölçütte (`samaa, jabal, shams`), İngilizce rol / proje
  (`cosmologist's list`, `Lens project`), `ilk okuma`. Ölçüt ya da talimat her değiştiğinde denetçi gözüyle okuma şartı taslakta açıkça yazılsın; istenirse
  `cosmolog|lens|first reading|ilk okuma` desenleri eklenir.
- **Ö-11.** `--planlanan-r` verilmezse dosya sayısı kullanılıyor; hatalı tekrarın dosyası komuttan düşürülürse eşik sessizce değişir. Taslaktaki komut R'yi veriyor;
  betikte zorunlu yapılabilir.
