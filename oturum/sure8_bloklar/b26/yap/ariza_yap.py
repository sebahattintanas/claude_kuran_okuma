# sûre 8 blok 26 (8:72-73) ARIZA oluşturucu — bölüm 10-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b26/olcum.txt'
os.environ['SAY2'] = '/home/claude/b26/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_8_b25.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Hicret, cihad ve velâyet'"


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
 ('8:72', "'fî sebîl allâh _ âvâ nasara _'", 2, 'say 8:72 8-14', "harekesiz 'fî sebîli'llâhi ve'llezîne âvev ve nasarû ulâ'ike' (8-14. kelime)", ('dizi 8 72 8 14', 'fî sebîl allâh ellezî âvâ nasara zâ', '8-14', 'biçim farkı (dizi 8 72 8 14): basılmamış eş yazım eş')),
 ('8:72', "'allâh _ 'amile basîr'", 2, 'say 8:72 42-45', "harekesiz 've'llâhu bi-mâ ta'melûne basîr' (42-45. kelime)", ('dizi 8 72 42 45', "allâh mâ 'amile basîr", '42-45', "biçim farkı (dizi 8 72 42 45): 8:39 fiil çekimi, i'râb, zamir eki, önek; öneksiz eş koşusu (dizi 8 72 42 45): 8:39 → önek kesilmiş sûre içi 1")),
 ('8:72', "'allâh _ 'amile'", 3, 'say 8:72 42-44', "harekesiz 've'llâhu bi-mâ ta'melûne' (42-44. kelime)", ('dizi 8 72 42 44', "allâh mâ 'amile", '42-44', "biçim farkı (dizi 8 72 42 44): 8:39 fiil çekimi, i'râb, zamir eki, önek; 8:47 fiil çekimi, zamir eki; öneksiz eş koşusu (dizi 8 72 42 44): 8:39 → önek kesilmiş sûre içi 2; 8:47 → önek kesilmiş sûre içi 1")),
 ('8:72', "'fî sebîl allâh'", 3, 'say 8:72 8-10', "harekesiz 'fî sebîli'llâhi' (8-10. kelime)", ('dizi 8 72 8 10', 'fî sebîl allâh', '8-10', 'biçim farkı (dizi 8 72 8 10): 8:60 yazım eş; basılmamış eş yazım eş')),
 ('8:72', "'âmene hâcera câhede'", 2, 'say 8:72 3-5', "harekesiz 'âmenû ve hâcerû ve câhedû' (3-5. kelime)", ('dizi 8 72 3 5', 'âmene hâcera câhede', '3-5', 'biçim farkı (dizi 8 72 3 5): basılmamış eş yazım eş')),
 ('8:72', "'ba'd veliyy ba'd'", 2, 'say 8:72 15-17', "harekesiz 'ba'duhum evliyâ'u ba'din' (15-17. kelime)", ('dizi 8 72 15 17', "ba'd veliyy ba'd", '15-17', 'biçim farkı (dizi 8 72 15 17): 8:73 yazım eş')),
 ('8:73', "'ba'd veliyy ba'd'", 2, 'say 8:73 3-5', "harekesiz 'ba'duhum evliyâ'u ba'din' (3-5. kelime)", ('dizi 8 73 3 5', "ba'd veliyy ba'd", '3-5', 'biçim farkı (dizi 8 73 3 5): 8:72 yazım eş')),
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

