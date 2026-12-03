# sûre 8 blok 6 ARIZA oluşturucusu — sûre 8 blok 5 üreticisinden (b05/yap/ariza_yap.py); bölüm 3 kapanışı, BEK bekleyen_ariza_8_b04.txt'ten
import re
src = open('/home/claude/b05/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_06.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {18: {2: "'ve enna'llâhe'"}, 19: {3: "'fe-qad'", 6: "'ve in'", 8: "'fe-huve'", 11: "'ve in'", 14: "'ve len'", 19: "'ve lev'", 21: "'ve enna'llâhe'"}}
sys.path.insert(0, '/home/claude/b06/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b06/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 5 (8:15-17) ARIZA oluşturucu — bölüm 3-1', '# sûre 8 blok 6 (8:18-19) ARIZA oluşturucu — bölüm 3-2'), ('/home/claude/b05/', '/home/claude/b06/'),
     ("es_edat.py', '05'", "es_edat.py', '06'"), ('range(1, 6)', 'range(1, 7)'),
     ("'--plan', '5', '--numarasiz')", "'--plan', '6', '--numarasiz')"),
     ('ariza_8_15_17', 'ariza_8_18_19'), ('bag_8_15_17', 'bag_8_18_19'), ("'15', '17', '05'", "'18', '19', '06'"), ("'15', '17'", "'18', '19'"),
     ("_ON = {'8:15', '8:16', '8:17'}", "_ON = {'8:18', '8:19'}"), ('range(15, 18)', 'range(18, 20)'), ('(15, 17)', '(18, 19)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05'\):", "for nn in ('01', '02', '03', '04', '05', '06'):", out)
for l in out.split('\n'):
    for bad in ('b05/', "'05'", "'15', '17'", '8_15_17', "'8:15'", "8:16", "8:17"):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b06/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
