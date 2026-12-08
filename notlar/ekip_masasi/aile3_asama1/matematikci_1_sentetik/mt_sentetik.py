"""Matematikçi incelemesi (Aile 3 Aşama 1 sürüm 0) — YALNIZ SENTETİK. Kur'an verisi OKUNMAZ.
Koşullar: het = D2 + parça başına harf sıklığı eğimi (sûreler arası heterojenlik), havuzlu tek Markov-2 model;
          d3  = şablon (kök-kalıp) biçimbilimli yapay dil, homojen; havuzlu tek Markov-2 model;
          d2  = D2 homojen (taban).
Çıktı: tekrar başına gözlenen r (sıra), z_P vektörü, gözlenen - vekil ort. c_d (d=1..12)."""
import sys, os, json, time, math, importlib.util
import numpy as np
K = "/home/claude/claude_kuran_okuma"
sp = importlib.util.spec_from_file_location("a3", f"{K}/betikler/aile3_t3.py"); a3 = importlib.util.module_from_spec(sp); sp.loader.exec_module(a3)
T14 = a3.T14; A = T14.A; SP = T14.SP; S = A + 1
KOK = 20261208

def rng(*k): return np.random.default_rng([KOK, 777, *k])

def boylar_(r):
    b = a3.sentetik_boylar(T14.N_HARF, 114, 101, r)
    return b[b >= 101]

def zincir_uret(Pm, x0, x1, n_harf, R, r):
    """Pm: (S*S, S) geçiş; R tekrar, ilk n_harf harfe kadar (boşluklu) akış listesi."""
    cu = np.cumsum(Pm, 1); cu[:, -1] = 1
    n = int(n_harf * 1.5) + 60
    X = np.empty((R, n), np.int8); X[:, 0] = x0; X[:, 1] = x1
    a = np.full(R, x0, np.int64); b = np.full(R, x1, np.int64)
    for t in range(2, n):
        c = (r.random(R)[:, None] > cu[a * S + b]).sum(1); X[:, t] = c; a, b = b, c
    out = []
    for i in range(R):
        x = X[i]; pos = np.flatnonzero(x != SP)
        assert len(pos) >= n_harf
        out.append(x[:pos[n_harf - 1] + 1])
    return out

def het_metinler(R, gamma, r):
    P = T14.D2().P
    bl = boylar_(r)
    parca = [[] for _ in range(R)]
    for s, n in enumerate(bl):
        g = r.normal(0, 1, A)
        L = P[:, :A] * np.exp(gamma * g)[None, :]
        L = L / L.sum(1, keepdims=True) * P[:, :A].sum(1, keepdims=True)
        Pm = np.concatenate([L, P[:, A:]], 1)
        xs = zincir_uret(Pm, SP, int(r.integers(0, A)), int(n), R, r)
        for i in range(R): parca[i].append(xs[i])
    return parca, bl

# ---- D3: kök-kalıp biçimbilimi (Arapça benzeri, Kur'an'dan eğitilmemiş; parametreler elle)
AL, LL, WW, YY, MM, NN, HH, TT, BB, FF, KK = range(11)
KALIP = [("123", .25), ("1A23", .12), ("12Y3", .08), ("M12W3", .06), ("M123", .06), ("T12Y3", .04), ("A123", .06),
         ("Y123", .10), ("T123", .06), ("N123", .03), ("1A2Y3", .03), ("12A3", .06), ("A12A3", .05)]
ONEK = [("", .50), ("AL", .25), ("W", .10), ("WAL", .05), ("F", .03), ("B", .03), ("L", .02), ("BAL", .02)]
SONEK = [("", .55), ("WN", .07), ("YN", .07), ("H", .10), ("A", .05), ("HM", .05), ("K", .03), ("NA", .03), ("T", .03), ("WA", .02)]
HM = {"A": AL, "L": LL, "W": WW, "Y": YY, "M": MM, "N": NN, "H": HH, "T": TT, "B": BB, "F": FF, "K": KK}

