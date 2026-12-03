# sûre 7 bölüm 17 kapanış denetimi araç kuralları (bekleyen_ariza_7_b48.txt 2. öğe) — salt okur:
#  (1) TETIK_SINIF_SATIR: ◇ '◈K' satırında B sınıfı (B1-B4), '◈B' satırında K sınıfı (K1-K2) kodu bulunmaz
#  (2) FIIL_UYUMU_FAILSIZ: A1'de 'fiil uyumu' etiketli grup 'fail N. kelime' taşır; 'fail N. kelime değil' biçimi bulgu
#  (3) ADAY1039_AYET_ICI: ARIZA aday 1039 maddesinde 'S:a ayet içi karşıt çift' anılan ayetin ◇ karşıt çift alanı 'ayet içi: yok' demez (ve tersi)
#  (4) ONCEKI_KARAR_BLOK: karşılık çakışması maddesinde 'önceki karar (blok N: …)' anan grubun anahtarı N bloğunun ARIZA dosyasında geçer
#  (5) ES_EDAT_MEAL_VAR: 'bölüm içi eş edat' listesindeki tırnaklı Türkçe karşılık (ek biçimi '-…' dışı) bu blokla önceki iki bloğun meal metninde bayt eş geçer
# kullanım (/home/claude'dan): python3 sunum/bolum53_kurallar.py A B NN
import re, sys, os, ast, collections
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

# ── (1) TETIK_SINIF_SATIR ──
for n in range(A, B + 1):
    k, b = satir(n, '◈K'), satir(n, '◈B')
    if k: EN['tetik'] += 1
    for c in re.findall(r'\bB[1-4]\b', k): H.append("(1) %d:%d ◈K satırında %s kodu — ◈B satırına yazılır" % (S, n, c))
    for c in re.findall(r'\bK[12]\b', b): H.append("(1) %d:%d ◈B satırında %s kodu — ◈K satırına yazılır" % (S, n, c))

# A1 grupları (parantez derinliği 0'da '; ' ile bölünür)
def gruplar(a1):
    out, d, cur = [], 0, ''
    for i, c in enumerate(a1):
        if c == '(': d += 1
        elif c == ')': d -= 1
        if d == 0 and a1.startswith('; ', i): out.append(cur.strip()); cur = ''; continue
        cur += c
    out.append(cur.strip())
    return [g for g in out if g]
for n in range(A, B + 1):
    a1 = satir(n, '◈A').split(' A1 ', 1)[-1].split('; A2 ', 1)[0]
    for g in gruplar(a1):
        if ' (' not in g: continue
        bas, ic = g.split(' (', 1)
        # ── (2) FIIL_UYUMU_FAILSIZ ──
        if 'fiil uyumu' in ic:
            EN['fiil_uyumu'] += 1
            if not re.search(r'fail \d+\. kelime(?! değil)', ic): H.append("(2) %d:%d A1 '%s' — 'fiil uyumu' etiketi, 'fail N. kelime' yok ya da 'değil' ile" % (S, n, bas[:40]))

# ── (3) ADAY1039_AYET_ICI ──
AD = ' '.join(m for m in ITEMS if m.startswith('aday 1039'))
for n in range(A, B + 1):
    d = M.get(n, '').split('\n')[0]
    km = re.search(r'Karşıt çift \(aday 1039[^)]*\): ayet içi: ([^—]*?) —', d)
    if not km or not AD: continue
    EN['aday1039'] += 1
    ari = bool(re.search(r'%d:%d ayet içi karşıt çift \'' % (S, n), AD))
    ois = km.group(1).strip() != 'yok'
    if ari != ois: H.append("(3) %d:%d aday 1039 ayet içi karşıt çift — ARIZA %s / ◇ '%s'" % (S, n, 'var' if ari else 'yok', km.group(1).strip()))

