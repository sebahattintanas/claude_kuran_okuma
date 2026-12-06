# -*- coding: utf-8 -*-
"""o5_adsiz3.py — O5/2: adsız aktör envanterinin genişletilmesi (KARARLAR md. 54f, 2026-12-06, kullanıcı "B").
adsiz2 DEĞİŞMEZ. Yeni alanlar (tablolar/adsiz3.json, ayet → [[kelime, tür, alt]]):
  adsiz3       = adsiz2'nin yedi etiketi (aynen) ∪ 'akrabalık'
  adsiz3_mevsul = ilgi zamiri (LEM الَّذِي) + fiil, mecrur OLMAYAN (mecrur olanlar O11 'mecrur ilgi aktörü' alanına gider)
Akrabalık: lemma أُمّ أَب ابْن أَخ أُخْت بِنْت زَوْج; izafetle bağlı — sonraki kelime PN (alt 'izafet_ad') ya da kelimede
  zamir eki (alt 'izafet_zamir'); bir önceki kelime PN ise (ör. 'îsâ'bnu meryem' — adlı kişinin künyesi) ya da zamir ekli akraba adını
  PN izliyorsa (bedel: 'ahâhum hûden') ALINMAZ.
Mevsûl alt türü sayıdan: tekil (MS/FS), ikil, çoğul.
Sınama (onarım kuralı): adsiz2'nin her kaydı adsiz3'te; 28:7, 28:10, 28:13 (umm Mûsâ) ve 28:18 (ellezî'stensarahû) yakalanmalı."""
import os, re, json
from collections import defaultdict, Counter
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AKRABA = {'أُمّ': 'umm', 'أَب': 'eb', 'ابْن': 'ibn', 'أَخ': 'ah', 'أُخْت': 'uht', 'بِنْت': 'bint', 'زَوْج': 'zevc'}
W = defaultdict(dict)   # (s,a) -> w -> list of (pos, feat)
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t'); s, a, w, g = map(int, p[0].split(':'))
    W[(s, a)].setdefault(w, []).append((p[2], p[3]))
def lem(segs):
    for pos, f in segs:
        m = re.search(r'LEM:([^|]+)', f)
        if m and 'PREF' not in f and 'SUFF' not in f: return m.group(1)
    return ''
pn = lambda segs: any('PN' in f.split('|') for _, f in segs)
D = json.load(open(os.path.join(KOK, 'ciktilar/defter.json'), encoding='utf-8'))
ESKI = {tuple(r['k']): r.get('adsiz2') or [] for r in D}
A3, MV = {}, {}
for (s, a), ws in W.items():
    out = [[w, t, 'adsiz2'] for w, t in ESKI.get((s, a), [])]
    mv = []
    for w in sorted(ws):
        segs = ws[w]; L = lem(segs)
        L0 = next((k for k in AKRABA if re.sub(r'[\u064B-\u0652\u0670]', '', k) == re.sub(r'[\u064B-\u0652\u0670]', '', L)), None)
        if L0 and any(pos == 'N' and 'LEM:' in f and 'PREF' not in f and 'SUFF' not in f for pos, f in segs):   # 'em' (أَم) ile karışmasın
            L = L0
            if pn(ws.get(w - 1, [])): continue
            ekli = any(pos == 'N' and 'PRON' in f and 'SUFF' in f for pos, f in segs)
            if ekli and pn(ws.get(w + 1, [])): continue   # bedel: 'ahâhum hûden', 'ahûhu hârûn' — adlı kişi
            if pn(ws.get(w + 1, [])): out.append([w, 'akrabalık:' + AKRABA[L], 'izafet_ad'])
            elif any(pos == 'N' and 'PRON' in f and 'SUFF' in f for pos, f in segs): out.append([w, 'akrabalık:' + AKRABA[L], 'izafet_zamir'])
        if re.sub(r'[\u064B-\u0652\u0670]', '', L) == 'الذي' and any('REL' in f for _, f in segs):
            harfcer = lambda f: f.split('|')[0] == 'P'   # jar harfi etiketi (P|LEM:… ya da P|PREF|LEM:ب/ل)
            mecrur = any(harfcer(f) for _, f in segs) or any(harfcer(f) for _, f in ws.get(w - 1, [])[-1:])
            izafet_mecrur = False
            sonra = ws.get(w + 1, [])
            if not mecrur and any(pos == 'V' for pos, _ in sonra):
                f = ' '.join(f for _, f in segs)
                sayi = 'çoğul' if re.search(r'\|(MP|FP)\b', f) else 'ikil' if re.search(r'\|(MD|FD)\b', f) else 'tekil'
                mv.append([w, 'mevsul', sayi])
    if out: A3['%d:%d' % (s, a)] = out
    if mv: MV['%d:%d' % (s, a)] = mv
# sınama
eksik = [(k, x) for k, xs in ESKI.items() for x in xs if [x[0], x[1], 'adsiz2'] not in A3.get('%d:%d' % k, [])]
assert not eksik, eksik[:5]
sinama = {'28:7': 'akrabalık', '28:10': 'akrabalık', '28:13': 'akrabalık'}
for k, t in sinama.items():
    assert any(x[1].startswith(t) for x in A3.get(k, [])), (k, A3.get(k))
assert any(x[2] == 'tekil' for x in MV.get('28:18', [])), MV.get('28:18')
say = Counter(x[1].split(':')[0] if x[1].startswith('akrabalık') else 'adsiz2:' + x[1] for xs in A3.values() for x in xs)
alt = Counter((x[1], x[2]) for xs in A3.values() for x in xs if x[1].startswith('akrabalık'))
mvs = Counter(x[2] for xs in MV.values() for x in xs)
meta = {'karar': 'KARARLAR md. 54f', 'tarih': '2026-12-06', 'adsiz3_token': dict(say), 'akrabalik_alt': {'%s/%s' % k: n for k, n in sorted(alt.items())},
        'mevsul': dict(mvs), 'ayet_adsiz3': len(A3), 'ayet_mevsul': len(MV), 'sinama': 'adsiz2 tümü korundu; 28:7, 28:10, 28:13, 28:18 yakalandı'}
json.dump({'_meta': meta, 'adsiz3': A3, 'adsiz3_mevsul': MV}, open(os.path.join(KOK, 'tablolar/adsiz3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(meta, ensure_ascii=False, indent=1))
