# sûre 8 bölüm 6 kapanış denetimi araç kuralları (bekleyen_ariza_8_b15.txt 2. öğe) — salt okur:
#  (1) ELMAS_P_KAPSAM: morph'ta P|P etiketli edat taşıyan her kelime, ◇ satırının edat kaydında ("Ölçüm … (okuma). " kesimi) '(N.)' ya da 'N. kelime' ile anılır
#  (2) ES_EDAT_BOLUM_KARSILIK: es_edat çıktısındaki her başlık / tırnaklı karşılık çifti, başlık eşlemesiyle ('hum' / 'him', 'hu' / 'hû' / 'hî'), ARIZA bölüm içi eş edat listesinde o başlıklardan birinin parantezinde geçer
#  (3) SEG_EK_SOZCUK_TUTARLI: ayet içinde eş zamir başlığı eş Türkçe sözcüğe hem "'X' N. kelimede 'W' ile" hem "… eki ile ('W' içinde" biçimiyle bağlanmaz
#  (4) A4_OZET_ETIKET: ◈A A4'teki 'beraberlik' / 'toplam farkı' ve 'muhatap geçişi' öğeleri ARIZA ◈A A4 özet maddesinde ayetin kesiminde bulunur ('muhatap geçişi' sayıca)
#  (5) A2_ES_KESIM: bölüm içinde Türkçe ve Arapça kesimi bayt eş (ya da biri ötekini sonda kapsayan) seg kalemi taşıyan iki ayetin, o kesime karşılık gelen A2 öbekleri bayt eş
# kullanım (/home/claude'dan): python3 sunum/bolum62_kurallar.py A B NN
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

# ── (1) ELMAS_P_KAPSAM ──
for n in range(A, B + 1):
    d = satir(n, '◇')
    m = re.search(r"Ölçüm (?:kip yok|[A-Z]+ \d+:).*?\(okuma\)\. ", d)
    if not m: continue
    kes = m.group(0)
    for (a_, w_), t in sorted(MK.items()):
        if a_ != n or not re.search(r'(?:^|\+ )P\|P\|', t): continue
        EN['p'] += 1
        if not re.search(r'\(%d\.\)|\b%d\. kelime' % (w_, w_), kes):
            H.append("(1) %d:%d %d. kelime morph P — ◇ edat kaydında anılmamış" % (S, n, w_))

# ── (2) ES_EDAT_BOLUM_KARSILIK ──
EI = ' '.join(m for m in ITEMS if 'bölüm içi eş edat (bölüm 12' in m)
LIS = {}
if EI:
    es_ = EI.split('bölüm içi eş edat (bölüm 12', 1)[1].split('): ', 1)[-1]
    for m in re.finditer(r"(?:^|; )" + Q + r" \(([^()]*)\) — ", es_):
        LIS[m.group(1)] = set(re.findall(r"'([^'/]+)'", m.group(2)))
ALIAS = {'hum': ('hum', 'him'), 'him': ('him', 'hum'), 'hu': ('hu', 'hû', 'hî', 'hi'), 'hû': ('hû', 'hu', 'hî', 'hi'), 'hî': ('hî', 'hi', 'hu', 'hû')}
if LIS:
    import subprocess
    o = subprocess.run([sys.executable, '/home/claude/sunum/es_edat.py', NN], capture_output=True, text=True, cwd='/home/claude').stdout
    for parca in o.split('; '):
        mm = re.match(Q + r" \(\w+\) — (.*)", parca.strip())
        if not mm: continue
        x = mm.group(1); bas = [b for b in ALIAS.get(x, (x,)) if b in LIS]
        if not bas: continue
        kum = set().union(*[LIS[b] for b in bas])
        for k, yer in re.findall(r"'([^']+)' ile \(([^)]*)\)", mm.group(2)):
            EN['es'] += 1
            if k not in kum:
                H.append("(2) '%s' karşılığı '%s' (%s) — bölüm içi eş edat listesinde (%s) yok" % (x, k, yer, ' / '.join(bas)))

