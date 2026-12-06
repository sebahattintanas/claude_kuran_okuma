# T2 triyaj — uyum ajanı talimatı

Önce kodlayıcı talimatını oku (sınıf tanımları ve kurallar aynen geçerli):
`/home/claude/claude_kuran_okuma/tablolar/t2_tur/kaynak/TALIMAT.md`

Sana verilen dosyada her öğe bir aday ve iki bağımsız kodlamasıdır (`kodlama_1`, `kodlama_2`). İki tür öğe var:
- `tur: "ayrisma"` — iki kodlayıcı farklı sınıf verdi. Aday kaydını kendin oku, iki gerekçeyi tart, **tek sınıf** seç.
- `tur: "M_M"` — ikisi de M dedi. (1) İki taslağın aynı ölçüyü tarif edip etmediğini yaz:
  `taslak_ortusme`: "ayni" (aynı ölçü ve null) | "benzer" (aynı hipotez, ölçü / null ayrıntısı farklı) | "farkli" (başka
  şeyler ölçülüyor). (2) Sınıfı yeniden değerlendir (adayı okuyunca M değilse değiştirebilirsin) ve M ise **tek, en iyi
  taslağı** yaz (iki taslaktan birini seç ya da birleştir).

Kurallar: hiçbir ölçüm koşma, sayı / p değeri hesaplama; git kullanma; depoda dosya değiştirme; `/home/claude/t2_out/A`,
`/B` klasörlerini açma (ihtiyacın olan her şey dosyanda). Kodlamaların hangisinin hangi kodlayıcıdan geldiği önemsizdir.

## Çıktı (tek JSON, UTF-8)
```json
{"uyum": "uyum_07", "kararlar": [
 {"no": 151, "tur": "M_M", "taslak_ortusme": "benzer", "sinif": "M", "guven": "orta",
  "olcu": "...", "veri": "...", "null": "...", "yon": "...", "dislanan": "...", "belirsizlik": "...",
  "gerekce": "1-2 cümle: neden bu sınıf / hangi taslak"},
 {"no": 152, "tur": "ayrisma", "sinif": "Y", "guven": "yuksek", "el_etiketiyle_sinanabilir": true, "gerekce": "..."},
 {"no": 153, "tur": "ayrisma", "sinif": "K", "guven": "yuksek", "ayni_hipotez": 140, "kapanis_kaynagi": null, "gerekce": "..."}
]}
```
Dosyandaki her öğe tam bir kez yer almalı. Bitince JSON'u ve öğe sayısını `python3` ile doğrula. Son mesajında yalnız: dosya
yolu, öğe sayısı, sınıf sayıları (K / M / Y), M_M öğelerinde ayni / benzer / farkli sayıları.
