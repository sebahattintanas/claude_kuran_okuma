# Tur 7 sentezi — Okuma 2: dış bağlam kolu ve yeni üyeler (yönetici, Mercek Oturum 25, 2026-12-10)

Kullanıcının sorusu: antropolog, dinler tarihçisi, dünya tarihi, olayların dış kaynaklarla zaman çizelgesi eşleşmesi, İslam tarihi / siyer Okuma 2'ye faydalı olur mu?
Kartlar: `metin_tarihci.md`, `dilbilimci.md`, `matematikci.md`, `kriptolog.md`, `denetci.md` (bu dizin). Bu turda karar yok; kuyruğa Q-53…Q-56.

## Uzlaşı (beş uzman)
1. **Faydalı, ama ayrı kol olarak.** Dış bağlam kör okuyucunun paketine hiç girmez (md. 84b, 85e, 93); satırlar sûre kilidinden SONRA, ayrı dosyada
   (`karsilastirma/dis_baglam.jsonl`, md. 85i / 99a emsali: "karşılaştırma — eşleştirme değil") doldurulur. Ölçüler Evre 4–5'te / sonrasında.
2. **Döngüsellik ana risk.** Siyer, esbâb, nüzul sıraları kısmen Kur'an'dan türemiş. Rivayet düzeyinde bağımlılık sınıfı (metin tarihçi D0–D3; matematikçi D0–D2;
   kriptolog A/B/C — aynı fikir): D0 Kur'an dışı / önce (Bizans-Süryani kronikleri, yazıtlar; kıssalar için Tevrat, Mişna, apokrif), D1 gelenek içi ama ayet anmayan,
   D2 ayet çevresinde kurulmuş anlatı (İbn İshak / İbn Hişâm, Vâkıdî, Taberî), D3 ayetten başlayan derleme (Vâhidî Esbâb, nüzul listeleri). Hüküm yalnız D0 ∪ D1;
   D2 / D3 yalnız betimleme. Üslup ölçütlü sıralar (Nöldeke, Blachère…) `olcut_uslup` bayrağı taşır. Sınıflama iki kör kodlayıcı, κ ≥ 0,80.
3. **Dil riski "sessiz daraltma"** (dilbilimci): siyer bilgisi gönderge / karşılığı daraltır (80:2 ٱلْأَعْمَىٰ, 108:1, 111:1); dış bilgi `gonderge`, `karsilik`, `anlam_no`,
   `kavram_bag` alanlarına ve lemma / kök / morph kararlarına hiç yazılmaz.
4. **Ölçüm tasarımı** (matematikçi): kör eşleştirme (gerçek ayet–olay çiftleri + yem çiftleri; Δ ve AUC; sûre içi etiket karıştırma null'u); kör ↔ bağlamlı ↔ plasebo
   karşılaştırması (~240 ayet, U(K,D) − U(K,P)); ayrı "Aile 5", m ≈ 7, Bonferroni. A tipi olay sayısı küçük (≲ 30) → çoğu betimleme. Kriptolog: sahte kronoloji /
   sahte olay / sahte motif listeleriyle rastgele-anahtar kontrolü; öncelik kıssa metinlerarası (T7-2) > zaman ekseni (T7-1) > siyer olay eşlemesi (T7-3).
5. **Denetim şartları** (denetçi, 10 madde): her dış satırda künye + kaynak dosya SHA + birebir alıntı + `dogrulama` (`bellekten_dogrulanmadi` dahil) + `gelenek` + `bagimsizlik`;
   salt okur `dis_baglam_denetim.py`; sahte künye ile yakalama sınaması; dış kaynak dosyalarını kullanıcı yükler (LLM bellekten tarih / künye uydurma riski — depoda
   `tablolar/nuzul.json` örneği zaten doğrulanmamış); ayrı dış bağlam kanaryası; kolda yazan ajan hakem / kural yazarı olamaz.
6. **Şimdi yapılabilecek tek şey:** şema taslağı §5'e dış bağlam yasak desenleri (Mekkî / Medenî etiketi, nüzul sıra no, olay adı, yıl) ve sızıntı enjeksiyonuna
   12. tür "dış bağlam dizgesi" — dondurmadan önce girmezse sonradan eklemek sapma olur.

## Ayrışma — yeni üye sayısı (Seviye 3)
- Kriptolog, matematikçi, dilbilimci: **1 üye** — karşılaştırmalı dinler / Geç Antik Çağ tarihi (kıssa paralelleri + siyer kaynak eleştirisi); siyer / nüzul kolları
  metin tarihçinin genişlemesi; antropolog yok ya da tek seferlik danışman (kategorileri dış kurama dayanır, md. 84b ile çelişir; sahte-kategori kontrolü zor).
- Metin tarihçi: **2 üye** — `dinler_tarihci` + `tarih_siyer` (dünya tarihi tanıkları dahil); antropoloji içlerinde.
- Denetçi: alan sayısı ≠ üye sayısı; md. 58a emsali (tıp uzmanı eklenmedi); her üye ayrı kart.
- Dünya tarihi için ayrı üye: hiçbiri önermiyor.

## Açık noktalar
- **Kota:** iki dondurulmamış ön-kayıt var (Aile 3 Aşama 1 v4.3.1, Okuma 2 şema 1.1.2). "Açık ön-kayıt" tanımı kayıtta yok → kol için yeni ön-kayıt bunlardan biri donmadan açılamayabilir (denetçi). Ayrı soru olarak sorulmalı.
- 30:2–4 (غَلَبَتِ / سَيُغْلَبُونَ okuyuşu) tarih eşlemesi kıraat bayrağından önce yapılmamalı (dilbilimci, metin tarihçi; okuyuş bilgisi bellekten, doğrulanmadı).
- Yan gözlemler: `tablolar/calisma_meali.json` yalnız 90 ayet; 108:1 "Kevser'i" özel ada çeviri (gloss sorusu, dilbilimci).
- Uzmanların künye / ölüm tarihi bilgileri bellekten, "doğrulanmadı".

## Kuyruğa giden kartlar
Q-53 kolun açılması ve zamanı (S3) · Q-54 şema yasak desenleri (S2, şema dondurmadan önce) · Q-55 yeni üye sayısı (S3) · Q-56 döngüsellik kuralı (S2).
