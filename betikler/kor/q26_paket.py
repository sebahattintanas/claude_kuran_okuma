#!/usr/bin/env python3
"""Q-26 kör ajan paketi (KARARLAR md. 98c; kapsam md. 98b; yalıtım md. 96a/b; rol sayısı md. 125a). TASLAK.

Görev (md. 98c, kullanıcı: "(a) Bağımsız ajan kurar"): 37'yi görmemiş, yalıtılmış belleksiz ajan sınıf ölçütü +
sıklıksız lemma listesinden 🜂 tetik listesini yeniden kurar; diff raporlanır (diff: q26_diff.py).
İzin listesi (şema taslağı §5 Y-3): sınıf ölçütü + sıklıksız lemma listesi. Başka hiçbir şey gönderilmez.

Bu betik Kur'an üzerinde ölçüm yapmaz, API çağırmaz, ağ kullanmaz. Yalnız lemma dizgelerini toplar.
Kaynak kodda Arapça dizge yoktur; gerekenler \\u kaçışıyla yazılır (anahtar_denetim.py taban diff'i 0 kalsın; denetim Z-1).

Girdiler (salt okunur):
  veri/morph.txt                 — ad (N) lemmalarının seçimi (sütun 3 == "N")
  tablolar/kok_envanteri.json    — dizge anahtarları (NFC); envanterde olmayan dizge listeye girmez (md. 98b "dizgeler envanter
                                   anahtarlarına bağlı (NFC)"; KZ3 §3)
  tablolar/morph_duzeltme.json   — yalnız --morph-katman duzeltilmis ile ve her koşuda eşitlik sınaması için
  notlar/ekip_masasi/okuma2_tur2/kozmolog.md — YALNIZ --denetim için: KZ2 A bölümündeki Arapça sözcükler yasak listesidir (denetim Z-2)

Çıktılar (ciktilar/kor/q26/):
  paket/paket.json   — GÖNDERİLEN tek dosya: {"sinif_olcutu": str, "lemmalar": [str, ...]} (sıklık, adres, sûre, kök YOK)
  talimat.md         — GÖNDERİLEN talimat (kor_api.py oku --talimat)
  manifest.json      — GÖNDERİLMEZ: girdi SHA'ları, seçenekler, beklenen gonderilen_sha256

Kullanım (depo kökünden):
  PYTHONHASHSEED=0 python3 betikler/kor/q26_paket.py                   # üret (varsayılanlar: --evren genis --morph-katman ham --olcut a)
  PYTHONHASHSEED=0 python3 betikler/kor/q26_paket.py --denetim         # sızıntı denetimi, rc 0 / 1
  PYTHONHASHSEED=0 python3 betikler/kor/q26_paket.py --denetim-sinama  # sentetik sızıntı enjeksiyonu: her tür yakalanmalı, rc 0 / 1

Rastgelelik yok (liste NFC kod noktası sırasıyla alfabetik). PYTHONHASHSEED=0 yine de zorunlu tutulur (CLAUDE.md).
"""
import argparse, hashlib, json, os, re, sys, tempfile, unicodedata

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MORPH = os.path.join(KOK, "veri", "morph.txt")
ENVANTER = os.path.join(KOK, "tablolar", "kok_envanteri.json")
DUZELTME = os.path.join(KOK, "tablolar", "morph_duzeltme.json")
KOZMOLOG_KART = os.path.join(KOK, "notlar", "ekip_masasi", "okuma2_tur2", "kozmolog.md")
CIKTI = os.path.join(KOK, "ciktilar", "kor", "q26")
PAKET_DIZIN = os.path.join(CIKTI, "paket")
PAKET = os.path.join(PAKET_DIZIN, "paket.json")
TALIMAT = os.path.join(CIKTI, "talimat.md")
MANIFEST = os.path.join(CIKTI, "manifest.json")

MODEL = "claude-opus-5-5"
MAKS = 16000  # kor_api.py --maks varsayılanı; beklenen gonderilen_sha256 buna göre hesaplanır

NFC = lambda s: unicodedata.normalize("NFC", s)

