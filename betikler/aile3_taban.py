"""Aile 3 (gizli mesaj / yüzey istatistikleri) — Aşama 0 TABAN DÖNÜŞÜM MODÜLÜ. TASLAK 2 — DONDURULMADI.
md. 71c (Aşama 0), md. 71d (ana taban rasm-2, 28 tip; noktasız iskelet duyarlılık kolu; kaynak `ar_saf`;
BOM ve harfsiz tokenlar atılır; tablo sonuçlara bakılmadan donar — dondurma Seviye 3, kullanıcı).
Taslak 2 (md. 77, 77a): metin_tarihci denetimi (`notlar/AILE3_metin_tarihci_denetimi.md` §5 öneri 1–10) gerekçe / not metinleri
ve U+06E7 sağlamlık satırı; iskelet kipi KONUMLU 18 sınıf olarak sabit (tek sınıf 15 seçeneği seçilmedi, md. 77a; çatal yok).
Eşlemeler taslak 1 ile aynı (rasm-2 ve konumlu iskelet akışlarının bayt eşitliği rapor §6'da).

Kip 1 (modül): `rasm2_tokenlar(ar_saf)`, `iskelet_token(tok, kip)`, `kuran_akis(kip)` — saf dönüşüm, istatistik yok.
Kip 2 (`--envanter`): YALNIZ eksiksizlik denetimi. Yazdığı: ar_saf karakter TİPİ listesi (kod noktası + ad + hedef),
tablo dışı tip sayısı, NFC eşdeğerlik denetimi, rasm-2 sonrası boşalan token VAR/YOK (yerleri), toplam token ve toplam
harf UZUNLUĞU (iki sayı; güç analizi için metin boyu), morph kelime sayısı farkının yeri.
HİÇBİR tip sıklığı, entropi, IC, otokorelasyon, n-gram, p değeri HESAPLANMAZ / YAZILMAZ (körlük kuralı).
Çalıştırma: PYTHONHASHSEED=0 python3 betikler/aile3_taban.py --envanter   (tabloyu da `--tablo-yaz` ile yazar)
Kriptolog, 2026-12-07. Etiket: Aşama 0 altyapısı; bulgu değil.
"""
import json, os, sys, hashlib, unicodedata as u, collections

K = os.path.dirname(os.path.abspath(__file__)) + "/.."

# ---------------------------------------------------------------- dönüşüm tablosu (TASLAK)
# Her giriş: kod noktası -> (rasm2 hedefi | None=at, gerekçe). İskelet rasm2 üzerinden tanımlıdır (aşağıda).
HARF = "ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن ه و ي".split()   # 28 rasm-2 tipi
assert len(HARF) == 28
T = {}
def _e(cp, hedef, sinif, gerekce):
    T[chr(cp)] = {"hedef": hedef, "sinif": sinif, "gerekce": gerekce}
# 28 temel harf kendine
for h in HARF:
    _e(ord(h), h, "harf", "temel harf; kendine eşlenir")
