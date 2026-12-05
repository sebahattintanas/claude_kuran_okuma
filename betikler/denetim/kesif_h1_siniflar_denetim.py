# ÖN-KAYITLI DEĞİL — keşif. Denetim 14 denetçisinin bağımsız yeniden üretim betiği (tohum 1414141, P = 20.000).
# esma_h14.py yi içe aktarır, ana işlevi çağırmaz. Özgün keşif betiği (tohum [777, i]) kaydedilmemişti;
# ciktilar/kesif_h1_siniflar.json o özgün koşunun çıktısıdır, bu betik onu yeniden üretir (MC hatası içinde).
# Girdi dizini: düz çalışma kopyası (aşağıdaki chdir satırını kendi dizininize göre değiştirin).
import sys, os, json
sys.dont_write_bytecode = True
os.chdir('/tmp/denetim14/girdi'); sys.path.insert(0, '.')
sys.argv = ['x', '--kos']
import numpy as np, esma_h14 as e
V = e.veri()
assert len(V['ix']) == 6133
sn = V['sinif']; sr = V['sure']
assert (V['a'] == np.isin(sn, (0, 2))).all() and (V['r'] == np.isin(sn, (1, 2))).all()
bas = np.r_[0, np.where(np.diff(sr) != 0)[0] + 1]; n_s = np.diff(np.r_[bas, len(sr)]).astype(float)
G = {'R': sn == 1, 'A': sn == 0, 'AR': sn == 2, 'E': sn == 3, '0': sn == 4, 'lafiz(A+AR)': np.isin(sn, (0, 2)), 'Rab(R+AR)': np.isin(sn, (1, 2))}
P = 20000; out = {}
# ORTAK permütasyonlar (bütün göstergeler aynı karıştırmayı görür) -> sınıflar arası null bağıntısı da ölçülür
rng = np.random.default_rng(1414141)
nul = {k: [] for k in G}
for b in e.parti(P, 1000):
    taban, Pm = e.tabakali_perm(V['tab15'], b, rng)
    for k, g in G.items():
        y = g.astype(float); nul[k].append(e._h1_stat(e.uygula(y, taban, Pm), bas, n_s, y.sum() / len(y)))
for k, g in G.items():
    y = g.astype(float); pbar = y.sum() / len(y); goz = float(e._h1_stat(y, bas, n_s, pbar)); n = np.concatenate(nul[k]); nul[k] = n
    out[k] = dict(ayet=int(y.sum()), pay=pbar, goz=goz, null=float(n.mean()), oran=goz / n.mean(), p=(int((n >= goz).sum()) + 1) / (P + 1), nmax=float(n.max()),
                  z=(goz - n.mean()) / n.std(), binom_olcek=goz / (pbar * (1 - pbar)), null_olcek=float(n.mean()) / (pbar * (1 - pbar)))
    print('%-12s %5d %.4f goz=%.6f null=%.6f oran=%.3f p=%.5f z=%.1f goz/pq=%.5f null/pq=%.5f' % (k, out[k]['ayet'], pbar, goz, n.mean(), out[k]['oran'], out[k]['p'], out[k]['z'], out[k]['binom_olcek'], out[k]['null_olcek']))
# sûre sayıları
S = sorted(set(sr.tolist()))
def say(g, s): m = sr == s; return int(g[m].sum()), int(m.sum())
for ad, k, s in [('Nisa A', 'A', 4), ('Tevbe A', 'A', 9), ('Maide A', 'A', 5), ('Bakara A', 'A', 2), ('AliImran A', 'A', 3), ('Nur A', 'A', 24), ('Enfal A', 'A', 8), ('Ahzab A', 'A', 33), ('Mucadele A', 'A', 58), ('Suara A', 'A', 26),
                  ('Enam AR', 'AR', 6), ('AliImran AR', 'AR', 3), ('Bakara AR', 'AR', 2), ('Zumer AR', 'AR', 39), ('Hud AR', 'AR', 11), ('Sura AR', 'AR', 42), ('Araf AR', 'AR', 7), ('Suara AR', 'AR', 26),
                  ('Araf Rab', 'Rab(R+AR)', 7), ('Enam Rab', 'Rab(R+AR)', 6), ('Hud Rab', 'Rab(R+AR)', 11), ('Kehf Rab', 'Rab(R+AR)', 18), ('Isra Rab', 'Rab(R+AR)', 17), ('Nisa Rab', 'Rab(R+AR)', 4), ('Tevbe Rab', 'Rab(R+AR)', 9), ('Vakia Rab', 'Rab(R+AR)', 56), ('Nur Rab', 'Rab(R+AR)', 24)]:
    print(ad, '%d/%d' % say(G[k], s), end=' | ')
print()
# katkı sıralaması: n_s (p_s - pbar)^2 / N
for k in ('A', 'AR', 'Rab(R+AR)', '0', 'R', 'E'):
    y = G[k].astype(float); pbar = y.mean(); ks = np.add.reduceat(y, bas); c = n_s * (ks / n_s - pbar) ** 2 / n_s.sum()
    o = np.argsort(-c)[:10]
    print(k, [(int(sr[bas[i]]), int(ks[i]), int(n_s[i]), '+' if ks[i] / n_s[i] > pbar else '-', round(c[i] / c.sum(), 3)) for i in o])
# (c) '0' ile A aynası: sûre payları arası korelasyon ve ayrıştırma
pa = np.add.reduceat(G['A'].astype(float), bas) / n_s; p0 = np.add.reduceat(G['0'].astype(float), bas) / n_s
w = n_s / n_s.sum()
def wcov(x, y): return float((w * (x - (w * x).sum()) * (y - (w * y).sum())).sum())
print('agirlikli r(A,0)=%.3f' % (wcov(pa, p0) / (wcov(pa, pa) * wcov(p0, p0)) ** .5))
names = ['A', 'R', 'AR', 'E', '0']; PS = {k: np.add.reduceat(G[k].astype(float), bas) / n_s for k in names}
print('kovaryans matrisi (ağırlıklı, gözlenen):')
for a in names: print(a, ' '.join('%+.5f' % wcov(PS[a], PS[b]) for b in names))
# var(0) = var(1 - A - R - AR - E) ; A dışı payın (R+AR+E) katkısı
x = PS['R'] + PS['AR'] + PS['E']
print('var0=%.5f varA=%.5f var(R+AR+E)=%.5f 2cov(A,R+AR+E)=%.5f' % (wcov(p0, p0), wcov(pa, pa), wcov(x, x), 2 * wcov(pa, x)))
# '0' in A-dışı ayetler içindeki koşullu payı: 0/(0+R+E) yayılımı? -- yalnız betimleme: A'yı çıkarınca '0' a bağlı ne kalıyor
# null'lar arası korelasyon (ortak permütasyon)
print('null korelasyonu A-0: %.3f, R-0: %.3f, A-R: %.3f' % (np.corrcoef(nul['A'], nul['0'])[0, 1], np.corrcoef(nul['R'], nul['0'])[0, 1], np.corrcoef(nul['A'], nul['R'])[0, 1]))
json.dump(out, open('/tmp/denetim14/yeniden.json', 'w'), indent=1)
