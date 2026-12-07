"""Aile 3 — Aşama 0 (b): T14 enjeksiyon–geri bulma GÜÇ ANALİZİ. YALNIZ SENTETİK.
md. 71c: Aşama 0 = taban kararları + yalnız sentetik metinde güç analizi; gerçek korpus koşusu YOK.

KÖRLÜK: Bu betik Kur'an verisini OKUMAZ (veri/ altındaki hiçbir dosya açılmaz). Sentetik diller Kur'an'dan
EĞİTİLMEZ; parametreler aşağıda elle sabitlenmiştir. Kur'an'dan alınan yalnız iki BOY sabiti vardır
(aile3_taban.py --envanter çıktısı): rasm-2 toplam harf 322.581, rasm-2 token 77.430 (sıklık değil, uzunluk).
Üreteçlerin tek bir parametresi bu iki sabitin oranına AYARLIDIR: ortalama sözcük boyu ≈ 4,17 harf (= 322.581 / 77.430);
D1'de tip uzunluğu λ'sı, D2'de boşluk olasılığı buna göre seçilir. Başka hiçbir Kur'an özelliği kullanılmadı.

Sentetik diller (28 harfli yapay alfabe 0..27; boşluk 28):
  D1 "Zipf sözlük + sözcük Markov + konu": V=20.000 tip; tip uzunluğu 1+Poisson(λ) (sık tip kısa); harfler 1. derece
     harf Markov'undan; sözcük dizisi: β=0,30 olasılıkla önceki sözcüğün 8 ardılından biri, yoksa konuya göre ağırlıklı
     Zipf–Mandelbrot (s=1,05, q=2,7); 20 konu × 300 tip ×20 ağırlık, konu değişimi olasılığı 1/400 (anahtar sözcük kümelenmesi).
  D2 "harf 2. derece Markov": 29 sembol (28 harf + boşluk); satırlar 0,5·Dirichlet(0,25) + 0,5·harf tabanı; boşluk
     olasılığı ortalama sözcük boyu ≈ 4,17 harf olacak biçimde ayarlı; konu yapısı YOK.
Gömme şemaları (ρ = gizli kanalın denetlediği harf / sözcük oranı):
  S1 VIG-blok   : rastgele konumda ρN harflik bitişik blok periyot 7 Vigenère (rastgele anahtar) ile şifrelenir.
  S2 ELS-aralık : her d = round(1/ρ) harfte bir (rastgele başlangıç) harf, düzgün rastgele yük harfiyle değişir.
  S3 yerel-yoğun: rastgele konumda 2ρN harflik blokta harfler 0,5 olasılıkla düzgün rastgele harfle değişir.
  S4 sözcük-ikame: sözcük konumlarının ρ oranı metnin rastgele başka bir tokenıyla değişir (tekil sıklıklar korunur).
  Yük: düzgün rastgele (şifrelenmiş mesaj). Dil-eşli (sıklığı korunmuş) yük bu tabloda YOK → güçler üst sınırdır.
Testler (karar istatistiği):
  T4h : harf koşullu entropi h3 = H(X_t | X_{t-1}, X_{t-2}) (eklenti), iki yönlü |z|.
  T4s : sözcük sırası bilgisi D = I(W_{t-1}; W_t) − ort. I(karıştırılmış, 3 kez) (eklenti), iki yönlü |z|.
  T3  : Kasiski / periyot: c_d = P(x_t = x_{t+d}), d=1..100; P=2..25 için A_P = ort_{kP≤100}(c_kP − yerel taban ±3,
        P katı olmayan); z_P; S = max_P |z_P|.
  T15 : kayan pencere (W=2000 harf, adım 1000) yerel çapraz entropi (metnin kendi harf-bigram modeli, +0,5 düzeltme);
        dayanıklı z (medyan / MAD); S = max |z_w| (look-elsewhere null'un kendi maksimumuyla).
  T7  : konumsal anahtar sözcük bilgisi Î = Σ_w (n_w/N)(E[H|n_w] − H_w), 64 eşit parça, n_w ≥ 20; iki yönlü |z|.
Null'lar:
  (K) kâhin null: aynı sentetik dilden 1000 temiz metin (ilk koşu 300; güç tabanı 200, ilk koşu 100) (gerçekte yok; eşleşik kontrol korpusuna karşılık; GÜÇ ÜST SINIRI).
  (Ö) öz-vekil null: gözlenen metnin kendi 2. derece (29 sembol) Markov vekilleri, B = 19, sıra testi (p = 1/20 = α).
      Yalnız T3, T15, T4h; şema S1–S3; ρ ∈ {0, 0,01, 0,05, 0,10}; 40 gözlenen metin. (Aşama 1'de gerçekten kurulabilecek null.)
Eşikler: α = 0,05 ve Bonferroni α_B = 0,05/5 = 0,01 (beş istatistik tek aile sayıldı; tutucu).
Çalıştırma: PYTHONHASHSEED=0 python3 betikler/aile3_t14_guc.py [--hizli] [--dil D1|D2] [--oz-vekil]
Çıktı: ciktilar/aile3/t14_guc.json (parçalar t14_guc_<dil>_*.json; birleştirme --birlestir).
Kriptolog, 2026-12-07. Etiket: Aşama 0 altyapısı; bulgu değil.
"""
import json, os, sys, time, math
import numpy as np

