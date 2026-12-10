> **DURUM (2026-12-10, md. 129): KAPANDI — kapı düştü (koşul 4, 5, 8; K6 kol kapısı). Bu ön-kayıt DONDURULMADI; Kur'an üzerinde T3 bu tasarımla koşulmaz; güç ölçümü yapılmaz. Sonuç: `ciktilar/aile3/t3_kapi_onkayit.json`, okuma `notlar/ekip_masasi/aile3_asama1/matematikci_kapi_sonuc.md`, denetim `rapor_aile3_kapi_sonuc.md`.**

# Ön-kayıt — Aile 3 Aşama 1: T3 (Kasiski / periyot) testi, rasm-2 harf akışı, iki null (öz-vekil Markov-2 ∩ sûre içi sözcük karıştırma vekili)

## Sürüm 4.3.1 (2026-12-09, yönetici, Mercek Oturum 25; yalnız belge — kapı dosyası değişmedi, 46f666cf…)
Denetim `rapor_aile3_kapi_2.md` Z-1 (sanal ortam depo dışına: `$HOME\kapi-venv`), Z-3 (md. 123 liste ölçütü açıklaması), Z-5 / ön şart 15 (md. 124 aynı platform), Z-7 (kanca sınırı cümlesi) işlendi; `requirements_kapi.txt` yorumu güncellendi.

## Değişiklik günlüğü — sürüm 4.2 (c4a81e17, SHA256 7b89fd54…) → sürüm 4.3 (2026-12-09, kriptolog, Mercek Oturum 25)

Girdiler: KARARLAR **md. 120, 121, 122, 123** · denetçi `notlar/ekip_masasi/aile3_asama1/rapor_aile3_kapi_1.md` (KALIR; Y-1…Y-14; ölçüm mantığı — K6, `kosul_karari`, U-3, U-5,
U-6, sürdürme — GEÇER) · temsilci notu `temsilci_seviye_25.md` (kanca modül düzeyinde bulgusu) · depoya eklenen `.gitattributes` (`* -text`, Y-6). **Kur'an verisi üzerinde hiçbir
ölçüm yapılmadı;** `veri/` açılmadı, `metin_taban` çağrılmadı; tam `--kapi` / `--guc` başlatılmadı (`AILE3_A1_*_ONAYI` kurulmadı). KARARLAR'a yazılmadı.
**Kapı dosyası kapı-1 → kapı-2:** `betikler/aile3_t3_kapi.py` SHA256 `68e5f4e509cbdb36e3f0ff154120fbc4e9ae0b083eef4179d37833e60d83c650` → **`46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4`**
(`KAPI_SURUM = "kapi-2"`). Yeni dosya `requirements_kapi.txt` (numpy==2.5.3, scipy==1.18.1). `betikler/aile3_t3.py` **değişmedi** (sürüm 3.2, 63a2b1d4…).
**Sadakat:** kapı-2 Linux'ta kapı-1 ile bayt eşit sonuç verir — denetçinin iki referans parmak izi (`kosullar` 95d78820…7f7b; güç `tablo` c59e30a8…6e28) kapı-2 ile 1 işçi ve
2 spawn işçisiyle yeniden üretildi, **dördü de eşit** (§16.2 sürüm 4.3). Ölçüm mantığına dokunulmadı; tek ölçüm satırı değişikliği md. 123 (kapıda doğmayan durum).

**Bölüm 1 — md. 120–123'ün işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 120 (Kart 18, kapı koşusunun ortamı; Seviye 3) | "(b) Doğrudan Windows" | Kapı-2 Windows'a uyarlandı: paralel çalışma **her platformda `spawn`** (Linux'ta sınanan yol Windows'takiyle aynı); körlük kancası platformdan bağımsız (realpath + `os.path.normcase` + `os.sep`; ntpath birim sınaması); dizin fsync'i yalnız POSIX'te; `newline="\n"`; `os.replace` için Windows kilit yeniden denemesi; öz-sınama Windows'ta koşabilir (taskkill /F /T; UTF-8 alt süreç); konsol UTF-8. Ortam sürümleri **değişmedi** (3.13.18 / 2.5.3 / 1.18.1, katı); kapı için `requirements_kapi.txt` ve ayrı `$HOME\kapi-venv` (depo dışı). Platform bilgisi yapılandırmaya yazılır (Y-8). Aynı platform şartı ayrıca sorulacak (ön şart 15, yeni). | "(a) WSL2" · "(c) sürüm denetimi gevşesin (3.13.x)" | §3.3, §12, §13, §17 |
| md. 121 (Kart 19, üç ölçüm ayrıntısı; Seviye 2, toplu) | "(a) Üçü yazıldığı gibi onay" | U-4, U-6 ve S3 / S4 doğrulama satırlarının V-1 hükmü onaylı; metinlerdeki "denetçi ve matematikçi görmedi" notları güncellendi (denetçi U-4 / U-6 GEÇER). Kod değişmedi. | "(b) madde madde" · "(c) S3/S4 çıkarılsın (12 hücre)" | §8.3, §9.2 K6 (v) |
| md. 122 (Kart 20, Kur'an kipinin çekirdeği; Seviye 2) | "(a) Aynı parça (içe aktar)" | `aile3_t3.py` sürüm 4 çekirdeği kapı dosyasından **içe aktarır**. Kapı-2'de kanca, OMP değişkenleri ve bayt kodu ayarı yalnız doğrudan koşuda (`__main__`) ve onun spawn işçisinde (`__mp_main__`) kurulur; içe aktarma yan etkisizdir (öz-sınama 12c alt süreçte gösterir). Kapı dosyası Kur'an koşusunun da bağımlılığıdır. | "(b) kanıtlanmış ikiz kopya" · "(c) üçüncü ortak dosya" | §3.3, §13 madde 1a |
| md. 123 (Kart 21, K6'da üç harfli ilk ayet; Seviye 2) | "(a) Gözlenen hâliyle kalsın" | §9.2 K6 (v) yazıldı. Kur'an kipi md. 122 ile `k6_markov_vekil`'i kapı dosyasından alacağından ve kapı-1 bu durumda `NotImplementedError` ile **duruyordu** (kural genel olarak doğru davranmıyordu), kural kapı-2'ye de yazıldı: ayet sabit kümeye girer, çekiliş yapılmaz (öz-sınama 6b). D3v'de doğmaz (her ayet ≥ 8 harf) → kapı / güç akışı değişmez (parmak izleri eşit). Etkilenen sûre listesi (yalnız harf sayısıyla) Kur'an kipi işidir. | "(b) ikinci ayetle tek parça" · "(c) önce kural önerisi" | §9.2 K6 (v) |

**Bölüm 2 — denetçi rapor KAPI-1 bulgularının işlenmesi (kapı-2; satır numaraları kapı-2 dosyasında):**
| Bulgu | Ne yapıldı | Yer |
|---|---|---|
| Y-1 (engelleyici) | Tam kip ara kayıt dizinleri (`ciktilar/aile3/ara/t3_kapi`, `…/t3_guc`, `ciktilar/aile3/kapi_duman`) izinli dizin listesine (`IZINLI_DIZINLER`). Öz-sınama **12b**: (i) süreç içinde gerçek tam kip yollarındaki 25 dizin / dosya kancadan geçer, 7 komşu yol geçmez; (ii) depo dışında kurulan bir **depo kopyasında** (tuzak `veri/kuran_veri.json`, `notlar/YAPILACAKLAR.md` … — Kur'an verisi değil) betik `--yol-sinama` ile tam kip yollarına gerçekten yazar, aynı komutla sürdürür (bayt eşit), güçte 2 spawn işçisi kullanır. | §3.3, §16.2 |
| Y-2 | `K` realpath; `_rel_genel` normcase + `os.sep`; izin kümeleri ve modül listeleri normcase'li; çözülemeyen yol **reddedilir** (fail-closed). Her kipte koşu başında ve her spawn işçisinde **canlılık sınaması**: veri/ yolu yalnız kanca fonksiyonuna verilir; izinli olmayan `notlar/YAPILACAKLAR.md` `open`, `io.open_code`, `os.open` ile, depo kökü `os.open` ile, POSIX'te dir_fd ile açılmaya çalışılır → hepsinde kancadan PermissionError beklenir, yoksa DURUR. ntpath birim sınaması (15 Windows yolu; kapı-1 mantığı 8 yasak yolu kaçırırdı). | §3.3 |
| Y-3 | Dizin fsync'i yalnız POSIX; `newline="\n"`, UTF-8; `os.replace` WinError 5 / 32'de 5 × 0,5 sn yeniden deneme. | §12 |
| Y-4 | `spawn` her platformda; işçi başlangıcı kancanın canlılığını sınar (ana süreçte kanca kuruluysa); prctl yalnız Linux'ta; işçide durma SystemExit değil RuntimeError (görev hatasında havuz takılmaz; işçi önyükleme hatasında takılabilir — denetim KAPI-2 Z-4, kılavuzda 30 dk uyarısı). Öz-sınama 13 paralel = seri spawn ile. | §12 |
| Y-5 | md. 120 ile kapandı (sürümler değişmez; `requirements_kapi.txt`). | §12 |
| Y-6 | Depoya `.gitattributes` (`* -text`) eklendi (yönetici); kapı tarafında ek iş yok — Windows kılavuzunda SHA denetim adımı (§12). | §12 |
| Y-7 | Öz-sınama Windows'ta: süreç ağacı POSIX'te killpg / SIGKILL, Windows'ta `taskkill /F /T` (başarısızsa `Popen.kill()`), `CREATE_NEW_PROCESS_GROUP`; alt süreç ortamında `PYTHONUTF8=1`, çıktı `decode("utf-8", "replace")`. Geçici dizin `shutil.rmtree` yerine mutlak yollarla silinir (rmtree'nin dir_fd + göreli adları kancaya takılıp `ignore_errors` ile artık bırakıyordu — kapı-1'de görüldü). | §16.2 |
| Y-8 | `ortam` alanına `platform` (`platform.system()`) ve `makine` (`platform.machine()`); yapılandırma SHA'sına girer (platform değişirse sürdürme durur). `kosullar` / `tablo` parmak izleri yapılandırmayı içermez → çapraz platform karşılaştırması etkilenmez. | §12 |
| Y-9 | Göreli yolda '..' reddi; göreli yol depo kökü, ataları ve izinli dizinler üzerinden de çözülür (var olan bir depo dosyasına düşerse ret); depo kök dizini açılamaz. Kalan sınırlar §3.3'te bir cümleyle. | §3.3 |
| Y-10 | Bağımlılık SHA'ları koşu sonunda, birleştirmeden önce yeniden denetlenir. | §13 madde 2b |
| Y-11 | `__main__` başında stdout / stderr `reconfigure(encoding="utf-8", errors="replace")`; PowerShell komutları §12 / §13'te. | §12, §13 |
| Y-12 | Yalnız metin (işletim notu): §12. | §12 |
| Y-13, Y-14 | Bilgi; kod değişmedi (Y-13 güç kipinin kapı kararına bakmaması: §8.2'ye göre kapı düşerse kullanıcıya dönülür, güç zaten ayrı onayla). | — |

**Bölüm 3 — metin:** §0, §3.1 (kapı-2 SHA), §3.3 (kanca yeri, içe aktarma, körlük sınırları), §9.2 K6 (v) (md. 121 notu, md. 123 cümlesi), §11.1 madde 21, §11.3 sürüm 4.3,
§12 (fork → spawn, Windows, platform kaydı, `requirements_kapi.txt`), §13 madde 1a / 2 / 2b / 3 (kapı-2 SHA, PowerShell komutları), §16.1, §16.2, §17 ön şartlar (3, 6, 7; 15 yeni).

---

## Değişiklik günlüğü — sürüm 4.1 (96544099) → sürüm 4.2 (2026-12-09, kriptolog, Mercek Oturum 24)

Girdiler: KARARLAR **md. 117, 118, 119** (36f3c2e8) · denetçi `notlar/denetim_okuma_sonu/rapor_aile3_k7_1.md` (Z-4) · kriptolog betik planı
(`notlar/ekip_masasi/aile3_asama1/kriptolog_surum4_betik_plani.md`). **Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı;** `metin_taban` çağrılmadı, `veri/` açılmadı;
`tablolar/aile3_k7_liste.json` açılmadı (dilbilimci hazırlıyor; yalnız dosya adı görüldü). **Kapı, güç ya da T3 ölçüm koşusu yapılmadı;** Kur'an kipi yazılmadı, çalıştırılmadı.
KARARLAR'a yazılmadı. `betikler/aile3_t3.py` **değişmedi** (sürüm 3.2, SHA256 `63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22`; `sha256sum` ile yeniden
hesaplandı, eşit). **Yeni dosya:** `betikler/aile3_t3_kapi.py` (kapı-1, SHA256 `68e5f4e509cbdb36e3f0ff154120fbc4e9ae0b083eef4179d37833e60d83c650`) — dondurma ön şartı 3'ün (a), (b) ve kapıya
ait (e) kısmı (md. 119); **denetlenmedi**; yalnız sentetik öz-sınama ve duman koşuları yapıldı (kök 96; §16.2).

**Bölüm 1 — md. 117–119'un işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 117 (Kart 15, K7 ölçüt metninin harf-i cer okuması) | "(b) Geniş okuma — 68 ayet" | §9.2 K7: zamir ekli harf-i cer (ör. عَلَيْهَا) de bağımlı kelime sayılır; md. 116 ölçütü yalnız bu noktada netleşti, ölçüt (b) aynen; liste 68 ayet (taslağa göre fark yalnız 9:60; dilbilimci betiği düzeltir, Z-1 ثم sabiti dahil; denetçi yeniden sınar). Bilinen sınır vakaları (4:75, 3:190, 66:4, 24:26, 6:99, 6:141, 9:70) listeyi değiştirmez; donmuş üst bilgide yazılır. Ön şart 5 KISMEN (liste donmadı). | "(a) dar okuma — zamir ekli harf-i cer diziyi keser, 67 ayet" | §0, §3.1, §9.2, §14, §15, §17 |
| md. 118 (Kart 16, uzun koşunun kesintisi) | "(a) Kaldığı yerden sürsün" | §13 madde 2a (yeni): kesilen kapı / güç koşusu aynı tohumla, ara kayıttan, kaldığı yerden sürer; birim = tamamlanan tekrar birimi; atomik yazma; yapılandırma SHA'sı ya da birimin tohumları eşleşmezse durur; son çıktı yalnız ara kayıtlardan kurulur → sürdürülen sonuç kesintisizle bayt eşit (sentetik öz-sınama 13 ile kanıtlandı, §16.2). V-7'nin "yeni tohumla yeniden koşma yok" kuralı aynen. Gerçek koşuya uygulanması dondurma kartında sorulur (ön şart 14, yeni). | "(b) aynı tohumla baştan koşulur" | §8.2, §8.3, §13, §14, §17 |
| md. 119 (Kart 17, kapı koşusunun sırası; Seviye 3) | "(a) Erken başlasın" | §3.3 (yeni): betik iki dosya — kapı / güç / sentetik (`aile3_t3_kapi.py`) ve Kur'an kipi (`aile3_t3.py` sürüm 4). §13 madde 2b (yeni): kapı dosyası ve okuduğu / içe aktardığı her dosyanın SHA'sı kapı çıktısına yazılır; biri sonradan değişirse kapı koşusu geçersizdir. Kapı denetimden sonra, Kur'an kipi yazılırken koşturulabilir; sıra §0 ve §17'de güncellendi. | "(b) bütün betik (Kur'an kipi dahil) yazılıp denetlendikten sonra" | §0, §3.1, §3.3, §8.2, §12, §13, §17 |

**Bölüm 2 — denetçi rapor K7-1:** **Z-4** uygulandı: §9.2 K7 donmuş dosyayı (`tablolar/aile3_k7_liste.json`) ve okunan tek alanı (`liste[*].ayet`) adlandırır; SHA yer tutucusu
"dilbilimci dondurunca parmak izine" (§3.1 tablosunda da). Z-1…Z-3 dilbilimcinin işidir (bu sürümde yapılmadı).

**Bölüm 3 — kapı dosyasının ön-kayda yansıyan uygulama tanımları (kriptolog; sonuç görülmeden; matematikçi ve denetçi görmedi — kapı koşusundan önce denetime):**
| No | Ne yapıldı | Yer |
|---|---|---|
| U-1 | T3 çekirdeği ve kapı üreteçleri kapı dosyasına **taşındı** (içe aktarılmadı); gerekçe ve bağımlılık listesi | §3.3 |
| U-2 | V-8 (b) Δz_P vektörünün serileştirmesi ve SHA'sı (`2c7a3aee…`) yazıldı (yer tutucu dolduruldu) | §8.2 V-8 (b) |
| U-3 | Kapı metinlerinin üretimi tek tanımla (D1 / D2 parça boyları; D3 / D3b / D3c M1 kodu; het; uyum durumu her tekrar başında boş) | §8.2 |
| U-4 | K6 Markov tarafının çekiliş düzeni: "vekil vekil" parti içi vektörleştirilmiş adım düzeni olarak tanımlandı (dağılım aynı, akış farklı); ilk ayet istisnası Kur'an kipine bırakıldı | §9.2 K6 (v) |
| U-5 | (ii) ve (iii)'teki "koşulabilen tekrar" = iki null'u da koşulan tekrar (kesişim kararı None olmayan) | §8.2 |
| U-6 | Güç: D3 metni tek akış; parça boyu çekilişi tekrar başına bir kez, hücrede uzunluğa ölçeklenir; 14 hücre (12 + S3 / S4 doğrulama satırı) | §8.3 |
| U-7 | Duman kökü 96 (kapı ve güç tohumlarıyla çakışmaz) | §6.2 |
| U-8 | Kapı ve güç süresi duman ölçümüyle (2 çekirdek) yeniden kestirildi | §8.2, §8.3 |

**Bölüm 4 — §0, §11.3, §12, §13, §14, §15, §16, §17:** durum, karar listesi, körlük beyanı, sürüm geçmişi, Tur 6 kayıt satırları ve dondurma ön şartları güncellendi (1 TAMAM;
2 KISMEN; 3 KISMEN; 4 TAMAM; 5 KISMEN; 6–10 AÇIK; 11 KISMEN; 12–13 AÇIK; 14 AÇIK, yeni).

---


## Değişiklik günlüğü — sürüm 4 (9f3cbe78) → sürüm 4.1 (2026-12-08, kriptolog, Mercek Oturum 24)

Girdiler: KARARLAR **md. 114, 115, 116** (a96cee08) · matematikçi `notlar/ekip_masasi/aile3_asama1/matematikci_7.md` (kart 7; sürüm 3.5 incelemesi; bağlayıcı B1–B7, öneri 1–8) ·
dilbilimci `notlar/ekip_masasi/aile3_asama1/dilbilimci_k7_1.md` (yalnız ölçüt tanımı). **Bu tur yalnız metindir.** Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı;
`metin_taban` çağrılmadı, `veri/` açılmadı; K7 taslak listesinden yalnız anahtar adları ve `liste` uzunluğu okundu (§11.3 madde 39). **Kapı, güç ya da T3 ölçüm koşusu yapılmadı;**
Kur'an kipi çalıştırılmadı. KARARLAR'a yazılmadı. **Betik değişmedi** (sürüm 3.2, SHA256 `63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22`; `sha256sum` ile
yeniden hesaplandı, eşit; sentetik öz-sınama `--oz-sinama` rc 0). md. 113'ün onayladığı hiçbir tanım değiştirilmedi; B1–B7 onaylanan V paketinin uygulama ayrıntılarıdır.

**Bölüm 1 — md. 114–116'nın işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 114 (ek bilgi sorusu; karar kartı değil) | "Hatırlamıyorum" | §11.1 madde 9 **"belirsiz"** olarak güncellendi (Mod C'de harf / sesli–sessiz dizisi üzerinde periyot hesabı yapılıp yapılmadığı bilinmiyor); §11 etiket satırına not; körlük etiketinin dondurma kartında nasıl yazılacağı sorusu ön şart 11'e not edildi (ön şart 11 KISMEN). Sondaki "Ek bilgi sorusu" paragrafı çıkarıldı (yanıtlandı). | — | §11, §11.1, §17 |
| md. 115 (Kart 13, K5 girdisi) | "(a) İlk geçiş kalsın" | §9.2 K5 tanımı bağlayıcı: `nakarat_katmani.json` · `nakarat3` · `rol_ilk == "tekrar"` çıkar, ilk geçiş kalır. Kriptolog öneri metni (sürüm 4 §17 sonu, git 9f3cbe78) çıkarıldı; kayıt satırı §17 Tur 5'te. Ön şart 4 **TAMAM**. | "(b) `rol_ilk` ∈ {`temsilci`, `tekrar`} (ilk geçiş dahil)" | §0, §3.1, §9.2, §14, §15, §17 |
| md. 116 (Kart 14, K7 ölçütü) | "(b) Orta — 67 ayet" | §9.2 K7'ye ölçüt (b), dilbilimci betiği `aile3_k7_liste.py` (00f83fe9…) ve taslak `aile3_k7_liste_TASLAK.json` (`liste`, 67 ayet; fc097bb3…) yazıldı; liste denetçi incelemesinden sonra dilbilimcice dondurulur, donmuş listenin SHA'sı parmak izine girer. Ön şart 5 **KISMEN** (ölçüt karara bağlandı, liste donmadı). | "(a) dar — yalnız و, ≥ 5 öğe, 24 ayet", "(c) geniş — (b) + yemin dizileri, 113 ayet" | §0, §3.1, §9.2, §14, §15, §17 |

**Bölüm 2 — matematikçi kart 7, bağlayıcı B1–B7 (tek tanım; kapı koşusundan önce):**
| No | Ne yapıldı | Yer |
|---|---|---|
| B1 | Ölçüt (ii): yazılı eşik 0,468 bağlayıcı; tam sayı biçimi **5 · Σ(r_∩ + 1) ≥ 234 · n**, n = koşulabilen tekrar sayısı, eşik n'e göre yeniden hesaplanmaz, kayan nokta karşılaştırması yok | §8.2 (ii) |
| B2 | Ölçüt (iii): yazılı 0,179, n < 500'de değişmez; m_P^X = §5.1 simetrik z'nin koşulabilen tekrar ortalaması | §8.2 (iii) |
| B3 | V-8 Δz_P kaynağı üst düzey `z_ort_P2..25` (`d3.json` 625e5d58…, `d3b.json` 4a3b2ce9…); korelasyon işaretli Pearson, 24 P, **p değeri yok**; ölçek / sıkışma notu | §3.1, §8.2 V-8 (b) |
| B4 | İki ayrı Clopper–Pearson: V-1 tek yönlü %95 alt sınır (n = 200; koşulamayan güç tekrarı başarı sayılmaz); V-8 iki yönlü %95 aralık (n = 500) | §8.1, §8.2 V-8 (a) |
| B5 | Tohum bileşenleri Python `int`, 1 ≤ bileşen < 2³²; tekillik tam demet üzerinden; ρ·1000 + 1 `round` ile; lognormal (ve öteki skaler) çekilişler tek tek; 250'lik parti kuralı kodda sabit | §6.2, §8.2 D3v (2)(b) |
| B6 | Kesimli kollarda havuzlama: tam sayı toplamları, kesimler arası üçlü yok, payda eşitliği assert'i, Σ(n_k − d)⁺ = 0 → koşulamadı, k sayımı çıkarmadan sonra | §9.2 ortak kural 8 |
| B7 | Örtük tek null boyutu formülü 1 − Π_P [Φ(c − m_P) − Φ(−c − m_P)], c = **3,0708**; varsayımlar yazıldı | §8.2 V-8 (c) |

**Bölüm 3 — matematikçi kart 7 önerileri:**
| No | Ne yapıldı | Yer |
|---|---|---|
| Öneri 1 | D3v: "parça ≥ 101 harftir, boşluksuz" → "…boşluksuz, sonek eklenmeden önce" | §8.2 D3v (2)(b) |
| Öneri 2 | D3v: ayet sınırları token indisiyle tutulur; sonek ekleme sınırları kaydırmaz; K6 null'larının ayet boyu n_v sonek eklenmiş boydur | §8.2 D3v (2)(d) |
| Öneri 3 | Şansla düşme yüzdeleri "en çok ≈" diye yazıldı (üst sınır) | §8.2 (K6 kol kapısı, şansla düşme) |
| Öneri 4 | (= denetçi Ö-20) sürüm 4'te işlenmişti; ek iş yok | §6.3 |
| Öneri 5 | %8,4 ile ana kapının %7,5'i birlikte yazıldı; tasarımı durduran yalnız ana kapıdır (md. 113'ün kayıt metni değişmedi; açıklama karar sonrası kayıt satırında) | §8.2, §17 Kart 9 |
| Öneri 6 | Kart 9 kayıt satırına "V-3 → AÇIK-9 / Kart 5 (md. 107)" | §17 Kart 9 |
| Öneri 7 | (= denetçi Ö-21) sürüm 4'te işlenmişti; durum notu güncellendi | §17 Kart 9 |
| Öneri 8 | Öz-sınama ekleri (B1 sınır penceresi; yapay tohum çakışması) betik planına yazıldı; ön-kayıtta §6.2 ve §8.2'de gönderme | §6.2, §8.2, betik planı |
| S7-1 betik tuzağı | Lognormal skaler çekiliş; "boy çekilişi sayısı = ayet sayısı" öz-sınama assert'i | §8.2 D3v (2)(b), §6.2 |
| Usul notu | md. 113'teki "matematikçi (a)" kart 6'daki görüştür; kart 7 sonrası değişmedi | §17 Kart 9 |

**Bölüm 4 — §0, §13, §14, §15, §16, §17:** durum, karar listesi, sürüm geçmişi ve dondurma ön şartları güncellendi (1 TAMAM; 2 KISMEN; 3 AÇIK; 4 TAMAM; 5 KISMEN; 6–10 AÇIK;
11 KISMEN; 12–13 AÇIK). Betik iş planı `notlar/ekip_masasi/aile3_asama1/kriptolog_surum4_betik_plani.md` B1–B7 ve K5 / K7 girdileriyle güncellendi (kod yok).

---


## Değişiklik günlüğü — sürüm 3.5 (3c4b944e) → sürüm 4 (2026-12-08, kriptolog, Mercek Oturum 24)

Girdiler: KARARLAR **md. 113** (62dc0b6a; Kart 9, kullanıcı: "(a) Toplu onay") · denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_7.md` (GEÇER dar; Z-6 kapandı;
Ö-20…Ö-22; Z-3 devreden) · K5 önerisi için KARARLAR md. 25 / 28b ve `tablolar/nakarat_katmani.json` yapısı. (Sürüm 3.5'in metni e6cf17ff'tedir; 3c4b944e o metni değiştirmeden
taşıyan oturum kapanışı commit'idir.) **Bu tur yalnız metindir.** Bu sürümde Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı; `metin_taban` çağrılmadı, `veri/` açılmadı;
`nakarat_katmani.json`'dan yalnız anahtar / alan adları ve rol değer kümesi okundu (§11.3 madde 36). **Kapı, güç ya da T3 ölçüm koşusu yapılmadı.** Kur'an kipi çalıştırılmadı.
KARARLAR'a yazılmadı. **Betik değişmedi** (sürüm 3.2, SHA256 `63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22`; `sha256sum` ile yeniden hesaplandı, eşit;
`betikler/` için `git diff` boş; sentetik öz-sınama `--oz-sinama` rc 0).

**Bölüm 1 — md. 113'ün işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 113 (V paketi, Kart 9) | "(a) Toplu onay" | V-1, V-2, V-4…V-8 (V-8'in örtük tek null boyutu eki dahil) onaylandı; tanımlar §6–§8'de yazıldığı gibi bağlayıcı. "V-6 ile onaya", "V-8 onaylanırsa", "Kart 9 onaylanırsa" ifadeleri "md. 113 ile onaylandı" oldu. **Açık nokta kalmadı** (§0, §15). Kart 9 metni çıkarıldı (sürüm 3.5 §17'de, git e6cf17ff); kayıt satırı Kart 8 / 12 biçiminde §17'de (matematikçi kart 6, denetçi rapor 6 ve rapor 7 satırları aynen). | "(b) madde madde", "(c) sürüm 4 betiği ve denetiminden sonra" seçilmedi (md. 113) | §0, §6.3, §8.2, §13, §14, §15, §16.1, §17 |

**Bölüm 2 — denetçi rapor 7:**
| No | Ne yapıldı | Yer |
|---|---|---|
| Ö-20 | "(iii) büyük olasılıkla düşer" / "(iii) düşer" → "(iii) büyük olasılıkla aşılır" (md. 112b sonrası (iii) kapıyı düşürmez) | §6.3 |
| Ö-21 | Kart 9 denetçi notundaki "Sürüm 3.5'i denetçi ve matematikçi henüz görmedi" eskidi: denetçi rapor 7'de gördü (GEÇER); matematikçinin sürüm 3.5 incelemesi (kart 7, `matematikci_7.md`) bu sürüm yazılırken çalışma alanında belirdi (commit edilmemiş; bu turun girdisi değildi) → **bu sürümde işlenmedi**; bağlayıcı B1–B7 sürüm 4.1'e | §17 (Kart 9 durum notu), ön şart 2 |
| Ö-22 | D3v: "parça ≥ 101 harftir" → "parça ≥ 101 harftir, **boşluksuz**" (R ile aynı sayım) | §8.2 D3v (2)(b) |
| Z-3 | Yapılmadı (yöneticinin işi); dondurma ön şartı 9 | §17 |

**Bölüm 3 — dondurma ön şartı 4 (K5 girdisi):** `nakarat_katmani.json` için kriptolog önerisi yazıldı: (a) `nakarat3` · `rol_ilk == "tekrar"` (md. 25 ana tanımı) · (b) `nakarat3` ·
`rol_ilk` ∈ {`temsilci`, `tekrar`}; eğilim (a). **Öneridir, karar değildir** (Seviye 2; kullanıcıya gidecek). §9.2 K5 maddesi öneriye gönderme yapar. (§17 sonu)

**Bölüm 4 — §17:** bütün kartlar karara bağlandı; dondurma ön şartları durum işaretleriyle güncellendi (1 TAMAM; 2 ve 4 KISMEN; öteki AÇIK). Betik sürüm 4 iş planı ayrı
dosyada: `notlar/ekip_masasi/aile3_asama1/kriptolog_surum4_betik_plani.md` (kod yok).

---


## Değişiklik günlüğü — sürüm 3.4 (8b9951b4) → sürüm 3.5 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: KARARLAR **md. 112** (cde49490; Kart 8, kullanıcı: "(a) Koşulmasın"; Kart 12, kullanıcı: "(c) Yalnız raporlansın") · denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_6.md`
(7da3dec7; KALIR dar: Z-6, Z-7, Z-3 devreden; Ö-11…Ö-19) · matematikçi `notlar/ekip_masasi/aile3_asama1/matematikci_6.md` (3a32743e). Bu sürümde Kur'an verisi üzerinde hiçbir
istatistik hesaplanmadı; `metin_taban` çağrılmadı, `veri/` açılmadı. **Kapı, güç ya da T3 ölçüm koşusu yapılmadı.** Kur'an kipi kapalı (`--kuran` rc 1). KARARLAR'a yazılmadı.
**Betik değişmedi** (sürüm 3.2, SHA256 `63a2b1d4…8f5bcb22`; yeniden hesaplandı, eşit; öz-sınama rc 0).

**Bölüm 1 — md. 112'nin işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 112a (AÇIK-5, Kart 8) | "(a) Koşulmasın" | Ham kol (K3) koşulmaz; "kırılgan" etiketini yalnız K1 iskelet ve K2 dişli tetikler (md. 107). §2 ve §3.2'deki "Kart 8'de (b) seçilirse K3" eklemeleri çıktı; ham akış SHA'ları §3.1'de yalnız kayıt olarak kalır; betikte ham kol kodu yazılmaz. | "(b) koşulur, kırılgan tetikler", "(c) koşulur, yalnız betimleme" seçilmedi (md. 112a) | §0, §2, §3.1, §3.2, §6.2, §15, §17 |
| md. 112b (AÇIK-12, Kart 12) | "(c) Yalnız raporlansın" | Kapı kararı (i) + (ii) + V-7 (koşulamayan tekrar kuralı); (iii) hesaplanır, raporlanır, kapıyı düşürmez; 0,179 yalnız "(iii) aşıldı" betimleme işareti ve V-8'in tetiğidir. Ana kapıda ve K6 kol kapısında aynı. Sonuç raporu cümlesi §10'da aynen. Şansla düşme (c) altında yeniden hesaplandı: koşul başına ≈ %0,97, 8 koşulda ≈ %7,5, K6 kol kapısıyla ≈ %8,4. | "(a) 0,179 aynen", "(b) 0,5" seçilmedi (md. 112b) | §0, §6.3, §8.2, §10, §13, §14, §15, §17 |
| Kart 8 / Kart 12 | — | "karara bağlandı"; metinleri sürüm 3.4 §17'de (git 8b9951b4), bu belgeden çıkarıldı; kayıt satırları (matematikçi kart 6 ve denetçi rapor 6 satırları aynen; Z-7, Ö-11, Ö-14…Ö-17 notları) §17'de | — | §17 |

**Bölüm 2 — denetçi rapor 6:**
| No | Ne yapıldı | Yer |
|---|---|---|
| Z-6 | D3v ayet sınırı tek tanım cümlesiyle yazıldı: her ayetin L'si önceki **kaydırılmış** sınırdan sayılır (denetçinin (B) okuması; (A) ham kümülatif toplam seçilmedi), sınır L'inci harfi içeren token'ın sonudur, kalan 1–7 harf bu ayete katılır, kalan 0 olunca boy çekilişi durur; boş ayet doğmaz (gerekçesi yazılı). Sonuç görülmeden. | §8.2 D3v (2)(b), Kart 9 V-1 |
| Z-7 | Kart 12 karara bağlandı; soruda düzeltilmiş Sade kullanıldı (md. 112) → yalnız kayıt satırında | §17 |
| Z-3 | Yapılmadı (yöneticinin işi); dondurma ön şartı 8 | §17 |
| Ö-11 | Kart 8 karara bağlandı; "13 sûre" notu kayıt satırında | §17 |
| Ö-12 | §10 cümlesi: "gerekçe ≈ 0" → "gücü ≈ 0" (matematikçi kart 6 S4-1 ile birlikte) | §10 |
| Ö-13 | D3v'de K6 Markov modelinin sonek eklenmiş akıştan kurulduğu yazıldı | §8.2 D3v (3) |
| Ö-14 | +0,0004 → +0,0003; %95 yakalama ≈ 0,096 (c = 3,071); sonuç raporu cümlesi md. 112'deki gibi "≈ 0,096" | §8.2, §10, §17 |
| Ö-15 | Kart 12 (b) seçilmedi; "0,5 ilkeden çıkmaz, ilke ≈ 0,64 verir" notu kayıt satırında | §17 |
| Ö-16 | Kayıt satırında (çok periyotlu kaymada etki toplanır; matematikçi: 4 P'de 0,5 → ≈ 0,062); (c) seçildiği için (iii) kapı ölçütü değil | §17 |
| Ö-17 | Kart 12 (a) seçilmedi; V-8 Kart 9'da onaya kalır → not kayıt satırında | §17 |
| Ö-18 | Uygulandı: V-1 ve §8.2 şansla düşme (c) altında: ≈ %0,97 / koşul, 8 koşul ≈ %7,5, 9 koşul ≈ %8,4 (denetçinin "≈ %0,9 / %7,5"i; koşul başı değer (i) 0,77 + (ii) 0,21 ile ≈ %0,97) | §8.2, Kart 9 |
| Ö-19 | Uygulandı: §17'deki çelişkili "Kart 8 ve Kart 9 bunu beklemeden gidebilir (yönetici kararı)" cümlesi kaldırıldı | §17 |

**Bölüm 3 — matematikçi kart 6:**
| Not | Ne yapıldı | Yer |
|---|---|---|
| S1.1 yuvarlamalar | c = 3,071; +0,0003; %95 ≈ 0,096 | §8.2, §10 |
| S1.2 K6 kol kapısı | "≈ %1,1" (sürüm 3.5'te ≈ %1,0) yalnız şans payıdır, beklenen düşme olasılığı değildir; D3v D3c dilinden kurulur, Markov-2 tarafı orada yanlıdır → K6 kol kapısının düşmesi olasıdır (öngörü, ölçülmedi) | §8.2, Kart 9 V-1 |
| S4-1 | §10: güç ≈ 0 (gerekçe değil); §9.2 etiketleri "öngörü (dönüşüm teoremi + aritmetik), ölçülmedi" | §9.2, §10 |
| S4-2 | §10 K6 paragrafına "K6 'ayırt edildi' ise bu ağırlıkla uzun ayetli sûrelerden gelir" cümlesi (Tablo A–D değişmedi) | §10 |
| S3 not 1 | D3v soneki zaten WN / YN ile biten tokena da eklenir; bilerek bırakıldığı yazıldı | §8.2 D3v (2)(d) |
| S3 V-8 isteğe bağlı ek | V-8'e örtük tek null boyutu (betimleme) eklendi; Kart 9 ile onaya; (b) seçilirse ayrıca sorulabilir | §8.2, Kart 9 V-8 |

**Bölüm 4 — §17:** Tur 4'te kalan tek kart Kart 9 (son metin); "Dondurma kartı için ön şartlar" listesi güncellendi.

---


## Değişiklik günlüğü — sürüm 3.3 (28ca1aa6) → sürüm 3.4 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: KARARLAR **md. 111** (52e17206; Kart 6, kullanıcı: "(b) Kafiye yerinde tutularak") · denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_5.md` (3fcfa577; KALIR dar:
Z-4, Z-5, Z-3 devreden; Ö-6…Ö-10) · Kart 12 için matematikçi kart 4 (S2.3, S4-4) ve denetçi rapor 3 (§5, §10, Ö-2) yeniden okundu. Bu sürümde Kur'an verisi üzerinde hiçbir
istatistik hesaplanmadı; `metin_taban` çağrılmadı (Tur 4'te Arapça örnek yok). **Kapı, güç ya da T3 ölçüm koşusu yapılmadı.** Kur'an kipi kapalı (`--kuran` rc 1). KARARLAR'a
yazılmadı. **Betik değişmedi** (sürüm 3.2, SHA256 `63a2b1d4…bcb22`; yeniden hesaplandı, eşit; öz-sınama rc 0).

**Bölüm 1 — md. 111'in işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 111 (AÇIK-4, Kart 6) | "(b) Kafiye yerinde tutularak" | Kollar K5 + K6 (sürüm 3.2 / 3.3 §9.2 tanımı, artık bağlayıcı) + K7; K6 kol kapısı D3v (k = 9; düşerse yalnız K6 düşer); geri çekilme: K7 listesi yoksa K5 + K6, K6 kapısı düşerse K5 + K7 (ya da yalnız K5). §9.2 tek anlamlı: K6′ tanımı ve (a) tabloları çıktı (git 28ca1aa6); yorum tabloları seçilen kollarla program ile üretildi (Tablo A 8, B 4, C 4, D 2 durum; ek cümleler dahil tam metin). Güç ≈ 0 uyarısı §9.2 (ayrı madde), §10 ve ek cümle 3'te; "K6'nın 'ayırt edilemedi'si açıklama kanıtı değildir". | "(a) K5 + K6′ + K7" ve "(c) kol yok" seçilmedi (md. 111); K6-BC seçenek değildi, açılmadı | §0, §2, §6.2, §8.2, §9.1, §9.2, §9.3, §10, §11.1, §13, §14, §15, §17 |
| Kart 6 | — | "karara bağlandı"; metni sürüm 3.3 §17'de (git 28ca1aa6), bu belgeden çıkarıldı; kayıt satırı (denetçi rapor 5 satırı aynen; Z-5, Ö-6, Ö-7, Ö-10 notları) §17'de | — | §17 |

**Bölüm 2 — denetçi rapor 5:**
| No | Ne yapıldı | Yer |
|---|---|---|
| Z-4 | D3v ayet bölütleme akışı parça başına: alt 5 `[.., 94, 9, 5, i+1, j+1]`; parça içi çekiliş sırası yazıldı (rejim → ayet boyları → kafiye soneki → ayet başına ekleme). Ek olarak (sürüm 3.3'te tanımsızdı; sonuç görülmeden; **denetçi görmedi**): ayet sınırı token sonuna kaydırılır, < 8 harflik artık önceki ayete katılır, parça boyu sonek öncesi boydur, K6 kol kapısında parçanın ilk tokenı sabit. | §8.2, Kart 9 V-1 / V-5 / V-6 |
| Z-5 | Kart 6 karara bağlandı; soruda düzeltilmiş Sade kullanıldı (KARARLAR md. 111) → yalnız kayıt satırında | §17 |
| Z-3 | Yapılmadı (yöneticinin işi); dondurma ön şartı 8 | §17 |
| Ö-6 | Kart 6 metni belgeden çıktı; not kayıt satırında | §17 |
| Ö-7 | **Uygulanmadı:** K6′ seçilmedi (md. 111); "≈ %8" cümlesi yalnız K6′'nün sınır cümlesiydi; denetçinin kesinlik notu kayıt satırında | §17 |
| Ö-8 | k numaralaması yalnız boş olmayan kesimler üzerinden | §6.2, §9.2 ortak kural 6, V-5 |
| Ö-9 | Cümle kuralında parça sırası açık ("ayırt edilemedi" önce; ek cümleler 1, 2, 3 sırasıyla) | §9.2 |
| Ö-10 | Kart karara bağlandı; not kayıt satırında | §17 |

**Bölüm 3 — Tur 4 kartları:**
| Kart | Ne yapıldı | Yer |
|---|---|---|
| Kart 8 (AÇIK-5) | Son hâli: (a) koşulmaz · (b) koşulur, md. 28g / §2 gereği "kırılgan" etiketini tetikleyebilir (denetçi rapor 3 Ö-2: 8. koşul yalnız K1'i sınar) · (c) koşulur, yalnız betimleme, tetiklemez (md. 107 parantezi lafzı; rapor 3 §5 gözleminden). Seviye 2 → 3 (md. 107 kapsamı). | §2, §3.2, §15, §17 |
| Kart 12 (AÇIK-12; yeni) | Eski V-9 ayrı Seviye 3 kart: (a) 0,179 aynen · (b) 0,5 (gerekçeli; "aranırken bulundu"; matematikçi görüşü gerekli) · (c) (iii) yalnız betimleme, karar (i) + (ii). Matematikçi S4-4 ve denetçi rapor 3 §10 aynen. | §8.2, §11.1, §15, §17 |
| Kart 9 (V paketi) | V-1 (8 koşul + K6 kol kapısı, (iii) Kart 12'ye bağlı), V-2, V-4…V-8; V-9 → Kart 12; (a)/(b)/(c) eklendi | §17 |
| §17 | Tur 4 sırası Kart 8 → Kart 12 → Kart 9; "Dondurma kartı için ön şartlar" listesi (bu oturumda yapılmayacak) | §17 |

---


## Değişiklik günlüğü — sürüm 3.2 (ef2e4c12) → sürüm 3.3 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: KARARLAR **md. 110** (0a60c41e; Kart 4, kullanıcı: "(b) Hiç hesaplanmasın" — md. 78 kısmi sapma; Kart 7, kullanıcı: "(a) Tek model") · matematikçi
`notlar/ekip_masasi/aile3_asama1/matematikci_5.md` (1820fd1e; S1–S4) · denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_4.md` (7e7228d6; KALIR dar: Z-1, Z-2, Z-3;
Ö-1…Ö-5; Kart 6 satırı). Bu sürümde Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı. `metin_taban.metin()` yalnız Kart 6 örneklerinin bayt denetimi için çağrıldı
(§11.3 madde 26). **Kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yapılmadı.** KARARLAR'a yazılmadı. **Betik değişmedi** (sürüm 3.2, SHA256 `63a2b1d4…bcb22`); kol kodu sürüm 4'te.

**Bölüm 1 — md. 110'un işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 110a (AÇIK-3, Kart 4) | "(b) Hiç hesaplanmasın" | T4h / T4s Aşama 1'de hiç hesaplanmaz, Aşama 3'e kör kalır; md. 78'in "betimleme" ifadesinden kısmi sapma (KARARLAR'daki sapma kaydı). Betikte T4 yok (değişmedi). | "betimleme (md. 78 aynen)" seçilmedi (md. 110a); "yalnız SHA" seçilmedi (md. 110a) | §1, §15, §17, Kart 8 |
| md. 110b (AÇIK-6, Kart 7) | "(a) Tek model" | Markov-2, bütün ana akışın sûre içi üçlülerinden tek model (betiğin tek yolu). Kollarda aynı kural kolun kendi akışına. Kapının heterojen koşulları (6, 7) seçimi sınar; kapı sonrası model değişikliği sapmadır. | "sûre başına model" seçilmedi (md. 110b); "Markov-3" seçilmedi (md. 110b) | §5.2, §6.1, §9.2, §14, §15, §17, Kart 8, Kart 9 |
| Kart 4 / 7 | — | "karara bağlandı"; metinleri sürüm 3.2 §17'de (git ef2e4c12), bu belgeden çıkarıldı; kayıt satırları (matematikçi kart 5 S4 satırları aynen; Kart 7 için denetçi rapor 4 Ö-2 / Ö-3 gerekçe düzeltmeleri) §17'de. | — | §15, §17 |

**Bölüm 2 — matematikçi kart 5:**
| No | Ne yapıldı | Yer |
|---|---|---|
| S1.2 (K6 sözcük tarafının gücü ≈ 0) / S1.5 (K6′, K6-BC) | **Kart 6 yeniden yazıldı:** (a) üç kol K5 + K6′ (ayet son sözcükleri çıkarılmış; çıkarılan yer parça sınırı değil; yeni null yok, kol kapısı yok) + K7, "K7 listesi yoksa K5 + K6′" kuralı (a)'nın içinde · (b) üç kol, K6 sürüm 3.2 tanımıyla, güç ≈ 0 uyarısıyla · (c) kol yok. K6-BC "kartta seçenek olmayan yol". Matematikçinin bulgusu kartta sade dille. Kriptolog eğilimi "üç kol (K6 sürüm 3.2)"dan (a)'ya döndü (gerekçe kartta). | Kart 6, §9.2 |
| S1.4 (K6 Markov tarafı) | (b) için tanım (sembol düzeyi, gövde başı, köprü, model, çekiliş sırası) | §9.2 |
| S1.5 (D3v kısa ayet rejimi) / S1.2 (kapı gücü göstermez) | (b) seçilirse D3v parça başına iki rejimli (medyan 60 / 25); kapının gücü göstermediği cümlesi | §8.2 |
| S1.5 kapsam dışı not | §9.1 madde 10: ayet başı tekrarları ("okurken fark edildi"; Seviye 1 belge eki) | §9.1 |
| S1.2 yorum karışıklığı | (b)'nin tablo ifadesi "ayet içi yapı ve ayet sonları korunan vekillere karşı" | §9.2 |
| S2 eksik 1 / 2 | Markov modeli kolun kendi akışının parça içi üçlülerinden (tek model, md. 110b); n_k < 3 harflik parçada vekil = gözlenen | §9.2 ortak kural 3, 4 |
| S3(a) | "ayırt edildi" parçalı satırlara uyarı cümlesi (Seviye 1 belge eki) | §9.2 ek cümle 2 |
| S3(b) | şart eklenmedi; satır 1'e "periyotlar yan yana, aynı olmaları şart değil" cümlesi; şart Kart 6'da seçenek olmayan yol (Seviye 2; matematikçinin deyişiyle zayıf) | §9.2, Kart 6 |
| S4 | Kart 6 matematikçi satırı aynen; Kart 4 / 7 satırları kayıt satırı | §17 |

**Bölüm 3 — denetçi rapor 4:**
| No | Ne yapıldı | Yer |
|---|---|---|
| Z-1 | Kesim tohumu `[20261208, 31 | 32, kol, s, k]`, k = sûre içi kesim no (≥ 1); kesimsiz kollarda dört bileşen; `parca_no` tekilliği (s, k) çifti üzerinden — sürüm 4 kuralı (betik değişmedi) | §6.2, §9.2 ortak kural 6, Kart 9 V-5 |
| Z-2 | (b) seçilirse K6 Markov tarafı tek anlamlı (gövde başı, son 2 harfe koşullu köprü, çekiliş sırası); (a)'da bu taraf yok | §9.2 |
| Z-3 | **Yapılmadı** (görev gereği; yöneticinin işi) | — |
| Ö-1 | "(K7 listesi gecikirse)" (b)'den çıktı; geri çekilme kuralı (a) ve (b)'nin içinde; §9.2 "K7 düşerse" → "K7 listesi yoksa"; 4 ve 2 durumlu tablolar cümle kuralıyla yazıldı | Kart 6, §9.2 |
| Ö-2, Ö-3 | Kart 7 karara bağlandı; iki gerekçe düzeltmesi kayıt satırında | §17 |
| Ö-4 | §11.3 madde 22'ye düzeltme: 91:1–3 belgede yok; denetlenmedi | §11.3 |
| Ö-5 | "düzgün örneklenemez" → "bilinen basit kesin yöntemle örneklenemez" | §9.2 |
| Kart 6 denetçi satırı | aynen, "sürüm 3.2 tanımı için" bağlamıyla | Kart 6 |

---


## Değişiklik günlüğü — sürüm 3.1 (32cd4397) → sürüm 3.2 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: KARARLAR **md. 108** (b2fd5e50; Kart 11, kullanıcı: "(c) Aynı ya da katı periyot") · **md. 109** (caf2f37a; Kart 10, kullanıcı: "(b) Komşu tür korunarak") · md. 106, 107.
Bu sürümde Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı. `metin_taban.metin()` yalnız kart örneklerinin bayt denetimi için çağrıldı (§11.3 madde 22). **Kapı, güç ya da
komşu sınıflı T3 ölçüm koşusu yapılmadı.** KARARLAR'a yazılmadı.

**Bölüm 1 — md. 108 ve md. 109'un işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 108 (AÇIK-11, Kart 11) | "(c) Aynı ya da katı periyot" | Karar kuralı tek anlamlı: iki null'da p ≤ α_T3 **ve** P*_M ile P*_S aynı ya da biri ötekinin katı. Kapı ölçütü (iii) yalnız bu biçimle (aynı ya da katı periyotlarda ortak yanlılık). §10 "geçmezse" cümlesine "iki karşılaştırmada ayırt edildi ama periyotlar ilişkisiz" durumu eklendi; §10.1'de bu durum "ayrılmıyor". Betik `KARAR_KESISIM = "kat_P"`. | "yalnız iki p" seçilmedi (md. 108); "iki p + aynı periyot" seçilmedi (md. 108) | §1, §6.4, §7.1, §8.1–8.3, §10, §10.1, betik |
| md. 109 (AÇIK-10, Kart 10) | "(b) Komşu tür korunarak" | İkinci null = sûre içi, komşu sınıf korumalı karıştırma; §6.3'te bağlayıcı tanım bu alt bölüm, serbest kip maddeleri "seçilmedi" etiketli. Birim rasm-2 token (itiraz edilmedi). **Kapı 8 koşul**: sürüm 3.1'in 9. koşulu (D3v) ve ayetlendirme kuralı ana kapıdan çıktı; D3v yalnız K6 seçilirse K6'nın kol kapısı (düşerse yalnız K6 düşer). Kapı süresi ≈ 18 saat. Betik `KARAR_KARISTIRMA = "komsu_sinif"`. | "sûre içi serbest" seçilmedi (md. 109); "sûre içi, ayet son sözcüğü yerinde" seçilmedi (md. 109) | §1, §3.2, §6.3, §8.2, §8.3, §9.1, §10, betik |

**Bölüm 2 — sonuçları (kriptolog; sonuç görülmeden):**
| Konu | Ne yapıldı | Yer |
|---|---|---|
| K6 | md. 109 sonrası K6 kolun iki null'unun ikisinin de yerine geçer: Markov tarafı ayet ayet (boy + son 2 harf sabit); sözcük tarafı **ayet içi komşu sınıf + ayet son tokenı yerinde** (sürüm 2'deki "öteki tokenlar sûre içinde serbest" düştü: komşu uyumunu K6'da yeniden kaybettirirdi). K6 kol kapısı D3v. Matematikçi ve denetçi görmedi. | §8.2, §9.2, Kart 6 |
| K5 / K7 parça kuralı | iki null kesim içi (çıkarılan ayetler arasındaki bitişik kesimler); sûre eşiği aynı; ayrı kapı yok. Kriptolog önerisi, görülmedi. | §9.2, Kart 6 |
| Kollar ve P* | "kol geçti" = kolda `kat_P` kesişimi; kol P*'ları ana P*'la birlikte raporlanır, karar şartı değil. | §9.2 |
| Kart 7 ara yol | "yalnız kapı heterojen koşulda düşerse önerilir" ifadesi §14 ile çelişiyordu (kapı sonrası tasarım değişikliği sapmadır) → düzeltildi. | Kart 7 |
| (iii) yapısal not | `kat_P`'de P = 2, 12 periyotla; P = 3, 8 periyotla ilişkili (aritmetik). | §8.2, Kart 7 |
| Tur 2 | Kart 10 ve 11 "karara bağlandı"; metinleri §17'den çıkarıldı (sürüm 3.1'de, git 32cd4397); kayıt satırları §17'de. | §15, §17 |
| Tur 3 / 4 | Kart 4, 6, 7 md. 106–109 ışığında güncellendi ("md. 106–109 ne değiştirdi", maliyet, görüş satırları + "md. 109 sonrası görüş yok"); Kart 8 ve 9 kısaca. Kart 6'nın (b) seçeneği aynı kaldı; K6'sız yol kart dışı. | §17 |
| Betik 3.2 | `KARAR_KESISIM`, `KARAR_KARISTIRMA` sabitleri; `KESISIM` / `KARISTIRMA` bunlara bağlı; `oz_sinama_3_2`; `--kuran` iletisi ve seçenek hata iletileri güncellendi. **Komut satırı varsayılanları değişmedi** (bayt eşit yeniden üretim); sürüm 3.1 dumanları ve komşu sınıf + `kat_P` dumanı bayt eşit (§16.2). | betik, §13, §16 |

Betik sürüm 3.2 SHA256 `63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22`.

---


## Değişiklik günlüğü — sürüm 3 (a0109cc6) → sürüm 3.1 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_3.md` (4dd50dde, KALIR; zorunlu Z-1…Z-5, önerilen Ö-1…Ö-3, §9 kart satırları, §10 ekip masası zayıf noktası) ·
matematikçi `notlar/ekip_masasi/aile3_asama1/matematikci_4.md` (b9d56c8b; S1.2, S2.4, S3, S4-1…S4-5). Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı;
`veri/` açılmadı, `metin_taban.metin()` çağrılmadı, `okuma_metni.json` açılmadı (kart Arapçası ve mealleri değişmedi). Sentetik: yalnız betik öz-sınaması ve sürüm 1 / 2 duman
çıktılarının (sürüm 3'te yeniden üretilenler) bayt eşit yeniden üretimi (§16.2). **Kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yapılmadı.** KARARLAR'a yazılmadı.

**Bölüm 1 — denetçi (rapor_aile3_asama1_3):**
| No | Ne yapıldı | Yer |
|---|---|---|
| Z-1 | Maliyet üç yerde ölçülen değerle yazıldı: §6.3 "aynı mertebede" → denetçi duman ölçümü (iki null komşu sınıf ≈ 15,9 sn / tekrar, serbest ≈ 10,3; kapı (a) ≈ 11 saat, (b) ≈ 18 saat, ≈ 1,5 kat); §8.2 "Komşu sınıf kipi süreyi değiştirmez" → aynı ölçüm; Kart 10 (b) "aynı süre" → denetçinin önerdiği metin aynen. | §6.3, §8.2, Kart 10 |
| Z-2 | Kart 10: "şifre izini yine bozar" → "şifre izini yine bozması beklenir (öngörü, ölçülmedi; §8.3 ölçer)"; eğilim satırında "aritmetikle görülüyor" → "öngörülüyor (öngörü, ölçülmedi; matematikçi kart 3 S1.4)". | Kart 10 |
| Z-3 | Kart 10 matematikçi satırı kart 4 S3 satırıyla, denetçi satırı rapor 3 §9 satırıyla değiştirildi (ikisi de görevde verilen metinle aynen); eski satırlar ve kriptolog köşeli notları çıkarıldı (sürüm 3 metni git a0109cc6'da). | Kart 10 |
| Z-4 | **Betik 3.1:** `_ozet` dejenereliği ss'ye ek olarak tam eşitlikle denetler (`np.any(np.ptp(Am, 0) == 0)` → koşulamadı). Öz-sınamaya `oz_sinama_3_1`: denetçinin örneği (`np.tile(default_rng(0).normal(0, 0.01, 24), (1000, 1))`, B = 999; 24 sütunun hiçbirinde ss tam 0 değil, eski kural yakalamazdı) → koşulamadı, p None, `karar_null` / `karar_kesisim` None; tek satırı bozulmuş eşi koşulur. Dejenerelik yokken dönüşler sürüm 3 ile bayt aynı (§16.2). §7.3'e tam eşitlik cümlesi. | betik, §7.3 |
| Z-5 | **Yapılmadı** (görev gereği; yöneticinin Seviye 1 işi). Betiğe yeni Arapça harf eklenmedi; belgeye Kart 10 / §6.3 sınır cümlelerinde ـون / ـين eklendi (anahtar sayımı değişebilir; koşulmadı). | — |
| Ö-1 | Öz-sınamaya komşu sınıf düzgünlüğü için dört ek tohum (aynı 8 tokenlık dizi, her biri 30 000 çekiliş): ki-kare p 0,40 / 0,93 / 0,34 / 0,83; 432 dizilişin hepsi her tohumda görüldü, geçersiz 0. | betik, §6.3, §16.2 |
| Ö-2 | Kart 8'e: K3 koşulursa md. 28g / md. 107 gereği "kırılgan" etiketini tetikleyebilir; 8. kapı koşulu yalnız iskelet kolunu (K1) sınar. | Kart 8 |
| Ö-3 | §8.2'ye: kapı çıktısı `karistirma` ve `kenar_sabit` alanlarını her koşulda zorunlu yazar (sürüm 4 kapı kodu); kip parmak izine (`KARISTIRMA`) girer, tohum bileşeni değildir. Sentetik duman kipi bayt eşitlik için değişmedi. Kart 9 V-5'e eklendi. | §8.2, Kart 9, betik belge dizgisi |
| §9 Kart 11 satırı | Kart 11'e rapor 3 §9 denetçi satırı **eklendi** (aynen); Kart 11'in öteki metni değişmedi (kart kullanıcıya soruluyor). | Kart 11 |
| §10 zayıf nokta | Ölçüt (iii) eşiği (0,179) kapıdan önce açıkça tartışılsın → Kart 9'da ayrı madde **V-9**. | Kart 9, §8.2, §15 |

**Bölüm 2 — matematikçi (kart 4):**
| No | Ne yapıldı | Yer |
|---|---|---|
| S1.2 / S4-5 | §6.3 (b) kesinlik: "gözlenenin yörüngesinde düzgün" → "T(x) düzey kümesi Ω(x) üzerinde düzgün"; gerekçe: H0_S(b) altında x ve vekiller Ω(x)'e koşullu i.i.d. → değiştirilebilir (komşu çift sayımlarını koruyan dizilişler bir grubun yörüngesi değildir). | §6.3 |
| S2.4 / S4-5 | Kart 10 (b) ve §6.3 bilinen sınırlar: "وال / بال kayması sınıfta yok" düştü (وال / بال ال_var = 1; kayma token'ın içinde taşınır). Taşınmayan: iki harflik soneklerin ilk harfi, sözcük boyuna körlük; uyumun ≈ %85–90'ı taşınır (matematikçinin cümlesi aynen). | Kart 10, §6.3 |
| S3 | Kart 10 matematikçi satırı (görevde verilen metin aynen). Kart 11 matematikçi satırı doğru kalıyor; değişmedi. | Kart 10 |
| S4-1 | Kart 10 (b)'ye beklenen kapı sonucu ölçüt ölçüt: D3b'de (i) geçer, (iii) büyük olasılıkla düşer; D3c ve 8. koşulda (iii) düşer, (i) sınırda; kesişim yanlış alarmı ≈ 0,06–0,07; (a)'da iki ölçüt de düşer, oran ≈ 1 (öngörü, ölçülmedi); "(b) açığı kapatan seçenek değil; kapı onunla da düşebilir, düşüş biçimi farklı". | Kart 10 |
| S4-2 | Kart 9'a **V-8** (betimleme; karar kuralını değiştirmez): (iii) düşünce (i) oranı Clopper–Pearson %95 aralığıyla ve sözcük null'unun m_P profilinin M1 uyum profiliyle korelasyonu yazılır. §8.2 betimleme paragrafına bağlandı. | Kart 9, §8.2 |
| S4-3 | Kart 10 "kartta seçenek olmayan yollar"a (b′) sınıfı: "seçenek değil, istenirse ayrı kart". | Kart 10 |
| S4-4 | (iii)'ün neden gevşetilmediği cümlesi Kart 9 V-9'a. | Kart 9 |

Betik sürüm 3.1 SHA256 `e52683d970d846133bbda0cb6af85dd53fbc30a2b24b9ecc0072c15c8b52c3cc`.

---


## Değişiklik günlüğü — sürüm 2 (133cf7d3) → sürüm 3 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: KARARLAR **md. 107** (2c90e9c0; Kart 5, kullanıcı: "(b) md. 28g aynen") · denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_2.md` (a432152e, KALIR; zorunlu Z-1…Z-5,
önerilen Ö-1…Ö-7) · matematikçi `notlar/ekip_masasi/aile3_asama1/matematikci_3.md` (0ca404ba; S1–S4, S4-1…S4-5). Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı;
`veri/` açılmadı, `metin_taban.metin()` çağrılmadı (kartlardaki Arapça parçalar sürüm 2 metninden bayt olarak kopyalandı). Sentetik: yalnız betik öz-sınaması, sürüm 1 / 2 duman
çıktılarının bayt eşit yeniden üretimi ve karıştırma algoritmasının düzgünlük / süre sınaması (§16.2). **Kalibrasyon kapısı ve güç koşusu yapılmadı; komşu sınıf karıştırması hiçbir
T3 koşusunda kullanılmadı.**

**Bölüm 1 — md. 107'nin işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 107 (AÇIK-9, Kart 5) | "(b) md. 28g aynen" | Ana kol geçmez ama bir duyarlılık kolu (K1 iskelet, K2 dişli; Kart 8'de koşulursa K3 ham) iki karşılaştırmanın kesişim kararını geçerse sonuç "desteklenmedi — kırılgan"; ayrıştırma kolları (K5–K7) tetiklemez; etiket hüküm değildir, paydaya girmez. **Kapıya 8. koşul her zaman:** D3c iskelet izdüşümü; kesin tanım (harf eşlemesi, konum kuralı, iki null) bu sürümde, sonuç görülmeden yazıldı. Şansla düşme sayısı 8 koşulla. Kart 5 "karara bağlandı, md. 107"; kart metni §17'den çıkarıldı (sürüm 2'de, git 133cf7d3). | "md. 72i + 72q (a) uygulaması" seçilmedi (md. 107); "yalnız iskelet tetikler" seçilmedi (md. 107) | §2, §3.2, §8.2, §10, §15, §17 |

**Bölüm 2 — denetçi (rapor_aile3_asama1_2):**
| No | Ne yapıldı | Yer |
|---|---|---|
| Z-1 | Kart 11 güç cümlesi düzeltildi: "(c) aynı periyodun katları arasındaki oynamanın bir kısmını yakalar (7 / 14, 7 / 21), ama iki kat birbirinin katı değilse (14 / 21) o da kaçırır." (denetçinin metni aynen) | Kart 11 |
| Z-2 | Kart 11 yanlış alarm cümlesi koşullu yazıldı (denetçinin metni aynen; §6.4 koşuluyla aynı). | Kart 11, §6.4 |
| Z-3 | **Betik:** `_ozet` ss_P = 0 ya da sonlu olmayan değerde `{"kosulamadi": True, p = r = None}` döner; `karar_null` ve `karar_kesisim` bu durumda **None** döner (True / False değil); `p_kesisim` None; sentetik kipte koşulamayan tekrar red sayılmaz, `kosulamadi_sayisi` alanında ayrıca sayılır (yalnız > 0 iken yazılır). NaN yokken dönüşler sürüm 2 ile bayt aynı. Öz-sınama: denetçinin gösterimi (boşluksuz 3 parça, sözcük null'u, B = 19) → koşulamadı, karar None, üç kesişim biçiminde ve iki sırada None; Markov kolu aynı girdide koşuldu. §7.3 ve §8.2'ye kapı kuralı. | betik, §7.3, §8.2 |
| Z-4 | Kart 10'a birim satırı: "Birim (sabit öneri; itiraz ederseniz ayrı kart): rasm-2 token. Seçenek dışı bırakılan: morfoloji segmenti (önek / sonek ayrı birim; gerekçe §6.3)". §6.3 birim maddesi "sabit öneri, itiraz yolu Kart 10" diye yazıldı (md. 106a notu). | Kart 10, §6.3 |
| Z-5 | **Yapılmadı** (görev gereği): anahtar denetimi tabanı yöneticinin Seviye 1 işidir. Bu sürüm de betiğe Arapça harf içeren yorum / sabit ekledi (ال، و، ف، ب، ل); sayım yeniden değişir — sayı §16.2 sürüm 3 satırında. | §16.2 |
| Ö-1 | §16.2 sürüm 2 satırı düzeltildi: "betik her tekrarda ayrıntıyı ekrana basar; ekran çıktısı okunmadı (öz-beyan)". Sürüm 3 koşularında standart çıktı `/dev/null`'a yönlendirildi. | §16.2 |
| Ö-2 | Şansla düşme "≈ %7,6 / %8,7 / %9,7" (bağımsızlıkla; toplamla %7,9 / %9,0 / %10,1); md. 107 ile koşul sayısı en az 8 → Kart 9 V-1 "8 koşulda ≈ %8,7". | §8.2, Kart 9 |
| Ö-3 | **Betik:** `t3_test(…, parca_no=None)`; verilirse vekil tohumunun son bileşeni parca_no[j] (Kur'an kipinde sûre no 1..114), yoksa j + 1 (sentetik; sürüm 2 ile bayt aynı); tekillik ve ≥ 1 denetlenir. Öz-sınama: parca_no = [1, 2, 3] ⇔ varsayılan. §6.2 / §6.3 metni "Kur'an kipinde sûre numarası `parca_no` ile; sentetikte parça sırası" diye düzeltildi; `TohumKaydi` (sürüm 4) iki null'un bütün tohumlarını sûre numarasıyla kapsar. | betik, §6.2, §6.3, §13 |
| Ö-4 | §6.3'e: "md. 71d gereği ana akışta harfsiz token yoktur (atılır); kural sağlamlık içindir." | §6.3 |
| Ö-5 | Kart 11'e "birbirinden bağımsız ve 2–25'te düzgün dağılan iki periyot için"; aynı metinden çıkan iki P* için oranın farklı olduğu (matematikçi S3 ile) eklendi. §6.4 aynı. | Kart 11, §6.4 |
| Ö-6 | Kart 11 33:35 meali Arapçadaki dört token'a kısaltıldı ("Müslüman erkekler ve müslüman kadınlar, mü'min erkekler …"); Arapça değişmedi (`metin()` açılmadı). | Kart 11 |
| Ö-7 | "test körleşir" ve "güçte küçük kayıp" → "(öngörü, ölçülmedi)" (Kart 10, 11). | Kart 10, 11 |
| §4 zayıf nokta | §8.2 ölçüt (ii)'ye: "kesişimin liberalliğini fiilen ölçen (i)'dir; (ii) tek null'dakinden zayıf okunur". | §8.2 |
| §9 zayıf nokta | Kart 11 Z-2 cümlesi ve §10 S4-4 cümlesiyle kapandı. | Kart 11, §10 |

**Bölüm 3 — matematikçi (kart 3) ve kartlar:**
| No | Ne yapıldı | Yer |
|---|---|---|
| S1.2 / S4-4 | §10 "Geçerse" cümlesinin yanına ve Sınırlar'a: "Boyut güvencesi (≤ 0,05) iki karşılaştırmadan birinin doğru sahte metin üretmesine bağlıdır; Kur'an için ikisi de varsayımdır, kanıt yalnız sentetik kapıdır." | §10, §6.4 |
| S1.4 / S1.5 | §6.3 "Taşır: … 33:35 türü biçimbilim" yarım doğru → düzeltildi (sözcük içi biçimbilim taşınır; komşu sözcüklerin aynı ال ve aynı sonla dizilmesi (a)'da taşınmaz). §6.3 öngörüsü matematikçinin M1 ayrıştırmasıyla güncellendi (uyum payı d = 5–8'de +11…+31 SS; yeni koşu değil). | §6.3, §9.1 |
| **S4-1** | **Kart 10'un yeniden yazımıyla birleştirildi** (tek soru: ikinci sahte metin neyi korusun). Yeni seçenekler: (a) sûre içi serbest (md. 106a lafzı; kapı olduğu gibi koşulur, düşerse dönülür — S4-1 (b) yolu) · (b) **sûre içi, komşu sınıf korumalı** (S4-1 (a), matematikçi önerisi) · (c) sûre içi, ayet son sözcüğü yerinde. Kart dışı, kartta adıyla duran yollar: "ayet içi" (sürüm 2 kartının (b)'si), md. 106a'yı yeniden açmak (S4-1 (c); D_MIN = 21), D3b / D3c'yi kapıdan çıkarmak. Komşu sınıf karıştırmasının tam tanımı §6.3'te (sınıf, H0, algoritma, kesinlik, tohum, sınırlar); betikte yalnız seçenek (`--karistirma komsu_sinif`, `token_sinifi`, `komsu_sinif_sirasi`, `token_permutasyonu`); öz-sınamayla doğrulandı (komşu sınıf çift sayımları, ilk / son sınıf, token içi sıra, belirlenimcilik, 432 dizilişlik kaba kuvvet düzgünlüğü). Kriptolog eğilimi "sûre içi serbest"ten **"komşu sınıf korumalı"**ya döndü (gerekçe kartta). | §6.3, Kart 10, betik |
| S4-2 | §8.5'e satır: "Sözcük içi konuma bağlı şema (her sözcükte aynı yere gömme) → hayır (ikinci karşılaştırma bunu taşır)"; §8.3'e P = 2–4 güç kaybı beklentisi (öngörü, ölçülmedi). | §8.3, §8.5 |
| S4-3 | Sentetik kapı ve güç koşularında parçanın yarım ilk / son tokenı yerinde sabit (öneri; V paketi V-6). Betikte `--kenar-sabit` seçeneği (iki karıştırma kipinde); varsayılan kapalı (sürüm 2 bayt eşitliği). Kur'an kipinde kullanılmaz (sûre tokenları bütün). | §8.2, §8.3, Kart 9, betik |
| S4-5 | = Ö-2. | §8.2, Kart 9 |
| Kart satırları | Kart 10 ve 11'e matematikçi satırı (kart 3, S3; aynen) ve denetçi satırı (rapor §5; aynen) girdi; Kart 5'in kayıt satırları (matematikçi "kayıt için", denetçi §6) karar özetinde. | §17 |
| Sıra | Tur 2 kalan: Kart 10 (yeni) → Kart 11. Tur 3: Kart 4 (AÇIK-3) → Kart 6 (AÇIK-4) → Kart 7 (AÇIK-6). Tur 4: Kart 8 (AÇIK-5) → Kart 9 (V paketi). | §17 |
| Numara kayması | Sürüm 2'nin §13'teki "sürüm 3" işleri (kapı dilleri betiğe, Kur'an kipi) **sürüm 4**'e kaydı: Tur 2–4 kararları gelmeden yazılmaları çatal olurdu. | §0, §13 |

Betik sürüm 3 SHA256 `0b7c2be8f3f65154eb2575c78448ae3b65932a72cfff9739c6b373d8200f0cd9`.

---


## Değişiklik günlüğü — sürüm 1.1 (fb35a106) → sürüm 2 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdi: `notlar/KARARLAR_okuma_sonu.md` **md. 106** (Tur 1 kullanıcı kararları; 5d704c3d). Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı. Sentetik koşu yalnız
betik öz-sınaması, sürüm 1 duman çıktılarının bayt eşit yeniden üretimi, bir iki-null işlerlik dumanı ve iki süre ölçümüdür (§16.2). **Kalibrasyon kapısı ve güç koşusu yapılmadı;**
§8.2 kapısı ve ikinci null tanımı hiçbir kapı / güç sonucu görülmeden yazıldı. Seçilmeyen seçenekler aşağıda ve ilgili bölümlerde "seçilmedi (md. 106x)" diye kısaca tutuldu.

**Bölüm 1 — md. 106 kararlarının işlenmesi:**
| Karar | Kullanıcı sözü | Ne yapıldı | Seçilmeyenler | Yer |
|---|---|---|---|---|
| md. 106a (AÇIK-7) | "(c) İkinci karşılaştırma" | d ≥ 1 kalır (D_MIN = 1; md. 78 tanımı aynen). İkinci null = sûre içi sözcük karıştırma vekili; tam tanım §6.3. Karar iki null'da da p ≤ α_T3 (kesişim; §6.4, §7). §8.2 kapısı iki null kesişim kuralıyla yeniden yazıldı. Betikte ikinci null ve kesişim kararı. | "D_MIN = 21" seçilmedi (md. 106a); "md. 78 tanımı aynen kalır" (tek null) seçilmedi (md. 106a). D_MIN kodu yalnız sürüm 1 çıktılarının yeniden üretimi için kalır, varsayılan 1. | §1, §5.1, §6.3–6.4, §7, §8.2, betik |
| md. 106b (AÇIK-1/2) | "(c) Her aşama ayrı aile" | α_T3 = 0,05, q = 20. Aşama 1 ailesi tek test (T3; iki null'un kesişimi tek karardır). md. 71c ve 71e değişti: Aşama 2, ELS ve Aşama 3 ayrı aileler. Birim havuzlu tek test, ≥ 101 harf. Gerçek koşu B = 999 (her null'da r ≤ 49); kapı / güç B = 99 (r ≤ 4, α* = 0,05). §10.1 kuralı yeni aile yapısıyla. | "α harcama" seçilmedi (md. 106b); "payda = program" seçilmedi (md. 106b) | §2, §4, §7, §8, §10.1 |
| md. 106c (AÇIK-8) | "(b) md. 78 cümlesi aynen" | §8.4: md. 78 cümlesi aynen; hemen altında çelişki notu (denetim D-1 kanıtı); §8.3 güç tablosu ve §8.5 "dışlar / dışlamaz" tablosu yanında. §10 "geçmezse" aynı düzenle. | "Kanıta uygun cümle" seçilmedi (md. 106c); "cümle yok, yalnız tablo" seçilmedi (md. 106c) | §8.4, §8.5, §10 |

**Bölüm 2 — ikinci null tanımı, kapı, betik, kartlar:**
| Konu | Ne yapıldı | Yer |
|---|---|---|
| İkinci null tanımı | birim rasm-2 token; kapsam sûre içi (md. 106a lafzı); parça = sûre (≥ 101 harf, Markov null'uyla aynı küme); harfsiz token kuralı; token içi sıra korunur; kendi vekilleriyle ayrı standartlaştırma; B = 999; tohum `[20261208, 32, kol, s]`; permütasyon testi olarak kesinlik notu; neyi taşır / taşımaz | §6.3 |
| Kesişim kuralı | her null'da kesir kuralı (r + 1)·q ≤ B + 1, aynı q = 20; α bölünmez (kesişim–birleşim testi, boyut ≤ α_T3); p_∩ = max(p_M, p_S); tek null sonuçları yalnız betimleme | §6.4, §7 |
| Yeni açık noktalar | **AÇIK-10** karıştırma kapsamı ("sûre içi serbest" · "ayet içi" · "ayet son sözcüğü yerinde"; Seviye 3) · **AÇIK-11** kesişimin biçimi ("yalnız iki p" · "iki p + aynı P*" · "iki p + aynı ya da katı P*"; Seviye 3). İkisi de kapıdan önce donmalı. | §6.3, §6.4, §15, §17 |
| Öngörü (ölçülmedi) | Sözcük karıştırma vekili sözcükler arası doğal bağımlılığı (uyum, tamlama, kalıp ifade) bozar; Markov-2 de taşımaz. D3b'nin uyum mekanizması tam bu türdendir → kapıda D3b'de iki null'un birlikte yanılması mümkündür. Kapı karar verir. | §6.3, §8.2, §9.1 madde 9 |
| §8.2 kapı | kesişim kararı sınanır; koşullar D1, D2, D3, D3b, D3c, het γ 0,15 / 0,3 (+ AÇIK-9 "md. 28g aynen" ise D3c iskelet izdüşümü; + AÇIK-10'da ayetli kapsam ya da K6 seçilirse D3v ve ayetlendirilmiş diller); ölçüt (i) α* = 0,05 → ≤ 37 / 500; (ii) p_∩ ortalaması ≥ 0,468; (iii) AÇIK-11 kuralına bağlı ortak yanlılık; kapı tohum şeması (kök 94 alt bileşenleri) | §8.2 |
| Betik sürüm 2 | `sozcuk_vekil`, `karar_kesisim`, `t3_test(…, nuller, tohum_s)`, `--null` (varsayılan iki), `--kesisim` (iki null kipinde zorunlu; AÇIK-11 seçilmedi), `--dmin` isteğe bağlı (varsayılan 1), öz-sınama `oz_sinama_2` (11 alan). Kur'an kipi kapalı, `veri/` açılmaz. Tek null kipi (`--null markov`) sürüm 1 duman çıktılarını **bayt eşit** üretti. | betik, §16.2 |
| Kalan kartlar | AÇIK-3, AÇIK-9, AÇIK-4, AÇIK-6, AÇIK-5 ve V paketi md. 106 ışığında yeniden yazıldı (kollar ve kapı iki null'la; Markov-2 model havuzu sözcük null'unun yanında) | §17 |
| Kart sırası | Tur 2: AÇIK-10 → AÇIK-11 → AÇIK-9 · Tur 3: AÇIK-3 → AÇIK-4 → AÇIK-6 · Tur 4: AÇIK-5 → V paketi | §17 |

---


## Değişiklik günlüğü — sürüm 1 (b6bafff9) → sürüm 1.1 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_1.md` (057bd4a0, KALIR; zorunlu Y-1…Y-4, önerilen Ö-1…Ö-6) · matematikçi
`notlar/ekip_masasi/aile3_asama1/matematikci_2.md` (e3dc70b0, N1–N5). Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı; sentetik T3 koşusu yalnız
sürüm 1 duman çıktılarının bayt eşit yeniden üretimi için yapıldı (§16.2). Seçenekler bu sürümden başlayarak günlükte ve kartlarda **adıyla** anılır (Y-3); harf yalnız kartın seçenek listesindeki sıradır.

**Denetçi — zorunlu (Y-1…Y-4; hepsi yapıldı):**
| No | Ne yapıldı | Yer |
|---|---|---|
| Y-1 | Kart 1'e "md. 78 tanımı aynen kalır" (d ≥ 1, tek null; kullanıcının md. 78'de onayladığı tanım) **seçenek olarak** girdi, bedeliyle (matematikçinin sentetik D3 / D3b yanlış alarmları 0,37 / 1,00; kapıda büyük olasılıkla düşer, kullanıcıya dönülür). Kart en çok 3 seçenek: "D_MIN = 21", "md. 78 tanımı aynen kalır", "ikinci null"; "D_MIN = 12" kartta seçenek olmaktan çıktı, gerekçesiyle **notta** tutuldu (isterse kullanıcı açar). Çatal notuna Ek B madde 2 ve 3 aynen eklendi. Sayı satırına "D2 0/30 → 2/30 (D_MIN 21; R = 30 gürültüsü içinde)" eklendi. Denetçi satırı: "(a) ile (b) arasında tercih yok; şartlar: eski tanım seçenek olarak görünsün, D_MIN kapıdan önce donsun, kapı bağlayıcı olsun" (denetçinin (a) / (b)'si sürüm 1 kartındaki D_MIN = 21 ve D_MIN = 12'dir; bu kartta yazılı). | §17 Kart 1, §15 |
| Y-2 | Kart 5'te md. 72q'daki iki kullanıcı sözü KARARLAR'dan aynen tırnakla verildi: "(b) Hayır, md. 28g aynen" ve "(a) İkisi de kalsın"; md. 72i sözü "(c) Hiçbiri" de aynen. Seçenek adı "K-3 emsali" yerine **"md. 72i + 72q (a) uygulaması"**; emsalin iki yönlü olduğu yazıldı. | §17 Kart 5 |
| Y-3 | Seçenekler harf yerine adıyla anıldı: sürüm 1 günlüğü D-3 satırı ("her aşama ayrı aile" seçeneğinden α harcamaya), Kart 2 eğilim satırı (sürüm 0 ve matematikçi kartı 1 etiketleri yerine "α harcama", "payda = program", "yalnız Aşama 1"), bütün kartların eğilim / görüş satırları, §7.1, §15. | günlük, §7.1, §15, §17 |
| Y-4 | §8.2 ölçüt (i) eşiği **ulaşılabilir boyut** α* = (r_maks + 1)/(B_kapı + 1) üzerinden: α harcama 0,02 → **≤ 18** (21 değil) · payda = program 0,005 → ≤ 7 · yalnız Aşama 1 0,05 → ≤ 37. Ölçüt (ii)'de "≈ %0,6" → **≈ %0,2** (B = 99'da null altında E[p] = (B + 2)/(2(B + 1)) = 0,505; eşik 0,468 değişmedi). Kart 9 V-1 aynı sayılarla. | §8.2, Kart 9 |

**Denetçi — önerilen (Ö-1…Ö-6):**
| No | Ne yapıldı / neden | Yer |
|---|---|---|
| Ö-1 | **Yapıldı (betik 1.1).** Öz-sınamada atlama denetimi −1 dolgusuyla: değişen konum sayısı **tam 400**, ardışık aralık kümesi **{50}** (alan adı `atlama_sayi_tam_400_aralik_kumesi_50`: true). | betik, §16.2 |
| Ö-2 | **Yapıldı (betik 1.1).** `--dmin` 1..25 dışında durur (`--dmin 0` ve `26` sınandı); (B + 1) < q iken stderr'e uyarı (SHA'ya giren çıktıya alan eklenmedi); §16.2 atlama20 satırına "B = 9, q = 20: red tanım gereği imkânsız". Kur'an kipinde aynı aralık assert'i sürüm 2'de (§13). Öz-sınama yeniden koşuldu (bütün alanlar doğru); sürüm 1 duman çıktıları `t3_v1_tekrar_D2_S1_10.json` (a07e33cf…) ve `t3_v1_duman_atlama20.json` (403ea22a…) betik 1.1 ile **bayt eşit** yeniden üretildi (`cmp`), geçici dosyalar silindi. | betik, §5.1, §16.2 |
| Ö-3 | **Yapıldı.** §8.3'teki ρ·a = 1 hücreleri (a = 20 × 0,05; a = 50 × 0,02; pencere bütün metin, Aşama 0 `S2_ELS_aralik` ile aynı dağılım) ρ·a = 0,5 hücreleriyle değiştirildi: a = 20 × ρ ∈ {0,01; 0,025}, a = 50 × ρ ∈ {0,005; 0,01}. Sonuç görülmeden (hiçbir güç koşusu yok). | §8.3 |
| Ö-4 | **Yapıldı.** §11.1 madde 8'e `turetilmis_md83.json` `_meta.alanlar_ayet` listesindeki `ritim_kod`, `ebced`, `mod19` alan adları eklendi (değer okunmadı). | §11.1 |
| Ö-5 | **Yapıldı.** §10.1'deki işlemsel okuma "kriptolog yorumu" diye etiketlendi; TUR3 kuralının lafzı yalnız §2'deki tırnak içidir. | §2, §10.1 |
| Ö-6 | **Yapıldı.** §8.2'ye sınır cümlesi: D3c, D3 ile aynı üreteç ve aynı 13 kalıp ailesindendir; bağımsızlığı ağırlık / parametre düzeyindedir, yapı düzeyinde değil (matematikçi N2 ile aynı). | §8.2 |

**Matematikçi (kart 2, N1–N5; hepsi yapıldı):**
| No | Ne yapıldı | Yer |
|---|---|---|
| N1 | = Y-4: ölçüt (i) α* ile (α harcama ≤ 18); ölçüt (ii) koşul başına ≈ %0,2; üç ölçüt birlikte doğru kalibre testte koşul başına ≈ %1,0 → **7 koşulda ≈ %7** (8 koşulda ≈ %8; "≈ %10 (kabaca)" yerine). İki fark (D3c, %99) matematikçice kabul edildi; bu karta yazıldı. | §8.2, Kart 9 |
| N2 | D3c'nin üç uygulama kuralı **bu sürümde yazıldı** (betiğe geçmeden; uygulayıcı serbestliği çatal olmasın diye): (1) D3 / D3b / D3c dil örneği tohumu kök 94'ten, (2) "kök sayısı 2000" kök tablosu ve Zipf ağırlığı 2000 üzerinden, öteki her şey D3 kodu, (3) uyum D3b kodu aynen, olasılık 0,5. Tek uyarlama: matematikçinin örnek tohumu `[20261208, 94, dil, 0]` sonda 0 taşıyor; numpy `SeedSequence` sondaki sıfırları yok saydığı için (§6.2 kuralı) son bileşen **1000** yazıldı. Bilinen sınır (kalıp ve önek / sonek envanteri aynı) Ö-6 ile birlikte. | §8.2, §13 |
| N3 | Kart 1 Sade cümlesi matematikçinin önerdiği metinle değişti ("zaten zor yakalanan küçük gizlemelerde … 0,37'den 0,23'e"); 33:35 için "aynı ayet K7'de liste örneği olarak da geçer" yarım cümlesi eklendi; §6.1 "D_MIN > 3" → **"D_MIN ≥ 3"** (basamak d = 2 → 3 arasında). | Kart 1, §6.1 |
| N4 | AÇIK-9 (Kart 5): matematikçinin görüşü "md. 28g aynen", **koşullu**: kapıya 8. koşul olarak **D3c'nin iskelet izdüşümü** (sentetik harf indislerine projenin 28 → 18 sınıf yapısal eşlemesi; Kur'an metni okunmaz; ≈ 1 saat); koşul kurulmazsa "md. 72i + 72q (a) uygulaması". Kriptolog koşulu benimsedi: "md. 28g aynen" seçilirse kapı 8 koşul olur (§8.2). | §8.2, §15, Kart 5 |
| N5 | Kart 2'de kalan payın test sayısı **kesinleşti:** T4 tek pay (md. 78: "T4 test olarak Aşama 3'e"); Aşama 3 T4h ve T4s'i iki test yaparsa T4'ün payı ikisine bölünür, başka testin payı değişmez → α harcamada 8 pay (0,003125), payda = programda 9 (q = 180 değişmez). Matematikçinin öteki yolu (çiftse 9 pay, ≈ 0,00278) seçilmedi: T4'ün iki istatistiği öteki testlerin payını küçültmesin ve "payda = program"ın q'su sabit kalsın diye. §8.2'ye "AÇIK-7'de 'ikinci null' seçilirse kapı tasarımı yeniden yazılır" cümlesi eklendi. "Henüz görmedi / görüş yazmadı / görüşü yok" ifadeleri (Kart 1 denetçi, Kart 3 ve 5 matematikçi, Kart 9 matematikçi) güncellendi; Kart 3'e matematikçinin görüşü ("kanıta uygun cümle") girdi. | Kart 1, 2, 3, 5, 9, §7.2, §8.2 |

Ayrıca: §17 kart sırası bağımlılıklarla yeniden yazıldı (Kart 9'daki kapı Kart 1, 2 ve 5'e bağlı; sıra aynı kaldı, gerekçesi ve tur başına gitme şartları eklendi). Betik sürüm 1.1 SHA256 `c20c091d6dfbfc32fd0fa2874e900114e66ab206770369bcfd2471224dd8cc70`.
Bu sürümde okunan Kur'an dışı / yapısal girdiler §11.3 madde 11–13'te.

---

## Değişiklik günlüğü — sürüm 0 (385429a5) → sürüm 1 (2026-12-08, kriptolog, Mercek Oturum 22)

Girdiler: denetçi `notlar/denetim_okuma_sonu/rapor_aile3_asama1_0.md` (7f47bebd, KALIR; D-1…D-13) · matematikçi
`notlar/ekip_masasi/aile3_asama1/matematikci_1.md` (3ab0c10c, M1–M10) + `matematikci_1_sentetik/`. Bu sürümde de Kur'an verisi üzerinde hiçbir istatistik hesaplanmadı (§11.3).

**Denetçi — zorunlu (D-1…D-9; hepsi uygulandı):**
| No | Ne yapıldı | Yer |
|---|---|---|
| D-1 | Güç cümlesi kanıtın desteklediği kadara indirildi: S1 yalnız ≥ %10 (≈ 32 bin harf); %5 "bilgisiz"; S2 yalnız atlama ≤ 10 (ρ ≥ %10); atlama 11–25 "bilgisiz". "Sûre içinde bitişik" yerine "toplamı …, aynı periyotlu blok(lar)" (M3.2). md. 78'deki kullanıcı onaylı taslak cümlenin aynı hatayı taşıdığı **ayrı Seviye 3 kartta** (AÇIK-8) söyleniyor. | §8.4, §8.5, AÇIK-8 |
| D-2 | TUR3 §2.8'deki Aşama 1 → Aşama 2 karar kuralı (md. 71c onaylı program) **aynen uygulandı** ve §10'a yazıldı; kaldırılması ancak sapma kartıyla (Seviye 3) olur. AÇIK-1/2'deki test sayımı bu kurala göre yeniden yazıldı. | §2, §10.1, AÇIK-1/2 |
| D-3 | AÇIK-2'de md. 71c / 71e kayıt sözlerinden sapan seçenek "**md. 71c/e'yi değiştirir**" diye etiketlendi; iki söz tırnakla verildi. Sürüm 0'daki "58b'nin lafzına en yakın" gerekçesi **geri çekildi** ve düzeltildi (58b "sonra gelen kart"tan söz eder; Aşama 2, 3 ve ELS yeni kart değil, onaylı programın parçalarıdır). Eğilim sürüm 0'daki "her aşama ayrı aile" seçeneğinden (sürüm 1 kartında "yalnız Aşama 1") "α harcama"ya döndü (sürüm 1.1, Y-3: harf yerine ad). | §2, AÇIK-1/2 |
| D-4 | V-3 (kırılgan) V paketinden çıkarıldı; md. 72q emsaliyle ayrı Seviye 3 kart oldu (AÇIK-9). | §2, AÇIK-9 |
| D-5 | AÇIK-5 (c) "yalnız iskelet" **kaldırıldı** (md. 83a'yı düşürüyordu). İskelet (md. 79) ve dişli (md. 83a) kolları karar gereği koşulur; kart yalnız ham kolu soruyor (Seviye 2). K2 satırına "md. 83a gereği" yazıldı. | §3.2, AÇIK-5 |
| D-6 | Güç ve kapı ölçümünün B'si tek anlamlı: **B_güç = 99** (AÇIK-1/2'de "payda = program" seçilirse 999); gerçek koşu B = 999. B = 99 ile ölçülen güç "tutucu kestirim" diye raporlanır (M4). | §7.2, §8.1, §8.3 |
| D-7 | Bütün örnek Arapça metinler `betikler/metin_taban.py` `metin()` çıktısından **ham bayt** olarak kopyalandı (NFC yapılmadı); belge yazılırken bayt eşitliği denetlendi (§11.3 madde 7). | §9.1, kartlar |
| D-8 | 0,80 eşiğinin kökeni etikete girdi: değer Aşama 0 tablosu görüldükten sonra seçildi (md. 78, "aranırken bulundu"); yalnız §8.3 ölçümüne göre "önceden". | §8.1 |
| D-9 | Körlük beyanına dört eksik eklendi (bits / p0110 / ritim_kod alanları; Mod C / `kuran_v22.html` depoda yok → denetlenemedi + kullanıcıya tek satır soru; "43 harf / satır" totolojisi; Okuma 1 fâsıla bilgisi ve §9.1 için "okurken fark edildi" etiketi). AÇIK-6'ya "örnek yok" gerekçesi yazıldı ve kart üç eksenden ikiye indi (B artık AÇIK-1/2'den türetilir). | §9.1, §11, AÇIK-6 |

**Denetçi — önerilen (D-10…D-13):**
| No | Ne yapıldı / neden | Yer |
|---|---|---|
| D-10 | **Uygulandı.** `sure_sn` SHA'ya giren çıktıdan çıktı; ayrı `<ad>.gunluk.json`'a yazılıyor. Aynı tohumla iki koşu bayt bayt aynı çıktı verdi (§16.2). | betik, §16.2 |
| D-11 | **Uygulandı.** §6'ya "bilinen sınır" (tek havuzlu model sûreler arası heterojenliği taşımaz); kapıya heterojen sentetik kol (γ 0,15 / 0,3) girdi (M2, M7); AÇIK-6 "sûre başına model" seçeneğinin artısı karta yazıldı. | §6.1, §8.2, AÇIK-6 |
| D-12 | **Uygulandı.** B-2 (0,075); B-3 (ham ile ana farkı: +25 harf ilk ayetler, −2 harf dişli → 322.581 + 25 − 2 = 322.604); B-4 (betiğe `S2_ELS_atlama` şeması: atlama orandan bağımsız, yazılı tanım §8.3); B-6 (B artık AÇIK-1/2'ye bağlı tek tablo); §3.1 iskelet akışının API kip adı `"iskelet"`. | §3, §6.1, §7.2, §8.3, betik |
| D-13 | **Uygulandı (birleştirme).** AÇIK-1 ve AÇIK-2 tek Seviye 3 kart: AÇIK-1/2. Birim "havuzlu tek test" olarak sabit öneriliyor; sûre sûre ve sınırsız birim kartta seçenek değil, gerekçesi yazılı (kullanıcı isterse ayrıca açılır). | §4, AÇIK-1/2 |

**Matematikçi (M1–M10):**
| No | Ne yapıldı / neden | Yer |
|---|---|---|
| M1 | **Yeni açık nokta AÇIK-7 (D_MIN), Seviye 3** (md. 78'in onayladığı T3 tanımını değiştirir). Çatal notu aynen taşındı. Betiğe `t3_A_dmin` eklendi; **varsayılan yok** (`--dmin` zorunlu; Kur'an kipi kapalı). D_MIN = 1 ⇔ T14 `t3_A` (öz-sınama fark 0); matematikçinin `t3_A_dmin`'iyle 150 rastgele girdide fark 0. Kart sırası: AÇIK-7, AÇIK-4'ten önce. | §5.1, AÇIK-7, betik |
| M2 | **Uygulandı.** Basamak mekanizması §6.1 "bilinen sınır"a; heterojen kol kapıya; boy tabakalı ara yol AÇIK-6'da not. | §6.1, §8.2 |
| M3 | **Kısmen.** (1) ağırlık notu §5.2'ye; (2) güç cümlesi biçimi §8.4'e; (4) ≥ 101 gerekçesi "sadelik" oldu; (6) parametrik bootstrap notu §6.2'ye. (3) bileşim kayması onarımı **uygulanmadı**: matematikçinin kestirimi SS(c_d)'nin ≈ %1'i, kendisi "zorunlu değil" diyor; onarım çiftlerin ≈ %3'ünü atar ve T14 birebirliğinden bir fark daha açar. (5) değişiklik istemiyor. | §4, §5.2, §6.2, §8.4 |
| M4 | **Uygulandı.** Karar kuralı genel biçim: α_T3 = 1/q, (r + 1)·q ≤ B + 1 ("m" yerine "q, α ağırlığı"); betik `karar(r, B, q)`. | §7.1, betik |
| M5 | **Uygulandı.** Aile düzeyi yanlış alarm sütunu AÇIK-1/2'ye; kriptolog eğilimi α harcamaya döndü (matematikçinin iki koşuluyla). | AÇIK-1/2 |
| M6 | **Uygulandı.** "Dışlar" kuralı: tek yönlü %95 Clopper–Pearson alt sınırı ≥ 0,80 (R = 200 → ≥ 170 / 200); R tek değer: 200. | §8.1 |
| M7 | **Uygulandı, iki farkla** (gerekçe §8.2): (i) kapıya D3c (yeni şablon varyantı, parametreleri bu sürümde, sonuç görülmeden yazıldı) eklendi — matematikçinin Ek B.4 şartı; (ii) ölçüt (i) binom üst **%99** (önerideki %95 değil), çünkü 7 koşulda %95 ile yalnız şansla en az bir kapı düşmesi ≈ %30 olur. R0 = 500, B = 99, üç ölçüt; §8.3'teki B = 999 planı kaldırıldı. | §8.2, §8.3 |
| M8 | **Uygulandı.** Tam 8 durumlu yorum tablosu; "uyumlu" yerine "… altında ayırt edilemedi"; kesişim–birleşim gerekçesi (kollar aileye girmez); K5'te çıkarılan ayetin yeri parça sınırı; K6 kapıdan (ayetli sentetik dil D3v) geçmeden 1. satır kullanılamaz; bütün kollar aynı D_MIN. | §9.2, AÇIK-4 |
| M9 | **Uygulandı.** Markov-3'e karşı gerekçe AÇIK-6'ya; eğilim "tek model" aynı. | §6.1, AÇIK-6 |
| M10 | **Uygulandı.** (1) "kalibre olan tek derece" → "uyumlu (kesin değil; 3/40 için %95 aralık ≈ 0,016–0,20)"; (2) = M4; (3) §9.4 yeniden standartlaştırma tanımı yazıldı; (4) = M3; (5) AÇIK-6 ikiye indi; (6) = D-13. | §6.1, §9.4 |

Ayrıca: §13 madde 3'teki "karıştırılmış gerçek iskelet denemesi" sorusu bu turda **sorulmuyor**; dondurma kartıyla birlikte sorulacak (Kur'an harflerini okur; ancak tasarım kesinleşince anlamlı). Kart sayısı kotası için.

---

## §0 Durum

**Durum:** SÜRÜM 4.3 (metin), TASLAK (2026-12-09, kriptolog, Mercek Oturum 25). **DONDURULMADI.** Kur'an verisi üzerinde hiçbir T3 / T4 değeri,
sıklık, otokorelasyon, entropi ya da p değeri hesaplanmadı (§11). Betik `betikler/aile3_t3.py` (sürüm 3.2; ön-kayıt sürüm 3.3, 3.4, 3.5, 4, 4.1, 4.2 ve 4.3'te değişmedi) yalnız sentetik kipte çalışır; Kur'an kipi kapalıdır.
**Sürüm 4.3 (md. 120–123; denetim `rapor_aile3_kapi_1.md` KALIR → kapı-2):** kapı dosyası **kapı-2** (SHA256 `46f666cf…`; Windows'a uyarlandı — spawn, platformdan bağımsız körlük
kancası ve canlılık sınaması, Windows'ta koşan öz-sınama, platform kaydı; Y-1 tam kip ara kayıt dizini düzeltildi; md. 122 içe aktarma yan etkisiz; md. 123 K6 ilk ayet kuralı).
Kapı-2'nin Linux sonuçları kapı-1 ile bayt eşit (denetçi parmak izleri). Kapı-2 **yeniden denetlenmedi**; kapı koşusu **başlatılmadı**.
**Sürüm 4.2 (md. 117–119):** betik iki dosyaya bölündü (md. 119; §3.3): **kapı dosyası** `betikler/aile3_t3_kapi.py` (kapı-1, SHA256 `68e5f4e5…`; kapı + güç + sentetik
öz-sınama; Kur'an verisini okumaz ve okumadığını denetler) yazıldı, **denetlenmedi**, kapı koşusu **başlatılmadı**; Kur'an kipi `aile3_t3.py` sürüm 4'te yazılacak. **md. 117**
(K7 geniş okuma, kullanıcı: "(b) Geniş okuma — 68 ayet"), **md. 118** (kesintide aynı tohumla sürme, kullanıcı: "(a) Kaldığı yerden sürsün"), **md. 119** (kapı erken, kullanıcı:
"(a) Erken başlasın") işlendi.
**Açık nokta kalmadı:** AÇIK-1…AÇIK-12 ve V paketi md. 106–113 ile karara bağlandı (**md. 113**, Kart 9, kullanıcı: "(a) Toplu onay" — V-1…V-8, V-8'in örtük tek null boyutu eki dahil).
Kalan işler dondurma ön şartlarıdır (§17 sonu). **Sürüm 4.1:** **md. 114** (Mod C bilgi sorusu, kullanıcı: "Hatırlamıyorum" → §11.1 madde 9 "belirsiz"), **md. 115** (K5 girdisi,
kullanıcı: "(a) İlk geçiş kalsın" → `nakarat3` · `rol_ilk == "tekrar"`; ön şart 4 TAMAM) ve **md. 116** (K7 ölçütü, kullanıcı: "(b) Orta — 67 ayet"; liste henüz donmadı, ön şart 5
KISMEN) işlendi; matematikçi kart 7'nin bağlayıcı B1–B7 maddeleri tek tanımla yazıldı. Betik sürüm 4 (ön şart 3) henüz yazılmadı; iş planı
`notlar/ekip_masasi/aile3_asama1/kriptolog_surum4_betik_plani.md`.
md. 106 kararları (D_MIN = 1, iki null kesişimi, α_T3 = 0,05, md. 78 güç cümlesi aynen), md. 107 ("md. 28g aynen"; kapıya 8. koşul), **md. 108** (kesişim: iki p + aynı ya da
katı periyot, `kat_P`), **md. 109** (ikinci null: sûre içi, komşu sınıf korumalı karıştırma, `komsu_sinif`) ve **md. 110** (T4h / T4s Aşama 1'de hiç hesaplanmaz;
Markov-2 tek model) ve **md. 111** (ayrıştırma kolları K5 + K6 + K7; K6 kol kapısı D3v; geri çekilme kuralı; K6 güç ≈ 0 uyarısı kayıtta) ve **md. 112** (ham kol K3 koşulmaz; kapı ölçütü (iii)
yalnız raporlanır, kapı kararı (i) + (ii) + V-7; bedel cümlesi §10'da) ve **md. 113** (V paketi V-1…V-8 toplu onaylandı) işlendi. **Kapı 8 koşuldur** (§8.2);
K6 kol kapısı (D3v, k = 9) ana kapının koşulu değildir, düşerse yalnız K6 düşer.
**Kararlar:** `notlar/KARARLAR_okuma_sonu.md` md. 28g · 53d · 58b · 58c · 71c · 71d · 71e · 71h · 72i · 72m · 72q · 77 · 77a · 78 · 79 (79a) · 83 · 83a · 83b · 86 · 89c · 90 · 91c · **106 (106a, 106b, 106c)** · **107** · **108** · **109** · **110 (110a, 110b)** · **111** · **112 (112a, 112b)** · **113** · **114** · **115** · **116** · **117** · **118** · **119** · **120** · **121** · **122** · **123**.
**Kaynak belgeler:** `notlar/AILE3_ASAMA0_rapor.md` (§2.2 öz-vekil, §2.3, §4 K-A3-2, §5 N2 / N5, §6 körlük notu) · `notlar/KRIPTOLOG_TUR3_okuma_modelleri_ve_gizli_mesaj_testleri.md`
(§2.1 T3, §2.8 program) · `notlar/AILE3_metin_tarihci_denetimi.md` · `betikler/aile3_t14_guc.py` (T3 kodu) · denetim `rapor_aile3_asama1_0.md`, `_1.md`, `_2.md`, `_3.md`, `_4.md`, `_5.md`, `_6.md`, `_7.md` · matematikçi kartı 1, 2, 3, 4, 5, 6 ve 7 · dilbilimci kartı `dilbilimci_k7_1.md` (K7 ölçütü) · biçim örneği `notlar/ONKAYIT_K3_H1k2.md`.
**Öncelik kuralı:** Karar defteri bu metinden önce gelir. Bu metindeki her "eğilim" kriptoloğun önerisidir; kararı kullanıcı verir (§15).
**Sıra (sürüm 4.2; md. 119):** §15 açık noktaları (kullanıcı; md. 91c; Tur 1–5 md. 106–116 ile, Tur 6 md. 117–119 ile kapandı; **açık nokta kalmadı**) → sürüm 4.2 metni (bu sürüm)
→ **kapı dosyasının denetimi** (denetçi; rapor KAPI-1 KALIR → kapı-2 (sürüm 4.3) → yeniden denetim) → kapı-2'nin Windows'ta (md. 120) `--ozsinama` rc 0 ve
çapraz platform parmak izi denetimi → kapı dosyasının SHA'sı kayda geçer → **§8.2 kalibrasyon kapısı koşusu** (arka plan; md. 119) ve **aynı anda**
`aile3_t3.py` sürüm 4'ün Kur'an kipi ve K5 / K6 / K7 kollarının yazımı → K7 listesinin denetimi ve dondurulması → betik denetimi → **§8.3 güç ölçümü** (kapıdan sonra) →
dondurma ön şartları (§17 sonu) → **dondurma (Seviye 3)** → **T2'den sonra** tek gerçek koşu (Seviye 3; md. 71c). Kapı dosyası ya da bağımlılıklarından biri kapı koşusundan
sonra değişirse kapı koşusu geçersizdir (md. 119; §13 madde 2b).

---

## §1 Amaç ve kapsam

**Soru:** Kur'an'ın rasm-2 harf akışında, sûre içinde, sabit bir periyotla (P = 2..25 harf) tekrarlayan ve metnin kendi yerel (2. derece Markov) yapısıyla
açıklanamayan bir bileşen var mı? Bu, çok alfabeli (Vigenère tipi) bir şifrenin ya da kısa atlamalı eşit aralıklı bir gömmenin bırakacağı izdir (Aşama 0 §2, şema S1 / S2).

- **Test:** yalnız **T3** (md. 78 (a)), **iki null'a karşı** (md. 106a): öz-vekil Markov-2 (§6.1–6.2) ve sûre içi, komşu sınıf korumalı sözcük karıştırma vekili (§6.3; md. 109);
  karar kesişimdir: iki null'da da p ≤ α_T3 **ve** iki null'un P*'ı aynı ya da biri ötekinin katı (§6.4; md. 108). Aşama 1 ailesinin tek hüküm taşıyan hücresi.
- **T4h / T4s (md. 110a; kullanıcı: "(b) Hiç hesaplanmasın"; md. 78'in "betimleme" ifadesinden kısmi sapma, KARARLAR'daki sapma kaydı):** Aşama 1'de **hiç hesaplanmaz**;
  T4'ün Aşama 3'teki (kontrol korpusu) test hâli kör kalır (md. 106b). Betikte T4 yoktur. Seçilmedi (md. 110a): "betimleme (md. 78 aynen)", "yalnız SHA".
- **T3 tanımı:** d ≥ 1 (D_MIN = 1), md. 78'in onayladığı tanım aynen (md. 106a). Gecikme alt sınırı (D_MIN = 21) seçilmedi (md. 106a).
- **Etiket:** bütün sonuçlar **"Kur'an içi"** (md. 53d). Kontrol korpusu yoktur; "Kur'an'a özgü" hiçbir cümle kurulmaz.
- **Zaman:** **Gerçek koşu T2'den sonra yapılır (md. 71c).** Dondurma ve koşu ayrı Seviye 3 kararlarıdır; oturum başına en çok 1 gerçek koşu (md. 58c).
- **Kapsam dışı:** T15, T7 (Aşama 2), ELS (md. 71e, ayrı sıkı ön-kayıt), T1, T2-IC, T5, T12, T4 testi (Aşama 3), fâsıla sınıfı / `mora` / `harf3` dizilerinde
  spektral analiz (TUR3 §2.1'deki ayet düzeyi kol; bu ön-kayıtta YOK), "19" türü sayı araması (md. 71e: açılmaz).
- **H0 = H0_M ∪ H0_S** (kesişim–birleşim; §6.4): sûre içi rasm-2 harf akışının T3 istatistiği ya aynı akışın kendi 2. derece Markov vekillerinin S'lerinden (H0_M)
  ya da aynı sûrenin sözcüklerinin sûre içinde, komşu sınıf çiftleri korunarak karıştırılmasıyla elde edilen vekillerin S'lerinden (H0_S; md. 109, tanım §6.3) ayırt edilemez.
- **H1 (yön):** S iki karşılaştırmada da gözlenende büyüktür (S = max_P |z_P| iki yönlü bir sapmayı tek uçlu büyüklükle ölçer; p üst uçtan). İki yönlülük gerekli: S1 A_P'yi yükseltir, S2 düşürür (M3.5).

## §2 Aile, α ve payda (md. 58b, 71c, 71e, 106b)

- **Aşama 1 ailesi (md. 106b; kullanıcı: "(c) Her aşama ayrı aile").** Aile 3 programı aşama başına ayrı ailelere bölündü: Aşama 1 (T3) · Aşama 2 (T15, T7) ·
  ELS (md. 71e; kendi ailesi) · Aşama 3 (T5, T2-IC, T1, T12, T4). Her ailenin α'sı 0,05; aileler arasında düzeltme yoktur (md. 58b). Aşama 1 ailesi **tek test** içerir: T3.
  İki null'un kesişimi tek karardır (kesişim–birleşim testi; ek test sayılmaz, α bölünmez; §6.4). T2'nin 1040 paydasına girmez; Aile 2 ve Aile 4 ile arasında düzeltme yoktur.
- Kayıt sözleri: md. 71c — "Ayrı aile: **Aile 3** (payda kuralı md. 58b; T2 1040 paydasına girmez)"; md. 71e (ELS) — "Aile 3 içinde". **İkisi de md. 106b ile değişti**
  (kartta etiketliydi): tek "Aile 3" programı aşama başına ayrı ailelere bölündü, ELS kendi ailesi oldu. Kullanıcıya kartta bildirilen bedel: programın bütününde (dört aile)
  yanlış alarm olasılığı ≤ 0,20 (bağımsızlıkta ≈ 0,185). Her raporda aile sayısı ve toplam test sayısı yazılır (md. 58b).
- "Aşama 1 ailesi", "Aşama 2 ailesi", "ELS ailesi", "Aşama 3 ailesi" bu metinde yalnız betimleyici adlardır; set / aile adı önerisi değildir (set adları Seviye 2, kullanıcı).
- md. 58b "sonra gelen kart yeni aileye": Aşama 1 ailesinin paydası (1 test) dondurmada donar; sonradan gelecek her yeni T3 kolu ya da testi yeni aileye gider.
- Seçilmedi (md. 106b): "α harcama" (T3 0,025, kalan 0,025 sekiz teste), "payda = program" (9 test, T3 ≈ 0,0056).
- **Aşama 1 → Aşama 2 karar kuralı (TUR3 §2.8, md. 71c onaylı program; aynen):** "profil doğal dil sahte metinlerinden ayrılmıyorsa → Aşama 2 yalnız betimleme;
  ayrılıyorsa → hangi ölçüde, Aşama 2'de o ölçünün yerel taraması". md. 106b aileleri ayırdı, bu kuralı kaldırmadı. Bu ön-kayıttaki işlemsel okuması §10.1'de ve **kriptolog yorumudur** (Ö-5);
  kuralın lafzı yalnız tırnak içidir. Kaldırılması ya da değiştirilmesi sapmadır (Seviye 3).
- Duyarlılık (§3.2) ve ayrıştırma (§9.2) kolları paydaya girmez (betimleme / yorum seçici). **Kırılgan (md. 28g; md. 107, kullanıcı: "(b) md. 28g aynen"):** ana kol
  "desteklenmedi" iken bir duyarlılık kolu (K1 iskelet, K2 dişli; ham kol K3 koşulmaz, md. 112a) iki karşılaştırmanın kesişim kararını geçerse sonuç **"desteklenmedi — kırılgan"**
  etiketi alır. Ayrıştırma kolları (K5–K7) tetiklemez. Etiket hüküm değildir, paydaya girmez, §10.1'deki Aşama 2 kuralını değiştirmez (kriptolog yorumu; dondurma kartıyla onaya).
  Tek karşılaştırmada geçme etiket doğurmaz. K1'in iki null'u kapıda 8. koşulla (D3c iskelet izdüşümü) sınanır (§8.2); 8. koşul düşerse kapı düşer (kullanıcıya dönülür).
  Seçilmedi (md. 107): "md. 72i + 72q (a) uygulaması", "yalnız iskelet tetikler". Seçilmedi (md. 112a): ham kolun koşulup etiketi tetiklemesi ("(b)") ya da yalnız
  betimleme olarak koşulması ("(c)").

## §3 Taban

### 3.1 Ana taban (md. 79, 83, 83a, 83b, 86, 90)
Ana akış = `tablolar/aile3_parmak_2.json` **ana rasm-2** akışı: `betikler/metin_taban.py` `tum_ayetler("ana")` (md. 83 kural 1: ilk ayetler `ar` eksi besmele;
md. 83a + md. 86: 12:39 / 12:41 dişsiz, tatvîlsiz proje kodlaması) → donmuş `aile3_taban.rasm2_tokenlar` (28 tip). md. 83b: بعدما bitişik (harf akışı etkilenmez).
md. 90: harf = rasm-2 token uzunluğu → T3'ün harf akışı md. 90 harf tanımıyla aynı birimdir.

| Dosya / akış | SHA256 |
|---|---|
| `tablolar/aile3_parmak_2.json` | e53bab7ce8ceab99ff071e880de64e598f197fa292c2aa479408c6167b58fb1d |
| ana rasm-2 akışı (`akis_sha("ana","rasm2")`) | abd31f92287f97b602b21a5c99fe961f6d9fea020a599463f54f44b9a5d34d78 |
| ana konumlu iskelet akışı (`akis_sha("ana","iskelet")`; API kip adı `"iskelet"`) | 32e89655c4a4978582418ee2cc0a0a5d274cef95690fbfd4b9aeb32312e00deb |
| dişli rasm-2 akışı | 7b7ac07aa2937810ad077e45b2458a44a5f595887949770ee17e2aae659cb7c7 |
| dişli konumlu iskelet akışı | 7cdfcfd46ce4607d3c633392ef80b793f24e15a51e39b9a97110358cffb9b216 |
| ham kol rasm-2 (md. 79; `aile3_taban.kuran_akis()`; **koşulmaz, md. 112a** — SHA yalnız kayıt) | 3821491dcb9ccdedca03e900662cd900daefccb83e9a0964712f8fb34314a2a2 |
| ham kol konumlu iskelet | 9bc5c619067377a265e52945e8b01a51acd9fa257348bc941f75a4e4e00f1aed |
| birleşik metin ana / dişli | 9d071b4bdd6e585b140694cfa7236aff762e48dd4396775116bdb911095f32d8 / 4e94bccfdc8ed4440eef332235857fde7161033078ce52c3ff545529552b352b |
| `tablolar/aile3_parmak.json` (md. 79a) | 61097225c38df9f697e86e6cb58189a6b22ce133dfa1735d2e2be3ac36374ac2 |
| `tablolar/aile3_donusum.json` (sürüm 3: `rasm2_alfabe` ve `iskelet` alanları 8. kapı koşulunun eşlemesi; §8.2) | 2853580ddc97265037e76a5f43fa11ccad75429503810e118faaddb52c3ff683 |
| `betikler/aile3_taban.py` | 1ab258a59a7a458fefac4950add6ffecce1c37c009776bdd4299b9286c8d861d |
| `betikler/metin_taban.py` | 5b83779acbe0099877d96e0ef0c72ca5cf10455970981e31a7374389349b4eeb |
| `tablolar/metin_duzeltme.json` | 600b486091d5376a830aa94843454a7a3abbb0f3efaa9839d7de0fc9e60498bc |
| `veri/kuran_veri.json` | 64f9f07d28ae0eeed7bf2dae076713c0602e8003b365ac4635621bd8e5761853 |
| `betikler/aile3_t14_guc.py` (T3 kodu kaynağı) | 1e8b2cf0caa58e7e5ec548b32a6c65ad84cc1cd40e1275c9cad0059f75cd2a31 |
| `ciktilar/aile3/t14_guc.json` (Aşama 0 güç tablosu) | 5765b7b0a06c76cd509140afebc3a982012d1968f6e19658cfd88abf84286ce9 |
| `tablolar/nakarat_katmani.json` (§9.2 K5 girdisi; md. 115: `nakarat3` · `rol_ilk == "tekrar"`) | e77b7c407f5dc31a16b55f17b23a5a9adbd177e1df075fbf02dd32572acbd1f2 |
| `betikler/aile3_k7_liste.py` (§9.2 K7 listesini üreten dilbilimci betiği; md. 116; dondurmada yeniden doğrulanır) | 00f83fe9fed9a4fd13a4543c4abb2a74ae20e00fc73dee45bb05b5a4904bb878 |
| `tablolar/aile3_k7_liste_TASLAK.json` (K7 taslağı, `liste` = (b), 67 ayet, md. 117 öncesi; **Kur'an kipinde kabul edilmez** — donmuş liste `aile3_k7_liste.json`, §9.2) | fc097bb315cd4f545be4b1e3e2bc0f595abf655b6baf39f89cc199579f131a51 |
| `notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik/d3.json` (V-8 Δz_P kaynağı, `z_ort_P2..25`; B3) | 625e5d589aa91545ce13bc7e3522c6f99250a8930927acd5ece238be56458ebc |
| `notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik/d3b.json` (V-8 Δz_P kaynağı, `z_ort_P2..25`; B3) | 4a3b2ce925c7ffad5668a181c282c0d270130286fbd4117ddb6e74db81b16830 |
| `betikler/aile3_t3.py` (sürüm 3.2 iskelet; iki null, koşulamadı kuralı (tam eşitlikle), komşu sınıf kipi, karar sabitleri `KARAR_KESISIM` / `KARAR_KARISTIRMA` (md. 108 / 109); sürüm 4'te Kur'an kipi dosyası olur, §3.3; dondurmada yeniden yazılır) | 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22 |
| `betikler/aile3_t3_kapi.py` (kapı dosyası, **kapı-2**; md. 119, 120, 122, 123; §3.3; kapı-1 `68e5f4e5…` denetimde KALDI (rapor KAPI-1); kapı-2 **yeniden denetlenmedi** — değişirse yeni SHA buraya yazılır; kapı koşusunun SHA'sı kapı çıktısındadır; md. 122 ile Kur'an koşusunun da bağımlılığı) | 46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4 |
| `requirements_kapi.txt` (kapı ortamı: numpy==2.5.3, scipy==1.18.1; §12; md. 120) | ‹parmak izine dondurmada› |
| `tablolar/aile3_k7_liste.json` (§9.2 K7 **donmuş** liste; md. 116 + md. 117, 68 ayet; okunan alan `liste[*].ayet`; denetçi rapor K7-1 Z-4) | ‹dilbilimci dondurunca parmak izine› |
| `notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik/mt_sentetik.py` (D3 / D3b / heterojen üreteçleri; kapı için kaynak) | 0d54603dbae5245fb54020c875f284632f4110f417860d2761fcada5bbfc992d |

Gerçek kip, koşudan önce `metin_taban.akis_sha("ana","rasm2")` = abd31f92… eşitliğini ve yukarıdaki dosya SHA'larını denetler; tutmazsa durur.

### 3.3 Betik düzeni — iki dosya (md. 119; kullanıcı: "(a) Erken başlasın"; sürüm 4.2; sürüm 4.3: md. 120, 122, 123)
- **Kapı dosyası `betikler/aile3_t3_kapi.py`** (**kapı-2**, SHA256 `46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4`; kapı-1 `68e5f4e5…` denetimde KALDI): §8.2 kapısı (8 koşul + K6 kol kapısı D3v), §8.3 güç ölçümü, sentetik öz-sınama
  (`--ozsinama`), duman (`--duman`). **Kur'an verisini okumaz:** depo içinde yalnız izinli dosyaları açabilir (bir `sys.addaudithook` kancası öteki her açılışı
  `PermissionError` ile durdurur; `veri/`, öteki `tablolar/` dosyaları, `ciktilar/aile3`'teki öteki dosyalar, `notlar/okuma_metni.json` öz-sınamada denendi, engellendi);
  `metin_taban` / `aile3_taban` hiç yüklenmez; kapı / güç kipinde `aile3_t3.py` ve `mt_sentetik.py` de yüklenmez (her birimden sonra assert).
  **Kancanın yeri ve platform (sürüm 4.3; md. 120, 122; denetim KAPI-1 Y-1, Y-2, Y-9):** kanca, OMP değişkenleri ve bayt kodu ayarı **yalnız** dosya doğrudan koşulduğunda
  (`__main__`: `--ozsinama`, `--duman`, `--kapi`, `--guc`) ve onun spawn işçisinde (`__mp_main__`) kurulur; `import aile3_t3_kapi` **yan etkisizdir** (kanca yok, ortam
  değişmez; içe aktarmada yalnız `aile3_t14_guc.py` SHA denetimiyle yüklenir; öz-sınama 12c alt süreçte gösterir). Yol karşılaştırması platformdan bağımsızdır: depo kökü
  `realpath`; açılan yol `realpath` + `os.path.normcase` (Windows: küçük harf, ters bölü) ile depo köküne göre göreli yapılır, izin kümeleri de normcase'lidir; çözülemeyen yol
  reddedilir. Tam kip ara kayıt dizinleri (`ciktilar/aile3/ara/t3_kapi`, `…/t3_guc`) ve duman dizini izinlidir (Y-1); depo kök dizini açılamaz. Göreli yolda '..' reddedilir;
  göreli yol depo kökü, ataları ve izinli dizinler üzerinden de çözülür (dir_fd ile açılış audit olayında görünmez; Y-9). Her kipte koşu başında ve her işçide **canlılık sınaması**
  yapılır: `veri/kuran_veri.json` yolu yalnız kanca fonksiyonuna verilir (dosya açılmaz); izinli olmayan, Kur'an verisi **olmayan** `notlar/YAPILACAKLAR.md` `open`,
  `io.open_code`, `os.open` (POSIX'te dir_fd ile de) açılmaya çalışılır; kancadan PermissionError gelmezse koşu **durur** (fail-closed; Windows'ta yol çözümü bozulursa kanca sessizce
  açık kalmaz). **Sınırlar (beyan):** kanca kazara okumayı önler, kötü niyetli koda karşı değildir — `ctypes` ile doğrudan sistem çağrısı, başka bir programın alt süreci, depo
  dışındaki kopyalar ve depo dışı bir sembolik bağın altından dir_fd ile açılış kapsam dışıdır.
- **Kur'an kipi dosyası `betikler/aile3_t3.py` sürüm 4** (yazılacak): Kur'an akışları, K5 / K6 / K7 kolları, Tablo A–D, parmak denetimi. **md. 122 (kullanıcı: "(a) Aynı parça
  (içe aktar)"):** T3 çekirdeğini (K6 Markov köprüsü `k6_markov_vekil` dahil) kapı dosyasından **içe aktarır** → kapının sınadığı kod Kur'an'da koşan kodla aynıdır; kapı dosyası
  Kur'an koşusunun da bağımlılığıdır ve kapı koşusundan sonra değişmez (md. 119). Kur'an kipi kendi körlük / kanca düzenini kendisi kurar (kapı dosyasının kancası Kur'an sürecinde
  kurulmaz; kurulsaydı `veri/` açılamazdı — temsilci bulgusu).
- **Çekirdek taşındı, içe aktarılmadı (gerekçe):** `aile3_t3.py` Kur'an kipi yazılırken değişecektir; `mt_sentetik.py` de modül düzeyinde `aile3_t3.py`'yi yükler (satır 9).
  Kapı bu ikisinden birini içe aktarsaydı, Kur'an kipinin yazımı kapı koşusunu md. 119 gereği geçersiz kılardı. Bu yüzden T3 çekirdeği (c_d, A_P, simetrik z, p, karar, Markov-2,
  vekil üretimi, komşu sınıf karıştırma, kesişim kararı) `aile3_t3.py` sürüm 3.2'den, D3 / D3b / het üreteçleri `mt_sentetik.py`'den kapı dosyasına **birebir kopyalandı**;
  öz-sınama 1–2 kopyanın aynı girdide aynı çıktıyı bayt düzeyinde verdiğini gösterir (sürüm 3.2'nin üç karıştırma kipinde `t3_test` dönüşü, `sozcuk_vekil`, `vekil_parca`,
  `sentetik_boylar`; M1'in D3, D3b, het 0,15 / 0,3 metinleri).
- **Kapının bağımlılıkları (bunların dışında hiçbir dosya okunmaz / içe aktarılmaz):** kapı dosyasının kendisi · `betikler/aile3_t14_guc.py` (Aşama 0; D1, D2, `t3_A`, `gom`,
  `akisa`; SHA §3.1; içe aktarılmadan önce SHA'sı denetlenir) · `tablolar/aile3_donusum.json` (8. koşulun harf → iskelet eşlemesi) · `notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik/d3.json` ve `d3b.json`
  (V-8 (b) Δz_P). Hepsinin SHA'sı kapı ve güç çıktısının `yapilandirma.bagimliliklar` alanına yazılır (§13 madde 2b). Öz-sınama ayrıca `aile3_t3.py` (3.2) ve
  `mt_sentetik.py`'yi yalnız sadakat karşılaştırması için, SHA denetimiyle yükler; bunlar kapı koşusunun bağımlılığı değildir.

### 3.2 Duyarlılık kolları (betimleme; paydaya girmez)
| Kol | Tanım | Sembol | Dayanak | Durum |
|---|---|---|---|---|
| K1 iskelet | ana metin, konumlu iskelet (18 sınıf) | 19 (18 + boşluk) | md. 71d, 77a, 79 ("duyarlılık kolu") | **koşulur (md. 79 gereği)** |
| K2 dişli | 12:39 / 12:41 eski dişli biçim, rasm-2 | 29 | md. 83a ("eski dişli biçim duyarlılık kolu") | **koşulur (md. 83a gereği)** |
| K3 ham | md. 79 ham kolu (düzeltmesiz `ar_saf`) | 29 | md. 79, 83 | **koşulmaz (md. 112a; kullanıcı: "(a) Koşulmasın")**; seçilmedi: "(b) koşulur, kırılgan tetikler", "(c) koşulur, yalnız betimleme" |
K3 ile ana arasındaki fark: 13 ilk ayette +25 harf (md. 83) ve 12:39 / 12:41'de −2 harf (diş; md. 86) → 322.581 + 25 − 2 = 322.604 (denetim B-3).
Kollar ana kolla aynı tasarımı (birim, D_MIN = 1, iki null, kesişim kuralı `kat_P` (md. 108), komşu sınıf korumalı karıştırma (md. 109; sınıf kolun kendi sembolleriyle, §6.3), B, tohum şeması) kullanır. K1 / K2
kesişim kararı "kırılgan" etiketini tetikler (md. 107; §2); K3 koşulmadığı için betikte ham kol kodu yazılmaz (md. 112a).

## §4 Birim, kesme ve sûre seçimi

- **Akış:** her sûre için, ayetler mushaf sırasıyla, rasm-2 tokenları arasına tek boşluk sembolü konarak 29 sembollü akış; ayet sınırı ayrı bir sembol değildir.
  T3 yalnız harfler üzerinde çalışır (boşluklar atılır); boşluk yalnız Markov vekil modelinde bulunur (T14 ile aynı).
- **Sûre sınırında kesme:** hiçbir c_d çifti iki sûreye yayılmaz (Aşama 0 §1; TUR3 §2.1). 1:1 (besmele ayettir) dahil; öteki sûre başı besmeleleri `ar_saf`'ta yok.
- **Birim (md. 106b ile; kartta sabit öneriydi, itiraz yok): havuzlu tek test** — eşiği geçen bütün sûrelerin parça içi çiftleri tek c_d'de toplanır (§5.2); tek S, tek p. Sûre başına S ve P*
  yalnız betimleme (§9.4). İki null aynı parça kümesini ve aynı havuzlu c_d'yi kullanır. Kartta seçenek olmayan birimler ve gerekçe: **sûre sûre test** (≥ 2000 harf, m = 46; her sûrede güç düşük, B ≥ 919; matematikçi ve kriptolog
  önermiyor) · **sınırsız tek akış** (113 yapay birleşme noktası; Aşama 0 §1 ve TUR3 kesme kararına aykırı). Kullanıcı isterse ayrı kartla açılır.
- **En az boy eşiği: ≥ 101 harf** (104 sûre, harflerin 0,998'i). Gerekçe **sadelik** (her d = 1..100 her sûrede tanımlı); havuzlamada tanımlılık için eşik gerekmez,
  "hepsi" ile farkı harflerin ≈ %0,2'si (M3.4). Yapısal sayım (yalnız `tablolar/turetilmis_md83.json` `harf_top`; §11.3): toplam **322.604** harf.

  | Eşik (harf) | Eşiği geçen sûre | Kapsanan harf oranı |
  |---|---|---|
  | ≥ 101 | 104 | 0,998 |
  | ≥ 200 | 93 | 0,993 |
  | ≥ 1000 | 68 | 0,949 |
  | ≥ 2000 | 46 | 0,855 |
  | ≥ 5000 | 20 | 0,578 |
  | ≥ 10000 | 7 | 0,327 |

## §5 İstatistik

### 5.1 T3 tanımı (TUR3 §2.1; Aşama 0 §2; `aile3_t14_guc.py`; md. 78, md. 106a)
- c_d = P(x_t = x_{t+d}), d = 1..100 (DMAX = 100), parça içi havuzlu (§5.2).
- P = 2..25 (PMAX = 25) için A_P = ort_{d = kP, D_MIN ≤ d ≤ 100} [ c_d − ort{ c_e : e ∈ [d−3, d+3], D_MIN ≤ e ≤ 100, e ≠ d, e mod P ≠ 0 } ], **D_MIN = 1**.
  **md. 106a: d ≥ 1 kalır** (md. 78'in onayladığı T14 tanımı). D_MIN > 1 seçilmedi (md. 106a, "D_MIN = 21"). `t3_A_dmin` kodu ve `--dmin` (1..25 denetimiyle) yalnız
  sürüm 1 duman çıktılarının yeniden üretimi için kalır; varsayılan 1. Kur'an kipinde D_MIN = 1 sabittir (assert; §13).
- z_P = (A_P − ort_P) / ss_P; ortalama ve ss **her null için ayrı**, gözlenen + o null'un B vekilinin ortak kümesinden (simetrik standartlaştırma, ddof 1).
- **S = max_P |z_P|** her null için (S_M, S_S); betimleme olarak P* = argmax_P |z_P| ve işareti (P*_M, P*_S).
- Kod: `aile3_t3.py` `t3_A_dmin(c, D_MIN)`; D_MIN = 1'de T14 `t3_A` ile birebir (öz-sınama fark 0,0).

### 5.2 T14 kodundan farklar (açıkça)
1. **c_d parça içi havuzlu:** c_d = Σ_s eşleşme_s(d) / Σ_s (n_s − d). Tek parçada `c_havuzlu` ≡ `otokor` (fark 0,0). Sûre s'nin ağırlığı boyla orantılıdır: en uzun 7 sûre
   çiftlerin ≈ %33'ünü, en uzun 20 sûre ≈ %58'ini taşır (yapısal; M3.1). Yalnız kısa sûrelere yerleşmiş bir şema havuzda kendi harf payı kadar ρ üretir.
   Havuzlu c_d anahtardan ve evreden bağımsızdır; farklı periyotlar sinyali seyreltir (M3.2). d'ye bağlı bileşim kayması ihmal edilir (M3.3; onarılmadı, gerekçe günlükte).
2. **p tanımı:** p = (r + 1)/(B + 1), r = #{b : S_b ≥ S_0 − tol}, tol = 1e-9·max(1, |S_0|); eşitlik gözlenen aleyhine. B = 19'da T14'ün "S_0 > max S_b" kuralıyla
   aynı karar (öz-sınama 2000 / 2000; yalnız S_b'nin S_0'ın tol kadar altında olduğu ölçüsü sıfır durumda ayrışır).
3. **Vekil boyu:** her sûrenin vekili o sûrenin **harf** boyuna eşit (denetim N2).
4. **Model havuzu:** bütün ana akışın parça içi üçlülerinden tek model (§6.1; md. 110b, kullanıcı: "(a) Tek model").
5. **İki null** (md. 106a; §6.3–6.4). D_MIN = 1 olduğu için T14 tanımından fark yok.

## §6 Null'lar: öz-vekil (Markov-2) ve sûre içi sözcük karıştırma vekili (md. 106a)

### 6.1 Markov-2 modeli (birinci null)
- **2. derece Markov, 29 sembol** (iskelet kolunda 19). Üçlü sayımlar yalnız sûre içinden; düzeltme T14'teki gibi c + 1e-9 × (tek-sembol sıklığı).
- **Derece seçiminin gerekçesi:** (i) Aşama 0'da öz-vekil null'da kalibrasyonla **uyumlu (kesin değil)** tek derece (T3 yanlış alarm D1 0,05 / D2 0,075, R = 40, B = 19;
  0,075'in %95 aralığı ≈ 0,016–0,20; bu taslağın sûre kesimli duman denemesinde D1 0,05 / D2 0,075, §16.2); (ii) c_d'nin küçük d'deki yüksekliği yerel yapıdan gelir,
  yerel taban ±3 düzgün kısmı çıkarır; (iii) 3. derece: 29⁴ ≈ 707 bin hücre / ≈ 400 bin sembol → vekil metni kopyalar, güç düşer; matematikçi (M9): D3b'deki uyumsuzluk
  d = 12'ye uzanıyor, hiçbir makul derece bunu taşımaz; (iv) 1. derece: sözcük içi yapı eksik kalır.
- **Bilinen sınır 1 — şablon biçimbilimi (M1):** Markov-2 vekil iki harften uzun bağımlılığı taşımaz. Kök-kalıp biçimbilimli sentetik dilde (D3, D3b) şifre yokken
  yanlış alarm 0,37 / 1,00 (matematikçi, R = 30, B = 99). Arapça şablon biçimbilimli bir dildir. **Onarım md. 106a ile ikinci null'dur** (sözcük karıştırma vekili sözcük içi
  yapıyı taşır; §6.3); D_MIN önerisi seçilmedi (md. 106a). Kapı (§8.2) şablon dillerini içerir.
- **Bilinen sınır 2 — sûreler arası heterojenlik (D-11, M2):** gözlenen akış sûre başına farklı zincirlerin karışımıdır, tek havuzlu model ortalama zinciri üretir. Mekanizma:
  c_d farkı d ≤ 2'de ≈ 0, ötesinde ≈ V_b (sûreler arası harf sıklığı varyansı) → küçük d'de bir **basamak**. Sabit düzeyi yerel taban siler; basamak P = 2–5'in ilk katlarına yanlılık sokar.
  Sentetikte (γ = 0,3) yanlış alarm 2/30, ortalama sıra −2,0 SE (hafif liberallik işareti, kesin değil). D_MIN = 1 kaldığı için (md. 106a) basamak Markov null'unda durur
  (basamak d = 2 → 3 arasında; matematikçi N3). Sözcük karıştırma vekili sûre başına harf sıklığını birebir koruduğundan basamağı vekillerinde de üretir, bu yanlılığa açık değildir →
  kesişimde etkisinin sınırlı kalması beklenir (öngörü, ölçülmedi). Heterojen kollar kapıya girer (§8.2).
  Mekkî / Medenî ya da fâsıla rejimi farkının gerçek büyüklüğü ölçülmedi (Kur'an'da ölçülmez; körlük).
- **Model havuzu (md. 110b; kullanıcı: "(a) Tek model"):** Markov-2, bütün ana akışın sûre içi üçlülerinden **tek model**. Seçilmedi (md. 110b): "sûre başına model",
  "Markov-3". Sözcük null'u bu seçimden bağımsızdır. Kapının heterojen koşulları (6, 7) seçimi sınar; kapı sonucu görüldükten sonra model değişikliği sapmadır (§14).
  Kollarda aynı kural kolun kendi akışına uygulanır (§3.2; ayrıştırma kolları §9.2 ortak kural 3).

### 6.2 Markov vekil üretimi
- Her sûre s için B vekil: gözlenen sûrenin ilk iki sembolünden başlar, model sembol üretir, boşluklar atılır, **ilk n_s harfe kesilir**. Vekil sûreler aynı eşik ve parça
  yapısıyla havuzlanır → paydalar Σ(n_s − d) gözlenenle birebir aynı.
- **Kesinlik notu (M3.6):** vekiller gözlenenden kestirilmiş modelden üretilir (parametrik bootstrap); gözlenen ile vekil tam değiştirilebilir değildir, test yalnız asimptotik
  olarak kesindir. Kalibrasyon bu yüzden ampirik ölçülür (§8.2).
- **B:** gerçek koşu **B = 999** (her null; md. 106b, §7.2). Kapı ve güç ölçümünde B = 99 (§7.2, §8.2, §8.3).
- **Tohum:** `numpy.random.default_rng([20261208, 31, kol, s])` (kol ∈ {1 ana, 2 iskelet, 3 dişli, 4 ham, 5 nakarat çıkarılmış, 6 K6 fâsıla korumalı vekiller (md. 111; K6′ seçilmedi), 7 liste çıkarılmış};
  s = sûre no 1..114; hiçbir bileşen 0 değil — numpy `SeedSequence` sondaki sıfırları yok sayar). **Ö-3 (sürüm 3):** betikte son bileşen `t3_test(…, parca_no)` ile verilir;
  Kur'an kipi (sürüm 4) eşiği geçen sûrelerin **sûre numaralarını** geçirir. `parca_no` verilmezse son bileşen eşiği geçen parçalar arasındaki sıra j + 1'dir (yalnız sentetik kip). Bir sûrenin B vekili bu tek akıştan, 250'lik partilerle üretilir.
  Markov tohumu sürüm 1 ile aynıdır (sözcük null'u ayrı akış kullanır, §6.3). `PYTHONHASHSEED=0`. Gerçek kip iki null'un bütün tohumlarının tekilliğini assert eder (K-3 `TohumKaydi` emsali; sürüm 3'te).
  **Kesimli kollar (K5, K7; sürüm 3.3, denetçi rapor 4 Z-1):** tohum beş bileşenli — Markov `[20261208, 31, kol, s, k]`, sözcük `[20261208, 32, kol, s, k]`, k = sûre s içindeki
  **boş olmayan** kesimin mushaf sırasıyla numarası (1, 2, …; ardışık iki çıkarılan ayet arasında ya da sûre başında / sonunda harfsiz kalan aralık kesim sayılmaz, numara almaz;
  sürüm 3.4, denetçi rapor 5 Ö-8); kesimsiz kollarda (ana, K1, K2, K6; K3 koşulmaz, md. 112a) dört bileşen kalır. Betiğin `parca_no` kuralı sürüm 4'te (s, k) çiftine genişletilir
  (tekillik çift üzerinden); sürüm 3.3 betiği değişmedi (§9.2 ortak kural 6).
- Sentetik kip tohumları: metin `[20261208, 90, dil]`, gömme `[.., 91, dil, şema+1, ρ·1000+1, i+1 (, atlama)]`, parça boyu `[.., 92, dil, i+1]`,
  Markov vekili `[.., 93, dil, şema+1, ρ·1000+1, i+1 (, atlama), j+1]`, **sözcük vekili `[.., 95, dil, şema+1, ρ·1000+1, i+1 (, atlama), j+1]`** (sürüm 2); `S2_ELS_atlama` şema no 5.
  Kapı ve güç koşuları için kök bileşen **94** (matematikçinin 777 kökünden bağımsız; Ek B.4); alt bileşenleri §8.2 ve §8.3'te. **Duman kökü 96 (sürüm 4.2):** kapı
  dosyasının `--duman` kipi aynı şemayı kök 94 yerine 96 ile kullanır → duman hiçbir kapı ya da güç birimini hesaplamaz; duman çıktısı kapı / güç sonucu değildir.
- **Tohum bileşenleri, tekillik ve çekiliş düzeni — tek tanım (sürüm 4.1; matematikçi kart 7 B5 ve S7-1; bağlayıcı, kapı koşusundan önce; Kur'an, kapı ve güç kipleri):**
  (1) **Tekillik** assert'i **tam demet** üzerinden yapılır (yalnız son bileşen değil): Kur'an kipinde (31 | 32, kol, s[, k]); kapıda (94, k, alt, i + 1[, j + 1]); güçte (94, k, 11–15, …).
  (2) **Bileşenler** Python `int`'tir ve **1 ≤ bileşen < 2³²** (kök 20261208 dahil); betik her demeti kurarken bunu assert eder. Gerekçe (matematikçi, numpy 2.5.3'te denendi):
  `SeedSequence` float'ı reddeder; 2³² ve üstü iki sözcüğe bölünür (`[1, 2**32]` ile `[1, 0, 1]` aynı akış); sondaki 0 yok sayılır (`[5, 0]` ≡ `[5]`). ρ·1000 + 1 bileşeni
  `round` ile tam sayıya çevrilir (`int(round(ρ·1000)) + 1`). (3) **Parti kuralı:** bir parçanın B vekili kendi tek akışından **250'lik partilerle** üretilir (B = 999 → 250, 250,
  250, 249; B = 99 → tek parti); parti boyu ve parti içi çekiliş sırası kodda sabittir, vektörleştirme değişikliği akışı değiştirir ve betik SHA'sıyla donar. (4) **Skaler çekilişler**
  (D3v ayet boyları dahil; `rng.lognormal(math.log(medyan), lss)`) **tek tek** yapılır; `size=k` ile toplu çekip kesmek yasaktır (akışı ileri sarar, sonraki çekilişleri değiştirir).
  (5) Öz-sınama: yapay bir tohum çakışmasında tekillik assert'inin tetiklendiği denetlenir (kart 7 Öneri 8). Bu kurallar öz-sınamanın kendi iç tohumlarına uygulanmaz (onlar
  sürüm 1–3.2 çıktılarının bayt eşitliği için olduğu gibi kalır).

### 6.3 İkinci null: sûre içi, komşu sınıf korumalı sözcük karıştırma vekili (md. 106a, md. 109; tanım sürüm 2, seçenek (b) sürüm 3; sonuç görülmeden)
- **Karıştırma birimi: rasm-2 token** — ana akışın `aile3_taban.rasm2_tokenlar` tokenları (§3.1; md. 83, 83a, 83b, 86, 90). Token = akışta iki boşluk sembolü arasındaki harf
  dizisi. Bitişik yazılan önekler (و، ف، ب، ل، ال) ve ekli zamirler token'ın içindedir (ör. 33:35'te وَٱلْمُسْلِمَٰتِ tek token); md. 83b gereği بعدما tek token. **Token içi harf sırası korunur.**
  Morfoloji segmenti düzeyi (önekler ayrı birim) önerilmez ve kartta seçenek değildir: segment sınırları rasm-2 akışında yoktur, `veri/morph.txt` hattını harf akışına bağlar.
  **Birim sabit öneri olarak gitti ve itiraz edilmedi (md. 109: "Birim: rasm-2 token (sabit öneri, itiraz edilmedi)").**
- **Kapsam ve kip — KARAR md. 109 (AÇIK-10, Kart 10; kullanıcı: "(b) Komşu tür korunarak"):** her sûrenin tokenları yalnız kendi sûresi içinde, **komşu sınıf çiftlerinin
  sayıları korunarak** karıştırılır (tanım, algoritma, kesinlik aşağıda "Komşu sınıf korumalı karıştırma" alt bölümünde; bağlayıcı tanım odur). Sûreler arası token geçişi yoktur.
  Betik sabiti `KARAR_KARISTIRMA = "komsu_sinif"`; kapı, güç ve Kur'an kipi yalnız bu kiple koşulur. Seçilmedi (md. 109): "(a) sûre içi serbest", "(c) sûre içi, ayet son sözcüğü
  yerinde". Kart dışı kalan "ayet içi" ana null olarak açılmadı (K6'nın sözcük tarafında daraltılmış biçimiyle önerilir, §9.2). Betikte "serbest" yol yalnız sürüm 2 duman
  çıktılarının bayt eşit yeniden üretimi için kalır (komut satırı varsayılanı bu yüzden değişmedi; §16.2). Aşağıdaki "Parçalar", "Harfsiz tokenlar", "İstatistik", "B ve tohum"
  maddeleri seçilen kip için aynen geçerlidir; "Vekil (serbest)", "Kesinlik (serbest)" ve "Neyi taşır (serbest)" maddeleri seçilmeyen (a)'nın tanımıdır, karşılaştırma için kalır.
- **Parçalar ve sınırlar:** parça = sûre; eşik ≥ 101 harf (104 sûre; §4, md. 106b) — Markov null'uyla aynı parça kümesi ve aynı c_d paydaları. 1:1 besmelesi sûre 1'in tokenlarıdır;
  öteki sûre başı besmeleleri akışta yoktur (§4). Hurûf-u mukattaa tokenları (ör. الٓمٓ) sıradan token gibi karıştırılır. Ayet sınırı akışta sembol değildir; "sûre içi serbest"te karıştırmada rol oynamaz.
- **Harfsiz tokenlar:** akışta harf taşımayan token varsa permütasyona girer; düzgün permütasyonda yerleri harf akışının dağılımını değiştirmez (harfli tokenların göreli sırası
  yine düzgün permütasyondur). Betik bunu öz-sınamada boş token'la sınar (§16.2). md. 71d gereği ana akışta harfsiz token yoktur (atılır); kural sağlamlık içindir (Ö-4).
- **Vekil (serbest; seçilmedi, md. 109):** sûre s'nin m_s tokenı için π ~ düzgün permütasyon (numpy `Generator.permutation(m_s)`); vekil harf akışı = tokenların π sırasıyla birleştirilmesi, boşluklar atılır.
  Harf çok-kümesi, harf sayısı n_s ve token çok-kümesi gözlenenle **birebir aynıdır**; c_d paydaları Σ(n_s − d) gözlenenle aynıdır. (Bu üç eşitlik seçilen komşu sınıf kipinde de aynen tutar.)
- **İstatistik:** aynı T3 (d ≥ 1, P = 2..25, DMAX 100, yerel taban ±3; §5.1) ve aynı gözlenen c_d. z_P bu null'un **kendi** B vekili + gözlenenle simetrik standartlaştırılır;
  S_S = max_P |z_P^S|; p_S = (r_S + 1)/(B + 1), eşitlik gözlenen aleyhine (§5.2 madde 2). P*_S karar şartına girer (md. 108: P*_M ile aynı ya da katı; §6.4).
- **B ve tohum:** gerçek koşu B = 999 (Markov null'uyla aynı). Tohum `numpy.random.default_rng([20261208, 32, kol, s])` (kol numaraları §6.2; s = sûre no 1..114, betikte
  `parca_no` ile geçirilir (Ö-3; §6.2); Markov akışı 31 ile çakışmaz; hiçbir bileşen 0 değil); sûrenin B permütasyonu bu tek akıştan sırayla çekilir. Sentetik kip `[.., 95, …]` (§6.2); kapı / güç kök 94 alt bileşenleri (§8.2, §8.3).
- **Kesinlik (serbest; seçilmedi, md. 109 — seçilen kipin kesinliği aşağıda):** Markov null'undan farklı olarak bu null bir **permütasyon testidir**: H0_S ("sûre içinde token sırası değiştirilebilir") altında gözlenen ve vekiller tam
  değiştirilebilir; simetrik standartlaştırma bunu bozmaz → p_S H0_S altında sonlu B'de de geçerlidir. Bu, H0_S'nin doğal dil için doğru olduğu anlamına gelmez (aşağıda).
- **Neyi taşır / neyi taşımaz (serbest; seçilmedi, md. 109).** Taşır: sözcük içi bütün yapı (kök-kalıp şablonu, önek / sonek; md. 106a'nın amacı; 33:35'teki her sözcüğün kendi ال'si ve kendi
  soneki), sûre başına harf ve sözcük sıklığı (sûreler arası heterojenlik; §6.1 bilinen sınır 2), sözcük boy dağılımı. Taşımaz: sözcükler arası bağımlılık (sıfat / isim uyumu;
  33:35'te **komşu sözcüklerin aynı ال ve aynı sonla dizilmesi** — sürüm 2'deki "33:35 türü biçimbilim taşınır" cümlesi bu yüzden yarım doğruydu (matematikçi kartı 3 S1.5);
  tamlama, "inna'llâha …" türü kalıp ifadeler, nakarat ayetlerinin iç sözcük sırası), ayet sonu kafiyesinin konumu (fâsıla; 91:1–3 türü), liste ayetlerinin paralel dizimi.
- **Öngörü (sonuç görülmeden; ölçülmedi; tasarımdan çıkarım + M1'de zaten görülmüş sentetik çıktıların ayrıştırması):** (1) Sözcükler arası doğal düzen sözcük boyunun birkaç katı
  gecikmede c_d'ye girer; (a)'nın vekilinde yoktur → sözcük null'u tek başına doğal dilde liberal olabilir. (2) Sentetik D3b'nin uyum mekanizması (izleyen sözcük `AL` önekini ve
  aynı soneki alır) tam olarak sözcükler arası bağımlılıktır; Markov-2 de taşımaz. Matematikçi (kart 3, S1.4) M1 çıktılarından (`d3.json`, `d3b.json`; yeni koşu değil) D3b − D3
  farkını ayrıştırdı: uyum payı d = 5, 6, 7, 8'de gözlenen c_d'yi Markov vekil ortalamasının +18,2 / +31,1 / +18,6 / +11,5 SS üstüne çıkarır; (a)'nın sözcük vekili bu komşuluğu
  da yok eder → (a) seçilseydi kapının D3b'de, D3c'de (uyum 0,5) ve md. 107'nin 8. koşulunda düşmesi büyük olasılıkla beklenirdi (kesişimin biçimi bunu değiştirmez: uyum tümseği
  iki null'a aynı yerde görünür). **md. 109 ile seçilen komşu sınıf kipinde öngörü (matematikçi kart 4 S2.3, S4-1; ölçülmedi):** D3b'de (i) geçer, (iii) büyük olasılıkla aşılır;
  D3c ve 8. koşulda (iii) büyük olasılıkla aşılır, (i) sınırda; kesişim yanlış alarmı ≈ 0,06–0,07 (sürüm 4, denetçi rapor 7 Ö-20: md. 112b sonrasında (iii) "düşmez", "aşılır"). Kapı yine de karar verir; düşerse tasarım donmaz, kullanıcıya dönülür (md. 106a, md. 109).
  **md. 112b ile (iii) kapı ölçütü değildir** (yalnız raporlanır); kapı kararı (i) + (ii) + V-7. Bu yüzden öngörülen ≈ 0,06–0,085'lik kesişim yanlış alarmı kapıda büyük
  olasılıkla görünmez (bedel §8.2 ve §10'da yazılı).
  (3) Fâsıla (91:1–3) ve nakarat iki null'u da yükseltebilir (komşu sınıf kipi ayet sonlarını yerinde tutmaz; md. 109'da "ayet son sözcüğü yerinde" seçilmedi) → ikisinin de
  ortak kör noktasıdır; ayırma işi K5 / K6'dır (AÇIK-4, Kart 6; md. 111 — K6'nın gücü ≈ 0, §9.2).

#### Komşu sınıf korumalı karıştırma — SEÇİLDİ (md. 109; tanım sürüm 3, düzeltmeler sürüm 3.1; sonuç görülmeden; matematikçi kartı 3 S4-1) — bağlayıcı tanım
- **Amaç:** sözcükler arası yazılı uyumun (komşu sözcüklerde aynı ال, aynı son harf) vekile taşınması; serbest karıştırmanın kesinliği korunarak.
- **Sınıf (önceden donmuş, yalnız token'ın kendi harflerinden, morfolojisiz):** sınıf = (ال_var, son_harf). **ال_var** ⇔ token ا ل ile başlar **ya da** tek harflik bir önek
  (و، ف، ب، ل) + ا ل ile başlar. **son_harf** = token'ın son harfi (28 rasm-2 harfinden biri). Harfsiz token ayrı sınıf (ana akışta yoktur; Ö-4). En çok 2 × 28 + 1 = 57 sınıf.
  Betik `token_sinifi` (kod: ال_var · 64 + son harf; harfsiz −1). Harf indisleri: Kur'an kipinde (sürüm 4) `aile3_taban` rasm-2 tip listesinden karakterle (ا، ل، و، ف، ب) kurulur;
  sentetik kipte `mt_sentetik.py` satır 48'deki indisler (0 ا, 1 ل, 2 و, 8 ب, 9 ف; D1 / D2'nin soyut harflerinde aynı indisler). **İskelet kolunda (K1) ve 8. kapı koşulunda** aynı kural
  kolun kendi sembolleriyle: ال = (A, L) iskelet sınıfları; önek kümesi و، ف، ب، ل'nin iskelet sınıfları (W, F, B, L) — iskelette F ve B başka harfleri de kapsar (bilinen genişleme).
- **Bilinen sınırlar (kriptolog + matematikçi):** كال ve لِلْ… (ل + ال → لل) biçimleri ال sayılmaz; iki harflik soneklerin ilk harfi (ـون / ـين'deki و / ي) sınıfta yoktur ve
  sınıf sözcük boyuna kördür → D3b'nin uyumunun ≈ %85–90'ını taşır, tamamını değil (aritmetik, ölçülmedi; matematikçi kart 4 S2). وال / بال sınıftadır (ال_var = 1); bir harflik
  önek kayması token'ın içinde taşınır (sürüm 3'teki "kayma sınıfta yok" ifadesi yanlıştı; sürüm 3.1). Kapı karar verir.
- **H0_S(b):** her sûrede token dizisi, **ilk sınıfı ve komşu sınıf çiftlerinin sayıları gözlenenle aynı olan** bütün dizilişler arasında değiştirilebilirdir (her biri eşit olası).
  (Komşu çift sayımları ve ilk sınıf, son sınıfı da belirler.) (a)'nın H0_S'sinden dardır (daha az şeyi "rastlantı" sayar).
- **Algoritma (her vekil; betik `komsu_sinif_sirasi`, `token_permutasyonu`):** (1) Sınıf dizisinden çoklu yönlü çizge: her komşu sınıf çifti bir kenar örneği. (2) Son sınıfa
  yönelik **düzgün rastgele son çıkış ağacı**: Wilson algoritması (döngüsü silinen rastgele yürüyüş; her düğümde o düğümün çıkış kenarı örnekleri arasından düzgün seçim); düğümler
  artan sınıf koduyla işlenir. (3) Her düğümün öteki çıkış kenarları düzgün rastgele sıralanır (`Generator.permutation`), ağaç kenarı en sona; son sınıfın bütün çıkış kenarları
  düzgün sıralanır. (4) İlk sınıftan başlanıp her düğümde sıradaki kenardan yürünür → yeni sınıf dizisi (Euler yolu). (5) Her sınıfın tokenları (artan sınıf koduyla) düzgün
  permüte edilir ve yeni dizide o sınıfın yerlerine sırayla konur. (6) Harfler birleştirilir; token içi harf sırası korunur. Kaynak: Altschul ve Erickson 1985; Kandel ve ark. 1996;
  Jiang ve ark. 2008 (uShuffle).
- **Kesinlik:** etiketli Euler yolları ile (son çıkış ağacı, kenar sıraları) çiftleri birebirdir (BEST teoremi); Wilson algoritması etiketli ağaçlar arasında düzgündür; aynı sınıf
  dizisine düşen etiketli yol sayısı Π (çift çokluğu)! ile sabittir → (2)–(4) koşullu küme üzerinde düzgün sınıf dizisi, (5) sınıf içi düzgün → vekil, gözlenenin **T(x) düzey
  kümesi Ω(x)** üzerinde düzgündür (T(x) = token çok-kümesi, ilk sınıf, komşu sınıf çift sayımları; Ω(x) = {y : T(y) = T(x)}). H0_S(b) altında x de Ω(x) üzerinde koşullu
  düzgündür → (x, v₁, …, v_B) Ω(x)'e koşullu i.i.d. → değiştirilebilir; simetrik standartlaştırma bunu bozmaz, p_S sonlu B'de geçerlidir (matematikçi kart 4 S1.2). Sürüm 3'teki
  "yörüngesinde" ifadesi düzeltildi: komşu çift sayımlarını koruyan dizilişler bir grubun yörüngesi değildir; sonuç değişmez.
  Öz-sınama (§16.2): 8 tokenlık bir dizide geçerli 432 dizilişin hepsi görüldü, geçersiz diziliş 0, 30 000 çekilişte ki-kare p = 0,0156 (önceden konan eşik 0,001); sürüm 3.1'de
  aynı dizide dört ek tohumla p 0,40 / 0,93 / 0,34 / 0,83 (denetçi Ö-1). Bağımsız sınamalar: denetçi (rapor 3 §4; altı dizi kaba kuvvetle, 2000 rastgele girdide 0 uyumsuzluk) ve
  matematikçi (kart 4 S1.3; 9 token, p = 0,19).
- **Tohum:** serbest kiple aynı akış ve aynı şema (`[20261208, 32, kol, s]`; sentetik 95; kapı alt 4; güç alt 15). Çekiliş sırası betikteki sıradır (Wilson → kenar sıraları →
  sınıf içi permütasyonlar) ve değiştirilmez; dondurmada betik SHA'sıyla donar.
- **Taşır / taşımaz:** Taşır: serbest kipin taşıdıkları + komşu tokenlarda ال–ال ve son harf–son harf birlikteliği (D3b uyumunun ve 33:35 dizilişinin yazılı izi; sınıf sayısı kadar).
  Taşımaz: sınıfa girmeyen uyum (yukarıdaki sınırlar), komşu olmayan sözcükler arası bağımlılık, tamlama / kalıp ifadelerin sözcük kimliği, fâsıla konumu, nakarat.
- **Bedel (öngörü, ölçülmedi):** vekil gözlenene serbest kiptekinden çok benzer → güç düşebilir; şifre izi sözcükler arası harf çiftlerinden geldiği ve karıştırma bunları yine bozduğu için
  kaybın küçük olması beklenir (§8.3 ölçer). "Sûre içi" lafzına ek kısıt (md. 106a); kullanıcı md. 109'da bu kısıtı seçti.
- **Maliyet:** karıştırma fonksiyonu 6000 tokenlık bir dizide vekil başına ≈ 4,5 ms (yalnız fonksiyon süresi; T3 koşusu değil). Bütün tekrar daha yavaştır (sentetik metin ≈ 10 kat
  token taşır): denetçi duman ölçümü (rapor 3 §4; D2, ρ = 0, R = 2, B = 99, `--kenar-sabit`, metin üretimi dahil, 2 çekirdekli makine) sözcük null'u serbest ≈ 2,7 sn / tekrar,
  komşu sınıf ≈ 10,2 sn; iki null komşu sınıf ≈ 15,9 sn (serbestte ≈ 10,3) → kapı 8 × 500 tekrar (a) ≈ 11 saat, (b) **≈ 18 saat (≈ 1,5 kat)**. Sürüm 3'teki "(a) ile aynı
  mertebede" yanlıştı (Z-1).
- **Sentetik kenar tokenları (S4-3; seçilen kipte, V-6; md. 113 ile onaylandı):** sentetik parçalar harf konumundan kesildiği için ilk / son token yarım olabilir; kapı ve güç koşularında
  parçanın **ilk ve son tokenı yerinde sabit** kalır, karıştırma iç tokenlarda yapılır (betik `--kenar-sabit`; (b)'de iç tokenların komşu çiftleri korunur, kenar–iç çiftleri de
  korunur çünkü iç dizinin ilk ve son sınıfı korunur). Kur'an kipinde kullanılmaz (sûre tokenları bütün).

### 6.4 Kesişim kuralı (md. 106a; α ve B ilişkisi)
- **Karar (md. 106a + md. 108):** "desteklendi" ⇔ **q · (r_M + 1) ≤ B_M + 1 ve q · (r_S + 1) ≤ B_S + 1 ve (P*_M mod P*_S = 0 ya da P*_S mod P*_M = 0)**. Kesir kuralı her null'da ayrı, aynı q ile (md. 106b: q = 20,
  α_T3 = 0,05). B_M = B_S = 999 → r_M ≤ 49 ve r_S ≤ 49. Kapı / güç B = 99 → her ikisinde r ≤ 4 (ulaşılabilir boyut α* = 5/100 = 0,05; §7.2). Betik `karar_kesisim`.
- **α bölünmez:** kesişim–birleşim testidir (H0 = H0_M ∪ H0_S; ret ancak ikisi de reddedince). H0_M doğruysa ret olasılığı ≤ P(p_M ≤ α_T3) ≤ α_T3; H0_S doğruysa
  ≤ P(p_S ≤ α_T3) ≤ α_T3 → boyut ≤ α_T3. Düzeltme gerekmez, ek test sayılmaz (§2); iki p'nin bağımsızlığı gerekmez (aynı gözlenen c_d'yi kullanırlar). Sınır, her null'un
  kendi H0'ı altındaki geçerliliğine dayanır: Markov null'u yaklaşık (parametrik bootstrap, §6.2), sözcük null'u kesin (permütasyon, §6.3). Doğal metin iki H0'ı da sağlamayabilir;
  asıl kalibrasyon kanıtı kapıdır (§8.2).
- **Tek p:** p_∩ = max(p_M, p_S) raporlanır. md. 108 kuralında karar "p_∩ ≤ α_T3 **ve** P*'lar aynı ya da katı"dır (p_∩ ≤ α_T3 tek başına yetmez). Etki: S_M, S_S, P*_M, P*_S ve z işaretleri.
- **Tek null sonuçları:** yalnız bir null'da p ≤ α_T3 hüküm değildir, etiket doğurmaz; betimleme başlığında "Markov-2 vekiline göre …" / "sözcük karıştırmaya göre …" diye raporlanır.
  İki null'da p ≤ α_T3 olup P*'lar aynı ya da katı değilse hüküm "desteklenmedi"dir (md. 108); betimlemede "iki karşılaştırmada ayırt edildi, en belirgin periyotlar ilişkisiz" diye yazılır, etiket doğurmaz.
- **Kesişimin biçimi — KARAR md. 108 (AÇIK-11, Kart 11; kullanıcı: "(c) Aynı ya da katı periyot"):** "iki p + aynı ya da katı P*" (biri ötekini böler; P*_M = P*_S dahil).
  Betik sabiti `KARAR_KESISIM = "kat_P"` (`karar_kesisim(…, "kat_P")`); kapı, güç ve Kur'an kipi yalnız bu biçimle koşulur. Seçilmedi (md. 108): "yalnız iki p" (md. 106a lafzı),
  "iki p + aynı P*". Betikte öteki iki biçim yalnız yeniden üretim ve öz-sınama için kalır. Ek şart ret bölgesini yalnız daraltır → boyut ≤ α_T3 korunur (iki H0'dan biri doğruysa), güç düşebilir. Karşılaştırma için (yapısal aritmetik): P = 2..25'ten
  **birbirinden bağımsız ve düzgün dağılan** iki P'nin aynı olma olasılığı 0,042, aynı ya da katı olma olasılığı 0,174 (Ö-5). Aynı gözlenen c_d'den çıkan P*_M ve P*_S bağımsız ve
  düzgün değildir (null altında P* küçük periyotlara çekilir, §6.1; P ile 2P ortak terim taşır) → gerçek çakışma oranı farklıdır; 0,174 bir yanlış alarm koruma oranı olarak
  okunmaz (matematikçi kart 3 S3). "Katı" ilişkisi geçişli değildir: 7'nin katları 14 ve 21 birbirinin katı değildir (Z-1). Ek şart iki karşılaştırmanın **ortak** kör noktasını
  (uyum, kafiye, nakarat) ayırmaz: orada P*'lar zaten aynı yere düşer. md. 108 kaydındaki sınırlar (kartta söylendi): yanlış alarm ≤ 0,05 yalnız iki karşılaştırmadan biri doğruysa;
  ek şart ortak kör noktaları ayırmaz; 14 / 21 gibi birbirinin katı olmayan iki katı kaçırabilir. Eşitlik durumunda P* = en küçük argmax (numpy `argmax`; betik `_ozet`).
- **Boyut güvencesinin koşulu (matematikçi S1.2, S4-4):** "≤ α_T3" yalnız H0_M ya da H0_S'den **biri doğruysa** geçerlidir. Arapça için ikisi de büyük olasılıkla yanlıştır
  (H0_M'yi biçimbilim, H0_S'yi sözcükler arası bağımlılık bozar); ikisi birlikte yanılırsa sınır yoktur, yalnız sentetik kapı sınar. Bu koşul §10 sonuç cümlesinin yanında basılır.

## §7 p, eşik ve karar

### 7.1 Eşik
- Aşama 1 ailesi α = 0,05 (md. 58b, md. 106b); aile tek test içerir → **α_T3 = 0,05, q = 20**. Seçilmedi (md. 106b): "α harcama" (q = 40), "payda = program" (q = 180).
- Karar tam sayı aritmetiğiyle, **her null'da ayrı**: p ≤ α_T3 ⇔ **(r + 1) · q ≤ B + 1** (betik `karar(r, B, q)`; M4); hüküm iki null'un kesişimi + aynı ya da katı P* (§6.4; md. 108; betik `karar_kesisim(…, "kat_P")`).
  Tek yönlü (üst uç). Etki: S_M, S_S, P*_M, P*_S, z işaretleri, gözlenenin iki vekil dağılımındaki yüzdeliği; "anlamlı" kelimesi tek başına kullanılmaz.

### 7.2 B, q ve karar eşiği (p tabanı 1/(B + 1))
| Koşu | α_T3 | q | B (her null) | Karar (her null'da r ≤) | Ulaşılabilir boyut (her null) |
|---|---|---|---|---|---|
| Gerçek koşu | 0,05 | 20 | 999 | 49 | 0,05 |
| Kapı / güç (B_güç) | 0,05 | 20 | 99 | 4 | 0,05 |
Kesişimin boyutu ≤ 0,05 (§6.4). B_güç = 99'da ulaşılabilir boyut gerçek koşununkiyle aynıdır; B_güç gücü yine **tutucu kestirimdir** (B = 99'da p'nin ve standartlaştırmanın
Monte Carlo gürültüsü gücü düşürür; M4) ve böyle raporlanır.
Program (md. 106b; bilgi için): Aşama 2 ailesi (T15, T7; §10.1'e göre betimleme olabilir) · ELS ailesi (md. 71e; kendi sıkı ön-kaydı) · Aşama 3 ailesi (T5, T2-IC, T1, T12, T4;
**T4 tek test sayılır**, md. 78: "T4 test olarak Aşama 3'e"; T4h / T4s'in ikiye ayrılması o ailenin kendi ön-kaydında). Her ailenin α'sı 0,05 ve aile içi bölüşümü kendi ön-kaydında;
bir ailenin kullanılmayan α'sı başka aileye geçmez.
Not: Aşama 0 güçleri B = 19, α = 0,05, D_MIN = 1, tek metinde ve **tek null** (Markov-2) ile ölçüldü; iki null tasarımına taşınamaz → §8.3.

### 7.3 Hüküm hücreleri
- Tek hücre (ana kol, iki null kesişimi).
- "Koşulamadı": ana akış SHA'sı tutmazsa, eşiği geçen sûre yoksa ya da herhangi bir null'da ss_P = 0 (ya da sonlu olmayan bir standartlaştırma değeri) olan bir P çıkarsa —
  hüküm yazılmaz. **Betik (sürüm 3, Z-3):** o null'un özeti `kosulamadi: True` ve p = r = None; `karar_null` / `karar_kesisim` **None** döner (ne "desteklendi" ne "desteklenmedi");
  sürüm 2'deki NaN → r = 0 → "desteklendi" yolu kapandı. **Sürüm 3.1 (Z-4):** ss_P = 0 ayrıca **tam eşitlikle** denetlenir (bir P sütununun bütün satırları birebir aynıysa
  koşulamadı; `np.ptp(Am, 0) == 0`), çünkü matematiksel olarak sabit bir sütunun ss'si kayan noktada çoğu zaman tam 0 çıkmaz (≈ 10⁻¹⁷). Gerçek koşuda kesişim None ise hüküm hücresine "koşulamadı" yazılır ve kullanıcıya dönülür. Kapıdaki kural §8.2'de.

## §8 Kalibrasyon kapısı, güç eşiği, güç cümlesi

### 8.1 Güç eşiği (denetim N5, D-8; matematikçi M6)
**Köken etiketi:** 0,80 değeri Aşama 0 güç tablosu görüldükten **sonra** seçildi (md. 78: "aranırken bulundu"). Burada yalnız §8.3 ölçümüne göre önceden konuyor.
Bir şema × oran hücresi için "**T3'ün null sonucu bunu dışlar**" denebilmesi için: §8.3 ölçümünde, seçilen tasarımla (birim, eşik, D_MIN = 1, iki null, kesişim biçimi
`kat_P` (md. 108), karıştırma kipi `komsu_sinif` (md. 109), α_T3 = 0,05, B_güç = 99), **kesişim kararının** gücü için, **güç dillerinin
hepsinde** (D1, D2, D3) güç için **tek yönlü %95 Clopper–Pearson alt sınırı ≥ 0,80**; R = 200 → **≥ 170 / 200 başarı** (170 / 200'ün alt sınırı 0,802; 169 / 200'ün 0,797).
**Tek tanım (sürüm 4.1; matematikçi kart 7 B4):** alt sınır = `scipy.stats.beta.ppf(0,05; x, n − x + 1)` (x = 0'da 0), x = kesişim kararının "desteklendi" sayısı, **n = 200**;
koşulamayan güç tekrarı (§7.3) başarı sayılmaz, payda 200 kalır (kapı ölçütü (i) ile aynı mantık). Bu tek yönlü sınırdır; V-8'in iki yönlü aralığı (§8.2) ayrı işlevdir.
`scipy.stats.binomtest(…).proportion_ci(0.95)` iki yönlüdür, V-1'de kullanılmaz.
Biri tutmazsa hücre "bilgisiz". B_güç < gerçek koşu B'si olduğundan ölçülen güç **tutucu kestirimdir** (§7.2) ve böyle raporlanır. Her null'un tek başına gücü betimlemedir.
md. 106c gereği bu kural güç cümlesini değiştirmez; §8.5 tablosunu ve §8.4 çelişki notunu doldurur.
Bu kural §8.3 çıktısı görüldükten sonra değiştirilemez (değişirse sapma, §14).

### 8.2 Kalibrasyon kapısı (önceden; md. 106a ile iki null kesişimi için yeniden yazıldı, md. 107 ile 8. koşul, md. 108 / 109 ile biçim ve kip, md. 112b ile karar ölçütleri; sonuç görülmeden, kapı koşusu yapılmadan)
**Ne sınanır:** §6.4 kesişim kararı, `kat_P` biçimiyle (md. 108) ve `komsu_sinif` karıştırma kipiyle (md. 109); D_MIN = 1, q = 20. Tek null'ların kalibrasyonu kapı kararına
girmez, betimleme olarak raporlanır (Markov null'unun D3 / D3b'de tek başına yanılması md. 106a'nın gerekçesidir ve beklenir). **Kapı bağlayıcıdır.** AÇIK-10 (md. 109) ve
AÇIK-11 (md. 108) seçildi; kapı yalnız bu kip ve biçimle koşulur (betik sabitleri `KARAR_KARISTIRMA`, `KARAR_KESISIM`; sürüm 4 kapı kodu bunları komut satırından değil sabitten alır).
**Kapı 8 koşuldur** (aşağıdaki tablo); başka koşul eklenmez.
**Kapı koşulları (hepsi sentetik; Kur'an'dan eğitilmez; parça boyları sentetik, V-4):**
| k | Koşul | Kaynak | Ne zaman |
|---|---|---|---|
| 1 | D1 | Aşama 0 (`aile3_t14_guc.D1`) | her zaman |
| 2 | D2 | Aşama 0 (`aile3_t14_guc.D2`) | her zaman |
| 3 | D3 | `mt_sentetik.py`, aynı parametreler, kök 94 | her zaman |
| 4 | D3b (sıfat uyumu) | `mt_sentetik.py`, kök 94 | her zaman |
| 5 | D3c | aşağıdaki tanım (sürüm 1.1) | her zaman |
| 6 | heterojen D2, γ = 0,15 | `het_metinler` | her zaman |
| 7 | heterojen D2, γ = 0,3 | `het_metinler` | her zaman |
| 8 | D3c iskelet izdüşümü | aşağıda (sürüm 3) | **her zaman (md. 107)** |

Sürüm 3.1'deki 9. satır (D3v) ana kapıdan çıktı: "ayet son sözcüğü yerinde" seçilmedi (md. 109). **md. 111 ile (Kart 6 (b)) D3v K6'nın kendi kol kapısıdır** (aşağıda "K6 kol kapısı";
koşul no k = 9; ana kapının koşulu değildir, düşerse yalnız K6 düşer). K5 ve K7 yeni null kullanmaz, kol kapıları yoktur (§9.2 ortak kural 7).
**Sözcük null'u sentetik dillerde:** token = iki boşluk arası harf dizisi; sentetik parça başları / sonları harf konumundan kesildiği için ilk / son token yarım olabilir (yarım token
da token sayılır; Kur'an'da sûre tokenları bütündür). **Kenar tokenları (sürüm 3, matematikçi S4-3; V-6; md. 113 ile onaylandı):** kapıda ve güç ölçümünde parçanın ilk ve son tokenı yerinde
sabit kalır (betik `--kenar-sabit`), karıştırma iç tokenlarda yapılır; böylece H0_S yarım token yüzünden bozulmaz. Ayetli kapsam gerekmez ("ayet son sözcüğü yerinde" seçilmedi, md. 109;
sürüm 3.1'deki ayetlendirme kuralı düştü).
**Komşu sınıf kipi (md. 109):** koşul kümesi ayetsiz 8 koşuldur; sınıf tanımı §6.3; sentetik harf indisleri `mt_sentetik.py` satır 48.
**D3c tanımı (sürüm 1.1; değişmedi):** D3 sınıfı, şu değişikliklerle — kök sayısı 2000; işlev sözcüğü oranı 0,25; KALIP ağırlıkları D3'teki sıranın tersi
(13 kalıp aynı, ağırlık listesi ters çevrilir, toplam 1'e normalize); ÖNEK = ("",0,40) ("AL",0,30) ("W",0,12) ("WAL",0,08) ("F",0,04) ("B",0,03) ("L",0,03);
SONEK = ("",0,45) ("WN",0,10) ("YN",0,10) ("H",0,08) ("A",0,07) ("HM",0,06) ("T",0,06) ("NA",0,04) ("K",0,02) ("WA",0,02); D3b'deki uyum mekanizması olasılık 0,5 ile.
**D3c uygulama kuralları (sürüm 1.1, matematikçi N2; değişmedi):** (1) **Dil örneği tohumu:** D3, D3b ve D3c'nin dil örneği (kök harf olasılıkları `kp`,
kök tablosu, 40 işlev sözcüğü) kök 94'ten kurulur: `default_rng([20261208, 94, dil_no, 1000])`, dil_no D3 = 3, D3b = 4, D3c = 5 (1000 metin / vekil tohumlarında kullanılmaz).
`mt_sentetik.py`'nin kök 777 tohumları ve `hash(kos)` tabanlı tohumu kapıda kullanılmaz. (2) **"Kök sayısı 2000":** kök tablosu ve Zipf ağırlığı `(i + 2,7)⁻¹` 2000 kök üzerinden;
öteki her şey (`kp` kuralı, işlev sözcükleri, `fw[0]`) D3 koduyla aynı. (3) **Uyum:** D3b kodu aynen (izleyen sözcük yalnız `AL` önekini ve aynı soneki alır; yeni kök, yeni kalıp), olasılık 0,5.
**D3c'nin bağımsızlık sınırı (Ö-6, N2):** D3c, D3 ile aynı üreteçten ve aynı 13 kalıp ailesindendir; önek / sonek envanteri de aynıdır. Bağımsızlığı ağırlık ve parametre
düzeyindedir, yapı düzeyinde değil (beklenen içerik sözcüğü boyu D3 5,51 → D3c 6,34 harf; matematikçi N2).
**D3c iskelet izdüşümü (k = 8; matematikçi N4; md. 107 ile her zaman; kesin tanım sürüm 3, sonuç görülmeden):** K1 kolunun iki null'unun kalibrasyonu. Kur'an metni okunmaz.
(1) **Metin:** k = 8'in kendi tohumuyla (`[.., 94, 8, 1, i+1]`, parça boyu `[.., 94, 8, 2, i+1]`) üretilen D3c metni (dil örneği D3c'ninki, `[.., 94, 5, 1000]`), 29 sembollü akış.
(2) **Sentetik harf → Arapça harf (sabit tablo):** indis 0–10 `mt_sentetik.py` satır 48'deki adlarla: 0 ا · 1 ل · 2 و · 3 ي · 4 م · 5 ن · 6 ه · 7 ت · 8 ب · 9 ف · 10 ك;
indis 11–27 `tablolar/aile3_donusum.json` `rasm2_alfabe` sırasında bu 11 harf çıkarıldıktan sonra kalan 17 harf, sırayla: ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ق.
(3) **Arapça harf → iskelet sınıfı:** aynı dosyanın `iskelet` alanı (md. 77a, konumlu 18 sınıf): `sabit` tablosu; `konuma_bagli` harfler (ن، ي، ق) token'ın son harfiyse
`sozcuk_sonu`, değilse `sozcuk_ici` (`sozcuk_sonu_tanimi`: rasm-2 token'ının son harfi). Token = iki boşluk arası; yarım son token'ın son harfi akışta göründüğü gibi "sözcük sonu"
sayılır. Boşluk 19. sembol. Eşleme D3c üretildikten sonra, token sınırları değişmeden uygulanır (konum token içi olduğundan izdüşüm ile karıştırmanın sırası sonucu değiştirmez).
(4) **Null'lar:** 19 sembollü Markov-2 (K1 ile aynı model kuralı; vekil tohumu alt 3) ve izdüşüm akışında aynı token sınırlarıyla komşu sınıf korumalı sözcük karıştırma (md. 109;
sınıf kolun kendi sembolleriyle, §6.3; vekil tohumu alt 4; kenar tokenları sabit); karar `kat_P` (md. 108).
**Öngörü (matematikçi kart 3 S1.4, kart 4 S2.3 / S4-1; ölçülmedi):** 8. koşul D3c'nin uyumunu taşır (ا ve ل iskelette ayrı sınıflardır, sonekler kısmen). Serbest karıştırmayla
büyük olasılıkla düşerdi; md. 109'un komşu sınıf kipinde (iii) büyük olasılıkla aşılır (md. 112b ile yalnız raporlanır, kapıyı düşürmez), (i) sınırdadır. Düşerse md. 107'nin
etiketi kalibrasyonu gösterilmemiş bir kola bağlanmış olur — bu durum kapı raporunda kullanıcıya ayrıca yazılır. Geçerse ama (iii) aşıldıysa, K1'in iki null'unun ortak yanlılığı
kapıda karar ölçütü olarak sınanmamış olur; kapı raporunda yazılır (V-8 betimlemesiyle).
**K6 kol kapısı — D3v (md. 111: Kart 6 (b) seçildi → bağlayıcı; ana kapının koşulu değil; koşul no k = 9; tanım sürüm 3.2, kısa ayet rejimi sürüm 3.3, tohum ve çekiliş
sırası sürüm 3.4 — denetçi rapor 5 Z-4; ayet sınırı tek tanımı sürüm 3.5 — denetçi rapor 6 Z-6; sonuç görülmeden, kapı koşusu yapılmadan):**
(1) **Metin:** D3c dili (dil örneği `[.., 94, 5, 1000]`), metin `[.., 94, 9, 1, i+1]`, parça boyları `[.., 94, 9, 2, i+1]` (ana kapıyla aynı kural; parça boyu sonek eklenmeden
önceki harf boyudur).
(2) **Ayet bölütleme ve kafiye (parça j için tek akış `[.., 94, 9, 5, i+1, j+1]`; çekiliş sırası sabit):** (a) **rejim** — akışın ilk çekilişi u ~ U(0, 1) (`random()`); u < 0,5 →
uzun ayet rejimi (medyan 60, log-SS 0,6), değilse kısa ayet rejimi (medyan 25, log-SS 0,5) (sürüm 3.3, matematikçi kart 5 S1.5); (b) **ayet harf boyları ve ayet sınırları (tek tanım,
sürüm 3.5; denetçi rapor 6 Z-6):** harf sayıları boşluksuz ve sonek eklenmeden önceki parça üzerindendir. **Her ayetin L'si önceki (kaydırılmış) sınırdan sayılır** (ilk ayette
parçanın başından); R = o sınırdan parçanın sonuna kadar kalan harf sayısı. R > 0 iken aynı akıştan L = max(8, round(`lognormal(ln medyan, log-SS)`)) çekilir: L ≥ R ise ayet
parçanın sonuna kadar sürer ve R = 0 olur; değilse **ayetin sınırı, ayet başından sayıldığında L'inci harfi içeren token'ın sonudur** (ayet token bölmez) ve R bu sınırdan
sonra kalan harf sayısı olur; bu durumda 1 ≤ R ≤ 7 ise kalan harfler (tokenlarıyla) bu ayete katılır, sınır parçanın sonuna gider ve R = 0 olur. **R = 0 olunca boy çekilişi
durur**; akışın bir sonraki çekilişi (c)'dir. **Boş ayet doğmaz:** her sınır, ayetin başından sonra gelen ve L'inci harfi içeren token'ın sonudur, yani her ayet en az bir
token ve en az 8 harf içerir (parça ≥ 101 harftir, boşluksuz, sonek eklenmeden önce — sürüm 4.1, matematikçi kart 7 Öneri 1; tek ayetlik parçada bütün parça bir ayettir).
**Boy çekilişleri skaler, tek tek** yapılır (§6.2 tohum maddesi (4); matematikçi kart 7 S7-1); boy çekilişi sayısı ayet sayısına eşittir (öz-sınama assert'i).
Ham kümülatif toplamlardan (Σ L) sınır hesaplayıp sonra kaydırmak (denetçinin
(A) okuması) seçilmedi; tanım sonuç görülmeden yazıldı. (c) **kafiye soneki** — aynı akıştan bir çekiliş, < 0,5 → WN, değilse YN (parça başına bir kez); (d) **ekleme** — aynı
akıştan, ayetler sırasıyla, ayet başına bir çekiliş; < 0,8 → sonek ayetin son tokenının sonuna eklenir (son token zaten WN / YN ile bitse de eklenir, ör. …WNWN; bilerek
bırakıldı, sentetikte zararsız — matematikçi kart 6 S3 not 1). **Ayet sınırları token indisiyle tutulur;** (d)'deki sonek ekleme sınırları kaydırmaz; K6 null'larında ayet boyu n_v
sonek eklenmiş boydur (sürüm 4.1, matematikçi kart 7 Öneri 2). Sürüm 3.3'teki "rejim, parçanın alt 5 akışından ilk çekiliştir" ifadesi parça başına akış tanımlamıyordu (alt 5 tekrar
başınaydı; Z-4); parça bileşeni eklendi, (b)'deki token sonuna kaydırma ve artık kuralı sürüm 3.4'te yazıldı (sürüm 3.3'te yoktu); sürüm 3.4'ün "kümülatif harf sayısının ulaştığı token"
ifadesi iki türlü okunuyordu (denetçi rapor 6 Z-6) ve yukarıdaki tek tanımla değiştirildi.
(3) **Sınanan:** K6'nın iki null'u (§9.2; ayet ayet, son 2 harfe bağlanan Markov-2 köprüsü; ayet içi komşu sınıf karıştırma + ayet son tokenı yerinde) `kat_P` kesişimiyle;
vekil tohumları alt 3 `[.., 94, 9, 3, i+1, j+1]`, alt 4 `[.., 94, 9, 4, i+1, j+1]`. Markov modeli (md. 110b tek model; §9.2 ortak kural 3 "kolun kendi akışı") D3v'de
**sonek eklenmiş** akışın parça içi üçlülerinden kurulur (sürüm 3.5; denetçi rapor 6 Ö-13). Parçanın ilk tokenı (yarım olabilir) da yerinde sabittir (V-6'nın ilk token hâli; son token
zaten ayet sonu kuralıyla sabit; sürüm 3.4). R0 = 500, B = 99, ölçütler ana kapıyla aynı: karar (i) + (ii) + V-7, (iii) yalnız raporlanır (md. 112b; iki kapıda aynı).
Düşerse **yalnız K6 düşer** (tablo K5 + K7 ile, K7 listesi de yoksa yalnız K5 ile kurulur, §9.2); ana kapı ve ana hüküm etkilenmez. Şansla düşme en çok ≈ %1,0 (tek koşul; md. 112b
sonrası; üst sınır, matematikçi kart 7 Öneri 3) — **bu yalnız doğru kalibre durumdaki şans payıdır, beklenen düşme olasılığı değildir** (matematikçi kart 6 S1.2): D3v D3c dilinden kurulur ve Markov-2 tarafı
sentetik uyumlu dillerde yanlıdır (md. 106a gerekçesi); bu yanlılık kesişim yanlış alarmını yükseltirse K6 kol kapısının (i)'de düşmesi olasıdır (öngörü; yön ve büyüklük
ölçülmedi). Düşerse Tablo C / D kullanılır.
**Kapı gücü göstermez (matematikçi kart 5 S1.2):** D3v boyutu (yanlış alarmı) sınar; K6'nın sözcük tarafı zaten kesindir. K6'nın neredeyse sıfır gücü (kısa ayetlerde vekil ≈
gözlenen) kapıda görünmez; kollar için güç ölçümü yapılmaz (§8.3).
**Kapı tohum şeması (sürüm 2; sonuç görülmeden):** `default_rng([20261208, 94, k, alt, …])`, k = koşul no (tablo), tekrar i = 0..R0−1, parça j:
alt 1 metin `[.., 94, k, 1, i+1]` · alt 2 parça boyu `[.., 94, k, 2, i+1]` · alt 3 Markov vekili `[.., 94, k, 3, i+1, j+1]` · alt 4 sözcük vekili `[.., 94, k, 4, i+1, j+1]` ·
alt 5 ayet bölütleme (yalnız K6 kol kapısı, k = 9) `[.., 94, 9, 5, i+1, j+1]` (sürüm 3.4, Z-4; sürüm 3.2–3.3'teki parça bileşensiz `[.., 94, k, 5, i+1]` düştü). Dil örneği `[.., 94, dil_no, 1000]` (yukarıda; son bileşen 1000 alt 1–5 ile çakışmaz). k = 8 metni kendi
tohumuyla üretilen D3c metninin izdüşümüdür (dil örneği D3c'ninki, dil_no 5).
**Tekrar:** her koşulda **R0 = 500** null tekrar (ρ = 0), her null için **B = 99** (sıra testi B'den bağımsız düzgün; r ≤ 4 ⇔ p ≤ 0,05, α* = 0,05).
**Ölçütler (md. 112b; kullanıcı: "(c) Yalnız raporlansın"): karar ölçütleri (i) ve (ii), ikisi de tutmalı, + koşulamayan tekrar kuralı (V-7); (iii) hesaplanır ve
raporlanır, kapıyı düşürmez. Her koşulda; ana kapıda ve K6 kol kapısında aynı.**
- **(i) Kesişim kararı sayımı ≤ 37 / 500.** α* = (r_maks + 1)/(B + 1) = 5/100 = 0,05 (ulaşılabilir boyut, Y-4); Bin(500; 0,05)'in %99 üst sayımı 37 (P(X > 37) = 0,0077).
  Kesişimin boyutu ≤ 0,05 olduğundan sınır tutucu yöndedir. (Sürüm 1.1'deki "α harcama" ≤ 18 ve "payda = program" ≤ 7 sınırları seçilmedi, md. 106b.)
- **(ii) p_∩ = max(p_M, p_S) ortalaması ≥ 0,468** (sürüm 1.1 eşiği; kaynağı 0,5 − 2,5 · 0,289 / √500 = 0,46769; bağlayıcı olan yazılı değer **0,468**'dir, md. 113).
  **Tek tanım (sürüm 4.1; matematikçi kart 7 B1):** B = 99'da p_∩ = (r_∩ + 1)/100, r_∩ = max(r_M, r_S) (B_M = B_S olduğu için); ölçüt tam sayı aritmetiğiyle
  **5 · Σ(r_∩ + 1) ≥ 234 · n**, Σ koşulabilen tekrarlar üzerinden, n = koşulabilen tekrar sayısı (V-7); **eşik n'e göre yeniden hesaplanmaz**; kayan nokta karşılaştırması yapılmaz
  (formül değeri ile yazılı değer n = 500'de Σ ∈ [23 385, 23 399] penceresinde farklı karar verirdi). Öz-sınama sınır penceresini (Σ = 23 384 / 23 385 / 23 400) sınar (Öneri 8).
  Null altında iki null'dan biri geçerliyse p_∩ o null'un p'sinden
  stokastik olarak büyüktür → E[p_∩] ≥ (B + 2)/(2(B + 1)) = 0,505 (B = 99). Ölçüt tek yönlüdür (liberalliği yakalar). **Okuma notu (denetçi rapor 2 §4):** max ile (ii) gevşektir;
  iki null birlikte liberal olsa bile ortalama 0,468'in üstünde kalabilir. Kesişimin liberalliğini fiilen ölçen ölçüt (i)'dir; (ii) kapı raporunda "tek null'dakinden zayıf" diye okunur.
- **(iii) Ortak yanlılık — betimleme (md. 112b; kapı kararına girmez).** Her null X ∈ {M, S} ve her P için m_P^X = R0 tekrarda ortalama z_P^X; "yanlı" ⇔ |m_P^X| > **0,179**
  (= 4 / √500; sonuç görülmeden kondu, md. 112b ile betimleme eşiği olarak kalır). **Tek tanım (sürüm 4.1; matematikçi kart 7 B2):** eşik yazılı **0,179**'dur (4 / √500 = 0,17889),
  n < 500'de de değişmez; m_P^X = §5.1 **simetrik standartlaştırmalı** z_P^X'in (gözlenen + o null'un B vekili, ddof 1) **koşulabilen tekrarlar** üzerinden ortalamasıdır; başka z kullanılmaz.
  **Sürüm 4.2 (uygulama, U-5):** (ii)'de ve burada "koşulabilen tekrar" = **iki null'u da koşulan** (kesişim kararı None olmayan) tekrardır; m_P^M ve m_P^S aynı n tekrar üzerinden alınır.
  **"(iii) aşıldı" ⇔ (md. 108 biçimi) bir P'de Markov null'u yanlı ve P ile aynı ya da biri
  ötekinin katı olan bir P′'de sözcük null'u yanlı** (P = P′ dahil). (iii) aşılan koşul **düşmez**; kapı raporunda "(iii) aşıldı" diye yazılır ve V-8 betimlemesi tetiklenir.
  Ölçüt mantığı: kesişim ancak iki null'un yanlılıkları karar kuralının birleştirebileceği yerde buluşursa liberal olur. Seçilmedi (md. 112b): "(a) 0,179 aynen" (kapıyı düşüren
  ölçüt olarak), "(b) 0,5". Seçilmeyen biçimlerin (iii) tanımları ("yalnız iki p": herhangi P ve P′; "aynı P*": aynı P) düştü (md. 108).
  Yapısal not (aritmetik, sonuç görülmeden): `kat_P`'de küçük periyotlar çok periyotla ilişkilidir — P = 2, 2–25'te 12 periyotla (bütün çiftler), P = 3 sekiz periyotla ilişkili;
  Markov null'u P = 2–3'te yanlıysa (iii) "yalnız iki p" biçimine yaklaşır.
**Koşulamayan tekrarlar (sürüm 3, Z-3; §7.3; V-7 — md. 112b ile kapı kararının üçüncü parçası):** bir tekrarda iki null'dan birinde ss_P = 0 / sonlu olmayan değer çıkarsa o tekrarın kesişim kararı None'dır: **red sayılmaz**, ayrıca
sayılır ve raporlanır. Ölçüt (i)'nin paydası R0 = 500 kalır (koşulamayan tekrar "red değil" sayıldığı için bu kapıyı kolaylaştırır) → bu yüzden **bir koşulda koşulamayan tekrar
sayısı > 5 (%1) ise o koşul düşmüş sayılır** (kullanıcıya dönülür). Ölçüt (ii) ve (iii) betimlemesi koşulabilen tekrarlar üzerinden hesaplanır (payda ve sayı yazılır). Beklenti: sentetik
parçalarda (≥ 101 harf, çok token) koşulamama olasılığı çok düşüktür (denetçi; ölçülmedi).
**Betimleme (kapı kararına girmez; aynı çıktı dosyasına yazılır):** her koşulda iki null'un ayrı ayrı p ≤ 0,05 sayısı, ortalama p'leri, m_P profilleri; P*_M = P*_S ve
kat oranları. Tek null sayımları yalnız bilgi içindir; "Markov tek başına geçti / düştü" kapı sonucu sayılmaz. **(iii) aşılan koşulda ek betimleme (V-8; md. 113 ile onaylandı; matematikçi
kart 4 S4-2; md. 112b: "(iii) eşiği aşıldığında yazılır"):** aynı koşulun (i) kesişim oranı Clopper–Pearson %95 aralığıyla ve sözcük null'unun m_P profilinin M1 uyum profiliyle
(Δz_P = ort z_P(D3b) − ort z_P(D3); `matematikci_1_sentetik/d3.json`, `d3b.json`'dan sürüm 4'te, kapıdan önce hesaplanıp SHA'sıyla buraya yazılır) korelasyonu; ayrıca (sürüm 3.5,
matematikçi kart 6 S3 isteğe bağlı ek) iki null'un m_P profillerinden (24 P'nin hepsi; normal yaklaşım, c = 3,0708) her null için **örtük tek null boyutu**. Ölçütler ve eşikler
değişmez; bu betimleme kapı kararına girmez ve kapıdan önce eklenir, sonra eklenmez.
**V-8 tek tanımları (sürüm 4.1; matematikçi kart 7 B3, B4, B7; bağlayıcı, kapı koşusundan önce; üçü de yalnız betimleme):**
(a) **Clopper–Pearson aralığı (B4):** iki yönlü %95; alt = `beta.ppf(0,025; x, n − x + 1)`, üst = `beta.ppf(0,975; x + 1, n − x)`; x = 0'da alt 0, x = n'de üst 1. x = ölçüt (i)'nin
kesişim kararı sayımı, **n = 500** ((i)'nin paydası; koşulamayan tekrar red sayılmaz). V-1'in tek yönlü alt sınırı (§8.1) ayrı işlevdir.
(b) **Δz_P korelasyonu (B3):** kaynak `d3.json` ve `d3b.json`'ın **üst düzey `z_ort_P2..25`** alanıdır (D_MIN = 1, T14 `t3_A` tasarımıyla uyumlu olan; dosya SHA'ları §3.1);
`dmin.dmin12.z_ort` ve `dmin.dmin21.z_ort` kullanılmaz. Δz_P = z_ort_P(D3b) − z_ort_P(D3), P = 2..25 artan sırayla; vektör betik sürüm 4'te kapıdan önce hesaplanır, serileştirme
biçimi betikte sabitlenir ve SHA'sı buraya yazılır — **sürüm 4.2:** serileştirme = 2 ondalığa yuvarlı 24 öğeli liste, `json.dumps(·, separators=(",", ":"))`,
UTF-8: `[0.31,1.09,-1.73,-0.4,5.54,2.71,0.04,-2.89,-2.56,-0.66,0.07,0.59,0.29,-0.2,0.02,-0.51,-0.48,-0.09,-0.1,0.32,0.23,-0.04,-0.44,-0.27]`, SHA256 `2c7a3aee50c321b49a9ae69e29ae1dbbbae5788ecf920fee8309b89b7d92f8da`
(kapı dosyası `dz_vektoru`, sabit `DZ_SHA`; öz-sınama 11 eşitliği denetler; M1 sentetik dosyalarından, Kur'an verisi değil). Korelasyon **işaretli Pearson**, sözcük null'unun m_P^S profili ile Δz_P arasında, **24 P'nin hepsi**; **p değeri verilmez**
(P'ler bağımsız değildir: P ile 2P ortak c_d taşır). Raporda yazılacak betimleme notu: M1'in z'si yalnız vekillerle standartlaştırılmıştır (gözlenen hariç), kapının m_P'si
simetriktir → ölçek ve büyük değerlerde sıkışma farkı vardır; Pearson ölçekten bağımsızdır, sıkışmadan değil. M1 değerleri 2 ondalığa yuvarlı, kök 777, tek null (Markov),
R = 30 (profil başına SE ≈ 0,183, Δz'de ≈ 0,26); bilgi P = 2–10'da yoğundur.
(c) **Örtük tek null boyutu (B7):** her null X için 1 − Π_{P = 2..25} [Φ(c − m_P^X) − Φ(−c − m_P^X)], c = Φ⁻¹(1 − (1 − 0,95^{1/24})/2) = **3,0708** (önceki sürümlerdeki 3,071 bunun
yuvarlağıdır), m_P^X (iii)'teki tanımla. Varsayımlar (raporda yazılır): z_P ~ N(m_P, 1) ve P'ler arası bağımsızlık — ikisi de yaklaşıktır (simetrik z'nin varyansı B/(B + 1);
P ile 2P bağımlı). Çıktı yalnız betimlemedir, (i)'nin ölçtüğü oranın yerine geçmez.
**Kapı çıktısı alanları (denetçi rapor 3 Ö-3):** kapı çıktısı her koşulda `karistirma` ve `kenar_sabit` alanlarını **zorunlu** yazar (sürüm 4 kapı kodu); karıştırma kipi tohum
bileşeni değildir (yalnız biri seçilir), parmak izine (`KARISTIRMA`) girer.
**Ölçüt (iii)'ün rolü karara bağlandı (md. 112b; Kart 12, eski V-9; denetçi rapor 3 §10; md. 109 kaydı):** (iii) yalnız raporlanır; kapı kararı (i) + (ii) + V-7. 0,179 yanlış
alarmı ≈ 0,001 kaydıran yanlılıkları da yakalar (tek P'de ≈ +0,0003; normal yaklaşım, 24 P, c = 3,071; aritmetik); md. 109 ile komşu sınıf kipi seçildiği için (iii)'ün aşılması
büyük olasılıkla beklenir (matematikçi kart 4 S2.3; öngörü, ölçülmedi). **Bedel (md. 112b kaydı; kartta söylendi):** 500 denemeyle (i) küçük kaymaları göremez; kesişimin gerçek
yanlış alarmı 0,065 ise (i)'nin yakalama olasılığı ≈ %18, 0,07'de ≈ %32, 0,085'te ≈ %79; %95'e ≈ 0,096'da ulaşır (Bin(500; p) > 37; aritmetik; denetçi rapor 6 Ö-14, matematikçi
kart 6 S1.1). Öngörülen bölge (≈ 0,06–0,085) (i)'nin kör olduğu aralıktır → bu bölgede kapının "geçti" sonucunun bilgi değeri düşüktür (matematikçi kart 6 S1.2). Sonuç raporu
cümlesi §10'dadır. Rol ve 0,179 betimleme eşiği sonuç görülmeden kondu; kapıdan sonra değiştirilmesi sapmadır (§14).
**Şansla düşme (md. 112b sonrası; sürüm 3.5, denetçi rapor 6 Ö-18; sürüm 4.1'de "en çok", matematikçi kart 7 Öneri 3 ve 5):** doğru kalibre bir kesişimde koşul başına en çok ≈ %0,97 ((i) ≤ %0,77 — boyut 0,05'in altındaysa daha az;
(ii) ≲ %0,21; (iii) artık kapı ölçütü değildir) → kapı 8 koşul (md. 107, md. 109): **en çok ≈ %7,5** (bağımsızlıkla, 1 − 0,9903⁸; birleşim sınırıyla %7,8). K6 kol kapısı (k = 9) ayrı
sayılır: şansla düşme en çok ≈ %1,0; ana kapıyla birlikte en az bir düşme en çok ≈ %8,4 (1 − 0,9903⁹), ama K6 kapısının düşmesi yalnız K6'yı düşürür (§9.2). **Tasarımı durduran
yalnız ana kapının düşmesidir (en çok ≈ %7,5);** md. 113 kaydındaki "≈ %8,4" K6 kol kapısını da sayan ikinci sayıdır. Yüzdeler üst sınırdır: iki null da geçerliyse kesişim
boyutu 0,05'in altında, p_∩ ortalaması 0,505'in üstündedir ((ii) neredeyse hiç düşmez; matematikçi kart 7 S7-2). Bu yüzdeler yalnız şans payıdır;
K6 kol kapısı için beklenen düşme olasılığı değildir (yukarıda, matematikçi kart 6 S1.2). Sürüm 3.4'teki %8,7 / %9,7 (iii) kapı ölçütüyken (Kart 12 (a) altında) geçerliydi.
**Sürüm 1.1'den kalan, değişmeyen:** %99 üst sınır kuralı (7 koşulda %95 ile yalnız şansla en az bir düşme ≈ %30 olurdu), R0 = 500, D3c (matematikçinin Ek B.4 şartı:
kapı en az bir bağımsız şablon varyantıyla sınanır), ölçüt (ii) eşiği. Sürüm 1.1'in "seçilen D_MIN ile" ifadesi md. 106a ile "D_MIN = 1, iki null" oldu.
**Kapı düşerse:** tasarım donmaz; hangi koşul ve ölçütün düştüğü ve betimleme satırları yazılır, kullanıcıya dönülür (md. 72m emsali; md. 106a, md. 109). Yeni tohumla yeniden koşmak
**yasak** (çatal). Kapı sonucu görüldükten sonra karıştırma kipi (md. 109), kesişim biçimi (md. 108), koşul kümesi, ölçütler ya da (iii)'ün rolü ve betimleme eşiği (md. 112b) değiştirilirse sapmadır (§14).
**Sınır:** kapı yalnız sentetik dillere karşı kalibrasyon gösterir; Arapçaya karşı değil. Bu cümle §10 sonuç raporuna girer.
**Maliyet (kestirim):** işlerlik / süre dumanında (D2, R = 1, B = 49, metin üretimi dahil; §16.2) sözcük null'u ≈ 2,9 sn, Markov null'u ≈ 6,5 sn. Matematikçinin ölçtüğü Markov
hızıyla (≈ 6–8 sn / tekrar, B = 99) iki null ≈ 9–12 sn / tekrar (serbest kip). **Seçilen komşu sınıf kipinde (md. 109) süre ≈ 1,5 kat** (denetçi duman ölçümü, rapor 3 §4;
D2, B = 99: iki karşılaştırma ≈ 16 sn / tekrar, serbestte ≈ 10 sn) → **kapı 8 × 500 ≈ 18 saat** tek çekirdek (§6.3). K6 kol kapısı (md. 111) ≈ 2,5–3 saat ek (kestirim; öngörü, ölçülmedi) → toplam ≈ 20–21 saat.
Sürüm 3'teki "Komşu sınıf kipi süreyi değiştirmez" yanlıştı (Z-1). Arka plan koşusu.
**Maliyet — sürüm 4.2 duman ölçümü (kapı dosyası `--duman`, kök 96, R = 2, B = 99, 2 işçi, 2 çekirdekli makine; metin üretimi dahil; kapı sonucu değildir):** koşul 1–8'de
tekrar başına ≈ 11–16 sn (ort. ≈ 13,5), K6 kol kapısında (k = 9) ≈ 33 sn → 8 × 500 × 13,5 + 500 × 33 ≈ 70 500 birim-sn → **2 çekirdekte ≈ 10 saat** (tek çekirdekte ≈ 20 saat;
kestirim). Sürüm 3.4–4.1'deki ≈ 20–21 saat tek çekirdek kestirimiyle uyumlu.
**Kapı metinleri — uygulama tanımı (sürüm 4.2, U-3; sonuç görülmeden):** her tekrar kendi tohumlarıyla bağımsız üretilir. **k = 1, 2:** Aşama 0 dil örneği (`aile3_t14_guc.D1()` /
`D2()`, kendi sabit tohumlarıyla), metin `uret(1, alt 1)`; parça boyları `aile3_t3` `sentetik_boylar` kuralıyla (114 log-düzgün ağırlık alt 2'den, toplam = metin harf sayısı),
≥ 101 harflik parçalar. **k = 3, 4, 5, 8, 9:** M1'in `d3_metinler` gövdesi: parça boyları M1 `boylar_` (114 parça, N_HARF, ≥ 101) alt 2'den; her parça sözcük sözcük alt 1'den,
n'inci harfte kesilir. **k = 6, 7:** M1 `het_metinler(1, γ, ·)` gövdesi; parça boyları alt 2'den, gerisi alt 1'den. D3b / D3c'nin uyum durumu (bekleyen ikinci sözcük) **her tekrarın
başında boşaltılır** (tekrarlar birbirinden bağımsız; sürdürmede bayt eşitlik için gerekli); tekrar içinde parçadan parçaya M1'deki gibi taşınır. Dil örneği süreç başına bir kez kurulur.
**Kapı dosyası ve kesinti (md. 118, md. 119; sürüm 4.2):** kapı `betikler/aile3_t3_kapi.py --kapi` ile koşulur (§13 madde 2; ayrı SHA, bağımlılık listesi ve geçersizlik kuralı §13 madde 2b).
Koşu kesilirse aynı komutla, aynı tohumlarla, ara kayıttan kaldığı yerden sürer (§13 madde 2a); bu "yeni tohumla yeniden koşma" değildir. Yapılandırma ya da tohum eşleşmezse koşu durur
ve kullanıcıya dönülür (V-7 aynen: yeni tohumla yeniden koşma yok).

### 8.3 Güç ölçümü (yalnız sentetik; kapıdan SONRA, son istatistikle)
- Diller **D1, D2, D3** (kök 94). Şemalar: **S1 VIG blok** ve **S2 ELS aralık** (Aşama 0 tanımı: atlama = 1/ρ) × ρ ∈ {0,01; 0,05; 0,10; 0,25}; ayrıca
  **S2_ELS_atlama** (sürüm 1 tanımı, denetim B-4): round(ρN) harf, sabit **atlama a** aralıkla, uzunluğu (k − 1)·a + 1 olan bitişik pencerede düzgün rastgele harfle değişir
  (pencere başı düzgün rastgele; ρ·a ≤ 1 şart) — hücreler a = 20 × ρ ∈ {0,01; 0,025} ve a = 50 × ρ ∈ {0,005; 0,01} (hepsinde ρ·a < 1). Sürüm 1'deki ρ·a = 1 hücreleri
  (a = 20 × 0,05; a = 50 × 0,02) pencereyi bütün metne yayar ve Aşama 0 `S2_ELS_aralik` ile aynı dağılımdadır; bağımsız bilgi taşımadıkları için sürüm 1.1'de değiştirildi (Ö-3; sonuç görülmeden).
  S3, S4 yalnız ρ = 0,10'da doğrulama satırı.
- R = 200 (tek değer), **B_güç = 99** her null için (md. 106b; §7.2). Gerçek koşu B = 999; B_güç gücü tutucu kestirim olarak raporlanır.
- **Ölçülen güç kesişim kararının gücüdür** (`kat_P` biçimi, md. 108; `komsu_sinif` kipi, md. 109); her null'un tek başına gücü betimleme sütunudur. Kesişimin gücü iki null'un güçlerinin küçüğünü aşamaz.
- **Beklenen güç kaybı (matematikçi S4-2; öngörü, ölçülmedi):** sözcük içi harf çiftleri gözlenende ve sözcük vekilinde aynıdır; d = kP sözcük içinde kalıyorsa şifrenin o çiftlerdeki
  izi iki tarafta birlikte bulunur ve götürülür. Ortalama token ≈ 4–5 harfken d = 2'de çiftlerin kabaca yarısı, d = 4'te ≈ %15'i sözcük içidir → P = 2–4'te ikinci null'un gücü,
  dolayısıyla kesişimin gücü, Aşama 0 tek null güçlerinin altında beklenir. Sentetik kenar tokenları kapıdaki gibi sabit (S4-3).
- Tohum (sürüm 2): `[20261208, 94, k, alt, …]`, k güç dili (D1 = 1, D2 = 2, D3 = 3; §8.2 ile aynı numara), alt 11 metin `[.., 11, i+1]` · alt 12 parça boyu `[.., 12, i+1]` ·
  alt 13 gömme `[.., 13, şema+1, ρ·1000+1, i+1 (, atlama)]` · alt 14 Markov vekili `[.., 14, şema+1, ρ·1000+1, i+1 (, atlama), j+1]` · alt 15 sözcük vekili `[.., 15, …, j+1]` (kapının 1–5'iyle çakışmaz).
- Maliyet (B = 99): 3 dil × (8 + 4) hücre ≈ 36 hücre; iki null ile hücre başına ≈ 35–40 dk (sürüm 1.1 kestirimi 25 dk × ≈ 1,5) ≈ 21–24 saat tek çekirdek (kestirim, serbest kip);
  komşu sınıf kipinde (md. 109) sözcük null'u ≈ 1,5 kat yavaş olduğundan ≈ 30–36 saat (kestirim; denetçi duman oranıyla ölçeklendi, ölçülmedi).
- Açık sınır: sentetik parça boyları Kur'an sûre boylarının dağılımı değildir (V-4).
- **Uygulama tanımı (sürüm 4.2, U-6; sonuç görülmeden; md. 121 ile onaylandı — S3 / S4 V-1 hükmü "doğrulama satırı" işaretiyle dahil; denetçi rapor KAPI-1 GEÇER):** hücreler (dil başına 14): S1 VIG blok × ρ {0,01; 0,05; 0,10; 0,25} · S2 ELS aralık × aynı 4 ρ · S2_ELS_atlama
  (a = 20, ρ 0,01 / 0,025; a = 50, ρ 0,005 / 0,01) · **doğrulama satırları** S3 yerel yoğun ve S4 sözcük ikamesi, ρ = 0,10 (§8.1 hükmü bunlara da yazılır, "doğrulama satırı"
  işaretiyle). Bir birim = (dil, tekrar): metin alt 11'den bir kez üretilir (D1 / D2 Aşama 0 `uret`; **D3: dil örneği `[.., 94, 3, 1000]`, tek akış, N_HARF harf, sözcük sözcük**),
  bütün hücrelerde ortaktır; parça boylarının 114 log-düzgün ağırlığı alt 12'den **bir kez** çekilir ve her hücrede gömülmüş metnin harf sayısına ölçeklenir (S4 uzunluğu
  değiştirir; aynı tohumu hücre başına yeniden kullanmamak için — B5 tekillik); sonra `kes`, ≥ 101 harf. Gömme alt 13, vekiller alt 14 / 15 (hücre ve parça başına). Kenar tokenları sabit.
  Güç kipi kapı çıktısı olmadan başlamaz ve kapı koşusunun bağımlılık SHA'ları bugünkü dosyalarla eşleşmezse durur (md. 119).
- **Maliyet — sürüm 4.2 duman ölçümü** (kök 96, R = 2, B = 99, 3 dil, 2 işçi): birim (dil × tekrar, 14 hücre) ≈ 160–165 sn → 3 × 200 birim ≈ 97 000 birim-sn → **2 çekirdekte
  ≈ 13,5 saat** (tek çekirdekte ≈ 27 saat; kestirim). Kesinti kuralı kapıyla aynı (§13 madde 2a).

### 8.4 Güç cümlesi (md. 106c; kullanıcı: "(b) md. 78 cümlesi aynen")
Null sonucu raporunda kullanılacak güç cümlesi md. 78'deki kullanıcı onaylı cümledir, **aynen** (KARARLAR md. 78'den kopya):
> "T3'ün null sonucu yalnız ≥ %5 bitişik periyodik blok (periyot ≤ 25) ve atlama ≤ 25 olan ≥ %10 eşit aralıklı gömmeyi dışlar (sentetik güç; dil-eşli yük denenmedi)."

**Çelişki notu (md. 106c; denetim D-1; cümlenin hemen altında durur, sonuç raporunda da aynı yerde basılır):** Bu cümle eldeki sentetik güç kanıtıyla çelişir.
(1) %5 blokta güç D1'de **0,525** (< 0,80 eşiği; Aşama 0: öz-vekil, B = 19, D_MIN = 1, tek metin; D2'de 1,00). (2) Eşit aralıklı gömmede atlama = 1 / oran olduğundan
"≥ %10" zaten "atlama ≤ 10" demektir; atlama 20'de (%5) güç D1 **0,25** / D2 **0,675** — "atlama ≤ 25" ≥ %10 oranla desteklenmez, kanıt "atlama ≤ 10"dur. (3) "Bitişik"
sözcüğü havuzlu c_d'de karşılık bulmaz: havuzlu c_d aynı periyotlu blokların toplam oranını ölçer, bitişikliğini değil (M3.2). (4) Bu kanıt **tek null** (Markov-2) içindir;
md. 106a ile karar iki null'un kesişimidir ve kesişimin gücü iki null'un güçlerinin küçüğünü aşamaz — cümle iki null tasarımında henüz hiç sınanmadı.
§8.3 ölçümü gelince bu notun altına, §8.1 kuralıyla, ölçülen hücreler eklenir; **cümle değişmez**. Kanıt tabloları cümlenin yanında verilir: §8.3 güç tablosu (ölçülünce) ve §8.5.
Seçilmedi (md. 106c): "kanıta uygun cümle" (metni sürüm 1.1 §8.4'te, git `fb35a106`), "cümle yok, yalnız tablo".

### 8.5 Null sonucu neyi dışlar / neyi dışlamaz (md. 106c gereği §8.4 cümlesinin yanında verilir; Aşama 0 tek null kanıtı, §8.3 ile kesinleşir)
| Gizleme biçimi | T3 null sonucu dışlar mı | Dayanak (sentetik, öz-vekil, Aşama 0) |
|---|---|---|
| Aynı periyotlu (≤ 25) blok şifre, toplam ≥ %10 | **evet** (bugünkü kanıt) | S1 %10: 1,00 / 1,00 |
| Aynı, toplam %5 | **bilgisiz** (D1 0,525 < 0,80) | S1 %5: 0,525 / 1,00 |
| Aynı, ≤ %1 | hayır | S1 %1: 0,025 / 0,025 |
| Farklı sûrelerde farklı periyotlar | hayır (sinyal seyrelir; denenmedi) | M3.2 |
| Periyot > 25 olan blok şifre | hayır (P aralığı dışında) | yapı gereği |
| Eşit aralıklı gömme, atlama ≤ 10 (ρ ≥ %10) | **evet** (bugünkü kanıt) | S2 %10: 1,00 / 1,00 |
| Eşit aralıklı gömme, atlama 11–25 | **bilgisiz** (atlama 20: D1 0,25 / D2 0,675) | S2 %5 |
| Eşit aralıklı gömme, atlama > 25 — ELS tipi | **hayır** | S2 %1: 0,05 / 0,10 |
| Yerel yoğun bozulma (tek bölgede) | hayır | S3: 0,00–0,15 |
| Sözcük ikamesi / sözcük seçimi steganografisi | hayır | S4 |
| Dil-eşli yük (sıklığı korunmuş mesaj) | hayır (denenmedi) | Aşama 0 §2 |
| Sûreler arası (sınırı aşan) şema | hayır | birim tanımı |
| Anlam / sayısal kod / ELS sözcükleri | hayır | kapsam dışı |
| Sözcük içi konuma bağlı şema (her sözcükte aynı yere gömme) | **hayır** (ikinci karşılaştırma bunu taşır; sürüm 3, matematikçi S4-2) | yapı gereği (§6.3) |
Tablo Aşama 0 tek null (Markov-2) kanıtıdır. Kesişimin gücü tek null gücünü aşamayacağından "evet" hücreleri §8.3 ölçülmeden iki null tasarımı için kesin değildir.

## §9 Beklenen doğal anomaliler (sonuç görülmeden) ve ayrıştırma

### 9.1 Liste (T3'ü gerçek metinde şifre olmadan yükseltebilecek kaynaklar)
**Etiket:** liste T3 sonucu görülmeden yazıldı; ama kaynaklarının bir kısmı (fâsıla, nakarat; 37 / 55 / 77 örnekleri) projenin Okuma 1 deneyiminden gelir → **"okurken fark edildi"**
(ör. aday 804, sûre 27 fâsıla harf dağılımı "aranırken bulundu"). Madde 5 matematikçinin M1 sentetik bulgusundan eklendi (sürüm 1; "aranırken bulundu", yalnız sentetik).
1. **Fâsıla / kafiye:** ayet sonu harflerinin tekrarı. Ayet boyları kısa ve düzenli olan sûrelerde ayet sonları yarı düzenli aralıklarla döner → P ≈ ortalama ayet boyu ≤ 25 ise
   ve katlarında A_P yükselir. Örnek 37:1–3 وَٱلصَّٰٓفَّٰتِ صَفًّۭا · فَٱلزَّٰجِرَٰتِ زَجْرًۭا · فَٱلتَّٰلِيَٰتِ ذِكْرًا ("Saf saf dizilenlere andolsun, sürüp azarlayanlara, zikri okuyanlara ki,").
2. **Nakarat:** aynı ayetin aralıklarla tekrarı — 55. sûre (فَبِأَىِّ ءَالَآءِ رَبِّكُمَا تُكَذِّبَانِ, 55:13 vb.), 77. sûre (وَيْلٌۭ يَوْمَئِذٍۢ لِّلْمُكَذِّبِينَ, 77:15 vb.), 54, 26, 37'deki tekrarlar.
3. **Uzun listeler ve paralel dizimler:** 33:35 إِنَّ ٱلْمُسْلِمِينَ وَٱلْمُسْلِمَٰتِ وَٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ … ; 4:23; 9:112; 66:5 → sözcük boyu periyotlu yerel düzen.
4. **Hurûf-u mukattaa:** الٓمٓ 2:1, كٓهيعٓصٓ 19:1; kısa, etkisi küçük beklenir.
5. **Arapça biçimbilim (şablon, önek / sonek, sıfat uyumu):** d ≈ 3–12'de düzgün olmayan c_d profili; Markov-2 taşımaz, yerel taban silemez (M1; sentetikte yanlış alarm 0,37 / 1,00).
   Sürüm 0 bunu "küçük P'lerde hafif yapı" diye küçümsemişti; düzeltildi. **Onarım md. 106a ile ikinci null'dur** (sözcük karıştırma vekili sözcük içi yapıyı taşır; §6.3).
   K5–K7 bu kaynağı **ayıramaz**.
6. **Sık formüller:** "inna'llâha", "va'llâhu" … kalıplarının sık tekrarı — rastgele aralıklarla olduğundan düzgün c_d artışı verir, yerel taban çoğunu siler.
7. **Sûreler arası heterojenlik:** küçük d'de basamak (§6.1 bilinen sınır 2).
8. **Metin tabanı kalıntıları:** md. 83b بعدما, ـٔ / ى kuralları harf akışını tek tük değiştirir; periyot üretmez.
9. **(Sürüm 2) Sözcükler arası doğal düzen** (sıfat / isim uyumu, tamlama, kalıp ifadeler): sözcük karıştırma vekilinde yoktur, Markov-2'de de yoktur → **iki null'u birlikte
   yükseltebilir** (§6.3 öngörü). Etiket: tasarımdan çıkarım (sentetik D3b mekanizması; matematikçinin M1 ayrıştırması, +11…+31 SS); Kur'an'da ölçülmedi; kapı D3b, D3c ve
   8. koşulda sınar. md. 109 ile seçilen komşu sınıf korumalı karıştırma bunun yazılı izini (komşu sözcüklerde aynı ال, aynı son harf) vekile taşır (≈ %85–90; matematikçi kart 4);
   tamlama / kalıp ifade düzeyi yine dışarıda kalır. Madde 1 (fâsıla) ve 2 (nakarat) seçilen kipte de iki null'u birlikte yükseltebilir ("ayet son sözcüğü yerinde" seçilmedi,
   md. 109); ayrımı K5 ve K6'nındır (md. 111; K6'nın gücü ≈ 0, "ayırt edilemedi"si açıklama kanıtı değildir, §9.2).
10. **(Sürüm 3.3) Ayet başı tekrarları:** ardışık ayetlerin aynı önek ve harflerle başlaması (و / ف + ال ile kurulan yemin dizileri; madde 1'in 37:1–3 örneğinde de görülür),
   ayet sonu kafiyesinin ayna görüntüsü olarak yarı düzenli aralıklarla döner. Etiket: **"okurken fark edildi"** (matematikçi kart 5 S1.5; ölçülmedi). K6 bunu ayırmaz (seçilmeyen K6′ de ayırmazdı; md. 111);
   kol önerilmez (Seviye 1 belge eki).

### 9.2 Önceden yazılmış ayrıştırma kuralı (yalnız ana hüküm "desteklendi" çıkarsa yorumu seçer; hükmü değiştirmez) — AÇIK-4 karara bağlandı (md. 111)
- P* ve katları raporlanır; sûre katkı tablosu (§9.4).
- **Kollar (md. 111; kullanıcı: "(b) Kafiye yerinde tutularak"): K5 nakarat çıkarılmış + K6 fâsıla korumalı vekiller (aşağıdaki tanım bağlayıcıdır) + K7 liste çıkarılmış;
  K6 kol kapısı D3v (§8.2).** Paydaya girmezler. K5 ve K7 ana kolun D_MIN = 1, α_T3 = 0,05, B'si, iki null'u ve kesişim kuralıyla (md. 108 `kat_P`, md. 109 komşu sınıf, md. 110b
  tek model) koşulur; K6 aynı D_MIN, α_T3, B ve `kat_P` kuralıyla, ama ana kolun iki null'u yerine kendi iki null'uyla (aşağıda). "Kol geçti" = kolda iki null'da p ≤ α_T3 **ve**
  kolun P*_M ile P*_S'si aynı ya da katı. Kol P*'ları ana kolun P*'larıyla birlikte raporlanır; ana kolun P*'ıyla ilişki karar şartı değildir (sürüm 3.2; matematikçi kart 5 S3(b)'nin
  şart önerisi Kart 6'da seçenek değildi, md. 111 ile açılmadı). K5–K7 "kırılgan" etiketini tetiklemez (md. 107).
  **Geri çekilme (md. 111; önceden yazılı, ayrıca sorulmaz):** K7 listesi dondurma anına kadar yazılmamışsa K7 kurulmaz → K5 + K6. K6 kol kapısı düşerse yalnız K6 düşer → K5 + K7
  (K7 listesi de yoksa yalnız K5). Ana kapı ve ana hüküm bundan etkilenmez.
  **Seçilmedi (md. 111):** "(a) K5 + K6′ + K7" (K6′ ayet son sözcükleri çıkarılmış; tanımı ve 8 / 4 durumlu tabloları sürüm 3.3 §9.2'de, git `28ca1aa6`) · "(c) kol yok".
  K6-BC (Besag–Clifford MCMC) kartta seçenek değildi; açılmadı (istenirse ayrı kart).
- **K6 güç uyarısı (md. 111 kaydı; matematikçi kart 5 S1.2; öngörü (dönüşüm teoremi + aritmetik), ölçülmedi — sürüm 3.5, matematikçi kart 6 S4-1):** iki kısıt (ayet son tokenı yerinde + ayet içi komşu sınıf) birlikte konunca ayet
  içi sınıf dizisi çoğu ayette tektir; K6'nın karşılaştırma metinleri çoğu ayette gerçeğin hemen hemen aynısı olur ve K6'nın gücü ≈ 0'dır. Sonuçları: (1) K6 hemen her durumda
  "ayırt edilemedi" der; (2) "hepsi geçti" satırına (satır 1) K6 ile ulaşmak çok zordur; (3) **K6'nın "ayırt edilemedi" sonucu açıklama kanıtı değildir** — bileşenin kafiyeden
  geldiğini göstermez ve raporda böyle yazılmaz (ek cümle 3; §10); (4) K6 kol kapısı (D3v) yalnız boyutu (yanlış alarmı) sınar, bu güç sorununu göstermez (§8.2). Uyarı
  kullanıcıya Kart 6'da söylendi ve kararın kaydındadır (md. 111).
- **Kollarda ortak kurallar (sürüm 3.3; matematikçi kart 5 S2, denetçi rapor 4 Z-1; sonuç görülmeden):**
  1. **Sûre kümesi:** kolun sûreleri ana kolun eşiği geçen sûreleridir (≥ 101 harf, 104 sûre; §4); eşik kol akışında yeniden uygulanmaz, kesimlere ayrı eşik yoktur (havuzlamada
     tanımlılık için eşik gerekmez). Kolda hiç harfi kalmayan sûre kolun dışında kalır (sayısı raporlanır).
  2. **Parça:** kesimli kollarda (K5, K7) parça = sûrenin çıkarılan ayetler arasında kalan bitişik kesimi (çıkarılan ayetin yeri parça sınırı; komşu ayetler birleştirilmez; M8);
     kesimsiz kolda (K6) parça = sûre. c_d her parçanın içinden havuzlanır (§5.2); paydalar Σ(n_k − d)⁺ gözlenen ve vekil için aynıdır.
  3. **Markov modeli (md. 110b tek model; matematikçi kart 5 S2 eksik 1, (b) yolu):** kolun **kendi akışının** parça içi üçlülerinden tek model (bütün parçalar havuzlanır;
     düzeltme §6.1). K6'da kol akışı ana akış olduğundan model ana kolunkiyle aynıdır.
     Vekil her parçada §6.2 kuralıyla (parçanın ilk iki sembolünden başlar, boşluklar atılır, parçanın harf boyuna kesilir); K6 için aşağıdaki ayet ayet kural.
  4. **Çok kısa parça (matematikçi kart 5 S2 eksik 2):** harf boyu n_k < 3 olan parçanın Markov vekili tanım gereği gözlenenin kendisidir (üretilmez); c_d'ye katkısı yalnız
     d < n_k. Sözcük tarafında tek tokenlık parça zaten sabittir. Ayrı eşik konmaz.
  5. **Sözcük karıştırma:** §6.3 komşu sınıf kuralı her parçanın içinde, sınıf kolun kendi tokenlarıyla; Kur'an kipinde `kenar_sabit` kullanılmaz (K6'nın ayet son token kuralı hariç).
  6. **Tohum (denetçi rapor 4 Z-1):** kesimli kollarda Markov `[20261208, 31, kol, s, k]`, sözcük `[20261208, 32, kol, s, k]`, k = sûre s içindeki **boş olmayan** kesimin mushaf sırasıyla
     numarası (1, 2, …; tek kesimli sûrede k = 1; ardışık iki çıkarılan ayet arasında ya da sûre başında / sonunda harfsiz kalan aralık kesim sayılmaz, numara almaz — sürüm 3.4,
     denetçi rapor 5 Ö-8); kesimsiz kolda (K6) `[20261208, 31 | 32, 6, s]` (§6.2). Bir parçanın B vekili kendi tek akışından, 250'lik partilerle. Gerçek kip bütün kol
     tohumlarının tekilliğini assert eder (tam demet üzerinden, §6.2 B5); betiğin `parca_no` kuralı sürüm 4'te (s, k) çiftine genişletilir (sürüm 3.3 betiği değişmedi).
  7. **Kapı:** K5 ve K7 ana null'ların aynısını (kısalmış parçalarla) kullanır → ayrı kapı koşulu yok (kapının sentetik parça boyları kısa parçaları da içerir,
     V-4). K6 yeni null'dur ve K6 kol kapısından (§8.2, D3v) geçmeden kullanılmaz.
  8. **Kesimli kollarda havuzlama — tek tanım (sürüm 4.1; matematikçi kart 7 B6; bağlayıcı):** (1) c_d = Σ_k eşleşme_k(d) / Σ_k (n_k − d)⁺, pay ve payda **tam sayı toplamlarıyla**
     (bütün sûre ve kesimler üzerinden); kesim başına c_d'lerin ortalaması alınmaz (kısa kesimlere aşırı ağırlık verirdi). (2) Markov modelinin üçlüleri yalnız kesim içinden
     sayılır; çıkarılan ayetin iki yanını birleştiren üçlü sayılmaz (ortak kural 3'ün açık hâli). (3) Her d için gözlenen ve vekil paydaları **birebir eşittir** (assert).
     (4) Herhangi bir d'de Σ(n_k − d)⁺ = 0 ise kol koşulamadı (104 sûrede beklenmez; assert). (5) n_k < 3 → Markov vekili = gözlenen (ortak kural 4); tek tokenlık kesim sözcük
     tarafında sabittir; Kur'an kipinde `kenar_sabit` yoktur (ortak kural 5). (6) Boş kesim numara almaz; k sayımı çıkarma işleminden **sonra**, harfi olan kesimler üzerinden
     yapılır (ortak kural 6).
  - **K5 nakarat çıkarılmış (md. 111; girdi **md. 115**, kullanıcı: "(a) İlk geçiş kalsın") — bağlayıcı tanım:** `tablolar/nakarat_katmani.json` (SHA256 `e77b7c40…acbd1f2`, §3.1)
    alanı **`nakarat3`**, `ayet` sözlüğünde **`rol_ilk == "tekrar"`** olan ayetler akıştan çıkarılır; her nakarat öbeğinin sûredeki ilk tam geçişi (`temsilci`) kalır (md. 25 ana
    tanımı; dosyanın `_meta.uyari`'sındaki kural). `nakarat2` ve `rol_son` kullanılmaz; kalıbın ayetin yalnız bir parçası olduğu ayetler (`temsilci_ic`, `ic_gecis`) çıkarılmaz.
    Bu kolda "nakarat ayetleri" = md. 25 anlamında tekrar ayetleridir; Tablo A–D cümleleri değişmez. Seçilmedi (md. 115): "(b) `rol_ilk` ∈ {`temsilci`, `tekrar`} (ilk geçiş dahil)".
    Kesimli kol (ortak kural 2). Betik dosyayı SHA denetimiyle okur; SHA parmak izine girer (§17 ön şart 12). Karar yalnız alan adlarıyla, sonuç görülmeden verildi (harf akışı
    ölçülmedi; md. 115). Nakaratı sık sûrelerde (55, 77) kesimler çoğunlukla tek ayettir → vekil gözlenene yaklaşır; bu yanlılık değil
    seyrelmedir (matematikçi kart 5 S2; öngörü, ölçülmedi).
  - **K6 fâsıla korumalı vekiller — bağlayıcı tanım (md. 111; kullanıcı: "(b) Kafiye yerinde tutularak"; sürüm 2, md. 109 sonrası sürüm 3.2, Markov tarafı sürüm 3.3'te tamamlandı; sürüm 3.4'te değişmedi):** K6 kolun **iki null'unun ikisinin de yerine**
    geçer (üçüncü null eklenmez; ana kolun null'ları K6'da kullanılmaz). Kesimsiz kol (parça = sûre); kol akışı ana akış.
    **Markov tarafı (matematikçi kart 5 S1.4 = denetçi rapor 4 Z-2):** (i) "son 2 harf" = ayetin boşluksuz harf dizisinin son iki harfi; gövde 29 sembolde (boşluk dahil) üretilir,
    ayetin harf sayısı n_v − 2'ye ulaşınca durulur, sabit iki harf eklenir; n_v ≤ 2 olan ayet bütünüyle sabittir. (ii) Gövde başı: sûrenin ilk ayeti gözlenen ilk iki sembolden
    başlar; sonraki her ayet, önceki ayetin **sabit** son harfi ve ayet arası boşluktan oluşan durumla başlar (ayetler arası zincir kopmaz). (iii) Köprü: gövde, sabit son iki harfe
    ulaşma koşuluyla üretilir (Markov köprüsü; geri özyineleme, 29² = 841 durum); serbest üretip düz ekleme yapılmaz. (iv) Model: tek model (md. 110b; ortak kural 3). (v) Çekiliş
    sırası: bir sûrenin B vekili `[20261208, 31, 6, s]` tek akışından, vekil vekil, her vekilde ayetler mushaf sırasıyla. Kesinlik ana kol gibi yaklaşık (parametrik bootstrap).
    **(v) uygulama tanımı (sürüm 4.2, U-4; kriptolog; sonuç görülmeden; md. 121 ile onaylandı, kullanıcı: "(a) Üçü yazıldığı gibi onay"; denetçi rapor KAPI-1 GEÇER, kesin dağılım sınaması):** sabit son harfler ve (önceki ayetin sabit son harfi, boşluk) başlangıç
    durumu yüzünden bir vekilin ayetleri birbirinden **koşullu bağımsızdır**; bu yüzden çekiliş §6.2 (3) parti kuralıyla vektörleştirilir: 250'lik partiler (B = 99 → tek parti);
    parti içinde (vekil, ayet) satırlarının hepsi birlikte adım adım ilerler, her adımda etkin satırlar için tek bir `random(·)` çekilir ve **satır sırası "vekil vekil, her vekilde
    ayetler mushaf sırasıyla"dır** (vekil-büyük). Köprü tabloları (β_k, 29² durum) parça içinde (son iki harf) çifti başına bir kez hesaplanır. Dağılım lafzi sıralı çekilişle aynıdır;
    yalnız akış farklıdır ve betik SHA'sıyla donar. **İlk ayet istisnası (md. 123; kullanıcı: "(a) Gözlenen hâliyle kalsın"; sonuç görülmeden):** ilk ayetin gövdesi gözlenen ilk iki sembolün harflerinden kısaysa
    (n_v − 2 < başlangıç harfi; aritmetikle yalnız n_v = 3 ve ilk iki sembol harf olduğunda) "ilk iki sembol" ve "son iki harf sabit" kuralları üç harfin hepsini sabitler: bu ayet
    karşılaştırma metninde **gözlenen hâliyle kalır, değişmez**; çekiliş yapılmaz, sonraki ayet (bu ayetin sabit son harfi, boşluk) durumundan başlar (iki yazılı kural da bozulmaz).
    Kural kapı-2'nin `k6_markov_vekil`'ine yazıldı (kapı-1 bu durumda dururdu; md. 122 ile Kur'an kipi bu fonksiyonu içe aktarır); D3v'de doğmaz (her ayet ≥ 8 harf), kapı / güç
    akışı değişmez. Öz-sınama 6b sentetik örnekte sınar. Etkilenen sûrelerin listesi (ör. 2:1 الٓمٓ; yalnız harf sayısıyla) Kur'an kipi yazılırken çıkarılır ve kayda geçer. Listenin ölçütü (denetim KAPI-2 Z-3; md. 123'ün açıklaması, kural değişmez): "çekilecek gövde harfi kalmayan ilk ayet" — yalnız üç harfli olanlar değil, genel kuralla zaten tam sabit kalanlar da (ör. 4 harfli المص biçimi) listeye girer. Öz-sınama 6: küçük alfabede köprü örnekleri
    bağımsız bir ret örneklemesiyle aynı dağılımda (ki-kare p = 0,57; §16.2).
    **Sözcük tarafı:** her ayetin son tokenı yerinde; öteki tokenlar **kendi ayeti içinde, komşu sınıf çiftleri korunarak** karıştırılır (§6.3 algoritması, ayet = karıştırma
    birimi, son token sabit; `--kenar-sabit` kuralının yalnız son token hâli). Çekiliş sırası: `[20261208, 32, 6, s]` tek akışından, vekil vekil, ayetler mushaf sırasıyla.
    Ayet sonu sabit ve sonraki ayetin ilk sınıfı korunduğu için sûrenin bütün komşu sınıf çift sayımları da korunur → ana null'un (md. 109) daraltılmışı; kesin permütasyon testi
    (matematikçi kart 5 S1.1). Sürüm 2'deki "öteki tokenlar sûre içinde serbest" tanımı düştü (md. 109'un taşıdığı komşu uyumunu K6'da yeniden kaybettirirdi); komşu sınıf
    korunarak ayet sonlarını sabitlemek sûre ölçeğinde **bilinen basit kesin yöntemle örneklenemez** (sabit konumlu Euler yolu; kriptolog gerekçesi, ölçülmedi; denetçi rapor 4
    Ö-5; MCMC ile kesin yol K6-BC, Kart 6'da seçenek değildi, md. 111 ile açılmadı). **Güç uyarısı (matematikçi kart 5 S1.2; öngörü (dönüşüm teoremi + aritmetik), ölçülmedi):** iki kısıt birlikte konunca ayet
    içi sınıf dizisi çoğu ayette tektir; vekil gözlenenden yalnız aynı sınıftaki tokenların yer değiştirmesiyle ayrılır. Kısa ayetli, kafiyeli sûrelerde vekil ≈ gözlenen → bu
    sûreler K6'da fiilen sınanmaz; K6'nın "geçmedi"si bilgi taşımaz; satır 1'e K6 ile ulaşmak çok zordur (öngörü, ölçülmedi). K6'nın sınayabildiği yer uzun ayetli sûrelerdir;
    sonucu sûreler arası rejim farkıyla karışır. **Uyarı md. 111 kaydındadır; K6'nın "ayırt edilemedi"si açıklama kanıtı değildir (yukarıdaki güç uyarısı, ek cümle 3).** **Yeni null'lardır**; §8.2'deki K6 kol kapısından (D3v) geçmeden kullanılmaz (geçmezse yalnız K6 düşer).
  - **K6′ ayet son sözcükleri çıkarılmış — seçilmedi (md. 111).** Tanımı sürüm 3.3 §9.2'de (git `28ca1aa6`); bu sürümde kurulmaz, kodu yazılmaz.
  - **K7 liste ayetleri çıkarılmış (md. 111; ölçüt **md. 116**, kullanıcı: "(b) Orta — 67 ayet"; harf-i cer okuması **md. 117**, kullanıcı: "(b) Geniş okuma — 68 ayet") — bağlayıcı ölçüt:** liste ayeti = bağlaç (و / ف öneki ya da ayrı yazılan
    أَوْ / ثُمَّ / أَمْ) ile ya da bağlaçsız sıfat dizisiyle (bağlaçsız öğe yalnız bitişikse, iki öğe de sıfat sınıfındaysa — ADJ / ism-i fâil / ism-i mef'ûl — ve ال durumu ile
    cinsiyet-sayısı aynıysa) art arda sayılan, öğe arası en çok 2 bağımlı kelime (tamlayan, aynı durumda sıfat, ayrı yazılmış harf-i cer — **md. 117: zamir ekli harf-i cer, ör.
    عَلَيْهَا, de bağımlı kelime sayılır**) taşıyan, **≥ 4 aynı i'râb durumlu isim
    öğeli** bir dizi içeren ayet; ayette en uzun dizi eşiği geçerse **bütün ayet** çıkarılır. Öğe / dizi çekirdeği ve tam tanım dilbilimci kartındadır (`notlar/ekip_masasi/aile3_asama1/dilbilimci_k7_1.md`;
    `morph_duzeltme.json` üst katmanı uygulanır). Liste yalnız morfoloji / i'râb düzeyinde üretilir, harf istatistiği yoktur: betik `betikler/aile3_k7_liste.py` (SHA256
    `00f83fe9fed9a4fd13a4543c4abb2a74ae20e00fc73dee45bb05b5a4904bb878`), taslak `tablolar/aile3_k7_liste_TASLAK.json` (SHA256 `fc097bb315cd4f545be4b1e3e2bc0f595abf655b6baf39f89cc199579f131a51`), **`liste` anahtarı**
    (67 ayet; `secenek_a` ve `secenek_c` yalnız karşılaştırma içindir, K7'de kullanılmaz). Seçilmedi (md. 116): "(a) dar — yalnız و, ≥ 5 öğe, 24 ayet", "(c) geniş — (b) +
    ayetler arası yemin dizileri, 113 ayet". Sınır vakaları md. 116 kaydındadır (7:54 / 2:155 / 5:97 dizi başına fazladan öğe; 4:23 ve 5:3 eksik sayım, listeye giriş etkilenmez;
    2:125 / 22:26 iki öğe). **md. 117 (Kart 15; sürüm 4.2):** md. 116'yı yalnız harf-i cer okumasında netleştirir; tam taramada yalnız 9:60 (zekât sınıfları) eklenir → **68 ayet**
    (taslakla fark yalnız 9:60; dilbilimci betiği düzeltir, Z-1 ثم sabiti dahil; denetçi yeniden sınar). Seçilmedi (md. 117): "(a) dar okuma — zamir ekli harf-i cer diziyi keser,
    67 ayet". md. 116 sonrası bulunan **bilinen sınır vakaları** (4:75, 3:190, 66:4, 24:26, 6:99, 6:141, 9:70) listeyi değiştirmez; donmuş dosyanın üst bilgisinde yazılır
    (denetçi Ö-1). **Girdi dosyası ve alan (sürüm 4.2; denetçi rapor K7-1 Z-4):** donmuş liste `tablolar/aile3_k7_liste.json`; Kur'an kipi bu dosyadan **yalnız `liste[*].ayet`**
    alanını okur (`S:N` kimlikleri; öteki alanlar, `secenek_a`, `secenek_c` okunmaz); dosya SHA256 ‹dilbilimci dondurunca parmak izine›; taslak (`aile3_k7_liste_TASLAK.json`)
    Kur'an kipinde kabul edilmez. **Liste DONDURULMADI:** dilbilimci listeyi denetçi incelemesinden sonra, sonuç görülmeden dondurur; **donmuş listenin SHA'sı** (ve üreten betiğin
    SHA'sı) parmak izine girer (§13 madde 6, §17 ön şart 12); donmuş liste taslağın `liste` anahtarından farklıysa (md. 117: 9:60) fark ve gerekçesi kayda yazılır. Kesimli kol (ortak kural 2).
    **K7 listesi dondurma anına kadar yazılmamışsa K7 kurulmaz** ve tablo kalan kollarla kurulur (md. 111'in geri çekilme kuralı; ayrıca sorulmaz; denetçi rapor 4 Ö-1): K5 + K6,
    K6 kol kapısı da düştüyse yalnız K5. *Kriptolog okuması (karar değil; dondurma kartıyla onaya):* md. 116'dan sonra "yazılmış" = dilbilimcice **dondurulmuş** liste; taslak
    tek başına K7'yi kurmaz.
- **Kesişim–birleşim gerekçesi (M8; matematikçi kart 5 S3):** tek olumlu yorum cümlesi (satır 1) ana kol ve kurulan **bütün** kollarda kesişim kararı geçerken kurulur; bu, α düzeyinde
  düzeltmesiz geçerli bir kesişim–birleşim testidir (`kat_P` ret bölgesini yalnız daraltır) → kollar aileye girmez. Koşul: her kolda iki null'dan en az birinin H0'ı doğru olmalı.
  **Sınır (S3(a)):** öteki satırlardaki "… ayırt edildi" parçaları tek tek α düzeyindedir, kollar arası toplamda değil (birden çok kolun H0'ı aynı anda doğruysa en az bir yanlış
  "ayırt edildi" olasılığı en kötü 3α) → bu satırlara uyarı cümlesi eklenir (ek cümle 2). "Geçmedi" reddetmeme demektir; kolların gücü ana kolunkinden düşüktür (K5 / K7
  veri atar, K6 null'u daraltır ve gücü ≈ 0'dır), bu yüzden "geçmedi" bir açıklama kanıtı değildir.
- **Yorum tabloları (ana kol geçtiyse; her durum tek cümle; sonuç görülmeden; md. 111 ile seçilen kollara göre):**
  **Cümle kuralı (bütün tablolar bundan üretilir):** kollar K5, K6, K7 sırasıyla. Geçmeyen kolların **koşul ifadeleri** sırayla birleştirilir (iki öğe "A ve B", üç öğe
  "A, B ve C") + "bileşen ayırt edilemedi"; geçen kolların **denetim adları** aynı biçimde birleştirilir + "denetiminde" (bir) / "denetimlerinde" (birden çok) + "ayırt edildi".
  **Parça sırası (sürüm 3.4, denetçi rapor 5 Ö-9):** önce "ayırt edilemedi" parçası, sonra "ayırt edildi" parçası; iki parça noktalı virgülle ayrılır, ilk harf büyük; ek cümleler
  ana cümleden sonra 1, 2, 3 sırasıyla gelir. Hepsi geçtiyse **satır 1** cümlesi: "{denetim adları} ayrı ayrı denetlendiğinde de bileşen ayırt edildi (Kur'an içi; kaynağı
  belirsiz; şifre kanıtı değildir; şablon biçimbilimi bu kollarla ayrılmaz). Kolların en belirgin periyotları ana kolunkilerle yan yana verilmiştir; aynı olmaları şart değildir."
  (tek kol kaldıysa "ayrı ayrı" yerine "ayrı"; "kolların" yerine "kolun"). Hiçbiri geçmediyse "{İki | Üç} denetimin hiçbirinde bileşen ayırt edilemedi."; tek kol kaldıysa
  "{koşul ifadesi} bileşen ayırt edilemedi.".
  | Kol | Koşul ifadesi (geçmedi) | Denetim adı (geçti) |
  |---|---|---|
  | K5 | nakarat ayetleri çıkarılınca | nakarat |
  | K6 | ayet içi yapı ve ayet sonları korunan vekillere karşı | ayet içi yapı korumalı kafiye |
  | K7 | liste ayetleri çıkarılınca | liste |
  **Ek cümleler:** (1) satır 1 dışındaki her satıra: "Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür)." (2) Hem en az bir "ayırt edildi" hem
  en az bir "ayırt edilemedi" parçası olan her satıra (matematikçi kart 5 S3(a)): "Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur." (3) K6'nın geçmediği
  her satıra (md. 111 güç uyarısı; sürüm 3.4'te "açıklama kanıtı değil" parçası eklendi): "K6 kısa ayetli, kafiyeli sûreleri fiilen sınamaz; K6'nın 'ayırt edilemedi' sonucu bilgi
  taşımaz ve bileşenin kafiyeden geldiğine kanıt sayılmaz."
  Aşağıdaki dört tablo bu kuraldan program ile üretildi (sürüm 3.4; `/tmp` yardımcı betiği, Kur'an verisi okumaz) ve ek cümleler dahil tam metindir.
  **Tablo A — K5 + K6 + K7 (8 durum; varsayılan):**
  | K5 | K6 | K7 | Raporda yazılacak yorum (ek cümleler dahil, tam metin) |
  |---|---|---|---|
  | geçti | geçti | geçti | "Nakarat, ayet içi yapı korumalı kafiye ve liste ayrı ayrı denetlendiğinde de bileşen ayırt edildi (Kur'an içi; kaynağı belirsiz; şifre kanıtı değildir; şablon biçimbilimi bu kollarla ayrılmaz). Kolların en belirgin periyotları ana kolunkilerle yan yana verilmiştir; aynı olmaları şart değildir." |
  | geçti | geçti | geçmedi | "Liste ayetleri çıkarılınca bileşen ayırt edilemedi; nakarat ve ayet içi yapı korumalı kafiye denetimlerinde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur." |
  | geçti | geçmedi | geçti | "Ayet içi yapı ve ayet sonları korunan vekillere karşı bileşen ayırt edilemedi; nakarat ve liste denetimlerinde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur. K6 kısa ayetli, kafiyeli sûreleri fiilen sınamaz; K6'nın 'ayırt edilemedi' sonucu bilgi taşımaz ve bileşenin kafiyeden geldiğine kanıt sayılmaz." |
  | geçmedi | geçti | geçti | "Nakarat ayetleri çıkarılınca bileşen ayırt edilemedi; ayet içi yapı korumalı kafiye ve liste denetimlerinde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur." |
  | geçti | geçmedi | geçmedi | "Ayet içi yapı ve ayet sonları korunan vekillere karşı ve liste ayetleri çıkarılınca bileşen ayırt edilemedi; nakarat denetiminde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur. K6 kısa ayetli, kafiyeli sûreleri fiilen sınamaz; K6'nın 'ayırt edilemedi' sonucu bilgi taşımaz ve bileşenin kafiyeden geldiğine kanıt sayılmaz." |
  | geçmedi | geçti | geçmedi | "Nakarat ayetleri çıkarılınca ve liste ayetleri çıkarılınca bileşen ayırt edilemedi; ayet içi yapı korumalı kafiye denetiminde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur." |
  | geçmedi | geçmedi | geçti | "Nakarat ayetleri çıkarılınca ve ayet içi yapı ve ayet sonları korunan vekillere karşı bileşen ayırt edilemedi; liste denetiminde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur. K6 kısa ayetli, kafiyeli sûreleri fiilen sınamaz; K6'nın 'ayırt edilemedi' sonucu bilgi taşımaz ve bileşenin kafiyeden geldiğine kanıt sayılmaz." |
  | geçmedi | geçmedi | geçmedi | "Üç denetimin hiçbirinde bileşen ayırt edilemedi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). K6 kısa ayetli, kafiyeli sûreleri fiilen sınamaz; K6'nın 'ayırt edilemedi' sonucu bilgi taşımaz ve bileşenin kafiyeden geldiğine kanıt sayılmaz." |
  **Tablo B — K7 listesi yoksa: K5 + K6 (4 durum):**
  | K5 | K6 | Raporda yazılacak yorum (ek cümleler dahil, tam metin) |
  |---|---|---|
  | geçti | geçti | "Nakarat ve ayet içi yapı korumalı kafiye ayrı ayrı denetlendiğinde de bileşen ayırt edildi (Kur'an içi; kaynağı belirsiz; şifre kanıtı değildir; şablon biçimbilimi bu kollarla ayrılmaz). Kolların en belirgin periyotları ana kolunkilerle yan yana verilmiştir; aynı olmaları şart değildir." |
  | geçti | geçmedi | "Ayet içi yapı ve ayet sonları korunan vekillere karşı bileşen ayırt edilemedi; nakarat denetiminde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur. K6 kısa ayetli, kafiyeli sûreleri fiilen sınamaz; K6'nın 'ayırt edilemedi' sonucu bilgi taşımaz ve bileşenin kafiyeden geldiğine kanıt sayılmaz." |
  | geçmedi | geçti | "Nakarat ayetleri çıkarılınca bileşen ayırt edilemedi; ayet içi yapı korumalı kafiye denetiminde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur." |
  | geçmedi | geçmedi | "İki denetimin hiçbirinde bileşen ayırt edilemedi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). K6 kısa ayetli, kafiyeli sûreleri fiilen sınamaz; K6'nın 'ayırt edilemedi' sonucu bilgi taşımaz ve bileşenin kafiyeden geldiğine kanıt sayılmaz." |
  **Tablo C — K6 kol kapısı düştüyse: K5 + K7 (4 durum).** Tablonun altına sabit cümle: "Kafiye denetimi (K6) yapay dil deneme sınavından geçmediği için kurulmadı."
  | K5 | K7 | Raporda yazılacak yorum (ek cümleler dahil, tam metin) |
  |---|---|---|
  | geçti | geçti | "Nakarat ve liste ayrı ayrı denetlendiğinde de bileşen ayırt edildi (Kur'an içi; kaynağı belirsiz; şifre kanıtı değildir; şablon biçimbilimi bu kollarla ayrılmaz). Kolların en belirgin periyotları ana kolunkilerle yan yana verilmiştir; aynı olmaları şart değildir." |
  | geçti | geçmedi | "Liste ayetleri çıkarılınca bileşen ayırt edilemedi; nakarat denetiminde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur." |
  | geçmedi | geçti | "Nakarat ayetleri çıkarılınca bileşen ayırt edilemedi; liste denetiminde ayırt edildi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür). Kol sonuçları tek tek bildirilir; kollar arası çokluk düzeltmesi yoktur." |
  | geçmedi | geçmedi | "İki denetimin hiçbirinde bileşen ayırt edilemedi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür)." |
  **Tablo D — K6 kol kapısı düştüyse ve K7 listesi yoksa: yalnız K5 (2 durum).** Altına Tablo C'nin sabit cümlesi.
  | K5 | Raporda yazılacak yorum (ek cümleler dahil, tam metin) |
  |---|---|
  | geçti | "Nakarat ayrı denetlendiğinde de bileşen ayırt edildi (Kur'an içi; kaynağı belirsiz; şifre kanıtı değildir; şablon biçimbilimi bu kollarla ayrılmaz). Kolun en belirgin periyotları ana kolunkilerle yan yana verilmiştir; aynı olmaları şart değildir." |
  | geçmedi | "Nakarat ayetleri çıkarılınca bileşen ayırt edilemedi. Ayırt edilememe, bileşenin bu kaynaktan geldiğini göstermez (kolların gücü düşüktür)." |
  Ana kol geçmediyse kollar yalnız betimleme, yorum cümlesi yok.

### 9.3 Örtüşme notu
K5–K7 kurulumu yalnız ayet kimliğini (K6'da ayrıca ayet sınırını ve ayetin son token konumunu) kullanır; harf akışı üzerinde hiçbir ölçü içermez. Listeler dondurmadan önce sabitlenir.

### 9.4 Betimleme
Sûre başına S_s ve P*_s (kendi vekilleriyle), sûre katkısı: sûre s çıkarılınca, **aynı vekil kümesinden** o sûrenin parçaları çıkarılır, c_d gözlenen ve her vekil için yeniden
havuzlanır, z_P **yeniden standartlaştırılır** (gözlenen + aynı B vekil), S_{−s} hesaplanır; katkı = S − S_{−s}. Hüküm yok; p yazılırsa "betimleme, düzeltmesiz" (M10.3).

## §10 Sonuç yorum kuralları (önceden)

- **Geçerse (ana kol, kesişim kararı geçti):** "Kur'an'ın rasm-2 harf akışında, sûre içinde, periyodu P* (2–25) olan bir bileşen hem kendi 2. derece Markov vekillerinden
  hem de sûre içi, komşu sınıf korumalı sözcük karıştırma vekillerinden ayırt edildi (S_M = …, p_M = …, P*_M = …; S_S = …, p_S = …, P*_S = …; B = 999; d ≥ 1; iki karşılaştırmanın
  en belirgin periyotları aynı ya da biri ötekinin katı; Kur'an içi; kontrol korpusunda sınanmadı)." P*_M ≠ P*_S ise (md. 108 gereği biri ötekinin katıdır) iki periyot da yazılır,
  "periyodu P*" yerine "periyotları P*_M ve P*_S (biri ötekinin katı)". **Cümlenin hemen
  yanında (matematikçi S4-4):** "Yanlış alarm güvencesi (≤ 0,05) iki karşılaştırmadan birinin doğru sahte metin üretmesine bağlıdır; Kur'an için ikisi de varsayımdır, kanıt yalnız
  sentetik kalibrasyon kapısıdır." Ardından §9.2 yorum satırı (md. 111 kolları; Tablo A–D). **K6 güç uyarısı (md. 111 kaydı; sürüm 3.4):** yorum satırında K6 "ayırt edilemedi"
  ise ek cümle 3 aynen basılır; K6'nın "ayırt edilemedi" sonucu bileşenin kafiyeden geldiğine kanıt sayılmaz, rapor metninde kafiye açıklama olarak sunulmaz. K6'nın gücü
  ölçülmedi (kollar için güç ölçümü yok, §8.3); K6'nın gücü, matematikçinin gerekçesine göre (kart 5 S1.2; dönüşüm teoremine dayalı öngörü, ölçülmedi) ≈ 0'dır (sürüm 3.5;
  denetçi rapor 6 Ö-12, matematikçi kart 6 S4-1). **K6 "ayırt edildi" ise bu, ağırlıkla uzun ayetli sûrelerden gelir** (kısa ayetli, kafiyeli sûreler K6'da fiilen sınanmaz;
  sonuç sûreler arası rejim farkıyla karışır; matematikçi kart 6 S4-2; öngörü, ölçülmedi). K6 kol kapısı düştüyse Tablo C / D'nin sabit cümlesi basılır.
- **Geçmezse:** "Kur'an'ın rasm-2 harf akışında, sûre içinde, 2–25 harflik periyotlu bir bileşen iki karşılaştırmanın en az birinde (2. derece Markov vekilleri; sûre içi, komşu
  sınıf korumalı sözcük karıştırma vekilleri) ayırt edilemedi (p_M = …, p_S = …)." **İki karşılaştırmada da p ≤ 0,05 ama periyotlar ilişkisizse (md. 108)** cümle şudur: "…bir bileşen
  iki karşılaştırmada ayrı ayrı ayırt edildi, ancak en belirgin periyotlar aynı ya da biri ötekinin katı değildi (P*_M = …, P*_S = …; p_M = …, p_S = …); önceden konan karar kuralına
  göre desteklenmedi." Ardından md. 106c düzeni: §8.4 güç cümlesi (md. 78) **aynen**, hemen altında §8.4 çelişki notu,
  yanında §8.3 güç tablosu ve §8.5 tablosu. "Gizli mesaj yoktur" / "şifre yoktur" **denmez**. Yalnız bir null'da ayırt edilme betimleme başlığında (§6.4).
- **Sınırlar (her iki durumda):** (i) T3 olumlu sonucu **şifre ya da gizli mesaj kanıtı değildir**: doğal dil, biçimbilim, sözcükler arası düzen, fâsıla, nakarat periyodiklik
  üretir (§9.1); (ii) Kur'an'a özgülük kurulamaz (md. 53d); (iii) "iki vekilden ayırt edildi" yalnız "metnin yerel harf yapısının, sözcük içi yapısının ve komşu sözcüklerin sınıf
  uyumunun (md. 109) ötesinde bir düzen var" demektir; sınıfa girmeyen sözcükler arası doğal düzen ve kafiye dışlanmaz (§6.3); (iv) null sonucunun neyi dışladığı §8.5 tablosu ve §8.4 çelişki notuyla birlikte okunur; (v) kalibrasyon yalnız sentetik
  dillere karşı gösterildi, Arapçaya karşı değil (§8.2); (vi) boyut güvencesi iki null'dan birinin doğruluğuna bağlıdır (§6.4); (vii) **kapı ölçütü (iii) yalnız raporlandı
  (md. 112b)** — sonuç raporuna aynen girer: "Kapı ortak yanlılığı karar ölçütü olarak sınamadı; yanlış alarm ≈ 0,096'ya kadar kapıda görünmeyebilir." Kapı raporunda (iii)'ün
  aşıldığı koşullar (ana kapı ve K6 kol kapısı) ve V-8 betimlemesi bu cümlenin yanında verilir. K6 kol kapısı için aynı kural geçerlidir (md. 112b).
- Raporda aile sayısı ve toplam test sayısı (md. 58b; md. 106b: program dört aile — Aşama 1, Aşama 2, ELS, Aşama 3; Aşama 1 ailesi 1 test); duyarlılık kolları "betimleme"
  başlığı altında; kırılgan etiketi md. 107'ye göre ("desteklenmedi — kırılgan"; §2).

### 10.1 Aşama 2'ye etkisi (TUR3 §2.8 kuralı, md. 71c; aynen uygulanır; md. 106b aile yapısıyla)
**Etiket (Ö-5):** aşağıdaki işlemsel okuma kriptolog yorumudur: "profil … ayrılmıyor" ⇔ ana hüküm "desteklenmedi" (iki null'dan en az birinde ayırt edilemedi, ya da md. 108
gereği periyotlar ilişkisiz); "doğal dil sahte metinleri" ⇔ md. 106a'dan beri **iki null** (öz-vekil Markov-2 ve sûre içi, komşu sınıf korumalı sözcük karıştırma, md. 109). TUR3 kuralının lafzı yalnız §2'deki tırnak içidir. Yorum dondurma kartıyla
kullanıcı onayına girer.
- Ana hüküm **"desteklenmedi"** → **Aşama 2 (T15 + T7) yalnız betimleme** olarak ön-kayda girer; test olmaz. Aşama 2 ailesi (md. 106b) bu durumda test içermez; program
  raporunda "Aşama 2 ailesi: test yok" diye yazılır.
- Ana hüküm **"desteklendi"** → Aşama 2'de **T3'ün yerel taraması** (periyot P* ve katlarının metin içinde nerede yoğunlaştığı) yapılır; P*_M ≠ P*_S ise iki periyot da taranır.
  Tasarımı ve α bölüşümü Aşama 2 ailesinin kendi ön-kaydındadır (α = 0,05, md. 106b).
- Yalnız bir null'da ayırt edilme, ya da iki null'da ayırt edilip periyotların ilişkisiz çıkması "ayrılıyor" sayılmaz (§6.4; md. 108).
- **ELS ayrı aile (md. 106b):** md. 71e'deki "Aile 3 içinde" sözü md. 106b ile değişti; ELS kendi ailesidir, α'sı ve paydası kendi sıkı ön-kaydında. ELS ve Aşama 3 ailesi bu
  kuraldan etkilenmez.
- α / payda: aileler ayrı olduğundan bir ailenin kullanılmayan α'sı başka aileye geçmez; programın bütününde yanlış alarm ≤ 0,20 (md. 106b; bağımsızlıkta ≈ 0,185).

## §11 Körlük beyanı

**Etiket önerisi: T3 için körlük KORUNMUŞ (dolaylı bilgi notlarıyla).** Hiçbir harf akışı otokorelasyonu, periyot ölçüsü ya da Markov modeli Kur'an üzerinde
bu depoda hesaplanmadı ve görülmedi (denetçi bağımsız taraması bu çekirdeği doğruladı, rapor §7). **Mod C için durum belirsizdir** (md. 114; kullanıcı: "Hatırlamıyorum";
§11.1 madde 9); etiketin dondurma kartındaki son yazımı ayrıca sorulur (§17 ön şart 11). Aşağıdakiler bilinir:

### 11.1 Önceki turlarda görülenler
1. **md. 71h / TUR3 §3.3:** `ar_saf` tek-harf sıklıkları (tam liste) görüldü. *Kriptolog yorumu:* A_P yerel tabana göre fark, z vekillere göre olduğu için tek-harf
   sıklıkları T3'ün karar istatistiği hakkında bilgi taşımaz. T1 için "körlük kısmen bozuk" (aynen). Aynı turda harfsiz token sayıları, VOC sayısı, defter doluluk sayıları,
   `fs` / `ilt_yon` / `edim` marjinalleri görüldü.
2. **Aşama 0 §3:** 70 karakter tipi, NFC denetimi, U+0654 öncesi tip kümesi, 37:130 farkı, iki boy sabiti (77.430 token, 322.581 harf), SHA'lar.
3. **Aşama 0 §6:** dört yapısal sayı (ـٔ 493; sözcük ortası ى 559; ۦ 39; ۥ 29).
4. **md. 80–83 (K-MT-2):** 117 ayet farklı, 13 ilk ayette 25 harf, 3 sözcük sınırı, 12:39 / 12:41 diş.
5. **md. 89c, 90:** `tablolar/turetilmis_md83.json` ayet ve sûre başına alanlar; yazar yalnız `harf_top` değerlerini okudu (§11.3).
6. **K-3 / H1-k2 koşusu (md. 75–76):** lemma düzeyi; harf akışına dokunmaz.
7. **Depodaki öteki "otokorelasyon" geçişleri:** `t2_triyaj.json`, `t2_tur/` (sûre düzeyi Allah yoğunluğu komşuluk otokorelasyonu — harf akışı değil); ses betiklerindeki FFT
   akustiktir; `kesif/kriptolog/demo_sentetik.*` yalnız sentetik; `bulgu_fatiha_fraktal.json` sözcük düzeyi uzaklık profili (denetçi sınıflaması).
8. **(Sürüm 1, D-9) Harf düzeyi türetilmiş akışlar:** `veri/kuran_veri.json` ve `turetilmis_md83.json` ayet başına `bits` (harf başına sesli / değil 0-1 dizgisi), `p0110`
   ("0110" örtüşmeli sayısı) ve `kuran_veri.json`'da `ritim_kod` taşır; harf akışının 2 sınıflı / tecvid izdüşümleridir, Mod C ses çalışmaları bunlarla yapıldı.
   Yazar sürüm 0'da `turetilmis_md83.json`'un anahtar yapısını okurken `bits`, `p0110`, `mora`, `fasila_tipi` vb. **alan adlarını gördü; değerlerini okumadı**.
   (Sürüm 1.1, Ö-4) Aynı dosyanın `_meta.alanlar_ayet` listesinde ayrıca **`ritim_kod`**, **`ebced`** ve **`mod19`** alan adları var (denetçi bildirdi; yazarın okuduğu anahtar
   yapısında da bulunuyorlardı). Değerleri okunmadı; T3'e bilgi taşımazlar, ama görülen alan adları listesi eksiksiz olsun diye yazıldı.
   Bu alanların değerlerinin Okuma 1 / Mod C sürecinde ekipçe görülüp görülmediği bilinmiyor; periyot hesabı yapıldığına dair depoda iz yok.
9. **(Sürüm 1, D-9) Mod C / `kuran_v22.html` depoda yok** (`git ls-files`). Orada harf ya da bits dizisi üzerinde periyot / spektrum yapılıp yapılmadığı bu depodan
   **denetlenemedi**. Kullanıcıya tek satırlık bilgi sorusu (kart değil): "Mod C'de (kuran_v22) harf ya da sesli / sessiz dizisi üzerinde periyot, otokorelasyon ya da
   spektrum hesabı yapıldı mı?" Yanıt "evet" ise körlük etiketi "kısmen bozuk (Mod C)" olur ve yanıt kayda girer.
   **Yanıt — md. 114 (2026-12-08), kullanıcı: "Hatırlamıyorum" → BELİRSİZ.** Mod C'de harf ya da sesli / sessiz dizisi üzerinde periyot, otokorelasyon ya da spektrum hesabı
   yapılıp yapılmadığı bilinmiyor. Yönetici notu (md. 114): Mod C dosyası depoda yok; proje belleğine göre Mod C'de akustik ölçüm (formant, spektral analiz) ve ikili sesli / sessiz
   kodlama var. Sonuç: "kısmen bozuk (Mod C)" etiketi tetiklenmedi (yanıt "evet" değil), ama "Mod C'de böyle bir hesap yapılmadı" da denemez. Körlük etiketinin dondurma
   kartında nasıl yazılacağı (ör. "kısmen kör / belirsiz") dondurma kartıyla birlikte ayrıca sorulur (md. 114; §17 ön şart 11).
10. **(Sürüm 1, D-9) `tablolar/matematikci_mercek.json`:** "Döngüsel '43 harf/satır' yakalandı (satir_tam = harf // 43, totoloji)". Depoda kayıtlı tek "harf periyodu" gözlemi;
    P = 43 > PMAX ve alan tanımından gelen yapay iz; T3'e bilgi taşımaz.
11. **(Sürüm 1, D-9) Okuma 1:** bütün ekip 6.236 ayeti okudu; `fs` / `fasila_tipi` marjinalleri sûre sûre görüldü (aday 804 vb.). T3 ana istatistiği için bilgi değil;
    **K6 (kafiye kolu; md. 111) yorumunun körlüğü "kısmen bilinir"**. §9.1 listesi bu yüzden "okurken fark edildi" etiketli.
12. Aşama 0 ve matematikçi kartı 1 sentetik güç / kalibrasyon tabloları yalnız sentetiktir. D_MIN önerisi sentetik D3 profili görüldükten sonra yapıldı (AÇIK-7 çatal notu; md. 106a ile seçilmedi).
13. **(Sürüm 2)** md. 106a'nın ikinci null'u (sözcük karıştırma) hiçbir sentetik dilde kalibrasyon ya da güç için koşulmadı; yalnız betik öz-sınaması ve D2'de R = 1 işlerlik /
    süre dumanı (§16.2). §6.3 öngörüleri ve AÇIK-10 / AÇIK-11 seçenekleri bu yüzden sonuç görülmeden yazıldı.
14. **(Sürüm 3)** Komşu sınıf korumalı karıştırma (AÇIK-10 (b)) hiçbir T3 koşusunda kullanılmadı; yalnız öz-sınama ve karıştırma fonksiyonunun düzgünlük / süre sınaması (§16.2).
    §6.3'teki uyum payı sayıları (+11…+31 SS) matematikçinin M1'de görülmüş çıktılarının ayrıştırmasıdır (kart 3); yazar bu sayıları kart 3'ten okudu, `d3.json` / `d3b.json` açılmadı.
15. **(Sürüm 3.2)** md. 108 ve md. 109 kararları hiçbir kapı, güç ya da T3 sonucu görülmeden verildi ve işlendi; K6'nın yeni sözcük tarafı (ayet içi komşu sınıf + ayet sonu sabit) ve
    K5 / K7 parça kuralı sonuç görülmeden yazıldı. Sürüm 3.2'de komşu sınıflı bir duman koşusu yalnız bayt eşitlik için yapıldı (B = 9; red tanım gereği imkânsız; çıktı okunmadı).
16. **(Sürüm 3.3)** md. 110 kararları hiçbir kapı, güç ya da T3 sonucu görülmeden verildi. Kart 6'nın yeniden yazımı matematikçinin tanım incelemesine ve aritmetiğine dayanır
    (kart 5; Kur'an verisi okunmadı); K6′ tanımı, kollarda ortak kurallar ve D3v kısa ayet rejimi sonuç görülmeden yazıldı. Bu sürümde yalnız betik öz-sınaması ve bayt eşitlik
    dumanları koşuldu (çıktılar okunmadı; yalnız `cmp`).
17. **(Sürüm 3.4)** md. 111 kararı hiçbir kapı, güç ya da T3 sonucu görülmeden verildi. D3v tohum / çekiliş sırası (Z-4), Kart 8 (c) ve Kart 12 seçenekleri sonuç görülmeden
    yazıldı. Kart 12 (b)'nin 0,5 eşiği matematikçi kart 4 S2.3'ün **öngörüleri** (|m_6| ≈ 0,55–0,83; ölçülmedi) bilinirken seçildi → etiket **"aranırken bulundu"** (Kart 12'de
    yazılı). Bu sürümde yalnız betik öz-sınaması ve kapalılık denetimi koşuldu.
18. **(Sürüm 3.5)** md. 112 kararları hiçbir kapı, güç ya da T3 sonucu görülmeden verildi. D3v ayet sınırı tek tanımı (Z-6), (c) altındaki şansla düşme yüzdeleri ve V-8 örtük boyut
    eki sonuç görülmeden yazıldı; yüzdeler aritmetiktir (binom, normal yaklaşım). Bu sürümde yalnız betik öz-sınaması ve kapalılık denetimi koşuldu.
19. **(Sürüm 4.1)** md. 114–116 kararları hiçbir kapı, güç ya da T3 sonucu görülmeden verildi: K5 kararı yalnız alan adlarıyla (md. 115), K7 ölçütü morfoloji / i'râb düzeyinde,
    harf istatistiği olmadan (md. 116; dilbilimci kartı). B1–B7 aritmetik ve sentetik dayanaklıdır (matematikçi kart 7). Kriptolog K7 listesinin içeriğini okumadı (§11.3 madde 39).
20. **(Sürüm 4.2)** md. 117–119 kararları hiçbir kapı, güç ya da T3 sonucu görülmeden verildi (md. 117 morfoloji / i'râb düzeyinde; md. 118–119 usul). Kapı dosyası yalnız
    sentetik verilerle sınandı; duman çıktılarının karar alanları okunmadı (§16.2 sürüm 4.2 notu).
21. **(Sürüm 4.3)** md. 120–123 kararları hiçbir kapı, güç ya da T3 sonucu görülmeden verildi (md. 120 ortam / usul; md. 121 uygulama tanımı; md. 122 kod düzeni; md. 123 K6 tanım
    boşluğu, aritmetikle). Kapı-2 yalnız sentetik verilerle sınandı; sadakat için duman çıktılarının yalnız `kosullar` / `tablo` alanlarının kanonik SHA'sı ve tohum sayısı okundu
    (karar alanları okunmadı; §16.2 sürüm 4.3).

### 11.2 Kriptoloğun bilgisi
Kriptolog genel bilgi olarak Arapçada ال öneki, kök-kalıp biçimbilimi ve fâsıla düzeninin varlığını bilir; bu bilgi Kur'an harf akışının ölçümü değildir.

### 11.3 Bu taslak yazılırken Kur'an üzerinde yapılan her şey
Sürüm 0 (2026-12-08): 1. Dosya SHA256'ları. 2. `taban_kunyesi.json` ve `turetilmis_md83.json` için anahtar yapısı (alan adları). 3. `harf_top` toplamı ve §4 eşik tablosu
(sûre başına boylar ekrana basılmadı — öz-beyan; denetçi doğrulayamaz, boylar yapısal). 4. Örnek ayet metinleri (`metin_taban.metin`) ve mealler okundu. 5. Depoda
"otokor / kasiski / fft / periyodogram" dosya adı araması. 6. Başka Kur'an verisi okunmadı.
Sürüm 1 (2026-12-08): 7. Örnek ayetler yeniden `metin_taban.metin(s, a, kol)` ile alındı ve belgeye **ham bayt** olarak yazıldı (NFC yok); yazım sırasında her örneğin
`metin()` çıktısının (ya da onun boşlukla ayrılmış ilk token(lar)ının) alt dizgisi olduğu bayt düzeyinde denetlendi: 2:1, 2:3 (son token), 19:1, 33:35 (ilk 5 token), 37:1, 37:2, 37:3, 55:13, 77:15, 108:1, 108:2, 108:3
(12:39 örneği sürüm 1'de kartlardan çıktı). Belgedeki öteki Arapça parçalar harekesiz tekil biçimlerdir (ال, بعدما, ى, ـٔ, ۦ, ۥ), ayet örneği değildir. 8. Mealler `notlar/okuma_metni.json` `meal` alanından (33:35 kısaltılmış).
9. `turetilmis_md83.json` anahtar yapısı yeniden okundu (alan adları; §11.1 madde 8 beyanı için); değer okunmadı. 10. KARARLAR md. 28g, 58b, 71, 72i/q, 78, 83, 83a ve TUR3 §2.8 metni okundu.
Sürüm 1.1 (2026-12-08): 11. KARARLAR md. 72i ve 72q metni (Kart 5 alıntıları için) ve md. 78 satırı ("T4 test olarak Aşama 3'e") okundu. 12. `tablolar/aile3_donusum.json`'un
üst düzey anahtar adları okundu (iskelet eşlemesinin yerini göstermek için; Kur'an metni değil, yapısal tablo). 13. Kart metinlerindeki Arapça örnekler sürüm 1'den değiştirilmeden
taşındı (yeni örnek yok). Sentetik: betik 1.1 öz-sınaması ve iki duman çıktısının yeniden üretimi (§16.2); binom üst sayımları (scipy; yalnız aritmetik).
Sürüm 2 (2026-12-08): 14. KARARLAR md. 106 ve md. 78 metni okundu (güç cümlesi md. 78'den kopya). 15. 91:1, 91:2, 91:3 `metin_taban.metin(91, a, "ana")` ile alındı ve kartlara
**ham bayt** olarak yazıldı (yeni örnek; Kart 10, 11); 33:35 ilk token'ları sürüm 1'den. Mealler `notlar/okuma_metni.json` `meal` alanından. Yazımdan sonra her örneğin
`metin()` çıktısının alt dizgisi olduğu bayt düzeyinde denetlendi. 16. Yapısal aritmetik (Kur'an verisi değil): Bin(500; 0,05) üst sayımı; P = 2..25 çiftlerinde eşitlik / kat oranı.
Sentetik: §16.2 sürüm 2 satırları.
Sürüm 3 (2026-12-08): 17. **Kur'an metni açılmadı:** `veri/` açılmadı, `metin_taban` içe aktarılmadı; Kart 10 / 11'deki Arapça parçalar (33:35 ilk dört token, 91:1, 91:1–3) sürüm 2
metninden bayt olarak kopyalandı (yazımdan sonra kopyaların eski metnin alt dizgisi olduğu bayt düzeyinde denetlendi); 33:35 meali eski kart metninden kısaltıldı (Ö-6). 18. KARARLAR
md. 107 metni okundu. 19. `tablolar/aile3_donusum.json` `rasm2_alfabe` ve `iskelet` alanları okundu (yapısal tablo; 8. kapı koşulunun eşlemesi için; Kur'an metni değil).
20. Kur'an verisi üzerinde hiçbir sayım yapılmadı. Sentetik: §16.2 sürüm 3 satırları.
Sürüm 3.1 (2026-12-08): Kur'an metni açılmadı (günlük, belge başı).
Sürüm 3.2 (2026-12-08): 21. KARARLAR md. 106–109 metni okundu. 22. Kart 6 örnekleri (55:13, 37:1, 37:2) ve Kart 10 / 11'den kalan örnekler (33:35 ilk tokenlar, 91:1–3) için
`metin_taban.metin(s, a, "ana")` çağrıldı; belgedeki Arapçanın `metin()` çıktısının alt dizgisi olduğu bayt düzeyinde denetlendi (55:13, 37:1, 37:2, 91:1, 91:2, 91:3 tam ayet; 33:35
belgede ilk tokenlarıyla). **Düzeltme (sürüm 3.3; denetçi rapor 4 Ö-4):** 91:1–3'ün Arapçası sürüm 3.1'den beri belgede yok (Kart 10 / 11 çıkarıldı; §6.3'te yalnız "91:1–3
türü" atfı) → bu üç ayet için beyan yanlıştı: **91:1–3 belgede yok; denetlenmedi.** 55:13, 37:1, 37:2 ve 33:35 için beyan doğru. 23. Mealler `notlar/okuma_metni.json` `meal` alanından okundu (55:13, 37:1, 37:2; değişmedi). 24. Matematikçi kart 1–4 ve denetçi rapor 0–3'ün Tur 3–4
kart satırları okundu (alıntı için). Kur'an verisi üzerinde hiçbir sayım yapılmadı.
Sürüm 3.3 (2026-12-08): 25. KARARLAR md. 110 metni okundu. 26. Kart 6 örnekleri için `metin_taban.metin(s, a, "ana")` çağrıldı (55:13, 37:1, 37:2); tam ayet metinleri
ile 37:1 / 37:2'nin ilk ve son tokenları (Kart 6'da ayrıca yazılanlar) belgedeki Arapçanın `metin()` çıktısının alt dizgisi olarak bayt düzeyinde denetlendi. Mealler
`notlar/okuma_metni.json` `meal` alanından (değişmedi). 27. Matematikçi kart 5 ve denetçi rapor 4 okundu (alıntı için). "≈ %8" (6236 / ≈ 77 bin) §11.1 madde 2'deki bilinen
token sayısından aritmetiktir; Kur'an verisi üzerinde hiçbir sayım yapılmadı.
Sürüm 3.4 (2026-12-08): 28. KARARLAR md. 107 ve md. 111 metni, denetçi rapor 3 (§10, Ö-2) ve rapor 5, matematikçi kart 1, 2 ve 4 (S2.3, S4-4) okundu (alıntı için). 29. **Kur'an
metni açılmadı:** `metin_taban` çağrılmadı, `veri/` açılmadı; Tur 4 kartlarında Arapça örnek yok (örneksizlik gerekçeleri kartlarda). 30. Yapısal aritmetik (Kur'an verisi değil;
scipy): normal yaklaşımla tek P'de m kaymasının max |z| yanlış alarmına etkisi (24 P, c = 3,078) ve Bin(500; p)'nin 37'yi aşma olasılıkları (Kart 12).
Sürüm 3.5 (2026-12-08): 31. KARARLAR md. 112, denetçi rapor 6 ve matematikçi kart 6 okundu (alıntı için). 32. **Kur'an metni açılmadı:** `metin_taban` çağrılmadı, `veri/`
açılmadı; Kart 9'da Arapça örnek yok. 33. Yapısal aritmetik (Kur'an verisi değil; scipy): P(Bin(500; 0,05) > 37) = 0,0077; ölçüt (ii) için Φ((0,468 − 0,505) / (0,289 / √500))
≈ 0,0021; koşul başı ≈ 0,0097, 8 / 9 koşulda 1 − 0,9903⁸ ≈ 0,075, 1 − 0,9903⁹ ≈ 0,084.
Sürüm 4 (2026-12-08, Mercek Oturum 24): 34. KARARLAR md. 25 ve md. 113 metni, denetçi rapor 7 okundu. 35. **Kur'an metni açılmadı:** `metin_taban` çağrılmadı, `veri/` açılmadı.
36. K5 önerisi için `tablolar/nakarat_katmani.json` (SHA256 `e77b7c40…acbd1f2`) yalnız **yapısı** okundu: üst anahtarlar (`_meta`, `nakarat3`, `nakarat2`), alt anahtarlar
(`ayet`, `obek`, `sayim`; ayet kaydında `obek`, `rol_ilk`, `rol_son`), rol değer kümesi (`temsilci`, `tekrar`, `temsilci_ic`, `ic_gecis`), `_meta` tanım / uyarı metni ve
üreten betiğin (`betikler/nakarat_katmani.py`) belge dizgisi ile `katman()` kuralı. Yapı dökümü yan ürün olarak sözlük boylarını ve birkaç öbek anahtarını (sûre no + kalıp
metni) ekrana bastı; bunlar T3 ile ilişkilendirilmedi, `sayim` alanının değerleri okunmadı. Harf akışı ölçülmedi.
Sürüm 4.1 (2026-12-08, Mercek Oturum 24): 37. KARARLAR md. 113–116 metni, matematikçi kart 7 ve dilbilimci kartı `dilbilimci_k7_1.md`'nin ölçüt bölümü okundu (kartta dilbilimcinin
33:35, 4:23, 9:112, 59:23 parçaları ve mealleri görüldü; belgeye yeni Arapça örnek taşınmadı). 38. **Kur'an metni açılmadı:** `metin_taban` çağrılmadı, `veri/` açılmadı;
`nakarat_katmani.json` yalnız `sha256sum` ile (içerik okunmadı). 39. `tablolar/aile3_k7_liste_TASLAK.json`'dan yalnız üst anahtarlar, `_meta` anahtar adları, `liste` öğesinin alan
adları ve `liste` uzunluğu (67) okundu; ayet kimlikleri, öğe sayıları ve Arapça örnekler okunmadı. 40. Sentetik M1 dosyaları `d3.json` / `d3b.json`: yalnız üst anahtar adları ve
`sha256sum` (Kur'an verisi değil). 41. Yapısal aritmetik (Kur'an verisi değil; scipy): c = Φ⁻¹(1 − (1 − 0,95^{1/24})/2) = 3,07079; 0,5 − 2,5 · 0,289 / √500 = 0,46769; B1'in iki
eşiğinin ayrıştığı pencere Σ ∈ [23 385, 23 399] (n = 500); 170 / 200 ve 169 / 200 tek yönlü alt sınırları 0,8021 / 0,7966.
Sürüm 4.2 (2026-12-09, Mercek Oturum 24): 42. KARARLAR md. 117–119 metni, denetçi rapor K7-1'in Z-4 maddesi okundu. 43. **Kur'an metni açılmadı:** `metin_taban` çağrılmadı,
`veri/` açılmadı; `tablolar/aile3_k7_liste.json` ve `aile3_k7_liste_TASLAK.json` açılmadı (yalnız `ls` ile dosya adları). Proje kuralı gereği `turkce_denetim.py`
(`tablolar/` içinden; kök–Türkçe karşılık kapsamı denetimi, harf akışı istatistiği yok) koşturuldu; çıktısından yalnız "karşılıksız kök 0" satırları okundu. 44. Sentetik: kapı dosyası öz-sınaması ve dumanlar
(kök 96); `tablolar/aile3_donusum.json`'un `rasm2_alfabe` ve `iskelet` alanları (yapısal tablo) ve M1 `d3.json` / `d3b.json`'un `z_ort_P2..25` alanı okundu (Δz_P; Kur'an verisi değil).
Başka hiçbir Kur'an verisi okunmadı; hiçbir sıklık, otokorelasyon, periyot, entropi ya da p hesaplanmadı.
Sürüm 4.3 (2026-12-09, Mercek Oturum 25): 45. KARARLAR md. 118–123 metni, denetçi rapor KAPI-1 ve temsilci notu `temsilci_seviye_25.md` okundu. 46. **Kur'an metni açılmadı:**
`metin_taban` çağrılmadı, `veri/` açılmadı (kanca sınamalarında `veri/kuran_veri.json` yolu yalnız kanca fonksiyonuna verildi; gerçek açılış denemeleri `notlar/YAPILACAKLAR.md`
ile ve hepsi kancada durdu; içe aktarma sınaması 12c depoda **var olmayan** `veri/__kanca_yok_deneme__` yolunu dener). 47. Sentetik: kapı-2 öz-sınaması, dumanlar (kök 96) ve
depo dışında bir kopyada tuzak dosyalarla (`{"TUZAK": …}`; Kur'an verisi değil) yol sınaması. `turkce_denetim.py` bu sürümde koşturulmadı (tablolara dokunulmadı).
Başka hiçbir Kur'an verisi okunmadı; hiçbir sıklık, otokorelasyon, periyot, entropi ya da p hesaplanmadı.

## §12 Ortam
Python 3.13.18, numpy 2.5.3, scipy 1.18.1 (gerçek kipte denetlenir). `PYTHONHASHSEED=0` (betik yoksa durur).
**Sürüm 4.2 (md. 119; iki dosya):** kapı dosyası (`aile3_t3_kapi.py`) da aynı ortamı **katı** denetler (sürüm ya da `PYTHONHASHSEED` tutmazsa durur); `OMP_NUM_THREADS`,
`OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `NUMEXPR_NUM_THREADS` = 1 numpy yüklenmeden önce kurulur (tek iş parçacıklı hesap: paralel ve seri koşu bayt eşit). ~~Paralel çalışma
`multiprocessing` "fork" bağlamıyla~~ (sürüm 4.2; md. 120 ile değişti) → **sürüm 4.3: paralel çalışma her platformda `multiprocessing` "spawn" bağlamıyla** (Windows'ta fork yok;
Linux'ta da spawn → Linux'ta sınanan yol Windows'takiyle aynı). İşçi sayısı `--isci` (sonucu değiştirmez; yapılandırma SHA'sına girmez; öz-sınama 13 paralel (spawn) = seri bayt
eşitliğini sınar; Linux'ta denetçinin iki parmak izi 2 spawn işçisiyle de eşit, §16.2). Ortam (`nproc` = 2, 2026-12-09) kapı ve güç sürelerini belirler (§8.2, §8.3). Kur'an kipi
dosyası aynı denetimleri yapar.
**Sürüm 4.3 — Windows (md. 120, kullanıcı: "(b) Doğrudan Windows"):** sürümler **değişmez** (Python 3.13.18 — python.org'da Windows kurucusu olmadığından `uv python install 3.13.18`;
numpy 2.5.3; scipy 1.18.1; katı denetim). Kapı için ayrı sanal ortam **depo dışında** (`$HOME\kapi-venv`; depo içindeki bir sanal ortam körlük kancasına takılır — denetim KAPI-2 Z-1), paketler `requirements_kapi.txt`'ten (numpy==2.5.3, scipy==1.18.1; kapının ve yüklediği
betiklerin standart kitaplık dışında içe aktardığı yalnız bunlar; depodaki `requirements.txt` (numpy 2.5.5) kapıya **uygulanmaz**). Kapı-2'nin Windows uyarlamaları: dizin fsync'i
yalnız POSIX'te; metin dosyaları `newline="\n"`, UTF-8 (çıktı baytları platformdan bağımsız); `os.replace` WinError 5 / 32'de 5 × 0,5 sn yeniden denenir (antivirüs / dizinleyici
kilidi); konsol çıktısı UTF-8 (`errors="replace"`); öz-sınama alt süreçleri `PYTHONUTF8=1`, `CREATE_NEW_PROCESS_GROUP`, sert sonlandırma `taskkill /F /T`.
**Platform kaydı (Y-8):** `yapilandirma.ortam` = python, numpy, scipy, `platform` (`platform.system()`), `makine` (`platform.machine()`). Platform yapılandırma SHA'sına **girer**:
koşu bir platformda başlayıp başka platformda sürdürülürse iki platformun birimleri karışmasın diye sürdürme durur (md. 118 kuralı). Katı denetim yalnız üç sürümü karşılaştırır
(platform serbesttir). `kosullar` / `tablo` alanları yapılandırmayı içermez → çapraz platform parmak izi bu kayıttan etkilenmez. **Kapı ve Kur'an koşusunun aynı platformda
yapılması şartı kullanıcıya ayrıca sorulacak** (md. 120 son cümlesi; §17 ön şart 15); kapı-2 yalnız bilgiyi kaydeder. **md. 124 (kullanıcı: "(a) Aynı platform (Windows)"):** Kur'an koşusu da kapı koşusunun yapıldığı Windows makinesinde, aynı Python / numpy / scipy üçlüsüyle yapılır; çapraz parmak izi eşitliği tek başına yetmez (denetim KAPI-2 Z-5). **Kancanın bilinen Windows sınırı (denetim KAPI-2 Z-7):** `\\?\` / UNC önekli yollar (`\\?\C:\…`, `\\.\C:\…`, `\\localhost\C$\…`) depo dışı sayılır; bu yollar yalnız kasıtlı kodla doğar, kapı ve Kur'an kipi bunları üretmez.
**Çapraz platform parmak izi (Linux referansı; kapı-1 = kapı-2):** `--duman --R 2 --B 9 --isci 1` (9 koşul) → `kosullar` alanının kanonik SHA256'sı
(`json.dumps(sort_keys=True, ensure_ascii=False, separators=(",", ":"))`, UTF-8) `95d788206abb01803ff8253cdcb1df54da13f2e2d472238bf3359f16c2097f7b`;
`--duman --guc --R 1 --B 9 --diller 3` → `tablo` alanının kanonik SHA256'sı `c59e30a81cc073663ff822e68d47c79e0acef68beb4497775d7825a6eab28e66`. Windows'ta kapıdan önce aynı iki
duman koşulur ve karşılaştırılır; eşit değilse fark kayda geçer ve kullanıcıya dönülür.
**Windows işletimi (Y-6, Y-11, Y-12; metin):** depoda `.gitattributes` (`* -text`) var; klonlamadan sonra §3.1 SHA'ları `Get-FileHash -Algorithm SHA256` ile denetlenir (CRLF'ye
dönmüş dosya SHA'yı değiştirir, kapı zaten durur). PowerShell: `$env:PYTHONHASHSEED="0"; $env:PYTHONUTF8="1"` ve `$HOME\kapi-venv\Scripts\python.exe betikler\aile3_t3_kapi.py …`.
Uzun koşuda uyku / hazırda bekletme kapatılır, Windows Update yeniden başlatması ertelenir; depo OneDrive ile eşitlenen bir klasörde olmaz. Linux'taki PR_SET_PDEATHSIG Windows'ta
yoktur: ana süreç Görev Yöneticisi ile öldürülürse spawn işçileri yaşayabilir → sürdürmeden önce `Get-Process python` ile artık süreç kalmadığı denetlenir.

## §13 Parmak izi, dondurma, koşu düzeni (yer tutucular)
1. Sürüm 2: md. 106 kararları işlendi; ikinci null ve kesişim kararı betikte (sentetik kip). Sürüm 3: md. 107; koşulamadı kuralı (Z-3), komşu sınıf seçeneği, kenar sabit
   seçeneği, `parca_no` (Ö-3) betikte. Sürüm 3.2 (bu sürüm): md. 108 / 109 → betikte `KARAR_KESISIM = "kat_P"`, `KARAR_KARISTIRMA = "komsu_sinif"` (sentetik duman kipinin komut
   satırı varsayılanları bayt eşitlik için değişmedi). Sürüm 3.3: md. 110 (T4 hiç hesaplanmaz; Markov-2 tek model) — **betik değişmedi** (betikte T4 yok; tek model betiğin
   tek yolu); Kart 6 yeniden yazıldı. Sürüm 3.4: md. 111 (K5 + K6 + K7; K6 kol kapısı D3v) — **betik değişmedi**; D3v tohumu / çekiliş sırası (Z-4); Tur 4 kartları (8, 12, 9). Sürüm 3.5: md. 112 (K3 koşulmaz; (iii) yalnız raporlanır) — **betik değişmedi**;
   D3v ayet sınırı tek tanımı (Z-6); Kart 9 son metni. **Ön-kayıt sürüm 4 (metin):** md. 113 (V paketi toplu onay) — **betik değişmedi**; denetçi rapor 7 Ö-20…Ö-22;
   K5 girdisi önerisi. **Ön-kayıt sürüm 4.1 (metin; bu sürüm):** md. 114 (Mod C belirsiz), md. 115 (K5 girdisi), md. 116 (K7 ölçütü); matematikçi kart 7 B1–B7 — **betik değişmedi**.
   İş planı `notlar/ekip_masasi/aile3_asama1/kriptolog_surum4_betik_plani.md`.
   **Betik sürüm 4 (sıradaki; dondurma ön şartı 3):** Tur 4 kararları (md. 112, 113), Tur 5 kararları (md. 115 K5 girdisi, md. 116 K7 ölçütü ve donmuş liste) ve B1–B7 tek tanımları (sürüm 4.1) koda işlenir; md. 111 kollarının kodu (§9.2 ortak kurallar; kesimli kollarda (s, k) `parca_no`, boş olmayan kesim numarası; K6 Markov köprüsü, ayet içi
   komşu sınıf karıştırma ve ayet son token sabitliği); kapı dilleri (D3, D3b, D3c, het, D3c iskelet izdüşümü; K6 kol kapısı için kısa ayet rejimli D3v, §8.2 sürüm 3.4 tohumu) ve kapı / güç tohum şeması (§8.2, §8.3) betiğe alınır (kaynak `mt_sentetik.py` SHA'sı §3.1); `aile3_t3.py`'ye Kur'an kipi (metin_taban `tum_ayetler`,
   rasm-2 / iskelet akışları ve token sınırları, komşu sınıf harf indisleri karakterle, SHA denetimleri, iki null, K5–K7, `TohumKaydi` (iki null, sûre numarasıyla, Ö-3), D_MIN = 1
   assert'i, `KESISIM` / `KARISTIRMA` sabitleri — sürüm 3.2'de `KARAR_*` değerlerine bağlandı; kapı / güç / Kur'an kodu komut satırından değil bu sabitlerden okur; md. 112b
   için kapı karar sabiti: (iii) betimleme, eşik 0,179 yalnız "aşıldı" işareti; ham kol kodu yok, md. 112a) yazılır.
1a. **İki dosyalı düzen (md. 119; sürüm 4.2; §3.3):** kapı / güç / sentetik → `betikler/aile3_t3_kapi.py` (**kapı-2**, SHA256 `46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4`; kapı-1 `68e5f4e5…`
   denetimde KALDI, rapor KAPI-1; kapı-2 yeniden denetlenmedi); Kur'an kipi → `betikler/aile3_t3.py` sürüm 4 (yazılacak; çekirdeği kapı dosyasından **içe aktarır**, md. 122).
   Kapı dosyası Kur'an verisini okumaz (denetim kancası + canlılık sınaması + modül assert'i; kanca yalnız kapı kiplerinde, §3.3).
2. §8.2 kapısı (AÇIK-10 / AÇIK-11 md. 109 / md. 108 ile seçildi; V paketi md. 113 ile onaylandı; **kapı dosyası denetlendikten sonra** (md. 119; Kur'an kipi yazılırken koşturulabilir);
   8 koşul + K6 kol kapısı, md. 111; karar (i) + (ii) + V-7, (iii) yalnız raporlanır, md. 112b) → `ciktilar/aile3/t3_kapi_onkayit.json` (SHA ‹…›). Düşerse kullanıcıya dönülür.
   Komut: `AILE3_A1_KAPI_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/aile3_t3_kapi.py --kapi --isci 2` (arka plan; ilerleme ve kalan süre stderr'de; süre
   `t3_kapi_onkayit.gunluk.json`'da, SHA'ya giren çıktının dışında). Windows (md. 120; PowerShell): `$env:PYTHONHASHSEED="0"; $env:PYTHONUTF8="1"; $env:AILE3_A1_KAPI_ONAYI="evet"`
   ardından `$HOME\kapi-venv\Scripts\python.exe betikler\aile3_t3_kapi.py --kapi --isci 2` (önce aynı ortamda `--ozsinama` rc 0 ve §12 çapraz parmak izi).
2a. **Kesinti ve sürdürme (md. 118; kullanıcı: "(a) Kaldığı yerden sürsün"; kapı ve güç koşularına uygulanır):** her tamamlanan **tekrar birimi** (kapı: koşul × tekrar; güç: dil × tekrar,
   14 hücre) ayrı ara kayıt dosyasına (`ciktilar/aile3/ara/t3_kapi/`, `…/t3_guc/`) **atomik** yazılır (geçici dosya + fsync + `os.replace`). Koşu kesilirse **aynı komut** yeniden verilir:
   ara kayıttaki birimler atlanır, kalanlar **aynı tohumlarla** hesaplanır. Ara kayıt dizinindeki yapılandırma dosyasının SHA'sı (kip, kök, R, B, koşul / dil kümesi, sabitler,
   bağımlılık SHA'ları, ortam, Δz_P SHA'sı) bu koşununkiyle eşleşmezse ya da bir birimin tohumları beklenen şemayla eşleşmezse koşu **durur** ve kullanıcıya dönülür. Son çıktı
   yalnız ara kayıtlardan, birim sırasıyla kurulur; süre alanı içermez → **sürdürülen sonuç kesintisiz koşuyla bayt eşittir** (sentetik öz-sınama 13: yarıda SIGKILL ile öldürülüp
   sürdürülen duman = kesintisiz duman; §16.2). Birleştirmede bütün tohum demetlerinin tekilliği yeniden assert edilir. Bu "yeni tohumla yeniden koşma" değildir; V-7'nin
   **"yeni tohumla yeniden koşma yok"** kuralı aynen geçerlidir. Gerçek koşuya (§13 madde 7) uygulanması **dondurma kartında sorulur** (md. 118; §17 ön şart 14).
2b. **Kapı dosyasının SHA'sı ve geçersizlik (md. 119):** kapı ve güç çıktısı `yapilandirma.bagimliliklar` alanında kapı dosyasının ve okuduğu / içe aktardığı her dosyanın
   (§3.3 listesi) SHA256'sını taşır; koşu başında hepsi denetlenir. **Kapı koşusundan sonra bu dosyalardan herhangi biri değişirse kapı koşusu geçersizdir** (yeniden koşmak
   Seviye 3 karardır; yeni tohum kullanılmaz). Güç ölçümü başlarken ve dondurmada (parmak izi) kapı çıktısındaki bağımlılık SHA'ları bugünkü dosyalarla karşılaştırılır; tutmazsa durur.
   **Sürüm 4.3 (Y-10):** bağımlılık SHA'ları koşu **sonunda**, birleştirmeden önce de yeniden denetlenir. Kapı dosyasının denetimden sonraki SHA'sı koşudan önce bu maddeye ve §3.1'e
   yazılır — bugün **kapı-2 `46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4`** (yeniden denetim bekliyor). md. 122 gereği kapı dosyası Kur'an koşusunun da bağımlılığıdır.
3. §8.3 güç ölçümü → `ciktilar/aile3/t3_guc_onkayit.json` (SHA ‹…›); §8.5 tablosu ve §8.4 çelişki notunun ölçüm satırları §8.1 kuralıyla doldurulur (md. 78 cümlesi değişmez; md. 106c).
   Komut: `AILE3_A1_GUC_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/aile3_t3_kapi.py --guc --isci 2` (kapı çıktısından sonra; kesinti kuralı madde 2a; Windows'ta madde 2'deki
   PowerShell biçimiyle, `AILE3_A1_GUC_ONAYI`).
4. Karıştırılmış gerçek iskelet denemesi (K-3 §13.3a emsali; Kur'an harflerini okur; S değeri raporlanmaz) — **dondurma kartıyla birlikte** kullanıcıya sorulur.
5. Denetçi denetimi (ön-kayıt + iki betik dosyası). 6. **Dondurma (Seviye 3):** `tablolar/aile3_t3_parmak.json` (SHA ‹…›), içinde **iki betik dosyası** (`aile3_t3.py`, `aile3_t3_kapi.py`), bu metin, girdi dosyaları ve akış SHA'ları (§3.1; K5 için `nakarat_katmani.json`, K7 için
   donmuş liste `aile3_k7_liste.json` ve `aile3_k7_liste.py`, V-8 için `d3.json` / `d3b.json` ve Δz_P vektörü), kapı ve güç çıktıları ve kapı çıktısındaki bağımlılık SHA'larının bugünkü dosyalarla eşitliği (madde 2b).
7. **Gerçek koşu (Seviye 3, T2'den sonra, oturumun tek koşusu):** `AILE3_A1_KOSU_ONAYI=evet PYTHONHASHSEED=0 python3 betikler/aile3_t3.py --kuran`;
   çıktı `ciktilar/aile3/t3_sonuc.json` (SHA'ya giren; süre `t3_sonuc.gunluk.json`'da, D-10); ardından denetçi koşu denetimi; kayıt §16.3.

## §14 Sapma usulü
Dondurmadan sonra bu metin ve betikler değişmez. Her değişiklik: (i) gerekçe, (ii) sonucun görülüp görülmediği, (iii) etkilenen hücreler ile §16'ya "sapma" olarak
yazılır; Seviye 3 kullanıcı kararı (md. 58c). Sonuç görüldükten sonraki değişiklik ana hükmü değiştirmez; yalnız betimleme kolu olur. Dondurma öncesi sürüm farkları
sapma değildir, günlükte ve §16.1'de listelenir. §8.2 / §8.3 çıktısı görüldükten sonra §8.1 eşiği, §8.2 kapısı, D_MIN, karıştırma kipi (kapsam ya da komşu sınıf; md. 109), sınıf tanımı, kesişim biçimi (md. 108), Markov model havuzu (md. 110b), betiğin karar sabitleri (`KARAR_KESISIM`, `KARAR_KARISTIRMA`), ölçüt (iii)'ün rolü ve betimleme eşiği (md. 112b), K6 kol kapısı (D3v, md. 111; ayet sınırı tanımı sürüm 3.5), K5 girdisi (md. 115), K7 ölçütü, harf-i cer okuması ve donmuş liste (md. 116, md. 117), B1–B7 tek tanımları (sürüm 4.1), kesinti ve sürdürme kuralı (md. 118),
kapı dosyası ve bağımlılıkları (md. 119; sürüm 4.2 uygulama tanımları U-1…U-8 dahil) ve tasarım değiştirilirse bu bir
sapmadır. md. 108 / 109 / 110 / 111 / 112 / 113 / 115 / 116 / 117 / 118 / 119'un kendisini dondurmadan önce değiştirmek de yeniden açmadır (Seviye 3). Kapı koşusundan sonra kapı dosyasının
ya da bağımlılıklarının değişmesi kapı koşusunu geçersiz kılar (md. 119; §13 madde 2b).

## §15 Açık noktalar (dizin; kartların tam metni §17'de)

**Karara bağlananlar:** AÇIK-7 → "(c) İkinci karşılaştırma" (md. 106a) · AÇIK-1/2 → "(c) Her aşama ayrı aile" (md. 106b) · AÇIK-8 → "(b) md. 78 cümlesi aynen" (md. 106c) ·
AÇIK-9 → "(b) md. 28g aynen" (md. 107; kapıya 8. koşul) · **AÇIK-11 → "(c) Aynı ya da katı periyot" (md. 108; `kat_P`)** · **AÇIK-10 → "(b) Komşu tür korunarak" (md. 109;
`komsu_sinif`; birim rasm-2 token, itiraz edilmedi)** · **AÇIK-3 → "(b) Hiç hesaplanmasın" (md. 110a; md. 78'den kısmi sapma)** · **AÇIK-6 → "(a) Tek model" (md. 110b)** · **AÇIK-4 → "(b) Kafiye yerinde tutularak"
(md. 111; K5 + K6 + K7, K6 kol kapısı D3v, geri çekilme kuralı, güç ≈ 0 uyarısı kayıtta)** · **AÇIK-5 → "(a) Koşulmasın" (md. 112a; K3 yok, kırılgan yalnız K1 / K2)** ·
**AÇIK-12 → "(c) Yalnız raporlansın" (md. 112b; kapı kararı (i) + (ii) + V-7; (iii) betimleme; bedel cümlesi §10)** ·
**V paketi (Kart 9) → "(a) Toplu onay" (md. 113; V-1, V-2, V-4…V-8, V-8'in örtük tek null boyutu eki dahil)** ·
**K5 girdisi (Kart 13; ön şart 4) → "(a) İlk geçiş kalsın" (md. 115)** · **K7 ölçütü (Kart 14; ön şart 5) → "(b) Orta — 67 ayet" (md. 116)** · Mod C bilgi sorusu (karar kartı
değil) → "Hatırlamıyorum" (md. 114; körlük beyanında "belirsiz") · **K7 harf-i cer okuması (Kart 15) → "(b) Geniş okuma — 68 ayet" (md. 117)** · **Kesinti (Kart 16) → "(a) Kaldığı
yerden sürsün" (md. 118)** · **Kapı sırası (Kart 17; Seviye 3) → "(a) Erken başlasın" (md. 119)**.
Seçilmeyenler: AÇIK-11 "yalnız iki p", "iki p + aynı periyot" (md. 108); AÇIK-10 "sûre içi serbest", "sûre içi, ayet son sözcüğü yerinde" (md. 109); AÇIK-3 "betimleme (md. 78
aynen)", "yalnız SHA" (md. 110a); AÇIK-6 "sûre başına model", "Markov-3" (md. 110b); AÇIK-4 "(a) K5 + K6′ + K7", "(c) kol yok" (md. 111); AÇIK-5 "(b) koşulur, kırılgan
tetikler", "(c) koşulur, yalnız betimleme" (md. 112a); AÇIK-12 "(a) 0,179 aynen", "(b) 0,5" (md. 112b); V paketi "(b) madde madde", "(c) sürüm 4 betiği ve denetiminden
sonra" (md. 113); Kart 13 "(b) `rol_ilk` ∈ {`temsilci`, `tekrar`}" (md. 115); Kart 14 "(a) dar — 24 ayet", "(c) geniş — 113 ayet" (md. 116); Kart 15 "(a) dar okuma — 67 ayet"
(md. 117); Kart 16 "(b) aynı tohumla baştan koşulur" (md. 118); Kart 17 "(b) bütün betik yazılıp denetlendikten sonra" (md. 119).

**Açık nokta kalmadı (sürüm 4.2):** AÇIK-1…AÇIK-12, V paketi ve uygulama ayrıntıları (K5 girdisi, K7 ölçütü ve harf-i cer okuması, kesinti, kapı sırası) md. 106–119 ile karara
bağlandı; bu dizinde bekleyen kart yoktur. Dondurmadan önce kalan işler karar noktası değil, dondurma ön şartlarıdır (§17 sonu). Dondurma kartıyla birlikte kullanıcıya gidecek üç soru
kayıtlıdır: körlük etiketinin yazımı (md. 114; ön şart 11), karıştırılmış gerçek iskelet denemesi (§13 madde 4; ön şart 10) ve md. 118 sürdürme kuralının gerçek koşuya uygulanması
(ön şart 14).
Açık ön-kayıt kotası (≤ 2): bu taslak bir yer tutar; yönetici öteki açık ön-kayıtları denetlemeli.

## §16 Sürüm geçmişi, çatal kaydı, sonuç

### 16.1 Sürüm geçmişi
- Sürüm 0 (2026-12-08, kriptolog, 385429a5): ilk taslak; `aile3_t3.py` iskeleti SHA256 4f570b2f…; duman çıktıları `t3_duman_D2_rho0.json` 37b8efd8…, `t3_duman_D1_rho0.json` f4979f2f…,
  `t3_duman_D2_S1_10.json` 83837775…, `t3_duman_D2_B999_sure.json` 066d1dab….
- Sürüm 1 (2026-12-08, kriptolog): denetim D-1…D-13 ve matematikçi M1–M10 işlendi (günlük, belge başı). `aile3_t3.py` sürüm 1 SHA256 0f9ae6783b7a1634493dbb627fb908f3f54ada960848578d080ae0fcc006bed4: `t3_A_dmin` + `--dmin`
  zorunlu (varsayılan yok), `karar(r, B, q)`, `S2_ELS_atlama` şeması + `--atlama`, `sure_sn` ayrı günlük dosyasına (D-10), öz-sınama genişletildi.
- Sürüm 1.1 (2026-12-08, kriptolog): denetim Y-1…Y-4, Ö-1…Ö-6 ve matematikçi kartı 2 N1–N5 işlendi (günlük, belge başı). `aile3_t3.py` sürüm 1.1 SHA256 c20c091d6dfbfc32fd0fa2874e900114e66ab206770369bcfd2471224dd8cc70:
  öz-sınamada atlama denetimi −1 dolgusuyla kesin (Ö-1); `--dmin` 1..25 denetimi ve (B + 1) < q uyarısı (Ö-2; stderr, SHA'ya giren çıktı değişmez).
- Sürüm 2 (2026-12-08, kriptolog): md. 106a / b / c işlendi (günlük, belge başı); ikinci null tanımı (§6.3), kesişim kuralı (§6.4), §8.2 kapısı yeniden yazıldı; yeni açık noktalar
  AÇIK-10, AÇIK-11. `aile3_t3.py` sürüm 2 SHA256 b8abe319a6ea4798e8f18426cf552d7a82f3598371cc7d71195b9ed7e9e40010: `sozcuk_vekil`, `karar_kesisim`, `t3_test(…, nuller, tohum_s)`, `--null` (varsayılan iki), `--kesisim`
  (iki null kipinde zorunlu), `--dmin` isteğe bağlı (varsayılan D_MIN = 1), `oz_sinama_2`; tek null (`markov`) kipinde dönüş sözlüğü ve özet alanları sürüm 1.1 ile aynı.
- Sürüm 3 (2026-12-08, kriptolog): md. 107, denetim rapor 2 (Z-1…Z-4, Ö-1…Ö-7; Z-5 yöneticide) ve matematikçi kartı 3 (S4-1…S4-5) işlendi (günlük, belge başı); Kart 10 yeniden
  yazıldı (S4-1 birleşti), Kart 11 düzeltildi, Kart 5 karara bağlandı. `aile3_t3.py` sürüm 3 SHA256 0b7c2be8f3f65154eb2575c78448ae3b65932a72cfff9739c6b373d8200f0cd9: koşulamadı
  kuralı (`_ozet`, `karar_null`, `karar_kesisim` → None; Z-3), komşu sınıf korumalı karıştırma seçeneği (`token_sinifi`, `komsu_sinif_sirasi`, `token_permutasyonu`, `--karistirma`),
  kenar sabit seçeneği (`--kenar-sabit`; S4-3), `t3_test(…, parca_no)` (Ö-3), `oz_sinama_3`; varsayılan yollarda dönüşler ve çıktılar sürüm 2 ile bayt aynı.
- Sürüm 3.1 (2026-12-08, kriptolog): denetim rapor 3 (Z-1…Z-4, Ö-1…Ö-3; Z-5 yöneticide) ve matematikçi kartı 4 (S1.2, S2.4, S3, S4-1…S4-5) işlendi (günlük, belge başı); Kart 10
  metin düzeltmeleri, Kart 11'e denetçi satırı, Kart 8'e Ö-2, Kart 9'a V-8 / V-9. `aile3_t3.py` sürüm 3.1 SHA256 e52683d970d846133bbda0cb6af85dd53fbc30a2b24b9ecc0072c15c8b52c3cc: `_ozet` tam eşitlik
  dejenerelik denetimi (Z-4), `oz_sinama_3_1` (Z-4 örneği, Ö-1 çoklu tohum); dejenerelik yokken dönüşler ve çıktılar sürüm 3 ile bayt aynı.
- Sürüm 3.2 (2026-12-08, kriptolog): md. 108 ve md. 109 işlendi (günlük, belge başı); §6.3 / §6.4 / §7 / §8 tek anlamlı (kapı 8 koşul, komşu sınıf + `kat_P`); K6 iki null'u ve
  K5 / K7 parça kuralı yeniden yazıldı (§9.2); Kart 10 ve 11 karara bağlandı; Tur 3 kartları (4, 6, 7) md. 106–109 ışığında güncellendi, Kart 8 ve 9 kısaca. `aile3_t3.py` sürüm 3.2
  SHA256 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22: `KARAR_KESISIM = "kat_P"`, `KARAR_KARISTIRMA = "komsu_sinif"`, `KESISIM` / `KARISTIRMA` bunlara bağlı,
  `oz_sinama_3_2`; komut satırı varsayılanları değişmedi; çıktılar sürüm 3.1 ile bayt aynı.
- Sürüm 3.3 (2026-12-08, kriptolog): md. 110 işlendi (Kart 4 / 7 karara bağlandı); matematikçi kart 5 ve denetçi rapor 4 işlendi (günlük, belge başı); Kart 6 yeniden yazıldı
  ((a) K5 + K6′ + K7, geri çekilme kuralıyla · (b) K5 + K6 sürüm 3.2 + K7, güç uyarısıyla · (c) kol yok); §9.2 kollarda ortak kurallar, kesim tohumu, K6 Markov köprüsü, yorum
  tabloları cümle kuralıyla. **Betik değişmedi** (sürüm 3.2, SHA256 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22).
- Sürüm 3.4 (2026-12-08, kriptolog): md. 111 işlendi (Kart 6 karara bağlandı; §9.2 K6 bağlayıcı, K6′ seçilmedi, Tablo A–D, güç uyarısı §9.2 / §10 / ek cümle 3); denetçi rapor 5
  (Z-4 D3v tohumu ve çekiliş sırası; Ö-8, Ö-9; Z-5, Ö-6, Ö-7, Ö-10 kayıt satırında) işlendi; Tur 4 kartları son hâli (Kart 8 Seviye 3, üç seçenek; Kart 12 yeni, eski V-9;
  Kart 9 V-1…V-8); §17 dondurma ön şartları listesi. **Betik değişmedi** (sürüm 3.2, SHA256 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22; yeniden doğrulandı).
- Sürüm 3.5 (2026-12-08, kriptolog): md. 112 işlendi (Kart 8 → K3 koşulmaz; Kart 12 → (iii) yalnız raporlanır, kapı (i) + (ii) + V-7; şansla düşme yeniden hesaplandı;
  sonuç raporu cümlesi §10); denetçi rapor 6 (Z-6 D3v ayet sınırı tek tanımı; Ö-11…Ö-19) ve matematikçi kart 6 (yuvarlamalar, K6 kol kapısı uyarısı, §9.2 / §10 güç
  etiketleri, V-8 eki) işlendi; Kart 8 / 12 metinleri çıkarıldı (git 8b9951b4), kayıt satırları §17'de; Kart 9 son metni; dondurma ön şartları güncellendi. **Betik değişmedi**
  (sürüm 3.2, SHA256 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22; yeniden doğrulandı).
- Sürüm 4 (2026-12-08, kriptolog, Mercek Oturum 24; yalnız metin): md. 113 işlendi (Kart 9 → V paketi toplu onay; açık nokta kalmadı; Kart 9 metni çıkarıldı — sürüm 3.5 §17'de,
  git e6cf17ff; kayıt satırı §17'de); denetçi rapor 7 Ö-20 (§6.3 "(iii) aşılır"), Ö-21 (Kart 9 denetçi notu güncellendi), Ö-22 (D3v "parça ≥ 101 harf, boşluksuz") işlendi;
  dondurma ön şartı 4 için K5 girdisi önerisi (a)/(b) (Seviye 2; karar değil); dondurma ön şartları güncellendi; betik iş planı ayrı dosyada. **Betik değişmedi** (sürüm 3.2,
  SHA256 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22; `sha256sum` ile yeniden doğrulandı, eşit).
- Sürüm 4.1 (2026-12-08, kriptolog, Mercek Oturum 24; yalnız metin): md. 114 (Mod C bilgi sorusu "Hatırlamıyorum" → §11.1 madde 9 belirsiz; etiket sorusu ön şart 11'e),
  md. 115 (K5 girdisi `nakarat3` · `rol_ilk == "tekrar"`; ön şart 4 TAMAM), md. 116 (K7 ölçütü (b), betik 00f83fe9…, taslak fc097bb3…; liste donmadı; ön şart 5 KISMEN) işlendi;
  matematikçi kart 7 B1–B7 tek tanımla (§6.2, §8.1, §8.2, §9.2 ortak kural 8) ve öneri 1–3, 5, 6 yazıldı; Kart 13 öneri metni çıkarıldı (sürüm 4 §17'de, git 9f3cbe78).
  **Betik değişmedi** (sürüm 3.2, SHA256 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22; `sha256sum` ile yeniden doğrulandı, eşit).
- Sürüm 4.2 (2026-12-09, kriptolog, Mercek Oturum 24): md. 117 (K7 geniş okuma, 68 ayet; §9.2), md. 118 (kesintide kaldığı yerden sürme; §13 madde 2a), md. 119 (iki dosyalı
  betik, kapı erken; §3.3, §13 madde 1a / 2b) işlendi; denetçi rapor K7-1 Z-4 (K7 dosya yolu ve alanı); uygulama tanımları U-1…U-8 (günlük). **Yeni dosya** `betikler/aile3_t3_kapi.py`
  (kapı-1, SHA256 68e5f4e509cbdb36e3f0ff154120fbc4e9ae0b083eef4179d37833e60d83c650; T3 çekirdeği `aile3_t3.py` 3.2'den ve D3 / D3b / het `mt_sentetik.py`'den birebir taşındı; D3c, iskelet izdüşümü, D3v, K6 köprüsü ve ayet içi
  komşu sınıf, kapı karar kuralı (B1, B2, V-7), V-8 (B3, B4, B7), güç (V-1, B4), tohum kaydı (B5), ara kayıt / sürdürme, körlük kancası, öz-sınama 1–13, duman).
  `aile3_t3.py` **değişmedi** (sürüm 3.2, SHA256 63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22).
- Sürüm 4.3 (2026-12-09, kriptolog, Mercek Oturum 25): md. 120 (doğrudan Windows; spawn; §12), md. 121 (U-4 / U-6 / S3-S4 onayı), md. 122 (Kur'an kipi kapıdan içe aktarır; kanca
  yalnız kapı kiplerinde; §3.3), md. 123 (K6 üç harfli ilk ayet gözlenen hâliyle; §9.2) işlendi; denetçi rapor KAPI-1 Y-1…Y-12 (günlük Bölüm 2). Kapı dosyası kapı-1 → **kapı-2**
  (SHA256 46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4); yeni `requirements_kapi.txt`. Kapı-2'nin Linux sonuçları kapı-1 ile bayt eşit. `aile3_t3.py` **değişmedi** (sürüm 3.2, 63a2b1d4…).

### 16.2 Sentetik denemeler (çatal kaydı; dürüst)
Hepsi `aile3_t3.py --sentetik` ya da `--oz-sinama`, sentetik parça boyları, Kur'an verisi okunmadı.
**Sürüm 0** (tasarım denemelerden önce yazıldı — öz-beyan; tek commit olduğu için git geçmişiyle doğrulanamaz, denetçi §9):
| Deneme | Sonuç | Çıktı |
|---|---|---|
| `--oz-sinama` | c_havuzlu ≡ otokor; t3_A farkı 0; üç parçalı elle hesap farkı 0; B = 19'da karar ≡ T14 kuralı (2000 / 2000) | ekran |
| `--kuran` | durdu (kapalı) | ekran |
| D2, ρ = 0, R = 1, B = 3 | çalışma sınaması | ekran |
| D2, ρ = 0, R = 40, B = 19 | yanlış alarm 3/40 = 0,075 | `t3_duman_D2_rho0.json` |
| D1, ρ = 0, R = 40, B = 19 | yanlış alarm 2/40 = 0,05 | `t3_duman_D1_rho0.json` |
| D2, S1 VIG blok, ρ = 0,10, R = 20, B = 19 | güç 20/20, P* = 7 | `t3_duman_D2_S1_10.json` |
| D2, ρ = 0, R = 2, B = 999 | süre sınaması | `t3_duman_D2_B999_sure.json` |

**Sürüm 1** (betik değişiklikleri denemelerden önce yazıldı; D_MIN değeri seçilmedi, hiçbir deneme bir değer seçmek için yapılmadı):
| Deneme | Amaç | Sonuç | Çıktı (SHA256) |
|---|---|---|---|
| `--oz-sinama` | yeni öğelerin birebirliği | t3_A_dmin(·, 1) ≡ t3_A (fark 0,0); D_MIN 12 / 21 her P'de tanımlı; S2_ELS_atlama aralığı tam 50; karar örnekleri (q 20 / 40 / 180; B 99 / 999) doğru; eski denetimler aynı | ekran |
| `--kuran`; `--sentetik` `--dmin`'siz | kapalılık / zorunluluk | ikisi de durdu | ekran |
| `t3_A_dmin` ↔ matematikçinin `mt_sentetik.t3_A_dmin` | aynı tanım mı | 50 rastgele c × D_MIN {1, 12, 21}: en büyük fark 0,0 | ekran |
| D2, S1 VIG, ρ = 0,10, R = 20, B = 19, `--dmin 1` | sürüm 0 duman koşusunun yeniden üretimi | `ayrinti` (S0, r, P*, parça, harf) sürüm 0 dosyasıyla (83837775…) birebir aynı; red 20/20 | `t3_v1_tekrar_D2_S1_10.json` a07e33cf5b05bb40a25f87db8cefc26dab6d0f00467e1100c0c5e4147419740d |
| D2, S2_ELS_atlama, a = 20, ρ = 0,05, R = 2, B = 9, `--dmin 21` | yeni şemanın çalışma sınaması (güç değil) | çalıştı; 0/2 red — **B = 9, q = 20: (B + 1) < q, red tanım gereği imkânsız** (Ö-2); sonuç bilgi taşımaz | `t3_v1_duman_atlama20.json` 403ea22a7eab7398fb096f557b14d9011c559a79ec5f0dd4bfb8f54552ac59bb |
| aynı komut ikinci kez, başka çıktı adıyla | D-10 tekrarlanabilirlik | SHA aynı (403ea22a…); geçici dosya silindi | — |
Süreler `*.gunluk.json` dosyalarında (SHA kaydına girmez). Etiket: duman / birebirlik denemesi; güç tablosu değildir.

**Sürüm 1.1** (betik değişiklikleri Ö-1 / Ö-2; yeni deneme yok, yalnız yeniden üretim):
| Deneme | Amaç | Sonuç |
|---|---|---|
| `--oz-sinama` | Ö-1 sonrası bütün alanlar | hepsi doğru; `atlama_sayi_tam_400_aralik_kumesi_50`: true; öteki alanlar sürüm 1 ile aynı |
| `--sentetik --dmin 0`, `--dmin 26`; `--kuran` | Ö-2 aralık denetimi; kapalılık | üçü de durdu |
| `t3_v1_tekrar_D2_S1_10` komutu (`--dmin 1 … --R 20 --B 19`), geçici çıktı adıyla | betik 1.1 ile yeniden üretim | `cmp` **bayt eşit** (a07e33cf…); geçici dosya silindi |
| `t3_v1_duman_atlama20` komutu (`--dmin 21 … --R 2 --B 9`), geçici çıktı adıyla | betik 1.1 ile yeniden üretim; Ö-2 uyarısı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı göründü; geçici dosya silindi |

**Sürüm 2** (betik değişiklikleri denemelerden önce yazıldı; AÇIK-10 / AÇIK-11 seçenekleri hiçbir sentetik çıktı görülmeden yazıldı; kapı ve güç koşusu yok):
| Deneme | Amaç | Sonuç | Çıktı (SHA256) |
|---|---|---|---|
| `--oz-sinama` | sürüm 2 öğeleri | sürüm 1.1 alanlarının hepsi aynı değerlerle doğru; 11 yeni `s2_*` alanı doğru: sözcük vekilinde harf çok-kümesi ve boy korunur, token permütasyonu ve token içi sıra (baştaki / sondaki / ardışık boşlukla, boş token'la), aynı tohum → aynı vekil, tek token'lı parça → vekil = gözlenen, D_MIN varsayılanı 1 ve t3_A ile fark 0,0, kesişim örnekleri (q 20; B 999 r 49/50, B 99 r 4/5; aynı / katı P*) doğru, iki null kipinde Markov ve sözcük kolları tek null kipleriyle aynı, p_∩ = max | ekran |
| `--kuran`; `--null iki` `--kesisim`'siz; `--kesisim yok`; `--dmin 26` | kapalılık / zorunluluk / aralık | dördü de durdu | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu, `--null markov --dmin 1` ve `--null markov` (`--dmin`'siz; varsayılan 1), geçici çıktı adlarıyla | sürüm 2 ile bayt eşit yeniden üretim | ikisi de `cmp` **bayt eşit** (a07e33cf…); geçici dosyalar silindi | — |
| `t3_v1_duman_atlama20` komutu, `--null markov --dmin 21`, geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| D2, ρ = 0, R = 1, B = 9, `--null iki --kesisim iki_p` | iki null yolunun işlerliği (kalibrasyon değil) | çalıştı; **B = 9, q = 20: red tanım gereği imkânsız**, sonuç bilgi taşımaz; betik her tekrarda ayrıntıyı (p'ler dahil) ekrana basar; ekran çıktısı okunmadı, yalnız özet satırına bakıldı (red_orani 0,0) — öz-beyan, süzme gösterilemez (Ö-1; yalnız sentetik, körlüğe etkisi yok); aynı komut ikinci kez → bayt eşit (geçici dosya silindi) | `t3_v2_duman_iki_D2_rho0.json` 0bb5ff91774d6583c7de01c5be6fb6f17f098c82c5305cd0479671ff1df9e5b8 |
| D2, ρ = 0, R = 1, B = 49, `--null markov` ve `--null sozcuk` (çıktı yazılmadı; ekran çıktısı atıldı) | yalnız süre (§8.2 maliyet kestirimi) | ≈ 6,5 sn / ≈ 2,9 sn (metin üretimi dahil) | — |
Çatal notu: bu sürümde tasarım seçimi için hiçbir sentetik deneme yapılmadı; işlerlik ve süre koşuları dışında koşu yok.

**Sürüm 3** (betik değişiklikleri denemelerden önce yazıldı; komşu sınıf tanımı ve kenar kuralı hiçbir T3 çıktısı görülmeden yazıldı; **kapı, güç ya da komşu sınıflı T3 koşusu yok**;
bütün koşularda standart çıktı `/dev/null`'a yönlendirildi):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` | sürüm 3 öğeleri | sürüm 1.1 ve 2 alanlarının hepsi aynı değerlerle doğru; yeni `s3_*` alanları doğru: koşulamadı (denetçinin gösterimi: boşluksuz 3 parça, sözcük null'u, B = 19 → `kosulamadi`, p None, `karar_null` None, `karar_kesisim` None üç biçimde ve ters sırada, `p_kesisim` None; aynı girdide Markov kolu koşuldu); komşu sınıf: sınıf tanımı örnekleri (ال, و + ال, ال'siz, "ل ا" ال sayılmaz, boş token), 30 vekilde komşu sınıf çift sayımları ve ilk / son sınıf korunur, token permütasyonu, 20 vekilde harf akışı = tokenların pm sırasıyla birleşimi (token içi sıra), aynı tohum → aynı vekil; 8 tokenlık dizi (sınıf dizisi A B A B A C A B): geçerli 432 dizilişin 432'si görüldü, geçersiz 0, 30 000 çekilişte ki-kare p = 0,0156 (önceden konan eşik 0,001); kenar sabit iki kipte ilk / son token yerinde; `parca_no = [1, 2, 3]` ⇔ varsayılan, farklı numara → farklı vekil | ekran |
| `--kuran`; `--karistirma xx`; `--null markov --karistirma komsu_sinif`; `--null markov --kenar-sabit` | kapalılık / seçenek denetimi | dördü de durdu | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu, `--null markov --dmin 1` ve `--null markov` (varsayılan D_MIN), geçici çıktı adlarıyla | sürüm 3 ile bayt eşit yeniden üretim | ikisi de `cmp` **bayt eşit** (a07e33cf…); geçici dosyalar silindi | — |
| `t3_v1_duman_atlama20` komutu, `--null markov --dmin 21`, geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| `t3_v2_duman_iki_D2_rho0` komutu (`--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9`), geçici çıktı adıyla | sürüm 2 iki null çıktısının bayt eşit yeniden üretimi | `cmp` **bayt eşit** (0bb5ff91…); geçici dosya silindi | — |
| Karıştırma fonksiyonu, kayda girmeyen çalışma dosyasında (`/tmp`): 8 tokenlık dizide 3 tohum × 150 000 çekiliş; 10 sınıflık 3 sınıflı dizide 100 000 çekiliş | Euler karıştırmasının düzgünlüğü (öz-sınamadan bağımsız ek sınama) | ki-kare p 0,40 / 0,40 / 0,76 (432 dizilişin hepsi); 30 / 30 geçerli sınıf dizisi, geçersiz 0, p 0,54 | — |
| Karıştırma fonksiyonu, 6000 tokenlık rastgele sınıf dizisi, 20 vekil | süre (§6.3 maliyet) | ≈ 4,5 ms / vekil | — |
| `anahtar_denetim.py` (`PYTHONHASHSEED=0`) ↔ taban | denetçi Z-5 bilgisi (taban yenilenmedi; yöneticinin Seviye 1 işi) | `taranan anahtar/sabit: 83654` (taban 83629; sürüm 2 sonrası 83648; bu sürüm +6 — betiğe ve belgeye eklenen Arapça harf yorumları / listeleri; kaynak dosyaya göre ayrıştırılmadı; belge bitince yeniden koşuldu, aynı), BOZUK 258 = 258 | ekran |
| `turkce_denetim.py` (`tablolar/`), `boyut_denetim.py` | proje denetimleri | 0 karşılıksız kök, okunan ayette tabloda olmayan kök 0; boyut rc 0 | ekran |

**Sürüm 3.1** (betik değişikliği denemelerden önce yazıldı; **kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yok**; bütün koşularda standart çıktı `/dev/null`'a yönlendirildi):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` | sürüm 3.1 öğeleri | sürüm 1.1, 2 ve 3 alanlarının hepsi sürüm 3 betiğinin çıktısıyla **aynı değerlerde** (alan alan karşılaştırıldı); yeni `s31_*` alanları doğru: denetçinin dejenere örneği (24 sütunun 0'ında ss tam 0 → eski kural yakalamazdı) → koşulamadı, p None, `karar_null` None, `karar_kesisim` None; tek satırı bozulmuş eşi koşuldu; komşu sınıf düzgünlüğü dört ek tohumla ki-kare p 0,4046 / 0,9252 / 0,3389 / 0,8305, her tohumda 432 / 432 diziliş, geçersiz 0; `False` alan yok | ekran |
| `--kuran` | kapalılık | durdu (rc 1) | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu, `--null markov --dmin 1` ve `--null markov` (varsayılan D_MIN), geçici çıktı adlarıyla | sürüm 3.1 ile bayt eşit yeniden üretim | ikisi de `cmp` **bayt eşit** (a07e33cf…); geçici dosyalar silindi | — |
| `t3_v1_duman_atlama20` komutu, `--null markov --dmin 21`, geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| `t3_v2_duman_iki_D2_rho0` komutu (`--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9`), geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (0bb5ff91…); geçici dosya silindi | — |
| `--null iki --kesisim kat_P --karistirma komsu_sinif --kenar-sabit --dil D2 --oran 0 --R 1 --B 9`, sürüm 3 ve sürüm 3.1 betiğiyle, geçici çıktı adlarıyla | Z-4'ün komşu sınıf yolunu değiştirmediğinin sınaması (işlerlik; B = 9, q = 20: red tanım gereği imkânsız, sonuç bilgi taşımaz; çıktı okunmadı) | iki çıktı `cmp` **bayt eşit**; geçici dosyalar silindi | — |
Çatal notu: tasarım seçimi için hiçbir sentetik deneme yapılmadı. Z-5 (anahtar denetimi tabanı) bu sürümde koşulmadı.

**Sürüm 3.2** (betik değişikliği denemelerden önce yazıldı; **kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yok**; bütün koşularda standart çıktı `/dev/null`'a yönlendirildi):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` | sürüm 3.2 öğeleri | sürüm 1.1, 2, 3 ve 3.1 alanlarının hepsi sürüm 3.1 betiğinin çıktısıyla **aynı değerlerde** (alan alan karşılaştırıldı); yeni `s32_*` alanları doğru: `KARAR_KESISIM` = kat_P, `KARAR_KARISTIRMA` = komsu_sinif, `KESISIM` / `KARISTIRMA` bunlara eşit, ikisi de seçenek listelerinde; kat_P örnekleri 7/7, 7/14, 7/21 geçer; 14/21, 21/14, 2/25 geçmez; 7/14 ama r = 5 (B = 99) geçmez | ekran |
| `--kuran` | kapalılık | durdu (rc 1; ileti md. 108 / 109'u anar) | ekran |
| `--sentetik --karistirma xx`; `--sentetik --null iki` (`--kesisim`'siz) | seçenek denetimi | ikisi de durdu (rc 1; iletiler karar değerlerini anar) | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu, `--null markov --dmin 1` ve `--null markov` (varsayılan D_MIN), geçici çıktı adlarıyla | sürüm 3.2 ile bayt eşit yeniden üretim | ikisi de `cmp` **bayt eşit** (a07e33cf…); geçici dosyalar silindi | — |
| `t3_v1_duman_atlama20` komutu, `--null markov --dmin 21`, geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| `t3_v2_duman_iki_D2_rho0` komutu (`--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9`), geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (0bb5ff91…); geçici dosya silindi | — |
| `--null iki --kesisim kat_P --karistirma komsu_sinif --kenar-sabit --dil D2 --oran 0 --R 1 --B 9`, sürüm 3.1 ve sürüm 3.2 betiğiyle, geçici çıktı adlarıyla | karar sabitlerinin seçilen yolu değiştirmediğinin sınaması (işlerlik; B = 9, q = 20: red tanım gereği imkânsız, sonuç bilgi taşımaz; çıktı okunmadı) | iki çıktı `cmp` **bayt eşit**; geçici dosyalar silindi | — |
Çatal notu: tasarım seçimi için hiçbir sentetik deneme yapılmadı; K6 / K5 tanımları sonuç görülmeden yazıldı.

**Sürüm 3.3** (betik değişmedi, SHA256 63a2b1d4…bcb22; **kapı, güç ya da komşu sınıflı T3 ölçüm koşusu yok**; koşular yalnız yeniden üretim; standart çıktı `/dev/null`'a):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` | betik değişmedi; öz-sınama geçiyor mu | `s32_karar_sabitleri_md108_md109_dogru` true; `s31_*` alanları true (ki-kare p 0,4046 / 0,9252 / 0,3389 / 0,8305; 432 / 432; geçersiz 0); `kat_P` örnekleri 7/7, 7/14, 7/21 true, 14/21, 21/14, 2/25 ve 7/14 r = 5 false (beklenen); `veri/` açılmadı | ekran |
| `--kuran` | kapalılık | durdu (rc 1) | ekran |
| `t3_v1_tekrar_D2_S1_10` komutu (`--null markov --dmin 1 … --R 20 --B 19`), geçici çıktı adıyla | bayt eşit yeniden üretim | `cmp` **bayt eşit** (a07e33cf…); geçici dosya silindi | — |
| `t3_v1_duman_atlama20` komutu (`--null markov --dmin 21 … --R 2 --B 9`), geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (403ea22a…); stderr'de (B + 1) < q uyarısı; geçici dosya silindi | — |
| `t3_v2_duman_iki_D2_rho0` komutu (`--null iki --kesisim iki_p --dil D2 --oran 0 --R 1 --B 9`), geçici çıktı adıyla | aynı | `cmp` **bayt eşit** (0bb5ff91…); geçici dosya silindi | — |
| `--null iki --kesisim kat_P --karistirma komsu_sinif --kenar-sabit --dil D2 --oran 0 --R 1 --B 9`, geçici çıktı adıyla | seçilen yolun işlerliği (B = 9: red tanım gereği imkânsız; çıktı okunmadı) | çalıştı (rc 0); geçici dosya silindi | — |
Çatal notu: tasarım seçimi için hiçbir sentetik deneme yapılmadı; K6′, ortak kol kuralları ve D3v kısa ayet rejimi sonuç görülmeden yazıldı.

**Sürüm 3.4** (betik değişmedi, SHA256 63a2b1d4…bcb22 yeniden hesaplandı, eşit; **kapı, güç ya da T3 ölçüm koşusu yok**):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` (`PYTHONHASHSEED=0`) | betik değişmedi; öz-sınama geçiyor mu | rc 0; `s32_karar_sabitleri_md108_md109_dogru` true, `s31_*` true, `s31_komsu_sinif_coklu_tohum_gecersiz` 0; `veri/` açılmadı | ekran |
| `--kuran` | kapalılık | durdu (rc 1) | ekran |
Çatal notu: tasarım seçimi için hiçbir sentetik deneme yapılmadı; D3v çekiliş sırası, Kart 8 (c) ve Kart 12 seçenekleri sonuç görülmeden yazıldı. Kart 12 (b)'nin sayısı (0,5)
matematikçinin öngörüleri bilinirken seçildi ("aranırken bulundu"; §11.1 madde 17). Kart 12 aritmetiği (normal yaklaşım, binom) Kur'an verisi değildir.

**Sürüm 3.5** (betik değişmedi, SHA256 63a2b1d4…8f5bcb22 yeniden hesaplandı, eşit; **kapı, güç ya da T3 ölçüm koşusu yok**):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` (`PYTHONHASHSEED=0`) | betik değişmedi; öz-sınama geçiyor mu | rc 0; `s32_karar_sabitleri_md108_md109_dogru` true, `s31_komsu_sinif_coklu_tohum_gecersiz` 0; `veri/` açılmadı | ekran |
| `--kuran` | kapalılık | durdu (rc 1) | ekran |
Çatal notu: tasarım seçimi için hiçbir sentetik deneme yapılmadı; D3v ayet sınırı tanımı (denetçinin (B) okuması) ve V-8 eki sonuç görülmeden yazıldı.

**Sürüm 4.1** (betik değişmedi, SHA256 63a2b1d4…8f5bcb22 yeniden hesaplandı, eşit; **kapı, güç ya da T3 ölçüm koşusu yok**; sürüm 4'te yeni deneme yoktu):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| `--oz-sinama` (`PYTHONHASHSEED=0`) | betik değişmedi; öz-sınama geçiyor mu | rc 0; `s32_karar_sabitleri_md108_md109_dogru` true, `s31_komsu_sinif_coklu_tohum_gecersiz` 0; `veri/` açılmadı | ekran |
Kur'an kipi (`--kuran`) bu sürümde çağrılmadı (kapalılık denetimi de yapılmadı; yönetici talimatı). Çatal notu: B1–B7 matematikçinin aritmetiği ve sentetik sınamasıdır
(kart 7); kriptolog yalnız aritmetiği yeniden hesapladı (§11.3 madde 41), tasarım seçimi için deneme yapılmadı.

**Sürüm 4.2** (yeni kapı dosyası `aile3_t3_kapi.py` kapı-1, SHA256 68e5f4e509cbdb36…; `aile3_t3.py` değişmedi; **kapı, güç ya da T3 ölçüm koşusu yok**; hepsi `PYTHONHASHSEED=0`, Kur'an verisi okunmadı):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| küçük duman, modül olarak (kök 96, R = 1, B = 9, koşul 1–9, tek birim) | işlerlik | çalıştı; B = 9'da (B + 1) < q olduğundan kesişim reddi tanım gereği imkânsız (hepsi "False" yazdı — bilgi taşımaz) | ekran |
| `--ozsinama` | öz-sınama 1–13 | **rc 0**, `HEPSI_GECTI` true (≈ 2,4 dk): 1 çekirdek = sürüm 3.2 (üç kip, bayt eşit); 2 M1 üreteçleri bayt eşit (D3, D3b, het 0,15 / 0,3); 3 D3c parametreleri; 4 iskelet izdüşümü (el örneği, boşluklar, 19 sembol); 5 D3v (denetçi rapor 7'nin iki elle örneği birebir; 40 parçada en kısa ayet 8 harf; çekiliş sayısı = ayet sayısı); 6 K6 köprüsü bağımsız ret örneklemesiyle aynı dağılım (ki-kare p = 0,57), sabit uçlar; 7 K6 sözcük tarafı (ayet son tokenı, parça ilk tokenı yerinde, ayetler arası geçiş yok, komşu çiftler korunur); 8 karar kuralı sınırları ((i) 37 / 38; (ii) Σ 23 399 / 23 400, 23 384 / 23 385 penceresi, n = 495; V-7 5 / 6; (iii) 7 / 14 aşılır, karar değişmez; 14 / 21 aşılmaz; tam 0,179 aşılmaz); 9 tohum (çakışma, float, 0, 2³², numpy int, bool reddedilir); 10 Clopper–Pearson 0,8021 / 0,7966, uçlar, c = 3,0708; 11 Δz_P (24 öğe, SHA, SHA tutmazsa durur); 12 körlük (veri/kuran_veri.json, tablolar/kok_envanteri.json, ciktilar/aile3/taban_envanter.json, notlar/okuma_metni.json açılamadı); 13 sürdürme (aşağıda) | ekran |
| öz-sınama 13 (alt süreçler; kök 96, koşul 3 ve 9, R = 3, B = 9) | md. 118 kanıtı | kesintisiz koşu rc 0; 2 işçili koşu 2 birim bitince **SIGKILL** ile öldürüldü (çıktı yok), aynı komutla sürdürüldü (rc 0, 2 hazır birim atlandı) → son çıktı kesintisizle **bayt eşit** (SHA256 c081439c…); 2 işçi = 1 işçi bayt eşit; B değişince (yapılandırma) **durdu**; bir birimin tohumu bozulunca **durdu**; güç dumanı (D1, R = 1, B = 9) rc 0. Alt süreçler kapı kipinde koştu: `aile3_t3` / `mt_sentetik` yüklenmedi (işçi assert'i) | geçici dizin, silindi |
| `--duman --R 2 --B 99 --isci 2` (kapı, 9 koşul, kök 96) | süre ölçümü | 18 birim 143 sn duvar saati; birim ≈ 11–16 sn (k = 1–8), ≈ 33 sn (k = 9) → kapı ≈ 10 saat (2 çekirdek; §8.2) | /tmp (depoya yazılmadı) |
| `--duman --guc --R 2 --B 99 --isci 2` (3 dil × 14 hücre, kök 96) | süre ölçümü | 6 birim 487 sn; birim ≈ 160–165 sn → güç ≈ 13,5 saat (2 çekirdek; §8.3) | /tmp (depoya yazılmadı) |
Çatal notu: tasarım seçimi için hiçbir deneme yapılmadı; dumanlar kök 96 ile koştu (kapı / güç birimleriyle çakışmaz) ve **karar alanları okunmadı** (yalnız süre, birim sayısı
ve tohum sayısı okundu). U-1…U-8 sonuç görülmeden yazıldı.

**Sürüm 4.3** (kapı dosyası kapı-2, SHA256 46f666cf068a6fb6…; `aile3_t3.py` değişmedi; **kapı, güç ya da T3 ölçüm koşusu yok**; hepsi `PYTHONHASHSEED=0`, Linux, Python 3.13.18 /
numpy 2.5.3 / scipy 1.18.1, 2 çekirdek; Kur'an verisi okunmadı):
| Deneme | Amaç | Sonuç | Çıktı |
|---|---|---|---|
| kapı-1 (68e5f4e5…, `/tmp` kopyası) `--duman --R 2 --B 9 --isci 1` ve `--duman --guc --R 1 --B 9 --diller 3` | referansın bu ortamda yeniden üretimi | `kosullar` 95d78820…7f7b, `tablo` c59e30a8…6e28 — denetçinin değerleriyle eşit | /tmp |
| kapı-2 aynı iki duman, `--isci 1` ve `--isci 2` (spawn) | sadakat (kapı-1 = kapı-2; seri = spawn) | dördünde de `kosullar` / `tablo` SHA'sı referansla **eşit**; tohum sayıları 3 447 / 2 592 (kapı-1 ile aynı); yapılandırma dışındaki bütün alanlar kapı-1 ile eşit; yapılandırmada yalnız `bagimliliklar` (kendi SHA), `kapi_surum`, `ortam` (platform) farklı; 1 işçi = 2 spawn işçisi dosya düzeyinde bayt eşit | /tmp |
| `--ozsinama` | öz-sınama 1–13 + 6b, 12 (genişletildi), 12b, 12c | **rc 0**, `HEPSI_GECTI` true (≈ 3,5 dk). 1–11 kapı-1 ile aynı (K6 ret sınaması p = 0,5746; Δz SHA 2c7a3aee…). 6b md. 123 (üç harfli ilk ayet gözlenen hâliyle, hata yok). 12 dört yasak dosya engellendi + kanca canlılığı (open, io.open_code, os.open, depo kökü, dir_fd, dir_fd '..') + ntpath 15 vaka doğru (kapı-1 mantığı 8'ini kaçırırdı). 12b süreç içi 25 / 7 yol doğru; depo kopyasında tam kip yollarına yazma, sürdürme (bayt eşit), güçte 2 spawn işçisi, tuzaklar engellendi, `.tmp` artığı yok. 12c içe aktarma: kanca yok, OMP yok, öz-sınama kipi açılmadı (argv'de olsa bile). 13 SIGKILL (süreç grubu) sonrası sürdürme bayt eşit, paralel (spawn) = seri, yapılandırma / tohum bozulunca durdu, güç dumanı rc 0, geçici dizin silindi | ekran |
Çatal notu: tasarım seçimi için hiçbir deneme yapılmadı; dumanların karar alanları okunmadı (yalnız kanonik SHA, tohum sayısı, süre). Windows'ta hiçbir şey koşulmadı (bu
ortamda Windows yok): Windows davranışı yalnız ntpath benzetimi ve kod incelemesiyle gösterildi; kalan riskler `kriptolog_kapi_2.md`'de.

### 16.3 Sapma ve sonuç
(boş — dondurma ve koşu yapılmadı)

## §17 Kullanıcı kart sırası

Kota: tur başına en çok 3 kart (CLAUDE.md, md. 58c); Seviye 3'ler tek tek. Örnek Arapça metinler `metin_taban.metin(s, a, "ana")` ham baytı; mealler `notlar/okuma_metni.json`
`meal` alanı. Kartlar kriptoloğun önerisidir; karar kullanıcınındır. Seçenekler kart içinde (a)/(b)/(c) sırasıyla dizilir, eğilim ve görüş satırlarında **adıyla** anılır (Y-3).
**Sıra ve bağımlılık (sürüm 4.1): bütün kartlar karara bağlandı (md. 106–116); bekleyen kart yok.**
- **Tur 1 — karara bağlandı (md. 106):** Kart 1 AÇIK-7 → "(c) İkinci karşılaştırma" (106a) · Kart 2 AÇIK-1/2 → "(c) Her aşama ayrı aile" (106b) · Kart 3 AÇIK-8 → "(b) md. 78 cümlesi aynen" (106c).
  Kart metinleri sürüm 1.1 §17'de (git `fb35a106`); bu belgeden çıkarıldı.
- **Tur 2 — karara bağlandı (md. 107, 108, 109):** Kart 5 AÇIK-9 → "(b) md. 28g aynen" (md. 107; kapıya 8. koşul, D3c iskelet izdüşümü; kart metni sürüm 2 §17'de, git `133cf7d3`) ·
  **Kart 11 AÇIK-11 → "(c) Aynı ya da katı periyot" (md. 108; `kat_P`)** · **Kart 10 AÇIK-10 → "(b) Komşu tür korunarak" (md. 109; `komsu_sinif`; birim rasm-2 token, itiraz
  edilmedi)**. Kart 10 ve 11'in metinleri sürüm 3.1 §17'de (git `32cd4397`); bu belgeden çıkarıldı.
  Kayıt satırları (Kart 5): **Matematikçi (kart 3, md. 107 sonrası; aynen):** "md. 28g aynen, kapının 8. koşuluyla; ancak 8. koşul D3c'nin uyumunu taşıdığı için S4-1 çözülmeden büyük
  olasılıkla düşer." **Denetçi (rapor 2 §6):** kart sürüm 2 denetimi bitmeden soruldu (kullanıcı: "Devam edelim"); usul ihlali değil, kayıtlı istisna; geriye dönük denetimde kart
  kullanıcıyı yanıltacak hata içermiyor; küçük kusur: Sade cümle yalnız K1'i anlatıyordu, (b) K2'yi de kapsar.
  Kayıt satırları (Kart 10 / 11; KARARLAR md. 108 / 109 ile aynı): Kart 11 — kriptolog (c), matematikçi (c) zayıf, denetçi tercihsiz. Kart 10 — kriptolog ve matematikçi (b), denetçi
  tercihsiz; kayıttaki açık uyarı (öngörü, ölçülmedi): (b) uyumun ≈ %85–90'ını taşır, kapı D3b / D3c / 8. koşulda (iii)'te büyük olasılıkla yine düşer (kesişim yanlış alarmı
  ≈ 0,06–0,07); kapı düşerse tasarım donmaz, kullanıcıya dönülür; (iii) eşiği sonradan gevşetilmez, kapıdan önce Kart 9 V-9'da ayrıca sorulur (sürüm 3.4: Kart 12; md. 112b ile karara bağlandı: "(c) Yalnız raporlansın").
- **Tur 3 — karara bağlandı (md. 110, md. 111):** **Kart 4 AÇIK-3 → "(b) Hiç hesaplanmasın" (md. 110a; md. 78'den kısmi sapma)** · **Kart 7 AÇIK-6 → "(a) Tek
  model" (md. 110b)**. Seçilmedi: Kart 4 "(a) Betimleme (md. 78 aynen)", "(c) Yalnız SHA" (md. 110a); Kart 7 "(b) Sûre başına model", "(c) Markov-3" (md. 110b). Kart 4 ve 7'nin
  metinleri sürüm 3.2 §17'de (git `ef2e4c12`); bu belgeden çıkarıldı.
  Kayıt satırları (Kart 4 / 7; KARARLAR md. 110 ile aynı): Kart 4 — kriptolog ve matematikçi (b), denetçi tercihsiz. Kart 7 — kriptolog ve matematikçi (a). KARARLAR notu: iki kart
  md. 109 sonrası matematikçi / denetçi görüşü yazılmadan soruldu; görüşler sonradan geldi, eğilimler değişmedi:
  **Matematikçi (kart 5 S4, Kart 4; aynen):** "Hiç hesaplanmasın: md. 106b Aşama 3'ü ayrı aile yaptı, T4 iki karşılaştırmalı (komşu sınıf + `kat_P`) düzende hiç kalibre edilmedi; Aşama 1'de görülecek değer yorumlanamaz ve tek etkisi Aşama 3'ün körlüğünü bozmak olur."
  **Matematikçi (kart 5 S4, Kart 7; aynen):** "Tek model: Markov-2'nin sûreler arası heterojenlikten gelen küçük periyot yanlılığı md. 108 gereği karara ancak sözcük karşılaştırması aynı ya da katı periyotta da yanlıysa geçer, sözcük karşılaştırması sûre başına harf sıklığını birebir taşıdığı için bu beklenmez; yine de `kat_P`'de P = 2 on iki periyotla ilişkili olduğundan son sözü kapının iki heterojen koşulu verir ve düşerse model değişikliği sapma olarak sorulur."
  **Kart 7 metnindeki iki gerekçe düzeltmesi (denetçi rapor 4 Ö-2, Ö-3; karar sonrası kayıt, seçenekleri ve kararı değiştirmez):** (1) "Heterojen koşullar uyum içermeyen D2 tabanlı
  olduğundan ikinci karşılaştırmanın orada yanlı olması beklenmez" cümlesinin gerekçesi eksikti: D2 boşluk dahil 2. derece Markov zinciridir, sözcük sınırı ötesi harf bağımlılığı
  vardır ve komşu sınıf bunu yalnız kısmen taşır; kapı koşulu 2 ve 6–7 bunu sınar (öngörü, ölçülmedi). (2) "md. 109'dan sonra heterojenliği ikinci karşılaştırma taşıdığı" →
  "md. 106a'dan beri": sûre başına harf sıklığını taşıma sûre içi karıştırmadan gelir (serbest kipte de vardı).
  **Kart 6 AÇIK-4 → "(b) Kafiye yerinde tutularak" (md. 111)**: K5 + K6 (sürüm 3.2 / 3.3 §9.2 tanımı, bağlayıcı) + K7; K6 kol kapısı D3v (kısa ayet rejimli; düşerse yalnız
  K6 düşer); geri çekilme: K7 listesi yoksa K5 + K6; güç ≈ 0 uyarısı kayıtta. Seçilmedi (md. 111): "(a) K5 + K6′ + K7", "(c) kol yok"; K6-BC seçenek değildi. Kart 6'nın metni
  sürüm 3.3 §17'de (git `28ca1aa6`); bu belgeden çıkarıldı.
  Kayıt satırları (Kart 6; KARARLAR md. 111 ile aynı): kriptolog ve matematikçi (a); denetçi tercihsiz. Seçilen yol kriptoloğun ve matematikçinin eğilimi değildi; sürüm 3.4 K6'yı
  bağlayıcı yazdı ve güç uyarısını üç yere koydu (§9.2, §10, ek cümle 3).
  **Denetçi (rapor 5, Kart 6 satırı; aynen):** "Kart 6 kullanıcıya gidebilir: K6′ tanımı tek anlamlı (çıkarılan yer parça sınırı değil, yeni null ve kol kapısı yok), 8 / 4 durumlu
tabloların 12 cümlesi yazılı cümle kuralından birebir üretiliyor, Arapça ve mealler ham bayt eşit, alıntılar kaynakla aynı; yalnız Sade'deki 'neredeyse hiçbir şey göremeyeceğini
gösterdi' ölçülmemiş bir öngörüdür, 'gerekçelendirdi (aritmetik; Kur'an'da ölçülmedi)' diye yazılmalı (Z-5)."
  Soruda Z-5 düzeltmesiyle Sade kullanıldı (KARARLAR md. 111: "soruda düzeltilmiş Sade kullanıldı"). Rapor 5'in kart metnine yönelik önerileri karar sonrası kayıt olarak (kararı
  değiştirmez): **Ö-6** (eğilim satırındaki "K7 gecikirse" → "K7 listesi dondurmaya kadar yoksa"; kart metni belgeden çıktığı için yalnız burada; §9.2'de doğru ifade kullanılır) ·
  **Ö-7** (K6′'nün "6236 ayet / ≈ 77 bin" cümlesine "(104 sûrede biraz az; oran ≈ %8; sözcük payı, harf payı ölçülmedi)" eki — **uygulanmadı:** K6′ seçilmedi (md. 111), cümle
  yalnız K6′'nün sınır cümlesiydi ve sürüm 3.3'te kaldı; notun kendisi burada kayıtlı) · **Ö-10** (Sade (c)'yi anmıyordu; kart karara bağlandı, yalnız kayıt).
- **Tur 4 — karara bağlandı (md. 112, md. 113):** Kart 8 ve Kart 12 md. 112 ile; Kart 9 (V paketi) md. 113 ile (aşağıda). Kart 9, Kart 12'nin kararından sonra gitti (V-1'deki
  kapı karar kuralı md. 112b'ye bağlıydı). Sürüm 3.4'teki "Kart 8 ve Kart 9 bunu beklemeden gidebilir (yönetici kararı)" cümlesi kaldırıldı: aynı paragraftaki "Kart 12 Kart
  9'dan önce gelir" kuralıyla çelişiyordu ve yöneticinin vermediği bir kararı kayıtlı gibi gösteriyordu (denetçi rapor 6 Ö-19).
  **Kart 8 AÇIK-5 → "(a) Koşulmasın" (md. 112a):** ham kol (K3) koşulmaz; "kırılgan" etiketini yalnız K1 iskelet ve K2 dişli tetikler (md. 107). Seçilmedi (md. 112a): "(b) koşulur,
  kırılgan tetikler", "(c) koşulur, yalnız betimleme (md. 107 parantezi lafzı)". Kart 8'in metni sürüm 3.4 §17'de (git `8b9951b4`); bu belgeden çıkarıldı.
  Kayıt satırları (Kart 8; KARARLAR md. 112a ile aynı): kriptolog ve matematikçi (a); denetçi tercihsiz. Matematikçi bulgusu kartta söylendi: ayrı tohumla sınırdaki sonuçta etiketi
  tohum şansı (%8–37) belirlerdi.
  **Matematikçi (kart 6, Kart 8 satırı; aynen):** "(a): ham akış ana akıştan %0,008 farklı; bağımsız tohumla koşulduğunda sınırdaki bir 'kırılgan' etiketi metinden değil tohum
  şansından (%8–37) gelir — koşulacaksa (c), ana kolun tohumlarıyla."
  **Denetçi (rapor 6, Kart 8 satırı; aynen):** "Kart 8 gidebilir: Seviye 3'e yükseltme CLAUDE.md kuralına uygun, md. 107 sözü ve md. 28(g) alıntısı kaynakla aynı, (c) md. 107
  parantezinin lafzına dayanıyor ve 322.581 + 25 − 2 = 322.604 doğru; Sade'deki 'birkaç sûre' 13 sûredir."
  Karar sonrası kayıt (kararı değiştirmez): **Ö-11** — kart Sade'sindeki "birkaç sûre başındaki 25 harf" doğrusu "13 sûre başındaki 25 harf"tir.
  **Kart 12 AÇIK-12 → "(c) Yalnız raporlansın" (md. 112b):** (iii) hesaplanır ve raporlanır, kapıyı düşürmez; kapı kararı (i) + (ii) + V-7; ana kapıda ve K6 kol kapısında aynı;
  V-8 betimlemesi (iii) eşiği aşıldığında yazılır. Sonuç raporu cümlesi (§10, aynen): "Kapı ortak yanlılığı karar ölçütü olarak sınamadı; yanlış alarm ≈ 0,096'ya kadar kapıda
  görünmeyebilir." Seçilmedi (md. 112b): "(a) 0,179 aynen", "(b) 0,5". Kart 12'nin metni sürüm 3.4 §17'de (git `8b9951b4`); bu belgeden çıkarıldı.
  Kayıt satırları (Kart 12; KARARLAR md. 112b ile aynı): kriptolog (a) zayıf; matematikçi (a), ikinci tercih (c); denetçi tercihsiz. Kayıtta açık bedel (kartta söylendi): 500
  denemeyle (i) küçük kaymaları göremez; kesişimin gerçek yanlış alarmı ≈ 0,096'ya kadar kapıda görünmeyebilir (0,065'te yakalama ≈ %18, 0,07'de ≈ %32, 0,085'te ≈ %79).
  Seçilen yol kriptoloğun ve matematikçinin birinci eğilimi değildi, matematikçinin ikinci tercihiydi.
  **Matematikçi (kart 6, Kart 12 satırı; aynen):** "(a): 0,179 sonuç görülmeden kondu; (b)'nin 0,5'i öngörü bilinirken seçildi, çok periyotlu kaymada '+0,005'ten az' güvencesini
  vermez ve öngörüye göre kapıyı yine düşürür; (c) kesişim yanlış alarmının ≈ 0,096'ya kadar kapıda görünmemesine razı olmaktır — kapı düşerse bu bir bulgudur, V-8 ile ne kadar
  olduğu görülür."
  **Denetçi (rapor 6, Kart 12 satırı; aynen):** "Kart 12 Z-7 düzeltmesiyle gidebilir: aritmetik bir yuvarlama dışında doğru (0,049 → 0,052; 0,058; %18 / %32 / %79), alıntılar
  aynen; ama Sade 'şimdiden biliyoruz' diyerek öngörüyü bilgi gibi sunuyor ve (b)'nin büyük olasılıkla sorunu çözmediğini söylemiyor; (b)'nin 0,5'i yazılı ilkeden çıkmıyor (ilke
  ≈ 0,64 verir), 'aranırken bulundu' etiketi bu yüzden yerinde."
  Soruda Z-7 düzeltmesiyle Sade kullanıldı (KARARLAR md. 112: "soruda düzeltilmiş Sade kullanıldı"). Rapor 6'nın kart metnine yönelik önerileri karar sonrası kayıt olarak
  (kararı değiştirmez): **Ö-14** (+0,0004 → +0,0003; %95 yakalama ≈ 0,096 — §8.2'de ve sonuç cümlesinde uygulandı) · **Ö-15** ((b)'nin "+0,005'ten az" ilkesi ≈ 0,64 verir, 0,5
  yuvarlak ve daha tutucu bir seçimdi; (b) seçilmedi) · **Ö-16** (tek periyot aritmetiği toplam etkiyi küçük gösterir: birden çok P birlikte kayarsa etki toplanır — matematikçi
  kart 6 S1.1: dört periyotta 0,5'lik kayma boyutu ≈ 0,062'ye çıkarır; (c) seçildiği için (iii) kapı ölçütü değil, not yalnız kayıt) · **Ö-17** ((a)'daki "V-8 önünüzde olur"
  V-8'in Kart 9'da onayına bağlıydı; (a) seçilmedi, V-8 Kart 9'da; md. 113 ile onaylandı).
  **Kart 9 V paketi → "(a) Toplu onay" (md. 113):** V-1 güç eşiği (Clopper–Pearson alt sınırı ≥ 0,80, R = 200, B_güç = 99) ve kalibrasyon kapısı (8 koşul + K6 kol
  kapısı D3v; R0 = 500, her null B = 99; karar (i) + (ii) + V-7, (iii) betimleme — md. 112b; D3v ayet sınırı tek tanımı) · V-2 · V-4 · V-5 · V-6 · V-7 · V-8 (örtük tek null
  boyutu eki dahil) onaylandı; tanımlar §6–§8'de yazıldığı gibi bağlayıcıdır (V-9 Kart 12 olmuştu, md. 112b). Seçilmedi (md. 113): "(b) madde madde", "(c) sürüm 4 betiği ve
  denetiminden sonra". Kart 9'un metni sürüm 3.5 §17'de (git `e6cf17ff`); bu belgeden çıkarıldı.
  Kayıt satırları (Kart 9; KARARLAR md. 113 ile aynı): kriptolog ve matematikçi (a); denetçi "gidebilir". Kartta söylenen: yalnız şansla en az bir koşulun düşmesi ≈ %8,4; K6 kol
  kapısı bilinen Markov-2 yanlılığıyla da düşebilir (öngörü, ölçülmedi); süre ≈ 20–21 saat (kestirim); takılırsa kullanıcıya dönülür, yeni tohumla yeniden koşma yok.
  Seçilen yol kriptoloğun ve matematikçinin eğilimiydi.
  **Karar sonrası kayıt (sürüm 4.1; matematikçi kart 7; kararı değiştirmez):** **Öneri 5** — md. 113'teki "≈ %8,4" 8 ana koşul + K6 kol kapısıdır ve üst sınırdır; tasarımı
  durduran ana kapı düşmesi yalnız şansla en çok ≈ %7,5'tir, K6 kol kapısının düşmesi yalnız K6'yı düşürür (§8.2'de iki sayı birlikte yazılı). **Öneri 6** — V paketinde V-3 yoktur:
  **V-3 → AÇIK-9 / Kart 5 (md. 107)** (sürüm 1 denetimi D-4 ile V paketinden çıkarılmıştı); md. 113'ün "V-1…V-8" ifadesi V-3'ü içermez. **Usul notu (matematikçi kart 7):**
  md. 113'teki "matematikçi (a)" kart 6'daki (sürüm 3.4) görüştür; sürüm 3.5 incelemesinden sonra görüş değişmedi: (a); kart 7'de md. 113'ün onayladığı hiçbir şeyle çelişen bulgu yok.
  **Matematikçi (kart 6, Kart 9 satırı; aynen):** "(a), Kart 12'den sonra: V-1'in sayıları ve 8 koşul + D3v kol kapısı doğru, D3v kısa ayet rejimi kart 5'teki eksiği kapatıyor;
  V-6 / V-7 doğru; K6 kol kapısının '≈ %1,1'i yalnız şans payıdır, beklenen düşme olasılığı değildir." (Not: md. 112b sonrası bu pay ≈ %1,0; uyarı V-1'de.)
  **Denetçi (rapor 6, Kart 9 satırı; aynen):** "Kart 9 Kart 12'den sonra ve Z-6 düzeltildikten sonra gidebilir: V-1, D3v'yi §8.2'ye gönderme yaparak onaylatıyor, D3v'de ayet
  sınırının nereden sayılacağı ise iki türlü okunabiliyor; '%8,7' Kart 12'nin (a) seçeneği altında geçerli."
  **Denetçi (rapor 7, Kart 9 satırı; aynen):** "Kart 9 gidebilir: Z-6 tek tanımla kapandı (elle örnekte her adım tek sonuç veriyor), şansla düşme yüzdeleri (%0,97 / %7,5 / %8,4)
  yeniden hesapta tutuyor, alıntılar kaynakla aynı ve Sade öngörüyü bilgi gibi sunmuyor."
  **Durum notu (sürüm 4; denetçi rapor 7 Ö-21):** sürüm 3.5'teki "Sürüm 3.5'i denetçi ve matematikçi henüz görmedi" notu eskidi. Denetçi sürüm 3.5'i rapor 7'de dar denetimle
  gördü (GEÇER; Z-6 kapandı, md. 112'nin işlenişi ve Kart 9 son metni uygun). Matematikçinin sürüm 3.5 incelemesi Kart 9 sorulduktan sonra yazıldı (kart 7, `notlar/ekip_masasi/aile3_asama1/matematikci_7.md`;
  bu sürüm yazılırken commit edilmemişti ve bu turun girdisi değildi); Kart 9 için bağlayıcı şart yalnız Z-6'ydı. Kart 7 sürüm 4'te işlenmedi; **sürüm 4.1'de işlendi** (B1–B7, öneriler; günlük). Rapor 7'nin öteki önerileri: Ö-20 → §6.3 ("(iii) büyük olasılıkla aşılır"), Ö-22 → §8.2 D3v
  (2)(b) ("parça ≥ 101 harftir, boşluksuz"); Z-3 devreder (ön şart 9).
- **Tur 5 — karara bağlandı (md. 114, 115, 116):** **Kart 13 (K5 girdisi; ön şart 4) → "(a) İlk geçiş kalsın" (md. 115)** · **Kart 14 (K7 ölçütü; ön şart 5) → "(b) Orta — 67 ayet"
  (md. 116)** · Mod C ek bilgi sorusu (karar kartı değil) → "Hatırlamıyorum" (md. 114; §11.1 madde 9 "belirsiz"). Seçilmedi: Kart 13 "(b) `rol_ilk` ∈ {`temsilci`, `tekrar`} (ilk
  geçiş dahil)" (md. 115); Kart 14 "(a) dar — yalnız و, ≥ 5 öğe, 24 ayet", "(c) geniş — (b) + ayetler arası yemin dizileri, 113 ayet" (md. 116). Kart 13'ün kriptolog öneri metni
  sürüm 4 §17 sonunda (git `9f3cbe78`); bu belgeden çıkarıldı. Kart 14'ün metni dilbilimci kartıdır (`notlar/ekip_masasi/aile3_asama1/dilbilimci_k7_1.md`).
  Kayıt satırları (KARARLAR md. 115 / 116 ile aynı): Kart 13 — kriptolog ve yönetici (a); iki seçenekte de `nakarat2` ve `rol_son` kullanılmaz; yalnız alan adı okundu, harf
  akışı ölçülmedi. Kart 14 — dilbilimci ve yönetici (b); seçenekler yalnız morfoloji / i'râb, harf istatistiği yok; ön-kayıt örnekleri 33:35, 4:23, 9:112, 66:5'in hepsi (b) içinde;
  sınır vakaları (dilbilimci kartı): 7:54 / 2:155 / 5:97 dizi başına fazladan öğe; 4:23 ve 5:3 eksik sayım (listeye giriş etkilenmez); 2:125 / 22:26 iki öğe sayılır. Liste henüz
  DONDURULMADI — dilbilimci (b) listesini denetçi incelemesinden sonra dondurur (sonuç görülmeden; §9.2); tasarım ön-kaydın kendi dondurmasıyla birlikte donar.
- **Tur 6 — karara bağlandı (md. 117, 118, 119):** **Kart 15 (K7 harf-i cer okuması; denetçi Z-2 (iv)) → "(b) Geniş okuma — 68 ayet" (md. 117)** · **Kart 16 (uzun koşunun kesintisi) →
  "(a) Kaldığı yerden sürsün" (md. 118)** · **Kart 17 (kapı koşusunun sırası; Seviye 3) → "(a) Erken başlasın" (md. 119)**. Seçilmedi: Kart 15 "(a) dar okuma — zamir ekli harf-i cer
  diziyi keser, 67 ayet, 9:60 bilinen yanlış negatif" (md. 117); Kart 16 "(b) aynı tohumla baştan koşulur" (md. 118); Kart 17 "(b) bütün betik (Kur'an kipi dahil) yazılıp
  denetlendikten sonra kapı koşturulur" (md. 119).
  Kayıt satırları (KARARLAR md. 117–119 ile aynı): Kart 15 — yönetici (b) (araç açığı); denetçi tercihsiz; md. 116 sonrası sınır vakaları listeyi değiştirmez (yönetici yeniden sormadı).
  Kart 16 — yönetici (a); V-7'nin "yeni tohumla yeniden koşma yok" kuralı değişmez; gerçek koşuya uygulanması dondurma kartında sorulur. Kart 17 — yönetici (a); kapı Kur'an harflerine
  dokunmaz; betik iki dosyaya bölünür (kriptolog önerisi; yönetici teknik kararı).

### Dondurma kartı için ön şartlar (yalnız liste; bu oturumda yapılmayacak — sürüm 4.3)
Dondurma (Seviye 3) kartı ancak aşağıdakilerin hepsi tamamlanıp kayda geçince yazılır. Sıra önerisidir; yönetici sıralar. Durum işaretleri: **TAMAM** · **KISMEN** · **AÇIK**.
1. **TAMAM — Tur 4'ün kalanı:** Kart 9 (V paketi) md. 113 ile karara bağlandı (kullanıcı: "(a) Toplu onay") ve ön-kayıt sürüm 4 metninde işlendi (§0, §15, §17). Kart 8 ve
   Kart 12 md. 112 ile, sürüm 3.5'te.
2. **KISMEN — Denetçi ve matematikçi incelemesi:** denetçi sürüm 3.5'i rapor 7'de dar denetledi (GEÇER; Z-6 kapandı). Matematikçi sürüm 3.5'i kart 7'de inceledi
   (`matematikci_7.md`; "dondurmayı engelleyen bulgu yok"). Kart 7'nin **bağlayıcı B1–B7** maddeleri sürüm 4.1'de tek tanımla yazıldı (§6.2, §8.1, §8.2, §9.2 ortak kural 8).
   Kalan: matematikçinin B1–B7'nin aktarımını ve sürüm 4 / 4.1 metnini (K5 kararı, K7 ölçütü dahil) görmesi; denetçinin sürüm 4.1 metin denetimi (ön şart 6 ile birleştirilebilir;
   yönetici karar verir).
3. **KISMEN — Betik sürüm 4, iki dosya (md. 119; §3.3):** **kapı dosyası `betikler/aile3_t3_kapi.py` yazıldı** (kapı-1 `68e5f4e5…` denetimde KALDI → **kapı-2**, SHA256
   `46f666cf068a6fb6…`, sürüm 4.3; (a), (b) ve kapıya ait (e) tamam, öz-sınama rc 0; md. 122 ile Kur'an kipi çekirdeği buradan içe aktarır; **kapı-2 yeniden denetlenmedi**; Tablo A–D ve K5 / K6 / K7 kesim kodu Kur'an kipi dosyasındadır, kapı dosyasında yalnız K6'nın iki null'u ve D3v). Kalan: kapı dosyasının
   denetimi; `aile3_t3.py` sürüm 4 (c), (d), (e)'nin Kur'an tarafı, (f)'nin K5 / K7 girdileri. Özgün liste: (a) **kapı dilleri** — D3, D3b, D3c (`mt_sentetik.py` kaynaklı, SHA'sı §3.1), heterojen γ 0,15 / 0,3, D3c iskelet izdüşümü (8. koşul),
   **D3v** (K6 kol kapısı; §8.2 sürüm 3.4 tohumu ve çekiliş sırası, sürüm 3.5 ayet sınırı tek tanımı, sonek eklenmiş akıştan Markov modeli) ve kapı / güç tohum şeması (§8.2, §8.3);
   (b) **kapı karar kuralı (md. 112b)** — karar (i) + (ii) + V-7; (iii) hesaplanır, "(iii) aşıldı" işareti (0,179, `kat_P` biçimi) yazılır, kararı etkilemez; V-8 betimlemesi
   (Δz_P korelasyonu, Clopper–Pearson aralığı, örtük tek null boyutu — md. 113 ile onaylandı) — Δz_P vektörü `matematikci_1_sentetik/d3.json`, `d3b.json`'dan SHA'sıyla, kapıdan önce;
   (c) **K5 / K6 / K7 kodu** — kesimli parça, (s, k) `parca_no` (boş olmayan kesim numarası), K6 Markov köprüsü (son 2 harfe koşullu, geri özyineleme), ayet içi komşu sınıf
   karıştırma + ayet son token sabit, geri çekilme kuralları ve Tablo A–D cümle üretimi; (d) **Kur'an kipi** — `metin_taban` `tum_ayetler`, rasm-2 / iskelet akışları ve token
   sınırları, komşu sınıf harf indisleri, SHA denetimleri, iki null, `TohumKaydi` (sûre ve kesim no ile), D_MIN = 1 assert'i, `KARAR_*` sabitleri; **ham kol kodu yazılmaz**
   (md. 112a); (e) öz-sınama genişletmesi ve sentetik duman çıktılarının bayt eşit yeniden üretimi; (f) **B1–B7 tek tanımları** (sürüm 4.1) ve K5 (md. 115) / K7 (md. 116) girdileri.
   İş planı (sürüm 4; sürüm 4.1'de güncellendi, kod yok):
   `notlar/ekip_masasi/aile3_asama1/kriptolog_surum4_betik_plani.md`.
4. **TAMAM — K5 girdisi:** md. 115 (kullanıcı: "(a) İlk geçiş kalsın") → `nakarat3` · `rol_ilk == "tekrar"`; §9.2'de bağlayıcı (sürüm 4.1). Dosya SHA'sı
   (`e77b7c40…acbd1f2`) parmak izine ön şart 12 ile girer.
5. **KISMEN — K7 listesi:** ölçüt md. 116 ile karara bağlandı (kullanıcı: "(b) Orta — 67 ayet"; §9.2, sürüm 4.1); harf-i cer okuması md. 117 ile (kullanıcı: "(b) Geniş okuma — 68
   ayet"; sürüm 4.2); taslak `tablolar/aile3_k7_liste_TASLAK.json` (`liste`, 67 ayet; fc097bb3…; md. 117 öncesi), betik `betikler/aile3_k7_liste.py` (00f83fe9…; md. 117 ve Z-1 ile
   düzeltilecek). Donmuş dosya `tablolar/aile3_k7_liste.json`, alan `liste[*].ayet` (denetçi K7-1 Z-4; §9.2). Kalan: dilbilimci düzeltmesi (68 ayet, diff yalnız 9:60) → denetçinin
   yeniden sınaması → dilbilimcinin listeyi sonuç görülmeden dondurması → donmuş listenin SHA'sı parmak izine (ön şart 12). Dondurma anına kadar dondurulmazsa geri çekilme kuralı
   işler (md. 111; §9.2 kriptolog okuması) ve bu kayda geçer.
6. **KISMEN — Denetçi:** kapı-1 denetlendi (rapor KAPI-1: KALIR; ölçüm mantığı — K6, `kosul_karari`, U-3, U-5, U-6, sürdürme — GEÇER). Kalan: **kapı-2'nin yeniden denetimi**
   (Y-1…Y-12 düzeltmeleri, md. 122 kanca yeri, md. 123 satırı; sürüm 4.3 metni) + sonra `aile3_t3.py` sürüm 4.
7. **AÇIK — Kapı koşusu** (§8.2; 8 koşul + K6 kol kapısı; karar (i) + (ii) + V-7, (iii) betimleme; **md. 119: kapı dosyasının denetiminden sonra, Kur'an kipi yazılırken**;
   md. 120: Windows'ta, `$HOME\kapi-venv` (depo dışı) ortamında, önce `--ozsinama` rc 0 ve §12 çapraz parmak izi;
   ≈ 10 saat 2 çekirdekte (sürüm 4.2 duman ölçümü; tek çekirdekte ≈ 20 saat), arka plan; kök 94; kesintide md. 118) → `ciktilar/aile3/t3_kapi_onkayit.json` SHA; düşerse
   kullanıcıya dönülür (tasarım donmaz); (iii) aşılan koşullar ve V-8 betimlemesi kapı raporunda. Kapı dosyası ya da bağımlılıkları sonradan değişirse geçersiz (§13 madde 2b).
8. **AÇIK — Güç ölçümü** (§8.3; kapıdan sonra; ≈ 13,5 saat 2 çekirdekte, sürüm 4.2 duman ölçümü; tek çekirdekte ≈ 27 saat; kesintide md. 118) → `t3_guc_onkayit.json` SHA; §8.5 ve
   §8.4 çelişki notunun ölçüm satırları.
9. **AÇIK — Anahtar denetimi tabanı** (denetçi rapor 3–7 Z-3; yöneticinin işi, Seviye 1): taranan 83654 / taban 83629 farkı yenilenir ya da gerekçesiyle kayda geçer.
10. **AÇIK — Karıştırılmış gerçek iskelet denemesi** (§13 madde 4; Kur'an harflerini okur, S raporlanmaz) — dondurma kartıyla birlikte sorulur.
11. **KISMEN — Ek bilgi sorusu (Mod C):** yanıt alındı (md. 114, kullanıcı: "Hatırlamıyorum"); §11.1 madde 9 "belirsiz" olarak güncellendi. **Kalan (md. 114):** körlük etiketinin
    dondurma kartında nasıl yazılacağı kullanıcıya dondurma kartıyla birlikte ayrıca sorulur. Not (taslak seçenekler, karar değil; kart yazılırken yeniden kurulur): (a) "korunmuş;
    Mod C belirsiz" · (b) "kısmen kör / belirsiz" (md. 114'teki örnek) · (c) "kısmen bozuk (Mod C)" (en tutucu). Kriptolog henüz eğilim bildirmiyor.
12. **AÇIK — Parmak izi dosyası** (`tablolar/aile3_t3_parmak.json`): betikler, bu metin, girdi ve akış SHA'ları (K5 için `nakarat_katmani.json`, K7 için donmuş liste ve
    `aile3_k7_liste.py`, V-8 için `d3.json` / `d3b.json` ve Δz_P vektörü dahil), kapı ve güç çıktıları; ortam (§12).
13. **AÇIK — Açık ön-kayıt kotası** (≤ 2) ve oturum koşu kotası (≤ 1) denetimi. Gerçek koşu ayrıca T2'den sonradır (md. 71c); dondurmanın değil koşunun şartıdır.
14. **AÇIK — md. 118'in gerçek koşuya uygulanması** (yeni, sürüm 4.2): kesinti-sürdürme kuralının (§13 madde 2a) gerçek koşuya da uygulanıp uygulanmayacağı dondurma kartında
    kullanıcıya sorulur (md. 118 kaydı). Kapı ve güç koşularına zaten uygulanır.
15. **KAPANDI (md. 124: "(a) Aynı platform (Windows)") — Kapı ve Kur'an koşusunun platformu** (yeni, sürüm 4.3; md. 120 son cümlesi, denetçi Y-8): kapı (Windows) ile Kur'an koşusunun aynı platform + Python + numpy + scipy
    üçlüsünde yapılması şartı ya da çapraz duman parmak izi eşitliği (§12) şartı kullanıcıya soruldu; md. 124 ile **aynı platform** seçildi (kapı koşusundan önce) (kapı-2 platformu
    `yapilandirma.ortam`'a zaten yazar; yanıt kapı dosyasını değiştirmez).

Sürüm 4'teki "Dondurma ön şartı 4 — K5 girdisi önerisi" (Kart 13) md. 115 ile, sondaki "Ek bilgi sorusu" (Mod C) md. 114 ile yanıtlandı; iki metin sürüm 4 §17 sonundadır
(git `9f3cbe78`), bu belgeden çıkarıldı (kayıt satırları yukarıda, Tur 5).
