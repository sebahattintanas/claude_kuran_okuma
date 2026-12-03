# sûre 8 blok 13 ARIZA oluşturucusu — sûre 8 blok 12 üreticisinden (b12/yap/ariza_yap.py); bölüm 5-4, BEK bekleyen_ariza_8_b06.txt'ten
import re
src = open('/home/claude/b12/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_13.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {39: {1: "'ve qâtilûhum'", 6: "'ve yekûne'", 10: "'fe-ini'", 12: "'fe-inna'llâhe'"}, 40: {1: "'ve in'", 3: "'fa'lemû'", 9: "'ve ni'me'n-nasîr'"}}
sys.path.insert(0, '/home/claude/b13/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b13/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 12 (8:36-38) ARIZA oluşturucu — bölüm 5-3', '# sûre 8 blok 13 (8:39-40) ARIZA oluşturucu — bölüm 5-4'), ('/home/claude/b12/', '/home/claude/b13/'),
     ("es_edat.py', '12'", "es_edat.py', '13'"), ('range(1, 13)', 'range(1, 14)'),
     ("'--plan', '12', '--numarasiz')", "'--plan', '13', '--numarasiz')"),
     ('ariza_8_36_38', 'ariza_8_39_40'), ('bag_8_36_38', 'bag_8_39_40'), ("'36', '38', '12'", "'39', '40', '13'"), ("'36', '38'", "'39', '40'"),
     ("_ON = {'8:36', '8:37', '8:38'}", "_ON = {'8:39', '8:40'}"), ('range(36, 39)', 'range(39, 41)'), ('(36, 38)', '(39, 40)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:39 kök قتل ('qâtilûhum' 1. kelime — savaşma): tetik listesinde yok; 8:40 kök ولي ('tevellev' 2. kelime — yüz çevirme): tetik listesinde yok; 8:40 kök ولي ('mevlâkum' 6. kelime — mevlâ): tetik listesinde yok; 8:40 kök ولي ('l-mevlâ' 8. kelime — mevlâ): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13'):", out)
for l in out.split('\n'):
    for bad in ('b12/', "'12'", '8_36_38'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b13/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
