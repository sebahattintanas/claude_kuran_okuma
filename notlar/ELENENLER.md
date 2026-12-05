# ELENENLER — analiz dışı bırakılan her şeyin etiketli kaydı

Kullanıcı kararı (2026-12-05, karar defteri md. 27): **"tüm elediklerimiz ayrı bir etiketle çalışma sonunda kalsın ve tekrar bakalım."**
Kural: hiçbir ayet, token, kavram ya da kol sessizce düşmez. Bir tanım kararı bir şeyi ana analizin dışında bırakıyorsa buraya
etiketiyle, sayısıyla ve kaynağıyla yazılır; veri dosyasında silinmez, işaretlenir. Çalışma sonunda bu liste baştan sona yeniden okunur.
H1-H4 betikleri dondurulurken her etiketin ayet / token listesi `tablolar/elenenler.json` olarak üretilir (betik çıktısı; elle değil).

| etiket | ne elendi | sayı | nereden elendi | karar / kaynak |
|---|---|---|---|---|
| `nakarat_tekrar` | 'tam' kalıbı sûrede daha önce geçmiş ayetler (md. 28b) | 103 ayet (7'si mühürlü, hepsi Şuarâ) | ana analiz (duyarlılık kolunda geri gelir) | §8.14-1; `tablolar/nakarat_katmani.json` |
| `nakarat_yakin` | bir iki kelimesi değişen yakın tekrarlar | 96 ayet | nakarat sayılmadı (veride kalır) | denetim 5 |
| `nakarat_sureler_arasi` | sûreler arası birebir yinelenen ayetler | 178 ayet (esmâlı 7) | ön-kaydın 'sûre içi' tanımının dışında | denetim 5 |
| `muhur_eoto_fazla` | lemma eşleşmesiyle mühürlü görünen ama el kararıyla ilâhî olmayan kapanışlar | 700 ayet | mühür tanımı (e_el) | §8.9; md. 27a |
| `ton_disi_token` | mühür penceresindeki ilâhî OLMAYAN esmâ lemmaları | sayılacak | ton hesabı | md. 27b |
| `karma` | karma tonlu mühürlerin tamamı (celâl+denge 15, celâl+cemâl 14, cemâl+denge 11; tekil veri) | 40 ayet | H2 tablosu | §4.3; md. 28d (md. 26 (6) geri alındı) |
| `ton_belirsiz` | belirsiz tonlu mühürler | 6 ayet | H2 tablosu (duyarlılıkta dengeye katılır) | §4.3 |
| `sinif_AR_E_0` | H2 tablosuna girmeyen sınıflar (AR, E, 0) | AR 193 · E 134 · 0 3563 ayet (mühürlü olanları sayılacak) | H2 tablosu | §5 H2; md. 26 (6) |
| `bantsiz` | beş kapı kavramından hiçbirini taşımayan ayetler | 4311 ayet (%70) | H3 istatistiği ve null'ı | §4.4; md. 26 (8) |
| `kapi_disi_kavram` | kapı testinde anlamlı kalmayan kavramlar | 30 kavram (eşiğe en yakın: tekzib, mağfiret kökü, insan, hudûd) | bant hesabı | §8.12; `ciktilar/aday435_kapi.json` |
| `liste_disi_ilahi_cogul` | lemması 72'lik sette olmayan ilâhî çoğullar | 19 token (+34 okunmamış aday) | esmâ sayımı (bütün tanımlar) | md. 21; `tablolar/esma_denetim_etiket.json` |
| `set_disi_esma` | esmâ setinde olmayan ilâhî adlar ('azîm 56:74/96, zü'l-celâl 55:27/78 …) | sayılmadı | esmâ sayımı | §4.2 "bilinen eksik"; denetim 5 |
| `allahumme` | vokatif Allâhümme | 5 token (4 ayetin sınıfını etkiler) | a bayrağı ve K0 çapası | §4.1; 435_ek §5 |
| `tartismali` | kullanıcı kararıyla 'degil' kalan tartışmalı tokenlar | 5 token | e_el ilâhî kümesi | md. 13, 20b |
| `suzgec` | otomatik konum süzgeci (eşiği geçemedi) | 77 uyuşmayan token | ana tanım (duyarlılık kolunda kalır) | §8.7 |
| `kisa_sure_h4` | 10 ayet ve altındaki sûreler | 19 sûre | H4 duyarlılık kolu (ana analizde kalır) | md. 27 (11) |
| `edim_hipotezi` | edim ek ön-kaydı H-e1 | aday — doğrulanmadı | doğrulanmış bulgular | `ONKAYIT_esma_edim*.md` |

Kapanan: `kisa_ayet_muhur` — üçten az içerik kelimesi olan 27 mühürlü ayet ELENMEDİ (madde 4c: 'varsa en çok son üç'); mühürlü sayılır.
