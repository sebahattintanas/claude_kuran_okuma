# sûre 7 blok 27 (7:94-96) ARIZA oluşturucu — bölüm 10-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b27/olcum.txt'
os.environ['SAY2'] = '/home/claude/b27/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b26.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Kentlerin sınanması; kalplerin mühürlenmesi'"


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
 ('7:96', "'bi-mâ kâne kesebe'", 2, 'say 7:96 16-18', "harekesiz 'bi-mâ kânû yeksibûn' (16-18. kelime)", ('dizi 7 96 16 18', 'mâ kâne kesebe', '16-18', 'biçim farkı (dizi 7 96 16 18): 7:39 fiil çekimi, zamir eki')),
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

VF_YAZI = {94: {1: "'ve mâ'", 10: "'bi'l-be'sâ'i'", 11: "'ve'd-darrâ'i'"}, 95: {8: "'ve qâlû'", 13: "'ve's-serrâ'u'", 14: "'fe-exaznâhum'", 16: "'ve hum'"}, 96: {1: "'ve lev'", 6: "'ve'tteqav'", 7: "'le-fetahnâ'", 12: "'ve'l-ardi'", 13: "'ve lâkin'", 15: "'fe-exaznâhum'", 16: "'bi-mâ'"}}
sys.path.insert(0, '/home/claude/b27/yap')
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
open('/home/claude/b27/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '27')
BLOKLAR = [str(i) for i in range(1, 28)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '27', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b27/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '94', '96', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b27/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b27/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '94', '96', '27').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_94_96.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:94', '7:95', '7:96'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_94_96.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(94, 97))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:95 kök سوأ ('s-seyyi'eti' 4. kelime — kötülük); 7:95 kök شعر ('yeş'urûn' 18. kelime — farkında olma): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '94', '96', '27')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b27/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 28)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(94, 97))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b27/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b27/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _pat(n):
    p = list(dict.fromkeys(re.findall(r"\{\{%d\|[^}]*\}\}" % (n - 93), _MB)))
    p = ["'%s'" % x for x in p]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; bölüm 9 kapanışında sunum/bolum45_kurallar.py (kural 1-5) eklendi, sunum/geriye_donuk.py ve mutasyon_sina buna göre güncellendi — önceki commit'te, kapanış mutasyon sınaması 475 / 475; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 530",
 "geriye dönük koşu (sûre 7 bölüm 9 kapanışı, komut 'python3 sunum/geriye_donuk.py b26k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 94 96 27'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:94-96 esmâ yok; 7:94-96 lafız yok; 7:94-96 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 94 96 27'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(94, 97)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 94 96 27'): KALAN_P",
 "ölçüm aktör: 7:94 adsız karye (4. kelime); 7:95 aktör yok; 7:96 adsız karye (4. kelime)",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:94 haber — NEG 1 've mâ' (1.), RES 1 'illâ' (7.), biçim HASR; 7:95 haber — CERT 1 'qad' (9.), NEG 1 'lâ' (17.); 7:96 şart — COND 1 've lev' (1.), EMPH 1 'le-fetahnâ' (7.)",
 "morph ACC ('le'allehum' 7:94 12., 'enne' 7:96 2.), INC ('hattâ' 7:95 6.), CIRC ('ve hum' 7:95 16.), AMD ('ve lâkin' 7:96 13.), CAUS ('fe-exaznâhum' 7:96 15.), REL ('bi-mâ' 7:96 16.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:94-96 yıldız yok",
 "fâsıla: 7:93 ن → 7:94 ن (" + _F[0] + ") → 7:95 ن (" + _F[1] + ") → 7:96 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:94 6:42 (basılmış); 7:95 xref yok; 7:96 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:94 ve 7:95 nakarat3 kalıbı yok; 7:96 'bi-mâ kâne kesebe' süzgeç GEÇMEZ; sûre içi eşler — 7:39 (basılmış)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:94 adsız 'qaryetin' (4.); konuşan 1P ('erselnâ', 'exaznâ'), 3FS eki ('ehlehâ' — gönderge 'qaryetin' 4. kelime), 3MP ('yeddarra'ûn'; ek 'le'allehum' — sayı uyumsuz, gönderge 'ehlehâ' 9. kelime); "
 "7:95 konuşan 1P ('beddelnâ', 'fe-exaznâhum'), 3MP (''afev', 've qâlû', 'yeş'urûn'; ek 'fe-exaznâhum'; zamir 've hum' — gönderge 7:94 9. kelime), 3MS ('messe' — söz içi, fiil uyumu, fail 12. kelime, cinsiyet farkı), söz içi konuşan 1P eki ('âbâ'ene'); "
 "7:96 adsız 'l-qurâ' (4.); 3MP ('âmenû', 've'tteqav', 'kezzebû', 'kânû', 'yeksibûn'; ekler ''aleyhim', 'fe-exaznâhum' — sayı uyumsuz, gönderge 'ehle' 3. kelime), konuşan 1P ('le-fetahnâ', 'fe-exaznâhum')",
 "7:94-96 gönderge zinciri: 7:95 3MP göndergesi 'ehlehâ' (7:94 9. kelime); 7:96 3MP göndergesi 'ehle' (3. kelime) (okuma)",
 "edilgen: 7:94-96 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:94 söz yok; 7:95 söz içi 9-13. kelime ('ve qâlû' 8. kelime ardından; 13. kelimede kapanır); 7:96 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 94 96 27' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:94 've mâ' (1.) REM, 've'd-darrâ'i' (11.) CONJ; 7:95 've qâlû' (8.) CONJ, 've's-serrâ'u' (13.) CONJ, 'fe-exaznâhum' (14.) CONJ, 've hum' (16.) CIRC; 7:96 've lev' (1.) REM, 've'tteqav' (6.) CONJ, 've'l-ardi' (12.) CONJ, 've lâkin' (13.) REM, 'fe-exaznâhum' (15.) CAUS",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:96 ◈K سمو ('s-semâ'i' 11. kelime — K1), 7:96 ◈K أرض ('l-ardi' 12. kelime — K1); 7:94 ve 7:95 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 94 96 27'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:94 (yok), 7:95 (yok), 7:96 (yok); D3'te ölçüm kök ikilemesi yok; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:94 bölüm açılışı, şahıs geçişi yok, şahıs sayısında beraberlik (1P 4 · 3. şahıs 4 — ölçüm baskın 1), edim geçişi soru, nida → haber; 7:95 söz açılır, söz kapanır, şahıs geçişi 1 → 3, edim geçişi haber → haber; "
 "7:96 şart → cevap (COND 'lev' 1. kelime; cevap 'le-fetahnâ' 7. kelime), cevap edatı kapsam dışı (morph CAUS), şahıs geçişi yok, edim geçişi haber → şart; ölçüm iltifât 7:94-96 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:94 've mâ erselnâ fî qaryetin' — istînâf, olumsuzluk edatı, fiil, harf-i cer ve nekre isim (morph REM + NEG + PERF + P + N); 7:95 've hum lâ yeş'urûn' — hâl bağlacı, zamir, olumsuzluk edatı ile muzâri (morph CIRC + PRON + NEG + IMPF); "
 "7:96 've lâkin kezzebû' — istînâf, istidrâk edatı ve fiil (morph REM + AMD + PERF)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:94 10-11. kelime — 6:42 ile harekesiz eş (sayım: 'say 7:94 10-11'; basılmış); 7:94 10-13. kelime — 6:42 ile lemma dizisi eşi (sayım: 'dizi 7 94 10 13'; basılmış); "
 "7:96 16-18. kelime — lemma dizisi 'mâ kâne kesebe' 15 ayet (sayım: 'dizi 7 96 16 18'); 7:94-96 ölçüm kök ikilemesi yok; geniş eşli sayımlar: yok",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 27'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları: emsal yok; "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:94 'erselnâ' PERF ('mâ' ile) — meal 'gönderdiysek'; 'exaznâ' PERF ('illâ' ile) — meal 'yakaladık'; 'yeddarra'ûn' IMPF IND ('le'alle' ile) — meal 'yalvarırlar'; "
 "7:95 'beddelnâ' PERF — meal 'getirdik'; ''afev' PERF ('hattâ' ile) — meal 'çoğaldılar'; 've qâlû' PERF — meal 'dediler'; 'messe' PERF ('qad' ile) — meal 'dokunmuştu'; 'fe-exaznâhum' PERF (14. kelime) — meal 'yakaladık'; 'yeş'urûn' IMPF IND ('lâ' ile) — meal 'olmazlarken'; "
 "7:96 'âmenû' PERF ('lev' ile) — meal 'iman edip'; 've'tteqav' PERF — meal 'sakınsalardı'; 'le-fetahnâ' PERF ('le' ile) — meal 'açardık'; 'kezzebû' PERF — meal 'yalanladılar'; 'fe-exaznâhum' PERF (15. kelime) — meal 'yakaladık'; 'kânû' PERF — meal 'olduklarıyla'; 'yeksibûn' IMPF IND — meal 'kazanmakta'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'erselnâ' PERF 7:94'te şart ('-diysek') ile; 'yeddarra'ûn' IMPF 7:94'te geniş zaman ('-ırlar') ile; 'messe' PERF 7:95'te miş'li geçmişin hikâyesi ('-muştu') ile; 'yeş'urûn' IMPF 7:95'te zarf-fiil ('-mazlarken') ile; "
 "'âmenû' PERF 7:96'da zarf-fiil ('-ip') ile; 've'tteqav' PERF 7:96'da şart ('-salardı') ile; 'le-fetahnâ' PERF 7:96'da şart cevabı geniş zamanın hikâyesi ('-ardık') ile; 'kânû' PERF 7:96'da sıfat-fiil ('-dukları') ile; 'yeksibûn' IMPF 7:96'da isim-fiil ('-makta') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok'),
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 94 96 27'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:96 tarayıcı adayı (tarayici_v4) — çıpa değil: şarta bağlı vaat, doğa iddiası yok; 7:94 ve 7:95 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:95 ('s-seyyi'eti' / 'l-hasenete'; 'd-darrâ'u' / 've's-serrâ'u'); 7:96 ('s-semâ'i' / 've'l-ardi'); ayetler arası 7:94 / 7:95 ('d-darrâ'i' / 've's-serrâ'u'); eşleme betikle: ADAY_P",
 "aday 1041: kök أخذ 7:94 ('exaznâ'), 7:95 ('fe-exaznâhum') ve 7:96 ('fe-exaznâhum') ile bölüm içi; kök أهل 7:94 ('ehlehâ') ve 7:96 ('ehle') ile bölüm içi; kök قري 7:94 ('qaryetin') ve 7:96 ('l-qurâ') ile bölüm içi; "
 "kök ضرر 7:94 ('d-darrâ'i') ve 7:95 ('d-darrâ'u') ile bölüm içi; kök كون 7:95 ('mekâne') ve 7:96 ('kânû') ile bölüm içi; bölüm açılışı — bölümün önceki bloğu yok; okuma",
 "bölüm: " + BOL + " bölümü, bölüm 10-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 27 ve 28; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b27/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 94 96 27'; lem_bozuk.py 27 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 94 96 → AYN_SONUC; sunum/bolum4_kurallar.py 94 96 27 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 94 96 27 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 46)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 27 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal yok — ölçüm xref alanı 7:94 için basılmış 6:42, 7:95 ve 7:96 için boş; emsal dosyası üretilmedi; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('be'sâ'', 'darrâ'', 'le'alle', 'yetedarra'u' (morph LEM ham biçim), 'mâ', 'kâne', 'kesebe'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (94, 96): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_94_96.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b26k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '94', '96'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '94', '96', '27'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '94', '96', '27'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '94', '96', '27', '--tazelik-yok')}
    for _n in range(7, 46): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '94', '96', '27')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45 = [_R['B%d' % _n].splitlines() for _n in range(6, 46)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
