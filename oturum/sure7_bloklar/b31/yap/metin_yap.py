# sûre 7 blok 31 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b31/say2.txt'
os.environ['OLC'] = '/home/claude/b31/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b31')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Mûsâ Firavun'a; asa ve el; sihirbazlar' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0))
_AK6 = _esc(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol mecrur\)', _OL[5]).group(0))
_AK7 = _esc(re.search(r'aktör: adlı .*?rol fail\+konusan\)', _OL[6]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[117] = ("konuşan 1P (adsız; 've evhaynâ' — 1. kelime); muhatap 2MS (adsız; 'elqi' — 5. kelime); muhatap 2MS eki (adsız; ''asâke' — 6. kelime); 'hiye' 3FS zamiri (adsız; cinsiyet farkı; gönderge ''asâke' 6. kelime, 8. kelime); 'telqafu' 3FS (adsız; cinsiyet farkı; gönderge ''asâke' 6. kelime, 9. kelime); 'ye'fikûn' 3MP (adsız; gönderge 7:113 2. kelime, 11. kelime)")
T[118] = ("'fe-veqa'a' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); 've batale' 3MS (fiil uyumu; 3. kelime — fail 4. kelime); 'kânû', 'ya'melûn' 3MP (adsız; gönderge 7:113 2. kelime — 5. ve 6. kelime)")
T[119] = ("'fe-ğulibû' 3MP (adsız; edilgen, naib-i faili zamir; gönderge 7:113 2. kelime, 1. kelime); 've'nqalebû' 3MP (adsız; gönderge 7:113 2. kelime, 3. kelime)")
T[120] = ("'ve ulqiye' 3MS (fiil uyumu; edilgen, naib-i faili 's-saharatu'; kırık çoğul; 1. kelime — fail 2. kelime)")
T[121] = ("'qâlû' 3MP (adsız; gönderge 7:120 2. kelime, 1. kelime); konuşan 1P (adsız; söz içi; 'âmennâ' — 2. kelime)")
T[122] = ("şahıs işareti yok (ölçüm)")
T[123] = ("'qâle' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); muhatap 2MP (adsız; söz içi; 'âmentum', 'mekertumûhu', 'li-tuxricû', 'ta'lemûn' — 3., 12., 15. ve 19. kelime); 'bihî' 3MS eki (adsız; söz içi; tartışmalı; gönderge 7:122 2. kelime, 4. kelime); konuşan 1S (adsız; söz içi; 'âzene' — 7. kelime); muhatap 2MP eki (adsız; söz içi; 'lekum' — 8. kelime); "
          "'mekertumûhu' 3MS eki (adsız; söz içi; gönderge 'le-mekrun' 11. kelime, 12. kelime); 'minhâ', 'ehlehâ' 3FS eki (adsız; söz içi; gönderge 'l-medîneti' 14. kelime — 16. ve 17. kelime)")
T[124] = ("konuşan 1S (adsız; söz içi; 'le-uqatti'anne', 'le-usallibennekum' — 1. ve 7. kelime); muhatap 2MP eki (adsız; söz içi; 'eydiyekum', 've erculekum', 'le-usallibennekum' — 2., 3. ve 7. kelime)")
T[125] = ("'qâlû' 3MP (adsız; gönderge 7:120 2. kelime, 1. kelime); konuşan 1P eki (adsız; söz içi; 'innâ', 'rabbinâ' — 2. ve 4. kelime)")
T[126] = ("muhatap 2MS (adsız; söz içi; 'tenqimu' — 2. kelime); konuşan 1P eki (adsız; söz içi; 'minnâ' — 3. kelime); konuşan 1P (adsız; söz içi; 'âmennâ' — 6. kelime); konuşan 1P eki (adsız; söz içi; 'rabbinâ', 'câ'etnâ', 'rabbenâ', ''aleynâ', 've teveffenâ' — 8., 10., 11., 13. ve 15. kelime); "
          "'câ'etnâ' 3FS (fiil uyumu; 10. kelime — fail 7. kelime); muhatap 2MS (adsız; söz içi; 'efriğ', 've teveffenâ' — 12. ve 15. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 116
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[117] = blok(117, "ve evhaynâ ilâ mûsâ en elqi 'asâke fe-izâ hiye telqafu mâ ye'fikûn",
 "'ve' + PERF 1P IV. bab + 1P + 'ilâ' + özel ad 'mûsâ' + 'en' + IMPV 2MS IV. bab + ''asâ' + 2MS + 'fe' + 'izâ' + 3FS + IMPF 3FS I. bab + 'mâ' + IMPF 3MP I. bab",
 "ölçüm edim emir, kip IMPV 1; 1P 2 · 2MS 2 · 3FS 2 · 3MP 2; bab I. bab ×2 · IV. bab ×2",
 "Ölçüm IMPV 1: 'elqi' (5. kelime); 've evhaynâ' (1.) kelimesindeki 've' CONJ; 'en' (4.) INT; 'fe-izâ' (7.) kelimesindeki 'fe' REM; 'fe-izâ' (7.) kelimesindeki 'izâ' SUR; 'mâ' (10.) REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:116 م → 7:117 ن); ölçüm '{{simetri \\[3, 2, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 43 → harf3 41, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "", cumle(say('say 7:117 1-6', "ve evhaynâ ilâ mûsâ en elqi 'asâke", True), say('say 7:117 1-3', "ve evhaynâ ilâ mûsâ", True), say('dizi 7 117 1 3', "evhâ ilâ mûsâ"))
 + ' ' + cumle(say('say 7:117 7-11', "fe-izâ hiye telqafu mâ ye'fikûn", True), say('dizi 7 117 7 11', "izâ _ telqafu mâ ufike")),
 "Ölçüm xref 26:45 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'evhâ ilâ mûsâ' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + 'ilâ' + özel ad + 'en' + IMPV + izafet + 'fe' + 'izâ' + zamir + IMPF + 'mâ' + IMPF", "emir; IMPV ('elqi' 5. kelime)", "26:45 eşi", "1P 2 · 2MS 2 · 3FS 2 · 3MP 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (3. kelime; ölçüm rol mecrur)", "Mûsâ'ya asasını atmasının vahyedilişi; asanın uydurulanı yutuşu", "—",
 "muhatap 2MS (ayet içi, 'elqi' 5. kelime — vahiy içeriği); şahıs sayısında toplam farkı (1P 2 · 3. şahıs 4 — kelime başına 1 / 3; ölçüm baskın 1); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi emir → emir (ayetler arası)")
D[118] = blok(118, "fe-veqa'a'l-haqqu ve batale mâ kânû ya'melûn",
 "'fe' + PERF 3MS I. bab + belirli 'haqq' + 've' + PERF 3MS I. bab + 'mâ' + PERF 3MP I. bab + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 3MP 4 · 3MS 2; bab I. bab ×4",
 "'fe-veqa'a' (1.) kelimesindeki 'fe' REM; 've batale' (3.) kelimesindeki 've' CONJ; 'mâ' (4.) REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=6 (n z=-0,68); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:117 ن → 7:118 ن); ölçüm '{{harf 26 → harf3 25, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "", cumle(say('say 7:118 1-2', "fe-veqa'a'l-haqqu", True), say('say 7:118 3-6', "ve batale mâ kânû ya'melûn", True), say('say 7:118 4-6', "mâ kânû ya'melûn", True), say('dizi 7 118 4 6', "mâ kâne 'amile")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'mâ kâne 'amile' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + PERF + belirli + 've' + PERF + 'mâ' + PERF + IMPF", "haber; kip yok", "—", "3MP 4 · 3MS 2, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "hakkın gerçekleşmesi; büyücülerin işlediklerinin boşa çıkışı", "—",
 "şahıs geçişi 1 → 3 (ayetler arası); edim geçişi emir → haber (ayetler arası)")
D[119] = blok(119, "fe-ğulibû hunâlike ve'nqalebû sâğirîn",
 "'fe' + PERF 3MP I. bab edilgen + 'hunâlike' + 've' + PERF 3MP VII. bab + çoğul etken ortaç 'sâğir'",
 "ölçüm edim haber, kip yok; 3MP 4; bab I. bab ×1 · VII. bab ×1",
 "'fe-ğulibû' (1.) kelimesindeki 'fe' REM; 'hunâlike' (2.) T ve ADDR; 've'nqalebû' (3.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak pas, z=2,52); n=4 (n z=-0,89); ölçüm '{{EDİLGEN 1/2 fiil, pas z=2,52}}' — satır aynen; ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:118 ن → 7:119 ن); ölçüm '{{harf 26 → harf3 24, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "", cumle(say('say 7:119 1-2', "fe-ğulibû hunâlike", True), say('say 7:119 3-4', "ve'nqalebû sâğirîn", True), say('dizi 7 119 3 4', "inqalebe sâğir")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + PERF + 'hunâlike' + 've' + PERF + çoğul", "haber; kip yok", "—", "3MP 4, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "büyücülerin orada yenilip aşağılanmış dönüşü", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)", b="B3 'nqalebû' (3. kelime).")
D[120] = blok(120, "ve ulqiye's-saharatu sâcidîn",
 "'ve' + PERF 3MS IV. bab edilgen + belirli çoğul etken ortaç 'sâhir' + çoğul etken ortaç 'sâcid'",
 "ölçüm edim haber, kip yok; 3MS 1; bab IV. bab ×1",
 "'ve ulqiye' (1.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak pas, z=5,38); n=3 (n z=-1,00); ölçüm '{{EDİLGEN 1/1 fiil, pas z=5,38}}' — satır aynen; ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:119 ن → 7:120 ن); ölçüm '{{harf 16 → harf3 16, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "", cumle(say('say 7:120 1-3', "ve ulqiye's-saharatu sâcidîn", True), say('dizi 7 120 1 3', "elqâ sâhir sâcid"), say('say 7:120 2-3', "s-saharatu sâcidîn", True)),
 "Ölçüm xref 20:70 (emsal olarak basıldı), 26:46 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + belirli + çoğul", "haber; kip yok", "26:46 eşi, 20:70 eşi", "3MS 1, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "büyücülerin secde ederek yere kapanışı", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[121] = blok(121, "qâlû âmennâ bi-rabbi'l-'âlemîn",
 "PERF 3MP I. bab + PERF 1P IV. bab + 1P + 'bi' + 'rabb' + belirli çoğul ''âlem'",
 "ölçüm edim haber, kip yok; 1P 2 · 3MP 2; bab I. bab ×1 · IV. bab ×1",
 "'bi-rabbi' (3.) kelimesindeki 'bi' P (okuma). ",
 "Allah lafzı yok; Rab 3. sırada (ölçüm rab z=5,01); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak rab, z=5,01); n=4 (n z=-0,89); ölçüm '{{fâsıla " + _F[4] + " → ن, N sınıfı}}' — satır aynen (7:120 ن → 7:121 ن); ölçüm '{{harf 21 → harf3 20, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm esit2 26:47 (oran 1,0000, kademe TAM).",
 "", cumle(say('say 7:121 2-4', "âmennâ bi-rabbi'l-'âlemîn", True), say('dizi 7 121 1 4', "qâle âmene rabb 'âlem"), say('say 7:121 2-3', "âmennâ bi-rabbi", True), say('dizi 7 121 1 3', "qâle âmene rabb")),
 "Ölçüm xref 20:70 (emsal olarak basıldı), 26:47 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + PERF + 'bi' + izafet + belirli", "haber; kip yok", "26:47 eşi, 20:70 eşi", "1P 2 · 3MP 2, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "büyücülerin âlemlerin Rabbine iman edişi", "'âmennâ bi-rabbi'l-'âlemîn' (söz içi, 2-4. kelime; ayet sonunda kapanmıyor)",
 "söz açılır (2. kelime); şahıs sayısında beraberlik (1P 2 · 3. şahıs 2 — ölçüm baskın 3); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[122] = blok(122, "rabbi mûsâ ve hârûn",
 "'rabb' + özel ad 'mûsâ' + 've' + özel ad 'hârûn'",
 "ölçüm edim haber, kip yok; şahıs işaret yok; bab yok",
 "'ve hârûn' (3.) kelimesindeki 've' CONJ (okuma). ",
 "Allah lafzı yok; Rab 1. sırada (ölçüm rab z=6,78); esmâ yok (ölçüm); ölçüm '{{" + _AK6 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak rab, z=6,78); n=3 (n z=-1,00); ölçüm '{{fâsıla " + _F[5] + " → ن, N sınıfı}}' — satır aynen (7:121 ن → 7:122 ن); ölçüm '{{harf 11 → harf3 11, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm esit2 okunmuş 1 ayet (kademe TAM).",
 "", cumle(say('say 7:122 1-3', "rabbi mûsâ ve hârûn", True), say('dizi 7 122 1 3', "rabb mûsâ hârûn")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "izafet + özel ad + 've' + özel ad", "haber; kip yok", "—", "şahıs işaret yok, sahset —, iltifât 0",
 "aktör adlı 'mûsâ' (2. kelime; ölçüm rol mecrur), 'hârûn' (3. kelime; ölçüm rol mecrur)", "imanın Mûsâ ile Hârûn'un Rabbine yönelişi", "söz sürüyor (7:121 2. kelimeden; 1-3. kelime)",
 "söz kapanır (3. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[123] = blok(123, "qâle fir'avnu âmentum bihî qable en âzene lekum inne hâzâ le-mekrun mekertumûhu fi'l-medîneti li-tuxricû minhâ ehlehâ fe-sevfe ta'lemûn",
 "PERF 3MS I. bab + özel ad 'fir'avn' + PERF 2MP IV. bab + 2MP + 'bi' + 3MS + 'qabl' + 'en' + IMPF 1S I. bab + 'li' + 2MP + 'inne' + 'hâ' + 'zâ' + 'le' + nekre 'mekr' + PERF 2MP I. bab + 2MP + 3MS + 'fî' + belirli 'medîne' + 'li' + IMPF 2MP IV. bab + 2MP + 'min' + 3FS + 'ehl' + 3FS + 'fe' + 'sevfe' + IMPF 2MP I. bab + 2MP",
 "ölçüm edim haber, kip EMPH 1 · FUT 1; 1S 1 · 2MP 9 · 3FS 2 · 3MS 3; bab I. bab ×4 · IV. bab ×2",
 "Ölçüm EMPH 1: 'le-mekrun' (11. kelime; 'le'); FUT 1: 'fe-sevfe' (18. kelime; 'sevfe'); ölçüm biçim DIKKAT; 'en' (6.) SUB; 'inne' (9.) ACC; 'hâzâ' (10.) ATT ve DEM; 'li-tuxricû' (15.) PRP; 'fe-sevfe' (18.) kelimesindeki 'fe' REM (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK7 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=19 (n z=0,70); ölçüm '{{fâsıla " + _F[6] + " → ن, N sınıfı}}' — satır aynen (7:122 ن → 7:123 ن); ölçüm '{{simetri \\[3, 2, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 84 → harf3 79, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) مكر ×2 ('le-mekrun' 11. / 'mekertumûhu' 12. kelime) (okuma). ",
 cumle(say('say 7:123 1-2', "qâle fir'avnu", True), say('say 7:123 3-8', "âmentum bihî qable en âzene lekum", True), say('dizi 7 123 3 8', "âmene _ qabl en ezine _"), say('say 7:123 5-8', "qable en âzene lekum", True))
 + ' ' + cumle(say('say 7:123 9-17', "inne hâzâ le-mekrun mekertumûhu fi'l-medîneti li-tuxricû minhâ ehlehâ", True), say('say 7:123 18-19', "fe-sevfe ta'lemûn", True)),
 "Ölçüm xref 20:71 (emsal olarak basıldı), 26:49 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + özel ad + PERF + 'bi' + 'qabl' + 'en' + IMPF + 'li' + 'inne' + 'hâ' + 'zâ' + 'le' + nekre + PERF + 'fî' + belirli + 'li' + IMPF + 'min' + izafet + 'fe' + 'sevfe' + IMPF", "haber; EMPH ('le-mekrun' 11. kelime), FUT ('fe-sevfe' 18. kelime)", "26:49 eşi, 20:71 eşi, مكر ×2", "1S 1 · 2MP 9 · 3FS 2 · 3MS 3, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'fir'avnu' (2. kelime; ölçüm rol fail+konusan)", "Firavun'un izinsiz imanı suçlaması; şehirdeki tuzak iddiası; tehdit", "'âmentum bihî qable en âzene lekum inne hâzâ le-mekrun mekertumûhu fi'l-medîneti li-tuxricû minhâ ehlehâ fe-sevfe ta'lemûn' (söz içi, 3-19. kelime; ayet sonunda kapanmıyor)",
 "söz açılır (3. kelime); şahıs sayısında toplam farkı (2MP 9 · 3. şahıs 5 — kelime başına 5 / 5; ölçüm baskın 2); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[124] = blok(124, "le-uqatti'anne eydiyekum ve erculekum min xilâfin summe le-usallibennekum ecma'în",
 "'le' + IMPF 1S II. bab + 'n' + çoğul 'yed' + 2MP + 've' + çoğul 'ricl' + 2MP + 'min' + nekre 'xilâf' + 'summe' + 'le' + IMPF 1S II. bab + 'n' + 2MP + çoğul 'ecma''",
 "ölçüm edim haber, kip EMPH 4; 1S 2 · 2MP 3; bab II. bab ×2",
 "Ölçüm EMPH 4: 'le-uqatti'anne' (1. kelime; 'le' ve 'n'), 'le-usallibennekum' (7. kelime; 'le' ve 'n'); 've erculekum' (3.) kelimesindeki 've' CONJ; 'summe' (6.) CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=8 (n z=-0,47); ölçüm '{{fâsıla " + _F[7] + " → ن, N sınıfı}}' — satır aynen (7:123 ن → 7:124 ن); ölçüm '{{harf 41 → harf3 40, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "", cumle(say('say 7:124 1-5', "le-uqatti'anne eydiyekum ve erculekum min xilâfin", True), say('dizi 7 124 1 5', "qatta'a yed ricl min xilâf"), say('say 7:124 2-5', "eydiyekum ve erculekum min xilâfin", True), say('say 7:124 3-5', "ve erculekum min xilâfin", True), say('say 7:124 6-8', "summe le-usallibennekum ecma'în", True)),
 "Ölçüm xref 20:71 (emsal olarak basıldı), 26:49 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'le' + IMPF + 'n' + izafet + 've' + izafet + 'min' + nekre + 'summe' + 'le' + IMPF + 'n' + çoğul", "haber; EMPH ('le-uqatti'anne' 1. kelime, 'le-usallibennekum' 7. kelime)", "26:49 eşi, 20:71 eşi", "1S 2 · 2MP 3, sahset ['1', '2'], iltifât 0",
 "aktör yok (ölçüm)", "Firavun'un el ve ayakları çaprazlama kesme ve asma tehdidi", "söz sürüyor (7:123 3. kelimeden; 1-8. kelime)",
 "söz kapanır (8. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)", b="B3 'eydiyekum' (2. kelime).")
D[125] = blok(125, "qâlû innâ ilâ rabbinâ munqalibûn",
 "PERF 3MP I. bab + 'inne' + 1P + 'ilâ' + 'rabb' + 1P + çoğul etken ortaç 'munqalib'",
 "ölçüm edim haber, kip yok; 1P 2 · 3MP 2; bab I. bab ×1",
 "'innâ' (2.) ACC (okuma). ",
 "Allah lafzı yok; Rab 4. sırada (ölçüm rab z=3,94); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak rab, z=3,94); n=5 (n z=-0,79); ölçüm '{{fâsıla " + _F[8] + " → ن, N sınıfı}}' — satır aynen (7:124 ن → 7:125 ن); ölçüm '{{harf 23 → harf3 22, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen; ölçüm esit2 okunmuş 2 ayet (kademe BENZER).",
 "", cumle(say('say 7:125 2-5', "innâ ilâ rabbinâ munqalibûn", True), say('dizi 7 125 2 5', "inne ilâ rabb munqalib"), say('say 7:125 3-4', "ilâ rabbinâ", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + 'inne' + 'ilâ' + izafet + çoğul", "haber; kip yok", "—", "1P 2 · 3MP 2, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "büyücülerin Rablerine dönüşü dile getirmesi", "'innâ ilâ rabbinâ munqalibûn' (söz içi, 2-5. kelime; ayet sonunda kapanmıyor)",
 "söz açılır (2. kelime); şahıs sayısında beraberlik (1P 2 · 3. şahıs 2 — ölçüm baskın 3); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi haber → haber (ayetler arası)", b="B3 'munqalibûn' (5. kelime).")
D[126] = blok(126, "ve mâ tenqimu minnâ illâ en âmennâ bi-âyâti rabbinâ lemmâ câ'etnâ rabbenâ efriğ 'aleynâ sabran ve teveffenâ muslimîn",
 "'ve' + 'mâ' + IMPF 2MS I. bab + 'min' + 1P + 'illâ' + 'en' + PERF 1P IV. bab + 1P + 'bi' + çoğul 'âye' + 'rabb' + 1P + 'lemmâ' + PERF 3FS I. bab + 1P + 'rabb' + 1P + IMPV 2MS IV. bab + ''alâ' + 1P + nekre 'sabr' + 've' + IMPV 2MS V. bab + 1P + çoğul etken ortaç 'muslim'",
 "ölçüm edim emir, kip IMPV 2 · NEG 1; 1P 8 · 2MS 3 · 3FS 1; bab I. bab ×2 · IV. bab ×2 · V. bab ×1",
 "Ölçüm IMPV 2: 'efriğ' (12. kelime), 've teveffenâ' (15. kelime); NEG 1: 've mâ' (1. kelime; 'mâ'); ölçüm biçim ISTISNA; 've mâ' (1.) kelimesindeki 've' REM; 'illâ' (4.) EXP; 'en' (5.) SUB; 'lemmâ' (9.) T; 've teveffenâ' (15.) kelimesindeki 've' CONJ (okuma). ",
 "Allah lafzı yok; Rab 8. ve 11. sırada (ölçüm rab z=2,34); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak rab, z=2,34); n=16 (n z=0,38); ölçüm '{{fâsıla " + _F[9] + " → ن, N sınıfı}}' — satır aynen (7:125 ن → 7:126 ن); ölçüm '{{harf 69 → harf3 67, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ربب ×2 ('rabbinâ' 8. / 'rabbenâ' 11. kelime) (okuma). ",
 cumle(say('say 7:126 1-10', "ve mâ tenqimu minnâ illâ en âmennâ bi-âyâti rabbinâ lemmâ câ'etnâ", True), say('say 7:126 3-4', "minnâ illâ", True) + " (--medde 3 ayet: 'minnâ' ve 'illâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)")
 + ' ' + cumle(say('say 7:126 11-14', "rabbenâ efriğ 'aleynâ sabran", True), say('dizi 7 126 11 14', "rabb efriğ 'alâ sabr"), say('say 7:126 15-16', "ve teveffenâ muslimîn", True)),
 "Ölçüm xref 2:250 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'mâ' + IMPF + 'min' + 'illâ' + 'en' + PERF + 'bi' + izafet + izafet + 'lemmâ' + PERF + izafet + IMPV + ''alâ' + nekre + 've' + IMPV + çoğul", "emir; IMPV ('efriğ' 12. kelime, 've teveffenâ' 15. kelime), NEG ('ve mâ' 1. kelime)", "2:250 eşi, ربب ×2", "1P 8 · 2MS 3 · 3FS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "büyücülerin yalnız iman yüzünden cezalandırıldıklarını söylemesi; sabır ve müslüman olarak ölüm duası", "söz sürüyor (7:125 2. kelimeden; 1-16. kelime)",
 "söz kapanır (16. kelime); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi haber → emir (ayetler arası); bölüm kapanışı")
out = ['# ── blok 7:117-126 (2026-11-30) ──', 'MEAL31 = {']
for n in range(117, 127):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M31 = {']
for n in range(117, 127):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL31); M.update(M31)']
open('/home/claude/yamalar/metin_7_117_126.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
