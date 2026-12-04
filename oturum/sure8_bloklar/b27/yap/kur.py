# sûre 8 blok 27 ARIZA oluşturucusu — sûre 8 blok 26 üreticisinden (b26/yap/ariza_yap.py); bölüm 10-2, BEK bekleyen_ariza_8_b25.txt'ten
import re
src = open('/home/claude/b26/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_27.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {74: {1: "'ve'llezîne'", 3: "'ve hâcerû'", 4: "'ve câhedû'", 8: "'ve'llezîne'", 10: "'ve nasarû'", 17: "'ve rizqun'"}, 75: {1: "'ve'llezîne'", 5: "'ve hâcerû'", 6: "'ve câhedû'", 8: "'fe-ulâ'ike'", 10: "'ve ulû'"}}
sys.path.insert(0, '/home/claude/b27/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b27/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 26 (8:72-73) ARIZA oluşturucu — bölüm 10-1', '# sûre 8 blok 27 (8:74-75) ARIZA oluşturucu — bölüm 10-2'), ('/home/claude/b26/', '/home/claude/b27/'),
     ("es_edat.py', '26'", "es_edat.py', '27'"), ('range(1, 27)', 'range(1, 28)'),
     ("'--plan', '26', '--numarasiz')", "'--plan', '27', '--numarasiz')"),
     ('ariza_8_72_73', 'ariza_8_74_75'), ('bag_8_72_73', 'bag_8_74_75'), ("'72', '73', '26'", "'74', '75', '27'"), ("'72', '73'", "'74', '75'"),
     ("_ON = {'8:72', '8:73'}", "_ON = {'8:74', '8:75'}"), ('range(72, 74)', 'range(74, 76)'), ('(72, 73)', '(74, 75)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:75 kök بعد ('ba'du' 4. kelime — sonra): tetik listesinde yok; 8:75 kök ولي ('evlâ' 13. kelime — daha yakın): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
_NN = "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26'):"
assert _NN in out
out = out.replace(_NN, _NN.replace("'26'):", "'26', '27'):"))
for l in out.split('\n'):
    for bad in ('b26/', '8_72_73'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b27/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
