# -*- coding: utf-8 -*-
"""araf_kapanis.py — sûre 7 (A'râf) SÛRE SONU: kapanış bilançosu, çıpa tablosu, esmâ sûre profili, ilerleme.

Her sayı kayıttan koşulur (defter.json · esma_kayit.json · araf_kayit.py · cipa_tarama7_adaylari.json).
İlerleme: TAM sûreler (sûre 2 artık TAM; 2:1-20 terimi yok), elle artırma YOK.
Esmâ profili bir KAYITTIR: ön-kayıt (notlar/ONKAYIT_esma_katmanlari.md) H1-H4 testleri tam okuma
bitmeden koşulmaz; burada oran, eşik, p-değeri YOK.
"""
import json
from collections import Counter
import blok_bilanco
from araf_kayit import CIPA
import subprocess, sys
# SÛRE 7 (iskele_7): eski kayıt YOK. okuma_metni['7']'deki on eski blok özeti dizgesi ('1-20' … '181-206') içerik
# aynen '_eski_ozet' altına taşınır (sûre 2-6 kapanış emsali; silinen 0).
# BLOK_LISTESI_ELLE sûre sonunda elle doldurulur (uret_blok_7.BLOKLAR ile birebir).
# önkoşul: esmâ kaydı tüm bloklar için güncel (aday 1006 oturumundaki sıralama hatası dersi)
BLOK_LISTESI_ELLE = [(1, 5), (6, 10), (11, 13), (14, 18), (19, 21), (22, 25), (26, 27), (28, 30), (31, 34), (35, 37), (38, 41), (42, 43), (44, 47), (48, 51), (52, 53), (54, 56), (57, 58), (59, 64), (65, 69), (70, 72), (73, 75), (76, 79), (80, 84), (85, 87), (88, 89), (90, 93), (94, 96), (97, 102), (103, 108), (109, 116), (117, 126), (127, 129), (130, 133), (134, 137), (138, 141), (142, 143), (144, 147), (148, 150), (151, 154), (155, 156), (157, 158), (159, 162), (163, 165), (166, 168), (169, 171), (172, 174), (175, 177), (178, 179), (180, 186), (187, 188), (189, 193), (194, 198), (199, 202), (203, 206)]
S, N = 7, 206
for a, b in BLOK_LISTESI_ELLE:
    subprocess.run([sys.executable, 'esma_kayit.py', str(S), str(a), str(b)], check=True, stdout=subprocess.DEVNULL)

REPO = '/home/claude/repo/notlar/'
D = {tuple(r['k']): r for r in json.load(open('defter.json', encoding='utf-8'))}
B = [D[(S, n)] for n in range(1, N + 1)]
E = json.load(open('esma_kayit.json', encoding='utf-8'))
EK = [E['%d:%d' % (S, n)] for n in range(1, N + 1)]
T = json.load(open('cipa_tarama7_adaylari.json', encoding='utf-8'))
tar = [x['ayet'] for x in T if x['ayet'].startswith('%d:' % S)]
assert len(EK) == N, 'esmâ kaydı eksik — DUR'

yk = Counter(blok_bilanco.yildiz_kaynagi(r)['kaynak'] for r in B if r['yildiz2'])
uc = Counter(blok_bilanco.yildiz_kaynagi(r)['kaynak'] for r in B if r['yildiz2'] == 3)
def _kaynak_1001(r):
    # aday 1001: kırık yalnız diğer bileşenler 1,5'i geçmezse ★ verir; toplanmaz
    z = r['z2']; diger = {k: v for k, v in z.items() if k != 'kafiye_kirik' and v >= 1.5}
    if z.get('kafiye_kirik') and not diger: return 'kafiye'
    return blok_bilanco.yildiz_kaynagi(r)['kaynak']
yk_d = Counter(_kaynak_1001(r) for r in B if r['yildiz2'])
etiket_1001 = [r['k'][1] for r in B if r['yildiz2'] and _kaynak_1001(r) != blok_bilanco.yildiz_kaynagi(r)['kaynak']]
muhur = [n for n in range(1, N + 1) if EK[n - 1]['muhur']]
gecerli = [n for n in range(1, N + 1) if blok_bilanco._muhur_gecerli('%d:%d' % (S, n), EK[n - 1])]
ton_gecerli = Counter(EK[n - 1]['ton'] for n in gecerli)
fs = Counter(r['fs'][2] for r in B)

