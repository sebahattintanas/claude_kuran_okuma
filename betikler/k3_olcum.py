# -*- coding: utf-8 -*-
"""k3_olcum.py — K-3 / H1-k2 birleşik ön-kaydı ölçüm betiği. İSKELET, sürüm 0 (notlar/ONKAYIT_K3_H1k2.md sürüm 0). DONDURULMADI.

Üç ölçü (ön-kayıt §4) dizi düzeyinde tanımlıdır; aynı işlevler yapay ve gerçek kipte kullanılır:
  ölçü 1  sûre düzeyi fazla-yayılım: H1 istatistiği V = Σ n_s (p_s − p̄)² / Σ n_s; null tabaka içi ayet permütasyonu
          (esma_h14 tabakali_perm / uygula mantığı aynen); ana T1 = c² = (V − μ₀) / p̄²  (seyreltme-değişmez);
          betimleme: ρ̂ = (V − μ₀) / (p̄(1 − p̄)) (H1 kontrolünün ölçüsü), z = (V − μ₀) / sd₀.
  ölçü 2  derece-düzeltilmiş birlikte-geçiş merkezliliği: D = merkezin ayetlerinde (merkez kelimeleri çıkarılarak) geçen
          farklı içerik lemması sayısı; null merkezin ayet kümesinin (sûre × uzunluk üçlüğü) hücreleri içinde permütasyonu;
          ana T2 = log(D / ort D_null); betimleme z2.
  ölçü 3  aralık kümelenmesi: sûre içi ardışık geçişler arası aralıkların log ortalaması Ḡ; null sûre içi permütasyon
          (sûre sayıları sabit); ana T3 = ort Ḡ_null − Ḡ (büyük = daha kümeli); betimleme z3.
Sıra p'si: p = (#{X ∈ havuz : T_X ≥ T_m − tol} + 1) / (K + 1); tol = 1e-9·max(1, |T_m|) (eşitlik merkez aleyhine);
karar kesirli aritmetikle: p ≤ 0,05/3 ⇔ 60·(r + 1) ≤ K + 1.

KİPLER
  --yapay   Yalnız sentetik derlem (Kur'an verisi OKUNMAZ). Kalibrasyon: null altında sıra p'sinin dağılımı ve gömülü etkide güç.
            Çıktı ciktilar/k3/yapay_kalibrasyon.json.
  --kos     GERÇEK KOŞU. Şartlar: ortam K3_KOSU_ONAYI=evet; tablolar/k3_parmak.json var ve içindeki bütün SHA'lar tutuyor;
            numpy sürümü tutuyor; çıktı dosyası yok. Sürüm 0'da gerçek veri yükleyici BİLEREK yazılmadı (gercek_veri()
            NotImplementedError) — ön-kayıt açık noktaları kapanmadan yazılmaz.
Çalıştırma: depo kökünden  PYTHONHASHSEED=0 python3 betikler/k3_olcum.py --yapay
"""
import sys, os, json, time, math, hashlib, platform
from fractions import Fraction
from pathlib import Path
import numpy as np
import scipy
from scipy import sparse
from scipy.stats import kstest

DEPO = Path(__file__).resolve().parents[1]
YAPAY, KOS = '--yapay' in sys.argv, '--kos' in sys.argv
assert YAPAY != KOS, 'tam olarak biri: --yapay | --kos'
TOHUM = [20261207, 71]
ESIK = Fraction(1, 20) / 3                     # 0,05 / 3 (md. 71m)
BETIK_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
SURUM = dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)

# ============================================================ ortak araçlar (esma_h14 §2 mantığı aynen)
def tabakali_perm(tabaka, B, rng):
    taban = np.argsort(tabaka, kind='stable'); ts = tabaka[taban].astype(float)
    Pm = np.argsort(ts[None, :] + rng.random((B, len(tabaka))), axis=1)
    return taban, Pm
def uygula(etiket, taban, Pm):
    out = np.empty((Pm.shape[0], len(etiket)), dtype=etiket.dtype)
    out[:, taban] = etiket[taban][Pm]
    return out
def parti(P, B):
    while P > 0:
        b = min(B, P); yield b; P -= b
