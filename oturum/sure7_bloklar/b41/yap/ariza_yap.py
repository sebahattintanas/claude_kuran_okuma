# sûre 7 blok 41 (7:157-158) ARIZA oluşturucu — bölüm 15-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b41/olcum.txt'
os.environ['SAY2'] = '/home/claude/b41/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b40.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Ümmî elçi; on iki oymak'"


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
 ('7:157', "'rasûl nebiyy ummiyy ellezî'", 2, 'say 7:157 3-6', "harekesiz 'r-rasûle'n-nebiyye'l-ummiyye'llezî' (3-6. kelime)", ('dizi 7 157 3 6', 'rasûl nebiyy ummiyy ellezî', '3-6', "biçim farkı (dizi 7 157 3 6): 7:158 i'râb, zamir eki, önek; öneksiz eş koşusu (dizi 7 157 3 6): 7:158 → önek kesilmiş sûre içi 1")),
 ('7:158', "'semâ' ard lâ'", 2, 'say 7:158 12-14', "harekesiz 's-semâvâti ve'l-ardi lâ' (12-14. kelime)", ('dizi 7 158 12 14', "semâ' ard lâ", '12-14', 'biçim farkı (dizi 7 158 12 14): basılmamış eş yazım eş')),
 ('7:158', "'rasûl nebiyy ummiyy ellezî'", 2, 'say 7:158 22-25', "harekesiz 've rasûlihi'n-nebiyyi'l-ummiyyi'llezî' (22-25. kelime)", ('dizi 7 158 22 25', 'rasûl nebiyy ummiyy ellezî', '22-25', "biçim farkı (dizi 7 158 22 25): 7:157 i'râb, zamir eki, önek; öneksiz eş koşusu (dizi 7 158 22 25): 7:157 → önek kesilmiş sûre içi 1")),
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

