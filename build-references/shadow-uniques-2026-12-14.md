# 쉐도우 혼합안 고유 아이템 후보 (2026-12-14)

- 출처: PoB-PoE2 개발판 1.0 데이터 Data/Uniques/*.lua 전체(덫 무기 고유는 데이터에 없음). 키워드(Trap, Hazard, Cooldown, Freeze, Chill, Herald, Spirit, Ignite, Exposure, Penetrat 등)로 전부 뽑은 뒤 혼합안 기준으로 골랐다.
- 수치·요구 레벨은 데이터 기준(확인됨). 가격·드롭 난이도는 미확인.
- 2손 덫 무기라 방패·보조 무기 칸 고유는 제외.

| 아이템 | 칸 | 요구 | 핵심 효과 | 혼합안 고리 |
|---|---|---|---|---|
| Grip of Winter | 장갑 | 저레벨 | 빙결 축적 40~50%, 공격에 냉기 3~5/6~8 추가, 냉각 효과 20~30% | 보스 빙결(레벨업 최우선) |
| Call of the Brotherhood | 반지 | 32 | 빙결 축적 20~30%, 번개 100% 냉기 전환, 지능 10~20 | 보스 빙결·속성 |
| Polcirkeln | 반지 | — | 냉각된 적도 언 것처럼 깨진다, 냉기 피해 20~30%, 힘 10~15 | 맵 연쇄(얼음의 전령 폭발이 냉각 처치에서도) |
| Vestige of Darkness | 투구 | — | 물리 명중 피해도 냉각·빙결 축적에 기여, 존재감 안 적 실명, 힘·지능 20~30 | 파편 덫·화살침 덫 물리가 빙결에 기여 |
| Heatshiver | 투구 | — | 적 냉각 효과 1%당 냉기 피해의 1%를 화염으로 추가 획득 | 냉기층 → 화염층 |
| Blessed Bonds | 장갑 | 56 | 점화 시 냉기 노출 | 화염층(점화) → 냉기층 저항 감소 |
| The Taming | 반지 | 42 | 적의 원소 상태 이상 종류당 피해 10~20% 증가, 원소 저항 | 빙결·냉각·점화가 겹침 |
| The Coming Calamity | 갑옷 | — | 전령 3종 스킬 부여, 전령 피해 50~100%, 존재감 안 적 원소 저항 없음, 원소 저항 30~40% | 얼음의 전령 젬 칸 절약 + 저항 제거(존재감 거리 조건) |
| The Pandemonius | 목걸이 | 52 | 1.0 패치노트·툴팁(F113): 언 적에게 명중 시 몬스터 원소 저항을 반대로(음수로) 취급, 냉각된 적 실명. PoB 개발판 데이터는 '냉기 저항 75% 관통'으로 구판 문구 | 언 보스 딜 크게 증가(저항 30%면 -30%로) + Stolen Sight 실명원 |
| Leopold's Applause | 장갑 | — | 원소 저항 10% 관통, 관통이 -50%까지 내려감 | 엔드게임 관통 극대화 |
| Ligurium Talisman | 목걸이 | 35 | 정신력 30~35, 지능 | 정신력 부족 해소 |
| Sands of Silk | 갑옷 | — | 재사용 대기 회복 15~30%, 민첩·지능 10~20 | 덫 회전 |

## 칸별 경쟁
- 장갑: Grip of Winter(레벨업) → Blessed Bonds(56, 화염층 이후) 또는 Leopold's Applause(엔드게임).
- 반지 2개: Call of the Brotherhood, Polcirkeln, The Taming 중 2개.
- 투구: Vestige of Darkness 또는 Heatshiver.
- 목걸이: 덫 스킬 레벨 희귀 목걸이 vs The Pandemonius vs Ligurium Talisman.
- 갑옷: The Coming Calamity vs Sands of Silk vs 정신력 희귀 갑옷.

## 미확인
- 존재감(Presence) 반경: 덫을 멀리서 던지면 Coming Calamity·Vestige의 존재감 효과가 보스에게 안 닿을 수 있다.
- PoB 개발판 고유 데이터에 구판 문구가 섞여 있다(Pandemonius). 고유 수치는 게임 툴팁으로 다시 확인할 것.
- 거래 가격.

## 추가 (2026-12-14 오후): poe2db 고유 목록 전체 재확인
- 계기: 대곤님이 준 영상(춘삼 「플라스크 오토봄버」, S48)이 1.0 고유(Keelhaul 벨트 등)로 엔진을 만든 것. PoB 개발판 고유 데이터는 약 400개로 1.0 신규·개정 고유가 빠져 있어서, poe2db us Unique_item(무기 118·방어구 203·기타 189·재배 48)을 키워드로 다시 훑었다.
- 새로 찾은 혼합안 후보(poe2db 기준 수치, 게임 툴팁 확인 필요):

| 아이템 | 칸 | 요구 | 핵심 효과 | 우리 빌드 고리 |
|---|---|---|---|---|
| **Temporalis** | 갑옷(Silk Robe, ES) | 64 | **스킬 재사용 대기시간 -1~-2초**, 모든 원소 저항 10~20%, 받은 피해 5~30% 생명력·마나 회수 | 덫이 전부 재사용 대기에 묶여 있어 가장 큰 고유 엔진 후보. 파편 덫 3초 → 1~2초, 동결·뇌진탕 6초 → 4~5초 |
| **Hinekora's Will** | 목걸이 | 44 | 스킬이 33% 확률로 재사용 대기를 쓰지 않음, 모든 속성 +5~7, 회수 20~30% | 덫 사용 횟수 약 1.5배(기대값) |
| **Yoke of Suffering** | 목걸이 | 18 | 적에게 걸린 내 원소 상태 이상 종류마다 받는 피해 15~20% 증가 | 빙결+냉각 2종 → 받는 피해 30~40% 증가(점화 더하면 45~60%) |
| Hyrri's Ire | 갑옷 | 73 | 피해의 10~20%를 냉기로 추가 획득, 적 빙결 지속 25% 증가, 민첩 | 빙결 엔진 전체 |
| The Infinite Pursuit | 신발 | 16 | 위해 요소 치명타 확률 10~20% 증가·치명타 피해 보너스 50% 증가, 이동 속도 15% | 덫은 위해 요소. 치명타 투자 없어 효과 작음 |

- 해당 없음: Prospero's Coin(어쌔신 전용 코인 칸, AssassinCoins), Keelhaul(플라스크 → 냉기 주문 Geyser, 주문 축이라 덫과 무관).
- 목걸이 경쟁: 덫 스킬 레벨 희귀 목걸이 vs Hinekora's Will vs Yoke of Suffering vs The Pandemonius vs Ligurium Talisman. 갑옷 경쟁: Temporalis vs The Coming Calamity vs Sands of Silk.