def bas_ns(sure):
    assert (np.diff(sure) >= 0).all()
    bas = np.r_[0, np.where(np.diff(sure) != 0)[0] + 1]
    return bas, np.diff(np.r_[bas, len(sure)]).astype(float)
def h1_stat(Y, bas, n_s, pbar):
    k = np.add.reduceat(Y, bas, axis=-1); p = k / n_s
    return (n_s * (p - pbar) ** 2).sum(axis=-1) / n_s.sum()

# ============================================================ ölçüler
def olcu1(y, sure, tab, P, rng):
    y = y.astype(float); assert 0 < y.sum() < len(y)
    bas, n_s = bas_ns(sure); pbar = y.sum() / len(y)
    V = float(h1_stat(y, bas, n_s, pbar)); nul = []
    for b in parti(P, 250):
        taban, Pm = tabakali_perm(tab, b, rng); nul.append(h1_stat(uygula(y, taban, Pm), bas, n_s, pbar))
    nul = np.concatenate(nul); mu, sd = float(nul.mean()), float(nul.std(ddof=0))
    return dict(T=(V - mu) / pbar ** 2, rho=(V - mu) / (pbar * (1 - pbar)), z=(V - mu) / sd if sd > 0 else float('nan'),
                V=V, mu0=mu, sd0=sd, pbar=pbar)

def olcu2(sec, Cp, hucre, P, rng, haric=()):
    """sec: bool[N] merkezin ayetleri; Cp: csr (N × L) içerik lemması varlığı (0/1), merkez kelimeleri çıkarılmış ya da
    haric = merkezin kendi sütunları (lemma merkezde o sütun komşu sayılmaz); hucre: int[N] (sûre × uzunluk üçlüğü;
    uzunluk = merkez kelimeleri çıkarılmış içerik token sayısı)."""
    haric = list(haric)
    def say(M):
        n = np.diff(M.indptr).astype(float)
        if haric: n -= (M[:, haric] > 0).sum(axis=1).A.ravel()
        return n
    D = float(say(sparse.csr_matrix(sec.astype(np.float32)[None, :]) @ Cp)[0]); nul = []
    for b in parti(P, 250):
        taban, Pm = tabakali_perm(hucre, b, rng); Yp = uygula(sec, taban, Pm)
        nul.append(say(sparse.csr_matrix(Yp.astype(np.float32)) @ Cp))
    nul = np.concatenate(nul); mu, sd = nul.mean(), nul.std(ddof=0)
    return dict(T=math.log(D / mu), z=(D - mu) / sd if sd > 0 else float('nan'), D=D, mu0=float(mu))

def _gbar(pos, sure):
    d = np.diff(pos); ayni = sure[pos[1:]] == sure[pos[:-1]]
    g = d[ayni]
    return (float(np.log(g).mean()), int(len(g))) if len(g) else (float('nan'), 0)
def olcu3(y, sure, P, rng, en_az_aralik=5):
    pos = np.flatnonzero(y); G, m = _gbar(pos, sure)
    if m < en_az_aralik: return dict(T=float('nan'), z=float('nan'), aralik=m)
    nul = []
    for b in parti(P, 250):
        taban, Pm = tabakali_perm(sure, b, rng); Yp = uygula(y.astype(bool), taban, Pm)
        for r in Yp: nul.append(_gbar(np.flatnonzero(r), sure)[0])
    nul = np.array(nul); mu, sd = np.nanmean(nul), np.nanstd(nul)
    return dict(T=float(mu - G), z=float((mu - G) / sd) if sd > 0 else float('nan'), Gbar=G, aralik=m)

def sira_p(T_m, T_havuz):
    T_h = np.asarray([t for t in T_havuz if np.isfinite(t)], float)
    tol = 1e-9 * max(1.0, abs(T_m)); r = int((T_h >= T_m - tol).sum()); K = len(T_h)
    return dict(r=r, K=K, p=(r + 1) / (K + 1), esik_gecer=Fraction(r + 1, K + 1) <= ESIK)

