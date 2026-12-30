# 맵핑 딜 메커니즘 분해 (2026-12-30)
기준: v10 트리, 계획 장비(보석 대리) + B_fire_tree.xml 장비(냉기 캐릭터 장비), 일반 몬스터(82레벨, 저항 기본값). PoB dev. 스크립트 bd.lua, 원자료 bd.json.

## 스킬 결과
- 화염 덫: 평균 타격 32,675, 점화 DPS 392,543(PoB 지속 6.3초, 게임 4.5초 F411), 치명 19% / 치명 배율 4.75
- 뇌진탕 덫: 평균 타격 16,120, 범위 반경 36
- 뇌진탕 덫 → Fan the Flames(대상 뒤 원뿔 폭발, 무기 무관 공격 피해): 평균 11,986
- 화염의 전령 폭발: PoB 값 없음(과잉 살상 설정 필요)

## 더하기 층
- 추가 피해: 계획 장비 화염 27~41, Fan the Flames 자체 화염 289~434, 반지 물리(냉기 장비) 6~11, 1~4
- 추가 화염으로 얻음: Fire Attunement 25%
- 증가(합산): 화염 덫·뇌진탕 436%, Fan the Flames 352%. 최대 출처 Honed Blade 50, Concussive Attack 25, Exploit the Elements 24, Chakra of Impact 20, Nature's Bite 20, Dizzying Sweep 20, 덫 피해 12×7, 상태 이상 대상 피해 12×3, 공격 피해 10×다수
- 점화 크기 증가(합산) 244%: 계획 장비 70, Slow Burn 20, Nature's Bite 20, 덫 피해 12×7, 점화 크기 10×3 등
- 점화 지속 증가 40%: 계획 장비 20, Slow Burn 20
- 치명 확률 증가 90%(계획 장비)
- 적 화염 저항: Firestarter −15(점화된 적)

## 곱하기 층
- 화염 덫 타격: Searing Flame III −40%, Concentrated Area +30%, Elemental Armament II +25%
- 화염 덫 점화: 스킬 자체 +190%, Searing Flame III +150%, Swift Affliction II +30%(피해) +30%(크기), Elemental Armament II +25%
- 뇌진탕 덫, Fan the Flames: Elemental Armament II +25%
- 치명타 배율 4.75

## 연쇄·처치 효과 (대부분 PoB 미반영)
- 점화는 가장 강한 하나만 적용
- 뇌진탕 덫이 점화된 적을 치면 투사체가 나가 폭발하고 점화를 점화 지대로 퍼뜨림(설명문, PoB 0)
- Wildfire(전령 묶음): 건 점화를 잠시 뒤 주변으로 확산
- Fiery Death(전령 묶음): 점화된 대상이 죽을 때 확률적으로 폭발
- 화염의 전령: 충분한 과잉 살상 시 폭발로 주변 점화(과잉 피해 기반)
- Firestarter: 점화된 적 화염 저항 −15

## 속도·주기
- 덫 투척 속도 1.84회/초(PoB)
- 화염 덫 재사용 대기는 PoB가 무시(F439)
- 뇌진탕 덫 재사용 대기 3.09초, 3회 저장
