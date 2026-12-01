# sûre 7 bölüm 15 kapanış denetimi araç kuralları (bekleyen_ariza_7_b42.txt 2. öğe) — salt okur:
#  (1) EMSAL_ALINTI_KALIP_DISI: emsal meal satırının emsal alıntısı, ayetin kalıp dışı bir kelimesine verilen seg fiil karşılığının (gövde ≥ 4 harf) biçimini taşıyorsa bulgu — alıntı denetleyiciyi geçmek için kalıbın dışına uzatılmış olur
#  (2) EMSAL_SATIR_ETIKET: emsal meal karşılık farkları kesiminde sûre dışı emsalle kurulan her "'K' S:a 'X' / E 'Y'" satırı '(emsal metninde)' etiketi taşır ve Y, E'nin emsal mealinde bir yerde geçer; etiketsiz ya da birden çok yerde geçen alıntı bulgu
#  (3) A1_ILERI_TUTARLILIK: ◇ A1 kesiminde ayet içi gönderge "gönderge 'X' G. kelime, W. kelime" için G > W ise parantezde 'ileri' bulunur, G < W ise bulunmaz
#  (4) GONDERGE_ZINCIRI_KAPSAM: A1'de ayet içi gönderge olarak anılan her 'X' alıntısı, ARIZA 'gönderge zinciri' maddesinin o ayete düşen kesiminde anılır
#  (5) ARIZA_YER_TUTUCU_YOK: ARIZA maddelerinde doldurulmamış sonuç alanı ('— ?' ya da '(?)') kalmaz; araç değişikliği maddesinde mutasyon sonucu 'N / N' biçiminde yazılır
# kullanım (/home/claude'dan): python3 sunum/bolum51_kurallar.py A B NN
import re, sys, os, glob, ast, collections
import sys as _sy; _sy.path.insert(0, '/home/claude/sunum'); from sure import BK as _BK, S
A, B, NN = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
Y = '/home/claude/yamalar/'
H = []
EN = collections.Counter()
M, MEAL = {}, {}
exec(open(Y + 'metin_%d_%d_%d.txt' % (S, A, B), encoding='utf-8').read(), {'M': M, 'MEAL': MEAL})
_af = Y + 'ariza_%d_%d_%d.txt' % (S, A, B)
ITEMS = [m for v in ast.literal_eval('{' + open(_af, encoding='utf-8').read() + '}').values() for m in v] if os.path.exists(_af) else []
def item(bas): return [m for m in ITEMS if m.startswith(bas)]
SEG = {}
_sp = _BK + 'b%s/yap/seg.py' % NN
if os.path.exists(_sp):
    ns = {}
    try: exec(open(_sp, encoding='utf-8').read(), ns); SEG = ns.get('SEG', {})
    except Exception: SEG = {}
def satir(n, bas):
    for l in M.get(n, '').split('\n'):
        if l.startswith(bas): return l
    return ''
HRF = "a-zçğıöşüâîûA-ZÇĞİÖŞÜÂÎÛ"
Q = r"'((?:[^']|(?<=[%s])'(?=[a-zçğıöşüâîû]))+)'" % HRF
# emsal meal metinleri
EMM = {}
for f_ in glob.glob(_BK + 'b%s/emsal_%d_*.md' % (NN, S)):
    for blk_ in re.split(r'^\*\*', open(f_, encoding='utf-8').read(), flags=re.M)[1:]:
        k_ = blk_.split('**', 1)[0].strip()
        ls_ = [l for l in blk_.split('\n')[1:] if l.strip() and not l.startswith('##')]
        if ls_: EMM[k_] = ls_[-1]
MI = ' '.join(item('meal (okuma'))
EMK = MI.split('emsal meal karşılık farkları', 1)[1].split('): ', 1)[-1] if 'emsal meal karşılık farkları' in MI else ''
EMK = EMK.split('; kip notu')[0]

