# 한국어 Base Items 통합 조회

## 2026-09-19 독립 검토 반영 — 포함36분류 마감

**포함36분류의 기초 자료 확보·통합 조회 독립 검토 완료·이번 단계 마감. AUDITED_PARTIAL 유지.**

직접 읽은 독립 REVIEW·final_results·evidence_manifest의 출처는 ../independent_reviews/base_items_20260919_b1043388이다. 독립 보고는 필수 결함 없음, 원문4191표·40416행·82152셀 대조 및 CLI30회(정상29회 exit0, 없는 snapshot1회 의도된 exit1)를 기록한다. 아래 과거 자체 검증과 별도 출처다. 이번에는 검증기를 재실행하지 않았고 증거 manifest의 파일별 바이트·SHA-256만 대조했다. [열람·대조 기록](independent_review_read.json) · [독립 보고](../../../independent_reviews/base_items_20260919_b1043388/REVIEW.md).

독립 검사 최초81건은 검사기 상대 경로 해석 문제였고 후속 검사에서 해소됐다. 생산 결함으로 바꾸지 않는다. scope_pending14계통, 관련34블록 미해석, 표현별 Metadata 귀속·계산 조건·버전·게임 적용 한계는 그대로다. 없는 snapshot의 간결한 오류 안내와 Markdown 링크·좌표 안내는 선택적 개선이며 이번에 구현하지 않았다.

## 이전 기록 (당시 상태)

이번 snapshot 작업 상태/실제 집계는 [REPORT](REPORT.md), 분류 범위는 [INDEX](INDEX.md) 참조. AUDITED_PARTIAL. 한손 철퇴는 별도 독립 검토 마감이며 이번 확장은 자체 검증 후 독립 검토 대상이다.

프로젝트 루트에서 실제 설치 Python으로 실행한다.

```powershell
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/search_corpus.py "말라버린 마법봉" --base-items
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/search_corpus.py "Withered Wand" --base-items --json
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/search_corpus.py "" --base-items --base-category Body_Armours --limit 1 --json
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/search_corpus.py "목재 곤봉" --mace-bases
```

출력의 정확 Metadata 또는 source_row_id를 검색어로 다시 사용할 수 있다. Metadata는 명시 Type 표 근거가 있는 페이지 후보만 찾으며, 해당 페이지의 모든 표현에 Metadata를 배정하지 않는다. `--base-category`는 Items의 분류 slug(예: Wands, Body_Armours, Jewels)이며 여러 class 세부 페이지의 원래 출처는 카드 source에 남는다. 같은 URL의 목록 카드·상세 팝업을 합치지 않는다. Ref 탭의 관련 참조 카드는 base_list_card와 구분한다.

`--limit`은 URL 결과 묶음 수만 제한한다. 선택한 묶음의 모든 카드·효과·요구사항·상속/mod 표·관련 팝업·미확정 상태를 제공한다. 복수 표현 페이지는 출력이 길 수 있다. JSON `--output 파일명`으로 보존할 수 있다.

`--base-snapshot 20260919`로 현재 저장분을 명시할 수 있다. 추후 자료는 기존 collection/derived를 덮어쓰지 않는 별도 snapshot 디렉터리로 보존하고 색인을 생성한 뒤 선택한다. 원문 출처마다 실제 수집 시각이 다를 수 있으며 폴더 날짜를 동일 패치의 증거로 해석하지 않는다.

`found`는 출처 검색 일치, `not_found`는 저장 검색 일치 없음, `filtered_out`은 현재 분류 필터 제외, `invalid_filter`는 없는 분류다. 각 결과의 `status`는 수집/구조 상태이며 검색 성공과 다르다. `structure_unconfirmed`나 실패/미처리 상태의 목록 카드도 읽을 수 있지만 상세 확보로 세지 않는다.

기존 `--dataset bases`는 baseline0.5, `--modifiers --base-id`는 저장 mod 관계, `--mace-bases`는 마감된 한손 철퇴 snapshot이다. 이번 `--base-items`와 다른 영역이며 자동 보충하지 않는다. RePoE와 PoE2DB는 version_unconfirmed다. 표시값을 RePoE 원시값으로 덮어쓰거나 환산하지 않는다. 요구사항 미표기는0이 아니며, 상속 strength_requirement100/mod Req. level을 착용 요구로 옮기지 않는다.

별도 스킬 아이콘의 부모 블록과 링크를 부여 스킬 원문으로 제공하지만 Gem Corpus에 이름으로 확정 연결하지 않는다. 관련 고유·패시브·스킬 팝업은 별도 표현이다. 사용 가능/미사용, 버전 동일성, 계산 조건, 게임 적용은 인증하지 않는다.

## 재실행 경로

```powershell
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/collect_base_items.py plan
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/collect_base_items.py details
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/base_items.py --build
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/verify_base_items.py
& "C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -X utf8 -B scripts/verify_base_items_cli.py
```

검증 두 명령은 오프라인이다. 수집기는 기존 manifest에 처리 기록이 있는 URL을 재요청하지 않는다. 새 snapshot 경로는 수집/생성의 `--snapshot`으로 지정할 수 있으나 기존 원본 재사용 시각이 최신으로 바뀌지는 않는다. 새로운 패치의 실제 원문 확보 여부는 manifest의 개별 수집 시각·출처 근거로 판단한다.