K = os.path.dirname(os.path.abspath(__file__)) + "/.."
OUT = f"{K}/ciktilar/aile3"
TOHUM = 20261207
N_HARF, N_SOZ = 322581, 77430          # aile3_taban.py --envanter (yalnız boy)
A = 28; SP = 28
ORANLAR = [0.0, 0.001, 0.01, 0.05, 0.10, 0.25]
SEMALAR = ["S1_VIG_blok", "S2_ELS_aralik", "S3_yerel_yogun", "S4_sozcuk_ikame"]
TESTLER = ["T4h", "T4s", "T3", "T15", "T7"]
ALFA, ALFA_B = 0.05, 0.05 / 5
HIZLI = "--hizli" in sys.argv


def rng_(*k):
    return np.random.default_rng([TOHUM, *k])

# ------------------------------------------------------------------ sentetik diller
class D1:
    ad = "D1"
    def __init__(s, V=20000, nT=20, nB=300, boost=20.0, beta=0.30, pswitch=1 / 400):
        r = rng_(1, 0)
        s.V, s.nT, s.beta, s.pswitch = V, nT, beta, pswitch
        pi0 = r.dirichlet(np.full(A, 0.8))
        Tm = 0.6 * r.dirichlet(np.full(A, 0.3), size=A) + 0.4 * pi0
        ranks = np.arange(1, V + 1)
        p = (ranks + 2.7) ** -1.05; p /= p.sum()
        s.p = p
        lo, hi = 1.0, 6.0                      # λ ayarı: token ağırlıklı ortalama harf ≈ N_HARF/N_SOZ
        noise = r.normal(0, 1.0, V); pois = r.random(V)
        from scipy.stats import poisson
        hedef = N_HARF / N_SOZ
        for _ in range(40):
            lam = (lo + hi) / 2
            L = np.clip(1 + poisson.ppf(pois, lam).astype(int), 1, 12)
            L = np.sort(L)[np.argsort(np.argsort(np.arange(V) + noise * V * 0.15))]  # sık tip kısa (gürültülü)
            m = (p * L).sum()
            lo, hi = (lam, hi) if m < hedef else (lo, lam)
        s.lens = L
        s.off = np.concatenate([[0], np.cumsum(L)[:-1]])
        lex = np.empty(L.sum(), np.int8)
        cur = r.choice(A, size=V, p=pi0)
        for j in range(12):                    # harfler: 1. derece harf Markov'u
            m = L > j
            lex[s.off[m] + j] = cur[m]
            cu = np.cumsum(Tm[cur], axis=1); u = r.random(V)[:, None]
            cur = np.minimum((u > cu).sum(1), A - 1)
        s.lex = lex
        bo = np.ones((nT, V))
        for k in range(nT):
            bo[k, r.choice(np.arange(50, V), nB, replace=False)] = boost
        pk = p * bo; pk /= pk.sum(1, keepdims=True)
        cdf = np.cumsum(pk, axis=1); cdf[:, -1] = 1.0
        s.flat = (cdf + np.arange(nT)[:, None]).ravel()
        s.succ = np.searchsorted(np.cumsum(p), r.random((V, 8)), side="right").clip(0, V - 1)
        s.ortalama_harf = float((p * L).sum())

    def _ornek(s, topic, u):
        return (np.searchsorted(s.flat, u + topic, side="right") - topic * s.V).clip(0, s.V - 1)

    def uret(s, R, r):
        Nw = N_SOZ
        W = np.empty((R, Nw), np.int32)
        topic = r.integers(0, s.nT, R)
        w = s._ornek(topic, r.random(R))
        W[:, 0] = w
        for t in range(1, Nw):
            sw = r.random(R) < s.pswitch
            if sw.any():
                topic[sw] = r.integers(0, s.nT, sw.sum())
            us = r.random(R) < s.beta
            sc = s.succ[w, r.integers(0, 8, R)]
            fr = s._ornek(topic, r.random(R))
            w = np.where(us, sc, fr)
            W[:, t] = w
        out = []
        for i in range(R):
            wl = s.lens[W[i]].astype(np.int32)
            st = s.off[W[i]]
            idx = np.repeat(st - np.concatenate([[0], np.cumsum(wl)[:-1]]), wl) + np.arange(wl.sum())
            out.append((s.lex[idx].copy(), wl))
        return out


