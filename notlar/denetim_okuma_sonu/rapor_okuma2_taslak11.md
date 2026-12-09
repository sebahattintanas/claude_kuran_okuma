# Denetim — ONKAYIT Okuma 2 şema taslağı 1.0 → 1.1 (md. 92–105 işlemesi)

Denetçi, 2026-12-09 (Mercek Oturum 26). Girdi: `notlar/ONKAYIT_okuma2_sema_taslak.md` çalışma ağacı (TASLAK 1.1, commit edilmemiş) ↔ `HEAD` (TASLAK 1.0, 04841c2e);
`git diff`: 1 dosya, +145 / −55. Karar kaynağı: `KARARLAR_okuma_sonu.md` md. 92–105 (satır 1689–1843); kuyruk `KUYRUK_okuma2.md`.
Taslağa yazılmadı; yalnız bu rapor oluşturuldu.

## Hüküm: **KALIR** (dar)

Dört engelleyici bulgu var; dördü de yeni bir kullanıcı kararı gerektirmez, belge düzeltmesidir. Düzeltildikten sonra GEÇER beklenir.
Ölçülen ve doğrulanan: tırnaklı kullanıcı sözleri, Q ↔ md eşlemesi, §6 eşik tablosu, silinen 1.0 cümleleri. Yorum olan kısım: §12'deki belirsizliklerin "çözülür / çözülmez" sınıflaması (aşağıda).

## Otomatik denetimler
- `cd tablolar && python ../betikler/turkce_denetim.py` → karşılıksız kök 0; tabloda olmayan kök 0.
- `cd betikler && PYTHONHASHSEED=0 python anahtar_denetim.py` → `ciktilar/anahtar_denetim_raporu_tohum0.txt` ile diff = 0 (taban 258).
- `python betikler/boyut_denetim.py` → rc 0, uyarı yok.

## Tam taramalar (iddia–kanıt)
- **Tırnaklı sözler:** taslaktaki bütün `kullanıcı: "…"` / `eki: "…"` alıntıları (31 ayrı dizge) KARARLAR satır 1689–1843'te birebir var: 31/31.
- **Q ↔ md eşlemesi:** taslakta geçen bütün Q-n'ler kuyruk başlıklarındaki `KARAR: md. N` ile eşleşiyor (Q-1 94a, Q-2 94b, Q-3 93b, Q-4 93a, Q-5 93c, Q-6 92a, Q-7 / Q-11 / Q-24 102, Q-8 100c, Q-9 94c,
  Q-10 98a, Q-12 98b, Q-13 99a, Q-14 99c, Q-15 / Q-16 95, Q-17 97c, Q-18 96a, Q-19 96c, Q-20 100a, Q-21 100b, Q-22 101b, Q-23 101a, Q-25 101c, Q-26 98c, Q-28 99b,
  Q-29 96b, Q-30 97b, Q-31 97a, Q-32 103a, Q-33 103b, Q-34 104a). Seçilen seçeneklerin hepsi kullanıcının seçtiği seçenek; "Seçilmedi" notları kart seçenekleriyle aynı.
- **§6 eşik tablosu:** md. 101b "taslak 0.3 §6 tablosu aynen" — 0.3 (7f7e88e9) tablosu ile 1.1 tablosu diff = 0.
- **9 tartışmalı i'râb vakası (§4):** 5 düzeltme + 4 teyit = 9; adresler md. 104b–c, 105a–c ile aynı.
- **Kalan "→ Q-n" / "kuyrukta" / "karar bekliyor":** §0–§8'de Q-27 dışında kalan yok (satır 220'deki "→ Q-27" Q-27'dir; §9'daki eski sürüm satırları tarihçedir).
- **Diff dışı anlam kaybı:** 1.0'dan silinen her satır tek tek eşlendi (§0 "birincil filtreye giren", §2 "Q-16 ile bağlı", §3 Q-1 / Q-9 / Q-10 / Q-23 / Q-28, §4 eksik değer, H1–H3, Q-25, Q-19 (d),
  §5 K-1 / Q-3 / çatışma / konkordans / K-3 / Q-29 / C-4 notu / vakıf / kıraat, §6 Q-19 / Q-26 / Q-24 / Q-22 / Q-8 / Q-11, §7 morph, §11 1.0 maddeleri 1–4, kayıt notu).
  Kararla bilerek değiştirilenler (md. 97b, 103a, 103b) dışında geri gelmeyen kural yok. 1.0 §11'in dört maddesi 1.1'de 5, 7, 8 ve "Kapandı" olarak duruyor.
