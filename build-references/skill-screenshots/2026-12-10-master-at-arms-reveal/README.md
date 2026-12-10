# 마스터 앳 암즈 전직 — 공식 공개 이미지 5장 (2026-12-10)

사용자가 2026-12-10 KST에 제공한 화면 캡처 5장입니다. Path of Exile 공식 공개 이미지(Master at Arms Part 1~5)를 캡처한 것으로 보입니다. PNG 원본 바이트를 그대로 보존했고, 파일명만 정리했습니다.

## 출처와 확인 범위
- **제공됨:** 사용자 캡처 5장. 캡처한 영상이나 페이지는 기재되지 않았습니다(확인 불가).
- **Claude 판독:**
  - 각 이미지의 툴팁 문구를 읽고, vaal.tools 전사(사실 장부 S11)와 하나씩 대조했습니다. 판독 범위에서 **문구와 수치가 모두 일치**합니다.
  - 트리 구조(노드 위치·연결)는 이미지 해상도 때문에 일부만 판독했고, 판독한 부분에도 추정이 섞여 있습니다.
- **미검증:** 출시판 동작, 노드별 포인트 수, 노드 간 정확한 연결.

## 이미지 목록
| 번호 | 내용 | 이미지 |
|---|---|---|
| 01 | Lessons in War · Conduit of the Stormy Seas + 하위 노드 4개(Deadly Current, Lightning Strikes, The Storm Lord, Tsoatha's Blessing) | [보기](images/01-lessons-conduit.png) |
| 02 | Traditions of Combat(Vaal·Maraketh·Karui Artefacts), Defensive Styles(3종), Formative Years(Blades of the Blackguard·Blood of the Arena·Sand of the Dunes) | [보기](images/02-traditions-defensive-formative.png) |
| 03 | Manifold Master + Weapon Mastery 7종(Pinpoint, Ruin, Conviction, Malice, Consideration, Bombardment, Determination) | [보기](images/03-manifold-masteries.png) |
| 04 | Lessons in War · Forge of the Molten One + 하위 노드 4개(Forged in Pain, Heat Mirage, From the Ashes, Molten Offering) | [보기](images/04-lessons-forge.png) |
| 05 | Lessons in War · Tempest of the Snowy Peaks + 하위 노드 4개(Myriad Flurry, Avalanche, One with Winter, Mountain's Favour) | [보기](images/05-lessons-tempest.png) |

파일 크기·SHA-256·원본 파일명은 [manifest.json](manifest.json)에 있습니다.

## 판독 결과 — 툴팁 문구
툴팁 전문은 vaal.tools 페이지와 [사실 장부](../../fact-ledger/README.md) F057~F063에 있습니다. 이 이미지로 원본 대조가 끝났다는 점이 중요해서, 핵심 문구만 다시 적습니다.
- **Blood of the Arena:** 물리 명중이 **혈액 상실(Blood Loss)** 을 유발합니다(물리 피해의 20%). 처치 시 32%, 소모 시 18%를 흡수합니다. 출혈(Bleeding)이 아닙니다(이미지 02).
- **Defensive Styles ③:** 최근에 막지 않았으면 다음 명중을 자동으로 흘려 막고(Deflect), 막으면 격분 충전을 얻습니다(이미지 02).
- **Weapon Mastery 7종:** 모두 **"This Passive Skill is free to allocate"** 가 붙어 있습니다(이미지 03).
- **Conviction:** "Final Strikes can be performed twice in succession"(이미지 03).
- **던지는 무기 3종 공통:** 레벨 15, 재사용 6.00초, 요구 레벨 64, 탤리스먼이 아닌 근접 무기 필요. 던진 무기는 회수 전까지 공격할 수 없습니다.

## 판독 결과 — 트리 구조 (해상도 한계, 일부 추정)
- **원호 아래쪽:** 작은 노드 4~5개가 있습니다. 경유용으로 보입니다.
- **원호 가운데 아래:** Formative Years가 있습니다. 그 바로 위 좌우에 Traditions of Combat과 Defensive Styles가 붙어 있습니다(이미지 02). 세 노드가 중앙에 모여 있어 함께 찍기 쉬워 보입니다(추정).
- **원호 오른쪽:** Manifold Master가 있습니다(이미지 03). 그 위에 **무기 숙련 7종**이 떠 있는데, 포인트가 들지 않는 노드입니다.
- **원호 왼쪽:** Lessons in War가 있고, 그 위에 **하위 노드 자리 4개**가 한 줄로 있습니다. 이미지 01·04·05에서 이 네 자리의 위치는 같고 아이콘만 바뀝니다. 고른 던지는 무기에 따라 효과가 바뀌는 **공용 자리**로 보입니다(추정).
- **원호 꼭대기:** "+" 표시가 있습니다. 시작점인지는 확인 불가입니다.
- **아직 모르는 것:** 노드별 포인트 수, 같은 숙련을 여러 세트에 고를 수 있는지.

## 관련 문서
- [사실 장부](../../fact-ledger/README.md): S11, S12, F057~F065, CQ22
- Claude 듀얼리스트 현행판: https://github.com/gonyhon/POE2-Collaboration/issues/3#issuecomment-7543381748
