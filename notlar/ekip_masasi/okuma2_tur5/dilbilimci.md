# Dilbilimci: Tur 5, Y-2 (konkordansın teslimi)

2026-12-08. Soru: Q-9 (a) seçilirse konkordans ne zaman, hangi biçimde, hangi lemmalar için teslim edilir? Sûre 37 örneği yok, istatistik yok.

## 1. Zaman: ikinci paket, sûre sonunda
Konkordans 8. dosya olarak verilmez; ilk pakette yer alırsa uzak bağlantılar okurken kurulur ve Q-9 fiilen (b)'ye döner. Sıra şöyle:
1. Okuyucu sûrenin bütün kayıtlarını bitirir ve kilitler (SHA).
2. Paket 2'den **önce** `uzak_hafiza.jsonl` yazılır: okuyucunun hafızadan önerdiği uzak bağlantılar. Bu da SHA ile mühürlenir. Bu adım atlanırsa `bulus: hafiza` ile `konkordans` birbirinden ayrılamaz.
3. Paket 2 teslim edilir. Kendi izin listesi, `manifest2.json` dosyası ve SHA'sı vardır. Paket 1'deki K-1 listesi "kesin 7 dosya" olarak kalır.

## 2. Hangi lemmalar
- Tüm envanter: hayır. Hem kodlanamaz hem en geniş sızıntı yoludur.
- Okuyucunun kendi `tanimlanan` lemmaları: hayır. İki okuyucu farklı evren görür, uzak kenarlarda κ / α kurulamaz.
- **Eğilimim:** Okumadan önce betikle donan küme. Pilotta B3 kalıp tetiği almış içerik lemmaları. Bu küme okuyucudan bağımsızdır ve iki okuyucuya aynı paket gider. Bir lemma için bütün geçişler verilir, hiçbiri seçilip çıkarılmaz. Geçiş sayısı üst sınırı aşan lemma, gerekçesi yazılarak `konkordans_disi` işaretlenir; örneklem çekilmez. Sınırı matematikçi belirler.

## 3. Biçim: opak kimlik
- Her satırda şunlar bulunur: `uzak_id` (paket 1'deki `birim_no`'dan ayrı bir tohumla üretilir), lemma (NFC), segment sırası, **yalnız o ayetin** Arapça metni (NFC).
- Satırlarda komşu ayet, meal ya da sûre kimliği bulunmaz. Opak bir sûre grup kimliği de verilmez.
- Satırların sırası tohumla karıştırılır. Mushaf sırası, pilotun bu sıradaki yerini ele verir.
- Pilot içindeki geçişler pakete girmez; okuyucu onları zaten paket 1'de görmüştür.
- `uzak_id` ile gerçek adres arasındaki eşleme yalnız yöneticide durur. Paket 1'deki yasak desenler ve enjeksiyon testi paket 2'ye de uygulanır.

## 4. Tanıma riski
Konkordans, bilinen ayetleri (ünlü ayetler, mukattaa harfleri) okuyucunun önüne koyar ve böylece Kur'an'ın tanınmasını kolaylaştırır. Bu riski kaldıramıyoruz, yalnız ölçebiliyoruz. Bunun için her satıra `kaynagi_tanidi` alanı eklenir ve paket 2 kayıtları paket 1 kayıtlarını değiştiremez.

## 5. Q-9 açıklama eki
(a) "Sûre sonunda ikinci paket. Paketten önce hafızadan önerilen bağlantılar mühürlenir. Lemma kümesi okumadan önce betikle donar. Bütün geçişler opak kimlikle, karışık sırayla ve tek ayet bağlamıyla verilir. Pilot içindeki geçişler pakete girmez." Paket 2 bir körlük öğesi taşıdığı için seviyeden emin değilim. Kurala göre Seviye 3'e çıkmasını öneririm.

**Özet:** Konkordans sûre sonunda ikinci paket (kendi manifesti) olarak gelir; hafızadan önerilen bağlantılar ondan önce mühürlenir. Lemma kümesi okuyucudan bağımsızdır (B3 tetikli pilot lemmaları), geçişler opak `uzak_id` ile, karışık sırayla, tek ayet ve sûre kimliği olmadan verilir.
