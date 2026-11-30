# sûre 7 blok 29 (7:103-108) ARIZA oluşturucu — bölüm 11-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b29/olcum.txt'
os.environ['SAY2'] = '/home/claude/b29/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b28.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Mûsâ Firavun'a; asa ve el; sihirbazlar'"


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
 ('7:103', "'nazara keyfe kâne 'âqibe mufsid'", 2, 'say 7:103 12-16', "harekesiz 'fe'nzur keyfe kâne 'âqibetu'l-mufsidîn' (12-16. kelime)", ('dizi 7 103 12 16', "nazara keyfe kâne 'âqibe mufsid", '12-16', 'biçim farkı (dizi 7 103 12 16): 7:86 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 103 12 16): 7:86 → önek kesilmiş sûre içi 1')),
 ('7:103', "'nazara keyfe kâne 'âqibe'", 3, 'say 7:103 12-15', "harekesiz 'fe'nzur keyfe kâne 'âqibetu' (12-15. kelime)", ('dizi 7 103 12 15', "nazara keyfe kâne 'âqibe", '12-15', 'biçim farkı (dizi 7 103 12 15): 7:84 yazım eş; 7:86 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 103 12 15): 7:84 → önek kesilmiş sûre içi 2; 7:86 → önek kesilmiş sûre içi 1')),
 ('7:104', "'rasûl min rabb 'âlem'", 3, 'say 7:104 5-8', "harekesiz 'rasûlun min rabbi'l-'âlemîn' (5-8. kelime)", ('dizi 7 104 5 8', "rasûl min rabb 'âlem", '5-8', 'biçim farkı (dizi 7 104 5 8): 7:61 yazım eş; 7:67 yazım eş')),
 ('7:105', "'en lâ qâle 'alâ allâh illâ haqq'", 2, 'say 7:105 3-9', "harekesiz 'en lâ eqûle 'ala'llâhi illa'l-haqqa' (3-9. kelime)", ('dizi 7 105 3 9', "en lâ qâle 'alâ allâh illâ haqq", '3-9', 'biçim farkı (dizi 7 105 3 9): basılmamış eş fiil çekimi, zamir eki')),
 ('7:105', "'qad câ'e beyyine min rabb'", 3, 'say 7:105 10-14', "harekesiz 'qad ci'tukum bi-beyyinetin min rabbikum' (10-14. kelime)", ('dizi 7 105 10 14', "qad câ'e beyyine min rabb", '10-14', "biçim farkı (dizi 7 105 10 14): 7:73 fiil çekimi, i'râb, zamir eki, önek; 7:85 fiil çekimi, i'râb, zamir eki, önek; öneksiz eş koşusu (dizi 7 105 10 14): 7:73 → önek kesilmiş sûre içi 2; 7:85 → önek kesilmiş sûre içi 2")),
 ('7:105', "'qâle 'alâ allâh'", 4, 'say 7:105 5-7', "harekesiz 'eqûle 'ala'llâhi' (5-7. kelime)", ('dizi 7 105 5 7', "qâle 'alâ allâh", '5-7', 'biçim farkı (dizi 7 105 5 7): 7:28 fiil çekimi, zamir eki, önek; 7:33 fiil çekimi, zamir eki; basılmamış eş fiil çekimi, zamir eki; öneksiz eş koşusu (dizi 7 105 5 7): 7:28 → önek kesilmiş sûre içi 1; 7:33 → önek kesilmiş sûre içi 1; basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:106', "'in kâne min sâdiq'", 2, 'say 7:106 8-11', "harekesiz 'in kunte mine's-sâdiqîn' (8-11. kelime)", ('dizi 7 106 8 11', 'in kâne min sâdiq', '8-11', 'biçim farkı (dizi 7 106 8 11): 7:70 yazım eş')),
 ('7:106', "'in kâne min'", 3, 'say 7:106 8-10', "harekesiz 'in kunte mine' (8-10. kelime)", ('dizi 7 106 8 10', 'in kâne min', '8-10', 'biçim farkı (dizi 7 106 8 10): 7:70 yazım eş; 7:77 yazım eş')),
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

VF_YAZI = {103: {6: "'bi-âyâtinâ'", 9: "'ve mele'ihî'", 10: "'fe-zalemû'", 11: "'bihâ'", 12: "'fe'nzur'"}, 104: {1: "'ve qâle'", 3: "'yâ fir'avnu'"}, 105: {12: "'bi-beyyinetin'", 15: "'fe-ersil'"}, 106: {5: "'bi-âyetin'", 6: "'fe'ti'", 7: "'bihâ'"}, 107: {1: "'fe-elqâ'", 3: "'fe-izâ'"}, 108: {1: "'ve neza'a'", 3: "'fe-izâ'", 6: "'li'n-nâzirîn'"}}
sys.path.insert(0, '/home/claude/b29/yap')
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
open('/home/claude/b29/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '29')
BLOKLAR = [str(i) for i in range(1, 30)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '29', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b29/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '103', '108', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b29/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b29/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '103', '108', '29').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_103_108.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:103', '7:104', '7:105', '7:106', '7:107', '7:108'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_103_108.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(103, 109))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:103 kök بعد ('ba'dihim' 4. kelime — sonra); 7:107 kök ثعب ('su'bânun' 5. kelime — canlı adı, yılan): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '103', '108', '29')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b29/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 30)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(103, 109))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b29/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b29/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK2 + "', _esc2(re.search(r'aktör: adlı .*?rol meful\+muhatap\)', _OL[1]).group(0)))
_MB = _MB.replace('" + _AK3 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[2]).group(0)))
_MB = _MB.replace('" + _ES5 + "', _esc2(re.search(r'esmâ \S+ 6\. sırada, SON konum, MÜHÜRSÜZ', _OL[4]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 102, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; bölüm 10 kapanışında sunum/bolum46_kurallar.py (kural 1-5) eklendi, sunum/geriye_donuk.py ve mutasyon_sina buna göre güncellendi — önceki commit'te, kapanış mutasyon sınaması 485 / 485; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 549",
 "geriye dönük koşu (sûre 7 bölüm 10 kapanışı, komut 'python3 sunum/geriye_donuk.py b28k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 103 108 29'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:107 'su'bânun mubîn' (5-6. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (yılanın sıfatı) (yamalar/esma_el_7_103_108.txt); 7:103-106 ve 7:108 esmâ yok; 7:105 lafız (7. kelime); 7:103, 7:104, 7:106, 7:107 ve 7:108 lafız yok; 7:104 Rab (7. kelime), 7:105 Rab (14. kelime); 7:103, 7:106, 7:107 ve 7:108 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 103 108 29'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:107 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el hayır): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(103, 109)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 103 108 29'): KALAN_P",
 "ölçüm aktör: 7:103 adlı Mûsâ (5. kelime, meful) ve Firavun (8. kelime, mecrur); 7:104 adlı Mûsâ (2. kelime, fail+konuşan) ve Firavun (3. kelime, meful+muhatap); 7:105 adlı İsrâil (18. kelime, mecrur); 7:106, 7:107 ve 7:108 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:103 emir — IMPV 1 'fe'nzur' (12.); 7:104 nida — VOC 1 'yâ fir'avnu' (3.); 7:105 emir — CERT 1 'qad' (10.), IMPV 1 'fe-ersil' (15.), NEG 1 'lâ' (4.), RES 1 'illâ' (8.), biçim HASR; "
 "7:106 emir, şart — COND 2 'in' (2.), 'in' (8.), IMPV 1 'fe'ti' (6.); 7:107 haber — kip yok; 7:108 haber — kip yok",
 "morph ACC ('innî' 7:104 4.), SUB ('en' 7:105 3.), CAUS ('fe-ersil' 7:105 15.), LOC ('ma'iye' 7:105 16.), RSLT ('fe'ti' 7:106 6.), SUR ('fe-izâ' 7:107 3., 7:108 3.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:104 ★★ (kaynak rab, z=2,34); 7:105 ★ (kaynak rab, z=0,86; kafiye kırığı); 7:103, 7:106, 7:107 ve 7:108 yıldız yok",
 "fâsıla: 7:102 ن → 7:103 ن (" + _F[0] + ") → 7:104 ن (" + _F[1] + ") → 7:105 ل (" + _F[2] + ") → 7:106 ن (" + _F[3] + ") → 7:107 ن (" + _F[4] + ") → 7:108 ن (" + _F[5] + ") — N sınıfı, 7:105 ل sınıfı KAFİYE KIRILMASI (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:103 7:86, 27:14 (basılmış); 7:104 7:61, 7:67, 26:16, 43:46 (basılmış); 7:105 4:171, 6:157, 7:73, 7:85, 40:66 (basılmış), 20:47, 40:28 (emsal olarak basıldı), okunmuş 1 ayet ve okunmamış 1 ayet (sûre içi 1); 7:106 26:31 (emsal olarak basıldı); 7:107 26:32 (emsal olarak basıldı); 7:108 26:33 (emsal olarak basıldı)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:103 'nazara keyfe kâne 'âqibe mufsid' ve 'nazara keyfe kâne 'âqibe' süzgeç GEÇER; 7:104 'rasûl min rabb 'âlem' süzgeç GEÇER; 7:105 'en lâ qâle 'alâ allâh illâ haqq', 'qad câ'e beyyine min rabb' ve 'qâle 'alâ allâh' süzgeç GEÇER; 7:106 'in kâne min sâdiq' ve 'in kâne min' süzgeç GEÇER; 7:107 ve 7:108 nakarat3 kalıbı yok; "
 "sûre içi eşler — 7:28, 7:33, 7:61, 7:67, 7:70, 7:73, 7:77, 7:84, 7:85, 7:86 (basılmış), okunmamış 1 ayet (sûre içi 1)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:103 adlı 'mûsâ' (5.), 'fir'avne' (8.); konuşan 1P ('be'asnâ'; ekler 'be'asnâ', 'bi-âyâtinâ'), 3MP ('fe-zalemû' — sayı uyumsuz, gönderge 'mele'ihî' 9. kelime; ek 'ba'dihim' — gönderge 7:101 9. kelime), 3MS eki ('mele'ihî' — gönderge 'fir'avne' 8. kelime), 3FS eki ('bihâ' — gönderge 'bi-âyâtinâ' 6. kelime), muhatap 2MS ('fe'nzur'), 3MS ('kâne' — fiil uyumu, fail 15. kelime, cinsiyet farkı); "
 "7:104 adlı 'mûsâ' (2.), 'fir'avnu' (3.); 3MS ('ve qâle' — fiil uyumu, fail 2. kelime), söz içi konuşan 1S eki ('innî'); "
 "7:105 adlı 'isrâ'îl' (18.); söz içi konuşan 1S ('eqûle', 'ci'tukum'; ekler 'ci'tukum', 'ma'iye'), söz içi muhatap 2MP eki ('ci'tukum', 'rabbikum'), söz içi muhatap 2MS ('fe-ersil'); "
 "7:106 3MS ('qâle' — gönderge 7:104 3. kelime), söz içi muhatap 2MS ('kunte', 'ci'te', 'fe'ti', 'kunte'; ekler 'kunte', 'ci'te', 'kunte'), söz içi 3FS eki ('bihâ' — gönderge 'bi-âyetin' 5. kelime); "
 "7:107 3MS ('fe-elqâ' — gönderge 7:104 2. kelime; ek ''asâhu'), 3FS zamiri ('hiye' — gönderge ''asâhu' 2. kelime, cinsiyet farkı); "
 "7:108 3MS ('ve neza'a' — gönderge 7:104 2. kelime; ek 'yedehû'), 3FS zamiri ('hiye' — gönderge 'yedehû' 2. kelime)",
 "7:103-108 gönderge zinciri: 7:103 3MP eki göndergesi 7:101 'rusuluhum'; 7:106 'qâle' göndergesi 7:104 'fir'avnu'; 7:107 ve 7:108 3MS göndergesi 7:104 'mûsâ' (okuma)",
 "edilgen: 7:103-108 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:103 söz yok; 7:104 söz içi 3-8. kelime ('ve qâle' 1. kelime ardından; ayet sonunda kapanmıyor); 7:105 söz sürüyor, 18. kelimede kapanır; 7:106 söz içi 2-11. kelime ('qâle' 1. kelime ardından; 11. kelimede kapanır); 7:107 ve 7:108 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 103 108 29' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:103 've mele'ihî' (9.) CONJ, 'fe-zalemû' (10.) REM, 'fe'nzur' (12.) REM; 7:104 've qâle' (1.) CONJ; 7:105 'fe-ersil' (15.) CAUS; 7:106 'fe'ti' (6.) RSLT; 7:107 'fe-elqâ' (1.) REM, 'fe-izâ' (3.) CONJ; 7:108 've neza'a' (1.) REM, 'fe-izâ' (3.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:108 ◈B يدي ('yedehû' 2. kelime — B3); 7:103-107 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 103 108 29'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 6 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:103 (yok), 7:104 (yok), 7:105 (40:28, 20:47), 7:106 (26:31), 7:107 (26:32, 26:33), 7:108 (26:33, 26:32); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:105 حقق ×2; 7:106 كون ×2; ayetler arası kalıp 'fe-izâ hiye' (7:107, 7:108) — lemma dizisi 'dizi 7 107 3 4' / 'dizi 7 108 3 4'; ani oluş kalıbı, bağ kurulmadı (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:103 bölüm açılışı, muhatap 2MS, şahıs sayısında toplam farkı (1P 2 · 3. şahıs 5 — ölçüm baskın 1), şahıs geçişi yok, edim geçişi şart → emir; 7:104 söz açılır, şahıs sayısında beraberlik (1S 1 · 3. şahıs 1 — ölçüm baskın 3), şahıs geçişi 1 → 3, edim geçişi emir → nida; "
 "7:105 söz kapanır, şahıs sayısında toplam farkı (1. şahıs 4 · 2. şahıs 3 — kelime başına 3 / 3; ölçüm baskın 1), muhatap geçişi 2MP → 2MS, cevap edatı kapsam dışı (morph CAUS 'fe-ersil' 15. kelime), şahıs geçişi 3 → 1, edim geçişi nida → emir; 7:106 söz açılır, söz kapanır, şart → cevap (COND 'in' 2. kelime; cevap 'fe'ti' 6. kelime), şart → cevap (COND 'in' 8. kelime; cevap önde 'fe'ti' 6. kelime), şahıs geçişi 1 → 2, edim geçişi emir → emir, şart; "
 "7:107 şahıs geçişi 2 → 3, edim geçişi emir, şart → haber; 7:108 şahıs geçişi yok, edim geçişi haber → haber; ölçüm iltifât 7:103-108 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:103 'summe be'asnâ min ba'dihim' — atıf edatı, fiil, harf-i cer ve zarf (morph CONJ + PERF + P + N); 7:105 'haqîqun 'alâ en lâ eqûle' — haber, harf-i cer, masdar edatı, olumsuzluk edatı ve muzâri (morph N + P + SUB + NEG + IMPF); "
 "7:107 'fe-izâ hiye su'bânun mubîn' — atıf, ani oluş edatı, zamir, isim ve sıfat (morph CONJ + SUR + PRON + N + ADJ)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:103 5-9. kelime — 43:46 ile lemma dizisi eşi (sayım: 'dizi 7 103 5 9'; basılmış); 7:103 12-16. kelime — 27:14 ile harekesiz eş (sayım: 'say 7:103 12-16'; basılmış); 7:104 5-8. kelime — 7:61 ve 7:67 ile lemma dizisi eşi (sayım: 'dizi 7 104 5 8'; basılmış); "
 "7:105 10-14. kelime — 40:28 ile lemma dizisi eşi (sayım: 'dizi 7 105 10 14'); 7:105 15-18. kelime — 20:47 ile lemma dizisi eşi (sayım: 'dizi 7 105 15 18'); 7:106 6-11. kelime — 26:31 ile lemma dizisi eşi (sayım: 'dizi 7 106 6 11'); 7:107 1-6. kelime — 26:32 ile harekesiz eş (sayım: 'say 7:107 1-6'; ölçüm esit2 TAM); "
 "7:108 1-6. kelime — 26:33 ile harekesiz eş (sayım: 'say 7:108 1-6'; ölçüm esit2 YAKIN); 7:105 kök حقق ikilemesi; 7:106 kök كون ikilemesi; geniş eşli sayımlar: yok",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 29'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'min rabbikum' 7:105 'Rabbinizden' / 40:28 'Rabbinizden' (emsal metninde) — çakışma değil (daraltılmış kalıp; 'say 7:105 10-14' korpusta 1, 'dizi 7 105 10 14' 40:28 ile eş — yazım / çekim farkı); 'benî isrâ'îl' 7:105 'İsrâiloğullarını' / 20:47 'İsrâiloğullarını' (emsal metninde) — çakışma değil (daraltılmış kalıp; 'say 7:105 15-18' korpusta 1, 'dizi 7 105 15 18' ve 'dizi 7 105 14 18' 20:47 ile eş — yazım / çekim farkı); 'in kunte mine's-sâdiqîn' 7:106 'söyleyenlerdensen' / 26:31 'söyleyenlerdensen' (emsal metninde) — çakışma değil ('say 7:106 6-7' ve 'say 7:106 6-11' korpusta 1, 'dizi 7 106 6 11' 26:31 ile eş — 'bihâ' / 'bihî' zamir eki farkı); 'fe-elqâ' 7:107 'attı' / 26:32 'attı' (emsal metninde) — çakışma değil (daraltılmış kalıp — 'asâ' kelimesi dışarıda); 'fe-izâ hiye' 7:107 'bir anda' / 26:32 'bir anda' (emsal metninde) — çakışma değil (daraltılmış kalıp; emsaller arası: 26:32 'bir anda' / 26:33 'göründü'); 'su'bânun mubîn' 7:107 'apaçık bir yılan' / 26:32 'apaçık bir yılan' (emsal metninde) — çakışma değil (daraltılmış kalıp); 'fe-izâ hiye' 7:107 'bir anda' / 26:33 'göründü' (emsal metninde) — çakışma — tam okuma sonu ('bir anda' / fiil içi — 'izâ' karşılığı; emsaller arası: 26:32 'bir anda' / 26:33 'göründü'); 've neza'a yedehû' 7:108 'Elini çekip çıkardı' / 26:33 'Elini çekip çıkardı' (emsal metninde) — çakışma değil (daraltılmış kalıp); 'fe-izâ hiye' 7:108 'göründü' / 26:33 'göründü' (emsal metninde) — çakışma değil (daraltılmış kalıp; emsaller arası: 26:32 'bir anda' / 26:33 'göründü'); 'beydâ'u li'n-nâzirîn' 7:108 'bakanlara bembeyaz' / 26:33 'bakanlara bembeyaz' (emsal metninde) — çakışma değil (daraltılmış kalıp); 'fe-izâ hiye' 7:108 'göründü' / 26:32 'bir anda' (emsal metninde) — çakışma — tam okuma sonu (fiil içi / 'bir anda' — 'izâ' karşılığı; emsaller arası: 26:32 'bir anda' / 26:33 'göründü'); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:103 'be'asnâ' PERF — meal 'gönderdik'; 'fe-zalemû' PERF — meal 'zulmettiler'; 'fe'nzur' IMPV — meal 'Bak'; 'kâne' PERF — meal 'oldu'; "
 "7:104 've qâle' PERF — meal 'dedi'; 7:105 'eqûle' IMPF SUBJ ('en lâ' ile) — meal 'söylememem'; 'ci'tukum' PERF ('qad' ile) — meal 'getirdim'; 'fe-ersil' IMPV — meal 'gönder'; "
 "7:106 'qâle' PERF — meal 'Dedi'; 'kunte' PERF (3. kelime; 'in' ile) — meal 'getirmişsen'; 'ci'te' PERF — meal 'getirmişsen'; 'fe'ti' IMPV — meal 'getir'; 'kunte' PERF (9. kelime; 'in' ile) — meal 'söyleyenlerdensen'; 7:107 'fe-elqâ' PERF — meal 'attı'; 7:108 've neza'a' PERF — meal 'çekip çıkardı'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'eqûle' IMPF 7:105'te isim-fiil ('-memem') ile; 'kunte', 'ci'te' PERF 7:106'da şart ('-mişsen', '-densen') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'bi' (P: '-le' / karşılıksız / yönelme eki) — çakışma değil (araç, fiil yönetimi); 'fe' (REM: 'fakat' / karşılıksız) — çakışma değil (istidrâk ve anlatı 'fe'si); 'fe' (CONJ: karşılıksız) — çakışma değil (ani oluş 'fe'si); 'hu' ('onun' / iyelik eki) — çakışma değil (tamlama); 'hâ' ('onlara' / 'onu') — çakışma değil (fiil yönetimi, çekim); 'in' (COND: '-sen' / 'Eğer') — çakışma değil (şart eki ve şart edatı); 'izâ' (SUR: 'bir anda' / karşılıksız) — çakışma değil (ani oluş 'izâ' — açık karşılık ve fiil içi karşılık); 'kum' ('Size' / iyelik eki) — çakışma değil (fiil yönetimi, tamlama); 've' (CONJ: 've' / karşılıksız) — çakışma değil (atıf, söz açılışı); 'î' ('ben' / 'benimle') — çakışma değil (ilgi zamiri ve 'ma'a' tümleci); ''alâ' ('hakkında' / karşılıksız) — çakışma değil ('qâle 'alâ' kalıbı ve 'haqîq' yönetimi)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 103 108 29'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:103-108 tarayıcı vermedi (cipa_tarama7_adaylari.json) — anlatı ve söz, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:103-108 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök رسل 7:104 ('rasûlun') ve 7:105 ('fe-ersil') ile bölüm içi; kök ربب 7:104 ('rabbi') ve 7:105 ('rabbikum') ile bölüm içi; kök أيي 7:103 ('bi-âyâtinâ') ve 7:106 ('bi-âyetin') ile bölüm içi; kök جيأ 7:105 ('ci'tukum') ve 7:106 ('ci'te') ile bölüm içi; kök قول 7:104 ('ve qâle'), 7:105 ('eqûle') ve 7:106 ('qâle') ile bölüm içi; "
 "kök كون 7:103 ('kâne') ve 7:106 ('kunte', 'kunte') ile bölüm içi; kök نظر 7:103 ('fe'nzur') ve 7:108 ('n-nâzirîn') ile bölüm içi; kök بين 7:105 ('bi-beyyinetin') ve 7:107 ('mubîn') ile bölüm içi; bölüm açılışı — bölümün önceki bloğu yok; okuma",
 "bölüm: " + BOL + " bölümü, bölüm 11-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 29, 30 ve 31; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b29/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 103 108 29'; lem_bozuk.py 29 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 103 108 → AYN_SONUC; sunum/bolum4_kurallar.py 103 108 29 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 103 108 29 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 47)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 29 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('nazara', 'keyfe', 'kâne', ''âqibe', 'mufsid', 'rasûl', 'min', 'rabb', ''âlem', 'en', 'lâ', 'qâle', ''alâ', 'allâh', 'illâ', 'haqq', 'qad', 'câ'e', 'beyyine', 'ersele', 'ma'a', 'bunayy' (morph LEM ham biçim), 'isrâ'îl', 'in', 'sâdiq', 'etâ', 'elqâ', ''asâ', 'izâ', 'su'bân', 'mubîn', 'neza'a', 'yed', 'ebyad', 'nâzir', 'mûsâ', 'âye', 'ilâ', 'fir'avn', 'mele''); joker '_' lemmasız zamir öğesinde ('hiye') ve önek lemmalı zamir öğesinde ('bihâ' — önek ب, dizi öğesi boş); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (103, 108): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_103_108.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b28k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '103', '108'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '103', '108', '29'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '103', '108', '29'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '103', '108', '29', '--tazelik-yok')}
    for _n in range(7, 47): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '103', '108', '29')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46 = [_R['B%d' % _n].splitlines() for _n in range(6, 47)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
