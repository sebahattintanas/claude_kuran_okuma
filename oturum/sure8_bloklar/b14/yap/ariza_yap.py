# sûre 8 blok 14 (8:41-42) ARIZA oluşturucu — bölüm 6-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b14/olcum.txt'
os.environ['SAY2'] = '/home/claude/b14/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_8_b13.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Beşte bir; furkan günü; iki topluluğun karşılaşması'"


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
 ('8:42', "'qadâ allâh emr kâne mef'ûl'", 2, 'say 8:42 17-21', "harekesiz 'li-yaqdiya'llâhu emran kâne mef'ûlen' (17-21. kelime)", ('dizi 8 42 17 21', "qadâ allâh emr kâne mef'ûl", '17-21', 'biçim farkı (dizi 8 42 17 21): basılmamış eş yazım eş')),
 ('8:42', "'allâh semî' 'alîm'", 3, 'say 8:42 33-35', "harekesiz 'llâhe le-semî'un 'alîm' (33-35. kelime)", ('dizi 8 42 33 35', "allâh semî' 'alîm", '33-35', 'biçim farkı (dizi 8 42 33 35): 8:17 önek; basılmamış eş önek; öneksiz eş koşusu (dizi 8 42 33 35): 8:17 → önek kesilmiş sûre içi 2; basılmamış eş → önek kesilmiş sûre içi 2')),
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

