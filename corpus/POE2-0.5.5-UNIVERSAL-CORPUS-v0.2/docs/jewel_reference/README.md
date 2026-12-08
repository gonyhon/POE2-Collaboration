# Jewels 저장 하위 자료 조회

**보완·자체 검증 완료·pointer 조회 관련 독립 재검토 대기 · AUDITED_PARTIAL.** 현재 게임 적용 여부를 인증하지 않는 baseline 0.5 원문 읽기층이다.

저장된 한국어 주얼 베이스는 `--base-items --base-category Jewels`, 고유 주얼은 `--uniques` 및 별도 `--baseline`, 저장된 구조화 modifier는 `--modifiers`를 사용한다. 새 `--jewel-baseline`은 기존 wrapper에서 읽기 어려웠던 cluster·crafted_mods·timeless만 대상으로 한다. 서로 다른 출처를 이름으로 합치지 않는다.

프로젝트 루트 PowerShell에서:

```powershell
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B scripts/search_corpus.py 'CraftedJewelAdditionalPrefixAllowed' --jewel-baseline
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B scripts/search_corpus.py 'Large Cluster Jewel' --jewel-baseline --json
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B scripts/search_corpus.py '/cluster/0/skills/0' --jewel-baseline --json
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B scripts/search_corpus.py 'timeless' --jewel-baseline
```

검색어는 원문 영문 이름·mod ID·pointer·로컬 record_id·문구로 검색한다. 문자열 정확 일치 결과가 있으면 이를 우선하고, 없으면 casefold 부분 일치를 사용한다. 한국어 번역은 생성하지 않았다. 빈 검색은 전체 읽기층을 선택한다. `--limit`은 양수 결과 묶음 수이며 선택된 cluster의 skills·조건·값은 자르지 않는다. `--json`·`--output` 지원. 다른 분야 옵션과 조합하지 않는다.

[분류별 색인](INDEX.md) · [보고 및 실행 결과](REPORT.md) · [스키마](SCHEMA.md) · [실제 Markdown](evidence/cli_0.md) · [실제 JSON](evidence/cli_0.json).
