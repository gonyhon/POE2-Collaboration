# 석궁 「피의 결정 출혈」 용병 빌드 1차안 (2026-12-16)

작성: Claude. 대곤님 요청: 단순 출혈이 아닌 석궁 출혈. 순서: 출혈 관련 패치노트·데이터 전수 대조 → 부여·크기·지불 수단 조합 → 설계 → 운용 검수(8절).
단위 W = 무기 기본 명중 피해의 배수(20레벨). W/초는 모델 추정. 계산: crossbow-1.0/v3/bleed.py, 출력: v3/bleed-output.txt

## 0. 결론
- **핵심 아이디어:** 출혈을 피해원이 아니라 "배터리"로 쓴다. 가장 큰 물리 한 방으로 강한 출혈을 걸고, 피의 결정(Haemocrystals)이 그 출혈의 남은 예상 피해를 0.5초마다 꺼내 쓴다. 1.0에서 피의 결정은 출혈을 소모하지 않게 바뀌었다(패치노트).
- **세 부분:**
  1. 출혈 부여 — 피의 서약(Blood Sacrament) 동안 공격 명중이 항상 출혈. 무기 세트 2의 단검 Viper's Pledge가 이 스킬을 준다.
  2. 출혈 크기 — 고속 탄환(물리 5.8배 한 방)에 Deep Cuts II·Brutality·Open Wound, 에미란의 앞치마(출혈 항상 악화 = 2배).
  3. 지불 — 철갑 탄환(초당 6발 이상)에 피의 결정. 0.5초마다 4발(악화면 6발), 발당 남은 출혈 피해의 8%.
- **모델 수치(보조 포함, 트리 제외):** 앞치마 착용 시 66~240 W/초, 결정 명중 25% 가정에서 95, 보수 가정 69. 같은 단위의 이전 최고는 공성 폭포 40~61, 신속한 사격 데드아이 23~54.
- **전직:** 위치헌터(No Mercy 최대 40%가 출혈에도, 출혈이 커지면 결정도 커짐). 시작점 용병.
- **가장 큰 미확인:** 결정 6발 중 보스에 몇 발이 맞는가. 이 값이 결과의 폭을 정한다.

## 1. 대조 결과 (출혈 관련)
| 항목 | 1.0 패치노트 | 데이터·툴팁 | 판정 |
|---|---|---|---|
| 출혈 크기 | 완화 전 물리 명중의 초당 30%(이전 15%) | PoB 1800%/분 | 일치 |
| 출혈 지속 | 몬스터 8초(이전 5초) | PoB 8 | 일치 |
| 출혈 부여 수단 | 트리에서 제거, Bleed I~IV 보조 획득 불가, 보석·룬·여러 고유의 출혈 확률 제거 | 장비 접두/접미 출혈 확률 가중치 0 | 일치. 남은 수단: 피의 서약, 단두대, 일부 고유 |
| 피의 결정 | 출혈 소모 안 함, 출혈 대상 명중 시 발동, 파편 판정, 반경 1.5m | poe2db: 0.5초, 4발(+2 악화), 남은 예상 출혈의 8% | 일치(PoB는 수치 미구현) |
| 출혈 중첩 | (언급 없음) | PoB 기본 1개(가장 강한 것) | 데이터 기준 |
| 악화 | (언급 없음) | 이동 중이거나 악화면 100% 추가 | PoB 설명 기준 |
| 에미란의 앞치마 | 회피·에너지 보호막 강화, 생명력, 단두대 스킬 추가 | poe2db: "출혈 항상 악화" 유지, 단두대 1레벨 | 일치 |
| Viper's Pledge | 패치노트에 없음(정복자 리그 신규) | poe2db: 단검, Lv39, 피의 서약 10레벨, 출혈 50% | 툴팁 기준 |

