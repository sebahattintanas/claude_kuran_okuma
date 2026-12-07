# Okuma 2 hazırlığı — tur 1 sentezi (yönetici, 2026-12-07)

On uzmanın kartı: `notlar/ekip_masasi/okuma2_tur1/<uzman>.md`. Bu sentez yönetici özetidir; karar yok. Kartlar bulgu değildir.

## A. İlk okumanın ortak dersleri (birden çok uzmanın vardığı)
1. **Türetilmiş alanların üreticisi depoda yok.** `ar_saf`, `harf`, `mora`, `fHz`, `ebced`, `mod19` alanlarını üreten betik yok; 28 betik `ar_saf` okuyor, yazan yok. Denetimler iç tutarlılığa (diff, SHA) baktı; SHA "değişmedi"yi gösterir, "doğru"yu değil. Taban hatasını (md. 83) dış tanık yakaladı. — denetçi, metin tarihçi, web tasarımcı
2. **Merkez önceden seçildi, kayıt şeması ona göre kuruldu.** Konuşan, muhatap, hitap biçimi, anlatı modu, sahne alanları yoktu; hitap merkezi sonradan türetildi, üç karar turu sürdü (md. 72b → 72s). En çok okunan merkezler (lafız, Rab) en az sınanabilen oldu (K-3'te yalnız betimleme). — kriptolog, matematikçi
3. **Aday havuzu yanlı, çatallar sonuçtan sonra açıldı.** 1043 adayın 938'inde okuma anında ölçüm var, 464'ü etiketsiz, motive eden ayet alanı yok; H2 tanımı 4 kez değişti (md. 29e), 0,80 güç eşiği sonuçtan sonra kondu (md. 78). Null sonuçlar: U08 5/5, K-3 3/3. — matematikçi
4. **Ölçü geçerliliği sonucu belirledi.** Yıldız formülü (O3), çıpa tarayıcısı (kesinlik 2/298, O6), konum-eşli null (O4), T1b mekanik / el etiketi farkı (p 0,021 ↔ 0,121). 🜂 merceği iki rejimli: 1:1–36:20 yalnız yıldızlı ayetler, 36:21 sonrası kök tetikli; korpus sayımı kurulamaz. — matematikçi, kozmolog
5. **Dil katmanı.** Morph hataları okurken değil, testlerin yan ürünü olarak bulundu (aday 1037); açık i'râb borçları (aday 968 ٱلسَّمَٰوَٰت GEN, 1038 Hârûn ACC); lemma gloss'unun çoğu kullanıcı kararı değil (4.635 çiftin 2.185'i doğrulanmamış miras); mealde token hizası yok; rol kartı ile gerçek meal kaynağı çelişiyor. — dilbilimci
6. **Denetim kapsamı eşit değil.** Bölüm denetimi yalnız sûre 3–8'de (90 bulgu, sınıflanmadı); 108 sûrede yok — bu sıfır hata değil, bakılmadı demek. Elle kopyalanan SHA ve "yalnız X değişti" iddiaları kaçtı. — denetçi
7. **Onay akışı ve takip.** İki günde 100'ü aşkın alt karar; kısa yanıtlar belirsiz; Seviye 1 neredeyse kullanılmadı; paralel oturumlar madde numarasında çakıştı (md. 67 → 71); düzenli sade özet yazılmadı; pano elle beslendi. — temsilci, anlatıcı, web tasarımcı
8. **Kaynak.** 23:87 / 23:89 P0'ı (aday 487) bellek hatasına dayanıyor olabilir: Tanzil 1.1'de üç ayet de لِلَّهِ. Harf toplamı 346.431 ile rasm-2 322.581 farkı açıklanmamış; `nuzul.json` doğrulanmamış. — metin tarihçi
9. **Kontrol korpusu.** Kur'an tarafı elle düzeltilmiş, kontrol tarafı otomatik olacak; bu fark tek başına sahte "Kur'an farkı" üretir. Birçok alan Kur'an'a özgü elle kararla doldu, taşınamaz. — korpus dilbilimci

## B. İkinci okumanın amacı — görüşler
| Uzman | Öneri |
|---|---|
| denetçi | (c) taban → dar (b) örneklem denetimi → (a) kör okuma |
| metin tarihçi | (c) + (b), sonra (a) |
| matematikçi | (b) → (c) → (a) kör **tabakalı örneklem** ~700–840 ayet (%11–13) |
| temsilci | (b) → pilot blokta (a) |
| dilbilimci | (c), (a) yan ürün; önce tek sûre pilot (öneri: sûre 37) |
| kozmolog | (a) + (c); (b) modül olarak |
| kriptolog | (c) + merkezden bağımsız şemayla kör okuma |
| korpus dilbilimci | (c) + (a): kural katmanı donmuş betikle yeniden üretilir, yalnız yargı alanları kör okunur |
| anlatıcı, web tasarımcı | (a) + küçük (b) |

**Ortak zemin:** (1) okumadan önce taban (md. 83) uygulanır, üretici betikler depoya girer ve **kayıt şeması donar**; (2) okuma **kör** olur (ilk okuma kayıtları görülmez); (3) önce **pilot**. **Açık olan:** tam metin mi, tabakalı örneklem mi; kural katmanı okunmadan betikle mi üretilir.

## C. Okumaya kim, hangi rolle eşlik eder (kartlardan)
- **metin tarihçi** — okumadan önce taban ve künye; ayet başına metin katmanı (kıraat bayrağı, rasm özelliği, sayım farkı).
- **dilbilimci** — token adresli dil katmanı: morph şüphesi, i'râb işlevi, karşılık + kaynağı, meal hizası.
- **kriptolog** — merkezden bağımsız ham alanlar (konuşan, muhatap, hitap, alıntı derinliği, anlatı modu, sahne, aktör / rol); merkez kataloğu okumadan önce donar.
- **kozmolog** — 🜂 merceği önceden donmuş lemma listesiyle mekanik tetik; okuyucu yalnız K1–K4; "kaçırılan" alanı.
- **matematikçi** — kod kitabı, örneklem, uyum ölçüleri (κ, PABAK, Krippendorff α, sûre kümeli bootstrap), aile paydası, önceden.
- **korpus dilbilimci** — her alanın T / E / K sınıfı (taşınabilir / eşleme / Kur'an'a özgü), kontrol korpusuna taşınabilirlik.
- **denetçi** — blok sonu otomatik denetim, sûre sonu %10 tabakalı örneklem, bölüm sonu kör etiketleme + κ; sızıntı taraması.
- **temsilci** — seviye tablosu, karar kuyruğu, gece işleri için geçici Seviye 1.
- **anlatıcı** — sûre / blok sonu sade özet, sözlük, kararlara "Sade" satırı.
- **web tasarımcı** — panonun depodan betikle üretilmesi (`sunum/pano_uret.py`), körlüğü bozmayan ayrı kip.

## D. Kayıt altına alınacaklar (birleşik öneri)
- **Soyağacı:** her türetilmiş alan için üretici betik + betik SHA + girdi SHA + karar maddesi; üreticisi yoksa "belgesiz" damgası. SHA'lar yalnız betik çıktısından.
- **Taban künyesi:** kaynak, sürüm, rivayet, ham ve türev SHA, düzeltme katmanı; ayet başına `metin_sha`, `kiraat_bayrak`, `kaynak_durumu`.
- **Merkezden bağımsız alanlar:** konuşan, muhatap, hitap biçimi, alıntı derinliği, anlatı modu, sahne / zaman, aktör + rol, Rab göndergesi — kelime konumuna bağlı, "kural mı el mi" ve belirsizlik bayrağıyla.
- **Dil:** token adresi, `morph_suphe` (zorunlu), `irab_islev`, karşılık + kaynağı, `meal_hiza`, meal sürümü; aralık anahtarı yok.
- **Okuma izi:** okuyucu, tarih, şema sürümü, körlük durumu, "kaynağı tanıdı mı".
- **Keşif günlüğü:** yalnız eklenebilir `kesif_gunlugu.jsonl` — motive eden ayetler, ölçü ekranda açık mıydı, kaç ayet sonra, kim gördü; numaralı aday okuma sırasında açılmaz.
- **Karar kuyruğu:** seviye, kim sınıfladı, denetçi hükmü, itiraz; seçenek metni + kullanıcının aynen sözü.
- **İlerleme:** blok başına bir satır `ilerleme.jsonl`; KARARLAR'ın doğrulanmış JSON ikizi; pano bunlardan üretilir.

## E. Riskler (ortak)
Okuma 1'i altın standart saymak; aynı model ailesinin uyumu şişirmesi; uyum sonucunu görüp ölçütü değiştirmek; okuma ortasında taban / araç / şema değiştirmek; yeni aday fırtınası; gece `main`'e yazmak; körlüğü pano ya da özetlerle bozmak; dil modeli okuyucunun Kur'an'ı tanıması (tam körlük imkânsız; "kaynağı tanıdı mı" alanı).

## F. Kullanıcıya gidecek sorular (kartlardan; tur başına en fazla 3)
Temel (önce): amaç ve sıra · kapsam (tam / tabakalı örneklem / pilot) · insan etiketleyici (model ailesi şişirmesine karşı ~60 ayet).
Sonra: körlük düzeyi (dil katmanı yarı kör?) · ayrışmada hakem · meal tabanı (Diyanet dış kaynak, Seviye 3) · gece çalışmasında temsilci Seviye 1 · uyuşmazlıkların size geliş biçimi · ikinci okumanın birincil ürünü (ham şema / kör tekrar) · keşif defteri + ileri tahmin · 🜂 fizik yorumu biçimi · tetiksiz kozmik içerik · kontrol metninden kör parça · Kur'an tarafının otomatik hattan geçmesi · kıraat / nüzul kaynakları · 23:87/89 P0 kapatma · pano paylaşımı · fizikçi mercek metinleri · özet sıklığı ve "Sade" satırı.

## G. Kayda geçen yan bulgular (karar değil)
- `notlar/anlati/` boş ya da yok (anlatıcı; doğrulanmalı).
- Dilbilimci rol kartı meal kaynağında gerçekle çelişiyor; kozmolog rol kartı "fizik okuması" satırıyla `ONKAYIT_mercekler.md` §1 çelişiyor — rol kartı düzeltmeleri ayrı iş.
- Pano (`sunum/yapilacaklar.html`) elle beslenmiş diziler taşıyor; betikle üretime geçmeli.
