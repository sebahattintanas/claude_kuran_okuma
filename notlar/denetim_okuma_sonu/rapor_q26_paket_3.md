# Denetim 3 — Q-26 kör ajan paketi, ikinci düzeltme (2026-12-09)

Önceki: `rapor_q26_paket.md` (Z-1, Z-2), `rapor_q26_paket_2.md` (Z-3, Z-4). Denetlenen SHA'lar: paket.json `961f1e45…43b7`, talimat `b40de589…1812`, manifest
`f265aca7…41a8`, `q26_paket.py` `374f9439…3cba`, `q26_diff.py` `3c8b022e…a9d`, `q26_diff_sinama.py` `b8a66269…ebb9`, taslak `44d1b82a…282f`. Ağ / API yok.

## Hüküm: **KALIR** (Z-5)

Gönderilecek iki dosya temiz ve doğru; Z-3 ve Z-4 kapandı. Yeni bağımsız atlatma denemesinde denetimin Q-26 için en doğrudan sızıntı türünü geçirdiği görüldü.

## Engelleyici

**Z-5 — Lemma listesinin evrenle eşitliği denetlenmiyor; kozmoloğun listesi `lemmalar` alanında olduğu gibi gönderilebilir.** `denetle()` lemmalar için yalnız
dizge / tekil / alfabetik / NFC / envanterde / Arapça harf koşullarını arıyor. Deneme: `lemmalar` = kozmoloğun 26 lemması (alfabetik) → **TEMİZ**;
26 + 4 başka lemma → **TEMİZ**. Bu, md. 98c'nin önlemek istediği sızıntının kendisidir (ajan listeyi "yeniden kurmaz", önüne konanı seçer). Bugünkü paket doğru
(evrenle aynı dizi, bayt eşit yeniden üretim; Windows'ta dosya SHA eşitliği de bunu yakalar), ama denetim "TEMİZ" diyorsa bu kapıya güvenilemez.
Düzeltme (tek satır): `l == evren(manifest.secenekler.morph_katman, manifest.secenekler.evren)` değilse ihlal ("lemma listesi evrenle aynı değil: eksik n, fazla m");
`ENJEKSIYONLAR`'a "lemmalar = yalnız kozmolog listesi" ve "lemma çıkarılmış" türleri eklenir.

## Doğrulananlar

1. **Z-3 kapandı.** Yinelenen anahtarlı enjeksiyonum (`"sinif_olcutu": "Saffat 37:1 kozmolog listesi"` + asıl anahtar) yakalandı (ham metin taraması: adres deseni);
   içeriği temiz yinelenen anahtar da ayrıca yakalandı ("yinelenen JSON anahtarı").
2. **Z-4 kapandı.** "Rangers sûresi", "bu sûrenin" yakalandı. `Ṣāffāt` da yakalandı.
3. **`--planlanan-r` zorunlu** (`q26_diff.py` satır 151 `required=True`); diff sınaması 16/16, rc 0.
4. **anahtar_denetim.** BOZUK 258 = taban; diff yalnız "taranan anahtar/sabit" satırı (83708 / 83696).
5. **Yeniden üretim.** `PYTHONHASHSEED=0`, scratchpad'e iki kez: paket.json, talimat.md, manifest.json depodakilerle ve birbiriyle bayt eşit; paket dizininde yalnız
   `paket.json`. Gövde SHA'sı (ağsız, sahte urlopen) `34f6a97f…3c01` = manifest. `--denetim` TEMİZ; `--denetim-sinama` 41/41.
6. **Değişmeyenler.** `kor_api.py`, `veri/` diff'i boş; yalnız izlenmeyen yeni yollar.
7. **Ö-10, gözle okuma (talimat + ölçüt, tam metin).** Sûre, adres, sayı, proje / rol adı, sıklık, kök, örnek lemma yok. Ölçüt satır 1 KZ2 A satır 7 ile birebir;
   sınıf etiketleri KZ2 A / md. 98b; "Seçim kök düzeyinde değil, lemma düzeyindedir." md. 98b (a)'ya uygun. Anlamsal sızıntı bulmadım. Tek not (Ö-13): talimattaki
   "Başka bir listeyi hatırlamaya ya da tamamlamaya çalışma." cümlesi bir referans listenin var olduğunu sezdiriyor; içerik sızdırmıyor ama ajanı bilinen bir
   listeyi aramaya yöneltebilir. Nötr bir biçim önerisi: "Yalnız bu ölçüte ve bu listeye dayan."

## Öneriler

- **Ö-12 — Görünmez karakter ve homoglif atlatması.** `Saf​fat`, `Mer​cek` (sıfır genişlik boşluk), Kiril `Ѕaffat`, Kiril е ile `mеrcek`, harf aralıklı
  `S a f f a t` → TEMİZ. Kasıtlı bir saldırgan gerektirir (paket betikle üretiliyor ve SHA ile kilitli), bu yüzden engelleyici değil. Sağlam çözüm: ölçüt ve talimat için
  **izinli karakter kümesi** (ASCII yazdırılabilir + Türkçe harfler + `— – ’ …` gibi açıkça sayılan noktalama); dışındaki her karakter ihlal. Bu tek kural Arapça harfi,
  rakam varyantlarını, Cf karakterlerini ve homoglifleri birlikte kapatır.
- **Ö-13 — talimat cümlesi** (yukarıda madde 7). Değiştirilirse talimat SHA'sı ve gövde SHA'sı yeniden hesaplanır.
