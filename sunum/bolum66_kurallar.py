# sûre 8 bölüm 10 kapanış denetimi araç kuralları (bekleyen_ariza_8_b27.txt 2. öğe) — salt okur:
#  (1) ORTAK_KARSILIKLI: seg kaleminde "ortak — 'X' ile" varsa X kelimesinin kaleminde karşı "ortak, '<başlık>' ile" notu bulunur
#  (2) SEG_KIP_NOTU: morph'ta MOOD:JUS / MOOD:SUBJ taşıyan fiilin seg kaleminde 'cezm' / 'nasb' bulunur
#  (3) ES_DIZI_KESIM: bölüm içinde bir ayetin Arapça kesimi (en az 3 sözcük) başka ayetin daha uzun kesiminin başında ya da sonunda geçiyorsa kesim sınırı ayrışmıştır
#  (4) SEG_COGUL_NOTU: morph'ta MP / FP taşıyan adın (REL / PRON / DEM dışı) seg kaleminde 'çoğul' notu bulunur
#  (5) EMSAL_KALIP_KAPSAM: say2'de listesi bloğun emsal ayetini içeren çok kelimeli 'say' anahtarı, o emsalin ARIZA karşılık satırlarındaki 'say … emsali' aralıklarından biriyle örtüşür
# kullanım (/home/claude'dan): python3 sunum/bolum66_kurallar.py A B NN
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

def kalemler(n):
    out = []
    for tr, ar, its in SEG.get(n, []):
        for it in its: out.append(it)
    return out
def kno(it):
    m = re.search(r'(\d+)\. kelime', it); return int(m.group(1)) if m else None

# ── (1) ORTAK_KARSILIKLI ──
for n in range(A, B + 1):
    K = kalemler(n)
    for i, it in enumerate(K):
        m = re.search(r"ortak — " + Q + " ile", it); b = re.match(Q, it)
        if not m or not b: continue
        EN['ortak'] += 1
        x = m.group(1)
        hedef = next((k for k in K[i + 1:] if re.match(Q + " '" + re.escape(x) + "' (?:karşılığı|açılımı)", k)), None)
        if hedef is None: continue
        if not re.search(r"ortak, '" + re.escape(b.group(1)) + "' ile", hedef):
            H.append("(1) %d:%d '%s' (%s. kelime) \"ortak — '%s' ile\" diyor — '%s' kaleminde karşı 'ortak' notu yok" % (S, n, b.group(1), kno(it), x, x))

# ── (2) SEG_KIP_NOTU ──
for n in range(A, B + 1):
    K = kalemler(n)
    for (a_, w_), v in sorted(MW.items()):
        if a_ != n: continue
        md = next((re.search(r'MOOD:(JUS|SUBJ)', f).group(1) for _, f in v if re.search(r'MOOD:(JUS|SUBJ)', f)), None)
        if not md: continue
        EN['kip'] += 1
        kal = [k for k in K if re.search(r"(?:karşılığı|açılımı) \(%d\. kelime[;)]" % w_, k)]
        if kal and not any(('cezm' if md == 'JUS' else 'nasb') in k for k in kal):
            H.append("(2) %d:%d %d. kelime morph MOOD:%s — seg fiil kaleminde '%s' notu yok" % (S, n, w_, md, 'cezm' if md == 'JUS' else 'nasb'))

# ── (3) ES_DIZI_KESIM ──
for n in range(A, B + 1):
    for tr, ar, _ in SEGB.get(n, []):
        for m_, L_ in sorted(SEGB.items()):
            if m_ == n: continue
            for t2, r2, _ in L_:
                kisa, uzun = (ar, r2) if len(ar) < len(r2) else (r2, ar)
                if kisa == uzun or len(kisa.split()) < 3: continue
                if uzun.startswith(kisa + ' ') or uzun.endswith(' ' + kisa):
                    EN['dizi'] += 1
                    H.append("(3) %d:%d / %d:%d eş dizi '%s' — kesim sınırı ayrışıyor ('%s' / '%s')" % (S, n, S, m_, kisa[:40], ar[:50], r2[:50]))

# ── (4) SEG_COGUL_NOTU ──
for n in range(A, B + 1):
    K = kalemler(n)
    for (a_, w_), v in sorted(MW.items()):
        if a_ != n: continue
        f = ad_etiket(n, w_)
        if not re.search(r'\|(MP|FP)(\||$)', f) or re.match(r'(REL|PRON|DEM|PERF|IMPF|IMPV)\b', f) or re.search(r'(ACT_PCPL|PASS_PCPL)', f): continue
        EN['cogul'] += 1
        kal = [k for k in K if re.search(r"(?:karşılığı|açılımı) \(%d\. (?:ve \d+\. )?kelime[;)]" % w_, k)]
        if kal and not any('çoğul' in k for k in kal):
            H.append("(4) %d:%d %d. kelime morph çoğul (%s) — seg ad kaleminde 'çoğul' notu yok" % (S, n, w_, re.search(r'\|(MP|FP)', f).group(1)))

# ── (5) EMSAL_KALIP_KAPSAM ──
_ems = _BK + 'b%02d/ems.txt' % int(NN)
EMS = [l.strip() for l in open(_ems, encoding='utf-8') if l.strip()] if os.path.exists(_ems) else []
ARAL = collections.defaultdict(list)
for it in ITEMS:
    if not it.startswith('meal'): continue
    for m in re.finditer(r"/ (\d+:\d+) '(?:[^']|'(?=[a-zâîûçğışöüA-ZÇĞİÖŞÜ]))*' \(emsal metninde\)[^;]*?(?:;[^;]*?)*?'say %d:(\d+) (\d+)-(\d+)' emsali" % S, it):
        ARAL[m.group(1)].append((int(m.group(2)), int(m.group(3)), int(m.group(4))))
_s2 = _BK + 'b%02d/say2.txt' % int(NN)
if EMS and os.path.exists(_s2):
    gor = set()
    for b in open(_s2, encoding='utf-8').read().split('### ')[1:]:
        L = b.strip().splitlines()
        m = re.match(r'say %d:(\d+) (\d+)-(\d+)$' % S, L[0])
        if not m or int(m.group(2)) == int(m.group(3)): continue
        a_, i_, j_ = map(int, m.groups())
        ms = re.search(r"'basilan': (\[[^\]]*\])", L[-1])
        if not ms: continue
        for e in ast.literal_eval(ms.group(1)):
            if e not in EMS or (a_, i_, j_, e) in gor or not ARAL.get(e): continue  # 'say … emsali' etiketi taşımayan eski biçimli satırlar kapsam dışı
            gor.add((a_, i_, j_, e)); EN['emsal'] += 1
            if not any(x == a_ and not (j2 < i_ or i2 > j_) for x, i2, j2 in ARAL.get(e, [])):
                H.append("(5) 'say %d:%d %d-%d' emsal %s listeliyor — o emsalin karşılık satırlarındaki 'say … emsali' aralıklarıyla örtüşmüyor" % (S, a_, i_, j_, e))

for h in H: print('HATA', h)
print('bolum66_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
