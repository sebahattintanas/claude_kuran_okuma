# sûre 7 blok 32 (7:127-129) ARIZA oluşturucu — bölüm 12-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b32/olcum.txt'
os.environ['SAY2'] = '/home/claude/b32/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b31.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'Firavun kavmi; belalar; denizde boğulma'"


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
 ('7:127', "'qâle mele' min qavm fir'avn'", 2, 'say 7:127 1-5', "harekesiz 've qâle'l-mele'u min qavmi fir'avne' (1-5. kelime)", ('dizi 7 127 1 5', "qâle mele' min qavm fir'avn", '1-5', 'biçim farkı (dizi 7 127 1 5): 7:109 önek; öneksiz eş koşusu (dizi 7 127 1 5): 7:109 → önek kesilmiş sûre içi 2')),
 ('7:127', "'qâle mele' min qavm'", 3, 'say 7:127 1-4', "harekesiz 've qâle'l-mele'u min qavmi' (1-4. kelime)", ('dizi 7 127 1 4', "qâle mele' min qavm", '1-4', 'biçim farkı (dizi 7 127 1 4): 7:60 zamir eki, önek; 7:109 önek; öneksiz eş koşusu (dizi 7 127 1 4): 7:60 → önek kesilmiş sûre içi 1; 7:109 → önek kesilmiş sûre içi 2')),
 ('7:127', "'qutillu ibn yestahyî nisâ''", 2, 'say 7:127 15-18', "harekesiz 'se-nuqattilu ebnâ'ehum ve nestahyî nisâ'ehum' (15-18. kelime)", ('dizi 7 127 15 18', "qutillu ibn yestahyî nisâ'", '15-18', 'biçim farkı (dizi 7 127 15 18): basılmamış eş fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 127 15 18): basılmamış eş → önek kesilmiş sûre içi 1')),
 ('7:127', "'efsedu fî ard'", 3, 'say 7:127 9-11', "harekesiz 'li-yufsidû fi'l-ardi' (9-11. kelime)", ('dizi 7 127 9 11', 'efsedu fî ard', '9-11', 'biçim farkı (dizi 7 127 9 11): 7:56 fiil çekimi, zamir eki, önek; 7:85 fiil çekimi, zamir eki, önek; öneksiz eş koşusu (dizi 7 127 9 11): 7:56 → önek kesilmiş sûre içi 2; 7:85 → önek kesilmiş sûre içi 2')),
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

