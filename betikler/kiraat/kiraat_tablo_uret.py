# -*- coding: utf-8 -*-
"""kiraat_tablo_uret.py — `tablolar/kiraat_bayrak.json` üreticisi (KARARLAR md. 88, 92a, 92b).

Girdi (salt okunur): `notlar/kiraat/pilot37/okuyucu_A.json`, `okuyucu_B.json`, `UYUM.md`;
Hafs biçimi ve ayet SHA'sı `betikler/metin_taban.py` (ana kol) üzerinden betikle.
Çıktı: yalnız İKİ OKUYUCUNUN ORTAK içeriği. İçerik (okuyan kümesi, tarif cümlesi, harekeli biçim, kelime adresi)
iki okuyucuda ayrışırsa kayıt GİRMEZ ve betik `ICERIK_AYRISMASI` listesini yazıp 1 ile çıkar (kapsam dışı kayıt hariç,
bkz. `_meta.kapsam_disi_notu`). Etiket farkları (fark_turu, kayıt bölme, okuyan düzeyi, adres bölmesi) iki etiketle
yazılır ve `etiket_kesinlesmedi: true` alır (şema kararına kadar).
Sıklık, istatistik hesaplanmaz. Tarih sabittir; iki koşu bayt aynı çıktı verir.
Çalıştırma: PYTHONHASHSEED=0 python3 -B betikler/kiraat/kiraat_tablo_uret.py
metin_tarihci, 2026-12-08.
"""
import hashlib, json, os, re, sys

sys.dont_write_bytecode = True
K = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/../..")
sys.path.insert(0, f"{K}/betikler")
import metin_taban as mt  # noqa: E402

PILOT = f"{K}/notlar/kiraat/pilot37"
CIKTI = f"{K}/tablolar/kiraat_bayrak.json"
PDF_SHA = "bc28da0bc0005463ac8efbd9dbc38e16efeec2cb36f549a476f65f79be90ff9c"
SURE = 37
TARIH = "2026-12-08"


