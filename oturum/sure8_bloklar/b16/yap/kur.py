# sûre 8 blok 16 ARIZA oluşturucusu — sûre 8 blok 15 üreticisinden (b15/yap/ariza_yap.py); bölüm 7 açılışı, BEK bekleyen_ariza_8_b15.txt'ten
import re
src = open('/home/claude/b15/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_16.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {45: {7: "'fe'sbutû'", 8: "'ve'zkuru'"}, 46: {1: "'ve atî'u'", 3: "'ve rasûlehû'", 4: "'ve lâ'", 6: "'fe-tefşelû'", 7: "'ve tezhebe'", 9: "'ve'sbirû'"}, 47: {1: "'ve lâ'", 8: "'ve ri'â'e'", 10: "'ve yesuddûne'", 14: "'ve'llâhu'"}}
sys.path.insert(0, '/home/claude/b16/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b16/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 15 (8:43-44) ARIZA oluşturucu — bölüm 6-2', '# sûre 8 blok 16 (8:45-47) ARIZA oluşturucu — bölüm 7-1'), ('/home/claude/b15/', '/home/claude/b16/'),
     ("es_edat.py', '15'", "es_edat.py', '16'"), ('range(1, 16)', 'range(1, 17)'),
     ("'--plan', '15', '--numarasiz')", "'--plan', '16', '--numarasiz')"),
     ('ariza_8_43_44', 'ariza_8_45_47'), ('bag_8_43_44', 'bag_8_45_47'), ("'43', '44', '15'", "'45', '47', '16'"), ("'43', '44'", "'45', '47'"),
     ("_ON = {'8:43', '8:44'}", "_ON = {'8:45', '8:46', '8:47'}"), ('range(43, 45)', 'range(45, 48)'), ('(43, 44)', '(45, 47)'),
     ('bekleyen_ariza_8_b13.txt', 'bekleyen_ariza_8_b15.txt'), ('geriye_donuk_8_b13k.txt', 'geriye_donuk_8_b15k.txt'),
     ("BOL = \"'Beşte bir; furkan günü; iki topluluğun karşılaşması'\"", "BOL = \"'Sebat; şeytanın süslemesi; Firavun âilesinin âdeti'\""),
     ('for _n in range(7, 62):', 'for _n in range(7, 63):'),
     ("B55, B56, B57, B58, B59, B60, B61 = [_R['B%d' % _n].splitlines() for _n in range(6, 62)]", "B55, B56, B57, B58, B59, B60, B61, B62 = [_R['B%d' % _n].splitlines() for _n in range(6, 63)]"),
     ("'B61_HEPSI': (B61[-1] if B61 else '?'),", "'B61_HEPSI': (B61[-1] if B61 else '?'), 'B62_HEPSI': (B62[-1] if B62 else '?'),"),
     ("B55, B56, B57, B58, B59, B60, B61): print(", "B55, B56, B57, B58, B59, B60, B61, B62): print("),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:45 kök yok ('izâ' 4. kelime — zaman, morph T): tetik listesinde yok; 8:46 kök فشل ('fe-tefşelû' 6. kelime — yılgınlık): tetik listesinde yok; 8:47 kök صدد ('ve yesuddûne' 10. kelime — alıkoyma): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15'\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16'):", out)
for l in out.split('\n'):
    for bad in ('b15/', '8_43_44'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b16/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
