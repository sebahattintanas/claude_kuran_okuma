# sûre 8 bölüm 9 kapanış denetimi araç kuralları (bekleyen_ariza_8_b25.txt 2. öğe) — salt okur:
#  (1) TOPLAM_FARKI_SAYI: A4 'toplam farkı (şahıs toplamları … — ölçüm baskın X)' notunda yazılan toplamların en yükseği X ise not gerekçesiz (kelime başına sayım yazılmalı)
#  (2) UYUM_NOTU_ESLIK: A1 'fiil uyumu' kaleminde fail kelimesinin morph sayı / cins etiketi fiil şahsından ayrışıyorsa kalemde uyum notu bulunur
#  (3) A1_ONEK_ALINTI: A1 fiil alıntısı, morph'ta atıf / başlangıç öneki (PREF و / ف) taşıyan fiil kelimesinde önekli yazılır
#  (4) ES_EDAT_YUVA_ETIKET: 'bölüm içi eş edat' listesinde karşılık yuvasında çıplak morph etiketi (ör. 'CAUS ve REM') bulunmaz
#  (5) EMSAL_FARK_SATIRI: 'çakışma değil' emsal satırının parantezi 'farkı tam okuma sonu' diyorsa o emsal için alıntılı 'çakışma — tam okuma sonu' satırı bulunur
# kullanım (/home/claude'dan): python3 sunum/bolum65_kurallar.py A B NN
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

def a4(n):
    l = satir(n, '◈A'); return l.split(' A4 ', 1)[1] if ' A4 ' in l else ''
def ad_etiket(n, w):
    for pos, f in MW.get((n, w), []):
        if 'PREF' in f or 'SUFF' in f: continue
        return f
    return ''

# ── (1) TOPLAM_FARKI_SAYI ──
for n in range(A, B + 1):
    for m in re.finditer(r"toplam farkı \(şahıs toplamları ([^—()]*) — ölçüm baskın (\d)\)", a4(n)):
        tp = {int(a_): int(b_) for a_, b_ in re.findall(r'(\d): (\d+)', m.group(1))}
        if not tp: continue
        EN['toplam'] += 1
        en = max(tp.values()); ust = [k for k, v in tp.items() if v == en]
        if len(ust) == 1 and ust[0] == int(m.group(2)):
            H.append("(1) %d:%d A4 'toplam farkı' — yazılan toplamların en yükseği %d. şahıs %d, ölçüm baskın %s ile eş; kelime başına gerekçe yok" % (S, n, ust[0], en, m.group(2)))

# ── (2) UYUM_NOTU_ESLIK ──
for n in range(A, B + 1):
    for e in ust_bol(a1(n)):
        m = re.match(r"'(\S+?)' 3([MF])([SDP]) \(fiil uyumu; (?:söz içi; )?(\d+)\. kelime — fail (\d+)\. kelime(.*)\)$", e)
        if not m: continue
        f = ad_etiket(n, int(m.group(5)))
        if not f: continue
        EN['uyum'] += 1
        tg = set(f.split('|'))
        cogul = bool(tg & {'MP', 'FP', 'MD', 'FD'}); disil = bool(tg & {'F', 'FS', 'FP', 'FD'})
        ayri = (m.group(3) == 'S' and cogul) or (m.group(2) == 'M' and disil)
        if ayri and not re.search(r'uyumsuz|farkı|müennes', m.group(6)):
            H.append("(2) %d:%d '%s' (%s. kelime) fiil uyumu — fail %s. kelime morph %s, kalemde uyum notu yok" % (S, n, m.group(1), m.group(4), m.group(5), '|'.join(sorted(tg & {'MP', 'FP', 'MD', 'FD', 'F', 'FS'}))))

# ── (3) A1_ONEK_ALINTI ──
def fiil_onek(n, w):
    mw = MW.get((n, w), [])
    if not mw or not any(re.match(r'(PERF|IMPF|IMPV)\b', f) for p, f in mw): return None
    f0 = mw[0][1]
    m = re.search(r'LEM:([وف])(\||$)', f0) if 'PREF' in f0 else None
    return m.group(1) if m else None
for n in range(A, B + 1):
    for e in ust_bol(a1(n)):
        cift = []
        m = re.match(r"muhatap \S+ \(adsız; (?:söz içi; )?(.*) — ([\d., ve]+) kelime\)$", e)
        if m:
            als = re.findall(Q, m.group(1)); ws = [int(x) for x in re.findall(r'\d+', m.group(2))]
            if len(als) == len(ws): cift = list(zip(als, ws))
        else:
            m = re.match(Q + r" \d\S+ \((.*)\)$", e)
            if m:
                g = m.group(2)
                w = re.match(r"fiil uyumu; (?:söz içi; )?(\d+)\. kelime", g) or re.search(r"— (\d+)\. kelime$", g)
                if w: cift = [(m.group(1), int(w.group(1)))]
        for al, w in cift:
            on = fiil_onek(n, w)
            if on is None: continue
            EN['onek'] += 1
            if not re.match(r"(ve|fe|va|fa)[ '\-]", al): H.append("(3) %d:%d A1 fiil alıntısı '%s' (%d. kelime) öneksiz — morph PREF %s" % (S, n, al, w, on))

# ── (4) ES_EDAT_YUVA_ETIKET ──
MKI = ' '.join(m for m in ITEMS if m.startswith('meal karşılık farkı kararları'))
EL = MKI.split('bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ', 1)[1] if 'bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ' in MKI else ''
for m in re.finditer(r"(?:^|; )('.+?') \(([^()]*)\) — çakışma", EL):
    EN['yuva'] += 1
    for k in m.group(2).split(' / '):
        if re.fullmatch(r'[A-Z]{2,}(?: ve [A-Z]{2,})*', k.strip()):
            H.append("(4) bölüm içi eş edat %s karşılık yuvasında morph etiketi '%s'" % (m.group(1), k.strip()))

# ── (5) EMSAL_FARK_SATIRI ──
MI = ' '.join(m for m in ITEMS if m.startswith('meal (okuma'))
EM = MI.split('emsal meal karşılık farkları', 1)[1].split('): ', 1)[-1].split('; kip notu', 1)[0] if 'emsal meal karşılık farkları' in MI else ''
tam = set(re.findall(r" / (\d+:\d+) " + Q + r" \(emsal metninde\) — çakışma — tam okuma sonu", EM))
tam = {t[0] for t in tam}
for m in re.finditer(Q + r" %d:(\d+) " % S + Q + r" / (\d+:\d+) " + Q + r" \(emsal metninde\) — çakışma değil \((.*?)\)(?=; '|; $|$)", EM):
    n = int(m.group(2))
    if not A <= n <= B: continue
    EN['fark'] += 1
    if 'farkı tam okuma sonu' in m.group(6) and m.group(4) not in tam:
        H.append("(5) %d:%d '%s' / %s 'çakışma değil' satırı 'farkı tam okuma sonu' diyor — emsal için alıntılı 'çakışma — tam okuma sonu' satırı yok" % (S, n, m.group(1)[:40], m.group(4)))

for h in H: print('HATA', h)
print('bolum65_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
