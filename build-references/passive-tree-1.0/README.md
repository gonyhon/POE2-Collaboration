# 1.0.0 패시브 트리 데이터 (공식)
- **드루이드 오라클 식물 치명타판(2026-12-17):** druid-plant-crit-levelup-order.md, vaal-link-druid-plant-crit-lv90.txt, druid_plant_crit_lv90.pobcode, final-druid-plant-crit-lv90.json. 도구 sweep_crit.py·gen_plant_crit.py·tables.py(한글명 ko-names-0.5-by-stringid.json: 0.5 한국어 트리를 내부 ID로 대응).
- **드루이드 오라클 식물(2026-12-17, 개정 1: 시전 속도 반영 재최적화):** druid-plant-levelup-order.md, vaal-link-druid-plant-lv90.txt, druid_plant_lv90.pobcode, final-druid-plant-lv90.json. 도구 plant_val.py·plant_pcst.py·gen_plant.py (`POE_CLASS=Druid POE_ASC=Druid1`로 실행). 지수 일관 최적화 fair_pcst.py·sweep_nc.py, 치명타판 비교 compare_crit.py·plant_val_crit.py·plant_pcst_crit.py, 1차안 노드 sel-druid-plant-r1.json. graph.py·plan.py는 이 날부터 `POE_ASC` 환경변수로 전직 전용 노드를 고른다(기본 Shadow2, 기존 결과 불변).
- **현행(2026-12-15): G2(냉기 엔진)** — shadow-trap-levelup-order-g2.md, vaal-link-lv90-g2.txt, shadow_trap_lv90_g2.pobcode, final-lv90-ilp-h-R6-nofire-keepg66.json. G와 1~94점 동일, 95점부터 메아리 화염 → 다가오는 대재난(엮는 자의 덫 제외, F238).
- 이전(2026-12-13): 6차안 G(혼합안 보수) — shadow-trap-levelup-order-g.md, vaal-link-lv90-g.txt, shadow_trap_lv90_g.pobcode, final-lv90-ilp-h-R6-lockcdr2.json (전수 재점검 실행 7 채택, ../shadow-trap-tree-fullscope-recheck-2026-12-13.md). 이전 5차안 F(order-lv90-f.json 등)와 4차안 D는 참고용.

- 원본: https://github.com/grindinggear/poe2-skilltree-export (GGG 공식), 커밋 73854d1d3484e99dac5a4f82f3b6e0ab9ee45c18 "1.0.0 preview", 2026-12-11 13:09 +1300
- data-1.0.0-preview.json: 원본 data.json 그대로 복사 (노드 5,593개, 키스톤 38개, 보석 소켓 67개, 전직 노드 505개)
- nodes-all.tsv: 모든 노드를 한 줄씩 풀어 쓴 표(노드 ID, 종류, 전직 ID, 이름, 효과). 효과의 [키워드|표시] 표기는 표시 문구로 바꿈
- notables_by_angle.txt: 노터블·키스톤·보석 소켓 1,169개를 트리 위치(정북 0°, 시계 방향 각도와 중심 거리) 순으로 정렬. 쉐도우·몽크 시작점은 약 60°
- graph.py / plan.py: 연결 그래프와 최단 경로 계산 도구(Python 3, 이 폴더에서 실행). 2026-12-11부터 graph.py가 쉐도우 전용 노드 치환(classes[Shadow].overridePairs → skillOverrides)을 적용한다
- pcst_def.py / order_c.py / gen_c.py: 생존 하한 정수계획, 완성 트리 안 찍는 순서, PoB·순서표 생성. konames-20260918.json: 노드 ID → 한글 이름(코퍼스 2026-09-18 한국어 트리, 1.0 신규·치환 노드는 poe2db에서 보충)
- shadow-trap-plan-lv90-c.md: 쉐도우 인필트레이터 덫 트리 **3차안 C(현행, Lv90 113점, 생존 하한 + 쉐도우 노드 치환 정정)** (vaal-link-lv90-c.txt, shadow_trap_lv90_c.pobcode, 순서: shadow-trap-levelup-order-c.md)
- shadow-trap-plan-lv90.md: 2차안(참고). **쉐도우 전용 노드 치환 없이 몽크 문구로 평가한 오류가 있음**
- shadow-trap-plan.md: 1차안(Lv100 123점, 참고) (vaal-link.txt, shadow_trap_tree.pobcode)
- pcst.py(가치 최대화 정수계획) / steiner.py(최소 점수 계산): pulp 2.x + HiGHS 필요. stages-123.json, final-lv90.json은 계산 결과

## 확인 범위
- Claude가 노터블·키스톤·보석 소켓 1,169개 문구를 전부 읽었다(2026-12-11). 작은 노드는 종류별로 집계해 읽었다.
- 쉐도우 전직(Assassin/Infiltrator)·듀얼리스트 전직(Master at Arms/Knight) 문구는 ../ascendancies-1.0/tree-export-diff.md 에서 대조했다.
- "preview" 표기이므로 출시판과 다를 수 있다.
