# Denetim — `notlar/ONKAYIT_K3_H1k2.md` SÜRÜM 0 (taslak; dondurulmadı)

**Denetçi:** bağımsız denetçi (`.claude/agents/denetci.md`) · **Tarih:** 2026-12-07 · **Depo durumu:** `71ff93a` (git pull: güncel; çalışma ağacı temiz)
**Okunanlar:** ONKAYIT_K3_H1k2.md (355 satır, tamamı); KARARLAR md. 60, 66u, 71a–o; ONKAYIT_h1_kontrol §9.4b; kriptolog TUR3 raporu §1.1–1.2 (K-3 kartı), §3.3;
EKIP_MASASI (H1-k2 / K-3 satırları, KART matematikci-1 + ek); `betikler/k3_havuz.py`, `betikler/k3_olcum.py`, `esma_h14.py` §2–3, `h1_kontrol.py` §2,
`kesif/matematikci/havuz_A_genisleme.py`, `u08_kontrol.py` (koruma bölümü); `tablolar/k3_havuz_taslak.json`, `ciktilar/k3/yapay_kalibrasyon.json`;
`ciktilar/h1_kontrol.json` (YALNIZ lemma adları; değerler okunmadı).
**Körlük / yasaklar:** K-3 ölçüleri ve H1 istatistiği gerçek veride hesaplanmadı; `kok_profil.json` açılmadı; `k3_olcum.py --kos` çalıştırılmadı (koruma yalnız kod okuyarak
denetlendi). Koşulanlar: `k3_havuz.py` ve `k3_olcum.py --yapay` **/tmp altındaki kopyada** (depo dosyalarına yazılmadı); kovaryat düzeyinde merkez–havuz kelime örtüşmesi sayımı
(morph LEM + hitap kelime kümesi; ölçü değil). Ekrana düşen: havuz üyelikleri, örtüşen kelime / ayet sayıları (K4'te), h1_kontrol.json'daki lemma adlarının havuzlarla kesişim sayısı.

## HÜKÜM: KOŞULLU GEÇER

Denetçi diliyle: K1–K5 kapanana kadar sürüm 0 **kullanıcıya AÇIK listesi olarak götürülmez**; K6 betik denetiminden (§13.3) önce kapanmalı. Dondurma bu raporla açılmaz.

| # | Koşul | Tür |
|---|---|---|
| K1 | AÇIK-10 (c)'de aritmetik hatası ("r ≤ 1 geçer" yanlış) — kullanıcı seçeneğini yanıltır | engelleyici |
| K2 | §12 okuma 2 / AÇIK-3 (b) gerekçesi: "aynı merkezlerde 0,092 → 0,022" yanlış; eşik düzeyinde fark yok | engelleyici |
| K3 | §10 körlük eksik: hitap havuzunun 26–27, lafızın 24, Rab'ın 20–22 üyesinin H1 ρ̂ değeri depoda yayımlı | engelleyici |
| K4 | Merkez–havuz kelime örtüşmesi (قَوْم 49, ناس 20, … 8 lemma) AÇIK değil; yazar §4.5'te kendisi karara bağlamış | engelleyici (yeni AÇIK) |
| K5 | Ölçü 2'nin tanımı ve null'u (hücre permütasyonu; kartlardaki konfigürasyon modeli değil) AÇIK değil | önemli (yeni AÇIK) |
| K6 | Gerçek kip koruması `assert` ile — `python -O` altında hepsi atlanır; zorunlu dosya listesi, PYTHONHASHSEED, ara dosya denetimi yok | önemli (betik denetimi öncesi) |

---

## A. Kritik maddeler

### K1 — AÇIK-10 (c) aritmetiği yanlış (§15.1, satır 335–336)
**Kanıt:** "(c) aile 2 ölçüye iner (eşik 0,025; r ≤ 1 geçer)". Hitap K = 61 (ham) / 63 (tekil): r = 1 → 2/62 = 0,0323, 2/64 = 0,0313, ikisi de > 0,025.
r ≤ 1'in geçmesi için 2/(K+1) ≤ 0,025 → **K ≥ 79** gerekir; hitabın tavan altındaki en büyük K'sı 62 / 64 (json `bilgi.tavan_altinda_en_cok_K`). Kesirli sınama
(Fraction) K = 59–64 için: m = 3'te yalnız r = 0; m = 2'de de yalnız r = 0.
**Düzeltme:** (c) "aile 2 ölçü: eşik 0,025; yine yalnız r = 0 geçer (r = 1 için K ≥ 79 gerekir, olanaksız) → çözünürlük kazancı yok; yalnız çoklu test yükü azalır"
diye yazılsın ya da seçenek kaldırılsın. (AÇIK-4 (c) "K ≥ 39" ve AÇIK-5 (c) "K ≥ 79" doğru.)

### K2 — AÇIK-3 (b) (Seviye 3 sapma önerisi) yanlış bir karşılaştırmaya dayanıyor (§12 tablo + okuma 2, satır 252, 256–258; AÇIK-3 satır 309–312)
**Kanıt (`yapay_kalibrasyon.json`):** "aynı merkezlerde DP şartı kaldırılınca ret 0,092 → 0,022" — `ust_uc/T1` n = 76, `ust_uc_dpsiz/T1` n = **46**. "Üst uç" grubu havuzun
medyan v oranına (≤ 0,6) göre seçiliyor; havuz kurala göre değiştiği için iki satır **farklı merkez kümeleridir**. Olay sayıları: α 0,05'te 7/76 ↔ 1/46 (derlem başına
2, 2, 3 ↔ 0, 0, 1); GA'lar örtüşüyor ([0,045–0,178] ↔ [0,004–0,113]). **Testin kendi eşiğinde (1/60)** 2/76 = 0,026 ↔ 1/46 = 0,022: fark yok. §12 metni yalnız α = 0,05
satırını gerekçe olarak kullanıyor.
Ayrıca (b) seçilirse ölçü 1 için ikinci bir havuz listesi donar (DP'siz, k = 11, ×3,9; sayılar doğrulandı: K 63 ham / 62 tekil, medyan v oranı 0,446 / 0,448).
**Düzeltme:** (i) "aynı merkezlerde" ibaresi kalksın; n'ler ve olay sayıları yazılsın; eşik düzeyindeki satır (0,026 ↔ 0,022) AÇIK-3'e eklensin. (ii) Kullanıcıya (b) önerilecekse önce
eşli tasarım: her iki havuzu kurulabilen aynı merkezler, eşik düzeyinde fark + GA, ≥ 10 derlem. (iii) O yapılana dek eğilim "(a) + uyarı" olmalı; (b) md. 71i/l'den sapma
olarak Seviye 3 tek tek, örnekli sorulur (metinde Seviye 3 diye yazılmış — bu kısım doğru — ama md. 71i'deki matematikçi itirazını kullanıcı **görerek** A'yı seçti; soru bunu
hatırlatmalı). (iv) Etiket: "yapay kalibrasyonda aranırken bulundu".

### K3 — Körlük bölümü kaybı eksik sayıyor (§10.2, satır 210–213)
**Kanıt:** `ciktilar/h1_kontrol.json` `ana.lemmalar` + kollar 38 lemma için V, μ₀, ρ̂, z taşır (md. 60b çıktısı). Adlar kesişimi (değer okunmadan):
hitap havuzu **26/61 (ham), 27/63 (tekil)**; lafız 24/25; Rab 22/23 (ham), 20/22 (tekil). §10.2 yalnız "ناس hitap havuzundadır … bir lemmanın değeri dolaylı olarak
biliniyor" diyor. Ayrıca ناس lafız (ham + tekil) ve Rab (ham) havuzlarında da var — metin yalnız hitabı yazıyor. Hitap kalıbının parçası أَيّ de 38 lemma arasında (havuz dışı).
T1 seçimi (AÇIK-3: c² ↔ ρ̂) bu değerler depodayken yapılıyor.
**Düzeltme:** §10.2'ye: "hitap × ölçü 1 havuzunun ~%43'ünün (26/61; 27/63) yakın akraba ölçüdeki (ρ̂; tekil, lafız dışlamalı, 6133) değeri `ciktilar/h1_kontrol.json`'da
yayımlı; lafız 24/25, Rab 22/23 · 20/22" + isim listesi (değersiz). ناس'ın üç havuzda da olduğu yazılsın. Hitap × ölçü 1 hücresi "körlük kısmen bozuk" etiketini
ayrıca taşısın; AÇIK-3 sorusunda kullanıcıya bu not gösterilsin.

### K4 — Merkez ile havuz lemmaları kelime paylaşıyor; AÇIK değil (§4.5 satır 97–98; §5)
**Kanıt (kovaryat sayımı, `k3_havuz.py` iç değişkenleriyle):** 515 hitap kelimesinin lemmaları arasında havuzda olanlar: قَوْم 49, ناس 20, ذُو 7, رَسُول 3, سَماء 1, كافِر 1,
نار 1, نَفْس 1 → **8 havuz lemması merkezin kendi kelimelerini içeriyor**. قَوْم: v 347, bunun 75 ayeti hitap ayeti; ناس: v 225, 31'i hitap ayeti. Lafız ve Rab havuzlarında
örtüşme yok. Ölçü 2 merkezin kelimelerini çıkarıyor (§5.2), ama ölçü 1 ve 3'te havuz lemmasının ayet göstergesi kısmen merkezin göstergesidir → "merkez ile havuz
değiştirilebilir" null'u (§7) bu lemmalarda kurgu gereği bozuk (yön büyük olasılıkla tutucu, ölçü 3'te belirsiz). Taslak "kural seçen lemma elle çıkarılmaz" diyerek bunu
kendisi karara bağlamış; md. 71'de bu yok (KART matematikci-1 cümlesi yalnız ناس'ın R üstündeki konumu bağlamında).
**Düzeltme — yeni AÇIK (Seviye 2, ön-kayıt tanımı):** (a) olduğu gibi (tutucu yön yazılır) · (b) havuz lemmalarının göstergesinden hitap kelime konumları çıkarılır (ölçü 2'deki
işlemin simetriği; ayet hâlâ lemma içeriyorsa gösterge 1 kalır) · (c) örtüşen 8 lemma havuz dışı → ham K 61 → 53 < 59: **test olanaksızlaşır** (bu yüzden (c) ancak hedef
korunarak bant genişletilirse; o da yeni çalışma ister). Hitap tanımı (AÇIK-1) değişirse liste yeniden sayılır. Yapay kalibrasyon bu yapıyı içermiyor (C8).

