# 저장 augment 전체 정리·최소 조회 구현 보고

**2026-09-18 · 독립 검토 완료·이번 범위 마감 · AUDITED_PARTIAL**

아래 구현·자체 검증은 당시 기록이며, 사용자 전달 독립 판정과 이번 증거 확인은 말미에 구분합니다.

## 입력과 실제 확보 범위

원본은 `research/modifier_source_probe/sources/a17f3a4f283e71aa.bin`입니다. 저장 manifest의 URL은 https://repoe-fork.github.io/poe2/augments.min.json, 수집 시각은 2026-09-12T13:17:07.951952+00:00, HTTP 200, 206,170바이트, SHA-256은 `8f39db1eec0f927c30bd944a3a5bf62d6ce74d9d4a655161a91fce3e85d76977`입니다. version_unconfirmed이며 현재 live 재확인이나 0.5.5 인증이 아닙니다.

|집계 단위|실제 수|
|---|---:|
|원본/정리 Metadata 레코드|313 / 313|
|type_id: Rune / SoulCore / Idol / AbyssalEye / CongealedMist|221 / 52 / 35 / 4 / 1|
|category 출처 묶음|526|
|일반/Bonded 중 필드가 존재하는 효과 묶음|897|
|target 문자열 / 배열|288 / 238|
|영문 이름 확보 Metadata|313|
|한국어 이름·class 출처 연결 Metadata / 미연결|2 / 311|
|한국어 출처 행: 철 룬 / 퀴폴라틀의 흐름|92 / 6|
|한국어 복수 후보 상태 Metadata|0|
|문구 없이 stat만 있는 효과 묶음|2|

현재 313항목의 영문 이름 중 동명 묶음은 없습니다. 설계는 이름으로 레코드를 합치지 않습니다. 기존 baseline 룬 283항목과의 차이를 신규/삭제로 해석하지 않습니다. 원문 required_level은 251항목, limit은 219항목에 존재합니다. 이 필드의 미기재를 0으로 해석하지 않습니다.

## 연결과 대표 결과

base_items의 정확 Metadata로 영문 이름을 별도 출처 연결했습니다. 한국어는 파일럿에서 저장한 Iron Rune·Quipolatls Soul Core of Flow 상세의 Type Metadata를 class별 item 링크의 정확 URL과 대조했습니다. 한국어 원문 행 98개는 각각 class/attr/tags 등의 맥락·일반/Bonded를 유지합니다. 출처 문구와 내부 stat의 문장별 대응은 확정하지 않습니다.

- 철 룬: 일반/Bonded를 분리하고 92개 class 출처 행을 모두 보존. [Markdown](evidence/korean.md) / [JSON](evidence/korean.json).
- 퀴폴라틀의 흐름: 단일 target(Helmets)·복수 stat 및 원문 limit 보존. [JSON](evidence/multi_target.json).
- Amanamu’s Gaze: 한국어 연결 근거 미확보 상태에서도 영문 이름으로 조회하며 Boots의 조건 문구를 보존. [Markdown](evidence/unlinked.md).
- IdolSpecial7의 Buckler 일반 효과, RuneOfTheAncients26의 Quarterstaff or Spear Bonded 효과: 문구 부재·내부 stat만 확보 상태. [일반](evidence/stats_only.md) / [Bonded](evidence/bonded_stats_only.md).

## 실행과 자체 검증

