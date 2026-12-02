# sûre 7 blok 51 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm 19-1
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:189', "'kâne min şâkir'", 2, 'say 7:189 27-29', "harekesiz 'le-nekûnenne mine'ş-şâkirîn' (27-29. kelime)", ('dizi 7 189 27 29', 'kâne min şâkir', '27-29', 'biçim farkı (dizi 7 189 27 29): 7:144 fiil çekimi, önek; öneksiz eş koşusu (dizi 7 189 27 29): 7:144 → önek kesilmiş sûre içi 1')),
 ('7:192', "'nasr lâ nefs nasara'", 2, 'say 7:192 4-7', "harekesiz 'nasran ve lâ enfusehum yansurûn' (4-7. kelime)", ('dizi 7 192 4 7', 'nasr lâ nefs nasara', '4-7', 'biçim farkı (dizi 7 192 4 7): basılmamış eş zamir eki')),
 ('7:193', "'de'â ilâ hudâ lâ'", 2, 'say 7:193 2-5', "harekesiz 'ted'ûhum ile'l-hudâ lâ' (2-5. kelime)", ('dizi 7 193 2 5', "de'â ilâ hudâ lâ", '2-5', 'biçim farkı (dizi 7 193 2 5): basılmamış eş yazım eş')),
]
'''
VF = '''VF_YAZI = {189: {7: "'ve ce'ale'", 12: "'fe-lemmâ'", 17: "'fe-merret'", 19: "'fe-lemmâ'"}, 190: {1: "'fe-lemmâ'", 9: "'fe-te'âle'"}, 191: {6: "'ve hum'"}, 192: {1: "'ve lâ'", 5: "'ve lâ'"}, 193: {1: "'ve in'"}}
sys.path.insert(0, '/home/claude/b51/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b51/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 51 (7:189-193) ARIZA oluşturucu — bölüm 19-1'), ('/home/claude/b40/', '/home/claude/b51/'),
     ("es_edat.py', '40'", "es_edat.py', '51'"), ('range(1, 41)', 'range(1, 52)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '51', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_189_193'), ('bag_6_161_165', 'bag_7_189_193'), ('(161, 165)', '(189, 193)'), ("'161', '165', '40'", "'189', '193', '51'"), ("'161', '165'", "'189', '193'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:189', '7:190', '7:191', '7:192', '7:193'}"), ('range(161, 166)', 'range(189, 194)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b50k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Bir candan yaratma; ortak koşulanların güçsüzlüğü'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 55): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54 = [_R['B%d' % _n].splitlines() for _n in range(6, 55)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'), 'B54_HEPSI': (B54[-1] if B54 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54): print("),
     ("BEK = []", "BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b50.txt', encoding='utf-8').read() + ']'))"),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:189 'lemmâ' ('fe-lemmâ' 12. kelime — morph T, zaman); 7:189 'lemmâ' ('fe-lemmâ' 19. kelime — morph T, zaman); 7:190 'lemmâ' ('fe-lemmâ' 1. kelime — morph T, zaman); 7:189 kök نفس ('nefsin' 5. kelime — can): tetik listesinde yok; 7:192 kök نفس ('enfusehum' 6. kelime — kendi): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46', '47', '48', '49', '50', '51'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b51/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
