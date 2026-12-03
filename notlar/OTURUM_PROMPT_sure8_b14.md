# OTURUM PROTOKOLÜ — sûre 8 (Enfâl): blok 14'ten devam (SESSİZ OKUMA kipi)
Depo: github.com/sebahattintanas/claude_kuran_okuma · taban = **abfd2b5** (sûre 8 bölüm 5 kapanışı) + bu protokolü ve `sunum/yardimci/` eklerini taşıyan commit (HEAD). Kurulumda: taze klon → `git log --oneline abfd2b5..HEAD` yalnız bu protokol commit'ini göstermeli; başka commit varsa DUR ve sor.

**Bu protokol `notlar/OTURUM_PROMPT_sure8_1.md`'nin devamıdır** (o da `OTURUM_PROMPT_sure7_1.md` ve sûre 6 protokollerine bağlanır). Oradaki §1 (kip), §2 (kurallar), §3 (blok akışı), §4 (bölüm sonu), §5 (denetim), §8 (tam okuma sonu), §9 (GÜVENLİK) geçerlidir; aşağıdakiler onları günceller ve önceliklidir.

## Durum (2026-12-03)
- Sûre 1–7 ve 9–114 TAM; sûre 8'de bloklar 1–13 okundu (bölümler 1–5 kapandı; basılmış son ayet 8:40).
- Okunan 6201 / 6236 (%99,4) · `sunum/basilan.txt` 784 satır · esmâ KARAR 1360 · AS_enfal 21 · mutasyon_sina 637 / 637 · anahtar denetimi BOZUK 70 (taban) · geriye dönük `yamalar/geriye_donuk_8_b13k.txt` isabet 246.
- `sunum/bolum4_kurallar.py` … `sunum/bolum61_kurallar.py` yürürlükte (sıradaki numara 62). ARIZA içinde bolum7…58 koşar (`range(7, 59)`); bolum59, bolum60, bolum61 ek denetim olarak elle koşulur (`python3 sunum/bolumNN_kurallar.py A B NN`) — bölüm 6 açılışında ARIZA aralığını `range(7, 62)` ve öz denetim maddesini buna göre genişletmek serbest (araç değişikliği gerekçesiyle).
- Sıra: blok 14 (bölüm 6 açılışı; ad ve aralık yalnız `yamalar/blok_plani_8.txt`'ten) → … → blok 27 → sûre 8 kapanışı (kullanıcıyla) → tam okuma sonu listesi. Basılmamış aralık ve ayet numarası hiçbir yere (sohbet dahil) yazılmaz.
- Bekleyen: `yamalar/bekleyen_ariza_8_b13.txt` (2 madde) blok 14 ARIZA'sının başına BEK olarak (bayt eşit) girer. İçinde kullanıcı kararı bekleyen esmâ kaydı var: 8:40 'l-mevlâ' (8. kelime) ve 'n-nasîr' (10. kelime) övgü fiili faili — kapalı listede kural yok; oturum ortasında sorulmaz, tam okuma sonu listesine.

## Kullanıcı kararları (değişmez)
- "Yorum / meal sorularını oturum ortasında sorma, kayda yaz; basılmamış ayet numarasını hiçbir yere (sohbet dahil) yazma."
- Her "Devam" = bir plan bloğu; blok sonunda commit + push (main) ve SendUserFile (display attach): emsal md + blok HTML (emsal yoksa yalnız HTML).
- Kapanış notu 7 başlık (Bilanço · Kapanan iplikler · Dikkat çeken okumalar · Bağlar · ARIZA · Denetim tablosu (markdown tablo) · İlerleme), son satır "Başlık sayısı: 7 / 7 — toplam ilerleme N ayet (%X)"; Türkçe, kısa.
- Bölümün son bloğu "Devam"ında bölüm kapanışı da yapılır (ajan → bekleyen → bolumMM → mutasyon → geriye dönük → commit).
- `sunum/basilan.txt` BOŞALTILMAZ. ARIZA / mutasyon / geriye dönük koşuları eşzamanlı koşulmaz.
- Yasaklı sözcükler (sohbet ve dosyalar): `sunum/yasakli.sh` listesi; ek sözcük kalıpları (-inde ekli sayı sözcükleri) da yakalanır. Emsal md dosyaları (kaynak meal metni) yasaklı taramasına verilmez; yama dosyaları verilir.

## §0 Kurulum farkları
- Blok dizinleri: `for d in repo/oturum/sure8_bloklar/b*; do cp -r $d /home/claude/; done` (b01…b13). Sûre 5/6/7 dizinleri `s5/`, `s6/`, `s7/` (mutasyon var5/var6/var7 sınamaları için).
- `sunum/sinifla.py` `SON = 40`; basilan 784.
- `sunum/yardimci/` yeni ekler: `genis.py NN` (I_body 'geniş eşli sayımlar' listesi — metin_body'de anılan en dar kapsayan sayımdan çok ayetli ≥3 kelimelik sayımlar); `kgen.py` (çakışma grupları; başta `S=8; B=<blok son ayeti>`), `kgen2.py 'grup-' …` (lemması eş grup karar satırı; 'LEMAD' elle doldurulur — 'sadde', 'haşera', 'intehâ' emsali); `r5_sablon.py` (R5 satırı: `E` listesini ve çıktı adını `/tmp/r5_NN.txt` doldur; boş R5'te `: > /tmp/r5_NN.txt`).
- ARIZA koşusu: `/tmp/runNN.sh` = `cp bNN/yap/metin_body.py bNN/yap/metin_yap.py && python3 bNN/yap/metin_yap.py >/dev/null && python3 bNN/yap/kur.py >/dev/null && (timeout 1500 python3 bNN/yap/ariza_yap.py > /tmp/aNN.txt 2>&1); python3 sunum/yardimci/ariza_ozet.py /tmp/aNN.txt`. Araç değiştiyse koşu mutasyonu da çalıştırır (~6 dk); foreground zaman sınırına dikkat (arka planda koşup `until grep` ile bekle).

## §3 Blok akışı farkları
- **Blok 14 kur.py (bölüm açılışı):** `b10/yap/kur.py` biçiminden; kaynak `b13/yap/ariza_yap.py`; R listesine `('bekleyen_ariza_8_b09.txt', 'bekleyen_ariza_8_b13.txt')`, `('geriye_donuk_8_b09k.txt', 'geriye_donuk_8_b13k.txt')`, BOL bölüm 5 adından bölüm 6 adına; I_body'deki araç değişikliği gerekçesi bölüm 5 kapanış araçlarını (bolum61_kurallar.py, geriye_donuk bolum61 satırı, mutasyon b61 sınamaları, bolum53 kuralı 5 bölüm penceresi) anar; 'mutasyon_sina — mutasyon sınaması N / N' biçimi araç değiştiğinde zorunlu (bolum51 k5). Bölüm içi blok: son bloğun kur.py'sinden.
- Sayım bölme: `split -n l/6 -d` + `. /home/claude/say.sh` başı + `echo FIN`; **altı parçanın FIN'i gelmeden say2 birleştirilmez** (`until [ $(cat /tmp/oNN_*.txt | grep -c "^FIN") -eq 6 ]`).
- `say_temiz.py` tam=1 / on≠1 çiftlerini düşürür; bag / R5 / seg kesimi için gereken çift (örn. 'say 8:40 7-10') say.sh ve say2'ye geri eklenir — o zaman ◇'de anılması gerekir.

## Bu oturumda öğrenilen kurallar (araç yakalar; yazarken uy)
- **bolum61 (yeni):** (1) "'X' (N.)" / "'X' (N. kelime)" alıntısı sonraki harf-i tarifli kelimeyi kapsamaz — 'fe-inna' (12.), 've ni'me' (9.), 'li-yemîza' (1.) biçimi; (2) ARIZA aday 1039 çiftleri ◇ 'Karşıt çift' alanıyla eş (ARIZA çift listelerse ◇ alanı 'yok' olmaz); (3) ardışık ayetlerde muhatap kümesi değişirse A4 'muhatap geçişi X → Y (ayetler arası)'; (4) seg "'X' N. kelimede 'Y' ile" karşılığı bölüm içi eş edat listesinde bayt eş; (5) A1'de yinelenen kayıt yok (aktör kaydı T'de varsa a1x'e yazılmaz).
- **Bölüm içi eş edat listesi:** bütün bölüm bloklarının seg karşılıklarını kapsar (ARIZA (3)); bolum53 (5) artık bölüm penceresiyle bakar. KQ'ya bloğun eş edatları (ARIZA (1) 'kapalı karar yok' verenler), KM'de parantez karşılıkları tam.
- **'-dir' takdiri:** meal sözcüğü '-dir/-tir' ile bitiyorsa "'-tir' takdiri ('gerçekleşmiştir' içinde)" kalemi; fiil kaleminde ek gövdeden sonraki tam ek ('-miştir') yazılır (bolum5 k9 + kural (5) birlikte).
- **qad / inne:** 'qad' bölümde karşılıksız yazıldı (vurgu); 'inne' 'Şüphesiz' / karşılıksız — cümle ortasında küçük harfli 'şüphesiz' kullanılmaz (büyük harf farkı çatışması).
- **kâne:** 8:39 'lâ tekûne fitnetun' 'kal-' (karar 'çakışma — tam okuma sonu'); öteki yerlerde 'ol-'. KÖK 'ol-' ve 'ol-' gruplarına yeni üye eklenince karar.py'de üye listesi güncellenir.
- **Esmâ:** 'inne/enne' haberi kayıtlarında esma_el alıntısı ◇ ES metninde ve ARIZA esmâ maddesinde bayt eş (parantez dışında: "(Allah), esma_el alıntısı '…'"); e_el=? kalırsa esmâ maddesinde 'kullanıcı kararı:' kaydı (bolum23 k2); ÇİFT mühür ARIZA esma_kayit maddesinde 'ÇİFT' ile.
- **◈B tetik:** بصر 'basîr' B3 — metin `b="B3 'basîr' (16. kelime)."`, ARIZA "8:a ◈B بصر ('basîr' N. kelime — B3; anlam notu: …)".
- **kural14 (4):** zamirin birliktelik / yönelme / belirtme eki karşılığında "(fiil yönetimi takdiri)" etiketi ('onlarla').
- **kural14 (b2):** bir ek iki kalemde sahiplenilmez ('hattâ' kaleminde '-ıncaya' anılmaz).
- **Emsal satırı:** daraltılmış kalıp notu; emsal alıntısı emsal mealinde bir yerde; dizi emsali bulup harekesiz sayım korpusta 1 ise satır notunda dizi adı ('dizi 8 40 6 10' emsali).
- **ARIZA xref maddesi:** ayet ayet ('8:a xref yok; 8:b xref yok').
- **A4:** bölüm sonu ayetinin A4'ünde 'bölüm kapanışı'; ölçüm baskın kelime başına sayımla çelişirse 'toplam farkı (şahıs toplamları … — ölçüm baskın N; kelime başına …)'.

## §4 bölüm sonu (değişmedi)
Salt-okur bağımsız ajan → `yamalar/bekleyen_ariza_8_bNN.txt` (2 madde; yalnız basılmış numara; yasaklı-temiz) → `sunum/bolum62_kurallar.py` (5 betik kuralı, gerçek veride isabet) → `mutasyon_sina.py` var8 sınamaları (isabetli + isabetsiz, sûre 8 bloklarıyla) → `geriye_donuk.py` isa satırı ve 'bas' başlığı → `SURE=8 SON=<son> python3 sunum/geriye_donuk.py bNNk yamalar/geriye_donuk_8_b13k.txt` → commit.

## §7 Oturum sonu
Kullanıcı yeni oturum isterse: `notlar/OTURUM_PROMPT_sure8_b<sonraki blok>.md` + gerekirse `sunum/yardimci/` güncellemesi, commit + push; proje belgesine de yazılır (`claude/OTURUM_PROMPT_sure8_b<sonraki blok>.md`).
