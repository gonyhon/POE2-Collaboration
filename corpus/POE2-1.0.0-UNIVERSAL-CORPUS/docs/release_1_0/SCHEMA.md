# 1.0 공식 공지 변경층 스키마 2

기존 Fact layer를 유지하고 Patch layer만 보강한다. `AUDITED_PARTIAL`. 공지에 없는 항목을 삭제하거나 1.0에서 동일하다고 확정하지 않는다. 공지 행 ID는 게임 내부 ID가 아니다.

## 입력과 판본

- 고정 저장 응답: `research/release_1_0_followup/20261208/sources/d2252d10d0afb7ce.bin`.
- URL: `https://pathofexile2.com/internal-api/community/posts/683`. 공식 페이지의 공개 JavaScript가 이 GET 경로를 사용한다. 실행 가능한 JS를 평가해 데이터를 수집하지 않았다.
- 원문 `data.title`에 1.0.0이 기재돼 있다. `official_notice_labeled_1.0.0`은 공지의 판본 표기다. 출시 클라이언트·실제 게임 적용 검증이 아니다.
- 기존 자동 색인 입력은 `research/release_1_0_followup/20261208/before/patches/patch_1_0_0_delta.json`, 이전 이름 대응표는 `docs/0.5.5-to-1.0.0-crosswalk.csv`다. 이 파일들은 재생성 의존성이며 삭제하지 않는다.
- 이전 Fact의 `commit_labeled_0.5.5`, PoE2DB `version_unconfirmed`, baseline `0.5`는 개별 출처에 남는다. 파일명에 0.5.5가 있다고 모든 레코드의 버전이 0.5.5인 것은 아니다.

## JSON

`patches/patch_1_0_0_delta.json`의 `entries`는 1,738 listItem 출처 행과 기존 안내 2건이다. 중첩 목록과 정정도 별도 출처 행이므로 고유 아이템/스킬 총수로 사용하지 않는다.

| 필드 | 의미 |
|---|---|
| id / section / ordinal | 기존 절 ID와 중첩 목록 포함 순서 유지. 게임 ID 아님 |
| source | 요청·최종 URL, 수집 UTC, HTTP 상태, 바이트, SHA-256, 게시 시각, locale, 공지 판본 |
| source_pointer | 원본 JSON에 대한 RFC 6901 pointer. 문자열/HTML 재직렬화 좌표가 아님 |
| original_blocks / original_text | 자기 행의 문단과 원문. 자식 목록을 부모 효과에 합치지 않음 |
| parent / ancestor_ids / child_ids | 실제 중첩 목록 관계. 효과 적용 계산 관계 아님 |
| subsection_context | 정정 spoiler 안의 실제 소제목 문단과 pointer |
| context_pointers | 해당 절의 별도 설명·이미지·빈 문단 위치 |
| source_name_change | 지원하는 명시 개명 문장의 이전/발표 이름과 양쪽 pointer. 기존 ID/항목을 자동 병합하지 않음 |
| source_wording_flags | 원문에서 발견한 previously/no longer/now 등의 문자열. 완전한 추가·삭제 판정 아님 |
| historical_candidates | 보존된 이름 대조표의 후보. CSV 행·과거 ID·수집층 포함. 신버전 ID·값 승계 근거 아님 |
| correction_link | 기존 정정→본문 위치 후보와 양쪽 원문. 재적용·이중 계산하지 않음 |
| source_issues | 직접 읽은 상충 문구 및 원문 위치. 임의로 정정하지 않음 |
| category / entity / operation / aliases | 기존 검색 분류·대상·별칭. source에 없는 게임 ID나 공식 한국어 명칭으로 승격하지 않음 |
| details_ko | 이전 요약 유지 또는 이번 대표 원문 대조 요약. interpretation_status로 구분 |
| legacy_index | 수정 전 자동 색인 행 전체. 당시 metrics·요약·fingerprint·상태를 변경 없이 보존 |
| metrics | 이번 층에서는 빈 배열. 이전 자동 후보는 legacy_index.metrics에 존재하며 수치 모델로 인증하지 않음 |

`source_sections`에는 66개 제목의 원본 객체·pointer를 보존한다. `source_context`에는 목록 밖 15개 블록(14문단·1정정 spoiler)을 보존한다. 이미지 URL도 원문에 남지만 이미지 속 효과를 읽었다고 하지 않는다. 전체 원본 응답은 위 bin에 있으므로 이 중복 보조 JSON을 원본 대체물로 보지 않는다.

## SQLite와 조회

`db/poe2_1_0_0_reference.sqlite`: `meta`, `sections`, `notice_changes`, `source_context`. `notice_changes.payload_json`은 JSON 행과 일치한다. 조회는 SQLite 읽기 전용 연결이며 기존 `poe2_0_5_5_reference.sqlite`를 변경하지 않는다.

영문 원문·확보 이름/별칭·공지 행 ID·pointer·기존 연결 후보 ID를 검색한다. 정확한 공지 행 ID/pointer는 부분 일치보다 우선한다. 영문 소문자 검색키와 원문은 별도다. Python은 casefold, Node/HTML은 lower-case를 사용하므로 미관측 Unicode 특수 대소문자 처리까지 같다고 인증하지 않는다.

- `found`: 필터 안 검색 결과 있음.
- `not_found`: 저장 색인에서 일치 없음. 게임상 부재·변경 없음 아님.
- `filtered_out`: 검색어는 일치하지만 현재 필터에서 제외.
- `invalid_filter`: 저장 분류/절/유형 집합에 없는 값. 진단에 허용값 제공.
- `total/shown/omitted/offset`: 결과 행 표시 범위. 선택된 부모의 중첩 문구·조건·정정은 결과 수 제한으로 자르지 않는다.
- `match_evidence`: 원문·로컬 ID·이전 별칭·상위 맥락 중 일치 공간과 정확/부분 일치를 구분한다.
- 정상 검색 처리의 exit 0 유지. 잘못된 CLI 구문/숫자 범위는 argparse/Node exit 2.

원문 제목의 `attrs.id`는 null이었다. 이전에 만든 `#절-slug`가 실제 페이지 앵커라고 보장하지 않고 게시물 URL과 로컬 pointer를 제공한다.

## 제한

다중 효과의 전후 수치 계산·일반 Quality와 추가 Quality 통합·기존 아이템에 Divine Orb 적용 가능성 계산·삭제 자동 반영·전체 트리 재구성은 하지 않는다. 개명 정규식이 지원하지 않는 문장도 `original_text`에 그대로 남는다. 한국어 전체 번역·출시 데이터·호환성·게임 검증은 별도 작업이다.
