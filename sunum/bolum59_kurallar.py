# sûre 8 bölüm 3 kapanış denetimi araç kuralları (bekleyen_ariza_8_b06.txt 2. öğe) — salt okur:
#  (1) HAM_LEM_YALNIZ: seg kaleminin kelimesinin morph LEM'i korpusta yalnız o konumda geçiyor ve sonu ت / ة değiştirilince korpusta bulunuyorsa kalemde '(morph LEM ham biçim)' notu bulunur
#  (2) KIP_SAPMA_KAPSAM: kip notunda IMPF JUS / IMPF SUBJ etiketli her fiil kip sapma notunda adıyla anılır
#  (3) EK_IKI_KALEM_ORTAKSIZ: ayet içinde "N. kelimede X eki ile ('W' içinde)" ve "N. kelimede 'W' ile" kalemleri eş (N, W) için 'ortak' notsuz bir arada bulunmaz
#  (4) A4_SAHIS_GECIS_AYET: her ayetin ◈A A4 alanı ayetler arası 'şahıs geçişi' kaydını ('yok' dahil) taşır
#  (5) ELLISTE_AD_SEG: bölüm içi eş edat listesindeki her ad bölüm bloklarının seg kalemlerinde ad olarak geçer; her tırnaklı karşılık seg karşılığıyla bayt eş
# kullanım (/home/claude'dan): python3 sunum/bolum59_kurallar.py A B NN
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
            MW[(a_, w_)].append((p[2], p[3]))
def a4(n):
    l = satir(n, '◈A')
    return l.split(' A4 ', 1)[1] if ' A4 ' in l else ''
def soz_araliklari(n):
    l = satir(n, '◈A'); a3 = l.split(' A3 ', 1)[1].split('; A4 ', 1)[0] if ' A3 ' in l else ''
    out = []
    for m in re.finditer(r'\(söz içi, (\d+)-(\d+)\. kelime\)', a3): out.append((int(m.group(1)), int(m.group(2))))
    for m in re.finditer(r'\(söz biçimli içerik, (\d+)\. kelimeden\)', a3): out.append((int(m.group(1)), 999))
    return out



_yap = _BK + 'b%02d/yap/' % int(NN)
SEG = {}
if os.path.exists(_yap + 'seg.py'):
    _g = {}; exec(open(_yap + 'seg.py', encoding='utf-8').read(), _g); SEG = _g['SEG']


# ── (1) HAM_LEM_YALNIZ ──
LEMSAY = collections.Counter(); LEMYER = {}
for l in open('/home/claude/calisma/morph.txt', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) < 4 or p[0].count(':') != 3 or 'PREF' in p[3] or 'SUFF' in p[3]: continue
    m = re.search(r'LEM:([^|]+)', p[3])
    if not m: continue
    lm = ud.normalize('NFC', m.group(1)); LEMSAY[lm] += 1
    s_, a_, w_, _ = map(int, p[0].split(':'))
    if s_ == S and (a_, w_) not in LEMYER: LEMYER[(a_, w_)] = lm
def _es(lm):
    if lm.endswith('ت'): return lm[:-1] + 'ة'
    if lm.endswith('ة'): return lm[:-1] + 'ت'
for n, L_ in SEG.items():
    if not A <= n <= B: continue
    for _, _, its in L_:
        for it in its:
            m = re.search(r"(?:karşılığı|açılımı) \((\d+)\. kelime", it)
            if not m: continue
            lm = LEMYER.get((n, int(m.group(1))))
            if not lm or LEMSAY[lm] != 1 or not LEMSAY.get(_es(lm)): continue
            EN['ham'] += 1
            if 'morph LEM ham biçim' not in it: H.append("(1) %d:%d %s. kelime morph LEM %s korpusta yalnız bu konumda (eş biçim %s %d) — kalemde 'morph LEM ham biçim' notu yok" % (S, n, m.group(1), lm, _es(lm), LEMSAY[_es(lm)]))