### K5 — Ölçü 2'nin tanımı ve null'u yazar seçimi; AÇIK değil (§5.2; §15.2 T4)
**Kanıt:** K-3 kartı (kriptolog raporu satır 59–66): "derece null'una göre artık", null (b) "konfigürasyon modeli (derece dizisi korunur)"; KART matematikci-1 §1: "ayet boyunu
koruyan konfigürasyon modeli". Taslak: D = merkez ayetlerindeki farklı komşu lemma sayısı, null = ayet göstergesinin sûre × uzunluk üçlüğü hücrelerinde permütasyonu
(ağ kurulmuyor). AÇIK-4 yalnız yönü soruyor; T4 yalnız komşu evrenini ve uzunluk kesimlerini kapsıyor. Ölçü 3 değişikliği (Weibull → log-aralık) AÇIK-5'te sorulmuş; ölçü 2'ninki
sorulmamış.
**Düzeltme:** AÇIK-4'ü genişlet ya da AÇIK-4b ekle: (a) taslak (D + hücre permütasyonu) · (b) kart (lemma × lemma ağı, konfigürasyon modeli artığı) · (c) …; gerekçe ve yapay güç
satırı (T2 güç 0,82 / f = 0,25) ile.

### K6 — Gerçek kip koruması (`k3_olcum.py` satır 33–34, 116–130, 307–309) — kod okuyarak
**Doğru olan:** bayrak `K3_KOSU_ONAYI=evet`; `tablolar/k3_parmak.json` varlığı; listedeki her dosyanın SHA'sı; numpy sürümü; `ciktilar/k3/k3_sonuc.json` yoksa devam;
`gercek_veri()` koşulsuz `NotImplementedError`. `--yapay` yolu Kur'an verisi okumuyor (yalnız `open(__file__)`; yazma `ciktilar/k3/`). Bugün gerçek veriye ulaşan yol yok.
**Eksikler (dondurmadan / betik denetiminden önce):**
1. Bütün koruma `assert` — `python -O` altında atlanır (`python3 -O -c "assert False; print(...)"` ile gösterildi). U08 emsali `sys.exit` (`u08_kontrol.py` 1231–1246, 1286–1287).
2. `parmak['dosyalar']` için zorunlu liste yok: boş ya da `k3_olcum.py`'yi içermeyen parmak dosyası geçer. §13.4 listesi betikte sabit küme olarak assert/exit edilmeli.
3. `PYTHONHASHSEED=0` denetimi yok (U08 `ortam_kontrol`, md. 66h); Python / scipy sürümü denetlenmiyor (§11 "dondurmada assert" diyor).
4. §13.5 ara dosya `k3_ara.json` önce yazılacak; koruma yalnız `k3_sonuc.json`'a bakıyor → yarıda kalmış bir koşudan sonra ikinci koşu engellenmez. İkisi de denetlenmeli.
5. `--yapay` içinde sahte parmak sınaması yok (U08 `parmak_sinama` emsali).