## 2. 설계를 정한 사실
| 사실 | 값 | 출처·상태 |
|---|---|---|
| 피의 서약(Blood Sacrifice) | 생명력 25% 희생, 기본 8초 + 희생 생명력 100당 1초, 공격 명중 항상 출혈, 주변 적에게 부패 혈액(10레벨 내 최대 생명력 40%/초) | poe2db·S50 확인됨(기재) |
| 고속 탄환 | 5.8배(완전 파괴 방어구 대상), 물리 100%, Riven(15초) | S50 확인됨 |
| 파편 탄환 | 10발 병합(같은 대상에 맞으면 한 명중으로 합쳐짐) 7.2배, 물리 | S50·poe2db("can Merge") 확인됨. 병합 판정은 근접일 때 |
| 철갑 탄환 | 0.91배, 공격 속도 425%(초당 약 6.6발), 방어구 파괴 | S50 확인됨 |
| Deep Cuts II | 명중 30% 감소, 출혈 100% 증폭 | S50 확인됨 |
| Open Wound II | 출혈 중 물리 피해 15% 증가, 출혈 지속 15% 증가 | S50 확인됨 |
| 피의 전령 | 출혈 크기 26% 증가(20레벨), 출혈 상태로 죽은 적 폭발 | S50 확인됨 |
| Strike Fast(트리) | 최근 명중 1회당 출혈 크기 5%, 최대 50% | S50 확인됨 |
| 위치헌터 | No Mercy 최대 40% | S50 확인됨 |

## 3. 피해 구조 (모델)
| 결정 명중 비율 | 앞치마 O 총합 | 출혈 / 결정 / 명중 | 앞치마 X 총합 |
|---|---|---|---|
| 10% | 66 | 29 / 19 / 18 | 38 |
| 25% | 95 | 29 / 48 / 18 | 48 |
| 50% | 143 | 29 / 97 / 18 | 64 |
| 100% | 240 | 29 / 194 / 18 | 97 |
- 출혈 부여는 파편 탄환 근접 병합 기준. 고속 탄환으로 걸면 출혈·결정이 약 19% 낮다(5.8/7.2).
- 결정은 남은 출혈 시간 7초 가정(자주 갱신). 보수 가정(Deep Cuts 감소가 출혈 기반에도 적용, Concoct 1.3, 남은 시간 5초, 결정 25%) = 69.
- 물리 지속 피해는 방어구·원소 저항을 받지 않는다. 피나클에서도 떨어지지 않는다.

## 4. 콘셉트
- **보스 루프:** ① 무기 세트 2로 바꿔 피의 서약(약 15초 유지) → 석궁으로 복귀. ② 철갑 탄환으로 방어구 완전 파괴. ③ 고속 탄환(또는 근접이면 파편 탄환)으로 큰 출혈. ④ 철갑 탄환 연사 → 피의 결정이 0.5초마다 터짐. ⑤ 서약이 끝나기 전 다시 ①. 서약이 없어도 단두대(10초마다)가 출혈을 건다.
- **맵핑:** 피의 전령 폭발 + 결정(반경 1.5~2m) + 단두대. 철갑 탄환은 관통하지 않아 맵핑 범위는 약한 편.
- **방어:** 위치헌터 생명력·회피 노드, 앞치마 회피·보호막. 서약이 생명력 25%를 깎는 것이 위험 요소.

## 5. 레벨업 단계별 정리
젬 티어와 레벨 대응은 추정(티어 1=Lv1, 2≈Lv3, 3≈Lv6, 5≈Lv14, 7≈Lv22).

### 1단계 — Lv1~14: 물리 석궁 기초
- 스킬: 철갑 탄환 주력, 고속 탄환(티어 3), 영구 결빙 탄
- 보조(얻는 순서): Brutality I → **Haemocrystals(티어 2, 철갑 탄환)** → Deep Cuts I(고속 탄환) → Open Wound
- 장비: 에미란의 앞치마(요구 레벨 1)를 구하면 즉시 착용 → 단두대(10초)가 출혈 부여, 결정 엔진이 처음부터 돈다.
- 트리: Specialised Shots(Lv9) → Heavy Ammunition(Lv12)

### 2단계 — Lv14~39: 출혈 크기
- 보조: Brutality II → Deep Cuts II → Open Wound II → Pure Brutality(티어 5)
- 스킬: 파편 탄환(근접 출혈용), 피의 전령(정신력 30)
- 트리: Careful Aim → Bloodletting(Lv21, 출혈 10% 빠르게) → Cruel Methods → Blur → Catlike Agility → **Strike Fast(Lv34, 출혈 최대 50%)**
- 전직 1차: Damage vs Low Life → Pitiless Killer

