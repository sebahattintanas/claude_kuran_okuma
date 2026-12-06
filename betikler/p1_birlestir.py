# -*- coding: utf-8 -*-
"""p1_birlestir.py — tanrısal 1P işaret turu: 25 işaretçi + 4 uyum çıktısının birleştirilmesi, eksik kayıt kontrolü ve
Cohen κ (KARARLAR md. 45g; PROTOKOL_1P_isaret.md). Girdi: /home/claude/p1_tur/*/cikti.json, calisma/p1/*.json.
Çıktı: tablolar/p1_isaret.json (birleşik kararlar + nihai çapa durumu), ciktilar/p1_uyum.json (κ, karışıklık, anlaşmazlıklar)."""
import json, glob, os, collections, hashlib

TUR = '/home/claude/p1_tur/'; P1 = '/home/claude/calisma/p1/'; K = '/home/claude/k/'
def oku(p): return json.load(open(p, encoding='utf-8'))
def beklenen(f):                                         # (ayet, kelime) -> None
    return {(x['ayet'], str(w['kelime'])) for x in oku(f)['ayetler'] for w in x['birinci_sahis']}

hata = []; isaret = {}; kaynak = {}
for d in sorted(glob.glob(TUR + 'parti_*')):
    ad = os.path.basename(d); c = oku(d + '/cikti.json'); bek = beklenen(P1 + ad + '.json')
    gel = {(a, str(w)): v for a, ws in c['kararlar'].items() for w, v in ws.items()}
    if set(gel) != bek: hata.append((ad, 'eksik', len(bek - set(gel)), 'fazla', len(set(gel) - bek)))
    for k, v in gel.items():
        if v.get('karar') not in ('T', 'D', 'B') or v.get('kural') not in range(6): hata.append((ad, k, v))
        isaret[k] = v; kaynak[k] = ad
uyum = {}
for d in sorted(glob.glob(TUR + 'ornek_*')):
    ad = os.path.basename(d); c = oku(d + '/cikti.json'); bek = beklenen(P1 + ad + '.json')
    gel = {(a, str(w)): v for a, ws in c['kararlar'].items() for w, v in ws.items()}
    if set(gel) != bek: hata.append((ad, 'eksik', len(bek - set(gel)), 'fazla', len(set(gel) - bek)))
    for k, v in gel.items():
        if v.get('karar') not in ('T', 'D', 'B') or v.get('kural') not in range(6): hata.append((ad, k, v))
        uyum[k] = v
assert len(isaret) == 4877, len(isaret)
assert len(uyum) == 762, len(uyum)
assert set(uyum) <= set(isaret)

# Cohen κ (kelime düzeyi; T/D/B)
L = ['T', 'D', 'B']; M = collections.Counter(); n = 0
for k, v in uyum.items(): M[(isaret[k]['karar'], v['karar'])] += 1; n += 1
po = sum(M[(a, a)] for a in L) / n
pa = {a: sum(M[(a, b)] for b in L) / n for a in L}; pb = {b: sum(M[(a, b)] for a in L) / n for b in L}
pe = sum(pa[a] * pb[a] for a in L); kappa = (po - pe) / (1 - pe)
anlasmaz = sorted([k for k, v in uyum.items() if v['karar'] != isaret[k]['karar']], key=lambda k: tuple(map(int, k[0].split(':'))) + (int(k[1]),))

# nihai: örneklemdeki anlaşmazlık -> B (45g); ayette en az bir B -> ayet K1-K3'ten çıkar (45c)
nihai = {k: ('B' if k in uyum and uyum[k]['karar'] != v['karar'] else v['karar']) for k, v in isaret.items()}
ayet_B = sorted({k[0] for k, v in nihai.items() if v == 'B'}, key=lambda a: tuple(map(int, a.split(':'))))
T_capa = sorted([k for k, v in nihai.items() if v == 'T' and k[0] not in ayet_B], key=lambda k: tuple(map(int, k[0].split(':'))) + (int(k[1]),))
say = collections.Counter(v['karar'] for v in isaret.values()); say_n = collections.Counter(nihai.values())
kural = collections.Counter((v['karar'], v['kural']) for v in isaret.values())

os.makedirs(K + 'tablolar', exist_ok=True); os.makedirs(K + 'ciktilar', exist_ok=True)
json.dump(dict(tanim='PROTOKOL_1P_isaret.md; KARARLAR md. 45-46', kayit=len(isaret),
               isaretci={'%s|%s' % k: dict(v, parti=kaynak[k]) for k, v in isaret.items()},
               uyum={'%s|%s' % k: v for k, v in uyum.items()},
               nihai={'%s|%s' % k: v for k, v in nihai.items()}, ayet_disi=ayet_B,
               tanrisal_1p_capa=['%s|%s' % k for k in T_capa]),
          open(K + 'tablolar/p1_isaret.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(dict(kappa=round(kappa, 4), esik=0.80, gecerli=kappa >= 0.80, n_kelime=n, po=round(po, 4), pe=round(pe, 4),
               karisiklik={'%s>%s' % k: c for k, c in sorted(M.items())}, anlasmazlik=len(anlasmaz),
               anlasmazliklar=[dict(ayet=a, kelime=w, isaretci=isaret[(a, w)], uyum=uyum[(a, w)]) for a, w in anlasmaz],
               hata=hata, isaretci_say=dict(say), nihai_say=dict(say_n), ayet_disi=len(ayet_B), capa_T=len(T_capa),
               kural={'%s%d' % k: c for k, c in sorted(kural.items())}),
          open(K + 'ciktilar/p1_uyum.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('hata', hata)
print('işaretçi', dict(say), '· uyum örneklemi', n, 'kelime')
print('κ = %.4f (po %.4f, pe %.4f) · eşik 0,80 → %s' % (kappa, po, pe, 'GEÇERLİ' if kappa >= 0.80 else 'GEÇERSİZ'))
print('karışıklık (işaretçi>uyum):', {'%s>%s' % k: c for k, c in sorted(M.items())})
print('anlaşmazlık', len(anlasmaz), '· nihai', dict(say_n), '· ölçüm dışı ayet', len(ayet_B), '· tanrısal 1P çapa kelime', len(T_capa))