class D2:
    ad = "D2"
    def __init__(s):
        r = rng_(2, 0)
        pil = r.dirichlet(np.full(A, 0.7))
        rows = 0.5 * r.dirichlet(np.full(A, 0.25), size=(A + 1) * (A + 1)) + 0.5 * pil
        qmod = np.clip(1 + 0.5 * r.normal(0, 1, (A + 1) * (A + 1)), 0.2, 2.0)
        a_ = np.repeat(np.arange(A + 1), A + 1); b_ = np.tile(np.arange(A + 1), A + 1)
        hedef = N_SOZ / (N_SOZ + N_HARF)          # boşluk sıklığı hedefi
        lo, hi = 0.01, 0.9
        for _ in range(40):
            q0 = (lo + hi) / 2
            q = np.clip(q0 * qmod, 0, 0.95); q[b_ == SP] = 0.0; q[(a_ == SP) & (b_ != SP)] = 0.05
            P = np.zeros(((A + 1) ** 2, A + 1)); P[:, :A] = rows * (1 - q)[:, None]; P[:, SP] = q
            # 2. derece zincirin durağan dağılımı (çift durumlar üzerinde kuvvet yinelemesi)
            pi = np.full((A + 1) ** 2, 1 / (A + 1) ** 2)
            for _ in range(200):
                nx = np.zeros((A + 1) ** 2)
                np.add.at(nx, (b_[:, None] * (A + 1) + np.arange(A + 1)[None, :]).ravel(), (pi[:, None] * P).ravel())
                pi = nx
            f = (pi[:, None] * P)[:, SP].sum()
            lo, hi = (q0, hi) if f < hedef else (lo, q0)
        s.P = P
        s.cdf = np.cumsum(P, axis=1); s.cdf[:, -1] = 1.0
        s.bosluk_siklik = float(f)

    def uret(s, R, r):
        n = N_HARF + N_SOZ
        X = np.empty((R, n), np.int8)
        a = np.full(R, SP); b = r.integers(0, A, R)
        X[:, 0] = b
        for t in range(1, n):
            cu = s.cdf[a * (A + 1) + b]
            c = (r.random(R)[:, None] > cu).sum(1)
            X[:, t] = c; a, b = b, c
        return [akistan(X[i]) for i in range(R)]


def akistan(x):
    """29 sembollü akış → (harfler, sözcük boyları)."""
    x = np.asarray(x)
    isp = x == SP
    L = x[~isp].astype(np.int8)
    # sözcük sınırları: boşluk konumları
    pos = np.flatnonzero(isp)
    edges = np.concatenate([[-1], pos, [len(x)]])
    wl = np.diff(edges) - 1
    wl = wl[wl > 0].astype(np.int32)
    return L, wl


def akisa(L, wl):
    out = np.full(len(L) + len(wl) - 1, SP, np.int8)
    ends = np.cumsum(wl)
    shift = np.repeat(np.arange(len(wl)), wl)
    out[np.arange(len(L)) + shift] = L
    return out

