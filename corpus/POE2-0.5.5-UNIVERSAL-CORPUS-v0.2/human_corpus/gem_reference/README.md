# 현재 snapshot 젬 레퍼런스 사용법과 실용성 점검

이 레퍼런스는 직업 선택·빌드 연구에서 **확보된 젬 원문을 찾고 비교하기 위한 자료**다. baseline 대응 확정을 기다리지 않고 현재 로컬 snapshot을 조회한다. 현재 게임 서버의 최신 상태나 실제 빌드 성능을 검증했다는 뜻은 아니다. 상태는 **AUDITED_PARTIAL**이다.

## 바로 읽기

- [전체 이름 색인](INDEX.md): 한국어·영문명, 분류, 팝업 수, 개별 상세 문서 링크.
- [대표 8개 실제 조회 예시](EXAMPLES.md): 일반 공격·주문·Spirit·Meta/Trigger·Support·Lineage·복수 변형·공유 hover.
- 각 상세 문서는 효과와 적용 조건, 수치 원문, 요구사항, 두 Quality, 출처 URL·로컬 HTML·블록 위치를 제공한다.

색인은 **964개 slug 검색 그룹**이고 원본 **1,114행과 994팝업, 1,187연결**을 모두 보존한다. 964를 고유 게임 젬 수로 해석하지 않는다. 한국어 URL 984와 영어 URL 10은 표현 자료다. 같은 이름의 팝업을 하나로 합치거나 영어 팝업을 새 젬으로 집계하지 않았다. 같은 이름의 다른 행/효과 대응이 불확실하면 기존 slug 기반 연결이라고 명시한다.

## 검색

기존 `search_corpus.py`의 baseline 검색을 유지하고 **`--gems` 옵션으로 현재 snapshot 조회**를 추가했다.

```powershell
python scripts/search_corpus.py "뼈 박살" --gems
python scripts/search_corpus.py "Spark" --gems
python scripts/search_corpus.py "skill_gems:120" --gems
python scripts/search_corpus.py "스티른의 산" --gems --json --output result.json
python scripts/search_corpus.py "Boneshatter" --gems --baseline
python scripts/search_corpus.py "Boneshatter" --gems --json --baseline --output baseline_separate.json
python scripts/gem_reference.py --build
python scripts/verify_gem_reference.py
```

`python`은 설치된 실행 파일로 대체하면 된다. 실제 검증 환경의 Python은 `C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`였다. 실행 인자와 종료 코드는 `derived/gem_reference/verification.json`에 저장했다. UTF-8 파일 출력은 `--output`으로 제공하며 콘솔에서 인코딩할 수 없는 문자는 안전하게 escape 처리한다.

정확한 한국어/영문명·slug·행 ID를 우선 찾고, 정확한 일치가 없을 때 부분 이름을 찾는다. `--dataset skill_gems`, `spirit_gems`, `support_gems`, `lineage_supports`로 검색 그룹을 제한할 수 있다. `--limit`은 결과 그룹 수이며, 하나의 그룹 안의 변형을 잘라내지 않는다. 기본 조회에는 과거 baseline을 섞지 않는다. `--baseline`을 추가하면 별도 **0.5 보충** 영역에 기존 비교 결과의 대응 상태와 원문 위치를 보여 준다. 이 보충 영역이 없어도 현재 조회는 동작한다.

## 대표 사례와 직접 확인한 결과

| 조회 | 선정 이유 | 원문 대조에서 확인한 내용 |
|---|---|---|
| 철퇴 타격 / Mace Strike | 일반 무기 공격·동명 변형 | 팝업 3개를 각각 유지. 마나 0, 공격 피해 `(100—312)%`를 범위 그대로 표시. `철퇴로 타격합니다`와 `철퇴들로 타격합니다`를 합치지 않음. |
| 뼈 박살 / Boneshatter | 공격·조건문·Quality 분리 | 마나 `(9—60)`, 공격 속도 기본 수치의 60%, 최초 타격과 충격파 피해를 따로 표시. `고유 적에게서 비롯되는 충격파의 명중 피해 50% 증폭`을 원본 explicit 블록 단위로 복원. |
| 전기불꽃 / Spark | 주문·복수 팝업 | 두 한국어 팝업 모두 보존. 마나 `(5—56)`, 원문 `시전 속도: 0.70 초`, 냉기 주입 조건을 표시. 초 단위를 임의로 초당 시전 횟수로 바꾸지 않음. 발동 태그를 Meta 젬이라고 자동 분류하지 않음. |
| 재의 전령 / Herald of Ash | Spirit·점유·복수 변형 | 두 팝업 중 하나에만 `점유: 30 정신력`이 있음. 다른 팝업은 점유 수치 자료 부재로 표시하며 30으로 보충하지 않음. |
| 치명타 시 시전 / Cast on Critical | Meta/Trigger | `점유: 100 정신력`, 치명타 명중 시 에너지 획득과 최대 에너지 시 주문 발동 조건을 원문 표시. |
| 변치 않는 사술 / Abiding Hex | Support 적용 제한 | 직접 시전하는 저주, 권능 충전 소모, 이미 권능 충전을 소모하는 스킬에 적용되지 않는다는 문구를 함께 표시. 현재 compatibility 행렬 검증은 없음. |
| 스티른의 산 / Styrn's Mountain | Lineage·언어 표현 | 한국어와 영어 팝업을 각각 표시. 이름/분류를 공유해도 효과 수치의 언어 간 동일성을 가정하지 않음. |
| 해골 저격수 / Skeletal Sniper | 두 출처 행·공유 hover | `skill_gems:120`, `skill_gems:136`과 공유 팝업 하나를 유지. 명령·충격·중독 구름·폭파 섹션의 비용·쿨다운·조건을 다른 효과에 섞지 않음. |

