# 석궁 「고정 사슬 공성 폭포」 용병 빌드 1차안 (2026-12-16)

> **폐기(2026-12-16, 대곤님 판단):** "보스 상대로 공성 폭포는 안 된다, 고정은 시간이 너무 짧다"(F312). 모델의 두 전제가 틀렸다: ① 고정 비율 U 0.25~0.7 → 실제는 짧다, ② 지연 착탄(0.5초 낙하 + 폭발 지연)이 움직이는 보스에 다 맞는다고 가정. 둘을 고치면(U 0.08~0.15, 공성 폭포 풀린 보스 명중 40%) 1위는 신속한 사격 데드아이(피나클 24~54)로 바뀐다. 아래는 기록으로만 남긴다.

작성: Claude. 순서: ① 패치노트 석궁 항목을 PoB 데이터와 전부 대조 → ② 석궁 스킬 전체·전직 6개를 같은 모델로 비교 → ③ 1위로 설계 → ④ 운용 검수(8절).
단위 W = 무기 기본 명중 피해의 배수(20레벨). W/초는 모델 추정이지 실제 DPS가 아니다. 계산: crossbow-1.0/v3/model.py, 출력: v3/model-output.txt

## 0. 결론
- **주력:** 공성 폭포(Siege Cascade). 고정(Immobilised)된 적에게 100% 증폭, 품질 20%면 40% 더(툴팁 기재). 한 발에 착탄 1.45배 + 폭발 5.43배, 물리.
- **엔진:** 보스를 빙결·속박·감전사 세 가지로 번갈아 고정한다. 세 고정은 내성 상승(+500%)이 따로 돌아서(PoB 상수) 엇갈려 걸면 고정 시간이 길어진다.
- **전직:** 위치헌터(보스 딜 우선, 기본안) / 택티션(안전 우선, 갈래). 대곤님이 고른다.
- **모델 수치(보조 포함):** 위치헌터 40~61, 택티션 35~53 W/초. 비교 대상 중 최고(신속한 사격 데드아이 23~54, 플라스마 데드아이 17~59).
- **강점:** 큰 물리 한 방이라 피나클 원소 저항(50%)을 받지 않고, 방어구 감소도 3~6%에 그친다. 고정 중에는 보스가 거의 공격하지 못한다(택티션은 속박 중 행동 불가).
- **약점:** 공성 폭포가 젬 티어 13(약 Lv52)이라 그 전에는 다른 물리 석궁 스킬로 성장한다. 대곤님이 0.x에서 "답답하다"고 하신 스킬이다(F095, 8절).

## 1. 대조 결과 (패치노트 ↔ PoB 데이터)
| 항목 | 패치노트 | PoB(게임 데이터) | 판정 |
|---|---|---|---|
| Artillery Ballista 볼트 | 29~52%(7~20) | 0.29~0.52 | 일치 |
| 가스 유탄 폭발/구름 | 261~735 / 232~779 | 2.61~7.35 / 2.32~7.79 | 일치 |
| Incendiary Shot | 13~40% | 0.13~0.40 | 일치 |
| Siege Ballista 포격/폭발 | 54~87 / 108~174 | 0.54~0.87 / 1.08~1.74 | 일치 |
| **태풍 파열 폭발** | **267~632** | **1.64~3.47** | **불일치.** poe2db 레벨표도 347%(20레벨). 게임 데이터 쪽 사용, 패치노트 값은 상향 여지로 기록 |
| 석궁 기본 무기 공속·재장전·치명 | 23종 31개 값 | 31개 일치, 3개 불일치(Gemini 재장전, Runeforged Bombard 공속·재장전) | 계산엔 1.55 사용 |
| 유탄 재사용 규칙 | 발사 한 발마다 재사용 1회 | 데이터에 같은 표시 | 일치(F305) |
| 토템이 내 스킬 사용 | 내 스킬의 재사용을 씀, 비용도 내가 냄 | - | 규칙 확인(원문) |
- 공성 폭포는 1.0 패치노트에 변경이 없다. poe2db 툴팁: 착탄 145%·폭발 543%, 폭발 반경 0.8m, 4m 안 모든 적에게 볼트, 품질당 고정된 적 추가 증폭(최대 40%). PoB와 일치.
- 공성 폭포는 "투사체 수 증가 미적용" 유형이다. 데드아이 투사체 +1, 다중 사격 보조가 효과 없다.

