import sys,re
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import paths
from msg import *
KR=str(paths.KR)
EN=str(paths.EN)
fmt=re.compile(r'%[0-9$]*[sdc]')
bad=0;n=0
for k,kp,ep in pairs(KR,EN):
    kd,_,enc=parse(kp);ed,_,_=parse(ep)
    if enc!='cp949': print('enc',k,enc);bad+=1
    if set(kd)!=set(ed): print('ids',k,set(kd)^set(ed));bad+=1
    for i in kd:
        n+=1
        a=fmt.findall(ed[i][1]); b=fmt.findall(kd[i][1])
        if sorted(a)!=sorted(b): print('fmt',k,i,a,b);bad+=1
print('entries',n,'problems',bad)
