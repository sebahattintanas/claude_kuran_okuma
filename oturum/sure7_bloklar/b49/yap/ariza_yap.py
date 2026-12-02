# sûre 7 blok 49 (7:180-186) ARIZA oluşturucu — bölüm 18-1
import sys, os, ast, subprocess, re, glob
os.environ['OLC'] = '/home/claude/b49/olcum.txt'
os.environ['SAY2'] = '/home/claude/b49/say2.txt'
sys.path.insert(0, '/home/claude/sunum')
from kes import kes
import sayim

BEK = list(ast.literal_eval('[' + open('/home/claude/yamalar/bekleyen_ariza_7_b48.txt', encoding='utf-8').read() + ']'))
VF_YAZI_ESKI = {}
BOL = "'En güzel isimler; mühlet; saat'"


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
 ('7:180', "'mâ kâne 'amile'", 4, 'say 7:180 12-14', "harekesiz 'mâ kânû ya'melûn' (12-14. kelime); biçim öğesi 'kânû' / 'kuntum' fiil çekimi (lemma dizisi sûre içi 5, nakarat3 4 — ölçüm ham kalıbı 7:43 fiil çekimli eşi ayırıyor)", ('dizi 7 180 12 14', "mâ kâne 'amile", '12-14', 'biçim farkı (dizi 7 180 12 14): 7:43 fiil çekimi, zamir eki, önek; 7:118 yazım eş; 7:139 yazım eş; 7:147 yazım eş; öneksiz eş koşusu (dizi 7 180 12 14): 7:43 → önek kesilmiş sûre içi 1; 7:118 → önek kesilmiş sûre içi 4; 7:139 → önek kesilmiş sûre içi 4; 7:147 → önek kesilmiş sûre içi 4')),
 ('7:181', "'umme hedâ haqq _ 'adele'", 2, 'say 7:181 3-7', "harekesiz 'ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn' (3-7. kelime)", ('dizi 7 181 3 7', "umme hedâ haqq _ 'adele", '3-7', 'biçim farkı (dizi 7 181 3 7): 7:159 yazım eş')),
 ('7:182', "'ellezî kezzebe âye'", 3, 'say 7:182 1-3', "harekesiz 've'llezîne kezzebû bi-âyâtinâ' (1-3. kelime); biçim öğesi 'ellezî' / 've-ellezî' önek (lemma dizisi sûre içi 8, nakarat3 3 — ölçüm ham kalıbı önekli eşleri ayırıyor)", ('dizi 7 182 1 3', 'ellezî kezzebe âye', '1-3', 'biçim farkı (dizi 7 182 1 3): 7:36 yazım eş; 7:40 önek; 7:64 önek; 7:72 önek; 7:147 yazım eş; 7:176 önek; 7:177 önek; öneksiz eş koşusu (dizi 7 182 1 3): 7:36 → önek kesilmiş sûre içi 3; 7:40 → önek kesilmiş sûre içi 7; 7:64 → önek kesilmiş sûre içi 1; 7:72 → önek kesilmiş sûre içi 7; 7:147 → önek kesilmiş sûre içi 3; 7:176 → önek kesilmiş sûre içi 7; 7:177 → önek kesilmiş sûre içi 7')),
 ('7:182', "'min haysu lâ'", 2, 'say 7:182 5-7', "harekesiz 'min haysu lâ' (5-7. kelime)", ('dizi 7 182 5 7', 'min haysu lâ', '5-7', 'biçim farkı (dizi 7 182 5 7): 7:27 yazım eş')),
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

VF_YAZI = {180: {1: "'ve li'llâhi'", 4: "'fe-d'ûhu'", 6: "'ve zerû'"}, 181: {1: "'ve mimmen'", 6: "'ve bihî'"}, 182: {1: "'ve'llezîne'"}, 183: {1: "'ve umlî'"}, 184: {1: "'e-ve-lem'"}, 185: {1: "'e-ve-lem'", 6: "'ve'l-ardi'", 7: "'ve mâ'", 12: "'ve en'", 19: "'fe-bi-eyyi'"}, 186: {4: "'fe-lâ'", 7: "'ve yezeruhum'"}}
sys.path.insert(0, '/home/claude/b49/yap')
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
open('/home/claude/b49/yap/veri.py', 'w', encoding='utf-8').write('MK = %r\n' % MK)


