# sûre 7 blok 33 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py)
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:131', "''inde allâh lâkinne ekser'", 2, 'say 7:131 17-20', "harekesiz ''inde'llâhi ve lâkinne ekserahum' (17-20. kelime)", ('dizi 7 131 17 20', "'inde allâh lâkinne ekser", '17-20', 'biçim farkı (dizi 7 131 17 20): basılmamış eş zamir eki')),
]
'''
VF = '''VF_YAZI = {130: {1: "'ve le-qad'", 5: "'bi's-sinîne'", 6: "'ve naqsin'"}, 131: {1: "'fe-izâ'", 5: "'lenâ'", 6: "'hâzihî'", 7: "'ve in'", 11: "'bi-mûsâ'", 12: "'ve men'", 19: "'ve lâkinne'"}, 132: {1: "'ve qâlû'", 4: "'bihî'", 7: "'li-tesharenâ'", 8: "'bihâ'", 9: "'fe-mâ'", 11: "'leke'", 12: "'bi-mu'minîn'"}, 133: {1: "'fe-erselnâ'", 4: "'ve'l-cerâde'", 5: "'ve'l-qummale'", 6: "'ve'd-dafâdi'a'", 7: "'ve'd-deme'", 10: "'fe'stekberû'", 11: "'ve kânû'"}}
sys.path.insert(0, '/home/claude/b33/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b33/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 33 (7:130-133) ARIZA oluşturucu — bölüm 12-2'), ('/home/claude/b40/', '/home/claude/b33/'),
     ("es_edat.py', '40'", "es_edat.py', '33'"), ('range(1, 41)', 'range(1, 34)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '33', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_130_133'), ('bag_6_161_165', 'bag_7_130_133'), ('(161, 165)', '(130, 133)'), ("'161', '165', '40'", "'130', '133', '33'"), ("'161', '165'", "'130', '133'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:130', '7:131', '7:132', '7:133'}"), ('range(161, 166)', 'range(130, 134)'),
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
_AN = """ANILIS = "7:131 'fe-izâ' ('fe-izâ' 1. kelime — morph T, zaman); 7:131 kök سوأ ('seyyi'etun' 9. kelime — kötülük); 7:132 kök سحر ('li-tesharenâ' 7. kelime — büyü); 7:133 kök دمو ('ve'd-deme' 7. kelime — kan): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b33/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
