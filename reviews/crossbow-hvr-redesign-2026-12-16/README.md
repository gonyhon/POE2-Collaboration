# 석궁 HVR 새 설계 분석 자료 (2026-12-16, Claude)

빌드 문서: build-references/crossbow-1.0/hvr-deadeye-boss-2026-12-16.md

| 파일 | 내용 |
|---|---|
| dump_pn.py | 패치 델타 JSON → `E{순번} 본문` 줄(순번은 entries 배열을 1부터 셈). 문서의 E번호 기준 |
| load.py, gems.py | PoB-PoE2(ea2dafd) Lua 스킬·젬 데이터를 JSON으로(lupa 필요, 경로는 /tmp/pob 기준) |
| bfs.py, dist.py, steiner.py | PoB TreeData/1_0 트리 그래프, 시작점별 노터블 거리, 탐욕 경로 점수 |
| model.py, model-output.txt | HVR 보스 루프 상대 모델(추정, 실제 DPS 아님) |

스크립트의 /tmp 경로는 작업 세션 임시 경로다. PoB 저장소를 ea2dafd로 받아 경로를 맞추면 재현된다.