# hemze / elif birleştirme (md. 71d; §3.1 madde 4 önerisiyle aynı)
_e(0x0623, "ا", "birlestir", "elif üstü hemze: hemze imla işaretidir, rasm iskeleti elif")
_e(0x0625, "ا", "birlestir", "elif altı hemze: aynı gerekçe")
_e(0x0622, "ا", "birlestir", "medli elif: ar_saf'ta YOK (ا + U+0653 biçiminde); sağlamlık için tabloda")
_e(0x0671, "ا", "birlestir", "elif vasla: vasl işareti imladır, rasm elif")
_e(0x0624, "و", "birlestir", "vav üstü hemze: kürsü vav")
_e(0x0626, "ي", "birlestir", "ye üstü hemze: kürsü ye (noktasız diş)")
_e(0x0649, "ي", "birlestir", "ى: Medine mushafında bütün noktasız yâ' (sonda فى; ortada elif okunan rasm yâ'sı ٱلتَّوْرَىٰةَ, هُدَىٰهُمْ). Rasmda yâ' dişi → ي; iskelette md. 77a konumlu kuralla (orta B, son Y)")
_e(0x0629, "ه", "birlestir", "tâ merbûta: rasmda ه biçimi (noktalar sonradan)")
_e(0x0621, None, "at", "tek başına hemze: erken rasmda yazılmaz (sonraki imla eki)")
# harf kategorisinde olup rasm dışı olanlar
_e(0x0640, None, "at", "tatvîl: kürsüsüz hemzenin (ـٔ) bağlantı çizgisi (Medine dabtı, مَطّة) ya da hançerî elif taşıyıcısı (ـٰ); rasmda harf yok. Kürsülü hemze ayrı kodlanır (ئ ؤ أ). Rasm örneği: يَسْـَٔلُونَ → يسلون; سَيِّئَةً (ئ, iki diş) / سَيِّـَٔاتِ (ـٔ, tek diş). Kaynak: ed-Dânî el-Mukni' hemze bâbı; Ebû Dâvûd (metin_tarihci; bâb / sayfa doğrulanmadı)")
_e(0x06E5, None, "at", "küçük vav: rasmda yazılmamış vav — sıla (لَهُۥ) ya da asli harf (دَاوُۥدَ → داود, ٱلْغَاوُۥنَ → الغاون); Medine künyesi: küçük harfler Osmânî yazıda bırakılmış harfleri gösterir")
_e(0x06E6, None, "at", "küçük ye: rasmda yazılmamış ye — sıla (بِهِۦ) ya da asli harf (ٱلنَّبِيِّۦنَ → النبين, إِبْرَٰهِۦمَ yalnız Bakara → ابرهم, إِۦلَٰفِهِمْ → الفهم); Medine künyesi: küçük harfler Osmânî yazıda bırakılmış harfleri gösterir")
_e(0x06E7, None, "at", "küçük üst ye: rasmda yazılmamış ye (KFGQPC kodlaması); ar_saf'ta YOK — sağlamlık satırı (U+0622 ile aynı mantık; çıktıyı etkilemez)")
# harekeler ve okuma işaretleri (Mn)
for cp, ad in [(0x064B, "fethateyn"), (0x064C, "dammeteyn"), (0x064D, "kesrateyn"), (0x064E, "fetha"),
               (0x064F, "damme"), (0x0650, "kesra"), (0x0651, "şedde"), (0x0652, "sükûn")]:
    _e(cp, None, "at", f"hareke ({ad}): rasm dışı imla katmanı")
_e(0x0653, None, "at", "medde: okunuş işareti")
_e(0x0654, None, "at", "üst hemze (birleşen): yalnız tatvil ya da hançerî elif ardında; hemze düşer kuralıyla tutarlı. ـ ardında: kürsüsüz hemze (rasmda yok); ٰ ardında: hançerî elif üstü hemze (rasmda yok)")
_e(0x0670, None, "at", "hançerî (üst) elif: rasmda yazılmamış elif (ذَٰلِكَ → ذلك; Medine künyesi küçük harfler maddesi)")
_e(0x06DF, None, "at", "küçük yuvarlak sıfır: harf yazılı ama okunmaz → harf KALIR, işaret atılır")
_e(0x06E0, None, "at", "küçük dik dikdörtgen sıfır: aynı (okunmayan elif işareti)")
_e(0x06E2, None, "at", "küçük üst mim: iklâb (tecvid)")
_e(0x06ED, None, "at", "küçük alt mim: iklâb (tecvid)")
_e(0x06E8, None, "at", "küçük üst nun: rasmda yazılmayan nun'un okunuşu (ör. 21:88 نُۨجِى)")
_e(0x06E3, None, "at", "küçük alt sin: ص üzerinde س okunuşu; rasm ص kalır")
_e(0x06EA, None, "at", "alt boş merkezli durak: imâle işareti (11:41)")
_e(0x06EB, None, "at", "üst boş merkezli durak: işmâm işareti (12:11)")
_e(0x06EC, None, "at", "dolu merkezli üst durak: teshîl işareti (41:44)")
# vakıf işaretleri (boşlukla ayrı token olarak durur → harfsiz token)
for cp, ad in [(0x06D6, "sıl evlâ (صلى)"), (0x06D7, "kıf evlâ (قلى)"), (0x06D8, "lâzım (م)"), (0x06D9, "lâ (لا)"),
               (0x06DA, "câiz (ج)"), (0x06DB, "muânaka (∴)"), (0x06DC, "sekte / ص üstü sin (س)")]:
    _e(cp, None, "at", f"vakıf / okunuş işareti — {ad}; metnin parçası değil, durak talimatı")
