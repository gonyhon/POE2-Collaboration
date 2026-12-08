# 저장 한국어 Liquid Emotions 목걸이 주입 레시피

2026-09-19 · **독립 검토 완료·이번 범위 마감 · AUDITED_PARTIAL**

아래 구현·자체 검증은 당시 기록이며, 사용자 전달 독립 판정과 이번 증거 보존 확인은 말미에 별도로 기록한다.

## 입력·범위

STATUS·SOURCE_INDEX·Enchantments 조사 REPORT/manifest/evidence, 한국어 원본 및 기존 한국어 패시브 스키마/raw 구조를 확인했다. 입력은 `research/enchantment_scope_probe/sources/42acac33b9fb0afb.bin` 한 파일, 2,362,443바이트, SHA-256 `6b57004088ec088a6ff362ba3e2a85c5808334d8ba85232888da17c4e52fa266`이다. URL https://poe2db.tw/kr/Liquid_Emotions, 수집 시각 2026-09-19T01:25:17.444226+00:00, version_unconfirmed. 이번 새 웹 요청은 없다.

목걸이 주입 설명과 실제 PassiveSkills/재료 카드를 담은 `액체감정Passives`, `액체감정OnlyPassives` 전용 탭의 grid 직접 자식 전체를 읽었다. 일반 탭 875카드와 Only 탭17카드, **총 대상892·정리892행**, 미해석/불완전0행이다. 사이트 제목 숫자를 고정 기대값으로 사용하지 않고 실제 자식 요소를 집계했다. 아이템 목록·지도 주입·주얼 제작 관계는 포함하지 않았다. Only 표기를 게임에서 오직 주입으로만 얻는다는 추가 규칙으로 확장하지 않는다.

동명21묶음, 같은 결과 URL의 복수 카드18묶음을 별도 출처 행으로 보존했다. 이 수는 게임 패시브 수가 아니다. 원문 effect 블록1,621개와 추가 property4개(숙련 표기 포함)를 모두 유지한다. 재료의 순서와 중복을 유지하며 원시 HTML과 각 필드 위치도 남겼다.

## 연결·대표 결과

카드의 실제 속성에는 명시 노드 id/skill/hash가 없다. 892행 모두 **page_link_only**, 기존 한국어 트리/공식 확정 연결0이다. 결과명·slug·hover cache hash를 내부 ID로 승격하지 않는다. 자료가 미연결이어도 레시피는 검색 가능하다. 재료 Metadata도 추정하지 않는다. 별도 상세는 이번 조회층에서 미확보이며 다른 collection 전수 보유 대조는 범위 밖으로 남겼다.

- 원소 조종: `liquid:6b57004088ec088a:액체감정Passives:716`. 원문 위치1853051–1855070(끝 제외), 결과 Harness_the_Elements. 재료 href는 Liquid_Disgust / Liquid_Disgust / Concentrated_Liquid_Isolation 순서. 한국어 ‘혐오 → 혐오 → 고립’과 카드 효과 ‘적에게 걸린 원소 상태 이상 유형 하나당 피해 20% 증가’ 보존. [Markdown](evidence/name.md) / [JSON](evidence/name.json).
- 동명 ‘파편’: 별도 카드 반환 및 limit1의 전체·생략 수 확인. [JSON](evidence/duplicate.json).
- 추가 숙련 property·조건: 적응형 공격 대표를 원문과 대조. [Markdown](evidence/additional.md).
- Only Passives의 사막의 경멸: 같은 방식으로 별도 컨테이너 유지. [Markdown](evidence/only.md).

## 실제 명령·검증

