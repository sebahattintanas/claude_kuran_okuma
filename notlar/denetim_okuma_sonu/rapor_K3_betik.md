# Betik denetimi (dondurma öncesi) — K-3 / H1-k2 (Aile 4, aday 1043), ONKAYIT sürüm 4

**Denetçi:** bağımsız denetçi · **Tarih:** 2026-12-07 · **Depo:** `2d8a129` (git pull: güncel) · Emsal: `rapor_U08_betik.md`.
**Okunanlar:** `betikler/k3_olcum.py` (779 satır, tamamı); `k3_havuz_kural.py`; `git diff 0ccda48 2d8a129` (k3_havuz.py, k3_hitap.py değişmedi);
ONKAYIT §5, §7, §7.1, §8, §9.6, §11, §12, §13 (13.3a, 13.4), §15.2 T20; KARARLAR md. 71, 72a–t; `tablolar/u08_parmak.json`.
**Koşulanlar (yalnız /tmp kopyaları):**
- (a) `--yapay`, **gerçek veri dosyası olmayan** kopyada (veri/ yok).
- (b) `--yapay --iskelet`, gerekli 9 girdinin kopyasıyla.
- (c) Yapı denetimi: `veri_kur` ile merkez kelime matrisinin içerik matrisine göre konumu (Cc ≤ C). Bu ölçü değil, yalnız yapı.
- (d) `sira_p`'nin NaN / −inf girdide davranışı (sentetik sayılar).
**Yasaklar:** `--kos` çalıştırılmadı. Gerçek göstergede hiçbir ölçü işlevi çağrılmadı. h1_kontrol ve kok_profil açılmadı. Depoya yalnız bu rapor yazıldı.

## HÜKÜM: KOŞULLU GEÇER

K1 (tek satırlık düzeltme) kapanınca dondurma kullanıcıya götürülebilir. C1–C4 dondurmadan önce yapılmalı, çünkü betik donunca değiştirilemez. C5–C7 isteğe bağlı.

