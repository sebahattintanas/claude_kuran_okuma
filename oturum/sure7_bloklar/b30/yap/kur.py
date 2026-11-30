# sûre 7 blok 30 ARIZA oluşturucusu — sûre 6 blok 40 üreticisinden (s6/b40/yap/ariza_yap.py)
import re
src = open('/home/claude/s6/b40/yap/ariza_yap.py', encoding='utf-8').read()
i0 = src.index('R5 = ['); i1 = src.index('r5 = []')
j0 = src.index('VF_YAZI = {'); j1 = src.index('MEALS = meals()') + len('MEALS = meals()')
k0 = src.index('\nI = [\n') + 1; k1 = src.index('\ndef yaz(II):')
R5 = '''R5 = [
 ('7:109', "'qâle mele' min qavm fir'avn'", 2, 'say 7:109 1-5 --on', "önek kesilmiş 'qâle'l-mele'u min qavmi fir'avne' (1-5. kelime)", ('dizi 7 109 1 5', "qâle mele' min qavm fir'avn", '1-5', 'biçim farkı (dizi 7 109 1 5): basılmamış eş önek; öneksiz eş koşusu (dizi 7 109 1 5): basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:109', "'qâle mele' min qavm'", 3, 'say 7:109 1-4 --on', "önek kesilmiş 'qâle'l-mele'u min qavmi' (1-4. kelime)", ('dizi 7 109 1 4', "qâle mele' min qavm", '1-4', 'biçim farkı (dizi 7 109 1 4): 7:60 zamir eki; basılmamış eş önek; öneksiz eş koşusu (dizi 7 109 1 4): 7:60 → önek kesilmiş sûre içi 1; basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:113', "'in kâne _'", 2, 'say 7:113 8-10', "harekesiz 'in kunnâ nahnu' (8-10. kelime); biçim öğesi 'in' / 'en' edat (lemma dizisi sûre içi 1, nakarat3 2 — ölçüm ham kalıbı 'ان' ortak)", ('dizi 7 113 8 10', 'in kâne _', '8-10', 'biçim farkı (dizi 7 113 8 10): sûre içi eş yok; öneksiz eş koşusu (dizi 7 113 8 10): sûre içi eş yok')),
 ('7:115', "'en kâne _'", 2, 'say 7:115 7-9', "harekesiz 'en nekûne nahnu' (7-9. kelime); biçim öğesi 'en' / 'in' edat (lemma dizisi sûre içi 1, nakarat3 2 — ölçüm ham kalıbı 'ان' ortak)", ('dizi 7 115 7 9', 'en kâne _', '7-9', 'biçim farkı (dizi 7 115 7 9): sûre içi eş yok; öneksiz eş koşusu (dizi 7 115 7 9): sûre içi eş yok')),
]
'''
VF = '''VF_YAZI = {109: {7: "'hâzâ'", 8: "'le-sâhirun'"}, 110: {6: "'fe-mâzâ'"}, 111: {3: "'ve exâhu'", 4: "'ve ersil'"}, 112: {2: "'bi-kulli'"}, 113: {1: "'ve câ'e'", 6: "'lenâ'", 7: "'le-ecran'"}, 114: {3: "'ve innekum'", 4: "'le-mine'"}, 115: {2: "'yâ mûsâ'", 6: "'ve immâ'"}, 116: {3: "'fe-lemmâ'", 8: "'ve'sterhebûhum'", 9: "'ve câ'û'", 10: "'bi-sihrin'"}}
sys.path.insert(0, '/home/claude/b30/yap')
from seg import meals
MEALS = meals()'''
I = open('/home/claude/b30/yap/I_body.py', encoding='utf-8').read()
out = src[:i0] + R5 + src[i1:j0] + VF + src[j1:k0] + I + src[k1:]
R = [('# sûre 6 blok 40 (6:161-165) ARIZA oluşturucu — bölüm 19-2', '# sûre 7 blok 30 (7:109-116) ARIZA oluşturucu — bölüm 11-2'), ('/home/claude/b40/', '/home/claude/b30/'),
     ("es_edat.py', '40'", "es_edat.py', '30'"), ('range(1, 41)', 'range(1, 31)'),
     ("'--plan', '40', '--numarasiz')", "'--plan', '30', '--numarasiz')"),
     ('ariza_6_161_165', 'ariza_7_109_116'), ('bag_6_161_165', 'bag_7_109_116'), ('(161, 165)', '(109, 116)'), ("'161', '165', '40'", "'109', '116', '30'"), ("'161', '165'", "'109', '116'"),
     ("_ON = {'6:161', '6:162', '6:163', '6:164', '6:165'}", "_ON = {'7:109', '7:110', '7:111', '7:112', '7:113', '7:114', '7:115', '7:116'}"), ('range(161, 166)', 'range(109, 117)'),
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
_AN = """ANILIS = "7:109 kök سحر ('le-sâhirun' 8. kelime — büyü); 7:112 kök سحر ('sâhirin' 3. kelime — büyü); 7:113 kök سحر ('s-saharatu' 2. kelime — büyü); 7:116 kök سحر ('seharû' 5. kelime, 'bi-sihrin' 10. kelime — büyü); 7:116 kök عظم (''azîm' 11. kelime — büyüklük); 7:116 'lemmâ' ('fe-lemmâ' 3. kelime — morph T, zaman): tetik listesinde yok"\n"""
out = re.sub(r'ANILIS = ".*"\n', lambda m_: _AN, out)
out = re.sub(r"for nn in \('01', [^)]*\):", "for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30'):", out)
for l in out.split('\n'):
    for bad in ('b40', "'40'", "'161'", "'165'", '6_161_165', "'6:", 's6/'):
        if bad in l: print('KONTROL', bad, l[:160])
open('/home/claude/b30/yap/ariza_yap.py', 'w', encoding='utf-8').write(out)
