# sûre 7 blok 42 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm kapanışı
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:159', "'umme hedâ haqq _ 'adele'", 2, 'say 7:159 4-8', "harekesiz 'ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn' (4-8. kelime)", ('dizi 7 159 4 8', "umme hedâ haqq _ 'adele", '4-8', 'biçim farkı (dizi 7 159 4 8): basılmamış eş yazım eş')),
 ('7:160', "'evhâ ilâ mûsâ'", 2, 'say 7:160 6-8', "harekesiz 've evhaynâ ilâ mûsâ' (6-8. kelime)", ('dizi 7 160 6 8', 'evhâ ilâ mûsâ', '6-8', 'biçim farkı (dizi 7 160 6 8): 7:117 yazım eş')),
]
'''
VF = '''VF_YAZI = {159: {1: "'ve min'", 6: "'bi'l-haqqi'", 7: "'ve bihî'"}, 160: {1: "'ve qatta'nâhumu'", 6: "'ve evhaynâ'", 14: "'bi-'asâke'", 16: "'fe'nbeceset'", 26: "'ve zallelnâ'", 29: "'ve enzelnâ'", 32: "'ve's-selvâ'", 38: "'ve mâ'", 40: "'ve lâkin'"}, 161: {1: "'ve iz'", 3: "'lehumu'", 7: "'ve kulû'", 11: "'ve qûlû'", 13: "'ve'dxulu'", 17: "'lekum'", 19: "'se-nezîdu'"}, 162: {1: "'fe-beddele'", 9: "'lehum'", 10: "'fe-erselnâ'", 15: "'bimâ'"}}
sys.path.insert(0, '/home/claude/b42/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b42/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 42 (7:159-162) ARIZA oluşturucu — bölüm 15-2'), ('/home/claude/b40/', '/home/claude/b42/'),
     ("es_edat.py', '40'", "es_edat.py', '42'"), ('range(1, 41)', 'range(1, 43)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '42', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_159_162'), ('bag_6_161_165', 'bag_7_159_162'), ('(161, 165)', '(159, 162)'), ("'161', '165', '40'", "'159', '162', '42'"), ("'161', '165'", "'159', '162'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:159', '7:160', '7:161', '7:162'}"), ('range(161, 166)', 'range(159, 163)'),
     ('x = sorted(_UA.get(a_, set()) - _ON - ka,', "x = sorted(_UA.get(a_, set()) - _ON - ka - ({'4:154'} if a_ == 162 else set()),"),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b40k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Ümmî elçi; on iki oymak'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 51): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50 = [_R['B%d' % _n].splitlines() for _n in range(6, 51)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50): print("),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:160 kök قطع ('ve qatta'nâhumu' 1. kelime — ayır-): tetik listesinde yok; 7:160 'iz' (9. kelime — morph T, zaman); 7:160 kök نفس ('enfusehum' 42. kelime — kendi): tetik listesinde yok; 7:161 've iz' (1. kelime — morph T, zaman)"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b42/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
