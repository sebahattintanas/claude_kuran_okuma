# sûre 7 blok 36 (7:142-143) ARIZA oluşturucu — bölüm 13-2
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b36/olcum.txt'
os.environ['SAY2'] = '/home/claude/b36/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = []
VF_YAZI_ESKI = {}
BOL = "'Denizi geçiş; Mûsâ'nın buluşması; levhalar'"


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

VF_YAZI = {142: {1: "'ve vâ'adnâ'", 5: "'ve etmemnâhâ'", 6: "'bi-'aşrin'", 7: "'fe-temme'", 12: "'ve qâle'", 14: "'li-exîhi'", 19: "'ve aslih'", 20: "'ve lâ'"}, 143: {1: "'ve lemmâ'", 4: "'li-mîqâtinâ'", 5: "'ve kellemehû'", 15: "'ve lâkini'", 19: "'fe-ini'", 22: "'fe-sevfe'", 24: "'fe-lemmâ'", 27: "'li'l-cebeli'", 30: "'ve xarra'", 33: "'fe-lemmâ'", 39: "'ve ene'"}}
sys.path.insert(0, '/home/claude/b36/yap')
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
open('/home/claude/b36/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '36')
BLOKLAR = [str(i) for i in range(1, 37)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '36', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b36/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '142', '143', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b36/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b36/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '142', '143', '36').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_142_143.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:142', '7:143'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_142_143.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(142, 144))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:142 kök وقت ('mîqâtu' 8. kelime — vakit); 7:143 'lemmâ' ('ve lemmâ' 1. kelime — morph T, zaman); 7:143 kök وقت ('li-mîqâtinâ' 4. kelime — vakit); 7:143 'lemmâ' ('fe-lemmâ' 24. kelime — morph T, zaman); 7:143 kök صعق ('sa'iqan' 32. kelime — bayılıp düşme); 7:143 'lemmâ' ('fe-lemmâ' 33. kelime — morph T, zaman): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '142', '143', '36')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b36/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 37)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(142, 144))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b36/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b36/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol fail\+konusan\+meful\) · adlı .*?rol fail\+konusan\+meful\) · adlı .*?rol mecrur\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK2 + "', _esc2(re.search(r'aktör: adlı .*?rol fail\) · adlı .*?rol fail\)', _OL[1]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 141, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta sunum/yasakli.sh IZIN'e ('ariza_7_142_143.txt', 'ilk, evvel') çifti — bölüm 10 denetimi kuralı 10: kök anlamı araç çıktısı aynen (7:143 'evvelu' kökü أول gloss taraması); mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 613",
 "geriye dönük koşu (sûre 7 bölüm 12 kapanışı, komut 'python3 sunum/geriye_donuk.py b34k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 142 143 36'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:143 'evvelu'l-mu'minîn' (40-41. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (inananların öncüsü — Mûsâ'nın kendi nitelemesi) (yamalar/esma_el_7_142_143.txt); 7:143 40. kelime ('evvelu') esma_kayit esmâ listesinde, ölçüm esmâ satırında yok — liste farkı (araç tanımı farkı); 7:142 esmâ yok; 7:142 ve 7:143 lafız yok; 7:142 Rab (9. kelime); 7:143 Rab (6., 8. ve 26. kelime) (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 142 143 36'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:143 muhur EVET (esma_kayit 'mühür EVET (ÇİFT) ton karma') / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el hayır): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(142, 144)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 142 143 36'): KALAN_P",
 "ölçüm aktör: 7:142 adlı Mûsâ (2. ve 13. kelime, fail+konusan+meful) ve Hârûn (15. kelime, mecrur); 7:143 adlı Mûsâ (3. ve 31. kelime, fail)",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:142 emir, yasak — IMPV 2 'xlufnî' (16.), 've aslih' (19.), PRO 1 've lâ' (20.), biçim NEHY; 7:143 emir, şart — COND 1 'fe-ini' (19.), FUT 1 'fe-sevfe' (22.), IMPV 2 'erinî' (9.), 'nzur' (16.), NEG 1 'len' (13.)",
 "morph T ('ve lemmâ' 7:143 1., 'fe-lemmâ' 7:143 24. ve 33.), AMD ('ve lâkini' 7:143 15.), RSLT ('fe-sevfe' 7:143 22.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:143 ★★★ (kaynak n, z=3,04); 7:142 yıldız yok",
 "fâsıla: 7:141 م → 7:142 ن (" + _F[0] + ") → 7:143 ن (" + _F[1] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "sayı işareti (ölçüm; blok_bilanco say_isareti): 7:142 ثَلاث ('selâsîne' 3. kelime), عَشْر (''aşrin' 6. kelime), أَرْبَع ('erba'îne' 10. kelime) — otuz gecenin on geceyle kırka tamamlanışı (okuma); 7:143 sayı işareti yok",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:142 xref yok; 7:143 2:260, 3:38 (emsal olarak basıldı), okunmuş 2 ayet",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (7:142 ve 7:143 ölçümünde nakarat3 alanı boş)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:142 ve 7:143 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:142 adlı 'mûsâ' (2. ve 13.), 'hârûne' (15.); konuşan 1P ('ve vâ'adnâ', 've etmemnâhâ'), 3FS eki ('hâ' — gönderge 'leyleten' 4. kelime), 3MS ('fe-temme' — fiil uyumu, fail 8. kelime; 've qâle' — fiil uyumu, fail 13. kelime; ekler 'rabbihî' — gönderge 'mûsâ' 2. kelime, 'li-exîhi' — gönderge 'mûsâ' 13. kelime), söz içi muhatap 2MS ('xlufnî', 've aslih', 'tettebi''), söz içi konuşan 1S eki ('xlufnî', 'qavmî'); "
 "7:143 adlı 'mûsâ' (3. ve 31.); 3MS ('câ'e' — fiil uyumu, fail 3. kelime; 've kellemehû' — fiil uyumu, fail 6. kelime; 'qâle' 7. kelime — gönderge 'mûsâ' 3. kelime; 'qâle' 12. kelime — gönderge 'rabbuhû' 6. kelime; 'tecellâ' — fiil uyumu, fail 26. kelime; 'ce'alehû' — gönderge 'rabbuhû' 26. kelime; 've xarra' — fiil uyumu, fail 31. kelime; 'efâqa', 'qâle' 35. kelime — gönderge 'mûsâ' 31. kelime), konuşan 1P eki ('li-mîqâtinâ'), 3MS eki ('kellemehû', 'rabbuhû' — gönderge 'mûsâ' 3. kelime; 'ce'alehû' — gönderge 'l-cebeli' 27. kelime), söz içi konuşan 1S ('rabbi', 'erinî', 'enzur', 'terânî', 'tubtu', 'ene'), söz içi muhatap 2MS ('erinî', 'ileyk', 'terânî', 'nzur', 'subhâneke', 'ileyke'), söz içi 3MS ('steqarra' — gönderge 'l-cebeli' 18. kelime; ek 'mekânehû')",
 "7:142-143 gönderge zinciri: 7:142 'rabbihî' ve 'li-exîhi' göndergesi 'mûsâ'; 7:143 'rabbuhû' göndergesi 'mûsâ' 3. kelime, 'steqarra' ve 'ce'alehû' eki göndergesi 'l-cebeli' (okuma)",
 "edilgen: 7:142-143 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:142 söz içi 16-23. kelime ('qâle' 12. kelime ardından; 23. kelimede kapanır); 7:143 söz içi 8-11. kelime ('qâle' 7. kelime ardından; 11. kelimede kapanır), söz içi 13-23. kelime ('qâle' 12. kelime ardından; 23. kelimede kapanır), söz içi 36-41. kelime ('qâle' 35. kelime ardından; ayet sonunda kapanmıyor); REM sapması 7:143 (15. kelime) — 've lâkini' söz içinde istidrâk, muhatap 2MS sürer; REM sapması 7:143 (19. kelime) — 'fe-ini' söz içinde şart cümlesi başı, muhatap 2MS sürer; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 142 143 36' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:142 've vâ'adnâ' (1.) CONJ, 've etmemnâhâ' (5.) CONJ, 'fe-temme' (7.) REM, 've qâle' (12.) CONJ, 've aslih' (19.) CONJ, 've lâ' (20.) CONJ; 7:143 've lemmâ' (1.) REM, 've kellemehû' (5.) CONJ, 've lâkini' (15.) REM, 'fe-ini' (19.) REM, 'fe-sevfe' (22.) RSLT, 'fe-lemmâ' (24.) REM, 've xarra' (30.) CONJ, 'fe-lemmâ' (33.) REM, 've ene' (39.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:142 ◈K ليل ('leyle' 4. kelime, 'leyle' 11. kelime — K1); 7:143 ◈K جبل ('l-cebeli' 18. kelime, 'l-cebeli' 27. kelime — K1); 7:142 ve 7:143 ◈B tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 142 143 36'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 2 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:142 (yok), 7:143 (2:260, 3:38); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:142 تمم ×2, ليل ×2; 7:143 جبل ×2, رأي ×3, ربب ×3, قول ×3, نظر ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:142 söz açılır, söz kapanır, muhatap 2MS, şahıs sayısında toplam farkı (1. şahıs 6 · 3. şahıs 5 — kelime başına 4 / 5; ölçüm baskın 1), şahıs geçişi 3 → 1, edim geçişi haber → emir, yasak; "
 "7:143 söz açılır, söz kapanır, söz açılır, söz kapanır, söz açılır, şart → cevap (COND 'in' 19. kelime / 'fe-sevfe' 22. kelime), muhatap 2MS, şahıs geçişi 1 → 3, edim geçişi emir, yasak → emir, şart; ölçüm iltifât 7:142-143 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:143 'fe-ini'steqarra mekânehû fe-sevfe terânî' — şart edatı, mazi şart fiili, yer zarfı ve gelecek edatlı muzâri cevap (morph REM + COND + PERF + N + RSLT + FUT + IMPF); 7:143 'fe-lemmâ tecellâ rabbuhû li'l-cebeli ce'alehû dekken' — zaman edatı, mazi, fail, tümleç ve mazi cevap (morph REM + T + PERF + N + P + PERF + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:143 6-8. kelime — 3:38 ile harekesiz eş (sayım: 'say 7:143 6-8'); 7:143 8-9. kelime — 2:260 ile harekesiz eş (sayım: 'say 7:143 8-9'); 7:142 10-11. kelime — okunmuş 1 ayetle harekesiz eş (sayım: 'say 7:142 10-11'); "
 "7:142 kök تمم ve ليل ikilemesi; 7:143 kök جبل, رأي, ربب, قول ve نظر ikilemesi; geniş eşli sayımlar: 'say 7:143 7-8'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 36'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'rabbuhû' 7:143 'Rabbi' / 3:38 'Rabbine' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı 'rabbuhû qâle rabbi' iki mealde bitişik değil; emsalde nesne, yönelme eki ile); "
 "'qâle' 7:143 'dedi' / 3:38 'dedi' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "'rabbi' 7:143 'Rabbim' / 3:38 'Rabbim' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "'rabbi' 7:143 'Rabbim' / 2:260 'Rabbim' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'rabbi erinî' emsal mealinde bitişik değil); "
 "'erinî' 7:143 'bana göster' / 2:260 'bana göster' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:142 've vâ'adnâ' PERF — meal 'sözleştik'; 've etmemnâhâ' PERF — meal 'tamamladık'; 'fe-temme' PERF — meal 'tamamlandı'; 've qâle' PERF — meal 'dedi'; 'xlufnî' IMPV — meal 'geç'; 've aslih' IMPV — meal 'ıslah et'; 'tettebi'' IMPF JUS ('lâ' ile) — meal 'uyma'; "
 "7:143 'câ'e' PERF ('lemmâ' ile) — meal 'gelip'; 've kellemehû' PERF — meal 'konuşunca'; 'qâle' PERF (7. kelime) — meal 'dedi'; 'erinî' IMPV — meal 'göster'; 'enzur' IMPF JUS — meal 'bakayım'; 'qâle' PERF (12. kelime) — meal 'Dedi'; 'terânî' IMPF SUBJ (14. kelime; 'len' ile) — meal 'göremezsin'; 'nzur' IMPV — meal 'bak'; 'steqarra' PERF ('in' ile) — meal 'durursa'; 'terânî' IMPF IND (23. kelime; 'sevfe' ile) — meal 'göreceksin'; 'tecellâ' PERF ('lemmâ' ile) — meal 'tecelli edince'; 'ce'alehû' PERF — meal 'kıldı'; 've xarra' PERF — meal 'düştü'; 'efâqa' PERF ('lemmâ' ile) — meal 'Ayılınca'; 'qâle' PERF (35. kelime) — meal 'dedi'; 'tubtu' PERF — meal 'tövbe ettim'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'câ'e' PERF 7:143'te zarf-fiil ('-ip') ile; 've kellemehû' PERF 7:143'te zarf-fiil ('-unca') ile; 'enzur' IMPF JUS 7:143'te istek kipi ('-ayım') ile; 'steqarra' PERF 7:143'te şart kipi ('-ursa') ile; 'tecellâ' PERF 7:143'te zarf-fiil ('-ince') ile; 'efâqa' PERF 7:143'te zarf-fiil ('-ınca') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'bi' (belirtme eki / 'ile') — çakışma değil (fiil yönetimi ve birliktelik); 'fe' (REM: 'böylece' / karşılıksız) — çakışma değil (sonuç ve anlatı 'fe'si); 'hi' (karşılıksız / iyelik eki) — çakışma değil (göndergeli zamir ve tamlama); 'ke' ('gibi' / 'Seni' / 'sana') — çakışma değil (benzetme edatı ve zamir — farklı öğe); 'nâ' ('bize' / iyelik eki) — çakışma değil (fiil yönetimi ve tamlama); 've' (CONJ / REM: 've' / karşılıksız) — çakışma değil (atıf ve cümle başı); 'li' (iyelik eki / tamlayan eki / yönelme eki) — çakışma değil (aidiyet ve fiil yönetimi)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 142 143 36'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:142 tarayıcı adayı (kök ليل; F_ölçü) çıpa değil — buluşma süresinin sayımı, doğa iddiası yok; 7:143 tarayıcı adayı (kök جبل, صعق; A_şart, G_bakış) çıpa değil — dağın darmadağın oluşu anlatı öğesi, ölçü / mekanizma yok (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:142-143 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök وقت 7:142 ('mîqâtu') ve 7:143 ('li-mîqâtinâ') ile bölüm içi; kök ربب 7:142 ('rabbihî') ve 7:143 ('rabbuhû', 'rabbi', 'rabbuhû') ile bölüm içi; kök قول 7:142 ('ve qâle') ve 7:143 ('qâle', 'qâle', 'qâle') ile bölüm içi; bölümün önceki bloklarıyla ortak kökler: أول (7:141 / 7:143), جعل (7:138 / 7:143), ربب (7:141 / 7:142, 7:143), قول (7:138, 7:140 / 7:142, 7:143), قوم (7:138 / 7:142), كون (7:139 / 7:143); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 13-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 35, 36 ve 37; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b36/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 142 143 36'; lem_bozuk.py 36 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 142 143 → AYN_SONUC; sunum/bolum4_kurallar.py 142 143 36 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 142 143 36 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 49)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 36 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('erba'', 'leyle', 'rabb', 'qâle', 'eray' (morph LEM ham biçim)); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (142, 143): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_142_143.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b34k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '142', '143'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '142', '143', '36'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '142', '143', '36'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '142', '143', '36', '--tazelik-yok')}
    for _n in range(7, 49): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '142', '143', '36')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48 = [_R['B%d' % _n].splitlines() for _n in range(6, 49)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
