# sûre 8 blok 5 ARIZA oluşturucusu — sûre 8 blok 4 üreticisinden (b04/yap/ariza_yap.py); bölüm 3 açılışı, BEK bekleyen_ariza_8_b04.txt'ten
import re
src = open('/home/claude/b04/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_05.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {15: {9: "'fe-lâ'"}, 16: {1: "'ve men'", 12: "'fe-qad'", 17: "'ve me'vâhu'", 19: "'ve bi'se'l-masîr'"}, 17: {1: "'fe-lem'", 3: "'ve lâkinna'llâhe'", 6: "'ve mâ'", 10: "'ve lâkinna'llâhe'", 13: "'ve li-yubliye'l-mu'minîne'"}}
sys.path.insert(0, '/home/claude/b05/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b05/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 4 (8:12-14) ARIZA oluşturucu — bölüm 2-3', '# sûre 8 blok 5 (8:15-17) ARIZA oluşturucu — bölüm 3-1'), ('/home/claude/b04/', '/home/claude/b05/'),
     ("es_edat.py', '04'", "es_edat.py', '05'"), ('range(1, 5)', 'range(1, 6)'),
     ("'--plan', '4', '--numarasiz')", "'--plan', '5', '--numarasiz')"),
     ('ariza_8_12_14', 'ariza_8_15_17'), ('bag_8_12_14', 'bag_8_15_17'), ("'12', '14', '04'", "'15', '17', '05'"), ("'12', '14'", "'15', '17'"),
     ("_ON = {'8:12', '8:13', '8:14'}", "_ON = {'8:15', '8:16', '8:17'}"), ('range(12, 15)', 'range(15, 18)'), ('(12, 14)', '(15, 17)'),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_8_b01k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_8_b04k.txt'"),
     ("BOL = \"'Bedir\\'e çıkış; meleklerle yardım'\"", "BOL = \"'Geri dönmemek; atan Allah\\'tır'\""),
     ("for _n in range(7, 58): _J", "for _n in range(7, 59): _J"), ("B53, B54, B55, B56, B57 = [", "B53, B54, B55, B56, B57, B58 = ["), ("for _n in range(6, 58)]", "for _n in range(6, 59)]"),
     ("'B57_HEPSI': (B57[-1] if B57 else '?'),", "'B57_HEPSI': (B57[-1] if B57 else '?'), 'B58_HEPSI': (B58[-1] if B58 else '?'),"),
     ("B53, B54, B55, B56, B57): print(", "B53, B54, B55, B56, B57, B58): print("),
     ("bekleyen_ariza_8_b01.txt", "bekleyen_ariza_8_b04.txt"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:15 kök yok ('izâ' 4. kelime — zaman, morph T): tetik listesinde yok; 8:15 kök ولي ('tuvellûhumu' 10. kelime — arka dönme): tetik listesinde yok; 8:16 kök ولي ('yuvellihim' 2. kelime — arka dönme): tetik listesinde yok; 8:16 kök قتل ('li-qitâlin' 7. kelime — savaş): tetik listesinde yok; 8:17 kök قتل ('taqtulûhum' 2. kelime — öldürme): tetik listesinde yok; 8:17 kök قتل ('qatelehum' 5. kelime — öldürme): tetik listesinde yok; 8:17 kök yok ('iz' 8. kelime — zaman, morph T): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04'\):", "for nn in ('01', '02', '03', '04', '05'):", out)
for l in out.split('\n'):
    for bad in ('b04/', "'04'", "'12', '14'", '8_12_14', "'8:12'"):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b05/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