class D3:
    def __init__(s, r):
        kp = r.dirichlet(np.full(A, 1.0)); kp[[AL, WW, YY]] *= 0.3; kp /= kp.sum()
        s.kok = np.array([r.choice(A, 3, replace=False, p=kp) for _ in range(3000)])
        s.kokp = (np.arange(1, 3001) + 2.7) ** -1.0; s.kokp /= s.kokp.sum()
        s.fw = [r.choice(A, int(r.integers(1, 4)) + 1, p=kp) for _ in range(40)]
        s.fw[0] = np.array([AL, LL, LL, HH])
        s.fwp = (np.arange(1, 41) + 1.0) ** -1.1; s.fwp /= s.fwp.sum()
    def kelime(s, r):
        if r.random() < 0.30:
            return s.fw[r.choice(40, p=s.fwp)]
        k = s.kok[r.choice(3000, p=s.kokp)]
        kal = KALIP[r.choice(len(KALIP), p=np.array([w for _, w in KALIP]) / sum(w for _, w in KALIP))][0]
        on = ONEK[r.choice(len(ONEK), p=[w for _, w in ONEK])][0]
        so = SONEK[r.choice(len(SONEK), p=[w for _, w in SONEK])][0]
        harf = [HM[c] for c in on] + [k[int(c) - 1] if c.isdigit() else HM[c] for c in kal] + [HM[c] for c in so]
        return np.array(harf, np.int8)

class D3b(D3):
    """D3 + sıfat uyumu: içerik sözcüğünden sonra 0,35 olasılıkla aynı önek ve sonekli ikinci içerik sözcüğü."""
    def __init__(s, r):
        super().__init__(r); s.bek = None
    def kelime(s, r):
        if s.bek is not None:
            on, so = s.bek; s.bek = None
            k = s.kok[r.choice(3000, p=s.kokp)]
            kal = KALIP[r.choice(len(KALIP), p=np.array([w for _, w in KALIP]) / sum(w for _, w in KALIP))][0]
            return np.array([HM[c] for c in on] + [k[int(c) - 1] if c.isdigit() else HM[c] for c in kal] + [HM[c] for c in so], np.int8)
        if r.random() < 0.30:
            return s.fw[r.choice(40, p=s.fwp)]
        k = s.kok[r.choice(3000, p=s.kokp)]
        kal = KALIP[r.choice(len(KALIP), p=np.array([w for _, w in KALIP]) / sum(w for _, w in KALIP))][0]
        on = ONEK[r.choice(len(ONEK), p=[w for _, w in ONEK])][0]
        so = SONEK[r.choice(len(SONEK), p=[w for _, w in SONEK])][0]
        if r.random() < 0.35: s.bek = ("AL" if "AL" in on else "", so)
        return np.array([HM[c] for c in on] + [k[int(c) - 1] if c.isdigit() else HM[c] for c in kal] + [HM[c] for c in so], np.int8)

def d3_metinler(R, r, sinif=D3):
    dil = sinif(rng(3, 0)); bl = boylar_(r)
    out = []
    for i in range(R):
        parca = []
        for n in bl:
            ks, top = [], 0
            while top < n:
                w = dil.kelime(r); ks.append(w); ks.append(np.array([SP], np.int8)); top += len(w)
            x = np.concatenate(ks[:-1]); pos = np.flatnonzero(x != SP)
            parca.append(x[:pos[n - 1] + 1])
        out.append(parca)
    return out, bl

def d2_metinler(R, r):
    return het_metinler(R, 0.0, r)

def t3_A_dmin(c, dmin):
    """A_P yalnız d >= dmin katlarıyla ve e >= dmin tabanıyla (öneri: sözcük içi gecikmeleri dışarıda bırak)."""
    out = []
    for P in range(2, a3.PMAX + 1):
        ex = []
        for d in range(P, a3.DMAX + 1, P):
            if d < dmin: continue
            nb = [e for e in range(d - 3, d + 4) if dmin <= e <= a3.DMAX and e != d and e % P != 0]
            if nb: ex.append(c[d - 1] - np.mean([c[e - 1] for e in nb]))
        out.append(np.mean(ex))
    return np.array(out)