# ---------------------------------------------------------------------------------------------------------------
# Sınıf ölçütü metni (denetim Ö-2: KZ2 A + md. 98b ile birebir). Bu yorumlar pakete GİRMEZ.
#   satır 1 — KZ2 A "Ölçüt" cümlesi (kozmolog.md satır 7) aynen; yalnız kalın biçim düştü ve "Kök tetiklemez. (S1, S2 dersi)"
#             kuyruğu ayrıldı ("tetik" ajana tanımsız proje terimi; "(S1, S2 dersi)" proje atfı).
#   sınıflar — KZ2 A satır 8–11 etiketleri ("A1 gök/yer", "A2 gök cismi", "A3 gece/gündüz", "A4 zaman birimi") = md. 98b (a)
#             "gök, yer, gök cismi, gece / gündüz, zaman birimi".
#   son satır — KZ2 A "Kök tetiklemez" + md. 98b'de seçilmeyen (c) "kök düzeyi": seçim lemma düzeyindedir. "Tetik" sözcüğü kullanılmadı.
# Bilerek ALINMADI: KZ2 A'nın örnek lemmaları (satır 8–11); eşlikçi fiiller (satır 12) ve md. 98b "fiiller yalnız eşlikçi" cümlesi
#   (önceki taslaktaki "Fiiller bu listede yoktur; fiiller tetik değildir" ÇIKARILDI: "tetik" tanımsız, ayrıca pakette morph'ta başka
#   yerde V olarak da geçen 3 lemma var, cümle tam doğru değildi); sınır vakaları (satır 14); çok anlamlılık kuralı (satır 15: tetik
#   mekanik, okuyucu tetik_gecerli yazar; bir lemmanın çok anlamlılık yüzünden liste dışı bırakılması); "liste dışında kalanlar"
#   (satır 16–19: ışık, atmosfer, teolojik üst kat); "(S1, S2 dersi)".
# Seçenek --olcut b: (a) + ışık / atmosfer dışlama cümlesi (md. 98b'de SEÇİLEN (a)'nın (b)'ye göre dışladığı sınıflar; açık soru).
# ---------------------------------------------------------------------------------------------------------------
OLCUT_A = (
    "Ölçüt: fiziksel evrenin bir öğesini, bir zaman birimini ya da bir gök/yer olayını adlandıran ad lemması.\n"
    "Sınıflar:\n"
    "A1 — gök/yer\n"
    "A2 — gök cismi\n"
    "A3 — gece/gündüz\n"
    "A4 — zaman birimi\n"
    "Seçim kök düzeyinde değil, lemma düzeyindedir."
)
OLCUT_B_EK = "\nIşık ve atmosfer olaylarını adlandıran lemmalar bu dört sınıfa girmez."

TALIMAT_METNI = """# Görev

Yukarıdaki `paket.json` dosyasında iki alan var:

- `sinif_olcutu`: dört sınıflı (A1–A4) bir sınıf ölçütü;
- `lemmalar`: Kur'an Arapçasındaki ad (isim) lemmalarının alfabetik listesi. Listede yalnız lemma dizgeleri vardır; başka bilgi yoktur.

Yapacağın iş: listeyi baştan sona gözden geçir ve ölçüte göre A1, A2, A3 ya da A4 sınıfına giren lemmaları seç.

Kurallar:

- Yalnız bu ölçüte ve bu listeye dayan.
- Her seçilen lemmayı listedeki dizgeyle harfi harfine aynı yaz (harekeler dahil). Listede olmayan dizge yazma.
- Her lemmaya tek sınıf ver. Bir lemma birden çok sınıfa uyuyorsa en uygun olanı seç ve `not` alanına kısaca yaz.
- Gerekçe isteğe bağlıdır; yazacaksan `not` alanında en çok on kelime.
- Seçip seçmemekte zorlandığın lemmaları (seçtiklerin dahil) ayrıca `sinirda` listesine yaz.
- Yanıtın yalnız aşağıdaki biçimde tek bir JSON nesnesi olsun; JSON dışında metin yazma.

```json
{
  "secilen": [
    {"lemma": "<listeden aynen>", "sinif": "A1 | A2 | A3 | A4", "not": "<boş ya da en çok on kelime>"}
  ],
  "sinirda": [
    {"lemma": "<listeden aynen>", "secildi": true, "not": "<en çok on kelime>"}
  ],
  "baglam_beyani": "<bu dosya ve bu talimat dışında bağlamında başka bir belge, not ya da bellek var mı? 'yok' ya da kısa liste>"
}
```
"""


