# Okuma 2 hazırlığı, tur 1 — `metin_tarihci` kartı

2026-12-07. Bu kart öneridir, karar içermez. Kur'an üzerinde istatistik hesaplanmadı. Yalnız şunlara bakıldı: meta alanları, 23:85/87/89'un dizgisi (`veri/` ve Tanzil 1.1) ve dosya listeleri.

## 1. Dersler (ilk okumadan)
- **İyi giden:** morph katmanı sağlam çıktı. 25 eksik harfin hepsi morph'ta doğru. Lemma ve kök ölçüleri md. 83 hatasından etkilenmedi (`KMT2_metin_tarihci_degerlendirme.md` §1.4). Düzeltmenin `veri/` dosyasına değil üst katmana yazılması (`morph_duzeltme.json` emsali) işe yaradı.
- **Türetilmiş alanların üreticisi yok.** `ar_saf`, `harf`, `mora`, `fHz`, `ebced`, `mod19` alanlarını üreten betikler depoda bulunmuyor. md. 83 hatası aylarca görünmedi: besmele ayıklanırken 13 ilk ayette 25 harf ve işaretler silinmişti (md. 83; `KMT2_tanzil_karsilastirma.md`). Meta yalnız `kaynak: alquran.cloud quran-uthmani, tarih 2026-05-11` diyor. Tanzil sürümü yok, SHA yok, rivayet yazılı değil.
- **Bellek kaynakla karıştı (sistematik).** YAPILACAKLAR'daki P0 (aday 487) "yaygın Hafs baskılarında 23:87/89 ٱللَّهُ (merfû)" diyor. Bugün Tanzil 1.1'e baktım: 23:85, 23:87 ve 23:89'un üçü de سَيَقُولُونَ لِلَّهِ. `ar_saf` ve morph da aynı. Yani araç doğruydu. Merfû okuyuş, bilgime göre Ebû Amr ile Ya'kûb'un kıraatidir ve Basra mushafındaki rasm farkına bağlıdır (bellekten, **doğrulanmadı**). TAM_OKUMA_SONU_LISTESI'ndeki "Kaynak soruları" maddesi kapanmaya aday. Ders şu: "yaygın baskı şöyle der" cümlesi, dijital tanıkla karşılaştırılmadan kayda geçmemeli.
- **`nuzul.json` bellekten yazıldı.** İçinde "DOĞRULANMADI" uyarısı var, yine de `defter_semasi_v3` her ayete `nuz` alanı yazdı. Doğrulanmamış bir sıra okuma defterine sızdı.
- **`harf_sayilan_kodnoktalari.json` künyesiz.** 21 kod noktalık çıplak bir liste. Sayılan mı, atılan mı, hangi resm kuralına göre, belli değil. `toplam_harf` (346.431) ile Aile 3 rasm-2 (322.581) farklı tanımlar, ama bu fark hiçbir yerde açıklanmıyor.
- **Ağ ve kaynak erişimi geç sınandı** (md. 80–82). KFGQPC resmî dosyası hâlâ yok. Taban yalnız tek bir dış tanıkla (Tanzil 1.1) karşılaştırılabildi.

## 2. Yeni okumada rolüm
- **Okumadan önce:** tabanı kurar ve dondururum (§4).
- **Okuma sırasında**, ayet başına yalnız metin katmanı:
  - kıraat farkı var mı (bayrak);
  - rasm özelliği: ۟ / ۠ ile işaretli okunmayan harf, küçük harfler, maktû'/mevsûl, bölgesel mushaf farkı;
  - mushaflar arası sayım farkı (âdd ihtilafı);
  - nüzul bilgisi (çoklu kol, gelenek etiketiyle).
  Yorum yapmam.
- **Teslim:**
  - dilbilimciye: i'râbı ya da kökü kıraate göre değişen kelimeler;
  - matematikçiye: kıraat ve nüzul kollarını duyarlılık kolu olarak;
  - denetçiye: taban SHA'ları;
  - korpus dilbilimciye: aynı taban künyesi (md. 53d).
