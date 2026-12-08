# 공식 패시브 원문 1단계 연결
상태: found
공식 commit_labeled_0.5.5와 한국어 version_unconfirmed를 분리합니다. 원문 방향은 게임 이동·배분 방향이 아닙니다. 식별 대응은 문장별 효과·버전 동일성 인증이 아닙니다. 빈 stats는 효과 없음이 아닙니다. baseline 0.5 보충·override 적용·경로/포인트 계산·인게임 검증 없음.
공식: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36 · commit_labeled_0.5.5 · https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/bd87e6512c92b868542eddfb1ba4ea8b6dc2da36/data.json
공식 원문: research/character_source_probe/sources/cb2bea1941d74198815c.bin · 수집 2026-09-16T22:51:32.370314+00:00
한국어: snapshot 20260918 · version_unconfirmed · https://poe2db.tw/data/passive-skill-tree/4.5/data_kr.json?5 · 수집 2026-09-18T05:04:36.216262+00:00
한국어 원문: collections/poe2db_korean_passives/20260918/responses/77fa7debd25626bdf0c1.bin
연결 대상 전체 3 · 표시 3 · 생략 0 · 원문 참조 발생 8회

## 지정 노드 — Grenade Damage
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/35653
- 공식 pointer: /nodes/35653
- 원문 key / 내부 id / skill: \["35653", "crossbow9", 35653\]
- 공식 stats 상태: display_strings
- 공식 stats[0]: 12% increased \[Grenade\] Damage
- 한국어 대응: identifier_candidate
- 한국어 후보: 유탄 피해 · ko-tree:20260918:35653 · /nodes/35653
  - stats 상태: display_strings · 귀속: same_source_node_stats
  - 식별 근거: \[{"source\_field": "id", "source\_value": "crossbow9", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 35653, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
  - 한국어 stats[0] 원문: \[Grenade\|유탄\] 피해 12% 증가
- 별도 원문 맥락 예외(인접 대상이 아님): \[{"kind": "duplicate\_node\_edge\_index", "pointer": "/nodes/35653/edges", "value": {"index": 3440, "count": 2}, "reason": "원본 배열 중복 보존"}\]
## 연결 대상 — Grenade Damage
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/35653
- 공식 pointer: /nodes/35653
- 원문 key / 내부 id / skill: \["35653", "crossbow9", 35653\]
- 공식 stats 상태: display_strings
- 공식 stats[0]: 12% increased \[Grenade\] Damage
- 한국어 대응: identifier_candidate
- 한국어 후보: 유탄 피해 · ko-tree:20260918:35653 · /nodes/35653
  - stats 상태: display_strings · 귀속: same_source_node_stats
  - 식별 근거: \[{"source\_field": "id", "source\_value": "crossbow9", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 35653, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
  - 한국어 stats[0] 원문: \[Grenade\|유탄\] 피해 12% 증가
- 별도 원문 맥락 예외(인접 대상이 아님): \[{"kind": "duplicate\_node\_edge\_index", "pointer": "/nodes/35653/edges", "value": {"index": 3440, "count": 2}, "reason": "원본 배열 중복 보존"}\]
- 관계 발생 번호: [0, 2, 4, 6]
## 연결 대상 — Repeating Explosives
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/65468
- 공식 pointer: /nodes/65468
- 원문 key / 내부 id / skill: \["65468", "crossbow10", 65468\]
- 공식 stats 상태: display_strings
- 공식 stats[0]: \[Grenade\|Grenades\] have 15% chance to activate a second time
- 한국어 대응: identifier_candidate
- 한국어 후보: 반복되는 폭발물 · ko-tree:20260918:65468 · /nodes/65468
  - stats 상태: display_strings · 귀속: same_source_node_stats
  - 식별 근거: \[{"source\_field": "id", "source\_value": "crossbow10", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 65468, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
  - 한국어 stats[0] 원문: \[Grenade\|유탄\]이 15%의 확률로 한 번 더 작동
- 관계 발생 번호: [1, 7]
## 연결 대상 — Crossbow Damage
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/3717
- 공식 pointer: /nodes/3717
- 원문 key / 내부 id / skill: \["3717", "crossbow1", 3717\]
- 공식 stats 상태: display_strings
- 공식 stats[0]: 12% increased Damage with \[Crossbow\|Crossbows\]
- 한국어 대응: identifier_candidate
- 한국어 후보: 석궁 피해 · ko-tree:20260918:3717 · /nodes/3717
  - stats 상태: display_strings · 귀속: same_source_node_stats
  - 식별 근거: \[{"source\_field": "id", "source\_value": "crossbow1", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 3717, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
  - 한국어 stats[0] 원문: \[Crossbow\|석궁\] 사용 시 피해 12% 증가
- 관계 발생 번호: [3, 5]

## 원문 관계 근거 — 표시 제한과 무관하게 전체 보존
- {"kind": "out", "pointer": "/nodes/35653/out/0", "reference\_value": "35653", "from\_key": "35653", "to\_key": "35653", "reciprocal\_pointers": \["/nodes/35653/in/0"\], "reciprocity": "present", "occurrence\_id": 0, "target\_key": "35653", "target\_space": "nodes", "self\_loop": true, "status": "resolved\_reference"}
- {"kind": "out", "pointer": "/nodes/35653/out/1", "reference\_value": "65468", "from\_key": "35653", "to\_key": "65468", "reciprocal\_pointers": \["/nodes/65468/in/0"\], "reciprocity": "present", "occurrence\_id": 1, "target\_key": "65468", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "in", "pointer": "/nodes/35653/in/0", "reference\_value": "35653", "from\_key": "35653", "to\_key": "35653", "reciprocal\_pointers": \["/nodes/35653/out/0"\], "reciprocity": "present", "occurrence\_id": 2, "target\_key": "35653", "target\_space": "nodes", "self\_loop": true, "status": "resolved\_reference"}
- {"kind": "in", "pointer": "/nodes/35653/in/1", "reference\_value": "3717", "from\_key": "3717", "to\_key": "35653", "reciprocal\_pointers": \["/nodes/3717/out/1"\], "reciprocity": "present", "occurrence\_id": 3, "target\_key": "3717", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/35653/edges/0", "reference\_value": 3440, "edge\_pointer": "/edges/3440", "edge\_raw": {"from": 35653, "to": 35653}, "from\_key": "35653", "to\_key": "35653", "from\_pointer": "/edges/3440/from", "to\_pointer": "/edges/3440/to", "duplicate\_index\_positions": \["/nodes/35653/edges/0", "/nodes/35653/edges/2"\], "owner\_endpoint": "both", "out\_pointer\_observed": \["/nodes/35653/out/0"\], "in\_pointer\_observed": \["/nodes/35653/in/0"\], "occurrence\_id": 4, "target\_key": "35653", "target\_space": "nodes", "self\_loop": true, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/35653/edges/1", "reference\_value": 3488, "edge\_pointer": "/edges/3488", "edge\_raw": {"from": 3717, "to": 35653}, "from\_key": "3717", "to\_key": "35653", "from\_pointer": "/edges/3488/from", "to\_pointer": "/edges/3488/to", "duplicate\_index\_positions": \["/nodes/35653/edges/1"\], "owner\_endpoint": "to", "out\_pointer\_observed": \["/nodes/3717/out/1"\], "in\_pointer\_observed": \["/nodes/35653/in/1"\], "occurrence\_id": 5, "target\_key": "3717", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/35653/edges/2", "reference\_value": 3440, "edge\_pointer": "/edges/3440", "edge\_raw": {"from": 35653, "to": 35653}, "from\_key": "35653", "to\_key": "35653", "from\_pointer": "/edges/3440/from", "to\_pointer": "/edges/3440/to", "duplicate\_index\_positions": \["/nodes/35653/edges/0", "/nodes/35653/edges/2"\], "owner\_endpoint": "both", "out\_pointer\_observed": \["/nodes/35653/out/0"\], "in\_pointer\_observed": \["/nodes/35653/in/0"\], "occurrence\_id": 6, "target\_key": "35653", "target\_space": "nodes", "self\_loop": true, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/35653/edges/3", "reference\_value": 3441, "edge\_pointer": "/edges/3441", "edge\_raw": {"from": 35653, "to": 65468}, "from\_key": "35653", "to\_key": "65468", "from\_pointer": "/edges/3441/from", "to\_pointer": "/edges/3441/to", "duplicate\_index\_positions": \["/nodes/35653/edges/3"\], "owner\_endpoint": "from", "out\_pointer\_observed": \["/nodes/35653/out/1"\], "in\_pointer\_observed": \["/nodes/65468/in/0"\], "occurrence\_id": 7, "target\_key": "65468", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}

## 관측·미해결 진단
