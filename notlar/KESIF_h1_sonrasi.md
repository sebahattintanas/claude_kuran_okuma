# H1 sonrası keşif notu (ön-kayıtlı DEĞİL)

**Etiket: keşif / betimleme.** Buradaki hiçbir sayı hüküm taşımaz, aday defterine girmez, çoklu-test paydasına
eklenmemiştir. Yeni bir test ancak ayrı karar + ön-kayıtla koşulur. Dondurulmuş betik ve TANIM değişmedi.

## 1. İşaretli kontrol sorusu (kullanıcı, 2026-12-05: "Kontrol sorusunu işaretle bakacağız")

> Aynı sûre-düzeyi dengesizlik başka sık kelimelerde de (ör. kavm, kitap, yevm) çıkıyor mu?
> Çıkıyorsa H1 Rab'a özgü bir bulgu değil, "sûreler söz dağarcığı bakımından birbirinden farklıdır"ın bir örneğidir.

Durum: **BEKLİYOR — bakılmadı.** Kelime listesi, eşleştirme ölçütü (sıklık / yayılım) ve karşılaştırma istatistiği
kullanıcı kararıyla ve koşudan önce yazılacak.

## 2. H1 ölçüsünün öteki sınıflara uygulanması (kullanıcı: "önce AR ve A içinde baksak mı")

Yöntem: dondurulmuş `esma_h14.py` içe aktarılarak (ana işlev çağrılmadan) aynı tekil veri (6133 ayet), aynı
15 tabakalı null, aynı ağırlıklı varyans istatistiği; her sınıf için P = 20.000 (p tabanı 0,00005).
Çıktı: `ciktilar/kesif_h1_siniflar.json`.

| Sınıf | Ayet | Pay | Gözlenen | Null ort. | Oran | p |
|---|---|---|---|---|---|---|
| R (Rab var, lafız yok) | 629 | 0,103 | 0,00485 | 0,00185 | 2,62 | ≤0,00005 |
| A (lafız var, Rab yok) | 1618 | 0,264 | 0,06860 | 0,02337 | 2,94 | ≤0,00005 |
| AR (ikisi birden) | 193 | 0,032 | 0,00126 | 0,00088 | 1,42 | 0,0011 |
| E (yalnız esmâ) | 134 | 0,022 | 0,00135 | 0,00037 | 3,69 | ≤0,00005 |
| 0 (hiçbiri) | 3559 | 0,580 | 0,06798 | 0,03702 | 1,84 | ≤0,00005 |
| lafız var (A+AR) | 1811 | 0,295 | 0,07749 | 0,03013 | 2,57 | ≤0,00005 |
| Rab var (R+AR) | 822 | 0,134 | 0,00681 | 0,00324 | 2,10 | ≤0,00005 |

En çok katkı veren sûreler (sınıf ayeti / tekil ayet):
- **A:** Nisâ 131/176, Tevbe 99/129, Mâide 80/119, Bakara 150/284, Âl-i İmrân 113/200, Nûr 50/64, Enfâl 51/75,
  Ahzâb 50/73, Mücâdele 22/22; alt uçta Şuarâ 6/199.
- **AR:** En'âm 18/165, Âl-i İmrân 18/200, Bakara 22/284, Zümer 8/75, Hûd 11/123, Şûrâ 6/53, A'râf 14/205;
  alt uçta Şuarâ 0/199.
- **Rab var (R+AR):** A'râf 55/205, En'âm 45/165, Hûd 35/123, Kehf 30/109, İsrâ 29/111; alt uçta Nisâ 6/176,
  Tevbe 3/129, Vâkıa 2/94, Nûr 0/64.

## 3. Ölçüm (yorum değil)

1. Sûreler arası fazla-yayılım **beş sınıfın beşinde de** var; "hiçbiri" sınıfında bile oran 1,84. R'nin oranı (2,62)
   A (2,94) ve E'nin (3,69) altında. Yani bu ölçü tek başına R'yi ötekilerden ayırmıyor.
2. A'nın yayılımını uzun Medenî sûreler taşıyor (Nisâ, Tevbe, Mâide, Nûr, Mücâdele).
3. R tanımı lafzı dışladığı için R payının Nisâ/Tevbe/Nûr'daki düşüklüğü kısmen tanımsaldı; "Rab var" (R+AR) ile
   bakınca oran 2,62 → 2,10'a iniyor ama kaybolmuyor; Nisâ 6/176, Tevbe 3/129, Nûr 0/64 yine alt uçta.
4. AR en zayıf (1,42): Rab ve lafzın birlikte geçtiği ayetler sûrelere görece düzgün dağılıyor.

Sınır: oranlar sınıflar arasında doğrudan karşılaştırılamaz (pay ve ayet sayısı farklı; varyans ölçeği paya
bağlı). Bu tablo §1'deki kontrol sorusunun yerini tutmaz, yalnız onu daha gerekli kılar.

## 4. Denetim 14 sonrası ekler ve düzeltmeler (2026-12-05; üstteki metin değiştirilmedi, bu bölüm onu düzeltir)

