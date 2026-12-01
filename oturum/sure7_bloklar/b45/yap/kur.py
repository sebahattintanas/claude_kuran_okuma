# sûre 7 blok 45 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm 16-3
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:169', "'en lâ qâle 'alâ allâh illâ haqq'", 2, 'say 7:169 24-30', "harekesiz 'en lâ yeqûlû 'ala'llâhi illa'l-haqqa' (24-30. kelime)", ('dizi 7 169 24 30', "en lâ qâle 'alâ allâh illâ haqq", '24-30', 'biçim farkı (dizi 7 169 24 30): 7:105 fiil çekimi, zamir eki')),
 ('7:169', "'qâle 'alâ allâh'", 4, 'say 7:169 26-28', "harekesiz 'yeqûlû 'ala'llâhi' (26-28. kelime)", ('dizi 7 169 26 28', "qâle 'alâ allâh", '26-28', 'biçim farkı (dizi 7 169 26 28): 7:28 fiil çekimi, zamir eki, önek; 7:33 fiil çekimi, zamir eki; 7:105 fiil çekimi, zamir eki; öneksiz eş koşusu (dizi 7 169 26 28): 7:28 → önek kesilmiş sûre içi 1; 7:33 → önek kesilmiş sûre içi 1; 7:105 → önek kesilmiş sûre içi 1')),
 ('7:169', "'xalefe min ba'd'", 2, 'say 7:169 1-3', "harekesiz 'fe-xalefe min ba'dihim' (1-3. kelime)", ('dizi 7 169 1 3', "xalefe min ba'd", '1-3', 'biçim farkı (dizi 7 169 1 3): 7:150 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 169 1 3): 7:150 → önek kesilmiş sûre içi 1')),
 ('7:171', "'exaze mâ âtâ'", 2, 'say 7:171 11-13', "harekesiz 'xuzû mâ âteynâkum' (11-13. kelime)", ('dizi 7 171 11 13', 'exaze mâ âtâ', '11-13', 'biçim farkı (dizi 7 171 11 13): 7:144 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 171 11 13): 7:144 → önek kesilmiş sûre içi 1')),
]
'''
VF = '''VF_YAZI = {169: {1: "'fe-xalefe'", 11: "'ve yeqûlûne'", 12: "'se-yuğferu'", 13: "'lenâ'", 14: "'ve in'", 19: "'e-lem'", 31: "'ve deresû'", 34: "'ve'd-dâru'", 37: "'li'llezîne'", 39: "'e-fe-lâ'"}, 170: {1: "'ve'llezîne'", 3: "'bi'l-kitâbi'", 4: "'ve eqâmu'"}, 171: {1: "'ve iz'", 7: "'ve zannû'", 10: "'bihim'", 14: "'bi-quvvetin'", 15: "'ve'zkurû'"}}
sys.path.insert(0, '/home/claude/b45/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b45/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 45 (7:169-171) ARIZA oluşturucu — bölüm 16-3'), ('/home/claude/b40/', '/home/claude/b45/'),
     ("es_edat.py', '40'", "es_edat.py', '45'"), ('range(1, 41)', 'range(1, 46)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '45', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_169_171'), ('bag_6_161_165', 'bag_7_169_171'), ('(161, 165)', '(169, 171)'), ("'161', '165', '40'", "'169', '171', '45'"), ("'161', '165'", "'169', '171'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:169', '7:170', '7:171'}"), ('range(161, 166)', 'range(169, 172)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b42k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Cumartesi; Kitab\\'ın mirasçıları; dağın kaldırılması'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 52): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51 = [_R['B%d' % _n].splitlines() for _n in range(6, 52)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51): print("),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:169 'fe-xalefe' (1. kelime — morph REM); 7:169 kök بعد ('ba'dihim' 3. kelime — sonra): tetik listesinde yok; 7:169 kök عرض (''arada' 8. kelime ve ''aradun' 16. kelime — geçici mal): tetik listesinde yok; 7:169 kök دنو ('l-ednâ' 10. kelime — aşağı dünya): tetik listesinde yok; 7:169 kök أخر ('l-âxiratu' 35. kelime — âhiret): tetik listesinde yok; 7:171 've iz' (1. kelime — morph T, zaman)"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '45'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b45/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