## 2. 비교 (모델, 보조 포함 W/초)
| 엔진 | 위치헌터 | 택티션 | 데드아이 | 젬링 | 마스터 앳 암즈 | 아마존 |
|---|---|---|---|---|---|---|
| 공성 폭포(고정 사슬) | **40~61** | 35~53 | 34~50 | 36~55 | 33~51 | 30~65 |
| 신속한 사격 | 28~38 | 20~26 | 23~51 | 28~38 | 21~28 | 22~41 |
| 파편 탄환+빙결 소모 | 25~45 | 20~35 | 22~40 | 23~40 | 24~43 | 19~48 |
| 플라스마 | - | - | 17~47 | - | - | - |
(피나클 기준. 맵 보스 수치는 model-output.txt)
- 가정: 고정 시간 비율 U — 택티션 0.45~0.7, 마스터 앳 암즈 0.35~0.55, 나머지 0.25~0.4. 고정 유지 행동 10~15%.
- 피나클 방어: 원소 저항 50(노출 −30 확보 시 20), 방어구 5081 → 큰 물리 한 방 3~6% 감소, 작은 연사 물리 20~30% 감소.
- 플라스마는 2초 넘게 서서 충전해야 해서 풀린 보스 앞에서 쓰는 비율을 15%로 뒀다(F291).

## 3. 설계를 정한 사실
| 사실 | 값 | 출처·상태 |
|---|---|---|
| 공성 폭포 | 착탄 1.45 + 폭발 5.43, 공격 속도 −25%, 탄창 1발·재장전 30% 느림, 고정된 적 100% 증폭 + 품질 최대 40%, 티어 13, 힘·민첩 86 | S50·poe2db 확인됨(기재) |
| 고정 세 종류 | 빙결 4초/내성 +500% 14초, 속박 3초/13초, 감전사 5초/15초 | S50 Misc.lua 확인됨(기재). 보스 적용·독립성 검증 필요 |
| 빙결·속박 여러 번 소모 | 유니크 3회 | 패치노트 확인됨 |
| 위치헌터 | No Mercy(집중력 잃은 만큼 최대 40%), Witchbane(집중력 = 생명력 30%, 피해만큼 깎임), Culling 5%, Decimating Strike | S50 확인됨(기재) |
| 택티션 | Right Where We Want Them(투사체 피해가 속박 누적·속박된 적 행동 불가), Suppressing Fire(고정 누적 40% 증폭), Cannons, Ready!(토템 +1) | S50 확인됨(기재) |
| Artillery Ballista | 볼트 4발×0.52, 속박 누적 600% 증폭, 12초, 티어 7 | S50 확인됨(기재) |
| 영구 결빙 탄 | 10발×0.49, 빙결 누적 504% 증폭, 티어 1 | S50 확인됨(기재) |
| Voltaic Grenade | 3.27배, 감전사 누적 340% 증폭, 폭발 후 6초간 모든 번개 명중이 감전사 누적에 기여, 티어 7 | S50 확인됨(기재) |
| 보조 | Pinned(속박 시간 50%), Sitting Duck(속박 중 물리 피해 20% 증가), Breaking Pin(속박된 적 방어구 파괴), Exploit Weakness(방어구 파괴된 적 40%), Pure Brutality(물리 30%), Brutality II(30% 물리 추가) | S50 확인됨(기재) |
| 방어구 공식 | 감소 = A/(A + 10×피해), 피나클 82레벨 방어구 5081 | S50 확인됨(데이터) |
| 사용자 경험 | 0.x 공성 폭포는 답답했다(공속·투사체 속도, 사격 중 감속, 움직이는 보스) | F095 제공됨 |

