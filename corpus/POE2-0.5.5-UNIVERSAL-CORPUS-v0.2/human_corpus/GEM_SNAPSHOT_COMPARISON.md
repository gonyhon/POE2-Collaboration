# 젬 snapshot 비교 및 미해결 감사

전체 상태: **AUDITED_PARTIAL**. 이번 완료 범위는 **젬 비교 결과와 미해결 목록 생성**이다. 로컬 structured **0.5 baseline**과 target **0.5.5 PoE2DB 상세 snapshot**을 비교했다. 외부 검색·재수집·빌드 평가는 하지 않았다. 고유 아이템, Modifier, 클래스, Ascendancy, Passive Tree 비교로 확장하지 않았다. Gemling은 요청된 추가 Quality 데이터만 다뤘다.

## 산출물과 재실행

- `scripts/compare_gems.py`: 표준 라이브러리 기반 재실행 가능한 비교기. 기본 출력은 `derived/gem_comparison/`이다. 운영 DB에 연결하지 않는다.
- `derived/gem_comparison/results.json`: 전체 대응, baseline/source row/보조 자료 대장, 원본 값·JSON Pointer·URL·버전·판정·한계. 비교 ID는 이 파일의 `comparisons` 배열 인덱스와 같다.
- `derived/gem_comparison/followups.json`: 미대응·미확정·비교 불가·보조 자료 후속 확인 목록. `comparison_id`, `aux_id`로 상세 근거에 연결된다.
- `derived/gem_comparison/SUMMARY.md`: 비교기가 재생성하는 집계 요약.
- `scripts/test_compare_gems.py`: 정상·의도적 변형/차이/누락·전체 행/근거 검증.
- `scripts/audit_gem_comparison.py`, `scripts/verify_gem_comparison.py`: 원본 해시 및 실제 실행 로그, 재현성 검증.
- `derived/gem_comparison/audit_before.json`, `audit_after.json`, `verification.json`: 작업 전후 해시, Python 경로·버전, 실행 인자·stdout·stderr·종료 코드.

프로젝트 디렉터리에서 다음 명령으로 재실행한다. 이 환경은 `py` 런처가 없으므로 확인된 Python 3.12.14 실행 파일을 직접 사용했다. 모든 실제 argv는 위 JSON 로그에 있다.

```powershell
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' scripts/compare_gems.py
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 scripts/test_compare_gems.py
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' scripts/verify_gem_comparison.py
```

`audit_gem_comparison.py before`는 기존 작업 전 해시 덮어쓰기를 거부한다. 비교 결과 JSON에는 타임스탬프를 새로 넣지 않는다. `verify_gem_comparison.py`는 테스트, 비교기 2회 실행, 생성 JSON 2개와 SUMMARY.md의 SHA-256 동일성, 작업 후 기존 validator와 보호 대상 해시를 확인한다.

## 입력 확인과 개수

프로젝트·상위 경로의 적용 가능한 AGENTS.md를 검색했으나 발견하지 못했다. STATUS.md, SCHEMA.md, AUDIT_20260908.md, SOURCE_AUDIT.md, GEM_NORMALIZATION.md와 정규화 보고서를 읽었다. SQLite `sqlite_master`의 실제 `gem_*` 스키마, 각 JSON의 wrapper/필드를 직접 확인했다. 이전 완료 수치 대신 입력 배열과 key를 재집계했다.

