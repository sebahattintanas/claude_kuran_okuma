# sûre 7 blok 42 (7:159-162) ARIZA oluşturucu — bölüm 15-2
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b42/olcum.txt'
os.environ['SAY2'] = '/home/claude/b42/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Ümmî elçi; on iki oymak'"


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
 ('7:159', "'umme hedâ haqq _ 'adele'", 2, 'say 7:159 4-8', "harekesiz 'ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn' (4-8. kelime)", ('dizi 7 159 4 8', "umme hedâ haqq _ 'adele", '4-8', 'biçim farkı (dizi 7 159 4 8): basılmamış eş yazım eş')),
 ('7:160', "'evhâ ilâ mûsâ'", 2, 'say 7:160 6-8', "harekesiz 've evhaynâ ilâ mûsâ' (6-8. kelime)", ('dizi 7 160 6 8', 'evhâ ilâ mûsâ', '6-8', 'biçim farkı (dizi 7 160 6 8): 7:117 yazım eş')),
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

VF_YAZI = {159: {1: "'ve min'", 6: "'bi'l-haqqi'", 7: "'ve bihî'"}, 160: {1: "'ve qatta'nâhumu'", 6: "'ve evhaynâ'", 14: "'bi-'asâke'", 16: "'fe'nbeceset'", 26: "'ve zallelnâ'", 29: "'ve enzelnâ'", 32: "'ve's-selvâ'", 38: "'ve mâ'", 40: "'ve lâkin'"}, 161: {1: "'ve iz'", 3: "'lehumu'", 7: "'ve kulû'", 11: "'ve qûlû'", 13: "'ve'dxulu'", 17: "'lekum'", 19: "'se-nezîdu'"}, 162: {1: "'fe-beddele'", 9: "'lehum'", 10: "'fe-erselnâ'", 15: "'bimâ'"}}
sys.path.insert(0, '/home/claude/b42/yap')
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
open('/home/claude/b42/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '42')
BLOKLAR = [str(i) for i in range(1, 43)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '42', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b42/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '159', '162', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b42/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b42/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '159', '162', '42').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_159_162.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:159', '7:160', '7:161', '7:162'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_159_162.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka - ({'4:154'} if a_ == 162 else set()), key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(159, 163))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:160 kök قطع ('ve qatta'nâhumu' 1. kelime — ayır-): tetik listesinde yok; 7:160 'iz' (9. kelime — morph T, zaman); 7:160 kök نفس ('enfusehum' 42. kelime — kendi): tetik listesinde yok; 7:161 've iz' (1. kelime — morph T, zaman)"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '159', '162', '42')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b42/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 43)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(159, 163))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b42/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b42/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK2 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[1]).group(0)))
_MB = _MB.replace('" + _AK3 + "', _esc2(re.search(r'aktör: adsız `karye` 6\. sırada', _OL[2]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 158, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta sunum/bolum8_kurallar.py kural 5 yazım eşdeğeri ayrı lemmalar listesine 'menn' (مَنّ) / 'men' (مَن) eklendi — iskelet eş, lemma ayrı; bölüm 15 kapanışı (bölüm denetimi ve sunum/bolum51_kurallar.py) ayrı commit'te, bu bloktan sonra; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 652",
 "geriye dönük koşu (sûre 7 bölüm 14 kapanışı, komut 'python3 sunum/geriye_donuk.py b40k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 159 162 42'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:159-162 esmâ yok (yamalar/esma_el_7_159_162.txt — kayıt yok); 7:159-162 lafız yok; 7:159-162 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 159 162 42'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(159, 163)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 159 162 42'): KALAN_P",
 "ölçüm aktör: 7:159 adlı Mûsâ (3. kelime, mecrur); 7:160 adlı Mûsâ (8. kelime, mecrur); 7:161 adsız karye (6. kelime); 7:162 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:159 haber — kip yok; 7:160 emir — CERT 1 'qad' (21.), IMPV 2 'drib' (13.), 'kulû' (33.), NEG 1 'mâ' (38.); 7:161 emir — FUT 1 'se-nezîdu' (19.), IMPV 4 'skunû' (4.), 've kulû' (7.), 've qûlû' (11.), 've'dxulu' (13.), biçim DIKKAT; 7:162 haber — kip yok",
 "morph REL ('mâ' 7:160 36., 'llezîne' 7:162 2., 'llezî' 7:162 7., 'bimâ' 7:162 15.), DEM ('hâzihi' 7:161 5.), SUB ('en' 7:160 12.), AMD ('lâkin' 7:160 40.), LOC ('haysu' 7:161 9.), T ('iz' 7:160 9., 've iz' 7:161 1.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:160 ★★★ (kaynak hapaks, z=3,28); 7:159, 7:161 ve 7:162 yıldız yok",
 "fâsıla: 7:158 ن → 7:159 ن (" + _F[0] + ") → 7:160 ن (" + _F[1] + ") → 7:161 ن (" + _F[2] + ") → 7:162 ن (" + _F[3] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:159 xref yok; 7:160 2:57 (emsal olarak basıldı), 2:60 (basılmış), 2:172 (emsal olarak basıldı), 20:81 (emsal olarak basıldı); 7:161 2:58 (emsal olarak basıldı), 4:154 (emsal olarak basıldı), 7:19 (basılmış); 7:162 2:59 (emsal olarak basıldı), 29:34 (emsal olarak basıldı)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:159 'umme hedâ haqq _ 'adele' süzgeç GEÇER; 7:160 'evhâ ilâ mûsâ' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:159 adlı 'mûsâ' (3.); 3MP ('yehdûne', 'ya'dilûn' — tartışmalı, cins ve sayı uyumsuz; gönderge 'ummetun' 4. kelime), 3MS eki ('ve bihî' — gönderge 'l-haqqi' 6. kelime); 7:160 adlı 'mûsâ' (8.); konuşan 1P ('ve qatta'nâhumu', 've evhaynâ', 've zallelnâ', 've enzelnâ', 'razaqnâkum'; ek 'zalemûnâ'), 3MP ('zalemûnâ', 'kânû', 'yazlimûn' — gönderge 7:159 2. kelime; ekler 've qatta'nâhumu', ''aleyhimu', 'enfusehum'; ek 'meşrabehum' — gönderge 'unâsin' 24. kelime), 3MS ('stesqâhu' — fiil uyumu, fail 11. kelime; ''alime' — fiil uyumu, fail 23. kelime; ekler 'stesqâhu', 'qavmuhû' — gönderge 'mûsâ' 8. kelime; ek 'minhu' — gönderge 'l-hacere' 15. kelime), 3FS ('fe'nbeceset' — gönderge ''aynen' 20. kelime), muhatap 2MS ('drib'; ek ''asâke'), muhatap 2MP ('kulû'; ek 'razaqnâkum'); "
 "7:161 adsız 'l-qaryete' (6.); edilgen 'qîle' (nâib fâil ardındaki söz), 3MP eki ('lehumu' — gönderge 7:159 2. kelime), söz içi muhatap 2MP ('skunû', 've kulû', 'şi'tum', 've qûlû', 've'dxulu'; ekler 'lekum', 'xatî'âtikum'), söz içi 3FS eki ('minhâ' — gönderge 'l-qaryete' 6. kelime), söz içi konuşan 1P ('nağfir', 'se-nezîdu'); 7:162 3MS ('fe-beddele' — tartışmalı, sayı uyumsuz, ileri; gönderge 'llezîne' 2. kelime), 3MP ('zalemû', 'kânû', 'yazlimûn' — gönderge 'llezîne' 2. kelime; ekler 'minhum', 'lehum' — gönderge 7:159 2. kelime; ek ''aleyhim' — tartışmalı; gönderge 'llezîne' 2. kelime), edilgen 'qîle' (nâib fâil 'llezî' 7. kelime), konuşan 1P ('fe-erselnâ')",
 "7:159-162 gönderge zinciri: 7:159 3MP göndergesi 'ummetun'; 7:160 3MP göndergesi 7:159 'qavmi' (2. kelime), 3MS göndergesi 'mûsâ' ve 'l-hacere'; 7:161 3MP göndergesi 7:159 2. kelime, 3FS göndergesi 'l-qaryete'; 7:162 3MP göndergesi 'llezîne' ve 7:159 2. kelime (okuma)",
 "edilgen: 7:161 'qîle' (2. kelime; ölçüm EDİLGEN 1/8 fiil); 7:162 'qîle' (8. kelime; ölçüm EDİLGEN 1/6 fiil); 7:159 ve 7:160 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:159 söz yok; 7:160 söz yok ('drib' vahiy içeriği; 'kulû' takdirli buyruk — anlatı kaydı); 7:161 söz içi 4-20. kelime ('qîle lehumu' ardından; ayet sonunda kapanır); 7:162 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 159 162 42' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:159 've min' (1.) REM, 've bihî' (7.) CONJ; 7:160 've qatta'nâhumu' (1.) REM, 've evhaynâ' (6.), 've zallelnâ' (26.), 've enzelnâ' (29.), 've's-selvâ' (32.) CONJ, 'fe'nbeceset' (16.) CAUS, 've mâ' (38.), 've lâkin' (40.) REM; 7:161 've iz' (1.), 've kulû' (7.), 've qûlû' (11.), 've'dxulu' (13.) CONJ; 7:162 'fe-beddele' (1.), 'fe-erselnâ' (10.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:160 ◈B أنس ('unâsin' 24. kelime — B1); 7:160 ◈B عين (''aynen' 20. kelime — B3); 7:162 ◈K سمو ('s-semâ'i' 14. kelime — K1)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 159 162 42'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 4 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:159 (yok), 7:160 (2:57, 20:81, 2:172), 7:161 (2:58, 4:154, 2:59, 29:34), 7:162 (2:59, 29:34); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:160 ثني ×2, ظلم ×2, عشر ×2; 7:161 قول ×2; 7:162 ظلم ×2, قول ×2; ayetler arası kalıp 'qîle lehum' (7:161, 7:162, lemma dizisi emsali 4:154) — sayım 'say 7:161 2-3' / 'say 7:162 8-9' ve lemma dizisi 'dizi 7 161 2 3' / 'dizi 7 162 8 9' (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:159 şahıs geçişi 2 → 3, edim geçişi emir, nida → haber; 7:160 muhatap 2MS (vahiy içeriği), cevap edatı kapsam dışı ('fe'nbeceset' 16. kelime — sebebiyye), muhatap geçişi 2MS → 2MP, şahıs sayısında toplam farkı (1P 11 · 3. şahıs 17 — kelime başına 6 / 13; ölçüm baskın 1), şahıs geçişi 3 → 1, edim geçişi haber → emir; 7:161 edilgen 'qîle', söz açılır, söz kapanır (ayet içi), şahıs geçişi 1 → 2, edim geçişi emir → emir; 7:162 bölüm kapanışı, edilgen 'qîle', şahıs geçişi 2 → 3, edim geçişi emir → haber; ölçüm iltifât 7:159-162 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:159 've min qavmi mûsâ ummetun' — öne alınmış haber ve nekre mübteda (morph REM + P + N + PN + N); 7:160 'snetey 'aşrete esbâten umemen' — sayı, temyiz ve bedel (morph N + N + N + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:160 31-43. kelime — 2:57 ile harekesiz eş (sayım: 'say 7:160 31-43'); 7:160 26-43. kelime — 2:57 ile lemma dizisi eşi (sayım: 'dizi 7 160 26 43'); 7:161 5-10. kelime — 2:58 ile lemma dizisi eşi (sayım: 'dizi 7 161 5 10'); 7:160 33-37. kelime — 2:57, 2:172 ve 20:81 ile harekesiz eş (sayım: 'say 7:160 33-37'); 7:160 38-43. kelime — 2:57 ile harekesiz eş (sayım: 'say 7:160 38-43'); 7:160 21-25. kelime — 2:60 ile harekesiz eş (sayım: 'say 7:160 21-25'); 7:161 13-15. kelime — 2:58 ile harekesiz eş (sayım: 'say 7:161 13-15'); 7:161 13-15. kelime — 4:154 ile lemma dizisi eşi (sayım: 'dizi 7 161 13 15'); 7:161 14-15. kelime — 4:154 ile harekesiz eş (sayım: 'say 7:161 14-15'); 7:161 5-6. kelime — 2:58 ve 29:34 ile harekesiz eş (sayım: 'say 7:161 5-6'); 7:161 2-3. kelime ve 7:162 8-9. kelime — 2:59 ile harekesiz eş (sayım: 'say 7:161 2-3'); "
 "7:161 11-12. kelime — 2:58 ile harekesiz eş (sayım: 'say 7:161 11-12'); 7:161 19-20. kelime — 2:58 ile harekesiz eş (sayım: 'say 7:161 19-20 --on'); 7:162 5-9. kelime — 2:59 ile harekesiz eş (sayım: 'say 7:162 5-9'); 7:162 12-16. kelime — 2:59 ve 29:34 ile harekesiz eş (sayım: 'say 7:162 12-16'); 7:160 kök ثني, ظلم ve عشر ikilemesi; 7:161 kök قول ikilemesi; 7:162 kök ظلم ve قول ikilemesi; geniş eşli sayımlar: 'say 7:160 33-37', 'say 7:159 4-8'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 42'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'kulû min tayyibâti mâ razaqnâkum' 7:160 'Size rızık olarak verdiğimiz temiz şeylerden yiyin' / 2:57 'Size rızık olarak verdiğimiz temiz şeylerden yiyin' (emsal metninde) — çakışma değil (bayt eşit); "
 "'kulû min tayyibâti mâ razaqnâkum' 7:160 'Size rızık olarak verdiğimiz temiz şeylerden yiyin' / 20:81 'Size rızık olarak verdiğimiz temiz şeylerden yiyin' (emsal metninde) — çakışma değil (bayt eşit); "
 "'kulû min tayyibâti mâ razaqnâkum' 7:160 'Size rızık olarak verdiğimiz temiz şeylerden yiyin' / 2:172 'size rızık olarak verdiklerimizin temizlerinden yiyin' (emsal metninde) — çakışma — tam okuma sonu (emsalde sıfat-fiil ve çoğul ekleri farklı — emsaller arası: 2:57 'Size rızık olarak verdiğimiz temiz şeylerden yiyin' / 2:172 'size rızık olarak verdiklerimizin temizlerinden yiyin'); "
 "'ve mâ zalemûnâ ve lâkin kânû enfusehum yazlimûn' 7:160 'Onlar bize zulmetmediler, ama kendilerine zulmediyorlardı' / 2:57 'Onlar bize zulmetmediler, ama kendilerine zulmediyorlardı' (emsal metninde) — çakışma değil (bayt eşit); "
 "'l-menne ve's-selvâ' 7:160 'kudret helvasıyla bıldırcın' / 2:57 'kudret helvasıyla bıldırcın' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'l-menne ve's-selvâ kulû min tayyibâti mâ razaqnâkum ve mâ zalemûnâ ve lâkin kânû enfusehum yazlimûn' mealde bitişik değil; 'say 7:160 26-32' korpusta 1, 'dizi 7 160 26 43' 2:57 ile eş — zamir farkı 'him' / 'kum'); "
 "'qîle lehumu' 7:161 'onlara şöyle denmişti' / 2:59 'kendilerine söylenen sözü başka bir sözle değiştirdiler' (emsal metninde) — çakışma — tam okuma sonu (emsalde edilgen fiil sıfat-fiil; alıntı fiil karşılığıyla uzar); "
 "'qîle lehumu' 7:161 'onlara şöyle denmişti' / 4:154 'dedik' — çakışma — tam okuma sonu (yalnız lemma dizisi eşi 'dizi 7 161 2 3' — harekesiz sayım emsali bulmuyor; emsalde etken 'qulnâ'); "
 "'qîle lehum' 7:162 'kendilerine denilen' / 2:59 'kendilerine söylenen sözü başka bir sözle değiştirdiler' (emsal metninde) — çakışma — tam okuma sonu (edilgen fiil karşılığı 'denilen' / 'söylenen'; alıntı fiil karşılığıyla uzar); "
 "'hâzihi'l-qaryete' 7:161 'Bu şehirde' / 2:58 'Bu kasabaya' (emsal metninde) — çakışma — tam okuma sonu ('qarye' karşılığı 'şehir' / 'kasaba'; bulunma / yönelme eki); "
 "'hâzihi'l-qaryete' 7:161 'Bu şehirde' / 29:34 'bu şehrin' (emsal metninde) — çakışma — tam okuma sonu (bulunma / tamlayan eki — emsaller arası: 2:58 'Bu kasabaya' / 29:34 'bu şehrin'); "
 "'ve qûlû hittatun' 7:161 'af deyin' / 2:58 'deyin' (emsal metninde) — çakışma — tam okuma sonu ('hitta' karşılığı: bizde 'af', emsalde tırnak içinde aktarılmış ad — alıntı fiil karşılığıyla sınırlı); "
 "'skunû hâzihi'l-qaryete ve kulû minhâ haysu şi'tum' 7:161 'Bu şehirde oturun, orada dilediğiniz yerden yiyin' / 2:58 'Bu kasabaya girin, orada dilediğiniz yerden bol bol yiyin' (emsal metninde) — çakışma — tam okuma sonu ('say 7:161 7-10' korpusta 1, 'dizi 7 161 5 10' 2:58 ile eş — emsalde fiil 'dxulû', 'fe' ve 'rağaden'); "
 "'ve'dxulu'l-bâbe succeden' 7:161 'kapıdan secde ederek girin' / 2:58 'kapıdan secde ederek girin' (emsal metninde) — çakışma değil (bayt eşit); "
 "'l-bâbe succeden' 7:161 'kapıdan secde ederek' / 4:154 'Kapıdan secde ederek girin' (emsal metninde) — çakışma — tam okuma sonu (emsalde söz aktarımı, 'girin' kalıbın dışında); "
 "'se-nezîdu'l-muhsinîn' 7:161 'iyilik edenlere daha fazlasını vereceğiz' / 2:58 'iyilik edenlere daha fazlasını vereceğiz' (emsal metninde) — çakışma değil (bayt eşit); "
 "'qavlen ğayra'llezî qîle lehum' 7:162 'kendilerine denilen sözü başka bir sözle' / 2:59 'kendilerine söylenen sözü başka bir sözle değiştirdiler' (emsal metninde) — çakışma — tam okuma sonu (edilgen fiil karşılığı 'denilen' / 'söylenen'; emsal alıntısı 'değiştirdiler' ile uzar); "
 "'riczen mine's-semâ'i' 7:162 'gökten bir bela' / 2:59 'gökten bir azap' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; 'ricz' karşılığı 'bela' / 'azap'); "
 "'riczen mine's-semâ'i' 7:162 'gökten bir bela' / 29:34 'gökten bir azap' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; 'ricz' karşılığı 'bela' / 'azap'); "
 "'bimâ kânû' 7:162 'olmaları sebebiyle' / 2:59 'yoldan çıkmaları sebebiyle' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; emsalde 'kânû' ardındaki fiil farklı); "
 "'bimâ kânû' 7:162 'olmaları sebebiyle' / 29:34 'yoldan çıkmaları sebebiyle' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; emsalde 'kânû' ardındaki fiil farklı); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:159 'yehdûne' IMPF IND — meal 'ileten'; 'ya'dilûn' IMPF IND — meal 'adaletle davranan'; 7:160 've qatta'nâhumu' PERF — meal 'ayırdık'; 've evhaynâ' PERF — meal 'vahyettik'; 'stesqâhu' PERF — meal 'istediğinde'; 'drib' IMPV — meal 'vur'; 'fe'nbeceset' PERF — meal 'fışkırdı'; ''alime' PERF — meal 'bildi'; 've zallelnâ' PERF — meal 'gölge yaptık'; 've enzelnâ' PERF — meal 'indirdik'; 'kulû' IMPV — meal 'yiyin'; 'razaqnâkum' PERF — meal 'verdiğimiz'; 'zalemûnâ' PERF — meal 'zulmetmediler'; 'kânû' PERF — meal 'zulmediyorlardı'; 'yazlimûn' IMPF IND — meal 'zulmediyorlardı'; "
 "7:161 'qîle' PERF edilgen — meal 'denmişti'; 'skunû' IMPV — meal 'oturun'; 've kulû' IMPV — meal 'yiyin'; 'şi'tum' PERF — meal 'dilediğiniz'; 've qûlû' IMPV — meal 'deyin'; 've'dxulu' IMPV — meal 'girin'; 'nağfir' IMPF JUS — meal 'bağışlayalım'; 'se-nezîdu' IMPF IND — meal 'vereceğiz'; 7:162 'fe-beddele' PERF — meal 'değiştirdiler'; 'zalemû' PERF — meal 'zulmedenler'; 'qîle' PERF edilgen — meal 'denilen'; 'fe-erselnâ' PERF — meal 'gönderdik'; 'kânû' PERF — meal 'olmaları'; 'yazlimûn' IMPF IND — meal 'zulmetmekte'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'yehdûne', 'ya'dilûn' IMPF 7:159'da sıfat-fiil ('-en', '-an') ile; 'yazlimûn' IMPF 7:160'ta şimdiki zamanın hikâyesi ('-iyorlardı') ile; 'stesqâhu' PERF 7:160'ta zarf-fiil ('-diğinde') ile; 'razaqnâkum' PERF 7:160'ta sıfat-fiil ('-diğimiz') ile; 'qîle' PERF 7:161'de '-mişti' ile; 'şi'tum' PERF 7:161'de sıfat-fiil ('-diğiniz') ile; 'nağfir' IMPF JUS 7:161'de istek ('-yalım') ile; 'se-nezîdu' IMPF 7:161'de gelecek zaman ('-eceğiz') ile; "
 "'zalemû', 'qîle' PERF 7:162'de sıfat-fiil ('-enler', '-en') ile; 'kânû' PERF 7:162'de isim-fiil ('-maları') ile; 'yazlimûn' IMPF 7:162'de '-mekte' ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ''alâ' ('üzerlerinde' / 'üzerlerine' / yönelme eki) — çakışma değil (yer bildirimi ve fiil yönetimi); 'bi' ('-la' / 'sebebiyle' / belirtme eki / yönelme eki) — çakışma değil (araç, sebep ve fiil yönetimi); 'ellezî' ('-anlar' / '-dukları' / '-en' / '-enler' / karşılıksız) — çakışma değil (sıfat-fiil, ünlü uyumu); 'fe' ('Artık' / 'O hâlde' / 'de' / karşılıksız) — çakışma değil (sonuç bağlacı ve anlatı geçişi); 'hu' ('ona' / 'ondan' / 'onunla' / iyelik eki / karşılıksız) — çakışma değil (fiil yönetimi, ayrılma, araç ve tamlama); 'hum' ('Onlardan' / 'Onları' / 'kendi' / 'kendilerine' / 'onlara' / 'üzerlerinde' / 'üzerlerine' / iyelik eki / karşılıksız) — çakışma değil (ayrılma, nesne, dönüşlü tümleç, fiil yönetimi ve tamlama); 'him' ('onlara' / 'üzerlerinde' / 'üzerlerine') — çakışma değil (fiil yönetimi ve yer bildirimi); 'hî' ('ona' / 'onunla' / iyelik eki) — çakışma değil (fiil yönetimi, araç ve tamlama); 'hû' ('o'nundur' / 'ona' / 'ondan' / 'onunla' / iyelik eki / karşılıksız) — çakışma değil (aidiyet, fiil yönetimi, ayrılma, araç ve tamlama); 'iz' ('-diğinde' / 'Hani') — çakışma değil (zaman zarfı ve anlatı açılışı); 'kum' ('Size' / iyelik eki / karşılıksız) — çakışma değil (fiil yönetimi, tamlama ve özne fiil ekinde); 'li' (karşılıksız / tamlayan eki / yönelme eki) — çakışma değil (fiil yönetimi ve aidiyet); 'min' ('orada' / ayrılma eki) — çakışma değil ('minhâ' açılımı ve ayrılma); 'mâ' ('-diğimiz' / '-maları') — çakışma değil (sıfat-fiil ve isim-fiil); 've' ('-la' / 've' / karşılıksız) — çakışma değil (atıf ve cümle başı)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 159 162 42'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:160 tarayıcı adayı (kökler ظلل, عين; işaret D_yeti, F_ölçü) — çıpa değil (anlatı, doğa iddiası yok); 7:159, 7:161 ve 7:162 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:159-162 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök ظلم 7:160 ('zalemûnâ', 'yazlimûn') ve 7:162 ('zalemû', 'yazlimûn') ile blok içi; kök قول 7:161 ('qîle', 've qûlû') ve 7:162 ('qavlen', 'qîle') ile blok içi; kök أكل 7:160 ('kulû') ve 7:161 ('ve kulû') ile blok içi; kök كون 7:160 ('kânû') ve 7:162 ('kânû') ile blok içi; kök قوم 7:159 ('qavmi') ve 7:160 ('qavmuhû') ile blok içi; kök أمم 7:159 ('ummetun') ve 7:160 ('umemen') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: أمم (7:157, 7:158 / 7:159, 7:160), أنس (7:158 / 7:160), رسل (7:157, 7:158 / 7:162), سمو (7:158 / 7:162), طيب (7:157 / 7:160), قول (7:158 / 7:161, 7:162), كون (7:157 / 7:160, 7:162), نزل (7:157 / 7:160), هدي (7:158 / 7:159); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 15-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 41 ve 42; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b42/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 159 162 42'; lem_bozuk.py 42 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 159 162 → AYN_SONUC; sunum/bolum4_kurallar.py 159 162 42 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 159 162 42 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 51)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 42 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('zallel' (morph LEM ham biçim), ''alâ', 'ğamâm', 'enzele', 'zâ', 'qarye', 'haysu', 'şâ'e', 'umme', 'hedâ', 'haqq', ''adele', 'evhâ', 'ilâ', 'mûsâ', 'menn', 'selvâ', 'ekele', 'min', 'tayyibe', 'mâ', 'razaqa', 'zaleme', 'lâkin', 'kâne', 'nefs', 'daxale', 'bâb', 'sâcid', 'qavl', 'ğayr', 'ellezî', 'qâle', 'ricz', 'semâ''); joker '_' önek lemmalı ya da lemmasız öğede ('ve bihî' 7. kelime — 'dizi 7 159 4 8'; 'lehum' 9. kelime — 'dizi 7 162 5 9', 'dizi 7 162 8 9'; 'lehumu' 3. kelime — 'dizi 7 161 2 3'; dizi aracı önek lemmasını öğe saymıyor); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (159, 162): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_159_162.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b40k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '159', '162'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '159', '162', '42'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '159', '162', '42'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '159', '162', '42', '--tazelik-yok')}
    for _n in range(7, 51): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '159', '162', '42')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50 = [_R['B%d' % _n].splitlines() for _n in range(6, 51)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
