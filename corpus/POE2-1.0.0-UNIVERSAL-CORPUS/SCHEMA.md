# 현재 1.0 변경층 안내

[공식 공지 원문·관계·검색 스키마 2](docs/release_1_0/SCHEMA.md)를 먼저 읽는다. 아래는 기존 Fact/Patch/Human/Build 설계 및 역사 스키마이며 기존 자료를 1.0으로 재판정하지 않는다.

---

# Universal Corpus Schema

## 1. 설계 원칙

Universal Corpus는 **Fact layer / Patch layer / Human layer / Build layer**를 분리합니다.

### Fact layer
원본 export 또는 PoE2DB snapshot.

### Patch layer
공식 패치에서 확인된 변경만 별도 delta로 기록.

### Human layer
Fact를 압축해 사람이 찾기 쉽게 만든 요약. 새로운 게임 사실을 임의 생성하지 않음.

### Build layer
특정 빌드 판단. Universal Corpus와 별도 파일로 관리.

---

## 2. SQLite 핵심 테이블

### source_files
원본 파일 provenance.

- source_key
- dataset
- url
- local_path
- sha256
- byte_size
- fetched_at
- status
- patch_claim

### entities
젬/고유/베이스/소켓 아이템 등 범용 entity.

- dataset
- entity_id
- name
- category
- tier
- attribute
- tags_json
- description
- source_layer
- source_url
- raw_json

### aliases
PoE2DB 한국어 링크에서 추출한 slug ↔ 표시명.

- poe2db_slug
- locale
- display_name
- source_url

### support_compatibility
- skill_name
- support_name
- source_layer

### modifiers
RePoE modifier raw record.

- mod_id
- name
- generation_type
- domain
- required_level
- groups_json
- stats_json
- spawn_weights_json
- raw_json

### repoe_base_items
- base_id
- name
- item_class
- drop_level
- tags_json
- raw_json

### patch_delta
- patch
- category
- entity
- change_type
- field
- old_value
- new_value
- note
- source_url
- verification_status

---

## 3. Human Corpus 출력

### GEMS
각 항목에서:
- Name
- Tier
- Attribute
- Tags
- Description 요약
- Source layer

### SUPPORTS
추가로:
- Family
- Require skill types
- Exclude skill types
- Compatibility는 DB 조회

### UNIQUES
- Name
- base / item class
- requirement
- mod 요약

### BASE ITEMS
- name
- item class
- level/requirements
- base stats

### MODIFIERS
전체 mod를 문장으로 복제하지 않고:
- domain별 개수
- prefix/suffix 등 생성 유형 분포
- 검색법
- raw/SQLite 위치
를 요약.
