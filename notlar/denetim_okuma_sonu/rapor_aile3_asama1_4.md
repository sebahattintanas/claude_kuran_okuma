# Denetim raporu — Aile 3 Aşama 1 ön-kayıt sürüm 3.2 (rapor 4)

Mercek Oturum 22, 2026-12-08. Denetçi (bağımsız). Denetlenen: `notlar/ONKAYIT_aile3_asama1.md` sürüm 3.2 + `betikler/aile3_t3.py` (commit ef2e4c12;
betik SHA256 `63a2b1d4…bcb22`, belgede yazanla aynı). KARARLAR md. 106–109. Önceki rapor `rapor_aile3_asama1_3.md`.
Kur'an üzerinde istatistik yok. `metin_taban.metin()` yalnız kart örneklerinin bayt eşitliği için çağrıldı; betik koşularında `veri/` açılışı audit hook ile izlendi.

## Karar: **KALIR** (dar kapsamlı)
md. 108 / 109 işlenişi, karar sabitleri, öz-sınama ve üç duman temiz. KALIR yalnız şu yüzden: sürüm 3.2'de yeni yazılan K5 / K6 tanımlarında iki boşluk var (Z-1, Z-2;
dondurmadan önce kapanmalı) ve anahtar tabanı (Z-3, rapor 2'den devreden, yöneticinin işi) hâlâ yenilenmedi. Bu boşluklar Kart 6'nın seçeneklerini değiştirmez.

**Kart 6 denetçi satırı:** "Kart 6 kullanıcıya gidebilir: Arapça ve mealler ham bayt eşit, maliyetler duman ölçümüyle tutarlı, K6'nın iki tarafı doğru tanımlanmış (sûre çift
sayımları gerçekten korunur); yalnız (b) satırındaki 'K7 listesi gecikirse' ibaresi ya silinmeli ya da (a)'nın geri çekilme kuralı olarak ayrı yazılmalı (Ö-1); K5 tohumu ve K6
Markov kavşağı (Z-1, Z-2) kartı değil ön-kaydı ilgilendirir."

