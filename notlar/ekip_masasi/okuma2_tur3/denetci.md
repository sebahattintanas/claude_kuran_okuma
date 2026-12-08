# Denetçi, tur 3: Okuma 2 şema taslağı 0.1 + KUYRUK — **Tur 4'e gider**

2026-12-08. Salt okur denetim (commit yok). Kartlar, taslak, kuyruk ve md. 83–87 okundu. Doğrulamalar morph.txt üzerinde tam taramayla yapıldı.
**Gerekçe:** körlükte iki açık çelişki var (K-1, K-2) ve okuyucu ajanın yalıtımı tanımlı değil (K-3). Kuyrukta 6 seçenek kartlarla uyuşmuyor (C-1). Bunlar kapanmadan 1.0 yazılamaz.
Sınıflar: K = pilotu engeller · C = 1.0'dan önce düzelir · N = not.

## (2) Körlük
- **K-1 Ham morph ↔ sızıntı taraması.** Taslak §5'e göre paket, `POS:` / `LEM:` izi ve "araç çıktıları" taranmadan çıkmaz. §7 ve Q-3(a) ise okuyucuya ham morph verir. Bu durumda paket ya hiç çıkmaz ya da tarama gevşetilir. Ayrıca morph satırları adresle başlar (`1:1:1:1	بِ…`), yani Q-4(a) boşa düşer. Düzeltme: sızıntı taraması yasak listesiyle değil, **izin listesiyle** yapılsın. Morph adres sütunu `birim_no:k` ile değiştirilsin. Ham morph "izinli araç girdisi" diye adıyla yazılsın.
- **K-2 Şablon ön-dolgusu adres sızdırıyor.** Dilbilimci C'ye göre `okuma2_sablon.py` `adres` (s:a:k) alanını okuyucuya hazır veriyor. Kayıt dosyası da `okuma2/kayit/<sure>.jsonl`. Okuyucunun yazdığı ya da gördüğü her alan opak olmalı; s:a:k eşlemesi okuma bitince betikle yapılmalı.
- **K-3 Okuyucu ajan tanımsız.** `.claude/agents/` içinde okuyucu rol kartı yok. Depoda çalışan bir ajan KARARLAR'ı (md. 85a "37 Saffât", 5 adet `37:N`), Okuma 1 kayıtlarını, `git log`'u ve `sunum/`u okuyabilir. Körlük "gösterilmeyen" ile değil ancak **erişilemeyen** ile sağlanır. Okuyucu depo dışındaki yalıtılmış bir dizinde yalnız paketle çalışmalı. Rol kartı yeni üye sayılır (Seviye 3). Kuyrukta bu madde yok.
- C-2 **Sûre yapısı.** 182 ayet uzunluğu yalnız 37'de var (tam tarama). Ayrıca açılış ve fâsıla sûreyi ele verir. Bu sınır kabul edilip yazılmalı. Tüm metinde ardışık `B0001…` numarası adresi aritmetikle verir. Numara karıştırılmış opak kimlik olmalı, sıra ayrı verilmeli.
- C-3 **Ortak girdi uyumu şişirir.** Vakıf işaretleri, tanım kalıbı ve uç işareti ön-dolguları ve `k_tetik` iki okuyucuya aynı gider. Ön-dolgulu alanlarda iki ek değer raporlanmalı: "kural ↔ okuyucu" taban κ'sı ve onay / el-ek ayrımı. Anlatı ön-dolgusu gizli, öteki katmanlarınki açık. Taslak bu tutarsızlığı gerekçelendirmiyor.
- C-4 **Kural kitabı.** "Genel kurallar açık" (md. 85e), KARARLAR dosyasının kendisi olamaz. Çıkarılmış ve 37 taramasından geçmiş bir kural özeti olmalı. Kod kitabındaki örnek ve karşı-örnekler için "pilot sûre dışından" şartı betikle denetlenmeli (md. 72'de 37 adresi yok, kontrol edildi).
- C-5 **Hakem ve meal yargıcı kör değil.** Dilbilimci Okuma 1'i gördü (md. 85f hakem, meal 0/1/2 yargısı). Hakem yalnız iki kodu, metni ve kod kitabını görmeli. Hakem kararı ayrı alanda tutulmalı ve uyum, donmuş iki koddan hakemden önce hesaplanmalı (matematikçi D'deki "donup hash'lenmeden uyum yok" şartı taslakta eksik).
- N-1 **Kozmolog ve 37.** Ajanın belleği yok. Risk, Okuma 1'deki ◈K kayıtlarının listeyi biçimlendirmesidir. Öneri: 37'yi görmemiş bir ajan aynı ölçütten listeyi yeniden kursun, diff raporlansın. "Kozmolog okuyucu olmasın" önerisi kartta yok, yöneticinin çıkarımı olarak etiketlenmeli.
- N-2 **Aynı model ailesi.** Pilottaki 20 kullanıcı ayeti ayet düzeyindeki alanlarda n < 30 verir. Matematikçinin kendi kuralına göre insan çapası pilotta bant alamaz. Bu baştan yazılmalı.

