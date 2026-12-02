# sûre 7 bölüm 18 kapanış denetimi araç kuralları (bekleyen_ariza_7_b50.txt 2. öğe) — salt okur:
#  (1) SAHIS_GECIS_BASKIN_ES: ◈A A4 'şahıs geçişi X → Y (ayetler arası)' uçları önceki ayetin ve bu ayetin ölçüm baskın şahsıyla eş ('—' uçlu kayıt bolum36'da)
#  (2) KARAR_KARSILIK_KAPSAM: bloğa dokunan es_lemma satırındaki her tırnaklı Türkçe karşılık, grubun meal karşılık farkı kararında tırnaklı geçer
#  (3) VE_FE_ETIKET_TAM: morph'ta و / ف öneki taşıyan her kelime ◇ edat okuma notunda kelime numarasıyla '(N.)' anılır
#  (4) NEG_EK_ADI_BOLUM_BIR: bölümün seg dosyalarında fiile kaynaşan olumsuzluk edatı (morph NEG) karşılığı bir adlandırma biçimiyle: "'-me-' / '-ma-' ile" ya da "olumsuzluk eki ile"
#  (5) R5_YAZIM_ES_MEDDE: R5 gerekçesinde 'S:b yazım eş' denen eş ayetin lemma penceresinde medde (ٓ) taşıyan kelimenin bu ayetteki karşılığı medde taşımıyorsa (ya da tersi) bulgu
# kullanım (/home/claude'dan): python3 sunum/bolum54_kurallar.py A B NN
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

# ── (1) SAHIS_GECIS_BASKIN_ES ──
def baskin_tum():
    out = {}
    for nb, (a_, b_) in PLAN.items():
        f = _BK + 'b%02d/olcum.txt' % nb
        if not os.path.exists(f): continue
        ls = [l for l in open(f, encoding='utf-8').read().split('\n\n') if l.strip()]
        for k, l in enumerate(ls):
            m = re.search(r'baskın (\S+?),', l)
            if m and a_ + k <= b_: out[a_ + k] = m.group(1)
    return out
BAS = baskin_tum()
for n in range(A, B + 1):
    l = satir(n, '◈A')
    m = re.search(r'şahıs geçişi (\S+) → (\S+) \(ayetler arası\)', l)
    if not m or '—' in (m.group(1), m.group(2)): continue
    EN['sahis'] += 1
    x, y = BAS.get(n - 1), BAS.get(n)
    if x and y and (m.group(1), m.group(2)) != (x, y): H.append("(1) %d:%d A4 'şahıs geçişi %s → %s' — ölçüm baskın %d:%d %s, %d:%d %s" % (S, n, m.group(1), m.group(2), S, n - 1, x, S, n, y))

# ── (2) KARAR_KARSILIK_KAPSAM ──
MI = next((x for x in ITEMS if x.startswith('meal (okuma')), '')
ESL = MI.split('eş lemmaya farklı karşılık', 1)[1].split('; emsal meal karşılık farkları', 1)[0] if 'eş lemmaya farklı karşılık' in MI else ''
ESL = ESL.split('): ', 1)[1] if '): ' in ESL else ''
KK = next((x for x in ITEMS if x.startswith('meal karşılık farkı kararları')), '')
for g in re.finditer(r"((?:'(?:[^']|'(?=[a-zâîûçğışöü']))+'(?: / )?)+) \(morph LEM eşit\): (.*?)(?=; '|$)", ESL):
    key, gov = g.group(1), g.group(2)
    if not re.search(r'\b%d:(%s):\d+' % (S, '|'.join(str(a) for a in range(A, B + 1))), gov): continue
    EN['karar'] += 1
    kars = re.findall(r"'([^']+)' \(\d+:\d+:\d+", gov)
    km = re.search(r'(?:^|; |: )' + re.escape(key) + r' — (.*?)(?=; \'|$)', KK)
    if not km: continue
    for k in kars:
        if "'%s'" % k not in km.group(1): H.append("(2) %s — es_lemma karşılığı '%s' karar parantezinde yok" % (key[:40], k))

