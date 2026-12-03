# sûre 8 bölüm 5 kapanış denetimi araç kuralları (bekleyen_ariza_8_b13.txt 2. öğe) — salt okur:
#  (1) ALINTI_KELIME_SINIRI: metin dosyasında "'X' (N.) kelimesindeki", "'X' (N.)" ve "'X' (N. kelime)" bağlamlarındaki alıntı, N. kelimeden sonra gelen harf-i tarifli (ٱل) kelimeyi 'l / 'n- gibi bitişik yazımla kapsamaz
#  (2) KARSIT_CIFT_ARIZA_ME: ARIZA 'aday 1039' maddesinde ayet içi çift listelenen ayetin ◇ alanı 'ayet içi: yok' demez; ayetler arası çift listelenmişse anılan ayetlerin ◇ alanları 'ayetler arası: yok' ile hepsi boş olamaz
#  (3) MUHATAP_GECIS_KAYDI: ardışık ayetlerin A1 alanlarında 'muhatap' etiketleri varsa ve kümeleri farklıysa ardıl ayetin A4'ünde 'muhatap geçişi' bulunur
#  (4) ES_EDAT_BOLUM_KUME: seg kalemindeki "'X' N. kelimede 'Y' ile" karşılığı, ARIZA bölüm içi eş edat listesinde 'X' başlığı varsa o başlığın parantezinde bayt eş bulunur
#  (5) A1_KAYIT_YINELEME: A1 alanı üst düzey '; ' ile bölündüğünde bayt eş iki kayıt bulunmaz
# kullanım (/home/claude'dan): python3 sunum/bolum61_kurallar.py A B NN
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
            MW[(a_, w_)].append((p[1], p[3]))
WAR = {}
for (a_, w_), v in MW.items(): WAR[(a_, w_)] = ''.join(x[0] for x in v)
_yap = _BK + 'b%02d/yap/' % int(NN)
SEG = {}
if os.path.exists(_yap + 'seg.py'):
    _g = {}; exec(open(_yap + 'seg.py', encoding='utf-8').read(), _g); SEG = _g['SEG']
Q = r"'((?:[^']|'(?=[a-zâîûçğışöü]))+)'"
def a1(n):
    l = satir(n, '◈A'); return l.split(' A1 ', 1)[1].split('; A2 ')[0] if ' A1 ' in l else ''
def a4(n):
    l = satir(n, '◈A'); return l.split(' A4 ', 1)[1] if ' A4 ' in l else ''
def ham(w): return re.sub(r'[ً-ْٰۖ-ۭـ]', '', w)

# ── (1) ALINTI_KELIME_SINIRI ──
for n in range(A, B + 1):
    for m in re.finditer(r"(?<![\w'])'((?:[^'—;.()]|'(?=[a-zâîûçğışöü]))+)' \((\d+)\.(?: kelime)?\)", M.get(n, '')):
        x, w = m.group(1), int(m.group(2))
        sonra = ham(WAR.get((n, w + 1), ''))
        if not sonra: continue
        EN['alinti'] += 1
        if sonra.startswith(('ٱل', 'ال')) and re.search(r"[a-zâîû]'(?:l|[a-zçş]-)", x) and not re.search(r"^(?:(?:ve|fe|li|bi)'|')?l[a-zâîû-]", x) or re.search(r"[a-zâîû]'(?:l|[a-zçş]-)", x[2:]):
            H.append("(1) %d:%d '%s' (%d.) — alıntı %d. kelimeyi (harf-i tarifli) kapsıyor" % (S, n, x, w, w + 1))