def havuz_R4(v_m, dp_m, v, dp, aday, hedef, dp_tavan=0.10, v_alt=20, kmax=80):
    """md. 71l kuralı (k3_havuz.py ile aynı): v ≥ 20, |ΔDP| ≤ tavan, t_v = 0,25·1,25^k log-simetrik, ilk k ki K ≥ hedef."""
    el = [j for j in aday if v[j] >= v_alt and abs(dp[j] - dp_m) <= dp_tavan]
    for k in range(kmax + 1):
        tv = .25 * 1.25 ** k
        h = [j for j in el if v_m / (1 + tv) <= v[j] <= v_m * (1 + tv)]
        if len(h) >= hedef: return h, k
    return None, None

# ============================================================ gerçek kip koruması
def kos_kip():
    assert os.environ.get('K3_KOSU_ONAYI') == 'evet', 'gerçek koşu için K3_KOSU_ONAYI=evet gerekir (Seviye 3 kullanıcı kararı)'
    pf = DEPO / 'tablolar/k3_parmak.json'
    assert pf.exists(), 'tablolar/k3_parmak.json yok — ön-kayıt dondurulmadı; gerçek koşu yapılamaz'
    parmak = json.load(open(pf, encoding='utf-8'))
    for yol, h in parmak['dosyalar'].items():
        g = hashlib.sha256(open(DEPO / yol, 'rb').read()).hexdigest()
        assert g == h, 'SHA uyuşmuyor: %s' % yol
    assert np.__version__ == parmak['numpy'], 'numpy sürümü uyuşmuyor'
    cikti = DEPO / 'ciktilar/k3/k3_sonuc.json'
    assert not cikti.exists(), 'çıktı zaten var (tek koşu)'
    gercek_veri()

def gercek_veri():
    raise NotImplementedError('sürüm 0: gerçek veri yükleyici ön-kayıt açık noktaları kapanmadan yazılmaz (ONKAYIT_K3_H1k2 §14)')

