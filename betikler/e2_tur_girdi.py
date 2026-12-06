# -*- coding: utf-8 -*-
"""e2_tur_girdi.py — E2 meal karşılık çakışmaları ajan turu girdisi (KARARLAR md. 55c, kullanıcı "A").
Kaynak: oturum/sure{5..8}_bloklar/*/yap/karar_meal.py içindeki 'çakışma — …' kayıtları (satır tabanlı okuma) + sûre 3-4 listesi
(yamalar/devir_4_152 md. 3, devir_4_176 md. 3). Her öğe: anahtar, kayıt metinleri, metinde anılan ayetlerin güncel meali (okuma_metni).
Çıktı: /home/claude/e2_tur/parti_NN/girdi.json (+ ornek_N uyum)."""
import os, re, json, glob, random
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
om = json.load(open(os.path.join(KOK, 'notlar/okuma_metni.json'), encoding='utf-8'))
MEAL = {}
for s in om:
    if not s.isdigit(): continue
    for k, v in om[s].items():
        m = re.match(r'(\d+):(\d+)(?:-(\d+))?$', k)
        if m and isinstance(v, dict):
            for a in range(int(m[2]), int(m[3] or m[2]) + 1): MEAL['%s:%d' % (m[1], a)] = (k, v.get('meal', ''))
E = {}
for f in sorted(glob.glob(os.path.join(KOK, 'oturum/sure*_bloklar/*/yap/karar_meal.py'))):
    s = re.search(r'sure(\d+)', f).group(1); b = f.split('/')[-3]
    for l in open(f, encoding='utf-8'):
        m = re.match(r'^\s*"(.+)":\s*"(çakışma —.*)",?\s*$', l)
        if m: E.setdefault(m[1], []).append('sûre %s %s: %s' % (s, b, m[2]))
EK = {"söz — 'qavl' / 'hadîs'": ["sûre 3-4 (devir_4_152 md. 3): 'söz' iki lemmaya ('qavl' / 'hadîs') — karşılık seçimi"],
      "yol — 'sebîl' / 'tarîq' / 'sırât'": ["sûre 4 (devir_4_176 md. 3): yol (sebîl / tarîq / sırât)"],
      "bırak- — 'elqâ' / 'terake'": ["sûre 4 (devir_4_176 md. 3): bırak- (elqâ / terake)"],
      "erkek — 'ricâl' / 'zeker'": ["sûre 4 (devir_4_176 md. 3): erkek (ricâl / zeker)"],
      "göster- — 'erâ' / 'hedâ'": ["sûre 4 (devir_4_176 md. 3): göster- (erâ / hedâ)"],
      "iste- — 'erâde' / 'se'ele'": ["sûre 4 (devir_4_176 md. 3): iste- (erâde / se'ele)"],
      "söyle- / de- — 'qavl' masdarı": ["sûre 4 (devir_4_176 md. 3): söyle- / de- ('qavl' masdarı)"]}
E.update(EK)
DIA = {}
for s in om:
    if not s.isdigit(): continue
    for k, v in om[s].items():
        if re.match(r'\d+:\d+$', k) and isinstance(v, dict):
            m = re.search(r"◇ '(.*?)' — ", str(v.get('mercek', '')))
            if m: DIA[k] = set(w.strip(".,;:'") for w in m.group(1).split())
def ara(k, kay):
    toks = [x for x in re.findall(r"'([^']+?)'", "'" + k.replace("' / '", "'|'") + "'") if len(x) > 1] or [k]
    toks = [x.strip("'") for x in k.split(' / ')]
    toks = [x.strip("'") for x in toks if x.strip("'")]
    sureler = [int(m) for t2 in kay for m in re.findall(r'sûre (\d+)', t2)]
    bul = [r for r, ws in DIA.items() if any(x in ws for x in toks)]
    bul.sort(key=lambda r: (int(r.split(':')[0]) not in sureler, tuple(map(int, r.split(':')))))
    return bul[:10]
items = []
for k, kay in E.items():
    refs = sorted({r for t in kay for r in re.findall(r'\b(\d{1,3}:\d{1,3})\b', t)}, key=lambda x: tuple(map(int, x.split(':'))))
    if len(refs) < 3: refs = refs + [r for r in ara(k, kay) if r not in refs]
    items.append({'anahtar': k, 'kayitlar': kay, 'mealler': {r: MEAL[r][1] for r in refs if r in MEAL}})
items.sort(key=lambda x: x['anahtar'])
base = os.environ.get('TUR_DIZIN') or os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'e2_tur')  # md. 55o: depo kardeşi dizin; os.makedirs(base, exist_ok=True)
P = [items[i:i + 25] for i in range(0, len(items), 25)]
for i, p in enumerate(P, 1):
    d = '%s/parti_%02d' % (base, i); os.makedirs(d, exist_ok=True)
    json.dump(p, open(d + '/girdi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
oz = sorted(random.Random(20261206).sample(range(1, len(P) + 1), 2))
for j, i in enumerate(oz, 1):
    d = '%s/ornek_%d' % (base, j); os.makedirs(d, exist_ok=True)
    json.dump(P[i - 1], open(d + '/girdi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(d + '/KAYNAK.txt', 'w').write('parti_%02d\n' % i)
print(len(items), 'öğe', len(P), 'parti', 'uyum', oz, 'meal yok', sum(1 for x in items if not x['mealler']))
