# sûre 8 blok 23 ARIZA oluşturucusu — sûre 8 blok 22 üreticisinden (b22/yap/ariza_yap.py); bölüm 9 açılışı, BEK bekleyen_ariza_8_b22.txt'ten
import re
src = open('/home/claude/b22/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_23.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {64: {5: "'ve meni'"}, 65: {14: "'ve in'"}, 66: {5: "'ve 'alime'", 9: "'fe-in'", 16: "'ve in'", 24: "'ve'llâhu'"}}
sys.path.insert(0, '/home/claude/b23/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b23/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 22 (8:61-63) ARIZA oluşturucu — bölüm 8-3', '# sûre 8 blok 23 (8:64-66) ARIZA oluşturucu — bölüm 9-1'), ('/home/claude/b22/', '/home/claude/b23/'),
     ("es_edat.py', '22'", "es_edat.py', '23'"), ('range(1, 23)', 'range(1, 24)'),
     ("'--plan', '22', '--numarasiz')", "'--plan', '23', '--numarasiz')"),
     ('ariza_8_61_63', 'ariza_8_64_66'), ('bag_8_61_63', 'bag_8_64_66'), ("'61', '63', '22'", "'64', '66', '23'"), ("'61', '63'", "'64', '66'"),
     ("_ON = {'8:61', '8:62', '8:63'}", "_ON = {'8:64', '8:65', '8:66'}"), ('range(61, 64)', 'range(64, 67)'), ('(61, 63)', '(64, 66)'),
     ('bekleyen_ariza_8_b19.txt', 'bekleyen_ariza_8_b22.txt'), ('geriye_donuk_8_b19k.txt', 'geriye_donuk_8_b22k.txt'),
     ("BOL = \"'Ahdi bozanlar; kuvvet hazırlığı; barışa yönelme'\"", "BOL = \"'Sayı oranı; esirler'\""),
     ('for _n in range(7, 64):', 'for _n in range(7, 65):'),
     ("B60, B61, B62, B63 = [_R['B%d' % _n].splitlines() for _n in range(6, 64)]", "B60, B61, B62, B63, B64 = [_R['B%d' % _n].splitlines() for _n in range(6, 65)]"),
     ("'B63_HEPSI': (B63[-1] if B63 else '?'),", "'B63_HEPSI': (B63[-1] if B63 else '?'), 'B64_HEPSI': (B64[-1] if B64 else '?'),"),
     ("B60, B61, B62, B63): print(", "B60, B61, B62, B63, B64): print("),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:65 kök قتل ('l-qitâli' 6. kelime — savaş): tetik listesinde yok; 8:65 kök مأي ('mi'eteyni' 13. kelime — iki yüz): tetik listesinde yok; 8:65 kök مأي ('mi'etun' 17. kelime — yüz): tetik listesinde yok; 8:66 kök أون ('el-âne' 1. kelime — şimdi; morph T): tetik listesinde yok; 8:66 kök مأي ('mi'etun' 12. kelime — yüz): tetik listesinde yok; 8:66 kök مأي ('mi'eteyni' 15. kelime — iki yüz): tetik listesinde yok; 8:66 kök أذن ('bi-izni' 22. kelime — izin): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23'):", out)
for l in out.split('\n'):
    for bad in ('b22/', "'22'", '8_61_63'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b23/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
