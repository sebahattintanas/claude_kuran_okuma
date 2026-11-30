# sûre 7 bölüm 11 kapanış denetimi araç kuralları (bekleyen_ariza_7_b31.txt 2. öğe) — salt okur:
#  (1) FAIL_FIILDEN_SONRA: "fiil uyumu; … N. kelime — fail M. kelime" kaydında M > N (fail fiilin ardında; önceki ada giden gizli zamir 'adsız; gönderge' ile yazılır)
#  (2) FAIL_NOM: "fiil uyumu; … — fail M. kelime" kaydında M. kelime morph'ta NOM taşır
#  (3) TAKDIR_ICINDE_CELISKI: aynı ayetin seg notlarında "('W' içinde" alıntısı ile "'W' takdiri" bir arada geçmez
#  (4) BAG_SINIF_HAREKESIZ: bag kaydı 'lemma dizisi eşi 'dizi S a i j'' iken eş aralığın harekesiz sayımı ('say S:a i-j') emsali listeliyorsa bağ harekesiz kalıpla kurulur
#  (5) ADDR_DIST: ◇ kip kaydında 'ADDR' anılan kelimede morph DIST parçası varsa 'DIST' de anılır
# kullanım (/home/claude'dan): python3 sunum/bolum47_kurallar.py A B NN
import re, sys, ast, os, collections
import sys as _sy; _sy.path.insert(0, '/home/claude/sunum'); from sure import BK as _BK, S
A, B, NN = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
Y = '/home/claude/yamalar/'
H = []
M, MEAL = {}, {}
exec(open(Y + 'metin_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read(), {'M': M, 'MEAL': MEAL})
EN = collections.Counter()
MO = {}
for nn in range(1, int(NN) + 1):
    f_ = _BK + 'b%02d/morph.txt' % nn
    if not os.path.exists(f_): continue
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

# ── (1) FAIL_FIILDEN_SONRA / (2) FAIL_NOM ──
for n in range(A, B + 1):
    for m in re.finditer(r"fiil uyumu;[^)]*?(\d+)\. kelime — fail (\d+)\. kelime", M.get(n, '').split('\n')[0]):
        v, f = int(m.group(1)), int(m.group(2))
        EN['fail'] += 1
        if f <= v: H.append("(1) %d:%d fiil %d. kelime — fail %d. kelime fiilden önce (gizli zamir 'adsız; gönderge' ile yazılmalı)" % (S, n, v, f))
        if not re.search(r'\bNOM\b', MO.get((n, f), '')):
            H.append("(2) %d:%d 'fiil uyumu' faili %d. kelime morph NOM değil" % (S, n, f))

# ── (3) TAKDIR_ICINDE_CELISKI ──
SEG = {}
_seg = _BK + 'b%s/yap/seg.py' % NN
if os.path.exists(_seg): exec(open(_seg, encoding='utf-8').read(), _g := {}); SEG = _g.get('SEG', {})
for n in range(A, B + 1):
    its = [it for x in SEG.get(n, []) for it in x[2]]
    tak = set(re.findall(r"^'([^']+)' takdiri", ' \n'.join(its), re.M))
    for it in its:
        for w in re.findall(r"\('([^']+)' içinde", it):
            EN['icinde'] += 1
            if w in tak: H.append("(3) %d:%d '%s' hem takdir hem karşılık taşıyan kelime ('%s' içinde)" % (S, n, w, w))

# ── (4) BAG_SINIF_HAREKESIZ ──
_bf = Y + 'bag_%d_%d_%d.txt' % (S, A, B)
if os.path.exists(_bf):
    for b_ in ast.literal_eval('[' + open(_bf, encoding='utf-8').read() + ']'):
        dm = re.search(r"lemma dizisi eşi 'dizi %d (\d+) (\d+) (\d+)'" % S, b_['kural'])
        if not dm or 'harekesiz' in b_['kural']: continue
        e = b_['bag'].split(' → ')[0]
        k = 'say %d:%s %s-%s' % (S, dm.group(1), dm.group(2), dm.group(3))
        EN['bag_dizi'] += 1
        if e in S2.get(k, {}).get('basilan', []):
            H.append("(4) bag %s — '%s' harekesiz sayımı emsali listeliyor, bağ lemma dizisiyle kurulmuş" % (b_['bag'], k))

# ── (5) ADDR_DIST ──
for n in range(A, B + 1):
    for m in re.finditer(r"'([^']+)' \((\d+)\.\) ([^;(]*ADDR[^;(]*)", M.get(n, '').split('\n')[0]):
        w = int(m.group(2))
        EN['addr'] += 1
        if 'DIST' in MO.get((n, w), '') and 'DIST' not in m.group(3):
            H.append("(5) %d:%d %d. kelime 'ADDR' anılmış, morph DIST parçası anılmamış" % (S, n, w))

H = list(dict.fromkeys(H))
print('denetlenen: ' + ', '.join('%s %d' % kv for kv in sorted(EN.items())))
for h in H: print('HATA ' + h)
print('bolum47_kurallar hata: %d' % len(H))