# ── (1) EMSAL_ALINTI_KALIP_DISI ──
for m in re.finditer(Q + r" %d:(\d+) " % S + Q + r" / (\d+:\d+) " + Q + r" \(emsal metninde\)", EMK):
    kal, a_, x, e, y = m.group(1), int(m.group(2)), m.group(3), m.group(4), m.group(5)
    if not A <= a_ <= B: continue
    EN['emsal_satir'] += 1
    for tr, ar, its in SEG.get(a_, []):
        for it in its:
            mf = re.match(r"'([^']+)-' '((?:[^']|'(?=[a-zâîûçğışöü]))+)' (?:karşılığı|açılımı) \((\d+)\. kelime", it)
            if not mf: continue
            gov, q = mf.group(1).split()[-1], mf.group(2)
            if len(gov) < 4 or q in kal: continue
            bas_ = r'(?<![a-zçğıöşüâîû])' + re.escape(gov.lower())  # kelime başında gövde
            if re.search(bas_, y.lower()) and not re.search(bas_, x.lower()):
                H.append("(1) %d:%d '%s' / %s emsal alıntısı kalıp dışı %s. kelimenin karşılığını taşıyor ('%s-')" % (S, a_, kal[:30], e, mf.group(3), gov))

# ── (2) EMSAL_SATIR_ETIKET ──
for m in re.finditer(Q + r" %d:(\d+) " % S + Q + r" / (\d+):(\d+) " + Q + r"( \(emsal metninde\))?", EMK):
    kal, a_, es_, ea_, y, et = m.group(1), int(m.group(2)), int(m.group(4)), int(m.group(5)), m.group(6), m.group(7)
    if es_ == S or not A <= a_ <= B: continue
    EN['emsal_etiket'] += 1
    e = '%d:%d' % (es_, ea_)
    if not et: H.append("(2) %d:%d '%s' / %s satırında '(emsal metninde)' etiketi yok" % (S, a_, kal[:30], e))
    if e in EMM and EMM[e].count(y) != 1: H.append("(2) %d:%d / %s emsal alıntısı '%s' emsal mealinde %d yerde" % (S, a_, e, y[:30], EMM[e].count(y)))

# ── (3) A1_ILERI_TUTARLILIK ──
for n in range(A, B + 1):
    a1 = satir(n, '◈A')
    a1 = a1.split(' A1 ', 1)[1].split('; A2 ')[0] if ' A1 ' in a1 else ''
    for m in re.finditer(r"\(([^()]*?)gönderge '(?:[^']|'(?=[a-zâîûçğışöü]))+' (\d+)\. kelime, (\d+)\. kelime\)", a1):
        EN['ileri'] += 1
        g, w = int(m.group(2)), int(m.group(3))
        ileri = re.search(r'(?:^|; )ileri;', m.group(1)) is not None
        if g > w and not ileri: H.append("(3) %d:%d %d. kelime göndergesi %d. kelime (ileride) — 'ileri' notu yok" % (S, n, w, g))
        if g < w and ileri: H.append("(3) %d:%d %d. kelime göndergesi %d. kelime (geride) — 'ileri' notu var" % (S, n, w, g))

# ── (4) GONDERGE_ZINCIRI_KAPSAM ──
GZ = ' '.join(m for m in ITEMS if 'gönderge zinciri:' in m)
def gz_ayet(n):
    s = GZ.split('gönderge zinciri:', 1)[-1]
    mm = re.search(r'(?<![\d:])%d:%d (.*?)(?=; %d:\d+ |\(okuma\)|$)' % (S, n, S), s)
    return mm.group(1) if mm else ''
for n in range(A, B + 1):
    a1 = satir(n, '◈A')
    a1 = a1.split(' A1 ', 1)[1].split('; A2 ')[0] if ' A1 ' in a1 else ''
    seg_ = gz_ayet(n)
    for x in dict.fromkeys(re.findall(r"gönderge " + Q + r" \d+\. kelime", a1)):
        EN['zincir'] += 1
        if "'%s'" % x not in seg_: H.append("(4) %d:%d A1 göndergesi '%s' — ARIZA gönderge zincirinde anılmamış" % (S, n, x))

# ── (5) ARIZA_YER_TUTUCU_YOK ──
for it in ITEMS:
    EN['madde'] += 1
    for mm in re.finditer(r"— \?(?=[;,).\s]|$)|\(\?\)", it):
        H.append("(5) ARIZA maddesinde doldurulmamış alan: '%s'" % it[max(0, mm.start() - 40):mm.end()].strip())
    if it.startswith('araç değişikliği') and 'değişen araçlar' in it and not re.search(r'mutasyon_sina — [^;]*\d+ / \d+', it) and 'araç değişmedi' not in it:
        H.append("(5) araç değişikliği maddesinde mutasyon sonucu 'N / N' biçiminde yok")

H = list(dict.fromkeys(H))
print('denetlenen: ' + ', '.join('%s %d' % kv for kv in sorted(EN.items())))
for h in H: print('HATA ' + h)
print('bolum51_kurallar hata: %d' % len(H))