이 사례들의 실제 CLI 출력은 `derived/gem_reference/query_<slug>.md`에도 저장했다. 한국어 조회와 baseline 보충의 JSON 예시는 `query_baseline_separate.json`이다.

## 전체에 적용한 공통 추출 개선

기존 정규화 JSON과 `normalize_gems.slug_key`를 재사용해 출처 행·이름·언어·팝업·연결을 가져왔다. 기존 정규화 파일 자체는 변경하지 않았다. 조회용 추가 투영은 `derived/gem_reference/reference.json`에만 작성했다.

1. **줄바꿈 조건 복원:** HTMLParser로 기존 raw HTML의 실제 블록을 읽고 `<br>`/인라인 span으로 나뉜 문장을 같은 explicit 블록 안에서 연결했다. 인접한 별개 효과 블록은 합치지 않았다.
2. **하위 효과 섹션 보존:** `TitleBar` 이후 블록에 원문 섹션명을 붙여 기본 속성과 `hybridProperty`를 구분했다. 표시된 섹션은 HTML 위치이며 게임 내 효과 ID 확정을 뜻하지 않는다.
3. **Quality 분리:** `qualityMod`와 `secondaryQualityMod`를 독립 필드로 유지했다. 뼈 박살의 일반 Quality `공격 속도 (0—20)% 증가`와 추가 Quality `충격파 반경 (0—2)미터`가 각각 표시된다.
4. **부재와 미지원 구분:** 해당 popup에 수치 원문이 없으면 자료 부재, 원문이 있지만 레벨별 구조화하지 않은 경우 추출 미지원으로 표시한다. `[0,10]` 같은 미번역 내부 stat도 해석하지 않는다. null 태그 keyword는 `keyword 자료 없음`으로 표시한다.
5. **분류 근거 보존:** 분류는 실제 출처 목록과 명시적 태그다. `Meta`와 `Trigger 관련` 태그를 구분하며 발동 관련 태그만으로 Meta라고 확정하지 않는다.

994팝업에서 **14,496개 raw 표시 블록**을 재구성했다. 기존 정규화의 효과·속성·요구사항·일반/추가 Quality 텍스트 줄을 모두 원본 블록에 대조하여 누락 없이 보존되는지 검사했다. 모든 popup의 raw SHA-256은 정규화와 수집 manifest 양쪽 값에 일치해야 생성이 진행된다. 중복 장착 제한·비용 배율·레벨 조건 수정과 전후 검증은 [2026-09-09 감사](FIX_AUDIT_20260909.md)에 기록했다.

## 검증과 변경 범위

`test_gem_reference.py`의 5개 테스트는 전체 1,114행의 이름·slug·행 ID 조회, 모든 popup 접근, 정규화 원문 줄 대조, 조건/인라인 복원, 일반/추가 Quality, 동명 변형, 언어 표현, 공유 hover, baseline 분리와 자료 부재 표시를 포함한다.

`verify_gem_reference.py`는 실제 CLI 대표 조회 8개, 한국어+baseline JSON 조회, 기존 baseline 검색 회귀 실행, 기존 validator 3개를 실행하고 로그·종료 코드를 남긴다. 보호 대상은 raw·baseline·기존 derived·비교 결과·운영 SQLite 본체이며 작업 전후 SHA-256을 비교한다. SQLite 임시 WAL/SHM은 원본 본체와 구분한다.

최종 실행 결과: 회귀 테스트 **5개 PASS**, 대표 조회·기존 검색·validator를 포함한 **모든 실행 exit 0**. 기존 validator 판정은 PASS / PASS_WITH_SOURCE_GAPS / PASS이며 RePoE 404 세 건은 유지된다. 보호 대상 SHA-256은 전후 동일했고, 964개 상세 문서와 전체 색인을 생성했다.

운영 DB와 기존 정규화 자료의 수정은 필요하지 않았다. 따라서 변경 전 사본을 필요로 하는 변경도 하지 않았다. 변경 파일은 검색 CLI 스크립트이며, 나머지는 새 조회 스크립트·테스트·별도 투영·색인·상세 문서다. 기존 baseline 비교 결과를 재생성하거나 덮어쓰지 않았다.

## 남은 정보 공백

- 현재 snapshot에 Support↔Skill compatibility 행렬이 없다. 0.5 baseline 목록은 과거 보충 자료이며 최신 호환성으로 단정하지 않는다.
- 표시된 레벨 범위를 개별 젬 레벨 값으로 전개하는 기능과 내부 stat의 의미 해석은 미지원이다.
- 일부 팝업에 속성·Quality가 없거나 영문/미번역 fallback이 남아 있다. 다른 변형이나 baseline에서 값을 채우지 않는다.
- slug로 연결된 source row와 개별 효과/장비 변형 간 정확한 대응은 일부 미확정이다. 조회에는 원본 변형을 모두 보여 준다.
- 이 레퍼런스는 확보된 snapshot의 검색·독해 도구이며 특정 직업/빌드의 우열이나 인게임 작동 검증을 제공하지 않는다. **GEMS_COMPLETE를 선언하지 않는다.**
