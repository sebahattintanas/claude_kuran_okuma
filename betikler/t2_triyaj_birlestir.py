"""T2 triyaj: kodlayıcı uyumu ve birleşim (md. 56b-c; protokol notlar/T2_TRIYAJ_PROTOKOL.md §3).

  python3 betikler/t2_triyaj_birlestir.py hazirla   # κ + uyum ajanı girdileri
  python3 betikler/t2_triyaj_birlestir.py birlestir # uyum kararlarıyla tablolar/t2_triyaj.json

Kodlayıcı çıktıları: KOK/A/parti_XX.json, KOK/B/parti_XX.json; uyum çıktıları KOK/U/uyum_XX.json.
Aynalar tablolar/t2_tur/{A,B,U}/ altına kopyalanır.
"""
import collections
import glob
import json
import os
import shutil
import sys

KOK = os.environ.get("T2_KOK", "/home/claude/t2_out")
KAYNAK = "tablolar/t2_tur/kaynak"
AYNA = "tablolar/t2_tur"
SINIF = ("K", "M", "Y")
N_UYUM = 20


def oku():
    src = {}
    for f in sorted(glob.glob(f"{KAYNAK}/parti_*.json")):
        src[os.path.basename(f)[:-5]] = {r["no"]: r for r in json.load(open(f, encoding="utf-8"))}
    kod = {}
    for k in ("A", "B"):
        for p, kayit in src.items():
            d = json.load(open(f"{KOK}/{k}/{p}.json", encoding="utf-8"))
            assert d["parti"] == p and d["kodlayici"] == k, (k, p)
            ks = {x["no"]: x for x in d["kararlar"]}
            assert len(ks) == len(d["kararlar"]) == len(kayit) and set(ks) == set(kayit), (k, p)
            assert all(x["sinif"] in SINIF for x in ks.values()), (k, p)
            kod[(k, p)] = ks
    return src, kod


def kappa(cift):
    n = len(cift)
    po = sum(a == b for a, b in cift) / n
    ma, mb = collections.Counter(a for a, _ in cift), collections.Counter(b for _, b in cift)
    pe = sum(ma[s] * mb[s] for s in SINIF) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else 1.0, po


def hazirla():
    src, kod = oku()
    cift, parti_k, is_ = [], {}, []
    for p, kayit in src.items():
        pc = []
        for no in sorted(kayit):
            a, b = kod[("A", p)][no], kod[("B", p)][no]
            pc.append((a["sinif"], b["sinif"]))
            if a["sinif"] != b["sinif"] or a["sinif"] == "M":
                is_.append({"no": no, "parti": p, "tur": "ayrisma" if a["sinif"] != b["sinif"] else "M_M",
                            "aday_kaydi": kayit[no], "kodlama_1": a, "kodlama_2": b})
        parti_k[p] = kappa(pc)
        cift += pc
    k, po = kappa(cift)
    mat = collections.Counter(cift)
    ozet = {
        "n": len(cift), "kappa": round(k, 4), "yuzde_uyum": round(po, 4),
        "matris_A_B": {f"{a}-{b}": mat[(a, b)] for a in SINIF for b in SINIF},
        "marjinal_A": dict(collections.Counter(a for a, _ in cift)),
        "marjinal_B": dict(collections.Counter(b for _, b in cift)),
        "parti_kappa": {p: round(v[0], 3) for p, v in parti_k.items()},
        "uyum_isi": {"ayrisma": sum(x["tur"] == "ayrisma" for x in is_), "M_M": sum(x["tur"] == "M_M" for x in is_)},
    }
    os.makedirs(f"{KOK}/U_girdi", exist_ok=True)
    sinir = [round(i * len(is_) / N_UYUM) for i in range(N_UYUM + 1)]
    for i in range(N_UYUM):
        json.dump(is_[sinir[i]:sinir[i + 1]], open(f"{KOK}/U_girdi/uyum_{i + 1:02d}.json", "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
    json.dump(ozet, open(f"{KOK}/uyum_ozet.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(ozet, ensure_ascii=False, indent=1))


def birlestir():
    src, kod = oku()
    uy = {}
    for f in sorted(glob.glob(f"{KOK}/U/uyum_*.json")):
        for x in json.load(open(f, encoding="utf-8"))["kararlar"]:
            assert x["no"] not in uy, x["no"]
            uy[x["no"]] = x
    ozet = json.load(open(f"{KOK}/uyum_ozet.json", encoding="utf-8"))
    tablo, ortusme = [], collections.Counter()
    for p, kayit in src.items():
        for no in sorted(kayit):
            a, b = kod[("A", p)][no], kod[("B", p)][no]
            gir = {"no": no, "parti": p, "A": a, "B": b}
            if a["sinif"] != b["sinif"] or a["sinif"] == "M":
                u = uy[no]
                assert u["sinif"] in SINIF
                gir.update(sinif=u["sinif"], karar_kaynagi="uyum", uyum=u)
                if a["sinif"] == b["sinif"] == "M":
                    ortusme[u["taslak_ortusme"]] += 1
            else:
                gir.update(sinif=a["sinif"], karar_kaynagi="A=B")
            tablo.append(gir)
    assert len(tablo) == len(uy) + sum(1 for g in tablo if g["karar_kaynagi"] == "A=B") == 877
    son = collections.Counter(g["sinif"] for g in tablo)
    sonuc = {"karar": "KARARLAR md. 56", "protokol": "notlar/T2_TRIYAJ_PROTOKOL.md", "uyum_ozet": ozet,
             "M_M_taslak_ortusme": dict(ortusme), "son_sinif": dict(son), "kararlar": tablo}
    json.dump(sonuc, open("tablolar/t2_triyaj.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k in ("A", "B", "U"):
        os.makedirs(f"{AYNA}/{k}", exist_ok=True)
        for f in glob.glob(f"{KOK}/{k}/*.json"):
            shutil.copy(f, f"{AYNA}/{k}/")
    shutil.copy(f"{KOK}/uyum_ozet.json", f"{AYNA}/uyum_ozet.json")
    print(dict(son), dict(ortusme))


{"hazirla": hazirla, "birlestir": birlestir}[sys.argv[1]]()
