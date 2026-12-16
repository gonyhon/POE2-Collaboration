from steiner import *
C={ # name: (hit_inc, bleed_mag, bleed_dur, fba_eff, aspd, extra_more)
'Specialised Shots':(.20,0,0,0,0,0),'Heavy Ammunition':(.40,0,0,0,-.05,0),'Remorseless':(.15,0,0,0,0,0),
'Ricochet':(.15,0,0,0,0,0),'Careful Aim':(.20,0,0,0,0,0),'Clean Shot':(.15,0,0,0,0,0),'Short Shot':(.20,0,0,0,0,0),
'Finality':(.21,0,0,0,0,0),'Locked On':(.25,0,0,0,0,0),'Giantslayer':(.30,0,0,0,0,0),'Honed Blade':(.50,0,0,0,0,0),
'Vile Wounds':(.33,0,0,0,0,0),'Wasting':(.30,0,.15,0,0,0),'Bloodletting':(.20,0,0,0,0,0),
'Perfectly Placed Knife':(.30,.30,0,0,0,0),'Full Salvo':(.50,0,0,0,0,0),'Prolonged Assault':(.16,0,0,0,0,0),
'Crushing Verdict':(.50,0,0,0,-.05,0),'Maiming Strike':(.25,0,0,0,0,0),'Personal Touch':(.20,0,0,0,0,0),
'Concussive Attack':(.25,0,0,0,0,0),'Unexpected Finesse':(.20,0,0,0,0,0),'Blinding Strike':(.20,0,0,0,0,0),
'Staggering Wounds':(0,.15,0,0,0,0),'Non Lethal':(0,0,.20,0,0,0),'Strike Fast':(0,.50,0,0,.03,0),
'Lasting Trauma':(0,.30,.20,0,-.05,0),'Scent of Blood':(0,.40,.20,0,0,0),'Pile On':(0,0,0,.30,0,0),
"The Molten One's Gift":(0,0,0,.15,0,0),'Material Solidification':(0,0,0,.15,0,.08),'Dangerous Blossom':(0,0,0,0,0,.10),
'Honed Instincts':(0,0,0,0,.06,0),'Precision Salvo':(0,0,0,0,.06,0),'Agile Succession':(0,0,0,0,.06,0),
'Battle Fever':(.25,0,0,0,0,0),'Swift Flight':(.20,0,0,0,0,0),'Sling Shots':(.20,0,0,0,0,0),'Passthrough Rounds':(.20,0,0,0,0,0),
'Cruel Methods':(.15,0,0,0,0,0),'Kite Runner':(.15,0,0,0,0,0),
}
def dmg(S):
    hi=1.0+sum(C[n][0] for n in S)   # base 100% inc from gear assumed
    bm=1.0+0.5+0.25+sum(C[n][1] for n in S)  # Edyrn 50 + misc 25
    bd=1+sum(C[n][2] for n in S); fe=1+sum(C[n][3] for n in S); asp=1+sum(C[n][4] for n in S)
    more=1+sum(C[n][5] for n in S)
    big=hi*more
    hits=asp*(0.25*hi*more + 0.38*big)     # APR own + Riven(5%) per model proportions
    bleed=big*0.30*bm*min(1.0,0.85+0.15*(bd-1)/0.4+0.0)  # uptime proxy
    taken=1+0.25*fe+0.15
    return (hits+bleed)*taken
def ids(nm): return nid(nm)
have={50986};chosen=[];pts=0
base=dmg([])
while pts<88:
    d={h:0 for h in have};p={};q=collections.deque(have)
    while q:
        u=q.popleft()
        for v in adj[u]:
            if v not in d:d[v]=d[u]+1;p[v]=u;q.append(v)
    best=None
    cur=dmg(chosen)
    for nm in C:
        if nm in chosen: continue
        for k in ids(nm):
            if k not in d: continue
            cost=d[k]
            # notables passed on path also count
            path=[];x=k
            while x not in have: path.append(x);x=p[x]
            gained=[N[y]['name'] for y in path if N[y].get('name') in C and N[y]['name'] not in chosen]
            g=dmg(chosen+gained)/cur-1
            r=g/cost
            if best is None or r>best[0]: best=(r,nm,cost,path,gained,g)
    r,nm,cost,path,gained,g=best
    have|=set(path);chosen+=gained;pts+=cost
    print('%3d pts  +%2d  %-26s gain %.1f%%  (%s)'%(pts,cost,nm,g*100,','.join(gained)))
print('total gain x%.2f'%(dmg(chosen)/base))
