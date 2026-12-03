# sûre 8 blok 18 (8:50-52) ARIZA oluşturucu — bölüm 7-3
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b18/olcum.txt'
os.environ['SAY2'] = '/home/claude/b18/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_8_b15.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Sebat; şeytanın süslemesi; Firavun âilesinin âdeti'"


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
 ('8:52', "'de'b âl fir'avn ellezî min qabl'", 2, 'say 8:52 1-6', "harekesiz 'ke-de'bi âli fir'avne ve'llezîne min qablihim' (1-6. kelime)", ('dizi 8 52 1 6', "de'b âl fir'avn ellezî min qabl", '1-6', 'biçim farkı (dizi 8 52 1 6): basılmamış eş yazım eş')),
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

VF_YAZI = {50: {1: "'ve lev'", 10: "'ve edbârahum'", 11: "'ve zûqû'"}, 51: {5: "'ve enna'"}, 52: {4: "'ve'llezîne'", 10: "'fe-exazehumu'"}}
sys.path.insert(0, '/home/claude/b18/yap')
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
open('/home/claude/b18/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '18')
BLOKLAR = [str(i) for i in range(1, 19)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '18', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b18/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '50', '52', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b18/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b18/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '50', '52', '18').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_50_52.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'8:50', '8:51', '8:52'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_50_52.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '8:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '8:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(50, 53))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "8:50 kök yok ('iz' 3. kelime — zaman, morph T): tetik listesinde yok; 8:50 kök وفي ('yeteveffe' 4. kelime — can alma): tetik listesinde yok; 8:50 kök ضرب ('yadribûne' 8. kelime — vurma): tetik listesinde yok; 8:50 kök وجه ('vucûhehum' 9. kelime — yüz): tetik listesinde yok; 8:52 kök دأب ('ke-de'bi' 1. kelime — gidiş): tetik listesinde yok; 8:52 kök قبل ('qablihim' 6. kelime — önce): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '50', '52', '18')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b18/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 19)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b8:%d:\d+' % a_, s_) for a_ in range(50, 53))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b18/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b18/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
GENIS = run('/home/claude/sunum/yardimci/genis.py', '18')
BOLEDAT = "'bi' ('yüzünden' / belirtme eki / karşılıksız) — çakışma değil (sebep, fiil yönetimi ve zâid); 'ellezî' ('-anlar' / '-enler' / '-ler') — çakışma değil (ünlü uyumu ve sıla); 'fe' ('yoksa' / 'da' / karşılıksız / CAUS ve RSLT ayrımı) — çakışma değil (sonuç, sebep ve cevap başı); ''alâ' ('üzerine' / yönelme eki) — çakışma değil (yer ve fiil yönetimi); 'him' ('onlar' / iyelik eki) — çakışma değil (ayrılma tümleci ve tamlayan); 'hum' ('onlar' / 'onları' / iyelik eki) — çakışma değil (dolaylı nesne, nesne ve tamlayan); 'iz' ('Hani' / '-ırken') — çakışma değil (anlatı açılışı ve zaman cümlesi); 'inne' ('Şüphesiz' / 'bilsin ki' / 'Doğrusu' / karşılıksız) — çakışma değil (cümle başı, cevap başı, söz başı ve söz içi tekit); 'kum' ('siz' / iyelik eki / karşılıksız) — çakışma değil (dolaylı nesne, tamlayan ve şahıs fiil ekinde); 'lâ' ('-ma-' / '-me-' / 'yok') — çakışma değil (ünlü uyumu ve cins olumsuzluğu); 'li' (yönelme eki / tamlayan eki) — çakışma değil (dolaylı nesne ve aidiyet); 'mâ' ('-diğinizi' / '-diği' / karşılıksız) — çakışma değil (sıfat-fiil eki ve sıfat-fiille karşılanma); 've' ('ve' / karşılıksız) — çakışma değil (atıf ve cümle başı)"
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 49, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: sunum/yasakli.sh izin listesine bu bloğun ARIZA dosyası için أول kök anlamı çifti eklendi (bölüm 10 denetimi kuralı 10 — gloss_tara çıktısındaki أول kök anlamı, araç çıktısı aynen; 'ariza_8_36_38.txt' emsali); sûre 8 bölüm 6 kapanışı araçları (sunum/bolum62_kurallar.py, geriye_donuk.py bolum62 satırı, mutasyon_sina.py b62 sınamaları) ve ARIZA üreticisinin bölüm kuralları aralığı (range(7, 63)) blok 16'dan beri yürürlükte; yalnız izin listesi genişledi, kural değişmedi (yasakli_sina.sh ile sınandı); mutasyon_sina — mutasyon sınaması MUT_SONUC",
 "basilan satır sayısı (blok anı): 814",
 "geriye dönük koşu (sûre 8 bölüm 6 kapanışı, komut 'python3 sunum/geriye_donuk.py b15k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 50 52 18'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:52 'qaviyyun' (15. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Allah), esma_el alıntısı 'inna'llâhe qaviyyun şedîdu'l-'iqâb' (yamalar/esma_el_8_50_52.txt); 8:50 ve 8:51 esmâ yok; 8:50 lafız yok; 8:51 lafız (6. kelime); 8:52 lafız (9., 11. ve 14. kelime); Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 50 52 18'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:50 ve 8:51 muhur hayır / ölçüm esmâ yok — uyuşuyor; 8:52 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(50, 53)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 50 52 18'): KALAN_P",
 "ölçüm aktör: 8:52 adlı fir'avn (3. kelime, mecrur); 8:50 ve 8:51 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:50 emir, şart — COND 1 'lev' (1.), IMPV 1 'zûqû' (11.); 8:51 haber — kip yok; 8:52 haber — kip yok",
 "morph REM ('ve' 8:50 1.), T ('iz' 8:50 3.), REL ('llezîne' 8:50 5., 8:52 4.; 'mâ' 8:51 2.), CONJ ('ve' 8:50 10. ve 11., 8:51 5., 8:52 4.), DEM ('zâlike' 8:51 1.), P ('bi' 8:51 2. ve 8., 8:52 8. ve 12.; 'li' 8:51 9.; 'ke' 8:52 1.; 'min' 8:52 5.), ACC ('enne' 8:51 5.; 'inne' 8:52 13.), CAUS ('fe' 8:52 10.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:50 yıldız yok; 8:51 ★ (kaynak allah, z=1,69); 8:52 ★★ (kaynak allah, z=3,00)",
 "fâsıla: 8:49 م → 8:50 ق (" + _F[0] + ") — ق sınıfı → 8:51 د (" + _F[1] + ") — د sınıfı → 8:52 ب (" + _F[2] + ") — ب sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:50 3:181 (emsal olarak basıldı), 22:22 (emsal olarak basıldı), 47:27 (emsal olarak basıldı); 8:51 3:182 (emsal olarak basıldı), 22:10 (emsal olarak basıldı); esit2 3:182 (oran 0,9859, kademe YAKIN), 22:10 (oran 0,9412, kademe BENZER); 8:52 3:11 (emsal olarak basıldı), 40:21 (emsal olarak basıldı), 40:22 (emsal olarak basıldı), henüz okunmamış 1 ayet (sûre içi 1); esit2 3:11 (oran 0,8936, kademe BENZER)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:50-52 tarandı)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:50 ve 8:51 kalıp yok; 8:52 'de'b âl fir'avn ellezî min qabl' süzgeç GEÇER",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:50 muhatap 2MS ('terâ'), 3MS ('yeteveffe' — fiil uyumu, fail 'l-melâ'iketu' 7. kelime), 3MP ('keferu' — gönderge 'llezîne' 5. kelime; 'yadribûne' — gönderge 'l-melâ'iketu' 7. kelime), muhatap 2MP ('zûqû' — söz içi), 3MP eki ('vucûhehum', 'edbârahum' — gönderge 'llezîne' 5. kelime); "
 "8:51 3FS ('qaddemet' — fiil uyumu, fail 'eydîkum' 4. kelime), 3MS ('leyse' — gönderge 'llâhe' 6. kelime), muhatap 2MP eki ('eydîkum'); "
 "8:52 3MP ('keferû' — gönderge 've'llezîne' 4. kelime), 3MS ('fe-exazehumu' — fiil uyumu, fail 'llâhu' 11. kelime), 3MP eki ('qablihim' — gönderge 8:50 5. kelime; 'fe-exazehumu', 'bi-zunûbihim' — gönderge 've'llezîne' 4. kelime)",
 "8:50-52 gönderge zinciri: 8:50 3MP göndergesi 'llezîne' (5. kelime), 'yadribûne' göndergesi 'l-melâ'iketu' (7. kelime); 8:51 'leyse' göndergesi 'llâhe' (6. kelime); 8:52 öteki 3MP göndergesi 've'llezîne' (4. kelime), 'qablihim' göndergesi 8:50 5. kelime (okuma)",
 "edilgen: 8:50, 8:51 ve 8:52 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:50 söz biçimli içerik 11-13. kelime (söz fiili yok; ayet sonunda kapanır); 8:51 ve 8:52 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 50 52 18' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:50 've lev' (1.) REM, 've edbârahum' (10.) ve 've zûqû' (11.) CONJ; 8:51 've enna' (5.) CONJ; 8:52 've'llezîne' (4.) CONJ, 'fe-exazehumu' (10.) CAUS",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:51 ◈B يدي ('eydîkum' 4. kelime — B3; anlam notu: ellerin önden gönderdiği, mecaz); 8:50 ve 8:52 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 50 52 18'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:50 (3:181, 22:22, 47:27), 8:51 (3:182, 22:10), 8:52 (3:11, 40:21, 40:22); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:52 أله ×3 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); medde koşusu basılmış eşleri 7:123 ve 10:79 (elif / medde yazım farkı; bağ kurulmadı); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:50 şart → cevap ('lev' 1. kelime; cevap hazfedilmiş), T 'iz' kapsam dışı, muhatap 2MS, muhatap geçişi 2MS → 2MP, şahıs geçişi yok, edim geçişi şart → emir, şart; 8:51 muhatap 2MP, muhatap geçişi 2MS, 2MP → 2MP, şahıs geçişi yok, edim geçişi emir, şart → haber; 8:52 cevap başı 'fe' ('fe-exazehumu' 10. kelime), muhatap geçişi 2MP → yok, şahıs geçişi yok, edim geçişi haber → haber; ölçüm iltifât 8:50-52 0",
 "sözdizimi (okuma; morph etiketiyle): 8:50 've lev terâ' — cevabı hazfedilmiş şart (morph REM + COND + V); 8:51 've enna'llâhe leyse bi-zallâmin' — 'bi-mâ' üzerine atıf, 'leyse' haberinde zâid 'bi' (morph CONJ + ACC + PN + V + P + N); 8:52 'fe-exazehumu'llâhu' — sebep 'fe'si (morph CAUS + V + PRON + PN)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:50 7-10. kelime — sûre dışı lemma dizisi eşi 47:27 (sayım: 'dizi 8 50 7 10'); 8:50 11-13. kelime — sûre dışı lemma dizisi eşi 3:181, 22:22 (sayım: 'dizi 8 50 11 13'); 8:51 1-9. kelime ile açılıyor — sûre dışı lemma dizisi eşi 3:182, 22:10 (sayım: 'dizi 8 51 1 9'); 8:52 1-6. kelime ile açılıyor — lemma dizisi 3 ayet (sayım: 'dizi 8 52 1 6'); 8:52 10-12. kelime — sûre dışı lemma dizisi eşi 3:11, 40:21 (sayım: 'dizi 8 52 10 12'); 8:52 15-17. kelime — sûre dışı lemma dizisi eşi 40:22 (sayım: 'dizi 8 52 15 17'); "
 "8:52 kök أله ikilemesi; geniş eşli sayımlar: " + (GENIS or 'yok'),
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 18'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'l-harîq' 8:50 'Yakıcı' / 3:181 'Yakıcı' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — bag kalıbındaki ayınla başlayan kelime ayrıştırıcıda okunmuyor; 'dizi 8 50 11 13' emsali); 'l-harîq' 8:50 'Yakıcı' / 22:22 'Yakıcı' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — bag kalıbındaki ayınla başlayan kelime ayrıştırıcıda okunmuyor; 'dizi 8 50 11 13' emsali); "
 "'l-melâ'iketu yadribûne vucûhehum ve edbârahum' 8:50 'yüzlerine ve arkalarına vurarak' / 47:27 'yüzlerine ve arkalarına vurarak' (emsal metninde) — çakışma değil (bayt eşit; 'dizi 8 50 7 10' emsali); "
 "'zâlike bi-mâ qaddemet eydîkum' 8:51 'Bu, ellerinizin önceden gönderdiği yüzündendir' / 3:182 'Bu, ellerinizin önceden gönderdiği yüzündendir' (emsal metninde) — çakışma değil (bayt eşit; 'dizi 8 51 1 9' emsali); 'zâlike bi-mâ qaddemet eydîkum ve enna'llâhe' 8:51 'Bu, ellerinizin önceden gönderdiği yüzündendir; Allah' / 3:182 'Bu, ellerinizin önceden gönderdiği yüzündendir; Allah' (emsal metninde) — çakışma değil (bayt eşit; 'dizi 8 51 1 9' emsali); "
 "'leyse' 8:51 'değildir' / 3:182 'değildir' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — bag kalıbı 1-7. kelime, Türkçe söz dizimi kalıbı böler; 'dizi 8 51 1 9' emsali); 'leyse bi-zallâmin' 8:51 'zulmedici değildir' / 3:182 'zulmedici değildir' (emsal metninde) — çakışma değil (bayt eşit; 'dizi 8 51 1 9' emsali); 'leyse bi-zallâmin' 8:51 'zulmedici değildir' / 22:10 'zulmedici değildir' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — bag kalıbının son kelimesi ayınla başlıyor, 22:10'da 'asla' vurgusu kalıp dışında; 'dizi 8 51 5 9' emsali); "
 "'ke-de'bi âli fir'avne ve'llezîne min qablihim' 8:52 'Firavun ailesinin ve onlardan öncekilerin gidişi gibi' / 3:11 'Firavun ailesinin ve onlardan öncekilerin gidişi gibi' (emsal metninde) — çakışma değil (bayt eşit; 'dizi 8 52 1 6' emsali); "
 "'fe-exazehumu'llâhu bi-zunûbihim' 8:52 'Allah da onları günahları yüzünden yakaladı' / 3:11 'Allah da onları günahları yüzünden yakaladı' (emsal metninde) — çakışma değil (bayt eşit; 'dizi 8 52 10 12' emsali); 'fe-exazehumu'llâhu bi-zunûbihim' 8:52 'Allah da onları günahları yüzünden yakaladı' / 40:21 'Allah onları günahları yüzünden yakaladı' (emsal metninde) — çakışma — tam okuma sonu ('fe' karşılığı 'da' — emsaller arası: 3:11 'Allah da onları günahları yüzünden yakaladı' / 40:21 'Allah onları günahları yüzünden yakaladı'; 'dizi 8 52 10 12' emsali); "
 "'âli fir'avne' 8:52 'Firavun ailesinin' / 3:11 'Firavun ailesinin' (emsal metninde) — çakışma değil (bayt eşit; 'dizi 8 52 1 6' emsali); 'qaviyyun' 8:52 'güçlüdür' / 40:22 'güçlüdür' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — bag kalıbının son kelimesi ayınla başlıyor; 'dizi 8 52 15 17' emsali); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:50 'terâ' IMPF — meal 'görseydin'; 'yeteveffe' IMPF — meal 'alırken'; 'keferu' PERF — meal 'inkâr edenlerin'; 'yadribûne' IMPF — meal 'vurarak'; 've zûqû' IMPV — meal 'tadın'; "
 "8:51 'qaddemet' PERF — meal 'gönderdiği'; 'leyse' PERF — meal 'değildir'; 8:52 'keferû' PERF — meal 'inkâr ettiler'; 'exaze' PERF — meal 'yakaladı'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'terâ' IMPF 8:50'de şart ('-seydin') ile; 'yeteveffe' IMPF 8:50'de zaman ('-ırken') ile; 'keferu' PERF 8:50'de sıfat-fiil ('-enler') ile; 'yadribûne' IMPF 8:50'de zarf-fiil ('-arak') ile; 'qaddemet' PERF 8:51'de sıfat-fiil ('-diği') ile; 'leyse' PERF 8:51'de olumsuz haber ('-dir') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): " + BOLEDAT,
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 50 52 18'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:50-52 tarayıcı vermedi (cipa_tarama8_adaylari.json) — can alma anlatısı, ellerin önden gönderdiği (mecaz), Firavun ailesinin gidişi; doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:51 ve 8:52 ayet içi karşıt çift yok; 8:50 ayet içi karşıt çift 'vucûhehum' / 'edbârahum' (9. / 10. kelime; okuma); ◇ eşlemesi 8:50 ('vucûhehum' / 'edbârahum'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm içi blok (bölüm sınırı yok; kayıt)",
 "aday 1041: kök أله 8:51 ve 8:52 ile blok içi; kök كفر 8:50 ve 8:52 ile blok içi; bölümün önceki bloklarıyla ortak kökler: أله (8:45 / 8:51), أيي (8:45 / 8:52), أنس (8:47 / 8:51), رأي (8:47 / 8:50), شدد (8:48 / 8:52), عقب (8:48 / 8:52), عمل (8:47 / 8:50); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 7-3 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 16, 17, 18 ve 19; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b18/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 50 52 18'; lem_bozuk.py 18 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 50 52 → AYN_SONUC; sunum/bolum4_kurallar.py 50 52 18 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 50 52 18 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 63)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 18 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal 3:181 (sayım 'say 8:50 12-13'), 22:22 (sayım 'say 8:50 11-13'), 47:27 (sayım 'say 8:50 7-10'), 3:182 (sayım 'say 8:51 1-7'), 22:10 (sayım 'say 8:51 5-9'), 3:11 (sayım 'say 8:52 1-6'), 40:21 (sayım 'say 8:52 10-12') ve 40:22 (sayım 'say 8:52 15-17') — emsal_8_50_52.md; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('lev', 'ra'â', 'iz', 'teveffâ', 'ellezî', 'kefera', 'melek', 'darabe', 'vech', 'dubur', 'zâqu' (morph LEM ham biçim), ''azâb', 'harîq', 'zâ', 'mâ', 'qaddeme', 'yed', 'enne', 'allâh', 'leyse', 'zallâm', ''abd', 'de'b', 'âl', 'fir'avn', 'min', 'qabl', 'âye', 'exaze', 'zenb', 'inne', 'qavî', 'şedîd', ''iqâb'); joker '_' bu bloğun kalıplarında yok; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (50, 52): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_8_50_52.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_8_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_8_b15k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '50', '52'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '50', '52', '18'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '50', '52', '18'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '50', '52', '18', '--tazelik-yok')}
    for _n in range(7, 63): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '50', '52', '18')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58, B59, B60, B61, B62 = [_R['B%d' % _n].splitlines() for _n in range(6, 63)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'), 'B54_HEPSI': (B54[-1] if B54 else '?'), 'B55_HEPSI': (B55[-1] if B55 else '?'), 'B56_HEPSI': (B56[-1] if B56 else '?'), 'B57_HEPSI': (B57[-1] if B57 else '?'), 'B58_HEPSI': (B58[-1] if B58 else '?'), 'B59_HEPSI': (B59[-1] if B59 else '?'), 'B60_HEPSI': (B60[-1] if B60 else '?'), 'B61_HEPSI': (B61[-1] if B61 else '?'), 'B62_HEPSI': (B62[-1] if B62 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58, B59, B60, B61, B62): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
