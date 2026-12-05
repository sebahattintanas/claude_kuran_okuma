# -*- coding: utf-8 -*-
"""h1_kontrol.py — H1 yorum kontrolü: sûre-düzeyi yayılım Rab'a özgü mü? Ön-kayıt: notlar/ONKAYIT_h1_kontrol.md (sürüm 3).
cwd = calisma (düz dosyalar). Betikte lemma / kök sabiti YOKTUR: Rab, lafız ve esmâ kümesi esma_suzgec'ten (z.RAB, z.ALLAH, z.SET).
esma_h14.py DEĞİŞTİRİLMEDEN içe aktarılır (main koşmaz); --yapay / --kos bayrakları onun içinde de okunur.

kullanım:
  python3 h1_kontrol.py --yapay   YAPAY deneme (ön-kayıt §8.3): R_VAR, A_VAR ve her X_VAR tabaka içinde AYRI AYRI karıştırılır;
                                  havuz eşiksiz rastgele 40 lemma (K HESAPLANMAZ, md. 39c); ekilmiş ρ doğrulaması (md. 39b).
                                  Ekrana gerçek değer, K, kelime adı ya da kelime başına sonuç BASILMAZ. Çıktı /tmp/h1_kontrol_yapay.json
  python3 h1_kontrol.py --kos     TEK GERÇEK KOŞU: P = 20.000; çıktı h1_kontrol.json, elenenler_h1_kontrol.json; ekrana yalnız özet.
Bu betik --P / --PK seçeneği TANIMLAMAZ (esma_h14 bunları okur; burada P sabittir).
"""
import sys, os, json, hashlib, time, platform
import numpy as np, scipy
from scipy.stats import spearmanr

assert '--P' not in sys.argv and '--PK' not in sys.argv, 'h1_kontrol.py --P / --PK almaz'
import esma_h14 as h                                    # SHA assert'leri, A_VAR, R_VAR, TEKRAR, veri() burada kurulur
z = h.z
YAPAY, KOS = h.YAPAY, h.KOS
assert YAPAY != KOS

P = 20000
TOHUM = [20261205, 5]
ESIK_SY = 50
K_MIN = 19
ESIK_P = 0.05
KOLLAR = {1: 'tekrarlar dahil', 2: 'nakarat2', 4: "'Rab var' / 'X var' (lafız dışlamasız)", 30: '30 tabaka (tab15 × lafız)'}
DISLA_ETIKET = h.ISLEV7 | {'NV', 'ADDR'}
BETIK_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
CUMLE = {True: "Rab, sıklığı karşılaştırılabilir isimlerden daha fazla sûre-yığılması gösteriyor.",
         False: "H1'in yayılımı Rab'a özgü olarak ayırt edilemedi; sûrelerin söz dağarcığı farkıyla uyumlu."}

# ---------------------------------------------------------------- 1. bölüt süzgeci ve göstergeler (ön-kayıt §3)
def neden(f, L):
    if L == z.RAB: return 'Rab'
    if L in z.SET: return 'esma72'
    if 'PN' in f: return 'PN'
    x = sorted(set(f) & DISLA_ETIKET)
    return x[0] if x else None

# lafız ve Allâhümme PN etiketli olmalı (ön-kayıt §3): Allâhümme lemması çapa konumundan (3:26 kelime 2; ELENENLER `allahumme`)
_ALLAHUMME = z.capa(3, 26, 2)
assert _ALLAHUMME != z.ALLAH
for (s, a), ay in z.W.items():
    for w, segs in ay.items():
        for t, f in segs:
            if t == 'N' and z.lem(f) in (z.ALLAH, _ALLAHUMME): assert 'PN' in f, 'lafız / Allâhümme PN değil: %d:%d:%d' % (s, a, w)

N_AY = len(h.AYET)
X_VAR = {}                                              # lemma -> bool[6236]
DONEN = {}                                              # lemma -> {neden: bölüt sayısı}
GECEN_BOLUT = {}
LEMMASIZ = 0
for (s, a), i in h.AIDX.items():
    for w, segs in z.W[(s, a)].items():
        for t, f in segs:
            if t != 'N': continue
            L = z.lem(f)
            if not L: LEMMASIZ += 1; continue
            n = neden(f, L)
            if n:
                DONEN.setdefault(L, {}); DONEN[L][n] = DONEN[L].get(n, 0) + 1
            else:
                X_VAR.setdefault(L, np.zeros(N_AY, bool))[i] = True
                GECEN_BOLUT[L] = GECEN_BOLUT.get(L, 0) + 1
TAM_DISI = sorted(L for L in DONEN if L not in X_VAR)
KISMI = sorted(L for L in DONEN if L in X_VAR)
GECEN = sorted(X_VAR)                                   # Python sorted() = NFC kod noktası sırası (z.lem NFC döner)

