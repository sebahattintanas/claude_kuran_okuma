import json
V=json.load(open('/home/claude/claude_kuran_okuma/veri/kuran_veri.json',encoding='utf-8'))
AY=[(s['no'],a['no'],a) for s in V['sureler'] for a in s['ayetler']]
STD={f"{s}:{n}" for s,n,a in AY if a.get('deger_kaynagi')=='standart_arapca'}
def rapor(ad,f,alan):
    fark=[f"{s}:{n}" for s,n,a in AY if f(s,n,a)!=a.get(alan)]
    print(ad, len(AY)-len(fark),'/',len(AY),'fark:',len(fark),'(std:',len([x for x in fark if x in STD]),')',fark[:15])
    return fark
