# 무기 무관 화염 스킬 3빌드 (2026-12-30)

사용자 요청: 무기가 아닌 모든 화염 스킬로, 직업과 스킬이 서로 다른 빌드 3개를 만든다.

이번 작업은 앞선 편향 점검(neutral-eval-20261229/K0-K3.md)의 교정을 그대로 적용했다.
- 후보는 내가 고르지 않았다. 모든 스킬을 같은 조건으로 측정했다.
- 보조 젬, 전직, 트리를 세 빌드 모두 같은 깊이로 탐색했다.
- 보스 저항은 세 가지 조건(−30, 30, 50)으로 평가했다.

## 1. 후보 목록 (사실)
- PoB dev 데이터를 기준으로 했다. 화염 태그가 있는 액티브 스킬 중 weaponTypes가 없고 덫이 아닌 것을 골랐다.
- 그중 실제 화염 피해를 주는 스킬만 측정했다.
  - Detonate Dead, Ember Fusillade, Fireball, Firebolt, Firestorm, Flame Wall, Flameblast, Incinerate, Living Bomb, Solar Orb, Volcano
  - 하수인: Skeletal Arsonist, Raging Spirits
- 제외한 것과 그 이유
  - 고유 아이템이 주는 스킬: His Winnowing Flame, Candlemaker's Incinerate
  - 버프·메타 스킬: Infernal Cry, Spirits of Solerai 등
  - 무기·변신 공격: 메이스·창·활·석궁 스킬, 드루이드 와이번·곰 스킬
- Firebolt, Solar Orb, Volatile Dead, Burning Effigy는 PoB 데이터에서 Tier 0이다. 이름만으로는 불러지지 않아서 skillId로 불렀다. poe2db 1.0 목록에는 이 넷이 1레벨 젬으로 올라 있다. 실제로 구할 수 있는지는 검증 필요다.

## 2. 절차 (모든 후보에 같게 적용)
1. 보조 젬(supsel.lua)
   - 1.0 보조 485종을 하나씩 단독 측정했다. 리니지 보조는 스타터 조건이라 뺐다.
   - 상위 18종 안에서 5개를 탐욕법으로 골랐다. 같은 계열은 겹치지 않게 했다.
2. 전직(ascsweep.lua)
   - 26개 전직의 모든 특화 노드를 측정했다. 다중 선택 노드는 선택지마다 따로 쟀다.
   - 8점 안에서 탐욕법으로 골랐다.
3. 배정
   - (보조 적용 DPS × 전직 배수)의 합이 가장 큰 조합을 골랐다. 단 직업과 스킬은 서로 겹치지 않게 했다.
4. 트리(run3.sh)
   - 빈 트리의 노드별 한계가치를 구한 뒤 탐욕 트리를 만들고, 국소 ILP를 두 번 돌렸다. 113점이다.
5. 평가(neval.lua)
   - 장비는 중립 템플릿이다. 마법봉을 들고, 장신구 예산 줄(주문 +3, 치명 등)이 들어간다.
   - 보스: 피나클, 82레벨, 화염 저항 30 / −30 / 50.

## 3. 1차 선별 (보조 적용, 빈 트리, 화염 저항 30, CombinedDPS)
- Detonate Dead 19,133 (시체 생명력 기본값)
- Firestorm 5,717
- Living Bomb 4,144
- Ember Fusillade 3,867
- Flameblast 3,647
- Firebolt 2,601
- Solar Orb 1,355
- Volcano 1,088
- 하수인 ~800: 두 하수인 스킬 값이 거의 같게 나와서 측정을 신뢰할 수 없다
- Incinerate 389, Flame Wall 329: 지속 피해 점수 처리 문제로 과소평가됐을 수 있다

## 4. 전직 배수 상위 (빈 트리)
- 인퍼널리스트(Witch): 모든 스킬에서 1위, 1.84~2.90배
  - 노드: Pyromantic Pact, Surrender to Beidat, Mastered Darkness
  - 악마 형태 불꽃 10중첩(PoB 기본값)을 가정한 값이다.
