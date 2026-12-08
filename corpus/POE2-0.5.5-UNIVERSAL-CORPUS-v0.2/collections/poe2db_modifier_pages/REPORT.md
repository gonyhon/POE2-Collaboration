# Modifiers 78개 후보 원문 수집 보고

**AUDITED_PARTIAL · 완료 범위: 혼합 ID 진단 수정 검증 후, 기존 78개 후보의 원문·manifest 확보.** 전체 정규화·조회 통합·운영 DB 병합은 하지 않았다.

## 혼합 ID 수정과 수집 전 검증

정상 id_string_match가 존재하면 추가 동명 행 검사를 건너뛰던 분기를 수정했다. 반대 언어·같은 category·같은 제작 아이템 경로 안에서 별도로 검사한다. 기존 정상 관계는 그대로 두고, 다른 명시 ID 또는 행 내부 충돌은 관계에 넣지 않고 진단한다. 양쪽 행·ID·Code/query 근거·출처 위치를 남겼다. 이름 충돌 진단은 두 행이 같은 게임 mod여야 한다는 주장이 아니다.

수정 전 CorruptionIncreasedMana1 정상 대응과 DifferentExplicitId 추가 행이 공존하는 격리 입력은 정상 관계 1개·불일치 진단 0개였다. 수정 후에는 정상 관계를 유지하면서 불일치를 진단한다. 행 순서를 뒤집어도 동일한 ID 쌍·관계 cardinality가 남으며, 위치 기록만 달라진다. 다른 category/아이템 경로의 행은 진단에 섞이지 않는다.

**수집 전에 기존 10개 + 집중 7개 = 17개 테스트 PASS**, 각 테스트 명령 및 임시 정규화 명령 종료 코드 0. 정상 ID 대응, ID 없는 Name 후보, Code/query 불일치, 행 내부 충돌, 복수 후보도 유지했다. [실제 실행 기록](../../research/modifier_normalization_pilot/mixed_id_review/execution.json) · [수정 전 재현](../../research/modifier_normalization_pilot/mixed_id_review/before_reproduction.json).

현재 저장 자료를 임시 경로로 재생성하면 **명시 ID 불일치 진단 40개가 추가**된다. 예를 들어 같은 Lesser_Essence_of_the_Infinite 경로에 Dexterity2·Strength2·Intelligence2 Code가 나타난다. 같은 제작 아이템 이름 아래 서로 다른 효과 ID가 존재한다는 진단이며 오류 있는 게임 데이터라는 뜻은 아니다. 진단은 방향과 출처 행별로 기록하므로 40개를 고유 mod 수로 읽으면 안 된다.

달라지는 필드는 `unresolved`와 `counts.unresolved.link_unconfirmed`(713→753)뿐이다. 총 진단은 969→1,009개다. 원문 행·정상 관계·다른 필드는 동일하다. 기존 pilot.json·unresolved.json은 덮어쓰지 않았다. [추가 진단 전체와 변경 필드](../../research/modifier_normalization_pilot/mixed_id_review/current_input_delta.json) · [임시 재생성 해시 비교](../../research/modifier_normalization_pilot/mixed_id_review/validation.json).

초기 회귀 실행은 과거 산출물과 완전 동일해야 한다는 검사에서 종료 코드 1이었다. 의도된 진단 추가만 허용하고 원문·관계·기존 진단·다른 집계의 보존을 검사하도록 해당 테스트를 조정한 후 통과했다. 초기 결과도 `mixed_id_review/initial_execution.json`에 보존했다.

## 후보 및 수집 결과

`research/modifier_source_probe/candidates.json`의 URL 78개를 저장 Modifiers HTML의 실제 `#ModifiersCalc` 링크 집합과 다시 비교하여 일치함을 확인했다. 후보 파일을 수정하지 않았다. 원래 링크·앵커·출처 정보는 각 manifest record에 남겼다.

| 구분 | 실제 결과 |
|---|---:|
| 후보 | 78 |
| 신규 요청·응답 저장 | 77 |
| 기존 저장본 재사용 | 1 (Rings) |
| HTTP 200 | 78 |
| 내장 데이터 구조 확인 | 78 |
| 접근 실패 | 0 |
| 응답 이상·요청 실패 | 0 |
| 미처리 | 0 |
| 저장 원문 | 78파일 / 36,832,248바이트 |

신규 수집 시각은 **2026-09-14T12:19:40.333079+00:00–12:21:35.526859+00:00**이다. 재사용한 Rings는 원래 **2026-09-12T13:16:07.864512+00:00** 시각과 SHA-256을 유지했다. 새 collection의 원문 사본과 기존 원문의 해시가 같음을 검사했다.