bil = {
 'etiket': 'TAM SAYIM — sûre 7, 206 ayet',
 'kelime_toplam': sum(r['n'] for r in B),
 'lafiz_token': sum(len(r['A']) for r in B), 'lafiz_ayet': sum(1 for r in B if r['A']),
 'rab_token': sum(len(r['R']) for r in B), 'rab_ayet': [r['k'][1] for r in B if r['R']],
 'A_R_orani': round(sum(len(r['A']) for r in B) / max(1, sum(len(r['R']) for r in B)), 2),
 'yildiz': {str(k): v for k, v in sorted(Counter(r['yildiz2'] for r in B).items())},
 'yildiz_kaynak_tum': dict(yk), 'yildiz_kaynak_duzeltilmis': dict(yk_d), 'etiket_1001_ayet': etiket_1001, 'ucyildiz_kaynak': dict(uc),
 'edilgen_ayet': sum(1 for r in B if r['pas']),
 'iltifat_ayet': [r['k'][1] for r in B if r['ilt']],
 'hapaks_ayet': [r['k'][1] for r in B if r['hapaks2']],
 'mm2_ayet': [r['k'][1] for r in B if r['mm2']],
 'fasila_sinif': dict(fs), 'kafiye_kirik': [r['k'][1] for r in B if r['z2'].get('kafiye_kirik')],
 'en_uzun': max(((r['n'], r['k'][1]) for r in B)),
 'en_uzun_esit': [r['k'][1] for r in B if r['n'] == max(x['n'] for x in B)],
 'en_kisa_esit': [r['k'][1] for r in B if r['n'] == min(x['n'] for x in B)],
 'say_isareti': {k: v for a, b in BLOK_LISTESI_ELLE for k, v in blok_bilanco.bilanco(S, a, b)['say_isareti'].items()},
}
cipa = {
 'isaretli': {str(k): v for k, v in sorted(CIPA.items())},
 'L4': [n for n, v in CIPA.items() if v.get('cipa')],
 'tarayici_v4_aday': tar,
 'anma': '%d/%d' % (sum(1 for n, v in CIPA.items() if v.get('cipa') and '%d:%d' % (S, n) in tar),
                    sum(1 for v in CIPA.values() if v.get('cipa'))),
 'kesinlik': '%d/%d' % (sum(1 for a in tar if CIPA.get(int(a.split(':')[1]), {}).get('cipa')), len(tar)),
}
esma = {
 'uyari': 'KAYIT — ölçüm değil. H1-H4 tam okuma bitince, global Bonferroni ile.',
 'sinif_oto': dict(Counter(x['sinif_oto'] for x in EK)),
 'sinif_el': dict(Counter(x['sinif_el'] for x in EK)),
 'esma_token_oto': sum(len(x['esma']) for x in EK),
 'esma_token_ilahi': sum(1 for x in EK for v in x['esma_el'].values() if v == 'ilahi'),
 'muhur_43': len(muhur), 'muhur_43_gecerli': len(gecerli), 'muhur_43_yanlis': sorted(set(muhur) - set(gecerli)),
 'ton_gecerli_muhur': dict(ton_gecerli),
 'bant': 'KAPI_KAPALI (§4.4, aday 435)',
}
if '--kuru' in sys.argv:
    print(json.dumps({'bilanco': bil, 'cipa': cipa, 'esma': esma}, ensure_ascii=False, indent=1)); sys.exit()
NOT = open('araf_kapanis_notu.txt', encoding='utf-8').read().strip()
KAP = {'_bilanco_sure': bil, '_cipa_tablosu_7': cipa, '_esma_profil_7': esma, '_kapanis_notu': NOT}

p = REPO + 'okuma_metni.json'
OM = json.load(open(p, encoding='utf-8'))
import re
ESKI = {k: OM[str(S)][k] for k in list(OM[str(S)]) if re.fullmatch(r'\d+-\d+', k)}
assert len(ESKI) == 10 and all(isinstance(v, str) for v in ESKI.values()), ('eski özet beklenmedik — DUR', list(ESKI))
for k in ESKI: del OM[str(S)][k]
OM[str(S)]['_eski_ozet'] = ESKI
kap = set()
for k in OM[str(S)]:
    m = re.fullmatch(r'%d:(\d+)(?:-(\d+))?' % S, k)
    if m: kap |= set(range(int(m[1]), int(m[2] or m[1]) + 1))
assert kap == set(range(1, N + 1)), 'sûre 7 kaydı eksik — DUR'
assert len([k for k in OM[str(S)] if not k.startswith('_')]) == N, 'sûre 7 anahtar sayısı — DUR'
OM[str(S)].update(KAP)
I = OM['ilerleme']
I['tam'] = sorted(set(I['tam']) | {S})
I['kismi'].pop(str(S), None)
I.get('bekleyen', {}).pop(str(S), None)
I['sikistirilmis'] = [x for x in I.get('sikistirilmis', []) if x != S]
okunan = sum(1 for r in D.values() if r['k'][0] in set(I['tam']))
I['okunan_ayet'] = okunan
I['korpus_yuzde'] = round(100 * okunan / len(D), 1)
I['not'] = "Sûre 1-7, 9-114 TAM. Devam: sûre 8'den."
I['son_oturum'] = 'OTURUM_PROMPT_sure7 (sûre 7 araf sonu)'
json.dump(OM, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, 'duzeltme_7.py'], check=True)

E['_profil_7'] = esma
json.dump(E, open('esma_kayit.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)

print(json.dumps({'bilanco': bil, 'cipa': cipa, 'esma': esma}, ensure_ascii=False, indent=1))
print('ilerleme:', okunan, '(%', I['korpus_yuzde'], ')  tam:', I['tam'][-3:])