실제 Python: `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.

```powershell
python.exe -X utf8 -B scripts/augment_reference.py --build
python.exe -X utf8 -B scripts/verify_augment_reference.py
```

생성 exit 0. 최종 집중 검증 exit 0. 실제 절대 Python 경로와 CLI 18명령·종료 코드·표준 오류·출력 파일은 [verification.json](evidence/verification.json)에 기록했습니다. 8대표 검색×Markdown/JSON 16회 및 baseline Rune·한국어 Modifiers 2회 모두 exit 0이고 반환 본문까지 확인했습니다.

전체 313 key/raw_value·category 순서·target 자료형·모든 stats/stat_text와 상태를 원본과 대조했습니다. 한국어 예상 연결 집합은 생산 연결 관계를 그대로 정답으로 삼지 않고 Type Metadata와 행의 명시 이름 링크에서 별도로 구성했습니다. 두 상세의 Type 원문 위치 및 일반/Bonded 대표 class 행을 저장 HTML의 내장 JSON과 대조했습니다. 새 산출물 재생성 SHA-256도 동일했습니다. 이름·Metadata·미대응·자료 없음·표시 제한을 확인했으며 선택된 아이템의 효과는 자르지 않았습니다. 전체 Corpus 감사·복잡한 합성 손상 시험은 수행하지 않았습니다.

초기 검증에는 두 실행 실패가 있었습니다. (1) 대표 CLI를 모두 통과한 후 보호 비교에서 기존 SQLite `-shm` 파일 소멸로 FileNotFoundError, exit 1. (2) 추가한 HTML 대조 검사에서 잘못 사용한 `channel` 키로 KeyError, exit 1. 검사 키를 실제 `effect_channel`로 수정하고, 보호 기준은 덮어쓰지 않은 채 runtime sidecar를 별도 기록하도록 수정한 뒤 재실행했습니다. 이 실패는 [실행 이력](evidence/initial_failures.json)에 남겼습니다.

## 변경·보존

- 코드: `scripts/augment_reference.py`, `scripts/verify_augment_reference.py` 신규; `scripts/search_corpus.py`의 명시 `--augments` 분기 추가.
- 별도 산출물: `derived/augment_reference/reference.json`, `unresolved.json`; 이 디렉터리의 README/SCHEMA/INDEX/REPORT 및 실행 증거.
- 현황 문서: STATUS.md, human_corpus/SOURCE_INDEX.md.

[작업 전 기준](preservation_before.json)은 변경하지 않았습니다. 기준 223경로 중 영속 파일 221개(원본·조사/파일럿·한국어 collection/정규화·DB 본체 포함)의 SHA-256 변경 0개입니다. 단, 기존 baseline 조회의 SQLite 연결 종료 이후 임시 `-wal`·`-shm` 2파일은 없어졌습니다. 따라서 모든 223파일이 그대로라는 주장은 하지 않습니다. DB 본체 해시는 동일하며 데이터 쓰기나 병합은 하지 않았습니다. [작업 후 결과](preservation_after.json)에 파일별 이전 sidecar 해시와 현재 부재를 기록했습니다. 기존 보호 기준과 과거 증거는 재설정하지 않았습니다.

## 남은 공백

311항목의 한국어 Metadata 연결 근거, 원시 숫자 배열, 문장별 stat 대응, 출처 간 효과·버전 동일성, 실제 장착·효과 검증은 미완료입니다. 이번 완료는 저장 원문 전체의 별도 조회층과 최소 조회입니다. 전수 한국어 확보나 게임 인증, Enchantments 범위 확정, 전체 코퍼스 완료가 아닙니다. 저장 자료 정리·최소 조회의 독립 검토는 아래 범위로 마감했으며, 이 공백들은 유지합니다.

## 독립 검토 결과와 이번 범위 마감

사용자 전달 독립 판정은 **현재 활용을 막는 누락·오연결·표시 오류 없음, 독립 검토 완료·이번 범위 마감**입니다. 313 Metadata·526 category·897 일반/Bonded 묶음의 원문 보존, 영문 이름 313항목 및 한국어 2항목·98출처 행의 연결 근거 확인, 외부 독립 검사 최종 exit 0 및 실제 CLI 20회 결과·본문 확인이 보고됐습니다. 자체 CLI 18회 검증과 독립 CLI 20회 검토는 별도 실행입니다.

증거 원래 경로는 `C:/Users/gonyh/AppData/Local/Temp/augment_review_1qxuh4oc/`입니다. 접근하여 results.json·commands.json·preservation.json 및 초기/최종 외부 검사 코드를 읽었습니다. 저장 명령 20개의 exit_code=0, 저장 집계와 보호 대상 221파일 기록, 5,388파일의 검토 전후 추가·삭제·내용 변경 없음 기록을 확인했습니다. DB 본체 해시 유지와 외부 검사 최종 exit 0·본문 검사 통과는 사용자 전달 독립 보고입니다. 이번에는 외부 검사나 제품 검증기를 재실행하거나 전체 보호 감사를 반복하지 않았습니다.

전체 **26파일·11,415,390바이트**를 [별도 증거 경로](independent_review/augment_review_1qxuh4oc/)에 원본 그대로 보존했습니다. 원본/사본 파일 수 **26/26**, 바이트 **11,415,390/11,415,390**, 파일별 바이트·SHA-256 모두 일치합니다. [보존 manifest](independent_review/preservation_manifest.json)에 원래 경로와 보존 경로, 양쪽 바이트·해시·대조 결과를 기록했습니다. 기존 자체 증거·보호 기준은 덮어쓰지 않았습니다.

외부 검사 최초 실행은 page ID와 source ID를 혼동했고, 외부 검사 코드 수정 후 최종 통과했다는 사용자 전달 이력을 유지합니다. 보존한 review_initial.py와 review.py의 차이에서도 출처 조회와 source_row_id 구성에 쓰던 page['page_id']를 page['source_id']로 수정한 두 곳을 확인했습니다. 이는 **외부 검사 코드의 수정**이며 생산 코드 결함으로 기록하지 않습니다. 최초 실행의 전체 stderr 로그는 제공 디렉터리에 별도 존재하지 않으므로 직접 확인했다고 표현하지 않습니다.

이번 변경은 문서·증거 보존뿐입니다. 영혼 핵 사례 문구는 ‘단일 target(Helmets)·복수 stat’로 정정했습니다. 한국어 미연결 311항목, 원시 수치 배열, 문장별 stat 대응, 버전·게임 적용 인증은 남은 공백입니다. 마감은 저장 augment 전체 정리·최소 조회 범위이며 전체 **AUDITED_PARTIAL**을 유지합니다.