# ── (2) KARSIT_CIFT_ARIZA_ME ──
AD = ' '.join(m for m in ITEMS if m.startswith('aday 1039'))
if AD:
    ic = AD.split('ayet içi karşıt çift', 1)[1].split('ayetler arası', 1)[0] if 'ayet içi karşıt çift' in AD else ''
    ar = AD.split('ayetler arası karşıt çift', 1)[1].split('; eşleme', 1)[0] if 'ayetler arası karşıt çift' in AD else ''
    for n in range(A, B + 1):
        k = re.search(r'Karşıt çift \(aday 1039, okuma\): ayet içi: (.*?) — ayetler arası: (.*?)\.(?:\s|$)', M.get(n, ''))
        if not k: continue
        EN['karsit'] += 1
        if re.search(r'%d:%d ' % (S, n), ic) and k.group(1).strip() == 'yok':
            H.append("(2) %d:%d ARIZA aday 1039 ayet içi çift listeliyor — ◇ 'ayet içi: yok'" % (S, n))
    an = sorted(set(int(x) for x in re.findall(r'%d:(\d+) ' % S, ar)))
    an = [x for x in an if A <= x <= B]
    if an:
        ok = False
        for n in an:
            k = re.search(r'ayetler arası: (.*?)\.(?:\s|$)', M.get(n, ''))
            if k and k.group(1).strip() != 'yok': ok = True
        EN['karsit'] += 1
        if not ok: H.append("(2) ARIZA aday 1039 ayetler arası çift (%s) — ◇ ayetler arası alanları 'yok'" % ', '.join('%d:%d' % (S, x) for x in an))

# ── (3) MUHATAP_GECIS_KAYDI ──
def onceki_a1(n):
    if n - 1 >= A: return a1(n - 1)
    for nb, (a_, b_) in PLAN.items():
        if a_ <= n - 1 <= b_:
            f = Y + 'metin_%d_%d_%d.txt' % (S, a_, b_)
            if os.path.exists(f):
                g = {'M': {}, 'MEAL': {}}; exec(open(f, encoding='utf-8').read(), g)
                for l in g['M'].get(n - 1, '').split('\n'):
                    if l.startswith('◈A') and ' A1 ' in l: return l.split(' A1 ', 1)[1].split('; A2 ')[0]
    return ''
for n in range(A, B + 1):
    k0 = set(re.findall(r'muhatap (\d[MF][SP])', onceki_a1(n))); k1 = set(re.findall(r'muhatap (\d[MF][SP])', a1(n)))
    if not k0 or not k1: continue
    EN['muhatap'] += 1
    if k0 != k1 and 'muhatap geçişi' not in a4(n):
        H.append("(3) %d:%d A1 muhatap %s → %s — A4'te 'muhatap geçişi' yok" % (S, n, '/'.join(sorted(k0)), '/'.join(sorted(k1))))

# ── (4) ES_EDAT_BOLUM_KUME ──
EI = ' '.join(m for m in ITEMS if 'bölüm içi eş edat (bölüm 12' in m)
LIS = {}
if EI:
    es = EI.split('bölüm içi eş edat (bölüm 12', 1)[1].split('): ', 1)[-1]
    for m in re.finditer(r"(?:^|; )" + Q + r" \(([^()]*)\) — ", es):
        LIS[m.group(1)] = set(re.findall(r"'([^'/]+)'", m.group(2)))
for n, L_ in SEG.items():
    if not A <= n <= B: continue
    for _, _, its in L_:
        for it in its:
            m = re.match(Q + r" \d+\. kelimede '([^']+)' ile", it)
            if not m or m.group(1) not in LIS: continue
            EN['edat'] += 1
            if m.group(2) not in LIS[m.group(1)]:
                H.append("(4) %d:%d '%s' karşılığı '%s' — bölüm içi eş edat listesinde bayt eş yok" % (S, n, m.group(1), m.group(2)))

# ── (5) A1_KAYIT_YINELEME ──
for n in range(A, B + 1):
    ks = [k.strip() for k in ust_bol(a1(n)) if k.strip()]
    EN['a1'] += len(ks)
    for k, c in collections.Counter(ks).items():
        if c > 1: H.append("(5) %d:%d A1 kaydı yinelenmiş: '%s'" % (S, n, k[:60]))

for h in H: print('HATA', h)
print('bolum61_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))
