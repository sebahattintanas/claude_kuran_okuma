# sûre 7 blok 34 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py)
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:136', "'bi-enne kezzebe âye kâne 'an ğâfil'", 2, 'say 7:136 6-11', "harekesiz 'bi-ennehum kezzebû bi-âyâtinâ ve kânû 'anhâ ğâfilîn' (6-11. kelime)", ('dizi 7 136 6 11', "enne kezzebe âye kâne 'an ğâfil", '6-11', 'biçim farkı (dizi 7 136 6 11): basılmamış eş yazım eş')),
]
'''
VF = '''VF_YAZI = {134: {1: "'ve lemmâ'", 8: "'lenâ'", 10: "'bi-mâ'", 13: "'le-in'", 17: "'le-nu'minenne'", 18: "'leke'", 19: "'ve le-nursilenne'"}, 135: {1: "'fe-lemmâ'"}, 136: {1: "'fe'ntaqamnâ'", 3: "'fe-ağraqnâhum'", 6: "'bi-ennehum'", 8: "'bi-âyâtinâ'", 9: "'ve kânû'"}, 137: {1: "'ve evrasnâ'", 8: "'ve meğâribehâ'", 12: "'ve temmet'", 19: "'bi-mâ'", 21: "'ve dammarnâ'", 26: "'ve qavmuhû'", 27: "'ve mâ'"}}
sys.path.insert(0, '/home/claude/b34/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b34/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 34 (7:134-137) ARIZA oluşturucu — bölüm 12-3'), ('/home/claude/b40/', '/home/claude/b34/'),
     ("es_edat.py', '40'", "es_edat.py', '34'"), ('range(1, 41)', 'range(1, 35)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '34', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_134_137'), ('bag_6_161_165', 'bag_7_134_137'), ('(161, 165)', '(134, 137)'), ("'161', '165', '40'", "'134', '137', '34'"), ("'161', '165'", "'134', '137'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:134', '7:135', '7:136', '7:137'}"), ('range(161, 166)', 'range(134, 138)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b31k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Firavun kavmi; belalar; denizde boğulma'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 48): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47 = [_R['B%d' % _n].splitlines() for _n in range(6, 48)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47): print("),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:134 'lemmâ' ('ve lemmâ' 1. kelime — morph T, zaman); 7:135 'lemmâ' ('fe-lemmâ' 1. kelime — morph T, zaman); 7:137 kök غرب ('ve meğâribehâ' 8. kelime — batı): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b34/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
