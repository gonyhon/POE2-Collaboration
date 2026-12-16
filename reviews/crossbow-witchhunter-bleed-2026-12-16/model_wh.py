"""위치헌터 「큰 한 방 HVR + 출혈 + APR」 보스 상대 모델 (추정, W/초).
큰 한 방 = 빙결 창에서 치명이 난 HVR 중 높은 피해 굴림. Riven·출혈은 가장 큰 한 방을 따른다(F324·F329, 제공됨).
Riven = 그 한 방 물리의 5%를 이후 모든 명중에 고정 추가(F275, 0.3.0 기록, APR 배율 재적용 없음 가정).
출혈 = 그 한 방(완화 전 물리)의 30%/초(E513), 크기 증가 합산."""
S_H = 1.3*1.24*1.2*1.2*1.06      # HVR: Pure Brutality, Heft, Deliberation, Longshot II, Execute III
ROLL_MAX = 1.25                  # 굴림 상단(Heft·Ryslatha's로 최대 피해가 평균보다 큼, 어림)
CRIT = 3.5                       # 치명 보너스 250%(Maligaro's 고정)
FREEZE = 1.0                     # Thin Ice는 용병 시작 31칸이라 기본 제외
ER = 1.31                        # 비상 재장전
def model(riven=0.05, bleed_mag=1.0+0.5+0.3+0.25, aggr=1.0, crit_apr=0.2, aps=2.0,
          fba=1.25, open_wound=0.15, attr=1.30, nomercy=1.30, life_cut=1/(1-0.05-0.10)):
    big = 5.8*S_H*ROLL_MAX*CRIT*ER*FREEZE           # 가장 큰 HVR 한 방(W)
    apr_rate = aps*4.25
    apr = 0.91*1.3*1.24*1.2*(1+crit_apr*2.5)       # APR 자체(Pure Brutality, Heft, Deliberation, 평균 치명)
    hit_taken = 1+ (fba-1) + open_wound              # 받는 물리 증가 합산(추정)
    hits = apr_rate*0.9*(apr + riven*big)            # HVR 다시 쏘는 시간 10% 제외
    bleed = big*0.30*bleed_mag*aggr
    total = (hits + bleed)*hit_taken*attr*nomercy*life_cut
    return big, hits, bleed, total
for name,kw in [("기준(Riven 5%, 악화 없음)",{}),("악화가 2배라면",{"aggr":2.0}),
                ("Riven 2.5%",{"riven":0.025}),("Riven 1%",{"riven":0.01}),
                ("No Mercy 대신 Weapon Master(공속 2.6)",{"nomercy":1.0,"aps":2.6}),
                ("대량 학살 15% 가정",{"life_cut":1/(1-0.05-0.10-0.15)})]:
    big,h,b,t=model(**kw)
    print("%-36s 큰 한 방 %.0fW | 명중 %.0f | 출혈 %.0f | 합계 %.0f W/초"%(name,big,h,b,t))
