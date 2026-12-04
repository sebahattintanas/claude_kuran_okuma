# -*- coding: utf-8 -*-
"""esma_suzgec_dogrulama.py — ön-kayıt §4.2 kabul eşiği: e_suzgec ↔ e_el (token κ, ilâhî duyarlılık / kesinlik,
ayet düzeyi mühür uyumu — dar payda, §8.5). cwd = calisma.
kullanım: python3 esma_suzgec_dogrulama.py gelistirme            (betik denemesi; geliştirme kümesi)
          python3 esma_suzgec_dogrulama.py dogrulama DOSYA.json  (TEK KOŞU; sûre 1, 9-32 + 2:1-20)"""
import sys, json, collections
import esma_suzgec as z, esma_el
kume = sys.argv[1]
def dogrulamada(s, a): return s == 1 or 9 <= s <= 32 or (s == 2 and a <= 20)
EL = {}
if kume == 'gelistirme':
    for k, v in esma_el.KARAR.items():
        s, a, w = map(int, k.split(':'))
        if not dogrulamada(s, a): EL[(s, a, w)] = v
else:
    for e in json.load(open(sys.argv[2], encoding='utf-8')):
        s, a, w = map(int, e['k'].split(':')); assert dogrulamada(s, a); EL[(s, a, w)] = e['karar']
    for k, v in esma_el.KARAR.items():
        s, a, w = map(int, k.split(':'))
        if s == 2 and a <= 20: EL[(s, a, w)] = v
# küme, süzgecin kendi token sayımıyla birebir örtüşmeli
TOK = {(s, a, w) for (s, a) in z.W if dogrulamada(s, a) == (kume == 'dogrulama') and (kume == 'dogrulama' or (s, a, 0) or True)
       for w, L in z.tokenlar(s, a)}
if kume == 'gelistirme': TOK = {t for t in TOK if t in EL}      # geliştirme: kayıtlı kararlar
assert TOK == set(EL), 'token kümesi ↔ el kararları örtüşmüyor: %d / %d, fark %s' % (len(TOK), len(EL), sorted(TOK ^ set(EL))[:10])
c = collections.Counter(); yan = []
for t in sorted(EL):
    o, nd = z.karar2(*t); c[(EL[t], o)] += 1
    if o != EL[t]: yan.append({'k': '%d:%d:%d' % t, 'lem': dict(z.tokenlar(t[0], t[1]))[t[2]], 'el': EL[t], 'suzgec': o, 'neden': nd})
n = sum(c.values()); tp, fn, fp, tn = c[('ilahi', 'ilahi')], c[('ilahi', 'degil')], c[('degil', 'ilahi')], c[('degil', 'degil')]
po = (tp + tn) / n; pe = ((tp + fn) * (tp + fp) + (tn + fp) * (tn + fn)) / n / n
kappa, rec, pre = (po - pe) / (1 - pe), tp / (tp + fn), tp / (tp + fp)
ZAMIR = {'PRON', 'DEM', 'REL', 'T', 'LOC', 'COND', 'INTG'}
def son3(s, a):
    ic = [(w, z.lem(f)) for w, g in sorted(z.W[(s, a)].items()) for t, f in g
          if t == 'N' and z.lem(f) and not (set(f) & ZAMIR) and (any(x.startswith('ROOT:') for x in f) or 'PN' in f)]
    return ic[-3:]
dar = daruy = tum = tumuy = 0; myan = []
for (s, a) in sorted(z.W):
    if dogrulamada(s, a) != (kume == 'dogrulama'): continue
    m = [w for w, L in son3(s, a) if L in z.SET]
    if kume == 'gelistirme' and any((s, a, w) not in EL for w in m): continue
    el = any(EL[(s, a, w)] == 'ilahi' for w in m); su = any(z.karar(s, a, w) == 'ilahi' for w in m)
    tum += 1; tumuy += el == su
    if m:
        dar += 1; daruy += el == su
        if el != su: myan.append({'k': '%d:%d' % (s, a), 'el': el, 'suzgec': su})
muhur = daruy / dar
gec = kappa >= 0.80 and rec >= 0.90 and pre >= 0.90 and muhur >= 0.90
print('küme %s · n=%d · el ilahi+süzgeç ilahi %d · el ilahi+süzgeç degil %d · el degil+süzgeç ilahi %d · ikisi degil %d' % (kume, n, tp, fn, fp, tn))
print('kappa %.3f (eşik 0,80) · duyarlılık %.3f (0,90) · kesinlik %.3f (0,90)' % (kappa, rec, pre))
print('mühür uyumu dar payda %d/%d = %.3f (0,90) · geniş payda %d/%d = %.3f (yalnız rapor)' % (daruy, dar, muhur, tumuy, tum, tumuy / tum))
print('HÜKÜM: %s' % ('eşik GEÇİLDİ — e_suzgec ana tanım' if gec else 'eşik GEÇİLEMEDİ — e_el ana tanım, süzgeç yalnız raporlanır'))
json.dump(dict(kume=kume, n=n, matris=dict(tp=tp, fn=fn, fp=fp, tn=tn), kappa=kappa, duyarlilik=rec, kesinlik=pre,
               muhur_dar=[daruy, dar], muhur_genis=[tumuy, tum], gecti=gec, uyusmayan_token=yan, uyusmayan_muhur=myan),
          open('esma_suzgec_%s.json' % kume, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