# ── (2) KIP_SAPMA_KAPSAM ──
_TUM = ' '.join(ITEMS)
KN = _TUM.split('kip notu (', 1)[1].split('kip sapma notu (', 1)[0] if 'kip notu (' in _TUM else ''
KS = _TUM.split('kip sapma notu (', 1)[1] if 'kip sapma notu (' in _TUM else ''
for x in dict.fromkeys(re.findall(r"(?<!\S)'((?:[^']|'(?=[a-zâîûçğışöü]))+)' IMPF (?:JUS|SUBJ)", KN)):
    EN['kip'] += 1
    if "'%s' IMPF" % x not in KS: H.append("(2) kip notunda '%s' IMPF JUS / SUBJ — kip sapma notunda yok" % x)

# ── (3) EK_IKI_KALEM_ORTAKSIZ ──
for n, L_ in SEG.items():
    if not A <= n <= B: continue
    SA, SB = collections.defaultdict(list), collections.defaultdict(list)
    for _, _, its in L_:
        for i_, it in enumerate(its):
            for k, w in re.findall(r"(\d+)\. kelimede [\wçğıöşüâîû]+ eki ile \('([^']+)' içinde\)", it): SA[(int(k), w)].append(it)
            for k, w in re.findall(r"(\d+)\. kelimede '([^']+)' ile", it): SB[(int(k), w)].append(it)
    for kw in sorted(set(SA) & set(SB)):
        EN['ek'] += 1
        if not any('ortak' in it for it in SA[kw] + SB[kw]):
            H.append("(3) %d:%d %d. kelime '%s' iki kalemde sahiplenilmiş, 'ortak' notu yok" % (S, n, kw[0], kw[1]))

# ── (4) A4_SAHIS_GECIS_AYET ──
for n in range(A, B + 1):
    if not M.get(n): continue
    EN['a4'] += 1
    if 'şahıs geçişi' not in a4(n): H.append("(4) %d:%d A4'te ayetler arası 'şahıs geçişi' kaydı yok" % (S, n))

# ── (5) ELLISTE_AD_SEG ──
BI = ' '.join(m for m in ITEMS if m.startswith('bölüm:'))
mb = re.search(r'bölüm blokları ([\d, ve]+)', BI)
bl = [x for x in (int(y) for y in re.findall(r'\d+', mb.group(1))) if x <= int(NN)] if mb else []
MK = ' '.join(m for m in ITEMS if m.startswith('meal karşılık farkı kararları'))
EL = MK.split('bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ', 1)[1] if 'bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ' in MK else ''
if bl and EL:
    AD, KR = set(), set()
    for b_ in bl:
        f_ = _BK + 'b%02d/yap/seg.py' % b_
        if not os.path.exists(f_): continue
        g_ = {}; exec(open(f_, encoding='utf-8').read(), g_)
        for _n, L2 in g_['SEG'].items():
            for _, _, its in L2:
                for it in its:
                    m = re.match(r"'((?:[^']|'(?=[a-zâîûçğışöü]))+)' \d+\. kelimede (?:'([^']+)' ile)?", it)
                    if m:
                        AD.add(m.group(1))
                        if m.group(2): KR.add((m.group(1), m.group(2)))
    for m in re.finditer(r"(?:^|; )'(.+?)' \(([^()]*)\) — çakışma", EL):
        ad = m.group(1); EN['elad'] += 1
        if ad not in AD: H.append("(5) bölüm içi eş edat listesinde '%s' — bölüm bloklarının seg kalemlerinde ad olarak yok" % ad); continue
        for k in m.group(2).split(' / '):
            k = k.strip()
            if not (k.startswith("'") and k.endswith("'")): continue
            if (ad, k[1:-1]) not in KR: H.append("(5) bölüm içi eş edat '%s' karşılığı %s seg karşılığıyla bayt eş değil" % (ad, k))

for h in H: print('HATA', h)
print('bolum59_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
