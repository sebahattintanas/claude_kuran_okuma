# sûre 7 blok 44 (7:166-168) ARIZA oluşturucu — bölüm 16-2
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b44/olcum.txt'
os.environ['SAY2'] = '/home/claude/b44/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Cumartesi; Kitab\'ın mirasçıları; dağın kaldırılması'"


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
 ('7:167', "'yesûmu sû' 'azâb'", 2, 'say 7:167 10-12', "harekesiz 'yesûmuhum sû'e'l-'azâbi' (10-12. kelime)", ('dizi 7 167 10 12', "yesûmu sû' 'azâb", '10-12', 'biçim farkı (dizi 7 167 10 12): 7:141 fiil çekimi, zamir eki')),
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

VF_YAZI = {166: {1: "'fe-lemmâ'", 8: "'lehumu'"}, 167: {1: "'ve iz'", 4: "'le-yeb'asenne'", 15: "'le-serî'u'", 17: "'ve innehû'", 18: "'le-ğafûrun'"}, 168: {1: "'ve qatta'nâhum'", 2: "'fi'l-ardi'", 7: "'ve minhum'", 10: "'ve belevnâhum'", 11: "'bi'l-hasenâti'", 12: "'ve's-seyyiâti'"}}
sys.path.insert(0, '/home/claude/b44/yap')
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
open('/home/claude/b44/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '44')
BLOKLAR = [str(i) for i in range(1, 45)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '44', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b44/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '166', '168', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b44/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b44/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '166', '168', '44').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_166_168.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:166', '7:167', '7:168'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_166_168.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(166, 169))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:166 'fe-lemmâ' (1. kelime — morph T, zaman); 7:167 've iz' (1. kelime — morph T, zaman); 7:167 kök أذن ('te'ezzene' 2. kelime — bildir-): tetik listesinde yok; 7:167 kök سوأ ('sû'e' 11. kelime — kötü): tetik listesinde yok; 7:168 kök قطع ('ve qatta'nâhum' 1. kelime — ayır-): tetik listesinde yok; 7:168 kök سوأ ('s-seyyiâti' 12. kelime — kötülük): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '166', '168', '44')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b44/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 45)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(166, 169))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b44/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b44/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 165, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; "
 "basilan satır sayısı (blok anı): 661",
 "geriye dönük koşu (sûre 7 bölüm 15 kapanışı, komut 'python3 sunum/geriye_donuk.py b42k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 166 168 44'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:167 've innehû le-ğafûrun rahîm' (17-19. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Rab) ve 'rahîm' (19. kelime) için kural ''inne/enne' haberi' (Rab; morph ADJ ile 'ğafûr'un sıfatı) (yamalar/esma_el_7_166_168.txt); غَفُور ve رَحِيم lemmalarında önceki 'ilahi' kayıtlarıyla karar eş; 7:166 ve 7:168 esmâ yok; 7:166-168 lafız yok; 7:167 Rab (3. ve 14. kelime); 7:166 ve 7:168 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 166 168 44'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:167 esma_kayit 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor, muhur_el EVET): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(166, 169)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 166 168 44'): KALAN_P",
 "ölçüm aktör: 7:166, 7:167 ve 7:168 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:166 emir — IMPV 1 'kûnû' (9.); 7:167 haber — EMPH 4 'le' (4.), 'n' (4.), 'le' (15.), 'le' (18.); 7:168 haber — kip yok",
 "morph REL ('mâ' 7:166 4., 'men' 7:167 9.), ACC ('inne' 7:167 13. ve 17., 'le'alle' 7:168 13.), LOC ('dûne' 7:168 8.), DEM ('zâlike' 7:168 9.), T ('fe-lemmâ' 7:166 1., 've iz' 7:167 1.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:167 ★ (kaynak rab, z=1,92); 7:166 ve 7:168 yıldız yok",
 "fâsıla: 7:165 ن → 7:166 ن (" + _F[0] + ") → 7:167 م (" + _F[1] + ") → 7:168 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:166 2:65 (emsal olarak basıldı); 7:167 2:49 (basılmış), 6:165 (basılmış), 7:141 (basılmış), 14:6 (basılmış); 7:168 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:167 'yesûmu sû' 'azâb' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:166 3MP (''atev', 'nuhû' — gönderge 7:165 12. kelime; edilgen 'nuhû' — nâib fâil zamir; zamir 'lehumu'), 3MS eki (''anhu' — gönderge 'mâ' 4. kelime), konuşan 1P ('qulnâ'), söz içi muhatap 2MP ('kûnû'); 7:167 3MS ('te'ezzene' — fiil uyumu, fail 3. kelime; 'le-yeb'asenne' — gönderge 'rabbuke' 3. kelime; 'yesûmuhum' — gönderge 'men' 9. kelime; ek 've innehû' — gönderge 'rabbeke' 14. kelime), muhatap 2MS eki ('rabbuke', 'rabbeke'), 3MP eki (''aleyhim', 'yesûmuhum' — gönderge 7:166 8. kelime); "
 "7:168 konuşan 1P ('ve qatta'nâhum', 've belevnâhum'), 3MP ('yerci'ûn'; ekler 've qatta'nâhum', 've belevnâhum', 'minhumu', 've minhum', 'le'allehum' — gönderge 7:166 8. kelime)",
 "7:166-168 gönderge zinciri: 7:166 3MP göndergesi 7:165 12. kelime, 3MS göndergesi 'mâ'; 7:167 3MS göndergesi 'rabbuke', 'men' ve 'rabbeke', 3MP göndergesi 7:166 8. kelime; 7:168 3MP göndergesi 7:166 8. kelime (okuma)",
 "edilgen: 7:166 'nuhû' (5. kelime; ölçüm EDİLGEN 1/4 fiil); 7:167 ve 7:168 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:166 söz içi 9-11. kelime ('qulnâ lehumu' ardından; ayet sonunda kapanır); 7:167 söz yok; 7:168 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 166 168 44' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:166 'fe-lemmâ' (1.) REM; 7:167 've iz' (1.) REM, 've innehû' (17.) CONJ; 7:168 've qatta'nâhum' (1.) REM, 've minhum' (7.), 've belevnâhum' (10.), 've's-seyyiâti' (12.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:167 ◈K يوم ('yevmi' 7. kelime — K2); 7:168 ◈K أرض ('l-ardi' 3. kelime — K1)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 166 168 44'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:166 (2:65), 7:167 (yok), 7:168 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:167 ربب ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:166 edilgen 'nuhû', söz açılır, söz kapanır (ayet içi), şahıs geçişi yok, edim geçişi haber → emir; 7:167 muhatap 2MS, şahıs geçişi yok, edim geçişi emir → haber; 7:168 şahıs geçişi yok, edim geçişi haber → haber; ölçüm iltifât 7:166-168 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:168 'minhumu's-sâlihûne ve minhum dûne zâlike' — öne alınmış haber ve mübteda; sonraki cümlede mübteda mahzuf (morph P + N + CONJ + P + LOC + DEM)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:166 9-11. kelime — 2:65 ile harekesiz eş (sayım: 'say 7:166 9-11'); 7:166 7-11. kelime — 2:65 ile öneksiz eş (sayım: 'say 7:166 7-11 --on'); 7:166 8-11. kelime — 2:65 ile lemma dizisi eşi (sayım: 'dizi 7 166 8 11'); "
 "7:167 13-19. kelime — 6:165 ile lemma dizisi eşi (sayım: 'dizi 7 167 13 19'); 7:167 10-12. kelime — 2:49, 7:141 ve 14:6 ile lemma dizisi eşi (sayım: 'dizi 7 167 10 12'); 7:167 kök ربب ikilemesi; geniş eşli sayımlar: 'say 7:167 18-19'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 44'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'qulnâ' 7:166 'dedik' / 2:65 'demiştik' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı 'lehumu kûnû qiradeten xâsi'în' dışında; emsalde fiil sonda, söz tırnak içinde; 'say 7:166 7-11 --on' 2:65 ile öneksiz eş); "
 "'lehumu' 7:166 'onlara' / 2:65 'onlara' (emsal metninde) — çakışma değil (bayt eşit; daraltılmış kalıp — bag kalıbı 'lehumu kûnû qiradeten xâsi'în' mealde bitişik değil); "
 "'kûnû qiradeten xâsi'în' 7:166 'Aşağılanmış maymunlar olun' / 2:65 'Aşağılanmış maymunlar olun' (emsal metninde) — çakışma değil (bayt eşit; daraltılmış kalıp — bag kalıbı 'lehumu kûnû qiradeten xâsi'în' mealde bitişik değil); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:166 ''atev' PERF — meal 'baş kaldırdıklarında'; 'nuhû' PERF edilgen — meal 'Yasaklandıkları'; 'qulnâ' PERF — meal 'dedik'; 'kûnû' IMPV — meal 'olun'; 7:167 'te'ezzene' PERF — meal 'bildirmişti'; 'le-yeb'asenne' IMPF IND — meal 'göndereceğini'; 'yesûmuhum' IMPF IND — meal 'tattıracak'; "
 "7:168 've qatta'nâhum' PERF — meal 'ayırdık'; 've belevnâhum' PERF — meal 'sınadık'; 'yerci'ûn' IMPF IND — meal 'dönerler'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): ''atev' PERF 7:166'da zarf-fiil ('-dıklarında') ile; 'nuhû' PERF 7:166'da sıfat-fiil ('-dıkları') ile; 'le-yeb'asenne' IMPF 7:167'de sıfat-fiil ('-eceğini') ile; 'yesûmuhum' IMPF 7:167'de sıfat-fiil ('-acak') ile; 'te'ezzene' PERF 7:167'de '-mişti' ile; "
 "'yerci'ûn' IMPF 7:168'de geniş zaman ('-erler') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ''an' (ayrılma eki / belirtme eki / karşılıksız) — çakışma değil (fiil yönetimi); 'bi' ('-la' / '-le' / 'sebebiyle' / karşılıksız) — çakışma değil (araç, sebep ve ünlü uyumu); 'fî' (bulunma eki / karşılıksız) — çakışma değil (yer ve zaman); 'him' ('onlara' / 'üzerlerine' / iyelik eki) — çakışma değil (fiil yönetimi ve tamlama); 'ilâ' ('kadar' / 'karşı') — çakışma değil (zaman sınırı ve yönelme); 'ke' ('böyle' / iyelik eki) — çakışma değil (benzetme edatı ve 2MS zamiri); 'lemmâ' ('-dıklarında' / '-tuklarında') — çakışma değil (ünsüz uyumu); 'li' ('niçin' / yönelme eki) — çakışma değil (soru ve fiil yönetimi); 'mâ' ('-anı' / '-dıkları' / '-maları') — çakışma değil (ilgi zamiri ve masdar); 'zâ' ('bundan' / 'böyle') — çakışma değil (benzetme ve ayrılma); 've' ('de' / 'ise' / 've' / karşılıksız) — çakışma değil (atıf, karşıtlık ve cümle başı)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 166 168 44'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:168 tarayıcı adayı (kök أرض; işaret C_recâ) — çıpa değil (anlatı, doğa iddiası yok); 7:166 ve 7:167 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:168 ('l-hasenâti' / 's-seyyiâti'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök سوأ 7:167 ('sû'e') ve 7:168 ('s-seyyiâti') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: أمم (7:164 / 7:168), بلو (7:163 / 7:168), ربب (7:164 / 7:167), سوأ (7:165 / 7:167, 7:168), عذب (7:164, 7:165 / 7:167), قول (7:164 / 7:166), قوم (7:164 / 7:167), كون (7:163, 7:165 / 7:166), نهي (7:165 / 7:166), يوم (7:163 / 7:167); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 16-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 43, 44 ve 45; bölüm açılışı blok 43; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b44/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 166 168 44'; lem_bozuk.py 44 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 166 168 → AYN_SONUC; sunum/bolum4_kurallar.py 166 168 44 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 166 168 44 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 52)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 44 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('qâle', 'kâne', 'qirade', 'xâsi'', 'yesûmu' (morph LEM ham biçim), 'sû'', ''azâb', 'inne', 'rabb', 'serî'', ''iqâb', 'ğafûr', 'rahîm'); joker '_' önek lemmalı ya da lemmasız öğede ('lehumu' 8. kelime — 'dizi 7 166 8 11'; dizi aracı önek lemmasını öğe saymıyor); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (166, 168): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_166_168.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b42k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '166', '168'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '166', '168', '44'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '166', '168', '44'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '166', '168', '44', '--tazelik-yok')}
    for _n in range(7, 52): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '166', '168', '44')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51 = [_R['B%d' % _n].splitlines() for _n in range(6, 52)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