VF_YAZI = {72: {4: "'ve hâcerû'", 5: "'ve câhedû'", 7: "'ve enfusihim'", 11: "'ve'llezîne'", 13: "'ve nasarû'", 18: "'ve'llezîne'", 20: "'ve lem'", 30: "'ve ini'", 34: "'fe-'aleykumu'", 40: "'ve beynehum'", 42: "'ve'llâhu'"}, 73: {1: "'ve'llezîne'", 12: "'ve fesâdun'"}}
sys.path.insert(0, '/home/claude/b26/yap')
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
open('/home/claude/b26/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '26')
BLOKLAR = [str(i) for i in range(1, 27)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '26', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b26/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '72', '73', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b26/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b26/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '72', '73', '26').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_72_73.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'8:72', '8:73'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_72_73.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '8:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '8:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(72, 74))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "8:72 kök نفس ('enfusihim' 7. kelime — can): tetik listesinde yok; 8:72 kök ولي ('evliyâ'u' 16. kelime — veli): tetik listesinde yok; 8:72 kök ولي ('velâyetihim' 25. kelime — velâyet): tetik listesinde yok; 8:73 kök ولي ('evliyâ'u' 4. kelime — veli): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '72', '73', '26')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b26/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 27)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b8:%d:\d+' % a_, s_) for a_ in range(72, 74))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b26/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b26/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
GENIS = run('/home/claude/sunum/yardimci/genis.py', '26')
BOLEDAT = "''alâ' ('düşer' / 'karşı') — çakışma değil (yükümlülük ve aleyhte tümleç); 'bi' (araç eki / karşılıksız) — çakışma değil (araç ve fiil yönetimi); 'ellezî' ('-enler' / '-yenler') — çakışma değil (kaynaştırma ünsüzü); 'fî' ('konusunda' / bulunma eki) — çakışma değil (konu ve yer); 'hum' ('onlar' / iyelik eki / tamlayan eki) — çakışma değil (tamlayan zamiri, iyelik ve ad tamlayanı); 'him' ('onlar' / iyelik eki) — çakışma değil (tamlayan zamiri ve iyelik); 'in' ('-lerse' / '-sanız') — çakışma değil (şahıs eki); 'min' (ayrılma eki / karşılıksız) — çakışma değil (ayrılma ve zâid); 'mâ' ('yok' / karşılıksız) — çakışma değil (NEG olumsuz ve REL sıfat-fiille karşılanınca); 've' ('ve' / 'ile' / 'de' / birliktelik eki / karşılıksız) — çakışma değil (atıf, birliktelik atfı, başlangıç ve cümle başı)"
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 71, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: sunum/bolum55_kurallar.py kural 3 — başlık deseni madde başına bağlandı ve es_edat başlığı olmayan edatta (ayrı morph etiketleriyle 1 + 1 geçiş: NEG 'mâ' / REL 'mâ') karşılıklar bölüm seg kalemlerinde aranıyor (sûre 8 bölüm 9 kapanış denetimi bulgusu 4; yanlış isabet daraltıldı, kural değişmedi; sunum/mutasyon_sina.py'ye iki sınama eklendi); sûre 8 bölüm 9 kapanışı araçları (sunum/bolum65_kurallar.py, geriye_donuk.py bolum65 satırı, mutasyon_sina.py b65 sınamaları) kapanış commit'inde; ARIZA üreticisinin bölüm kuralları aralığı bu blokta bolum65'i kapsayacak biçimde genişledi (range(7, 66)); mutasyon_sina — mutasyon sınaması MUT_SONUC",
 "basilan satır sayısı (blok anı): 852",
 "geriye dönük koşu (sûre 8 bölüm 9 kapanışı, komut 'python3 sunum/geriye_donuk.py b25k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 72 73 26'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:72 'evliyâ'u' (16. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (iman edenlerin velileri), esma_el alıntısı 'ba'duhum evliyâ'u ba'din'; 8:72 'basîr' (45. kelime) — esma_el 'ilahi', kural ''ve'llâhu X' kuralı' (Allah), esma_el alıntısı 've'llâhu bi-mâ ta'melûne basîr'; 8:73 'evliyâ'u' (4. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (inkâr edenlerin velileri), esma_el alıntısı 'ba'duhum evliyâ'u ba'din'; 8:73 'kebîr' (13. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (bozgunun sıfatı), esma_el alıntısı 've fesâdun kebîr' (yamalar/esma_el_8_72_73.txt); 8:72 lafız (10. ve 42. kelime); 8:73 lafız yok; Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 72 73 26'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:72 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı (muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); 8:73 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı (muhur_el hayır — ölçümle uyuşuyor)): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(72, 74)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 72 73 26'): KALAN_P",
 "ölçüm aktör: 8:72 ve 8:73 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:72 şart — COND 1 'in' (30.), NEG 2 'lem' (20.), 'mâ' (22.); 8:73 şart — COND 1 'in' (6.), NEG 1 'lâ' (6.)",
 "morph ACC ('inne' 8:72 1.), REL ('llezîne' 8:72 2., 11. ve 18., 8:73 1.; 'mâ' 8:72 43.), CONJ ('ve' 8:72 4., 5., 7., 11., 13., 18., 20. ve 40., 8:73 12.), P ('bi' 8:72 6. ve 43.; 'fî' 8:72 8. ve 32., 8:73 10.; 'li' 8:72 23.; 'min' 8:72 24. ve 26.; 'hattâ' 8:72 28.; ''alâ' 8:72 34. ve 37.), REM ('ve' 8:72 30. ve 42., 8:73 1.), RSLT ('fe' 8:72 34.), EXP ('illâ' 8:72 36.), LOC ('beyn' 8:72 39. ve 40.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:72 ★★★ (kaynak n, z=3,46); 8:73 yıldız yok",
 "fâsıla: 8:71 م → 8:72 ر (" + _F[0] + ") — R sınıfı → 8:73 ر (" + _F[1] + ") — R sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:72 9:20 (emsal olarak basıldı), 4:92 (emsal olarak basıldı), 49:15 (emsal olarak basıldı), okunmuş 6 ayet, henüz okunmamış 1 ayet (sûre içi 1); 8:73 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:72-73 tarandı)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:72 'fî sebîl allâh _ âvâ nasara _' süzgeç GEÇER, 'allâh _ 'amile basîr' süzgeç GEÇER, 'allâh _ 'amile' süzgeç GEÇER, 'fî sebîl allâh' süzgeç GEÇER, 'âmene hâcera câhede' süzgeç GEÇMEZ, 'ba'd veliyy ba'd' süzgeç GEÇMEZ; 8:73 'ba'd veliyy ba'd' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:72 3MP ('âmenû', 've hâcerû', 've câhedû' — gönderge 'llezîne' 2. kelime; 'âvev', 've nasarû' — gönderge 've'llezîne' 11. kelime; 'âmenû', 'yuhâcirû', 'yuhâcirû', 'stensarûkum' — gönderge 've'llezîne' 18. kelime), muhatap 2MP ('ta'melûne'), 3MP eki ('bi-emvâlihim', 've enfusihim' — gönderge 'llezîne' 2. kelime; 'ba'duhum' — gönderge 'ulâ'ike' 14. kelime; 'velâyetihim' — gönderge 've'llezîne' 18. kelime; 've beynehum' — sayı uyumsuz, gönderge 'qavmin' 38. kelime), muhatap 2MP zamiri ('lekum'), muhatap 2MP eki ('stensarûkum', 'fe-'aleykumu', 'beynekum'); "
 "8:73 3MP ('keferû' — gönderge 've'llezîne' 1. kelime), muhatap 2MP ('tef'alûhu'), 3FS ('tekun' — fiil uyumu, fail 9. kelime), 3MP eki ('ba'duhum' — gönderge 've'llezîne' 1. kelime), 3MS eki ('tef'alûhu' — tartışmalı, gönderge 8:72 35. kelime)",
 "8:72-73 gönderge zinciri: 8:72 'âmenû', 've hâcerû', 've câhedû', 'bi-emvâlihim' ve 've enfusihim' göndergesi 'llezîne' (2. kelime), 'âvev' ve 've nasarû' göndergesi 've'llezîne' (11. kelime), 'ba'duhum' göndergesi 'ulâ'ike' (14. kelime; iki ism-i mevsûlü toplayan işaret), 'âmenû' (19. kelime), 'yuhâcirû', 'stensarûkum' ve 'velâyetihim' göndergesi 've'llezîne' (18. kelime), 've beynehum' göndergesi 'qavmin' (38. kelime); 8:73 'keferû' ve 'ba'duhum' göndergesi 've'llezîne' (1. kelime), 'tef'alûhu' ekinin göndergesi 8:72 35. kelime (okuma)",
 "edilgen: 8:72 ve 8:73 edilgen fiil yok (ölçüm EDİLGEN alanı yok)",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:72 ve 8:73 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 72 73 26' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:72 've hâcerû' (4.), 've câhedû' (5.), 've enfusihim' (7.), 've'llezîne' (11.), 've nasarû' (13.), 've'llezîne' (18.), 've lem' (20.) ve 've beynehum' (40.) CONJ, 've ini' (30.) ve 've'llâhu' (42.) REM, 'fe-'aleykumu' (34.) RSLT; 8:73 've'llezîne' (1.) REM, 've fesâdun' (12.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:72 ◈B بصر ('basîr' 45. kelime — B3; anlam notu: Allah yaptıklarınızı görendir); 8:73 ◈K أرض ('l-ardi' 11. kelime — K1)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 72 73 26'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 2 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:72 (9:20, 49:15, 4:92), 8:73 (eş yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:72 أله ×2, أمن ×2, بعض ×2, بين ×2, نصر ×3, هجر ×3, ولي ×2; 8:73 بعض ×2 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); ayetler arası kalıp 'ba'duhum evliyâ'u ba'din' (8:72, 8:73) — lemma dizisi 'dizi 8 72 15 17' / 'dizi 8 73 3 5'; "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:72 şart → cevap ('in' 30. kelime), muhatap 2MP, muhatap geçişi 2MS → 2MP, şahıs geçişi yok, edim geçişi şart → şart, bölüm açılışı; 8:73 şart → cevap ('in' 6. kelime), muhatap 2MP, şahıs geçişi yok, edim geçişi şart → şart; ölçüm iltifât 8:72-73 0",
 "sözdizimi (okuma; morph etiketiyle): 8:72 'inne'llezîne âmenû … ulâ'ike ba'duhum evliyâ'u ba'din' — 'inne' ismi iki ism-i mevsûl, haberi işaret zamirli isim cümlesi (morph ACC + REL; CONJ + REL; DEM); 've'llezîne âmenû ve lem yuhâcirû mâ lekum' — mübteda ve olumsuz haber cümlesi (morph CONJ + REL; NEG + P); 've ini'stensarûkum … fe-'aleykumu'n-nasru' — şart ve isim cümlesi cevabı (morph REM + COND + V PERF; RSLT + P); 8:73 'illâ tef'alûhu tekun fitnetun' — olumsuz şart ve cezimli cevap (morph COND + NEG + V; V JUS)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:72 2-5. kelime — sûre dışı eş 9:20 ('say 8:72 2-5'); 8:72 5-10. kelime — sûre dışı eş 49:15 ('say 8:72 5-10'); 8:72 38-41. kelime — sûre dışı basılmış eş 4:92 ('say 8:72 38-41'); 8:72 15-17. kelime — blok içi eş 8:73 ('say 8:72 15-17' / 'say 8:73 3-5'); 8:72 8-14. kelime — henüz okunmamış sûre içi eş ('say 8:72 8-14'); "
 "8:72 kök أله, أمن, بعض, بين, نصر, هجر ve ولي ikilemesi; 8:73 kök بعض ikilemesi; geniş eşli koşular: " + (GENIS or 'yok'),
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 26'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'llezîne âmenû ve hâcerû' 8:72 'İman edip hicret eden' / 9:20 'İman edip hicret eden' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — çoğul eki 8:72'de sondaki fiilde, emsalde bu sözcükte; 'say 8:72 2-5' emsali); 've câhedû' 8:72 'cihad edenler' / 9:20 'cihad edenler' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — tümleç sırası emsalde fiilden sonra; 'say 8:72 2-5' emsali); 'fî sebîli'llâhi' 8:72 'Allah yolunda' / 9:20 'Allah yolunda' (emsal metninde) — çakışma değil (bayt eşit; 'say 8:72 8-10' emsali); "
 "'bi-emvâlihim ve enfusihim fî sebîli'llâhi' 8:72 'mallarıyla ve canlarıyla Allah yolunda' / 49:15 'mallarıyla ve canlarıyla Allah yolunda' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — fiil karşılığı ayrı notta; 'say 8:72 5-10' emsali); 'câhedû' 49:15 fiil satırı yok (emsal fiil karşılığı 'çaba gösterenlerdir' bloğun 'cihad et-' gövdesini taşımıyor; tam okuma sonu); "
 "'beynekum ve beynehum mîsâqun' 8:72 'sizinle aralarında antlaşma bulunan' / 4:92 'sizinle aralarında antlaşma bulunan' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — ad karşılığı tam kalıp satırında; 'say 8:72 38-41' emsali); 'qavmin beynekum ve beynehum mîsâqun' 8:72 'sizinle aralarında antlaşma bulunan bir kavme' / 4:92 'sizinle aralarında antlaşma bulunan bir topluluktansa' (emsal metninde) — çakışma — tam okuma sonu (ad karşılığı 'kavim' / 'topluluk' ve hâl eki; 'say 8:72 38-41' emsali); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:72 'âmenû' PERF (3. kelime) — meal 'İman edip'; 've hâcerû' PERF — meal 'hicret eden'; 've câhedû' PERF — meal 'cihad edenler'; 'âvev' PERF — meal 'barındırıp'; 've nasarû' PERF — meal 'yardım edenler'; 'âmenû' PERF (19. kelime) — meal 'İman edip'; 'yuhâcirû' IMPF JUS (21. kelime) — meal 'hicret etmeyenlere'; 'yuhâcirû' IMPF SUBJ (29. kelime) — meal 'hicret edinceye'; 'stensarûkum' PERF — meal 'yardım isterlerse'; 'ta'melûne' IMPF — meal 'yaptıklarınızı'; "
 "8:73 'keferû' PERF — meal 'İnkâr edenlerin'; 'tef'alûhu' IMPF SUBJ — meal 'yapmazsanız'; 'tekun' IMPF JUS — meal 'olur'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'âmenû' PERF 8:72'de (3. ve 19. kelime) zarf-fiil ('-ip') ile; 've hâcerû' PERF 8:72'de sıfat-fiil ('-en') ile; 've câhedû' PERF 8:72'de sıfat-fiil ('-enler') ile; 'âvev' PERF 8:72'de zarf-fiil ('-ıp') ile; 've nasarû' PERF 8:72'de sıfat-fiil ('-enler') ile; 'yuhâcirû' IMPF JUS 8:72'de (21. kelime) sıfat-fiil olumsuzu ('-me-', '-yenler') ile; 'yuhâcirû' IMPF SUBJ 8:72'de (29. kelime) zarf-fiil ('-inceye') ile; 'stensarûkum' PERF 8:72'de şart ('-lerse') ile; 'ta'melûne' IMPF 8:72'de sıfat-fiil ('-tıklarınızı') ile; 'keferû' PERF 8:73'te sıfat-fiil ('-enler') ile; 'tef'alûhu' IMPF SUBJ 8:73'te olumsuz şart ('-maz-', '-sanız') ile; 'tekun' IMPF JUS 8:73'te geniş zaman ('-ur') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): " + BOLEDAT,
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 72 73 26'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:72 tarayıcı vermedi; 8:73 tarayıcı adayı (kök أرض; A_şart) çıpa değil — toplumsal sonuç (cipa_tarama8_adaylari.json); doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:73 ayet içi karşıt çift yok; 8:72 ayet içi karşıt çift 've hâcerû' / 've lem yuhâcirû' (4. / 20-21. kelime; okuma); ◇ eşlemesi 8:72 ('ve hâcerû' / 've lem yuhâcirû'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm sınırı 8:71 → 8:72 (8:71 esirlerin hıyaneti ve 've'llâhu 'alîmun hakîm' ile bölüm 9 kapanışı, 8:72 'inne'llezîne âmenû ve hâcerû' ile bölüm 10 açılışı; bağ kurulmadı, kayıt)",
 "aday 1041: kök بعض 8:72 ve 8:73 ile blok içi; kök ولي 8:72 ve 8:73 ile blok içi; bölüm açılışı — bölümün önceki bloğu yok; okuma",
 "bölüm: " + BOL + " bölümü, bölüm 10-1 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 26 ve 27; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b26/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 72 73 26'; lem_bozuk.py 26 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 72 73 → AYN_SONUC; sunum/bolum4_kurallar.py 72 73 26 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 72 73 26 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 66)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 26 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal 9:20 (sayım 'say 8:72 2-5'), 49:15 (sayım 'say 8:72 5-10') ve 4:92 (sayım 'say 8:72 38-41') — emsal_8_72_73.md; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('inne', 'ellezî', 'âmene', 'hâcera', 'câhede', 'bi', 'mâl', 'nefs', 'fî', 'sebîl', 'allâh', 'âvâ', 'nasara', 'zâ', 'ba'd', 'veliyy', 'lem', 'mâ', 'li', 'min', 'velâye', 'şey'', 'hattâ', 'in', 'istensara', 'dîn', ''alâ', 'nasr', 'illâ', 'qavm', 'beyn', 'mîsâq', ''amile', 'basîr', 'kefera', 'lâ', 'fe'ale', 'kâne', 'fitne', 'ard', 'fesâd', 'kebîr'); joker '_' nakarat3 kalıbının lemmasız öğelerinde ('llezîne' 8:72 11., 'ulâ'ike' 8:72 14., 'bi-mâ' 8:72 43.); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (72, 73): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_8_72_73.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_8_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_8_b25k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '72', '73'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '72', '73', '26'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '72', '73', '26'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '72', '73', '26', '--tazelik-yok')}
    for _n in range(7, 66): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '72', '73', '26')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58, B59, B60, B61, B62, B63, B64, B65 = [_R['B%d' % _n].splitlines() for _n in range(6, 66)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'), 'B54_HEPSI': (B54[-1] if B54 else '?'), 'B55_HEPSI': (B55[-1] if B55 else '?'), 'B56_HEPSI': (B56[-1] if B56 else '?'), 'B57_HEPSI': (B57[-1] if B57 else '?'), 'B58_HEPSI': (B58[-1] if B58 else '?'), 'B59_HEPSI': (B59[-1] if B59 else '?'), 'B60_HEPSI': (B60[-1] if B60 else '?'), 'B61_HEPSI': (B61[-1] if B61 else '?'), 'B62_HEPSI': (B62[-1] if B62 else '?'), 'B63_HEPSI': (B63[-1] if B63 else '?'), 'B64_HEPSI': (B64[-1] if B64 else '?'), 'B65_HEPSI': (B65[-1] if B65 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58, B59, B60, B61, B62, B63, B64, B65): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
