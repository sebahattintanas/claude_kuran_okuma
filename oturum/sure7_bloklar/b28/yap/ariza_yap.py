# sûre 7 blok 28 (7:97-102) ARIZA oluşturucu — bölüm 10-2
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b28/olcum.txt'
os.environ['SAY2'] = '/home/claude/b28/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Kentlerin sınanması; kalplerin mühürlenmesi'"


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
 ('7:97', "'emine ehl qarye en etâ be's'", 2, 'say 7:97 1-7', "harekesiz 'e-fe-emine ehlu'l-qurâ en ye'tiyehum be'sunâ' (1-6. kelime)", ('dizi 7 97 1 6', "emine ehl qarye en etâ be's", '1-6', 'biçim farkı (dizi 7 97 1 6): 7:98 önek; öneksiz eş koşusu (dizi 7 97 1 6): 7:98 → önek kesilmiş sûre içi 1')),
 ('7:98', "'emine ehl qarye en etâ be's'", 2, 'say 7:98 1-7', "harekesiz 'e-ve-emine ehlu'l-qurâ en ye'tiyehum be'sunâ' (1-6. kelime)", ('dizi 7 98 1 6', "emine ehl qarye en etâ be's", '1-6', 'biçim farkı (dizi 7 98 1 6): 7:97 önek; öneksiz eş koşusu (dizi 7 98 1 6): 7:97 → önek kesilmiş sûre içi 1')),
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

