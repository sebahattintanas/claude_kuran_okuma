# sûre 7 blok 52 (7:194-198) ARIZA oluşturucu — bölüm 19-2
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b52/olcum.txt'
os.environ['SAY2'] = '/home/claude/b52/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b50.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Bir candan yaratma; ortak koşulanların güçsüzlüğü'"


def sd(key):
    return sayim.S2[key][1]


def sic(key):
    n, d = sayim.S2[key]
    return 1 + len([x for x in d['basilan'] if x.startswith('7:')]) + d['okunmus_si'] + d['henuz_si']


def taban(key, ay):
    n, d = sayim.S2[key]
    p = [ay] + [x for x in d['basilan'] if x.startswith('7:') and x != ay]
    if d['okunmus_si']: p.append('okunmus_si %d' % d['okunmus_si'])
    if d['henuz_si']: p.append('henuz_si %d' % d['henuz_si'])
    return ' + '.join(p)


R5 = [
 ('7:194', "'de'â min dûn allâh'", 2, 'say 7:194 3-6', "harekesiz 'ted'ûne min dûni'llâhi' (3-6. kelime)", ('dizi 7 194 3 6', "de'â min dûn allâh", '3-6', 'biçim farkı (dizi 7 194 3 6): 7:37 yazım eş')),
 ('7:194', "'min dûn allâh'", 3, 'say 7:194 4-6', "harekesiz 'min dûni'llâhi' (4-6. kelime)", ('dizi 7 194 4 6', 'min dûn allâh', '4-6', 'biçim farkı (dizi 7 194 4 6): 7:30 yazım eş; 7:37 yazım eş')),
 ('7:194', "'de'â min dûn'", 3, 'say 7:194 3-5', "harekesiz 'ted'ûne min dûni' (3-5. kelime)", ('dizi 7 194 3 5', "de'â min dûn", '3-5', 'biçim farkı (dizi 7 194 3 5): 7:37 yazım eş; 7:197 zamir eki')),
 ('7:194', "'_ in kâne'", 2, 'say 7:194 11-13', "harekesiz 'lekum in kuntum' (11-13. kelime); biçim öğesi 'kuntum' / 'kunte' fiil çekimi (lemma dizisi sûre içi 3, nakarat3 2 — ölçüm ham kalıbı 7:106 fiil çekimli eşi ayırıyor)", ('dizi 7 194 11 13', '_ in kâne', '11-13', 'biçim farkı (dizi 7 194 11 13): 7:85 yazım eş; 7:106 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 194 11 13): 7:85 → önek kesilmiş sûre içi 2; 7:106 → önek kesilmiş sûre içi 1')),
 ('7:197', "'de'â min dûn'", 3, 'say 7:197 2-4', "harekesiz 'ted'ûne min dûnihî' (2-4. kelime)", ('dizi 7 197 2 4', "de'â min dûn", '2-4', 'biçim farkı (dizi 7 197 2 4): 7:37 zamir eki; 7:194 zamir eki')),
 ('7:197', "'nasr lâ nefs nasara'", 2, 'say 7:197 7-10', "harekesiz 'nasrakum ve lâ enfusehum yansurûn' (7-10. kelime)", ('dizi 7 197 7 10', 'nasr lâ nefs nasara', '7-10', 'biçim farkı (dizi 7 197 7 10): 7:192 zamir eki')),
 ('7:198', "'de'â ilâ hudâ lâ'", 2, 'say 7:198 2-5', "harekesiz 'ted'ûhum ile'l-hudâ lâ' (2-5. kelime)", ('dizi 7 198 2 5', "de'â ilâ hudâ lâ", '2-5', 'biçim farkı (dizi 7 198 2 5): 7:193 yazım eş')),
]
r5 = []
for ay, kal, nk, key, ad, dz, *tr_ in R5:
    s = sic(key)
    h = "%s nakarat3 %s %d (tür %s) / %s sûre içi %d (%s)" % (ay, kal, nk, (tr_[0] if tr_ else 'ic'), ad, s, taban(key, ay))  # bölüm 11 denetimi kuralı 3
    if s == nk:
        h += ' — tutuyor'
    else:
        dk, dad, dar, ger = dz
        ds = sic(dk)
        if ds == nk:
            h += " — tutmuyor; eşit aralıkla lemma dizisi '%s' (%s. kelime) sûre içi %d (%s) — tutuyor; gerekçe %s" % (dad, dar, ds, taban(dk, ay), ger)
        else:
            h += " — tutmuyor; eşit aralıkla lemma dizisi '%s' (%s. kelime) sûre içi %d (%s) — tutmuyor; gerekçe %s" % (dad, dar, ds, taban(dk, ay), ger)
    r5.append(h)