# ============================================================ yapay kip: sentetik derlem
def sentetik_derlem(tohum, L=3000):
    """Kur'an verisi OKUMAZ. 114 'sûre', ~6200 ayet; lemma oranı = Zipf taban × sûre çarpanı Gamma(a_l) × blok çarpanı Gamma(b_l).
    a_l, b_l lemmadan lemmaya değişir ve sıklıktan BAĞIMSIZDIR (null altında merkez ve havuz değiştirilebilir)."""
    rng = np.random.default_rng(TOHUM + [900, tohum])
    ns = np.clip(np.round(np.exp(rng.normal(3.4, 1.1, 114))), 3, 290).astype(int)
    ns = np.maximum(3, np.round(ns * 6200 / ns.sum())).astype(int)
    sure = np.repeat(np.arange(114), ns); N = len(sure)
    mu_s = np.exp(rng.normal(1.9, 0.4, 114))
    uz = 1 + rng.negative_binomial(4, 4 / (4 + mu_s[sure]))           # ayet başına içerik token sayısı
    blok = np.zeros(N, int); b = 0
    for s in range(114):
        ix = np.flatnonzero(sure == s); i = 0
        while i < len(ix):
            l = rng.geometric(1 / 6); blok[ix[i:i + l]] = b; b += 1; i += l
    nb = b
    pi = (np.arange(L) + 10.0) ** -1.1; pi /= pi.sum()
    a = np.exp(rng.normal(0.3, 0.7, L)); bb = np.exp(rng.normal(0.7, 0.7, L))
    msur = rng.gamma(a[:, None], 1 / a[:, None], (L, 114)).astype(np.float32)
    mblk = rng.gamma(bb[:, None], 1 / bb[:, None], (L, nb)).astype(np.float32)
    R = (pi[:, None].astype(np.float32) * msur[:, sure] * mblk[:, blok]).T      # N × L
    R /= R.sum(axis=1, keepdims=True)
    C = rng.poisson(R * uz[:, None]).astype(np.int16)
    del R
    konum = np.zeros(N, int)
    for s in range(114):
        ix = np.flatnonzero(sure == s); n = len(ix)
        konum[ix] = -(-3 * np.arange(1, n + 1) // n) - 1
    tok = C.sum(axis=1)
    qb = np.digitize(tok, np.quantile(tok, [.2, .4, .6, .8]))
    tab15 = qb * 3 + konum
    return dict(C=sparse.csr_matrix(C), sure=sure, tab15=tab15, tok=tok, N=N, L=L,
                ucluk=np.quantile(tok, [1 / 3, 2 / 3]))

def kovaryat(D):
    Cb = (D['C'] > 0).astype(np.int8).tocsc()
    v = np.diff(Cb.indptr)
    Cc = D['C'].tocsc()
    sk = np.bincount(D['sure'], weights=D['tok'], minlength=114); e = sk / sk.sum()
    dp = np.zeros(D['L'])
    for j in range(D['L']):
        rows = Cc.indices[Cc.indptr[j]:Cc.indptr[j + 1]]; vals = Cc.data[Cc.indptr[j]:Cc.indptr[j + 1]]
        if len(rows) == 0: dp[j] = 1; continue
        o = np.bincount(D['sure'][rows], weights=vals, minlength=114); o = o / o.sum()
        dp[j] = 0.5 * np.abs(o - e).sum()
    return v, dp

def lemma_olc(D, j, P, rng_tohum, sec=None):
    """lemma j'yi merkez sayarak üç ölçü. sec verilirse (etki gömme) merkezin ayet kümesi odur; merkezin kendi sütunu komşu sayılmaz."""
    Ccsc = D['Ccsc']
    ham = np.zeros(D['N'], bool); ham[Ccsc.indices[Ccsc.indptr[j]:Ccsc.indptr[j + 1]]] = True
    y = ham if sec is None else sec
    cnt_j = np.zeros(D['N']); cnt_j[Ccsc.indices[Ccsc.indptr[j]:Ccsc.indptr[j + 1]]] = Ccsc.data[Ccsc.indptr[j]:Ccsc.indptr[j + 1]]
    if sec is not None: cnt_j = np.where(sec, np.maximum(cnt_j, 1), 0)
    uzp = D['tok'] - cnt_j
    hucre = D['sure'] * 3 + np.digitize(uzp, D['ucluk'])
    r1 = olcu1(y, D['sure'], D['tab15'], P, np.random.default_rng(TOHUM + [1, 0, rng_tohum]))
    r2 = olcu2(y, D['Cb'], hucre, P, np.random.default_rng(TOHUM + [2, 0, rng_tohum]), haric=[j])
    r3 = olcu3(y, D['sure'], P, np.random.default_rng(TOHUM + [3, 0, rng_tohum]))
    return {'T1': r1['T'], 'rho1': r1['rho'], 'z1': r1['z'], 'T2': r2['T'], 'z2': r2['z'], 'T3': r3['T'], 'z3': r3['z']}

def etki_gom(D, j, olcu, f, rng):
    """ayet-varlık sayısı v sabit kalacak biçimde merkezin ayet kümesini değiştirir (yalnız yapay)."""
    Ccsc = D['Ccsc']; sure = D['sure']
    y = np.zeros(D['N'], bool); y[Ccsc.indices[Ccsc.indptr[j]:Ccsc.indptr[j + 1]]] = True
    pos = np.flatnonzero(y); m = int(round(f * len(pos)))
    if olcu == 1:                       # f payını, lemmanın en yüksek oranlı 10 sûresindeki boş ayetlere taşı (sûre yığılması)
        oran = np.bincount(sure[pos], minlength=114) / np.bincount(sure, minlength=114)
        ust = np.argsort(-oran, kind='stable')[:10]
        bos = np.flatnonzero(np.isin(sure, ust) & ~y)
        if len(bos) < m: return None
        y[rng.choice(pos, m, replace=False)] = False; y[rng.choice(bos, m, replace=False)] = True
    elif olcu == 3:                     # f payını aynı sûrede başka bir geçişin hemen ardına taşı (sûre sayıları sabit)
        for i in rng.choice(pos, m, replace=False):
            s = sure[i]; ev = np.flatnonzero(y & (sure == s)); ev = ev[ev != i]
            hed = [k + 1 for k in ev if k + 1 < D['N'] and sure[k + 1] == s and not y[k + 1]]
            if hed: y[i] = False; y[rng.choice(hed)] = True
    elif olcu == 2:                     # f payını aynı (sûre × uzunluk) hücresinde en çok yeni komşu getiren ayete taşı
        hucre = sure * 3 + np.digitize(D['tok'], D['ucluk'])
        Cb = D['Cb']; kom = np.asarray(Cb[pos].sum(axis=0)).ravel() > 0
        yeni = np.asarray(Cb @ (~kom).astype(np.float32)).ravel()
        for i in rng.choice(pos, m, replace=False):
            ad = np.flatnonzero((hucre == hucre[i]) & ~y)
            if len(ad): k = ad[np.argmax(yeni[ad])]; y[i] = False; y[k] = True
    return y

def yapay():
    t0 = time.time()
    P = 300; HED = 59; ETKI = (0.1, 0.25, 0.5)
    sonuc = dict(_meta=dict(kip='yapay', betik_sha=BETIK_SHA, surum=SURUM, P=P, hedef_K=HED, esik='0,05/3 = 1/60 (kesirli)',
                            tohum='default_rng([20261207, 71, ölçü, 0, j]) ölçüler; [.., 900, derlem] derlem; [.., 950, derlem] etki',
                            not_='Kur\'an verisi okunmadı. Sentetik derlem; lemma dağılım parametreleri sıklıktan bağımsız.'),
                  derlem={})
    for dt in (0, 1, 2):
        D = sentetik_derlem(dt)
        D['Ccsc'] = D['C'].tocsc(); D['Cb'] = (D['C'] > 0).astype(np.float32).tocsr()
        v, dp = kovaryat(D)
        uygun = [j for j in range(D['L']) if v[j] >= 20]
        T = {}
        for j in uygun: T[j] = lemma_olc(D, j, P, 1000 * dt + j)
        # ---- MC gürültüsü: 20 lemmada ikinci bağımsız tohum
        mc = {}
        alt = uygun[::max(1, len(uygun) // 20)][:20]
        T2b = {j: lemma_olc(D, j, P, 500000 + 1000 * dt + j) for j in alt}
        for k in ('T1', 'T2', 'T3'):
            fark = np.array([T[j][k] - T2b[j][k] for j in alt]); yay = np.nanstd([T[j][k] for j in uygun])
            mc[k] = dict(mc_sd=float(np.nanstd(fark) / math.sqrt(2)), lemmalar_arasi_sd=float(yay))
        # ---- null kalibrasyonu: her uygun lemma merkez; havuz R4 (merkez hariç)
        kal = {'tum': {}, 'ust_uc': {}, 'tum_dpsiz': {}, 'ust_uc_dpsiz': {}}
        anah = ('T1', 'rho1', 'z1', 'T2', 'z2', 'T3', 'z3')
        pler = {g: {k: [] for k in anah} for g in kal}; ust_merkez = []
        for j in uygun:
            for ek, tavan in (('', 0.10), ('_dpsiz', 9.0)):       # _dpsiz: TANI — DP şartı yok, yalnız v bandı (ana kural değil)
                h, k = havuz_R4(v[j], dp[j], v, dp, [x for x in uygun if x != j], HED, dp_tavan=tavan)
                if h is None: continue
                medo = float(np.median(v[h] / v[j]))
                grup = ['tum' + ek] + (['ust_uc' + ek] if medo <= 0.6 else [])
                if medo <= 0.6 and not ek: ust_merkez.append((j, h))
                for k_ in anah:
                    sp = sira_p(T[j][k_], [T[x][k_] for x in h])
                    for g in grup: pler[g][k_].append((sp['p'], sp['esik_gecer'], sp['K']))
        for g in kal:
            for k_ in anah:
                xs = pler[g][k_]
                if not xs: continue
                p = np.array([x[0] for x in xs])
                kal[g][k_] = dict(n_merkez=len(xs), n_ret_0_05=int((p <= 0.05).sum()), n_ret_esik=int(sum(x[1] for x in xs)), ret_0_05=float((p <= 0.05).mean()), ret_esik=float(np.mean([x[1] for x in xs])),
                                  p_ort=float(p.mean()), ks_p=float(kstest(p, 'uniform').pvalue),
                                  ondalik=np.histogram(p, bins=10, range=(0, 1))[0].tolist())
        # ---- güç: üst uç merkezlere etki gömülür (v sabit), yeniden ölçülür, havuza karşı sıra testi
        rng_e = np.random.default_rng(TOHUM + [950, dt]); guc = {}
        secilen = [ust_merkez[i] for i in rng_e.permutation(len(ust_merkez))[:25]]
        for olcu in (1, 2, 3):
            for f in ETKI:
                say = {k: 0 for k in ('T1', 'T2', 'T3')}; n = 0
                for (j, h) in secilen:
                    y = etki_gom(D, j, olcu, f, rng_e)
                    if y is None: continue
                    Tj = lemma_olc(D, j, P, 2000000 + 1000 * dt + j, sec=y); n += 1
                    for k_ in say: say[k_] += sira_p(Tj[k_], [T[x][k_] for x in h])['esik_gecer']
                guc[f'olcu{olcu}_f{f}'] = dict(n=n, **{f'ret_esik_{k_}': (say[k_] / n if n else None) for k_ in say})
        sonuc['derlem'][str(dt)] = dict(N=D['N'], uygun_lemma=len(uygun), ust_uc_merkez=len(ust_merkez), mc=mc,
                                        null_kalibrasyon=kal, guc=guc)
        print(f'derlem {dt}: N={D["N"]} uygun={len(uygun)} üst uç merkez={len(ust_merkez)}  ({time.time() - t0:.0f} sn)', flush=True)
        for g in kal:
            print('  null %-6s ' % g + ' · '.join(f'{k}: ret.05={d["ret_0_05"]:.3f} ret.eşik={d["ret_esik"]:.3f} KS p={d["ks_p"]:.2g}'
                                                 for k, d in kal[g].items()), flush=True)
        for k, d in guc.items(): print('  güç', k, d, flush=True)
        for k, d in mc.items(): print('  mc', k, {a: round(b, 4) for a, b in d.items()}, flush=True)
    def wilson(k, n, z=1.96):
        if n == 0: return None
        ph = k / n; d = 1 + z * z / n; c = (ph + z * z / (2 * n)) / d; h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
        return [round(c - h, 4), round(c + h, 4)]
    ozet = {}
    for g in ('tum', 'ust_uc', 'tum_dpsiz', 'ust_uc_dpsiz'):
        for k_ in ('T1', 'rho1', 'z1', 'T2', 'z2', 'T3', 'z3'):
            n = sum(sonuc['derlem'][d]['null_kalibrasyon'][g][k_]['n_merkez'] for d in sonuc['derlem'])
            a = sum(sonuc['derlem'][d]['null_kalibrasyon'][g][k_]['n_ret_0_05'] for d in sonuc['derlem'])
            b = sum(sonuc['derlem'][d]['null_kalibrasyon'][g][k_]['n_ret_esik'] for d in sonuc['derlem'])
            ozet[f'{g}/{k_}'] = dict(n=n, ret_0_05=round(a / n, 4), ga_0_05=wilson(a, n), ret_esik=round(b / n, 4), ga_esik=wilson(b, n))
    guc = {}
    for key in sonuc['derlem']['0']['guc']:
        n = sum(sonuc['derlem'][d]['guc'][key]['n'] for d in sonuc['derlem'])
        guc[key] = {k_: round(sum(sonuc['derlem'][d]['guc'][key][f'ret_esik_{k_}'] * sonuc['derlem'][d]['guc'][key]['n'] for d in sonuc['derlem']) / n, 3)
                    for k_ in ('T1', 'T2', 'T3')} | dict(n=n)
    sonuc['birlesik'] = dict(null=ozet, guc_esikte=guc)
    print('BİRLEŞİK null (n, ret .05 [GA], ret eşik [GA]):')
    for k, d in ozet.items(): print('  %-18s n=%3d  %.3f %s  %.3f %s' % (k, d['n'], d['ret_0_05'], d['ga_0_05'], d['ret_esik'], d['ga_esik']))
    print('BİRLEŞİK güç (eşik 1/60):')
    for k, d in guc.items(): print('  ', k, d)
    sonuc['_meta']['sure_sn'] = round(time.time() - t0)
    yol = DEPO / 'ciktilar/k3/yapay_kalibrasyon.json'; yol.parent.mkdir(parents=True, exist_ok=True)
    json.dump(sonuc, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('yazıldı:', yol.relative_to(DEPO))

if __name__ == '__main__':
    if KOS: kos_kip()
    else: yapay()
