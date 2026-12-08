# Okuma 2 şeması, tur 3 — `metin_tarihci` kartı

2026-12-08. Bu kart öneridir, karar içermez. Okunanlar: taslak 0.1, `KUYRUK_okuma2.md`, tur 2'nin altı kartı.
İlk okuma kayıtlarına bakılmadı. İstatistik hesaplanmadı. Örnekler sûre 37 dışından alındı; morph satırları `veri/morph.txt`'ten, metin ise `metin_taban.metin(s,a,"ana")`dan kopyalandı.

## 1. Bana sorulanlar
- **Kozmolog: tefsir tabanı dış kaynak sayılır mı?** Evet. `klasik_anlam` bir tefsire ya da lügate dayanıyorsa bu bir dış kaynaktır (Seviye 3). Ağ kapalı olduğu için dosyayı kullanıcı yükler.
  - Tek tefsir seçilmemeli. En az iki tür tanık önerilir: rivayet tefsiri (ör. Taberî) ve bir lügat (ör. Râgıb, *Müfredât*). Künyeler bellekten yazıldı.
  - Kaynak gelene kadar alan boş kalır ya da `bellekten_dogrulanmadi` etiketiyle yazılır. Kıraat planındaki `dogrulama` değer kümesi aynen kullanılabilir.
- **Korpus dilbilimci: imlâî kol ve dabt simetrisi.** Rasm izleri Kur'an'ın parmak izidir: U+06E5, U+0670, U+06DF ve ٱ. Ancak Kur'an'ı imlâya çeviren bir tablo depoda yok, Tanzil'in imlâî metni de yok. Yeni bir eşleme yazmak türev metin üretmek olur.
  - Öneri: Okuma 2 girdisi rasm + hareke olarak kalsın.
  - Simetri, kontrol turunda (md. 85j) kurulsun. Orada Kur'an'dan tohumlu bir örneklem kontrol metniyle **aynı biçimde** yeniden okunur: imlâî ve harekesiz. Ortak en düşük dabt düzeyi budur, çünkü kontrol metinlerinin harekesi eşit değildir.
  - Bu yeniden okuma Okuma 2 ile kontrol arasındaki biçim farkını da ölçer.
  - İmlâî Kur'an metni gerekirse Tanzil'in "simple" metni dış kaynak olarak alınır (Seviye 3).
- **Matematikçi: kıraat farkı olan tokenda lemma çapası.** Çapa her zaman Hafs tabanının lemmasıdır. Farklı okuyuşun lemması yalnız `kiraat_bayrak.json` kaydındaki `dilbilim_notu`nda durur, ikinci bir çapa açılmaz.
  - Örnek: 1:4 مَٰلِكِ → çapa مالِك. Farklı okuyuş مَلِكِ ise ayrı bir lemmadır (bellekten).

## 2. Ham morph ve opak `birim_no` uyumlu mu
İkisi birlikte uygulanabilir. Ancak üç sızıntı noktası var:
1. **Adres sütunu.** Morph satırı `2:5:1:1` ile başlar ve adresi doğrudan verir. Önerim: girdi betiği bu sütunu `<birim_id>:k:seg` ile değiştirsin, sûre ve ayet parçası atılsın. Geri kalan sütunlar (yüzey, POS, özellikler) aynen kalır.
2. **Sıralı numara.** Pilot tek sûreden oluşuyor. `B0001…` gibi bir sıra numarası ayet numarasının ta kendisidir. Tüm metinde de 6236'lık sıra numarası adresi hesaplatır. Önerim: kimlik tohumlu rastgele olsun (ör. 6 hex). Sıra bilgisini yalnız dosyadaki satır sırası taşısın.
3. **Morph yüzeyi ile ana kol arasındaki dabt farkı.** 2:5 örneğinde morph هُدًى yazıyor, ana kol هُدًۭى (U+06ED). Morph'ta vakıf işareti ve ۩ yok.
   - Bu bir adres sızıntısı değil, ama okuyucu iki metin görmüş olur.
   - Normalleştirme yapılmasın; fark manifestte "bilinen dabt farkı" olarak yazılsın.

**Çelişki:** taslak §5 sızıntı taramasında `POS:` / `LEM:` parmak izlerini yasaklıyor. Q-3 (a) seçilirse bu yasak ham morph girdisini düşürür.
- Önerim: yasak, betiğin ürettiği `morph_girdi` dosyası dışındaki her yerde geçerli olsun.
- Morph dosyasında yalnız adres deseni (`\d+:\d+:\d+`) taransın.

