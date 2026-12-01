# sûre 7 bölüm 16 kapanış denetimi araç kuralları (bekleyen_ariza_7_b45.txt 2. öğe) — salt okur:
#  (1) KIP_MORPH_ES: ARIZA kip notunda bir ayetin IMPF kip etiketleri (IND / SUBJ / JUS) sırasıyla morph MOOD alanıyla eş (sayılar eşitse sırayla)
#  (2) LEM_HAM_BICIM: seg maddesinde '(morph LEM ham biçim)' notu "LEM 'x'" adının hemen ardında durur; adsız not bulgu
#  (3) JOKER_LEMMA: bag kaydındaki lemma dizisi adında '_' konan öğenin morph kelimesi lemmalı (önek lemması dahil) ise bulgu — R5 tanımı 'yalnız lemmasız öğede'
#  (4) A1_EK_AYRIMI: ◇ A1 kesiminde 'eki' / 'zamir' başlıksız şahıs grubunda fiilsiz, şahıs ekli (PRON|SUFF) kelime anılırsa bulgu
#  (5) ZAMIR_YUZEY: seg "'hum' / 'him' N. kelimede" adı kelimenin 3MP ekinin harekesiyle eş (هِم → 'him', هُم → 'hum')
# kullanım (/home/claude'dan): python3 sunum/bolum52_kurallar.py A B NN
import re, sys, os, ast, collections, importlib.util
import sys as _sy; _sy.path.insert(0, '/home/claude/sunum'); from sure import BK as _BK, S
A, B, NN = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
Y = '/home/claude/yamalar/'
H = []
EN = collections.Counter()
M, MEAL = {}, {}
_mf = Y + 'metin_%d_%d_%d.txt' % (S, A, B)
if os.path.exists(_mf): exec(open(_mf, encoding='utf-8').read(), {'M': M, 'MEAL': MEAL})
_af = Y + 'ariza_%d_%d_%d.txt' % (S, A, B)
ITEMS = [m for v in ast.literal_eval('{' + open(_af, encoding='utf-8').read() + '}').values() for m in v] if os.path.exists(_af) else []
MOR = collections.defaultdict(list)  # (a, w) → [(arapça, pos, öznitelik)]
_mp = _BK + 'b%s/morph%d.txt' % (NN, S)
if os.path.exists(_mp):
    for l in open(_mp, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) < 4: continue
        s_, a_, w_, _ = map(int, p[0].split(':'))
        MOR[(a_, w_)].append((p[1], p[2], p[3]))
MK = {}
_vp = _BK + 'b%s/yap/veri.py' % NN
if os.path.exists(_vp):
    _ns = {}; exec(open(_vp, encoding='utf-8').read(), _ns); MK = _ns.get('MK', {})

# ── (1) KIP_MORPH_ES ──
MI = ' '.join(m for m in ITEMS if m.startswith('meal (okuma'))
if 'kip notu (' in MI:
    kn = MI.split('kip notu (', 1)[1]
    kn = kn.split('): ', 1)[1] if '): ' in kn else kn
    kn = re.split(r'; kip sapma|; meal karar', kn)[0]
    par = re.split(r'(?:^|; | — )(%d:\d+) (?=\')' % S, kn)
    yaz = collections.defaultdict(list)
    for i in range(1, len(par) - 1, 2):
        a_ = int(par[i].split(':')[1])
        yaz[a_] += re.findall(r" IMPF (IND|SUBJ|JUS)\b", par[i + 1])
    for a_ in range(A, B + 1):
        mo = [re.search(r'MOOD:(\w+)', f).group(1) for (aa, w), L in sorted(MOR.items()) if aa == a_ for (_, pos, f) in L if pos == 'V' and 'IMPF' in f and 'MOOD:' in f]
        if not yaz.get(a_) or len(yaz[a_]) != len(mo): continue
        EN['kip'] += 1
        for k, (x, y) in enumerate(zip(yaz[a_], mo)):
            if x != y: H.append("(1) %d:%d kip notu IMPF %d. sırada %s — morph MOOD:%s" % (S, a_, k + 1, x, y))

