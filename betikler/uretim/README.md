# `betikler/uretim/` — türetilmiş alanların üretici betikleri (Okuma 2 Evre 0-B)

KARARLAR md. 83, 83a, 84, 85; plan `notlar/OKUMA2_PLAN_taslak.md` Evre 0, 2. satır. Rapor: `notlar/URETIM_BETIKLERI_rapor.md`.
Hazırlayan: korpus_dilbilimci, 2026-12-08. Etiket: Evre 0 altyapısı; bulgu değil. Denetim bekliyor.

`veri/kuran_veri.json`'daki türetilmiş alanların kuralını yeniden kurar, kayıtlı değerlerle bayt düzeyinde karşılaştırır (kanonik JSON metni +
alan başına izdüşüm SHA'sı) ve md. 83 düzeltmesinin (ana / dişli kol) hangi alanı hangi ayette değiştirdiğini ölçer.
`veri/` ve `tablolar/` yazılmaz; md. 83 metni yalnız `betikler/metin_taban.py` üzerinden okunur (o dosya değiştirilmedi).

## Çalıştırma

```
URETIM_CIKTI=<depo dışı dizin> PYTHONHASHSEED=0 python3 -B betikler/uretim/hepsi.py
```
`URETIM_CIKTI` yoksa `tempfile.gettempdir()/kuran_uretim_cikti` kullanılır; depo içi dizin reddedilir. Betikler cwd'den bağımsızdır
(`/tmp` ve `/` içinden koşuldu). Tek tek de koşulabilir (`python3 -B betikler/uretim/harf_uret.py` …). `metin_taban.py --denetim` gerekmez
(Tanzil dosyası bu makinede yok; md83_etki yalnız `tum_ayetler()` / `birlesik_sha()` kullanır).

## Betikler

| Betik | Alanlar | Girdi | SHA256 |
|---|---|---|---|
| `ortak.py` | yükleyici, karşılaştırma, çıktı | — | `91550da234f353e19484a7b3c083977872de8d9a76d30791a9d8970a631d5609` |
| `ar_saf_uret.py` | ar_saf (eski kural, md. 83 öncesi) | `ar` | `b87ebc2644fe4ef83f26dff2d1d364be78123e46ad48354bb688d4110450b99c` |
| `harf_uret.py` | harf | `ar` | `fe81883688a9112ddb8d836250f7c564d1b000b40bd51cfe9dde6945ac2873ca` |
| `ses_uret.py` | bits, p0110, sesli, fHz | `ar` | `b5aa6a84c55af2168e842d2e0362990ca45c56c1337dc86dc402c2185d6ea9c7` |
| `ebced_uret.py` | ebced, mod19 | `ar` | `9d7f745cbce6b39e3ec89e0435cf9ce86a5b7d114dd6d8119b8eead91edfdae1` |
| `ritim_uret.py` | ritim_kod, mora, med_yuku_waqf | `ar_saf` | `92cebefad893792a8419a3976e7f35b671fbec61e8a3a413fea04c8a4eb6bd85` |
| `fasila_uret.py` | fasila_tipi | `ar_saf` | `4e7435e09deee9b7b8c44ac1d183ecdcc554d3c4f3f811a813744d6c9197675b` |
| `mukattaa_uret.py` | mukattaa; sûre `elm` | `ar_saf` | `f3a92127407879b51161fdde31558e44978acda7f4d2513a20213bca16b0052f` |
| `sure_uret.py` | harf_top, satir_tam, satir_artik, fHz_ort, besmele; meta toplamları | `ar` | `aab9f75360defd019575b3fc0a325950978ff6f81196311a6e3546a79658a6aa` |
| `md83_etki.py` | md. 83 etkisi (ana / dişli) | `metin_taban.tum_ayetler(kol)` | `51bb11ddd5383a14280b4ed7d8eff23b1667d6910490f327def2607079454a5e` |
| `hepsi.py` | hepsini koşar, `ozet.json` | — | `2ff5be9dc7a03b4637fca06e850b3232c9589359f8e10ba56269f3e9f788f85f` |
| `turetilmis_md83.py` | md. 89b / 90 katmanı → `tablolar/turetilmis_md83.json` | `metin_taban.tum_ayetler("ana" / "disli")` | `2fac908e7270736a9ddef3a02eb8c7995ae449507bd9263e951ae30a816874e1` |

