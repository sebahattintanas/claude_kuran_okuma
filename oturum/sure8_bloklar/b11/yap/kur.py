# sûre 8 blok 11 ARIZA oluşturucusu — sûre 8 blok 10 üreticisinden (b10/yap/ariza_yap.py); bölüm 5-2, BEK bekleyen_ariza_8_b06.txt'ten
import re
src = open('/home/claude/b10/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_11.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {33: {1: "'ve mâ'", 5: "'ve ente'", 7: "'ve mâ'", 11: "'ve hum'"}, 34: {1: "'ve mâ'", 6: "'ve hum'", 11: "'ve mâ'", 18: "'ve lâkinne'"}, 35: {1: "'ve mâ'", 8: "'ve tasdiyeten'", 9: "'fe-zûqu'"}}
sys.path.insert(0, '/home/claude/b11/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b11/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 10 (8:30-32) ARIZA oluşturucu — bölüm 5-1', '# sûre 8 blok 11 (8:33-35) ARIZA oluşturucu — bölüm 5-2'), ('/home/claude/b10/', '/home/claude/b11/'),
     ("es_edat.py', '10'", "es_edat.py', '11'"), ('range(1, 11)', 'range(1, 12)'),
     ("'--plan', '10', '--numarasiz')", "'--plan', '11', '--numarasiz')"),
     ('ariza_8_30_32', 'ariza_8_33_35'), ('bag_8_30_32', 'bag_8_33_35'), ("'30', '32', '10'", "'33', '35', '11'"), ("'30', '32'", "'33', '35'"),
     ("_ON = {'8:30', '8:31', '8:32'}", "_ON = {'8:33', '8:34', '8:35'}"), ('range(30, 33)', 'range(33, 36)'), ('(30, 32)', '(33, 35)'),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:34 kök صدد ('yesuddûne' 7. kelime — alıkoyma): tetik listesinde yok; 8:34 kök ولي ('evliyâ'ehû' 13. kelime — velilik): tetik listesinde yok; 8:34 kök ولي ('evliyâ'uhû' 15. kelime — velilik): tetik listesinde yok; 8:35 kök صدي ('tasdiyeten' 8. kelime — el çırpma): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11'):", out)
for l in out.split('\n'):
    for bad in ('b10/', "'10'", '8_30_32'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b11/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
