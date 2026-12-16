# 석궁 「유탄·박격포」 용병/택티션 빌드 1차안 (2026-12-16)

> **수치 무효(2026-12-16, 대곤님 지적으로 패치노트 확인):** 1.0 패치노트 석궁 항목 — "유탄은 석궁에서 발사되는 유탄 한 발마다 재사용 1회를 소모하고, 추가 유탄은 연속 발사된다"(F305). 따라서 **Cluster Bombs의 투사체 +1은 재사용당 피해를 두 배로 만들지 않는다.** 아래 0·2절의 수치는 이 전제(×2)에 서 있어 틀렸다.
> - 정정 수치(보조 포함, W/초): 택티션 78~128, 위치헌터 73~115, 젬링 65~103, 인필트레이터 63~99, 데드아이 50~79. 이전 엔진(플라스마 젬링 71~169, 신속한 사격 데드아이 59~80)과 같은 급이고 압도적이지 않다.
> - 원인: PoB 데이터만 읽고 패치노트 석궁 항목을 대조하지 않았다. 데이터에도 crossbow_barrage_uses_manual_cooldown_each_time 표시가 있었는데 해석하지 않았다.
> - 패치노트가 가리키는 방향: "재사용 투자 수단과 유탄 재사용을 회복하는 예약 스킬"(= 파편 청소부). 이 축으로 다시 계산해야 한다. 이 문서는 재계산 전까지 보류.

작성: Claude. 「빙결 접근 플라스마」 폐기(F296) 뒤 재설계.
설계 순서: ① 석궁·유탄·토템 스킬 전체와 전직·트리·보조를 놓고 피해가 가장 크게 엮이는 구조를 고름 → ② 다 만든 뒤 운용 검수(7절).
단위 W = 무기 기본 명중 피해의 배수(20레벨). W/초는 모델 추정이지 실제 DPS가 아니다. 자료: PoB-PoE2 개발판 ea2dafd(S50).

## 0. 결론
- **엔진:** 유탄 여러 종을 각자의 재사용 대기시간으로 돌리고, 박격포 토템이 같은 유탄을 따로 던진다.
- **핵심 증폭 넷:** Cluster Bombs(유탄 투사체 +1 = 한 번에 두 발) · 열 소모(피해의 50%를 화염으로 추가) · Repeating Explosives(15% 재폭발) · 택티션 Cannons, Ready!(토템 +1, 토템 속도 30%).
- **모델 수치(보조 포함):** 택티션 156~256, 데드아이 151~238, 위치헌터 146~230, 젬링 130~206, 인필트레이터 126~198 W/초. 같은 단위의 이전 최고는 플라스마 젬링 71~169, 신속한 사격 데드아이 59~80(fullscope/final_top.txt).
- **스타터 성격:** 폭발 유탄이 젬 티어 1이고 Cluster Bombs가 트리 12점(약 Lv11)에 닿는다.
- 수치가 큰 만큼 미확인 전제도 많다(6절). 특히 "두 발이 다 맞는가"와 "토템이 유탄을 어떻게 쓰는가".

