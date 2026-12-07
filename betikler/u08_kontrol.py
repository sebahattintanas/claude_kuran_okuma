# -*- coding: utf-8 -*-
"""
u08_kontrol.py — U08 ailesi test betiği (ONKAYIT_U08 sürüm 4 + md. 66v, 66w; DONDURULMADI).

Sürüm 5 + md. 66x–z, 67 (ön-kayıt SÜRÜM 6): 1018 göstergesi ve null'u döngüsel uzayda (md. 66y; kol 2'de gösterge aynı tanımla,
md. 67a); betik seçimleri md. 66z ile onaylı; --kos donmuş parmak izlerini tablolar/u08_parmak.json'dan denetler (md. 67b).

Kipler
  --yapay  Yalnız yapay veriyle sınama (md. 66j-23): değişkenlik, sabitlenenler, kalibrasyon, ekilmiş etki,
           süre tahmini. Gerçek veri AÇILMAZ (tablolar/u08_sinif.json okunmaz).
           Çıktı: ciktilar/u08_yapay.json, ciktilar/u08_yapay.txt
  --kos    Gerçek koşu (Seviye 3). tablolar/u08_sinif.json okunur. U08_KOSU_ONAYI=evet ortam değişkeni ŞARTTIR.
           Çıktı: ciktilar/u08_kosu.json, ciktilar/u08_kosu.txt, tablolar/elenenler_u08.json

Ön-kayıt bölümü → fonksiyon eşlemesi
  §1.1 sınıf / mukattaa ............ korpus_kur() (u08_sinif.json'daki ana / ham / nm alanları; mukattaa bayrağı)
  §1.2 dizi, koşu, baskın .......... korpus_kur(), baskin_siniflar()
  §1.3 keşif sûresi ................ KOL_* tablolarındaki 'dis' alanı (kol 0 dışarıda, kol 1 içeride)
  §1.4 null ailesi ................. ae_hazirla()/ae_karistir() (çift koruyan), bagimsiz_perm(), dongu (sure_cekimleri içinde)
  §1.5 B, mid-p, tohum, tekillik ... B_KOSU, midp_pay(), TohumKaydi, ortam_kontrol()
  §1.6 eşik, hüküm, etki, GA, C15 .. hukum(), bootstrap_dogrusal(), bootstrap_7(), 'degiskenliksiz' alanları
  §1.7 elenenler ................... elenenler_yaz()
  §2 aday 7 ........................ saflik(), aday_7()
  §3 aday 114 ...................... st114(), aday_midp(114, ...)
  §4–§5 aday 427 / 466 ............. betimle_427_466()
  §6.1 aday 509 .................... st509(), aday_midp(509, ...), sz_npc()
  §7 aday 1018 ..................... st1018() (md. 66y döngüsel uzay; başvuru st1018_tek()), aday_1018()
                                     kol 2: bağımsız permütasyon dizisinde gösterge k = 0'da (ön-kayıt §0.1-17)
  §8 aday 1042 ..................... st1042(), st1042_farkli(), aday_midp(1042, ...), uzunluk_esli()

Çift koruyan karıştırma (Altschul–Erickson 1985 tanımı: sınıf sayıları + birinci derece geçiş sayıları korunur):
  Euler yolu tabanlı DÜZGÜN örnekleme — Kandel, Matias, Unger, Winkler (1996) "Shuffling biological sequences",
  Discrete Applied Mathematics 71:171–185; uShuffle (Jiang, Anderson, Gillespie, Mayne 2008, BMC Bioinformatics 9:192).
  Adımlar: (1) son sembol kök olmak üzere "son çıkış" kenarlarından oluşan rastgele köke-yönelik ağaç (arborescence)
  Wilson (1996) "Generating random spanning trees more quickly than the cover time" (STOC '96) döngü-silmeli
  rastgele yürüyüş algoritmasıyla, etiketli kenarlar üzerinde düzgün; (2) her düğümün öteki çıkış kenarları düzgün
  rastgele sıralanır, son çıkış kenarı sona konur; (3) ilk sembolden bu sıralarla yürünür (BEST teoremi eşlemesi).
  Etiketli Euler yolları üzerinde düzgün → doublet-koruyan diziler üzerinde düzgün (her dizi Π m_uv! etiketli yola
  karşılık gelir). Öz-döngüler son çıkış kenarı olamaz; yürüyüşte atlanmaları dağılımı değiştirmez.
  Yapay kipte küçük dizilerde tam sayımla düzgünlük sınanır (ki-kare).
"""
import argparse
import hashlib
import json
import math
import os
import sys
import time
from collections import Counter
from fractions import Fraction

import numpy as np

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SINIF_TABLO = os.path.join(KOK, 'tablolar', 'u08_sinif.json')
ONKAYIT = os.path.join(KOK, 'notlar', 'ONKAYIT_U08.md')
PARMAK = os.path.join(KOK, 'tablolar', 'u08_parmak.json')   # md. 67b; kendisi listede yer almaz

B_KOSU = 420_000          # §1.5
B_BOOT = 2_000            # §1.6 (md. 66j-13, 66u C1)
PAYDA = 1040              # §1.6
ESIK = 0.05 / PAYDA       # 0,0000481
TOL = 1e-9                # §1.5 göreli eşitlik toleransı (tamsayı istatistiklerde tam karşılaştırma ile özdeş)
CHUNK = 30_000            # çekim parçası; rastgele akış sırası buna bağlıdır — DONDURMAYLA SABİT (bkz. rapor)
# md. 66z-6: rastgele akışın tüketim sırası (parça boyu CHUNK, çağrı sırası) betikle birlikte donar (dağılımı değiştirmez,
#            bit düzeyinde tekrar için gerekir).

MUKATTAA = {(2, 1), (3, 1), (7, 1), (19, 1), (20, 1), (26, 1), (28, 1), (29, 1), (30, 1), (31, 1), (32, 1), (36, 1),
            (40, 1), (41, 1), (42, 1), (43, 1), (44, 1), (45, 1), (46, 1), (42, 2)}   # md. 66k


# ----------------------------------------------------------------------------------------------------------------
# Ortam ve tohum (§1.5)
# ----------------------------------------------------------------------------------------------------------------
def ortam_kontrol():
    if os.environ.get('PYTHONHASHSEED') != '0':
        sys.exit('HATA: PYTHONHASHSEED=0 ile çalıştırın (md. 66h).')
    return {'numpy': np.__version__, 'python': sys.version.split()[0], 'PYTHONHASHSEED': '0', 'CHUNK': CHUNK}


class TohumKaydi:
    """default_rng(demet) üretir; demetlerin sondaki sıfırlar atıldıktan sonra tekil olduğunu assert eder (md. 66u C10)."""

    def __init__(self):
        self.goruldu = {}

    @staticmethod
    def normal(demet):
        d = list(int(x) for x in demet)
        while d and d[-1] == 0:
            d.pop()
        return tuple(d)

    def rng(self, demet):
        k = self.normal(demet)
        assert k not in self.goruldu, ('tohum tekilliği bozuldu', demet, self.goruldu.get(k))
        self.goruldu[k] = tuple(demet)
        return np.random.default_rng([int(x) for x in demet])


# ----------------------------------------------------------------------------------------------------------------
# Null modeller (§1.4)
# ----------------------------------------------------------------------------------------------------------------
def ae_hazirla(seq):
    seq = np.asarray(seq)
    sym, s = np.unique(seq, return_inverse=True)
    s = s.astype(np.int64)
    K, n = len(sym), len(s)
    h = {'sym': sym, 's': s, 'K': K, 'n': n}
    if n <= 2 or K == 1:
        h['sabit'] = True
        return h
    h['sabit'] = False
    src, tgt = s[:-1], s[1:]
    T = [tgt[src == v] for v in range(K)]
    deg = np.array([len(t) for t in T], dtype=np.int64)
    off = np.concatenate([[0], np.cumsum(deg)[:-1]]).astype(np.int64)
    md = max(1, int(deg.max()))
    Tpad = np.full((K, md), -1, dtype=np.int64)
    for v in range(K):
        Tpad[v, :deg[v]] = T[v]
    NS = [np.nonzero(T[v] != v)[0] for v in range(K)]
    root = int(s[-1])
    for v in range(K):
        if v != root:
            assert len(NS[v]) > 0
    nsl = np.array([max(1, len(x)) for x in NS], dtype=np.int64)
    NSpad = np.zeros((K, int(nsl.max())), dtype=np.int64)
    for v in range(K):
        NSpad[v, :len(NS[v])] = NS[v]
    h.update(T=T, deg=deg, off=off, Tpad=Tpad, NSpad=NSpad, nsl=nsl, root=root, first=int(s[0]), m=n - 1)
    return h


def ae_karistir(h, B, rng):
    """Çift koruyan düzgün karıştırma; (B, n) dizi döndürür (özgün sınıf kodlarıyla)."""
    sym, n, K = h['sym'], h['n'], h['K']
    if h['sabit']:
        return np.tile(sym[h['s']], (B, 1))
    root, Tpad, NSpad, nsl, T, deg, off, m = (h['root'], h['Tpad'], h['NSpad'], h['nsl'], h['T'], h['deg'],
                                             h['off'], h['m'])
    rows = np.arange(B)
    in_tree = np.zeros((B, K), dtype=bool)
    in_tree[:, root] = True
    lc = np.full((B, K), -1, dtype=np.int64)
    # (1) Wilson: köke-yönelik rastgele ağaç (etiketli kenar düzeyinde düzgün)
    for u in range(K):
        if u == root:
            continue
        act = np.nonzero(~in_tree[:, u])[0]
        cur = np.full(act.size, u, dtype=np.int64)
        while act.size:
            j = NSpad[cur, (rng.random(act.size) * nsl[cur]).astype(np.int64)]
            lc[act, cur] = j
            cur = Tpad[cur, j]
            keep = ~in_tree[act, cur]
            act, cur = act[keep], cur[keep]
        act = np.nonzero(~in_tree[:, u])[0]
        x = np.full(act.size, u, dtype=np.int64)
        while act.size:
            in_tree[act, x] = True
            x = Tpad[x, lc[act, x]]
            keep = ~in_tree[act, x]
            act, x = act[keep], x[keep]
    # (2) her düğümün çıkış kenarları: son çıkış sona, kalanlar düzgün rastgele
    flat = np.empty((B, m), dtype=np.int64)
    for v in range(K):
        d = int(deg[v])
        if d == 0:
            continue
        arr = np.tile(T[v], (B, 1))
        if v != root:
            c = lc[:, v]
            assert (c >= 0).all()
            son = arr[:, d - 1].copy()
            arr[rows, d - 1] = arr[rows, c]
            arr[rows, c] = son
            if d - 1 > 1:
                arr[:, :d - 1] = rng.permuted(arr[:, :d - 1], axis=1)
        elif d > 1:
            arr = rng.permuted(arr, axis=1)
        flat[:, off[v]:off[v] + d] = arr
    # (3) ilk sembolden yürüyüş
    out = np.empty((B, n), dtype=np.int64)
    out[:, 0] = h['first']
    ptr = np.tile(off, B)
    fr = flat.ravel()
    cur = np.full(B, h['first'], dtype=np.int64)
    bp, bf = rows * K, rows * m
    for t in range(1, n):
        idx = bp + cur
        p = ptr[idx]
        nxt = fr[bf + p]
        ptr[idx] = p + 1
        out[:, t] = nxt
        cur = nxt
    return sym[out]


