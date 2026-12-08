# Modifiers 저장 자료 기반 조회

**AUDITED_PARTIAL**. 기존 raw·운영 DB를 수정하지 않고 별도 정규화 JSON을 읽는다. RePoE 자료는 `version_unconfirmed`, Corruptions는 명시된 0.5 baseline이다.

## 사용법

프로젝트 루트 PowerShell:

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/search_corpus.py Strength1 --modifiers
& $python -X utf8 -B scripts/search_corpus.py additional_strength --modifiers --domain item --json
& $python -X utf8 -B scripts/search_corpus.py '*' --modifiers --item-class LifeFlask --generation-type prefix --limit 5
& $python -X utf8 -B scripts/search_corpus.py '*' --modifiers --base-id 'Metadata/Items/Weapons/OneHandWeapons/OneHandSwords/FourOneHandSwordGamble' --json
& $python -X utf8 -B scripts/search_corpus.py CorruptionAllResistances1 --modifiers --baseline --json
& $python -X utf8 -B scripts/search_corpus.py LocalTrapThrowSpeed1 --modifiers
```

- mod ID의 정확한 일치를 우선하고 내부 stat ID·확보된 영어 효과/이름을 검색한다. `*`는 모든 mod다. 문구 없는 mod도 ID 검색 가능하다. 영어·내부 ID를 한국어로 추정 번역하지 않는다.
- `--base-id`는 정확한 Metadata ID, `--item-class`는 사전 내부 키 또는 정확한 표시명이다. 저장 export의 관계를 조회하며 실제 적용 가능성을 인증하지 않는다.
- `--generation-type`, `--domain`은 저장된 값의 정확한 필터다. `--dataset`이나 다른 분야 옵션과 혼용하지 않는다. 기존 `--mods`는 그대로 유지된다.
- `--limit`은 표시 mod 수다. 전체/표시/생략 수를 항상 제공한다. 연결 오류 진단은 이 제한으로 숨기지 않는다.
- Markdown은 mod별 관계를 최대 20행 표시하며 전체/표시/생략 수를 알린다. JSON은 반환된 mod의 관계를 전부 제공한다. stats·spawn weights 순서는 생략하지 않는다.
- `--baseline`은 반환된 mod와 정확한 ID가 일치하는 Corruptions 0.5 출처 행을 별도 `corruptions_baseline_0_5`에 표시한다. 같은 ID의 여러 class 행을 삭제하지 않는다. 전수 baseline은 별도 정규화의 `corruption_rows` 200행에 있다.
- `--json`, `--output <새 파일>`을 지원한다. 보호 원본을 출력 경로로 지정하지 않는다.

## 의미와 검색 상태

required_level은 원본 이름을 유지하며 생성 아이템 레벨인지 착용 요구인지 미확정이다. stat min/max는 원문 범위이며 단위·계산 의미를 추정하지 않는다. spawn weight는 제작 확률이 아니고, 태그 조건과 배열 순서를 보존한다. 관계가 없거나 가중치가 0이라고 적용 불가로 단정하지 않는다.

| search_status | 의미 |
|---|---|
| linked | 저장 자료 조회 성공 |
| linked_with_errors | 정상 mod 자료와 연결 오류 진단이 함께 있음; 실패 관계는 정상 관계에서 제외 |
| not_found | 검색 mod 또는 지정 base/class 자료가 없음 |
| filtered_out | mod는 검색됐지만 선택 필터를 통과하는 결과 없음 |
| relations_not_observed | 존재하는 base/class의 저장 관계 미관측 (`*` 조회); 적용 불가가 아님 |
| link_validation_failed | 관련 저장 자료의 연결 검증 실패, 정상 선택 결과 없음 |

필터 밖 mod 관계 오류는 제외하고 필터 안 오류는 `--limit`과 관계없이 전부 진단한다. 식별 정보가 누락되어 domain 등으로 판별할 수 없는 관계 오류는 진단으로 남긴다. 일반 mod 원문 자체가 유효하면 관계 오류가 있어도 mod 원문과 실패 진단을 함께 제공할 수 있다. 실패 관계를 정상 연결로 돌려주지는 않는다.

## 자료 구조와 원문 추적

- `derived/modifier_reference/reference.json`: 모든 mods·bases·classes 원문 레코드, 관계 그룹, 345,389행 관계, Corruptions 200개 출처 행과 메타데이터.
- `relations`는 `relation_columns` 순서의 배열이다. group/base 배열 위치, generation/family/mod ID/level을 유지하며 원본 그룹을 통해 source pointer를 복원한다.
- `sources`: URL·원래 수집 시각·SHA-256·버전. mod는 `mods` 출처의 `/<mod ID>` JSON pointer, 관계는 `relations` 출처의 group/mod/base pointer로 추적한다. baseline 행에는 독립적인 source_row_id와 원본 pointer가 있다.
- `index.json`: stat/domain/generation/관계 base/class/mod/Corruption ID별 위치 색인. mod ID 직접 조회는 관계 색인을 사용한다.
- [domain·generation·class 색인](INDEX.md), [보고서](REPORT.md), [실행 기록](execution.json).

## 재생성·검증

```powershell
& $python -X utf8 -B scripts/modifier_reference.py --build
& $python -X utf8 -B scripts/test_modifier_reference.py
& $python -X utf8 -B scripts/verify_modifier_reference.py
```

빌드는 새 `derived/modifier_reference`와 이 문서의 색인만 생성한다. 운영 DB wrapper 공백은 수정하지 않는다. 실제 제작 확률·인게임 적용·한국어 stat 번역·버전 인증은 이번 완료 범위가 아니다.
