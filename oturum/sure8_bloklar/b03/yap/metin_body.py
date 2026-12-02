# sûre 8 blok 3 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b03/say2.txt'
os.environ['OLC'] = '/home/claude/b03/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b03')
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

_AK11 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[2]).group(0))
ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[9] = ("muhatap 2MP (adsız; 'testeğîsûne' — 2. kelime); muhatap 2MP eki (adsız; 'rabbekum', 'lekum', 'mumiddukum' — 3., 5. ve 7. kelime); 'fe'stecâbe' 3MS (adsız; gönderge 'rabbekum' 3. kelime — 4. kelime); konuşan 1S eki (adsız; 'ennî' — 6. kelime)")
T[10] = ("'ce'alehu'llâhu' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); 'ce'alehu' 3MS eki (adsız; gönderge 8:9 7. kelime — 2. kelime); 've li-tatma'inne' 3FS (fiil uyumu; 6. kelime — fail 8. kelime); 'bihî' 3MS zamiri (adsız; gönderge 8:9 7. kelime — 7. kelime); muhatap 2MP eki (adsız; 'qulûbukum' — 8. kelime)")
T[11] = ("'yuğaşşîkumu' 3MS (adsız; gönderge 8:10 16. kelime — 2. kelime); muhatap 2MP eki (adsız; 'yuğaşşîkumu', ''aleykum', 'li-yutahhirakum', ''ankum', 'qulûbikum' — 2., 7., 11., 14. ve 19. kelime); 'minhu' 3MS eki (adsız; gönderge 8:10 16. kelime — 5. kelime); 've yunezzilu', 'li-yutahhirakum', 've yuzhibe', 've li-yarbita', 've yusebbite' 3MS (adsız; gönderge 8:10 16. kelime — 6., 11., 13., 17. ve 20. kelime); 'bihî', 'bihi'l-aqdâm' 3MS zamiri (adsız; gönderge 'mâ'en' 10. kelime — 12. ve 21. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 8
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[9] = blok(9, "iz testeğîsûne rabbekum fe'stecâbe lekum ennî mumiddukum bi-elfin mine'l-melâ'ikati murdifîn",
 "'iz' + IMPF 2MP X. bab + 2MP + 'rabb' + 2MP + 'fe' + PERF 3MS X. bab + 'li' + 2MP + 'enne' + 1S + etken ortaç 'mumidd' + 2MP + 'bi' + nekre 'elf' + 'min' + belirli çoğul 'melek' + çoğul etken ortaç 'murdif'",
 "ölçüm edim haber, kip yok; 1S 1 · 2MP 5 · 3MS 1; bab X. bab ×2",
 "Ölçüm kip yok; 'iz' (1.) T; 'fe'stecâbe' (4.) kelimesindeki 'fe' CAUS; 'ennî' (6.) ACC (okuma). ",
 "Lafız yok; Rab 3. sırada (ölçüm rab z=1,62); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak rab, z=1,62); n=11 (n z=-0,15); ölçüm '{{sayı işareti أَلْف}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:8 ن → 8:9 ن); ölçüm '{{harf 52 → harf3 51, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:9 1-11', "iz testeğîsûne rabbekum fe'stecâbe lekum ennî mumiddukum bi-elfin mine'l-melâ'ikati murdifîn", True), say('say 8:9 1-3', "iz testeğîsûne rabbekum", True), say('say 8:9 4-5', "fe'stecâbe lekum", True), say('say 8:9 6-11', "ennî mumiddukum bi-elfin mine'l-melâ'ikati murdifîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'iz' + IMPF + izafet + 'fe' + PERF + 'li' + zamir + 'enne' + etken ortaç + 'bi' + nekre + 'min' + belirli + etken ortaç", "haber; kip yok", "—", "1S 1 · 2MP 5 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Rabden yardım isteyiş; ardı ardınca gelen bin melekle destek vaadi", "—",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); konuşan 1S (ayet içi, 'ennî' 6. kelime); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi şart → haber (ayetler arası)")
D[10] = blok(10, "ve mâ ce'alehu'llâhu illâ buşrâ ve li-tatma'inne bihî qulûbukum ve me'n-nasru illâ min 'indi'llâhi inna'llâhe 'azîzun hakîm",
 "'ve' + 'mâ' + PERF 3MS I. bab + 3MS + özel ad 'allâh' + 'illâ' + 'buşrâ' + 've' + 'li' + IMPF 3FS IV. bab + 'bi' + 3MS + çoğul 'qalb' + 2MP + 've' + 'mâ' + belirli 'nasr' + 'illâ' + 'min' + ''ind' + özel ad 'allâh' + 'inne' + özel ad 'allâh' + nekre ''azîz' + nekre 'hakîm'",
 "ölçüm edim haber, kip NEG 2 · RES 2; 2MP 1 · 3FS 1 · 3MS 3; bab I. bab ×1 · IV. bab ×1",
 "Ölçüm NEG 2: 'mâ' (1. kelime), 'me'n-nasru' (9. kelime; 'mâ'); RES 2: 'illâ' (4. kelime), 'illâ' (11. kelime); ölçüm biçim HASR; 've mâ' (1.) ve 've me'n-nasru' (9.) kelimelerindeki 've' REM; 've li-tatma'inne' (6.) kelimesindeki 've' CONJ ve 'li' PRP; 'inna'llâhe' (15-16.) kelimelerindeki 'inne' ACC (okuma). ",
 "Allah lafzı 3., 14. ve 16. sırada (ölçüm allah z=2,80); Rab yok; ölçüm '{{esmâ عَزِيز 17. sırada, SON konum, MÜHÜR \\| حَكِيم 18. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 'inna'llâhe 'azîzun hakîm', kural ''inne/enne' haberi → ilahi' (Allah) ve 'hakîm' için kural ''inne/enne' haberi → ilahi' (Allah; morph ADJ ile ''azîz'in sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak allah, z=2,80); n=18 (n z=0,59); ölçüm '{{fâsıla " + _F[1] + " → م, N sınıfı}}' — satır aynen (8:9 ن → 8:10 م); ölçüm '{{simetri \\[4, 1, 12, 1\\]}}' — satır aynen; ölçüm '{{harf 70 → harf3 67, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×3 ('llâhu' 3. / 'llâhi' 14. / 'llâhe' 16. kelime) (okuma). ",
 cumle(say('say 8:10 1-18', "ve mâ ce'alehu'llâhu illâ buşrâ ve li-tatma'inne bihî qulûbukum ve me'n-nasru illâ min 'indi'llâhi inna'llâhe 'azîzun hakîm", True), say('say 8:10 1-8', "ve mâ ce'alehu'llâhu illâ buşrâ ve li-tatma'inne bihî qulûbukum", True), say('say 8:10 6-8', "ve li-tatma'inne bihî qulûbukum", True), say('say 8:10 4-5', "illâ buşrâ", True), say('dizi 8 10 1 5', "mâ ce'ale allâh illâ buşrâ"), say('say 8:10 9-14', "ve me'n-nasru illâ min 'indi'llâhi", True), say('dizi 8 10 9 14', "mâ nasr illâ min 'ind allâh"))
 + ' ' + cumle(say('say 8:10 15-18', "inna'llâhe 'azîzun hakîm", True), say('say 8:10 14-16', "llâhi inna'llâhe", True), say('dizi 8 10 14 16', "allâh inne allâh"), say('say 8:10 16-18', "llâhe 'azîzun hakîm", True), say('dizi 8 10 16 18', "allâh 'azîz hakîm")),
 "Ölçüm xref 3:126 (emsal olarak basıldı); esit2 3:126 (oran 0,9023, kademe BENZER).", "Ölçüm nakarat3 kalıpları: 'allâh inne allâh' süzgeç GEÇER, 'allâh 'azîz hakîm' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'mâ' + PERF + lafız + 'illâ' + ad + 've' + 'li' + IMPF + 'bi' + zamir + izafet + 've' + 'mâ' + belirli + 'illâ' + 'min' + izafet + 'inne' + lafız + nekre + nekre", "haber; NEG ('mâ' 1. kelime, 'me'n-nasru' 9. kelime), RES ('illâ' 4. kelime, 'illâ' 11. kelime)", "3:126 eşi; أله ×3", "2MP 1 · 3FS 1 · 3MS 3, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "meleklerle desteğin müjde ve kalp yatışması için oluşu; yardımın Allah katından oluşu; Allah'ın gücü ve hikmeti", "—",
 "şahıs geçişi 2 → 3 (ayetler arası); edim geçişi haber → haber (ayetler arası)", b="B3 'qulûbukum' (8. kelime).")
D[11] = blok(11, "iz yuğaşşîkumu'n-nu'âse emeneten minhu ve yunezzilu 'aleykum mine's-semâ'i mâ'en li-yutahhirakum bihî ve yuzhibe 'ankum ricza'ş-şeytâni ve li-yarbita 'alâ qulûbikum ve yusebbite bihi'l-aqdâm",
 "'iz' + IMPF 3MS II. bab + 2MP + belirli 'nu'âs' + nekre 'emene' + 'min' + 3MS + 've' + IMPF 3MS II. bab + ''alâ' + 2MP + 'min' + belirli 'semâ'' + nekre 'mâ'' + 'li' + IMPF 3MS II. bab + 2MP + 'bi' + 3MS + 've' + IMPF 3MS IV. bab + ''an' + 2MP + 'ricz' + belirli özel ad 'şeytân' + 've' + 'li' + IMPF 3MS I. bab + ''alâ' + çoğul 'qalb' + 2MP + 've' + IMPF 3MS II. bab + 'bi' + 3MS + belirli çoğul 'qadem'",
 "ölçüm edim haber, kip yok; 2MP 5 · 3MS 9; bab I. bab ×1 · II. bab ×4 · IV. bab ×1",
 "Ölçüm kip yok; 'iz' (1.) T; 've yunezzilu' (6.), 've yuzhibe' (13.), 've li-yarbita' (17.) ve 've yusebbite' (20.) kelimelerindeki 've' CONJ; 'li-yutahhirakum' (11.) ve 've li-yarbita' (17.) kelimelerindeki 'li' PRP (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK11 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=22 (n z=1,02); ölçüm '{{fâsıla " + _F[2] + " → م, N sınıfı}}' — satır aynen (8:10 م → 8:11 م); ölçüm '{{simetri \\[3, 5, 12, 1\\]}}' — satır aynen; ölçüm '{{harf 101 → harf3 98, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:11 1-22', "iz yuğaşşîkumu'n-nu'âse emeneten minhu ve yunezzilu 'aleykum mine's-semâ'i mâ'en li-yutahhirakum bihî ve yuzhibe 'ankum ricza'ş-şeytâni ve li-yarbita 'alâ qulûbikum ve yusebbite bihi'l-aqdâm", True), say('say 8:11 1-5', "iz yuğaşşîkumu'n-nu'âse emeneten minhu", True), say('say 8:11 6-10', "ve yunezzilu 'aleykum mine's-semâ'i mâ'en", True), say('say 8:11 8-10', "mine's-semâ'i mâ'en", True))
 + ' ' + cumle(say('say 8:11 11-12', "li-yutahhirakum bihî", True), say('say 8:11 13-16', "ve yuzhibe 'ankum ricza'ş-şeytâni", True), say('say 8:11 17-19', "ve li-yarbita 'alâ qulûbikum", True), say('say 8:11 20-22', "ve yusebbite bihi'l-aqdâm", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'li-yutahhirakum' / 'ricza'ş-şeytâni' — ayetler arası: yok",
 "'iz' + IMPF + belirli + nekre + 'min' + 've' + IMPF + ''alâ' + 'min' + belirli + nekre + 'li' + IMPF + 'bi' + zamir + 've' + IMPF + ''an' + 'ricz' + belirli + 've' + 'li' + IMPF + ''alâ' + izafet + 've' + IMPF + 'bi' + zamir + belirli", "haber; kip yok", "—", "2MP 5 · 3MS 9, sahset ['2', '3'], iltifât 0",
 "aktör adlı 'ş-şeytâni' (16. kelime; ölçüm rol mecrur)", "güven olarak uyuklamaya bürünme; gökten yağan suyla temizlenme, şeytanın pisliğinin gidişi, kalplerin pekişmesi ve ayakların sağlamlaşması", "—",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)", k="K1 's-semâ'i' (9. kelime), 'mâ'en' (10. kelime).", b="B3 'qulûbikum' (19. kelime).")
out = ['# ── blok 8:9-11 (2026-12-02) ──', 'MEAL3 = {']
for n in range(9, 12):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M3 = {']
for n in range(9, 12):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL3); M.update(M3)']
open('/home/claude/yamalar/metin_8_9_11.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