## 4. 콘셉트
- **보스 루프:** ① 영구 결빙으로 빙결 → 공성 폭포 연사. ② 빙결이 풀리면 토템(Artillery Ballista)·속박으로 다시 고정 → 공성 폭포. ③ 감전사(Voltaic Grenade + 번개 명중)로 세 번째 고정 → 공성 폭포. ④ 처음 고정 내성이 풀리면 반복. 고정이 모두 풀린 틈에도 공성 폭포는 이동 중 쓸 수 있다(증폭 없이 절반 피해).
- **맵핑:** 공성 폭포가 4m 안 모든 적에게 볼트를 떨어뜨린다. 무리 처리 범위가 넓다.
- **방어:** 고정 중 보스 행동이 막힌다. 위치헌터 갈래는 생명력·회피 노드, 택티션 갈래는 속박 행동 불가가 핵심 방어.

## 5. 레벨업 단계별 정리
젬 티어와 레벨 대응은 추정(티어 1=Lv1, 3≈Lv6, 5≈Lv14, 7≈Lv22, 9≈Lv31, 11≈Lv41, 13≈Lv52).

### 1단계 — Lv1~13: 물리 석궁 기초
- 스킬: 철갑 탄환(Armour Piercing Rounds, 연사·방어구 파괴) 주력, 영구 결빙 탄(빙결), 폭발 유탄(무리)
- 보조(얻는 순서): Brutality I → Concentrated Area → Heavy Projectiles I
- 트리: Specialised Shots(Lv9) → Heavy Ammunition(Lv12)
- 평가: 보통. 영구 결빙으로 얼리고 철갑으로 쏘는 무난한 시작.

### 2단계 — Lv14~30: 속박 토템·고속 탄환
- 스킬 추가: 고속 탄환(High Velocity Rounds, 방어구 파괴 소모 큰 한 방, 티어 3), Artillery Ballista(Lv22, 속박 토템)
- 보조: Brutality II → Exploit Weakness(고속 탄환 X, 다른 물리 스킬에) → Pinned(토템)
- 트리: Careful Aim → Prolonged Assault → **Lockdown(Lv25, 고정된 적 60%)**
- 전직 1차(위치헌터): Damage vs Low Life → **Pitiless Killer(Culling 5%)**

### 3단계 — Lv30~52: 고정 사슬 완성
- 스킬 추가: Voltaic Grenade(Lv22~31, 감전사), 파편 청소부(정신력 30, 고정 소모 시 재장전) 또는 전령 스킬
- 보조: Deep Freeze·Freeze(영구 결빙), Breaking Pin(토템), Sitting Duck
- 트리: Blur → Catlike Agility → Giantslayer(Lv36) → Crushing Verdict(Lv52)
- 전직 2차: Cooldown → **Witchbane**

### 4단계 — Lv52~65: 공성 폭포 전환
- 스킬: **공성 폭포** 주력. 품질 20% 필수(고정된 적 증폭 +40%).
- 공성 폭포 보조: Pure Brutality(티어 5) → Brutality II → Concentrated Area → Exploit Weakness → Vorana's Siege(얻으면) 또는 Deliberation
- 트리: Swift Flight → Battle Fever
- 전직 3차: Cooldown → **No Mercy**

### 5단계 — Lv65~80: 맵
- 트리: Impact Force → Behemoth → Unbending → Ancestral Blockade → Heart Tissue
- 전직 4차: Damage vs Low Life → **Judge, Jury, and Executioner(Decimating Strike)**. 방어가 급하면 Obsessive Rituals(Sorcery Ward)
- 장비: 물리 피해 높은 석궁(공속보다 피해), 지능 보충(보조 젬 요구치, 10절)