---

## B. Küçük maddeler

**C1 — Kullanıcının karar verdiği sayılar ile taslak farklı; kaynağı yazılmamış (§6 tablo; md. 71m "kestirim ×5,1").** KART ek R4 sayıları (`havuz_A_genisleme.py` 77–87) adım kuralıyla değil,
**|log v oranı| sırasıyla en yakın K** alınarak hesaplanmış (çarpan alanı da 1+t_v değil 1,25^k). Taslak md. 71l'nin metnini (adım bandı, bütün bant) uyguluyor: hitap ×5,1 / K 59 → ×5,55 / K 61–63;
lafız ×12,7 / 20 → ×14,9 / 25; Rab ×6,1 / 20 → ×6,7 / 23. T3'te işaretli, ama kullanıcıya "karar anındaki sayılar başka bir hesaptan geliyordu" cümlesiyle gösterilmeli.

**C2 — KART ek'teki test hücresi kalite ölçütü (|ΔDP| medyanı ≤ 0,10 ve havuzun ≥ %33'ü v'de 2 kat içinde; "ön-kayıtta donar") taslakta yok.** Hitap: 22/61 = %36 (ham), 24/63 = %38 (tekil) —
eşiğe yakın; AÇIK-1 (b) ya da K4 (b) ile düşebilir. Ölçüt yazılmalı ya da açıkça bırakıldığı kaydedilmeli; tutmazsa ne olacağı (hitap betimlemeye mi iner?) önceden yazılmalı.

