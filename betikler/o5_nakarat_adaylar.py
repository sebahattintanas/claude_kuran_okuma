# -*- coding: utf-8 -*-
"""o5_nakarat_adaylar.py — O5/5: aday 700 / 739 / 771 / 779 / 781 sayılarının yeni alanlarla yeniden hesabı
(KARARLAR md. 54i, 2026-12-06, kullanıcı "A"). Eski sayılar korunur; yeniler adaylara 'O5_yeni_alanlar' alanı olarak yazılır.
Yeni alanlar: nakarat3 (defter, 'tam'), esit2 (defter), esmâ = e_el 'ilahi' (esma_el.KARAR), mühür = Ek B kuralı
(son üç içerik ismi içinde set lemması + e_el ilahi; ek435_B.py §2 ile birebir). Yıldız sayıları md. 54d gereği kanıt değil.
Çalıştırma: cwd = modül girdilerinin (morph.txt vb.) durduğu çalışma dizini (ör. /home/claude/calisma). md. 55o: modüller ve REPO artık
betiğin yerinden bulunur; esma_suzgec / esma_el cwd'den göreli dosya okuduğu için cwd koşulu sürer (bilinen sınır)."""
import os, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # md. 55o: modüller betikler/ içinde (calisma kopyalarıyla birebir)
import esma_suzgec as z, esma_el
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # md. 55o: sabit yol kaldırıldı
ISLEV7 = {'PRON', 'DEM', 'REL', 'T', 'LOC', 'COND', 'INTG'}
MUHUR = collections.defaultdict(list)
for (s, a), ay in z.W.items():
    ic = []
    for w in sorted(ay):
        for t, f in ay[w]:
            if t != 'N': continue
            L = z.lem(f)
            if L and not (set(f) & ISLEV7) and (any(x.startswith('ROOT:') for x in f) or 'PN' in f): ic.append((w, L))
    for w, L in ic[-3:]:
        if L in z.SET and esma_el.KARAR.get('%d:%d:%d' % (s, a, w)) == 'ilahi': MUHUR[(s, a)].append(L)
assert len(MUHUR) == 636 and sum(map(len, MUHUR.values())) == 987
ILAHI = collections.Counter(tuple(map(int, k.split(':')[:2])) for k, v in esma_el.KARAR.items() if v == 'ilahi')
D = {tuple(r['k']): r for r in json.load(open(os.path.join(REPO, 'ciktilar/defter.json'), encoding='utf-8'))}
def sure(s):
    ks = [k for k in D if k[0] == s]
    nak = [k for k in ks if any(x[2] == 'tam' for x in D[k].get('nakarat3') or [])]
    kume = collections.Counter(x[0] for k in ks for x in (D[k].get('nakarat3') or []) if x[2] == 'tam')
    return {'ayet': len(ks), 'nakarat3_tam_ayet': len(nak), 'nakarat3_kume': len(kume),
            'esit2_dolu_ayet': sum(1 for k in ks if D[k].get('esit2')),
            'esma_e_el_ilahi_token': sum(ILAHI[k] for k in ks),
            'muhur_e_el_ayet': sum(1 for k in ks if k in MUHUR),
            'muhur_cift': dict(collections.Counter('|'.join(MUHUR[k]) for k in ks if k in MUHUR))}
S26, S27 = sure(26), sure(27)
T8 = [(26, a) for a in (8, 67, 103, 121, 174, 190)]; T9 = [(26, a) for a in (9, 68, 104, 122, 140, 159, 175, 191)]
R = {'700': {'26:8_tipi_ilahi_token': sum(ILAHI[k] for k in T8), '26:8_tipi_muhur_ayet': sum(1 for k in T8 if k in MUHUR),
             '26:9_tipi_ilahi_token': sum(ILAHI[k] for k in T9), '26:9_tipi_muhur_ayet': sum(1 for k in T9 if k in MUHUR)},
     '739': {'sure26': {k: S26[k] for k in ('nakarat3_tam_ayet', 'nakarat3_kume')}},
     '771': {'sure26_muhur_ayet': S26['muhur_e_el_ayet'], 'cift': S26['muhur_cift'], '26:217': MUHUR.get((26, 217)), '26:220': MUHUR.get((26, 220))},
     '779': {'sure26': S26},
     '781': {'sure27': S27, 'sure26': S26}}
json.dump(R, open(os.path.join(REPO, 'ciktilar/o5_nakarat_adaylar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(R, ensure_ascii=False, indent=1))
