# sûre 8 blok 2 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b02/say2.txt'
os.environ['OLC'] = '/home/claude/b02/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b02')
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

_AK5 = _esc(re.search(r'aktör: adsız `ferîk` 8\. sırada', _OL[0]).group(0))
_AK7 = _esc(re.search(r'aktör: adsız `tâife` 5\. sırada', _OL[2]).group(0))
_HP = _esc(re.search(r'HAPAKS: .*? — hapaks z=3,28', _OL[2]).group(0))
ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[5] = ("'axraceke' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); muhatap 2MS eki (adsız; 'axraceke', 'rabbuke', 'beytike' — 2., 3. ve 5. kelime)")
T[6] = ("'yucâdilûneke' 3MP (adsız; gönderge 8:5 8. kelime — 1. kelime); muhatap 2MS eki (adsız; 'yucâdilûneke' — 1. kelime); 'tebeyyene' 3MS (adsız; gönderge 'l-haqqi' 3. kelime — 5. kelime); 'yusâqûne' 3MP (adsız; edilgen, naib-i faili; gönderge 8:5 8. kelime — 7. kelime); 've hum' 3MP zamiri (adsız; gönderge 8:5 8. kelime — 10. kelime); 'yenzurûn' 3MP (adsız; gönderge 8:5 8. kelime — 11. kelime)")
T[7] = ("'ye'idukumu'llâhu' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); muhatap 2MP eki (adsız; 'ye'idukumu', 'lekum' — 2. ve 7. kelime); 'ennehâ' 3FS eki (adsız; gönderge 'ihde' 4. kelime — 6. kelime); muhatap 2MP (adsız; 've teveddûne' — 8. kelime); 'tekûnu' 3FS (adsız; tartışmalı; cins uyumsuz; gönderge 'ğayra' 10. kelime — 13. kelime); muhatap 2MP eki (adsız; 'lekum' — 14. kelime); 've yurîdu'llâhu' 3MS (fiil uyumu; 15. kelime — fail 16. kelime); 'yuhiqqa', 've yaqta'a' 3MS (adsız; gönderge 'llâhu' 16. kelime — 18. ve 21. kelime); 'bi-kelimâtihî' 3MS eki (adsız; gönderge 'llâhu' 16. kelime — 20. kelime)")
T[8] = ("'li-yuhiqqa', 've yubtile' 3MS (adsız; gönderge 8:7 16. kelime — 1. ve 3. kelime); 'kerihe' 3MS (fiil uyumu; 6. kelime — fail 7. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 4
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[5] = blok(5, "kemâ axraceke rabbuke min beytike bi'l-haqqi ve inne ferîqan mine'l-mu'minîne le-kârihûn",
 "'ke' + 'mâ' + PERF 3MS IV. bab + 2MS + 'rabb' + 2MS + 'min' + 'beyt' + 2MS + 'bi' + belirli 'haqq' + 've' + 'inne' + nekre 'ferîq' + 'min' + belirli çoğul etken ortaç 'mu'min' + 'le' + çoğul etken ortaç 'kârih'",
 "ölçüm edim haber, kip EMPH 1; 2MS 3 · 3MS 1; bab IV. bab ×1",
 "Ölçüm EMPH 1: 'le-kârihûn' (11. kelime); 'kemâ' (1.) kelimesindeki 'ke' P ve 'mâ' SUB; 've inne' (7.) kelimesindeki 've' CIRC ve 'inne' ACC (okuma). ",
 "Lafız yok; Rab 3. sırada (ölçüm rab z=1,62); ölçüm '{{esmâ مُؤْمِن 10. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'mine'l-mu'minîne', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler) (okuma); ölçüm '{{" + _AK5 + "}}' — satır aynen. Ölçüm '{{yıldız ★}}' — satır aynen (kaynak rab, z=1,62); n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:4 م → 8:5 ن); ölçüm '{{harf 48 → harf3 46, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:5 1-11', "kemâ axraceke rabbuke min beytike bi'l-haqqi ve inne ferîqan mine'l-mu'minîne le-kârihûn", True), say('say 8:5 1-6', "kemâ axraceke rabbuke min beytike bi'l-haqqi", True), say('say 8:5 7-11', "ve inne ferîqan mine'l-mu'minîne le-kârihûn", True), say('say 8:5 8-10', "ferîqan mine'l-mu'minîne", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ke' + 'mâ' + PERF + izafet + 'min' + izafet + 'bi' + belirli + 've' + 'inne' + nekre + 'min' + belirli + 'le' + etken ortaç", "haber; EMPH ('le-kârihûn' 11. kelime)", "—", "2MS 3 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör adsız 'ferîqan' (8. kelime)", "Rabbin elçiyi evinden hak ile çıkarışı; iman edenlerden bir grubun hoşnutsuzluğu", "—",
 "muhatap 2MS (ayet içi, 'axraceke' 2. kelime); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → haber (ayetler arası); bölüm açılışı")
D[6] = blok(6, "yucâdilûneke fi'l-haqqi ba'demâ tebeyyene ke-ennemâ yusâqûne ile'l-mevti ve hum yenzurûn",
 "IMPF 3MP III. bab + 3MP + 2MS + 'fî' + belirli 'haqq' + 'ba'd' + 'mâ' + PERF 3MS V. bab + 'ke-enne' + 'mâ' + IMPF 3MP I. bab edilgen + 3MP + 'ilâ' + belirli 'mevt' + 've' + 3MP + IMPF 3MP I. bab + 3MP",
 "ölçüm edim haber, kip yok; 2MS 1 · 3MP 7 · 3MS 1; bab I. bab ×2 · III. bab ×1 · V. bab ×1",
 "Ölçüm kip yok; 'ba'demâ' (4.) kelimesindeki 'ba'd' T ve 'mâ' REL; 'ke-ennemâ' (6.) kelimesindeki 'ke-enne' ACC ve 'mâ' PREV; 've hum' (10.) kelimesindeki 've' CIRC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:5 ن → 8:6 ن); ölçüm '{{harf 50 → harf3 50, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen; ölçüm '{{EDİLGEN 1/4 fiil, pas z=1,10}}' — satır aynen ('yusâqûne' 7. kelime).",
 "",
 cumle(say('say 8:6 1-11', "yucâdilûneke fi'l-haqqi ba'demâ tebeyyene ke-ennemâ yusâqûne ile'l-mevti ve hum yenzurûn", True), say('say 8:6 1-5', "yucâdilûneke fi'l-haqqi ba'demâ tebeyyene", True), say('say 8:6 6-11', "ke-ennemâ yusâqûne ile'l-mevti ve hum yenzurûn", True), say('say 8:6 10-11', "ve hum yenzurûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "IMPF + 'fî' + belirli + 'ba'd' + 'mâ' + PERF + 'ke-enne' + 'mâ' + IMPF + 'ilâ' + belirli + 've' + zamir + IMPF", "haber; kip yok", "—", "2MS 1 · 3MP 7 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "hak ortaya çıktıktan sonra elçiyle tartışma; bakıp dururken ölüme sürülür gibi oluş", "—",
 "edilgen 'yusâqûne' (7. kelime); T 'ba'd' kapsam dışı (4. kelime — zaman zarfı, şart değil); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi haber → haber (ayetler arası)", b="B4 'l-mevti' (9. kelime).")
D[7] = blok(7, "ve iz ye'idukumu'llâhu ihde't-tâ'ifeteyni ennehâ lekum ve teveddûne enne ğayra zâti'ş-şevketi tekûnu lekum ve yurîdu'llâhu en yuhiqqa'l-haqqa bi-kelimâtihî ve yaqta'a dâbira'l-kâfirîn",
 "'ve' + 'iz' + IMPF 3MS I. bab + 2MP + özel ad 'allâh' + 'ihdâ' + belirli ikil 'tâ'ife' + 'enne' + 3FS + 'li' + 2MP + 've' + IMPF 2MP I. bab + 2MP + 'enne' + 'ğayr' + 'zû' + belirli 'şevke' + IMPF 3FS I. bab + 'li' + 2MP + 've' + IMPF 3MS IV. bab + özel ad 'allâh' + 'en' + IMPF 3MS IV. bab + belirli 'haqq' + 'bi' + çoğul 'kelime' + 3MS + 've' + IMPF 3MS I. bab + 'dâbir' + belirli çoğul etken ortaç 'kâfir'",
 "ölçüm edim haber, kip yok; 2MP 5 · 3FS 2 · 3MS 5; bab I. bab ×4 · IV. bab ×2",
 "Ölçüm kip yok; 've iz' (1.) kelimesindeki 've' REM ve 'iz' T; 'ennehâ' (6.) ACC; 've teveddûne' (8.) kelimesindeki 've' CIRC; 'enne' (9.) ACC; 've yurîdu'llâhu' (15.) kelimesindeki 've' CONJ; 'en' (17.) SUB; 've yaqta'a' (21.) kelimesindeki 've' CONJ (okuma). ",
 "Allah lafzı 3. ve 16. sırada (ölçüm allah z=1,21); Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK7 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); n=23 (n z=1,12); ölçüm '{{" + _HP + "}}' — satır aynen ('ş-şevketi' 12. kelime; kök bu blokta tabloya eklendi); ölçüm '{{sayı işareti إِحْدَى}}' — satır aynen; ölçüm '{{mm2: \\[18, حقق \\*\\(hak, gerçek\\)\\*\\]}}' — satır aynen; ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (8:6 ن → 8:7 ن); ölçüm '{{simetri \\[3, 1, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 100 → harf3 99, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhu' 3. / 'llâhu' 16. kelime); حقق ×2 ('yuhiqqa' 18. / 'l-haqqa' 19. kelime) (okuma). ",
 cumle(say('say 8:7 1-23', "ve iz ye'idukumu'llâhu ihde't-tâ'ifeteyni ennehâ lekum ve teveddûne enne ğayra zâti'ş-şevketi tekûnu lekum ve yurîdu'llâhu en yuhiqqa'l-haqqa bi-kelimâtihî ve yaqta'a dâbira'l-kâfirîn", True), say('say 8:7 1-7', "ve iz ye'idukumu'llâhu ihde't-tâ'ifeteyni ennehâ lekum", True), say('say 8:7 8-14', "ve teveddûne enne ğayra zâti'ş-şevketi tekûnu lekum", True), say('say 8:7 15-23', "ve yurîdu'llâhu en yuhiqqa'l-haqqa bi-kelimâtihî ve yaqta'a dâbira'l-kâfirîn", True), say('say 8:7 19-20', "l-haqqa bi-kelimâtihî", True), say('dizi 8 7 18 20', "yuhiqqa haqq kelime"), say('dizi 8 7 18 19', "yuhiqqa haqq")),
 "Ölçüm xref 42:24 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + IMPF + lafız + 'ihdâ' + belirli + 'enne' + 'li' + zamir + 've' + IMPF + 'enne' + 'ğayr' + 'zû' + belirli + IMPF + 'li' + zamir + 've' + IMPF + lafız + 'en' + IMPF + belirli + 'bi' + izafet + 've' + IMPF + 'dâbir' + belirli", "haber; kip yok", "10:82, 42:24 eşi; أله ×2, حقق ×2", "2MP 5 · 3FS 2 · 3MS 5, sahset ['2', '3'], iltifât 0",
 "aktör adsız 't-tâ'ifeteyni' (5. kelime)", "iki topluluğun bir tanesinin vaadi; güçsüz olanın istenişi; Allah'ın sözleriyle hakkı gerçekleştirme ve kâfirlerin ardını kesme iradesi", "—",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); muhatap geçişi 2MS → 2MP (ayetler arası, 'ye'idukumu' 2. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[8] = blok(8, "li-yuhiqqa'l-haqqa ve yubtile'l-bâtile ve lev kerihe'l-mucrimûn",
 "'li' + IMPF 3MS IV. bab + belirli 'haqq' + 've' + IMPF 3MS IV. bab + belirli etken ortaç 'bâtil' + 've' + 'lev' + PERF 3MS I. bab + belirli çoğul etken ortaç 'mucrim'",
 "ölçüm edim şart, kip COND 1; 3MS 3; bab I. bab ×1 · IV. bab ×2",
 "Ölçüm COND 1: 've lev' (5. kelime); 'li-yuhiqqa' (1.) kelimesindeki 'li' PRP; 've yubtile' (3.) kelimesindeki 've' CONJ; 've lev' (5.) kelimesindeki 've' CIRC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=7 (n z=-0,58); ölçüm '{{mm2: \\[1, حقق \\*\\(hak, gerçek\\)\\*\\] · \\[3, بطل \\*\\(bâtıl, boş\\)\\*\\]}}' — satır aynen; ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (8:7 ن → 8:8 ن); ölçüm '{{harf 32 → harf3 32, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) حقق ×2 ('li-yuhiqqa' 1. / 'l-haqqa' 2. kelime); بطل ×2 ('ve yubtile' 3. / 'l-bâtile' 4. kelime) (okuma). ",
 cumle(say('say 8:8 1-7', "li-yuhiqqa'l-haqqa ve yubtile'l-bâtile ve lev kerihe'l-mucrimûn", True), say('say 8:8 1-4', "li-yuhiqqa'l-haqqa ve yubtile'l-bâtile", True), say('say 8:8 5-7', "ve lev kerihe'l-mucrimûn", True), say('dizi 8 8 5 7', "lev kerihe mucrim"), say('dizi 8 8 1 2', "yuhiqqa haqq")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'li-yuhiqqa'l-haqqa' / 've yubtile'l-bâtile' — ayetler arası: yok",
 "'li' + IMPF + belirli + 've' + IMPF + belirli + 've' + 'lev' + PERF + belirli", "şart; COND ('ve lev' 5. kelime)", "10:82, 42:24 eşi; حقق ×2, بطل ×2", "3MS 3, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "hakkın gerçekleşmesi ve bâtılın boşa çıkması; suçluların hoşlanmayışı", "—",
 "şart → cevap (ayet içi; COND 'lev' 5. kelime: 'kerihe' / 'li-yuhiqqa' (1. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi haber → şart (ayetler arası)")
out = ['# ── blok 8:5-8 (2026-12-02) ──', 'MEAL2 = {']
for n in range(5, 9):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M2 = {']
for n in range(5, 9):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL2); M.update(M2)']
open('/home/claude/yamalar/metin_8_5_8.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
