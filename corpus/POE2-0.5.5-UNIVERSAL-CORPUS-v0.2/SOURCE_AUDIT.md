# SOURCE AUDIT

## 상태 라벨

- `live_index_confirmed` — 이 작업에서 현재 웹 페이지를 직접 열어 카운터/구조를 확인
- `structured_source_confirmed` — 공개 구조화 데이터 저장소의 파일/스키마 존재를 직접 확인
- `official_patch_confirmed` — GGG 공식 0.5.5 패치노트에서 직접 확인
- `baseline_0_5` — 0.5 계열 구조화 데이터. 0.5.5와 동일하다고 자동 확정하지 않음
- `stale_snapshot` — 과거 패치로 명시된 저장소
- `verification_required` — 실제 최신 레코드 비교 또는 인게임 검증 필요

## PoE2DB live index — 확인됨

2026-09-08 기준 웹 페이지를 직접 열어 다음을 확인:

| Dataset | Live 표시 | 상태 |
|---|---:|---|
| Skill Gems | 427 | live_index_confirmed |
| Spirit Gems | 53 | live_index_confirmed |
| Support Gems | 557 | live_index_confirmed |
| Lineage Supports | 77 | live_index_confirmed |
| Unique Items | 카테고리별 표 | live_index_confirmed |
| Modifiers | 장비 클래스/특수 modifier 카테고리 인덱스 | live_index_confirmed |
| Items | 전체 아이템 클래스 인덱스 | live_index_confirmed |

주의:
- Support Gems의 `/557`과 별도 `GemTags` 행 수는 같은 카운터로 취급하지 않습니다.
- Lineage `/77`은 Support `/557`과 중복이 있을 수 있으므로 단순 합산 금지.
- Skill Gems `/427`에는 Persistent/Spirit 계열이 섞여 있을 수 있으므로 Spirit `/53`을 단순 추가하지 않음.

## Structured baseline — Gemling_Table

공개 저장소 `spik3erickson/Gemling_Table`의 README/schema/data directory를 직접 확인.

현재 저장소가 제공한다고 명시한 주요 데이터:
- skill_gems.json
- support_gems.json
- support_compatibility.json
- spirit_gems.json
- meta_gems.json
- gemling_quality.json
- uniques.json
- bases.json
- runes.json
- jewels.json
- corruptions.json
- poe2db_supportedby.json
- skill_dps.json / support_dps.json
- tree_notables / tree_keystones / tree_layout

Schema 문서에는 PoB/RePoE 계열 0.5 data export를 기반으로 한다고 기재되어 있음.

상태: `baseline_0_5`

## Structured baseline — RePoE fork

`repoe-fork` PoE2 export는 다음을 구조화해서 제공:
- mods.json
- base_items.json
- stat_translations.json
- stats.json
- item_classes.json
- tags.json
- essences.json
- mods_by_base.json

Modifier 데이터는 수십 MB 규모일 수 있으므로 Machine layer에 보존하고 Human Corpus에서는 요약/색인을 생성합니다.

상태: `structured_source_confirmed`
패치별 정확한 export 시점은 snapshot manifest에 HTTP 수집시각/SHA-256과 함께 기록.

## svhlDev/poe2-data

manifest를 직접 읽은 결과:
- patch: 0.5.2
- gems: 944
- bases: 362
- mods: 67
- uniques: 448
- socketables: 95

따라서 0.5.5의 직접 원본으로 사용하지 않고 **교차검증용 stale snapshot**으로만 취급.

상태: `stale_snapshot`

## 0.5.5 Official patch

GGG 공식 `Content Update 0.5.5 — Path of Exile 2: Forbidden Rites` 패치노트를 직접 확인.

Corpus에 중요한 데이터 변경:
- 신규 Soul Core 17종 추가
- 다수 기존 Soul Core 효과/제한 변경
- Arbiter of Ash/Divinity 등 일부 보스의 원소 저항 구조 변경
- Flash Grenade의 Advanced Thaumaturgy 표시 버그 수정
- Trial/Ritual/Atlas/Expedition 관련 시스템 변경

Skill/Ascendancy의 광범위한 balance section은 공식 패치노트에 존재하지 않지만,
"0.5 기반 구조화 데이터 = 0.5.5 완전 동일"이라고 자동 확정하지 않습니다.

공식 원문:
https://www.pathofexile.com/forum/view-thread/4000864

상태: `official_patch_confirmed`
