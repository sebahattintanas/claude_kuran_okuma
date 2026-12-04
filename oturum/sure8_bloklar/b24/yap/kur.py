# sûre 8 blok 24 ARIZA oluşturucusu — sûre 8 blok 23 üreticisinden (b23/yap/ariza_yap.py); bölüm 9-2, BEK bekleyen_ariza_8_b22.txt'ten
import re
src = open('/home/claude/b23/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_24.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {67: {15: "'ve'llâhu'", 18: "'ve'llâhu'"}, 68: {}, 69: {1: "'fe-kulû'", 6: "'ve'ttequ'"}}
sys.path.insert(0, '/home/claude/b24/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b24/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 23 (8:64-66) ARIZA oluşturucu — bölüm 9-1', '# sûre 8 blok 24 (8:67-69) ARIZA oluşturucu — bölüm 9-2'), ('/home/claude/b23/', '/home/claude/b24/'),
     ("es_edat.py', '23'", "es_edat.py', '24'"), ('range(1, 24)', 'range(1, 25)'),
     ("'--plan', '23', '--numarasiz')", "'--plan', '24', '--numarasiz')"),
     ('ariza_8_64_66', 'ariza_8_67_69'), ('bag_8_64_66', 'bag_8_67_69'), ("'64', '66', '23'", "'67', '69', '24'"), ("'64', '66'", "'67', '69'"),
     ("_ON = {'8:64', '8:65', '8:66'}", "_ON = {'8:67', '8:68', '8:69'}"), ('range(64, 67)', 'range(67, 70)'), ('(64, 66)', '(67, 69)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:67 kök عرض (''arada' 13. kelime — geçici mal): tetik listesinde yok; 8:67 kök دنو ('d-dunyâ' 14. kelime — dünya): tetik listesinde yok; 8:67 kök أخر ('l-âxirate' 17. kelime — âhiret): tetik listesinde yok; 8:68 kök عظم (''azîm' 10. kelime — büyük): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24'):", out)
for l in out.split('\n'):
    for bad in ('b23/', "'23'", '8_64_66'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b24/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