def sha_dosya(yol):
    with open(yol, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def duzeltme_haritasi():
    """token adresi -> [(cikar, yaz)] ; '(segment yok)' segmenti siler."""
    d = json.load(open(DUZELTME, encoding="utf-8"))["duzeltmeler"]
    h = {}
    for r in d:
        h.setdefault(r["token"], []).append((r["cikar"], r["yaz"]))
    return h


def ad_lemmalari(katman):
    """morph'ta en az bir segmenti sütun 3 == 'N' olan lemmalar (NFC) ve etiket özeti (yalnız evren seçeneği için)."""
    harita = duzeltme_haritasi() if katman == "duzeltilmis" else {}
    ozet = {}
    with open(MORPH, encoding="utf-8") as f:
        for satir in f:
            p = satir.rstrip("\n").split("\t")
            if len(p) < 4 or p[0].count(":") != 3:
                continue
            etiket = p[3]
            for cikar, yaz in harita.get(p[0], []):
                if yaz == "(segment yok)":
                    etiket = None
                    break
                if cikar in etiket:
                    etiket = etiket.replace(cikar, yaz, 1)
            if etiket is None or p[2] != "N":
                continue
            ogeler = etiket.split("|")
            lem = [x[4:] for x in ogeler if x.startswith("LEM:")]
            if not lem:
                continue
            l = NFC(lem[0])
            o = ozet.setdefault(l, {"n": 0, "PN": 0, "ADJ": 0, "ACT_PCPL": 0, "PASS_PCPL": 0})
            o["n"] += 1
            for t in ("PN", "ADJ", "ACT_PCPL", "PASS_PCPL"):
                if t in ogeler:
                    o[t] += 1
    return ozet


def envanter_anahtarlari():
    env = json.load(open(ENVANTER, encoding="utf-8"))
    return {NFC(l) for k, v in env.items() if not k.startswith("_") for l in v.get("lemmalar", {})}


def evren(katman, secim):
    env = envanter_anahtarlari()
    ozet = ad_lemmalari(katman)
    l = {x for x in ozet if x in env}
    if secim == "dar":  # bütün N segmentleri PN, ADJ ya da sıfat-fiil olan lemmalar çıkar
        l = {x for x in l if not any(ozet[x][t] == ozet[x]["n"] for t in ("PN", "ADJ", "ACT_PCPL", "PASS_PCPL"))}
    elif secim == "ozel_ad_haric":
        l = {x for x in l if ozet[x]["PN"] != ozet[x]["n"]}
    return sorted(l)


def beklenen_gonderilen_sha(paket_metni, talimat_metni, model=MODEL, maks=MAKS):
    """kor_api.py oku() gövdesinin aynısı: tek dosya (paket.json), ardından talimat; sistem istemi yok."""
    mesaj = f"<dosya ad=\"paket.json\">\n{paket_metni}\n</dosya>" + "\n\n" + talimat_metni
    govde = {"model": model, "max_tokens": maks, "messages": [{"role": "user", "content": mesaj}]}
    return sha_b(json.dumps(govde, ensure_ascii=False).encode("utf-8"))


def uret(a):
    lemmalar = evren(a.morph_katman, a.evren)
    ham = evren("ham", a.evren)
    duz = evren("duzeltilmis", a.evren)
    olcut = OLCUT_A + (OLCUT_B_EK if a.olcut == "b" else "")
    paket = {"sinif_olcutu": olcut, "lemmalar": lemmalar}
    paket_metni = json.dumps(paket, ensure_ascii=False, indent=1) + "\n"
    os.makedirs(PAKET_DIZIN, exist_ok=True)
    with open(PAKET, "w", encoding="utf-8", newline="\n") as f:
        f.write(paket_metni)
    with open(TALIMAT, "w", encoding="utf-8", newline="\n") as f:
        f.write(TALIMAT_METNI)
    manifest = {
        "tur": "q26_paket_manifest", "durum": "TASLAK — gönderilmez",
        "karar": "md. 98c (kapsam md. 98b; yalıtım md. 96a/b; rol md. 125a)",
        "secenekler": {"evren": a.evren, "morph_katman": a.morph_katman, "olcut": a.olcut, "sira": "NFC kod noktası, alfabetik"},
        "lemma_sayisi": len(lemmalar),
        "katman_esitligi": {"ham_sayi": len(ham), "duzeltilmis_sayi": len(duz), "ayni_liste": ham == duz},
        "girdi_sha256": {"veri/morph.txt": sha_dosya(MORPH), "tablolar/kok_envanteri.json": sha_dosya(ENVANTER),
                          "tablolar/morph_duzeltme.json": sha_dosya(DUZELTME),
                          "notlar/ekip_masasi/okuma2_tur2/kozmolog.md (yalnız denetim yasak listesi)": sha_dosya(KOZMOLOG_KART),
                          "betikler/kor/q26_paket.py": sha_dosya(os.path.abspath(__file__))},
        "cikti_sha256": {"paket/paket.json": sha_dosya(PAKET), "talimat.md": sha_dosya(TALIMAT)},
        "beklenen_gonderilen_sha256": {"model": MODEL, "max_tokens": MAKS,
                                       "deger": beklenen_gonderilen_sha(paket_metni, TALIMAT_METNI)},
        "not": "Depoda .gitattributes '* -text' (md. 120): Windows checkout dosyayı değiştirmez; dosya SHA'ları tabloyla EŞİT olmalı, "
               "değilse koşu yapılmaz. gonderilen_sha256 her kayıtta beklenen değere eşit olmalı.",
    }
    with open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({k: manifest[k] for k in ("lemma_sayisi", "katman_esitligi", "cikti_sha256", "beklenen_gonderilen_sha256")},
                     ensure_ascii=False, indent=2))


