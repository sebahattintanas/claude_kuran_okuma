# Oturum kapanışı — 2026-12-06 (2): tam okuma sonu listesi K · O · E tamam + bağımsız denetim ve onarımları

Önceki kapanış: `notlar/OTURUM_2026-12-06_KAPANIS.md`. Bu oturum `notlar/TAM_OKUMA_SONU_LISTESI.md`'yi sırayla yürüdü
(A1 → K → O → E); her karar kullanıcının sözüyle `notlar/KARARLAR_okuma_sonu.md` md. 50–55'te. Bütün commit'ler `main`'e itildi.

## Yapılan
1. **K1–K4** (md. 50–53): esmâ kural onayları, gaybî sahne olgusu, kök karşılıkları (فلك مأي لقي زبر سبط وفي), 4:171 REM→CONJ,
   okuma_metni tek dosya + `betikler/boyut_denetim.py`, kontrol korpusu T'den SONRA (md. 53d, şart).
2. **O1–O11** (md. 54): konum-eşli keşif ölçümleri, esmâ eksen, rab_gonderge, yıldız (kanıt değil), esit2 / adsiz3 / varlik_katalog2,
   çıpa tarayıcısı emekli, `tablolar/morph_duzeltme.json` (üst katman; morph.txt değişmez), kardeş proje devri, O9 kök-lemma
   karşılıkları (ajan turu κ 0,916), O10 gloss2 (token tabanlı), O11 mecrur ilgi aktörü.
3. **E1–E6** (md. 55a–m): transliterasyon (yalnız ◇ satırı — 55n), E2 meal çakışmaları (ajan turu κ 0,827, 99 değişiklik), E3 kökler,
   E4 meal düzeltmeleri (iki tur; lemma denetimli yayılım 313 kayıt; teveffî bağlamsal üçlü; tevellev belirsiz şahıs; R2 vasıl 'e';
   ikil taraması 37 ayet), E5 eski katman dizini (`notlar/ESKI_KATMANLAR.md`, `tablolar/mercek_aralik_indeks.json`), E6 yasaklı tarama.
4. **Bağımsız denetim** (4 dilim + yeniden denetim; `notlar/denetim_okuma_sonu/`). Onarımlar md. 55m–55r:
   - 55m: E6 kaydı eksikti (zincirli komutun yarıda kesilmesi) — eklendi.
   - 55n: E1 / R2 eşitlemeleri ◇ dışı kayıtları da yazmıştı → 484 satır geri (kanıt geri geldi).
   - 55o: 13 ek uyumu hatası + 4 meal, gloss2_v2, belge sayıları, rab_gonderge 6:76-78 (Allah dışı 8 → 11), ikil tarama listesi,
     araç onarımları, ajan turu aynaları `tablolar/*_tur/kaynak/`.
   - 55p: E2'de meal görülmeden kararlanan 40 öğe yeniden (κ 0,658) → 21 meal değişikliği.
   - 55q: 55g dışında kalan أمن kayıtları (mü'min / iman et-), 13 ayet.
   - 55r: varlik_katalog2 yeniden üretilebilir (`betikler/o5_varlik_katalog2b.py`, PYTHONHASHSEED=0; eski alanlar korunur, v2 alt alan).

## Ders (süreç)
- Zincirli komutlarda (`a && b; git commit`) ara adım düşünce commit yine atılıyor → iki kez kayıt eksik commit oldu (8e1513c, e7f2b32).
  Uygulama ve kayıt tek Python adımında ya da `set -e` ile.
- "Yalnız X alanı" iddiası diff ile doğrulanmadan deftere yazılmamalı (55j). Kuru örneklem iddiaları (55g "çekim hatası yok") tam
  taramayla desteklenmeli.
- Ajan turunda κ yalnız karar etiketini ölçer; değişiklik örtüşmesi ayrıca raporlanmalı.

## Bekleyen (yeni oturum buradan başlar)
1. **Denetim sonrası 6 — SORULDU, CEVAP YOK:** O4 / O1 keşif çıktılarındaki `anlamli: true` (aday 268'de n=1) ve Müzzemmil kolunda
   eksik "keşif" etiketi. Seçenekler: (a) yanına `anlamli_statu` uyarı alanı + Müzzemmil etiketi [Claude önerisi] · (b) yeniden adlandır ·
   (c) bırak.
2. **T2 — aday havuzu toplu testi — SORULDU, CEVAP YOK** (denetim araya girdi). 1042 kayıt: kapalı 95 · KAPATILAMAZ 60 · açık/durumsuz 887.
   Seçenekler: (a) triyaj ajan turu (kapalı / mekanik teste çevrilebilir + ölçü-null-yön taslağı / yorum) → (2) için toplu ön-kayıt,
   dondurma onayı, koşu; eşik 0,05 / 1040 [Claude önerisi] · (b) yalnız hazır ~15 aday · (c) toplu testi bırak (sapma kaydı).
   Sonra T3 (1039–1042), T5 (20 ön-kayıt dosyası), T6 (eski takip testleri), T7 (KAPATILAMAZ, tam sayımla).
3. Açık küçük kararlar: mealde 'mümin' yazımı 43 ayette ('mü'min' 80+) — eşitleme? · kök-anlam tablosu حُجَّة / حِجَج'yi 'hac'
   sayıyor (onarım) · kalan E2 birleştirmeleri yayılımı (tezekkür düşün→öğüt al, hidâyet yol göster→doğru yola ilet, süslen-) ·
   E4 notları 'ecr' (ecir / ödül), 'yüz çevir-' (sadd / i'râd) · kıraat sorusu (liste "Kaynak soruları") · E6 madde 3 (emsal
   alıntısında yasaklı sözcük) kontrol korpusunda.
4. Bilinen sınırlar: `o5_nakarat_adaylar.py` cwd koşulu (modüller morph.txt'yi cwd'den okur); E4 ilk tur girdi üreticisi kayıp;
   o9_tur_birlestir ikinci koşuda assert'te düşer; o9_tur_girdi bayt düzeyinde tekrarlanabilir değil.

## Yeni oturumda başlangıç
Depo: github.com/sebahattintanas/claude_kuran_okuma (`main`). Önce bu notu, sonra `notlar/KARARLAR_okuma_sonu.md` md. 55 (m–r)'yi
ve `notlar/TAM_OKUMA_SONU_LISTESI.md` T bölümünü oku. Usul: her madde tek tek sorulur (örnek ayet Arapça + meal, (a)/(b)/(c) +
Claude eğilimi), karar kullanıcının sözüyle KARARLAR'a, sonra commit + push. Soru sormadan önce KARARLAR'da önceki karar aranır.
