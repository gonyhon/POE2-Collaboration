# 공식 패시브 원문 1단계 연결
상태: found_with_observations
공식 commit_labeled_0.5.5와 한국어 version_unconfirmed를 분리합니다. 원문 방향은 게임 이동·배분 방향이 아닙니다. 식별 대응은 문장별 효과·버전 동일성 인증이 아닙니다. 빈 stats는 효과 없음이 아닙니다. baseline 0.5 보충·override 적용·경로/포인트 계산·인게임 검증 없음.
공식: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36 · commit_labeled_0.5.5 · https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/bd87e6512c92b868542eddfb1ba4ea8b6dc2da36/data.json
공식 원문: research/character_source_probe/sources/cb2bea1941d74198815c.bin · 수집 2026-09-16T22:51:32.370314+00:00
한국어: snapshot 20260918 · version_unconfirmed · https://poe2db.tw/data/passive-skill-tree/4.5/data_kr.json?5 · 수집 2026-09-18T05:04:36.216262+00:00
한국어 원문: collections/poe2db_korean_passives/20260918/responses/77fa7debd25626bdf0c1.bin
연결 대상 전체 6 · 표시 6 · 생략 0 · 원문 참조 발생 12회

## 지정 노드 — 원문 이름 미기재
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/root
- 공식 pointer: /nodes/root
- 원문 key / 내부 id / skill: \["root", null, null\]
- 공식 stats 상태: absent
- 한국어 대응: no_identifier_candidate
- 별도 원문 맥락 예외(인접 대상이 아님): \[{"kind": "unresolved\_reference", "pointer": "/nodes/root/group", "value": 0, "reason": "원본 명시 참조의 후보 부재 또는 복수 후보; 사용 불가를 의미하지 않음", "relation\_id": "bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/root/group:group", "side": "target", "searched\_areas": \["groups"\], "candidates": \[\]}\]
## 연결 대상 — RANGER
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/50459
- 공식 pointer: /nodes/50459
- 원문 key / 내부 id / skill: \["50459", "ranger596", 50459\]
- 공식 stats 상태: empty_array
- 한국어 대응: identifier_candidate
- 한국어 후보: 레인저 · ko-tree:20260918:50459 · /nodes/50459
  - stats 상태: empty_array · 귀속: no_display_effects_extracted
  - 식별 근거: \[{"source\_field": "id", "source\_value": "ranger596", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 50459, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
- 관계 발생 번호: [0, 6]
## 연결 대상 — MARAUDER
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/47175
- 공식 pointer: /nodes/47175
- 원문 key / 내부 id / skill: \["47175", "marauder594", 47175\]
- 공식 stats 상태: empty_array
- 한국어 대응: identifier_candidate
- 한국어 후보: 머라우더 · ko-tree:20260918:47175 · /nodes/47175
  - stats 상태: empty_array · 귀속: no_display_effects_extracted
  - 식별 근거: \[{"source\_field": "id", "source\_value": "marauder594", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 47175, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
- 관계 발생 번호: [1, 7]
## 연결 대상 — DUELIST
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/50986
- 공식 pointer: /nodes/50986
- 원문 key / 내부 id / skill: \["50986", "duelist597", 50986\]
- 공식 stats 상태: empty_array
- 한국어 대응: identifier_candidate
- 한국어 후보: 듀얼리스트 · ko-tree:20260918:50986 · /nodes/50986
  - stats 상태: empty_array · 귀속: no_display_effects_extracted
  - 식별 근거: \[{"source\_field": "id", "source\_value": "duelist597", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 50986, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
- 관계 발생 번호: [2, 8]
## 연결 대상 — TEMPLAR
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/61525
- 공식 pointer: /nodes/61525
- 원문 key / 내부 id / skill: \["61525", "templar598", 61525\]
- 공식 stats 상태: empty_array
- 한국어 대응: identifier_candidate
- 한국어 후보: 템플러 · ko-tree:20260918:61525 · /nodes/61525
  - stats 상태: empty_array · 귀속: no_display_effects_extracted
  - 식별 근거: \[{"source\_field": "id", "source\_value": "templar598", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 61525, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
- 관계 발생 번호: [3, 9]
## 연결 대상 — WITCH
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/54447
- 공식 pointer: /nodes/54447
- 원문 key / 내부 id / skill: \["54447", "witch595", 54447\]
- 공식 stats 상태: empty_array
- 한국어 대응: identifier_candidate
- 한국어 후보: 위치 · ko-tree:20260918:54447 · /nodes/54447
  - stats 상태: empty_array · 귀속: no_display_effects_extracted
  - 식별 근거: \[{"source\_field": "id", "source\_value": "witch595", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 54447, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
- 관계 발생 번호: [4, 10]
## 연결 대상 — SIX
- 공식 record_id: bd87e6512c92b868542eddfb1ba4ea8b6dc2da36:/nodes/44683
- 공식 pointer: /nodes/44683
- 원문 key / 내부 id / skill: \["44683", "six704", 44683\]
- 공식 stats 상태: empty_array
- 한국어 대응: identifier_candidate
- 한국어 후보: 6 · ko-tree:20260918:44683 · /nodes/44683
  - stats 상태: empty_array · 귀속: no_display_effects_extracted
  - 식별 근거: \[{"source\_field": "id", "source\_value": "six704", "official\_field": "id", "comparison": "identifier\_string\_match"}, {"source\_field": "skill", "source\_value": 44683, "official\_field": "skill", "comparison": "identifier\_string\_match"}\]
- 관계 발생 번호: [5, 11]

## 원문 관계 근거 — 표시 제한과 무관하게 전체 보존
- {"kind": "out", "pointer": "/nodes/root/out/0", "reference\_value": "50459", "from\_key": "root", "to\_key": "50459", "reciprocal\_pointers": \[\], "reciprocity": "absent", "occurrence\_id": 0, "target\_key": "50459", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "out", "pointer": "/nodes/root/out/1", "reference\_value": "47175", "from\_key": "root", "to\_key": "47175", "reciprocal\_pointers": \[\], "reciprocity": "absent", "occurrence\_id": 1, "target\_key": "47175", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "out", "pointer": "/nodes/root/out/2", "reference\_value": "50986", "from\_key": "root", "to\_key": "50986", "reciprocal\_pointers": \[\], "reciprocity": "absent", "occurrence\_id": 2, "target\_key": "50986", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "out", "pointer": "/nodes/root/out/3", "reference\_value": "61525", "from\_key": "root", "to\_key": "61525", "reciprocal\_pointers": \[\], "reciprocity": "absent", "occurrence\_id": 3, "target\_key": "61525", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "out", "pointer": "/nodes/root/out/4", "reference\_value": "54447", "from\_key": "root", "to\_key": "54447", "reciprocal\_pointers": \[\], "reciprocity": "absent", "occurrence\_id": 4, "target\_key": "54447", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "out", "pointer": "/nodes/root/out/5", "reference\_value": "44683", "from\_key": "root", "to\_key": "44683", "reciprocal\_pointers": \[\], "reciprocity": "absent", "occurrence\_id": 5, "target\_key": "44683", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/root/edges/0", "reference\_value": 0, "edge\_pointer": "/edges/0", "edge\_raw": {"from": "root", "to": 50459}, "from\_key": "root", "to\_key": "50459", "from\_pointer": "/edges/0/from", "to\_pointer": "/edges/0/to", "duplicate\_index\_positions": \["/nodes/root/edges/0"\], "owner\_endpoint": "from", "out\_pointer\_observed": \["/nodes/root/out/0"\], "in\_pointer\_observed": \[\], "occurrence\_id": 6, "target\_key": "50459", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/root/edges/1", "reference\_value": 1, "edge\_pointer": "/edges/1", "edge\_raw": {"from": "root", "to": 47175}, "from\_key": "root", "to\_key": "47175", "from\_pointer": "/edges/1/from", "to\_pointer": "/edges/1/to", "duplicate\_index\_positions": \["/nodes/root/edges/1"\], "owner\_endpoint": "from", "out\_pointer\_observed": \["/nodes/root/out/1"\], "in\_pointer\_observed": \[\], "occurrence\_id": 7, "target\_key": "47175", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/root/edges/2", "reference\_value": 2, "edge\_pointer": "/edges/2", "edge\_raw": {"from": "root", "to": 50986}, "from\_key": "root", "to\_key": "50986", "from\_pointer": "/edges/2/from", "to\_pointer": "/edges/2/to", "duplicate\_index\_positions": \["/nodes/root/edges/2"\], "owner\_endpoint": "from", "out\_pointer\_observed": \["/nodes/root/out/2"\], "in\_pointer\_observed": \[\], "occurrence\_id": 8, "target\_key": "50986", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/root/edges/3", "reference\_value": 3, "edge\_pointer": "/edges/3", "edge\_raw": {"from": "root", "to": 61525}, "from\_key": "root", "to\_key": "61525", "from\_pointer": "/edges/3/from", "to\_pointer": "/edges/3/to", "duplicate\_index\_positions": \["/nodes/root/edges/3"\], "owner\_endpoint": "from", "out\_pointer\_observed": \["/nodes/root/out/3"\], "in\_pointer\_observed": \[\], "occurrence\_id": 9, "target\_key": "61525", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/root/edges/4", "reference\_value": 4, "edge\_pointer": "/edges/4", "edge\_raw": {"from": "root", "to": 54447}, "from\_key": "root", "to\_key": "54447", "from\_pointer": "/edges/4/from", "to\_pointer": "/edges/4/to", "duplicate\_index\_positions": \["/nodes/root/edges/4"\], "owner\_endpoint": "from", "out\_pointer\_observed": \["/nodes/root/out/4"\], "in\_pointer\_observed": \[\], "occurrence\_id": 10, "target\_key": "54447", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}
- {"kind": "edges", "pointer": "/nodes/root/edges/5", "reference\_value": 5, "edge\_pointer": "/edges/5", "edge\_raw": {"from": "root", "to": 44683}, "from\_key": "root", "to\_key": "44683", "from\_pointer": "/edges/5/from", "to\_pointer": "/edges/5/to", "duplicate\_index\_positions": \["/nodes/root/edges/5"\], "owner\_endpoint": "from", "out\_pointer\_observed": \["/nodes/root/out/5"\], "in\_pointer\_observed": \[\], "occurrence\_id": 11, "target\_key": "44683", "target\_space": "nodes", "self\_loop": false, "status": "resolved\_reference"}

## 관측·미해결 진단
- {"kind": "asymmetric\_out\_in", "pointer": "/nodes/root/out/0", "expected\_reciprocal\_field": "/nodes/50459/in", "source\_exception\_not\_repaired": true}
- {"kind": "asymmetric\_out\_in", "pointer": "/nodes/root/out/1", "expected\_reciprocal\_field": "/nodes/47175/in", "source\_exception\_not\_repaired": true}
- {"kind": "asymmetric\_out\_in", "pointer": "/nodes/root/out/2", "expected\_reciprocal\_field": "/nodes/50986/in", "source\_exception\_not\_repaired": true}
- {"kind": "asymmetric\_out\_in", "pointer": "/nodes/root/out/3", "expected\_reciprocal\_field": "/nodes/61525/in", "source\_exception\_not\_repaired": true}
- {"kind": "asymmetric\_out\_in", "pointer": "/nodes/root/out/4", "expected\_reciprocal\_field": "/nodes/54447/in", "source\_exception\_not\_repaired": true}
- {"kind": "asymmetric\_out\_in", "pointer": "/nodes/root/out/5", "expected\_reciprocal\_field": "/nodes/44683/in", "source\_exception\_not\_repaired": true}
- {"kind": "edge\_out\_in\_representation\_gap", "pointer": "/nodes/root/edges/0", "edge\_pointer": "/edges/0", "out\_pointers": \["/nodes/root/out/0"\], "in\_pointers": \[\]}
- {"kind": "edge\_out\_in\_representation\_gap", "pointer": "/nodes/root/edges/1", "edge\_pointer": "/edges/1", "out\_pointers": \["/nodes/root/out/1"\], "in\_pointers": \[\]}
- {"kind": "edge\_out\_in\_representation\_gap", "pointer": "/nodes/root/edges/2", "edge\_pointer": "/edges/2", "out\_pointers": \["/nodes/root/out/2"\], "in\_pointers": \[\]}
- {"kind": "edge\_out\_in\_representation\_gap", "pointer": "/nodes/root/edges/3", "edge\_pointer": "/edges/3", "out\_pointers": \["/nodes/root/out/3"\], "in\_pointers": \[\]}
- {"kind": "edge\_out\_in\_representation\_gap", "pointer": "/nodes/root/edges/4", "edge\_pointer": "/edges/4", "out\_pointers": \["/nodes/root/out/4"\], "in\_pointers": \[\]}
- {"kind": "edge\_out\_in\_representation\_gap", "pointer": "/nodes/root/edges/5", "edge\_pointer": "/edges/5", "out\_pointers": \["/nodes/root/out/5"\], "in\_pointers": \[\]}
