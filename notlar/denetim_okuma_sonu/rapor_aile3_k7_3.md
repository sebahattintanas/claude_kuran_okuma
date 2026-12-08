# Denetçi raporu — Aile 3 Aşama 1, K7 liste ayetleri, yeniden denetim (rapor K7-3)

**Tarih:** 2026-12-09 · **Denetlenen:** git e694eedf. Betik `betikler/aile3_k7_liste.py` 6cf26bad…, liste `tablolar/aile3_k7_liste.json` 62f1cec6… (k7-1.1), kart `dilbilimci_k7_2.md` eki.
**Kapsam:** yalnız rapor K7-2'nin Z-5, Z-6, Ö-2, Ö-7, Ö-8 maddeleri ve yeni SHA'lar.
**Körlük:** `aile3_t3.py` çalıştırılmadı, `ciktilar/aile3/` açılmadı, harf istatistiği hesaplanmadı. Ön-kayıt değiştirilmedi.

## 1. SHA ve yeniden üretim: tutuyor
- Depodaki betik 6cf26bad9d9b772832c2b460e0c3dbc63dee80afa96546ce164ab0691832a84a, liste 62f1cec604cd26a587aebb8e456ff35fdf68c8cd6d18079a375cc29c7826d2cf. İkisi de bildirilen değerle eşit.
  `_meta.betik_sha256` de eşit.
- Üç koşu yapıldı ve hiçbiri depoya yazmadı:
  1. Çıktı `/tmp`'ye, cwd `/tmp`, `PYTHONHASHSEED=0`.
  2. Çıktı `/tmp`'ye, cwd `/`, `=31`.
  3. Betiğin `/tmp`'deki kopyası argümansız, cwd `/home`, `=5`.

  Üç çıktı da 62f1cec6…. Koşudan önce ve sonra alınan 7 dosyalık SHA listesi `sha256sum -c` ile tuttu. `git status` temiz.
- `liste` k7-1.0 ile birebir aynı (68 kayıt, bütün alanlar). Kimlik özeti 52b0cfbc543a6b7a5fad4b7b62fc75092a62248c07ac290260227ac084a3a976 ve betikte assert'li.
- eb331ec4 → e694eedf betik diff'i yalnız şu değişiklikleri içeriyor: SURUM; `zamir_ekli_harf` (docstring ve `SUFF` şartının kaldırılması); [6]'ya eklenen kasem cümlesi; `BEKLENEN_OZET` sabiti ve assert'i;
  SINIR'da 66:4 ve 9:60; `durum`, `dondurma`, `dondurma_notu`, `dayanak`, `secilmeyen_secenekler` alanları. Başka mantık değişikliği yok.
- `_meta` farkları da yalnız bu alanlardan ve `esik` N ≥ 3 için 182 → 183 değişikliğinden oluşuyor. Bu, rapor K7-2'deki V4 tahminiyle aynı.

## 2. Madde madde
- **Z-5: KAPANDI.** `ek` artık PRON segmentlerinin hepsini alıyor, `SUFF` şartı yok. Böylece لَهُمْ ve بِهِ de sayılıyor. Sonuç V4 varyantıyla birebir aynı: 68 ayet, özet aynı, N≥3 183.
  Kart düzeltildi ve önceki iddianın yanlış olduğu açıkça yazıldı.
- **Z-6 (ii): KAPANDI.** Taslağa atıf artık kalıcı kaynakla: git 9f3cbe78, yol ve tam SHA. Bu atıf taslak silinse de geçerli kalır.
- **Z-6 (i): KISMEN.** `durum` metni dondurmadan önce de sonra da doğru. Ama yeni `dondurma_notu` "null = dondurma kararı yok" diyor ve aynı zamanda "bu dosya değiştirilmez" diyor.
  Dondurmadan sonra `dondurma` alanı yine null kalacağı için not yanlış olur. Bkz. Z-7.
- **Ö-2: KAPANDI.** 66:4 notunda artık morph biçimi جِبْرِيلُ kullanılıyor. `anahtar_denetim` tabanla karşılaştırıldığında BOZUK sayısı 258 → 258, yani yanlış pozitif gitti.
  Tek fark taranan sayısı: 83629 → 83668 (+39). Bu fark yeni dosyalardan geliyor; taban yenilemesi Seviye 1 iştir.
- **Ö-7: KAPANDI.** [6]'daki kasem cümlesi kodla aynı şeyi söylüyor.
- **Ö-8: KAPANDI.** 9:60 SINIR'a eklendi.
- **Z-4: AÇIK.** Kriptolog bunu sürüm 4.2'de ele alacak; sonuç kararının dışında tutuldu.
- `turkce_denetim.py` (`tablolar/` içinden): 0 karşılıksız kök.

## Bağlayıcı madde
**Z-7: `dondurma_notu` dondurmadan sonra yanlış olur** (betik, `_meta` içindeki `dondurma_notu` satırı).
**Düzeltme:** notu her zaman doğru kalacak biçimde yaz. Örnek: "`dondurma` alanı bu dosyada her zaman null'dır. Dondurma kaydı (KARARLAR md. no, tarih, parmak izi) dosyanın dışında, ön-kayıtta tutulur; dosya değiştirilmez."
Ya da `dondurma` alanını tamamen kaldır. Liste değişmez. Yeni betik ve JSON SHA'ları kaydedilir.

## Öneri
**Ö-10:** Ölçüt [4](c) başlığı "ayrı yazılmış harf-i cer" diyor, ama içine ön ek biçimli لَهُمْ ve بِهِ'yi de alıyor. [2] ise ب / ل / ك'yi "harf-i cer öneki" diye adlandırıyor.
Örnekler belirsizliği gideriyor, ama donacak metin kendi içinde tutarlı olmalı. Öneri: "(c) harf-i cer kelimesi: eksiz tek kelime (مِن، فِي) ya da harf (ayrı yazılan ya da ب / ل / ك öneki) + yalnız zamir (عَلَيْهَا، لَهُمْ، بِهِ)".
Liste değişmez. Bu düzeltme Z-7 ile aynı koşuya girebilir.

## Sonuç
**KALIR** (Z-4 hariç). Tek bağlayıcı madde Z-7 (tek satırlık metin düzeltmesi).
Liste, kimlik özeti, Z-5 ve bayt eşit yeniden üretim sağlam. Yeniden denetimde yalnız şunlar sınanır: Z-7, varsa Ö-10, yeni SHA'lar ve kimlik özetinin 52b0cfbc… kaldığı.
