# sûre 8 blok 2 ARIZA oluşturucusu — sûre 8 blok 1 üreticisinden (b01/yap/ariza_yap.py); bölüm 2 açılışı, BEK bekleyen_ariza_8_b01.txt'ten
import re
src = open('/home/claude/b01/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_02.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {5: {7: "'ve inne'"}, 6: {10: "'ve hum'"}, 7: {1: "'ve iz'", 8: "'ve teveddûne'", 15: "'ve yurîdu'llâhu'", 21: "'ve yaqta'a'"}, 8: {3: "'ve yubtile'", 5: "'ve lev'"}}
sys.path.insert(0, '/home/claude/b02/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b02/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 1 (8:1-4) ARIZA oluşturucu — bölüm 1-1', '# sûre 8 blok 2 (8:5-8) ARIZA oluşturucu — bölüm 2-1'), ('/home/claude/b01/', '/home/claude/b02/'),
     ("es_edat.py', '01'", "es_edat.py', '02'"), ('range(1, 2)', 'range(1, 3)'),
     ("'--plan', '1', '--numarasiz')", "'--plan', '2', '--numarasiz')"),
     ('ariza_8_1_4', 'ariza_8_5_8'), ('bag_8_1_4', 'bag_8_5_8'), ("'1', '4', '01'", "'5', '8', '02'"), ("'1', '4'", "'5', '8'"),
     ("_ON = {'8:1', '8:2', '8:3', '8:4'}", "_ON = {'8:5', '8:6', '8:7', '8:8'}"), ('range(1, 5)', 'range(5, 9)'), ('(1, 4)', '(5, 8)'),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_7_b54k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_8_b01k.txt'"),
     ("BOL = \"'Enfâl sorusu; müminlerin nitelikleri'\"", "BOL = \"'Bedir\\'e çıkış; meleklerle yardım'\""),
     ("for _n in range(7, 57): _J", "for _n in range(7, 58): _J"), ("B53, B54, B55, B56 = [", "B53, B54, B55, B56, B57 = ["), ("for _n in range(6, 57)]", "for _n in range(6, 58)]"),
     ("'B56_HEPSI': (B56[-1] if B56 else '?'),", "'B56_HEPSI': (B56[-1] if B56 else '?'), 'B57_HEPSI': (B57[-1] if B57 else '?'),"),
     ("B53, B54, B55, B56): print(", "B53, B54, B55, B56, B57): print("),
     ("BEK = [l.strip().rstrip(',') for l in open('/home/claude/yamalar/devir_7_206.txt', encoding='utf-8') if l.startswith('  \"devir (')]; BEK = [ast.literal_eval(x) for x in BEK]", "BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_8_b01.txt', encoding='utf-8').read() + ']'))"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:6 kök بعد ('ba'demâ' 4. kelime — sonra, morph T): tetik listesinde yok; 8:7 kök yok ('ve iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:7 kök قطع ('ve yaqta'a' 21. kelime — kesme): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01',\):", "for nn in ('01', '02'):", out)
for l in out.split('\n'):
    for bad in ('b01', "'01'", "'1', '4'", '8_1_4', "'8:1'", 'b54k'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b02/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
