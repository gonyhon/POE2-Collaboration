# 젬 Supported By 조회 사용법

상태는 **AUDITED_PARTIAL**이다. 기존 검색 기능에 저장된 PoE2DB 목록의 정방향·역방향 조회 옵션을 추가했다. 웹 UI, 재수집, 운영 DB 통합은 하지 않았다.

현재 젬은 **현재 snapshot 설명·관계 조회 가능** 상태다. 버전 인증·Corpus/효과 확정 연결·레벨별 수치 해석·인게임 검증은 미완료다.

Unleash에서 `--supported-by --skill-id UnleashSupport`를 지정한 요약은 **“필터에 해당하는 저장 관측 관계 0개”**다. 무필터의 두 스킬형 74관계나 보조젬 역방향 51관계가 없다는 뜻이 아니다. [보조형 필터 실제 출력](unleash_support_filter.md)을 참조한다.

## 복사해서 실행하는 명령

PowerShell에서 다음을 먼저 실행한다.

```powershell
Set-Location 'C:\Users\gonyh\Desktop\POE2-UNIVERSAL-CORPUS\POE2-0.5.5-UNIVERSAL-CORPUS-v0.2'
$python = 'C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
```

Spark의 일반형과 발동형을 모두 구분해 조회:

```powershell
& $python -X utf8 scripts/search_corpus.py '전기불꽃' --gems --supported-by --relation-limit 3
& $python -X utf8 scripts/search_corpus.py 'Spark' --gems --supported-by --json --relation-limit 10000
```

수집 페이지 내부 ID로 특정 목록을 선택:

```powershell
& $python -X utf8 scripts/search_corpus.py 'Spark' --gems --supported-by --skill-id Spark
& $python -X utf8 scripts/search_corpus.py 'Spark' --gems --supported-by --skill-id UniqueEarthboundTriggeredSpark
& $python -X utf8 scripts/search_corpus.py 'Cast on Critical' --gems --supported-by
```

Raise Shield → Styrn’s Mountain과 역방향:

```powershell
& $python -X utf8 scripts/search_corpus.py 'Raise Shield' --gems --supported-by --support "Styrn's Mountain"
& $python -X utf8 scripts/search_corpus.py '스티른의 산' --gems --supports-skills --relation-limit 10000
& $python -X utf8 scripts/search_corpus.py "Styrn's Mountain" --gems --supports-skills --skill-id ShieldBlock --json
```

예외 및 별도 baseline 보충:

```powershell
& $python -X utf8 scripts/search_corpus.py Firebolt --gems --supported-by --relation-limit 2
& $python -X utf8 scripts/search_corpus.py Unleash --gems --supported-by
& $python -X utf8 scripts/search_corpus.py Unleash --gems --supports-skills --json
& $python -X utf8 scripts/search_corpus.py Spark --gems --supported-by --json --baseline
```

관계 옵션을 생략하면 기존 설명·요구사항·일반 Quality·Gemling 추가 Quality·팝업 변형 조회가 그대로 동작한다.

```powershell
& $python -X utf8 scripts/search_corpus.py '전기불꽃' --gems
& $python -X utf8 scripts/search_corpus.py '뼈 박살' --gems --json
```

`--output`으로 원하는 새 UTF-8 결과 파일에 저장할 수 있다. 기존 보호 파일 경로를 출력 대상으로 지정하지 않는다.

## 옵션과 JSON

| 옵션 | 의미 |
|---|---|
| `--gems --supported-by` | 스킬 페이지 후보의 변형별 지원 목록 |
| `--gems --supports-skills` | 보조젬이 기재된 스킬 변형 목록; 저장 역색인에서 원래 관계를 다시 읽음 |
| `--skill-id` | 정확한 원문 `Id` 선택. 내부 효과 동일성이나 Corpus 팝업 대응 확정은 아님 |
| `--support` | 정방향 목록에서 보조젬 이름/페이지 후보 필터 |
| `--relation-limit` | 정방향은 목록별 표시 개수, 역방향은 전체 표시 개수. 기본 20 |
| `--limit` | 페이지 후보 표시 개수. 기본 30 |
| `--json` | 동일 상태를 보존한 JSON |
| `--baseline` | 과거 0.5 보충을 `baseline_0_5`에 별도 반환 |

