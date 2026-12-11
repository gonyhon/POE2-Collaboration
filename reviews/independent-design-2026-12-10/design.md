# 듀얼리스트·쉐도우 1.0 독립 설계안 (백지 설계)

작성: 2026-12-10 (UTC). 출시 전 자료만 사용. DPS 계산 도구 없이 구조 설계로 함. 수치는 툴팁 수치와 단순 곱셈만 썼다.

표기 규칙
- 상태: **확인됨**(원문·툴팁에서 직접 읽음) / **추정** / **검증 필요**(출시 후 테스트) / **확인 불가**
- 판본: [1.0 공식] 공식 이미지·공식 출시 페이지 문구 / [1.0 2차] vaal.tools가 영상·캡처에서 옮긴 1.0 툴팁 / [1.0 예비·태국] vaal.tools가 "Thai client capture를 영어로 옮긴 예비본"이라고 밝힌 쉐도우 스킬 문구 / [0.5.5] 0.5.5 툴팁(1.0 패치노트로 변경 여부를 대조함) / [위키] poe2wiki(출시 전 데이터가 섞임) / [PN] 1.0 공식 패치노트 영문
- 꼬리표 **(사전 체험)**: ExileCon·Gamescom·Munich 등 사전 체험판 영상에서 나온 툴팁이다. 미리 짠 트리였고 출시판과 다를 수 있다.
- 사실 ID(F번호)는 5절 사실 표를 가리킨다.

---

## 1. 독립성

### 1.1 읽은 자료
**과제 폴더 파일**
- /home/claude/indep/packet/BRIEF.md, README.md, duelist.md, shadow.md, patch-notes-1.0-en.txt (전문 중 신규 직업·스킬 목록, Player/Ascendancy/Passive Tree/Skill/Support/Item 변경 절을 읽음)

**vaal.tools (내장 브라우저 fetch·페이지 읽기)**
- https://vaal.tools/skills/ → listing-bootstrap-data의 payloadUrl `/data/skills-listing/79ad587f445399c7fbd8.json`: gems(스킬·정신력·보조 젬 1,065개, weapon_req, keywords, crafting_level), supportStats(보조 젬 문구), ascGrants, uniqueGrants, modGrantedSkills. **주의: 이 목록은 0.5.5 데이터다.** 1.0 신규 스킬·신규 보조 젬은 들어 있지 않고, 1.0에서 삭제된 보조 젬(Bleed I–IV, Poison I–III 등)이 아직 남아 있다. 패치노트로 하나하나 걸러냈다.
- https://vaal.tools/release-1-0/sword-skills/ (16개 스킬 툴팁과 티어 표 이미지의 alt 텍스트)
- https://vaal.tools/release-1-0/dagger-trap-skills/ (21개 스킬 툴팁과 티어 표. 페이지에 "Preliminary: rebuilt from a Thai client capture"라고 적혀 있음)
- https://vaal.tools/release-1-0/ (1.0 신규 스킬 목록)
- 개별 스킬 페이지 /skills/<slug>/: nightmare, slicing_winds, scrap_collector, seething_metal, arcane_parry, cloak_of_darkness, grim_bargain, engulf_in_darkness, shrapnel_trap, guillotine, parry, herald_of_blood, herald_of_ice, herald_of_thunder, herald_of_ash, wind_dancer, rain_of_blades, berserk, combat_frenzy, charge_regulation, ghost_dance, herald_of_plague, trail_of_caltrops, time_of_need, iron_ward, scavenged_plating, defiance_banner, war_banner, dread_banner, elemental_conflux, overwhelming_presence, attrition, savage_fury, lingering_illusion, alchemist_s_boon, trinity, archmage, plague_bearer, eternal_rage, convalescence, conductivity, elemental_weakness, vulnerability, temporal_chains, enfeeble, despair, shockwave_totem, infernal_cry, seismic_cry, ancestral_cry, bloodhound_s_mark, sniper_s_mark, voltaic_mark
  - 404(문서 없음): cobra_lash, jagged_edge, viper_s_bite, weaver_s_trap, eviscerate, gladiator_s_prowess, sandblast, shock_and_awe, skewer, buried_blade, wind_blades, 1.0 신규 보조 젬 전부(impaling_blade, multitrap, sharpened_blades 등)
- 기본 아이템: https://vaal.tools/items/?cls=traptool, dagger, two_hand_sword, one_hand_sword (1.0 미리보기 행)
- https://vaal.tools/passive-tree/ (0.5.5 트리뿐이라 설계에 쓰지 않음)
- https://vaal.tools/patch-notes/1.0.0/ (위 9개 스킬의 링크 대상을 확인하는 데만 씀. "New Skill: X" 한 줄뿐이었음)

**poe2wiki (내장 브라우저에서 api.php fetch)**
- 문서: Stealth, Darkness, Shade, Trap, Sword, Dagger, Blood Loss, Glory, Valour, Bleeding, Impale, Poison, Weapon set
- 검색: Multitrap, Impaling Blade, Sharpened Blades, Glorious Carnage, Beguiling Shades, Cobra Lash 등. 1.0 신규 보조 젬과 미공개 스킬 9개는 "Version 1.0.0"(패치노트 문서)에만 나오고 본문 문서가 없다.

### 1.2 보지 않은 것
- GitHub gonyhon/POE2-Collaboration의 이슈·댓글·저장소 문서(fact-ledger, reviews, coordination 포함): 열지 않았다. gh·git 명령도 쓰지 않았다.
- /home/claude/indep/ 밖의 /home/claude 파일: 읽지 않았다.
- 외부 빌드 가이드(mobalytics, maxroll, poe.ninja 빌드, YouTube·Reddit 빌드 소개): 보지 않았다. vaal.tools 스킬 페이지에는 "Most used supports" 위젯이 있지만, 동적 로딩이라 내가 받은 HTML에는 "Loading..."만 있었다. 그 내용은 읽지도 쓰지도 않았다.
- vaal.tools 툴팁의 출처 링크(YouTube 영상)는 열지 않았다. 출처 표기만 옮겼다.

### 1.3 보인 기존 빌드 정보 (주입된 맥락)
이 작업 맥락에 프로젝트 지침이 자동으로 붙어 있었고, 그 "현재 상태" 절에 다음이 보였다. 출발점으로 쓰지 않았다.
- 쉐도우: 인필트레이터 「재무장 덫 공방」, 핵심 미확인 "Izaro 토템이 덫을 반복 발동시키는가"
- 듀얼리스트: 기사 「모래와 영광」 양손검 + 갈래 B(무기 세트 교체 핏빛 혼합), 핵심 미확인 "영광 노드가 강철 비를 충전하는가", "세트 교체 후 태세가 유지되는가"
- 석궁: 위치헌터 Galvanic/Stormblast(보호막 상한 5,000 하향 미반영)

사용자 메모리 목록에도 POE2 관련 파일 이름과 설명 한 줄이 보였다(예: "POE2 1.0 빌드 계획(LLM에 전면 위임)"). 내용은 열지 않았다.