def bagimsiz_perm(seq, B, rng):
    return rng.permuted(np.tile(np.asarray(seq), (B, 1)), axis=1)


def dongu_hepsi(seq):
    n = len(seq)
    return np.asarray(seq)[(np.arange(n)[:, None] + np.arange(n)[None, :]) % n]   # satır k = k kadar kaydırılmış


# ----------------------------------------------------------------------------------------------------------------
# İstatistikler (X: (B, n) sınıf kodu dizisi; çıktı tamsayı)
# ----------------------------------------------------------------------------------------------------------------
def onceki(X):
    """prev[b, t] = t'den önce aynı sınıfın son konumu (yoksa -1)."""
    B, n = X.shape
    Km = int(X.max()) + 1
    last = np.full(B * Km, -1, dtype=np.int64)
    prev = np.empty((B, n), dtype=np.int64)
    base = np.arange(B) * Km
    for t in range(n):
        idx = base + X[:, t]
        prev[:, t] = last[idx]
        last[idx] = t
    return prev


def kosu_ileri(X):
    B, n = X.shape
    rf = np.ones((B, n), dtype=np.int64)
    for t in range(n - 2, -1, -1):
        rf[:, t] = np.where(X[:, t] == X[:, t + 1], rf[:, t + 1] + 1, 1)
    return rf


def st114(X, w, esik):
    """§3: ≥ esik sınıflı w-ayetlik pencereyi hemen izleyen (yalnız pencere sonrası) koşunun en büyük uzunluğu; yoksa 0."""
    B, n = X.shape
    na = n - w
    if na <= 0:
        return np.zeros(B, dtype=np.int64)
    prev = onceki(X)
    a = np.arange(na)
    dist = np.zeros((B, na), dtype=np.int64)
    for j in range(w):
        dist += prev[:, j:j + na] < a
    rf = kosu_ileri(X)
    return np.where(dist >= esik, rf[:, w:w + na], 0).max(axis=1)


def st1042(X, k, maske=None):
    """§8: k'lık pencerelerde k sınıfın hepsi farklı (m = k) olan pencere sayısı (maske: True = sayılan pencere)."""
    B, n = X.shape
    na = n - k + 1
    if na <= 0:
        return np.zeros(B, dtype=np.int64)
    prev = onceki(X)
    a = np.arange(na)
    ok = np.ones((B, na), dtype=bool)
    for j in range(k):
        ok &= prev[:, j:j + na] < a
    if maske is not None:
        ok = ok[:, maske]
    return ok.sum(axis=1)


def st1042_farkli(X):
    """§8 kol 6: içinde hiçbir sınıfın tekrarlanmadığı en uzun bitişik dizi."""
    B, n = X.shape
    prev = onceki(X)
    start = np.zeros(B, dtype=np.int64)
    mx = np.zeros(B, dtype=np.int64)
    for t in range(n):
        start = np.maximum(start, prev[:, t] + 1)
        mx = np.maximum(mx, t - start + 1)
    return mx


def baskin_siniflar(seq):
    c = Counter(np.asarray(seq).tolist())
    mx = max(c.values())
    return np.array(sorted(k for k, v in c.items() if v == mx))


def st509(X, dom):
    """§6.1: [en uzun baskın-dışı koşu, runs (baskın-dışı maksimal kuşak sayısı)]."""
    nd = ~np.isin(X, dom)
    B, n = X.shape
    cur = np.zeros(B, dtype=np.int64)
    mx = np.zeros(B, dtype=np.int64)
    for t in range(n):
        cur = (cur + 1) * nd[:, t]
        mx = np.maximum(mx, cur)
    runs = nd[:, 0].astype(np.int64) + (nd[:, 1:] & ~nd[:, :-1]).sum(axis=1)
    return np.vstack([mx, runs])


def st1018(X, sayim, Lmin, Pmin, mod):
    """§7 (md. 66y, döngüsel uzay "N2"): her satır döngüsel dizi, kesim satırın sonunda (j = n − 1).
    R(j) = j'yi içeren maksimal döngüsel koşu (sondaki koşu + aynı sınıfsa baştaki koşu); L = sondaki koşu (kesimden geriye parça).
    mod 'yok': L ≥ Lmin, n − L ≥ Pmin, sınıf R(j) dışında yok (döngüsel dizide tek koşu).
    mod 'pay' (kol 7): L ≥ Lmin, n − L ≥ Pmin, (sınıfın R(j) dışındaki ayet sayısı) / (n − L) < 0,10.
    Döngüsel kaydırma null'unda satır k = k kadar kaydırılmış dizi (kesim k) — gözlenen ve null aynı tanımla (md. 66y)."""
    B, n = X.shape
    last = X[:, -1]
    neq = X != last[:, None]
    var = neq.any(axis=1)
    j = n - 1 - np.argmax(neq[:, ::-1], axis=1)
    L = np.where(var, n - 1 - j, n)                      # kesimden geriye parça
    bas = np.where(X[:, 0] == last, np.argmax(neq, axis=1), 0)   # baştaki aynı-sınıf koşusu (döngüsel birleşme)
    R = np.where(var, L + bas, n)                        # kesimi içeren döngüsel koşunun tam boyu
    disari = sayim[last] - R                             # sınıfın R(j) dışındaki ayet sayısı
    taban = (L >= Lmin) & (n - L >= Pmin)
    if mod == 'yok':
        g = taban & (disari == 0)
    else:
        g = taban & (disari * 10 < (n - L))              # pay < 0,10  ⇔  10·sayı < (n − L) (tam sayı)
    return g.astype(np.int64)


def st1018_tek(seq, k, Lmin, Pmin, mod):
    """Doğrulama için düz (döngülü) başvuru uygulaması: kesim k'da md. 66y göstergesi."""
    seq = list(seq)
    n = len(seq)
    if len(set(seq)) == 1:
        return 0
    j = (k - 1) % n
    c = seq[j]
    L = 1
    while seq[(j - L) % n] == c:
        L += 1
    ileri = 0
    while seq[(j + 1 + ileri) % n] == c:
        ileri += 1
    disari = seq.count(c) - L - ileri
    if L < Lmin or n - L < Pmin:
        return 0
    if mod == 'yok':
        return int(disari == 0)
    return int(disari * 10 < n - L)


def saflik(seq):
    """§2: P_s, E_s, D_s kesin kesir olarak."""
    seq = np.asarray(seq)
    n = len(seq)
    assert n >= 2
    a = int((seq[:-1] == seq[1:]).sum())
    b = sum(c * (c - 1) for c in Counter(seq.tolist()).values())
    P = Fraction(a, n - 1)
    E = Fraction(b, n * (n - 1))
    return P, E, P - E


# ----------------------------------------------------------------------------------------------------------------
# Mid-p ve birleştirme (§1.5, md. 66h, 66j-22, 66u K3)
# ----------------------------------------------------------------------------------------------------------------
def midp_pay(obs, draws, yon='ust'):
    """mid-p payı (tamsayı): 2·#{y ∈ R : y > x} + #{y ∈ R : y = x}; R = {obs} ∪ draws; mid-p = pay / (2(B+1)).
    yon='alt' için '>' yerine '<'. Değerler tamsayı olduğundan 1e-9 göreli tolerans tam eşitlikle özdeştir."""
    assert np.issubdtype(np.asarray(draws).dtype, np.integer)
    R = np.concatenate([[obs], draws])
    u, c = np.unique(R, return_counts=True)
    if yon == 'ust':
        gt = np.concatenate([np.cumsum(c[::-1])[::-1][1:], [0]])
    else:
        gt = np.concatenate([[0], np.cumsum(c)[:-1]])
    pay_u = 2 * gt + c
    i_obs = np.searchsorted(u, obs)
    i_dr = np.searchsorted(u, draws)
    return int(pay_u[i_obs]), pay_u[i_dr].astype(np.int32), bool(len(u) == 1)


def p_sayim(gozlenen, null, yon, tam=False):
    """(#{null hipotez yönünde ≥ gözlenen kadar uç} + 1)/(B + 1); iki yönlü = min(1, 2·min(p_alt, p_üst))."""
    null = np.asarray(null)
    B = null.size
    if tam:
        le, ge = (null <= gozlenen).sum(), (null >= gozlenen).sum()
    else:
        t = TOL * max(abs(gozlenen), 1e-300)
        le, ge = (null <= gozlenen + t).sum(), (null >= gozlenen - t).sum()
    p_alt, p_ust = (le + 1) / (B + 1), (ge + 1) / (B + 1)
    p = p_alt if yon == 'alt' else p_ust
    return {'p': float(p), 'p_alt': float(p_alt), 'p_ust': float(p_ust), 'p_iki': float(min(1.0, 2 * min(p_alt, p_ust)))}