# ── (4) ONCEKI_KARAR_BLOK ──
PLAN = {}
_pp = Y + 'blok_plani_%d.txt' % S
if os.path.exists(_pp):
    for l in open(_pp, encoding='utf-8'):
        m = re.match(r'\s*(\d+)\. %d:(\d+)-(\d+)' % S, l)
        if m: PLAN[int(m.group(1))] = (int(m.group(2)), int(m.group(3)))
CI = ' '.join(m for m in ITEMS if m.startswith('karşılık çakışması'))
bas_ = list(re.finditer(r"(?:KÖK )?'[^']+' ←", CI))
for i, h in enumerate(bas_):
    seg = CI[h.end(): bas_[i + 1].start() if i + 1 < len(bas_) else len(CI)]
    for m in re.finditer(r'önceki karar \(blok (\d+)', seg):
        nb = int(m.group(1))
        EN['onceki'] += 1
        if nb not in PLAN: H.append("(4) %s — önceki karar blok %d planda yok" % (h.group(0)[:-2], nb)); continue
        a_, b_ = PLAN[nb]
        eski = ' '.join(x for x in items(Y + 'ariza_%d_%d_%d.txt' % (S, a_, b_)) if x.startswith('karşılık çakışması'))
        if h.group(0) not in eski: H.append("(4) %s — 'önceki karar (blok %d)' anılmış, blok %d ARIZA'sında bu grup yok" % (h.group(0)[:-2], nb, nb))

# ── (5) ES_EDAT_MEAL_VAR ──
MEALT = ''
# sûre 8 blok 13 (bölüm 53 kuralı 5 genişletmesi): pencere bloğun planlı bölümündeki önceki bloklar — dört bloklu bölümde (3) bölüm listesi ile (5) üç blok penceresi çelişiyordu; bölüm bilgisi yoksa eski üç blok penceresi
_BOLB = []
if os.path.exists(_pp):
    _cur = []
    for l in open(_pp, encoding='utf-8'):
        if l.startswith('■'): _cur = []; _BOLB.append(_cur); continue
        m = re.match(r'\s*(\d+)\. %d:' % S, l)
        if m and _BOLB: _cur.append(int(m.group(1)))
_PEN = next(([x for x in g if x <= int(NN)] for g in _BOLB if int(NN) in g), None)
for nb in (sorted(set(_PEN) | {int(NN) - 2, int(NN) - 1, int(NN)}) if _PEN else (int(NN) - 2, int(NN) - 1, int(NN))):
    if nb not in PLAN: continue
    a_, b_ = PLAN[nb]
    f = Y + 'metin_%d_%d_%d.txt' % (S, a_, b_)
    if os.path.exists(f):
        _g = {'M': {}, 'MEAL': {}}
        exec(open(f, encoding='utf-8').read(), _g)
        for _k, _v in _g.items():
            if re.match(r'MEAL\d*$', _k) and isinstance(_v, dict): MEALT += ' '.join(str(x) for x in _v.values()) + ' '
EI = ' '.join(m for m in ITEMS if 'bölüm içi eş edat (bölüm 12' in m)
if MEALT.strip() and EI:
    es = EI.split('bölüm içi eş edat (bölüm 12', 1)[1].split('): ', 1)[-1]
    for m in re.finditer(r"(?:^|; )'((?:[^']|'(?=[a-zâîûçğışöü]))+)' \(([^()]*)\) — ", es):
        for q in re.findall(r"'([^'/]+)'", m.group(2)):
            if q.startswith('-'): continue
            EN['es_meal'] += 1
            if q not in MEALT: H.append("(5) bölüm içi eş edat '%s' karşılığı '%s' — bu blok ve önceki iki bloğun mealinde yok" % (m.group(1), q))

H = list(dict.fromkeys(H))
print('denetlenen: ' + ', '.join('%s %d' % kv for kv in sorted(EN.items())))
for h in H: print('HATA ' + h)
print('bolum53_kurallar hata: %d' % len(H))
