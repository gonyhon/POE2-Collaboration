# 쉐도우 덫 빌드 · 패시브 트리 5차안 F (딜 엔진 기준, 2026-12-13)

요청(대곤님): 딜 엔진 기준으로 트리를 다시 계산. 민첩·지능은 장비로 보충(속성 노드는 힘 우선 유지).

## 결론
- 엔진 가치표(빙결 축적·냉기 관통 상향, 은신 해제 덫 노드 하향)로 다시 풀어도 4차안 D가 거의 최적이었다. 바뀌는 것은 하나: **Exposed to the Cosmos(냉기 관통 18%, 소형 관통 2개 포함 +3점)를 넣고 Nature's Bite(+경로 소형 2개)를 뺀다.** 가치 합 154.5 → 157.4(+1.9%, 판단값), 생존 합 31.3 그대로.
- 초반(1~47레벨) 경로는 D와 같다 → 리스펙 없음. Exposed to the Cosmos는 Deep Freeze 다음(약 47~48레벨)에 찍는다.
- 90레벨 이후 점수·무기 세트 전용 점수가 생기면 순서대로: Inescapable Cold(+8, 빙결 축적 40%) → Glaciation(+2, 관통 18%·냉기 추가 6%) → Biting Frost(+7, 언 적 냉기 피해 20%) → Hoarfrost(+8, 동결의 덫 빙결 축적 25%).

## 계산 기록
- 기준 데이터: 1.0 프리뷰 트리(data-1.0.0-preview.json). PoB 출시판 1_0 트리와 대조 결과 일반 노드 연결 5,922개가 완전히 같고 문구 차이는 Prospero's Pact·Careful Planning(47994) 둘뿐(F189).
- pcst_e.py(엔진 가치표, 영역 확장) ILP: 가치 156.4. 앞 노드(Careful Planning·Nimble Hands)를 바꾸는 해라 리스펙이 크고, D에서 출발한 교환 탐색(exch_e.py, 생존 하한 30 유지)이 157.4로 더 높았다 → 교환 탐색 결과를 채택. ILP는 시간 제한(500~600초)으로 최적 증명이 안 됐다(E3 해가 D보다 낮게 나옴).
- 원소 약화를 쓰는 경우(E2: 관통 가치 하향) D와 거의 같은 해. **관통은 저항을 0 아래로 못 내린다**(PoB 계산식, F187). 유니크는 저주 효과가 50% 적어서(F188) 원소 약화 -49%가 보스에게는 약 -24.5%. 피나클(PoB 기본 저항 50% 가정)은 저주 뒤에도 저항이 남아 관통이 유효 → F 채택.
- 속성 노드 34개: 힘 18 / 민첩 8 / 지능 8(D와 같음). 민첩·지능 부족분(완성 기준 각 약 30)은 장비로.

## 요약표
| 단계 | 포인트 | 레벨(추정) | 노터블 | 한글 | 경로 |
|---|---|---|---|---|---|
| 1단계 | 1–13 | 2–12 | **Paralysed in Fear** | 공포로 마비됨 | Attack Damage×4 → Nimble Hands → Skill Speed → Careful Planning → Skill Speed → Attribute×3 → Immobilisation Buildup → Paralysed in Fear |
| 1단계 | 14–17 | 12–14 | **Concussive Attack** | 충격적인 공격 | Attack Damage×3 → Concussive Attack |
| 1단계 | 18–23 | 15–20 | **Shattering** | 산산조각의 | Attribute×2 → Freeze Buildup×3 → Shattering |
| 1단계 | 24–33 | 21–28 | **Engineering Enigma** | 공학의 수수께끼 | Attribute×4 → Hazard Area of Effect×3 → Specialty Sapper → Hazard Area of Effect and Trap Cooldown Recovery Rate → Engineering Enigma |
| 2단계 | 34–35 | 28–28 | **Catalytic Trigger** | 기폭 발동 | Surpassing Trap Rearm Chance → Catalytic Trigger |
| 2단계 | 36–39 | 29–32 | **Immaterial** | 무형 | Evasion and Energy Shield×3 → Immaterial |
| 2단계 | 40–48 | 33–39 | **Thin Ice** | 얇은 얼음 | Attribute×6 → Cold Damage×2 → Thin Ice |
| 2단계 | 49–58 | 40–47 | **Deep Freeze** | 결빙 | Attribute×7 → Attack Cold Damage×2 → Deep Freeze |
| 2단계 | 59–61 | 47–48 | **Exposed to the Cosmos** | 우주 노출 | Cold Penetration×2 → Exposed to the Cosmos |
| 2단계 | 62–62 | 49–49 | **Heavy Frost** | 무거운 서리 | Heavy Frost |
| 2단계 | 63–70 | 50–55 | **Inner Faith** | 내면의 믿음 | Attribute×5 → Evasion and Energy Shield×2 → Inner Faith |
| 3단계 | 71–73 | 55–55 | **Pliable Flesh** | 순응적인 육체 | Life Recoup×2 → Pliable Flesh |
| 3단계 | 74–76 | 55–55 | **First Principle of the Hollow** | 텅 빈 자의 첫 번째 원칙 | Deflection and Energy Shield Delay → Evasion and Energy Shield → First Principle of the Hollow |
| 3단계 | 77–83 | 56–60 | **Clever Construction** | 교묘한 구조물 | Trap Damage×3 → Prospero's Pact → Trap Cooldown Recovery Rate×2 → Clever Construction |
| 3단계 | 84–92 | 61–69 | **Climate Change** | 기후 변화 | Attribute×5 → Freeze Buildup → Cold and Fire Damage×2 → Climate Change |
| 3단계 | 93–98 | 70–75 | **Escalating Mayhem** | 격화되는 아수라장 | Attribute×2 → Hazard Damage×3 → Escalating Mayhem |
| 4단계 | 99–100 | 76–77 | **Efficient Contraptions** | 효율적인 장치 | Hazard Rearm Chance → Efficient Contraptions |
| 4단계 | 101–103 | 78–80 | **Echoing Frost** | 메아리 서리 | Elemental Damage×2 → Echoing Frost |
| 4단계 | 104–106 | 81–83 | **Chakra of Life** | 생명의 차크라 | Life Recoup×2 → Chakra of Life |
| 4단계 | 107–109 | 84–86 | **Coming Calamity** | 다가오는 대재난 | Herald Damage×2 → Coming Calamity |
| 5단계 | 110–111 | 87–88 | **Mindful Awareness** |  | Evasion and Energy Shield → Mindful Awareness |
| 5단계 | 112–112 | 89–89 | **Hazard Damage** | 위해 요소 피해 | Hazard Damage |
| 5단계 | 113–113 | 90–90 | **Physical Damage and Life Recoup** | 물리 피해 및 생명력 회생 | Physical Damage and Life Recoup |

링크: vaal-link-lv90-f.txt(단계 1~4·완성 F 포함, vaal.tools에서 113/125·전직 8/8 확인). PoB 코드: shadow_trap_lv90_f.pobcode.

## 미확인
- 노드 가치표는 판단값이다. PoB가 덫 무기를 지원하면 수치로 다시 검증한다.
- 보스 실제 원소 저항(PoB 기본값: 일반 보스 30%, 피나클 50%)은 게임 데이터로 확인하지 않았다.
- 무기 세트 전용 점수 1.0 수량(CQ60).
