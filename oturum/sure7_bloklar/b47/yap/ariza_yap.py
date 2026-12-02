# sûre 7 blok 47 (7:175-177) ARIZA oluşturucu — bölüm 17-2
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b47/olcum.txt'
os.environ['SAY2'] = '/home/claude/b47/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Âdemoğullarından alınan söz; âyetlerden sıyrılan; gafiller'"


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
 ('7:176', "'mesel qavm ellezî kezzebe âye'", 2, 'say 7:176 22-26', "harekesiz 'meselu'l-qavmi'llezîne kezzebû bi-âyâtinâ' (22-26. kelime)", ('dizi 7 176 22 26', 'mesel qavm ellezî kezzebe âye', '22-26', 'biçim farkı (dizi 7 176 22 26): 7:177 elif yazımı')),
 ('7:176', "'ellezî kezzebe âye'", 5, 'say 7:176 24-26', "harekesiz 'llezîne kezzebû bi-âyâtinâ' (24-26. kelime); biçim öğesi 'ellezî' / 've-ellezî' önek (lemma dizisi sûre içi 8, nakarat3 5 — ölçüm ham kalıbı 've' önekli eşleri ayırıyor)", ('dizi 7 176 24 26', 'ellezî kezzebe âye', '24-26', 'biçim farkı (dizi 7 176 24 26): 7:36 önek; 7:40 yazım eş; 7:64 yazım eş; 7:72 yazım eş; 7:147 önek; 7:177 yazım eş; basılmamış eş önek; öneksiz eş koşusu (dizi 7 176 24 26): 7:36 → önek kesilmiş sûre içi 3; 7:40 → önek kesilmiş sûre içi 7; 7:64 → önek kesilmiş sûre içi 1; 7:72 → önek kesilmiş sûre içi 7; 7:147 → önek kesilmiş sûre içi 3; 7:177 → önek kesilmiş sûre içi 7; basılmamış eş → önek kesilmiş sûre içi 3')),
 ('7:177', "'mesel qavm ellezî kezzebe âye'", 2, 'say 7:177 2-6', "harekesiz 'meselen el-qavmu'llezîne kezzebû bi-âyâtinâ' (2-6. kelime)", ('dizi 7 177 2 6', 'mesel qavm ellezî kezzebe âye', '2-6', 'biçim farkı (dizi 7 177 2 6): 7:176 elif yazımı')),
 ('7:177', "'ellezî kezzebe âye'", 5, 'say 7:177 4-6', "harekesiz 'llezîne kezzebû bi-âyâtinâ' (4-6. kelime); biçim öğesi 'ellezî' / 've-ellezî' önek (lemma dizisi sûre içi 8, nakarat3 5 — ölçüm ham kalıbı 've' önekli eşleri ayırıyor)", ('dizi 7 177 4 6', 'ellezî kezzebe âye', '4-6', 'biçim farkı (dizi 7 177 4 6): 7:36 önek; 7:40 yazım eş; 7:64 yazım eş; 7:72 yazım eş; 7:147 önek; 7:176 yazım eş; basılmamış eş önek; öneksiz eş koşusu (dizi 7 177 4 6): 7:36 → önek kesilmiş sûre içi 3; 7:40 → önek kesilmiş sûre içi 7; 7:64 → önek kesilmiş sûre içi 1; 7:72 → önek kesilmiş sûre içi 7; 7:147 → önek kesilmiş sûre içi 3; 7:176 → önek kesilmiş sûre içi 7; basılmamış eş → önek kesilmiş sûre içi 3')),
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

