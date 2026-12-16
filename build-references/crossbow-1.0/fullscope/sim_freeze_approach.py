import itertools,json
# damage units: W (weapon hit). Gemling, supports as in fullscope doc.
LV=1.16
P_HIT=4.9*1.08*1.2          # Permafrost shot (80% cold) — freeze builder supports
F_BOLT=7.2*LV*1.7           # Frag bolts (physical)
F_EXPL=3*14.29*LV*3.3       # Frag explosions when consuming 3 (cold 100%)
PL_CLOSE=33.89*LV*3*3.3     # Plasma 3 bolts close (80% lightning / 20% phys)
PL_FAR=33.89*LV*3.4         # Plasma 1 bolt far
SHOT=0.8; PLT=2.6; APPROACH=0.3; RETREAT=0.5
def res_factor(R,pen,frozen,pand):
    if frozen and pand: return 1+R
    return 1-max(0,R-pen)
def sim(policy,N0,D,R,pen_c,pen_l,pand,T=120.0):
    t=0; dmg=0; build=0.0; freezes=[]  # times of freeze
    frozen_until=-1; events=0; nfreeze=0
    while t<T:
        M=1+5*sum(1 for f in freezes if t-f<14)
        frozen = t<frozen_until
        if frozen and policy=='approach' and frozen_until-t>=APPROACH+PLT+SHOT:
            # plasma close then frag
            t+=APPROACH+PLT
            dmg+=PL_CLOSE*(0.8*res_factor(R,pen_l,True,pand)+0.2)
            dmg+=F_EXPL*res_factor(R,pen_c,True,pand)+F_BOLT; t+=SHOT
            frozen_until=t; t+=RETREAT; continue
        if frozen:
            dmg+=F_EXPL*res_factor(R,pen_c,True,pand)+F_BOLT; t+=SHOT; frozen_until=t; continue
        # not frozen: alternate Permafrost / (Frag bolts or far plasma)
        dmg+=P_HIT*(0.8*res_factor(R,pen_c,False,pand)+0.2); t+=SHOT
        build+=1.0/N0
        if build>=M:
            build=0; freezes.append(t); nfreeze+=1; frozen_until=t+D; continue
        if policy=='far_plasma_mix':
            dmg+=PL_FAR*(0.8*res_factor(R,pen_l,False,pand)+0.2); t+=PLT
        else:
            dmg+=F_BOLT; t+=SHOT
    return dmg/T, nfreeze
def ranged_plasma(R,pen_l,T=120):
    per=PL_FAR*(0.8*res_factor(R,pen_l,False,False)+0.2); return per/PLT
rows=[]
for boss,R in [('맵 보스',0.30),('피나클',0.50)]:
    for N0 in (2,4,8):
        for D in (4,6):
            for pand in (False,True):
                a,na=sim('approach',N0,D,R,0,0.22,pand)
                f,nf=sim('frag',N0,D,R,0,0.22,pand)
                rows.append((boss,N0,D,pand,round(a,1),na,round(f,1),nf))
    rows.append((boss,'-','-','원거리 플라스마만',round(ranged_plasma(R,0.22),1),'','',''))
for r in rows: print(r)
json.dump(rows,open('/tmp/xb/sim_rows.json','w'),ensure_ascii=False)

def sim_mix(N0,D,R,pen_c,pen_l,pand,T=120.0,close=True):
    t=0; dmg=0; build=0.0; freezes=[]; frozen_until=-1; nf=0
    while t<T:
        M=1+5*sum(1 for f in freezes if t-f<14)
        frozen=t<frozen_until
        if frozen:
            if close and frozen_until-t>=APPROACH+PLT+SHOT:
                t+=APPROACH+PLT; dmg+=PL_CLOSE*(0.8*res_factor(R,pen_l,True,pand)+0.2)
            dmg+=F_EXPL*res_factor(R,pen_c,True,pand)+F_BOLT; t+=SHOT; frozen_until=t; t+=RETREAT if close else 0; continue
        # time until stacks expire
        if M>1:
            dmg+=PL_FAR*(0.8*res_factor(R,pen_l,False,pand)+0.2); t+=PLT; continue
        dmg+=P_HIT*(0.8*res_factor(R,pen_c,False,pand)+0.2); t+=SHOT; build+=1.0/N0
        if build>=M: build=0; freezes.append(t); nf+=1; frozen_until=t+D
    return dmg/T,nf
print('--- mix policy: far plasma while threshold raised, freeze when stacks expire ---')
for boss,R in [('맵 보스',0.30),('피나클',0.50)]:
    for N0 in (2,4,8):
        for pand in (False,True):
            a,n=sim_mix(N0,4,R,0,0.22,pand)
            b,n2=sim_mix(N0,4,R,0,0.22,pand,close=False)
            print(boss,N0,'Pand' if pand else '-', 'close',round(a,1),n,' | far-only+frag',round(b,1),n2)
