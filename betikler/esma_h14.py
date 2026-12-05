# -*- coding: utf-8 -*-
"""esma_h14.py — esmâ ön-kaydı H1, H2a, H2b, H3, H4. TANIM: notlar/TANIM_esma_h14.md (tek parça birleşik tanım).
cwd = calisma (düz dosyalar). Betikte lemma / kök sabiti YOKTUR; kavram adları aday435_kapi.json'dan okunur.

kullanım:
  python3 esma_h14.py --yapay [--P 2000] [--PK 500]   YAPAY deneme: ayet etiketleri en başta tümden rastgele karıştırılır
                                                       (gerçek ilişkiler yok edilir); çıktı /tmp/esma_h14_yapay_*.json
  python3 esma_h14.py --kos                            TEK GERÇEK KOŞU: P = 420.000, kollar 20.000;
                                                       çıktı esma_h14_ana.json, esma_h14_kollar.json, elenenler.json
"""
import sys, os, json, re, math, hashlib, collections, time
from multiprocessing import Pool
import numpy as np
import scipy
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import pdist, squareform

sys.path.insert(0, '.')
YAPAY = '--yapay' in sys.argv
KOS = '--kos' in sys.argv
assert YAPAY != KOS, 'tam olarak biri: --yapay | --kos'
def _arg(ad, vars_):
    return int(sys.argv[sys.argv.index(ad) + 1]) if ad in sys.argv else vars_
P_ANA = 420000 if KOS else _arg('--P', 2000)
P_KOL = 20000 if KOS else _arg('--PK', 500)
TOHUM = 20261205
YEREL, PAYDA = 0.05 / 5, 1040
GLOBAL = 0.05 / PAYDA

# ---------------------------------------------------------------- 0. kaynaklar (TANIM §0)
SHA = {
 'morph.txt': '742bfac59941b2cb',
 'defter.json': 'b856c3cf6cdb5bc2',
 'esma_el.py': 'de06fda2d83dd1f6',
 'esma_suzgec.py': '34cf557dc296ec96',
 'nakarat_katmani.json': 'e77b7c407f5dc31a',
 'esma_alt_sinif.json': 'c3cf06f070ea1a89',
 'dikey_oku.py': 'b4cea95e7d021121',
 'kuran_akis.py': 'afcc699d603d57f4',
 'kok_anlam_tablosu.json': '235af8340951bd00',
 'kok_anlam_istisna.json': 'd0076edad835e1b6',
 'aday435_kapi.json': '683663fe7a46db73',
 'esma_listesi.json': '19fb1b12d6745b1c',
 'esma_ton.json': '1e01912d59e48990',
}
GIRDI_SHA = {}
for _f, _s in SHA.items():
    _h = hashlib.sha256(open(_f, 'rb').read()).hexdigest()
    assert _h.startswith(_s), 'SHA uyuşmuyor: %s %s' % (_f, _h[:16])
    GIRDI_SHA[_f] = _h

# OKUNMAZ: esma_kayit.json (muhur / cift / ton / bant / _profil_*) ve /tmp altındaki denetim ara dosyaları — bu betik onları hiçbir yerde açmaz.
BETIK_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
KORLUK_H2 = ('HÜKÜMSÜZ — körlük bozuk: H2a / H2b nin gözlenen etkisi ve yaklaşık (sûre düzeni karışık) null a göre p si tek koşudan önce görüldü '
             '(ön-kayıt §8.14-20, -20a; kullanıcı kararı md. 33). Test koşulur ve raporlanır; desteklendi hükmü kurulmaz.')
KORLUK_H3 = 'HÜKÜMSÜZ — körlük bozuk: yön tanım kararlarından önce biliniyordu; tanımsal örtüşme ölçümü (ön-kayıt §8.14-17d).'

import esma_suzgec as z, esma_el
import dikey_oku as d

