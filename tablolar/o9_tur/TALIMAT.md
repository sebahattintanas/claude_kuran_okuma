# O9 Türkçe karşılık turu — talimat

Bir Kur'an morfoloji korpusundaki kök ve lemmalar için **kısa Türkçe sözlük karşılığı** yazıyorsun. Amaç sözlük anlamı, tefsir değil.

## Girdi
Kendi klasöründeki `girdi.json`. Yalnız kendi klasörünü oku; başka klasöre, başka dosyaya, depoya bakma.
İki tür öğe var:

**`tur: "lemma"`** — çok lemmalı bir kökün, henüz kendine özgü karşılığı olmayan lemması.
Alanlar: `anahtar` (kök|lemma), `lemma`, `n` (korpus token sayısı), `kok_karsiligi` (kökün mevcut karşılığı),
`kok_adi`, `kardes_lemmalar` (aynı kökün öteki lemmaları ve karşılıkları), `ornekler` (1–2 ayet: Arapça + meal).

**`tur: "kok"`** — kök karşılığı (`kok_karsiligi`) ile kök adı (`kok_adi`) arasında ortak kelime olmayan kök.
Alanlar: `lemmalar` (lemma → token sayısı), `ornekler` (en çok 3 ayet).

## Ne yazacaksın
**lemma öğesi:** o lemmanın Türkçe karşılığı. Kurallar:
- 1–6 kelime. Fiilse mastar ("bırakmak"), isimse isim ("bırakış", "terk"). Bab biliniyorsa sona "(IV)" gibi eklenebilir.
- Lemmanın **kendi** anlamı; kardeş lemmaların karşılığını kopyalama, ondan ayırt et (ör. kök "ilim" ise 'âlem' lemması "âlem, dünya").
- Örnek ayetlerdeki kullanım esas; meal yalnız yardımcıdır. Emin değilsen `"emin": false`.
- Özel ad ise adın Türkçe yazımı ("Ya'kûb").

**kok öğesi:** kök karşılığı kökün lemmalarını karşılıyor mu?
- `"eksik": true/false`. Kök karşılığı kökün sık lemmalarından birinin anlamını HİÇ vermiyorsa `true`
  (örnek: kök مأي karşılığı "ne zaman" ama tek lemması مِائَة "yüz" → eksik).
  Yalnız yazım farkı / eşanlamlı ("ebedîlik" ↔ "ebed/sonsuzluk") **eksik değildir**.
- `eksik` ise `"oneri"`: kök karşılığına eklenecek ek anlam ("cünâh: günah, vebal") ve `"gerekce"` (hangi lemma, hangi ayet).

## Çıktı
Kendi klasörüne `cikti.json` yaz (UTF-8, geçerli JSON):
```json
{
 "lemma": {"<anahtar>": {"karsilik": "...", "emin": true}},
 "kok":   {"<kök>": {"eksik": false}  ya da  {"eksik": true, "oneri": "...", "gerekce": "..."}}
}
```
Girdideki **her** öğe çıktıda bir kez yer almalı (anahtarlar girdidekiyle birebir aynı, Arapça dizgeyi kopyala, yeniden yazma).
Bitince yazdığın dosyayı JSON olarak yeniden yükleyip öğe sayısını girdiyle karşılaştır; tutmuyorsa düzelt.
Son mesajında yalnız şunu bildir: lemma sayısı, kök sayısı, eksik=true sayısı, emin=false sayısı.
