# sûre 7 blok 38 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm açılışı, BEK bekleyen_ariza_7_b37.txt'ten
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:149', "'kâne min xâsir'", 2, 'say 7:149 16-18', "harekesiz 'le-nekûnenne mine'l-xâsirîn' (16-18. kelime)", ('dizi 7 149 16 18', 'kâne min xâsir', '16-18', 'biçim farkı (dizi 7 149 16 18): 7:23 yazım eş')),
 ('7:150', "'lâ ce'ale ma'a qavm zâlim'", 2, 'say 7:150 35-39', "harekesiz 've lâ tec'alnî ma'a'l-qavmi'z-zâlimîn' (35-39. kelime)", ('dizi 7 150 35 39', "lâ ce'ale ma'a qavm zâlim", '35-39', 'biçim farkı (dizi 7 150 35 39): 7:47 zamir eki, önek; öneksiz eş koşusu (dizi 7 150 35 39): 7:47 → önek kesilmiş sûre içi 1')),
 ('7:150', "'xalefe min ba'd'", 2, 'say 7:150 10-12', "harekesiz 'xaleftumûnî min ba'dî' (10-12. kelime)", ('dizi 7 150 10 12', "xalefe min ba'd", '10-12', 'biçim farkı (dizi 7 150 10 12): basılmamış eş fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 150 10 12): basılmamış eş → önek kesilmiş sûre içi 1')),
]
'''
VF = '''VF_YAZI = {148: {1: "'ve'ttexaze'", 10: "'lehû'", 12: "'e-lem'", 17: "'ve lâ'", 21: "'ve kânû'"}, 149: {1: "'ve lemmâ'", 5: "'ve raev'", 10: "'le-in'", 14: "'ve yağfir'", 15: "'lenâ'", 16: "'le-nekûnenne'"}, 150: {1: "'ve lemmâ'", 13: "'e-'aciltum'", 16: "'ve elqâ'", 18: "'ve exaze'", 19: "'bi-ra'si'", 29: "'ve kâdû'", 31: "'fe-lâ'", 33: "'biye'", 35: "'ve lâ'"}}
sys.path.insert(0, '/home/claude/b38/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b38/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 37 (7:148-150) ARIZA oluşturucu — bölüm 14-1'), ('/home/claude/b40/', '/home/claude/b38/'),
     ("es_edat.py', '40'", "es_edat.py', '38'"), ('range(1, 41)', 'range(1, 39)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '38', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_148_150'), ('bag_6_161_165', 'bag_7_148_150'), ('(161, 165)', '(148, 150)'), ("'161', '165', '40'", "'148', '150', '38'"), ("'161', '165'", "'148', '150'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:148', '7:149', '7:150'}"), ('range(161, 166)', 'range(148, 151)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b37k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Buzağı; Mûsâ\'nın dönüşü; yetmiş kişi'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 50): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49 = [_R['B%d' % _n].splitlines() for _n in range(6, 50)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49): print("),
     ("BEK = []", "BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b37.txt', encoding='utf-8').read() + ']'))"),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:148 kök بعد ('ba'dihî' 5. kelime — sonra); 7:148 kök جسد ('ceseden' 9. kelime — gövde, heykel); 7:149 'lemmâ' ('ve lemmâ' 1. kelime — morph T, zaman); 7:150 'lemmâ' ('ve lemmâ' 1. kelime — morph T, zaman); 7:150 kök بعد ('ba'dî' 12. kelime — sonra); 7:150 kök رأس ('bi-ra'si' 19. kelime — baş); 7:150 kök قتل ('yaqtulûnenî' 30. kelime — öldürme): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b38/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