_e(0x06DE, None, "at", "rub'ül-hizb ۞: bölümleme işareti; harfsiz token")
_e(0x06E9, None, "at", "secde yeri ۩: işaret; harfsiz token")
_e(0xFEFF, None, "at", "BOM (1:1): kodlama artığı (md. 71d)")
_e(0x0020, "BOSLUK", "sinir", "sözcük sınırı; harf akışına GİRMEZ, sözcük birimini böler")

# ---------------------------------------------------------------- iskelet (noktasız rasm) sınıfları
# rasm-2 harfi -> iskelet sınıfı. Kip SABİT (md. 77a): konumlu, 18 sınıf —
#   ن/ي sözcük sonunda N/Y, değilse B (diş); ق sözcük sonunda Q, değilse F.
#   Tek sınıf (15; konum gözetilmez) seçeneği SEÇİLMEDİ (md. 77a) — betikten çıkarıldı, çatal yok.
ISK_SABIT = {"ا": "A", "ب": "B", "ت": "B", "ث": "B", "ج": "G", "ح": "G", "خ": "G", "د": "D", "ذ": "D",
             "ر": "R", "ز": "R", "س": "S", "ش": "S", "ص": "C", "ض": "C", "ط": "T", "ظ": "T", "ع": "E",
             "غ": "E", "ف": "F", "ك": "K", "ل": "L", "م": "M", "ه": "H", "و": "W"}
ISK_KONUM = {"ن": ("B", "N"), "ي": ("B", "Y"), "ق": ("F", "Q")}   # (sözcük içi, sözcük sonu)
assert set(ISK_SABIT) | set(ISK_KONUM) == set(HARF)


def rasm2_token(tok):
    """Bir boşluk tokenını rasm-2 harf dizisine çevirir; tablo dışı karakter KeyError fırlatır."""
    out = []
    for ch in tok:
        h = T[ch]["hedef"]
        if h is not None and h != "BOSLUK":
            out.append(h)
    return "".join(out)


def harfsiz_mi(tok):
    """Harfsiz token kuralı: rasm-2 dönüşümünden sonra boş kalan token atılır (vakıf işaretleri, ۞, ۩, BOM)."""
    return rasm2_token(tok) == ""


def rasm2_tokenlar(ar_saf):
    return [r for r in (rasm2_token(t) for t in ar_saf.split(" ") if t) if r]


def iskelet_token(r2):
    """Konumlu iskelet (md. 77a, 18 sınıf). Tek sınıf kipi yok (seçilmedi)."""
    s = []
    for i, h in enumerate(r2):
        if h in ISK_SABIT:
            s.append(ISK_SABIT[h])
        else:
            ic, son = ISK_KONUM[h]
            s.append(son if i == len(r2) - 1 else ic)
    return "".join(s)