# ── (3) VE_FE_ETIKET_TAM ──
MOR = collections.defaultdict(list)
_mp = _BK + 'b%s/morph%d.txt' % (NN, S)
if os.path.exists(_mp):
    for l in open(_mp, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) < 4: continue
        s_, a_, w_, _ = map(int, p[0].split(':'))
        MOR[(a_, w_)].append((p[1], p[2], p[3]))
for (a_, w_), segs in sorted(MOR.items()):
    if not A <= a_ <= B: continue
    if not any('PREF' in f and re.search(r'LEM:(و|ف)(\||$)', f) for (_, _, f) in segs): continue
    EN['vefe'] += 1
    d = M.get(a_, '').split('\n')[0]
    if not re.search(r'\(%d\.\)' % w_, d): H.append("(3) %d:%d %d. kelime و / ف önekli — ◇ edat notunda '(%d.)' yok" % (S, a_, w_, w_))

# ── (4) NEG_EK_ADI_BOLUM_BIR ──
nb_ = int(NN)
if nb_ in BOLUM:
    bl = [k for k in sorted(BOLUM) if BOLUM[k] == BOLUM[nb_] and k <= nb_]
    bic = collections.defaultdict(list)
    for k in bl:
        f = _BK + 'b%02d/yap/seg.py' % k
        if not os.path.exists(f): continue
        for m in re.finditer(r"\"'(lâ|lem|mâ|in|len)' (\d+)\. kelimede (.*?) ile \('([^']+)' içinde", open(f, encoding='utf-8').read()):
            EN['neg'] += 1
            t = 'tire' if re.match(r"'-m[ae]-'$", m.group(3)) else ('ad' if m.group(3) == 'olumsuzluk eki' else None)
            if t: bic[t].append('b%02d %s' % (k, m.group(1)))
    if len(bic) > 1: H.append("(4) bölüm içinde olumsuzluk karşılığı iki adlandırma biçiminde: '-me-' / '-ma-' (%s) / 'olumsuzluk eki' (%s)" % (', '.join(bic['tire'][:3]), ', '.join(bic['ad'][:3])))

# ── (5) R5_YAZIM_ES_MEDDE ──
TAM = collections.defaultdict(list)  # (s, a) → [(metin, lemma demeti)]
_tm = '/home/claude/calisma/morph.txt'
def _kel():
    W = collections.OrderedDict()
    for l in open(_tm, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) < 4 or p[0].count(':') != 3: continue
        s_, a_, w_, _ = map(int, p[0].split(':'))
        e = W.setdefault((s_, a_, w_), ['', []])
        e[0] += p[1]
        m = re.search(r'LEM:([^|]+)', p[3])
        if m and 'PREF' not in p[3] and 'SUFF' not in p[3]: e[1].append(ud.normalize('NFC', m.group(1)))
    for (s_, a_, w_), (t, L) in W.items(): TAM[(s_, a_)].append((t, tuple(L)))
R5I = ' '.join(x for x in ITEMS if x.startswith('araç tanımı farkları (R5'))
for m in re.finditer(r"biçim farkı \(dizi %d (\d+) (\d+) (\d+)\): ([^)]*?)(?=;? öneksiz|\)|$)" % S, R5I):
    a_, i_, j_ = int(m.group(1)), int(m.group(2)), int(m.group(3))
    for es in re.findall(r'(\d+):(\d+) yazım eş', m.group(4)):
        if not TAM: _kel()
        EN['medde'] += 1
        bu = TAM[(S, a_)][i_ - 1:j_]
        eb = TAM[(int(es[0]), int(es[1]))]
        L_ = [x[1] for x in bu]
        for k in range(0, len(eb) - len(bu) + 1):
            if [x[1] for x in eb[k:k + len(bu)]] != L_: continue
            for (tb, _), (te, _) in zip(bu, eb[k:k + len(bu)]):
                if ('ٓ' in tb) != ('ٓ' in te):
                    H.append("(5) %d:%d R5 'dizi %d %d %d %d' gerekçesi '%s:%s yazım eş' — medde farkı ('%s' / '%s')" % (S, a_, S, a_, i_, j_, es[0], es[1], tb, te)); break
            break

for h in H: print('HATA', h)
print('bolum54_kurallar hata: %d (%s)' % (len(H), ', '.join('%s %d' % kv for kv in sorted(EN.items()))))
