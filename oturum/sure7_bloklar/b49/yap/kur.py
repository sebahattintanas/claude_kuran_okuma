# sûre 7 blok 49 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm 18-1
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:180', "'mâ kâne 'amile'", 4, 'say 7:180 12-14', "harekesiz 'mâ kânû ya'melûn' (12-14. kelime); biçim öğesi 'kânû' / 'kuntum' fiil çekimi (lemma dizisi sûre içi 5, nakarat3 4 — ölçüm ham kalıbı 7:43 fiil çekimli eşi ayırıyor)", ('dizi 7 180 12 14', "mâ kâne 'amile", '12-14', 'biçim farkı (dizi 7 180 12 14): 7:43 fiil çekimi, zamir eki, önek; 7:118 yazım eş; 7:139 yazım eş; 7:147 yazım eş; öneksiz eş koşusu (dizi 7 180 12 14): 7:43 → önek kesilmiş sûre içi 1; 7:118 → önek kesilmiş sûre içi 4; 7:139 → önek kesilmiş sûre içi 4; 7:147 → önek kesilmiş sûre içi 4')),
 ('7:181', "'umme hedâ haqq _ 'adele'", 2, 'say 7:181 3-7', "harekesiz 'ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn' (3-7. kelime)", ('dizi 7 181 3 7', "umme hedâ haqq _ 'adele", '3-7', 'biçim farkı (dizi 7 181 3 7): 7:159 yazım eş')),
 ('7:182', "'ellezî kezzebe âye'", 3, 'say 7:182 1-3', "harekesiz 've'llezîne kezzebû bi-âyâtinâ' (1-3. kelime); biçim öğesi 'ellezî' / 've-ellezî' önek (lemma dizisi sûre içi 8, nakarat3 3 — ölçüm ham kalıbı önekli eşleri ayırıyor)", ('dizi 7 182 1 3', 'ellezî kezzebe âye', '1-3', 'biçim farkı (dizi 7 182 1 3): 7:36 yazım eş; 7:40 önek; 7:64 önek; 7:72 önek; 7:147 yazım eş; 7:176 önek; 7:177 önek; öneksiz eş koşusu (dizi 7 182 1 3): 7:36 → önek kesilmiş sûre içi 3; 7:40 → önek kesilmiş sûre içi 7; 7:64 → önek kesilmiş sûre içi 1; 7:72 → önek kesilmiş sûre içi 7; 7:147 → önek kesilmiş sûre içi 3; 7:176 → önek kesilmiş sûre içi 7; 7:177 → önek kesilmiş sûre içi 7')),
 ('7:182', "'min haysu lâ'", 2, 'say 7:182 5-7', "harekesiz 'min haysu lâ' (5-7. kelime)", ('dizi 7 182 5 7', 'min haysu lâ', '5-7', 'biçim farkı (dizi 7 182 5 7): 7:27 yazım eş')),
]
'''
VF = '''VF_YAZI = {180: {1: "'ve li'llâhi'", 4: "'fe-d'ûhu'", 6: "'ve zerû'"}, 181: {1: "'ve mimmen'", 6: "'ve bihî'"}, 182: {1: "'ve'llezîne'"}, 183: {1: "'ve umlî'"}, 184: {1: "'e-ve-lem'"}, 185: {1: "'e-ve-lem'", 6: "'ve'l-ardi'", 7: "'ve mâ'", 12: "'ve en'", 19: "'fe-bi-eyyi'"}, 186: {4: "'fe-lâ'", 7: "'ve yezeruhum'"}}
sys.path.insert(0, '/home/claude/b49/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b49/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 49 (7:180-186) ARIZA oluşturucu — bölüm 18-1'), ('/home/claude/b40/', '/home/claude/b49/'),
     ("es_edat.py', '40'", "es_edat.py', '49'"), ('range(1, 41)', 'range(1, 50)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '49', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_180_186'), ('bag_6_161_165', 'bag_7_180_186'), ('(161, 165)', '(180, 186)'), ("'161', '165', '40'", "'180', '186', '49'"), ("'161', '165'", "'180', '186'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:180', '7:181', '7:182', '7:183', '7:184', '7:185', '7:186'}"), ('range(161, 166)', 'range(180, 187)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b48k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'En güzel isimler; mühlet; saat'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 54): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53 = [_R['B%d' % _n].splitlines() for _n in range(6, 54)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53): print("),
     ("BEK = []", "BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b48.txt', encoding='utf-8').read() + ']'))"),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:185 kök بعد ('ba\'dehû' 21. kelime — morph T, zaman): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46', '47', '48', '49'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b49/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
