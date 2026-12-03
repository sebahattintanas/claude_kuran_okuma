# sûre 8 blok 10 ARIZA oluşturucusu — sûre 8 blok 9 üreticisinden (b09/yap/ariza_yap.py); bölüm 5 açılışı, BEK bekleyen_ariza_8_b09.txt'ten, BEK bekleyen_ariza_8_b06.txt'ten
import re
src = open('/home/claude/b09/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_10.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {30: {1: "'ve iz'", 11: "'ve yemkurûne'", 12: "'ve yemkuru'llâhu'", 14: "'ve'llâhu'"}, 31: {1: "'ve izâ'"}, 32: {1: "'ve iz'", 11: "'fe-emtir'"}}
sys.path.insert(0, '/home/claude/b10/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b10/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 9 (8:27-29) ARIZA oluşturucu — bölüm 4-3', '# sûre 8 blok 10 (8:30-32) ARIZA oluşturucu — bölüm 5-1'), ('/home/claude/b09/', '/home/claude/b10/'),
     ("es_edat.py', '09'", "es_edat.py', '10'"), ('range(1, 10)', 'range(1, 11)'),
     ("'--plan', '9', '--numarasiz')", "'--plan', '10', '--numarasiz')"),
     ('ariza_8_27_29', 'ariza_8_30_32'), ('bag_8_27_29', 'bag_8_30_32'), ("'27', '29', '09'", "'30', '32', '10'"), ("'27', '29'", "'30', '32'"),
     ("_ON = {'8:27', '8:28', '8:29'}", "_ON = {'8:30', '8:31', '8:32'}"), ('range(27, 30)', 'range(30, 33)'), ('(27, 29)', '(30, 32)'),
     ('bekleyen_ariza_8_b06.txt', 'bekleyen_ariza_8_b09.txt'), ('geriye_donuk_8_b06k.txt', 'geriye_donuk_8_b09k.txt'),
     ("BOL = \"'Allah\\'a ve elçiye icabet; emanet; furkan'\"", "BOL = \"'İnkârcıların tuzağı ve harcamaları; fitne kalmayıncaya dek'\""),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:30 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:30 kök قتل ('yaqtulûke' 8. kelime — öldürme): tetik listesinde yok; 8:31 kök yok ('izâ' 1. kelime — zaman, morph T): tetik listesinde yok; 8:32 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10'):", out)
for l in out.split('\n'):
    for bad in ('b09/', "'09'", '8_27_29'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b10/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
