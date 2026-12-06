# -*- coding: utf-8 -*-
"""o2_rab_gonderge.py — O2: 'rabb' lemmasının gönderge alanı (KARARLAR md. 54c, 2026-12-06, kullanıcı "C").
Dondurulmuş Rab tanımı (LEM رَبّ, 975 token) DEĞİŞMEZ; bu yeni alan yalnız duyarlılık kolu içindir.
Ön tarama (elle, bağlam): efendi 3 · tartışmalı 2 · sahte rab (erbâb) 4 · rablik iddiası 1; kalan 965 'allah'.
Örneklem denetimi: kalan 965'ten 100 token (seed 20261206) elle okunur → ciktilar/o2_rab_orneklem.txt;
Allah dışı gönderge çıkarsa ajan turuna geçilir (karar md. 54c).
Çıktı: tablolar/rab_gonderge.json"""
import os, json, random, re
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EL = {'12:41:6': ('efendi', 'saki efendisine şarap sunar'),
      '12:42:9': ('efendi', "'beni efendinin yanında an'"),
      '12:50:11': ('efendi', "'efendine dön'"),
      '12:23:17': ('tartismali', "'innehû rabbî ahsene mesvâye' — Allah ya da Azîz"),
      '12:42:13': ('tartismali', "'zikra rabbihî' — unutan Yûsuf ise Allah, saki ise efendi"),
      '3:64:22': ('sahte_rab', 'erbâb'), '3:80:7': ('sahte_rab', 'erbâb'), '9:31:4': ('sahte_rab', 'erbâb'),
      '12:39:3': ('sahte_rab', 'erbâb'), '79:24:3': ('iddia', "Firavun: 'enâ rabbukumu'l-a'lâ'")}
tok = []
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if 'LEM:رَبّ|' in p[3] or p[3].endswith('LEM:رَبّ'):
        k = ':'.join(p[0].split(':')[:3])
        if k not in [t[0] for t in tok[-1:]]: tok.append((k, p[1]))
assert len(tok) == 975, len(tok)
assert all(k in dict(tok) for k in EL), [k for k in EL if k not in dict(tok)]
T = {'_meta': {'karar': 'KARARLAR md. 54c', 'tarih': '2026-12-06', 'tanim': 'gönderge: allah / efendi / sahte_rab / iddia / tartismali',
               'not': 'Dondurulmuş r tanımı değişmez; duyarlılık kolu: allah dışı 8 hariç, tartışmalı 2 iki yönde.'}}
for k, f in tok:
    T[k] = {'gonderge': EL[k][0], 'not': EL[k][1]} if k in EL else {'gonderge': 'allah', 'kaynak': 'ön tarama'}
kalan = [k for k, _ in tok if k not in EL]
orn = sorted(random.Random(20261206).sample(kalan, 100), key=lambda k: tuple(map(int, k.split(':'))))
T['_meta']['orneklem'] = orn
json.dump(T, open(os.path.join(KOK, 'tablolar/rab_gonderge.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
veri = json.load(open(os.path.join(KOK, 'veri/kuran_veri.json'), encoding='utf-8'))
print(len(tok), 'token;', len(EL), 'el;', len(kalan), 'kalan; örneklem', len(orn))
print('\n'.join(orn))
