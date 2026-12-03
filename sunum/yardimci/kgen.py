import re, ast, glob, subprocess, unicodedata as ud, sys
S=8; B=40; Y='/home/claude/yamalar/'
def dosyalar():
    out=[]
    for f in glob.glob(Y+'ariza_%d_*_*.txt'%S):
        a_,b_=map(int,re.findall(r'_(\d+)_(\d+)\.txt$',f)[0])
        if b_<=B: out.append((a_,f))
    return [f for _,f in sorted(out)]
DOS=dosyalar()
LEMW,KOKW={},{}
for l in open('/home/claude/calisma/morph.txt',encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if len(p)<4 or p[0].count(':')!=3: continue
    s_,a_,w_,_=map(int,p[0].split(':'))
    if s_!=S or 'PREF' in p[3] or 'SUFF' in p[3]: continue
    m=re.search(r'LEM:([^|]+)',p[3]); r=re.search(r'ROOT:([^|]+)',p[3])
    if m and (a_,w_) not in LEMW: LEMW[(a_,w_)]=ud.normalize('NFC',m.group(1))
    if r and (a_,w_) not in KOKW: KOKW[(a_,w_)]=r.group(1)
YER={}
for f in DOS:
    for m in ast.literal_eval('{'+open(f,encoding='utf-8').read()+'}').popitem()[1]:
        if not m.startswith('meal'): continue
        for seg in re.split(r'; (?=%d:\d+ \')'%S,m):
            ma=re.match(r"(?:meal[^:]*: )?%d:(\d+) "%S,seg)
            if not ma: continue
            a_=int(ma.group(1))
            for tr,ar,w1,w2 in re.findall(r"(?<![^\s(\[])'((?:[^']|(?<=[A-Za-zâîûçğışöüÇĞİÖŞÜ])'(?=[a-zâîûçğışöü]))+)' '((?:[^' ]|'(?=[a-zâîûçğışöü])|'(?=' ))+)' (?:karşılığı|açılımı) \((\d+)\. (?:ve (\d+)\. )?kelim",seg):
                YER.setdefault((tr,ar),set()).add((a_,int(w1)))
                if w2: YER[(tr,ar)].add((a_,int(w2)))
CAK=subprocess.run(['python3','/home/claude/sunum/cakisma.py',*DOS],capture_output=True,text=True,cwd='/home/claude').stdout.splitlines()
for l in CAK:
    if not l.startswith('KÖK '): continue
    g=l.split()[1]
    if g not in sys.argv[1:]: continue
    parts=[]; allk=set()
    for tr,ls in re.findall(r"(?:^|; )(.+?) (\[[^\]]*\])", l.split(' ← ',1)[1]):
        mem=ast.literal_eval(ls); ks=set()
        for x in mem:
            for y in YER.get((tr,x),()):
                if y in KOKW: ks.add(KOKW[y])
        allk|=ks
        parts.append("'%s' (%s; %s)"%(tr, ', '.join(sorted(ks)), ', '.join("'%s'"%x for x in mem)))
    kk = 'farklı lemma, bir kök (%s)'%next(iter(allk)) if len(allk)==1 else 'farklı lemma ve kök'
    print(" 'KÖK %s': \"KÖK '%s' ← %s: %s — çakışma — tam okuma sonu\","%(g,g,', '.join(parts),kk))