## 1. 설계를 정한 사실
| 사실 | 값 | 출처·상태 |
|---|---|---|
| 폭발 유탄 | 8.78배, 3회 충전·재사용 5초, 신관 3초, 화염 80%, 기폭기(Detonator) 유형, 티어 1 | S50 확인됨(기재) |
| 집속 유탄(Cluster) | 본체 4.9배 + 소형 18개×2.86배, 재사용 10초, 티어 13 | S50 확인됨(기재) |
| 가스 유탄 | 기폭 시 화염 폭발 7.35배, 6회 충전·재사용 3초, 티어 5 | S50 확인됨(기재) |
| 기름 유탄 | 4.08배, 원소 저항 −30 노출, 6초, 티어 9 | S50 확인됨(기재) |
| 열(Heat) | 신속한 사격이 열을 쌓고(최대 45), 폭발·집속 유탄은 열 5를 소모하면 피해의 50%를 화염으로 추가 | S50 확인됨(기재). 볼트당 열 생성량 검증 필요 |
| 박격포 토템(Mortar Cannon) | 끼운 유탄을 토템이 사용. 피해 50% 감소, 공격 속도 50% 감소, 재사용 회복 +200%, 12초, 한도 1, 티어 11 | S50 확인됨(기재) |
| Cluster Bombs(트리) | 유탄 스킬 투사체 +1, 신관 시간 50% 증가 | S50 확인됨(기재). 두 발 동시 명중 검증 필요(CQ103) |
| Repeating Explosives / Danger Close | 15% 재폭발 / 열 소모 스킬 15% 화염 추가 | S50 확인됨(기재) |
| 택티션 Cannons, Ready! | 토템 한도 +1, 토템 스킬 속도 30% 증폭, 토템은 내가 공격 투사체를 쏠 때만 스킬 사용 | S50 확인됨(기재). 유탄 투척이 조건을 채우는지 검증 필요(CQ108) |
| 택티션 Right Where We Want Them | 투사체 피해가 속박을 누적, 속박된 적은 행동 불가 | S50 확인됨(기재). 보스 적용 검증 필요 |
| 유탄 전용 보조 | Adhesive II(멈춘 0.5초마다 10%, 최대 40%), Planned Fuse(기폭 전용·40%), Long Fuse II(35%) | S50 확인됨(기재). 중첩 검증 필요(CQ106) |

## 2. 콘셉트
- **보스:** 유탄 4종을 재사용이 도는 대로 던진다. 토템 2기가 같은 유탄을 따로 던진다. 재사용 사이에는 신속한 사격을 잠깐 쏴서 열을 채운다.
- **맵핑:** 폭발 유탄·가스 유탄의 넓은 범위 + 신속한 사격. 집속 유탄은 무리에서 소형 유탄이 다 맞는다.
- **방어:** 택티션 속박(행동 불가), 토템이 피해 일부를 대신 받음(Ancestral Blockade 8%), 던지고 이동하는 운용. 트리 생존 노드는 최소치만 넣었다(약점).

### 피해 구성 (전직 없음 기준, 보조 전, W/초)
| 소형 유탄 명중 비율 | 폭발 | 집속 | 가스 | 기름 | 토템 1기 | 합 |
|---|---|---|---|---|---|---|
| 20% | 6.7 | 5.8 | 5.6 | 1.6 | 7.5 | 27.2 |
| 40% | 6.7 | 9.7 | 5.6 | 1.6 | 9.9 | 33.4 |
| 70% | 6.7 | 15.5 | 5.6 | 1.6 | 13.5 | 42.9 |
- Cluster Bombs와 열이 없으면 합 11.7이다. 이 둘이 엔진의 절반 이상이다.
- 기름 유탄 노출은 화염 피해를 맵 보스(저항 30%) ×1.43, 피나클(50%) ×1.6으로 올린다(위 표에 미포함).
- 계산: crossbow-1.0/grenade/engine.py

### 전직 비교 (보조 ×3.98·시작점 보정 포함)
| 전직 | W/초 | 얻는 것 | 행동 점유 |
|---|---|---|---|
| **택티션** | 156~256 | 토템 2기·토템 속도 30%, 속박 | 81% |
| 데드아이 | 151~238 | 유탄 한 번에 세 발 | 74% |
| 위치헌터 | 146~230 | 집중력 비례 최대 40%(×1.35 가정) | 74% |
| 젬링 | 130~206 | +2레벨, 품질 6% | 77% |
| 인필트레이터 | 126~198 | 재사용 +1회·30%, 기폭 20% | 89% |
- 택티션을 고른 이유: 수치가 가장 높고, 늘어나는 몫이 토템이라 손이 더 바빠지지 않으며, 용병 시작점이 유탄 노드와 가장 가깝다. 데드아이는 차이가 작아 대안으로 둔다.

