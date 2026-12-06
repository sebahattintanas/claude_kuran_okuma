# Tam okuma sonu listesi

Derlendi: 2026-12-04, sûre 8 kapanışından sonra (taban commit 61d2594). Okuma 6236 / 6236.

Bu dosya bir **dizindir**: okuma sırasında "tam okuma sonu" diye ertelenen her şeyi türüne göre tek yerde
toplar ve kaynağını gösterir. Ayrıntı kaynak dosyadadır; burada yeniden yazılmadı, hiçbir kayıt değiştirilmedi.
Sayılar derleme anında kayıtlardan koşuldu.

Türler: **K** kullanıcı kararı · **O** ölçüm / araç onarımı · **T** ön-kayıtlı test · **E** toplu eşitleme
(kayıt düzeltmesi) · **D** denetim bulgusu dizini · **A** altyapı.

Önerilen sıra: A1 → K → O → E → T. Gerekçe: testler (T) onarılmış ölçümlere (O) dayanır; onarımların
bir kısmı karara (K) bağlıdır.

---

## K — Kullanıcı kararı bekleyenler

### K1. Esmâ kural adları (onaya açık)
**Durum (2026-12-06):** kararlar `KARARLAR_okuma_sonu.md` md. 1-8 (2026-12-04) ve md. 50 (2026-12-06). Açık kalan yok — K1 TAMAM (md. 50h, 50i).
`betikler/esma_el.py`'de 'onaya açık' notlu 90 satır var (denetimde 88 yazılıydı; md. 55o). Kapalı listeye alınıp alınmayacakları sorulacak:

| Kural adı | Kaynak |
|---|---|
| ''inne/enne' haberi → ilahi' — 'inne + lafız + kâne + haber' yapısına uygulama ('kâne' aracılı) | sûre 4 oturum 1; devir_4_28 md. 2 |
| ''kefâ bi'llâhi X' temyizi → ilahi' | sûre 4 oturum 1; devir_4_152 md. 2 |
| ''ve kâna'llâhu X' lafzın haberi → ilahi' — protokol §1 / §2 çelişkisi; 4:17 kararsız bırakılmıştı | devir_4_28 md. 2; devir_4_176 md. 2 |
| ''vecede'llâhe X' mef'ûlü → ilahi' — kullanıcı onaylı, etiket 'onaylı'ya çevrilecek | devir_4_70 md. 2 |
| 'lafzın sıfatı' (3:126), 'lafzın haberi' (3:150), ''ni'me'nin övüleni' (3:173) | devir_3_179 md. 1 |
| 'zamirin haberi' — kapalı liste satırları çelişkili; sûre 5'te 'lafzın haberi' adıyla kayıtlı | devir_5_120 md. 2 |
| ''ve'llâhu X' kuralının morph CONJ 've' ile kullanımı (3:156, 3:189) | devir_3_179 md. 2; devir_3_200 md. 5 |
| Esmâ sınır vakası 100:7 | OKU_BENI_OTURUM 'Bekleyenler' |

