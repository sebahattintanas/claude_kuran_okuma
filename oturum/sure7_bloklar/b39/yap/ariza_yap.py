# sûre 7 blok 39 (7:151-154) ARIZA oluşturucu — bölüm 14-2
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b39/olcum.txt'
os.environ['SAY2'] = '/home/claude/b39/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Buzağı; Mûsâ'nın dönüşü; yetmiş kişi'"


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
 ('7:152', "'fî hayâ dunyâ'", 2, 'say 7:152 10-12', "harekesiz 'fi'l-hayâti'd-dunyâ' (10-12. kelime)", ('dizi 7 152 10 12', 'fî hayâ dunyâ', '10-12', 'biçim farkı (dizi 7 152 10 12): 7:32 yazım eş')),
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

VF_YAZI = {151: {4: "'lî'", 5: "'ve li-exî'", 6: "'ve edxilnâ'", 9: "'ve ente'"}, 152: {5: "'se-yenâluhum'", 9: "'ve zilletun'", 13: "'ve kezâlike'"}, 153: {1: "'ve'llezîne'", 8: "'ve âmenû'", 13: "'le-ğafûrun'"}, 154: {1: "'ve lemmâ'", 8: "'ve fî'", 11: "'ve rahmetun'", 12: "'li'llezîne'", 14: "'li-rabbihim'"}}
sys.path.insert(0, '/home/claude/b39/yap')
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
open('/home/claude/b39/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '39')
BLOKLAR = [str(i) for i in range(1, 40)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '39', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b39/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '151', '154', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b39/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b39/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '151', '154', '39').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_151_154.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:151', '7:152', '7:153', '7:154'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_151_154.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(151, 155))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:152 kök دنو ('d-dunyâ' 12. kelime — dünya); 7:153 kök سوأ ('s-seyyiâti' 3. kelime — kötülük); 7:153 kök بعد ('ba'dihâ' 7. kelime, 'ba'dihâ' 12. kelime — sonra); 7:154 'lemmâ' ('ve lemmâ' 1. kelime — morph T, zaman): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '151', '154', '39')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b39/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 40)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(151, 155))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b39/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b39/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK4 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[3]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 150, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta yeni kök سكت (7:154 2. kelime 'sekete'; yamalar/yama_kok_7_154.py → kok_ekle_7.py, kok_turkce 1642; ölçüm yeniden alındı); araç kuralı değişmedi; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 628",
 "geriye dönük koşu (sûre 7 bölüm 13 kapanışı, komut 'python3 sunum/geriye_donuk.py b37k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 151 154 39'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:153 'inne rabbeke min ba'dihâ le-ğafûrun rahîm' (9-14. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Rab) ve 'rahîm' (14. kelime) için kural ''inne/enne' haberi' (Rab; morph ADJ ile 'ğafûr'un sıfatı) (yamalar/esma_el_7_151_154.txt); غَفُور ve رَحِيم lemmalarında önceki 'ilahi' kayıtlarıyla karar eş; 7:151, 7:152 ve 7:154 esmâ yok; 7:151-154 lafız yok; 7:151 Rab (2. kelime); 7:152 Rab (8. kelime); 7:153 Rab (10. kelime); 7:154 Rab (14. kelime) (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 151 154 39'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:153 esma_kayit 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor, muhur_el EVET): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(151, 155)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 151 154 39'): KALAN_P",
 "ölçüm aktör: 7:154 adlı Mûsâ (4. kelime, mecrur); 7:151, 7:152 ve 7:153 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:151 emir — IMPV 2 'ğfir' (3.), 've edxilnâ' (6.); 7:152 haber — FUT 1 'se-yenâluhum' (5.); 7:153 haber — EMPH 1 'le-ğafûrun' (13.); 7:154 haber — kip yok",
 "morph ACC ('inne' 7:152 1., 'inne' 7:153 9.), REL ('llezîne' 7:152 2., 've'llezîne' 7:153 1., 'li'llezîne' 7:154 12.), DEM, DIST ve ADDR ('ve kezâlike' 7:152 13.), T ('lemmâ' 7:154 1.), CIRC ('ve fî' 7:154 8.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:151 ★ (kaynak rab, z=1,62); 7:154 ★★★ (kaynak hapaks, z=3,28); 7:152 ve 7:153 yıldız yok",
 "fâsıla: 7:150 ن → 7:151 ن (" + _F[0] + ") → 7:152 ن (" + _F[1] + ") → 7:153 م (" + _F[2] + ") → 7:154 ن (" + _F[3] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:151 okunmuş 1 ayet; 7:152 xref yok; 7:153 16:110 (emsal olarak basıldı), 16:119 (basılmış); 7:154 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:152 'fî hayâ dunyâ' süzgeç GEÇMEZ; 7:151, 7:153 ve 7:154 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
  "7:151 3MS ('qâle' — gönderge 7:150 3. kelime), söz içi muhatap 2MS ('ğfir', 've edxilnâ'; ek 'rahmetike'; zamir 've ente'), söz içi konuşan 1S eki ('rabbi', 'lî', 've li-exî'), söz içi konuşan 1P eki ('ve edxilnâ'); "
 "7:152 3MP ('ttexazu' — gönderge 'llezîne' 2. kelime; ekler 'se-yenâluhum', 'rabbihim'), 3MS ('se-yenâluhum' — fiil uyumu, fail 6. kelime), konuşan 1P ('neczi'); "
 "7:153 3MP (''amilu', 'tâbû', 've âmenû' — gönderge 'llezîne' 1. kelime), 3FS eki ('ba'dihâ' 7. ve 12. kelime — gönderge 's-seyyiâti' 3. kelime), muhatap 2MS eki ('rabbeke'); "
 "7:154 adlı 'mûse' (4.); 3MS ('sekete' — fiil uyumu, fail 5. kelime; 'exaze' — gönderge 'mûse' 4. kelime), 3FS eki ('nusxatihâ' — gönderge 'l-elvâh' 7. kelime), 3MP ('hum', 'yerhebûn' — gönderge 'llezîne' 12. kelime; ek 'li-rabbihim')",
 "7:151-154 gönderge zinciri: 7:151 3MS göndergesi 7:150 3. kelime; 7:152 3MP göndergesi 'llezîne'; 7:153 3MP göndergesi 'llezîne', 3FS göndergesi 's-seyyiâti'; 7:154 3FS göndergesi 'l-elvâh', 3MP göndergesi 'llezîne' (okuma)",
 "edilgen: 7:151-154 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:151 söz içi 2-11. kelime ('qâle' 1. kelime ardından; ayet sonunda kapanır); 7:152, 7:153 ve 7:154 söz yok (anlatı); REM sapması 7:151 (9. kelime) — 've ente' söz içinde isim cümlesi başı, muhatap 2MS sürer; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 151 154 39' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:151 've li-exî' (5.) CONJ, 've edxilnâ' (6.) CONJ, 've ente' (9.) REM; 7:152 've zilletun' (9.) CONJ, 've kezâlike' (13.) REM; 7:153 've'llezîne' (1.) REM, 've âmenû' (8.) CONJ; 7:154 've lemmâ' (1.) REM, 've fî' (8.) CIRC, 've rahmetun' (11.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:152 ◈B حيي ('l-hayâti' 11. kelime — B4); 7:151, 7:153 ve 7:154 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 151 154 39'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 4 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:151 (yok), 7:152 (yok), 7:153 (16:110), 7:154 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:153 بعد ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:151 söz açılır, söz kapanır (ayet içi), muhatap 2MS, şahıs sayısında beraberlik (1. şahıs 4 · 2MS 4 — ölçüm baskın 2), şahıs geçişi 3 → 2, edim geçişi soru, yasak → emir; 7:152 şahıs geçişi 2 → 3, edim geçişi emir → haber; "
 "7:153 muhatap 2MS, şahıs geçişi yok, edim geçişi haber → haber; 7:154 şahıs geçişi yok, edim geçişi haber → haber; ölçüm iltifât 7:151-154 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:152 'se-yenâluhum ğadabun' — gelecek edatı, muzâri ve nekre fail (morph FUT + IMPF + N); 7:154 've lemmâ sekete 'an mûse'l-ğadabu' — istînâf 've', zaman edatı, mazi, 'an' ve belirli fail (morph REM + T + PERF + P + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:153 9-14. kelime — 16:110 ile harekesiz eş (sayım: 'say 7:153 9-14'); 7:153 9-14. kelime — 16:110 ile lemma dizisi eşi (sayım: 'dizi 7 153 9 14'); 7:152 10-12. kelime — 7:32 ile lemma dizisi eşi (sayım: 'dizi 7 152 10 12'); "
 "7:151 kök رحم ikilemesi; 7:153 kök بعد ikilemesi; geniş eşli sayımlar: 'say 7:152 10-12'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 39'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'inne rabbeke min ba'dihâ le-ğafûrun rahîm' 7:153 'şüphesiz Rabbin bunun ardından elbette bağışlayandır, merhamet edendir' / 16:110 'Rabbin bunun ardından elbette çok bağışlayan, çok merhamet edendir' (emsal metninde) — çakışma — tam okuma sonu ('inne' karşılığı 'şüphesiz' / emsalde karşılıksız, emsalde 'çok' pekiştirmesi); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:151 'qâle' PERF — meal 'Dedi'; 'ğfir' IMPV — meal 'bağışla'; 've edxilnâ' IMPV — meal 'sok'; "
 "7:152 'ttexazu' PERF — meal 'edinenlere'; 'se-yenâluhum' IMPF IND ('se' ile) — meal 'erişecek'; 'neczi' IMPF IND — meal 'cezalandırırız'; "
 "7:153 ''amilu' PERF — meal 'işleyen'; 'tâbû' PERF — meal 'tövbe eden'; 've âmenû' PERF — meal 'iman edenler'; "
 "7:154 'sekete' PERF ('lemmâ' ile) — meal 'yatışınca'; 'exaze' PERF — meal 'aldı'; 'yerhebûn' IMPF IND — meal 'korkanlar'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ttexazu' PERF 7:152'de sıfat-fiil ('-enlere') ile; 'neczi' IMPF 7:152'de geniş zaman ('-ırız') ile; ''amilu', 'tâbû', 've âmenû' PERF 7:153'te sıfat-fiil ('-en', '-enler') ile; 'sekete' PERF 7:154'te zarf-fiil ('-ınca') ile; 'yerhebûn' IMPF 7:154'te sıfat-fiil ('-anlar') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'fî' (bulunma eki / yönelme eki) — çakışma değil (yer bildirimi ve fiil yönetimi); 'hum' (karşılıksız / 'onlarla' / 'onları' / iyelik eki) — çakışma değil (ilgi zamirine dönen zamir, fiil yönetimi, nesne ve tamlama); 'inne' ('şüphesiz' / karşılıksız) — çakışma değil (tekit edatı; 7:150 söz içinde karşılıksız); 'le' ('elbette' / 'mutlaka' / karşılıksız) — çakışma değil (haber lâmı, cevap ve yemin lâmı); 'lemmâ' ('-ınca' / '-ünce') — çakışma değil (zarf-fiil, ünlü uyumu); 'li' ('için' / ayrılma eki / belirtme eki / karşılıksız) — çakışma değil (yarar bildirme, fiil yönetimi ve aidiyet); 'î' ('beni' / 'bana' / 'benden' / iyelik eki) — çakışma değil (nesne, fiil yönetimi, ayrılma ve tamlama)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 151 154 39'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:151-154 tarayıcı vermedi (cipa_tarama7_adaylari.json) — dua, anlatı ve hüküm, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:151-154 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök رحم 7:151 ('rahmetike', 'erhamu', 'r-râhimîn'), 7:153 ('rahîm') ve 7:154 ('ve rahmetun') ile blok içi; kök ربب 7:151 ('rabbi'), 7:152 ('rabbihim'), 7:153 ('rabbeke') ve 7:154 ('li-rabbihim') ile blok içi; kök غفر 7:151 ('ğfir') ve 7:153 ('le-ğafûrun') ile blok içi; kök غضب 7:152 ('ğadabun') ve 7:154 ('l-ğadabu') ile blok içi; kök أخذ 7:152 ('ttexazu') ve 7:154 ('exaze') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: أخذ (7:148, 7:150 / 7:152, 7:154), أخو (7:150 / 7:151), بعد (7:148, 7:150 / 7:153), ربب (7:149, 7:150 / 7:151, 7:152, 7:153, 7:154), رحم (7:149 / 7:151, 7:153, 7:154), هدي (7:148 / 7:154), عجل (7:148, 7:150 / 7:152), غضب (7:150 / 7:152, 7:154), غفر (7:149 / 7:151, 7:153), قول (7:149, 7:150 / 7:151), لوح (7:150 / 7:154); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 14-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 38, 39 ve 40; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b39/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 151 154 39'; lem_bozuk.py 39 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 151 154 → AYN_SONUC; sunum/bolum4_kurallar.py 151 154 39 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 151 154 39 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 50)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 39 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('fî', 'hayâ', 'dunyâ', 'inne', 'rabb', 'min', 'ba'd', 'ğafûr', 'rahîm'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (151, 154): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_151_154.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b37k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '151', '154'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '151', '154', '39'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '151', '154', '39'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '151', '154', '39', '--tazelik-yok')}
    for _n in range(7, 50): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '151', '154', '39')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49 = [_R['B%d' % _n].splitlines() for _n in range(6, 50)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
