# sûre 7 blok 31 (7:117-126) ARIZA oluşturucu — bölüm 11-3
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b31/olcum.txt'
os.environ['SAY2'] = '/home/claude/b31/say2.txt'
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
 ('7:117', "'evhâ ilâ mûsâ'", 2, 'say 7:117 1-3', "harekesiz 've evhaynâ ilâ mûsâ' (1-3. kelime)", ('dizi 7 117 1 3', 'evhâ ilâ mûsâ', '1-3', 'biçim farkı (dizi 7 117 1 3): basılmamış eş yazım eş')),
 ('7:118', "'mâ kâne 'amile'", 4, 'say 7:118 4-6', "harekesiz 'mâ kânû ya'melûn' (4-6. kelime); biçim öğesi 'kânû' fiil çekimi (lemma dizisi sûre içi 5, nakarat3 4)", ('dizi 7 118 4 6', "mâ kâne 'amile", '4-6', 'biçim farkı (dizi 7 118 4 6): 7:43 fiil çekimi, zamir eki, önek; basılmamış eş yazım eş; basılmamış eş yazım eş; basılmamış eş yazım eş; öneksiz eş koşusu (dizi 7 118 4 6): 7:43 → önek kesilmiş sûre içi 1; basılmamış eş → önek kesilmiş sûre içi 4; basılmamış eş → önek kesilmiş sûre içi 4; basılmamış eş → önek kesilmiş sûre içi 4')),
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