- **Kozmolog kartı (md. 99c):** `.claude/agents/kozmolog.md` satır 22'de cümle var. Okuyucu rol kartı (md. 96a) `.claude/agents/` altında yok; §11 madde 6 doğru.

## Engelleyici bulgular

**Z-1 — §5 C-4, satır 219: kararda olmayan atıf, §12-3 ile çelişki.** "Eksik değer tanımları özete md. 103b'ye göre girer (§4)." md. 103b yalnız uyum kurallarını bağlar,
özete neyin gireceğini söylemez. Aynı taslağın §12-3'ü ise "kural özetine bu metinle mi gireceği yöneticinin teyidine kalır" der. Cümle karar metninde olmayan bir bağı md. 103b'ye
yüklüyor ve §12-3'ü boşa çıkarıyor. **Düzeltme:** cümle silinsin (C-4 "Girer: … eksik değer tanımları" 1.0'dan beri yerinde) ya da "(tanım metni §12-3'e bağlı)" diye yazılsın.

**Z-2 — §11 kayıt notu, satır 380: depo durumuyla çelişen zaman.** "md. 104b–c ve 105a–b ile 5 kayıt daha eklenir (276 + 5 …)". `tablolar/morph_duzeltme.json` bugün
`duzeltmeler` = **281** kayıt; `_meta.ek_md105` "5'i … eklendi; 4'ü … teyit edildi … önceki 276 kayıt değişmedi" diyor (12:43:14:2, 2:200:9:1, 11:71:9:1 dosyada).
**Düzeltme:** "eklendi: 276 → 281 kayıt (`_meta.ek_md105`; betik `betikler/onarim_md105/irab_tartismali_uygula.py`)". §11 Kalan madde 4'teki "düzeltmelerinden sonra" ifadesi
doğru kalır, ama altın SHA'sının artık bu 281'lik durumdan alınacağı yazılabilir.

**Z-3 — Durum satırı (satır 3) "md. 92–105 işlendi" ile md. 97a'nın işlenmemesi; §12-4 belirsiz değil.** md. 97a (Q-31) Seviye 3 bir ön-kayıt tanımıdır: pilotta R = 3, tüm metinde ~%10
tohumlu tabakalı alt örneklemde R = 3, kalanında R = 1; K → U → Δ; birincil U önceden belirlenmiş 1. tekrarlar arası; tekrarlar ayrı okuyucu sayılmaz; K < 0,67 "kararsız";
çağrı başına kayıt alanları. Taslakta yalnız §5 satır 210'da tek satırlık atıf var. §12-4 "hangi bölüme ait olduğu karar metninde yok" der, ama karar "matematikçi önerisi
olduğu gibi" der ve öneri metni (kuyruk Q-31, MQ31) yeri kendisi verir: "Kararlılık ölçüsü: §4'teki alan ölçüsü … eşik §4 bantları". Kayıt alanları (`tekrar_no`, `istek_no`,
`gonderilen_sha256`, `yanit_sha256`, `zaman_utc`, `durma`, `kullanim` …) soyağacı düzeyindedir (§2). (ii) okuması ("ayrı bir kör koşu ön-kaydı") hiçbir metne dayanmıyor.
**Düzeltme:** md. 97a §4'e (K, U, Δ, birincil U, "kararsız" bayrağı), §2'ye (çağrı başına alanlar), §6'ya (satır 232 "İki kör ajan okuyucu": R = 3, tekrarlar ayrı okuyucu sayılmaz) ve
§8 "örneklem çekici" satırına (~%10 tabakalı alt örneklem) md. 97a atfıyla işlenir; MQ31 ayrıntısı "(kuyruk Q-31, MQ31)" kaynak etiketiyle. §12-4 kapanır. Kullanıcıya soru gerekmez.
Yapılmayacaksa Durum satırı "md. 92–105 işlendi (md. 97a yalnız atıf, §12-4)" diye daraltılmalıdır.

