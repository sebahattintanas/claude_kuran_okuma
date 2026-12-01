# sûre 7 blok 42 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b42/say2.txt'
os.environ['OLC'] = '/home/claude/b42/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b42')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Ümmî elçi; on iki oymak' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0))
_AK2 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[1]).group(0))
_AK3 = _esc(re.search(r'aktör: adsız `karye` 6\. sırada', _OL[2]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[159] = ("'yehdûne', 'ya'dilûn' 3MP (adsız; tartışmalı; cins ve sayı uyumsuz; gönderge 'ummetun' 4. kelime — 5. ve 8. kelime); 've bihî' 3MS eki (adsız; gönderge 'l-haqqi' 6. kelime, 7. kelime)")
T[160] = ("konuşan 1P (adsız; 've qatta'nâhumu', 've evhaynâ', 've zallelnâ', 've enzelnâ', 'razaqnâkum' — 1., 6., 26., 29. ve 37. kelime); konuşan 1P eki (adsız; 'zalemûnâ' — 39. kelime); 've qatta'nâhumu' 3MP eki (adsız; gönderge 7:159 2. kelime, 1. kelime); 'stesqâhu' 3MS (fiil uyumu; 10. kelime — fail 11. kelime); 'stesqâhu', 'qavmuhû' 3MS eki (adsız; gönderge 'mûsâ' 8. kelime — 10. ve 11. kelime); "
          "muhatap 2MS (adsız; 'drib' — 13. kelime); muhatap 2MS eki (adsız; ''asâke' — 14. kelime); 'fe'nbeceset' 3FS (adsız; gönderge ''aynen' 20. kelime, 16. kelime); 'minhu' 3MS eki (adsız; gönderge 'l-hacere' 15. kelime, 17. kelime); ''alime' 3MS (fiil uyumu; 22. kelime — fail 23. kelime); 'meşrabehum' 3MP eki (adsız; gönderge 'unâsin' 24. kelime, 25. kelime); ''aleyhimu' 3MP eki (adsız; gönderge 7:159 2. kelime — 27. ve 30. kelime); "
          "muhatap 2MP (adsız; 'kulû' — 33. kelime); muhatap 2MP eki (adsız; 'razaqnâkum' — 37. kelime); 'zalemûnâ', 'kânû', 'yazlimûn' 3MP (adsız; gönderge 7:159 2. kelime — 39., 41. ve 43. kelime); 'enfusehum' 3MP eki (adsız; gönderge 7:159 2. kelime, 42. kelime)")
T[161] = ("'qîle' 3MS faili (adsız; edilgen, 2. kelime; nâib fâil ardındaki söz); 'lehumu' 3MP eki (adsız; gönderge 7:159 2. kelime, 3. kelime); muhatap 2MP (adsız; söz içi; 'skunû', 've kulû', 'şi'tum', 've qûlû', 've'dxulu' — 4., 7., 10., 11. ve 13. kelime); muhatap 2MP eki (adsız; söz içi; 'lekum', 'xatî'âtikum' — 17. ve 18. kelime); "
          "'minhâ' 3FS eki (adsız; söz içi; gönderge 'l-qaryete' 6. kelime, 8. kelime); konuşan 1P (adsız; söz içi; 'nağfir', 'se-nezîdu' — 16. ve 19. kelime)")
T[162] = ("'fe-beddele' 3MS (adsız; tartışmalı; sayı uyumsuz; ileri; gönderge 'llezîne' 2. kelime, 1. kelime); 'zalemû' 3MP (adsız; gönderge 'llezîne' 2. kelime, 3. kelime); 'minhum', 'lehum' 3MP eki (adsız; gönderge 7:159 2. kelime — 4. ve 9. kelime); 'qîle' 3MS faili (adsız; edilgen, 8. kelime; nâib fâil 'llezî' 7. kelime — gönderge 'qavlen' 5. kelime); "
          "konuşan 1P (adsız; 'fe-erselnâ' — 10. kelime); ''aleyhim' 3MP eki (adsız; tartışmalı; gönderge 'llezîne' 2. kelime, 11. kelime); 'kânû', 'yazlimûn' 3MP (adsız; gönderge 'llezîne' 2. kelime — 16. ve 17. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 158
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[159] = blok(159, "ve min qavmi mûsâ ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn",
 "'ve' + 'min' + 'qavm' + özel ad 'mûsâ' + nekre 'umme' + IMPF 3MP I. bab + 'bi' + belirli 'haqq' + 've' + 'bi' + zamir + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 3MP 4 · 3MS 1; bab I. bab ×2",
 "Ölçüm kip yok; 've min' (1.) kelimesindeki 've' REM; 've bihî' (7.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=8 (n z=-0,47); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:158 ن → 7:159 ن); ölçüm '{{harf 34 → harf3 32, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:159 1-8', "ve min qavmi mûsâ ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn", True), say('say 7:159 4-8', "ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn", True), say('dizi 7 159 4 8', "umme hedâ haqq _ 'adele")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'umme hedâ haqq _ 'adele' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'min' + izafet + özel ad + nekre + IMPF + 'bi' + belirli + 've' + 'bi' + zamir + IMPF", "haber; kip yok", "—", "3MP 4 · 3MS 1, sahset ['3'], iltifât 0",
 "aktör adlı 'mûsâ' (3. kelime; ölçüm rol mecrur)", "Mûsâ'nın kavminden hakla ileten ve onunla adaletle davranan bir ümmetin varlığı", "—",
 "şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, nida → haber (ayetler arası)")
D[160] = blok(160, "ve qatta'nâhumu'snetey 'aşrete esbâten umemen ve evhaynâ ilâ mûsâ izi'stesqâhu qavmuhû eni'drib bi-'asâke'l-hacere fe'nbeceset minhu'snetâ 'aşrete 'aynen qad 'alime kullu unâsin meşrabehum ve zallelnâ 'aleyhimu'l-ğamâme ve enzelnâ 'aleyhimu'l-menne ve's-selvâ kulû min tayyibâti mâ razaqnâkum ve mâ zalemûnâ ve lâkin kânû enfusehum yazlimûn",
 "'ve' + PERF 1P II. bab + 3MP + sayı 'isneteyn' + sayı ''aşre' + nekre çoğul 'esbât' + nekre çoğul 'umme' + 've' + PERF 1P IV. bab + 'ilâ' + özel ad 'mûsâ' + 'iz' + PERF 3MS X. bab + 3MS + 'qavm' + 3MS + 'en' + IMPV 2MS I. bab + 'bi' + ''asâ' + 2MS + belirli 'hacer' + 'fe' + PERF 3FS VII. bab + 'min' + 3MS + sayı 'isneteyn' + sayı ''aşre' + nekre ''ayn' + 'qad' + PERF 3MS I. bab + 'kull' + nekre çoğul 'insân' + 'meşrab' + 3MP + 've' + PERF 1P II. bab + ''alâ' + 3MP + belirli 'ğamâm' + 've' + PERF 1P IV. bab + ''alâ' + 3MP + belirli 'menn' + 've' + belirli 'selvâ' + IMPV 2MP I. bab + 'min' + çoğul 'tayyibe' + 'mâ' + PERF 1P I. bab + 2MP + 've' + 'mâ' + PERF 3MP I. bab + 1P + 've' + 'lâkin' + PERF 3MP I. bab + çoğul 'nefs' + 3MP + IMPF 3MP I. bab",
 "ölçüm edim emir, kip CERT 1 · IMPV 2 · NEG 1; 1P 11 · 2MP 3 · 2MS 2 · 3FS 1 · 3MP 11 · 3MS 5; bab I. bab ×7 · II. bab ×2 · IV. bab ×2 · VII. bab ×1 · X. bab ×1",
 "Ölçüm CERT 1: 'qad' (21. kelime); IMPV 2: 'drib' (13. kelime), 'kulû' (33. kelime); NEG 1: 've mâ' (38. kelime; 'mâ'); 've qatta'nâhumu' (1.) kelimesindeki 've' REM; 've evhaynâ' (6.), 've zallelnâ' (26.), 've enzelnâ' (29.) ve 've's-selvâ' (32.) kelimelerindeki 've' CONJ; 'iz' (9.) T; 'en' (12.) SUB; 'fe'nbeceset' (16.) kelimesindeki 'fe' CAUS; 'mâ' (36.) REL; 've mâ' (38.) ve 've lâkin' (40.) kelimelerindeki 've' REM; 'lâkin' (40.) AMD (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK2 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); ölçüm '{{sayı işareti اثْنَتَيْن, عَشْرَة, اثْنَتَيْن, عَشْرَة}}' — satır aynen; ölçüm '{{HAPAKS: بجس \\*\\(fışkırma, kaynayıp akma \\(inbecese; korpusta 1\\)\\)\\* — hapaks z=3,28}}' — satır aynen (yeni kök karşılığı 'fışkır-'); n=43 (n z=3,25); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:159 ن → 7:160 ن); ölçüm '{{simetri \\[3, 2, 18, 1\\]}}' — satır aynen; ölçüm '{{harf 209 → harf3 196, isaret 13}}' — satır aynen; ölçüm '{{dış düğüm 4}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ثني ×2 ('snetey' 2. / 'snetâ' 18. kelime); ظلم ×2 ('zalemûnâ' 39. / 'yazlimûn' 43. kelime); عشر ×2 (''aşrete' 3. / ''aşrete' 19. kelime) (okuma). ",
 cumle(say('say 7:160 1-5', "ve qatta'nâhumu'snetey 'aşrete esbâten umemen", True), say('say 7:160 6-15', "ve evhaynâ ilâ mûsâ izi'stesqâhu qavmuhû eni'drib bi-'asâke'l-hacere", True), say('say 7:160 6-8', "ve evhaynâ ilâ mûsâ", True), say('dizi 7 160 6 8', "evhâ ilâ mûsâ"), say('say 7:160 16-20', "fe'nbeceset minhu'snetâ 'aşrete 'aynen", True), say('say 7:160 21-25', "qad 'alime kullu unâsin meşrabehum", True), say('say 7:160 26-32', "ve zallelnâ 'aleyhimu'l-ğamâme ve enzelnâ 'aleyhimu'l-menne ve's-selvâ", True))
 + ' ' + cumle(say('say 7:160 31-43', "l-menne ve's-selvâ kulû min tayyibâti mâ razaqnâkum ve mâ zalemûnâ ve lâkin kânû enfusehum yazlimûn", True), say('dizi 7 160 31 43', "menn selvâ ekele min tayyibe mâ razaqa mâ zaleme lâkin kâne nefs zaleme"), say('dizi 7 160 26 43', "zallel 'alâ ğamâm enzele 'alâ menn selvâ ekele min tayyibe mâ razaqa mâ zaleme lâkin kâne nefs zaleme"), say('say 7:160 33-37', "kulû min tayyibâti mâ razaqnâkum", True), say('dizi 7 160 33 37', "ekele min tayyibe mâ razaqa"), say('say 7:160 38-43', "ve mâ zalemûnâ ve lâkin kânû enfusehum yazlimûn", True)),
 "Ölçüm xref 2:57 (emsal olarak basıldı), 2:60 (basılmış), 2:172 (emsal olarak basıldı), 20:81 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'evhâ ilâ mûsâ' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + sayı + sayı + nekre + nekre + 've' + PERF + 'ilâ' + özel ad + 'iz' + PERF + izafet + 'en' + IMPV + 'bi' + izafet + belirli + 'fe' + PERF + 'min' + sayı + sayı + nekre + 'qad' + PERF + izafet + nekre + izafet + 've' + PERF + ''alâ' + belirli + 've' + PERF + ''alâ' + belirli + 've' + belirli + IMPV + 'min' + izafet + 'mâ' + PERF + 've' + 'mâ' + PERF + 've' + 'lâkin' + PERF + izafet + IMPF", "emir; CERT ('qad' 21. kelime), IMPV ('drib' 13. ve 'kulû' 33. kelime), NEG ('mâ' 38. kelime)", "2:57, 2:172 ve 20:81 eşi, ثني ×2, ظلم ×2, عشر ×2", "1P 11 · 2MP 3 · 2MS 2 · 3FS 1 · 3MP 11 · 3MS 5, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (8. kelime; ölçüm rol mecrur)", "kavmin on iki oymak hâlinde ümmetlere ayrılışı; Mûsâ'ya asasıyla taşa vurmasının vahyedilişi ve on iki pınarın fışkırışı; bulutun gölge yapılışı, kudret helvası ve bıldırcının indirilişi; onların kendilerine zulmedişi", "—",
 "muhatap 2MS (ayet içi, 'drib' 13. kelime — vahiy içeriği); cevap edatı kapsam dışı (morph CAUS 'fe'nbeceset' 16. kelime — sebebiyye); muhatap geçişi 2MS → 2MP (ayet içi, 'kulû' 33. kelime); şahıs sayısında toplam farkı (1P 11 · 3. şahıs 17 — kelime başına 6 / 13; ölçüm baskın 1); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi haber → emir (ayetler arası)", b="B1 'unâsin' (24. kelime); B3 ''aynen' (20. kelime).")
D[161] = blok(161, "ve iz qîle lehumu'skunû hâzihi'l-qaryete ve kulû minhâ haysu şi'tum ve qûlû hittatun ve'dxulu'l-bâbe succeden nağfir lekum xatî'âtikum se-nezîdu'l-muhsinîn",
 "'ve' + 'iz' + edilgen PERF 3MS I. bab + 'li' + zamir + IMPV 2MP I. bab + 'hâ' + 'zâ' + belirli 'qarye' + 've' + IMPV 2MP I. bab + 'min' + 3FS + 'haysu' + PERF 2MP I. bab + 've' + IMPV 2MP I. bab + nekre 'hitta' + 've' + IMPV 2MP I. bab + belirli 'bâb' + nekre çoğul etken ortaç 'sâcid' + IMPF 1P I. bab + 'li' + zamir + çoğul 'xatî'e' + 2MP + 'se' + IMPF 1P I. bab + belirli çoğul etken ortaç 'muhsin'",
 "ölçüm edim emir, kip FUT 1 · IMPV 4; 1P 2 · 2MP 12 · 3FS 1 · 3MP 1 · 3MS 1; bab I. bab ×8",
 "Ölçüm FUT 1: 'se-nezîdu' (19. kelime; 'se'); IMPV 4: 'skunû' (4. kelime), 've kulû' (7. kelime; 'kulû'), 've qûlû' (11. kelime; 'qûlû'), 've'dxulu' (13. kelime; 'dxulu'); ölçüm biçim DIKKAT; 've iz' (1.) kelimesindeki 've' CONJ ve 'iz' T; 've kulû' (7.), 've qûlû' (11.) ve 've'dxulu' (13.) kelimelerindeki 've' CONJ; 'hâzihi' (5.) ATT + DEM; 'haysu' (9.) LOC; 'nağfir' (16.) JUS (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK3 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=20 (n z=0,81); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:160 ن → 7:161 ن); ölçüm '{{harf 99 → harf3 92, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen; ölçüm '{{EDİLGEN 1/8 fiil, pas z=0,38}}' — satır aynen ('qîle' 2. kelime).",
 "Kök ikilemesi (ölçüm) قول ×2 ('qîle' 2. / 've qûlû' 11. kelime) (okuma). ",
 cumle(say('say 7:161 1-3', "ve iz qîle lehumu", True), say('say 7:161 2-3', "qîle lehumu", True), say('say 7:161 4-6', "skunû hâzihi'l-qaryete", True), say('say 7:161 5-6', "hâzihi'l-qaryete", True), say('dizi 7 161 5 6', "zâ qarye"), say('dizi 7 161 2 3', "qâle _"), say('dizi 7 161 5 10', "zâ qarye ekele min haysu şâ'e"), say('say 7:161 7-10', "ve kulû minhâ haysu şi'tum", True), say('say 7:161 11-12', "ve qûlû hittatun", True), say('say 7:161 13-15', "ve'dxulu'l-bâbe succeden", True), say('dizi 7 161 13 15', "daxale bâb sâcid"))
 + ' ' + cumle(say('say 7:161 14-15', "l-bâbe succeden", True), say('dizi 7 161 14 15', "bâb sâcid"), say('say 7:161 16-18', "nağfir lekum xatî'âtikum", True), say('say 7:161 19-20 --on', "se-nezîdu'l-muhsinîn", True)),
 "Ölçüm xref 2:58 (emsal olarak basıldı), 4:154 (emsal olarak basıldı), 7:19 (basılmış).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + PERF + 'li' + zamir + IMPV + 'hâ' + 'zâ' + belirli + 've' + IMPV + 'min' + 'haysu' + PERF + 've' + IMPV + nekre + 've' + IMPV + belirli + nekre + IMPF + 'li' + zamir + izafet + 'se' + IMPF + belirli", "emir; FUT ('se-nezîdu' 19. kelime), IMPV ('skunû' 4., 've kulû' 7., 've qûlû' 11. ve 've'dxulu' 13. kelime)", "2:58, 4:154, 2:59 ve 29:34 eşi, قول ×2", "1P 2 · 2MP 12 · 3FS 1 · 3MP 1 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör adsız 'l-qaryete' (6. kelime)", "şehre yerleşme, dilenen yerden yeme, af deyip kapıdan secde ederek girme buyruğu; hataların bağışlanması ve iyilik edenlere fazlasının verilmesi vaadi", "'skunû hâzihi'l-qaryete ve kulû minhâ haysu şi'tum ve qûlû hittatun ve'dxulu'l-bâbe succeden nağfir lekum xatî'âtikum se-nezîdu'l-muhsinîn' (söz içi, 4-20. kelime)",
 "edilgen 'qîle' (2. kelime); söz açılır (4. kelime); söz kapanır (20. kelime, ayet içi); şahıs geçişi 1 → 2 (ayetler arası); edim geçişi emir → emir (ayetler arası)")
D[162] = blok(162, "fe-beddele'llezîne zalemû minhum qavlen ğayra'llezî qîle lehum fe-erselnâ 'aleyhim riczen mine's-semâ'i bimâ kânû yazlimûn",
 "'fe' + PERF 3MS II. bab + 'llezî' + PERF 3MP I. bab + 'min' + 3MP + nekre masdar 'qavl' + 'ğayr' + 'llezî' + edilgen PERF 3MS I. bab + 'li' + zamir + 'fe' + PERF 1P IV. bab + ''alâ' + 3MP + nekre 'ricz' + 'min' + belirli 'semâ'' + 'bi' + 'mâ' + PERF 3MP I. bab + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 1P 2 · 3MP 9 · 3MS 2; bab I. bab ×4 · II. bab ×1 · IV. bab ×1",
 "Ölçüm kip yok; 'fe-beddele' (1.) ve 'fe-erselnâ' (10.) kelimelerindeki 'fe' REM; 'llezîne' (2.) ve 'llezî' (7.) REL; 'bimâ' (15.) kelimesindeki 'mâ' REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=17 (n z=0,49); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:161 ن → 7:162 ن); ölçüm '{{simetri \\[3, 2, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 76 → harf3 73, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm '{{EDİLGEN 1/6 fiil, pas z=0,62}}' — satır aynen ('qîle' 8. kelime).",
 "Kök ikilemesi (ölçüm) ظلم ×2 ('zalemû' 3. / 'yazlimûn' 17. kelime); قول ×2 ('qavlen' 5. / 'qîle' 8. kelime) (okuma). ",
 cumle(say('say 7:162 1-9', "fe-beddele'llezîne zalemû minhum qavlen ğayra'llezî qîle lehum", True), say('say 7:162 5-9', "qavlen ğayra'llezî qîle lehum", True), say('dizi 7 162 5 9', "qavl ğayr ellezî qâle _"), say('say 7:162 8-9', "qîle lehum", True), say('dizi 7 162 8 9', "qâle _"), say('say 7:162 10-17', "fe-erselnâ 'aleyhim riczen mine's-semâ'i bimâ kânû yazlimûn", True), say('say 7:162 12-16', "riczen mine's-semâ'i bimâ kânû", True), say('dizi 7 162 12 16', "ricz min semâ' mâ kâne")),
 "Ölçüm xref 2:59 (emsal olarak basıldı), 29:34 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + PERF + 'llezî' + PERF + 'min' + nekre + izafet + 'llezî' + PERF + 'li' + zamir + 'fe' + PERF + ''alâ' + nekre + 'min' + belirli + 'bi' + 'mâ' + PERF + IMPF", "haber; kip yok", "2:59 ve 29:34 eşi, ظلم ×2, قول ×2", "1P 2 · 3MP 9 · 3MS 2, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "zulmedenlerin kendilerine denilen sözü başka bir sözle değiştirişi; zulümleri sebebiyle üzerlerine gökten bela gönderilişi", "—",
 "bölüm kapanışı; edilgen 'qîle' (8. kelime); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir → haber (ayetler arası)", k="K1 's-semâ'i' (14. kelime).")
out = ['# ── blok 7:159-162 (2026-12-01) ──', 'MEAL42 = {']
for n in range(159, 163):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M42 = {']
for n in range(159, 163):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL42); M.update(M42)']
open('/home/claude/yamalar/metin_7_159_162.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
