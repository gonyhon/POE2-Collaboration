# Abyssal Lich 저장 링크 보강 보고

**저장 부모 Abyssal Lich 링크 보강 단계 마감**. 아래 구현·수정 당시의 자체 검증 및 검토 대기 기록은 이력으로 보존한다. 최신 마감 출처와 제한은 다음 절에 구분한다.

## 저장 부모 링크 보강 마감과 독립 재검토 출처

2026-09-18 **사용자 전달 독립 재검토 판정**: 원문 식별 근거 부재 처리 결함 해소, 이번 재검토 범위에서 새 필수 결함 없음. 이전 독립 검토 결과와 합쳐 저장 부모의 **16 URL 확보 범위에 한정하여 링크 보강 단계 마감**을 기록한다. 이전 검토 전체를 이번에 새로 수행하거나 직접 재확인했다는 뜻은 아니다.

지정 증거 `C:/Users/gonyh/AppData/Local/Temp/source_evidence_review_0p54vj15`에 접근해 `execution.json`의 동일 Store CLI 12회 exit 0·PASS 및 정상 6검색 목록, `focused_tests.json`의 19테스트 exit 0, `preservation.json`의 5,107파일 추가/삭제/변경 없음 기록을 직접 읽었다. 해당 스크립트나 테스트를 이번에 재실행하지 않았다. 결함 해소·새 필수 결함 없음이라는 종합 판정의 출처는 사용자 전달 독립 검토이며, 이번 작업에서 직접 확인한 범위는 저장 기록 열람과 복사 무결성이다.

하위 디렉터리를 포함한 **36파일**을 [별도 증거 경로](../../research/character_lookup_review/source_evidence_review_0p54vj15/)에 바이트 그대로 복사했다. [파일별 원래 경로·보존 경로·바이트·SHA-256·복사 UTC 시각](../character_system/passive_followup/review_provenance.json)을 제공한다. 복사 전후 바이트 일치 확인은 exit 0이다. 과거 결함 발견·수정·검토 증거와 보호 기준은 덮어쓰지 않았다.

공식 미대응 **5표현**, 표현/팝업 귀속 미확정 **6페이지**는 그대로 유지한다. 버전·효과 동일성·게임 동작 및 전체 전직 수집 완료로 확대하지 않는다. **AUDITED_PARTIAL 유지**. [후속 패시브 트리 범위 조사](../character_system/PASSIVE_FOLLOWUP.md)는 제안 문서이며 구현 방향 확정이나 기능 구현을 포함하지 않는다.

