# -*- coding: utf-8 -*-
"""e_denetim_inan.py — md. 55q (kullanıcı "b"): 55g yayılımının dışında kalan أمن kayıtları (مؤمنة, إيمان). Ad kullanımı (مؤمن / مؤمنة)
'mü'min', fiil / masdar 'iman et-'. 9:71 'Mümin' → 'Mü'min' (yazım; öbür 'mümin' yazımları ayrı karar). Yalnız meal alanı."""
import json, sys, os
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = {'47:19': [("inanan erkekler ve inanan kadınlar", "mü'min erkekler ve mü'min kadınlar")],
     '48:5': [("İnanan erkekleri ve inanan kadınları", "Mü'min erkekleri ve mü'min kadınları")],
     '48:25': [("inanan erkekler ve inanan kadınlar", "mü'min erkekler ve mü'min kadınlar")],
     '57:12': [("inanan erkekleri ve inanan kadınları", "mü'min erkekleri ve mü'min kadınları")],
     '60:10': [("Ey inananlar! İnanan kadınlar", "Ey iman edenler! Mü'min kadınlar"), ("Onların inanan kadınlar olduğunu", "Onların mü'min kadınlar olduğunu")],
     '60:12': [("İnanan kadınlar sana gelip", "Mü'min kadınlar sana gelip")],
     '66:5': [("teslim olan, inanan,", "teslim olan, mü'min,")],
     '71:28': [("evime inanmış olarak gireni, inanan erkekleri ve inanan kadınları", "evime mü'min olarak gireni, mü'min erkekleri ve mü'min kadınları")],
     '85:10': [("İnanan erkekleri ve inanan kadınları", "Mü'min erkekleri ve mü'min kadınları")],
     '5:5': [("İnanan kadınlardan", "Mü'min kadınlardan")],
     '3:86': [("İnandıktan,", "İman ettikten,")],
     '3:90': [("İnandıktan sonra", "İman ettikten sonra")],
     '9:71': [("Mümin erkekler ve mümin kadınlar", "Mü'min erkekler ve mü'min kadınlar")]}
p = os.path.join(KOK, 'notlar/okuma_metni.json'); om = json.load(open(p, encoding='utf-8')); log = []
for k, R in D.items():
    v = om[k.split(':')[0]][k]
    for a, b in R:
        assert v['meal'].count(a) == 1, (k, a); v['meal'] = v['meal'].replace(a, b); log.append({'ayet': k, 'eski': a, 'yeni': b})
json.dump({'_meta': {'karar': 'KARARLAR md. 55q'}, 'degisiklik': log}, open(os.path.join(KOK, 'tablolar/e_denetim_inan.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if '--yaz' in sys.argv: open(p, 'w', encoding='utf-8').write(json.dumps(om, ensure_ascii=False, separators=(',', ':')))
print(len(log), 'değişiklik', len(D), 'ayet')
