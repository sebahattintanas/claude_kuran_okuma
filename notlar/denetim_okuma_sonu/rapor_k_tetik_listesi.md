**HÜKÜM: GEÇER** — md. 130 uygulaması (`k_tetik_dondur.py` f3a15820… → `k_tetik_listesi.json` 9bc96018…); engelleyici bulgu yok, 5 not (N1–N5).

# Denetim — md. 130 tetik + gölge liste dosyası (Mercek Oturum 25, gece; denetçi)

Denetlenen: `betikler/okuma2/k_tetik_dondur.py` (sha256 f3a15820fddf9e17c60733ea525c88704b738fb9e0830b178da927b2ad8f0240),
`tablolar/okuma2/k_tetik_listesi.json` (sha256 9bc96018638e44a291eea5d3e4e2ab0f68c76de98b4c99c52daedcbddf640bc8). İkisi de izlenmiyor (`??`); çalışma ağacı değiştirilmedi
(yalnız bu rapor yazıldı). Dayanak: KARARLAR md. 130 (kullanıcı: "(d) KZ2 + gölge liste"), md. 98b/98c, `Q12_KART_kullanici.md`, `OTURUM_2026-12-10_KAPANIS.md` Bekleyen 1.

## 1. Tekrarlanabilirlik ve kilitler
- İki koşu (`/tmp`'den, cwd farklı, `--cikti /tmp/kt{1,2}.json`): ikisi de 9bc96018…; depodaki dosyayla aynı. cwd bağımlılığı yok (KOK `__file__`'dan).
- `--sina`: 12/12 GEÇER, dosya yazmaz. `PYTHONHASHSEED` verilmezse çıkış 1 ("PYTHONHASHSEED=0 ile çalıştırın.").
- Çıktıdaki `betik_sha256` = f3a15820… (dosyayla aynı). `girdi_sha256` beş değer = dosyaların tam SHA'sı; önekler kapanış notu satır 49 ile aynı (742bfac5 / f0ab7100 / 9c79c3ac / 0b568c85 / 073dc524).
- Kilit sınaması (`/tmp/kopya`, yalnız gerekli 7 dosya kopyalandı; her girdiye 1 bayt eklendi): morph, morph_duzeltme, kok_envanteri, KZ2, diff → her biri "DUR: … önekiyle eşleşmiyor",
  çıkış kodu 2, çıktı dosyası oluşmadı; `yanit_t1.json` → "DUR: yanit_t1.json SHA'sı diff kaydıyla eşleşmiyor". Kilitler çalışıyor.
- KZ2 SHA'sı (0b568c85) a7353737 (2026-12-09 13:48) commit'inde kayıtlı; diff 24e6257e (2026-12-10 23:38). `diff_sonrasi_tasarim_notu`'ndaki "tetik listesi diff'ten önce SHA ile kilitlenmişti" doğru.

## 2. Tetik 26 (bağımsız ayrıştırma)
- `kozmolog.md` satır 8–11'i ayrı kodla ayrıştırdım (`**…**` sonrası gövde, parantez öncesi, `،` ile bölme, NFC): 26 lemma; A1 7 / A2 5 / A3 6 / A4 8. Ham KZ2 dizgelerinin hepsi zaten NFC.
- Dosyadaki `tetik_listesi` {lemma: sinif} = benim ayrıştırmam (birebir, sınıflar dahil). Hepsi `tetikler: true`, `kaynak: "KZ2 A"`, her biri envanterde tek kökte.
- Ortak 18 = KZ2 ∩ ajan t1 (bağımsız sayım); yalnız kozmolog 8 (أَبَدًا، أَجَل، بَحْر، جَبَل، حِين، رِيح، سَحاب، ماء) = dosyadaki `q26_t1_yalniz_kozmolog`.
  فَلَك: ajan t1 A1, KZ2 A2 → tetikte A2; `q26_t1_sinif_farki` tek kayıt, doğru.

