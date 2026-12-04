# sûre 8 blok 25 ARIZA oluşturucusu — sûre 8 blok 24 üreticisinden (b24/yap/ariza_yap.py); bölüm 9-3, BEK bekleyen_ariza_8_b22.txt'ten
import re
src = open('/home/claude/b24/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_25.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {70: {20: "'ve yağfir'", 22: "'ve'llâhu'"}, 71: {1: "'ve in'", 4: "'fe-qad'", 9: "'fe-emkene'", 11: "'ve'llâhu'"}}
sys.path.insert(0, '/home/claude/b25/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b25/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 24 (8:67-69) ARIZA oluşturucu — bölüm 9-2', '# sûre 8 blok 25 (8:70-71) ARIZA oluşturucu — bölüm 9-3'), ('/home/claude/b24/', '/home/claude/b25/'),
     ("es_edat.py', '24'", "es_edat.py', '25'"), ('range(1, 25)', 'range(1, 26)'),
     ("'--plan', '24', '--numarasiz')", "'--plan', '25', '--numarasiz')"),
     ('ariza_8_67_69', 'ariza_8_70_71'), ('bag_8_67_69', 'bag_8_70_71'), ("'67', '69', '24'", "'70', '71', '25'"), ("'67', '69'", "'70', '71'"),
     ("_ON = {'8:67', '8:68', '8:69'}", "_ON = {'8:70', '8:71'}"), ('range(67, 70)', 'range(70, 72)'), ('(67, 69)', '(70, 71)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:71 kök قبل ('qablu' 8. kelime — önce): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25'):", out)
for l in out.split('\n'):
    for bad in ('b24/', "'24'", '8_67_69'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b25/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
