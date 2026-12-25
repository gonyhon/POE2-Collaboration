# 화염 덫 극대화 트리 v4 (2026-12-25, Claude)

사용자 결정(12/25): 방어 목표 생명력+ES 4,500 / 토템 보강은 보조 젬으로만, 트리는 딜과 방어 / 딜은 덫, 토템은 파동만.

방법: PoB-PoE2 dev cce19dd 헤드리스. B_fire_tree.xml(CUR 예산 장비 + v3) 기준 1노드 교환 국소 탐색(ls.lua).
- 점수 = 2.55 × 화염 덫 타격 + 점화(이자로 파동 가정: 덫 4개 × 0.7 / 1.1초), 방어 부족분 30당 1%p 벌점
- 잠금: 재사용 회복 노드, 주얼 칸, Engineering Enigma, Clever Construction, 전직
- 이전 시도: 노드 한계값 합산 ILP(fire_pob_ilp.py)는 상호작용을 못 봐서 실패(점수 43,403 < 기준 56,591)

결과(PoB, 일반 피나클 설정, 대혼란 반전 제거):
| | v3 | v4 |
|---|---|---|
| 화염 덫 타격 | 15,591 | 19,619 (+26%) |
| 점화 | 16,834 | 34,892 (+107%) |
| 점수 | 100% | 150% |
| 생명력 / ES | 2,507 / 862 | 2,414 / 2,069 (합 4,483) |
| 지능 | 139 | 139 |
추가 노터블: Slow Burn, Direct Approach, Assassinate, Heavy Buffer, Melding / 제외: Catalytic Trigger, Chakra of Life, Echoing Flames, Exploit the Elements, Firestarter, Infused Flesh, Loose Flesh (+ Heartstopper, Eternal Youth)

주의: 점화 증가의 상당 부분이 치명타 피해(치명타 배수 4.05, 확률 9.3%)에서 옴. PoB 평균 모드 계산이며, "가장 강한 점화만" 규칙과 낮은 치명타 확률에서 실전 반영도는 검증 필요. 레벨업 순서는 아직 미작성.
링크: vaal-link-fire-trap-max-v4-lv90.txt
