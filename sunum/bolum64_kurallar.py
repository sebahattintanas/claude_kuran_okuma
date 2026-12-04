# sûre 8 bölüm 8 kapanış denetimi araç kuralları (bekleyen_ariza_8_b22.txt 2. öğe) — salt okur:
#  (1) D2_ONEK_ALINTI: ◈D D2 kip alıntısı, morph'ta atıf / başlangıç öneki (PREF و / ف) taşıyan kelimede önekli yazılır
#  (2) MUHATAP_GECISI_ZINCIR: bölüm içinde önceki muhataplı ayetle ölçüm 2. şahıs kümesi (2MS / 2MP …) ayrışıyorsa A4'te 'muhatap geçişi' kalemi bulunur
#  (3) EDIM_KIP_CAPRAZ: ARIZA kip sapma notu bir fiili 'olumsuz emir' ile anıyorsa ve D2 edim etiketinde 'emir' / 'yasak' yoksa A4'te 'edim farkı' notu aranır
#  (4) SEG_ZAMIR_HOST: seg kalemindeki "'x' ile ('host' içinde" yazımında x (küçük harfle) host'un alt dizesidir
#  (5) TETIK_ARTIKEL_BICIM: bölümde harf-i tarifli (morph DET PREF) kelimelerin ◈K / ◈B alıntıları artikelsiz yazılmışken artikelli alıntı kalmaz
# kullanım (/home/claude'dan): python3 sunum/bolum64_kurallar.py A B NN
import re, sys, os, ast, collections, glob, unicodedata as ud
import sys as _sy; _sy.path.insert(0, '/home/claude/sunum'); from sure import BK as _BK, S
A, B, NN = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
Y = '/home/claude/yamalar/'
H = []
EN = collections.Counter()
M, MEAL = {}, {}
_mf = Y + 'metin_%d_%d_%d.txt' % (S, A, B)
if os.path.exists(_mf): exec(open(_mf, encoding='utf-8').read(), {'M': M, 'MEAL': MEAL})
def items(f):
    return [m for v in ast.literal_eval('{' + open(f, encoding='utf-8').read() + '}').values() for m in v] if os.path.exists(f) else []
ITEMS = items(Y + 'ariza_%d_%d_%d.txt' % (S, A, B))
def satir(n, bas):
    for l in M.get(n, '').split('\n'):
        if l.startswith(bas): return l
    return ''
PLAN, BOLUM, _cur = {}, {}, None
_pp = Y + 'blok_plani_%d.txt' % S
if os.path.exists(_pp):
    for l in open(_pp, encoding='utf-8'):
        if l.startswith('■'): _cur = l.strip(); continue
        m = re.match(r'\s*(\d+)\. %d:(\d+)-(\d+)' % S, l)
        if m: PLAN[int(m.group(1))] = (int(m.group(2)), int(m.group(3))); BOLUM[int(m.group(1))] = _cur

def ust_bol(t):
    out, d, cur, i = [], 0, '', 0
    while i < len(t):
        c = t[i]
        if c == '(': d += 1
        elif c == ')': d -= 1
        if d == 0 and t.startswith('; ', i):
            out.append(cur); cur = ''; i += 2; continue
        cur += c; i += 1
    if cur: out.append(cur)
    return out
MW = collections.defaultdict(list)
_bm = _BK + 'b%02d/morph%d.txt' % (int(NN), S)
if os.path.exists(_bm):
    for l in open(_bm, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) >= 4 and p[0].count(':') == 3:
            s_, a_, w_, _ = map(int, p[0].split(':'))
            MW[(a_, w_)].append((p[1], p[3]))
WAR = {}
for (a_, w_), v in MW.items(): WAR[(a_, w_)] = ''.join(x[0] for x in v)
_yap = _BK + 'b%02d/yap/' % int(NN)
SEG = {}
if os.path.exists(_yap + 'seg.py'):
    _g = {}; exec(open(_yap + 'seg.py', encoding='utf-8').read(), _g); SEG = _g['SEG']
Q = r"'((?:[^']|'(?=[a-zâîûçğışöü]))+)'"
def a1(n):
    l = satir(n, '◈A'); return l.split(' A1 ', 1)[1].split('; A2 ')[0] if ' A1 ' in l else ''
