# sûre 7 bölüm 19 kapanış denetimi araç kuralları (bekleyen_ariza_7_b52.txt 2. öğe) — salt okur:
#  (1) SOZ_BICIMLI_ACIK_UC_SOZ_ICI: A3 '(söz biçimli içerik, N. kelimeden)' ayet sonuna dek okunur; A1'de N. kelimeden sonraki konuşan / muhatap kaydı 'söz içi' taşır
#  (2) EDAT_EL_LISTE_EKSIK: es_edat.py tanımı dışındaki edat ('em', 'ev', 'bel', 'lâkin', 'hattâ', 'sümme', 'izen') bölüm seg notlarında iki ya da daha çok karşılıkla verildiyse 'bölüm içi eş edat' listesinde başlık olarak geçer
#  (3) ES_EDAT_EL_LISTE_ARAC_KAPSAM: 'bölüm içi eş edat' el listesinde iki ya da daha çok karşılıkla anılan araç tanımlı başlık es_edat.py <bölüm blokları> çıktısında bulunur ('hu' / 'hû' / 'hî' birleşik)
#  (4) KOK_GRUP_KOKSUZ_UYE: KÖK grubunda kök alanı boş üye ('(; …)') varken karar 'bir kök (X)' olamaz
#  (5) KARSIT_CIFT_NUMARA_BAS: aday 1039 karşıt çift numarası çok kelimeli alıntının baş kelimesini verir (edatla başlayan alıntıda numaralı kelime fiil olamaz)
# kullanım (/home/claude'dan): python3 sunum/bolum55_kurallar.py A B NN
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

# ── (1) SOZ_BICIMLI_ACIK_UC_SOZ_ICI ──
for n in range(A, B + 1):
    l = satir(n, '◈A')
    m = re.search(r'\(söz biçimli içerik, (\d+)\. kelimeden\)', l)
    if not m: continue
    N0 = int(m.group(1))
    a1 = l.split(' A1 ', 1)[1].split(' A2 ', 1)[0] if ' A1 ' in l else ''
    for e in ust_bol(a1):
        if not re.match(r'(konuşan|muhatap) [12]', e): continue
        EN['soz'] += 1
        k = re.search(r'— ([\d., ve]+)\. kelime\)', e)
        if not k: continue
        ns = [int(x) for x in re.findall(r'\d+', k.group(1))]
        if ns and min(ns) >= N0 and 'söz içi' not in e:
            H.append("(1) %d:%d A1 '%s' — söz biçimli içerik %d. kelimeden, 'söz içi' yok" % (S, n, e[:60], N0))

# ── (2) EDAT_EL_LISTE_EKSIK ── (araç tanımı dışı edat: seg notunda bölüm içinde iki ya da daha çok karşılık → el listede başlık)
P2 = ("'em'", "'ev'", "'bel'", "'lâkin'", "'hattâ'", "'sümme'", "'izen'")
EL2 = ' '.join(x for x in ITEMS if 'bölüm içi eş edat (' in x)
if EL2 and int(NN) in BOLUM:
    KS2 = collections.defaultdict(set)
    for k in sorted(BOLUM):
        if BOLUM[k] != BOLUM[int(NN)] or k > int(NN): continue
        f = _BK + 'b%02d/yap/seg.py' % k
        if not os.path.exists(f): continue
        for g in re.finditer(r"('[^'\"\[\]]+') ('[a-zâîû]+') karşılığı", open(f, encoding='utf-8').read()):
            if g.group(2) in P2: KS2[g.group(2)].add(g.group(1))
    for ed, ks in sorted(KS2.items()):
        EN['edat'] += 1
        if len(ks) >= 2 and ('%s (' % ed) not in EL2.split('bölüm içi eş edat (', 1)[1]:
            H.append("(2) %s bölüm seg notlarında %d karşılık (%s) — bölüm içi eş edat listesinde yok" % (ed, len(ks), ' / '.join(sorted(ks))))

