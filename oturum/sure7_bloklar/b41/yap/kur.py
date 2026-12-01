# sûre 7 blok 41 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm açılışı, BEK bekleyen_ariza_7_b40.txt'ten
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:157', "'rasûl nebiyy ummiyy ellezî'", 2, 'say 7:157 3-6', "harekesiz 'r-rasûle'n-nebiyye'l-ummiyye'llezî' (3-6. kelime)", ('dizi 7 157 3 6', 'rasûl nebiyy ummiyy ellezî', '3-6', "biçim farkı (dizi 7 157 3 6): 7:158 i'râb, zamir eki, önek; öneksiz eş koşusu (dizi 7 157 3 6): 7:158 → önek kesilmiş sûre içi 1")),
 ('7:158', "'semâ' ard lâ'", 2, 'say 7:158 12-14', "harekesiz 's-semâvâti ve'l-ardi lâ' (12-14. kelime)", ('dizi 7 158 12 14', "semâ' ard lâ", '12-14', 'biçim farkı (dizi 7 158 12 14): basılmamış eş yazım eş')),
 ('7:158', "'rasûl nebiyy ummiyy ellezî'", 2, 'say 7:158 22-25', "harekesiz 've rasûlihi'n-nebiyyi'l-ummiyyi'llezî' (22-25. kelime)", ('dizi 7 158 22 25', 'rasûl nebiyy ummiyy ellezî', '22-25', "biçim farkı (dizi 7 158 22 25): 7:157 i'râb, zamir eki, önek; öneksiz eş koşusu (dizi 7 158 22 25): 7:157 → önek kesilmiş sûre içi 1")),
]
'''
VF = '''VF_YAZI = {157: {12: "'ve'l-incîli'", 14: "'bi'l-ma'rûfi'", 15: "'ve yenhâhum'", 18: "'ve yuhillu'", 19: "'lehumu'", 21: "'ve yuharrimu'", 24: "'ve yeda'u'", 27: "'ve'l-ağlâle'", 31: "'fe'llezîne'", 33: "'bihî'", 34: "'ve 'azzerûhu'", 35: "'ve nasarûhu'", 36: "'ve'ttebe'u'"}, 158: {2: "'yâ eyyuhe'n-nâsu'", 10: "'lehû'", 13: "'ve'l-ardi'", 19: "'ve yumîtu'", 20: "'fe-âminû'", 21: "'bi'llâhi'", 22: "'ve rasûlihi'", 27: "'bi'llâhi'", 28: "'ve kelimâtihî'", 29: "'ve'ttebi'ûhu'"}}
sys.path.insert(0, '/home/claude/b41/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b41/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 41 (7:157-158) ARIZA oluşturucu — bölüm 15-1'), ('/home/claude/b40/', '/home/claude/b41/'),
     ("es_edat.py', '40'", "es_edat.py', '41'"), ('range(1, 41)', 'range(1, 42)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '41', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_157_158'), ('bag_6_161_165', 'bag_7_157_158'), ('(161, 165)', '(157, 158)'), ("'161', '165', '40'", "'157', '158', '41'"), ("'161', '165'", "'157', '158'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:157', '7:158'}"), ('range(161, 166)', 'range(157, 159)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b40k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Ümmî elçi; on iki oymak'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 51): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50 = [_R['B%d' % _n].splitlines() for _n in range(6, 51)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50): print("),
     ("BEK = []", "BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b40.txt', encoding='utf-8').read() + ']'))"),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:157 kök غلل ('l-ağlâle' 27. kelime — zincir); 7:158 kök جمع ('cemî'an' 8. kelime — toplama): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b41/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
