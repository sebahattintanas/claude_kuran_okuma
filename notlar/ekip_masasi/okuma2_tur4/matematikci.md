# Ekip masası — Okuma 2 tur 4 — matematikçi (MA4)

Kapsam: taslak 0.2 §10-5 (Q-19), §10-9 (±3), Q-11 son metni. Kur'an üzerinde hesap yapılmadı; sûre 37'den örnek yok.

## 1. §10-5 — Hakem Okuma 1'i gördü (Q-19)
**Yanıt:** Uyum ölçümünü bozmaz; hakem kararını kullanan sonraki ölçümleri bozabilir.
- Uyum (κ, α, Dice, Uç-F1) iki kör okuyucunun **donmuş, hash'lenmiş** kodlarından hakemden önce hesaplanırsa hakemin bilgisi bu sayıya giremez (zaman sırası + SHA, MA2 D).
- Bulaşma kanalı **uzlaşılmış değerdir**: ayrışan birimlerde hakem Okuma 1'e yakın kodu seçebilir (çapa). Bundan etkilenenler: (i) Okuma 1 ↔ Okuma 2 karşılaştırması, (ii) altın küme, (iii) uzlaşılmış kayıttan kurulan graf ve merkezler (M-1…M-7).
- **Ayrı konu:** meal 0/1/2 yargısı bir uyum ölçümü değil, kendisi bir ölçümdür. Yargıç Okuma 1'i gördüyse bu yargı kör sayılmaz.

**Eski → yeni (MA3 §5):**
- Eski: "İlk okumada 37'yi okuyan hiçbir uzman pilotta okuyucu ya da hakem olmaz."
- Yeni: "İlk okumada 37'yi okuyan uzman pilotta **okuyucu ya da meal yargıcı olmaz**. Hakem olabilir (md. 85f), şu şartlarla:
  (1) uyum hakemden önce, donmuş iki koddan hesaplanır;
  (2) hakem kararı ayrı alanda tutulur: `hakem_karar` + `hakem_kor: hayir`;
  (3) Okuma 1 karşılaştırması ve altın küme **ham iki kodu** kullanır (uzlaşılmış değeri değil). Uzlaşılmış değer yalnız ikinci kol olur;
  (4) **çapa denetimi** (yalnız betimleme, p yok): ayrışan birimlerde hakemin seçtiği kodun Okuma 1 değerine eşit olma oranı ile iki okuyucu kodunun Okuma 1'e eşit olma oranı yan yana raporlanır."
- Q-19'daki (c) seçeneğinin dayanağını geri çekiyorum. Eğilimim: **(a) + yukarıdaki dört şart**.
- md. 85f değişmez. Değişiklik gerektiren yalnız şu öneri, Q-19'a yeni seçenek olarak: **(d)** Pilotta 37'yi görmemiş kör bir gölge hakem ajan ayrışmaları ayrıca karara bağlar. Karar yine dilbilimci önerisi + kullanıcı onayıyla verilir; iki hakemin uyumu raporlanır. Bu yeni ajan görevi olduğu için Seviye 3'tür (Q-18 ile birlikte).

## 2. §10-9 — Uç penceresi: ±3 onaylanır
**Eski → yeni:** "±3, matematikçi onayına bağlı" → "**N = 3 ayet onaylı**; duyarlılık kolları **±1 ve ±5** okumadan önce donar."

Gerekçe (genel ilkelerle):
- **Önceden sabitlenmesi:** N veri görülmeden sayı olarak yazılır; serbest bırakılırsa araştırmacının elinde ayar payı kalır.
- **Simetrik kollar:** ±1 ve ±5, ana değeri iki yandan kuşatır. Sonuç yalnız bir N'de görünüyorsa kırılgandır ve öyle raporlanır. Kollar Bonferroni ailesine girmez; üçü tek tabloda verilir, seçici raporlama yok.
- **Tek N:** Uç penceresi ile test penceresi aynı N'yi kullanır. Ayrı N'ler, ayarlanabilecek ikinci bir serbestlik derecesi açar.
- **Döngüsellik:** Uç aynı pencereyle tanımlandığı için, pencere içi birlikte-geçiş testlerinde null aynı pencereyi korur (konum-eşli karıştırma). Aksi hâlde sonuç kısmen tanımdan çıkar.
- **Sınır kuralı:** Pencere sûre sınırını aşmaz, sınırda kesilir. Kesilen pencereler bayraklanır.
- **Uzunluk farkı:** Ayet sayısıyla kurulan pencerenin token genişliği değişkendir. Bu genişlik ayrı bir kol olarak değil, betimleme olarak raporlanır.

## 3. Q-11 son metni
- **(a) Önerilen.** El sınırı (`pasaj_siniri`) blok sonunda donar; `pasaj` değerini betik yazar.
  - Birincil pencere: aynı sûre içinde sabit **±3 ayet**, sûre sınırında kesilir.
  - Duyarlılık kolları: ±1 ve ±5 (aile dışı) + el sınırı. Bu kollar ikinci koldur ve tek tabloda birlikte raporlanır.
  - Testlerin null modeli aynı pencereyi korur.
  - N ve kollar pilot verisine bakılmadan donar; değiştirmek sapmadır (Seviye 3).
- **(b)** Yalnız sabit pencere.
- **(c)** Yalnız el sınırı.
- **Sade:** Testlerde önceden sabitlenmiş ±3 ayet esas alınır. Okuyucunun çizdiği sınır ve ±1 / ±5 yalnız sağlama içindir.

## Özet
- Hakemin Okuma 1'i görmesi uyumu bozmaz; uzlaşılmış değeri bozabilir. Bu yüzden ham kod birincil, hakem ayrı alanda, çapa denetimi betimleme olarak raporlanır. Meal yargıcı kör olmalıdır. Kör gölge hakem Q-19 (d) olarak, Seviye 3.
- ±3 onaylı; ±1 / ±5 duyarlılık kolları; null aynı pencereyi korur; pencere sûre sınırında kesilir.
