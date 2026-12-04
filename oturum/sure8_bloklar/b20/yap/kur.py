# sûre 8 blok 20 ARIZA oluşturucusu — sûre 8 blok 19 üreticisinden (b19/yap/ariza_yap.py); bölüm 8 açılışı, BEK bekleyen_ariza_8_b19.txt'ten
import re
src = open('/home/claude/b19/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_20.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {55: {8: "'fe-hum'"}, 56: {10: "'ve hum'"}, 57: {1: "'fe-immâ'", 5: "'fe-şerrid'"}, 58: {1: "'ve immâ'", 6: "'fe'nbiz'"}}
sys.path.insert(0, '/home/claude/b20/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b20/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 19 (8:53-54) ARIZA oluşturucu — bölüm 7-4', '# sûre 8 blok 20 (8:55-58) ARIZA oluşturucu — bölüm 8-1'), ('/home/claude/b19/', '/home/claude/b20/'),
     ("es_edat.py', '19'", "es_edat.py', '20'"), ('range(1, 20)', 'range(1, 21)'),
     ("'--plan', '19', '--numarasiz')", "'--plan', '20', '--numarasiz')"),
     ('ariza_8_53_54', 'ariza_8_55_58'), ('bag_8_53_54', 'bag_8_55_58'), ("'53', '54', '19'", "'55', '58', '20'"), ("'53', '54'", "'55', '58'"),
     ("_ON = {'8:53', '8:54'}", "_ON = {'8:55', '8:56', '8:57', '8:58'}"), ('range(53, 55)', 'range(55, 59)'), ('(53, 54)', '(55, 58)'),
     ('bekleyen_ariza_8_b15.txt', 'bekleyen_ariza_8_b19.txt'), ('geriye_donuk_8_b15k.txt', 'geriye_donuk_8_b19k.txt'),
     ("BOL = \"'Sebat; şeytanın süslemesi; Firavun âilesinin âdeti'\"", "BOL = \"'Ahdi bozanlar; kuvvet hazırlığı; barışa yönelme'\""),
     ('for _n in range(7, 63):', 'for _n in range(7, 64):'),
     ("B60, B61, B62 = [_R['B%d' % _n].splitlines() for _n in range(6, 63)]", "B60, B61, B62, B63 = [_R['B%d' % _n].splitlines() for _n in range(6, 64)]"),
     ("'B62_HEPSI': (B62[-1] if B62 else '?'),", "'B62_HEPSI': (B62[-1] if B62 else '?'), 'B63_HEPSI': (B63[-1] if B63 else '?'),"),
     ("B60, B61, B62): print(", "B60, B61, B62, B63): print("),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:56 kök نقض ('yenqudûne' 5. kelime — bozma): tetik listesinde yok; 8:57 kök شرد ('fe-şerrid' 5. kelime — dağıtma): tetik listesinde yok; 8:58 kök نبذ ('fe'nbiz' 6. kelime — atma): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20'):", out)
for l in out.split('\n'):
    for bad in ('b19/', "'19'", '8_53_54'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b20/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