# ── (2) LEM_HAM_BICIM ──
for a_, L in MK.items():
    for tr, q, its in L:
        for it in its:
            for m in re.finditer(r'\(morph LEM ham biçim', it):
                EN['ham'] += 1
                if not re.search(r"LEM '(?:[^']|'(?=[a-zâîûçğışöü']))+' $", it[:m.start()]):
                    H.append("(2) %d:%d seg maddesi '%s' — '(morph LEM ham biçim)' LEM adsız" % (S, a_, it[:40]))

# ── (3) JOKER_LEMMA ──
_bf = Y + 'bag_%d_%d_%d.txt' % (S, A, B)
if os.path.exists(_bf):
    for b_ in ast.literal_eval('[' + open(_bf, encoding='utf-8').read() + ']'):
        for m in re.finditer(r"lemma dizisi '(.+?)' \(dizi %d (\d+) (\d+) (\d+)\)" % S, b_.get('kural', '')):
            ad, a_, i_, j_ = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))
            ts = ad.split(' ')
            if len(ts) != j_ - i_ + 1: continue
            for k, t in enumerate(ts):
                if t != '_': continue
                EN['joker'] += 1
                lem = [f for (_, pos, f) in MOR.get((a_, i_ + k), []) if 'LEM:' in f]
                if lem: H.append("(3) %d:%d %d. kelime joker '_' — morph lemmalı (%s)" % (S, a_, i_ + k, re.search(r'LEM:([^|]+)', lem[0]).group(1)))

# ── (4) A1_EK_AYRIMI ──
def _bol(s):
    out, d, cur = [], 0, ''
    for i, c in enumerate(s):
        if c == '(': d += 1
        elif c == ')': d -= 1
        if d == 0 and s.startswith('; ', i): out.append(cur); cur = ''; continue
        if d == 0 and cur == '' and c == ' ': continue
        cur += c
    out.append(cur)
    return out
for n in range(A, B + 1):
    a1 = ''
    for l in M.get(n, '').split('\n'):
        mm = re.search(r'A1 (.*?)(?:; A2 |$)', l)
        if mm and not a1: a1 = mm.group(1)
    for g in _bol(a1):
        if '(' not in g: continue
        bas, ic = g.split(' (', 1)
        if re.search(r'eki|zamir|fail', bas) or 'fail' in ic: continue
        if not re.search(r'\b[123](MS|MP|FS|FP|MD|FD|P|S)\b|konuşan|muhatap', bas): continue
        son = ic.rsplit('—', 1)[-1] if '—' in ic else ic
        nums = [int(x) for x in re.findall(r'(\d+)\. ', son.replace('. ve ', '. kelime ').replace('., ', '. kelime '))]
        if '—' not in ic: nums = nums[-1:]  # gönderge numarası değil, kelimenin kendi numarası
        for w in nums:
            L = MOR.get((n, w), [])
            if not L: continue
            EN['a1'] += 1
            if not any(pos == 'V' for (_, pos, f) in L) and any('PRON' in f and 'SUFF' in f for (_, pos, f) in L):
                H.append("(4) %d:%d A1 '%s' grubunda %d. kelime fiilsiz, şahıs ekli (PRON|SUFF) — 'eki' grubunda anılmalı" % (S, n, bas[:40], w))

# ── (5) ZAMIR_YUZEY ──
for a_, L in MK.items():
    for tr, q, its in L:
        for it in its:
            m = re.match(r"'(hum|him)' (\d+)\. kelimede", it)
            if not m: continue
            w = int(m.group(2))
            ek = [ar for (ar, pos, f) in MOR.get((a_, w), []) if 'PRON' in f and 'SUFF' in f and '3MP' in f]
            if not ek: continue
            EN['zamir'] += 1
            dogru = 'him' if 'هِم' in ek[0] else 'hum' if 'هُم' in ek[0] else None
            if dogru and dogru != m.group(1): H.append("(5) %d:%d %d. kelime zamir adı '%s' — ek %s ('%s')" % (S, a_, w, m.group(1), ek[0], dogru))

H = list(dict.fromkeys(H))
print('denetlenen: ' + ', '.join('%s %d' % kv for kv in sorted(EN.items())))
for h in H: print('HATA ' + h)
print('bolum52_kurallar hata: %d' % len(H))