Kurallar ve nasıl keşfedildikleri her betiğin docstring'inde tam yazılıdır. El kodu / üretilmeyen alanlar: tema, cumle_tip, ozne,
bsm_katman (el kodu, denenmedi), deger_kaynagi (işaret alanı), sûre ad / ad_tr / ad_latin (dış künye), meta sabitleri.

Girdi SHA'ları: `veri/kuran_veri.json` `64f9f07d28ae0eeed7bf2dae076713c0602e8003b365ac4635621bd8e5761853` ·
`betikler/metin_taban.py` `5b83779acbe0099877d96e0ef0c72ca5cf10455970981e31a7374389349b4eeb` ·
`tablolar/metin_duzeltme.json` `600b486091d5376a830aa94843454a7a3abbb0f3efaa9839d7de0fc9e60498bc` (md. 86 sonrası; önce `edec4cff…`) ·
`tablolar/harf_sayilan_kodnoktalari.json` `1e35a92738a29e97fdac676d952fffb100e46ec4ac26fad177d01dac28a43249`.

## Sonuç (eşit / toplam)

ar_saf 6236 · harf **6227** (9 fark, hepsi standart_arapca) · bits 6236 · p0110 6236 · sesli **6232** (4, std) · fHz **6226** (10, std) ·
ebced 6236 · mod19 6236 · ritim_kod 6236 · mora 6236 · med_yuku_waqf 6236 · fasila_tipi 6236 · mukattaa 6236 ·
sûre: elm, harf_top, satir_tam, satir_artik, fHz_ort, besmele 114 / 114 · meta (toplam_harf, toplam_ayet, sure_say) 3 / 3.
Fark adresleri ve md. 83 etki tablosu: rapor §3–§4.

## Çıktılar ve tekrar üretilebilirlik

İki ayrı dizine iki koşu (`cwd=/tmp` ve `cwd=/`; `PYTHONHASHSEED=0 python3 -B`): konsol çıktısı **bayt bayt aynı** (`cmp`), 17 çıktı dosyası
**bayt bayt aynı** (`diff -r`). md. 86 sonrası (dal `md86-uygulama`, 4337dac) aynı sınama yeniden yapıldı, yine bayt bayt aynı çıktı.
md. 86 öncesine göre yalnız `md83_etki.json` değişti (`880a9276…` → aşağıdaki); öteki 16 dosya aynı. Çıktı SHA256'ları (md. 86 sonrası):

```
acfdd44a8e739293b8e8f84725b82edc6675b4b08f52bc2682412fe16f53fc22  ar_saf.json
b23cbb54e1ab47a8633f110d61ef694e646e6206b9988814a8bb711a5aec5a55  deger_ebced.json
aa241d08a3c2857c7f51bc96f3bef35bff6f338a9a9a3261e535f8e39a733d1b  deger_fasila.json
dcbe963f644fa1974cd0c67a4eab7c27bab89b41454aef87f32188e64df95489  deger_harf.json
1bfb287884c5b4cc047d060fdceb537fcc4c0436126aa1467e43fa5956cbcd62  deger_mukattaa.json
8eafb0ef7e48145952cca9782167411f877449d8dffb9904bd9fecee4d4956b7  deger_ritim.json
0cc9619da1bc7403ad4cc5003018bcde7053e14ac630b82f9301e27f44a8cc1c  deger_ses.json
f376eefe47028c037cc5f48593db968c0f7c9a1f9c38d678aa9b131120012214  deger_sure.json
130372bfaa72a05037cd5e776345866fef307e3469e1c66ee490c8500da66877  ebced.json
a3c961c0e64930a5c21fa0ffb8ac356578a43943793e622728e990e17cae4fd3  fasila.json
2a3f575c552ed6add42c3103b04cc892683af45771836850fcc03e5153acb35d  harf.json
094f9d52efa5c4b02b1f2864d50c8de1359d6c8ee6e110b4f95a43d03fad3dde  md83_etki.json
02f9dc70e6928abc1ac20f0b2d557e1bb6240ccaa4c9a509ad99ae23205d1f77  mukattaa.json
88d7dc62d77f437a12330570d3ad68192e0a7ef33fa09bd6a81b09dbc180ef25  ozet.json
01c730e2581ecd89b71ea0ad143bbd30d662779ed16cfe0c6da35c80cfe98a7f  ritim.json
38eb06cff8e3ef4624707874f42b56d7ca29c142d5d919aa8c543761c2fee01c  ses.json
0b5f9cb5dd49ee653c8e2c9ebb93dfbd23e6ee40d6c8d23ad80bb7e36eb723ae  sure.json
```
`deger_*.json` dosyaları üretilmiş alan değerleridir (üreticinin çıktısı); karşılaştırma dosyaları yalnız eşitlik sayısı, fark adresi ve
izdüşüm SHA'sı taşır. Konsol hiçbir alan değerini basmaz.

