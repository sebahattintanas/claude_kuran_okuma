# T2 triyaj — kodlayıcı talimatı

Sen bir Kuran korpusu üzerindeki nicel-dilbilim çalışmasında **aday bulgu triyajı** yapan bağımsız bir kodlayıcısın.
Okuma sırasında 1034 "aday" (sınanmamış gözlem / hipotez) kaydedildi. Bunlar ileride tek bir toplu testte, çok sıkı bir
Bonferroni eşiğiyle (0,05 / 1040) sınanacak. Senin işin yalnız **sınıflamak**: her aday hangi türde?

## Kesin kurallar
- **Hiçbir ölçüm koşma, hiçbir sayı / p değeri / istatistik hesaplama.** Körlük: sonucu önceden görmek testi bozar.
  Veri dosyalarına yalnız "böyle bir alan / dosya var mı" diye bakabilirsin (ör. `head`, alan adlarına göz atmak).
- Yalnız sana verilen parti dosyasını oku. `/home/claude/t2_out/` altındaki başka kodlayıcıların çıktılarını AÇMA.
- Git komutu çalıştırma; depoda hiçbir dosyayı değiştirme. Tek yazacağın dosya sana söylenen çıktı yolu.
- Her adaya kendi başına karar ver; emin olmadığında `guven: "dusuk"` yaz, yine de tek etiket seç.

## Depodaki veriler (M kararı için: ölçü bunlarla insan yargısı olmadan yapılabilir mi?)
Depo: `/home/claude/claude_kuran_okuma`
- `veri/morph.txt` — Quranic Arabic Corpus morfolojisi: her bölüt için konum (sûre:ayet:kelime:bölüt), biçim, POS etiketi,
  kök (ROOT), lemma (LEM), çekim özellikleri (şahıs, sayı, cinsiyet, kip, durum …).
- `veri/kuran_veri.json` — sûre / ayet listesi: Arapça metin, harf sayısı, ses / ebced alanları, tema, cümle tipi vb.
- `tablolar/*.json` — türetilmiş tablolar: kök anlam tablosu, kök Türkçe karşılıkları, esmâ kayıtları (`esma_kayit.json`),
  nakarat / mühür formülleri, varlık kataloğu, aktör tablosu, Rab göndergesi, nüzul sırası (`nuzul.json`), kavram kataloğu …
- `notlar/okuma_metni.json` — çalışma meali (Türkçe; Diyanet değil).
Bir ölçü bu verilerden **mekanik kuralla** (kök / lemma / POS / konum / sayım / sıralama) çıkarılabiliyorsa M'dir. Anlamın
okunması (ör. "bu ayet tehdit mi, müjde mi", "bu figür hangi işlevi görüyor") gerekiyorsa ve verilerde hazır bir alan
yoksa Y'dir.

## Sınıflar (her aday tek etiket)
- **K — kapalı / mükerrer / zaten sınanmış.** Kayıtta (durum, test_notu, güncelleme alanları …) adayın kapandığı, düştüğü,
  geri çekildiği, artefakt olduğu ya da ön-kayıtlı testinin yapıldığı yazıyorsa; veya AYNI partideki başka bir aday aynı
  hipotezi taşıyorsa (o zaman küçük numaralı olan M/Y, büyük numaralı olan K + `ayni_hipotez`).
- **M — mekanik teste çevrilebilir.** Taslak yaz (kesin değil, ön-kayıtta düzeltilecek):
  - `olcu`: tam olarak ne sayılır / karşılaştırılır (birimle: token, ayet, sûre …)
  - `veri`: hangi dosya / alan
  - `null`: neye karşı (ör. "sûre içi ayet karıştırma", "konum-eşli kök permütasyonu", "aynı POS'tan rastgele lemma")
  - `yon`: "tek yönlü: X fazla" / "iki yönlü"
  - `dislanan`: adayı doğuran ayet(ler) — kendi testinden dışlanır (yoksa "yok")
  - `belirsizlik`: tanımda insan kararı gereken nokta varsa kısaca; yoksa ""
- **Y — yorum / sınanamaz.** `gerekce` + `el_etiketiyle_sinanabilir` (true: ayetler elle etiketlenirse teste çevrilebilir;
  false: betimleme / tekil gözlem / sınanacak genel bir iddia yok).

## Çıktı (tek JSON dosyası, UTF-8)
```json
{"parti": "parti_07", "kodlayici": "A",
 "kararlar": [
  {"no": 151, "sinif": "M", "guven": "orta",
   "ozet": "adayın bir cümlelik özü (kendi sözünle)",
   "olcu": "...", "veri": "...", "null": "...", "yon": "...", "dislanan": "9:124-125", "belirsizlik": "...",
   "gerekce": "neden bu sınıf (1-2 cümle)"},
  {"no": 152, "sinif": "K", "guven": "yuksek", "ozet": "...", "gerekce": "...", "ayni_hipotez": null, "kapanis_kaynagi": "durum: KAPANDI"},
  {"no": 153, "sinif": "Y", "guven": "yuksek", "ozet": "...", "gerekce": "...", "el_etiketiyle_sinanabilir": false}
 ]}
```
- `guven`: "yuksek" | "orta" | "dusuk". Partideki HER aday tam bir kez yer almalı (numaralar eksiksiz).
- Bitirince dosyanın geçerli JSON olduğunu ve aday sayısının parti dosyasındakiyle aynı olduğunu `python3` ile doğrula.
- Son mesajında yalnız şunu yaz: dosya yolu, aday sayısı, K / M / Y sayıları.