# ---------------------------------------------------------------- 1. ayet düzeyi veri (TANIM §1)
AYET = sorted(z.W)                                     # 6236 ayet (1:1 dahil; öteki besmeleler veride ayet değil)
assert len(AYET) == 6236
AIDX = {k: i for i, k in enumerate(AYET)}
SURE = np.array([s for s, a in AYET])
NS = collections.Counter(s for s, a in AYET)           # tam ayet sayısı
_D = json.load(open('defter.json', encoding='utf-8'))
_L = _D if isinstance(_D, list) else _D.get('ayetler', list(_D.values()))
_MORA = {tuple(r['k']): r['mora'] for r in _L if isinstance(r, dict) and 'k' in r}
MORA = np.array([_MORA[k] for k in AYET])
MBANT = np.digitize(MORA, [28, 48, 68, 100])            # 0..4 : <=27, 28-47, 48-67, 68-99, >=100
assert np.bincount(MBANT, minlength=5).tolist() == [1248, 1321, 1196, 1240, 1231]
KONUM = np.array([-(-3 * a // NS[s]) for s, a in AYET]) - 1   # 0..2 ; ceil(3i/n), tam sûre uzunluğu
assert KONUM.min() == 0 and KONUM.max() == 2
TABAKA15 = MBANT * 3 + KONUM

_NK = json.load(open('nakarat_katmani.json', encoding='utf-8'))
def _tekrar(alan, rol): return {k for k, e in _NK[alan]['ayet'].items() if e[rol] == 'tekrar'}
TEKRAR = {'ilk': _tekrar('nakarat3', 'rol_ilk'), 'nakarat2': _tekrar('nakarat2', 'rol_ilk'), 'son': _tekrar('nakarat3', 'rol_son'), 'yok': set()}
assert len(TEKRAR['ilk']) == 103 and len(TEKRAR['nakarat2']) == 99 and len(TEKRAR['son']) == 111

ISLEV7 = {'PRON', 'DEM', 'REL', 'T', 'LOC', 'COND', 'INTG'}
A_VAR = np.zeros(len(AYET), bool); R_VAR = np.zeros(len(AYET), bool)
ESMA_TOK = {}                                          # (s,a) -> [(w, lemma)]
SON3 = {}                                              # (s,a) -> son en çok üç içerik bölütü [(w, lemma)]
for (s, a), i in AIDX.items():
    ay = z.W[(s, a)]; ic = []
    for w in sorted(ay):
        for t, f in ay[w]:
            if t != 'N': continue
            L = z.lem(f)
            if L == z.ALLAH: A_VAR[i] = True
            elif L == z.RAB: R_VAR[i] = True
            if L and not (set(f) & ISLEV7) and (any(x.startswith('ROOT:') for x in f) or 'PN' in f): ic.append((w, L))
    SON3[(s, a)] = ic[-3:]
    ESMA_TOK[(s, a)] = z.tokenlar(s, a)
TUM_TOK = [(s, a, w) for (s, a) in AYET for w, L in ESMA_TOK[(s, a)]]
assert len(TUM_TOK) == 2203
EL_ILAHI = {t for t in TUM_TOK if esma_el.KARAR['%d:%d:%d' % t] == 'ilahi'}
assert len(EL_ILAHI) == 1063
_ALT = set(tuple(map(int, k.split(':'))) for k in json.load(open('esma_alt_sinif.json', encoding='utf-8'))['token'])
assert len(_ALT) == 90 and _ALT <= EL_ILAHI
def ilahi_kumesi(tanim):
    if tanim == 'el': return EL_ILAHI
    if tanim == 'oto': return set(TUM_TOK)
    if tanim == 'suzgec': return {t for t in TUM_TOK if z.karar(*t) == 'ilahi'}
    if tanim == 'altsinif': return EL_ILAHI - _ALT
    raise ValueError(tanim)
_TON_HAM = {k: v['ton'] for k, v in json.load(open('esma_ton.json', encoding='utf-8'))['tablo'].items()}
_TON = {}                                              # ton tablosu anahtarları esma_suzgec'teki kuralla SET'e bağlanır (D2 eşlemesi: denetim 11 bulgu 1)
for _k, _v in _TON_HAM.items():
    _n = z.nfc(_k)
    if _n not in z.SET:
        _ad = [L for L in z.SET if z.isk(L) == z.isk(_n)]; assert len(_ad) == 1, _k
        _n = _ad[0]
    assert _n not in _TON; _TON[_n] = _v
assert set(_TON) == z.SET
_TONLAR = sorted(set(_TON.values()))
assert len(_TONLAR) == 4
_BEL = next(t for t in _TONLAR if collections.Counter(_TON.values())[t] == 7)            # 'belirsiz' (7 lemma; §4.3.1)
_CEM = next(t for t in _TONLAR if collections.Counter(_TON.values())[t] == 23)           # cemâl (23)
_DEN = next(t for t in _TONLAR if collections.Counter(_TON.values())[t] == 28)           # denge (28)
_CEL = next(t for t in _TONLAR if collections.Counter(_TON.values())[t] == 14)           # celâl (14)
TON_KOD = {_CEM: 1, _DEN: 2, _CEL: 3}                  # 0 mühürsüz, 1 cemâl, 2 denge, 3 celâl, 4 karma, 5 belirsiz, 6 eksik
def muhur_ton(ilahi, belirsiz_denge=False):
    """ayet başına (mühür, ton kodu, ton_kismi)"""
    mu = np.zeros(len(AYET), bool); ton = np.zeros(len(AYET), int); kismi = np.zeros(len(AYET), bool)
    for (s, a), i in AIDX.items():
        lem = [L for w, L in SON3[(s, a)] if L in z.SET and (s, a, w) in ilahi]
        if not lem: continue
        mu[i] = True
        tt = [_TON.get(L) for L in lem]
        ger = sorted({TON_KOD[t] for t in tt if t in TON_KOD})
        if len(ger) == 1: ton[i] = ger[0]; kismi[i] = any(t == _BEL for t in tt)
        elif len(ger) > 1: ton[i] = 4
        elif any(t == _BEL for t in tt): ton[i] = 2 if belirsiz_denge else 5
        else: ton[i] = 6
    return mu, ton, kismi
def sinif_kod(ilahi):
    e = np.zeros(len(AYET), bool)
    for (s, a, w) in ilahi: e[AIDX[(s, a)]] = True
    # 0 = A, 1 = R, 2 = AR, 3 = E, 4 = '0'
    return np.where(A_VAR & R_VAR, 2, np.where(A_VAR, 0, np.where(R_VAR, 1, np.where(e, 3, 4))))

# kavram tokenları ve bant (TANIM §1.10)
_K = json.load(open('aday435_kapi.json', encoding='utf-8'))
_GEC = [r for r in _K['sonuc'] if r['anlamli']]
assert len(_GEC) == 5 and sorted(r['bant'] for r in _GEC) == ['ceper', 'merkez', 'orta', 'orta', 'orta']
BANT_KOD = {'merkez': 1, 'orta': 2, 'ceper': 3}
d._konum_hazirla(); _AK, _ = d._akis()
_ARAP = re.compile('[؀-ۿ]')
KAVRAM_TOK = []                                        # (kavram sırası, bant kodu, (s,a,w), tür)
for j, r in enumerate(_GEC):
    ar = bool(_ARAP.search(r['ad']))
    idx = [t for t in d._hedef_indeksler(kok=r['ad'] if ar else None, kavram_ad=None if ar else r['ad']) if t in d._MESAFE]
    assert len(idx) == r['gecis']
    for t in idx: KAVRAM_TOK.append((j, BANT_KOD[r['bant']], _AK[t]['wid'], r['tur']))
_CEPER_J = [j for j, r in enumerate(_GEC) if r['bant'] == 'ceper']; assert len(_CEPER_J) == 1
_KOK_J = [j for j, r in enumerate(_GEC) if r['tur'] == 'kok']; assert len(_KOK_J) == 1
_EL_KELIME = {t for t in EL_ILAHI}                     # (s,a,w) : e_el ilâhî esmâ tokeni taşıyan kelime
def bant_kod(kol=0):
    """kol: 0 ana; 11 ilâhî esmâ tokenleri çıkar; 12 Rab (çeper kavramı) çıkar; 13 kök türü kavram ('abd) çıkar"""
    say = np.zeros((len(AYET), 4), int)
    for j, b, wid, tur in KAVRAM_TOK:
        if kol == 11 and wid in _EL_KELIME: continue
        if kol == 12 and j == _CEPER_J[0]: continue
        if kol == 13 and j == _KOK_J[0]: continue
        say[AIDX[(wid[0], wid[1])], b] += 1
    en = say[:, 1:].max(axis=1)
    b = np.zeros(len(AYET), int)
    for kod in (3, 2, 1):                              # eşitlikte merkez > orta > çeper: en son yazılan merkez olur
        b = np.where((say[:, kod] == en) & (en > 0), kod, b)
    return b

def veri(tekil='ilk', ilahi='el', belirsiz_denge=False, bantkol=0, kisa_disi=False):
    il = ilahi_kumesi(ilahi)
    mu, ton, kismi = muhur_ton(il, belirsiz_denge)
    sn = sinif_kod(il); bt = bant_kod(bantkol)
    tut = np.array([('%d:%d' % k) not in TEKRAR[tekil] for k in AYET])
    if kisa_disi: tut &= np.array([NS[s] > 10 for s, a in AYET])
    ix = np.where(tut)[0]
    return dict(ix=ix, sure=SURE[ix], tab15=TABAKA15[ix], mbant=MBANT[ix], a=A_VAR[ix], r=R_VAR[ix], sinif=sn[ix], muhur=mu[ix], ton=ton[ix],
                kismi=kismi[ix], bant=bt[ix], _tam=dict(muhur=mu, ton=ton, sinif=sn, bant=bt))

def yapay_karistir(V, rng):
    """YAPAY mod: sınıf, mühür, (ton + kısmi) ve bant etiketleri BİRBİRİNDEN BAĞIMSIZ, tümden rastgele yer değiştirir; a / r bayrakları
    sınıftan yeniden türetilir. Böylece etiketler arası ve etiket-sûre arası bütün gerçek ilişkiler yok edilir (yalnız marjinaller kalır).
    (İlk sürüm beşliyi BİRLİKTE karıştırıyordu; ton × sınıf ve mühür × bant ilişkisi korunduğu için H2 / H3'ün gerçek gözlenen değerleri
    yapay koşuda göründü — ön-kayıt §8.14-20 körlük ihlali kaydı.)"""
    n = len(V['ix'])
    V['sinif'] = V['sinif'][rng.permutation(n)]
    V['a'] = np.isin(V['sinif'], (0, 2)); V['r'] = np.isin(V['sinif'], (1, 2))
    V['muhur'] = V['muhur'][rng.permutation(n)]
    p = rng.permutation(n); ton, kis = V['ton'][p], V['kismi'][p]
    dolu = np.where(ton > 0)[0]; hedef = np.where(V['muhur'])[0]          # tonları (bağımsız sırayla) yapay mühürlülere dağıt
    yt = np.zeros(n, int); yk = np.zeros(n, bool); m = min(len(dolu), len(hedef))
    yt[hedef[:m]] = ton[dolu[:m]]; yk[hedef[:m]] = kis[dolu[:m]]
    V['ton'], V['kismi'] = yt, yk
    V['bant'] = V['bant'][rng.permutation(n)]
    return V

# ---------------------------------------------------------------- 2. ortak araçlar (TANIM §2)
def tabakali_perm(tabaka, B, rng):
    """B adet tabaka içi permütasyon. Dönen: (taban, P) — yeni[taban] = eski[taban[P]] ; taban tabakaya göre sıralı indeks"""
    taban = np.argsort(tabaka, kind='stable'); ts = tabaka[taban].astype(float)
    Pm = np.argsort(ts[None, :] + rng.random((B, len(tabaka))), axis=1)
    return taban, Pm
def uygula(etiket, taban, Pm):
    out = np.empty((Pm.shape[0], len(etiket)), dtype=etiket.dtype)
    out[:, taban] = etiket[taban][Pm]
    return out
def p_hesap(goz, nul):
    nul = np.asarray(nul, float); tol = 1e-9 * max(1.0, abs(goz))
    buyuk = int((nul >= goz - tol).sum()); kucuk = int((nul <= goz + tol).sum()); n = len(nul)
    pb, pk = (buyuk + 1) / (n + 1), (kucuk + 1) / (n + 1)
    return dict(gozlenen=float(goz), null_ortalama=float(nul.mean()), null_2_5=float(np.percentile(nul, 2.5)), null_97_5=float(np.percentile(nul, 97.5)),
                sayim_buyuk_esit=buyuk, P=n, p=pb, p_iki_yonlu=min(1.0, 2 * min(pb, pk)))
def duzey(p): return 'global' if p <= GLOBAL else ('yerel' if p <= YEREL else 'yok')
HUKUM = {'global': 'desteklendi', 'yerel': 'yerel düzeyde; global eşiği geçemedi', 'yok': 'desteklenmedi'}
def parti(P, B):
    while P > 0:
        b = min(B, P); yield b; P -= b

# ---------------------------------------------------------------- 3. H1 (TANIM §3)
def h1_girdi(V): return (V['ix'].tobytes(), (V['sinif'] == 1).tobytes(), V['tab15'].tobytes())
def _h1_stat(Y, bas, n_s, pbar):
    k = np.add.reduceat(Y, bas, axis=-1); p = k / n_s
    return (n_s * (p - pbar) ** 2).sum(axis=-1) / n_s.sum()
def h1(V, P, rng):
    y = (V['sinif'] == 1).astype(float)                # yalnız R sınıfı
    sr = V['sure']; assert (np.diff(sr) >= 0).all()
    bas = np.r_[0, np.where(np.diff(sr) != 0)[0] + 1]; n_s = np.diff(np.r_[bas, len(sr)]).astype(float)
    pbar = y.sum() / len(y)
    goz = float(_h1_stat(y, bas, n_s, pbar)); nul = []
    for b in parti(P, 1000):
        taban, Pm = tabakali_perm(V['tab15'], b, rng)
        nul.append(_h1_stat(uygula(y, taban, Pm), bas, n_s, pbar))
    r = p_hesap(goz, np.concatenate(nul))
    r.update(etki=goz / r['null_ortalama'], isaret=int(np.sign(goz - r['null_ortalama'])), n_ayet=int(len(y)), n_sure=int(len(bas)), R_ayet=int(y.sum()), p_bar=float(pbar))
    return r

# ---------------------------------------------------------------- 4. H2 (TANIM §4)
def h2_havuz(V):
    m = V['muhur'] & np.isin(V['ton'], (1, 2, 3)) & np.isin(V['sinif'], (0, 1))
    return dict(ix=V['ix'][m], sure=V['sure'][m], ton=V['ton'][m], A=(V['sinif'][m] == 0), kismi=V['kismi'][m])
def h2_girdi(V):
    H = h2_havuz(V); return (H['ix'].tobytes(), H['ton'].tobytes(), H['A'].tobytes(), H['sure'].tobytes())
def _lnor(xA, xR, cA, cR): return np.log((xA + 0.5) * (cR + 0.5) / ((xR + 0.5) * (cA + 0.5)))
def _h2_hucre(T, A):
    R = ~A; f = lambda t, m: (T[..., m] == t).sum(axis=-1).astype(float)
    return {(t, c): f(t, m) for t in (1, 2, 3) for c, m in (('A', A), ('R', R))}
def _h2_statlar(T, A):
    h = _h2_hucre(T, A)
    return (_lnor(h[(3, 'A')], h[(3, 'R')], h[(1, 'A')], h[(1, 'R')]),          # H2a : celâl ↔ cemâl
            _lnor(h[(2, 'A')], h[(2, 'R')], h[(1, 'A')], h[(1, 'R')]),          # H2b : denge ↔ cemâl
            _lnor(h[(2, 'A')] + h[(3, 'A')], h[(2, 'R')] + h[(3, 'R')], h[(1, 'A')], h[(1, 'R')]))   # birleşik
def h2_not_tetik(V):
    H = h2_havuz(V); h = _h2_hucre(H['ton'], H['A'])
    return bool(min(h.values()) < 5), {('%d%s' % k): int(v) for k, v in h.items()}
def h2(V, P, rng, birlesik):
    H = h2_havuz(V); T, A = H['ton'], H['A']
    goz = [float(x) for x in _h2_statlar(T, A)]; nul = [[], [], []]
    for b in parti(P, 4000):
        taban, Pm = tabakali_perm(H['sure'], b, rng)
        st = _h2_statlar(uygula(T, taban, Pm), A)
        for i in range(3): nul[i].append(st[i])
    out = {}
    for ad, i in ([('H2', 2)] if birlesik else [('H2a', 0), ('H2b', 1)]):
        r = p_hesap(goz[i], np.concatenate(nul[i])); r.update(etki=goz[i], isaret=int(np.sign(goz[i]))); out[ad] = r
    # etkin örneklem: havuzda en az iki farklı ton (birleşikte cemâl ile celâl ∪ denge) VE iki sınıf taşıyan sûreler
    tg = np.where(T == 1, 1, 2) if birlesik else T
    es = [s for s in np.unique(H['sure']) if len(set(tg[H['sure'] == s])) > 1 and len(set(A[H['sure'] == s])) > 1]
    h = _h2_hucre(T, A)
    mm = V['muhur']; saf = np.isin(V['ton'], (1, 2, 3))
    disi = dict(karma=int((mm & (V['ton'] == 4)).sum()), belirsiz=int((mm & (V['ton'] == 5)).sum()), eksik=int((mm & (V['ton'] == 6)).sum()),
                AR=int((mm & saf & (V['sinif'] == 2)).sum()), E=int((mm & saf & (V['sinif'] == 3)).sum()), sifir=int((mm & saf & (V['sinif'] == 4)).sum()))
    out['_bilgi'] = dict(tablo_disi=disi, tablo={('%d%s' % k): int(v) for k, v in h.items()}, ton_kodu='1 cemâl, 2 denge, 3 celâl', havuz_ayet=int(len(T)), havuz_sure=int(len(np.unique(H['sure']))),
                         ton_kismi=int(H['kismi'].sum()), etkin_sure=len(es), etkin_ayet=int(np.isin(H['sure'], es).sum()),
                         kucuk_hucre=bool(min(h.values()) < 5), birlesik=birlesik)
    return out

# ---------------------------------------------------------------- 5. H3 (TANIM §5)
def h3_alt(V):
    m = V['bant'] > 0
    tab = V['mbant'][m] * 4 + V['a'][m].astype(int) * 2 + V['r'][m].astype(int)
    return dict(ix=V['ix'][m], muhur=V['muhur'][m], merkez=(V['bant'][m] == 1), bant=V['bant'][m], tab=tab)
def h3_girdi(V):
    S = h3_alt(V); return (S['ix'].tobytes(), S['muhur'].tobytes(), S['bant'].tobytes(), S['tab'].tobytes())
def _h3_stat(M, c):
    n1 = M.sum(axis=-1); n = M.shape[-1]; C = c.sum(); m1 = (M * c).sum(axis=-1)
    with np.errstate(divide='ignore', invalid='ignore'):
        return m1 / n1 - (C - m1) / (n - n1)
def h3(V, P, rng):
    S = h3_alt(V); M = S['muhur'].astype(float); c = S['merkez'].astype(float)
    assert 0 < M.sum() < len(M), 'H3: bantlı ayetlerde mühürlü / mühürsüz gruplardan biri boş'
    goz = float(_h3_stat(M, c)); nul = []
    for b in parti(P, 2000):
        taban, Pm = tabakali_perm(S['tab'], b, rng)
        nul.append(_h3_stat(uygula(M, taban, Pm), c))
    r = p_hesap(goz, np.concatenate(nul))
    etkisiz = sum(int((S['tab'] == t).sum()) for t in np.unique(S['tab']) if len(set(S['muhur'][S['tab'] == t])) < 2)
    r.update(etki=goz, isaret=int(np.sign(goz)), bantli=int(len(M)), merkez=int(c.sum()), orta=int((S['bant'] == 2).sum()), ceper=int((S['bant'] == 3).sum()),
             muhurlu=int(M.sum()), tabaka=int(len(np.unique(S['tab']))), etkisiz_ayet=etkisiz)
    return r

# ---------------------------------------------------------------- 6. H4 (TANIM §6)
def h4_girdi(V): return (V['ix'].tobytes(), V['sinif'].tobytes(), V['muhur'].tobytes(), V['ton'].tobytes(), V['bant'].tobytes(), V['tab15'].tobytes())
def _h4_onehot(V):
    L = np.zeros((len(V['ix']), 13), np.int16)
    for c in range(5): L[:, c] = V['sinif'] == c
    L[:, 5] = V['muhur']
    for j, t in enumerate((1, 2, 3)): L[:, 6 + j] = V['muhur'] & (V['ton'] == t)
    for j, b in enumerate((1, 2, 3)): L[:, 9 + j] = V['bant'] == b
    L[:, 12] = V['bant'] > 0
    return L
def _h4_siluet(C, n_s):
    """C: (sûre × 13) sayım; n_s: sûre ayet sayıları. Dönen (en iyi ağırlıklı siluet, k, atılan bileşen sayısı)"""
    n = n_s[:, None]; k = C[:, :12].astype(float)
    pay = np.concatenate([np.repeat(n, 6, axis=1), np.repeat(C[:, 5:6], 3, axis=1), np.repeat(C[:, 12:13], 3, axis=1)], axis=1).astype(float)
    X = np.log((k + 1.0) / (pay - k + 1.0))
    sd = X.std(axis=0); tut = sd > 1e-12
    X = (X[:, tut] - X[:, tut].mean(axis=0)) / sd[tut]
    D = squareform(pdist(X)); Z = linkage(X, method='ward')
    w = np.minimum(1.0, n_s / 5.0); en, enk = -np.inf, None
    for kk in range(2, 7):
        lab = fcluster(Z, kk, criterion='maxclust'); u = np.unique(lab)
        if len(u) < 2: continue
        O = (lab[:, None] == u[None, :]).astype(float); boy = O.sum(axis=0)
        T = D @ O                                             # nokta -> kümeye toplam uzaklık
        kendi = O.argmax(axis=1); bk = boy[kendi]
        a = np.where(bk > 1, T[np.arange(len(lab)), kendi] / np.maximum(bk - 1, 1), 0.0)
        ort = T / boy[None, :]; ort[np.arange(len(lab)), kendi] = np.inf
        b = ort.min(axis=1)
        s = np.where(bk > 1, (b - a) / np.maximum(np.maximum(a, b), 1e-300), 0.0)      # tek üyeli küme: 0
        v = float((w * s).sum() / w.sum())
        if v > en + 1e-12: en, enk = v, kk                     # eşitlikte küçük k
    return en, enk, [int(i) for i in np.where(~tut)[0]]
def _h4_is(args):
    Cs, n_s = args
    return [_h4_siluet(C, n_s)[0] for C in Cs]
def h4(V, P, rng, havuz):
    sr = V['sure']; bas = np.r_[0, np.where(np.diff(sr) != 0)[0] + 1]; n_s = np.diff(np.r_[bas, len(sr)]).astype(float)
    L = _h4_onehot(V)
    goz, k_sec, atilan = _h4_siluet(np.add.reduceat(L, bas, axis=0), n_s)
    nul = []
    for b in parti(P, 400):
        taban, Pm = tabakali_perm(V['tab15'], b, rng)
        Lp = np.empty((b, len(sr), 13), np.int16); Lp[:, taban, :] = L[taban][Pm]
        C = np.add.reduceat(Lp, bas, axis=1)
        yari = (b + 1) // 2
        for part in havuz.map(_h4_is, [(C[:yari], n_s), (C[yari:], n_s)]): nul.extend(part)
    r = p_hesap(goz, np.array(nul))
    r.update(etki=goz - r['null_ortalama'], isaret=int(np.sign(goz - r['null_ortalama'])), secilen_k=k_sec, atilan_bilesen=atilan, n_sure=int(len(bas)), n_ayet=int(len(sr)))
    return r

# ---------------------------------------------------------------- 7. koşu
def main():
    t0 = time.time()
    def V_(**kw):
        V = veri(**kw)
        if YAPAY: V = yapay_karistir(V, np.random.default_rng(12345)); V['_yapay'] = True
        assert KOS or V.get('_yapay'), 'koruma: --yapay kipinde gerçek etiketli veri testlere giremez'
        return V
    ANA = V_()
    if KOS:                                                    # TANIM §1 assert'leri (gerçek veri)
        assert len(ANA['ix']) == 6133
        assert np.bincount(ANA['sinif'], minlength=5).tolist() == [1618, 629, 193, 134, 3559]
        tam = ANA['_tam']; assert int(tam['muhur'].sum()) == 636 and int(ANA['muhur'].sum()) == 629
        assert [int((tam['ton'] == t).sum()) for t in (1, 2, 3, 4, 5, 6)] == [187, 274, 122, 47, 6, 0]
    havuz = Pool(2)
    R = lambda T, K: np.random.default_rng([TOHUM, T, K])
    birlesik, tablo0 = h2_not_tetik(ANA)
    ana = {}
    ana['H1'] = h1(ANA, P_ANA, R(1, 0)); print('H1 bitti %.0f sn' % (time.time() - t0), flush=True)
    ana.update(h2(ANA, P_ANA, R(2, 0), birlesik)); print('H2 bitti %.0f sn' % (time.time() - t0), flush=True)
    ana['H3'] = h3(ANA, P_ANA, R(3, 0)); print('H3 bitti %.0f sn' % (time.time() - t0), flush=True)
    ana['H4'] = h4(ANA, P_ANA, R(4, 0), havuz); print('H4 bitti %.0f sn' % (time.time() - t0), flush=True)
    TESTLER = ['H1'] + (['H2'] if birlesik else ['H2a', 'H2b']) + ['H3', 'H4']
    for t in TESTLER:
        ana[t]['duzey'] = duzey(ana[t]['p'])
        ana[t]['hukum'] = KORLUK_H3 if t == 'H3' else (KORLUK_H2 if t.startswith('H2') else HUKUM[ana[t]['duzey']])
    ana['H2_hukum'] = KORLUK_H2
    if not birlesik:                                       # yalnız betimleme: H2 hükümsüzdür (md. 33); düzey 'zayıf olanın düzeyi' kuralıyla raporlanır
        dz = [ana['H2a']['duzey'], ana['H2b']['duzey']]; sira = {'global': 2, 'yerel': 1, 'yok': 0}
        ana['H2_duzey_betimleme'] = min(dz, key=lambda x: sira[x]) if min(sira[x] for x in dz) >= 1 else ('kismen' if max(sira[x] for x in dz) >= 1 else 'yok')
    json.dump(dict(_not='ARA KAYIT: ana testler bitti; kollar sürüyor', ana=ana), open(('esma_h14' if KOS else '/tmp/esma_h14_yapay') + '_ara.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # ---- kollar (TANIM §7)
    KOLLAR = [(1, 'tekrarlar dahil', dict(tekil='yok'), True), (2, 'nakarat2', dict(tekil='nakarat2'), True), (3, 'e_oto', dict(ilahi='oto'), True),
              (4, 'e_suzgec', dict(ilahi='suzgec'), True), (5, 'belirsiz -> denge', dict(belirsiz_denge=True), True),
              (6, 'son geçiş temsilci', dict(tekil='son'), False), (7, "alt sınıflar 'degil'", dict(ilahi='altsinif'), False)]
    GIRDI = {'H1': h1_girdi, 'H2': h2_girdi, 'H3': h3_girdi, 'H4': h4_girdi}
    KOS_F = {'H1': lambda V, K: {'H1': h1(V, P_KOL, R(1, K))}, 'H2': lambda V, K: h2(V, P_KOL, R(2, K), birlesik),
             'H3': lambda V, K: {'H3': h3(V, P_KOL, R(3, K))}, 'H4': lambda V, K: {'H4': h4(V, P_KOL, R(4, K), havuz)}}
    kollar = {}
    for K, ad, kw, tetik in KOLLAR:
        V = V_(**kw); kol = dict(ad=ad, tetikleyici=tetik, n_ayet=int(len(V['ix'])), test={})
        for g in ('H1', 'H2', 'H3', 'H4'):
            if GIRDI[g](V) == GIRDI[g](ANA):
                for t in ([g] if g != 'H2' else [x for x in TESTLER if x.startswith('H2')]): kol['test'][t] = dict(ozdes=True)
                continue
            for t, r in KOS_F[g](V, K).items():
                if t.startswith('_'): kol.setdefault('bilgi', {})[g] = r; continue
                r['ozdes'] = False; r['duzey'] = duzey(r['p']); kol['test'][t] = r
        kollar[str(K)] = kol; print('kol %d bitti %.0f sn' % (K, time.time() - t0), flush=True)
    for K in (11, 12, 13):
        V = V_(bantkol=K); kollar[str(K)] = dict(ad='H3 örtüşme kolu %d' % (K - 10), tetikleyici=False, test={'H3': h3(V, P_KOL, R(3, K))})
    k1 = kollar['11']['test']['H3']
    ana['H3']['kol1_kaybolma'] = bool(k1['p'] > 0.05 or k1['gozlenen'] <= 0)
    ana['H3']['kol1_yorum'] = 'tanımsal örtüşme; bağımsız destek yok' if ana['H3']['kol1_kaybolma'] else 'kol 1 de etki kaldı: yeni ön-kayıtla sınanacak ADAY'
    V = V_(kisa_disi=True); kollar['21'] = dict(ad='H4 kısa sûreler dışarıda', tetikleyici=False, n_ayet=int(len(V['ix'])), test={'H4': h4(V, P_KOL, R(4, 21), havuz)})
    # ---- 'kırılgan' (sıkı okuma; H3 almaz)
    kirilgan = {}
    for t in TESTLER:
        if t == 'H3' or t.startswith('H2'): continue          # hükümsüz testler 'kırılgan' etiketi almaz; kol sonuçları yalnız raporlanır
        ned = []
        for K, kol in kollar.items():
            r = kol['test'].get(t)
            if not kol['tetikleyici'] or r is None or r.get('ozdes'): continue
            ana_gec, kol_gec = ana[t]['p'] <= YEREL, r['p'] <= YEREL
            if ana_gec and not kol_gec: ned.append('%s: eşik korunmadı (p = %.5f)' % (kol['ad'], r['p']))
            if ana_gec and r['isaret'] != ana[t]['isaret']: ned.append('%s: işaret döndü' % kol['ad'])
            if not ana_gec and kol_gec: ned.append('%s: kolda eşik geçildi (p = %.5f)' % (kol['ad'], r['p']))
        kirilgan[t] = dict(kirilgan=bool(ned), nedenler=ned)
    havuz.close()
    # ---- H3 zorunlu sayım: merkez ayetlerin kaçı bandını yalnız ilâhî esmâ tokeninden alıyor
    b0, b11 = bant_kod(0), bant_kod(11)
    ix = ANA['ix']
    ana['H3']['merkez_yalniz_ilahi_esma'] = int(((b0[ix] == 1) & (b11[ix] != 1)).sum()) if KOS else None
    meta = dict(tanim='notlar/TANIM_esma_h14.md', mod='KOS' if KOS else 'YAPAY (etiketler baştan karıştırıldı; sonuçlar ANLAMSIZDIR)', P_ana=P_ANA, P_kol=P_KOL, tohum=TOHUM,
                tohum_semasi='default_rng([20261205, T, K]); T: H1 1, H2 2, H3 3, H4 4; K: ana 0, kollar 1-7, 11-13, 21', betik_sha256=BETIK_SHA,
                tanim_sha256=(hashlib.sha256(open('TANIM_esma_h14.md', 'rb').read()).hexdigest() if os.path.exists('TANIM_esma_h14.md') else None),
                dogrulayici_testler=['H1', 'H4'], hukumsuz_testler=['H2a', 'H2b', 'H3'], yerel_esik=YEREL, global_payda=PAYDA, global_esik=GLOBAL, testler=TESTLER, h2_birlesik=birlesik, h2_not_tablosu=tablo0,
                surumler=dict(numpy=np.__version__, scipy=scipy.__version__, python=sys.version.split()[0]), girdi_sha256=GIRDI_SHA, sure_sn=round(time.time() - t0),
                dipnot_1_1='Fâtiha 1:1 (besmele) ön-kayıt §3 gereği ayet olarak sayıldı: A sınıfı, mühürlü (rahmân + rahîm). Öteki 112 besmele sayılmadı.',
                notlar=['H4, H1 den bağımsız kanıt değildir; siluet sürekli bir yelpazede de yükselir.', '12 bileşen gerçekte iki üç eksene iner.',
                        'Kontrol korpusu olmadan H1 ve H4 ün olumlu sonucu yalnız sûreler arası değişkenlik olarak okunur.',
                        'H2a ve H2b aynı cemâl grubunu kullanır; bağımsız değildir.', 'Merkez ve çeper bantları tek kavramdır (hüküm; Rab).', KORLUK_H2, KORLUK_H3,
                        'H4 atilan_bilesen: sütun sırası A, R, AR, E, 0, mühürlü, cemâl, denge, celâl, merkez, orta, çeper (0 tabanlı).'])
    on = 'esma_h14' if KOS else '/tmp/esma_h14_yapay'
    json.dump(dict(_meta=meta, ana=ana, kirilgan=kirilgan), open(on + '_ana.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(dict(_meta=meta, kollar=kollar, kirilgan=kirilgan), open(on + '_kollar.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if KOS: elenenler(ANA)
    for t in TESTLER: print('%-4s gözlenen %.5f null %.5f p %.7f %s' % (t, ana[t]['gozlenen'], ana[t]['null_ortalama'], ana[t]['p'], ana[t]['hukum']))
    print('süre %.0f sn' % (time.time() - t0))

def elenenler(ANA):
    """tablolar/elenenler.json (TANIM §8): {etiket: {tur, sayi, liste, kaynak}} — yalnız --kos"""
    tam = ANA['_tam']; key = lambda i: '%d:%d' % AYET[i]
    E = collections.OrderedDict()
    def ek(et, tur, liste, kaynak, sayi=None): E[et] = dict(tur=tur, sayi=len(liste) if sayi is None else sayi, liste=liste, kaynak=kaynak)
    ek('nakarat_tekrar', 'ayet', sorted(TEKRAR['ilk'], key=lambda x: tuple(map(int, x.split(':')))), '§8.14-1a')
    mo, _, _ = muhur_ton(ilahi_kumesi('oto'))
    ek('muhur_eoto_fazla', 'ayet', [key(i) for i in np.where(mo & ~tam['muhur'])[0]], '§8.9')
    ek('karma', 'ayet', [key(i) for i in ANA['ix'][ANA['ton'] == 4]], '§4.3; md. 28d')
    ek('ton_belirsiz', 'ayet', [key(i) for i in ANA['ix'][ANA['ton'] == 5]], '§4.3')
    H = h2_havuz(ANA)
    ek('h2_havuz_disi_muhurlu', 'ayet', [key(i) for i in ANA['ix'][ANA['muhur']] if i not in set(H['ix'].tolist())], 'TANIM §4')
    ek('bantsiz', 'ayet', [], 'TANIM §1.10', sayi=int((ANA['bant'] == 0).sum()))
    ek('alt_sinif', 'token', ['%d:%d:%d' % t for t in sorted(_ALT)], '§8.14-18i')
    ek('eel_degil', 'token', [], '§8.8', sayi=len(TUM_TOK) - len(EL_ILAHI))
    ek('kisa_sure_h4', 'kol', [str(s) for s in sorted(NS) if NS[s] <= 10], '§8.14-9')
    ek('icerik_kelimesiz', 'ayet', [key(AIDX[k]) for k in AYET if not SON3[k]], '§8.14-4')
    json.dump(dict(_meta=dict(uyari='Betik çıktısıdır; ELENENLER.md deki öteki etiketler (kol, karar, kavram türü) orada kayıtlıdır.'), etiket=E),
              open('elenenler.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
