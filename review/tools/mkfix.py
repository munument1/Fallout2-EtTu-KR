"""mkfix.py spec.tsv out.json : spec lines 'file<TAB>id<TAB>kind<TAB>new' ; old pulled from current file."""
import sys,json
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import paths
from msg import parse
from pathlib import Path
KR=paths.KR
def find(rel):
    for p in KR.rglob('*'):
        if p.relative_to(KR).as_posix().lower()==rel.lower(): return p
cache={};out=[]
for line in open(sys.argv[1],encoding='utf-8'):
    line=line.rstrip('\n')
    if not line.strip() or line.startswith('#'): continue
    f,i,k,new=line.split('\t')
    if f not in cache: cache[f]=parse(find(f))[0]
    old=cache[f][i][1].replace('\r\n','\n')
    if old==new: continue
    new.encode('cp949')
    out.append({'file':f,'id':i,'old':old,'new':new,'kind':k,'note':''})
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(len(out))