**Z-4 — §11 Kalan, madde 2 → 3 (satır 366–367): zincirde Seviye 3 adım eksik.** Kuyruğun sabah sırası (KUYRUK satır 27) zinciri "Q-26 koşusu yapılır **ve Q-12 listesi donar** → Q-27
sorulur" diye yazar; md. 98b "dondurma ayrıca Seviye 3" der; §5 satır 180–181 de "`k_tetik` adayı Q-12'de donan listeden gelir" der. Kalan listesinde tetik listesinin dondurulması
(Seviye 3, kullanıcının açık sözüyle; Q-26 diff'i görüldükten sonra) ayrı madde değil. Bu adım düşerse Q-27 donmamış listeyle sorulur. **Düzeltme:** 2 ile 3 arasına "Q-12 🜂 tetik
listesinin dondurulması — Seviye 3 (md. 98b); Q-26 diff'i kullanıcıya gösterilerek" maddesi; parantezdeki zincir notu buna göre.

## Öneriler

**Ö-1 — §2 satır 39: "iki sütunla" cümlesi kararla düzeltilebilir (§12-2 çözülüyor).** md. 95 "(kod kitabında üç sütun, `deger_sinif` dahil" der; kart kaynağı (kuyruk Q-16, Tur 4 notu, KD4 §10-4)
üç sütunu adlandırır: `yontem_sinif`, `icerik_sinif`, `deger_sinif`; 0.3 §9 madde 5 de aynı üçlüdür. (ii) okuması aritmetikle düşer: `yontem` + `icerik` + `deger` zaten üçtür,
`tasinabilirlik` dördüncü olarak "üç sütun"a sığmaz. Sonuç: (i) — üç sınıf sütunu + her alan girişinde ayrı `tasinabilirlik`. Satır 39 "üç sütunla … (md. 95)" olsun, satır 43 ve
§12-2 kapanır. Seviye 1 belge düzeltmesi.

**Ö-2 — §12-1 (gölge hakem) Seviye 3 soru gerektirmez.** md. 96c (d)'yi seçmedi; o rol yoktur. md. 96a'nın işleyen hükmü "yalıtım … kör rollerin hepsine"dir; "8" kartın o anki sayımıydı
(kuyruk Q-18 (a) listesi gölge hakemi sayar). Var olan kör roller: okuyucu A, okuyucu B, meal yargıcı, "hangi sûre?", Q-25, Q-26, `kacirilan` = 7; hepsi yalıtılır, kapsam daralmaz.
Öneri: Y-3'te gölge hakem satırı "(md. 96c'de seçilmedi; rol yok)" diye kapatılsın; sayı "7 (md. 96a sayımı gölge hakemi içeriyordu, md. 96c ile düştü)". Kullanıcıya bilgi notu olarak
söylenir; yönetici emin değilse Seviye 2 teyit (toplu pakete girebilir). **Ayrıca:** §8 satır 302 "yalıtım denemesi | 8 rol" işaretlenmemiş; aynı düzeltme oraya da.

**Ö-3 — §12-3 (eksik değer tanımları) büyük ölçüde çözülüyor.** md. 103b'de seçilmeyen seçenek "(a) dilbilimci önerisi, dönüş eşiği yok"tur; demek ki "Düzeltilmiş (a)" = dilbilimci önerisi
+ uyum kuralları + dönüş eşiği. Tanımlar (kuyruk Q-33, DLKO İÇ EK B) seçilen seçeneğin içeriğidir. Taslağa "(md. 103b; tanım metni kuyruk Q-33, DLKO İÇ EK B)" kaynağıyla
işlenebilir. Kural özetine girişi zaten C-4 ("Girer: … eksik değer tanımları") ve md. 103a / Q-32 hattındadır. En çok, kural özeti son sürümü sunulurken Seviye 2 teyit.

**Ö-4 — §12-5 (`okuyucu_onayi`) yarı çözülüyor; Q-27 bağı yazılmalı.** Alanın varlığı kullanıcının seçtiği metinde adıyla geçer ("`okuyucu_onayi` ayrı alan"). (ii) okuması (ad tekleştirme)
bu sözü değiştirir; ancak uzman (KD / KR) bunu önerirse Seviye 2 soru olur. Varsayılan (i), alan eklenir. **Eksik bağ:** Q-27 (a1)'de kalıp ön-dolgusu `gizli/`de, (b)'de bütün
ön-dolgular gizli. Bu durumlarda okuyucu nahiv / belâgat kalıp adaylarını görmez. md. 97b'nin "onaylanan aday" tabakası ancak okumadan sonra gizli adaylarla eşlenerek kurulabilir.
Bu bağ §12-5'e ve Q-27 kartına yazılmalı; Q-27 sorulurken kullanıcı bunu görmelidir.