# ---------------------------------------------------------------- 2. ölçü (ön-kayıt §4)
def _bas_ns(sr):
    assert (np.diff(sr) >= 0).all()
    bas = np.r_[0, np.where(np.diff(sr) != 0)[0] + 1]
    return bas, np.diff(np.r_[bas, len(sr)]).astype(float)

def olc(y, sr, tab, rng):
    """y: tekil verideki gösterge; dönen V, μ₀, sd₀, ρ̂, z, Σy, p̄ (H1 istatistiği ve tabakali_perm aynen)."""
    y = y.astype(float); assert 0 < y.sum() < len(y), 'gösterge boş ya da dolu'
    bas, n_s = _bas_ns(sr); pbar = y.sum() / len(y)
    V = float(h._h1_stat(y, bas, n_s, pbar)); nul = []
    for b in h.parti(P_ETKIN, 1000):
        taban, Pm = h.tabakali_perm(tab, b, rng)
        nul.append(h._h1_stat(h.uygula(y, taban, Pm), bas, n_s, pbar))
    nul = np.concatenate(nul); mu, sd = float(nul.mean()), float(nul.std(ddof=1))
    rho = (V - mu) / (pbar * (1 - pbar))
    return dict(V=V, mu0=mu, sd0=sd, rho=float(rho), z=float((V - mu) / sd) if sd > 0 else None, sy=int(y.sum()), pbar=float(pbar))

def c_sabiti(sr):
    _, n_s = _bas_ns(sr); N = n_s.sum(); S = len(n_s)
    return float(1 - (n_s ** 2).sum() / N ** 2 - (S - 1) / N)

def rng_(kol, j): return np.random.default_rng(TOHUM + [kol, j])

def p_sira(rho_R, rho_X):
    tol = 1e-9 * max(1.0, abs(rho_R))
    return (int((np.asarray(rho_X) >= rho_R - tol).sum()) + 1) / (len(rho_X) + 1)

def regresyon(R, XS):
    """log(V/μ₀) ~ log Σy, ağırlıksız; R hariç kontrollerle; R artığı tam modelden, kontroller birini-dışarıda-bırak."""
    x = np.log([d['sy'] for d in XS]); yv = np.log([d['V'] / d['mu0'] for d in XS])
    A = np.c_[np.ones_like(x), x]; b = np.linalg.lstsq(A, yv, rcond=None)[0]
    art_R = float(np.log(R['V'] / R['mu0']) - (b[0] + b[1] * np.log(R['sy'])))
    loo = []
    for k in range(len(x)):
        m = np.arange(len(x)) != k; bk = np.linalg.lstsq(A[m], yv[m], rcond=None)[0]
        loo.append(float(yv[k] - (bk[0] + bk[1] * x[k])))
    return dict(katsayi=[float(b[0]), float(b[1])], R_artik=art_R, p_reg=p_sira(art_R, loo)), loo

# ---------------------------------------------------------------- 3. ekilmiş ρ doğrulaması (md. 39b; yalnız yapay)
def ekilmis_dogrulama(sr, tab):
    bas, n_s = _bas_ns(sr); c = c_sabiti(sr); rng = np.random.default_rng(TOHUM + [99, 0]); sonuc = []
    sure_ix = np.repeat(np.arange(len(n_s)), n_s.astype(int))
    for rho in (0.0, 0.01, 0.03, 0.1):
        for pb in (0.01, 0.05, 0.10):
            tah = []
            for _ in range(200):
                ps = np.full(len(n_s), pb) if rho == 0 else rng.beta(pb * (1 - rho) / rho, (1 - pb) * (1 - rho) / rho, len(n_s))
                y = rng.random(len(sr)) < ps[sure_ix]
                if y.sum() == 0: tah.append(0.0); continue
                tah.append(olc(y, sr, tab, rng)['rho'] / c)
            tah = np.array(tah); ort, se = float(tah.mean()), float(tah.std(ddof=1) / np.sqrt(len(tah)))
            gecti = abs(ort) <= 2 * se if rho == 0 else abs(ort - rho) <= 0.2 * rho
            sonuc.append(dict(rho=rho, pbar=pb, ort=ort, se=se, gecti=bool(gecti)))
    return sonuc

# ---------------------------------------------------------------- 4. akış
def kol_verisi(kol):
    return h.veri(tekil={0: 'ilk', 1: 'yok', 2: 'nakarat2', 4: 'ilk', 30: 'ilk'}[kol])

def gostergeler(kol, V, R_VAR, A_VAR, XV):
    ix = V['ix']
    if kol == 4: return R_VAR[ix], {L: XV[L][ix] for L in XV}
    return R_VAR[ix] & ~A_VAR[ix], {L: XV[L][ix] & ~A_VAR[ix] for L in XV}

