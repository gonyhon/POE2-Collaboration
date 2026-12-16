exec(open('sim.py').read().split("rows=[]")[0])
# cold-converted plasma: 80% cold 20% phys. Elemental Focus removed (needs ailments) -> S 3.4/1.25; optional Freeze support swap
def run(N0,R,pand,cold=True,use_pf=True,freeze_sup=True,T=120.0,close=True):
    S_pl=3.4/1.25 if cold else 3.4
    PLF=33.89*LV*S_pl; PLC=33.89*LV*3*(3.3/1.25 if cold else 3.3)
    pen_pl=0.0 if cold else 0.22
    # buildup units: 1.0 = one Permafrost shot
    B_PF=1.0; B_PLF=(0.8*33.89*LV*S_pl*(1.5 if freeze_sup else 1.0))/(4.9*1.08*0.8*1.2*6.04*1.5) if cold else 0
    t=0;dmg=0;build=0;freezes=[];fu=-1;nf=0
    while t<T:
        M=1+5*sum(1 for f in freezes if t-f<14)
        if t<fu:
            if close and fu-t>=APPROACH+PLT+SHOT:
                t+=APPROACH+PLT; dmg+=PLC*(0.8*res_factor(R,pen_pl,True,pand)+0.2)
            dmg+=F_EXPL*res_factor(R,0,True,pand)+F_BOLT; t+=SHOT; fu=t; t+=RETREAT if close else 0; continue
        if use_pf and M==1:
            dmg+=P_HIT*(0.8*res_factor(R,0,False,pand)+0.2); t+=SHOT; build+=B_PF/N0
        else:
            dmg+=PLF*(0.8*res_factor(R,pen_pl,False,pand)+0.2); t+=PLT; build+=B_PLF/N0
        if build>=M: build=0; freezes.append(t); nf+=1; fu=t+D_ if False else t+4
    return round(dmg/T,1),nf
print('B_PLF ratio (plasma far hit in Permafrost-shot units):', round((0.8*33.89*LV*3.4/1.25*1.5)/(4.9*1.08*0.8*1.2*6.04*1.5),2))
for boss,R in [('맵',0.3),('피나클',0.5)]:
    for N0 in (2,4,8):
        for pand in (False,True):
            l=run(N0,R,pand,cold=False)
            c=run(N0,R,pand,cold=True)
            c2=run(N0,R,pand,cold=True,use_pf=False)
            print(boss,N0,'P' if pand else '-', '번개(기존)',l,' 냉기전환',c,' 냉기전환·영구결빙없이',c2)
