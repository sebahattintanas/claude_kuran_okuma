# sûre 8 blok 4 ARIZA oluşturucusu — sûre 8 blok 3 üreticisinden (b03/yap/ariza_yap.py); bölüm 2-3
import re
src = open('/home/claude/b03/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_04.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {12: {20: "'ve'dribû'"}, 13: {5: "'ve rasûlehû'", 6: "'ve men'", 9: "'ve rasûlehû'"}, 14: {3: "'ve enne'"}}
sys.path.insert(0, '/home/claude/b04/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b04/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 3 (8:9-11) ARIZA oluşturucu — bölüm 2-2', '# sûre 8 blok 4 (8:12-14) ARIZA oluşturucu — bölüm 2-3'), ('/home/claude/b03/', '/home/claude/b04/'),
     ("es_edat.py', '03'", "es_edat.py', '04'"), ('range(1, 4)', 'range(1, 5)'),
     ("'--plan', '3', '--numarasiz')", "'--plan', '4', '--numarasiz')"),
     ('ariza_8_9_11', 'ariza_8_12_14'), ('bag_8_9_11', 'bag_8_12_14'), ("'9', '11', '03'", "'12', '14', '04'"), ("'9', '11'", "'12', '14'"),
     ("_ON = {'8:9', '8:10', '8:11'}", "_ON = {'8:12', '8:13', '8:14'}"), ('range(9, 12)', 'range(12, 15)'), ('(9, 11)', '(12, 14)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:12 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03'\):", "for nn in ('01', '02', '03', '04'):", out)
for l in out.split('\n'):
    for bad in ('b03', "'03'", "'9', '11'", '8_9_11', "'8:9'"):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b04/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