## 3. Bayrak değer kümesi ile plan §5 arasındaki fark
Plan §5 üç değer kullanıyor. Oradaki `belirsiz` iki durumu birleştiriyor: "liste tamamlanmadı" ve "yalnız tohum ya da bellek kaydı var". Tur 2 kartım bunları ayırdı. Plan dosyasına dokunmadan önerilen kapanış:
- **Bağlayıcı tanım:** dondurulan şemanın kod kitabı. Eşleme kod kitabına ve `sema/DEGISIKLIK.md`'ye yazılır:
  - plan "belirsiz (liste eksik)" → `bilinmiyor`
  - plan "belirsiz (tohum / bellek)" → `belirsiz`
  - `celiskili` kayıtlar, doğrulanmış kayıt yoksa → `belirsiz`
- Ayet bayrağı plandaki gibi saklanmaz, türetilir. Betik bunu `kiraat_bayrak.json`'dan üretir; kural ve SHA kayıtta durur (taslak §2 ilkesi).
- Yeni alan: sûre düzeyinde `kiraat_kapsam` (`tam` / `eksik`). `yok` değeri ancak `tam` ise yazılabilir. Analizde `bilinmiyor` asla `yok` ile birleştirilmez.
- Plan §7'deki "kör okuyucuya verilebilir" cümlesi Q-6 (a) ile çelişiyor. Q-6 sorulurken bu cümleye işaret edilsin. Plan, Evre 0 sahibinde kullanıcı onayıyla düzeltilir.

## 4. Taslağa somut düzeltmeler
1. §3 Metin satırı: `birim_no` tanımına "tohumlu rastgele, sırasız" eklensin. Bayrağın dört değerine 3. maddedeki eşleme ve `kiraat_kapsam` eklensin.
2. §2 soyağacı: `morph_sha` ve `morph_duzeltme_sha` her kayıtta zorunlu olsun; okuyucu ham morph görse bile. Manifeste `birim_id → adres` eşleme dosyasının SHA'sı eklensin; dosyanın kendisi eklenmesin.
3. §5 sızıntı taraması: 2. bölümdeki istisna yazılsın. Bir de bilinen sınır eklensin: tüm metinde besmele sûre sınırını ele verir. Bu gizlenemez, kayda geçer.
4. §7'ye bir satır: "kıraat farkı olan tokenda lemma çapası Hafs tabanıdır".
5. §3 Karşılaştırma satırı: `klasik_kaynak` ve `klasik_dogrulama` alanları eklensin (1. bölüm).
6. Q-17 yeniden yazılsın:
   - (a) Okuma 2 rasm + hareke; kontrol turunda Kur'an örneklemi kontrol metniyle aynı imlâî-harekesiz biçimde yeniden okunur
   - (b) yalnız rasm
   - (c) ortak imlâî kol şimdi kurulur (dış kaynak)
   - Eğilim (a).
7. Pilot girdisinin örnek satırı `kiraat_bayrak` ve `rasm_ozel` alanlarını hiç içermemeli. Bu iki alan okumadan sonra kuralla birleştirilir.

## Özet
- Tefsire ya da lügate dayanan `klasik_anlam` dış kaynaktır (Seviye 3). En az iki tür tanık önerilir; kaynak gelene kadar alan "bellekten, doğrulanmadı" etiketini taşır.
- Dabt simetrisi için öneri: Okuma 2 rasm + hareke kalır. Simetri kontrol turunda kurulur: Kur'an örneklemi kontrol metniyle aynı imlâî-harekesiz biçimde yeniden okunur. Q-17 buna göre yeniden yazılsın.
- Kıraat farkı olan tokenda lemma çapası Hafs tabanıdır; farklı okuyuş yalnız `dilbilim_notu`nda durur.
- Ham morph ile opak `birim_no` birlikte uygulanabilir. Morph adres sütunu `birim_id`ye çevrilmeli; `birim_no` sıralı değil, tohumlu rastgele olmalı (pilotta sıra numarası ayet numarasının kendisidir).
- Taslak §5'in `POS:` / `LEM:` yasağı Q-3 (a) ile çelişiyor; istisna gerekli.
- Bayrak eşlemesi: plandaki iki anlamlı `belirsiz` → `bilinmiyor` ya da `belirsiz`. Bu eşleme kod kitabında tanımlanır. Ek alan `kiraat_kapsam`; `bilinmiyor` hiçbir analizde `yok` sayılmaz.