요청은 최소 1.5초 간격으로 순차 실행했다. 후보 밖 페이지·언어 전환 페이지·CDN hover는 요청하지 않았다. 후보 밖으로 향하는 리디렉션도 따라가지 않도록 구현했다. 이번 실행에서는 HTTP 실패나 차단이 없었다. 모든 데이터는 `version_unconfirmed`이며 현재 게임 버전 인증을 의미하지 않는다.

HTTP 성공과 데이터 구조 확인은 별도 필드다. 구조 확인은 PoE2DB 제목, 실제 ModsView JSON, baseitem 객체와 category 배열 존재 검사다. 전체 mod 행의 정확성·한국어 문구 대응·효과·버전 동일성을 검증한 것은 아니다. 이 단계의 JSON 파싱은 원문 유효성 검사일 뿐 전체 정규화 산출물을 만들지 않는다.

## 명령·검증 결과

프로젝트 루트 PowerShell에서 실행했다.

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/test_modifier_pilot.py
& $python -X utf8 -B scripts/test_modifier_pilot_review.py
& $python -X utf8 -B scripts/normalize_modifier_pilot.py --output-dir <임시 경로>
& $python -X utf8 -B scripts/collect_modifier_pages.py --delay 1.5
& $python -X utf8 -B scripts/test_collect_modifier_pages.py
& $python -X utf8 -B scripts/collect_modifier_pages.py --verify-only
& $python -X utf8 -B scripts/collect_modifier_pages.py --delay 1.5
```

최종 명령들은 **종료 코드 0**. 마지막 수집기 실행은 완료 후 재개 검사이며 추가 요청 없이 manifest가 바이트 단위로 동일했다. 수집기 집중 테스트 **4개 PASS**: 저장 링크와 후보 대응, HTTP 성공/유효 데이터 구분, 미처리→재사용→재개, 후보 밖 리디렉션 차단. 테스트 중 실제 웹 요청은 하지 않았다. 혼합 ID 관련 17개를 합쳐 **21개 테스트 PASS**다.

실제 임시 경로·명령·출력은 혼합 ID 실행 기록 및 [수집/검증 실행 기록](execution.json)에 있다. [validation.json](validation.json)은 후보별 상태와 저장 바이트/SHA-256 검증 결과다. 각 응답의 URL·시각·상태·해시는 [manifest.json](manifest.json)을 참조한다.

## 기존 원본 보존

원래 `research/modifier_normalization_pilot/protected_before.json` 기준 **4,115개 파일 SHA-256 전후 동일**. 기준 파일을 재설정하거나 덮어쓰지 않았다. 별도로 기존 pilot.json·unresolved.json도 작업 전 해시와 일치함을 확인했다. [preservation.json](preservation.json)에 원래 기준 파일 해시·검사 수·불일치 0개·재개 검사 결과를 기록했다.

원본 raw·조사 원문/evidence/manifest·기존 collection·DB·조회 산출물은 수정하지 않았다. 수정한 것은 진단 코드·관련 테스트·파일럿 보고/스키마·STATUS이고, 신규 수집기·테스트와 별도 collection·검증 기록을 추가했다.

## 정규화 전 남은 공백

- 이 collection은 한국어 후보 원문 범위다. 언어 링크만 보존했으며 영어 페이지나 CDN hover를 전수 확보하지 않았다.
- class URL의 세부 유형과 baseitem의 상위 href가 다르거나 href가 없는 구조가 있다. 예를 들어 Body_Armours_str의 baseitem href는 Body_Armours다. URL·class/attribute 맥락을 함께 해석해야 하며 href 하나로 세부 유형을 합치면 안 된다.
- category별 Name 의미, Code/query/Metadata 대응, ID 부재·충돌·복수 후보·일반/Bonded 등은 다음 정규화에서 행별로 검증해야 한다.
- parser 미지원은 원문 수집 실패와 구분하도록 구현했다. 이번 78페이지 구조 검사는 통과했지만 앞으로 모든 JS 구문을 지원한다는 뜻은 아니다.
- 버전 인증, 한국어 문장별 stat 연결, augment 원시 수치, 인게임 적용·효과 검증은 미완료다. 가중치를 확률로 계산하지 않았다.

이번 완료는 **혼합 ID 진단 수정 및 78개 후보 원문 수집**이며, 정규화·조회 통합·운영 DB 병합 완료가 아니다. 전체 상태는 AUDITED_PARTIAL이다.
