# sûre 8 bölüm 2 kapanış denetimi araç kuralları (bekleyen_ariza_8_b04.txt 2. öğe) — salt okur:
#  (1) SEG_IKI_NOKTA_A3: seg'de 'iki nokta ile açılım' notu taşıyan ayetin ◈A A3 alanı '—' olmaz (söz biçimli içerik kaydı)
#  (2) EK_SAHIP_ICINDE: bir ayetin seg kalemlerinde "X eki ile 'W'" ve "X eki ile ('W' içinde)" biçimleri normalleştirilir; bir (X, W) çifti iki kalemde sahiplenilmez
#  (3) ELLISTE_KARSILIK_TAM: bölümün bütün bloklarında (es_edat çıktısı) iki ya da daha çok karşılık alan her edat / zamir, bölüm içi eş edat listesinde bütün karşılıklarıyla anılır
#  (4) DARALTMA_BAG_ARALIK: 'daraltılmış kalıp — bag kalıbının' notlu emsal satırının Arapça kalıbı, o emsal ile ayetin bag kaydındaki harekesiz alıntının alt dizesidir
#  (5) YONETIM_TAKDIR_FIIL: 'fiil yönetimi takdiri' notlu seg kaleminin kesiminde (kalemlerin andığı kelimeler) morph V ya da ACT_PCPL bulunur
# kullanım (/home/claude'dan): python3 sunum/bolum58_kurallar.py A B NN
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

# ── (1) SEG_IKI_NOKTA_A3 ──
for n, L_ in SEG.items():
    if not any('iki nokta ile açılım' in it for _, _, its in L_ for it in its): continue
    EN['iki_nokta'] += 1
    l = satir(n, '◈A'); a3 = l.split(' A3 ', 1)[1].split('; A4 ', 1)[0].strip() if ' A3 ' in l else ''
    if a3 in ('', '—'): H.append("(1) %d:%d seg 'iki nokta ile açılım' — ◈A A3 '—' (söz biçimli içerik kaydı yok)" % (S, n))

# ── (2) EK_SAHIP_ICINDE ──
for n, L_ in SEG.items():
    c = collections.Counter()
    for _, _, its in L_:
        for it in its:
            for e, w in set(re.findall(r"(\w+) eki ile \(?'([^']+)'", it)): c[(e, w)] += 1
    for (e, w), v in sorted(c.items()):
        EN['ek'] += 1
        if v > 1: H.append("(2) %d:%d '%s' içindeki %s eki %d kalemde sahiplenilmiş (parantezli biçim dahil)" % (S, n, w, e, v))

# ── (3) ELLISTE_KARSILIK_TAM ──
def _run(*a):
    import subprocess
    return subprocess.run(['python3'] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout
BI = ' '.join(m for m in ITEMS if m.startswith('bölüm:'))
mb = re.search(r'bölüm blokları ([\d, ve]+)', BI)
bl = [int(x) for x in re.findall(r'\d+', mb.group(1))] if mb else []
bl = [x for x in bl if x <= int(NN)]
if bl:
    KR = collections.defaultdict(set)
    for b_ in bl:
        f_ = _BK + 'b%02d/yap/seg.py' % b_
        if not os.path.exists(f_): continue
        g_ = {}; exec(open(f_, encoding='utf-8').read(), g_)
        for _n, L2 in g_['SEG'].items():
            for _, _, its in L2:
                for it in its:
                    m = re.match(r"'((?:[^']|'(?=[a-zâîûçğışöü]))+)' \d+\. kelimede (?:('[^']+') ile|(karşılıksız)|([\wçğıöşüâîû]+ eki) ile)", it)
                    if m: KR["'%s'" % m.group(1)].add((m.group(2) or m.group(3) or m.group(4)).lower())
    MK = ' '.join(m for m in ITEMS if m.startswith('meal karşılık farkı kararları'))
    EL = MK.split('bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ', 1)[1] if 'bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ' in MK else ''
    LS = {}
    for m in re.finditer(r"(?:^|; )('.+?') \(([^()]*)\) — çakışma", EL):
        LS[m.group(1)] = {x.strip().lower() for x in m.group(2).split(' / ')}
    for x, ks in sorted(KR.items()):
        if len(ks) < 2: continue
        EN['elliste'] += 1
        if x not in LS: H.append("(3) bölüm içi eş edat %s (%s) listede yok" % (x, ' / '.join(sorted(ks)))); continue
        eks = sorted(ks - LS[x])
        if eks: H.append("(3) bölüm içi eş edat %s listesinde eksik karşılık: %s" % (x, ', '.join(eks)))

# ── (4) DARALTMA_BAG_ARALIK ──
_bg = Y + 'bag_%d_%d_%d.txt' % (S, A, B)
BAGQ = {}
if os.path.exists(_bg):
    for d in ast.literal_eval('[' + ''.join(l for l in open(_bg, encoding='utf-8') if not l.lstrip().startswith('#')) + ']'):
        q = re.search(r"harekesiz '(.+?)'; sayım", d.get('kural', ''))
        if q: BAGQ[d['bag']] = q.group(1)
MI = ' '.join(m for m in ITEMS if m.startswith('meal (okuma'))
EMK = MI.split('emsal meal karşılık farkları', 1)[1].split('): ', 1)[-1].split('; kip notu')[0] if 'emsal meal karşılık farkları' in MI else ''
HRF = "a-zçğıöşüâîûA-ZÇĞİÖŞÜÂÎÛ"
Q = r"'((?:[^']|(?<=[%s])'(?=[a-zçğıöşüâîû]))+)'" % HRF
for m in re.finditer(Q + r" %d:(\d+) " % S + Q + r" / (\d+:\d+) " + Q + r" \(emsal metninde\) — ([^;]*(?:\([^)]*\))?)", EMK):
    k, a_, e, rest = m.group(1), int(m.group(2)), m.group(4), m.group(6)
    if 'daraltılmış kalıp — bag kalıbının' not in rest: continue
    bq = BAGQ.get('%s → %d:%d' % (e, S, a_))
    if bq is None: continue
    EN['daralt'] += 1
    if k not in bq: H.append("(4) %d:%d '%s' / %s daraltılmış kalıp notu — kalıp bag harekesiz alıntısının ('%s') alt dizesi değil" % (S, a_, k[:40], e, bq[:40]))

# ── (5) YONETIM_TAKDIR_FIIL ──
for n, L_ in SEG.items():
    for tr, ar, its in L_:
        ws = {int(x) for it in its for x in re.findall(r'(\d+)\. kelime', it)}
        if not ws: continue
        fiil = any(pos == 'V' or 'ACT_PCPL' in f for w in ws for pos, f in MW.get((n, w), []))
        for it in its:
            if 'fiil yönetimi takdiri' not in it: continue
            EN['yonetim'] += 1
            if not fiil: H.append("(5) %d:%d '%s' kesiminde morph V / ACT_PCPL yok — 'fiil yönetimi takdiri': %s" % (S, n, tr[:30], it[:50]))

for h in H: print('HATA', h)
print('bolum58_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
