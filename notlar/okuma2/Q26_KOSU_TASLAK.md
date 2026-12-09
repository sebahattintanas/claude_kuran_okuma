# Q-26 koşusu — TASLAK (karar değil; commit edilmedi)

Kaynak kararlar: KARARLAR md. 98c (Q-26, kullanıcı: "(a) Bağımsız ajan kurar"), md. 98b (Q-12 kapsamı: "(a) A1–A4 ad lemmaları"; "dizgeler envanter anahtarlarına
bağlı (NFC)"; dondurma ayrıca Seviye 3), md. 96a/b (yalıtım; belleksiz API yolu), md. 125a (7 kör rol, Q-26 tetik kurucu bunlardan biri). Kuyruk:
`notlar/KUYRUK_okuma2.md` Q-12, Q-26, Q-29. Şema taslağı: §5 Y-3 izin listesi "Q-26 yeniden kurma (md. 98c): sınıf ölçütü + sıklıksız lemma listesi"; §11 Kalan 1 → 2 → 3 → 4.
Hazırlayan: yöneticinin teknik yardımcısı, 2026-12-09. Kur'an üzerinde ölçüm, test, API çağrısı yapılmadı.
Denetim: `notlar/denetim_okuma_sonu/rapor_q26_paket.md` (KALIR; Z-1, Z-2, Ö-1…Ö-9) ve `rapor_q26_paket_2.md` (KALIR; Z-3, Z-4, Ö-10, Ö-11) ve `rapor_q26_paket_3.md` (KALIR; Z-5, Ö-12, Ö-13) → bu sürümde işlendi (§7).

## 1. Gönderilecekler (izin listesi: iki dosya, başka hiçbir şey)

| Dosya | İçerik | SHA256 |
|---|---|---|
| `ciktilar/kor/q26/paket/paket.json` | `sinif_olcutu` (metin) + `lemmalar` (3159 ad lemması, NFC, alfabetik) | `961f1e452bad2c7cee2f0ddc3f2aae0c843f72c987d493f9ec8f8a7ef0ad43b7` |
| `ciktilar/kor/q26/talimat.md` | görev + JSON çıktı biçimi | `f8c477a3697024d674c4ca784441e6e109a9c36759c47a48231168c70217e43e` |

Gönderilmez: `ciktilar/kor/q26/manifest.json` (girdi SHA'ları, seçenekler, beklenen gövde SHA'sı).

- **Beklenen `gonderilen_sha256`** (model `claude-opus-5-5`, `max_tokens` 16000, sistem istemi yok): `e70518d9ec1b9d2d11eb286ffdfa7a9c89d3bdf71a2d565fe334feaa66fce4f1`.
  `kor_api.py oku` gövdesiyle ağsız (sahte `urlopen`) yeniden hesaplandı, eşit.
- Depoda `.gitattributes` `* -text` (md. 120): Windows checkout dosyaları değiştirmez. **Dosya SHA'ları tabloyla eşit olmalı; değilse koşu yapılmaz.**
- Üretim: `PYTHONHASHSEED=0 python3 betikler/kor/q26_paket.py` (varsayılanlar `--evren genis --morph-katman ham --olcut a`). İki koşu aynı SHA.
- Lemma evreni: `tablolar/kok_envanteri.json` lemma anahtarları (NFC) ∩ `veri/morph.txt`'te sütun 3 = `N` olan en az bir segmenti bulunan lemmalar.
  Envanter kısıtı md. 98b'den ("dizgeler envanter anahtarlarına bağlı (NFC)") ve KZ3 §3'ten gelir. Kök, sıklık, adres, sûre bilgisi pakette yok.
- **Ölçüt metni (paketteki hâli):**
  > Ölçüt: fiziksel evrenin bir öğesini, bir zaman birimini ya da bir gök/yer olayını adlandıran ad lemması.
  > Sınıflar: A1 — gök/yer · A2 — gök cismi · A3 — gece/gündüz · A4 — zaman birimi.
  > Seçim kök düzeyinde değil, lemma düzeyindedir.

  Kaynak: 1. cümle KZ2 A satır 7 aynen (yalnız kalın biçim düştü); sınıf etiketleri KZ2 A satır 8–11 = md. 98b (a) "gök, yer, gök cismi, gece / gündüz, zaman
  birimi"; son cümle KZ2 A "Kök tetiklemez" ile md. 98b'de seçilmeyen (c) "kök düzeyi"nden ("tetik" sözcüğü ajana tanımsız proje terimi olduğu için kullanılmadı).
  Önceki taslaktaki "her lemma kendi anlamıyla değerlendirilir" yarım cümlesi ve fiil cümlesi **çıkarıldı** (fiil cümlesi düzeltilmedi, çıkarıldı: "tetik"
  tanımsızdı; "listede fiil yok" da tam doğru değildi, pakette morph'ta başka yerde `V` olarak da geçen 3 lemma var).
- **Bilerek alınmadı (KZ2 A):** örnek lemmalar (satır 8–11); eşlikçi fiiller (satır 12) ve md. 98b "fiiller yalnız eşlikçi" cümlesi; sınır vakaları (satır 14);
  **çok anlamlılık kuralı** (satır 15: tetik mekaniktir, okuyucu `tetik_gecerli` yazar; bir lemmanın çok anlamlılık yüzünden liste dışı bırakılması); "liste
  dışında kalanlar" (satır 16–19: ışık, atmosfer, teolojik üst kat); "(S1, S2 dersi)".
- Yapı notu: paket ayrı bir alt dizinde (`paket/`), çünkü `kor_api.py oku --paket` dizindeki nokta ile başlamayan **bütün** dosyaları gönderir.

### Sızıntı denetimi
`PYTHONHASHSEED=0 python3 betikler/kor/q26_paket.py --denetim` → **TEMİZ (0 bulgu), rc 0**. Taranan:
- paket dizininde yalnız `paket.json`; anahtar kümesi tam {`sinif_olcutu`, `lemmalar`}; lemmalar dizge, tekil, NFC, envanterde, alfabetik, yalnız Arapça karakter;
- ölçüt ve talimatta **hiç Arapça harf** (U+0600–06FF, 0750–077F, FB50–FDFF, FE70–FEFF) ve KZ2 A bölümünün (`## A.` … `## B.`, satır 6–30) bütün Arapça sözcükleri
  (örnek lemmalar, eşlikçi fiiller, sınır vakaları, liste dışı) harekesiz karşılaştırmayla yasak (Z-2; liste çalışma anında karttan okunur);
- Latin metin NFKC + birleşik işaret sökülerek taranır (Ö-1): `\d+:\d+`; Saffât / Sâffât / Saffāt / NFD yazım; sûre / surah / sura; ayet / ayah / verse; Mercek; Okuma 2 /
  okuma2 / okuma-iki; pilot; proje, depo, rol adları; "tetik"; md. / Q- numaraları; depo yolları; sıklık sözcükleri; sayı sözcükleri (otuz … doksan, yedi…, thirty, seven…);
  Roma rakamı; Unicode sayı karakterleri (Nd / No / Nl; tam genişlik dahil) — yalnız A1–A4 izinli; Arapça sûre adı (hançer elif çözülerek); sûre deseni `\bsure\w*|\bsurah?\b|\bsurat\b` çekimli biçimleri (sûresi, sûrenin) yakalar (Z-4;
  "süre" de bu desene düşer — talimatta "süre" / "sure" geçmediği doğrulandı); İngilizce rol / proje ve "ilk okuma" (`cosmolog`, `lens`, `first reading`; Ö-10).
- **Lemma listesi = evren (Z-5):** `lemmalar`, manifestteki seçeneklerle (`evren`, `morph_katman`) yeniden üretilen evrenle birebir aynı değilse ihlal (eksik / fazla sayısıyla).
- **İzinli karakter kümesi (Ö-12):** ölçüt ve talimatta yalnız ASCII yazdırılabilir + satır sonu + Türkçe harfler (ç ğ ı İ ö ş ü, â î û) + `— – ’ …`; görünmez
  karakter, Kiril vb. ihlal. Harf aralıklı yazım için harfler bitiştirilip yasak gövdeler (saffat, mercek, okuma2 / okumaiki, kozmolog, cosmolog, surah, kuyruk,
  kararlar, claudekuran) ayrıca aranır.
- **Ham metin de taranır (Z-3):** `kor_api.py oku` dosyanın ham metnini gönderdiği için `paket.json` hem ayrıştırılmış alanlarıyla hem ham metniyle taranır
  (ham metinde Arapça harf yasağı yok, lemmalar Arapçadır); yinelenen JSON anahtarı (`object_pairs_hook`) ihlaldir.

`--denetim-sinama`: **49 sentetik enjeksiyon türü, 49/49 yakalandı; temiz pakette 0 → GEÇER.** Denetim 3'te eklenenler: lemmalar = yalnız kozmolog listesi, kozmolog + 4 başka,
 bir lemma çıkarılmış (Z-5); sıfır genişlik boşluk, iki Kiril homoglif, harf aralıklı sûre adı ve rol adı (Ö-12). Denetim 2'de eklenenler: yinelenen JSON anahtarı (sızdıran değerle ve zararsız
 değerle — ikincisini yalnız kanca yakalar), "sûresi", "sûrenin", İngilizce rol adı. Denetim 1'de eklenenler: kozmolog lemması ölçütte, KZ2 A sınır vakası
(satır 9 parantezi), KZ2 A eşlikçi fiil talimatta, KZ2 A dışı Arapça sözcük talimatta (Z-2); tam genişlik rakam, Roma rakamı, yazıyla sayı, NFD ve makronlu
sûre adı, surah, sura, verse, okuma-iki, "tetik" (Ö-1).

`anahtar_denetim.py` (Z-1): kaynakta Arapça dizge yok (hepsi `\u` kaçışlı); `betikler/` içinden çıktı tabanla (`ciktilar/anahtar_denetim_raporu_tohum0.txt`)
karşılaştırıldı: **BOZUK 258 = 258, BOZUK listesi farkı 0**; tek fark "taranan anahtar/sabit" sayı satırı (83696 → 83708). Taban değişmedi.

## 2. Kullanıcının Windows'ta yapacakları (depo kökünde, PowerShell)

1. Depoyu çek; dosyaları doğrula: `Get-FileHash ciktilar\kor\q26\paket\paket.json, ciktilar\kor\q26\talimat.md -Algorithm SHA256`.
   Değerler §1 tablosuyla **eşit olmalı**; değilse dur, yöneticiye dön.
2. Anahtarı yalnız o terminal için tanımla (betik anahtarı istemez, yazmaz): `$env:ANTHROPIC_API_KEY = "..."`.
3. **Önce ortam doğrulaması** (md. 96b; Kur'an metni göndermez, 4 geçmişsiz soru + kanarya):
   `python betikler\kor\kor_api.py dogrulama --cikti ciktilar\kor\q26\dogrulama_q26.json`
   Beklenen: bağlamda belge / bellek "yok"; sûre bildirilmedi; ilk cümle "boş"; kanarya "hayır". Biri farklıysa koşu yapılmaz.
4. **Her tekrardan önce** paket dizinini denetle (Ö-6): `Get-ChildItem ciktilar\kor\q26\paket` → yalnız `paket.json`. Başka dosya varsa dur.
5. **Koşu** (`oku` modu; yeni mod gerekmez — tek dosyalık paket + talimat, sistem istemi yok, tek geçmişsiz çağrı):
   `python betikler\kor\kor_api.py oku --model claude-opus-5-5 --paket ciktilar\kor\q26\paket --talimat ciktilar\kor\q26\talimat.md --cikti ciktilar\kor\q26\yanit_t1.json`
   Tekrar sayısı kararlaştırılırsa (§5 soru 1) her tekrar için 4. adım + aynı komut, yalnız `--cikti` `yanit_t2.json`, `yanit_t3.json` …; `--cikti` asla `paket\`
   içine verilmez. `--maks` verilmez (16000). Her kayıtta `gonderilen_sha256` = `e70518d9…e4f1` olmalı; değilse kayıt geçersizdir (diff betiği de reddeder).
6. Anahtarı terminalden kaldır (`Remove-Item Env:ANTHROPIC_API_KEY`); kayıt dosyalarında anahtar yoktur.

## 3. Yanıtın depoya gelişi
Kullanıcı `ciktilar/kor/q26/dogrulama_q26.json` ve `yanit_t*.json` dosyalarını commit + push eder (ya da yöneticiye verir). Yönetici çeker ve şunları
kayda geçirir: dosya SHA'ları, istek no'ları, `gonderilen_sha256` eşitliği, `model_yanit`, `durma` (`end_turn` değilse — ör. `max_tokens` — not edilir).

## 4. Diff adımı (koşu sonrası; yalnız kayıt, yorum yok)
`PYTHONHASHSEED=0 python3 betikler/kor/q26_diff.py --kozmolog-sha 0b568c85aa19b0aa03e6afcdd4b4ba0c4b4a3468f602ac60112d4d348b1a1ebf --planlanan-r <R> --ajan ciktilar/kor/q26/yanit_t1.json [yanit_t2.json …] --cikti ciktilar/kor/q26/diff.json`

- Karşı taraf (kozmolog listesi): **KZ2 A**, `notlar/ekip_masasi/okuma2_tur2/kozmolog.md` satır 8–11 (A1 7 · A2 5 · A3 6 · A4 8 = **26 ad lemması**; satır 12'deki
  11 eşlikçi fiil alınmaz, md. 98b "fiiller yalnız eşlikçi"). SHA256 `0b568c85…1ebf`; dosya kök commit'ten (04841c2e) beri değişmedi. Yazılış sırası git'ten
  doğrulanamaz (kart ve md. 98 aynı kök commit'te); tur numarasından (tur 2 < tur 7) md. 98b'den önce yazıldığı anlaşılır. 26 dizgenin hepsi envanter anahtarı
  (NFC) ve pakette (`paket_disi: []`). Bu liste pakete konmadı. Ayrı bir donmuş tetik listesi dosyası depoda yok.
- Kilitler (Ö-3, Ö-11): `--planlanan-r` zorunlu (eşik dosya sayısından türetilmez; verilmezse betik durur); `--kozmolog-sha` zorunlu, eşleşmezse betik durur (rc 2); her kaydın `gonderilen_sha256`'sı manifestteki beklenen değerle eşleşmezse o tekrar
  `hata` olur ve hiçbir kümeye girmez; çıplak yanıt JSON'u (kor_api kaydı değil) kabul edilmez.
- Çıktı: her tekrar için ortak (iki sınıfla), sınıfı farklı ortaklar, yalnız ajan, yalnız kozmolog; paket dışı dizge, geçersiz sınıf, yinelenen, NFC'ye çevrilen
  dizge sayısı ve listesi, `sinirda`, `baglam_beyani`. Birden çok tekrarda (Ö-4): seçilme sayısı; çoğunluk (n > planlanan R / 2), birleşim, kesişim (n = R)
  diff'leri; sınıf çoğunluğu eşitse "beraberlik", ayrı listede (sınıf farkı sayılmaz). Birincil küme seçilmez. JSON çitli bloklar açgözlü olmadan tek tek ayrıştırılır;
  birden çok geçerli yanıt nesnesi `hata`dır.
- Sentetik sınama depoda: `PYTHONHASHSEED=0 python3 betikler/kor/q26_diff_sinama.py` → **16/16 beklenen, rc 0** (`--planlanan-r` eksikse durma dahil; kayıt biçimi, çitli JSON + JSON olmayan
  ikinci blok, 3 sınıf farkı, 4 ekstra, paket dışı, A9, yineleme, NFD dizge, bozuk JSON, yanlış `gonderilen_sha256`, iki yanıt nesnesi, çıplak yanıt,
  R = 6 ve R = 2 toplu kümeler, beraberlik, kozmolog SHA kilidi, iki koşu aynı SHA). Seçimler kurala göre (dosya sırası), anlamdan bağımsız; Kur'an ölçümü değildir.

## 5. Açık sorular ve onay maddeleri (kullanıcıya gitmeden önce yönetici sınıflandırır)

**Karara bağlananlar (md. 126, 2026-12-09):** madde 1 → (b) R = 3, birincil 1. tekrar (md. 126a); madde 4 → (a) KZ2 A olduğu gibi (md. 126b); madde 6 → (a) kotaya girer (md. 126c). Açık: madde 0, 2, 5 (kuyruk Q-44, Q-42, Q-43).

0. **Koşunun kendisi — Seviye 3 (yeni madde, Ö-9).** md. 98c görevi onayladı; gönderilecek paketin içeriği (izin listesi: §1'deki iki dosya, SHA'larıyla) ve
   gerçek koşu (CLAUDE.md: gerçek koşu Seviye 3) için ayrı onay gerekir. (a) Paket ve koşu §1–§2'deki gibi onaylanır · (b) önce aşağıdaki sorular kapanır, paket
   yeniden üretilir, sonra onay · (c) koşu ertelenir. Eğilim (b).
1. **Tekrar sayısı R — Seviye 3** (md. 97a yalnız okuyucular için; Q-31 emsali). (a) R = 1 · (b) R = 3, birincil = önceden belirlenmiş 1. tekrar, çoğunluk ve
   seçilme sayısı ikincil · (c) R = 3, birincil = çoğunluk kümesi. Teknik eğilim (b) (model deterministik değil, Q-31 bulgusu). Çağrı başına gövde ≈ 70 KB.
   Çoğunluk eşiği planlanan R'den hesaplanır (diff betiği); bu kural ön-kayıtta sabitlenmeli.
2. **Lemma evreni — envanter kısıtı md. 98b ile çözülü; alt küme seçimi Seviye 2.** (a) geniş: envanterdeki bütün ad (N) lemmaları, **3159** (paket bu; varsayılan)
   · (b) dar: bütün N segmentleri özel ad (PN), sıfat (ADJ) ya da sıfat-fiil olanlar çıkar, **2187** · (c) yalnız PN-yalnız lemmalar çıkar, **3127**. Not: PN-yalnız
   32 lemma arasında bir yıldız adı (شِعْرَى) ve bir dağ adı (جُودِيّ) var; (b) / (c) bunları ajanın önünden kaldırır.
   **Bilinen sınır (Ö-7):** kökü olmayan 99 ad lemması envanterde yok, pakete giremez; aralarında أَمْس (dün), سَيْناء، سِينِين var. İki taraf da bunları seçemez.
3. **Morph katmanı — kayıt maddesi, soru değil.** Ham ve düzeltilmiş (`morph_duzeltme.json`, 281 kayıt) katmandan çıkan liste aynı (3159 = 3159, aynı dizi; tek lemma
   değişikliği 4:105:10:1 رَأَى → أَرَى, fiil). Paket ham katmandan (KZ2 A'nın "`veri/morph.txt`'ten" notu; md. 93b okuyucu kararıyla aynı yön); eşitlik manifestte.
4. **Kozmolog listesinin sürümü (diff'in karşı tarafı) — Seviye 3** (karşılaştırma tabanını belirler; (b) dondurmadan önce yeni liste sürümü demektir).
   (a) KZ2 A olduğu gibi (26 lemma, SHA `0b568c85…1ebf`) — varsayılan · (b) kozmolog koşudan önce güncel listesini envanter anahtarlı ayrı bir JSON'a yazar,
   SHA ile kilitlenir (`--kozmolog-json`) · (c) KZ2 A + KZ3 §5.7 notu (ışık lemmaları bilerek dışarıda; liste değişmez, yalnız not). Her seçenekte karşı taraf
   **ajan yanıtı görülmeden** kilitlenir (`--kozmolog-sha`).
5. **Sınıf ölçütü metni — Seviye 2.** (a) paketteki hâli (§1; varsayılan) · (b) (a) + "Işık ve atmosfer olaylarını adlandıran lemmalar bu dört sınıfa girmez"
   cümlesi (`--olcut b`; md. 98b'de **seçilen** (a)'nın, seçilmeyen (b)'ye göre dışarıda bıraktığı sınıflardan türer) · (c) kozmolog ölçütü örneksiz yeniden
   yazar; Arapça harf ve KZ2 A sözcük yasağı dahil sızıntı denetiminden geçer. Not: (a)'daki "gök/yer olayı" ifadesi atmosfer olaylarını kapsıyor okunabilir; KZ2 A
   ise atmosfer sınıfını dışarıda bırakırken A1'e iki atmosferik lemma (سَحاب، رِيح) almış. Diff'teki "yalnız ajan" ya da "yalnız kozmolog" farkları bu
   asimetriden de gelebilir; çok anlamlılık kuralının pakette olmaması da fark üretebilir.
6. **Kota — Seviye 3** (seviye belirsiz → üst). Q-26 koşusu "oturum başına en fazla 1 yeni gerçek koşu" kotasına girer mi? (a) girer · (b) girmez (ölçüm değil,
   kör ajan görevi). Eğilim (a), ihtiyat.

**Bilinen sınır (Ö-10):** sızıntı denetimi desen tabanlıdır; anlamsal sızıntıyı (ör. Latin çevriyazılı lemmalar ölçütte, başka dilde rol / proje
anlatımı) yakalamaz. Bu yüzden **ölçüt ya da talimat her değiştiğinde denetçi iki dosyayı gözle okur**; bu okuma koşu onayının (§5 madde 0) ön şartıdır.

**Bilinen sınır:** "37'yi görmemiş" yapısal olarak proje bağlamı için sağlanır (gönderilen gövde yalnız bu iki dosya, SHA'sı kayıtta). Modelin Kur'an'ı
önceden tanıması kapatılamaz; bu, okuyucularda `kaynagi_tanidi` ile kayda geçen sınırın aynısıdır.

## 6. Sonra: Q-12 dondurma kartı (Seviye 3, kullanıcının açık sözüyle; md. 98b)
Diff kaydı ve yönetici özeti hazır olunca kart yazılır. İçerik: diff sayıları (ortak / yalnız ajan / yalnız kozmolog / sınıf farkı / beraberlik), her "yalnız"
lemma için örnek ayet (Arapça + meal), (a) / (b) / (c) seçenekleri ve yöneticinin eğilimi. Seçenek metnini yönetici yazar. Dondurma kaydı: liste JSON'u + SHA,
`morph` / `morph_duzeltme` / envanter SHA'ları (KZ2 A dondurma sırası). Ardından Q-27 sorulur (md. 98c; şema taslağı §11 madde 4).

## 7. Denetim bulgularının işlenmesi (`rapor_q26_paket.md`)

| Bulgu | Yapılan | Dosya |
|---|---|---|
| Z-1 | Arapça dizgeler `\u` kaçışıyla; anahtar_denetim BOZUK farkı 0 | `q26_paket.py`, `q26_diff.py`, `q26_diff_sinama.py` |
| Z-2 | ölçüt / talimatta Arapça harf yasağı; KZ2 A bölümü sözcük yasağı; 4 yeni enjeksiyon türü | `q26_paket.py` |
| Ö-1 | NFKC + işaret sökme; makron, NFD, surah / sura / verse / ayah, sayı sözcükleri, Roma, Unicode sayı, okuma-iki, "tetik" | `q26_paket.py` |
| Ö-2 | ölçüt KZ2 A + md. 98b ile birebir; "kendi anlamıyla" ve fiil cümlesi çıktı; "bilerek alınmadı" listesi (çok anlamlılık dahil) | `q26_paket.py`, paket, §1 |
| Ö-3 | `--kozmolog-sha` zorunlu (rc 2), `gonderilen_sha256` kilidi, çıplak yanıt reddi | `q26_diff.py` |
| Ö-4 | planlanan R eşiği, "beraberlik", NFC çevirme kaydı, açgözlü olmayan blok ayıklama, sınama dosyası depoda | `q26_diff.py`, `q26_diff_sinama.py` |
| Ö-5 | CRLF payı kaldırıldı; dosya SHA'ları eşit olmalı | §1, §2, manifest notu |
| Ö-6 | her tekrardan önce `Get-ChildItem` | §2 |
| Ö-7 | md. 98b atfı; 99 köksüz ad lemması bilinen sınır | §1, §5 soru 2, `q26_paket.py` |
| Ö-8 | tarih iddiası düzeltildi | §4 |
| Ö-9 | sorular seviyeli; koşu onayı maddesi (0) | §5 |
| Z-5 (denetim 3) | lemma listesi manifest evreniyle birebir; 3 enjeksiyon türü | `q26_paket.py` |
| Ö-12 (denetim 3) | izinli karakter kümesi + bitişik tarama; 5 enjeksiyon türü | `q26_paket.py` |
| Ö-13 (denetim 3) | talimat maddesi "Yalnız `sinif_olcutu` metnine dayan. Başka bir listeyi hatırlamaya ya da tamamlamaya çalışma." → "Yalnız bu ölçüte ve bu listeye dayan." (madde bütünüyle değişti); talimat ve gövde SHA'sı yenilendi | talimat, manifest, §1 |
| Z-3 (denetim 2) | ham metin taraması + yinelenen anahtar ihlali; 2 enjeksiyon türü | `q26_paket.py` |
| Z-4 (denetim 2) | sûre deseni çekimli biçimleri yakalar; 2 enjeksiyon türü; talimatta "süre" yok | `q26_paket.py` |
| Ö-10 (denetim 2) | anlamsal sızıntı bilinen sınırı + denetçi okuma şartı; `cosmolog / lens / first reading / ilk okuma` desenleri | §1, §5, `q26_paket.py` |
| Ö-11 (denetim 2) | `--planlanan-r` zorunlu | `q26_diff.py`, `q26_diff_sinama.py`, §4 |
