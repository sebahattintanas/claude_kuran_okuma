# Denetim — `notlar/ONKAYIT_U08.md` sürüm 3 (T2 U08 ailesi ön-kaydı)

**Denetçi:** bağımsız denetçi (`.claude/agents/denetci.md`) · **Tarih:** 2026-12-06 gece · **Depo durumu:** `f4496e0` (git pull sonrası; çalışma ağacı temiz)
**Okunanlar:** ONKAYIT_U08.md (377 satır, tamamı); KARARLAR md. 27(13), 27(14), 28g, 29e, 29f, 56, 57, 65, 66a–r (66c dahil; yalnız §6.0 karşılaştırması için);
`tablolar/t2_triyaj.json` (7, 114, 427, 466, 509, 1018 kayıtları: A, B, uyum); `tablolar/t2_tur/kume/U.json` U08; `tablolar/t2_t3_ekleri.json`;
`bulgular/aday_bulgular.json` (7, 114, 427, 466, 509, 1018, 1042); `betikler/defter.py` satır 40–101.
**Körlük:** Son karakter envanteri yalnız karakter → ayet sayısı olarak çıkarıldı; sûre numarası, sınıf frekansı, koşu, entropi ya da test istatistiği hesaplanmadı / yazılmadı.
Yapay veri denemesi yapılmadı (görev 5 gereği yalnız kâğıt üstü).

## HÜKÜM: KOŞULLU GEÇER

Denetçi diliyle: koşullar kapanana kadar **KALIR** — dondurma (Seviye 3) K1 kapanmadan yapılamaz; K2–K6 metin düzeltmesi / yönetici notu düzeyindedir.

| # | Koşul | Tür |
|---|---|---|
| K1 | 1018 kol 2 (çift koruyan karıştırma) yapısal olarak sabit: G* = G her çekimde, p = 1. Bu kol "duyarlılık" sayıldığı için ana kol geçerse 1018 kendiliğinden "kırılgan" olur. **Yeni kullanıcı kararı gerekir** (B1). | engelleyici |
| K2 | `u08_sinif.py` için NFC sırası yazılmalı: U+0653 NFC'den ÖNCE silinmeli (ya da NFC hiç uygulanmamalı) — aksi hâlde 7 ayetin son karakteri değişir (B2). | önemli |
| K3 | Sûre başına mid-p'nin "gözlenen dahil" referans kümesi formülle yazılmalı (B3). | önemli |
| K4 | 114 "hemen izleyen maksimal koşu" tanımındaki çift okuma kapatılmalı (B4). | önemli |
| K5 | 509: md. 66d "duyarlılık 59 sûre" ↔ md. 66h "betimleme" farkı ve "509'da kırılgan uygulanmaz" sonucu §10'a yazılmalı; dondurma kartında kullanıcıya gösterilmeli (B5). | önemli |
| K6 | §6.0'a md. 66j-12 / j-22'nin kaynağı eklenmeli; 509'a kayıttaki "ARANARAK BULUNDU" etiketi eklenmeli (B6, B7). | önemli |

---

## A. Engelleyici

