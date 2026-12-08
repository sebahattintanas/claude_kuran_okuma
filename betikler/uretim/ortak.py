"""Üretici betiklerin ortak altyapısı (Okuma 2 Evre 0-B; KARARLAR md. 83, 84, 85). SALT OKUR: `veri/` ve `tablolar/` yazılmaz.

- Girdi: `veri/kuran_veri.json` (değişmez). md. 83 metni yalnız `betikler/metin_taban.py` üzerinden okunur (`metin_taban()`).
- Karşılaştırma bayt düzeyindedir: her değer `jkod()` ile kanonik JSON metnine (ensure_ascii=False, sort_keys=True) çevrilir,
  kayıtlı değerin JSON metniyle karşılaştırılır. Ayrıca her alanın "izdüşüm SHA'sı" hesaplanır: adres sırasıyla
  "adres\\t" + jkod(değer) + "\\n" birleşiminin UTF-8 SHA256'sı. Kayıtlı ve üretilmiş izdüşüm SHA'ları eşitse alan bayt bayt aynıdır.
- Unicode normalleştirmesi uygulanmaz (md. 83 kural tanımı: ham kod noktası). Elle yazılan Arapça sabitler kod noktasıyla kurulur ve
  `nfc_sabit()` ile NFC'ye eşit oldukları doğrulanır.
- Çıktı dizini: ortam değişkeni `URETIM_CIKTI`; yoksa depo dışı geçici dizin (`tempfile.gettempdir()/kuran_uretim_cikti`).
- KÖRLÜK (md. 85): betikler Kur'an metni üzerinde yalnız eşitlik sayısı, adres ve SHA basar / yazar. Ortalama, ortanca, sıklık dağılımı,
  en-çok-geçen, entropi, n-gram ya da başka istatistik hesaplanmaz, basılmaz. Üretilmiş alan değerleri dosyaya yazılır (üreticinin çıktısı),
  konsola basılmaz.
korpus_dilbilimci, 2026-12-08. Etiket: Evre 0 altyapısı; bulgu değil.
"""
import hashlib, importlib.util, json, os, sys, tempfile, unicodedata

sys.dont_write_bytecode = True
K = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/../..")
VERI = f"{K}/veri/kuran_veri.json"
METIN_TABAN = f"{K}/betikler/metin_taban.py"
STD = "standart_arapca"

_ON = {}


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def sha_dosya(p):
    return sha_b(open(p, "rb").read())


def nfc_sabit(s):
    if unicodedata.normalize("NFC", s) != s:
        raise ValueError("elle kurulan sabit NFC değil: " + " ".join("U+%04X" % ord(c) for c in s))
    return s


def kp(*kodlar):
    """Kod noktalarından dizgi (Arapça sabitler elle yazılmaz)."""
    return nfc_sabit("".join(chr(k) for k in kodlar))


def veri():
    if "v" not in _ON:
        _ON["v"] = json.load(open(VERI, encoding="utf-8"))
    return _ON["v"]


def ayetler():
    """[(sure, ayet, kayıt), ...] mushaf sırasıyla (6236)."""
    return [(s["no"], a["no"], a) for s in veri()["sureler"] for a in s["ayetler"]]


def adres(s, a):
    return f"{s}:{a}"


def std_adresler():
    return {adres(s, n) for s, n, a in ayetler() if a.get("deger_kaynagi") == STD}


def jkod(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True)


def izdusum_sha(sirali):
    """sirali: [(adres, değer), ...]"""
    return sha_b("".join(f"{k}\t{jkod(v)}\n" for k, v in sirali).encode("utf-8"))


def karsilastir(alan, uretilen, kayitli, std=None):
    """uretilen, kayitli: [(adres, değer), ...] aynı sırada. Yalnız eşitlik sayısı ve adres döner."""
    if [k for k, _ in uretilen] != [k for k, _ in kayitli]:
        raise RuntimeError(f"{alan}: adres dizileri uyuşmuyor")
    fark = [k for (k, u), (_, v) in zip(uretilen, kayitli) if jkod(u) != jkod(v)]
    std = std or set()
    return {
        "alan": alan,
        "toplam": len(uretilen),
        "esit": len(uretilen) - len(fark),
        "fark_adres": fark,
        "fark_std_arapca": [k for k in fark if k in std],
        "fark_std_disi": [k for k in fark if k not in std],
        "sha_kayitli": izdusum_sha(kayitli),
        "sha_uretilen": izdusum_sha(uretilen),
    }


def cikti_dizini():
    d = os.environ.get("URETIM_CIKTI") or os.path.join(tempfile.gettempdir(), "kuran_uretim_cikti")
    d = os.path.abspath(d)
    if d == K or d.startswith(K + os.sep):
        raise RuntimeError("çıktı dizini depo içinde olamaz: " + d)
    os.makedirs(d, exist_ok=True)
    return d


def yaz_json(ad, nesne):
    p = os.path.join(cikti_dizini(), ad)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(nesne, ensure_ascii=False, indent=1) + "\n")
    return p


def metin_taban():
    """md. 83 metni: betikler/metin_taban.py (değiştirilmez; yalnız içe aktarılır)."""
    if "mt" not in _ON:
        sp = importlib.util.spec_from_file_location("metin_taban", METIN_TABAN)
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        _ON["mt"] = m
    return _ON["mt"]


def kisa(k):
    """Konsol için karşılaştırma satırı: yalnız eşitlik sayısı + fark adresleri."""
    s = f"{k['alan']:<15} {k['esit']:>5} / {k['toplam']:<5} fark {len(k['fark_adres'])}"
    if k["fark_adres"]:
        s += f" (std_arapca {len(k['fark_std_arapca'])}, öteki {len(k['fark_std_disi'])}): " + " ".join(k["fark_adres"])
    s += "  [izdüşüm SHA " + ("EŞİT" if k["sha_kayitli"] == k["sha_uretilen"] else "FARKLI") + "]"
    return s
