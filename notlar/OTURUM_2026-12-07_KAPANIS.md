# Oturum kapanışı — 2026-12-06 gece / 2026-12-07: T2 U08 ailesi — tanım → ön-kayıt → denetim → dondurma → tek koşu

Önceki kapanışlar: `notlar/OTURUM_2026-12-06_4_KAPANIS.md` (ekip yapısı) ve `notlar/OTURUM_2026-12-06_3_KAPANIS.md` (T2, ARA).
Bu oturum (3)'ün "Bekleyen 1–2" maddelerini (U08 karar 4/4 ve aday özel kararlar) açıp U08'i tek koşuya kadar götürdü.
Kararlar `notlar/KARARLAR_okuma_sonu.md` **md. 65–70**. Bütün commit'ler doğrudan `main`'e itildi.

## Yapılan
1. **U08 tanım kararları** (md. 65, 66a–w): medde açığı (`kafiye()` U+0653'ü silmiyordu; 76 ayet "ٓ" sınıfı: 19 mukattaa + 57 gerçek ayet
   sonu) → ana kolda U+0653 silinir, mukattaa (20 ayet; 20:1 sonradan eklendi, md. 66k) dışlanır, ham `kafiye()` duyarlılık (md. 65, 66l).
   Keşif sûresi ilkesi (md. 66a): her adayın keşif sûresi ana kolda dışarıda, duyarlılık kolunda içeride (7: 2, 69, 70, 74; 114: 8; 509: 24;
   1018: 35; 1042: 2). 427 ve 466 yalnız betimleme (md. 66i). 509 hipotezi daraltıldı (md. 66g), birleştirme ortak null + mid-p ortalaması
   (md. 66h, 66n). 1018 son blok = maksimal koşu (md. 66m). Hüküm dili ve "kırılgan" (md. 66p).
2. **Ön-kayıt `notlar/ONKAYIT_U08.md`** sürüm 0 → 6 (matematikçi; açık noktalar 23 + 9 + 3 + 1, hepsi kullanıcı kararıyla kapandı).
3. **Denetimler** (`notlar/denetim_okuma_sonu/`): `rapor_U08_onkayit.md` (KOŞULLU; K1 1018 kol 2 yapısal sabitti → bağımsız permütasyon,
   md. 66s), `rapor_U08_onkayit_2.md` (KOŞULLU), `rapor_U08_betik.md` (KOŞULLU), `rapor_U08_betik_2.md` (GEÇER), `rapor_U08_kosu.md` (GEÇER).
4. **Betikler:** `betikler/u08_sinif.py` → `tablolar/u08_sinif.json`; `betikler/u08_kontrol.py` (`--yapay` / `--kos`, onay ortam değişkeni +
   `tablolar/u08_parmak.json` ile 11 SHA ve numpy denetimi); `notlar/U08_BETIK_RAPORU.md`. Yapay kipte bulunan **1018 null yanlılığı**
   (döngüsel kaydırma blok yapılı dizide %31 ret) → düzeltilmiş null N2 (döngüsel uzay), yapay kalibrasyon 0,015–0,050 (md. 66x, 66y;
   `betikler/u08_1018_null_deneme.py`).
5. **Dondurma** (md. 68: parmak 2b9af587…, ön-kayıt af660133…, betik 3916f4c8…) ve **tek koşu** (md. 69; ~29 dk, çıkış 0).

## Sonuç (md. 70) — hepsi Kur'an içi (md. 53d)
- Beş ana test **desteklenmedi**: 7 p 0,2516 · 114 p 0,6680 · 509 p 0,1889 · 1018 p 0,9355 · 1042 p 0,4056 (eşik 0,05/1040).
  Keşif sûreleri dahil kollar da uzak (0,24–0,87). Global eşiği geçen yalnız bağımsız permütasyon kolları (fâsılanın bilinen blok yapısı).
- Okurken görülen tekil örnekler (Hâkka, Enfâl, Nûr, Fâtır, Bakara) sûreler arası eğilime genellenmiyor. "Desteklenmedi" ≠ "örüntü yok".
- 7 tutucu bir testti (yapayda ret 0,005–0,013); n ≥ 10 kolunda p 0,017 (yerel).
- Yan bulgu: sûre 20'nin "4 sınıf"ı medde açığı + 20:1 mukattaa kaynaklı.

## Körlük kaydı
- md. 66c: yönetici 509'un ham koşu değerlerini 12 sûrede gördü (karar hazırlığında); matematikçi taslak yazarken 66c'yi istemeden gördü.
  Öteki adaylar koşuya kadar kör kaldı.

## Ders
- Yapay veride kalibrasyon sınaması dondurmadan önce zorunlu olmalı: 1018'in "zararsız sınır" sayılan null'u %31 yanlıydı.
- Bir null'un neleri sabitlediği kâğıt üstünde ispatlanmalı (1018 kol 2, 509 runs) — p = 1 kolu kendiliğinden "kırılgan" üretirdi.
- Hazırlık betiklerinde test istatistiği yazdırılmaz (66c); yalnız yapısal sayım.
- Parmak dosyası zincirinde döngü: parmak dosyasının SHA'sı ön-kayda değil karar maddesine yazılır.

## Bekleyen (sırayla)
1. **Kullanıcının kriptolog oturumu** (paralel; aynı depo — her yazımdan önce `git pull --rebase`, kendi bölümüne yaz).
2. **Mukattaa tam denetimi** (md. 70; yeni oturum): mukattaa dahil kollar, permütasyonlu; etiket "koşu sonrası, aranırken; betimleme; payda
   dışı; U08 hükmünü değiştirmez". İlk karar: tasarım (hangi kollar, ana / ham sınıf). Donmuş U08 dosyaları değişmez — yeni betik / yeni çıktı.
3. U08'in resmî kapanışı (ONKAYIT §17, ELENENLER, aday durumları) mukattaa denetiminden sonra.
4. Kalan 23 aile (U01–U24, U08 hariç) + tartışmalı 26 + TEKIL 657; T5, T6, T7; kapanış notu (2)'nin küçük açık kararları.
5. `anahtar_denetim` 74 / taban 70 — YAPILACAKLAR'daki 4 BOZUK borcuyla örtüşür.

## Yeni oturum için
Önce bu not, sonra KARARLAR md. 65–70, `notlar/ONKAYIT_U08.md` (sürüm 6, DONMUŞ), `notlar/denetim_okuma_sonu/rapor_U08_kosu.md`,
`ciktilar/u08_kosu.json`. Usul CLAUDE.md'deki gibi (Seviye 2–3 tek tek, örnek ayet + seçenek + eğilim; karar kullanıcının sözüyle).
Oturum kotası: ≤1 gerçek koşu.
