# T2 — kümeleme uyum ajanı talimatı

Önce kümeleyici talimatını oku (kurallar ve çıktı şeması aynen geçerli):
`/home/claude/claude_kuran_okuma/tablolar/t2_tur/kaynak/TALIMAT_KUME.md`

Girdi: aynı 230 M adayı (`tablolar/t2_tur/kaynak/m_adaylar.json`) için iki bağımsız kümeleme önerisi:
`/home/claude/t2_out/kume/K1.json` ve `/home/claude/t2_out/kume/K2.json` (uyum ARI = 0,54 — sınırlar kısmen örtüşüyor).
Görev: ikisini tartarak **tek aile seti** üret.
- Aile ölçütü ölçüm altyapısıdır (ortak veri, birim, null türü, ortak açık tanım kararları), konu değil.
- İki önerinin ortak çekirdeğini koru; ayrıştıkları adaylarda adayın kendi taslağını oku ve karar ver.
- Ortak kararları iki öneriden birleştir; tekrarları ve yalnız tek adayı ilgilendirenleri ayıkla (onlar `aday_ozel_kararlar`).
- Hedef 12–25 aile, aile ≥ 3 aday; uymayanlar `TEKIL`.
- Ek alanlar: her ailede `k1_kaynak` ve `k2_kaynak` (bu aileye en çok üye veren öneri aile kodları);
  kök düzeyde `tartismali`: iki önerinin farklı ailelere koyduğu ve senin de emin olmadığın adaylar `[{"no":…, "gerekce":"…"}]`.
- Ölçüm koşma; git kullanma; depoda dosya değiştirme.

Çıktı: `/home/claude/t2_out/kume/U.json` (`"kumeleyici": "U"`). 230 numaranın her biri tam bir kez — `python3` ile doğrula.
Son mesajında yalnız: aile sayısı, her ailenin kodu-adı-üye sayısı, TEKIL ve tartışmalı sayısı.
