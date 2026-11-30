# sûre 7 blok 31 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py)
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:117', "'evhâ ilâ mûsâ'", 2, 'say 7:117 1-3', "harekesiz 've evhaynâ ilâ mûsâ' (1-3. kelime)", ('dizi 7 117 1 3', 'evhâ ilâ mûsâ', '1-3', 'biçim farkı (dizi 7 117 1 3): basılmamış eş yazım eş')),
 ('7:118', "'mâ kâne 'amile'", 4, 'say 7:118 4-6', "harekesiz 'mâ kânû ya'melûn' (4-6. kelime); biçim öğesi 'kânû' fiil çekimi (lemma dizisi sûre içi 5, nakarat3 4)", ('dizi 7 118 4 6', "mâ kâne 'amile", '4-6', 'biçim farkı (dizi 7 118 4 6): 7:43 fiil çekimi, zamir eki, önek; basılmamış eş yazım eş; basılmamış eş yazım eş; basılmamış eş yazım eş; öneksiz eş koşusu (dizi 7 118 4 6): 7:43 → önek kesilmiş sûre içi 1; basılmamış eş → önek kesilmiş sûre içi 4; basılmamış eş → önek kesilmiş sûre içi 4; basılmamış eş → önek kesilmiş sûre içi 4')),
]
'''
VF = '''VF_YAZI = {117: {1: "'ve evhaynâ'", 7: "'fe-izâ'"}, 118: {1: "'fe-veqa'a'", 3: "'ve batale'"}, 119: {1: "'fe-ğulibû'", 3: "'ve'nqalebû'"}, 120: {1: "'ve ulqiye'"}, 121: {3: "'bi-rabbi'"}, 122: {3: "'ve hârûn'"}, 123: {4: "'bihî'", 8: "'lekum'", 10: "'hâzâ'", 11: "'le-mekrun'", 15: "'li-tuxricû'", 18: "'fe-sevfe'"}, 124: {1: "'le-uqatti'anne'", 3: "'ve erculekum'", 7: "'le-usallibennekum'"}, 126: {1: "'ve mâ'", 7: "'bi-âyâti'", 15: "'ve teveffenâ'"}}
sys.path.insert(0, '/home/claude/b31/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b31/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 31 (7:117-126) ARIZA oluşturucu — bölüm 11-3'), ('/home/claude/b40/', '/home/claude/b31/'),
     ("es_edat.py', '40'", "es_edat.py', '31'"), ('range(1, 41)', 'range(1, 32)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '31', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_117_126'), ('bag_6_161_165', 'bag_7_117_126'), ('(161, 165)', '(117, 126)'), ("'161', '165', '40'", "'117', '126', '31'"), ("'161', '165'", "'117', '126'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:117', '7:118', '7:119', '7:120', '7:121', '7:122', '7:123', '7:124', '7:125', '7:126'}"), ('range(161, 166)', 'range(117, 127)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b28k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Mûsâ Firavun'a; asa ve el; sihirbazlar'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 47): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46 = [_R['B%d' % _n].splitlines() for _n in range(6, 47)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46): print("),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:119 'hunâlike' ('hunâlike' 2. kelime — morph T, zaman); 7:120 kök سحر ('s-saharatu' 2. kelime — büyü); 7:123 kök قبل ('qable' 5. kelime — morph T, önce); 7:123 kök أذن ('âzene' 7. kelime — izin); 7:124 kök قطع ('le-uqatti'anne' 1. kelime — kesme); 7:124 kök رجل ('ve erculekum' 3. kelime — ayak); 7:124 kök صلب ('le-usallibennekum' 7. kelime — asma); 7:124 kök جمع ('ecma'în' 8. kelime — toplama); 7:126 'lemmâ' ('lemmâ' 9. kelime — morph T, zaman): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b31/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
