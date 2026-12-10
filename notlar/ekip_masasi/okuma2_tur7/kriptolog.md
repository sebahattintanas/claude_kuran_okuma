# Kriptolog — Okuma 2 tur 7: dış bağlam kolu (2026-12-10, Mercek Oturum 25)

Bu belge öneridir, bulgu değildir. Yeni ölçüm yapılmadı. Okunan dosyalar: `EKIP_MASASI.md` (tur 7), `OKUMA2_PLAN_taslak.md`, KARARLAR md. 71f, 84, 85, 92–105,
`KRIPTOLOG_ONERILERI.md`, tur 1 sentezi. `tablolar/nuzul.json` yalnız yapısı için açıldı (anahtarlar ve uyarı satırı); değerlerine dayanan bir hesap yapılmadı.

## 0. Bağlayıcı sınırlar (kartlar bunlara uyar)
- md. 71f + 85l: `nuzul.json` doğrulanmadı ("bellekten yazıldı"). Doğrulama kontrol korpusu aşamasında yapılacak. O zamana kadar nüzul sırasına dayalı model kurulmaz, Okuma 2'de nüzul alanı boş kalır.
- md. 84b + 97b: tanımların birincil kaynağı metnin kendisidir. Dış kaynak yalnız `dis_arac` / `dis_kaynak` etiketiyle girer ve aday üretir.
- md. 85e + 93: kör okuyucu dış bağlamı görmez. Önerdiğim üç kolun üçü de **sûre kilitlendikten sonra** çalışır ve ayrı dosyaya yazılır. Örnek, kozmik karşılaştırma kaydıdır (md. 99a): "karşılaştırma, eşleştirme değil".
- Kriptoloğun ana kaygısı **döngüsellik**. Siyer, esbâb-ı nüzûl ve nüzul sıralamalarının bir kısmı Kur'an'ın kendisinden türetildi. Bu kaynaklarla Kur'an arasında çıkan bir "eşleşme" anahtarı metnin içinden almış olabilir. Bu nedenle her kolda bir **bağımsızlık sınıfı** ve bir **sahte anahtar** kolu bulunur.

```
KART kriptolog-T7-1  (K-6; tur 7)
Fikir          : Zaman ekseni merkezli okuma. Okuma 2'nin merkezden bağımsız alanları (muhatap, hitap biçimi, anlatı kipi, aktör, uç) sûre
                 sırasına göre dizilir. Bu dizilim tek bir kronolojiye değil, birkaç kronolojiye ayrı ayrı bakılarak yapılır. Asıl soru şudur: bir alanın
                 "zamanla değişimi" hangi kronolojiye bağlı, ve kronolojinin kendisini kurarken kullanılan ölçütler bu değişimi açıklıyor mu?
Alan / kavram  : kriptanaliz, anahtar uzayı (sıralama = anahtar); dinler tarihi / Kur'an araştırmaları (Mısır mushafı tertibi, Nöldeke, Blachère, Sadeghi)
İşlemsel tanım : Sûre başına alan oranları kilitli Okuma 2 kayıtlarından alınır. Her alan için K kronolojide Spearman ρ(alan oranı, sıra) hesaplanır.
                 K ≥ 3 ve listeler metin_tarihci tarafından basılı kaynakla doğrulanmış olmalı (md. 71f şartı). Döngüsellik kolu: aynı ρ, sûre
                 uzunluğu ve ortalama ayet uzunluğu kısmi tutularak bir kez daha hesaplanır. Nöldeke tipi sıralamalar büyük ölçüde üsluba ve ayet uzunluğuna dayanır.
Kontrol        : (1) Allah merkezi: lafız yoğunluğunun kronolojiye göre eğimi. (2) Rastgele anahtar: aynı eğim, K-3 / H1-k2 havuz kuralıyla
                 (md. 71i–o) eşleşik rastgele lemmalar için hesaplanır. Lafız eğimi havuzun içinde kalıyorsa "zamana özgü" denmez.
Null model     : Dört sahte kronoloji: (a) tam sûre permütasyonu; (b) Mekkî / Medenî bloğunu koruyan permütasyon; (c) uzunluk tabakalı permütasyon
                 (her uzunluk beşte birliği kendi içinde karışır); (d) kronolojiler arası: gerçek sıralamalardan biri ötekilerin null'u yerine konur.
                 (b) ve (c) en önemlileridir. Etki (b)'de kayboluyorsa iki etiketlik bir fark vardır, sıra yoktur. (c)'de kayboluyorsa etki uzunluktan gelir.
Etiket         : aranırken bulundu (M-4 katalog adayı, TUR3 §1.4; okurken fark edilmiş bir örüntü yok)
Ne kanıtlamaz  : Nüzulün tarihsel sırasını kanıtlamaz. "Kur'an zamanla değişti" demez. Bir kronolojinin doğru olduğunu da göstermez. Uyum olumlu
                 çıksa bile kronoloji o alanın ölçütleriyle kurulmuş olabilir; döngüsellik kolu bu olasılığı ancak kısmen ayıklar. Kur'an içi.
Maliyet        : yeni betik (küçük) + dış kaynak (kronoloji listeleri, Seviye 3) + nüzul doğrulaması (md. 71f). En erken Evre 5'te, kontrol korpusuyla birlikte.
Çatal          : üç kol düşünüldü (tek kronoloji, çoklu kronoloji, stilometrik M-14); yalnız çoklu kronoloji önerildi.
```

