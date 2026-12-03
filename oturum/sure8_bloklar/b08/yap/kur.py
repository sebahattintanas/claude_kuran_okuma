# sûre 8 blok 8 ARIZA oluşturucusu — sûre 8 blok 7 üreticisinden (b07/yap/ariza_yap.py); bölüm 4-2, BEK bekleyen_ariza_8_b06.txt'ten
import re
src = open('/home/claude/b07/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_08.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {24: {6: "'ve li'r-rasûli'", 11: "'ve'lemû'", 17: "'ve qalbihî'", 18: "'ve ennehû'"}, 25: {1: "'ve'tteqû'", 9: "'ve'lemû'"}, 26: {1: "'ve'zkurû'", 12: "'fe-âvâkum'", 13: "'ve eyyedekum'", 15: "'ve razaqakum'"}}
sys.path.insert(0, '/home/claude/b08/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b08/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 7 (8:20-23) ARIZA oluşturucu — bölüm 4-1', '# sûre 8 blok 8 (8:24-26) ARIZA oluşturucu — bölüm 4-2'), ('/home/claude/b07/', '/home/claude/b08/'),
     ("es_edat.py', '07'", "es_edat.py', '08'"), ('range(1, 8)', 'range(1, 9)'),
     ("'--plan', '7', '--numarasiz')", "'--plan', '8', '--numarasiz')"),
     ('ariza_8_20_23', 'ariza_8_24_26'), ('bag_8_20_23', 'bag_8_24_26'), ("'20', '23', '07'", "'24', '26', '08'"), ("'20', '23'", "'24', '26'"),
     ("_ON = {'8:20', '8:21', '8:22', '8:23'}", "_ON = {'8:24', '8:25', '8:26'}"), ('range(20, 24)', 'range(24, 27)'), ('(20, 23)', '(24, 26)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:24 kök yok ('izâ' 7. kelime — zaman, morph T): tetik listesinde yok; 8:26 kök yok ('iz' 2. kelime — zaman, morph T): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08'):", out)
for l in out.split('\n'):
    for bad in ('b07/', "'07'", '8_20_23', "'8:20'", "8:21", "8:22"):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b08/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