def bootstrap_dogrusal(o, mu, C, olcek, rng):
    """Doğrusal korpus istatistiği T = olcek·Σ_s w_s o_s için sûre bootstrap'ı (md. 66u C1): her örnekte null
    ortalaması ve sd'si o sûrelerin mevcut çekimlerinden KESİN hesaplanır (μ_w = olcek·w·μ; σ_w² = olcek²·wᵀCw,
    C = sûrelerin çekimler üzerinden kovaryansı, ddof = 0). Yeni permütasyon yapılmaz."""
    S = len(o)
    idx = rng.integers(0, S, size=(B_BOOT, S))
    W = np.zeros((B_BOOT, S))
    for b in range(B_BOOT):
        W[b] = np.bincount(idx[b], minlength=S)
    T = olcek * W @ o
    M = olcek * W @ mu
    V = olcek ** 2 * np.einsum('bi,ij,bj->b', W, C, W)
    sd = np.sqrt(np.maximum(V, 0))
    with np.errstate(divide='ignore', invalid='ignore'):
        E = np.where(sd > 0, (T - M) / sd, np.nan)
    q = lambda x: [float(np.nanpercentile(x, 2.5)), float(np.nanpercentile(x, 97.5))]
    return {'GA_istatistik': q(T), 'GA_ham_fark': q(T - M), 'GA_etki': q(E), 'B_boot': B_BOOT}


def kovaryans(Mlist_rows):
    """Mlist_rows: (S, B) matris (her sûrenin çekim katkıları). ddof = 0 ortalama ve kovaryans."""
    M = np.asarray(Mlist_rows, dtype=np.float64)
    mu = M.mean(axis=1)
    Mc = M - mu[:, None]
    return mu, (Mc @ Mc.T) / M.shape[1]


# ----------------------------------------------------------------------------------------------------------------
# Korpus (§1.1, §1.2)
# ----------------------------------------------------------------------------------------------------------------
def korpus_kur(kayit):
    """kayit: u08_sinif.json biçimi. Döner: {sûre: {'ayet': [...], 'ana': arr, 'ham': arr, 'nm': arr}}, kodlar, elenen."""
    assert {tuple(r['k']) for r in kayit if r['mukattaa']} == MUKATTAA, 'mukattaa bayrağı md. 66k listesiyle aynı değil'
    kod = {}
    def k(x):
        if x not in kod:
            kod[x] = len(kod)
        return kod[x]
    ham_sure = {}
    elenen = []
    for r in kayit:
        s, a = r['k']
        if r['mukattaa']:
            elenen.append({'k': [s, a], 'neden': 'mukattaa ayeti (md. 66k); her kolda dışarıda'})
            continue
        d = ham_sure.setdefault(s, {'ayet': [], 'ana': [], 'ham': [], 'nm': []})
        d['ayet'].append(a)
        for alan in ('ana', 'ham', 'nm'):
            d[alan].append(k(alan + ':' + r[alan]))
    korpus = {s: {'ayet': d['ayet'], 'ana': np.array(d['ana'], dtype=np.int64),
                  'ham': np.array(d['ham'], dtype=np.int64), 'nm': np.array(d['nm'], dtype=np.int64)}
              for s, d in ham_sure.items()}
    return korpus, kod, elenen


# ----------------------------------------------------------------------------------------------------------------
# Kol tanımları (§2, §3, §6.1, §7, §8; kol numaraları §1.5, §12)
# ----------------------------------------------------------------------------------------------------------------
KOL_7 = [dict(kol=0, tur='ana', sinif='ana', dis={2, 69, 70, 74}, nmin=0),
         dict(kol=1, tur='duyarlilik', sinif='ana', dis=set(), nmin=0),
         dict(kol=3, tur='duyarlilik', sinif='ham', dis={2, 69, 70, 74}, nmin=0),
         dict(kol=4, tur='duyarlilik', sinif='nm', dis={2, 69, 70, 74}, nmin=0),
         dict(kol=5, tur='duyarlilik', sinif='ana', dis={2, 69, 70, 74}, nmin=10)]
KOL_114 = [dict(kol=0, tur='ana', sinif='ana', dis={8}, null='ae', w=6, esik=5),
           dict(kol=1, tur='duyarlilik', sinif='ana', dis=set(), null='ae', w=6, esik=5),
           dict(kol=2, tur='duyarlilik', sinif='ana', dis={8}, null='perm', w=6, esik=5),
           dict(kol=3, tur='duyarlilik', sinif='ham', dis={8}, null='ae', w=6, esik=5),
           dict(kol=4, tur='duyarlilik', sinif='nm', dis={8}, null='ae', w=6, esik=5),
           dict(kol=6, tur='betimleme', sinif='ana', dis={8}, null='ae', w=5, esik=4),
           dict(kol=7, tur='betimleme', sinif='ana', dis={8}, null='ae', w=7, esik=6)]
# 509: md. 66h — kol 0 dışındaki bütün kollar betimleme (§10.7)
KOL_509 = [dict(kol=0, tur='ana', sinif='ana', dis={24}, null='ae'),
           dict(kol=1, tur='betimleme', sinif='ana', dis=set(), null='ae'),
           dict(kol=2, tur='betimleme', sinif='ana', dis={24}, null='perm'),
           dict(kol=3, tur='betimleme', sinif='ham', dis={24}, null='ae'),
           dict(kol=4, tur='betimleme', sinif='nm', dis={24}, null='ae')]
KOL_1018 = [dict(kol=0, tur='ana', sinif='ana', dis={35}, null='dongu', L=3, P=3, nmin=6, mod='yok'),
            dict(kol=1, tur='duyarlilik', sinif='ana', dis=set(), null='dongu', L=3, P=3, nmin=6, mod='yok'),
            dict(kol=2, tur='duyarlilik', sinif='ana', dis={35}, null='perm', L=3, P=3, nmin=6, mod='yok'),
            dict(kol=3, tur='duyarlilik', sinif='ham', dis={35}, null='dongu', L=3, P=3, nmin=6, mod='yok'),
            dict(kol=4, tur='duyarlilik', sinif='nm', dis={35}, null='dongu', L=3, P=3, nmin=6, mod='yok'),
            dict(kol=6, tur='betimleme', sinif='ana', dis={35}, null='dongu', L=5, P=5, nmin=10, mod='yok'),
            dict(kol=7, tur='betimleme', sinif='ana', dis={35}, null='dongu', L=3, P=3, nmin=6, mod='pay')]
KOL_1042 = [dict(kol=0, tur='ana', sinif='ana', dis={2}, null='ae', k=4, ist='k'),
            dict(kol=1, tur='duyarlilik', sinif='ana', dis=set(), null='ae', k=4, ist='k', maske2=True),
            dict(kol=2, tur='duyarlilik', sinif='ana', dis={2}, null='perm', k=4, ist='k'),
            dict(kol=3, tur='duyarlilik', sinif='ham', dis={2}, null='ae', k=4, ist='k'),
            dict(kol=4, tur='duyarlilik', sinif='nm', dis={2}, null='ae', k=4, ist='k'),
            dict(kol=6, tur='betimleme', sinif='ana', dis={2}, null='ae', k=4, ist='farkli'),
            dict(kol=7, tur='betimleme', sinif='ana', dis={2}, null='ae', k=3, ist='k'),
            dict(kol=8, tur='betimleme', sinif='ana', dis={2}, null='ae', k=5, ist='k')]
# md. 66z-7: betimleme kolları (114 kol 6/7, 1018 kol 6/7, 1042 kol 6/7/8) öteki ayarları ana koldan alır (ana sınıf, keşif
#            sûresi dışarıda, ana null).
# md. 66z-8: 1042 kol 6 ("her ayet farklı" koşusu) yönü üst kuyruk (beklenenden uzun).
KESIF = {7: [2, 69, 70, 74], 114: [8], 509: [24], 1018: [35], 1042: [2]}
YON = {7: 'alt', 114: 'ust', 509: 'ust', 1018: 'ust', 1042: 'ust'}   # sûre istatistiğinin hipotez yönü


def sinif_sayisi(seq):
    return len(np.unique(seq))


def uygun_mu(aday, spec, seq):
    n, c = len(seq), sinif_sayisi(seq)
    if aday == 114:
        return n >= spec['w'] + 1 and c >= spec['esik']               # md. 65, 66j-7, 66q YENİ-2
    if aday == 509:
        return c >= 3                                                  # md. 65
    if aday == 1018:
        return n >= spec['nmin']                                       # md. 66m, 66r S2-2 (sabit)
    if aday == 1042:
        k = spec['k']
        return n >= k and c >= k                                       # md. 66n, 66q YENİ-2 (kol 6: ana kolla aynı)
    raise ValueError


def maske_2(ayet, k):
    """§8 kol 1: 2:196–203'ten en az birini içeren pencereler sayılmaz (True = sayılan pencere)."""
    ayet = np.asarray(ayet)
    ic = (ayet >= 196) & (ayet <= 203)
    na = len(ayet) - k + 1
    return np.array([not ic[a:a + k].any() for a in range(na)])


def istatistik_fn(aday, spec, seq, ayet, sure):
    """Sûreye özgü istatistik fonksiyonu: X (B, n) → (q, B) tamsayı."""
    if aday == 114:
        return lambda X: st114(X, spec['w'], spec['esik'])[None, :]
    if aday == 509:
        dom = baskin_siniflar(seq)
        return lambda X: st509(X, dom)
    if aday == 1018:
        sayim = np.bincount(seq, minlength=int(seq.max()) + 1)
        return lambda X: st1018(X, sayim, spec['L'], spec['P'], spec['mod'])[None, :]
    if aday == 1042:
        if spec['ist'] == 'farkli':
            return lambda X: st1042_farkli(X)[None, :]
        m = maske_2(ayet, spec['k']) if (spec.get('maske2') and sure == 2) else None
        return lambda X: st1042(X, spec['k'], m)[None, :]
    raise ValueError


def sure_cekimleri(aday, sure, spec, seq, ayet, B, tohum, ek=()):
    """Bir sûre × kol için gözlenen değer(ler) ve B null çekimi. Tohum default_rng([aday, sûre, kol] + ek)."""
    f = istatistik_fn(aday, spec, seq, ayet, sure)
    rng = tohum.rng([aday, sure, spec['kol']] + list(ek))
    obs = f(seq[None, :])[:, 0]
    null = spec['null']
    if null == 'dongu':
        degerler = f(dongu_hepsi(seq))
        kay = rng.integers(0, len(seq), size=B)
        return obs, degerler[:, kay]
    out = None
    h = ae_hazirla(seq) if null == 'ae' else None
    i = 0
    while i < B:
        b = min(CHUNK, B - i)
        X = ae_karistir(h, b, rng) if null == 'ae' else bagimsiz_perm(seq, b, rng)
        v = f(X)
        if out is None:
            out = np.empty((v.shape[0], B), dtype=np.int64)
        out[:, i:i + b] = v
        i += b
    return obs, out


