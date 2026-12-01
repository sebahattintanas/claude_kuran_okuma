# sûre 7 blok 40 (7:155-156) ARIZA oluşturucu — bölüm 14-3
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b40/olcum.txt'
os.environ['SAY2'] = '/home/claude/b40/say2.txt'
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
 ('7:155', "'ehleke mâ fe'ale'", 2, 'say 7:155 18-20', "harekesiz 'e-tuhlikunâ bimâ fe'ale' (18-20. kelime)", ('dizi 7 155 18 20', "ehleke mâ fe'ale", '18-20', 'biçim farkı (dizi 7 155 18 20): basılmamış eş önek; öneksiz eş koşusu (dizi 7 155 18 20): basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:155', "'ğafera _ rahime'", 2, 'say 7:155 36-38', "harekesiz 'fe'ğfir lenâ ve'rhamnâ' (36-38. kelime)", ('dizi 7 155 36 38', 'ğafera _ rahime', '36-38', 'biçim farkı (dizi 7 155 36 38): 7:23 fiil çekimi, önek; öneksiz eş koşusu (dizi 7 155 36 38): 7:23 → önek kesilmiş sûre içi 1')),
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

VF_YAZI = {155: {1: "'ve'xtâra'", 6: "'li-mîqâtinâ'", 7: "'fe-lemmâ'", 17: "'ve iyyâye'", 18: "'e-tuhlikunâ'", 19: "'bimâ'", 28: "'bihâ'", 31: "'ve tehdî'", 36: "'fe'ğfir'", 37: "'lenâ'", 38: "'ve'rhamnâ'", 39: "'ve ente'"}, 156: {1: "'ve'ktub'", 2: "'lenâ'", 7: "'ve fi'l-âxirati'", 15: "'bihî'", 18: "'ve rahmetî'", 22: "'fe-se-ektubuhâ'", 23: "'li'llezîne'", 25: "'ve yu'tûne'", 27: "'ve'llezîne'", 29: "'bi-âyâtinâ'"}}
sys.path.insert(0, '/home/claude/b40/yap')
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
open('/home/claude/b40/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '40')
BLOKLAR = [str(i) for i in range(1, 41)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '40', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b40/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '155', '156', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b40/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b40/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '155', '156', '40').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_155_156.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:155', '7:156'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_155_156.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(155, 157))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:155 kök رجل ('raculen' 5. kelime — adam); 7:155 kök وقت ('li-mîqâtinâ' 6. kelime — vakit); 7:155 'lemmâ' ('fe-lemmâ' 7. kelime — morph T, zaman); 7:155 kök هلك ('ehlektehum' 14. kelime, 'e-tuhlikunâ' 18. kelime — helâk); 7:155 kök قبل ('qablu' 16. kelime — önce); 7:155 kök ولي ('veliyyunâ' 35. kelime — dost); 7:156 kök دنو ('d-dunyâ' 5. kelime — dünya); 7:156 kök أخر ('l-âxirati' 8. kelime — âhiret): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '155', '156', '40')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b40/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 41)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(155, 157))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b40/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b40/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?adsız `racül` 5\. sırada', _OL[0]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 154, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; bölüm 14 kapanışı (bölüm denetimi ve sunum/bolum50_kurallar.py) ayrı commit'te, bu bloktan sonra; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 636",
 "geriye dönük koşu (sûre 7 bölüm 13 kapanışı, komut 'python3 sunum/geriye_donuk.py b37k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 155 156 40'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:155 'ente veliyyunâ' (34-35. kelime) — esma_el 'ilahi', kural 'zamirin haberi' (Rab; muhatap 'ente') (yamalar/esma_el_7_155_156.txt); وَلِيّ lemmasında önceki 'degil' kayıtları 7:3:11, 7:27:27 ve 7:30:10 (esmâ dışı gönderge — dost edinilenler) gönderge ayrılığından, karar ayrılığı değil; 7:156 've fi'l-âxirati' (8. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (âhiret günü) (yamalar/esma_el_7_155_156.txt); 7:155-156 lafız yok; 7:155 Rab (11. kelime); 7:156 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 155 156 40'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:155 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el EVET): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(155, 157)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 155 156 40'): KALAN_P",
 "ölçüm aktör: 7:155 adlı Mûsâ (2. kelime, fail), adsız racül (5. kelime); 7:156 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:155 soru, emir, şart — COND 1 'lev' (12.), IMPV 2 'fe'ğfir' (36.), 've'rhamnâ' (38.), INTG 1 'e-tuhlikunâ' (18.), NEG 1 'in' (23.), RES 1 'illâ' (25.), biçim HASR; 7:156 emir — FUT 1 'fe-se-ektubuhâ' (22.), IMPV 1 've'ktub' (1.), biçim DIKKAT",
 "morph T ('lemmâ' 7:155 7.), REL ('bimâ' 7:155 19., 'men' 7:155 29. ve 32., 'men' 7:156 16., 'li'llezîne' 7:156 23., 've'llezîne' 7:156 27.), ACC ('innâ' 7:156 9.), ATT ve DEM ('hâzihi' 7:156 4.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:155 ★★★ (kaynak n, z=3,04); 7:156 ★ (kaynak n, z=1,87)",
 "fâsıla: 7:154 ن → 7:155 ن (" + _F[0] + ") → 7:156 ن (" + _F[1] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:155 23:109, 23:118 (emsal olarak basıldı); 7:156 2:201, 16:122, 20:98, 40:7 (emsal olarak basıldı)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:155 'ğafera _ rahime' süzgeç GEÇMEZ, 'ehleke mâ fe'ale' süzgeç GEÇMEZ; 7:156 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:155 adlı 'mûsâ' (2.), adsız 'raculen' (5.); 3MS ('ve'xtâra' — fiil uyumu, fail 2. kelime; 'qâle' — gönderge 'mûsâ' 2. kelime; ek 'qavmehû'), 3FS ('exazethumu' — fiil uyumu, fail 9. kelime), 3MP eki ('exazethumu', 'ehlektehum' — gönderge 'raculen' 5. kelime), konuşan 1P eki ('li-mîqâtinâ'), söz içi konuşan 1S eki ('rabbi'; zamir 've iyyâye'), söz içi muhatap 2MS ('şi'te', 'ehlektehum', 'e-tuhlikunâ', 'tudillu', 'teşâ'u', 've tehdî', 'fe'ğfir', 've'rhamnâ'; ek 'fitnetuke'; zamir 'ente', 've ente'), söz içi konuşan 1P eki ('e-tuhlikunâ', 'minnâ', 'veliyyunâ', 'lenâ', 've'rhamnâ'), söz içi 3MS ('fe'ale' — fiil uyumu, fail 21. kelime), söz içi 3FS ('hiye' — gönderge 'r-racfetu' 9. kelime; ek 'bihâ' — gönderge 'fitnetuke' 26. kelime); "
 "7:156 söz içi muhatap 2MS ('ve'ktub'; ek 'ileyk'), söz içi konuşan 1P ('hudnâ'; ekler 'lenâ', 'innâ'), 3MS ('qâle' — gönderge 7:155 11. kelime), söz içi konuşan 1S ('usîbu', 'eşâ'u', 'fe-se-ektubuhâ'; ekler ''azâbî', 've rahmetî'), söz içi 3MS eki ('bihî' — gönderge ''azâbî' 13. kelime), söz içi 3FS ('vesi'at' — gönderge 've rahmetî' 18. kelime; ek 'fe-se-ektubuhâ'), söz içi 3MP ('yetteqûne', 've yu'tûne', 'yu'minûn' — gönderge 'li'llezîne' 23. ve 've'llezîne' 27. kelime; zamir 'hum')",
 "7:155-156 gönderge zinciri: 7:155 3MS göndergesi 'mûsâ', 3MP göndergesi 'raculen', 3FS göndergesi 'r-racfetu' ve 'fitnetuke'; 7:156 3MS göndergesi 7:155 11. kelime ve ''azâbî', 3FS göndergesi 've rahmetî', 3MP göndergesi 'li'llezîne' ve 've'llezîne' (okuma)",
 "edilgen: 7:155-156 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:155 söz içi 11-41. kelime ('qâle' 10. kelime ardından; ayet sonunda kapanmıyor); 7:156 söz sürüyor (7:155 11. kelimeden, 1-11. kelime; 11. kelimede kapanır), söz içi 13-30. kelime ('qâle' 12. kelime ardından; ayet sonunda kapanır); REM sapması 7:155 (36. kelime) — söz içi 'fe', emir cümlesi başı; REM sapması 7:156 (22. kelime) — söz içi 'fe', gelecek cümlesi başı; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 155 156 40' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:155 've'xtâra' (1.) CONJ, 'fe-lemmâ' (7.) REM, 've iyyâye' (17.) CONJ, 've tehdî' (31.) CONJ, 'fe'ğfir' (36.) REM, 've'rhamnâ' (38.) CONJ, 've ente' (39.) CONJ; 7:156 've'ktub' (1.) CONJ, 've fi'l-âxirati' (7.) CONJ, 've rahmetî' (18.) CONJ, 'fe-se-ektubuhâ' (22.) REM, 've yu'tûne' (25.) CONJ, 've'llezîne' (27.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:155-156 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 155 156 40'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 2 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:155 (23:109, 23:118), 7:156 (2:201, 16:122, 20:98, 40:7); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:155 خير ×2, شيأ ×3, غفر ×2, هلك ×2; 7:156 شيأ ×2, كتب ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:155 söz açılır, şart → cevap (COND 'lev' 12. kelime / 'ehlektehum' 14. kelime), muhatap 2MS, şahıs geçişi 3 → 2, edim geçişi haber → soru, emir, şart; "
 "7:156 bölüm kapanışı, söz kapanır, söz açılır, söz kapanır (ayet içi), muhatap 2MS, şahıs geçişi 2 → 3, edim geçişi soru, emir, şart → emir; ölçüm iltifât 7:155-156 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:155 'in hiye illâ fitnetuke' — olumsuzluk ve istisna edatıyla hasr, zamir ve izafet (morph NEG + PRON + RES + N); 7:156 'fe-se-ektubuhâ' — gelecek edatı, muzâri ve zamir (morph REM + FUT + IMPF + PRON)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:155 36-39. kelime — 23:109 ile harekesiz eş (sayım: 'say 7:155 36-39'); 7:155 36-40. kelime — 23:109 ile lemma dizisi eşi (sayım: 'dizi 7 155 36 40'); 7:155 39-40. kelime — 23:109 ve 23:118 ile harekesiz eş (sayım: 'say 7:155 39-40'); "
 "7:156 5-8. kelime — 2:201 ile harekesiz eş (sayım: 'say 7:156 5-8'); 7:156 5-6. kelime — 16:122 ile harekesiz eş (sayım: 'say 7:156 5-6'); 7:156 19-21. kelime — 40:7 ile harekesiz eş (sayım: 'say 7:156 19-21'); 7:156 19-21. kelime — 20:98 ile lemma dizisi eşi (sayım: 'dizi 7 156 19 21'); "
 "7:155 kök خير, شيأ, غفر ve هلك ikilemesi; 7:156 kök شيأ ve كتب ikilemesi; geniş eşli sayımlar: 'say 7:156 20-21', 'say 7:155 39-40'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 40'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'fe'ğfir lenâ ve'rhamnâ' 7:155 'bizi bağışla, bize merhamet et' / 23:109 'bizi bağışla, bize merhamet et' (emsal metninde) — çakışma değil (bayt eşit); "
 "'fe'ğfir lenâ ve'rhamnâ ve ente' 7:155 'bizi bağışla, bize merhamet et; sen' / 23:109 'bizi bağışla, bize merhamet et; sen' (emsal metninde) — çakışma değil (bayt eşit); "
 "'ve ente xayru' 7:155 'sen en hayırlı' / 23:109 'sen merhamet edenlerin en hayırlısısın' (emsal metninde) — çakışma — tam okuma sonu (sıfat tamlaması / emsalde isim tamlaması); "
 "'ve ente xayru' 7:155 'sen en hayırlı' / 23:118 'sen merhamet edenlerin en hayırlısısın' (emsal metninde) — çakışma — tam okuma sonu (sıfat tamlaması / emsalde isim tamlaması); "
 "'d-dunyâ haseneten' 7:156 'dünyada bir iyilik' / 16:122 'dünyada iyilik' (emsal metninde) — çakışma — tam okuma sonu ('bir' takdiri); "
 "'d-dunyâ haseneten ve fi'l-âxirati' 7:156 'dünyada bir iyilik, âhirette de' / 2:201 'dünyada iyilik ver, âhirette de iyilik ver' (emsal metninde) — çakışma — tam okuma sonu (emsalde 'ver' fiili ve 'iyilik' yinelemesi, 'bir' takdiri); "
 "'kulle şey'in' 7:156 'her şeyi' / 20:98 'her şeyi' (emsal metninde) — çakışma değil (bayt eşit); "
 "'vesi'at kulle şey'in' 7:156 'her şeyi kuşattı' / 40:7 'her şeyi kuşattın' (emsal metninde) — çakışma — tam okuma sonu (şahıs eki — 3FS / emsalde 2MS); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:155 've'xtâra' PERF — meal 'seçti'; 'exazethumu' PERF ('lemmâ' ile) — meal 'yakalayınca'; 'qâle' PERF — meal 'dedi'; 'şi'te' PERF ('lev' ile) — meal 'Dileseydin'; 'ehlektehum' PERF — meal 'ederdin'; 'e-tuhlikunâ' IMPF IND ('e' ile) — meal 'edeceksin'; 'fe'ale' PERF — meal 'yaptığı'; "
 "'tudillu' IMPF IND — meal 'saptırırsın'; 'teşâ'u' IMPF IND (30. kelime) — meal 'dilediğini'; 've tehdî' IMPF IND — meal 'iletirsin'; 'teşâ'u' IMPF IND (33. kelime) — meal 'dilediğini'; 'fe'ğfir' IMPV — meal 'bağışla'; 've'rhamnâ' IMPV — meal 'merhamet et'; "
 "7:156 've'ktub' IMPV — meal 'yaz'; 'hudnâ' PERF — meal 'döndük'; 'qâle' PERF — meal 'Dedi'; 'usîbu' IMPF IND — meal 'eriştiririm'; 'eşâ'u' IMPF IND — meal 'dilediğime'; 'vesi'at' PERF — meal 'kuşattı'; 'fe-se-ektubuhâ' IMPF IND ('se' ile) — meal 'yazacağım'; 'yetteqûne' IMPF IND — meal 'sakınıp'; 've yu'tûne' IMPF IND — meal 'verenlere'; 'yu'minûn' IMPF IND — meal 'inananlara'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'exazethumu' PERF 7:155'te zarf-fiil ('-ınca') ile; 'şi'te' PERF 7:155'te şart ('-seydin') ile; 'ehlektehum' PERF 7:155'te geçmiş zaman hikâyesi ('-erdin') ile; 'e-tuhlikunâ' IMPF 7:155'te gelecek zaman ('-eceksin') ile; 'fe'ale' PERF 7:155'te sıfat-fiil ('-tığı') ile; 'tudillu', 've tehdî' IMPF 7:155'te geniş zaman ('-ırsın', '-irsin') ile; 'teşâ'u' IMPF 7:155'te sıfat-fiil ('-diğini') ile; "
 "'usîbu' IMPF 7:156'da geniş zaman ('-irim') ile; 'eşâ'u' IMPF 7:156'da sıfat-fiil ('-diğime') ile; 'yetteqûne' IMPF 7:156'da zarf-fiil ('-ıp') ile; 've yu'tûne', 'yu'minûn' IMPF 7:156'da sıfat-fiil ('-enlere', '-anlara') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'bi' ('-la' / 'yüzünden' / belirtme eki / karşılıksız / yönelme eki) — çakışma değil (araç, sebep ve fiil yönetimi); 'ellezîne' ('-anlar' / '-en' / '-enler') — çakışma değil (sıfat-fiil, ünlü uyumu); 'fî' (bulunma eki / yönelme eki) — çakışma değil (yer bildirimi ve fiil yönetimi); 'hu' ('Onun' / 'kendine' / 'onu' / 'onun' / iyelik eki / karşılıksız) — çakışma değil (özne, dönüşlü tümleç, nesne, tamlama ve mübtedaya dönen zamir); 'hî' ('onun' / iyelik eki / karşılıksız) — çakışma değil (tamlama ve mübtedaya dönen zamir); 'hum' ('onlarla' / 'onları' / iyelik eki / karşılıksız) — çakışma değil (fiil yönetimi, nesne, tamlama ve ilgi zamirine dönen zamir); 'hâ' ('Onu' / 'bunun' / 'onların' / 'onunla') — çakışma değil (nesne, tamlama ve araç); 'inne' ('şüphesiz' / karşılıksız) — çakışma değil (tekit edatı; 7:150 söz içinde karşılıksız); 'ke' ('sana' / 'senin' / iyelik eki) — çakışma değil (fiil yönetimi ve tamlama); 'le' ('elbette' / 'mutlaka' / karşılıksız) — çakışma değil (haber lâmı, cevap ve yemin lâmı); 'lemmâ' ('-ınca' / '-ünce') — çakışma değil (zarf-fiil, ünlü uyumu); 'li' ('için' / ayrılma eki / belirtme eki / karşılıksız / yönelme eki) — çakışma değil (amaç, fiil yönetimi ve aidiyet); 'men' ('-diğime' / '-diğini') — çakışma değil (sıfat-fiil, fiil yönetimi); 'min' ('İçimizdeki' / ayrılma eki / karşılıksız) — çakışma değil (açılım, ayrılma ve 'min qabl' kalıbı); 'mâ' ('-tığı' / karşılıksız) — çakışma değil (ilgi zamiri ve 'bi'semâ' kalıbı); 'nâ' ('biz' / 'bize' / 'bizi' / 'İçimizdeki' / iyelik eki) — çakışma değil ('inne' ismi, fiil yönetimi, nesne ve tamlama); 've' ('de' / 've' / karşılıksız) — çakışma değil (atıf ve cümle başı); 'zâ' ('Bu' / 'böyle') — çakışma değil (işaret ve 'kezâlike' kalıbı); 'î' ('Benden' / 'Beni' / 'bana' / iyelik eki) — çakışma değil (ayrılma, nesne, fiil yönetimi ve tamlama)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 155 156 40'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:155-156 tarayıcı vermedi (cipa_tarama7_adaylari.json) — anlatı, dua ve hüküm, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:155-156 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök قول 7:155 ('qâle') ve 7:156 ('qâle') ile blok içi; kök شيأ 7:155 ('şi'te', 'teşâ'u', 'teşâ'u') ve 7:156 ('eşâ'u', 'şey'in') ile blok içi; kök رحم 7:155 ('ve'rhamnâ') ve 7:156 ('ve rahmetî') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: أخذ (7:148, 7:150, 7:152, 7:154 / 7:155), أمن (7:153 / 7:156), دنو (7:152 / 7:156), ربب (7:149, 7:150, 7:151, 7:152, 7:153, 7:154 / 7:155), رحم (7:149, 7:151, 7:153, 7:154 / 7:155, 7:156), ضلل (7:149 / 7:155), غفر (7:149, 7:151, 7:153 / 7:155), قوم (7:148, 7:150 / 7:155), قول (7:149, 7:150, 7:151 / 7:155, 7:156), هدي (7:148, 7:154 / 7:155); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 14-3 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 38, 39 ve 40; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b40/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 155 156 40'; lem_bozuk.py 40 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 155 156 → AYN_SONUC; sunum/bolum4_kurallar.py 155 156 40 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 155 156 40 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 50)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 40 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('ehleke', 'mâ', 'fe'ale', 'ğafera', 'rahime', 'xayr', 'dunyâ', 'hasene', 'fî', 'âxir', 'vesi'a', 'kull', 'şey''); joker '_' önek lemmalı öğede ('lenâ' 37. ve 've ente' 39. kelime — 'dizi 7 155 36 40', 'dizi 7 155 39 40'; dizi aracı önek lemmasını öğe saymıyor); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (155, 156): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_155_156.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b37k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '155', '156'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '155', '156', '40'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '155', '156', '40'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '155', '156', '40', '--tazelik-yok')}
    for _n in range(7, 50): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '155', '156', '40')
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
