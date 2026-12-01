# sûre 7 bölüm 14 kapanış denetimi araç kuralları (bekleyen_ariza_7_b40.txt 2. öğe) — salt okur:
#  (1) TAFDIL_TAMLAMA_BIR: seg maddesinde LEM خَيْر karşılığı 'en — üstünlük' notluysa tamlama türü (iyelik eki / sıfat tamlaması) sûrenin önceki bloklarındaki eş maddelerle bir olur; ayrılırsa bulgu
#  (2) HAREKESIZ_DIZI_KAPSAM: bag kaydındaki 'dizi S a p q' aralığı harekesiz 'say S:a i-j' aralığını aşıyorsa, aşan yöndeki bir kelimelik uzatma ('say S:a i-(j+1)' / '(i-1)-j') say2'de koşulmuş olur
#  (3) D1_ZAMIR_SAYI: ◈D D1 dizisindeki 'zamir' sayısı, ayette SUFF taşımayan N|PRON parçalı kelime sayısına eşit olur (SUFF zamir 'zamir' üretmez)
#  (4) NESNESIZ_GEREKCE_REL: ARIZA'da "nesnesiz kullanımda 'X'" gerekçesi varken bloğun seg maddelerinde 'X' karşılığı verilen fiilin ardındaki kelime morph REL ise bulgu
#  (5) EMSAL_SOZLUK_SURE_ES: emsal .md meal metninde eş-biçim sözlüğünün sûre dışı biçimi ('tevbe', 'ilim') geçerken sûre meallerinde sûre biçimi ('tövbe', 'bilgi') kullanılıyorsa bulgu
# kullanım (/home/claude'dan): python3 sunum/bolum50_kurallar.py A B NN
import re, sys, os, glob, collections
import sys as _sy; _sy.path.insert(0, '/home/claude/sunum'); from sure import BK as _BK, S
A, B, NN = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
Y = '/home/claude/yamalar/'
H = []
EN = collections.Counter()
M, MEAL = {}, {}
exec(open(Y + 'metin_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read(), {'M': M, 'MEAL': MEAL})
AR = open(Y + 'ariza_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read() if os.path.exists(Y + 'ariza_%d_%d_%d.txt' % (S, A, B)) else ''
MOR = {}
for l in open('/home/claude/calisma/morph.txt', encoding='utf-8'):
    if not l.startswith('%d:' % S): continue
    p = l.rstrip('\n').split('\t')
    s_, a_, w_, g_ = p[0].split(':')
    MOR.setdefault((int(a_), int(w_)), []).append(p[2] + '|' + (p[3] if len(p) > 3 else ''))
def satir(n, bas):
    for l in M.get(n, '').split('\n'):
        if l.startswith(bas): return l
    return ''
def bloklar():
    out = []
    for d in glob.glob(_BK + 'b[0-9][0-9]'):
        p = d + '/yap/seg.py'
        if not os.path.exists(p): continue
        ns = {}
        try: exec(open(p, encoding='utf-8').read(), ns)
        except Exception: continue
        out.append((int(d[-2:]), ns.get('SEG', {})))
    return sorted(out)

# ── (1) TAFDIL_TAMLAMA_BIR ──
def tur(it):
    if 'sıfat tamlaması' in it: return 'sıfat'
    if 'iyelik eki' in it: return 'iyelik'
    return None
ONCE, BU = set(), []
for nn_, SEG in bloklar():
    for a_, kes_ in SEG.items():
        for tr, ar, its in kes_:
            for it in its:
                m = re.match(r"'[^']+' 'xayr' karşılığı \((\d+)\. kelime;[^)]*'en' — üstünlük", it)
                if not m: continue
                t = tur(it)
                if t is None: continue
                if A <= a_ <= B and nn_ == int(NN): BU.append((a_, int(m.group(1)), t)); EN['tafdil'] += 1
                elif a_ < A: ONCE.add(t)
for a_, w_, t in BU:
    if ONCE and t not in ONCE: H.append("(1) %d:%d %d. kelime 'xayr' üstünlük tamlaması '%s' / sûrenin önceki bloklarında %s" % (S, a_, w_, t, ', '.join(sorted(ONCE))))

# ── (2) HAREKESIZ_DIZI_KAPSAM ──
S2 = _BK + 'b%s/say2.txt' % NN
KEYS = set(re.findall(r'^### (.+?)\s*$', open(S2, encoding='utf-8').read(), re.M)) if os.path.exists(S2) else set()
_bf = Y + 'bag_%d_%d_%d.txt' % (S, A, B)
if os.path.exists(_bf):
    for l in open(_bf, encoding='utf-8'):
        ms = re.search(r"'say %d:(\d+) (\d+)-(\d+)'" % S, l); md = re.search(r"\(dizi %d (\d+) (\d+) (\d+)\)" % S, l)
        if not (ms and md) or ms.group(1) != md.group(1): continue
        EN['bag'] += 1
        a_, i, j = int(ms.group(1)), int(ms.group(2)), int(ms.group(3)); p_, q_ = int(md.group(2)), int(md.group(3))
        ist = []
        if q_ > j: ist.append('say %d:%d %d-%d' % (S, a_, i, j + 1))
        if p_ < i: ist.append('say %d:%d %d-%d' % (S, a_, i - 1, j))
        for k in ist:
            if k not in KEYS: H.append("(2) %d:%d bag harekesiz %d-%d / dizi %d-%d — '%s' say2'de koşulmamış" % (S, a_, i, j, p_, q_, k))

# ── (3) D1_ZAMIR_SAYI ──
for n in range(A, B + 1):
    d = satir(n, '◈D'); m = re.search(r'D1 (.*?); D2 ', d)
    if not m: continue
    EN['d1'] += 1
    z = len(re.findall(r'(?<![\w\'])zamir(?![\w])', m.group(1)))
    k = sum(1 for (a_, w_), fs in MOR.items() if a_ == n and any(re.search(r'(?:^|\|)PRON(?:\||$)', f) and 'SUFF' not in f and f.startswith('N|') for f in fs))
    if z != k: H.append("(3) %d:%d D1 'zamir' %d / morph SUFF'siz N|PRON kelime %d" % (S, n, z, k))

# ── (4) NESNESIZ_GEREKCE_REL ──
SEGB = dict(bloklar()).get(int(NN), {})
for x in set(re.findall(r"nesnesiz kullanımda '([^']+)'", AR)):
    for a_, kes_ in SEGB.items():
        if not A <= a_ <= B: continue
        for tr, ar, its in kes_:
            for it in its:
                m = re.match(r"'%s' '[^']+' (?:karşılığı|açılımı) \((\d+)\. kelime" % re.escape(x), it)
                if not m: continue
                EN['nesnesiz'] += 1
                w_ = int(m.group(1))
                if any(re.search(r'(?:^|\|)REL(?:\||$)', f) for f in MOR.get((a_, w_ + 1), [])):
                    H.append("(4) %d:%d %d. kelime '%s' — gerekçe 'nesnesiz', ardındaki %d. kelime morph REL" % (S, a_, w_, x, w_ + 1))

# ── (5) EMSAL_SOZLUK_SURE_ES ──
SOZ = (('tevbe', 'tövbe'), ('ilmi', 'bilgi'), ('ilim', 'bilgi'))
_em = glob.glob(_BK + 'b%s/emsal_%d_%d_%d.md' % (NN, S, A, B))
if _em:
    em = open(_em[0], encoding='utf-8').read()
    emm = ' '.join(l for l in em.split('\n') if l and not l.startswith('**') and not l.startswith('## '))
    sm = ' '.join(open(f, encoding='utf-8').read() for f in glob.glob(Y + 'metin_%d_*.txt' % S))
    for a, b in SOZ:
        EN['sozluk'] += 1
        if re.search(r'(?<![a-zçğıöşüâîû])' + a, emm.lower()) and re.search(r'(?<![a-zçğıöşüâîû])' + b, sm.lower()):
            H.append("(5) emsal meal biçimi '%s' / sûre meallerinde '%s'" % (a, b))

H = list(dict.fromkeys(H))
print('denetlenen: ' + ', '.join('%s %d' % kv for kv in sorted(EN.items())))
for h in H: print('HATA ' + h)
print('bolum50_kurallar hata: %d' % len(H))