**C3 — K_eff < 59 durumu tanımsız (§5.3, §7).** NaN düşmesiyle K_eff < 59 olursa en küçük p > 1/60: test yapısal olarak geçemez. Ham K = 61'de 3 NaN yeter. "Koşulamadı" etiketi
(ve "desteklenmedi" denmeyeceği) yazılmalı.

**C4 — Kol numaraları tanımsız (§9.6, §11).** Tohum `[…, ölçü, kol + 1, j + 1]` ama kollar numaralanmamış (ana, öteki evren, lafız dışlamalı, R-k1, R-k2, morfoloji?). Kol tablosu
eklenmeli; ancak o zaman tohum tekilliği denetlenebilir. "Betik tohum tekilliğini assert eder" gelecek kip içindir; bugünkü betikte yok.

**C5 — Havuz kollarda sabit mi?** §3 (satır 65) "havuz listesi evrene göre ayrı üretilir", T10 "havuz kollarda sabit", §5.4 "havuz ana koldaki listedir". Öteki evren kolu hangi havuzu
kullanır (61 mi 63 mü), tek cümleyle yazılmalı.

**C6 — md. 28g ikinci cümlesinin uygulanmaması (§8 satır 180) U08'e özgü karardı (md. 66u C2: "U08'de uygulanmaz").** K-3'e taşınması T-listesine (ya da AÇIK'a) girmeli.