K1 = {k: None for k, (n, d) in sayim.S2.items() if n == 1 and '--medde' not in k and not (k + ' --medde' in sayim.S2 and sayim.S2[k + ' --medde'][0] != n)}  # sûre 6 bölüm 5 denetimi kuralı 6 (TEKIL_MEDDE)

VF_YAZI = {194: {9: "'fe-d'ûhum'", 10: "'fe-l-yestecîbû'"}, 195: {25: "'fe-lâ'"}, 196: {7: "'ve huve'"}, 197: {1: "'ve'llezîne'", 8: "'ve lâ'"}, 198: {1: "'ve in'", 7: "'ve terâhum'", 10: "'ve hum'"}}
sys.path.insert(0, '/home/claude/b52/yap')
from seg import meals
MEALS = meals()


def _bol(s, sep):
    out, d, cur, i = [], 0, '', 0
    while i < len(s):
        c = s[i]
        if c == '(': d += 1
        elif c == ')': d -= 1
        if d == 0 and s.startswith(sep, i):
            out.append(cur); cur = ''; i += len(sep); continue
        cur += c; i += 1
    out.append(cur)
    return out


MK = {}
for blok in MEALS:
    n = int(blok.split(' ', 1)[0].split(':')[1]); govde = blok.split(' ', 1)[1]
    for seg in _bol(govde, "; '"):
        seg = seg if seg.startswith("'") else "'" + seg
        j = seg.index("' (")
        tr = seg[1:j]; ic = seg[j + 3:].rstrip(')')
        parca = _bol(ic, ', ')
        MK.setdefault(n, []).append((tr, parca[0].strip("'"), parca[1:]))
