# PoE2DB Detail Sync — 다음 단계

현재 v0.2에는 **목록과 구조화 baseline**이 들어 있습니다.  
스킬/보조젬의 현재 0.5.5 상세 툴팁까지 고정하려면 한 번 더 실행합니다.

## 실행

v0.2 압축을 푼 폴더에서 PowerShell:

```powershell
py scripts\sync_poe2db_hover_details.py
```

기본값은 **한 번에 하나씩**, 요청 사이 **0.8초 대기**, 기존 파일은 재사용입니다.

현재 스냅샷의 HTML 링크 파서 기준:
- Skill hover: 426
- Support hover: 557
- Lineage 페이지에서 대상 slug와 일치한 hover ref: 87
- 중복 제거한 전체 URL: **994**

Skill 목록 427과 hover ref 426의 차이, Lineage 목록 77과 hover ref 87의 차이는
수집 실패가 아니라 별도 의미론 감사 대상입니다. 이 수치는 COMPLETE 선언 근거가 아닙니다.

따라서 수 분~수십 분 걸릴 수 있습니다. 창을 닫지만 않으면 됩니다.

중간에 네트워크 오류가 나도 다시 같은 명령을 실행하면 이미 받은 파일은 건너뜁니다.

완료 뒤 생성:
- `raw/poe2db_hover/*.html`
- `detail_snapshot_manifest.json`
- SQLite `poe2db_hover_details` 테이블

완료 후:

```powershell
py scripts\validate_v0_2.py
```

그 뒤 폴더 전체를 ZIP으로 압축해 다시 올리면, 다음 감사에서 상세 데이터까지 검산합니다.
