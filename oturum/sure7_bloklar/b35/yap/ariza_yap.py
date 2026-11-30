# sûre 7 blok 35 (7:138-141) ARIZA oluşturucu — bölüm 13-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b35/olcum.txt'
os.environ['SAY2'] = '/home/claude/b35/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b34.txt', encoding='utf-8').read() + ']'))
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
 ('7:139', "'mâ kâne 'amile'", 4, 'say 7:139 8-10', "harekesiz 'mâ kânû ya'melûn' (8-10. kelime); biçim öğesi 'mâ' / 'bi-mâ' önek (lemma dizisi sûre içi 5, nakarat3 4 — ölçüm ham kalıbı 'bi' önekli eşi ayırıyor)", ('dizi 7 139 8 10', "mâ kâne 'amile", '8-10', 'biçim farkı (dizi 7 139 8 10): 7:43 fiil çekimi, zamir eki, önek; 7:118 yazım eş; basılmamış eş yazım eş; basılmamış eş yazım eş; öneksiz eş koşusu (dizi 7 139 8 10): 7:43 → önek kesilmiş sûre içi 1; 7:118 → önek kesilmiş sûre içi 4; basılmamış eş → önek kesilmiş sûre içi 4; basılmamış eş → önek kesilmiş sûre içi 4')),
 ('7:141', "'qutillu ibn yestahyî nisâ''", 2, 'say 7:141 9-12', "harekesiz 'yuqattilûne ebnâ'ekum ve yestahyûne nisâ'ekum' (9-12. kelime)", ('dizi 7 141 9 12', "qutillu ibn yestahyî nisâ'", '9-12', 'biçim farkı (dizi 7 141 9 12): 7:127 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 141 9 12): 7:127 → önek kesilmiş sûre içi 1')),
 ('7:141', "'yesûmu sû' 'azâb'", 2, 'say 7:141 6-8', "harekesiz 'yesûmûnekum sû'e'l-'azâbi' (6-8. kelime)", ('dizi 7 141 6 8', "yesûmu sû' 'azâb", '6-8', 'biçim farkı (dizi 7 141 6 8): basılmamış eş fiil çekimi, zamir eki')),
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

