# sûre 8 blok 12 ARIZA oluşturucusu — sûre 8 blok 11 üreticisinden (b11/yap/ariza_yap.py); bölüm 5-3, BEK bekleyen_ariza_8_b06.txt'ten
import re
src = open('/home/claude/b11/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_12.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {36: {10: "'fe-seyunfiqûnehâ'", 17: "'ve'llezîne'"}, 37: {6: "'ve yec'ale'", 11: "'fe-yerkumehû'", 13: "'fe-yec'alehû'"}, 38: {11: "'ve in'", 13: "'fe-qad'"}}
sys.path.insert(0, '/home/claude/b12/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b12/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 11 (8:33-35) ARIZA oluşturucu — bölüm 5-2', '# sûre 8 blok 12 (8:36-38) ARIZA oluşturucu — bölüm 5-3'), ('/home/claude/b11/', '/home/claude/b12/'),
     ("es_edat.py', '11'", "es_edat.py', '12'"), ('range(1, 12)', 'range(1, 13)'),
     ("'--plan', '11', '--numarasiz')", "'--plan', '12', '--numarasiz')"),
     ('ariza_8_33_35', 'ariza_8_36_38'), ('bag_8_33_35', 'bag_8_36_38'), ("'33', '35', '11'", "'36', '38', '12'"), ("'33', '35'", "'36', '38'"),
     ("_ON = {'8:33', '8:34', '8:35'}", "_ON = {'8:36', '8:37', '8:38'}"), ('range(33, 36)', 'range(36, 39)'), ('(33, 35)', '(36, 38)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:36 kök صدد ('li-yesuddû' 6. kelime — alıkoyma): tetik listesinde yok; 8:37 kök جمع ('cemî'an' 12. kelime — toplama): tetik listesinde yok; 8:38 kök سنن ('sunnetu' 15. kelime — sünnet): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12'):", out)
for l in out.split('\n'):
    for bad in ('b11/', "'11'", '8_33_35'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b12/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
