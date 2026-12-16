# 유탄·기폭 엔진 지속 보스 피해 모델 (단위 W = 무기 기본 명중 피해 배수, 20레벨, 보조·트리 일반 증가 제외한 '기본×엔진 고유 배율')
# 데이터: PoB-PoE2 dev ea2dafd. 가정은 인자로 드러낸다.
APS=1.6
def engine(h=0.4, proj=2, heat=True, danger=True, repeat=0.15, cdr=0.0, uses_bonus=0, totems=1, totem_speed=1.0, det_more=1.0, lvl=1.0, gas=True, oil=True):
    """h: 집속 유탄 소형 유탄이 보스에 맞는 비율, proj: 유탄 1회당 발사 수(Cluster Bombs=2, +데드아이=3)"""
    heatm=(1.5+(0.15 if danger else 0)) if heat else 1.0
    rep=1+repeat
    c=1+cdr
    out={}
    out['폭발 유탄']=8.78*proj*heatm*rep*det_more*lvl/(5/c)
    out['집속 유탄']=(4.9+18*2.86*h)*proj*heatm*rep*det_more*lvl/(10/c)
    if gas: out['가스 유탄(기폭 폭발)']=7.35*proj*rep*det_more*lvl/(3/c)
    if oil: out['기름 유탄']=4.08*proj*rep*lvl/6
    # 박격포 토템: 피해 50%, 재사용 회복 +200%, 공격 속도 50% 감소, 열 없음
    thr=APS*0.75*0.5*totem_speed            # 토템 1기 초당 투척 상한
    ex=8.78*proj*0.5*rep*lvl; cl=(4.9+18*2.86*h)*proj*0.5*rep*lvl
    need=(1/(5/3/c))+(1/(10/3/c)); sc=min(1,thr/need)
    out['박격포 토템']=totems*sc*(ex/(5/3/c)+cl/(10/3/c))
    acts=(c/5+c/10+(c/3 if gas else 0)+(1/6 if oil else 0)+totems/12)*(1/(APS*0.75))
    return out,sum(out.values()),acts
if __name__=='__main__':
    SUP=3.98   # Planned Fuse 1.4 × Adhesive II 1.4 × 원소 무장 II 1.25 × 원소 집중 1.25 × 집중된 범위 1.3
    OIL={'맵(저항30)':(1-0.0)/(1-0.30),'피나클(저항50)':(1-0.20)/(1-0.50)}
    print('기본 구성(용병, 전직 없음):')
    for h in (0.2,0.4,0.7):
        o,s,a=engine(h=h); print(f'  h={h}: 합 {s:5.1f} W/초 | 행동 점유 {a*100:3.0f}% | '+', '.join(f'{k} {v:.1f}' for k,v in o.items()))
    print('Cluster Bombs 없음(proj=1), 열 없음:', round(engine(h=0.4,proj=1,heat=False,danger=False,repeat=0)[1],1))
    ASC={'전직 없음':dict(),
     '택티션(토템 2기·속도 30%)':dict(totems=2,totem_speed=1.3),
     '데드아이(투사체 +1)':dict(proj=3),
     '인필트레이터(재사용 30%·기폭 20%)':dict(cdr=0.3,det_more=1.2),
     '젬링(+2레벨·품질 6%)':dict(lvl=1.16,cdr=0.06),
     '위치헌터(No Mercy 등 ×1.35 가정)':dict(lvl=1.35)}
    T={'전직 없음':1.0,'택티션(토템 2기·속도 30%)':1.0,'데드아이(투사체 +1)':0.93,'인필트레이터(재사용 30%·기폭 20%)':0.85,'젬링(+2레벨·품질 6%)':1.0,'위치헌터(No Mercy 등 ×1.35 가정)':1.0}
    print('\n전직별(보조 ×%.2f, 시작점 트리 보정 T 포함), h=0.2~0.7:'%SUP)
    for n,kw in ASC.items():
        lo=engine(h=0.2,**kw); hi=engine(h=0.7,**kw)
        print(f'  {n:28s} 기본 {lo[1]:5.1f}~{hi[1]:5.1f} → 보조·T {lo[1]*SUP*T[n]:4.0f}~{hi[1]*SUP*T[n]:4.0f} | 기름 노출 맵 ×{OIL["맵(저항30)"]:.2f} 피나클 ×{OIL["피나클(저항50)"]:.2f} | 행동 {lo[2]*100:.0f}%')
