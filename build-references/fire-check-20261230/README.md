# 화염 덫 보스 계산: v10 트리 + 감전 (2026-12-30)

설정: 피나클 보스 82레벨, 화염 저항 −45(아비터 −30 + 기름 노출), 점화 3중첩 보정(F439), 보스 체력 1,890만(v9 기준과 같음)
- 장비 "지금": B_fire_tree.xml의 장비(냉기 캐릭터 장비). 화염 캐릭터의 실제 장비 파일은 없음.
- 장비 "계획": 치명 확률 90%, 덫 +3, 장갑 화염 추가, 푸후알테, 지속되는 외상(보석 대리)
- 감전: PoB "적 감전" 조건(효과 20~26%, PoB 계산값). 감전 수단(예: Charged Mark 감전 지대)의 실제 효과·유지율은 검증 필요.
- 보조: Concentrated Area, Elemental Armament II, Fire Attunement, Searing Flame III, Swift Affliction II

| 트리 | 장비 | 감전 | 점화 DPS | 처치 |
|---|---|---|---|---|
| v9 | 지금 | X | 94,439 | 200초 |
| v9 | 지금 | O | 113,327 | 167초 |
| v10 | 지금 | X | 112,945 | 167초 |
| v10 | 지금 | O | 135,534 | 139초 |
| v9 | 계획 | X | 246,415 | 77초 |
| v10 | 계획 | X | 313,061 | 60초 |
| v10 | 계획 | O | 394,457 | 48초 |

스크립트: tv.lua

## 섞을 메커니즘 전수 측정 (mix.lua, mix_f.lua, mix_c.lua)
기준: v10 트리, 계획 장비, 위 보조 5종. 보스 점수 = 점화 + 중독 + 출혈 + 0.7×타격.

1) 보조 젬 485종을 5칸 각각에 교체: +1% 넘게 오르는 보조 없음(최대 Ignite III +0.5%).
- 중독·출혈 보조를 넣어도 중독·출혈 피해가 0. 화염 덫은 화염 피해만 있어서, 물리·카오스 피해에서 나오는 중독·출혈이 생기지 않는다.
- 감전 보조(Shock 등)는 "적 감전" 설정 없이는 PoB 점수에 반영되지 않는다.
- 계열 측정 결과: mix_family.txt

2) 저주·표식·전령·오라·버프 스킬 추가(+1% 넘는 것만): Elemental Conflux +20.0%(원소 평균 기준), Elemental Weakness +18.9%, Sniper's Mark +12.3%

3) 조합(처치 시간, 기준 60초)
- 감전: 48초(+26%)
- 원소 약화: 51초(+19%)
- 원소 약화 + 감전: 40초(+50%)
- 원소 약화 + Sniper's Mark: 45초(+33%)
- Conflux 단독: 50초(+20%)
- 원소 약화 + 감전 + Conflux: 34초(+80%)

정신력: Conflux 60 + 화염의 전령 30 = 90. 저주는 직접 시전(버튼 +1). 감전 수단과 유지율은 검증 필요.

## 전환·추가 피해·기여 요소 (mix_v.lua, mix_b.lua, marg_bleed.lua)
PoB 구현(CalcOffence.lua calcConvertedDamage/calcGainedDamage): 전환은 기본 피해 단계에서 일어나고, 전환된 피해는 도착 유형의 보정만 받는다. 원래 유형의 보정은 따라가지 않는다(게임 규칙 동일 여부는 검증 필요).
→ 전환은 보정 풀을 "바꾸는" 것이고, 풀을 "더하는" 것은 '추가 피해로 얻음(as Extra)'과 '~에도 기여(Contributes to)' 문구다.