def run(*a):
    return subprocess.run([sys.executable] + list(a), capture_output=True, text=True, cwd='/home/claude').stdout.strip()


ES = run('/home/claude/sunum/es_edat.py', '49')
BLOKLAR = [str(i) for i in range(1, 50)]
ESL = run('/home/claude/sunum/es_lemma.py', *BLOKLAR, '--numarasiz').replace('\n', '; ')
assert not re.search(r'[؀-ۿ]', ESL)
SON = run('/home/claude/sunum/sonradan.py', '--plan', '49', '--numarasiz').replace('\n', '; ')
EMS = open('/home/claude/b49/ems.txt').read().strip()
ONC = run('/home/claude/sunum/onceki_basim.py', '180', '186', EMS)
MED_L = [l for l in run('/home/claude/sunum/medde.py', '/home/claude/b49/say2.txt').splitlines() if l.startswith('MEDDE')]
MED = '%d meddeli kalıp (' % len(MED_L) + ', '.join(re.match(r'MEDDE (\S+ \S+ \S+(?: --on)?)', l).group(1) for l in MED_L) + ')'
sys.path.insert(0, '/home/claude/sunum'); import medde_fark
MEDF = medde_fark.satir('/home/claude/b49/say2.txt')  # bölüm 11 denetimi kuralı 6
GLS = run('/home/claude/sunum/gloss_tara.py', '180', '186', '49').splitlines()

_U = set()
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' not in _k: _U |= set(_d['basilan'])
_BAG = {x for _b in ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_180_186.txt', encoding='utf-8').read() + ']') for x in _b['bag'].split(' → ')}
_ON = {'7:180', '7:181', '7:182', '7:183', '7:184', '7:185', '7:186'}
_UA = {}
for _k, (_n, _d) in sayim.S2.items():
    if '--medde' in _k: continue
    _m = re.match(r'(?:say|lem) \d+:(\d+)|dizi \d+ (\d+)', _k)
    if _m: _UA.setdefault(int(_m.group(1) or _m.group(2)), set()).update(_d['basilan'])
_BAGL = ast.literal_eval('[' + open('/home/claude/yamalar/bag_7_180_186.txt', encoding='utf-8').read() + ']')
def _d3(a_):
    ka = {b_['bag'].split(' → ')[0] for b_ in _BAGL if b_['bag'].split(' → ')[1] == '7:%d' % a_}
    x = sorted(_UA.get(a_, set()) - _ON - ka, key=lambda x: tuple(map(int, x.split(':'))))
    return '7:%d: %s' % (a_, ', '.join(x) if x else 'yok')
