"""석궁 출혈 엔진 모델 (2026-12-16). 단위 W, 20레벨, 공속 1.55, 트리 일반 증가 공통 제외.
출혈: 초당 = 명중 물리(완화 전)의 30%, 8초, 가장 강한 출혈 하나만(PoB 기본 maxStacks 1), 악화/이동 시 2배(PoB 설명).
피의 결정(Haemocrystals, 1.0): 출혈 중인 대상 명중 시 0.5초마다 4발(+2 악화), 발당 '남은 예상 출혈 피해'의 8%, 출혈 소모 안 함(poe2db).
출혈 부여: 피의 서약(Blood Sacrament, Viper's Pledge 단검 무기 세트 2) 동안 공격 명중이 항상 출혈 / 에미란의 앞치마 단두대(1레벨 1.8배, 재사용 10초).
"""
APS=1.55
def run(hc=0.5, deep_hit_less_applies=True, concoct=1.6, apron=True, herald=1.26, rem=7.0, asc=1.0):
    # 출혈 부여: 파편 탄환 10발 병합(근접) 7.2배, 물리 보조 Pure Brutality 1.3 × Brutality II 1.3
    H=7.2*1.3*1.3*(0.7 if deep_hit_less_applies else 1.0)
    mag=2.0*concoct*herald*(2.0 if apron else 1.0)   # Deep Cuts II ×2, Concoct, 전령, 악화 ×2
    taken=1.15+0.25                                  # Open Wound 15% + 완전 파괴 방어구 25% (물리 피해 증가, 합산)
    bleed=0.3*H*mag
    crystals=2*(6 if apron else 4)*0.08*rem*bleed*hc
    # 고속 연사(철갑 탄환 6.0 DPUS) + 피의 결정 슬롯, 나머지 보조 ×2.2. 파편은 행동 시간 약 25%
    apr=6.0*2.2*0.70
    frag_hit=7.2*1.69*0.7*0.25*1.55
    tot=(bleed+crystals)*taken*asc + (apr+frag_hit)*taken*asc
    return dict(bleed=bleed*taken*asc, crystals=crystals*taken*asc, hits=(apr+frag_hit)*taken*asc, total=tot)
if __name__=='__main__':
    print('결정 명중 비율 hc → 총합 W/초 (출혈 / 결정 / 명중)')
    for hc in (0.1,0.25,0.5,1.0):
        for ap in (True,False):
            r=run(hc=hc,apron=ap)
            print(f'hc={hc:4} 앞치마 {"O" if ap else "X"}: {r["total"]:6.0f}  ({r["bleed"]:5.0f} / {r["crystals"]:6.0f} / {r["hits"]:4.0f})')
    print('\n보수(Deep Cuts 감소가 출혈 기반에도 적용, Concoct 1.3, 남은 시간 5초, hc 0.25):',round(run(hc=0.25,concoct=1.3,rem=5)['total']))
