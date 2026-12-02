# yer tutucu {{n|regex}} → ölçüm satırından (** sız) programla kesilen alıntı
import sys as _sy; _sy.path.insert(0, '/home/claude/sunum'); from sure import BK as _BK
import re, sys
O = [l.replace('**','') for l in open(__import__('os').environ.get('OLC',_BK + 'b01/olcum.txt'),encoding='utf-8').read().split('\n\n') if l.strip()]
def kes(t):
    def f(m):
        n, rx = int(m.group(1)), m.group(2)
        mm = re.search(rx, O[n-1]); assert mm, (n, rx)
        return mm.group(0)
    return re.sub(r'\{\{(\d+)\|(.*?)\}\}', f, t)  # sûre 7 blok 31: 10 ayetlik blok — çok haneli sıra
if __name__ == '__main__' and sys.argv[1:2] == ['--sina']:  # mutasyon_sina: çok haneli sıra (sûre 7 blok 31)
    O[:] = [l.replace('**','') for l in open('/home/claude/s7/b31/olcum.txt',encoding='utf-8').read().split('\n\n') if l.strip()]
    print('çok haneli sıra çözüldü' if '{{' not in kes('{{10|dış düğüm \\d+}}') else 'yer tutucu kaldı')
elif __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    open(dst,'w',encoding='utf-8').write(kes(open(src,encoding='utf-8').read()))