### 6단계 — Lv80~90: 피나클
- 남은 트리 소형 노드. 공성 폭포 젬 레벨(+1 장비) 우선.

## 6. 패시브 트리 (113점, Lv90, 위치헌터)
정수계획으로 뽑았다(생존 하한 36, 필수: Lockdown·Heavy Ammunition·Specialised Shots). vaal.tools에서 기본 링크를 열어 113/125·전직 8/8·힘 156·민첩 151을 확인했다. 단계 저장 링크는 복호화로만 확인했다.
| 점 | 레벨(추정) | 도착 노드 | 지나는 길 |
|---|---|---|---|
| 1~9 | 2~9 | Specialised Shots | Projectile Damage → Attribute×6 → Bolt Speed |
| 10~15 | 10~12 | Heavy Ammunition | Attribute×3 → Projectile Damage → Stun Buildup |
| 16~18 | 13~15 | Careful Aim | Projectile Damage×2 |
| 19~23 | 16~20 | Prolonged Assault | Attribute×2 → Attack Damage and Skill Duration×2 |
| 24~30 | 21~25 | Lockdown | Attribute×2 → Pin Duration → Pin Buildup → Pin their Motivation → Pin Duration |
| 31~32 | 26~27 | Blur | Attribute |
| 33~34 | 28~28 | Catlike Agility | Evasion and Reduced Movement Penalty |
| 35~45 | 28~36 | Giantslayer | Attribute×7 → Attack Damage×2 → Attack Speed |
| 46~67 | 37~52 | Crushing Verdict | Armour and Evasion → Attribute×17 → Attack Damage×3 |
| 68~71 | 53~55 | Swift Flight | Projectile Speed and Physical Damage×3 |
| 72~83 | 55~60 | Battle Fever | Attribute×4 → Attack Area → Area Damage → Attribute×2 → Physical Damage×3 |
| 84~85 | 61~62 | Impact Force | Area Damage |
| 86~88 | 63~65 | Behemoth | Attack Area Damage and Area → Area Damage |
| 89~91 | 66~68 | Unbending | Stun Threshold and Strength×2 |
| 92~95 | 69~72 | Ancestral Blockade | Totem Life×3 |
| 96~105 | 73~82 | Heart Tissue | Attribute×7 → Life Recoup and Recoup Speed → Life Recoup |
| 106 | 83 | Remorseless | - |
| 107 | 84 | Attack Damage | - |
| 108 | 85 | Physical Damage | - |
| 109 | 86 | Physical Damage | - |
| 110 | 87 | Projectile Damage | - |
| 111 | 88 | Life Recoup and Recoup Speed | - |
| 112 | 89 | Evasion and Reduced Movement Penalty | - |
| 113 | 90 | Evasion and Reduced Movement Penalty | - |
- 링크: passive-tree-1.0/vaal-link-siege-lv90.txt · PoB: passive-tree-1.0/siege_witchhunter_lv90.pobcode
- **택티션 갈래 전직 순서:** Pin Buildup → Suppressing Fire → Pin Buildup → Right Where We Want Them → Totem Damage → Cannons, Ready! → Spirit → A Solid Plan. 패시브 트리는 같다.

## 7. 단계별 평가
| 단계 | 평가 | 근거 |
|---|---|---|
| 스타터(1~52) | 보통 | 주력이 티어 13이라 그 전엔 일반 물리 석궁. 영구 결빙·철갑·토템으로 무난 |
| 성장(52~68) | 좋음 | 공성 폭포 + 고정 사슬 완성. 맵핑 범위 넓음 |
| 피나클 | 좋음(조건부) | 물리 큰 한 방이라 저항 무시. 보스 고정 비율 U가 핵심(9절) |
| T15 맵 | 보통~좋음 | 범위는 넓지만 공격 속도 −25%, 사격 중 이동 −70% |

