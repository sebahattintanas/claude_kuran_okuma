# -*- coding: utf-8 -*-
"""o9_tur_birlestir.py — O9 (a) ajan turu çıktılarını birleştirir (KARARLAR md. 54n).
Girdi: /home/claude/o9_tur/parti_NN/{girdi,cikti}.json, ornek_N/ (uyum). Ham çıktılar depoya tablolar/o9_tur/ altına kopyalanır.
Yazar:
  tablolar/kok_lemma_turkce.json — 'kok_miras' lemmalar ajan karşılığıyla güncellenir (kaynak 'ajan_o9', 'emin' alanı);
                                    eski miras karşılığı 'kok_karsiligi' alanında kalır
  tablolar/o9_kok_eksik_oneri.json — eksik=true kökler (öneri + gerekçe); kok_turkce.json'a UYGULANMAZ (karar ayrı)
  ciktilar/o9_uyum.json — uyum: kök 'eksik' ikili kararında Cohen κ; lemma karşılıklarında içerik kelimesi örtüşmesi (Jaccard)"""
import os, json, re, glob, shutil, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TUR = os.environ.get('TUR_DIZIN') or os.path.join(KOK, 'tablolar/o9_tur/kaynak')  # md. 55o: sabit yol kaldırıldı; ham girdi+çıktı aynası depoda
os.makedirs(os.path.join(KOK, 'tablolar/o9_tur'), exist_ok=True)
P = {}
for d in sorted(glob.glob(TUR + '/parti_*')):
    g = json.load(open(d + '/girdi.json', encoding='utf-8')); c = json.load(open(d + '/cikti.json', encoding='utf-8'))
    beklenen_l = {x['anahtar'] for x in g if x['tur'] == 'lemma'}; beklenen_k = {x['kok'] for x in g if x['tur'] == 'kok'}
    assert set(c['lemma']) == beklenen_l, (d, len(beklenen_l ^ set(c['lemma'])))
    assert set(c['kok']) == beklenen_k, (d, beklenen_k ^ set(c['kok']))
    P[os.path.basename(d)] = c
    shutil.copy(d + '/cikti.json', os.path.join(KOK, 'tablolar/o9_tur', os.path.basename(d) + '.json'))
# birleştir
p = os.path.join(KOK, 'tablolar/kok_lemma_turkce.json'); KL = json.load(open(p, encoding='utf-8'))
n_l = 0; emin_degil = []
for c in P.values():
    for k, v in c['lemma'].items():
        e = KL[k]; assert e['kaynak'] == 'kok_miras', k
        KL[k] = {'karsilik': v['karsilik'], 'kaynak': 'ajan_o9', 'emin': bool(v.get('emin', True)), 'kok_karsiligi': e['karsilik'], 'n': e['n']}
        n_l += 1
        if not v.get('emin', True): emin_degil.append(k)
say = collections.Counter(v['kaynak'] for k, v in KL.items() if not k.startswith('_'))
KL['_meta']['kaynak_cift'] = dict(say); KL['_meta']['o9_tur'] = {'karar': 'KARARLAR md. 54n', 'lemma': n_l, 'emin_degil': len(emin_degil)}
KL['_meta'].pop('kaynak_token', None)
json.dump(KL, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
eksik = {k: v for c in P.values() for k, v in c['kok'].items() if v.get('eksik')}
json.dump({'_meta': {'karar': 'KARARLAR md. 54n', 'not': "ajan önerileri; kok_turkce.json'a uygulanmadı", 'kok_tarandi': sum(len(c['kok']) for c in P.values()), 'eksik': len(eksik)},
           **eksik}, open(os.path.join(KOK, 'tablolar/o9_kok_eksik_oneri.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# uyum
w = lambda s: {x for x in re.findall(r"[a-zçğıöşüâîû']{3,}", s.lower())}
U = {'parti': {}}; a = []; b = []; jac = []
for d in sorted(glob.glob(TUR + '/ornek_*')):
    if not os.path.exists(d + '/cikti.json'): continue
    kay = open(d + '/KAYNAK.txt').read().strip(); c2 = json.load(open(d + '/cikti.json', encoding='utf-8')); c1 = P[kay]
    shutil.copy(d + '/cikti.json', os.path.join(KOK, 'tablolar/o9_tur', os.path.basename(d) + '_' + kay + '.json'))
    for k in c1['kok']: a.append(bool(c1['kok'][k].get('eksik'))); b.append(bool(c2['kok'].get(k, {}).get('eksik')))
    js = [len(w(c1['lemma'][k]['karsilik']) & w(c2['lemma'][k]['karsilik'])) / max(1, len(w(c1['lemma'][k]['karsilik']) | w(c2['lemma'][k]['karsilik'])))
          for k in c1['lemma'] if k in c2['lemma']]
    jac += js; U['parti'][kay] = {'lemma': len(js), 'jaccard_ort': round(sum(js) / max(1, len(js)), 3), 'ortak_kelime_var': sum(1 for x in js if x > 0)}
n = len(a); po = sum(x == y for x, y in zip(a, b)) / max(1, n)
pa = sum(a) / max(1, n); pb = sum(b) / max(1, n); pe = pa * pb + (1 - pa) * (1 - pb)
U['kok_eksik'] = {'n': n, 'uyum': round(po, 3), 'kappa': round((po - pe) / (1 - pe), 3) if pe < 1 else None, 'eksik_1': sum(a), 'eksik_2': sum(b)}
U['lemma'] = {'n': len(jac), 'jaccard_ort': round(sum(jac) / max(1, len(jac)), 3), 'ortak_kelime_var_orani': round(sum(1 for x in jac if x > 0) / max(1, len(jac)), 3)}
json.dump(U, open(os.path.join(KOK, 'ciktilar/o9_uyum.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({'lemma': n_l, 'emin_degil': len(emin_degil), 'kok_eksik': len(eksik), 'kaynak': dict(say), 'uyum': U}, ensure_ascii=False, indent=1))
