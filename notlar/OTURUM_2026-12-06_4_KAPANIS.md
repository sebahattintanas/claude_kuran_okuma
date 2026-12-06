# Oturum kapanışı — 2026-12-06 (4): ekip yapısı, H1 kontrolü, okuyucu site, gloss düzeltmeleri

Paralel oturum notu: T2 oturumu (`notlar/OTURUM_2026-12-06_3_KAPANIS.md`, ARA) kullanıcı kararıyla durduruldu; bu oturum ekip yapısını
kurdu. **T2 oturumu devam ederken önce bu notu, sonra md. 58–64'ü oku.** Kararlar `notlar/KARARLAR_okuma_sonu.md` md. 58–64.

## Yapılan
1. **Ekip (md. 58):** `CLAUDE.md` (yönetici talimatı: oturum başı / usul / onay seviyeleri / kota / ekip masası) + `.claude/agents/` 10 uzman:
   dilbilimci, matematikci, kozmolog, kriptolog, denetci, korpus_dilbilimci, metin_tarihci, web_tasarimci, anlatici, temsilci.
   Ortak çalışma `notlar/EKIP_MASASI.md` (tur 1–2 kaydı, "Denenen yollar" tablosu); `notlar/KRIPTOLOG_ONERILERI.md`.
   Payda kuralı: ekip kartları T2'nin 1040 paydasına GİRMEZ (Aile 2). Onay seviyeleri: Seviye 1 temsilci (uzman önerisi + denetçi GEÇER +
   itiraz yok), Seviye 2–3 kullanıcı. Kota: tur başına ≤3 kart, ≤2 açık ön-kayıt, oturum başına ≤1 gerçek koşu.
2. **H1 kontrolü (md. 58d, 59, 60):** yeniden açıldı, aynen yeniden donduruldu (§9.3 kurulum), tek koşu (K = 38, p_sıra = 0,0513), koşu sonrası
   denetim GEÇER, KAPANDI. Hüküm: "H1'in yayılımı Rab'a özgü olarak ayırt edilemedi; sûrelerin söz dağarcığı farkıyla uyumlu."
   §9.4a döküm, §9.4b betimleme notu (lafız dışlaması sırayı etkiliyor; kol 4'te R 5.). R'nin üstündeki tek kontrol ناس → hitap merkezi fikri
   (kriptolog K-2) ayrı ön-kayıt ister. Lafız merkezi ön-kaydı (H1-k2) bekliyor, körlük notu zorunlu.
3. **Temsilci onayları (md. 59 eki; md. 58c yetkisiyle):** (i) ONKAYIT_h1_kontrol §9.4a; (ii) ELENENLER.md h1 kontrol sayıları + iptal notu;
   (iii) YAPILACAKLAR'a anahtar_denetim 4 BOZUK borç kaydı. → Kullanıcıya listelendi; geri alınmadı.
4. **Okuyucu site (`sunum/okuyucu/`, v2):** yerel (127.0.0.1) Kur'an okuyucu — kelime/kök/lemma paneli, Diyanet (yalnız kullanıcının
   makinesinde, depoya girmez) + öneri meal + kelime farkı, merkez seçici (lafız/Rab/hitap/kök/lemma/rastgele eşleşik), arama (sûre akordeonu,
   mealli), kelime profili + ekip notları (`sunum/okuyucu/notlar/kok_notlari.json`: ربب رحم أمن علم نور — dilbilimci + matematikçi pilot).
   Çalıştırma: `python sunum/okuyucu/baslat.py`.
5. **Gloss düzeltmeleri (md. 61–63; `gloss2_v2.json` yeniden üretildi, `gloss2.json` / okuma metni / meal değişmedi):** آمِن → 'güvende olan'
   (16 token), أَعْلام → 'dağlar' (2), Yûsuf 5 rabb → 'efendi' (kelime düzeyi; yeni `tablolar/gloss2_token_karsilik2.json`).
   md. 64: `rab_gonderge.json` aynen kalır ("şimdilik").

## Ders
- Yeni ajan dosyaları yalnız sonraki oturum başında yüklenir; aynı oturumda rol dosyası okutulan genel ajan kullanıldı.
- Ekip önerisi ile donmuş tasarım çelişirse önce donmuş tasarım okunur (matematikçi tur 2 önerisini görmeden yapmıştı, geri çekti).

## T2'ye etkisi (devam eden oturum için)
- T2 girdi SHA'ları (md. 56h) bu oturumdaki değişikliklerden ETKİLENMEDİ (gloss2_v2, kok_lemma_turkce, rab_gonderge listede yok).
- rab_gonderge kullanan 4 aday (U.json): tablo değişmedi (md. 64); kullanıcı "şimdilik" dedi — T2 dondurulmadan önce yeniden sorulabilir.
- kök sayımına dayanan adaylarda bilinen sınırlar: نور kökü nâr (ateş) 145 + nûr 43 + münîr 6 (lemma düzeyinde ayrılmalı);
  'iman' kavramındaki 16 آمِن (md. 61; kapı testi sonucu değişmez).
- Ekip yapısı geçerli: T2 bloklarında denetçi + temsilci usulü (CLAUDE.md).

## Bekleyen
1. T2: `OTURUM_2026-12-06_3_KAPANIS.md` "Bekleyen" listesinden (U08 karar 4/4 …).
2. Ekip masası açıkları: hitap kalıbı kuralı (dilbilimci), rastgele eşleşik havuzu (kriptolog / matematikçi), ◈K fizik okuması kaydı yok (kozmolog).
3. Kontrol korpusu ve metin tabanı (korpus_dilbilimci, metin_tarihci) — T'den sonra; nuzul.json doğrulaması hazırlık olarak öne alınabilir.
4. anahtar_denetim 4 BOZUK onarımı (YAPILACAKLAR).
5. Sıradaki ekip notları (kullanıcı kök sırası verecek).
