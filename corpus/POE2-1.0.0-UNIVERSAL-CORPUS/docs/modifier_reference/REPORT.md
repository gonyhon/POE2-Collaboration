# Modifiers 정규화·읽기 전용 조회 완료 보고

**완료 범위: 저장 자료 기반 조회. AUDITED_PARTIAL 유지.** 웹 수집·운영 DB 수정·기존 젬/고유 산출물 재생성을 하지 않았다.

## 보존과 복원 결과

| 대상 | 별도 정규화 결과 |
|---|---:|
| 전체 mod ID | 16,784 |
| 전체 base Metadata | 5,496 |
| 저장 mod↔base 관계 | 345,389행 |
| 관계에 등장하는 mod / base | 3,520 / 2,068 |
| Corruptions 출처 행 / 서로 다른 mod ID | 200 / 127 |

16,784개 ID 모두를 실제 조회하는 전수 검사를 통과했다. base 관계 없는 13,264개 mod와 영어 text가 없는 3,420개 mod도 제외하지 않았다. 원본 mods·bases 레코드를 그대로 유지하고, 관계의 원본 class/tag 묶음·generation/family/mod ID·level·base 배열 위치를 보존했다. DB의 관계 멀티셋과 전수 일치하며 정규화 재실행의 실질 자료도 동일하다.

Corruptions의 DB 6행은 실제로 `built_at`, `by_item_class`, `notes`, `source`, `unique_corruptions`, `version` wrapper 키다. 이를 6개 modifier로 읽지 않고 raw의 by_item_class를 독립 source_row_id·JSON pointer를 가진 200행으로 복원했다. 127개 ID 색인은 행 위치 목록을 가리키며 중복 ID의 원문 행을 합치거나 제거하지 않는다. 실제 ID 문자열이 RePoE에 있는 경우만 `exact_id_present`로 연결하고 버전·효과 동일성은 확정하지 않는다. [복원 전 직접 재현](corruption_before.json). 운영 DB의 wrapper 공백은 그대로 유지한다.

## 생성·변경 파일

- 새 `derived/modifier_reference/reference.json`: 전체 레코드·관계·Corruptions·출처.
- 새 `derived/modifier_reference/index.json`: stat/domain/generation, mod/base/class 관계 위치, Corruptions ID→출처 행 색인.
- 새 `scripts/modifier_reference.py`: 정규화·색인 생성 및 읽기 전용 검색/표시.
- 수정 `scripts/search_corpus.py`: 독립 `--modifiers` 경로와 base/class/generation/domain 필터 추가. 기존 `--mods`, 젬·고유 경로는 유지.
- 새 `scripts/test_modifier_reference.py`, `scripts/verify_modifier_reference.py`: 전수 보존·격리·실제 CLI·기존 조회 회귀 및 보호 검사.
- 새 [사용법·상태 정의](README.md), [domain/generation/class 색인](INDEX.md), `indexes/`의 ID 목록, 실제 예시·명령 로그. STATUS에 현재 완료 범위를 반영했다.

## 실제 대표 조회와 원문 대조

각 예시의 같은 이름 `.json`도 저장했다. JSON은 원문 값과 출처 URL·시각·버전·pointer를 보존하며, Markdown에서 관계를 축약하면 전체/표시/생략 수를 알린다.

| 사례 | 확인 결과 |
|---|---|
| [IncreasedLife1](example_prefix.md) | 일반 prefix 원문·groups·조건 보존 |
| [Strength1](example_suffix.md) | suffix, additional_strength min=5/max=8. 원본 가중치 순서와 default=0 유지 |
| [LocalBaseArmourAndEvasionRating1](example_multi_stat.md) | armour 9–16, evasion 6–10의 서로 다른 내부 stat 두 개를 별도 범위로 유지 |
| [Strength1 가중치 0](example_zero_weight.md) | 0을 제거하거나 제작 확률로 바꾸지 않음 |
| [IncreasedManaTwoHandWeapon12](example_no_relation.md) | 관계가 없어도 ID 조회 성공. 적용 불가 대신 관계 미관측 표시 |
| [LocalTrapThrowSpeed1](example_no_text.md) | 영어 text 없이도 ID·stats·조건 조회 가능. 문구 미확보를 값 0으로 처리하지 않음 |
| [CorruptionAllResistances1](example_duplicate_corruption.md) | 같은 ID의 class별 baseline 출처 행을 전부 유지하고 일반 mod와 별도 표시 |

## 실제 명령·검증

프로젝트 루트에서 사용한 Python은 `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`다.

```powershell
& $python -X utf8 -B scripts/modifier_reference.py --build
& $python -X utf8 -B scripts/search_corpus.py Strength1 --modifiers --json
& $python -X utf8 -B scripts/search_corpus.py additional_strength --modifiers --domain item --json
& $python -X utf8 -B scripts/search_corpus.py '*' --modifiers --item-class LifeFlask --generation-type prefix --limit 5
& $python -X utf8 -B scripts/search_corpus.py CorruptionAllResistances1 --modifiers --baseline
& $python -X utf8 -B scripts/verify_modifier_reference.py
```

