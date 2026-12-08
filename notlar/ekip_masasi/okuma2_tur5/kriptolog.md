# Kriptolog: tur 5, Y-1 (ön-dolgunun taşıyıcısı)

2026-12-08. Salt okur. Kaynak: `okuma2_tur4/denetci_yeniden.md` Y-1, taslak 0.3 §4 ve §5, kuyruk Q-27. İzin listesini denetçi yazar. Burada yalnız biçim var.

## Öneri: 8. dosya `ondolgu.jsonl`
Yeri pakettir, opaktır. Yasak desenleri `sablon.jsonl` ile aynıdır, buna ek olarak lemma / `POS:` / `LEM:` dizgesi, `betik_sha`, puan ve sayaç da yasaktır. Satır sırası `metin.jsonl` ile aynıdır. Satır şeması şöyle:

| Alan | Değer |
|---|---|
| `aday_id` | tohumlu rastgele 8 hex. `birim_no`'dan ayrı bir tohum akışından gelir ve sırasızdır |
| `birim_no` | opak |
| `aralik` | `[<birim_no>:k_bas, <birim_no>:k_son]`, gerekirse `:p` |
| `katman` | {`uc_k1`, `k_tetik`} |
| `sinif` | `uc_k1` için 7 `isaret_turu`'ndan biri. `k_tetik` için yalnız `k_tetik` yazılır: lemma `morph_opak.tsv`'den okunur, iki yerde durmaz |
| `kalip_kodu` | kod kitabındaki opak kalıp kodu, kural başına κ için |

Okuyucu bu dosyaya yazmaz. Yanıt kayıt dosyasına gider (`okuma2/kayit/<okuyucu>/<paket_id>.jsonl`, uç için `uc.jsonl`):
- `aday_yanit[]`: {`aday_id`, `karar` ∈ {onay, ret, belirsiz}}. Doğrulayıcı her `aday_id` için tam bir yanıt ister. Yanıtı olmayan aday `ret` sayılmaz, eksik sayılır.
- El ile eklenen kayıtta `uretim: el_ek` ve `aday_id: null` olur. `aralik` ile `sinif` zorunludur.
- Soyağacında `liste_sha{}` ve `girdi_sha` içine `ondolgu_sha` girer.

**Taban κ için gerekenler (C-3):** her iki tarafta `birim_no` + `aralik` + `sinif` bulunur. Kural tarafında aday var / yok, okuyucu tarafında onay ya da el-ek eşleşmesi var / yok bakılır. El-ek, adaylarla H1 kuralıyla (aynı token + aynı sınıf) eşlenir. Böylece 2×2 tablonun dört gözü de dolar. Onay / el-ek ayrımı `aday_id` dolu mu boş mu diye bakılarak çıkar. Gizli ön-dolgular (kalıp, vakıf, anlatı) aynı şemayla `okuma2/gizli/ondolgu_gizli.jsonl` dosyasına yazılır. Manifestte yalnız SHA'ları bulunur, κ okuma bittikten sonra hesaplanır.

## Q-27 seçeneklerinde dosyanın durumu
- **(a)** Paket 8 dosyadır. `katman` yalnız {`uc_k1`, `k_tetik`} olabilir, başka bir değer gelirse paket çıkmaz. Anlatı, kalıp ve vakıf ön-dolguları `gizli/` altında durur.
- **(b)** Paket 7 dosyada kalır ve Q-3/Q-18'deki "kesin 7 dosya" sözü korunur. Bütün kural çıktısı `gizli/`dedir. Okuyucunun her kaydı `el_ek` olur, `aday_yanit` boştur. κ iki bağımsız kodlayıcı arasında ölçülür, onay / el-ek ayrımı bu seçenekte yoktur.
- **(c)** Paket 8 dosyadır. `katman` kümesine anlatı, kalıp ve vakıf değerleri de eklenir. `gizli/ondolgu_gizli.jsonl` boş kalır, ama SHA'sı yine yazılır.

Enjeksiyon testine 10. tür önerilir: `ondolgu.jsonl` içine adres, lemma ya da izin dışı `katman` konur. Bu öneri denetçinindir, matematikçi de görmelidir.
