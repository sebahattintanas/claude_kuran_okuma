# E2 ek tur (meal görülerek) — talimat

Bir Kur'an okuma projesinde Türkçe meal yazılırken aynı Arapça kelime (lemma) farklı ayetlerde farklı Türkçe karşılık aldı.
Okuma sırasında bunlar "çakışma — tam okuma sonu" diye bekletildi. Senin işin her çakışma için **karar önermek**.

## Girdi
Kendi klasöründeki `girdi.json`. Yalnız kendi klasörünü ve bu talimatı oku; başka klasöre, depoya, /tmp'deki ortak dosyalara bakma.
Çalışma dosyası gerekirse yalnız kendi klasörüne yaz.
Her öğe: `anahtar` (transliterasyonla lemma / biçimler ya da "Türkçe karşılık — lemmalar"), `kayitlar` (okumadaki kayıt metinleri:
hangi karşılıklar, hangi ayetler), `lemma` (kök|lemma), `lemma_ayet_sayisi` (korpusta lemmayı taşıyan ayet), `mealler` (o lemmayı taşıyan en çok 10 ayetin güncel meali; kayıtta anılan her Türkçe karşılığı içeren ayetler önce seçildi).
Bu öğeler önceki turda meal görülmeden kararlandı; şimdi kararı meallere bakarak ver. Örnek ayetler korpusun tamamı değildir: 'birlestir' dersen yalnız gördüğün meallerde değişiklik yaz.

## Karar türleri
- **"meşru"**: farklı karşılıklar bağlamdan geliyor ve okura doğru anlam veriyor (ör. 'ğayr' → 'başka' / 'olmaksızın'; 'kâne' olumsuz varlıkta
  'kal-'). Meal değişmez.
- **"birlestir"**: aynı anlam iki ayrı Türkçe karşılıkla verilmiş ve okur bunları iki ayrı kavram sanabilir (ör. aynı 'âmenû' bir yerde
  'iman et-', bir yerde 'inan-'). Tek karşılık seç; o karşılığa uymayan meallerde değiştirilecek parçayı ver.
- **"ayir"**: tersi — iki ayrı Arapça lemma aynı Türkçe kelimeyle verilmiş ve ayrım önemli (ör. 'sebîl' / 'sırât' ikisi de 'yol').
  Hangi lemmaya hangi karşılık; değişecek meal parçaları.

## Meal değişikliği kuralı
Yalnız girdideki `mealler`de gördüğün metin üzerinde öneri ver: `{"ayet": "5:90", "eski": "<mealde birebir geçen parça>", "yeni": "..."}`.
`eski` mealde **birebir** geçmeli (kopyala); en kısa benzersiz parçayı seç; Türkçe dilbilgisini (ek uyumu) koru.
Emin değilsen değişiklik önerme, kararı "meşru" bırak ya da `"emin": false` yaz. Meal görmediğin ayet için değişiklik yazma.

## Çıktı
Kendi klasörüne `cikti.json`:
```json
{"<anahtar>": {"karar": "meşru|birlestir|ayir", "secim": "seçilen karşılık(lar) — meşru ise boş",
               "gerekce": "kısa", "degisiklik": [{"ayet": "...", "eski": "...", "yeni": "..."}], "emin": true}}
```
Girdideki her anahtar çıktıda bir kez (anahtarı birebir kopyala). Bitince dosyayı yeniden yükleyip anahtar sayısını girdiyle karşılaştır.
Son mesajda yalnız: öğe sayısı, meşru / birlestir / ayir sayıları, değişiklik sayısı, emin=false sayısı.
