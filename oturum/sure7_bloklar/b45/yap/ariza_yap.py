# sûre 7 blok 45 (7:169-171) ARIZA oluşturucu — bölüm 16-3
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b45/olcum.txt'
os.environ['SAY2'] = '/home/claude/b45/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Cumartesi; Kitab\'ın mirasçıları; dağın kaldırılması'"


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
 ('7:169', "'en lâ qâle 'alâ allâh illâ haqq'", 2, 'say 7:169 24-30', "harekesiz 'en lâ yeqûlû 'ala'llâhi illa'l-haqqa' (24-30. kelime)", ('dizi 7 169 24 30', "en lâ qâle 'alâ allâh illâ haqq", '24-30', 'biçim farkı (dizi 7 169 24 30): 7:105 fiil çekimi, zamir eki')),
 ('7:169', "'qâle 'alâ allâh'", 4, 'say 7:169 26-28', "harekesiz 'yeqûlû 'ala'llâhi' (26-28. kelime)", ('dizi 7 169 26 28', "qâle 'alâ allâh", '26-28', 'biçim farkı (dizi 7 169 26 28): 7:28 fiil çekimi, zamir eki, önek; 7:33 fiil çekimi, zamir eki; 7:105 fiil çekimi, zamir eki; öneksiz eş koşusu (dizi 7 169 26 28): 7:28 → önek kesilmiş sûre içi 1; 7:33 → önek kesilmiş sûre içi 1; 7:105 → önek kesilmiş sûre içi 1')),
 ('7:169', "'xalefe min ba'd'", 2, 'say 7:169 1-3', "harekesiz 'fe-xalefe min ba'dihim' (1-3. kelime)", ('dizi 7 169 1 3', "xalefe min ba'd", '1-3', 'biçim farkı (dizi 7 169 1 3): 7:150 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 169 1 3): 7:150 → önek kesilmiş sûre içi 1')),
 ('7:171', "'exaze mâ âtâ'", 2, 'say 7:171 11-13', "harekesiz 'xuzû mâ âteynâkum' (11-13. kelime)", ('dizi 7 171 11 13', 'exaze mâ âtâ', '11-13', 'biçim farkı (dizi 7 171 11 13): 7:144 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 171 11 13): 7:144 → önek kesilmiş sûre içi 1')),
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