VF_YAZI = {117: {1: "'ve evhaynâ'", 7: "'fe-izâ'"}, 118: {1: "'fe-veqa'a'", 3: "'ve batale'"}, 119: {1: "'fe-ğulibû'", 3: "'ve'nqalebû'"}, 120: {1: "'ve ulqiye'"}, 121: {3: "'bi-rabbi'"}, 122: {3: "'ve hârûn'"}, 123: {4: "'bihî'", 8: "'lekum'", 10: "'hâzâ'", 11: "'le-mekrun'", 15: "'li-tuxricû'", 18: "'fe-sevfe'"}, 124: {1: "'le-uqatti'anne'", 3: "'ve erculekum'", 7: "'le-usallibennekum'"}, 126: {1: "'ve mâ'", 7: "'bi-âyâti'", 15: "'ve teveffenâ'"}}
sys.path.insert(0, '/home/claude/b31/yap')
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
open('/home/claude/b31/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '31')
BLOKLAR = [str(i) for i in range(1, 32)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '31', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b31/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '117', '126', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b31/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b31/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '117', '126', '31').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_117_126.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:117', '7:118', '7:119', '7:120', '7:121', '7:122', '7:123', '7:124', '7:125', '7:126'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_117_126.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(117, 127))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:119 'hunâlike' ('hunâlike' 2. kelime — morph T, zaman); 7:120 kök سحر ('s-saharatu' 2. kelime — büyü); 7:123 kök قبل ('qable' 5. kelime — morph T, önce); 7:123 kök أذن ('âzene' 7. kelime — izin); 7:124 kök قطع ('le-uqatti'anne' 1. kelime — kesme); 7:124 kök رجل ('ve erculekum' 3. kelime — ayak); 7:124 kök صلب ('le-usallibennekum' 7. kelime — asma); 7:124 kök جمع ('ecma'în' 8. kelime — toplama); 7:126 'lemmâ' ('lemmâ' 9. kelime — morph T, zaman): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '117', '126', '31')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b31/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 32)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(117, 127))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b31/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b31/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK6 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol mecrur\)', _OL[5]).group(0)))
_MB = _MB.replace('" + _AK7 + "', _esc2(re.search(r'aktör: adlı .*?rol fail\+konusan\)', _OL[6]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 116, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta sunum/kes.py yer tutucu kalıbı çok haneli sıraya açıldı (bölüm 6 kuralı 13 ölçüm alıntısı — satır aynen; 10 ayetlik blokta 7:126 sıra 10), '--sina' kipi mutasyon_sina sınamasına eklendi; sunum/mutasyon_sina.py kes.py sınaması (bölüm 13 denetimi kuralı 9); mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 582",
 "geriye dönük koşu (sûre 7 bölüm 10 kapanışı, komut 'python3 sunum/geriye_donuk.py b28k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 117 126 31'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:117-126 esmâ yok; 7:117-126 lafız yok; 7:121 Rab (3. kelime), 7:122 Rab (1. kelime), 7:125 Rab (4. kelime), 7:126 Rab (8. ve 11. kelime); 7:117, 7:118, 7:119, 7:120, 7:123 ve 7:124 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 117 126 31'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(117, 127)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 117 126 31'): KALAN_P",
 "ölçüm aktör: 7:117 adlı Mûsâ (3. kelime, mecrur); 7:122 adlı Mûsâ (2. kelime, mecrur) ve Hârûn (3. kelime, mecrur); 7:123 adlı Firavun (2. kelime, fail+konuşan); 7:118, 7:119, 7:120, 7:121, 7:124, 7:125 ve 7:126 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:117 emir — IMPV 1 'elqi' (5.); 7:118 haber — kip yok; 7:119 haber — kip yok; 7:120 haber — kip yok; 7:121 haber — kip yok; 7:122 haber — kip yok; "
 "7:123 haber — EMPH 1 'le-mekrun' (11.), FUT 1 'fe-sevfe' (18.), biçim DIKKAT; 7:124 haber — EMPH 4 'le-uqatti'anne' (1.), 'le-usallibennekum' (7.); 7:125 haber — kip yok; 7:126 emir — IMPV 2 'efriğ' (12.), 've teveffenâ' (15.), NEG 1 've mâ' (1.), biçim ISTISNA",
 "morph INT ('en' 7:117 4.), SUR ('fe-izâ' 7:117 7.), REL ('mâ' 7:117 10., 7:118 4.), T ('hunâlike' 7:119 2., 'qable' 7:123 5., 'lemmâ' 7:126 9.), ACC ('inne' 7:123 9., 'innâ' 7:125 2.), SUB ('en' 7:123 6., 7:126 5.), ATT ('hâzâ' 7:123 10.), DEM ('hâzâ' 7:123 10.), PRP ('li-tuxricû' 7:123 15.), EXP ('illâ' 7:126 4.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:119 ★★ (kaynak pas, z=2,52); 7:120 ★★★ (kaynak pas, z=5,38); 7:121 ★★★ (kaynak rab, z=5,01); 7:122 ★★★ (kaynak rab, z=6,78); 7:125 ★★★ (kaynak rab, z=3,94); 7:126 ★★ (kaynak rab, z=2,34); 7:117, 7:118, 7:123 ve 7:124 yıldız yok",
 "fâsıla: 7:116 م → 7:117 ن (" + _F[0] + ") → 7:118 ن (" + _F[1] + ") → 7:119 ن (" + _F[2] + ") → 7:120 ن (" + _F[3] + ") → 7:121 ن (" + _F[4] + ") → 7:122 ن (" + _F[5] + ") → 7:123 ن (" + _F[6] + ") → 7:124 ن (" + _F[7] + ") → 7:125 ن (" + _F[8] + ") → 7:126 ن (" + _F[9] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:117 26:45 (emsal olarak basıldı); 7:118 xref yok; 7:119 xref yok; 7:120 20:70, 26:46 (emsal olarak basıldı); 7:121 20:70, 26:47 (emsal olarak basıldı); 7:122 xref yok; 7:123 20:71, 26:49 (emsal olarak basıldı); 7:124 20:71, 26:49 (emsal olarak basıldı); 7:125 xref yok; 7:126 2:250 (emsal olarak basıldı), okunmuş 1 ayet",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:117 'evhâ ilâ mûsâ' süzgeç GEÇMEZ; 7:118 'mâ kâne 'amile' süzgeç GEÇER; 7:119-126 nakarat3 kalıbı yok; sûre içi eşler — okunmamış 4 ayet (sûre içi 4)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:117 adlı 'mûsâ' (3.); konuşan 1P ('ve evhaynâ'), muhatap 2MS ('elqi'; ek ''asâke'), 3FS ('telqafu'; zamir 'hiye' — gönderge ''asâke' 6. kelime, cinsiyet farkı), 3MP ('ye'fikûn' — gönderge 7:113 2. kelime); "
 "7:118 3MS ('fe-veqa'a' — fiil uyumu, fail 2. kelime), 3MP ('kânû', 'ya'melûn' — gönderge 7:113 2. kelime); 7:119 3MP ('fe-ğulibû' — edilgen; 've'nqalebû' — gönderge 7:113 2. kelime); 7:120 3MS ('ve ulqiye' — fiil uyumu, edilgen, fail 2. kelime); "
 "7:121 3MP ('qâlû' — gönderge 7:120 2. kelime), söz içi konuşan 1P ('âmennâ'); 7:122 adlı 'mûsâ' (2.), 'hârûn' (3.); şahıs işareti yok; "
 "7:123 adlı 'fir'avnu' (2.); 3MS ('qâle' — fiil uyumu, fail 2. kelime), söz içi muhatap 2MP ('âmentum', 'mekertumûhu', 'li-tuxricû', 'ta'lemûn'; ek 'lekum'), söz içi konuşan 1S ('âzene'), söz içi 3MS eki ('bihî' — tartışmalı, gönderge 7:122 2. kelime; 'mekertumûhu' — gönderge 'le-mekrun' 11. kelime), söz içi 3FS eki ('minhâ', 'ehlehâ' — gönderge 'l-medîneti' 14. kelime); "
 "7:124 söz içi konuşan 1S ('le-uqatti'anne', 'le-usallibennekum'), söz içi muhatap 2MP eki ('eydiyekum', 've erculekum', 'le-usallibennekum'); 7:125 3MP ('qâlû' — gönderge 7:120 2. kelime), söz içi konuşan 1P eki ('innâ', 'rabbinâ'); "
 "7:126 söz içi muhatap 2MS ('tenqimu', 'efriğ', 've teveffenâ'), söz içi konuşan 1P ('âmennâ'; ekler 'minnâ', 'rabbinâ', 'câ'etnâ', 'rabbenâ', ''aleynâ', 've teveffenâ'), 3FS ('câ'etnâ' — fiil uyumu, fail 7. kelime)",
 "7:117-126 gönderge zinciri: 7:117, 7:118 ve 7:119 3MP göndergesi 7:113 's-saharatu'; 7:121 ve 7:125 3MP göndergesi 7:120 's-saharatu'; 7:123 'bihî' göndergesi 7:122 'mûsâ' (tartışmalı) (okuma)",
 "edilgen: 7:119 'fe-ğulibû' (1. kelime; I. bab) ve 7:120 've ulqiye' (1. kelime; IV. bab) — ölçüm EDİLGEN 1/2 ve 1/1; 7:117, 7:118 ve 7:121-126 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:117-120 söz yok; 7:121 söz içi 2-4. kelime ('qâlû' 1. kelime ardından; ayet sonunda kapanmıyor); 7:122 söz sürüyor, 3. kelimede kapanır; 7:123 söz içi 3-19. kelime ('qâle' 1. kelime ardından; ayet sonunda kapanmıyor); 7:124 söz sürüyor, 8. kelimede kapanır; "
 "7:125 söz içi 2-5. kelime ('qâlû' 1. kelime ardından; ayet sonunda kapanmıyor); 7:126 söz sürüyor, 16. kelimede kapanır; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 117 126 31' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; REM sapması 7:123 (18. kelime) — süren söz içinde tehdit 'fe'si ('fe-sevfe'); REM sapması 7:126 (1. kelime) — süren söz içinde istînâf 've'si ('ve mâ'); "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:117 've evhaynâ' (1.) CONJ, 'fe-izâ' (7.) REM; 7:118 'fe-veqa'a' (1.) REM, 've batale' (3.) CONJ; 7:119 'fe-ğulibû' (1.) REM, 've'nqalebû' (3.) CONJ; 7:120 've ulqiye' (1.) CONJ; 7:122 've hârûn' (3.) CONJ; 7:123 'fe-sevfe' (18.) REM; 7:124 've erculekum' (3.) CONJ; 7:126 've mâ' (1.) REM, 've teveffenâ' (15.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:119 ◈B قلب ('nqalebû' 3. kelime — B3), 7:124 ◈B يدي ('eydiyekum' 2. kelime — B3), 7:125 ◈B قلب ('munqalibûn' 5. kelime — B3); 7:117, 7:118, 7:120-123 ve 7:126 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 117 126 31'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 10 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:117 (26:45), 7:118 (yok), 7:119 (yok), 7:120 (26:46, 20:70), 7:121 (26:47, 20:70), 7:122 (yok), 7:123 (26:49, 20:71), 7:124 (26:49, 20:71), 7:125 (yok), 7:126 (2:250); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:123 مكر ×2; 7:126 ربب ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11); 'say 7:126 11-11' (yalnız 'rabbenâ' emsal satırı kalıbı için koşuldu, ◇'de anılmaz) meddeli koşularının basılmış eşleri 5:84, 6:30, 6:128, 7:23, 46:34 — bağ kurulmadı",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:117 muhatap 2MS, şahıs sayısında toplam farkı (1P 2 · 3. şahıs 4 — kelime başına 1 / 3; ölçüm baskın 1), şahıs geçişi 3 → 1, edim geçişi emir → emir; 7:118 şahıs geçişi 1 → 3, edim geçişi emir → haber; 7:119 şahıs geçişi yok, edim geçişi haber → haber; 7:120 şahıs geçişi yok, edim geçişi haber → haber; "
 "7:121 söz açılır, şahıs sayısında beraberlik (1P 2 · 3. şahıs 2 — ölçüm baskın 3), şahıs geçişi yok, edim geçişi haber → haber; 7:122 söz kapanır, şahıs geçişi yok, edim geçişi haber → haber; 7:123 söz açılır, şahıs sayısında toplam farkı (2MP 9 · 3. şahıs 5 — kelime başına 5 / 5; ölçüm baskın 2), şahıs geçişi 3 → 2, edim geçişi haber → haber; "
 "7:124 söz kapanır, şahıs geçişi yok, edim geçişi haber → haber; 7:125 söz açılır, şahıs sayısında beraberlik (1P 2 · 3. şahıs 2 — ölçüm baskın 3), şahıs geçişi 2 → 3, edim geçişi haber → haber; 7:126 söz kapanır, şahıs geçişi 3 → 1, edim geçişi haber → emir, bölüm kapanışı; ölçüm iltifât 7:117-126 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:117 'en elqi 'asâke' — açıklama edatı, emir ve nesne (morph INT + IMPV + N); 7:119 'fe-ğulibû hunâlike' — istînâf, edilgen fiil ve işaret zarfı (morph REM + PERF + T); "
 "7:126 've mâ tenqimu minnâ illâ en âmennâ' — istînâf, olumsuzluk edatı, muzâri, istisna ve masdar edatıyla fiil (morph REM + NEG + IMPF + EXP + SUB + PERF)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:117 7-11. kelime — 26:45 ile harekesiz eş (sayım: 'say 7:117 7-11'); 7:120 2-3. kelime — 26:46 ile harekesiz eş (sayım: 'say 7:120 2-3'); 7:121 2-4. kelime — 26:47 ile harekesiz eş (sayım: 'say 7:121 2-4'; ölçüm esit2 TAM); "
 "7:123 5-8. kelime — 26:49 ve 20:71 ile harekesiz eş (sayım: 'say 7:123 5-8'); 7:124 1-5. kelime — 26:49 ile harekesiz eş (sayım: 'say 7:124 1-5'); 7:124 2-5. kelime — 26:49 ve 20:71 ile harekesiz eş (sayım: 'say 7:124 2-5'); 7:126 11-14. kelime — 2:250 ile harekesiz eş (sayım: 'say 7:126 11-14'); 7:123 kök مكر ikilemesi; 7:126 kök ربب ikilemesi; geniş eşli sayımlar: yok",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 31'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'fe-izâ hiye telqafu mâ ye'fikûn' 7:117 'bir anda uydurduklarını yutuyor' / 26:45 'bir de baktılar ki uydurduklarını yutuyor' (emsal metninde) — çakışma — tam okuma sonu ('bir anda' / 'bir de baktılar ki' — 'izâ' karşılığı); "
 "'s-saharatu' 7:120 'Büyücüler' / 20:70 'Büyücüler' (emsal metninde) — çakışma değil (daraltılmış kalıp; 'dizi 7 120 1 3' 20:70 ile eş); 's-saharatu sâcidîn' 7:120 'Büyücüler secde ederek' / 26:46 'büyücüler secdeye kapandı' (emsal metninde) — çakışma — tam okuma sonu ('secde ederek' / 'secdeye kapandı' — hâl ve fiil; 'say 7:120 1-3' korpusta 1, 'dizi 7 120 1 3' 26:46 ve 20:70 ile eş — edilgen fiil farkı); "
 "'âmennâ bi-rabbi' 7:121 'Rabbine iman ettik' / 26:47 'Rabbine iman ettik' (emsal metninde) — çakışma değil (daraltılmış kalıp; ''âlemîn' öğesi ayrıştırıcı sınırında dışarıda); 'âmennâ bi-rabbi' 7:121 'Rabbine iman ettik' / 20:70 'Rabbine iman ettik' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "'qable en âzene lekum' 7:123 'size izin vermeden önce' / 26:49 'size izin vermeden' (emsal metninde) — çakışma — tam okuma sonu ('önce' / karşılıksız — 'qabl' karşılığı; 'say 7:123 3-8' korpusta 1, 'dizi 7 123 3 8' 26:49 ve 20:71 ile eş — önek farkı); 'qable en âzene lekum' 7:123 'size izin vermeden önce' / 20:71 'size izin vermeden' (emsal metninde) — çakışma — tam okuma sonu ('önce' / karşılıksız — 'qabl' karşılığı); "
 "'le-uqatti'anne eydiyekum ve erculekum min xilâfin' 7:124 'Andolsun ellerinizi ve ayaklarınızı çaprazlama keseceğim' / 26:49 'ellerinizi ve ayaklarınızı çaprazlama keseceğim' (emsal metninde) — çakışma — tam okuma sonu ('Andolsun' / karşılıksız — 'le' karşılığı); "
 "'eydiyekum ve erculekum min xilâfin' 7:124 'ellerinizi ve ayaklarınızı çaprazlama' / 26:49 'ellerinizi ve ayaklarınızı çaprazlama' (emsal metninde) — çakışma değil (daraltılmış kalıp); 've erculekum min xilâfin' 7:124 've ayaklarınızı çaprazlama' / 26:49 've ayaklarınızı çaprazlama' (emsal metninde) — çakışma değil (daraltılmış kalıp); 've erculekum min xilâfin' 7:124 've ayaklarınızı çaprazlama' / 20:71 've ayaklarınızı çaprazlama' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "'rabbenâ' 7:126 'Rabbimiz' / 2:250 'Rabbimiz' (emsal metninde) — çakışma değil (daraltılmış kalıp; 'efriğ' 2:250 fiil satırı yok — kalıp ayrıştırıcı sınırı, ''aleynâ' öğesi); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:117 've evhaynâ' PERF — meal 'vahyettik'; 'elqi' IMPV — meal 'at'; 'telqafu' IMPF IND — meal 'yutuyor'; 'ye'fikûn' IMPF IND ('mâ' ile) — meal 'uydurduklarını'; 7:118 'fe-veqa'a' PERF — meal 'gerçekleşti'; 've batale' PERF — meal 'boşa çıktı'; 'kânû' PERF ('mâ' ile) — meal 'oldukları'; 'ya'melûn' IMPF IND — meal 'işlemekte'; 7:119 'fe-ğulibû' PERF — meal 'yenildiler'; 've'nqalebû' PERF — meal 'döndüler'; 7:120 've ulqiye' PERF — meal 'atıldı'; 7:121 'qâlû' PERF — meal 'Dediler'; 'âmennâ' PERF (2. kelime) — meal 'iman ettik'; 7:123 'qâle' PERF — meal 'dedi'; 'âmentum' PERF — meal 'iman ettiniz'; 'âzene' IMPF SUBJ ('en' ile) — meal 'vermeden'; 'mekertumûhu' PERF — meal 'kurduğunuz'; 'li-tuxricû' IMPF SUBJ ('li' ile) — meal 'çıkarmak'; 'ta'lemûn' IMPF IND ('sevfe' ile) — meal 'bileceksiniz'; 7:124 'le-uqatti'anne' IMPF IND ('le' ile) — meal 'keseceğim'; 'le-usallibennekum' IMPF IND ('le' ile) — meal 'asacağım'; 7:125 'qâlû' PERF — meal 'Dediler'; 7:126 'tenqimu' IMPF IND ('mâ' ile) — meal 'alıyorsun'; 'âmennâ' PERF (6. kelime; 'en' ile) — meal 'ettiğimiz'; 'câ'etnâ' PERF ('lemmâ' ile) — meal 'geldiğinde'; 'efriğ' IMPV — meal 'dök'; 've teveffenâ' IMPV — meal 'al'; kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'telqafu' IMPF 7:117'de şimdiki zaman ('-uyor') ile; 'ye'fikûn' IMPF 7:117'de sıfat-fiil ('-dukları') ile; 'kânû' PERF 7:118'de sıfat-fiil ('-dukları') ile; 'ya'melûn' IMPF 7:118'de isim-fiil ('-mekte') ile; 'âzene' IMPF 7:123'te zarf-fiil ('-meden') ile; 'mekertumûhu' PERF 7:123'te sıfat-fiil ('-duğunuz') ile; 'li-tuxricû' IMPF 7:123'te isim-fiil ('-mak') ile; 'ta'lemûn' IMPF 7:123'te gelecek zaman ('-eceksiniz') ile; 'le-uqatti'anne', 'le-usallibennekum' IMPF 7:124'te gelecek zaman ('-eceğim', '-acağım') ile; 'tenqimu' IMPF 7:126'da şimdiki zaman ('-ıyorsun') ile; 'âmennâ' PERF 7:126'da sıfat-fiil ('-tiğimiz') ile; 'câ'etnâ' PERF 7:126'da zarf-fiil ('-diğinde') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'en' (SUB: '-me' / '-mak' / '-meden' / '-tiğimiz' / karşılıksız) — çakışma değil (masdar edatı); 'fe' (REM: 'fakat' / 'Böylece' / karşılıksız) — çakışma değil (istidrâk, sonuç ve anlatı 'fe'si); 'le' (EMPH: 'andolsun' / 'elbette' / karşılıksız) — çakışma değil (yemin ve haber lâmı); 'lemmâ' (T: '-ınca' / '-diğinde') — çakışma değil (zaman zarf-fiili); 'illâ' (RES / EXP: 'başkasını' / 'ancak') — çakışma değil (hasr ve istisna); 'summe' (CONJ: 'Sonra' / 'sonra') — çakışma değil (harf büyüklüğü); ''alâ' ('hakkında' / yönelme eki / karşılıksız) — çakışma değil (fiil yönetimi); 'fî' (yönelme eki / bulunma eki) — çakışma değil (yön ve yer); 'hu' (iyelik eki / karşılıksız / 'ona') — çakışma değil (tamlama, fiil yönetimi, göndergeli zamir); 'hâ' ('onlara' / 'onu' / 'oradan' / iyelik eki) — çakışma değil (fiil yönetimi, tamlama); 'hî' ('onun' / 'ona') — çakışma değil (tamlama ve fiil yönetimi); 'ke' ('sana' / iyelik eki) — çakışma değil (fiil yönetimi ve tamlama); 'kum' ('size' / 'sizi' / 'siz' / 'hepinizi' / iyelik eki) — çakışma değil (fiil yönetimi, nesne, 'inne' ismi, tamlama); 'min' (ayrılma eki / karşılıksız) — çakışma değil (ayrılma ve 'min xilâf' kalıbı); 'nâ' ('bize' / 'biz' / 'bizden' / iyelik eki) — çakışma değil (fiil yönetimi, 'inne' ismi, tamlama)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 117 126 31'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:117-126 tarayıcı vermedi (cipa_tarama7_adaylari.json) — anlatı ve söz, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:117-126 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök أمن 7:121 ('âmennâ'), 7:123 ('âmentum') ve 7:126 ('âmennâ') ile bölüm içi; kök ربب 7:121 ('bi-rabbi'), 7:122 ('rabbi'), 7:125 ('rabbinâ') ve 7:126 ('rabbinâ', 'rabbenâ') ile bölüm içi; kök علم 7:121 ('l-'âlemîn') ve 7:123 ('ta'lemûn') ile bölüm içi; kök قلب 7:119 ('ve'nqalebû') ve 7:125 ('munqalibûn') ile bölüm içi; kök قول 7:121 ('qâlû'), 7:123 ('qâle') ve 7:125 ('qâlû') ile bölüm içi; kök لقي 7:117 ('elqi') ve 7:120 ('ve ulqiye') ile bölüm içi; bölümün önceki bloklarıyla ortak kökler: أيي (7:103, 7:106 / 7:126), جيأ (7:105, 7:106, 7:113, 7:116 / 7:126), حقق (7:105 / 7:118), خرج (7:110 / 7:123), ربب (7:104, 7:105 / 7:121, 7:122, 7:125, 7:126), سحر (7:109, 7:112, 7:113, 7:116 / 7:120), عصو (7:107 / 7:117), علم (7:104, 7:109, 7:112 / 7:121, 7:123), غلب (7:113 / 7:119), قول (7:104, 7:105, 7:106, 7:109, 7:111, 7:113, 7:114, 7:115, 7:116 / 7:121, 7:123, 7:125), كون (7:103, 7:106, 7:113, 7:115 / 7:118), لقي (7:107, 7:115, 7:116 / 7:117, 7:120), مدن (7:111 / 7:123), يدي (7:108 / 7:124); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 11-3 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 29, 30 ve 31; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b31/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 117 126 31'; lem_bozuk.py 31 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 117 126 → AYN_SONUC; sunum/bolum4_kurallar.py 117 126 31 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 117 126 31 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 47)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 31 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('evhâ', 'ilâ', 'mûsâ', 'izâ', 'telqafu' (morph LEM ham biçim), 'mâ', 'ufike' (morph LEM ham biçim), 'kâne', ''amile', 'inqalebe', 'sâğir', 'elqâ', 'sâhir', 'sâcid', 'qâle', 'âmene', 'rabb', ''âlem', 'hârûn', 'qabl', 'en', 'ezine', 'qatta'a', 'yed', 'ricl', 'min', 'xilâf', 'inne', 'munqalib', 'efriğ' (morph LEM ham biçim), ''alâ', 'sabr'); joker '_' lemmasız zamir öğesinde ('hiye') ve önek lemmalı zamir öğesinde ('bihî', 'lekum' — önek ب / ل, dizi öğesi boş); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (117, 126): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_117_126.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b28k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '117', '126'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '117', '126', '31'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '117', '126', '31'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '117', '126', '31', '--tazelik-yok')}
    for _n in range(7, 47): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '117', '126', '31')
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
