<!-- Temsilcinin araçları salt okur; kartı yönetici, temsilcinin son yanıtından aynen dosyaya koydu (2026-12-07). -->
KART temsilci-1   (Okuma 2 hazırlığı, tur 1)

## 1. Dersler (onay akışı açısından)
- Soru yükü çok yüksek: md. 56–83 arası iki günde kullanıcıya 100'ü aşkın alt karar soruldu (elle sayım, yaklaşık); md. 66 a–z, md. 72 a–u. Ön-kayıtlardaki teknik tamamlamalar fiilen Seviye 2 toplu onayla geçti (md. 66j, q, r, u, z; 72r, t); toplu onay işe yaradı.
- Kısa yanıtlar belirsiz kaldı: "E" yanıtı yeniden soruldu (md. 27(13) → 28a); bazı okumalar kullanıcıya gösterilmeden kesin karar gibi yazıldı (md. 28e → 29a, md. 30 K3, md. 31b).
- Seviye etiketi geç geldi: md. 68'den sonra düzenli; md. 72q ve md. 78 Seviye 3 olarak doğru geçti.
- Seviye 1 yetkisi neredeyse hiç kullanılmadı: tek kullanım md. 59 (3 onay, 2 yükseltme). md. 73a SHA yazım düzeltmesi kullanıcı kararına (md. 76) bağlandı; md. 79a ve 81a yönetici kaydı; `anahtar_denetim` tabanı üç kapanışta bekliyor.

## 2. Yeni okumada rolüm
- Gece (gözetimsiz) onaylayabileceklerim (uzman önerisi + denetçi GEÇER + itiraz yok şartıyla): okuma kaydının biçim denetimi ve SHA'sı; gece özeti; denenen yollar satırı; yeni gözlemin "aday — bekliyor" kaydı (kabul değil); salt okur denetim koşusu; diff ile doğrulanmış yazım düzeltmesi.
- Sabaha bekletilecekler: Seviye 2 (meal / gloss / kök / lemma farkı; aday numarası, set adı; kart onayı) ve Seviye 3 (tanıma dokunan uyuşmazlık çözümü, körlüğü etkileyen her iş, dondurma, koşu, sapma, dış kaynak, `morph_duzeltme.json`, metin tabanı).
- Gece verilen her onay "geçici": sabah ilk iş listelenir, kullanıcı tek sözle geri alabilir.

## 3. Kayıt altına alınması gerekenler
- Her öneri / karar satırında: `seviye`, `kim sınıfladı`, `denetçi hükmü`, `itiraz: yok / var (kim)`.
- Kullanıcı kararlarında seçeneklerin tam metni ile kullanıcının aynen sözü yan yana (md. 27(13) dersi).
- Tek bekleyen karar kuyruğu (ör. `notlar/KUYRUK_okuma2.md`): no, seviye, kaynak (okuyucu / ayet), açılış zamanı, toplu / tek tek, kota dışı kaldıysa "bekliyor" + çatal sayımına eklendi.
- Yükseltilen işler gerekçesiyle ayrı listede (hangi şart eksikti?).

## 4. Usul önerileri (seviye tablosu)
| İş | Seviye |
|---|---|
| Okuma kaydı satırı (şemaya uygun, meal / gloss değiştirmeyen) | 1 (kayda alma) |
| Okuma kaydında meal / gloss / kök farkı | 2 |
| Okuyucular arası uyuşmazlık: yalnız kayıt ve κ hesabı | 1 |
| Uyuşmazlığın çözümü | 2 (toplu olabilir) |
| Uyuşmazlık donmuş bir tanıma ya da ön-kayda dokunuyorsa | 3 |
| Yeni aday: "bekliyor" kaydı | 1 |
| Yeni aday: havuza giriş, numara, set adı | 2 |
| Kör okuyucuya ilk okuma kayıtlarının açılması | 3 (usul, körlük) |
Kota: tur başına 3 kart kalsın. Gece: 0 gerçek koşu, 0 dondurma; gece üretilenlerin hepsi kuyruğa; sabah en fazla 3 kart ya da 1 toplu Seviye 2 paketi; aynı ayet / tanım üzerindeki uyuşmazlıklar tek kartta. Kota sayısını yalnız kullanıcı değiştirir.

## 5. Riskler ve ne yapılmamalı
- Gece "itiraz yok" şartı boş geçebilir: gece en az iki uzman kaydı görsün; denetçi aynı zincirdeyse bağımsızlık notu.
- Gece `main`'e ve KARARLAR'a yazılmasın (paralel yazım md. 71 kaydırmasına yol açtı); ayrı dal / kuyruk dosyası, sabah birleştirme.
- Temsilci okuma içeriğine (meal, yorum, aday kabulü) dair hiçbir şeyi onaylamamalı.
- Gece okumada test / ölçüm koşulmamalı; gözlem yalnız aday, "okurken fark edildi".
- Kısa sabah yanıtları ("a", "1") seçenek metni olmadan kayda geçmemeli.

## 6. İkinci okuma için amaç önerim
(d) Sıralı: önce (b) kısa kayıt denetimi (çoğu Seviye 1 ve toplu Seviye 2; md. 83 uygulaması da bu evrede), sonra pilot blokta (a) kör ikinci okuma ve uyum. Gerekçe: (a) doğrudan başlarsa uyuşmazlık sayısı bilinmez, Seviye 2 yükü kotayı ilk gece aşabilir; pilot kuyruğun gerçek boyunu ölçer. Bu bir onay akışı görüşüdür; içerik amacı uzmanların ve kullanıcının kararıdır.

## 7. Kullanıcıya sorular
1. Gece çalışmasında temsilci Seviye 1 onayı versin mi (sabah geri alınabilir, "geçici") yoksa gece yalnız "bekliyor" kaydı mı tutulsun? (Seviye 3, usul)
2. Okuyucular arası uyuşmazlıklar size nasıl gelsin: (a) tek tek · (b) toplu paket, yalnız meal / kök farkları tek tek · (c) yalnız κ eşiğinin altındaki bloklar.