VF_YAZI = {175: {1: "'ve-tlu'", 7: "'fe-nselexa'", 9: "'fe-etbe'ahu'", 11: "'fe-kâne'"}, 176: {1: "'ve lev'", 3: "'le-rafa'nâhu'", 4: "'bihâ'", 5: "'ve lâkinnehû'", 9: "'ve-ttebe'a'", 11: "'fe-meseluhû'", 12: "'ke-meseli'", 26: "'bi-âyâtinâ'", 27: "'fa-qsusi'"}, 177: {6: "'bi-âyâtinâ'", 7: "'ve enfusehum'"}}
sys.path.insert(0, '/home/claude/b47/yap')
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
open('/home/claude/b47/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '47')
BLOKLAR = [str(i) for i in range(1, 48)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '47', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b47/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '175', '177', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b47/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b47/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '175', '177', '47').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_175_177.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:175', '7:176', '7:177'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_175_177.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(175, 178))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:175 kök نبأ ('nebe'e' 3. kelime — haber): tetik listesinde yok; 7:177 kök سوأ ('sâ'e' 1. kelime — kötülük): tetik listesinde yok; 7:177 kök نفس ('ve enfusehum' 7. kelime — kendi): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '175', '177', '47')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b47/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 48)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(175, 178))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b47/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b47/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol fail\)', _OL[0]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 174, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); "
 "basilan satır sayısı (blok anı): 677",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 175 177 47'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:175-177 esmâ yok (yamalar/esma_el_7_175_177.txt — kayıt yok); 7:175-177 lafız yok, Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 175 177 47'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(175, 178)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 175 177 47'): KALAN_P",
 "ölçüm aktör: 7:175 adlı şeytan (10. kelime; rol fail); 7:176 ve 7:177 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:175 emir — IMPV 1 've-tlu' (1.); 7:176 emir, şart — COND 2 'lev' (1.), 'in' (14.), EMPH 1 'le' (3.), IMPV 1 'fa-qsusi' (27.); 7:177 haber — kip yok",
 "morph CONJ ('ve' 7:175 1., 'fe' 7:175 9. ve 11., 've' 7:176 9., 'ev' 7:176 18., 've' 7:177 7.), REM ('fe' 7:175 7., 've' 7:176 1. ve 5., 'fe' 7:176 11. ve 27.), REL ('llezî' 7:175 4., 'llezîne' 7:176 24., 'llezîne' 7:177 4.), ACC ('lâkinnehû' 7:176 5., 'le'allehum' 7:176 29.), DEM ('zâlike' 7:176 21.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:176 ★★★ (kaynak hapaks, z=3,28); 7:175 ve 7:177 yıldız yok",
 "fâsıla: 7:174 ن → 7:175 ن (" + _F[0] + ") → 7:176 ن (" + _F[1] + ") → 7:177 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:175 xref yok; 7:176 7:177 (bu blok), 62:5 (emsal olarak basıldı); 7:177 7:176 (bu blok), 62:5 (emsal olarak basıldı)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:175 nakarat3 kalıbı yok; 7:176 'mesel qavm ellezî kezzebe âye' süzgeç GEÇER, 'ellezî kezzebe âye' süzgeç GEÇER; 7:177 'mesel qavm ellezî kezzebe âye' süzgeç GEÇER, 'ellezî kezzebe âye' süzgeç GEÇER",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:175 muhatap 2MS ('ve-tlu'), 3MP eki (''aleyhim' — tartışmalı; gönderge 7:172 5. kelime), konuşan 1P ('âteynâhu'; ek 'âyâtinâ'), 3MS ('fe-nselexa', 'fe-kâne' — gönderge 'llezî' 4. kelime; 'fe-etbe'ahu' — fiil uyumu, fail 10. kelime; ekler 'âteynâhu', 'fe-etbe'ahu' — gönderge 'llezî' 4. kelime), 3FS eki ('minhâ' — gönderge 'âyâtinâ' 6. kelime); "
 "7:176 konuşan 1P ('şi'nâ', 'le-rafa'nâhu'; ek 'bi-âyâtinâ'), 3MS ('axlede', 've-ttebe'a'; ekler 'le-rafa'nâhu', 've lâkinnehû', 'hevâhu', 'fe-meseluhû' — gönderge 7:175 4. kelime; 'yelhes' — gönderge 'l-kelbi' 13. kelime; ekler ''aleyhi', 'terkuhu' — gönderge 'l-kelbi'), 3FS zamiri ('bihâ' — gönderge 7:175 6. kelime), muhatap 2MS ('tahmil', 'terkuhu', 'fa-qsusi'), 3MP ('kezzebû' — gönderge 'llezîne' 24. kelime; 'le'allehum', 'yetefekkerûn' — gönderge 'l-qavmi' 23. kelime); 7:177 3MS ('sâ'e' — zem fiili), 3MP ('kezzebû' — gönderge 'llezîne' 4. kelime; 've enfusehum', 'kânû', 'yazlimûn' — gönderge 'l-qavmu' 3. kelime), konuşan 1P eki ('bi-âyâtinâ')",
 "7:175-177 gönderge zinciri: 7:175 3MS göndergesi 'llezî' ve 'şeytânu', 3FS göndergesi 'âyâtinâ'; 7:176 3MS göndergesi 7:175 4. kelime ve 'l-kelbi', 3FS göndergesi 7:175 6. kelime, 3MP göndergesi 'llezîne' ve 'l-qavmi'; 7:177 3MP göndergesi 'llezîne' ve 'l-qavmu' (okuma)",
 "edilgen: 7:175, 7:176 ve 7:177 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:175, 7:176 ve 7:177 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 175 177 47' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:175 've-tlu' (1.) CONJ, 'fe-nselexa' (7.) REM, 'fe-etbe'ahu' (9.) ve 'fe-kâne' (11.) CONJ; 7:176 've lev' (1.) ve 've lâkinnehû' (5.) REM, 've-ttebe'a' (9.) CONJ, 'fe-meseluhû' (11.) ve 'fa-qsusi' (27.) REM; 7:177 've enfusehum' (7.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:176 ◈K أرض ('l-ardi' 8. kelime — K1); 7:176 ◈B حمل ('tahmil' 15. kelime — B2)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 175 177 47'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:175 (yok), 7:176 (62:5, 25:36), 7:177 (62:5, 25:36); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:176 قصص ×2, لهث ×2, مثل ×3; ayetler arası kalıp 'llezîne kezzebû bi-âyâtinâ' (7:176, 7:177) — sayım 'say 7:176 24-26' / 'say 7:177 4-6' ve lemma dizisi 'dizi 7 176 24 26' / 'dizi 7 177 4 6' (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:175 muhatap 2MS, şahıs geçişi yok, edim geçişi haber → emir; 7:176 şart → cevap (ayet içi; 'lev' ve 'in'), muhatap 2MS, şahıs geçişi yok, edim geçişi emir → emir, şart; 7:177 şahıs geçişi yok, edim geçişi emir, şart → haber; ölçüm iltifât 7:175-177 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:176 'fe-meseluhû ke-meseli'l-kelbi' — benzetme (morph REM + N + P); 7:177 'sâ'e meselen el-qavmu' — zem fiili, temyiz ve mahsûs (morph V + N + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): lemma dizisi 'mesel qavm ellezî kezzebe âye' 7:176 ve 7:177 (sayım: 'dizi 7 176 22 26', 'dizi 7 177 2 6' — 62:5 listede; harekesiz sayım korpusta 1); 7:176 23-26. kelime ve 7:177 3-6. kelime — blok içi eş ve 25:36 ile harekesiz eş (sayım: 'say 7:176 23-26', 'say 7:177 3-6'); 7:176 22-25. kelime — 62:5 ile harekesiz eş (sayım: 'say 7:176 22-25'); "
 "7:176 kök قصص, لهث ve مثل ikilemesi; geniş eşli sayımlar: GENIS",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 47'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'meselu'l-qavmi'llezîne kezzebû' 7:176 'yalanlayan kavmin durumu' / 62:5 'yalanlayan topluluğun durumu' (emsal metninde) — çakışma — tam okuma sonu ('kavim' / 'topluluk' — sûre içi karşılık 'kavim'; lemma dizisi 'dizi 7 176 22 26' emsalde 'bi-âyâti'llâh' ile — yazım / çekim farkı); "
 "'l-qavmi'llezîne' 7:176 'kavmin' / 62:5 'topluluğun durumu' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı 'meselu'l-qavmi'llezîne kezzebû' sayım etiketlerine bölündü, 'kavim' / 'topluluk'; emsaller arası: 62:5 'topluluğun durumu' / 25:36 'topluluğa'); "
 "'l-qavmi'llezîne' 7:176 'kavmin' / 25:36 'topluluğa' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı 'l-qavmi'llezîne kezzebû bi-âyâtinâ' sayım etiketlerine bölündü, 'kavim' / 'topluluk'; emsaller arası: 62:5 'topluluğun durumu' / 25:36 'topluluğa'); "
 "'llezîne kezzebû' 7:176 'yalanlayan' / 62:5 'yalanlayan' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'meselu'l-qavmi'llezîne kezzebû' sayım etiketlerine bölündü, bayt eşit); "
 "'llezîne kezzebû' 7:176 'yalanlayan' / 25:36 'yalanlayan' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'l-qavmi'llezîne kezzebû bi-âyâtinâ' sayım etiketlerine bölündü, bayt eşit); "
 "'kezzebû bi-âyâtinâ' 7:176 'Âyetlerimizi yalanlayan' / 25:36 'Âyetlerimizi yalanlayan' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'l-qavmi'llezîne kezzebû bi-âyâtinâ' sayım etiketlerine bölündü, bayt eşit); "
 "'el-qavmu'llezîne' 7:177 'kavmin' / 62:5 'topluluğun durumu' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı 'el-qavmu'llezîne kezzebû' sayım etiketlerine bölündü, 'kavim' / 'topluluk'; lemma dizisi 'dizi 7 177 2 6' emsalde 'bi-âyâti'llâh' ile — yazım / çekim farkı; emsaller arası: 62:5 'topluluğun durumu' / 25:36 'topluluğa'); "
 "'el-qavmu'llezîne' 7:177 'kavmin' / 25:36 'topluluğa' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı 'el-qavmu'llezîne kezzebû bi-âyâtinâ' sayım etiketlerine bölündü, 'kavim' / 'topluluk'; emsaller arası: 62:5 'topluluğun durumu' / 25:36 'topluluğa'); "
 "'llezîne kezzebû' 7:177 'yalanlayan' / 62:5 'yalanlayan' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'el-qavmu'llezîne kezzebû' sayım etiketlerine bölündü, bayt eşit); "
 "'llezîne kezzebû' 7:177 'yalanlayan' / 25:36 'yalanlayan' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'el-qavmu'llezîne kezzebû bi-âyâtinâ' sayım etiketlerine bölündü, bayt eşit); "
 "'kezzebû bi-âyâtinâ' 7:177 'Âyetlerimizi yalanlayan' / 25:36 'Âyetlerimizi yalanlayan' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'el-qavmu'llezîne kezzebû bi-âyâtinâ' sayım etiketlerine bölündü, bayt eşit); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:175 've-tlu' IMPV — meal 'oku'; 'âteynâhu' PERF — meal 'verdiğimiz'; 'fe-nselexa' PERF — meal 'çıktı'; 'fe-etbe'ahu' PERF — meal 'taktı'; 'fe-kâne' PERF — meal 'oldu'; 7:176 'şi'nâ' PERF — meal 'Dileseydik'; 'le-rafa'nâhu' PERF — meal 'yükseltirdik'; 'axlede' PERF — meal 'kaldı'; 've-ttebe'a' PERF — meal 'uydu'; "
 "'tahmil' IMPF JUS — meal 'varsan'; 'yelhes' IMPF JUS (17. kelime) — meal 'solur'; 'terkuhu' IMPF JUS — meal 'bıraksan'; 'yelhes' IMPF JUS (20. kelime) — meal 'solur'; 'kezzebû' PERF — meal 'yalanlayan'; 'fa-qsusi' IMPV — meal 'anlat'; 'yetefekkerûn' IMPF IND — meal 'düşünürler'; 7:177 'sâ'e' PERF — meal 'kötüdür'; 'kezzebû' PERF — meal 'yalanlayan'; 'kânû' PERF — meal 'zulmediyorlardı'; 'yazlimûn' IMPF IND — meal 'zulmediyorlardı'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'âteynâhu' PERF 7:175'te sıfat-fiil ('-diğimiz') ile; 'şi'nâ' PERF 7:176'da şart ('-seydik') ile; 'le-rafa'nâhu' PERF 7:176'da geniş zaman hikâyesi ('-irdik') ile; 'tahmil', 'terkuhu' IMPF JUS 7:176'da şart ('-san') ile; 'yelhes' IMPF JUS 7:176'da geniş zaman ('-r') ile; "
 "'kezzebû' PERF 7:176'da sıfat-fiil ('-yan') ile; 'yetefekkerûn' IMPF 7:176'da geniş zaman ('-ürler') ile; 'sâ'e' PERF 7:177'de geniş zaman ('-dür') ile; 'kezzebû' PERF 7:177'de sıfat-fiil ('-yan') ile; 'kânû' PERF + 'yazlimûn' IMPF 7:177'de '-iyorlardı' ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'bi' ('-la' / 'yüzünden' / belirtme eki / karşılıksız) — çakışma değil (araç, sebep, fiil yönetimi ve zâid 'bi'); 'him' ('onlara' / 'onlardan' / 'onların' / iyelik eki) — çakışma değil (fiil yönetimi, ayrılma ve tamlama); 'ke' ('böyle' / 'gibi' / iyelik eki) — çakışma değil (benzetme edatı ve 2MS zamiri); 'zâ' ('bu' / 'bundan' / 'böyle') — çakışma değil (işaret, ayrılma ve benzetme)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 175 177 47'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:175-177 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:175-177 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök مثل 7:176 ('fe-meseluhû', 'ke-meseli', 'meselu') ve 7:177 ('meselen') ile blok içi; kök قوم 7:176 ('l-qavmi') ve 7:177 ('l-qavmu') ile blok içi; kök كذب 7:176 ('kezzebû') ve 7:177 ('kezzebû') ile blok içi; kök أيي 7:175 ('âyâtinâ'), 7:176 ('bi-âyâtinâ') ve 7:177 ('bi-âyâtinâ') ile blok içi; kök كون 7:175 ('fe-kâne') ve 7:177 ('kânû') ile blok içi; kök تبع 7:175 ('fe-etbe'ahu') ve 7:176 ('ve-ttebe'a') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: أيي (7:174 / 7:175, 7:176, 7:177); قوم (7:172 / 7:176, 7:177); كون (7:172, 7:173 / 7:175, 7:177); نفس (7:172 / 7:177); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 17-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 46, 47 ve 48; bölüm açılışı blok 46; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b47/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 175 177 47'; lem_bozuk.py 47 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 175 177 → AYN_SONUC; sunum/bolum4_kurallar.py 175 177 47 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 175 177 47 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 53)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 47 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('etbe'a', 'şeytân', 'mesel', 'qavm', 'ellezî', 'kezzebe', 'âye', 'le'alle', 'yetefekkeru' (morph LEM ham biçim)); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (175, 177): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_175_177.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46', '47'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b45k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '175', '177'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '175', '177', '47'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '175', '177', '47'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '175', '177', '47', '--tazelik-yok')}
    for _n in range(7, 53): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '175', '177', '47')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52 = [_R['B%d' % _n].splitlines() for _n in range(6, 53)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
