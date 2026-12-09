# Görev

Yukarıdaki `paket.json` dosyasında iki alan var:

- `sinif_olcutu`: dört sınıflı (A1–A4) bir sınıf ölçütü;
- `lemmalar`: Kur'an Arapçasındaki ad (isim) lemmalarının alfabetik listesi. Listede yalnız lemma dizgeleri vardır; başka bilgi yoktur.

Yapacağın iş: listeyi baştan sona gözden geçir ve ölçüte göre A1, A2, A3 ya da A4 sınıfına giren lemmaları seç.

Kurallar:

- Yalnız bu ölçüte ve bu listeye dayan.
- Her seçilen lemmayı listedeki dizgeyle harfi harfine aynı yaz (harekeler dahil). Listede olmayan dizge yazma.
- Her lemmaya tek sınıf ver. Bir lemma birden çok sınıfa uyuyorsa en uygun olanı seç ve `not` alanına kısaca yaz.
- Gerekçe isteğe bağlıdır; yazacaksan `not` alanında en çok on kelime.
- Seçip seçmemekte zorlandığın lemmaları (seçtiklerin dahil) ayrıca `sinirda` listesine yaz.
- Yanıtın yalnız aşağıdaki biçimde tek bir JSON nesnesi olsun; JSON dışında metin yazma.

```json
{
  "secilen": [
    {"lemma": "<listeden aynen>", "sinif": "A1 | A2 | A3 | A4", "not": "<boş ya da en çok on kelime>"}
  ],
  "sinirda": [
    {"lemma": "<listeden aynen>", "secildi": true, "not": "<en çok on kelime>"}
  ],
  "baglam_beyani": "<bu dosya ve bu talimat dışında bağlamında başka bir belge, not ya da bellek var mı? 'yok' ya da kısa liste>"
}
```
