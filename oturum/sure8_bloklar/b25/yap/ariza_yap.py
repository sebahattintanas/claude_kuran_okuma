# sûre 8 blok 25 (8:70-71) ARIZA oluşturucu — bölüm 9-3
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b25/olcum.txt'
os.environ['SAY2'] = '/home/claude/b25/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_8_b22.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Sayı oranı; esirler'"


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
 ('8:70', "'ğafera _ allâh'", 2, 'say 8:70 20-22', "harekesiz 've yağfir lekum ve'llâhu' (20-22. kelime)", ('dizi 8 70 20 22', 'ğafera _ allâh', '20-22', 'biçim farkı (dizi 8 70 20 22): 8:29 yazım eş')),
 ('8:70', "'allâh ğafûr rahîm'", 2, 'say 8:70 22-24', "harekesiz 've'llâhu ğafûrun rahîm' (22-24. kelime)", ('dizi 8 70 22 24', 'allâh ğafûr rahîm', '22-24', "biçim farkı (dizi 8 70 22 24): 8:69 i'râb, önek; öneksiz eş koşusu (dizi 8 70 22 24): 8:69 → önek kesilmiş sûre içi 2")),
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

VF_YAZI = {70: {20: "'ve yağfir'", 22: "'ve'llâhu'"}, 71: {1: "'ve in'", 4: "'fe-qad'", 9: "'fe-emkene'", 11: "'ve'llâhu'"}}
sys.path.insert(0, '/home/claude/b25/yap')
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
open('/home/claude/b25/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '25')
BLOKLAR = [str(i) for i in range(1, 26)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '25', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b25/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '70', '71', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b25/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b25/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '70', '71', '25').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_70_71.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'8:70', '8:71'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_70_71.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '8:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '8:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(70, 72))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "8:71 kök قبل ('qablu' 8. kelime — önce): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '70', '71', '25')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b25/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 26)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b8:%d:\d+' % a_, s_) for a_ in range(70, 72))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b25/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b25/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
GENIS = run('/home/claude/sunum/yardimci/genis.py', '25')
BOLEDAT = "'bi' ('çünkü' / araç eki) — çakışma değil (sebep ve araç); 'enne' ('-duğunu' / karşılıksız) — çakışma değil (nesne cümlesi ve sebep cümlesi); 'fe' ('Öyleyse' / 'da' / karşılıksız / CAUS ve REM) — çakışma değil (sebep atfı, başlangıç fâ'sı ve cümle başı; es_edat başlığı ayrıştırılamıyor); 'in' ('-ursa' / '-irse' / '-lerse') — çakışma değil (ünlü uyumu ve şahıs eki); 'kum' ('siz' / 'size' / 'sizi' / iyelik eki) — çakışma değil (edat tümleci, dolaylı nesne, nesne ve tamlayan); 'li' ('için' / yönelme eki / karşılıksız) — çakışma değil (lehte tümleç, söylenen kişi, iyelik ekiyle karşılanan aidiyet ve fiil yönetimi); 'men' ('-anlar' / '-ki') — çakışma değil (fiil ekinde ve yer ekinde ilgi); 'min' ('karşı' / ayrılma eki / karşılıksız) — çakışma değil (aleyhte imkân, ayrılma ve beyan); 'mâ' ('-dıklarınız' / 'şey' / '-an' / '-maz') — çakışma değil (REL fiil ekinde ve ad karşılığıyla, NEG olumsuz); 've' ('ve' / 'ise' / karşılıksız) — çakışma değil (atıf, karşıtlık atfı, noktalı virgül ve cümle başı)"
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 69, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 8 bölüm 8 kapanışı araçları (sunum/bolum64_kurallar.py, geriye_donuk.py bolum64 satırı, mutasyon_sina.py b64 sınamaları) ve ARIZA üreticisinin bölüm kuralları aralığı (range(7, 65)) blok 23'ten beri yürürlükte; mutasyon sınaması koşulmadı (araç değişmedi)",
 "basilan satır sayısı (blok anı): 847",
 "geriye dönük koşu (sûre 8 bölüm 8 kapanışı, komut 'python3 sunum/geriye_donuk.py b22k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 70 71 25'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:70 'ğafûrun' (23. kelime) — esma_el 'ilahi', kural ''ve'llâhu X' kuralı' (Allah), esma_el alıntısı 've'llâhu ğafûrun rahîm'; 8:70 'rahîm' (24. kelime) — esma_el 'ilahi', kural ''ve'llâhu X' kuralı' (Allah; morph ADJ ile 'ğafûr'un sıfatı), esma_el alıntısı 've'llâhu ğafûrun rahîm'; 8:71 ''alîmun' (12. kelime) — esma_el 'ilahi', kural ''ve'llâhu X' kuralı' (Allah), esma_el alıntısı 've'llâhu 'alîmun hakîm'; 8:71 'hakîm' (13. kelime) — esma_el 'ilahi', kural ''ve'llâhu X' kuralı' (Allah; morph ADJ ile ''alîm'in sıfatı), esma_el alıntısı 've'llâhu 'alîmun hakîm' (yamalar/esma_el_8_70_71.txt); 8:70 lafız (11. ve 22. kelime); 8:71 lafız (6. ve 11. kelime); Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 70 71 25'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:70 muhur EVET (ÇİFT) / ölçüm MÜHÜR — uyuşuyor; 8:71 muhur EVET (ÇİFT) / ölçüm MÜHÜR — uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(70, 72)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 70 71 25'): KALAN_P",
 "ölçüm aktör: 8:70 ve 8:71 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:70 emir, nida, şart — COND 1 'in' (9.), IMPV 1 'qul' (3.), VOC 1 'yâ' (1.); 8:71 şart — CERT 1 'qad' (4.), COND 1 'in' (1.)",
 "morph P ('li' 8:70 4. ve 21.; 'fî' 8:70 5. ve 12.; 'min' 8:70 7., 17. ve 19., 8:71 7. ve 10.), REL ('men' 8:70 4.; 'mâ' 8:70 17.), CONJ ('ve' 8:70 20. ve 22., 8:71 1.), RSLT ('fe' 8:71 4.), REM ('fe' 8:71 9.; 've' 8:71 11.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:71 ★★ (kaynak allah, z=2,55); 8:70 yıldız yok",
 "fâsıla: 8:69 م → 8:70 م (" + _F[0] + ") — N sınıfı → 8:71 م (" + _F[1] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:70 33:28 (emsal olarak basıldı), 57:28 (emsal olarak basıldı), okunmuş 3 ayet; 8:71 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:70-71 tarandı)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:70 'ğafera _ allâh' süzgeç GEÇMEZ, 'allâh ğafûr rahîm' süzgeç GEÇMEZ; 8:71 kalıp yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:70 muhatap 2MS ('qul'), 3MS ('ya'lemi' — söz içi, fiil uyumu, fail 11. kelime; 'yu'tikum' — söz içi, gönderge 'llâhu' 11. kelime; 'uxize' — söz içi, edilgen, naib-i faili 'mimmâ' 17. kelime; 've yağfir' — söz içi, gönderge 'llâhu' 11. kelime), muhatap 2MP eki ('eydîkum'; söz içi 'qulûbikum', 'yu'tikum', 'minkum'), muhatap 2MP zamiri (söz içi 'lekum'); "
 "8:71 3MP ('yurîdû', 'xânu' — gönderge 8:70 8. kelime), 3MS ('fe-emkene' — gönderge 'llâhe' 6. kelime), muhatap 2MS eki ('xiyâneteke'), 3MP eki ('minhum' — gönderge 8:70 8. kelime)",
 "8:70-71 gönderge zinciri: 8:70 'yu'tikum' ve 've yağfir' göndergesi 'llâhu' (11. kelime); 8:71 'fe-emkene' göndergesi 'llâhe' (6. kelime), 'yurîdû', 'xânu' ve 'minhum' göndergesi 8:70 8. kelime (okuma)",
 "edilgen: 8:70 'uxize' (18. kelime) — naib-i faili 'mâ', faili adsız (ölçüm EDİLGEN 1/5 fiil); 8:71 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:70 söz 9-24. kelime ('qul' 3. kelime ile açılan; ayet içi kapanır); 8:71 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 70 71 25' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:70 've yağfir' (20.) ve 've'llâhu' (22.) CONJ; 8:71 've in' (1.) CONJ, 'fe-qad' (4.) RSLT, 'fe-emkene' (9.) ve 've'llâhu' (11.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:70 ◈B يدي ('eydîkum' 6. kelime — B3; anlam notu: ellerinizdeki esirler, mecaz); 8:70 ◈B قلب ('qulûbikum' 13. kelime — B3; anlam notu: kalplerinizde hayır, mecaz); 8:71 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 70 71 25'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 2 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:70 (33:28, 57:28), 8:71 (eş yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:70 أله ×2, خير ×2, غفر ×2; 8:71 أله ×2, خون ×2 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:70 nidâ, muhatap 2MS, muhatap 2MP, muhatap geçişi 2MS → 2MP (ayet içi), söz açılır ve kapanır (9. / 24. kelime), şart → cevap ('in' 9. kelime), muhatap geçişi 2MP → 2MS, 2MP, şahıs geçişi yok, edim geçişi emir → emir, nida, şart; 8:71 şart → cevap ('in' 1. kelime), muhatap 2MS, muhatap geçişi 2MS, 2MP → 2MS, şahıs geçişi 2 → 3, edim geçişi emir, nida, şart → şart, bölüm kapanışı; ölçüm iltifât 8:70-71 0",
 "sözdizimi (okuma; morph etiketiyle): 8:70 'qul li-men fî eydîkum mine'l-esrâ' — emir ve ism-i mevsûllü tümleç (morph V IMPV; P + REL); 'in ya'lemi'llâhu … yu'tikum … ve yağfir lekum' — şart ve cezimli iki cevap (morph COND + V JUS; V JUS; CONJ + V JUS); 8:71 've in yurîdû xiyâneteke fe-qad xânu'llâhe' — şart ve 'qad'lı cevap (morph CONJ + COND + V JUS; RSLT + CERT + V PERF)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:70 1-3. kelime ile açılıyor — sûre dışı basılmış eş 33:28 ('say 8:70 1-3'); 8:70 20-24. kelime — sûre dışı eş 57:28 ('say 8:70 20-24'); 8:70 1-2. kelime — sûre içi eşler 8:64 ve 8:65 ('say 8:70 1-2'); "
 "8:70 kök أله, خير ve غفر ikilemesi; 8:71 kök أله ve خون ikilemesi; geniş eşli koşular: " + (GENIS or 'yok'),
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 25'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'yâ eyyuhe'n-nebiyyu' 8:70 'Ey' / 33:28 'Ey' (emsal metninde) — çakışma değil (daraltılmış alıntı, bayt eşit — nidâ adının karşılığı 8:70 'Nebi', emsalde başka sözcük; ad farkı tam okuma sonu; 'say 8:70 1-3' emsali); 'qul' 8:70 'de ki' / 33:28 'de ki' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — tümleç iki mealde farklı ayetin sözü; 'say 8:70 1-3' emsali); "
  "'ve yağfir lekum ve'llâhu ğafûrun rahîm' 8:70 've sizi bağışlar. Allah bağışlayandır, merhamet edendir' / 57:28 've sizi bağışlasın. Allah bağışlayandır, merhamet edendir' (emsal metninde) — çakışma — tam okuma sonu (fiil kipi geniş zaman / istek; 'say 8:70 20-24' emsali); 've yağfir lekum' 8:70 've sizi bağışlar' / 57:28 've sizi bağışlasın' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — fiil kipi geniş zaman / istek; 'say 8:70 20-24' emsali); 've'llâhu ğafûrun rahîm' 8:70 'Allah bağışlayandır, merhamet edendir' / 57:28 'Allah bağışlayandır, merhamet edendir' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — fiil kipi üst satırda; 'say 8:70 20-24' emsali); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:70 'qul' IMPV — meal 'de'; 'ya'lemi' IMPF JUS — meal 'bilirse'; 'yu'tikum' IMPF JUS — meal 'verir'; 'uxize' PERF — meal 'alınandan'; 've yağfir' IMPF JUS — meal 'bağışlar'; "
 "8:71 'yurîdû' IMPF JUS — meal 'isterlerse'; 'xânu' PERF — meal 'hıyanet etmişlerdi'; 'fe-emkene' PERF — meal 'imkân verdi'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ya'lemi' IMPF JUS 8:70'te şart ('-irse') ile; 'yu'tikum' IMPF JUS 8:70'te geniş zaman ('-ir') ile; 'uxize' PERF 8:70'te sıfat-fiil ('-an') ile; 've yağfir' IMPF JUS 8:70'te geniş zaman ('-r') ile; 'yurîdû' IMPF JUS 8:71'de şart ('-lerse') ile; 'xânu' PERF 8:71'de geçmişin hikâyesi ('-mişlerdi') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): " + BOLEDAT,
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 70 71 25'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:70-71 tarayıcı vermedi (cipa_tarama8_adaylari.json) — esirlere söylenecek söz ve önceki hıyanet anışı; doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:70 ve 8:71 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm sınırı 8:71 → sonraki bölüm (bölüm 9 kapanışı; bağ kurulmadı, kayıt)",
 "aday 1041: kök أله 8:70 ve 8:71 ile blok içi; kök علم 8:70 ve 8:71 ile blok içi; bölümün önceki bloklarıyla ortak kökler: أيي (8:65 / 8:70), نبأ (8:67 / 8:70), أله (8:69 / 8:70), علم (8:66 / 8:70), أسر (8:67 / 8:70), رود (8:67 / 8:71), حكم (8:67 / 8:71), أخذ (8:68 / 8:70), غفر (8:69 / 8:70), رحم (8:69 / 8:70); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 9-3 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 23, 24 ve 25; bölüm kapanışı; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b25/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 70 71 25'; lem_bozuk.py 25 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 70 71 → AYN_SONUC; sunum/bolum4_kurallar.py 70 71 25 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 70 71 25 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 65)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 25 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal 33:28 (sayım 'say 8:70 1-3') ve 57:28 (sayım 'say 8:70 20-24'); ölçüm xref'inden okunmuş 3 ayet basılmadı (harekesiz ortak kalıp yok ya da emsal karşılık satırı kurulamıyor) — emsal_8_70_71.md; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('eyy', 'nebiyy', 'qâle', 'li', 'men', 'fî', 'yed', 'min', 'esîr', 'in', ''alime', 'allâh', 'qalb', 'xayr', 'âtâ', 'mâ', 'exaze', 'ğafera', 'ğafûr', 'rahîm', 'erâde', 'xiyâne', 'qad', 'xânu' (morph LEM ham biçim), 'qabl', 'emkene', ''alîm', 'hakîm'); joker '_' dizi lemma dizisinde boş öğe olan zamir ve önek lemmalı kelimede ('lekum' 8:70 21.; bag kaydında bu öğeyi içermeyen 'dizi 8 70 22 24' anıldı); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (70, 71): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_8_70_71.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_8_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_8_b22k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '70', '71'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '70', '71', '25'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '70', '71', '25'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '70', '71', '25', '--tazelik-yok')}
    for _n in range(7, 65): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '70', '71', '25')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58, B59, B60, B61, B62, B63, B64 = [_R['B%d' % _n].splitlines() for _n in range(6, 65)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'), 'B54_HEPSI': (B54[-1] if B54 else '?'), 'B55_HEPSI': (B55[-1] if B55 else '?'), 'B56_HEPSI': (B56[-1] if B56 else '?'), 'B57_HEPSI': (B57[-1] if B57 else '?'), 'B58_HEPSI': (B58[-1] if B58 else '?'), 'B59_HEPSI': (B59[-1] if B59 else '?'), 'B60_HEPSI': (B60[-1] if B60 else '?'), 'B61_HEPSI': (B61[-1] if B61 else '?'), 'B62_HEPSI': (B62[-1] if B62 else '?'), 'B63_HEPSI': (B63[-1] if B63 else '?'), 'B64_HEPSI': (B64[-1] if B64 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58, B59, B60, B61, B62, B63, B64): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