# ── (3) ES_EDAT_EL_LISTE_ARAC_KAPSAM ──
import subprocess
EL = ' '.join(x for x in ITEMS if 'bölüm içi eş edat (' in x)
EL = EL.split('bölüm içi eş edat (', 1)[1].split('): ', 1)[-1] if EL else ''
BIR = {"'hû'": "'hu'", "'hî'": "'hu'", "'hi'": "'hu'", "'him'": "'hum'"}
if EL and int(NN) in BOLUM:
    bl = [str(k) for k in sorted(BOLUM) if BOLUM[k] == BOLUM[int(NN)] and k <= int(NN)]
    if not all(os.path.exists(_BK + 'b%02d/yap/veri.py' % int(k)) for k in bl): bl = []
    o = subprocess.run(['python3', '/home/claude/sunum/es_edat.py'] + bl, capture_output=True, text=True, cwd='/home/claude', stdin=subprocess.DEVNULL).stdout
    T = collections.defaultdict(str)
    if not bl: o = ''
    for g in re.finditer(r"(?:^|(?<=; ))('(?:[^']|'(?=[a-zâîûçğışöü]))+') \([A-Z]+\) — (.*?)(?=; '(?:[^']|'(?=[a-zâîûçğışöü]))+' \(|; ayrıştırılamayan|$)", o):  # sûre 8 blok 26: başlık yalnız madde başında (ROOT etiketli başlıktan sonraki başlığı yutmasın)
        T[BIR.get(g.group(1), g.group(1))] += ' ' + g.group(2)
    TT = bool(T)
    import ast as _a, edat_etiket as E
    _es = open('/home/claude/sunum/es_edat.py', encoding='utf-8').read()
    SEGK = {}
    TAN = set(E.EDLEM) | set(E.ZAMIR) | set(_a.literal_eval(re.search(r'^EK = (\(.*?\))', _es, re.M).group(1))) | set(BIR) | {"'hu'", "'hum'"}
    for e in ust_bol(EL):
        g = re.match(r"('(?:[^']|'(?=[a-zâîûçğışöü]))+') \((.*?)\) — çakışma değil", e)
        if not g: continue
        ed = BIR.get(g.group(1), g.group(1))
        if g.group(1) not in TAN: continue
        ks = g.group(2).split(' / ')
        if any(re.match(r'[A-Z]+\b', k) for k in ks): continue  # POS ayrımlı el kaydı ('RES', 'SUR: …') araç başlığıyla karşılaştırılmaz
        if not TT or T.get(ed) or len(ks) < 2: continue  # araç yalnız iki ya da daha çok geçişli başlıkları verir: başlık yokken iki karşılık olanaksız
        # sûre 8 blok 26: edat ayrı morph etiketleriyle birer geçiş yapınca (NEG 'mâ' / REL 'mâ') es_edat başlık vermez; karşılıklar bölüm seg kalemlerinde aranır
        if ed not in SEGK:
            SEGK[ed] = set()
            for k_ in bl:
                f_ = _BK + 'b%02d/yap/seg.py' % int(k_)
                if not os.path.exists(f_): continue
                for g_ in re.finditer(re.escape(g.group(1)) + r" \d+\. kelimede (?:('[^']+') ile|(karşılıksız)|([\wçğıöşüâîû]+ eki) ile)", open(f_, encoding='utf-8').read()):
                    SEGK[ed].add(g_.group(1) or g_.group(2) or g_.group(3))
        if SEGK[ed] and all(k.strip() in SEGK[ed] for k in ks): continue
        for k in ks:
            EN['el'] += 1
            ok = ('karşılıksız' in T[ed]) if k == 'karşılıksız' else ((k + ' ile') in T[ed])
            if not ok: H.append("(3) bölüm içi eş edat %s karşılığı %s — es_edat.py %s çıktısında yok" % (g.group(1), k, ' '.join(bl)))

# ── (4) KOK_GRUP_KOKSUZ_UYE ──
for x in ITEMS:
    for g in re.finditer(r"KÖK ('[^']+') ← (.*?): farklı lemma, bir kök \(([^)]*)\)", x):
        EN['kok'] += 1
        if re.search(r"\(; '", g.group(2)): H.append("(4) KÖK %s — köksüz üye var, karar 'bir kök (%s)'" % (g.group(1), g.group(3)))

# ── (5) KARSIT_CIFT_NUMARA_BAS ──
MW = {}
_bm = _BK + 'b%02d/morph%d.txt' % (int(NN), S)
if os.path.exists(_bm):
    for l in open(_bm, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) >= 3 and p[0].count(':') == 3:
            s_, a_, w_, _ = map(int, p[0].split(':'))
            MW.setdefault((a_, w_), set()).add(p[2])
EDB = ('lâ', 'mâ', 'lem', 'len', 'in', 'qad', 'leqad', 'el')
A1039 = ' '.join(x for x in ITEMS if x.startswith('aday 1039'))
for g in re.finditer(r"%d:(\d+) ayet içi karşıt çift ('(?:[^']|'(?=[a-zâîûçğışöü]))+') / ('(?:[^']|'(?=[a-zâîûçğışöü]))+') \((\d+)\. / (\d+)\. kelime" % S, A1039):
    a_ = int(g.group(1))
    for q, w in ((g.group(2), int(g.group(4))), (g.group(3), int(g.group(5)))):
        if ' ' not in q: continue
        EN['karsit'] += 1
        bas = re.sub(r'^(fe|ve)-', '', q.strip("'").split(' ')[0])
        if bas in EDB and 'V' in MW.get((a_, w), set()):
            H.append("(5) %d:%d aday 1039 %s → %d. kelime fiil; baş kelime edat ('%s')" % (S, a_, q, w, bas))

for h in H: print('HATA', h)
print('bolum55_kurallar hata: %d%s' % (len(H), (' (' + ', '.join('%s %d' % kv for kv in sorted(EN.items())) + ')') if EN else ''))  # blok 54: sayaç yokken boş ayraç basılmaz