def a4(n):
    l = satir(n, '◈A'); return l.split(' A4 ', 1)[1] if ' A4 ' in l else ''
def ham(w): return re.sub(r'[ً-ْٰۖ-ۭـ]', '', w)


MK = {}
_mk = _BK + 'b%02d/morph.txt' % int(NN)
if os.path.exists(_mk):
    for l in open(_mk, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) >= 3 and p[0].count(':') == 2:
            s_, a_, w_ = map(int, p[0].split(':')); MK[(a_, w_)] = p[2]


def blokdos(n):
    for nb, (a_, b_) in PLAN.items():
        if a_ <= n <= b_: return nb, Y + 'metin_%d_%d_%d.txt' % (S, a_, b_)
    return None, None
_ON = {}
def metin(n):
    if n in M: return M[n], MEAL.get(n, '')
    nb, f = blokdos(n)
    if f and f not in _ON:
        g = {'M': {}, 'MEAL': {}}
        if os.path.exists(f): exec(open(f, encoding='utf-8').read(), g)
        _ON[f] = (g['M'], g['MEAL'])
    mm, ml = _ON.get(f, ({}, {}))
    return mm.get(n, ''), ml.get(n, '')
def a1x(n):
    t = metin(n)[0]
    for l in t.split('\n'):
        if l.startswith('◈A') and ' A1 ' in l: return l.split(' A1 ', 1)[1].split('; A2 ')[0]
    return ''
def a2x(n):
    t = metin(n)[0]
    for l in t.split('\n'):
        if l.startswith('◈A') and ' A2 ' in l: return l.split(' A2 ', 1)[1].split('; A3 ')[0]
    return ''
bu = next((nb for nb, (a_, b_) in PLAN.items() if a_ == A and b_ == B), None)
SEGB = {}
if bu is not None:
    for nb, (a_, b_) in PLAN.items():
        if BOLUM.get(nb) != BOLUM.get(bu): continue
        f = _BK + 'b%02d/yap/seg.py' % nb
        if os.path.exists(f):
            g = {}; exec(open(f, encoding='utf-8').read(), g); SEGB.update(g['SEG'])
CIFT = []
for n in range(A, B + 1):
    for tr, ar, _ in SEGB.get(n, []):
        for m_, L_ in SEGB.items():
            if m_ == n: continue
            if any(t2 == tr and r2 == ar for t2, r2, _ in L_): CIFT.append((n, m_, tr, ar))

# ── ortak: bölüm blokları, ölçüm, metin ──
BLOKB = sorted(nb for nb in PLAN if bu is not None and BOLUM.get(nb) == BOLUM.get(bu))
def olcumler(nb):
    f = _BK + 'b%02d/olcum.txt' % nb
    if not os.path.exists(f): return {}
    L = [l for l in open(f, encoding='utf-8').read().split('\n\n') if l.strip()]
    a_, b_ = PLAN[nb]
    return {a_ + k: L[k] for k in range(min(len(L), b_ - a_ + 1))}
OLC = {}
for nb in BLOKB: OLC.update(olcumler(nb))
def sahis2(n):
    m = re.search(r'şahıs ([^,]*),', OLC.get(n, '').replace('**', ''))
    return frozenset(re.findall(r'\b(2[MF]?[SDP])\b', m.group(1))) if m else frozenset()
def d_parca(n, k):
    t = metin(n)[0]
    for l in t.split('\n'):
        if l.startswith('◈D'):
            m = re.search(r'\b%s (.*?)(?:; D%d |\.$|$)' % (k, int(k[1]) + 1), l)
            return m.group(1) if m else ''
    return ''
def a4x(n):
    t = metin(n)[0]
    for l in t.split('\n'):
        if l.startswith('◈A') and ' A4 ' in l: return l.split(' A4 ', 1)[1]
    return ''
