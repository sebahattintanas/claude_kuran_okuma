# sûre 7 blok 54 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b54/say2.txt'
os.environ['OLC'] = '/home/claude/b54/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b54')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Affı tut; Kur\'an okununca; Rabbini an' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t

_AK2 = _esc(re.search(r'aktör: adlı .*?rol fail\)', _OL[1]).group(0))

def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[203] = ("muhatap 2MS (adsız; 'te'tihim' — 3. kelime); 'te'tihim' 3MP eki (adsız; tartışmalı; gönderge 7:202 1. kelime — 3. kelime); 'qâlû' 3MP (adsız; tartışmalı; gönderge 7:202 1. kelime, 5. kelime); muhatap 2MS (adsız; söz içi; 'ctebeytehâ' — 7. kelime); 'ctebeytehâ' 3FS eki (adsız; söz içi; gönderge 'âyetin' 4. kelime — 7. kelime); muhatap 2MS (adsız; 'qul' — 8. kelime); "
          "konuşan 1S (adsız; söz içi; 'ettebi'u' — 10. kelime); 'yûhâ' 3MS (adsız; söz içi; edilgen, naib-i faili 'mâ' 11. kelime, 12. kelime); konuşan 1S eki (adsız; söz içi; 'ileyye', 'rabbî' — 13. ve 15. kelime); muhatap 2MP eki (adsız; söz içi; 'rabbikum' — 19. kelime); 'yu'minûn' 3MP (adsız; söz içi; gönderge 'qavmin' 22. kelime, 23. kelime)")
