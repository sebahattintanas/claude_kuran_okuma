# geliştirme kümesi uyumu — YALNIZ sûre 2:21-8 ve 33-114 (doğrulama kümesi açılmaz)
import sys, collections; sys.path.insert(0, '.')
import esma_suzgec as z, esma_el
G = {k: v for k, v in esma_el.KARAR.items() if not (k.startswith('2:') and int(k.split(':')[1]) <= 20)
     and not (k.startswith('1:') or 9 <= int(k.split(':')[0]) <= 32)}
c = collections.Counter(); yan = []; ned = collections.Counter()
for k, v in G.items():
    s, a, w = map(int, k.split(':')); o, nd = z.karar2(s, a, w); c[(v, o)] += 1; ned[(nd, v)] += 1
    if o != v: yan.append((k, v, o, nd))
n = sum(c.values()); tp, fn, fp, tn = c[('ilahi','ilahi')], c[('ilahi','degil')], c[('degil','ilahi')], c[('degil','degil')]
po = (tp + tn) / n; pe = ((tp+fn)*(tp+fp) + (tn+fp)*(tn+fn)) / n / n
print('n=%d TP=%d FN=%d FP=%d TN=%d  kappa=%.3f recall=%.3f precision=%.3f' % (n, tp, fn, fp, tn, (po-pe)/(1-pe), tp/(tp+fn), tp/(tp+fp)))
if '-v' in sys.argv:
    for k, v, o, nd in yan:
        if len(sys.argv) > 2 and sys.argv[2] != nd: continue
        s, a, w = map(int, k.split(':')); ay = z.W[(s, a)]
        print(k, 'el=' + v, ' '.join(('[%s]' if x == w else '%s') % z.tur(ay[x]) for x in range(max(1, w-6), w+1)), '|'.join(z.esma_seg(ay[w])[1][:6]))
for nd in sorted(set(x for x, _ in ned)): print('  %-22s ilahi %4d  degil %4d' % (nd, ned[(nd, 'ilahi')], ned[(nd, 'degil')]))
import json
K = json.load(open('esma_kayit.json'))
tum = uy = ad = aduy = 0
for key, r in K.items():
    if key.startswith('_'): continue
    s, a = map(int, key.split(':'))
    if (s == 2 and a <= 20) or s == 1 or 9 <= s <= 32: continue
    m = [w for w, L in r['son3'] if L in z.SET]
    el = any(esma_el.KARAR.get('%s:%d' % (key, w)) == 'ilahi' for w in m); su = any(z.karar(s, a, w) == 'ilahi' for w in m)
    tum += 1; uy += el == su
    if m: ad += 1; aduy += el == su
print('mühür uyumu: tüm ayetler %d/%d = %.3f · son üçte esmâ lemması olan ayetler %d/%d = %.3f' % (uy, tum, uy/tum, aduy, ad, aduy/ad))