# ------------------------------------------------------------------ gömme şemaları
def gom(L, wl, sema, rho, r):
    if rho == 0:
        return L, wl
    N = len(L)
    if sema == "S1_VIG_blok":
        Lb = max(1, round(rho * N)); st = r.integers(0, N - Lb + 1)
        key = r.integers(0, A, 7)
        y = L.copy(); idx = np.arange(Lb)
        y[st:st + Lb] = (L[st:st + Lb].astype(np.int16) + key[idx % 7]) % A
        return y, wl
    if sema == "S2_ELS_aralik":
        d = max(1, round(1 / rho)); o = r.integers(0, d)
        y = L.copy(); p = np.arange(o, N, d); y[p] = r.integers(0, A, len(p))
        return y, wl
    if sema == "S3_yerel_yogun":
        Lb = min(N, max(1, round(2 * rho * N))); st = r.integers(0, N - Lb + 1)
        y = L.copy(); m = r.random(Lb) < 0.5
        seg = y[st:st + Lb]; seg[m] = r.integers(0, A, m.sum()); y[st:st + Lb] = seg
        return y, wl
    if sema == "S4_sozcuk_ikame":
        Nw = len(wl); src = np.arange(Nw)
        sel = np.flatnonzero(r.random(Nw) < rho); src[sel] = r.integers(0, Nw, len(sel))
        st = np.concatenate([[0], np.cumsum(wl)[:-1]])
        nwl = wl[src]
        idx = np.repeat(st[src] - np.concatenate([[0], np.cumsum(nwl)[:-1]]), nwl) + np.arange(nwl.sum())
        return L[idx], nwl
    raise ValueError(sema)

# ------------------------------------------------------------------ istatistikler
def H(counts):
    c = counts[counts > 0].astype(float); t = c.sum()
    return float(-(c / t * np.log2(c / t)).sum())


def sozcuk_id(L, wl):
    st = np.concatenate([[0], np.cumsum(wl)[:-1]])
    pos = np.arange(len(L)) - np.repeat(st, wl)
    with np.errstate(over="ignore"):
        pw = (np.int64(1000003) ** np.arange(int(wl.max()) + 1, dtype=np.int64))
        v = (L.astype(np.int64) + 1) * pw[pos]
        h = np.add.reduceat(v, st) * 31 + wl
    _, inv = np.unique(h, return_inverse=True)
    return inv.astype(np.int64)


def t4h(L):
    x = L.astype(np.int64)
    c3 = np.bincount(x[:-2] * A * A + x[1:-1] * A + x[2:], minlength=A ** 3)
    c2 = np.bincount(x[:-1] * A + x[1:], minlength=A * A)
    return H(c3) - H(c2)


def mi(w):
    V = w.max() + 1
    _, cp = np.unique(w[:-1] * V + w[1:], return_counts=True)
    return H(np.bincount(w[:-1])) + H(np.bincount(w[1:])) - H(cp)


def t4s(w, r):
    m0 = mi(w); ms = []
    for _ in range(3):
        ms.append(mi(r.permutation(w)))
    return m0 - float(np.mean(ms))


DMAX, PMAX = 100, 25
def otokor(L):
    return np.array([np.count_nonzero(L[:-d] == L[d:]) / (len(L) - d) for d in range(1, DMAX + 1)])


def t3_A(c):
    """A_P, P=2..PMAX (c[d-1] = c_d)."""
    out = []
    for P in range(2, PMAX + 1):
        ex = []
        for d in range(P, DMAX + 1, P):
            nb = [e for e in range(d - 3, d + 4) if 1 <= e <= DMAX and e != d and e % P != 0]
            if nb:
                ex.append(c[d - 1] - np.mean([c[e - 1] for e in nb]))
        out.append(np.mean(ex))
    return np.array(out)


W15, ADIM15 = 2000, 1000
def t15(L):
    x = L.astype(np.int64)
    c2 = np.bincount(x[:-1] * A + x[1:], minlength=A * A).reshape(A, A) + 0.5
    lp = -np.log2(c2 / c2.sum(1, keepdims=True))
    ll = lp[x[:-1], x[1:]]
    cs = np.concatenate([[0.0], np.cumsum(ll)])
    st = np.arange(0, len(ll) - W15 + 1, ADIM15)
    m = (cs[st + W15] - cs[st]) / W15
    med = np.median(m); mad = 1.4826 * np.median(np.abs(m - med))
    return float(np.max(np.abs(m - med)) / mad)


