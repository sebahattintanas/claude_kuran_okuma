# -*- coding: utf-8 -*-
"""md. 103c (Q-35, kullanıcı: "(a) Bayrak, onarım sonra") — araç açığı bayrağı.
Onarım YOK, hesap yok. Kullanım: python uygula_md103c.py <depo_koku>
Tek adım: üç dosyayı önce bellekte hazırlar, hepsi doğrulanınca yazar."""
import json, sys, os
K = sys.argv[1]
BAYRAK = {
 "durum": "ARAÇ AÇIĞI — kanıt olarak kullanılmaz",
 "neden": "betikler/kavram_uzayi.py çekirdeğindeki 'امن' (iman) ve 'ايي' (âyet) anahtarları hiçbir tablo sürümünde eşleşmiyor; İman ve Âyet kavramları çekirdekten sessizce düştü. Denetçi yeniden ölçümü (güncel tablo): iman 0,836 / küfür 0,897; 29'luk çekirdek depodaki betikle yeniden üretilemiyor (16/27).",
 "kaynak": "md. 103c; rapor_anahtar_taban_2.md",
 "onarim": "Okuma 2'den sonra (md. 87c ile tutarlı)"
}
def json_ekle(yol, sonra):
    s = open(yol, encoding='utf-8').read()
    d = json.loads(s)
    assert json.dumps(d, ensure_ascii=False, indent=1) == s, yol + ": biçim beklenen değil"
    assert 'arac_acigi' not in d, yol + ": bayrak zaten var"
    yeni = {}
    if sonra is None: yeni['arac_acigi'] = BAYRAK
    for k, v in d.items():
        yeni[k] = v
        if k == sonra: yeni['arac_acigi'] = BAYRAK
    assert {k: v for k, v in yeni.items() if k != 'arac_acigi'} == d
    return json.dumps(yeni, ensure_ascii=False, indent=1)

UYARI_DIV = ('        <div id="mercekAracAcigi" role="note" style="display:none;margin-top:10px;padding:8px 10px;'
  'border:2px solid #d9822b;background:#3a2a14;color:#ffd9a8;border-radius:4px;font-size:13px;line-height:1.5;font-style:normal">'
  '<strong>Araç açığı:</strong> bu hesapta iman ve âyet kavramları yazım hatası yüzünden hesaba girmedi; '
  'sonuç kanıt olarak kullanılmaz (md. 103c). Onarım Okuma 2\'den sonra.</div>\n')
def html_ekle(yol):
    s = open(yol, encoding='utf-8').read()
    assert 'mercekAracAcigi' not in s, "uyarı zaten var"
    capa = '<div class="okuma-metin" id="mercekMetin" style="white-space:pre-wrap;font-size:13px;line-height:1.6"></div>\n'
    assert s.count(capa) == 1
    s = s.replace(capa, capa + UYARI_DIV)
    eski = "    mt.textContent=metin;\n  }\n  sel.addEventListener('change'"
    yeni = ("    mt.textContent=metin;\n"
            "    // md. 103c: araç açığı uyarısı (kavram_uzayi.py iman/âyet anahtarları)\n"
            "    const aa=document.getElementById('mercekAracAcigi');\n"
            "    if(aa) aa.style.display=(aktif.indexOf('matematik')===0||metin.indexOf('KÜFÜR')>=0)?'block':'none';\n"
            "  }\n  sel.addEventListener('change'")
    assert s.count(eski) == 1
    s = s.replace(eski, yeni)
    eski2 = "    if(!aktif||!MERCEKLER[aktif]){uy.style.display='none';mt.textContent='';return;}\n"
    yeni2 = ("    if(!aktif||!MERCEKLER[aktif]){uy.style.display='none';mt.textContent='';"
             "const aa0=document.getElementById('mercekAracAcigi');if(aa0)aa0.style.display='none';return;}\n")
    assert s.count(eski2) == 1
    return s.replace(eski2, yeni2)

hedef = {
 os.path.join(K, 'bulgular/bulgu_matematikci_uzay.json'): json_ekle(os.path.join(K, 'bulgular/bulgu_matematikci_uzay.json'), 'baslik'),
 os.path.join(K, 'tablolar/karsilasmalar.json'): json_ekle(os.path.join(K, 'tablolar/karsilasmalar.json'), None),
 os.path.join(K, 'ciktilar/kuran_okuma.html'): html_ekle(os.path.join(K, 'ciktilar/kuran_okuma.html')),
}
for y, icerik in hedef.items():
    open(y, 'w', encoding='utf-8').write(icerik)
    print('yazıldı', y)
