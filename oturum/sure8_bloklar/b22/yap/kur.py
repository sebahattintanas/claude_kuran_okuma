# sûre 8 blok 22 ARIZA oluşturucusu — sûre 8 blok 21 üreticisinden (b21/yap/ariza_yap.py); bölüm 8-3, BEK bekleyen_ariza_8_b19.txt'ten
import re
src = open('/home/claude/b21/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_22.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {61: {1: "'ve in'", 4: "'fe'cneh'", 6: "'ve tevekkel'"}, 62: {1: "'ve in'", 5: "'fe-inne'", 12: "'ve bi'l-mu'minîn'"}, 63: {1: "'ve ellefe'", 14: "'ve lâkinna'"}}
sys.path.insert(0, '/home/claude/b22/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b22/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 21 (8:59-60) ARIZA oluşturucu — bölüm 8-2', '# sûre 8 blok 22 (8:61-63) ARIZA oluşturucu — bölüm 8-3'), ('/home/claude/b21/', '/home/claude/b22/'),
     ("es_edat.py', '21'", "es_edat.py', '22'"), ('range(1, 22)', 'range(1, 23)'),
     ("'--plan', '21', '--numarasiz')", "'--plan', '22', '--numarasiz')"),
     ('ariza_8_59_60', 'ariza_8_61_63'), ('bag_8_59_60', 'bag_8_61_63'), ("'59', '60', '21'", "'61', '63', '22'"), ("'59', '60'", "'61', '63'"),
     ("_ON = {'8:59', '8:60'}", "_ON = {'8:61', '8:62', '8:63'}"), ('range(59, 61)', 'range(61, 64)'), ('(59, 60)', '(61, 63)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:61 kök سلم ('s-selmi' 3. kelime — barış): tetik listesinde yok; 8:63 kök جمع ('cemî'an' 9. kelime — hep): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22'):", out)
for l in out.split('\n'):
    for bad in ('b21/', "'21'", '8_59_60'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b22/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
