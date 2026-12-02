# OTURUM PROTOKOLÜ — sûre 8 (Enfâl): blok 1'den (SESSİZ OKUMA kipi)
Depo: github.com/sebahattintanas/claude_kuran_okuma · taban = **e51dfbb** (sûre 8 blok planı) + sûre 8 hazırlığını, bu protokolü ve devir notunu (`yamalar/devir_7_206.txt`) taşıyan commit (HEAD). Kurulumda: taze klon → `git log --oneline e51dfbb..HEAD` yalnız hazırlık commit'ini göstermeli; başka commit varsa DUR ve sor.

**Bu protokol `notlar/OTURUM_PROMPT_sure7_1.md`'nin devamıdır** (o dosya da sûre 6 protokollerine bağlanır). Oradaki §1 (kip), §2 (kurallar), §3 (blok akışı), §4 (bölüm sonu ajanı), §5 (denetim), §8 (tam okuma sonu), §9 (GÜVENLİK) olduğu gibi geçerlidir; sûre 7 adları (`_7`, `araf_*`, `7:A`, `cipa_tarama7`, `blok_plani_7`, `uret_blok_7`, `AX_araf` / `AS_araf`, `sure7_bloklar`, `['7']`, `denetim_7.sh`, `morph7.txt`) sûre 8'de `_8`, `enfal_*`, `8:A`, `cipa_tarama8`, `blok_plani_8`, `uret_blok_8`, `AX_enfal` / `AS_enfal`, `sure8_bloklar`, `['8']`, `denetim_8.sh`, `morph8.txt` karşılıklarıyla okunur. Aşağıdaki bölümler onları günceller ve önceliklidir.

## Durum (2026-12-02)
- Sûre 1–7 ve 9–114 TAM (sûre 7 kapanışı 2026-12-02: `_bilanco_sure`, `_cipa_tablosu_7`, `_esma_profil_7`, `notlar/sure7_araf_okuma.md`); kalan yalnız sûre 8.
- Okunan 6161 / 6236 (%98,8) · `sunum/basilan.txt` 726 satır · kok_turkce 1646 · esmâ KARAR 1343 · AS_araf 187 · aday havuzu 1–1042 (sonraki 1043) · mutasyon_sina 587 / 587 · anahtar denetimi BOZUK 70 (taban).
- `sunum/bolum4_kurallar.py` … `sunum/bolum56_kurallar.py` yürürlükte (sıradaki numara 57).
- Sûre 8: 75 ayet, 1233 kelime; plan `yamalar/blok_plani_8.txt` — 10 bölüm / 27 blok (kullanıcı onayı 2026-12-02). Blok aralıkları yalnız bu dosyadan okunur; basılmamış aralık ve ayet numarası hiçbir yere (sohbet dahil) yazılmaz.
- Dosya ailesi kuruldu (`yamalar/iskele_8.py`): `kok_ekle_8.py`, `enfal_metin_1.py`, `enfal_kayit.py`, `uret_blok_8.py`, `aday_ekle_8_enfal.py`, `duzeltme_8.py`, `yama_retroaktif_gloss_8.py`, `enfal_kapanis.py`, `enfal_paket_md.py`, `cipa_tarama8_adaylari.json`; yamalar `yama_{kayit,metin,uret,bag}_8.py`, `yama_kok_8_sablon.py`; `sunum/denetim_8.sh`; `sunum/sure.py` ve `sinifla.py` varsayılanı 8, `SON = 0`.
- `okuma_metni['8']`'de dört eski blok özeti ('A-B' anahtarlı, sıkıştırılmış dönem) ve eski `_kapanis` anahtarı okuma sayılmaz; özetler kapanışta `_eski_ozet`'e taşınır. `mercek_kayit['8']` eski ◇ notları (36) blok yazılırken `_sikistirilmis_eski` arşivine alınır.
- Sıra: blok 1 (bölüm 1 açılışı) → … → blok 27 → sûre 8 kapanışı (kullanıcıyla) → tam okuma sonu listesi.
- **Devir:** `yamalar/devir_7_206.txt` — "SONRAKİ BLOK ARIZA BAŞI" maddesi blok 1 ARIZA'sının başına aynen (bayt eşit) girer: kur.py BEK satırı dosyadan `'  "devir ('` ile başlayan satırı okur (`s7/b01/yap/kur.py` emsali). `bekleyen_ariza_7_b54.txt` NUMARALIDIR — sûre 8'e KOPYALANMAZ.

