# sûre 8 bölüm 4 kapanış denetimi araç kuralları (bekleyen_ariza_8_b09.txt 2. öğe) — salt okur:
#  (1) KIP_SAPMA_EK_SEG: kip sapma notundaki fiilin tırnaklı eki ('-x'), o ayetin seg fiil kaleminin tırnaklı ekleri arasında ya da 'lâ' / 'lem' / 'len' kaleminin ekiyle bitişiminde bayt eş bulunur
#  (2) OLUMSUZ_EK_ORTAKSIZ: ayet içinde 'lâ' kalemi '-me-' / '-ma-' sahipleniyorken bir fiil kaleminin tırnaklı eki '-me' / '-ma' ile başlıyorsa fiil kaleminde 'ortak' notu bulunur
#  (3) A4_SART_CEVAP_KIP: kip sapma notunda 'şart cevabı' denen her fiil, o ayetin A4 alanında tırnaklı adıyla anılır
#  (4) ARIZA_ETIKET_ALINTI_ME: ARIZA "morph ... ölçüm kipinde yok" maddesindeki her tırnaklı alıntı bloğun metin dosyasında tırnaklı olarak bayt eş geçer
#  (5) A1_EK_MORPH_SUFF: A1'de "eki (adsız; ...)" grubundaki her kelime numarasının morph'unda PRON|SUFF parçası bulunur; yoksa 'zamiri' etiketi kullanılır
# kullanım (/home/claude'dan): python3 sunum/bolum60_kurallar.py A B NN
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



Q = r"'((?:[^']|'(?=[a-zâîûçğışöü]))+)'"
_TUM = ' '.join(ITEMS)
KS = _TUM.split('kip sapma notu (', 1)[1].split('): ', 1)[1] if 'kip sapma notu (' in _TUM else ''
KS = KS.split('", ', 1)[0]
GIR = []
for g in ust_bol(KS):
    m = re.match(r"\s*" + Q + r" (?:IMPF|PERF|IMPV)[^']*?%d:(\d+)'" % S, g)
    if not m: continue
    a_ = int(m.group(2))
    ek = re.search(r"\('(-[^']+)'", g)
    GIR.append((m.group(1), a_, ek.group(1) if ek else None, g))
def fiil_kalem(a_, x):
    out = []
    for _, _, its in SEG.get(a_, []):
        for it in its:
            if re.match(r"'[^']+-' '%s' (?:karşılığı|açılımı)" % re.escape(x), it): out.append(it)
    return out
def olumsuz_ek(a_):
    out = []
    for _, _, its in SEG.get(a_, []):
        for it in its:
            m = re.match(r"'(?:lâ|lem|len)' \d+\. kelimede '(-[^']+)' ile", it)
            if m: out.append(m.group(1).rstrip('-'))
    return out

# ── (1) KIP_SAPMA_EK_SEG ──
for x, a_, ek, g in GIR:
    if not ek or not A <= a_ <= B: continue
    fk = fiil_kalem(a_, x)
    if not fk: continue
    EN['ek'] += 1
    ekler = set(e for it in fk for e in re.findall(r"'(-[^']+)'", it))
    if not ekler: continue
    bit = {o + e.lstrip('-') for o in olumsuz_ek(a_) for e in ekler} | {e1 + e2.lstrip('-') for e1 in ekler for e2 in ekler if e1 != e2}
    if ek not in ekler and ek not in bit:
        H.append("(1) %d:%d '%s' kip sapma notunda %s — seg fiil kaleminde ekler %s" % (S, a_, x, ek, ', '.join(sorted(ekler))))

# ── (2) OLUMSUZ_EK_ORTAKSIZ ──
for a_, L_ in SEG.items():
    if not A <= a_ <= B: continue
    ol = olumsuz_ek(a_) + (['-me'] if any("'-me-' takdiri" in it or "'-ma-' takdiri" in it for _, _, its in L_ for it in its) else [])
    if not any(o.startswith(('-me', '-ma')) for o in ol): continue
    for _, _, its in L_:
        for it in its:
            if not re.match(r"'[^']+-' '[^']+' (?:karşılığı|açılımı) \(\d+\. kelime", it): continue
            eks = re.findall(r"'(-[^']+)'", it)
            if any(e.startswith(('-me', '-ma')) for e in eks):
                EN['olumsuz'] += 1
                if 'ortak' not in it: H.append("(2) %d:%d fiil kalemi '%s' — olumsuzluk eki 'lâ' kaleminde ayrıca sahiplenilmiş, 'ortak' notu yok" % (S, a_, it[:50]))

# ── (3) A4_SART_CEVAP_KIP ──
for x, a_, ek, g in GIR:
    if not A <= a_ <= B or 'şart cevabı' not in g: continue
    EN['cevap'] += 1
    if "'%s" % x not in a4(a_) and "%s'" % x not in a4(a_): H.append("(3) %d:%d '%s' kip sapma notunda şart cevabı — A4'te anılmamış" % (S, a_, x))

# ── (4) ARIZA_ETIKET_ALINTI_ME ──
MTUM = ' '.join(M.get(n, '') for n in range(A, B + 1))
for it in ITEMS:
    if not (it.startswith('morph ') and 'ölçüm kipinde yok' in it): continue
    for m in re.finditer(r"(?<![\w'])" + Q + r" %d:\d+" % S, it):
        q = m.group(1); EN['etiket'] += 1
        if "'%s'" % q not in MTUM: H.append("(4) ARIZA etiket maddesi alıntısı '%s' — metin dosyasında tırnaklı bayt eş yok" % q)

# ── (5) A1_EK_MORPH_SUFF ──
for n in range(A, B + 1):
    l = satir(n, '◈A'); a1 = l.split(' A1 ', 1)[1].split('; A2 ')[0] if ' A1 ' in l else ''
    for m in re.finditer(r"eki \(adsız;[^()]*?— ([\d., ve]+?) kelime\)", a1):
        for w in map(int, re.findall(r'(\d+)\.', m.group(1))):
            if (n, w) not in MW: continue
            EN['suff'] += 1
            if not any('PRON' in ft and 'SUFF' in ft for t, ft in MW[(n, w)]):
                H.append("(5) %d:%d %d. kelime A1'de 'eki' grubunda — morph PRON|SUFF yok" % (S, n, w))

for h in H: print('HATA', h)
print('bolum60_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
