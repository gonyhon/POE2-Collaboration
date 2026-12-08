# PoE2 1.0.0 공식 공지 변경층 조회

공식 공지에 기재된 변경층. 기존 자료는 유지하며 공지 미언급을 1.0 동일 확인으로 처리하지 않는다.
상태: found · 전체 3 · 표시 3 · 생략 0 · AUDITED_PARTIAL
버전 근거: official_notice_labeled_1.0.0 · 출시 클라이언트 UNVERIFIED
수집 UTC: 2026-12-08T04:29:06.760232+00:00


## Shockburst Shards

공지 행 ID: `bug-fixes-skill-gems:9` · 분야/유형(색인 후보): 오류 수정/bugfix
검색 근거: original_text (substring, stored_source_or_local_id), entity (exact, prior_index_label_or_summary)

공식 영문 원문:

Fixed a bug where Shockburst Shards (formerly known as Galvanic Shards) fragments were not merging on enemies, despite describing that it did.

[공식 게시물](https://pathofexile2.com/community/post/683) · 절: bug-fixes-skill-gems
로컬 원문: `research/release_1_0_followup/20261208/sources/d2252d10d0afb7ce.bin`
JSON pointer: `/data/content/content/120/content/8`
SHA-256: `2ae5498862f905e15ec86b90135bcc4bd6ac6e76c4eebe84eb7dc73f2c0d04cf`
게임 내부 ID·효과 동일성 미확정. 삭제/획득 제한은 원문 조건을 확인한다.

## Galvanic Shards

공지 행 ID: `crossbow-skill-changes:10` · 분야/유형(색인 후보): 스킬/renamed
검색 근거: original_text (substring, stored_source_or_local_id), aliases (exact, legacy_alias_candidate_not_official_ko_name)

원문 개명: Galvanic Shards → Shockburst Shards (explicit_notice_name_change; 기존 레코드 자동 병합 없음)

원문 확인 필요: 스킬과 꾸미기 절의 Galvanic Shards/Shockburst Shards 개명 방향이 반대로 기재돼 있다. 서로 다른 맥락을 자동 통합하지 않는다.

기존 자료 이름 대응 후보: `skill_gems` / `Metadata/Items/Gems/SkillGemGalvanicShards` · Galvanic Shards · gemling_table_0_5
근거: `docs/0.5.5-to-1.0.0-crosswalk.csv:23` · 후보 exact_name_candidate. 1.0 내부 ID·값 승계 미확정. `--historical`로 기존 자료를 별도 조회한다.

공식 영문 원문:

Galvanic Shards: Has been renamed to Shockburst Shards. Now causes a pulse of damage when hitting shocked enemies, dealing more Damage and having higher Area of Effect based on the number of fragments that hit. It can no longer Shock or build up Electrocution, and no longer Chains. Is now a Tier 9 Skill (previously Tier 5).

[공식 게시물](https://pathofexile2.com/community/post/683) · 절: crossbow-skill-changes
로컬 원문: `research/release_1_0_followup/20261208/sources/d2252d10d0afb7ce.bin`
JSON pointer: `/data/content/content/79/content/9`
SHA-256: `2ae5498862f905e15ec86b90135bcc4bd6ac6e76c4eebe84eb7dc73f2c0d04cf`
게임 내부 ID·효과 동일성 미확정. 삭제/획득 제한은 원문 조건을 확인한다.

## Shockburst Shards Microtransactions

공지 행 ID: `microtransaction-changes:4` · 분야/유형(색인 후보): 꾸미기/renamed
검색 근거: original_text (substring, stored_source_or_local_id), entity (substring, prior_index_label_or_summary)

원문 확인 필요: 스킬과 꾸미기 절의 Galvanic Shards/Shockburst Shards 개명 방향이 반대로 기재돼 있다. 서로 다른 맥락을 자동 통합하지 않는다.

공식 영문 원문:

Shockburst Shards Microtransactions have been renamed to Galvanic Shards and now apply to Galvanic Shards Skill gems, to reflect the updated made to the Skill gem.

[공식 게시물](https://pathofexile2.com/community/post/683) · 절: microtransaction-changes
로컬 원문: `research/release_1_0_followup/20261208/sources/d2252d10d0afb7ce.bin`
JSON pointer: `/data/content/content/113/content/3`
SHA-256: `2ae5498862f905e15ec86b90135bcc4bd6ac6e76c4eebe84eb7dc73f2c0d04cf`
게임 내부 ID·효과 동일성 미확정. 삭제/획득 제한은 원문 조건을 확인한다.

한계: 출시 클라이언트·전체 트리·태그/호환성·게임 적용 미검증. 과거 값으로 자동 보충하지 않는다.