| 입력 | 구성과 해석 |
|---|---|
| baseline primary | `raw/gemling_table/skill_gems.json` 399 + `spirit_gems.json` 118 + `meta_gems.json` 29 + `support_gems.json` 571 = **1,117 출처 행** |
| baseline ID | 고유 `id` **970**. Spirit/Meta 목록의 147개 소속 행은 중복을 보존한다. 이 중복 소속을 새 젬으로 합산하지 않는다. |
| baseline Lineage | Support 내부 `source=lineage` **23행**. 별도 23개를 합산하지 않는다. `gem_catalog.json`은 PoB Support 538 + external 33이라고 설명하며 실제 외부 레코드 URL도 점검했다. |
| live source rows | Skill 427 + Spirit 53 + Support 557 + Lineage 77 = **1,114행** |
| live popup/text/link | **994 / 16,446 / 1,187**. 한국어 URL 984와 영어 URL 10은 표현 자료이며 별도 젬 집계가 아니다. |
| live 검색 단위 | slug 버킷 **964**. 버킷은 검색·후보 관리 단위일 뿐 확정된 고유 젬 수가 아니다. 내부 source row와 popup은 유지한다. |
| Meta/Trigger | baseline Meta 29행 전부 대장에 포함. live에는 별도 Meta index가 없어 `Meta/MetaSkill/Trigger/TriggerSkill/Triggered` 또는 한국어 메타/발동 태그가 있는 **147 소속 행**을 scope 목록에 기록했다. 중복 포함이고 완전한 semantic Trigger 집합을 뜻하지 않는다. |
| 일반 수치 | `skill_dps.json /skills` **204** + `/excluded` **191**; `support_dps.json /supports` **538**. 내부 grantedEffectId가 맞는 자료를 연결하고 누락·제외도 대장에 남겼다. |
| Quality | `gemling_quality.json /skills` **260**. 일반 `generic_quality_mod`와 추가 `gemling_effect`를 분리. 내부 일반 Quality는 `skill_dps /skills/<name>/quality`에 별도 보존. |
| compatibility | `support_compatibility.json`: **60,393 pair**; `support_compatibility_pob.json`: **62,517 pair**; `poe2db_supportedby.json`: **389 skill / 59,656 pair + 6 오류**. 모두 baseline 측 자료이며 현재 hover의 최신 compatibility 행렬로 취급하지 않았다. |
| 보충 자료 | `weapon_skills.json /skills` **394**. 젬의 무기 요구사항 보조 자료로만 대장 보존. |

위 보조 입력은 정방향·역방향 관계 및 수집 실패까지 **3,881 wrapper 행/key**를 설명한다. 역방향 compatibility는 별도 pair나 젬으로 더하지 않는다. `input_metadata`에 0.5 버전, 원본 출처, 생성일, 일반 Quality의 과거 이름 기반 backfill 주의문 등을 보존했다. 파일 해시는 결과의 `input_sha256`, 보호 대상 전체는 `audit_before.json`에 있다. `gem_catalog.version=0.5`와 snapshot target=0.5.5는 별개다.

## 대응 결과

| 집계 단위 | 페이지 수준 확정 | 미확정 후보 | 후보 미발견 |
|---|---:|---:|---:|
| live slug 버킷 964 | **33** | **903** | **28** |
| baseline 고유 내부 ID 970 | **33** | **908** | **29** |

확정은 baseline의 명시적 `poe2db_url` 경로, tooltip 내 정확한 영문 이름, 단일 baseline ID, 단일 한국어 popup, Support/Lineage 분류 일관성이 모두 있는 **페이지 수준** 연결이다. 영어 popup은 그 페이지의 보존된 표현으로 남긴다. 페이지 확정도 내부 효과·모든 필드의 일치를 뜻하지 않는다.

일반 catalog는 live 내부 effect ID가 없어 이름·slug만으로 확정하지 않았다. 이름 검색은 Unicode/구두점 정규화 후보 검색이며 번역·유사도 자동 확정은 없다. 서로 다른 baseline ID는 같은 이름이어도 합치지 않는다. 각 매핑에는 baseline ID 대 source rows 및 한국어 popups의 실제 `N:M` 관계가 있다. 한국어 popup이 여러 개인 **16버킷**은 서로 다른 효과/표현 변형 가능성으로 표시하고 내부 효과 ID·section 대응을 요구한다.

`Skeletal_Sniper`의 `skill_gems:120`, `skill_gems:136`은 원본 두 행과 공유 popup을 그대로 남겼다. 공통 hover를 새 젬 두 개로 세지 않고, baseline과의 세부 소환수/명령/충격/중독 구름/폭파 section 대응은 미확정이다. 같은 원리로 `Unleash`의 분류를 가로지르는 기존 slug 연결도 자동 확정 근거로 사용하지 않는다.