## (1) Aktarım
- C-1 **Kuyruk seçenekleri kartla uyuşmuyor:** Q-2(c) kartta "kalıp listesi de yok", kuyrukta "pilottan sonra". Q-4(b) kartta "ayet no görünür, sûre adı gizli", kuyrukta "sûre:ayet". Q-5(c) kartta "yalnız rasm, harekesiz", kuyrukta "iki kol". Q-10(b)/(c) kartta "yalnız ayette el / yalnız sûre sonu", kuyrukta "okuma bitince" (uydurma). Q-15(c), Q-16(c) ve Q-17(c) de farklı. Q-2(b)'den "(Okuma 1 / dış)" düşmüş, oysa md. 84b gerekçesi tam orada.
- C-6 **Çözülmemiş çakışmalar:** Korpus D3 vakıf ve rasm işaretlerini silmeyi öneriyor, Q-5(a) ve taslak §5 ise tersini (taslak eğilimi karar gibi yazıyor). `kaynagi_tanidi` için iki ayrı değer kümesi var. `islev` içindeki `karsit` §7 ile çelişiyor. Dilbilimci B6 uçları "sûre sonunda kenarlardan" çıkarıyor, kriptolog "ayet anında". `islev` için tek etiket mi MASI-α mı belirsiz. Kozmik `uc` kapalı kutup listesi (görünen / görünmeyen…) var, §7 bunu `uc_id` ile örtüyor ama kart bir kutup listesi tanımlıyor.
- N-3 Soyağacında `kayit_id` düşmüş. Girdi SHA'sı kod kitabı ve talimatı kapsamıyor (korpus A). "Seçici raporlama yok" ve "test motive eden ayetleri dışlar" hükümleri aktarılmamış.

## (3) Soyağacı: üreticisi tanımsız alanlar
§8'de olmayan üreticiler: ayet özeti, uç grafı (Kat 3), anlatı ön-dolguları (1P / قَالَ / adlı aktör / md. 72), `rasm_ozel`, kıraat birleştirme, `tanima_dogru`, birim_no eşleme, örneklem çekici, hizalama (H1–H3), `meal_hiza` denetimi, keşif günlüğü SHA zinciri, karşılaştırma yasak ifade taraması. `morph_sha` için gösterilen `metin_taban.py`'de morph işlevi yok. `rasm_kaynakli`, `add_farki` ve `anlam_no` (eşiksiz) belgesiz kalır.
**C-7 NFC:** morph.txt NFC değil. 4776 lemmanın 619'u, 104 602 geçişin 8595'i NFC dışı. Kozmolog listesindeki سَخَّرَ ve سَوَّى ham dizgeyle eşleşmiyor. Tetik, kavram kimliği ve H1 betikleri iki tarafı da NFC'ye çevirmeli. Sentetik test eklenmeli.

