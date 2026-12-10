# Gölge karşılaştırması — md. 131 uygulaması: değişiklik eşlemesi (matematikçi, Mercek Oturum 25 gece, 2026-12-11)

Kaynak: KARARLAR md. 131 (kullanıcı: "(c) 51 + fark kümesi 30"); denetim `notlar/denetim_okuma_sonu/rapor_golge_kart.md` (KALIR).
Değişen: `notlar/okuma2/GOLGE_KARSILASTIRMA_TASLAK.md` sürüm 1 (0df88b04…) → sürüm 2; `notlar/ONKAYIT_okuma2_sema_taslak.md` 1.1.2 (f91bb470…) → 1.1.3.
Yeni: `betikler/okuma2/golge_fark30.py`, `tablolar/okuma2/golge_fark30.json`. Kur'an üzerinde ölçüm yok (yalnız küme işlemi). Şema maddesi (taslak §8 = şema §6) iki dosyada bayt bayt aynı (Python `in` sınaması).

## Seçenek (c) ve fark kümesi
| Ne | Nerede | Nasıl |
|---|---|---|
| 51 birincil, 30 ikincil kol | taslak §1, §4 "İkincil kol", §5 Karar; şema §6 madde "Girdiler", "İkincil kol" | ikincil kol: G-1, G-2, G-3, G-5 `fark30` satırı; G-7/G-8 uygulanmaz; ayrı tablo, toplanmaz |
| 30'un listesi | taslak §5 tablo (30 lemma, NFC, sınıf, seçilme) | `golge_fark30.json`'dan; sıra dosyayla aynı |
| SHA'lı JSON | `golge_fark30.py` 51fa9a3f… → `golge_fark30.json` d4ec5f29… | girdi tam SHA: diff 073dc524…, liste 9bc96018…, envanter 9c79c3ac…; sınama 10/10; iki koşu aynı SHA |
| Neden şimdi türetildi | taslak §5 "Türetim" | denetlenebilirlik, sayım betiğinden ayrılması, girdilerin zaten donmuş olması, md. 130 emsali |
| `cogunluk_ek` → `fark30` | taslak §3.7, §4 G-5; madde | yalnız ad |

## B maddeleri
| Madde | Nerede | Nasıl |
|---|---|---|
| B-1 eğilim satırı | taslak §9 | kart sorulup kapandığı için kayıt olarak; eski kart taslağı kaldırıldı (git'te) |
| B-2 mealler | taslak §9 örnekler | Okuma 1 meali (`okuma_metni.json`), Arapça korpustan NFC, "…" ile |
| B-3 "kesişim / tam bu kapsam" | taslak §5 "İçerik" | birleşim ifadesi; ≈13 / 6 / 9 / 2 denetçi kaba ayrımı olarak |
| B-4 beyan, açık ön-kayıt, kota | taslak üst beyan, §6-5; madde "Zaman ve kota" | ne zaman ne belirlendi; yeni ön-kayıt açılmaz; kotaya girmez (md. 131) |
| B-5 tetikli ayet | taslak §2, §3.2; madde "Tetikli ayet" | 26 🜂 lemmasından ≥ 1; kalıp / uç sayılmaz; betik kendi kurar, tetikleyici 🜂 çıktısıyla eşit değilse durur |
| B-6 eşleşme alanı | taslak §3.1; madde "Gölge geçişi" | `lemma` (NFC); `envanter_anahtari` kullanılmaz (gölge 4 + fark 1 = صَيِّب) |
| B-7 bedel + (d) | taslak §5 Karar | seçilmeyen (a)(b)(d) ve (c) bedeli kayıtlı |
| satır 105 ساعَة | taslak §7-1 | ساعَة çıkarıldı (KZ2 A4 tetik); yerine غَد; düzeltme notu |

## Denetim §5 ve Ek 2
| Madde | Nerede | Nasıl |
|---|---|---|
| `LEM` NFC = `lemma` alanı | madde "Gölge geçişi" | Ek 2 metni + fark kümesi cümlesi |
| "tetik çıktısına göre" → 26 🜂 | madde "Tetikli ayet" | Ek 2 metni + çapraz denetim |
| alan adları (`kaynak: "Q-26 ajan t1"`, `sinif_ajan_t1`, `secilme_sayisi` / `secilme_payda`) | madde "Girdiler"; taslak §2 | birebir dosyadaki adlar |
| `kacirilan` kaynağı cümlesi (§10-1) | madde "Girdiler"; taslak §1, §3.3, §10-1 | "yalnız pilot okuyucu A ve B kayıtları; sınama ajanının yanıtları girmez" |
| K-kaydı sayısı cümlesi (O-1) | madde "K-kaydı"; taslak §3.3, §4 G-3 | Ek 2 metni aynen; şema dondurma işi |
| (a)/(b) için ayrı metin (§5-1) | — | (c) seçildiği için gereksiz; tek metin |
| "Ne kanıtlamaz" kartla aynı | madde son paragraf; taslak §7 | kartın cümleleri + "nasıl davrandığını" |
| İşlemsel ek (§5-4) | madde "K-kaydı kategorisi", G-4, G-9, "Katman"; "Zaman ve kota" | **ikisi birden:** öncelik sırası, G-4 tam liste, G-9 "boş" tanımı, katman fark listesi maddeye alındı; taslak dosya şemayla birlikte SHA ile donar, çelişkide madde geçerli |
| Betik denetim satırı | şema §8 `golge_karsilastirma.py` satırı; taslak §8 altı | NFC-dışı 5 lemma eşleşir; kalıp / uç tetikli, 🜂 tetiksiz ayet erişilebilir |

## O önerileri
| Öneri | Uygulandı mı | Nerede |
|---|---|---|
| O-1 kardinalite | evet, bağımlılık olarak | madde "K-kaydı"; taslak §3.3, §10-2 (alt alan adlarıyla birlikte şema dondurma işi) |
| O-2 "anlam dışı" tetikli erişilemez | **evet, işaretli** (G-2b) | madde "Ek betimsel satır"; taslak §4 G-2b, §10-5. md. 131 kartının kısa listesinde yoktu; şema dondurma kartında kullanıcıya gösterilmeli, istenirse silinir |
| O-3 kategori katmanı | evet | madde "Katman" (ham); taslak §3.4 |
| O-4 ifadeler | evet | taslak §1 ("gölge geçişi içeriyor"), §4 G-6 ("K-kayıtlarında"), madde "Ne kanıtlamaz" |

## Şema 1.1.3
§6: madde `kacirilan` duyarlılığı maddesinden sonra · §8: `golge_fark30.py` (koştu) ve `golge_karsilastirma.py` (DONMADI, pilot kilidinden sonra bir kez) satırları · §9: 1.1.3 satırı · durum satırı.
Değişmeyen: §0–§5, §7, §10–§12 (diff ile görülebilir; yalnız eklemeler + durum satırı).
