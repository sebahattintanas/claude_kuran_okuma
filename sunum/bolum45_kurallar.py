# sûre 7 bölüm 9 kapanış denetimi araç kuralları (bekleyen_ariza_7_b26.txt 2. öğe) — salt okur:
#  (1) A4_CEVAP_ARIZA_ESIT: ◇ A4 "şart → cevap (… / 'X' (N. kelime) …)" kaydındaki cevap kelimesi ve numarası, ARIZA ◈A A4 maddesinde o ayet için yazılan "cevap 'Y' M. kelime" kaydıyla eş (X = Y, N = M)
#  (2) OZ_DENETIM_SONUC: ARIZA öz denetim maddesindeki her "betik → sonuç" kaydı çalışmış bir betiğin çıktısıdır; sonuç '?' (betik çöktü ya da dosya yok) hata
#  (3) GONDERGE_ILERI_NOT: ◇ A1 "gönderge 'X' N. kelime, M. kelime" kaydında gönderge kelimesi zamirin kelimesinden sonra geliyorsa (N > M) aynı parantezde 'ileri' notu
#  (4) COGUL_MORPH_ETIKET: ◇ lafız dizisindeki 'çoğul' sayısı, morph'ta MP / FP etiketli ad kelimelerinin (PRON, REL, DEM, PN dışı) sayısından az olamaz
#  (5) EMSAL_KALIP_BAG_ARALIK: bag kaydı yalnız lemma dizisiyle ('dizi S a p q', sayımsız) kurulmuşsa o emsalin satır kalıbı p-q aralığının kelime sayısından kısa olamaz; kısaysa satırda 'daraltılmış kalıp' notu
# kullanım (/home/claude'dan): python3 sunum/bolum45_kurallar.py A B NN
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
f_ = _BK + 'b%s/morph.txt' % NN
if os.path.exists(f_):
    for l in open(f_, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        s_, a_, w_ = p[0].split(':')[:3]
        MO[(int(a_), int(w_))] = p[2] if len(p) > 2 else ''

# ── (1) A4_CEVAP_ARIZA_ESIT ──
IA4 = ' '.join(item('◈A A4'))
for n in range(A, B + 1):
    a4 = re.search(r'\bA4 (.*)$', M.get(n, ''), re.M)
    if not a4: continue
    m1 = re.search(r"şart → cevap \(ayet içi; COND [^:]*: " + Q + r" / " + Q + r" \((\d+)\. kelime\)", a4.group(1))
    if not m1: continue
    seg = re.search(r'%d:%d (.*?)(?=; %d:\d+ |$)' % (S, n, S), IA4)
    m2 = re.search(r"cevap " + Q + r" (\d+)\. kelime", seg.group(1)) if seg else None
    if not m2: continue
    EN['cevap'] += 1
    if (m1.group(2), m1.group(3)) != (m2.group(1), m2.group(2)):
        H.append("(1) %d:%d A4 cevap ◇ '%s' (%s. kelime) / ARIZA '%s' (%s. kelime) — eş değil" % (S, n, m1.group(2), m1.group(3), m2.group(1), m2.group(2)))

# ── (2) OZ_DENETIM_SONUC ──
for oz in item('öz denetim (ayrı madde)'):
    for m in re.finditer(r'(sunum/\S+\.(?:py|sh)[^→;]*?) → ([^;]*)', oz):
        EN['oz'] += 1
        if m.group(2).strip() in ('?', ''):
            H.append("(2) öz denetim %s → '%s' — betik çıktısı yok" % (m.group(1).strip()[:50], m.group(2).strip()))

# ── (3) GONDERGE_ILERI_NOT ──
for n in range(A, B + 1):
    a1 = re.search(r'◈A — A1 (.*?); aktör', M.get(n, ''), re.S)
    if not a1: continue
    for p in re.finditer(r'\(([^()]*?)gönderge ' + Q + r" (\d+)\. kelime, (\d+)\. kelime\)", a1.group(1)):
        EN['gonderge'] += 1
        if int(p.group(3)) > int(p.group(4)) and 'ileri' not in p.group(1):
            H.append("(3) %d:%d gönderge '%s' %s. kelime zamirden (%s. kelime) sonra — 'ileri' notu yok" % (S, n, p.group(2), p.group(3), p.group(4)))

# ── (4) COGUL_MORPH_ETIKET ──
for n in range(A, B + 1):
    d = M.get(n, '').split('\n')[0]
    zm = re.match(r"◇ '.*?' — (.*?) \(ölçüm edim", d)
    if not zm: continue
    zin = zm.group(1)
    mc = 0
    for (a_, w_), t in MO.items():
        if a_ != n: continue
        for sg in t.split(' + '):
            f = sg.split('|')
            if f[0] != 'N' or any(x in f for x in ('PRON', 'REL', 'DEM', 'PN')): continue
            if re.search(r'\|[MF]P\|', '|' + sg + '|'): mc += 1
            break
    EN['cogul'] += 1
    if zin.count('çoğul') < mc:
        H.append("(4) %d:%d ◇ lafız dizisinde 'çoğul' %d / morph MP-FP ad kelimesi %d" % (S, n, zin.count('çoğul'), mc))

# ── (5) EMSAL_KALIP_BAG_ARALIK ──
BAG = open(Y + 'bag_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read() if os.path.exists(Y + 'bag_%d_%d_%d.txt' % (S, A, B)) else ''
MI = (item('meal (okuma') or [''])[0]
EMI = MI.split('emsal meal karşılık farkları', 1)[1].split('kip notu (', 1)[0] if 'emsal meal karşılık farkları' in MI else ''
EMI = EMI.split('): ', 1)[-1]
for bm in re.finditer(r"'bag': '(\d+:\d+) → %d:(\d+)', 'kural': \"([^\"]*)\"" % S, BAG):
    e, a_, kr = bm.group(1), int(bm.group(2)), bm.group(3)
    if re.search(r"'say %d:" % S, kr): continue
    dz = re.search(r"lemma dizisi eşi 'dizi %d %d (\d+) (\d+)'" % (S, a_), kr)
    if not dz: continue
    uz = int(dz.group(2)) - int(dz.group(1)) + 1
    for g in EMI.split('; '):
        rm = re.match(r"\s*" + Q + r" %d:%d " % (S, a_) + Q + r" / %s " % re.escape(e), g)
        if not rm: continue
        EN['emsal_aralik'] += 1
        if len(rm.group(1).split()) < uz and 'daraltılmış kalıp' not in g:
            H.append("(5) %d:%d / %s kalıbı '%s' %d kelime — bag lemma dizisi %s-%s (%d kelime), 'daraltılmış kalıp' notu yok" % (S, a_, e, rm.group(1)[:30], len(rm.group(1).split()), dz.group(1), dz.group(2), uz))

H = list(dict.fromkeys(H))
print('denetlenen: ' + ', '.join('%s %d' % kv for kv in sorted(EN.items())))
for h in H: print('HATA ' + h)
print('bolum45_kurallar hata: %d' % len(H))