```
KART kriptolog-T7-2  (K-7; tur 7; K-5'in dış genişlemesi)
Fikir          : Kıssa merkezli metinlerarası okuma. Her peygamber kıssası bir motif dizisine ayrılır. Dinler tarihçisi önceki metinlerin (Tevrat,
                 İncil, apokrif, midraş, Süryanî gelenek) motif listesini körlük altında, Okuma 2 kodlarını görmeden yazar. Kayıt, motif başına
                 ortak / yalnız Kur'an / yalnız dış kaynak / farklı biçimde ortak matrisidir.
Alan / kavram  : kriptanaliz, bilinen-düzmetin saldırısı (dış metin "düzmetin adayı"); karşılaştırmalı dinler tarihi, motif indeksi
İşlemsel tanım : Kur'an tarafı: Okuma 2 aktör + rol + pasaj alanları (md. 102 Q-11, ±3 ayet penceresi). Ad ve rol `aktor_tablosu.json` anahtarlarından
                 NFC ile alınır. Dış taraf: kaynak künyeli donmuş motif listesi (`dis_kaynak`). Eşleştirici iki ayrı listeyi görür ve
                 aktör adları maskelenir (X, Y). Ölçü 1: maske altında doğru kıssaya eşleme oranı. Ölçü 2: "yalnız Kur'an" motiflerinin oranı ve türü.
Kontrol        : (1) Allah merkezi: kıssa ağında (aktörler + lafız düğümü, ortak pasaj bağları) lafız düğümünün merkezliliği, eşleşik rastgele
                 lemmalarla kıyaslanır (K-3 kuralı). (2) Rastgele anahtar = SAHTE MOTİF LİSTESİ, iki biçimde: (a) aynı ayrıntı düzeyinde ilgisiz bir
                 anlatı geleneği (ör. Yunan ya da Mezopotamya anlatılarından bir liste; seçimi dinler tarihçisi önceden yapar); (b) gerçek motiflerin
                 kıssalar arasında karıştırılması (Mûsâ motifleri Yûsuf'a verilir). (a) "her anlatıda rüya, kardeş, yolculuk var" türü genel motif
                 eşleşmesinin taban oranını verir. (b) ise eşleşmenin kıssaya özgü olup olmadığını sınar.
Null model     : motif-kıssa etiket permütasyonu (kıssa başına motif sayısı korunur); maskeli eşleştirmede şans düzeyi 1/k (k = kıssa sayısı).
Etiket         : aranırken bulundu (K-5 ailesi; kullanıcının sorusuyla açıldı)
Ne kanıtlamaz  : Etkilenmeyi, iktibası, bağımsızlığı ya da vahyi kanıtlamaz. Bağımlılığın yönü bu ölçüden çıkmaz. Kıssaların tarihselliğini de göstermez.
                 Model okuyucu iki metni de eğitiminden tanıyor. Maskeli eşleme başarısı metinden değil, model belleğinden gelebilir; bu yüzden
                 `kaynagi_tanidi` beyanı zorunludur ve insan etiketleyici payı (md. 84c) ayrıca raporlanır. Kur'an'a özgülük iddiası kurmaz (md. 53d).
Maliyet        : orta. Aktör alanları Okuma 2'de zaten var. Yeni betik (ağ + permütasyon) gerekir. Motif listeleri dış kaynaktır (Seviye 3) ve yeni üye ister.
Çatal          : iki kol düşünüldü (yalnız ağ / ağ + metinlerarası). Antropolojik kategori merkezi (kurban, saflık, akrabalık) reddedildi, çünkü kategoriler
                 dış kuramdan gelir (md. 84b) ve sahte-kategori kontrolü tanımlanamaz.
```

