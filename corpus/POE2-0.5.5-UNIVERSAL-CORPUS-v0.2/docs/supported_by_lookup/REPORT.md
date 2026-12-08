# 젬 지원 목록 조회 연결 완료 보고

**AUDITED_PARTIAL**을 유지한다. 검토된 저장 Supported By 자료를 기존 젬 검색의 명시적 옵션에 연결했다. 수집기 실행, 운영 DB 병합, 기존 정규화·조회 산출물 재생성은 수행하지 않았다.

## 변경 파일

- `scripts/search_corpus.py`: 기존 `--gems` 검색에 정방향·역방향·필터·표시 제한 옵션 연결.
- `scripts/gem_reference.py`: 기존 JSON/텍스트 조회 진입점에 선택적 지원 목록 분기 추가. 기본 설명·Quality 조회 경로는 유지.
- `scripts/supported_by_lookup.py`: 새 읽기 전용 조회 모듈. 관계·역색인·manifest·변형 범위를 읽고 한국어로 표시.
- `scripts/test_supported_by_lookup.py`: 새 조회 회귀 테스트 8개.
- `scripts/verify_supported_by_lookup.py`: 실제 CLI 예시와 회귀 실행, 보호 해시 검증.
- `docs/supported_by_lookup/`: 사용법, 실제 JSON·한국어 예시, 명령 및 종료 코드, 전후 보호 해시.

## 실제 재집계와 조회

수집 자료는 407페이지, 원문 식별 변형 427개, 목록 426개, 관계 65,350개다. 기존 검색의 한국어·영문명을 페이지 후보로 찾고 원문 내부 ID별 목록을 구분한다. 현재 Corpus 팝업에는 대응 내부 ID가 없어 팝업 동일성 확정 연결은 하지 않았다.

| 실제 조회 | 필터 적용 후 전체 관계 | 이번 예시 표시 |
|---|---:|---:|
| Spark / 전기불꽃, 두 변형 | 392 | 목록별 2개, 합계 4 |
| Spark 일반형 `Id=Spark` | 213 | 2 |
| Spark 발동형 `Id=UniqueEarthboundTriggeredSpark` | 179 | 2 |
| Cast on Critical, Meta 자체 | 34 | 2 |
| Raise Shield → Styrn's Mountain | 1 | 1 |
| Styrn's Mountain → 스킬 변형 역방향 | 5 | 2 |
| 같은 역방향에서 `Id=ShieldBlock` | 1 | 1 |
| Firebolt 미확정 목록 | 214 | 2 |
| Unleash 페이지의 두 스킬형 목록 | 74 | 목록별 2개, 합계 4 |
| Unleash 보조젬 역방향 | 51 | 2 |

전체·표시·생략 개수는 필터 적용 후 계산된다. 생략된 행은 부재가 아니다. 이 수치를 테스트 상수로 사용하지 않고 저장 관계에서 기대 집합을 계산했다.

Spark 출력의 핵심 예:

```text
전체 관계 392개 / 표시 4개 / 생략 388개
일반형 Id: Spark — 전체 213 / 표시 2 / 생략 211
발동형 Id: UniqueEarthboundTriggeredSpark — 전체 179 / 표시 2 / 생략 177
version_unconfirmed · Corpus 연결: 미확정
스킬 변형 연결: 원문 탭 순서 근거만 확보 (source_tab_order)
인게임 장착 미검증 · 인게임 효과 미검증
```

전체 실제 출력과 수집 시각·원문 위치는 [예시 색인](EXAMPLES.md)을 참조한다. [사용법](README.md)에 복사 가능한 PowerShell 명령을 제공한다.

## 상태·예외 보존

정방향과 역방향 모두 원본 관계의 상태 필드를 그대로 읽는다. 전체 65,350개 관계에 대해 원본의 모든 키/값이 조회 투영에 보존되는지 테스트했다. 역색인은 원본 정방향 관계 ID 집합 및 순서와 대조하며, 불일치하면 조회를 중단한다.

- 관계는 `source_listed` 관찰이며 버전은 `version_unconfirmed`다. 실제 수집 시각·요청/최종 URL·원문 파일·행·컨테이너와 식별자를 표시한다.
- `source_tab_order`를 내부 효과 동일성, Corpus 팝업 대응 또는 인게임 적용 확정으로 승격하지 않는다. 모든 Corpus 연결 미확정 상태를 유지한다.
- Firebolt 214개는 원본 `unresolved`를 보존하며 `assigned_variant=null`이다. 원문 변형 후보는 남지만 특정 변형 확정 관계로 표시하지 않는다. 역방향 제한으로 생략돼도 미확정 관계 총수를 알린다.
- Unleash 보조형 `UnleashSupport`는 `list_absent`를 유지한다. 장착 불가나 모든 관련 정보 부재가 아니다. 해당 페이지의 다른 두 스킬형 목록과 분리한다.
- 저장 HTML의 `Supported Gem /51`은 제목·행·URL·수집 시각을 후속 대조 출처에만 기록했다. 역방향 51개는 기존 `relations.json` 및 `reverse_index.json`에서 나온 결과다. 개수가 같다는 이유로 두 목록이 동일하다고 확정하지 않았다.
- 추천 목록과 0.5 baseline은 새 관계 집합에 섞지 않았다. `--baseline`은 JSON의 별도 `baseline_0_5`에만 담는다.
- 목록 미관측, 후보 연결 실패, 수집 미해결, 변형 미확정을 구분하고 ‘장착 불가’를 추론하지 않는다.

## 검증 결과

- 새 조회 테스트 **8개 PASS**: 한국어·영문, Spark 변형 분리, Meta 자체, Lineage 정·역방향, Firebolt, Unleash, 미관측·미연결, 전수 상태 보존, JSON·baseline 분리.
- 기존 젬 설명·변형·언어·일반/Gemling Quality·공통 추출 수정 회귀 **9개 PASS**.
- 기존 속성 요구 분류 회귀 **3개 PASS**.
- 실제 CLI **12회**, 테스트 묶음 **3회**, 각각 종료 코드 **0**. 전체 검증 스크립트도 종료 코드 **0**.
- 보호 대상 **2,902개 파일**의 작업 전후 SHA-256 동일. 기존 raw·baseline·정규화·DB·비교·조회 산출물, Supported By 원문 및 관계·역색인·보고서 등을 보호했다.

실행 Python은 `C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`다. 실제 인자·표준 출력·테스트 로그·종료 코드는 [validation.json](validation.json), 파일별 해시는 [작업 전](protected_before.json)과 [작업 후](protected_after.json)에 있다.

## 남은 한계

Live 버전 인증, Corpus 팝업 내부 ID 대조, Firebolt 추가 식별 근거, 인게임 장착·실제 효과 검증은 아직 미해결이다. 조회 연결은 이 불확실성을 노출하는 기능이며 이를 해소했다고 주장하지 않는다. 전체 완료 상태를 선언하지 않는다.
