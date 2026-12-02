# sûre 7 blok 51 (7:189-193) ARIZA oluşturucu — bölüm 19-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b51/olcum.txt'
os.environ['SAY2'] = '/home/claude/b51/say2.txt'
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
 ('7:189', "'kâne min şâkir'", 2, 'say 7:189 27-29', "harekesiz 'le-nekûnenne mine'ş-şâkirîn' (27-29. kelime)", ('dizi 7 189 27 29', 'kâne min şâkir', '27-29', 'biçim farkı (dizi 7 189 27 29): 7:144 fiil çekimi, önek; öneksiz eş koşusu (dizi 7 189 27 29): 7:144 → önek kesilmiş sûre içi 1')),
 ('7:192', "'nasr lâ nefs nasara'", 2, 'say 7:192 4-7', "harekesiz 'nasran ve lâ enfusehum yansurûn' (4-7. kelime)", ('dizi 7 192 4 7', 'nasr lâ nefs nasara', '4-7', 'biçim farkı (dizi 7 192 4 7): basılmamış eş zamir eki')),
 ('7:193', "'de'â ilâ hudâ lâ'", 2, 'say 7:193 2-5', "harekesiz 'ted'ûhum ile'l-hudâ lâ' (2-5. kelime)", ('dizi 7 193 2 5', "de'â ilâ hudâ lâ", '2-5', 'biçim farkı (dizi 7 193 2 5): basılmamış eş yazım eş')),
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

