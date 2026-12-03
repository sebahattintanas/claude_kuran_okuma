# sûre 8 blok 8 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b08/say2.txt'
os.environ['OLC'] = '/home/claude/b08/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b08')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Allah'a ve elçiye icabet; emanet; furkan' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[24] = ("muhatap 2MP (adsız; 'stecîbû', ''lemû' — 4. ve 11. kelime); muhatap 2MP (adsız; edilgen 'tuhşerûn', naib-i faili muhatap zamiri; faili (adsız; gönderge 'llâhe' 13. kelime) — 20. kelime); muhatap 2MP eki (adsız; 'de'âkum', 'yuhyîkum' — 8. ve 10. kelime); 'âmenû' 3MP (adsız; gönderge 'llezîne' 2. kelime — 3. kelime); 'de'âkum' 3MS (adsız; gönderge 'r-rasûli' 6. kelime — 8. kelime); 'yuhyîkum' 3MS (adsız; gönderge 'mâ' 9. kelime — 10. kelime); 'yehûlu' 3MS (adsız; gönderge 'llâhe' 13. kelime — 14. kelime); 've qalbihî' 3MS eki (adsız; gönderge 'l-mer'i' 16. kelime — 17. kelime); 've ennehû' 3MS eki (adsız; gönderge 'llâhe' 13. kelime — 18. kelime); 'ileyhi' 3MS eki (adsız; gönderge 'llâhe' 13. kelime — 19. kelime); aktör adsız 'l-mer'i' (16. kelime; ölçüm mer)")
T[25] = ("muhatap 2MP (adsız; 'tteqû', ''lemû' — 1. ve 9. kelime); muhatap 2MP eki (adsız; 'minkum' — 7. kelime); 'tusîbenne' 3FS (adsız; gönderge 'fitneten' 2. kelime — 4. kelime); 'zalemû' 3MP (adsız; gönderge 'llezîne' 5. kelime — 6. kelime)")
T[26] = ("muhatap 2MP (adsız; 'zkurû', 'texâfûne', 'teşkurûn' — 1., 8. ve 19. kelime); muhatap 2MP zamiri (adsız; 'entum' — 3. kelime); muhatap 2MP eki (adsız; 'yetaxattafekumu', 'fe-âvâkum', 've eyyedekum', 've razaqakum', 'le'allekum' — 10., 12., 13., 15. ve 18. kelime); 'yetaxattafekumu'n-nâsu' 3MS (fiil uyumu; 10. kelime — fail 11. kelime); 'fe-âvâkum', 've eyyedekum', 've razaqakum' 3MS (adsız; gönderge 8:25 11. kelime — 12., 13. ve 15. kelime); 'bi-nasrihî' 3MS eki (adsız; gönderge 8:25 11. kelime — 14. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 23
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[24] = blok(24, "yâ eyyuhe'llezîne âmenû'stecîbû li'llâhi ve li'r-rasûli izâ de'âkum li-mâ yuhyîkum ve'lemû enna'llâhe yehûlu beyne'l-mer'i ve qalbihî ve ennehû ileyhi tuhşerûn",
 "'yâ' + 'eyy' + 'ellezî' + PERF 3MP IV. bab + 3MP + IMPV 2MP X. bab + 2MP + 'li' + özel ad 'allâh' + 've' + 'li' + belirli 'rasûl' + 'izâ' + PERF 3MS I. bab + 2MP + 'li' + 'mâ' + IMPF 3MS IV. bab + 2MP + 've' + IMPV 2MP I. bab + 2MP + 'enne' + özel ad 'allâh' + IMPF 3MS I. bab + 'beyn' + belirli 'mer'' + 've' + 'qalb' + 3MS + 've' + 'enne' + 3MS + 'ilâ' + 3MS + IMPF edilgen 2MP I. bab + 2MP",
 "ölçüm edim emir, nida, kip IMPV 2 · VOC 1; 2MP 8 · 3MP 2 · 3MS 6; bab I. bab ×4 · IV. bab ×2 · X. bab ×1",
 "Ölçüm IMPV 2: 'stecîbû' (4. kelime), 've'lemû' (11. kelime); VOC 1: 'yâ eyyuhe' (1. kelime); ölçüm biçim DIKKAT; 'llezîne' (2.) REL; 've li'r-rasûli' (6.), 've'lemû' (11.), 've qalbihî' (17.) ve 've ennehû' (18.) kelimelerindeki 've' CONJ; 'izâ' (7.) T; 'li-mâ' (9.) kelimesindeki 'mâ' REL; 'enna' (12.) ve 've ennehû' (18.) kelimelerindeki 'enne' ACC; 'beyne' (15.) LOC (okuma). ",
 "Allah lafzı 5. ve 13. sırada (ölçüm allah z=1,47); Rab yok; esmâ yok (ölçüm); ölçüm '{{aktör: adsız `mer` 16. sırada}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=20 (n z=0,81); ölçüm '{{EDİLGEN 1/7 fiil, pas z=0,48}}' — satır aynen ('tuhşerûn' 20. kelime); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:23 ن → 8:24 ن); ölçüm '{{harf 101 → harf3 95, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('li'llâhi' 5. / 'llâhe' 13. kelime) (okuma). ",
 cumle(say('say 8:24 1-20', "yâ eyyuhe'llezîne âmenû'stecîbû li'llâhi ve li'r-rasûli izâ de'âkum li-mâ yuhyîkum ve'lemû enna'llâhe yehûlu beyne'l-mer'i ve qalbihî ve ennehû ileyhi tuhşerûn", True), say('say 8:24 1-3', "yâ eyyuhe'llezîne âmenû", True), say('dizi 8 24 1 3', "eyy ellezî âmene"), say('say 8:24 4-6', "stecîbû li'llâhi ve li'r-rasûli", True), say('dizi 8 24 4 6', "istecâbe allâh rasûl"), say('say 8:24 7-10', "izâ de'âkum li-mâ yuhyîkum", True))
 + ' ' + cumle(say('say 8:24 11-17', "ve'lemû enna'llâhe yehûlu beyne'l-mer'i ve qalbihî", True), say('say 8:24 11-13', "ve'lemû enna'llâhe", True), say('dizi 8 24 11 13', "'alime enne allâh"), say('say 8:24 11-12', "ve'lemû enna", True), say('say 8:24 12-13', "enna'llâhe", True), say('say 8:24 18-20', "ve ennehû ileyhi tuhşerûn", True)),
 "Ölçüm xref okunmuş 2 ayet.", "Ölçüm nakarat3 kalıpları: 'eyy _ âmene' süzgeç GEÇER, ''alime _ allâh' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'yâ' + 'eyy' + 'ellezî' + PERF + IMPV + 'li' + lafız + 've' + 'li' + belirli + 'izâ' + PERF + 'li' + 'mâ' + IMPF + 've' + IMPV + 'enne' + lafız + IMPF + 'beyn' + belirli + 've' + izafet + 've' + 'enne' + 'ilâ' + IMPF", "emir, nida; IMPV ('stecîbû' 4. kelime, 've'lemû' 11. kelime), VOC ('yâ eyyuhe' 1. kelime)", "أله ×2", "2MP 8 · 3MP 2 · 3MS 6, sahset ['2', '3'], iltifât 0",
 "aktör adsız 'l-mer'i' (16. kelime; ölçüm mer)", "iman edenlere, hayat verecek şeye çağrıldıklarında Allah'a ve elçiye icabet buyruğu; Allah'ın kişiyle kalbi arasına girişi; O'na toplanma", "—",
 "nidâ (1. kelime); muhatap 2MP (ayet içi, 'stecîbû' 4. kelime); T 'izâ' kapsam dışı (7. kelime — zaman zarfı, cevabı öncedeki emir); şahıs sayısında beraberlik (2MP 8 · 3MP 2 · 3MS 6 — ölçüm baskın 2); toplam farkı (kelime başına 2: 5 · 3: 7); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi şart → emir, nida (ayetler arası)", b="B4 'yuhyîkum' (10. kelime); B3 'qalbihî' (17. kelime).")
D[25] = blok(25, "ve'tteqû fitneten lâ tusîbenne'llezîne zalemû minkum xâssaten ve'lemû enna'llâhe şedîdu'l-'iqâb",
 "'ve' + IMPV 2MP VIII. bab + 2MP + nekre 'fitne' + 'lâ' + IMPF 3FS IV. bab + 'n' + 'ellezî' + PERF 3MP I. bab + 3MP + 'min' + 2MP + nekre 'xâssa' + 've' + IMPV 2MP I. bab + 2MP + 'enne' + özel ad 'allâh' + 'şedîd' + belirli ''iqâb'",
 "ölçüm edim emir, kip EMPH 1 · IMPV 2 · NEG 1; 2MP 5 · 3FS 1 · 3MP 2; bab I. bab ×2 · IV. bab ×1 · VIII. bab ×1",
 "Ölçüm EMPH 1: 'tusîbenne' (4. kelime; 'nne'); IMPV 2: 've'tteqû' (1. kelime), 've'lemû' (9. kelime); NEG 1: 'lâ' (3. kelime); 've'tteqû' (1.) ve 've'lemû' (9.) kelimelerindeki 've' CONJ; 'llezîne' (5.) REL; 'enna' (10.) kelimesindeki 'enne' ACC (okuma). ",
 "Allah lafzı 11. sırada (ölçüm allah z=1,01); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,01; kafiye kırığı); n=13 (n z=0,06); ölçüm '{{fâsıla " + _F[1] + " → ب, ب sınıfı — KAFİYE KIRILMASI}}' — satır aynen (8:24 ن → 8:25 ب); ölçüm '{{harf 64 → harf3 58, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "",
 cumle(say('say 8:25 1-13', "ve'tteqû fitneten lâ tusîbenne'llezîne zalemû minkum xâssaten ve'lemû enna'llâhe şedîdu'l-'iqâb", True), say('say 8:25 1-2', "ve'tteqû fitneten", True), say('say 8:25 3-8', "lâ tusîbenne'llezîne zalemû minkum xâssaten", True), say('say 8:25 9-13', "ve'lemû enna'llâhe şedîdu'l-'iqâb", True))
 + ' ' + cumle(say('say 8:25 9-11', "ve'lemû enna'llâhe", True), say('dizi 8 25 9 11', "'alime enne allâh"), say('say 8:25 9-10', "ve'lemû enna", True), say('say 8:25 10-11', "enna'llâhe", True), say('say 8:25 11-13', "llâhe şedîdu'l-'iqâb", True), say('dizi 8 25 11 13', "allâh şedîd 'iqâb"), say('say 8:25 10-13', "enna'llâhe şedîdu'l-'iqâb", True)),
 "Ölçüm xref 2:196 (basılmış), 5:98 (basılmış).", "Ölçüm nakarat3 kalıpları: 'allâh şedîd 'iqâb' süzgeç GEÇER, ''alime _ allâh' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + nekre + 'lâ' + IMPF + 'ellezî' + PERF + 'min' + nekre + 've' + IMPV + 'enne' + lafız + izafet + belirli", "emir; IMPV ('ve'tteqû' 1. kelime, 've'lemû' 9. kelime), NEG ('lâ' 3. kelime), EMPH ('tusîbenne' 4. kelime)", "—", "2MP 5 · 3FS 1 · 3MP 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "yalnız zulmedenlere dokunmakla kalmayacak fitneden sakınma buyruğu; Allah'ın cezasının çetinliği", "—",
 "muhatap 2MP (ayet içi, 'tteqû' 1. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir, nida → emir (ayetler arası)")
D[26] = blok(26, "ve'zkurû iz entum qalîlun mustad'afûne fi'l-ardi texâfûne en yetaxattafekumu'n-nâsu fe-âvâkum ve eyyedekum bi-nasrihî ve razaqakum mine't-tayyibâti le'allekum teşkurûn",
 "'ve' + IMPV 2MP I. bab + 2MP + 'iz' + 2MP + nekre 'qalîl' + çoğul edilgen ortaç 'mustad'af' + 'fî' + belirli 'ard' + IMPF 2MP I. bab + 2MP + 'en' + IMPF 3MS V. bab + 2MP + belirli çoğul 'nâs' + 'fe' + PERF 3MS IV. bab + 2MP + 've' + PERF 3MS II. bab + 2MP + 'bi' + 'nasr' + 3MS + 've' + PERF 3MS I. bab + 2MP + 'min' + belirli çoğul 'tayyibe' + 'le'alle' + 2MP + IMPF 2MP I. bab + 2MP",
 "ölçüm edim emir, kip IMPV 1; 2MP 12 · 3MS 5; bab I. bab ×4 · II. bab ×1 · IV. bab ×1 · V. bab ×1",
 "Ölçüm IMPV 1: 've'zkurû' (1. kelime); 've'zkurû' (1.), 've eyyedekum' (13.) ve 've razaqakum' (15.) kelimelerindeki 've' CONJ; 'iz' (2.) T; 'en' (9.) SUB; 'fe-âvâkum' (12.) kelimesindeki 'fe' REM; 'le'allekum' (18.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=19 (n z=0,70); ölçüm '{{sayı işareti قَلِيل}}' — satır aynen; ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (8:25 ب → 8:26 ن); ölçüm '{{harf 98 → harf3 95, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:26 1-19', "ve'zkurû iz entum qalîlun mustad'afûne fi'l-ardi texâfûne en yetaxattafekumu'n-nâsu fe-âvâkum ve eyyedekum bi-nasrihî ve razaqakum mine't-tayyibâti le'allekum teşkurûn", True), say('say 8:26 1-2', "ve'zkurû iz", True), say('say 8:26 3-7', "entum qalîlun mustad'afûne fi'l-ardi", True), say('say 8:26 8-11', "texâfûne en yetaxattafekumu'n-nâsu", True))
 + ' ' + cumle(say('say 8:26 13-14', "ve eyyedekum bi-nasrihî", True), say('say 8:26 15-17', "ve razaqakum mine't-tayyibâti", True), say('say 8:26 18-19', "le'allekum teşkurûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + 'iz' + zamir + nekre + edilgen ortaç + 'fî' + belirli + IMPF + 'en' + IMPF + belirli + 'fe' + PERF + 've' + PERF + 'bi' + izafet + 've' + PERF + 'min' + belirli + 'le'alle' + IMPF", "emir; IMPV ('ve'zkurû' 1. kelime)", "—", "2MP 12 · 3MS 5, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "yeryüzünde az ve zayıf düşürülmüşken kapılıp götürülme korkusu; barındırılma, yardımla desteklenme ve temiz rızık; şükür umudu", "—",
 "muhatap 2MP (ayet içi, 'zkurû' 1. kelime); T 'iz' kapsam dışı (2. kelime — geçmiş zaman zarfı, şart değil); şahıs geçişi yok (ayetler arası); edim geçişi emir → emir (ayetler arası)", b="B1 'n-nâsu' (11. kelime).", k="K1 'l-ardi' (7. kelime).")
out = ['# ── blok 8:24-26 (2026-12-03) ──', 'MEAL8 = {']
for n in range(24, 27):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M8 = {']
for n in range(24, 27):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL8); M.update(M8)']
open('/home/claude/yamalar/metin_8_24_26.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
