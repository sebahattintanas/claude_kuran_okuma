# sûre 7 blok 37 (7:144-147) ARIZA oluşturucu — bölüm 13-3
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b37/olcum.txt'
os.environ['SAY2'] = '/home/claude/b37/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Denizi geçiş; Mûsâ'nın buluşması; levhalar'"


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
 ('7:144', "'exaze mâ âtâ'", 2, 'say 7:144 9-11', "harekesiz 'fe-xuz mâ âteytuke' (9-11. kelime)", ('dizi 7 144 9 11', 'exaze mâ âtâ', '9-11', 'biçim farkı (dizi 7 144 9 11): basılmamış eş fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 144 9 11): basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:144', "'kâne min şâkir'", 2, 'say 7:144 12-14', "harekesiz 've kun mine'ş-şâkirîn' (12-14. kelime)", ('dizi 7 144 12 14', 'kâne min şâkir', '12-14', 'biçim farkı (dizi 7 144 12 14): basılmamış eş fiil çekimi, önek; öneksiz eş koşusu (dizi 7 144 12 14): basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:146', "'bi-enne kezzebe âye kâne 'an ğâfil'", 2, 'say 7:146 31-36', "harekesiz 'bi-ennehum kezzebû bi-âyâtinâ ve kânû 'anhâ ğâfilîn' (31-36. kelime)", ('dizi 7 146 31 36', "enne kezzebe âye kâne 'an ğâfil", '31-36', 'biçim farkı (dizi 7 146 31 36): 7:136 yazım eş')),
 ('7:147', "'mâ kâne 'amile'", 4, 'say 7:147 11-13', "harekesiz 'mâ kânû ya'melûn' (11-13. kelime); biçim öğesi 'mâ' / 'bi-mâ' önek (lemma dizisi sûre içi 5, nakarat3 4 — ölçüm ham kalıbı 'bi' önekli eşi ayırıyor)", ('dizi 7 147 11 13', "mâ kâne 'amile", '11-13', 'biçim farkı (dizi 7 147 11 13): 7:43 fiil çekimi, zamir eki, önek; 7:118 yazım eş; 7:139 yazım eş; basılmamış eş yazım eş; öneksiz eş koşusu (dizi 7 147 11 13): 7:43 → önek kesilmiş sûre içi 1; 7:118 → önek kesilmiş sûre içi 4; 7:139 → önek kesilmiş sûre içi 4; basılmamış eş → önek kesilmiş sûre içi 4')),
 ('7:147', "'ellezî kezzebe âye'", 3, 'say 7:147 1-3', "harekesiz 've'llezîne kezzebû bi-âyâtinâ' (1-3. kelime); biçim öğesi 'ellezî' / 've-ellezî' önek (lemma dizisi sûre içi 8, nakarat3 3 — ölçüm ham kalıbı 've' önekli eşleri ayırıyor)", ('dizi 7 147 1 3', 'ellezî kezzebe âye', '1-3', 'biçim farkı (dizi 7 147 1 3): 7:36 yazım eş; 7:40 önek; 7:64 önek; 7:72 önek; basılmamış eş önek; basılmamış eş önek; basılmamış eş yazım eş; öneksiz eş koşusu (dizi 7 147 1 3): 7:36 → önek kesilmiş sûre içi 3; 7:40 → önek kesilmiş sûre içi 7; 7:64 → önek kesilmiş sûre içi 1; 7:72 → önek kesilmiş sûre içi 7; basılmamış eş → önek kesilmiş sûre içi 7; basılmamış eş → önek kesilmiş sûre içi 7; basılmamış eş → önek kesilmiş sûre içi 3')),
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

VF_YAZI = {144: {2: "'yâ mûsâ'", 7: "'bi-risâlâtî'", 8: "'ve bi-kelâmî'", 9: "'fe-xuz'", 12: "'ve kun'"}, 145: {1: "'ve ketebnâ'", 2: "'lehû'", 9: "'ve tafsîlen'", 10: "'li-kulli'", 12: "'fe-xuzhâ'", 13: "'bi-quvvetin'", 14: "'ve'mur'", 17: "'bi-ahsenihâ'", 18: "'se-urîkum'"}, 146: {1: "'se-asrifu'", 8: "'bi-ğayri'", 10: "'ve in'", 16: "'bihâ'", 17: "'ve in'", 24: "'ve in'", 31: "'bi-ennehum'", 33: "'bi-âyâtinâ'", 34: "'ve kânû'"}, 147: {1: "'ve'llezîne'", 3: "'bi-âyâtinâ'", 4: "'ve liqâ'i'"}}
sys.path.insert(0, '/home/claude/b37/yap')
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
open('/home/claude/b37/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '37')
BLOKLAR = [str(i) for i in range(1, 38)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '37', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b37/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '144', '147', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b37/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b37/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '144', '147', '37').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_144_147.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:144', '7:145', '7:146', '7:147'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_144_147.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(144, 148))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:147 kök أخر ('l-âxirati' 5. kelime — sonra, âhiret): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '144', '147', '37')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b37/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 38)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(144, 148))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b37/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b37/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol fail\+konusan\+muhatap\)', _OL[0]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 143, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 618",
 "geriye dönük koşu (sûre 7 bölüm 12 kapanışı, komut 'python3 sunum/geriye_donuk.py b34k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 144 147 37'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:144 've kun mine'ş-şâkirîn' (14. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (Mûsâ'ya emredilen nitelik) (yamalar/esma_el_7_144_147.txt); 7:147 've liqâ'i'l-âxirati' (5. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (âhiret günü) (yamalar/esma_el_7_144_147.txt); 7:145 ve 7:146 esmâ yok; 7:144-147 lafız yok; 7:144-147 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 144 147 37'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:144 ve 7:147 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el hayır): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(144, 148)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 144 147 37'): KALAN_P",
 "ölçüm aktör: 7:144 adlı Mûsâ (2. kelime, fail+konusan+muhatap); 7:145, 7:146 ve 7:147 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:144 emir, nida — IMPV 2 'fe-xuz' (9.), 've kun' (12.), VOC 1 'yâ mûsâ' (2.); 7:145 emir — FUT 1 'se-urîkum' (18.), IMPV 2 'fe-xuzhâ' (12.), 've'mur' (14.); 7:146 şart — COND 3 've in' (10., 17., 24.), FUT 1 'se-asrifu' (1.), NEG 2 'lâ' (14., 21.); 7:147 soru — INTG 1 'hel' (8.), RES 1 'illâ' (10.), biçim HASR",
 "morph ACC ('innî' 7:144 3., 'bi-ennehum' 7:146 31.), REL ('mâ' 7:144 10., 'llezîne' 7:146 4., 'mâ' 7:147 11.), DEM, DIST ve ADDR ('zâlike' 7:146 30.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:146 ★★ (kaynak n, z=2,50); 7:144, 7:145 ve 7:147 yıldız yok",
 "fâsıla: 7:143 ن → 7:144 ن (" + _F[0] + ") → 7:145 ن (" + _F[1] + ") → 7:146 ن (" + _F[2] + ") → 7:147 ن (" + _F[3] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:144 xref yok; 7:145 6:154, 12:111 (basılmış); 7:146 6:25, 7:64, 7:72, 7:136, 21:77 (basılmış); 7:147 30:16 (emsal olarak basıldı)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:144 'exaze mâ âtâ' süzgeç GEÇMEZ, 'kâne min şâkir' süzgeç GEÇMEZ; 7:146 'bi-enne kezzebe âye kâne 'an ğâfil' süzgeç GEÇER; 7:147 'mâ kâne 'amile' süzgeç GEÇER, 'ellezî kezzebe âye' süzgeç GEÇER; 7:145 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:144 adlı 'mûsâ' (2.); 3MS ('qâle' — fiil uyumu, fail 7:143 26. kelime), söz içi konuşan 1S ('stafeytuke', 'âteytuke'; ekler 'innî', 'bi-risâlâtî', 've bi-kelâmî'), söz içi muhatap 2MS ('fe-xuz', 've kun'; ekler 'stafeytuke', 'âteytuke'); "
 "7:145 konuşan 1P ('ve ketebnâ'), 3MS eki ('lehû' — gönderge 7:144 2. kelime), muhatap 2MS ('fe-xuzhâ', 've'mur'; ek 'qavmeke'), 3FS eki ('fe-xuzhâ', 'bi-ahsenihâ' — gönderge 'l-elvâhi' 4. kelime), 3MP ('ye'xuzû' — gönderge 'qavmeke' 15. kelime), konuşan 1S ('se-urîkum'), muhatap 2MP eki ('se-urîkum'); "
 "7:146 konuşan 1S ('se-asrifu'; ek 'âyâtiye'), 3MP ('yetekebberûne', 'yerev', 'yu'minû', 'yettexizûhu', 'kezzebû', 've kânû' — gönderge 'llezîne' 4. kelime; ek 'bi-ennehum'), 3FS eki ('bihâ' — gönderge 'âyetin' 13. kelime; ''anhâ' — gönderge 'bi-âyâtinâ' 33. kelime), 3MS eki ('yettexizûhu' — gönderge 'sebîle' 19. ve 26. kelime), konuşan 1P eki ('bi-âyâtinâ'); "
 "7:147 3MP ('kezzebû', 'kânû', 'ya'melûn' — gönderge 'llezîne' 1. kelime; ek 'a'mâluhum'), konuşan 1P eki ('bi-âyâtinâ'), 3FS ('habitat' — fiil uyumu, fail 7. kelime), edilgen 3MP ('yuczevne' — nâib fâil zamir, gönderge 'llezîne' 1. kelime)",
 "7:144-147 gönderge zinciri: 7:144 'qâle' göndergesi 7:143 'rabbuhû'; 7:145 'lehû' göndergesi 7:144 'mûsâ', 3FS ekleri göndergesi 'l-elvâhi'; 7:146 3MP göndergesi 'llezîne'; 7:147 3MP göndergesi 'llezîne' (okuma)",
 "edilgen: 7:147 'yuczevne' (9. kelime; I. bab edilgen — ölçüm EDİLGEN 1/5); 7:144, 7:145 ve 7:146 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:144 söz içi 2-14. kelime ('qâle' 1. kelime ardından; ayet sonunda kapanır); REM sapması 7:144 (9. kelime) — 'fe-xuz' söz içinde emir cümlesi başı, muhatap 2MS sürer; 7:145, 7:146 ve 7:147 söz yok (anlatı ve hitap — konuşan 1P / 1S); "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 144 147 37' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:144 've bi-kelâmî' (8.) CONJ, 'fe-xuz' (9.) REM, 've kun' (12.) CONJ; 7:145 've ketebnâ' (1.) REM, 've tafsîlen' (9.) CONJ, 'fe-xuzhâ' (12.) CONJ, 've'mur' (14.) CONJ; 7:146 've in' (10.) REM, 've in' (17.) CONJ, 've in' (24.) CONJ, 've kânû' (34.) CONJ; 7:147 've'llezîne' (1.) REM, 've liqâ'i' (4.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:144 ◈B أنس ('n-nâsi' 6. kelime — B1); 7:146 ◈K أرض ('l-ardi' 7. kelime — K1); 7:145 ve 7:147 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 144 147 37'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 4 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:144 (yok), 7:145 (yok), 7:146 (30:16), 7:147 (30:16); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:145 أخذ ×2, شيأ ×2, كلل ×2; 7:146 أخذ ×2, أيي ×3, رأي ×3, سبل ×4; 7:147 عمل ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:144 söz açılır, söz kapanır (ayet içi), muhatap 2MS, şahıs geçişi 3 → 1, edim geçişi emir, şart → emir, nida; 7:145 muhatap 2MS, muhatap geçişi 2MS → 2MP, şahıs sayısında toplam farkı (1. şahıs 3 · 2. şahıs 4 · 3. şahıs 5 — kelime başına 2 / 4 / 4; ölçüm baskın 2), şahıs geçişi 1 → 2, edim geçişi emir, nida → emir; "
 "7:146 şart → cevap (COND 'in' 10. kelime / 'lâ yu'minû' 14. kelime; COND 'in' 17. kelime / 'lâ yettexizûhu' 21. kelime; COND 'in' 24. kelime / 'yettexizûhu' 28. kelime), şahıs geçişi 2 → 3, edim geçişi emir → şart; 7:147 bölüm kapanışı, şahıs geçişi yok, edim geçişi şart → soru; ölçüm iltifât 7:144-147 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:146 'in yerev sebîle'r-ruşdi lâ yettexizûhu sebîlen' — şart edatı, muzâri şart fiili, nesne ve olumsuz muzâri cevap (morph COND + IMPF + N + N + NEG + IMPF + N); 7:147 'hel yuczevne illâ mâ kânû ya'melûn' — soru edatı, edilgen muzâri, istisna edatı ve ilgi zamirli sıla (morph INTG + IMPF + RES + REL + PERF + IMPF)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:146 31-36. kelime — 7:136 ile harekesiz eş (sayım: 'say 7:146 31-36'); 7:147 2-5. kelime — 30:16 ile lemma dizisi eşi (sayım: 'dizi 7 147 2 5'); 7:147 11-13. kelime — 7:139 ile harekesiz eş (sayım: 'say 7:147 11-13'); "
 "7:145 kök أخذ, شيأ ve كلل ikilemesi; 7:146 kök أخذ, أيي, رأي ve سبل ikilemesi; 7:147 kök عمل ikilemesi; 7:146 'sebîle'r-ruşdi' / 'sebîle'l-ğayyi' karşıtlığı (okuma; aday 1039 eşleme listesinde değil); geniş eşli sayımlar: 'say 7:145 6-7', 'say 7:146 10-16' (6:25), 'say 7:147 8-13' (henüz okunmamış 1 ayet)",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 37'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'kezzebû bi-âyâtinâ' 7:146 'âyetlerimizi yalanlamaları' / 30:16 'âyetlerimizi ve âhirete kavuşmayı yalanlayanlar' (emsal metninde) — çakışma — tam okuma sonu (emsalde araya 've âhirete kavuşmayı' giriyor; çekim: isim-fiil / sıfat-fiil); "
 "'kezzebû' 7:147 'yalanlayanların' / 30:16 'yalanlayanlar' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag lemma dizisi 'kezzebe âye liqâ' âxir' kalıbının karşılıkları bizim mealde bitişik değil; çekim: emsalde tamlayan eki yok); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:144 'qâle' PERF — meal 'Dedi'; 'stafeytuke' PERF ('inne' ile) — meal 'seçtim'; 'fe-xuz' IMPV — meal 'al'; 'âteytuke' PERF ('mâ' ile) — meal 'verdiğimi'; 've kun' IMPV — meal 'ol'; "
 "7:145 've ketebnâ' PERF — meal 'yazdık'; 'fe-xuzhâ' IMPV — meal 'al'; 've'mur' IMPV — meal 'emret'; 'ye'xuzû' IMPF JUS — meal 'alsınlar'; 'se-urîkum' IMPF IND ('se' ile) — meal 'göstereceğim'; "
 "7:146 'se-asrifu' IMPF IND ('se' ile) — meal 'çevireceğim'; 'yetekebberûne' IMPF IND — meal 'büyüklenenleri'; 'yerev' IMPF JUS (11. kelime; 'in' ile) — meal 'görseler'; 'yu'minû' IMPF JUS ('lâ' ile) — meal 'inanmazlar'; 'yerev' IMPF JUS (18. kelime; 'in' ile) — meal 'görseler'; 'yettexizûhu' IMPF JUS (22. kelime; 'lâ' ile) — meal 'edinmezler'; 'yerev' IMPF JUS (25. kelime; 'in' ile) — meal 'görseler'; 'yettexizûhu' IMPF JUS (28. kelime) — meal 'edinirler'; 'kezzebû' PERF ('enne' ile) — meal 'yalanlamaları'; 've kânû' PERF — meal 'olmaları'; "
 "7:147 'kezzebû' PERF ('ellezîne' ile) — meal 'yalanlayanların'; 'habitat' PERF — meal 'çıkmıştır'; 'yuczevne' IMPF IND PASS ('hel' ile) — meal 'cezalandırılırlar'; 'kânû' PERF ('mâ' ile) — meal 'oldukları'; 'ya'melûn' IMPF IND — meal 'İşlemekte'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'âteytuke' PERF 7:144'te sıfat-fiil ('-diğimi') ile; 'ye'xuzû' IMPF JUS 7:145'te istek kipi ('-sınlar') ile; 'yetekebberûne' IMPF 7:146'da sıfat-fiil ('-enleri') ile; 'yerev' IMPF JUS 7:146'da şart kipi ('-seler') ile; 'yu'minû', 'yettexizûhu' IMPF JUS 7:146'da geniş zaman ('-mazlar', '-mezler', '-irler') ile; 'kezzebû', 've kânû' PERF 7:146'da isim-fiil ('-maları') ile; "
 "'kezzebû' PERF 7:147'de sıfat-fiil ('-anların') ile; 'habitat' PERF 7:147'de miş'li geçmiş ('-mıştır') ile; 'yuczevne' IMPF 7:147'de geniş zaman ('-ırlar') ile; 'kânû' PERF 7:147'de sıfat-fiil ('-dukları') ile; 'ya'melûn' IMPF 7:147'de isim-fiil ('-mekte') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ''alâ' (yönelme eki / 'arasından') — çakışma değil (fiil yönetimi ve seçme tümleci); 'bi' (belirtme eki / 'ile' / '-le' / 'yüzünden' / karşılıksız / yönelme eki) — çakışma değil (fiil yönetimi, birliktelik, araç, sebep ve hâl); 'hâ' ('onu' / 'ona' / 'onlardan' / 'onları' / 'onların') — çakışma değil (nesne, fiil yönetimi, ayrılma ve tamlama); 'hû' ('onu' / 'onunla' / iyelik eki / 'Ona') — çakışma değil (nesne, fiil yönetimi ve tamlama); 'in' ('eğer' / '-se') — çakışma değil (şart edatı — bağımsız sözcük ve fiil eki); 'ke' ('gibi' / 'sana' / 'seni' / iyelik eki) — çakışma değil (benzetme edatı ve zamir — farklı öğe); 'li' (iyelik eki / tamlayan eki / yönelme eki / 'için') — çakışma değil (aidiyet, fiil yönetimi ve fayda); 'mâ' ('şey' / '-diğimi') — çakışma değil (ilgi zamiri — ad ve fiil ekinde); 'zâ' ('Bunda' / 'Bu') — çakışma değil (işaret zamiri — bulunma ekli ve yalın); 'î' (iyelik eki / 'Ben') — çakışma değil (tamlama ve 'inne' ismi)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 144 147 37'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:146 tarayıcı adayı (kök أرض; A_şart) çıpa değil — büyüklenmenin yeri anlatı öğesi, doğa iddiası yok; 7:144, 7:145 ve 7:147 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:144-147 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök أخذ 7:144 ('fe-xuz'), 7:145 ('fe-xuzhâ', 'ye'xuzû') ve 7:146 ('yettexizûhu', 'yettexizûhu') ile bölüm içi; kök كون 7:144 ('ve kun'), 7:146 ('ve kânû') ve 7:147 ('kânû') ile bölüm içi; kök كلل 7:145 ('kulli', 'li-kulli') ve 7:146 ('kulle') ile bölüm içi; kök رأي 7:145 ('se-urîkum') ve 7:146 ('yerev', 'yerev', 'yerev') ile bölüm içi; kök أيي 7:146 ('âyâtiye', 'âyetin', 'bi-âyâtinâ') ve 7:147 ('bi-âyâtinâ') ile bölüm içi; kök كذب 7:146 ('kezzebû') ve 7:147 ('kezzebû') ile bölüm içi; bölümün önceki bloklarıyla ortak kökler: أتي (7:138 / 7:144), أمن (7:143 / 7:146), رأي (7:143 / 7:145, 7:146), سبل (7:142 / 7:146), عمل (7:139 / 7:147), غير (7:140 / 7:146), قول (7:138, 7:140, 7:142, 7:143 / 7:144), قوم (7:138, 7:142 / 7:145), كلم (7:143 / 7:144), كون (7:139, 7:143 / 7:144, 7:146, 7:147); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 13-3 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 35, 36 ve 37; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b37/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 144 147 37'; lem_bozuk.py 37 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 144 147 → AYN_SONUC; sunum/bolum4_kurallar.py 144 147 37 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 144 147 37 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 49)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 37 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('exaze', 'mâ', 'âtâ', 'kâne', 'min', 'şâkir', 'enne', 'kezzebe', 'âye', ''an', 'ğâfil', ''amile', 'ellezî', 'liqâ'', 'âxir'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (144, 147): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_144_147.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b34k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '144', '147'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '144', '147', '37'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '144', '147', '37'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '144', '147', '37', '--tazelik-yok')}
    for _n in range(7, 49): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '144', '147', '37')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48 = [_R['B%d' % _n].splitlines() for _n in range(6, 49)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
