# Oturum kapanışı — 2026-12-05 (2. oturum, akşam): H1 kontrol sorusu

Önceki kapanış: `notlar/OTURUM_2026-12-05_KAPANIS.md` (esmâ ön-kaydı H1-H4). Bu oturum onun "Bekleyen 1" maddesini işledi.

## Yapılan
- Kontrol sorusunun ("H1'in sûreler arası yayılımı Rab'a özgü mü; sık isimlerde de var mı?") 15 tanım noktası kullanıcı
  kararıyla kapatıldı: KARARLAR md. 37 (a–l), 38 (a–g), 39 (a–c).
- Ön-kayıt `notlar/ONKAYIT_h1_kontrol.md` (sürüm 3) ve betik `betikler/h1_kontrol.py` yazıldı; üç bağımsız denetim
  (15, 16, 17) eşlik etti; yalnız yapay kipte koşuldu (ekilmiş ρ doğrulaması 12/12 geçti); donduruldu (md. 40;
  betik 647308fb…, ön-kayıt 0d8964ca…).
- Kullanıcı tek koşuyu önce bekletti ("Bekle"), sonra testi bıraktı (md. 41, "Bu testi tamamen bırak"): dondurma geri
  çekildi, **`--kos` hiç koşulmadı**, çıktı üretilmedi.

## Durum
- H1 hükmü (§8.15) aynen: yalnız "R payı sûreden sûreye rastlantıdan fazla değişiyor". Rab'a özgüllüğü SINANMADI.
- **Körlük yerinde:** kontrol lemmalarının gerçek sıklığı, sûre dağılımı, ρ̂'si ve K hiç hesaplanmadı (yalnız md. 37'deki
  adsız yapısal sayım: ≥50 ayet ≈ 113 isim lemması). Bu yüzden test bozulmadan YENİDEN AÇILABİLİR: yeni karar maddesi →
  `ONKAYIT_h1_kontrol.md` §9'a yeniden açılış kaydı → SHA'ların yeniden yazılması (dondurma) → kullanıcı onayıyla tek koşu
  (`cd calisma && python3 h1_kontrol.py --kos`, ~35-40 dk) → koşu sonrası bağımsız denetim.
- Betik, ön-kayıt ve ELENENLER satırları depoda kalır; hiçbir şey silinmedi.
- Bu oturumun öğrendikleri: R'nin 629 ayetine yakın sıklıkta isim neredeyse yok (sıklık eşleme yerine ≥50 havuz + sıklıktan
  bağımsız ρ̂); ρ̂ = (V − μ₀)/(p̄(1−p̄)) beta-binom altında ≈ c·ρ, c ≈ 0,965 (sırayı değiştirmez).

## Bekleyen — hepsi kullanıcı kararı (önceki kapanıştan, sırayla)
1. ~~H1 kontrol sorusu~~ — iptal (md. 41); yeniden açılabilir (yukarı).
2. **ELENENLER'in birlikte yeniden okunması** (`ELENENLER.md`, `tablolar/elenenler.json`).
3. Aday 435 ekleri (Ek A/B/C; sekiz tanımsız nokta, `ONKAYIT_435_ek.md` §8) ve tanrısal 1P turu.
4. `TAM_OKUMA_SONU_LISTESI.md`'deki öteki K kararları (K2 çıpa, K3 mercek/gloss, K4 depo), O onarımları, E eşitlemeleri, T testleri.
5. H1'den doğabilecek aday (R ayetlerinin söz/dua bağlamı) — yalnız fikir; kayıt açılmadı.

## Depo durumu (ÖNEMLİ)
- Bu oturum depoya İTEMEDİ (git proxy: depo oturumun yetkili kaynaklarında değil). Değişiklikler yerel commit'lerde
  (a93a947 → 68ef0d8) ve kullanıcıya verilen zip'te: `fark_a93a947_h1_kontrol_iptal.zip` (+ bu not ile son hâl:
  `fark_a93a947_oturum_2026-12-05_2.zip`). Kullanıcı elle yükler.
- Yeni oturum yüklemeden sonra açılırsa: taze klonda bu dosyanın ve `KARARLAR_okuma_sonu.md` md. 41'in varlığı kontrol
  edilir; yoksa zip henüz yüklenmemiştir — önce yüklenmesi istenir.

## Yeni oturum için
- Kurulum: temiz klon `k/`, itme ağacı `repo/`, düz çalışma kopyası `calisma/` (betikler, tablolar, veri, ciktilar, bulgular).
- Dondurulmuşlar değişmez: `betikler/esma_h14.py` (f94a41aa…), `notlar/TANIM_esma_h14.md` (0d950981…). Kayıtlar geriye
  dönük yeniden yazılmaz; ön-kayıt değişiklikleri yalnız sapma kaydı.
- Usul: her adımda bağımsız denetçi; tanımsız her nokta kullanıcıya tek tek; kararlar kullanıcının sözüyle
  `KARARLAR_okuma_sonu.md`'ye (**sıradaki madde 42**); ön-kayıtsız her bakış "keşif" etiketi taşır.
- İlk okunacaklar: bu dosya → `OTURUM_2026-12-05_KAPANIS.md` → `KARARLAR_okuma_sonu.md` md. 35–41 → `ELENENLER.md` →
  `TAM_OKUMA_SONU_LISTESI.md`.

## Ek (2026-12-05 21:45) — depo durumu güncellendi
Kullanıcının isteğiyle depo oturuma itme yetkisiyle eklendi ve commit'ler doğrudan `main`'e itildi (a93a947 → 35509e6,
ileri sarma). Yukarıdaki "Depo durumu" bölümü artık geçersiz: zip'in elle yüklenmesi GEREKMEZ. Yeni oturum taze klonda bu
dosyayı ve `KARARLAR_okuma_sonu.md` md. 41'i doğrudan bulur.