## 8. 운용 검수 (설계 뒤)
- 서서 2초 넘게 버티는 스킬이 없다. 공성 폭포는 0.86초에 한 발, 이동 중 사용 가능.
- 보스가 풀려 있어도 피해가 끊기지 않는다(증폭 없이 절반). F296 기준 통과.
- **F095(대곤님 0.x 경험)와 대조:** "움직이는 보스에 피해를 넣기 어렵다"는 고정 사슬이 겨냥하는 부분이다. "공속·투사체 속도가 느리다, 사격 중 감속"은 그대로 남는다(공성 폭포 1.0 변경 없음). 판정: 부분 통과. 이 감각이 여전히 싫으시면 이 빌드는 맞지 않다.
- 버튼: 공성 폭포, 영구 결빙, 토템, Voltaic Grenade, 비상 재장전 등 5~6개.

## 9. 결론을 바꿀 미확인 전제
| Q | 질문 | 틀리면 |
|---|---|---|
| CQ111 | 보스가 빙결·속박·감전사를 각각 따로(내성 독립) 받는가, 실제 고정 비율 U | U가 0.2 이하면 공성 폭포 우위가 사라진다 |
| CQ112 | 공성 폭포 볼트의 착탄·폭발이 보스에 둘 다 맞는가(폭발 반경 0.8m) | 착탄만 맞으면 −80% |
| CQ113 | 속박이 보스에 걸리는가, 택티션 "행동 불가"가 보스에도 적용되는가 | 택티션 갈래 가치 하락 |
| CQ114 | No Mercy가 보스에서 평균 몇 %인가 | 위치헌터 배율 1.3 → 1.15 |
| CQ115 | 보조 젬을 캐릭터당 한 개씩만 쓸 수 있는가(추정) | 보조 배분 재조정 |
| CQ116 | 보조 젬 지능 요구치 충족 방법(트리 지능 7) | 지능 장비 필요 |
| CQ117 | 태풍 파열 폭발 실제 값(347 vs 632) | 632면 태풍 파열 계열 재평가 |

## 10. 출시 후 테스트 항목
1. Lv22 토템: 보스에게 속박 아이콘이 뜨는가, 몇 초인가(CQ113)
2. Lv30: 빙결 → 풀림 → 속박 → 감전사 순서로 보스가 다시 멈추는가, 멈춤 사이 간격(CQ111)
3. Lv52 공성 폭포: 고정된 보스에 숫자가 두 개(착탄·폭발) 뜨는가(CQ112)
4. 보조 젬 장착 화면: 지능 요구치, 같은 보조 두 번 장착 가능 여부(CQ115·116)

## 11. 발전 과정 요약
1. 「빙결 접근 플라스마」 폐기(F296), 「유탄·박격포」 수치 무효(F305).
2. 대곤님 지적: 패치노트 대조 없이 계산했고, 무효가 된 틀(유탄) 안에서만 다시 보려 했다.
3. 이번 순서: 패치노트 석궁·보조·전직·기본 무기 대조(태풍 파열 불일치 발견) → 스킬 전체 DPUS 재계산 → 방어(저항·방어구)·고정 비율·운용 가능 비율 반영 모델.
4. 새로 반영한 것: 피나클 방어(물리 큰 한 방 유리), 세 고정의 독립 내성, 공성 폭포 품질 효과, 투사체 수 미적용, 토템 재사용 규칙.

## 12. 출처 구분
- 내가 엮은 부분: 세 고정을 엇갈려 거는 사슬 + 공성 폭포, 전직 비교, 트리, 단계 구성.
- 자료에서 온 부분: 스킬·보조·전직 수치(S50, poe2db), 패치노트 규칙.
- 외부와 겹치는 부분: 공성 폭포 + 고정 조합은 0.4 패치(고정 증폭 추가) 이후 알려진 계열일 가능성(전언 수준, 대조 안 함). 외부 가이드는 보지 않았다.
