# sûre 8 blok 21 ARIZA oluşturucusu — sûre 8 blok 20 üreticisinden (b20/yap/ariza_yap.py); bölüm 8-2, BEK bekleyen_ariza_8_b19.txt'ten
import re
src = open('/home/claude/b20/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_21.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {59: {1: "'ve lâ'"}, 60: {1: "'ve e'iddû'", 7: "'ve min'", 14: "'ve 'aduvvekum'", 15: "'ve âxarîne'", 22: "'ve mâ'", 31: "'ve entum'"}}
sys.path.insert(0, '/home/claude/b21/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b21/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 20 (8:55-58) ARIZA oluşturucu — bölüm 8-1', '# sûre 8 blok 21 (8:59-60) ARIZA oluşturucu — bölüm 8-2'), ('/home/claude/b20/', '/home/claude/b21/'),
     ("es_edat.py', '20'", "es_edat.py', '21'"), ('range(1, 21)', 'range(1, 22)'),
     ("'--plan', '20', '--numarasiz')", "'--plan', '21', '--numarasiz')"),
     ('ariza_8_55_58', 'ariza_8_59_60'), ('bag_8_55_58', 'bag_8_59_60'), ("'55', '58', '20'", "'59', '60', '21'"), ("'55', '58'", "'59', '60'"),
     ("_ON = {'8:55', '8:56', '8:57', '8:58'}", "_ON = {'8:59', '8:60'}"), ('range(55, 59)', 'range(59, 61)'), ('(55, 58)', '(59, 60)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:59 kök سبق ('sebeqû' 5. kelime — öne geçme): tetik listesinde yok; 8:60 kök خيل ('l-xayli' 9. kelime — at): tetik listesinde yok; 8:60 kök أخر ('âxarîne' 15. kelime — başka): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21'):", out)
for l in out.split('\n'):
    for bad in ('b20/', "'20'", '8_55_58'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b21/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