### K2. Çıpa
> Açık kalan yok — K2 TAMAM (md. 51a–e; kayıtlar toplu eşitleme evresinde).
- 48:29 ve 57:20 (L4 adayı, teşbih içinde) — OKU_BENI_OTURUM 'Bekleyenler'.
- 32:5 eski çıpa kaydı (L4, olgu evet) ↔ 70:4 (olgu=False) tutarsızlığı — aynı yer.
- 3:185 ölüm bildirimi kademesi L0 / L1 (olgu=False yazıldı) — devir_3_200 md. 4.
- 4:28 çıpa L0, olgu=True (insanın zayıf yaratılması) — devir_4_28 md. 3.
- Çıpa sınıflama ayrışması 56:4 / 89:21 (sûre 99'da kayda yazıldı) — OKU_BENI_OTURUM.
- Çıpa ölçütü ve tarayıcı (v4'te donduruldu) — bkz. O6.

### K3. Mercek, gloss, okuma
> Açık kalan yok — K3 TAMAM (md. 52a–n).
- ~~◈K tetik فلك kesinlik düzeltmesi (S2)~~ TAMAM (md. 52a).
- ~~مأي gloss ('ne zaman' → yüz).~~ TAMAM (md. 52b).
- ~~gloss_gecis özel ad iskeleti çakışması~~ → O10 (md. 52c).
- ~~6:165 söz sınırı~~ söz dışı kesinleşti (md. 52d).
- ~~A1'de mecrur ilgi zamiri~~ → O11 (md. 52e).
- ~~A4 'sûre kapanışı' etiketi~~ konumdan türetilir; A4 sayımında yok sayılır (md. 52f).
- ~~Yakın okuma incelemeleri 4:34 / 4:36~~ tam korpusla yeniden koşuldu, sayım dışı (md. 52g).
- ~~4:171 elqâ / kelimetuhû; zebûr; esbât; mutevaffîke~~ TAMAM (md. 52h–m).
- ~~Morph ikil etiketlerinin mealde çoğul verilmesi~~ → E4 (md. 52n).

### K4. Depo ve dosya
> Açık kalan yok — K4 TAMAM (md. 53a–d).
- ~~oturum_* yardımcı betiklerinin depoda kalması~~ onaylandı, yerinde (md. 53a).
- ~~`okuma_metni.json` bölünsün mü~~ tek dosya kalır; `boyut_denetim.py` (md. 53b).
- ~~GitHub'da elle silinecekler~~ silindi (md. 53c).
- ~~Kontrol korpusu~~ T'den sonra, ayrı ön-kayıtla; 'Kur'an'a özgü' iddia şartı (md. 53d).

---

## O — Ölçüm ve araç onarımları (araç geliştirme okuma boyunca donduruldu)

> O bölümü TAMAM (2026-12-06; KARARLAR md. 54).

Kaynak: `notlar/YAPILACAKLAR.md` (P0 ve sonraki ekler). Onarım kuralı: eski alan korunur, yenisi yeni adla
yazılır (`betikler/onarim/README_ONARIM.md`); onarım, eskisinin yakaladığı her şeyi yakaladığı gösterilmeden
kabul edilmez.

- **O1. Esmâ tespiti bağlama taşınacak.** — TAMAM (e_el; kapanış ölçümü md. 54b, `ciktilar/o1_esma_eksen.json`). Lemma eşleştirmesi bağlam ayırmıyor; şüpheli lemma payı
  898 / 2077 (%43). El kararları hazır: esma_kayit'te 3934 ayet kaydı, 'ilahi' 711, 'degil' 682 karar.
  Mühür: profili olan 89 sûrede 832 işaretli, 426 geçerli, 406 yanlış ('degil' adların mühüre sayılması —
  devir_3_200 md. 7). Sûre 1 ve 9–32 için sûre profili yok (geriye dönük e_el geçişi, bkz. T1).
  Ardından `bulgu_allah_ekseni_dikey.json`'daki "esmâ katmanı eksen-nötr" bulgusu yeniden ölçülür.
- **O2. Eksen adı 'rabb' bağlamı.** — TAMAM (`tablolar/rab_gonderge.json`, md. 54c). Yûsuf'ta 'efendi' anlamı eksen geçişi sayılıyor (12:23, 41, 42, 50);
  aday 181 / 206 / 211 karşılaştırmaları yeniden ölçülür. 'rabâ'ib' Rab sayımı (devir_4_28 md. 5).
- **O3. Yıldız formülü.** — TAMAM: donduruldu, kanıt olarak kullanılmaz (`notlar/YILDIZ_TARIHI.md`, md. 54d). Kozmolojik içerik yıldız almıyor, mercek tetiği yıldıza bağlı; iki otomatik ★★★
  tetikleyici; kısa ayet yanlılığı (aday 583); kafiye kırığı bileşeni (aday 1001).
- **O4. Konum-eşli null.** — TAMAM (Ek A/B/C + kalanlar keşif olarak, md. 54a; `ciktilar/o4_kalan_konum_esli.json`). Düz null ile alınmış Allah-mesafesi ölçümleri yeniden test edilir (aday 435;
  `notlar/ONKAYIT_435_ek.md`).
- **O5. Alan onarımları.** ~~`esit` eşik türleri~~ (md. 54e, `tablolar/esit2_tur.json`); ~~`adsiz2` envanteri~~ (md. 54f, `tablolar/adsiz3.json`); ~~lemma katmanı (b)~~ → O9'a birleşti (md. 54g); ~~`varlik_katalog.json` 'zaman' alanı~~ (md. 54h: katalog2 onarıldı; zaman sınıflayıcısı %40 hata → kanıt değil); ~~nakarat düzeltmesi öncesi sayı taşıyan adaylar~~ (md. 54i). — O5 TAMAM.
- **O6. Çıpa tarayıcısı.** — TAMAM: tarayıcı emekli (kesinlik 2/298), el kayıtları tek kaynak, 89 sûre kapsamı (md. 54j). Söz edimi belirteci varsayımı sûre 30'da tutmadı; ölçüt ve tarayıcı kararı
  okuma sonuna bırakıldı. Her sûre kapanışında anma / kesinlik kaydı var (`_cipa_tablosu_N`).
- **O7. Morph ve ölçüm araç farkları (R5 kayıtları).** — TAMAM: `tablolar/morph_duzeltme.json` (26; md. 55k ile 30) + `notlar/OLCUM_FARKLARI.md` (md. 54k). NEG / PRO etiketi ('lâ yahsebenne'); 'linte' PASS;
  'in' muhaffefe COND; 'em' ve 'keyfe' etiketleri; م fâsılasında kırılma ölçütü; harekesiz sayımın
  'qâtilû' / 'qutilû' ayrımı; söz içi emrin ayet edimine sayılması; mecrur özel adların aktör sayılması;
  nakarat3 ↔ harekesiz sayım farkı — devir_3_179 md. 7; devir_3_200 md. 6; devir_4_28 md. 5; devir_4_70 md. 6.
  Ek (2026-12-06, 1P turu ve Ek B): birinci şahıs / edilgen etiket hataları — 'ءَاتَىٰ' IMPF 1S (7:190 ×2, 9:75, 65:7), 4:105 'arâke', 9:74 'ağnâhum', 42:51 'verâ'i', 79:32 'ersâhâ'; sahte PASS 3:159, 17:35, 26:21, 39:73 ve 'zidnâ' (16:88, 17:97, 18:13) — aday 1037 ailesi (`OTURUM_2026-12-06_KAPANIS.md`).
  Ek (2026-12-06, md. 52i): 4:171:20 've kelimetuhû' morph REM → CONJ okunur.
- **O8. Kardeş proje.** — TAMAM: devredildi (`notlar/DEVIR_KARDES_PROJE_O8.md`, md. 54l). `kuran_veri.json`'daki besmele bulaşmış alanlar (harf, fHz, sesli, ebced, mod19,
  bits) Kuran Fonetik Analiz tarafında denetlenecek; `dis_sinav.py` ve `genelleme.py` temiz alanla yeniden.
- **O9. Toplu gloss taraması** — (b) TAMAM (md. 54m, `tablolar/kok_lemma_turkce.json`); (a) ajan turu TAMAM (md. 54n–o: 1.568 lemma, 82 kök genişletildi). — O9 TAMAM. (karar 2026-12-06, md. 52b). `kok_turkce.json` (1.651 kök) `kok_adlar.json` ve lemma envanteriyle
  karşılaştırılır; مأي türünden (karşılık hiçbir lemmayı karşılamıyor) hatalar listelenir, düzeltmeler `kok_gloss_duzeltme.json`'a.
  Birim (kök, lemma) — O5/3 ile birleşti (md. 54g): yeni `kok_lemma_turkce.json`, 4.635 çift; aday 906 sınama kümesi.
- **O10. gloss_gecis token tabanlı onarım** — TAMAM (`tablolar/gloss2.json`, md. 54p). (karar 2026-12-06, md. 52c). Harekesiz iskelet eşleşmesi yerine morph token konumu;
  yeni alan adıyla; türkçe denetimi aynı ölçüte. Sınama kümesi: Hâmân, رين, 71:23 put adları, لهم (24 alan).
- **O11. 'Mecrur ilgi aktörü' alanı** — TAMAM (`tablolar/mecrur_ilgi_aktoru.json`, md. 54q). (karar 2026-12-06, md. 52e). ARIZA 'aktör / ad' notları + morph (P + REL + ilgi cümlesi
  fiili; izafetle mecrur 'X-u'llezîne') ile türetilir; A1 değişmez; aktör sayımları iki sürümle raporlanır.

---

### Kaynak soruları (K4-4 sınıfı)
- Korpusun kıraat tabanı: 23:87 / 23:89 lafız i'râbı yaygın Hafs baskılarından farklı (YAPILACAKLAR 2026-08-25); kıraat farkı taşıyan
  ayetler taranacak. Kontrol korpusuyla aynı statü: bu ayetlere dayanan bulgu basılı mushafla doğrulanmadan kapatılmaz.

---

## T — Ön-kayıtlı testler (okuma sırasında koşulmadı)

- **T1. Esmâ katmanları** — `notlar/ONKAYIT_esma_katmanlari.md` (H1-H4; donduruldu). Önce geriye dönük
  e_el geçişi; otomatik konum süzgecinin kabul eşikleri: κ ≥ 0,80, anma ve kesinlik ≥ 0,90, mühür
  uyumu ≥ 0,90.
- **T1b. Esmâ edim sınıfı** — `notlar/ONKAYIT_esma_edim.md` ve `notlar/ONKAYIT_esma_edim_el.md` (2026-12-04;
  H1-H4'ü değiştirmez). SONUÇ: mekanik ölçütle p = 0,021 (κ = 0,65, ölçüt yetersiz); bağımsız el etiketiyle
  p = 0,121 — **aday, doğrulanmadı**. Yan ürün: sûre 1 ve 9–32'nin 804 esmâ el kararı
  (`yamalar/esma_dogrulama/`; 2026-12-04'te `esma_kayit.json`'a işlendi — ön-kayıt §8.8). Kararlar: `notlar/KARARLAR_okuma_sonu.md`.
  **T1 SONUÇ (2026-12-05, tek koşu; `ONKAYIT_esma_katmanlari.md` §8.15, §8.15a):** H1 desteklendi (p = 0,0000024; yalnız sûreler arası değişkenlik olarak okunur), H4 desteklenmedi (p = 0,52); H2a (p = 0,033), H2b (p = 0,0102) ve H3 hükümsüz — H3'ün etkisi tanımsal örtüşme. Aday 435 ekleri ve tanrısal 1P turu 2026-12-06'da tamamlandı (T4). H1 kontrol sorusu (başka sık kelimelerde yayılım) — BEKLİYOR, ön-kayıt gerekir (`notlar/KESIF_h1_sonrasi.md`).
- **T2. Aday havuzu** — `bulgular/aday_bulgular.json`: 1042 kayıt (1034 numaralı, numara 1–1042; 8 numarasız). Toplu test Bonferroni
  düzeltmesiyle; motive eden gözlem kendi testinden dışlanır. Sûre 2–8 yeniden okumasında yeni numara
  açılmadı (AX_* setleri boş).
- **T3. Okuma boyunca veri toplanan açık adaylar:** 1039 (karşıt çift — ölçüm kolu H0 reddedilmedi, okuma
  kolu açık), 1040 (ardışık sûre / bölüm sınırı), 1041 (Allah ve insan için eş sözcük; bölüm içi ortak
  kök listeleri), 1042 (kısa pencerede fâsıla sınıfı çeşitliliği).
- **T4. Aday 435 ek ön-kaydı** — `notlar/ONKAYIT_435_ek.md` (1027 / 1025 / 1032).
  **T4 SONUÇ (2026-12-05 / 06):** Ek A + C (§8.4, §8.4a) ve tanrısal 1P turu + Ek B (§8.6, §8.6a) koşuldu, denetlendi — TAMAM. Özet: `notlar/OTURUM_2026-12-06_KAPANIS.md`.
- **T5. Öbür ön-kayıt dosyaları** — `notlar/ON_KAYIT_*.md` ve `notlar/ONKAYIT_*.md` (20 dosya): dikey
  okuma, mercekler, yön testi, nakarat, insan üçlüsü, sıfat istisnası vb.
- **T6. Eski takip testleri** (YAPILACAKLAR 'ÖN-KAYITLI TAKİP TESTLERİ'): kip ayrımı; esmâ-mühür düzeni;
  sıfat zinciri halka sırası; fraktal kuyruk sınıflaması; tohum araması; hudûd kutupları (Mekkî / Medenî);
  rahmân / rahîm ayrımı; kıssa bölge tanımları; koridor genellemesi; خزن yeniden ölçümü.
- **T7. "KAPATILAMAZ" notlu okuma gözlemleri** — tam sayımla sınanacak (yanlı örneklem kuralı).

---

## E — Toplu eşitlemeler (kayıtlar geriye dönük yeniden yazılmadı)

- **E1. Transliterasyon.** — TAMAM (md. 55a–b: thumme 282 + ayet bazlı sözlük 198). ث → 's' toplu eşitlemesi (eski kayıtlarda 'th'); öbür harflerin (ذ ظ ص ض ط ح خ ع)
  korpus genelinde tutarlılık testi — devir_3_179 md. 4. Sûre 8'de ek vaka: 'ma'a' / 'me'a' yazımı.
- **E2. Meal karşılık çakışmaları.** — TAMAM (ajan turu, 99 meal değişikliği, md. 55c). 'çakışma — tam okuma sonu' kararlı lemmalar (blok arşivlerindeki
  `yap/karar_meal.py`): sûre 5 → 64, sûre 6 → 85, sûre 7 → 91, sûre 8 → 26 lemma. Sûre 3-4 için liste
  devir_4_152 md. 3 ve devir_4_176 md. 3'te (söz, yol, bırak-, erkek, göster-, iste-, söyle- / de-).
  Emsal satırlarındaki 'çakışma — tam okuma sonu' farkları da buraya girer.
- **E3. Kök karşılıkları.** — TAMAM (O9 + md. 55d). جبت, ظلل, شجر, أدي (devir_4_70 md. 3); زبر, كلل (devir_4_176 md. 4, 7); önceki
  liste: أول, بغي, خيل ve ötekiler (protokol §8); sistematik gloss denetimi ertelenmişti.
- **E4. Meal düzeltmeleri.** — TAMAM (md. 55e-k; ikil taraması 37 ayet, md. 55k). tevellev şahsı; R2 'min' / 'inne' meali; 'karşılık seçimi tam okuma sonu'
  notlu maddeler — devir_3_179 md. 8; devir_4_70 md. 4.
  Not (md. 52l): 'esbât' peygamber listelerinde 'torunlar' dar (2:136, 2:140, 3:84, 4:163) — meal değişmedi, karşılık genişledi.
  Not (md. 52m): teveffî (وفي V. bab, 25 token) meal birliği — 3:55, 5:117 'vefat ettirme', 6:60 'vefat ettiren' (uyku), 39:42 'alır'.
  Not (md. 52n): ikil etiketli 527 token — ikilliğin mealde kaybolup göndergeyi belirsizleştirdiği yerler.
- **E5. Eski kayıt katmanları.** — TAMAM (md. 55l; `notlar/ESKI_KATMANLAR.md`, `tablolar/mercek_aralik_indeks.json`). Aralık anahtarlı eski mercek notları (4:13-14, 4:17-18, 4:26-28);
  `_eski_ozet` ve `_sikistirilmis_eski` arşivleri; sûre 8'de eski `_kapanis` anahtarı.
- **E6. Yasaklı tarama.** — TAMAM (md. 55m; madde 3 bilinen sınır, kontrol korpusunda). Blok 49 (sûre 7) metnindeki deyim için IZIN kaydı; `sunum/yasakli.sh` dosya
  bağımsız değişkeni olmadan koşunca dosya taramıyor; yasaklı sözcük taşıyan emsal alıntıları —
  devir_7_206 md. 2; bekleyen_ariza_8_b25.

---

## D — Bölüm denetimi bulguları (dizin)

Bölüm sonlarında okumayı görmemiş ayrı bir ajanın doğruladığı, geriye dönük düzeltilmeyen bulgular:

| Sûre | Bekleyen dosyası | Son geriye dönük koşu (isabet satırı) |
|---|---|---|
| 3 | 8 (`yamalar/bekleyen_ariza_3_*.txt`) | — |
| 4 | 16 | — |
| 5 | 16 | `geriye_donuk_5_hazirlik6.txt` — 2810 |
| 6 | 19 | `geriye_donuk_6_b40k.txt` — 2013 |
| 7 | 21 | `geriye_donuk_7_b54k.txt` — 1905 |
| 8 | 10 | `geriye_donuk_8_b27k.txt` — 652 |

Bu bulgular üç sınıfa ayrılacak: (a) betikle toplu düzeltilebilir biçim farkı, (b) okuma kararı gerektiren,
(c) morph / araç düzeltmesi gerektiren. Sûre 2 ve sûre 9–114 bu denetim düzeninden önce okundu; onlar için
bekleyen dosyası yok.

Araç kuralları arası bilinen çatışmalar (bekleyen_ariza_8_b25, _b27 'elle kalanlar'):
bolum14 kuralı 3 ↔ bolum22 kuralı 1 (yalnız lemma dizisiyle bulunan emsal); bolum62 kuralı 5 ↔ kuralı 2
(A2 öbeği); bolum52 kuralı 3 ↔ en uzun ortak dizi (önek lemmalı kelime); kelime biçimi / lemma adı seçimi.
bolum55 kuralı 3 ↔ bolum58 kuralı 3 çatışması blok 26'da giderildi.

---

## A — Altyapı

- **A1. Giriş belgeleri.** README durumu bu derlemeyle güncellendi. `notlar/ACILIS_PROMPTU.md` sûre 40
  dönemine ait (2026-10-11); `OKU_BENI.md` 2026-09-04 paket notu; `OKU_BENI_OTURUM.md` okuma oturumu
  kurulumunu anlatıyor — okuma sonrası evre için yeni açılış notu yazılacak.
  **A1 TAMAM (2026-12-06):** `notlar/ACILIS_OKUMA_SONRASI.md`; `ACILIS_PROMPTU.md` tarihî diye işaretlendi.
- **A2. Sûre 31 tur sonu** atlanmıştı, sonradan tamamlandı (kayıtlı); ayrıca açık borç yok.
- **A3. Ses / anlatım kolu** (Türkçe meal anlatımı, ses sentezi) — P1, kapsamı çizildi, ertelendi.
- **A4. Arayüz** (`kuran_okuma.html`): fizikçi mercek metinleri kayıp; rozet kapsamı — YAPILACAKLAR P2.