- **Birlikte çalışacaklarım:** dilbilimci (kıraat × i'râb), denetçi (taban dondurma), kriptolog (harf akışı ve Aile 3).

## 3. Kayıt altına alınması gerekenler
**Taban künyesi (tek dosya, zorunlu, donmuş):**
- `kaynak` ("Tanzil Uthmani"), `surum` ("1.1"), `rivayet` ("Hafs 'an Âsım"), `mushaf` ("Medine/KFGQPC rasm+dabt"), `sayim` ("Kûfe 6236");
- `ham_sha256`, `turev_sha256` (ar, ar_saf, rasm-2, iskelet);
- `uretim_betigi` (yol + SHA; **depoda olmak zorunlu**), `duzeltme_katmani` (`metin_duzeltme.json` SHA), `indirme_tarihi`, `lisans`.

**Ayet kaydı (yeni alanlar):**
| alan | tür | örnek |
|---|---|---|
| `metin_sha` | str | ayet dizgisinin SHA öneki |
| `kiraat_bayrak` | enum yok/var/belirsiz | 23:87 → var |
| `kiraat_not` | str | "Hafs لِلَّهِ; Ebû Amr, Ya'kûb ٱللَّهُ (doğrulanmadı)" |
| `kiraat_kaynak` | str | "en-Neşr, Mü'minûn fersu" |
| `rasm_ozel` | liste | ["elif-i fârika", "maktû'"] |
| `add_farki` | bool + not | ayet sınırı başka sayımda farklı |
| `nuzul` | {gelenek: değer} | {"kahire1924": "M", "noldeke": "M3"} |
| `kaynak_durumu` | enum | doğrulandı / bellekten / tek tanık |

Zorunlu alanlar: `metin_sha`, `kiraat_bayrak`, `kaynak_durumu`. Nüzul alanı, tablolar doğrulanana kadar boş kalır.

## 4. Usul önerileri
- **Okumadan ÖNCE yapılacak metin işleri (sırayla):**
  1. md. 83 uygulaması ve yeni taban parmağı.
  2. Üretici betiklerin yeniden yazılıp depoya konması; eski alanlar yeniden üretilip SHA ile karşılaştırılır.
  3. `harf_sayilan_kodnoktalari.json` için künye.
  4. Kıraat farkı listesi: "Hafs dışı okuyuş" yerleri, kaynağı en-Neşr fersu. Dış kaynak gerektirir, bu yüzden Seviye 3.
  5. Nüzul paralel tabloları (1924 Kahire listesi, Nöldeke–Schwally, Blachère, ayrıca Ya'kûbî/İbnü'n-Nedîm rivayet listeleri), her biri basılı kaynaktan ve sayfa numarasıyla. O zamana kadar nüzul alanı boş kalır.
- **Okuma sırası:** mushaf sırası ana. Nüzul sırası tek gelenekle **yapılmamalı**. Sıraya dayanan her ölçü bütün kolları taşır.
- **Körlük:** kör okuyanlar metni yalnız tabandan görmeli. Kıraat bayrağı ilk okumanın kaydı sayılmaz, çünkü metin katmanıdır. Bu yüzden kör okuyuculara verilebilir.
- **Denetim:** taban SHA'sı her oturum başında betikle doğrulanır, önekler betikle yazılır (md. 73a dersi).
- **Seviye:** taban, kıraat kolu ve nüzul kolu seçimi Seviye 3'tür. Kayıt alanlarının doldurulması uzman işidir.
- **Ölçüm ile yorumun ayrılması:** kıraat ve nüzul bilgisi "önceki bilgi" olarak kaydedilir, bulgu olarak kaydedilmez.

## 5. Riskler ve ne yapılmamalı
- Doğrulanmamış `nuzul.json` hiçbir ölçüye girmemeli. Tek bir nüzul sırası "standart" diye seçilmemeli.
- "Hafs baskılarında şöyle" gibi bellekten gelen bir hüküm, bir tanıkla karşılaştırılmadan P0 açmamalı (bkz. 23:87).
- Üçüncü taraf kopyalar (GitHub KFGQPC) ana tabana alınmamalı (md. 81).
- Tabanı okuma ortasında değiştirmek tehlikeli. Değişirse yeni sürüm numarası verilir ve eski kol korunur.
- Bilinen araç açığı, metin örüntüsü kanıtı sayılmamalı. md. 83 öncesi harf akışında ilk ayetler artık "bozuk kol" durumunda.

## 6. İkinci okuma için amaç önerim
**Eğilim: (c) + (b), sonra (a).**
- Önce düzeltilmiş ve künyelenmiş tabanla yeni bir sürüm (c) çıkar.
- Bu tabanla ilk okumanın kayıt denetimi (b) yapılır: hangi kayıtlar `ar_saf`/`harf`/`mora`/`nuz` alanlarına dayanıyor, md. 83'ten ve doğrulanmamış nüzulden hangileri etkilendi.
- Ardından kör ikinci okuma (a) gelir.

Gerekçe: kör okuma bozuk bir taban üzerinde yapılırsa, uyum ölçüsü taban hatasını iki kez kopyalar. Metin katmanındaki yeni alanlar (kıraat, rasm, nüzul) da ancak (c)'den sonra doldurulabilir.

## 7. Kullanıcıya sorular
1. Kıraat farkı listesi ve nüzul tabloları için basılı ya da dijital kaynak (en-Neşr, 1924 Kahire mushafı künyesi, Nöldeke–Schwally) indirilsin ya da yüklensin mi (Seviye 3, dış kaynak)? Yoksa bu alanlar ikinci okumada "boş, doğrulanmadı" olarak mı kalsın?
2. 23:87/89 için açılan P0, Tanzil 1.1 tanıklığıyla "araç doğru, bellek hatası" olarak kapatılsın mı, yoksa ikinci bir tanık mı beklensin?