NPARCA, NMIN = 64, 20
_EH = {}
def EH(n):
    if n not in _EH:
        rr = np.random.default_rng([TOHUM, 99, n])
        M = rr.multinomial(n, np.full(NPARCA, 1 / NPARCA), size=400).astype(float)
        p = M / n
        with np.errstate(divide="ignore", invalid="ignore"):
            h = -np.nansum(np.where(p > 0, p * np.log2(p), 0.0), axis=1)
        _EH[n] = float(h.mean())
    return _EH[n]


def t7(w):
    N = len(w)
    part = (np.arange(N) * NPARCA) // N
    V = w.max() + 1
    nw = np.bincount(w, minlength=V)
    keep = np.flatnonzero(nw >= NMIN)
    if len(keep) == 0:
        return 0.0
    remap = np.full(V, -1); remap[keep] = np.arange(len(keep))
    m = remap[w] >= 0
    C = np.bincount(remap[w[m]] * NPARCA + part[m], minlength=len(keep) * NPARCA).reshape(len(keep), NPARCA).astype(float)
    n = C.sum(1); p = C / n[:, None]
    with np.errstate(divide="ignore", invalid="ignore"):
        Hw = -np.nansum(np.where(p > 0, p * np.log2(p), 0.0), axis=1)
    E = np.array([EH(int(k)) for k in n])
    return float(((n / N) * (E - Hw)).sum())


def istatistikler(L, wl, r, hangi=TESTLER):
    o = {}
    w = sozcuk_id(L, wl) if ("T4s" in hangi or "T7" in hangi) else None
    if "T4h" in hangi: o["T4h"] = t4h(L)
    if "T4s" in hangi: o["T4s"] = t4s(w, r)
    if "T3" in hangi: o["T3_A"] = t3_A(otokor(L))
    if "T15" in hangi: o["T15"] = t15(L)
    if "T7" in hangi: o["T7"] = t7(w)
    return o

# ------------------------------------------------------------------ karar istatistikleri (kâhin null)
def karar_hazirla(nul):
    """Null kümesinden standardizasyon parametreleri ve eşikler."""
    par = {}
    for t in ["T4h", "T4s", "T7"]:
        v = np.array([o[t] for o in nul]); par[t] = (v.mean(), v.std(ddof=1))
    Am = np.array([o["T3_A"] for o in nul]); par["T3"] = (Am.mean(0), Am.std(0, ddof=1))
    def ds(o):
        d = {}
        for t in ["T4h", "T4s", "T7"]:
            d[t] = abs(o[t] - par[t][0]) / par[t][1]
        d["T3"] = float(np.max(np.abs((o["T3_A"] - par["T3"][0]) / par["T3"][1])))
        d["T15"] = o["T15"]
        return d
    nd = [ds(o) for o in nul]
    esik = {t: {"a05": float(np.quantile([d[t] for d in nd], 1 - ALFA, method="higher")),
                "aB": float(np.quantile([d[t] for d in nd], 1 - ALFA_B, method="higher"))} for t in TESTLER}
    return ds, esik, par


def ozet(dlist, esik):
    o = {}
    for t in TESTLER:
        v = np.array([d[t] for d in dlist]); n = len(v)
        g = float((v > esik[t]["a05"]).mean()); gb = float((v > esik[t]["aB"]).mean())
        o[t] = {"guc_a05": round(g, 3), "mc_hata_a05": round(math.sqrt(max(g * (1 - g), 1 / n) / n), 3),
                "guc_aB": round(gb, 3), "mc_hata_aB": round(math.sqrt(max(gb * (1 - gb), 1 / n) / n), 3), "tekrar": n}
    return o


