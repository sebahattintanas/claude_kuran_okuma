# sûre 8 blok 23 (8:64-66) ARIZA oluşturucu — bölüm 9-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b23/olcum.txt'
os.environ['SAY2'] = '/home/claude/b23/say2.txt'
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
 ('8:65', "'ğalebu mi'e in kâne min'", 2, 'say 8:65 12-16', "harekesiz 'yağlibû mi'eteyni ve in yekun minkum' (12-16. kelime)", ('dizi 8 65 12 16', "ğalebu mi'e in kâne min", '12-16', 'biçim farkı (dizi 8 65 12 16): 8:66 yazım eş')),
 ('8:65', "'kâne min mi'e'", 2, 'say 8:65 15-17', "harekesiz 'yekun minkum mi'etun' (15-17. kelime)", ('dizi 8 65 15 17', "kâne min mi'e", '15-17', 'biçim farkı (dizi 8 65 15 17): 8:66 yazım eş')),
 ('8:66', "'ğalebu mi'e in kâne min'", 2, 'say 8:66 14-18', "harekesiz 'yağlibû mi'eteyni ve in yekun minkum' (14-18. kelime)", ('dizi 8 66 14 18', "ğalebu mi'e in kâne min", '14-18', 'biçim farkı (dizi 8 66 14 18): 8:65 yazım eş')),
 ('8:66', "'allâh ma'a sâbir'", 2, 'say 8:66 24-26', "harekesiz 've'llâhu ma'a's-sâbirîn' (24-26. kelime)", ('dizi 8 66 24 26', "allâh ma'a sâbir", '24-26', "biçim farkı (dizi 8 66 24 26): 8:46 i'râb, önek; öneksiz eş koşusu (dizi 8 66 24 26): 8:46 → önek kesilmiş sûre içi 2")),
 ('8:66', "'kâne min mi'e'", 2, 'say 8:66 10-12', "harekesiz 'yekun minkum mi'etun' (10-12. kelime)", ('dizi 8 66 10 12', "kâne min mi'e", '10-12', 'biçim farkı (dizi 8 66 10 12): 8:65 yazım eş')),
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