필터 적용 후 전체·표시·생략 개수를 제공한다. 생략은 관계 부재가 아니다. 모든 결과가 필요하면 두 표시 제한을 충분히 늘린다. JSON도 표시 제한이 적용된다.

JSON의 `supported_by_snapshot`은 기존 `baseline_0_5`와 별도다. 각 관계의 `corpus_link`, `variant_linkage`, `version`, `equip_verification`, `effect_verification`, 수집 시각·출처·원문 위치를 원본 그대로 유지한다. 한국어 해설은 `meaning_ko`, `status_ko`, `assignment_scope_ko`에 추가했다. 원문 영문명·내부 식별자·코드는 번역하거나 변경하지 않는다.

Python에서도 기존 진입점을 명시적으로 확장했다:

```python
from gem_reference import query  # scripts 디렉터리가 import 경로에 있어야 함
result_json = query('전기불꽃', json_output=True, supported_by='forward', relation_limit=3)
reverse_json = query('스티른의 산', json_output=True, supported_by='reverse', relation_limit=10000)
```

## 해석과 예외

- `source_listed`는 PoE2DB의 Supported By 목록에 기재됐다는 관찰이다. 장착·효과는 미검증이며 버전은 `version_unconfirmed`다.
- 현재 Corpus 팝업에는 수집 페이지 내부 ID와 직접 대조할 필드가 없다. 이름·slug는 페이지 후보 검색에만 사용하며 팝업/효과 동일성을 확정하지 않는다.
- `source_tab_order`는 원문 탭 순서 근거다. `assigned_variant`는 수집 페이지 내부 목록을 구분할 때만 사용하며, Corpus나 인게임 적용 확정 필드가 아니다.
- Firebolt의 원본 `unresolved`를 유지한다. `assigned_variant`는 null이고 원문 변형 정보는 `source_variant_candidate`에 남는다. 내부 ID 필터를 지정해도 이 관계는 확정 결과가 아닌 별도 미확정 후보다. 역방향 표시 제한으로 생략돼도 미확정 총수를 안내한다.
- Unleash의 보조형 `list_absent`는 해당 Supported By 목록 부재다. 장착 불가나 관련 정보 전체 부재를 뜻하지 않는다. 저장 HTML의 `Supported Gem /51`은 `follow_up_sources`에만 기록하고 이번 관계에 추가하지 않았다.
- 추천 목록은 사용하지 않는다. 0.5 baseline도 이번 관계에 합산하지 않는다.
- 관측되지 않은 조합은 ‘연결 미확정; 목록에서 관측되지 않음’으로 표시한다. 검색어가 알려진 페이지/보조젬으로 연결되지 않으면 후보 미확정을 먼저 표시한다. 이 출력으로 장착 불가를 판단할 수 없다.

## 검증과 실제 예시

[실제 CLI 예시 색인](EXAMPLES.md), [명령·종료 코드·보호 해시 검증](validation.json)을 함께 제공한다.

```powershell
& $python -X utf8 -m unittest discover -s scripts -p test_supported_by_lookup.py -v
& $python -X utf8 -m unittest discover -s scripts -p 'test_gem_reference*.py' -v
& $python -X utf8 -m unittest discover -s scripts -p test_attribute_requirements.py -v
& $python -X utf8 scripts/verify_supported_by_lookup.py
```

마지막 명령은 저장 자료만 읽고 이 문서 디렉터리의 예시·검증 파일을 재생성한다. 수집기나 기존 조회 자료 재생성기는 실행하지 않는다. 보호 대상 목록과 전후 값은 `protected_before.json` 및 `protected_after.json`에 있다.
