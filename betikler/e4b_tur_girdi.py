# -*- coding: utf-8 -*-
"""e4b_tur_girdi.py — E4 yeniden tur (KARARLAR md. 55f, kullanıcı "A"): ilk turda kesik verilen 128 madde, kaynak ARIZA satırındaki
tam bağlamla (madde çevresinde ±700 karakter; ayet numaraları ve meal parçaları içinde) ve anılan ayetlerin güncel mealiyle.
Çıktı: /home/claude/e4b_tur/parti_NN/girdi.json (+ ornek_N)."""
import os, re, json, glob, random
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.path.join(KOK, 'ciktilar/e4_ayiklama.json'), encoding='utf-8'))['meal']
kesik = [n for n in A if not re.search(r'\d+:\d+', n)]
F = {}
for f in glob.glob(os.path.join(KOK, 'yamalar/ariza_*')) + glob.glob(os.path.join(KOK, 'yamalar/bekleyen_*')):
    for l in open(f, encoding='utf-8'):
        if 'tam okuma sonu' in l: F.setdefault(l.strip(), f)
om = json.load(open(os.path.join(KOK, 'notlar/okuma_metni.json'), encoding='utf-8'))
MEAL = {}
for s in om:
    if not s.isdigit(): continue
    for k, v in om[s].items():
        m = re.match(r'(\d+):(\d+)(?:-(\d+))?$', k)
        if m and isinstance(v, dict):
            for a in range(int(m[2]), int(m[3] or m[2]) + 1): MEAL['%s:%d' % (m[1], a)] = v.get('meal', '')
items = []
for i, n in enumerate(kesik, 1):
    l, f = next((l, f) for l, f in F.items() if n in l)
    j = l.index(n); bag = l[max(0, j - 700): j + len(n) + 300]
    refs = sorted(set(re.findall(r'\b(\d{1,3}:\d{1,3})\b', bag)), key=lambda x: tuple(map(int, x.split(':'))))
    if not refs:
        m = re.search(r'_(\d+)_(\d+)_(\d+)\.txt$', f)
        if m: refs = ['%s:%d' % (m[1], a) for a in range(int(m[2]), int(m[3]) + 1)]
    items.append({'anahtar': 'E4B-%03d' % i, 'kayitlar': ['MADDE: ' + n, 'BAĞLAM (kaynak satırdan, madde çevresi): ' + bag],
                  'kaynak': os.path.basename(f), 'mealler': {r: MEAL[r] for r in refs[:10] if r in MEAL}})
base = os.environ.get('TUR_DIZIN') or os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'e4b_tur')  # md. 55o: depo kardeşi dizin; os.makedirs(base, exist_ok=True)
P = [items[i:i + 19] for i in range(0, len(items), 19)]
for i, p in enumerate(P, 1):
    d = '%s/parti_%02d' % (base, i); os.makedirs(d, exist_ok=True)
    json.dump(p, open(d + '/girdi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
oz = sorted(random.Random(20261207).sample(range(1, len(P) + 1), 2))
for j, i in enumerate(oz, 1):
    d = '%s/ornek_%d' % (base, j); os.makedirs(d, exist_ok=True)
    json.dump(P[i - 1], open(d + '/girdi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(d + '/KAYNAK.txt', 'w').write('parti_%02d\n' % i)
print(len(items), 'madde', len(P), 'parti', 'uyum', oz, 'meal yok', sum(1 for x in items if not x['mealler']))
