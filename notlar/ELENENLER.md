# ELENENLER — analiz dışı bırakılan her şeyin etiketli kaydı

Kullanıcı kararı (2026-12-05, karar defteri md. 27): **"tüm elediklerimiz ayrı bir etiketle çalışma sonunda kalsın ve tekrar bakalım."**
Kural: hiçbir ayet, token, kavram ya da kol sessizce düşmez. Bir tanım kararı bir şeyi ana analizin dışında bırakıyorsa buraya
etiketiyle, sayısıyla ve kaynağıyla yazılır; veri dosyasında silinmez, işaretlenir. Çalışma sonunda bu liste baştan sona yeniden okunur.
H1-H4 betikleri dondurulurken her etiketin ayet / token listesi `tablolar/elenenler.json` olarak üretilir (betik çıktısı; elle değil).

| etiket | ne elendi | sayı | nereden elendi | karar / kaynak |
|---|---|---|---|---|
| `nakarat_tekrar` | 'tam' kalıbı sûrede daha önce geçmiş ayetler (md. 28b) | 103 ayet (7'si mühürlü, hepsi Şuarâ) | ana analiz (duyarlılık kolunda geri gelir) | §8.14-1a; `tablolar/nakarat_katmani.json` |
| `nakarat_yakin` | bir iki kelimesi değişen yakın tekrarlar | 96 ayet | nakarat sayılmadı (veride kalır) | denetim 5 |
| `nakarat_sureler_arasi` | sûreler arası birebir yinelenen ayetler | 178 ayet (esmâlı 7) | ön-kaydın 'sûre içi' tanımının dışında | denetim 5 |
| `muhur_eoto_fazla` | lemma eşleşmesiyle mühürlü görünen ama el kararıyla ilâhî olmayan kapanışlar | 700 ayet | mühür tanımı (e_el) | §8.9; md. 27a |
| `ton_disi_token` | mühür penceresindeki ilâhî OLMAYAN esmâ lemmaları | sayılacak | ton hesabı | md. 27b |
| `karma` | karma tonlu mühürlerin tamamı (celâl+denge 15, celâl+cemâl 14, cemâl+denge 11; tekil veri) | 40 ayet | H2 tablosu | §4.3; md. 28d (md. 26 (6) geri alındı) |
| `ton_belirsiz` | belirsiz tonlu mühürler | 6 ayet | H2 tablosu (duyarlılıkta dengeye katılır) | §4.3 |
| `sinif_AR_E_0` | H2 tablosuna girmeyen sınıflar (AR, E, 0) | AR 193 · E 134 · 0 3559 ayet (tekil; 103 kuralıyla) (mühürlü olanları sayılacak) | H2 tablosu | §5 H2; md. 26 (6) |
| `bantsiz` | beş kapı kavramından hiçbirini taşımayan ayetler | ≈4307 ayet (%70; 103 kuralıyla, betik yeniden üretecek) | H3 istatistiği ve null'ı | §4.4; md. 26 (8) |
| `kapi_disi_kavram` | kapı testinde anlamlı kalmayan kavramlar | 30 kavram (eşiğe en yakın: tekzib, mağfiret kökü, insan, hudûd) | bant hesabı | §8.12; `ciktilar/aday435_kapi.json` |
| `liste_disi_ilahi_cogul` | lemması 72'lik sette olmayan ilâhî çoğullar | 19 token (+34 okunmamış aday) | esmâ sayımı (bütün tanımlar) | md. 21; `tablolar/esma_denetim_etiket.json` |
| `set_disi_esma` | esmâ setinde olmayan ilâhî adlar ('azîm 56:74/96, zü'l-celâl 55:27/78, 'hâdiyen' 25:31:10 …) | sayılmadı | esmâ sayımı | §4.2 "bilinen eksik"; denetim 5 |
| `allahumme` | vokatif Allâhümme | 5 token (4 ayetin sınıfını etkiler) | a bayrağı ve K0 çapası | §4.1; 435_ek §5 |
| `tartismali` | kullanıcı kararıyla 'degil' kalan tartışmalı tokenlar | 5 token | e_el ilâhî kümesi | md. 13, 20b |
| `suzgec` | otomatik konum süzgeci (eşiği geçemedi) | 77 uyuşmayan token | ana tanım (duyarlılık kolunda kalır) | §8.7 |
| `kisa_sure_h4` | 10 ayet ve altındaki sûreler | 19 sûre | H4 duyarlılık kolu (ana analizde kalır) | md. 27 (11) |
| `edim_hipotezi` | edim ek ön-kaydı H-e1 | aday — doğrulanmadı | doğrulanmış bulgular | `ONKAYIT_esma_edim*.md` |

Kapanan: `kisa_ayet_muhur` — üçten az içerik kelimesi olan 27 mühürlü ayet ELENMEDİ (madde 4c: 'varsa en çok son üç'); mühürlü sayılır.

## Ek (2026-12-05, bağımsız denetim 7 bulgu 16-17): paydalar ve eksik satırlar

Payda notu: yukarıdaki tabloda `muhur_eoto_fazla` 700 = TAM korpus; `karma` 40, `sinif_AR_E_0` 193 / 134 / 3559 ve `bantsiz` ≈4307 = TEKİL veri (103 kuralıyla; bantsız sayısını betik üretir)
(tam korpusta karma 47, 0 sınıfı 3608, bantsız 4360). `suzgec` 77 yalnız doğrulama kümesidir; bütün korpusta e_suzgec ≠ e_el 141 / 2203 token.
`tartismali` 5 tokenin 3'ü kullanıcı kararıdır (25:59:17, 12:76:33, 6:127:3); 13:7:15 ve 10:25:5 denetçi işaretidir. `nakarat_yakin` 96 eşiğe
bağlı bir sayıdır (tek kelimesi değişen çiftlerle 92 ayet). `ton_disi_token` = 15 token / 14 ayet (tam korpus; 6 ayette ton değişir).

| etiket | ne elendi | sayı | nereden elendi | karar / kaynak |
|---|---|---|---|---|
| `besmele` | sûre başı besmeleleri (1:1 hariç) | 112 | bütün sayımlar | §3; §8.14-15 |
| `koksuz_kelime` | kökü olmayan kelimeler | 27.161 kelime | kapı testinin null havuzu | §8.11; denetim 3 |
| `kapi_dilim_kollari` | kapı testinin D = 10 ve D = 40 kolları; 'abd kökü D = 10'da eşiği geçmez | 2 kol | kapı kararı (yalnız D = 20 verir) | §8.11-§8.12 |
| `nakarat_ic` | ayet içi nakarat kalıpları ('ic' türü) | 4041 kayıt / 2145 ayet | tekilleştirme | §8.14-1 |
| `ayet_basi_kalibi` | yinelenen ayet başları | 75 öbek / 316 ayet | nakarat sayılmadı | denetim 5 |
| `kapanis_kalibi_esmasiz` | esmâsız yinelenen kapanışlar | 44 öbek / 180 ayet | nakarat sayılmadı | denetim 5 |
| `muhur_formulu_yinelenen` | aynı sûrede yinelenen mühür formülleri | 306 ayet | nakarat sayılmadı (veride kalır) | §8.14-1; `tablolar/muhur_formulleri.json` |
| `eel_degil` | el kararıyla 'degil' sayılan esmâ tokenleri | 1140 token | ilâhî kümesi (e_oto kolunda geri gelir) | §8.8 |
| `icerik_kelimesiz` | içerik kelimesi olmayan ayetler (mühür alamaz) | 183 ayet | mühür tanımı | §8.14-4 |
| `r_disi_lemma` | Rab lemması dışındaki akraba lemmalar; O2 (Yûsuf'ta 'rabb' = efendi) onarımı bekliyor | sayılmadı | r bayrağı | §4.1; §8.13 |
| `h2_etkisiz_sure` | H2 havuzunda en az iki farklı ton VE iki sınıf taşımayan sûreler (karıştırma etkisiz) | betik sayacak | H2 etkin örneklemi | §8.14-18c |
| `h3_etkisiz_tabaka` | H3'te karıştırmanın etkisiz kaldığı küçük tabakalar | betik sayacak | H3 null'ı | §8.14-8 |
| `h4_sabit_bilesen` | H4'te sıfır varyanslı çıkıp atılan profil bileşenleri | betik sayacak | H4 profili | §8.14-9 |
| `gelistirme_disi_6` | 2:1-20'nin okuma sırasında verilmiş 6 kararı | 6 token | süzgecin geliştirme kümesi | §8.2 |
| `edim_mekanik_kol` | edim testinin mekanik ölçütlü sonucu (p = 0,021; κ 0,65) | 1 sonuç | doğrulanmış bulgular | `ONKAYIT_esma_edim.md` |
| `payda_disi_test` | global paydaya girmeyen testler: kapı, süzgeç doğrulaması, 435 ekleri | 3 tür | global payda | §8.14-12 |
| `geri_alinan_karar` | geri alınan ara tanım kararları | 10 (§8.14-16 a-f; §8.14-17p g-i; §8.14-18c) | geçerli tanımlar | §8.14-16 |
| `h2_tek_oran` | H2'nin tek oranlı okumaları (cemâl ↔ celâl + denge) | 2 tanım | H2 (geçerli: H2a, H2b) | §8.14-17a |
| `alt_sinif` | inne + kâne, temyiz, vecede alt sınıflarının tokenları | 90 token | alt sınıf kolunda 'degil' sayılır (ana analizde ilâhî) | §8.14-18i; `tablolar/esma_alt_sinif.json` |
| `h4_ton_disi_muhur` | H4 ton payının payına girmeyen karma ve belirsiz mühürler | 47 + 6 (tam korpus) | H4 ton bileşenleri (paydada kalır) | §8.14-9 |
| `h3_dogrulayici_statu` | H3'ün doğrulayıcı kanıt statüsü | 1 hipotez | doğrulayıcı sonuçlar (test yine koşulur) | §8.14-8, §8.14-13 |

`sinif_AR_E_0` satırındaki "mühürlü olanları" sayısı mühür × sınıf tablosu olduğu için ŞİMDİ sayılmaz; dondurulmuş betik üretir.

Ek (md. 31c): `aday435_ekleri` — Ek A, Ek B, Ek C ve tanrısal 1P turu H1-H4'ten sonraya bırakıldı (kol; `ONKAYIT_435_ek.md` §8.2).
Ek (md. 32): `h2_korluk` — H2a / H2b'nin gözlenen etkisi tek koşudan önce görüldü (ön-kayıt §8.14-20); test koşulur, raporda not düşülür.
Ek (md. 33): `h2_dogrulayici_statu` — H2a / H2b hükümsüz (ön-kayıt §8.14-21); test koşulur ve raporlanır. Doğrulayıcı hüküm alan testler yalnız H1 ve H4.

## Koşu sonrası doldurulan sayılar (2026-12-05; `tablolar/elenenler.json` ve `ciktilar/esma_h14_*.json`; denetim 13)

`h2_etkisiz_sure` = 48 sûre / 284 ayet (etkin 16 sûre / 169 ayet) · `h3_etkisiz_tabaka` = 13 ayet (kol 1'de 87) · `h4_sabit_bilesen` = 0 · `sinif_AR_E_0` içindeki saf tonlu mühürlüler = AR 25, E 105, 0 sınıfı 0 · `bantsiz` = 4307 (tekil; tam korpusta 4360) · H2 havuzu dışındaki mühürlü ayet 176 (= 629 − 453).

## Ek (2026-12-05 akşam): H1 yorum kontrolü (`ONKAYIT_h1_kontrol.md` §3; KARARLAR md. 37c, 38a/d/f, 39a)
Liste `tablolar/elenenler_h1_kontrol.json` (betik çıktısı; H1-H4'ün `elenenler.json`'u değişmez).

| etiket | ne elendi | sayı | nereden elendi | karar / kaynak |
|---|---|---|---|---|
| `kontrol_disi_lemma` | hiç bölütü süzgeçten geçmeyen N lemmaları (Rab, 72 esmâ, PN, işlev etiketleri, NV, ADDR); alt alan `kismi`: bazı bölütleri dönen lemmalar | 200 lemma (`kismi` 58) | kontrol havuzu | md. 37c, 38a/d, 39a |
| `kontrol_esik_alti` | süzgeçten geçip lafız dışlamalı tekil 6133 ayette 50'den az ayette geçen lemmalar | 3020 lemma | kontrol havuzu | md. 37d |

*İptal notu (KARARLAR md. 41):* H1 kontrolü koşulmadan bırakıldı; yukarıdaki iki `kontrol_*` satırı üretilmeyecek, `elenenler_h1_kontrol.json` yok. **md. 58d / 59 ile kalktı:** test yeniden açıldı ve koşuldu (2026-12-06); dosya `tablolar/elenenler_h1_kontrol.json`.

## Yeniden okuma kararları (KARARLAR md. 42; 2026-12-05 gece; büyükten küçüğe)
| etiket | karar | not |
|---|---|---|
| `koksuz_kelime` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42a; kapsam ön-kayıtta tanımlanacak (örnek: köksüz özel adlar, 821 kelime / 62 ad) |
| `bantsiz` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42b; örnek: bantsız ayetlerin mühür / sınıf profili |
| `nakarat_ic` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42c; örnek: ayet içi kalıplar × mühür formülleri örtüşmesi |
| `sinif_AR_E_0` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42d; örnek: E 105 / AR 25 saf tonlu mühürlünün ton dağılımı |
| `eel_degil` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42e; örnek: karışık lemmaların ilâhî / değil bağlamı (aday 1041 ile) |
| `muhur_eoto_fazla` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42f; örnek: 42e ile tek kol (esmâ biçimli, ilâhî olmayan kapanışlar) |
| `ayet_basi_kalibi` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42g; örnek: ayet başı + kapanış kalıpları birlikte |
| `muhur_formulu_yinelenen` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42h; örnek: formül tekilleştirilmiş kol (kör değil) |
| `h2_etkisiz_sure` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42i; örnek: H2'nin sûreler arası bileşeni (kör değil) |
| `icerik_kelimesiz` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42j; örnek: fiil / zamirle ilâhî gönderge |
| `kapanis_kalibi_esmasiz` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42k; örnek: 42f + 42g ile kapanış formülleri ailesi |
| `besmele` | (i) yerinde kalsın | 42l toplu onay |
| `nakarat_tekrar` | (i) yerinde kalsın | 42l toplu onay |
| `nakarat_yakin` | (i) yerinde kalsın | 42l toplu onay |
| `alt_sinif` | (i) yerinde kalsın | 42l toplu onay |
| `suzgec` | (i) yerinde kalsın | 42l toplu onay |
| `kisa_sure_h4` | (i) yerinde kalsın | 42l toplu onay |
| `ton_belirsiz` | (i) yerinde kalsın | 42l toplu onay |
| `h4_ton_disi_muhur` | (i) yerinde kalsın | 42l toplu onay |
| `kapi_disi_kavram` | (i) yerinde kalsın | 42l toplu onay |
| `ton_disi_token` | (i) yerinde kalsın | 42l toplu onay |
| `h3_etkisiz_tabaka` | (i) yerinde kalsın | 42l toplu onay |
| `geri_alinan_karar` | (i) yerinde kalsın | 42l toplu onay |
| `gelistirme_disi_6` | (i) yerinde kalsın | 42l toplu onay |
| `payda_disi_test` | (i) yerinde kalsın | 42l toplu onay |
| `kapi_dilim_kollari` | (i) yerinde kalsın | 42l toplu onay |
| `h2_tek_oran` | (i) yerinde kalsın | 42l toplu onay |
| `h3_dogrulayici_statu` | (i) yerinde kalsın | 42l toplu onay |
| `h4_sabit_bilesen` | (i) yerinde kalsın | 42l toplu onay |
| `h2_korluk` | (i) yerinde kalsın | 42l toplu onay |
| `h2_dogrulayici_statu` | (i) yerinde kalsın | 42l toplu onay |
| `allahumme` | (i) yerinde kalsın | 42l toplu onay |
| `edim_mekanik_kol` | (i) yerinde kalsın | 42l toplu onay |
| `edim_hipotezi` | (i) yerinde kalsın | 42l toplu onay |
| `aday435_ekleri` | (iii) ertele | 42l; Bekleyen 3 |
| `nakarat_sureler_arasi` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42m; örnek: sûreler arası tekrar ağı (aday 1040 ile) |
| `karma` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42n; örnek: karma mühürlerde ad eşleşmesi ('azîz 22/40) |
| `liste_disi_ilahi_cogul` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42o; önce 34 okunmamış token, sonra çoğul kapanışlar |
| `tartismali` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42p; yorum ikiliği listesi (25:59 ↔ 35:14 dahil); e_el değişmez |
| `set_disi_esma` | (ii) aday — ayrı kol, yeni ön-kayıtla | 42q; 42o ile '72 set dışı ilâhî adlar' kolu; önce tanım + sayım |
| `r_disi_lemma` | (i) yerinde kalsın (a) · O2 (b) → (ii) aday | 42r; sahte Rab taraması ('efendi' rabb: 12:41, 12:42, 12:23?) |

**Yeniden okuma tamam (42 sonucu):** (i) 24 · (ii) 17 · (iii) 1. Adaylar yalnız işaret; açılmaları kullanıcı kararıyla, yeni ön-kayıtla.
