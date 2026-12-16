exec(open('sim.py').read().split("rows=[]")[0])
def two_freeze(policy,N0,R,pand,cold=False,use_pf=True):
    S_pl=3.4/1.25 if cold else 3.4
    PLF=33.89*LV*S_pl; PLC=33.89*LV*3*(3.3/1.25 if cold else 3.3); pen_pl=0 if cold else 0.22
    B_PLF=(0.8*33.89*LV*S_pl*1.5)/(4.9*1.08*0.8*1.2*6.04*1.5) if cold else 0
    t=0;dmg=0;build=0;freezes=[];fu=-1;done=0
    while done<2 and t<200:
        M=1+5*sum(1 for f in freezes if t-f<14)
        if t<fu:
            if policy!='frag' and fu-t>=APPROACH+PLT+SHOT:
                t+=APPROACH+PLT; dmg+=PLC*(0.8*res_factor(R,pen_pl,True,pand)+0.2)
            dmg+=F_EXPL*res_factor(R,0,True,pand)+F_BOLT; t+=SHOT; fu=t; done+=1; continue
        if policy=='frag':
            dmg+=P_HIT*(0.8*res_factor(R,0,False,pand)+0.2)+F_BOLT; t+=2*SHOT; build+=1/N0
        elif use_pf and (M==1 or not cold and True) and (M==1 or policy=='approach_pf_always'):
            dmg+=P_HIT*(0.8*res_factor(R,0,False,pand)+0.2); t+=SHOT; build+=1/N0
        else:
            dmg+=PLF*(0.8*res_factor(R,pen_pl,False,pand)+0.2); t+=PLT; build+=B_PLF/N0
        if build>=M: build=0; freezes.append(t); fu=t+4
    return round(t,1), round(dmg), round(dmg/t,1)
print('정책 | N0 | 보스 | Pand | 두 번째 빙결 폭딜까지 시간(초), 누적 피해(W), 평균 W/초')
for boss,R in [('맵',0.3),('피나클',0.5)]:
    for N0 in (2,4):
        for pand in (False,True):
            for name,kw in [('파편 빙결','frag'),('빙결접근 번개','approach'),('빙결접근 냉기전환','approach')]:
                cold = name.endswith('냉기전환')
                r=two_freeze(kw,N0,R,pand,cold=cold)
                print(f'{name:12} N0={N0} {boss} {"P" if pand else "-"} {r}')