### 3단계 — Lv39~55: 피의 서약
- 장비: **Viper's Pledge(단검, Lv39)를 무기 세트 2에.** 피의 서약 사용 → 석궁으로 복귀.
- 트리: Crushing Verdict(Lv45) → Relentless → Escape Velocity
- 전직 2차: Witchbane, 3차: No Mercy

### 4단계 — Lv55~70: 맵 진입
- 트리: Honed Blade(Lv55, 레어·유니크 50%) → Battle Fever → Behemoth
- 보조 추가: Concoct(생명력 플라스크 충전 소모로 출혈 강화, 플라스크 충전 관리 필요)

### 5단계 — Lv70~90: 피나클
- 트리: Staggering Palm → Kite Runner → Heart Tissue → 남은 노드·보석 소켓 2개
- 전직 4차: Judge, Jury, and Executioner (또는 방어가 급하면 Obsessive Rituals)
- 장비: 물리 피해 높은 석궁(고속 탄환 한 방 크기), 생명력, 지능 보충(보조 젬 요구치)

## 6. 패시브 트리 (113점, Lv90, 위치헌터)
정수계획(생존 하한 36, 필수: Heavy Ammunition·Strike Fast). vaal.tools에서 기본 링크를 열어 113/125·전직 8/8을 확인했다. 단계 저장 링크는 복호화로만 확인.
| 점 | 레벨(추정) | 도착 노드 | 지나는 길 |
|---|---|---|---|
| 1~9 | 2~9 | Specialised Shots | Projectile Damage → Attribute×6 → Bolt Speed |
| 10~15 | 10~12 | Heavy Ammunition | Attribute×3 → Projectile Damage → Stun Buildup |
| 16~18 | 13~15 | Careful Aim | Projectile Damage×2 |
| 19~25 | 16~21 | Bloodletting | Attribute×3 → Bleeding Damage×3 |
| 26~28 | 21~23 | Cruel Methods | Armour Break and Physical Damage → Physical Damage |
| 29~30 | 24~25 | Blur | Attribute |
| 31~32 | 26~27 | Catlike Agility | Evasion and Reduced Movement Penalty |
| 33~43 | 28~34 | Strike Fast | Evasion and Reduced Movement Penalty×2 → Attribute×4 → Bleeding Damage×2 → Attack Damage against Maimed Enemies×2 |
| 44~56 | 35~45 | Crushing Verdict | Attribute×9 → Attack Damage×3 |
| 57~59 | 46~47 | Relentless | Attribute×2 |
| 60~61 | 47~48 | Escape Velocity | Evasion |
| 62~71 | 49~55 | Honed Blade | Evasion → Attribute×6 → Attack Damage → Poison Damage |
| 72~81 | 55~58 | Battle Fever | Attribute×6 → Physical Damage×3 |
| 82~84 | 59~61 | Behemoth | Attack Area Damage and Area → Area Damage |
| 85~91 | 62~68 | Staggering Palm | Attribute×3 → Physical Damage×3 |
| 92~96 | 69~73 | Kite Runner | Attribute → Projectile Damage×3 |
| 97~106 | 74~83 | Heart Tissue | Attribute×7 → Life Recoup and Recoup Speed → Life Recoup |
| 107 | 84 | Remorseless | - |
| 108 | 85 | [Jewel] Socket | - |
| 109 | 86 | Physical Damage | - |
| 110 | 87 | [Jewel] Socket | - |
| 111 | 88 | Attack Damage | - |
| 112 | 89 | Life Recoup and Recoup Speed | - |
| 113 | 90 | Armour | - |
- 링크: passive-tree-1.0/vaal-link-bleed-lv90.txt · PoB: passive-tree-1.0/bleed_witchhunter_lv90.pobcode
- 앞치마가 없으면 Aggravation(15점 거리, 4초 넘은 출혈을 명중으로 악화)을 트리에 넣는다.

