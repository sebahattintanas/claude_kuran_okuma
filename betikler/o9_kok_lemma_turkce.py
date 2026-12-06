# -*- coding: utf-8 -*-
"""o9_kok_lemma_turkce.py — O9 + O5/3: (kök, lemma) Türkçe karşılık tablosu (KARARLAR md. 52b, 54g, 54m; kullanıcı "B ana, sonra a'ya
gerek var mı bakalım"). kok_turkce.json DEĞİŞMEZ. Kaynak sırası:
  1. kok_anlam_tablosu.json (kavram ayrımı; 430 kök) → kaynak 'kavram_tablosu'
  2. tablolar/girdi/o9_lemma_el_karsilik.txt — çok lemmalı köklerde tabloda olmayan, frekansı ≥ 20 lemmalar (158; Claude, 2026-12-06) → 'el'
  3. tek lemmalı kök → kök karşılığı → 'kok_tek_lemma'
  4. kalan → kök karşılığı miras, 'lemma_karsiligi_yok' bayrağı → 'kok_miras'
Çıktı: tablolar/kok_lemma_turkce.json (anahtar 'kök|lemma')"""
import os, re, json, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = lambda s: re.sub(r'[ً-ْٰ]', '', s)
c = collections.Counter(); kok = collections.defaultdict(set)
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.split('\t'); r = re.search(r'ROOT:([^|]+)', p[3]); m = re.search(r'LEM:([^|\n]+)', p[3])
    if r and m: c[(r.group(1), m.group(1))] += 1; kok[r.group(1)].add(m.group(1))
T = json.load(open(os.path.join(KOK, 'tablolar/kok_anlam_tablosu.json'), encoding='utf-8'))
G = json.load(open(os.path.join(KOK, 'tablolar/kok_turkce.json'), encoding='utf-8'))
def tablo(r, L):
    e = T.get(r, {})
    if not isinstance(e, dict): return None
    sed = re.sub(r'[ً-ِْٰ]', '', L)
    for a in (L, sed, N(L)):
        if a in e: return e[a]
EL = {}
for satir in open(os.path.join(KOK, 'tablolar/girdi/o9_lemma_el_karsilik.txt'), encoding='utf-8'):
    r, L, g = satir.rstrip('\n').split('|'); EL[(r, L)] = g
for (r, L) in EL: assert (r, L) in c, ('korpusta yok', r, L)
R = {}
for (r, L), n in sorted(c.items()):
    k = '%s|%s' % (r, L); g0 = G.get(r, '')
    if len(kok[r]) == 1: R[k] = {'karsilik': g0, 'kaynak': 'kok_tek_lemma', 'n': n}
    elif tablo(r, L): R[k] = {'karsilik': tablo(r, L), 'kaynak': 'kavram_tablosu', 'n': n}
    elif (r, L) in EL: R[k] = {'karsilik': EL[(r, L)], 'kaynak': 'el', 'n': n}
    else: R[k] = {'karsilik': g0, 'kaynak': 'kok_miras', 'lemma_karsiligi_yok': True, 'n': n}
say = collections.Counter(v['kaynak'] for v in R.values()); tok = collections.Counter()
for v in R.values(): tok[v['kaynak']] += v['n']
meta = {'karar': 'KARARLAR md. 54m', 'tarih': '2026-12-06', 'cift': len(R), 'kaynak_cift': dict(say), 'kaynak_token': dict(tok)}
json.dump({'_meta': meta, **R}, open(os.path.join(KOK, 'tablolar/kok_lemma_turkce.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(meta, ensure_ascii=False, indent=1))
