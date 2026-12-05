# -*- coding: utf-8 -*-
"""nakarat_katmani.py — nakarat AYRI KATEGORİ (kullanıcı kararı md. 25; ön-kayıt §8.14-1; denetim 5 seçenek S1).
Hiçbir ayet silinmez: her ayete bayrak + öbek kimliği yazılır. cwd = calisma.
S1: defter `nakarat3` (ya da `nakarat2`) alanında türü 'tam' olan kalıp = ayet nakaratı. Öbek = (sûre, kalıp).
Temsilci = öbeğin sûredeki İLK 'tam' ayeti; ötekiler 'tekrar' (ana analizde çıkar). 'son geçiş temsilci' duyarlılık için ayrıca yazılır.
Çıktılar: nakarat_katmani.json, muhur_formulleri.json (betimleme)."""
import json, collections, sys
sys.path.insert(0, '.')
import esma_suzgec as z, esma_el
D = json.load(open('defter.json', encoding='utf-8')); L = D if isinstance(D, list) else D.get('ayetler', list(D.values()))
AY = sorted((r for r in L if isinstance(r, dict) and 'k' in r), key=lambda r: tuple(r['k']))
assert len(AY) == 6236
def katman(alan):
    obek = collections.OrderedDict()
    for r in AY:
        s, a = r['k']
        for kalip, say, tur in r.get(alan, []):
            if tur == 'tam': obek.setdefault((s, kalip), []).append(a)
    ayet = {}
    for (s, kalip), v in obek.items():
        if len(v) < 2: continue                     # 'tam' kalıp sûrede tek ayette tam ise öbek değildir (öteki geçişleri ayet içi)
        for a in v:
            e = ayet.setdefault('%d:%d' % (s, a), dict(obek=[], rol_ilk='temsilci', rol_son='temsilci'))
            e['obek'].append('%d|%s' % (s, kalip))
            if a != v[0]: e['rol_ilk'] = 'tekrar'
            if a != v[-1]: e['rol_son'] = 'tekrar'
    return ayet, {'%d|%s' % k: v for k, v in obek.items() if len(v) > 1}
ZAM = {'PRON', 'DEM', 'REL', 'T', 'LOC', 'COND', 'INTG'}
def son3(s, a):
    ic = [(w, z.lem(f)) for w, g in sorted(z.W[(s, a)].items()) for t, f in g if t == 'N' and z.lem(f) and not (set(f) & ZAM) and (any(x.startswith('ROOT:') for x in f) or 'PN' in f)]
    return ic[-3:]
def formul(s, a): return tuple(L for w, L in son3(s, a) if L in z.SET and esma_el.KARAR.get('%d:%d:%d' % (s, a, w)) == 'ilahi')
out = {}
for alan in ('nakarat3', 'nakarat2'):
    ayet, obek = katman(alan)
    tek = [k for k, e in ayet.items() if e['rol_ilk'] == 'tekrar']
    mu = sum(bool(formul(*map(int, k.split(':')))) for k in tek)
    out[alan] = dict(ayet=ayet, obek=obek, sayim=dict(obek=len(obek), ayet=len(ayet), tekrar_ilk=len(tek), tekrar_son=sum(e['rol_son'] == 'tekrar' for e in ayet.values()), tekrar_muhurlu=mu))
    print(alan, out[alan]['sayim'], collections.Counter(int(k.split(':')[0]) for k in tek).most_common(8))
json.dump(dict(_meta=dict(tanim="S1: nakarat alanında tür 'tam'; öbek = (sûre, kalıp), en az 2 'tam' ayet; temsilci = ilk 'tam' ayet", uyari='Ayet silinmez; ana analizde rol_ilk = tekrar olanlar çıkar.'), **out),
          open('nakarat_katmani.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# mühür formülleri (betimleme)
ton = json.load(open('esma_ton.json', encoding='utf-8'))['tablo']
F = collections.defaultdict(list)
for (s, a) in sorted(z.W):
    f = formul(s, a)
    if f: F[f].append((s, a))
tab = []
for f, v in F.items():
    ss = collections.Counter(s for s, a in v)
    tab.append(dict(formul=list(f), ad=[ton.get(L, {}).get('ad', '?') for L in f], ton=[ton.get(L, {}).get('ton', '?') for L in f], ayet=len(v), sure=len(ss),
                    sure_ici_yinelenen_ayet=sum(n for n in ss.values() if n > 1), en_cok=[[s, n] for s, n in ss.most_common(3)], ayetler=['%d:%d' % k for k in v]))
tab.sort(key=lambda x: -x['ayet'])
json.dump(dict(_meta=dict(tanim='mühür formülü = ayetin son üç içerik lemmasındaki ilâhî (e_el) esmâ lemmalarının sıralı dizisi', muhurlu_ayet=sum(len(v) for v in F.values()), formul=len(F),
                          sure_ici_yinelenen_ayet=sum(x['sure_ici_yinelenen_ayet'] for x in tab)), tablo=tab), open('muhur_formulleri.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('mühürlü %d · formül %d · sûre içi yinelenen %d' % (sum(len(v) for v in F.values()), len(F), sum(x['sure_ici_yinelenen_ayet'] for x in tab)))
for x in tab[:12]: print('  %-28s ayet %3d · sûre %2d · sûre içi yinelenen %3d' % (' + '.join(x['ad']), x['ayet'], x['sure'], x['sure_ici_yinelenen_ayet']))
