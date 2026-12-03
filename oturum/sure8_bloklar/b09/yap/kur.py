# sûre 8 blok 9 ARIZA oluşturucusu — sûre 8 blok 8 üreticisinden (b08/yap/ariza_yap.py); bölüm 4-3 (kapanış), BEK bekleyen_ariza_8_b06.txt'ten
import re
src = open('/home/claude/b08/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_09.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {27: {7: "'ve'r-rasûle'", 8: "'ve texûnû'", 10: "'ve entum'"}, 28: {1: "'ve'lemû'", 4: "'ve evlâdukum'", 6: "'ve enna'llâhe'"}, 29: {10: "'ve yukeffir'", 13: "'ve yağfir'", 15: "'ve'llâhu'"}}
sys.path.insert(0, '/home/claude/b09/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b09/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 8 (8:24-26) ARIZA oluşturucu — bölüm 4-2', '# sûre 8 blok 9 (8:27-29) ARIZA oluşturucu — bölüm 4-3'), ('/home/claude/b08/', '/home/claude/b09/'),
     ("es_edat.py', '08'", "es_edat.py', '09'"), ('range(1, 9)', 'range(1, 10)'),
     ("'--plan', '8', '--numarasiz')", "'--plan', '9', '--numarasiz')"),
     ('ariza_8_24_26', 'ariza_8_27_29'), ('bag_8_24_26', 'bag_8_27_29'), ("'24', '26', '08'", "'27', '29', '09'"), ("'24', '26'", "'27', '29'"),
     ("_ON = {'8:24', '8:25', '8:26'}", "_ON = {'8:27', '8:28', '8:29'}"), ('range(24, 27)', 'range(27, 30)'), ('(24, 26)', '(27, 29)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:28 kök عظم (''azîm' 10. kelime — büyüklük): tetik listesinde yok; 8:29 kök سوأ ('seyyi'âtikum' 12. kelime — kötülük): tetik listesinde yok; 8:29 kök عظم (''azîm' 18. kelime — büyüklük): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09'):", out)
for l in out.split('\n'):
    for bad in ('b08/', "'08'", '8_24_26'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b09/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