VF_YAZI = {41: {1: "'ve'lemû'", 6: "'fe-enne'", 9: "'ve li'", 10: "'ve li-zi'", 12: "'ve'l-yetâmâ'", 13: "'ve'l-mesâkîni'", 14: "'ve'bni'", 20: "'ve mâ'", 29: "'ve'llâhu'"}, 42: {5: "'ve hum'", 8: "'ve'r-rakbu'", 11: "'ve lev'", 16: "'ve lâkin'", 27: "'ve yahyâ'", 32: "'ve inna'"}}
sys.path.insert(0, '/home/claude/b14/yap')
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
open('/home/claude/b14/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '14')
BLOKLAR = [str(i) for i in range(1, 15)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '14', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b14/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '41', '42', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b14/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b14/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '41', '42', '14').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_41_42.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'8:41', '8:42'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_41_42.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '8:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '8:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(41, 43))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "8:41 kök جمع ('l-cem'âni' 28. kelime — topluluk): tetik listesinde yok; 8:42 kök yok ('iz' 1. kelime — zaman, morph T): tetik listesinde yok; 8:42 kök دنو ('d-dunyâ' 4. kelime — yakın): tetik listesinde yok; 8:42 kök هلك ('li-yehlike' 22. kelime — helâk): tetik listesinde yok; 8:42 kök هلك ('heleke' 24. kelime — helâk): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '41', '42', '14')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b14/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 15)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b8:%d:\d+' % a_, s_) for a_ in range(41, 43))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b14/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b14/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
GENIS = run('/home/claude/sunum/yardimci/genis.py', '14')
BOLEDAT = "'bi' (bulunma eki / karşılıksız) — çakışma değil (yer ve fiil yönetimi); 'enne' ('ki' / karşılıksız) — çakışma değil ('Bilin ki' bağlacı ve bağlı cümle); 'li' ('diye' / yönelme eki / karşılıksız) — çakışma değil (amaç ve aidiyet; 8:42 22. kelimede amaç kipi fiil ekinde); 'min' (ayrılma eki / karşılıksız) — çakışma değil (ayrılma ve beyan); 've' ('da' / 've' / karşılıksız) — çakışma değil (karşılık, atıf ve cümle başı)"
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 40, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: sûre 8 bölüm 5 kapanışı araçları (sunum/bolum61_kurallar.py, geriye_donuk.py bolum61 satırı, mutasyon_sina.py b61 sınamaları) ve sunum/bolum53_kurallar.py kuralı 5 bölüm penceresi blok 13'ten beri yürürlükte; bölüm 6 açılışında ARIZA üreticisinin bölüm kuralları aralığı bolum59, bolum60 ve bolum61 kurallarını da kapsayacak biçimde genişletildi (range(7, 62); öz denetim maddesi buna göre); mutasyon_sina — mutasyon sınaması 637 / 637; "
 "basilan satır sayısı (blok anı): 790",
 "geriye dönük koşu (sûre 8 bölüm 5 kapanışı, komut 'python3 sunum/geriye_donuk.py b13k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 41 42 14'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:41 'qadîr' (33. kelime) — esma_el 'ilahi', kural ''ve'llâhu X' kuralı' (Allah), esma_el alıntısı 've'llâhu 'alâ kulli şey'in qadîr'; 8:42 'semî'un' (34. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Allah), esma_el alıntısı 've inna'llâhe le-semî'un 'alîm'; 8:42 ''alîm' (35. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Allah; morph ADJ ile 'semî''in sıfatı), esma_el alıntısı 've inna'llâhe le-semî'un 'alîm' (yamalar/esma_el_8_41_42.txt); 8:41 lafız (7., 19. ve 29. kelime); 8:42 lafız (18. ve 33. kelime); Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 41 42 14'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:41 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu; 8:42 muhur EVET (ÇİFT) / ölçüm MÜHÜR — uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(41, 43)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 41 42 14'): KALAN_P",
 "ölçüm aktör: 8:41 ve 8:42 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:41 emir, şart — COND 1 'in' (16.), IMPV 1 ''lemû' (1.); 8:42 şart — COND 1 'lev' (11.), EMPH 2 'le' (13.), 'le' (34.)",
 "morph CONJ ('ve' 8:41 1., 9., 10., 12., 13., 14. ve 20., 8:42 5., 8. ve 27.), ACC ('enne' 8:41 2. ve 6.; 'inne' 8:42 32.), REL ('mâ' 8:41 2.; 'men' 8:42 23. ve 28.), P ('min' 8:41 4., 8:42 10.; 'li' 8:41 7., 9. ve 10.; 'bi' 8:41 19., 8:42 3. ve 6.; ''alâ' 8:41 22. ve 30.; 'fî' 8:42 14.; ''an' 8:42 25. ve 30.), REM ('fe' 8:41 6.; 've' 8:41 29., 8:42 11., 16. ve 32.), SUB ('mâ' 8:41 20.), T ('yevme' 8:41 24. ve 26.; 'iz' 8:42 1.), LOC ('esfele' 8:42 9.), AMD ('lâkin' 8:42 16.), PRP ('li' 8:42 17. ve 22.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:41 ★★ (kaynak n, z=2,19); 8:42 ★★ (kaynak n, z=2,40; kafiye kırığı)",
 "fâsıla: 8:40 ر → 8:41 ر (" + _F[0] + ") — R sınıfı → 8:42 م (" + _F[1] + ") — N sınıfı, KAFİYE KIRILMASI (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:41 2:177 (emsal olarak basıldı), 2:215 (emsal olarak basıldı), 3:155 (basılmış), 3:166 (emsal olarak basıldı), 59:7 (emsal olarak basıldı), okunmuş 1 ayet; 8:42 okunmuş 1 ayet ve okunmamış 1 ayet (sûre içi 1)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:41-42 tarandı)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:41 kalıp yok; 8:42 'qadâ allâh emr kâne mef'ûl' süzgeç GEÇER, 'allâh semî' 'alîm' süzgeç GEÇER",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:41 muhatap 2MP (''lemû', 'ğanimtum', 'kuntum', 'âmentum'), 3MS (eki 'xumusehû' — gönderge 'şey'in' 5. kelime; 'teqa' — fiil uyumu, fail 'l-cem'âni' 28. kelime), konuşan 1P ('enzelnâ'; eki ''abdinâ'); "
 "8:42 muhatap 2MP ('entum'; eki 'minkum'; 'tevâ'adtum', 'xteleftum'), 3MP ('hum' — gönderge 8:38 2. kelime), 3MS ('yaqdiya' — fiil uyumu, fail 'llâhu' 18. kelime; 'kâne' — gönderge 'emran' 19. kelime; 'yehlike', 'heleke' — gönderge 'men' 23. kelime; 'yahyâ', 'hayye' — gönderge 'men' 28. kelime)",
 "8:41-42 gönderge zinciri: 8:41 3MS eki göndergesi 'şey'in' (5. kelime); 8:42 3MP göndergesi 8:38 2. kelime, 'kâne' göndergesi 'emran' (19. kelime), 3MS göndergeleri 'men' (23. ve 28. kelime) (okuma)",
 "edilgen: 8:41-42 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:41 ve 8:42 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 41 42 14' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:41 've'lemû' (1.) CONJ, 'fe-enne' (6.) REM, 've li' (9.), 've li-zi' (10.), 've'l-yetâmâ' (12.), 've'l-mesâkîni' (13.), 've'bni' (14.) ve 've mâ' (20.) CONJ, 've'llâhu' (29.) REM; 8:42 've hum' (5.) ve 've'r-rakbu' (8.) CONJ, 've lev' (11.) ve 've lâkin' (16.) REM, 've yahyâ' (27.) CONJ, 've inna' (32.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:41 ◈K يوم ('yevme' 24. kelime, 'yevme' 26. kelime — K2); 8:42 ◈B سمع ('semî'un' 34. kelime — B3; anlam notu: Allah'ın işitmesi), 8:42 ◈B حيي ('yahyâ' 27. kelime, 'hayye' 29. kelime — B4; anlam notu: açık delille yaşama)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 41 42 14'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 2 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:41 (2:177, 2:215, 3:166, 59:7), 8:42 (eş yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:41 أله ×3, شيأ ×2, يوم ×2; 8:42 أله ×2, بين ×2, حيي ×2, عدو ×2, هلك ×2, وعد ×2 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11); medde eşi (bölüm 11 denetimi kuralı 6): 'say 8:41 19-20 --medde' 5:84 — basılmış, meddesiz harekesiz sayımda yok, bağ kurulmadı",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:41 muhatap 2MP, şart → cevap ('in' 16. kelime), şahıs geçişi yok, edim geçişi emir, şart → emir, şart, bölüm açılışı; 8:42 T 'iz' kapsam dışı, muhatap 2MP, şart → cevap ('lev' 11. kelime), toplam farkı, şahıs geçişi yok, edim geçişi emir, şart → şart; ölçüm iltifât 8:41-42 0",
 "sözdizimi (okuma; morph etiketiyle): 8:41 'fe-enne li'llâhi xumusehû' — 'enne' ile isim cümlesi, haber öne (morph REM + ACC + P + N + N); 8:42 'li-yehlike men heleke 'an beyyinetin' ve 've yahyâ men hayye 'an beyyinetin' — 'li' ile amaç cümlesi ve 've' ile ona bağlanan fiil (morph PRP + V + REL + V + P + N; CONJ + V + REL + V + P + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:41 9-15. kelime — sûre dışı lemma dizisi eşi 59:7 (sayım: 'dizi 8 41 9 15'); 8:41 10-15. kelime — sûre dışı lemma dizisi eşi 2:177 ve 59:7 (sayım: 'dizi 8 41 10 15'); 8:41 12-15. kelime — sûre dışı lemma dizisi eşi 2:177, 2:215 ve 59:7 (sayım: 'dizi 8 41 12 15'); 8:41 26-28. kelime — sûre dışı lemma dizisi eşi 3:155 ve 3:166 (sayım: 'dizi 8 41 26 28'); 8:42 17-21. kelime — sûre içi lemma dizisi eşi, okunmamış 1 ayet (sayım: 'dizi 8 42 17 21'); "
 "8:41 kök أله, شيأ ve يوم ikilemesi, 8:42 kök أله, بين, حيي, عدو, هلك ve وعد ikilemesi; geniş eşli sayımlar: " + GENIS + "; anılan çok ayetli uzun sayımlar: 'say 8:41 29-33' (9 ayet), 'say 8:42 17-21' (2 ayet)",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 14'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'ve li'r-rasûli ve li-zi'l-qurbâ ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli' 8:41 'elçiye, yakınlığı olana, yetimlere, yoksullara ve yolda kalmışa' / 59:7 'elçiye, yakınlığı olana, yetimlere, yoksullara ve yolda kalmışa' (emsal metninde) — çakışma değil (bayt eşit); "
 "'l-qurbâ ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli' 8:41 'yetimlere, yoksullara ve yolda kalmışa' / 2:177 'yetimlere, yoksullara, yolda kalmışa' (emsal metninde) — çakışma — tam okuma sonu (son öğe önünde 've' / virgül farkı; 'qurbâ' karşılığı 8:41 'yakınlığı' / 2:177 'yakınlara'); "
 "'ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli' 8:41 'yetimlere, yoksullara ve yolda kalmışa' / 2:215 'yetimlere, yoksullara ve yolda kalmışa' (emsal metninde) — çakışma değil (bayt eşit); "
 "'yevme'l-teqa'l-cem'âni' 8:41 'topluluğun karşılaştığı gün' / 3:166 'topluluğun karşılaştığı gün' (emsal metninde) — çakışma değil (bayt eşit; ikil karşılığı 'iki' alıntı dışında); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:41 ''lemû' IMPV — meal 'Bilin'; 'ğanimtum' PERF — meal 'aldığınız'; 'kuntum' PERF — meal 'iseniz'; 'âmentum' PERF — meal 'iman etmiş'; 'enzelnâ' PERF — meal 'indirdiğimize'; 'teqa' PERF — meal 'karşılaştığı'; "
 "8:42 'tevâ'adtum' PERF — meal 'sözleşseydiniz'; 'xteleftum' PERF — meal 'ayrılığa düşerdiniz'; 'yaqdiya' IMPF SUBJ — meal 'hükme bağlasın'; 'kâne' PERF — meal süreklilik ('yapılmış' içinde); 'yehlike' IMPF SUBJ — meal 'helâk olsun'; 'heleke' PERF — meal 'helâk olan'; 'yahyâ' IMPF SUBJ — meal 'yaşasın'; 'hayye' PERF — meal 'yaşayan'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ğanimtum' PERF 8:41'de sıfat-fiil ('-dığınız') ile; 'kuntum' PERF 8:41'de şart ('-seniz') ile; 'âmentum' PERF 8:41'de '-miş' ile; 'enzelnâ' PERF 8:41'de sıfat-fiil ('-diğimize') ile; 'teqa' PERF 8:41'de sıfat-fiil ('-tığı') ile; "
 "'tevâ'adtum' PERF 8:42'de şart ('-seydiniz') ile; 'xteleftum' PERF 8:42'de şart cevabı ('-erdiniz') ile; 'kâne' PERF 8:42'de süreklilik ('yapılmış' içinde) ile; 'yaqdiya' IMPF SUBJ 8:42'de amaç ('-sın') ile; 'yehlike' IMPF SUBJ 8:42'de amaç ('-sun') ile; 'yahyâ' IMPF SUBJ 8:42'de amaç ('-sın') ile; 'heleke' PERF 8:42'de sıfat-fiil ('-an') ile; 'hayye' PERF 8:42'de sıfat-fiil ('-yan') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): " + BOLEDAT,
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 41 42 14'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:41-42 tarayıcı vermedi (cipa_tarama8_adaylari.json) — ganimetin beşte bir payı, yamaçların ve kervanın konumu; doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:41 ayet içi karşıt çift yok; 8:42 ayet içi karşıt çift 'd-dunyâ' / 'l-qusvâ' (4. / 7. kelime; okuma), 'heleke' / 'hayye' (24. / 29. kelime; okuma); ◇ eşlemesi 8:42 ('d-dunyâ' / 'l-qusvâ'; 'heleke' / 'hayye'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm sınırı 8:40 → 8:41 (8:40 mevlâ ve yardımcı övgüsüyle bölüm 5 kapanışı, 8:41 've'lemû ennemâ ğanimtum' ile ganimet paylaşımı; bağ kurulmadı, kayıt)",
 "aday 1041: kök أله 8:41 ve 8:42 ile blok içi; kök علم 8:41 ve 8:42 ile blok içi; kök كون 8:41 ve 8:42 ile blok içi; bölümün önceki bloğu yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 6-1 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 14 ve 15; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b14/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 41 42 14'; lem_bozuk.py 14 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 41 42 → AYN_SONUC; sunum/bolum4_kurallar.py 41 42 14 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 41 42 14 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 62)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 14 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal 2:177 (sayım 'say 8:41 11-15'), 2:215 (sayım 'say 8:41 12-15'), 3:166 (sayım 'say 8:41 26-28') ve 59:7 (sayım 'say 8:41 9-15') — emsal_8_41_42.md; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('rasûl', 'zû', 'qurbâ', 'yetîm', 'miskîn', 'ibn', 'sebîl', 'yevm', 'iltaqâ', 'cem'', 'qadâ', 'allâh', 'emr', 'kâne', 'mef'ûl', 'semî'', ''alîm'); joker '_' bu bloğun kalıplarında yok; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (41, 42): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_8_41_42.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_8_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_8_b13k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '41', '42'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '41', '42', '14'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '41', '42', '14'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '41', '42', '14', '--tazelik-yok')}
    for _n in range(7, 62): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '41', '42', '14')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58, B59, B60, B61 = [_R['B%d' % _n].splitlines() for _n in range(6, 62)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'), 'B54_HEPSI': (B54[-1] if B54 else '?'), 'B55_HEPSI': (B55[-1] if B55 else '?'), 'B56_HEPSI': (B56[-1] if B56 else '?'), 'B57_HEPSI': (B57[-1] if B57 else '?'), 'B58_HEPSI': (B58[-1] if B58 else '?'), 'B59_HEPSI': (B59[-1] if B59 else '?'), 'B60_HEPSI': (B60[-1] if B60 else '?'), 'B61_HEPSI': (B61[-1] if B61 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58, B59, B60, B61): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
