# 점화 뇌진탕 덫 Lv90 트리: 레벨업 순서·단계·vaal 링크 생성 (2026-12-24)
import sys,json,base64,urllib.parse; sys.path.insert(0,'.')
from plan import *
import firval, pcst_def
sel=set(json.load(open(sys.argv[1]))); sel.discard(START)
def enc(ids):
    prev=0;bb=bytearray()
    for x in sorted(ids):
        v=x-prev;prev=x
        while True:
            c=v&0x7f;v>>=7
            if v: bb.append(c|0x80)
            else: bb.append(c);break
    return base64.urlsafe_b64encode(bytes(bb)).decode().rstrip('=')
# 탐욕 순서: 선택 집합 안에서 (가치/경로 길이)가 가장 큰 목표부터. 초반은 피해 우선, 방어는 0.6배.
alloc=[START]; order=[]
import os
def v(k): return firval.node_values(k)[0]+0.6*pcst_def.defval(k)+(4 if N[k].get('isJewelSocket') else 0)
PRE=json.load(open('order-fire-ignite-lv90.json'))['order'] if os.environ.get('KEEPORDER') else None
if PRE: order=PRE
while len(order)<len(sel):
    dist,prev=msbfs(alloc); best=None
    for k in sel-set(order):
        if k not in dist: continue
        path=[];u=k
        while prev[u] is not None:
            path.append(u); u=prev[u]
        if any(p not in sel for p in path): continue
        score=sum(v(p) for p in path)/len(path)
        if best is None or score>best[0]: best=(score,k,path[::-1])
    for p in best[2]:
        if p not in order: order.append(p); alloc.append(p)
attrs=[k for k in order if N[k].get('isGenericAttribute')]
pat='21112111121212112111121111211112121'   # 현재 캐릭터(냉기) 실제 트리의 속성 선택 비율을 따름
amap={k:pat[i%len(pat)] for i,k in enumerate(attrs)}
ASC=[[45406,30803,52001],[45406,30803,52001,36668,58418],[45406,30803,52001,36668,58418,56451,38263],[45406,30803,52001,36668,58418,56451,38263,43555,42151]]
cuts=[(30,'1단계 30점 (1차 전직 무렵)',ASC[0]),(60,'2단계 60점 (2차 전직 무렵)',ASC[1]),(90,'3단계 90점 (3차 전직 무렵)',ASC[2]),(113,'완성 Lv90 점화 뇌진탕 (113점)',ASC[3])]
def part(n,a):
    ids=sorted([int(k) for k in order[:n]]+a)
    at=''.join(amap[str(i)] for i in ids if str(i) in amap)
    return enc(ids),at
sp=[]
for n,t,a in cuts[:-1]:
    p,at=part(n,a); sp.append(urllib.parse.urlencode({'n':t,'cls':'shadow','asc':'Shadow2','p':p,'a':at}))
p,at=part(113,cuts[-1][2])
url='https://vaal.tools/passive-tree/?'+urllib.parse.urlencode({'cls':'shadow','asc':'Shadow2','p':p,'a':at})
url+=''.join('&s='+urllib.parse.quote_plus(x) for x in sp)+'&s='+urllib.parse.quote_plus('n='+cuts[-1][1])+'&si=3'
open('vaal-link-fire-ignite-lv90.txt','w').write(url+'\n')
json.dump({'order':order,'attr':amap},open('order-fire-ignite-lv90.json','w'))
# 단계별 노터블
ko=json.load(open('konames-20260918.json')) if True else {}
prevn=0
for n,t,a in cuts:
    nts=[name(k) for k in order[prevn:n] if N[k].get('isNotable') or N[k].get('isKeystone') or N[k].get('isJewelSocket')]
    print(t,':',', '.join(nts)); prevn=n
print(url[:120],len(url))
