# PoE2 0.5.5 Universal Corpus — v0.2.2 Hover Hotfix

## 확인된 원인

`detail_snapshot_manifest.json`의 994개 요청이 모두 `HTTP 403: Forbidden`으로 실패했다.
PoE2DB CDN은 기존 application 식별형 User-Agent 요청을 거부했고, 일반 브라우저형
User-Agent와 `Referer: https://poe2db.tw/kr/`를 포함한 공개 hover 요청에는 200을 반환했다.

## 포함 파일

- `scripts/sync_poe2db_hover_details.py`
- `scripts/validate_v0_2.py`
- `DETAIL_SYNC_INSTRUCTIONS.md`

## 적용

이 ZIP의 파일을 기존 `POE2-0.5.5-UNIVERSAL-CORPUS-v0.2` 폴더에 같은 상대경로로
덮어쓴다.

먼저 소수 요청을 시험한다.

```powershell
py scripts\sync_poe2db_hover_details.py --limit 3
```

예상 결과는 `failed: 0`, `downloaded_ok: 3`이다. 성공하면 전체 수집을 실행한다.

```powershell
py scripts\sync_poe2db_hover_details.py
py scripts\validate_v0_2.py
```

`--limit 3` 실행은 detail manifest를 3건짜리로 교체하지만, 뒤의 전체 실행이 다시
994건 manifest를 생성한다. 시험에서 받은 3개 HTML은 전체 실행 때 재사용된다.

## validator 변경

기존 validator는 `detail_snapshot_manifest.json`을 검사하지 않아 994건 전부 실패를
출력에 반영하지 못했다. 수정본은 다음을 별도로 검사한다.

- detail manifest record/status 합계
- 994 distinct URL 기준
- 저장 HTML 존재 여부, byte size, SHA-256
- SQLite의 실패 row와 비어 있지 않은 상세 텍스트

기존 RePoE 404 3건은 이 hotfix의 수정 대상이 아니므로 source gap으로 유지된다.
