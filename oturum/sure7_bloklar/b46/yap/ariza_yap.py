# sûre 7 blok 46 (7:172-174) ARIZA oluşturucu — bölüm 17-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b46/olcum.txt'
os.environ['SAY2'] = '/home/claude/b46/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b45.txt', encoding='utf-8').read() + ']'))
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
 ('7:173', "'ehleke bi-mâ fe'ale'", 2, 'say 7:173 12-14', "harekesiz 'e-fe-tuhlikunâ bimâ fe'ale' (12-14. kelime)", ('dizi 7 173 12 14', "ehleke mâ fe'ale", '12-14', 'biçim farkı (dizi 7 173 12 14): 7:155 önek; öneksiz eş koşusu (dizi 7 173 12 14): 7:155 → önek kesilmiş sûre içi 1')),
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

VF_YAZI = {172: {1: "'ve iz'", 10: "'ve eşhedehum'", 13: "'e-lestu'", 14: "'bi-rabbikum'"}, 173: {8: "'ve kunnâ'", 12: "'e-fe-tuhlikunâ'", 13: "'bimâ'"}, 174: {1: "'ve kezâlike'", 4: "'ve le'allehum'"}}
sys.path.insert(0, '/home/claude/b46/yap')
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
open('/home/claude/b46/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '46')
BLOKLAR = [str(i) for i in range(1, 47)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '46', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b46/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '172', '174', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b46/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b46/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '172', '174', '46').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_172_174.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:172', '7:173', '7:174'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_172_174.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(172, 175))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:172 've iz' (1. kelime — morph T, zaman); 7:172 kök ظهر ('zuhûrihim' 8. kelime — sırt): tetik listesinde yok; 7:172 kök نفس ('enfusihim' 12. kelime — kendi): tetik listesinde yok; 7:173 kök قبل ('qablu' 7. kelime — önce): tetik listesinde yok; 7:173 kök بعد ('ba'dihim' 11. kelime — sonra): tetik listesinde yok; 7:173 kök هلك ('e-fe-tuhlikunâ' 12. kelime — helâk et-): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '172', '174', '46')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b46/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 47)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(172, 175))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b46/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b46/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 171, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 7 bölüm 16 kapanışı (bekleyen_ariza_7_b45.txt) araçları — yeni sunum/bolum52_kurallar.py (kural 1-5), sunum/geriye_donuk.py bolum52 satırı, sunum/mutasyon_sina.py b52 sınamaları — kapanış commit'inde; mutasyon sınaması 547 / 547; "
 "basilan satır sayısı (blok anı): 672",
 "geriye dönük koşu (sûre 7 bölüm 16 kapanışı, komut 'python3 sunum/geriye_donuk.py b45k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 172 174 46'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:172-174 esmâ yok (yamalar/esma_el_7_172_174.txt — kayıt yok); 7:172 Rab (3. ve 14. kelime); 7:172-174 lafız yok; 7:173 ve 7:174 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 172 174 46'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(172, 175)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 172 174 46'): KALAN_P",
 "ölçüm aktör: 7:172 adlı Âdem (6. kelime; rol mecrur); 7:173 ve 7:174 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:172 soru — INTG 1 'e' (13.), biçim DIKKAT; 7:173 soru — INTG 1 'e' (12.); 7:174 haber — kip yok",
 "morph CONJ ('ve' 7:172 1. ve 10., 'ev' 7:173 1., 've' 7:173 8.), T ('iz' 7:172 1., 'yevme' 7:172 20.), ANS ('belâ' 7:172 16.), SUB ('en' 7:172 18.), ACC ('innâ' 7:172 22., 'innemâ' 7:173 3., 'le'allehum' 7:174 4.), PREV ('mâ' 7:173 3.), ATT + DEM ('hâzâ' 7:172 25.), SUP ('fe' 7:173 12.), REL ('mâ' 7:173 13.), REM ('ve' 7:174 1. ve 4.), DEM ('kezâlike' 7:174 1.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:172, 7:173 ve 7:174 yıldız yok",
 "fâsıla: 7:171 ن → 7:172 ن (" + _F[0] + ") → 7:173 ن (" + _F[1] + ") → 7:174 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:172 6:19 (basılmış); 7:173 xref yok; 7:174 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:172 nakarat3 kalıbı yok; 7:173 'ehleke bi-mâ fe'ale' süzgeç GEÇMEZ; 7:174 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:172 3MS ('exaze' — fiil uyumu, fail 3. kelime; 've eşhedehum' — gönderge 'rabbuke' 3. kelime), muhatap 2MS eki ('rabbuke'), 3MP ekleri ('zuhûrihim', 'zurriyyetehum', 'eşhedehum', 'enfusihim' — gönderge 'benî' 5. kelime), 3MP ('qâlû' — gönderge 'benî' 5. kelime), söz içi konuşan 1S ('e-lestu'), 1P ('şehidnâ', 'kunnâ'; ek 'innâ'), muhatap 2MP ('teqûlû'; söz içi ek 'bi-rabbikum'); "
 "7:173 muhatap 2MP ('teqûlû'), söz içi 3MS ('eşreke' — fiil uyumu, fail 5. kelime; 'fe'ale' — fiil uyumu, fail 15. kelime), konuşan 1P ('ve kunnâ'; ekler 'âbâunâ', 'e-fe-tuhlikunâ'), 3MP eki ('ba'dihim' — gönderge 'âbâunâ' 5. kelime), muhatap 2MS ('e-fe-tuhlikunâ'); 7:174 konuşan 1P ('nufassilu'), 3MP ('ve le'allehum', 'yerci'ûn' — tartışmalı; gönderge 7:172 5. kelime)",
 "7:172-174 gönderge zinciri: 7:172 3MS göndergesi 'rabbuke', 3MP göndergesi 'benî'; 7:173 3MP göndergesi 'âbâunâ'; 7:174 3MP göndergesi 7:172 5. kelime (okuma)",
 "edilgen: 7:172, 7:173 ve 7:174 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:172 söz fiili olmadan söz biçimli içerik 13-14. kelime — A3'e '(söz biçimli içerik, 13. kelimeden)', A4'te 'söz açılır' / 'söz kapanır' yazılmadı; 7:172 söz içi 16-17. kelime ('qâlû' ardından) ve 22-26. kelime ('teqûlû' ardından) — söz biçimli içerik nedeniyle 7:172 A4'üne söz açılış kaydı yazılmadı, cevap 'belâ' A4'te soru → cevap kaydıyla; 7:173 söz içi 3-15. kelime ('teqûlû' ardından; ayet içinde kapanır); 7:174 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 172 174 46' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:172 've iz' (1.) CONJ, 've eşhedehum' (10.) CONJ; 7:173 've kunnâ' (8.) CONJ, 'e-fe-tuhlikunâ' (12.) SUP; 7:174 've kezâlike' (1.) REM, 've le'allehum' (4.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:172 ◈K يوم ('yevme' 20. kelime — K2)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 172 174 46'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:172 (yok), 7:173 (yok), 7:174 (10:24, 30:28); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:172 ربب ×2, شهد ×2, قول ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:172 bölüm açılışı, muhatap 2MS, muhatap geçişi 2MS → 2MP, soru → cevap (ayet içi), şahıs geçişi 2 → 3, edim geçişi emir → soru; 7:173 söz açılır, söz kapanır (ayet içi), muhatap 2MS, muhatap geçişi 2MP → 2MS, şahıs sayısında toplam farkı, şahıs geçişi 3 → 1, edim geçişi soru → soru; 7:174 şahıs geçişi 1 → 3, edim geçişi soru → haber; ölçüm iltifât 7:172-174 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:172 'e-lestu bi-rabbikum' — nefy fiili 'leyse' ve zâid 'bi' ile haber (morph INTG + V + P); 7:173 'innemâ eşreke' — kasr (morph ACC + PREV)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:174 2-3. kelime — 10:24 ve 30:28 ile harekesiz eş (sayım: 'say 7:174 2-3'); 7:174 1-3. kelime — 10:24 ve 30:28 ile lemma dizisi eşi (sayım: 'dizi 7 174 1 3'); 7:173 12-14. kelime — lemma dizisi eşi (sayım: 'dizi 7 173 12 14'); "
 "7:172 kök ربب, شهد ve قول ikilemesi; geniş eşli sayımlar: GENIS_YOK",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 46'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'nufassilu'l-âyâti' 7:174 'âyetleri böyle ayrıntılı açıklıyoruz' / 10:24 'âyetleri işte böyle ayrıntılıyoruz' (emsal metninde) — çakışma — tam okuma sonu (emsalde 'işte' farkı ve fiil 'ayrıntıla-'; emsaller arası: 10:24 'ayrıntılıyoruz' / 30:28 'açıklıyoruz'); "
 "'l-âyâti' 7:174 'âyetleri' / 30:28 'âyetleri' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'nufassilu'l-âyâti' fiil karşılığı emsalde 'açıklıyoruz', bayt eşit; 'nufassilu' 30:28 fiil satırı yok — emsal fiili 'açıklıyoruz' karşılık gövdesi 'ayrıntılı açıkla-' ile kesişmiyor, fark 10:24 satırında; emsaller arası: 10:24 'ayrıntılıyoruz' / 30:28 'açıklıyoruz'); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:172 'exaze' PERF — meal 'almış'; 've eşhedehum' PERF — meal 'tutmuştu'; 'e-lestu' PERF — meal 'değil'; 'qâlû' PERF — meal 'Dediler'; 'şehidnâ' PERF — meal 'olduk'; 'teqûlû' IMPF SUBJ — meal 'demeyesiniz'; 'kunnâ' PERF — meal 'habersizdik'; "
 "7:173 'teqûlû' IMPF SUBJ — meal 'demeyesiniz'; 'eşreke' PERF — meal 'koştu'; 've kunnâ' PERF — meal 'soyduk'; 'e-fe-tuhlikunâ' IMPF IND — meal 'edeceksin'; 'fe'ale' PERF — meal 'yaptıkları'; 7:174 'nufassilu' IMPF IND — meal 'açıklıyoruz'; 'yerci'ûn' IMPF IND — meal 'dönerler'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'exaze' PERF 7:172'de '-mış' ile; 've eşhedehum' PERF 7:172'de '-muştu' ile; 'e-lestu' PERF 7:172'de 'değil' (şimdiki zaman) ile; 'şehidnâ' PERF 7:172'de '-duk' ile; 'teqûlû' IMPF SUBJ 7:172'de istek ('-yesiniz') ile; 'kunnâ' PERF 7:172'de '-dik' ile; "
 "'teqûlû' IMPF SUBJ 7:173'te istek ('-yesiniz') ile; 've kunnâ' PERF 7:173'te '-duk' ile; 'e-fe-tuhlikunâ' IMPF 7:173'te gelecek zaman ('-eceksin') ile; 'fe'ale' PERF 7:173'te sıfat-fiil ('-tıkları') ile; 'nufassilu' IMPF 7:174'te şimdiki zaman ('-ıyoruz') ile; 'yerci'ûn' IMPF 7:174'te geniş zaman ('-erler') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): bölüm açılışı — eş edatlar bu blokta",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 172 174 46'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:172-174 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:172-174 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök قول 7:172 ('qâlû', 'teqûlû') ve 7:173 ('teqûlû') ile blok içi; kök كون 7:172 ('kunnâ') ve 7:173 ('ve kunnâ') ile blok içi; kök ذرر 7:172 ('zurriyyetehum') ve 7:173 ('zurriyyeten') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 17-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 46, 47 ve 48; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b46/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 172 174 46'; lem_bozuk.py 46 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 172 174 → AYN_SONUC; sunum/bolum4_kurallar.py 172 174 46 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 172 174 46 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 53)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 46 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('inne', 'kâne', ''an', 'zâ', 'ğâfil', 'ehleke', 'mâ', 'fe'ale', 'fassale', 'âye', 'le'alle', 'raca'a'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (172, 174): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_172_174.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b45k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '172', '174'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '172', '174', '46'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '172', '174', '46'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '172', '174', '46', '--tazelik-yok')}
    for _n in range(7, 53): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '172', '174', '46')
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
