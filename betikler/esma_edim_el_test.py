# -*- coding: utf-8 -*-
"""esma_edim_el_test.py — notlar/ONKAYIT_esma_edim_el.md §4-§5: H-e1 testinin el etiketiyle yeniden koşusu.
kullanım: python3 esma_edim_el_test.py <etiket.json> [--mekanik]   (--mekanik: sınama için mekanik sınıfı etiket say)
Girdi: esma_edim_dogrulama.json (token, ton, n), etiket.json (anahtar → {'sinif': 'E+' | 'E0' | '?'})."""
import json, sys, random, collections
d = json.load(open('esma_edim_dogrulama.json', encoding='utf-8')); R = d['token']
TON = json.load(open('esma_ton.json', encoding='utf-8'))['tablo']
if '--mekanik' in sys.argv: ET = {r['k']: {'sinif': r['sinif']} for r in R}
else: ET = json.load(open(sys.argv[1], encoding='utf-8'))
assert set(ET) == set(r['k'] for r in R), ('anahtar kümesi eş değil', len(ET), len(R))
for r in R: r['el'] = ET[r['k']]['sinif']; assert r['el'] in ('E+', 'E0', '?')
def bant(n): return '≤10' if n <= 10 else ('11-20' if n <= 20 else ('21-30' if n <= 30 else '>30'))
def ayetler(soru='disla', cikar=None):
    A = collections.defaultdict(list)
    for r in R: A[r['k'].rsplit(':', 1)[0]].append(r)
    out = []
    for k, L in A.items():
        if cikar and cikar(L): continue
        cl = [r['el'] for r in L]
        s = 'E+' if 'E+' in cl else ('E0' if all(c == 'E0' for c in cl) else '?')
        if s == '?':
            if soru == 'disla': continue
            s = soru
        out.append((bant(L[0]['n']), s, int(any(r['ton'] == 'celâl' for r in L))))
    return out
def test(X, ad, N=10000):
    rnd = random.Random(20261204)
    B = collections.defaultdict(list)
    for b, s, y in X: B[b].append((s, y))
    T = sum(y for b, s, y in X if s == 'E+'); nE = sum(1 for b, s, y in X if s == 'E+'); n0 = len(X) - nE; c0 = sum(y for b, s, y in X if s == 'E0')
    alt = 0
    for _ in range(N):
        t = 0
        for b, L in B.items():
            ys = [y for s, y in L]; k = sum(1 for s, y in L if s == 'E+'); rnd.shuffle(ys); t += sum(ys[:k])
        if t <= T: alt += 1
    p = (alt + 1) / (N + 1)
    bek = sum(sum(1 for s, y in L if s == 'E+') * sum(y for s, y in L) / len(L) for L in B.values())
    print('%-36s E+ %4d (celâl %3d = %.1f%%) | E0 %4d (celâl %3d = %.1f%%) | T=%d, beklenen %.1f | p=%.4f%s' % (ad, nE, T, 100 * T / max(1, nE), n0, c0, 100 * c0 / max(1, n0), T, bek, p, '  [GÜÇ YETERSİZ]' if nE < 30 else ''))
    return {'ad': ad, 'E+': nE, 'E0': n0, 'T': T, 'celal_E0': c0, 'beklenen': round(bek, 2), 'p': round(p, 5), 'guc_yetersiz': nE < 30,
            'bant': {b: {'E+': sum(1 for s, y in L if s == 'E+'), 'celal_E+': sum(y for s, y in L if s == 'E+'), 'E0': sum(1 for s, y in L if s == 'E0'), 'celal_E0': sum(y for s, y in L if s == 'E0')} for b, L in sorted(B.items())}}
def kappa(ciftler):
    C = collections.Counter(ciftler); n = sum(C.values())
    a, b, c, dd = C[('E+', 'E+')], C[('E+', 'E0')], C[('E0', 'E+')], C[('E0', 'E0')]
    po = (a + dd) / n; pe = ((a + b) * (a + c) + (c + dd) * (b + dd)) / n / n
    return n, round(po, 3), round((po - pe) / (1 - pe), 3), {'%s/%s' % k: v for k, v in C.items()}
print('el etiketi:', dict(collections.Counter(r['el'] for r in R)))
ANA = test(ayetler(), 'ANA (ayet düzeyi, el etiketi)'); print('  bantlar:', ANA['bant'])
KOL = [test(ayetler(soru='E+'), "kol: '?' → E+"), test(ayetler(soru='E0'), "kol: '?' → E0"),
       test([(bant(r['n']), r['el'], int(r['ton'] == 'celâl')) for r in R if r['el'] in ('E+', 'E0')], 'kol: token düzeyi'),
       test(ayetler(cikar=lambda L: {TON.get(r['lem'], {}).get('ad') for r in L} == {'azîz', 'hakîm'}), "kol: 'azîz + hakîm' çıkarılmış")]
UY = {'el_mekanik': kappa([(r['el'], r['sinif']) for r in R if r['el'] != '?' and r['sinif'] != '?'])}
try:
    KE = json.load(open('/home/claude/edim/kappa_el.json', encoding='utf-8'))['el']
    UY['el_onceki_orneklem'] = kappa([(ET[k]['sinif'], v) for k, v in KE.items() if ET[k]['sinif'] != '?'])
except Exception as e: UY['el_onceki_orneklem'] = str(e)
print('uyum (n, uyum, κ, tablo): el ↔ mekanik', UY['el_mekanik']); print('uyum: el ↔ önceki 100 örneklem', UY['el_onceki_orneklem'])
if '--mekanik' not in sys.argv:
    json.dump({'ana': ANA, 'kollar': KOL, 'uyum': UY}, open('esma_edim_el_test.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
