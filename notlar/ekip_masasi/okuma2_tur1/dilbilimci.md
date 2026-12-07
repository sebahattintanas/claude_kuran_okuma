# Okuma 2 hazırlığı, tur 1 — dilbilimci kartı (2026-12-07)

Kaynak: KARARLAR md. 52–55, 61–64, 83; OLCUM_FARKLARI; YAPILACAKLAR; `morph_duzeltme.json`; `kok_lemma_turkce.json`; `okuma_metni.json`.
Körlük: Kur'an istatistiği yok; yalnız kayıt kapsamı sayıldı.

## 1. Dersler
**İyi giden**
- Üst katman ilkesi: `morph.txt` değişmedi, 30 düzeltme `morph_duzeltme.json`'da, eski alan korunup `karsilik2` eklendi (md. 54k, 55k, 61–63). Her karar geri izlenebilir.
- Token tabanlı gloss (O10, `gloss2`): iskelet çakışmalarını (Hâmân, رين, لهم) çözdü (md. 52c, 54p). Bağlam ayrımı token düzeyinde yapıldı (Yûsuf 'efendi', md. 63).
- Morph ile metin ayrı katmanlardı: `ar_saf` hatası (md. 83) lemma ve kök ölçülerine geçmedi.

**Sonradan onarılan / sistematik**
- **Morph hataları okurken değil, testlerin yan ürünü olarak bulundu:** sahte PASS 13 (ecvef kısa biçimleri: لِن، خِفْ، زِدْ), sahte 1S 8 (1P turu, Ek B; md. 45, 54k; aday 1037). Ortak neden: etiket yüzey biçimden çıkarılıyor.
- **İ'râb yüzey harekesinden okunuyor, açık borç:** ses-dişil çoğulun nasbı GEN etiketli (aday 968: nesne konumunda ٱلسَّمَٰوَٰت 29 vakanın 20'si), gayr-i munsarif mecrur ad ACC etiketli (aday 1038: 37:114 هَٰرُون). Bu iki hata için ne `morph_duzeltme`'de kayıt var ne KARARLAR'da karar. Aktör rolü ACC'den türetildiği için hata aktör sayımına geçiyor.
- Doğrulanmamış etiket farkları: lâ NEG / PRO 114 + 30, 'em', 'keyfe', 've' türü (OLCUM_FARKLARI #1, #2, #9). Kıraat farkı 23:87 / 23:89 لِلَّهِ ↔ ٱللَّهُ (aday 487) hâlâ açık.
- **Gloss mirası doğrulanmadı:** kök karşılığı lemmayı karşılamıyordu (مأي, md. 52b). Kavram tablosundan miras alınan lemma karşılıkları yanlıştı (آمِن 'iman' 16 token, md. 61; أَعْلام 'alâmet', md. 62). `kok_lemma_turkce` 4.635 çift içeriyor. Bunların 158'i elle yazıldı (Claude), 1.568'ini ajan yazdı (54'ünde "emin değil"), 2.185'i kavram tablosundan geldi. Yani "her gloss kararını kullanıcı verdi" ifadesi lemma katmanı için doğru değil; kullanıcı kararları kök düzeyinde ve tek tek vakalarda verildi.
- **Mealin token hizası yok.** Sonuçları:
  - E2'de karar etiketlerinin uyumu yüksek (κ 0,827), önerilen meal değişikliklerinin ortaklığı düşük (Jaccard 0,44; md. 55o-5).
  - E4 ilk turunda κ 0,188 çıktı; girdi 160 karakterde kesilmişti (55e).
  - Birleştirmeler yalnız ajanların gördüğü ayetlere uygulandı (55f, 55p).
  - Dizgi yayılımı 13 ünlü uyumu hatası üretti (55o-1). 'mümin' / 'mü'min' yazımı açık (55q).
  - 2.114 satır "tam okuma sonu"na ertelenmişti (55e).
- Sûre 2–7 sıkıştırılmış kipte kaydedildi: aralık anahtarlı birleşik mealler var (2:11-12, 2:19-20; bu 4 ayetin kendi meal kaydı yok). E5 aralık indeksi yalnız mercek notlarını kapsadı.
- Elle yazılmış kök anahtarları sessiz arıza üretti: ريح/روح, زتن, ثلج (aday 946), mercek tetiğinde سنن/سنو (YAPILACAKLAR P1).
- Çok anlamlılığın çoğu lemmayla çözülüyor: 28 vakanın 22'si lemmayla, 6'sı bağlamla ayrılıyor, bab hiçbirine katkı vermiyor (aday 940).
- Belge çelişkisi: rol kartım "referans Diyanet, çalışma meali `calisma_meali.json`" diyor. Gerçekte çalışma meali `okuma_metni.json` meal alanıdır (Claude çevirisi; OKUMA_STANDARDI'ya göre "Diyanet değildir"). `calisma_meali.json` 90 kayıtlı bir taslaktır. Diyanet metni depoda yok.

## 2. Yeni okumada rolüm
Her ayette:
- Token token morph şüphesi işaretlenir (PASS, şahıs, hal, NEG / PRO, CONJ / REM, kıraat).
- Yüzey haldan ayrı bir i'râb işlevi yazılır; yalnız şüpheli ya da ölçüme giren tokenlarda.
- Lemma karşılığı ve gerekirse token karşılığı yazılır, kaynağıyla birlikte.
- Meal token hizasıyla kaydedilir.
- Sûre sonunda lemma × karşılık birliği taranır ve kapatılır; erteleme havuzu kurulmaz.

Teslim:
- Matematikçiye etiket farkının duyarlılık kolu.
- Metin tarihçisine kıraat / rasm şüpheleri (birlikte çalışırız).
- Korpus dilbilimcisine, aynı düzeltmelerin kontrol korpusunda eşdeğeri.
- Denetçiye ikinci kodlama örneklemi.
- Anlatıcıya meal.

## 3. Kayıt alanları (Z = zorunlu)
| Alan | Tür | Örnek |
|---|---|---|
| `token` (Z) | s:a:k | "37:114:4" |
| `morph_ham_sha` (Z, ayet başı) | str | morph.txt SHA |
| `morph_suphe` (Z; "yok" bilinçli değer) | enum | "hal" |
| `irab_islev` | enum (fâil, mef'ûl, mübtedâ, haber, mecrûr, hâl, temyiz, …) | "mecrûr (atıf)" |
| `karsilik` + `karsilik_kaynak` (Z) | str + enum (kullanıcı / el / ajan / miras) | "efendi", "kullanıcı md. 63" |
| `baglam_anlam` | enum, kök başına kapalı liste | rabb: allah / efendi / iddia / tartışmalı |
| `meal` + `meal_kaynak` + `meal_surum` (Z) | str | "okuma2", "v1" |
| `meal_hiza` (Z) | token → meal parçası | {"12:41:6": "efendisine"} |
| `ertelenen` | nesne (ayet, neden, tür) | ayet numarası olmadan yazılmaz |
| `belirsiz` | bayrak | tevellev şahsı, ikil (md. 55i, 55k) |

İlk okumada eksik kalıp sonradan eklenenler: lemma karşılığı (O9), token karşılığı (md. 63), karşılık kaynağı, meal hizası, aralıksız ayet anahtarı, belirsiz şahıs. Transliterasyon yalnız ◇ satırında kalır (md. 55n).

## 4. Usul önerileri
- **Körlük (yarı kör):** okuyucu ham metni ve ham morph'u görür. Kullanıcının genel kurallarını da görür (inan- → iman et-, teveffî üçlüsü, R2 yazımı). İlk okumanın ayet kayıtlarını (meal, karşılık, not) görmez. Blok kapanınca fark otomatik çıkarılır. Farklar ön-kayıtlı sınıflarla etiketlenir: aynı / üslup / anlam / hata düzeltmesi. Kuralları gizlemek uyumsuzluğu yapay olarak şişirir.
- **Karar seviyeleri:** `morph_suphe` kaydı Seviye 1. Karşılık ve meal kararları Seviye 2, sûre sonunda toplu. `morph_duzeltme` Seviye 3.
- **Denetim:** her blokta denetçinin örneklemi. Ajan turlarında girdi kesilmez. Çift kodlamada etiket κ'sıyla birlikte içerik ortaklığı (Jaccard) da raporlanır.
- **Birim ve sıra:** ayet kaydedilir, blokta onaylanır, sûrede kapatılır. Sıra mushaf sırası; ilk okumayla eşleşebilmesi için. Nüzul sırası yalnız metin tarihçisinin çok gelenekli tablosu hazır olunca.
- **Ölçüm / yorum ayrımı:** etiket ve karşılık ölçüm katmanıdır; meal tercihi ayrı bir "karşılık kararı" katmanıdır; anlam yorumu ◇ / ▽ katmanındadır.

## 5. Riskler ve ne yapılmamalı
- Okuyucular aynı model ailesinden: uyum şişer (md. 54n notu). Uyum "doğruluk" diye raporlanmamalı.
- Meal yayılımı dizgi değiştirmeyle yapılmamalı (55g dersi). Yayılım yalnız `meal_hiza` üzerinden yapılır.
- `veri/morph.txt` okurken düzeltilmemeli. Donmuş testlerin girdileri geriye dönük değiştirilmemeli (md. 61 kapı testi notu).
- Kök anahtarı elle yazılmamalı. Aralık anahtarı açılmamalı.
- Açık i'râb borçları (968, 1038) karara bağlanmadan aktör rolü ya da i'râb dağılımı ölçüsü kurulmamalı.

## 6. İkinci okumanın amacı
Eğilimim **(c), içinde (a) yan ürün olarak**: düzeltilmiş tabanla (md. 83 metin düzeltmesi, `morph_duzeltme` ve kararlanmış 968 / 1038 / 487) yeni okuma sürümü, dil katmanında yarı kör. Uyum ölçümü kendiliğinden çıkar.

Gerekçe: dil katmanının asıl açığı kayıt şeması (hiza, kaynak). Salt (b) denetim şemayı düzeltemez. Tam kör (a) ise kullanıcı kararlarını yeniden sorar.

Önce **(d) pilot**: tek sûre, örneğin sûre 37 (aday 1037 / 1038 vakaları, ikil, PN i'râbı). Pilot şemayı ve fark sınıflarını sınar.

## 7. Kullanıcıya sorular
1. Meal tabanı: (a) okuma 1'in Claude çevirisi taban olur · (b) Diyanet metni depoya alınır (dış kaynak, Seviye 3) ve karşılaştırma kolu olur · (c) sıfırdan yeni meal. Eğilim (b).
2. Dil katmanında körlük: (a) genel kurallar görünür, ayet kayıtları gizli · (b) tam kör · (c) açık (yalnız denetim). Eğilim (a).
