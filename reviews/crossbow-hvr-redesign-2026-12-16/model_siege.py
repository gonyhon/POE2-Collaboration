"""공성 폭포(Siege Cascade) 고정 순환 상대 모델 (추정). 단위 W/초, 치명·저항·보스 방어구 없음.
HVR 모델(model.py)과 같은 단위·같은 보조 가정."""
SC = 1.45+5.43                 # 착탄+폭발, 단일 보스엔 볼트 1개(PoB ea2dafd L20)
S = 1.3*1.24*1.2*1.06          # Pure Brutality, Heft, Deliberation, Execute III
APS = 2.0*0.75                 # 공성 폭포 attackSpeedMultiplier -25
BOLTS = 3                      # Double Barrel +1, Bleak/Construct/Desolate +1(패치노트 E1354)
RELOAD = 0.75                  # 재장전(트리 Rapid Reload 등 반영 어림)
APR = 0.91*1.3*1.24*1.2        # 재장전 동안 APR(고정 누적용, Pin 보조) 연사
ATTR = 1.30
def dps(up, lock=True):
    vs = 1+up                  # 고정 대상 100% 증폭을 고정 비율만큼
    lk = 1+0.36*up if lock else 1   # Lockdown 60%·Excruciation 30% 증가 → 증가 풀 150% 가정 시 ×1.36
    cyc = BOLTS/APS + RELOAD
    dmg = BOLTS*SC*S*vs*lk + (RELOAD/(1/(2.0*3.25)))*APR
    return dmg/cyc*ATTR
for up in (0.2,0.3,0.5,0.8):
    print("고정 비율 %d%%: %.1f W/초"%(up*100,dps(up)))