def kahin(dil, Rnul, Rguc):
    t0 = time.time()
    r = rng_(10, 1 if dil.ad == "D1" else 2)
    nul_txt = []
    for b in range(0, Rnul, 100):
        nul_txt += dil.uret(min(100, Rnul - b), r)
    rs = rng_(11, 1 if dil.ad == "D1" else 2)
    nul = [istatistikler(L, wl, rs) for L, wl in nul_txt]
    del nul_txt
    ds, esik, par = karar_hazirla(nul)
    print(dil.ad, "null hazır", round(time.time() - t0), "sn", flush=True)
    rb = rng_(20, 1 if dil.ad == "D1" else 2)
    baz = dil.uret(Rguc, rb)
    sonuc = {}
    for si, sema in enumerate(SEMALAR):
        for oi, rho in enumerate(ORANLAR):
            if rho == 0 and si > 0:
                sonuc[f"{sema}|{rho}"] = sonuc[f"{SEMALAR[0]}|0.0"]; continue
            re = rng_(30, 1 if dil.ad == "D1" else 2, si, oi)
            dl = [ds(istatistikler(*gom(L, wl, sema, rho, re), re)) for L, wl in baz]
            sonuc[f"{sema}|{rho}"] = ozet(dl, esik)
        print(dil.ad, sema, round(time.time() - t0), "sn", flush=True)
    return {"esikler": esik, "hucreler": sonuc, "R_null": Rnul, "R_guc": Rguc,
            "null_ortalama": {t: (float(par[t][0]) if t != "T3" else None) for t in ["T4h", "T4s", "T7"]},
            "sure_sn": round(time.time() - t0)}

# ------------------------------------------------------------------ öz-vekil null (Markov-2, B=19)
def vekil_uret(xs, B, r):
    """xs: gözlenen 29 sembollü akışlar listesi; her biri için B vekil (kendi 2. derece modeli)."""
    S = A + 1
    tabs = []
    for x in xs:
        x = x.astype(np.int64)
        c = np.bincount((x[:-2] * S + x[1:-1]) * S + x[2:], minlength=S ** 3).reshape(S * S, S).astype(float)
        uni = np.bincount(x, minlength=S) / len(x)
        c += 1e-9 * uni
        cu = np.cumsum(c / c.sum(1, keepdims=True), axis=1); cu[:, -1] = 1.0
        tabs.append(cu)
    T = np.stack(tabs)                       # (R, S*S, S)
    R = len(xs); n = min(len(x) for x in xs)
    src = np.repeat(np.arange(R), B)
    M = R * B
    X = np.empty((M, n), np.int8)
    a = np.array([xs[i][0] for i in src], np.int64); b = np.array([xs[i][1] for i in src], np.int64)
    X[:, 0] = a; X[:, 1] = b
    for t in range(2, n):
        cu = T[src, a * S + b]
        c = (r.random(M)[:, None] > cu).sum(1)
        X[:, t] = c; a, b = b, c
    return X, src


