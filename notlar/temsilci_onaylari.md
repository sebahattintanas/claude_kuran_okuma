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