## 3. Gölge 51 (bağımsız ayrıştırma)
- `yanit_t1..3.json` `metin` alanındaki ```json bloğunu ayrı ayrıştırdım: `secilen` 69 / 97 / 108; yineleme yok; ham dizgelerin hepsi NFC (274/274).
- t1 `secilen` − KZ2 = 51 = dosyadaki `golge_liste` (birebir). Sınıf: 51/51 ajan t1 sınıfıyla aynı (A1 8 / A2 8 / A3 23 / A4 12). `sinirda` gölgeye alınmamış (md. 130 "seçilen" ile uyumlu).
- Seçilme sayısı (3 tekrarda `secilen` içinde geçiş, NFC): 51/51 eşit; dağılım 3:44 / 2:4 / 1:3. `secilme_payda` 3 = diff `planlanan_r` = `gecerli_tekrar` (hatalı 0).
- tetik ∩ gölge = ∅. Gölgede 51/51 `tetikler: false`, `kaynak: "Q-26 ajan t1"`. `golge_notu` okuyuculara / `kacirilan`'a / okuma paketlerine gitmediğini ve karşılaştırmanın ayrı Seviye 3 kararı olduğunu yazıyor.
  `diff_sonrasi_tasarim: true` + notu var. `bilinen_sinirlar` md. 130'daki üç sınırı içeriyor.

## 4. NFC sorunu — ölçüm (biçim sayımı), sonra öneri
Sayım (yalnız biçim; ölçüm değil):
- `kok_envanteri.json`: 4635 kök–lemma çifti (4629 ayrı lemma anahtarı; 6 lemma iki kökte); 609 çift NFC değil. NFC'de çakışma 0. Kök anahtarlarında NFC olmayan 0.
- `veri/morph.txt` LEM alanı: 4776 tür, 619'u NFC değil (8595 belirteç). NFC'de çakışma 0. Envanterin 4629 lemma anahtarının 4629'u morph'ta **aynen** var → envanter anahtarı = morph ham biçimi.
- `morph_duzeltme.json` LEM: 292 geçiş, 49'u NFC değil.
- Ajan yanıtları (t1–t3) ve KZ2: hepsi NFC. Gölgedeki 4 lemmada (أَهِلَّة، خُنَّس، عَشِيَّة، كُنَّس) fark yalnız şedde–fetha sırası (ham: U+0651 U+064E; NFC: U+064E U+0651).
  Ajanın dizgesi = `lemma` (NFC), ≠ `envanter_anahtari` (ham). Tetik 26'nın hiçbiri etkilenmiyor (0).
Değerlendirme: CLAUDE.md "envanterden NFC ile kopyalanır" = kopyala, sonra NFC'ye çevir. `lemma = NFC(anahtar)` tam olarak bu. md. 130 "NFC envanter anahtarları" ifadesi 609 anahtar için
"hem aynen hem NFC" olamaz; ham anahtarı ayrı alanda tutmak izlenebilirliği korur, çelişki yaratmaz. **Öneri: çözüm kalsın.** Şart (N5): eşleştirici iki tarafı da NFC'ye çevirmeli.

## 5. Notlar (engelleyici değil)
- **N1** `bilinen_sinirlar[3]` = "Ardından Q-27 (md. 98c)." Bu bir sınır değil, sonraki adım (KARARLAR satırı ikisini aynı maddede veriyor; birebir kopya). İstenirse dondurmadan önce
  `sonraki_adim` alanına taşınır (SHA'lar değişir; yalnız o alanın değiştiği diff ile gösterilir). Bırakılırsa zarar yok.
- **N2** Kapanış notu / Q-12 kartı satır 46 `kaynak` değerlerini "KZ2 / ajan_t1" diye yazıyor; dosyada "KZ2 A" / "Q-26 ajan t1". Anlam aynı, dizge değil. Belge tutarsızlığı; okuma2_girdi.py
  `kaynak` dizgesine göre süzerse dosyadaki değeri kullanmalı.
- **N3** `--sina` içindeki `nfc` sınaması inşa gereği hep doğru (totoloji); `secilme_1_3` üst sınırı R yerine sabit 3. Sonucu etkilemez. Eksik olan yararlı sınama: her `lemma`nın
  NFC(morph LEM) kümesinde bulunması (bugün dolaylı olarak doğru: envanter anahtarları morph'ta aynen var).
- **N4** `anahtar_denetim.py` (betikler/, PYTHONHASHSEED=0): taban ile diff ≠ 0 — taranan 83806 / taban 83696 (+110), BOZUK 258 = 258. +26 bu iki yeni dosyadan (json 23 + py 3; bozuk 0);
  +84 taban commit'inden (a7353737) sonra commit'lenmiş dosyalardan (q26 çıktıları, uyum.py vb.) — md. 130'a ait değil. Tabanın yenilenmesi ayrı Seviye 1 iş. `turkce_denetim.py`: 0. `boyut_denetim.py`: çıktı yok (okuma metni yok).
- **N5** Eşleştirme kuralı yalnız `dizge_notu`'nda yazılı. `okuma2_girdi.py` (Bekleyen 5) ve şema ön-kaydı, morph LEM ve `morph_duzeltme` LEM'ini NFC'ye çevirip `lemma` ile karşılaştırmalı;
  aksi halde gölgede 4 lemma sessizce eşleşmez (gölge karşılaştırma sayıları düşer). YAPILACAKLAR'a madde önerilir.

## Kayıt
- Dondurma commit'i bu iki dosyanın ilk commit'i olmalı (ikisi de izlenmiyor; uygun). Commit'te bu rapor da yer almalı. KARARLAR'a temsilci onayı "temsilci onayı (md. 58c yetkisiyle)" olarak yazılır.