- 빌드 종료 코드 **0**.
- 전수 보존·Corruptions·모든 ID 조회·색인·대표 수치·필터/미관측·연결 손상·재현성 검사 **7개 테스트 PASS**, 종료 코드 **0**.
- 원본 관계의 level을 손상하거나 참조 mod를 제거한 격리 입력의 오류를 감지했다. `--limit 1`이어도 진단은 남고 실패 관계는 정상 연결로 반환되지 않는다.
- 실제 검증 실행 **28회**: 27회 종료 코드 0, `--modifiers --gems` 의도적 옵션 충돌 1회는 예상 종료 코드 2.
- 이름/ID/내부 stat·문구, base Metadata, class 키/표시명, generation/domain 필터, JSON/Markdown 및 baseline 분리 확인.
- Spark 기본·Supported By JSON, Brynhand 기본, Grand Spectrum 상세+baseline JSON 회귀 통과.
- 기존 `validate_snapshot.py`, `validate_gems.py` PASS; `validate_v0_2.py`는 기존 자료 공백을 유지한 PASS_WITH_SOURCE_GAPS. 모두 종료 코드 0.
- 보호 대상 **3,854개 SHA-256 전후 동일**. 새 정규화 경로를 제외한 기존 raw·baseline·운영 DB·derived·collection·젬/고유 조회·연구 원본을 검사했다. [최종 검증](validation.json), [전체 실행 명령·stdout/stderr·종료 코드](execution.json), [작업 전](protected_before.json), [작업 후](protected_after.json).

## 남은 공백

RePoE는 version_unconfirmed이며 baseline Corruptions의 0.5와 합치지 않는다. required_level의 생성/착용 의미, stat 단위·계산, spawn-weight 실행 규칙·제작 확률, 한국어 stat 대응·특수 계통 적용·인게임 검증은 미완료다. 관계 미관측은 적용 불가가 아니다. 한 mod의 유효한 원문은 조회하되 연결이 깨진 관계는 별도 진단한다. Rune/Essence 아이템과 mod의 추가 대응을 이름으로 추정하지 않았다.

이 구현은 새 게임 사실 인증이 아니라 **저장 자료 기반 조회**의 완료다.


## 2026-09-12 Markdown 원문 이름 누락 수정

상태는 **AUDITED_PARTIAL**이다. 수정 범위는 Markdown 원문 name 표시와 집중 검증·예시 갱신이다. base/class 조합 검색 상태는 변경하지 않았다.

### 재현과 변경

수정 전 Strength1 JSON의 `value.name`은 `of the Brute`이나 Markdown에는 해당 문자열이 없었다. 두 실제 CLI 모두 종료 코드 0이었다. [수정 전 명령·본문](name_fix_before.json)에 기록했다.

`scripts/modifier_reference.py`의 렌더러에 **원문 이름**을 추가했다. mod ID 제목·효과 문구와 별도 항목이다. 빈 값은 “표기 없음 (ID·효과 문구로 대체하지 않음)”으로 표시한다. 이름의 구두점·HTML/Markdown 구조 문자·줄바꿈은 숫자 문자 참조로 출력하여 구조 삽입을 방지하고 원문 복원 가능성을 유지한다. JSON·검색·정규화 로직은 변경하지 않았다.

대표 출력:

```text
## Strength1
원문 이름: of the Brute
효과: +(5-8) to [Strength|Strength]
```

`of the Brute` 검색은 Strength1과 HandWrapsStrength1을 각각의 ID·레코드로 유지한다. [이름 검색 실제 출력](example_name_search.md). 기존 대표 Markdown 예시 7개도 현재 렌더러로 갱신했으며 JSON 예시는 변경하지 않았다.

### 전수·격리·CLI 검증

원본 mods를 다시 읽어 전체 16,784개 ID의 실제 조회 결과와 원문 레코드를 비교했다. 각 Markdown의 원문 이름 줄을 문자 참조 해제하여 원본 name과 정확히 비교했다.

| 검사 | 실제 결과 |
|---|---:|
| 비어 있지 않은 이름 | 6,470개, 전부 전달 |
| 빈 이름 | 10,314개, 대체 이름 없음 |
| 특수문자 포함 이름 | 897개, 전부 원문 복원 일치 |
| 동일 이름을 공유하는 복수 ID 그룹 | 1,104개, 개별 ID 보존 |
| 보호 파일 | 3,856개, 변경 0개 |

격리 입력에서 빈 문자열·null·별표·링크·HTML·앰퍼샌드·백틱·파이프·역슬래시·줄바꿈 이름을 확인했다. 렌더링 전후 조회 JSON 객체가 동일함도 전수 검사했다. Strength1 실제 CLI JSON stdout은 수정 전 저장 본문과 바이트 표현까지 동일하다.

프로젝트 루트에서 실행한 명령:

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/test_modifier_names.py
& $python -X utf8 -B scripts/search_corpus.py Strength1 --modifiers --limit 99999
& $python -X utf8 -B scripts/search_corpus.py 'of the Brute' --modifiers --limit 99999
```

집중 검사 종료 코드 **0**. 내부 실제 명령 **13개 모두 종료 코드 0**: ID·이름 검색 Markdown/JSON, 기존 JSON 본문 대조, 기존 7개 회귀 테스트, baseline 포함 대표 Markdown 7개. 본문의 이름·ID와 JSON 레코드를 직접 검사했다. [실행 명령·stdout·stderr·종료 코드](name_fix_execution.json) · [검증 집계](name_fix_validation.json).

보호 범위는 raw·baseline·DB·derived(정규화와 색인 포함)·collections·human_corpus·research이다. [작업 전 SHA-256](name_fix_before_hashes.json)과 [작업 후 SHA-256](name_fix_after_hashes.json)이 전부 같다. 새 정규화나 색인을 생성하지 않았다. 기존 감사 방식대로 SQLite 임시 sidecar는 해시 목록에서 제외한다.

변경 파일: 렌더러 `scripts/modifier_reference.py`, 새 집중 검사 `scripts/test_modifier_names.py`, 이 보고서, 이름 검색 예시와 기존 대표 Markdown 예시 및 위 검증 기록. 기존 버전·의미 해석·인게임 검증 공백은 그대로 유지한다.
