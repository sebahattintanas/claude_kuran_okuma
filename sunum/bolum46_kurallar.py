# sûre 7 bölüm 10 kapanış denetimi araç kuralları (bekleyen_ariza_7_b28.txt 2. öğe) — salt okur:
#  (1) KIP_NOTU_MEAL_ALTDIZE: ARIZA kip notundaki her "S:a … 'fiil' TAG … — meal 'X'" kaydında X, o ayetin meal metninde alt dize olarak geçer
#  (2) MUHAFFEFE_A4: seg maddelerinde 'muhaffefe' ya da 'fark lâmı' geçen ayetin ◇ A4 kaydında 'cevap lâmı' geçmez
#  (3) IKILEME_ALINTI_AYRIK: ◇ 'Kök ikilemesi (ölçüm)' kaydında farklı köklere eş alıntı dizisi verilmez (iki kök bitişik ◇ kelimesine düşüyorsa kök kelimesinin kendi parçası alıntılanır)
#  (4) BASKIN_KELIME_BASINA: morph şahısları kelime başına sayıldığında en çok geçen şahıs ölçüm baskınıyla eş değilse ya da beraberlik varsa ◇ A4'te 'beraberlik' / 'toplam farkı' notu
#  (5) GONDERGE_CINS_NOT: ◇ A1'de 3MP / 3MS ek ya da fiil göndergesi dişil lemmalı (ة) bir ada gidiyorsa aynı parantezde 'uyumsuz' notu
# kullanım (/home/claude'dan): python3 sunum/bolum46_kurallar.py A B NN
import re, sys, ast, os, collections
import sys as _sy; _sy.path.insert(0, '/home/claude/sunum'); from sure import BK as _BK, S
A, B, NN = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
Y = '/home/claude/yamalar/'
H = []
TUM = ast.literal_eval('{' + open(Y + 'ariza_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read() + '}')[(A, B)]
M, MEAL = {}, {}
exec(open(Y + 'metin_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read(), {'M': M, 'MEAL': MEAL})
EN = collections.Counter()
Q = r"(?<![^\s(\[])'((?:[^']|(?<=[A-Za-zâîûçğışöüÂÎÛ])'(?=[a-zâîûçğışöü]))+)'"
def item(bas):
    return [m for m in TUM if m.startswith(bas)]
MO = {}
for nn in range(1, int(NN) + 1):
    f_ = _BK + 'b%02d/morph.txt' % nn
    if not os.path.exists(f_): continue
    for l in open(f_, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        s_, a_, w_ = p[0].split(':')[:3]
        MO[(int(a_), int(w_))] = p[2] if len(p) > 2 else ''
B_ARAL = {}
_pl = open(Y + 'blok_plani_%d.txt' % S, encoding='utf-8').read()
for mm in re.finditer(r'^\s+(\d+)\. %d:(\d+)-(\d+)' % S, _pl, re.M): B_ARAL[int(mm.group(1))] = (int(mm.group(2)), int(mm.group(3)))
OLC = {}
f_ = _BK + 'b%s/olcum.txt' % NN
if os.path.exists(f_):
    L = [x for x in open(f_, encoding='utf-8').read().replace('**', '').split('\n\n') if x.strip()]
    for i, x in enumerate(L): OLC[A + i] = x

# ── (1) KIP_NOTU_MEAL_ALTDIZE ──
MI = (item('meal (okuma') or [''])[0]
KN = MI.split('kip notu (', 1)[1].split('kip sapma notu', 1)[0] if 'kip notu (' in MI else ''
cur = None
for g in KN.split('; '):
    am = re.match(r"\s*(?:[^:]*: )?%d:(\d+) " % S, g)
    if am: cur = int(am.group(1))
    mm = re.search(r"— meal " + Q + r"\s*$", g)
    if not mm or cur is None or not (A <= cur <= B): continue
    EN['kip_meal'] += 1
    if mm.group(1) not in MEAL.get(cur, ''):
        H.append("(1) %d:%d kip notu meal '%s' meal metninde yok" % (S, cur, mm.group(1)))

# ── (2) MUHAFFEFE_A4 ──
SEG = {}
_seg = _BK + 'b%s/yap/seg.py' % NN
if os.path.exists(_seg): exec(open(_seg, encoding='utf-8').read(), _g := {}); SEG = _g.get('SEG', {})
for n in range(A, B + 1):
    its = ' '.join(' '.join(x[2]) for x in SEG.get(n, []))
    if not re.search(r'muhaffefe|fark lâmı', its): continue
    EN['muhaffefe'] += 1
    a4 = re.search(r'\bA4 (.*)$', M.get(n, ''), re.M)
    if a4 and 'cevap lâmı' in a4.group(1):
        H.append("(2) %d:%d seg 'muhaffefe' / 'fark lâmı' — A4'te 'cevap lâmı' kaydı" % (S, n))

# ── (3) IKILEME_ALINTI_AYRIK ──
for n in range(A, B + 1):
    km = re.search(r'Kök ikilemesi \(ölçüm\) (.*?) \(okuma\)', M.get(n, ''))
    if not km: continue
    gor = {}
    for r_, q_ in re.findall(r'([\u0600-\u06FF]+) ×\d+ \(([^)]*)\)', km.group(1)):
        EN['ikileme'] += 1
        alin = tuple(re.findall(Q, q_))
        if alin in gor: H.append("(3) %d:%d kök %s ve %s ikilemesine eş alıntı %s" % (S, n, gor[alin], r_, ' / '.join(alin)))
        else: gor[alin] = r_
# ── (4) BASKIN_KELIME_BASINA ──
for n in range(A, B + 1):
    c = collections.Counter()
    for (a_, w_), t in MO.items():
        if a_ != n: continue
        ps = set(x[0] for x in re.findall(r'\|([123])(?:MS|FS|MP|FP|MD|FD|S|P|D)(?=\||$| )', t))
        for x in ps: c[x] += 1
    bm = re.search(r'baskın (\d)', OLC.get(n, ''))
    if not c or not bm: continue
    EN['baskin'] += 1
    top = c.most_common()
    es = [k for k, v in top if v == top[0][1]]
    if (len(es) > 1 or es[0] != bm.group(1)):
        a4 = re.search(r'\bA4 (.*)$', M.get(n, ''), re.M)
        if not (a4 and re.search(r'beraberlik|toplam farkı', a4.group(1))):
            H.append("(4) %d:%d kelime başına şahıs %s — ölçüm baskın %s, A4'te beraberlik / toplam farkı notu yok" % (S, n, ' · '.join('%s %d' % kv for kv in sorted(c.items())), bm.group(1)))

# ── (5) GONDERGE_CINS_NOT ──
for n in range(A, B + 1):
    a1 = re.search(r'◈A — A1 (.*?); aktör', M.get(n, ''), re.S)
    if not a1: continue
    for part in re.split(r'; (?=[\'k-m])', a1.group(1)):
        if not re.search(r'\b3M[SP]\b', part): continue
        for g in re.finditer(r'gönderge (?:%d:(\d+) )?(?:\'[^\']*\' )?(\d+)\. kelime' % S, part):
            ga = int(g.group(1)) if g.group(1) else n
            tag = MO.get((ga, int(g.group(2))), '')
            lm = re.search(r'ROOT:[^|]+\|LEM:([^|]+)', tag)
            if not lm: continue
            EN['gonderge'] += 1
            if lm.group(1).endswith('ة') and 'uyumsuz' not in part:
                H.append("(5) %d:%d gönderge %d:%d %s. kelime dişil lemma '%s' — 'uyumsuz' notu yok" % (S, n, S, ga, g.group(2), lm.group(1)))

H = list(dict.fromkeys(H))
print('denetlenen: ' + ', '.join('%s %d' % kv for kv in sorted(EN.items())))
for h in H: print('HATA ' + h)
print('bolum46_kurallar hata: %d' % len(H))
