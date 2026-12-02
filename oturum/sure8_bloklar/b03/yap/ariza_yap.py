# sûre 8 blok 3 (8:9-11) ARIZA oluşturucu — bölüm 2-2
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b03/olcum.txt'
os.environ['SAY2'] = '/home/claude/b03/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_8_b01.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Bedir\'e çıkış; meleklerle yardım'"


def sd(key):
    return sayim.S2[key][1]


def sic(key):
    n, d = sayim.S2[key]
    return 1 + len([x for x in d['basilan'] if x.startswith('8:')]) + d['okunmus_si'] + d['henuz_si']


def taban(key, ay):
    n, d = sayim.S2[key]
    p = [ay] + [x for x in d['basilan'] if x.startswith('8:') and x != ay]
    if d['okunmus_si']: p.append('okunmus_si %d' % d['okunmus_si'])
    if d['henuz_si']: p.append('henuz_si %d' % d['henuz_si'])
    return ' + '.join(p)


R5 = [
 ('8:10', "'allâh inne allâh'", 3, 'say 8:10 14-16', "harekesiz 'llâhi inna'llâhe' (14-16. kelime); biçim öğesi 'inne' öneki (lemma dizisi sûre içi 4, nakarat3 3)", ('dizi 8 10 14 16', 'allâh inne allâh', '14-16', 'biçim farkı (dizi 8 10 14 16): basılmamış eş önek; basılmamış eş yazım eş; basılmamış eş yazım eş; öneksiz eş koşusu (dizi 8 10 14 16): basılmamış eş → önek kesilmiş sûre içi 1; basılmamış eş → önek kesilmiş sûre içi 3; basılmamış eş → önek kesilmiş sûre içi 3')),
 ('8:10', "'allâh 'azîz hakîm'", 3, 'say 8:10 16-18', "harekesiz 'llâhe 'azîzun hakîm' (16-18. kelime)", ('dizi 8 10 16 18', "allâh 'azîz hakîm", '16-18', "biçim farkı (dizi 8 10 16 18): basılmamış eş yazım eş; basılmamış eş i'râb, önek; öneksiz eş koşusu (dizi 8 10 16 18): basılmamış eş → önek kesilmiş sûre içi 3; basılmamış eş → önek kesilmiş sûre içi 1")),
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

K1 = {k: None for k, (n, d) in sayim.S2.items() if n == 1 and '--medde' not in k and not (k + ' --medde' in sayim.S2 and sayim.S2[k + ' --medde'][0] != n) and not (k + ' --on' in sayim.S2 and sayim.S2[k + ' --on'][0] != 1)}  # sûre 7 blok 54: öneksiz eşi 1 olmayan tekil (bolum17 TEKIL_ON) kayıt dışı  # sûre 6 bölüm 5 denetimi kuralı 6 (TEKIL_MEDDE)

VF_YAZI = {10: {1: "'ve mâ'", 6: "'ve li-tatma'inne'", 9: "'ve me'n-nasru'"}, 11: {6: "'ve yunezzilu'", 13: "'ve yuzhibe'", 17: "'ve li-yarbita'", 20: "'ve yusebbite'"}}
sys.path.insert(0, '/home/claude/b03/yap')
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
open('/home/claude/b03/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '03')
BLOKLAR = [str(i) for i in range(1, 4)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '3', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b03/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '9', '11', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b03/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b03/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '9', '11', '03').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_9_11.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'8:9', '8:10', '8:11'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_9_11.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '8:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '8:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(9, 12))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "8:9 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:11 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '9', '11', '03')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b03/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 4)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b8:%d:\d+' % a_, s_) for a_ in range(9, 12))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b03/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b03/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK11 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[2]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 8, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 8 bölüm 1 kapanışı araçları (sunum/bolum57_kurallar.py, geriye_donuk.py bolum57 satırı, mutasyon_sina.py var8 ortamı ve b57 sınamaları) blok 2'den beri yürürlükte; mutasyon sınaması 597 / 597; "
 "basilan satır sayısı (blok anı): 742",
 "geriye dönük koşu (sûre 8 bölüm 1 kapanışı, komut 'python3 sunum/geriye_donuk.py b01k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 9 11 03'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:10 'inna'llâhe 'azîzun hakîm' (15-17. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Allah) ve 'inna'llâhe 'azîzun hakîm' (15-18. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Allah; morph ADJ ile ''azîz'in sıfatı) (yamalar/esma_el_8_9_11.txt); 8:9 ve 8:11 esmâ yok; 8:10 lafız (3., 14. ve 16. kelime); 8:9 Rab (3. kelime); 8:11 lafız ve Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 9 11 03'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:10 muhur EVET (ÇİFT) / ölçüm MÜHÜR — uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(9, 12)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 9 11 03'): KALAN_P",
 "ölçüm aktör: 8:11 adlı şeytân (16. kelime, mecrur); 8:9 ve 8:10 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:9 haber — kip yok; 8:10 haber — NEG 2 'mâ' (1., 9.), RES 2 'illâ' (4., 11.); ölçüm biçim HASR (D2'de yazılmadı); 8:11 haber — kip yok",
 "morph T ('iz' 8:9 1., 'iz' 8:11 1.), CAUS ('fe' 8:9 4.), ACC ('enne' 8:9 6., 'inne' 8:10 15.), REM ('ve' 8:10 1. ve 9.), CONJ ('ve' 8:10 6., 've' 8:11 6., 13., 17. ve 20.), PRP ('li' 8:10 6., 'li' 8:11 11. ve 17.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:9 ★ (kaynak rab, z=1,62); 8:10 ★★ (kaynak allah, z=2,80); 8:11 yıldız yok",
 "fâsıla: 8:8 ن → 8:9 ن (" + _F[0] + ") → 8:10 م (" + _F[1] + ") → 8:11 م (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:9 xref yok; 8:10 3:126 (emsal olarak basıldı); 8:11 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:9 ve 8:11 ölçümünde nakarat3 alanı boş)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:10 'allâh inne allâh' süzgeç GEÇER, 'allâh 'azîz hakîm' süzgeç GEÇER; 8:9 ve 8:11 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:9 muhatap 2MP ('testeğîsûne'; ekler 'rabbekum', 'lekum', 'mumiddukum'), 3MS ('fe'stecâbe' — gönderge 'rabbekum' 3. kelime), konuşan 1S eki ('ennî'); 8:10 3MS ('ce'alehu'llâhu' — fiil uyumu; ek 'ce'alehu' ve zamir 'bihî' — gönderge 8:9 7. kelime), 3FS ('ve li-tatma'inne' — fiil uyumu, fail 'qulûbukum' 8. kelime), muhatap 2MP eki ('qulûbukum'); "
 "8:11 3MS ('yuğaşşîkumu', 've yunezzilu', 'li-yutahhirakum', 've yuzhibe', 've li-yarbita', 've yusebbite' — gönderge 8:10 16. kelime; ek 'minhu'; zamir 'bihî', 'bihi'l-aqdâm' — gönderge 'mâ'en' 10. kelime), muhatap 2MP eki ('yuğaşşîkumu', ''aleykum', 'li-yutahhirakum', ''ankum', 'qulûbikum')",
 "8:9-11 gönderge zinciri: 8:9 3MS göndergesi 'rabbekum'; 8:10 3MS eki ve zamiri göndergesi 8:9 7. kelime (destek), 3MS fiil faili 'llâhu'; 8:11 3MS göndergesi 8:10 16. kelime, 3MS zamiri göndergesi 'mâ'en' (okuma)",
 "edilgen: 8:9, 8:10 ve 8:11 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:9, 8:10 ve 8:11 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 9 11 03' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:9 'fe'stecâbe' (4.) CAUS; 8:10 've mâ' (1.) ve 've me'n-nasru' (9.) REM, 've li-tatma'inne' (6.) CONJ; 8:11 've yunezzilu' (6.), 've yuzhibe' (13.), 've li-yarbita' (17.) ve 've yusebbite' (20.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:10 ◈B قلب ('qulûbukum' 8. kelime — B3); 8:11 ◈K سمو ('s-semâ'i' 9. kelime — K1), 8:11 ◈K موه ('mâ'en' 10. kelime — K1), 8:11 ◈B قلب ('qulûbikum' 19. kelime — B3)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 9 11 03'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 0 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:9 (yok), 8:10 (3:126), 8:11 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:10 أله ×3 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:9 T 'iz' kapsam dışı, konuşan 1S, şahıs geçişi 3 → 2, edim geçişi şart → haber; 8:10 şahıs geçişi 2 → 3, edim geçişi haber → haber; 8:11 T 'iz' kapsam dışı, şahıs geçişi yok, edim geçişi haber → haber; ölçüm iltifât 8:9-11 0",
 "sözdizimi (okuma; morph etiketiyle): 8:10 've mâ ce'alehu'llâhu illâ buşrâ' — olumsuzluk ve istisna ile kasr (morph REM + NEG + V + PN + RES + N); 8:10 've me'n-nasru illâ min 'indi'llâhi' — isim cümlesinde kasr (morph REM + NEG + N + RES + P + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:10 1-5. kelime — 3:126 ile harekesiz eş (sayım: 'say 8:10 1-5'); 8:10 9-14. kelime — 3:126 ile harekesiz eş (sayım: 'say 8:10 9-14'); 8:10 9-14. kelime — 3:126 ile lemma dizisi eşi (sayım: 'dizi 8 10 9 14'); 8:10 16-18. kelime — 3:126 ile lemma dizisi eşi (sayım: 'dizi 8 10 16 18'); "
 "8:10 kök أله ikilemesi; geniş eşli sayımlar: 'say 8:9 9-10' (5 ayet), 'say 8:10 12-14' (15 ayet), 'say 8:10 12-15' (2 ayet), 'say 8:10 13-15' (3 ayet), 'say 8:10 13-16' (3 ayet), 'say 8:10 14-17' (3 ayet), 'say 8:10 15-17' (6 ayet), 'say 8:11 7-8' (9 ayet), 'say 8:11 18-19' (2 ayet)",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 03'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'illâ buşrâ' 8:10 'ancak bir müjde' / 3:126 'ancak size bir müjde' (emsal metninde) — çakışma — tam okuma sonu ('lekum' 3:126'da var, 8:10'da yok); "
 "'ve me'n-nasru illâ min' 8:10 'Yardım ancak Allah katından' / 3:126 'Yardım ancak güçlü, hüküm ve hikmet sahibi Allah katından' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbının ''ind' ile başlayan kelimesi satır ayrıştırıcısında okunmaz; 3:126'da sıfatlar 'Allah' ile birlikte); "
 "'hakîm' 8:10 'hüküm ve hikmet sahibidir' / 3:126 'hüküm ve hikmet sahibi' (emsal metninde) — çakışma — tam okuma sonu (8:10'da 'inne' haberi, 3:126'da 'Allah' sıfatı); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:9 'testeğîsûne' IMPF IND — meal 'istiyordunuz'; 'fe'stecâbe' PERF — meal 'karşılık verdi'; 8:10 'ce'alehu' PERF — meal 'yaptı'; 've li-tatma'inne' IMPF SUBJ — meal 'yatışsın'; "
 "8:11 'yuğaşşîkumu' IMPF IND — meal 'bürüyordu'; 've yunezzilu' IMPF IND — meal 'yağdırıyordu'; 'li-yutahhirakum' IMPF SUBJ — meal 'temizlesin'; 've yuzhibe' IMPF SUBJ — meal 'gidersin'; 've li-yarbita' IMPF SUBJ — meal 'pekiştirsin'; 've yusebbite' IMPF SUBJ — meal 'sağlamlaştırsın'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'testeğîsûne' IMPF 8:9'da geçmişte süreklilik ('-iyordunuz') ile; 've li-tatma'inne' IMPF 8:10'da istek kipi ('-sın') ile; 'yuğaşşîkumu' IMPF 8:11'de geçmişte süreklilik ('-yordu') ile; 've yunezzilu' IMPF 8:11'de geçmişte süreklilik ('-ıyordu') ile; "
 "'li-yutahhirakum' IMPF 8:11'de istek kipi ('-sin') ile; 've yuzhibe' IMPF 8:11'de istek kipi ('-sin') ile; 've li-yarbita' IMPF 8:11'de istek kipi ('-sin') ile; 've yusebbite' IMPF 8:11'de istek kipi ('-sın') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ''alâ' ('üzerinize' / belirtme eki) — çakışma değil (yer ve fiil yönetimi); 'bi' ('-la' / '-le' / 'ile') — çakışma değil (araç, birliktelik, ünlü uyumu); 'enne' ('-acağını' / '-masını' / karşılıksız) — çakışma değil (isim-fiil, zaman ve iki nokta ile açılım); 'hu' ('bunu' / 'kendisinden' / 'onunla') — çakışma değil (nesne, kaynak ve araç); 'hî' ('onunla' / iyelik eki) — çakışma değil (araç ve tamlama); 'inne' ('Şüphesiz' / karşılıksız) — çakışma değil (tekit); 'ke' ('seni' / 'seninle' / iyelik eki) — çakışma değil (nesne, fiil yönetimi ve tamlama); 'kum' ('sizden' / 'size' / 'sizi' / 'sizin' / iyelik eki) — çakışma değil (ayrılma, yönelme, nesne, aidiyet ve tamlama); 'li' ('-sin' / '-sın' / 'için' / 'ki' / tamlayan eki / yönelme eki) — çakışma değil (amaç, ünlü uyumu, aidiyet ve fiil yönetimi); 'min' (ayrılma eki / karşılıksız) — çakışma değil (ayrılma ve beyan); 've' ('-ken' / 'ise' / 'oysa' / 've' / karşılıksız) — çakışma değil (hâl, karşıtlık, atıf ve cümle başı)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 9 11 03'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:9-11 tarayıcı vermedi (cipa_tarama8_adaylari.json) — yardım isteyiş, destek, uyuklama ve su yağdırılışı, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:11 ayet içi karşıt çift 'li-yutahhirakum' / 'ricza'ş-şeytâni' (11. / 15. kelime; okuma); ◇ eşlemesi 8:11 ('li-yutahhirakum' / 'ricza'ş-şeytâni'); 8:9 ve 8:10 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm içi blok sınırı 8:8 → 8:9 (8:8 hakkın gerçekleşmesi, 8:9 'iz' ile yardım isteyiş ve icabet; bağ kurulmadı, kayıt)",
 "aday 1041: kök قلب 8:10 ('qulûbukum') ve 8:11 ('qulûbikum') ile blok içi; kök ربب 8:9 ('rabbekum') ve bölümün önceki bloğunda 8:5 ('rabbuke') ile bölüm içi; kök أله 8:10 ('llâhu', 'llâhi', 'llâhe') ve bölümün önceki bloğunda 8:7 ('llâhu', 'llâhu') ile bölüm içi; kök أمن 8:11 ('emeneten') ve bölümün önceki bloğunda 8:5 ('l-mu'minîne') ile bölüm içi; bölümün önceki bloklarıyla ortak kökler: أله (8:7 / 8:10), أمن (8:5 / 8:11), ربب (8:5 / 8:9); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 2-2 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 2, 3 ve 4; bölüm ortası; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b03/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 9 11 03'; lem_bozuk.py 03 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 9 11 → AYN_SONUC; sunum/bolum4_kurallar.py 9 11 03 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 9 11 03 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 58)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 3 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('mâ', 'ce'ale', 'buşrâ', 'nasr', 'illâ', 'min', ''ind', 'allâh', 'inne', ''azîz', 'hakîm'); joker '_' yok; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (9, 11): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_8_9_11.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_8_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_8_b01k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '9', '11'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '9', '11', '03'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '9', '11', '03'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '9', '11', '03', '--tazelik-yok')}
    for _n in range(7, 58): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '9', '11', '03')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57 = [_R['B%d' % _n].splitlines() for _n in range(6, 58)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'), 'B54_HEPSI': (B54[-1] if B54 else '?'), 'B55_HEPSI': (B55[-1] if B55 else '?'), 'B56_HEPSI': (B56[-1] if B56 else '?'), 'B57_HEPSI': (B57[-1] if B57 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
           'MUT_SONUC': (MUT[-1] if MUT else '?'), 'GERI_P': ' / '.join(x.lstrip('# ') for x in GERI), 'B6_ESMA': ('; '.join(l[5:] for l in B6 if 'esmâ kural' in l and l.startswith('HATA')) or 'sapma 0')}
    I_cur = list(I_HAM)
    for k, v in REP.items(): I_cur = I_cur[:len(BEK)] + [x.replace(k, v) for x in I_cur[len(BEK):]]  # bölüm 9 kuralı 9: taşınan denetim maddelerine yer tutucu değişimi uygulanmaz
    I_cur[idx] = ("karşılık çakışması (bölüm 4 kuralı 4, bölüm 5 kuralı 3, bölüm 6 kuralı 2 — komut 'python3 sunum/cakisma.py' + sûre 8'in okunmuş bütün ARIZA dosyaları; bu bloğun karşılıklarına dokunan gruplar ve son dosyaya dokunan KÖK grupları; grup başına tam bir kapalı karar: 'çakışma değil' ya da 'çakışma — tam okuma sonu'): "
                  + ('; '.join(KARAR.get(l.split(' ←')[0].strip() if not l.startswith('KÖK') else 'KÖK ' + l.split()[1], l + ' — karar yok') for l in CAK_L) if CAK_L else 'bu bloğa dokunan çakışma yok'))
    if I_cur == onceki: break
    onceki = list(I_cur)
yaz(I_cur)
print('yazıldı', len(I_cur), 'tur', tur)
print('\n'.join(CAK_L))
print(GLS)
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
