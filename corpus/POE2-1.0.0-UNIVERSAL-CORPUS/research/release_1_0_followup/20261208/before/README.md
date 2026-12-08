# PoE2 1.0.0 범용 코퍼스: 공식 패치노트 반영판

공식 문서 66개 제목 아래 목록 항목 **1,738줄**과 별도 전환·방침 안내 2건을 색인했다. 중첩 항목과 12월 8일 정정 12건을 포함하므로 고유 개체 1,738종이라는 뜻은 아니다. 특정 직업이나 빌드를 기본 필터로 두지 않는다.

- Windows에서 **1.0.0 변경 목록.html**을 열면 오프라인 검색과 분야·변경 유형 필터를 사용할 수 있다. 원문 링크만 인터넷이 필요하다.
- 명령줄: node scripts/search_release.cjs "포대 쇠뇌" 또는 node scripts/search_release.cjs "" --stats
- 1.0 SQLite: db/poe2_1_0_0_reference.sqlite. 1.0 JSON: patches/patch_1_0_0_delta.json. 스프레드시트용: docs/1.0.0-변경목록.csv.
- 이전 DB와 raw/derived 자료는 이전 버전 사본으로만 남긴다. 자동으로 1.0 결과에 합쳐지지 않는다. 원래 0.5.5 코퍼스 폴더는 변경하지 않는다.

## 분야별 공식 목록 줄수

| 분야 | 줄수 |
|---|---:|
| UI | 33 |
| 고유 아이템 | 416 |
| 기본 아이템 | 46 |
| 기타 시스템 | 17 |
| 꾸미기 | 6 |
| 룬·소울 코어·부적 | 32 |
| 리그 | 25 |
| 몬스터 | 5 |
| 보조젬 | 303 |
| 스킬 | 257 |
| 아이템·속성 | 97 |
| 엔드게임 | 19 |
| 오류 수정 | 183 |
| 전직 | 176 |
| 전투·캐릭터 | 55 |
| 정정 | 12 |
| 제작·화폐 | 5 |
| 직업 | 2 |
| 캠페인 | 6 |
| 퀘스트 | 4 |
| 패시브 트리 | 37 |
| 플랫폼·언어 | 2 |

## 출처 및 검증 상태

- [GGG 1.0.0 공식 패치노트](https://pathofexile2.com/community/post/683). GGG 본문을 브라우저에서 읽고, 제목별 목록 수와 순서를 고정했다. 전송용 공개 미러에서 읽은 항목은 공식 본문의 정규화 텍스트 대조값과 일치한 것만 사용했다. 일치하지 않는 항목과 12월 8일 정정은 공식 본문을 직접 확인했다. 원문을 재배포하지 않는다.
- 공식 링크는 항목이 속한 제목으로 이동한다. ID 뒤 숫자는 해당 제목 아래 중첩 항목을 포함한 1부터 시작하는 순서다. 정정 12건은 고친 본문 행의 ID를 별도로 연결하므로 두 번 적용하지 않는다.
- 한국어 상세란이 비어 있는 행은 자동 분류 색인이다. 자동 추출한 대상·이전/이후 수치·속성은 검색용 후보이며 다중 효과·조건·기존 아이템 적용의 완전한 판정이 아니다. 단위를 추측하거나 미기재 값을 0으로 채우지 않았다.
- 새 젬·고유 아이템의 상세 수치와 게임 내 ID, 전체 트리 그래프, 태그·호환성, 전체 아이템/속성 테이블, 한국어 공식 명칭, 출시 이후 핫픽스는 1.0 출처가 확보될 때까지 미검증이다. 0.5.5 값을 이 칸에 복사하지 않았다.
- [GGG 패시브 트리 공개 저장소](https://github.com/grindinggear/poe2-skilltree-export). 1.0임이 확인된 스냅샷만 가져와야 한다. 공지에서 지목한 출시 전 JSON과 실제 버전은 분리한다.

이전 SQLite의 일반 항목만 찾으려면 node scripts/search_release.cjs "Artillery Ballista" --historical 을 사용한다. 이전 고급 검색은 0.5.5 폴더의 기존 스크립트를 그대로 쓸 수 있다.
### 트리 공개 파일 대조
2026-12-08 읽은 공식 저장소 main/data.json Git blob 04f67f6704c9076ddd4ae6ca67174224dfb72899에는 Duelist와 Shadow 이름은 있지만 전직 배열이 비어 있었다. 신규 전직이 포함된 1.0 전체 그래프로 검증되지 않아 새 DB에 넣지 않았다.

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
