# 일반 패시브 한국어 기초 자료 확보 보고

**2026-09-18 · AUDITED_PARTIAL · 한국어 기본 트리 자료 확보·최소 조회 단계 마감.** 아래 구현 시 자체 검증 기록은 그대로 보존하며, 독립 판정의 출처와 확인 범위는 말미에 구분한다.

## 현재 자료와 수집 방식

STATUS, 패시브 후속 조사, 공식 정규화 및 기존 Character 조회를 확인했다. 기존 공식 이름·ID·stats 검색은 유지한다. 기존 한국어 전직 상세의 공식 후보 연결 수는 효과 번역 확정 수가 아니며, 이번 일반 패시브 확보 수와 합산하지 않는다. baseline 0.5의 영어 notable/keystone 자료를 한국어 빈 값에 채우지 않았다.

PoE2DB [한국어 패시브 문서](https://poe2db.tw/kr/Passive_Skill_Tree)와 [한국어 트리](https://poe2db.tw/kr/passive-skill-tree/)를 조사했다. 트리 HTML의 `lang="kr"`, 직접 링크된 공개 `passive-skill-tree.e0cc6da0156e37d5.js`의 `getUrl()` 및 `poe2version:"4.5"`를 정적으로 읽어 [일괄 JSON](https://poe2db.tw/data/passive-skill-tree/4.5/data_kr.json?5)을 확보했다. 내려받은 JavaScript는 실행하지 않았다. 개별 노드를 수천 번 요청하는 방식은 사용하지 않았다.

공식 자료는 GGG 저장소의 현재 루트 파일 목록(README/assets/data.json)과 공식 사이트의 한국어 전환 링크를 확인했다. 공식 한국어 랜딩 `https://poe2.kakaogames.com/ko`의 직접 preload인 `/internal-api/content.json`은 공지·화면 구성 자료였으며 패시브 노드 목록은 없었다. 이 조사 범위에서 공식 한국어 트리 export는 확보하지 못했다. 공식 전체 웹/저장소 어디에도 없다고 단정하지 않는다. 기존 고정 공식 data.json은 비교 근거로만 재사용했다.

수집 원문: [manifest](../../collections/poe2db_korean_passives/20260918/manifest.json). 서로 다른 요청 URL **9개, 응답 저장 9개, HTTP 200 9개, 접근/요청 실패 0개, 선정한 요청의 미처리 0개**. HTML 5개·JS 1개·JSON 3개 중 실제 한국어 트리 자료는 JSON 1개다. 다른 8개는 조사·경로 근거이며 트리 수집 성공 건수로 합산하지 않는다. [내용별 판정](../../collections/poe2db_korean_passives/20260918/content_assessment.json).

원문은 `collections/poe2db_korean_passives/20260918/`에 별도 저장했다. 순차 요청 사이 1.2초 지연, 성공 원문 재사용, URL·최종 URL·UTC·응답 코드·바이트·SHA-256을 기록한다. 실패 시 접근 우회나 자동 반복 요청을 하지 않는다. 이번 요청에 재시도는 없었다.

한국어 트리 원문은 **2,020,059바이트**, 수집 시각 **2026-09-18T05:04:36.216262+00:00**, SHA-256 `745fb4c358bed25ba6d3f41ceca53df6eb457af358010d68b128b5ed93696963`이다. URL `4.5`, HTTP Last-Modified는 0.5.5 버전 인증 근거가 아니다. 새 자료는 **version_unconfirmed**, 공식은 commit `bd87e6512c92b868542eddfb1ba4ea8b6dc2da36`의 **commit_labeled_0.5.5**, baseline은 **0.5**로 분리한다.

## 확보 단위와 범위

|단위|확보 수|의미|
|---|---:|---|
|일괄 JSON의 nodes 출처 행|5,153|해당 기본 트리 응답의 모든 node 객체|
|원문 구조상 general|4,483|게임 배분 가능성 인증 아님|
|원문 ascendancyName 포함 행|669|전직 선언/사용 가능 수 아님|
|기술적 root|1|ID·stats 부재를 유지|
|한국어 이름 관측|4,927|일반 4,482 / 전직 445|
|stats 문자열이 있는 행|4,517|일반 4,113 / 전직 404, 모두 한국어 문자 포함|
|stats 원문 문자열|6,592|효과 수·내부 stat 수와 다름|
|빈 stats 배열|635|일반 370 / 전직 265; 효과 0으로 해석하지 않음|
|stats 필드 부재|1|root|
|DNT/UNUSED 이름 표기|112|출처 그대로 보존|

일반 분류의 한국어 이름 미관측 1행은 `/nodes/44683`의 원문 이름 `6`이다. 자동으로 클래스명 등을 채우지 않았다. 일반 행에도 `unlockConstraint`와 ‘보이지 않는 길 필요’ 같은 조건이 있으므로 general을 일반 배분 가능으로 설명하지 않는다.

**해당 PoE2DB 기본 트리 JSON의 nodes는 전부 확보·정리했다. 게임 전체 한국어 패시브/모든 대체 트리 확보 완료는 아니다.** 고정 공식 nodes와 key 집합은 같지만, PoE2DB는 가공된 스키마와 다른 클래스/전직 선언을 제공한다. key 개수 일치로 버전·효과 동일성을 판단하지 않는다. 원문에 포함된 classes/groups/connections 등도 응답 전체에서 보존하며 이번에 그래프 기능으로 구현하지 않았다. 별도 `skillOverrides` 영역, 영어 트리, 개별 상세 페이지는 이번에 확보하지 않았다.

## 공식 대응과 대표 원문

명시 `id`와 `skill` 값을 고정 공식 원본의 nodes/skillOverrides에 별도로 대조했다. 이름·객체 key·배열 순서만으로 연결하지 않았다.

- id와 skill 모두 일치: **4,912 출처 행**.
- skill만 일치: **240행**. 이 행들은 고정 공식 원본의 id가 null/미기재다. live id를 공식 원본에 채우지 않았다.
- 식별자 부재: **root 1행**. 정상적인 공식 미대응으로 보존했다.
- 이번 자료에서 복수 후보·식별자가 있으나 공식 후보 없는 행: **0행**. 기능은 복수 후보를 합치지 않고 모두 보존한다.
- 공식 nodes 중 후보 대상 **5,152/5,153**, skillOverrides **0/80**. 이는 **식별 후보 범위**이며 문장별 한국어 대응 확정 수가 아니다. 원래 공식 미해결 참조도 복구하지 않았다.

|대표|직접 원문 근거|처리|
|---|---|---|
|화염 관통|`/nodes/47753`, id `fire48`, skill 47753, stats[0] `피해가 [Fire\|화염] 저항 8% [Penetration\|관통]`|공식 id/skill 일치. 표시 문구는 ‘피해가 화염 저항 8% 관통’|
|동명 화염 관통|`/nodes/31746`, id `ignite_mitigation3`, 같은 표시 문구|서로 다른 원문 행과 공식 대상을 유지|
|활 피해|`/nodes/21218`, stats ‘활 사용 시 피해 16% 증가’, ‘보이지 않는 길 필요’|수치와 조건을 원래 배열 순서로 유지|
|능력치|이 이름의 원문 행 297개|중복 제거/변형 동일성 확정 없음|
|미선언 계통 placeholder|`/nodes/41311`, `[DNT-UNUSED] Templar1Notable1`|한국어 번역으로 위장하지 않으며 skill-only 후보로 보존|
|root|`/nodes/root`에 name/id/skill/stats 없음|기술적 행·식별자 부재. 공식 root를 이름으로 연결하지 않음|

원문 효과는 같은 source node의 stats라는 귀속만 확정한다. 개별 효과 문자열과 공식 영어 문장의 의미 동일성은 미확정이며 인게임 검증은 수행하지 않았다. 추가 팝업을 섞거나 baseline으로 보충하지 않았다.

## 제공 기능과 실제 실행

기존 `search_corpus.py`에 명시 `--korean-passives`, 수집분 선택 `--passive-snapshot`만 추가했다. [사용법과 복사 가능한 명령](README.md). 현재 `화염 저항 8%` 검색은 47753/31746 두 행을 반환한다. [실제 Markdown](evidence/effect.md), [실제 JSON](evidence/effect.json). 검색 결과는 한국어 원문·표시 문구·식별 근거·출처/시각·공식 후보/버전 한계를 제공한다.

“화염 저항을 관통한다는 한국어 문구가 있는 노드는?”, “같은 이름의 능력치 행은 어디에 있는가?”, “이 노드의 저장 이름·조건·식별자는 무엇인가?”에는 답할 수 있다. “0.5.5에서 정확히 같은 효과인가?”, “실제로 배분 가능한가?”, “대체 적용 후 합산 효과는?”에는 답하지 않는다.

실행 Python: `C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`. 모든 Python 명령에 `-X utf8 -B`를 사용했다.

```powershell
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B scripts/korean_passive_reference.py
& 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -X utf8 -B scripts/verify_korean_passive_materials.py
```

두 명령 모두 **exit 0**. 집중 검증 **8항목 PASS**, 실제 CLI **18명령 exit 0**이며 종료 코드 외 본문/JSON 상태도 검사했다. [실제 전체 명령·출력 경로·결과](evidence/verification.json).

- 9응답의 바이트·SHA-256 대조.
- 5,153행의 raw를 원문 nodes와 대조하여 행·필드·값·자료형·배열 순서 보존 확인.
- 별도 원본 순회로 명시 ID/skill 후보를 다시 계산하고 후보 공간·근거 필드를 전부 대조.
- 대표 이름·효과·ID·동명·placeholder·빈 효과·root·자료 없음의 실제 Markdown/JSON 확인.
- 동일 입력 재생성 산출물 해시 동일, 성공 URL 재사용 시 manifest 불변 확인.
- 기존 Character·젬·고유·Modifiers 각 대표 JSON의 최소 정상 실행 확인. 이전 전수 검색·마감 감사·복잡한 합성 손상 검사는 반복하지 않음.

## 변경과 보존

변경: `scripts/search_corpus.py`, `STATUS.md`.
추가: `scripts/korean_passive_materials.py`, `scripts/korean_passive_reference.py`, `scripts/verify_korean_passive_materials.py`, 별도 collection/derived 자료 및 `docs/korean_passives/`의 사용법·스키마·분류 색인·실제 출력·검증 증거.

이번 작업 전 [별도 보존 목록](preservation_before.json)의 **기존 5,207파일 변경 0개**를 [작업 후 해시](preservation_after.json)로 확인했다. 변경 대상 STATUS/CLI와 새 산출물은 이 비교에서 제외했다. 기존 raw·baseline·collection·공식/한국어 정규화·DB·과거 증거·보호 기준을 덮어쓰지 않았다. 기존 보호 기준을 새 기준으로 교체하지 않았다.

남은 공백은 한국어 별도 대체 레이어, 빈 이름/빈 효과의 의미, DNT/미사용 표현, 공식 한국어 공개 export 확보, 문장별 공식 효과 대응과 버전 인증이다. 새 패치 자료는 새 snapshot 경로로 추가해 비교할 수 있다. 이번 결과는 자체 검증이며 독립 검토 통과·게임 정확성·전체 Corpus 완료로 확대하지 않는다.

## 독립 검토 전달과 단계 마감

2026-09-18 **사용자가 전달한 독립 검토 판정**은 “현재 저장 자료의 활용을 막는 누락·오연결·표시 오류가 발견되지 않았다”이다. 이 판정을 근거로 **한국어 기본 트리 자료 확보·최소 조회 단계 마감**을 기록한다. 위 자체 검증 기록과 이번 독립 판정은 출처가 다르다.

지정 원본 경로 `C:/Users/gonyh/AppData/Local/Temp/ko_passive_review_oi97rfqt`에 접근 가능했다. `results.json`, `attributes_command.json`, `preservation.json` 등 저장 기록을 직접 읽었다. 검토 스크립트나 테스트를 이번에 실행한 것은 아니다. 기록의 `same_name_attributes=297`, 검색 `능력치`의 `total=325`를 확인했다. **297은 이름이 정확히 ‘능력치’인 출처 행 수이고, 325는 효과 문구 부분 일치 등 검색 범위를 포함한 결과 수**다. 두 수를 동명 항목 수로 혼용하지 않는다.

원본 **33파일**을 [별도 증거 디렉터리](independent_review/ko_passive_review_oi97rfqt/)에 바이트 그대로 복사했다. 원래 전체 경로·사본 경로·파일별 바이트 수·양쪽 SHA-256·대조 결과는 [보존 manifest](independent_review/preservation_manifest.json)에 기록했다. **33/33파일 바이트 수와 SHA-256 일치**. 기존 증거 및 보호 기준을 덮어쓰지 않았다. 저장 `preservation.json`의 과거 검토 결과는 전달된 증거로 보존하며 이번에 추가 자료 감사를 수행한 것으로 표현하지 않는다.

마감 범위는 현재 저장된 한국어 기본 트리 자료의 확보·최소 조회다. 한국어 별도 대체 레이어, 빈 값·미사용 표현의 의미, 문장별 공식 효과 대응, 버전·인게임 정확성은 남은 공백으로 유지한다. 전체 **AUDITED_PARTIAL 유지**. 이번 변경은 STATUS·이 보고서·안내 문서의 상태 표기와 증거 보존뿐이며 기능 변경·추가 수집·재생성·테스트 재실행·추가 감사는 하지 않았다.