## 1. Otomatik denetimler (koşuldu)
| Denetim | Sonuç |
|---|---|
| `turkce_denetim.py` (`tablolar/` içinden) | 0 karşılıksız kök; okunan ayette tabloda olmayan kök 0 ✓ |
| `boyut_denetim.py` | rc 0 ✓ |
| `anahtar_denetim.py` (`betikler/`, `PYTHONHASHSEED=0`) ↔ `ciktilar/anahtar_denetim_raporu_tohum0.txt` | diff = 1 satır: **taranan 83654** (taban 83629, +25), **BOZUK 258 = 258**. Rapor 3 ile aynı sayı; sürüm 3.2 değiştirmedi. → Z-3 |
| `aile3_t3.py --oz-sinama` | `s32_karar_sabitleri_md108_md109_dogru: true`; kat_P örnekleri 7/7, 7/14, 7/21 → true; 14/21, 21/14, 2/25 → false; 7/14 r = 5 (B = 99) → false ✓. Önceki `s31_*` alanları true; `veri/` açılışı 0 |
| `--kuran` | DURDU iletisi (md. 108 / 109'u anar); `veri/` açılışı 0 ✓ |
| Duman 1 (`--null markov --dmin 1`, D2, S1_VIG_blok, ρ 0,10, R 20, B 19) | `cmp` **bayt eşit** a07e33cf ✓ |
| Duman 2 (`--null markov --dmin 21`, S2_ELS_atlama, a 20, ρ 0,05, R 2, B 9) | `cmp` **bayt eşit** 403ea22a ✓ |
| Duman 3 (`--null iki --kesisim iki_p`, D2, ρ 0, R 1, B 9) | `cmp` **bayt eşit** 0bb5ff91 ✓ |
| Ek: `--kesisim kat_P --karistirma komsu_sinif --kenar-sabit`, sürüm 3.1 (git 32cd4397) ve 3.2 betiği | iki çıktı `cmp` bayt eşit ✓ (§16.2 son satırının iddiası doğru) |
Geçici çıktılar silindi; çalışma ağacı temiz.

## 2. md. 108 / 109 ve ön-kayıt metni
- **KARARLAR md. 108 / 109:** seçenekler (a)/(b)/(c) tam, kullanıcı sözü tırnakta ("(c) Aynı ya da katı periyot", "(b) Komşu tür korunarak"), eğilimler, kartta söylenen
  sınırlar ve md. 109'un açık uyarısı ("öngörü, ölçülmedi") var; her biri ayrı commit (b2fd5e50, caf2f37a), yalnız KARARLAR'a dokunuyor ✓. Kullanıcının sözü depoda yalnız bu
  kayıttan doğrulanabilir (sohbet dökümü depoda yok); seçenek adları sürüm 3.1 kart başlıklarıyla tutarlı.
- **Seçilmeyenler:** ön-kayıtta günlük tablosu, §1, §6.3 (satır 403, 411, 417, 419), §6.4 (satır 484–485), §7.1, §8.2 (iii) (satır 593) "seçilmedi (md. 108 / 109)" ✓.
  Belgede "AÇIK-10 / 11 seçilmedi / seçilirse" kalıntısı yok (tarandı) ✓.
- **§6.3:** bağlayıcı tanım komşu sınıf alt bölümü; serbest kip maddeleri "seçilmedi" etiketli ve "karşılaştırma için kalır" diye açık ✓. Tek anlamlı.
- **§6.4:** karar = iki kesir kuralı ∧ (P*_M mod P*_S = 0 ∨ P*_S mod P*_M = 0); betik `karar_kesisim` aynı (P_argmax = argmax + 2, yani periyot değeri, indis değil ✓). Tek anlamlı.
- **§7.1:** q = 20, kesişim + `kat_P` ✓. **§8.2:** 8 koşul tablosu, D3v ana kapıdan çıktı ve yalnız K6 kol kapısı ✓; (iii) `kat_P` biçimiyle ✓; şansla düşme
  1 − 0,9887⁸ = 0,0869 ✓, birleşim 8 × 1,13 % = %9,0 ✓; P = 2 ↔ 12 çift periyot, P = 3 ↔ 8 periyot (3, 6, …, 24) ✓; 18 saat / 8 = 2,2 saat / koşul ✓.
- **Betik 3.1 → 3.2 diff:** yalnız docstring, sabitler (`KARAR_KESISIM`, `KARAR_KARISTIRMA`, `KESISIM`, `KARISTIRMA`), `oz_sinama_3_2` ve üç ileti; hesap yolu değişmedi ✓.

## 3. Kart 6 (AÇIK-4)
- Arapça: 55:13, 37:1, 37:2 `metin_taban.metin(s, a, "ana")` çıktısıyla **ham bayt eşit** (NFC değil — belgenin "ham bayt" beyanıyla tutarlı) ✓. Mealler `okuma_metni.json`
  `meal` alanıyla birebir ✓. §9.1'deki 37:1–3, 77:15, 2:1, 19:1 ve 33:35'in ilk dört tokenı da ham bayt eşit ✓.
- **K6 sözcük tarafı:** "ayet sonu sabit + sonraki ayetin ilk sınıfı korunur → sûrenin bütün komşu sınıf çift sayımları korunur" doğru (ayet içi karıştırılan kısmın ilk ve son
  sınıfı çift sayımlarıyla belirlenir; ayetler arası çift = (sabit son token, korunan ilk sınıf)). Ayetler bağımsız, her biri kendi kümesinde düzgün → kesin permütasyon testi;
  Ω_K6 ⊂ Ω_ana ("daraltılmış") doğru. "1–2 tokenlık ayetlerde vekil = gözlenen" doğru.
- **8 durumlu tablo (§9.2):** 8 satır, her biri tek cümle, K5/K6/K7 bileşimleri eksiksiz ve tekrarsız ✓; ek cümle ve "ana kol geçmediyse yorum yok" ✓.
- **Maliyet:** "≈ 3 dk / kol": duman 15,9 sn / tekrar (B = 99, Kur'an boyunda sentetik: `N_HARF` 322 581) × 10 ≈ 2,7 dk ✓. "K6 kol kapısı ≈ 2,5–3 saat" kestirim etiketli ✓.
- Alıntılar (matematikçi kart 1/2/3, denetçi rapor 0/1) kaynaklarıyla birebir ✓. "md. 109 sonrası görüş yok" notları doğru.

## 4. Kart 4 ve Kart 7
- **Seçenekler değişmedi:** (a)/(b)/(c) çekirdek metinleri 32cd4397 ile aynı; yalnız "Ek iş" / "Betikte hazır" ekleri ve Kart 7 (b)'deki ara yol cümlesinin §14'e uydurulması
  (doğru düzeltme: kapı sonrası model değişikliği sapmadır) ✓. Kart 7 (c)'ye "md. 109'dan beri komşu sözcük uyumu da" eki doğru.
- Kart 4 yeni cümleleri doğru; "komşu sınıf karıştırmasıyla T4 hiç sınanmadı → … (öngörü, ölçülmedi)" etiketli ✓. Maliyetler "kestirim" ✓.
- Kart 7 "707 bin hücre" = 29⁴ ✓. Ölçülmemiş iddialar etiketli; iki küçük hata Ö-2, Ö-3'te. Kullanıcıyı yanıltacak hata yok.

## 5. Bulgular
**Zorunlu (dondurmadan önce; kartları durdurmaz):**
- **Z-1** §9.2 satır 696–700 (K5) ve 709 (K7): "parça = çıkarılan ayetler arasındaki bitişik kesim" ama tohum şeması `[.., 31/32, kol, s]` sûre no ile; bir sûrede birden çok kesim
  olunca `t3_test` `parca_no` tekilliği (betik satır ~352, ValueError) bozulur ve kesim tohumu tanımsız kalır. Düzeltme: kesim tohumunu yazın (ör. `[.., kol, s, kesim_no]`,
  kesim_no ≥ 1) ve betiğin parça numarası kuralını buna göre genişletin; sonuç görülmeden.
- **Z-2** §9.2 satır 702–703 (K6 Markov tarafı): "her ayetin harf boyu ve son 2 harfi sabit, gövde Markov-2" tek anlamlı değil: (i) gövde neyle başlar (önceki ayetin son 2 harfi
  mi, gözlenen ayetin ilk 2 harfi mi); (ii) gövdenin sonu sabit son 2 harfe koşullu mu üretilir (Markov köprüsü) yoksa serbest üretilip yapıştırılır mı — ikincisinde kavşak
  üçlüleri modelin üretmeyeceği biçimde olabilir ve bu yapaylık tam da fâsıla periyodunun oturduğu ayet sonlarındadır; (iii) çekiliş sırası (ayet ayet, tek sûre akışından).
  Düzeltme: üçünü yazın; D3v kol kapısı bu tanımla koşulur.
- **Z-3** (rapor 2'den devreden; kriptoloğun değil yöneticinin işi) anahtar tabanı 83629 ↔ şimdi 83654, BOZUK 258 aynı. Taban yenilensin (Seviye 1) ya da fark gerekçesiyle kayda geçsin.

**Önerilen:**
- **Ö-1** Kart 6 (b) satır 1039: "(K7 listesi gecikirse)" seçeneği koşula bağlıyor; eğilim satırı da "(a), gecikirse (b)" bileşik seçimi öneriyor. Kullanıcı (a)'yı seçerse
  geri çekilmenin kendiliğinden mi olacağı belirsiz. (b)'yi düz seçenek bırakın; (a)'ya "K7 listesi dondurmaya kadar yoksa tablo K5 + K6 ile kurulur" kuralı isteniyorsa (a)'nın
  içine yazın. §9.2 satır 724'teki "K7 düşerse" ifadesi de K7'nin kapısı olmadığı için "K7 listesi yoksa" olmalı; (b) için 4 durumlu tablonun cümleleri §9.2'de yazılı değil (kural var, metin yok).
- **Ö-2** Kart 7 satır 1066–1067: "Heterojen koşullar uyum içermeyen D2 tabanlı olduğundan ikinci karşılaştırmanın orada yanlı olması beklenmez" — D2 boşluk dahil 2. derece
  Markov zinciridir, sözcük sınırı ötesi harf bağımlılığı vardır (bir sözcüğün ilk harfi öncekinin son harfine bağlı); komşu sınıf bunu yalnız kısmen taşır. Öngörü etiketi var,
  gerekçe eksik: "sözcük sınırı ötesi harf bağımlılığı kısmen taşınmaz; koşul 2 ve 6–7 bunu sınar" eklenmeli.
- **Ö-3** Kart 7 satır 1076: "md. 109'dan sonra heterojenliği ikinci karşılaştırma taşıdığı" — sûre başına harf sıklığını taşıma md. 106a'nın sûre içi karıştırmasından gelir
  (serbest kipte de vardı); md. 109'a bağlamak yanlış kaynak. "md. 106a'dan beri" olmalı.
- **Ö-4** §11.3 madde 22 (satır 827–829): 91:1–3'ün "belgedeki Arapçanın alt dizgisi olduğu" denetlendi deniyor; sürüm 3.2 belgesinde (ve 3.1'de) 91. sûre Arapçası yok
  (kartlar çıkarıldı). Beyan "91:1–3 belgede yok; denetlenmedi" diye düzeltilmeli.
- **Ö-5** §9.2 satır 706: "komşu sınıf korunarak ayet sonu sabitlemek sûre ölçeğinde düzgün örneklenemez" fazla kesin; "bilinen basit kesin yöntemle örneklenemez" yazılmalı
  (kriptolog gerekçesi, ölçülmedi).

## 6. Kaydın eksiksizliği
ef2e4c12 yalnız ön-kayıt ve betiği değiştirdi; KARARLAR'a yazılmadı ✓. §16.2 sürüm 3.2 satırlarının hepsi yeniden üretildi ve doğru. Kapı / güç / komşu sınıflı T3 koşusu
yapıldığına dair iz yok ✓. Matematikçinin md. 109 sonrası görüşü bekleniyor (Kart 6 gitme şartının öteki yarısı).
