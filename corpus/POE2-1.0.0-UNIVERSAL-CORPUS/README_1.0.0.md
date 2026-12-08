# PoE2 1.0.0 — 기존 코퍼스 보존 + 공식 공지 변경층

**2026-12-08 구현·자체 검증 완료·독립 검토 대기. 전체 AUDITED_PARTIAL 유지.**

기존 0.5.5 폴더 및 기존 Fact의 항목·식별자·원문·검증 이력은 유지한다. 1.0 근거가 있는 변경·추가·삭제/제한·개명은 별도 공지 변경층으로 읽는다. 공지 미언급을 현행 동일 확인으로 판정하지 않는다. 새로운 게임 ID를 생성하거나 이전 값을 1.0 빈칸에 복사하지 않는다.

공식 게시물의 저장 JSON에서 **66제목·1,738목록 행(정정12 포함)**을 다시 계산했다. 기존 안내2건 및 목록 밖15블록도 보존했다. JSON·SQLite·HTML·CLI에 원문과 pointer·수집 시각·부모 조건을 추가했다. 기존 공지 행 ID/부모 관계와 이름 대조표643후보(공지614행)는 유지한다. 후보는 ID·효과·판본 동일성의 확정 연결이 아니다.

- [사용법·대표 실제 명령](docs/release_1_0/README.md)
- [보고·직접 확인 범위·미검증 공백](docs/release_1_0/REPORT.md)
- [변경층 스키마](docs/release_1_0/SCHEMA.md)
- [실제 실행48회 기록](research/release_1_0_followup/20261208/queries_134413/commands.json)
- [기존 공지 색인 원본과 안내 사본](research/release_1_0_followup/20261208/before)

`scripts/search_corpus.py` 기본은 공지 검색이며 `--historical`로 기존 고급 조회를 사용한다. `node scripts/search_release.cjs`와 `1.0.0 변경 목록.html`도 같은 원문을 읽는다. 원본은 공식 공지의 판본 표기(`official_notice_labeled_1.0.0`)이며 출시 클라이언트·게임 동작의 검증이 아니다.

미확보/미검증: 1.0 클라이언트 전체 레코드·내부 ID, 새 전직 포함 전체 트리, 전체 젬 태그/호환성/레벨 수치, 전체 고유·속성·베이스 데이터, 한국어 전수 번역 및 출시 후 핫픽스. 공지에 직접 기재된 일부 값은 원문으로 읽을 수 있다. 기존 `commit_labeled_0.5.5`, PoE2DB `version_unconfirmed`, baseline `0.5`는 혼합하지 않는다.
