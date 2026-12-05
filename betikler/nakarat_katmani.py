# -*- coding: utf-8 -*-
"""nakarat_katmani.py — nakarat AYRI KATEGORİ (kullanıcı kararı md. 25; ön-kayıt §8.14-1; denetim 5 seçenek S1).
Hiçbir ayet silinmez: her ayete bayrak + öbek kimliği yazılır. cwd = calisma.
S1, denetçi okuması (ön-kayıt §8.14-1a; md. 28b): defter `nakarat3` (ya da `nakarat2`) alanında 'tam' türü kalıbı sûrede
DAHA ÖNCE herhangi bir türde ('ic' dahil) geçmiş ayet = tekrar (ana analizde çıkar). Öbek = (sûre, kalıp). Temsilci = kalıbın
sûredeki ilk geçtiği ayet. Son geçiş kolu: 'tam' kalıbı sûrede daha SONRA geçen ayet çıkar.
Çıktılar: nakarat_katmani.json, muhur_formulleri.json (betimleme)."""
import json, collections, sys
sys.path.insert(0, '.')
import esma_suzgec as z, esma_el
D = json.load(open('defter.json', encoding='utf-8')); L = D if isinstance(D, list) else D.get('ayetler', list(D.values()))
AY = sorted((r for r in L if isinstance(r, dict) and 'k' in r), key=lambda r: tuple(r['k']))
assert len(AY) == 6236
def katman(alan):
    """Denetçinin S1 okuması (kullanıcı kararı md. 28b): 'tam' türü kalıbı sûrede DAHA ÖNCE (herhangi bir türde, 'ic' dahil)
    geçmiş olan ayet = tekrar (ana analizde çıkar). Öbek = (sûre, kalıp); temsilci = kalıbın sûredeki ilk geçtiği ayet
    (kalıp orada ayetin bir parçası olabilir: rol 'temsilci_ic'). Son geçiş kolu: 'tam' kalıbı sûrede DAHA SONRA geçen ayet çıkar."""
    gecis = collections.OrderedDict()                 # (sûre, kalıp) -> [(ayet, tür)]
    for r in AY:
        s, a = r['k']
        for kalip, say, tur in r.get(alan, []): gecis.setdefault((s, kalip), []).append((a, tur))
    ayet = {}; obek = {}
    for (s, kalip), v in gecis.items():
        tamlar = [a for a, tur in v if tur == 'tam']
        if not tamlar or len(v) < 2: continue
        kid = '%d|%s' % (s, kalip); ilk, son = v[0][0], v[-1][0]
        obek[kid] = dict(gecisler=[[a, tur] for a, tur in v])
        for a, tur in v:
            e = ayet.setdefault('%d:%d' % (s, a), dict(obek=[], rol_ilk='temsilci', rol_son='temsilci'))
            e['obek'].append(kid)
            if tur == 'tam':
                if a != ilk: e['rol_ilk'] = 'tekrar'
                if a != son: e['rol_son'] = 'tekrar'
            else:
                for rol in ('rol_ilk', 'rol_son'):
                    if e[rol] == 'temsilci': e[rol] = 'temsilci_ic' if a == (ilk if rol == 'rol_ilk' else son) else 'ic_gecis'
    return ayet, obek
ZAM = {'PRON', 'DEM', 'REL', 'T', 'LOC', 'COND', 'INTG'}
def son3(s, a):
    ic = [(w, z.lem(f)) for w, g in sorted(z.W[(s, a)].items()) for t, f in g if t == 'N' and z.lem(f) and not (set(f) & ZAM) and (any(x.startswith('ROOT:') for x in f) or 'PN' in f)]
    return ic[-3:]
def formul(s, a): return tuple(L for w, L in son3(s, a) if L in z.SET and esma_el.KARAR.get('%d:%d:%d' % (s, a, w)) == 'ilahi')
out = {}
for alan in ('nakarat3', 'nakarat2'):
    ayet, obek = katman(alan)
    tek = [k for k, e in ayet.items() if e['rol_ilk'] == 'tekrar']
    dil = collections.Counter()
    for k in tek:
        s, a = map(int, k.split(':')); n = max(x for (ss, x) in z.W if ss == s); dil[-(-3 * a // n)] += 1
    mu = sum(bool(formul(*map(int, k.split(':')))) for k in tek)
    out[alan] = dict(ayet=ayet, obek=obek, sayim=dict(obek=len(obek), ayet=len(ayet), tekrar_ilk=len(tek), tekrar_son=sum(e['rol_son'] == 'tekrar' for e in ayet.values()), tekrar_muhurlu=mu, tekrar_konum_bas_orta_son=[dil[1], dil[2], dil[3]]))
    print(alan, out[alan]['sayim'], collections.Counter(int(k.split(':')[0]) for k in tek).most_common(8))
json.dump(dict(_meta=dict(tanim="S1 (denetçi okuması): 'tam' türü kalıbı sûrede daha önce herhangi bir türde geçmiş ayet = tekrar; temsilci = kalıbın ilk geçtiği ayet", uyari='Ayet silinmez; ana analizde rol_ilk = tekrar olanlar çıkar.'), **out),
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
