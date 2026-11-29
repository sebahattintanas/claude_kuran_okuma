# sûre 7 blok 27 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm açılışı, BEK bekleyen_ariza_7_b26.txt'ten
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:96', "'bi-mâ kâne kesebe'", 2, 'say 7:96 16-18', "harekesiz 'bi-mâ kânû yeksibûn' (16-18. kelime)", ('dizi 7 96 16 18', 'mâ kâne kesebe', '16-18', 'biçim farkı (dizi 7 96 16 18): 7:39 fiil çekimi, zamir eki')),
]
'''
VF = '''VF_YAZI = {94: {1: "'ve mâ'", 10: "'bi'l-be'sâ'i'", 11: "'ve'd-darrâ'i'"}, 95: {8: "'ve qâlû'", 13: "'ve's-serrâ'u'", 14: "'fe-exaznâhum'", 16: "'ve hum'"}, 96: {1: "'ve lev'", 6: "'ve'tteqav'", 7: "'le-fetahnâ'", 12: "'ve'l-ardi'", 13: "'ve lâkin'", 15: "'fe-exaznâhum'", 16: "'bi-mâ'"}}
sys.path.insert(0, '/home/claude/b27/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b27/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 27 (7:94-96) ARIZA oluşturucu — bölüm 10-1'), ('/home/claude/b40/', '/home/claude/b27/'),
     ("es_edat.py', '40'", "es_edat.py', '27'"), ('range(1, 41)', 'range(1, 28)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '27', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_94_96'), ('bag_6_161_165', 'bag_7_94_96'), ('(161, 165)', '(94, 96)'), ("'161', '165', '40'", "'94', '96', '27'"), ("'161', '165'", "'94', '96'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:94', '7:95', '7:96'}"), ('range(161, 166)', 'range(94, 97)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b26k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Kentlerin sınanması; kalplerin mühürlenmesi'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 46): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45 = [_R['B%d' % _n].splitlines() for _n in range(6, 46)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45): print("),
     ("BEK = []", "BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b26.txt', encoding='utf-8').read() + ']'))"),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:95 kök سوأ ('s-seyyi'eti' 4. kelime — kötülük); 7:95 kök شعر ('yeş'urûn' 18. kelime — farkında olma): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b27/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
