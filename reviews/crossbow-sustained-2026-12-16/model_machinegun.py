"""머신건 위치헌터 구조(외부 빌드 S51 유래 구성) 1.0 데이터 상대 모델 (추정).
Riven = HVR 명중 물리 피해의 5%를 APR 명중마다 '고정'으로 추가(F275, 0.3.0 기록; APR 배율 재적용 없음 가정).
보스 생명력 앞뒤 절삭: Decimating Strike(가득 찬 생명력 적 명중 시 5~30%, 보스 수치 미확인 CQ96), Culling Strike(유니크 5%, 투구로 10%)."""
S_H = 1.3*1.24*1.2*1.2*1.06      # HVR 보조(model.py와 같음)
S_A = 1.3*1.24*1.2
FBA, ATTR = 1.2875, 1.30
def run(aps, crit_c, crit_b, riven=0.05, decim=0.0, cull=0.05, hvr_per_s=0.5):
    hvr = 5.8*S_H*(1+crit_c*crit_b)               # HVR 한 발 평균(치명 포함)
    apr_rate = aps*4.25                           # APR attackSpeedMultiplier 325
    apr = 0.91*S_A*(1+crit_c*crit_b)
    t_apr = 1-hvr_per_s*(1/aps)                   # HVR 쏘는 시간 제외
    dps = hvr*hvr_per_s + apr_rate*t_apr*(apr + riven*hvr)
    life = 1/(1-decim-cull)                       # 깎아야 할 생명력 비율의 역수
    return dps*FBA*ATTR*life
cases = [
 ("치명 없음, 공속 2.0, 마무리 5%",        dict(aps=2.0, crit_c=0.0, crit_b=0)),
 ("치명 40%·보너스 250%, 공속 2.0",        dict(aps=2.0, crit_c=0.4, crit_b=2.5)),
 ("같음 + 공속 2.6(세트 트리)",            dict(aps=2.6, crit_c=0.4, crit_b=2.5)),
 ("같음 + 마무리 10%(투구)",               dict(aps=2.6, crit_c=0.4, crit_b=2.5, cull=0.10)),
 ("같음 + 대량 학살 15%(보스 수치 가정)",   dict(aps=2.6, crit_c=0.4, crit_b=2.5, cull=0.10, decim=0.15)),
 ("같음 + 대량 학살 30%",                  dict(aps=2.6, crit_c=0.4, crit_b=2.5, cull=0.10, decim=0.30)),
]
for n,c in cases: print("%-36s %6.1f W/초"%(n,run(**c)))
