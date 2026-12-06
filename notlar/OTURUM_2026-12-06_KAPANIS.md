# Oturum kapanışı — 2026-12-05 gece / 2026-12-06: ELENENLER yeniden okuması + aday 435 ekleri (Ek A, B, C) tamam

Önceki kapanış: `notlar/OTURUM_2026-12-05_2_KAPANIS.md` (H1 kontrol sorusu iptal). Bu oturum onun "Bekleyen 2" ve "Bekleyen 3"
maddelerini kapattı. Bütün commit'ler doğrudan `main`'e itildi (son: bu notla birlikte).

## Yapılan
1. **ELENENLER yeniden okuması (KARARLAR md. 42).** 41 kayıt: (i) yerinde kalsın 24 · (ii) aday 17 · (iii) ertele 1 (`aday435_ekleri`).
   Adaylar yalnız işarettir; hiçbiri açılmadı (`ELENENLER.md` sonundaki tablo). Aday aileleri (Claude'un gruplaması): kapanış
   formülleri (42e, f, g, h, k, n) · esmâ tanımının sınırı (42o, p, q) · sûreler arası (42i, m) · yapısal profiller (42b, c, d, j) ·
   köksüz kelimeler (42a) · sahte Rab (42r-b).
2. **Ek A (K0) + Ek C** (md. 43 a-l, 44): `betikler/ek435_AC.py` (SHA 1b188044…), tek koşu, denetim 18-20; sonuç `ONKAYIT_435_ek.md`
   §8.4 / §8.4a, `ciktilar/ek435_AC.json`.
3. **Tanrısal birinci şahıs işaret turu** (md. 45-47): `notlar/PROTOKOL_1P_isaret.md` (Kural 0-6), `betikler/p1_girdi.py`,
   25 işaretçi + 4 uyum ajanı (`tablolar/p1_tur/`), birleştirme `betikler/p1_birlestir.py` → `tablolar/p1_isaret.json`,
   `ciktilar/p1_uyum.json`. T 2.154 · D 2.706 · B 17; κ = 1,000 (762 kelime; aynı model ailesi — tutarlılık, bağımsız uyum değil);
   ölçüm dışı 17 ayet; çapa 2.149. Sahte çapa kontrolü temiz. Denetim 21-22.
4. **Ek B (K1-K3)** (md. 48 a-j, 49): `betikler/ek435_B.py` (SHA 59dadc46…), tek koşu, denetim 23-24; sonuç §8.6 / §8.6a,
   `ciktilar/ek435_B.json`. 280'lik Bonferroni ailesi tam.

## Sonuçların özü (hepsi ikincil ve bulaşmalı — §8.2; kapıyı ve bantları değiştirmez)
- Kapının "lafza yakın" kavramlarında (hüküm, ilim, 'غفر') yakınlık GERİ yöndedir (kavram lafızdan sonra) ve mühür / esmâ
  tokenlerine bağlıdır: mühür kolunda (K0-K2) ve esmâ çapa olunca (K3) kaybolur → esmâ fâsılasının yan etkisi.
- hidâyet sınırdadır (K0 0,00014; K1 0,00016; eşik 0,000179).
- Rab uzaklığı yalnız K0'da ölçülebilir ve orada sağlamdır (K1-K3'te Rab çapa → test tanımsız).
- K0-K3 boyunca sağlam tek sonuç hudûd ileri — yapısal ('ḥudūdu'llāh', n = 14). K1-K3'te yeni çıkan anlamlılar ('رسل' geri,
  'كتب' geri, âyet ileri, 'عبد' ileri) da tamlama / fiil-nesne bitişikliğidir.
- Ek C: kapının 35 kararından 34'ü nakarat-hariç korunur; tekzîb anlamlıya geçer (uzak; kapıda sınırdaydı).
- Katmanlar ilerledikçe medyan testi kabalaşır (null medyanı 7-9; p = 1 eşit-medyan testleri K3'te 21).

## Yeni bulgular (kayıt; onarım değil)
- **Morfoloji hataları (birinci şahıs / edilgen etiketi):** 'ءَاتَىٰ' IMPF 1S (7:190 ×2, 9:75, 65:7; md. 45i soru 3); 4:105 'arâke',
  9:74 'ağnâhum', 42:51 'verâ'i', 79:32 'ersâhâ' (1P turunda ajanların bulduğu; B → ölçüm dışı); 4 sahte PASS (3:159, 17:35, 26:21,
  39:73; md. 48f) + 3 'zidnâ' (16:88, 17:97, 18:13). → `TAM_OKUMA_SONU_LISTESI` O onarımlarına eklenmeli (aday 1037 ailesi).
- 1P işaretleri okuma kaydı ◈A alanının sûre 9-35'te bulunmadığını gösterdi (1.135 ayet ◈A'sız).

## Bekleyen — hepsi kullanıcı kararı
1. **`TAM_OKUMA_SONU_LISTESI.md`'deki K kararları (K2 çıpa, K3 mercek/gloss, K4 depo), O onarımları, E eşitlemeleri, T testleri**
   (önceki "Bekleyen 4") — sıradaki iş.
2. ELENENLER'den çıkan 17 aday işareti (md. 42) — açılmaları kullanıcı kararıyla, yeni ön-kayıtla.
3. H1 kontrol sorusu (md. 41'de iptal; körlük yerinde, yeniden açılabilir).
4. H1'den doğabilecek aday (R ayetlerinin söz/dua bağlamı) — yalnız fikir.

## Yeni oturum için
- Kurulum: temiz klon `k/`, düz çalışma kopyası `calisma/` (betikler, tablolar, veri, ciktilar, bulgular + `p1_isaret.json`).
- Dondurulmuşlar değişmez: `esma_h14.py` (f94a41aa…), `TANIM_esma_h14.md` (0d950981…), `ek435_AC.py` (1b188044…),
  `ek435_B.py` (59dadc46…). Kayıtlar geriye dönük yeniden yazılmaz; ön-kayıt değişiklikleri yalnız sapma kaydı.
- Usul: her adımda bağımsız denetçi; tanımsız her nokta kullanıcıya TEK TEK (kullanıcı isteği, 45f); kararlar kullanıcının sözüyle
  `KARARLAR_okuma_sonu.md`'ye (**sıradaki madde 50**); kararsız noktalar örnek ayetin Arapçası ve mealiyle sorulur (42 usul eki).
- İlk okunacaklar: bu dosya → `KARARLAR_okuma_sonu.md` md. 42-49 → `ONKAYIT_435_ek.md` §8.3-§8.6a → `TAM_OKUMA_SONU_LISTESI.md`.