**C7 — §12 sayı düzeltmeleri.** "v ≥ 20 olan her lemma (402–424)" → derlem 1'de 426 (402 / 426 / 424). "Her lemma bir kez merkez sayıldı": 1252 lemmanın 1193'ünde havuz kurulabildi;
59 merkez (DP tavanı altında K = 59'a ulaşamayanlar) kalibrasyondan düştü — seçilim yazılmalı.

**C8 — Yapay kalibrasyonun yeterliliği (görev 7).** Yeniden üretim tamam (kopyada `--yapay`: `sure_sn` dışında json birebir; `betik_sha` 890c1bb1… = depodaki betik). Ama:
json merkez düzeyinde v, k, çarpan, medyan v oranı saklamıyor → üst uç merkezlerin hitaba benzerliği denetlenemiyor. Dondurmadan önce istenecekler: (i) hitap benzeri alt küme
(v 250–500, medyan v oranı 0,3–0,5, çarpan ≥ ×4) için eşikte ret oranı; (ii) K2'deki eşli DP / DP'siz karşılaştırma; (iii) ≥ 10 derlem (n = 76 ile GA [0,045–0,178]); (iv) §13.3
karıştırılmış gerçek iskelet denemesi **kalıp merkez + örtüşen havuz lemmaları (K4) dahil**; (v) üst uç alt kümede P = 2000; (vi) r = 0 kararının MC kararlılığı
(T_m − max T_havuz, MC sd biriminde; raporlanacak, hüküm değiştirmez). Lafız / Rab aşırı ucu (v oranı 0,13 / 0,27; sentetik en yüksek v 712) betimleme olduğu için şart değil,
ama §12 okuma 3'teki "lafız ve Rab için yön tutucudur" cümlesi bu uçta **sınanmadı** — öyle yazılmalı.

**C9 — Kopyalanan işlevler (görev 3).** `tabakali_perm`, `uygula`, `parti`, `_h1_stat`(→`h1_stat`) esma_h14 ile AST düzeyinde eşit (docstring hariç); `bas_ns` h1_kontrol `_bas_ns` ile
yalnız değişken adı farkı (`sr` → `sure`). Rastgele girdide (N 6236, 15 tabaka, P 2000) null dizisi **bit eşit**, esma 1000'lik ↔ k3 250'lik partiyle bile. Fark: sd ddof = 0
(h1_kontrol ddof = 1) → z1, H1 kontrolünün z'siyle (13,4) doğrudan karşılaştırılamaz; raporda yazılsın. T12 gerekçesi ("esma_h14 içe aktarılmaz") tutarsız: `h1_kontrol.py` onu `h`
olarak içe aktarıyor; kopya yolu yine kabul edilebilir, gerekçe düzeltilsin. T12 "denetçi yapay girdide bit eşitliğini sınar" — bu raporla yapıldı.

**C10 — Havuz kuralı iki yerde (görev 4).** `havuz_kur` (k3_havuz) ile `havuz_R4` (k3_olcum) başarı durumunda eşdeğer (DP süzgeci → v bandı → ilk k; bant uçları dahil). Başarısızlıkta
farklı: `havuz_kur` k = None ile tavan altı bütün listeyi döndürüp json'a sessizce yazıyor (hedefin altında havuz). Öneri: `havuz_kur` başarısızlıkta dursun; gerçek kip havuzu
**yalnız** donmuş `tablolar/k3_havuz.json`'dan (SHA ile) okusun, `havuz_R4` yalnız yapay kipte kalsın; betik denetiminde iki işlevin aynı kovaryatlarda aynı listeyi verdiği sınansın.
`k3_havuz_taslak.json` yeniden üretilebilir: /tmp kopyasında PYTHONHASHSEED 0, 1, 2 ve farklı cwd ile sha256 **5efa5f13231a82c8…** (aynı). §6 tablosundaki bütün sayılar json ile tutuyor.

**C11 — Tekil evrende ölçü 1 tabakası (T12).** Mora beşlik kesimleri 6236 üzerinden mi (h1_kontrol `h.TABAKA15` alt kümesi, satır 152) yoksa 6133'te yeniden mi — yazılmalı.

**C12 — Kademeli DP "ayrı karar gerekmez" (§6 satır 161).** t_dp = min(0,05·1,25^k; 0,10) k ≥ 4'te 0,10'a ulaşır; bütün merkezler k ≥ 13'te duruyor → eşitlik yapı gereği (kanıt değil).
Öyle yazılsın.

**C13 — §10.3 eksiksizlik.** Kriptolog §3.3 (ii) "harfsiz token türlerinin sayıları" listede yok (K-3 ile ilgisiz; tam kayıt için bir cümle). md. 60a notu §10.1'de **aynen** (metin karşılaştırması:
dört satır özdeş). KART matematikci-1 §6 notları (أله 0,268, سمو, `cv` okunmadı) eksiksiz.