후보 전수: 고유·트리·전직에서 converted/as extra/contribute 문구 추출 후, 화염 덫에 관련된 것만 계획 장비 보석 대리에 문구를 더해 측정(슬롯 기회비용 제외한 상한).
- Sacred Flame(셉터) 50% 추가 화염: +44.2% → 셉터와 덫 동시 사용 불가(F452, 사용자 지적)로 제외
- Guiding Palm of the Heart(셉터) 25%: +22.1% → 같은 이유로 제외
- Flamewalker(노드, 점화 지대 위) 15%: +13.2%, Volcanic Skin 10%: +8.8%, Avatar of Fire: +7.8%, Cremation: +5.3% (경로 비용 미포함)
- Blistering Bond(반지: 화염이 출혈 크기에 기여, 출혈이 화염 피해) + Bleed III(Searing Flame III 대체): +12.9%, 점화 208,822 + 출혈 115,899
  - 출혈 기준으로 트리 재최적화(ILP): 예측 +2.5%, 치명 피해 노드로 이동. 새로 열리는 노드는 거의 없음. 재최적화 후 점화+출혈 328,803(처치 약 57초, v10 60초)
- Ming's Heart +2.1%, Molten Tenet 0%, Blackflame −10.2%, Painter's Servant −42.7%, Three Dragons −80.4%, Plaguefinger는 원소 상태 이상 불가(점화 상실)라 제외

## 무기 세트2 석궁 보스 스킬 (xb.lua, xbA.json, xbB.json)
조건: v10 트리 그대로, 계획 장비, 석궁 Siege Crossbow 중립 옵션(물리 100% 증가, 물리 20~35, 화염 40~70), 보스 화염 −45 / 냉기·번개 30 / 카오스 25. 스킬마다 보조 485종 단독 측정 → 상위 12에서 5칸 탐욕.
- Plasma Blast 121,053 (타격 53,173 + 점화 67,880)
- Rapid Shot 111,838 (타격 97,658 + 점화 14,180)
- Gas Grenade 88,866 / Explosive Grenade 65,948 / Galvanic Rounds 49,191 / Armour Piercing Rounds 46,489 / High Velocity Rounds 35,587
- 나머지 2만 이하. Toxic Domain·Siege Ballista·Artillery Ballista는 0(PoB 설정 필요, 미측정)
비교: 화염 덫 점화 313,061.
해석: 덫 트리에서 석궁 단독은 덫의 약 1/3. 점화는 가장 강한 하나만 적용되므로 석궁 점화는 덫 점화와 겹치면 의미 없음. 의미 있는 건 덫 점화를 유지하면서 빈 시간에 넣는 석궁 타격(Rapid Shot 약 9.8만 × 사격 시간 비율, 추정). 트리 재최적화는 맵핑(덫) 손해가 커서 보류.

## "점화된 적"을 조건으로 쓰는 요소 (igx.lua, igx2.lua)
전수 탐색: 스킬·보조 설명, 고유, 트리 특출·핵심·전직에서 ignited/burning/consume ignite 문구.
측정(v10, 계획 장비, 보석 대리에 문구 추가, 경로 비용 제외):
- Fulmination +7.5%, Intense Flames +6.5%, Sigil of Fire +5.6%, Incendiary +5.6%, Echoing Flames +5.6%(최근 점화 설정), Total Incineration +4.7%
  - 모두 v10 최적화의 후보였고 점당 가치에서 밀려 빠진 노드. 그대로 더하면 다른 노드를 빼야 함.
- Melting Flames(점화된 적이 화염 피해 최대 10% 더 받음): PoB 미반영(0%). 실제 효과는 최대 약 +10%로 추정, 검증 필요.
- [제외: 뇌진탕 덫은 맵핑 주력 딜이라 보조 변경 불가(사용자 결정 2026-12-30)] 뇌진탕 덫을 보스에도 사용 + Immolate(점화된 적에게 추가 화염, 대신 자기는 점화 불가):
  - 던질 때마다 뇌진탕 31,750 + Fan the Flames 폭발 26,640 = 58,390
  - 재사용 대기 3.09초·3회 저장(PoB 값) → 지속 약 1.9만 DPS(덫 점화 대비 +6%), 시작 시 3회 연속 약 17.5만
  - Immolate 없이(현재 맵핑 보조): 16,871 + 16,231
  - "점화된 적이 투사체를 방출해 점화 지대로 확산" 부분은 PoB 값 0(미반영)
- Snap(점화를 소모해 폭발): 평균 1,458. 점화를 없애므로 부적합.
- 점화 확산 고유(Cracklecreep, From the Ashes 등): 맵핑용. Radiant Grief(존재 범위 적 점화, 기본 200): 가장 강한 점화만 적용되어 의미 없음.