VF_YAZI = {64: {5: "'ve meni'"}, 65: {14: "'ve in'"}, 66: {5: "'ve 'alime'", 9: "'fe-in'", 16: "'ve in'", 24: "'ve'llâhu'"}}
sys.path.insert(0, '/home/claude/b23/yap')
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
open('/home/claude/b23/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '23')
BLOKLAR = [str(i) for i in range(1, 24)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '23', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b23/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '64', '66', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b23/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b23/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '64', '66', '23').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_64_66.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'8:64', '8:65', '8:66'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_64_66.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '8:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '8:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(64, 67))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "8:65 kök قتل ('l-qitâli' 6. kelime — savaş): tetik listesinde yok; 8:65 kök مأي ('mi'eteyni' 13. kelime — iki yüz): tetik listesinde yok; 8:65 kök مأي ('mi'etun' 17. kelime — yüz): tetik listesinde yok; 8:66 kök أون ('el-âne' 1. kelime — şimdi; morph T): tetik listesinde yok; 8:66 kök مأي ('mi'etun' 12. kelime — yüz): tetik listesinde yok; 8:66 kök مأي ('mi'eteyni' 15. kelime — iki yüz): tetik listesinde yok; 8:66 kök أذن ('bi-izni' 22. kelime — izin): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '64', '66', '23')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b23/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 24)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b8:%d:\d+' % a_, s_) for a_ in range(64, 67))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b23/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b23/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
GENIS = run('/home/claude/sunum/yardimci/genis.py', '23')
BOLEDAT = "'bi' ('çünkü' / araç eki) — çakışma değil (sebep ve araç); 'enne' ('-duğunu' / karşılıksız) — çakışma değil (nesne cümlesi ve sebep cümlesi); 've' ('ve' / karşılıksız) — çakışma değil (atıf, noktalı virgül ve cümle başı)"
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 63, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 8 bölüm 8 kapanışı araçları (sunum/bolum64_kurallar.py, geriye_donuk.py bolum64 satırı, mutasyon_sina.py b64 sınamaları) kapanış commit'inde; ARIZA üreticisinin bölüm kuralları aralığı bu blokta bolum64'ü kapsayacak biçimde genişledi (range(7, 65)); mutasyon sınaması koşulmadı (araç değişmedi)",
 "basilan satır sayısı (blok anı): 840",
 "geriye dönük koşu (sûre 8 bölüm 8 kapanışı, komut 'python3 sunum/geriye_donuk.py b22k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 64 66 23'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:64 'mine'l-mu'minîn' (7-8. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (iman edenler); 8:65 'harridi'l-mu'minîne' (3-4. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (iman edenler) (yamalar/esma_el_8_64_66.txt); 8:66 esmâ yok; 8:64 lafız (4. kelime); 8:65 lafız yok; 8:66 lafız (3., 23. ve 24. kelime); Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 64 66 23'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:64 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı (muhur_el hayır — ölçümle uyuşuyor); 8:65 muhur hayır / ölçüm MÜHÜRSÜZ — uyuşuyor; 8:66 muhur hayır / ölçüm esmâ yok — uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(64, 67)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 64 66 23'): KALAN_P",
 "ölçüm aktör: 8:64, 8:65 ve 8:66 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:64 nida — VOC 1 'yâ' (1.); 8:65 emir, nida, şart — COND 2 'in' (7.), 'in' (14.), IMPV 1 'harridi' (3.), NEG 1 'lâ' (25.), VOC 1 'yâ' (1.); 8:66 şart — COND 2 'in' (9.), 'in' (16.)",
 "morph CONJ ('ve' 8:64 5., 8:65 14., 8:66 5. ve 16.), REM ('fe' 8:66 9.; 've' 8:66 24.), REL ('men' 8:64 5.; 'llezîne' 8:65 21.), P ('min' 8:64 7., 8:65 9., 16. ve 20., 8:66 11. ve 18.; ''alâ' 8:65 5.; 'bi' 8:65 23. ve 8:66 22.; ''an' 8:66 4.; 'fî' 8:66 7.), ACC ('enne' 8:65 23. ve 8:66 6.), LOC ('ma'a' 8:66 25.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:64 ★ (kaynak allah, z=1,97); 8:66 ★ (kaynak allah, z=1,78); 8:65 yıldız yok",
 "fâsıla: 8:63 م → 8:64 ن (" + _F[0] + ") — N sınıfı → 8:65 ن (" + _F[1] + ") — N sınıfı → 8:66 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:64 xref yok; 8:65 okunmuş 1 ayet; 8:66 2:249 (emsal olarak basıldı)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:64-66 tarandı)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:64 kalıp yok; 8:65 'ğalebu mi'e in kâne min' süzgeç GEÇER, 'kâne min mi'e' süzgeç GEÇMEZ; 8:66 'ğalebu mi'e in kâne min' süzgeç GEÇER, 'allâh ma'a sâbir' süzgeç GEÇMEZ, 'kâne min mi'e' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:64 3MS ('ttebe'ake' — gönderge 've meni' 5. kelime), muhatap 2MS eki ('hasbuke', 'ttebe'ake'); "
 "8:65 muhatap 2MS ('harridi'), 3MS ('yekun' 8. kelime — fiil uyumu, fail 10. kelime; 'yekun' 15. kelime — fiil uyumu, fail 17. kelime, cinsiyet uyumsuz), 3MP ('yağlibû' 12. kelime — gönderge ''işrûne' 10. kelime; 'yağlibû' 18. kelime — sayı ve cins uyumsuz, gönderge 'mi'etun' 17. kelime; 'keferû' — gönderge 'llezîne' 21. kelime; 'yefqahûn' — gönderge 'qavmun' 24. kelime), muhatap 2MP eki ('minkum', 'minkum'), 3MP eki ('bi-ennehum' — gönderge 'llezîne' 21. kelime); "
 "8:66 3MS ('xaffefe' — fiil uyumu, fail 3. kelime; 've 'alime' — gönderge 'llâhu' 3. kelime; 'yekun' 10. kelime — fiil uyumu, fail 12. kelime, cinsiyet uyumsuz; 'yekun' 17. kelime — fiil uyumu, fail 19. kelime), 3MP ('yağlibû' 14. kelime — sayı ve cins uyumsuz, gönderge 'mi'etun' 12. kelime; 'yağlibû' 20. kelime — gönderge 'elfun' 19. kelime), muhatap 2MP eki (''ankum', 'fîkum', 'minkum', 'minkum')",
 "8:64-66 gönderge zinciri: 8:64 'ttebe'ake' göndergesi 've meni' (5. kelime); 8:65 'yağlibû' (12. kelime) göndergesi ''işrûne' (10. kelime), 'yağlibû' (18. kelime) göndergesi 'mi'etun' (17. kelime), 'keferû' ve 'bi-ennehum' göndergesi 'llezîne' (21. kelime), 'yefqahûn' göndergesi 'qavmun' (24. kelime); 8:66 've 'alime' göndergesi 'llâhu' (3. kelime), 'yağlibû' (14. kelime) göndergesi 'mi'etun' (12. kelime), 'yağlibû' (20. kelime) göndergesi 'elfun' (19. kelime) (okuma)",
 "edilgen: 8:64, 8:65 ve 8:66 edilgen fiil yok (ölçüm EDİLGEN alanı yok)",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:64, 8:65 ve 8:66 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 64 66 23' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:64 've meni' (5.) CONJ; 8:65 've in' (14.) CONJ; 8:66 've 'alime' (5.) ve 've in' (16.) CONJ, 'fe-in' (9.) ve 've'llâhu' (24.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:64, 8:65 ve 8:66 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 64 66 23'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:64 (eş yok), 8:65 (9:127, 59:13), 8:66 (2:249); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:65 غلب ×2, كون ×2, مأي ×2; 8:66 ألف ×2, أله ×3, صبر ×2, غلب ×2, كون ×2, مأي ×2 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); ayetler arası kalıp 'yâ eyyuhe'n-nebiyyu' (8:64, 8:65) — lemma dizisi 'dizi 8 64 1 2' / 'dizi 8 65 1 2'; ayetler arası kalıp 'yağlibû mi'eteyni ve in yekun minkum' (8:65, 8:66) — lemma dizisi 'dizi 8 65 12 16' / 'dizi 8 66 14 18'; ayetler arası kalıp 'yekun minkum mi'etun' (8:65, 8:66) — lemma dizisi 'dizi 8 65 15 17' / 'dizi 8 66 10 12'; "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:64 nidâ, muhatap 2MS, şahıs geçişi yok, edim geçişi şart → nida, bölüm açılışı; 8:65 nidâ, şart → cevap ('in' 7. kelime), şart → cevap ('in' 14. kelime), muhatap 2MS, muhatap 2MP, muhatap geçişi 2MS → 2MP (ayet içi), muhatap geçişi 2MS → 2MS, 2MP, şahıs geçişi 2 → 3, edim geçişi nida → emir, nida, şart; 8:66 şart → cevap ('in' 9. kelime), şart → cevap ('in' 16. kelime), muhatap 2MP, muhatap geçişi 2MS, 2MP → 2MP, şahıs geçişi yok, edim geçişi emir, nida, şart → şart; ölçüm iltifât 8:64-66 0",
 "sözdizimi (okuma; morph etiketiyle): 8:64 'hasbuke'llâhu ve meni'ttebe'ake' — isim cümlesi; ism-i mevsûl 'ke' zamirine atıflı okundu (morph CONJ + REL + V PERF); 8:65 'in yekun minkum 'işrûne sâbirûne yağlibû mi'eteyni' — şart ve cezimli cevap (morph COND + V JUS; V JUS); 'bi-ennehum qavmun lâ yefqahûn' — sebep bildiren 'enne' cümlesi (morph P + ACC + PRON; NEG + V IND); 8:66 'el-âne xaffefe'llâhu 'ankum' — zaman zarfı öne alınmış fiil cümlesi (morph T + V PERF + PN); 'fe-in yekun minkum mi'etun sâbiratun yağlibû mi'eteyni' — şart ve cezimli cevap (morph REM + COND + V JUS; V JUS)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:64 1-2. kelime ile açılıyor — sûre içi eş 8:65 ('say 8:64 1-2'); 8:64 3-4. kelime — sûre içi eş 8:62 ('say 8:64 3-4'); 8:65 23-26. kelime — sûre dışı eşler 9:127 ve 59:13 ('say 8:65 23-26'); 8:65 12-16. kelime — sûre içi eş 8:66 ('say 8:65 12-16' / 'say 8:66 14-18'); 8:66 22-26. kelime — sûre dışı eş 2:249 ('say 8:66 22-26'); "
 "8:65 kök غلب, كون ve مأي ikilemesi; 8:66 kök ألف, أله, صبر, غلب, كون ve مأي ikilemesi; geniş eşli koşular: " + (GENIS or 'yok'),
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 23'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'bi-ennehum' 8:65 'çünkü onlar' / 9:127 'çünkü onlar' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — fiil karşılığı 8:65 'anlamayan' / 9:127 'kavramayan' ve ad karşılığı 'kavim' / 'topluluk' farkı tam okuma sonu; emsaller arası: 9:127 'kavramayan', 59:13 'anlamayan'; 'say 8:65 23-26' emsali); 'qavmun' 8:65 'bir kavimdir' / 9:127 'bir topluluktur' (emsal metninde) — çakışma — tam okuma sonu (ad karşılığı 'kavim' / 'topluluk'; 'say 8:65 23-26' emsali); 'yefqahûn' 9:127 fiil satırı yok (emsal fiil karşılığı 'kavramayan' bloğun 'anla-' gövdesini taşımıyor; tam okuma sonu); "
 "'bi-ennehum qavmun lâ yefqahûn' 8:65 'çünkü onlar anlamayan bir kavimdir' / 59:13 'Bu, onların anlamayan bir topluluk olmalarındandır' (emsal metninde) — çakışma — tam okuma sonu (sebep karşılığı 'çünkü' / ayrılma ekli mastar, ad karşılığı 'kavim' / 'topluluk'; emsaller arası: 9:127 'kavramayan', 59:13 'anlamayan'; 'say 8:65 23-26' emsali); 'lâ yefqahûn' 8:65 'anlamayan' / 59:13 'anlamayan' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — sebep ve ad karşılığı üst satırda; 'say 8:65 23-26' emsali); "
 "'bi-izni'llâhi' 8:66 'Allah'ın izniyle' / 2:249 'Allah'ın izniyle' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — araya giren fiil cümlesi iki mealde farklı ayetin sözü; 'say 8:66 22-26' emsali); 've'llâhu ma'a's-sâbirîn' 8:66 'Allah sabredenlerle beraberdir' / 2:249 'Allah sabredenlerle beraberdir' (emsal metninde) — çakışma değil (daraltılmış kalıp, bayt eşit — tümleç üst satırda; 'say 8:66 22-26' emsali); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:64 'ttebe'ake' PERF — meal 'uyanlara'; "
 "8:65 'harridi' IMPV — meal 'teşvik et'; 'yekun' IMPF JUS (8. kelime) — meal 'olursa'; 'yağlibû' IMPF JUS (12. kelime) — meal 'üstün gelirler'; 'yekun' IMPF JUS (15. kelime) — meal 'olursa'; 'yağlibû' IMPF JUS (18. kelime) — meal 'üstün gelirler'; 'keferû' PERF — meal 'inkâr edenlerden'; 'yefqahûn' IMPF — meal 'anlamayan'; "
 "8:66 'xaffefe' PERF — meal 'hafifletti'; 've 'alime' PERF — meal 'bildi'; 'yekun' IMPF JUS (10. kelime) — meal 'olursa'; 'yağlibû' IMPF JUS (14. kelime) — meal 'üstün gelirler'; 'yekun' IMPF JUS (17. kelime) — meal 'olursa'; 'yağlibû' IMPF JUS (20. kelime) — meal 'üstün gelirler'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ttebe'ake' PERF 8:64'te sıfat-fiil ('-anlar') ile; 'yekun' IMPF JUS 8:65'te (8. ve 15. kelime) şart ('-ursa') ile; 'yağlibû' IMPF JUS 8:65'te (12. ve 18. kelime) geniş zaman ('-irler') ile; 'keferû' PERF 8:65'te sıfat-fiil ('-enler') ile; 'yefqahûn' IMPF 8:65'te sıfat-fiil olumsuzu ('-ma-', '-yan') ile; 'yekun' IMPF JUS 8:66'da (10. ve 17. kelime) şart ('-ursa') ile; 'yağlibû' IMPF JUS 8:66'da (14. ve 20. kelime) geniş zaman ('-irler') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): " + BOLEDAT,
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 64 66 23'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:64 tarayıcı vermedi; 8:65 ve 8:66 tarayıcı adayı (kök yok; A_şart, F_ölçü) çıpa değil — savaş hükmü (cipa_tarama8_adaylari.json); doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:64, 8:65 ve 8:66 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm sınırı 8:63 → 8:64 (8:63 kalplerin arasını birleştirme ve 'innehû 'azîzun hakîm' ile bölüm 8 kapanışı, 8:64 'yâ eyyuhe'n-nebiyyu' nidâsı ile bölüm 9 açılışı; bağ kurulmadı, kayıt)",
 "aday 1041: kök أيي 8:64 ve 8:65 ile blok içi; kök نبأ 8:64 ve 8:65 ile blok içi; kök أمن 8:64 ve 8:65 ile blok içi; kök أله 8:64 ve 8:66 ile blok içi; kök كون 8:65 ve 8:66 ile blok içi; kök صبر 8:65 ve 8:66 ile blok içi; kök غلب 8:65 ve 8:66 ile blok içi; kök مأي 8:65 ve 8:66 ile blok içi; kök ألف 8:65 ve 8:66 ile blok içi; bölüm açılışı — bölümün önceki bloğu yok; okuma",
 "bölüm: " + BOL + " bölümü, bölüm 9-1 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 23, 24 ve 25; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b23/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 64 66 23'; lem_bozuk.py 23 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 64 66 → AYN_SONUC; sunum/bolum4_kurallar.py 64 66 23 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 64 66 23 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 65)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 23 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal 9:127 (sayım 'say 8:65 23-26'), 59:13 (sayım 'say 8:65 23-26') ve 2:249 (sayım 'say 8:66 22-26') — emsal_8_64_66.md; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('eyy', 'nebiyy', 'hasb', 'allâh', 'men', 'ittebe'a', 'min', 'mu'min', 'harridi', ''alâ', 'qitâl', 'in', 'kâne', ''işrûn', 'sâbir', 'ğalebu' (morph LEM ham biçim), 'mi'e', 'elf', 'ellezî', 'kefera', 'bi', 'enne', 'qavm', 'lâ', 'yefqahu' (morph LEM ham biçim), 'el-ân', 'xaffefe', ''an', ''alime', 'fî', 'da'f', 'sâbira', 'izn', 'ma'a'); joker '_' bu blokta kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (64, 66): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_8_64_66.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_8_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_8_b22k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '64', '66'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '64', '66', '23'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '64', '66', '23'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '64', '66', '23', '--tazelik-yok')}
    for _n in range(7, 65): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '64', '66', '23')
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
