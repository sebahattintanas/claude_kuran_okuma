# sûre 8 blok 18 ARIZA oluşturucusu — sûre 8 blok 17 üreticisinden (b17/yap/ariza_yap.py); bölüm 7-3, BEK bekleyen_ariza_8_b15.txt'ten
import re
src = open('/home/claude/b17/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_18.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {50: {1: "'ve lev'", 10: "'ve edbârahum'", 11: "'ve zûqû'"}, 51: {5: "'ve enna'"}, 52: {4: "'ve'llezîne'", 10: "'fe-exazehumu'"}}
sys.path.insert(0, '/home/claude/b18/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b18/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 17 (8:48-49) ARIZA oluşturucu — bölüm 7-2', '# sûre 8 blok 18 (8:50-52) ARIZA oluşturucu — bölüm 7-3'), ('/home/claude/b17/', '/home/claude/b18/'),
     ("es_edat.py', '17'", "es_edat.py', '18'"), ('range(1, 18)', 'range(1, 19)'),
     ("'--plan', '17', '--numarasiz')", "'--plan', '18', '--numarasiz')"),
     ('ariza_8_48_49', 'ariza_8_50_52'), ('bag_8_48_49', 'bag_8_50_52'), ("'48', '49', '17'", "'50', '52', '18'"), ("'48', '49'", "'50', '52'"),
     ("_ON = {'8:48', '8:49'}", "_ON = {'8:50', '8:51', '8:52'}"), ('range(48, 50)', 'range(50, 53)'), ('(48, 49)', '(50, 52)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:50 kök yok ('iz' 3. kelime — zaman, morph T): tetik listesinde yok; 8:50 kök وفي ('yeteveffe' 4. kelime — can alma): tetik listesinde yok; 8:50 kök ضرب ('yadribûne' 8. kelime — vurma): tetik listesinde yok; 8:50 kök وجه ('vucûhehum' 9. kelime — yüz): tetik listesinde yok; 8:52 kök دأب ('ke-de'bi' 1. kelime — gidiş): tetik listesinde yok; 8:52 kök قبل ('qablihim' 6. kelime — önce): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18'):", out)
for l in out.split('\n'):
    for bad in ('b17/', "'17'", '8_48_49'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b18/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