후보 미발견은 선택한 snapshot의 한쪽 자료에서만 검색됐다는 의미다. 예를 들어 live `cast_on_freeze`, `cast_on_ignite`, `cast_on_shock`은 후보가 없고 baseline `Curse on Block` 등도 반대쪽 후보가 없다. 이것으로 신규·삭제·패치 변경을 선언하지 않는다.

## 비교한 필드와 못 한 필드

**17개 필드 축, 17,612개 필드별 기록**을 생성했다. 대응이 불확실해도 양쪽 원문을 조건부로 나란히 보존한다. `mapping_status`와 `verdict`는 분리되어 있다. 비교된 원문 위치는 `evaluated_pointers`, 나머지 수집 값은 증거 목록이며 비교했다고 간주하지 않는다.

실제로 판정 가능한 범위는 효과 설명문, explicit 효과 문구, 별도로 구분한 Quality의 **표시 텍스트**다. 총 **텍스트 일치 8건, 표기 차이 4건, 비교 불가 17,600건**이다. 이 중 확정 대응 페이지에서의 텍스트 일치는 **2건**, 표기 차이는 **4건**이고 나머지 6개 텍스트 일치는 대응 미확정 상태의 조건부 관찰이다. 항목 전체 일치 판정은 없다.

- **태그·스킬 유형:** baseline 내부 tags/enum과 live 표시 태그·keyword를 원문 보존했다. enum/keyword 사전이 같다는 근거가 없어 의미론적 대조 불가.
- **피해·비용·점유·레벨·속성 요구사항·속도·쿨다운·지속시간:** 가능한 tooltip 줄과 baseline 수치를 수집했다. 범위 끝점/레벨/부효과/단위/품질 조건 정렬이 미지원이거나 반대쪽 필드가 없다. **실제 의미론적 수치 비교 0건**. 증가/감소와 증폭/감폭, 기본값/추가값을 치환하지 않았다.
- **일반 Quality:** `qualityMod` ↔ `generic_quality_mod`, 내부 `quality`를 분리 보존했다. 수치 의미론적 비교 및 일반 Quality의 동등 판정은 아직 불가.
- **Gemling 추가 Quality:** `secondaryQualityMod` ↔ `gemling_effect`만 비교한다. Poisonburst Arrow의 영문 텍스트 일치 1건도 baseline 보조 자료의 이름 기반 연결 한계가 있어 조건부다.
- **내부 stat·상세 수치:** baseline rawConstantStats, more/increased, levels 등의 값을 보존한다. tooltip의 번역/미번역 문구에서 내부 stat를 역추정하지 않는다. `bell hit limit [0,10]`처럼 동일한 fallback 문구도 파싱 미지원으로 비교 불가다.
- **Support ↔ Skill compatibility:** baseline 자료는 전부 추적 가능하지만 live hover에 pair matrix가 없어 snapshot 간 비교 불가. 세 baseline 수치 차이는 최신 패치 변화가 아니다.

현재 수치·효과 차이 확정은 **0건**이며, 차이가 없다는 뜻이 아니다. 미확정·자료 부족을 숨기지 않는 결과다. 번역된 문장이 다르다는 이유만으로 표기 차이나 효과 차이로 확정하지 않는다.

## 직접 확인한 사례

아래 JSON Pointer는 해당 입력 파일 내 위치다. comparison ID로 결과에서 양쪽 URL과 원문 전체를 확인할 수 있다.

