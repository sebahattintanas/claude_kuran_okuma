# sûre 7 bölüm 20 kapanış denetimi araç kuralları (bekleyen_ariza_7_b54.txt 2. öğe) — salt okur:
#  (1) SURE_KAPANIS_A4: sûrenin son ayeti bu blokta ise o ayetin A4'ü 'sûre kapanışı' taşır
#  (2) IZA_T_SART_CEVAP_ESIT: bölümde T 'izâ' ile 'şart → cevap' kaydı varsa, söz dışında morph T 'izâ' ve ardından fiil taşıyan her ayetin A4'ünde 'şart → cevap' ya da 'kapsam dışı' kaydı bulunur
#  (3) REM_SAPMA_BASLIK_REM: ARIZA söz / tırnak maddesindeki REM sapması başlığı betiğin ölçütünü ('A3 aralığında morph REM') taşır; 'morph REL' yazımı bulgu
#  (4) DIZI_SONUC_ANILIS: say2'de iki ya da daha çok ayet veren her 'dizi S a i j' koşusu ◇ kaynağında anılır; ayet kümesi anılmış daha geniş bir dizinin kümesince kapsanan koşu hariç
#  (5) SEG_MASTAR_VN: seg notunda 'mastar' denen kelime morph'ta VN etiketi taşır
# kullanım (/home/claude'dan): python3 sunum/bolum56_kurallar.py A B NN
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

# ── (1) SURE_KAPANIS_A4 ──
SON_AYET = 0
for l in open('/home/claude/calisma/morph.txt', encoding='utf-8'):
    if l.startswith('%d:' % S): SON_AYET = max(SON_AYET, int(l.split(':')[1]))
    elif SON_AYET: break
if A <= SON_AYET <= B:
    EN['sure_son'] += 1
    if 'sûre kapanışı' not in a4(SON_AYET): H.append("(1) %d:%d sûrenin son ayeti — A4'te 'sûre kapanışı' yok" % (S, SON_AYET))

# ── (2) IZA_T_SART_CEVAP_ESIT ──
BL = [k for k in sorted(BOLUM) if int(NN) in BOLUM and BOLUM[k] == BOLUM[int(NN)] and k <= int(NN)]
USUL = False
for k in BL:
    a_, b_ = PLAN[k]
    mm = {}; f_ = Y + 'metin_%d_%d_%d.txt' % (S, a_, b_)
    if os.path.exists(f_): exec(open(f_, encoding='utf-8').read(), {'M': mm, 'MEAL': {}})
    if any("şart → cevap (ayet içi; T 'izâ'" in v for v in mm.values()): USUL = True
if USUL:
    for n in range(A, B + 1):
        ws = sorted(w for (a_, w) in MW if a_ == n)
        for w in ws:
            if not any(pos == 'N' and re.search(r'(?:^|\|)T(?:\||$)', f) for pos, f in MW[(n, w)]): continue
            if any(i <= w <= j for i, j in soz_araliklari(n)): continue
            if not any(pos == 'V' for w2 in ws if w2 > w for pos, _ in MW[(n, w2)]): continue
            EN['iza'] += 1
            t = a4(n)
            if 'şart → cevap' not in t and 'kapsam dışı' not in t: H.append("(2) %d:%d %d. kelime T 'izâ' — A4'te 'şart → cevap' / 'kapsam dışı' kaydı yok (bölümde T 'izâ' usulü var)" % (S, n, w))

# ── (3) REM_SAPMA_BASLIK_REM ──
for x in ITEMS:
    for m in re.finditer(r"REM sapması \(komut 'python3 sunum/bolum4_kurallar\.py[^)]*— A3 aralığında morph (\w+)", x):
        EN['rem'] += 1
        if m.group(1) != 'REM': H.append("(3) REM sapması başlığı 'A3 aralığında morph %s' — betik ölçütü REM" % m.group(1))

# ── (4) DIZI_SONUC_ANILIS ──
_s2 = _BK + 'b%02d/say2.txt' % int(NN)
_mb = _BK + 'b%02d/yap/metin_body.py' % int(NN)
if os.path.exists(_s2) and os.path.exists(_mb):
    MB = open(_mb, encoding='utf-8').read()
    DZ = {}
    for blk in open(_s2, encoding='utf-8').read().split('### ')[1:]:
        L_ = blk.strip().split('\n')
        m = re.match(r'dizi %d (\d+) (\d+) (\d+)$' % S, L_[0])
        if not m or not A <= int(m.group(1)) <= B: continue
        refs = set(x.strip().rstrip('†') for x in L_[2].split(',')) if len(L_) > 2 else set()
        DZ[L_[0]] = (int(m.group(1)), int(m.group(2)), int(m.group(3)), refs)
    ANIL = {k for k in DZ if "'%s'" % k in MB}
    for k, (a_, i_, j_, refs) in sorted(DZ.items()):
        if len(refs) < 2 or k in ANIL: continue
        EN['dizi'] += 1
        if any(DZ[q][0] == a_ and DZ[q][1] <= i_ and DZ[q][2] >= j_ and DZ[q][3] >= refs for q in ANIL): continue
        H.append("(4) '%s' %d ayet (%s) — ◇ kaynağında anılmamış" % (k, len(refs), ', '.join(sorted(refs))))

# ── (5) SEG_MASTAR_VN ──
_sg = _BK + 'b%02d/yap/seg.py' % int(NN)
if os.path.exists(_sg):
    g_ = {}; exec(open(_sg, encoding='utf-8').read(), g_)
    for n, L_ in g_['SEG'].items():
        for tr_, ar_, its in L_:
            for it in its:
                m = re.match(r"'[^']*' '(?:[^']|'(?=[a-zâîûçğışöü]))+' (?:karşılığı|açılımı) \((\d+)\. kelime; (.*)\)$", it)
                if not m or not re.search(r'\bmastar\b', m.group(2)): continue
                w = int(m.group(1)); EN['mastar'] += 1
                if not any('VN' in f.split('|') for _, f in MW.get((n, w), [])): H.append("(5) %d:%d %d. kelime seg notu 'mastar' — morph VN etiketi yok: %s" % (S, n, w, it[:60]))

for h in H: print('HATA', h)
print('bolum56_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
