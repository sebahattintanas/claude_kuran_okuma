# sûre 7 blok 32 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm açılışı, BEK bekleyen_ariza_7_b31.txt'ten
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:127', "'qâle mele' min qavm fir'avn'", 2, 'say 7:127 1-5', "harekesiz 've qâle'l-mele'u min qavmi fir'avne' (1-5. kelime)", ('dizi 7 127 1 5', "qâle mele' min qavm fir'avn", '1-5', 'biçim farkı (dizi 7 127 1 5): 7:109 önek; öneksiz eş koşusu (dizi 7 127 1 5): 7:109 → önek kesilmiş sûre içi 2')),
 ('7:127', "'qâle mele' min qavm'", 3, 'say 7:127 1-4', "harekesiz 've qâle'l-mele'u min qavmi' (1-4. kelime)", ('dizi 7 127 1 4', "qâle mele' min qavm", '1-4', 'biçim farkı (dizi 7 127 1 4): 7:60 zamir eki, önek; 7:109 önek; öneksiz eş koşusu (dizi 7 127 1 4): 7:60 → önek kesilmiş sûre içi 1; 7:109 → önek kesilmiş sûre içi 2')),
 ('7:127', "'qutillu ibn yestahyî nisâ''", 2, 'say 7:127 15-18', "harekesiz 'se-nuqattilu ebnâ'ehum ve nestahyî nisâ'ehum' (15-18. kelime)", ('dizi 7 127 15 18', "qutillu ibn yestahyî nisâ'", '15-18', 'biçim farkı (dizi 7 127 15 18): basılmamış eş fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 127 15 18): basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:127', "'efsedu fî ard'", 3, 'say 7:127 9-11', "harekesiz 'li-yufsidû fi'l-ardi' (9-11. kelime)", ('dizi 7 127 9 11', 'efsedu fî ard', '9-11', 'biçim farkı (dizi 7 127 9 11): 7:56 fiil çekimi, zamir eki, önek; 7:85 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 127 9 11): 7:56 → önek kesilmiş sûre içi 2; 7:85 → önek kesilmiş sûre içi 2')),
]
'''
VF = '''VF_YAZI = {127: {1: "'ve qâle'", 6: "'e-tezeru'", 8: "'ve qavmehû'", 9: "'li-yufsidû'", 12: "'ve yezereke'", 13: "'ve âliheteke'", 15: "'se-nuqattilu'", 17: "'ve nestahyî'", 19: "'ve innâ'"}, 128: {3: "'li-qavmihî'", 5: "'bi'llâhi'", 6: "'ve'sbirû'", 9: "'li'llâhi'"}, 129: {7: "'ve min'", 17: "'ve yestaxlifekum'", 20: "'fe-yenzura'"}}
sys.path.insert(0, '/home/claude/b32/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b32/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 32 (7:127-129) ARIZA oluşturucu — bölüm 12-1'), ('/home/claude/b40/', '/home/claude/b32/'),
     ("es_edat.py', '40'", "es_edat.py', '32'"), ('range(1, 41)', 'range(1, 33)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '32', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_127_129'), ('bag_6_161_165', 'bag_7_127_129'), ('(161, 165)', '(127, 129)'), ("'161', '165', '40'", "'127', '129', '32'"), ("'161', '165'", "'127', '129'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:127', '7:128', '7:129'}"), ('range(161, 166)', 'range(127, 130)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b31k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Firavun kavmi; belalar; denizde boğulma'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 48): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47 = [_R['B%d' % _n].splitlines() for _n in range(6, 48)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47): print("),
     ("BEK = []", "BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b31.txt', encoding='utf-8').read() + ']'))"),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:127 kök قتل ('se-nuqattilu' 15. kelime — öldürme); 7:129 kök قبل ('qabli' 4. kelime — önce); 7:129 kök بعد ('ba'di' 8. kelime — sonra); 7:129 kök هلك ('yuhlike' 15. kelime — helâk): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b32/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
