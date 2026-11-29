# sûre 7 blok 26 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py)
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:90', "'qâle mele' ellezî kefere min qavm'", 2, 'say 7:90 1-6', "harekesiz 've qâle'l-mele'u'llezîne kefarû min qavmihî' (1-6. kelime)", ('dizi 7 90 1 6', "qâle mele' ellezî kefere min qavm", '1-6', 'biçim farkı (dizi 7 90 1 6): 7:66 önek; öneksiz eş koşusu (dizi 7 90 1 6): 7:66 → önek kesilmiş sûre içi 2')),
 ('7:90', "'qâle mele' ellezî'", 4, 'say 7:90 1-3', "harekesiz 've qâle'l-mele'u'llezîne' (1-3. kelime)", ('dizi 7 90 1 3', "qâle mele' ellezî", '1-3', 'biçim farkı (dizi 7 90 1 3): 7:66 önek; 7:75 önek; 7:88 önek; öneksiz eş koşusu (dizi 7 90 1 3): 7:66 → önek kesilmiş sûre içi 4; 7:75 → önek kesilmiş sûre içi 4; 7:88 → önek kesilmiş sûre içi 4')),
 ('7:91', "'exaze racfe esbaha fî dâr câsim'", 2, 'say 7:91 1-6', "harekesiz 'fe-exazethumu'r-racfetu fe-esbahû fî dârihim câsimîn' (1-6. kelime)", ('dizi 7 91 1 6', 'exaze racfe esbaha fî dâr câsim', '1-6', 'biçim farkı (dizi 7 91 1 6): 7:78 yazım eş')),
 ('7:93', "'tevellâ 'an qâle qavm qad ebleğu risâle rabb nesahu _'", 2, 'say 7:93 1-10', "harekesiz 'fe-tevellâ 'anhum ve qâle yâ qavmi le-qad ebleğtukum risâlâti rabbî ve nasahtu lekum' (1-10. kelime)", ('dizi 7 93 1 10', "tevellâ 'an qâle qavm qad ebleğu risâle rabb nesahu _", '1-10', 'biçim farkı (dizi 7 93 1 10): 7:79 yazım eş')),
 ('7:93', "'risâle rabb nesahu _'", 3, 'say 7:93 7-10', "harekesiz 'risâlâti rabbî ve nasahtu lekum' (7-10. kelime)", ('dizi 7 93 7 10', 'risâle rabb nesahu _', '7-10', 'biçim farkı (dizi 7 93 7 10): 7:62 zamir eki; 7:79 yazım eş')),
]
'''
VF = '''VF_YAZI = {90: {1: "'ve qâle'", 7: "'le-ini'ttebe'tum'", 12: "'le-xâsirûn'"}, 91: {1: "'fe-exazethumu'", 3: "'fe-esbahû'"}, 93: {1: "'fe-tevellâ'", 3: "'ve qâle'", 4: "'yâ qavmi'", 5: "'le-qad'", 9: "'ve nasahtu'", 10: "'lekum'", 11: "'fe-keyfe'"}}
sys.path.insert(0, '/home/claude/b26/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b26/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 26 (7:90-93) ARIZA oluşturucu — bölüm 9-3'), ('/home/claude/b40/', '/home/claude/b26/'),
     ("es_edat.py', '40'", "es_edat.py', '26'"), ('range(1, 41)', 'range(1, 27)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '26', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_90_93'), ('bag_6_161_165', 'bag_7_90_93'), ('(161, 165)', '(90, 93)'), ("'161', '165', '40'", "'90', '93', '26'"), ("'161', '165'", "'90', '93'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:90', '7:91', '7:92', '7:93'}"), ('range(161, 166)', 'range(90, 94)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b23k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Şuayb ve Medyen'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 45): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44 = [_R['B%d' % _n].splitlines() for _n in range(6, 45)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44): print("),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:91 kök صبح ('fe-esbahû' 3. kelime — oluş fiili); 7:93 kök ولي ('fe-tevellâ' 1. kelime — yüz çevirme): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b26/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
