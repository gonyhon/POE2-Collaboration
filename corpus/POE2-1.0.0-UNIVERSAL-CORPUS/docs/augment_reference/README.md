# 저장 augment 조회

**독립 검토 완료·이번 범위 마감 · AUDITED_PARTIAL**

사용자 전달 독립 판정과 보존 증거·확인 범위는 [마감 기록](REPORT.md#독립-검토-결과와-이번-범위-마감)에 구분했습니다. 한국어 미연결 311항목·원시 수치 배열·문장별 stat 대응·버전 및 게임 적용 인증은 미완료입니다.

[전체 Metadata 색인](INDEX.md) · [구현 보고](REPORT.md) · [스키마](SCHEMA.md)

프로젝트 루트에서 실행합니다. 저장 자료만 읽으며 웹·SQLite를 사용하지 않습니다.

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "Iron Rune" --augments
python.exe -X utf8 -B scripts/search_corpus.py "철 룬" --augments --json --output iron-rune.json
python.exe -X utf8 -B scripts/search_corpus.py "Metadata/Items/SoulCores/SoulCoreSpecial5" --augments --json
python.exe -X utf8 -B scripts/search_corpus.py "Amanamu's Gaze" --augments
```

Metadata/로 시작하는 검색어는 정확한 Metadata만 조회합니다. 이름은 대소문자를 구분하지 않는 정확 일치를 우선하고, 없으면 부분 일치합니다. 동명 Metadata 레코드를 합치지 않습니다. `--limit`은 양수이며 아이템 수만 제한합니다. 선택된 아이템의 모든 category·일반/Bonded·조건·한국어 출처 행은 표시합니다. 전체/표시/생략 수는 아이템 단위입니다. 다른 분야·baseline·분류 필터와 함께 사용하지 않습니다.

현재 augment 원문은 313 Metadata입니다. 영문 이름 313개는 별도 base 자료의 정확 Metadata 연결입니다. 한국어는 저장 상세의 Type Metadata와 class 행의 정확 URL로 연결한 2항목, 98출처 행입니다. 나머지 311항목의 한국어 미연결은 한국어 문구가 세상에 없다는 뜻이 아닙니다.

일반/Bonded의 target은 출처에 효과가 기재된 대상입니다. 실제 장착 가능성 인증이 아닙니다. 한국어 class 효과는 별도 출처 영역이며 영문 stat와 문장별 대응을 확정하지 않습니다. 모든 자료는 version_unconfirmed로 분리합니다. baseline 0.5 값으로 보충하지 않습니다. required_level과 limit은 원문 그대로이며 게임 의미를 추가 해석하지 않습니다. 원시 수치 배열은 확보되지 않았습니다. 부재·null·빈 값은 효과 없음/적용 불가가 아닙니다.

기존 조회는 그대로 사용합니다.

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "Iron Rune" --dataset runes --limit 1
python.exe -X utf8 -B scripts/search_corpus.py "철 룬" --modifiers --korean-pages --json --limit 1
```

패치별 원본을 교체할 때 기존 원본을 덮어쓰지 말고 별도 수집분과 manifest를 확보해야 합니다. 이번 재실행은 현재 저장 입력에 한정합니다.

```powershell
python.exe -X utf8 -B scripts/augment_reference.py --build
python.exe -X utf8 -B scripts/verify_augment_reference.py
```
