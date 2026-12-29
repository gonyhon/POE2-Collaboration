# 탐욕 초기 트리: (가치 합 / 경로 길이)가 최대인 목표를 차례로 연결
import json,re,sys,collections
MARG,OUT,START,BUDGET,DEFMIN=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
s=open('/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src/TreeData/1_0/tree.lua',encoding='utf-8').read()
N={};adj=collections.defaultdict(set)
for m in re.finditer(r'\n\t\t\[(\d+)\]=\{(.*?)\n\t\t\}',s,re.S):
    b=m.group(2); nid=int(m.group(1))
    conn=[int(x) for x in re.findall(r'id=(\d+)',re.search(r'connections=\{(.*?)\n\t\t\t\}',b,re.S).group(1))] if 'connections=' in b else []
    N[nid]=dict(asc='ascendancyName' in b, conn=conn, mastery='isMastery=true' in b, start='classesStart' in b)
for k,v in N.items():
    for c in v['conn']:
        if c in N and not N[c]['asc'] and not v['asc'] and not N[c]['mastery'] and not v['mastery']: adj[k].add(c); adj[c].add(k)
M=json.load(open(MARG)); base=M['base']; mv={int(k):v for k,v in M['nodes'].items()}
life0=base['life']+base['es']
def v(k,lifeneed):
    x=mv.get(k); 
    if not x: return 0
    return x['s']+(0.02*(x['life']+x['es']) if lifeneed>0 else 0)
sel={START}; life=life0
from collections import deque
while len(sel)-1<BUDGET:
    need=DEFMIN-life
    prev={u:None for u in sel}; q=deque(sel)
    while q:
        u=q.popleft()
        for w in adj[u]:
            if w not in prev and not (N[w]['start'] and w!=START): prev[w]=u; q.append(w)
    best=None
    for t in prev:
        if t in sel: continue
        p=[];u=t
        while u not in sel: p.append(u); u=prev[u]
        if len(p)>BUDGET-(len(sel)-1) or len(p)>12: continue
        sc=sum(v(x,need) for x in p)/len(p)
        if best is None or sc>best[0]: best=(sc,p)
    if not best or best[0]<=0: break
    for x in best[1]:
        sel.add(x); life+=(mv[x]['life']+mv[x]['es']) if x in mv else 0
out=sorted(x for x in sel if x!=START)
json.dump(out,open(OUT,'w')); print('greedy',len(out),'life',round(life),'pred',round(sum(mv[x]['s'] for x in out if x in mv),1))
