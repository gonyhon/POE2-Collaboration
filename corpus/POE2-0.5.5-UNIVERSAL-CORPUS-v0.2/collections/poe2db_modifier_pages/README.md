# PoE2DB Modifiers 후보 원문 collection

**AUDITED_PARTIAL · 원문 및 manifest 확보 단계.** 전체 정규화·조회 통합·운영 DB 병합 산출물이 아니다.

입력은 `research/modifier_source_probe/candidates.json`의 기존 78개 URL다. 수집 전에 저장된 Modifiers 원문에 있는 `#ModifiersCalc` 링크 집합과 다시 비교한다. 입력 후보 파일의 해시와 원문 출처를 manifest에 보존한다. 후보 목록을 수정하거나 다른 링크를 따라 확장하지 않는다.

- `html/*.html`: 응답 원문 바이트. HTTP 오류 응답도 받았다면 같은 방식으로 보존한다.
- `manifest.json`: 후보별 요청 URL·최종 URL·UTC collected_at·HTTP 상태·바이트 수·SHA-256·원문 경로·후보 출처 링크·언어 전환 링크·수집 방식·데이터 검증 상태.
- `validation.json`: 후보 누락/중복 및 저장 바이트/해시 검증·상태 집계.
- `REPORT.md`: 실제 실행 및 원본 보존 결과.

`candidate_status`는 `success`(HTTP 200 및 내장 데이터 구조 확인), `access_failure`(401/403), `response_anomaly`(기타 HTTP·요청 오류 또는 데이터 검증 미완료), `unprocessed`를 구분한다. `http_success`와 `data_status`를 별도 제공한다. `parsing_unsupported`는 원문 부재가 아니며 다음 후보의 요청을 막지 않는다.

데이터 검증은 PoE2DB 제목과 안전한 JSON 추출, ModsView의 baseitem 객체·category 배열 존재를 확인하는 구조 검사다. 전체 행·mod ID·번역·효과 정확성 검증은 후속 정규화 단계다. `page_contexts`는 출처의 baseitem 객체를 점검용으로 남긴 것이며 새 게임 관계를 계산한 결과가 아니다.

`acquisition=reused`는 기존 대표 manifest와 바이트를 검증해 복사한 응답이다. `reused_source`에 원래 record 전체를 보존하며 collected_at·SHA-256을 바꾸지 않는다. 신규 응답은 `acquisition=new`, `version_status=version_unconfirmed`다. 기존 재사용 응답도 version_unconfirmed 상태를 유지한다.

실행/재개(프로젝트 루트):

```powershell
$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
& $python -X utf8 -B scripts/collect_modifier_pages.py --delay 1.5
& $python -X utf8 -B scripts/collect_modifier_pages.py --verify-only
```

순차 요청이며 새 요청 시작 간격은 최소 1.5초(기본값)다. 응답마다 manifest를 저장한다. 재개 시 기존 응답의 해시·바이트를 검증하고 미처리 후보만 요청한다. 완료/실패 응답을 자동 재요청하지 않는다. `--max-pages`로 한 실행의 처리 수를 제한할 수 있다. 후보 밖 리디렉션은 따라가지 않으며 Location은 기록한다. 언어 전환 링크와 CDN hover는 원문에 남지만 요청하지 않는다. 접근 통제를 우회하지 않는다.
