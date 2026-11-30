# sûre 7 blok 37 (7:148-150) ARIZA oluşturucu — bölüm 14-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b38/olcum.txt'
os.environ['SAY2'] = '/home/claude/b38/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b37.txt', encoding='utf-8').read() + ']'))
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
 ('7:149', "'kâne min xâsir'", 2, 'say 7:149 16-18', "harekesiz 'le-nekûnenne mine'l-xâsirîn' (16-18. kelime)", ('dizi 7 149 16 18', 'kâne min xâsir', '16-18', 'biçim farkı (dizi 7 149 16 18): 7:23 yazım eş')),
 ('7:150', "'lâ ce'ale ma'a qavm zâlim'", 2, 'say 7:150 35-39', "harekesiz 've lâ tec'alnî ma'a'l-qavmi'z-zâlimîn' (35-39. kelime)", ('dizi 7 150 35 39', "lâ ce'ale ma'a qavm zâlim", '35-39', 'biçim farkı (dizi 7 150 35 39): 7:47 zamir eki, önek; öneksiz eş koşusu (dizi 7 150 35 39): 7:47 → önek kesilmiş sûre içi 1')),
 ('7:150', "'xalefe min ba'd'", 2, 'say 7:150 10-12', "harekesiz 'xaleftumûnî min ba'dî' (10-12. kelime)", ('dizi 7 150 10 12', "xalefe min ba'd", '10-12', 'biçim farkı (dizi 7 150 10 12): basılmamış eş fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 150 10 12): basılmamış eş → önek kesilmiş sûre içi 1')),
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

