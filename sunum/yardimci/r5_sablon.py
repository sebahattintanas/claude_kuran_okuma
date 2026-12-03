import subprocess
def g(a,i,j):
    r=subprocess.run(['python3','sunum/r5_gerekce.py','8',str(a),str(i),str(j)],capture_output=True,text=True).stdout.strip()
    if 'önek' in r:
        r+= '; '+subprocess.run(['python3','sunum/r5_on.py','8',str(a),str(i),str(j)],capture_output=True,text=True).stdout.strip()
    return r
E=[(39,"'allâh _ 'amile basîr'",2,'say 8:39 13-16',"harekesiz 'llâhe bi-mâ ya'melûne basîr' (13-16. kelime)",13,16,"allâh mâ 'amile basîr"),
 (39,"'allâh _ 'amile'",3,'say 8:39 13-15',"harekesiz 'llâhe bi-mâ ya'melûne' (13-15. kelime)",13,15,"allâh mâ 'amile"),
 (40,"''alime _ allâh'",3,'say 8:40 3-5',"harekesiz 'fa'lemû enna'llâhe' (3-5. kelime)",3,5,"'alime enne allâh")]
for a,k,c,sk,h,i,j,nm in E: print(a,i,j, g(a,i,j))
L=[" ('8:%d', %r, %d, %r, %r, ('dizi 8 %d %d %d', %r, '%d-%d', %r))," % (a,k,c,sk,h,a,i,j,nm,i,j,g(a,i,j)) for a,k,c,sk,h,i,j,nm in E]
open('/tmp/r5_NN.txt','w').write('\n'.join(L))
