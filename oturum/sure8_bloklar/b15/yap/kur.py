# sûre 8 blok 15 ARIZA oluşturucusu — sûre 8 blok 14 üreticisinden (b14/yap/ariza_yap.py); bölüm 6-2 (bölüm kapanışı), BEK bekleyen_ariza_8_b13.txt'ten
import re
src = open('/home/claude/b14/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_15.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {43: {7: "'ve lev'", 11: "'ve le-tenâza'tum'", 14: "'ve lâkinna'"}, 44: {1: "'ve iz'", 8: "'ve yuqallilukum'", 16: "'ve ile'"}}
sys.path.insert(0, '/home/claude/b15/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b15/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 14 (8:41-42) ARIZA oluşturucu — bölüm 6-1', '# sûre 8 blok 15 (8:43-44) ARIZA oluşturucu — bölüm 6-2'), ('/home/claude/b14/', '/home/claude/b15/'),
     ("es_edat.py', '14'", "es_edat.py', '15'"), ('range(1, 15)', 'range(1, 16)'),
     ("'--plan', '14', '--numarasiz')", "'--plan', '15', '--numarasiz')"),
     ('ariza_8_41_42', 'ariza_8_43_44'), ('bag_8_41_42', 'bag_8_43_44'), ("'41', '42', '14'", "'43', '44', '15'"), ("'41', '42'", "'43', '44'"),
     ("_ON = {'8:41', '8:42'}", "_ON = {'8:43', '8:44'}"), ('range(41, 43)', 'range(43, 45)'), ('(41, 42)', '(43, 44)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:43 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:43 kök نوم ('menâmike' 5. kelime — uyku): tetik listesinde yok; 8:43 kök فشل ('le-feşiltum' 10. kelime — yılgınlık): tetik listesinde yok; 8:43 kök صدر ('s-sudûr' 20. kelime — göğüs): tetik listesinde yok; 8:44 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:44 kök yok ('izi' 3. kelime — zaman, morph T): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15'):", out)
for l in out.split('\n'):
    for bad in ('b14/', "'14'", '8_41_42'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b15/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