# ── (3) SEG_EK_SOZCUK_TUTARLI ──
for n, L_ in SEG.items():
    if not A <= n <= B: continue
    bag_ = collections.defaultdict(lambda: collections.defaultdict(set))
    for _, _, its in L_:
        for it in its:
            m = re.match(Q + r" (\d+)\. kelimede '([^']+)' ile", it)
            if m: bag_[m.group(1)][m.group(3)].add('söz ' + m.group(2)); continue
            m = re.match(Q + r" (\d+)\. kelimede [a-zçğıöşü]+ eki ile \('([^']+)' içinde", it)
            if m: bag_[m.group(1)][m.group(3)].add('ek ' + m.group(2))
    for x, d_ in bag_.items():
        for w, s_ in d_.items():
            EN['seg'] += 1
            if any(z.startswith('söz') for z in s_) and any(z.startswith('ek') for z in s_):
                H.append("(3) %d:%d '%s' → '%s' iki biçimde: %s" % (S, n, x, w, ', '.join(sorted(s_))))

# ── (4) A4_OZET_ETIKET ──
OZ = next((m for m in ITEMS if m.startswith('◈A A4 (R9')), '')
if OZ:
    gov = OZ.split('): ', 1)[-1]
    KES = {}
    for m in re.finditer(r"(?:^|; )%d:(\d+) (.*?)(?=; %d:\d+ |; ölçüm iltifât|$)" % (S, S), gov):
        KES[int(m.group(1))] = m.group(2)
    for n in range(A, B + 1):
        if n not in KES: continue
        t4 = a4(n)
        for kw in ('beraberlik', 'toplam farkı'):
            if kw in t4:
                EN['a4'] += 1
                if kw not in KES[n]: H.append("(4) %d:%d A4 '%s' — ARIZA A4 özet maddesinde yok" % (S, n, kw))
        c4, ck = t4.count('muhatap geçişi'), KES[n].count('muhatap geçişi')
        if c4:
            EN['a4'] += 1
            if ck < c4: H.append("(4) %d:%d A4 'muhatap geçişi' %d / ARIZA özet %d" % (S, n, c4, ck))

# ── (5) A2_ES_KESIM ──
def a2_(n):
    l = satir(n, '◈A')
    if ' A2 ' in l: return l.split(' A2 ', 1)[1].split('; A3 ')[0]
    for nb, (a_, b_) in PLAN.items():
        if a_ <= n <= b_:
            f = Y + 'metin_%d_%d_%d.txt' % (S, a_, b_)
            if os.path.exists(f):
                g = {'M': {}, 'MEAL': {}}; exec(open(f, encoding='utf-8').read(), g)
                for l in g['M'].get(n, '').split('\n'):
                    if l.startswith('◈A') and ' A2 ' in l: return l.split(' A2 ', 1)[1].split('; A3 ')[0]
    return ''
bu = next((nb for nb, (a_, b_) in PLAN.items() if a_ == A and b_ == B), None)
if bu is not None:
    SEGB = {}
    for nb, (a_, b_) in PLAN.items():
        if BOLUM.get(nb) != BOLUM.get(bu): continue
        f = _BK + 'b%02d/yap/seg.py' % nb
        if os.path.exists(f):
            g = {}; exec(open(f, encoding='utf-8').read(), g); SEGB.update(g['SEG'])
    def kok(w): return re.sub(r"[^a-zâîûçğıöşü]", '', w.lower())[:5]
    def obek(a2t, tr):
        kk = set(kok(w) for w in tr.split() if len(kok(w)) >= 4)
        en, eni = None, 0
        for o_ in re.split(r'; |, ', a2t):
            s_ = len(kk & set(kok(w) for w in o_.split()))
            if s_ > eni: en, eni = o_, s_
        return en if eni >= 3 else None
    for n in range(A, B + 1):
        for tr, ar, _ in SEGB.get(n, []):
            for m_, L_ in SEGB.items():
                if m_ == n: continue
                if any((t2.endswith(tr) and r2.endswith(ar)) or (tr.endswith(t2) and ar.endswith(r2)) for t2, r2, _ in L_):
                    o1, o2 = obek(a2_(n), tr), obek(a2_(m_), tr)
                    if not o1 or not o2: continue
                    EN['a2'] += 1
                    if o1 != o2: H.append("(5) %d:%d / %d:%d eş kesim '%s' — A2 öbekleri ayrışıyor ('%s' / '%s')" % (S, n, S, m_, tr[:40], o1, o2))

for h in H: print('HATA', h)
print('bolum62_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
