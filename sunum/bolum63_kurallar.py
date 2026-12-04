# sûre 8 bölüm 7 kapanış denetimi araç kuralları (bekleyen_ariza_8_b19.txt 2. öğe) — salt okur:
#  (1) GONDERGE_ES_KESIM: bölüm içinde Türkçe ve Arapça kesimi bayt eş seg kalemi taşıyan iki ayetin A1'inde eş alıntılı zamir / ek kaydının 'gönderge' ifadesi eş olur
#  (2) A2_ES_KESIM_ATLAMA: bölüm içi eş seg kesimi taşıyan iki ayetten birinin A2'sinde kesime karşılık gelen öbek bulunamazsa (ortak gövde < 3) sessiz geçilmez
#  (3) ADAY1041_CIFT_MORPH: ARIZA aday 1041 maddesindeki her 'KÖK (S:a / S:b)' çiftinde kök iki ayetin de morph ROOT kümesinde bulunur
#  (4) A4_OZET_SART: ◈A A4'teki 'şart → cevap' ve "cevap başı 'fe'" kalemleri ARIZA ◈A A4 özet maddesinde ayetin kesiminde sayıca bulunur
#  (5) TETIK_NOT_MEAL: ARIZA ◈ tetik maddesindeki 'anlam notu' sözcüklerinin gövdesi (4 harf; 'mecaz' dışında) ayetin mealinde geçer
# kullanım (/home/claude'dan): python3 sunum/bolum63_kurallar.py A B NN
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

# ── (1) GONDERGE_ES_KESIM ──
def gond(n, ar):
    d = {}
    for e in ust_bol(a1x(n)):
        m = re.match(r"'(\S+?)' \S+(?: eki| zamiri)? \(adsız; (?:söz içi; )?gönderge (.*?)(?: — |; |\)$)", e)
        if m and m.group(1).split('-')[-1] in ar: d[m.group(1)] = m.group(2)
    return d
for n, m_, tr, ar in CIFT:
    g1, g2 = gond(n, ar), gond(m_, ar)
    for w in sorted(set(g1) & set(g2)):
        EN['gond'] += 1
        if g1[w] != g2[w]: H.append("(1) %d:%d / %d:%d eş kesim '%s' — '%s' göndergesi ayrışıyor (%s / %s)" % (S, n, S, m_, ar[:30], w, g1[w], g2[w]))

# ── (2) A2_ES_KESIM_ATLAMA ──
def kok(w): return re.sub(r"[^a-zâîûçğıöşü]", '', w.lower())[:5]
def puan(a2t, tr):
    kk = set(kok(w) for w in tr.split() if len(kok(w)) >= 4)
    return max([len(kk & set(kok(w) for w in o_.split())) for o_ in re.split(r'; |, ', a2t)] or [0])
for n, m_, tr, ar in CIFT:
    p1, p2 = puan(a2x(n), tr), puan(a2x(m_), tr)
    EN['a2'] += 1
    if (p1 >= 3) != (p2 >= 3): H.append("(2) %d:%d / %d:%d eş kesim '%s' — A2 öbeği bir uçta eşleşiyor, ötekinde eşleşmiyor (ortak gövde %d / %d)" % (S, n, S, m_, tr[:40], p1, p2))

# ── (3) ADAY1041_CIFT_MORPH ──
KOKA = collections.defaultdict(set)
for f in glob.glob(_BK + 'b[0-9][0-9]/morph%d.txt' % S):
    for l in open(f, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) >= 4 and p[0].count(':') == 3:
            for r in re.findall(r'ROOT:([^|]+)', p[3]): KOKA[int(p[0].split(':')[1])].add(r)
for it in ITEMS:
    if not it.startswith('aday 1041'): continue
    for m in re.finditer(r"([\u0600-\u06FF]+) \(%d:(\d+) / %d:(\d+)\)" % (S, S), it):
        EN['kok'] += 1
        for a_ in (int(m.group(2)), int(m.group(3))):
            if a_ in KOKA and m.group(1) not in KOKA[a_]: H.append("(3) aday 1041 kök %s — %d:%d morph ROOT kümesinde yok" % (m.group(1), S, a_))

# ── (4) A4_OZET_SART ──
OZ = next((m for m in ITEMS if m.startswith('◈A A4 (R9')), '')
if OZ:
    gov = OZ.split('): ', 1)[-1]
    KES = {}
    for m in re.finditer(r"(?:^|; )%d:(\d+) (.*?)(?=; %d:\d+ |; ölçüm iltifât|$)" % (S, S), gov):
        KES[int(m.group(1))] = m.group(2)
    for n in range(A, B + 1):
        if n not in KES: continue
        t4 = a4(n)
        for kw in ('şart → cevap', "cevap başı 'fe'"):
            c4 = t4.count(kw)
            if c4:
                EN['a4'] += 1
                if KES[n].count(kw) < c4: H.append("(4) %d:%d A4 '%s' %d / ARIZA A4 özet maddesi %d" % (S, n, kw, c4, KES[n].count(kw)))

# ── (5) TETIK_NOT_MEAL ──
for it in ITEMS:
    if not it.startswith('◈ tetik'): continue
    for m in re.finditer(r"%d:(\d+) ◈[KB] [^)]*?anlam notu: ([^)]*)" % S, it):
        n = int(m.group(1)); ml = MEAL.get(n, '').lower().replace("'", '')
        if not ml: continue
        for w in m.group(2).split():
            g = re.sub(r"[^a-zâîûçğıöşü]", '', w.lower().replace("'", ''))
            if len(g) < 4 or g == 'mecaz': continue
            EN['not'] += 1
            if not any(re.sub(r"[^a-zâîûçğıöşü]", '', x).startswith(g[:4]) for x in ml.split()): H.append("(5) %d:%d tetik anlam notu sözcüğü '%s' — mealde gövdesi yok" % (S, n, w))

for h in H: print('HATA', h)
print('bolum63_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