VF_YAZI = {189: {7: "'ve ce'ale'", 12: "'fe-lemmâ'", 17: "'fe-merret'", 19: "'fe-lemmâ'"}, 190: {1: "'fe-lemmâ'", 9: "'fe-te'âle'"}, 191: {6: "'ve hum'"}, 192: {1: "'ve lâ'", 5: "'ve lâ'"}, 193: {1: "'ve in'"}}
sys.path.insert(0, '/home/claude/b51/yap')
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
open('/home/claude/b51/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '51')
BLOKLAR = [str(i) for i in range(1, 52)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '51', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b51/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '189', '193', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b51/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b51/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '189', '193', '51').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_189_193.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:189', '7:190', '7:191', '7:192', '7:193'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_189_193.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(189, 194))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:189 'lemmâ' ('fe-lemmâ' 12. kelime — morph T, zaman); 7:189 'lemmâ' ('fe-lemmâ' 19. kelime — morph T, zaman); 7:190 'lemmâ' ('fe-lemmâ' 1. kelime — morph T, zaman); 7:189 kök نفس ('nefsin' 5. kelime — can): tetik listesinde yok; 7:192 kök نفس ('enfusehum' 6. kelime — kendi): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '189', '193', '51')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b51/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 52)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(189, 194))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b51/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b51/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 188, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 7 bölüm 18 kapanışı (bekleyen_ariza_7_b50.txt) araçları — yeni sunum/bolum54_kurallar.py (kural 1-5), sunum/geriye_donuk.py bolum54 satırı, sunum/mutasyon_sina.py b54 sınamaları — kapanış commit'inde; mutasyon sınaması 567 / 567; "
 "basilan satır sayısı (blok anı): 705",
 "geriye dönük koşu (sûre 7 bölüm 18 kapanışı, komut 'python3 sunum/geriye_donuk.py b50k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 189 193 51'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:189 'şâkir' (29. kelime; esma_el alıntısı 'mine'ş-şâkirîn') — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (şükredenler); kayıt yamalar/esma_el_7_189_193.txt; 7:189 ve 7:190 lafız (22. ve 10. kelime); 7:189 Rab (23. kelime; 'rabbehumâ'); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 189 193 51'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:189 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(189, 194)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 189 193 51'): KALAN_P",
 "ölçüm aktör: 7:189-193 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:189 şart — COND 1 'in' (24.), EMPH 3 'le' (24.), 'le' (27.), 'nne' (27.); 7:190 haber — kip yok; 7:191 soru — INTG 1 'e' (1.), NEG 1 'lâ' (3.); 7:192 haber — NEG 2 'lâ' (1.), 'lâ' (5.); 7:193 şart — COND 1 'in' (1.), NEG 1 'lâ' (5.)",
 "morph REM ('fe' 7:189 12. ve 19., 'fe' 7:190 9., 've' 7:193 1.), CONJ ('ve' 7:189 7., 'fe' 7:189 17., 'fe' 7:190 1., 've' 7:192 1. ve 5., 'em' 7:193 10.), REL ('llezî' 7:189 2., 'mâ' 7:190 7. ve 11., 'mâ' 7:191 2.), T ('lemmâ' 7:189 12. ve 19., 7:190 1.), PRP ('li' 7:189 10.), CIRC ('ve' 7:191 6.), EQ ('e' 7:193 9.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:189 ★ (kaynak n, z=1,76); 7:191 ★ (kaynak pas, z=1,57); 7:193 ★★★ (kaynak hapaks, z=3,28); 7:190 ve 7:192 yıldız yok",
 "fâsıla: 7:188 ن → 7:189 ن (" + _F[0] + ") → 7:190 ن (" + _F[1] + ") → 7:191 ن (" + _F[2] + ") → 7:192 ن (" + _F[3] + ") → 7:193 ن (" + _F[4] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:189 4:1 (emsal olarak basıldı), okunmuş 1 ayet; 7:190 27:63 (basılmış); 7:191 16:20, 25:3 (emsal olarak basıldı); 7:192 okunmuş 1 ayet, okunmamış 1 ayet; 7:193 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:189 'kâne min şâkir' süzgeç GEÇMEZ; 7:192 'nasr lâ nefs nasara' süzgeç GEÇER; 7:193 'de'â ilâ hudâ lâ' süzgeç GEÇER; 7:190 ve 7:191 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:189 3MS ('xalaqakum', 've ce'ale' — gönderge 'huve' 1. kelime; 'li-yeskune', 'teğaşşâhâ' — tartışmalı, cins uyumsuz, gönderge 'nefsin' 5. kelime; zamir 'huve' — tartışmalı, gönderge 'llâhe' 22. kelime; ek 'bihî' — gönderge 'hamlen' 15. kelime), muhatap 2MP eki ('xalaqakum'), 3FS eki ('minhâ', 'zevcehâ', 'ileyhâ' — gönderge 'nefsin' 5. kelime; 'teğaşşâhâ' — gönderge 'zevcehâ' 9. kelime), 3FS ('hamelet', 'fe-merret', 'esqalet' — tartışmalı, cins uyumsuz, gönderge 'zevcehâ' 9. kelime), 3MD ('de'ave' — tartışmalı, cins uyumsuz; ek 'rabbehumâ'), muhatap 2MS ('âteytenâ'), konuşan 1P ('le-nekûnenne'; ek 'âteytenâ'); "
 "7:190 3MS ('âtâhumâ' — tartışmalı, morph 1S etiketi, gönderge 7:189 22. kelime; 'fe-te'âle' — fiil uyumu, fail 10. kelime; zamir 'lehû'), 3D eki ('âtâhumâ' — gönderge 7:189 21. kelime), 3MS ('ce'alâ' — tartışmalı, morph 3MS etiketi, anlamca ikil), 3MP ('yuşrikûn' — tartışmalı, sayı uyumsuz); 7:191 3MP ('e-yuşrikûne' — tartışmalı; 'yuxlaqûn' — tartışmalı, sayı uyumsuz, gönderge 'mâ' 2. kelime; zamir 've hum'), 3MS ('yaxluqu' — gönderge 'mâ' 2. kelime); 7:192 3MP ('yestetî'ûne', 'yansurûn' — tartışmalı, gönderge 7:191 2. kelime; zamir 'lehum'; ek 'enfusehum'); 7:193 muhatap 2MP ('ted'ûhum', 'e-de'avtumûhum'; ekler 'yettebi'ûkum', ''aleykum'; zamir 'entum'), 3MP ('yettebi'ûkum' — tartışmalı, gönderge 7:191 2. kelime; ekler 'ted'ûhum', 'e-de'avtumûhum')",
 "7:189-193 gönderge zinciri: 7:189 3MS göndergesi 'huve' ve 'nefsin', 3FS göndergesi 'nefsin' ve 'zevcehâ', 3MD ve 3D göndergesi 'nefsin' ve 'zevcehâ' (tartışmalı; cins uyumsuz), 3MS zamir göndergesi 'llâhe' ve 'hamlen'; 7:190 3MS göndergesi 7:189 22. kelime, 3D göndergesi 7:189 21. kelime; 7:191 3MS / 3MP göndergesi 'mâ'; 7:192-193 3MP göndergesi 7:191 2. kelime (okuma)",
 "edilgen: 7:191 'yuxlaqûn' (7. kelime; ölçüm EDİLGEN 1/3 fiil); 7:189, 7:190, 7:192 ve 7:193 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:189 söz biçimli içerik 24-29. kelime (dua fiili ardından, söz fiili yok); 7:190-193 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 189 193 51' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:189 've ce'ale' (7.) CONJ, 'fe-lemmâ' (12.) REM, 'fe-merret' (17.) CONJ, 'fe-lemmâ' (19.) REM; 7:190 'fe-lemmâ' (1.) CONJ, 'fe-te'âle' (9.) REM; 7:191 've hum' (6.) CIRC; 7:192 've lâ' (1.) ve 've lâ' (5.) CONJ; 7:193 've in' (1.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:189 ◈B خلق ('xalaqakum' 3. kelime — B2); 7:189 ◈B زوج ('zevcehâ' 9. kelime — B2; eş anlamında); 7:189 ◈B حمل ('hamelet' 14. kelime, 'hamlen' 15. kelime — B2); 7:191 ◈B خلق ('yaxluqu' 4. kelime, 'yuxlaqûn' 7. kelime — B2)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 189 193 51'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:189 (4:1), 7:190 (yok), 7:191 (16:20, 25:3), 7:192 (yok), 7:193 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:189 حمل ×2; 7:190 أتي ×2, شرك ×2; 7:191 خلق ×2; 7:192 نصر ×2; 7:193 دعو ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:189 bölüm açılışı, muhatap 2MP, şart → cevap (ayet içi; 'in' 24. kelime), muhatap geçişi 2MP → 2MS, şahıs geçişi 1 → 3, edim geçişi emir, şart → şart; 7:190 şahıs geçişi yok, edim geçişi şart → haber; 7:191 şahıs geçişi yok, edim geçişi haber → soru; 7:192 şahıs geçişi yok, edim geçişi soru → haber; 7:193 muhatap 2MP, şart → cevap (ayet içi; 'in' 1. kelime), şahıs geçişi 3 → 2, edim geçişi haber → şart; ölçüm iltifât 7:189-193 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:191 've hum yuxlaqûn' — hâl cümlesi (morph CIRC + PRON + V); 7:193 'e-de'avtumûhum em entum sâmitûn' — eşitleme sorusu (morph EQ + V + CONJ + PRON + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:189 2-6. kelime — 4:1 ile harekesiz eş (sayım: 'say 7:189 2-6'); 7:191 5-7. kelime — 16:20 ve 25:3 ile harekesiz eş (sayım: 'say 7:191 5-7'); "
 "7:189 kök حمل, 7:190 kök أتي ve شرك, 7:191 kök خلق, 7:192 kök نصر, 7:193 kök دعو ikilemesi; geniş eşli sayımlar: GENIS",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 51'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'llezî xalaqakum min nefsin vâhidetin' 7:189 'sizi bir candan yaratan' / 4:1 'sizi bir candan yaratan' (emsal metninde) — çakışma değil (bayt eşit); "
 "'şey'en' 7:191 'şey' / 16:20 'şey' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'şey'en ve hum yuxlaqûn' mealde iki cümleye bölünür; bayt eşit); "
 "'şey'en' 7:191 'şey' / 25:3 'şey' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'şey'en ve hum yuxlaqûn' mealde iki cümleye bölünür; bayt eşit); "
 "'ve hum yuxlaqûn' 7:191 'Oysa kendileri yaratılıyorlar' / 16:20 'onların kendileri yaratılmıştır' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; emsalde edilgen '-mıştır', bizde '-ıyorlar'); "
 "'ve hum yuxlaqûn' 7:191 'Oysa kendileri yaratılıyorlar' / 25:3 'kendileri yaratılan' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; emsalde sıfat-fiil — emsaller arası: 16:20 'onların kendileri yaratılmıştır' / 25:3 'kendileri yaratılan'); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:189 'xalaqakum' PERF — meal 'yaratan'; 've ce'ale' PERF — meal 'var eden'; 'li-yeskune' IMPF SUBJ — meal 'yatışsın'; 'teğaşşâhâ' IMPF IND — meal 'bürüyünce'; 'hamelet' PERF — meal 'yüklendi'; 'fe-merret' PERF — meal 'dolaştı'; 'esqalet' PERF — meal 'Ağırlaşınca'; 'de'ave' PERF — meal 'dua ettiler'; 'âteytenâ' PERF — meal 'verirsen'; 'le-nekûnenne' IMPF IND — meal 'olacağız'; "
 "7:190 'âtâhumâ' IMPF IND (2. kelime) — meal 'verince'; 'ce'alâ' PERF — meal 'kıldılar'; 'âtâhumâ' IMPF IND (8. kelime) — meal 'verdiği'; 'fe-te'âle' PERF — meal 'yücedir'; 'yuşrikûn' IMPF IND — meal 'koştuklarından'; 7:191 'e-yuşrikûne' IMPF IND — meal 'koşuyorlar'; 'yaxluqu' IMPF IND — meal 'yaratmayanları'; 'yuxlaqûn' IMPF IND edilgen — meal 'yaratılıyorlar'; 7:192 'yestetî'ûne' IMPF IND — meal 'yetiremezler'; 'yansurûn' IMPF IND — meal 'etmezler'; 7:193 'ted'ûhum' IMPF JUS — meal 'çağırsanız'; 'yettebi'ûkum' IMPF JUS — meal 'uymazlar'; 'e-de'avtumûhum' PERF — meal 'çağırmanız'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'xalaqakum', 've ce'ale' PERF 7:189'da sıfat-fiil ('-an', '-en') ile; 'teğaşşâhâ' IMPF 7:189'da zarf-fiil ('-ünce') ile; 'esqalet' PERF 7:189'da zarf-fiil ('-ınca') ile; 'âteytenâ' PERF 7:189'da şart ('-irsen') ile; 'le-nekûnenne' IMPF 7:189'da gelecek zaman ('-acağız') ile; 'âtâhumâ' IMPF 7:190'da zarf-fiil ('-ince') ve sıfat-fiil ('-diği') ile; 'fe-te'âle' PERF 7:190'da '-dir' ile; 'yuşrikûn' IMPF 7:190'da sıfat-fiil ('-tukları') ile; "
 "'e-yuşrikûne' IMPF 7:191'de şimdiki zaman ('-uyorlar') ile; 'yaxluqu' IMPF 7:191'de sıfat-fiil ('-an') ile; 'yuxlaqûn' IMPF 7:191'de şimdiki zaman ('-ıyorlar') ile; 'yestetî'ûne' IMPF 7:192'de geniş zaman ('-mez') ile; 'yansurûn' IMPF 7:192'de geniş zaman ('-mez') ile; 'ted'ûhum' IMPF JUS 7:193'te şart ('-sanız') ile; 'yettebi'ûkum' IMPF JUS 7:193'te geniş zaman ('-maz') ile; 'e-de'avtumûhum' PERF 7:193'te isim-fiil ('-manız') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): bölüm açılışı — eş edatlar bu blokta",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 189 193 51'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:189 tarayıcı adayı (kökler خلق, زوج; işaretler A_şart, B_ta’lîl, F_ölçü) — çıpa değil (yaratılış anlatısı, doğa iddiası yok); 7:190-193 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:189 ayet içi karşıt çift 'xafîfen' / 'esqalet' (16. / 20. kelime; okuma); 7:191 ayet içi karşıt çift 'yaxluqu' / 'yuxlaqûn' (4. / 7. kelime; okuma); 7:193 ayet içi karşıt çift 'e-de'avtumûhum' / 'sâmitûn' (9. / 12. kelime; okuma); ◇ eşlemesi 7:189 ('xafîfen' / 'esqalet'), 7:191 ('yaxluqu' / 'yuxlaqûn'), 7:193 ('e-de'avtumûhum' / 'sâmitûn'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök أتي 7:189 ('âteytenâ') ve 7:190 ('âtâhumâ', 'âtâhumâ') ile blok içi; kök خلق 7:189 ('xalaqakum') ve 7:191 ('yaxluqu', 'yuxlaqûn') ile blok içi; kök شرك 7:190 ('şurakâ'e', 'yuşrikûn') ve 7:191 ('e-yuşrikûne') ile blok içi; kök جعل 7:189 ('ve ce'ale') ve 7:190 ('ce'alâ') ile blok içi; kök دعو 7:189 ('de'ave') ve 7:193 ('ted'ûhum', 'e-de'avtumûhum') ile blok içi; kök نفس 7:189 ('nefsin') ve 7:192 ('enfusehum') ile blok içi; kök صلح 7:189 ('sâlihan') ve 7:190 ('sâlihan') ile blok içi; kök أله 7:189 ('llâhe') ve 7:190 ('llâhu') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 19-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 51 ve 52; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b51/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 189 193 51'; lem_bozuk.py 51 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 189 193 → AYN_SONUC; sunum/bolum4_kurallar.py 189 193 51 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 189 193 51 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 55)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 51 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('ellezî', 'xalaqa', 'min', 'nefs', 'vâhide', 'şey'', 'kâne', 'şâkir', 'nasr', 'lâ', 'nasara', 'de'â', 'ilâ', 'hudâ'); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (189, 193): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_189_193.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46', '47', '48', '49', '50', '51'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b50k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '189', '193'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '189', '193', '51'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '189', '193', '51'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '189', '193', '51', '--tazelik-yok')}
    for _n in range(7, 55): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '189', '193', '51')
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