## md. 89b / 90 katmanı (`turetilmis_md83.py`)

Kararlar md. 83 / 83a / 86 (metin), md. 89b (yeni katman), md. 89c + md. 90 (`harf` = yazılı harf: U+0622–063A ∪ U+0641–064A ∪ U+0671).
Rapor §10.
```
URETIM_CIKTI=<depo dışı dizin> PYTHONHASHSEED=0 python3 -B betikler/uretim/turetilmis_md83.py            # depo dışına yazar
PYTHONHASHSEED=0 python3 -B betikler/uretim/turetilmis_md83.py --tablolara-yaz                          # yalnız tablolar/turetilmis_md83.json
```
- Her koşuda, iki kolda, ayet ayet `harf == len("".join(aile3_taban.rasm2_tokenlar(metin)))` denetlenir; tutmazsa betik hata verir.
  Sonuç: ana 6236 / 6236, dişli 6236 / 6236.
- İki depo dışı koşu yapıldı (`cwd=/tmp`, `cwd=/`). Konsol ve çıktı bayt bayt aynı çıktı. `--tablolara-yaz` çıktısı da depo dışı çıktıyla bayt bayt aynı (`cmp`).
- Çıktı `tablolar/turetilmis_md83.json` SHA256 `0f89edd18a81490ec95aeb854715214e23daddb88432ff267c0b32925b352cdd` (yaklaşık 2,5 MB; satır başına bir ayet).
  md. 92c (K-U3 "(a) Kural değeri") sonrası yeniden üretildi; bir önceki çıktı `9005e671…`, betik `dd956d8b…`.
  Yalnız `_meta` değişti: `karar_md92c` eklendi, `kararlar` listesine md. 92c girdi, betik SHA'sı yenilendi. `kollar` bölümü bayt bayt aynı (`_meta` hariç karşılaştırma).
  standart_arapca işaretli 13 ayette değerler zaten kuralla üretiliyordu; veri/'deki std değerler ham kol, `deger_kaynagi` tarihî not.
  Denetim rapor_md90_katman C-1 sonrası yeniden üretildi; önceki çıktı `ed43c95f…`, önceki betik `98f48ca9…`.
  Yalnız `_meta` değişti: `bayrak_satir`, `not_sesli_fHz` ve betik SHA'sı. `kollar` bölümü eski çıktıyla bayt bayt aynı; bunu `_meta` hariç karşılaştırma betiği gösterdi.
  `_meta` içinde betik, modül ve girdi SHA'ları yazılı: `veri/kuran_veri.json`, `tablolar/metin_duzeltme.json` (600b4860…), `betikler/metin_taban.py`,
  `betikler/aile3_taban.py` (1ab258a5…).
- Ertelenen alan yok (gerekçe: betik docstring'i ve rapor §10).

## Denetim notları
- `anahtar_denetim.py` (canlı ağaç, `PYTHONHASHSEED=0`): `uretim/` içinde **0 isabet**. Arapça sabitler kod noktasıyla (`ortak.kp`) kurulur ve
  NFC'ye eşit oldukları doğrulanır (önceki sürümdeki C-B3 yanlış pozitifleri oluşmuyor).
- `turkce_denetim.py` (`tablolar/` içinden): 0.
- Körlük beyanı ve keşif betikleri listesi: rapor §6.
