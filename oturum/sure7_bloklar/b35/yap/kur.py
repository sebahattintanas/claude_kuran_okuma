# sûre 7 blok 35 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py); bölüm açılışı, BEK bekleyen_ariza_7_b34.txt'ten
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:139', "'mâ kâne 'amile'", 4, 'say 7:139 8-10', "harekesiz 'mâ kânû ya'melûn' (8-10. kelime); biçim öğesi 'mâ' / 'bi-mâ' önek (lemma dizisi sûre içi 5, nakarat3 4 — ölçüm ham kalıbı 'bi' önekli eşi ayırıyor)", ('dizi 7 139 8 10', "mâ kâne 'amile", '8-10', 'biçim farkı (dizi 7 139 8 10): 7:43 fiil çekimi, zamir eki, önek; 7:118 yazım eş; basılmamış eş yazım eş; basılmamış eş yazım eş; öneksiz eş koşusu (dizi 7 139 8 10): 7:43 → önek kesilmiş sûre içi 1; 7:118 → önek kesilmiş sûre içi 4; basılmamış eş → önek kesilmiş sûre içi 4; basılmamış eş → önek kesilmiş sûre içi 4')),
 ('7:141', "'qutillu ibn yestahyî nisâ''", 2, 'say 7:141 9-12', "harekesiz 'yuqattilûne ebnâ'ekum ve yestahyûne nisâ'ekum' (9-12. kelime)", ('dizi 7 141 9 12', "qutillu ibn yestahyî nisâ'", '9-12', 'biçim farkı (dizi 7 141 9 12): 7:127 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 141 9 12): 7:127 → önek kesilmiş sûre içi 1')),
 ('7:141', "'yesûmu sû' 'azâb'", 2, 'say 7:141 6-8', "harekesiz 'yesûmûnekum sû'e'l-'azâbi' (6-8. kelime)", ('dizi 7 141 6 8', "yesûmu sû' 'azâb", '6-8', 'biçim farkı (dizi 7 141 6 8): basılmamış eş fiil çekimi, zamir eki')),
]
'''
VF = '''VF_YAZI = {138: {1: "'ve câveznâ'", 2: "'bi-benî'", 5: "'fe-etev'", 11: "'lehum'", 15: "'lenâ'", 17: "'kemâ'", 18: "'lehum'"}, 139: {6: "'fîhi'", 7: "'ve bâtılun'"}, 140: {2: "'e-ğayra'", 6: "'ve huve'"}, 141: {1: "'ve iz'", 11: "'ve yestahyûne'", 13: "'ve fî'"}}
sys.path.insert(0, '/home/claude/b35/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b35/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 35 (7:138-141) ARIZA oluşturucu — bölüm 13-1'), ('/home/claude/b40/', '/home/claude/b35/'),
     ("es_edat.py', '40'", "es_edat.py', '35'"), ('range(1, 41)', 'range(1, 36)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '35', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_138_141'), ('bag_6_161_165', 'bag_7_138_141'), ('(161, 165)', '(138, 141)'), ("'161', '165', '40'", "'138', '141', '35'"), ("'161', '165'", "'138', '141'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:138', '7:139', '7:140', '7:141'}"), ('range(161, 166)', 'range(138, 142)'),
     ("x.startswith('6:')", "x.startswith('7:')"), ("== '6:%d' % a_", "== '7:%d' % a_"), ("return '6:%d: %s'", "return '7:%d: %s'"), ("r'\\b6:%d:\\d+'", "r'\\b7:%d:\\d+'"),
     ("glob.glob('/home/claude/yamalar/ariza_6_*.txt')", "glob.glob('/home/claude/yamalar/ariza_7_*.txt')"),
     ("GERI = open('/home/claude/yamalar/geriye_donuk_6_b38k.txt'", "GERI = open('/home/claude/yamalar/geriye_donuk_7_b34k.txt'"),
     ("BOL = \"'Bekledikleri; dosdoğru din; yeryüzünün halifeleri'\"", "BOL = \"'Denizi geçiş; Mûsâ\'nın buluşması; levhalar'\""),
     ("for _n in range(7, 35): _J", "for _n in range(7, 49): _J"), ("B33, B34 = [_R['B%d' % _n].splitlines() for _n in range(6, 35)]", "B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48 = [_R['B%d' % _n].splitlines() for _n in range(6, 49)]"),
     ("'B34_HEPSI': (B34[-1] if B34 else '?'),", "'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'),"),
     ("B32, B33, B34): print(", "B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48): print("),
     ("BEK = []", "BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b34.txt', encoding='utf-8').read() + ']'))"),
     ("sûre 6'nın okunmuş bütün ARIZA dosyaları", "sûre 7'nin okunmuş bütün ARIZA dosyaları"),
     ]
for x, y in R:
    assert x in out, x
    out = out.replace(x, y)
_AN = """ANILIS = "7:141 'iz' ('ve iz' 1. kelime — morph T, zaman); 7:141 kök سوأ ('sû'e' 7. kelime — kötülük); 7:141 kök قتل ('yuqattilûne' 9. kelime — öldürme); 7:141 kök عظم (''azîm' 18. kelime — büyüklük): tetik listesinde yok"
"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b35/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
