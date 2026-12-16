"""HVR 보스 루프 상대 모델 (추정). 단위: 무기 기본 명중 1회 = 1W. 실제 DPS 아님.
가정은 문서 4절 표와 같다. 저항·치명·점화 없음, 물리 단일 대상."""
HVR, APR = 5.8, 0.91          # PoB ea2dafd L20 (HVR은 완전 파괴 대상 배율)
S_H = 1.3*1.24*1.2*1.2*1.06   # Pure Brutality, Heft(Stout 30-121 기준 평균), Deliberation, Longshot II 평균, Execute III 평균
S_A = 1.3*1.24*1.2            # APR: Pure Brutality, Heft, Deliberation
FBA = 1.2875                  # 완전 파괴 25% × (1+15% Material Solidification)
ATTR = 1.30                   # Attrition 60초 전투 평균(0→59%), 피나클 장기전은 1.45
t = 0.5                       # 공격 시간(APS 2.0)
APR_PER = 3                   # HVR 한 번에 끼우는 APR 발 수(재장전 0.47초를 덮는 양)
def loop(n, speed=1.0, more=1.0, riven=0.05, rescale=True):
    H = HVR*S_H
    rv = riven*H*(S_A if rescale else 1)   # Riven 추가 피해가 APR 보조를 다시 받는지 = CQ95
    dmg = n*H + APR_PER*(APR*S_A) + APR_PER*rv + (n-1)*rv*0  # HVR 자신의 추가 볼트에 Riven은 미반영(보수)
    cyc = (t*(1+0.1*(n-1)) + APR_PER*t/3.25)/speed
    return dmg/cyc*FBA*ATTR*more
rows = [
 ("전직 없음(기준)",                1.24,  1.0, 1.0),
 ("데드아이: +1 투사체·Tailwind 10중첩",2.24, 1.3, 1.0),
 ("데드아이: +1 투사체·Tailwind 평균(맞으면 사라짐)",2.24, 1.15, 1.0),
 ("데드아이: +1 투사체·Far Shot 7m+",2.24, 1.15, 1.2),
 ("데드아이(+1이 같은 대상에 안 맞음)",1.24, 1.15, 1.0),
 ("위치헌터: No Mercy 평균",        1.24, 1.0, 1.30),
 ("아마존: 약점 열림 유지(미확인)",  1.24, 1.4, 1.25),
 ("아마존: 약점 안 열림",           1.24, 1.0, 1.0),
 ("젬링: 보조 칸·속성(어림)",        1.24, 1.0, 1.15),
 ("택티션: 발리스타 동반(어림)",     1.24, 1.0, 1.15),
]
print("%-34s %8s %8s"%("전직","Riven재증폭","Riven그대로"))
for nm,n,sp,mo in rows:
    print("%-34s %8.1f %8.1f"%(nm,loop(n,sp,mo,rescale=True),loop(n,sp,mo,rescale=False)))
print("치명 층(선택): 데드아이 Bullseye +10% 총 치명·Power Shots·Supercritical 어림 x1.2~1.4")
