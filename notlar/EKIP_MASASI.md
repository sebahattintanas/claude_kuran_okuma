# Ekip masası — uzmanlar arası çalışma kaydı

Uzmanlar birbirini doğrudan duymaz. Ortak çalışma bu dosya üzerinden yürür: yönetici bir **tur** açar, her uzman
kendi alanından kart yazar, sonraki turda başkalarının kartlarına yanıt verir. Yönetici turları kapatır ve
olgunlaşan kartları kullanıcıya karar için götürür.

Kartlar bulgu değildir. Kullanıcı onaylarsa kart, kendi ön-kaydıyla aday havuzuna girer (KARARLAR'a kullanıcının
sözüyle). Kriptolog kartlarının durumu ayrıca `notlar/KRIPTOLOG_ONERILERI.md`'de izlenir.

## Kart biçimi

```
KART <uzman>-<no>   (tur <n>)
Fikir          : bir cümle
Alan / kavram  : hangi disiplinin hangi kavramı
İşlemsel tanım : defterdeki hangi alanlar, hangi dosyalar, hangi sayım
Kontrol        : Allah merkezi ile karşılaştırma + rastgele / eşleşmiş kontrol
Null model     : permütasyon / karıştırma biçimi
Etiket         : okurken fark edildi / aranırken bulundu
Ne kanıtlamaz  : olumlu çıksa bile söylenemeyecek olan
Maliyet        : hazır alanlardan mı, yeni betik mi
Yanıtlar       : <uzman>: ...   (sonraki turlarda eklenir)
```

## Turlar

(henüz tur açılmadı)
