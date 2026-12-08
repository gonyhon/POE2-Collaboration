# 기존 코퍼스와 1.0 공지를 함께 읽는 방법

기존 항목·ID·원문·검증 이력을 그대로 두고, 확인된 1.0 공지 내용을 별도 변경층으로 조회한다. 공지 미언급은 1.0 동일 확인이 아니다. 전체 `AUDITED_PARTIAL`, 이번 보강은 **구현·자체 검증 완료·독립 검토 대기**다.

프로젝트 루트 PowerShell에서 실행한다. 실제 확인 환경은 Windows, Python 3.12.14, Node v24.16.0이며 Linux 실행은 확인하지 않았다. 새 변경층 코드는 표준 라이브러리만 사용한다. 기존 고급 조회의 의존성은 기존 requirements와 안내를 따른다.

```powershell
$py = 'C:\Users\gonyh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'

# 1.0 공지의 이름·효과 문구·정확 행 ID 검색
& $py -X utf8 -B scripts/search_corpus.py 'Glory' --limit 5
& $py -X utf8 -B scripts/search_corpus.py 'tactician:1' --json
& $py -X utf8 -B scripts/search_corpus.py 'gemling-legionnaire:2'
& $py -X utf8 -B scripts/search_corpus.py 'Galvanic Shards'
& $py -X utf8 -B scripts/search_corpus.py 'Find Weakness'
& $py -X utf8 -B scripts/search_corpus.py 'unique-items:379' --limit 1
& $py -X utf8 -B scripts/search_corpus.py '' --section passive-skill-tree-changes
& $py -X utf8 -B scripts/search_corpus.py '포대 쇠뇌' --json

# 기존 자료 자체는 기존 식별자와 출처 판본으로 별도 조회
& $py -X utf8 -B scripts/search_corpus.py 'Spark' --historical --gems --limit 1 --json
& $py -X utf8 -B scripts/search_corpus.py 'Tactician' --historical --character --limit 1 --json
& $py -X utf8 -B scripts/search_corpus.py 'Brynhand' --historical --uniques --limit 1 --json
& $py -X utf8 -B scripts/search_corpus.py 'Strength1' --historical --modifiers --limit 1 --json

# Node 진입점도 같은 새 공지 DB를 읽는다
node scripts/search_release.cjs 'tactician:1' --json
node scripts/search_release.cjs '' --stats
```

`--category`, `--section`, `--operation`은 공지 색인의 필터다. `--limit`은 1–2500, `--offset`은 0 이상이다. `--output`은 Python 경로에서만 지원한다. 빈 결과를 변경 없음으로 해석하지 않는다. 한국어 별칭은 일부만 있으며 새 항목은 영문 원문으로 검색한다. `1.0.0 변경 목록.html`도 저장 원문·부모 조건을 오프라인 검색한다. 외부 출처 링크를 클릭할 때만 인터넷이 필요하다.

## 실제 확인한 예

- `tactician:1`: Whoever Pays Best의 Glory 저장 상한 변경과 배너 문구 제거 이유. 원문 `/data/content/content/43/content/0`.
- `gemling-legionnaire:2`: **Advanced Thaumaturgy 추가 Quality / 20 quality 기준** 부모 조건과 토템 생명력 50% 증가 → 활성 토템당 공격 속도 6% 증가라는 서로 다른 효과. 일반 Quality나 같은 공격 속도 필드의 50→6 변화로 합치지 않는다.
- `unique-items:379 --limit 1`: The Adorned 부모 1행을 선택해도 Magic/Rare Jewel 조건 등 하위 문구 전체를 보여준다.
- `crossbow-skill-changes:10`: Galvanic Shards → Shockburst Shards 개명 원문을 같은 공지 행에 기록한다. 기존 DB ID를 새로 만들거나 제거하지 않는다. 꾸미기 절의 반대 방향 문구는 확인 필요로 보존한다.

[실제 JSON/Markdown 출력 및 명령](../../research/release_1_0_followup/20261208/queries_134413/commands.json) · [구현 보고](REPORT.md) · [스키마](SCHEMA.md)

새 클라이언트·전체 트리·세부 수치가 없거나 판본을 확인하지 못한 곳은 기존 자료로 임의 채우지 않는다. 기존 원문을 읽고 공지 차이를 함께 판단할 수는 있지만, 그것만으로 빌드의 현행 적용·효율을 인증하지 않는다.
