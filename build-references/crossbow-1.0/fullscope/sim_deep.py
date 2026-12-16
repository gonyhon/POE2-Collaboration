# deep-dive sim: freeze-approach plasma with freeze buffs, double barrel, attack speed
LV=1.16
def rf(R,pen,frozen,pand): return (1+R) if (frozen and pand) else 1-max(0,R-pen)
def run(R,pand,N0=3,D=4.0,aspd=0.2,dbl=False,gain=0.7,buffdur=10,close_dist_time=0.8,T=None,stop_after=None):
    SHOT=0.65/(1+aspd); PLT=(0.645+2.0)/(1+aspd)
    S_far=3.4/1.15 if dbl else 3.4      # double barrel replaces Overchannel(1.15)
    S_close=S_far*1.30/1.35             # close combat vs longshot? keep: far uses Longshot? we use Close Combat in kit -> far shots lose 30%
    S_far_eff=S_far/1.30                # far shots don't get Close Combat
    PL1=33.89*LV; F_EX=3*14.29*LV*3.3; F_B=7.2*LV*1.7; P_HIT=4.9*1.08*1.2
    t=0;dmg=0;build=0;fz=[];fu=-1;buff_until=-1;nf=0;cl=0
    def g(): return 1+gain if t<buff_until else 1
    while True:
        if T and t>=T: break
        if stop_after and cl>=stop_after: break
        M=1+5*sum(1 for f in fz if t-f<14)
        if t<fu:
            rem=fu-t; t+=close_dist_time; nplas=0
            while True:
                need=PLT+SHOT if nplas==0 else PLT+SHOT
                if fu-t>=need and nplas<(2 if dbl else 1):
                    t+=PLT; dmg+=PL1*3*S_close*(0.8*rf(R,0.22,True,pand)+0.2)*g(); nplas+=1
                else: break
            dmg+=(F_EX*rf(R,0,True,pand)+F_B)*g(); t+=SHOT; fu=t; cl+=1; t+=0.5; continue
        if M==1:
            dmg+=P_HIT*(0.8*rf(R,0,False,pand)+0.2); t+=SHOT; build+=1/N0
        else:
            dmg+=PL1*S_far_eff*(0.8*rf(R,0.22,False,pand)+0.2)*g(); t+=PLT
        if build>=M: build=0; fz.append(t); fu=t+D; buff_until=t+buffdur; nf+=1
    return t,dmg
print('조건 | 두번째 빙결까지(초, 누적W) | 120초 평균 W/초')
for boss,R in [('맵',0.3),('피나클',0.5)]:
  for pand in (False,True):
    for D in (4.0,6.0):
      for dbl in (False,True):
        for gain in (0.0,0.7):
          t2,d2=run(R,pand,D=D,dbl=dbl,gain=gain,stop_after=2)
          t1,d1=run(R,pand,D=D,dbl=dbl,gain=gain,T=120)
          print(f"{boss} {'Pand' if pand else '-   '} 빙결{D:.0f}s {'DB' if dbl else '--'} 버프{gain:.1f} | {t2:5.1f}s {d2:6.0f} | {d1/t1:5.1f}")
