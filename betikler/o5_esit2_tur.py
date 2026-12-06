# -*- coding: utf-8 -*-
"""o5_esit2_tur.py — O5/1: esit2 çiftlerine otomatik FARK TÜRÜ (KARARLAR md. 54e, 2026-12-06, kullanıcı "A").
esit2 DEĞİŞMEZ; yeni alan ayrı dosyada. Kelime = morph kelimesi (S:A:W), harekesiz yüzey (و/ف önekli kelime tek birim).
Türler (sırayla ilk uyan):
  tam          — kademe 'tam' (benzerlik 1,0)
  bas_baglac   — tek fark ilk kelimede baştaki و / ف (ya da yalnız biri baştaki bağlacı taşıyor)
  sira         — kelime çok-kümesi aynı, sıra farklı
  ek_farki     — yalnız 1:1 değişimler ve her değişen çiftin kökü aynı (şahıs / sayı / kalıp eki)
  tek_ikame    — tam bir kelime 1:1 değişiyor, kökler farklı
  ekleme_cikarma — yalnız ekleme ya da çıkarma işlemleri
  coklu        — öteki her şey (birden çok türün karışımı; kalıp yankısı vb. bu türden elle ayrılır)
Ayrıca 'benzer' kademesinden 50 çift (seed 20261206) elle okunmak üzere ciktilar/o5_esit2_orneklem.txt'e yazılır.
Çıktı: tablolar/esit2_tur.json"""
import os, json, re, random, difflib
from collections import defaultdict, Counter
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HSZ = lambda s: re.sub(r'[ً-ٰٟۖ-ۭـ]', '', s).replace('ٱ', 'ا')
K = defaultdict(lambda: defaultdict(str)); ROOT = defaultdict(lambda: defaultdict(str))
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t'); s, a, w, _ = map(int, p[0].split(':'))
    K[(s, a)][w] += p[1]; m = re.search(r'ROOT:([^|]+)', p[3])
    if m and not ROOT[(s, a)][w]: ROOT[(s, a)][w] = m.group(1)
def kel(k): d = K[k]; return [HSZ(d[i]) for i in sorted(d)]
def kok(k): d = K[k]; return [ROOT[k][i] for i in sorted(d)]
def baglacsiz(ws): return [re.sub(r'^[وف](?=..)', '', ws[0])] + ws[1:] if ws else ws
D = json.load(open(os.path.join(KOK, 'ciktilar/defter.json'), encoding='utf-8'))
cift = {}
for r in D:
    s, a = r['k'] if isinstance(r['k'], (list, tuple)) else map(int, str(r['k']).split(':'))
    for s2, a2, sk, kad in r.get('esit2') or []:
        key = tuple(sorted([(s, a), (s2, a2)]))
        cift[key] = (sk, kad)
def tur(x, y, kad):
    if kad == 'tam': return 'tam'
    A, B = kel(x), kel(y)
    if A == B: return 'tam_hsz'
    if baglacsiz(A) == baglacsiz(B) or (A and A[1:] == B and A[0] in ('و', 'ف')) or (B and B[1:] == A and B[0] in ('و', 'ف')):
        return 'bas_baglac'
    if sorted(A) == sorted(B): return 'sira'
    ops = [o for o in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes() if o[0] != 'equal']
    if all(o[0] in ('insert', 'delete') for o in ops): return 'ekleme_cikarma'
    if all(o[0] == 'replace' and o[2] - o[1] == o[4] - o[3] for o in ops):
        ka, kb = kok(x), kok(y)
        par = [(ka[i], kb[j]) for o in ops for i, j in zip(range(o[1], o[2]), range(o[3], o[4]))]
        if all(p and p == q for p, q in par): return 'ek_farki'
        if len(par) == 1: return 'tek_ikame'
    return 'coklu'
T = {}
for (x, y), (sk, kad) in sorted(cift.items()):
    T['%d:%d|%d:%d' % (x + y)] = {'benzerlik': sk, 'kademe': kad, 'tur': tur(x, y, kad)}
say = Counter((v['kademe'], v['tur']) for v in T.values())
meta = {'karar': 'KARARLAR md. 54e', 'tarih': '2026-12-06', 'cift': len(T), 'dagilim': {'%s/%s' % k: n for k, n in sorted(say.items())}}
benzer = sorted(k for k, v in T.items() if v['kademe'] == 'benzer')
orn = sorted(random.Random(20261206).sample(benzer, min(50, len(benzer))))
meta['orneklem'] = orn
json.dump({'_meta': meta, **T}, open(os.path.join(KOK, 'tablolar/esit2_tur.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(os.path.join(KOK, 'ciktilar/o5_esit2_orneklem.txt'), 'w', encoding='utf-8') as f:
    for k in orn:
        x, y = [tuple(map(int, z.split(':'))) for z in k.split('|')]
        f.write('%s  %.3f  %s\n  A %s\n  B %s\n' % (k, T[k]['benzerlik'], T[k]['tur'], ' '.join(kel(x)), ' '.join(kel(y))))
print(json.dumps(meta['dagilim'], ensure_ascii=False, indent=1), len(T), 'çift;', len(benzer), 'benzer')
