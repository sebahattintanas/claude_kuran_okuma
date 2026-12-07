"""Metin tabanı yükleyicisi — düzeltilmiş `ar_saf` (KARARLAR md. 83, 83a, 83b). SALT OKUR.

Girdi: `veri/kuran_veri.json` (değişmez) + `tablolar/metin_duzeltme.json` (üst katman). Hiçbir dosya yazmaz.
- `metin(sure, ayet, kol="ana")`     → düzeltilmiş ayet metni (dizgi).
- `tum_ayetler(kol="ana")`           → [(sure, ayet, metin), ...] mushaf sırasıyla, 6236 öğe.
- `birlesik_sha(kol)`                → her ayet için "s:a\\t" + metin + "\\n" birleşiminin SHA256'sı (UTF-8).
- `akis_sha(kol, kip)`               → Aile 3 akış SHA'sı (md. 79a biçimi), donmuş `aile3_taban` işlevleriyle.
Kollar: "ana" (md. 83 kural 1 + md. 83a dişsiz 12:39 / 12:41) · "disli" (md. 83 kural 1 + eski dişli 12:39 / 12:41; duyarlılık kolu).
Ham kol (düzeltmesiz `ar_saf`) bu modülde yok: donmuş `aile3_taban.kuran_akis()` onu verir (md. 79 ham kolu).

`--denetim`: yalnız EVET / HAYIR ve yer sayıları yazar. Sıklık, entropi, n-gram ya da başka istatistik HESAPLANMAZ (körlük kuralı).
  Tanzil 1.1 dosyası (depo dışı tanık) yolu: ortam değişkeni TANZIL_UTHMANI, yoksa /home/claude/dis_kaynak/tanzil/quran-uthmani.txt.
Çalıştırma: PYTHONHASHSEED=0 python3 -B betikler/metin_taban.py --denetim
metin_tarihci, 2026-12-07. Etiket: Evre 0 altyapısı; bulgu değil.
"""
import hashlib, importlib.util, json, os, sys

sys.dont_write_bytecode = True
K = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
VERI = f"{K}/veri/kuran_veri.json"
DUZ = f"{K}/tablolar/metin_duzeltme.json"
DONUSUM = f"{K}/tablolar/aile3_donusum.json"
PARMAK2 = f"{K}/tablolar/aile3_parmak_2.json"
TANZIL = os.environ.get("TANZIL_UTHMANI", "/home/claude/dis_kaynak/tanzil/quran-uthmani.txt")
KOLLAR = ("ana", "disli")

# Kural 1 (md. 83): kabul edilen besmele biçimleri — `ar` alanının ilk 4 U+0020 tokenı bunlardan birine TAM eşit olmalı.
BESMELE = "بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ"
BESMELE_SEDDELI = "بِّسْمِ" + BESMELE[BESMELE.index(" "):]   # بِّسْمِ … yalnız 95:1, 97:1
BESMELE_SEDDELI_SURELER = (95, 97)
KURAL1_DISI = (1, 9)        # 1:1 besmele ayettir; 9 besmelesiz
RASM2_BESMELE = "بسم الله الرحمن الرحيم"
MD83_13 = ["4:1", "5:1", "6:1", "8:1", "22:1", "35:1", "47:1", "49:1", "60:1", "63:1", "65:1", "72:1", "98:1"]
MD83B_SINIR = ["2:181", "8:6", "13:37"]   # بعدما / بعد ما — bilinen sınır, değişmez
KURAL2_AYETLER = ["12:39", "12:41"]


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def sha_dosya(p):
    return sha_b(open(p, "rb").read())


def sha_metin(t):
    return sha_b(t.encode("utf-8"))


def _veri():
    v = json.load(open(VERI, encoding="utf-8"))
    return [(s["no"], a["no"], a) for s in v["sureler"] for a in s["ayetler"]]


def _duzeltme():
    return json.load(open(DUZ, encoding="utf-8"))


_ONBELLEK = {}


def _tablo():
    if "t" not in _ONBELLEK:
        d = _duzeltme()
        if d["taban"]["sha256"] != sha_dosya(VERI):
            raise RuntimeError("veri/kuran_veri.json SHA256 metin_duzeltme.json tabanıyla uyuşmuyor")
        ayetler = _veri()
        idx = {f"{s}:{a}": x for s, a, x in ayetler}
        kayit = {}
        for r in d["kayitlar"]:
            if sha_metin(idx[r["ayet"]]["ar_saf"]) != r["eski_ar_saf_sha256"]:
                raise RuntimeError(f"{r['ayet']}: eski ar_saf SHA256 uyuşmuyor")
            if sha_metin(r["yeni_metin"]) != r["yeni_sha256"]:
                raise RuntimeError(f"{r['ayet']}: yeni metin SHA256 uyuşmuyor")
            kayit[r["ayet"]] = r
        _ONBELLEK["t"] = (ayetler, kayit)
    return _ONBELLEK["t"]


def _uygula(anahtar, a, kayit, kol):
    if kol not in KOLLAR:
        raise ValueError(kol)
    r = kayit.get(anahtar)
    if r is None:
        return a["ar_saf"]
    if kol != "ana" and kol in r.get("kollar", {}):
        return r["kollar"][kol]["metin"]
    return r["yeni_metin"]