VF_YAZI = {157: {12: "'ve'l-incîli'", 14: "'bi'l-ma'rûfi'", 15: "'ve yenhâhum'", 18: "'ve yuhillu'", 19: "'lehumu'", 21: "'ve yuharrimu'", 24: "'ve yeda'u'", 27: "'ve'l-ağlâle'", 31: "'fe'llezîne'", 33: "'bihî'", 34: "'ve 'azzerûhu'", 35: "'ve nasarûhu'", 36: "'ve'ttebe'u'"}, 158: {2: "'yâ eyyuhe'n-nâsu'", 10: "'lehû'", 13: "'ve'l-ardi'", 19: "'ve yumîtu'", 20: "'fe-âminû'", 21: "'bi'llâhi'", 22: "'ve rasûlihi'", 27: "'bi'llâhi'", 28: "'ve kelimâtihî'", 29: "'ve'ttebi'ûhu'"}}
sys.path.insert(0, '/home/claude/b41/yap')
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
open('/home/claude/b41/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '41')
BLOKLAR = [str(i) for i in range(1, 42)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '41', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b41/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '157', '158', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b41/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b41/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '157', '158', '41').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_157_158.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:157', '7:158'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_157_158.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(157, 159))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:157 kök غلل ('l-ağlâle' 27. kelime — zincir); 7:158 kök جمع ('cemî'an' 8. kelime — toplama): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '157', '158', '41')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b41/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 42)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(157, 159))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b41/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b41/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol mecrur\)', _OL[0]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 156, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: sûre 7 bölüm 14 kapanışı (bekleyen_ariza_7_b40.txt) — yeni sunum/bolum50_kurallar.py (kural 1-5); bolum6_kurallar esmâ emsali yalnız esma_el.py dosya sırasında önceki kayıtlardan; bolum10_kurallar xref 'okunmuş' sayısı basılan listesinin blok anıyla; bu blokta sunum/bolum44_kurallar.py kural 4 (EMSAL_FIIL_SATIRI) sayım listesi cümle sonunda ('.') da biter — ardındaki cümlelerin emsalleri fiil satırı aramaz; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 641",
 "geriye dönük koşu (sûre 7 bölüm 14 kapanışı, komut 'python3 sunum/geriye_donuk.py b40k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 157 158 41'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:157 've'ttebe'u'n-nûra'llezî unzile ma'ahû' (36-40. kelime; esmâ adı 37. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (indirilen nur — kitap) (yamalar/esma_el_7_157_158.txt); 7:158 esmâ yok; 7:157 lafız yok; 7:158 lafız (6., 21. ve 27. kelime); 7:157-158 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 157 158 41'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:157 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el hayır): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(157, 159)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 157 158 41'): KALAN_P",
 "ölçüm aktör: 7:157 adlı Tevrat (11. kelime, mecrur), adlı İncil (12. kelime, mecrur); 7:158 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:157 haber — kip yok; 7:158 emir, nida — IMPV 3 'qul' (1.), 'fe-âminû' (20.), 've'ttebi'ûhu' (29.), NEG 1 'lâ' (14.), VOC 1 'yâ' (2.), biçim DIKKAT + ISTISNA",
 "morph REL ('llezîne' 7:157 1., 'llezî' 7:157 6. ve 38., 'lletî' 7:157 28., 'fe'llezîne' 7:157 31., 'llezî' 7:158 9. ve 25.), DEM ('ulâ'i' 7:157 41.), ACC ('innî' 7:158 4., 'le'allekum' 7:158 30.), EXP ('illâ' 7:158 16.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:157 ★★★ (kaynak n, z=3,25); 7:158 ★ (kaynak n, z=1,97)",
 "fâsıla: 7:156 ن → 7:157 ن (" + _F[0] + ") → 7:158 ن (" + _F[1] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:157 xref yok; 7:158 39:44, 35:3, 44:8 (emsal olarak basıldı), okunmuş 1 ayet",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:157 'rasûl nebiyy ummiyy ellezî' süzgeç GEÇER; 7:158 'rasûl nebiyy ummiyy ellezî' süzgeç GEÇER, 'semâ' ard lâ' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:157 adlı 'tevrâti' (11.), adlı 'l-incîli' (12.); 3MP ('yettebi'ûne', 'yecidûnehû' — gönderge 'llezîne' 1. kelime; ekler ''indehum', 'ye'muruhum', 've yenhâhum', 'lehumu', ''aleyhimu', ''anhum', 'israhum', ''aleyhim'; 'âmenû', 've 'azzerûhu', 've nasarûhu', 've'ttebe'u' — gönderge 'llezîne' 31. kelime; zamir 'hum'), 3MS ('ye'muruhum', 've yenhâhum', 've yuhillu', 've yuharrimu', 've yeda'u' — gönderge 'r-rasûle' 3. kelime; ekler 'yecidûnehû', 'bihî', 've 'azzerûhu', 've nasarûhu', 'ma'ahû'), edilgen 'unzile' (nâib fâil 'llezî' 38. kelime), 3FS ('kânet' — gönderge 've'l-ağlâle' 27. kelime); "
 "7:158 muhatap 2MS ('qul'), söz içi konuşan 1S eki ('innî'), söz içi muhatap 2MP ('fe-âminû', 've'ttebi'ûhu', 'tehtedûn'; ekler 'ileykum', 'le'allekum'), söz içi 3MS ('yuhyî', 've yumîtu' — gönderge lafız 6. kelime; ekler 'lehû', 've rasûlihi', 've kelimâtihî', 've'ttebi'ûhu'; zamir 'huve'; 'yu'minu' — gönderge 'llezî' 25. kelime)",
 "7:157-158 gönderge zinciri: 7:157 3MP göndergesi 'llezîne' (7:156 'llezîne' bedeli), 3MS göndergesi 'r-rasûle'; 7:158 3MS göndergesi lafız ve 've rasûlihi' (okuma)",
 "edilgen: 7:157 'unzile' (39. kelime; ölçüm EDİLGEN 1/13 fiil); 7:158 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:157 söz yok (7:156 'llezîne' bedeli; anlatı kaydı); 7:158 söz içi 2-31. kelime ('qul' 1. kelime ardından; ayet sonunda kapanır); REM sapması 7:158 (20. kelime) — söz içi 'fe', emir cümlesi başı; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 157 158 41' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:157 've'l-incîli' (12.), 've yenhâhum' (15.), 've yuhillu' (18.), 've yuharrimu' (21.), 've yeda'u' (24.), 've'l-ağlâle' (27.), 've 'azzerûhu' (34.), 've nasarûhu' (35.), 've'ttebe'u' (36.) CONJ, 'fe'llezîne' (31.) REM; 7:158 've'l-ardi' (13.), 've yumîtu' (19.), 've rasûlihi' (22.), 've kelimâtihî' (28.), 've'ttebi'ûhu' (29.) CONJ, 'fe-âminû' (20.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:157 ◈B وضع ('yeda'u' 24. kelime — B2); 7:158 ◈K سمو ('s-semâvâti' 12. kelime — K1); 7:158 ◈K أرض ('l-ardi' 13. kelime — K1); 7:158 ◈B أنس ('n-nâsu' 3. kelime — B1); 7:158 ◈B حيي ('yuhyî' 18. kelime — B4); 7:158 ◈B موت ('yumîtu' 19. kelime — B4)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 157 158 41'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 2 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:157 (yok), 7:158 (39:44, 35:3, 44:8); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:157 تبع ×2; 7:158 أله ×4, أمن ×2, رسل ×2; ayetler arası kalıp 'rasû…n-nebiyy…l-ummiyy…llezî' (7:157, 7:158) — sayım 'say 7:157 3-6' / 'say 7:158 22-25' ve lemma dizisi 'dizi 7 157 3 6' / 'dizi 7 158 22 25' (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:157 bölüm açılışı, edilgen 'unzile', şahıs geçişi yok, edim geçişi emir → haber; 7:158 söz açılır, söz kapanır (ayet içi), REM sapması (20. kelime), muhatap 2MS, muhatap geçişi 2MS → 2MP, şahıs sayısında toplam farkı (2. şahıs 9 · 3. şahıs 8 — kelime başına 6 / 8; ölçüm baskın 2), şahıs geçişi 3 → 2, edim geçişi haber → emir, nida; ölçüm iltifât 7:157-158 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:158 'lâ ilâhe illâ huve' — cins nefyi, nekre isim, istisna edatı ve zamir (morph NEG + N + EXP + PRON); 7:157 'ulâ'ike humu'l-muflihûn' — işaret, ayırma zamiri ve belirli haber (morph DEM + PRON + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:158 10-13. kelime — 39:44 ile harekesiz eş (sayım: 'say 7:158 10-13'); 7:158 13-17. kelime — 35:3 ile harekesiz eş (sayım: 'say 7:158 13-17'); 7:158 12-17. kelime — 35:3 ile lemma dizisi eşi (sayım: 'dizi 7 158 12 17'); 7:158 14-19. kelime — 44:8 ile harekesiz eş (sayım: 'say 7:158 14-19'); 7:158 2-3. kelime — 35:3 ile harekesiz eş (sayım: 'say 7:158 2-3'); "
 "7:157 3-6. kelime ve 7:158 22-25. kelime — lemma dizisi eşi (sayım: 'dizi 7 157 3 6'); 7:157 kök تبع ikilemesi; 7:158 kök أله, أمن ve رسل ikilemesi; geniş eşli sayımlar: 'say 7:158 10-13', 'say 7:158 9-13', 'say 7:157 41-43 --on'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 41'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'lehû mulku's-semâvâti ve'l-ardi' 7:158 'Göklerin ve yerin mülkü O'nundur' / 39:44 'Göklerin ve yerin mülkü O'nundur' (emsal metninde) — çakışma değil (bayt eşit); "
 "'yâ eyyuhe'n-nâsu' 7:158 'Ey insanlar' / 35:3 'Ey insanlar' (emsal metninde) — çakışma değil (bayt eşit); "
 "'lâ ilâhe illâ huve' 7:158 'O'ndan başka ilâh yoktur' / 35:3 'O'ndan başka ilâh yoktur' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 've'l-ardi lâ ilâhe illâ huve' mealde bitişik değil); "
 "'s-semâvâti ve'l-ardi' 7:158 'Göklerin ve yerin' / 35:3 'gökten ve yerden' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; 'say 7:158 12-14' korpusta 1, 'dizi 7 158 12 14' 35:3 ile eş — yazım / çekim farkı; emsalde tekil 'semâ'' ve ayrılma eki); "
 "'ve'l-ardi' 7:158 've yerin' / 35:3 've yerden' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp; emsalde ayrılma eki, bizde tamlayan eki); "
 "'yuhyî ve yumîtu' 7:158 'diriltir ve öldürür' / 44:8 'diriltir ve öldürür' (emsal metninde) — çakışma değil (bayt eşit); "
 "'rasû…n-nebiyy…l-ummiyy…llezî' 7:157 'ümmî nebi elçiye' / 7:158 'ümmî nebi elçisine' — çakışma değil (ayetler arası kalıp — yönelme eki ve iyelik, fiil yönetimi); "
 "'lâ ilâhe illâ huve yuhyî ve yumîtu' 7:158 'O'ndan başka ilâh yoktur; diriltir ve öldürür' / 44:8 'O'ndan başka ilâh yoktur; diriltir ve öldürür' (emsal metninde) — çakışma değil (bayt eşit); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:157 'yettebi'ûne' IMPF IND — meal 'uyanlardır'; 'yecidûnehû' IMPF IND — meal 'buldukları'; 'ye'muruhum' IMPF IND — meal 'emreder'; 've yenhâhum' IMPF IND — meal 'yasaklar'; 've yuhillu' IMPF IND — meal 'helâl kılar'; 've yuharrimu' IMPF IND — meal 'haram kılar'; 've yeda'u' IMPF IND — meal 'kaldırır'; 'kânet' PERF — meal 'olan'; 'âmenû' PERF — meal 'iman edip'; 've 'azzerûhu' PERF — meal 'saygı gösteren'; 've nasarûhu' PERF — meal 'yardım eden'; 've'ttebe'u' PERF — meal 'uyanlar'; 'unzile' PERF edilgen — meal 'indirilen'; "
 "7:158 'qul' IMPV — meal 'De'; 'yuhyî' IMPF IND — meal 'diriltir'; 've yumîtu' IMPF IND — meal 'öldürür'; 'fe-âminû' IMPV — meal 'iman edin'; 'yu'minu' IMPF IND — meal 'iman eden'; 've'ttebi'ûhu' IMPV — meal 'uyun'; 'tehtedûn' IMPF IND — meal 'bulursunuz'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'yettebi'ûne' IMPF 7:157'de sıfat-fiil ('-anlar') ile; 'yecidûnehû' IMPF 7:157'de sıfat-fiil ('-dukları') ile; 'ye'muruhum', 've yenhâhum', 've yuhillu', 've yuharrimu', 've yeda'u' IMPF 7:157'de geniş zaman ('-er', '-ar', '-ır') ile; 'kânet', 'âmenû', 've 'azzerûhu', 've nasarûhu', 've'ttebe'u', 'unzile' PERF 7:157'de sıfat-fiil ve zarf-fiil ('-an', '-ip', '-en', '-anlar') ile; "
 "'yuhyî', 've yumîtu' IMPF 7:158'de geniş zaman ('-ir', '-ür') ile; 'yu'minu' IMPF 7:158'de sıfat-fiil ('-en') ile; 'tehtedûn' IMPF 7:158'de geniş zaman ('-ursunuz') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): bölüm açılışı — eş edatlar bu blokta",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 157 158 41'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:158 tarayıcı adayı (kökler أرض, حيي, سمو, موت; işaret C_recâ) — çıpa değil (hüküm ve çağrı, doğa iddiası yok); 7:157 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:157 ('l-ma'rûfi' / 'l-munkeri'; 't-tayyibâti' / 'l-xabâ'ise'; 've yuhillu' / 've yuharrimu'); 7:158 ('yuhyî' / 've yumîtu'; 's-semâvâti' / 've'l-ardi'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök تبع 7:157 ('yettebi'ûne', 've'ttebe'u') ve 7:158 ('ve'ttebi'ûhu') ile blok içi; kök رسل 7:157 ('r-rasûle') ve 7:158 ('rasûlu', 've rasûlihi') ile blok içi; kök نبأ 7:157 ('n-nebiyye') ve 7:158 ('n-nebiyyi') ile blok içi; kök أمم 7:157 ('l-ummiyye') ve 7:158 ('l-ummiyyi') ile blok içi; kök أمن 7:157 ('âmenû') ve 7:158 ('fe-âminû', 'yu'minu') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 15-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 41 ve 42; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b41/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 157 158 41'; lem_bozuk.py 41 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 157 158 → AYN_SONUC; sunum/bolum4_kurallar.py 157 158 41 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 157 158 41 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 51)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 41 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('rasûl', 'nebiyy', 'ummiyy', 'ellezî', 'mulk', 'semâ'', 'ard', 'lâ', 'ilâh', 'illâ', 'ahyâ', 'emâte'); joker '_' önek lemmalı ya da lemmasız öğede ('lehû' 10. kelime — 'dizi 7 158 10 13'; 'huve' 17. kelime — 'dizi 7 158 12 17', 'dizi 7 158 14 19'; dizi aracı önek lemmasını öğe saymıyor); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (157, 158): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_157_158.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b40k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '157', '158'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '157', '158', '41'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '157', '158', '41'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '157', '158', '41', '--tazelik-yok')}
    for _n in range(7, 51): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '157', '158', '41')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50 = [_R['B%d' % _n].splitlines() for _n in range(6, 51)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
