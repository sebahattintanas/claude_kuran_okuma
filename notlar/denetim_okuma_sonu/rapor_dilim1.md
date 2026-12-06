# Denetim raporu — dilim1 (A1 · K1–K4; KARARLAR md. 50 a–i, 51 a–e, 52 a–n, 53 a–d)

Aralık: `74eaeac..a9fba9e` (36 commit). Depo: `/home/claude/k`. Hiçbir depo dosyası değiştirilmedi; yeniden koşular `/tmp/d1/` altında kopyayla yapıldı.

Aralıkta değişen dosyaların tamamı (22): README.md, SILINECEKLER.txt, betikler/README_OTURUM_YARDIMCI.md, betikler/boyut_denetim.py,
silinen 3 dosya, notlar/{ACILIS_OKUMA_SONRASI, ACILIS_PROMPTU, KARARLAR_okuma_sonu, ONKAYIT_mercekler, TAM_OKUMA_SONU_LISTESI}.md,
tablolar/{esma_kural_onay, kok_gloss_duzeltme, kok_turkce}.json, yamalar/inceleme_4_34_darb/* (4), yamalar/inceleme_4_36_dizi/* (3).
`notlar/okuma_metni.json`, `veri/morph.txt`, `betikler/esma_el.py`, `tablolar/esma_kayit.json` bu aralıkta DEĞİŞMEDİ → dilimde meal
değişikliği ve ajan turu yok; 30 ayetlik meal örneklemi bu dilime uygulanamaz (seed kullanılmadı).

## DOĞRULANDI

**Donmuşlar / genel**
- `esma_h14.py` (sha256 f94a41aa), `TANIM_esma_h14.md` (0d950981), `ek435_AC.py` (1b188044), `ek435_B.py` (59dadc46) ACILIS notundaki
  SHA önekleriyle tutuyor; `74eaeac..HEAD` aralığında hiçbir `ONKAYIT_*` / `ON_KAYIT_*` / `esma_h14*` / `ek435_*` / `morph.txt`
  değişmedi — tek istisna `ONKAYIT_mercekler.md` (52a), o da yalnız §8 "Sapmalar" altına S2 alt bölümü EKLEME (9 satır +, 0 −;
  S1 ile aynı düzen).
- KARARLAR defteri aralık boyunca yalnız eklemeyle büyüdü; tek silme 0a080c5 (bkz. bulgu D4).

**A1** — `ACILIS_OKUMA_SONRASI.md` yazıldı; `ACILIS_PROMPTU.md`'ye tek "TARİHÎ" başlık satırı eklendi (içerik silinmedi); liste A1 TAMAM.

**K1 (md. 50)** — `tablolar/esma_kural_onay.json` (indent=1, biçim doğru) `esma_el.py` ile karşılaştırıldı:
- 50a 33 token, 50b 9, 50c 42 (34'ü 'onaya açık' notlu), 50d 4, 50e 2 (3:126:16-17), 50f 1 (3:150:3), 50g 1 (3:173:17), 50h 2
  (3:156:36, 3:189:9) — defterdeki sayılarla birebir. 94 tokenin hepsi `esma_el.py`'de var ve hepsi 'ilahi' (karar "değer değişmez" ile tutarlı).
- 50i: `esma_el.py` 873. satır `'100:7:4': 'degil'` — değişmedi.
- `esma_el.py`'de 'onaya açık' notlu satır sayısı 90 (defter md. 50 ile tutuyor). 84'ü md. 50a–g'de, 4'ü (3:27:10, 3:27:16, 2:214:30,
  6:127:3) md. 1'de (2026-12-04) karara bağlı. Kalan 2 için bkz. D3.
- 50 "Düzeltme" paragrafı (2418086) yalnız ekleme; md. 2, 5–8'in 'ayrı sınıf' kararını kaldırmadığını açıkça yazıyor.

**K2 (md. 51)** — Hiçbir kayıt dosyası değişmedi (defter "toplu eşitlemede" diyor; doğru). Defterdeki "eski kayıt" tanımları
a9fba9e'deki `okuma_metni.json` ile tutuyor: 32:5 "ÇIPA: L4 (ölçü) · olgu EVET"; 70:4 "olgu=False … 32:5 eski kaydı ile tutarsızlık";
3:185 kademe null / olgu false; 21:35 ve 29:57'de çıpa kaydı yok; 4:28 kademe L0 "(onaya açık)"; 56:4 L1/olgu true; 89:21 olgu false;
99:1 L1; 48:29 ve 57:20 L4 adayı, teşbih notlu.

**K3 (md. 52)**
- 52a: فلك 25 token = فُلْك 23 + فَلَك 2 (21:33, 36:40) — morph ile birebir. Fulk ◈K tetiği taşıyan mercekli ayetler okuma metninde tam
  olarak 2:164, 7:64, 36:41, 37:140, 40:80, 43:12, 45:12 (öteki 16 fulk ayetinde ◈K satırı yok). 7:64'te tek ◈K öğesi 'l-fulki' — doğru.
- **52b/h/j/l/m kök karşılıkları — yalnız karar verilen köklere dokunuldu.** `74eaeac` ↔ `a9fba9e` anlamsal JSON farkı:
  `kok_turkce.json` 1.651 → 1.651 anahtar, değişen tam 5 anahtar (مأي, لقي, زبر, سبط, وفي), anahtar sırası korunmuş; satır farkı da
  yalnız bu 5 satır. `kok_gloss_duzeltme.json` 7 → 12 anahtar: yalnız bu 5 kök eklendi; her birinde `eski` = önceki `kok_turkce` değeri,
  `yeni` = yeni değer, `karar` alanı doğru madde/harfi gösteriyor (52b 'C', 52h 'A', 52j 'A', 52l 'A', 52m 'B'). Önceki 7 kayıt (987 turu)
  dokunulmamış. Bu 5 değer HEAD'de de aynı (sonraki O9/E3 commit'leri bunlara dokunmamış).
- Sayılar morph'tan: مأي 10 token, hepsi LEM مِائَة; زبر 11 = زُبُر 7 + زَبُور 3 + زُبَر 1 (18:96), زَبُور ×3 PN; وفي V. bab (تَوَفَّى 24 +
  مُتَوَفِّي 1) = 25; ikil 527 = 3D 195 + 2D 182 + 3MD 111 + 3FD 22 + 2MD 16 + 2FD 1; 4:171:20 'وَ' REM, 4:171:24 've rûhun' CONJ.
  Karşılıklar Arapçaya sadık (mi'e = yüz; zuber = demir kütleleri; esbât = oymaklar; ilkâ; teveffî = tam alma).
- **d6fd38b biçim onarımı içeriği DEĞİŞTİRMEDİ.** 284ab2d ↔ d6fd38b: iki dosyada da anlamsal fark 0, anahtar sırası aynı. d6fd38b ham
  baytları `json.dumps(o, ensure_ascii=False, indent=1)` ile birebir; özgün dosya gibi sonda satır sonu yok. `git diff 284ab2d^ d6fd38b`
  net fark: `kok_turkce.json` yalnız مأي satırı (1 −, 1 +), `kok_gloss_duzeltme.json` yalnız مأي bloğu (7 +).
- 52b "dosya donmuş test girdisi değil": `esma_h14.py`, `ek435_*.py` `kok_turkce`'yi okumuyor. (Görüntü amaçlı okuyanlar için D8.)
- 52d / 52e / 52f / 52i / 52k / 52n: yalnız defter + liste; kayıt / meal / morph değişmedi (kararla tutarlı). 52f "114 son ayetin 15'inde
  A4 'sûre kapanışı'" — yeniden sayıldı: 15 (37, 51, 55, 56, 58, 60, 71, 72, 73, 76, 79, 80, 89, 90, 91; 6:165 ve 8:75'te ifade A4 dışında).
- 52g: `cikar_tam.py` + `sinifla_darb_tam.py` ve `liste_tam.py` /tmp kopyasında yeniden koşuldu → `cikti_tam.txt` dosyalarıyla BİREBİR.
  58 geçiş / 54 ayet; A31 B6 C6 D6 E1 F1 G1 H6 (eski `cikti.txt` ile aynı); sınıflama kuralları eski betikle aynı (fark yalnız okunmuş
  ayrımı). Dizi: yeni satır yalnız 8:41, 9 ayet. Girdi göreli yolla `veri/morph.txt` (kural 6 uyumlu).
- 52m teveffî mealleri (3:55, 5:117, 6:60, 39:42) listedeki nota uygun; değiştirilmemiş.

**K4 (md. 53)**
- 53a: yedi `oturum_*.py`'de dosyaya yazma yok (open 'w'/'a', json.dump, write taraması boş); aralıkta değişmemişler;
  `oturum_tetik.py` 15. satır K_KOK'ta فلك kısıtsız — README notu doğru.
- 53b: `boyut_denetim.py` depoda koşuyor: çıkış 0, çıktı boş (bkz. D1, D2).
- **53c silinenler gerçekten kopya / boş:** iki 'betikler/onarım' bozuk adlı dosya blob 8b137891 = 1 bayt (yalnız "\n"); Arapça adlı
  `dikey_kisi_…json` blob da4dbe91 = a9fba9e'de `ciktilar/dikey_kisi_slymAn_dAwd.json` ile AYNI blob (birebir içerik eşi depoda).
  `betikler/onarim/` 34 dosya duruyor. Kökteki `esma_kayit.json` / `kok_turkce.json` 46ebe7a / 8c30e11'de (2026-12-05, aralık öncesi)
  silinmiş — "zaten yoktu" doğru. Silinen adlara hiçbir betik başvurmuyor.
- 53d: README ve listeye yalnız ekleme.

## BULGULAR

**D1 — orta — `boyut_denetim.py` ASCII dışı adlı dosyaları sessizce atlıyor.** `git ls-files` (core.quotepath varsayılan) Türkçe/Arapça
adları tırnaklı ve sekizli kaçışlı verir (`"b\303\274y\303\274k.bin"`); betik bu dizgiyi `os.path.isfile`'a veriyor → False → dosya
denetlenmiyor. /tmp'de kurulan sınama deposunda 55 MiB `büyük.bin` + 45 MiB `ascii45.bin`: çıktı yalnız ascii45, **çıkış kodu 0**
(beklenen 1). Bu depo daha önce tam bu türden adlar taşıdı (53c'de silinen üç dosya). Şu an tırnaklı ad yok, yani bugün etkisi yok;
ama koruma, korumak için yazıldığı durumda sessiz geçiyor. (`betikler/boyut_denetim.py` 9. satır.)

**D2 — düşük — eşik birimleri defter ifadesiyle uyuşmuyor.** Betik MiB kullanıyor (`40 * 2**20`). `okuma_metni.json` 41.120.897 bayt
= 39,2 MiB → listelenmiyor. Defter 53b "41 MB; … 40 MB üstünü listeler" yazınca dosyanın listeleneceği izlenimi doğuyor; uyarı payı
fiilen ~0,8 MiB'lık bir büyümeden sonra devreye girer.

**D3 — düşük — K1 'onaya açık' kapsamında iki token adla kayda geçmemiş.** `esma_el.py` 2313-2314: `22:78:42`, `22:78:44`
('fe-ni'me'l-mevlâ ve ni'me'n-nasîr'; not "3:173 emsali; kural adı onaya açık"). md. 50g kural adını ('ni'me'nin övüleni) yalnız
3:173:17 için onayladı; bu iki token `esma_kural_onay.json`'da ve defterde anılmıyor, ama "K1 TAMAM" yazıldı. Kural adı aynı olduğu için
fiilen kapsandıkları savunulabilir; kayıt eksik. Ayrıca `TAM_OKUMA_SONU_LISTESI.md` K1 başlığı hâlâ "88 satır" diyor, dosyada 90.

**D4 — düşük — defter maddesi yerinde düzeltildi (0a080c5).** md. 52m ve liste notundaki "V. bab, 0 token" → "25 token". Ayrı commit,
açık mesajla ve aynı oturumda; doğru sayı 25 (doğrulandı). Ama "kayıtlar geriye dönük yeniden yazılmaz" kuralına göre defterde
düzeltme notu yok; yalnız git geçmişinden görülebiliyor.

**D5 — düşük — 284ab2d kural 3'ü geçici olarak bozdu.** `kok_turkce.json` ve `kok_gloss_duzeltme.json` tek satırlık varsayılan
`json.dumps` (indent yok) ile yazıldı (−1.654 / +1 satır); d6fd38b geri aldı. Net içerik temiz (yukarıda doğrulandı), ama geçmişte iki
tam dosya yeniden yazımı var ve 284ab2d tek başına incelenince diff okunamaz.

**D6 — düşük — "1.201 betik" sayısı yalnız `betikler/` dizini.** `okuma_metni` dizgesini taşıyan .py sayısı 858bbf9'da: betikler 1.201,
oturum 1, sunum 2, yamalar 7 → depo geneli 1.211 (`okuma_metni.json` tam dizgesiyle 1.187). Defter "1.201 betik" diyor; kapsam yazılmamış.

**D7 — düşük — 52g ortak ara dosya.** `cikar.py` ve `cikar_tam.py` aynı `darb.json`'a yazıyor (izlenmeyen dosya). `cikar_tam.py`
son koşulduysa eski `sinifla_darb.py` tam korpus verisiyle koşar; eski `cikti.txt` ancak `cikar.py` yeniden koşulursa üretilir, o da
`/home/claude/calisma/morph.txt` sabit mutlak yolunu kullanıyor (aralık öncesinden kalma; `liste.py` ayrıca `/home/claude/sunum/basilan.txt`).

**D8 — bilgi — `kok_turkce.json`'u görüntü için okuyan ön-kayıtlı dikey betikler.** `betikler/dikey/{insan_ayet_birimi, elci_kalibi,
kavram_mercek, insan_uclu, insan_yigin}.py` köklerin yanına karşılığı (ilk 26-30 karakter) basıyor. Yeniden koşulursa etiket metni
değişir (ör. لقي, وفي), sayılar değişmez. 52b'deki "donmuş testin girdisi değil" ifadesi ölçüm açısından doğru.

**D9 — bilgi — `esma_kural_onay.json` yalnız 'onaya açık' notlu tokenları listeliyor.** md. 6-8'in "ayrı sınıf (alt sınıf etiketi)"
kararının kapsadığı sûre 4 dışı eş yapılar (not taramasında ~30 satır, ör. 33:3:6, 46:8:20, 48:28:14, 76:30:10, 110:3:7) bu dosyada yok.
md. 2 "tam liste geriye dönük e_el geçişinde çıkarılır" diyor; bu liste dilim aralığında henüz çıkarılmamış. İhlal değil, açık iş.

**D10 — bilgi — A1.** `ACILIS_OKUMA_SONRASI.md` `OKU_BENI_OTURUM.md`'yi de "tarihî kayıt" sayıyor; o dosyaya `ACILIS_PROMPTU.md`'deki
gibi bir işaret eklenmemiş (liste de yalnız ACILIS_PROMPTU'yu işaretlendi diye yazıyor — tutarlı, ama yarım).

Kapsam dışı değişiklik: karar olmadan değişen dosya ya da alan BULUNMADI.

## ÖNERİ (uygulama yok)
1. D1: `git ls-files -z` ile oku, `\0`'a göre böl (ya da `git -c core.quotepath=off ls-files`); tırnaklı adla bir sınama ekle.
2. D2: defterde/docstring'de "MiB" yaz ya da eşikleri `40_000_000` / `50_000_000` bayt yap; GitHub sınırı (50 MiB uyarı) için marj kararını yaz.
3. D3: `esma_kural_onay.json`'a 22:78:42/44'ü 50g altına (ya da ayrı "50g emsal" kaydıyla) ekleyen bir defter notu; listedeki "88"i 90 yap.
4. D4: md. 52m'ye "(0a080c5: 0 → 25 yazım düzeltmesi)" türünden kısa bir düzeltme notu ekle.
5. D6: 53b'ye "betikler/ altında 1.201; depo geneli 1.211" ekle.
6. D7: `cikar_tam.py`'nin ara dosyasını `darb_tam.json` olarak ayır; eski betiklerin mutlak yolları kayıtta "sabit yol" diye işaretlensin.
7. D9: md. 6-8 alt sınıf listesini e_el geçişinde çıkar (T aşamasından önce).
