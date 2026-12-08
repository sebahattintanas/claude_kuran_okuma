# Kriptolog — `betikler/aile3_t3.py` sürüm 4 iş planı (dondurma ön şartı 3, a–e)

2026-12-08, kriptolog, Mercek Oturum 24. Ön-kayıt: `notlar/ONKAYIT_aile3_asama1.md` sürüm 4 (metin). **Kod yazılmadı; bu bir plandır.**
Başlangıç: betik sürüm 3.2, 775 satır, SHA256 `63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22`.
Bu plan yazılırken Kur'an verisi okunmadı. Yalnız arayüzlere bakıldı: `aile3_taban.kuran_akis` imzası, `mt_sentetik.py` sınıf ve işlev başlıkları, `d3.json` üst anahtarları.

**Güncelleme — ön-kayıt sürüm 4.1 (2026-12-08, kriptolog, Mercek Oturum 24; kod yok):** KARARLAR md. 115 (K5 girdisi), md. 116 (K7 ölçütü) ve matematikçi kart 7'nin bağlayıcı
B1–B7 maddeleri ön-kayıtta tek tanımla yazıldı (§6.2, §8.1, §8.2, §9.2 ortak kural 8). Plan buna göre güncellendi; kod bu tanımları izler, tanım ön-kayıttadır (çelişkide ön-kayıt
geçerlidir). K7 taslak listesinden yalnız anahtar adları ve uzunluk okundu.

## Genel kurallar
- Varsayılan komut satırı yolları **bayt eşit** kalır (sürüm 1–3.2 duman çıktıları yeniden üretilir). Yeni işler yeni kiplerdedir: `--kapi`, `--guc`, `--kuran`.
- Kapı, güç ve Kur'an kipleri kesişim biçimini ve karıştırma kipini komut satırından almaz, betik sabitlerinden alır (`KARAR_KESISIM`, `KARAR_KARISTIRMA`). Yeni sabitler:
  `KARAR_KAPI` ((i) + (ii) + V-7; (iii) betimleme, eşik 0,179), `KARAR_K5 = ("nakarat3", "rol_ilk", "tekrar")` (md. 115; ilk geçiş kalır),
  `KARAR_K7 = "b"` (md. 116; girdi donmuş listenin `liste` anahtarı).
