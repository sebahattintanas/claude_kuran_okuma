# -*- coding: utf-8 -*-
"""e2_tur_birlestir.py — E4 ajan turu: kararları birleştirir, uyumu ölçer, meal değişikliklerini doğrular (KARARLAR md. 55e).
  python3 betikler/e2_tur_birlestir.py           → rapor (değişiklik uygulanmaz)
  python3 betikler/e2_tur_birlestir.py --uygula  → doğrulanan değişiklikler okuma_metni.json meal alanına (tek yazım)
Doğrulama: karar 'birlestir' / 'ayir', emin ≠ false, 'eski' o ayetin (ya da onu içeren aralık kaydının) mealinde TAM BİR KEZ geçiyor,
yeni ≠ eski. Aynı ayete çakışan iki değişiklik (örtüşen 'eski') varsa ikisi de uygulanmaz.
Çıktılar: tablolar/e4_tur/ (ham), tablolar/e4_meal_kararlari.json, ciktilar/e4_uyum.json, ciktilar/e4_gunluk.json"""
import os, re, json, glob, shutil, sys, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TUR = os.environ.get('TUR_DIZIN') or os.path.join(KOK, 'tablolar/e4_tur/kaynak')  # md. 55o: sabit yol kaldırıldı; ham girdi+çıktı aynası depoda
os.makedirs(os.path.join(KOK, 'tablolar/e4_tur'), exist_ok=True)
shutil.copy(TUR + '/TALIMAT.md', os.path.join(KOK, 'tablolar/e4_tur/TALIMAT.md'))
P = {}
for d in sorted(glob.glob(TUR + '/parti_*')):
    g = json.load(open(d + '/girdi.json', encoding='utf-8')); c = json.load(open(d + '/cikti.json', encoding='utf-8'))
    assert set(c) == {x['anahtar'] for x in g}, d
    P[os.path.basename(d)] = c; shutil.copy(d + '/cikti.json', os.path.join(KOK, 'tablolar/e4_tur', os.path.basename(d) + '.json'))
K = {k: v for c in P.values() for k, v in c.items()}
p = os.path.join(KOK, 'notlar/okuma_metni.json'); OM = json.load(open(p, encoding='utf-8'))
YER = {}
for s in OM:
    if not s.isdigit(): continue
    for k, v in OM[s].items():
        m = re.match(r'(\d+):(\d+)(?:-(\d+))?$', k)
        if m and isinstance(v, dict):
            for a in range(int(m[2]), int(m[3] or m[2]) + 1): YER['%s:%d' % (m[1], a)] = (s, k)
kabul, ret = [], collections.Counter()
for ana, v in K.items():
    if v.get('karar') not in ('birlestir', 'ayir'): continue
    for d in v.get('degisiklik') or []:
        if v.get('emin') is False or d.get('emin') is False: ret['emin_degil'] += 1; continue
        if d.get('ayet') not in YER: ret['ayet_yok'] += 1; continue
        s, k = YER[d['ayet']]; meal = OM[s][k].get('meal', '')
        if not d.get('eski') or d['eski'] == d.get('yeni'): ret['bos'] += 1; continue
        if meal.count(d['eski']) != 1: ret['eski_tek_degil'] += 1; continue
        kabul.append({'anahtar': ana, 'kayit': k, **d})
by = collections.defaultdict(list); gor = set()
for x in kabul:
    if (x['kayit'], x['eski'], x['yeni']) in gor: ret['yinelenen'] += 1; continue   # aynı değişiklik iki anahtarda
    gor.add((x['kayit'], x['eski'], x['yeni'])); by[x['kayit']].append(x)
# Claude incelemesi (md. 55c): proje yazım düzenine aykırı ya da anlam kaydıran öneriler çıkarıldı
# Claude incelemesi (md. 55e): uyum κ = 0,188 (kesik girdiler). Yalnız E2'de kurulmuş birleştirmeye (inan- → iman et-) uyan
# değişiklikler kabul; ötekiler (anlam kaydıran, yazım / büyük harf, E2 ile çelişen 'Mü'minleri', yanlış Türkçe 'yaslayacağız') çıkarıldı.
KABUL_YALNIZ = lambda x: ('inan' in x['eski'].replace('İ', 'i').lower() and 'iman e' in x['yeni'].replace('İ', 'i').lower())
CIKAR = set()
son = []
for k, xs in by.items():
    meal = OM[k.split(':')[0]][k]['meal']; kabul_k = []
    for x in sorted(xs, key=lambda x: -len(x['eski'])):          # örtüşmede en uzun (en özgül) parça kazanır
        if (x['ayet'], x['eski']) in CIKAR or not KABUL_YALNIZ(x): ret['claude_cikardi'] += 1; continue
        a = meal.index(x['eski']); b = a + len(x['eski'])
        if any(not (b <= a2 or a >= b2) for a2, b2, _ in kabul_k): ret['ortusme_kisa_dustu'] += 1; continue
        kabul_k.append((a, b, x))
    son += [x for _, _, x in kabul_k]
say = collections.Counter(v.get('karar') for v in K.values())
json.dump({'_meta': {'karar': 'KARARLAR md. 55e', 'oge': len(K), 'dagilim': dict(say), 'kabul_degisiklik': len(son), 'ret': dict(ret)}, **K},
          open(os.path.join(KOK, 'tablolar/e4_meal_kararlari.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# uyum
a, b = [], []
for d in sorted(glob.glob(TUR + '/ornek_*')):
    kay = open(d + '/KAYNAK.txt').read().strip(); c2 = json.load(open(d + '/cikti.json', encoding='utf-8'))
    shutil.copy(d + '/cikti.json', os.path.join(KOK, 'tablolar/e4_tur', os.path.basename(d) + '_' + kay + '.json'))
    for k, v in P[kay].items(): a.append(v.get('karar')); b.append(c2.get(k, {}).get('karar'))
n = len(a); po = sum(x == y for x, y in zip(a, b)) / max(1, n); kat = set(a) | set(b)
pe = sum((a.count(c) / n) * (b.count(c) / n) for c in kat) if n else 0
U = {'n': n, 'uyum': round(po, 3), 'kappa': round((po - pe) / (1 - pe), 3) if pe < 1 else None,
     'karisiklik': dict(collections.Counter('%s→%s' % (x, y) for x, y in zip(a, b)))}
json.dump(U, open(os.path.join(KOK, 'ciktilar/e4_uyum.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({'oge': len(K), 'dagilim': dict(say), 'kabul': len(son), 'ret': dict(ret), 'uyum': U}, ensure_ascii=False, indent=1))
if '--uygula' in sys.argv:
    for x in son:
        r = OM[x['kayit'].split(':')[0]][x['kayit']]; assert r['meal'].count(x['eski']) == 1; r['meal'] = r['meal'].replace(x['eski'], x['yeni'])
    json.dump(OM, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'karar': 'KARARLAR md. 55e', 'degisiklik': son}, open(os.path.join(KOK, 'ciktilar/e4_gunluk.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('uygulandı', len(son))