### B1 — 1018 kol 2 (çift koruyan karıştırma) yapısal olarak değişmez → otomatik "kırılgan" (§7, §1.4; md. 66j-11, 66j-23, 66p)
**Kâğıt üstü ispat.** Çift koruyan karıştırma (Altschul–Erickson) ilk / son sembolü ve bütün birinci derece geçiş sayılarını korur. Son sembol z olsun.
z'nin koşu sayısı = n_z − d_zz (d_zz: zz bitişik çift sayısı) → her çekimde sabit. 1018 göstergesi "son koşunun sınıfı önceki kısımda hiç yok"
koşulu = "z'nin tek koşusu var" koşuluyla aynıdır; bu koşul sabittir. Tek koşu varsa, son sembol z olduğundan bu koşu sûre sonundadır ve
L = n_z (sabit), n_s − L (sabit); yani L ≥ 3 ve n_s − L ≥ 3 koşulları da sabittir. Sonuç: her sûrenin göstergesi her çekimde gözlenen
değerine eşittir; G*(r) = G her r için; p = (420.000 + 1) / 420.001 = **1**.
**Etki:** md. 66p'ye göre kol 2 "duyarlılık" kolu olarak kırılganı tetikler. Ana kol global eşiği geçerse kol 2'de "eşik kaybolur" → 1018 sonuç
ne olursa olsun "kırılgan" olur. Bu, md. 66j-11'deki "son sembolü sabit tutar, kol aynen, raporda yazılır" kararının kullanıcıya gösterilmemiş
bir sonucudur (kararda yalnız son sembol sabitliği yazıyor; göstergenin tümüyle sabitlendiği yazmıyor). md. 66j-23'ün tam olarak yakalamak
istediği durum.
**Öneri (kullanıcıya (a)/(b)/(c)):** (a) 1018 kol 2 betimlemeye iner, raporda "çift koruyan null altında gösterge yapısal olarak sabit" cümlesiyle
(kırılgan tetiklemez) · (b) kol 2 bağımsız permütasyon olur (sınıf sayıları korunur; tek etken = null) · (c) kol 2 kaldırılır. Denetçi
değerlendirmesi: (b) tek etkenli bir null duyarlılığı olarak anlamlıdır; (a) mevcut metni en az değiştirir. Seviye 2–3 kararıdır.
Not: kol 6 ve kol 7 (betimleme) ana null (döngüsel kaydırma) ile koşulduğu sürece etkilenmez; §7'de kol 6/7'nin hangi null'u kullandığı yazılmalı (bkz. C8).

---

## B. Önemli

### B2 — `u08_sinif.py`'de NFC sırası tanımsız; yanlış sırada 7 ayet sınıf değiştirir (§1.1; md. 65, 66j-16)
`kafiye()` NFC uygulamaz (aynı dosyadaki `sad()` / `sadk()` uygular). `defter.json` `fs[0]` değerlerinin 75'i NFC biçiminde değil.
Ana kol sınıfı "`kafiye()` + U+0653 silme" olarak üretilirken betik metne önce NFC uygularsa **7 ayette** son karakter değişir (ا + U+0653 →
آ U+0622, ki `kafiye()`'de A değil kendi sınıfıdır). U+0653 silindikten sonra NFC uygulamak hiçbir ayetin son karakterini değiştirmiyor (0).
**Öneri:** §1.1'e: "`u08_sinif.py` `kafiye()`'nin girdisini aynen kullanır (`ar_saf` son Arapça harfli kelime, NFC yok); U+0653 `kafiye()`'nin
silmeleriyle aynı adımda silinir; NFC uygulanmaz." Betik, kendi ürettiği son kelimenin `defter.json` `fs[0]`'dan U+0653 silinmiş hâline eşit
olduğunu 6236 ayette doğrulasın (salt-okur kontrol).

### B3 — Sûre başına mid-p'nin referans kümesi iki türlü okunabilir (§3, §6.1, §8; md. 66h, 66j-22, 66q YENİ-1)
"O sûrenin 420.000 çekiminin tamamına karşı (gözlenen dahil)" ifadesi gözlenen için de r. tur için de payda ve eşitlik sayımını belirsiz
bırakıyor (420.000 mi 420.001 mi; r. çekim kendisiyle eşit sayılır mı; gözlenen +1 nereye eklenir).
**Öneri (yazılacak formül):** R = {t_gözlenen} ∪ {T*_1 … T*_420.000} (çoklu küme, |R| = 420.001). Her x için
mid-p(x) = (#{y ∈ R : y > x} + 0,5 · #{y ∈ R : y = x}) / 420.001; gözlenen için x = t_gözlenen, r. tur için x = T*_r (kendisi R'de, eşitlikte sayılır).
Bu biçimde "değişkenliği olmayan sûre 0,5" kendiliğinden çıkar (md. 66h ile tutarlı). Eşitlik 1e-9 göreli toleransla (md. 29f).
Korpus p formülü (§3, §6.1, §8) değişmez.

### B4 — 114: "hemen izleyen maksimal koşu" çift okunur (§3; md. 66e(a), 66j-7)
§3: "pencerenin son ayetinden sonraki ilk ayetle başlayan koşu". Pencerenin son ayeti ile sonraki ayet aynı sınıftansa, sonraki ayeti içeren
maksimal koşu pencerenin içinde başlar; (i) yalnız pencere sonrasındaki kısım mı, (ii) maksimal koşunun tamamı mı sayılır?
Keşif örneğinde (8:52 ب → 8:53 N) fark doğmaz, betik ise birini seçmek zorunda.
**Öneri:** matematikçi eğilimiyle tek okuma yazılsın; denetçi önerisi (i) "pencere sonrasındaki ilk ayetten başlayıp aynı sınıf sürdükçe sayılan
uzunluk" — "hemen izleyen" ifadesine en yakın okuma. Seviye 2 (teknik toplu onay).

### B5 — 509 kol 1'in statüsü: md. 66d "duyarlılık" ↔ md. 66h "betimleme"; "kırılgan uygulanmaz" çıkarımı kayda geçmeli (§6.1, §1.6)
md. 66d(a) "duyarlılık 59 sûre" der; md. 66h aynı kolu betimleme listesinde sayar. Ön-kayıt 66h'yi uygular ve §6.1 "hüküm (66p; kırılgan
uygulanmaz)" der. Bu doğru okuma (66h sonra ve özel), ama karar defterindeki iki ifade çelişkili kalıyor ve sonuç (509 hiçbir koşulda kırılgan
olamaz) kullanıcının açıkça söylediği bir şey değil.
**Öneri:** §10'a "10.x md. 66d ↔ 66h okuması (yönetici)" notu; dondurma (Seviye 3) kartında kullanıcıya tek satır gösterilsin.

