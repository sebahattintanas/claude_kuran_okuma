# -*- coding: utf-8 -*-
"""e4c_yayilim.py — E2 / E4 birleştirmelerinin korpus geneline lemma denetimli yayılımı (KARARLAR md. 55g, kullanıcı "A").
Çekim tablosu: tablolar/girdi/e4c_cekim.json (Claude, elle; her biçim tek tek). Bir kayıttaki meal biçimi yalnız şu koşulda değişir:
  inan-    → iman et- : kayıtta ROOT أمن ile IV. bab fiil ya da lemma مُؤْمِن var ve meal biçim sayısı ≤ bu tokenlerin sayısı
  tanık    → şahit    : ROOT شهد var, biçim sayısı ≤ token sayısı
  alıkoy-  → men et-  : ROOT نهي var ve ROOT صدد YOK (sadd ayrı lemma; E2 nehy için karar verdi)
  vahyolun-→ vahyedil-: ROOT وحي var
  python3 betikler/e4c_yayilim.py            → kuru çalıştırma: ciktilar/e4c_kuru.json
  python3 betikler/e4c_yayilim.py --uygula   → okuma_metni.json meal alanı; günlük ciktilar/e4c_gunluk.json"""
import os, re, json, sys, collections, unicodedata
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CEK = json.load(open(os.path.join(KOK, 'tablolar/girdi/e4c_cekim.json'), encoding='utf-8'))
N = lambda s: re.sub(r'[ً-ْٰ]', '', s)
T = collections.defaultdict(collections.Counter)
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t'); s, a = p[0].split(':')[:2]; f = p[3]
    r = re.search(r'ROOT:([^|]+)', f); m = re.search(r'LEM:([^|]+)', f)
    if not r: continue
    k = '%s:%s' % (s, a); T[k][r.group(1)] += 1
    if r.group(1) == 'أمن' and ((p[2] == 'V' and 'VF:4' in f) or (m and N(m.group(1)) == N('مُؤْمِن'))): T[k]['أمن4'] += 1
p = os.path.join(KOK, 'notlar/okuma_metni.json'); OM = json.load(open(p, encoding='utf-8'))
def kokler(k):
    m = re.match(r'(\d+):(\d+)(?:-(\d+))?$', k); c = collections.Counter()
    for a in range(int(m[2]), int(m[3] or m[2]) + 1): c.update(T['%s:%d' % (m[1], a)])
    return c
KOSUL = {'inan': lambda c, n: c['أمن4'] >= n, 'tanık': lambda c, n: c['شهد'] >= n,
         'alıkoy': lambda c, n: c['نهي'] > 0 and c['صدد'] == 0, 'vahyolun': lambda c, n: c['وحي'] > 0}
SINIR = r'(?<![A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛ])%s(?![A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛ])'
deg, atla = [], collections.Counter()
for s in OM:
    if not s.isdigit(): continue
    for k, v in OM[s].items():
        if not re.match(r'\d+:\d+(-\d+)?$', k) or not isinstance(v, dict): continue
        meal = v.get('meal', ''); c = kokler(k)
        for grup, tab in CEK.items():
            bul = [(b, y) for b, y in tab.items() for _ in re.finditer(SINIR % re.escape(b), meal)]
            if not bul: continue
            if not KOSUL[grup](c, len(bul)): atla[grup] += len(bul); continue
            yeni = meal
            for b, y in sorted(set(bul), key=lambda x: -len(x[0])): yeni = re.sub(SINIR % re.escape(b), y, yeni)
            deg.append({'kayit': k, 'grup': grup, 'n': len(bul), 'eski': meal, 'yeni': yeni}); meal = yeni
        if '--uygula' in sys.argv: v['meal'] = meal
say = collections.Counter(); [say.update({d['grup']: d['n']}) for d in deg]
rap = {'karar': 'KARARLAR md. 55g', 'degisen_bicim': dict(say), 'kayit': len({d['kayit'] for d in deg}), 'atlanan_bicim (lemma koşulu tutmadı)': dict(atla)}
print(json.dumps(rap, ensure_ascii=False))
if '--uygula' in sys.argv:
    json.dump(OM, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump({**rap, 'degisiklik': [{k: d[k] for k in ('kayit', 'grup', 'n')} for d in deg]}, open(os.path.join(KOK, 'ciktilar/e4c_gunluk.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
else:
    json.dump({**rap, 'degisiklik': deg}, open(os.path.join(KOK, 'ciktilar/e4c_kuru.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