def kuran_akis(kip="rasm2"):
    """[(sure, ayet, [token,...])] — kip: rasm2 | iskelet (konumlu, md. 77a). İstatistik hesaplamaz."""
    v = json.load(open(f"{K}/veri/kuran_veri.json", encoding="utf-8"))
    out = []
    for s in v["sureler"]:
        for a in s["ayetler"]:
            tk = rasm2_tokenlar(a["ar_saf"])
            if kip == "iskelet":
                tk = [iskelet_token(t) for t in tk]
            elif kip != "rasm2":
                raise ValueError(kip)
            out.append((s["no"], a["no"], tk))
    return out


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def tablo_json():
    return {
        "ad": "Aile 3 taban dönüşüm tablosu", "surum": 2, "kararlar": ["md. 71d", "md. 77", "md. 77a"],
        "durum": "TASLAK 2 — DONDURULMADI (dondurma Seviye 3, kullanıcı; md. 71d, 77)",
        "surum_notu": "Taslak 2: metin_tarihci denetimi öneri 1–10 (gerekçe / not metinleri, U+06E7 sağlamlık satırı, kaynak_notu, bilinen_sinirlar); iskelet kipi konumlu 18 sınıf sabit (md. 77a). Eşlemeler taslak 1 ile aynı; rasm-2 ve konumlu iskelet akışları bayt bayt eşit (AILE3_ASAMA0_rapor §6).",
        "kaynak_notu": "ar_saf = alquran.cloud quran-uthmani (Tanzil Uthmani türevi; sürüm doğrulanmadı) — Hafs 'an Âsım, Medine (KFGQPC) mushafı rasm + dabt; Kûfe sayımı 6236. Rasm-2 = bu baskının Osmânî rasmı; başka baskı (Indo-Pak, 1924 Kahire) ve diğer kıraatlerin rasm farkları kapsam dışı (bkz. bilinen_sinirlar).",
        "kaynak_alan": "veri/kuran_veri.json → sureler[].ayetler[].ar_saf (besmele yok; 1:1 Fâtiha besmelesi ayettir, kalır; 27:30 ayet içi kalır)",
        "normallestirme": "Unicode normalleştirmesi UYGULANMAZ; karakter karakter eşleme. (--envanter: NFC önce uygulansa da rasm-2 çıktısı aynı mı denetlenir.)",
        "sozcuk_kurali": "ar_saf U+0020 ile bölünür; boş dizgiler atılır; rasm-2 dönüşümünden sonra boş kalan token (harfsiz: vakıf, ۞, ۩, BOM) atılır.",
        "harf_akisi_kurali": "Ana harf dizisi = kalan tokenların rasm-2 harflerinin boşluksuz birleşimi (28 sembol); sözcük, ayet, sûre sınırları ayrı dizinde tutulur; sûre sınırında dizi kesilir (testler sûre içi).",
        "rasm2_alfabe": HARF,
        "karakter_tablosu": {f"U+{ord(c):04X}": {"karakter": c, "ad": u.name(c, "?"), **T[c]} for c in sorted(T)},
        "iskelet": {"tanim": "rasm-2 harfinden noktasız iskelet sınıfına; kip konumlu 18 sınıf (md. 77a)", "sabit": ISK_SABIT,
                    "konuma_bagli": {h: {"sozcuk_ici": v[0], "sozcuk_sonu": v[1]} for h, v in ISK_KONUM.items()},
                    "kip": "konumlu — 18 sınıf (A B G D R S C T E F Q K L M N H W Y); ن ي ق sözcük sonunda ayrı",
                    "secilmeyen": "tek sınıf (15; ن ي → B, ق → F her konumda) — seçilmedi (md. 77a); betikte yok, çatal yok",
                    "sozcuk_sonu_tanimi": "rasm-2 tokenının son harfi (ب ailesi çift bağlanan harflerdir; sonraki harf varsa daima bağlanır, son biçimi yalnız sözcük sonunda alır)",
                    "karar": "md. 77a — konumlu 18 sınıf, tek iskelet kolu"},
        "sozcuk_birimi_notu": "37:130 إِلْ يَاسِينَ: Hafs إِلْيَاسِينَ (tek ad, İlyâsîn); Nâfi', İbn Âmir, Ya'kûb آلِ يَاسِينَ. Osmânî rasmda ال ياسين ayrı yazılır (iki okunuşu birden taşır). Aile 3 rasm birimi 2 token (77.430); morph / lemma ölçüleri 1 kelime (77.429; morph 37:130:3). Konumlu iskelet her iki birimde aynı; harf akışı etkilenmez.",
        "bilinen_sinirlar": [
            "Bölgesel mushaflar arası rasm farkları (ed-Dânî, el-Mukni', emsar mushafları ihtilafı bâbı; birkaç düzine yer, çoğu tek harf / tek kelime, ör. 2:132 وَوَصَّىٰ / وَأَوْصَىٰ, 3:133 وَسَارِعُوٓا۟ / سَارِعُوا, 9:100 تَحْتَهَا / مِن تَحْتِهَا, 57:24 هُوَ ٱلْغَنِىُّ / ٱلْغَنِىُّ). ar_saf yalnız Hafs'ın mushaf yazımını taşır; sayı ve liste doğrulanmadı — 'kıraat-bağımsız' denemez.",
            "Dijital baskı farkı adayı: 12:39 / 12:41 يَٰصَىٰحِبَىِ dişi (KFGQPC basımında dişli mi dişsiz mi; doğrulanmadı).",
            "Indo-Pak baskılarında ـٔ yerine dişli hemze (imlâ farkı; kapsam dışı)."],
        "bilinen_sinirlar_notu": "Bu sınırlar dondurulan tabloya değil metin tabanına aittir; Aşama 1 ön-kaydına da girer (metin_tarihci §5 madde 10).",
    }


