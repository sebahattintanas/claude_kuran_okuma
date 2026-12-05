# nakarat envanteri — betimleme (hipotez testi değil). cwd = calisma. Çıktı: nakarat_envanter.json
import json, collections, difflib
import sys; sys.path.insert(0, "."); import esma_suzgec as z, esma_el
ZAM = {'PRON','DEM','REL','T','LOC','COND','INTG'}
F = {}; B = {}
for l in open('morph.txt', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) >= 4:
        k = tuple(map(int, p[0].split(':')[:3])); F[k] = F.get(k, '') + p[1]; B.setdefault(k, []).append(p[1])
def kel(s, a):                                    # ayetin kelime dizisi: kelime = bölüt lemmaları; lemmasız bölütte harekesiz BİÇİM
    # (denetim 5 H1 düzeltmesi: önceki sürüm lemmasız bölütte POS etiketini kullanıyor, zamirleri ve mukattaayı çökertiyordu)
    return tuple('+'.join(z.lem(f) or z.isk(B[(s, a, w)][i]) for i, (p, f) in enumerate(g)) for w, g in sorted(z.W[(s, a)].items()))
def metin(s, a, bas=None, son=None):
    ws = sorted(z.W[(s, a)]); ws = ws[bas:son]; return ' '.join(F[(s, a, w)] for w in ws)
def ilahi(s, a): return [(w, L) for w, L in z.tokenlar(s, a) if esma_el.KARAR.get('%d:%d:%d' % (s, a, w)) == 'ilahi']
def son3(s, a):
    ic = [(w, z.lem(f)) for w, g in sorted(z.W[(s, a)].items()) for t, f in g if t == 'N' and z.lem(f) and not (set(f) & ZAM) and (any(x.startswith('ROOT:') for x in f) or 'PN' in f)]
    return ic[-3:]
def muhur(s, a): return any(esma_el.KARAR.get('%d:%d:%d' % (s, a, w)) == 'ilahi' for w, L in son3(s, a) if L in z.SET)
SURE = collections.defaultdict(list)
for (s, a) in sorted(z.W): SURE[s].append(a)
K = {k: kel(*k) for k in z.W}
# 1) tam tekrar öbekleri
tam = []
for s, ays in SURE.items():
    g = collections.defaultdict(list)
    for a in ays: g[K[(s, a)]].append(a)
    for t, v in g.items():
        if len(v) > 1: tam.append(dict(sure=s, ayetler=v, kelime=len(t), metin=metin(s, v[0]), ilahi=[L for w, L in ilahi(s, v[0])], muhur=muhur(s, v[0])))
tamset = {(g['sure'], a) for g in tam for a in g['ayetler']}
# 2) yakın tekrar: aynı sûrede, tam tekrar olmayan, benzerlik >= 0.75, en az 3 kelime
par = {}
def bul(x):
    while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
    return x
for s, ays in SURE.items():
    idx = collections.defaultdict(set)
    for a in ays:
        for wd in set(K[(s, a)]): idx[wd].add(a)
    for a in ays:
        t = K[(s, a)]
        if len(t) < 3: continue
        aday = collections.Counter(b for wd in set(t) for b in idx[wd] if b > a)
        for b, ort in aday.items():
            u = K[(s, b)]
            if len(u) < 3 or t == u or ort < 0.6 * max(len(set(t)), len(set(u))): continue
            if difflib.SequenceMatcher(None, t, u, autojunk=False).ratio() >= 0.75: par[bul((s, a))] = bul((s, b))
yak = collections.defaultdict(list)
for x in list(par): yak[bul(x)].append(x)
yakin = [dict(sure=v[0][0], ayetler=sorted(a for _, a in v), ornekler=[metin(*x) for x in sorted(v)[:3]],
              ilahi_ayet=sum(bool(ilahi(*x)) for x in v), muhurlu=sum(muhur(*x) for x in v)) for v in yak.values()]
