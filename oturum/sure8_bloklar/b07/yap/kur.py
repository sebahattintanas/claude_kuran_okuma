# sûre 8 blok 7 ARIZA oluşturucusu — sûre 8 blok 6 üreticisinden (b06/yap/ariza_yap.py); bölüm 4 açılışı, BEK bekleyen_ariza_8_b06.txt'ten
import re
src = open('/home/claude/b06/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_07.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {20: {6: "'ve rasûlehû'", 7: "'ve lâ'", 10: "'ve entum'"}, 21: {1: "'ve lâ'", 6: "'ve hum'"}, 23: {1: "'ve lev'", 7: "'ve lev'", 10: "'ve hum'"}}
sys.path.insert(0, '/home/claude/b07/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b07/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 6 (8:18-19) ARIZA oluşturucu — bölüm 3-2', '# sûre 8 blok 7 (8:20-23) ARIZA oluşturucu — bölüm 4-1'), ('/home/claude/b06/', '/home/claude/b07/'),
     ("es_edat.py', '06'", "es_edat.py', '07'"), ('range(1, 7)', 'range(1, 8)'),
     ("'--plan', '6', '--numarasiz')", "'--plan', '7', '--numarasiz')"),
     ('ariza_8_18_19', 'ariza_8_20_23'), ('bag_8_18_19', 'bag_8_20_23'), ("'18', '19', '06'", "'20', '23', '07'"), ("'18', '19'", "'20', '23'"),
     ("_ON = {'8:18', '8:19'}", "_ON = {'8:20', '8:21', '8:22', '8:23'}"), ('range(18, 20)', 'range(20, 24)'), ('(18, 19)', '(20, 23)'),
     ('bekleyen_ariza_8_b04.txt', 'bekleyen_ariza_8_b06.txt'), ('geriye_donuk_8_b04k.txt', 'geriye_donuk_8_b06k.txt'),
     ("BOL = \"'Geri dönmemek; atan Allah\\'tır'\"", "BOL = \"'Allah\\'a ve elçiye icabet; emanet; furkan'\""),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:20 kök ولي ('tevellev' 8. kelime — yüz çevirme): tetik listesinde yok; 8:23 kök ولي ('le-tevellev' 9. kelime — yüz çevirme): tetik listesinde yok; 8:23 kök عرض ('mu'ridûn' 11. kelime — yüz çevirme): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07'):", out)
for l in out.split('\n'):
    for bad in ('b06/', "'06'", "'18', '19'", '8_18_19', "'8:18'", "8:19 "):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b07/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
