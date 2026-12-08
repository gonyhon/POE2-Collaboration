# 고유 아이템 로컬 자료 조사와 다음 구현 범위

상태: **AUDITED_PARTIAL**. 외부 조회·재수집·DB 변경 없이 현재 raw·JSON·DB·문서를 대조했다. 아래 live는 저장 목록 snapshot을 뜻하며 0.5.5 인증 버전이라는 뜻이 아니다.

## 개수 검산

| 자료 | 실제 행 수와 범위 |
|---|---|
| `raw/poe2db_kr/unique_items.html` | Weapon 88 + Armour 219 + Other 138 = 445행. 별도 Cultivated 48행은 모두 이 445행의 URL과 중복이며 추가 고유 항목이 아님 |
| `derived/poe2db_live_unique_items.json` | 445행 / 445 slug. 각 `text_ko`는 raw의 해당 목록 행 텍스트와 일치 |
| DB `live_index_entities`, dataset=`unique_items_live` | 445행. `raw_json`이 위 JSON과 전수 일치 |
| `raw/gemling_table/uniques.json#/items` | 실제 395행. 선언 count=395와 일치. 이름은 393개 |
| DB `entities`, dataset=`uniques` | 395행. `raw_json`이 baseline 각 항목과 전수 일치 |
| `human_corpus/UNIQUE_ITEMS.md` | baseline 395행의 이름·베이스 위주 요약. 효과 설명은 실질적으로 비어 있음 |

baseline의 Grand Spectrum은 `/items/143`, `/items/144`, `/items/145`에서 Ruby·Emerald·Sapphire로 각각 존재한다. 같은 이름이라는 이유로 합치면 안 된다. 445−395=50은 서로 다른 범위/표현의 행 수 차이일 뿐 신규 50개 또는 삭제 여부의 증거가 아니다. 이 조사에서는 항목 간 대응을 확정하지 않았다. `SOURCE_AUDIT.md`의 448은 별도 0.5.2 출처에 관한 과거 기록이며 이 두 입력의 검산 값이 아니다.

## 이미 있는 필드와 공백

| 필드 | 현재 snapshot / 저장 raw | 0.5 baseline 및 DB | 다음 처리 |
|---|---|---|---|
| 이름·분류·베이스 | live JSON은 `name_ko`에 이름과 베이스가 결합, category/slug/href 보유 | `name`, `slot`, `baseType` 395행 모두 있음 | 한국어 이름/베이스 경계를 raw에서 보존. 이름 유사도만으로 baseline 확정 연결 금지 |
| 요구사항 | raw 445행에 `requirements` 블록. JSON은 `text_ko`에 합쳐짐 | `requirements`는 395개 모두 빈 객체. 30항목의 `explicits`에 요구 문구 감지 | 원문 레벨/힘/민첩/지능 요구를 구분 복원. 빈 객체를 요구치 0으로 간주 금지 |
| 기본 수치 | 445행에서 `property` 블록 0개. 옵션의 추가 피해/증가 수치는 있으나 무기의 기본 피해·공속·치명타 또는 방어구 기본 방어도와 동일시할 수 없음 | 고유 레코드에 전용 기본 수치 필드 없음. 별도 bases 1,715행에 `weaponStats`, requirements 등의 구조화 값이 있는 사례 확인. DB RePoE base 5,496행도 별도 존재 | 현재 고유 상세/베이스 근거가 필요. 과거 베이스값을 최신 고유 기본값으로 채우지 않음 |
| Implicit | raw 222행에 `implicitMod`. 평탄화 JSON에는 경계가 없음 | `implicits` 비어 있지 않은 항목 152개. `explicits`에 `Implicits:` 표기가 남은 항목 29개 | 기존 raw의 클래스 경계를 먼저 복원. baseline 분류를 정답으로 가정하지 않음 |
| 고유 옵션 | raw 445행에 `explicitMod`; live JSON 텍스트에 원문 보존 | `explicits` 비어 있지 않은 항목 394개. Tabula Rasa는 빈 배열 | 원문 블록·순서·조건 보존. 없는 옵션을 추정하지 않음 |
| 범위 | live 원문 `(10 — 14) ~ (16 — 20)` 등 보존 | explicit 범위 패턴을 포함한 항목 382개 감지 | 최소/최대 피해의 각각 roll 범위, 단위, 증가/증폭, 기본/추가 수치 구분. 대표값으로 축약 금지 |
| 변형 | raw 카드/행·URL을 추적할 수 있으나 기존 JSON에 변형 ID·내부 ID 필드 없음 | 5항목에 Variant 표기 감지. Grand Spectrum 동일명 3행도 별도 유지 | 원문 내부 식별자·변형 탭이 필요. live와 과거 변형을 합치지 않음 |
| 출처 | href/slug 및 raw hover URL 있음. manifest에 수집 URL·시각·SHA-256 | 항목 `source` 비어 있지 않은 49개는 주로 드롭 출처 문구. DB source_url은 공통 export URL | 드롭 위치와 데이터 출처 URL을 분리. 항목별 원문 위치 추가 |
| 버전 | manifest `snapshot_target=0.5.5`는 수집 목표. live 내용 버전 인증 아님 | 최상위 `version=0.5`, `source=repoe-fork/pob-data PoB export` 보존. DB 각 raw_json에는 최상위 version이 없음 | 파일 manifest 및 원본 최상위 버전을 함께 연결. live는 version_unconfirmed로 취급 |