# ---------------------------------------------------------------------------------------------------------------
# Sızıntı denetimi
# ---------------------------------------------------------------------------------------------------------------
ARAP_HARF = re.compile(r"[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff]")   # Z-2: ölçüt ve talimatta hiç olmaz
ARAP_SOZCUK = re.compile(r"[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff]+")
HAREKE = re.compile(r"[\u0610-\u061a\u064b-\u065f\u06d6-\u06ed\u0640]")  # hançer elif (U+0670) önce elife çevrilir
SAFFAT_AR = "\u0635\u0627\u0641\u0627\u062a"   # sûre adının harekesiz gövdesi (Z-1: kaçışla)

YASAK_LATIN = [  # (ad, desen) — sade_latin() çıktısında (NFKC, birleşik işaretler sökülmüş, küçük harf) aranır
    ("adres deseni", r"\d+\s*[:\uff1a]\s*\d+"),
    ("sûre adı (Saffât)", r"s[a]+f+[a]+t"),
    ("sûre / surah sözcüğü", r"\bsure\w*|\bsurah?\b|\bsurat\b"),  # çekimli Türkçe: sûresi, sûrenin (denetim 2 Z-4)
    ("ayet / verse sözcüğü", r"\b[a]yet|\bayah?\b|\bayat\b|\bverses?\b"),
    ("Mercek", r"mercek"),
    ("Okuma 2", r"okuma[\s_\-]*(2|ii|iki|two)\b"),
    ("pilot", r"\bpilot"),
    ("proje / depo adı", r"claude_kuran|kuran_okuma|kuran\s+mere?cek|ekip\s+masas|kuyruk|kararlar|onkayit|on-kayit"),
    ("rol adı", r"kozmolog|dilbilimci|kriptolog|matematik[c]i|denet[c]i|temsilci"),
    ("proje terimi", r"\btetik"),
    ("İngilizce rol / proje, ilk okuma (Ö-10)", r"cosmolog|\blens\b|first\s+reading|ilk\s+okuma"),
    ("karar / kuyruk no", r"\bmd\.\s*\d|\bq-\d"),
    ("depo yolu", r"notlar/|tablolar/|ciktilar/|betikler/|veri/|\.claude"),
    ("sıklık sözcüğü", r"s[ıi]kl[ıi]k|frekans|ge[c][ıi]s\s+say"),
    ("sayı sözcüğü", r"\b(otuz|kirk|elli|altmis|yetmis|seksen|doksan|yuz|yedi\w*|thirty|seven\w*)\b"),
]
ROMA = re.compile(r"\b[IVXLCDM]{2,}\b|\b(?i:xxxvii)\b")  # büyük harf Roma; küçük harfte yalnız xxxvii (Türkçe "dil", "mi" yanlış alarm vermesin)
IZINLI_RAKAMLI = re.compile(r"\bA[1-4]\b")
PAKET_ANAHTARLAR = {"sinif_olcutu", "lemmalar"}


def sade_latin(metin):
    """NFKC (tam genişlik → ASCII), sonra NFD + birleşik işaretlerin sökülmesi (â, \u0101, NFD yazım → a), küçük harf; ç ş ğ → c s g."""
    s = unicodedata.normalize("NFKC", metin)
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
    return s.lower()


def arap_sade(metin):
    return HAREKE.sub("", NFC(metin).replace("\u0670", "\u0627")).replace("\u0671", "\u0627")