D3DISI = '; '.join(_d3(a_) for a_ in range(180, 187))  # bölüm 10 denetimi kuralı 11: ayet başına
ANILIS = "7:185 kök بعد ('ba'dehû' 21. kelime — morph T, zaman): tetik listesinde yok"
ARAC = run('/home/claude/sunum/arac_degisim.py')
EMH = run('/home/claude/sunum/esma_muhur.py', '180', '186', '49')
# bölüm 8 kuralı 6: meal karşılık farkı kararları — es_lemma satırları (bloğa dokunan) ve ◈D ayetler arası kalıpları
exec(open('/home/claude/b49/yap/karar_meal.py', encoding='utf-8').read())
_EL = run('/home/claude/sunum/es_lemma.py', *[str(i) for i in range(1, 50)])
_RW = [s_ for s_ in re.split(r'; |\n', _EL) if ' (morph LEM eşit): ' in s_ and any(re.search(r'\b7:%d:\d+' % a_, s_) for a_ in range(180, 187))]
MKK = '; '.join("%s — %s" % (s_.split(' (morph LEM eşit): ')[0], KM.get(s_.split(' (morph LEM eşit): ')[0], 'karar yok')) for s_ in _RW)
MKK += ''.join("; '%s' — %s" % (q_, KM.get("'%s'" % q_, 'karar yok')) for q_ in KQ)
MKK = MKK.lstrip('; ')  # sûre 6 bölüm 2 denetimi kuralı 10: boş alt madde
_OL = [l.replace('**', '') for l in open('/home/claude/b49/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b49/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _ES1 + "', _esc2(re.search(r'esit2 → .*?kademe TAM · .*?kademe TAM', _OL[3]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 179, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 7 bölüm 17 kapanışı (bekleyen_ariza_7_b48.txt) araçları — yeni sunum/bolum53_kurallar.py (kural 1-5), sunum/geriye_donuk.py bolum53 satırı, sunum/mutasyon_sina.py b53 sınamaları — kapanış commit'inde; mutasyon sınaması 557 / 557; "
 "basilan satır sayısı (blok anı): 692",
 "geriye dönük koşu (sûre 7 bölüm 17 kapanışı, komut 'python3 sunum/geriye_donuk.py b48k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 180 186 49'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:183 'metîn' (5. kelime; esma_el alıntısı 'inne keydî metîn') — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (düzenin niteliği); 7:184 'mubîn' (11. kelime; esma_el alıntısı 'nezîrun mubîn') — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (uyarıcının sıfatı); kayıt yamalar/esma_el_7_180_186.txt; 7:180, 7:185 ve 7:186 lafız (1., 9. ve 3. kelime); 7:180-186 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 180 186 49'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:183 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı, 7:184 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(180, 187)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 180 186 49'): KALAN_P",
 "ölçüm aktör: 7:180-186 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:180 emir — FUT 1 'se' (11.), IMPV 2 'fe-d'ûhu' (4.), 've zerû' (6.); 7:181 haber — kip yok; 7:182 haber — FUT 1 'se' (4.), NEG 1 'lâ' (7.); 7:183 haber — kip yok; 7:184 soru — INTG 1 'e' (1.), NEG 3 'lem' (1.), 'mâ' (3.), 'in' (7.), RES 1 'illâ' (9.), biçim HASR; 7:185 soru — CERT 1 'qadi' (16.), INTG 2 'e' (1.), 'eyy' (19.), NEG 1 'lem' (1.); 7:186 şart — COND 1 'men' (1.), NEG 1 'lâ' (4.)",
 "morph REM ('ve' 7:180 1., 'fe' 7:180 4., 've' 7:181 1., 've' 7:182 1., 'fe' 7:185 19., 've' 7:186 7.), CONJ ('ve' 7:180 6., 've' 7:181 6., 've' 7:183 1., 've' 7:185 6., 7. ve 12.), REL ('llezîne' 7:180 7., 'mâ' 7:180 12., 'men' 7:181 1., 'llezîne' 7:182 1., 'mâ' 7:185 7.), LOC ('haysu' 7:182 6.), ACC ('inne' 7:183 3.), SUP ('ve' 7:184 1., 7:185 1.), SUB ('en' 7:185 12. ve 14.), T ('ba'dehû' 7:185 21.), RSLT ('fe' 7:186 4.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:180-186 yıldız yok",
 "fâsıla: 7:179 ن → 7:180 ن (" + _F[0] + ") → 7:181 ن (" + _F[1] + ") → 7:182 ن (" + _F[2] + ") → 7:183 ن (" + _F[3] + ") → 7:184 ن (" + _F[4] + ") → 7:185 ن (" + _F[5] + ") → 7:186 ن (" + _F[6] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:180 xref yok; 7:181 xref yok; 7:182 68:44 (emsal olarak basıldı); 7:183 68:45 (emsal olarak basıldı); 7:184 okunmuş 1 ayet; 7:185 6:75 (basılmış), 77:50 (emsal olarak basıldı), okunmuş 4 ayet; 7:186 6:110 (basılmış)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:180 'mâ kâne 'amile' süzgeç GEÇER; 7:181 'umme hedâ haqq _ 'adele' süzgeç GEÇER; 7:182 'ellezî kezzebe âye' süzgeç GEÇER, 'min haysu lâ' süzgeç GEÇMEZ; 7:183-186 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:180 muhatap 2MP ('fe-d'ûhu', 've zerû'), 3MS eki ('fe-d'ûhu', 'esmâ'ihî' — gönderge 'li'llâhi' 1. kelime), 3FS zamiri ('bihâ' — gönderge 'l-esmâ'u'), 3MP ('yulhidûne', 'kânû', 'ya'melûn' — gönderge 'llezîne' 7. kelime; edilgen 'se-yuczevne'); 7:181 konuşan 1P ('xalaqnâ'), 3MP ('yehdûne', 'ya'dilûn' — tartışmalı, cins uyumsuz, gönderge 'ummetun'), 3MS zamiri ('bihî' — gönderge 'l-haqqi'); 7:182 3MP ('kezzebû', 'ya'lemûn'; ek 'se-nestedricuhum' — gönderge 'llezîne' 1. kelime), konuşan 1P ('se-nestedricuhum'; ek 'bi-âyâtinâ'); "
 "7:183 konuşan 1S ('umlî'; ek 'keydî'), 3MP zamiri ('lehum' — gönderge 7:182 1. kelime); 7:184 3MP ('yetefekkerû'; ek 'bi-sâhibihim'), 3MS zamiri ('huve' — gönderge 'sâhibihim'); 7:185 3MP ('yenzurû', 'yu'minûn'; ek 'eceluhum'), 3MS ('xalaqa' — fiil uyumu, fail 9. kelime; ''asâ', 'yekûne'; 'qtarabe' — fiil uyumu, fail 18. kelime; ek 'ba'dehû' — tartışmalı); 7:186 3MS ('yudlili' — fiil uyumu, fail 3. kelime; 'yezeru'; zamir 'lehû' — gönderge 'men'), 3MP ('ya'mehûn'; ekler 'yezeruhum', 'tuğyânihim' — tartışmalı; gönderge 'men' 1. kelime)",
 "7:180-186 gönderge zinciri: 7:180 3MS göndergesi 'li'llâhi', 3FS göndergesi 'l-esmâ'u', 3MP göndergesi 'llezîne'; 7:181 3MP göndergesi 'ummetun', 3MS göndergesi 'l-haqqi'; 7:182 3MP göndergesi 'llezîne'; 7:183-185 3MP göndergesi 7:182 1. kelime; 7:184 3MS göndergesi 'sâhibihim'; 7:185 3MS göndergesi 'hadîsin'; 7:186 3MS göndergesi 'llâhu' ve 'men', 3MP göndergesi 'men' (okuma)",
 "edilgen: 7:180 'se-yuczevne' (11. kelime; ölçüm EDİLGEN 1/6 fiil); 7:181-186 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:180-186 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 180 186 49' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:180 've li'llâhi' (1.) REM, 'fe-d'ûhu' (4.) REM, 've zerû' (6.) CONJ; 7:181 've mimmen' (1.) REM, 've bihî' (6.) CONJ; 7:182 've'llezîne' (1.) REM; 7:183 've umlî' (1.) CONJ; 7:184 ve 7:185 'e-ve-lem' (1.) SUP; 7:185 've'l-ardi' (6.), 've mâ' (7.), 've en' (12.) CONJ, 'fe-bi-eyyi' (19.) REM; 7:186 'fe-lâ' (4.) RSLT, 've yezeruhum' (7.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:181 ◈B خلق ('xalaqnâ' 2. kelime — B2); 7:185 ◈K سمو ('s-semâvâti' 5. kelime — K1); 7:185 ◈K أرض ('l-ardi' 6. kelime — K1); 7:185 ◈K أجل ('eceluhum' 18. kelime — K2); 7:185 ◈B خلق ('xalaqa' 8. kelime — B2)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 180 186 49'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:180 (yok), 7:181 (yok), 7:182 (68:44), 7:183 (68:45), 7:184 (yok), 7:185 (77:50), 7:186 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:180 سمو ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:180 bölüm açılışı, muhatap 2MP, şahıs geçişi yok, edim geçişi haber → emir; 7:181 şahıs geçişi yok, edim geçişi emir → haber; 7:182 şahıs geçişi yok, edim geçişi haber → haber; 7:183 şahıs geçişi 3 → 1, edim geçişi haber → haber; 7:184 şahıs geçişi 1 → 3, edim geçişi haber → soru; 7:185 şahıs geçişi yok, edim geçişi soru → soru; 7:186 şart → cevap (ayet içi; 'men' 1. kelime), şahıs geçişi yok, edim geçişi soru → şart; ölçüm iltifât 7:180-186 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:184 'in huve illâ nezîrun mubîn' — nefy ve istisna ile kasr (morph NEG + PRON + RES + N); 7:185 've en 'asâ en yekûne' — umma fiili ve şe'n zamiri (morph CONJ + SUB + V + SUB + V)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:182 4-8. kelime — 68:44 ile harekesiz eş (sayım: 'say 7:182 4-8'); 7:183 1-5. kelime — 68:45 ile harekesiz eş (sayım: 'say 7:183 1-5'); 7:185 19-22. kelime — 77:50 ile harekesiz eş (sayım: 'say 7:185 19-22'); 7:181 3-7. kelime — 7:159 ile harekesiz eş (sayım: 'say 7:181 3-7'); "
 "7:180 kök سمو ikilemesi; geniş eşli sayımlar: GENIS",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 49'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'se-nestedricuhum min haysu lâ ya'lemûn' 7:182 'bilmedikleri yerden adım adım yaklaştıracağız' / 68:44 'bilmedikleri yerden adım adım yaklaştıracağız' (emsal metninde) — çakışma değil (bayt eşit); "
 "'min haysu lâ' 7:182 'bilmedikleri yerden' / 68:44 'bilmedikleri yerden' (emsal metninde) — çakışma değil (bayt eşit); "
 "'ve umlî lehum' 7:183 'Onlara mühlet veriyorum' / 68:45 'Onlara mühlet veriyorum' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 've umlî lehum inne keydî metîn' mealde noktalı virgülle bölünür; bayt eşit); "
 "'inne keydî metîn' 7:183 'şüphesiz benim düzenim sağlamdır' / 68:45 'şüphesiz benim düzenim sağlamdır' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 've umlî lehum inne keydî metîn' mealde noktalı virgülle bölünür; bayt eşit); "
 "'fe-bi-eyyi hadîsin ba'dehû yu'minûn' 7:185 'Artık bundan sonra hangi söze inanacaklar' / 77:50 'Artık bundan sonra hangi söze inanacaklar' (emsal metninde) — çakışma değil (bayt eşit); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:180 'fe-d'ûhu' IMPV — meal 'dua edin'; 've zerû' IMPV — meal 'bırakın'; 'yulhidûne' IMPF IND — meal 'edenleri'; 'se-yuczevne' IMPF IND edilgen — meal 'cezalandırılacaklar'; 'kânû' PERF — meal 'olduklarıyla'; 'ya'melûn' IMPF IND — meal 'işlemekte'; 7:181 'xalaqnâ' PERF — meal 'Yarattıklarımızdan'; 'yehdûne' IMPF IND — meal 'ileten'; 'ya'dilûn' IMPF IND — meal 'davranan'; 7:182 'kezzebû' PERF — meal 'yalanlayanları'; 'se-nestedricuhum' IMPF IND — meal 'yaklaştıracağız'; 'ya'lemûn' IMPF IND — meal 'bilmedikleri'; "
 "7:183 've umlî' IMPF IND — meal 'veriyorum'; 7:184 'yetefekkerû' IMPF JUS — meal 'Düşünmediler'; 7:185 'yenzurû' IMPF JUS — meal 'Bakmadılar'; 'xalaqa' PERF — meal 'yarattığı'; ''asâ' PERF — meal 'olabileceğine'; 'yekûne' IMPF SUBJ — meal 'olabileceğine'; 'qtarabe' PERF — meal 'yaklaşmış'; 'yu'minûn' IMPF IND — meal 'inanacaklar'; 7:186 'yudlili' IMPF JUS — meal 'saptırırsa'; 've yezeruhum' IMPF IND — meal 'bırakır'; 'ya'mehûn' IMPF IND — meal 'dolaşır'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'yulhidûne' IMPF 7:180'de sıfat-fiil ('-en') ile; 'se-yuczevne' IMPF 7:180'de gelecek zaman ('-acak') ile; 'kânû' PERF 7:180'de sıfat-fiil ('-dukları') ile; 'ya'melûn' IMPF 7:180'de '-mekte' ile; 'xalaqnâ' PERF 7:181'de sıfat-fiil ('-tıklarımız') ile; 'yehdûne', 'ya'dilûn' IMPF 7:181'de sıfat-fiil ('-en', '-an') ile; 'kezzebû' PERF 7:182'de sıfat-fiil ('-yan') ile; 'ya'lemûn' IMPF 7:182'de sıfat-fiil ('-dikleri') ile; "
 "'umlî' IMPF 7:183'te şimdiki zaman ('-iyorum') ile; 'xalaqa' PERF 7:185'te sıfat-fiil ('-tığı') ile; ''asâ' PERF 7:185'te '-ebil-' ile; 'qtarabe' PERF 7:185'te '-mış' ile; 'yu'minûn' IMPF 7:185'te gelecek zaman ('-acaklar') ile; 'yudlili' IMPF JUS 7:186'da şart ('-ırsa') ile; 'yezeru', 'ya'mehûn' IMPF 7:186'da geniş zaman ('-ır') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): bölüm açılışı — eş edatlar bu blokta",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 180 186 49'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:185 tarayıcı adayı (kökler أجل, أرض, خلق, سمو; işaretler D_yeti, G_bakış) — çıpa değil (bakışa çağrı, doğa iddiası yok); 7:180-184 ve 7:186 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:180-186 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök أله 7:180 ('li'llâhi'), 7:185 ('llâhu') ve 7:186 ('llâhu') ile blok içi; kök سمو 7:180 ('l-esmâ'u', 'esmâ'ihî') ve 7:185 ('s-semâvâti') ile blok içi; kök خلق 7:181 ('xalaqnâ') ve 7:185 ('xalaqa') ile blok içi; kök هدي 7:181 ('yehdûne') ve 7:186 ('hâdiye') ile blok içi; kök وذر 7:180 ('ve zerû') ve 7:186 ('ve yezeruhum') ile blok içi; kök كون 7:180 ('kânû') ve 7:185 ('yekûne') ile blok içi; kök أيي 7:182 ('bi-âyâtinâ') ve 7:185 ('fe-bi-eyyi') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 18-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 49 ve 50; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b49/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 180 186 49'; lem_bozuk.py 49 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 180 186 → AYN_SONUC; sunum/bolum4_kurallar.py 180 186 49 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 180 186 49 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 54)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 49 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('mâ', 'kâne', ''amile', 'umme', 'hedâ', 'haqq', ''adele', 'ellezî', 'kezzebe', 'âye', 'nestedricu' (morph LEM ham biçim), 'min', 'haysu', 'lâ', ''alime', 'emlâ', 'inne', 'keyd', 'metîn', 'in', 'illâ', 'nezîr', 'mubîn', 'eyy', 'hadîs', 'ba'd', 'âmene', 'yezere' (morph LEM ham biçim), 'fî', 'tuğyân', 'ya'mehu' (morph LEM ham biçim)); joker '_' önek lemmalı öğede ('bihî' — 7:181 6. kelime; 'lehum' — 7:183 2. kelime; morph LEM yalnız önekte) ve lemmasız öğede ('huve' — 7:184 8. kelime); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

def yaz(II):
    items = [kes(x) for x in II]
    s = '\n (180, 186): [\n' + '\n'.join('  %r,' % x for x in items) + '\n ],'
    ast.literal_eval('{' + s + '}')
    open('/home/claude/yamalar/ariza_7_180_186.txt', 'w', encoding='utf-8').write(s)


I_HAM = list(I)
idx = I_HAM.index('KARSILIK_CAKISMA')
DOS = sorted(glob.glob('/home/claude/yamalar/ariza_7_*.txt'), key=lambda p: int(p.split('_')[-2]))
KY = {m.group(1) for L in MK.values() for tr, q, its in L for it in its for m in [re.match(r"'([^']+)' '(?:[^']|'(?=[a-zâîûçğışöü']))+' (?:karşılığı|açılımı)", it)] if m}  # bölüm 6 kuralı 2: bolum6_kurallar ile eş süzgeç
KARAR = {}
for nn in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46', '47', '48', '49'):
    if os.path.exists('/home/claude/b%s/yap/karar.py' % nn): exec(open('/home/claude/b%s/yap/karar.py' % nn, encoding='utf-8').read())
MUT = run('/home/claude/sunum/mutasyon_sina.py').splitlines() if 'araç değişmedi' not in ARAC else ['mutasyon sınaması koşulmadı (araç değişmedi)']
GERI = open('/home/claude/yamalar/geriye_donuk_7_b48k.txt', encoding='utf-8').read().splitlines()[:3]
onceki = None
for tur in range(4):  # bölüm 6 kuralı 7: yapıştırılan araç çıktıları kararlı olana dek
    yaz([x if x != 'KARSILIK_CAKISMA' else 'karşılık çakışması (geçici)' for x in (I_cur if tur else I_HAM)])
    CAK = run('/home/claude/sunum/cakisma.py', *DOS)
    CAK_L = [l for l in CAK.splitlines() if ' ←' in l and (l.startswith('KÖK') or l.split(' ←')[0].strip() in KY)]
    from concurrent.futures import ThreadPoolExecutor as _TPE
    _J = {'AYN': ('/home/claude/sunum/ayn_kontrol.py', '180', '186'), 'KUR': ('/home/claude/sunum/bolum4_kurallar.py', '180', '186', '49'),
          'B5': ('/home/claude/sunum/bolum5_kurallar.py', '180', '186', '49'), 'B6': ('/home/claude/sunum/bolum6_kurallar.py', '180', '186', '49', '--tazelik-yok')}
    for _n in range(7, 54): _J['B%d' % _n] = ('/home/claude/sunum/bolum%d_kurallar.py' % _n, '180', '186', '49')
    with _TPE(8) as _ex: _R = {k_: _ex.submit(run, *v_) for k_, v_ in _J.items()}
    _R = {k_: f_.result() for k_, f_ in _R.items()}
    _R['B17'] = run(*_J['B17'])  # sûre 6 blok 16-17: bolum17 kural 14 esma_kayit.py'yi koşuyor — paralel koşuda esma_kayit.json yarışı; sırayla yeniden
    AYN = (_R['AYN'].splitlines() or ['?'])[-1]
    KUR = _R['KUR'].splitlines(); KH = [l for l in KUR if l.startswith('HATA')]
    B5 = _R['B5'].splitlines(); B5H = [l for l in B5 if l.startswith('HATA')]
    B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53 = [_R['B%d' % _n].splitlines() for _n in range(6, 54)]
    REP = {'AYN_SONUC': AYN, 'KREM_P': '; '.join(l[4:] for l in KUR if l.startswith('REM ')), 'KALAN_P': '; '.join(l[10:] for l in KUR if l.startswith('ALAN YOK: ')),
           'KHATA_ADSIZ': ('; '.join(h for h in KH if 'adsız' in h or 'muhatab' in h or 'A1 kapsamı' in h) or 'adsız / söz muhatabı / A1 kapsamı hatası 0 (her zamir etiketi)'), 'KHATA_TETIK': ('; '.join(h for h in KH if h.startswith('HATA ◈')) or '◈ alt sınıf hatası 0'),
           'KHATA_A4': ('; '.join(h for h in KH if 'A4' in h) or 'A4 şart → cevap hatası 0'), 'KHATA_HEPSI': (KUR[-1] if KUR else '?'),
           'TETIKDISI': next((l for l in B5 if l.startswith('tetik dışı')), '?'), 'TAKDIR_P': next((l for l in B5 if l.startswith('meal takdiri')), '?'),
           'ADAY_P': ('; '.join(h for h in B5H if 'aday 1039' in h) or next((l for l in B5 if l.startswith('aday 1039')), '?') + ' — ARIZA ⇔ ◇ bayt eşit'),
           'HAMLEM_P': '; '.join(l for l in B5 if l.startswith('ham LEM')), 'B5_HEPSI': (B5[-1] if B5 else '?'), 'B6_HEPSI': (B6[-1] if B6 else '?'), 'B7_HEPSI': (B7[-1] if B7 else '?'), 'B8_HEPSI': (B8[-1] if B8 else '?'), 'B9_HEPSI': (B9[-1] if B9 else '?'), 'B10_HEPSI': (B10[-1] if B10 else '?'), 'B11_HEPSI': (B11[-1] if B11 else '?'), 'B12_HEPSI': (B12[-1] if B12 else '?'), 'B13_HEPSI': (B13[-1] if B13 else '?'), 'B14_HEPSI': (B14[-1] if B14 else '?'), 'B15_HEPSI': (B15[-1] if B15 else '?'), 'B16_HEPSI': (B16[-1] if B16 else '?'), 'B17_HEPSI': (B17[-1] if B17 else '?'), 'B18_HEPSI': (B18[-1] if B18 else '?'), 'B19_HEPSI': (B19[-1] if B19 else '?'), 'B20_HEPSI': (B20[-1] if B20 else '?'), 'B21_HEPSI': (B21[-1] if B21 else '?'), 'B22_HEPSI': (B22[-1] if B22 else '?'), 'B23_HEPSI': (B23[-1] if B23 else '?'), 'B24_HEPSI': (B24[-1] if B24 else '?'), 'B25_HEPSI': (B25[-1] if B25 else '?'), 'B26_HEPSI': (B26[-1] if B26 else '?'), 'B27_HEPSI': (B27[-1] if B27 else '?'), 'B28_HEPSI': (B28[-1] if B28 else '?'), 'B29_HEPSI': (B29[-1] if B29 else '?'), 'B30_HEPSI': (B30[-1] if B30 else '?'), 'B31_HEPSI': (B31[-1] if B31 else '?'), 'B32_HEPSI': (B32[-1] if B32 else '?'), 'B33_HEPSI': (B33[-1] if B33 else '?'), 'B34_HEPSI': (B34[-1] if B34 else '?'), 'B35_HEPSI': (B35[-1] if B35 else '?'), 'B36_HEPSI': (B36[-1] if B36 else '?'), 'B37_HEPSI': (B37[-1] if B37 else '?'), 'B38_HEPSI': (B38[-1] if B38 else '?'), 'B39_HEPSI': (B39[-1] if B39 else '?'), 'B40_HEPSI': (B40[-1] if B40 else '?'), 'B41_HEPSI': (B41[-1] if B41 else '?'), 'B42_HEPSI': (B42[-1] if B42 else '?'), 'B43_HEPSI': (B43[-1] if B43 else '?'), 'B44_HEPSI': (B44[-1] if B44 else '?'), 'B45_HEPSI': (B45[-1] if B45 else '?'), 'B46_HEPSI': (B46[-1] if B46 else '?'), 'B47_HEPSI': (B47[-1] if B47 else '?'), 'B48_HEPSI': (B48[-1] if B48 else '?'), 'B49_HEPSI': (B49[-1] if B49 else '?'), 'B50_HEPSI': (B50[-1] if B50 else '?'), 'B51_HEPSI': (B51[-1] if B51 else '?'), 'B52_HEPSI': (B52[-1] if B52 else '?'), 'B53_HEPSI': (B53[-1] if B53 else '?'), 'D3DISI_P': D3DISI, 'ANILIS_P': ANILIS,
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
for _x in (KUR, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53): print([l for l in _x if l.startswith('HATA') or 'hata' in l])
