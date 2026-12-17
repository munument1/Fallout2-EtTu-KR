import re
from pathlib import Path
ENTRY = re.compile(r'\{([^}]*)\}\s*\{([^}]*)\}\s*\{([^}]*)\}', re.S)
def read(p):
    raw = Path(p).read_bytes()
    for enc in ('utf-8-sig','cp949'):
        try: return raw.decode(enc), enc
        except UnicodeDecodeError: pass
    return raw.decode('cp949','replace'), 'bad'
def strip_comments(t):
    # lines starting with # are comments only outside braces; approximate: remove lines whose first non-space char is '#'
    out=[];depth=0
    for line in t.splitlines(True):
        if depth==0 and line.lstrip().startswith('#'): continue
        depth += line.count('{')-line.count('}')
        out.append(line)
    return ''.join(out)
def parse(p):
    t,enc = read(p)
    d={}
    order=[]
    for m in ENTRY.finditer(strip_comments(t)):
        k=m.group(1).strip()
        d[k]=(m.group(2),m.group(3)); order.append(k)
    return d,order,enc
def pairs(kr_root, en_root):
    en={p.relative_to(en_root).as_posix().lower():p for p in Path(en_root).rglob('*.msg')}
    for p in sorted(Path(kr_root).rglob('*.msg')):
        k=p.relative_to(kr_root).as_posix().lower()
        yield k,p,en.get(k)
