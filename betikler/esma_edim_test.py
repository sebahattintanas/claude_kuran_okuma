# -*- coding: utf-8 -*-
"""esma_edim_test.py — notlar/ONKAYIT_esma_edim.md §5 H-e1 testi (dondurulmuş tanım; bu betik yalnız §5'i uygular).
Girdi: esma_edim_<kume>.json (esma_edim.py çıktısı). kullanım: python3 esma_edim_test.py kesif|dogrulama
Birim ayet; ayet sınıfı: 'ilahi' tokenlardan en az biri E+ → E+; hepsi E0 → E0; geri kalan '?'.
Sonuç: ayetin 'ilahi' tokenlarından en az biri 'celâl' tonlu. T = E+ ayetler içindeki celâl'li ayet sayısı.
Null: E+ / E0 etiketleri uzunluk bandı içinde karıştırılır; 10.000 permütasyon; tohum 20261204; tek yönlü (alt kuyruk)."""
import json, sys, random, collections
kume = sys.argv[1]
d = json.load(open('esma_edim_%s.json' % kume, encoding='utf-8')); R = d['token']
TON = json.load(open('esma_ton.json', encoding='utf-8'))['tablo']
def bant(n): return '≤10' if n <= 10 else ('11-20' if n <= 20 else ('21-30' if n <= 30 else '>30'))
def ayetler(R, key='sinif', soru='disla', cikar=None):
    A = collections.defaultdict(list)
    for r in R: A[r['k'].rsplit(':', 1)[0]].append(r)
    out = []
    for k, L in A.items():
        if cikar and cikar(L): continue
        cl = [r[key] for r in L]
        s = 'E+' if 'E+' in cl else ('E0' if all(c == 'E0' for c in cl) else '?')
        if s == '?':
            if soru == 'disla': continue
            s = soru
        out.append((bant(L[0]['n']), s, int(any(r['ton'] == 'celâl' for r in L))))
    return out
def tokenlar(R):
    return [(bant(r['n']), r['sinif'], int(r['ton'] == 'celâl')) for r in R if r['sinif'] in ('E+', 'E0')]
def test(X, ad, N=10000):
    rnd = random.Random(20261204)
    B = collections.defaultdict(list)
    for b, s, y in X: B[b].append((s, y))
    T = sum(y for b, s, y in X if s == 'E+')
    nE = sum(1 for b, s, y in X if s == 'E+'); n0 = sum(1 for b, s, y in X if s == 'E0')
    c0 = sum(y for b, s, y in X if s == 'E0')
    alt = 0
    for _ in range(N):
        t = 0
        for b, L in B.items():
            ys = [y for s, y in L]; k = sum(1 for s, y in L if s == 'E+')
            rnd.shuffle(ys); t += sum(ys[:k])
        if t <= T: alt += 1
    p = (alt + 1) / (N + 1)
    bek = sum(sum(1 for s, y in L if s == 'E+') * sum(y for s, y in L) / len(L) for L in B.values())
    print('%-34s E+ %4d (celâl %3d = %.1f%%) | E0 %4d (celâl %3d = %.1f%%) | T=%d, null beklenen %.1f | p=%.4f%s' % (
        ad, nE, T, 100 * T / max(1, nE), n0, c0, 100 * c0 / max(1, n0), T, bek, p, '  [GÜÇ YETERSİZ: E+ < 30]' if nE < 30 else ''))
    return {'ad': ad, 'E+': nE, 'E0': n0, 'T': T, 'celal_E0': c0, 'beklenen': round(bek, 2), 'p': round(p, 5), 'guc_yetersiz': nE < 30,
            'bant': {b: {'E+': sum(1 for s, y in L if s == 'E+'), 'celal_E+': sum(y for s, y in L if s == 'E+'), 'E0': sum(1 for s, y in L if s == 'E0'), 'celal_E0': sum(y for s, y in L if s == 'E0')} for b, L in sorted(B.items())}}
print('küme:', kume, '|', d['etiket'], '| token', len(R))
ANA = test(ayetler(R), 'H-e1 ANA (ayet düzeyi)')
print('  bantlar:', ANA['bant'])
KOL = [test(ayetler(R, 'sinif_genis'), 'kol: Ş geniş'), test(ayetler(R, 'sinif_dar'), 'kol: A dar'),
       test(ayetler(R, soru='E+'), "kol: '?' → E+"), test(ayetler(R, soru='E0'), "kol: '?' → E0"),
       test(tokenlar(R), 'kol: token düzeyi'),
       test(ayetler(R, cikar=lambda L: {TON.get(r['lem'], {}).get('ad') for r in L} == {'azîz', 'hakîm'}), "kol: 'azîz + hakîm' ayetleri çıkarılmış")]
json.dump({'kume': kume, 'etiket': d['etiket'], 'ana': ANA, 'kollar': KOL}, open('esma_edim_test_%s.json' % kume, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
