# -*- coding: utf-8 -*-
"""o1_esma_eksen.py — O1 kapanış ölçümü (KARARLAR md. 54b, 2026-12-06, kullanıcı "B"). KEŞİF / BULAŞMALI.
'Esmâ katmanı eksen-nötr' iddiasının (kaynağı bulunamadı) yerine: esmâ tokenlerinin lafza mesafesi, konum-eşli null
(o4_kalan_konum_esli.py ile aynı prosedür), üç küme:
  eski  = esma_kayit 'esma' alanı (lemma eşlemesi, bağlamsız — eski esma_listesi tanımı)
  ilahi = esma_el 'ilahi' (e_el, el kararı)        degil = esma_el 'degil'
DÖNGÜSELLİK UYARISI: e_el kararları gönderge okunarak verildi; ilâhî esmânın lafza yakınlığı kısmen tanımdan gelebilir.
Çıktı: ciktilar/o1_esma_eksen.json"""
import os, sys, json, math, random, tempfile
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEC = tempfile.mkdtemp(prefix='o4_')
for ad, yol in [('morph.txt', 'veri/morph.txt'), ('kok_anlam_tablosu.json', 'tablolar/kok_anlam_tablosu.json'),
                ('kok_anlam_istisna.json', 'tablolar/kok_anlam_istisna.json')]:
    os.symlink(os.path.join(KOK, yol), os.path.join(GEC, ad))
os.chdir(GEC); sys.path.insert(0, os.path.join(KOK, 'betikler'))
import dikey_oku as D
from collections import Counter

DENEME, SEED = 2000, 0
ak, allah = D._akis()
D._konum_hazirla()
N = len(ak)

def konum_esli_idx(idx):
    """anlamlilik_konum_esli ile birebir aynı prosedür, verilen indeks kümesi için (hapaks kümesi)."""
    idx = [ti for ti in idx if ti in D._MESAFE]
    med = lambda ii: sorted(D._MESAFE[t] for t in ii)[len(ii) // 2]
    gm = med(idx); profil = Counter(min(D._N_DILIM - 1, ti * D._N_DILIM // N) for ti in idx)
    rnd = random.Random(SEED); dag = []
    for _ in range(DENEME):
        orn = []
        for d, n in profil.items():
            h = D._DILIM_HAVUZ[d]; orn.extend(rnd.sample(h, n) if n <= len(h) else h)
        dag.append(med(orn))
    dag.sort(); nm = dag[len(dag) // 2]; yon = 'yakin' if gm < nm else 'uzak'
    p = (sum(x <= gm for x in dag) if yon == 'yakin' else sum(x >= gm for x in dag)) / len(dag)
    return {'medyan': gm, 'p': round(p, 5), 'yon': yon, 'anlamli': p < 0.05, 'gecis': len(idx), 'null_medyan_medyani': nm}


k = json.load(open(os.path.join(KOK, 'tablolar/esma_kayit.json'), encoding='utf-8'))
wid2i = {x['wid']: x['i'] for x in ak}
eski, ilahi, degil, kayip = [], [], [], 0
for ay, r in k.items():
    if ay.startswith('_'): continue
    s_, a_ = map(int, ay.split(':'))
    for w, _ in r.get('esma', []):
        i = wid2i.get((s_, a_, int(w)))
        if i is None: kayip += 1
        else: eski.append(i)
    for key, v in r.get('esma_el', {}).items():
        s2, a2, w2 = map(int, key.split(':')); i = wid2i.get((s2, a2, w2))
        if i is None: kayip += 1; continue
        (ilahi if v == 'ilahi' else degil if v == 'degil' else []).append(i)
R = {'tarih': '2026-12-06', 'karar': 'KARARLAR md. 54b', 'statu': 'keşif / bulaşmalı — ön-kayıtlı değil',
     'arac': 'konum-eşli null, %d dilim, %d deneme, seed %d' % (D._N_DILIM, DENEME, SEED),
     'dongusellik': 'e_el ilâhî kararları gönderge okunarak verildi; lafza yakınlık kısmen tanımdan gelebilir.',
     'eslesmeyen_token': kayip,
     'eski_lemma_tumu': konum_esli_idx(eski), 'e_el_ilahi': konum_esli_idx(ilahi), 'e_el_degil': konum_esli_idx(degil)}
yol = os.path.join(KOK, 'ciktilar/o1_esma_eksen.json')
json.dump(R, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(R, ensure_ascii=False, indent=1))
