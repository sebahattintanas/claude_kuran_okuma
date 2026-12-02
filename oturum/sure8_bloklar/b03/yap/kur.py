# sûre 8 blok 3 ARIZA oluşturucusu — sûre 8 blok 2 üreticisinden (b02/yap/ariza_yap.py); bölüm 2-2
import re
src = open('/home/claude/b02/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_03.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {10: {1: "'ve mâ'", 6: "'ve li-tatma'inne'", 9: "'ve me'n-nasru'"}, 11: {6: "'ve yunezzilu'", 13: "'ve yuzhibe'", 17: "'ve li-yarbita'", 20: "'ve yusebbite'"}}
sys.path.insert(0, '/home/claude/b03/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b03/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 2 (8:5-8) ARIZA oluşturucu — bölüm 2-1', '# sûre 8 blok 3 (8:9-11) ARIZA oluşturucu — bölüm 2-2'), ('/home/claude/b02/', '/home/claude/b03/'),
     ("es_edat.py', '02'", "es_edat.py', '03'"), ('range(1, 3)', 'range(1, 4)'),
     ("'--plan', '2', '--numarasiz')", "'--plan', '3', '--numarasiz')"),
     ('ariza_8_5_8', 'ariza_8_9_11'), ('bag_8_5_8', 'bag_8_9_11'), ("'5', '8', '02'", "'9', '11', '03'"), ("'5', '8'", "'9', '11'"),
     ("_ON = {'8:5', '8:6', '8:7', '8:8'}", "_ON = {'8:9', '8:10', '8:11'}"), ('range(5, 9)', 'range(9, 12)'), ('(5, 8)', '(9, 11)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:9 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:11 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02'\):", "for nn in ('01', '02', '03'):", out)
for l in out.split('\n'):
    for bad in ('b02', "'02'", "'5', '8'", '8_5_8', "'8:5'"):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b03/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
