import sys,re,collections
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import paths
from msg import *
KR=str(paths.KR)
EN=str(paths.EN)
stats=collections.Counter(); issues=collections.defaultdict(list)
hang=re.compile('[가-힣]')
for k,kp,ep in pairs(KR,EN):
    if not ep: issues['no_en'].append(k); continue
    kd,_,enc=parse(kp); ed,_,_=parse(ep)
    stats['files']+=1; stats[enc]+=1
    for i in ed:
        if i not in kd: issues['missing'].append((k,i))
    for i in kd:
        if i not in ed: issues['extra'].append((k,i)); continue
        stats['entries']+=1
        et=ed[i][1]; kt=kd[i][1]
        if et.strip() and not hang.search(kt) and re.search('[a-zA-Z]{4,}',kt): issues['untrans'].append((k,i,kt[:60]))
        for pat in (r'%[sd]',r'\$\w+'):
            if sorted(re.findall(pat,et))!=sorted(re.findall(pat,kt)): issues['fmt'].append((k,i,et[:50],kt[:50]))
        en_n=re.findall(r'\d+',et); kr_n=re.findall(r'\d+',kt)
        if set(en_n)-set(kr_n): issues['num'].append((k,i,et[:70],kt[:70]))
        if ed[i][0].strip()!=kd[i][0].strip(): issues['sound'].append((k,i))
print(stats)
for c,v in issues.items(): print(c,len(v))
import json; json.dump({k:v for k,v in issues.items()},open(str(paths.OUT/'scan.json'),'w'),ensure_ascii=False,indent=0)
