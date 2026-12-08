# Jewels 하위 읽기층 스키마

입력은 raw/gemling_table/jewels.json이며 snapshot_manifest.json의 URL·시각·바이트·SHA-256과 대조한다. 원문 version=0.5, source 표기와 실제 취득 URL을 별도 보존한다. snapshot_target=0.5.5를 입력 버전으로 사용하지 않는다.

derived/jewel_reference/index.json의 records는 cluster 배열 요소3개, crafted_mods 배열 요소377개, timeless 객체1개다. 원래 배열 순서·자료형·빈 값·중첩 필드 전체는 raw_value에 유지한다. record_id는 `jewels:0.5:`+원문 JSON pointer이며 게임 ID가 아니다. timeless의 node_count=231은 저장 설명의 값이고 231노드 원문을 확보했다는 뜻이 아니다. cluster.skills의55개 하위 항목은 각 소유 묶음 안에 유지하고 pointer 검색 시 소유 묶음 전체를 반환한다.

regular_bases9행은 기존 bases.json의 원문 필드 투영과 일치하며 현재 Base Items에서 별도9베이스 표현을 조회할 수 있다. unique_jewels7행은 uniques.json/items의 동일 원문 값과 일치한다. 이16행을 새 검색 레코드로 복제하지 않고 existing_read_paths에 기존 조회와 원문 pointer를 안내한다. 검증 결과에 실제 baseline 배열 위치를 기록했다. 서로 다른 snapshot 사이 동일 항목 확정 근거로 사용하지 않는다.

crafted_mods의 모든 ID가 RePoE mod 키에도 존재하지만 저장 0.5의 type/group/level/mods를 현재 generation_type/groups/required_level/stats와 합치지 않는다. 필드 차이와 버전 차이가 남아 있어 별도 원문을 제공하며 효과 동일성을 확정하지 않는다. cluster·timeless의 현행 PoE2 포함·작동 여부는 미확정이다.

일반 문구 검색은 원문 문자열만 순회한다. 수치/null/빈 객체를 문자열로 합성해 검색하지 않으며 출력에는 그대로 남긴다. match_evidence는 원래 문자열·pointer·exact/casefold_substring을 기록한다. found/not_found와 total/shown/omitted를 제공한다. 선택된 레코드 내부 값은 생략하지 않는다. Markdown은 JSON 코드 블록으로 특수문자를 보존하며 원문에 backtick이 있으면 더 긴 fence를 사용한다.

하위 pointer 검색은 /로 시작하는 입력에 한정하며 원본 JSON에서 ~0/~1 토큰을 해석하고 실제 객체 key·배열 인덱스를 순회한다. 문자열 접두사만으로 소유자를 선택하지 않는다. 컨테이너·수치·null 등 실제 위치도 허용하되 읽기층 소유 레코드가 없으면 not_found다. input_pointer(입력), source_pointer(원문에서 확인된 위치), owner_record_pointer(반환 전체 묶음), source_path, source_value_type 및 source_json_pointer_exact 모드를 별도 표시한다. 원문 값이나 파생 자료는 재생성하지 않는다.