VF_YAZI = {148: {1: "'ve'ttexaze'", 10: "'lehû'", 12: "'e-lem'", 17: "'ve lâ'", 21: "'ve kânû'"}, 149: {1: "'ve lemmâ'", 5: "'ve raev'", 10: "'le-in'", 14: "'ve yağfir'", 15: "'lenâ'", 16: "'le-nekûnenne'"}, 150: {1: "'ve lemmâ'", 13: "'e-'aciltum'", 16: "'ve elqâ'", 18: "'ve exaze'", 19: "'bi-ra'si'", 29: "'ve kâdû'", 31: "'fe-lâ'", 33: "'biye'", 35: "'ve lâ'"}}
sys.path.insert(0, '/home/claude/b38/yap')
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
open('/home/claude/b38/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '38')
BLOKLAR = [str(i) for i in range(1, 39)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '38', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b38/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '148', '150', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b38/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b38/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '148', '150', '38').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_148_150.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:148', '7:149', '7:150'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_148_150.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(148, 151))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:148 kök بعد ('ba'dihî' 5. kelime — sonra); 7:148 kök جسد ('ceseden' 9. kelime — gövde, heykel); 7:149 'lemmâ' ('ve lemmâ' 1. kelime — morph T, zaman); 7:150 'lemmâ' ('ve lemmâ' 1. kelime — morph T, zaman); 7:150 kök بعد ('ba'dî' 12. kelime — sonra); 7:150 kök رأس ('bi-ra'si' 19. kelime — baş); 7:150 kök قتل ('yaqtulûnenî' 30. kelime — öldürme): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '148', '150', '38')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b38/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 39)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(148, 151))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b38/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b38/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK3 + "', _esc2(re.search(r'aktör: adlı .*?rol fail\)', _OL[2]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 147, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta sunum/cakisma.py üye çıkarımı yalnız kelime numaralı kayıttan ('… karşılığı (N. kelime') — bölüm 49 kuralı 3 (karar cümlesindeki 'gör-' 'nazara' yapıntısı gruptan düştü); yeni kökler جرر ve شمت (7:150 21. ve 32. kelime 'yecurruhû', 'tuşmit'; yamalar/yama_kok_7_148.py → kok_ekle_7.py, kok_turkce 1641; ölçüm yeniden alındı); bölüm 13 kapanışında sunum/bolum49_kurallar.py (kural 1-5) eklendi, sunum/geriye_donuk.py ve mutasyon_sina buna göre güncellendi — önceki commit'te, kapanış mutasyon sınaması 517 / 517; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 623",
 "geriye dönük koşu (sûre 7 bölüm 13 kapanışı, komut 'python3 sunum/geriye_donuk.py b37k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 148 150 38'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:148-150 esmâ yok; 7:148-150 lafız yok; 7:149 Rab (13. kelime); 7:150 Rab (15. kelime); 7:148 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 148 150 38'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(148, 151)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 148 150 38'): KALAN_P",
 "ölçüm aktör: 7:148 adlı Mûsâ (3. kelime, mecrur); 7:150 adlı Mûsâ (3. kelime, fail); 7:149 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:148 soru — INTG 1 'e-lem' (12.), NEG 3 'e-lem' (12.), 'lâ' (15.), 've lâ' (17.); 7:149 şart — CERT 1 'qad' (7.), COND 1 'le-in' (10.), EMPH 3 'le-in' (10.), 'le-nekûnenne' (16.), NEG 1 'lem' (11.); 7:150 soru, yasak — INTG 1 'e-'aciltum' (13.), NEG 1 've lâ' (35.), PRO 1 'fe-lâ' (31.), biçim NEHY",
 "morph ACC ('ennehû' 7:148 14., 'ennehum' 7:149 6., 'inne' 7:150 26.), T ('ve lemmâ' 7:149 1. ve 7:150 1.), REL ('bi'semâ' 7:150 9.), LOC ('ma'a' 7:150 37.), CIRC ('ve kânû' 7:148 21.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:150 ★★★ (kaynak hapaks, z=6,79; eşiği geçen öbür ölçüler: n z=2,82); 7:148 ve 7:149 yıldız yok",
 "fâsıla: 7:147 ن → 7:148 ن (" + _F[0] + ") → 7:149 ن (" + _F[1] + ") → 7:150 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:148 20:88 (emsal olarak basıldı); 7:149 xref yok; 7:150 7:47, 23:94 (basılmış), 20:86 (emsal olarak basıldı)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:149 'kâne min xâsir' süzgeç GEÇMEZ; 7:150 'lâ ce'ale ma'a qavm zâlim' süzgeç GEÇER, 'xalefe min ba'd' süzgeç GEÇMEZ; 7:148 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:148 adlı 'mûsâ' (3.); 3MS ('ve'ttexaze' — fiil uyumu, fail 2. kelime; 'yukellimuhum', 'yehdîhim' — gönderge ''iclen' 8. kelime; ekler 'ba'dihî' — gönderge 'mûsâ' 3. kelime, 'lehû', 'ennehû', 'ttexazûhu' — gönderge ''iclen' 8. kelime), 3MP ('yerev', 'ttexazûhu', 've kânû' — gönderge 'qavmu' 2. kelime; ekler 'huliyyihim', 'yukellimuhum', 'yehdîhim'); "
 "7:149 edilgen 3MS ('suqita' — nâib fâil 'fî eydîhim', deyim), 3MP ('ve raev', 'dallû', 'qâlû' — gönderge 7:148 2. kelime; ekler 'eydîhim', 'ennehum'), söz içi konuşan 1P ('le-nekûnenne'; ekler 'yerhamnâ', 'rabbunâ', 'lenâ'), 3MS ('yerhamnâ' — fiil uyumu, fail 13. kelime; 've yağfir' — gönderge 'rabbunâ' 13. kelime); "
 "7:150 adlı 'mûsâ' (3.); 3MS ('raca'a' — fiil uyumu, fail 3. kelime; 'qâle' 8. kelime, 've elqâ', 've exaze', 'yecurruhû' — gönderge 'mûsâ' 3. kelime; 'qâle' 23. kelime — gönderge 'exîhi' 20. kelime; ekler 'qavmihî', 'exîhi', 'yecurruhû', 'ileyh'), söz içi 3MS ('bi'semâ' — yerme fiili), söz içi muhatap 2MP ('xaleftumûnî', 'e-'aciltum'; ek 'rabbikum'), söz içi konuşan 1S eki ('xaleftumûnî', 'ba'dî', 'umme', 'stad'afûnî', 'yaqtulûnenî', 'biye', 'tec'alnî'), söz içi 3MP ('stad'afûnî', 've kâdû', 'yaqtulûnenî' — gönderge 'l-qavme' 27. kelime), söz içi 3FS ('tuşmit' — morph etiketi, muhatap 2MS okunur), söz içi muhatap 2MS ('tec'alnî')",
 "7:148-150 gönderge zinciri: 7:148 3MS göndergesi ''iclen' ve 'mûsâ', 3MP göndergesi 'qavmu'; 7:149 3MP göndergesi 7:148 'qavmu'; 7:150 'qâle' (23. kelime) göndergesi 'exîhi' (okuma)",
 "edilgen: 7:149 'suqita' (2. kelime; I. bab edilgen — ölçüm EDİLGEN 1/7); 7:148 ve 7:150 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:148 söz yok (anlatı); 7:149 söz içi 10-18. kelime ('qâlû' 9. kelime ardından; ayet sonunda kapanır); 7:150 söz içi 9-15. kelime ('qâle' 8. kelime ardından; 15. kelimede kapanır), söz içi 24-39. kelime ('qâle' 23. kelime ardından; ayet sonunda kapanır); REM sapması 7:150 (31. kelime) — 'fe-lâ' söz içinde yasak cümlesi başı, muhatap 2MS sürer; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 148 150 38' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:148 've'ttexaze' (1.) REM, 've lâ' (17.) CONJ, 've kânû' (21.) CIRC; 7:149 've lemmâ' (1.) REM, 've raev' (5.) CONJ, 've yağfir' (14.) CONJ; 7:150 've lemmâ' (1.) CONJ, 've elqâ' (16.) CONJ, 've exaze' (18.) CONJ, 've kâdû' (29.) CONJ, 'fe-lâ' (31.) REM, 've lâ' (35.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:149 ◈B يدي ('eydîhim' 4. kelime — B3); 7:148 ve 7:150 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 148 150 38'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:148 (20:88), 7:149 (yok), 7:150 (20:86); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:148 أخذ ×2; 7:150 قول ×2, قوم ×3; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:148 bölüm açılışı, şahıs geçişi yok, edim geçişi soru → soru; 7:149 söz açılır, söz kapanır (ayet içi), şart → cevap (COND 'in' 10. kelime / 'le-nekûnenne' 16. kelime), şahıs geçişi yok, edim geçişi soru → şart; "
 "7:150 söz açılır, söz kapanır (ayet içi), söz açılır, söz kapanır (ayet içi), muhatap 2MP, muhatap geçişi 2MP → 2MS, şahıs geçişi yok, edim geçişi şart → soru, yasak; ölçüm iltifât 7:148-150 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:148 'e-lem yerev ennehû lâ yukellimuhum' — soru ve olumsuzluk edatı, muzâri, nesne cümlesi açan 'enne' ve olumsuz muzâri (morph INTG + NEG + IMPF + ACC + NEG + IMPF); 7:150 'bi'semâ xaleftumûnî min ba'dî' — yerme fiili, 'mâ' ve mazi (morph PERF + REL + PERF + P + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:148 8-11. kelime — 20:88 ile harekesiz eş (sayım: 'say 7:148 8-11'); 7:150 3-7. kelime — 20:86 ile harekesiz eş (sayım: 'say 7:150 3-7'); 7:150 2-8. kelime — 20:86 ile lemma dizisi eşi (sayım: 'dizi 7 150 2 8'); 7:150 35-39. kelime — 7:47 ile lemma dizisi eşi (sayım: 'dizi 7 150 35 39'); "
 "7:148 kök أخذ ikilemesi; 7:150 kök قول ve قوم ikilemesi; geniş eşli sayımlar: 'say 7:149 16-18'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 38'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "''iclen ceseden lehû xuvârun' 7:148 'böğürmesi olan bir buzağı heykeli' / 20:88 'böğüren bir buzağı heykeli' (emsal metninde) — çakışma — tam okuma sonu ('li' ile 'böğürmesi olan' / emsalde sıfat-fiil 'böğüren'); "
 "'mûsâ ilâ qavmihî ğadbâne esifen' 7:150 'Mûsâ öfkeli ve üzgün olarak kavmine' / 20:86 'Mûsâ kavmine öfkeli ve üzgün' (emsal metninde) — çakışma — tam okuma sonu (sıra farkı ve 'olarak' takdiri); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:148 've'ttexaze' PERF — meal 'edindi'; 'yerev' IMPF JUS ('lem' ile) — meal 'görmediler'; 'yukellimuhum' IMPF IND ('lâ' ile) — meal 'konuşmadığını'; 'yehdîhim' IMPF IND ('lâ' ile) — meal 'iletmediğini'; 'ttexazûhu' PERF — meal 'edindiler'; 've kânû' PERF ('ve' CIRC ile) — meal 'olarak'; "
 "7:149 'suqita' PERF PASS ('lemmâ' ile) — meal 'düşürülüp'; 've raev' PERF — meal 'görünce'; 'dallû' PERF ('qad' ile) — meal 'saptıklarını'; 'qâlû' PERF — meal 'dediler'; 'yerhamnâ' IMPF JUS ('lem' ile) — meal 'etmez'; 've yağfir' IMPF JUS — meal 'bağışlamazsa'; 'le-nekûnenne' IMPF IND — meal 'oluruz'; "
 "7:150 'raca'a' PERF ('lemmâ' ile) — meal 'dönünce'; 'qâle' PERF (8. kelime) — meal 'dedi'; 'bi'semâ' PERF — meal 'ne kötü'; 'xaleftumûnî' PERF — meal 'geçtiniz'; 'e-'aciltum' PERF ('e' ile) — meal 'acele mi ettiniz'; 've elqâ' PERF — meal 'attı'; 've exaze' PERF — meal 'yakaladı'; 'yecurruhû' IMPF IND — meal 'çekiyordu'; 'qâle' PERF (23. kelime) — meal 'Dedi'; 'stad'afûnî' PERF — meal 'saydı'; 've kâdû' PERF — meal 'neredeyse'; 'yaqtulûnenî' IMPF IND — meal 'öldüreceklerdi'; 'tuşmit' IMPF JUS ('lâ' ile) — meal 'sevindirme'; 'tec'alnî' IMPF JUS ('lâ' ile) — meal 'kılma'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'yukellimuhum', 'yehdîhim' IMPF 7:148'de isim-fiil ('-madığını', '-mediğini') ile; 've kânû' PERF 7:148'de zarf-fiil ('olarak') ile; 'suqita' PERF 7:149'da zarf-fiil ('-üp') ile; 've raev' PERF 7:149'da zarf-fiil ('-ünce') ile; 'dallû' PERF 7:149'da isim-fiil ('-tıklarını') ile; 'yerhamnâ', 've yağfir' IMPF JUS 7:149'da geniş zaman ve şart ('-mez', '-mazsa') ile; 'le-nekûnenne' IMPF 7:149'da geniş zaman ('-uruz') ile; "
 "'raca'a' PERF 7:150'de zarf-fiil ('-ünce') ile; 'yecurruhû' IMPF 7:150'de geçmişte süreklilik ('-iyordu') ile; 've kâdû' PERF 7:150'de zarf ('neredeyse') ile; 'yaqtulûnenî' IMPF 7:150'de geçmiş zamanın geleceği ('-eceklerdi') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): bölüm açılışı — eş edatlar bu blokta",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 148 150 38'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:148-150 tarayıcı vermedi (cipa_tarama7_adaylari.json) — anlatı, söz ve hitap, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:148-150 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök أخذ 7:148 ('ve'ttexaze', 'ttexazûhu') ve 7:150 ('ve exaze') ile bölüm içi; kök قوم 7:148 ('qavmu') ve 7:150 ('qavmihî', 'l-qavme', 'l-qavmi') ile bölüm içi; kök بعد 7:148 ('ba'dihî') ve 7:150 ('ba'dî') ile bölüm içi; kök عجل 7:148 (''iclen') ve 7:150 ('e-'aciltum') ile bölüm içi; kök رأي 7:148 ('yerev') ve 7:149 ('ve raev') ile bölüm içi; kök كون 7:148 ('ve kânû') ve 7:149 ('le-nekûnenne') ile bölüm içi; kök ظلم 7:148 ('zâlimîn') ve 7:150 ('z-zâlimîn') ile bölüm içi; kök قول 7:149 ('qâlû') ve 7:150 ('qâle', 'qâle') ile bölüm içi; kök ربب 7:149 ('rabbunâ') ve 7:150 ('rabbikum') ile bölüm içi; bölümün önceki bloklarıyla ortak kökler: yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 14-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 38, 39 ve 40; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b38/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 148 150 38'; lem_bozuk.py 38 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 148 150 → AYN_SONUC; sunum/bolum4_kurallar.py 148 150 38 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 148 150 38 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 50)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 38 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla (''icl', 'cesed', 'xuvâr', 'raca'a', 'mûsâ', 'ilâ', 'qavm', 'ğadbân', 'esif', 'qâle', 'kâne', 'min', 'xâsir', 'lâ', 'ce'ale', 'ma'a', 'zâlim', 'xalefe', 'ba'd'); joker '_' önek lemmalı öğede ('lehû' 10. kelime — 'dizi 7 148 8 11'; dizi aracı önek lemmasını öğe saymıyor); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (148, 150): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_148_150.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b37k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '148', '150'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '148', '150', '38'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '148', '150', '38'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '148', '150', '38', '--tazelik-yok')}
    for _n in range(7, 50): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '148', '150', '38')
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