# ----------------------------------------------------------------------------------------------------------------
# Aday 114 / 509 / 1042: sûre başına mid-p + md. 66h birleştirmesi
# ----------------------------------------------------------------------------------------------------------------
def birlestir(paylar_obs, paylar_null, B, aday, kol, tohum, ek=()):
    """Eşit ağırlıklı mid-p ortalaması; ortak null (r. tur = her sûrenin r. çekimi); küçük uç (tam tamsayı)."""
    S = len(paylar_obs)
    o = np.array(paylar_obs, dtype=np.int64)
    Mn = np.vstack(paylar_null).astype(np.int64)          # (S, B)
    top_obs = int(o.sum())
    top_null = Mn.sum(axis=0)
    payda = 2 * (B + 1) * S
    pp = p_sayim(top_obs, top_null, 'alt', tam=True)
    ort_obs = top_obs / payda
    ort_null = top_null / payda
    mu0, sd0 = float(ort_null.mean()), float(ort_null.std())
    sonuc = {'S': S, 'ort_midp': ort_obs, 'null_ort': mu0, 'null_sd': sd0, 'ham_fark': ort_obs - mu0,
             'etki': (ort_obs - mu0) / sd0 if sd0 > 0 else None,
             'null_yuzdelik': [float(x) for x in np.percentile(ort_null, [0.5, 2.5, 50, 97.5, 99.5])], **pp}
    mu, C = kovaryans(Mn / (2 * (B + 1)))
    brng = tohum.rng([aday, 9000 + kol] + list(ek))
    sonuc['bootstrap'] = bootstrap_dogrusal(o / (2 * (B + 1)), mu, C, 1.0 / S, brng)
    return sonuc


def sz_npc(t_obs, draws_list, pay_obs, pay_null, B):
    """§6.1 betimleme (md. 66u C4): Σz ve NPC-Fisher; ana kolun aynı ortak turları; üst kuyruk."""
    z_obs, z_null = 0.0, None
    for t, d in zip(t_obs, draws_list):
        d = d.astype(np.float64)
        mu, sd = d.mean(), d.std()
        if sd == 0:
            continue
        z_obs += (t - mu) / sd
        z = (d - mu) / sd
        z_null = z if z_null is None else z_null + z
    pay = 2 * (B + 1)
    F_obs = float(-2 * np.sum(np.log(np.array(pay_obs) / pay)))
    F_null = -2 * np.log(np.vstack(pay_null) / pay).sum(axis=0)
    out = {'F': F_obs, 'p_F': p_sayim(F_obs, F_null, 'ust')['p']}
    if z_null is None:
        out.update(Sz=0.0, p_Sz=None)
    else:
        out.update(Sz=float(z_obs), p_Sz=p_sayim(z_obs, z_null, 'ust')['p'])
    return out


def aday_midp(aday, korpus, B, tohum, ek=(), kollar=None, sureler=None):
    kollar = kollar or {114: KOL_114, 509: KOL_509, 1042: KOL_1042}[aday]
    sonuc = {}
    for spec in kollar:
        t0 = time.time()
        kol = spec['kol']
        sec = sureler if sureler is not None else sorted(korpus)
        uygun, disari = [], []
        for s in sec:
            seq = korpus[s][spec['sinif']]
            if s in spec['dis']:
                disari.append({'sure': s, 'neden': 'keşif sûresi (hipotezi doğuran gözlemler)'})
            elif not uygun_mu(aday, spec, seq):
                disari.append({'sure': s, 'neden': 'uygun değil (alt sınır)'})
            else:
                uygun.append(s)
        q = 2 if aday == 509 else 1
        istler = ['en_uzun', 'runs'] if aday == 509 else ['deger']
        yonler = ['ust', 'alt'] if aday == 509 else ['ust']      # 509 runs: "kuşak sayısı az" (md. 66w)
        po = [[] for _ in range(q)]
        pn = [[] for _ in range(q)]
        tobs = [[] for _ in range(q)]
        tdraws0 = []
        tablo = []
        degsiz = [0] * q
        for s in uygun:
            seq = korpus[s][spec['sinif']]
            obs, dr = sure_cekimleri(aday, s, spec, seq, korpus[s]['ayet'], B, tohum, ek)
            satir = {'sure': s, 'n': int(len(seq)), 'sinif': sinif_sayisi(seq)}
            for i in range(q):
                a, Mi, sabit = midp_pay(int(obs[i]), dr[i], yonler[i])
                po[i].append(a)
                pn[i].append(Mi)
                tobs[i].append(int(obs[i]))
                degsiz[i] += int(sabit)
                satir[istler[i]] = int(obs[i])
                satir[istler[i] + '_null_ort'] = float(dr[i].mean())
                satir[istler[i] + '_midp'] = a / (2 * (B + 1))
                satir[istler[i] + '_p_tek'] = p_sayim(int(obs[i]), dr[i], yonler[i], tam=True)['p']
            if aday == 509 and kol == 0:
                tdraws0.append(dr[0])
            tablo.append(satir)
        ks = {'tur': spec['tur'], 'sinif': spec['sinif'], 'null': spec['null'], 'uygun_sure': len(uygun),
              'disarida': disari, 'sure_tablosu': tablo}
        for i in range(q):
            if q > 1 and kol != 2 and i == 1:
                # runs ana null altında sabittir (md. 66g, 66u C14): yalnız gözlenen değer (sûre tablosunda)
                continue
            ks[istler[i]] = birlestir(po[i], pn[i], B, aday, kol, tohum, ek + ((i,) if i else ()))
            ks[istler[i]]['degiskenliksiz_sure'] = degsiz[i]
        if aday == 509 and kol == 0:
            ks['betimleme_Sz_NPC'] = sz_npc(tobs[0], tdraws0, po[0], pn[0], B)
            ks['runs_gozlenen_not'] = 'runs ana null altında sabit; yalnız gözlenen (md. 66u C14)'
            ks['runs_degiskenliksiz_sure'] = degsiz[1]
        # md. 66z-3: keşif sûresinin tek başına değeri 114 ve 1042'de de kol 1 çekimlerinden; tek yönlü p (md. 29(f)) ve mid-p birlikte.
        if kol == 1:
            ks['kesif_tek_basina'] = [r for r in tablo if r['sure'] in KESIF[aday]]
        ks['sure_s'] = round(time.time() - t0, 2)
        sonuc[str(kol)] = ks
    if aday == 1042 and '0' in sonuc:
        sonuc['uzunluk_esli'] = uzunluk_esli(korpus, sonuc)
    return sonuc


def uzunluk_esli(korpus, sonuc):
    """§8 (md. 66u C5): her sûrenin oranı − n_s'si en yakın 4 sûrenin oran ortalaması (eşitlikte küçük sûre no). p yok."""
    # md. 66z-4: eş havuzu = ana kolun (kol 0) uygun sûreleri, sûrenin kendisi hariç.
    tab = sonuc['0']['sure_tablosu']
    oran = {r['sure']: r['deger'] / (r['n'] - 3) for r in tab}
    n = {r['sure']: r['n'] for r in tab}
    out = []
    for s in sorted(oran):
        diger = sorted((x for x in oran if x != s), key=lambda x: (abs(n[x] - n[s]), x))[:4]
        out.append({'sure': s, 'oran': oran[s], 'esler': diger,
                    'fark': oran[s] - float(np.mean([oran[x] for x in diger])) if diger else None})
    return out


# ----------------------------------------------------------------------------------------------------------------
# Aday 1018 (§7)
# ----------------------------------------------------------------------------------------------------------------
def aday_1018(korpus, B, tohum, ek=(), kollar=None, sureler=None):
    sonuc = {}
    for spec in (kollar or KOL_1018):
        t0 = time.time()
        kol = spec['kol']
        sec = sureler if sureler is not None else sorted(korpus)
        uygun, disari = [], []
        for s in sec:
            seq = korpus[s][spec['sinif']]
            if s in spec['dis']:
                disari.append({'sure': s, 'neden': 'keşif sûresi (hipotezi doğuran gözlemler)'})
            elif not uygun_mu(1018, spec, seq):
                disari.append({'sure': s, 'neden': 'n_s alt sınırı'})
            else:
                uygun.append(s)
        g_obs, G_rows, tablo = [], [], []
        for s in uygun:
            seq = korpus[s][spec['sinif']]
            obs, dr = sure_cekimleri(1018, s, spec, seq, korpus[s]['ayet'], B, tohum, ek)
            g_obs.append(int(obs[0]))
            G_rows.append(dr[0].astype(np.int8))
            tablo.append({'sure': s, 'n': int(len(seq)), 'gosterge': int(obs[0]), 'null_ort': float(dr[0].mean()),
                          'p_tek': p_sayim(int(obs[0]), dr[0], 'ust', tam=True)['p']})
        M = np.vstack(G_rows).astype(np.int64)
        G = int(sum(g_obs))
        Gn = M.sum(axis=0)
        pp = p_sayim(G, Gn, 'ust', tam=True)
        mu0, sd0 = float(Gn.mean()), float(Gn.std())
        ks = {'tur': spec['tur'], 'sinif': spec['sinif'], 'null': spec['null'], 'uygun_sure': len(uygun),
              'disarida': disari, 'G': G, 'null_ort': mu0, 'null_sd': sd0, 'ham_fark': G - mu0,
              'etki': (G - mu0) / sd0 if sd0 > 0 else None, **pp, 'sure_tablosu': tablo}
        mu, C = kovaryans(M)
        ks['bootstrap'] = bootstrap_dogrusal(np.array(g_obs, dtype=np.float64), mu, C, 1.0,
                                             tohum.rng([1018, 9000 + kol] + list(ek)))
        if kol == 1:
            ks['kesif_tek_basina'] = [r for r in tablo if r['sure'] in KESIF[1018]]
        ks['sure_s'] = round(time.time() - t0, 2)
        sonuc[str(kol)] = ks
    return sonuc


