# Devir notu — Kuran Fonetik Analiz (kardeş proje) · O8 (KARARLAR md. 54l, 2026-12-06)

Bu depo (`claude_kuran_okuma`) O8'i kardeş projeye devreder; burada kapanmıştır.

## Kirli alanlar — `veri/kuran_veri.json` (aday 879, 889)
Birebir aynı iki ayet (39:1 / 45:2) üzerinden ölçüldü:

| alan | 39:1 ↔ 45:2 farkı | kaynak |
|---|---|---|
| `harf` | +19 | besmele (x:1'e eklenmiş) + vakf / tilâvet işaretleri harf sayılmış |
| `fHz` | −20 | aynı |
| `sesli` | −2 | aynı |
| `ebced` | +786 | aynı |
| `mod19` | +7 | aynı |
| `bits` | — | aynı |

İşaretler toplam değerin %5,3'ü (341.021'in 18.009'u) ve ayet uzunluğuyla değil durak konumlarıyla dağılıyor:
`harf` düz uzunluğun **sapmalı vekili**.

**Temiz alanlar:** `ar_saf`, `mora`, `ritim_kod`, `fasila_tipi`, `med_yuku_waqf`, `p0110`, `mukattaa`.
**Bu depoda türetilen temiz karşılıklar:** `harf3` (saf harf) ve `isaret` (vakf / tilâvet işareti) — `ciktilar/defter.json`.
Eski `harf` / `harf2` korundu. Bu depoda hiçbir ölçüm altı kirli alana dayanmıyor.

## Yeniden koşulması gerekenler (kardeş projede)
- `betikler/dis_sinav.py` — Kâf (50) üzerinde r(mora, süre | harf): `harf` kirli alanla girdi. `harf3` ile yeniden.
- `betikler/genelleme.py` — karşıt sûrelerde aynı model; `harf` kirli. `harf3` ile yeniden.
İkisi de kâri mp3'leri ister (everyayah); bu deponun çalışma ortamında ağ yok, dosyalar yok — bu yüzden devredildi.
Sonuçları "kirli alanla koşuldu — geçersiz" etiketiyle tarihî kalır.

## Bu depodaki kural
`harf`, `fHz`, `sesli`, `ebced`, `mod19`, `bits` **kullanılmaz**; uzunluk için `harf3` ya da `mora` / `ar_saf`.