def envanter():
    v = json.load(open(f"{K}/veri/kuran_veri.json", encoding="utf-8"))
    tipler = set(); bos_yer = []; ntok = 0; nharf = 0; nfc_fark = 0
    for s in v["sureler"]:
        for a in s["ayetler"]:
            t = a["ar_saf"]; tipler.update(t)
            try:
                r = rasm2_tokenlar(t)
                if r != rasm2_tokenlar(u.normalize("NFC", t)):
                    nfc_fark += 1
            except KeyError:
                continue
            ntok += len(r); nharf += sum(map(len, r))
            # rasm-2'de boşalan ama Unicode harf (L) içeren token var mı? (ör. yalnız ء) — yer listesi
            for tok in t.split(" "):
                if tok and harfsiz_mi(tok) and any(u.category(c).startswith("L") and c not in "ـۥۦ" for c in tok):
                    bos_yer.append(f"{s['no']}:{a['no']} {tok}")
    disari = sorted(c for c in tipler if c not in T)
    mw = collections.defaultdict(set)
    for line in open(f"{K}/veri/morph.txt", encoding="utf-8"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 4 or ":" not in p[0]:
            continue
        s_, a_, w_, _ = p[0].split(":"); mw[(int(s_), int(a_))].add(int(w_))
    fark = []
    for s in v["sureler"]:
        for a in s["ayetler"]:
            r = [x for x in a["ar_saf"].split(" ") if x and not harfsiz_mi(x)]
            if len(r) != len(mw[(s["no"], a["no"])]):
                fark.append({"yer": f"{s['no']}:{a['no']}", "ar_saf_token": len(r), "morph_kelime": len(mw[(s["no"], a["no"])])})
    out = {
        "etiket": "Aşama 0 eksiksizlik denetimi; betimleyici; tip sıklığı YAZILMAZ",
        "ar_saf_tip_sayisi": len(tipler),
        "tablo_disi_tip_sayisi": len(disari), "tablo_disi_kod_noktalari": [f"U+{ord(c):04X}" for c in disari],
        "tablodaki_ama_ar_safta_olmayan": [f"U+{ord(c):04X}" for c in sorted(set(T) - tipler)],
        "tip_hedefleri": {f"U+{ord(c):04X}": {"ad": u.name(c, "?"), "rasm2": T[c]["hedef"] if c in T else "TABLO DIŞI"} for c in sorted(tipler)},
        "rasm2_cikti_tip_sayisi": len({h for c in tipler if c in T for h in [T[c]["hedef"]] if h and h != "BOSLUK"}),
        "nfc_uygulaninca_farkli_ayet": nfc_fark,
        "harf_iceren_ama_rasm2de_bosalan_token_yerleri": bos_yer,
        "toplam_rasm2_token": ntok, "toplam_rasm2_harf_uzunlugu": nharf,
        "morph_kelime_farki_yerleri": fark,
        "sha256": {"veri/kuran_veri.json": sha(f"{K}/veri/kuran_veri.json"), "veri/morph.txt": sha(f"{K}/veri/morph.txt")},
    }
    return out


if __name__ == "__main__":
    if "--tablo-yaz" in sys.argv:
        tj = tablo_json()
        tj["sha256_kaynak"] = {"veri/kuran_veri.json": sha(f"{K}/veri/kuran_veri.json"), "veri/morph.txt": sha(f"{K}/veri/morph.txt"),
                               "betikler/aile3_taban.py": sha(os.path.abspath(__file__))}
        json.dump(tj, open(f"{K}/tablolar/aile3_donusum_taslak.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("yazıldı: tablolar/aile3_donusum_taslak.json")
    if "--envanter" in sys.argv:
        e = envanter()
        json.dump(e, open(f"{K}/ciktilar/aile3/taban_envanter.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(json.dumps({k: e[k] for k in ("ar_saf_tip_sayisi", "tablo_disi_tip_sayisi", "tablo_disi_kod_noktalari",
                                            "tablodaki_ama_ar_safta_olmayan", "rasm2_cikti_tip_sayisi", "nfc_uygulaninca_farkli_ayet",
                                            "harf_iceren_ama_rasm2de_bosalan_token_yerleri", "toplam_rasm2_token",
                                            "toplam_rasm2_harf_uzunlugu", "morph_kelime_farki_yerleri")}, ensure_ascii=False, indent=1))