# ----------------------------------------------------------------------------------------------------------------
# Aday 7 (§2)
# ----------------------------------------------------------------------------------------------------------------
def ort_sira(anahtar):
    """Eşitliklerde ortalama sıra (§0.1-1); 2·sıra tamsayısı döner (anahtarlar kesin karşılaştırılabilir)."""
    u, inv, c = np.unique(np.asarray(anahtar), return_inverse=True, return_counts=True)
    bas = np.concatenate([[0], np.cumsum(c)[:-1]])
    iki_sira = 2 * bas + c + 1                                   # 2·((bas+1 + bas+c)/2)
    return iki_sira[inv].astype(np.int64)


def spearman_tam(dk, nk):
    """dk, nk: kesin sıralanabilir tamsayı anahtarlar. ρ (float) ve kovaryans payı (tamsayı) döner."""
    a, b = ort_sira(dk), ort_sira(nk)
    ac, bc = a - a.mean(), b - b.mean()
    rho = float((ac * bc).sum() / math.sqrt((ac * ac).sum() * (bc * bc).sum()))
    return rho, a, b


def bootstrap_7(dk, nk, mu0, sd0, rng):
    S = len(dk)
    R = []
    for _ in range(B_BOOT):
        i = rng.integers(0, S, size=S)
        a, b = ort_sira(dk[i]), ort_sira(nk[i])
        ac, bc = a - a.mean(), b - b.mean()
        den = math.sqrt((ac * ac).sum() * (bc * bc).sum())
        R.append(float((ac * bc).sum() / den) if den > 0 else np.nan)
    R = np.array(R)
    q = lambda x: [float(np.nanpercentile(x, 2.5)), float(np.nanpercentile(x, 97.5))]
    # md. 66z-1: aday 7'de bootstrap örneğinin null ortalaması / sd'si özgün 420.000 etiket permütasyonundan alınır (tekrarlı
    #            sûreli örnekte etiket permütasyonu çekimleri yeniden kullanılamaz).
    return {'GA_rho': q(R), 'GA_ham_fark': q(R - mu0), 'GA_etki': q((R - mu0) / sd0), 'B_boot': B_BOOT}


def aday_7(korpus, B, tohum, ek=(), kollar=None, sureler=None):
    sonuc = {}
    for spec in (kollar or KOL_7):
        t0 = time.time()
        kol = spec['kol']
        sec = sureler if sureler is not None else sorted(korpus)
        sl, D, n, tablo, disari = [], [], [], [], []
        for s in sec:
            seq = korpus[s][spec['sinif']]
            if s in spec['dis']:
                disari.append({'sure': s, 'neden': 'keşif sûresi (hipotezi doğuran gözlemler)'})
                continue
            if len(seq) < spec['nmin']:
                disari.append({'sure': s, 'neden': 'n_s < 10 (kol 5)'})
                continue
            P, E, Dd = saflik(seq)
            sl.append(s); D.append(Dd); n.append(len(seq))
            tablo.append({'sure': s, 'n': len(seq), 'P': float(P), 'E': float(E), 'D': float(Dd)})
        S = len(sl)
        # D kesirleri → yoğun tamsayı anahtar (eşitlik kesin)
        uD = sorted(set(D))
        dk = np.array([uD.index(x) for x in D], dtype=np.int64)
        nk = np.array(n, dtype=np.int64)
        rho, a, b = spearman_tam(dk, nk)
        ac = a - a.mean()
        ac2 = (2 * a - 2 * a.mean()).astype(np.int64)        # tamsayı (a: 2·sıra; ortalaması S+1 tamsayı)
        assert np.all(ac2 == 2 * ac)
        rng = tohum.rng([7, 0, kol] + list(ek))
        obs_int = int((ac2 * b).sum())
        nulls = np.empty(B, dtype=np.int64)
        i = 0
        while i < B:
            bb = min(CHUNK, B - i)
            Pm = rng.permuted(np.tile(b, (bb, 1)), axis=1)
            nulls[i:i + bb] = Pm @ ac2
            i += bb
        pp = p_sayim(obs_int, nulls, 'alt', tam=True)        # ρ* ≤ ρ ⇔ tamsayı kovaryans payı ≤ (payda sabit)
        bc = b - b.mean()
        den = math.sqrt((ac * ac).sum() * (bc * bc).sum())
        rho_null = nulls / 2.0 / den
        mu0, sd0 = float(rho_null.mean()), float(rho_null.std())
        z = math.atanh(rho) if abs(rho) < 1 else float('nan')
        # md. 66z-2: Spearman için Fisher-z standart hatası 1/√(S−3).
        se = 1 / math.sqrt(S - 3)
        ks = {'tur': spec['tur'], 'sinif': spec['sinif'], 'S': S, 'disarida': disari, 'rho': rho, **pp,
              'null_ort': mu0, 'null_sd': sd0, 'ham_fark': rho - mu0, 'etki': (rho - mu0) / sd0 if sd0 > 0 else None,
              'GA_fisher_z': [math.tanh(z - 1.959964 * se), math.tanh(z + 1.959964 * se)],
              'bootstrap': bootstrap_7(dk, nk, mu0, sd0, tohum.rng([7, 9000 + kol] + list(ek))),
              'sure_tablosu': tablo}
        if kol == 1:
            # md. 66z-5: §2 "69, 70, 74, 2'nin sıradaki yeri" = kol 1 (114 sûre) içinde D_s'ye ve n_s'ye göre artan ortalama sıra.
            sira = ort_sira(dk) / 2.0
            nsira = ort_sira(nk) / 2.0
            ks['kesif_sira'] = [{'sure': s, 'D_sira_artan': float(sira[sl.index(s)]),
                                 'n_sira_artan': float(nsira[sl.index(s)]), 'S': S} for s in KESIF[7] if s in sl]
        ks['sure_s'] = round(time.time() - t0, 2)
        sonuc[str(kol)] = ks
    return sonuc


# ----------------------------------------------------------------------------------------------------------------
# 427 / 466 betimleme (§4, §5; analitik, p yok; yalnız ana sınıf)
# ----------------------------------------------------------------------------------------------------------------
def betimle_427_466(korpus):
    sl = sorted(korpus)
    tab = []
    for s in sl:
        seq = korpus[s]['ana']
        c = np.array(list(Counter(seq.tolist()).values()), dtype=np.float64)
        p = c / c.sum()
        H = float(-(p * np.log2(p)).sum())
        tab.append({'sure': s, 'n': int(len(seq)), 'H_log2': H + 0.0, 'sinif': int(len(c)),
                    'baskin_pay': float(c.max() / c.sum())})
    x = np.log([r['n'] for r in tab])
    y = np.array([r['H_log2'] for r in tab])
    A = np.vstack([np.ones_like(x), x]).T
    beta, *_ = np.linalg.lstsq(A, y, rcond=None)
    art = y - A @ beta
    sira = ort_sira(art) / 2.0
    for r, e, k in zip(tab, art, sira):
        r['artik'] = float(e)
        r['artik_sira_artan'] = float(k)
    return {'durum': 'koşulmadı (md. 66i); doğrulama yeri kontrol korpusu (md. 53d); p verilmez',
            'regresyon': {'sabit': float(beta[0]), 'egim_log_n': float(beta[1])}, 'sure_tablosu': tab,
            'ozel': [r for r in tab if r['sure'] in (20, 21, 23)]}


# ----------------------------------------------------------------------------------------------------------------
# Hüküm (§1.6, md. 66p, 66u C2–C3)
# ----------------------------------------------------------------------------------------------------------------
def hukum(aday, kollar_sonuc):
    if aday == 509:
        k0 = kollar_sonuc['0']['en_uzun']
        return {'p': k0['p'], 'hukum': 'desteklendi' if k0['p'] <= ESIK else 'desteklenmedi',
                'not': '509 kırılgan olamaz (§10.7; md. 66h kolları betimleme)'}

    def ozet(k):
        if aday in (114, 1042):
            x = k['deger']
            return x['p'], x['ham_fark'] < 0
        if aday == 7:
            return k['p'], k['rho'] < 0
        return k['p'], k['ham_fark'] > 0
    p0, _ = ozet(kollar_sonuc['0'])
    if p0 > ESIK:
        return {'p': p0, 'hukum': 'desteklenmedi'}
    tetik = []
    for kol, k in kollar_sonuc.items():
        if not kol.isdigit() or kol == '0' or k.get('tur') != 'duyarlilik':
            continue
        p, isaret = ozet(k)
        if not isaret or p > ESIK:
            tetik.append({'kol': int(kol), 'p': p, 'isaret_hipotez_yonunde': bool(isaret)})
    return {'p': p0, 'hukum': 'kırılgan' if tetik else 'desteklendi', 'tetikleyen_kollar': tetik}


def tumu(korpus, B, tohum, ek=()):
    R = {'7': aday_7(korpus, B, tohum, ek), '114': aday_midp(114, korpus, B, tohum, ek),
         '509': aday_midp(509, korpus, B, tohum, ek), '1018': aday_1018(korpus, B, tohum, ek),
         '1042': aday_midp(1042, korpus, B, tohum, ek), '427_466': betimle_427_466(korpus)}
    R['hukumler'] = {a: hukum(int(a), R[a]) for a in ('7', '114', '509', '1018', '1042')}
    R['hukumler']['427'] = R['hukumler']['466'] = {'hukum': 'koşulmadı (md. 66i)'}
    return R


