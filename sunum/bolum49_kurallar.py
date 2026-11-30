# sûre 7 bölüm 13 kapanış denetimi araç kuralları (bekleyen_ariza_7_b37.txt 2. öğe) — salt okur:
#  (1) MUNADA_FAIL: ◈A A1'de 'münâdâ' anılan kayıtta 'fail N. kelime' yazılmaz (münâdâ fiilin faili değildir; gizli zamir 'adsız; gönderge' ile)
#  (2) SOZ_SINIR_KAPANIS: A3 'söz içi i-j' aralığı ayetin son kelimesinde bitiyor ve ardından gelen ayet قول fiiliyle açılıyorsa A4'te 'söz kapanır (j. kelime' bulunur
#  (3) CAKISMA_UYE_KAYNAK: ARIZA 'karşılık çakışması' maddesinde "'T' ← 'X', …: bir lemma …" grubunun her üyesi sûrenin ARIZA meal maddelerinde "'T' 'X' karşılığı / açılımı (N. kelime" kaydıyla geçer (karar cümlesinden süzülen yapıntı üye yok)
#  (4) BOLUM_ICI_ES_EDAT_TAM: bölüm kapanış bloğunda (son ayetin A4'ü 'bölüm kapanışı'), bölümün bütün bloklarının es_edat çıktısında birden çok karşılığı olan ve kapanış bloğunda geçen her edat / zamir 'bölüm içi eş edat' listesinde anılır
#  (5) CIPA_SOZ_UYUM: cipa not_ alanındaki '— söz' etiketi, ARIZA söz / tırnak maddesinde 'söz yok' kaydı taşıyan ayetin notunda kullanılmaz
# kullanım (/home/claude'dan): python3 sunum/bolum49_kurallar.py A B NN
import re, sys, ast, os, glob, subprocess, collections
import sys as _sy; _sy.path.insert(0, '/home/claude/sunum'); from sure import BK as _BK, S
A, B, NN = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
Y = '/home/claude/yamalar/'
H = []
M, MEAL = {}, {}
exec(open(Y + 'metin_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read(), {'M': M, 'MEAL': MEAL})
EN = collections.Counter()
AR = open(Y + 'ariza_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read() if os.path.exists(Y + 'ariza_%d_%d_%d.txt' % (S, A, B)) else ''
HRF = "a-zçğıöşüâîûA-ZÇĞİÖŞÜÂÎÛ"
Q = r"'((?:[^']|'(?=[%s]))+)'" % HRF
def satir(n, bas):
    for l in M.get(n, '').split('\n'):
        if l.startswith(bas): return l
    return ''
def a_parca(n, k):
    l = satir(n, '◈A'); m = re.search(r'\b%s (.*?)(?:; A%d |$)' % (k, int(k[1]) + 1), l)
    return m.group(1) if m else ''
MOR = {}
_mf = '/home/claude/calisma/morph.txt'
if os.path.exists(_mf):
    for l in open(_mf, encoding='utf-8'):
        if not l.startswith('%d:' % S): continue
        p = l.rstrip('\n').split('\t')
        s_, a_, w_, g_ = p[0].split(':')
        MOR.setdefault((int(a_), int(w_)), []).append(p[3] if len(p) > 3 else '')

# ── (1) MUNADA_FAIL ──
for n in range(A, B + 1):
    a1 = a_parca(n, 'A1')
    for g in re.findall(r"[^;]*münâdâ[^;]*", a1):
        EN['munada'] += 1
        if re.search(r'fail \d+\. kelime', g): H.append("(1) %d:%d A1 münâdâ kaydında 'fail N. kelime': %s" % (S, n, g.strip()[:70]))

# ── (2) SOZ_SINIR_KAPANIS ──
for n in range(A, B + 1):
    son = max([w for (a_, w) in MOR if a_ == n] or [0])
    if not son: continue
    for i_, j_ in re.findall(r'\(söz içi, (\d+)-(\d+)\. kelime', a_parca(n, 'A3')):
        if int(j_) != son: continue
        bas1 = ' '.join(MOR.get((n + 1, 1), []))
        if 'ROOT:قول' not in bas1 or not re.search(r'(?:^|\|)V?\|?(?:PERF|IMPF|IMPV)', bas1): continue
        EN['soz_sinir'] += 1
        if not re.search(r'söz kapanır \(%s\. kelime' % j_, a_parca(n, 'A4')): H.append("(2) %d:%d söz içi %s-%s. kelime ayet sonunda bitiyor, %d:%d قول fiiliyle açılıyor — A4'te 'söz kapanır (%s. kelime' yok" % (S, n, i_, j_, S, n + 1, j_))

# ── (3) CAKISMA_UYE_KAYNAK ──
KAY = collections.defaultdict(set)
for f in glob.glob(Y + 'ariza_%d_*_*.txt' % S):
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r"(?:(?<=[\s(,;])|^)'([^',()]+)' " + Q + r" (?:karşılığı|açılımı) \(\d+\. kelime", t):
        KAY[m.group(1)].add(m.group(2))
ck = ' '.join(re.findall(r'"karşılık çakışması[^"]*"', AR))
for m in re.finditer(r"(?:^|; |: )'([^',()]+)' ← ((?:'(?:[^']|'(?=[%s']))+'(?:, )?)+): bir lemma" % HRF, ck):
    t_ = m.group(1)
    for x in re.findall(Q, m.group(2)):
        EN['uye'] += 1
        if x not in KAY.get(t_, set()): H.append("(3) çakışma '%s' ← üye '%s' sûrenin meal kayıtlarında '%s' karşılığı olarak geçmiyor (karar cümlesi yapıntısı)" % (t_, x, t_))

# ── (4) BOLUM_ICI_ES_EDAT_TAM ──
if 'bölüm kapanışı' in a_parca(B, 'A4'):
    plan = open(Y + 'blok_plani_%d.txt' % S, encoding='utf-8').read().split('■')
    bol = next((p for p in plan if re.search(r'\b\d+\. %d:%d-%d\b' % (S, A, B), p)), '')
    nns = ['%02d' % int(x) for x in re.findall(r'^\s*(\d+)\. %d:' % S, bol, re.M)]
    def es(nn):
        o = subprocess.run([sys.executable, '/home/claude/sunum/es_edat.py', nn], capture_output=True, text=True, cwd='/home/claude').stdout
        d = collections.defaultdict(set)
        for parca in o.split('; '):
            mm = re.match(Q + r" \(\w+\) — (.*)", parca.strip())
            if not mm: continue
            for k in re.findall(r"(?:^|, )('[^']+'|[a-zçğıöşü ]+?) (?:ile|\()", mm.group(2)):
                d[mm.group(1)].add(k.strip())
            if 'karşılıksız' in mm.group(2): d[mm.group(1)].add('karşılıksız')
        return d
    TOP = collections.defaultdict(set); BU = es(NN)
    for nn in nns:
        for k, v in es(nn).items(): TOP[k] |= v
    bie = AR.split('bölüm içi eş edat (bölüm 12 denetimi kuralı 3)', 1)[-1].split('"', 1)[0] if 'bölüm içi eş edat (bölüm 12 denetimi kuralı 3)' in AR else ''
    ALIAS = {'hu': ("'hu' (", "'hû' (", "'hî' (", "'hi' (")}
    for x in sorted(BU):
        if len(TOP[x]) < 2: continue
        EN['bolum_ici'] += 1
        if not any(a in bie for a in ALIAS.get(x, ("'%s' (" % x,))): H.append("(4) bölüm içi eş edat '%s' (%s) kapanış listesinde yok" % (x, ' / '.join(sorted(TOP[x]))))

# ── (5) CIPA_SOZ_UYUM ──
_cf = Y + 'cipa_%d_%d_%d.txt' % (S, A, B)
sz = next((x for x in re.findall(r'"söz / tırnak[^"]*"', AR)), '')
yok = set()
for seg in sz.split('; '):
    if 'söz yok' in seg:
        pre = seg.split('söz yok')[0]
        yok |= {int(a_) for a_ in re.findall(r'\b%d:(\d+)\b' % S, pre)}
        rm = re.search(r'%d:(\d+)-(\d+)' % S, pre)
        if rm: yok |= set(range(int(rm.group(1)), int(rm.group(2)) + 1))
if os.path.exists(_cf):
    for m in re.finditer(r"^\s*(\d+): dict\(.*?not_=\"(.*?)\"\)", open(_cf, encoding='utf-8').read(), re.M):
        a_ = int(m.group(1))
        if not A <= a_ <= B: continue
        EN['cipa'] += 1
        if re.search(r"' — söz\b", m.group(2)) and a_ in yok: H.append("(5) %d:%d cipa notu '— söz', ARIZA söz / tırnak maddesi 'söz yok'" % (S, a_))

H = list(dict.fromkeys(H))
print('denetlenen: ' + ', '.join('%s %d' % kv for kv in sorted(EN.items())))
for h in H: print('HATA ' + h)
print('bolum49_kurallar hata: %d' % len(H))
