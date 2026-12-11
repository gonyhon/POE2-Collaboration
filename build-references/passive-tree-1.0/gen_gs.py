# 양손검 「칼날 무덤」(듀얼리스트 기사) 산출물: 순서·PoB·표. POE_CLASS=Duelist 로 실행.
import sys,json,re,base64,zlib,collections; sys.path.insert(0,'.')
from plan import *
import gs_val as X
from order_c import order
S=json.load(open('final-gs-lv90.json')); Sset=set(S)
# 순서: 지정 목록(초반 피해·생존 → 폐쇄 → 전탄발사 …). 완성 트리 안에서만 잇는다.
T=["Guts and Glory","Heavy Weaponry","Overwhelm","Devastation","Brutal","Hard to Kill","Smash","Throne of Blades","Blademaster","Singular Purpose","Cruel Methods","Flip the Script","Cranial Impact","Crushing Verdict","Impact Force","Shattering Blow","Unbending","Reverberating Impact","Behemoth","Blazing Arms","Battle Fever","Guided Hand"]
alloc,seq,_r=order(S,T)
rest=[k for k in S if k not in set(alloc)]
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
pat=['S' if i%2==0 else 'D' for i in range(n)]
amap={k:pat[i] for i,k in enumerate(attrs)}
json.dump({'order':pts,'attr':amap},open('order-gs-lv90.json','w'))
lv={}
for line in open('shadow-trap-levelup-order.md'):
    m=re.match(r'\| (\d+) \| (\d+) \|',line)
    if m: lv[int(m.group(1))]=int(m.group(2))
lv[113]=90
ASC=['39383','60949','7040','62406','52121','15395','52006','55891','39210']  # 기사(PoB 0.25.0 트리 ID): 시작, 영광 생성→Glorious Entrance→영광 생성→Lead the Crusade, 동료 피해→Esteemed Mentor, 방어→Honourbound
ascuts=[3,5,7,9]
cuts=[(30,'1단계 (30점)'),(69,'2단계 (69점)'),(96,'3단계 (96점)'),(107,'4단계 (107점)'),(113,'완성 Lv90 (113점)')]
specs=[]
for i,(c,title) in enumerate(cuts):
    sel=pts[:c]; asc=ASC[:ascuts[min(i,3)]]
    st=[k for k in sel if amap.get(k)=='S']; dx=[k for k in sel if amap.get(k)=='D']; it=[k for k in sel if amap.get(k)=='I']
    nodes=','.join(sorted(sel+asc,key=int))
    specs.append(f'<Spec title="{title}" treeVersion="1_0" classId="3" ascendClassId="2" secondaryAscendClassId="0" nodes="{nodes}" masteryEffects=""><Overrides><AttributeOverride strNodes="{",".join(st)}" dexNodes="{",".join(dx)}" intNodes="{",".join(it)}"/></Overrides></Spec>')
xml='<?xml version="1.0" encoding="UTF-8"?>\n<PathOfBuilding2><Build level="90" targetVersion="0_1" className="Duelist" ascendClassName="Knight" mainSocketGroup="1"/><Tree activeSpec="5">'+''.join(specs)+'</Tree></PathOfBuilding2>'
open('twohand_blades_lv90.xml','w').write(xml)
open('twohand_blades_lv90.pobcode','w').write(base64.urlsafe_b64encode(zlib.compress(xml.encode(),9)).decode().rstrip('='))
rows=[]; i=0
for t,p in seq:
    a=i+1; b=i+len(p); i=b
    path=[]
    for k in p[:-1]:
        nm=name(k)
        if path and path[-1][0]==nm: path[-1][1]+=1
        else: path.append([nm,1])
    rows.append((a,b,lv.get(a),lv.get(b),name(p[-1]),' → '.join(f'{x}×{c}' if c>1 else x for x,c in path),stats(p[-1])))
json.dump(rows,open('rows-gs-lv90.json','w'))
for r in rows: print(r[:6])
print('attr',dict(collections.Counter(pat)))