표의 패턴 개수는 원문에서 특정 표기를 감지한 수다. 의미론적 완전 추출률이 아니다. class가 없거나 배열이 비었다고 게임상 해당 속성이 없음을 의미하지 않는다.

현재 DB의 baseline description은 395행 모두 비어 있다. 따라서 기존 일반 검색/사람용 표만 읽으면 옵션과 조건을 놓칠 수 있다. 원본 `raw_json`에는 목록이 보존돼 있으므로 재수집보다 조회 투영 개선을 먼저 할 수 있다.

## 직접 확인한 사례

- live `/0` 브린핸드의 징표: 이름+목재 곤봉, 요구 레벨 1, 추가 물리 피해의 두 범위, 공격 속도 감소 등이 있다. raw는 requirements와 explicitMod를 구분하나 JSON은 한 문장이다.
- baseline `/items/1` Adonia's Ego: 빈 requirements/implicits와 달리 explicits에 `Requires Level 65`, `Implicits: 2`, 두 부여 스킬이 남아 있다. 자료 부재가 아니라 분류 문제를 포함한다.
- baseline `/items/83` Cursecarver: 다섯 저주 Variant 표기가 원문 explicit 배열에 남는다. `/items/239` Prism Guardian 등에는 과거 버전/Current Variant 표기가 있다. 이를 최신 수치 한 묶음으로 합치지 않는다.
- baseline bases의 Aberrant Sledge 사례는 요구 레벨·힘과 물리 피해 최소/최대·치명타 확률·공격 속도 구조를 보유한다. 고유 `baseType`과 이름이 정확히 같은 base 후보가 389항목에 하나씩 있고, 6항목은 없다. 이름 일치는 후보 근거이며 현재 고유 수치 확정 연결은 아니다.

## 추가 수집이 필요한 범위와 제안

1. **먼저 로컬 원문 복원:** 445행의 이름/베이스·요구·Implicit·고유 옵션을 블록 단위로 추출하고 raw 경로·행·URL·범위 원문을 유지한다. Cultivated 48개는 분류 출현 관계로 보존한다. baseline은 별도 0.5 보충이며 자동 최신값 채움에 쓰지 않는다.
2. **읽기 전용 고유 조회:** 기존 검색 CLI를 확장해 한국어/영문 후보, 원문 필드, 미확보/해석 미지원, 동일명 변형을 표시한다. 기존 DB 병합은 별도 범위로 둔다.
3. **로컬로 없는 상세 근거의 대표 수집 검증:** 기본 물리/원소 피해·공속·치명타, 방어도·회피·보호막 등의 상세 수치, 내부 ID, 베이스 링크, 변형 탭, roll·Quality 조건을 대표 무기/방어구/장신구/동일명 변형에서 확인한다. raw 목록의 `Poe_Data_UniqueItems_hover` URL은 수집 후보이지 상세 내용 확보 증거가 아니다.
4. 대표 검증 후에만 상세 전수 수집 범위를 확정한다. 원본 HTML·요청/최종 URL·시각·상태·SHA-256을 별도 디렉터리에 저장하고 버전 인증 전에는 `version_unconfirmed`를 유지한다. 이번 작업에서는 수집하지 않았다.

버전 인증, 항목/베이스/변형 확정 연결과 인게임 적용 검증은 별도 미완료 항목이다. 다음 구현의 목표는 전체 완성 선언이 아니라 **기존 원문 기반 고유 필드 조회와 공백 표시**다.

## 재현과 보존

프로젝트 루트에서:

```powershell
& 'C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -X utf8 scripts/audit_unique_inventory.py
```

실제 종료 코드 0. [필드별 개수·DB 대조·출처 정보](inventory.json), [raw 카드/행/블록 근거](raw_rows.json)에 재집계 결과를 저장했다. DB는 `mode=ro`로 열었다. raw·derived·DB 본체·collections의 1,904개 보호 파일은 전후 SHA-256이 같으며 [작업 전](protected_before.json)과 [작업 후](protected_after.json)를 보존했다. SQLite 임시 sidecar는 해시 대상에서 제외했다.

live 목록 수집 시각은 2026-09-08T04:55:28.942837+00:00, baseline 고유 JSON은 2026-09-08T04:55:00.496302+00:00이다. 이 시각은 게임 버전 인증 시각이 아니다.