def tabaka(kol, V, A_VAR):
    return V['tab15'] * 2 + A_VAR[V['ix']].astype(int) if kol == 30 else V['tab15']

def kos_kol(kol, V, R_VAR, A_VAR, havuz_XV):
    yR, yX = gostergeler(kol, V, R_VAR, A_VAR, havuz_XV); tab = tabaka(kol, V, A_VAR)
    R = olc(yR, V['sure'], tab, rng_(kol, 0))
    L_sira = sorted(havuz_XV)
    XS = {L: olc(yX[L], V['sure'], tab, rng_(kol, j + 1)) for j, L in enumerate(L_sira)}
    return R, XS

def main():
    global P_ETKIN
    t0 = time.time(); V0 = kol_verisi(0); sr0 = V0['sure']; c = c_sabiti(sr0)
    if YAPAY:
        P_ETKIN = 500
        rng = np.random.default_rng(TOHUM + [77, 0])
        tab_tam = h.TABAKA15
        def kar(v):                                     # 6236 ayet üzerinde tabaka içi karıştırma (ayrı ayrı)
            taban, Pm = h.tabakali_perm(tab_tam, 1, rng); return h.uygula(v, taban, Pm)[0]
        R_VAR, A_VAR = kar(h.R_VAR), kar(h.A_VAR)
        XV = {}                                         # yapay havuz: rastgele sırayla, karıştırılmış göstergesi tekil veride ≥5 olan ilk 40 lemma
        for k in rng.permutation(len(GECEN)):           # (eşik ve K uygulanmaz; sayı basılmaz — md. 39c)
            v = kar(X_VAR[GECEN[k]])
            if (v[V0['ix']] & ~A_VAR[V0['ix']]).sum() >= 5: XV[GECEN[k]] = v
            if len(XV) == 40: break
        assert len(XV) == 40
        assert not KOS and not np.array_equal(R_VAR, h.R_VAR) and not np.array_equal(A_VAR, h.A_VAR)          # _yapay koruması
        assert all(not np.array_equal(XV[L], X_VAR[L]) for L in XV)
        R, XS = kos_kol(0, V0, R_VAR, A_VAR, XV)
        reg, _ = regresyon(R, list(XS.values()))
        ps = p_sira(R['rho'], [d['rho'] for d in XS.values()])
        kol_p = {}
        for kol in (1, 2, 4, 30):                       # kollar da yapay veride koşulur (yalnız özet)
            V = kol_verisi(kol); Rk, XSk = kos_kol(kol, V, R_VAR, A_VAR, XV)
            kol_p[str(kol)] = p_sira(Rk['rho'], [d['rho'] for d in XSk.values()])
        sp = spearmanr([d['rho'] for d in XS.values()], np.log([d['sy'] for d in XS.values()]))
        ek = ekilmis_dogrulama(sr0, V0['tab15'])
        out = dict(_meta=dict(kip='yapay', betik_sha=BETIK_SHA, P=P_ETKIN, c=c, surumler=SURUM), p_sira_yapay=ps, regresyon=reg,
                   kollar_p_yapay=kol_p, spearman_yapay=float(sp[0]), ekilmis=ek)
        json.dump(out, open('/tmp/h1_kontrol_yapay.json', 'w'), ensure_ascii=False, indent=1)
        print('YAPAY: boru hattı tamam; p_sıra (yapay, anlamsız) = %.3f; p_reg (yapay) = %.3f' % (ps, reg['p_reg']))
        print('kollar (yapay) p_sıra: %s · Spearman (yapay) = %.3f' % (', '.join('%s=%.3f' % kv for kv in kol_p.items()), sp[0]))
        print('c = %.5f' % c)
        for e in ek: print('ekilmiş ρ=%.2f p̄=%.2f  ρ̂/c ort=%.4f  se=%.4f  %s' % (e['rho'], e['pbar'], e['ort'], e['se'], 'GEÇTİ' if e['gecti'] else 'KALDI'))
        print('ekilmiş doğrulama: %s' % ('HEPSİ GEÇTİ' if all(e['gecti'] for e in ek) else 'KALAN VAR — dondurulmaz'))
        print('süre %.0f sn' % (time.time() - t0))
        return
    # ------------------------------------------------ GERÇEK KOŞU
    for f in ('h1_kontrol.json', 'elenenler_h1_kontrol.json', 'h1_kontrol_ara.json'):
        assert not os.path.exists(f), 'çıktı zaten var (tek koşu): %s' % f
    P_ETKIN = P
    ix0 = V0['ix']
    SY = {L: int((X_VAR[L][ix0] & ~h.A_VAR[ix0]).sum()) for L in GECEN}
    HAVUZ = [L for L in GECEN if SY[L] >= ESIK_SY]; K = len(HAVUZ)
    ESIK_ALTI = [L for L in GECEN if SY[L] < ESIK_SY]
    elen = {
        'kontrol_disi_lemma': dict(tur='lemma', sayi=len(TAM_DISI), liste=[dict(lemma=L, neden=DONEN[L]) for L in TAM_DISI],
                                   kismi=dict(sayi=len(KISMI), liste=[dict(lemma=L, donen=DONEN[L], gecen_bolut=GECEN_BOLUT[L]) for L in KISMI]),
                                   kaynak='ONKAYIT_h1_kontrol §3; KARARLAR md. 37c, 38a/d, 39a'),
        'kontrol_esik_alti': dict(tur='lemma', sayi=len(ESIK_ALTI), liste=[dict(lemma=L, sy=SY[L]) for L in ESIK_ALTI],
                                  kaynak='ONKAYIT_h1_kontrol §3; KARARLAR md. 37d'),
        '_meta': dict(lemmasiz_N_bolut=LEMMASIZ, betik_sha=BETIK_SHA)}
    json.dump(elen, open('elenenler_h1_kontrol.json', 'w'), ensure_ascii=False, indent=1)
    meta = dict(kip='kos', betik_sha=BETIK_SHA, esma_h14_sha=h.BETIK_SHA, girdi_sha=h.GIRDI_SHA, tohum='default_rng([20261205, 5, kol, j])',
                P=P, K=K, c=c, esik_sy=ESIK_SY, esik_p=ESIK_P, onkayit='notlar/ONKAYIT_h1_kontrol.md sürüm 3',
                onkayit_sha=hashlib.sha256(open(ONKAYIT, 'rb').read()).hexdigest() if os.path.exists(ONKAYIT) else None,
                surumler=SURUM, korluk='KISMEN BOZUK (ön-kayıt §7)', baslangic=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    if K < K_MIN:
        json.dump(dict(_meta=meta, durum='K < 19 — test koşulmadı (ön-kayıt §3); kullanıcıya sorulacak'), open('h1_kontrol.json', 'w'), ensure_ascii=False, indent=1)
        print('DURDU: K < %d (ön-kayıt §3). Kullanıcıya sorulacak.' % K_MIN); return
    XV = {L: X_VAR[L] for L in HAVUZ}
    R, XS = kos_kol(0, V0, h.R_VAR, h.A_VAR, XV)
    ps = p_sira(R['rho'], [XS[L]['rho'] for L in HAVUZ]); karar = ps <= ESIK_P
    reg, loo = regresyon(R, [XS[L] for L in HAVUZ])
    sp = spearmanr([XS[L]['rho'] for L in HAVUZ], np.log([XS[L]['sy'] for L in HAVUZ]))
    out = dict(_meta=meta, ana=dict(R=R, lemmalar=XS, p_sira=ps, hukum=CUMLE[karar]),
               regresyon=dict(reg, loo_artik=dict(zip(HAVUZ, loo))), tanilama=dict(spearman_rho_logsy=float(sp[0]), spearman_p=float(sp[1])), kollar={})
    json.dump(out, open('h1_kontrol_ara.json', 'w'), ensure_ascii=False, indent=1)          # ana sonuç ekrana basılmadan önce diske
    print('ANA: K = %d · p_sıra = %.4f · %s' % (K, ps, CUMLE[karar]), flush=True)
    for kol in (1, 2, 4, 30):
        V = kol_verisi(kol); Rk, XSk = kos_kol(kol, V, h.R_VAR, h.A_VAR, XV)
        out['kollar'][str(kol)] = dict(ad=KOLLAR[kol], R=Rk, lemmalar=XSk, p_sira=p_sira(Rk['rho'], [XSk[L]['rho'] for L in HAVUZ]))
        json.dump(out, open('h1_kontrol_ara.json', 'w'), ensure_ascii=False, indent=1)
        print('kol %d (%s): p_sıra = %.4f' % (kol, KOLLAR[kol], out['kollar'][str(kol)]['p_sira']), flush=True)
    out['_meta']['bitis'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); out['_meta']['sure_sn'] = round(time.time() - t0)
    json.dump(out, open('h1_kontrol.json', 'w'), ensure_ascii=False, indent=1)
    print('regresyon kolu: p_reg = %.4f · tanılama Spearman(ρ̂, log Σy) = %.3f' % (reg['p_reg'], sp[0]))
    print('süre %.0f sn' % (time.time() - t0))

SURUM = dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)
ONKAYIT = 'ONKAYIT_h1_kontrol.md'                       # dondurma sırasında calisma'ya kopyalanır; SHA _meta'ya yazılır
P_ETKIN = P
if __name__ == '__main__':
    main()