**C14 — Kota / soru yükü.** 13 AÇIK + 12 T maddesi + K4/K5 ile 15 AÇIK. Usul: tur başına ≤ 3 kart. Öneri: AÇIK-1 önce dilbilimciye; Seviye 3 olanlar (AÇIK-3 (b)) ayrı; kalanlar
toplu onayda gruplanır.

**C15 — Otomatik denetimler.** `turkce_denetim.py`: 0 karşılıksız kök. `anahtar_denetim.py` (PYTHONHASHSEED=0) taban ile diff ≠ 0: taranan 31.102 → 82.608, BOZUK 70 → 74; yeni girdiler
`e4c_yayilim.py`, `o11_mecrur_ilgi.py`, `p1_girdi.py` — **K-3 dosyalarından değil**; taban eskimiş. Ayrı defter işi (YAPILACAKLAR'a). `boyut_denetim.py`: okuma metni değişmediği için uygulanmadı.

**C16 — Tohum ve eşik aritmetiği (görev 5) — doğrulandı.** numpy 2.5.3'te `default_rng([5,1,0])` ≡ `[5,1]` ≡ `[5,1,0,0]` → +1 kaydırması gerekçeli. Yapay kip bu şemayı kullanmıyor
(`[…, ölçü, 0, j]`; j = 1000·d + lemma; derlem 0 / lemma 0'da sondaki sıfırlar yok sayılır, çakışma yok; derlemler arası tohum paylaşımı farklı veriye uygulandığından zararsız) —
§11'de zaten ayrı yazılmış. Eşik: K = 59–64 için yalnız r = 0 geçer, K ≤ 58'de hiçbir r geçmez (Fraction). R-k1 = 11 kelime (sahte_rab 4 + efendi 3 + iddia 1 + gonderge2 iddia 3) ve
AÇIK-9 "lemmayı değiştiren yalnız 4:105" doğrulandı.

---

## C. Kullanıcıya gitmesi gereken yeni açık noktalar (yönetici için)
1. **K4** merkez–havuz kelime örtüşmesi (Seviye 2; (a)/(b)/(c); (c) testi olanaksızlaştırır).
2. **K5** ölçü 2 tanımı / null'u (Seviye 2).
3. **AÇIK-3** yeniden yazılmış hâliyle: eşik düzeyinde fark yok; (b) md. 71i/l sapması (Seviye 3) — eşli kalibrasyon yapılmadan önerilmemeli.
4. **C1 + C2** bilgi: karar anındaki ×5,1 / K 59 başka hesaptan; KART ek kalite ölçütü tutulacak mı.
5. **C6** md. 28g ikinci cümlesinin K-3'e taşınması (toplu onaya).

## D. Ekip masası için önerilen denetçi kartı (dosyaya yazılmadı; yönetici karar verir)
"Eşleşik havuz testlerinde merkezin kendi kelimelerini taşıyan havuz lemmaları" — bu ölçü neyi kaçırır: kalıp merkezlerde (hitap) havuz göstergesi merkezden türeyebilir; sıra testi
değiştirilebilirlik varsayar. Her eşleşik havuz ön-kaydına "merkez–havuz kelime örtüşmesi" satırı (lemma, ortak kelime, ortak ayet) zorunlu kovaryat tablosu olarak girsin.