Bağımsız denetim tabloyu kendi tohumuyla yeniden üretti: ayet sayıları, paylar, gözlenen değerler ve 27 sûre sayısı
birebir; null ortalaması ve oranlar üçüncü anlamlı hanede aynı (AR için p 0,0008; MC hatası içinde). Dondurulmuş
betik ve TANIM değişmemiş. Hüküm: kritik yok; dört orta, altı küçük düzeltme — aşağıda.

**H1 hükmüyle ilişki.** Bu keşif §8.15'teki H1 hükmünü ('desteklendi', global eşik; zorunlu yorum sınırıyla) ne
güçlendirir ne zayıflatır ne de geriye dönük değiştirir. H1'in ön-kayıtlı okuması zaten 'yalnız sûreler arası
değişkenlik'tir; bu tablo o sınırla uyumludur.

**İzlenebilirlik.** Özgün keşif betiği kaydedilmemişti (eksik). Koşu bilgisi: tohum `default_rng([777, i])`,
P = 20.000, `esma_h14.py` SHA f94a41aa…, 2026-12-05. Denetçinin yeniden üretim betiği:
`betikler/denetim/kesif_h1_siniflar_denetim.py`. Tablodaki "≤0,00005" = taban (0 / 20.000).

**§3 md. 1 yerine:** Sûreler arası fazla-yayılım beş sınıf göstergesinin beşinde de null'un üstünde (AR'de
p ≈ 0,001, ötekilerde P = 20.000'in tabanı). Dolayısıyla bu ölçünün R'de anlamlı çıkması R'ye özgü değildir.
Oranların büyüklük sırası (E 3,69 · A 2,94 · R 2,62 · 0 1,84 · AR 1,42) yorumlanmaz: pay ve ayet sayısı farklıdır;
E'nin değerinin %42'si iki sûreden (Mülk 8/30, Meryem 15/98) gelir.

**§3 md. 2 yerine:** A'nın yayılımına en çok katkı Nisâ, Tevbe, Mâide, Bakara, Âl-i İmrân'dan gelir (toplam %31;
hepsinde A payı yüksek); alt uçta Şuarâ 6/199. ("Uzun Medenî sûreler" ifadesi geri alındı: Mücâdele 22, Nûr 64
ayettir; Mekkî/Medenî bu tabloda ölçülmedi.)

**§3 md. 3 yerine:** R tanımı lafzı dışlar; 'Rab var' (R+AR) ile bakınca oran 2,62 → 2,10. Nisâ 6/176,
Tevbe 3/129, Nûr 0/64 yine alt uçta: bu sûrelerdeki düşüklük tanımdan kaynaklanmıyor. ("Kısmen tanımsaldı"
ifadesi geri alındı.)

**§3 md. 4 yerine:** AR'de oran en küçük (1,42; p ≈ 0,001); 193 ayetle ölçünün gücü düşüktür, 'düzgün dağılım'
sonucu çıkarılamaz.

**§3 md. 5 (yeni):** Beş gösterge her ayette 1'e toplanır; sonuçlar birbirinden bağımsız değildir. '0' sınıfının
yayılımı büyük ölçüde A'nın aynasıdır (sûre payları arasında ağırlıklı r = −0,94; '0' varyansının ≈ %87'si).
R ile A payları da negatif bağlıdır (r ≈ −0,37). 'Beşinde de var' beş ayrı bulgu sayılmaz; baskın tek eksen lafzın
(A) sûreler arası dağılımıdır.

**§1'e ek (tam söz: KARARLAR md. 36).** Kontrol sorusu ön-kayıtla koşulacaksa koşudan önce yazılması gerekenler
(denetçi önerisi; hiçbiri kararlaştırılmadı):
1. Kelime kümesi elle değil mekanik kuralla (ör. ayet-varlık sayısı 629'a ya da 822'ye en yakın K lemma/kök);
   kavm/kitap/yevm ancak kural seçerse girer.
2. Birim: lemma mı kök mü; aynı tekil 6133 ayet, aynı 15 tabaka.
3. Hedef: R mi (lafız dışlamalı), 'Rab var' mı; kontrol kelimelerine lafız dışlaması uygulanacak mı.
4. İstatistik: oran kullanılamaz; R'nin kontrol dağılımındaki sırası ya da standartlaştırılmış ölçü — tek birincil.
5. Karar kuralı, eşik ve iki yön için okuma cümleleri önceden.
6. Çoklu test paydasına (1040) eklenecek mi, betimleyici mi kalacak.
7. Kontrol kelimeleri A payına göre koşullanacak mı.
8. Koşu düzeni: betik + SHA dondurma, yapay veride deneme, tek koşu, bağımsız denetim.

**Körlük kaybı (kayda geçer).** Bu tablo görüldüğü için: bütün sınıflarda fazla-yayılım olduğu, R'nin gözlenen
değeri ve katkı sûreleri, A/0 aynası artık biliniyor; kavm/kitap/yevm anıldı ve bu kelimelerin sûre dağılımı
okumadan tanınıyor. Kontrol testi koşulursa **"körlük kısmen bozuk"** etiketiyle ön-kaydedilir.
