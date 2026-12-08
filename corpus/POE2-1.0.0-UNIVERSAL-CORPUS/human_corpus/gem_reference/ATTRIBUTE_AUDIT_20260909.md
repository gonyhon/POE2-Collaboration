# 속성 요구 오판 수정

상태는 AUDITED_PARTIAL이다. 기존 3건의 수정은 유지하고 속성 요구 판정만 좁혔다.

요구사항 블록/명시적 요구사항 문맥 안에서 힘·민첩·지능 또는 Strength/Dexterity/Intelligence/Str/Dex/Int가 명시된 경우만 속성 요구로 식별한다. 일반적인 요구/require 문구나 효과 설명에 등장하는 속성 이름은 근거로 사용하지 않는다. 레벨 요구와 무기 요구는 별도로 기록한다. 종류를 알 수 없는 요구사항은 원문과 함께 `requirement_types: [unclassified]`로 표시하며 속성을 추정하지 않는다.

속성 이름과 인접한 수치 표기를 확인한다. 예를 들어 `Requires: Level 65, Strength unknown`의 65를 힘 요구치로 읽지 않고 해석 미지원으로 유지한다. 원문에 속성 요구 표기가 없는 경우도 게임상 요구치 0이라고 해석하지 않음을 문서에 명시했다.

## 실제 영향

수정 전 조회 투영과 보호 해시는 `derived/gem_reference/attribute_audit/before.json`, `hashes.json`에 보관했다. 전체 994팝업을 비교한 결과 상태 변경은 **168개**다.

| 실제 대상 | 개수 |
|---|---:|
| 레벨 요구만 표기 | 112 |
| 레벨·무기 요구 표기 | 54 |
| 요구사항 블록 없이 일반 이름/효과 문구에 걸린 경우 | 2 |

168개는 모두 잘못된 속성 요구 해석 미지원에서 원문 속성 요구 표기 없음으로 바뀌었다. 실제 속성 요구 수치 원문이 있는 **820팝업은 확보 상태 그대로**다. 수정 후 속성 요구 표기 없음은 총 174팝업이다. 실제 입력에는 값이 미해석인 명시적 속성 요구 사례가 없어 이 경로는 격리 양성 테스트로 검증했다.

보고된 사례의 변경 팝업 수는 철퇴 타격 3개, 재의 전령 1개, 촉발 1개다. 나머지 동명 팝업의 실제 속성 요구를 지우지 않았다. 모든 변경 ID, 전후 상태, 요구사항 원문/위치와 사례별 결과는 `attribute_audit/report.json`에 있다.

## 검증

실제 실행 파일: `C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`.

실행한 명령:

```text
<Python> -X utf8 scripts/test_attribute_requirements.py
<Python> -X utf8 scripts/test_gem_reference_fixes.py
<Python> scripts/verify_gem_reference.py
```

- 새 음성/양성/미분류 테스트 3개 PASS, exit 0.
- 기존 3건 수정 회귀 테스트 4개 PASS, exit 0. 과거의 ‘종류를 모르는 요구사항을 속성 미지원으로 처리’ 기대값만 이번 요구대로 수정했다.
- 기존 조회·원문·변형·Quality·언어 테스트 5개 PASS, exit 0.
- 전체 재생성, 실제 조회와 기존 validator 실행 모두 exit 0. 기존 validator는 PASS / PASS_WITH_SOURCE_GAPS / PASS다.
- 964개 상세 문서·색인·대표 예시·조회 JSON을 재생성했다. 전체 1,114행/994팝업/1,187연결을 유지한다.
- 보호 파일 1,044개의 SHA-256 전후 동일. raw·baseline·기존 정규화·운영 DB·기존 비교 결과를 변경하지 않았다.

명령/종료 코드/출력은 `attribute_audit/report.json`과 `derived/gem_reference/verification.json`에 기록했다. 원문·효과·두 Quality·언어·출처 연결 보존은 기존 회귀 검사로 확인했다.
