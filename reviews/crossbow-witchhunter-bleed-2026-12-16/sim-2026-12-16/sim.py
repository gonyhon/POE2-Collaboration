"""시간 기반 보스 루프 시뮬레이션(추정). 빙결 없음, 비상 재장전 45초 쿨, 치명 재시도 횟수 제한.
단위는 model_wh.py와 같은 W(상대값). 비치명·비상재장전 없는 평균 HVR = 82/(3.5*1.31*1.25) = 14.3W."""
import random
BASE=82/(3.5*1.31*1.25)      # 평균 굴림, 비치명, 비상 재장전 없음
APR_HIT=0.91*1.3*1.24*1.2*(1+0.2*2.5)   # model_wh와 같은 APR 1발
APR_RATE=2.0*4.25            # 초당 APR 명중
T_HVR=0.6                    # 고속 탄환 1발에 쓰는 시간(가정)
BM=2.05; TAKEN=1.40; LAYER=1.30*1.30/(1-0.15)
def run(crit=0.2, riven=0.05, keep_max=True, tries=3, T=180, seed=1):
    rnd=random.Random(seed); t=0.0; dt=0.05
    er_ready=0.0; er_until=-1; rv=0.0; rv_end=-1; bleeds=[]
    next_cycle=0.0; next_refresh=None; queue=0; dmg_hit=dmg_bleed=0.0; busy=0.0
    while t<T:
        if t>=next_cycle: queue=tries; next_cycle=t+15; next_refresh=None
        if next_refresh is not None and t>=next_refresh: queue=tries; next_refresh=None
        if busy<=0 and queue>0:
            if t>=er_ready: er_until=t+6; er_ready=t+45
            c=rnd.random()<crit
            roll=rnd.uniform(0.7,1.35)/1.025
            h=BASE*roll*(3.5 if c else 1)*(1.31 if t<er_until else 1)*1.25/1.25
            dmg_hit+=h*TAKEN*LAYER*(5.8/5.8)
            # Riven: 가장 큰 한 방을 따름(keep_max: 갱신 시 최대값 유지)
            rv = max(rv,h) if (keep_max and t<rv_end) else h if not keep_max else max(h, rv if t<rv_end else 0)
            rv_end=t+15
            bleeds.append((t+8, 0.30*BM*h))
            queue = 0 if c else queue-1
            if queue==0: next_refresh=t+7
            busy=T_HVR
        elif busy<=0:
            per=APR_HIT+(riven*rv if t<rv_end else 0)
            dmg_hit+=per*APR_RATE*dt*TAKEN*LAYER
        busy-=dt
        bleeds=[b for b in bleeds if b[0]>t]
        if bleeds: dmg_bleed+=max(b[1] for b in bleeds)*dt*TAKEN*LAYER
        t+=dt
    return dmg_hit/T, dmg_bleed/T
if __name__=='__main__':
    print('model_wh 기준값: 283 (치명·비상재장전 항상 가정)')
    for crit in (0.15,0.25):
        for km in (True,False):
            for tries in (1,3,5):
                hs=[run(crit,0.05,km,tries,seed=s) for s in range(20)]
                h=sum(x[0] for x in hs)/20; b=sum(x[1] for x in hs)/20
                print('치명 %2d%% Riven %-8s 재시도 %d회 | 명중 %5.0f 출혈 %5.0f 합계 %5.0f'%(crit*100,'최대유지' if km else '마지막값',tries,h,b,h+b))
