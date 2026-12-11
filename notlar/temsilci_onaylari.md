# Temsilci onayları (md. 58c yetkisiyle)

Yalnız Seviye 1 işler. Yönetici her oturum başında bu dosyadaki son oturumun kayıtlarını kullanıcıya listeler; kullanıcı herhangi birini geri alabilir
(geri alma = dosyanın git'teki önceki hâline dönmek). KARARLAR'a kullanıcı kararı olarak yazılmaz.

---

## 2026-12-09 — Mercek Oturum 25

### T25-1 — `anahtar_denetim` tabanının sayı satırı yenilendi (taranan 83629 → 83696; BOZUK 258 = 258)

`temsilci onayı (md. 58c yetkisiyle) — ciktilar/anahtar_denetim_raporu_tohum0.txt taban yenilemesi (yalnız "taranan" sayısı; BOZUK listesi bayt aynı) — öneren: denetçi (rapor_anahtar_taban.md §6 S1-2, rapor_anahtar_taban_2.md §6 S1-b; ön-kayıt aile3 §17 ön şart 9 / denetçi Z-3), denetçi: GEÇER (önceden yazılmış mekanik ölçüt: "ilk iki satır hariç diff = 0"; bu koşu için ayrı denetçi raporu yok — aşağıda)`

- **Ne:** `ciktilar/anahtar_denetim_raporu_tohum0.txt`'nin 2. satırı. Eski: `taranan anahtar/sabit: 83629   BOZUK: 258` → yeni: `taranan anahtar/sabit: 83696   BOZUK: 258`.
  Başka satır değişmedi (`git diff`: 1 satır silindi, 1 satır eklendi, yalnız satır 2).
- **BOZUK sayısı:** eski 258 / yeni 258. **Yeni BOZUK yok, kaybolan BOZUK yok** → yeni gerçek hata yok, sınıflanacak yanlış pozitif yok.
- **Diff özeti:** `diff eski_taban yeni_kosu` → tek hunk `2c2` (başlık satırı). İlk iki satır hariç SHA256 eski = yeni = `f1aac6ea8dd65a931da288786a581c93b4549d377ed0cc8162d0e45d15f969e6`.
- **SHA256 (tam dosya):** eski `eaf0b597fa7ce37435d98f6bc59112f678fb458bf1acd1fe7e2cac42f9559162` (md. 104a tabanı, d41cbfe) → yeni `58e2ae67df381b5984b4acd1b537ca2215079c1022bab5efc2996ff91d140d83`.
- **+67'nin kaynağı** (taban d41cbfe → HEAD `bdfde50a`, değişen `.py` / `.json` dosyalarında betiğin kendi sayma kuralıyla; toplam tam tutuyor):
  `betikler/aile3_t3_kapi.py` +28 · `ciktilar/aile3/t3_v2_duman_iki_D2_rho0.json` +18 · `betikler/aile3_k7_liste.py` +8 · `betikler/aile3_t3.py` +6 ·
  `tablolar/aile3_k7_liste_TASLAK.json` +4 · `tablolar/aile3_k7_liste.json` +2 · `ciktilar/aile3/t3_v2_duman_iki_D2_rho0.gunluk.json` +1 = **+67**. Bu dizgilerin hiçbiri BOZUK değil.
- **Usul (rapor_anahtar_taban.md §1, §4, §7; rapor_anahtar_taban_2.md §1, §6 S1-b; CLAUDE.md "Teknik dersler"):** `cd betikler && PYTHONHASHSEED=0 python3 anahtar_denetim.py`
  (`-I` / `-E` yok — PYTHONHASHSEED'i yok sayarlar); betik KOK'u `__file__`'dan alır (cwd bağımsız), korpus `veri/morph.txt`. Çalışma ağacı temizdi (`git status` boş, izlenmeyen dosya yok);
  ayrıca `git archive HEAD` (bdfde50a) temiz kopyasında koşuldu → canlı koşuyla **bayt eşit** (`veri/morph.txt` iki yerde aynı, `cmp`).
  Canlı ağaçta iki koşu bayt eşit; taban yazıldıktan sonraki üçüncü koşu yazılan tabanla bayt eşit.
- **Şartların durumu (açıkça):** (1) uzman önerisi — VAR (denetçi S1-2 / S1-b; ön-kayıt ön şart 9 "taranan farkı yenilenir ya da gerekçesiyle kayda geçer").
  (2) denetçi GEÇER — denetçinin önceden yazdığı ölçüt ("ilk iki satır hariç diff = 0"; "ölçüt BOZUK listesi farkıdır", YAPILACAKLAR KAPANDI kaydı) **mekanik olarak sağlandı**;
  bu koşu için ayrıca denetçi raporu **yazılmadı** (Mercek Oturum 22'deki emsal gibi onay mekanik diff/SHA kanıtına dayanır). (3) itiraz — yok.
  İş, BOZUK içeriğini değiştirmeyen bir sayı eşitlemesidir (md. 104a'daki kullanıcı kararının içeriği aynen). Kullanıcı geri almak isterse eski dosya git'te (`04841c2e`).
- **Not (eskimiş kayıt):** 2026-12-08 (Mercek Oturum 21) kapanışındaki "denetçi: 177 satır fark, taban bayat" ifadesi md. 104a (taban 70 → 258, 04841c2e) ile **kapanmış**tır;
  bugün BOZUK listesinde fark 0. Kalan tek fark buradaki sayı satırıydı.
- **Uyarı:** `taranan` sayısı her yeni `.py` / `.json` dosyasında yine kayar (ör. `aile3_t3.py` sürüm 4, kapı çıktıları). Ölçüt BOZUK listesidir; sayı satırı farkı tek başına borç sayılmaz.
- Commit / push yapılmadı (yöneticinin işi).

---

## 2026-12-10 — Mercek Oturum 27

### T27-1 — taban–morph kelime hizası (taslak kaydı)
`temsilci onayı (md. 58c yetkisiyle) — taban–morph kelime hizası: betikler/okuma2/taban_morph_hiza.py (f5cce614…c794), ciktilar/okuma2/taban_morph_hiza.json (38e8b207…9846) ve notlar/ekip_masasi/okuma2_tur6/metin_tarihci.md'nin depoya taslak kaydı (3 sapma sınıflı: 37:130 tanım kaynaklı, 12:39:1 / 12:41:1 taban kaynaklı; morph kaynaklı 0) — öneren: metin_tarihci, denetçi: GEÇER (rapor_oturum27_tur6.md §1)`
- Açık öneriler (engelleyici değil): Ö1-1 `SINIF` dörtlü anahtar, Ö1-2 kıraat notu "bellekten, doğrulanmadı", Ö1-3 sıfır sayaçlar açık; uygulanırsa SHA değişir → yeni denetim + ayrı kayıt.

### T27-2 — uyum + hizalama v0.1.1 (DONMAMIŞ taslak kaydı)
`temsilci onayı (md. 58c yetkisiyle) — uyum + hizalama v0.1.1: betikler/okuma2/uyum.py (SURUM 0.1.1, a1887112…cdaa), betikler/okuma2/uyum_sinama.py (2c2989ab…aa63; 35/35) ve notlar/ekip_masasi/okuma2_tur6/matematikci.md'nin DONMAMIŞ taslak olarak depoya kaydı — öneren: matematikci, denetçi: GEÇER (rapor_oturum27_tur6.md, Ek: v0.1.1 yeniden denetimi)`
- S1–S10 varsayılanları onaylanmış sayılmaz (kuyruk Q-45…Q-49). Dondurma Seviye 3.

### T27-3 — kozmolog kartının kaydı
`temsilci onayı (md. 58c yetkisiyle) — notlar/ekip_masasi/okuma2_tur6/kozmolog.md (KZ6) kartının depoya kaydı — öneren: kozmolog, denetçi: GEÇER (rapor_oturum27_tur6.md §3)`
- Ad açıklığı (taslak sat. 101–102 → `kuram_kaynagi: dis_arac`) uygulanmadı (diff denetimi bekler); §11-8 "kapandı" yazılmadı, yalnız durum notu (üst seviyeye çıktı; kuyruk Q-51).

### T27-4 — 12:39 / 12:41 morph gözleminin "bekliyor" kaydı
`temsilci onayı (md. 58c yetkisiyle) — metin_tarihci §6-3 (12:39 / 12:41 morph i'râb gözlemi) "bekliyor" kaydı, dilbilimci değerlendirmesine — öneren: metin_tarihci, denetçi: GEÇER (rapor_oturum27_tur6.md §1 Ö1-4)`
- Dilbilimci değerlendirdi (DB6, `kesin`); düzeltme Seviye 3 → kuyruk Q-52. "Okurken fark edildi" etiketi korunur.

---

## 2026-12-11 — Mercek Oturum 25 (gece; kripto hattının devamı — sabah hattı Oturum 27 kapandıktan sonra Okuma 2 işleri bu oturumda sürdü)

### T25-2 — md. 130 uygulaması: 🜂 tetik + gölge liste dosyası (dondurma commit'i için dosya uygunluğu)
`temsilci onayı (md. 58c yetkisiyle) — md. 130 uygulaması: betikler/okuma2/k_tetik_dondur.py (SURUM 1.0.0; sha256 f3a15820fddf9e17c60733ea525c88704b738fb9e0830b178da927b2ad8f0240) → tablolar/okuma2/k_tetik_listesi.json (sha256 9bc96018638e44a291eea5d3e4e2ab0f68c76de98b4c99c52daedcbddf640bc8); tetik 26 = KZ2 A (KZ2 sınıfı, فَلَك A2), gölge 51 = Q-26 ajan 1. tekrar yalnız-ajan (`tetikler: false`) — öneren: kozmolog (betik; md. 130 "Gereği"), denetçi: GEÇER (rapor_k_tetik_listesi.md)`

- **Dayanak:** KARARLAR md. 130 (kullanıcı: "(d) KZ2 + gölge liste") — dondurma kararı kullanıcınındır (Seviye 3, verildi). Bu onay yalnız dosyanın kararı birebir uyguladığını kayda alır;
  `OTURUM_2026-12-10_KAPANIS.md` Bekleyen 1 işi Seviye 1 sınıflar. Dondurma commit'i iki dosyanın ilk commit'idir; denetim raporu aynı commit'e girer.
- **Girdi SHA'ları (betikte kilitli; kilit sınaması geçti):** morph 742bfac5… · morph_duzeltme f0ab7100… · kok_envanteri 9c79c3ac… · KZ2 (okuma2_tur2/kozmolog.md) 0b568c85… · Q-26 diff 073dc524….
- **Denetim özeti:** iki koşu cwd'den bağımsız olarak bayt eşit; `--sina` 12/12; tetik 26 ve gölge 51 bağımsız ayrıştırmayla birebir; tetik ∩ gölge = ∅; seçilme sayıları 51/51 eşit.
- **NFC:** `lemma` = NFC(envanter anahtarı), `envanter_anahtari` = ham anahtar aynen. CLAUDE.md "NFC ile kopyalanır" kuralının uygulamasıdır, ayrı kullanıcı kararı değildir (kanonik eşdeğerlik; etkilenen
  yalnız gölgedeki 4 lemma — أَهِلَّة، خُنَّس، عَشِيَّة، كُنَّس — şedde/fetha sırası; tetikte 0). Kullanıcı geri almak isterse bu kayıt üzerinden söyler.
- **Şartlar:** (1) uzman önerisi — VAR. (2) denetçi GEÇER — VAR (engelleyici yok; N1–N5 notları). (3) itiraz — YOK. Ek şart (commit öncesi `sha256sum` iki tam değerle eşit) — yönetici sağladı.
- **Notlar:** N1, N3 uygulanmadı (zorunlu değil). N2 (kaynak dizgesi) ve N4 (anahtar tabanı, bu commit'ten sonra) ayrı Seviye 1 işler. N5 YAPILACAKLAR'a: eşleştirme `lemma` alanıyla;
  GOLGE_KARSILASTIRMA_TASLAK.md §3.1 / §8 "envanter anahtarı" ifadesi kart öncesi netleştirilir. Gölge karşılaştırmasının tanımı bu onayın kapsamında değil (Seviye 3, ayrı kart).

---

## 2026-12-11 — Mercek Oturum 28

### T28-1 — `kor_api.py` `--dogrulama-maks` onarımı (md. 136 doğrulaması için araç)

**(1) İlk değerlendirme — bekliyor.** Şartlar: (1) uzman önerisi — YOKTU (öneren genel araç ajanı, ekip uzmanı değil; denetçinin seviye değerlendirmesi öneri yerine sayılmadı); (2) denetçi GEÇER — VAR
(`notlar/denetim_okuma_sonu/rapor_kor_api_dogrulama_maks.md`); (3) itiraz — yok. Eksik şart nedeniyle "bekliyor"; açılış yolu (i) matematikçinin yazılı görüşü.

**(2) Açıldı — onaylandı.**
`temsilci onayı (md. 58c yetkisiyle) — betikler/kor/kor_api.py --dogrulama-maks onarımı (sha256 12bb59ae5042d23b8fd908fb124007e02da557fdf037f810ff7dd738575ffc34 → 763eb5183d74d9d5f988524967621e23b1e9f8df6c90a7131a7e00f481b5e3d0; not notlar/okuma2/KOR_API_DOGRULAMA_MAKS_DEGISIKLIK.md) — öneren: matematikci (notlar/okuma2/KOR_API_MATEMATIKCI_GORUSU.md), denetçi: GEÇER (rapor_kor_api_dogrulama_maks.md)`
- **Sınıf:** sonucu etkilemeyen araç onarımı. Varsayılan 500 eski gövdeyi bayt bayt korur (2 model × 4 soru); 2026-12-08 ve Q-26 `gonderilen_sha256` değerleri yeniden üretildi; 16000'de fark kümesi = {max_tokens};
  `oku` (Q-26 `e70518d9…`) ve `sure_tahmin` (`eada7831…`) gövdeleri değişmedi; kayda yalnız alan eklenir; betik donmuş değil, eski SHA'ya bağlı donmuş manifest yok.
- **Ölçümün sınırı (matematikçi şartı):** 16000 doğrulaması "16000 kabul edildi mi (400 gelmedi mi)" sorusunu yanıtlar; "16000 yeterli mi" sorusunu yanıtlamaz. Yeterlilik P-4 provasının ve pilotun işidir (md. 140).
- **A tarafı kanıtı (matematikçi B2):** Q-26 gövde SHA'sı (`e70518d9…`, max_tokens 16000), t1–t3 200 / end_turn / claude-opus-5-5; yeni araç sürümüyle yeniden sınanmadı; tarih farkı nedeniyle sağlayıcı tarafı değişikliği dışlanamaz.
- **Bu onayın kapsamı DIŞINDA:** (a) matematikçi başarı ölçütü (3)(a)–(f) — md. 136 (b)'nin düşme koşulunu tanımlar → Seviye 2, koşudan önce kullanıcıya; (b) fable + opus komutlarının tek doğrulama
  koşusu sayılması → kota yorumu, Seviye 3, kullanıcıya; (c) 16000 ile gerçek koşu → Seviye 3; (d) denetim B1 (komuta `--dogrulama-maks 16000 --cikti …` eklenmesi) → yöneticinin kayıt işi, koşudan önce zorunlu;
  (e) B4 / B5 belge notları uygulanmadı (uygulanırsa SHA değişir → yeni denetim + ayrı kayıt); B3 hata kaydı yazan değişiklik istenirse ayrı araç onarımı.
- **Commit şartı (denetim B6, şema denetimi E-2):** yalnız `betikler/kor/kor_api.py`, `notlar/okuma2/KOR_API_DOGRULAMA_MAKS_DEGISIKLIK.md`, `notlar/okuma2/KOR_API_MATEMATIKCI_GORUSU.md`, denetim raporu;
  `git add -A` yok; commit sonrası `git show HEAD:betikler/kor/kor_api.py | sha256sum` = `763eb518…`; bu commit T28-2 şema commit'inden ÖNCE.
- **Şartlar:** (1) uzman önerisi — VAR (matematikçi, yazılı, "öneriyorum, itirazım yok"). (2) denetçi GEÇER — VAR. (3) itiraz — YOK.

### T28-2 — Okuma 2 şema taslağı 1.1.6 → 1.1.7a (DONDURULMADI): md. 135–140'ın metne işlenmesi + denetim Z-1 + belge notları
`temsilci onayı (md. 58c yetkisiyle) — notlar/ONKAYIT_okuma2_sema_taslak.md 1.1.6 → 1.1.7a (sha256 3bf2d301f7170ba7054cfa2dddb20f2e90455017e018dd0306d302167570a539 → 1a38a4e2b7f88812ef8360b87deee031f5a37d0de609906ef06b958257bf897b), notlar/okuma2/PILOT_KRITIK_YOL.md (164e190455291a3d6c32cc0ca3ae6da15e1e1061149de73339621eb4d716d5a9 → d8c8375c89f37e74cd0ca1c8ccc2a2c3d1f7db1e92101b39a0d27b132c826ece), yeni notlar/okuma2/SEMA_117_DEGISIKLIK.md (eb37316e6408ade61c6cb8df2e218783cc09f43bf51d64563fc0d2ecee634bfc); DONDURULMADI — öneren: matematikci (SEMA_117_DEGISIKLIK.md, "Seviye 1 aday belge işi"), denetçi: GEÇER (notlar/denetim_okuma_sonu/rapor_sema_117.md: (A) 1.1.6 teyidi GEÇER; (B) 1.1.7 KALIR dar Z-1 → "Ek — 1.1.7a fark teyidi" GEÇER, E-1…E-3 hafif)`
- **Sınıf:** diff ile doğrulanmış belge işi — kullanıcının verdiği kararların (md. 135–140) "Gereği"nin metne işlenmesi. Yeni karar yok, ölçüm yok, betik değişmedi. Altı kullanıcı sözü KARARLAR ile birebir (denetim B.1).
- **Diff kanıtı:** HEAD → 1.1.7: 19 hunk, hepsi eşlemede; 1.1.7a → (eşlemedeki on değişiklik geri alınınca) 1.1.7 `6c33baf9…` bayt eşit; PILOT'ta tek ek fark §3 "Güncel yönlendirme".
  §6 gölge bloğu bayt eşit (45 satır, 7738 bayt, `dfb1f5e4…`). NFC evet. `turkce_denetim.py` 0. `anahtar_denetim` farkı yalnız bilinen 2. satır (83827 / 83696; BOZUK 258 = 258).
- **Z-1:** §12-16 açık madde (karar yok) + §2 sat. 59, §5 K-1 sat. 215, Y-3 sat. 275 atıfları.
- **Onay, şunları KARAR olarak onaylamaz (açık kalır; dondurmadan önce kullanıcıya):** §12-10 "ikinci okuma" yorumu; §12-14 Ö-B8 "varsayılan okuma (karar değil)"; §8 matematikçi sınıflandırma önerisi; §6 Ö-B1 notu.
- **Uygulanmayanlar:** §8 "denetçi sınıflandıracak" satırları ve denetçi B.5 / Ö-B5 / Ö-B6 önerisi (aşağıdaki seviye notu); Ö-A1, Ö-A2, Ö-B2, Ö-B4, E-1, E-3.
- **Emsal notu:** 1.1.2–1.1.6 işlemeleri için bu dosyada temsilci kaydı yok (denetimli yönetici commit'leri). En yakın emsal T25-2 ve T27-2.
- **Şartlar:** (1) uzman önerisi — VAR (matematikçi). (2) denetçi GEÇER — VAR. (3) itiraz — YOK.

### T28 seviye notları (onay değil; kayıt)
- **Denetçi B.5 sınıflandırmasının §8 / PILOT §2'ye işlenmesi → Seviye 2 (toplu kart olabilir); 8c tek tek Seviye 2; satır 15 (altın isabeti, şart 2) Seviye 3.** md. 138 Seviye 3 usul kararı; B.5 satır böler,
  §8'e beş yeni satır ve plan A'ya ekleme getirir; öneren denetçi olduğundan bağımsız GEÇER sağlanamaz. Kart öncesi matematikçinin yazılı uyum görüşü.
- **Şema §5 "≥ 40 enjeksiyon, 9 tür eşit" → "11 tür, tür başına ≥ 4 (en az 44)" → Seviye 1 (sayı eşitleme).** Henüz yapılmadı.
- **`rapor_golge_kart.md` §6 O-1 "kullanıcıya sorulmaz" sınıflamasının denetçi tarafından geri çekilmesi (rapor_ka4_ka5_ka6_kart.md B-12) → Seviye 1 defter kaydı** (yükseltme yönünde). `rapor_golge_kart.md` değiştirilmez. Sonucu olan K-A5b kartı Seviye 3, kullanıcıya.
