# K-MT-2 (md. 80) ara rapor — `ar_saf` ile Tanzil Uthmani 1.1 rasm-2 karşılaştırması

Tarih 2026-12-07. Yönetici kaydı; yorum yok, yalnız konum ve iki biçim. KFGQPC dosyası henüz gelmedi; bu rapor yalnız Tanzil kolunu kapsar.

## Kaynak
- Kullanıcının tanzil.net/download'dan indirip yüklediği dosya: `quran-uthmani.txt`, başlıkta "Tanzil Quran Text (Uthmani, Version 1.1)", lisans CC BY 3.0
  (değiştirilmeden dağıtılabilir; kaynak gösterilir). Seçimler (kullanıcı): duraklama işaretleri ekli değil, secde ekli, rub el-hizb ekli, tatvil + üst işaret ekli,
  ardışık tanvin yok. SHA256 7f30c647331a61100ebf24a80507dc0fcdd9f2df97f1312b5b2dfcb982a7f326; 6236 ayet; ayet anahtarları `ar_saf` ile aynı.
- Dosya depoya KONMADI (çalışma alanında `/home/claude/dis_kaynak/tanzil/`); depoya konması ayrı karar.
- Yöntem: donmuş `betikler/aile3_taban.py` (md. 79) `rasm2_tokenlar` iki metne aynen uygulandı; ayet ayet dizgi eşitliği; farklı ayetlerde sözcük düzeyi fark
  (difflib). Sıklık, istatistik hesaplanmadı. `veri/` değişmedi. Ham dizgi eşitliği (bilgi için): 1351 / 6236 ayet (hareke ve tatvil kodlama farkları; rasm-2 öncesi).

## Sonuç: rasm-2'si farklı ayet 117
| Sınıf | Ayet | Açıklama |
|---|---|---|
| A. yalnız besmele | 99 | Tanzil sûre ilk ayetinin başında besmele taşıyor; `ar_saf`'ta yok (bilinen, md. 71d). Başka fark yok. |
| B. besmele + başka fark | 13 | Besmele farkına ek olarak `ar_saf`'ta harf EKSİK (aşağıda). |
| C. ilk ayet dışı | 5 | 2:181, 8:6, 13:37 sözcük sınırı; 12:39, 12:41 diş. |
(A + B = 112 = 114 − 1. ve 9. sûre.)

## B. Sûre ilk ayetlerinde `ar_saf`'ta eksik harfler (okurken fark edildi; aranırken bulundu: hayır, karşılaştırmanın yan ürünü)
Bütün örneklerde Tanzil'de harfin üstünde U+06DF (۟, okunmayan harf işareti) var; `ar_saf`'ta harf + işaret birlikte YOK. `ar_saf`'ta U+06DF içeren ilk ayet 0,
öteki ayetlerde U+06DF var. Örnek ham kod noktaları — 4:1 `ar_saf` ٱتَّقُو (0671 062A 0651 064E 0642 064F 0648) / Tanzil ٱتَّقُوا۟ (… 0648 0627 06DF);
35:1 `ar_saf` أُلِىٓ / Tanzil أُو۟لِىٓ (0648 06DF eksik). Kaynağın (alquran.cloud) besmele ayıklamasının yan etkisi olabilir — doğrulanmadı.

| Ayet | Fark (`ar_saf` → Tanzil, rasm-2) |
|---|---|
| 4:1 | `اتقو` → `اتقوا`; `واتقو` → `واتقوا` |
| 5:1 | `امنو اوفو` → `امنوا اوفوا` |
| 6:1 | `كفرو` → `كفروا` |
| 8:1 | `فاتقو` → `فاتقوا`; `واصلحو` → `واصلحوا`; `واطيعو` → `واطيعوا` |
| 22:1 | `اتقو` → `اتقوا` |
| 35:1 | `الي` → `اولي` |
| 47:1 | `كفرو وصدو` → `كفروا وصدوا` |
| 49:1 | `امنو` → `امنوا`; `تقدمو` → `تقدموا`; `واتقو` → `واتقوا` |
| 60:1 | `امنو` → `امنوا`; `تتخذو` → `تتخذوا`; `كفرو` → `كفروا`; `تومنو` → `تومنوا`; `وان` → `وانا` |
| 63:1 | `قالو` → `قالوا` |
| 65:1 | `واحصو` → `واحصوا`; `واتقو` → `واتقوا` |
| 72:1 | `فقالو` → `فقالوا` |
| 98:1 | `كفرو` → `كفروا` |

## C. İlk ayet dışı farklar
| Ayet | Fark (`ar_saf` → Tanzil, rasm-2) | Not |
|---|---|---|
| 2:181 | `بعدما` → `بعد ما` | sözcük sınırı (بعدما bitişik / ayrı) |
| 8:6 | `بعدما` → `بعد ما` | sözcük sınırı (بعدما bitişik / ayrı) |
| 12:39 | `يصيحبي` → `يصحبي` | ص'den sonra diş: `ar_saf` ى+ٰ (diş var), Tanzil ـ+ٰ (diş yok) — metin tarihçisinin işaretlediği nokta |
| 12:41 | `يصيحبي` → `يصحبي` | ص'den sonra diş: `ar_saf` ى+ٰ (diş var), Tanzil ـ+ٰ (diş yok) — metin tarihçisinin işaretlediği nokta |
| 13:37 | `بعدما` → `بعد ما` | sözcük sınırı (بعدما bitişik / ayrı) |

## Etki ve açık sorular (karar yok; kullanıcıya gidecek)
- B sınıfı, `ar_saf` harf akışında 13 ilk ayette eksik harf demektir. Donmuş dönüşüm tablosu (md. 79) değişmez; sorun metin tabanındadır.
  Etkisi: harf / rasm düzeyi bütün ölçüler (Aile 3, harf sayımları, Mod C). Lemma / kök ölçüleri `veri/morph.txt`'ten geldiği için ayrıca denetlenmeli.
- C sınıfı: sözcük sınırı (3 ayet) ve 12:39 / 12:41 dişi — hangi baskının doğru olduğu KFGQPC dosyasıyla ve metin tarihçisiyle çözülür.
- Sıradaki: KFGQPC resmî Hafs dosyası gelince aynı karşılaştırma; ardından metin tarihçisi; sonra metin tabanı düzeltmesi kullanıcıya Seviye 3 olarak (örn. `ar_saf`
  üstüne düzeltme katmanı, `veri/` değişmeden — `morph_duzeltme.json` emsali).
- Betikler (depo dışı, salt okur): `/home/claude/betik_kmt/karsilastir.py`, `kategori.py`, `ham.py`; çıktılar `rasm2_fark.json`, `rasm2_fark_kategori.json`.
