# sûre 8 blok 18 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b18/say2.txt'
os.environ['OLC'] = '/home/claude/b18/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b18')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Sebat; şeytanın süslemesi; Firavun âilesinin âdeti' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[50] = ("muhatap 2MS (adsız; 'terâ' — 2. kelime); 'yeteveffe' 3MS (fiil uyumu; 4. kelime — fail 7. kelime); 'keferu' 3MP (adsız; gönderge 'llezîne' 5. kelime — 6. kelime); 'yadribûne' 3MP (adsız; gönderge 'l-melâ'iketu' 7. kelime — 8. kelime); muhatap 2MP (adsız; söz içi; 'zûqû' — 11. kelime); 'vucûhehum' 3MP eki (adsız; gönderge 'llezîne' 5. kelime; 'vucûhehum', 'edbârahum' — 9. ve 10. kelime)")
T[51] = ("'qaddemet' 3FS (fiil uyumu; 3. kelime — fail 4. kelime); 'leyse' 3MS (adsız; gönderge 'llâhe' 6. kelime — 7. kelime); muhatap 2MP eki (adsız; 'eydîkum' — 4. kelime)")
T[52] = ("'keferû' 3MP (adsız; gönderge 've'llezîne' 4. kelime — 7. kelime); 'fe-exazehumu' 3MS (fiil uyumu; 10. kelime — fail 11. kelime); 'qablihim' 3MP eki (adsız; gönderge 8:50 5. kelime — 6. kelime); 'fe-exazehumu' 3MP eki (adsız; gönderge 've'llezîne' 4. kelime; 'fe-exazehumu', 'bi-zunûbihim' — 10. ve 12. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 49
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

ES52 = "ölçüm '{{esmâ قَوِيّ 15\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton celâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); esma_el kaydı 'ilahi' — 'inna'llâhe qaviyyun şedîdu'l-'iqâb', kural ''inne/enne' haberi → ilahi' (Allah) (okuma)."
TR50 = "ve lev terâ iz yeteveffe'llezîne keferu'l-melâ'iketu yadribûne vucûhehum ve edbârahum ve zûqû 'azâbe'l-harîq"
TR51 = "zâlike bi-mâ qaddemet eydîkum ve enna'llâhe leyse bi-zallâmin li'l-'abîd"
TR52 = "ke-de'bi âli fir'avne ve'llezîne min qablihim keferû bi-âyâti'llâhi fe-exazehumu'llâhu bi-zunûbihim inna'llâhe qaviyyun şedîdu'l-'iqâb"
D = {}
D[50] = blok(50, TR50,
 "'ve' + 'lev' + IMPF 2MS I. bab + 'iz' + IMPF 3MS V. bab + 'ellezî' + PERF 3MP I. bab + 3MP + belirli çoğul 'melek' + IMPF 3MP I. bab + 3MP + çoğul 'vech' + 3MP + 've' + çoğul 'dubur' + 3MP + 've' + IMPV 2MP I. bab + 2MP + ''azâb' + belirli 'harîq'",
 "ölçüm edim emir, şart, kip COND 1 · IMPV 1; 2MP 2 · 2MS 1 · 3MP 6 · 3MS 1; bab I. bab ×4 · V. bab ×1",
 "Ölçüm COND 1: 've lev' (1. kelime); IMPV 1: 've zûqû' (11. kelime); 've lev' (1.) kelimesindeki 've' REM; 'iz' (3.) T; 'llezîne' (5.) REL; 've edbârahum' (10.) ve 've zûqû' (11.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=13 (n z=0,06); ölçüm '{{fâsıla " + _F[0] + " → ق, ق sınıfı}}' — satır aynen (8:49 م → 8:50 ق); ölçüm '{{harf 68 → harf3 65, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 3}}' — satır aynen.",
 "",
 cumle(say('say 8:50 1-13', TR50, True), say('say 8:50 1-10', "ve lev terâ iz yeteveffe'llezîne keferu'l-melâ'iketu yadribûne vucûhehum ve edbârahum", True), say('say 8:50 7-10', "l-melâ'iketu yadribûne vucûhehum ve edbârahum", True), say('dizi 8 50 7 10', "melek darabe vech dubur"))
 + ' ' + cumle(say('say 8:50 11-13', "ve zûqû 'azâbe'l-harîq", True), say('dizi 8 50 11 13', "zâqu 'azâb harîq"), say('say 8:50 12-13', "'azâbe'l-harîq", True)),
 "Ölçüm xref 3:181 (emsal olarak basıldı), 22:22 (emsal olarak basıldı), 47:27 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'vucûhehum' / 'edbârahum' — ayetler arası: yok",
 "'ve' + 'lev' + IMPF + 'iz' + IMPF + 'ellezî' + PERF + belirli + IMPF + izafet + 've' + izafet + 've' + IMPV + izafet",
 "emir, şart; COND ('ve lev' 1. kelime), IMPV ('ve zûqû' 11. kelime)", "3:181, 22:22, 47:27 eşi", "2MP 2 · 2MS 1 · 3MP 6 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "meleklerin inkâr edenlerin canlarını yüzlerine ve arkalarına vurarak alması; yakıcı azabı tatma sözü", "'ve zûqû 'azâbe'l-harîq' (söz biçimli içerik, 11. kelimeden)",
 "şart → cevap (ayet içi; COND 'lev' 1. kelime: 'terâ' — cevap hazfedilmiş); T 'iz' kapsam dışı (3. kelime — zaman zarfı, şart değil); muhatap 2MS (ayet içi, 'terâ' 2. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'zûqû' 11. kelime); şahıs geçişi yok (ayetler arası); edim geçişi şart → emir, şart (ayetler arası)")
D[51] = blok(51, TR51,
 "'zâ' + 'bi' + 'mâ' + PERF 3FS II. bab + çoğul 'yed' + 2MP + 've' + 'enne' + özel ad 'allâh' + PERF 3MS I. bab + 'bi' + nekre 'zallâm' + 'li' + belirli çoğul ''abd'",
 "ölçüm edim haber, kip yok; 2MP 1 · 3FS 1 · 3MS 1; bab I. bab ×1 · II. bab ×1",
 "'zâlike' (1.) DEM; 'bi-mâ' (2.) kelimesindeki 'bi' P ve 'mâ' REL; 've enna' (5.) kelimesindeki 've' CONJ ve 'enna' ACC; 'bi-zallâmin' (8.) kelimesindeki 'bi' P; 'li'l-'abîd' (9.) kelimesindeki 'li' P (okuma). ",
 "Allah lafzı 6. sırada (ölçüm allah z=1,69); Rab yok; esmâ yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,69); n=9 (n z=-0,36); ölçüm '{{fâsıla " + _F[1] + " → د, د sınıfı}}' — satır aynen (8:50 ق → 8:51 د); ölçüm '{{harf 37 → harf3 36, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "",
 cumle(say('say 8:51 1-9', TR51, True), say('say 8:51 1-4', "zâlike bi-mâ qaddemet eydîkum", True), say('say 8:51 1-6', "zâlike bi-mâ qaddemet eydîkum ve enna'llâhe", True), say('say 8:51 1-7', "zâlike bi-mâ qaddemet eydîkum ve enna'llâhe leyse", True), say('dizi 8 51 1 9', "zâ mâ qaddeme yed enne allâh leyse zallâm 'abd"))
 + ' ' + cumle(say('say 8:51 5-9', "ve enna'llâhe leyse bi-zallâmin li'l-'abîd", True), say('dizi 8 51 5 9', "enne allâh leyse zallâm 'abd")),
 "Ölçüm xref 3:182 (emsal olarak basıldı), 22:10 (emsal olarak basıldı); esit2 3:182 (oran 0,9859, kademe YAKIN), 22:10 (oran 0,9412, kademe BENZER).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'zâ' + 'bi' + 'mâ' + PERF + izafet + 've' + 'enne' + lafız + PERF + 'bi' + nekre + 'li' + belirli",
 "haber; kip yok", "3:182, 22:10 eşi", "2MP 1 · 3FS 1 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "azabın ellerin önceden gönderdiği yüzünden oluşu; Allah'ın kullara zulmedici olmayışı", "—",
 "muhatap 2MP (ayet içi, 'eydîkum' 4. kelime); muhatap geçişi 2MS, 2MP → 2MP (ayetler arası); şahıs geçişi yok (ayetler arası); edim geçişi emir, şart → haber (ayetler arası)", b="B3 'eydîkum' (4. kelime).")
D[52] = blok(52, TR52,
 "'ke' + 'de'b' + 'âl' + özel ad 'fir'avn' + 've' + 'ellezî' + 'min' + 'qabl' + 3MP + PERF 3MP I. bab + 3MP + 'bi' + çoğul 'âye' + özel ad 'allâh' + 'fe' + PERF 3MS I. bab + 3MP + özel ad 'allâh' + 'bi' + çoğul 'zenb' + 3MP + 'inne' + özel ad 'allâh' + nekre 'qavî' + 'şedîd' + belirli ''iqâb'",
 "ölçüm edim haber, kip yok; 3MP 5 · 3MS 1; bab I. bab ×2",
 "'ke-de'bi' (1.) kelimesindeki 'ke' P; 've'llezîne' (4.) kelimesindeki 've' CONJ ve 'llezîne' REL; 'min' (5.) P; 'bi-âyâti' (8.) kelimesindeki 'bi' P; 'fe-exazehumu' (10.) kelimesindeki 'fe' CAUS; 'bi-zunûbihim' (12.) kelimesindeki 'bi' P; 'inna' (13.) ACC (okuma). ",
 "Allah lafzı 9., 11. ve 14. sırada (ölçüm allah z=3,00); Rab yok; " + ES52 + " Ölçüm '{{aktör: adlı فِرْعَوْن 3\\. sırada \\(kisi, rol mecrur\\)}}' — satır aynen. Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak allah, z=3,00); n=17 (n z=0,49); ölçüm '{{fâsıla " + _F[2] + " → ب, ب sınıfı}}' — satır aynen (8:51 د → 8:52 ب); ölçüm '{{harf 80 → harf3 75, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 3}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×3 ('llâhi' 9. / 'llâhu' 11. / 'llâhe' 14. kelime) (okuma). ",
 cumle(say('say 8:52 1-17', TR52, True), say('say 8:52 1-6', "ke-de'bi âli fir'avne ve'llezîne min qablihim", True), say('dizi 8 52 1 6', "de'b âl fir'avn ellezî min qabl"), say('say 8:52 2-3 --on', "âli fir'avne", True) + " (--medde 20 ayet: 'âli' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 8:52 7-9', "keferû bi-âyâti'llâhi", True))
 + ' ' + cumle(say('say 8:52 10-12', "fe-exazehumu'llâhu bi-zunûbihim", True), say('dizi 8 52 10 12', "exaze allâh zenb"), say('say 8:52 15-17', "qaviyyun şedîdu'l-'iqâb", True), say('say 8:52 13-17', "inna'llâhe qaviyyun şedîdu'l-'iqâb", True), say('dizi 8 52 15 17', "qavî şedîd 'iqâb")),
 "Ölçüm xref 3:11 (emsal olarak basıldı), 40:21 (emsal olarak basıldı), 40:22 (emsal olarak basıldı), henüz okunmamış 1 ayet (sûre içi 1); esit2 3:11 (oran 0,8936, kademe BENZER).", "Ölçüm nakarat3 kalıbı: 'de'b âl fir'avn ellezî min qabl' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ke' + izafet + özel ad + 've' + 'ellezî' + 'min' + izafet + PERF + 'bi' + izafet + 'fe' + PERF + lafız + 'bi' + izafet + 'inne' + lafız + nekre + izafet",
 "haber; kip yok", "3:11, 40:21, 40:22 eşi; أله ×3", "3MP 5 · 3MS 1, sahset ['3'], iltifât 0",
 "aktör adlı 'fir'avne' (3. kelime; ölçüm rol mecrur)", "Firavun ailesinin ve öncekilerin gidişi gibi Allah'ın âyetlerini inkâr; Allah'ın onları günahları yüzünden yakalaması; Allah'ın güçlü ve cezasının çetin oluşu", "—",
 "cevap başı 'fe' (ayet içi; sebep — 'keferû' 7. kelime / 'fe-exazehumu' (10. kelime)); muhatap geçişi 2MP → yok (ayetler arası); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
out = ['# ── blok 8:50-52 (2026-12-03) ──', 'MEAL18 = {']
for n in range(50, 53):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M18 = {']
for n in range(50, 53):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL18); M.update(M18)']
open('/home/claude/yamalar/metin_8_50_52.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