| # | Madde | Tür |
|---|---|---|
| K1 | Merkezin T'si NaN olursa `sira_p` r = 0 döndürüyor → hüküm "desteklendi" çıkıyor. §5.3 "koşulamadı" diyor | engelleyici (dondurma öncesi) |
| C1 | r = 0 MC payı için gösterge başına μ₀, sd₀, V, p̄ (ölçü 2'de D) saklanmıyor; payın formülü ön-kayıtta yok | dondurma öncesi |
| C2 | `iskelet_denemesi()` ve `gercek_kos()` `ciktilar/k3/` dizinini kurmuyor (temiz kopyada iskelet 7 dk hesaptan sonra çöktü) | dondurma öncesi |
| C3 | Gerçek kipte Cc ≤ C eşitliği (T20 ii'nin "gerçek veride min(Cc, C) = Cc" dayanağı) betikte denetlenmiyor | dondurma öncesi |
| C4 | K1–C3 betiği değiştirince `yapay_kalibrasyon.json` / `parmak_sinama.json` / `iskelet_denemesi.json` yeni betik SHA'sıyla yeniden üretilmeli (eşitlik gösterilerek) | dondurma öncesi |
| C5–C7 | Aşağıda | küçük |

---

## A. Kritik

### K1 — NaN merkez "desteklendi" çıkar (`sira_p` satır 111–114; `degerlendir` 484–498)
**Kanıt:** `sira_p(float('nan'), range(59))` çağrısı `{'r': 0, 'K': 59, 'p': 0,0167, 'esik_gecer': True}` döndürüyor. Nedeni: `max(1.0, nan)` = 1,0 ve `T_h >= nan` her öğe için False.
`degerlendir` merkezin T'sinin tanımlı olup olmadığına bakmıyor; K ≥ 59 ise sonuç "desteklendi" yazılıyor. Ön-kayıt §5.3 ise "merkez tanımsızsa hücre 'koşulamadı'" diyor.
Gerçekte olasılığı çok düşük: hitap merkezinin sûre içi aralık sayısı 312, ölçü 1 boş göstergede ValueError veriyor, ölçü 2'de D = 0 ise −inf çıkar ve r = K olur. Ama hata yönü tek ve en kötü yön.
**Düzeltme:** `degerlendir`'de `if not np.isfinite(r[o]): d['hukum'] = 'koşulamadı'` (hitap × kol 0) ve betimlemede `p = None`. `sira_p` de `T_m` sonlu değilse `ValueError` verebilir. `parmak_sinama` benzeri küçük bir birim sınaması eklenmeli.

## B. Dondurma öncesi küçük maddeler

**C1 — MC payı.** §13.3, payın (T_m − max T_havuz, MC sd biriminde) koşu raporunda `k3_sonuc.json`'daki T'lerden hesaplanacağını söylüyor. Ancak `_olc_gosterge` yalnız T, ρ̂ ve z saklıyor;
MC sd'yi kurmak için gereken μ₀, sd₀ ve p̄ (ölçü 1), D ve μ₀ (ölçü 2), Ḡ ve null sd (ölçü 3) çıktıda yok (dolaylı olarak z ve v'den türetilebilir, ama z = 0 sınırında tanımsız).
Betik dondurulunca eklenemez. **Öneri:** bu alanlar saklansın. Formül §7'ye yazılsın: MC sd(T1) ≈ sd₀ / (√P · p̄²); MC sd(T2) ≈ sd_D / (√P · μ₀); MC sd(T3) ≈ sd_Ḡ / √P;
pay = (T_m − max T_havuz) / √(MC sd_m² + MC sd_max²). Pay betimlemedir; hüküm değiştirmez. Koşudan sonra formül seçmek bir çatal olur.

**C2 — Çıktı dizini.** `iskelet_denemesi()` (satır 573) ve `gercek_kos()` (531–544; ARA `akis` içinde) `ciktilar/k3/`'ü kurmuyor. Depoda dizin var, ama temiz bir kopyada
iskelet hesaptan sonra `FileNotFoundError` ile çöktü (bu denetimde yaşandı). Gerçek koşuda ARA ilk kol bitiminde yazılır; dizin yoksa ölçüm boşa gider. **Öneri:** `mkdir(parents=True, exist_ok=True)` eklensin
(yapay kipte zaten var).

**C3 — Cc ≤ C denetimi.** Yapı denetimimde 12 merkez × morfoloji (ham / düzeltmeli) kombinasyonunun hepsinde Cc ≤ C çıktı (lafız 2699, Rab 975, R-k1 964, R-k2 962, hitap 535, kol 7 632 kelime).
Yani T20 (ii) gerçek veride tanımı değiştirmiyor. Bu, gerçek kipte bir satırla denetlenmeli (`veri_kur` sonunda, tutmazsa `sys.exit`); böylece "min yalnız iskelette etkili" iddiası koşuda da güvencede olur.

**C4 — Yeniden üretim.** K1–C3 betiği değiştirdiği için üç referans çıktı yeni SHA ile yeniden üretilmeli: yapay kalibrasyon (sürüm 1 / sürüm 4 ile eşitlik gösterilerek), parmak sınaması ve iskelet.
Dondurma kartına SHA'larıyla girmeli.

## C. İstenen denetimler — sonuçlar

**(1) Ön-kayıt §5 / §7 / §8 ve md. 72 ile birebirlik — K1 dışında TUTUYOR.**
- Ölçü 1 = c² (`olcu1` 77), TABAKA15 (mora bant sayıları esma_h14 denetim sayılarıyla sabitlenmiş, satır 284–286), tekil ve kol 2'de alt küme (T12).
- Ölçü 2 taslak tanım: komşu evreni isim + fiil + PN (306); uzunluk = merkez kelimeleri çıkarılmış içerik token sayısı; üçlük kesimleri merkezden bağımsız.
- Ölçü 3 sûre içi log-aralık, sûre içi permütasyon, < 5 → NaN (ortak sabit).
- Yön üç ölçüde üst (`T_X ≥ T_m − tol`).
- Ana evren ham (kol 0). Hitap = `kelimeler` (okuyucu + M1, 535); kol 7 = `kol7_kelimeler` (632). md. 72g düşmesi (`dusulmus`, 344) kol 0, 1, 2, 5'te; kollar 3, 4, 7 havuz T'lerini kol 0'dan alıyor (T18).
- Kırılgan yok (72i). md. 28g'nin uygulanacak bir durumu yok (72q).
- Eşik `Fraction(1,20)/3`; K = 59'da yalnız r = 0 geçer.
- K_eff < 59 → "koşulamadı" (satır 493) ve ölçüm öncesi NaN denetimi (`gercek_kos` 533–538).
- Hüküm yalnız hitap × kol 0'da; lafız ve Rab "betimleme, eşleşme zayıf; ölçü 1'de doğrulayıcı değil".
- Tohum demetleri §11'e uygun; `TohumKaydi` sondaki sıfırlar atıldıktan sonra tekilliği denetliyor (iskelette 2055 tohum, tekil). Bootstrap tohumu `[.., 9000 + ölçü, kol + 1, j + 1]`. P_KOS = 2000.

**(2) İskelet denemesi gerçek ölçü değeri üretmiyor — DOĞRULANDI.**
- Kod: `karistir` her içerik sütununu, her merkez grubunu ve her işlev göstergesini ayrı ayrı ve tüm ayetler üzerinden permütasyonla karıştırıyor (sûre içi değil). Bu yüzden lemma–sûre ilişkisi de kırılıyor.
  Merkez göstergesi ya da sûre sayım vektörü gerçekle aynı kalırsa betik `sys.exit` ile duruyor. Gerçek D bellekten siliniyor (`del D0`). `akis` karıştırılmamış veriyi reddediyor.
- Yeniden koşu: /tmp çıktısı depodaki `iskelet_denemesi.json` ile `sure_sn` dışında **birebir**.
- Dosyada Arapça harf içeren dizge **0** (lemma adı yok); lemma başına değer yok. Karıştırılmış merkezlerin gerçekle ortak ayet sayıları rastgele beklentiyle aynı (lafız 524 ↔ 531,8; hitap 21 ↔ 22,3).
- Dosyada kalan gerçek kaynaklı tek sayılar kovaryatlar: merkez v'leri.

**(3) İki hata düzeltmesi tanımı değiştirmiyor — DOĞRULANDI.**
- (i) Kelime × lemma birimi: C ve Cc'nin ikisi de (ayet, lemma, kelime) üçlüsünden sayılıyor. §3'teki "bir kelimede lemma bir kez" kuralıyla aynı.
- (ii) min(Cc, C): yapı denetimimde gerçek veride her merkezde Cc ≤ C, yani min(Cc, C) = Cc. §5.2'deki "merkezin kendi kelimeleri çıkarılır" tanımıyla birebir; düzeltme yalnız iskelette etkili. (Gerçek kipte denetlenmesi: C3.)

**(4) Kapı — DOĞRULANDI (kod + sınama).**
- Sıra: onay değişkeni → sonuç / ara dosya yokluğu → parmak dosyası → 14 zorunlu yol → her SHA → PYTHONHASHSEED → numpy / python / scipy → `gercek_kos`. Hepsi `sys.exit`.
- `devam` parametresi yalnız `parmak_sinama` tarafından geçiriliyor; gerçek çağrı (`kos_kip()`, satır 777) varsayılanla.
- Yeniden koşuda parmak sınaması 15 vakanın 15'inde beklenenle uyumlu: yalnız "doğru" vaka kapıyı geçiyor ve `_KapiGecildi` ile duruyor; gerçek veri okunmuyor.
- Sahte parmakla gerçek akışa girmenin tek yolu, sahte parmağın gerçek dosyaların SHA'larını taşıması; bu zaten "doğru parmak" demek.
- `--kos --iskelet` kos yoluna gidiyor; `--yapay --kos` reddediliyor.

**(5) Yapay kalibrasyon eşitliği — DOĞRULANDI.** Gerçek veri bulunmayan kopyada `--yapay` koştu. Çıktı depodakiyle (`sure_sn` ve geçici dizin adı dışında) birebir. Depodaki çıktı da sürüm 1 (d6193ae) çıktısıyla
`_meta` ve `parmak_sinama` dışında birebir. Ölçü işlevleri sürüm 3'ten beri değişmedi (diff yalnız kapı, yükleyici ve akış).

**(6) Açık bırakılan iki iş.**
- Üst uçta P = 2000 kalibrasyonu: **gerekli değil.** P = 300'de üst uç eşikte ret 0,011 [0,004–0,032], nominal düzeyde. P'yi artırmak MC gürültüsünü azaltır, test boyutunu yukarı itmez. Dondurmayı beklemesine gerek yok.
- r = 0'ın MC payı: **gerekli, ama yalnız betimleme olarak.** Hesaplanması koşudan sonra yapılabilir. Ancak gereken alanların saklanması ve formülün yazılması **dondurmadan önce** yapılmalı (C1).
  Gerekçe: K = 59'da tek bir havuz lemmasının MC gürültüsüyle merkezin üstüne çıkması hükmü değiştirir. Payın ne kadar dar olduğu raporda görünmeli.

**(7) Dondurma paketi taslağı (§13.4) — U08 ile karşılaştırma.**
- Biçim alanları U08 ile aynı (aciklama, onkayit_surumu, numpy, python, PYTHONHASHSEED, dosyalar); K-3'te scipy ve P de var. Dondurma adımları (a)–(g) U08 md. 68 sırasıyla uyumlu.
- 14 zorunlu yol betikteki `ZORUNLU_PARMAK` ile aynı.
- **C5:** U08'de `bulgular/aday_bulgular.json` parmağın parçasıydı; burada "önerilen ek (zorunlu değil)". Aday kaydının koşudan sonra sessizce değişmemesi için `ZORUNLU_PARMAK`'a eklenmesi önerilir.
  Adım (c), parmaktan önce bu dosyayı değiştirdiği için çakışma yok.
- U08 veri üreticisini (`defter.py`) de listelemişti. Burada `ciktilar/defter.json`'un SHA'sı yeterli, çünkü betik yalnız mora alanını okuyor ve bant sayıları betikte sabitlenmiş. Eksik sayılmaz.
- Referans çıktıların (yapay, iskelet, parmak sınaması) dondurma kartında SHA ile anılması doğru; C4 sonrası SHA'lar kullanılmalı.

## D. Küçük notlar
- **C6 — Kol 3 ve 4 (R-k1, R-k2) ile kol 7'de ölçü 2.** Merkezin alt kümesi dışında kalan Rab kelimeleri (R-k1'de 11, R-k2'de 13) komşu olarak sayılıyor, yani رَبّ lemması kendi merkezinin komşusu oluyor.
  Kol 7'de M2 kelimeleri merkez olduğu için sorun yok. Bunlar betimleme; T20'ye bir cümle eklenmesi yeterli.
- **C7 — İskelette düşülmüş göstergenin gerçekçiliği.** Merkez ve havuz lemması farklı permütasyonlarla karıştırıldığı için, iskelette hitap–havuz örtüşmesi rastgele düzeye iniyor. md. 72g düşmesi iskelette
  yalnız kod yolu olarak sınandı, gerçekçi örtüşmeyle sınanmadı. Bu bir sınırlamadır; §13.3a'ya yazılması yeterli.
- `turkce_denetim` 0 (önceki turlarla aynı; bu commit tablolar/'a dokunmadı).