## 3. 레벨업 단계별 정리
젬 티어와 레벨 대응은 추정이다(티어 1=Lv1, 3≈Lv6, 5≈Lv14, 7≈Lv22, 9≈Lv31, 11≈Lv41, 13≈Lv52).

### 1단계 — Lv1~13: 폭발 유탄 + Cluster Bombs
- 스킬: 폭발 유탄(주력), 파편 탄환 또는 Armour Piercing Rounds(유탄 대기 중 사격), 섬광 유탄(Lv6쯤, 기절)
- 보조: Fire Attunement(화염 25% 추가) → Elemental Armament I
- 트리: 시작 → **Cluster Bombs(12점, 약 Lv11)**. 여기서 유탄이 두 발이 된다.
- 무기: 물리 피해가 높은 석궁이면 된다.

### 2단계 — Lv14~22: 열 + 가스
- 스킬 추가: 신속한 사격(열 생성·잡몹), 가스 유탄(폭발 유탄이 기폭)
- 보조: Adhesive Grenades I(튀지 않고 멈춤) → II, Elemental Armament II
- 트리: Heavy Ammunition(약 Lv19) → Relentless

### 3단계 — Lv22~41: 전직 1차·기름
- 스킬 추가: Artillery Ballista(속박 토템), Explosive Shot(즉시 기폭용), 기름 유탄(Lv31쯤)
- 보조: Elemental Focus, Cooldown Recovery I
- 트리: Danger Close(Lv28) → Multitasking(Lv33) → Authority(Lv37)
- **전직 1차: Totem Damage → Cannons, Ready!** (토템 2기)

### 4단계 — Lv41~52: 박격포 토템
- 스킬 추가: **Mortar Cannon**에 폭발 유탄 사본을 끼운다. 토템 2기.
- 보조: Cooldown Recovery II, 토템에 Font of Anger(주변 아군 화염 15% 추가)
- 트리: Repeating Explosives(Lv44) → Blur → Unexpected Finesse
- **전직 2차: Pin Buildup → Suppressing Fire**

### 5단계 — Lv52~65: 집속 유탄
- 스킬 추가: **집속 유탄**(본인 + 박격포)
- 보조: Planned Fuse 또는 Long Fuse II(티어 5), Heft(집속 유탄 물리)
- 트리: Crushing Verdict(Lv55) → Ancestral Blockade → Impact Force → Behemoth
- **전직 3차: Pin Buildup → Right Where We Want Them** (속박된 적 행동 불가)

### 6단계 — Lv65~90: 맵·피나클
- 트리: Catlike Agility → Personal Touch → Heart Tissue → 남은 소형 노드
- **전직 4차: Spirit → A Solid Plan** (지속 버프 예약 50% 감소 → 재의 전령 등 추가)
- 장비: 무기 물리 피해, 재사용 회복, 유탄 스킬 레벨. 구체 장비는 유탄 2발 명중(CQ103) 확인 뒤 정한다.