def sha_dosya(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


A = json.load(open(f"{PILOT}/okuyucu_A.json", encoding="utf-8"))
B = json.load(open(f"{PILOT}/okuyucu_B.json", encoding="utf-8"))
for d in (A, B):
    assert d["kaynak_sha256"] == PDF_SHA
RA = {r["id"]: r for r in A["kayitlar"]}
RB = {r["id"]: r for r in B["kayitlar"]}

# ---- Eşleme (UYUM.md'den; içerik eşleşmesi aşağıda betikle sınanır) ----
FERS = [("A37-02", ["B-02"]), ("A37-03", ["B-03"]), ("A37-04", ["B-04"]), ("A37-06", ["B-06"]),
        ("A37-08", ["B-08"]), ("A37-09", ["B-09"]), ("A37-14", ["B-14"]), ("A37-15", ["B-15"]),
        ("A37-17", ["B-17"]), ("A37-19", ["B-19"]), ("A37-21", ["B-21", "B-22", "B-23"]),
        ("A37-22", ["B-24"]), ("A37-25", ["B-26"]), ("A37-26", ["B-27"]),
        ("A37-29", ["B-30"]), ("A37-30", ["B-31"]), ("A37-31", ["B-32"]),
        ("A37-32", ["B-33"]), ("A37-33", ["B-34"]), ("A37-34", ["B-35"])]
ATIF = [("A37-01", ["B-01"]), ("A37-05", ["B-05"]), ("A37-07", ["B-07"]), ("A37-10", ["B-10"]),
        ("A37-11", ["B-11"]), ("A37-12", ["B-12"]), ("A37-13", ["B-13"]), ("A37-16", ["B-16"]),
        ("A37-18", ["B-18"]), ("A37-24", ["B-25"]), ("A37-27", ["B-28"]), ("A37-28", ["B-29"])]
BELIRSIZ = [("A37-23", ["B-24"])]      # A ayrı kayıt; B ana kayıtta (B-24) belirsiz notu
KAPSAM_DISI = [("A37-20", ["B-20"])]

# Denetim C-1 (notlar/denetim_okuma_sonu/rapor_md92_kiraat.md §4): c. 2 s. 359 sat. 16–21, denetçinin 600 dpi aktarımı.
# Kitap adı sayfada اللوامح (okuyucu A'nın اللوائح'i 150 dpi okuma yanılgısı; metin_tarihci 600 dpi kesitte ayrıca gördü).
# okuyucu_A.json tarihî kayıt olarak değiştirilmez; düzeltme bu katmanda.
KD_TARIF_SAYFA = {"A37-20": ("فقد أثبتها الامام أبو الفضل الرازى فى كتابه اللوامح أنها قراءة ابن محيصن وأبى الرجاء من غير خلاف عنهما "
                             "قال وكذلك الحسن وعكرمة بخلاف عنهما وذلك فى (وان الياس، وعلى الياسين) جميعا وافقهم ابن عامر فى (وإن الياس) "
                             "قال وهذا ما دخل فيه لام التعريف على (ياس) وكذلك (الياسين) وقال فى سورة الانعام قرأ الحسن وقتادة وابن هرمز "
                             "(والياس) بوصل الهمزة فاللام فيه للتعريف والاسم (ياس) انتهى.")}

# Denetim N-1: İsbahânî yüzey biçimleri — tarif sayfada doğrulandı, harekeli biçim tarifteki işlemden (nakil / vasl) kuruldu.
BICIM_KURULDU = {"A37-09", "A37-26"}
kullanilan_A = {a for a, _ in FERS + ATIF + BELIRSIZ + KAPSAM_DISI}
kullanilan_B = {b for _, bs in FERS + ATIF + KAPSAM_DISI for b in bs}
assert kullanilan_A == set(RA), sorted(set(RA) ^ kullanilan_A)
assert kullanilan_B == set(RB), sorted(set(RB) ^ kullanilan_B)

# ---- Normalleştirme (yalnız karşılaştırma için; çıktıya okuyucunun yazımı aynen gider) ----
def norm_ar(t):
    t = re.sub(r"[ً-ْٰۖ-ۭ]", "", t)          # hareke / Kur'an işaretleri
    t = t.translate(str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه"}))
    return re.sub(r"[\s\(\)«»\.،,·؛:\-…]", "", t)


def norm_harekeli(t):
    if t is None:
        return None
    return re.sub(r"\s*\(.*?\)\s*", "", t).strip()     # okuyucunun parantez içi Türkçe açıklaması atılır


def norm_duzey(t):
    """okuyan_duzeyi karşılaştırması: parantez içi açıklama ve şapka farkı atılır (ör. 'karma (imam + râvî)' = 'karma (imam + ravi)')."""
    t = re.sub(r"\s*\(.*?\)\s*", "", t or "").strip()
    return t.translate(str.maketrans("âîûÂÎÛ", "aiuAIU"))


ADLAR = ["ابن كثير", "أبو عمرو", "ابن عامر", "أبو جعفر", "أبو بكر", "ابن ذكوان", "ابن مهران", "ابن محيصن",
         "أبو الرجاء", "المدنيان", "الباقون", "الأصبهاني", "الأزرق", "الكسائي", "البزي", "نافع", "عاصم",
         "حمزة", "يعقوب", "خلف", "حفص", "قالون", "ورش", "رويس", "روح", "هشام", "الحسن", "عكرمة", "هؤلاء"]
AD_TR = {"نافع": "Nâfi'", "ابن كثير": "İbn Kesîr", "أبو عمرو": "Ebû Amr", "ابن عامر": "İbn Âmir", "عاصم": "Âsım",
         "حمزة": "Hamza", "الكسائي": "Kisâî", "أبو جعفر": "Ebû Ca'fer", "يعقوب": "Ya'kûb", "خلف": "Halef (el-Âşir)",
         "حفص": "Âsım / Hafs", "أبو بكر": "Âsım / Şu'be (Ebû Bekr)", "قالون": "Nâfi' / Kâlûn", "ورش": "Nâfi' / Verş",
         "الأصبهاني": "Verş / el-İsbahânî tarîki", "الأزرق": "Verş / el-Ezrak tarîki", "البزي": "İbn Kesîr / Bezzî",
         "رويس": "Ya'kûb / Ruveys", "روح": "Ya'kûb / Ravh", "ابن ذكوان": "İbn Âmir / İbn Zekvân", "هشام": "İbn Âmir / Hişâm",
         "ابن مهران": "İbn Mihrân (tarîk)", "المدنيان": "el-Medeniyyân (Nâfi', Ebû Ca'fer)", "الباقون": "el-bâkûn",
         "هؤلاء": "hâülâi (göndergesi belirsiz)", "ابن محيصن": "İbn Muhaysın (on dışı)", "أبو الرجاء": "Ebû'r-Recâ (on dışı)",
         "الحسن": "Hasan (on dışı)", "عكرمة": "İkrime (on dışı)"}


def adlar(metin):
    """Bir dizgide geçen kanonik okuyucu adları (uzun ad önce; eşleşen kısım silinir)."""
    t, bulunan = metin, []
    for ad in ADLAR:
        if ad in t:
            bulunan.append(ad)
            t = t.replace(ad, " ")
    return bulunan


def okuyan_A(r, alan="okuyan"):
    v = r.get(alan) or []
    return sorted({x for o in v for x in adlar(re.sub(r"\(؛.*?\)", "", o["ad_ar"]))}, key=ADLAR.index)


def okuyan_B(rs, alan="okuyan"):
    out = set()
    for r in rs:
        for o in r.get(alan) or []:
            out |= set(adlar(o))
    return sorted(out, key=ADLAR.index)


def tarif_A(r):
    return r["farkli_okuyus"]["tarif_ar"]


def tarif_B(r):
    return r["farkli_okuyus"]["tarif"]


def ortak_tarif(ta, tb):
    """İki aktarım normalleştirilince biri ötekini kapsıyorsa kısa olan (ortak kısım) döner."""
    na, nb = norm_ar(ta), norm_ar(tb)
    if ta == tb:
        return ta, "A=B"
    if na == nb:
        return ta, "A~B (yazım farkı)"
    if na in nb:
        return ta, "A (B'nin aktarımı A'yı kapsıyor)"
    if nb in na:
        return tb, "B (A'nın aktarımı B'yi kapsıyor)"
    return None, None


# ---- Adres: (ayet, token) çiftleri, morph adresleri ----
def ayet_listesi(x):
    return x if isinstance(x, list) else [x]


def adres_A(r):
    ka = r["kelime_adresi"]
    if ka is None:
        return None
    ay = ayet_listesi(r["ayet"])
    cift, morph = set(), set(ka["morph"])
    if len(ay) == 1:
        for tl in ka["token"]:
            cift |= {(ay[0], t) for t in tl}
    else:
        for m, tl in zip(ka["morph"], ka["token"]):
            a = ":".join(m.split(":")[:2])
            cift |= {(a, t) for t in tl}
    return cift, morph


def adres_B(rs):
    cift, morph = set(), set()
    for r in rs:
        ay, kel = ayet_listesi(r["ayet"]), r["kelime"]
        kel = kel if isinstance(kel, list) else [kel]
        if len(ay) != len(kel):
            ay = [ay[0]] * len(kel)
        for a, k in zip(ay, kel):
            cift |= {(a, t) for t in k["token"]}
            morph |= set(k["morph"])
    return cift, morph


def ayet_no(a):
    return int(a.split(":")[1])


def hafs(cift):
    """Hafs biçimi ve ayet SHA'sı ana tabandan betikle."""
    by = {}
    for a, t in sorted(cift, key=lambda x: (ayet_no(x[0]), x[1])):
        by.setdefault(a, []).append(t)
    bicim, sha = {}, {}
    for a, ts in by.items():
        metin = mt.metin(SURE, ayet_no(a), "ana")
        toks = metin.split(" ")
        bicim[a] = " ".join(toks[t - 1] for t in ts)
        sha[a] = mt.sha_metin(metin)
    return by, bicim, sha


def sha_sina(r, sha):
    """Okuyucunun yazdığı ayet SHA'sı betiğin hesapladığıyla aynı mı (taban değişmedi mi)."""
    h = r.get("hafs_metin_sha")
    if h is None:
        return
    if isinstance(h, str):
        h = {ayet_listesi(r["ayet"])[0]: h}
    for a, v in h.items():
        if a in sha:
            assert v == sha[a], (r["id"], a)


def esit_mi(x, y):
    return x == y


AYRISMA = []
ETIKET_NOTU = []


def kaynak_alani(ra, rbs):
    sa = ra["kaynak"]["sayfa"]
    sb = [rb["kaynak"]["sayfa"] for rb in rbs]
    k = {"kod": "K1", "baski": "en-Neşr fi'l-kırââti'l-aşr, tsh. Ali Muhammed ed-Dabbâ' (Dâru'l-Kütübi'l-İlmiyye ofseti)",
         "cilt": 2}
    sbs = sorted({str(x) for x in sb})
    if len(sbs) == 1 and sbs[0] == str(sa):
        k["sayfa"] = sa
    else:
        k["sayfa_A"] = sa
        k["sayfa_B"] = sb[0] if len(sb) == 1 else sb
    k["satir_yaklasik_A"] = ra["kaynak"].get("satir_yaklasik")
    satB = [rb["kaynak"].get("satir_yaklasik") for rb in rbs]
    k["satir_yaklasik_B"] = satB[0] if len(set(map(str, satB))) == 1 else satB
    k["dosya_sha256"] = PDF_SHA
    return [k]


def ortak_kayit(ra, rbs, tur):
    """tur: 'fers' | 'atif' | 'belirsiz'. Ortak içerik sınanır; ayrışma AYRISMA'ya yazılır."""
    rid = ra["id"]
    bid = [rb["id"] for rb in rbs]
    kes = []                      # kesinleşmeyen (etiket) alanlar
    out = {}

    # adres
    aA, aB = adres_A(ra), adres_B(rbs)
    if aA[0] == aB[0]:
        cift = aA[0]
    else:
        ortak = aA[0] & aB[0]
        if not ortak:
            AYRISMA.append((rid, bid, "kelime_adresi kesişmiyor"))
            return None
        cift = ortak
        kes.append("kelime_adresi")
    by, bicim, sha = hafs(cift)
    sha_sina(ra, sha)
    for rb in rbs:
        sha_sina(rb, sha)
    ayetler = list(by)
    out["ayet"] = ayetler[0] if len(ayetler) == 1 else ayetler
    morph = sorted(aA[1] & aB[1], key=lambda m: tuple(map(int, m.split(":"))))
    out["kelime_adresi"] = {"morph": morph, "token": {a: by[a] for a in ayetler}}
    if "kelime_adresi" in kes:
        out["kelime_adresi_A"] = {"token": {a: sorted(t for (x, t) in aA[0] if x == a) for a in sorted({x for x, _ in aA[0]}, key=ayet_no)}}
        out["kelime_adresi_B"] = {"token": {a: sorted(t for (x, t) in aB[0] if x == a) for a in sorted({x for x, _ in aB[0]}, key=ayet_no)}}
    out["hafs_bicim"] = bicim[ayetler[0]] if len(ayetler) == 1 else bicim
    out["hafs_metin_sha"] = sha[ayetler[0]] if len(ayetler) == 1 else sha

    # tarif (kaynaktan Arapça; okuyucuların aktarımı)
    if tur == "belirsiz":
        ta, tb = tarif_A(ra), tarif_B(rbs[0])
    else:
        ta, tb = tarif_A(ra), tarif_B(rbs[0])
        if len({tarif_B(rb) for rb in rbs}) != 1:
            AYRISMA.append((rid, bid, "B kayıtlarının tarifi kendi içinde farklı"))
            return None
    t, kaynak = ortak_tarif(ta, tb)
    if t is None:
        AYRISMA.append((rid, bid, "tarif cümlesi ayrışıyor"))
        return None
    fo = {"tarif_ar": t, "tarif_aktarimi": kaynak}

    # harekeli biçim
    if tur == "fers":
        hA = ra["farkli_okuyus"].get("bicim")
        hBs = [rb["farkli_okuyus"].get("harekeli") for rb in rbs]
        hB = " ".join(h for h in hBs if h) if all(hBs) else None
        nA, nB = norm_harekeli(hA), norm_harekeli(hB)
        if hA == hB:
            fo["harekeli"] = hA
            fo["harekeli_uyumu"] = "A=B"
        elif nA == nB:
            fo["harekeli"] = nA
            fo["harekeli_uyumu"] = "A=B (okuyucunun parantez içi açıklaması atıldı)"
        elif nA and nB and (nA.endswith(" " + nB) or nB.endswith(" " + nA)):
            fo["harekeli"] = nA if len(nA) < len(nB) else nB
            fo["harekeli_uyumu"] = "A=B (birinde bağlam kelimesi de yazılı; kelimenin kendisi aynı)"
            fo["harekeli_A"], fo["harekeli_B"] = hA, hB
        else:
            AYRISMA.append((rid, bid, f"harekeli biçim ayrışıyor: {hA} / {hB}"))
            return None
        fo["harekeli_kaynagi"] = "kaynak harekesiz; iki okuyucu tarif cümlesinden bağımsız olarak aynı biçimi kurdu"
    if rid in BICIM_KURULDU:
        out["bicim_kuruldu"] = True
    out["farkli_okuyus"] = fo

    # okuyan
    oA = okuyan_A(ra)
    if tur == "belirsiz":
        oB = sorted(set(adlar(rbs[0]["belirsiz"])) & set(oA), key=ADLAR.index)
    else:
        oB = okuyan_B(rbs)
    if oA != oB:
        AYRISMA.append((rid, bid, f"okuyan ayrışıyor: {oA} / {oB}"))
        return None
    out["okuyan"] = oA
    out["okuyan_tr"] = [AD_TR[x] for x in oA]
    ih = any(o.get("ihtilaf") for o in ra.get("okuyan") or []) or any("بخلاف" in o for rb in rbs for o in rb.get("okuyan") or [])
    if ih:
        out["okuyan_ihtilafli"] = True
    dA = ra.get("okuyan_duzeyi")
    dB = sorted({rb.get("okuyan_duzeyi") for rb in rbs})
    if tur != "belirsiz":
        if [norm_duzey(dA)] == sorted({norm_duzey(x) for x in dB}):
            out["okuyan_duzeyi"] = norm_duzey(dA)
        else:
            out["okuyan_duzeyi_A"], out["okuyan_duzeyi_B"] = dA, dB[0] if len(dB) == 1 else dB
            kes.append("okuyan_duzeyi")
        hiA = okuyan_A(ra, "hafs_ile_okuyan")
        hiB = okuyan_B(rbs, "hafs_ile_okuyan")
        if hiA and hiA == hiB:
            out["hafs_ile_okuyan"] = hiA
        elif hiA or hiB:
            out["hafs_ile_okuyan_ortak_degil"] = {"A": hiA, "B": hiB,
                                                 "not": "isteğe bağlı alan; iki okuyucuda aynı değil, ortak içerik sayılmadı"}

    # fark türü (etiket)
    ftA = ra.get("fark_turu")
    ftB = sorted({rb.get("fark_turu") for rb in rbs})
    if tur == "belirsiz":
        out["fark_turu_A"] = ftA
        out["fark_turu_B"] = "(ayrı kayıt yok; " + rbs[0]["id"] + " içinde belirsiz notu)"
        kes += ["fark_turu", "kayit_bolme"]
    elif [ftA] == ftB:
        out["fark_turu"] = ftA
    else:
        out["fark_turu_A"] = ftA
        out["fark_turu_B"] = ftB[0] if len(ftB) == 1 else ftB
        kes.append("fark_turu")
    if ra.get("alt_bolum"):
        out["alt_bolum_A"] = ra["alt_bolum"]
    ub = sorted({rb.get("usul_alt") for rb in rbs if rb.get("usul_alt")})
    if ub:
        out["usul_alt_B"] = ub[0] if len(ub) == 1 else ub
    if len(rbs) > 1:
        kes.append("kayit_bolme")
        out["kayit_bolme"] = {"A": "tek kayıt (" + rid + ")", "B": f"{len(rbs)} kayıt ({', '.join(bid)})"}
    if tur == "belirsiz":
        out["kayit_bolme"] = {"A": "ayrı kayıt (" + rid + ")", "B": "ana kayıtta not (" + rbs[0]["id"] + ")"}

    # atıf
    if tur == "atif":
        out["atif"] = {"bab_A": (ra.get("atif") or {}).get("bab", "(A atıf alanı yok; usûl kaydı: " + str(ra.get("usul_alani")) + ")"),
                       "gonderilen_bab_B": rbs[0]["atif"]["gonderilen_bab"]}

    # belirsizlik
    bA = ra.get("belirsiz") or {}
    bA = bA.get("neden") if bA.get("var") else None
    bB = [rb.get("belirsiz") for rb in rbs if rb.get("belirsiz")]
    if bA or bB:
        out["belirsiz"] = {"A": bA, "B": bB[0] if len(bB) == 1 else (bB or None)}

    out["tarik"] = "Neşr (Tayyibe)"
    out["kaynak"] = kaynak_alani(ra, rbs)
    out["kaynak_turu"] = "birincil"
    out["dogrulama"] = "sayfada_dogrulandi"
    out["okuyucular"] = ["A", "B"]
    out["okuyucu_kayitlari"] = {"A": [rid], "B": bid}
    notlar = {}
    if ra.get("not"):
        notlar["A"] = ra["not"]
    nb = [rb["not"] for rb in rbs if rb.get("not")]
    if nb:
        notlar["B"] = nb[0] if len(set(nb)) == 1 else nb
    if notlar:
        out["okuyucu_notu"] = notlar
    out["dilbilim_notu"] = None
    if kes:
        out["etiket_kesinlesmedi"] = True
        out["kesinlesmeyen_alanlar"] = sorted(set(kes))
    out["giren"] = "metin_tarihci (betik: betikler/kiraat/kiraat_tablo_uret.py)"
    out["tarih"] = TARIH
    out["md"] = "88, 92b"
    return out


# ---- Usûl / ferş atıf ayrımı: kaynağın kendi gönderme sözüne göre (bâb ya da usûl adı → usûl; sûre adı → ferş) ----
USUL_ISARET = ["باب", "الإمالة", "الوقف"]


def atif_usul_mu(ra):
    t = tarif_A(ra)
    u = any(w in t for w in USUL_ISARET)
    a_etiket = bool(ra.get("usul")) or ra.get("fark_turu") == "usul"
    assert u == a_etiket, (ra["id"], u, a_etiket)   # kuralın A'nın usûl işaretiyle tutarlılığı
    return u


kayitlar, usul_atif, belirsiz_k = [], [], []
for a, bs in FERS:
    r = ortak_kayit(RA[a], [RB[b] for b in bs], "fers")
    if r:
        kayitlar.append(("fers", r))
for a, bs in ATIF:
    r = ortak_kayit(RA[a], [RB[b] for b in bs], "atif")
    if r is None:
        continue
    if atif_usul_mu(RA[a]):
        r["atif_turu"] = "usûl (gönderilen yer bir usûl bâbı; ayet bayrağını etkilemez)"
        usul_atif.append(r)
    else:
        r["atif_turu"] = "ferş (gönderilen yer başka bir sûrenin ferşi; içerik orada, çözülmedi)"
        r["icerik_cozulmedi"] = True
        kayitlar.append(("fers_atif", r))
for a, bs in BELIRSIZ:
    r = ortak_kayit(RA[a], [RB[b] for b in bs], "belirsiz")
    if r:
        belirsiz_k.append(r)

# ---- Kapsam dışı (şâz) — ayet bayrağını etkilemez ----
kd = []
for a, bs in KAPSAM_DISI:
    ra, rb = RA[a], RB[bs[0]]
    oA = okuyan_A(ra)
    oB = okuyan_B([rb])
    assert [x for x in oA] == [x for x in oB], (oA, oB)
    na, nb = norm_ar(tarif_A(ra)), norm_ar(tarif_B(rb))
    kd.append({
        "ayet": ["37:123", "37:130"], "okuyan": oA, "okuyan_tr": [AD_TR[x] for x in oA],
        "kapsam": "kapsam_disi (on kıraat dışı; İbnü'l-Cezerî Ebü'l-Fazl er-Râzî'den nakleder)",
        "tarif_ar_A": tarif_A(ra), "tarif_ar_B": tarif_B(rb),
        "tarif_ar_sayfa": KD_TARIF_SAYFA[a],
        "tarif_ar_sayfa_kaynagi": "denetçi aktarımı, c. 2 s. 359 sat. 16–21, 600 dpi (rapor_md92_kiraat.md §4); kitap adı metin_tarihci 600 dpi kesitte de اللوامح",
        "tarif_uyumu": "A=B" if na == nb else "ÇÖZÜLDÜ: kitap adı اللوامح (denetim 600 dpi); fark alıntı sınırı",
        "fark_turu_A": ra["fark_turu"], "fark_turu_B": rb["fark_turu"] + " + kapsam: " + rb.get("kapsam", ""),
        "etiket_kesinlesmedi": True, "kesinlesmeyen_alanlar": ["fark_turu", "kapsam_disi_isareti"],
        "kaynak": kaynak_alani(ra, [rb]), "dogrulama": "sayfada_dogrulandi", "okuyucular": ["A", "B"],
        "okuyucu_kayitlari": {"A": [a], "B": bs},
    })
    if na != nb:
        assert norm_ar(tarif_B(rb)) in norm_ar(KD_TARIF_SAYFA[a])          # B aktarımı sayfa cümlesinin baş kısmı
        kd[-1]["tarif_ayrisma_notu"] = ("A aktarımında kitap adı 'اللوائح' yazılı; sayfada 'اللوامح' (150 dpi okuma yanılgısı; okuyucu_A.json "
                                        "tarihî kayıt olarak değişmedi). Öteki fark alıntı sınırıdır: B cümlenin baş kısmını ('… وافقهم ابن عامر في (وإن الياس)') "
                                        "aktarıyor, A '...' ile atlayıp En'âm (6:85) cümlesini alıyor; ikisi de tarif_ar_sayfa içinde. "
                                        "Kayıt kapsam dışı olduğu için bayrağa girmez.")

if AYRISMA:
    print("ICERIK_AYRISMASI (kayıt girmedi):")
    for x in AYRISMA:
        print("  ", x)
    sys.exit(1)

# ---- Kimlik ----
def sira(r):
    a = ayet_listesi(r["ayet"])[0]
    return (ayet_no(a), min(min(v) for v in r["kelime_adresi"]["token"].values()))


ana = sorted([r for _, r in kayitlar], key=sira)
for i, r in enumerate(ana, 1):
    r["id"] = f"KB-{i:04d}"
usul_atif.sort(key=sira)
for i, r in enumerate(usul_atif, 1):
    r["id"] = f"KU-{i:04d}"
belirsiz_k.sort(key=sira)
for i, r in enumerate(belirsiz_k, 1):
    r["id"] = f"KBS-{i:04d}"
for i, r in enumerate(kd, 1):
    r["id"] = f"KD-{i:04d}"


def idli(r):
    return {"id": r.pop("id"), **r}


ana = [idli(r) for r in ana]
usul_atif = [idli(r) for r in usul_atif]
belirsiz_k = [idli(r) for r in belirsiz_k]
kd = [idli(r) for r in kd]

# ---- Ayet düzeyi bayrak (sûre 37) ----
ayet_sayisi = sum(1 for s, a, _ in mt.tum_ayetler("ana") if s == SURE)
var = {}
for r in ana:
    for a in ayet_listesi(r["ayet"]):
        var.setdefault(a, []).append(r["id"])
bayrak = {f"{SURE}:{n}": ("var" if f"{SURE}:{n}" in var else "yok") for n in range(1, ayet_sayisi + 1)}
dayanak = {a: var[a] for a in sorted(var, key=ayet_no)}

# etikete bağlı ayetler: bayrak yalnız etiketi kesinleşmemiş kayda dayanıyorsa
etiket_bagimli = {}
for a, ids in dayanak.items():
    rs = [r for r in ana if r["id"] in ids]
    if all(r.get("etiket_kesinlesmedi") and "fark_turu" in r.get("kesinlesmeyen_alanlar", []) and r.get("fark_turu_B") == "usul"
           for r in rs):
        etiket_bagimli[a] = {"kayitlar": ids, "not": "B'nin etiketiyle (usûl) bu ayet 'yok' olurdu; şema kararı (UYUM.md soru 1) bekleniyor"}
for r in ana:
    if "kelime_adresi" in r.get("kesinlesmeyen_alanlar", []):
        for kol in ("kelime_adresi_A", "kelime_adresi_B"):
            for a in r[kol]["token"]:
                if bayrak.get(a) == "yok":
                    etiket_bagimli[a] = {"kayitlar": [r["id"]], "not": f"yalnız {kol[-1]} okuyucusunun adresinde; ortak adres değil, bayrak 'yok' yazıldı"}

kaynak_sha = {f"notlar/kiraat/pilot37/{f}": sha_dosya(f"{PILOT}/{f}") for f in ("okuyucu_A.json", "okuyucu_B.json", "UYUM.md")}

tablo = {
    "_meta": {
        "ad": "kiraat_bayrak",
        "md": ["88 (pilot: Saffât, iki bağımsız okuyucu)", "92a (Q-6: okuyucu görmez; bayrak okumadan sonra kuralla birleştirilir)",
               "92b (Saffât taslağı tabloya girer; ortak içerik, sayfada_dogrulandi; tartışmalı etiketler iki okuyucunun etiketiyle)"],
        "tarih": TARIH,
        "kapsam": "yalnız sûre 37 ferşi",
        "kaynak": {"kod": "K1", "eser": "İbnü'l-Cezerî, en-Neşr fi'l-kırââti'l-aşr", "baski": "tsh. Ali Muhammed ed-Dabbâ', Dâru'l-Kütübi'l-İlmiyye (Beyrut) ofseti",
                   "cilt": 2, "bolum": "c. 2 s. 356 (سورة والصافات) – s. 361 sat. 2", "dosya": "nesr_cilt2.pdf (depo dışı: /home/claude/dis_kaynak/kiraat/nesr_metin/)",
                   "dosya_sha256": PDF_SHA, "kaynak_turu": "birincil (basılı baskının taraması)", "tarik": "Neşr (Tayyibe)"},
        "girdi_sha256": kaynak_sha,
        "uretici": "betikler/kiraat/kiraat_tablo_uret.py",
        "hafs_tabani": "betikler/metin_taban.py metin(37, a, 'ana'); hafs_bicim ve hafs_metin_sha betikle; okuyucuların yazdığı ayet SHA'ları betikle sınandı (aynı)",
        "ortak_icerik_kurali": ("Kayıt ancak iki okuyucuda okuyan kümesi (Arapça ad), tarif cümlesi (normalleştirilince biri ötekini kapsar), "
                                "harekeli biçim (parantez içi Türkçe açıklama atılınca aynı ya da biri bağlam kelimesiyle yazılmış) ve kelime adresi "
                                "(en az kesişim) uyuşursa girer. Normalleştirme yalnız karşılaştırma içindir (hareke, hemze / elif biçimi, ى/ي, ة/ه, boşluk, noktalama); "
                                "çıktıya okuyucunun yazımı aynen gider. tarif_aktarimi alanı hangi okuyucunun yazımının alındığını söyler."),
        "etiket_kurali": ("fark_turu, kayıt bölme, okuyan düzeyi ve adres bölmesi gibi etiketler iki okuyucuda farklıysa iki değer de yazılır "
                          "(…_A / …_B) ve etiket_kesinlesmedi: true; şema kararına (UYUM.md açık sorular 1–5) kadar."),
        "ayet_bayragi_kurali": ("md. 92a + plan §5: okuyucu (kör okuma) bayrağı görmez; bayrak okumadan sonra kuralla birleştirilir. "
                                "Sûre 37: 'var' = ana listede (kayitlar) ayeti kapsayan en az bir sayfada_dogrulandi kaydı (ferş ya da ferş atfı) var; "
                                "değilse 'yok' (sûrenin ferşi kaynakta baştan sona iki okuyucuca okundu). Usûl atıfları, belirsiz infirâd kaydı ve "
                                "kapsam dışı (şâz) kayıtlar bayrağı etkilemez. Öteki bütün sûreler: 'bilinmiyor' (liste yok; md. 92a). "
                                "'bilinmiyor' ile 'belirsiz' karıştırılmaz: 'belirsiz' plan §5'te yalnız tohum / bellek kaydı olan ayet içindir; bu tabloda kullanılmadı."),
        "oteki_sureler": "bilinmiyor",
        "usul_atiflari_notu": "usul_atiflari alt listesi: kaynağın 'تقدم … باب / الإمالة / الوقف' göndermeleri; ayet bayrağını etkilemez (plan §1, §5).",
        "atif_ayrimi_kurali": "Atıf, kaynağın gönderme sözünde 'باب', 'الإمالة' ya da 'الوقف' geçiyorsa usûl; bir sûre adına gönderiyorsa ferş atfı (betikte; A'nın usûl işaretiyle tutarlılığı sınandı).",
        "doldurulmayan_alanlar": ("rasm_uyumu (rasm-2 sınaması yapılmadı), dilbilim_notu (dilbilimci doldurur), bâkûn açılımı "
                                  "(UYUM.md açık soru 4: kaydın parçası mı türetilmiş alan mı — okuyucu açılımları tabloya alınmadı; okuyan alanı kaynaktaki 'الباقون' ile kalır)."),
        "bicim_kuruldu_notu": ("bicim_kuruldu: true (denetim N-1) = tarif cümlesi sayfada doğrulandı, harekeli yüzey biçimi kaynakta yazılı değil, "
                               "tarifteki işlemden (nakil / vasl) kuruldu. Bütün ferş kayıtlarında harekeli biçim tariften kurulmuştur (kaynak harekesiz; "
                               "harekeli_kaynagi alanı); bu işaret yalnız biçimi bir usûl işlemine dayanan iki İsbahânî kaydı içindir."),
        "kapsam_disi_notu": "Kapsam dışı (şâz) kayıt içerik sınamasından muaf tutuldu, yalnız okuyan kümesi sınandı; tarif ayrışması denetimde (C-1) sayfadan çözüldü, sayfa cümlesi tarif_ar_sayfa alanında.",
        "olcum_notu": "Kıraat bayrağı önceki bilgidir, ölçüm değildir; bir örüntünün kanıtı olarak kullanılmaz. Bayrağa dayanan ölçü ancak ön-kayıtla girer.",
        "sayilar": {"kayitlar": len(ana), "kayitlar_fers": sum(1 for t, _ in kayitlar if t == "fers"),
                    "kayitlar_fers_atif": sum(1 for t, _ in kayitlar if t == "fers_atif"),
                    "usul_atiflari": len(usul_atif), "belirsiz_kayitlar": len(belirsiz_k), "kapsam_disi": len(kd),
                    "etiket_kesinlesmedi": sum(1 for r in ana + usul_atif + belirsiz_k + kd if r.get("etiket_kesinlesmedi")),
                    "sure37_ayet": ayet_sayisi, "sure37_var": sum(1 for v in bayrak.values() if v == "var"),
                    "sure37_yok": sum(1 for v in bayrak.values() if v == "yok")},
    },
    "kayitlar": ana,
    "usul_atiflari": usul_atif,
    "belirsiz_kayitlar": belirsiz_k,
    "kapsam_disi": kd,
    "ayet_bayragi": {"37": bayrak, "oteki_sureler": "bilinmiyor"},
    "ayet_bayragi_dayanak": dayanak,
    "ayet_bayragi_etiket_bagimli": etiket_bagimli,
}

veri = json.dumps(tablo, ensure_ascii=False, indent=1) + "\n"
with open(CIKTI, "w", encoding="utf-8") as f:
    f.write(veri)
print("yazıldı:", os.path.relpath(CIKTI, K), hashlib.sha256(veri.encode("utf-8")).hexdigest())
print(json.dumps(tablo["_meta"]["sayilar"], ensure_ascii=False))