def elenenler_yaz(korpus, elenen, R, yol):
    out = {'ayet': elenen, 'sure': {}}
    for a in ('7', '114', '509', '1018', '1042'):
        for kol, k in R[a].items():
            if kol.isdigit():
                out['sure'][a + '/kol' + kol] = k['disarida']
    json.dump(out, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ================================================================================================================
# YAPAY KİP (md. 66j-23)
# ================================================================================================================
def markov_dizi(n, K, kalici, rng, duragan=True):
    P = rng.dirichlet(np.ones(K), size=K)
    P = (1 - kalici) * P + kalici * np.eye(K)
    w, v = np.linalg.eig(P.T)
    pi = np.abs(np.real(v[:, np.argmin(abs(w - 1))])); pi = pi / pi.sum()
    x = np.empty(n, dtype=np.int64)
    x[0] = rng.choice(K, p=pi) if duragan else 0
    u = rng.random(n)
    cP = np.cumsum(P, axis=1)
    for t in range(1, n):
        x[t] = min(np.searchsorted(cP[x[t - 1]], u[t]), K - 1)
    return x


def yapay_korpus_null(rng, S=100, dondur=False):
    """Null-yalnız: S sûre, uzunluk U{3..200}, sûre başına rastgele Markov (K ∈ 2..8, kalıcılık U(0, 0,8))."""
    k = {}
    for s in range(1, S + 1):
        n = int(rng.integers(3, 201))
        x = markov_dizi(n, int(rng.integers(2, 9)), float(rng.uniform(0, 0.8)), rng)
        if dondur:
            x = np.roll(x, -int(rng.integers(0, n)))     # 1018 ana null'u için kesin değişmez (döngüsel) veri
        k[s] = {'ayet': list(range(1, n + 1)), 'ana': x, 'ham': x, 'nm': x}
    return k


def yapay_kalibrasyon(B, tekrar, log):
    """(ii) Her ana test için kol-0 biçiminde (keşif dışlaması yok; 100 yapay sûre) p dağılımı; α=0,05 ret oranı."""
    sonuc = {}
    tests = {
        '7': lambda k, t, r: aday_7(k, B, t, (77, r), kollar=[dict(KOL_7[0], dis=set())])['0']['p'],
        '114': lambda k, t, r: aday_midp(114, k, B, t, (77, r), kollar=[dict(KOL_114[0], dis=set())])['0']['deger']['p'],
        '509': lambda k, t, r: aday_midp(509, k, B, t, (77, r), kollar=[dict(KOL_509[0], dis=set())])['0']['en_uzun']['p'],
        '1018': lambda k, t, r: aday_1018(k, B, t, (77, r), kollar=[dict(KOL_1018[0], dis=set())])['0']['p'],
        # 1018 (md. 66y) blok yapılı, döndürülmemiş durağan Markov veride (S1; md. 66x ölçütü: ret ≤ 0,075)
        '1018_S1_blok_kalici_markov': lambda k, t, r: aday_1018(k, B, t, (79, r), kollar=[dict(KOL_1018[0], dis=set())])['0']['p'],
        '1042': lambda k, t, r: aday_midp(1042, k, B, t, (77, r), kollar=[dict(KOL_1042[0], dis=set())])['0']['deger']['p'],
        # kol 2 (bağımsız permütasyon) — iid veride
        '114_kol2': lambda k, t, r: aday_midp(114, k, B, t, (78, r), kollar=[dict(KOL_114[2], dis=set())])['2']['deger']['p'],
        '509_kol2_runs': lambda k, t, r: aday_midp(509, k, B, t, (78, r), kollar=[dict(KOL_509[2], dis=set())])['2']['runs']['p'],
        '1018_kol2': lambda k, t, r: aday_1018(k, B, t, (78, r), kollar=[dict(KOL_1018[2], dis=set())])['2']['p'],
        '1042_kol2': lambda k, t, r: aday_midp(1042, k, B, t, (78, r), kollar=[dict(KOL_1042[2], dis=set())])['2']['deger']['p'],
    }
    ps = {a: [] for a in tests}
    t0 = time.time()
    for r in range(tekrar):
        grng = np.random.default_rng([555, r])
        k_m = yapay_korpus_null(grng)
        k_d = yapay_korpus_null(np.random.default_rng([556, r]), dondur=True)
        k_iid = {}
        irng = np.random.default_rng([557, r])
        for s in range(1, 101):
            n = int(irng.integers(3, 201))
            x = irng.integers(0, int(irng.integers(2, 9)), size=n)
            k_iid[s] = {'ayet': list(range(1, n + 1)), 'ana': x, 'ham': x, 'nm': x}
        tohum = TohumKaydi()
        for a, f in tests.items():
            veri = k_d if a == '1018' else (k_iid if 'kol2' in a else k_m)   # '1018_S1_blok_kalici_markov' → k_m
            ps[a].append(f(veri, tohum, r))
        if r % 20 == 0:
            log('  kalibrasyon tekrar %d/%d (%.0f s)' % (r, tekrar, time.time() - t0))
    for a, v in ps.items():
        v = np.array(v)
        ret = float((v <= 0.05).mean())
        se = math.sqrt(0.05 * 0.95 / len(v))
        sonuc[a] = {'tekrar': len(v), 'B': B, 'ret_orani_0.05': ret, 'ret_orani_0.10': float((v <= 0.10).mean()),
                    'ret_orani_0.01': float((v <= 0.01).mean()), 'p_ort': float(v.mean()),
                    'binom_se_0.05': se, 'p_ler': [float(x) for x in v]}
    return sonuc


def yapay_degiskenlik(log):
    """(i) Ana istatistiklerin her null altında değişkenliği + ana null'un sabitledikleri."""
    rng = np.random.default_rng([600])
    korp = yapay_korpus_null(rng)
    tohum = TohumKaydi()
    out = {}
    # sabitlenenler: çift koruyan karıştırma
    kontrol = {'sinif_sayilari': 0, 'gecis_sayilari': 0, 'ilk_son': 0, 'kosu_sayisi': 0, 'ardisik_ayni_cift': 0,
               'baskin_disi_kusak(509 runs)': 0, 'baskin_disi_bitisik_cift': 0, 'k2_pencere_cesitliligi': 0}
    toplam = 0
    k3_degisken, k3_sure = 0, 0
    for s, d in korp.items():
        x = d['ana']
        if len(x) < 3:
            continue
        X = ae_karistir(ae_hazirla(x), 300, tohum.rng([600, s]))
        toplam += 1
        Kx = int(x.max()) + 1
        cnt = lambda y: np.bincount(y, minlength=Kx)
        tr = lambda y: np.bincount(y[:-1] * Kx + y[1:], minlength=Kx * Kx)
        runs = lambda y: 1 + int((y[1:] != y[:-1]).sum())
        dom = baskin_siniflar(x)
        nd = lambda y: ~np.isin(y, dom)
        ndk = lambda y: int(nd(y)[0]) + int((nd(y)[1:] & ~nd(y)[:-1]).sum())
        ndc = lambda y: int((nd(y)[1:] & nd(y)[:-1]).sum())
        ok = {k: True for k in kontrol}
        for y in X:
            ok['sinif_sayilari'] &= bool((cnt(y) == cnt(x)).all())
            ok['gecis_sayilari'] &= bool((tr(y) == tr(x)).all())
            ok['ilk_son'] &= bool(y[0] == x[0] and y[-1] == x[-1])
            ok['kosu_sayisi'] &= runs(y) == runs(x)
            ok['ardisik_ayni_cift'] &= int((y[1:] == y[:-1]).sum()) == int((x[1:] == x[:-1]).sum())
            ok['baskin_disi_kusak(509 runs)'] &= ndk(y) == ndk(x)
            ok['baskin_disi_bitisik_cift'] &= ndc(y) == ndc(x)
            ok['k2_pencere_cesitliligi'] &= int(st1042(y[None], 2)[0]) == int(st1042(x[None], 2)[0])
        for k in kontrol:
            kontrol[k] += int(ok[k])
        if len(x) >= 3:
            k3_sure += 1
            k3_degisken += int(np.unique(st1042(X, 3)).size > 1)
    out['ana_null_sabitledikleri'] = {'sure': toplam, 'her_cekimde_korunan_sure_sayisi': kontrol,
                                      'k3_pencere_degisken_sure': k3_degisken, 'k3_sure': k3_sure}
    log('  sabitlenenler: %s' % kontrol)
    # değişkenlik: her ana istatistik × her null
    B = 500
    deg = {}
    for ad, aday, spec, sec in [
        ('114 kol0 (çift koruyan)', 114, dict(KOL_114[0], dis=set()), 0),
        ('114 kol2 (bağımsız perm)', 114, dict(KOL_114[2], dis=set()), 0),
        ('509 kol0 en uzun (çift koruyan)', 509, dict(KOL_509[0], dis=set()), 0),
        ('509 kol0 runs (çift koruyan) — sabit beklenir', 509, dict(KOL_509[0], dis=set()), 1),
        ('509 kol2 en uzun (bağımsız perm)', 509, dict(KOL_509[2], dis=set()), 0),
        ('509 kol2 runs (bağımsız perm)', 509, dict(KOL_509[2], dis=set()), 1),
        ('1018 kol0 (döngüsel)', 1018, dict(KOL_1018[0], dis=set()), 0),
        ('1018 kol2 (bağımsız perm; md. 66s)', 1018, dict(KOL_1018[2], dis=set()), 0),
        ('1018 çift koruyan (md. 66s öncesi kol 2; betimleme)', 1018, dict(KOL_1018[0], dis=set(), null='ae', kol=99), 0),
        ('1042 kol0 (çift koruyan)', 1042, dict(KOL_1042[0], dis=set()), 0),
        ('1042 kol2 (bağımsız perm)', 1042, dict(KOL_1042[2], dis=set()), 0),
    ]:
        uy, degis, korpus_null = 0, 0, None
        for s, d in korp.items():
            x = d['ana']
            if not uygun_mu(aday, spec, x):
                continue
            uy += 1
            obs, dr = sure_cekimleri(aday, s, spec, x, d['ayet'], B, tohum, (601, sec))
            degis += int(np.unique(np.concatenate([[obs[sec]], dr[sec]])).size > 1)
            korpus_null = dr[sec].astype(float) if korpus_null is None else korpus_null + dr[sec]
        deg[ad] = {'uygun_sure': uy, 'degisken_sure': degis,
                   'korpus_toplam_null_sd': float(korpus_null.std()) if korpus_null is not None else None}
        log('  %s: uygun %d, değişken %d, korpus null sd %.3f' % (ad, uy, degis, deg[ad]['korpus_toplam_null_sd'] or 0))
    # 7: sûre etiketi permütasyonu altında ρ* değişkenliği
    r7 = aday_7(korp, 2000, tohum, (602,), kollar=[dict(KOL_7[0], dis=set())])['0']
    deg['7 kol0 (sûre etiketi perm)'] = {'S': r7['S'], 'rho_null_sd': r7['null_sd']}
    out['degiskenlik'] = deg
    return out


def st1018_dogrula(log):
    """md. 66y göstergesinin vektörleştirilmiş hâli (st1018) ile düz başvuru (st1018_tek) bütün kesimlerde aynı mı (yapay)."""
    rng = np.random.default_rng([620])
    say, fark = 0, 0
    for _ in range(3000):
        n = int(rng.integers(6, 40))
        x = markov_dizi(n, int(rng.integers(1, 6)) if rng.random() < 0.05 else int(rng.integers(2, 6)), float(rng.uniform(0, 0.9)), rng)
        sayim = np.bincount(x)
        for (Lm, Pm, mod) in ((3, 3, 'yok'), (5, 5, 'yok'), (3, 3, 'pay')):
            v = st1018(dongu_hepsi(x), sayim, Lm, Pm, mod)
            for k in range(n):
                say += 1
                fark += int(v[k] != st1018_tek(x, k, Lm, Pm, mod))
    log('  1018 gösterge doğrulaması: %d kesim, uyuşmazlık %d' % (say, fark))
    assert fark == 0
    return {'kesim': say, 'uyusmazlik': fark}


def ae_duzgunluk(log):
    """Çift koruyan karıştırmanın düzgünlüğü: küçük dizilerde tam sayım + ki-kare (yapay)."""
    from itertools import permutations
    sonuc = []
    for x in ([0, 1, 0, 2, 1, 1, 0, 2, 0], [0, 0, 1, 2, 0, 1, 1, 2, 2, 0], [1, 0, 2, 0, 1, 2, 2, 1, 0, 3, 1]):
        x = np.array(x)
        hedef = set()
        tr = Counter(zip(x[:-1].tolist(), x[1:].tolist()))
        for p in set(permutations(x.tolist())):
            if p[0] == x[0] and p[-1] == x[-1] and Counter(zip(p[:-1], p[1:])) == tr:
                hedef.add(p)
        N = 200_000
        X = ae_karistir(ae_hazirla(x), N, np.random.default_rng([610, len(x)]))
        c = Counter(map(tuple, X.tolist()))
        disi = [k for k in c if k not in hedef]
        beklenen = N / len(hedef)
        chi = sum((c.get(k, 0) - beklenen) ** 2 / beklenen for k in hedef)
        df = len(hedef) - 1
        # ki-kare üst kuyruk (Wilson–Hilferty yaklaşımı)
        zz = ((chi / df) ** (1 / 3) - (1 - 2 / (9 * df))) / math.sqrt(2 / (9 * df)) if df > 0 else 0
        p = 0.5 * math.erfc(zz / math.sqrt(2)) if df > 0 else 1.0
        sonuc.append({'dizi': x.tolist(), 'gecerli_dizi_sayisi': len(hedef), 'cekim': N, 'gecersiz_cekim': len(disi),
                      'gorulen_farkli': len(c), 'ki_kare': chi, 'df': df, 'p_yaklasik': p})
        log('  düzgünlük: %d geçerli dizi, ki-kare %.1f (df %d), p≈%.3f, geçersiz %d' % (len(hedef), chi, df, p, len(disi)))
    return sonuc


def yapay_ekilmis(B, log):
    """(iii) Ekilmiş etkili yapay korpuslar: her ana test etkiyi yakalıyor mu (kol 0 biçimi, B küçük)."""
    out = {}
    rng = np.random.default_rng([700])
    # 7: kısa sûreler bloklu (yüksek saflık fazlası), uzun sûreler iid → ρ < 0
    k = {}
    for s in range(1, 101):
        n = int(rng.integers(3, 201))
        x = markov_dizi(n, 5, 0.9 if n < 100 else 0.0, rng) if n < 100 else rng.integers(0, 5, size=n)
        k[s] = {'ayet': list(range(1, n + 1)), 'ana': x, 'ham': x, 'nm': x}
    r = aday_7(k, B, TohumKaydi(), (71,), kollar=[dict(KOL_7[0], dis=set())])['0']
    out['7'] = {'rho': r['rho'], 'p': r['p']}
    # 114: çeşitli 6'lı pencere (6 farklı sınıf) + ardından 12'lik homojen koşu; taban Markov
    k = {}
    for s in range(1, 101):
        n = int(rng.integers(40, 201))
        x = markov_dizi(n, 8, 0.3, rng)
        i = int(rng.integers(0, n - 20))
        x[i:i + 6] = rng.permutation(8)[:6]
        x[i + 6:i + 18] = (x[i + 5] + 1) % 8
        k[s] = {'ayet': list(range(1, n + 1)), 'ana': x, 'ham': x, 'nm': x}
    r = aday_midp(114, k, B, TohumKaydi(), (71,), kollar=[dict(KOL_114[0], dis=set())])['0']['deger']
    out['114'] = {'ort_midp': r['ort_midp'], 'p': r['p'], 'S': r['S']}
    # 509: baskın sınıf 0; baskın-dışı ayetler tek uzun kuşakta (karışık sınıflar) + tekil kuşaklar
    k = {}
    for s in range(1, 101):
        n = int(rng.integers(40, 201))
        x = np.zeros(n, dtype=np.int64)
        L = max(6, n // 8)
        i = int(rng.integers(1, n - L - 1))
        x[i:i + L] = rng.integers(1, 5, size=L)
        bos = [j for j in range(1, n - 1) if not (i - 1 <= j <= i + L)]
        for j in rng.choice(bos, size=min(len(bos), max(3, n // 15)), replace=False):
            if x[j - 1] == 0 and x[j + 1] == 0:
                x[j] = int(rng.integers(1, 5))
        k[s] = {'ayet': list(range(1, n + 1)), 'ana': x, 'ham': x, 'nm': x}
    r = aday_midp(509, k, B, TohumKaydi(), (71,), kollar=[dict(KOL_509[0], dis=set())])['0']['en_uzun']
    out['509'] = {'ort_midp': r['ort_midp'], 'p': r['p'], 'S': r['S']}
    # 1018: sûrelerin %30'u önceki kısımda olmayan yeni sınıfa 4–6 ayetlik son blokla biter
    k = {}
    for s in range(1, 101):
        n = int(rng.integers(10, 201))
        x = markov_dizi(n, 5, 0.5, rng)
        if rng.random() < 0.3:
            L = int(rng.integers(4, 7))
            x[-L:] = 5
        k[s] = {'ayet': list(range(1, n + 1)), 'ana': x, 'ham': x, 'nm': x}
    r = aday_1018(k, B, TohumKaydi(), (71,), kollar=[dict(KOL_1018[0], dis=set())])['0']
    out['1018'] = {'G': r['G'], 'null_ort': r['null_ort'], 'p': r['p'], 'S': r['uygun_sure']}
    # 1042: 4 sınıfın rastgele permütasyonlarının ardışık eklenmesi (+ ara koşular) → 4'lük pencerede fazla çeşitlilik
    k = {}
    for s in range(1, 101):
        parca = []
        for _ in range(int(rng.integers(3, 40))):
            parca.extend(rng.permutation(4).tolist())
            if rng.random() < 0.3:
                parca.extend([parca[-1]] * int(rng.integers(1, 4)))
        x = np.array(parca, dtype=np.int64)
        k[s] = {'ayet': list(range(1, len(x) + 1)), 'ana': x, 'ham': x, 'nm': x}
    r = aday_midp(1042, k, B, TohumKaydi(), (71,), kollar=[dict(KOL_1042[0], dis=set())])['0']['deger']
    out['1042'] = {'ort_midp': r['ort_midp'], 'p': r['p'], 'S': r['S']}
    for a, v in out.items():
        log('  ekilmiş %s: %s' % (a, v))
    return out


def yapay_kuran_bicimli(rng):
    """Süre tahmini ve uçtan uca kuru koşu için 114 sûrelik yapay korpus (gerçek uzunluklar KULLANILMAZ):
    uzunluklar log-normal, [3, 286] kırpılmış, toplam ≈ 6236; sûre 2 ≥ 210 (1042 kol 1 maskesi sınansın diye).
    Sınıflar Markov; ham / nm türevleri yapay; 20 mukattaa konumu bayraklı."""
    n = np.clip(np.round(np.exp(rng.normal(3.3, 1.0, size=114))), 3, 286).astype(int)
    n = np.clip(np.round(n * 6236 / n.sum()), 3, 286).astype(int)
    n[1] = max(n[1], 250)
    etik = ['N', 'A', 'R', 'H', 'ب', 'د', 'ق', 'ل', 'ط', 'ع']
    kayit = []
    for s in range(1, 115):
        x = markov_dizi(int(n[s - 1]), int(rng.integers(2, 9)), float(rng.uniform(0.3, 0.9)), rng)
        for a in range(1, int(n[s - 1]) + 1):
            ana = etik[x[a - 1]]
            ham = 'ٓ' if (ana == 'A' and rng.random() < 0.1) else ana
            nm = ('Nm' if rng.random() < 0.1 else 'Nn') if ana == 'N' else ana
            kayit.append({'k': [s, a], 'ana': ana, 'ham': ham, 'nm': nm, 'mukattaa': (s, a) in MUKATTAA})
    return kayit


def yapay_kip(args):
    ortam = ortam_kontrol()
    satirlar = []

    def log(m):
        print(m, flush=True)
        satirlar.append(m)
    log('U08 YAPAY KİP — gerçek veri açılmadı. numpy %s, python %s' % (ortam['numpy'], ortam['python']))
    J = {'ortam': ortam, 'not': 'Yalnız yapay veri. tablolar/u08_sinif.json okunmadı.'}
    t = time.time()
    log('[0] çift koruyan karıştırma düzgünlüğü (tam sayım)')
    J['ae_duzgunluk'] = ae_duzgunluk(log)
    J['st1018_dogrulama'] = st1018_dogrula(log)
    log('[0b] parmak izi denetimi (sahte dosyalarla; md. 67b)')
    J['parmak_sinamasi'] = parmak_sinama(log)
    log('[i] değişkenlik ve sabitlenenler')
    J['degiskenlik'] = yapay_degiskenlik(log)
    log('[iii] ekilmiş etki (B = 2.000)')
    J['ekilmis'] = yapay_ekilmis(2000, log)
    log('[iv] uçtan uca kuru koşu + süre (yapay Kur\'an biçimli korpus, B = %d)' % args.b_sure)
    kay = yapay_kuran_bicimli(np.random.default_rng([800]))
    korpus, kod, elenen = korpus_kur(kay)
    tohum = TohumKaydi()
    t1 = time.time()
    R = tumu(korpus, args.b_sure, tohum, (88,))
    sure = time.time() - t1
    kol_sureleri = {a + '/kol' + k: v['sure_s'] for a in ('7', '114', '509', '1018', '1042')
                    for k, v in R[a].items() if k.isdigit()}
    olcek = B_KOSU / args.b_sure
    J['kuru_kosu'] = {'B': args.b_sure, 'toplam_s': sure, 'kol_sureleri_s': kol_sureleri,
                      'tahmin_420000_s': sure * olcek, 'tahmin_420000_saat': sure * olcek / 3600,
                      'not': 'doğrusal ekstrapolasyon (× %.1f); bootstrap ve kovaryans maliyeti de dahil' % olcek,
                      'hukumler_yapay': R['hukumler'], 'tohum_sayisi': len(tohum.goruldu),
                      'ornek_sonuclar': {a: {k: {kk: vv for kk, vv in v.items()
                                                  if kk not in ('sure_tablosu', 'disarida')}
                                              for k, v in R[a].items() if k.isdigit()}
                                          for a in ('7', '114', '509', '1018', '1042')}}
    log('  kuru koşu %.1f s (B=%d) → B=420.000 tahmini %.2f saat' % (sure, args.b_sure, sure * olcek / 3600))
    for k, v in kol_sureleri.items():
        log('    %s: %.1f s' % (k, v))
    log('[ii] kalibrasyon (B = %d, tekrar %d)' % (args.b_kal, args.tekrar))
    J['kalibrasyon'] = yapay_kalibrasyon(args.b_kal, args.tekrar, log)
    for a, v in J['kalibrasyon'].items():
        log('  %s: ret(0,05) = %.3f (se %.3f), ret(0,10) = %.3f, ret(0,01) = %.3f, ort p = %.3f'
            % (a, v['ret_orani_0.05'], v['binom_se_0.05'], v['ret_orani_0.10'], v['ret_orani_0.01'], v['p_ort']))
    J['toplam_sure_s'] = time.time() - t
    os.makedirs(os.path.join(KOK, 'ciktilar'), exist_ok=True)
    json.dump(J, open(os.path.join(KOK, 'ciktilar', 'u08_yapay.json'), 'w', encoding='utf-8'), ensure_ascii=False,
              indent=1, default=lambda o: o.tolist() if hasattr(o, 'tolist') else str(o))
    open(os.path.join(KOK, 'ciktilar', 'u08_yapay.txt'), 'w', encoding='utf-8').write('\n'.join(satirlar) + '\n')
    log('yazıldı: ciktilar/u08_yapay.json, ciktilar/u08_yapay.txt')


# ================================================================================================================
# GERÇEK KOŞU (Seviye 3) — U08_KOSU_ONAYI=evet şart
# ================================================================================================================
def sha(yol):
    return hashlib.sha256(open(yol, 'rb').read()).hexdigest()


def parmak_denetle(yol, kok):
    """md. 67b: donmuş SHA-256'lar ve numpy sürümü; herhangi biri tutmazsa sys.exit (veri okunmadan önce çağrılır)."""
    if not os.path.exists(yol):
        sys.exit('HATA: parmak izi dosyası yok: %s' % yol)
    P = json.load(open(yol, encoding='utf-8'))
    hatalar = []
    if P.get('numpy') != np.__version__:
        hatalar.append('numpy sürümü %s ≠ donmuş %s' % (np.__version__, P.get('numpy')))
    for rel, beklenen in sorted(P['dosyalar'].items()):
        tam = os.path.join(kok, rel)
        if not os.path.exists(tam):
            hatalar.append('dosya yok: %s' % rel)
        elif sha(tam) != beklenen:
            hatalar.append('SHA tutmuyor: %s' % rel)
    if hatalar:
        sys.exit('HATA: parmak izi denetimi başarısız (md. 67b):\n  ' + '\n  '.join(hatalar))
    return P


def parmak_sinama(log):
    """--yapay: sahte parmak dosyasıyla denetimin geçtiğini / durduğunu gösterir (gerçek dosyalara dokunmaz)."""
    import tempfile
    sonuc = {}
    with tempfile.TemporaryDirectory() as d:
        for ad, icerik in (('a.txt', 'bir'), ('alt/b.json', '{"x": 1}')):
            os.makedirs(os.path.dirname(os.path.join(d, ad)), exist_ok=True)
            open(os.path.join(d, ad), 'w', encoding='utf-8').write(icerik)
        dogru = {'numpy': np.__version__, 'dosyalar': {'a.txt': sha(os.path.join(d, 'a.txt')),
                                                       'alt/b.json': sha(os.path.join(d, 'alt/b.json'))}}
        vakalar = {
            'dogru': dogru,
            'sha_bozuk': {**dogru, 'dosyalar': {**dogru['dosyalar'], 'a.txt': '0' * 64}},
            'numpy_farkli': {**dogru, 'numpy': '0.0.0'},
            'dosya_eksik': {**dogru, 'dosyalar': {**dogru['dosyalar'], 'yok.json': '0' * 64}},
        }
        for ad, P in vakalar.items():
            yol = os.path.join(d, 'parmak_%s.json' % ad)
            json.dump(P, open(yol, 'w', encoding='utf-8'))
            try:
                parmak_denetle(yol, d)
                sonuc[ad] = 'geçti'
            except SystemExit as e:
                sonuc[ad] = 'durdu: ' + str(e).splitlines()[-1].strip()
        try:
            parmak_denetle(os.path.join(d, 'olmayan.json'), d)
            sonuc['parmak_dosyasi_yok'] = 'geçti'
        except SystemExit:
            sonuc['parmak_dosyasi_yok'] = 'durdu'
    assert sonuc['dogru'] == 'geçti' and all(v.startswith('durdu') for k, v in sonuc.items() if k != 'dogru'), sonuc
    for k, v in sonuc.items():
        log('  parmak sınaması %s: %s' % (k, v))
    return sonuc


def kos_kip():
    if os.environ.get('U08_KOSU_ONAYI') != 'evet':
        sys.exit('HATA: gerçek koşu Seviye 3 onayı ister. U08_KOSU_ONAYI=evet ortam değişkeni olmadan --kos çalışmaz.')
    ortam = ortam_kontrol()
    donmus = parmak_denetle(PARMAK, KOK)            # md. 67b: veri okunmadan önce; tutmazsa durur
    parmak = {'u08_parmak.json': sha(PARMAK), 'u08_kontrol.py': sha(os.path.abspath(__file__)), 'u08_sinif.json': sha(SINIF_TABLO),
              'u08_sinif.py': sha(os.path.join(KOK, 'betikler', 'u08_sinif.py')), 'ONKAYIT_U08.md': sha(ONKAYIT)}
    kayit = json.load(open(SINIF_TABLO, encoding='utf-8'))
    assert len(kayit) == 6236
    korpus, kod, elenen = korpus_kur(kayit)
    tohum = TohumKaydi()
    t = time.time()
    R = tumu(korpus, B_KOSU, tohum)
    R['ortam'] = ortam
    R['parmak_izleri'] = parmak
    R['donmus_parmak'] = donmus
    R['B'] = B_KOSU
    R['esik'] = ESIK
    R['tohum_sayisi'] = len(tohum.goruldu)
    R['sure_s'] = time.time() - t
    R['notlar'] = {
        '1.8': '7, 427, 466 aynı korpus niceliğinin yüzleri; 114, 509, 1042 aynı sûre içi dizileri kullanır; p\'leri bağımsız kanıt sayılmaz.',
        'sabitlenen_114': 'Ana null koşu sayısını ve ardışık aynı-sınıf çift sayısını sabitler; pencereyi izleyen koşu değişkendir.',
        'sabitlenen_509': 'Ana null baskın-dışı kuşak sayısını (runs), baskın-dışı bitişik çift sayısını, ilk / son sembolü sabitler.',
        'sabitlenen_1042': 'Ana null ardışık aynı-sınıf çift sayısını sabitler (k = 2 tamamen, k = 3 kısmen); k = 4 oranı değişkendir.',
        '1018_H0': 'Ana null (döngüsel kaydırma, md. 66y): H0 = sûrenin sınıf dizisinin dağılımı döngüsel kaydırmaya göre değişmez (döngüsel değiştirilebilirlik); bu altında kesin, sûre sonu etkisi olmayan durağan süreçte yaklaşık.',
        '509': '509 hiçbir koşulda kırılgan olamaz (§10.7).'}
    os.makedirs(os.path.join(KOK, 'ciktilar'), exist_ok=True)
    json.dump(R, open(os.path.join(KOK, 'ciktilar', 'u08_kosu.json'), 'w', encoding='utf-8'), ensure_ascii=False,
              indent=1, default=lambda o: o.tolist() if hasattr(o, 'tolist') else str(o))
    elenenler_yaz(korpus, elenen, R, os.path.join(KOK, 'tablolar', 'elenenler_u08.json'))
    with open(os.path.join(KOK, 'ciktilar', 'u08_kosu.txt'), 'w', encoding='utf-8') as f:
        f.write('U08 gerçek koşu — B = %d, eşik = %.7f, numpy %s\n' % (B_KOSU, ESIK, ortam['numpy']))
        for a, h in R['hukumler'].items():
            f.write('%s: %s\n' % (a, json.dumps(h, ensure_ascii=False)))
        f.write('parmak izleri: %s\n' % json.dumps(parmak))
    print('koşu bitti; ciktilar/u08_kosu.json yazıldı')


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--yapay', action='store_true')
    g.add_argument('--kos', action='store_true')
    ap.add_argument('--b-kal', type=int, default=2000)
    ap.add_argument('--tekrar', type=int, default=200)
    ap.add_argument('--b-sure', type=int, default=30000)
    a = ap.parse_args()
    if a.kos:
        kos_kip()
    else:
        yapay_kip(a)


if __name__ == '__main__':
    main()