## 4. 패시브 트리 (113점, Lv90)
정수계획으로 뽑았다(생존 하한 36, 필수: Cluster Bombs·Repeating Explosives·Danger Close). vaal.tools에서 기본 링크를 열어 택티션 113/125·전직 8/8·힘 161·민첩 156을 확인했다. 단계 저장이 붙은 링크는 복호화로만 확인했다.
| 점 | 레벨(추정) | 도착 노드 | 지나는 길 |
|---|---|---|---|
| 1~12 | 2~11 | Cluster Bombs | Armour and Evasion → Attribute×8 → Grenade Damage → Grenade Area |
| 13~22 | 12~19 | Heavy Ammunition | Attribute×7 → Projectile Damage → Stun Buildup |
| 23~27 | 20~22 | Relentless | Attribute×4 |
| 28~33 | 23~28 | Danger Close | Attribute×2 → Fire Damage×3 |
| 34~40 | 28~33 | Multitasking | Attribute×4 → Cooldown Recovery Rate×2 |
| 41~46 | 34~37 | Authority | Attribute×2 → Area Damage×2 → Attack Area |
| 47~53 | 38~44 | Repeating Explosives | Attack Area → Attribute×3 → Crossbow Damage → Grenade Damage |
| 54~55 | 44~44 | Blur | Attribute |
| 56~59 | 45~47 | Unexpected Finesse | Attack Damage and Accuracy×3 |
| 60~70 | 47~55 | Crushing Verdict | Attribute×7 → Attack Damage×3 |
| 71~74 | 55~55 | Ancestral Blockade | Totem Life → Damage Redirection to Totem → Totem Life |
| 75~82 | 55~59 | Impact Force | Attribute×4 → Attack Area → Area Damage×2 |
| 83~85 | 60~62 | Behemoth | Attack Area Damage and Area → Area Damage |
| 86~87 | 63~64 | Catlike Agility | Evasion and Reduced Movement Penalty |
| 88~101 | 65~78 | Personal Touch | Attribute×11 → Attack Damage×2 |
| 102~105 | 79~82 | Heart Tissue | Attribute → Life Recoup and Recoup Speed → Life Recoup |
| 106 | 83 | Cooldown Recovery Rate | - |
| 107 | 84 | Crossbow Damage | - |
| 108 | 85 | Attack Damage | - |
| 109 | 86 | Life Recoup and Recoup Speed | - |
| 110 | 87 | Totem Damage | - |
| 111 | 88 | Totem Elemental Resistance | - |
| 112 | 89 | Totem Elemental Resistance | - |
| 113 | 90 | Attribute | - |
- 링크: passive-tree-1.0/vaal-link-gren-lv90.txt · PoB 코드: passive-tree-1.0/gren_tactician_lv90.pobcode
- 속성 노드 55개는 힘·민첩 번갈아(석궁 젬이 둘 다 요구).

## 5. 보조 젬 최종
| 스킬 | 보조 5개 | 배율(어림) |
|---|---|---|
| 폭발 유탄 | Adhesive II · Fire Attunement · Elemental Armament II · Elemental Focus · Planned Fuse(안 되면 Long Fuse II) | ×3.8 |
| 집속 유탄 | Adhesive II · Fire Attunement · Heft · Long Fuse II · Elemental Armament II | ×3 안팎 |
| 가스 유탄 | Adhesive II · Fire Attunement · Elemental Armament II · Elemental Focus · Cooldown Recovery II | - |
| 기름 유탄 | Cooldown Recovery II · Magnified Area II | 노출용 |
| 박격포 토템 | Font of Anger · Escalating Totems + 끼운 유탄의 보조 | - |
| 신속한 사격 | 열 생성용. 남는 보조 | - |

## 6. 결론을 바꿀 미확인 전제
| Q | 질문 | 틀리면 |
|---|---|---|
| CQ103 | Cluster Bombs의 두 발이 보스 하나에 다 맞는가 | 한 발이면 유탄 몫이 절반. 엔진 재평가 |
| CQ104 | 박격포 토템이 끼운 유탄을 각자 재사용으로 쓰는가, 트리의 유탄 노드가 토템 유탄에도 적용되는가 | 토템 몫(전체의 30~45%) 축소 → 데드아이가 앞선다 |
| CQ105 | 신속한 사격이 볼트당 열을 얼마나 쌓는가 | 열 유지에 사격 시간이 많이 들면 행동 점유 초과 |
| CQ106 | Adhesive II와 Planned/Long Fuse가 함께 붙는가 | 보조 배율 ×3.8 → ×2.7 |
| CQ107 | 집속 유탄 소형 18개 중 보스에 맞는 비율 | 20%면 하단, 70%면 상단 |
| CQ108 | 택티션 토템 조건(공격 투사체 발사)을 유탄 투척이 채우는가 | 안 채우면 신속한 사격을 섞어야 토템이 움직인다 |
| CQ109 | 가스 유탄이 폭발 유탄 폭발로 기폭되는가 | 안 되면 Explosive Shot으로 기폭 |

