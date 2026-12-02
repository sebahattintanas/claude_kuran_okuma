# -*- coding: utf-8 -*-
"""yama_kok_8_sablon.py — sûre 8: kok_ekle_8.ISTEK'e bir bloğun yeni kök(ler)ini ekler; boş ISTEK'e de.
Kopyası yama_kok_8_<A>.py olarak yazılır: BLOK ve YENI doldurulur (YENI \\u kaçışlı; birden çok kök olabilir).
Anahtar kok_envanteri'nden NFC ile; karşılıktaki ayet sayısı kok_envanteri'nden yazılır."""
import json, unicodedata as ud, ast, py_compile
p = '/home/claude/calisma/kok_ekle_8.py'
env = json.load(open('/home/claude/calisma/kok_envanteri.json', encoding='utf-8'))
BLOK = "5"
YENI = [("\u0632\u062d\u0641", "sürünerek ilerleme, toplu yürüyüş (zahf, korpusta 1 kelime)"), ("\u062d\u0648\u0632", "bir yere katılma, yönelme (mütehayyiz, korpusta 1 kelime)")]
assert BLOK and YENI, 'şablon doldurulmadı'
t = open(p, encoding='utf-8').read()
i = t.index('ISTEK = ['); j = t.index('\n]\n', i)
eski = ast.literal_eval(t[i:j + 2].split('=', 1)[1].strip())
ek = "\n    # blok %s" % BLOK
for ara, tr in YENI:
    k = [x for x in env if ud.normalize('NFC', x) == ud.normalize('NFC', ara)]
    assert len(k) == 1, 'kok envanterde tekil degil: %r' % ara
    assert all(a != k[0] for a, _ in eski), 'kok zaten var'
    ek += "\n    (%r, %r)," % (k[0], tr)
t = t[:j] + ek + t[j:]
open(p, 'w', encoding='utf-8').write(t)
py_compile.compile(p, doraise=True)
i = t.index('ISTEK = ['); j = t.index('\n]\n', i)
print('ISTEK:', len(ast.literal_eval(t[i:j + 2].split('=', 1)[1].strip())))
