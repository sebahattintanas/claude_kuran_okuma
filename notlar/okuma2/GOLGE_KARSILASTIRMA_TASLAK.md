# Gölge karşılaştırması — tanım taslağı (matematikçi, Mercek Oturum 25 gece, 2026-12-10)

**Durum: TASLAK — DONDURULMADI; Seviye 3 (yeni analiz tanımı, md. 130 ikinci madde); kullanıcıya tek kart olarak gider.**
Okunanlar: KARARLAR md. 98b, 98c, 99a, 126–130; `notlar/okuma2/Q12_KART_kullanici.md`; `notlar/OTURUM_2026-12-10_KAPANIS.md` (Bekleyen 2);
`notlar/ONKAYIT_okuma2_sema_taslak.md` 1.1.2 (§3 🜂 Mercek, §4 ölçek tablosu, §5 Y-3, §6, §8, §11); `notlar/ekip_masasi/okuma2_tur2/kozmolog.md` (KZ2 B `kacirilan` satırı);
`ciktilar/kor/q26/diff.json` (SHA-256 073dc5244cfcd20cfb8a7d344b133e2af0a01acad93402a6d67b6e736d5c365a).
**Kur'an üzerinde sayım yapılmadı.** Bu taslaktaki bütün sayılar diff dosyasındaki lemma kümelerinden gelir (küme işlemleri); sûre 37'ye bakılmadı. Örnek ayetler pilot dışındandır.

**Beyan (zorunlu satır):** Bu analiz Q-26 diff'i görüldükten sonra tasarlandı (md. 130: "Diff görüldükten sonra tasarlandığı kayda geçer"). Diff görülmeden önceki ön-kayıtta
böyle bir karşılaştırma yoktu; gölge listenin içeriği (51 lemma), sınıfları ve seçilme sayıları tasarım sırasında bilinmektedir. Sûre 37'deki geçişler ve `kacirilan` kayıtları
bilinmemektedir (pilot okunmadı).

---

## 1. Ne soruluyor (ve ne sorulmuyor)
Soru, betimseldir: **"KZ2 A (26) tetik olarak donduğunda, kör ajanın 1. tekrarında bulunup KZ2'de olmayan 51 lemmanın pilottaki geçişleri, okuyucuların `kacirilan`
kayıtlarında ne ölçüde görünüyor; ve okuyucuların `kacirilan` kayıtlarının ne kadarı bu 51 lemmayla açıklanıyor?"**
Eşik yok, hipotez yok, test yok, p yok, karar kuralı yok. Sonuç tek başına hiçbir listeyi değiştirmez; md. 98b'nin "pilottan sonra `kacirilan` verisiyle (b) yeni ön-kayıtla
yeniden sorulur" adımına **betimsel girdi** olur.