## (4) md. 84b
C-8 Dış kuram birincil filtreye giriyor. Kozmik K3 `olcek` sabit sıralaması ("zerre < canlı < … gök") ve "fiziksel evren öğesi" ölçütü dış kuramdır. Belâgat (tıbâk / mukâbele) ve nahiv kalıpları (hasr…) da öyle. Bunlar ya kaldırılmalı ya da `yontem_sinif: dış araç` diye açıkça etiketlenmeli. Kalıp listesinin dışında kalanlar K-DİĞER ve `kacirilan` sıklığıyla izlenmeli. Karşılaştırma dosyasındaki `metin_ici_tanim`, kavram katmanında ikinci bir tanım yeri açıyor; yalnız `kavram_id` göstermeli.

## (5) md. 85i
C-9 Kozmoloğun kendi örneği kaymayı gösteriyor. `klasik_anlam` iki görüş veriyor, ama `benzerlik` "genişletenleriz" okumasını seçiyor ve `guven: T` yazılıyor. Gerekenler: `benzerlik` her klasik görüş için ayrı yazılsın ya da "seçilmeyen görüş" alanı zorunlu olsun. Yasak ifade listesi "vb." açık bırakılmasın, donsun (örtüşür, uyuşur, işaret eder, haber verir, doğrular). Yazılması zorunlu denetim betiği `karsilastirma_denetim.py` şunlara bakmalı: tetikli her ayette satır var mı (`k_tetik` ile birleştirme), `okuma_kaydi_sha` kilitli kayıtla eşleşiyor mu ve tarih kilitten sonra mı, en az iki benzemeyen yan var mı, etiket dizgesi doğru mu, `tur` / `benzerlik` üzerinde toplam alan bir betik depoda var mı (sayım yasağı). `bilim_kaynagi` dış kaynaktır (Seviye 3). `klasik_anlam` tefsir tabanı kuyrukta yok.

## (6) Kuyruk
Seviyeler doğru. md. 85h'ye göre tanım farkları paketlenemez, yani Q-1, Q-2 ve Q-9 tek tek sorulur. **Eksik kartlar:** okuyucu yalıtımı ve rol kartı (3), hakem görünürlüğü (3), `klasik_anlam` ve `bilim_kaynagi` dış kaynak (3), pilot başarı eşikleri, ikinci pilot kuralı ve H1–H3 + bantlar (2, ön-kayıt), `anlam_no` eşiği (2), 20 ayet tohumu (2).
**Önerilen ilk sabah, 3 kart; hepsi girdi betiğini kilitler:**
1. Q-4 + K-2 (adres ve opak kimlik)
2. Q-3 + K-1 (morph görünürlüğü ve izin listesi)
3. Q-5, korpus D3 seçeneği eklenerek

Q-15 ve Q-16 sonraki sabah Seviye 2 paketi olarak sorulur.

## (7) Pilottan önce zorunlu betikler ve denetimleri
- `okuma2_girdi.py`: izin listesi, opak eşleme, manifest. İki kez koşulur, SHA eşit olmalı. Tohumlu sahte sızıntı enjeksiyonu yakalanmalı.
- Şema doğrulayıcı: geçersiz örnekler reddedilmeli.
- Şablon: adres içermemeli.
- Tetikleyiciler (kalıp, uç, 🜂): NFC sentetik test ve sûre 37 dışında el örneklemi.
- Örneklem çekici: tohumdan yeniden üretilmeli.
- Hizalama ve uyum: sentetik veride bilinen κ geri bulunmalı. Donmuş iki kod şartı aranmalı.
- Keşif günlüğü zincir denetçisi.
- `karsilastirma_denetim.py`.
- Yalıtım denemesi: okuyucu ajan depo dosyasına erişmeye çalışınca başarısız olmalı.
Hepsi `PYTHONHASHSEED=0` ile, depoda, SHA'sı kayıtlı olarak tutulur.