```
KART kriptolog-T7-3  (K-8; tur 7)
Fikir          : Dış olay eşleşmesi (siyer / dünya tarihi), yalnız sahte olay listesiyle yan yana raporlanır. Ölçülen şey "kaç ayet bir olaya
                 uyuyor" değildir. Ölçülen, gerçek liste ile aynı ayrıntı düzeyindeki sahte liste arasındaki uyum farkıdır.
Alan / kavram  : kriptanaliz, "her metinde anlam bulunur" (Barnum / ELS dersi, md. 71e: rastgele dizide sözcük başına ≈127 eşleşme); siyer kaynak eleştirisi
İşlemsel tanım : Olay listesi okumadan önce donar. Her olaya bir bağımsızlık sınıfı verilir: A, Kur'an dışı çağdaş tanık (Bizans / Sâsânî kaynakları,
                 epigrafi; ör. 30:2–4 bağlamı); B, yalnız siyer / hadis; C, yalnız esbâb-ı nüzûl (Kur'an'dan türemiş olabilir). Birincil ölçü
                 yalnız A sınıfında hesaplanır; B ve C betimseldir. Eşleştirici kördür: gerçek ve sahte olaylar opak kimlikle karışık sunulur.
                 Ayet tarafında sûre adı ve numarası görünmez (md. 93a usulü).
Kontrol        : (1) Allah merkezi: eşleşen ayetlerde lafız yoğunluğu, eşleşmeyen ayetlere ve eşleşik rastgele lemmalara göre kıyaslanır.
                 (2) Rastgele anahtar = SAHTE OLAY LİSTESİ, üç biçimde: (a) aynı uzunluk ve ayrıntıda, başka çağ ve bölgeden olaylar (ör. 9. yy Abbâsî
                 ya da 6. yy Çin olayları); (b) gerçek olaylar, tarihleri karıştırılarak (zaman çizelgesi eşleşmesi için); (c) gerçek olay adları
                 korunur, ayrıntıları başka olaylardan gelir. Sahte listenin eşleşme oranı, "her listeden bir şey tutar" taban oranıdır.
Null model     : eşleşme farkı (gerçek − sahte) için olay etiketi permütasyonu. Zaman kolunda tarih permütasyonu yapılır ve K-6 doğrulanmadan kurulmaz.
Etiket         : aranırken bulundu
Ne kanıtlamaz  : Ayetin o olay için indiğini, olayın tarihselliğini ya da bir kehaneti kanıtlamaz. B ve C sınıfında yüksek uyum beklenir ve hiçbir
                 şey göstermez; döngüseldir. A sınıfında olay sayısı büyük olasılıkla küçük kalır (n < 30). O durumda ölçü "betimleme" etiketini alır
                 ve p verilmez (md. 101b bant kuralı).
Maliyet        : yüksek. Yeni betik + iki dış liste (gerçek ve sahte) + yeni üye + kör eşleştirici ajan (md. 96a/b yalıtımı). Okuma 2 kilitlendikten sonra yapılır.
Çatal          : coğrafya / yer adı merkezi ayrıca düşünüldü ve bu karta katıldı.
```

## Hangi uzman profili (kriptolog gözüyle sıralama)
1. **Dinler tarihçisi (karşılaştırmalı metin):** en çok sınanabilir yapıyı bu profil üretir. Dış metin donabilir ve kısmen bağımsızdır; sahte liste kontrolü (başka gelenek, karıştırılmış motif) doğal olarak kurulur. K-7'nin sahibi olur.
2. **Siyer uzmanı, kaynak eleştirmeni rolüyle:** anlatıcı olarak değil, A / B / C bağımsızlık sınıflayıcısı olarak katılmalı. Döngüselliği en çok bilen kişi odur. Ayrı üye yerine 1. profilin görev tanımına eklenebilir.
3. **Dünya tarihi:** dardır. Çağdaş tanıklı az sayıda olay vardır ve n küçüktür. Tek seferlik danışman yeterlidir (tıp uzmanı emsali, md. 58a).
4. **Antropolog:** en az sınanabilir profil. Kategorileri dış kuramdan gelir (md. 84b), sahte-kategori null'u yoktur. Ancak `dis_arac` aday üretici olarak, md. 97b şartıyla girebilir.
Önerim: tek yeni üye (dinler tarihçisi + siyer kaynak eleştirisi), Seviye 3. Nüzul gelenekleri zaten metin_tarihci'dedir.

## Öncelik
K-7 > K-6 > K-8. K-7 Okuma 2 alanlarından doğrudan beslenir ve sahte anahtarı en temiz olandır. K-6, md. 71f doğrulamasını bekler. K-8 en pahalısıdır ve büyük olasılıkla betimlemede kalır.
Üçü de **Okuma 2 kör kilidinden sonra** çalışır. Okuyucu paketine hiçbir dış bağlam girmez.