def kucuk(s_): return s_.replace('I', 'ı').replace('İ', 'i').lower()
def morf(n, w):
    if (n, w) in MW: return MW[(n, w)]
    nb, _ = blokdos(n)
    out = []
    f = _BK + 'b%02d/morph%d.txt' % (nb, S) if nb else ''
    if f and os.path.exists(f):
        for l in open(f, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if len(p) >= 4 and p[0].startswith('%d:%d:%d:' % (S, n, w)): out.append((p[1], p[3]))
    return out

# ── (1) D2_ONEK_ALINTI ──
for n in range(A, B + 1):
    d2 = d_parca(n, 'D2')
    for m in re.finditer(r"(?:(?<=\()|(?<=, ))" + Q + r" (\d+)\. kelime", d2):
        al, w = m.group(1), int(m.group(2))
        mw = MW.get((n, w), [])
        if not mw: continue
        f0 = mw[0][1]
        if 'PREF' in f0 and re.search(r'LEM:[وف](\||$)', f0):
            EN['d2'] += 1
            if not re.match(r"(ve|fe|va|fa)[ '\-]", al): H.append("(1) %d:%d D2 kip alıntısı '%s' (%d. kelime) öneksiz — morph PREF %s" % (S, n, al, w, re.search(r'LEM:([وف])', f0).group(1)))

# ── (2) MUHATAP_GECISI_ZINCIR ──
bas_b = min(PLAN[nb][0] for nb in BLOKB) if BLOKB else A
for n in range(A, B + 1):
    bu_ = sahis2(n)
    if not bu_: continue
    p = n - 1
    while p >= bas_b and not sahis2(p): p -= 1
    if p < bas_b: continue
    EN['muhatap'] += 1
    if sahis2(p) != bu_ and 'muhatap geçişi' not in a4x(n):
        H.append("(2) %d:%d ölçüm 2. şahıs %s / önceki muhataplı ayet %d:%d %s — A4'te 'muhatap geçişi' kalemi yok" % (S, n, ' · '.join(sorted(bu_)), S, p, ' · '.join(sorted(sahis2(p)))))

# ── (3) EDIM_KIP_CAPRAZ ──
for it in ITEMS:
    if 'kip sapma notu' not in it: continue
    ks = it.split('kip sapma notu', 1)[1]
    for m in re.finditer(Q + r" [A-Z]+(?: [A-Z]+)? %d:(\d+)'[dt][ea](?: \(\d+\. kelime\))? olumsuz emir" % S, ks):
        n = int(m.group(2))
        if not A <= n <= B: continue
        EN['edim'] += 1
        edim = d_parca(n, 'D2').split(';')[0]
        if 'emir' not in edim and 'yasak' not in edim and 'edim farkı' not in a4x(n):
            H.append("(3) %d:%d '%s' kip sapma notunda 'olumsuz emir' — D2 edim '%s'; A4'te 'edim farkı' notu yok" % (S, n, m.group(1), edim.strip()))

# ── (4) SEG_ZAMIR_HOST ──
for n in sorted(SEG):
    if not A <= n <= B: continue
    for tr, ar, its in SEG[n]:
        for it in its:
            m = re.search(r"kelimede '([^']+)' ile \('([^']+)' içinde", it)
            if not m or m.group(1).startswith('-'): continue
            EN['host'] += 1
            if kucuk(m.group(1)) not in kucuk(m.group(2)): H.append("(4) %d:%d seg kalemi '%s' ile ('%s' içinde) — karşılık host sözcüğün alt dizesi değil" % (S, n, m.group(1), m.group(2)))

# ── (5) TETIK_ARTIKEL_BICIM ──
def tetikler(n):
    out = []
    for l in metin(n)[0].split('\n'):
        if l.startswith('◈K') or l.startswith('◈B'):
            for m in re.finditer(Q + r" \((\d+)\. kelime\)", l):
                w = int(m.group(2))
                if any('DET' in f and 'PREF' in f for _, f in morf(n, w)): out.append((l[:2], m.group(1), w))
    return out
def artikelli(al): return bool(re.match(r"[a-zçşğ]{1,2}-", al))
TB = {n: tetikler(n) for nb in BLOKB for n in range(PLAN[nb][0], PLAN[nb][1] + 1)}
yalin = [(n, al) for n, L in TB.items() for _, al, _ in L if not artikelli(al)]
for n in range(A, B + 1):
    for tur, al, w in TB.get(n, []):
        EN['artikel'] += 1
        if artikelli(al) and yalin: H.append("(5) %d:%d %s alıntısı '%s' (%d. kelime) artikelli — bölümde artikelsiz yazım var (%d:%d '%s')" % (S, n, tur, al, w, S, yalin[0][0], yalin[0][1]))

for h in H: print('HATA', h)
print('bolum64_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
