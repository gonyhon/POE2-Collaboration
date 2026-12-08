# Supported By 전수 수집 보고

상태: **AUDITED_PARTIAL**. 운영 DB 통합 및 기존 조회 연결은 수행하지 않았다.

## 범위와 결과

- 현재 `derived/gems_normalized.json`의 Skill 427행과 Spirit 53행, 총 480개 출처 행에서 URL 후보 407개를 재산출했다. 목록 중복 행은 각 페이지의 `source_rows`에 보존했다. Meta/Trigger와 부여 스킬·변형도 이 후보 집합에 포함된다.
- 후보 407페이지 모두 HTTP 200 및 추출 성공. 상세 식별 변형 427개, Supported By 컨테이너 426개, 원문 목록 행 및 관계 각각 **65,350개**, 고유 보조젬 URL **551개**다. 다른 변형의 동일한 보조젬 관계는 합치지 않았다.
- 이미지/이름 중복 링크 **65,350개**를 제거했다. 추천 목록 카드 **393개**는 manifest의 `recommended_support_gems`에 별도 저장하고 관계에서 제외했다.
- 수집 실패 0, 파싱 실패 0, 명시적 빈 목록 0. 후보 페이지 전체가 설명된다. 변형 단위로는 Unleash의 `UnleashSupportGemUnleash` / `UnleashSupport`에 Supported By 목록이 없다. 해당 페이지의 다른 변형에는 목록이 있으므로 페이지 상태는 success다.
- Firebolt의 목록 1개/관계 214개는 `Id`가 없어 변형 연결을 미확정으로 유지했다. 실제 `FireboltSkillGemFirebolt` 탭, `Metadata/Items/Gems/SkillGemFirebolt`, `firebolt` 및 내비게이션 인접 관계는 보존했다. 추가 식별 근거 확보 후 해제할 수 있다.
- 모든 관계에 기존 Corpus의 URL slug 일치 후보가 있지만, **65,350개 모두 Corpus 확정 연결은 미확정**이다. 목록에는 보조젬 내부 ID가 없으므로 URL 후보만으로 hover 변형 동일성을 확정하지 않았다.

## 대표 원문 대조