## 현실안: 원소 약화 + Conflux + Sniper's Mark(Charged Mark 보조) (real.lua)
감전 수단: Charged Mark는 표식 스킬용 보조 — 표식이 발동하면 대상 위치에 감전 지대 생성(PoB: 적이 감전 지대 위 조건, 감전 20~26%).
| 장비 | 기준 | 원소 약화+Conflux | 표식+감전 지대 | 셋 모두 |
|---|---|---|---|---|
| 계획 | 60초 | 42초 | 42초 | 30초 |
| 지금(냉기 캐릭터 장비 대리) | 167초 | 117초 | 127초 | 89초 |
버튼: 원소 약화(시전), Sniper's Mark(재사용마다 다시 표식). Conflux는 지속(정신력 60, 화염의 전령 30과 합 90).
미확인: Sniper's Mark는 다음 치명타 1회에 소모되는 표식 — PoB "표식됨" 설정이 효과를 상시로 보는지(과대평가 가능), 감전 지대 유지율(표식 재시전 주기), 점화 스냅샷과의 맞물림.

## 실측 대기 (2026-12-30, 사용자 직접 확인 예정)
1. 정신력: 화염의 전령 30 + Conflux 60 = 90 확보 가능 여부
2. 원소 약화 / Conflux / Sniper's Mark+Charged Mark를 하나씩 추가하며 같은 보스의 처치 시간·체력 감소 속도 비교
3. Charged Mark 감전 지대가 보스 위에 유지되는 비율(표식 재시전 주기)
4. Sniper's Mark가 치명타 1회에 소모되는지, 그 치명타 점화가 유지되는지
5. 가능하면 화염 캐릭터 PoB 빌드 코드 → 실제 장비로 재계산

## 보조 젬 재점검 (2026-12-31)
호환 보조 전수: compat_oil.txt, compat_ew.txt, compat_mark.txt (supcompat.lua, PoB 호환 판정은 느슨해서 전부가 실제로 의미 있지는 않음)

### 1) 화염 덫 Concentrated Area (ca.lua, v10·계획 장비)
- 기준(Concentrated Area): 점화 313,061, 범위 반경 18
- Ignite III로 교체: 점화 313,063(동일), 보스 점수 −3.4%(타격 감소분), 반경 25(면적 약 1.9배)
- Magnified Area II/I, Eternal Flame II, Fire Exposure로 교체: 보스 −23.1%
- 주의: Ignite III는 점화가 30% 빨리 들어감(같은 총량을 짧게) → 게임 점화 4.5초가 약 3.5초로, 보스에서 점화 공백 위험(검증 필요)

### 2) 기름 유탄 (PoB 점수 불가, 데이터 비교)
- 기름 유탄 데이터: 기름 지대 6초, 신관 1.6초, 재사용 4초·3회, 감속 40%, 기름 지대 점화는 유탄 화염의 150% 보정 불가
- 후보: Persistent Ground I(지면 효과 지속 +50% → 9초), Magnified Area II(범위 +45%), Slow Potency(감속 크기 +15%), Cooldown Recovery II(재사용 +40%), Short Fuse I(신관 −40%)
- 제외: Potent Exposure(사용자 실험 F410·F413: 기름 노출 강화 툴팁 변화 없음), Persistent Ground II("지면 효과가 발동할 수 없음" 문구 — 기름 점화를 막을 위험), Concentrated Area(범위 −50%)

### 3) 원소 약화 (PoB 측정, 지금 장비)
- 원소 약화 단독 +18.9% → + Heightened Curse(저주 효과 +25%) +23.3%
- 데이터 후보: Focused Curse(저주 지연 −50%), Prolonged Duration II(지속 +35%, PoB 변화 없음), Rapid Casting II(시전 속도 +20%)
- 비추천: Cursed Ground(저주가 지대로 바뀜 — 보스가 벗어나면 풀림), Ritualistic Curse(지연 +30%)

