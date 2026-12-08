# Mercek Oturum 22 — kapanış (2026-12-08): kripto hattı — Aile 3 Aşama 1 ön-kayıt kararları (md. 106–113); anahtar denetimi onarımı; kör "hangi sûre?" aracı

Oturum adı kuralı (md. 91a): bu oturum **22** (`OTURUM_NO.txt` 21 → 22, d5b8665). Aynı gün paralel çalışan sabah hattı **Mercek Oturum 23** (md. 92–105) — bu not o oturumun işini kapsamaz.
Hat: md. 91c — kripto kararları bu oturumda doğrudan soruldu. Kararlar **md. 106–113** (bu oturum). Sıradaki madde numarası: KARARLAR'ın sonundan + 1 (yazmadan önce `git pull` ve yeniden denetim; paralel hat var).

## Yapılan
1. **Okuma 2 bekleyen 2 — kör "hangi sûre?" sınaması aracı** (0a6f88c): `betikler/kor/kor_api.py`'ye `sure_tahmin` (yalnız kural özeti paket sürümü, her tekrar geçmişsiz çağrı) ve `puanla`
   (API'siz; hedef sûre yalnız yerelde) kipleri. Ayrıştırıcı yapay yanıtla sınandı; API çağrısı yapılmadı. Kullanıcı kendi anahtarıyla koşar. Kural özeti son sürümü Q-32/33, tekrar sayısı Q-31 bekliyor.
2. **Okuma 2 bekleyen 3 — anahtar denetimi:** denetçi `rapor_anahtar_taban_2.md` (c515ab0): 4 değişiklikli araç onarımı yeniden uygulandı (tohumdan bağımsız çıktı); 23 sınıflanmamış
   BOZUK sınıflandı (13 yanlış pozitif, 8 etkisiz / eski sürüm, 2 etkili: `kavram_uzayi.py` `امن` / `ايي` → İman / Âyet çekirdekten düşüyor).
   - **Temsilci onayı (md. 58c yetkisiyle):** `anahtar_denetim.py` onarımı (c515ab06; SHA 061f8835…3fd8 → 946a0669…4cf8); öneren ve denetleyen aynı rol, onay mekanik diff/SHA kanıtına dayanır;
     yönetici koşulu denetledi (commit'te kaynak betik yok). Kayıt: YAPILACAKLAR (af0dadd).
   - Temsilci yükseltti → sabah kuyruğu: **Q-34** taban 70 → 221 (Seviye 2), **Q-35** kavram uzayı hatası (Seviye 3) (81da364). Not: sabah hattı md. 104 Ek ile tabanı 258'e çevirdi.
3. **Aile 3 Aşama 1 ön-kaydı** (`notlar/ONKAYIT_aile3_asama1.md`, sürüm 0 → 3.5, DONDURULMADI; betik `betikler/aile3_t3.py` sürüm 3.2, SHA 63a2b1d4…, Kur'an kipi kapalı):
   kriptolog yazdı; her sürüm denetçi (`notlar/denetim_okuma_sonu/rapor_aile3_asama1_0.md` … `_7.md`; son: **GEÇER**) ve matematikçi (`notlar/ekip_masasi/aile3_asama1/matematikci_1.md` … `_6.md`)
   incelemesinden geçti. Önemli bulgular: M1 (kök-kalıp biçimbilimli yapay dilde Markov-2 öz-vekil yanlış alarm 0,37 / 1,00); komşu sözcük uyumunun iki null'u birlikte yanıltması;
   K6 (kafiye yerinde) gücünün ≈ 0 olması; betikte NaN → "desteklendi" hatası (düzeltildi).
4. **Kararlar (kullanıcı, AskUserQuestion; çoğu ekip eğiliminden farklı — bedeller kartlarda ve kayıtta):**
   - md. 106: T3 yakın mesafeleri — "(c) İkinci karşılaştırma" (sözcük karıştırma null'u, kesişim); "(c) Her aşama ayrı aile" (α_T3 0,05; **md. 71c/e değişti**); md. 78 güç cümlesi "(b) aynen" (çelişki notuyla).
   - md. 107: kırılgan etiketi "(b) md. 28g aynen" (kapıya 8. koşul). md. 108: "(c) Aynı ya da katı periyot". md. 109: "(b) Komşu tür korunarak".
   - md. 110: T4 "(b) Hiç hesaplanmasın" (md. 78 kısmi sapma); "(a) Tek model". md. 111: kafiye "(b) Kafiye yerinde tutularak" (güç ≈ 0 uyarısı kayıtta).
   - md. 112: ham kol "(a) Koşulmasın"; kapı ölçütü (iii) "(c) Yalnız raporlansın" (bedel: yanlış alarm ≈ 0,096'ya kadar görünmeyebilir; rapor cümlesi kayıtta). md. 113: V paketi "(a) Toplu onay".

## Dersler
- Kart sorulmadan önce denetçi + matematikçi incelemesi işe yaradı: Kart 10, 11, 6 ve 12 en az bir kez yanlış ya da eksik iddiayla gitmek üzereydi (ör. "(c) kaçırmaz", "gösterdi" ↔ öngörü).
- Sade cümlelerde öngörü "biliyoruz / gösterdi" diye yazılmamalı (Z-5, Z-7); "bekleniyor (öngörü, ölçülmedi)".
- Kapı sonucu görülmeden tasarım kusurunu aritmetikle bulmak (eski sentetik çıktıların yeniden okunması), ~20 saatlik koşu + sapmadan daha ucuz.
- Paralel hat: her KARARLAR yazımı `git pull` + son madde no denetimi ile (`test "$N" = …`) yapıldı; çakışma olmadı.
- `.claude/agents/` rol kartları oturum ortasında ajan türü olarak yüklendi; öncesinde general-purpose + rol kartı okuma yolu kullanıldı.

## Bekleyen (sırayla)
1. **Aile 3 Aşama 1 dondurma ön şartları** (ön-kayıt §17 sonu): md. 113'ün sürüm 4 metninde işlenmesi; matematikçinin sürüm 3.5 incelemesi; denetçi Ö-20 / Ö-21 / Ö-22;
   sürüm 4 betiği (kapı dilleri D3c / D3v / heterojen, md. 112b karar kuralı, V-8 + Δz_P, K5 / K6 / K7 kodu, Kur'an kipi); K5 alan adı; **K7 listesi (dilbilimci, sonuç görülmeden)**;
   sürüm 4 denetimi; kapı koşusu (≈ 20–21 saat) ve güç ölçümü (≈ 30–36 saat) — kullanıcının makinesinde ya da uzun oturumda; karıştırılmış gerçek iskelet denemesi sorusu;
   Mod C bilgi sorusu; parmak izi; **dondurma kartı (Seviye 3)**. Gerçek koşu T2'den sonra (md. 71c). Açık ön-kayıt kotası: Okuma 2 şeması + Aile 3 Aşama 1 = 2 (dolu).
2. **Anahtar denetimi tabanı:** taranan 83654 / taban 83629 (+25, ön-kayıt metnindeki yeni Arapça dizgiler), BOZUK 258 = 258. Sürüm 4 betiği yazıldıktan sonra tek seferde yenilenir (Seviye 1).
3. **Q-35** (kavram uzayı İman / Âyet hatası, Seviye 3) sabah kuyruğunda; okuyucu sayfasındaki "Allah'a en yakın kavram KÜFÜR" cümlesi bayrak gelene dek yanıltıcı.
4. Okuma 2 bekleyen 4: şema §8 betikleri (bu oturumda başlanmadı).
5. K-4 / K-5 ertelenmiş; ELS ayrı aile (md. 106b), açılmadı.

## Yeni oturum için
`notlar/OTURUM_NO.txt`'i bir artır (şu an 23; paralel hattı denetle), commit + push, başlık "Mercek Oturum NN". Sonra bu not, `notlar/ONKAYIT_aile3_asama1.md` §0 günlük + §17,
KARARLAR md. 106–113. Kripto hattının ilk işi: kriptoloğa sürüm 4 (md. 113 + Ö-20…22) ve sürüm 4 betiği; dilbilimciye K7 listesi; ardından denetim ve kapı koşusu planı (kullanıcıyla).