**겹침 고지:** 아래 쉐도우 S-2(인필트레이터 덫 + Izaro's Prototype)는 위 이름과 축이 겹친다. 전직 노드 문구 하나하나를 같은 기준(버튼 수, 수치가 공개된 정도, 안전성)으로 평가해서 나온 결론이다. 다만 이름을 미리 본 상태였으므로 완전한 독립을 보장할 수는 없다. 듀얼리스트 D-3(기사 양손검 영광·매장된 칼날)도 "기사 양손검 영광" 주제가 겹친다. 그래서 D-3은 최하위 보류 후보로만 두었다. D-1(기사 사이클론)과 D-2(마스터 앳 암즈 출혈 찌르기)는 겹치지 않는다.

---

## 2. 전직 분석

### 2.0 전제 (모든 빌드 공통)
| 전제 | 근거 | 상태 |
|---|---|---|
| 스킬은 직업에 묶이지 않고 무기 조건만 있다. 직업에 묶이는 것은 전직 노드가 주는 스킬과 시작 위치다 | BRIEF, vaal.tools weapon_req | 확인됨 |
| 스킬마다 무기 세트를 지정하면 그 스킬을 쓸 때 세트가 자동으로 바뀐다. 세트 교체 시 능력치가 즉시 다시 계산되고, 스킬 수치는 사용 시점에 고정된다 | [위키] Weapon set | 확인됨(위키), 1.0 동작은 검증 필요 |
| 트리에서 치명타 확률, 출혈·중독 확률, 방어구 파괴·실명·멍해짐·꿰뚫기 확률의 출처가 제거됐다 | [PN] Passive Skill Tree Changes | 확인됨 |
| Bleed I–IV, Poison I–III, Pin II/III, Incision, Inexorable Critical, Pinpoint Critical, Alignment, Persistent Ground III 등 보조 젬 삭제. Cold/Fire/Lightning Penetration은 Elemental Penetration으로 대체 | [PN] Support Gem Changes | 확인됨 |
| 출혈·중독은 이제 스킬 자체 효과에서 나와야 한다 | 위 두 줄에서 나온 결론 | 추정 |
| 1.0 트리 데이터는 출시 직전 공개 예정. 노드 위치와 경로 비용은 알 수 없다 | [PN] "will be available shortly before release" | 확인 불가 |
| 전직 노드의 배치와 포인트 비용(8점 중 몇 점인지)은 공개 문구에 없다 | README "이 모음에 없는 것" | 확인 불가 |
| 정신력(Spirit): 엔드게임 장비 없이 100 내외 | 0.5.5 지식 | 추정(1.0 확인 불가) |
| 스킬 하나에 보조 젬 최대 5개. 같은 보조 젬은 캐릭터당 한 번만 쓸 수 있다 | 0.5.5 지식 | 추정 |
| 스킬 티어별 최소 캐릭터 레벨: I=1, III=6, V=14, VII=22, IX=31, XI=41, XIII=52. 정신력 젬 티어 4=10, 8=26, 14=58 | 0.5.5 젬 레벨 요구 표(Herald of Ice 페이지)를 그대로 적용 | 추정 |
| 무기 룬: Body Rune은 무기 생명력 흡수 5–8%, Mind Rune은 무기 마나 흡수 5–8% | [PN] Item Changes | 확인됨 |

### 2.1 Knight (기사)

| 노드 / 선택지 | 문구 핵심 (판본) | 열리는 빌드 축 | 판단 |
|---|---|---|---|
| Glorious Entrance → Liberator's Chariot | 영광 100 필요. 공격 적중 시 몬스터 위력의 100%를 영광으로 얻음(유니크는 50% 감소). 이동 속도 영향을 받는 돌격 채널링, 558%, 기절 수치 400% 증가, 채널링 동안 깃발 오라, 끝나면 깃발 설치, 돌격 중 Standard 발동(재사용 대기 회복 100% 증가) [1.0 공식] | 이동기 + 보스 한 방 + 깃발 설치를 버튼 하나로 묶음 | **채택(D-1, D-3)**. 이동기 버튼이 원래 필요하므로 버튼이 늘지 않는다 |
| Bannerlord ① Maraketh Standard | 깃발이 회오리를 만들어 감속·실명, 들어가거나 나오면 폭발·밀쳐내기·아군 버프 [1.0 공식] | 군중 제어 보조 | 보조 대안. 피해·버프 수치가 공개되지 않음 |
| Bannerlord ② Karui Standard | 돌기둥 근처에서 함성을 쓰면 부서지며 강타 [1.0 공식] | 함성 기반 | **탈락**: 함성 버튼이 하나 더 필요하다 |
| Bannerlord ③ Vaal Standard | 혈액 지대(피해 + 아군 버프), 8초마다 [1.0 공식] | 물리 지속 피해 보조 | D-3 대안. 수치 미공개 |
| Bannerlord ④ Ezomyte Standard | 깃발 오라가 장착한 저주를 적에게 적용. 저주 효과 20% 감소 [1.0 공식] | **저주를 버튼 없이 운용** | **채택(D-1)**. 버튼 절감 효과가 문구로 확정된 유일한 선택지 |
| Bannerlord ⑤ Kalguuran Standard | 무기와 무관한 공격 피해의 룬 표식 위험지대(Hazard), 감전 축적 [1.0 공식] | 번개 보조 피해 | D-1 대안. 피해 수치 미공개 |
| Honourbound → Honourbound Blade | 레어·유니크가 존재감 범위 안에 있으면 2초마다 용맹 4, 영광 10 소모당 용맹 4. 최대치가 되면 Honourbound 상태가 되고, 이 동안 타격(Strike) 1회당 용맹 5를 소모해 Waves of Justice 발동 [1.0 공식] | 빠른 타격 스킬 + 영광 소모 스킬 → 자동 폭딜 구간 | **채택(D-1)**. 버튼 0개. 단 최대 용맹과 파동 피해는 **확인 불가** |
| Oathsworn | Honourbound가 될 때 무작위 비피해 성소 버프 20초 [1.0 공식] | Honourbound 부속 | 채택. 경로에 있으면 |
| Lead the Crusade ① | 영광 필요 스킬이 2초마다 영광 3 생성 + (단일 레어·유니크 상대 시 피해 15% 증가(more) / 포위 시 받는 피해 15% 감소(less)) [1.0 공식] | 보스 피해 + 맵핑 안전 | **채택(D-1, D-3)** |
| Lead the Crusade ② | 포위 시 피해 15% 증가 / 단일 레어·유니크 상대 시 받는 피해 15% 감소 | 맵핑 피해 + 보스 안전 | 피나클에서 생존이 부족할 때의 대안 |
| Esteemed Mentor → Summon Squire | 부활하는 동료. 근접 무기·근접 공격·함성·표식만 사용. 8초 안에 쓴 서로 다른 스킬 1종당 피해 20% 증가, 받는 피해 80% 감소, 원소 저항 +30% [1.0 공식] | 동료 축 / 보조 탱커 | 주 축으로는 **탈락**: AI 동작과 피해 성장(동료 피해 스케일링)을 확인할 수 없다. 포인트가 남으면 보조로 쓴다. 이 경우 버튼 0개 |
| Righteous Bastion / Block(8%) | 막은 피해의 25%를 4초 보호막으로 [1.0 공식] / 막기 확률 증가 [사전 체험] | 방패 막기 축 | **탈락**: Cyclone과 양손검은 방패를 쓸 수 없다. 방패 축은 패링 운용이 필요해 버튼이 많다 |
| Glory Generation ×2 (작은 노드) | 영광 필요 스킬이 2초마다 영광 1 생성 [사전 체험·비공식: 방송 화면, Reddit] | 영광 엔진 | 채택. 문구 신뢰도는 낮음 |
| Empowered Attack Damage | 강화 공격 피해 20% 증가 [중국어 번역 문구, 영문 미확정] | 함성 축 | 탈락(함성 버튼 필요) |
| Companion Damage / Armour and Evasion / Banner Duration | [사전 체험·비공식] | 작은 노드 | 경로에 있으면 |

### 2.2 Master at Arms (마스터 앳 암즈)

| 노드 / 선택지 | 문구 핵심 [1.0 공식] | 열리는 빌드 축 | 판단 |
|---|---|---|---|
| Lessons in War ① Forge of the Molten One | 무기를 던져 용융 구체 생성(10초, 재사용 대기 6초). 구체 3m 안에 있으면 0.6초마다 Redblade-Forged → 다음 타격이 화염 플레어 발동. 강타가 구체에 닿으면 용암 분출. 던진 무기는 회수 전까지 공격 불가 | 보스 근처에서 타격 강화 | **채택(D-2)** |
| └ Heat Mirage | Redblade 소모 시 Forged Mirage가 그 타격을 메아리(Echo)로 반복 | 무거운 타격 1회 = 2회 | **핵심 채택(D-2)** |
| └ Forged in Pain / From the Ashes / Molten Offering | 분출로 Redblade 획득(강타 필요) / 점화 확산 1.5m / 던진 무기 화염 피해의 30%를 공격 화염 피해로 추가 | 강타·점화·무기 세트 축전지 | Molten Offering 채택(2순위). 나머지 탈락: 강타를 안 쓰고 점화 축이 아님 |
| Lessons ② Tempest of the Snowy Peaks | 투사체가 폭풍에 닿으면 복제되고 얼음 폭발. 투사체 1개마다 내구도 1 감소(기본 10) | 투사체 빌드 | **탈락**: 내구도 10이라 사실상 6초마다 투사체 약 10발만 복제된다. 지속 증폭이 아니다. 활·석궁·단검 투사체 Duelist도 같은 이유로 탈락 |
| └ Myriad Flurry / Avalanche / One with Winter / Mountain's Favour | 폭풍 3개(복제 없음) / 투사체가 파괴하면 얼음 강타 / 빙결 소모 +1회 / 던진 무기 냉기의 30% 추가 | | 위와 같은 이유로 탈락 |
| Lessons ③ Conduit of the Stormy Seas | 전도체 생성. 전도체를 타격하면 Living Conduits, 투사체가 통과하면 Brinerot Arc(0.15초에 한 번) | 번개 타격 보조 | 대안(D-1 마스터 앳 암즈 변형). 아크와 전도체 피해 수치가 공개되지 않았다 |
| └ Lightning Strikes / Storm Lord / Deadly Current / Tsoatha's Blessing | 반경 안에서 쓴 타격도 Arc 발동 / 감전이면 감전 쇼크 / 체인 +1·전도체 +1 / 던진 무기 번개의 30% 추가 | | 위와 같음 |
| Traditions ① Vaal Artefacts | 공격 적중 시 출혈 악화 10%, 무기 속성 요구 30% 감소, 화염 피해로도 생명력 흡수 | 출혈 + 화염 혼합 | **채택(D-2)**: 악화 출혈은 피해 +100%[위키]. 드릴이 0.15초마다 적중하므로 10% 확률이 금방 터진다(추정) |
| Traditions ② Maraketh Artefacts | 냉기가 점화에 기여, Sand Disk가 Wind Blade 부여, 힘 15% | 모래 원반 + 바람 칼날 | 탈락: 모래 태세를 유지해야 해서 버튼과 운용 부담이 크다 |
| Traditions ③ Karui Artefacts | 최대 생명력 +200, 생명력 비용의 15%를 물리 피해로 추가, 마나 플라스크 → 보호막 | 생존 / 생명력 비용 | D-2 안전 대안(스타터 초반에는 Karui가 더 쉽다) |
| Defensive Styles ① | 분노당 적중 생명력 손실 0.5% 지연(최대 50%), 분노 효과 30% 감소 | 분노 축 | 탈락(분노 수급 수단 없음) |
| Defensive Styles ② | 생명력 흡수가 최대 생명력을 넘쳐흐름, 최대 생명력일 때 흡수 80% 감소 | 흡수 탱킹 | D-2 후반 대안 |
| Defensive Styles ③ | 최근 회피(Deflect)하지 않았으면 다음 적중 회피 + 회피 시 Frenzy 충전 | 첫 적중 방어 | **채택(D-2 스타터)**: 상시 동작, 버튼 없음 |
| Formative Years ① Blades of the Blackguard | 강타(Slam) 사용 시 칼날 분출 | 강타 축 | 탈락: 검 스킬에 강타가 거의 없다 |
| Formative Years ② Blood of the Arena | 물리 적중 피해의 20%가 Blood Loss가 되고, 막타 시 Blood Loss의 32%, 소모 시 18% 흡수 | Herald of Blood 연쇄, Rending Dash 회수 | **핵심 채택(D-2)** |
| Formative Years ③ Sand of the Dunes | 강한 기절 시 모래 원반 발동 | 기절 축 | 탈락: 강한 기절이 필요해 보스에서 빈도가 낮다 |
| Manifold Master | 무기 세트 3개, 세트마다 무료 무기 숙련 1개, 속성 요구 20% 감소, 6점이 무기 세트 포인트로 전환 | 세트 분업 | **채택(D-2)** |
| 숙련 Conviction | Blood Loss 막타 흡수 20%, **물리 적중 피해가 Lucky**, 마무리 타격(Final Strike) 2연속 | 출혈 찌르기 최상 | D-2 주 세트. **무기 종류 제한 여부 확인 불가**. 설명문이 "thrust… ancestors"라 창 전용일 가능성이 있다 |
| 숙련 Ruin | 타격이 스플래시 피해, 처치 시 영광 1, 함성이 공격 1회 추가 강화 | 맵핑 | D-2 대안(맵핑 세트) |
| 숙련 Determination | 처치 시 존재감 범위 적 위협, 패링 디버프 +1초, 6초마다 타격 1회 흡혈 강화(Vampiric Boost) | 범용 | 숙련이 무기 종류에 묶여 있다면 검용 후보(설명문 "arena") |
| 숙련 Pinpoint / Malice / Consideration / Bombardment | 재사용 대기 회복 20% / 강화 공격이 꿰뚫기·Darkness +5 / 막기 +15%·정신력 10% / 반복·체인·중독 +1 | | 던지기 세트(2번)용. 해당 세트로는 공격하지 않으므로 효과가 작다 |

### 2.3 Assassin (어쌔신)

| 노드 / 선택지 | 문구 핵심 [1.0 공식] | 열리는 축 | 판단 |
|---|---|---|---|
| Soul Collector (Killstreak) | 지역 안 처치 수에 따른 영구 보상: 25 회피·에너지 보호막 15% 증가, 60 Reaper's Touch 20, 250 스킬 속도 8%, 400 처치 시 위협, 600 치명타 확률 상승, 1000 유니크 상대 컬링 | 맵핑 가속 | **채택(S-1, S-3)** |
| Reaper's Touch | 레어·유니크 처치 시 위력당 1스택. 일반·마법 적중 시 1스택을 쓰고 무한 컬링. **유니크 상대 피해 15% 증가(more)** | 맵핑 + 보스 15% | **채택(S-1, S-3)** |
| Prospero's Blade | Soul Contracts 해제, 유니크 보스가 Prospero's Coin 드롭, 2개 장착 | ? | **확인 불가**(예시 문구가 전사되지 않음). 평가 보류 |
| Lethal Venom | 중독 피해 속도 30% 증가, 일반 중독이 걸린 대상에 새 일반 중독 불가, 만료 시 20% 확률로 20초 Necrotic 재부여 | 큰 한 방 중독 | **채택(S-3)** |
| First Blood → Bloodstalker | 은신 + 그림자 분신, 먹잇감을 잡으면 생명력 15% 회복·사슬 단검. 재사용 대기 9초 | 이동·은신 보조 | 대안. Shroud와 역할이 겹친다 |
| Marked for Death → Assassin's Mark | 고정(Immobilise) 시 Critical Weakness 10스택, 효과 42% 증가 | 치명타 | **탈락**: 1.0에서 치명타가 약화됐다(Critical Weakness는 스택당 최종 치명타 확률 +1%, 최대 10스택[PN]). 표식 버튼도 하나 늘어난다 |
| Dark Fortune | 초당 Darkness 3 재생, Darkness 잔해가 Shadowcloak 5 | 매복(Ambush) 피해 엔진 | **채택(S-1, S-3)**: 매복 1회에 Darkness 30 × 2% = 60% 증가(more) |
| Veil of Night → Into the Shadows ① | 적중당하면 은신·분신 자동 발동(재사용 대기 8초). 회피한 적중이 은신을 깨지 않음 | 방어 + 무료 매복 | 대안 |
| Veil of Night ② Elusive Shade | 은신 중 모든 적중 회피 | 방어 | **채택(S-1, S-3)** |

### 2.4 Infiltrator (인필트레이터)

| 노드 / 선택지 | 문구 핵심 [1.0 공식] | 열리는 축 | 판단 |
|---|---|---|---|
| Expert Planning | 재사용 대기 회복 30% 증가, 즉시 시전이 아닌 스킬 재사용 횟수 +1 | 덫·재사용 대기 스킬 전반 | **채택(S-2)**. 첫 전직에서 바로 효과가 난다 |
| Stolen Sight | 실명한 적이 존재감 범위에 있으면 정확도·회피 20% 증가(more), 치명타 30% 증가. 실명 효과 배율이 함께 적용됨 | 방어 | **채택(S-2)**: Shroud가 유니크를 8m 범위로 실명시킨다 |
| Perfect Crime → Scapegoat | 적중당하면 분신 생성(3초), 적중 피해의 20%를 가장 가까운 분신이 대신 받음 | 방어 | S-2 대안(피나클 생존용) |
| Grand Heist ① Maligaro's Perfection | 아이템 지급: Maligaro's Extraction(채널링으로 꿰뚫기 추출) + 추가 추출 1 | 꿰뚫기 추출 | 대안(S-1 인필트레이터 변형). 아이템 슬롯 **확인 불가** |
| Grand Heist ② Izaro's Prototype | 토템이 위험지대를 정지 상태로 보관(적이 못 밟음), 2초마다 파동으로 **폭발시키고 재장전(Rearm)**. 재사용 대기 회복 배율이 파동 주기에 적용. 10초, 반경 4m | 덫 반복 폭발 | **채택(S-2)** |
| Grand Heist ③ Cadigan's Masterwork | 지역마다 무작위 룬 수정치 1–3개 | 무작위 | **탈락**: 운에 좌우돼 설계 고정점이 되지 않는다 |
| Target: Maligaro's Workshop | 꿰뚫기가 Spectral이 됨(추출 시 혼돈 + 1.5m 폭발 60%), 추출 시 혼돈 범위 피해가 Neurotoxin(5초 고정) | 꿰뚫기 축 | 대안(S-1 변형) |
| Target: The Lord's Labyrinth → Dart Traps | 위험지대가 폭발할 때 Dart Traps 발동(0.4초, 5회): 4방향 투사체, 중독·Maim | 위험지대 보조 피해 | **채택(S-2)** |
| Target: Cadigan's Forge | 갑옷 기반 Runic Ward + 선택 스킬의 정신력 예약 0: Leylines / Remnants of Kalguur / Conductive Runes / Fragments of the Past | 룬 보호막 축 | 탈락: 보호막 수급과 소모 구조를 확인할 수 없다. 참고로 Conductive Runes도 위험지대라서 Izaro와 결합할 여지는 있다 |
| Leave No Trace | 비지속 범위 화염 스킬이 기폭제(Detonator), 기폭된 스킬 피해 20% 증가(more) | 가스·덫 기폭 | S-2 4순위(독 덫 맵핑 변형) |
| (공통) Target 노드가 Grand Heist 선택에 종속되는지 | 배치 미공개 | | **확인 불가** |

### 2.5 무기 축 검토 (직업 무관)
| 무기 | 듀얼리스트 | 쉐도우 | 비고 |
|---|---|---|---|
| 양손검 / 쌍검 | 채택(D-1·D-2·D-3) | 탈락(태세 시스템이 힘·민첩) | 1.0 양손 무기는 한손의 약 1.3배 [PN] |
| 단검 | 탈락: Duelist는 은신·Darkness 엔진이 없다 | 채택(S-1·S-3, S-2의 2번 세트) | |
| 덫 무기(양손) | 탈락 | 채택(S-2) | Clockwork Trap 재사용 +1, Incense Trap 재사용 대기 회복 20–30%(0.5.5 데이터) |
| 활·석궁 | 탈락: 마스터 앳 암즈 Tempest가 지속 증폭이 아님(위 표). 석궁은 별도 축 | 탈락 | |
| 철퇴·창·지팡이·부적 | 탈락: 직업 신규 메커니즘(태세·은신)을 버림 | 탈락 | Shockwave Totem·Herald·Rain of Blades처럼 "Any Martial Weapon" 스킬은 보조 후보로 검토 |
| 무기 무관 | Herald 계열, Attrition, 저주 | Herald, Ghost Dance, Eclipse(Any Martial, 영광·Darkness) | Eclipse는 XIII 티어라 후반 대안 |

---

## 3. 직업별 후보

### 듀얼리스트

#### D-1 기사 「행군 사이클론」 (양손검 Cyclone + 전차 + 자동 저주) — **추천 스타터**

**콘셉트**
- 맵핑: Cyclone을 누르고 있으면 회전하며 전진한다(채널링). 팩 사이를 옮겨 갈 때는 Liberator's Chariot로 돌격한다. 돌격하면 깃발이 설치되고 Ezomyte Standard가 저주를 자동으로 건다. Herald of Ash는 과잉 피해(오버킬)로 처치하면 점화 폭발을 일으켜 남은 적을 정리한다.
- 보스: Blade Conduit(노바 405% + 감전 지대 3m) 위에서 Cyclone을 유지한다. 감전 지대와 겹친 Cyclone은 "피해의 50%를 번개로 추가"하고 감전 디버프를 건다(F01). 영광이 100이 되면 Chariot를 보스에 박는다(558%, 밀 수 없는 대상에 부딪히면 폭발, F05). Chariot 1회가 영광 100을 소모하면 용맹 40이 쌓이고, 최대치가 되면 Honourbound 파동이 자동으로 터진다(F08).
- 방어: Lead the Crusade ①(포위 시 받는 피해 15% 감소), Cyclone 채널링 중 밀려나지 않음, Ezomyte + Enfeeble(적 피해 감소), Life Leech, 무기 룬 흡수, 방어구·회피(힘·민첩 장비).

**버튼**
| 구분 | 버튼 | 수 |
|---|---|---|
| 맵핑 | Cyclone(누르고 있기), Liberator's Chariot(이동 겸용) | **2** (+구르기) |
| 보스 | 위 2개 + Blade Conduit(6초 재사용 대기) | **3** |
| 0버튼 | Herald of Ash, Attrition, Ezomyte 저주, Honourbound 파동, Oathsworn | |

줄이는 방법: 맵핑에서는 Blade Conduit를 쓰지 않는다. Persistent Ground II로 감전 지대 4초를 6초로 늘리면 재사용 대기 6초와 맞물려 보스에서 거의 상시 유지된다(F15). Chariot가 이동기를 대신하므로 이동 버튼이 따로 늘지 않는다.

**무기와 무기 세트**
- 1세트: 양손검. Cyclone의 조건은 쌍검 또는 양손검이다(F01). 양손검은 무기 하나만 업그레이드하면 돼서 거래가 쉽다. Montante(공격 범위 16% 증가)나 Saw Blade(준비 태세 스킬 범위 증가)가 후보다(1.0 미리보기 표, F52). 무기 소켓에 Body Rune(생명력 흡수)과 Mind Rune(마나 흡수)을 넣는다.
- 2세트: 같은 무기를 두 세트에 함께 지정한다. 세트 교체 버튼을 쓰지 않는다.
- 쌍검 대안: 두 무기가 따로 적중해 적중 횟수가 늘어난다(공격 속도 35% 감소). Honourbound 파동처럼 "타격 1회당" 효과를 노린다면 비교해 볼 만하다. 검증 필요.

**정신력 예약** (100 내외, 추정)
| 젬 | 예약 | 이유 |
|---|---|---|
| Herald of Ash | 30 | 오버킬 20% 이상이면 점화 폭발. 물리 Cyclone으로 맵핑 연쇄(0.5.5 툴팁 + 1.0 버그 수정, F12) |
| Attrition | 30 | 레어·유니크 상대 최대 59% 증가 + 컬링 |
| Alchemist's Boon 또는 Overwhelming Presence | 30 | 플라스크 충전(1.0 상향) / 적의 기절·원소 이상 임계치 감소 |
| (Ezomyte Standard) | **확인 불가** | 지속형 메타 젬이라 예약이 있을 수 있다. 정신력이 부족하면 위 3번째 젬을 뺀다 |
| 후반 대안 | Herald of Thunder 30 | 감전 지대 위에서 감전된 적 처치 시 번개 볼트. 보스 쫄몹용 |

**스킬별 보조 젬** (괄호 안은 1.0 패치노트 기준 티어)
- **Cyclone**: Heavy Swing(근접 물리 35% 증가, 공격 속도 10% 감소) / Momentum(한 번 사용 중 2m 이동 후 40% 증가. Cyclone은 전진하며 채널링한다) / Burgeon II(채널링 1초당 20% 증가, 최대 40%) / Close Combat II(1m 이내 30% 증가, 3.5m에서 0) / Life Leech III(무기 룬으로 흡수가 충분하면 Concentrated Area로 바꿔 보스 화력 강화)
  - 뺀 후보: Brutality II(원소 피해 50% 감소가 감전 지대 번개 이득과 충돌) / Deliberation(이동 속도 페널티가 Momentum·전진과 충돌) / Rapid Attacks(증가 계열이라 효율 낮음) / Elemental Armament II(번개는 지대 위에서만 붙어서 맵핑 효율 낮음)
- **Blade Conduit**: Persistent Ground II(1.0 티어 5, 지대 지속 50% 증가 + 파괴 불가) / Encroaching Ground(1.0: 초당 반경 10% 증가, 최대 50%) / Lightning Exposure(감전 시 노출 8초, 1.0 노출 -30%) / Elemental Armament II(공격 원소 피해 25% 증가)
- **Liberator's Chariot**: Brutality II(이 스킬은 물리 단일 타격이라 충돌 없음) / Heft(최대 물리 피해 30% 증가) / Execute I(저생명력 대상 40% 증가)
- **Herald of Ash**: Deadly Herald(30% 증가)
- **Ezomyte Standard 소켓**: Enfeeble(적 피해 20–29% 감소. 20% 감소 패널티를 반영하면 16–23.2%) + Heightened Curse(저주 효과 25% 증가). 피해를 노리면 Vulnerability(방어도 무시)나 Elemental Weakness(원소 저항 -40~59% × 0.8 = -32~47.2%)로 바꾼다.

**전직 순서** (경로 비용은 확인 불가)
1. 첫 전직: Lead the Crusade ① (+ Glory Generation 작은 노드)
2. 둘째: Glorious Entrance (Chariot)
3. 셋째: Bannerlord → Ezomyte
4. 넷째: Honourbound (+ Oathsworn)
- 남는 점수: Armour and Evasion / Companion·Squire는 넣지 않는다

**1레벨부터 성장 루트** (레벨은 2.0 전제의 티어 추정)
| 레벨 | 스킬 / 행동 | 비고 |
|---|---|---|
| 1 | Charged Slash(I) 또는 기본 공격, 양손검 | 번개 75% 전환, 감전 확률 325% 증가 |
| 6 | Haemorrhage(III)를 단일 대상용으로 | 출혈이 없으면 파열 이득은 없고 3연타 피해만 있다 |
| 10 | Herald of Ash(정신력 4티어) | |
| 14 | Rending Dash(V) 이동기 | Chariot 전까지 이동기 |
| 22 | **Cyclone(VII) 주력 전환** + Momentum·Burgeon | |
| 첫 전직 | Lead the Crusade | |
| 31 | Blade Conduit(IX) | 보스 감전 지대 |
| 둘째 전직 | Chariot 습득 → Rending Dash 제거(버튼 1개 감소) | |
| 셋째·넷째 | Ezomyte + Enfeeble, Honourbound | |
| 엔드게임 | Attrition, 보조 젬 5칸, 무기 룬 | |

**단계별 평가**
| 단계 | 평가 | 근거 |
|---|---|---|
| 스타터 | 상 | 레벨 22부터 버튼 1개로 이동하며 공격한다. 장비 의존이 낮고 무기 하나가 핵심이다 |
| 성장 | 중상 | 감전 지대가 붙은 Cyclone(50% 번개 추가) + 노출 + 저주로 보스 화력이 오른다 |
| 피나클 | 중상(불확실) | Chariot 558% 일격 반복, Attrition 최대 59%, Honourbound 파동. 파동 수치가 확인 불가라 상한은 미정이다. 근접 채널링이라 회피 기믹에서 손실이 있다 |
| T15 | 상 | 이동 중 공격, 밀려나지 않음, 저주 자동화. 단 "원소 지대 제거"류 맵 수정치가 있으면 보스 화력이 떨어진다 |

**결론을 바꿀 수 있는 미확인 전제**
- Cyclone이 원소 지대를 벗어난 뒤에도 원소를 유지하는가: 툴팁은 "Overlapping … takes on that Element"뿐이다. 겹쳐 있는 동안만이라고 보고 설계했다(추정). 유지된다면 맵핑도 번개형이 되어 Herald of Thunder를 1순위로 올린다.
- Honourbound의 최대 용맹과 Waves of Justice 피해: 확인 불가. 약하면 Honourbound 대신 Squire(보조 탱커)나 작은 노드로 바꾼다.
- Glory Generation 작은 노드 문구: 비공식 출처. 없더라도 Lead the Crusade의 3/2초와 적중 생성만으로 Chariot는 돌아간다(추정).
- Chariot 영광 생성 속도: 위키 기준 "스킬마다 몬스터당 0.5초에 1회"가 1.0에도 유지된다면, 유니크(위력 20 × 50% = 10)를 상대로 초당 20, 약 5초마다 1회다(위키 + 단순 곱셈, 추정).
- Ezomyte Standard의 정신력 예약과, Chariot 깃발이 Standard를 발동하는지: 문구상 "Placed Banners"이고 Chariot 깃발은 "placed when the charge ends"라서 된다고 봤다(추정).
- Momentum이 채널링 스킬의 "한 번 사용"을 어떻게 세는지: 검증 필요.

**출시 후 테스트 항목**
1. Blade Conduit 감전 지대 위 Cyclone: 번개 50% 추가가 붙는지, 지대를 나온 뒤 몇 초 유지되는지, 감전 디버프가 걸리는지
2. Chariot: 유니크 상대 영광 100 충전 시간, 돌격 종료 시 깃발 설치 → Ezomyte 저주 적용 여부
3. Honourbound: 최대 용맹 값, Chariot 1회당 용맹 40 획득, Cyclone 타격 속도에 따른 파동 개수와 피해
4. Lead the Crusade 영광 생성이 Chariot에 적용되는지, 작은 노드 Glory Generation의 실제 문구
5. Momentum·Burgeon이 Cyclone 채널링에 적용되는지
6. Standard 정신력 예약량

---

#### D-2 마스터 앳 암즈 「혈투사의 찌르기」 (양손검 Perforate 출혈 + Forge 메아리)

**콘셉트**
- 맵핑: Perforate는 세 번 찌른 뒤 마무리 드릴(0.15초마다 적중, 출혈 크기 400% 증가)로 끝난다. Blood of the Arena가 모든 물리 적중을 Blood Loss로 만들고, Herald of Blood가 처치마다 피의 폭발을 일으켜 팩을 연쇄로 정리한다(F21, F25). 이동은 Rending Dash(Blood Loss 소모 시 추가 생명력 손실)로 한다.
- 보스: Forge of the Molten One을 보스 옆에 던지고 구체 3m 안에서 Perforate를 쓴다. 키를 누른 채 준비 태세(Ready Stance)에 들어가면 출혈을 건 상태라 Blood Stance가 되고, 거기서 다시 쓰면 마무리 드릴이 즉시 나가며 Blood Nova가 붙는다(F16, F54). Conviction은 물리 적중을 Lucky로 만들고 마무리 타격을 2연속으로 하게 한다. Heat Mirage는 0.6초마다 타격 1회를 메아리로 반복한다. Vaal Artefacts의 출혈 악화(+100%)로 출혈 피해가 두 배가 된다. 4.9초마다 Rending Dash로 쌓인 Blood Loss를 터뜨린다.
- 방어: Defensive Styles ③(다음 적중 회피 + Frenzy), Blood of the Arena 흡수, Life Leech, 2·3번 세트에 따른 숙련(Consideration 막기 +15% 등).

**버튼**
| 구분 | 버튼 | 수 |
|---|---|---|
| 맵핑 | Perforate(짧게 누름/누르고 있기 같은 키), Rending Dash | **2** |
| 보스 | 위 2개 + Forge of the Molten One(10초 → Prolonged Duration II로 13.5초) | **3** |
| 선택 | Haemorrhage(출혈 파열 폭딜) | +1 = 4 |
| 0버튼 | Herald of Blood, Blood of the Arena, Defensive Styles, Attrition | |

줄이는 방법: Haemorrhage를 빼도 Perforate 혼자 출혈을 걸고 유지할 수 있다. Forge 지속 시간을 늘려 던지는 횟수를 줄인다. 준비 태세는 같은 키를 누르고 있는 것이라 버튼이 늘지 않는다.

**무기와 무기 세트 (Manifold Master 3세트)**
- 1세트: 양손검(Perforate·Rending Dash). 숙련 Conviction(무기 종류 제한 확인 불가). 제한이 있다면 Determination(6초마다 흡혈 강화).
- 2세트: Forge를 던질 근접 무기(화염 추가 피해가 붙은 한손 무기. Molten Offering을 찍으면 그 화염의 30%를 1세트 공격에 더한다). Forge를 이 세트에 지정하면 쓸 때 자동으로 세트가 바뀌고, 다음 Perforate에서 1세트로 돌아온다(위키 세트 규칙 적용, 검증 필요). "던진 무기는 회수 전까지 공격 불가" 문제를 세트 분리로 피하는 설계다.
- 3세트: 맵핑 전용으로 Ruin(타격 스플래시)을 둘 수 있다. 다만 수동 교체 버튼이 하나 늘어난다. 기본안은 3세트를 쓰지 않는 것이다.

**정신력 예약**
| 젬 | 예약 | 이유 |
|---|---|---|
| Herald of Blood | 30 | 1.0: 출혈 크기 10–29%, 물리 피해 20% 증가. 시체 파괴 없음 |
| Attrition | 30 | 보스 화력 |
| Blood of the Arena | **확인 불가** | 전직이 주는 지속 버프. 예약이 있으면 Attrition을 뺀다 |
| 대안 | Time of Need(30) | 생존 |

**스킬별 보조 젬**
- **Perforate**: Deep Cuts II(출혈 크기 100% 증가, 적중 피해 30% 감소) / Heavy Swing / Heft(최대 물리 30% 증가 → 적중 전 피해가 커져 출혈도 커짐) / Close Combat II / Life Leech III
  - 뺀 후보: Brutality II(원소 50% 감소가 Forge 화염 플레어·Molten Offering과 충돌. Forge를 빼는 변형에서는 1순위) / Rupture(강한 기절 상태가 필요) / Concentrated Area(드릴 범위가 줄어 맵핑 손해)
- **Rending Dash**: Cooldown Recovery II(4.9초 → 약 3.5초) / Momentum
- **Forge of the Molten One**: Prolonged Duration II(지속 35% 증가)
- **Herald of Blood**: Deadly Herald
- **Haemorrhage**(선택): Heavy Swing·Heft는 Perforate에 이미 썼으므로(같은 젬 캐릭터당 1회 규칙, 추정) 남은 젬으로 Execute I(저생명력 대상 40% 증가)과 Concentrated Area를 넣는다. 보조 젬 규칙은 출시 후 확인한 뒤 정한다.

**전직 순서**
1. Formative Years → Blood of the Arena (Herald of Blood 맵핑 엔진, 흡수)
2. Traditions → Vaal Artefacts (출혈 악화, 속성 요구 감소). 초반 생존이 부족하면 Karui(+200 생명력)를 먼저 찍고 나중에 바꾼다(재선택 비용은 확인 불가)
3. Lessons in War → Forge + Heat Mirage
4. Manifold Master 또는 Defensive Styles ③ (점수가 남는 만큼. Molten Offering은 그다음)

**1레벨부터 성장 루트**
| 레벨 | 스킬 / 행동 |
|---|---|
| 1 | Charged Slash(I)로 시작, 양손검 |
| 6 | Haemorrhage(III) |
| 10 | Herald of Blood(4티어). 출혈이 없는 동안은 효과가 약하다 |
| 14 | **Perforate(V) + Rending Dash(V) 주력 전환** |
| 첫 전직 | Blood of the Arena → Herald of Blood가 모든 처치에서 발동 |
| 둘째 | Vaal Artefacts |
| 셋째 | Forge + Heat Mirage, 2세트 무기 준비 |
| 넷째 | Manifold Master / Defensive Styles |
| 엔드게임 | Deep Cuts II·Heft 등 티어 5 보조 젬, 양손검 업그레이드 |

**단계별 평가**
| 단계 | 평가 | 근거 |
|---|---|---|
| 스타터 | 중상 | 레벨 14부터 주력이 완성되고 첫 전직부터 맵핑 엔진이 돈다. 찌르기 사거리 때문에 이동 속도는 Cyclone보다 느리다 |
| 성장 | 상 | 출혈 30% × 8초[PN], 드릴 400% 증가, 악화 +100%[위키], Lucky |
| 피나클 | 상(불확실) | 단일 대상 구조가 가장 탄탄하다. 다만 출혈은 가장 강한 1개만 피해를 준다[위키]. 구체 3m 안에 서 있어야 하는 제약이 있다 |
| T15 | 중상 | Herald of Blood 연쇄가 핵심이다. "출혈 면역", "적 생명력 회복" 수정치에 약하다 |

**결론을 바꿀 수 있는 미확인 전제**
- 숙련이 무기 종류에 묶이는가(Conviction): 확인 불가. 묶인다면 Lucky와 마무리 2연속이 사라지고 보스 평가가 한 단계 내려간다.
- Forge를 2세트에 지정했을 때 2세트 무기가 던져지고 1세트로 계속 공격할 수 있는가: 검증 필요. 안 되면 Forge를 빼고 Brutality II를 넣는다.
- Blood of the Arena가 정신력을 예약하는가: 확인 불가.
- Herald of Blood가 Blood of the Arena의 "적중으로 생긴 Blood Loss"로도 발동하는가: 문구상 "enemy with Blood Loss"라서 된다고 봤다(추정).
- Heat Mirage 메아리가 출혈을 다시 거는가: 검증 필요.

**출시 후 테스트 항목**
1. 2세트에 지정한 Forge의 던지기 → 1세트 Perforate 사용 가능 여부와 세트 교체 지연
2. Conviction 숙련을 양손검 세트에서 고를 수 있는지
3. Perforate 준비 태세 → Blood Stance 진입 조건(출혈을 건 직후 누르고 있기)
4. 드릴 0.15초 적중 × Vaal 10% → 악화까지 걸리는 시간
5. Herald of Blood가 일반 몹 처치마다 터지는지(Blood of the Arena만 있을 때)

---

#### D-3 기사 「매장된 칼날」 (양손 Blade Plunge + Rain of Steel) — 보류 후보

**콘셉트**: Blade Plunge(V, 양손검 단독, 채널링)가 균열 3개를 만들고 끝점마다 Buried Blade를 발동한다. 채널링을 끝내면 칼날이 모두 폭발한다(F28). Knight의 영광 생성(Lead the Crusade 3/2초 + 작은 노드)으로 Rain of Steel(XIII, 영광 40, 18발 + 칼날)을 주기적으로 떨어뜨린다. Seething Metal(정신력 30)이 칼날을 떠다니는 검으로 바꾼다. 문구가 잘려 있어 확인 불가. Chieftain Sword는 "Buried Blades are Ancestrally Boosted"다.

**버튼**: Blade Plunge(누르고 있기) · Rain of Steel · Liberator's Chariot = 3

**보류 이유**
- Buried Blade 폭발 피해가 어디에도 공개되지 않았다(vaal.tools 404). Seething Metal 문구는 사전 체험 캡처라 잘려 있다.
- Rain of Steel이 XIII 티어(레벨 52 추정)라 스타터 시점에 핵심이 없다.
- 1.3절에서 밝힌 대로 기존 빌드 주제와 겹친다.

**출시 후 다시 볼 조건**: Buried Blade 피해 계수가 Perforate 드릴에 견줄 만하면 D-2의 대안으로 재평가한다.

**출시 후 테스트 항목**: Buried Blade 폭발 피해, Chieftain Sword 조상 강화 배율, Lead the Crusade 영광 생성이 Rain of Steel에 적용되는지(문구상 "Skills which require Glory"이므로 적용된다고 추정)

---

### 쉐도우

> 쉐도우 단검·덫 스킬 문구는 vaal.tools가 "태국 클라이언트 캡처를 영어로 재구성한 예비본"이라고 밝혔다[1.0 예비·태국]. 수치와 용어가 바뀔 수 있다. 전직 노드 문구는 공식 이미지 기반이다.

#### S-2 인필트레이터 「이자로의 덫 공방」 (덫 무기 Freezing + Concussive + Izaro's Prototype) — **추천 스타터**

**콘셉트**
- 맵핑: Freezing Trap(I)을 팩에 던져 얼린다(빙결 축적 250% 증가, 작은 폭발 8개). 이어 Concussive Trap(III)으로 충격파를 일으키면 얼어 있는 대상이 Icy Blast(공격 피해 1363%)로 폭발한다(F34). Herald of Ice가 빙결된 적을 산산조각 내 처치하면 얼음 폭발이 연쇄된다. 덫이 터질 때마다 Lord's Labyrinth의 Dart Traps(중독·Maim)가 나간다. Expert Planning(재사용 +1회, 재사용 대기 회복 30%)과 Clockwork Trap 무기(+1회), Scrap Collector(재사용 대기 우회)로 재사용 대기를 메운다.
- 보스: Izaro's Prototype 토템을 놓고 그 4m 안에 두 덫을 던진다. 토템은 2초마다(재사용 대기 회복 배율 적용) 덫을 터뜨리고 재장전한다. 한 번 던진 덫이 토템 지속 시간 동안 반복된다. 유니크는 1.0부터 빙결을 3번 소모할 수 있다(F40). Cold Exposure로 냉기 저항 -30%를 건다.
- 방어: 원거리, 빙결·강한 기절로 적을 묶음, Shroud(2세트 단검)로 은신 + 유니크 8m 실명 → Stolen Sight(회피·정확도 20% 증가). 실명 효과 배율이 함께 적용된다. 은신에 들어가면 덫 스킬 재사용이 1회씩 돌아온다[위키].

**버튼**
| 구분 | 버튼 | 수 |
|---|---|---|
| 맵핑 | Freezing Trap, Concussive Trap, Shroud(이동 겸용) | **3** |
| 보스 | Izaro's Prototype, Freezing Trap, Concussive Trap (+ Shroud) | **3–4** |
| 선택 | Shrapnel Trap(무기 기본 스킬. 꿰뚫기 3회 → Freezing이 추출할 때 Ice Fragment), Contingency Plan(덫 재사용 대기 초기화, 50초) | +1–2 |
| 0버튼 | Dart Traps, Herald of Ice, Scrap Collector, Ghost Dance, Stolen Sight | |

줄이는 방법: 보스에서는 토템이 다시 던지는 일을 대신하므로 덫마다 한 번씩만 누르면 된다. 덫 종류를 두 개로 고정하고 Fire Trap·Detonate·Cluster Trap은 넣지 않는다. Shroud 하나가 이동·은신·실명·덫 충전 네 가지를 맡는다.

**무기와 무기 세트**
- 1세트: 덫 무기(양손, 민첩·지능). 덫 스킬 조건은 "Requires: Trap". 1.0 미리보기 기준 Clockwork Trap(덫 투척 재사용 +1회)이 1순위, Incense Trap(재사용 대기 회복 20–30%, 0.5.5 데이터)이 대안이다. 덫 피해는 무기 공격 피해에서 나오므로 물리 피해 수치가 높은 무기를 고른다.
- 2세트: 단검(Shroud 전용). Shroud에 2세트를 지정해 쓸 때 자동 교체되게 한다(위키 세트 규칙, 검증 필요). Phantom Kris(분신 한도 +1)는 S-2에 큰 의미가 없다.

**정신력 예약**
| 젬 | 예약 | 이유 |
|---|---|---|
| Herald of Ice | 30 | 빙결 → 산산조각 연쇄 폭발(공격 피해 70–286%). 덫 폭발도 비전령 공격 적중이다 |
| Scrap Collector | 30 | 덫 폭발 시 고철 잔해 → 4개 모으면 Ordnance(재사용 대기 우회, 최대 3) [사전 체험] |
| Ghost Dance | 30 | 회피 기반 에너지 보호막 회복 |
| 대안 | Overwhelming Presence(원소 이상 임계치 18–24% 감소 → 빙결이 쉬워짐) | 보스 빙결이 부족하면 Ghost Dance와 바꾼다 |
| 키스톤 대안 | Embrace the Night(정신력 없음, Nightguard) | 헤럴드를 모두 잃는다. 피나클에서 생존이 문제일 때만 검토. 수치 확인 불가 |

**스킬별 보조 젬**
- **Freezing Trap**: Cold Exposure(1.0: 빙결시키면 노출 8초) / Freeze(빙결 축적 50% 증가) / Deep Freeze(빙결 지속 50% 증가) / Rearm I(1.0: 25% 초과 확률 재장전) / Elemental Armament I
- **Concussive Trap**: Rearm II(35%) / Elemental Armament II(25%) / Heft(냉기로 전환되기 전 최대 물리 30% 증가) / Concentrated Area(보스. 맵핑에서는 Magnified Area I) / Elemental Focus(원소 25% 증가, 원소 이상 불가. 빙결은 Freezing Trap이 맡는다)
  - 뺀 후보: Brutality(원소 50% 감소) / Hourglass(재사용 대기 10초 추가) / Delayed Reaction(지속이 없는 위험지대가 2초 뒤에 터짐. 토템과의 상호작용 확인 불가)
- **Izaro's Prototype**: Cooldown Recovery II(파동 주기 단축. 2초 ÷ (1 + 0.3 + 0.4) ≈ 1.18초, 단순 계산·추정) / Prolonged Duration II(10초 → 13.5초) / Hardy Totems II / Urgent Totems II
- **Shroud**: Blinding Potency(1.0: 실명 효과 40% 증가 → Stolen Sight 강화) / Cooldown Recovery I
- 1.0 신규 Multitrap, Planned Fuse, Elemental Penetration 등은 이름만 공개돼 확인 불가. 출시 후 비교한다.

**전직 순서**
1. Expert Planning (첫 전직부터 Freezing 2회 → 3회, Concussive 3회 → 4회)
2. Grand Heist → Izaro's Prototype
3. Target: The Lord's Labyrinth (Dart Traps)
4. Stolen Sight (+ 남으면 Perfect Crime / Leave No Trace)

**1레벨부터 성장 루트**
| 레벨 | 스킬 / 행동 |
|---|---|
| 1 | Freezing Trap(I) + 덫 무기(기본 Shrapnel Trap), 2세트 단검 Shroud(I) |
| 6 | Concussive Trap(III) → 빙결 + Icy Blast 콤보 완성 |
| 10 | Herald of Ice, Ghost Dance(4티어) |
| 첫 전직 | Expert Planning |
| 14–22 | Fire Trap(V)·Poison Trap(VII)은 쓰지 않는다(버튼 절감). 보조 젬 강화 |
| 둘째 전직 | Izaro's Prototype → 보스 반복 폭발 |
| 셋째 | Lord's Labyrinth |
| 46 이후 | Scrap Collector |
| 넷째 | Stolen Sight |
| 엔드게임 | Clockwork Trap, Contingency Plan(XI, 선택), Cluster Trap(XIII, 꿰뚫기 3회 → Freezing 추출 → Ice Fragment, 선택) |

**단계별 평가**
| 단계 | 평가 | 근거 |
|---|---|---|
| 스타터 | 상 | 레벨 6에 핵심 콤보(I + III 티어)가 완성된다. 원거리라 안전하고 장비 의존은 덫 무기 하나다 |
| 성장 | 상 | 노출 -30%[PN], 빙결 3회 소모[PN], Herald of Ice 연쇄 |
| 피나클 | 상(토템 동작에 좌우) | 토템이 재장전을 반복한다면 단일 대상 최상위권이다. 반복하지 않더라도 두 덫 콤보는 남는다 |
| T15 | 중상 | 재사용 대기형 맵핑이라 순수 속도는 Cyclone·Whirling Blades보다 낮다. "재사용 대기 회복 감소" 맵 수정치에 약하다 |

**결론을 바꿀 수 있는 미확인 전제**
- Izaro 파동이 덫을 "폭발 + 재장전"한 뒤 덫이 다시 무장 상태가 되어 다음 파동에 또 터지는가. 문구는 "periodically releases a Pulse, detonating and Rearming the Hazards"이고, 1.0 위험지대는 무장 중에만 지속 시간이 줄어든다[PN]. 반복된다고 추정했다. **검증 필요(핵심)**
- 파동이 두 덫을 동시에 터뜨릴 때 Concussive가 "같은 파동의 빙결"을 볼 수 있는가, 아니면 이전 파동의 빙결만 쓰는가: 검증 필요. 앞의 경우가 아니어도 다음 파동에서 터진다.
- Icy Blast가 빙결을 소모하는가, 몇 번까지 되는가(유니크 3회): 검증 필요.
- 덫 스킬 문구 자체가 태국 캡처 예비본: 수치 변동 위험이 있다.
- Target 노드가 Grand Heist 선택과 독립인가: 확인 불가.
- Scrap Collector의 사전 체험 수치(58% 초과 확률, 4개당 1 Ordnance)와 티어.

**출시 후 테스트 항목**
1. 토템 1개 + Freezing + Concussive를 4m 안에 두고 10초 동안 터지는 횟수
2. Expert Planning이 덫 재사용 횟수와 토템 파동 주기를 동시에 바꾸는지
3. Shroud(2세트 단검) 은신 진입 시 덫 재사용 +1회, 자동 세트 교체 지연
4. Dart Traps가 토템 파동 폭발마다 발동하는지(0.4초, 5회 한도)
5. Herald of Ice가 덫 폭발 산산조각에 반응하는지

---

#### S-1 어쌔신 「암흑 칼날비」 (쌍단검 Whirling Blades + Blade Vortex + Shroud) — 버튼 최소 대안

**콘셉트**
- 맵핑: Shroud로 팩에 돌진해 은신한다. 이어 Whirling Blades를 쓰면 매복이 되어 전진 회전과 나선 칼날을 뿌린다(기본 20발, 매복 시 소모한 Darkness 1당 +1발, 쌍수 시 35% 더 많은 투사체). Darkness 30이면 매복 피해 60% 증가다(공식 2% × 30). 은신 밖에서 처치하면 Shroud 재사용 대기가 초기화된다. Reaper's Touch는 레어를 잡은 뒤 일반·마법 몬스터를 컬링하고, Killstreak는 지역 안 보상을 누적한다.
- 보스: Whirling Blades(꿰뚫기 크기 250% 증가)로 꿰뚫기를 최대 20스택까지 쌓는다(F31). Blade Vortex를 채널링하면 공격마다 꿰뚫기 1개를 추출해 칼날을 만든다. 추출한 꿰뚫기 1개당 피해 100% 증가. Shroud는 7초마다 매복 1회에 쓴다. Reaper's Touch는 유니크 상대 15% 증가다.
- 방어: Elusive Shade(은신 중 모든 적중 회피), Killstreak 회피·에너지 보호막 15% 증가, Dark Fortune의 Shadowcloak(물리 적중 피해 감소), Ghost Dance.

**버튼**: 맵핑 Shroud + Whirling Blades = **2** / 보스 + Blade Vortex(누르고 있기) = **3**

**무기**: 1세트 단검 2개(Dagger 조건). Moon Dagger(매복 타격이 Lunaris 강화), Cinquedea(적중 시 꿰뚫기 추가 추출). 둘 다 1.0 미리보기이고 수치는 확인 불가. 2세트는 같은 무기로 둔다.

**정신력**: Ghost Dance 30 + Cloak of Darkness 60(소모한 Darkness 1당 보호막 10, 4초)[사전 체험]. 대안은 Grim Bargain 60(치명타 시 Darkness. 문구가 잘려 확인 불가)

**보조 젬**
- **Whirling Blades**: Brutality II / Retreat II(최근 근접 적중 시 투사체 피해 25% 증가. Shroud가 근접 공격이라 조건을 채운다) / Close Combat II / Pierce I / Heavy Projectiles II(1.0: 투사체 피해 15% 증가)
- **Blade Vortex**: Burgeon II / Rapid Attacks II(추출 속도) / Heft / Execute II
- **Shroud**: Cooldown Recovery II / Momentum

**전직 순서**: Dark Fortune → Reaper's Touch → Soul Collector → Veil of Night(Elusive Shade)

**성장 루트**: 1 Ethereal Knives(I, 12발 꿰뚫기 부채꼴) + Shroud(I) → 10 Ghost Dance → 22 **Whirling Blades(VII) 주력 전환** → 41 **Blade Vortex(XI)** → 58 Cloak of Darkness

**단계별 평가**: 스타터 중상(레벨 22까지는 Ethereal Knives로 무난) / 성장 상(맵핑) / 피나클 중(칼날 피해 확인 불가, 근접 궤도 반경 1.5m) / T15 상(2버튼 맵핑, 은신 회피)

**미확인 전제**
- Blade Vortex 칼날의 실제 피해 계수: 확인 불가. 툴팁에는 추출 공격 25%와 "추출한 꿰뚫기 1개당 100% 증가"만 있다.
- 1.0 꿰뚫기 기본 저장량: 확인 불가.
- 보스의 탐지 범위는 화면 전체라 은신이 바로 깨진다[위키]. 매복 1회만 노린다.
- Darkness 배율: 공식 전직 문구는 2%, 위키는 3%. 공식 2%를 따랐다.

**출시 후 테스트 항목**: Blade Vortex 칼날 피해, Whirling Blades 매복 투사체 수(Darkness 30), Shroud 초기화 빈도, Retreat II 조건 충족 여부

---

#### S-3 어쌔신 「독사의 안개」 (단검 Viper Strike + Pestilent Volley 중독)

**콘셉트**
- 맵핑: Viper Strike(I)로 대상을 중독시킨다. 멀면 돌진하며 Virulent Burst가 나간다. 그 대상에 Pestilent Volley(III)를 던지면 독 가스 구름이 생겨 가장 강한 중독을 주변으로 퍼뜨린다. Herald of Plague가 처치 시 중독을 퍼뜨린다.
- 보스: Shroud → 매복 Viper Strike(Darkness 60% 증가, 다음 근접 3회가 Virulent Burst 발동)로 큰 중독 하나를 건다. Lethal Venom이 중독을 30% 빠르게 하고, 20% 확률로 20초 Necrotic을 재부여해 중독 한도와 별개로 쌓는다.
- 방어: S-1과 같다(Elusive Shade, Killstreak, Ghost Dance).

**버튼**: Viper Strike, Pestilent Volley, Shroud = **3**(맵핑·보스 같음)

**정신력**: Herald of Plague 30, Ghost Dance 30, Cloak of Darkness 60 또는 Overwhelming Presence

**보조 젬**
- **Viper Strike**: Deadly Poison II(중독 크기 100% 증가) / Chaos Attunement(1.0: 혼돈 20% 추가, 패널티 없음) / Heft / Heavy Swing / Withering Touch(1.0: 피해 감소 패널티 삭제, Withered는 지속 피해 5% 증가 × 최대 10스택)
- **Pestilent Volley**: Deadly Poison I / Magnified Area I / Long Fuse I(1.0: 조기 폭발 허용, 기폭 30% 증가)
- 뺀 후보: Escalating Poison(중독 +1이지만 지속 20% 감소. Lethal Venom은 같은 대상에 일반 중독을 하나만 허용하므로 충돌)

**전직 순서**: Lethal Venom → Dark Fortune → Reaper's Touch → Veil of Night

**단계별 평가**: 스타터 중상(I·III 티어로 바로 완성) / 성장 중 / 피나클 중(일반 중독 한도 1[위키] + Lethal Venom 덮어쓰기 금지로 상한이 낮다. Necrotic 누적은 기대값 1–2개 수준, 단순 추정) / T15 중(가스 구름 기폭제가 없어 화염 폭발 548%를 쓰지 못한다)

**미확인 전제**: Lethal Venom과 "덮어쓰기 금지"가 실전에서 피해를 얼마나 깎는가, 가스 구름이 Necrotic인지(1.0 규칙상 Necrotic), Viper Strike 쌍수 +1 중독이 Lethal Venom과 충돌하는가

**출시 후 테스트 항목**: 보스에서 중독 갱신 공백, Necrotic 재부여 빈도, Herald of Plague 확산

> S-3은 1.0 중독 규칙(일반 중독 한도 1, 트리 중독 출처 제거) 때문에 상한이 낮다. 3순위로 둔다. 기폭제를 쓸 수 있는 인필트레이터(Leave No Trace)로 옮기는 변형이 더 낫지만, 그러면 S-2와 겹친다.

---

## 4. 추천

### 4.1 듀얼리스트: **D-1 기사 「행군 사이클론」**
- 이유 1(버튼): 맵핑 2개(Cyclone + 이동 겸용 Chariot), 보스 3개다. 저주(Ezomyte)와 폭딜(Honourbound)이 0버튼으로 돌아간다.
- 이유 2(근거 신뢰도): Cyclone·Blade Conduit은 공식 출시 페이지와 Deep Dive 툴팁에 있다. Chariot·Lead the Crusade·Bannerlord·Honourbound는 공식 이미지 문구다. 핵심 미확인(원소 유지, 파동 수치)이 틀려도 기본 구조(Cyclone + 지대 + Chariot)는 무너지지 않는다.
- 이유 3(안전성): Lead the Crusade의 피해 감소, 밀려나지 않는 채널링, Enfeeble 자동 적용.
- 보스 화력만 보면 D-2가 더 높을 수 있다. 두 번째 듀얼리스트나, D-1의 Honourbound가 약하다고 확인된 경우 D-2로 간다.

### 4.2 쉐도우: **S-2 인필트레이터 「이자로의 덫 공방」**
- 이유 1(스타터): 레벨 6에 I·III 티어 두 덫으로 핵심 콤보가 완성된다. 원거리이고 장비 부담이 덫 무기 하나다.
- 이유 2(피나클): Concussive의 빙결 대상 1363%, 유니크 빙결 3회 소모, 노출 -30%, 토템 반복이 모두 문구로 공개된 수치다. 토템 반복이 안 돼도 두 덫 콤보는 남는다.
- 약점: 보스 버튼 3–4개, 재사용 대기형 맵핑 속도, 쉐도우 스킬 문구가 예비본이라는 점.
- 버튼 수가 가장 중요하다면 S-1(맵핑 2개)을 고른다. 다만 S-1은 보스 피해(Blade Vortex 칼날 계수)가 확인 불가다.
- 1.3절의 겹침 고지 참고.

### 4.3 첫 캐릭터: **듀얼리스트(D-1)**
- 듀얼리스트 스킬 툴팁은 공식 출시 페이지와 Gamescom 영상에서 옮겼다. 쉐도우 스킬 툴팁은 태국 캡처 예비본이라 자료 위험이 더 크다.
- D-1은 은신·무장 시간·토템 같은 출시 후 확인이 필요한 장치가 적다. 1버튼 이동 공격이라 리그 초반 캠페인과 맵핑에서 실수할 여지가 적다.
- S-2는 출시 후 토템 반복 동작이 확인되면 두 번째 캐릭터로 가장 기대되는 안이다.

---

## 5. 설계를 정한 사실 표

| ID | 사실(근거 문구 요약) | 출처 | 판본 | 상태 |
|---|---|---|---|---|
| F01 | Cyclone: Dual Swords/Two Hand Sword, 공격 피해 78%, 공격 속도 330%, 채널링하며 전진, 원소 지대와 겹치면 그 원소를 얻고 디버프 부여, "Elemental cyclones Gain 50% of damage as … corresponding Type", Blood/Sand 강화 8초, 채널링 중 밀려나지 않음, Tier VII | vaal.tools sword-skills (출처 표기: Official release page, Gamescom) | 1.0 2차(Lv20) | 확인됨 |
| F02 | 검 티어: I Bloodied Blade·Engage·Charged Slash·Sand Scour / III Earthrend·Haemorrhage·Intimidate / V Blade Plunge·Rending Dash·Perforate / VII Cyclone / IX Echoing Strikes·Blade Conduit·Blood Rage / XI Worldcutter / XIII Rain of Steel | vaal.tools sword-skills 이미지 alt | 1.0 2차 | 확인됨(2차) |
| F03 | 단검·덫 티어: I Shroud·Freezing Trap·Ethereal Knives·Viper Strike / III Blade of Night·Concussive Trap·Pestilent Volley / V Fire Trap·Shadow Assault·Whispers / VII Shadow Extraction·Whirling Blades·Poison Trap / IX Electrocution Trap·Detonate·Duplicity / XI Null Trap·Contingency Plan·Blade Vortex / XIII Cluster Trap·Eclipse | vaal.tools dagger-trap-skills 이미지 alt | 1.0 예비·태국 | 확인됨(예비) |
| F04 | Blade Conduit: 405%, 100% 번개 전환, 노바·감전 지대 3m, 지대 4초, 재사용 대기 6초 | vaal.tools (Duelist Deep Dive) | 1.0 2차 | 확인됨 |
| F05 | Liberator's Chariot: 영광 100 필요, 적중 시 몬스터 위력 100%를 영광으로(유니크 50% 감소), 558%, 기절 400% 증가, 깃발 오라·종료 시 설치, 돌격 중 Standard 발동 | duelist.md | 1.0 공식 | 확인됨 |
| F06 | Lead the Crusade: 2초마다 영광 3 + 선택 ①② | duelist.md | 1.0 공식 | 확인됨 |
| F07 | Glory Generation 작은 노드 2개: 2초마다 영광 1 | duelist.md (ExileCon 방송·Reddit) | 사전 체험·비공식 | 추정 |
| F08 | Honourbound: 레어·유니크가 존재감 범위에 있으면 2초마다 용맹 4, 영광 10 소모당 용맹 4, 최대치에서 Honourbound, 타격 1회당 용맹 5 소모해 파동 발동. 최대 용맹·파동 피해는 문구에 없음 | duelist.md | 1.0 공식 | 확인됨 / 수치 확인 불가 |
| F09 | Bannerlord 5종, Ezomyte Standard: 깃발 오라가 장착 저주 적용, 저주 효과 20% 감소 | duelist.md | 1.0 공식 | 확인됨 |
| F10 | 영광은 스킬별로 따로 쌓이고, 몬스터당 0.5초에 1회. 위력: 레어 ×5, 유니크 20. 현재 무기 세트에서 켜져 있어야 쌓임 | poe2wiki Glory | 위키(0.5.5 기반) | 추정(1.0 검증 필요) |
| F11 | 원소 지대 이득을 받는 모든 Wind 스킬은 세 원소를 동시에 받을 수 있음 | PN Skill Changes | 1.0 PN | 확인됨 |
| F12 | Herald of Ash: 오버킬이 최대 생명력의 20% 이상이면 점화 폭발(1.0 버그 수정). Herald of Thunder: 감전된 적 처치 후 볼트. Herald of Ice: 산산조각 시 폭발 70–286% | vaal.tools 스킬 페이지 | 0.5.5 + 1.0 PN | 확인됨 |
| F13 | Attrition: 레어·유니크 상대 2초마다 1% 증가, 최대 40–59%, 컬링 | vaal.tools | 0.5.5(1.0 변경 없음) | 확인됨 |
| F14 | 저주: Enfeeble 20–29% 피해 감소, Elemental Weakness -40~59%, 지속 8–9초(1.0) | vaal.tools + PN | 0.5.5 + 1.0 PN | 확인됨 |
| F15 | 보조 젬: Momentum 40%, Burgeon II 초당 20%(최대 40%), Close Combat II 30%, Heavy Swing 35%/공속 -10%, Life Leech III 16%, Persistent Ground II(1.0 티어 5), Encroaching Ground(1.0: 초당 반경 10%, 최대 50%), Lightning/Cold Exposure, 노출 -30%(1.0), Cold Exposure는 빙결 시 부여(1.0) | vaal.tools supportStats + PN | 0.5.5 + 1.0 PN | 확인됨 |
| F16 | Perforate: 3연속 찌르기, 마무리 드릴 0.15초마다 적중·출혈·출혈 크기 400% 증가, 준비 태세에서 즉시 마무리, Blood Stance면 Blood Nova, 양손 무기 범위 100% 증가 | vaal.tools (Official release page) | 1.0 2차 | 확인됨 |
| F17 | Haemorrhage: 출혈 대상 파열 200%/400%, 출혈 대상 적중 시 폭발 250% | vaal.tools | 1.0 2차 | 확인됨 |
| F18 | Rending Dash: 재사용 대기 4.9초, Blood Loss 소모 → 소모량의 70% 생명력 손실, Wind Blade 즉시 발동 50% 증가 | vaal.tools (Gamescom) | 1.0 2차(사전 체험) | 확인됨 |
| F19 | 출혈: 적중 전 물리 피해의 30%/초, 몬스터 8초(1.0). 가장 강한 1개만 피해. 악화 시 +100% | PN + poe2wiki Bleeding | 1.0 PN + 위키 | 확인됨 / 1개 규칙·악화는 위키라 추정 |
| F20 | 트리에서 출혈·중독·치명타·꿰뚫기·실명 출처 제거, Bleed·Poison 보조 젬 삭제 | PN | 1.0 PN | 확인됨 |
| F21 | Blood of the Arena: 물리 적중 피해 20% → Blood Loss, 막타 32%, 소모 18% 흡수 | duelist.md | 1.0 공식 | 확인됨 / 예약 확인 불가 |
| F22 | Vaal Artefacts: 출혈 악화 10%, 무기 속성 요구 30% 감소, 화염 피해로도 흡수 | duelist.md | 1.0 공식 | 확인됨 |
| F23 | Forge of the Molten One + Heat Mirage(Redblade 소모 시 타격 메아리), 0.6초마다 Redblade, 3m, 10초, 재사용 대기 6초, 던진 무기 회수 전 공격 불가 | duelist.md | 1.0 공식 | 확인됨 |
| F24 | Manifold Master: 세트 3개, 세트마다 숙련 1개, 숙련 7종. 숙련의 무기 종류 제한은 문구에 없음 | duelist.md | 1.0 공식 | 확인됨 / 제한 확인 불가 |
| F25 | Herald of Blood 1.0: 시체 파괴 없음, 출혈 크기 10–29%, 버프 물리 피해 20%, 출혈 악화 확률 삭제 | PN, vaal.tools | 1.0 PN | 확인됨 |
| F26 | 무기 세트: 스킬별 지정 시 자동 교체, Manifold Master로 세트 3개 | poe2wiki Weapon set | 위키 | 확인됨(위키) / 1.0 검증 필요 |
| F27 | Deep Cuts II(출혈 크기 100% 증가/적중 피해 30% 감소), Heft(최대 물리 30% 증가), Brutality II(1.0: 물리 30% 추가, 원소 50% 감소) | supportStats + PN | 0.5.5 + 1.0 PN | 확인됨 |
| F28 | Blade Plunge(양손검 단독, 균열 3개, 매장된 칼날, 채널링 후 폭발), Rain of Steel(영광 40, 18발), Seething Metal(문구 잘림), Chieftain Sword "Buried Blades are Ancestrally Boosted" | vaal.tools | 1.0 2차(사전 체험) | 확인됨 / Buried Blade 피해 확인 불가 |
| F29 | Whirling Blades(20발, 매복 시 Darkness당 +1, 쌍수 35% 증가, 꿰뚫기 250% 증가), Blade Vortex(추출 → 궤도 칼날, 꿰뚫기 1개당 100% 증가, 최대 50), Shroud(돌진·은신·분신·유니크 8m 실명, 은신 밖 처치 시 초기화), Ethereal Knives(I) | vaal.tools dagger-trap-skills | 1.0 예비·태국 | 확인됨(예비) |
| F30 | 은신: 피격·질주·대부분의 스킬 사용 시 해제. 덫·표식은 은신 유지. 은신 중 덫은 발동하지 않고 해제 시 순서대로 발동. 은신 진입 시 덫 스킬 재사용 +1. 은신 중 재사용 대기 정지. 보스 탐지는 화면 전체 | poe2wiki Stealth·Trap | 위키(1.0 신규 문서) | 추정 |
| F31 | 꿰뚫기 1.0: 최대 20스택, 중독 대상에서 추출하면 폭발, 꿰뚫기를 거는 적중은 추출 불가, 몬스터에는 무기한 유지 | PN + poe2wiki Impale | 1.0 PN + 위키 | 확인됨 / 무기한 유지는 추정 |
| F32 | 어쌔신 노드 전 문구(Killstreak, Reaper's Touch 15%, Lethal Venom, Dark Fortune 3/초, Darkness 2%·최대 30, Elusive Shade 등) | shadow.md | 1.0 공식 | 확인됨 |
| F33 | 인필트레이터 노드 전 문구(Expert Planning, Izaro's Prototype, Dart Traps, Stolen Sight 등) | shadow.md | 1.0 공식 | 확인됨 |
| F34 | Freezing Trap(217%, 빙결 축적 250% 증가, 작은 폭발 8개, 추가 꿰뚫기 추출 1, 추출 시 Ice Fragment, 재사용 대기 6초·2회), Concussive Trap(290%, 기절 500% 증가, 빙결 대상 Icy Blast 1363%, 6초·3회) | vaal.tools | 1.0 예비·태국 | 확인됨(예비) |
| F35 | 덫 무기: 양손, 민첩·지능, Shrapnel Trap 부여. Clockwork Trap 덫 재사용 +1회, Incense Trap 재사용 대기 회복 20–30% | vaal.tools items (1.0 preview / 0.5.5 datamine) | 1.0 미리보기 + 0.5.5 | 확인됨(미리보기) |
| F36 | 위험지대 1.0: 무장 중에만 발동, 무장 중에만 지속 감소, 만료 발동형도 무장 시간 무시 안 함 | PN Player Changes | 1.0 PN | 확인됨 |
| F37 | Izaro's Prototype: 위험지대 정지, 2초마다 파동으로 폭발 + 재장전, 재사용 대기 회복 배율이 주기에 적용, 토템 10초·한도 1·반경 4m | shadow.md | 1.0 공식 | 확인됨 / 반복 동작 검증 필요 |
| F38 | Rearm I 25%, Rearm II 35%(초과 확률) | PN | 1.0 PN | 확인됨 |
| F39 | 빙결·고정은 여러 번 소모 가능: 일반·마법 1회, 레어 2회, 유니크 3회 | PN | 1.0 PN | 확인됨 |
| F40 | Scrap Collector: 정신력 30, 덫·수류탄 폭발 시 고철(58%), 4개 = Ordnance(재사용 대기 우회, 최대 3) | vaal.tools (Act 5 Podcast 등) | 사전 체험 | 추정 |
| F41 | Ghost Dance, Cloak of Darkness(60, Darkness당 보호막 10), Grim Bargain(60, 문구 잘림), Herald of Plague(1.0 확산 방식 변경) | vaal.tools | 0.5.5 / 사전 체험 | 확인됨 / Grim Bargain 확인 불가 |
| F42 | Viper Strike(중독 100% 증가, 매복 시 근접 3회 강화), Pestilent Volley(중독 대상에 가스 구름, 기폭 시 548% 화염 폭발) | vaal.tools | 1.0 예비·태국 | 확인됨(예비) |
| F43 | 중독: 기본 4초(1.0), 기본 한도 1, Necrotic은 한도와 별개, 가스 구름은 Necrotic 1개 | PN + poe2wiki Poison | 1.0 PN + 위키 | 확인됨 / 한도 1은 위키라 추정 |
| F44 | Critical Weakness: 스택당 최종 치명타 확률 +1%, 8초, 최대 10스택. 트리 치명타 확률 대부분 제거 | PN | 1.0 PN | 확인됨 |
| F45 | 양손 무기는 한손의 약 1.3배 피해 | PN Item Changes | 1.0 PN | 확인됨 |
| F46 | 젬 레벨별 캐릭터 레벨 요구(1→1, 3→6, 5→14, 7→22, 9→31, 11→41, 13→52) | vaal.tools herald_of_ice 레벨 표 | 0.5.5 | 확인됨(0.5.5) / 1.0 티어 대응은 추정 |
| F47 | 1.0 신규 보조 젬(Impaling Blade I–III, Multitrap, Elemental Penetration, Sharpened Blades, Gouge, Open Wound, Excision, Planned Fuse, Beguiling/Volatile/Resilient Shades 등): 이름만 공개 | PN, vaal.tools·poe2wiki 문서 없음 | 1.0 PN | 확인 불가(효과) |
| F48 | 미공개 스킬 9종(Cobra Lash, Jagged Edge, Viper's Bite, Weaver's Trap, Eviscerate, Gladiator's Prowess, Sandblast, Shock and Awe, Skewer): 이름만 공개 | PN, vaal.tools 404 | 1.0 PN | 확인 불가(효과) |
| F49 | 재사용 대기 규칙: 효과가 시작될 때 재사용 대기 시작, 토템은 플레이어 재사용 대기와 비용을 씀 | PN Skill Changes | 1.0 PN | 확인됨 |
| F50 | 무기 룬: Body Rune 무기 생명력 흡수 5–8%, Mind Rune 무기 마나 흡수 5–8% | PN Item Changes | 1.0 PN | 확인됨 |
| F51 | Banner 1.0: 영광 100, 깃발별 한도 1, 10초, 반경 4.5–6.1m, 유니크 상대 영광 50% 감소 | PN, vaal.tools | 1.0 PN | 확인됨 |
| F52 | 1.0 무기 미리보기: Flourished Longsword(양손) Parry 부여, Saw Blade 준비 태세 범위, Montante 범위 16%, Phantom Kris 분신 한도 +1, Cinquedea 추가 추출, Moon Dagger 매복 Lunaris 강화 | vaal.tools items | 1.0 미리보기 | 확인됨(미리보기) |
| F53 | Summon Squire 문구 전체 | duelist.md | 1.0 공식 | 확인됨 |
| F54 | 준비 태세: 채널링으로 유지, 대부분의 스킬 사용 시 종료, 함성·표식은 유지한 채 사용 가능. Blood Stance는 출혈을 건 뒤 누르고 있으면 진입 | vaal.tools Bloodied Blade·Perforate 툴팁 | 1.0 2차 | 확인됨 |
| F55 | 듀얼리스트 신규 키스톤 Emergency Aid, Trarthan Ingenuity, Dance with Death 재작업. 쉐도우 키스톤 Embrace the Night(정신력 없음, Nightguard) | PN | 1.0 PN | 확인됨(문구) |

### 미확인 전제 묶음 (질문 목록)
| 질문 | 영향 후보 | 상태 |
|---|---|---|
| Q1 Cyclone이 원소 지대를 나온 뒤에도 원소를 유지하는가 | D-1 | 검증 필요 |
| Q2 Honourbound 최대 용맹과 Waves of Justice 피해 | D-1 | 확인 불가 |
| Q3 Chariot 깃발 설치가 Standard(Ezomyte)를 발동하는가, Standard 정신력 예약량 | D-1 | 검증 필요 |
| Q4 Manifold Master 숙련이 무기 종류에 묶이는가 | D-2 | 확인 불가 |
| Q5 Lessons 던지기를 2세트에 지정해 2세트 무기를 던지고 1세트로 공격할 수 있는가 | D-2 | 검증 필요 |
| Q6 Blood of the Arena 정신력 예약 | D-2 | 확인 불가 |
| Q7 Izaro 파동이 같은 덫을 지속 시간 동안 반복해서 터뜨리는가 | S-2 | 검증 필요(핵심) |
| Q8 Concussive Icy Blast의 빙결 소모 방식과 같은 파동 안 순서 | S-2 | 검증 필요 |
| Q9 Target 노드가 Grand Heist 선택과 독립인가 | S-2 | 확인 불가 |
| Q10 Blade Vortex 칼날 피해 계수, 1.0 꿰뚫기 기본 저장량 | S-1 | 확인 불가 |
| Q11 1.0 신규 보조 젬 효과(Multitrap, Impaling Blade 등) | 전체 | 확인 불가 |
| Q12 보조 젬 캐릭터당 1회 규칙과 최대 5칸 유지 여부 | 전체 | 추정 |
| Q13 전직 노드 배치와 경로 비용, 전직 시험 시점(1.0에서 막간 삭제) | 전체 | 확인 불가 |
| Q14 쉐도우 스킬 예비본(태국 캡처) 문구가 출시판과 같은가 | S-1·S-2·S-3 | 검증 필요 |
