# -*- coding: utf-8 -*-
"""esma_denetim_etiket.py — bağımsız denetimin (2026-12-04) işaret ettiği tokenlara AYRI ETİKET (kullanıcı kararı md. 21).
e_el / e_suzgec / e_oto değerlerini DEĞİŞTİRMEZ; H1-H4'e girmez. Çıktı: esma_denetim_etiket.json. cwd = calisma.
Lemma sabiti yazılmaz: liste dışı lemmalar denetçinin verdiği KONUMLARDAN alınır."""
import json, collections
import esma_suzgec as z, esma_el
LISTE_DISI = '''12:64:17 12:92:11 21:83:10 23:109:14 23:118:7 10:109:11 11:45:15 12:80:37 22:58:18 23:72:9 23:18:13 23:95:7
15:9:7 21:82:12 21:47:20 21:79:14 21:104:16 23:29:8 32:22:13'''.split()
TARTISMALI = {'25:59:17': 'kullanıcı kararıyla degil; 35:14:18 emsaliyle gerilim', '12:76:33': 'kullanıcı kararıyla degil',
              '13:7:15': 'azınlık yorum: hâdî = Allah', '10:25:5': "6:127 emsali; 'es-Selâm'ın yurdu' yorumu var", '6:127:3': 'kullanıcı kararıyla degil'}
ETIKET_YANILTICI = {'10:10:8': "'âhir' = son (âhiret değil)", '17:7:11': "'âhir' = iki vaadin sonuncusu", '12:4:8': 'sayı bileşeni',
                    '19:14:1': "insan sıfatı 'berr'", '19:32:1': "insan sıfatı 'berr'", '16:21:3': 'gönderge putlar (insan değil)'}
def nseg(k):
    s, a, w = map(int, k.split(':')); g = [f for t, f in z.W[(s, a)][w] if t == 'N' and z.lem(f)]
    assert len(g) == 1, k; return g[0]
lems = {}
for k in LISTE_DISI:
    f = nseg(k); assert set(f) & z.COGUL and z.lem(f) not in z.SET, k; lems[z.lem(f)] = z.kok(f)
E = collections.OrderedDict()
def ekle(k, etiket, **kw): E.setdefault(k, []).append(dict(etiket=etiket, **kw))
for k in LISTE_DISI: ekle(k, 'liste_disi_ilahi_cogul', lem=z.lem(nseg(k)), durum='denetçi okudu: Allah\'ı niteliyor')
for (s, a), ay in sorted(z.W.items()):
    for w, g in sorted(ay.items()):
        for t, f in g:
            k = '%d:%d:%d' % (s, a, w)
            if t == 'N' and z.lem(f) in lems and set(f) & z.COGUL and k not in LISTE_DISI:
                ekle(k, 'liste_disi_cogul_aday', lem=z.lem(f), durum='karar verilmedi (aynı lemmanın çoğulu; gönderge okunmadı)')
            if t == 'N' and z.lem(f) in z.SET and set(f) & z.COGUL and esma_el.KARAR.get(k) == 'ilahi':
                ekle(k, 'cogul_ilkesi_ilahi', lem=z.lem(f), durum='e_el ilahi (karar defteri md. 20c)')
for k, n in TARTISMALI.items(): assert k in esma_el.KARAR; ekle(k, 'tartismali', karar=esma_el.KARAR[k], durum=n)
for k, n in ETIKET_YANILTICI.items(): assert esma_el.KARAR[k] == 'degil'; ekle(k, 'kural_etiketi_yaniltici', karar='degil', durum=n)
say = collections.Counter(e['etiket'] for v in E.values() for e in v)
json.dump(dict(_meta=dict(kaynak='notlar/DENETIM_esma_suzgec_2026-12-04.md', uyari='Ayrı etiket; e_el değerini değiştirmez, H1-H4 e girmez.',
                          liste_disi_lemma_kok=sorted(set(lems.values())), sayim=say), etiket=E),
          open('esma_denetim_etiket.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, v in say.most_common(): print('%-28s %d' % (k, v))