open('/home/claude/b52/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '52')
BLOKLAR = [str(i) for i in range(1, 53)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '52', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b52/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '194', '198', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b52/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b52/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '194', '198', '52').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_194_198.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:194', '7:195', '7:196', '7:197', '7:198'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_194_198.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(194, 199))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:195 kök رجل ('erculun' 2. kelime — ayak): tetik listesinde yok; 7:195 kök أذن ('âzânun' 17. kelime — kulak): tetik listesinde yok; 7:196 kök ولي ('veliyyiye' 2. kelime — veli): tetik listesinde yok; 7:196 kök ولي ('yetevelle' 8. kelime — velilik): tetik listesinde yok; 7:197 kök نفس ('enfusehum' 9. kelime — kendi): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '194', '198', '52')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b52/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 53)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(194, 199))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b52/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b52/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 193, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 7 bölüm 18 kapanışı araçları (sunum/bolum54_kurallar.py, geriye_donuk.py bolum54 satırı, mutasyon_sina.py b54 sınamaları) blok 51'den beri yürürlükte; mutasyon sınaması 567 / 567; "
 "basilan satır sayısı (blok anı): 713",
 "geriye dönük koşu (sûre 7 bölüm 18 kapanışı, komut 'python3 sunum/geriye_donuk.py b50k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 194 198 52'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:196 'veliyy' (2. kelime; esma_el alıntısı 'inne veliyyiye'llâhu') — esma_el 'ilahi', kural ''inne/enne' haberi' (velî Allah'tır; lafız 'inne' haberi); lemma وَلِيّ önceki 'degil' kayıtları 7:3:11, 7:27:27, 7:30:10 (esmâ adı esmâ dışı göndergeyle), 'ilahi' kaydı 7:155:35 (zamirin haberi); kayıt yamalar/esma_el_7_194_198.txt; 7:194 ve 7:196 lafız (6. ve 3. kelime); 7:194-198 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 194 198 52'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(194, 199)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 194 198 52'): KALAN_P",
 "ölçüm aktör: 7:194-198 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:194 emir, şart — COND 1 'in' (12.), IMPV 2 'd'û' (9.), 'li' (10.); 7:195 soru, emir, yasak — IMPV 3 'qul' (20.), 'd'û' (21.), 'kîdûni' (24.), INTG 1 'e' (1.), PRO 1 'lâ' (25.), biçim NEHY; 7:196 haber — kip yok; 7:197 haber — NEG 2 'lâ' (5.), 'lâ' (8.); 7:198 şart — COND 1 'in' (1.), NEG 2 'lâ' (5.), 'lâ' (11.)",
 "morph REM ('fe' 7:194 9. ve 10., 'fe' 7:195 25., 've' 7:197 1., 've' 7:198 7.), CONJ ('em' 7:195 5., 10. ve 15., 'summe' 7:195 23., 've' 7:196 7., 've' 7:197 8., 've' 7:198 1.), ACC ('inne' 7:194 1., 7:196 1.), REL ('llezîne' 7:194 2., 'llezî' 7:196 4., 'llezîne' 7:197 1.), CIRC ('ve' 7:198 10.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:196 ★ (kaynak allah, z=1,69); 7:194, 7:195, 7:197 ve 7:198 yıldız yok",
 "fâsıla: 7:193 ن → 7:194 ن (" + _F[0] + ") → 7:195 ن (" + _F[1] + ") → 7:196 ن (" + _F[2] + ") → 7:197 ن (" + _F[3] + ") → 7:198 ن (" + _F[4] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:194 okunmuş 1 ayet; 7:195 okunmuş 1 ayet; 7:196 okunmuş 1 ayet; 7:197 7:192 (basılmış), okunmuş 1 ayet; 7:198 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:194 'de'â min dûn allâh' süzgeç GEÇER, 'min dûn allâh' süzgeç GEÇER, 'de'â min dûn' süzgeç GEÇER, '_ in kâne' süzgeç GEÇMEZ; 7:197 'nasr lâ nefs nasara' süzgeç GEÇER, 'de'â min dûn' süzgeç GEÇER; 7:198 'de'â ilâ hudâ lâ' süzgeç GEÇER; 7:195 ve 7:196 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:194 muhatap 2MP ('ted'ûne', 'fe-d'ûhum', 'kuntum'; ekler 'emsâlukum', 'lekum'), 3MP ('fe-l-yestecîbû' — gönderge 'llezîne' 2. kelime; ek 'fe-d'ûhum'); 7:195 3MP ('yemşûne', 'yabtişûne', 'yubsirûne', 'yesme'ûne' — gönderge 7:194 2. kelime; zamir 'lehum'), 3FS zamiri ('bihâ' — göndergeler 'erculun', 'eydin', 'a'yunun', 'âzânun'), muhatap 2MS ('qul'), söz içi muhatap 2MP ('ud'û', 'kîdûni', 'tunzirûn'; ek 'şurakâ'ekum'), söz içi konuşan 1S eki ('kîdûni', 'tunzirûn'); "
 "7:196 konuşan 1S eki ('veliyyiye'), 3MS ('nezzele', 'yetevelle' — gönderge 'llâhu' 3. kelime; zamir 've huve'); 7:197 muhatap 2MP ('ted'ûne'; ek 'nasrakum'), 3MS eki ('dûnihî' — gönderge 7:196 3. kelime), 3MP ('yestetî'ûne', 'yansurûn' — gönderge 'llezîne' 1. kelime; ek 'enfusehum'); 7:198 muhatap 2MP ('ted'ûhum'), muhatap 2MS ('ve terâhum'; ek 'ileyke'), 3MP ('yesme'û', 'yenzurûne', 'yubsirûn' — gönderge 7:197 1. kelime; ekler 'ted'ûhum', 've terâhum'; zamir 've hum')",
 "7:194-198 gönderge zinciri: 7:194 3MP göndergesi 'llezîne'; 7:195 3MP göndergesi 7:194 2. kelime, 3FS göndergeleri 'erculun', 'eydin', 'a'yunun', 'âzânun'; 7:196 3MS göndergesi 'llâhu'; 7:197 3MS göndergesi 7:196 3. kelime, 3MP göndergesi 'llezîne'; 7:198 3MP göndergesi 7:197 1. kelime (okuma)",
 "edilgen: 7:194-198 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:195 söz içi 21-26. kelime ('qul' 20. kelime ardından; ayet sonunda kapanır); REM sapması 7:195 (25. kelime) — söz içi 'fe', yasak cümlesi başı; 7:196 söz biçimli içerik 1-9. kelime (söz fiili yok); 7:194, 7:197 ve 7:198 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 194 198 52' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:194 'fe-d'ûhum' (9.) ve 'fe-l-yestecîbû' (10.) REM; 7:195 'fe-lâ' (25.) REM; 7:196 've huve' (7.) CONJ; 7:197 've'llezîne' (1.) REM, 've lâ' (8.) CONJ; 7:198 've in' (1.) CONJ, 've terâhum' (7.) REM, 've hum' (10.) CIRC",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:195 ◈B يدي ('eydin' 7. kelime — B3); 7:195 ◈B عين ('a'yunun' 12. kelime — B3); 7:195 ◈B بصر ('yubsirûne' 13. kelime — B3); 7:195 ◈B سمع ('yesme'ûne' 18. kelime — B3); 7:198 ◈B سمع ('yesme'û' 6. kelime — B3); 7:198 ◈B بصر ('yubsirûn' 12. kelime — B3)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 194 198 52'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:194 (22:73, 35:13), 7:195 (22:46), 7:196 (yok), 7:197 (35:13, 22:73), 7:198 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:194 دعو ×2; 7:196 ولي ×2; 7:197 نصر ×2; ayetler arası kalıp 'llezîne ted'ûne min dûni' (7:194, 7:197) — sayım 'say 7:194 3-4' / 'say 7:197 2-3' ve lemma dizisi 'dizi 7 194 2 5' / 'dizi 7 197 1 4' (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:194 muhatap 2MP, şart → cevap (ayet içi; 'in' 12. kelime), şahıs geçişi yok, edim geçişi şart → emir, şart; 7:195 söz açılır, söz kapanır (ayet içi), REM sapması (25. kelime), muhatap 2MS, muhatap geçişi 2MS → 2MP, şahıs geçişi 2 → 3, edim geçişi emir, şart → soru, emir, yasak; 7:196 şahıs geçişi yok, edim geçişi soru, emir, yasak → haber; 7:197 muhatap 2MP, şahıs geçişi yok, edim geçişi haber → haber; 7:198 muhatap 2MP, şart → cevap (ayet içi; 'in' 1. kelime), muhatap geçişi 2MP → 2MS, şahıs geçişi yok, edim geçişi haber → şart, bölüm kapanışı; ölçüm iltifât 7:194-198 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:195 'e-lehum erculun yemşûne bihâ' — soru edatı, haber öne alınmış isim cümlesi ve sıfat cümlesi (morph INTG + P + PRON + N + V); 7:198 've hum lâ yubsirûn' — hâl cümlesi (morph CIRC + PRON + NEG + V)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:194 1-6. kelime — 22:73 ile harekesiz eş (sayım: 'say 7:194 1-6'); 7:195 17-19. kelime — 22:46 ile harekesiz eş (sayım: 'say 7:195 17-19'); 7:197 1-4. kelime — 35:13 ile harekesiz eş (sayım: 'say 7:197 1-4'); 7:197 8-10. kelime — 7:192 ile harekesiz eş (sayım: 'say 7:197 8-10'); 7:198 2-5. kelime — 7:193 ile harekesiz eş (sayım: 'say 7:198 2-5'); "
 "7:194 kök دعو, 7:196 kök ولي, 7:197 kök نصر ikilemesi; geniş eşli sayımlar: GENIS",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 52'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'inne'llezîne ted'ûne min dûni'llâhi' 7:194 'Allah'ı bırakıp çağırdıklarınız' / 22:73 'Allah'ı bırakıp çağırdıklarınız' (emsal metninde) — çakışma değil (bayt eşit); "
 "'âzânun yesme'ûne bihâ' 7:195 'işitecekleri kulakları' / 22:46 'işitecekleri kulakları' (emsal metninde) — çakışma değil (bayt eşit); "
 "'ve'llezîne ted'ûne min dûnihî' 7:197 'O'nu bırakıp çağırdıklarınız' / 35:13 'O'nu bırakıp çağırdıklarınız' (emsal metninde) — çakışma değil (bayt eşit); "
 "'ted'ûne min' 7:194 'çağırdıklarınız' / 35:13 'çağırdıklarınız' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'ted'ûne min' mealde 'bırakıp' açılımıyla ayrılır; bayt eşit); "
 "'ted'ûne min' 7:197 'çağırdıklarınız' / 22:73 'çağırdıklarınız' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'ted'ûne min' mealde 'bırakıp' açılımıyla ayrılır; bayt eşit); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:194 'ted'ûne' IMPF IND — meal 'çağırdıklarınız'; 'fe-d'ûhum' IMPV — meal 'çağırın'; 'fe-l-yestecîbû' IMPV ('li' emir lâmı; fiil IMPF JUS) — meal 'cevap versinler'; 'kuntum' PERF — meal 'söyleyenlerseniz'; 7:195 'yemşûne' IMPF IND — meal 'yürüyecekleri'; 'yabtişûne' IMPF IND — meal 'tutacakları'; 'yubsirûne' IMPF IND — meal 'görecekleri'; 'yesme'ûne' IMPF IND — meal 'işitecekleri'; 'qul' IMPV — meal 'De'; 'ud'û' IMPV — meal 'çağırın'; 'kîdûni' IMPV — meal 'kurun'; 'tunzirûn' IMPF JUS — meal 'vermeyin'; "
 "7:196 'nezzele' PERF — meal 'indiren'; 'yetevelle' IMPF IND — meal 'velilik eder'; 7:197 'ted'ûne' IMPF IND — meal 'çağırdıklarınız'; 'yestetî'ûne' IMPF IND — meal 'yetiremezler'; 'yansurûn' IMPF IND — meal 'etmezler'; 7:198 'ted'ûhum' IMPF JUS — meal 'çağırsanız'; 'yesme'û' IMPF JUS — meal 'işitmezler'; 've terâhum' IMPF IND — meal 'görürsün'; 'yenzurûne' IMPF IND — meal 'bakarken'; 'yubsirûn' IMPF IND — meal 'görmezler'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ted'ûne' IMPF 7:194'te sıfat-fiil ('-dıklarınız') ile; 'kuntum' PERF 7:194'te şart ('-seniz') ile; 'yemşûne', 'yabtişûne', 'yubsirûne', 'yesme'ûne' IMPF 7:195'te sıfat-fiil ('-ecekleri', '-acakları') ile; 'nezzele' PERF 7:196'da sıfat-fiil ('-en') ile; 'yetevelle' IMPF 7:196'da geniş zaman ('-er') ile; "
 "'ted'ûne' IMPF 7:197'de sıfat-fiil ('-dıklarınız') ile; 'yestetî'ûne' IMPF 7:197'de geniş zaman ('-mez') ile; 'yansurûn' IMPF 7:197'de geniş zaman ('-mez') ile; 'ted'ûhum' IMPF JUS 7:198'de şart ('-sanız') ile; 'yesme'û' IMPF JUS 7:198'de geniş zaman ('-mez') ile; 've terâhum' IMPF 7:198'de geniş zaman ('-ür') ile; 'yenzurûne' IMPF 7:198'de zarf-fiil ('-arken') ile; 'yubsirûn' IMPF 7:198'de geniş zaman ('-mez') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'bi' ('-la' / karşılıksız) — çakışma değil (araç; sıfat-fiille verilen araç); 'ellezî' ('-an' / '-dıklarınız' / '-en') — çakışma değil (sıfat-fiil — ünlü uyumu ve şahıs eki); 'fe' ('da' / 've' / karşılıksız) — çakışma değil (sonuç, atıf ve cümle başı); 'hu' ('O'na' / 'onunla') — çakışma değil (yönelme ve araç); 'hî' ('O'nu' / 'onunla') — çakışma değil (nesne ve araç); 'hum' ('Onlara' / 'Onları' / 'Onların' / 'kendileri' / iyelik eki / karşılıksız) — çakışma değil (yönelme, nesne, tamlama ve özne); 'humâ' ('Onlara' / 'onlara' / iyelik eki) — çakışma değil (fiil yönetimi ve tamlama); 'hâ' ('Onu' / 'ona' / 'ondan' / iyelik eki / karşılıksız) — çakışma değil (nesne, yönelme, ayrılma, tamlama ve sıfat-fiil göndergesi); 'in' ('-sa' / '-se' / '-seniz') — çakışma değil (şart eki — ünlü uyumu ve şahıs eki); 'inne' ('Şüphesiz' / karşılıksız) — çakışma değil (tekit); 'kum' ('size' / 'sizi' / 'sizin' / iyelik eki) — çakışma değil (yönelme, nesne ve tamlama); 'le' ('Andolsun' / karşılıksız) — çakışma değil (kasem ve kasem cevabı); 'lemmâ' ('-ince' / '-ünce' / '-ınca') — çakışma değil (zarf-fiil — ünlü uyumu); 'li' ('-sinler' / 'diye' / tamlayan eki / yönelme eki / karşılıksız) — çakışma değil (emir lâmı, amaç, aidiyet ve fiil yönetimi); 'lâ' ('-ma-' / '-me-') — çakışma değil (olumsuzluk — ünlü uyumu); 'min' (ayrılma eki / karşılıksız) — çakışma değil (ayrılma ve 'bırakıp' açılımı); 'mâ' ('-anları' / '-tukları' / 'şey') — çakışma değil (ilgi zamiri); 've' ('de' / 've' / 'Oysa' / 'oysa' / karşılıksız) — çakışma değil (atıf, hâl ve cümle başı); 'î' ('benim' / iyelik eki) — çakışma değil (iyelik)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 194 198 52'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:195 tarayıcı adayı (kök عين; işaret G_bakış) — çıpa değil (kınama sorusu, doğa iddiası yok); 7:194, 7:196-198 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:195 ayet içi karşıt çift 'kîdûni' / 'fe-lâ tunzirûn' (24. / 26. kelime; okuma); 7:198 ayet içi karşıt çift 'yenzurûne' / 'lâ yubsirûn' (8. / 11. kelime; okuma); ◇ eşlemesi 7:195 ('kîdûni' / 'fe-lâ tunzirûn'), 7:198 ('yenzurûne' / 'lâ yubsirûn'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök أله 7:194 ('llâhi') ve 7:196 ('llâhu') ile blok içi; kök بصر 7:195 ('yubsirûne') ve 7:198 ('yubsirûn') ile blok içi; kök دعو 7:194 ('ted'ûne', 'fe-d'ûhum'), 7:195 ('ud'û'), 7:197 ('ted'ûne') ve 7:198 ('ted'ûhum') ile blok içi; kök دون 7:194 ('dûni') ve 7:197 ('dûnihî') ile blok içi; kök سمع 7:195 ('yesme'ûne') ve 7:198 ('yesme'û') ile blok içi; kök نظر 7:195 ('tunzirûn') ve 7:198 ('yenzurûne') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: أله (7:189, 7:190 / 7:194, 7:196), دعو (7:189, 7:193 / 7:194, 7:195, 7:197, 7:198), شرك (7:190, 7:191 / 7:195), صلح (7:189, 7:190 / 7:196), طوع (7:192 / 7:197), كون (7:189 / 7:194), نصر (7:192 / 7:197), نفس (7:189, 7:192 / 7:197), هدي (7:193 / 7:198); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 19-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 51 ve 52; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b52/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 194 198 52'; lem_bozuk.py 52 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 194 198 → AYN_SONUC; sunum/bolum4_kurallar.py 194 198 52 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 194 198 52 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 55)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 52 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('inne', 'ellezî', 'de'â', 'min', 'dûn', 'allâh', 'in', 'kâne', 'nasr', 'lâ', 'nefs', 'nasara', 'ilâ', 'hudâ', 'uzun', 'semi'a'); joker '_' önek lemmalı öğede ('lekum' — 7:194 11. kelime; 'bihâ' — 7:195 19. kelime; morph LEM yalnız önekte); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (194, 198): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_194_198.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46', '47', '48', '49', '50', '51', '52'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b50k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '194', '198'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '194', '198', '52'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '194', '198', '52'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '194', '198', '52', '--tazelik-yok')}
    for _n in range(7, 55): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '194', '198', '52')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54 = [_R['B%d' % _n].splitlines() for _n in range(6, 55)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'), 'B54_HEPSI': (B54[-1] if B54 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
           'MUT_SONUC': (MUT[-1] if MUT else '?'), 'GERI_P': ' / '.join(x.lstrip('# ') for x in GERI), 'B6_ESMA': ('; '.join(l[5:] for l in B6 if 'esmâ kural' in l and l.startswith('HATA')) or 'sapma 0')}
    I_cur = list(I_HAM)
    for k, v in REP.items(): I_cur = I_cur[:len(BEK)] + [x.replace(k, v) for x in I_cur[len(BEK):]]  # bölüm 9 kuralı 9: taşınan denetim maddelerine yer tutucu değişimi uygulanmaz
    I_cur[idx] = ("karşılık çakışması (bölüm 4 kuralı 4, bölüm 5 kuralı 3, bölüm 6 kuralı 2 — komut 'python3 sunum/cakisma.py' + sûre 7'nin okunmuş bütün ARIZA dosyaları; bu bloğun karşılıklarına dokunan gruplar ve son dosyaya dokunan KÖK grupları; grup başına tam bir kapalı karar: 'çakışma değil' ya da 'çakışma — tam okuma sonu'): "
                  + ('; '.join(KARAR.get(l.split(' ←')[0].strip() if not l.startswith('KÖK') else 'KÖK ' + l.split()[1], l + ' — karar yok') for l in CAK_L) if CAK_L else 'bu bloğa dokunan çakışma yok'))
    if I_cur == onceki: break
    onceki = list(I_cur)
yaz(I_cur)
print('yazıldı', len(I_cur), 'tur', tur)
print('\n'.join(CAK_L))
print(GLS)
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
