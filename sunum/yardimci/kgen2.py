import re, ast, subprocess, sys
exec(open('/home/claude/sunum/yardimci/kgen.py').read().split("CAK=subprocess")[0])
CAK=subprocess.run(['python3','/home/claude/sunum/cakisma.py',*DOS],capture_output=True,text=True,cwd='/home/claude').stdout.splitlines()
import unicodedata as ud
for l in CAK:
    if l.startswith('KÖK '): continue
    g=l.split(' ← ')[0]
    if g not in sys.argv[1:]: continue
    mem=ast.literal_eval(l.split(' ← ',1)[1])
    lem,kok=set(),set()
    for x in mem:
        for y in YER.get((g,x),()):
            if y in LEMW: lem.add(LEMW[y])
            if y in KOKW: kok.add(KOKW[y])
    ms=', '.join("'%s'"%x for x in mem)
    if len(lem)==1: print(" '%s': \"'%s' ← %s: bir lemma ('LEMAD'; morph LEM eşit) — çakışma değil\",  # %s"%(g,g,ms,next(iter(lem))))
    else:
        kk = 'farklı lemma, bir kök (%s)'%next(iter(kok)) if len(kok)==1 else 'farklı lemma ve kök (%s)'%', '.join(sorted(kok))
        print(" '%s': \"'%s' ← %s: %s — çakışma — tam okuma sonu\","%(g,g,ms,kk))
