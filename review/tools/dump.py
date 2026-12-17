import sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import paths
from msg import *
from pathlib import Path
KR=paths.KR
EN=paths.EN
def find(root,rel):
    for p in root.rglob('*'):
        if p.relative_to(root).as_posix().lower()==rel.lower(): return p
for rel in sys.argv[1:]:
    kd,order,_=parse(find(KR,rel)); ed,_,_=parse(find(EN,rel))
    print(f'##### {rel}')
    for i in order:
        e=ed.get(i,('',''))[1].replace('\r\n','\\n').replace('\n','\\n')
        k=kd[i][1].replace('\r\n','\\n').replace('\n','\\n')
        if not e.strip() and not k.strip(): continue
        print(f'[{i}] EN: {e}\n[{i}] KR: {k}')