실제 Python: `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.

```powershell
python.exe -X utf8 -B scripts/liquid_recipes.py --build
python.exe -X utf8 -B scripts/verify_liquid_recipes.py
python.exe -X utf8 -B scripts/search_corpus.py "원소 조종" --liquid-recipes
python.exe -X utf8 -B scripts/search_corpus.py "https://poe2db.tw/kr/Harness_the_Elements" --liquid-recipes --json
```

생성 exit0, 최종 검증 exit0. 생산 추출의 HTMLParser와 별도 **lxml DOM**으로 원본892카드의 전체/순서·원문 HTML·제목 링크·재료 이름/링크/hover/순서·모든 본문 블록과 text를 대조했다. 카드 누락·중복 생성·내용 혼입이 없음을 이번 입력에서 확인했다. 이름/URL/행ID·동명 제한·추가 property·Only·자료 없음의 Markdown/JSON14회 및 기존 augment/한국어 패시브 JSON2회, **실제 CLI16회 모두 exit0 및 본문 확인**. [명령·종료 코드·결과](evidence/verification.json). 공용 CLI 분기만 추가했으므로 관련 두 기존 경로 대표만 확인하고 전체 감사를 반복하지 않았다.

초기 검사 두 회는 exit1이었다. 첫째 검사 코드의 read_text가 CRLF를 LF로 바꾸어 원문 문자 위치 대조가 실패했다. 검사 입력을 바이트의 UTF-8 해독으로 고쳐 원본 기준과 맞췄다. 둘째 Markdown URL의 escape된 underscore를 그대로 비교해 실패했다. 표시 escape를 해제한 본문 비교로 수정했다. 생산 HTML 원문 위치나 재료 내용을 고친 실패가 아니다. 생성 코드의 재료 display_index는 최초 실행 뒤 발견한 generator 내 가변 길이 참조를 고정 시작 인덱스로 수정했고, 최종 전수 원문 대조에 인덱스를 포함했다. 최초 예비 산출물은 개발 중 생성본이며 기존 증거나 입력을 덮어쓴 것이 아니다. [개발 실행 이력](evidence/development_attempts.json).

## 변경·보존 및 한계

신규 코드 scripts/liquid_recipes.py·verify_liquid_recipes.py, 기존 search_corpus.py에 명시 `--liquid-recipes` 분기. 신규 derived/liquid_recipes의 records.json·unresolved.json, docs/liquid_recipes의 안내·전체 색인·스키마·보고·실행 증거. STATUS와 SOURCE_INDEX에 현재 구현·자체 검증 범위만 추가했다.

입력 원본·manifest·조사 evidence·기존 한국어 패시브 JSON·기존 augment 코드의 직접 관련 **5파일 SHA-256 전후 동일**([작업 전](preservation_before.json), 최종 verification.json). 운영 DB·원본·기존 정규화·과거 증거·마감 기록은 변경하지 않았다. DB 연결이나 기존 전체 보호 기준 재설정, 전체 감사는 하지 않았다.

공식 노드/재료 Metadata 연결, 카드 밖 상세, 버전·문장별 효과·실제 주입 가능성·표시 순서의 게임 의미는 미확정이다. 목록 페이지 저장을 모든 링크 상세 확보로 표현하지 않는다. Enchantments 분류 제안을 확정하지 않으며 전체 완료 기준은 유지한다. 자체 확인은 독립 검토 통과가 아니다.

## 독립 검토 결과와 이번 범위 마감

**사용자 전달 독립 검토 결과를 반영해 저장 한국어 목걸이 주입 레시피 정리·최소 조회의 이번 범위를 마감한다.** 보고된 확인 범위는 원본892카드의 순서·재료·결과·본문·위치 일치, 효과1,621블록·추가 property4개 보존, 전 카드 display_index와 DOM 순서 일치, 동명/동일URL 카드 분리 및 출처·연결 한계 표시 유지다. 외부 독립 검사 exit0, 실제 CLI18회 결과·본문 확인이 보고됐다. 기존 자체 CLI16회 검증과 독립18회 검토는 서로 다른 실행이다.

원본 증거 `C:/Users/gonyh/AppData/Local/Temp/liquid_review_mfygf50q/`에 접근하여 results.json·commands.json·preservation.json을 읽었다. 저장 집계892카드/1,621효과/4property와 대표 재료 인덱스, 명령18개의 exit_code=0, 검토 전후5,451파일의 추가·삭제·내용 변경 없음 기록을 확인했다. 전수 비교·외부 검사 exit0·본문 검사의 판정은 사용자 전달 독립 보고이며 이번에 검사를 재실행한 결과가 아니다.

전체 **23파일·3,016,706바이트**를 [별도 증거 경로](independent_review/liquid_review_mfygf50q/)에 원본 그대로 복사했다. 원본/사본 파일 수 **23/23**, 총 바이트 **3,016,706/3,016,706**, 파일별 바이트·SHA-256 모두 일치했다. [보존 manifest](independent_review/preservation_manifest.json)에 원래 경로·사본 경로·양쪽 크기와 해시·일치 결과를 기록했다. 기존 자체 검증 증거·보호 기준은 덮어쓰지 않았다.

개발 중 검사 코드의 CRLF 처리·Markdown escape 비교 오류와 생산 코드 display_index 수정 이력은 위 실제 명령·검증 절 및 development_attempts.json에 그대로 유지한다. 과거 실패를 삭제하거나 독립 검토와 동일 실행으로 바꾸지 않는다. 이번에는 문서·증거 보존만 수행했고 구현 변경·생성기/검증기 재실행·추가 감사는 하지 않았다.

공식 노드·재료 Metadata 연결, 카드 밖 상세, 실제 게임 적용·버전 동일성은 남은 공백이다. 이 마감은 저장 목걸이 주입 레시피 조회에 한정하며 Enchantments 분류·전체 완료 기준을 바꾸지 않는다. 전체 **AUDITED_PARTIAL 유지**.
