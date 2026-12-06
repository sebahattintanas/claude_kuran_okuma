# T2 — aday havuzu triyaj turu: protokol (onaylı — md. 56c, 2026-12-06 19:07)

Karar: `notlar/KARARLAR_okuma_sonu.md` md. 56b. Bu tur yalnız **sınıflama** yapar; hiçbir test koşulmaz, hiçbir
istatistik hesaplanmaz. Payda md. 29(2) gereği **1040**, eşik 0,05 / 1040 = 0,0000481; triyaj paydayı küçültmez
(md. 30(16), md. 45).

## 1. Girdi
`betikler/t2_triyaj_girdi.py` → `tablolar/t2_tur/kaynak/parti_01…20.json` + `manifest.json`.
- Kapsam: numaralı 1034 adaydan şu çıkarılır: `durum == "KAPALI"` (90) · durumunda "KAPATILAMAZ" geçen (60; T7) ·
  1039–1042 (T3) · 1025 / 1027 / 1032 (T4, tamam). Kalan **877** aday; durum metni ne olursa olsun girer.
- Numarasız 8 kayıt (`D_geri_cekilenler`) paydada yok, girmez.
- Parti: numara sırasıyla 20 parti (~44 aday). Her kayıt aynen (bütün alanlar), grubunun adıyla.

## 2. Sınıflar (her aday için tek etiket)
- **K — kapalı / mükerrer / zaten sınanmış.** Kayıtta kapanış, düşme, geri çekilme, yapılmış ön-kayıtlı test ya da başka
  bir numarayla aynı hipotez var. Alan: `gerekce`, varsa `ayni_hipotez` (numara) ya da `kapanis_kaynagi`.
- **M — mekanik teste çevrilebilir.** Depodaki verilerden (`veri/morph.txt`, `veri/kuran_veri.json`, `tablolar/*`)
  insan yargısı gerekmeden ölçülebilir. Alanlar (taslak; ön-kayıtta kesinleşir):
  `olcu` (ne sayılır / ölçülür, birim) · `veri` (hangi dosya / alan) · `null` (karşılaştırma: permütasyon türü,
  konum-eşli mi, sûre içi mi) · `yon` (tek / iki yönlü; beklenen yön) · `dislanan` (motive eden gözlem: ayet(ler) —
  T2 kuralı gereği kendi testinden dışlanır) · `belirsizlik` (tanımda insan kararı gereken nokta varsa).
- **Y — yorum / sınanamaz.** Ölçüm için anlam yargısı gerekiyor, veri yok ya da iddia betimleme. Alan: `gerekce`,
  varsa `el_etiketiyle_sinanabilir` (true / false — ileride el kodlamasıyla teste çevrilebilir mi).

## 3. Tur
- Her parti **iki bağımsız kodlayıcı** (A, B): 40 ajan, en çok 20 eşzamanlı → iki dalga. Kodlayıcılar birbirini görmez.
- Kodlayıcı **hiçbir ölçümü koşmaz, sonuç hesaplamaz** (körlük: toplu testin sonucu önceden görülmez). Veri dosyalarına
  yalnız "bu alan var mı" diye bakabilir.
- Çıktı: `tablolar/t2_tur/parti_XX_A.json`, `parti_XX_B.json` (şema §2).
- **Uyum:** sınıf etiketinde Cohen κ (toplam ve parti başına); M–M eşleşmelerinde ayrıca **taslak örtüşmesi**
  (`olcu` + `null` aynı ölçüyü mü tarif ediyor — uyum ajanı "aynı / benzer / farklı" der). Ayrışan etiketler ve M–M
  "farklı" taslaklar uyum ajanlarına gider (en çok 20 eşzamanlı), iki kodlamayı görüp gerekçeli tek karar verir.
- Birleşim: `betikler/t2_triyaj_birlestir.py` → `tablolar/t2_triyaj.json`; her sayı dosyadan.

## 4. Turdan sonra (kullanıcı kararı)
Sınıf sayıları, κ, örtüşme ve örnekler kullanıcıya sunulur. M sınıfının ön-kayıt kapsamı (hepsi / öncelikli alt küme /
aileler hâlinde) o zaman kararlanır. Ön-kayıt → dondurma onayı → tek koşu. K ve Y adayları paydadan düşmez; raporda
"koşulmadı" diye sayılır.
