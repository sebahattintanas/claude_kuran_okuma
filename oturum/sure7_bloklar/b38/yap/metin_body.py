# sûre 7 blok 38 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b38/say2.txt'
os.environ['OLC'] = '/home/claude/b38/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b38')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Buzağı; Mûsâ'nın dönüşü; yetmiş kişi' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0))
_AK3 = _esc(re.search(r'aktör: adlı .*?rol fail\)', _OL[2]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[148] = ("'ve'ttexaze' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); 'ba'dihî' 3MS eki (adsız; gönderge 'mûsâ' 3. kelime, 5. kelime); 'huliyyihim' 3MP eki (adsız; gönderge 'qavmu' 2. kelime, 7. kelime); 'lehû' 3MS eki (adsız; gönderge ''iclen' 8. kelime, 10. kelime); 'yerev' 3MP (adsız; gönderge 'qavmu' 2. kelime, 13. kelime); 'ennehû' 3MS eki (adsız; gönderge ''iclen' 8. kelime, 14. kelime); "
          "'yukellimuhum', 'yehdîhim' 3MS (adsız; gönderge ''iclen' 8. kelime — 16. ve 18. kelime); 'yukellimuhum', 'yehdîhim' 3MP eki (adsız; gönderge 'qavmu' 2. kelime — 16. ve 18. kelime); 'ttexazûhu', 've kânû' 3MP (adsız; gönderge 'qavmu' 2. kelime — 20. ve 21. kelime); 'ttexazûhu' 3MS eki (adsız; gönderge ''iclen' 8. kelime, 20. kelime)")
T[149] = ("'suqita' 3MS faili (adsız; edilgen, 2. kelime; nâib fâil 'fî eydîhim' — deyim); 'eydîhim', 'ennehum' 3MP eki (adsız; gönderge 7:148 2. kelime — 4. ve 6. kelime); 've raev', 'dallû', 'qâlû' 3MP (adsız; gönderge 7:148 2. kelime — 5., 8. ve 9. kelime); "
          "konuşan 1P eki (adsız; söz içi; 'yerhamnâ', 'rabbunâ', 'lenâ' — 12., 13. ve 15. kelime); 'yerhamnâ' 3MS (fiil uyumu; 12. kelime — fail 13. kelime; söz içi); 've yağfir' 3MS (adsız; söz içi; gönderge 'rabbunâ' 13. kelime, 14. kelime); konuşan 1P (adsız; söz içi; 'le-nekûnenne' — 16. kelime)")
T[150] = ("'raca'a' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); 'qavmihî' 3MS eki (adsız; gönderge 'mûsâ' 3. kelime, 5. kelime); 'qâle' 3MS (adsız; gönderge 'mûsâ' 3. kelime, 8. kelime); 'bi'semâ' 3MS (adsız; söz içi; yerme fiili — 9. kelime); muhatap 2MP (adsız; söz içi; 'xaleftumûnî', 'e-'aciltum' — 10. ve 13. kelime); konuşan 1S eki (adsız; söz içi; 'xaleftumûnî', 'ba'dî' — 10. ve 12. kelime); muhatap 2MP eki (adsız; söz içi; 'rabbikum' — 15. kelime); "
          "'ve elqâ', 've exaze', 'yecurruhû' 3MS (adsız; gönderge 'mûsâ' 3. kelime — 16., 18. ve 21. kelime); 'exîhi', 'yecurruhû', 'ileyh' 3MS eki (adsız; gönderge 'mûsâ' 3. kelime ve 'exîhi' 20. kelime — 20., 21. ve 22. kelime); 'qâle' 3MS (adsız; gönderge 'exîhi' 20. kelime, 23. kelime); "
          "konuşan 1S eki (adsız; söz içi; 'umme', 'stad'afûnî', 'yaqtulûnenî', 'biye', 'tec'alnî' — 25., 28., 30., 33. ve 36. kelime); 'stad'afûnî', 've kâdû', 'yaqtulûnenî' 3MP (adsız; söz içi; gönderge 'l-qavme' 27. kelime — 28., 29. ve 30. kelime); 'tuşmit' 3FS (adsız; söz içi; morph etiketi — muhatap 2MS okunur, 32. kelime); muhatap 2MS (adsız; söz içi; 'tec'alnî' — 36. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 147
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[148] = blok(148, "ve'ttexaze qavmu mûsâ min ba'dihî min huliyyihim 'iclen ceseden lehû xuvârun e-lem yerev ennehû lâ yukellimuhum ve lâ yehdîhim sebîlen ittexazûhu ve kânû zâlimîn",
 "'ve' + PERF 3MS VIII. bab + 'qavm' + özel ad 'mûsâ' + 'min' + 'ba'd' + 3MS + 'min' + çoğul 'huliyy' + 3MP + nekre ''icl' + nekre 'cesed' + 'li' + 3MS + nekre masdar 'xuvâr' + 'e' + 'lem' + IMPF 3MP I. bab + 'enne' + 3MS + 'lâ' + IMPF 3MS II. bab + 3MP + 've' + 'lâ' + IMPF 3MS I. bab + 3MP + nekre 'sebîl' + PERF 3MP VIII. bab + 3MS + 've' + PERF 3MP I. bab + çoğul etken ortaç 'zâlim'",
 "ölçüm edim soru, kip INTG 1 · NEG 3; 3MP 9 · 3MS 7; bab I. bab ×3 · II. bab ×1 · VIII. bab ×2",
 "Ölçüm INTG 1: 'e-lem' (12. kelime; 'e'); NEG 3: 'e-lem' (12. kelime; 'lem'), 'lâ' (15. kelime), 've lâ' (17. kelime; 'lâ'); 've'ttexaze' (1.) kelimesindeki 've' REM; 'ennehû' (14.) ACC; 've lâ' (17.) kelimesindeki 've' CONJ; 've kânû' (21.) kelimesindeki 've' CIRC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=22 (n z=1,02); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:147 ن → 7:148 ن); ölçüm '{{simetri \\[4, 3, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 98 → harf3 88, isaret 10}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أخذ ×2 ('ttexaze' 1. / 'ttexazûhu' 20. kelime) (okuma). ",
 cumle(say('say 7:148 1-11', "ve'ttexaze qavmu mûsâ min ba'dihî min huliyyihim 'iclen ceseden lehû xuvârun", True), say('say 7:148 8-11', "'iclen ceseden lehû xuvârun", True), say('dizi 7 148 8 11', "'icl cesed _ xuvâr"), say('say 7:148 12-19', "e-lem yerev ennehû lâ yukellimuhum ve lâ yehdîhim sebîlen", True), say('say 7:148 20-22', "ittexazûhu ve kânû zâlimîn", True)),
 "Ölçüm xref 20:88 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + izafet + özel ad + 'min' + izafet + 'min' + izafet + nekre + nekre + 'li' + zamir + nekre + 'e' + 'lem' + IMPF + 'enne' + 'lâ' + IMPF + 've' + 'lâ' + IMPF + nekre + PERF + 've' + PERF + çoğul", "soru; INTG ('e-lem' 12. kelime), NEG ('e-lem' 12., 'lâ' 15. ve 've lâ' 17. kelime)", "20:88 eşi, أخذ ×2", "3MP 9 · 3MS 7, sahset ['3'], iltifât 0",
 "aktör adlı 'mûsâ' (3. kelime; ölçüm rol mecrur)", "Mûsâ'nın kavminin onun ardından süs eşyalarından böğüren bir buzağı heykeli edinişi; konuşmayan ve yol göstermeyen buzağıyı zalim olarak edinişleri", "—",
 "bölüm açılışı; şahıs geçişi yok (ayetler arası); edim geçişi soru → soru (ayetler arası)")
D[149] = blok(149, "ve lemmâ suqita fî eydîhim ve raev ennehum qad dallû qâlû le-in lem yerhamnâ rabbunâ ve yağfir lenâ le-nekûnenne mine'l-xâsirîn",
 "'ve' + 'lemmâ' + PERF 3MS I. bab edilgen + 'fî' + çoğul 'yed' + 3MP + 've' + PERF 3MP I. bab + 'enne' + 3MP + 'qad' + PERF 3MP I. bab + PERF 3MP I. bab + 'le' + 'in' + 'lem' + IMPF 3MS I. bab + 1P + 'rabb' + 1P + 've' + IMPF 3MS I. bab + 'li' + 1P + 'le' + IMPF 1P I. bab + 'n' + 'min' + belirli çoğul etken ortaç 'xâsir'",
 "ölçüm edim şart, kip CERT 1 · COND 1 · EMPH 3 · NEG 1; 1P 4 · 3MP 8 · 3MS 3; bab I. bab ×7",
 "Ölçüm CERT 1: 'qad' (7. kelime); COND 1: 'le-in' (10. kelime; 'in'); EMPH 3: 'le-in' (10. kelime; 'le'), 'le-nekûnenne' (16. kelime; 'le' ve 'n'); NEG 1: 'lem' (11. kelime); 've lemmâ' (1.) kelimesindeki 've' REM ve 'lemmâ' T; 've raev' (5.) kelimesindeki 've' CONJ; 'ennehum' (6.) ACC; 've yağfir' (14.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok; Rab 13. sırada (ölçüm rab z=0,86); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=18 (n z=0,59); ölçüm '{{EDİLGEN 1/7 fiil, pas z=0,48}}' — satır aynen; ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:148 ن → 7:149 ن); ölçüm '{{simetri \\[3, 1, 15, 1\\]}}' — satır aynen; ölçüm '{{harf 76 → harf3 73, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:149 1-8', "ve lemmâ suqita fî eydîhim ve raev ennehum qad dallû", True), say('say 7:149 10-18', "le-in lem yerhamnâ rabbunâ ve yağfir lenâ le-nekûnenne mine'l-xâsirîn", True), say('say 7:149 16-18', "le-nekûnenne mine'l-xâsirîn", True), say('dizi 7 149 16 18', "kâne min xâsir")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'kâne min xâsir' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lemmâ' + PERF + 'fî' + izafet + 've' + PERF + 'enne' + 'qad' + PERF + PERF + 'le' + 'in' + 'lem' + IMPF + izafet + 've' + IMPF + 'li' + zamir + 'le' + IMPF + 'min' + belirli", "şart; CERT ('qad' 7. kelime), COND ('le-in' 10. kelime), EMPH ('le-in' 10., 'le-nekûnenne' 16. kelime), NEG ('lem' 11. kelime)", "—", "1P 4 · 3MP 8 · 3MS 3, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "buzağıyı edinenlerin pişmanlığa düşüp saptıklarını görmesi; Rabbin merhameti ve bağışı olmazsa ziyana uğrayacaklarını söyleyişleri", "'le-in lem yerhamnâ rabbunâ ve yağfir lenâ le-nekûnenne mine'l-xâsirîn' (söz içi, 10-18. kelime)",
 "söz açılır (10. kelime); söz kapanır (18. kelime, ayet içi); şart → cevap (ayet içi; COND 'in' 10. kelime: 'lem yerhamnâ rabbunâ' / 'le-nekûnenne' (16. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi soru → şart (ayetler arası)", b="B3 'eydîhim' (4. kelime).")
D[150] = blok(150, "ve lemmâ raca'a mûsâ ilâ qavmihî ğadbâne esifen qâle bi'semâ xaleftumûnî min ba'dî e-'aciltum emra rabbikum ve elqâ'l-elvâha ve exaze bi-ra'si exîhi yecurruhû ileyh qâle'bne umme inne'l-qavme'stad'afûnî ve kâdû yaqtulûnenî fe-lâ tuşmit biye'l-a'dâ'e ve lâ tec'alnî ma'a'l-qavmi'z-zâlimîn",
 "'ve' + 'lemmâ' + PERF 3MS I. bab + özel ad 'mûsâ' + 'ilâ' + 'qavm' + 3MS + 'ğadbân' + nekre 'esif' + PERF 3MS I. bab + PERF 3MS I. bab + 'mâ' + PERF 2MP I. bab + 2MP + 1S + 'min' + 'ba'd' + 1S + 'e' + PERF 2MP I. bab + 2MP + 'emr' + 'rabb' + 2MP + 've' + PERF 3MS IV. bab + belirli çoğul 'levh' + 've' + PERF 3MS I. bab + 'bi' + 're's' + 'ax' + 3MS + IMPF 3MS I. bab + 3MS + 'ilâ' + 3MS + PERF 3MS I. bab + 'ibn' + 'umm' + 1S + 'inne' + belirli 'qavm' + PERF 3MP X. bab + 3MP + 1S + 've' + PERF 3MP I. bab + 3MP + IMPF 3MP I. bab + 3MP + 1S + 'fe' + 'lâ' + IMPF 3FS IV. bab + 'bi' + 1S + belirli çoğul ''aduvv' + 've' + 'lâ' + IMPF 2MS I. bab + 1S + 'ma'a' + belirli 'qavm' + belirli çoğul etken ortaç 'zâlim'",
 "ölçüm edim soru, yasak, kip INTG 1 · NEG 1 · PRO 1; 1S 7 · 2MP 5 · 2MS 1 · 3FS 1 · 3MP 6 · 3MS 11; bab I. bab ×11 · IV. bab ×2 · X. bab ×1",
 "Ölçüm INTG 1: 'e-'aciltum' (13. kelime; 'e'); NEG 1: 've lâ' (35. kelime; 'lâ'); PRO 1: 'fe-lâ' (31. kelime; 'lâ'); ölçüm biçim NEHY; 've lemmâ' (1.) kelimesindeki 've' CONJ ve 'lemmâ' T; 'bi'semâ' (9.) kelimesindeki 'mâ' REL; 've elqâ' (16.) ve 've exaze' (18.) kelimelerindeki 've' CONJ; 'inne' (26.) ACC; 've kâdû' (29.) kelimesindeki 've' CONJ; 'fe-lâ' (31.) kelimesindeki 'fe' REM; 'ma'a' (37.) LOC (okuma). ",
 "Lafız yok; Rab 15. sırada (ölçüm rab z=0,22); esmâ yok (ölçüm); ölçüm '{{" + _AK3 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=6,79; eşiği geçen öbür ölçüler: n z=2,82); ölçüm '{{HAPAKS: جرر \\*\\(çekme, sürükleme \\(yecurru; korpusta 1\\)\\)\\*, شمت \\*\\(düşmanı sevindirme \\(tuşmit; korpusta 1\\)\\)\\* — hapaks z=6,79}}' — satır aynen (yeni kök karşılıkları 'çek-' ve 'sevindir-'); n=39 (n z=2,82); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:149 ن → 7:150 ن); ölçüm '{{simetri \\[3, 1, 31, 1\\]}}' — satır aynen; ölçüm '{{harf 178 → harf3 170, isaret 8}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) قول ×2 ('qâle' 8. / 'qâle' 23. kelime); قوم ×3 ('qavmihî' 5. / 'l-qavme' 27. / 'l-qavmi' 38. kelime) (okuma). ",
 cumle(say('say 7:150 1-7', "ve lemmâ raca'a mûsâ ilâ qavmihî ğadbâne esifen", True), say('say 7:150 3-7', "mûsâ ilâ qavmihî ğadbâne esifen", True), say('dizi 7 150 2 7', "raca'a mûsâ ilâ qavm ğadbân esif"), say('dizi 7 150 2 8', "raca'a mûsâ ilâ qavm ğadbân esif qâle"), say('say 7:150 9-12', "bi'semâ xaleftumûnî min ba'dî", True), say('say 7:150 10-12', "xaleftumûnî min ba'dî", True), say('dizi 7 150 10 12', "xalefe min ba'd"), say('say 7:150 13-15', "e-'aciltum emra rabbikum", True))
 + ' ' + cumle(say('say 7:150 16-17', "ve elqâ'l-elvâha", True), say('say 7:150 18-22', "ve exaze bi-ra'si exîhi yecurruhû ileyh", True), say('say 7:150 24-25', "bne umme", True), say('say 7:150 26-30', "inne'l-qavme'stad'afûnî ve kâdû yaqtulûnenî", True), say('say 7:150 31-34', "fe-lâ tuşmit biye'l-a'dâ'e", True), say('say 7:150 35-39', "ve lâ tec'alnî ma'a'l-qavmi'z-zâlimîn", True), say('dizi 7 150 35 39', "lâ ce'ale ma'a qavm zâlim")),
 "Ölçüm xref 7:47 (basılmış), 23:94 (basılmış), 20:86 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıpları: 'lâ ce'ale ma'a qavm zâlim' süzgeç GEÇER, 'xalefe min ba'd' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lemmâ' + PERF + özel ad + 'ilâ' + izafet + nekre + PERF + PERF + 'mâ' + PERF + 'min' + izafet + 'e' + PERF + izafet + izafet + 've' + PERF + belirli + 've' + PERF + 'bi' + izafet + izafet + IMPF + 'ilâ' + PERF + izafet + izafet + 'inne' + belirli + PERF + 've' + PERF + IMPF + 'fe' + 'lâ' + IMPF + 'bi' + belirli + 've' + 'lâ' + IMPF + 'ma'a' + belirli + belirli", "soru, yasak; INTG ('e-'aciltum' 13. kelime), NEG ('ve lâ' 35. kelime), PRO ('fe-lâ' 31. kelime)", "20:86 eşi, قول ×2, قوم ×3", "1S 7 · 2MP 5 · 2MS 1 · 3FS 1 · 3MP 6 · 3MS 11, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (3. kelime; ölçüm rol fail)", "Mûsâ'nın öfkeli ve üzgün dönüşü ve kavmini kınayışı; levhaları atışı, kardeşinin başını yakalayıp çekişi; Hârûn'un kavmin onu zayıf sayıp öldürmeye yaklaştığını söyleyip düşmanları sevindirmemesini ve onu zalimlerle beraber kılmamasını isteyişi", "'bi'semâ xaleftumûnî min ba'dî e-'aciltum emra rabbikum' (söz içi, 9-15. kelime); 'bne umme inne'l-qavme'stad'afûnî ve kâdû yaqtulûnenî fe-lâ tuşmit biye'l-a'dâ'e ve lâ tec'alnî ma'a'l-qavmi'z-zâlimîn' (söz içi, 24-39. kelime)",
 "söz açılır (9. kelime); söz kapanır (15. kelime, ayet içi); söz açılır (24. kelime); söz kapanır (39. kelime, ayet içi); muhatap 2MP (ayet içi, 'xaleftumûnî' 10. kelime); muhatap geçişi 2MP → 2MS (ayet içi, 'xaleftumûnî' / 'tec'alnî'); şahıs geçişi yok (ayetler arası); edim geçişi şart → soru, yasak (ayetler arası)")
out = ['# ── blok 7:148-150 (2026-11-30) ──', 'MEAL38 = {']
for n in range(148, 151):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M38 = {']
for n in range(148, 151):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL38); M.update(M38)']
open('/home/claude/yamalar/metin_7_148_150.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
