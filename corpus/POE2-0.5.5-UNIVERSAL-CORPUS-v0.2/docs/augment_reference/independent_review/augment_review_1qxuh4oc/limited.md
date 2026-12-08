# 저장 augment 아이템 조회

AUDITED_PARTIAL · version_unconfirmed. 기재 대상은 실제 장착 가능성이 아닙니다. Metadata 문자열 일치는 효과·버전 동일성 인증이 아닙니다. 한국어 문장별 stat 대응·인게임 검증 미확정. baseline 0.5 보충·수치 역산 없음.
상태 found · 전체 141 / 표시 1 / 생략 140 · 검색 substring_name_casefold

- 출처 augment: \{"url": "https://repoe\-fork\.github\.io/poe2/augments\.min\.json", "final\_url": "https://repoe\-fork\.github\.io/poe2/augments\.min\.json", "local\_path": "research/modifier\_source\_probe/sources/a17f3a4f283e71aa\.bin", "collected\_at": "2026\-09\-12T13:17:07\.951952\+00:00", "collection\_time\_status": "recorded", "version\_status": "version\_unconfirmed", "sha256": "8f39db1eec0f927c30bd944a3a5bf62d6ce74d9d4a655161a91fce3e85d76977", "http\_status": 200, "bytes": 206170, "recording\_status": \{"url": "recorded", "final\_url": "recorded", "local\_path": "recorded", "collected\_at": "recorded", "sha256": "recorded", "http\_status": "recorded", "bytes": "recorded"\}, "version\_basis": "source\_manifest"\}
- 출처 base: \{"url": "https://repoe\-fork\.github\.io/poe2/base\_items\.min\.json", "final\_url": null, "local\_path": "raw/repoe/base\_items\.min\.json", "collected\_at": "2026\-09\-08T04:55:06\.386702\+00:00", "collection\_time\_status": "recorded", "version\_status": "version\_unconfirmed", "sha256": "c95315f5198e37c162b154c167a4c2c7deed98d751c628e7fd4327286e430a9f", "http\_status": null, "bytes": 3097514, "recording\_status": \{"url": "recorded", "final\_url": "not\_recorded", "local\_path": "recorded", "collected\_at": "recorded", "sha256": "recorded", "http\_status": "not\_recorded", "bytes": "recorded"\}, "version\_basis": "버전 인증 근거 미기록; version\_unconfirmed로 분리"\}

## Metadata/Items/SoulCores/RuneAccuracy

- 원문 위치: /Metadata\~1Items\~1SoulCores\~1RuneAccuracy
- 원시 수치 배열: field_absent
- required_level/limit 원문 및 상태: \{"required\_level": \{"value": 15, "state": "source\_present"\}, "limit": \{"value": null, "state": "field\_absent"\}\}
- 이름 [en]: Vision Rune · 근거 \[\{"source\_id": "base", "pointer": "/Metadata\~1Items\~1SoulCores\~1RuneAccuracy/name", "status": "metadata\_string\_match", "effect\_version\_equivalence": "unconfirmed"\}\]

### 기재 category: Armour

- target 원문/상태: "Armour" / source_present
- 일반 · stats=source_present · 문구=source_present · source_display_uninterpreted
  - 문구[0]: 12% increased Life and Mana Recovery from \[Flask\|Flasks\]
  - 내부 stat 원문: \[\{"id": "flask\_life\_and\_mana\_to\_recover\_\+%", "local": false\}\]
- Bonded · stats=source_present · 문구=source_present · source_display_uninterpreted
  - 문구[0]: \+20 to maximum Life
  - 문구[1]: \+20 to maximum Mana
  - 내부 stat 원문: \[\{"id": "base\_maximum\_life", "local": false\}, \{"id": "base\_maximum\_mana", "local": false\}\]

### 기재 category: Martial Weapon

- target 원문/상태: "\[MartialWeapon\|Martial Weapon\]" / source_present
- 일반 · stats=source_present · 문구=source_present · source_display_uninterpreted
  - 문구[0]: \+90 to \[Accuracy\|Accuracy\] Rating
  - 내부 stat 원문: \[\{"id": "local\_accuracy\_rating", "local": true\}\]
- Bonded · stats=source_present · 문구=source_present · source_display_uninterpreted
  - 문구[0]: \[Attack\|Attacks\] have \+1% to \[Critical\|Critical Hit Chance\]
  - 내부 stat 원문: \[\{"id": "attack\_additional\_critical\_strike\_chance\_permyriad", "local": false\}\]

### 기재 category: Wand or Staff

- target 원문/상태: "Wand or Staff" / source_present
- 일반 · stats=source_present · 문구=source_present · source_display_uninterpreted
  - 문구[0]: 20% increased \[Critical\|Critical Hit Chance\] for \[Spell\|Spells\]
  - 내부 stat 원문: \[\{"id": "spell\_critical\_strike\_chance\_\+%", "local": false\}\]
- Bonded · stats=source_present · 문구=source_present · source_display_uninterpreted
  - 문구[0]: 25% increased \[CriticalDamageBonus\|Critical Damage Bonus\]
  - 내부 stat 원문: \[\{"id": "base\_critical\_strike\_multiplier\_\+", "local": false\}\]

### 한국어 class별 별도 출처 영역

no_confirmed_identity_bridge · 전체 0행 모두 표시. 문장별 stat/효과·버전 동일성 미확정.
- 미확정/자료 공백: \[\{"status": "no\_confirmed\_identity\_bridge", "note": "한국어 class 행이 없다는 뜻이 아니라 Metadata 연결 근거 미확보"\}\]
