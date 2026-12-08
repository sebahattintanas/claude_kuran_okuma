# Denetçi: taslak 0.4 + kuyruk (Q-1…Q-30) son kontrolü. **Taslak 1.0'a hazır (kararlar beklenir); koşul: aşağıdaki A-1 düzeltilmeden Q-3 ve Q-25 sorulmaz**
2026-12-08, e5e5f67. Salt okur. `turkce_denetim` 0. `anahtar_denetim` taban diff'i 177 satır; `>` tarafında yalnız sayaç satırı var; fark tabandan sonra gelen dosyalardan (Evre 0 birleştirmesi, `kiraat/pilot37/`). Taban yenilenmesi hâlâ açık (Seviye 1).

## (1) Önceki bulgular
| Bulgu | Durum |
|---|---|
| Y-1 | kapandı (§5 `ondolgu.jsonl`, Q-27 üç varyant) |
| Y-2 | kapandı (paket 2; lemma kümesi Q-9 (a1)/(a2)) |
| Y-3 | kısmen: `kacirilan` izin listesi yok (§11-2); meal 0/1/2 yargıcı da kör rol, 7 rolde yok (B-1) |
| K-1 kalıntısı, K-2 / Q-15, C-2 / Q-4, satır 28, Q-5 düşmeleri, Q-21 / Q-27 "Tur 4", Q-26 seviyesi, Q-22 tek kart, 84b → Q-30, 85e notu | kapandı |
| C-3 | kapandı (gerekçe etiketli) |
| C-4 | açık (özet Q'lardan sonra; kabul) |
| C-7 | kısmen (B-2) |
| Kozmolog yanıtı, anahtar tabanı | açık |

## (2) Uzlaştırmalar
- **ondolgu şeması (KR5 / DN5):** makul ve etiketli. Bir eksiği var: `degistir` = `ret` + `el_ek` eşlemesinde hangi adayın yerine yazıldığı kaybolur. Bunun için ayrı bir `yerine_aday_id` alanı açılmalı; `aday_id` null kalır, onay / el-ek ayrımı bozulmaz.
- **Q-27 (a) içinde "KR5 ya da DN5":** kullanıcı (a)'yı seçince `katman` kümesi belli olmuyor. Seçenek (a1) {uc_k1, k_tetik} ve (a2) {+kalip, vakif} diye ikiye bölünmeli. Eğilim KR3 §4.6'ya atfedilebilir, "yönetici önerisi" olarak yazılması gerekmez.
- **`uzak_id`:** makul ve etiketli.
- **NFC kuralı:** etiketli, ama B-2'ye bakın.
- **Q-27 gerekçesi:** makul ve etiketli.
- **Q-29:** seçenekler etiketli. (b), K bulgusunu kapatmıyor (kartın kendi "Sade" satırı bunu söylüyor). Bunu seçenek metni de söylemeli. (a)'ya bir doğrulama adımı eklenmeli: ortamın gerçekten belleksiz ve projesiz olduğu, kör ajana bağlamındaki proje bilgisi sorularak koşudan önce sınanmalı.
- **Q-30 (b):** "onaylanan kayıt `metin_ici` sayılır" ifadesi, C-8'in görünür kılmak istediği kaynağı siler. Düzeltme: `dis_arac` etiketi kalır, okuyucu onayı ayrı alanda tutulur.

## (3) md. 89a
- **A-1 (K, kayıt):** §11-8 "246 kesin `morph_duzeltme`'ye **işlendi**" diyor ve görev metni de bunu varsayıyor. Kanıt bunu desteklemiyor: `tablolar/morph_duzeltme.json` hâlâ 30 kayıt içeriyor ve son değişikliği baafb9b'de. 868f56a yalnız KARARLAR'ı değiştirdi. Düzeltme: "karar alındı, uygulama bekliyor".
- **Q-3:** uygulama yapılınca (b) ve (c) 246 cevabı okuyucuya verir ve altın küme ölçülemez. Bu yalnız §11-8'de "yönetici gözlemi" olarak duruyor, Q-3 kartına girmeli.
- **Q-3 eğilimi ("tek yol"):** 37'de yalnız 6 `kesin` pozitif var (968: 1, 1038: 5). §4 kuralına göre pilot sonucu kesin olarak "kestirilemedi" olur ve tahmin yalnız tüm metinde yapılabilir. Kart bunu söylemeli.
- **Q-25:** "hata çıkarsa altın düzeltilir" ifadesi, 89a uygulandıktan sonra yeni bir Seviye 3 `morph_duzeltme` değişikliği demektir. Q-25 ya 89a uygulamasından önce koşulmalı ya da kart bunu söylemeli. 9 tartışmalı vaka sonradan karara bağlanırsa altın küme değişir. Altın küme sürümü (SHA) okumadan önce donmalı.

## (4) Yeni çelişkiler
- **B-1:** MA4 §1 "meal yargıcı kör olur" diyor, ama yargıç yalıtım listesinde (§5 Y-3, §8 "7 rol") yok.
- **B-2:** `veri/morph.txt`'teki 104.602 `LEM:` değerinin 8.595'i NFC değil. `morph_opak` "aynen" taşındığı için temiz pakette NFD Arapça bulunur, enjeksiyon türü "NFD Arapça ad" yanlış alarm verir ve "yanlış alarm 0" ölçütü çöker. Düzeltme: NFD taraması `LEM:` sütunu dışında yapılır ve enjeksiyon da yalnız orada yapılır. Ya da `LEM:` NFC'lenir ve bu manifestte "bilinen fark" olarak yazılır.
- **B-3:** Q-18 hâlâ "7 dosyalık izin listesi" diyor; "+ Q-27 `ondolgu`, + paket 2" olmalı.
- **B-4:** Q-27 için Q-26'nın kararı yetmez, sonucu gerekir. Sonuç için Q-29 ortamında bir koşu yapılması gerekir. Sabah sırasında Q-27, Q-26'dan hemen sonra geliyor; bu bağımlılık zinciri kartta yazılmalı.

## (5) Hüküm
**Taslak 1.0'a hazır (kararlar beklenir).** Yeni uzman turu gerekmiyor.

1.0 için karar beklemeyen işler:
1. A-1 kayıt düzeltmesi
2. Q-3 ve Q-25 notları (3)
3. Q-27 (a1)/(a2)
4. `yerine_aday_id`
5. B-1: yargıcın izin listesi: Arapça metin + kaynak etiketsiz iki meal + 0/1/2 ölçütü
6. `kacirilan` ajanının izin listesi: karışık örneklemin opak `metin.jsonl` satırları + donmuş sınıf ölçütü; morph ve tetik listesi yok, kanarya var
7. B-2, B-3, B-4
8. Q-29 ve Q-30 metinleri
9. Anahtar tabanı ve kozmolog yanıtı
