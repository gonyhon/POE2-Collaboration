# 목걸이 주입 카드 조회 스키마

입력은 enchantment_scope_probe manifest의 한국어 Liquid Emotions HTML 한 응답이다. `derived/liquid_recipes/records.json`은 source, containers, records, counts를 제공하며 unresolved.json에는 해석 공백을 남긴다.

- 범위: `div#액체감정Passives`, `div#액체감정OnlyPassives` 안의 단일 `row-cols-1` grid의 **직접 자식 전체**. 제목의 수를 기대값으로 고정하지 않는다. 전용 Passives 탭·주입 설명·재료 링크 카드가 포함 근거다. 페이지의 다른 재료/지도/주얼/관련 아이템 영역은 대상이 아니다. 필수 컨테이너/grid 부재·복수는 생성 실패로 처리한다.
- source_row_id: `liquid:<원본 SHA 접두부>:<container ID>:<0부터 카드 순서>`. 게임 ID가 아니다. snapshot 바이트가 바뀌면 다른 출처로 취급한다.
- location: 원본 바이트를 UTF-8로 해독한 문자열의 character_start/end(끝 제외). **CRLF를 LF로 바꾸지 않은 문자열 기준**, 바이트 offset 아님. raw_html은 해당 범위 원문 그대로다.
- result_passives: 제목 직계 블록의 PassiveSkills 링크. 확보 이름/href/해석 URL/hover/전체 속성/html/위치. 이미지 링크나 효과 본문의 추가 패시브 링크를 결과로 혼입하지 않는다. 복수 제목은 모두 유지하고 상태 표시한다.
- materials: property 블록의 BlightCraftingItems 링크를 표시 순서대로 보존. display_index는 0부터 시작한다. 같은 링크 반복을 제거하지 않는다. 이름·href·URL·hover·원문 속성과 위치를 유지한다. Metadata로 변환하지 않는다.
- blocks: 본문 직계 블록 모두를 원래 순서로 보존. result_title/recipe/effect/additional_property/separator/unclassified_preserved. effect는 implicitMod 블록이고 다른 property(숙련 등)도 보존한다. HTML과 표시 text를 분리하며 숫자·조건·문구 순서·br 줄바꿈을 유지한다.
- source_card: 지원 구조로 읽은 카드. incomplete_or_unsupported: 제목/본문/재료/효과 부재 또는 미지원 블록이 있는 카드. 원문은 삭제하지 않는다. 효과 미기재는 효과 없음이 아니다. 현재 입력에서는 이 상태 0카드다.
- identity_link.page_link_only: 현재 카드에 명시 id/skill/hash 없음. nodes/skillOverrides·기존 한국어 트리 후보는 생성하지 않는다. hover 해시는 게임 식별자가 아니다. 이름·URL 유사도로 연결하지 않는다.
- detail_status=not_acquired_in_this_recipe_layer: 이 층은 목록 카드만 확보. 다른 collection 전체의 상세 보유 여부를 단정하지 않는다.
- 검색 JSON: found/not_found, search_mode, source, total/shown/omitted(카드 단위), results. 제한은 카드 내부 필드를 자르지 않는다. Markdown도 동일 범위·상태를 표시하며 특수문자를 escape한다.

수집 시각·원본 URL/해시·version_unconfirmed는 source에 보존한다. Enchantments 분류 확정, 게임 적용·공식 버전 동일성·표시 순서 필수성 판단은 하지 않는다.
