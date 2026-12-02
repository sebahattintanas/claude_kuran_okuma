# sûre 8 blok 4 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b04/say2.txt'
os.environ['OLC'] = '/home/claude/b04/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b04')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Bedir'e çıkış; meleklerle yardım' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[12] = ("'yûhî' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); muhatap 2MS eki (adsız; 'rabbuke' — 3. kelime); konuşan 1S eki (adsız; söz içi; 'ennî' — 6. kelime); konuşan 1S (adsız; söz içi; 'se-ulqî' — 11. kelime); muhatap 2MP eki (adsız; söz içi; 'ma'akum' — 7. kelime); muhatap 2MP (adsız; söz içi; 'fe-sebbitu', 'fe'dribû', 've'dribû' — 8., 17. ve 20. kelime); 'âmenû' 3MP (adsız; söz içi; gönderge 'llezîne' 9. kelime — 10. kelime); 'keferu' 3MP (adsız; söz içi; gönderge 'llezîne' 14. kelime — 15. kelime); 'minhum' 3MP eki (adsız; söz içi; gönderge 'llezîne' 14. kelime — 21. kelime)")
T[13] = ("'bi-ennehum' 3MP eki (adsız; gönderge 8:12 14. kelime — 2. kelime); 'şâqqu'llâhe' 3MP (adsız; gönderge 8:12 14. kelime — 3. kelime); 've rasûlehû' 3MS eki (adsız; gönderge 'llâhe' 4. kelime — 5. kelime); 'yuşâqiqi'llâhe' 3MS (adsız; gönderge 'men' 6. kelime — 7. kelime); 've rasûlehû' 3MS eki (adsız; gönderge 'llâhe' 8. kelime — 9. kelime)")
T[14] = ("muhatap 2MP (adsız; 'fe-zûqûhu' — 2. kelime); 'fe-zûqûhu' 3MS eki (adsız; gönderge 'zâlikum' 1. kelime — 2. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 11
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[12] = blok(12, "iz yûhî rabbuke ile'l-melâ'ikati ennî ma'akum fe-sebbitu'llezîne âmenû se-ulqî fî qulûbi'llezîne keferu'r-ru'be fe'dribû fevqa'l-a'nâqi ve'dribû minhum kulle benân",
 "'iz' + IMPF 3MS IV. bab + 'rabb' + 2MS + 'ilâ' + belirli çoğul 'melek' + 'enne' + 1S + 'ma'a' + 2MP + 'fe' + IMPV 2MP II. bab + 2MP + 'ellezî' + PERF 3MP IV. bab + 3MP + 'se' + IMPF 1S IV. bab + 'fî' + çoğul 'qalb' + 'ellezî' + PERF 3MP I. bab + 3MP + belirli 'ru'b' + 'fe' + IMPV 2MP I. bab + 2MP + 'fevq' + belirli çoğul ''unuq' + 've' + IMPV 2MP I. bab + 2MP + 'min' + 3MP + 'kull' + nekre 'benân'",
 "ölçüm edim emir, kip FUT 1 · IMPV 3; 1S 2 · 2MP 7 · 2MS 1 · 3MP 5 · 3MS 1; bab I. bab ×3 · II. bab ×1 · IV. bab ×3",
 "Ölçüm FUT 1: 'se-ulqî' (11. kelime); IMPV 3: 'fe-sebbitu' (8. kelime), 'fe'dribû' (17. kelime), 've'dribû' (20. kelime); 'iz' (1.) T; 'ennî' (6.) ACC; 'fe-sebbitu' (8.) ve 'fe'dribû' (17.) kelimelerindeki 'fe' REM; 've'dribû' (20.) kelimesindeki 've' CONJ; 'llezîne' (9., 14.) REL (okuma). ",
 "Lafız yok; Rab 3. sırada (ölçüm rab z=0,60); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=23 (n z=1,12); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:11 م → 8:12 ن); ölçüm '{{simetri \\[3, 4, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 110 → harf3 103, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ضرب ×2 ('fe'dribû' 17. / 've'dribû' 20. kelime) (okuma). ",
 cumle(say('say 8:12 1-23', "iz yûhî rabbuke ile'l-melâ'ikati ennî ma'akum fe-sebbitu'llezîne âmenû se-ulqî fî qulûbi'llezîne keferu'r-ru'be fe'dribû fevqa'l-a'nâqi ve'dribû minhum kulle benân", True), say('say 8:12 1-5', "iz yûhî rabbuke ile'l-melâ'ikati", True), say('say 8:12 6-7', "ennî ma'akum", True), say('say 8:12 8-10', "fe-sebbitu'llezîne âmenû", True))
 + ' ' + cumle(say('say 8:12 11-16', "se-ulqî fî qulûbi'llezîne keferu'r-ru'be", True), say('say 8:12 12-16', "fî qulûbi'llezîne keferu'r-ru'be", True), say('dizi 8 12 11 16', "elqâ fî qalb ellezî kefera ru'b"), say('say 8:12 17-19', "fe'dribû fevqa'l-a'nâqi", True), say('say 8:12 20-23', "ve'dribû minhum kulle benân", True)),
 "Ölçüm xref 3:151 (basılmış).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'âmenû' / 'keferu' — ayetler arası: yok",
 "'iz' + IMPF + izafet + 'ilâ' + belirli + 'enne' + 'ma'a' + 'fe' + IMPV + 'ellezî' + PERF + 'se' + IMPF + 'fî' + 'qalb' + 'ellezî' + PERF + belirli + 'fe' + IMPV + 'fevq' + belirli + 've' + IMPV + 'min' + 'kull' + nekre", "emir; FUT ('se-ulqî' 11. kelime), IMPV ('fe-sebbitu' 8., 'fe'dribû' 17., 've'dribû' 20. kelime)", "ضرب ×2", "1S 2 · 2MP 7 · 2MS 1 · 3MP 5 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Rabbin meleklerle birlikte oluşunu vahyetmesi; iman edenlerin sağlamlaştırılması, inkâr edenlerin kalplerine korku salınması ve vurma buyruğu", "'ennî ma'akum fe-sebbitu'llezîne âmenû se-ulqî fî qulûbi'llezîne keferu'r-ru'be fe'dribû fevqa'l-a'nâqi ve'dribû minhum kulle benân' (söz biçimli içerik, 6. kelimeden)",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); muhatap 2MS (ayet içi, 'rabbuke' 3. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'ma'akum' 7. kelime); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → emir (ayetler arası)", b="B3 'qulûbi' (13. kelime), 'l-a'nâqi' (19. kelime).")
D[13] = blok(13, "zâlike bi-ennehum şâqqu'llâhe ve rasûlehû ve men yuşâqiqi'llâhe ve rasûlehû fe-inna'llâhe şedîdu'l-'iqâb",
 "'zâ' + 'bi' + 'enne' + 3MP + PERF 3MP III. bab + 3MP + özel ad 'allâh' + 've' + 'rasûl' + 3MS + 've' + 'men' + IMPF 3MS III. bab + özel ad 'allâh' + 've' + 'rasûl' + 3MS + 'fe' + 'inne' + özel ad 'allâh' + 'şedîd' + belirli ''iqâb'",
 "ölçüm edim şart, kip COND 1; 3MP 3 · 3MS 3; bab III. bab ×2",
 "Ölçüm COND 1: 've men' (6. kelime); 'zâlike' (1.) DEM, DIST ve ADDR; 'bi-ennehum' (2.) kelimesindeki 'enne' ACC; 've rasûlehû' (5.) ve 've rasûlehû' (9.) kelimelerindeki 've' CONJ; 've men' (6.) kelimesindeki 've' REM; 'fe-inna'llâhe' (10.) kelimesindeki 'fe' RSLT ve 'inne' ACC (okuma). ",
 "Allah lafzı 4., 8. ve 11. sırada (ölçüm allah z=4,09); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak allah, z=4,09); n=13 (n z=0,06); ölçüm '{{fâsıla " + _F[1] + " → ب, ب sınıfı}}' — satır aynen (8:12 ن → 8:13 ب); ölçüm '{{simetri \\[4, 4, 8, 1\\]}}' — satır aynen; ölçüm '{{harf 62 → harf3 58, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 5}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×3 ('llâhe' 4. / 'llâhe' 8. / 'llâhe' 11. kelime); رسل ×2 ('rasûlehû' 5. / 'rasûlehû' 9. kelime); شقق ×2 ('şâqqu' 3. / 'yuşâqiqi' 7. kelime) (okuma). ",
 cumle(say('say 8:13 1-13', "zâlike bi-ennehum şâqqu'llâhe ve rasûlehû ve men yuşâqiqi'llâhe ve rasûlehû fe-inna'llâhe şedîdu'l-'iqâb", True), say('say 8:13 1-5', "zâlike bi-ennehum şâqqu'llâhe ve rasûlehû", True), say('say 8:13 1-6', "zâlike bi-ennehum şâqqu'llâhe ve rasûlehû ve men", True), say('dizi 8 13 1 5', "zâ enne şâqqu allâh rasûl"), say('dizi 8 13 1 8', "zâ enne şâqqu allâh rasûl men şâqqu allâh"))
 + ' ' + cumle(say('say 8:13 6-9', "ve men yuşâqiqi'llâhe ve rasûlehû", True), say('say 8:13 10-13', "fe-inna'llâhe şedîdu'l-'iqâb", True), say('say 8:13 11-13', "llâhe şedîdu'l-'iqâb", True), say('dizi 8 13 11 13', "allâh şedîd 'iqâb"), say('dizi 8 13 10 13', "inne allâh şedîd 'iqâb")),
 "Ölçüm xref 58:13 (basılmış), 59:4 (emsal olarak basıldı), okunmuş 3 ayet; esit2 59:4 (oran 0,9434, kademe BENZER).", "Ölçüm nakarat3 kalıbı: 'allâh şedîd 'iqâb' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'zâ' + 'bi' + 'enne' + PERF + lafız + 've' + izafet + 've' + 'men' + IMPF + lafız + 've' + izafet + 'fe' + 'inne' + lafız + 'şedîd' + belirli", "şart; COND ('ve men' 6. kelime)", "59:4 eşi; أله ×3, رسل ×2, شقق ×2", "3MP 3 · 3MS 3, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "cezanın sebebi: Allah'a ve elçisine karşı gelme; karşı gelenler için Allah'ın cezasının çetinliği", "—",
 "şart → cevap (ayet içi; COND 'men' 6. kelime: 'yuşâqiqi' / 'fe-inna'llâhe' (10. kelime)); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir → şart (ayetler arası)")
D[14] = blok(14, "zâlikum fe-zûqûhu ve enne li'l-kâfirîne 'azâbe'n-nâr",
 "'zâ' + 'fe' + IMPV 2MP I. bab + 2MP + 3MS + 've' + 'enne' + 'li' + belirli çoğul etken ortaç 'kâfir' + ''azâb' + belirli 'nâr'",
 "ölçüm edim emir, kip IMPV 1; 2MP 2 · 3MS 1; bab I. bab ×1",
 "Ölçüm IMPV 1: 'fe-zûqûhu' (2. kelime); 'zâlikum' (1.) DEM, DIST ve ADDR; 'fe-zûqûhu' (2.) kelimesindeki 'fe' SUP; 've enne' (3.) kelimesindeki 've' CONJ ve 'enne' ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=6 (n z=-0,68); ölçüm '{{fâsıla " + _F[2] + " → ر, R sınıfı}}' — satır aynen (8:13 ب → 8:14 ر); ölçüm '{{harf 29 → harf3 29, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:14 1-6', "zâlikum fe-zûqûhu ve enne li'l-kâfirîne 'azâbe'n-nâr", True), say('say 8:14 1-2', "zâlikum fe-zûqûhu", True), say('say 8:14 3-6', "ve enne li'l-kâfirîne 'azâbe'n-nâr", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'zâ' + 'fe' + IMPV + 've' + 'enne' + 'li' + belirli + ''azâb' + belirli", "emir; IMPV ('fe-zûqûhu' 2. kelime)", "—", "2MP 2 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "cezanın tattırılması; kâfirler için ateş azabı", "—",
 "muhatap 2MP (ayet içi, 'fe-zûqûhu' 2. kelime); toplam farkı (kelime başına 2. şahıs 1 · 3. şahıs 1; ölçüm 2MP 2 · 3MS 1, baskın 2); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi şart → emir (ayetler arası); bölüm kapanışı")
out = ['# ── blok 8:12-14 (2026-12-02) ──', 'MEAL4 = {']
for n in range(12, 15):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M4 = {']
for n in range(12, 15):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL4); M.update(M4)']
open('/home/claude/yamalar/metin_8_12_14.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
