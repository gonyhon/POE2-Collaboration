# Query Examples

동기화가 끝난 뒤 사용하는 예시입니다.

## 현재 젬 설명·관계 조회

```powershell
python scripts/search_corpus.py "전기불꽃" --gems
python scripts/search_corpus.py "Spark" --gems --supported-by --json
python scripts/search_corpus.py "스티른의 산" --gems --supports-skills
python scripts/search_corpus.py Unleash --gems --supported-by --skill-id UnleashSupport
```

마지막 명령의 “필터에 해당하는 저장 관측 관계 0개”는 보조형 ID 필터의 결과다. 장착 불가나 Unleash 관련 정보 전체 부재가 아니다. `Supported Gem /51`은 후속 대조 출처이며 이번 관계에 추가하지 않았다.

젬은 현재 snapshot 설명·관계 조회 가능 상태다. 버전 인증·확정 연결·레벨별 해석·인게임 검증은 미완료이며 AUDITED_PARTIAL을 유지한다. [상세 옵션과 실제 Python 경로](docs/supported_by_lookup/README.md)를 참조한다.

## 텍스트 검색

```bash
python scripts/search_corpus.py "Permafrost"
python scripts/search_corpus.py "Fragmentation"
python scripts/search_corpus.py "Freeze"
```

## Dataset 제한

```bash
python scripts/search_corpus.py "Cold" --dataset skill_gems
python scripts/search_corpus.py "Critical" --dataset support_gems
python scripts/search_corpus.py "Chain" --dataset uniques
```

## Modifier 검색

```bash
python scripts/search_corpus.py "physical" --mods
python scripts/search_corpus.py "cold" --mods --limit 50
```

## 이후 LLM에 파일을 줄 때 좋은 질문

- "0.5.5 Corpus에서 냉기 Attack 스킬 전체를 찾아 비교해줘."
- "Projectile Speed를 올리는 Support 중 FixedSpeedProjectile을 제외하는 것만 찾아줘."
- "Crossbow에 붙을 수 있는 local physical damage modifier tier를 ilvl별로 보여줘."
- "Chain을 추가하는 고유 아이템을 전부 찾아줘."
- "이 스킬에 지원되는 보조젬 중 Family 충돌 없이 5개를 골라줘."
- "0.5.5 delta에서 0.5 baseline과 달라진 Soul Core만 보여줘."

## 중요한 사용 원칙

LLM이 Corpus를 읽었다고 해서 인게임 동작까지 자동으로 확인된 것은 아닙니다.
- raw export와 툴팁: `자료에 그렇게 기재됨`
- 패치노트: `패치노트에 그렇게 기재됨`
- 실제 동작/버그: 필요 시 인게임 검증
