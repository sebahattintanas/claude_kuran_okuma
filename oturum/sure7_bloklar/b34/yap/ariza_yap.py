# sûre 7 blok 34 (7:134-137) ARIZA oluşturucu — bölüm 12-3
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b34/olcum.txt'
os.environ['SAY2'] = '/home/claude/b34/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Firavun kavmi; belalar; denizde boğulma'"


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
 ('7:136', "'bi-enne kezzebe âye kâne 'an ğâfil'", 2, 'say 7:136 6-11', "harekesiz 'bi-ennehum kezzebû bi-âyâtinâ ve kânû 'anhâ ğâfilîn' (6-11. kelime)", ('dizi 7 136 6 11', "enne kezzebe âye kâne 'an ğâfil", '6-11', 'biçim farkı (dizi 7 136 6 11): basılmamış eş yazım eş')),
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

VF_YAZI = {134: {1: "'ve lemmâ'", 8: "'lenâ'", 10: "'bi-mâ'", 13: "'le-in'", 17: "'le-nu'minenne'", 18: "'leke'", 19: "'ve le-nursilenne'"}, 135: {1: "'fe-lemmâ'"}, 136: {1: "'fe'ntaqamnâ'", 3: "'fe-ağraqnâhum'", 6: "'bi-ennehum'", 8: "'bi-âyâtinâ'", 9: "'ve kânû'"}, 137: {1: "'ve evrasnâ'", 8: "'ve meğâribehâ'", 12: "'ve temmet'", 19: "'bi-mâ'", 21: "'ve dammarnâ'", 26: "'ve qavmuhû'", 27: "'ve mâ'"}}
sys.path.insert(0, '/home/claude/b34/yap')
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
open('/home/claude/b34/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '34')
BLOKLAR = [str(i) for i in range(1, 35)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '34', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b34/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '134', '137', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b34/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b34/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '134', '137', '34').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_134_137.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:134', '7:135', '7:136', '7:137'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_134_137.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(134, 138))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:134 'lemmâ' ('ve lemmâ' 1. kelime — morph T, zaman); 7:135 'lemmâ' ('fe-lemmâ' 1. kelime — morph T, zaman); 7:137 kök غرب ('ve meğâribehâ' 8. kelime — batı): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '134', '137', '34')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b34/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 35)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(134, 138))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b34/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b34/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol fail\+muhatap\) · adlı .*?rol mecrur\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK4 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol fail\)', _OL[3]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 133, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta sunum/edat_etiket.py EDLEM'e ''ind' (عند) eklendi — bölüm 15 denetimi kuralı 15 (es_edat tanınmayan edat başlığı 0): 7:134 12. kelime; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 601",
 "geriye dönük koşu (sûre 7 bölüm 11 kapanışı, komut 'python3 sunum/geriye_donuk.py b31k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 134 137 34'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:134-137 esmâ yok; 7:134-137 lafız yok; 7:134 Rab (9. kelime), 7:137 Rab (14. kelime); 7:135 ve 7:136 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 134 137 34'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(134, 138)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 134 137 34'): KALAN_P",
 "ölçüm aktör: 7:134 adlı Mûsâ (6. kelime, fail+muhatap) ve İsrâil (22. kelime, mecrur); 7:137 adlı İsrâil (18. kelime, mecrur) ve Firavun (25. kelime, fail); 7:135 ve 7:136 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:134 emir, nida, şart — COND 1 'le-in' (13.), EMPH 5 'le-in' (13.), 'le-nu'minenne' (17.), 've le-nursilenne' (19.), IMPV 1 'ud'u' (7.), VOC 1 'yâ mûsâ' (6.); 7:135 haber — kip yok; 7:136 haber — kip yok; 7:137 haber — kip yok",
 "morph T ('ve lemmâ' 7:134 1., 'fe-lemmâ' 7:135 1.), SUB ('bi-mâ' 7:134 10., 7:137 19.), LOC (''indeke' 7:134 12., 'ma'ake' 7:134 20.), SUR ('izâ' 7:135 9.), CAUS ('fe'ntaqamnâ' 7:136 1.), ACC ('bi-ennehum' 7:136 6.), REL ('llezîne' 7:137 3., 'lletî' 7:137 9., 'mâ' 7:137 22., 've mâ' 7:137 27.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:134 ★ (kaynak n, z=1,02; kafiye kırığı); 7:137 ★ (kaynak n, z=1,76); 7:135 ve 7:136 yıldız yok",
 "fâsıla: 7:133 ن → 7:134 ل (" + _F[0] + ") → 7:135 ن (" + _F[1] + ") → 7:136 ن (" + _F[2] + ") → 7:137 ن (" + _F[3] + ") — 7:134 ل sınıfı, KAFİYE KIRILMASI; 7:135-137 N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:134 2:68, 2:69, 2:70, 43:49 (emsal olarak basıldı), okunmuş 1 ayet; 7:135 xref yok; 7:136 7:64, 7:72, 21:77 (basılmış), okunmamış 1 ayet (sûre içi 1); 7:137 6:115 (basılmış), okunmuş 1 ayet",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:136 'bi-enne kezzebe âye kâne 'an ğâfil' süzgeç GEÇER; 7:134, 7:135 ve 7:137 nakarat3 kalıbı yok; sûre içi eşler — okunmamış 1 ayet (sûre içi 1)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:134 adlı 'mûsâ' (6.), 'isrâ'îl' (22.); 3MS ('veqa'a' — fiil uyumu, fail 4. kelime), 3MP ('qâlû' — gönderge 7:130 3. kelime; ek ''aleyhimu'), söz içi muhatap 2MS ('ud'u', 'keşefte'; ekler 'rabbeke', ''indeke', 'leke', 'ma'ake'), söz içi konuşan 1P ('le-nu'minenne', 've le-nursilenne'; ekler 'lenâ', ''annâ'), söz içi 3MS (''ahide' — gönderge 'rabbeke' 9. kelime); "
 "7:135 konuşan 1P ('keşefnâ'), 3MP ('yenkusûn' — gönderge 7:130 3. kelime; ek ''anhumu'; zamir 'hum' 7. ve 10. kelime), 3MS eki ('bâliğûhu' — gönderge 'ecelin' 6. kelime); "
 "7:136 konuşan 1P ('fe'ntaqamnâ', 'fe-ağraqnâhum'; ek 'bi-âyâtinâ'), 3MP ('kezzebû', 've kânû' — gönderge 7:130 3. kelime; ekler 'minhum', 'fe-ağraqnâhum', 'bi-ennehum'), 3FS eki (''anhâ' — gönderge 'bi-âyâtinâ' 8. kelime); "
 "7:137 adlı 'isrâ'île' (18.), 'fir'avnu' (25.); konuşan 1P ('ve evrasnâ', 'bâraknâ', 've dammarnâ'), 3MP ('kânû' — gönderge 'l-qavme' 2. kelime; 'yustad'afûne' — edilgen; 'saberû' — gönderge 'benî' 17. kelime; 'ya'rişûn' — gönderge 've qavmuhû' 26. kelime), 3FS ('ve temmet' — fiil uyumu, fail 13. kelime; ekler 've meğâribehâ', 'fîhâ'), muhatap 2MS eki ('rabbike'), 3MS ('kâne', 'yasna'u' — fiil uyumu, fail 25. kelime; ek 've qavmuhû')",
 "7:134-137 gönderge zinciri: 7:134, 7:135 ve 7:136 3MP göndergesi 7:130 'âle'; 7:137 'kânû' ve 'yustad'afûne' göndergesi 'l-qavme', 'ya'rişûn' göndergesi 've qavmuhû' (okuma)",
 "edilgen: 7:137 'yustad'afûne' (5. kelime; X. bab) — ölçüm EDİLGEN 1/11; 7:134, 7:135 ve 7:136 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:134 söz içi 6-22. kelime ('qâlû' 5. kelime ardından; 22. kelimede kapanır — kapanış gerekçesi: 7:135 'fe-lemmâ' (1. kelime) morph CONJ, 1P anlatıcıya dönüş); 7:135, 7:136 ve 7:137 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 134 137 34' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:134 've lemmâ' (1.) REM, 've le-nursilenne' (19.) CONJ; 7:135 'fe-lemmâ' (1.) CONJ; 7:136 'fe'ntaqamnâ' (1.) CAUS, 'fe-ağraqnâhum' (3.) CONJ, 've kânû' (9.) CONJ; 7:137 've evrasnâ' (1.), 've meğâribehâ' (8.), 've temmet' (12.), 've dammarnâ' (21.), 've qavmuhû' (26.), 've mâ' (27.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:135 ◈K أجل ('ecelin' 6. kelime — K2); 7:137 ◈K أرض ('l-ardi' 7. kelime — K1); 7:134 ve 7:136 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 134 137 34'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 4 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:134 (43:49, 2:68, 2:69, 2:70), 7:135 (yok), 7:136 (yok), 7:137 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:134 رجز ×2; 7:137 قوم ×2, كون ×3; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:134 söz açılır, söz kapanır, muhatap 2MS, şart → cevap, şahıs geçişi 3 → 2, edim geçişi haber → emir, nida, şart; 7:135 şahıs geçişi 2 → 3, edim geçişi emir, nida, şart → haber; "
 "7:136 cevap edatı kapsam dışı, şahıs geçişi yok, edim geçişi haber → haber; 7:137 muhatap 2MS, şahıs geçişi yok, edim geçişi haber → haber, bölüm kapanışı; ölçüm iltifât 7:134-137 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:134 'le-in keşefte 'annâ'r-ricze le-nu'minenne leke' — yemin lâmlı şart ve tekitli cevap (morph EMPH + COND + PERF + EMPH + IMPF + EMPH); 7:135 'izâ hum yenkusûn' — ani oluş edatı, zamir ve muzâri (morph SUR + PRON + IMPF)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:134 7-10. kelime — 43:49 ile harekesiz eş (sayım: 'say 7:134 7-10'); 7:134 7-9. kelime — 2:68, 2:69, 2:70 ve 43:49 ile harekesiz eş (sayım: 'say 7:134 7-9'); "
 "7:134 kök رجز ikilemesi; 7:137 kök قوم ve كون ikilemesi; geniş eşli sayımlar: 'say 7:134 7-12', 'say 7:136 6-11', 'say 7:134 21-22', 'say 7:137 17-18'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 34'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'ud'u lenâ rabbeke bi-mâ' 7:134 'hakkı için Rabbine bizim için dua et' / 43:49 'hakkı için Rabbine bizim için dua et' (emsal metninde) — çakışma değil; "
 "'ud'u lenâ rabbeke' 7:134 'Rabbine bizim için dua et' / 43:49 'Rabbine bizim için dua et' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "'ud'u lenâ rabbeke' 7:134 'Rabbine bizim için dua et' / 2:68 'Bizim için Rabbine dua et' (emsal metninde) — çakışma — tam okuma sonu (sıra farkı; emsaller arası 43:49 'Rabbine bizim için dua et' / 2:68 'Bizim için Rabbine dua et'); "
 "'ud'u lenâ rabbeke' 7:134 'Rabbine bizim için dua et' / 2:69 'Bizim için Rabbine dua et' (emsal metninde) — çakışma — tam okuma sonu (sıra farkı; emsaller arası 43:49 / 2:69); "
 "'ud'u lenâ rabbeke' 7:134 'Rabbine bizim için dua et' / 2:70 'Bizim için Rabbine dua et' (emsal metninde) — çakışma — tam okuma sonu (sıra farkı; emsaller arası 43:49 / 2:70); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:134 'veqa'a' PERF ('lemmâ' ile) — meal 'düşünce'; 'qâlû' PERF — meal 'dediler'; 'ud'u' IMPV — meal 'dua et'; ''ahide' PERF ('mâ' ile) — meal 'verdiği'; 'keşefte' PERF ('in' ile) — meal 'kaldırırsan'; 'le-nu'minenne' IMPF IND ('le' ve 'n' ile) — meal 'inanacağız'; 've le-nursilenne' IMPF IND ('le' ve 'n' ile) — meal 'göndereceğiz'; "
 "7:135 'keşefnâ' PERF ('lemmâ' ile) — meal 'kaldırdığımızda'; 'yenkusûn' IMPF IND ('izâ' ile) — meal 'bozuyorlar'; 7:136 'fe'ntaqamnâ' PERF — meal 'öç aldık'; 'fe-ağraqnâhum' PERF — meal 'boğduk'; 'kezzebû' PERF — meal 'yalanladılar'; 've kânû' PERF — meal 'oldular'; "
 "7:137 've evrasnâ' PERF — meal 'miras kıldık'; 'kânû' PERF (4. kelime) — meal 'sayılagelen'; 'yustad'afûne' IMPF IND — meal 'sayılagelen'; 'bâraknâ' PERF — meal 'verdiğimiz'; 've temmet' PERF — meal 'tamamlandı'; 'saberû' PERF ('mâ' ile) — meal 'sabretmeleri'; 've dammarnâ' PERF — meal 'yerle bir ettik'; 'kâne' PERF ('mâ' ile) — meal 'oldukları'; 'yasna'u' IMPF IND — meal 'yapmakta'; 'kânû' PERF (28. kelime; 'mâ' ile) — meal 'oldukları'; 'ya'rişûn' IMPF IND — meal 'yükseltmekte'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'veqa'a' PERF 7:134'te zarf-fiil ('-ünce') ile; ''ahide' PERF 7:134'te sıfat-fiil ('-diği') ile; 'keşefte' PERF 7:134'te şart kipi ('-rsan') ile; 'le-nu'minenne', 've le-nursilenne' IMPF 7:134'te gelecek zaman ('-acağız', '-eceğiz') ile; 'keşefnâ' PERF 7:135'te zarf-fiil ('-dığımızda') ile; 'yenkusûn' IMPF 7:135'te şimdiki zaman ('-uyorlar') ile; "
 "'kânû' PERF 7:137'de süreklilik eki ('-agel-') ile; 'yustad'afûne' IMPF 7:137'de sıfat-fiil ('-en') ile; 'bâraknâ' PERF 7:137'de sıfat-fiil ('-diğimiz') ile; 'saberû' PERF 7:137'de isim-fiil ('-meleri') ile; 'kâne', 'kânû' PERF 7:137'de sıfat-fiil ('-dukları') ile; 'yasna'u', 'ya'rişûn' IMPF 7:137'de isim-fiil ('-makta', '-mekte') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'bi' ('-la' / belirtme eki / karşılıksız / 'hakkı için' / 'çünkü' / 'sebebiyle') — çakışma değil (araç, fiil yönetimi, olumsuz haber 'bi'si ve sebep); 'li' (P / PRP: tamlayan eki / yönelme eki / 'için') — çakışma değil (aidiyet, fiil yönetimi ve amaç); 'hum' ('Onlara' / 'onlara' / 'onların' / 'onlar' / 'onları' / 'onlardan' / iyelik eki / karşılıksız) — çakışma değil (fiil yönetimi, tamlama, özne ve 'le'alle' ismi); 'nâ' ('biz' / 'bize' / 'Bizi' / 'bizim' / 'bizden' / '-iz' / iyelik eki) — çakışma değil (fiil yönetimi, nesne, 'inne' ismi ve tamlama); 've' (CONJ / REM / CIRC: 've' / 'ise' / karşılıksız) — çakışma değil (atıf, istînâf ve hâl); 'fe' (REM / CONJ / RSLT / CAUS: 'Bunun üzerine' / 'da' / 've' / karşılıksız) — çakışma değil (sonuç, atıf ve cevap 'fe'si); 'min' (ayrılma eki / karşılıksız) — çakışma değil (ayrılma, beyân ve 'min qabl' kalıbı); 'men' (REL: '-diğine' / '-anları') — çakışma değil (ilgi zamiri, fiil ekinde); 'hâ' ('onu' / 'onunla' / 'onlardan' / iyelik eki / karşılıksız) — çakışma değil (nesne, araç, ayrılma ve tamlama); 'hî' (iyelik eki / karşılıksız) — çakışma değil (tamlama ve 'mehmâ' göndergesi); 'hû' (iyelik eki / 'onunla') — çakışma değil (tamlama ve 'ma'a' tümleci); 'ke' ('seni' / 'sana' / 'Sana' / 'seninle' / iyelik eki) — çakışma değil (nesne, fiil yönetimi ve tamlama); 'mâ' (SUB: '-dikten' / '-diği' / '-meleri'; REL: '-dukları') — çakışma değil (masdar ve ilgi edatı); 'in' (COND: '-rse' / 'eğer') — çakışma değil (şart eki ve şart edatı); ''alâ' ('üzerlerine' / 'Üzerlerine' / 'hakkında') — çakışma değil (yön ve konu); 'fî' (bulunma eki / karşılıksız) — çakışma değil (yer ve fiil yönetimi); 'lemmâ' (T: '-ünce' / '-dığımızda') — çakışma değil (zaman zarf-fiili); 'le' (EMPH: 'Andolsun' / 'andolsun' / 'elbette') — çakışma değil (yemin ve cevap lâmı); 'izâ' (T / SUR: '-diğinde' / 'bir anda') — çakışma değil (zaman ve ani oluş)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 134 137 34'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:134-137 tarayıcı vermedi (cipa_tarama7_adaylari.json) — anlatı ve söz, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:134-137 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök رجز 7:134 ('r-riczu', 'r-ricze') ve 7:135 ('r-ricze') ile bölüm içi; kök كشف 7:134 ('keşefte') ve 7:135 ('keşefnâ') ile bölüm içi; kök بني 7:134 ('benî') ve 7:137 ('benî') ile bölüm içi; kök ربب 7:134 ('rabbeke') ve 7:137 ('rabbike') ile bölüm içi; kök كون 7:136 ('ve kânû') ve 7:137 ('kânû', 'kâne', 'kânû') ile bölüm içi; bölümün önceki bloklarıyla ortak kökler: أرض (7:127, 7:128, 7:129 / 7:137), أمن (7:132 / 7:134), أيي (7:132, 7:133 / 7:136), بني (7:127 / 7:134, 7:137), حسن (7:131 / 7:137), ربب (7:129 / 7:134, 7:137), رسل (7:133 / 7:134), صبر (7:128 / 7:137), عند (7:131 / 7:134), قول (7:127, 7:128, 7:129, 7:131, 7:132 / 7:134), قوم (7:127, 7:128, 7:133 / 7:137), كون (7:133 / 7:136, 7:137), ورث (7:128 / 7:137); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 12-3 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 32, 33 ve 34; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b34/say2.txt): " + MED + "; " + MEDF,
 "transliterasyon ث / ص eş yazım: 7:135 'yenkusûn' (11. kelime; ث 's' ile — نكص ile eş yazım, kök نكث)",
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 134 137 34'; lem_bozuk.py 34 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 134 137 → AYN_SONUC; sunum/bolum4_kurallar.py 134 137 34 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 134 137 34 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 48)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 34 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('de'â', 'rabb', 'mâ', ''ahide', ''inde', 'enne', 'kezzebe', 'âye', 'kâne', ''an', 'ğâfil'); joker '_' önek lemmalı zamir öğesinde ('lenâ' — önek ل, dizi öğesi boş); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]


def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (134, 137): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_134_137.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b31k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '134', '137'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '134', '137', '34'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '134', '137', '34'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '134', '137', '34', '--tazelik-yok')}
    for _n in range(7, 48): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '134', '137', '34')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47 = [_R['B%d' % _n].splitlines() for _n in range(6, 48)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
