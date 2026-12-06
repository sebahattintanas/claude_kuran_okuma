# Kur'an Derin Okuma

Kur'an'ı bir metin nesnesi olarak ölçen, ölçüm ile yorumu ayrı katmanlarda
tutan ve her iddiayı ön-kayıtlı istatistiksel testle sınayan bir okuma projesi.

## Durum

**Okuma tamamlandı: 6236 / 6236 ayet** (sûre 1–114; son sûre kapanışı 2026-12-04, sûre 8 Enfâl).
Okuma sırasında hiçbir hipotez test edilmedi; adaylar toplu test için bekliyor.

Esmâ ön-kaydı H1-H4 2026-12-05'te tek koşuyla yapıldı: H1 desteklendi (yalnız sûreler arası değişkenlik olarak
okunur), H4 desteklenmedi, H2a/H2b/H3 hükümsüz — `notlar/ONKAYIT_esma_katmanlari.md` §8.15, §8.15a. H1 sonrası keşif
ve bekleyen kontrol sorusu: `notlar/KESIF_h1_sonrasi.md`. Oturum kapanışı: `notlar/OTURUM_2026-12-05_KAPANIS.md`.

| katman | dosya | durum |
|---|---|---|
| ölçüm | `ciktilar/defter.json` | 6236 ayet — betiklerden üretilir |
| okuma | `notlar/okuma_metni.json` | sûre 1–114, blok başı kayıt |
| mercek | `notlar/mercek_kayit.json` | ◇ ve ek mercek satırları |
| bağlar | `notlar/okuma_baglantilari.json` | 118 öbek |
| esmâ | `tablolar/esma_kayit.json` | 6236 ayet kaydı, 2203 el kararı (ilâhî 1063, değil 1140) |
| kökler | `tablolar/kok_turkce.json` | 1651 kök |
| adaylar | `bulgular/aday_bulgular.json` | **1042 kayıt (1034 numaralı)**, toplu test yapılmadı |
| sûre okumaları | `notlar/sureNN_<ad>_okuma.md` | sûre başına tek dosya |

**Sıradaki evre:** [`notlar/TAM_OKUMA_SONU_LISTESI.md`](notlar/TAM_OKUMA_SONU_LISTESI.md) — okuma boyunca
ertelenen kullanıcı kararları, ölçüm onarımları, toplu eşitlemeler ve ön-kayıtlı testler.

## Okuma standardı

Okuma düzeni, biçim kuralları ve yeni oturum açılış promptu:
**[`notlar/OKUMA_STANDARDI.md`](notlar/OKUMA_STANDARDI.md)**

Özet:
- 20 ayetlik bloklar; sûre başında makro profil, sonunda kapanış ölçümü
- Ayet başına üç katman: `›` ölçüm · `◇` matematikçi merceği · dikey okuma
- **Her Arapça ifadenin yanında Türkçesi** — istisnasız
- Ölçüm ve yorum satırları karışmaz
- **Katı kural:** okuma sırasında hiçbir hipotez test edilmez

## Kurulum

```bash
git clone https://github.com/sebahattintanas/claude_kuran_okuma
cd claude_kuran_okuma
python3 betikler/defter.py
python3 betikler/defter2.py
python3 betikler/defter3.py
python3 betikler/defter4.py
python3 betikler/defter5.py
python3 betikler/aktor2.py
python3 betikler/katman6.py
python3 betikler/graf2.py
```
~3 dakika. Girdi: `veri/morph.txt` (Quranic Arabic Corpus morfolojisi,
130.030 token) ve `veri/kuran_veri.json`.

## Defter şeması (39 alan)

| grup | alanlar |
|---|---|
| konum | `k` `ai` `ki` `n` |
| ölçü | `mora` `harf` `fs` |
| eksen | `A` `R` `esma` `esma_k` |
| morfoloji | `vf` `pas` `apc` `ppc` `irab` `zmn` |
| şahıs | `sah` `sahset` `bask` `ilt` `ilt_yon` |
| kip | `kip` `edim` |
| biçim | `fig` `sim` |
| sözlük | `say` `ikile` `hapaks` |
| bağ | `xref` `esit` `dugum` |
| aktör | `adli` `adsiz` `rol` |
| bağlam | `nuz` `tip` |
| bayrak | `z` `yildiz` |

## Yöntem ilkeleri

- **Ölçüm ≠ yorum.** İki katman ayrı dosyalarda tutulur; mercek satırı
  silindiğinde ölçüm ayakta kalmalıdır.
- **Konum-eşli null.** Allah lafzı yoğunluğu metnin ilk yarısında ~1.46 kat
  yüksek; her mesafe ölçümü konum-eşli permütasyonla sınanır. Düz null ile
  yapılmış eski ölçümler geri çekildi.
- **Motive eden gözlem kendi testinden dışlanır.**
- **Bonferroni standarttır.** Düzeltmeyi geçemeyen bulgu geri çekilir ve
  geri çekme kaydedilir.
- **Lemma anahtarları elle yazılmaz.** Unicode birleşik karakter sırası
  sessiz eşleşmeme üretir; anahtarlar korpus çıktısından kopyalanır.

## Geri çekilenler

Bu proje **null sonuçları ve geri çekmeleri de kaydeder**. Bkz.
`bulgular/aday_bulgular.json` → `D_geri_cekilenler`. Şu ana kadar üç iddia
geri çekildi (özel isim Allah-mesafesi sıralaması, İblîs'in konumsal derinliği,
Kur'an sayılarının asallığı) ve altı ölçüm hatası kaydedildi.

## En büyük eksik

**Kontrol korpusu yok.** Hiçbir bulgu şu an "bu Kur'an'a mı Arapça'ya mı ait"
sorusunu cevaplayamaz. Kur'an dışı Arapça bir karşılaştırma korpusu
projenin öncelikli ihtiyacıdır.

**Karar (2026-12-06, KARARLAR md. 53d):** kontrol korpusu ön-kayıtlı T testlerinden sonra, kendi ön-kaydıyla ayrı
aşama olarak kurulur. O zamana dek bütün sonuçlar 'Kur'an içi' iddiadır; 'Kur'an'a özgü' iddia bu aşama tamamlanmadan yapılmaz.
