# sûre 7 blok 40 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py)
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:155', "'ehleke mâ fe'ale'", 2, 'say 7:155 18-20', "harekesiz 'e-tuhlikunâ bimâ fe'ale' (18-20. kelime)", ('dizi 7 155 18 20', "ehleke mâ fe'ale", '18-20', 'biçim farkı (dizi 7 155 18 20): basılmamış eş önek; öneksiz eş koşusu (dizi 7 155 18 20): basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:155', "'ğafera _ rahime'", 2, 'say 7:155 36-38', "harekesiz 'fe'ğfir lenâ ve'rhamnâ' (36-38. kelime)", ('dizi 7 155 36 38', 'ğafera _ rahime', '36-38', 'biçim farkı (dizi 7 155 36 38): 7:23 fiil çekimi, önek; öneksiz eş koşusu (dizi 7 155 36 38): 7:23 → önek kesilmiş sûre içi 1')),
]
'''
VF = '''VF_YAZI = {155: {1: "'ve'xtâra'", 6: "'li-mîqâtinâ'", 7: "'fe-lemmâ'", 17: "'ve iyyâye'", 18: "'e-tuhlikunâ'", 19: "'bimâ'", 28: "'bihâ'", 31: "'ve tehdî'", 36: "'fe'ğfir'", 37: "'lenâ'", 38: "'ve'rhamnâ'", 39: "'ve ente'"}, 156: {1: "'ve'ktub'", 2: "'lenâ'", 7: "'ve fi'l-âxirati'", 15: "'bihî'", 18: "'ve rahmetî'", 22: "'fe-se-ektubuhâ'", 23: "'li'llezîne'", 25: "'ve yu'tûne'", 27: "'ve'llezîne'", 29: "'bi-âyâtinâ'"}}
sys.path.insert(0, '/home/claude/b40/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b40/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 40 (7:155-156) ARIZA oluşturucu — bölüm 14-3'), ('/home/claude/b40/', '/home/claude/b40/'),
     ("es_edat.py', '40'", "es_edat.py', '40'"), ('range(1, 41)', 'range(1, 41)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '40', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_155_156'), ('bag_6_161_165', 'bag_7_155_156'), ('(161, 165)', '(155, 156)'), ("'161', '165', '40'", "'155', '156', '40'"), ("'161', '165'", "'155', '156'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:155', '7:156'}"), ('range(161, 166)', 'range(155, 157)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b37k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Buzağı; Mûsâ\'nın dönüşü; yetmiş kişi'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 50): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49 = [_R['B%d' % _n].splitlines() for _n in range(6, 50)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49): print("),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:155 kök رجل ('raculen' 5. kelime — adam); 7:155 kök وقت ('li-mîqâtinâ' 6. kelime — vakit); 7:155 'lemmâ' ('fe-lemmâ' 7. kelime — morph T, zaman); 7:155 kök هلك ('ehlektehum' 14. kelime, 'e-tuhlikunâ' 18. kelime — helâk); 7:155 kök قبل ('qablu' 16. kelime — önce); 7:155 kök ولي ('veliyyunâ' 35. kelime — dost); 7:156 kök دنو ('d-dunyâ' 5. kelime — dünya); 7:156 kök أخر ('l-âxirati' 8. kelime — âhiret): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b40/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
