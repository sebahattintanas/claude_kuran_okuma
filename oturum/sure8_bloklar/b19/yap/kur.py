# sûre 8 blok 19 ARIZA oluşturucusu — sûre 8 blok 18 üreticisinden (b18/yap/ariza_yap.py); bölüm 7-4, BEK bekleyen_ariza_8_b15.txt'ten
import re
src = open('/home/claude/b18/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_19.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {53: {15: "'ve enna'"}, 54: {4: "'ve'llezîne'", 10: "'fe-ehleknâhum'", 12: "'ve ağraqnâ'", 15: "'ve kullun'"}}
sys.path.insert(0, '/home/claude/b19/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b19/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 18 (8:50-52) ARIZA oluşturucu — bölüm 7-3', '# sûre 8 blok 19 (8:53-54) ARIZA oluşturucu — bölüm 7-4'), ('/home/claude/b18/', '/home/claude/b19/'),
     ("es_edat.py', '18'", "es_edat.py', '19'"), ('range(1, 19)', 'range(1, 20)'),
     ("'--plan', '18', '--numarasiz')", "'--plan', '19', '--numarasiz')"),
     ('ariza_8_50_52', 'ariza_8_53_54'), ('bag_8_50_52', 'bag_8_53_54'), ("'50', '52', '18'", "'53', '54', '19'"), ("'50', '52'", "'53', '54'"),
     ("_ON = {'8:50', '8:51', '8:52'}", "_ON = {'8:53', '8:54'}"), ('range(50, 53)', 'range(53, 55)'), ('(50, 52)', '(53, 54)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:53 kök غير ('muğayyiran' 6. kelime — değiştirme): tetik listesinde yok; 8:53 kök نعم ('ni'meten' 7. kelime — nimet): tetik listesinde yok; 8:53 kök نفس ('bi-enfusihim' 14. kelime — kendi): tetik listesinde yok; 8:54 kök دأب ('ke-de'bi' 1. kelime — gidiş): tetik listesinde yok; 8:54 kök قبل ('qablihim' 6. kelime — önce): tetik listesinde yok; 8:54 kök هلك ('fe-ehleknâhum' 10. kelime — helâk): tetik listesinde yok; 8:54 kök غرق ('ağraqnâ' 12. kelime — boğma): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19'):", out)
for l in out.split('\n'):
    for bad in ('b18/', "'18'", '8_50_52'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b19/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