**Ö-5 — §12-6 eksik: md. 92b şema ucu.** md. 92b "tartışmalı etiketler şema kararına kadar iki okuyucunun etiketiyle birlikte" ve `dogrulama: sayfada_dogrulandi` der.
`kiraat_bayrak` değer kümesi ({`bilinmiyor`, `yok`, `var`, `belirsiz`}) bu taslakta; tartışmalı etiketin hangi değere eşlendiği yazılı değil. §12-6'ya eklenmeli ya da §3'te
"tartışmalı → `belirsiz` (yönetici önerisi)" diye etiketli işlenmeli. Hangisi seçilirse seçilsin, §3 satır 50'deki "(tablo Saffât taslağıyla açılır; md. 92b)" ifadesi `kiraat_bayrak.json`
zaten açıldığı için "açıldı" olmalı.

**Ö-6 — §4 satır 145: md. 96c'nin değeri.** Kart (a)'nın (2). şartı "`hakem_karar` + `hakem_kor: hayir`" der; taslak yalnız "`hakem_kor`" der. md. 96c "dört şart … aynen" dediği için değer
de yazılabilir.

**Ö-7 — §8 "örneklem çekici" (satır 289).** Q-7 (md. 102) 40 ayetlik tüm metin kullanıcı örneklemini, md. 97a ~%10 R = 3 alt örneklemi getiriyor; satırda ikisi de yok (Z-3 ile birlikte).

**Ö-8 — §11 Kalan madde 4.** md. 105b–c "kıraat notu (en-Neşr) doğrulanacak" der. Bu teyit kayıtları (11:71:9, 10:61:34/38, 58:7:30) altın küme sürümüne girecekse, doğrulama
(dış kaynak, Seviye 3) altın SHA'sından önce mi sonra mı yapılacağı Kalan'da yazılmalı. Bu bir yönetici önerisi; sıra kararda yok.

**Ö-9 — §0 satır 20–21.** "Dış sözlük / tefsir / kuram ikincildir, grafa girmez" 1.0'dan kalıyor. md. 97b ise okuyucu onaylı dış araç adaylarını birincil kayda alır. Çelişki yok: tefsir /
sözlük ≠ kalıp aracı. Okur iki cümleyi karıştırabilir; "kalıp araçları md. 97b'ye göre aday üretir" diye bağlanabilir.

**Ö-10 — §9 1.1 satırı.** Doğru ve eksiksiz; yalnız (i) §5 çatışma maddesindeki Q-12 (md. 98b) atfı listede yok; (ii) madde 4'teki "kayıt notu … güncellendi" Z-2 düzeltmesiyle birlikte
yeniden okunmalı; (iii) Z-1 / Z-3 / Z-4 düzeltmeleri 1.1 satırına (ya da 1.1.1'e) eklenmeli.

## §12 özeti (soru 4)
| § | Gerçekten belirsiz mi | Kullanıcıya soru |
|---|---|---|
| 12-1 gölge hakem | Hayır: md. 96c rolü kaldırır; md. 96a'daki "8" sayımdır | Gerekmez; bilgi notu (en çok Seviye 2 teyit) |
| 12-2 T / E / K | Hayır: md. 95 + kuyruk Q-16 Tur 4 (KD4 §10-4) okuma (i)'yi verir | Gerekmez (Seviye 1 düzeltme) |
| 12-3 eksik değer tanımı | Büyük ölçüde hayır: tanımlar seçilen (a)'nın içeriği | Gerekmez; kural özeti sunulurken Seviye 2 teyit olabilir |
| 12-4 Q-31 yeri | Hayır: MQ31 "§4" der | Gerekmez; işlenmeli (Z-3) |
| 12-5 `okuyucu_onayi` | Kısmen: alanın varlığı açık, tekleştirme tasarım sorusu | Yalnız tekleştirme önerilirse Seviye 2; Q-27 bağı karta yazılmalı (Ö-4) |
| 12-6 şemayı etkilemeyenler | Doğru, ama md. 92b eksik | — (Ö-5) |

## §11 sırası (soru 5)
1 → 2 → 3 zinciri (ortam → Q-26 koşusu → Q-27) DNs B-4 / md. 98c ile uyumlu. Eksik: Q-12 listesinin dondurulması (Z-4). Öteki maddelerin sırası taslağın kendisinin dediği gibi
yönetici önerisidir. Dondurma (madde 10) Seviye 3 olarak doğru yazılmış.

## Denetçinin kendi notu
Bu turda kendi koşumumun yan etkisi oldu: bir karşılaştırma döngüsü depoda geçici bir `notlar/ONKAYIT_okuma2_sema_taslak.md.tab` dosyası yarattı. Dosya hemen silindi;
`git status` yalnız taslağı (M) ve bu raporu gösterir. Ders: karşılaştırma çıktıları yalnız scratchpad'e yazılır, depo yolundan türetilmiş adla değil.
