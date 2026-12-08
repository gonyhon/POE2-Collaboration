# 공식 패시브 원문 1단계 연결 조회

**AUDITED_PARTIAL · 독립 검토 완료·이번 범위 마감**. [전달된 판정·증거 보존·확인 범위](REPORT.md#독립-검토-결과와-이번-범위-마감). 대표 4노드와 직접 관련 CLI에 한정되며 게임 배분·경로·포인트·override·한국어 효과 및 버전 동일성 인증은 아니다.

질문: “이 패시브와 원문상 바로 연결된 노드의 이름과 효과는 무엇인가?” 저장된 공식 고정 커밋을 읽으며 경로·포인트·실제 배분 가능성은 계산하지 않는다.

## 이름 검색 → 정확한 노드 → 연결 대상

프로젝트 루트에서 실행한다. `python.exe` 대신 환경의 Python 전체 경로를 사용할 수 있다.

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "Fire Penetration" --character --json --limit 3
python.exe -X utf8 -B scripts/search_corpus.py "/nodes/47753" --character --character-neighbors
python.exe -X utf8 -B scripts/search_corpus.py "/nodes/47753" --character --character-neighbors --json
```

첫 검색의 `official.record.pointer` 중 원하는 것을 선택한다. 동명 노드를 임의로 하나로 줄이지 않는다. 한국어로 먼저 찾으려면 기존 조회를 재사용한다.

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "화염 저항 8%" --korean-passives --json
```

이 결과의 `official_candidates`에서 **space가 nodes인 공식 pointer**를 선택한다. source pointer와 공식 pointer가 항상 같다고 가정하지 않는다.

인접 조회는 `/nodes/<원문 key>` 또는 고정 커밋의 정확한 `record_id`만 받는다. `47753` 같은 숫자, 내부 id, 이름을 자동 변환하지 않는다. `/skillOverrides/390`은 `invalid_selector`로 응답하며 nodes와 합치지 않는다. `/nodes/없는key`는 `not_found`다. 정상 조회/자료 없음 등 조회 응답의 CLI 종료 코드는 0이다. 잘못된 옵션 조합·입력 파일 읽기 실패는 CLI 오류로 처리한다.

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "/nodes/root" --character --character-neighbors --limit 1 --json
python.exe -X utf8 -B scripts/search_corpus.py "/nodes/35653" --character --character-neighbors --output neighbors.md
python.exe -X utf8 -B scripts/search_corpus.py "/nodes/47753" --character --character-neighbors --passive-snapshot 20260918
```

`--limit`은 대상 설명의 표시 수만 제한한다. 전체·표시·생략 수와 모든 원문 관계 근거·진단을 유지한다. 선택된 대상의 공식 stats·한국어 후보는 자르지 않는다. 효과 검색·클래스/전직/종류 필터·추가 상세 표시 제한과 조합하지 않는다. 기존 일반 `--character` 경로에는 변경이 없다.

## 실제 결과

`/nodes/47753`은 **Fire Penetration / 한국어 후보 ‘화염 관통’**이다. 원문 대상은 두 개다.

- `/nodes/51868`: **Molten Carapace / 녹아내린 갑각**. 한국어 원문에는 점화 상태일 때 방어도 50% 증가, 최대 화염 저항 +2%, 화염 피해 50% 증가가 있다.
- `/nodes/64819`: **Fire Damage and Armour / 화염 피해 및 방어도**. 공식·한국어 문구는 각각 별도 영역에 제공한다.

47753의 `out[0]`은 51868, `in[0]`은 64819를 참조한다. `edges[0]=252`와 `edges[1]=215`는 별도 `/edges/252`, `/edges/215`의 from/to를 참조한다. 대상은 2개지만 원문 참조 발생 위치는 4개다. 이 방향을 게임 이동·배분 방향으로 읽지 않는다.

[실제 Markdown](evidence/general.md) · [실제 JSON](evidence/general.json) · [root 표시 제한 사례](evidence/limited.md) · [self-loop/중복 사례](evidence/self_loop.json)

공식은 `commit_labeled_0.5.5`, 한국어는 선택한 snapshot의 `version_unconfirmed`다. 후보의 식별자 문자열 일치만 재사용하며 문장별 번역·효과·버전 동일성은 미확정이다. root처럼 후보가 없으면 그대로 표시한다. 빈 stats를 다른 자료로 보충하지 않는다. 한국어 대체 레이어를 적용하지 않고 baseline 0.5도 섞지 않는다.

[출력 스키마·관계 정책](SCHEMA.md) · [구현·검증 보고](REPORT.md)