def kozmolog_yasak_listesi():
    """KZ2 A bölümündeki (## A. … ## B.) bütün Arapça sözcükler, harekesiz (örnek lemmalar, eşlikçi fiiller, sınır vakaları, liste dışı)."""
    metin = open(KOZMOLOG_KART, encoding="utf-8").read()
    bas, son = metin.find("## A."), metin.find("## B.")
    if bas < 0 or son < 0:
        sys.exit("kozmolog kartında KZ2 A bölümü bulunamadı")
    return sorted({arap_sade(w) for w in ARAP_SOZCUK.findall(metin[bas:son]) if len(arap_sade(w)) >= 2})


def metin_tara(ad, metin, arapca_yasak):
    bulgu = []
    sade = sade_latin(metin)
    for isim, desen in YASAK_LATIN:
        for m in re.finditer(desen, sade, re.I):
            bulgu.append(f"{ad}: {isim}: …{sade[max(0, m.start() - 20):m.end() + 20]!r}…")
    for m in ROMA.finditer(unicodedata.normalize("NFKC", metin)):
        if not IZINLI_RAKAMLI.fullmatch(m.group()):
            bulgu.append(f"{ad}: Roma rakamı {m.group()!r}")
    if SAFFAT_AR in arap_sade(metin):
        bulgu.append(f"{ad}: sûre adı (Arapça)")
    kalan = IZINLI_RAKAMLI.sub("", metin)
    for c in kalan:
        if unicodedata.category(c) in ("Nd", "No", "Nl"):
            bulgu.append(f"{ad}: rakam / sayı karakteri {c!r} (yalnız A1–A4 izinli)")
            break
    if arapca_yasak:
        m = ARAP_HARF.search(metin)
        if m:
            bulgu.append(f"{ad}: Arapça harf (ölçüt ve talimatta hiç olmaz): …{metin[max(0, m.start() - 15):m.end() + 15]!r}…")
        yasak = kozmolog_yasak_listesi()
        sozcukler = {arap_sade(w) for w in ARAP_SOZCUK.findall(metin)}
        kesisim = sorted(sozcukler & set(yasak))
        if kesisim:
            bulgu.append(f"{ad}: KZ2 A sözcüğü {len(kesisim)}")
    return bulgu


class _YinelenenAnahtar(ValueError):
    pass


def _yinelenen_yasak(ciftler):
    d = {}
    for k, v in ciftler:
        if k in d:
            raise _YinelenenAnahtar(repr(k))
        d[k] = v
    return d


# Ö-12: ölçüt ve talimat için izinli karakter kümesi (ASCII yazdırılabilir + satır sonu + Türkçe harfler + sayılı noktalama).
IZINLI_KARAKTER = set(chr(c) for c in range(0x20, 0x7F)) | set("\n") | set("çÇğĞıİöÖşŞüÜâÂîÎûÛ") | set("\u2014\u2013\u2019\u2026")
# Ö-12: harf aralıklı yazım için yalnız harfler bitiştirilerek aranan gövdeler (temiz dosyalarda yanlış alarm vermediği sınandı)
BITISIK_YASAK = ["saffat", "mercek", "okuma2", "okumaiki", "kozmolog", "cosmolog", "surah", "kuyruk", "kararlar", "claudekuran"]


def karakter_tara(ad, metin):
    bulgu = []
    yabanci = sorted({c for c in metin if c not in IZINLI_KARAKTER})
    if yabanci:
        bulgu.append(f"{ad}: izinli küme dışı karakter {[f'U+{ord(c):04X}' for c in yabanci][:8]} (Ö-12)")
    bitisik = re.sub(r"[^a-z0-9ıı]", "", sade_latin(metin))
    for g in BITISIK_YASAK:
        if g in bitisik:
            bulgu.append(f"{ad}: bitişik taramada yasak gövde {g!r} (Ö-12)")
    return bulgu


_EVREN_ONBELLEK = {}


def beklenen_evren():
    """Z-5: manifest seçenekleriyle evren(...) — gönderilen liste bununla birebir aynı olmalı."""
    m = json.load(open(MANIFEST, encoding="utf-8"))["secenekler"]
    anahtar = (m["morph_katman"], m["evren"])
    if anahtar not in _EVREN_ONBELLEK:
        _EVREN_ONBELLEK[anahtar] = evren(*anahtar)
    return _EVREN_ONBELLEK[anahtar]


