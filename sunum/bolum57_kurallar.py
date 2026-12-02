# sûre 8 bölüm 1 kapanış denetimi araç kuralları (bekleyen_ariza_8_b01.txt 2. öğe) — salt okur:
#  (1) YER_TUTUCU_KALINTI: ARIZA çıktısında, blok şablonunda (yap/I_body.py) da geçen madde yuvasında (': X' ardından ';', ',', ')' ya da madde sonu) büyük harfli alt çizgisiz yer tutucu (morph etiket sözlüğü dışı) kalmaz
#  (2) IZA_T_SART_CEVAP_BLOK: söz dışında morph T 'izâ' ve ardından fiil taşıyan her ayetin A4'ünde, bölüm usulüne bakılmaksızın 'şart → cevap' ya da 'kapsam dışı' kaydı bulunur
#  (3) SAY_SONUC_ANILIS: say2'de iki ya da daha çok ayet veren her üç ve daha uzun kelimelik 'say S:a i-j' koşusu ◇ kaynağında ya da ARIZA maddelerinde (geniş eşli sayımlar) anılır; ayet kümesi anılmış daha geniş bir 'say' koşusunun kümesince kapsanan koşu hariç
#  (4) BAG_ALINTI_SAY_ESIT: bag kaydındaki harekesiz alıntı, etiketlediği 'say S:a i-j' koşusunun ◇ kaynağındaki alıntısına bayt eşittir
#  (5) SEG_EK_GOVDE: seg fiil kalemindeki '-ek' alıntısı, meal kesimindeki fiil sözcüğünden gövde düşülünce kalan dizenin sonudur ve kalan dizenin baş ünlüsünü dışarıda bırakmaz (olumsuzluk gibi ayrı kalemli ekler aradan çıkar; gövde sözcükte aynen geçmiyorsa denetlenmez)
# kullanım (/home/claude'dan): python3 sunum/bolum57_kurallar.py A B NN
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
_mb = _yap + 'metin_body.py'
MB = open(_mb, encoding='utf-8').read() if os.path.exists(_mb) else ''

# ── (1) YER_TUTUCU_KALINTI ──
_ib = _yap + 'I_body.py'
if os.path.exists(_ib):
    IB = open(_ib, encoding='utf-8').read()
    VOC = set()
    for f_ in glob.glob(_BK + 'b*/morph%d.txt' % S) + ['/home/claude/calisma/morph.txt']:
        if not os.path.exists(f_): continue
        for l in open(f_, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if len(p) >= 4: VOC.update(re.split(r'[|:]', p[3])); VOC.add(p[2])
    gor = set()
    for x in ITEMS:
        for t in re.findall(r'(?:: |; )([A-Z][A-Z0-9]{3,})(?=[;,)]|$)', x):
            if t in VOC or t in gor or not re.search(r'(?<![\w\'-])%s(?![\w\'-])' % t, IB): continue
            gor.add(t); EN['yer'] += 1
            H.append("(1) ARIZA çıktısında yer tutucu kaldı: %s" % t)

# ── (2) IZA_T_SART_CEVAP_BLOK ──
for n in range(A, B + 1):
    ws = sorted(w for (a_, w) in MW if a_ == n)
    for w in ws:
        if not any(pos == 'N' and re.search(r'(?:^|\|)T(?:\||$)', f) for pos, f in MW[(n, w)]): continue
        if any(i <= w <= j for i, j in soz_araliklari(n)): continue
        if not any(pos == 'V' for w2 in ws if w2 > w for pos, _ in MW[(n, w2)]): continue
        EN['iza'] += 1
        t = a4(n)
        if 'şart → cevap' not in t and 'kapsam dışı' not in t: H.append("(2) %d:%d %d. kelime T 'izâ' — A4'te 'şart → cevap' / 'kapsam dışı' kaydı yok" % (S, n, w))

# ── (3) SAY_SONUC_ANILIS ──
_s2 = _BK + 'b%02d/say2.txt' % int(NN)
SQ = dict(re.findall(r"say\('(say \d+:\d+ \d+-\d+)', \"([^\"]+)\"", MB))
if os.path.exists(_s2) and MB:
    SY = {}
    for blk in open(_s2, encoding='utf-8').read().split('### ')[1:]:
        L_ = blk.strip().split('\n')
        m = re.match(r'say %d:(\d+) (\d+)-(\d+)$' % S, L_[0])
        if not m or not A <= int(m.group(1)) <= B: continue
        lst = next((x for x in L_ if x.startswith('liste:')), '')
        refs = set(x.strip().rstrip('†') for x in lst[6:].split(',') if x.strip())
        SY[L_[0]] = (int(m.group(1)), int(m.group(2)), int(m.group(3)), refs)
    _it = ' '.join(ITEMS)
    ANIL = {k for k in SY if "'%s'" % k in MB or "'%s'" % k in _it}
    for k, (a_, i_, j_, refs) in sorted(SY.items(), key=lambda kv: kv[1][:3]):
        if len(refs) < 2 or j_ - i_ < 2 or k in ANIL: continue
        EN['say'] += 1
        if any(SY[q][0] == a_ and SY[q][1] <= i_ and SY[q][2] >= j_ and SY[q][3] >= refs for q in ANIL): continue
        H.append("(3) '%s' %d ayet — ◇ kaynağında ve ARIZA'da anılmamış" % (k, len(refs)))

# ── (4) BAG_ALINTI_SAY_ESIT ──
_bg = Y + 'bag_%d_%d_%d.txt' % (S, A, B)
if os.path.exists(_bg) and SQ:
    for d in ast.literal_eval('[' + ''.join(l for l in open(_bg, encoding='utf-8') if not l.lstrip().startswith('#')) + ']'):
        m = re.search(r"harekesiz '(.+?)'; sayım '(say \d+:\d+ \d+-\d+)'", d.get('kural', ''))
        if not m or m.group(2) not in SQ: continue
        EN['bag'] += 1
        if m.group(1) != SQ[m.group(2)]: H.append("(4) bag %s — harekesiz alıntı '%s' / '%s' ◇ alıntısı '%s'" % (d['bag'], m.group(1), m.group(2), SQ[m.group(2)]))

# ── (5) SEG_EK_GOVDE ──
_sg = _yap + 'seg.py'
def kucuk(s_): return s_.replace('I', 'ı').replace('İ', 'i').lower()
if os.path.exists(_sg):
    g_ = {}; exec(open(_sg, encoding='utf-8').read(), g_)
    for n, L_ in g_['SEG'].items():
        for tr_, ar_, its in L_:
            sz = [re.sub(r"[^\wçğıöşüâîû']", '', kucuk(x)) for x in tr_.split()]
            for it in its:
                m = re.match(r"'([^']+)-' '(?:[^']|'(?=[a-zâîûçğışöü]))+' (?:karşılığı|açılımı) \((\d+)\. kelime; .*; '-([^']+)'\)$", it)
                if not m: continue
                gv = kucuk(m.group(1).split()[-1]); ek = m.group(3)
                ad = [x for x in sz if x.startswith(gv) and len(x) > len(gv)]
                if len(ad) != 1: continue
                EN['ek'] += 1
                kal = ad[0][len(gv):]
                if not kal.endswith(ek) or kal[:-len(ek)] in ('a', 'e', 'ı', 'i', 'u', 'ü'): H.append("(5) %d:%d %s. kelime seg eki '-%s' — meal sözcüğü '%s' gövde '%s' sonrası '%s'" % (S, n, m.group(2), ek, ad[0], gv, ad[0][len(gv):]))

for h in H: print('HATA', h)
print('bolum57_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
