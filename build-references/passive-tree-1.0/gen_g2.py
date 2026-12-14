# 6차안 G(보수안: 전수 재점검 실행 7, 빙결 3종 유지 + 재사용 계수 2배, 2026-12-13) 순서 생성
import sys,json,re,collections,base64,zlib; sys.path.insert(0,'.')
from plan import *
import pcst_def as P, hybval
from order_c import order
S=json.load(open('final-lv90-ilp-h-R6-nofire-keepg66.json'))
S=[k for k in S if k!=START]
T=["Shattering","Careful Planning","Killer Instinct","Echoing Frost","Engineering Enigma","Specialty Sapper","Immaterial","Thin Ice","Exposed to the Cosmos","Deep Freeze","Nature's Bite","Heavy Frost","Inner Faith","Pliable Flesh","First Principle of the Hollow","Clever Construction","Climate Change","Coming Calamity","Escalating Mayhem","Chakra of Life","Mindful Awareness"]  # 12-13 대곤님: 저레벨에 자연의 이빨이 멀다 → 가까운 피해 노드 먼저. 같은 날 보스 딜 부족 → 얇은 얼음·우주 노출·결빙을 자연의 이빨보다 먼저
val=lambda k: hybval.node_values(k)[0]+0.2*P.defval(k)
alloc,seq,rest=order(S,T)
while rest:
    alloc,seq,rest=order(S,T+[[k] for k in sorted(rest,key=lambda k:-val(k))])
assert len(alloc)-1==113 and set(alloc)-{START}==set(S),(len(alloc))
pts=alloc[1:]
n=0
for t,p in seq:
    print('%3d-%3d %s'%(n+1,n+len(p),t)); n+=len(p)
KO=json.load(open('konames-20260918.json'))
import graph
for k in graph.OVERRIDDEN: KO.pop(k,None)   # 몽크 기준 한글명은 쓰지 않는다
KO.update({resolve(a)[0]:b for a,b in [('Paralysed in Fear','공포로 마비됨'),('Nimble Hands','재빠른 손'),('Shadewalk','그늘걸음'),('Reaping','낫질')]})
KO.update({'34233':'철저한 계획'})
for a,b in [('Echoing Frost','메아리 서리')]:
    for k in resolve(a): KO[k]=b
for a,b in [('Engineering Enigma','공학의 수수께끼'),('Specialty Sapper','공병 특기'),('Catalytic Trigger','기폭 발동'),("Nature's Bite",'자연의 이빨'),('Killer Instinct','살상 본능'),('Echoing Flames','메아리 화염'),('Coming Calamity','다가오는 대재난')]:
    for k in resolve(a): KO[k]=b
# 단계 이름: 각 점이 어느 목표를 향한 경로인지
tgt=[]
for t,p in seq: tgt+= [t if isinstance(t,str) else '마무리']*len(p)
# 레벨 추정: 2차안 문서의 포인트→레벨(vaal.tools, 0.x 기준)
lv={}
for line in open('shadow-trap-levelup-order.md'):
    m=re.match(r'\| (\d+) \| (\d+) \|',line)
    if m: lv[int(m.group(1))]=int(m.group(2))
STAGE=[(1,30,'1단계'),(31,69,'2단계'),(70,96,'3단계'),(97,107,'4단계'),(108,113,'5단계')]
def stage(i): return next(s for a,b,s in STAGE if a<=i<=b)
# 속성 노드 배정(힘 우선, 젬 요구치용 민첩·지능): 누적 6:6/0/0, 12:8/2/2, 21:13/4/4, 28:16/6/6, 32:18/7/7
pattern='SSSSS'+'SSDIDI'+'SDSISSDIS'+'SD'+'ISDIS'+'SDIS'+'DI'
attrs=[k for k in pts if N[k].get('isGenericAttribute')]
assert len(attrs)==33
amap={k:pattern[i] for i,k in enumerate(attrs)}
c=collections.Counter(pattern); assert (c['S'],c['D'],c['I'])==(17,8,8), c
json.dump({'order':pts,'tgt':tgt,'attr':amap},open('order-lv90-g2.json','w'),ensure_ascii=False)
# 전직: 2차안과 동일 순서
old=open('shadow_trap_lv90.xml').read()
oldspecs=re.findall(r'<Spec (.*?)</Spec>',old,re.S)
def ascn(i): return [n for n in re.search(r'nodes="([^"]*)"',oldspecs[i]).group(1).split(',') if N.get(n,{}).get('ascendancyId')]
ASC=[ascn(0),ascn(1),ascn(2),ascn(3),ascn(4)]
cuts=[(30,'1단계 (30점)'),(69,'2단계 (69점)'),(96,'3단계 (96점)'),(107,'4단계 (107점)'),(113,'완성 Lv90 G2: 냉기 엔진 (113점)')]
specs=[]
for (n,title),asc in zip(cuts,ASC):
    sel=pts[:n]
    st=[k for k in sel if amap.get(k)=='S']; dx=[k for k in sel if amap.get(k)=='D']; it=[k for k in sel if amap.get(k)=='I']
    nodes=','.join(sorted(sel+asc,key=int))
    specs.append(f'<Spec title="{title}" treeVersion="1_0" classId="4" ascendClassId="2" secondaryAscendClassId="0" nodes="{nodes}" masteryEffects=""><Overrides><AttributeOverride strNodes="{",".join(st)}" dexNodes="{",".join(dx)}" intNodes="{",".join(it)}"/></Overrides></Spec>')
xml='<?xml version="1.0" encoding="UTF-8"?>\n<PathOfBuilding2><Build level="90" targetVersion="0_1" className="Shadow" ascendClassName="Infiltrator" mainSocketGroup="1"/><Tree activeSpec="5">'+''.join(specs)+'</Tree></PathOfBuilding2>'
open('shadow_trap_lv90_g2.xml','w').write(xml)
open('shadow_trap_lv90_g2.pobcode','w').write(base64.urlsafe_b64encode(zlib.compress(xml.encode(),9)).decode().rstrip('='))
# 요약표 행
rows=[]; i=0
for t,p in seq:
    a=i+1; b=i+len(p); i=b
    path=[]
    for k in p[:-1]:
        nm=name(k)
        if path and path[-1][0]==nm: path[-1][1]+=1
        else: path.append([nm,1])
    ps=' → '.join(f'{n}×{c}' if c>1 else n for n,c in path)
    tn=name(p[-1])
    rows.append((stage(a),a,b,lv.get(a),lv.get(b),tn,KO.get(p[-1],''),(ps+' → ' if ps else '')+tn,stats(p[-1])))
json.dump(rows,open('rows-lv90-g2.json','w'),ensure_ascii=False)
for r in rows: print(r[:8])
print('S/D/I by cut', [(n,sum(1 for k in pts[:n] if amap.get(k)=='S'),sum(1 for k in pts[:n] if amap.get(k)=='D'),sum(1 for k in pts[:n] if amap.get(k)=='I')) for n in (11,20,28,45,58,66,82,93,113)])
