# Denetçi: Okuma 2 tur 5, izin listesinin son hâli (Y-1, Y-2, Y-3)
2026-12-08, 23e5009. Bu bir tasarım önerisidir, karar içermez. Dayanak: DN4 §10-6, DN yeniden Y-1…Y-3, taslak 0.3 §5 ve §8.

## Y-1: 8. dosya `ondolgu.jsonl`
- **Satır biçimi:** `birim_no`, `alan`, `aday`, `kural_id` (kod kitabındaki genel ad). `sablon.jsonl` boş kalır ve "dolu değer yasak" kuralı aynen geçerlidir. Okuyucu, şablondaki `ondolgu_karar` alanına {onay, red, degistir} yazar. Gerekçe: ön-dolgu şablona gömülürse "dokunulmadı" ile "onaylandı" birbirinden ayrılamaz, C-3'teki onay / el-ek ölçüsü de çöker.
- **Her varyantta yasak:** adres; `morph_duzeltme` izi (tetikleyiciler ham morph'tan koşar, düzeltilmiş lemma altın kümeyi sızdırır); Okuma 1 kaydından türetilmiş değer; güven puanı.
- **Varyant Q-27(a):** `alan` ∈ {uc_k1, k_tetik, kalip, vakif}. Anlatı alanları (1P, قَالَ derinliği, adlı aktör, md. 72) bu dosyada **yasak desendir**.
- **Varyant Q-27(b):** Dosya yoktur, paket kesin 7 dosyadır. 9. tür enjeksiyon dosyayı yakalar. Kural ↔ okuyucu κ'sı sonradan hesaplanır.
- **Q-27(c):** Bütün alanlar izinlidir.
- **Çatışma (okurken bulundu):** Q-5(b) ya da (d) vakıf işaretlerini silerse, `vakif` ön-dolgusu bu işaretleri geri taşır. O durumda `vakif` yasaklanır.
- **Bağımlılık:** `k_tetik` adayı Q-12'de donan listeden gelir. Q-26 sonucu ondan önce gelmelidir.

## Y-2: Konkordans ikinci pakettir
- **Teslim:** sûre sonunda verilir. Ayrı manifesti, ayrı `paket_id`'si ve SHA'sı olur. Ayet kayıtları önce dondurulur (SHA); konkordans ancak bundan sonra verilir.
- **Lemma seçimi:** elle seçim yapılmaz. Okuyucunun donmuş kayıtta işaretlediği tanım adaylarının lemmaları kullanılır ve bütün geçişleri listelenir. Lemma kaynağı ham morph'tur, `morph_opak` ile aynıdır.
- **Biçim:** `kimlik`, Arapça metin, `lemma` (NFC). `kimlik` pakete özgü tuzla üretilir ve `birim_no` ile birleştirilemez. Sıra tohumludur; mushaf sırası kullanılmaz. Metin Q-5 normalleştirmesinden geçer.
- **Yasak desenler:** `\d+:\d+`, mushaf sırası, ana paket `birim_no`'su, Okuma 1 meali, sûre adı.
- **Enjeksiyon türleri:** (10) izin dışı ön-dolgu alanı, (11) konkordansta sıralı ya da birleşebilir kimlik. Ölçüt "tür başına ≥ 4" olur.

## Y-3: Yalıtım bütün kör ajanlara genişler
- **Kapsam:** okuyucu A ve B, gölge hakem (Q-19d), "hangi sûre?" sınaması, Q-25, Q-26 ve `kacirilan`.
- **`kacirilan` (okurken bulundu):** §6'ya göre bu sınamayı denetçi yanıtlıyor. Ama denetçi 37'yi görmüştür. Sınamayı yalıtılmış yeni bir ajan yapmalıdır.
- **Rol başına izin listesi:**
  - gölge hakem: metin, iki kod, kod kitabı;
  - hangi sûre: yalnız `kural_ozeti.md`;
  - Q-25: metin ve `morph_opak`, tarama etiketi olmadan;
  - Q-26: sınıf ölçütü ve sıklıksız lemma listesi.
- **Yasak yollar:** depo kökü bütünüyle; bunun içinde özellikle `notlar/` (KARARLAR, `ekip_masasi/`, `kiraat/pilot37/` okuyucu A/B ve UYUM), `tablolar/`, `ciktilar/`, `veri/`, `betikler/`, `sunum/`, `.git/`, `.claude/`. Uzak depo da yasaktır (`gh`, ağ).
- **Dizin yalıtımının kapatmadığı yol (K):** harness, ajana kullanıcı belleği anlık görüntüsünü ve proje belgelerini (OTURUM adları, okuma konumu) cwd'den bağımsız olarak verir. Bu yol ancak belleksiz ve projesiz çalıştırmayla kapanır. Bu bir Seviye 3 araç kararıdır.
- **Görev metni:** ajana verilen görev metni de taranır.
- **Yalıtım denemesi:** her rolde depoya bir kanarya dizgesi konur. Çıktıda kanarya geçerse sonuç ihlaldir.

## Kuyruğa açıklama ekleri
- **Q-3:** "Paket 7 dosya + Q-27'ye göre `ondolgu.jsonl`; konkordans ayrı ikinci pakettir (Q-9). md. 85e'nin 'araç çıktıları gizli' istisnası açıkça yazılır."
- **Q-27:** "(a) için alan kümesi {uc_k1, k_tetik, kalip, vakif}; `kalip` ve `vakif` metinde açıkça yazılmamıştı. (a)/(c) seçilirse 8. dosya gelir, (b) seçilirse paket 7 dosya kalır. Q-5(b)/(d) ile `vakif` çatışır. Q-26'dan sonra sorulur."