def oz_vekil(dil, Robs=40, B=19, oranlar=(0.0, 0.01, 0.05, 0.10), semalar=SEMALAR[:3]):
    t0 = time.time()
    rb = rng_(20, 1 if dil.ad == "D1" else 2)
    baz = dil.uret(Robs, rb)                 # kâhin güç tabanıyla aynı tohum kökü; metinler aynı DEĞİL (uret vektörel üretir)
    hangi = ["T4h", "T3", "T15"]
    sonuc = {}
    for si, sema in enumerate(semalar):
        for oi, rho in enumerate(oranlar):
            if rho == 0 and si > 0:
                sonuc[f"{sema}|{rho}"] = sonuc[f"{semalar[0]}|0.0"]; continue
            re = rng_(40, 1 if dil.ad == "D1" else 2, si, oi)
            obs = [gom(L, wl, sema, rho, re) for L, wl in baz]
            xs = [akisa(L, wl) for L, wl in obs]
            X, src = vekil_uret(xs, B, rng_(41, 1 if dil.ad == "D1" else 2, si, oi))
            rs = rng_(42, si, oi)
            red = {t: 0 for t in hangi}
            for i in range(Robs):
                st = [istatistikler(*obs[i], rs, hangi)] + \
                     [istatistikler(*akistan(X[j]), rs, hangi) for j in np.flatnonzero(src == i)]
                # simetrik standardizasyon (20 metnin ortak ort./ss) → değiştirilebilir sıra testi
                h = np.array([s["T4h"] for s in st]); zh = np.abs(h - h.mean()) / h.std(ddof=1)
                Am = np.array([s["T3_A"] for s in st]); z3 = np.max(np.abs((Am - Am.mean(0)) / Am.std(0, ddof=1)), axis=1)
                z15 = np.array([s["T15"] for s in st])
                for t, z in (("T4h", zh), ("T3", z3), ("T15", z15)):
                    red[t] += int(z[0] > z[1:].max())
            sonuc[f"{sema}|{rho}"] = {t: {"guc_a05": round(red[t] / Robs, 3),
                                          "mc_hata": round(math.sqrt(max(red[t] / Robs * (1 - red[t] / Robs), 1 / Robs) / Robs), 3),
                                          "tekrar": Robs, "B": B} for t in hangi}
            print(dil.ad, "öz-vekil", sema, rho, sonuc[f"{sema}|{rho}"], round(time.time() - t0), "sn", flush=True)
    return {"hucreler": sonuc, "sure_sn": round(time.time() - t0),
            "not": "p = 1/(B+1) = 0,05; Bonferroni eşiği B=19 ile ulaşılamaz (en küçük p 0,05)"}


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if "--birlestir" in sys.argv:
        tum = {"etiket": "SENTETİK güç analizi (T14); Kur'an verisi OKUNMADI; Aşama 0 (md. 71c); bulgu değil",
               "tohum_kok": TOHUM, "PYTHONHASHSEED": os.environ.get("PYTHONHASHSEED"),
               "boy": {"harf": N_HARF, "sozcuk": N_SOZ}, "oranlar": ORANLAR, "semalar": SEMALAR, "testler": TESTLER,
               "alfa": ALFA, "alfa_bonferroni": ALFA_B, "diller": {}}
        for d in ("D1", "D2"):
            tum["diller"][d] = {}
            for k in ("kahin", "ozvekil", "dil"):
                p = f"{OUT}/t14_guc_{d}_{k}.json"
                if os.path.exists(p):
                    tum["diller"][d][k] = json.load(open(p))
        if "--ilk" in sys.argv:      # ilk koşu (R_null 300 / R_güç 100) — dürüst kayıt; aynı tohumlar, daha az tekrar
            ilk = sys.argv[sys.argv.index("--ilk") + 1]
            tum["ilk_kosu_R300_R100"] = {d: json.load(open(f"{ilk}/t14_guc_{d}_kahin.json")) for d in ("D1", "D2")}
        tum["ozvekil_tasarim"] = "40 gözlenen metin × B=19 Markov-2 vekil; T4h/T3/T15; S1–S3; ρ ∈ {0; 0,01; 0,05; 0,10}"
        json.dump(tum, open(f"{OUT}/t14_guc.json", "w"), ensure_ascii=False, indent=1)
        print("yazıldı", f"{OUT}/t14_guc.json"); sys.exit()
    dsec = sys.argv[sys.argv.index("--dil") + 1] if "--dil" in sys.argv else "D1"
    dil = D1() if dsec == "D1" else D2()
    meta = {"ad": dil.ad, "numpy": np.__version__,
            "ortalama_harf_per_sozcuk" if dil.ad == "D1" else "bosluk_siklik":
            getattr(dil, "ortalama_harf", getattr(dil, "bosluk_siklik", None))}
    if not HIZLI:
        json.dump(meta, open(f"{OUT}/t14_guc_{dil.ad}_dil.json", "w"), ensure_ascii=False, indent=1)
    if "--oz-vekil" in sys.argv:
        res = oz_vekil(dil, Robs=6 if HIZLI else 40, B=19)
        if not HIZLI:
            json.dump(res, open(f"{OUT}/t14_guc_{dil.ad}_ozvekil.json", "w"), ensure_ascii=False, indent=1)
    else:
        res = kahin(dil, Rnul=40 if HIZLI else 1000, Rguc=20 if HIZLI else 200)
        if not HIZLI:
            json.dump(res, open(f"{OUT}/t14_guc_{dil.ad}_kahin.json", "w"), ensure_ascii=False, indent=1)
        else:
            print(json.dumps(res["hucreler"], indent=0)[:3000])
