# sûre 7 blok 30 (7:109-116) ARIZA oluşturucu — bölüm 11-2
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b30/olcum.txt'
os.environ['SAY2'] = '/home/claude/b30/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Mûsâ Firavun'a; asa ve el; sihirbazlar'"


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
 ('7:109', "'qâle mele' min qavm fir'avn'", 2, 'say 7:109 1-5 --on', "önek kesilmiş 'qâle'l-mele'u min qavmi fir'avne' (1-5. kelime)", ('dizi 7 109 1 5', "qâle mele' min qavm fir'avn", '1-5', 'biçim farkı (dizi 7 109 1 5): basılmamış eş önek; öneksiz eş koşusu (dizi 7 109 1 5): basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:109', "'qâle mele' min qavm'", 3, 'say 7:109 1-4 --on', "önek kesilmiş 'qâle'l-mele'u min qavmi' (1-4. kelime)", ('dizi 7 109 1 4', "qâle mele' min qavm", '1-4', 'biçim farkı (dizi 7 109 1 4): 7:60 zamir eki; basılmamış eş önek; öneksiz eş koşusu (dizi 7 109 1 4): 7:60 → önek kesilmiş sûre içi 1; basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:113', "'in kâne _'", 2, 'say 7:113 8-10', "harekesiz 'in kunnâ nahnu' (8-10. kelime); biçim öğesi 'in' / 'en' edat (lemma dizisi sûre içi 1, nakarat3 2 — ölçüm ham kalıbı 'ان' ortak)", ('dizi 7 113 8 10', 'in kâne _', '8-10', 'biçim farkı (dizi 7 113 8 10): sûre içi eş yok; öneksiz eş koşusu (dizi 7 113 8 10): sûre içi eş yok')),
 ('7:115', "'en kâne _'", 2, 'say 7:115 7-9', "harekesiz 'en nekûne nahnu' (7-9. kelime); biçim öğesi 'en' / 'in' edat (lemma dizisi sûre içi 1, nakarat3 2 — ölçüm ham kalıbı 'ان' ortak)", ('dizi 7 115 7 9', 'en kâne _', '7-9', 'biçim farkı (dizi 7 115 7 9): sûre içi eş yok; öneksiz eş koşusu (dizi 7 115 7 9): sûre içi eş yok')),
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

VF_YAZI = {109: {7: "'hâzâ'", 8: "'le-sâhirun'"}, 110: {6: "'fe-mâzâ'"}, 111: {3: "'ve exâhu'", 4: "'ve ersil'"}, 112: {2: "'bi-kulli'"}, 113: {1: "'ve câ'e'", 6: "'lenâ'", 7: "'le-ecran'"}, 114: {3: "'ve innekum'", 4: "'le-mine'"}, 115: {2: "'yâ mûsâ'", 6: "'ve immâ'"}, 116: {3: "'fe-lemmâ'", 8: "'ve'sterhebûhum'", 9: "'ve câ'û'", 10: "'bi-sihrin'"}}
sys.path.insert(0, '/home/claude/b30/yap')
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
open('/home/claude/b30/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '30')
BLOKLAR = [str(i) for i in range(1, 31)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '30', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b30/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '109', '116', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b30/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b30/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '109', '116', '30').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_109_116.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:109', '7:110', '7:111', '7:112', '7:113', '7:114', '7:115', '7:116'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_109_116.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(109, 117))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:109 kök سحر ('le-sâhirun' 8. kelime — büyü); 7:112 kök سحر ('sâhirin' 3. kelime — büyü); 7:113 kök سحر ('s-saharatu' 2. kelime — büyü); 7:116 kök سحر ('seharû' 5. kelime, 'bi-sihrin' 10. kelime — büyü); 7:116 kök عظم (''azîm' 11. kelime — büyüklük); 7:116 'lemmâ' ('fe-lemmâ' 3. kelime — morph T, zaman): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '109', '116', '30')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b30/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 31)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(109, 117))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b30/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b30/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK5 + "', _esc2(re.search(r'aktör: adlı .*?rol meful\)', _OL[4]).group(0)))
_MB = _MB.replace('" + _AK7 + "', _esc2(re.search(r'aktör: adlı .*?rol fail\+muhatap\)', _OL[6]).group(0)))
_MB = _MB.replace('" + _ES1 + "', _esc2(re.search(r'esmâ \S+ 9\. sırada, SON konum, MÜHÜRSÜZ', _OL[0]).group(0)))
_MB = _MB.replace('" + _ES4 + "', _esc2(re.search(r'esmâ \S+ 4\. sırada, SON konum, MÜHÜRSÜZ', _OL[3]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 108, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta sunum/edat_etiket.py EDLEM'e 'immâ' (اما) eklendi — bölüm 15 denetimi kuralı 15 (es_edat tanınmayan edat başlığı 0): 7:115 3. ve 6. kelime; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 565",
 "geriye dönük koşu (sûre 7 bölüm 10 kapanışı, komut 'python3 sunum/geriye_donuk.py b28k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 109 116 30'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:109 'le-sâhirun 'alîm' (8-9. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (büyücünün sıfatı) (yamalar/esma_el_7_109_116.txt); 7:112 'bi-kulli sâhirin 'alîm' (2-4. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (büyücünün sıfatı) (yamalar/esma_el_7_109_116.txt); 7:110, 7:111 ve 7:113-116 esmâ yok; 7:109-116 lafız yok; 7:109-116 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 109 116 30'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:109 ve 7:112 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el hayır): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(109, 117)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 109 116 30'): KALAN_P",
 "ölçüm aktör: 7:109 adlı Firavun (5. kelime, mecrur); 7:113 adlı Firavun (3. kelime, meful); 7:115 adlı Mûsâ (2. kelime, fail+muhatap); 7:110, 7:111, 7:112, 7:114 ve 7:116 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:109 haber — EMPH 1 'le-sâhirun' (8.), biçim DIKKAT; 7:110 soru — INTG 1 'fe-mâzâ' (6.); 7:111 emir — IMPV 2 'ercih' (2.), 've ersil' (4.); 7:112 haber — kip yok; "
 "7:113 şart — COND 1 'in' (8.), EMPH 1 'le-ecran' (7.); 7:114 haber — EMPH 1 'le-mine' (4.); 7:115 nida — VOC 1 'yâ mûsâ' (2.); 7:116 emir — IMPV 1 'elqû' (2.)",
 "morph ACC ('inne' 7:109 6., 7:113 5., 've innekum' 7:114 3.), ATT ('hâzâ' 7:109 7.), DEM ('hâzâ' 7:109 7.), SUB ('en' 7:110 2., 7:115 4. ve 7.), ANS ('na'am' 7:114 2.), EXL ('immâ' 7:115 3., 've immâ' 7:115 6.), T ('fe-lemmâ' 7:116 3.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:109-116 yıldız yok",
 "fâsıla: 7:108 ن → 7:109 م (" + _F[0] + ") → 7:110 ن (" + _F[1] + ") → 7:111 ن (" + _F[2] + ") → 7:112 م (" + _F[3] + ") → 7:113 ن (" + _F[4] + ") → 7:114 ن (" + _F[5] + ") → 7:115 ن (" + _F[6] + ") → 7:116 م (" + _F[7] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:109 7:60, 23:33 (basılmış), okunmamış 1 ayet (sûre içi 1); 7:110 20:63, 26:35 (emsal olarak basıldı); 7:111 26:36, 26:53 (emsal olarak basıldı); 7:112 10:79 (emsal olarak basıldı); 7:113 26:41 (emsal olarak basıldı), okunmuş 1 ayet; 7:114 xref yok; 7:115 20:65 (emsal olarak basıldı); 7:116 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:109 'qâle mele' min qavm fir'avn' ve 'qâle mele' min qavm' süzgeç GEÇER; 7:113 'in kâne _' süzgeç GEÇMEZ; 7:115 'en kâne _' süzgeç GEÇMEZ; 7:110, 7:111, 7:112, 7:114 ve 7:116 nakarat3 kalıbı yok; "
 "sûre içi eşler — 7:60 (basılmış), okunmamış 1 ayet (sûre içi 1); ham kalıp farkı: ölçüm 'ان' öğesi bu blokta ortak (morph COND 'in' / SUB 'en')",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:109 adlı 'fir'avne' (5.); 3MS ('qâle' — fiil uyumu, fail 2. kelime); "
 "7:110 söz içi 3MS ('yurîdu', 'yuxricekum' — gönderge 7:109 7. kelime), söz içi muhatap 2MP ('te'murûn'; ekler 'yuxricekum', 'ardikum'); "
 "7:111 3MP ('qâlû' — sayı uyumsuz, gönderge 7:109 2. kelime), söz içi muhatap 2MS ('ercih', 've ersil'), söz içi 3MS eki ('ercih', 've exâhu' — gönderge 7:109 7. kelime); "
 "7:112 söz içi 3MP ('ye'tûke' — gönderge 7:111 7. kelime), söz içi muhatap 2MS eki ('ye'tûke'); "
 "7:113 adlı 'fir'avne' (3.); 3MS ('ve câ'e' — fiil uyumu, fail 2. kelime, kırık çoğul), 3MP ('qâlû' — gönderge 's-saharatu' 2. kelime), söz içi konuşan 1P ('kunnâ'; ek 'lenâ'; zamir 'nahnu'); "
 "7:114 3MS ('qâle' — gönderge 7:113 3. kelime), söz içi muhatap 2MP eki ('ve innekum'); "
 "7:115 adlı 'mûsâ' (2.); 3MP ('qâlû' — gönderge 7:113 2. kelime), söz içi muhatap 2MS ('tulqiye'), söz içi konuşan 1P ('nekûne'; zamir 'nahnu'); "
 "7:116 3MS ('qâle' — gönderge 7:115 2. kelime), söz içi muhatap 2MP ('elqû'), 3MP ('elqav', 'seharû', 've'sterhebûhum', 've câ'û' — gönderge 7:113 2. kelime; ek 've'sterhebûhum' — gönderge 'n-nâsi' 7. kelime)",
 "7:109-116 gönderge zinciri: 7:110 ve 7:111 3MS göndergesi 7:109 'hâzâ'; 7:111 3MP göndergesi 7:109 'l-mele'u'; 7:112 3MP göndergesi 7:111 'hâşirîn'; 7:114 'qâle' göndergesi 7:113 'fir'avne'; 7:115 ve 7:116 3MP göndergesi 7:113 's-saharatu'; 7:116 'qâle' göndergesi 7:115 'mûsâ' (okuma)",
 "edilgen: 7:109-116 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:109 söz içi 6-9. kelime ('qâle' 1. kelime ardından; ayet sonunda kapanmıyor); 7:110 söz sürüyor, 7. kelimede kapanır; 7:111 söz içi 2-7. kelime ('qâlû' 1. kelime ardından; ayet sonunda kapanmıyor); 7:112 söz sürüyor, 4. kelimede kapanır; "
 "7:113 söz içi 5-11. kelime ('qâlû' 4. kelime ardından; 11. kelimede kapanır); 7:114 söz içi 2-5. kelime ('qâle' 1. kelime ardından; 5. kelimede kapanır); 7:115 söz içi 2-10. kelime ('qâlû' 1. kelime ardından; 10. kelimede kapanır); 7:116 söz içi 2. kelime ('qâle' 1. kelime ardından; 2. kelimede kapanır); "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 109 116 30' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; REM sapması 7:110 (6. kelime) — süren söz içinde soru öncesi istînâf 'fe'si ('fe-mâzâ'); "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:110 'fe-mâzâ' (6.) REM; 7:111 've exâhu' (3.) CONJ, 've ersil' (4.) CONJ; 7:113 've câ'e's-saharatu' (1.) REM; 7:114 've innekum' (3.) CONJ; 7:115 've immâ' (6.) CONJ; 7:116 'fe-lemmâ' (3.) REM, 've'sterhebûhum' (8.) CONJ, 've câ'û' (9.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:110 ◈K أرض ('ardikum' 5. kelime — K1); 7:116 ◈B أنس ('n-nâsi' 7. kelime — B1), 7:116 ◈B عين ('a'yune' 6. kelime — B3); 7:109, 7:111-115 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 109 116 30'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 8 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:109 (yok), 7:110 (26:35, 20:63), 7:111 (26:36, 26:53), 7:112 (10:79), 7:113 (26:41), 7:114 (26:42), 7:115 (20:65), 7:116 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:115 لقي ×2; 7:116 سحر ×2, لقي ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:109 söz açılır, şahıs geçişi yok, edim geçişi haber → haber; 7:110 söz kapanır, şahıs geçişi 3 → 2, edim geçişi haber → soru; 7:111 söz açılır, şahıs geçişi 2 → 3, edim geçişi soru → emir; 7:112 söz kapanır, şahıs sayısında toplam farkı (2MS 1 · 3. şahıs 2 — kelime başına 1 / 1; ölçüm baskın 3), şahıs geçişi yok, edim geçişi emir → haber; "
 "7:113 söz açılır, söz kapanır, şart → cevap (COND 'in' 8. kelime; cevap önde 'inne lenâ le-ecran' 5. kelime), şahıs geçişi 3 → 1, edim geçişi haber → şart; 7:114 söz açılır, söz kapanır, cevap edatı kapsam dışı (morph ANS 'na'am' 2. kelime), şahıs sayısında beraberlik (2MP 1 · 3. şahıs 1 — ölçüm baskın 3), şahıs geçişi 1 → 3, edim geçişi şart → haber; "
 "7:115 söz açılır, söz kapanır, şahıs sayısında beraberlik (1P 2 · 3. şahıs 2 — ölçüm baskın 3), şahıs geçişi yok, edim geçişi haber → nida; 7:116 söz açılır, söz kapanır, şahıs geçişi yok, edim geçişi nida → emir; ölçüm iltifât 7:109-116 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:109 'inne hâzâ le-sâhirun 'alîm' — tekit edatı, işaret ismi, lâm ve haber ile sıfat (morph ACC + DEM + EMPH + N + ADJ); 7:115 'immâ en tulqiye ve immâ en nekûne' — seçme edatı, masdar edatı ve muzâri (morph EXL + SUB + IMPF); "
 "7:116 'fe-lemmâ elqav' — istînâf ve zaman edatı ile fiil (morph REM + T + PERF)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:110 1-5. kelime — 26:35 ile harekesiz eş, 20:63 ile lemma dizisi eşi (sayım: 'say 7:110 1-5', 'dizi 7 110 1 5'; ölçüm esit2 BENZER); 7:111 2-3. kelime — 26:36 ile harekesiz eş (sayım: 'say 7:111 2-3'); 7:111 5-7. kelime — 26:36 ve 26:53 ile harekesiz eş (sayım: 'say 7:111 5-7'); "
 "7:112 1-4. kelime — 10:79 ile lemma dizisi eşi (sayım: 'dizi 7 112 1 4'); 7:113 6-11. kelime — 26:41 ile harekesiz eş (sayım: 'say 7:113 6-11'); 7:114 1-3. kelime — 26:42 ile harekesiz eş (sayım: 'say 7:114 1-3'; ölçüm esit2 BENZER); 7:115 1-8. kelime — 20:65 ile harekesiz eş (sayım: 'say 7:115 1-8'; ölçüm esit2 BENZER); 7:115 kök لقي ikilemesi; 7:116 kök سحر ve لقي ikilemesi; geniş eşli sayımlar: yok",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 30'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'yurîdu en yuxricekum min ardikum' 7:110 'sizi yurdunuzdan çıkarmak istiyor' / 26:35 'sizi yurdunuzdan çıkarmak istiyor' (emsal metninde) — çakışma değil; 'min ardikum' 7:110 'yurdunuzdan' / 26:35 'yurdunuzdan' (emsal metninde) — çakışma değil (daraltılmış kalıp); 'fe-mâzâ te'murûn' 7:110 'ne buyurursunuz' / 26:35 'ne buyurursunuz' (emsal metninde) — çakışma değil (daraltılmış kalıp); 'min ardikum' 7:110 'yurdunuzdan' / 20:63 'yurdunuzdan' (emsal metninde) — çakışma değil (daraltılmış kalıp; 'dizi 7 110 1 5' 20:63 ile eş — ikil / tekil çekim farkı); 'ercih ve exâhu' 7:111 'Onu ve kardeşini beklet' / 26:36 'Onu ve kardeşini beklet' (emsal metninde) — çakışma değil; 'fi'l-medâ'ini hâşirîn' 7:111 'şehirlere toplayıcılar' / 26:36 'şehirlere toplayıcılar' (emsal metninde) — çakışma değil (daraltılmış kalıp; 'say 7:111 4-7' korpusta 1, 'dizi 7 111 5 7' 26:36 ve 26:53 ile eş — fiil farkı); 'fi'l-medâ'ini hâşirîn' 7:111 'şehirlere toplayıcılar' / 26:53 'şehirlere toplayıcılar' (emsal metninde) — çakışma değil (daraltılmış kalıp); 'bi-kulli sâhirin' 7:112 'her büyücüyü' / 10:79 'Bütün bilgin büyücüleri' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; 'her' / 'bütün' — 'kull' karşılığı, tekil / çoğul; 'say 7:112 1-4' korpusta 1, 'dizi 7 112 1 4' 10:79 ile eş — fiil çekimi farkı); 'lenâ le-ecran' 7:113 'bize elbette bir ücret' / 26:41 'bize bir ücret' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; 'elbette' / soru — 'le' karşılığı; 'say 7:113 1-3' ve 'say 7:113 5-7' korpusta 1, 'dizi 7 113 1 2' ve 'dizi 7 113 5 11' 26:41 ile eş — soru öneki ve sıra farkı); 'in kunnâ nahnu'l-ğâlibîn' 7:113 'Eğer galip gelenler biz olursak' / 26:41 'Galip gelenler biz olursak' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; 'Eğer' / karşılıksız — 'in' karşılığı); 'qâle na'am ve innekum' 7:114 'Dedi ki: Evet; ve siz' / 26:42 'Dedi: Evet; o zaman siz' (emsal metninde) — çakışma — tam okuma sonu ('ve' / 'o zaman' — 26:42 'izen' karşılığı; 'say 7:114 3-5' korpusta 1, 'dizi 7 114 4 5' 26:42 ile eş — 'izen' ara kelimesi); 'le-mine'l-muqarrabîn' 7:114 'elbette yakınlardan olursunuz' / 26:42 'mutlaka yakınlardan olursunuz' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; 'elbette' / 'mutlaka' — 'le' karşılığı); 'immâ en tulqiye' 7:115 'Ya sen at' / 20:65 'Ya sen at' (emsal metninde) — çakışma değil (daraltılmış kalıp; 'say 7:115 6-10' ve 'say 7:115 7-9' korpusta 1, 'dizi 7 115 1 8' 20:65 ile eş — 'nahnu'l-mulqîn' / 'evvele men elqâ' kalıp farkı); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:109 'qâle' PERF — meal 'dedi'; "
 "7:110 'yurîdu' IMPF IND — meal 'istiyor'; 'yuxricekum' IMPF SUBJ ('en' ile) — meal 'çıkarmak'; 'te'murûn' IMPF IND — meal 'buyurursunuz'; 7:111 'qâlû' PERF — meal 'Dediler'; 'ercih' IMPV — meal 'beklet'; 've ersil' IMPV — meal 'gönder'; 7:112 'ye'tûke' IMPF JUS — meal 'getirsinler'; "
 "7:113 've câ'e' PERF — meal 'geldi'; 'qâlû' PERF — meal 'Dediler'; 'kunnâ' PERF ('in' ile) — meal 'olursak'; 7:114 'qâle' PERF — meal 'Dedi'; 7:115 'qâlû' PERF — meal 'Dediler'; 'tulqiye' IMPF SUBJ ('en' ile) — meal 'at'; 'nekûne' IMPF SUBJ ('en' ile) — meal 'olalım'; "
 "7:116 'qâle' PERF — meal 'Dedi'; 'elqû' IMPV — meal 'Atın'; 'elqav' PERF ('lemmâ' ile) — meal 'Atınca'; 'seharû' PERF — meal 'büyülediler'; 've'sterhebûhum' PERF — meal 'korkuttular'; 've câ'û' PERF — meal 'getirdiler'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'yurîdu' IMPF 7:110'da şimdiki zaman ('-iyor') ile; 'yuxricekum' IMPF 7:110'da isim-fiil ('-mak') ile; 'te'murûn' IMPF 7:110'da geniş zaman ('-ursunuz') ile; 'ye'tûke' IMPF 7:112'de emir ('-sinler') ile; "
 "'kunnâ' PERF 7:113'te şart ('-ursak') ile; 'tulqiye' IMPF 7:115'te emir ('at') ile; 'nekûne' IMPF 7:115'te istek ('-alım') ile; 'elqav' PERF 7:116'da zarf-fiil ('-ınca') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'en' (SUB: '-me' / '-mak' / karşılıksız) — çakışma değil (masdar edatı); 've' (CONJ: 've' / 'da' / karşılıksız) — çakışma değil (atıf, 'immâ' ile seçme); 'hum' ('onları' / 'onların') — çakışma değil (nesne, tamlama); 'kum' ('size' / 'sizi' / 'siz' / iyelik eki) — çakışma değil (fiil yönetimi, nesne, 'inne' ismi, tamlama); 'nâ' ('bize' / iyelik eki) — çakışma değil (fiil yönetimi, tamlama)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 109 116 30'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:109-116 tarayıcı vermedi (cipa_tarama7_adaylari.json) — söz ve anlatı, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:109-116 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök سحر 7:109 ('le-sâhirun'), 7:112 ('sâhirin'), 7:113 ('s-saharatu') ve 7:116 ('seharû', 'bi-sihrin') ile bölüm içi; kök علم 7:109 (''alîm') ve 7:112 (''alîm') ile bölüm içi; kök جيأ 7:113 ('ve câ'e') ve 7:116 ('ve câ'û') ile bölüm içi; kök كون 7:113 ('kunnâ') ve 7:115 ('nekûne') ile bölüm içi; kök لقي 7:115 ('tulqiye', 'l-mulqîn') ve 7:116 ('elqû', 'elqav') ile bölüm içi; kök قول 7:109 ('qâle'), 7:111 ('qâlû'), 7:113 ('qâlû'), 7:114 ('qâle'), 7:115 ('qâlû') ve 7:116 ('qâle') ile bölüm içi; bölümün önceki bloğuyla ortak kökler: أتي (7:106 / 7:112), جيأ (7:105, 7:106 / 7:113, 7:116), رسل (7:104, 7:105 / 7:111), علم (7:104 / 7:109, 7:112), قول (7:104, 7:105, 7:106 / 7:109, 7:111, 7:113, 7:114, 7:115, 7:116), كون (7:103, 7:106 / 7:113, 7:115), لقي (7:107 / 7:115, 7:116), ملأ (7:103 / 7:109); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 11-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 29, 30 ve 31; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b30/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 109 116 30'; lem_bozuk.py 30 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 109 116 → AYN_SONUC; sunum/bolum4_kurallar.py 109 116 30 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 109 116 30 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 47)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 30 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('qâle', 'mele'', 'min', 'qavm', 'fir'avn', 'inne', 'zâ', 'sâhir', ''alîm', 'erâde', 'en', 'exrece', 'ard', 'turcî' (morph LEM ham biçim), 'ax', 'fî', 'medâ'in', 'hâşir', 'etâ', 'kull', 'câ'e', 'ecr', 'in', 'kâne', 'ğâlib', 'na'am', 'muqarrab', 'mûsâ', 'immâ', 'elqâ'); joker '_' lemmasız zamir öğesinde ('nahnu') ve önek lemmalı zamir öğesinde ('lenâ' — önek ل, dizi öğesi boş); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (109, 116): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_109_116.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b28k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '109', '116'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '109', '116', '30'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '109', '116', '30'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '109', '116', '30', '--tazelik-yok')}
    for _n in range(7, 47): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '109', '116', '30')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46 = [_R['B%d' % _n].splitlines() for _n in range(6, 47)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
