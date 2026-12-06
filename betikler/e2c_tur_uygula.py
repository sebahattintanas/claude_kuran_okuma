# -*- coding: utf-8 -*-
"""e2c_tur_uygula.py — md. 55p (kullanıcı "a"): E2 ek turunda iki kodlayıcının da aynı ayette önerdiği 20 meal değişikliği.
4:97 dışarıda (md. 55h: fail melekler → 'canını al-'). Uyum: ciktilar/e2c_uyum.json. Yalnız meal alanı."""
import os, json, collections, sys
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TUR = os.environ.get('TUR_DIZIN') or os.path.join(KOK, 'tablolar/e2c_tur/kaynak')
ld = lambda p: json.load(open(p, encoding='utf-8'))
A, B = {}, {}
for i in (1, 2): A.update(ld(f'{TUR}/parti_0{i}/cikti.json')); B.update(ld(f'{TUR}/ornek_{i}/cikti.json'))
K = sorted(A); po = sum(A[k]['karar'] == B[k]['karar'] for k in K) / len(K)
ca, cb = collections.Counter(A[k]['karar'] for k in K), collections.Counter(B[k]['karar'] for k in K)
pe = sum(ca[c] * cb[c] for c in set(ca) | set(cb)) / len(K) ** 2
ayr = [k for k in K if A[k]['karar'] != B[k]['karar']]
C = [('2:125', "Hani o Evi insanlar", "Hani o Beyt'i insanlar"), ('2:127', "İbrâhim Evin temellerini", "İbrâhim Beyt'in temellerini"),
     ('2:158', "Beyti hac", "Beyt'i hac"), ('3:97', "o evi haccetmesi", "o Beyt'i haccetmesi"),
     ('6:60', "belirlenmiş bir süre tamamlansın", "belirlenmiş bir ecel tamamlansın"),
     ('7:51', "bu günlerine kavuşmayı unuttukları", "bu günleriyle karşılaşmayı unuttukları"), ('2:252', "gönderilenlerdensin", "elçilerdensin"),
     ('10:83', "haddi aşanlardandı", "aşırı gidenlerdendi"), ('7:145', "onları kuvvetle al", "onları sıkıca tut"),
     ('6:65', "tattırmaya kadirdir", "tattırmaya gücü yetendir"), ('36:81', "yaratmaya kadir değil mi", "yaratmaya gücü yeten değil mi"),
     ('7:126', "canımızı müslümanlar olarak al", "bizi müslümanlar olarak vefat ettir"), ('7:128', "dilediğine miras bırakır", "dilediğine miras kılar"),
     ('35:32', "miras bıraktık", "miras kıldık"), ('19:63', "mîras vereceğimiz", "miras kılacağımız"), ('2:40', "nimetimi anın", "nimetimi hatırlayın"),
     ('2:47', "kıldığımı anın", "kıldığımı hatırlayın"), ('7:157', "olan zincirleri", "olan demir halkaları"), ('6:65', "gruplar hâlinde", "bölük bölük"),
     ('19:69', "her gruptan", "her bölükten"), ('15:10', "öncekilerin hizipleri", "öncekilerin bölükleri")]
p = os.path.join(KOK, 'notlar/okuma_metni.json'); OM = ld(p); log = []
for a, e, y in C:
    v = OM[a.split(':')[0]][a]; assert v['meal'].count(e) == 1, (a, e); v['meal'] = v['meal'].replace(e, y); log.append({'ayet': a, 'eski': e, 'yeni': y})
U = {'karar': 'KARARLAR md. 55p', 'oge': len(K), 'uyum': po, 'kappa': (po - pe) / (1 - pe), 'dagilim_A': dict(ca), 'dagilim_B': dict(cb),
     'ayrisan': ayr, 'uygulanan': len(log), 'disarida': {'4:97': "md. 55h: fail melekler → 'canını al-'"}}
json.dump(U, open(os.path.join(KOK, 'ciktilar/e2c_uyum.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'_meta': U, 'degisiklik': log}, open(os.path.join(KOK, 'tablolar/e2c_meal_kararlari.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if '--uygula' in sys.argv: open(p, 'w', encoding='utf-8').write(json.dumps(OM, ensure_ascii=False, separators=(',', ':')))
print(len(log), 'değişiklik; κ', round(U['kappa'], 3), 'ayrışan', ayr)