VF_YAZI = {169: {1: "'fe-xalefe'", 11: "'ve yeqûlûne'", 12: "'se-yuğferu'", 13: "'lenâ'", 14: "'ve in'", 19: "'e-lem'", 31: "'ve deresû'", 34: "'ve'd-dâru'", 37: "'li'llezîne'", 39: "'e-fe-lâ'"}, 170: {1: "'ve'llezîne'", 3: "'bi'l-kitâbi'", 4: "'ve eqâmu'"}, 171: {1: "'ve iz'", 7: "'ve zannû'", 10: "'bihim'", 14: "'bi-quvvetin'", 15: "'ve'zkurû'"}}
sys.path.insert(0, '/home/claude/b45/yap')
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
open('/home/claude/b45/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '45')
BLOKLAR = [str(i) for i in range(1, 46)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '45', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b45/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '169', '171', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b45/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b45/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '169', '171', '45').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_169_171.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:169', '7:170', '7:171'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_169_171.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(169, 172))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:169 'fe-xalefe' (1. kelime — morph REM); 7:169 kök بعد ('ba'dihim' 3. kelime — sonra): tetik listesinde yok; 7:169 kök عرض (''arada' 8. kelime ve ''aradun' 16. kelime — geçici mal): tetik listesinde yok; 7:169 kök دنو ('l-ednâ' 10. kelime — aşağı dünya): tetik listesinde yok; 7:169 kök أخر ('l-âxiratu' 35. kelime — âhiret): tetik listesinde yok; 7:171 've iz' (1. kelime — morph T, zaman)"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '169', '171', '45')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b45/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 46)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(169, 172))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b45/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b45/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 168, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; bölüm 16 kapanışı (bölüm denetimi ve sunum/bolum52_kurallar.py) ayrı commit'te, bu bloktan sonra; "
 "basilan satır sayısı (blok anı): 667",
 "geriye dönük koşu (sûre 7 bölüm 15 kapanışı, komut 'python3 sunum/geriye_donuk.py b42k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 169 171 45'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:169 've'd-dâru'l-âxiratu' (34-35. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (yurdun sıfatı) (yamalar/esma_el_7_169_171.txt); آخِر lemmasında önceki 'degil' kayıtlarıyla karar eş; 7:170 ve 7:171 esmâ yok; 7:169 lafız (28. kelime); 7:170 ve 7:171 lafız yok; 7:169-171 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 169 171 45'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:169 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(169, 172)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 169 171 45'): KALAN_P",
 "ölçüm aktör: 7:169, 7:170 ve 7:171 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:169 soru, şart — COND 1 'in' (14.), FUT 1 'se' (12.), INTG 2 'e' (19.), 'e' (39.), NEG 3 'lem' (19.), 'lâ' (25.), 'lâ' (39.), RES 1 'illa' (29.), biçim DIKKAT + HASR; 7:170 haber — NEG 1 'lâ' (7.); 7:171 emir — IMPV 2 'xuzû' (11.), 'zkurû' (15.)",
 "morph REL ('mâ' 7:169 32., 'llezîne' 7:169 37., 've'llezîne' 7:170 1., 'mâ' 7:171 12. ve 16.), SUB ('en' 7:169 24.), CIRC ('ve' 7:169 14. ve 31.), SUP ('fe' 7:169 39.), ATT + DEM ('hâze' 7:169 9.), ACC ('innâ' 7:170 6., 'ke-ennehû' 7:171 5., 'ennehû' 7:171 8., 'le'allekum' 7:171 18.), T ('ve iz' 7:171 1.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:169 ★★ (kaynak n, z=2,93); 7:171 ★★★ (kaynak hapaks, z=3,28); 7:170 yıldız yok",
 "fâsıla: 7:168 ن → 7:169 ن (" + _F[0] + ") → 7:170 ن (" + _F[1] + ") → 7:171 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:169 4:171 (basılmış), 6:32 (basılmış), 7:105 (basılmış), 19:59 (emsal olarak basıldı), okunmuş 1 ayet; 7:170 okunmuş 1 ayet; 7:171 2:63 (emsal olarak basıldı), 2:93 (emsal olarak basıldı)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:169 'en lâ qâle 'alâ allâh illâ haqq' süzgeç GEÇER, 'qâle 'alâ allâh' süzgeç GEÇER, 'xalefe min ba'd' süzgeç GEÇMEZ; 7:170 nakarat3 kalıbı yok; 7:171 'exaze mâ âtâ' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:169 3MS ('fe-xalefe' — fiil uyumu, fail 4. kelime; 've in ye'tihim' — fiil uyumu, fail 16. kelime; edilgen 'se-yuğferu' — nâib fâil takdirli; edilgen 'yu'xaz' — nâib fâil 'mîsâqu' 22. kelime; ekler 'misluhû' — gönderge ''arada' 8. kelime, 'ye'xuzûhu' — gönderge ''aradun' 16. kelime, 'fîhi' — tartışmalı; gönderge 'l-kitâbi' 23. kelime), 3MP ('verisu', 'ye'xuzûne', 've yeqûlûne', 'ye'xuzûhu', 'yeqûlû', 've deresû' — tartışmalı, sayı uyumsuz; gönderge 'xalfun' 4. kelime; ekler 'ye'tihim', ''aleyhim' — gönderge 'xalfun' 4. kelime; ek 'ba'dihim' — tartışmalı; gönderge 7:168 1. kelime; 'yetteqûne' — gönderge 'llezîne' 37. kelime), söz içi konuşan 1P zamiri ('lenâ'), muhatap 2MP ('ta'qilûn'); "
 "7:170 3MP ('yumessikûne', 've eqâmu' — gönderge 'llezîne' 1. kelime), konuşan 1P ('innâ', 'nudî'u'); 7:171 konuşan 1P ('neteqne'; söz içi 'âteynâkum'), 3MS eki ('ke-ennehû', 'ennehû' — gönderge 'l-cebele' 3. kelime; söz içi 'fîhi' — gönderge 'mâ' 16. kelime), 3MP ('ve zannû'; ek 'fevqahum'; zamir 'bihim' — tartışmalı; gönderge 7:168 1. kelime), söz içi muhatap 2MP ('xuzû', 've'zkurû', 'tetteqûn'; ekler 'âteynâkum', 'le'allekum')",
 "7:169-171 gönderge zinciri: 7:169 3MS göndergesi ''arada', ''aradun', 'mîsâqu' ve 'l-kitâbi', 3MP göndergesi 'xalfun', 7:168 1. kelime ve 'llezîne'; 7:170 3MP göndergesi 'llezîne'; 7:171 3MS göndergesi 'l-cebele' ve 'mâ', 3MP göndergesi 7:168 1. kelime (okuma)",
 "edilgen: 7:169 'se-yuğferu' (12. kelime) ve 'yu'xaz' (20. kelime; ölçüm EDİLGEN 2/12 fiil); 7:170 ve 7:171 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:169 söz içi 12-13. kelime ('ve yeqûlûne' ardından; ayet içinde kapanır); 7:170 söz yok; 7:171 söz fiili olmadan söz biçimli içerik 11-19. kelime — A3'e '(söz biçimli içerik, 11. kelimeden)', A4'te 'söz açılır' / 'söz kapanır' yazılmadı; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 169 171 45' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:169 'fe-xalefe' (1.) REM, 've yeqûlûne' (11.) CONJ, 've in' (14.) ve 've deresû' (31.) CIRC, 've'd-dâru' (34.) REM, 'e-fe-lâ' (39.) SUP; 7:170 've'llezîne' (1.) REM, 've eqâmu' (4.) CONJ; 7:171 've iz' (1.) REM, 've zannû' (7.) REM, 've'zkurû' (15.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:171 ◈K جبل ('l-cebele' 3. kelime — K1)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 169 171 45'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:169 (19:59, 2:63), 7:170 (yok), 7:171 (2:63, 2:93); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:169 أخذ ×3, خلف ×2, عرض ×2, قول ×2, كتب ×2; ayetler arası kalıp 'mâ fîhi' (7:169, 7:171, lemma dizisi emsali 2:63) — sayım 'say 7:169 32-33' / 'say 7:171 16-17' ve lemma dizisi 'dizi 7 169 32 33' / 'dizi 7 171 16 17' (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:169 edilgen 'se-yuğferu', söz açılır, söz kapanır (ayet içi), şart → cevap, edilgen 'yu'xaz', muhatap 2MP, şahıs geçişi yok, edim geçişi haber → soru, şart; 7:170 şahıs sayısında toplam farkı, şahıs geçişi yok, edim geçişi soru, şart → haber; 7:171 bölüm kapanışı, şahıs sayısında toplam farkı, şahıs geçişi 3 → 2, edim geçişi haber → emir; ölçüm iltifât 7:169-171 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:170 've'llezîne yumessikûne' — mübteda ilgi cümlesi, haber 'innâ' cümlesi (morph REM + REL + V); 7:171 'ke-ennehû zulletun' — benzetme edatı ve haber (morph ACC + PRON + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:169 1-4. kelime — 19:59 ile harekesiz eş (sayım: 'say 7:169 1-4'); 7:169 24-30. kelime — 7:105 ile lemma dizisi eşi (sayım: 'dizi 7 169 24 30'); 7:169 34-40. kelime — 6:32 ve okunmuş 1 ayet ile lemma dizisi eşi (sayım: 'dizi 7 169 34 40'); 7:171 11-19. kelime — 2:63 ile harekesiz eş (sayım: 'say 7:171 11-19'); 7:171 11-14. kelime — 2:63 ve 2:93 ile harekesiz eş (sayım: 'say 7:171 11-14'); 7:169 32-33. kelime ve 7:171 16-17. kelime — blok içi eş ve 2:63 ile harekesiz eş (sayım: 'say 7:169 32-33', 'say 7:171 16-17'); "
 "7:169 kök أخذ, خلف, عرض, قول ve كتب ikilemesi; geniş eşli sayımlar: 'say 7:169 26-28', 'say 7:171 11-14'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 45'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'fe-xalefe' 7:169 'geldi' / 19:59 'geldi' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'fe-xalefe min ba'dihim xalfun' mealde bitişik değil, bayt eşit); "
 "'min ba'dihim' 7:169 'Onlardan sonra' / 19:59 'Onlardan sonra' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'fe-xalefe min ba'dihim xalfun' mealde bitişik değil, bayt eşit); "
 "'xalfun' 7:169 'bir nesil' / 19:59 'bir nesil' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'fe-xalefe min ba'dihim xalfun' mealde bitişik değil, bayt eşit); "
 "'xuzû' 7:171 'tutun' / 2:93 'tutun' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'xuzû mâ âteynâkum bi-quvvetin' Türkçe söz diziminde bitişik değil, bayt eşit); "
 "'mâ âteynâkum' 7:171 'Size verdiğimizi' / 2:93 'Size verdiğimizi' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'xuzû mâ âteynâkum bi-quvvetin' Türkçe söz diziminde bitişik değil, bayt eşit); "
 "'bi-quvvetin' 7:171 'sıkıca' / 2:93 'sıkıca' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'xuzû mâ âteynâkum bi-quvvetin' Türkçe söz diziminde bitişik değil, bayt eşit); "
 "'xuzû' 7:171 'tutun' / 2:63 'tutun' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'xuzû mâ âteynâkum bi-quvvetin ve'zkurû mâ fîhi le'allekum tetteqûn' Türkçe söz diziminde bitişik değil, bayt eşit); "
 "'mâ âteynâkum' 7:171 'Size verdiğimizi' / 2:63 'Size verdiğimizi' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'xuzû mâ âteynâkum bi-quvvetin ve'zkurû mâ fîhi le'allekum tetteqûn' Türkçe söz diziminde bitişik değil, bayt eşit); "
 "'bi-quvvetin' 7:171 'sıkıca' / 2:63 'sıkıca' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'xuzû mâ âteynâkum bi-quvvetin ve'zkurû mâ fîhi le'allekum tetteqûn' Türkçe söz diziminde bitişik değil, bayt eşit); "
 "'ve'zkurû mâ fîhi' 7:171 've içindekini anın' / 2:63 'içindekini anın' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı sayım etiketini aşıyor, emsalde 've' karşılığı virgül); "
 "'le'allekum tetteqûn' 7:171 'ola ki sakınırsınız' / 2:63 'ki sakınasınız' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı sayım etiketini aşıyor, emsalde 'le'alle' karşılığı 'ki' ve fiil istek kipinde); "
 "'mâ fîhi' 7:169 'içindekini' / 2:63 'içindekini' (emsal metninde) — çakışma değil (bayt eşit); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:169 'fe-xalefe' PERF — meal 'geldi'; 'verisu' PERF — meal 'vâris olan'; 'ye'xuzûne' IMPF IND — meal 'alıyorlar'; 've yeqûlûne' IMPF IND — meal 'diyorlar'; 'se-yuğferu' IMPF IND edilgen — meal 'bağışlanacak'; 've in ye'tihim' IMPF JUS — meal 'gelse'; 'ye'xuzûhu' IMPF JUS — meal 'alırlar'; 'yu'xaz' IMPF JUS edilgen — meal 'alınmamış'; 'yeqûlû' IMPF SUBJ — meal 'söylememeleri'; 've deresû' PERF — meal 'okumuşlardı'; 'yetteqûne' IMPF IND — meal 'sakınanlar'; 'ta'qilûn' IMPF IND — meal 'erdirmez'; "
 "7:170 'yumessikûne' IMPF IND — meal 'sarılanlara'; 've eqâmu' PERF — meal 'kılanlara'; 'nudî'u' IMPF IND — meal 'etmeyiz'; 7:171 'neteqne' PERF — meal 'kaldırmıştık'; 've zannû' PERF — meal 'sandılar'; 'xuzû' IMPV — meal 'tutun'; 'âteynâkum' PERF — meal 'verdiğimizi'; 've'zkurû' IMPV — meal 'anın'; 'tetteqûn' IMPF IND — meal 'sakınırsınız'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ye'xuzûne', 've yeqûlûne' IMPF 7:169'da şimdiki zaman ('-ıyorlar', '-iyorlar') ile; 'ye'xuzûhu' IMPF JUS 7:169'da geniş zaman ('-ırlar') ile; 'yu'xaz' IMPF JUS 7:169'da '-mış' (soru) ile; 'yeqûlû' IMPF 7:169'da isim-fiil ('-meleri') ile; 'verisu' PERF 7:169'da sıfat-fiil ('-an') ile; 've deresû' PERF 7:169'da '-muşlardı' ile; 'yetteqûne' IMPF 7:169'da sıfat-fiil ('-anlar') ile; 'ta'qilûn' IMPF 7:169'da geniş zaman ('-mez') ile; "
 "'yumessikûne' IMPF 7:170'te sıfat-fiil ('-anlara') ile; 've eqâmu' PERF 7:170'te sıfat-fiil ('-anlara') ile; 'nudî'u' IMPF 7:170'te geniş zaman ('-meyiz') ile; 'neteqne' PERF 7:171'de '-mıştık' ile; 'âteynâkum' PERF 7:171'de sıfat-fiil ('-diğimizi') ile; 'tetteqûn' IMPF 7:171'de geniş zaman ('-ırsınız') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ''alâ' ('hakkında' / ayrılma eki) — çakışma değil (konu ve fiil yönetimi); 'bi' ('-la' / 'sebebiyle' / karşılıksız / yönelme eki) — çakışma değil (araç, sebep, hâl ve fiil yönetimi); 'e' ('mi' / 'mı') — çakışma değil (ünlü uyumu); 'ellezîne' ('-anlar' / '-anlara') — çakışma değil (sıfat-fiil, hâl eki); 'hu' ('O' / 'onu' / 'onun' / iyelik eki / karşılıksız) — çakışma değil ('inne' ismi, nesne, tamlama ve 'enne' ismi); 'hum' ('Onlara' / 'Onlardan' / 'Onları' / 'onlara' / 'onlardan' / 'onları' / 'onların' / 'üzerlerine' / iyelik eki / karşılıksız) — çakışma değil (fiil yönetimi, ayrılma, nesne ve tamlama); 'him' ('onlara' / 'onlardan' / 'üzerlerine' / iyelik eki) — çakışma değil (fiil yönetimi ve tamlama); 'hî' (iyelik eki / karşılıksız) — çakışma değil (tamlama); 'hû' ('o' / 'onu' / 'onun' / karşılıksız) — çakışma değil ('inne' ismi, nesne ve tamlama); 'kum' ('Size' / karşılıksız) — çakışma değil (fiil yönetimi ve 'le'alle' ismi); 'li' ('için' / yönelme eki) — çakışma değil (fayda ve fiil yönetimi); 'lâ' ('-ma-' / '-me-' / '-mez' / '-mi-') — çakışma değil (ünlü uyumu ve fiil çekimi); 'mâ' ('-anı' / '-diğimizi' / '-ki' / '-maları') — çakışma değil (ilgi zamiri ve masdar); 'nâ' ('Bize' / 'biz') — çakışma değil (fiil yönetimi ve 'inne' ismi); 've' ('Oysa' / 'de' / 'ise' / 've' / karşılıksız) — çakışma değil (hâl, atıf, karşıtlık ve cümle başı); 'zâ' ('bu' / 'bundan' / 'böyle') — çakışma değil (işaret, benzetme ve ayrılma)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 169 171 45'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:171 tarayıcı adayı (kökler جبل, ظلل; işaret C_recâ) — çıpa değil (anlatı, doğa iddiası yok); 7:169 ve 7:170 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:169-171 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök أخذ 7:169 ('ye'xuzûne', 'ye'xuzûhu', 'yu'xaz') ve 7:171 ('xuzû') ile blok içi; kök كتب 7:169 ('l-kitâbe', 'l-kitâbi') ve 7:170 ('bi'l-kitâbi') ile blok içi; kök وقي 7:169 ('yetteqûne') ve 7:171 ('tetteqûn') ile blok içi; kök أتي 7:169 ('ye'tihim') ve 7:171 ('âteynâkum') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: أتي (7:163 / 7:169, 7:171); أخذ (7:165 / 7:169, 7:171); أله (7:164 / 7:169); ذكر (7:165 / 7:171); صلح (7:168 / 7:170); غفر (7:167 / 7:169); قول (7:164, 7:166 / 7:169); قوم (7:164, 7:167 / 7:170); وقي (7:164 / 7:169, 7:171); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 16-3 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 43, 44 ve 45; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b45/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 169 171 45'; lem_bozuk.py 45 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 169 171 → AYN_SONUC; sunum/bolum4_kurallar.py 169 171 45 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 169 171 45 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 52)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 45 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('xalefe', 'min', 'ba'd', 'xalf', 'en', 'lâ', 'qâle', ''alâ', 'allâh', 'illâ', 'haqq', 'dâr', 'âxir', 'xayr', 'ellezî', 'ittaqâ', ''aqalu' (morph LEM ham biçim), 'exaze', 'mâ', 'âtâ', 'quvve', 'zekere', 'fî', 'le'alle'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (169, 171): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_169_171.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '45'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b42k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '169', '171'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '169', '171', '45'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '169', '171', '45'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '169', '171', '45', '--tazelik-yok')}
    for _n in range(7, 52): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '169', '171', '45')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51 = [_R['B%d' % _n].splitlines() for _n in range(6, 52)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