### 4) Sniper's Mark (+Charged Mark)
- PoB는 감전 지대 크기를 20%로 고정해서 아래 보조 효과를 반영하지 않음(모두 +30.9%로 동일)
- 데이터 후보: Eternal Mark(첫 발동에 표식이 소모되지 않음 → 한 번 걸고 두 번 발동 = 감전 지대·치명타 2회, 재시전 절반), Cooldown Recovery II(표식 재사용 +40%), Amplification(감전 효과 +30%), Lasting Shock(감전 지속 +100%), Magnified Area II
- Amplification·Lasting Shock이 감전 지대에 적용되는지는 검증 필요

## "감전된 적" 조건 요소 (shockx.lua, 지금 장비, v10)
전수 탐색: 트리·전직·고유·보조·액티브 설명에서 shocked/on shock 문구.
- 표식+감전 지대: +30.9%
- + Sigil of Lightning(감전된 적 명중 +30%): +38.2% (추가 약 +5.6%)
- + Echoing Thunder(최근 감전시켰으면 원소 +30%, 설정 켬): +38.2% — 감전 지대 감전이 '내가 감전시킴'으로 치는지 검증 필요
- + Stormwalker(내가 감전 지대 위, 추가 번개 15%): +31.5%
- + Blessed Bonds(감전 시 화염 노출): PoB 미반영(0)
- 해당 없음: Stormfire(지원 스킬이 직접 감전시켜야 함 — 화염 덫은 감전 불가), Spreading Shocks·Herald of Thunder·Stormchain(직접 감전 필요), 번개 스킬 전용 효과
- 경로 비용 제외. 위 노드들은 v10에 없음(점당 효율에서 밀림)

## 결정 (2026-12-31, 사용자)
- 민첩 쪽(Sniper's Mark + Charged Mark 감전 지대)은 당분간 논외. 다른 표식은 발동 조건(빙결·감전·대형 기절) 또는 민첩 100 때문에 대체 불가.
- 보스 추가 층은 원소 약화(+Heightened Curse, Focused Curse, Prolonged Duration II) + 원소 융합(정신력 60). 젬 16레벨이면 지능 121로 충족.
- 실측 대기 항목 3·4(감전 지대 유지율, Sniper's Mark 소모)는 보류.

## 덫 무기 기본 치명 확률 (2027-01-01)
- PoB 데이터(traptool.lua): 덫 도구 기본 치명 확률은 Bladed/Lethal Trap 14%, Medallion Trap 12%, 나머지 10%.
- 덫 스킬은 공격이며 스킬 자체 치명 확률이 없다. PoB는 무기 기본 치명 확률을 쓴다.
- trapbase.lua(계획 장비, v10, 보스 점화, 같은 옵션으로 무기 기반만 교체)
  - Heavy Trap(10%, 물리 59-88): 313,061 기준 / 로컬 치확 60%: 396,271(+26.6%, 치확 29.2%)
  - Lethal Trap(14%, 물리 36-67): 298,622(−4.6%) / 로컬 60%: 370,682(+18.4%, 치확 40.9%)
  - Medallion Trap(12%, 물리 34-56): 249,093(−20.4%) / 로컬 60%: 312,854(−0.1%)
- 무기 치명 확률 접미사는 로컬로 기본값을 올린다. critw의 전역 주입(+14.9%)보다 실제 효과가 크다(+26.6%).
- 옵션 잘 붙은 무기 가정(GOOD=1: 물리 172% + 혼합 70% + 물리 40-72 추가, 덫 +3, 로컬 치확 60%, 공속 유지)
  - Heavy Trap: 680,843(+117.5%, 치확 29.2%, 타격 160,928)
  - Lethal Trap: 684,330(+118.6%, 치확 40.9%, 타격 191,506)
  - 지금 무기의 물리 추가(8-13)가 약하다. 양손 최상위 물리 추가는 (34-51)~(58-86), 아이템 레벨 75.
- 무기 옵션 교체(GOOD 헤비 덫, 로컬 치확 60% 기준 680,843)
  - 공속 19% 제거: 점화 변화 없음, 타격 −16%
  - 공속 → 치명 피해 보너스 +25%(접미사): 점화 801,580(+17.7%), 타격 −5%
  - 혼합 물리 70% → 화염 추가 110-143(접두사): 점화 +1.9%
  - 물리 추가 40-72 → 화염 추가 110-143: 점화 −19.6%
