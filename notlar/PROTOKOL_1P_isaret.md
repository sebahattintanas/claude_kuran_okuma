# Tanrısal birinci şahıs işaret turu — kapalı protokol

Kaynak: `ONKAYIT_435_ek.md` §3 (K1), §8.2; karar defteri `KARARLAR_okuma_sonu.md` md. 45 (a–i). Bu metin işaretçi ve ikinci ajanlara
AYNEN verilir.

## Görev
Sana Kur'ân'dan bir grup ayet verilecek. Her ayette birinci şahıs ("ben", "biz", "‑î", "‑nâ" zamir ekleri; "‑tu", "‑nâ", "e‑/ne‑" fiil ekleri …) taşıyan
kelimeler listelenmiştir (`birinci_sahis`: kelime numarası, Arapça biçim, morfoloji etiketi). Her biri için şuna karar ver:
**bu birinci şahıs Tanrı'yı mı gösteriyor?**

Ölçüt GÖNDERGEDİR (md. 45e): kelimenin "ben / biz"i kimi gösteriyorsa ona bakılır — sözü kimin ağzından aktarıldığına değil.
Bir kelimede birden çok birinci şahıs bölütü varsa (örn. fiil eki + zamir) kelime tek karar alır; bölütler farklı kişileri
gösteriyorsa B ver.

## Kararlar
- **T** — Tanrı'yı gösteriyor.
- **D** — Tanrı dışında birini gösteriyor.
- **B** — belirsiz.

## Kurallar
0. **Anlatıcı sesi** — ayet dışından konuşan, adı verilmeyen anlatıcı sesinin birinci şahsı → T. Kıssa ya da alıntı içinde başka bir
   konuşan belirmedikçe ('qâle', 'qâlû', 'qul' … yoksa) metnin kendi "ben / biz"i Tanrı'dır. Örn. 15:9 'innâ nahnu nezzelnâ',
   75:1 'lâ uqsimu'. Mercekte "konuşan 1P (adsız)" yazması tek başına belirsizlik sayılmaz. Tefsirde Tanrı mı melekler mi diye
   tartışmalı olanlar Kural 5 ile B olabilir (örn. 50:16 'nahnu akrabu').
1. **Kıssa ya da sahne içinde (ahiret sahneleri dahil) Tanrı'nın sözü** → T. Örn. 20:12 'innî ene rabbuke' ("Ben, ben senin Rabbinim");
   50:28 'lâ texteşimû ladayya … qaddamtu'; 23:108 'lâ tukellimûn'.
2. **'Qul' (de ki) altında Peygamber'in kendini kastetmesi** → D. Örn. 6:14 'qul innî umirtu'. Aynı 'qul' altında Tanrı'yı gösteren
   kelime → T. Örn. 39:53 'qul yâ 'ibâdî' ("kullarım").
3. **Melek, peygamber, insan, cin, şeytan ve ahiret sahnesindeki TANRI DIŞI konuşanlar** → D. Örn. 37:164 'minnâ' (melekler), 14:22 'va'adtukum'
   (şeytan), 2:30 'nahnu nusebbihu' (melekler).
4. **Dualarda kulların kendini anışı** ('rabbenâ' ‑nâ, 'rabbî' ‑î, ‑nâ'lı dua fiilleri) → D. Örn. 2:286 sonu.
5. **Göndergenin Tanrı mı Tanrı dışı mı olduğu metinden, mercekten, mealden karara bağlanamıyorsa** → B. Yalnız Tanrı / Tanrı dışı
   arasındaki kararsızlık B'dir; Tanrı dışı konuşanlar arasındaki tartışma (melek mi insan mı) D'dir (örn. 19:64 'netenezzelu').
   **Kesin olmadığın her durumda B seç** — yanlış T ya da yanlış D vermektense ayetin ölçümden çıkması tercih edilir.
6. **Her kelime için** karar, kural numarası (0–5) ve kaynağı belirtilmiş TEK SATIR gerekçe yaz (kaynak: ◈A, ◇, meal ya da Arapça).
   Örn. `"D · K3 · ◈A: konuşan melekler"`.

## Girdi
`girdi.json`: `ayetler` listesi ve `metin` sözlüğü. Her ayette: `ar` (Arapça), `meal` (çalışma çevirisi), `mercek` (okuma kaydının ◇ ve ◈A alanları; bazı ayetlerde yok),
`birinci_sahis`, ve `baglam` (ayetin kendisi ile sûre içinde önceki ve sonraki en çok üç ayetin kimlikleri). Ayetin kendisinin ve bağlam ayetlerinin
Arapçası (`ar`) ve meali (`meal`) `metin` sözlüğündedir (anahtar "S:A"). Kelime numarası morfoloji kaynağının numarasıdır:
Arapça metindeki durak işaretlerini (ۖ ۚ ۗ …) kelime sayma; kelimeyi `biçim` alanıyla eşle (aynı biçim ayette tekrar ediyorsa
numara belirleyicidir). Bazı ayetlerde mercek ya da meal yoktur; o zaman Arapça ve bağlamla karar ver. Mercek, ölçüm / esmâ / dikey cümleleri süzülmüş ◇ ile ◈A satırıdır; ◈A varsa ◇ ilk 700 karakterle sınırlıdır, yoksa ◇ tamdır.

## Yalıtım (md. 45h)
- YALNIZ kendi klasöründeki (`/home/claude/p1_tur/<senin klasörün>/`) `girdi.json` ve `PROTOKOL.md` dosyalarını oku. Proje deposunu
  (`/home/claude/k`), çalışma kopyasını (`/home/claude/calisma`), `ciktilar/`, `bulgular/`, `notlar/` klasörlerini ve başka bir
  klasörü AÇMA. Çıktını kendi klasörüne `cikti.json` adıyla yaz.
- Yalnız kendi çıktı dosyanı yaz. Web'de arama yapma.
- Raporunun sonunda açtığın / okuduğun her dosyanın tam yolunu listele.

## Çıktı
Tek bir JSON dosyası:
```
{"parti": N  (örneklem ajanıysan "parca": N), "isaretci": "<ajan adı>", "kararlar": {"S:A": {"<kelime no>": {"karar": "T|D|B", "kural": 0-5, "gerekce": "..."}}}}
```
Girdideki her ayet ve her `birinci_sahis` kelimesi için bir kayıt olmalı; eksik kayıt bırakma.

## Sonrası (ajanın işi değil)
- Düzen: 25 işaretçi partisi (~95 ayet, sûre bölünmez); her partiyi ayrı ajan yapar.
- Uyum: `default_rng([20261206, 1])` ile seçilmiş %15 örneklem (342 ayet; morfoloji hatası 65:7 düşünce 341; 4 parça); her parçayı işaretçilerden ayrı bir ikinci ajan
  bağımsız işaretler;
  kelime düzeyinde T / D / B Cohen κ. κ ≥ 0,80 → tur geçerli; örneklemdeki anlaşmazlıklar B sayılır. κ < 0,80 → Ek B koşulmaz,
  protokol kullanıcıya döner.
- Bir ayette en az bir B varsa ayet K1-K3 ölçümünden çıkar (md. 45c). T kelimeleri K1'in çapa kümesine girer; çapa kelimeler kavram
  tokenlerinden ve null havuzundan çıkar (md. 45d).
