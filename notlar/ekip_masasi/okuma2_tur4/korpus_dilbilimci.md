# Okuma 2 şeması, tur 4: korpus_dilbilimci kartı

Yazıldı: 2026-12-08. Öneridir, karar içermez. Okunanlar: taslak 0.2 (§10), tur 3 kartları (KR3, KZ3, KD3). Sûre 37'den örnek yok, istatistik yok.

## §10-1 Kenar dosyası: KR3'e katılıyorum, ayrı dosyalar
KD3 §4'teki tek `kenarlar.jsonl` önerimi geri çekiyorum. Gerekçe:
- **Doğrulayıcı:** iki kaydın alanları ortak değil. Tanım kenarında `kalip`, `islev`, `mesafe` var. Uç kaydında `pencere`, `kutup_a/b`, `iliski`, `yon` var. Tek dosyada `tur`a bağlı koşullu şema (oneOf) gerekir; yanlış dala düşen satırı yakalamak zorlaşır. Ayrı şema iki ayrı sert retle denetlenir.
- **Uyum:** ölçüler zaten ayrı (§4: kenar Dice/F1, Uç-F1(H1)). Hizalama betiği iki dosyayı ayrı okur, karışma olmaz.
- **Kontrol korpusu:** sınıflar farklı. Tanım kalıpları E (K-SORU K), uç kalıpları E, `iki_grup` K. Dosya başına bir sınıf eşlemesi, kontrol tarafında hangi satırın `uygulanmaz` olacağını belirsizlik bırakmadan verir.
- Benim `birlestirme` türüm uç katmanına aittir (Kat 3).

Önerilen metin (§1):
- eski: "KD3 §4 tek `kenarlar.jsonl` (`tur`: tanim / uc / birlestirme) önerdi → Tur 4."
- yeni: "Tek dosya önerisi geri çekildi (KD4). Kat 3 birleştirmeleri `uc_birlestirme.jsonl`'a yazılır (yalnız eklenebilir). Üç dosya da aynı soyağacı bloğunu (§2) ve opak kimlik biçimini taşır."

## §10-4 T / E / K yeri ve 🜂 listesinin sınıfı
**Yer: kod kitabı.** Sınıf, alanın tanımına ait bir özelliktir, tek bir satırın özelliği değildir. Satıra yazılırsa 6236 kopya oluşur ve bu kopyalar birbirinden kayabilir. Değer düzeyinde K olan alanlarda (ör. `konusan: Allah`) kod kitabı girişi bir `deger_sinif` tablosu taşır.
- eski (§2): "T / E / K satıra değil kod kitabı girişine (madde 11) yazılır, satır `kodkitabi_surum` taşır (Q-16 ile bağlı)."
- yeni: "T / E / K kod kitabı girişinde (madde 11) iki sütunla durur: `yontem_sinif`, `icerik_sinif`. Değer düzeyinde K için `deger_sinif` tablosu tutulur. Satır yalnız `kodkitabi_surum` taşır. Doğrulayıcı her alanın girişte sınıfı olduğunu denetler."

**🜂 listesi: KZ3'ün ayrımını benimsiyorum.** Liste, ad lemmalarını sınıflama ölçütüne göre seçiyor; bu ölçüt dilden bağımsızdır (yöntem T). Dizgeler ise morph lemma gösterimine bağlıdır ve kontrol tarafında bir eşleme tablosundan geçmeden koşamaz (içerik E). Benim KD3'teki "E" değerim içerik sınıfıdır, yani KZ3 ile çelişmez.
- eski (KD3 §2): "`k_tetik`, `cift` | mercek | E"
- yeni: "`k_tetik` | mercek | yöntem T / içerik E (eşleme tablosu md. 53d ön-kaydında) · `cift` türetilmiş görünüm, sınıfı üreticisinden (T)."

**Ad çakışması (yeni bulgu):** DN3 C-8 `yontem_sinif: dış araç` değerini kullanıyor; T/E/K de aynı adı kullanıyor.
- eski: "`yontem_sinif: dış araç`"
- yeni: "`kuram_kaynagi: dis_arac`"

Bu değişiklik §0, §3 (kavram, uç, K3) ve §9-10'daki her geçişte yapılmalı.
