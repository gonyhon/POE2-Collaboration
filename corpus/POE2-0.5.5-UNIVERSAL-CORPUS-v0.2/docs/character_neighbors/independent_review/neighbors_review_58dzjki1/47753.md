# 공식 패시브 원문 1단계 연결
상태: found
공식 commit_labeled_0.5.5와 한국어 version_unconfirmed를 분리합니다. 원문 방향은 게임 이동·배분 방향이 아닙니다. 식별 대응은 문장별 효과·버전 동일성 인증이 아닙니다. 빈 stats는 효과 없음이 아닙니다. baseline 0.5 보충·override 적용·경로/포인트 계산·인게임 검증 없음.
공식: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36 · commit_labeled_0.5.5 · https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/bd87e6512c92b868542eddfb1ba4ea8b6dc2da36/data.json
공식 원문: research/character_source_probe/sources/cb2bea1941d74198815c.bin · 수집 2026-09-16T22:51:32.370314+00:00
한국어: snapshot 20260918 · version_unconfirmed · https://poe2db.tw/data/passive-skill-tree/4.5/data_kr.json?5 · 수집 2026-09-18T05:04:36.216262+00:00
한국어 원문: collections/poe2db_korean_passives/20260918/responses/77fa7debd25626bdf0c1.bin
연결 대상 전체 2 · 표시 2 · 생략 0 · 원문 참조 발생 4회

## 지정 노드 — Fire Penetration
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/47753
- 공식 pointer: /nodes/47753
- 원문 key / 내부 id / skill: \["47753", "fire48", 47753\]
- 공식 stats 상태: display_strings
- 공식 stats[0]: Damage \[Penetration\|Penetrates\] 8% \[Resistances\|Fire Resistance\]
- 한국어 대응: identifier_candidate
- 한국어 후보: 화염 관통 · ko-tree:20260918:47753 · /nodes/47753
  - stats 상태: display_strings · 귀속: same_source_node_stats
  - 식별 근거: \[{"source\_field": "id", "source\_value": "fire48", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 47753, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
  - 한국어 stats[0] 원문: 피해가 \[Fire\|화염\] 저항 8% \[Penetration\|관통\]
## 연결 대상 — Molten Carapace
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/51868
- 공식 pointer: /nodes/51868
- 원문 key / 내부 id / skill: \["51868", "ignite\_mitigation4", 51868\]
- 공식 stats 상태: display_strings
- 공식 stats[0]: 50% increased \[Armour\] while \[Ignite\|Ignited\]
- 공식 stats[1]: +2% to \[MaximumResistances\|Maximum Fire Resistance\] while \[Ignite\|Ignited\]
- 공식 stats[2]: 50% increased \[Fire\] Damage while \[Ignite\|Ignited\]
- 한국어 대응: identifier_candidate
- 한국어 후보: 녹아내린 갑각 · ko-tree:20260918:51868 · /nodes/51868
  - stats 상태: display_strings · 귀속: same_source_node_stats
  - 식별 근거: \[{"source\_field": "id", "source\_value": "ignite\_mitigation4", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 51868, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
  - 한국어 stats[0] 원문: \[Ignite\|점화\] 상태일 때 \[Armour\|방어도\] 50% 증가
  - 한국어 stats[1] 원문: \[Ignite\|점화\] 상태일 때 \[MaximumResistances\|최대 화염 저항\] +2%
  - 한국어 stats[2] 원문: \[Ignite\|점화\] 상태일 때 \[Fire\|화염\] 피해 50% 증가
- 관계 발생 번호: [0, 3]
## 연결 대상 — Fire Damage and Armour 
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/64819
- 공식 pointer: /nodes/64819
- 원문 key / 내부 id / skill: \["64819", "ignite\_mitigation2", 64819\]
- 공식 stats 상태: display_strings
- 공식 stats[0]: 6% increased \[Fire\] Damage
- 공식 stats[1]: 10% increased \[Armour\]
- 한국어 대응: identifier_candidate
- 한국어 후보: 화염 피해 및 방어도 · ko-tree:20260918:64819 · /nodes/64819
  - stats 상태: display_strings · 귀속: same_source_node_stats
  - 식별 근거: \[{"source\_field": "id", "source\_value": "ignite\_mitigation2", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 64819, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
  - 한국어 stats[0] 원문: \[Fire\|화염\] 피해 6% 증가
  - 한국어 stats[1] 원문: \[Armour\|방어도\] 10% 증가
- 관계 발생 번호: [1, 2]

## 원문 관계 근거 — 표시 제한과 무관하게 전체 보존
- {"kind": "out", "pointer": "/nodes/47753/out/0", "reference\_value": "51868", "from\_key": "47753", "to\_key": "51868", "reciprocal\_pointers": \["/nodes/51868/in/0"\], "reciprocity": "present", "occurrence\_id": 0, "target\_key": "51868", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "in", "pointer": "/nodes/47753/in/0", "reference\_value": "64819", "from\_key": "64819", "to\_key": "47753", "reciprocal\_pointers": \["/nodes/64819/out/0"\], "reciprocity": "present", "occurrence\_id": 1, "target\_key": "64819", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/47753/edges/0", "reference\_value": 252, "edge\_pointer": "/edges/252", "edge\_raw": {"from": 64819, "to": 47753, "orbit": 2, "orbitX": -11615.7, "orbitY": -2107.29}, "from\_key": "64819", "to\_key": "47753", "from\_pointer": "/edges/252/from", "to\_pointer": "/edges/252/to", "duplicate\_index\_positions": \["/nodes/47753/edges/0"\], "owner\_endpoint": "to", "out\_pointer\_observed": \["/nodes/64819/out/0"\], "in\_pointer\_observed": \["/nodes/47753/in/0"\], "occurrence\_id": 2, "target\_key": "64819", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/47753/edges/1", "reference\_value": 215, "edge\_pointer": "/edges/215", "edge\_raw": {"from": 47753, "to": 51868, "orbit": 5, "orbitX": -11071.3, "orbitY": -2076.74}, "from\_key": "47753", "to\_key": "51868", "from\_pointer": "/edges/215/from", "to\_pointer": "/edges/215/to", "duplicate\_index\_positions": \["/nodes/47753/edges/1"\], "owner\_endpoint": "from", "out\_pointer\_observed": \["/nodes/47753/out/0"\], "in\_pointer\_observed": \["/nodes/51868/in/0"\], "occurrence\_id": 3, "target\_key": "51868", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}

## 관측·미해결 진단
