# sûre 8 blok 1 ARIZA oluşturucusu — sûre 7 blok 54 üreticisinden (s7/b54/yap/ariza_yap.py); bölüm açılışı, BEK devir notundan
import re
src = open('/home/claude/s7/b54/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_01.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {1: {7: "'ve'r-rasûli'", 8: "'fe'tteqû'", 10: "'ve aslihû'", 13: "'ve atî'û'", 15: "'ve rasûlehû'"}, 2: {9: "'ve izâ'", 15: "'ve 'alâ'"}, 3: {4: "'ve mimmâ'"}, 4: {9: "'ve mağfiretun'", 10: "'ve rizqun'"}}
sys.path.insert(0, '/home/claude/b01/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b01/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 7 blok 54 (7:203-206) ARIZA oluşturucu — bölüm 20-2', '# sûre 8 blok 1 (8:1-4) ARIZA oluşturucu — bölüm 1-1'), ('/home/claude/b54/', '/home/claude/b01/'),
     ("es_edat.py', '54'", "es_edat.py', '01'"), ('range(1, 55)', 'range(1, 2)'),
     ("'--plan', '54', '--numarasiz')", "'--plan', '1', '--numarasiz')"),
     ('ariza_7_203_206', 'ariza_8_1_4'), ('bag_7_203_206', 'bag_8_1_4'), ("'203', '206', '54'", "'1', '4', '01'"), ("'203', '206'", "'1', '4'"),
     ("_ON = {'7:203', '7:204', '7:205', '7:206'}", "_ON = {'8:1', '8:2', '8:3', '8:4'}"), ('range(203, 207)', 'range(1, 5)'), ('(203, 206)', '(1, 4)'),
     ("x.startswith('7:')", "x.startswith('8:')"), ("== '7:%d' % a_", "== '8:%d' % a_"), ("return '7:%d: %s'", "return '8:%d: %s'"), ("r'\\b7:%d:\\d+'", "r'\\b8:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_7_*.txt')", "glob.glob('/home/claude/yamalar/ariza_8_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_7_b52k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b54k.txt'"),
     ("BOL = \"'Affı tut; Kur\\'an okununca; Rabbini an'\"", "BOL = \"'Enfâl sorusu; müminlerin nitelikleri'\""),
     ("for _n in range(7, 56): _J", "for _n in range(7, 57): _J"), ("B53, B54, B55 = [", "B53, B54, B55, B56 = ["), ("for _n in range(6, 56)]", "for _n in range(6, 57)]"),
     ("'B55_HEPSI': (B55[-1] if B55 else '?'),", "'B55_HEPSI': (B55[-1] if B55 else '?'), 'B56_HEPSI': (B56[-1] if B56 else '?'),"),
     ("B53, B54, B55): print(", "B53, B54, B55, B56): print("),
     ("sûre 7'nin okunmuş bütün ARIZA dosyaları", "sûre 8'in okunmuş bütün ARIZA dosyaları"),
     ("BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b52.txt', encoding='utf-8').read() + ']'))", "BEK = [l.strip().rstrip(',') for l in open('/home/claude/yamalar/devir_7_206.txt', encoding='utf-8') if l.startswith('  \"devir (')]; BEK = [ast.literal_eval(x) for x in BEK]"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:2 kök yok ('izâ' 4. kelime — zaman, morph T): tetik listesinde yok; 8:2 kök yok ('ve izâ' 9. kelime — zaman, morph T): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01',):", out)
for l in out.split('\n'):
    for bad in ('b54', "'54'", "'203'", "'206'", '7_203_206', "'7:", 's7/', 'b52k'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b01/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
