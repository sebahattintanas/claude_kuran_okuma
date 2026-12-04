# sûre 8 blok 23 meal kesimleri
_NIDA = ("Ey Nebi", "yâ eyyuhe'n-nebiyyu", ["'yâ' 1. kelimede 'Ey' ile (morph VOC)", "'eyy' 1. kelimede karşılıksız (nida aracı; ATT parçası 1. kelime — dikkat eki karşılıksız)", "'Nebi' 'nebiyy' karşılığı (2. kelime; belirli — takdirsiz)", 'sıralama: nidâ başta'])
def _sart(tr, ar, w, onek, sayi, sifat, hedef, ek=()):
    its = list(onek)
    its += ["'in' %d. kelimede '-ursa' ile ('olursa' içinde; morph COND; ortak — 'yekun' ile)" % w,
            "'ol-' 'yekun' karşılığı (%d. kelime; I. bab; 3MS; cezm; '-ursa')" % (w + 1),
            "'min' %d. kelimede ayrılma eki ile ('%s' içinde)" % (w + 2, tr.split()[0]),
            "'kum' %d. kelimede 'siz' ile ('%s' içinde)" % (w + 2, tr.split()[0])]
    its += sayi + ["'kişi' takdiri (sayı adı — sayılan)"] + sifat + hedef + list(ek)
    return (tr, ar, its)