VF_YAZI = {127: {1: "'ve qâle'", 6: "'e-tezeru'", 8: "'ve qavmehû'", 9: "'li-yufsidû'", 12: "'ve yezereke'", 13: "'ve âliheteke'", 15: "'se-nuqattilu'", 17: "'ve nestahyî'", 19: "'ve innâ'"}, 128: {3: "'li-qavmihî'", 5: "'bi'llâhi'", 6: "'ve'sbirû'", 9: "'li'llâhi'"}, 129: {7: "'ve min'", 17: "'ve yestaxlifekum'", 20: "'fe-yenzura'"}}
sys.path.insert(0, '/home/claude/b32/yap')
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
open('/home/claude/b32/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '32')
BLOKLAR = [str(i) for i in range(1, 33)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '32', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b32/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '127', '129', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b32/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b32/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '127', '129', '32').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_127_129.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:127', '7:128', '7:129'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_127_129.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(127, 130))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:127 kök قتل ('se-nuqattilu' 15. kelime — öldürme); 7:129 kök قبل ('qabli' 4. kelime — önce); 7:129 kök بعد ('ba'di' 8. kelime — sonra); 7:129 kök هلك ('yuhlike' 15. kelime — helâk): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '127', '129', '32')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b32/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 33)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(127, 130))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b32/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b32/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol meful\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK2 + "', _esc2(re.search(r'aktör: adlı .*?rol fail\+konusan\)', _OL[1]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 126, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta sunum/edat_etiket.py EDLEM'e 'se' (س) eklendi — bölüm 15 denetimi kuralı 15 (es_edat tanınmayan edat başlığı 0): 7:127 15. kelime; bölüm 11 kapanışında sunum/bolum47_kurallar.py (kural 1-5) eklendi, sunum/geriye_donuk.py ve mutasyon_sina buna göre güncellendi — önceki commit'te, kapanış mutasyon sınaması 497 / 497; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 586",
 "geriye dönük koşu (sûre 7 bölüm 11 kapanışı, komut 'python3 sunum/geriye_donuk.py b31k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 127 129 32'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:127-129 esmâ yok; 7:128 lafız (5. ve 9. kelime); 7:127 ve 7:129 lafız yok; 7:129 Rab (13. kelime); 7:127 ve 7:128 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 127 129 32'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(127, 130)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 127 129 32'): KALAN_P",
 "ölçüm aktör: 7:127 adlı Firavun (5. kelime, mecrur) ve Mûsâ (7. kelime, meful); 7:128 adlı Mûsâ (2. kelime, fail+konuşan); 7:129 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:127 soru — INTG 1 'e-tezeru' (6.), FUT 1 'se-nuqattilu' (15.); 7:128 emir — IMPV 2 'ista'înû' (4.), 've'sbirû' (6.); 7:129 haber — kip yok",
 "morph PRP ('li-yufsidû' 7:127 9.), ACC ('ve innâ' 7:127 19., 'inne' 7:128 7.), LOC ('fevqahum' 7:127 20.), REL ('men' 7:128 11.), SUB ('en' 7:129 5. ve 14., 'mâ' 7:129 9.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:128 ★ (kaynak allah, z=1,97); 7:127 ve 7:129 yıldız yok",
 "fâsıla: 7:126 ن → 7:127 ن (" + _F[0] + ") → 7:128 ن (" + _F[1] + ") → 7:129 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:127 7:60 (basılmış), 7:109 (basılmış), 23:33 (basılmış); 7:128 xref yok; 7:129 10:14 (emsal olarak basıldı), okunmuş 1 ayet",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:127 'qâle mele' min qavm fir'avn' süzgeç GEÇER, 'qâle mele' min qavm' süzgeç GEÇER, 'qutillu ibn yestahyî nisâ'' süzgeç GEÇER, 'efsedu fî ard' süzgeç GEÇER; 7:128 ve 7:129 nakarat3 kalıbı yok; sûre içi eşler — okunmamış 1 ayet (sûre içi 1)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:127 adlı 'fir'avne' (5.), 'mûsâ' (7.); 3MS ('ve qâle' — fiil uyumu, fail 2. kelime; 'qâle' 14. kelime — gönderge 'fir'avne' 5. kelime), söz içi muhatap 2MS ('e-tezeru'; ekler 've yezereke', 've âliheteke'), söz içi 3MS ('ve yezereke' — gönderge 'mûsâ' 7. kelime; ek 've qavmehû'), söz içi 3MP ('li-yufsidû' — gönderge 've qavmehû' 8. kelime; ekler 'ebnâ'ehum', 'nisâ'ehum', 'fevqahum'), söz içi konuşan 1P ('se-nuqattilu', 've nestahyî'; ek 've innâ'); "
 "7:128 adlı 'mûsâ' (2.); 3MS ('qâle' — fiil uyumu, fail 2. kelime; ek 'li-qavmihî'), söz içi muhatap 2MP ('ista'înû', 've'sbirû'), söz içi 3MS ('yûrisuhâ', 'yeşâ'u' — gönderge 'li'llâhi' 9. kelime; ek ''ibâdihî'), söz içi 3FS eki ('yûrisuhâ' — gönderge 'l-arda' 8. kelime); "
 "7:129 3MP ('qâlû' — gönderge 7:128 3. kelime), söz içi konuşan 1P ('ûzînâ' — edilgen; ekler 'te'tiyenâ', 'ci'tenâ'), söz içi muhatap 2MS ('te'tiyenâ', 'ci'tenâ'), 3MS ('qâle' — gönderge 7:128 2. kelime; ''asâ' — fiil uyumu, fail 13. kelime), söz içi 3MS ('yuhlike', 've yestaxlifekum', 'fe-yenzura' — gönderge 'rabbukum' 13. kelime), söz içi muhatap 2MP ('ta'melûn'; ekler 'rabbukum', ''aduvvekum', 've yestaxlifekum')",
 "7:127-129 gönderge zinciri: 7:127 'qâle' (14. kelime) göndergesi 'fir'avne'; 7:129 'qâlû' göndergesi 7:128 'li-qavmihî'; 7:129 'qâle' (11. kelime) göndergesi 7:128 'mûsâ' (okuma)",
 "edilgen: 7:129 'ûzînâ' (2. kelime; IV. bab) — ölçüm EDİLGEN 1/10; 7:127 ve 7:128 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:127 söz içi 6-13. kelime ('ve qâle' 1. kelime ardından; 13. kelimede kapanır), söz içi 15-21. kelime ('qâle' 14. kelime ardından; 21. kelimede kapanır); 7:128 söz içi 4-16. kelime ('qâle' 1. kelime ardından; 16. kelimede kapanır); "
 "7:129 söz içi 2-10. kelime ('qâlû' 1. kelime ardından; 10. kelimede kapanır), söz içi 12-22. kelime ('qâle' 11. kelime ardından; 22. kelimede kapanır); "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 127 129 32' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; REM sapması 7:128 (15. kelime) — süren söz içinde istînâf 've'si ('ve'l-'âqibetu'); "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:127 've qâle' (1.) REM, 've qavmehû' (8.) CONJ, 've yezereke' (12.) CONJ, 've âliheteke' (13.) CONJ, 've nestahyî' (17.) CONJ, 've innâ' (19.) CIRC; 7:128 've'sbirû' (6.) CONJ, 've'l-'âqibetu' (15.) REM; 7:129 've min' (7.) CONJ, 've yestaxlifekum' (17.) CONJ, 'fe-yenzura' (20.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:127 ◈K أرض ('l-ardi' 11. kelime — K1), 7:127 ◈B حيي ('nestahyî' 17. kelime — B4); 7:128 ◈K أرض ('l-arda' 8. kelime — K1); 7:129 ◈K أرض ('l-ardi' 19. kelime — K1)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 127 129 32'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:127 (10:14), 7:128 (yok), 7:129 (10:14); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:127 قول ×2, قوم ×2, وذر ×2; 7:128 أله ×2; 7:129 قول ×2; ayetler arası kalıp 'fi'l-ardi' (7:127, 7:129) — sayım 'say 7:127 10-11' / 'say 7:129 18-19' ve lemma dizisi 'dizi 7 127 10 11' / 'dizi 7 129 18 19'; başka ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:127 bölüm açılışı, söz açılır, söz kapanır, söz açılır, söz kapanır, şahıs geçişi 1 → 3, edim geçişi emir → soru; 7:128 söz açılır, söz kapanır, şahıs geçişi yok, edim geçişi soru → emir; "
 "7:129 söz açılır, söz kapanır, söz açılır, söz kapanır, muhatap geçişi 2MS → 2MP, şahıs sayısında toplam farkı (2MP 5 · 2MS 3 · 3. şahıs 7 — kelime başına 6 / 6; ölçüm baskın 3), şahıs geçişi yok, edim geçişi emir → haber; ölçüm iltifât 7:127-129 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:127 'e-tezeru mûsâ ve qavmehû li-yufsidû' — soru edatı, muzâri, nesne ve amaç lâmıyla fiil (morph INTG + IMPF + PN + CONJ + PRP + IMPF); 7:127 've innâ fevqahum qâhirûn' — hâl 've'si, tekit edatı, mekân zarfı ve haber (morph CIRC + ACC + LOC + ACT_PCPL); "
 "7:129 ''asâ rabbukum en yuhlike' — umma fiili, fail ve masdar edatıyla fiil (morph PERF + N + SUB + IMPF)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:127 10-11. kelime — 10:14 ile harekesiz eş (sayım: 'say 7:127 10-11'); 7:129 21-22. kelime — 10:14 ile harekesiz eş (sayım: 'say 7:129 21-22'); 7:129 20-22. kelime — 10:14 ile lemma dizisi eşi (sayım: 'dizi 7 129 20 22'); "
 "7:127 kök قول, قوم ve وذر ikilemesi; 7:128 kök أله ikilemesi; 7:129 kök قول ikilemesi; geniş eşli sayımlar: 'say 7:127 10-11', 'say 7:129 18-19'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 32'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'fi'l-ardi' 7:127 'yeryüzünde' / 10:14 'yeryüzünde' (emsal metninde) — çakışma değil; 'fi'l-ardi' 7:129 'yeryüzünde' / 10:14 'yeryüzünde' (emsal metninde) — çakışma değil (daraltılmış kalıp; 'dizi 7 129 18 19' 10:14 ile eş); 'keyfe ta'melûn' 7:129 'nasıl davranacağınız' / 10:14 'nasıl davranacağınız' (emsal metninde) — çakışma değil ('say 7:129 20-22' korpusta 1, 'dizi 7 129 20 22' 10:14 ile eş — 'bak-' / 'gör-' 'nazara' karşılığı kalıp dışında); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:127 've qâle' PERF (1. kelime) — meal 'dedi'; 'e-tezeru' IMPF IND ('e' ile) — meal 'bırakacaksın'; 'li-yufsidû' IMPF SUBJ ('li' ile) — meal 'bozgunculuk yapsınlar'; 've yezereke' IMPF SUBJ ('li' ile) — meal 'bıraksın'; 'qâle' PERF (14. kelime) — meal 'Dedi'; 'se-nuqattilu' IMPF IND ('se' ile) — meal 'öldüreceğiz'; 've nestahyî' IMPF IND — meal 'sağ bırakacağız'; "
 "7:128 'qâle' PERF — meal 'dedi'; 'ista'înû' IMPV — meal 'yardım dileyin'; 've'sbirû' IMPV — meal 'sabredin'; 'yûrisuhâ' IMPF IND — meal 'miras bırakır'; 'yeşâ'u' IMPF IND ('men' ile) — meal 'dilediğine'; "
 "7:129 'qâlû' PERF — meal 'Dediler'; 'ûzînâ' PERF — meal 'eziyet gördük'; 'te'tiyenâ' IMPF SUBJ ('en' ile) — meal 'gelmeden'; 'ci'tenâ' PERF ('mâ' ile) — meal 'geldikten'; 'qâle' PERF — meal 'Dedi'; ''asâ' PERF — meal 'Umulur ki'; 'yuhlike' IMPF SUBJ ('en' ile) — meal 'helâk eder'; 've yestaxlifekum' IMPF SUBJ — meal 'halifeler kılar'; 'fe-yenzura' IMPF SUBJ — meal 'bakar'; 'ta'melûn' IMPF IND ('keyfe' ile) — meal 'davranacağınıza'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'e-tezeru' IMPF 7:127'de gelecek zaman ('-acaksın') ile; 'li-yufsidû', 've yezereke' IMPF 7:127'de istek kipi ('-sınlar', '-sın') ile; 'se-nuqattilu', 've nestahyî' IMPF 7:127'de gelecek zaman ('-eceğiz', '-acağız') ile; 'yûrisuhâ' IMPF 7:128'de geniş zaman ('-ır') ile; 'yeşâ'u' IMPF 7:128'de sıfat-fiil ('-diğine') ile; "
 "'te'tiyenâ' IMPF 7:129'da zarf-fiil ('-meden') ile; 'ci'tenâ' PERF 7:129'da zarf-fiil ('-dikten') ile; 'yuhlike', 've yestaxlifekum', 'fe-yenzura' IMPF 7:129'da geniş zaman ('-er', '-ar', '-ar') ile; 'ta'melûn' IMPF 7:129'da sıfat-fiil ('-acağınıza') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'en' (SUB: '-meden' / karşılıksız) — çakışma değil (masdar edatı; umma fiili yönetimi); 'mâ' (SUB: '-dikten') — çakışma değil (masdar edatı); 'li' (PRP / P: 'diye' / yönelme eki / tamlayan eki) — çakışma değil (amaç, yönelme ve aidiyet); 've' (CONJ / CIRC / REM: 've' / 'ise' / karşılıksız) — çakışma değil (atıf, hâl ve istînâf); 'min' (ayrılma eki / karşılıksız) — çakışma değil (ayrılma ve 'min qabl' / 'min ba'd' kalıbı); 'fî' (bulunma eki) — çakışma değil (yer); 'hum' (iyelik eki / 'onların') — çakışma değil (tamlama ve zarf tamlaması); 'kum' (iyelik eki / 'sizi') — çakışma değil (tamlama ve nesne); 'nâ' ('-iz' / 'bize') — çakışma değil ('inne' ismi ve fiil yönetimi); 'ke' ('seni' / iyelik eki) — çakışma değil (nesne ve tamlama); 'hî' / 'hû' (iyelik eki) — çakışma değil (tamlama)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 127 129 32'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:127 tarayıcı adayı (kök أرض; B_ta’lîl) — çıpa değil: anlatı öğesi, doğa iddiası yok (olgu=False); 7:128 ve 7:129 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:127-129 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök قول 7:127 ('ve qâle', 'qâle'), 7:128 ('qâle') ve 7:129 ('qâlû', 'qâle') ile bölüm içi; kök قوم 7:127 ('qavmi', 've qavmehû') ve 7:128 ('li-qavmihî') ile bölüm içi; kök أرض 7:127 ('l-ardi'), 7:128 ('l-arda') ve 7:129 ('l-ardi') ile bölüm içi; kök أله 7:127 ('âliheteke') ve 7:128 ('bi'llâhi', 'li'llâhi') ile bölüm içi; bölümün önceki bloklarıyla ortak kökler: yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 12-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 32, 33 ve 34; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b32/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 127 129 32'; lem_bozuk.py 32 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 127 129 → AYN_SONUC; sunum/bolum4_kurallar.py 127 129 32 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 127 129 32 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 48)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 32 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('qâle', 'mele'', 'min', 'qavm', 'fir'avn', 'efsedu' (morph LEM ham biçim), 'fî', 'ard', 'qutillu' (morph LEM ham biçim), 'ibn', 'yestahyî' (morph LEM ham biçim), 'nisâ'', 'nazara', 'keyfe', ''amile'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]


def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (127, 129): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_127_129.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b31k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '127', '129'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '127', '129', '32'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '127', '129', '32'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '127', '129', '32', '--tazelik-yok')}
    for _n in range(7, 48): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '127', '129', '32')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47 = [_R['B%d' % _n].splitlines() for _n in range(6, 48)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