- **Tohumlar (B5):** bütün tohum demetleri tek bir yardımcıdan (`tohum(*bilesenler)`) geçer: her bileşen Python `int` ve 1 ≤ bileşen < 2³² assert'i; ρ·1000 + 1 = `int(round(ρ·1000)) + 1`;
  `TohumKaydi` tekilliği **tam demet** üzerinden tutar (Kur'an, kapı ve güç kipleri). Öz-sınamanın iç tohumları (bayt eşitlik) bu kuralın dışında kalır.
- **Çekiliş düzeni (B5, S7-1):** vekiller 250'lik partilerle (B = 999 → 250, 250, 250, 249; B = 99 → tek parti), parti içi sıra sabit. Skaler çekilişler (D3v lognormal boyları dahil)
  tek tek; `size=k` ile toplu çekip kesmek yok.
- Ham kol (K3) kodu yazılmaz (md. 112a). T4 yazılmaz (md. 110a). Bunlar öz-sınamada "yok" olarak denetlenir.
- Kur'an kipi **yazılır ama çalıştırılmaz**. `--kuran` dondurma ve koşu kararı gelene kadar durur (`AILE3_A1_KOSU_ONAYI` + parmak izi denetimi).

## Sıra ve işlevler

**0. Hazırlık: sentetik üreteçlerin bağlanması (≈ 60 satır).**
- `mt_sentetik_yukle()`: `notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik/mt_sentetik.py`'yi `importlib` ile yükler, SHA'sını sabitle karşılaştırır (§3.1).
- Kök 777 tohumları ve `hash(kos)` tabanlı tohum kapıda kullanılmaz (§8.2 D3c kural 1). Bu yüzden üreteçlere rng dışarıdan verilir; modülün kendisi değiştirilmez.

**1. (a) Kapı dilleri (≈ 220 satır).**
- `dil_ornegi(dil_no)`: dil örneği `[.., 94, dil_no, 1000]` (D3 = 3, D3b = 4, D3c = 5).
- `D3c` (D3'ün parametreli eşi): kök sayısı 2000, işlev sözcüğü oranı 0,25, ters KALIP ağırlıkları, §8.2'deki ÖNEK / SONEK tabloları, uyum olasılığı 0,5.
  `mt_sentetik.D3` bu değerleri sabit kodladığı için (3000 kök, 0,30, modül düzeyi tablolar) alt sınıfla değil, parametreli yeniden yazımla kurulur.
- `het_kosulu(gamma)`: `mt_sentetik.het_metinler` (γ 0,15 / 0,3) kök 94 tohumuyla.
- `iskelet_izdusumu(L, wl)`: k = 8 koşulu. Sabit 28 → harf tablosu (§8.2 (2)), `aile3_donusum.json` `iskelet` alanı, ن / ي / ق için sözcük sonu kuralı, 19 sembol.
- `d3v_bolutle(tokenlar, r)`: K6 kol kapısı. Çekilişler sırasıyla: rejim, ayet boyları (sürüm 3.5 tek tanımı, ölçü boşluksuz ve sonek eklenmeden önceki harf), kafiye soneki, ekleme.
  Boy çekilişleri skaler, tek tek (`rng.lognormal(math.log(medyan), lss)`); boy çekilişi sayısı = ayet sayısı assert'i. Ayet sınırları token indisiyle tutulur; sonek ekleme
  sınırları kaydırmaz; K6 null'larının ayet boyu n_v sonek eklenmiş boydur (kart 7 Öneri 2). Markov modeli sonek eklenmiş akıştan kurulur.
- `kapi_metni(k, i)`: tek giriş noktası. Koşul no ve tekrar no alır, `(akış, token sınırları, ayet sınırları | None)` döndürür. Tohum şeması §8.2: alt 1–5.

**2. (b) Kapı koşucusu ve karar kuralı (≈ 200 satır).**
- `kapi_kosul(k)`: R0 = 500, her null B = 99, `kat_P`, `komsu_sinif`, `kenar_sabit`. K6 kol kapısında (k = 9) K6'nın iki null'u kullanılır, bu yüzden 4. adıma bağlıdır.
- `kapi_karar(sayimlar)`: (i) ≤ 37 / 500 · (ii) **tam sayı biçimi (B1): `5 * sum(r_kesisim + 1) >= 234 * n`**, r_∩ = max(r_M, r_S), n = koşulabilen tekrar sayısı, eşik n'e göre
  yeniden hesaplanmaz, kayan nokta karşılaştırması yok · V-7 (koşulamayan > 5 ise düşer). (iii) yalnız `"iii_asildi"` işareti olarak yazılır (`kat_P` biçimi), karara girmez;
  eşik yazılı 0,179, n < 500'de değişmez; m_P^X = simetrik z'nin koşulabilen tekrar ortalaması (B2).
- `v8_betimleme(...)`: (iii) aşıldığında yazılır. İçeriği (ön-kayıt §8.2 "V-8 tek tanımları"):
  (a) **iki yönlü** %95 Clopper–Pearson, `beta.ppf(0.025, x, n-x+1)` / `beta.ppf(0.975, x+1, n-x)`, uçlar 0 / 1, n = 500 (B4);
  (b) Δz_P = `z_ort_P2..25`(d3b) − `z_ort_P2..25`(d3), P = 2..25; `dmin.*` alanları kullanılmaz; girdi SHA'ları 625e5d58… / 4a3b2ce9… denetlenir; vektörün serileştirme biçimi kodda
  sabit, SHA'sı kapıdan önce ön-kayda yazılır; m_P^S ile işaretli Pearson, 24 P, **p değeri yok** (B3);
  (c) örtük tek null boyutu 1 − Π_P [Φ(c − m_P) − Φ(−c − m_P)], c = `norm.ppf(1 - (1 - 0.95**(1/24))/2)` (= 3,0708; sabit sayı yazılmaz, formülden hesaplanır ve 3,0708'e yuvarlandığı
  öz-sınamada denetlenir) (B7).
- Çıktı `ciktilar/aile3/t3_kapi_onkayit.json`: her koşulda `karistirma` ve `kenar_sabit` alanları zorunlu; süre ayrı `.gunluk.json` dosyasına gider.
- **Ara kayıt:** her tekrar bitince satır dosyaya eklenir (≈ 20 saatlik koşu). Yarıda kesilen koşu aynı tohumla kaldığı yerden sürer. Bu "yeni tohumla yeniden koşma" değildir;
  kural ön-kayda bir cümleyle yazılmalı (aşağıda soru 4).

**3. Güç koşucusu (§8.3; ≈ 80 satır).** `guc_kosul(dil, sema, rho)`: R = 200, B_güç = 99, kök 94 alt 11–15; **tek yönlü** Clopper–Pearson alt sınırı `beta.ppf(0.05, x, n-x+1)` ≥ 0,80
(B4; n = 200, koşulamayan güç tekrarı başarı sayılmaz; `binomtest(...).proportion_ci` kullanılmaz). Çıktı `t3_guc_onkayit.json`.

**4. (c) Kollar K5 / K6 / K7 (≈ 280 satır).**
- `kesimli_parcalar(sure_ayetleri, cikan)`: K5 / K7. Kesim = çıkarılan ayetler arasında kalan bitişik ayetler. Yalnız boş olmayan kesim numara alır, k sayımı çıkarmadan **sonra**,
  harfi olan kesimler üzerinden; (s, k) `parca_no` (Ö-8).
- **Havuzlama (B6):** c_d = Σ_k eşleşme_k(d) / Σ_k (n_k − d)⁺ tam sayı toplamlarıyla (kesim başına ortalama yok); Markov üçlüleri yalnız kesim içinden (çıkarılan ayetin iki yanını
  birleştiren üçlü yok); her d için gözlenen ve vekil paydaları eşit (assert); bir d'de Σ(n_k − d)⁺ = 0 → koşulamadı (assert); n_k < 3 vekil = gözlenen; Kur'an kipinde `kenar_sabit` yok.
- `k5_cikan(nakarat_json)`: **md. 115:** `nakarat3` → `ayet` sözlüğü → `rol_ilk == "tekrar"` olan ayetler (ilk geçiş `temsilci` kalır; `nakarat2`, `rol_son`, `temsilci_ic`,
  `ic_gecis` kullanılmaz). Dosya SHA'sı `e77b7c40…acbd1f2` denetlenir.
- `k7_cikan(liste_json)`: **md. 116:** dilbilimcinin **donmuş** listesi; biçim taslakla aynı varsayılır: üst anahtar `liste`, öğe alanları `ayet`, `tur`, `oge_sayisi`, `ornek_ar`,
  `ornek_kaynak`, `gerekce` — kod yalnız `ayet` alanını okur (`secenek_a`, `secenek_c` okunmaz). Donmuş dosyanın ve `betikler/aile3_k7_liste.py`'nin (00f83fe9…) SHA'sı parmak izinden
  denetlenir. Taslak (`aile3_k7_liste_TASLAK.json`, fc097bb3…) Kur'an kipinde kabul edilmez. Donmuş liste yoksa geri çekilme kuralı uygulanır ve kayda yazılır.
- `markov_kopru(P, x_son2, n, r)`: K6 Markov tarafı. Ayet ayet üretim, ayetin son 2 harfine koşullu, geri yönde mesaj hesabıyla kesin örnekleme.
- `ayet_ici_komsu_sinif(...)`: K6 sözcük tarafı. Komşu sınıf karıştırma ayet içinde yapılır; ayetin son tokenı yerinde kalır.
- `kol_tablosu(sonuclar, k7_var, k6_kapi)`: Tablo A–D'yi ve ek cümleleri §9.2'deki cümle kuralıyla üretir.

**5. (d) Kur'an kipi (≈ 170 satır; yazılır, çalıştırılmaz).**
- `kuran_parcalari()`: `aile3_taban.kuran_akis("rasm2")` ve `("iskelet")` çağrılır. Bunlar `(sûre, ayet, token)` verir, ayet sınırları da buradan gelir.
  Eşik ≥ 101 harf, 104 sûre (sûre sayısı assert edilir). Akış ve girdi SHA'ları §3.1 ile karşılaştırılır.
- Komşu sınıf harf indisleri rasm-2 tip listesinden karakterle (ا ل و ف ب) kurulur.
- `TohumKaydi`: Markov 31, sözcük 32, kol, s, (k). Bütün tohumların tekilliği assert edilir. Ayrıca `D_MIN == 1`, `KARAR_*` sabitleri ve ortam (§12) assert edilir.
- `parmak_denetimi()`: `tablolar/aile3_t3_parmak.json` yoksa ya da tutmazsa durur.

**6. (e) Öz-sınama ve bayt eşitlik (≈ 350 satır).** Öz-sınama her adımla birlikte yazılır; sona bırakılmaz.

## Öz-sınamalar (`oz_sinama_4_*`; hepsi sentetik, Kur'an verisi okumaz)
1. **Üreteç sadakati:** M1'in kendi tohumlarıyla bağlanan D3 / D3b, `mt_sentetik` çıktısını bayt eşit üretir. D3c'nin D3 parametreleriyle çağrılan hâli D3'ü bayt eşit üretir.
2. **D3c parametreleri:** ağırlık listesi ters ve toplamı 1; ÖNEK / SONEK tabloları §8.2 ile aynı; kök sayısı 2000.
3. **İskelet izdüşümü:** 28 harfin eşlemesi birebir; ن / ي / ق sözcük sonu kuralı elle örnekle; token sınırları korunur; 19 sembol.
4. **D3v:** denetçi rapor 7'nin elle örnekleri birebir tutmalı.
   - [3, 5, 4, 6, 2, 7, 3] harflik tokenlar ve L = 10, 9 → 2 ayet, 2 boy çekilişi.
   - [4 × 10] ve L = 9, 9, 9 → 3 ayet (3 / 3 / 4 token).
   - Rastgele çok örnekte boş ayet çıkmaz ve her ayet ≥ 8 harftir. Çekiliş sırası değişince akış değişir (sıra denetimi).
5. **Kapı karar kuralı:** yapay sayımlarla sınırlar denetlenir. (i) 37 geçer / 38 düşer; (ii) tam sayı biçimi n = 500'de Σ = 23 399 düşer / 23 400 geçer, ayrıca Σ = 23 384 / 23 385
   penceresinde kayan nokta formülüyle (0,46769) ayrıştığı gösterilir (kart 7 Öneri 8); n < 500'de eşik aynı; V-7 5 geçer / 6 düşer.
   (iii) işareti `kat_P` biçiminde (7 / 14 evet, 14 / 21 hayır) yazılır ve kararı değiştirmez.
6. **Tohum şeması:** alt 1–5 ve dil örneği (1000) çakışmaz; kapı, güç ve Kur'an tohum kümeleri ayrıktır. Yapay bir çakışmada (iki aynı demet) `TohumKaydi` assert'i tetiklenir;
   float, 0 ya da ≥ 2³² bileşen reddedilir (B5; kart 7 Öneri 8).
6b. **Clopper–Pearson ve örtük boyut:** 170 / 200 → 0,8021, 169 / 200 → 0,7966 (tek yönlü); iki yönlü aralığın x = 0 / x = n uçları; c = 3,0708 (B4, B7).
6c. **Δz_P:** girdi SHA'ları tutmazsa durur; yalnız `z_ort_P2..25` okunur; çıktı 24 öğeli (B3).
7. **K6 köprüsü:** son 2 harf sabit, boy doğru. Küçük alfabe ve kısa ayette tam sayımla karşılaştırma: örnekleme dağılımı Markov olasılığıyla orantılı mı (ki-kare, sabit tohum).
8. **Ayet içi komşu sınıf:** ayet son tokenı yerinde kalır, ayetler arası geçiş olmaz, komşu sınıf çift sayıları korunur.
9. **Kesimler:** baştaki, sondaki ve ardışık çıkarılan ayetler boş kesim üretmez ve numara almaz; (s, k) tekil. Havuzlu c_d tam sayı toplamlarıyla elle hesapla eşit;
   kesimler arası üçlü sayılmaz; paydalar gözlenen = vekil (B6).
10. **Tablo A–D:** üretilen 18 satırın cümleleri ön-kayıt §9.2 metniyle bayt eşit (program karşılaştırması).
11. **Kur'an kipi, sahte sağlayıcıyla:** `kuran_akis` arayüzünde sentetik "ayetli metin" veren bir sahte sağlayıcıyla Kur'an yolu uçtan uca çalışır. SHA denetimleri sahte kipte atlanmaz,
    beklenen hatayı verir. `--kuran` gerçek veriye dokunmadan durur.
12. **Geriye uyum:** sürüm 1–3.2 duman çıktıları bayt eşit; `oz_sinama` … `oz_sinama_3_2` aynen geçer.

## Tahmini büyüklük (kestirim)
Eklenecek kod ≈ 1 300–1 450 satır (öz-sınamalar dahil); betik ≈ 2 100–2 250 satır olur. Tek dosyada kalırsa denetim zorlaşır.
Seçenek: kapı dilleri `betikler/aile3_t3_kapi.py` adlı ayrı bir modüle alınır; ikisi de parmak izine girer (soru 1).
Yazım süresi: 2–3 oturum (kestirim). Denetçi denetimi buna ek.

## Açık teknik sorular (yönetici ve gerekirse matematikçi / denetçi için; kullanıcı kararı değil, ayrıca belirtilenler hariç)
1. **Dosya bölme:** tek dosya mı, yoksa `aile3_t3.py` + `aile3_t3_kapi.py` mı? Kriptolog eğilimi iki dosya.
2. **`mt_sentetik.py` yeri:** `notlar/` altından SHA denetimiyle mi yüklenecek, yoksa `betikler/`'e bayt eşit kopyası mı alınacak?
   Kopya alınırsa iki SHA tutulur. Kriptolog eğilimi: yerinden yüklemek, tek kaynak.
3. **Örtük tek null boyutunun formülü (V-8 eki):** KAPANDI — ön-kayıt sürüm 4.1 §8.2 V-8 (c) (B7; varsayımlar yazılı).
4. **Ara kayıt ve kaldığı yerden sürme:** kesilen koşu aynı tohumla sürer. Ön-kayda "aynı tohumla sürme, yeni tohum değildir" cümlesi eklenmeli mi?
   Bu bir metin ekidir; Seviye 1 mi Seviye 2 mi olduğunu temsilci / yönetici sınıflar.
5. **Paralel çalışma:** her tekrar kendi tohum akışını kullandığı için çok çekirdekte sonuç değişmez. Sonuçlar tekrar no'suna göre sıralanıp yazılır.
   Ortamda kaç çekirdek var? Süre (≈ 20–21 saat, tek çekirdek kestirimi) buna bağlıdır.
6. **Kapı koşusunun zamanı:** kapı kodu (adım 0–2 ve K6 köprüsü) Kur'an kipinden önce denetlenip kapı koşusu Kur'an kipi yazılırken başlatılabilir mi?
   Ön şart listesi bugün "betik denetimi → kapı" sırasını varsayıyor. Bu bir sıra kararıdır (yönetici; usul değişikliği sayılırsa kullanıcı).
7. **K7 listesinin biçimi:** taslak biçimi biliniyor (`liste` anahtarı, öğede `ayet` alanı; md. 116). Kalan: dilbilimci donmuş dosyanın adını ve biçimini (taslakla aynı mı)
   sabitler; denetçi incelemesinden sonra donar. K7 kodu yalnız `ayet` alanına bağlıdır.
8. **K5:** KAPANDI — md. 115, `KARAR_K5 = ("nakarat3", "rol_ilk", "tekrar")`.
9. **Δz_P kaynağı:** KAPANDI — ön-kayıt sürüm 4.1 §8.2 V-8 (b) (B3); dosya SHA'ları §3.1'de. Kalan yalnız vektör SHA'sı (betik sürüm 4, kapıdan önce).
10. **Matematikçi kart 7 B1–B7 (bağlayıcı):** ön-kayıt sürüm 4.1'de tek tanımla yazıldı (B1, B2 §8.2 (ii) / (iii); B3, B4, B7 §8.1 ve §8.2 V-8; B5 §6.2; B6 §9.2 ortak kural 8).
    Kod bunları yukarıdaki adımlarda izler; Öneri 8 öz-sınama 5 ve 6'ya eklendi.
