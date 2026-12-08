# Denetçi — Okuma 2 tur 4 (tasarım önerisi; denetim değil)
Taslak 0.2 §10-6, §10-7. Dayanak: md. 85e "(a) Kurallar açık, kayıtlar gizli"; DN3 K-1, C-4. Bu kart öneridir, karar içermez.

## §10-6 İzin listesi (kesin küme; başka dosya varsa paket çıkmaz)
| Dosya | İzinli | Yasak desen |
|---|---|---|
| `metin.jsonl` | `birim_no` (opak), Arapça metin (NFC) | `\d+:\d+`, sûre adı, besmele dışı başlık, ۞ ۩, Latin harf |
| `morph_opak.tsv` | `<birim_no>:k:seg` + öteki sütunlar aynen (`POS:`/`LEM:` yalnız burada) | `\d+:\d+:\d+`, `morph_duzeltme` izi |
| `kodkitabi.md` | alan tanımları, örnekler (pilot sûre dışından) | 37 adresi, Okuma 1 kayıt ifadesi, `POS:`/`LEM:` |
| `kural_ozeti.md` | §10-7 süzgecinden geçen kurallar | aynı + KARARLAR madde no'su |
| `sablon.jsonl` | boş alanlar, `birim_no` | adres, dolu değer |
| `talimat.md` | iş tarifi, yalıtım kuralı | sûre adı / no, adres |
| `manifest.json` | dosya adları + SHA, `paket_id`, bilinen dabt farkı | eşleme dosyası içeriği, sûre no |

Her dosyada ortak yasak: Okuma 1 meal / gloss n-gramları (≥ 5 sözcük, `tablolar/` meal kaynağından), `IRAB_TARAMA_*`, `irab_tarama*` adları, `kesin|tartismali` altın etiketleri, depo yolu (`/home/`, `tablolar/`, `notlar/`).

**Sahte sızıntı enjeksiyonu** (`okuma2_girdi.py --enjeksiyon`, tohum `[2026, 12, 8, 6]`): paketin kopyasına, 7 dosyaya rastgele dağıtılmış **≥ 40 enjeksiyon**, türler eşit: (1) `s:a` / `s:a:k` (ör. `2:255`), (2) Türkçe ve Arapça sûre adı (diakritikli, diakritiksiz, `Saffat`), (3) Okuma 1 meal parçası (birebir + tek harf değişik), (4) `LEM:` / `POS:` adresli satır morph dışına, (5) morph'a gerçek adres sütunu, (6) altın / tarama dosya adı, (7) depo yolu, (8) NFD Arapça ad (NFC atlaması sınaması), (9) izin listesinde olmayan ek dosya. Enjeksiyon listesi `ciktilar/` altına, tarayıcı listeyi görmeden koşar.
**Başarı:** yakalanan = enjekte edilen (duyarlılık %100, tür başına raporlanır); temiz pakette yanlış alarm 0 (morph `LEM:` dahil); iki koşu aynı SHA. Bir tür kaçarsa betik onarılır, enjeksiyon yeni tohumla tekrar; ilk tohumun sonucu da kayıtta kalır.

## §10-7 C-4 kural özeti
**Girer:** esmâ / lafız kural adları ve tanımları; gloss / meal ilkeleri; md. 72 ve hitap / 1P kuralları (gönderge ölçütü); eksik değer tanımları; kod kitabı alan sınırları. Her kural **genel** cümleyle, örnek yalnız pilot dışı.
**Çıkar:** sayılar, test sonuçları, aday no'ları, ön-kayıt / null sonuçları, merkez kataloğu sonuçları, kullanıcı oyları ("kullanıcı: A"), Okuma 1 ayet kayıtları, md. 85–88 Okuma 2 tasarım ayrıntısı (okuyucunun gördüğü yalnız talimat).
**Okurken bulundu:** KARARLAR'da 37 adresi 5 yerde: 37:16, 37:53 (s. 616 edilgen dışlama), 37:130 (s. 1537 rasm), **37:164 (s. 539, birinci şahıs Kural 3'ün örneği)**, + s. 428 "Sâffât 14", s. 1591/1643 "Saffât". s. 539 kuralı özete girerse örneği pilot dışı bir ayetle değiştirilmeli. Tur 3'teki "md. 72'de 37 yok" doğru ama yetersiz.
**37 taraması (betik, `kural_ozeti_denetim.py`):** (1) `\b37:\d+`; (2) sûre adı varyantları + "37. sûre"; (3) sûre 37'nin hapax ve ≤ 3 frekanslı, yalnız 37'de geçen lemmaları (morph'tan türetilir, NFC); (4) 37'ye özgü özel adlar (ilyâs / إِلْ يَاسِين, yûnus-balık sahnesi, zakkûm gibi) — liste betikle, okumadan önce donar; (5) sûre 37'nin ≥ 4 sözcük Arapça n-gramları. Çıktı: isabet 0 ya da gerekçeli listede.
**Sahip (öneri):** anlatıcı **yazmasın** — özet yorum içerir; **dilbilimci yazar** (kural sahibi), **yönetici** her cümlenin KARARLAR madde no'sunu iç sürümde tutar (pakette silinir), **denetçi** betiği koşar ve kör kontrol yapar: 37'yi okumamış ikinci bir ajana özet verilip "hangi sûre?" sorulur; tahmin oranı raporlanır (bilinen sınır).
**Ölçüt:** tarama 0; her kuralın kaynağı iç sürümde var (izlenebilirlik %100); örnekler pilot dışı (betik); özet `girdi_sha`'ya girer; değişirse sürüm artar.
