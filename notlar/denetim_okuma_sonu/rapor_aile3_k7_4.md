# Denetçi raporu — Aile 3 Aşama 1, K7 liste ayetleri, yeniden denetim (rapor K7-4)

**Tarih:** 2026-12-09 · **Denetlenen:** git e7128edb (k7-1.2). **Kapsam:** yalnız rapor K7-3'teki Z-7 ve Ö-10 maddeleri ile yeni SHA'lar.
**Körlük:** `aile3_t3.py` çalıştırılmadı, `ciktilar/aile3/` açılmadı, harf istatistiği hesaplanmadı. Ön-kayıt yalnız grep ile okundu.

## SHA ve yeniden üretim: tutuyor
- Betik be7e7b21d7adacf254187d73d06f5a61dc7d777b3bd99c118473b0ce56d6584f, JSON 539be6ca7a6a9d016cc82ccf8832806a515fb243c946ed0d7202936fe3399dd3. İkisi de bildirilen değerle eşit.
- Üç koşu yapıldı, hiçbiri depoya yazmadı:
  1. Çıktı `/tmp`'ye, cwd `/tmp`, `PYTHONHASHSEED=0`.
  2. Çıktı `/tmp`'ye, cwd `/`, `=77`.
  3. Betiğin `/tmp` kopyası argümansız, cwd `/home`, `=3`.

  Üçü de 539be6ca…. Depodaki 6 dosyanın koşu öncesi SHA'ları sonra `sha256sum -c` ile tuttu. `git status` temiz.
- `liste` k7-1.1 ile birebir aynı. Kimlik özeti 52b0cfbc543a6b7a5fad4b7b62fc75092a62248c07ac290260227ac084a3a976. 68 ayet.
- e694eedf → e7128edb betik diff'inde yalnız SURUM, ölçüt [4](c) cümlesi, `durum` içindeki sürüm adı, `dondurma` ve `dondurma_notu` alanlarının yerine gelen `dondurma_kaydi`, ve `dayanak` değişti.
  `_meta` farkları da bunlarla `betik_sha256` değişikliğinden ibaret. Mantık değişikliği yok.

## Maddeler
- **Z-7: KAPANDI.** `dondurma` ve `dondurma_notu` kaldırıldı. Yerine gelen `dondurma_kaydi` alanı "dosya dışında — KARARLAR ve ön-kayıt parmak izi (aile3_t3_parmak.json)" diyor.
  Bu cümle dondurmadan önce de sonra da doğru. Dosya adı ön-kayıt sat. 1283 ve 1602 ile, kriptoloğun betik planı sat. 77 ile tutarlı.
- **Ö-10: KAPANDI.** [4](c) artık şöyle: "harf-i cer kelimesi: eksiz tek kelime ya da harf-i cer (ayrı yazılan ya da ب / ل / ك öneki) + yalnız zamir".
  Bu metin [2]'deki önek adlandırmasıyla ve `zamir_ekli_harf()` koduyla tutarlı.
- **Z-4: AÇIK.** Kriptolog bunu sürüm 4.2'de ele alacak. Ön-kayıt parmak izine bu turdaki SHA'lar (betik be7e7b21…, JSON 539be6ca…, kimlik özeti 52b0cfbc…) yazılmalı.
- `turkce_denetim.py`: 0 karşılıksız kök.
- `anahtar_denetim`: BOZUK 258 → 258. Taranan sayısı tabandaki 83629'dan 83668'e çıktı (+39). Taban yenilemesi Seviye 1 iştir ve açık.

## Sonuç
**GEÇER** (Z-4 hariç). K7 listesi k7-1.2 (68 ayet) dondurma kararı için kullanıcıya götürülebilir. Dondurmadan önce Z-4'ün kapanması gerekir.