VF_YAZI = {138: {1: "'ve câveznâ'", 2: "'bi-benî'", 5: "'fe-etev'", 11: "'lehum'", 15: "'lenâ'", 17: "'kemâ'", 18: "'lehum'"}, 139: {6: "'fîhi'", 7: "'ve bâtılun'"}, 140: {2: "'e-ğayra'", 6: "'ve huve'"}, 141: {1: "'ve iz'", 11: "'ve yestahyûne'", 13: "'ve fî'"}}
sys.path.insert(0, '/home/claude/b35/yap')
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
open('/home/claude/b35/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '35')
BLOKLAR = [str(i) for i in range(1, 36)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '35', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b35/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '138', '141', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b35/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b35/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '138', '141', '35').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_138_141.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:138', '7:139', '7:140', '7:141'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_138_141.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(138, 142))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:141 'iz' ('ve iz' 1. kelime — morph T, zaman); 7:141 kök سوأ ('sû'e' 7. kelime — kötülük); 7:141 kök قتل ('yuqattilûne' 9. kelime — öldürme); 7:141 kök عظم (''azîm' 18. kelime — büyüklük): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '138', '141', '35')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b35/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 36)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(138, 142))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b35/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b35/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol fail\+muhatap\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK4 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[3]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 137, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta sunum/yasakli.sh IZIN'e ('ariza_7_138_141.txt', 'ilk, evvel') çifti — bölüm 10 denetimi kuralı 10: kök anlamı araç çıktısı aynen (7:141 'âl' kökü أول gloss taraması); bölüm 12 kapanışında sunum/bolum48_kurallar.py (kural 1-5) eklendi, sunum/geriye_donuk.py ve mutasyon_sina buna göre güncellendi — önceki commit'te, kapanış mutasyon sınaması 507 / 507; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 609",
 "geriye dönük koşu (sûre 7 bölüm 12 kapanışı, komut 'python3 sunum/geriye_donuk.py b34k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 138 141 35'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:138-141 esmâ yok; 7:140 lafız (3. kelime); 7:138, 7:139 ve 7:141 lafız yok; 7:141 Rab (17. kelime); 7:138, 7:139 ve 7:140 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 138 141 35'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(138, 142)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 138 141 35'): KALAN_P",
 "ölçüm aktör: 7:138 adlı İsrâil (3. kelime, mecrur) ve Mûsâ (13. kelime, fail+muhatap); 7:141 adlı Firavun (5. kelime, mecrur); 7:139 ve 7:140 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:138 emir, nida — IMPV 1 'ic'al' (14.), VOC 1 'yâ mûsâ' (13.); 7:139 haber — kip yok, biçim DIKKAT; 7:140 soru — INTG 1 'e-ğayra' (2.); 7:141 haber — kip yok",
 "morph SUB ('kemâ' 7:138 17.), ACC ('innekum' 7:138 21., 'inne' 7:139 1.), ATT ve DEM ('hâ'ulâ'i' 7:139 2.), REL ('mâ' 7:139 4. ve 8.), CIRC ('ve huve' 7:140 6.), T ('ve iz' 7:141 1.), DEM, DIST ve ADDR ('zâlikum' 7:141 14.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:140 ★ (kaynak allah, z=1,69); 7:138, 7:139 ve 7:141 yıldız yok",
 "fâsıla: 7:137 ن → 7:138 ن (" + _F[0] + ") → 7:139 ن (" + _F[1] + ") → 7:140 ن (" + _F[2] + ") → 7:141 م (" + _F[3] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:138 10:90 (emsal olarak basıldı), okunmuş 1 ayet; 7:139 11:16 (emsal olarak basıldı); 7:140 6:14, 6:164 (basılmış), okunmuş 1 ayet; 7:141 2:49, 14:6 (emsal olarak basıldı), okunmamış 1 ayet (sûre içi 1); ölçüm esit2 7:141 → 2:49 (oran 0,9518, kademe YAKIN)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:139 'mâ kâne 'amile' süzgeç GEÇER; 7:141 'qutillu ibn yestahyî nisâ'' süzgeç GEÇER, 'yesûmu sû' 'azâb' süzgeç GEÇMEZ; 7:138 ve 7:140 nakarat3 kalıbı yok; sûre içi eşler — okunmamış 4 ayet (sûre içi 4)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:138 adlı 'isrâ'île' (3.), 'mûsâ' (13.); konuşan 1P ('ve câveznâ'), 3MP ('fe-etev', 'qâlû' — gönderge 'bi-benî' 2. kelime; 'ya'kufûne' — gönderge 'qavmin' 7. kelime; ek 'lehum'), söz içi muhatap 2MS ('ic'al'), söz içi konuşan 1P eki ('lenâ'), 3MS ('qâle' — gönderge 'mûsâ' 13. kelime), söz içi muhatap 2MP ('techelûn'; ek 'innekum'); "
 "7:139 söz içi 3MP ('kânû', 'ya'melûn' — gönderge 'hâ'ulâ'i' 2. kelime; zamir 'hum'), söz içi 3MS eki ('fîhi' — gönderge 'mâ' 4. kelime); "
 "7:140 3MS ('qâle' — gönderge 7:138 13. kelime), söz içi konuşan 1S ('ebğîkum'), söz içi muhatap 2MP eki ('ebğîkum', 'faddalekum'), söz içi 3MS ('faddalekum' — gönderge 'llâhi' 3. kelime; zamir 'huve'); "
 "7:141 adlı 'fir'avne' (5.); konuşan 1P ('enceynâkum'), muhatap 2MP eki ('enceynâkum', 'yesûmûnekum', 'ebnâ'ekum', 'nisâ'ekum', 'rabbikum'), 3MP ('yesûmûnekum', 'yuqattilûne', 've yestahyûne' — gönderge 'âli' 4. kelime)",
 "7:138-141 gönderge zinciri: 7:138 3MP göndergesi 'bi-benî' ve 'qavmin'; 7:139 3MP göndergesi 'hâ'ulâ'i'; 7:140 'qâle' göndergesi 7:138 'mûsâ'; 7:141 3MP göndergesi 'âli' (okuma)",
 "edilgen: 7:139 'mutebberun' (3. kelime; II. bab edilgen ortaç — isim); 7:138-141 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:138 söz içi 13-19. kelime ('qâlû' 12. kelime ardından; 19. kelimede kapanır), söz içi 21-23. kelime ('qâle' 20. kelime ardından; ayet sonunda kapanmıyor); 7:139 söz sürüyor (7:138 21. kelimeden; 1-10. kelime; 10. kelimede kapanır); 7:140 söz içi 2-9. kelime ('qâle' 1. kelime ardından; 9. kelimede kapanır); 7:141 söz yok (hitap — konuşan 1P); "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 138 141 35' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:138 've câveznâ' (1.) CONJ, 'fe-etev' (5.) REM; 7:139 've bâtılun' (7.) CONJ; 7:140 've huve' (6.) CIRC; 7:141 've iz' (1.) REM, 've yestahyûne' (11.) CONJ, 've fî' (13.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:138 ◈K بحر ('l-bahra' 4. kelime — K1); 7:141 ◈B حيي ('yestahyûne' 11. kelime — B4); 7:139 ve 7:140 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 138 141 35'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 4 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:138 (10:90), 7:139 (11:16), 7:140 (yok), 7:141 (2:49, 14:6); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:138 أله ×2, قول ×2, قوم ×2; 7:140 أله ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:138 bölüm açılışı, söz açılır, söz kapanır, söz açılır, muhatap 2MS, muhatap geçişi 2MS → 2MP, şahıs geçişi yok, edim geçişi haber → emir, nida; 7:139 söz kapanır, şahıs geçişi yok, edim geçişi emir, nida → haber; "
 "7:140 söz açılır, söz kapanır, şahıs geçişi yok, edim geçişi haber → soru; 7:141 şahıs sayısında toplam farkı (2MP 5 · 3. şahıs 6 — kelime başına 5 / 3; ölçüm baskın 3), şahıs geçişi yok, edim geçişi soru → haber; ölçüm iltifât 7:138-141 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:138 'ic'al lenâ ilâhen kemâ lehum âlihetun' — emir, fayda tümleci, nesne ve benzetme edatlı isim cümlesi (morph IMPV + P + N + P + SUB + P + N); 7:140 'e-ğayra'llâhi ebğîkum ilâhen' — soru edatıyla öne alınmış istisna ismi ve muzâri (morph INTG + N + PN + IMPF + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:138 1-4. kelime — 10:90 ile harekesiz eş, 7:138 ile açılıyor (sayım: 'say 7:138 1-4'); 7:139 7-10. kelime — 11:16 ile harekesiz eş (sayım: 'say 7:139 7-10'); 7:139 6-10. kelime — 11:16 ile lemma dizisi eşi (sayım: 'dizi 7 139 6 10'); 7:141 10-18. kelime — 2:49 ve 14:6 ile lemma dizisi eşi (sayım: 'dizi 7 141 10 18'); "
 "7:138 kök أله, قول ve قوم ikilemesi; 7:140 kök أله ikilemesi; geniş eşli sayımlar: 'say 7:139 8-10'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 35'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'ve câveznâ bi-benî isrâ'île'l-bahra' 7:138 'İsrâiloğullarını denizden geçirdik' / 10:90 'İsrâiloğullarını denizden geçirdik' (emsal metninde) — çakışma değil; "
 "'ve bâtılun mâ kânû ya'melûn' 7:139 've işlemekte oldukları şey geçersizdir' / 11:16 've işlemekte oldukları şey geçersizdir' (emsal metninde) — çakışma değil; "
 "'mâ kânû ya'melûn' 7:139 'işlemekte oldukları şey' / 11:16 'işlemekte oldukları şey' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "'ve yestahyûne nisâ'ekum' 7:141 've kadınlarınızı sağ bırakıyorlardı' / 2:49 'kadınlarınızı sağ bırakıyorlardı' (emsal metninde) — çakışma — tam okuma sonu (atıf 've' karşılığı emsalde virgül); "
 "'ve yestahyûne nisâ'ekum' 7:141 've kadınlarınızı sağ bırakıyorlardı' / 14:6 'kadınlarınızı sağ bırakıyorlardı' (emsal metninde) — çakışma — tam okuma sonu (atıf 've' karşılığı emsalde virgül); "
 "'ve fî zâlikum' 7:141 'Bunda' / 2:49 'Bunda' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "'ve fî zâlikum' 7:141 'Bunda' / 14:6 'Bunda' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:138 've câveznâ' PERF — meal 'geçirdik'; 'fe-etev' PERF — meal 'vardılar'; 'ya'kufûne' IMPF IND — meal 'kapanıp duran'; 'qâlû' PERF — meal 'Dediler'; 'ic'al' IMPV — meal 'kıl'; 'qâle' PERF — meal 'Dedi'; 'techelûn' IMPF IND — meal 'cahillik eden'; "
 "7:139 'kânû' PERF ('mâ' ile) — meal 'oldukları'; 'ya'melûn' IMPF IND — meal 'işlemekte'; 7:140 'qâle' PERF — meal 'Dedi'; 'ebğîkum' IMPF IND ('e' ile) — meal 'arayayım'; 'faddalekum' PERF ('ve' CIRC ile) — meal 'kılmışken'; "
 "7:141 'enceynâkum' PERF ('iz' ile) — meal 'kurtarmıştık'; 'yesûmûnekum' IMPF IND — meal 'tattırıyor'; 'yuqattilûne' IMPF IND — meal 'öldürüyor'; 've yestahyûne' IMPF IND — meal 'sağ bırakıyorlardı'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ya'kufûne' IMPF 7:138'de sıfat-fiil ('-an') ile; 'techelûn' IMPF 7:138'de sıfat-fiil ('-en') ile; 'kânû' PERF 7:139'da sıfat-fiil ('-dukları') ile; 'ya'melûn' IMPF 7:139'da isim-fiil ('-mekte') ile; 'ebğîkum' IMPF 7:140'ta istek kipi ('-ayım') ile; 'faddalekum' PERF 7:140'ta zarf-fiil ('-mışken') ile; "
 "'enceynâkum' PERF 7:141'de miş'li geçmiş ('-mıştık') ile; 'yesûmûnekum', 'yuqattilûne', 've yestahyûne' IMPF 7:141'de geçmişte süreklilik ('-ıyor', '-üyor', '-ıyorlardı') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): bölüm açılışı — eş edatlar bu blokta",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 138 141 35'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:138-141 tarayıcı vermedi (cipa_tarama7_adaylari.json) — anlatı, söz ve hitap, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:138-141 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök أله 7:138 ('ilâhen', 'âlihetun') ve 7:140 ('llâhi', 'ilâhen') ile bölüm içi; kök قول 7:138 ('qâlû', 'qâle') ve 7:140 ('qâle') ile bölüm içi; kök بني 7:138 ('bi-benî') ve 7:141 ('ebnâ'ekum') ile bölüm içi; bölümün önceki bloklarıyla ortak kökler: yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 13-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 35, 36 ve 37; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b35/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 138 141 35'; lem_bozuk.py 35 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 138 141 → AYN_SONUC; sunum/bolum4_kurallar.py 138 141 35 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 138 141 35 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 49)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 35 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('câveze', 'bunayy' (morph LEM ham biçim), 'isrâ'îl', 'bahr', 'bâtıl', 'mâ', 'kâne', ''amile', 'yesûmu' (morph LEM ham biçim), 'sû'', ''azâb', 'qutillu' (morph LEM ham biçim), 'ibn', 'yestahyî' (morph LEM ham biçim), 'nisâ'', 'fî', 'zâ', 'belâ'', 'min', 'rabb', ''azîm'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]


def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (138, 141): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_138_141.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b34k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '138', '141'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '138', '141', '35'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '138', '141', '35'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '138', '141', '35', '--tazelik-yok')}
    for _n in range(7, 49): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '138', '141', '35')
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
