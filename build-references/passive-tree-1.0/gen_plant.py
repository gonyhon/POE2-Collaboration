# 식물 오라클 트리 산출물: 순서 JSON, PoB XML/코드, vaal.tools 링크, 레벨업 표 행
import sys,json,re,base64,zlib,collections,urllib.parse; sys.path.insert(0,'.')
from plan import *
import plant_val as V
from order_c import order
SELF=sys.argv[1]; TAG=sys.argv[2]
S=json.load(open(SELF))
T=["Guardian of the Wilds","Harbinger of Disaster","Resilient Soul","Lasting Incantations","Wildsurge Incantation","Boundless Growth","Power of the Storm","Night's Bite","Comradery","Practiced Signs","Spiral into Mania","Raw Power","Flow of Life","Hastening Barrier",
   "Overzealous","Flow Like Water","Flow State","Essence of the Storm","Relinquish Your Life","Potent Incantation","Constricting","Heart Tissue","Return to Nature","Dangerous Blossom",
   "Repulsion","Cower Before the First Ones","Ossification","Infused Flesh","Bringer of Order","Deadly Thorns"]
T=[t for t in T if any(k in S for k in resolve(t))]
alloc,seq,rest=order(S,T)
while rest:
    alloc,seq,rest=order(S,T+[[k] for k in sorted(rest,key=lambda k:-(V.dmgval(k)+0.3*V.defval(k)))])
pts=alloc[1:]; NP=len(pts)
assert set(alloc)==set(S),(len(alloc),len(S))
attrs=[k for k in pts if N[k].get('isGenericAttribute')]
# 속성 배정: 지능·힘 위주(식물 주문 젬 힘·지능 86), 덱스는 독성 영역(창) 준비용으로 중반부터 일부
na=len(attrs); pattern=('IS'*40)[:na]
pl=list(pattern)
for i in range(na):
    if i in (12,16,20,24,28) and i<na: pl[i]='D'
pattern=''.join(pl)
amap={k:pattern[i] for i,k in enumerate(attrs)}
tgt=[]
for t,p in seq: tgt+=[t if isinstance(t,str) else '마무리']*len(p)
json.dump({'order':pts,'tgt':tgt,'attr':amap},open('order-%s.json'%TAG,'w'),ensure_ascii=False)
# 전직(오라클): 보이지 않는 길(패시브 포인트 2개 포함) → 덜한 해악 → 운명 정렬 → 얽힌 현실
A=['11335','5571','25092','34313','39659','37782','47190','32905']
ASC=[A[:2],A[:4],A[:6],A[:8],A[:8]]
cuts=[(30,'1단계 (30점)'),(60,'2단계 (60점)'),(85,'3단계 (85점)'),(100,'4단계 (100점)'),(NP,'완성 Lv90 (115점, 전직 패시브 포인트 2 포함)')]
specs=[]
for (n,title),asc in zip(cuts,ASC):
    sel=pts[:n]
    st=[k for k in sel if amap.get(k)=='S']; dx=[k for k in sel if amap.get(k)=='D']; it=[k for k in sel if amap.get(k)=='I']
    nodes=','.join(sorted(sel+asc,key=int))
    specs.append(f'<Spec title="{title}" treeVersion="1_0" classId="11" ascendClassId="1" secondaryAscendClassId="0" nodes="{nodes}" masteryEffects=""><Overrides><AttributeOverride strNodes="{",".join(st)}" dexNodes="{",".join(dx)}" intNodes="{",".join(it)}"/></Overrides></Spec>')
xml='<?xml version="1.0" encoding="UTF-8"?>\n<PathOfBuilding2><Build level="90" targetVersion="0_1" className="Druid" ascendClassName="Oracle" mainSocketGroup="1"/><Tree activeSpec="5">'+''.join(specs)+'</Tree></PathOfBuilding2>'
open('druid_plant_%s.xml'%TAG,'w').write(xml)
open('druid_plant_%s.pobcode'%TAG,'w').write(base64.urlsafe_b64encode(zlib.compress(xml.encode(),9)).decode().rstrip('='))
# vaal.tools 링크
def enc(ids):
    prev=0;bb=bytearray()
    for x in sorted(ids):
        v=x-prev;prev=x
        while True:
            c=v&0x7f;v>>=7
            if v: bb.append(c|0x80)
            else: bb.append(c);break
    return base64.urlsafe_b64encode(bytes(bb)).decode().rstrip('=')
code={'S':'1','D':'2','I':'3'}
def part(n,a):
    ids=sorted([int(k) for k in pts[:n]]+[int(x) for x in a])
    return enc(ids),''.join(code[amap[str(i)]] for i in ids if str(i) in amap)
sp=[]
for (n,t),a in zip(cuts[:-1],ASC[:-1]):
    p,at=part(n,a); sp.append(urllib.parse.urlencode({'n':t,'cls':'druid','asc':'Druid1','p':p,'a':at}))
p,at=part(NP,ASC[-1])
url='https://vaal.tools/passive-tree/?'+urllib.parse.urlencode({'cls':'druid','asc':'Druid1','p':p,'a':at})
url+=''.join('&s='+urllib.parse.quote_plus(x) for x in sp)+'&s='+urllib.parse.quote_plus('n='+cuts[-1][1])+'&si=4'
open('vaal-link-%s.txt'%TAG,'w').write(url+'\n')
# 행
KO=json.load(open('konames-20260918.json'))
rows=[];i=0
for t,p in seq:
    a=i+1;b=i+len(p);i=b
    path=[]
    for k in p[:-1]:
        nm=name(k)
        if path and path[-1][0]==nm: path[-1][1]+=1
        else: path.append([nm,1])
    ps=' → '.join(f'{n}×{c}' if c>1 else n for n,c in path)
    rows.append((a,b,name(p[-1]),KO.get(p[-1],''),(ps+' → ' if ps else '')+name(p[-1]),stats(p[-1]),bool(N[p[-1]].get('unlockConstraint'))))
json.dump(rows,open('rows-%s.json'%TAG,'w'),ensure_ascii=False)
for r in rows: print(r[0],r[1],r[2],r[3],'ORACLE' if r[6] else '')
print('points',NP,'attrs',na,collections.Counter(pattern), 'url len',len(url))
