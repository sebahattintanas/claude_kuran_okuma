# Ölçüm aracı farkları — tanım notları (KARARLAR md. 54k, 2026-12-06)

Bunlar morfoloji HATASI değil, ölçüm tanımının sınırları. Her biri tek tek karara bağlanmadı (kullanıcı kararı "A"):
ilgili bir analiz bu alanı kullanırsa, o analiz notta yazan duyarlılık kolunu taşır. Morfoloji hataları ayrı:
`tablolar/morph_duzeltme.json` (26 kayıt; md. 55k ile 30 — 4:171, 5:77 تغلوا 2D → 2MP).

| # | fark | ne sayılıyor / ne kaçıyor | kullanan analizde gereken | kaynak |
|---|---|---|---|---|
| 1 | lâ NEG / PRO tutarsızlığı | morph nehy 'lâ'yı kimi yerde NEG etiketliyor. Tarama: NEG 'lâ' + meczûm fiil 114 yer, NEG 'lâ' + te'kid nûnlu fiil 30 yer; okunarak doğrulanmadı (yalnız 3:176, 3:180, 3:188 düzeltildi) | edim / kip sayımında 'PRO' iki tanımla: morph ve morph + bu taramanın te'kid nûnlu 30'u | devir_3_179 md. 7, devir_3_200 md. 6 |
| 2 | 'em' CONJ, 'keyfe' INTG | 'em' munkatı'a (soru) ile muttasıla (atıf) ayrılmıyor; 'keyfe' hep soru | soru edimi sayımında 'em' iki yönde | devir_4_70 md. 6 |
| 3 | م fâsılasında kırılma ölçütü | 3:155 kırılma, 3:172 / 3:174 / 3:176 kırılmasız — aynı fâsıla geçişine farklı hüküm; fâsıla geçişinde 'KAFİYE KIRILMASI' işareti kimi ayette hiç yok (4:12, 4:25, 4:27) | kafiye kırığı sayımı yalnız ölçüm alanından, el notları karıştırılmadan | devir_3_179 md. 7; devir_4_28 md. 5 |
| 4 | harekesiz sayım 'qâtilû' / 'qutilû' | harekesiz kalıp etken / edilgen ayırmaz | harekesiz kalıp sayımında edilgen ayrımı gerekirse lemma + PASS ile | devir_3_179 md. 7 |
| 5 | söz / yazma içeriğindeki emir | ayetin edimine sayılıyor (söz içi emir = ayet emri) | edim sayımı iki kol: tümü ve söz dışı | devir_4_70 md. 6 |
| 6 | mecrur özel adlar aktör | 'li-mûsâ', ''alâ fir'avn' gibi mecrur PN aktör sayılıyor | aktör sayımı iki kol (O11 mecrur ilgi aktörü ile birlikte) | devir_4_70 md. 6 |
| 7 | nakarat3 ↔ harekesiz sayım | lemma iskeleti (nakarat3) ile harekesiz yüzey sayımı farklı küme veriyor | nakarat analizinde nakarat3 esas, harekesiz sayım yalnız okuma notu | devir_4_28 md. 5 |
| 8 | 'bağ: YOK' ↔ lemma bağları | ölçüm satırındaki bağ alanı kök düzeyinde; lemma bağları görmüyor | bağ sayımında lemma iskeleti (lemma_iskelet.json) | devir_4_28 md. 5 |
| 9 | ''ve'llâhu X' + CONJ | hâl / isti'nâf 've'si CONJ etiketli (3:189 vb.) | 've' türüne dayanan sayımda not | devir_3_200 md. 5 |
| 10 | esma_kayit 'degil' adların mühüre sayılması | ÇÖZÜLDÜ: mühür e_el'den sıfırdan (md. 27 4a); eski 'muhur' alanı kullanılmaz | — | devir_3_200 md. 7 |
