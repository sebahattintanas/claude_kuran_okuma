# Denetçi: taslak 0.3 + kuyruk 0.3'ün yeniden denetimi. **Tur 5'e gider (dar kapsam)**

2026-12-08, 7f7e88e. Salt okur. **Gerekçe:** iki yeni K düzeyi çelişki var (Y-1, Y-2). İkisi de sabah 1'deki Q-3 kartının "kesin 7 dosya" içeriğini değiştiriyor. Kaynağı kart olmadan yönetici bunları kapatamaz. Tur 5: DN, KR, DB; birer soru.
Otomatik denetimler: `turkce_denetim` 0. `anahtar_denetim` taban diff'i 177 satır. Farkın tamamı tabandan sonra eklenen 14 dosyadan (md. 87d, `notlar/kiraat/pilot37/`); eski satırlar aynı. Taban yenilenmeli (Seviye 1).

## Eski bulgular
| Bulgu | Durum | Kanıt |
|---|---|---|
| K-1 | kapandı | §5 tablosu, Q-3. Kalıntı: Q-3 satır 44'te hâlâ `morph_girdi` yazıyor (`morph_opak.tsv` olmalı) |
| K-2 | kısmen | §1 doğru. Q-15 örneği hâlâ `ayet:12:39:dil:R2:1` biçiminde, yani adresli `kayit_id` gösteriyor. (a) "olduğu gibi" seçilirse sızıntı geri gelir |
| K-3 | kapandı (karar bekler) | Q-18, §8 yalıtım. Kapsam darlığı için Y-3'e bakın |
| C-1 | kapandı | Q-2, Q-4, Q-5, Q-10, Q-15, Q-16, Q-17 kartlarla eşleşiyor |
| C-2 | kapandı | §1, §5 bilinen sınırlar. Q-4 satır 51'deki "pilotta `B0001…` ayet numarasının kendisidir" ifadesi kural gibi okunuyor. "neden rastgele" diye yazılmalı |
| C-3 | kısmen | §4 taban κ var. Q-27'de "gerekçesi Tur 4'te yazılır" deniyor ama gerekçe yazılmadı. Y-1 ile birlikte ele alınmalı |
| C-4 | kısmen | Tasarım §5'te. Özet yazılmadı (§11-2) |
| C-5 | kapandı | §4 Hakem, Q-19 |
| C-6 | kapandı | Q-5(d), §3 tek küme, `islev` 9 değer, Q-10, MASI-α + κ |
| C-7 | kısmen | Tetik, kavram ve konkordans NFC'de. **Hizalama (H1) betiğinde ve doğrulayıcıda NFC yazılı değil.** `morph_opak` sütunları "aynen" taşıyor, yani NFC dışı `LEM:` okuyucuya gidiyor |
| C-8 | kapandı | `kuram_kaynagi` için "dış araç" araması 0 sonuç verdi |
| C-9 | kapandı (karar bekler) | §3, Q-20, Q-21, Q-28 |
| N-1 | kapandı | §6, Q-26 (seviye için Y-5'e bakın) |
| N-2, N-3 | kapandı | §6, §2 |
| DN4 §10-6/7 | kapandı | küçük düşmeler: "(morph `LEM:` dahil)", n-gram kaynağı |

## (1) Aktarım örneklemi
Evren: 114 satır, kart atıflı ve §1–§8 içinde. `random.Random(20261208)` ile çekilen satırlar: 15, 28, 38, 64, 73, 98, 104, 132, 150, 193. **9/10 doğru.** Satır 28'de `girdi_sha` içindeki "kural özeti" KD2 A'ya atfedilmiş, oysa kaynağı DN4 §10-7 (KD2 A yalnız metin + kod kitabı + talimat diyor).

## (2) Kuyruk ve kart uyumu (Q-1…Q-28)
C-1 tekrarlanmıyor. Küçük düşmeler:
- Q-5(d): KD2 D3'ün ikinci kolu ("ya da `kaynagi_tanidi` izi ayrı not eder") düşmüş.
- Q-5(a): MT2'deki "vakıf etkisi riski kayda geçer" düşmüş.
- Q-21 ve Q-27: "Tur 4" diye ileri tarih atılmış, iş yapılmamış.
- Q-3: md. 85e ("araç çıktıları gizli") istisnası açıkça yazılmamış. (a) seçilirse bu, kullanıcının Seviye 3 kararını daraltmak olur ve kartta söylenmeli.

## (3) Yeni çelişki ve sızıntı yolları
- **Y-1 (K) Ön-dolgunun taşıyıcısı yok.** §5 uç Kat 1 işaretlerini ve 🜂 tetiklerini (vakıf ve kalıp ön-dolgularını da) "açık" sayıyor. Oysa izin listesinde ön-dolgu dosyası yok ve `sablon.jsonl` için "dolu değer" yasak. Q-27(a) ile Q-3/Q-18'deki "kesin 7 dosya" aynı anda geçerli olamaz. Düzeltme: 8. dosya `ondolgu.jsonl` (opak, yasak desenleri aynı), ya da şablonda ön-dolgu istisnası. Biçimi KR yazar, izin listesini DN yazar.
- **Y-2 (K) Konkordans paket dışında.** Q-9(a) sûre sonunda bütün geçişleri istiyor ama izin listesinde bu dosya yok. Düzeltme: ikinci, sûre sonu paketi (ayrı manifest ve SHA) ya da 8./9. dosya. Teslim zamanını DB yazar.
- **Y-3 Kör ajanların yalıtımı yalnız okuyucuda tanımlı.** Kural özetinin "hangi sûre?" sınamasında, Q-19(d) gölge hakemde, Q-25 kör tahlilde, Q-26 yeniden kurmada ve `kacirilan` sınamasında ajan depoya erişirse KARARLAR, ◈K kayıtları ve artık `notlar/kiraat/pilot37/` okunabilir. "37'yi görmemiş" ancak K-3 yalıtımıyla sağlanır; §5'e bir satır.
- **Y-4** Q-15 örneği (K-2 satırına bakın).

## (4) md. 84b ve 85i
- **85i:** uyumlu (ayrı dosya, etiket, benzemeyen yan, sıra, yasak liste).
- **84b:** `dis_arac` etiketi dış kuramı görünür kılıyor ama birincil filtreden çıkarmıyor. Kullanıcının sözü "birincil olmaz". Etiketin bu sözü karşılayıp karşılamadığı bir yorumdur ve hiçbir Q'da sorulmuyor. Q-2'ye ya da Q-16'ya bir satır eklenmeli.

## (5) Seviye ve sabah sırası
- Sabah 1–3 DN3 (6) ile uyumlu; 28 Q birer kez.
- **Y-5:** Q-26 "Seviye 2" etiketli, oysa yeni ajan görevi. Q-25 ve Q-19(d) aynı gerekçeyle Seviye 3 → Q-26 Seviye 3 olmalı.
- Q-27 (sabah 4), sabah 1'de dondurulan 7 dosyayı bozabilir (Y-1). Ya Q-27 sabah 1'e alınmalı ya da Y-1 önce kapanmalı.
- Sabah 9 paketi: Q-22 eşik, bant ve H1–H3'ü birlikte taşıyor. md. 85h'nin "küçük farklar" ölçüsüne sığması tartışmalı. Q-22'nin tek kart olması önerilir.

## (6) 1.0 için kalanlar
**Karar beklemeyenler:**
1. Y-1, Y-2 (tur 5)
2. Y-3 satırı
3. Q-3'teki `morph_girdi` ve 85e notu
4. Q-15 örneği
5. Q-4 satır 51 ifadesi
6. Q-21 ve Q-27'deki "Tur 4" ifadeleri ile C-3 gerekçesi
7. C-7 için H1 ve doğrulayıcıda NFC
8. Satır 28 atfı
9. Q-26 seviyesi
10. §11-3: 37 listelerini denetçi koşar, çıktısını okuyuculara vermez. Bunu kabul ediyorum
11. §11-5: kozmolog yanıtı
12. Anahtar tabanının yenilenmesi

**Karar bekleyenler:** Q-1…Q-28, özellikle sabah 1 (Q-3, Q-4, Q-5) ve Q-18. Kural özetinin son sürümü bu kararlardan sonra yazılır.
