# 양손검 기본 메커니즘 정리 (1.0, 2026-12-12, Claude)

대곤님 지시: "양손검을 메인으로 하는 듀얼리스트 빌드". 이 자료로 만든 빌드(기사 「칼날 무덤」)는 2026-12-12 대곤님 지시로 삭제했다. 메커니즘 정리는 다음 설계를 위해 남긴다. 지침 §4-1(메커니즘 먼저)에 따라 설계 전에 양손검·검 스킬·태세·전직·장비 규칙을 먼저 모았다.
대곤님은 작업 중 "잘 거야, 알아서 해"라고 하셨다. 그래서 경험을 여쭙는 단계는 건너뛰었고, 경험으로 확인받을 전제를 맨 아래에 따로 적었다.

## 출처와 등급
| ID | 자료 | 등급 | 비고 |
|---|---|---|---|
| A | vaal.tools 스킬·보조·메커니즘·고유 쪽(1.0 데이터마인, 쪽마다 "미검수" 표기) | 위키(데이터마인) | WebFetch(요약 모델 경유)로 읽음. 문구는 요약일 수 있고 수치는 그대로 옮겨졌다. 2026-12-12 열람, `?r=` 파라미터로 저장본이 아닌 현재 쪽을 받음 |
| B | poe2db 양손검 베이스 목록(36종, 내재 옵션 포함) | 위키(게임 파일) | 2026-12-12 열람 |
| C | 1.0 패치노트 원문(patch-notes/1.0.0-user-provided/body.txt) | 원문 | |
| D | GGG 공식 패시브 트리 데이터(1.0.0 preview, 듀얼리스트 시작 치환 30개 적용) | 공식 데이터 | 기사 전직 노드는 이 파일에 없음 |
| E | PoB-PoE2 0.25.0(2026-12-11 배포) 1.0 트리 | 2차(공식 데이터 가공) | 기사 전직 노드 ID를 여기서 읽음. 1.0 신규 스킬·베이스·보조 데이터는 아직 없음 |
| F | build-references/ascendancies-1.0/duelist.md(전직 원문) | 공식 이미지 + 방송 | |

이번에 브라우저(내장)가 연결되지 않아 WebFetch만 썼다. 스킬 쪽의 "숨은 수치" 펼침과 보조 젬 목록 탭은 읽지 못했다.

## 1. 양손검 무기
- 양손 근접 무기는 한손 무기의 **약 1.3배** 피해(이전 1.4배). 양손 무기 추가 피해 옵션은 약 9% 줄었다(C 1377~1378행).
- 사거리 1.6, 초당 공격 1.0~1.35(대부분 1.2~1.25), 치명 5%(일부 6.5~8%).
- **베이스 내재 옵션이 빌드를 가른다(B):**

| 베이스 | 레벨 | 물리 | APS | 내재 |
|---|---|---|---|---|
| Vampiric Longsword | 9 | 15-25 | 1.25 | 물리 피해 8~12% 생명력 흡수 |
| Rippled Longsword | 16 | 18-38 | 1.25 | 치명 8%, 적중 시 출혈 지속 갱신 10~15% |
| Ritual Sword | 23 | 26-49 | 1.2 | 방어구 파괴 10~15 |
| **Flourished Longsword** | 33 | 45-60 | 1.2 | **패링 스킬 부여(양손검)** |
| Saw Blade | 37 | 49-73 | 1.15 | 준비 태세 스킬 범위 20~25% 증가 |
| **Chieftain Sword** | 47 | 39-72 | 1.25 | **매장된 칼날이 선조 강화(Ancestrally Boosted)** |
| Claymore | 51 | 67-91 | 1.2 | 고유 적 상대 컬링 |
| Montante | 56 | 67-100 | 1.15 | 치명 6.5%, 공격 범위 15~20% |
| Dread Longsword | 61 | 54-112 | 1.2 | 처치 시 존재감 범위 위협 |
| Hungering Longsword | 67 | 64-107 | 1.25 | 흡수 10~15% |
| Covetous Blade | 65 | 62-104 | 1.25 | 흡수 15~20% |
| Flamberge | 71 | 57-118 | 1.25 | 치명 8%, 출혈 갱신 |
| Greatsword | 73 | 81-190 | 1.0 | 치명 7.5%, 근접 사거리 25% |
| **Ancestral Sword** | 76 | 59-110 | 1.25 | **매장된 칼날 선조 강화** |
| Khanda | 77 | 72-133 | 1.2 | 방어구 파괴 100~150 |
| **Balanced Longsword** | 79 | 92-124 | 1.2 | **패링 스킬 부여(양손검)** |
| Primordial Blade | 90 | 64-119 | 1.25 | 치명 7%, 보석 장착 |
- 그 밖: Bastard Sword(5), Arced Blade(27), Arming Longsword(45), Twilight·Ornate(보석), Regalia·Holy(처치 시 정화), Lithe Blade(72), Tyrant Blade(78, 위협), Cursed Blade(65, 패링 디버프 강도), 룬 단조·룬 숙련 베이스.