1. **Styrn's Mountain** — ID 14858: `raw/gemling_table/support_gems.json /504/description`과 `derived/gems_normalized.json /lines/16293/text`가 문장 그대로 같다. ID 14874: `/504/explicits`의 `20 %`, `50 %`와 `/lines/16294/text`, `/lines/16295/text`의 `20%`, `50%`는 공백 차이뿐이다. 수치의 새로운 balance 변경으로 판정하지 않았다.
2. **Catha's Brilliance** — ID 2533/2549: baseline `/89/description`, `/89/explicits`와 live `/lines/16306/text`~`/lines/16308/text`는 쉼표·마침표·퍼센트 앞 공백이 다르다. 페이지 대응은 확정이고 판정은 표기 차이다.
3. **Boneshatter Quality 분리** — ID 1831/1832: baseline `gemling_quality.json /skills/26/generic_quality_mod`는 공격 속도 증가, `/skills/26/gemling_effect`는 충격파 반경이다. live `/lines/16/text`는 `공격 속도 (0—20)% 증가`, `/lines/17/text`는 `충격파 반경 (0—2)미터`다. 두 Quality를 합치지 않았으며 번역 및 범위 조건을 검증하지 않았으므로 비교 불가로 남겼다.
4. **Poisonburst Arrow 추가 Quality** — ID 11284: `gemling_quality.json /skills/158/gemling_effect`와 live `/lines/953/text`는 `Break Armour equal to (0—20)% of Poison damage`로 동일하다. 내부 ID에 의한 페이지 대응 확정이 없어 조건부 원문 일치만 기록한다.

## 검증 및 보존

작업 전후 기존 validator는 모두 종료 코드 **0**: `validate_snapshot.py` PASS, `validate_v0_2.py` PASS_WITH_SOURCE_GAPS, `validate_gems.py` PASS. 실제 명령은 위 Python 실행 경로 뒤에 `-X utf8 scripts/<validator>.py`를 붙인 형식이다. 기존 RePoE 404 출처 3건은 남아 있다.

회귀 테스트 **5개**는 동일 이름/다른 ID, 복수 한국어 변형, 영어 표현 추가, 수치 값·단위·레벨·범위·증가/증폭·기본/추가·조건·Quality, 일반/추가 Quality 분리, 의도적 문구·수치 변경, 누락·fallback 미지원, 양쪽 primary 및 보조 입력 전체 행 설명, 모든 비교 근거 JSON Pointer 값 재검증을 포함한다. 정상 및 격리 사례를 통과하고 종료 코드 **0**이다. 실제 CLI 비교 2회 결과 JSON 2개와 SUMMARY.md의 해시는 **바이트 단위 동일**했다.

보호 대상 **1,038개**(raw 1,027개, 기존 derived 8개, 운영 SQLite 1개, manifest 2개)의 SHA-256이 작업 전후 동일하다. 기존 raw/baseline/정규화/운영 DB에 수정 작업을 수행하지 않았다.

첫 최종 감사 실행은 SQLite 임시 `-wal`/`-shm` 파일이 연결 종료로 없어지는 것을 포함해 exit 1을 반환했다. SQLite 본체와 원래 보호 대상은 그 실행에서도 작업 전과 동일했다. `audit_after_attempt1.json`, `verification_attempt1.json`에 실패를 보존했다. 최종 감사는 WAL/SHM을 별도 runtime 항목으로 기록하고 본체·입력 해시를 검증한다. 실패 기록을 삭제하거나 원본 해시 기준을 다시 만들지 않았다.

## 후속 확인 우선순위

1. live 내부 effect ID/명시적 canonical 링크를 확보해 903개 후보 버킷과 baseline 908개 후보 ID를 판정한다. 한국어 복수 popup 16버킷과 섹션별 하위 효과를 먼저 분리한다.
2. baseline 0.5의 레벨별 stat set과 live tooltip의 레벨 범위·단위·조건·일반/추가 Quality를 대응하는 제한적 파서를 만든다. 미번역 fallback은 번역/stat 사전 근거가 필요하다.
3. 한국어/영문 tooltip의 의미 대응을 검토한다. 동일 URL 페이지의 언어 표현이라도 모든 효과 수치가 같다고 자동 확정하지 않는다.
4. 양쪽 미발견 live 28버킷·baseline 29 ID의 이름 변경/내부 스킬/분류 차이를 확인한다. 현재 snapshot만으로 신규·삭제를 선언하지 않는다.
5. 최신 Support compatibility 행렬이 별도로 필요하다. 이번에는 수집하지 않았다.

이 문서는 이전 감사의 상태를 대체해 COMPLETE로 올리지 않는다. **AUDITED_PARTIAL을 유지한다.**
