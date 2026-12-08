"""Güç karşılaştırması: varsayılan T3 (d>=1) ile D_MIN=12 / 21 varyantı. YALNIZ SENTETİK."""
import sys, os, json, time, math, importlib.util
import numpy as np
sp = importlib.util.spec_from_file_location("mt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "mt_sentetik.py")); mt = importlib.util.module_from_spec(sp); sp.loader.exec_module(mt)
a3, T14, SP = mt.a3, mt.T14, mt.SP

def d3_tam(R, r):
    dil = mt.D3(mt.rng(3, 0)); out = []
    for i in range(R):
        ws, top = [], 0
        while top < T14.N_HARF:
            w = dil.kelime(r); ws.append(w); top += len(w)
        L = np.concatenate(ws)[:T14.N_HARF]; wl = np.array([len(w) for w in ws], np.int32)
        wl[-1] -= top - T14.N_HARF; wl = wl[wl > 0]
        out.append((L.astype(np.int8), wl))
    return out

dsec, sema, rho, R, B = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
t0 = time.time()
metin = d3_tam(R, mt.rng(6, 1)) if dsec == "D3" else (T14.D1() if dsec == "D1" else T14.D2()).uret(R, mt.rng(7, 1 if dsec == "D1" else 2))
res = []
for i, (L, wl) in enumerate(metin):
    Lg, wg = T14.gom(L, wl, sema, rho, mt.rng(8, i + 1))
    bl = a3.sentetik_boylar(len(Lg), 114, 101, mt.rng(9, i + 1))
    ak = [a for a in a3.kes(Lg, wg, bl) if (a != SP).sum() >= 101]
    o = mt.test(ak, B, (11, len(dsec), i + 1)); res.append(o)
    print(i, o["r"], o["ek"]["dmin12"]["r"], o["ek"]["dmin21"]["r"], round(time.time() - t0), flush=True)
oz = {"dil": dsec, "sema": sema, "oran": rho, "R": R, "B": B,
      "guc_d1": float(np.mean([o["p"] <= 0.05 for o in res])),
      "guc_dmin12": float(np.mean([o["ek"]["dmin12"]["p"] <= 0.05 for o in res])),
      "guc_dmin21": float(np.mean([o["ek"]["dmin21"]["p"] <= 0.05 for o in res])),
      "P_argmax": [o["P_argmax"] for o in res], "sure_sn": round(time.time() - t0)}
json.dump({**oz, "ayrinti": res}, open(os.path.dirname(os.path.abspath(__file__)) + f"/guc_{dsec}_{sema}_{rho}.json", "w"), indent=0)
print(json.dumps(oz))
