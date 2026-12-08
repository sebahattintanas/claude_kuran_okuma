"""`mukattaa` (ayet) ve `elm` (sûre) alanlarının üretim kuralı. Girdi: `ar_saf` (eski ham alan).

KURAL:
  - "harekesiz token": U+064B–U+0650 ve U+0652 harekelerinden hiçbirini içermeyen ve en az bir Lo harfi olan token (ritim_uret.HAREKE).
  - mukattaa (ayet) = ayetin İLK tokenı harekesizse o tokendaki Lo harf sayısı, değilse 0.
  - elm (sûre)      = sûrenin ayetlerinde (mushaf sırasıyla) harekesiz ilk tokenların Lo harflerinin birleşimi; hiç yoksa None.
    (Sûre 42'de حم (42:1) + عسق (42:2) = حمعسق.)
  Lo harf: Unicode kategorisi Lo (medd U+0653 gibi işaretler düşer: الٓمٓ → الم).
AYRIŞMA: yok (mukattaa 6236 / 6236; elm 114 / 114).
NASIL KEŞFEDİLDİ ("aranırken bulundu"): mukattaa > 0 olan ve elm'li sûrelerin 1.–2. ayetleri adres adres listelendi (ilk token, değer); kural
  harekesiz ilk token olarak yazıldı ve tüm ayetlerde sınandı. elm bir dış listeden de gelmiş olabilir; bu kural onu metinden aynen veriyor.
Çıktı: `mukattaa.json` + `deger_mukattaa.json`. Konsol: yalnız eşitlik / adres.
"""
import sys, os, unicodedata
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O
from ritim_uret import HAREKE


def _harfler(tok):
    return "".join(c for c in tok if unicodedata.category(c) == "Lo")


def harekesiz_ilk_token(metin):
    t = metin.split(" ")[0]
    if _harfler(t) and not any(c in HAREKE for c in t):
        return _harfler(t)
    return None


def mukattaa(metin):
    h = harekesiz_ilk_token(metin)
    return len(h) if h else 0


def elm(sure_kaydi):
    p = [harekesiz_ilk_token(a["ar_saf"]) for a in sure_kaydi["ayetler"]]
    p = [x for x in p if x]
    return "".join(p) if p else None


def uret():
    AY = O.ayetler(); std = O.std_adresler()
    u = [(O.adres(s, n), mukattaa(a["ar_saf"])) for s, n, a in AY]
    k = [(O.adres(s, n), a["mukattaa"]) for s, n, a in AY]
    S = O.veri()["sureler"]
    ue = [(str(s["no"]), elm(s)) for s in S]
    ke = [(str(s["no"]), s["elm"]) for s in S]
    r = {"mukattaa": O.karsilastir("mukattaa", u, k, std), "elm": O.karsilastir("elm (sûre)", ue, ke)}
    return r, {"mukattaa": dict(u), "elm": dict(ue)}


if __name__ == "__main__":
    r, d = uret()
    O.yaz_json("mukattaa.json", r)
    O.yaz_json("deger_mukattaa.json", d)
    for v in r.values():
        print(O.kisa(v))