## Kullanıcı kararları (değişmez)
- "Yorum / meal sorularını oturum ortasında sorma, kayda yaz; basılmamış ayet numarasını hiçbir yere (sohbet dahil) yazma."
- Her "Devam" = bir plan bloğu; blok sonunda commit + push (main) ve SendUserFile (display attach): emsal md + blok HTML.
- Kapanış notu 7 başlık (Bilanço · Kapanan iplikler · Dikkat çeken okumalar · Bağlar · ARIZA · Denetim tablosu (markdown tablo) · İlerleme), son satır "Başlık sayısı: 7 / 7 — toplam ilerleme N ayet (%X)"; Türkçe, kısa.
- Yasaklı sözcükler (sohbet ve dosyalar): sunum/yasakli.sh listesi; tarama dosya bağımsız değişkeniyle ve `< /dev/null` ile koşulur.
- `sunum/basilan.txt` BOŞALTILMAZ.
- Çalışma hızı: ARIZA koşusu bir seferde bir tane (ortak /tmp/mut_yedek); geriye dönük koşu mutasyonla birlikte koşulmaz.

## §0 Kurulum (taze oturumda; sure7_1 §0'dan farklar)
- `basilan.txt` repo'daki hâliyle (726 satır); `sunum/sinifla.py` `SON` = sûre 8'de okunmuş son ayet (blok 1 öncesi 0).
- Blok dizinleri: sûre 5 → `/home/claude/s5/`, sûre 6 → `/home/claude/s6/`, sûre 7 → `/home/claude/s7/` (`repo/oturum/sure7_bloklar/b*`) — mutasyon_sina sûre 7 sınamaları `BKOK=/home/claude/s7/` ile koşar. Sûre 8 blokları `/home/claude/bNN/` (depoda `repo/oturum/sure8_bloklar/`).
- Sûre 7 kayıtlarında geriye dönük koşu gerekirse: `SURE=7 SON=206 BKOK=/home/claude/s7/` ortamıyla.

## §3 Blok akışı farkları (sure7_1 §3 üzerine)
- kur.py: **blok 1** `s7/b53/yap/kur.py`'den (bölüm açılış biçimi; s7/b53 ARIZA üreticisi `s7/b53/yap/ariza_yap.py` kaynak alınır) türetilir — BEK satırı devir dosyasından; GERI satırı `geriye_donuk_7_b54k.txt`; bolum56 `B56_HEPSI` listeye eklenir; önceki blok `yap/karar.py` yüklemeleri sûre 8 bloklarıyla sınırlı (blok 1'de yok). Bölüm içi blok: son bloğun kur.py'sinden.
- Bölüm sonu (§4): salt okunur ajan → `yamalar/bekleyen_ariza_8_bNN.txt` (2 madde) → `sunum/bolumMM_kurallar.py` (sıradaki 57) → mutasyon sınamaları (isabetli + isabetsiz; `var8` ortamı) → geriye dönük koşu → commit.

## Sûre 7'nin son bloklarında öğrenilen kurallar (araç yakalar; yazarken uy)
- Emsal satırı: kalıp ⊂ anılan sayım etiketi; ayınla başlayan kelime etiket ayrıştırıcısında okunmaz (kalıpta kaçın); bayt eşit değilse karar 'çakışma — tam okuma sonu'; yalnız harf büyüklüğü farkı da 'çakışma değil' yazılamaz (iki kural çelişir — mealde kaçın); satır alıntısında '; ' bulunmaz (ayrıştırıcı böler).
- Her emsal ayetinin, bloktaki başka ayetlerin anılan sayımlarında geçtiği yerde çapraz bağ (bag + D3) gerekir; medde koşusu basılmış eş verirse D3 maddesinde 'medde eşleri' olarak anılır.
- Söz biçimli içerik içindeki 1. / 2. şahıs A1'de 'söz içi'; sûrenin son ayeti A4'te 'sûre kapanışı'; T 'izâ' + cevap fiili usulü bölüm içinde eşit (bolum56).
- K1 (korpusta 1) listesine '--on' eşi 1 olmayan sayım girmez (s7/b54 kur.py düzeltmesi emsal).
- Lemma adı ayn ile bitip ardından ayınla başlayan lemma gelirse ◇ zincirinde tırnak çifti kayar (bolum11 (11)); emsali s7/b53 7:200.