SEG = {
 64: [
  _NIDA,
  ("Allah sana ve iman edenlerden sana uyanlara yeter", "hasbuke'llâhu ve meni'ttebe'ake mine'l-mu'minîn", ["'yeter' 'hasb' karşılığı (3. kelime; isim — fiille karşılandı)", "'ke' 3. kelimede 'sana' ile (yönelme eki — fiil yönetimi takdiri)", "'Allah' 'allâh' karşılığı (4. kelime)", "'ve' 5. kelimede 've' ile (morph CONJ)", "'men' 5. kelimede '-anlar' ile ('uyanlara' içinde; morph REL; ortak — 'ttebe'ake' ile)", "'uy-' 'ttebe'ake' karşılığı (6. kelime; VIII. bab; 3MS; '-anlar' — yönelme eki 'yeter' karşılığının yönetiminden)", "'ke' 6. kelimede 'sana' ile (yönelme eki — fiil yönetimi takdiri)", "'min' 7. kelimede ayrılma eki ile ('edenlerden' içinde)", "'iman eden' 'mu'min' açılımı (8. kelime; belirli — takdirsiz; IV. bab etken ortaç; çoğul '-ler')", 'sıralama: özne başta, haber sona alındı']),
 ],
 65: [
  _NIDA,
  ("İman edenleri savaşa teşvik et", "harridi'l-mu'minîne 'ale'l-qitâli", ["'teşvik et-' 'harridi' açılımı (3. kelime; II. bab; emir, 2MS)", "'iman eden' 'mu'min' açılımı (4. kelime; belirli — takdirsiz; IV. bab etken ortaç; çoğul '-ler'; belirtme eki ile 'edenleri')", "''alâ' 5. kelimede yönelme eki ile ('savaşa' içinde)", "'savaş' 'qitâl' karşılığı (6. kelime; belirli — takdirsiz)", 'sıralama: nesne ve tümleç öne, fiil sona alındı']),
  _sart("Sizden sabreden yirmi kişi olursa iki yüze üstün gelirler", "in yekun minkum 'işrûne sâbirûne yağlibû mi'eteyni", 7, [],
        ["'yirmi' ''işrûn' karşılığı (10. kelime)"], ["'sabreden' 'sâbir' karşılığı (11. kelime; I. bab etken ortaç; sıfat)"],
        ["'üstün gel-' 'yağlibû' açılımı (12. kelime; I. bab; 3MP; cezm; '-irler'; LEM 'ğalebu' (morph LEM ham biçim))", "'iki yüz' 'mi'e' açılımı (13. kelime; ikil; yönelme eki 'yüze' içinde — fiil yönetimi takdiri)", 'sıralama: özne ve tümleç öne, fiiller sona alındı']),
  _sart("sizden yüz kişi olursa inkâr edenlerden bine üstün gelirler", "ve in yekun minkum mi'etun yağlibû elfen mine'llezîne keferû", 14, ["'ve' 14. kelimede karşılıksız (morph CONJ; noktalı virgül)"],
        ["'yüz' 'mi'e' karşılığı (17. kelime; nekre — takdirsiz)"], [],
        ["'üstün gel-' 'yağlibû' açılımı (18. kelime; I. bab; 3MP; cezm; '-irler'; LEM 'ğalebu' (morph LEM ham biçim))", "'bin' 'elf' karşılığı (19. kelime; nekre — takdirsiz; yönelme eki 'bine' içinde — fiil yönetimi takdiri)", "'min' 20. kelimede ayrılma eki ile ('edenlerden' içinde)", "'ellezî' 21. kelimede '-enler' ile ('edenlerden' içinde; morph REL; ortak — 'keferû' ile)", "'inkâr et-' 'keferû' açılımı (22. kelime; I. bab; 3MP; '-enler' — ayrılma eki ayrı kalemde)", 'sıralama: özne ve tümleçler öne, fiiller sona alındı']),
  ("çünkü onlar anlamayan bir kavimdir", "bi-ennehum qavmun lâ yefqahûn", ["'bi' 23. kelimede 'çünkü' ile (morph P — sebep)", "'enne' 23. kelimede karşılıksız (morph ACC)", "'hum' 23. kelimede 'onlar' ile", "'kavim' 'qavm' karşılığı (24. kelime; nekre — 'bir' ile)", "'bir' takdiri (nekre)", "'-dir' takdiri ('kavimdir' içinde)", "'lâ' 25. kelimede '-ma-' ile ('anlamayan' içinde; morph NEG)", "'anla-' 'yefqahûn' karşılığı (26. kelime; I. bab; 3MP; '-ma-' — ortak, 'lâ' ile; '-yan'; LEM 'yefqahu' (morph LEM ham biçim))", 'sıralama: sıfat cümlesi öne, haber sona alındı']),
 ],
 66: [
  ("Şimdi Allah sizden hafifletti", "el-âne xaffefe'llâhu 'ankum", ["'Şimdi' 'el-ân' karşılığı (1. kelime; belirli — takdirsiz; morph T)", "'hafiflet-' 'xaffefe' karşılığı (2. kelime; II. bab; 3MS; '-ti')", "'Allah' 'allâh' karşılığı (3. kelime)", "''an' 4. kelimede ayrılma eki ile", "'kum' 4. kelimede 'siz' ile ('sizden' içinde)", 'sıralama: özne öne, fiil sona alındı']),
  ("ve sizde zayıflık olduğunu bildi", "ve 'alime enne fîkum da'fen", ["'ve' 5. kelimede 've' ile (morph CONJ)", "'bil-' ''alime' karşılığı (5. kelime; I. bab; 3MS; '-di')", "'enne' 6. kelimede '-duğunu' ile ('olduğunu' içinde; morph ACC)", "'ol-' takdiri ('olduğunu' içinde; isim cümlesi yüklemi)", "'fî' 7. kelimede bulunma eki ile ('sizde' içinde)", "'kum' 7. kelimede 'siz' ile ('sizde' içinde)", "'zayıflık' 'da'f' karşılığı (8. kelime; nekre — takdirsiz)", 'sıralama: nesne cümlesi öne, fiil sona alındı']),
  _sart("Sizden sabreden yüz kişi olursa iki yüze üstün gelirler", "fe-in yekun minkum mi'etun sâbiratun yağlibû mi'eteyni", 9, ["'fe' 9. kelimede karşılıksız (morph REM; cümle başı)"],
        ["'yüz' 'mi'e' karşılığı (12. kelime; nekre — takdirsiz)"], ["'sabreden' 'sâbira' karşılığı (13. kelime; nekre — takdirsiz; I. bab etken ortaç; sıfat)"],
        ["'üstün gel-' 'yağlibû' açılımı (14. kelime; I. bab; 3MP; cezm; '-irler'; LEM 'ğalebu' (morph LEM ham biçim))", "'iki yüz' 'mi'e' açılımı (15. kelime; ikil; yönelme eki 'yüze' içinde — fiil yönetimi takdiri)", 'sıralama: özne ve tümleç öne, fiiller sona alındı']),
  _sart("sizden bin kişi olursa Allah'ın izniyle iki bine üstün gelirler", "ve in yekun minkum elfun yağlibû elfeyni bi-izni'llâhi", 16, ["'ve' 16. kelimede karşılıksız (morph CONJ; noktalı virgül)"],
        ["'bin' 'elf' karşılığı (19. kelime; nekre — takdirsiz)"], [],
        ["'üstün gel-' 'yağlibû' açılımı (20. kelime; I. bab; 3MP; cezm; '-irler'; LEM 'ğalebu' (morph LEM ham biçim))", "'iki bin' 'elf' açılımı (21. kelime; ikil; yönelme eki 'bine' içinde — fiil yönetimi takdiri)", "'bi' 22. kelimede araç eki ile ('izniyle' içinde)", "'izin' 'izn' karşılığı (22. kelime; iyelik eki ile)", "'Allah' 'allâh' karşılığı (23. kelime; tamlayan eki ile)", 'sıralama: özne ve tümleçler öne, fiiller sona alındı']),
  ("Allah sabredenlerle beraberdir", "ve'llâhu ma'a's-sâbirîn", ["'ve' 24. kelimede karşılıksız (morph REM; cümle başı)", "'Allah' 'allâh' karşılığı (24. kelime)", "'beraber' 'ma'a' karşılığı (25. kelime; morph LOC)", "'-dir' takdiri ('beraberdir' içinde)", "'sabreden' 'sâbir' karşılığı (26. kelime; belirli — takdirsiz; çoğul '-ler'; birliktelik eki 'sabredenlerle' içinde — 'beraber' yönetimi)", 'sıralama: haber sona alındı']),
 ],
}

def meals():
    out = []
    for n in range(64, 67):
        out.append('8:%d ' % n + '; '.join("'%s' ('%s', %s)" % (tr, ar, ', '.join(it)) for tr, ar, it in SEG[n]))
    return tuple(out)
