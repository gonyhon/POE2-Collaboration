# PoE2 1.0.0 공식 공지 변경층 조회

공식 공지에 기재된 변경층. 기존 자료는 유지하며 공지 미언급을 1.0 동일 확인으로 처리하지 않는다.
상태: found · 전체 1 · 표시 1 · 생략 0 · AUDITED_PARTIAL
버전 근거: official_notice_labeled_1.0.0 · 출시 클라이언트 UNVERIFIED
수집 UTC: 2026-12-08T04:29:06.760232+00:00


## Artillery Ballista

공지 행 ID: `crossbow-skill-changes:5` · 분야/유형(색인 후보): 스킬/changed
검색 근거: aliases (exact, legacy_alias_candidate_not_official_ko_name)

기존 한국어 요약(이번 전수 재검증 대상 아님): 젬 7~20레벨 볼트 기본 공격 피해 24~40% → 29~52%, 생명력 35% 감폭.

기존 자료 이름 대응 후보: `skill_gems` / `Metadata/Items/Gems/SkillGemArtilleryBallista` · Artillery Ballista · gemling_table_0_5
근거: `docs/0.5.5-to-1.0.0-crosswalk.csv:18` · 후보 exact_name_candidate. 1.0 내부 ID·값 승계 미확정. `--historical`로 기존 자료를 별도 조회한다.

공식 영문 원문:

Artillery Ballista: Bolts now deal 29-52% of base Attack Damage at gem levels 7-20 (previously 24-40%). Now has 35% less Life.

[공식 게시물](https://pathofexile2.com/community/post/683) · 절: crossbow-skill-changes
로컬 원문: `research/release_1_0_followup/20261208/sources/d2252d10d0afb7ce.bin`
JSON pointer: `/data/content/content/79/content/4`
SHA-256: `2ae5498862f905e15ec86b90135bcc4bd6ac6e76c4eebe84eb7dc73f2c0d04cf`
게임 내부 ID·효과 동일성 미확정. 삭제/획득 제한은 원문 조건을 확인한다.

한계: 출시 클라이언트·전체 트리·태그/호환성·게임 적용 미검증. 과거 값으로 자동 보충하지 않는다.