## 7. 운용 검수 (설계 뒤 적용, F296 기준)
- 유탄·토템 설치는 모두 이동 중 사용 가능이고 한 번 던지면 끝나는 행동이다. 2초 넘게 서서 버티는 스킬이 없다.
- 보스가 풀려 있어도 피해가 끊기지 않는다(토템과 신관 폭발).
- **걸리는 점:** 행동 점유가 74~81%로 높고 열 채우기 사격은 여기에 더해진다. 버튼이 6개다. 신관 3초(Cluster Bombs로 4.5초) 동안 보스가 자리를 뜨면 빗나간다 → Planned Fuse + Explosive Shot 즉시 기폭, 또는 속박으로 보완.
- 판정: 서류상 통과. 손이 너무 바쁘면 가스·기름을 빼고 폭발·집속·토템만 남긴다(합의 약 75%).

## 8. 출시 후(게임) 테스트 항목
1. Lv11 Cluster Bombs 직후: 보스에 폭발 유탄 한 번 → 피해 숫자 두 개가 뜨는가(CQ103)
2. Lv14 신속한 사격: 몇 발에 열이 5 차는가(CQ105)
3. Lv41 박격포: 토템이 유탄을 몇 초마다, 몇 발 던지는가(CQ104·CQ108)
4. Lv52 집속 유탄: 보스에 숫자가 몇 개 뜨는가(CQ107)

## 9. 발전 과정 요약
1. 「빙결 접근 플라스마」: 빙결 사이 14초를 서서 충전하는 플라스마로 채울 수 없어 폐기(F291·F296).
2. 재설계를 "매 초 손이 하는 일" 조건에서 시작하려다 대곤님 지적으로 순서를 바로잡음: 설계 먼저, 조건은 검수.
3. 이전 비교는 엔진 넷(플라스마·파편·태풍 파열·신속한 사격)만 봤다. 이번에 석궁·유탄·토템 스킬 전체의 배율·재사용·유형을 다시 읽었다.
4. 새로 본 것: Cluster Bombs(유탄 +1), 열 소모, 박격포 토템, 유탄 전용 보조, 택티션 토템 노드, 얼음 파편(Ice Shards, 위해 요소), Requiem(고유 석궁 스킬), Hailstorm.
5. 재사용이 따로 도는 유탄을 겹치는 구조가 기본 합이 가장 높아 채택.

## 10. 남긴 후보 (같은 자료에서)
- **Ice Shards(위해 요소):** 탄창 16발, 무장 뒤 최대 4.1배씩. 보스가 완전 무장된 파편을 밟아야 해서 7~36 W/초로 폭이 넓다. 쉐도우 덫 빌드의 위해 요소 노드와 겹친다.
- **태풍 파열 + 기폭:** 폭발 유탄이 기폭기라 이 빌드에 얹을 수 있다. 박힌 볼트 폭발 반경이 0.8m라 단일 보스 명중률이 문제.
- **Requiem:** 9.36배를 4배속으로 12초. 고유 석궁 전용으로 보이고 저예산과 맞지 않는다(확인 필요).

## 11. 출처 구분
- 내가 엮은 부분: 유탄 다종 + 박격포 + 열 + Cluster Bombs 조합, 전직 비교, 단계 구성, 트리.
- 자료에서 온 부분: 스킬·보조·노드 수치(S50).
- 외부와 겹치는 부분: 유탄 용병은 0.x 시기부터 알려진 계열이다(전언). 이번 설계는 외부 가이드를 보지 않고 데이터에서 뽑았고, 대조는 아직 하지 않았다.