- 차율라의 사도(Monk): 1.54~2.16배
  - 노드: Choice of Power, Weaving Fire, Herald of the Dreamer
- 젬링 군단병(Mercenary): Living Bomb에서 2.21배
  - 노드: Advanced Thaumaturgy, Neurological Implants
- 어쌔신(Shadow)은 1.35~1.43배로 4위권이었다.

## 5. 3빌드 결과 (113점 트리, 보스 CombinedDPS)
F1 인퍼널리스트 · Detonate Dead
- 보조: Concentrated Area, Fire Attunement, Extraction, Deliberation, Unleash
- 저항별(−30 / 30 / 50): 957,340 / 797,427 / 737,425
  - 물리 피해가 섞여 있어서 저항에 덜 민감하다.
- 시체 생명력을 8,000으로 가정하면 226,015
- 악마 불꽃을 5중첩으로 가정하면 702,033
- 둘 다 적용하면 198,752

F2 차율라의 사도 · Firestorm
- 보조: Elemental Penetration, Considered Casting, Concentrated Area, Hourglass, Fire Attunement
- 저항별: 183,919 / 156,671 / 139,284
- 핵심 노드: Wildsurge Incantation(폭풍 스킬, +33%)

F3 젬링 군단병 · Living Bomb
- 보조: Elemental Penetration, Considered Casting, Concentrated Area, Elemental Focus, Fire Attunement
- 저항별: 77,247 / 59,420 / 47,536
- ILP가 탐욕 트리보다 나쁜 결과를 냈다(99점 사용). 그래서 탐욕 트리를 그대로 썼다. 트리가 덜 최적화됐을 수 있다.

방어(템플릿 장비): 생명력 2,040~2,228, 에너지 보호막 260~371, EHP 약 4,450~4,610. 세 빌드가 비슷하다.

## 6. 결론을 바꿀 수 있는 미확인 전제
- F1 보스전 시체 공급(F443, F444)
  - PoB 기본값은 82레벨 일반 몬스터 시체(32,956)다.
  - 보스방에는 시체가 없을 수 있다. 이전 판 가이드(S73)는 Sacrifice로 자기 하수인을 터뜨렸다. 1.0에서도 되는지와 하수인 생명력은 검증 필요다.
  - 맵핑에서는 시체가 넉넉하다. 연쇄 폭발도 가능하다(전언).
- F1 악마 형태 유지
  - 악마 불꽃은 생명력 손실이 갈수록 커진다. 10중첩을 유지할 수 있는지는 검증 필요다.
- 전직 노드의 조건
  - 차율라의 불꽃 색, 잔재 효과 등 PoB 기본 조건값을 썼다. 검증 필요다.
- 보조 선택의 편향
  - 빈 트리에서 골라서 Elemental Focus(상태 이상 불가)처럼 명중 위주 보조가 뽑혔다.
  - Flameblast·Living Bomb처럼 한 방이 큰 스킬은 점화 쪽으로 트리를 맞춘 뒤 다시 고르면 순위가 바뀔 수 있다.
- 하수인 스킬과 지속 피해 스킬(Incinerate, Flame Wall)은 측정이 불완전했다. 이 둘이 빠진 이유는 실력 차이가 아니라 측정 한계일 수 있다.
- 맵핑 속도는 수치로 평가하지 않았다. 보스 DPS만 쟀다.
- PoB dev 기준이고, 1.0 트리와 PoB가 실제 게임과 다를 수 있다.

## 7. 파일
- screen.py: 1차 측정(보조 없이)
- supsel.lua, sup/*.json: 보조 선택 결과
- ascsweep.lua, asc/*.json: 전직 탐색 결과
- F1~F3.json: 빌드 명세
- F1~F3_tree.json: 트리
- run3.sh, F*.log: 트리 최적화 기록
- sens.py, sens.json: 민감도 평가
- neval.lua: 중립 평가 틀. neutral-eval-20261229판을 기반으로 다음을 더했다.
  - 디버그 줄 보호
  - cdps 점수 모드
  - 다중 선택 특화 노드
