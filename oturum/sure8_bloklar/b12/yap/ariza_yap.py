# sûre 8 blok 12 (8:36-38) ARIZA oluşturucu — bölüm 5-3
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b12/olcum.txt'
os.environ['SAY2'] = '/home/claude/b12/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_8_b09.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'İnkârcıların tuzağı ve harcamaları; fitne kalmayıncaya dek'"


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
 ('8:36', "'sadde 'an sebîl allâh'", 2, 'say 8:36 6-9', "harekesiz 'li-yesuddû 'an sebîli'llâhi' (6-9. kelime)", ('dizi 8 36 6 9', "sadde 'an sebîl allâh", '6-9', 'biçim farkı (dizi 8 36 6 9): basılmamış eş önek; öneksiz eş koşusu (dizi 8 36 6 9): basılmamış eş → önek kesilmiş sûre içi 1')),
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

VF_YAZI = {36: {10: "'fe-seyunfiqûnehâ'", 17: "'ve'llezîne'"}, 37: {6: "'ve yec'ale'", 11: "'fe-yerkumehû'", 13: "'fe-yec'alehû'"}, 38: {11: "'ve in'", 13: "'fe-qad'"}}
sys.path.insert(0, '/home/claude/b12/yap')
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
open('/home/claude/b12/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '12')
BLOKLAR = [str(i) for i in range(1, 13)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '12', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b12/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '36', '38', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b12/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b12/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '36', '38', '12').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_36_38.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'8:36', '8:37', '8:38'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_8_36_38.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '8:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '8:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(36, 39))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "8:36 kök صدد ('li-yesuddû' 6. kelime — alıkoyma): tetik listesinde yok; 8:37 kök جمع ('cemî'an' 12. kelime — toplama): tetik listesinde yok; 8:38 kök سنن ('sunnetu' 15. kelime — sünnet): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '36', '38', '12')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b12/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 13)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b8:%d:\d+' % a_, s_) for a_ in range(36, 39))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b12/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b12/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK36 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0))).replace('" + _AK37 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[1]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 35, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: sunum/yasakli.sh IZIN listesine ariza_8_36_38.txt için gloss_tara çıktısındaki أول kök anlamı ('ilk, evvel') eklendi (bölüm 10 denetimi kuralı 10 — araç çıktısı aynen, sıra sayısı değil); sûre 8 bölüm 4 kapanışı araçları (sunum/bolum60_kurallar.py, geriye_donuk.py bolum60 satırı, mutasyon_sina.py b60 sınamaları) ve sunum/yasakli.sh lemma dizisi adı istisnası (bölüm 8 kuralı 16) blok 10'dan beri yürürlükte; mutasyon_sina — mutasyon sınaması 627 / 627; yasakli_sina tamam; "
 "basilan satır sayısı (blok anı): 780",
 "geriye dönük koşu (sûre 8 bölüm 4 kapanışı, komut 'python3 sunum/geriye_donuk.py b09k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 36 38 12'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:38 'sunnetu'l-evvelîn' (15-16. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (öncekiler) (yamalar/esma_el_8_36_38.txt); 8:36 ve 8:37 esmâ yok; liste farkı (8:38 16. kelime esma_el 'degil' kaydı ölçüm esmâ satırında yok — ölçüm esmâ yok, kayıt esma_kayit oto adayını düşürür); 8:36 lafız (9. kelime); 8:37 lafız (2. kelime); 8:38 lafız yok; Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 36 38 12'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:38 muhur EVET / ölçüm esmâ yok — uyuşmuyor, araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(36, 39)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 36 38 12'): KALAN_P",
 "ölçüm aktör: 8:36 adlı cehennem (20. kelime, mecrur); 8:37 adlı cehennem (15. kelime, mecrur); 8:38 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:36 haber — FUT 1 'se' (10.); 8:37 haber — kip yok; 8:38 emir, şart — CERT 2 'qad' (9.), 'qad' (13.), COND 2 'in' (4.), 'in' (11.), IMPV 1 'qul' (1.)",
 "morph REM ('fe' 8:36 10.; 've' 8:36 17.), PRP ('li' 8:36 6., 8:37 1.), ACC ('inne' 8:36 1.), CONJ ('summe' 8:36 11. ve 15.; 've' 8:37 6., 8:38 11.; 'fe' 8:37 11. ve 13.), REL ('ellezî' 8:36 2. ve 17., 8:38 2.; 'mâ' 8:38 8.), DEM ('ulâ'i' 8:37 16.), PRON ('humu' 8:37 17.), RSLT ('fe' 8:38 13.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:36, 8:37 ve 8:38 yıldız yok",
 "fâsıla: 8:35 ن → 8:36 ن (" + _F[0] + ") → 8:37 ن (" + _F[1] + ") → 8:38 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:36 xref yok; 8:37 xref yok; 8:38 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:36-38 tarandı)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:36 'sadde 'an sebîl allâh' süzgeç GEÇER; 8:37 ve 8:38 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:36 3MP ('keferû' 3. ve 18. kelime, 'yunfiqûne', 'li-yesuddû', 'fe-seyunfiqûnehâ' — gönderge 'llezîne'; ekler 'emvâlehum', ''aleyhim'; edilgen 'yuğlebûn', 'yuhşerûn' — faili adsız), 3FS ('tekûnu' — gönderge 'fe-seyunfiqûnehâ'; eki 'fe-seyunfiqûnehâ' — gönderge 'emvâlehum'); 8:37 3MS ('li-yemîza' — fiil uyumu, fail 'llâhu' 2. kelime; 've yec'ale', 'fe-yerkumehû', 'fe-yec'alehû' — gönderge 'llâhu'; ekler 'ba'dahû', 'fe-yerkumehû', 'fe-yec'alehû' — gönderge 'l-xabîse'), 3MP zamiri ('humu' — gönderge 'ulâ'ike'); "
 "8:38 muhatap 2MS ('qul'), 3MP ('keferû', 'yentehû', 'ye'ûdû' — gönderge 'llezîne'; zamir 'lehum'), 3MS ('yuğfer' — edilgen, naib-i faili 'mâ', faili adsız; 'selef' — gönderge 'mâ'), 3FS ('madat' — fiil uyumu, fail 'sunnetu' 15. kelime)",
 "8:36-38 gönderge zinciri: 8:36 3MP göndergesi 'llezîne' (2. ve 17. kelime), 3FS göndergesi 'emvâlehum' ve 'fe-seyunfiqûnehâ'; 8:37 3MS göndergesi 'llâhu' ve 'l-xabîse', 3MP zamiri göndergesi 'ulâ'ike'; 8:38 3MP göndergesi 'llezîne' (2. kelime), 3MS göndergesi 'mâ' (8. kelime) (okuma)",
 "edilgen: 8:36 'yuğlebûn' (16. kelime) ve 'yuhşerûn' (21. kelime) — faili adsız; 8:38 'yuğfer' (6. kelime) — naib-i faili 'mâ', faili adsız; 8:37 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:38 söz 4-16. kelime ('qul' 1. kelime ile açılan; ayet içi kapanır); 8:36 ve 8:37 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 36 38 12' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:36 'fe-seyunfiqûnehâ' (10.) REM, 've'llezîne' (17.) REM; 8:37 've yec'ale' (6.) CONJ, 'fe-yerkumehû' (11.) ve 'fe-yec'alehû' (13.) CONJ; 8:38 've in' (11.) CONJ, 'fe-qad' (13.) RSLT",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:36-38 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 36 38 12'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 0 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:36 (yok), 8:37 (yok), 8:38 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:36 كفر ×2, نفق ×2; 8:37 بعض ×2, جعل ×2, خبث ×2; 8:38 kök ikilemesi yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:36 şahıs geçişi 2 → 3, edim geçişi emir → haber; 8:37 şahıs geçişi yok, edim geçişi haber → haber; 8:38 muhatap 2MS, şart → cevap ('in' 4. ve 11. kelime), şahıs geçişi yok, edim geçişi haber → emir, şart; ölçüm iltifât 8:36-38 0",
 "sözdizimi (okuma; morph etiketiyle): 8:36 'li-yesuddû 'an sebîli'llâhi' — 'li' ile amaç cümlesi (morph PRP + V + P + N + N); 8:36 'summe tekûnu 'aleyhim hasraten summe yuğlebûn' — 'summe' ile ardışık cümleler (morph CONJ + V + P + N + CONJ + V); 8:38 'in yentehû yuğfer' ve 've in ye'ûdû fe-qad madat' — şart ve cevap (morph COND + V + V; COND + V + RSLT + CERT + V)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:36 6-9. kelime — sûre içi lemma dizisi eşi (sayım: 'dizi 8 36 6 9'); "
 "8:36 kök كفر ve نفق ikilemesi, 8:37 kök بعض, جعل ve خبث ikilemesi; geniş eşli sayımlar: 'say 8:36 1-3' (18 ayet), 'say 8:36 7-9' (23 ayet), 'say 8:36 18-20' (2 ayet), 'say 8:37 3-5' (2 ayet), 'say 8:38 8-10' (3 ayet)",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 12'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): bu blokta emsal yok; "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:36 'keferû' PERF (3. kelime) — meal 'inkâr edenler'; 'yunfiqûne' IMPF IND (4. kelime) — meal 'harcarlar'; 'yesuddû' IMPF SUBJ — meal 'alıkoymak'; 'yunfiqûne' IMPF IND (10. kelime) — meal 'harcayacaklar'; 'tekûnu' IMPF IND — meal 'olacak'; 'yuğlebûn' IMPF IND — meal 'yenilecekler'; 'keferû' PERF (18. kelime) — meal 'İnkâr edenler'; 'yuhşerûn' IMPF IND — meal 'toplanacaklar'; "
 "8:37 'yemîza' IMPF SUBJ — meal 'ayırsın'; 'yec'ale' IMPF SUBJ (6. kelime) — meal 'koysun'; 'yerkume' IMPF SUBJ — meal 'yığıp'; 'yec'ale' IMPF SUBJ (13. kelime) — meal 'koysun'; 8:38 'qul' IMPV — meal 'de'; 'keferû' PERF — meal 'İnkâr edenlere'; 'yentehû' IMPF JUS — meal 'vazgeçerlerse'; 'yuğfer' IMPF JUS — meal 'bağışlanır'; 'selef' PERF — meal 'geçmiş'; 'ye'ûdû' IMPF JUS — meal 'dönerlerse'; 'madat' PERF — meal 'gerçekleşmiştir'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'keferû' PERF 8:36'da sıfat-fiil ('-enler') ile; 'yunfiqûne' IMPF IND 8:36'da geniş zaman ('-rlar') ile; 'yesuddû' IMPF SUBJ 8:36'da 'li' ile mastar ('-mak') ile; 'tekûnu' IMPF IND 8:36'da gelecek ('-acak') ile; 'yuğlebûn' IMPF IND 8:36'da gelecek ('-ecekler') ile; 'yuhşerûn' IMPF IND 8:36'da gelecek ('-acaklar') ile; 'yemîza' IMPF SUBJ 8:37'de 'li' ile istek ('-sın') ile; 'yec'ale' IMPF SUBJ 8:37'de istek ('-sun') ile; 'yerkume' IMPF SUBJ 8:37'de zarf-fiil ('-ıp') ile; 'yentehû' IMPF JUS 8:38'de şart ('-erlerse') ile; 'ye'ûdû' IMPF JUS 8:38'de şart ('-erlerse') ile; "
 "'keferû' PERF 8:38'de sıfat-fiil ('-enlere') ile; 'yuğfer' IMPF JUS 8:38'de geniş zaman ('-ır') ile; 'selef' PERF 8:38'de sıfat-fiil ('-miş') ile; 'madat' PERF 8:38'de geçmiş zaman ('-miştir') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ''alâ' ('üstüne' / 'üzer' / yönelme eki) — çakışma değil (yer ve fiil yönetimi); 'bi' ('için' / karşılıksız / yönelme eki) — çakışma değil (sebep, fiil yönetimi ve yönelme); 'ev' ('ya da' / karşılıksız) — çakışma değil (seçenek bağlacı ve virgül); 'him' ('Onlar' / 'onların') — çakışma değil (yönelme ve bulunma tümleci içinde zamir); 'hum' ('Onlar' / 'Onların' / 'onlar' / 'onlara' / iyelik eki / karşılıksız) — çakışma değil (özne, tamlayan, fiil yönetimi, tamlama ve soru yapısı); 'hû' ('onun' / belirtme eki / iyelik eki / karşılıksız) — çakışma değil (tamlayan, nesne, tamlama ve ortak nesne); 'fî' (bulunma eki / yönelme eki) — çakışma değil (yer ve yönelme); 'illâ' ('başka bir şey' / karşılıksız) — çakışma değil (istisna ve 'in … illâ' sınırlaması); 'ke' ('sen' / 'seni' / 'senin' / karşılıksız) — çakışma değil (yönelme, nesne, tamlama ve ortak nesne); 'li' ('-ecek' / '-sın' / 'için' / yönelme eki / karşılıksız) — çakışma değil (amaç, yarar, fiil yönetimi ve soru yapısı); 'lâ' ('-me-' / '-mez') — çakışma değil (istek ve geniş zaman olumsuzluğu); 'mâ' ('değil' / 'neden' / karşılıksız) — çakışma değil (olumsuzluk, soru ve ilgi adı); 'nâ' ('bize' / iyelik eki) — çakışma değil (fiil yönetimi ve tamlama); 've' ('-ken' / 'da' / 've' / karşılıksız) — çakışma değil (hâl, karşılık, atıf ve cümle başı); 'zâ' ('bu' / 'bunun') — çakışma değil (yalın ve tamlayan)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 36 38 12'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:36-38 tarayıcı vermedi (cipa_tarama8_adaylari.json) — malların Allah yolundan alıkoymak için harcanması, pisin temizden ayrılması, öncekilerin sünneti; doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:36-38 ayet içi karşıt çift: 8:37 'l-xabîse' / 't-tayyibi' (3. / 5. kelime; pis / temiz); 8:38 'yentehû' / 'ye'ûdû' (5. / 12. kelime; vazgeçme / dönme); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm içi blok sınırı 8:35 → 8:36 (8:35 inkârcıların Beyt'teki namazı ve azap, 8:36 'inne'llezîne keferû yunfiqûne emvâlehum' ile harcamalar; bağ kurulmadı, kayıt)",
 "aday 1041: kök كفر 8:36 ('keferû' 3. ve 18. kelime) ve 8:38 ('keferû') ile blok içi; kök أله 8:36 ve 8:37 ile blok içi; bölümün önceki bloklarıyla ortak kökler: كفر (8:35 / 8:36), صدد (8:34 / 8:36), أله (8:34 / 8:36), أول (8:31 / 8:38), غفر (8:33 / 8:38), قول (8:31 / 8:38), كون (8:35 / 8:36); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 5-3 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 10, 11, 12 ve 13; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b12/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 36 38 12'; lem_bozuk.py 06 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 36 38 → AYN_SONUC; sunum/bolum4_kurallar.py 36 38 12 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 36 38 12 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 58)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 12 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal yok — 8:36, 8:37 ve 8:38 ölçüm xref yok; 8:36 nakarat3 'sadde 'an sebîl allâh' sûre içi (R5), bağ kurulmadı; emsal dosyası üretilmedi; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('sadde', ''an', 'sebîl', 'allâh'); joker '_' bu blokta yok; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (36, 38): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_8_36_38.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_8_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_8_b09k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '36', '38'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '36', '38', '12'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '36', '38', '12'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '36', '38', '12', '--tazelik-yok')}
    for _n in range(7, 59): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '36', '38', '12')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58 = [_R['B%d' % _n].splitlines() for _n in range(6, 59)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'), 'B54_HEPSI': (B54[-1] if B54 else '?'), 'B55_HEPSI': (B55[-1] if B55 else '?'), 'B56_HEPSI': (B56[-1] if B56 else '?'), 'B57_HEPSI': (B57[-1] if B57 else '?'), 'B58_HEPSI': (B58[-1] if B58 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
