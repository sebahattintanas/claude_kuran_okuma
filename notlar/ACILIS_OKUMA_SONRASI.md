# Açılış notu — okuma sonrası evre

Yazıldı: 2026-12-06 (TAM_OKUMA_SONU_LISTESI A1). Okuma 6.236 / 6.236 tamam (2026-12-04). Bu not okuma evresinin açılış belgelerinin
(`ACILIS_PROMPTU.md`, `OKU_BENI_OTURUM.md` — blok akışı) yerine geçer; onlar tarihî kayıttır.

## İlk iş
1. `git clone https://github.com/sebahattintanas/claude_kuran_okuma k` (itme yetkisi oturuma eklenmişse doğrudan `main`'e itilir;
   yoksa değişen dosyalar depo yapısında zip olarak verilir).
2. Düz çalışma kopyası: `mkdir calisma && cp -r k/betikler/* k/tablolar/* k/veri/* calisma/ && cp -r k/ciktilar k/bulgular calisma/`
   (+ `cp k/tablolar/p1_isaret.json calisma/`).
3. Oku: en son `notlar/OTURUM_*_KAPANIS.md` → `notlar/KARARLAR_okuma_sonu.md` (son maddeler) → `notlar/TAM_OKUMA_SONU_LISTESI.md`.

## Durum (2026-12-06)
- Esmâ ön-kaydı H1-H4 koşuldu (`ONKAYIT_esma_katmanlari.md` §8.15 / §8.15a); aday 435 ekleri (Ek A, B, C) ve tanrısal 1P turu koşuldu
  (`ONKAYIT_435_ek.md` §8.4-§8.6a). ELENENLER yeniden okundu (karar md. 42).
- Sıradaki iş: `TAM_OKUMA_SONU_LISTESI.md` önerilen sırayla — A → K → O → E → T.

## Dondurulmuşlar (değiştirilmez)
`betikler/esma_h14.py` (f94a41aa…) · `notlar/TANIM_esma_h14.md` (0d950981…) · `betikler/ek435_AC.py` (1b188044…) ·
`betikler/ek435_B.py` (59dadc46…) · e_el kararları (`esma_el.py`, `esma_kayit.json`) H1-H4 ve eklerin girdisidir: bir e_el değişikliği
yalnız yeni sürüm + sapma kaydıyla yapılır, biten testler geriye dönük yeniden yazılmaz.

## Usul
- Tanımsız her nokta kullanıcıya TEK TEK sorulur; kararsız noktalar örnek ayetin Arapçası ve mealiyle. Kararlar kullanıcının sözüyle
  `KARARLAR_okuma_sonu.md`'ye (yeni madde numarası son kapanış notunda).
- Her test: ön-kayıt → betik → yalnız yapay kip → bağımsız denetçi → SHA ile dondurma → kullanıcı onayıyla TEK koşu → koşu sonrası
  bağımsız denetim → sonuç ön-kayda (§8.x), düzeltmeler ayrı alt bölümde (§8.xa).
- Elle işaret turu gerekiyorsa: kapalı protokol önceden yazılır, tur test sonuçlarını görmemiş ayrı ajanlarla, yalıtılmış klasörlerde
  yapılır; uyum ikinci ajanla (κ ≥ 0,80). Aynı model ailesi κ'yı şişirir — rapora yazılır.
- Ön-kayıtsız her bakış "keşif" etiketi taşır; bir testin sonucu bilinirken tanımlanan ek / kol "bulaşmalı" diye yazılır.

## Epistemik disiplin (okuma evresinden aynen)
Ölçüm ile yorum ayrı. Araç açığı metin hakkında kanıt değildir (aday 924). Sayı hafızadan yazılmaz, korpustan sayılır. Betiklere elle
Arapça sabit yazılmaz. Null sonuçlar pozitifler kadar dikkatle kaydedilir.