전체 상태는 **AUDITED_PARTIAL**이다. 기존 Character 저장 자료 조회 마감은 사용자 전달 독립 재검토 결과에 따른 별도 단계이며, 이번 보강의 자체 구현·검증과 구분한다. [마감과 외부 검토 증거 출처](../character_lookup/REPORT.md#저장-자료-조회-단계-마감과-독립-재검토-출처)를 참조한다.

## 후보 재계산과 수집

저장 Abyssal Lich 클래스 HTML `collections/poe2db_ascendancy_details/html/0e0c2c1f5957ab3e09be.html`의 실제 `a.PassiveSkills`를 독립 HTMLParser로 추출했다. **앵커 16개·서로 다른 URL 16개**, 기존 212페이지 manifest의 요청/최종 URL 집합에 없는 URL은 **10개**다. 과거 followup의 10 URL 집합과 일치했으며 숫자를 검사 기대값으로 고정하지 않았다.

[candidates.json](../../collections/poe2db_abyssal_supplement/candidates.json)에 원문 href·해석 URL·링크 문구·문자 위치·HTML·기존 수집 여부·원래 출처 정보를 보존했다. 후보는 이름으로 생성하지 않았다.

| 재확인한 미수집 URL (`https://poe2db.tw/kr/` 아래) | 저장 표 | 공식 문자열 일치 / 대응 없음 |
|---|---:|---:|
| Necromancer | 1 | 1 / 0 |
| Curse_Area | 5 | 5 / 0 |
| Minion_Duration | 5 | 5 / 0 |
| Minion_Reservation_Efficiency | 1 | 1 / 0 |
| Life | 5 | 4 / 1 |
| Energy_Shield | 5 | 1 / 4 |
| Energy_Shield_if_Consumed_Power_Charge | 5 | 5 / 0 |
| Umbral_Well | 1 | 1 / 0 |
| Unwilling_Offering | 1 | 1 / 0 |
| Steward_of_Kulemak | 1 | 1 / 0 |

**신규 10페이지 모두 HTTP 200·상세 속성 표 확인**. 요청 10회, 재시도 0회, 실패·미처리·리다이렉트·중복 최종 URL 0개다. 접근 통제 우회 없이 1.2초 간격의 순차 요청으로 수집했다. UTC 수집 시각은 `2026-09-17T18:11:21.444529+00:00`부터 `2026-09-17T18:11:38.280791+00:00`다. 재개 실행은 저장 응답 10개를 검증·재사용하고 **신규 요청 0회**였다. [manifest](../../collections/poe2db_abyssal_supplement/manifest.json) · [실행 이력](../../collections/poe2db_abyssal_supplement/runs.json).

기존 Abyssal Lich 부모 HTML 수집 시각 `2026-09-17T15:35:48.732916+00:00` 및 이전 212페이지 snapshot을 새 시각으로 바꾸지 않았다. 새 자료도 **version_unconfirmed**다. 페이지 최신성, 0.5.5 동일성 또는 게임 동작은 인증하지 않는다.

## 정규화·관계 단위

| 단위 | 수 |
|---|---:|
| 보강 출처 행 / 페이지 | 10 / 10 |
| 식별 표 표현 / 공식 연결 후보 레코드 | 30 / 30 |
| 팝업 전체 | 34 |
| ascendancyPassivePopup 본 팝업 / 그 밖 팝업 | 12 / 22 |
| implicitMod 전체 | 894 |
| 본 팝업 implicitMod / 별도 팝업 implicitMod / page_context implicitMod | 15 / 22 / 857 |
| explicitMod·qualityMod | 2,069 (모두 page_context) |
| id_hash_match / official_target_not_found | 25 / 5 |
| 서로 다른 공식 후보 대상 | 25 (nodes 19, skillOverrides 6) |
| 기존 한국어 상세 대비 추가 연결된 공식 대상 | 25 |
| 새로 생성·복구한 공식 레코드 | 0 |

페이지·표현·효과 블록 수는 신규 게임 노드 수가 아니다. 특히 일반 이름 URL에는 일반 패시브와 여러 전직 표현, 긴 페이지 목록이 함께 있다. **페이지 맥락의 2,926개 효과 블록을 Abyssal Lich 본 효과로 취급하지 않는다.** 소속은 공식 ascendancyId·override 소유 근거만 사용하며 부모 페이지 링크가 있다는 이유로 모든 대상을 Abyssal Lich 소속으로 만들지 않는다.

공식에 대응 없는 표는 `AscendancyWitch2Small3 / 7656`, `energy_shield2_ / 60013`, `energy_shield5 / 38558`, `energy_shield6_ / 40959`, `energy_shield8 / 18549`다. 저장 공식 commit의 nodes·skillOverrides에서 ID/skill 문자열로 대응하지 않는다는 뜻이다. 삭제/패치 변경을 확정하거나 공식 미해결 참조를 복구하지 않았다.

표 1개·본 팝업 1개인 4페이지와 그 외 **6페이지의 표현↔팝업 연결 미확정**을 구분한다. 복수 표현 페이지는 페이지 후보 목록을 유지하고 이름/순서로 하나를 고르지 않는다. 기존 스키마의 비본 팝업 역할은 CSS 문서 분류이며 passivePopup의 게임상 소속/개별 표 귀속이 아니다. [스키마와 미해석 상태](SCHEMA.md) · [별도 정규화](../../derived/abyssal_supplement/INDEX.md).

## 조회 연결

기존 `--character`가 기존 정규화와 보강 정규화를 메모리에서 함께 읽는다. 같은 공식 대상은 기존 공식 record_id로 반환하며 URL이 다르다는 이유로 새 공식 노드를 생성하지 않는다. 로컬 ID 충돌은 덮어쓰기 대신 오류로 거부한다. 각 페이지의 source.collection_id·수집 시각·원문/manifest/정규화 경로를 보존한다.

복수 표현 페이지의 본 효과는 `unbound_main_effects`에 연결 미확정 후보로 표시하고 `main_effects`에 개별 노드 효과처럼 배정하지 않는다. 추가 팝업·추가 효과·page_context는 별도 영역이며 표시 제한에서 전체·표시·생략 수와 full_source를 제공한다. 정확한 표 ID·명시 ID/hash 검색은 그 표의 공식 후보만 사용한다. 대응 없는 표는 페이지 원문으로 반환한다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/search_corpus.py '네크로맨서' --character --json
& $python -X utf8 -B scripts/search_corpus.py 'https://poe2db.tw/kr/Curse_Area' --character --character-extra-limit 1
& $python -X utf8 -B scripts/search_corpus.py '/skillOverrides/41162' --character --json
& $python -X utf8 -B scripts/search_corpus.py 'AscendancyWitch2Small3' --character --json
```

Necromancer는 원문에 효과 블록이 없는 시작점이며 이를 누락 오류로 만들지 않는다. Curse Area는 5개 표의 일반/전직 후보가 함께 있고 효과 귀속은 미확정이다. Umbral Well은 `/skillOverrides/41162`로 별도 대체 공간을 유지하며 override를 적용한 트리로 표현하지 않는다. [실제 Necromancer JSON](necromancer.json) · [Curse Area Markdown](curse_area.md) · [Umbral Well JSON](umbral_well.json).

## 실행·검증 범위

```powershell
& $python -X utf8 -B scripts/abyssal_supplement.py prepare
& $python -X utf8 -B scripts/abyssal_supplement.py collect
& $python -X utf8 -B scripts/abyssal_supplement.py normalize
& $python -X utf8 -B scripts/abyssal_supplement.py collect
& $python -X utf8 -B scripts/audit_abyssal_supplement.py
```

첫 네 작업은 exit 0이며 `collect` 재실행의 요청 0회를 확인했다. 준비 단계에서 독립 검토 34파일을 원본과 바이트/해시 대조하여 복사했다. 저장 응답 전체 바이트·SHA-256, 후보/manifest/정규화 출처 연결, 보강 HTML 재조립, 효과·참조 완전성과 공식 ID/hash 후보를 확인한다. 원문 효과가 없는 표현도 정상 처리한다.

보강 대상의 이름·URL·출처 행 ID·효과 또는 팝업 ID·확인된 공식 ID/pointer 검색과 Markdown/JSON의 출처·시각·상태 전달을 검사한다. 효과 삭제와 공식 연결 변조 격리 사례도 거부한다. 기존 Character 대표/효과 완전성/동일 Store 회귀를 실행하며 전체 Corpus 감사나 전수 ID 검색을 반복하지 않는다.

첫 보강 감사는 모든 페이지에 효과가 있다고 가정한 테스트 fixture에서 StopIteration/exit 1이었다. 정상 무효과 페이지는 팝업·표 ID로 검사하도록 고쳤고 생산 검증을 완화하지 않았다. [최초 기록](initial_validation.json). [보강 검사 결과](validation.json) · [실제 CLI/회귀 명령·종료 코드](execution.json).

이후 대용량 페이지의 반복 선형 탐색이 누적되는 실행을 중단하고, 조회의 검색 근거 중복 확인을 set으로, 원문 노드 탐색을 위치 색인으로 바꿨다. 판정·순서·입력 재구성 정책은 유지하며 원문 검증을 생략하지 않는다. [중단 기록](interrupted_validation.json)을 보존하고 변경 코드로 검사를 다시 실행했다. 전체 Corpus나 전수 ID 감사로 범위를 확대하지 않았다.

최종 검증 결과:

- 보강 **10페이지** HTML 바이트 재조립·효과/참조 완전성·표의 ID/hash 공식 후보 검증 PASS. 응답 10파일의 바이트/SHA-256도 manifest와 일치한다.
- 보강 대상 검색 **60건 PASS**. 별도로 공식 미대응 ID 5개, 누락 효과/잘못된 공식 연결의 손상 거부 및 복원을 확인했다.
- 대표 Markdown/JSON **6 CLI 실행 모두 exit 0**, 반환 원문·출처·시각·버전/연결 상태 확인.
- 기존 Character 대표 **6개**, 효과 완전성 **5개**, 동일 Store **3개**, 합계 **14개 테스트 PASS / 각각 exit 0**. 정상 결과 6개 비교도 동일 Store 회귀에 포함된다. 효과 회귀의 격리 CLI 12회는 [별도 실행 기록](regression_cli/cli_execution.json)에 있다.
- 최종 `audit_abyssal_supplement.py` **PASS / exit 0**. 기존 보호 대상 **4,921파일 변경 0개**, 복사된 독립 검토 증거 **34파일 해시 일치**([증거 보존 검사](review_preservation.json)). [수집·정규화 실제 실행 요약](collection_execution.json)도 제공한다.

## 변경·보존·남은 공백

변경한 기존 코드는 `character_lookup.py`와 `normalize_ascendancy_details.py`다. 후자는 입력/collection 경로를 인자로 받을 수 있게 했으며 기존 정규화를 재생성하지 않았다. 추가 코드는 `abyssal_supplement.py`, `audit_abyssal_supplement.py`다. 문서는 STATUS.md·Character 사용법/보고서 및 별도 보강 보고서/스키마를 갱신한다. 새 collection·derived·외부 검토 증거·보강 검증 증거는 별도 경로다.

기존 212페이지 원문·manifest·정규화, raw·baseline·운영 DB·과거 조회/검증 산출물과 보호 기준을 유지한다. [보호 대상 4,921파일의 작업 전 해시](preservation_before.json) · [작업 후 비교](preservation.json). 과거 followup의 10개 미수집 기록도 당시 증거로 보존한다.

이번 10 URL의 저장 확보와 기존 조회 연결은 전체 전직 자료 전수 확보를 뜻하지 않는다. 5개 공식 미대응 표, 6페이지의 표현/팝업 귀속, 영어·hover 미수집, 일반 passivePopup 세부 대응, 효과/버전 동일성·게임 동작 검증은 후속 확인 사항이다. 추가 페이지 10개와 기존 공식 대상의 추가 한국어 연결 25개를 구분한다.

[보강 후 URL 대조](coverage_after.json)에서는 저장 부모 HTML의 **16 URL 모두** 기존 또는 보강 collection에서 상세 구조가 확보됐고, 이 집합 안의 미확보 URL은 0개다. 이는 저장 부모 페이지의 링크 범위에 한정하며 현재 live나 전체 전직 전수를 뜻하지 않는다.

## 정확한 표 검색의 연결 검증 우회 수정

현재 상태는 **연결 검증 우회 수정 완료·독립 재검토 대기**, 전체 **AUDITED_PARTIAL**이다. 이번 자체 검증을 독립 재검토 통과로 기록하지 않으며 보강 단계 마감은 재검토 후 판단한다.

### 원인과 수정 전후

기존 정확한 표 검색은 저장 연결의 후보 `record_id`로 반환 대상을 먼저 선택했다. 이후 해당 대상에 연결된 페이지들만 검사해, 검색을 발생시킨 Necromancer 페이지가 제외될 수 있었다. 유효한 다른 공식 record_id라고 해도 이 표의 연결 근거가 되지는 않는다.

동일 Store의 `ko["official_links"]`에서 `1d53c9402972e0b5:table:25291` 후보의 record_id만 `/nodes/23710`에서 `/nodes/60634`로 변경하고 pointer는 유지했다. 내부 색인은 직접 변경하지 않았다.

| 단계 | 상태 | 반환 공식 pointer | 진단 |
|---|---|---|---|
| 수정 전 정상 | linked | /nodes/23710 | 0 |
| 수정 전 변조 | linked | /nodes/60634 (잘못된 Colossal Capacity) | 0 |
| 수정 전 입력 복원 | linked | /nodes/23710 | 0 |
| 수정 후 동일 변조 | linked_with_errors | /nodes/23710 | 검색 근거 페이지 오류 1 |
| 수정 후 입력 복원 | linked | /nodes/23710 | 0 |

수정 후 반환 후보는 저장 HTML의 해당 표 위치·ID·PassiveSkillsHash와 고정 공식 원본의 별도 식별 공간을 비교하여 산출한다. 저장 후보의 record_id나 pointer를 선택 근거로 신뢰하지 않는다. 검색 근거 페이지와 표현 ID를 반환 선택·필터 판정 이후의 검증 및 진단까지 전달한다. 기존 원문 대조 검증이 후보 전체를 검사하므로 record_id와 pointer를 함께 다른 유효 대상으로 바꿔도 탐지한다. 복수 후보는 유지한다.

손상된 한국어 상세는 `poe2db=[]`, `poe2db_availability=link_validation_failed`로 제외한다. 원문에서 독립적으로 확인한 공식 Necromancer는 유지하지만 변조된 Colossal Capacity는 반환하지 않는다. 저장 연결을 수정하거나 복구하지 않는다. 독립적인 정상 결과가 없으면 `link_validation_failed`이며, 필터 밖 오류는 제외하고 필터 안 오류는 `limit=0/1`, `extra=0`에도 남긴다.

실제 반환 객체와 동일 Store를 사용한 CLI 진입점의 Markdown/JSON을 [수정 전](origin_validation/before.json), [수정 후](origin_validation/after.json)에 보존했다. CLI 출력은 같은 디렉터리의 `before_*`·`after_*` 파일, 인자·종료 코드는 [수정 전 CLI](origin_validation/before_cli.json)와 [수정 후 CLI](origin_validation/after_cli.json)에 있다. 정상·변조·복원 각각 Markdown/JSON을 확인했으며 정상 CLI 처리의 exit 0 정책은 유지한다.

최초 재현 실행은 테스트의 입력 복원 helper가 행을 비운 뒤 같은 ID로 다시 찾으면서 실패(exit 1)했다. [최초 기록](origin_validation/initial_reproduction.json)과 당시 출력은 보존했다. 같은 딕셔너리 참조에 원래 입력을 복원하도록 테스트를 고친 뒤 수정 전 재현을 완료했다. 생산 검증이나 보호 해시 기준을 완화하지 않았다.

### 실행과 검증 범위

프로젝트 루트 PowerShell에서 사용한 Python 및 명령:

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/test_character_origin_validation.py before
& $python -X utf8 -B scripts/audit_character_origin_validation.py
```

`before`는 수정 전 증거 생성 명령으로, 기존 증거가 있으면 덮어쓰지 않도록 거부한다. 현재 코드의 재검사는 두 번째 명령을 사용한다. 실행기는 `after` 재현, 신규 집중 테스트와 기존 Character·효과 완전성·동일 Store 테스트만 실행한다. 각 실제 명령·stdout·stderr·종료 코드는 [execution.json](origin_validation/execution.json)에 저장한다.

신규 검사는 동일 Store 실제 입력의 record_id 단독·pointer 단독·동시 변조와 매번 복원, 정확한 표 ID·명시 ID·hash, 공식 관계에 따른 Witch/Warrior 필터, 표시 제한, Markdown/JSON 상태·대상·검색 근거 페이지 진단을 검사한다. 공식 미대응 표현에 가짜 후보를 넣은 경우, nodes/skillOverrides 복수 후보, 복수 표현의 본 효과 귀속 미확정도 포함한다. 기존 효과 완전성의 CLI 격리 증거는 과거 파일을 덮어쓰지 않고 `origin_validation/effect_cli/`에 저장한다.

최종 실행 결과: 신규 집중 **3개**, 기존 Character **6개**, 효과 완전성 **5개**, 동일 Store **3개**, 합계 **17개 테스트 PASS**, 각 테스트 명령과 실행기 모두 **exit 0**. 수정 전후의 정상·변조·복원 CLI Markdown/JSON **12회 모두 exit 0**이며 종료 코드뿐 아니라 반환 대상·상태·상세 제외·진단 본문을 확인했다. 효과 완전성의 별도 격리 CLI **12회**도 기존 회귀에 포함된다. 정상 출력 6개 동일성 검사는 기존 동일 Store 테스트에서 통과했다. 보호 대상 **5,009파일 변경 0개 / PASS**다.

### 변경과 보존

기존 변경 파일은 `scripts/character_lookup.py`, `STATUS.md`, 이 보고서다. 신규 코드는 `scripts/test_character_origin_validation.py`, `scripts/audit_character_origin_validation.py`이며 이번 재현·실행·보호 증거는 `docs/abyssal_supplement/origin_validation/`에 별도로 보존한다.

[작업 전 보호 해시](origin_validation/preservation_before.json)를 재설정하지 않고 [작업 후 비교](origin_validation/preservation.json)로 검사한다. 원본·collection·정규화·공식 데이터·DB·과거 증거는 보호 대상이다. 웹 요청, 수집, 정규화 재생성, 전체 수집 감사 및 전수 ID 검색은 하지 않았다. 기존 효과/버전 동일성·인게임 검증과 표현 귀속 미확정은 그대로 남는다.

## 원문 식별 근거 부재 처리 수정

상태는 **원문 식별 근거 부재 처리 수정 완료·독립 재검토 대기**다. 자체 검증을 독립 검토 통과로 해석하지 않으며 보강 마감은 보류한다. 전체 **AUDITED_PARTIAL**을 유지한다.

### 재현과 원인

외부 임시 디렉터리에 Necromancer HTML 사본을 만들고 `1d53c9402972e0b5:table:25291`의 ID·PassiveSkillsHash 라벨만 다른 문자열로 바꿨다. 메모리 페이지의 local_path·bytes·sha256을 실제 임시 파일로 갱신하고 저장 표현과 공식 연결 후보는 유지했다. 프로젝트 원본과 내부 색인은 수정하지 않았다.

동일 Store에서 정상→손상→복원 순서로 실제 CLI 진입점의 Markdown/JSON을 저장했다. 수정 전 손상 결과는 `linked_with_errors`이면서 `/nodes/23710`을 계속 반환했다. `tables_from_html()`은 식별 라벨이 있는 표만 반환하는데, 이 목록이 비면 색인 구성에서 저장 표현 ID/hash를 공식 라우팅에 대신 사용했다. 정확한 표 선택에서 원문 표를 찾지 못한 경우 기존 페이지 후보가 남는 두 번째 경로도 있었다.

수정 후 같은 정확한 표 검색은 `link_validation_failed`, `results=[]`이며 진단에 페이지 ID·표현 ID·원문 식별 라벨 부재가 남는다. 원문 표 위치 자체를 찾지 못하는 격리 사례는 별도 이유로 실패한다. 원문 복원 후에는 정상 `linked`와 `/nodes/23710`으로 돌아온다. 정상 미대응 표현은 원문 근거가 있지만 공식 후보가 없는 경우이므로 계속 정상 페이지 결과로 처리한다.

수정 전 실제 CLI 출력: [정상 JSON](source_evidence/before_normal.json), [손상 JSON](source_evidence/before_damaged.json), [손상 Markdown](source_evidence/before_damaged.md), [복원 JSON](source_evidence/before_restored.json). 수정 후 [손상 JSON](source_evidence/after_damaged.json)·[Markdown](source_evidence/after_damaged.md), [각 단계 반환 객체](source_evidence/after.json)를 제공한다. [수정 전 CLI 인자/exit](source_evidence/before_cli.json)·[수정 후 CLI 인자/exit](source_evidence/after_cli.json)는 모두 정상 CLI 정책인 exit 0이다.

### 수정 방식과 필터 정책

저장 표현의 ID/hash를 검색 발견용으로 색인하되 공식 후보는 원문 표의 실제 식별값에서만 산출한다. 저장 연결·표현은 검사해야 할 원문 위치를 찾는 데만 사용한다. 원문 표 확인에 실패하면 저장 필드나 후보로 돌아가지 않는다. ID와 hash가 모두 있어야 한다는 조건은 추가하지 않았으며 비어 있지 않은 유효 원문 근거와 기존 식별 공간·복수 후보 정책을 유지한다.

원문 확인 실패 페이지는 정상 상세와 `matched_local_records`에서 제외한다. 소속도 확인할 수 없으므로 Witch/Warrior 등 필터로 통과·제외를 단정하지 않고 `filter_scope=unconfirmed` 및 판정 불가 이유를 진단한다. 이것은 확인된 필터 밖 오류를 제외하는 기존 정책과 다르며, 소속을 확인하지 못한 실패를 필터 제외로 숨기지 않는 정책이다. 진단은 `limit=0/1`, `extra=0`과 무관하다.

명시 ID/hash 검색에 공식 레코드 자체의 독립적인 정확 일치 근거가 있으면 해당 공식 결과는 유지하고 손상 페이지 진단과 함께 `linked_with_errors`로 표시한다. 공식 pointer 자체의 유효 검색도 유지한다. 정확한 표 ID만으로는 이런 독립 근거가 없으므로 공식 대상을 반환하지 않는다. 저장 연결은 조용히 복구하거나 변경하지 않는다.

### 실행·검증·보존

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/test_character_source_evidence.py before
& $python -X utf8 -B scripts/test_character_source_evidence.py audit
```

`before`는 수정 전 증거가 이미 있으면 재실행을 거부한다. 현재 코드 검증은 `audit`를 사용한다. 신규 검사에는 동일 Store의 실제 입력·임시 HTML 변경, 라벨 부재/표 위치 부재, 복원, 명시 ID/hash와 공식 pointer의 독립 근거, 필터·표시 제한, 정상 hash-only 및 공식 미대응을 포함한다. 기존 record_id 단독·pointer 단독·동시 변조/복원과 복수 식별 공간, Character 대표, 효과 완전성, 동일 Store 정상 출력 검사는 해당 기존 테스트를 그대로 사용한다. 전체 수집·정규화·원문 전수 감사는 실행하지 않는다.

최초 집중 실행은 정상 반환 객체가 메모리 source 딕셔너리를 공유한 상태에서 fixture가 이를 변경하여 복원 비교에 실패(exit 1)했다. [실패 기록](source_evidence/initial_execution.json)을 보존하고 테스트 기대값을 조회 직후 deep copy하도록 수정했다. 생산 검증을 완화하지 않았다. 수정 전 `before.json`의 정상 단계 source 메타데이터도 같은 공유 참조 영향을 받았으므로 정확한 시점의 증거는 즉시 직렬화한 `before_normal.json`을 사용한다. 과거 파일은 덮어쓰지 않았다. 수정 후 각 단계 객체는 즉시 복사하여 기록한다.

변경한 기존 파일은 `scripts/character_lookup.py`, `STATUS.md`, 이 보고서다. 새 코드 `scripts/test_character_source_evidence.py`와 새 증거 `docs/abyssal_supplement/source_evidence/`를 추가했다. 실제 하위 명령·본문·종료 코드는 [execution.json](source_evidence/execution.json), 기존 보호 기준을 포함한 이번 [작업 전 해시](source_evidence/preservation_before.json)와 [작업 후 비교](source_evidence/preservation.json)를 제공한다. 과거 검증 증거·raw·collection·정규화·공식 데이터·DB는 보존하고 웹 요청이나 재수집을 하지 않았다.

최종 자체 검증 결과: 신규 집중 **2개**, 기존 후보 변조 **3개**, Character 대표 **6개**, 효과 완전성 **5개**, 동일 Store **3개**, 합계 **19개 PASS**. 각 명령 및 `audit` 실행기 **exit 0**이다. 같은 Store의 수정 전후 실제 CLI Markdown/JSON **12회 exit 0**, 정상 출력 6개 동일성, 기존 효과 격리 CLI 12회도 확인했다. 반환 대상·진단·상태·상세 제외를 검사했으며 단순 종료 코드만으로 통과시키지 않았다. 보호 대상 **5,048파일 변경 0개 / PASS**다. 기존 기준과 이전 검토 증거도 이 보호 범위에 포함한다. 독립 재검토, 효과/버전 동일성 및 인게임 검증은 이번 자체 PASS와 별개다.
