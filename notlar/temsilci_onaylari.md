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
