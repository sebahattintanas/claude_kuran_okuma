# sûre 8 blok 26 ARIZA oluşturucusu — sûre 8 blok 25 üreticisinden (b25/yap/ariza_yap.py); bölüm 10 açılışı, BEK bekleyen_ariza_8_b25.txt'ten
import re
src = open('/home/claude/b25/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\n_OL = [l.replace') + 1; k1 = src.index('\ndef yaz(II):')
R5 = "R5 = [\n" + open('/tmp/r5_26.txt', encoding='utf-8').read().rstrip('\n') + "\n]\n"
VF = '''VF_YAZI = {72: {4: "'ve hâcerû'", 5: "'ve câhedû'", 7: "'ve enfusihim'", 11: "'ve'llezîne'", 13: "'ve nasarû'", 18: "'ve'llezîne'", 20: "'ve lem'", 30: "'ve ini'", 34: "'fe-'aleykumu'", 40: "'ve beynehum'", 42: "'ve'llâhu'"}, 73: {1: "'ve'llezîne'", 12: "'ve fesâdun'"}}
sys.path.insert(0, '/home/claude/b26/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b26/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 8 blok 25 (8:70-71) ARIZA oluşturucu — bölüm 9-3', '# sûre 8 blok 26 (8:72-73) ARIZA oluşturucu — bölüm 10-1'), ('/home/claude/b25/', '/home/claude/b26/'),
     ("es_edat.py', '25'", "es_edat.py', '26'"), ('range(1, 26)', 'range(1, 27)'),
     ("'--plan', '25', '--numarasiz')", "'--plan', '26', '--numarasiz')"),
     ('ariza_8_70_71', 'ariza_8_72_73'), ('bag_8_70_71', 'bag_8_72_73'), ("'70', '71', '25'", "'72', '73', '26'"), ("'70', '71'", "'72', '73'"),
     ("_ON = {'8:70', '8:71'}", "_ON = {'8:72', '8:73'}"), ('range(70, 72)', 'range(72, 74)'), ('(70, 71)', '(72, 73)'),
     ('bekleyen_ariza_8_b22.txt', 'bekleyen_ariza_8_b25.txt'), ('geriye_donuk_8_b22k.txt', 'geriye_donuk_8_b25k.txt'),
     ("BOL = \"'Sayı oranı; esirler'\"", "BOL = \"'Hicret, cihad ve velâyet'\""),
     ('for _n in range(7, 65):', 'for _n in range(7, 66):'),
     ("B60, B61, B62, B63, B64 = [_R['B%d' % _n].splitlines() for _n in range(6, 65)]", "B60, B61, B62, B63, B64, B65 = [_R['B%d' % _n].splitlines() for _n in range(6, 66)]"),
     ("'B64_HEPSI': (B64[-1] if B64 else '?'),", "'B64_HEPSI': (B64[-1] if B64 else '?'), 'B65_HEPSI': (B65[-1] if B65 else '?'),"),
     ("B60, B61, B62, B63, B64): print(", "B60, B61, B62, B63, B64, B65): print("),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "8:72 kök نفس ('enfusihim' 7. kelime — can): tetik listesinde yok; 8:72 kök ولي ('evliyâ'u' 16. kelime — veli): tetik listesinde yok; 8:72 kök ولي ('velâyetihim' 25. kelime — velâyet): tetik listesinde yok; 8:73 kök ولي ('evliyâ'u' 4. kelime — veli): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = out.replace("for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25'):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26'):")
for l in out.split('\n'):
    for bad in ('b25/', "'25'", '8_70_71'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b26/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
