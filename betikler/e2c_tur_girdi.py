# -*- coding: utf-8 -*-
"""e2c_tur_girdi.py — E2 ek tur (KARARLAR md. 55p, kullanıcı "a"): E2'de meal görülmeden kararlanan 40 öğe, bu kez mealleriyle.
Her öğe: anahtar, kayıt metinleri, lemma eşlemesi (el), meal örnekleri (morph'ta lemmayı taşıyan ayetler; kayıttaki her Türkçe karşılığı
içeren ayetler önce, sonra kayıttaki sûreler). İki parti × 20 öğe; ikisi de ikinci kodlayıcıya (ornek_1, ornek_2) — tam çift kodlama.
Çıktı: depo kardeşi e2c_tur/ (TUR_DIZIN ile değiştirilebilir)."""
import os, re, json, glob, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda s: re.sub(r'[ً-ٰٟۖ-ۭ]', '', s)
L = {"''ayn'": [('عين', 'عين')], "''ind'": [('عند', 'عند')], "''iveç'": [('عوج', 'عوج')], "'beyt'": [('بيت', 'بيت')],
     "'ecel'": [('أجل', 'أجل')], "'ehl'": [('أهل', 'أهل')], "'esabnâ' / 'tusib'": [('صوب', 'أصاب')], "'evvel'": [('أول', 'أول')],
     "'insân' / 'unâs'": [('أنس', 'إنسان'), ('أنس', 'ناس')], "'kâfir'": [('كفر', 'كافر')], "'liqâ''": [('لقي', 'لقاء')],
     "'misl'": [('مثل', 'مثل')], "'mursel'": [('رسل', 'مرسل')], "'musrif'": [('سرف', 'مسرف')],
     "'nerzuqu' / 'razaqa'": [('رزق', 'رزق')], "'nezîdu' / 'zâde'": [('زيد', 'زاد')], "'qatta'nâ' / 'uqatti'a'": [('قطع', 'قطع')],
     "'quvve'": [('قوي', 'قوة')], "'qâdir'": [('قدر', 'قادر')], "'qîle lehum'": [('قول', 'قال', 'قيل')], "'ricâl'": [('رجل', 'رجال')],
     "'skun' / 'skunû' / 'yeskune'": [('سكن', 'سكن')], "'sû''": [('سوأ', 'سوء')], "'ta'âm'": [('طعم', 'طعام')],
     "'teveffe' / 'yeteveffevne'": [('وفي', 'توفى')], "'verisu' / 'yerisûne'": [('ورث', 'ورث')], "'xalefe' / 'xaleftum' / 'xluf'": [('خلف', 'خلف', 'V')],
     "'xalf'": [('خلف', 'خلف', 'N')], "'yeb'asu'": [('بعث', 'بعث')], "'yûrisu' / 'ûristumû'": [('ورث', 'أورث')],
     "'zkur' / 'zkurû'": [('ذكر', 'ذكر', 'V')], "'zkurû'": [('ذكر', 'ذكر', 'V')], "'âbâ''": [('أبو', 'آباء')], "'ğıll'": [('غلل', 'غل', 'N')],
     "'şehâde'": [('شهد', 'شهادة')], "'şî'a'": [('شيع', 'شيعة')], "erkek — 'ricâl' / 'zeker'": [('رجل', 'رجال'), ('ذكر', 'ذكر', 'N')],
     "söyle- / de- — 'qavl' masdarı": [('قول', 'قول')], "söz — 'qavl' / 'hadîs'": [('قول', 'قول'), ('حدث', 'حديث')],
     "yol — 'sebîl' / 'tarîq' / 'sırât'": [('سبل', 'سبيل'), ('طرق', 'طريق'), ('صرط', 'صراط')]}
om = json.load(open(os.path.join(KOK, 'notlar/okuma_metni.json'), encoding='utf-8'))
MEAL = {}
for s in om:
    if not s.isdigit(): continue
    for k, v in om[s].items():
        m = re.match(r'(\d+):(\d+)(?:-(\d+))?$', k)
        if m and isinstance(v, dict):
            for a in range(int(m[2]), int(m[3] or m[2]) + 1): MEAL['%s:%d' % (m[1], a)] = v.get('meal', '')
AY = collections.defaultdict(list)  # anahtar -> [(ayet, lemma)]
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t'); r = re.search(r'ROOT:([^|]+)', p[3]); m = re.search(r'LEM:([^|]+)', p[3])
    if not (r and m): continue
    a = ':'.join(p[0].split(':')[:2])
    for k, sp in L.items():
        for e in sp:
            if r[1] == e[0] and D(m[1]).replace('ٱ', 'ا') == e[1] and (len(e) < 3 or e[2] == p[2] or D(p[1]).replace('ٱ', 'ا') == e[2]):
                if not AY[k] or AY[k][-1][0] != a: AY[k].append((a, D(m[1])))
g = json.load(open(os.path.join(KOK, 'tablolar/e2_tur/kaynak/parti_01/girdi.json'), encoding='utf-8'))
items0 = [x for f in sorted(glob.glob(os.path.join(KOK, 'tablolar/e2_tur/kaynak/parti_*/girdi.json')))
          for x in json.load(open(f, encoding='utf-8')) if not x.get('mealler')]
assert len(items0) == 40 and all(x['anahtar'] in L for x in items0), [x['anahtar'] for x in items0 if x['anahtar'] not in L]
key = lambda a: tuple(map(int, a.split(':')))
items = []
for x in items0:
    k = x['anahtar']; kay = ' '.join(x['kayitlar'])
    tr = [t.rstrip('-').strip() for t in re.findall(r"'([^']{2,30})'", kay.split('tam okuma sonu')[-1]) if not re.search(r'[A-Z]{2}|\d', t)]
    sure = {int(s) for s in re.findall(r'sûre (\d+)', kay)}
    ays = sorted({a for a, _ in AY[k]}, key=key); sec = []
    for t in tr:
        st = t[:max(3, len(t) - 1)].lower()
        for a in sorted(ays, key=lambda a: (int(a.split(':')[0]) not in sure, key(a))):
            if st in MEAL.get(a, '').lower() and a not in sec and sum(1 for b in sec if st in MEAL[b].lower()) < 3: sec.append(a)
    for a in sorted(ays, key=lambda a: (int(a.split(':')[0]) not in sure, key(a))):
        if len(sec) >= 10: break
        if a not in sec: sec.append(a)
    sec = sorted(sec[:10], key=key)
    items.append({'anahtar': k, 'kayitlar': x['kayitlar'], 'lemma': ['%s|%s' % e[:2] for e in L[k]], 'lemma_ayet_sayisi': len(ays),
                  'mealler': {a: MEAL[a] for a in sec if a in MEAL}})
items.sort(key=lambda x: x['anahtar'])
base = os.environ.get('TUR_DIZIN') or os.path.join(os.path.dirname(KOK), 'e2c_tur')
os.makedirs(base, exist_ok=True)
P = [items[:20], items[20:]]
for i, p in enumerate(P, 1):
    for d in ('%s/parti_%02d' % (base, i), '%s/ornek_%d' % (base, i)):
        os.makedirs(d, exist_ok=True); json.dump(p, open(d + '/girdi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open('%s/ornek_%d/KAYNAK.txt' % (base, i), 'w').write('parti_%02d\n' % i)
print(len(items), 'öğe; meal yok', sum(1 for x in items if not x['mealler']), '; meal sayısı', sorted(len(x['mealler']) for x in items))