T[204] = ("'quri'e' 3MS (adsız; edilgen, naib-i faili 'qur'ânu' 3. kelime, 2. kelime); muhatap 2MP (adsız; 'fe'stemi'û', 've ensitû' — 4. ve 6. kelime); muhatap 2MP (adsız; edilgen, naib-i faili muhatap; 'turhamûn' — 8. kelime); 'lehû' 3MS zamiri (adsız; gönderge 'qur'ânu' 3. kelime — 5. kelime); muhatap 2MP eki (adsız; 'le'allekum' — 7. kelime)")
T[205] = ("muhatap 2MS (adsız; 've'zkur', 'tekun' — 1. ve 14. kelime); muhatap 2MS eki (adsız; 'rabbeke', 'nefsike' — 2. ve 4. kelime)")
T[206] = ("muhatap 2MS eki (adsız; 'rabbike' — 4. kelime); 'yestekbirûne', 'yusebbihûnehû', 'yescudûn' 3MP (adsız; gönderge 'llezîne' 2. kelime — 6., 9. ve 11. kelime); ''ibâdetihî', 'yusebbihûnehû' 3MS eki (adsız; gönderge 'rabbike' 4. kelime — 8. ve 9. kelime); 'lehû' 3MS zamiri (adsız; gönderge 'rabbike' 4. kelime — 10. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 202
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[203] = blok(203, "ve izâ lem te'tihim bi-âyetin qâlû levle'ctebeytehâ qul innemâ ettebi'u mâ yûhâ ileyye min rabbî hâzâ basâ'iru min rabbikum ve hudan ve rahmetun li-qavmin yu'minûn",
 "'ve' + 'izâ' + 'lem' + IMPF 2MS I. bab + 3MP + 'bi' + nekre 'âye' + PERF 3MP I. bab + 3MP + 'levlâ' + PERF 2MS VIII. bab + 2MS + 3FS + IMPV 2MS I. bab + 'inne' + 'mâ' + IMPF 1S VIII. bab + 'mâ' + IMPF 3MS IV. bab edilgen + 'ilâ' + 1S + 'min' + 'rabb' + 1S + 'hâzâ' + çoğul 'basîre' + 'min' + 'rabb' + 2MP + 've' + nekre 'hudâ' + 've' + nekre 'rahme' + 'li' + nekre 'qavm' + IMPF 3MP IV. bab + 3MP",
 "ölçüm edim emir, kip IMPV 1 · NEG 1; 1S 3 · 2MP 1 · 2MS 4 · 3FS 1 · 3MP 5 · 3MS 1; bab I. bab ×3 · IV. bab ×2 · VIII. bab ×2",
 "Ölçüm IMPV 1: 'qul' (8. kelime); NEG 1: 'lem' (2. kelime); ölçüm biçim DIKKAT; 've izâ' (1.) kelimesindeki 've' CONJ ve 'izâ' T; 'levlâ' (6.) EXH; 'innemâ' (9.) ACC ve PREV; 'mâ' (11.) REL; 'hâzâ' (16.) ATT ve DEM; 've hudan' (20.) ve 've rahmetun' (21.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok; Rab 15. ve 19. sırada (ölçüm rab z=1,53); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak rab, z=1,53); n=23 (n z=1,12); ölçüm '{{EDİLGEN 1/7 fiil, pas z=0,48}}' — satır aynen ('yûhâ' 12. kelime); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:202 ن → 7:203 ن); ölçüm '{{simetri \\[3, 1, 13, 1\\]}}' — satır aynen; ölçüm '{{harf 97 → harf3 90, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 6}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ربب ×2 ('rabbî' 15. / 'rabbikum' 19. kelime); قول ×2 ('qâlû' 5. / 'qul' 8. kelime) (okuma). ",
 cumle(say('say 7:203 1-23', "ve izâ lem te'tihim bi-âyetin qâlû levle'ctebeytehâ qul innemâ ettebi'u mâ yûhâ ileyye min rabbî hâzâ basâ'iru min rabbikum ve hudan ve rahmetun li-qavmin yu'minûn", True), say('say 7:203 1-4', "ve izâ lem te'tihim bi-âyetin", True), say('say 7:203 6-7', "levle'ctebeytehâ", True), say('say 7:203 8-9', "qul innemâ", True) + " (--medde 16 ayet: 'innemâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 7:203 9-15', "innemâ ettebi'u mâ yûhâ ileyye min rabbî", True))
 + ' ' + cumle(say('say 7:203 16-19', "hâzâ basâ'iru min rabbikum", True), say('say 7:203 20-23', "ve hudan ve rahmetun li-qavmin yu'minûn", True), say('dizi 7 203 20 23', "hudâ rahme qavm âmene"), say('say 7:203 20-22', "ve hudan ve rahmetun li-qavmin", True), say('dizi 7 203 20 22', "hudâ rahme qavm")),
 "Ölçüm xref 6:106 (basılmış), 33:2 (basılmış), 6:157 (basılmış), 7:52 (basılmış), 12:111 (basılmış), 16:64 (basılmış), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı: 'hudâ rahme qavm âmene' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'izâ' + 'lem' + IMPF + 'bi' + nekre + PERF + 'levlâ' + PERF + IMPV + 'inne' + 'mâ' + IMPF + 'mâ' + IMPF + 'ilâ' + 'min' + izafet + 'hâzâ' + 'min' + izafet + 've' + nekre + 've' + nekre + 'li' + nekre + IMPF", "emir; IMPV ('qul' 8. kelime), NEG ('lem' 2. kelime)", "45:20 eşi; ربب ×2, قول ×2", "1S 3 · 2MP 1 · 2MS 4 · 3FS 1 · 3MP 5 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "âyet getirilmeyince 'seçseydin ya' isteği; elçinin yalnız vahyedilene uyduğunu bildirişi; vahyin basiret, yol gösterici ve rahmet oluşu", "'levle'ctebeytehâ' (söz içi, 6-7. kelime); 'innemâ ettebi'u mâ yûhâ ileyye min rabbî hâzâ basâ'iru min rabbikum ve hudan ve rahmetun li-qavmin yu'minûn' (söz içi, 9-23. kelime)",
 "muhatap 2MS (ayet içi, 'te'tihim' 3. kelime); söz açılır (6. kelime); söz kapanır (7. kelime, ayet içi); söz açılır (9. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'rabbikum' 19. kelime); söz kapanır (23. kelime, ayet içi); şahıs geçişi yok (ayetler arası); edim geçişi haber → emir (ayetler arası)", b="B3 'basâ'iru' (17. kelime).")
D[204] = blok(204, "ve izâ quri'e'l-qur'ânu fe'stemi'û lehû ve ensitû le'allekum turhamûn",
 "'ve' + 'izâ' + PERF 3MS I. bab edilgen + belirli özel ad 'qur'ân' + 'fe' + IMPV 2MP VIII. bab + 2MP + 'li' + 3MS + 've' + IMPV 2MP IV. bab + 2MP + 'le'alle' + 2MP + IMPF 2MP I. bab edilgen + 2MP",
 "ölçüm edim emir, kip IMPV 2; 2MP 7 · 3MS 2; bab I. bab ×2 · IV. bab ×1 · VIII. bab ×1",
 "Ölçüm IMPV 2: 'fe'stemi'û' (4. kelime), 've ensitû' (6. kelime); 've izâ' (1.) kelimesindeki 've' REM ve 'izâ' T; 'fe'stemi'û' (4.) kelimesindeki 'fe' RSLT; 've ensitû' (6.) kelimesindeki 've' CONJ; 'le'allekum' (7.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK2 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak pas, z=2,52); n=8 (n z=-0,47); ölçüm '{{EDİLGEN 2/4 fiil, pas z=2,52}}' — satır aynen ('quri'e' 2. kelime, 'turhamûn' 8. kelime); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:203 ن → 7:204 ن); ölçüm '{{harf 45 → harf3 42, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) قرأ ×2 ('quri'e' 2. / 'qur'ânu' 3. kelime) (okuma). ",
 cumle(say('say 7:204 1-8', "ve izâ quri'e'l-qur'ânu fe'stemi'û lehû ve ensitû le'allekum turhamûn", True), say('say 7:204 1-3', "ve izâ quri'e'l-qur'ânu", True), say('say 7:204 4-5', "fe'stemi'û lehû", True), say('say 7:204 7-8', "le'allekum turhamûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'izâ' + PERF + belirli + 'fe' + IMPV + 'li' + zamir + 've' + IMPV + 'le'alle' + IMPF", "emir; IMPV ('fe'stemi'û' 4., 've ensitû' 6. kelime)", "قرأ ×2", "2MP 7 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör adlı Kur'an (3. kelime; ölçüm rol fail)", "Kur'an okunurken dinleme ve susma buyruğu; merhamet umudu", "—",
 "muhatap 2MP (ayet içi, 'fe'stemi'û' 4. kelime); şart → cevap (ayet içi; T 'izâ' 1. kelime: 'quri'e' / 'fe'stemi'û' (4. kelime)); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi emir → emir (ayetler arası)", b="B3 'stemi'û' (4. kelime).")
D[205] = blok(205, "ve'zkur rabbeke fî nefsike tadarru'an ve xîfeten ve dûne'l-cehri mine'l-qavli bi'l-ğuduvvi ve'l-âsâli ve lâ tekun mine'l-ğâfilîn",
 "'ve' + IMPV 2MS I. bab + 'rabb' + 2MS + 'fî' + 'nefs' + 2MS + nekre mastar 'tadarru'' + 've' + nekre 'xîfe' + 've' + 'dûn' + belirli 'cehr' + 'min' + belirli mastar 'qavl' + 'bi' + belirli 'ğuduvv' + 've' + belirli çoğul 'asîl' + 've' + 'lâ' + IMPF 2MS I. bab + 'min' + belirli çoğul etken ortaç 'ğâfil'",
 "ölçüm edim emir, yasak, kip IMPV 1 · PRO 1; 2MS 4; bab I. bab ×2",
 "Ölçüm IMPV 1: 've'zkur' (1. kelime); PRO 1: 've lâ' (13. kelime; 'lâ'); ölçüm biçim NEHY; 've'zkur' (1.), 've xîfeten' (6.), 've dûne' (7.), 've'l-âsâli' (12.) ve 've lâ' (13.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok; Rab 2. sırada (ölçüm rab z=1,01); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=16 (n z=0,38); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:204 ن → 7:205 ن); ölçüm '{{harf 71 → harf3 69, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:205 1-16', "ve'zkur rabbeke fî nefsike tadarru'an ve xîfeten ve dûne'l-cehri mine'l-qavli bi'l-ğuduvvi ve'l-âsâli ve lâ tekun mine'l-ğâfilîn", True), say('say 7:205 1-2', "ve'zkur rabbeke", True), say('say 7:205 3-4', "fî nefsike", True), say('say 7:205 5-6', "tadarru'an ve xîfeten", True))
 + ' ' + cumle(say('say 7:205 7-10', "ve dûne'l-cehri mine'l-qavli", True), say('say 7:205 9-10', "mine'l-qavli", True), say('dizi 7 205 8 10', "cehr min qavl"), say('say 7:205 11-12', "bi'l-ğuduvvi ve'l-âsâli", True), say('dizi 7 205 11 12', "ğuduvv asîl"), say('say 7:205 13-16', "ve lâ tekun mine'l-ğâfilîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + izafet + 'fî' + izafet + nekre + 've' + nekre + 've' + 'dûn' + belirli + 'min' + belirli + 'bi' + belirli + 've' + belirli + 've' + 'lâ' + IMPF + 'min' + belirli", "emir, yasak; IMPV ('ve'zkur' 1. kelime), PRO ('lâ' 13. kelime)", "4:148 eşi", "2MS 4, sahset ['2'], iltifât 0",
 "aktör yok (ölçüm)", "Rabbi içten, yalvararak, korkarak ve alçak sesle sabah akşam anma buyruğu; habersizlerden olmama uyarısı", "—",
 "muhatap 2MS (ayet içi, 've'zkur' 1. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir → emir, yasak (ayetler arası)")
D[206] = blok(206, "inne'llezîne 'inde rabbike lâ yestekbirûne 'an 'ibâdetihî ve yusebbihûnehû ve lehû yescudûn",
 "'inne' + 'ellezî' + ''ind' + 'rabb' + 2MS + 'lâ' + IMPF 3MP X. bab + 3MP + ''an' + ''ibâde' + 3MS + 've' + IMPF 3MP II. bab + 3MP + 3MS + 've' + 'li' + 3MS + IMPF 3MP I. bab + 3MP",
 "ölçüm edim haber, kip NEG 1; 2MS 1 · 3MP 6 · 3MS 3; bab I. bab ×1 · II. bab ×1 · X. bab ×1",
 "Ölçüm NEG 1: 'lâ' (5. kelime); 'inne' (1.) ACC; 'llezîne' (2.) REL; 've yusebbihûnehû' (9.) kelimesindeki 've' REM; 've lehû' (10.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok; Rab 4. sırada (ölçüm rab z=1,62); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak rab, z=1,62); n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:205 ن → 7:206 ن); ölçüm '{{harf 52 → harf3 48, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:206 1-11', "inne'llezîne 'inde rabbike lâ yestekbirûne 'an 'ibâdetihî ve yusebbihûnehû ve lehû yescudûn", True), say('say 7:206 1-4', "inne'llezîne 'inde rabbike", True), say('say 7:206 3-5', "'inde rabbike lâ", True), say('dizi 7 206 3 5', "'inde rabb lâ"), say('say 7:206 5-8', "lâ yestekbirûne 'an 'ibâdetihî", True), say('say 7:206 5-6', "lâ yestekbirûne", True), say('dizi 7 206 5 8', "lâ istekbere 'an 'ibâdet"), say('say 7:206 10-11', "ve lehû yescudûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: ''inde rabb lâ' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + 'ellezî' + ''ind' + izafet + 'lâ' + IMPF + ''an' + izafet + 've' + IMPF + 've' + 'li' + zamir + IMPF", "haber; NEG ('lâ' 5. kelime)", "16:49 eşi", "2MS 1 · 3MP 6 · 3MS 3, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Rabbin katındakilerin kulluktan büyüklenmeyişi, O'nu tesbih edişi ve O'na secdesi", "—",
 "şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, yasak → haber (ayetler arası); bölüm kapanışı")
out = ['# ── blok 7:203-206 (2026-12-02) ──', 'MEAL54 = {']
for n in range(203, 207):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M54 = {']
for n in range(203, 207):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL54); M.update(M54)']
open('/home/claude/yamalar/metin_7_203_206.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
