import sys,re,json
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import paths
from msg import parse
KR=str(paths.KR/'game/PIPBOY.msg')
EN=str(paths.EN/'game/PIPBOY.msg')
kd,_,_=parse(KR); ed,_,_=parse(EN)
fixes=[]; odd=[]
for i,(s,t) in ed.items():
    if t.strip() in ('**END-PAR**','**END-DISK**'):
        if kd[i][1]!=t: fixes.append({'file':'game/pipboy.msg','id':i,'old':kd[i][1],'new':t,'kind':'오역','note':'엔진이 영어 표식으로만 문단/디스크 끝을 인식','en':t})
for i,(s,t) in kd.items():
    if re.fullmatch(r'\s*\*\*[^*]*(끝|종료)\*\*\s*',t) and ed[i][1].strip() not in ('**END-PAR**','**END-DISK**'): odd.append((i,t,ed[i][1]))
json.dump(fixes,open(str(paths.OUT/'g4_markers.json'),'w'),ensure_ascii=False)
print(len(fixes),odd)
