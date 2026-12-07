# KART anlatici-1 (Okuma 2 hazırlığı, tur 1)

Kaynaklar: `CLAUDE.md`, `.claude/agents/anlatici.md`, `notlar/ACILIS_OKUMA_SONRASI.md`, `notlar/OTURUM_2026-12-06_4_KAPANIS.md`,
`notlar/OTURUM_2026-12-07_KAPANIS.md`, `notlar/OTURUM_2026-12-07_2_KAPANIS.md`, `notlar/EKIP_MASASI.md`, `notlar/KARARLAR_okuma_sonu.md`
(baş), `notlar/TAM_OKUMA_SONU_LISTESI.md`, `notlar/okuma_protokolu.json`. Not: `notlar/anlati/` içinde önceki bir anlatı bulamadım
(rol kartındaki örnek dosya yok). Yani ilk okuma boyunca sade özet düzenli yazılmamış görünüyor. Bu kartın en önemli dersi bu.

## 1. Dersler (anlatım açısından)
- **Karar sayısı çok büyüdü.** md. 72'nin tek başına 21 alt maddesi var (72a–u). Bir karar sonradan başka bir kararla daraltıldı:
  72b'de seçilen bir kol, havuz 46'ya düşünce 72s ile betimlemeye alındı (`OTURUM_2026-12-07_2_KAPANIS.md`). Kullanıcı bir kararın
  sonucunu çoğu zaman ancak sonraki kararda görebildi.
- **Sorular teknik dille geldi.** Matematikçinin havuz kartı kullanıcıya "R4, DP tavanı 0,10, K ≥ 59" gibi seçeneklerle soruldu
  (`EKIP_MASASI.md`, matematikci-1 ek). Seçenekler doğru, ama sade bir "bu ne demek" satırı yoktu.
- **Paralel oturumlar karıştırdı.** İki oturum aynı anda md. 67 yazdı; biri 71'e kaydırıldı (`OTURUM_2026-12-07_2_KAPANIS.md`, Dersler).
- **İşe yarayanlar:** (1) Kapanış notlarının "Yeni oturum için" ve "Bekleyen" bölümleri. Süreklilik bunlarla kuruldu. (2)
  `TAM_OKUMA_SONU_LISTESI.md`: dağınık işleri tek dizinde toplayan dosya ("K1 TAMAM" gibi durum satırları). (3) md. 70'teki dil:
  "desteklenmedi ≠ örüntü yok". Kısa ve dürüst bir cümle. (4) Kullanıcının sözünün aynen yazılması (md. 4 açıklaması: "Bu esmaların
  gerçekleşmesi varlığın edimine bağlı…"). Burada gözlem ile test ayrı tutuldu.

## 2. Yeni okumada benim rolüm
- Her **sûre sonunda** (uzun sûrelerde her blokta) en fazla bir sayfalık sade özet yazmak: ne okuduk, ne bulduk, ne bulmadık, hangi
  adaylar kaydedildi ("okurken fark edildi" etiketiyle), hangi soru kullanıcıyı bekliyor.
- Kullanıcıya karar sorulmadan önce her kartın başına **iki satırlık sade özet** eklemek: "Bu seçim neyi değiştirir, neyi değiştirmez."
- Birlikte çalışacaklarım: **denetçi** (özetim kayıtla tutarlı mı, büyütme var mı), **web_tasarimci** (özetler ve sözlük iş panosuna
  bağlansın), **dilbilimci** (örnek ayet ve meal doğru mu), **matematikçi** (sayıyı sade anlatırken anlamı kaçmıyor mu).

## 3. Kayıt altına alınması gerekenler (kullanıcı açısından)
- **Karar + gerekçe + kullanıcının sözü:** her maddede "ne soruldu, hangi seçenek, kullanıcı ne dedi (aynen), sonra neyi etkiledi".
  Son alan yeni: bir karar sonradan daraltılırsa ilk maddeye "bkz. md. X" geri bağı yazılsın.
- **Bekleyen sorular listesi:** tek dosyada, en üstte en eski soru olacak şekilde.
- **Sözlük:** `notlar/anlati/sozluk.md`. Her terime bir satır sade karşılık yazılır: ön-kayıt, dondurma, null, keşif / bulaşmalı,
  Kur'an içi, payda / aile, κ, havuz, betimleme, kırılgan, lafız, esmâ, fâsıla vb.
- **Okuma 1 ile Okuma 2 farkı:** hangi ayette görüş değişti. Bu, kullanıcının "ne öğrendik" sorusunun asıl cevabı.

## 4. Usul önerileri
- Soru biçimi aynı kalsın: tek tek, örnek ayet (Arapça + meal), (a)/(b)/(c), yöneticinin eğilimi. Buna bir satır eklensin:
  "**Sade:** bu seçim neyi değiştirir?"
- Kota (tur başına ≤ 3 kart) korunsun. Bir kararın 5'ten fazla alt maddesi varsa önce "özet karar", ayrıntı sonra sorulsun.
- `sunum/yapilacaklar.html` panosunda her işin yanında üç durum olsun: bekliyor / kullanıcıda / bitti. Her sûre özetine bağlantı verilsin.
- Okuma oturumlarında paralel oturum açılmasın. Açılırsa madde numarası önceden ayrılsın.

## 5. Riskler ve ne yapılmamalı
- Sade özet yorum üretmesin. "Metin şunu gösteriyor" ile "şöyle yorumlanabilir" ayrı cümlelerde kalsın.
- Kör okuma seçilirse özetlerim körlüğü bozabilir. İkinci okuyucu ilk okumanın özetlerini, notlarını ve panoyu görmemeli. Benim
  özetlerim karşılaştırma bitene kadar kör okuyucuya kapalı kalsın.
- Sade dil, keşfi "bulgu" diye anlatmasın. Kontrol korpusu olmadan "Kur'an'a özgü" denmesin (md. 53d).
- Özet, kaydın yerine geçmesin. Kaynak her zaman KARARLAR ve kapanış notudur, özet onlara bağlantı verir.

## 6. İkinci okuma için amaç önerim
Eğilimim **(a) kör ikinci okuma + uyum**, yanında küçük bir **(b) kayıt denetimi**.
- Gerekçe (anlatım açısından): ilk okumanın gözlemleri tek okuyucunun gözlemleri. "Başka biri aynı ayette aynı şeyi görüyor mu?"
  sorusu kullanıcının en kolay anlayacağı ölçüdür. Uyum oranı sade dille anlatılabilir ("10 ayetin 8'inde aynı etiket").
- (b) ayrı bir okuma değil. Okuma 2 başlamadan önce kayıtlarda kalan açıklar kapatılmalı (ör. YAPILACAKLAR'daki 4 BOZUK borç).
- (c) düzeltilmiş tabanla yeni sürüm, metin tabanı ve kontrol korpusu kararlarına bağlı (md. 53d, md. 71f). O kararlar çıkmadan
  amaç olarak erken.
- Sınır: aynı model ailesinden iki ajanın uyumu yüksek çıkabilir (`ACILIS_OKUMA_SONRASI.md`, Usul). Bunu anlatıda her seferinde yazarım.

## 7. Kullanıcıya sorular
1. Her sûre sonunda bir sayfalık sade özet ister misiniz, yoksa yalnız oturum sonunda mı? (a) sûre sonu · (b) oturum sonu · (c) istemem.
   Eğilimim (a), kısa sûreler birleştirilerek.
2. Karar kartlarına "Sade: bu seçim neyi değiştirir?" satırı eklensin mi? (a) evet, her kartta · (b) yalnız teknik kartlarda · (c) hayır.
   Eğilimim (a).
