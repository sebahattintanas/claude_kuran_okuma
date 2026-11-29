# sûre 7 blok 26 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b26/say2.txt'
os.environ['OLC'] = '/home/claude/b26/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
from sayim import say
from kes import kes

BOLUM = "'Şuayb ve Medyen' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol meful\)', _OL[0]).group(0))
_AK3 = _esc(re.search(r'aktör: adlı .*?10\. sırada \(kisi, rol meful\)', _OL[2]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'


MEAL = {
 90: "Kavminden inkâr eden ileri gelenler dedi ki: Andolsun eğer Şuayb'a uyarsanız gerçekten siz o takdirde ziyana uğrayanlarsınız.",
 91: "Bunun üzerine onları sarsıntı yakaladı ve yurtlarında diz üstü çöküp kaldılar.",
 92: "Şuayb'ı yalanlayanlar sanki orada yaşamamışlar gibiydi. Şuayb'ı yalanlayanlar ziyana uğrayanların ta kendileri oldular.",
 93: "Bunun üzerine onlardan yüz çevirdi ve dedi ki: Ey kavmim, andolsun size Rabbimin risaletlerini tebliğ ettim ve size öğüt verdim. Artık inkâr eden bir kavim için nasıl üzülürüm?",
}

T = {}
T[90] = ("'qâle' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); 'kefarû' 3MP (adsız; gönderge 'llezîne' 3. kelime, 4. kelime); 'qavmihî' 3MS eki (adsız; gönderge 'şu'ayban' 9. kelime, 6. kelime); "
         "muhatap 2MP (adsız; söz içi; 'ttebe'tum' — 8. kelime); muhatap 2MP eki (adsız; söz içi; 'innekum' — 10. kelime)")
T[91] = ("'exazethumu' 3FS (fiil uyumu; 1. kelime — fail 2. kelime); 'exazethumu' 3MP eki (adsız; gönderge 7:90 3. kelime, 1. kelime); 'esbahû' 3MP (adsız; gönderge 7:90 3. kelime, 3. kelime); "
         "'dârihim' 3MP eki (adsız; gönderge 7:90 3. kelime, 5. kelime)")
T[92] = ("'kezzebû' 3MP (adsız; gönderge 'ellezîne' 1. kelime, 2. kelime); 'yağnev' 3MP (adsız; gönderge 'ellezîne' 1. kelime, 6. kelime); 'fîhâ' 3FS eki (adsız; gönderge 7:91 5. kelime, 7. kelime); "
         "'kezzebû' 3MP (adsız; gönderge 'ellezîne' 8. kelime, 9. kelime); 'kânû' 3MP (adsız; gönderge 'ellezîne' 8. kelime, 11. kelime); 'hum' 3MP zamiri (adsız; gönderge 'ellezîne' 8. kelime, 12. kelime)")
T[93] = ("'tevellâ', 'qâle' 3MS (adsız; gönderge 7:92 10. kelime — 1. ve 3. kelime); ''anhum' 3MP eki (adsız; gönderge 7:92 8. kelime, 2. kelime); "
         "konuşan 1S eki (adsız; söz içi; 'qavmi', 'rabbî' — 4. ve 8. kelime); konuşan 1S (adsız; söz içi; 'ebleğtukum', 'nasahtu', 'âsâ' — 6., 9. ve 12. kelime); "
         "muhatap 2MP eki (adsız; söz içi; 'ebleğtukum', 'lekum' — 6. ve 10. kelime)")

D = {}
D[90] = ("◇ 've qâle'l-mele'u'llezîne kefarû min qavmihî le-ini'ttebe'tum şu'ayban innekum izen le-xâsirûn' — "
 "'ve' + PERF 3MS I. bab + belirli 'mele'' + 'ellezî' + PERF 3MP I. bab + 'min' + 'qavm' + 3MS + 'le' + 'in' + PERF 2MP VIII. bab + özel ad 'şu'ayb' + 'inne' + 2MP + 'izen' + 'le' + çoğul etken ortaç 'xâsir' "
 "(ölçüm edim şart, kip COND 1 · EMPH 2; 2MP 3 · 3MP 2 · 3MS 2; bab I. bab ×2 · VIII. bab ×1). "
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{1|" + _AK1 + "}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
 "Ölçüm '{{1|yıldız yok}}' — satır aynen; n=12 (n z=-0,04); ölçüm '{{1|fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:89 ن → 7:90 ن); "
 "ölçüm '{{1|simetri \\[3, 3, 7, 1\\]}}' — satır aynen; ölçüm '{{1|harf 55 → harf3 52, isaret 3}}' — satır aynen; ölçüm '{{1|dış düğüm 2}}' — satır aynen; ölçüm '{{1|İÇ düğüm 1}}' — satır aynen. "
 "Ölçüm COND 1: 'le-ini' (7. kelime; 'in'); EMPH 2: 'le-ini' (7. kelime; 'le'), 'le-xâsirûn' (12. kelime; 'le'); "
 "'ve qâle' (1.) kelimesindeki 've' CONJ; 'innekum' (10.) ACC; 'izen' (11.) ANS (okuma). "
 + T[90] + " (okuma). "
 + cumle(say('say 7:90 1-6', "ve qâle'l-mele'u'llezîne kefarû min qavmihî", True), say('dizi 7 90 1 6', "qâle mele' ellezî kefere min qavm"), say('dizi 7 90 1 3', "qâle mele' ellezî")) + ' '
 + cumle(say('say 7:90 7-9', "le-ini'ttebe'tum şu'ayban", True), say('say 7:90 10-12', "innekum izen le-xâsirûn", True)) + ' ' +
 "Ölçüm xref 7:66, 11:27, 23:24 (basılmış). "
 "Ölçüm nakarat3 kalıbı: 'qâle mele' ellezî kefere min qavm' süzgeç GEÇER; 'qâle mele' ellezî' süzgeç GEÇER. "
 "Karşıt çift (aday 1039, okuma): ayet içi: yok — ayetler arası: yok.",
 "◈K — —",
 "◈B — —",
 "◈D — D1 've' + PERF + belirli + 'ellezî' + PERF + 'min' + izafet + 'le' + 'in' + PERF + özel ad + 'inne' + 'izen' + 'le' + çoğul; "
 "D2 şart; COND ('le-ini' 7. kelime), EMPH ('le-ini' 7. kelime, 'le-xâsirûn' 12. kelime); D3 —; D4 2MP 3 · 3MP 2 · 3MS 2, sahset ['2', '3'], iltifât 0.",
 "◈A — A1 " + T[90] + "; aktör adlı 'şu'ayban' (9. kelime; ölçüm rol meful); A2 inkâr eden ileri gelenlerin kavme uyarısı; Şuayb'a uymanın ziyan sayılması; "
 "A3 'le-ini'ttebe'tum şu'ayban innekum izen le-xâsirûn' (söz içi, 7-12. kelime); "
 "A4 " + BOLUM + "; söz açılır (7. kelime); söz kapanır (12. kelime, ayet içi); şart → cevap (ayet içi; COND 'in' 7. kelime: 'le-ini'ttebe'tum şu'ayban' / 'izen' (11. kelime) — cevap 'inne' ve 'izen' ile); şahıs geçişi 1 → 2 (ayetler arası); şahıs sayısında toplam farkı (2MP 3 · 3. şahıs 4 — ölçüm baskın 2); edim geçişi emir, şart → şart (ayetler arası).",
)

D[91] = ("◇ 'fe-exazethumu'r-racfetu fe-esbahû fî dârihim câsimîn' — "
 "'fe' + PERF 3FS I. bab + 3MP + belirli 'racfe' + 'fe' + PERF 3MP IV. bab + 'fî' + 'dâr' + 3MP + çoğul etken ortaç 'câsim' "
 "(ölçüm edim haber, kip yok; 3FS 1 · 3MP 4; bab I. bab ×1 · IV. bab ×1). "
 "Allah lafzı yok; Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
 "Ölçüm '{{2|yıldız yok}}' — satır aynen; n=6 (n z=-0,68); ölçüm '{{2|fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:90 ن → 7:91 ن); "
 "ölçüm '{{2|harf 33 → harf3 32, isaret 1}}' — satır aynen; ölçüm '{{2|dış düğüm 3}}' — satır aynen; ölçüm '{{2|nakarat 2 \\(temsil \\[7, 78\\]\\)}}' — satır aynen. "
 "Ölçüm esit2: 7:78 (oran 1,0000, kademe TAM) ve 29:37 (oran 0,8986, kademe BENZER) (okuma). "
 "'fe-exazethumu' (1.) kelimesindeki 'fe' REM; 'fe-esbahû' (3.) kelimesindeki 'fe' CAUS (okuma). "
 + T[91] + " (okuma). "
 + cumle(say('say 7:91 1-2', "fe-exazethumu'r-racfetu", True), say('say 7:91 3-6', "fe-esbahû fî dârihim câsimîn", True), say('say 7:91 1-6', "fe-exazethumu'r-racfetu fe-esbahû fî dârihim câsimîn"), say('dizi 7 91 1 6', "exaze racfe esbaha fî dâr câsim"), say('dizi 7 91 3 6', "esbaha fî dâr câsim")) + ' ' +
 "Ölçüm xref 7:78, 29:37 (basılmış), 11:67, 11:94 (emsal olarak basıldı). "
 "Ölçüm nakarat3 kalıbı: 'exaze racfe esbaha fî dâr câsim' süzgeç GEÇER. "
 "Karşıt çift (aday 1039, okuma): ayet içi: yok — ayetler arası: yok.",
 "◈K — —",
 "◈B — —",
 "◈D — D1 'fe' + PERF + belirli + 'fe' + PERF + 'fî' + izafet + çoğul; "
 "D2 haber; kip yok; D3 11:67 eşi, 11:94 eşi; D4 3FS 1 · 3MP 4, sahset ['3'], iltifât 0.",
 "◈A — A1 " + T[91] + "; aktör yok (ölçüm); A2 sarsıntının yakalayışı; yurtlarında diz üstü çöküp kalış; "
 "A3 —; "
 "A4 " + BOLUM + "; cevap edatı kapsam dışı (morph CAUS 'fe-esbahû' 3. kelime); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi şart → haber (ayetler arası).",
)

D[92] = ("◇ 'ellezîne kezzebû şu'ayban ke-en lem yağnev fîhâ ellezîne kezzebû şu'ayban kânû humu'l-xâsirîn' — "
 "'ellezî' + PERF 3MP II. bab + özel ad 'şu'ayb' + 'ke-en' + 'lem' + IMPF 3MP I. bab + 'fî' + 3FS + 'ellezî' + PERF 3MP II. bab + özel ad 'şu'ayb' + PERF 3MP I. bab + 3MP + belirli çoğul etken ortaç 'xâsir' "
 "(ölçüm edim haber, kip NEG 1; 3FS 1 · 3MP 9; bab I. bab ×2 · II. bab ×2). "
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{3|" + _AK3 + "}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
 "Ölçüm '{{3|yıldız yok}}' — satır aynen; n=13 (n z=0,06); ölçüm '{{3|fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:91 ن → 7:92 ن); "
 "ölçüm '{{3|simetri \\[6, 1, 8, 2\\]}}' — satır aynen; ölçüm '{{3|harf 65 → harf3 58, isaret 7}}' — satır aynen; ölçüm '{{3|dış düğüm 0}}' — satır aynen. "
 "Ölçüm NEG 1: 'lem' (5. kelime); 'ke-en' (4.) ACC (okuma). "
 "Kök ikilemesi (ölçüm) كذب ×2 ('kezzebû' 2. / 'kezzebû' 9. kelime) (okuma). "
 + T[92] + " (okuma). "
 + cumle(say('say 7:92 1-3', "ellezîne kezzebû şu'ayban", True), say('say 7:92 4-7', "ke-en lem yağnev fîhâ", True), say('say 7:92 8-10', "ellezîne kezzebû şu'ayban", True), say('say 7:92 11-13', "kânû humu'l-xâsirîn", True)) + ' ' +
 "Ölçüm xref yok. "
 "Ölçüm nakarat3 kalıbı yok. "
 "Karşıt çift (aday 1039, okuma): ayet içi: yok — ayetler arası: yok.",
 "◈K — —",
 "◈B — —",
 "◈D — D1 'ellezî' + PERF + özel ad + 'ke-en' + 'lem' + IMPF + 'fî' + 'ellezî' + PERF + özel ad + PERF + zamir + belirli; "
 "D2 haber; NEG ('lem' 5. kelime); D3 كذب ×2; D4 3FS 1 · 3MP 9, sahset ['3'], iltifât 0.",
 "◈A — A1 " + T[92] + "; aktör adlı 'şu'ayban' (3. ve 10. kelime; ölçüm rol meful); A2 yalanlayanların yurtta hiç yaşamamış gibi oluşu; yalanlayanların ziyana uğrayışı; "
 "A3 —; "
 "A4 " + BOLUM + "; şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası).",
)

D[93] = ("◇ 'fe-tevellâ 'anhum ve qâle yâ qavmi le-qad ebleğtukum risâlâti rabbî ve nasahtu lekum fe-keyfe âsâ 'alâ qavmin kâfirîn' — "
 "'fe' + PERF 3MS V. bab + ''an' + 3MP + 've' + PERF 3MS I. bab + 'yâ' + 'qavm' + 1S + 'le' + 'qad' + PERF 1S IV. bab + 2MP + 'risâle' + 'rabb' + 1S + 've' + PERF 1S I. bab + 'li' + 2MP + 'fe' + 'keyfe' + IMPF 1S I. bab + ''alâ' + nekre 'qavm' + nekre çoğul etken ortaç 'kâfir' "
 "(ölçüm edim soru, nida, kip CERT 1 · EMPH 1 · INTG 1 · VOC 1; 1S 7 · 2MP 2 · 3MP 1 · 3MS 2; bab I. bab ×3 · IV. bab ×1 · V. bab ×1). "
 "Allah lafzı yok; Rab 8. sırada (ölçüm rab z=1,10); esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
 "Ölçüm '{{4|yıldız yok}}' — satır aynen; n=15 (n z=0,27); ölçüm '{{4|fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:92 ن → 7:93 ن); "
 "ölçüm '{{4|harf 63 → harf3 61, isaret 2}}' — satır aynen; ölçüm '{{4|dış düğüm 2}}' — satır aynen; ölçüm '{{4|İÇ düğüm 1}}' — satır aynen. "
 "Ölçüm CERT 1: 'le-qad' (5. kelime; 'qad'); EMPH 1: 'le-qad' (5. kelime; 'le'); INTG 1: 'fe-keyfe' (11. kelime; 'keyfe'); VOC 1: 'yâ qavmi' (4. kelime; 'yâ'); "
 "'fe-tevellâ' (1.) kelimesindeki 'fe' REM; 've qâle' (3.) kelimesindeki 've' CONJ; 've nasahtu' (9.) kelimesindeki 've' CONJ; 'fe-keyfe' (11.) kelimesindeki 'fe' REM (okuma). "
 "Kök ikilemesi (ölçüm) قوم ×2 ('qavmi' 4. / 'qavmin' 14. kelime) (okuma). "
 + T[93] + " (okuma). "
 + cumle(say('say 7:93 1-2', "fe-tevellâ 'anhum", True), say('dizi 7 93 1 10', "tevellâ 'an qâle qavm qad ebleğu risâle rabb nesahu _")) + ' '
 + cumle(say('say 7:93 5-8', "le-qad ebleğtukum risâlâti rabbî", True), say('say 7:93 9-10', "ve nasahtu lekum", True), say('dizi 7 93 7 10', "risâle rabb nesahu _")) + ' '
 + cumle(say('say 7:93 11-15', "fe-keyfe âsâ 'alâ qavmin kâfirîn", True)) + ' ' +
 "Ölçüm xref 7:79 (basılmış), okunmuş 2 ayet. "
 "Ölçüm nakarat3 kalıbı: 'tevellâ 'an qâle qavm qad ebleğu risâle rabb nesahu _' süzgeç GEÇER; 'risâle rabb nesahu _' süzgeç GEÇER. "
 "Karşıt çift (aday 1039, okuma): ayet içi: yok — ayetler arası: yok.",
 "◈K — —",
 "◈B — —",
 "◈D — D1 'fe' + PERF + ''an' + 've' + PERF + 'yâ' + izafet + 'le' + 'qad' + PERF + izafet + izafet + 've' + PERF + 'li' + 'fe' + 'keyfe' + IMPF + ''alâ' + nekre + nekre; "
 "D2 soru, nida; CERT ('le-qad' 5. kelime), EMPH ('le-qad' 5. kelime), INTG ('fe-keyfe' 11. kelime), VOC ('yâ qavmi' 4. kelime); D3 قوم ×2; D4 1S 7 · 2MP 2 · 3MP 1 · 3MS 2, sahset ['1', '2', '3'], iltifât 0.",
 "◈A — A1 " + T[93] + "; aktör yok (ölçüm); A2 elçinin kavminden yüz çevirişi; risaletlerin tebliği ve öğüt; inkâr eden kavim için üzülmeyiş; "
 "A3 'yâ qavmi le-qad ebleğtukum risâlâti rabbî ve nasahtu lekum fe-keyfe âsâ 'alâ qavmin kâfirîn' (söz içi, 4-15. kelime); "
 "A4 " + BOLUM + "; söz açılır (4. kelime); REM sapması 7:93 (11. kelime) — söz içi 'fe', soru cümlesi başı; söz kapanır (15. kelime, ayet içi); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi haber → soru, nida (ayetler arası); bölüm kapanışı.",
)
out = ['# ── blok 7:90-93 (2026-11-29) ──', 'MEAL26 = {']
for n in range(90, 94):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M26 = {']
for n in range(90, 94):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL26); M.update(M26)']
open('/home/claude/yamalar/metin_7_90_93.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