# 3) kapanış kalıbı: son k kelimesi (k>=3) aynı sûrede en az 3 ayette ortak; her ayet için en uzun ortak kapanış
kap = collections.defaultdict(list)
for s, ays in SURE.items():
    say = collections.Counter()
    for a in ays:
        t = K[(s, a)]
        for k in range(3, len(t) + 1): say[t[-k:]] += 1
    for a in ays:
        t = K[(s, a)]; en = None
        for k in range(len(t), 2, -1):
            if say[t[-k:]] >= 3: en = t[-k:]; break
        if en: kap[(s, en)].append(a)
# iç içe kalıpları sadeleştirme yok: her ayet kendi en uzun kalıbına yazılır; aynı (sûre, kalıp) öbeği
kapanis = []
for (s, t), v in kap.items():
    a0 = v[0]; n = len(t); tum = len(K[(s, a0)]) == n
    kapanis.append(dict(sure=s, ayetler=v, k=n, tam_ayet=tum, metin=metin(s, a0, -n), ilahi_ayet=sum(bool([1 for w, L in ilahi(s, a) if w > len(K[(s, a)]) - n]) for a in v), muhurlu=sum(muhur(s, a) for a in v)))
def top(ad, G, anahtar='ayetler'):
    A = {(g['sure'], a) for g in G for a in g[anahtar]}
    il = sum(len(ilahi(*x)) for x in A); print('%-34s öbek %4d · ayet %4d · ilâhî esmâ tokeni %4d · esmâlı ayet %4d · mühürlü ayet %4d' % (ad, len(G), len(A), il, sum(bool(ilahi(*x)) for x in A), sum(muhur(*x) for x in A)))
    return A
print('korpus: ayet %d · mühürlü %d' % (len(z.W), sum(muhur(*k) for k in z.W)))
A1 = top('1 tam tekrar', tam); A2 = top('2 yakın tekrar (>=0,75)', yakin)
A3 = top('3 kapanış kalıbı (>=3 kel, >=3 ayet)', kapanis)
A3m = top('  3a kapanışta ilâhî esmâ VAR', [g for g in kapanis if g['ilahi_ayet']]); A3y = top('  3b kapanışta ilâhî esmâ YOK', [g for g in kapanis if not g['ilahi_ayet']])
print('kesişimler: tam∩yakın %d · tam∩kapanış %d · yakın∩kapanış %d · üçünün birleşimi %d' % (len(A1 & A2), len(A1 & A3), len(A2 & A3), len(A1 | A2 | A3)))
print('\nTAM TEKRAR öbekleri (sûre: tekrar sayısı × kelime):')
for g in sorted(tam, key=lambda g: -len(g['ayetler']))[:40]: print(' %3d  ×%2d  %2d kel  %s %s | %s' % (g['sure'], len(g['ayetler']), g['kelime'], 'MÜHÜR' if g['muhur'] else '', ','.join(map(str, g['ayetler'][:6])), g['metin'][:70]))
print('\nYAKIN TEKRAR öbekleri (ilk 30, büyükten):')
for g in sorted(yakin, key=lambda g: -len(g['ayetler']))[:30]: print(' %3d  ×%2d  esmâlı %d mühürlü %d  %s | %s' % (g['sure'], len(g['ayetler']), g['ilahi_ayet'], g['muhurlu'], ','.join(map(str, g['ayetler'][:8])), g['ornekler'][0][:60]))
print('\nKAPANIŞ KALIPLARI (ilk 45, büyükten):')
for g in sorted(kapanis, key=lambda g: -len(g['ayetler']))[:45]: print(' %3d  ×%2d  k=%d %s esmâlı %d mühürlü %d | %s' % (g['sure'], len(g['ayetler']), g['k'], 'TAM' if g['tam_ayet'] else '   ', g['ilahi_ayet'], g['muhurlu'], g['metin'][:60]))
json.dump(dict(tam=tam, yakin=yakin, kapanis=kapanis), open('nakarat_envanter.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