## 7. 보조 젬
| 스킬 | 보조(얻는 순서) | 역할 |
|---|---|---|
| 고속 탄환(출혈 부여) | Deep Cuts II · Brutality II · Pure Brutality · Open Wound II · Concoct II | 가장 큰 출혈 |
| 파편 탄환(근접 대체) | 같은 구성(보조 중복 장착 가능 여부 CQ115) | 근접 시 7.2배 병합 |
| 철갑 탄환(지불) | **Haemocrystals** · Armour Demolisher II · Fresh Clip · Heavy Projectiles II · Brutality I | 결정 발동, 방어구 파괴 |
| 단두대(앞치마) | Deep Cuts I · Open Wound | 서약이 없을 때 출혈 |
| 피의 전령 | (정신력) | 출혈 크기 26% |

## 8. 운용 검수 (설계 뒤)
- 서서 버티는 스킬 없음. 고속 탄환·철갑 탄환은 즉시 날아가 움직이는 보스에도 맞는다.
- 보스가 풀려 있어도 출혈은 계속 들어간다(악화라 이동 여부 무관).
- **부담:** 약 15초마다 무기 세트를 바꿔 피의 서약을 쓰고 생명력 25%를 잃는다. 버튼: 철갑, 고속, 파편, 서약(세트 2), 단두대, 비상 재장전 등.
- **약점:** 결정은 1.5초 뒤 터지는 파편이라 움직이는 보스에게 일부가 빗나간다. 이 비율이 결과를 크게 바꾼다.
- 판정: 서류상 통과. 무기 교체 부담은 대곤님 판단이 필요하다.

## 9. 결론을 바꿀 미확인 전제
| Q | 질문 | 틀리면 |
|---|---|---|
| CQ118 | 피의 결정 6발 중 보스에 맞는 수 | 10%면 66, 50%면 143 |
| CQ119 | "남은 예상 출혈 피해"에 악화·크기 증가가 들어가는가 | 안 들어가면 결정 몫 1/2~1/4 |
| CQ120 | 피의 서약이 무기 세트 교체 뒤에도 유지되는가, 실제 지속 | 안 되면 출혈 부여는 단두대(1레벨)뿐 → 출혈 약 1/3 |
| CQ121 | 앞치마 단두대 레벨이 오르는가, 출혈 항상 악화가 1.0에 남았는가 | 악화 없으면 앞치마 X 열 |
| CQ122 | Deep Cuts의 명중 감소가 출혈 기반에도 적용되는가 | 적용 안 되면 출혈 +43% |
| CQ123 | 출혈이 가장 강한 하나만 적용되는가(게임) | 중첩되면 크게 상승 |
| CQ124 | Viper's Pledge·에미란의 앞치마 시세 | 저예산 조건과 충돌 가능 |
| CQ125 | Concoct 플라스크 소모 유지 가능성 | 빼면 출혈 −20% 안팎 |

## 10. 출시 후 테스트 항목
1. 앞치마 착용 후 단두대 → 보스 출혈 아이콘에 악화 표시가 뜨는가(CQ121)
2. 철갑 탄환(Haemocrystals) 연사 중 결정이 몇 발 보스에 맞는가, 숫자 크기(CQ118·119)
3. Lv39 피의 서약 → 석궁 복귀 후 버프 유지, 남은 시간(CQ120)
4. 고속 탄환 출혈 뒤 철갑 탄환 명중이 출혈을 덮어쓰지 않는가(결정 보조가 출혈 부여를 막음)

## 11. 발전 과정 요약
1. 요청: 단순 출혈이 아닌 석궁 출혈.
2. 1.0이 출혈 부여 수단을 대부분 없앤 것을 패치노트에서 확인 → 남은 부여 수단(피의 서약·단두대)을 먼저 찾음.
3. 출혈이 하나만 걸리고 큰 한 방에 비례한다는 데이터 → "부여는 큰 한 방, 연사는 지불"로 역할 분리.
4. 1.0 피의 결정(출혈 소모 안 함, 남은 피해의 8%)이 출혈을 반복 지불하는 장치라는 점이 핵심.

## 12. 출처 구분
- 내가 엮은 부분: 무기 세트 2 단검으로 서약 → 석궁 큰 한 방 출혈 → 연사 결정 지불 구조, 단계, 트리.
- 자료에서 온 부분: 패치노트, PoB 데이터, poe2db(피의 서약·Viper's Pledge·피의 결정·앞치마).
- 외부와 겹치는 부분: 확인하지 않았다(외부 가이드 미열람).