## 2. 패링 — 양손검의 핵심 함정
- 패링은 **버클러·타지·쌍수 검**이 주는 스킬이다(A 메커니즘 정의). 양손검은 기본으로 패링이 없다.
- 예외: **Flourished Longsword(33)·Balanced Longsword(79)가 양손검용 패링을 부여**(B). 또는 키스톤 Giant's Blood(양손 무기를 한 손에, 속성 요구 3배)로 양손검 쌍수.
- 영향: 패링 디버프(Parried)를 소모하는 스킬(Bloodied Blade 피 폭발, Engage 폭발·격분 충전 1~3)은 패링 베이스가 없으면 반쪽이다.

## 3. 태세(Stance)
- **준비 태세:** 일부 검 스킬을 누르고 있으면 스킬이 끝난 뒤 채널링 준비 태세에 들어간다. 많은 검 스킬이 준비 태세에서 강화판으로 나간다. 대부분의 스킬은 사용 시 태세를 끝내지만 **함성·표식은 태세를 유지**한다. 이동 속도 감소(-50%)가 붙는다(A).
- **핏빛 태세·모래 태세:** 준비 태세의 강화판이며 준비 태세로도 취급된다.
  - Bloodied Blade: 패링 디버프를 소모했거나 격분 충전을 썼으면 핏빛 태세.
  - Sand Scour: 강력 기절을 냈거나 격분 충전을 썼으면 모래 태세.
  - Gladiator's Prowess(쌍검 전용): 피 폭발 후 핏빛, 강력 기절 후 모래.
- 태세를 유지하는 스킬: Rending Dash(준비 태세 유지), Echoing Strikes, Shock and Awe(준비 태세 상태 유지).
- 준비 태세 진입 스킬(누르고 있기): Bloodied Blade(T1), Sand Scour(T1), Gladiator's Prowess(T9, 쌍검). **양손검으로 태세에 들어가는 스킬은 Bloodied Blade와 Sand Scour 둘뿐**이다(읽은 범위 기준).

## 4. 자원
- **격분 충전:** 얻기 — Engage(패링 소모, 1~3), Rending Dash 처치(일반·마법 1, 레어 2, 유니크 3), Oro's Sacrifice. 쓰기 — Bloodied Blade·Sand Scour(있으면 소모, 강화), Eviscerate(필수), Echoing Strikes(전부), Slicing Winds(전부).
- **영광(Glory):** 스킬마다 따로 쌓인다. 적중 시 몬스터 파워만큼, 스킬별 같은 몬스터에서 0.5초에 1회, 15초간 못 얻으면 초당 2 감소(A).
  - Rain of Steel 40(강력 기절 시 몬스터 파워 200%), Shock and Awe 50(감전 대상당 5), Sandblast 100(공격 적중), Liberator's Chariot 100(기사).
  - 기사 노드: 영광 생성 1/2초 ×2, Lead the Crusade 3/2초 → 합계 **5/2초 = 초당 2.5**(시간만으로).
- **매장된 칼날(Buried Blade):** 땅에서 솟아 주변에 피해를 주고 지속시간 동안 남는 발동 스킬. 분출 25~78%, 반경 1m, 8초, 기본 한도 10, 번개 빔에 맞으면 4초 충전(43%, 0.8초마다 3대상).
  - 만드는 것: Earthrend(균열 끝 1개, 준비 태세면 균열을 따라 여러 개, 한도 +10), Blade Plunge(균열 3개 끝, 한도 +10), Rain of Steel(15발 각 1개, 한도 +5), Blade Eruption 보조(적중 시 5%, 한도 +10).
  - 쓰는 것: **Blade Plunge 채널링 종료 시 모든 칼날 폭발**(120%, 반경 1.4m, 채널링으로 "점화(primed)"하면 150% 더, 반경 +0.4m), Seething Metal(정신력 30, 2초마다 칼날 1개를 떠다니는 검으로, 최대 9, 준비 태세에서 스킬 사용 시 발사 327%), Galvanising Blades II(칼날 2m 안 1개당 근접 4% 증폭, 최대 5개 20%), Throne of Blades(칼날 5개 이상 시 피해 35% 증가).
  - Chieftain·Ancestral Sword: 칼날이 선조 강화.
