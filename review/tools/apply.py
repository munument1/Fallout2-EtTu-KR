"""Apply fix JSONs to Korean msg/cuts files. Usage: apply.py out1.json [...]"""
import sys,json,re,collections
from pathlib import Path
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import paths
from msg import read
KR=paths.KR
def find(rel):
    for p in KR.rglob('*'):
        if p.relative_to(KR).as_posix().lower()==rel.lower(): return p
fixes=[]
for j in sys.argv[1:]: fixes+=json.load(open(j))
byfile=collections.defaultdict(list)
for f in fixes: byfile[f['file'].lower()].append(f)
ok=0; fail=[]
fmt=re.compile(r'%[0-9$]*[sdc]')
for rel,fl in byfile.items():
    p=find(rel)
    if not p: fail+=[(rel,'nofile')]; continue
    raw=p.read_bytes(); text=raw.decode('cp949')
    if rel.startswith('cuts/'):
        sep='\r\n' if '\r\n' in text else '\n'
        lines=text.split(sep)
        for f in fl:
            old=f['old'].replace('\r\n','\n'); new=f['new'].replace('\r\n','\n')
            idx=[i for i,l in enumerate(lines) if l==old]
            if len(idx)!=1: fail.append((rel,f['id'],'match%d'%len(idx))); continue
            if '\n' in new: fail.append((rel,f['id'],'newline')); continue
            lines[idx[0]]=new; ok+=1
        text=sep.join(lines)
    else:
        for f in fl:
            old=f['old'].replace('\r\n','\n').replace('\n','\r\n'); new=f['new'].replace('\r\n','\n').replace('\n','\r\n')
            if '{' in new or '}' in new: fail.append((rel,f['id'],'brace')); continue
            if sorted(fmt.findall(old))!=sorted(fmt.findall(new)) and f['id'] not in ('620',):
                fail.append((rel,f['id'],'fmt',f['old'],f['new'])); continue
            pat=re.compile(r'(\{\s*'+re.escape(str(f['id']))+r'\s*\}\s*\{[^}]*\}\s*\{)'+re.escape(old)+r'(\})')
            m=pat.findall(text)
            if len(m)!=1: fail.append((rel,f['id'],'match%d'%len(m))); continue
            text=pat.sub(lambda mm: mm.group(1)+new+mm.group(2), text); ok+=1
    try: p.write_bytes(text.encode('cp949'))
    except UnicodeEncodeError as e: fail.append((rel,'encode',str(e)))
print('applied',ok,'failed',len(fail))
for x in fail: print(x)
