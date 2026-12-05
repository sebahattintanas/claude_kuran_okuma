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