def metin(sure, ayet, kol="ana"):
    ayetler, kayit = _tablo()
    for s, a, x in ayetler:
        if s == sure and a == ayet:
            return _uygula(f"{s}:{a}", x, kayit, kol)
    raise KeyError(f"{sure}:{ayet}")


def tum_ayetler(kol="ana"):
    ayetler, kayit = _tablo()
    return [(s, a, _uygula(f"{s}:{a}", x, kayit, kol)) for s, a, x in ayetler]


def birlesik_sha(kol="ana"):
    return sha_metin("".join(f"{s}:{a}\t{t}\n" for s, a, t in tum_ayetler(kol)))


def _aile3():
    sp = importlib.util.spec_from_file_location("aile3_taban", f"{K}/betikler/aile3_taban.py")
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m


def akis_sha(kol="ana", kip="rasm2"):
    """md. 79a biçimi: her ayet 's:a\\t' + boşlukla birleşik tokenlar + '\\n'; donmuş rasm2_tokenlar / iskelet_token."""
    t = _aile3(); satir = []
    for s, a, m in tum_ayetler(kol):
        tk = t.rasm2_tokenlar(m)
        if kip == "iskelet":
            tk = [t.iskelet_token(x) for x in tk]
        elif kip != "rasm2":
            raise ValueError(kip)
        satir.append(f"{s}:{a}\t" + " ".join(tk) + "\n")
    return sha_metin("".join(satir))


# ------------------------------------------------------------------ kuralların yeniden uygulanması (denetim için)
def kural1(sure, ayet, ar):
    """md. 83: sûre ilk ayetinde (1 ve 9 hariç) `ar` eksi ilk 4 U+0020 tokenı (besmele). Değilse None."""
    if ayet != 1 or sure in KURAL1_DISI:
        return None
    tk = ar.split(" ")
    bas = " ".join(tk[:4])
    kabul = BESMELE_SEDDELI if sure in BESMELE_SEDDELI_SURELER else BESMELE
    if len(tk) <= 4 or bas != kabul:
        raise RuntimeError(f"{sure}:1 besmele biçimi beklenenle eşit değil")
    return " ".join(tk[4:])


def _tanzil():
    T = {}
    for l in open(TANZIL, encoding="utf-8-sig"):
        l = l.rstrip("\n")
        if l and l[0].isdigit():
            s, a, m = l.split("|", 2); T[(int(s), int(a))] = m
    return T


