# 젬 정규화 및 검증 — 2026-09-08

현재 판정은 `AUDITED_PARTIAL`을 유지한다. 기존 감사 이후 수집된 hover 994개는 파일 크기와 해시 검증을 통과하지만, baseline 0.5와 live 0.5.5의 의미론적 동일성은 확정하지 않는다. 네트워크 수집 없이 로컬 자료만 사용했다.

## 모델

- `gem_rows`: Skill 427, Spirit 53, Support 557, Lineage 77의 총 1,114개 **출처 행**. 중복 분류를 고유 젬 개수로 합산하지 않는다. 원본 레코드, 출처 경로, 원래 배열 위치를 보존한다.
- `gem_variants`: hover URL과 HTML 내 GemPopup 순번으로 구분하는 994개 **출처 표현 변형**. 같은 slug의 서로 다른 URL을 덮어쓰지 않는다. 게임 내 레벨/변형의 의미론적 분류가 아니며 숫자 범위를 개별 레벨로 추정 전개하지 않는다.
- `gem_lines`: 팝업의 블록 및 BR 경계를 보존한 16,446행. 인라인 태그는 문자를 그대로 이어 붙여 `10%` 같은 수치를 훼손하지 않는다. 공백을 축약하며 반복 행은 삭제하지 않는다. HTML 클래스는 kind로 보존한다.
- `gem_refs`: 정규화 slug가 일치하는 출처 행과 팝업 변형의 연결 1,187개. Spirit/Lineage 중복 분류를 포함한다. 미연결 인덱스 행은 0개이며, 문자열 연결이므로 baseline 엔터티와의 의미론적 매칭은 아니다.

slug에는 URL 디코딩, Unicode NFC, casefold를 적용한다. 이름에 기반한 추측 병합이나 로마 숫자/tier 제거는 하지 않는다. 한국어/영문 문자열을 번역하거나 기존 `name_ko`, `detail_text_ko`를 수정하지 않는다.

언어는 행의 문자에 기반한 보수적 분류 `ko`, `en`, `mixed`, `und`이다. 한국어 14,842행, 영문 1,167행, 혼합 437행이다. Latin 문자가 포함된 기호/식별자도 영문 성분으로 잡히므로 자연어 언어 감지나 번역 품질 판정으로 해석하지 않는다. URL의 `/kr/` locale과 실제 텍스트 언어를 혼동하지 않는다.

## 생성 및 검증

Python 3 표준 라이브러리만 필요하다. 프로젝트 디렉터리에서 실행한다 (`python`은 설치된 Python 실행 파일로 대체 가능).

```text
python scripts/validate_snapshot.py
python scripts/validate_v0_2.py
python scripts/normalize_gems.py
python scripts/validate_gems.py
python scripts/validate_snapshot.py
python scripts/validate_v0_2.py
```

생성물은 `derived/gems_normalized.json`, `derived/gem_normalization_report.json`과 기존 SQLite의 `gem_rows`, `gem_variants`, `gem_lines`, `gem_refs`이다. 재실행은 이 정규화 테이블만 트랜잭션으로 교체한다. raw 또는 기존 테이블에 쓰지 않는다. 보고서에는 raw 전체 파일별 SHA-256을 저장한다.

| Validator | 변경 전 | 변경 후 |
|---|---|---|
| validate_snapshot.py | PASS | PASS |
| validate_v0_2.py | PASS_WITH_SOURCE_GAPS | PASS_WITH_SOURCE_GAPS |
| validate_gems.py | 신규 검사 | PASS |

모든 실행 종료 코드는 0이다. 기본 수량은 entities 3,542, compatibility 60,393, modifiers 16,784, bases 5,496, patch delta 40으로 유지됐다. 신규 검사는 원본 재생성과 JSON 비교, SQLite 전체 투영 비교, DB integrity/FK, 두 팝업 분리·BR·인라인 숫자·반복 행·언어 분류 회귀 사례를 확인한다. raw 1,027개 파일은 정규화 실행 전후 및 최종 검증 시 해시가 동일했다.

남은 출처 결손은 RePoE `stat_translations.min.json`, `stats.min.json`, `essences.min.json`의 기존 404 세 건이다. 기존 감사의 의미론적 diff 및 전체 corpus 완성 검증 항목은 열어 둔다.
