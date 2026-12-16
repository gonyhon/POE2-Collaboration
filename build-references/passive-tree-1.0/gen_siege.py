# 「빙결 접근 플라스마」(용병 젬링) 산출물: 찍는 순서·PoB 코드·vaal 링크·표. POE_CLASS=Mercenary
import sys,json,re,base64,zlib,collections,urllib.parse; sys.path.insert(0,'.')
from plan import *
import siege_val as X
from order_c import order
from vaal_g2 import enc, dec
S=json.load(open('final-siege-lv90.json')); Sset=set(S)
JS=[k for k in S if N[k].get("isJewelSocket")]
T=["Specialised Shots","Heavy Ammunition","Careful Aim","Prolonged Assault","Lockdown","Blur","Catlike Agility","Pin their Motivation","Giantslayer","Crushing Verdict","Swift Flight","Battle Fever","Impact Force","Behemoth","Unbending","Ancestral Blockade","Heart Tissue"]
alloc,seq,_r=order(S,T)
rest=[k for k in S if k not in set(alloc)]
while rest:
    A=set(alloc); dist={a:0 for a in A}; prev={a:None for a in A}; q=collections.deque(A)
    while q:
        u=q.popleft()
        for w in adj[u]:
            if w in Sset and w not in dist: dist[w]=dist[u]+1; prev[w]=u; q.append(w)
    k=min([r for r in rest if r in dist],key=lambda r:(dist[r],-(X.dmgval(r)+4*X.defval(r))))
    p=[];u=k
    while prev[u] is not None: p.append(u);u=prev[u]
    p.reverse(); alloc+=p; seq.append(((name(k) or '보석 소켓'),p)); rest=[r for r in rest if r not in set(alloc)]
assert len(alloc)-1==113 and set(alloc)==Sset, len(alloc)
pts=alloc[1:]
attrs=[k for k in pts if N[k].get('isGenericAttribute')]
pat=['S' if i%2==0 else 'D' for i in range(len(attrs))]   # 석궁 젬은 힘·민첩 동시 요구 → 번갈아
amap={k:pat[i] for i,k in enumerate(attrs)}
json.dump({'order':pts,'attr':amap},open('order-siege-lv90.json','w'))
lv={}
for line in open('shadow-trap-levelup-order.md'):
    m=re.match(r'\| (\d+) \| (\d+) \|',line)
    if m: lv[int(m.group(1))]=int(m.group(2))
lv[113]=90
# 젬링: 시작 55536 → 품질 34882 → Essence of Virtue 11641 → 품질 55582 → Implanted Gems 60287 → 품질 45248 → Advanced Thaumaturgy 14429 → 3084 → Gem Studded 30996
ASC=['7120','43131','61973','25172','3704','32559','46535','40719','17646']
ascuts=[3,5,7,9]
cuts=[(30,'1단계 (30점)'),(69,'2단계 (69점, 약 Lv54)'),(96,'3단계 (96점)'),(107,'4단계 (107점)'),(113,'완성 Lv90 (113점)')]
specs=[]
for i,(c,title) in enumerate(cuts):
    sel=pts[:c]; asc=ASC[:ascuts[min(i,3)]]
    st=[k for k in sel if amap.get(k)=='S']; dx=[k for k in sel if amap.get(k)=='D']
    nodes=','.join(sorted(sel+asc,key=int))
    specs.append(f'<Spec title="{title}" treeVersion="1_0" classId="9" ascendClassId="2" secondaryAscendClassId="0" nodes="{nodes}" masteryEffects=""><Overrides><AttributeOverride strNodes="{",".join(st)}" dexNodes="{",".join(dx)}" intNodes=""/></Overrides></Spec>')
xml='<?xml version="1.0" encoding="UTF-8"?>\n<PathOfBuilding2><Build level="90" targetVersion="0_1" className="Mercenary" ascendClassName="Witchhunter" mainSocketGroup="1"/><Tree activeSpec="5">'+''.join(specs)+'</Tree></PathOfBuilding2>'
open('siege_witchhunter_lv90.xml','w').write(xml)
open('siege_witchhunter_lv90.pobcode','w').write(base64.urlsafe_b64encode(zlib.compress(xml.encode(),9)).decode().rstrip('='))
code={'S':'1','D':'2','I':'3'}
def part(n,a):
    ids=sorted([int(k) for k in pts[:n]]+[int(x) for x in a])
    at=''.join(code[amap[str(i)]] for i in ids if str(i) in amap)
    return enc(ids),at
sp=[]
for i,(n,t) in enumerate(cuts[:-1]):
    p,at=part(n,ASC[:ascuts[min(i,3)]])
    sp.append(urllib.parse.urlencode({'n':t,'cls':'mercenary','asc':'Mercenary2','p':p,'a':at}))
p,at=part(113,ASC)
url='https://vaal.tools/passive-tree/?'+urllib.parse.urlencode({'cls':'mercenary','asc':'Mercenary2','p':p,'a':at})
url+=''.join('&s='+urllib.parse.quote_plus(x) for x in sp)+'&s='+urllib.parse.quote_plus('n='+cuts[-1][1])+'&si=4'
open('vaal-link-siege-lv90.txt','w').write(url+'\n')
rows=[]; i=0
for t,p in seq:
    a=i+1; b=i+len(p); i=b
    path=[]
    for k in p[:-1]:
        nm=name(k) or '보석 소켓'
        if path and path[-1][0]==nm: path[-1][1]+=1
        else: path.append([nm,1])
    rows.append((a,b,lv.get(a),lv.get(b),name(p[-1]) or '보석 소켓',' → '.join(f'{x}×{c}' if c>1 else x for x,c in path),stats(p[-1])))
json.dump(rows,open('rows-siege-lv90.json','w'),ensure_ascii=False)
for r in rows: print(r[:5])
print(len(url))