VF_YAZI = {97: {1: "'e-fe-emine'", 8: "'ve hum'"}, 98: {1: "'e-ve-emine'", 8: "'ve hum'"}, 99: {1: "'e-fe-eminû'", 4: "'fe-lâ'"}, 100: {1: "'e-ve-lem'", 3: "'li'llezîne'", 13: "'bi-zunûbihim'", 14: "'ve natba'u'", 17: "'fe-hum'"}, 101: {7: "'ve le-qad'", 10: "'bi'l-beyyinâti'", 11: "'fe-mâ'", 13: "'li-yu'minû'", 14: "'bi-mâ'", 18: "'kezâlike'"}, 102: {1: "'ve mâ'", 3: "'li-ekserihim'", 6: "'ve in'", 9: "'le-fâsiqîn'"}}
sys.path.insert(0, '/home/claude/b28/yap')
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
open('/home/claude/b28/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '28')
BLOKLAR = [str(i) for i in range(1, 29)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '28', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b28/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '97', '102', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b28/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b28/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '97', '102', '28').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_97_102.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:97', '7:98', '7:99', '7:100', '7:101', '7:102'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_97_102.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(97, 103))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:97 kök بيت ('beyâten' 7. kelime — morph T, zaman); 7:98 kök ضحو ('duhan' 7. kelime — morph T, zaman); 7:100 kök بعد ('ba'di' 7. kelime — sonra); 7:101 kök قبل ('qablu' 17. kelime — önce): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '97', '102', '28')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b28/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 29)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(97, 103))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b28/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b28/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
_MB = _MB.replace('sayı işareti \\S+, \\S+', re.search(r'sayı işareti \S+, \S+', _OL[5]).group(0))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 96, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: sunum/bolum9_kurallar.py kuralı 3 genişletildi — harekesiz eşi ve ölçüm xref'i olmayan emsal bağı ('10:74 → 7:100') 'lemma dizisi eşi 'dizi S a i j'' anahtarıyla, dizi listesinde emsal varsa kabul (bölüm 10 kapanışı); mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 538",
 "geriye dönük koşu (sûre 7 bölüm 9 kapanışı, komut 'python3 sunum/geriye_donuk.py b26k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 97 102 28'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:97-102 esmâ yok; 7:99 lafız (3. ve 7. kelime), 7:101 lafız (20. kelime); 7:97, 7:98, 7:100 ve 7:102 lafız yok; 7:97-102 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 97 102 28'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(97, 103)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 97 102 28'): KALAN_P",
 "ölçüm aktör: 7:97 ve 7:98 adsız karye (3. kelime); 7:99 ve 7:100 aktör yok; 7:101 adsız karye (2. kelime); 7:102 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:97 soru — INTG 1 'e-fe-emine' (1.); 7:98 soru — INTG 1 'e-ve-emine' (1.); 7:99 soru — INTG 1 'e-fe-eminû' (1.), NEG 1 'fe-lâ' (4.), RES 1 'illâ' (8.), biçim HASR; "
 "7:100 soru, şart — COND 1 'lev' (10.), INTG 1 'e-ve-lem' (1.), NEG 2 'e-ve-lem' (1.), 'lâ' (18.); 7:101 haber — CERT 1 've le-qad' (7.), EMPH 1 've le-qad' (7.), NEG 1 'fe-mâ' (11.); 7:102 şart — COND 1 've in' (6.), EMPH 1 'le-fâsiqîn' (9.), NEG 1 've mâ' (1.)",
 "morph SUB ('en' 7:97 4., 7:98 4., 7:100 9.), CIRC ('ve hum' 7:97 8., 7:98 8.), REL ('li'llezîne' 7:100 3., 'bi-mâ' 7:101 14.), PRP ('li-yu'minû' 7:101 13.), DEM ('tilke' 7:101 1., 'kezâlike' 7:101 18.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:99 ★★★ (kaynak allah, z=3,47); 7:97, 7:98, 7:100, 7:101 ve 7:102 yıldız yok",
 "fâsıla: 7:96 ن → 7:97 ن (" + _F[0] + ") → 7:98 ن (" + _F[1] + ") → 7:99 ن (" + _F[2] + ") → 7:100 ن (" + _F[3] + ") → 7:101 ن (" + _F[4] + ") → 7:102 ن (" + _F[5] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:97 xref yok; 7:98 xref yok; 7:99 xref yok; 7:100 xref yok; 7:101 10:13, 10:74 (emsal olarak basıldı); 7:102 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:97 'emine ehl qarye en etâ be's' süzgeç GEÇER; 7:98 'emine ehl qarye en etâ be's' süzgeç GEÇER; 7:99-102 nakarat3 kalıbı yok; sûre içi eşler — 7:97 ve 7:98 (bu blok)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:97 adsız 'l-qurâ' (3.); 3MS ('emine' — fiil uyumu, fail 2. kelime; 'ye'tiyehum' — fiil uyumu, fail 6. kelime), 3MP (ek 'ye'tiyehum', zamir 've hum' — sayı uyumsuz, gönderge 'ehlu' 2. kelime), konuşan 1P eki ('be'sunâ'); "
 "7:98 adsız 'l-qurâ' (3.); 3MS ('emine', 'ye'tiyehum' — fiil uyumu), 3MP ('yel'abûn'; ek 'ye'tiyehum', zamir 've hum' — sayı uyumsuz, gönderge 'ehlu' 2. kelime), konuşan 1P eki ('be'sunâ'); "
 "7:99 3MP ('eminû' — gönderge 7:98 2. kelime), 3MS ('ye'menu' — fiil uyumu, fail 9. kelime); "
 "7:100 3MS ('yahdi' — ileri gönderge 'en' 9. kelime), 3MP ('yerisûne', 'yesma'ûn'; ekler 'esabnâhum', 'bi-zunûbihim', 'qulûbihim'; zamir 'fe-hum' — gönderge 'llezîne' 3. kelime), 3FS eki ('ehlihâ' — gönderge 'l-arda' 5. kelime), konuşan 1P ('neşâ'u', 'esabnâhum', 've natba'u'); "
 "7:101 adsız 'l-qurâ' (2.); konuşan 1P ('nequssu'), muhatap 2MS eki (''aleyke'), 3FS ('câ'ethum' — fiil uyumu, fail 9. kelime, cinsiyet farkı; ek 'enbâ'ihâ' — gönderge 'l-qurâ' 2. kelime), 3MP ('kânû', 'yu'minû', 'kezzebû'; ekler 'câ'ethum', 'rusuluhum' — gönderge 'l-qurâ' 2. kelime), 3MS ('yatba'u' — fiil uyumu, fail 20. kelime); "
 "7:102 konuşan 1P ('vecednâ' 2. ve 7. kelime), 3MP eki ('li-ekserihim', 'ekserahum' — gönderge 7:101 2. kelime)",
 "7:97-102 gönderge zinciri: 7:97 ve 7:98 3MP göndergesi 'ehlu' (2. kelime); 7:99 'eminû' göndergesi 7:98 'ehlu'; 7:100 3MP göndergesi 'llezîne' (3. kelime); 7:102 ekleri 7:101 'l-qurâ' (2. kelime) (okuma)",
 "edilgen: 7:97-102 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:97-102 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 97 102 28' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:97 'e-fe-emine' (1.) CONJ, 've hum' (8.) CIRC; 7:98 'e-ve-emine' (1.) CONJ, 've hum' (8.) CIRC; 7:99 'e-fe-eminû' (1.) CONJ, 'fe-lâ' (4.) REM; 7:100 'e-ve-lem' (1.) CONJ, 've natba'u' (14.) CONJ, 'fe-hum' (17.) REM; 7:101 've le-qad' (7.) REM, 'fe-mâ' (11.) REM; 7:102 've mâ' (1.) REM, 've in' (6.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:100 ◈K أرض ('l-arda' 5. kelime — K1), 7:100 ◈B قلب ('qulûbihim' 16. kelime — B3), 7:100 ◈B سمع ('yesma'ûn' 19. kelime — B3), 7:101 ◈B قلب ('qulûbi' 22. kelime — B3); 7:97, 7:98, 7:99 ve 7:102 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 97 102 28'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 6 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:97 (yok), 7:98 (yok), 7:99 (yok), 7:100 (10:74), 7:101 (10:13, 10:74), 7:102 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:99 أله ×2, أمن ×2, مكر ×2; 7:102 كثر ×2, وجد ×2; ayetler arası kalıp 'ehlu'l-qurâ en ye'tiyehum be'sunâ' (7:97, 7:98) — lemma dizisi 'dizi 7 97 1 6' / 'dizi 7 98 1 6'; uyarı sorusu kalıbı, bağ kurulmadı (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:97 şahıs geçişi yok, edim geçişi şart → soru; 7:98 şahıs geçişi yok, edim geçişi soru → soru; 7:99 şahıs geçişi yok, edim geçişi soru → soru; 7:100 şart → cevap (COND 'lev' 10. kelime; cevap 'esabnâhum' 12. kelime), şahıs geçişi yok, edim geçişi soru → soru, şart; "
 "7:101 muhatap 2MS, şahıs geçişi yok, edim geçişi soru, şart → haber; 7:102 şart → cevap (COND 'in' 6. kelime; cevap 'le-fâsiqîn' 9. kelime), şahıs geçişi 3 → 1, edim geçişi haber → şart, bölüm kapanışı; ölçüm iltifât 7:97-102 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:99 'fe-lâ ye'menu mekra'llâhi' — istînâf, olumsuzluk edatı, muzâri ve tamlama (morph REM + NEG + IMPF + N + PN); 7:100 'fe-hum lâ yesma'ûn' — istînâf, zamir, olumsuzluk edatı ve muzâri (morph REM + PRON + NEG + IMPF); "
 "7:102 've mâ vecednâ li-ekserihim' — istînâf, olumsuzluk edatı, fiil ve harf-i cer ile isim (morph REM + NEG + PERF + P + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:97 1-6. kelime — 7:98 ile lemma dizisi eşi (sayım: 'dizi 7 97 1 6'; ölçüm esit2 BENZER); 7:100 14-16. kelime — 10:74 ile lemma dizisi eşi (sayım: 'dizi 7 100 14 16'); 7:101 9-10. kelime — 10:13 ile harekesiz eş (sayım: 'say 7:101 9-10'); "
 "7:101 8-13. kelime — 10:13 ile lemma dizisi eşi (sayım: 'dizi 7 101 8 13'); 7:101 10-15. kelime — 10:74 ile lemma dizisi eşi (sayım: 'dizi 7 101 10 15'); 7:101 11-15. kelime — 10:74 ile lemma dizisi eşi (sayım: 'dizi 7 101 11 15'); 7:99 kök أله, أمن ve مكر ikilemesi; 7:102 kök كثر ve وجد ikilemesi; geniş eşli sayımlar: yok",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 28'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'rusuluhum bi'l-beyyinâti' 7:101 'elçileri apaçık delillerle' / 10:13 'Resûlleri onlara apaçık delillerle' (emsal metninde) — çakışma — tam okuma sonu ('elçi' / 'resûl'; 'onlara' sırası); "
 "'ve natba'u' 7:100 'kalplerini de mühürleriz' / 10:74 'kalplerini işte böyle mühürleriz' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; 'say 7:100 14-16' korpusta 1, 'dizi 7 100 14 16' 10:74 ile eş — yazım / çekim farkı; 'de' / 'işte böyle'); 'fe-mâ kânû li-yu'minû' 7:101 'Fakat daha önce yalanladıkları şeye inanacak değillerdi' / 10:74 'Fakat daha önce yalanladıkları şeye inanacak değillerdi' (emsal metninde) — çakışma değil (daraltılmış kalıp — 'bi-mâ kezzebû min qablu' alıntıda); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:97 'e-fe-emine' PERF ('e' ile) — meal 'emin mi oldular'; 'ye'tiyehum' IMPF SUBJ ('en' ile) — meal 'gelmesinden'; "
 "7:98 'e-ve-emine' PERF ('e' ile) — meal 'emin mi oldular'; 'ye'tiyehum' IMPF SUBJ ('en' ile) — meal 'gelmesinden'; 'yel'abûn' IMPF IND — meal 'oynarlarken'; 7:99 'e-fe-eminû' PERF ('e' ile) — meal 'emin mi oldular'; 'ye'menu' IMPF IND ('lâ' ile) — meal 'emin olmaz'; "
 "7:100 'yahdi' IMPF JUS ('lem' ile) — meal 'göstermedi'; 'yerisûne' IMPF IND — meal 'varis olanlara'; 'neşâ'u' IMPF IND ('lev' ile) — meal 'dileseydik'; 'esabnâhum' PERF — meal 'musibete uğratırdık'; 've natba'u' IMPF IND — meal 'mühürleriz'; 'yesma'ûn' IMPF IND ('lâ' ile) — meal 'işitmezler'; "
 "7:101 'nequssu' IMPF IND — meal 'anlatıyoruz'; 'câ'ethum' PERF ('le-qad' ile) — meal 'gelmişti'; 'kânû' PERF ('mâ' ile) — meal 'değillerdi'; 'li-yu'minû' IMPF SUBJ ('li' ile) — meal 'inanacak'; 'kezzebû' PERF — meal 'yalanladıkları'; 'yatba'u' IMPF IND — meal 'mühürler'; "
 "7:102 'vecednâ' PERF (2. kelime; 'mâ' ile) — meal 'bulmadık'; 'vecednâ' PERF (7. kelime; 'in' ile) — meal 'bulduk'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ye'tiyehum' IMPF 7:97 ve 7:98'de isim-fiil ('-mesinden') ile; 'yel'abûn' IMPF 7:98'de zarf-fiil ('-arlarken') ile; 'ye'menu' IMPF 7:99'da olumsuz geniş zaman ('-maz') ile; "
 "'yerisûne' IMPF 7:100'de sıfat-fiil ('-an') ile; 'neşâ'u' IMPF 7:100'de şart ('-seydik') ile; 'esabnâhum' PERF 7:100'de şart cevabı geniş zamanın hikâyesi ('-ırdık') ile; 've natba'u', 'yesma'ûn' IMPF 7:100'de geniş zaman ('-riz', '-mezler') ile; "
 "'nequssu' IMPF 7:101'de şimdiki zaman ('-ıyoruz') ile; 'câ'ethum' PERF 7:101'de miş'li geçmişin hikâyesi ('-mişti') ile; 'kânû' PERF 7:101'de hikâye ('-lerdi') ile; 'li-yu'minû' IMPF 7:101'de sıfat-fiil ('-acak') ile; 'kezzebû' PERF 7:101'de sıfat-fiil ('-dıkları') ile; 'yatba'u' IMPF 7:101'de geniş zaman ('-r') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'fe' (CONJ: karşılıksız / 'Bunun üzerine') — çakışma değil (soru edatına bağlı 'fe' ve anlatı 'fe'si); 'illâ' (RES: 'başkası' / 'mutlaka') — çakışma değil (hasr kuruluşu, olumsuz ve olumlu söz); 'le' (EMPH: 'andolsun' / karşılıksız / 'elbette') — çakışma değil (yemin lâmı, fark lâmı, cevap lâmı); 'lev' (COND: '-seydik' / 'Eğer') — çakışma değil (şart eki ve şart edatı); 'mâ' (NEG: 'değil' / olumsuzluk eki / 'hangi') — çakışma değil (isim cümlesi, fiil olumsuzluğu, hasr); 'mâ' (REL: 'şey' / '-dukları') — çakışma değil (ilgi zamiri, sıfat-fiil); 've' (CIRC: 'hem de' / '-ken') — çakışma değil (hâl cümlesi); 've' (CONJ: 'de' / 'Yahut' / 've' / karşılıksız) — çakışma değil (atıf, soru edatına bağlı 've'); ''alâ' (belirtme eki / yönelme eki) — çakışma değil (fiil yönetimi); 'bi' ('-la' / '-le' / yönelme eki) — çakışma değil (araç, sebep, fiil yönetimi); 'him' ('Onların' / 'onların' / iyelik eki / 'onlara') — çakışma değil (tamlama, fiil yönetimi); 'hum' ('onlar' / 'onlara' / 'onları' / 'onların' / iyelik eki / karşılıksız) — çakışma değil (çekim, tamlama, hâl zamiri); 'min' ('bir kısmını' / ayrılma eki / karşılıksız) — çakışma değil (teb'îz, ayrılma, zâid 'min')",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 97 102 28'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:100 ve 7:102 tarayıcı adayı (tarayici_v4) — çıpa değil: uyarı ve tespit, doğa iddiası yok; 7:97, 7:98, 7:99 ve 7:101 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:97-102 ayet içi karşıt çift yok; ayetler arası 7:97 / 7:98 ('beyâten' / 'duhan'; 'nâ'imûn' / 'yel'abûn'); eşleme betikle: ADAY_P",
 "aday 1041: kök أمن 7:97 ('e-fe-emine'), 7:98 ('e-ve-emine'), 7:99 ('e-fe-eminû', 'ye'menu') ve 7:101 ('li-yu'minû') ile bölüm içi; kök أهل 7:97 ('ehlu'), 7:98 ('ehlu') ve 7:100 ('ehlihâ') ile bölüm içi; kök قري 7:97 ('l-qurâ'), 7:98 ('l-qurâ') ve 7:101 ('l-qurâ') ile bölüm içi; "
 "kök أتي 7:97 ve 7:98 ('ye'tiyehum') ile bölüm içi; kök بأس 7:97 ve 7:98 ('be'sunâ') ile bölüm içi; kök أله 7:99 ('mekra'llâhi', 'mekra'llâhi') ve 7:101 ('llâhu') ile bölüm içi; kök طبع 7:100 ('ve natba'u') ve 7:101 ('yatba'u') ile bölüm içi; kök قلب 7:100 ('qulûbihim') ve 7:101 ('qulûbi') ile bölüm içi; "
 "bölümün önceki bloğuyla ortak kökler: أرض (7:96 / 7:100), أمن (7:96 / 7:97, 7:98, 7:99, 7:101), أهل (7:94, 7:96 / 7:97, 7:98, 7:100), بأس (7:94 / 7:97, 7:98), رسل (7:94 / 7:101), قري (7:94, 7:96 / 7:97, 7:98, 7:101), كذب (7:96 / 7:101), كون (7:95, 7:96 / 7:101), نبأ (7:94 / 7:101); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 10-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 27 ve 28; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b28/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 97 102 28'; lem_bozuk.py 28 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 97 102 → AYN_SONUC; sunum/bolum4_kurallar.py 97 102 28 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 97 102 28 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 46)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 28 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('emine', 'ehl', 'qarye', 'en', 'etâ', 'be's', 'câ'e', 'rasûl', 'beyyine', 'mâ', 'kâne', 'âmene', 'kezzebe', 'tabe'a', ''alâ', 'qalb'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (97, 102): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_97_102.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b26k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '97', '102'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '97', '102', '28'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '97', '102', '28'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '97', '102', '28', '--tazelik-yok')}
    for _n in range(7, 46): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '97', '102', '28')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45 = [_R['B%d' % _n].splitlines() for _n in range(6, 46)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