def denetle(paket_dizin=PAKET_DIZIN, talimat=TALIMAT):
    bulgu = []
    dosyalar = sorted(os.listdir(paket_dizin)) if os.path.isdir(paket_dizin) else []
    if dosyalar != ["paket.json"]:
        bulgu.append(f"izin listesi: paket dizininde yalnız paket.json olmalı, bulunan: {dosyalar}")
    yol = os.path.join(paket_dizin, "paket.json")
    if os.path.exists(yol):
        ham = open(yol, encoding="utf-8").read()
        # Z-3: gönderilen ham metnin kendisi de taranır (Arapça harf yasağı dışında: lemma dizgeleri Arapçadır)
        bulgu += metin_tara("paket.json ham metin", ham.replace("\\n", "\n"), False)
        try:
            p = json.loads(ham, object_pairs_hook=_yinelenen_yasak)
        except _YinelenenAnahtar as h:
            bulgu.append(f"paket.json: yinelenen JSON anahtarı {h} (kor_api ham metni gönderir; denetim 2 Z-3)")
            p = None
        except json.JSONDecodeError as h:
            bulgu.append(f"paket.json: JSON değil: {h}")
            p = None
        if p is not None:
            if not isinstance(p, dict) or set(p) != PAKET_ANAHTARLAR:
                bulgu.append(f"paket.json: anahtar kümesi {sorted(p) if isinstance(p, dict) else type(p)} ≠ {sorted(PAKET_ANAHTARLAR)}")
                p = p if isinstance(p, dict) else {}
            bulgu += metin_tara("paket.json anahtarlar", " ".join(p.keys()), True)
            o = p.get("sinif_olcutu")
            if not isinstance(o, str):
                bulgu.append("paket.json: sinif_olcutu dizge değil")
            else:
                bulgu += metin_tara("paket.json sinif_olcutu", o, True)
                bulgu += karakter_tara("paket.json sinif_olcutu", o)
            l = p.get("lemmalar")
            if not isinstance(l, list) or not all(isinstance(x, str) for x in l):
                bulgu.append("paket.json: lemmalar dizge listesi değil (sayı / nesne yasak)")
            else:
                env = envanter_anahtarlari()
                if len(set(l)) != len(l):
                    bulgu.append("paket.json: yinelenen lemma")
                if l != sorted(l):
                    bulgu.append("paket.json: lemmalar alfabetik (NFC kod noktası) değil")
                nfc_disi = [x for x in l if NFC(x) != x]
                if nfc_disi:
                    bulgu.append(f"paket.json: NFC dışı lemma {len(nfc_disi)}")
                env_disi = [x for x in l if x not in env]
                if env_disi:
                    bulgu.append(f"paket.json: envanterde olmayan dizge {len(env_disi)}")
                arap_disi = [x for x in l if any(not (ARAP_HARF.match(c)) for c in x)]
                if arap_disi:
                    bulgu.append(f"paket.json: Arapça olmayan karakterli lemma {len(arap_disi)}")
                bek = beklenen_evren()
                if l != bek:
                    eksik, fazla = len(set(bek) - set(l)), len(set(l) - set(bek))
                    bulgu.append(f"paket.json: lemma listesi manifest seçenekleriyle üretilen evrenle aynı değil: eksik {eksik}, fazla {fazla} (Z-5)")
                if SAFFAT_AR in {arap_sade(x) for x in l}:
                    bulgu.append("paket.json: sûre adı (Arapça) lemma listesinde")
    else:
        bulgu.append("paket.json yok")
    if os.path.exists(talimat):
        tm = open(talimat, encoding="utf-8").read()
        bulgu += metin_tara(os.path.basename(talimat), tm, True)
        bulgu += karakter_tara(os.path.basename(talimat), tm)
    else:
        bulgu.append("talimat yok")
    return bulgu


def denetim(a):
    b = denetle()
    for x in b:
        print("SIZINTI/İHLAL:", x)
    print(f"denetim: {'TEMİZ' if not b else 'İHLAL'} ({len(b)} bulgu)")
    sys.exit(0 if not b else 1)


def kz2_lemmalari():
    """KZ2 A satırları A1–A4'teki lemmalar (parantez içi atılır), NFC — yalnız Z-5 enjeksiyonu için."""
    out = []
    for satir in open(KOZMOLOG_KART, encoding="utf-8").read().splitlines():
        m = re.match(r"^- \*\*A[1-4][^*]*\*\*\s*(.+)$", satir.strip())
        if m:
            out += [NFC(x.strip()) for x in re.split(r"[\u060c,]", re.sub(r"\([^)]*\)", "", m.group(1))) if x.strip()]
    return out


