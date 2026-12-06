"""T2 triyaj turu girdisi (md. 56b; protokol notlar/T2_TRIYAJ_PROTOKOL.md §1).

Kullanım (depo kökünden): python3 betikler/t2_triyaj_girdi.py
Çıktı: tablolar/t2_tur/kaynak/parti_01..20.json, manifest.json. Deterministik (numara sırası).
"""
import hashlib
import json
import os

KAYNAK = "bulgular/aday_bulgular.json"
CIKTI = "tablolar/t2_tur/kaynak"
N_PARTI = 20
T3 = {1039, 1040, 1041, 1042}
T4 = {1025, 1027, 1032}

ham = open(KAYNAK, "rb").read()
a = json.loads(ham)
kayit = [(g, r) for g, v in a.items() if isinstance(v, list) for r in v if isinstance(r, dict) and "no" in r]
assert len(kayit) == 1034 and len({r["no"] for _, r in kayit}) == 1034

dis = {"KAPALI": [], "KAPATILAMAZ": [], "T3": [], "T4": []}
giren = []
for g, r in kayit:
    d = str(r.get("durum", ""))
    if d == "KAPALI":
        dis["KAPALI"].append(r["no"])
    elif "KAPATILAMAZ" in d:
        dis["KAPATILAMAZ"].append(r["no"])
    elif r["no"] in T3:
        dis["T3"].append(r["no"])
    elif r["no"] in T4:
        dis["T4"].append(r["no"])
    else:
        giren.append(dict(r, _grup=g))
assert [len(v) for v in dis.values()] == [90, 60, 4, 3], {k: len(v) for k, v in dis.items()}
assert len(giren) == 877
giren.sort(key=lambda r: r["no"])

os.makedirs(CIKTI, exist_ok=True)
sinir = [round(i * len(giren) / N_PARTI) for i in range(N_PARTI + 1)]
partiler = []
for i in range(N_PARTI):
    p = giren[sinir[i]:sinir[i + 1]]
    ad = f"parti_{i + 1:02d}.json"
    open(os.path.join(CIKTI, ad), "w", encoding="utf-8").write(json.dumps(p, ensure_ascii=False, indent=1))
    partiler.append({"dosya": ad, "n": len(p), "no_ilk": p[0]["no"], "no_son": p[-1]["no"]})

manifest = {
    "karar": "KARARLAR md. 56b", "protokol": "notlar/T2_TRIYAJ_PROTOKOL.md",
    "kaynak": KAYNAK, "kaynak_sha256": hashlib.sha256(ham).hexdigest(),
    "numarali": 1034, "triyaja_giren": len(giren),
    "disarida": {k: {"n": len(v), "no": sorted(v)} for k, v in dis.items()},
    "partiler": partiler,
}
open(os.path.join(CIKTI, "manifest.json"), "w", encoding="utf-8").write(json.dumps(manifest, ensure_ascii=False, indent=1))
print(len(giren), [p["n"] for p in partiler])
