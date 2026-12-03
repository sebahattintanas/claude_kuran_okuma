# sûre 8 blok 14 ARIZA oluşturucusu — sûre 8 blok 13 üreticisinden (b13/yap/ariza_yap.py); bölüm 6 açılışı, BEK bekleyen_ariza_8_b13.txt'ten
import re
src = open('/home/claude/b13/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_14.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {41: {1: "'ve'lemû'", 6: "'fe-enne'", 9: "'ve li'", 10: "'ve li-zi'", 12: "'ve'l-yetâmâ'", 13: "'ve'l-mesâkîni'", 14: "'ve'bni'", 20: "'ve mâ'", 29: "'ve'llâhu'"}, 42: {5: "'ve hum'", 8: "'ve'r-rakbu'", 11: "'ve lev'", 16: "'ve lâkin'", 27: "'ve yahyâ'", 32: "'ve inna'"}}
sys.path.insert(0, '/home/claude/b14/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b14/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 13 (8:39-40) ARIZA oluşturucu — bölüm 5-4', '# sûre 8 blok 14 (8:41-42) ARIZA oluşturucu — bölüm 6-1'), ('/home/claude/b13/', '/home/claude/b14/'),
     ("es_edat.py', '13'", "es_edat.py', '14'"), ('range(1, 14)', 'range(1, 15)'),
     ("'--plan', '13', '--numarasiz')", "'--plan', '14', '--numarasiz')"),
     ('ariza_8_39_40', 'ariza_8_41_42'), ('bag_8_39_40', 'bag_8_41_42'), ("'39', '40', '13'", "'41', '42', '14'"), ("'39', '40'", "'41', '42'"),
     ("_ON = {'8:39', '8:40'}", "_ON = {'8:41', '8:42'}"), ('range(39, 41)', 'range(41, 43)'), ('(39, 40)', '(41, 42)'),
     ('bekleyen_ariza_8_b09.txt', 'bekleyen_ariza_8_b13.txt'), ('geriye_donuk_8_b09k.txt', 'geriye_donuk_8_b13k.txt'),
     ("BOL = \"'İnkârcıların tuzağı ve harcamaları; fitne kalmayıncaya dek'\"", "BOL = \"'Beşte bir; furkan günü; iki topluluğun karşılaşması'\""),
     ('for _n in range(7, 59):', 'for _n in range(7, 62):'),
     ("B55, B56, B57, B58 = [_R['B%d' % _n].splitlines() for _n in range(6, 59)]", "B55, B56, B57, B58, B59, B60, B61 = [_R['B%d' % _n].splitlines() for _n in range(6, 62)]"),
     ("'B58_HEPSI': (B58[-1] if B58 else '?'),", "'B58_HEPSI': (B58[-1] if B58 else '?'), 'B59_HEPSI': (B59[-1] if B59 else '?'), 'B60_HEPSI': (B60[-1] if B60 else '?'), 'B61_HEPSI': (B61[-1] if B61 else '?'),"),
     ("B55, B56, B57, B58): print(", "B55, B56, B57, B58, B59, B60, B61): print("),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:41 kök جمع ('l-cem'âni' 28. kelime — topluluk): tetik listesinde yok; 8:42 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:42 kök دنو ('d-dunyâ' 4. kelime — yakın): tetik listesinde yok; 8:42 kök هلك ('li-yehlike' 22. kelime — helâk): tetik listesinde yok; 8:42 kök هلك ('heleke' 24. kelime — helâk): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14'):", out)
for l in out.split('\n'):
    for bad in ('b13/', "'13'", '8_39_40'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b14/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