## 2. Girdiler (hepsi sayımdan önce SHA'lı ve donmuş)
| Girdi | Kaynak | Not |
|---|---|---|
| Tetik listesi (26) ve gölge liste (51) | `tablolar/okuma2/k_tetik_listesi.json` (md. 130 uygulaması; henüz üretilmedi) | gölge satırları `tetikler: false`, `kaynak: ajan_t1`, ajan 1. tekrar sınıfı, seçilme sayısı (1–3) |
| Çoğunluk kümesi (yalnız ikincil kol seçilirse, §5) | `ciktilar/kor/q26/diff.json` `toplu.cogunluk.yalniz_ajan` (073dc524…) | ayrı dondurma gerekmez; betik diff dosyasından SHA denetimiyle okur |
| Tetik çıktısı | §8 "kalıp / uç / 🜂 tetikleyicileri" betiğinin pilot çıktısı (ham morph'tan, DN5) | "tetikli ayet" tanımı yalnız bu çıktıdan gelir; yeniden hesaplanmaz |
| Okuyucu kayıtları | pilot (37) okuyucu A ve B, R = 3 (md. 97a), kilitli ve SHA'lı | yalnız `kacirilan` alanı okunur |
| Adres eşlemesi | `birim_no` → s:a:k, okuma sonrası betik (§1, K-2) | token aralıklarını morph kelime adreslerine çevirir |
| Morph | `veri/morph.txt` 742bfac5… (ham) ve `tablolar/morph_duzeltme.json` f0ab7100… | birincil katman: ham (§3.4) |

## 3. İşlemsel tanımlar
3.1 **Gölge geçişi:** sûre 37'de, bir kelimenin (morph s:a:k) herhangi bir segmentinin `LEM` değeri, NFC'lenmiş hâliyle gölge listesindeki envanter anahtarlarından birine
eşit. Sayım birimi kelimedir; aynı ayette iki geçiş iki sayılır. Ayet düzeyi: en az bir gölge geçişi taşıyan ayet.

3.2 **Erişilebilir / erişilemez geçiş.** `kacirilan`ın birimi tetiklenmemiş ayettir (şema §3: "birim tetiklenmemiş ayet"). Bu yüzden:
- **erişilebilir geçiş** = tetik çıktısına göre **tetiksiz** bir ayetteki gölge geçişi (okuyucu bunu `kacirilan` olarak yazabilir);
- **erişilemez geçiş** = **tetikli** bir ayetteki gölge geçişi (o ayette `kacirilan` alanı açılmaz; yapı gereği görünmez).
Örnek (pilot dışı): 9:36'daki iki شَهْر geçişi erişilemezdir (ayette يَوْم، سَماء، أَرْض tetiktir); 2:189'daki أَهِلَّة erişilebilirdir (ayette KZ2 lemması yok).
Bütün oranların paydası **erişilebilir geçiş**tir; erişilemez geçiş yalnız sayı olarak yazılır.

3.3 **`kacirilan` kaydı (K-kayıt):** okuyucunun tetiksiz bir ayette `var` dediği satır; ifade token aralığı ve önerilen sınıf ile (KZ2 B: {yok / var + ifade + önerilen sınıf}).
Alt alan adları şema dondurulurken kesinleşir; bu taslakta `durum`, `ifade` (token aralığı), `sinif` diye anılır. Aralık, adres eşlemesiyle s:a:k kelimelerine çevrilir.

3.4 **Katman:** gölge geçişleri tetik betiğiyle aynı katmanda bulunur: **ham morph** (tetikler ham morph'tan üretilir; DN5). md. 93b gereği aynı sayım düzeltilmiş katmanla da
yapılır; iki katman arasında geçiş farkı 0 değilse iki sonuç da yazılır, fark eden kelimeler listelenir.

3.5 **Eşleşme (bir geçiş "işaretlendi"):**
- **sıkı (birincil):** aynı ayette o okuyucunun bir K-kaydı var ve kaydın token aralığı geçişin kelimesini içerir (±0 kelime);
- **gevşek (ikincil):** aynı ayette o okuyucunun en az bir K-kaydı var (aralığa bakılmaz).

3.6 **Okuyucu-tekrar düzeyi:** pilotta 2 okuyucu × 3 tekrar = 6 okuma (md. 97a). **Birincil:** okuyucu A 1. tekrar ve okuyucu B 1. tekrar, **ayrı ayrı** (havuzlanmaz;
md. 126a "önceden belirlenmiş 1. tekrar birincil" emsali). **İkincil:** her erişilebilir geçiş için m = onu işaretleyen okuma sayısı (0–6) ve m'nin dağılımı.

3.7 **K-kaydının sınıfı (lemma kaynağına göre):** her K-kaydı, aralığındaki kelimelerin lemmalarına göre tek kategoriye düşer (öncelik sırası yukarıdan aşağı):
`golge` (aralıkta ≥ 1 gölge geçişi) · `cogunluk_ek` (yalnız §5'te ikincil kol seçilirse: aralıkta ≥ 1 "çoğunlukta var, gölgede yok" lemması) · `tetik` (aralıkta KZ2 lemması;
tetiksiz ayette **0 beklenir** — 0 değilse tetik çıktısı ile morph arasında tutarsızlık vardır, analiz durur ve denetçiye gider) · `diger` (aralıkta liste lemması yok:
fiil, hava olayı, çok kelimeli ifade vb.). `diger` kayıtların lemma listesi tam olarak yazılır (yorumsuz).

## 4. Raporlanacak sayılar (hepsi sayı; oranlar yanında Wilson %95 GA)
GA notu: aynı lemma ve aynı ayet tekrarları bağımsız değildir; Wilson GA yalnız **ölçek göstergesi**dir, çıkarım için kullanılmaz. Her oranın yanında lemma-tür düzeyindeki
karşılığı da verilir.

| No | Sayı | İşlemsel tanım (alanlar) |
|---|---|---|
| G-1 | Gölge geçişi (pilot) | §3.1; toplam kelime, ayet, farklı lemma (tür) sayısı; katman §3.4 |
| G-2 | Erişilebilir / erişilemez ayrımı | §3.2; G-1'in iki parçası (kelime, ayet, tür); payda budur |
| G-3 | İşaretlenen erişilebilir geçiş | §3.5 sıkı (birincil) ve gevşek; okuyucu A t1, okuyucu B t1 ayrı: x / G-2 erişilebilir, Wilson GA; lemma-tür düzeyinde "en az bir geçişi işaretlenen tür / erişilebilir tür" |
| G-4 | m dağılımı | §3.6 ikincil; m = 0…6 için geçiş sayısı; "6 okumanın hiçbirinde işaretlenmeyen" geçişlerin lemma listesi tam |
| G-5 | K-kaydı sayısı ve sınıf dökümü | okuyucu A t1, B t1 ayrı: toplam K-kaydı; `golge` / (`cogunluk_ek`) / `tetik` / `diger` sayıları (§3.7) |
| G-6 | Örtüşme oranı (KZ2 tetiklerinin kaçırdıklarında gölgenin payı) | G-5'te `golge` / toplam K-kaydı (okuyucu başına, t1); ayrıca ayet düzeyi: K-kaydı olan tetiksiz ayetlerden gölge geçişi taşıyanların oranı |
| G-7 | Sınıf düzeyi kırılım | G-1…G-3 ve G-6, gölge sınıfına göre (A1 8, A2 8, A3 23, A4 12 — ajan 1. tekrar sınıfı, listede donmuş); grupları kozmologun diff sonrası adlandırması (gün vakitleri, takvim…) **kullanılmaz** |
| G-8 | Seçilme sayısına göre kırılım | G-3, gölge lemmasının diff'teki seçilme sayısına göre: 3/3 (44 lemma), 2/3 (4), 1/3 (3) |
| G-9 | Sınıf uyumu | sıkı eşleşen geçişlerde K-kaydının önerilen sınıfı = gölge sınıfı mı: eşit / farklı / boş sayıları (κ yok; şema §4 "`kacirilan` α yok") |
| G-10 | Tutarlılık satırı | `tetik` kategorisi sayısı (0 beklenir); ham / düzeltilmiş katman farkı; adres eşlemesinde düşen aralık sayısı (0 beklenir) |

Hesap yok: κ / α, okuyucular arası uyum, "kaçırma oranı" tahmini, tetik duyarlılığı (o, ayrı `kacirilan` sınamasının işidir; §7-2), herhangi bir eşik ya da karşılaştırma testi.

## 5. Çoğunluk listesi (78) ikincil olarak raporlansın mı
Küme ilişkisi (diff'ten): çoğunluk yalnız-ajan 78 = gölgeyle ortak 48 + **yalnız çoğunlukta 30** ; gölgede olup çoğunlukta olmayan 3 (حِجَج، رَجْفَة، مَطْلَع; her biri 1/3).
Yalnız çoğunluktaki 30 lemmanın **hepsi A1** ve hepsi 2/3 (2. ve 3. tekrar): hava olayları (مَطَر، بَرْق، رَعْد، غَمام، صاعِقَة…; سَحاب KZ2'de olduğu için bu kümede yok) ve yeryüzü şekilleri
(وادِي، ساحِل، نَهَر، يَمّ…). Bu küme kabaca md. 98b'de seçilmeyen "(b) + ışık ve atmosfer" kapsamı ile Q-12 kartının "A1 ölçüt belirsizliği" sınırının kesişimidir.

| | Ne raporlanır | Artı | Eksi |
|---|---|---|---|
| (a) | 78'in tamamı ikincil kol: §4 tabloları 78 için de | md. 126a çoğunluğu zaten ikincil düzey yaptı (diff'ten önce) | 48 lemma iki kez sayılır; iki "örtüşme oranı" yan yana okunur, birincil bulanıklaşır |
| (b) | Raporlanmaz; yalnız 51 | en sade; diff sonrası tasarımı en dar tutar | md. 98b'nin pilot sonrası "(b) + atmosfer" sorusu için en ilgili 30 lemma hakkında sayı olmaz |
| **(c)** | Yalnız fark kümesi (30) ikincil kol: G-1, G-2, G-3, G-5 (`cogunluk_ek`) satırları; 3 yalnız-gölge lemma ayrıca adıyla | birincil (51) tek kalır; 98b'nin yeniden sorulacağı kapsama doğrudan girdi; çift sayım yok | bir kol daha; 30'luk küme de diff sonrası tanımlanmış olur (mekanik: 78 − 51) |

**Eğilimim: (c).** Gerekçe: bilgi taşıyan tek fark 30 A1 lemmasıdır ve md. 98b pilottan sonra tam bu kapsamı yeniden soracaktır; 48 ortak lemmayı ikinci kez raporlamak
bilgi eklemez, iki oran yan yana okunduğunda birincili gölgeler. İkinci tercih (b). Not: okuyucular donmuş A1–A4 ölçütüyle okur (atmosfer kapsamda değil); bu 30 lemmanın
`kacirilan`'da görünmesi okuyucunun ölçütü geniş okuduğunu da gösterebilir — bu ayrılmaz, raporda yazılır.

## 6. Zaman, sıra, körlük
1. **Gölge liste kimseye gitmez:** okuyucu A / B paketlerine, `kacirilan` sınama ajanına, meal yargıcına, "hangi sûre?" sınamasına girmez (md. 130). Paket betiği
   `ondolgu` / `k_tetik` alanlarına yalnız `tetikler: true` satırlarının girdiğini doğrular; gölge lemmaları metinde doğal olarak geçer, hiçbir alan onları işaretlemez.
   §8 paket denetimine bir satır: "`tetikler: false` lemmalarına ait hiçbir işaret / ön-dolgu satırı yok (0)".
2. **`kacirilan` sınama örneklemi** (§6, n₀ = 300 / n₁ = 100) yalnız 26 tetikle tabakalanır; gölge liste örnekleme girmez.
3. **Sayım pilot kilidinden sonra:** bütün okuyucu kayıtları kilitlenip SHA'ları yazıldıktan ve adres eşlemesi yapıldıktan sonra, tek betik (`betikler/okuma2/golge_karsilastirma.py`,
   `PYTHONHASHSEED=0`, rastgelelik yok) koşar. Betik ve bu tanım pilottan **önce** SHA ile donar (şema dondurmasıyla birlikte). Ara sonuç görülmez; betik bir kez koşar.
4. Sayımı yapan ve okuyan uzmanlar pilot kayıtlarını değiştiremez (kilit). Rapor md. 98b'nin "(b) yeniden sorulur" kartından **önce** yazılır ve o karta girdi olarak eklenir.
5. Kota: bu sayım kayıtlar üzerinde betik koşusudur, yeni ajan çağrısı yoktur; "yeni gerçek koşu" kotasına girip girmediği yönetici / kullanıcı kararıdır (§10-3).

## 7. Ne kanıtlamaz / bilinen sınırlar
1. **Gölge listenin doğruluğunu kanıtlamaz.** Yüksek işaretlenme "bu lemmalar tetik olmalıydı" demek değildir; düşük işaretlenme "gölge liste yanlış" demek değildir
   (`kacirilan` açık uçlu, emeğe bağlı bir alandır; şema §3–4'te α bu yüzden yok). Bağlamda kozmik olmayan geçişler (ör. سَبْت "Sebt", ساعَة "kıyamet") işaretlenmemekte haklıdır;
   gölge geçişlerinde `tetik_gecerli` yoktur.
2. **Tetik duyarlılığını ölçmez.** Duyarlılık, ayrı `kacirilan` sınamasının işidir (§6: T / (T + N₀·p̂/d), tüm metin örneklemi). Bu karşılaştırma onun yerine geçmez ve
   onunla birleştirilmez.
3. **37 sızıntısını ölçmez** (Q-12 kartı sınır 2).
4. **Tek sûre, tek tür:** sûre 37 kısa ayetli, belirli bir anlatı yapısındadır; gölge lemmalarından birkaç türün geçmesi olasıdır, G-7 hücreleri küçük kalabilir. Küçük hücre
   ayrıca işaretlenmez, sayı olduğu gibi yazılır; oran yorumlanmaz.
5. **Kur'an'a dair bir bulgu değildir**; özgülük iddiası kurulamaz (md. 53d). Ölçülen şey bir okuma aracının (tetik listesi + okuyucu) davranışıdır.
6. **Diff sonrası tasarım:** tanım, gölge listenin içeriği bilinerek yazıldı; eşik ve hipotez olmaması bunu kısmen dengeler, ortadan kaldırmaz.
7. **Yapısal kör nokta:** erişilemez geçişler (§3.2) hiçbir okumada görünemez; gölgenin tetikli ayetlerde ne kattığı bu tasarımla bilinmez.

## 8. Şema ön-kaydına girecek madde (taslak; §6 "Pilot (sûre 37) ve tüm metin" altına, `kacirilan` duyarlılığı maddesinden sonra birebir eklenebilir)

> - **Gölge karşılaştırması** (md. 130; tanım md. [yeni], matematikçi `notlar/okuma2/GOLGE_KARSILASTIRMA_TASLAK.md`). **Diff görüldükten sonra tasarlandı; betimsel; eşik, test
>   ve karar kuralı yok.** Girdi: `tablolar/okuma2/k_tetik_listesi.json` gölge satırları (`tetikler: false`, 51 lemma, ajan 1. tekrar sınıfı ve seçilme sayısı) + [seçenek (c) ise:
>   `ciktilar/kor/q26/diff.json` 073dc524… çoğunluk yalnız-ajan kümesinden gölgede olmayan 30 lemma, ikincil kol]. Gölge geçişi: sûre 37'de `LEM`'i (NFC) gölge anahtarına eşit
>   kelime; katman ham morph (tetik betiğiyle aynı), düzeltilmiş katmanla da sayılır, fark varsa ikisi yazılır (md. 93b). Geçiş, tetik çıktısına göre tetiksiz ayette ise
>   erişilebilir, tetikli ayette ise erişilemez; oranların paydası erişilebilir geçiştir. Eşleşme: birincil sıkı (okuyucunun aynı ayetteki `kacirilan` token aralığı kelimeyi
>   içerir), ikincil gevşek (aynı ayette `kacirilan` var). Birincil okuma: okuyucu A ve B 1. tekrar, ayrı ayrı; ikincil: 6 okumada işaretlenme sayısı m (0–6).
>   Raporlanır: G-1 gölge geçişi (kelime / ayet / tür) · G-2 erişilebilir / erişilemez · G-3 işaretlenen erişilebilir geçiş (sıkı, gevşek; okuyucu başına; Wilson %95 GA
>   yalnız ölçek göstergesi) · G-4 m dağılımı · G-5 `kacirilan` kayıtlarının `golge` / [`cogunluk_ek`] / `tetik` / `diger` dökümü · G-6 `golge` payı (kayıt ve ayet düzeyi) ·
>   G-7 sınıf (A1–A4) kırılımı · G-8 seçilme sayısı (3/3, 2/3, 1/3) kırılımı · G-9 önerilen sınıf = gölge sınıfı sayımı · G-10 tutarlılık (`tetik` = 0, katman farkı, düşen aralık).
>   κ / α, duyarlılık tahmini ve test yok. **Körlük:** gölge liste okuyuculara, `kacirilan` sınama ajanına ve öteki kör rollere gitmez; paket denetimi `tetikler: false` satırına
>   ait işaret / ön-dolgu sayısının 0 olduğunu doğrular; `kacirilan` örneklemi yalnız 26 tetikle tabakalanır. **Zaman:** `betikler/okuma2/golge_karsilastirma.py` şemayla
>   birlikte SHA ile donar; pilot kayıtları kilitlenip adres eşlemesi yapıldıktan sonra bir kez koşar; rapor md. 98b'nin pilot sonrası yeniden sorusundan önce yazılır ve
>   o karta girdi olur. **Ne kanıtlamaz:** gölge listenin doğruluğunu, tetik duyarlılığını, 37 sızıntısını ve Kur'an'a dair herhangi bir yapıyı (md. 53d); yalnız
>   bir okuma aracının pilotta nasıl davrandığını betimler.

§8 betik tablosuna satır önerisi: `golge_karsilastirma.py` | G-1…G-10 tablosu | sentetik kayıtla birebir beklenen sayılar; NFC / NFD sentetik test; `tetik` kategorisi sentetik
tutarsızlıkta durur; aynı girdiyle iki koşu aynı SHA.
§9 değişiklik geçmişine: "md. [yeni]: gölge karşılaştırması pilot bölümüne eklendi (diff sonrası tasarım; betimsel)."

## 9. Kullanıcı kartı taslağı (Seviye 3, tek kart)

**Gölge karşılaştırmasının tanımı · Seviye 3 · tek kart**

**Ne karar veriliyor.** md. 130'da "(d) KZ2 + gölge liste" seçildi: kozmologun 26 lemması tetikler; kör ajanın ilk listesinde olup kozmologda olmayan 51 lemma tetiklemeyen
"gölge liste" olarak donar ve pilottan sonra okuyucuların `kacirilan` ("tetiklenmemiş ayette fark edilen kozmik içerik") kayıtlarıyla betimsel olarak karşılaştırılır.
Bu kart o karşılaştırmanın **tanımını** soruyor: hangi sayılar, hangi eşleşme kuralı, çoğunluk listesi (78) de girsin mi. Eşik ve test yok. Tanım diff görüldükten sonra yazıldı.

**Örnek (pilot dışı; meal bellekten).**
- **2:189** يَسْـَٔلُونَكَ عَنِ ٱلْأَهِلَّةِ ۖ قُلْ هِىَ مَوَٰقِيتُ لِلنَّاسِ وَٱلْحَجِّ — "Sana hilalleri soruyorlar. De ki: Onlar insanlar ve hac için vakit ölçüleridir."
  أَهِلَّة (hilaller) gölgede; ayette 26 tetikten hiçbiri yok → okuyucu burada `kacirilan` yazabilir. Bu bir **erişilebilir** geçiştir; sayılır.
- **9:36** إِنَّ عِدَّةَ ٱلشُّهُورِ عِندَ ٱللَّهِ ٱثْنَا عَشَرَ شَهْرًۭا فِى كِتَٰبِ ٱللَّهِ يَوْمَ خَلَقَ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ — "Allah katında ayların sayısı, gökleri ve yeri yarattığı günden beri
  Allah'ın kitabında on iki aydır." شَهْر gölgede, ama ayet يَوْم، سَماء، أَرْض ile zaten tetiklidir → `kacirilan` açılmaz; bu geçiş **erişilemez**, yalnız sayısı yazılır.

**Raporlanacak sayılar (kısaca).** Pilotta gölge geçişi (kelime / ayet / lemma) → bunların erişilebilir / erişilemez ayrımı → erişilebilirlerden kaçını her okuyucu (1. tekrar)
`kacirilan` aralığında işaretledi → okuyucuların `kacirilan` kayıtlarının kaçı gölge lemmasından, kaçı başka yerden (fiil, hava olayı, çok kelimeli ifade) → sınıf (A1–A4)
ve seçilme sayısı kırılımı. Oranların yanında güven aralığı yalnız ölçek için; yorum, karar ve test yok. Gölge liste okuyuculara ve kör ajanlara gitmez; sayım pilot kayıtları
kilitlendikten sonra donmuş betikle bir kez yapılır; rapor pilot sonrası "kapsam yeniden" sorusuna (md. 98b) girdi olur.

**Çoğunluk listesi (78).** 78'in 48'i gölge listeyle aynı; geri kalan 30'un hepsi A1 (hava olayları ve yeryüzü şekilleri), ajanın 2. ve 3. tekrarından.

| | Seçenek |
|---|---|
| **(a)** | Tanım bu kartta yazıldığı gibi + **78'in tamamı** ikincil kol (bütün tablolar 78 için de) |
| **(b)** | Tanım bu kartta yazıldığı gibi; **yalnız 51**, çoğunluk raporlanmaz |
| **(c)** | Tanım bu kartta yazıldığı gibi + **yalnız fark kümesi (30)** ikincil kol (geçiş, işaretlenme ve `kacirilan` dökümünde ayrı satır) |

**Eğilim:** matematikçi **(c)** — bilgi taşıyan fark 30 A1 lemmasıdır ve md. 98b pilottan sonra tam bu kapsamı ("+ ışık / atmosfer") yeniden soracak; 48'i ikinci kez saymak
bir şey eklemez, birincili bulandırır. İkinci tercih (b). (a)'nın tek artısı çoğunluğun md. 126a'da zaten ikincil düzey olmasıdır.

**Ne kanıtlamaz.** Gölge listenin doğru ya da yanlış olduğunu, tetik listesinin duyarlılığını (o ayrı ölçülür), sûre 37 sızıntısını ve Kur'an'a dair herhangi bir şeyi.
Yalnız okuma aracının pilotta neyi kaçırdığını ve okuyucunun bunun ne kadarını yakaladığını betimler.

**Sade:** Kozmologun listesi ayetleri işaretler; ajanın fazladan bulduğu 51 kelime gizli bir yedek listede durur. Pilottan sonra bakarız: okuyucular "burada kaçırılmış bir
kozmik kelime var" derken bu yedek kelimeleri mi gösteriyorlar, başka şeyler mi? (a) yedek listeyi 78'e genişletip hepsini de say · (b) yalnız 51'i say · (c) 51'i say, ajanın
hava olayı / yeryüzü kelimelerini (30) ayrı bir satırda göster.

## 10. Yöneticiye açık noktalar (karttan önce)
1. **`kacirilan` iki yerde geçer.** (i) okuyucu kayıtlarındaki `kacirilan` alanı (pilotta 2 okuyucu × 3 tekrar) ve (ii) 7 kör rolden biri olan `kacirilan` sınaması (n₀ = 300 +
   n₁ = 100, sûre uzunluğu tabakalı — sûre 37'nin 182 ayetine sığmaz, yani tüm metin örneklemidir). md. 130 "`kacirilan` bulgularıyla" der; pilotta karşılaştırılabilecek
   tek kaynak (i)'dir. Bu taslak (i)'yi birincil alır; (ii)'nin örnekleminde gölge lemması taşıyan tetiksiz ayetler ve ajanın yanıtları **ayrı ve isteğe bağlı** bir ikincil
   satır olabilir — önermiyorum (pilot dışı veri, duyarlılık ölçümüne karışır), ama kartta sorulması isteniyorsa (d) olarak eklenebilir.
2. **Alt alan adları** (`durum`, `ifade`, `sinif`) şemada henüz yazılı değil (§3'te yalnız "birim tetiklenmemiş ayet; ifade token aralığı"); şema dondurulurken eşlenmeli.
3. **Kota:** betik koşusu kayıtlar üzerindedir, ajan çağrısı yok; md. 126c / 127b anlamında "gerçek koşu" sayılıp sayılmayacağı belirtilmeli (eğilimim: sayılmaz, ama
   seviyeden emin değilsem bir üst seviyeye çıkar kuralı gereği kullanıcıya bilgi olarak yazılsın).
4. Bu taslak md. 130 uygulamasından (liste dosyasının üretimi, Bekleyen 1) **bağımsızdır**, ama madde metni `k_tetik_listesi.json`'un `tetikler` ve `kaynak` alanlarına dayanır;
   alan adları değişirse metin güncellenir.