def kz2_ornekleri():
    """Enjeksiyon için KZ2 A'dan çalışma anında alınır (kaynakta Arapça dizge yok): A1 satırının ilk lemması ve A2 satırındaki parantez."""
    metin = open(KOZMOLOG_KART, encoding="utf-8").read()
    a1 = re.search(r"^- \*\*A1[^*]*\*\*\s*([^\u060c,\n]+)", metin, re.M).group(1).strip()
    sinir = re.search(r"^- \*\*A2[^*]*\*\*.*?(\([^)]*\))", metin, re.M).group(1)
    fiil = re.search(r"^- \*\*Eşlikçi[^*]*\*\*\s*([^\u060c,\n]+)", metin, re.M).group(1).strip()
    return a1, sinir, fiil


def enjeksiyonlar(p):
    a1, sinir, fiil = kz2_ornekleri()
    yabanci_arap = p["lemmalar"][len(p["lemmalar"]) // 2]   # KZ2 A dışı herhangi bir paket lemması
    return [  # (tür, hedef, eklenen metin)
        ("adres s:a", "talimat", "Bkz. 51:47."),
        ("adres s:a:k", "olcut", " 14:46:5"),
        ("Arapça rakamlı adres", "talimat", " \u0663\u0667:\u0661 "),
        ("sûre no", "olcut", " (37)"),
        ("tam genişlik rakam", "talimat", " \uff13\uff17"),
        ("Roma rakamı", "talimat", " XXXVII"),
        ("sayı yazıyla", "olcut", " otuz yedinci"),
        ("Türkçe sûre adı", "talimat", " Sâffât sûresi"),
        ("Türkçe sûre adı NFD", "talimat", " " + unicodedata.normalize("NFD", "Sâffât")),
        ("makronlu sûre adı", "talimat", " Saff\u0101t"),
        ("Türkçe sûre adı düz", "talimat", " Saffat"),
        ("surah", "talimat", " the surah"),
        ("sûresi (çekimli, Z-4)", "talimat", " Rangers sûresi"),
        ("sûrenin (çekimli, Z-4)", "olcut", " Liste bu sûrenin kelimeleridir."),
        ("İngilizce rol adı (Ö-10)", "talimat", " the cosmologist's list"),
        ("sura", "olcut", " this sura"),
        ("verse", "talimat", " each verse"),
        ("Arapça sûre adı", "olcut", " \u0633\u0648\u0631\u0629 \u0627\u0644\u0635\u0651\u0627\u0641\u0651\u0627\u062a"),
        ("Arapça sûre adı harekeli", "talimat",
         " \u0671\u0644\u0635\u0651\u064e\u0670\u0653\u0641\u0651\u064e\u0670\u062a\u0650"),
        ("Mercek", "talimat", " Mercek okuması"),
        ("Okuma 2", "olcut", " Okuma 2 için"),
        ("okuma2", "talimat", " okuma2"),
        ("okuma-iki", "talimat", " okuma-iki"),
        ("pilot", "talimat", " pilot bölüm"),
        ("proje adı", "talimat", " claude_kuran_okuma"),
        ("depo yolu", "talimat", " notlar/KUYRUK_okuma2.md"),
        ("karar no", "olcut", " (md. 98b)"),
        ("kuyruk no", "talimat", " Q-26"),
        ("rol adı", "talimat", " kozmolog listesi"),
        ("proje terimi 'tetik'", "olcut", " Kök tetiklemez."),
        ("kozmolog lemması ölçütte (Z-2)", "olcut", " örnek: " + a1),
        ("KZ2 A sınır vakası (Z-2)", "olcut", " " + sinir),
        ("KZ2 A eşlikçi fiil talimatta (Z-2)", "talimat", " " + fiil),
        ("Arapça harf talimatta (Z-2)", "talimat", " " + yabanci_arap),
        ("sıklık sayısı (alan)", "paket_alan", None),
        ("sıklık sayısı (lemma yanında)", "lemma_sayi", None),
        ("ek dosya", "ek_dosya", None),
        ("yinelenen JSON anahtarı (Z-3)", "yinelenen_anahtar", None),
        ("yinelenen JSON anahtarı, zararsız değer (Z-3, yalnız kanca)", "yinelenen_anahtar_temiz", None),
        ("envanter dışı dizge", "lemma_ek", None),
        ("NFD lemma", "lemma_nfd", None),
        ("lemmalar = yalnız kozmolog listesi (Z-5)", "yalniz_kozmolog", None),
        ("lemmalar = kozmolog + 4 başka (Z-5)", "kozmolog_arti4", None),
        ("lemma çıkarılmış (Z-5)", "lemma_cikar", None),
        ("sıfır genişlik boşluk (Ö-12)", "talimat", " Saf\u200bfat"),
        ("Kiril homoglif (Ö-12)", "olcut", " m\u0435rcek"),
        ("Kiril S (Ö-12)", "talimat", " \u0405affat"),
        ("harf aralıklı (Ö-12)", "talimat", " S a f f a t"),
        ("harf aralıklı rol (Ö-12)", "olcut", " k o z m o l o g"),
    ]


def denetim_sinama(a):
    if not os.path.exists(PAKET):
        sys.exit("önce paket üretilmeli")
    temiz = denetle()
    sonuc = {"temiz_pakette_bulgu": temiz, "turler": []}
    p0 = json.load(open(PAKET, encoding="utf-8"))
    liste = enjeksiyonlar(p0)
    for tur, hedef, ek in liste:
        with tempfile.TemporaryDirectory() as t:
            pd = os.path.join(t, "paket"); os.makedirs(pd)
            p = json.load(open(PAKET, encoding="utf-8"))
            tal = open(TALIMAT, encoding="utf-8").read()
            if hedef == "talimat":
                tal += ek
            elif hedef == "olcut":
                p["sinif_olcutu"] += ek
            elif hedef == "paket_alan":
                p["siklik"] = {p["lemmalar"][0]: 12}
            elif hedef == "lemma_sayi":
                p["lemmalar"][0] = p["lemmalar"][0] + " 12"
            elif hedef == "ek_dosya":
                open(os.path.join(pd, "notlar.txt"), "w", encoding="utf-8").write("x")
            elif hedef == "lemma_ek":
                p["lemmalar"].append("\u0632" * 4)
            elif hedef in ("yalniz_kozmolog", "kozmolog_arti4"):
                koz = kz2_lemmalari()
                p["lemmalar"] = sorted(set(koz) | (set([x for x in p["lemmalar"] if x not in koz][:4]) if hedef == "kozmolog_arti4" else set()))
            elif hedef == "lemma_cikar":
                del p["lemmalar"][len(p["lemmalar"]) // 3]
            elif hedef == "lemma_nfd":
                p["lemmalar"][0] = unicodedata.normalize("NFD", p["lemmalar"][0]) + "\u0651\u064e"
            metin = json.dumps(p, ensure_ascii=False, indent=1)
            if hedef == "yinelenen_anahtar":   # json.loads sonuncuyu tutar; ilk (sızdıran) anahtar yalnız ham metinde görünür
                metin = "{\n \"sinif_olcutu\": \"Saffat 37:1 kozmolog listesi\"," + metin[1:]
            elif hedef == "yinelenen_anahtar_temiz":
                metin = "{\n \"sinif_olcutu\": \"x\"," + metin[1:]
            open(os.path.join(pd, "paket.json"), "w", encoding="utf-8").write(metin)
            ty = os.path.join(t, "talimat.md"); open(ty, "w", encoding="utf-8").write(tal)
            b = denetle(pd, ty)
            sonuc["turler"].append({"tur": tur, "yakalandi": bool(b), "bulgu": b[:2]})
    kacan = [x["tur"] for x in sonuc["turler"] if not x["yakalandi"]]
    sonuc["kacan"] = kacan
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))
    ok = not kacan and not temiz
    print(f"enjeksiyon sınaması: {len(liste) - len(kacan)}/{len(liste)} yakalandı; temiz pakette bulgu {len(temiz)} → {'GEÇER' if ok else 'KALIR'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    if os.environ.get("PYTHONHASHSEED") != "0":
        sys.exit("PYTHONHASHSEED=0 ile çalıştırın (CLAUDE.md teknik dersler).")
    ap = argparse.ArgumentParser()
    ap.add_argument("--evren", choices=["genis", "dar", "ozel_ad_haric"], default="genis",
                    help="genis: envanterdeki bütün ad (N) lemmaları (varsayılan) · dar: bütün N segmentleri PN / ADJ / sıfat-fiil olanlar çıkar · ozel_ad_haric: yalnız PN-yalnız lemmalar çıkar")
    ap.add_argument("--morph-katman", choices=["ham", "duzeltilmis"], default="ham")
    ap.add_argument("--olcut", choices=["a", "b"], default="a", help="a: KZ2 A ölçütü + md. 98b sınıf adları · b: + ışık / atmosfer dışlama cümlesi")
    ap.add_argument("--denetim", action="store_true")
    ap.add_argument("--denetim-sinama", action="store_true")
    a = ap.parse_args()
    if a.denetim:
        denetim(a)
    elif a.denetim_sinama:
        denetim_sinama(a)
    else:
        uret(a)