### B6 — §6.0 körlük notunda md. 66j-12 ve 66j-22'nin kaynağı eksik (§6.0; md. 66c)
§6.0 ile md. 66c sayıları birebir aynı (12 sûre → değer çifti; "59" sayısı; "p ve null hesaplanmadı"; öteki altı aday için "hesaplanmadı") —
**uyumlu**. Tek fark: 66c "en uzun azınlık koşusu", §6.0 "baskın-dışı en uzun koşusu" (terim; sorun değil), ve §6.0 "19 mukattaa" (o anki
md. 65 listesi; 66k ile 20'ye çıktı — tarihsel olarak doğru).
Eksik: §6.0 "66d, g, h, j-12, j-22 gerekçesini ilkelerden aldı" diyor, ama parantezde yalnız 66d, 66g, 66h'nin kaynağı var. 66j-12 (eşit en büyük
sınıfların hepsi baskın — 509 istatistiğini doğrudan etkiler) ve 66j-22 sürüm 0 §11'de, 66c'yi istemeden görmüş yazarın eğilimleri olarak
önerildi ve kullanıcı toplu onayıyla (66j) kabul edildi. Bu bilgi §0'da dağınık olarak var, §6.0'da yok.
**Öneri:** §6.0'a: "66j-12, 66j-22: sürüm 0 §11'deki matematikçi eğilimi (yazar 66c'yi istemeden görmüştü; §0) — kullanıcı toplu onayı md. 66j."
Ayrıca: 66c'de görülen değerler md. 65 + 19 mukattaa ile, eşitlik kuralı belirsiz bir betikle hesaplandı; nihai tanımdaki (20 mukattaa, 66j-12)
değerlerle aynı olmayabilir — raporda bu yazılsın.

### B7 — "Aranırken bulundu / okurken fark edildi" etiketi eksik (CLAUDE.md usul; §2, §3, §6.1, §7)
- 509: kayıt `etiket` = "ARANARAK BULUNDU (24:36'da fâsıla kırılması görülüp sûre taranmıştır)" — §6.1 Keşif satırında **yok**. Eklenmeli.
- 7, 114, 1018: kayıtta etiket alanı yok (1018'in `etiket` alanı tanım notudur, keşif etiketi değil). §2, §3, §7'ye "kayıtta keşif etiketi yok" yazılsın.
- 427 (uyarı alıntısı), 466 ("ARANARAK BULUNDU"), 1042 ("okurken fark edildi") — var.

### B8 — Aday 7'nin null'u zayıf; yapısal tavan etkisi raporda "bilinen sınır" olarak yazılmalı (§2; md. 57(3), 27(12) emsali)
Kontrol (görev 5): 7'nin null'u md. 57(3) gereği sûreler arası etiket permütasyonudur; §1.4 ve §2 bununla tutarlı. Çift koruyan karıştırma 7'de
kullanılmamıştır — kullanılsaydı P_s (bitişik aynı-sınıf çift sayısı / (n_s − 1)) her çekimde sabit kalırdı; doğru seçilmiş.
ρ etiket permütasyonu altında değişkendir. Ancak null "D_s, n_s'den bağımsız (değiştirilebilir)" hipotezidir: D_s ≤ 1 − E_s tavanı ve E_s'nin
sınıf bileşimine (dolayısıyla n_s'ye) bağlı olması, D_s'nin varyansının n_s ile küçülmesi gibi yapısal etkiler de ρ'yu sıfırdan ayırabilir.
§2'deki "Bilinen sınır" yalnız tek sınıflı sûreyi anıyor. **Öneri:** md. 27(12)'deki gibi koşudan önce bir yorum notu: "ρ < 0 sonucu yalnız
'saflık fazlası uzunlukla değiş-tokuş edilebilir değil' diye okunur; mekanizma iddiası kontrol korpusuna kalır (md. 53d)."

---

## C. Küçük (tanımsızlık taraması ve metin)

| # | Yer | Sorun | Öneri |
|---|---|---|---|
| C1 | §1.6, §1.5 (etki / GA; md. 66j-13) | Birleştirilmiş istatistiklerde (114/509/1042 ortalama mid-p, 1018 G) "sûreler üzerinden 2.000 bootstrap" neyi yeniden örnekler? Bootstrap örneğinde null ortalaması / sd yeniden mi hesaplanır? | "Bootstrap: sûreler iadeli çekilir; her örnekte korpus istatistiği ve etki, o sûrelerin mevcut çekimleriyle yeniden hesaplanır; yeni permütasyon yok." |
| C2 | §1.6 hüküm / md. 28g | md. 28g'nin ikinci cümlesi ("ana analizde geçemeyip bir kolda geçen sonuç da kırılgan") md. 66p'de yok; ön-kayıt 66p'yi doğru aktarıyor ama 28g'yi de anıyor. | §1.6'ya: "md. 28g'nin ikinci cümlesi U08'de uygulanmaz (md. 66p: ana kol geçmezse 'desteklenmedi')." |
| C3 | §1.6 "etki işareti" | Ortalama mid-p'de hipotez yönü NEGATİF farktır (küçük mid-p = uzun / fazla). Kırılgan için "işaret değişimi" yönü yazılmamış. | "114/509/1042'de hipotez yönü gözlenen − null ort. < 0; 7'de ρ < 0; 1018'de G − null ort. > 0." |
| C4 | §6.1 betimleme | Σz ve NPC-Fisher tanımsız (z = (t − null ort.)/null sd mi? Fisher = −2Σ ln(mid-p) mi? referans ortak null mu?). runs betimlemesinde ne raporlanır (gözlenen mi, kol 2 p'si mi)? | Tek satırlık formüller; ortak null aynı 420.000 tur. |
| C5 | §8 betimleme "uzunluk eşli" (md. 66q YENİ-9) | "n_s'si en yakın ±2 sûre": n_s farkı ≤ 2 olan sûreler mi, sıralamada iki yanındaki 2'şer sûre mi, en yakın 2 sûre mi? Eşitlikte ne olur? | Tek okuma seçilsin (öneri: n_s'ye göre en yakın 4 sûre, eşitlikte sûre numarası küçük olan). |
| C6 | §8 kol 6 (1042 "her ayet farklı" koşusu) | Uygun sûre kümesi ve null yazılmamış. | "Uygunluk ana kolla aynı (n_s ≥ 4, ≥ 4 sınıf); ana null; sûre başına mid-p + ortalama." |
| C7 | §5 not (466, kol 4) | 427/466 betimlemesi analitiktir ve kol numarası almaz (YENİ-3/5); "kol 4'te 21 ve 23 tek sınıflı olmaktan çıkar" notu sûre tablosunun ن/م ayrı sınıfla da üretilip üretilmeyeceğini belirsiz bırakıyor. | Ya "tablo yalnız ana sınıfla" ya "tablo ana + ن/م ayrı sınıfla iki kez" yazılsın. |
| C8 | §7 betimleme kol 6/7 | Hangi null ile koşulduğu yazılmamış (ana döngüsel kaydırma varsayılıyor). | "Kol 6 ve 7 ana null (döngüsel kaydırma) ile." |
| C9 | §6.1 "sûre 24 tek başına" | Kaynak kol (md. 66r S2-1) §6.1'de yazılmamış (§1.5'teki genel kurala göre kol 1). | "kaynak: kol 1 çekimleri". |
| C10 | §1.5 tohum | numpy 2.5.3'te `SeedSequence` sondaki sıfırları yok sayar: `default_rng([7,0,0])` ≡ `[7]` ≡ `[7,0]`; `[509,24,0]` ≡ `[509,24]`. Mevcut şemada çakışma YOK (iki öğeli tohum yalnız `[aday, 9000+kol]`), ama tuzak. | Betik, sondaki sıfırlar atıldıktan sonra bütün tohum demetlerinin tekil olduğunu assert etsin; numpy sürümü raporda. |
| C11 | §2 ölçü | "eşitliklerde ortalama sıra", §4 "en küçük kareler", §1.8 bağımlılık notu, §6.1 "sınıf ayrımı yapılmadan", §3 "son ayetinden sonraki ilk ayetle başlayan" — karar metninde olmayan teknik tamamlamalar. Hiçbiri bir kararı değiştirmiyor, uydurma değil; ama kullanıcı onayı görmedi. | Dondurma kartında "yazarın teknik tamamlamaları" diye tek listede gösterilsin. |
| C12 | §0 satır 15 | `kafiye()` satır 51–60 deniyor; `return c, s` satır 61. | "51–61". |
| C13 | §5 | md. 57(3)'ün "466: 23 … betimleme; global eşiğe ulaşılamaz (en küçük p ≈ 1/114)" cümlesi §4'te 427 için var, §5'te 466 için yok. | §5'e aynı cümle. |
| C14 | §6.1 söyleniş | "'bitişik toplanma' ve runs yalnız betimleme (ana null altında sabit)" — 66g: "bitişik toplanma" bağımsız permütasyon kolunda betimleme; runs ana null altında sabit. İki ayrı şey tek paranteze girmiş. | 66g'deki sırayla iki cümle. |
| C15 | Raporlanacaklar (114, 509, 1042) | Ana null altında değişkenliği olmayan (mid-p = 0,5) sûre sayısı raporlanmıyor; eşit ağırlıkta bu sûreler gücü seyreltir (bkz. D). | Kol başına "değişkenliği olmayan sûre sayısı" raporlansın. |

---

## D. Görev 5 — Ana istatistiklerin ana null altında değişkenliği (kâğıt üstü; md. 66j-23)

| Aday | Ana null | Değişken mi? | Not |
|---|---|---|---|
| 7 | sûre etiketi permütasyonu (md. 57(3)) — **doğru** | Evet (ρ, n_s etiketleri karıştıkça değişir) | Çift koruyan null'da P_s sabit olurdu; 57(3) bunu sûreler arası null ile doğru çözmüş. Zayıf null notu B8. |
| 114 | çift koruyan | Genelde evet | Her sınıfın koşu SAYISI sabittir, ama zz döngüleri koşular arasında yer değiştirebildiği için koşu UZUNLUKLARI ve 6'lık pencerelerin çeşitliliği değişir. Bir sınıfın tek koşusu varsa o koşunun uzunluğu sabittir; az sınıflı, az tekrarlı sûrelerde değer sabit kalabilir (mid-p 0,5). |
| 509 | çift koruyan | Genelde evet; bazı sûrelerde sabit | Kuşak sayısı sabit (66g). Kuşak uzunlukları değişebilir: örnek N a b N b a N → N a N b a b N (aynı geçişler; en uzun kuşak 2 → 3). Ama baskın-dışı her sınıfın yalnız baskınla komşu olduğu (baskın-dışı → baskın-dışı geçişi olmayan) sûrelerde bütün kuşaklar 1 uzunluktadır ve sabittir; döngü yalnız aynı sınıf içinde kalıyorsa da kuşak uzunluk çoklu kümesi sabit kalabilir. Böyle sûreler 0,5 verir — geçerlilik bozulmaz, güç seyrelir (C15). |
| 1018 | döngüsel kaydırma | Evet | Son koşu ve sınıfı kaydırmayla değişir. **Kol 2 (çift koruyan) ise tümüyle sabit — B1.** |
| 1042 | çift koruyan | Genelde evet | k = 2 çeşitliliği sabit (§8 doğru yazmış); 4'lük pencerede 3 ardışık geçişin a ≠ c, b ≠ d, a ≠ d koşulu sağlanması 3-gram sayılarına bağlıdır ve bunlar korunmaz → oran değişir. Az sınıflı / az geçişli sûrelerde sabit kalabilir. |

md. 66j-23'ün yapay veri sınaması betik aşamasında hâlâ gereklidir; yapay örnekler en az şunları içermeli: (i) yukarıdaki 509 örneği (değişken),
(ii) baskın-dışı → baskın-dışı geçişi olmayan dizi (509 sabit), (iii) 1018 kol 2 (sabit olduğunu göstermeli), (iv) tek koşulu sınıflı 114 dizisi.

---

## E. Görev 4 — Son karakter envanteri (md. 66j-17)

Kaynak: `ciktilar/defter.json` (6236 kayıt), her kaydın `fs[0]` değerinin (kafiye()'nin silmelerinden sonraki son kelime) son karakteri.
`kafiye()` (defter.py satır 51–61) şunları siler: U+064B–U+0652, U+0670, U+06DD, U+06D6–U+06ED. U+0640 (tatvil) silinmez. NFC uygulanmaz.
Boş `fs[0]`: 0. `fs[1]` ile `fs[0][-1]` her kayıtta aynı (0 uyumsuz).

**Arap harfi (U+0621–U+064A) OLMAYAN son karakterler:**

| Kod noktası | Ad | Ayet |
|---|---|---|
| U+0653 | ARABIC MADDAH ABOVE | 76 |

- Başka hiçbir Arap harfi dışı son karakter yok (U+0640, U+0654–U+065F, U+0671 vb. **yok**). md. 66j-17 gereği **yeni karar gerekmez**.
- U+0653 satırı md. 65 ile tutarlı (76). md. 66k'nin 20 mukattaa ayetinden 19'u U+0653 ile bitiyor (20:1 bitmiyor — md. 66k ile tutarlı); kalan 57 ayet
  mukattaa dışı (md. 65 sayısıyla aynı). Ayet listesi verilmedi.
- Ana kolda U+0653 de silindiğinde Arap harfi dışı son karakter: **0**.
- Risk notu: NFC önce uygulanırsa 7 ayetin son karakteri değişir (B2).

---

## F. İç tutarlılık kontrolleri (görev 2) — sorunsuz bulunanlar

- Kol numaraları §1.5 = md. 66j-14 (0 ana · 1 keşif içeride · 2 null duyarlılığı · 3 ham · 4 ن/م · 5 n ≥ 10 · 6+ betimleme). Aday başına atamalar
  §3, §7, §8 ve §12 tablosuyla aynı (114: 6, 7 · 1018: 6, 7 · 1042: 6, 7, 8). 7'de kol 2 tanımsız (sûreler arası) — tutarlı. 509'da kol 1–4 numaralı
  ama betimleme (md. 66h, 66j-14 "509 md. 66h biçimi") — tutarlı.
- Kol 3 = U+0653 silinmez, mukattaa (20) dışarıda (md. 66l) — §1.1, §11 tutarlı.
- Duyarlılık / betimleme ayrımı (md. 66p): §1.6, §1.7, §2, §3, §7, §8 tutarlı; 509 bütün kollar betimleme (B5 notuyla).
- Payda 5 p (7, 114, 509, 1018, 1042); 427, 466 "koşulmadı", payda 1040 değişmez — md. 56b, 66i ile tutarlı.
- Eşik 0,05 / 1040 = 0,0000481; 1/420.001 = 0,00000238 ≤ eşik/20 = 0,00000240 — md. 27(13) ve 29e(2) koşulu sağlanıyor.
- p formülü ve 1e-9 tolerans, iki yönlü p — md. 29f.
- Mukattaa listesi 20 ayet, md. 66k ile birebir (2:1, 3:1, 7:1, 19:1, 20:1, 26:1, 28:1, 29:1, 30:1, 31:1, 32:1, 36:1, 40:1–46:1, 42:2); hepsi `defter.json`'da var.
- §1.1 `kafiye()` tarifi kodla aynı (silinen aralıklar, N/H/A/R kuralları).
- §9 girdi parmak izleri: beş dosyanın SHA-256'sı md. 56h ile aynı (şimdi yeniden hesaplandı).
- md. 57, 65, 66a–r eşlemesi: her bent ön-kayıtta karşılığını buluyor (66j: 7, 11–17, 19, 20, 22, 23; 66q: 9 nokta; 66r: 3 nokta). Kararı
  değiştiren uydurma yok; karar dışı teknik tamamlamalar C11'de.
- **509 satır satır (§6.1 ↔ 66b, d, g, h, j-12, j-22, q YENİ-4, r S2-1):** söyleniş = 66g(a) aynen · keşif dizisi ve "5 + 4, en uzun 5" = 66b(a)
  aynen · sûre 24 dışarıda = 66d(a) · ≥ 3 sınıf, kol başına yeniden sayım = 65, 66h · baskın eşitliği = 66j-12 · null = 57(3), 66g(a) · mid-p,
  0,5 kuralı, ortak null, ortalamanın küçük ucu = 66h(c), 66j-22 · tohum = 66h · payda = 66h · betimleme listesi 66h'deki dokuz öğenin dokuzu ·
  kol 1 adı = YENİ-4 · türeyen betimlemeler numarasız = S2-1 · sabitlenenler = 66g. Eksik: keşif etiketi (B7); fazlalık: yok (C14 yalnız ifade).

## G. Otomatik denetimler (rol gereği)

- `turkce_denetim.py` (tablolar/ içinden): 0 karşılıksız kök. ✔
- `anahtar_denetim.py` (`PYTHONHASHSEED=0`): taban `ciktilar/anahtar_denetim_raporu_tohum0.txt` ile **diff ≠ 0** (taranan 82.457 / bozuk 74 ↔ taban
  31.102 / 70; yeni satırlar `betikler/e4c_yayilim.py`, `betikler/o11_mecrur_ilgi.py` vb.). Bu ön-kayıt yalnız belge olduğu için bu denetimin
  konusu değil; ama taban bayatlamış — ayrı iş olarak yöneticiye bildirilir.
- `boyut_denetim.py`: okuma metni değişmediği için koşulmadı.
- Çalışma ağacı temiz; bu rapor dışında dosya yazılmadı.
