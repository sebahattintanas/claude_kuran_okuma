# sûre 7 blok 47 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm 17-2
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:176', "'mesel qavm ellezî kezzebe âye'", 2, 'say 7:176 22-26', "harekesiz 'meselu'l-qavmi'llezîne kezzebû bi-âyâtinâ' (22-26. kelime)", ('dizi 7 176 22 26', 'mesel qavm ellezî kezzebe âye', '22-26', 'biçim farkı (dizi 7 176 22 26): 7:177 elif yazımı')),
 ('7:176', "'ellezî kezzebe âye'", 5, 'say 7:176 24-26', "harekesiz 'llezîne kezzebû bi-âyâtinâ' (24-26. kelime); biçim öğesi 'ellezî' / 've-ellezî' önek (lemma dizisi sûre içi 8, nakarat3 5 — ölçüm ham kalıbı 've' önekli eşleri ayırıyor)", ('dizi 7 176 24 26', 'ellezî kezzebe âye', '24-26', 'biçim farkı (dizi 7 176 24 26): 7:36 önek; 7:40 yazım eş; 7:64 yazım eş; 7:72 yazım eş; 7:147 önek; 7:177 yazım eş; basılmamış eş önek; öneksiz eş koşusu (dizi 7 176 24 26): 7:36 → önek kesilmiş sûre içi 3; 7:40 → önek kesilmiş sûre içi 7; 7:64 → önek kesilmiş sûre içi 1; 7:72 → önek kesilmiş sûre içi 7; 7:147 → önek kesilmiş sûre içi 3; 7:177 → önek kesilmiş sûre içi 7; basılmamış eş → önek kesilmiş sûre içi 3')),
 ('7:177', "'mesel qavm ellezî kezzebe âye'", 2, 'say 7:177 2-6', "harekesiz 'meselen el-qavmu'llezîne kezzebû bi-âyâtinâ' (2-6. kelime)", ('dizi 7 177 2 6', 'mesel qavm ellezî kezzebe âye', '2-6', 'biçim farkı (dizi 7 177 2 6): 7:176 elif yazımı')),
 ('7:177', "'ellezî kezzebe âye'", 5, 'say 7:177 4-6', "harekesiz 'llezîne kezzebû bi-âyâtinâ' (4-6. kelime); biçim öğesi 'ellezî' / 've-ellezî' önek (lemma dizisi sûre içi 8, nakarat3 5 — ölçüm ham kalıbı 've' önekli eşleri ayırıyor)", ('dizi 7 177 4 6', 'ellezî kezzebe âye', '4-6', 'biçim farkı (dizi 7 177 4 6): 7:36 önek; 7:40 yazım eş; 7:64 yazım eş; 7:72 yazım eş; 7:147 önek; 7:176 yazım eş; basılmamış eş önek; öneksiz eş koşusu (dizi 7 177 4 6): 7:36 → önek kesilmiş sûre içi 3; 7:40 → önek kesilmiş sûre içi 7; 7:64 → önek kesilmiş sûre içi 1; 7:72 → önek kesilmiş sûre içi 7; 7:147 → önek kesilmiş sûre içi 3; 7:176 → önek kesilmiş sûre içi 7; basılmamış eş → önek kesilmiş sûre içi 3')),
]
'''
VF = '''VF_YAZI = {175: {1: "'ve-tlu'", 7: "'fe-nselexa'", 9: "'fe-etbe'ahu'", 11: "'fe-kâne'"}, 176: {1: "'ve lev'", 3: "'le-rafa'nâhu'", 4: "'bihâ'", 5: "'ve lâkinnehû'", 9: "'ve-ttebe'a'", 11: "'fe-meseluhû'", 12: "'ke-meseli'", 26: "'bi-âyâtinâ'", 27: "'fa-qsusi'"}, 177: {6: "'bi-âyâtinâ'", 7: "'ve enfusehum'"}}
sys.path.insert(0, '/home/claude/b47/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b47/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 47 (7:175-177) ARIZA oluşturucu — bölüm 17-2'), ('/home/claude/b40/', '/home/claude/b47/'),
     ("es_edat.py', '40'", "es_edat.py', '47'"), ('range(1, 41)', 'range(1, 48)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '47', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_175_177'), ('bag_6_161_165', 'bag_7_175_177'), ('(161, 165)', '(175, 177)'), ("'161', '165', '40'", "'175', '177', '47'"), ("'161', '165'", "'175', '177'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:175', '7:176', '7:177'}"), ('range(161, 166)', 'range(175, 178)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b45k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Âdemoğullarından alınan söz; âyetlerden sıyrılan; gafiller'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 53): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52 = [_R['B%d' % _n].splitlines() for _n in range(6, 53)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52): print("),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:175 kök نبأ ('nebe'e' 3. kelime — haber): tetik listesinde yok; 7:177 kök سوأ ('sâ'e' 1. kelime — kötülük): tetik listesinde yok; 7:177 kök نفس ('ve enfusehum' 7. kelime — kendi): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46', '47'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b47/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
