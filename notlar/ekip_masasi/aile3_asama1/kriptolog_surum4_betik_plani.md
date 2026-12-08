# Kriptolog — `betikler/aile3_t3.py` sürüm 4 iş planı (dondurma ön şartı 3, a–e)

2026-12-08, kriptolog, Mercek Oturum 24. Ön-kayıt: `notlar/ONKAYIT_aile3_asama1.md` sürüm 4 (metin). **Kod yazılmadı; bu bir plandır.**
Başlangıç: betik sürüm 3.2, 775 satır, SHA256 `63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22`.
Bu plan yazılırken Kur'an verisi okunmadı. Yalnız arayüzlere bakıldı: `aile3_taban.kuran_akis` imzası, `mt_sentetik.py` sınıf ve işlev başlıkları, `d3.json` üst anahtarları.

## Genel kurallar
- Varsayılan komut satırı yolları **bayt eşit** kalır (sürüm 1–3.2 duman çıktıları yeniden üretilir). Yeni işler yeni kiplerdedir: `--kapi`, `--guc`, `--kuran`.
- Kapı, güç ve Kur'an kipleri kesişim biçimini ve karıştırma kipini komut satırından almaz, betik sabitlerinden alır (`KARAR_KESISIM`, `KARAR_KARISTIRMA`). Yeni sabitler:
  `KARAR_KAPI` ((i) + (ii) + V-7; (iii) betimleme, eşik 0,179), `KARAR_K5` (kullanıcı kararını bekler; o zamana kadar `None`, Kur'an kipi `None` iken durur).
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
- `d3v_bolutle(tokenlar, r)`: K6 kol kapısı. Çekilişler sırasıyla: rejim, ayet boyları (sürüm 3.5 tek tanımı, ölçü boşluksuz harf), kafiye soneki, ekleme.
  Markov modeli sonek eklenmiş akıştan kurulur.
- `kapi_metni(k, i)`: tek giriş noktası. Koşul no ve tekrar no alır, `(akış, token sınırları, ayet sınırları | None)` döndürür. Tohum şeması §8.2: alt 1–5.

**2. (b) Kapı koşucusu ve karar kuralı (≈ 200 satır).**
- `kapi_kosul(k)`: R0 = 500, her null B = 99, `kat_P`, `komsu_sinif`, `kenar_sabit`. K6 kol kapısında (k = 9) K6'nın iki null'u kullanılır, bu yüzden 4. adıma bağlıdır.
- `kapi_karar(sayimlar)`: (i) ≤ 37 / 500 · (ii) ortalama p_∩ ≥ 0,468 · V-7 (koşulamayan > 5 ise düşer). (iii) yalnız `"iii_asildi"` işareti olarak yazılır (`kat_P` biçimi), karara girmez.
- `v8_betimleme(...)`: (iii) aşıldığında yazılır. İçeriği: Clopper–Pearson %95 aralığı (scipy `beta`), Δz_P korelasyonu, örtük tek null boyutu.
  Δz_P vektörü `d3.json` / `d3b.json` `z_ort_P2..25` alanlarından kapıdan önce hesaplanır ve SHA'sıyla sabitlenir.
- Çıktı `ciktilar/aile3/t3_kapi_onkayit.json`: her koşulda `karistirma` ve `kenar_sabit` alanları zorunlu; süre ayrı `.gunluk.json` dosyasına gider.
- **Ara kayıt:** her tekrar bitince satır dosyaya eklenir (≈ 20 saatlik koşu). Yarıda kesilen koşu aynı tohumla kaldığı yerden sürer. Bu "yeni tohumla yeniden koşma" değildir;
  kural ön-kayda bir cümleyle yazılmalı (aşağıda soru 4).

**3. Güç koşucusu (§8.3; ≈ 80 satır).** `guc_kosul(dil, sema, rho)`: R = 200, B_güç = 99, kök 94 alt 11–15; Clopper–Pearson alt sınırı ≥ 0,80. Çıktı `t3_guc_onkayit.json`.

**4. (c) Kollar K5 / K6 / K7 (≈ 280 satır).**
- `kesimli_parcalar(sure_ayetleri, cikan)`: K5 / K7. Kesim = çıkarılan ayetler arasında kalan bitişik ayetler. Yalnız boş olmayan kesim numara alır, (s, k) `parca_no` (Ö-8).
- `k5_cikan(nakarat_json)`: `KARAR_K5` alanı / kuralı ile ayet kümesini verir; dosyanın SHA'sı denetlenir. Kullanıcı kararını bekler.
- `k7_cikan(liste_json)`: dilbilimcinin donmuş listesi. Liste yoksa geri çekilme kuralı uygulanır ve kayda yazılır.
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
5. **Kapı karar kuralı:** yapay sayımlarla sınırlar denetlenir. (i) 37 geçer / 38 düşer; (ii) 0,468 sınırı; V-7 5 geçer / 6 düşer.
   (iii) işareti `kat_P` biçiminde (7 / 14 evet, 14 / 21 hayır) yazılır ve kararı değiştirmez.
6. **Tohum şeması:** alt 1–5 ve dil örneği (1000) çakışmaz; kapı, güç ve Kur'an tohum kümeleri ayrıktır.
7. **K6 köprüsü:** son 2 harf sabit, boy doğru. Küçük alfabe ve kısa ayette tam sayımla karşılaştırma: örnekleme dağılımı Markov olasılığıyla orantılı mı (ki-kare, sabit tohum).
8. **Ayet içi komşu sınıf:** ayet son tokenı yerinde kalır, ayetler arası geçiş olmaz, komşu sınıf çift sayıları korunur.
9. **Kesimler:** baştaki, sondaki ve ardışık çıkarılan ayetler boş kesim üretmez ve numara almaz; (s, k) tekil.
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
3. **Örtük tek null boyutunun formülü (V-8 eki):** matematikçi kart 7 B7 bu formülü verdi: 1 − Π_P [Φ(c − m_P) − Φ(−c − m_P)], c = 3,0708. Varsayımları da yazılmalı.
   Kalan iş: ön-kayıt sürüm 4.1'de tek tanımla yazmak.
4. **Ara kayıt ve kaldığı yerden sürme:** kesilen koşu aynı tohumla sürer. Ön-kayda "aynı tohumla sürme, yeni tohum değildir" cümlesi eklenmeli mi?
   Bu bir metin ekidir; Seviye 1 mi Seviye 2 mi olduğunu temsilci / yönetici sınıflar.
5. **Paralel çalışma:** her tekrar kendi tohum akışını kullandığı için çok çekirdekte sonuç değişmez. Sonuçlar tekrar no'suna göre sıralanıp yazılır.
   Ortamda kaç çekirdek var? Süre (≈ 20–21 saat, tek çekirdek kestirimi) buna bağlıdır.
6. **Kapı koşusunun zamanı:** kapı kodu (adım 0–2 ve K6 köprüsü) Kur'an kipinden önce denetlenip kapı koşusu Kur'an kipi yazılırken başlatılabilir mi?
   Ön şart listesi bugün "betik denetimi → kapı" sırasını varsayıyor. Bu bir sıra kararıdır (yönetici; usul değişikliği sayılırsa kullanıcı).
7. **K7 listesinin biçimi:** `betikler/aile3_k7_liste.py` var; çıktısının biçimi (ayet kimlikleri, SHA) dilbilimciyle sabitlenmeli. K7 kodu bu biçime bağlıdır.
8. **K5:** `KARAR_K5` kullanıcı kararını bekler (ön-kayıt §17, ön şart 4; öneri (a) `nakarat3` · `rol_ilk == "tekrar"`).
   Karar gelmeden K5 kodu iki kuralı da sınar, ama Kur'an kipi karar sabiti olmadan çalışmaz.
9. **Δz_P kaynağı:** matematikçi kart 7 B3'e göre kaynak üst düzey `z_ort_P2..25` alanıdır. Korelasyon işaretli Pearson olur, 24 P'nin hepsi girer, p değeri verilmez.
   Dosya SHA'ları kartta yazılı. Kalan iş: ön-kayıt sürüm 4.1'de yazmak.
10. **Matematikçi kart 7 B1–B7 (bağlayıcı):** bu plan kart 7'den önce yazıldı. Kart 7 bu turun girdisi değildi ve commit edilmemişti.
    Kod bu maddeleri izler: B1 (ii) tam sayı biçimi `5 · Σ(r_∩ + 1) ≥ 234 · n`; B2 m_P simetrik z ile; B4 tek yönlü (V-1) ve iki yönlü (V-8) Clopper–Pearson;
    B5 tam demet üzerinden tekillik, Python int, 1 ≤ bileşen < 2³²; B6 kesimli havuzlama tam sayı toplamlarıyla.
    Öz-sınamalara kartın Öneri 8'i eklenir: B1'in sınır penceresi ve yapay tohum çakışması.
    Önce ön-kayıt sürüm 4.1'de yazılmalı, sonra kodlanmalı.
