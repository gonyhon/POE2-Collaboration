# 석궁 「빙결 파쇄 사격」(듀얼리스트 마스터 앳 암즈) 산출물: 순서·PoB·표. POE_CLASS=Duelist 로 실행.
import sys,json,re,base64,zlib,collections; sys.path.insert(0,'.')
from plan import *
import xb_val as X
from order_c import order
S=json.load(open('final-xb-lv90.json')); Sset=set(S)
# 탐욕 순서: (피해 + 4×생존) / 경로 점수
alloc=[START]; seq=[]
nots=[k for k in S if N[k].get('isNotable') and not N[k].get('isGenericAttribute')]
while True:
    A=set(alloc); dist={a:0 for a in A}; prev={a:None for a in A}; q=collections.deque(A)
    while q:
        u=q.popleft()
        for w in adj[u]:
            if w in Sset and w not in dist: dist[w]=dist[u]+1; prev[w]=u; q.append(w)
    cand=[k for k in nots if k not in A]
    if not cand: break
    def score(k):
        p=[];u=k
        while prev[u] is not None: p.append(u);u=prev[u]
        v=sum(X.dmgval(x)+4*X.defval(x) for x in p)
        return v/len(p)
    k=max(cand,key=score); p=[];u=k
    while prev[u] is not None: p.append(u);u=prev[u]
    p.reverse(); alloc+=p; seq.append((name(k),p))
rest=[k for k in S if k not in set(alloc)]
alloc2,seq2,rest2=order(S,[[k] for k in sorted(rest,key=lambda k:-(X.dmgval(k)+4*X.defval(k)))])
# order()는 처음부터 다시 잇므로, 남은 것만 이어 붙인다
while rest:
    A=set(alloc); dist={a:0 for a in A}; prev={a:None for a in A}; q=collections.deque(A)
    while q:
        u=q.popleft()
        for w in adj[u]:
            if w in Sset and w not in dist: dist[w]=dist[u]+1; prev[w]=u; q.append(w)
    k=min([r for r in rest if r in dist],key=lambda r:(dist[r],-(X.dmgval(r)+4*X.defval(r))))
    p=[];u=k
    while prev[u] is not None: p.append(u);u=prev[u]
    p.reverse(); alloc+=p; seq.append((name(k),p)); rest=[r for r in rest if r not in set(alloc)]
assert len(alloc)-1==113 and set(alloc)==Sset
pts=alloc[1:]
attrs=[k for k in pts if N[k].get('isGenericAttribute')]
n=len(attrs)
# 힘·민첩 번갈아(석궁 젬은 힘·민첩 동시 요구), 지능은 뒤쪽 3개
pat=[]; 
for i in range(n-3): pat.append('S' if i%2==0 else 'D')
pat+=['I','I','I']
amap={k:pat[i] for i,k in enumerate(attrs)}
json.dump({'order':pts,'attr':amap},open('order-xb-lv90.json','w'))
lv={}
for line in open('shadow-trap-levelup-order.md'):
    m=re.match(r'\| (\d+) \| (\d+) \|',line)
    if m: lv[int(m.group(1))]=int(m.group(2))
lv[113]=90
ASC=['62386','42459','635','54987','34463','50042','45394','30726','27144']  # 시작, 공격 속도→전쟁의 교훈→겨울과 하나, 패시브 포인트→다재다능한 대가, 방어→성장기→공격 피해
ascuts=[3,5,7,9]
cuts=[(30,'1단계 (30점)'),(69,'2단계 (69점)'),(96,'3단계 (96점)'),(107,'4단계 (107점)'),(113,'완성 Lv90 (113점)')]
specs=[]
for i,(c,title) in enumerate(cuts):
    sel=pts[:c]; asc=ASC[:ascuts[min(i,3)]]
    st=[k for k in sel if amap.get(k)=='S']; dx=[k for k in sel if amap.get(k)=='D']; it=[k for k in sel if amap.get(k)=='I']
    nodes=','.join(sorted(sel+asc,key=int))
    specs.append(f'<Spec title="{title}" treeVersion="1_0" classId="3" ascendClassId="1" secondaryAscendClassId="0" nodes="{nodes}" masteryEffects=""><Overrides><AttributeOverride strNodes="{",".join(st)}" dexNodes="{",".join(dx)}" intNodes="{",".join(it)}"/></Overrides></Spec>')
xml='<?xml version="1.0" encoding="UTF-8"?>\n<PathOfBuilding2><Build level="90" targetVersion="0_1" className="Duelist" ascendClassName="Master at Arms" mainSocketGroup="1"/><Tree activeSpec="5">'+''.join(specs)+'</Tree></PathOfBuilding2>'
open('crossbow_freeze_lv90.xml','w').write(xml)
open('crossbow_freeze_lv90.pobcode','w').write(base64.urlsafe_b64encode(zlib.compress(xml.encode(),9)).decode().rstrip('='))
rows=[]; i=0
for t,p in seq:
    a=i+1; b=i+len(p); i=b
    path=[]
    for k in p[:-1]:
        nm=name(k)
        if path and path[-1][0]==nm: path[-1][1]+=1
        else: path.append([nm,1])
    rows.append((a,b,lv.get(a),lv.get(b),name(p[-1]),' → '.join(f'{x}×{c}' if c>1 else x for x,c in path),stats(p[-1])))
json.dump(rows,open('rows-xb-lv90.json','w'))
for r in rows: print(r[:6])
print('attr',collections.Counter(pat))
