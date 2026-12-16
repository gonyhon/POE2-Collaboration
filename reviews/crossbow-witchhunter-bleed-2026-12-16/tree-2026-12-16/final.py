import re
from steiner import *
import json
ko=json.load(open('/tmp/konames.json'))
order=['Remorseless','Ricochet','Heavy Ammunition','Careful Aim','Perfectly Placed Knife','Wasting','Locked On','Prolonged Assault','Short Shot','Vile Wounds','Clean Shot','Strike Fast','Honed Instincts','Honed Blade','Material Solidification','Blinding Strike','Non Lethal','Staggering Wounds']
have={50986};cum=0
def inc(have,nm):
    d={h:0 for h in have};p={};q=collections.deque(have)
    while q:
        u=q.popleft()
        for v in adj[u]:
            if v not in d:d[v]=d[u]+1;p[v]=u;q.append(v)
    k=nid(nm)[0];path=[];x=k
    while x not in have: path.append(x);x=p[x]
    return path
for nm in order:
    k=nid(nm)[0]
    if k in have: print('   (on path) ',nm); continue
    path=inc(have,nm);have|=set(path);cum=len(have)-1
    print('%3d %-24s %s | %s'%(cum,nm,ko.get(str(k)),' / '.join(N[k]['stats'])[:90]))
print('total',len(have)-1)
print('notables on path:',[N[x]['name'] for x in have if N[x].get('isNotable')])
strs=sum(1 for x in have if any('Strength' in s for s in N[x].get('stats',[])))
print('attr-ish nodes',[ (N[x]['name'],N[x]['stats']) for x in have if N[x].get('stats') and all(re.match(r'\+\d+ to (Strength|Dexterity|Intelligence)',s) for s in N[x]['stats'])][:40] if False else '')
for nm in ['Aggravation','Pile On','Finality','Specialised Shots','Full Salvo','Giantslayer','Rapid Reload','Goring','Unbending','Behemoth','Chakra of Life','Infused Flesh','Lasting Trauma','Scent of Blood','Bloodletting','Bleeding Out']:
    try: print('  +%2d %s (%s)'%(len(inc(have,nm)),nm,ko.get(str(nid(nm)[0]))))
    except Exception as e: print(nm,e)
