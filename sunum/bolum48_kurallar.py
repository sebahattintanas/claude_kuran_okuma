# sûre 7 bölüm 12 kapanış denetimi araç kuralları (bekleyen_ariza_7_b34.txt 2. öğe) — salt okur:
#  (1) KARAR_KARSILIK_KAPSAM: 'meal karşılık farkı kararları' maddesindeki "'X' — çakışma değil (… — …)" satırının parantezi, seg'de X edatının bu bloktaki tırnaklı karşılıklarının ("'X' N. kelimede 'Y' ile") hepsini anar
#  (2) AD_LEM_BIR: bir parçalı (morph'ta bir LEM taşıyan) kelimelerde eş LEM seg'de bir edat adıyla anılır
#  (3) BAG_ENUZUN: bag kaydındaki harekesiz 'say S:a i-j' aralığını içeren ve say2 sınıf sözlüğü eş olan daha uzun 'say S:a p-q' anahtarı varsa bağ ondan kurulur
#  (4) EK_CIFT_SAHIP: bir ayetin seg notlarında "<ad> eki ile 'W'" kaydı (eş ek adı ve W) birden çok maddede geçmez
#  (5) HITAP_VOC: ◈A A4 "muhatap 2.. (ayet içi, 'W' N. kelime — hitap)" kaydında N. kelimede morph VOC yoksa 'hitap' yazılmaz
# kullanım (/home/claude'dan): python3 sunum/bolum48_kurallar.py A B NN
import re, sys, ast, os, collections
import sys as _sy; _sy.path.insert(0, '/home/claude/sunum'); from sure import BK as _BK, S
A, B, NN = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
Y = '/home/claude/yamalar/'
H = []
M, MEAL = {}, {}
exec(open(Y + 'metin_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read(), {'M': M, 'MEAL': MEAL})
EN = collections.Counter()
MO = {}
f_ = _BK + 'b%s/morph.txt' % NN
if os.path.exists(f_):
    for l in open(f_, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        s_, a_, w_ = p[0].split(':')[:3]
        MO[(int(a_), int(w_))] = p[2] if len(p) > 2 else ''
S2 = {}
_s2 = _BK + 'b%s/say2.txt' % NN
if os.path.exists(_s2):
    for blk in open(_s2, encoding='utf-8').read().split('### ')[1:]:
        L = blk.strip().splitlines()
        m = re.match(r'(\d+) (\{.*\})$', L[-1].strip())
        if m: S2[L[0].strip()] = ast.literal_eval(m.group(2))
SEG = {}
_seg = _BK + 'b%s/yap/seg.py' % NN
if os.path.exists(_seg): exec(open(_seg, encoding='utf-8').read(), _g := {}); SEG = _g.get('SEG', {})
AR = open(Y + 'ariza_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read() if os.path.exists(Y + 'ariza_%d_%d_%d.txt' % (S, A, B)) else ''
HRF = "a-zçğıöşüâîûA-ZÇĞİÖŞÜÂÎÛ"
ITEM_RE = re.compile(r"^'((?:[^']|'(?=[%s]))+)' (\d+)\. kelimede '([^']+)' ile" % HRF)

# ── (1) KARAR_KARSILIK_KAPSAM ──
KR = collections.defaultdict(set)
for n in range(A, B + 1):
    for tr, q, its in SEG.get(n, []):
        for it in its:
            m = ITEM_RE.match(it)
            if m: KR[m.group(1)].add(m.group(3).lower())
mk = AR.split('meal karşılık farkı kararları', 1)[-1].split('bölüm içi eş edat', 1)[0] if 'meal karşılık farkı kararları' in AR else ''
for m in re.finditer(r"; '((?:[^']|'(?=[%s]))+)' — çakışma değil \(([^)]*)\)" % HRF, mk):
    x, par = m.group(1), m.group(2).split(' — ')[0].lower()
    if x not in KR: continue
    EN['karar'] += 1
    eks = sorted(k for k in KR[x] if k not in par)
    if eks: H.append("(1) '%s' kapalı kararı bu bloktaki karşılıkları kapsamıyor: %s" % (x, ', '.join("'%s'" % k for k in eks)))

# ── (2) AD_LEM_BIR ──
AD = collections.defaultdict(set)
for n in range(A, B + 1):
    for tr, q, its in SEG.get(n, []):
        for it in its:
            m = re.match(r"^'((?:[^']|'(?=[%s]))+)' (\d+)\. kelimede" % HRF, it)
            if not m: continue
            f_ = MO.get((n, int(m.group(2))), '')
            lems = re.findall(r'LEM:([^|+\s]+)', f_)
            if ' + ' in f_ or len(lems) != 1: continue
            EN['ad'] += 1
            AD[lems[0]].add(m.group(1))
for lem, ads in sorted(AD.items()):
    if len(ads) > 1: H.append("(2) LEM %s seg'de birden çok adla: %s" % (lem, ', '.join("'%s'" % a for a in sorted(ads))))

# ── (3) BAG_ENUZUN ──
_bf = Y + 'bag_%d_%d_%d.txt' % (S, A, B)
if os.path.exists(_bf):
    for b_ in ast.literal_eval('[' + open(_bf, encoding='utf-8').read() + ']'):
        km = re.search(r"sayım 'say %d:(\d+) (\d+)-(\d+)'" % S, b_['kural'])
        if not km or 'harekesiz' not in b_['kural']: continue
        a_, i, j = map(int, km.groups())
        k = 'say %d:%d %d-%d' % (S, a_, i, j)
        if k not in S2: continue
        EN['bag'] += 1
        for k2, d2 in S2.items():
            m2 = re.match(r'say %d:%d (\d+)-(\d+)$' % (S, a_), k2)
            if m2 and int(m2.group(1)) <= i and j <= int(m2.group(2)) and (int(m2.group(1)), int(m2.group(2))) != (i, j) and d2 == S2[k]:
                H.append("(3) bag %s — '%s' eş listeli daha uzun '%s' anahtarı var" % (b_['bag'], k, k2)); break

# ── (4) EK_CIFT_SAHIP ──
for n in range(A, B + 1):
    c = collections.Counter()
    for tr, q, its in SEG.get(n, []):
        for it in its:
            for e, w in set(re.findall(r"(\w+) eki ile '([^']+)'", it)):
                c[(e, w)] += 1
    for (e, w), v in sorted(c.items()):
        EN['ek'] += 1
        if v > 1: H.append("(4) %d:%d '%s' içindeki %s eki %d maddede sahiplenilmiş" % (S, n, w, e, v))

# ── (5) HITAP_VOC ──
for n in range(A, B + 1):
    for m in re.finditer(r"muhatap 2\w+ \(ayet içi, '([^']+)' (\d+)\. kelime — hitap\)", M.get(n, '')):
        EN['hitap'] += 1
        if 'VOC' not in MO.get((n, int(m.group(2))), ''): H.append("(5) %d:%d %s. kelime 'hitap' — morph VOC yok" % (S, n, m.group(2)))

H = list(dict.fromkeys(H))
print('denetlenen: ' + ', '.join('%s %d' % kv for kv in sorted(EN.items())))
for h in H: print('HATA ' + h)
print('bolum48_kurallar hata: %d' % len(H))
