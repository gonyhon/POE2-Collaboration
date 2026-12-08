# 저장 한손 철퇴 베이스 조회

## 2026-09-19 한손 철퇴 독립 재검토 완료

**독립 검토 완료·이번 범위 마감. AUDITED_PARTIAL 유지.** 사용자 제공 프로젝트 외부 증거 `../independent_reviews/mace_table_fix_20260919_edc32fbc`의 REVIEW.md·results.json·evidence_manifest.json을 직접 읽고 manifest6파일 바이트/SHA-256 일치를 확인했다. 원본 증거는 재복제하지 않았다. [독립 보고](../../../independent_reviews/mace_table_fix_20260919_edc32fbc/REVIEW.md) · [결과](../../../independent_reviews/mace_table_fix_20260919_edc32fbc/results.json) · [증거 manifest](../../../independent_reviews/mace_table_fix_20260919_edc32fbc/evidence_manifest.json). 독립 원문 DOM/좌표 검사118표·1,350행·2,700셀 및 대장장이 CLI JSON/Markdown exit0 보고를 근거로 표 결함 보완 범위를 마감한다. 과거 자체 검증·결함·보완 기록은 아래/기존 기록에 보존한다. 표현 귀속·계산 조건·버전/게임 적용 인증으로 확대하지 않는다.

## 이전 구현·결함·보완 기록 (마감 전 당시 상태 보존)

**구현·자체 검증 완료·독립 검토 대기 · AUDITED_PARTIAL**

[카드 색인](INDEX.md) · [스키마](SCHEMA.md) · [수집·검증 보고](REPORT.md)

프로젝트 루트에서 실행:

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "목재 곤봉" --mace-bases
python.exe -X utf8 -B scripts/search_corpus.py "Wooden Club" --mace-bases --json
python.exe -X utf8 -B scripts/search_corpus.py "Metadata/Items/Weapons/OneHandWeapons/OneHandMaces/FourOneHandMace1" --mace-bases --json
python.exe -X utf8 -B scripts/search_corpus.py "룬숙련 고통 곤봉" --mace-bases --limit 1
```

이름은 대소문자 무시 부분 일치이며 정확/부분 일치 근거를 각각 표시합니다. Metadata는 정확한 Type 문자열 검색, 출처 카드·페이지·팝업·표 ID는 정확 검색입니다. `--json`, `--output 파일`, 양수 `--limit` 지원. 다른 분야·baseline·필터와 함께 쓰지 않습니다.

반환 단위는 **상세 URL 출처 묶음**입니다. `--limit 1`이어도 선택한 페이지의 목록 카드·상세 표현·관련 원문·표·Metadata 후보는 모두 표시합니다. 룬숙련 고통 곤봉의 목록6카드·상세6팝업은 별도로 남습니다. 이름 검색 결과 수를 게임 아이템 수로 읽지 마세요.

Metadata 검색은 페이지의 명시 Type 근거를 제공합니다. 같은 페이지에 있는 모든 팝업에 그 Metadata를 배정하지 않습니다. 목록 카드와 상세 팝업도 이름·순서·수치로 동일성을 확정하지 않습니다. 페이지 수준 후보라는 한계를 Markdown/JSON 모두 표시합니다.

목재 곤봉의 팝업에는 착용 요구사항 표기가 없습니다. 이것을 0으로 바꾸지 않습니다. 별도 상속 표의 strength_requirement100과 RePoE requirements.strength0은 각각 출처 원문으로 표시하며 서로 덮어쓰지 않습니다. mod 표의 Req. level과 아이템 요구레벨/DropLevel도 다릅니다.

표시 수치·조건·원문 단위를 보존하며 자동 환산·게임 적용·버전 인증은 하지 않습니다. PoE2DB/RePoE는 version_unconfirmed. 기존 baseline0.5 조회와 Modifiers 관계 조회는 그대로 유지합니다.

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "Wooden Club" --dataset bases --limit 1
python.exe -X utf8 -B scripts/search_corpus.py "" --modifiers --base-id "Metadata/Items/Weapons/OneHandWeapons/OneHandMaces/FourOneHandMace1" --json --limit 1
```

재실행 명령(수집기는 기록된 성공·실패를 다시 요청하지 않음):

```powershell
python.exe -X utf8 -B scripts/collect_mace_bases.py
python.exe -X utf8 -B scripts/mace_bases.py --build
python.exe -X utf8 -B scripts/verify_mace_bases.py
```

## 한손 철퇴 표 경계 보완 상태

독립 검토 결함 발견 후 19페이지·29표·157행을 보완했다. **보완·자체 검증 완료·관련 범위 독립 재검토 대기**, 마감 보류·AUDITED_PARTIAL 유지. 최초 자체 PASS의 th 누락/행 미검증 공백과 원본 독립 증거는 docs/mace_bases/REPORT.md에 보존했다. 최신 조회 예시는 docs/mace_bases/table_fix/after/이며 기존 evidence/는 수정 전 기록이다.