def denetim():
    t = _aile3(); d = _duzeltme()
    ayetler, kayit = _tablo()
    ana = {f"{s}:{a}": m for s, a, m in tum_ayetler("ana")}
    disli = {f"{s}:{a}": m for s, a, m in tum_ayetler("disli")}
    ham = {f"{s}:{a}": x for s, a, x in ayetler}
    ilk = {k for k in ham if k.endswith(":1")}
    sonuc = []
    def yaz(ad, ok, ek=""):
        sonuc.append(ok); print(f"{'EVET ' if ok else 'HAYIR'} {ad}{(' — ' + ek) if ek else ''}")

    yaz("(0) veri/kuran_veri.json SHA256 = metin_duzeltme.json taban SHA256", d["taban"]["sha256"] == sha_dosya(VERI))
    # (i)
    fark_i = [k for k in ham if k not in ilk and k not in KURAL2_AYETLER and ana[k] != ham[k]["ar_saf"]]
    yaz("(i) ilk ayetler ve 12:39/41 dışında ana = ar_saf", not fark_i, f"farklı yer {len(fark_i)}")
    yaz("(i-b) 1:1 ve 9:1 ana = ar_saf = ar", all(ana[k] == ham[k]["ar_saf"] == ham[k]["ar"] for k in ("1:1", "9:1")))
    yaz("(i-c) 12:39/41 dişli kol = ar_saf (eski biçim)", all(disli[k] == ham[k]["ar_saf"] for k in KURAL2_AYETLER))
    dk = [k for k in ham if ana[k] != disli[k]]
    yaz("(i-d) ana ile dişli kol yalnız 12:39 ve 12:41'de farklı", sorted(dk) == sorted(KURAL2_AYETLER), f"farklı yer {len(dk)}")
    # (ii)
    if os.path.exists(TANZIL):
        T = _tanzil()
        def tz(k):
            s, a = map(int, k.split(":")); m = T[(s, a)]
            if a == 1 and s not in KURAL1_DISI:
                tk = m.split(" ")
                if " ".join(t.rasm2_tokenlar(" ".join(tk[:4]))) != RASM2_BESMELE:
                    raise RuntimeError(f"Tanzil {k} besmele")
                m = " ".join(tk[4:])
            return m
        r13 = all(t.rasm2_tokenlar(ana[k]) == t.rasm2_tokenlar(tz(k)) for k in MD83_13)
        yaz("(ii) 13 ilk ayette rasm2_tokenlar(ana) = rasm-2(Tanzil 1.1, besmele düşülmüş)", r13)
        hamfark = sorted((k for k in ham if t.rasm2_tokenlar(ham[k]["ar_saf"]) != t.rasm2_tokenlar(ana[k])), key=lambda k: tuple(map(int, k.split(":"))))
        yaz("(ii-b) rasm-2'si ar_saf'tan farklı ayetler tam olarak md. 83'ün 13 ilk ayeti + 12:39/41",
            sorted(hamfark) == sorted(MD83_13 + KURAL2_AYETLER), f"yer {len(hamfark)}")
        tfark = sorted((k for k in ham if t.rasm2_tokenlar(ana[k]) != t.rasm2_tokenlar(tz(k))), key=lambda k: tuple(map(int, k.split(":"))))
        yaz("(ii-c) bütün metinde rasm-2 token dizisi ana ≠ Tanzil 1.1 yalnız 2:181, 8:6, 13:37 (md. 83b)", tfark == MD83B_SINIR, f"yer {len(tfark)}: {' '.join(tfark)}")
        yaz("(ii-d) bu 3 yerde boşluksuz rasm-2 harf dizisi eşit", all("".join(t.rasm2_tokenlar(ana[k])) == "".join(t.rasm2_tokenlar(tz(k))) for k in MD83B_SINIR))
        yaz("(ii-e) Tanzil dosyası SHA256 = metin_duzeltme.json tanık SHA256", sha_dosya(TANZIL) == d["tanik"]["sha256"])
    else:
        print("ATLANDI (ii) Tanzil 1.1 dosyası yok:", TANZIL)
    # (iii)
    tablo = {v["karakter"] for v in json.load(open(DONUSUM, encoding="utf-8"))["karakter_tablosu"].values()}
    tipler = set("".join(ana.values())) | set("".join(disli.values()))
    disari = sorted(f"U+{ord(c):04X}" for c in tipler - tablo)
    yaz("(iii) tablo dışı karakter tipi 0 (donmuş aile3_donusum.json, ana + dişli)", not disari, f"tablo dışı {len(disari)} {' '.join(disari)}")
    # (iv)
    yaz("(iv) ayet sayısı 6236 (ana ve dişli)", len(ana) == 6236 and len(disli) == 6236, f"{len(ana)} / {len(disli)}")
    # (v) tablo <-> kural iki yönlü
    k1 = {}
    for k, x in ham.items():
        s, a = map(int, k.split(":"))
        y = kural1(s, a, x["ar"])
        if y is not None and y != x["ar_saf"]:
            k1[k] = y
    tk1 = {r["ayet"]: r["yeni_metin"] for r in d["kayitlar"] if r["kural"] == "K1"}
    yaz("(v) kural 1 yeniden uygulanınca K1 kayıtları birebir çıkar", k1 == tk1, f"değişen ilk ayet {len(k1)}; tabloda {len(tk1)}")
    yaz("(v-b) kural 1 değişen ilk ayetlerde yalnız ilk ayet ve 1, 9 dışı", all(k.endswith(":1") and k not in ("1:1", "9:1") for k in k1))
    k2 = [r for r in d["kayitlar"] if r["kural"] == "K2"]
    ok2 = sorted(r["ayet"] for r in k2) == sorted(KURAL2_AYETLER)
    for r in k2:
        e = ham[r["ayet"]]["ar_saf"].split(" "); y = r["yeni_metin"].split(" "); i = r["token_sira"] - 1
        ok2 = ok2 and len(e) == len(y) and e[:i] == y[:i] and e[i + 1:] == y[i + 1:] and e[i] == r["eski_token"] and y[i] == r["yeni_token"]
        ok2 = ok2 and r["kollar"]["disli"]["metin"] == ham[r["ayet"]]["ar_saf"]
    yaz("(v-c) K2 kayıtları: yalnız 1. token değişir, dişli kol = eski ar_saf", ok2)
    # (vi) parmak 2
    if os.path.exists(PARMAK2):
        p = json.load(open(PARMAK2, encoding="utf-8"))
        ok = all(akis_sha(kol, kip) == p["akis_sha"][kol][ad] for kol in KOLLAR for kip, ad in (("rasm2", "rasm2"), ("iskelet", "iskelet_konumlu")))
        yaz("(vi) aile3_parmak_2.json akış SHA'ları yeniden üretildi", ok)
        yaz("(vi-b) aile3_parmak_2.json birleşik metin SHA'ları yeniden üretildi", all(birlesik_sha(kol) == p["birlesik_metin_sha"][kol] for kol in KOLLAR))
        yaz("(vi-c) aile3_parmak_2.json dosya SHA'ları güncel (5 yol)", all(sha_dosya(f"{K}/{y}") == h for y, h in p["dosyalar"].items()), f"yol {len(p['dosyalar'])}")
    else:
        print("ATLANDI (vi) aile3_parmak_2.json yok")
    print("SONUÇ:", "GEÇER" if all(sonuc) else "KALIR", f"({sum(sonuc)} / {len(sonuc)} evet)")
    return all(sonuc)


if __name__ == "__main__":
    if "--denetim" in sys.argv:
        sys.exit(0 if denetim() else 1)
    print(__doc__)
