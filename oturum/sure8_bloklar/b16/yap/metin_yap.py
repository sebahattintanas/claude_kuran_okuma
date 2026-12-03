# sûre 8 blok 16 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b16/say2.txt'
os.environ['OLC'] = '/home/claude/b16/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b16')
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
T[45] = ("muhatap 2MP (adsız; 'laqîtum', 'sbutû', 'zkuru', 'tuflihûn' — 5., 7., 8. ve 12. kelime); 'âmenû' 3MP (adsız; gönderge 'llezîne' 2. kelime — 3. kelime); muhatap 2MP eki (adsız; 'le'allekum' — 11. kelime)")
T[46] = ("muhatap 2MP (adsız; 'atî'u', 'tenâza'û', 'tefşelû', 'sbirû' — 1., 5., 6. ve 9. kelime); 'tezhebe' 3FS (fiil uyumu; 7. kelime — fail 8. kelime); 'rasûlehû' 3MS eki (adsız; gönderge 'llâhe' 2. kelime — 3. kelime); muhatap 2MP eki (adsız; 'rîhukum' — 8. kelime)")
T[47] = ("muhatap 2MP (adsız; 'tekûnû' — 2. kelime); 'xaracû' 3MP (adsız; gönderge 'llezîne' 3. kelime — 4. kelime); 've yesuddûne' 3MP (adsız; gönderge 'llezîne' 3. kelime — 10. kelime); 'ya'melûne' 3MP (adsız; gönderge 'llezîne' 3. kelime — 16. kelime); 'diyârihim' 3MP eki (adsız; gönderge 'llezîne' 3. kelime — 6. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 44
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

ES47 = "ölçüm '{{esmâ مُحِيط 17\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); esma_el kaydı 'ilahi' — 've'llâhu bi-mâ ya'melûne muhît', kural ''ve'llâhu X' kuralı → ilahi' (Allah) (okuma)."
TR45 = "yâ eyyuhe'llezîne âmenû izâ laqîtum fi'eten fe'sbutû ve'zkuru'llâhe kesîran le'allekum tuflihûn"
TR46 = "ve atî'u'llâhe ve rasûlehû ve lâ tenâza'û fe-tefşelû ve tezhebe rîhukum ve'sbirû inna'llâhe ma'a's-sâbirîn"
TR47 = "ve lâ tekûnû ke'llezîne xaracû min diyârihim bataran ve ri'â'e'n-nâsi ve yesuddûne 'an sebîli'llâhi ve'llâhu bi-mâ ya'melûne muhît"
D = {}
D[45] = blok(45, TR45,
 "'yâ' + 'eyy' + 'ellezî' + PERF 3MP IV. bab + 3MP + 'izâ' + PERF 2MP I. bab + 2MP + nekre 'fi'e' + 'fe' + IMPV 2MP I. bab + 2MP + 've' + IMPV 2MP I. bab + 2MP + özel ad 'allâh' + nekre 'kesîr' + 'le'alle' + 2MP + IMPF 2MP IV. bab + 2MP",
 "ölçüm edim emir, nida, kip IMPV 2 · VOC 1; 2MP 9 · 3MP 2; bab I. bab ×3 · IV. bab ×2",
 "Ölçüm IMPV 2: 'fe'sbutû' (7. kelime), 've'zkuru' (8. kelime); VOC 1: 'yâ eyyuhe' (1. kelime); ölçüm biçim DIKKAT; 'llezîne' (2.) REL; 'izâ' (4.) T; 'fe'sbutû' (7.) kelimesindeki 'fe' RSLT; 've'zkuru' (8.) kelimesindeki 've' CONJ; 'le'allekum' (11.) kelimesindeki 'le'alle' ACC (okuma). ",
 "Allah lafzı 9. sırada (ölçüm allah z=1,14); Rab yok; esmâ yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=12 (n z=-0,04); ölçüm '{{biçim DIKKAT}}' — satır aynen; ölçüm '{{sayı işareti كَثِير}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:44 ر → 8:45 ن); ölçüm '{{harf 66 → harf3 61, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 8:45 1-12', TR45, True), say('say 8:45 1-3', "yâ eyyuhe'llezîne âmenû", True), say('dizi 8 45 1 3', "eyy ellezî âmene"), say('say 8:45 1-5', "yâ eyyuhe'llezîne âmenû izâ laqîtum", True), say('dizi 8 45 1 5', "eyy ellezî âmene izâ laqu"))
 + ' ' + cumle(say('say 8:45 4-6', "izâ laqîtum fi'eten", True), say('say 8:45 7-12', "fe'sbutû ve'zkuru'llâhe kesîran le'allekum tuflihûn", True), say('say 8:45 8-12', "ve'zkuru'llâhe kesîran le'allekum tuflihûn", True), say('dizi 8 45 8 12', "zekera allâh kesîr le'alle eflaha")),
 "Ölçüm xref 62:10 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıpları: 'eyy _ âmene _ laqu' süzgeç GEÇER, 'eyy _ âmene' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'yâ' + 'eyy' + 'ellezî' + PERF + 'izâ' + PERF + nekre + 'fe' + IMPV + 've' + IMPV + lafız + nekre + 'le'alle' + IMPF",
 "emir, nida; IMPV ('fe'sbutû' 7. kelime, 've'zkuru' 8. kelime), VOC ('yâ eyyuhe' 1. kelime)", "62:10 eşi", "2MP 9 · 3MP 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "iman edenlere toplulukla karşılaşınca sebat ve Allah'ı çok anma emri; kurtuluş umudu", "—",
 "nidâ (1. kelime); şart → cevap (ayet içi; T 'izâ' 4. kelime: 'laqîtum' / 'fe'sbutû' (7. kelime)); muhatap 2MP (ayet içi, 'laqîtum' 5. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → emir, nida (ayetler arası); bölüm açılışı")
D[46] = blok(46, TR46,
 "'ve' + IMPV 2MP IV. bab + 2MP + özel ad 'allâh' + 've' + 'rasûl' + 3MS + 've' + 'lâ' + IMPF 2MP VI. bab + 2MP + 'fe' + IMPF 2MP I. bab + 2MP + 've' + IMPF 3FS I. bab + 'rîh' + 2MP + 've' + IMPV 2MP I. bab + 2MP + 'inne' + özel ad 'allâh' + 'ma'a' + belirli çoğul etken ortaç 'sâbir'",
 "ölçüm edim emir, yasak, kip IMPV 2 · PRO 1; 2MP 9 · 3FS 1 · 3MS 1; bab I. bab ×3 · IV. bab ×1 · VI. bab ×1",
 "Ölçüm IMPV 2: 've atî'u' (1. kelime), 've'sbirû' (9. kelime); PRO 1: 've lâ' (4. kelime); ölçüm biçim NEHY; 've atî'u' (1.), 've rasûlehû' (3.), 've lâ' (4.), 've tezhebe' (7.) ve 've'sbirû' (9.) kelimelerindeki 've' CONJ; 'fe-tefşelû' (6.) kelimesindeki 'fe' CAUS; 'inna' (10.) ACC; 'ma'a' (12.) LOC (okuma). ",
 "Allah lafzı 2. ve 11. sırada (ölçüm allah z=2,55); Rab yok; esmâ yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Aktör yok (ölçüm). Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak allah, z=2,55); n=13 (n z=0,06); ölçüm '{{biçim NEHY}}' — satır aynen; ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:45 ن → 8:46 ن); ölçüm '{{harf 72 → harf3 65, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhe' 2. / 'llâhe' 11. kelime); صبر ×2 ('sbirû' 9. / 's-sâbirîn' 13. kelime) (okuma). ",
 cumle(say('say 8:46 1-13', TR46, True), say('say 8:46 1-3', "ve atî'u'llâhe ve rasûlehû", True), say('dizi 8 46 1 3', "etâ'a allâh rasûl"), say('say 8:46 1-4', "ve atî'u'llâhe ve rasûlehû ve lâ", True), say('dizi 8 46 1 4', "etâ'a allâh rasûl lâ"))
 + ' ' + cumle(say('say 8:46 4-8', "ve lâ tenâza'û fe-tefşelû ve tezhebe rîhukum", True), say('say 8:46 10-13', "inna'llâhe ma'a's-sâbirîn", True), say('dizi 8 46 10 13', "inne allâh ma'a sâbir"), say('say 8:46 10-11', "inna'llâhe", True), say('dizi 8 46 10 11', "inne allâh"), say('say 8:46 10-12', "inna'llâhe ma'a", True), say('dizi 8 46 10 12', "inne allâh ma'a"), say('say 8:46 11-13', "llâhe ma'a's-sâbirîn", True), say('dizi 8 46 11 13', "allâh ma'a sâbir")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıpları: 'etâ'a allâh rasûl _' süzgeç GEÇER, 'etâ'a allâh rasûl' süzgeç GEÇER, '_ allâh ma'a' süzgeç GEÇMEZ, 'allâh ma'a sâbir' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + lafız + 've' + izafet + 've' + 'lâ' + IMPF + 'fe' + IMPF + 've' + IMPF + izafet + 've' + IMPV + 'inne' + lafız + 'ma'a' + belirli",
 "emir, yasak; IMPV ('ve atî'u' 1. kelime, 've'sbirû' 9. kelime), PRO ('ve lâ' 4. kelime)", "3:120 eşi; أله ×2, صبر ×2", "2MP 9 · 3FS 1 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'a ve elçisine itaat emri; çekişme yasağı, yılgınlık ve gücün gitmesi; sabır emri; Allah'ın sabredenlerle beraberliği", "—",
 "muhatap 2MP (ayet içi, 'atî'u' 1. kelime); şart → cevap (ayet içi; nehy cevabı, PRO 'lâ' 4. kelime: 'tenâza'û' / 'fe-tefşelû' (6. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi emir, nida → emir, yasak (ayetler arası)", k="K1 'rîhukum' (8. kelime).")
D[47] = blok(47, TR47,
 "'ve' + 'lâ' + IMPF 2MP I. bab + 2MP + 'ke' + 'ellezî' + PERF 3MP I. bab + 3MP + 'min' + çoğul 'dâr' + 3MP + nekre 'batar' + 've' + masdar 'ri'â'' + belirli çoğul 'nâs' + 've' + IMPF 3MP I. bab + 3MP + ''an' + 'sebîl' + özel ad 'allâh' + 've' + özel ad 'allâh' + 'bi' + 'mâ' + IMPF 3MP I. bab + 3MP + nekre etken ortaç 'muhît'",
 "ölçüm edim yasak, kip PRO 1; 2MP 2 · 3MP 7; bab I. bab ×4",
 "Ölçüm PRO 1: 've lâ' (1. kelime); ölçüm biçim NEHY; 've lâ' (1.) kelimesindeki 've' CONJ; 'ke'llezîne' (3.) kelimesindeki 'ke' P ve 'llezîne' REL; 'min' (5.) P; 've ri'â'e' (8.) kelimesindeki 've' CONJ; 've yesuddûne' (10.) kelimesindeki 've' CIRC; ''an' (11.) P; 've'llâhu' (14.) kelimesindeki 've' REM; 'bi-mâ' (15.) kelimesindeki 'bi' P ve 'mâ' REL (okuma). ",
 "Allah lafzı 13. ve 14. sırada (ölçüm allah z=1,82); Rab yok; " + ES47 + " Aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,82); n=17 (n z=0,49); ölçüm '{{biçim NEHY}}' — satır aynen; ölçüm '{{fâsıla " + _F[2] + " → ط, ط sınıfı}}' — satır aynen (8:46 ن → 8:47 ط); ölçüm '{{harf 80 → harf3 75, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 4}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhi' 13. / 've'llâhu' 14. kelime) (okuma). ",
 cumle(say('say 8:47 1-17', TR47, True), say('say 8:47 1-13', "ve lâ tekûnû ke'llezîne xaracû min diyârihim bataran ve ri'â'e'n-nâsi ve yesuddûne 'an sebîli'llâhi", True), say('say 8:47 1-3', "ve lâ tekûnû ke'llezîne", True), say('dizi 8 47 1 3', "lâ kâne ellezî"), say('say 8:47 10-13', "ve yesuddûne 'an sebîli'llâhi", True), say('dizi 8 47 10 13', "sadde 'an sebîl allâh"), say('dizi 8 47 11 13', "'an sebîl allâh"), say('say 8:47 12-13', "sebîli'llâhi", True), say('dizi 8 47 12 13', "sebîl allâh"), say('say 8:47 12-14', "sebîli'llâhi ve'llâhu", True), say('dizi 8 47 12 14', "sebîl allâh allâh"))
 + ' ' + cumle(say('say 8:47 14-17', "ve'llâhu bi-mâ ya'melûne muhît", True), say('say 8:47 15-17', "bi-mâ ya'melûne muhît", True), say('dizi 8 47 14 17', "allâh mâ 'amile muhît"), say('dizi 8 47 15 17', "mâ 'amile muhît"), say('say 8:47 14-16', "ve'llâhu bi-mâ ya'melûne", True), say('dizi 8 47 14 16', "allâh mâ 'amile")),
 "Ölçüm xref 3:120 (emsal olarak basıldı), 57:10 (emsal olarak basıldı), okunmuş 2 ayet.", "Ölçüm nakarat3 kalıpları: 'sadde 'an sebîl allâh' süzgeç GEÇER, 'allâh _ 'amile' süzgeç GEÇER, '_ kâne _' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lâ' + IMPF + 'ke' + 'ellezî' + PERF + 'min' + izafet + nekre + 've' + 'ri'â'' + belirli + 've' + IMPF + ''an' + 'sebîl' + lafız + 've' + lafız + 'bi' + 'mâ' + IMPF + nekre",
 "yasak; PRO ('ve lâ' 1. kelime)", "3:120, 57:10 eşi; أله ×2", "2MP 2 · 3MP 7, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "yurtlarından şımarıklıkla ve gösteriş için çıkıp Allah yolundan alıkoyanlara benzeme yasağı; Allah'ın yaptıklarını kuşatması", "—",
 "muhatap 2MP (ayet içi, 'tekûnû' 2. kelime); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, yasak → yasak (ayetler arası)", b="B1 'n-nâsi' (9. kelime).")
out = ['# ── blok 8:45-47 (2026-12-03) ──', 'MEAL16 = {']
for n in range(45, 48):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M16 = {']
for n in range(45, 48):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL16); M.update(M16)']
open('/home/claude/yamalar/metin_8_45_47.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