- **바람 칼날(Wind Blade):** 적중 피해(완화 전 물리)의 20% 저장, 대상당 최대 10, 새로 붙을 때마다 2초 지연이 초기화되고 끝나면 저장 피해로 터짐(확장 불가 피해). Slicing Winds, Wind Blades 보조, 마스터 앳 암즈 Maraketh(모래 원반). Rending Dash가 즉시 터뜨림(300~375% 더).
- **혈액 상실:** 대상이 받은 모든 물리 지속 피해가 쌓임(잃은 생명력이 상한). Rending Dash가 소모해 35~50%를 생명력 손실로.

## 5. 검 스킬 23종 (A, 20레벨 기준)
| 스킬 | 티어 | 무기 | 핵심 |
|---|---|---|---|
| Bloodied Blade | 1 | 한손·양손 | 돌진 2연격 187%, 패링 소모 시 출혈 폭발 265%, 격분 사용 시 모든 적중 대상 폭발, 누르면 준비/핏빛 태세 |
| Charged Slash | 1 | 한손·양손 | 감전 베기 203%(번개 75%), 준비 태세면 회전 306% + 연쇄 투사체 5발, 매장 칼날 충전 |
| Engage | 1 | 한손·양손 | 찌르기 187%, 패링 소모 시 폭발 367% + 격분 1~3, 다른 스킬 중 끼워 쓰기 |
| Sand Scour | 1 | 한손·양손 | 물러서며 베기 187%, 실명, 기절 준비 적 강력 기절, 격분 소모 시 모래 원반 3개, 사거리 +1.9m, 누르면 준비/모래 태세 |
| Earthrend | 3 | 한손·양손 | 균열 94%, 끝 분출 78%, 준비 태세면 균열 따라 칼날 여러 개 |
| Haemorrhage | 3 | 한손·양손 | 3연 베기 81%, 출혈 대상 파열(200%, 최후 타격 400%), 폭발, 준비 태세면 즉시 최후 타격 |
| Intimidate | 3 | 없음(검 분류) | 함성, 위협 8초, 근접 공격 강화, 강화 공격이 충격파 145%, 재사용 8초 |
| Arcane Parry | 4 | 정신력 30 | 4초마다 패링 충전 → 비전 파동 398%가 범위에 패링 디버프 |
| Seething Metal | 4 | 정신력 30 | 위 매장 칼날 항목 |
| Blade Plunge | 5 | **양손검 전용** | 꽂기 94% + 균열 3개 + 끝 칼날, 채널링(최대 4초)으로 칼날 점화, 종료 시 전부 폭발. 핏빛 태세면 칼날 주위 피 웅덩이(출혈, 초당 537), 모래 태세면 원반 |
| Perforate | 5 | 한손·양손 | 찌르기 140% → 드릴 50%(출혈 강도 400% 증폭), **양손이면 드릴 범위 100% 증폭**, 준비 태세면 즉시 최후 타격, 핏빛 파동 265%·모래 원반 156% |
| Rending Dash | 5 | 한손·양손 | 돌진 217%, 컬링, 처치 시 격분, 바람 칼날 즉시 폭발, 혈액 상실 소모, 재사용 4.1초, 준비 태세 유지 |
| Cyclone | 7 | 쌍검·양손 | 채널 회전 56%, 공속 330%, 원소 지대 위에서 원소화, 핏빛·모래 태세면 처음 몇 초 파동·원반 |
| Skewer | 7 | 한손·양손 | 돌진 찌르기 281%, 약점(최대 생명력 8%, 강력 기절이면 16%) |
| Slicing Winds | 7 | 한손·양손 | 격분 전부 소모, 6초/충전 검 공격 물리 추가, 적중 시 바람 칼날 |
| Blade Conduit | 9 | 한손·양손 | 번개 노바 374%(번개 100%), 감전 지대 4초, 재사용 6초 |
| Echoing Strikes | 9 | 한손·양손 | 격분 전부 소모, 다음 타격을 잔상이 메아리(1 + 충전당 1), 재사용 9초 |
| Gladiator's Prowess | 9 | **쌍검 전용** | 해당 없음 |
| Eviscerate | 11 | 한손·양손 | 격분 1당 3연격(공속 480% 증폭) 265%, 순간이동 |
| **Worldcutter** | 11 | **양손검 전용** | 채널 3단계, 단계당 피해 150% 증폭·범위 증가, 타격 290%, 핏빛이면 피의 지대 8초, 모래면 모래 폭풍 벽 |
| Rain of Steel | 13 | 한손·양손 | 영광 40, 15발 362% + 칼날 15개 |
| Sandblast | 13 | 한손·양손 | 영광 100, 몸에 붙는 모래 원반 10초 36% |
| Shock and Awe | 13 | 한손·양손 | 영광 50(감전당 5), 10초간 번개 추가·근접 적중 시 Charged Bolts |
- 고유 무기 스킬: Fangs of Agnar(Agnar, 양손검, 강타 612%·얼음 수정 벽), Infernal Step(Oro's Sacrifice).
- 기본 공격 Sword Slash(양손 버전 별도): 준비 태세면 충격파, 핏빛·모래면 파동·원반.

## 6. 보조 젬 (검·양손 관련, A)
| 젬 | 효과 |
|---|---|
| Cleaving Stance | 준비 태세에서 쓴 스킬 범위 25% 증가 |
| Defensive Stance | 준비 태세 진입 시 수호(최대 생명력 5%, 4초 — 숨은 수치) |
| Blade Eruption | 근접 적중 시 5% 매장 칼날(0.15초 1회), 한도 +10 |
| Galvanising Blades I/II | 칼날 2m 안 1개당 근접 3%/4% 증폭, 최대 5개 |
| Glorious Carnage | 영광 스킬이 처치 시 영광 1 |
| Sandstorm | 모래 원반 피해 30% 번개 추가 |
| Eroding Sands | 모래 원반이 방어구 파괴 |
| Open Wound II | 출혈 지속 15%, 출혈 중 대상이 받는 물리 15% 증가 |
| Overpowering Fury | 강력 기절 시 5초간 피해 25% 물리 추가, 기절 축적 50% 감소 |
| Bloodthirst | 출혈 대상 적중 시 분노 6 |
| Dismember I/II | 절단 시 살점 덩어리(168%), 바람 칼날 활성 시 10% |
| Sharpened Blades | 절단 시 Honed Edge(피해 10% 물리 추가, 최대 3) |
| Vampirism | 타격이 6초마다 흡혈 강화 |
| Blood Reave | 출혈 대상 처치 시 Blood-Soaked, 출혈 부여 불가 |
| Rending Apex | 1.0에서 획득 불가(C) |
- 기존 보조(Brutality, Heft, Concentrated Effect 등)는 이번에 다시 읽지 않았다.

## 7. 고유 양손검 (A)
| 이름 | 레벨 | 핵심 |
|---|---|---|
| Agnar | 9 | 흡수 8%, 레벨당 냉기 3~5 추가, 치명 +5%, Fangs of Agnar 19레벨 |
| Hiltless | 27 | 물리 99% 증가, 공속 12%, 공격마다 최대 생명력 8% 물리 피해(혈액 상실) |
| Oro's Sacrifice | 58 | 물리 없음, 화염 250~343 추가, 공속 21%, Infernal Step |
| Edge of Confluence, Requiem | ? | 검 고유로 등록, 옵션 미공개 |

## 8. 전직 (F, E)
- **기사:** 영광 생성(1/2초)×2, Lead the Crusade(3/2초 + 단일 레어·유니크 상대 15% 더 / 포위 시 15% 덜 받음, 또는 반대), Glorious Entrance(Liberator's Chariot: 영광 100, 돌격 558%, 끝나면 기수 설치), Bannerlord(5종 기수 택1, Ezomyte는 장착 저주를 기수 오라로), Honourbound(용맹 → 타격이 정의의 파동), Esteemed Mentor(종자 동료: 근접 무기·근접 공격만, 80% 덜 받음), Righteous Bastion(막은 피해 → 수호, 양손검은 막기 없음).
  - PoB 0.25.0 트리 노드 ID: 시작 39383, 영광 생성 60949·62406, Glorious Entrance 7040, Lead the Crusade 52121, Banner Duration 3731, Bannerlord 36189, Banner Area 30474, Armour and Evasion 55891·60122, Honourbound 39210, Oathsworn 14460, Companion Damage 15395, Esteemed Mentor 52006, Block 19198, Righteous Bastion 60095.
- **마스터 앳 암즈:** Lessons in War(무기를 던져 구체·폭풍·전도체), Traditions(Vaal 출혈 악화·Maraketh 원반 바람 칼날·Karui 생명력 +200), Defensive Styles, Formative Years(Blackguard·Blood of the Arena·Sand of the Dunes), Manifold Master(무기 세트 +1, 세트별 숙련: Ruin 타격 튐 피해·Conviction 물리 행운·최후 타격 2연속·Consideration 균열 분기 +1 등).

## 9. 트리 (D, 듀얼리스트 시작에서 거리)
- 양손: Overwhelm(12, 양손 25%), Singular Purpose(16, 양손 40%), Greatsword(15, 치명 피해·사거리), Press the Advantage(13)·Shockwaves(16)(양손 기절 후 범위).
- 매장 칼날: Blademaster(16, 한도 +3), Throne of Blades(16, 5개 이상 35%), Bladekeeper, Blade Capacitor/Transistor.
- 준비 태세: Ready to Strike(14), Slicing Stance(15), Deadly Flourish(16), Initiative(17), Readied Recovery(18), Spirit of Daresso(21, 준비 태세 검 스킬 20% 메아리), Champion of Theopolis/Sarn(19).
- 기절: Smash(15), Shattering Blow(21), Perfect Opportunity(18), Heavy Contact(17, 강력 기절 시 컬링), Flip the Script(21, 레어·유니크 강력 기절 시 생명력 50% 회복), Cranial Impact(14).
- 영광: Everlasting Glory(16), Knight of Tarcus(17), Glorious Anticipation(21), Thrill of the Fight(21, 영광 소모량당 공격 피해 3%, 최대 60%, 6초).
- 균열: Devastation(9, 균열 추가 30% Surpassing).

## 10. 설계에 바로 걸리는 판단
1. 양손검 전용 스킬은 **Worldcutter·Blade Plunge** 둘이다. 양손이면 Perforate 드릴 범위가 2배다.
2. 양손검은 패링이 없다. 패링 축(Bloodied Blade·Engage)은 Flourished(33)·Balanced(79) 베이스에 묶인다.
3. 양손검으로 준비 태세에 들어가는 스킬은 Bloodied Blade·Sand Scour뿐이다. 패링 없이 핏빛 태세를 쓰려면 격분 충전이 필요하다.
4. 매장 칼날은 만드는 스킬 넷, 쓰는 장치 넷(Blade Plunge 폭발, Seething Metal, Galvanising, Throne)이 이어지고, 해당 노드가 듀얼리스트 시작 가까이(16)에 있다.
5. 기사는 시간만으로 영광을 초당 2.5 쌓는다(문구 기준 단순 합). Rain of Steel(40)은 약 16초마다, 강력 기절이 더해지면 더 자주.

## 아직 모르는 것
- Blade Plunge가 다른 스킬이 만든 칼날까지 모두 터뜨리는가("All Buried Blades explode" 문구), 한도가 출처별인가 합산인가
- 매장 칼날 분출·폭발이 "근접" 피해인가(Galvanising·근접 노드 적용 여부)
- Worldcutter "단계당 150% 더"가 곱(2.5배씩)인가 합인가
- 기사 영광 생성 노드가 모든 영광 스킬에 각각 붙는가
- 2.5초 지연·태세 이동 감속 등 실제 체감(영상·실측)

## 대곤님 경험으로 확인받을 것 (자고 계셔서 묻지 못함)
- 채널링(누르고 있기) 운용을 좋아하시는지 — Blade Plunge·Worldcutter·Cyclone 모두 채널링
- 양손 근접에서 피격 빈도가 버틸 만했는지, 흡수(흡혈) 의존을 괜찮게 보시는지
- 버튼 4개 운용이 허용 범위인지