| 페이지 | 변형/내부 ID | 목록 관계 |
|---|---|---:|
| [Boneshatter](https://poe2db.tw/us/Boneshatter) | Boneshatter / boneshatter | 238 |
| [Spark](https://poe2db.tw/us/Spark) | Spark / spark | 213 |
| Spark 같은 페이지 | UniqueEarthboundTriggeredSpark / unique_earthbound_triggered_spark | 179 |
| [Cast on Critical](https://poe2db.tw/us/Cast_on_Critical) | CastOnCriticalStrike / cast_on_critical_strike | 34 |
| [Raise Shield](https://poe2db.tw/us/Raise_Shield) | ShieldBlock / shield_block | 235 |

이 수치는 이번 원문에서 재집계했으며 테스트의 고정 기대 개수로 사용하지 않았다. Raise Shield의 목록에는 Styrn's Mountain이 실제로 포함되어 있다. 별도 대표 [Styrn's Mountain 페이지](https://poe2db.tw/us/Styrns_Mountain)는 Supported By 목록 부재로 기록했다. 따라서 저장 응답은 후보 407개와 추가 대표 보조젬 1개를 합쳐 **408개**다. pilot 관계 899개는 전체 관계에 다시 합산하지 않는다.

## 시각·버전·의미

후보 응답 수집 시각: **2026-09-08 21:57:30–22:11:17 UTC** (한국 시각 2026-09-09 06:57:30–07:11:17). 각 응답별 정확한 ISO 시각을 저장했다.

버전은 모두 **version_unconfirmed**다. 공개 live 페이지의 버전을 0.5.5라고 인증하는 근거는 확보하지 않았다. 페이지의 과거 변경 기록이나 프로젝트 이름을 수집본 버전으로 사용하지 않는다. 기존 0.5 baseline 관계도 병합하지 않았다.

`source_listed`는 해당 목록의 관찰 사실만 뜻한다. 장착 가능 여부와 실제 효과 발휘 여부는 각각 unconfirmed다. 누락, 목록 부재, 빈 목록, 오류 어느 것도 장착 불가를 의미하지 않는다. 태그에서 관계를 추론하지 않았다.

## 파일과 재실행

- `scripts/collect_supported_by.py`: 순차 요청, SHA-256 검증 성공 캐시 재사용, 연속 3회 수집/파싱 오류 시 중단 및 미시도 후보 기록.
- `scripts/test_supported_by.py`: 격리 사례와 저장 대표 HTML 회귀 테스트.
- `scripts/verify_supported_by.py`: 오프라인 전수 원문 재파싱·행/관계·변형 내비게이션·역색인·보호 해시 검증.
- 이 디렉터리의 `html/`, `responses/`: 원본 바이트와 요청/최종 URL, 수집 시각, HTTP 상태, 헤더, SHA-256, 오류. 성공 캐시는 변조 여부 확인 후 재사용한다.
- `manifest.json`: 모든 후보, 출처 행 위치, 원문 컨테이너/행, 상세 식별자, 별도 추천 목록.
- `relations.json`: 관계별 식별자·원문 위치/행 번호·원문 값·보조젬 URL/hover·관찰 및 미확정 상태.
- `reverse_index.json`: 정방향 관계 ID로 생성한 역색인.
- `unresolved.json`, `variant_coverage.json`: 미확정과 변형별 목록 존재 여부. Corpus/버전/장착/효과 미확정은 개별 관계에도 기록된다.
- `verification.json`, `audit.json`, `protected_before.json`, `protected_after.json`: 검증 및 원본 보존 근거.

실제 Python 경로:
`C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`

프로젝트 루트에서 위 경로를 `$python`으로 지정한 PowerShell 명령:

```powershell
& $python -X utf8 scripts/collect_supported_by.py --pilot
& $python -X utf8 -m unittest discover -s scripts -p test_supported_by.py -v
& $python -X utf8 scripts/collect_supported_by.py
& $python -X utf8 scripts/verify_supported_by.py
```

네 명령 모두 종료 코드 **0**. 대표 검증 PASS, 회귀 테스트 **7개 PASS**, 전수 수집 PASS, 오프라인 감사 PASS. `py` 대신 위 실제 Python 실행 파일을 사용했다. HTTP 오류 보존, 캐시 재사용·손상 재수집, 명시적 빈 목록·목록 부재·잘못된 개수·미분류 변형을 격리 테스트로 확인했다.

전수 감사는 426개 목록의 원문 내비게이션 인접 탭을 대조했고, 모든 원문 행의 정방향 관계 보존, 추천 목록 혼입 방지, 변형 분리, 역색인 일치 및 저장 HTML 해시를 확인했다. 오프라인 재파싱 결과는 수집 당시 저장한 section 결과와 동일했다.

기존 raw·baseline·DB·정규화·비교·조회 산출물과 기존 루트 문서 등을 포함한 **2,068개 보호 파일**의 전후 SHA-256은 모두 동일하다. 기존 validator/조회 재생성기는 이 작업에서 실행하지 않았다. 수집기의 새 산출물 외 기존 데이터 파일을 쓰지 않았다.

## 남은 확인

1. Live 수집본의 게임 버전 인증 근거.
2. 보조젬 URL/hover와 Corpus 내부 ID·변형의 확정 연결.
3. Firebolt의 누락 Id를 보완할 명시적 식별 자료.
4. 실제 장착 가능/조건 충족/효과 발휘 검증. 사이트 목록의 부재로 부정 관계를 만들지 않는다.

완료 범위는 독립된 Supported By 수집·추출·검증 산출물 생성이다. GEMS_COMPLETE 또는 CORPUS_COMPLETE를 선언하지 않는다.
