# sûre 8 blok 17 ARIZA oluşturucusu — sûre 8 blok 16 üreticisinden (b16/yap/ariza_yap.py); bölüm 7-2, BEK bekleyen_ariza_8_b15.txt'ten
import re
src = open('/home/claude/b16/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_17.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {48: {1: "'ve iz'", 6: "'ve qâle'", 13: "'ve innî'", 16: "'fe-lemmâ'", 22: "'ve qâle'", 34: "'ve'llâhu'"}, 49: {4: "'ve'llezîne'", 11: "'ve men'", 15: "'fe-inna'"}}
sys.path.insert(0, '/home/claude/b17/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b17/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 16 (8:45-47) ARIZA oluşturucu — bölüm 7-1', '# sûre 8 blok 17 (8:48-49) ARIZA oluşturucu — bölüm 7-2'), ('/home/claude/b16/', '/home/claude/b17/'),
     ("es_edat.py', '16'", "es_edat.py', '17'"), ('range(1, 17)', 'range(1, 18)'),
     ("'--plan', '16', '--numarasiz')", "'--plan', '17', '--numarasiz')"),
     ('ariza_8_45_47', 'ariza_8_48_49'), ('bag_8_45_47', 'bag_8_48_49'), ("'45', '47', '16'", "'48', '49', '17'"), ("'45', '47'", "'48', '49'"),
     ("_ON = {'8:45', '8:46', '8:47'}", "_ON = {'8:48', '8:49'}"), ('range(45, 48)', 'range(48, 50)'), ('(45, 47)', '(48, 49)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:48 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:48 kök yok ('fe-lemmâ' 16. kelime — zaman, morph T): tetik listesinde yok; 8:48 kök زين ('zeyyene' 2. kelime — süsleme): tetik listesinde yok; 8:48 kök نكص ('nekese' 19. kelime — geri dönme): tetik listesinde yok; 8:49 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:49 kök مرض ('maradun' 7. kelime — hastalık): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17'):", out)
for l in out.split('\n'):
    for bad in ('b16/', "'16'", '8_45_47'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b17/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