def test(parca, B, tohum):
    yh = [x[x != SP] for x in parca]; bl = [len(h) for h in yh]
    yapi = a3.Parcalar(bl); L0 = np.concatenate(yh)
    cu = a3.markov2(parca, S)
    V = np.empty((B, len(L0)), np.int8); o = 0
    for j, x in enumerate(parca):
        n = bl[j]; V[:, o:o + n] = a3.vekil_parca(cu, int(x[0]), int(x[1]), n, B, rng(*tohum, j + 1), S, SP); o += n
    C = np.empty((B + 1, a3.DMAX)); C[0] = a3.c_havuzlu(L0, yapi)
    for i in range(B): C[i + 1] = a3.c_havuzlu(V[i], yapi)
    Am = np.array([a3.t3_A(c) for c in C])
    z = (Am - Am.mean(0)) / Am.std(0, ddof=1)
    Sv = np.abs(z).max(1); p, r_ = a3.p_sira(Sv)
    ek = {}
    for dmin in (12, 21):
        Ad = np.array([t3_A_dmin(c, dmin) for c in C])
        zd = (Ad - Ad.mean(0)) / Ad.std(0, ddof=1)
        pd_, rd = a3.p_sira(np.abs(zd).max(1))
        ek[f"dmin{dmin}"] = {"r": rd, "p": pd_, "z_obs": ((Ad[0] - Ad[1:].mean(0)) / Ad[1:].std(0, ddof=1)).round(3).tolist()}
    # yalnız vekillerle standartlaştırılmış z (gözlenen dahil değil) — yanlılık ölçüsü
    zv = (Am[0] - Am[1:].mean(0)) / Am[1:].std(0, ddof=1)
    return {"r": r_, "p": p, "z_obs": zv.round(3).tolist(), "P_argmax": int(np.argmax(np.abs(z[0]))) + 2,
            "dc": ((C[0] - C[1:].mean(0)) / C[1:].std(0, ddof=1)).round(2).tolist(), "ek": ek}

if __name__ == "__main__":
    kos = sys.argv[1]; R = int(sys.argv[2]); B = int(sys.argv[3])
    t0 = time.time(); r = rng(1, hash(kos) % 1000 + 1)
    if kos.startswith("het"):
        g = float(kos[3:]); metin, bl = het_metinler(R, g, rng(2, int(g * 100) + 1))
    elif kos == "d3":
        metin, bl = d3_metinler(R, rng(4, 1))
    elif kos == "d3b":
        metin, bl = d3_metinler(R, rng(4, 2), D3b)
    else:
        metin, bl = d2_metinler(R, rng(5, 1))
    print(kos, "üretildi", len(bl), "parça", round(time.time() - t0), flush=True)
    res = []
    for i in range(R):
        o = test(metin[i], B, (10, len(kos), i + 1)); res.append(o)
        print(kos, i, o["r"], o["P_argmax"], round(time.time() - t0), flush=True)
    Z = np.array([o["z_obs"] for o in res]); DC = np.array([o["dc"] for o in res])
    ozet = {"etiket": "SENTETİK; Kur'an verisi okunmadı; matematikçi incelemesi", "kosul": kos, "R": R, "B": B,
            "parca": len(bl), "red_p05": float(np.mean([o["p"] <= 0.05 for o in res])),
            "rank_ort_(beklenen_B/2)": float(np.mean([o["r"] for o in res])),
            "z_ort_P2..25": Z.mean(0).round(2).tolist(), "z_ort_se": round(1 / math.sqrt(R), 3),
            "dc_ort_d1..100": DC.mean(0).round(2).tolist(),
            "dmin": {k: {"red_p05": float(np.mean([o["ek"][k]["p"] <= 0.05 for o in res])),
                         "rank_ort": float(np.mean([o["ek"][k]["r"] for o in res])),
                         "z_ort": np.array([o["ek"][k]["z_obs"] for o in res]).mean(0).round(2).tolist()} for k in ("dmin12", "dmin21")}, "sure_sn": round(time.time() - t0), "ayrinti": res}
    json.dump(ozet, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{kos}.json"), "w"), ensure_ascii=False, indent=0)
    print(json.dumps({k: v for k, v in ozet.items() if k != "ayrinti"}, ensure_ascii=False))
