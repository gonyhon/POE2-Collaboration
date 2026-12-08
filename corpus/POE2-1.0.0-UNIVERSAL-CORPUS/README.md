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

---

## 이전 0.5.5 자료 안내 (역사 기록)

# v0.2 Audit Notice

이 배포본은 사용자가 PC에서 동기화한 v0.1을 ChatGPT가 다시 열어 감사한 버전입니다.

**현재 판정: `AUDITED_PARTIAL`**

## 현재 젬 사용 안내 (2026-09-09)

고유 아이템도 `--uniques`로 저장 snapshot의 필드·조건·출처를 조회할 수 있다. [고유 조회 사용법](docs/unique_reference/README.md)과 [전체 색인](human_corpus/unique_reference/INDEX.md)을 참조한다. 기본 수치·내부 ID·게임 변형·버전·인게임 적용은 아직 미확보/미검증이다.

**현재 snapshot 설명·관계 조회가 가능**하다. 한국어·영문 검색, 원문 효과·조건, 일반/Gemling Quality 구분, 변형·출처 조회와 PoE2DB Supported By 정방향·역방향 조회를 지원한다. [조회 사용법](docs/supported_by_lookup/README.md)을 참조한다.

버전 인증·Corpus/효과 확정 연결·레벨별 수치 해석·인게임 검증은 미완료다. 관계는 사이트 기재 관찰이며 최신 장착 가능성의 확정 자료가 아니다. 0.5 baseline은 별도 보충이다. 고유 아이템의 실제 보존 범위와 다음 구현안은 [로컬 조사 보고서](docs/unique_inventory/REPORT.md)에 정리했다.

가장 먼저 `AUDIT_20260908.md`와 `STATUS.md`를 읽으세요.
기존 README의 v0.1 설명 중 "raw sync 미실행" 부분은 역사적 설명이며,
v0.2에서는 raw sync 자체는 실행되었습니다. 다만 3개 optional/미지원 endpoint가 404였고,
0.5.5 entity-level 상세 diff가 아직 남아 있어 COMPLETE로 승격하지 않았습니다.

---

# PoE2 0.5.5 Universal Corpus

작성일: 2026-09-08  
목적: **특정 빌드와 무관하게** Path of Exile 2 0.5.5의 젬·아이템·고유 아이템·속성 부여·소켓 아이템 데이터를 장기 재사용할 수 있도록 보존하는 오프라인 레퍼런스 데이터셋 + 사람이 읽는 요약 Corpus.

## 0. 이 패키지의 현재 상태

이 패키지는 두 층으로 설계되어 있습니다.

1. **Machine layer**
   - 원본/구조화 JSON과 PoE2DB HTML 스냅샷을 `raw/`에 저장
   - SQLite로 통합해 검색 가능
   - Support↔Skill 호환성, modifier, base item, unique, rune/soul core 등 관계를 보존

2. **Human layer**
   - 사람이 빠르게 훑을 수 있는 Markdown Corpus
   - 데이터 전체를 반복 서술하지 않고, 핵심 필드·분류·검색 포인트를 요약
   - 빌드 평가는 넣지 않음

### 과거 v0.1 설명 (아래 미실행 문구는 현재 상태가 아님)

- **확인됨:** 구조, 데이터 출처, 0.5.5 공식 패치 delta, PoE2DB 현재 목록 카운터, 동기화/검증 코드가 포함되어 있습니다.
- **미실행:** 이 ChatGPT 실행 환경은 외부 대용량 파일을 컨테이너로 직접 내려받는 네트워크 egress가 막혀 있어, `raw/` 전체 동기화는 이 세션에서 실행하지 못했습니다.
- 따라서 이 파일은 **완전 데이터가 이미 들어 있는 완성 스냅샷이 아니라, 0.5.5 스냅샷을 재현 가능하게 만드는 Corpus 패키지 v0.1**입니다.
- 인터넷이 되는 PC에서 `python scripts/sync_and_build.py`를 한 번 실행하면 이후에는 오프라인으로 사용합니다.

이 상태를 숨기지 않기 위해 `SOURCE_AUDIT.md`에 출처별 상태를 별도로 기록합니다.

## 1. 전체 범위

### Gems
- Active Skill Gems
- Spirit Gems
- Meta/Trigger Gems
- Support Gems
- Lineage Supports
- Gemling Advanced Thaumaturgy additional quality
- Support↔Skill compatibility

### Items
- Base items
- Unique items
- Runes / Soul Cores
- Jewels
- Corruptions
- Weapon-skill metadata

### Modifiers
- RePoE PoE2 modifier export
- stat translations
- tags / item classes
- mods-by-base
- essences

### Patch layer
- 0.5.5 공식 패치에서 확인된 Soul Core 추가/변경
- 0.5.5 보스 저항/취약성 변경
- 이후 hotfix는 별도 delta로 추가 가능

## 2. 폴더 구조

```text
POE2-0.5.5-UNIVERSAL-CORPUS-v0.1/
├─ README.md
├─ STATUS.md
├─ SOURCE_AUDIT.md
├─ SCHEMA.md
├─ QUERY_EXAMPLES.md
├─ sources.json
├─ patches/
│  └─ patch_0_5_5_delta.json
├─ raw/
│  └─ (sync 후 원본 파일)
├─ db/
│  └─ poe2_0_5_5_reference.sqlite
├─ human_corpus/
│  └─ (sync 후 자동 생성)
└─ scripts/
   ├─ sync_and_build.py
   ├─ search_corpus.py
   └─ validate_snapshot.py
```

## 3. 실행

Python 3.10+ 기준. 외부 패키지 없이 표준 라이브러리만 사용합니다.

### Windows
```bat
python scripts\sync_and_build.py
```

### macOS / Linux
```bash
python3 scripts/sync_and_build.py
```

동기화가 끝나면:

- `raw/` — 다운로드한 원본
- `db/poe2_0_5_5_reference.sqlite` — 통합 DB
- `human_corpus/` — 읽기용 Markdown
- `snapshot_manifest.json` — 파일 SHA-256/크기/출처

가 생성됩니다.

## 4. 검색 예시

```bash
python scripts/search_corpus.py "Permafrost"
python scripts/search_corpus.py "Cold" --dataset support_gems
python scripts/search_corpus.py "Chain" --dataset uniques
python scripts/search_corpus.py "Freeze" --mods
```

## 5. 데이터 원칙

- 특정 빌드에 유리/불리하다는 평가는 Universal Corpus에 넣지 않습니다.
- 원문 데이터와 해석을 분리합니다.
- 0.5 기반 구조화 데이터가 0.5.5에서 그대로 유지된다고 **무조건 가정하지 않습니다.**
- 0.5.5 공식 패치에서 변경이 확인된 항목은 delta layer로 덮습니다.
- PoE2DB의 현재 목록과 구조화 export 간 카운트 차이는 숨기지 않습니다.
- 인게임 동작이 필요한 항목은 `verification_required` 상태로 둘 수 있습니다.

## 이전 데이터와 연결

[0.5.5 → 1.0 이름 대조표](docs/0.5.5-to-1.0.0-crosswalk.csv): 공지 614행과 기존 ID 643개 연결 후보. 동일 분야의 일치 이름으로 찾은 후보이며, 신버전 게임 ID 동일성이나 수치 승계를 뜻하지 않는다. 복수 후보는 별도 표기했다.
